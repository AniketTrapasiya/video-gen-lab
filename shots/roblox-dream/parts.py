"""Five vertical parts from the finished shots: python3 parts.py 1 [2 ...] [--draft]   Each ends on a question card over its own last picture."""
import json, re, subprocess, sys
import numpy as np, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
H = Path(__file__).resolve().parent; ROOT = H.parents[1]; TMP = Path('/tmp/claude-1000/s/527014596105/scratchpad/parts'); TMP.mkdir(exist_ok=True)
TL = json.load(open(H / 'timeline.json')); SHOTS = [('S01', 420), ('S02', 585)] + [(e['id'], e['n']) for e in TL]; OFF = 1005
# last shot of each part, the question on its end card
PARTS = [('6D', 'WHO IS STEALING\nTHE DREAMS?'), ('11A', 'WHY IS THERE A DREAM\nABOUT HIM?'), ('14C', 'WOULD YOU LET\nEVERYONE FORGET YOU?'), ('17D', 'WILL SHE EVER\nREMEMBER HIM?'), ('19G', None)]
CARD = 105; FONT = str(ROOT / 'shots/bstory/fonts/Lato-Black.ttf')
def run(*c): subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, c)], check=True)
ts = lambda x: f'{int(x // 3600)}:{int(x // 60) % 60:02d}:{x % 60:05.2f}'
def sec(s): h, m, q = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(q)
def card(img, k, q):
    im = Image.open(img).convert('RGB').filter(ImageFilter.GaussianBlur(14)); im = ImageEnhance.Brightness(im).enhance(.32); d = ImageDraw.Draw(im); f = lambda s: ImageFont.truetype(FONT, s)
    s = 100
    while max(d.textlength(l, font=f(s)) for l in q.split('\n')) > 900: s -= 2
    y = 690
    for l in q.split('\n'): d.text((540, y), l, font=f(s), fill='white', anchor='mm', stroke_width=5, stroke_fill=(8, 8, 16)); y += int(s * 1.22)
    d.text((540, y + 40), 'Tell us in the comments', font=f(54), fill=(255, 213, 44), anchor='mm', stroke_width=4, stroke_fill=(8, 8, 16))
    d.rounded_rectangle((290, y + 170, 790, y + 300), 26, fill=(255, 213, 44)); d.text((540, y + 235), f'PART {k + 1} IS NEXT', font=f(52), fill=(16, 16, 28), anchor='mm'); im.save(img)
def make(k):
    names = [i for i, _ in SHOTS]; b = names.index(PARTS[k - 1][0]) + 1; a = names.index(PARTS[k - 2][0]) + 1 if k > 1 else 0; f0 = sum(n for _, n in SHOTS[:a]); n = sum(x for _, x in SHOTS[a:b]); t0, t1 = f0 / 30, (f0 + n) / 30; q = PARTS[k - 1][1]; extra = CARD if q else 0
    lst = TMP / f'l{k}.txt'; lst.write_text(''.join(f"file '{H / 'clips' / (i + '.mp4')}'\n" for i, _ in SHOTS[a:b]))
    L = (H / 'cap_full.ass').read_text().splitlines(); out = [l for l in L if not l.startswith('Dialogue')]
    for l in L:
        if l.startswith('Dialogue'):
            p = l.split(',', 3); s, e = sec(p[1]), sec(p[2])
            if t0 - .01 <= s < t1: out.append(f'{p[0]},{ts(max(0, s - t0))},{ts(min(e, t1) - t0)},{p[3]}')
    out.append(f'Dialogue: 1,0:00:00.00,0:00:03.00,C,,0,0,0,,{{\\an8\\pos(540,150)\\fs64\\c&H2CD5FF&}}PART {k} OF 5'); ass = TMP / f'c{k}.ass'; ass.write_text('\n'.join(out) + '\n')
    w = wave.open(str(H / 'snd/full.wav')); sr = w.getframerate(); w.setpos(int(t0 * sr)); x = np.frombuffer(w.readframes(int(round((t1 - t0) * sr))), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    e = np.ones(len(x)); m = int(.08 * sr); k > 1 and e.__setitem__(slice(0, m), np.linspace(0, 1, m)); x = x * e[:, None]
    if extra:   # the score alone plays on under the card and fades
        w = np.load(H / 'snd/music.npy', mmap_mode='r'); r = sr if sr == 48000 else sr; i = int((t1 - 33.5) * r); c = int(.35 * r); tail = np.array(w[i - c:i + int(extra / 30 * r)], np.float32); tail = tail if tail.ndim == 2 else np.repeat(tail[:, None], 2, 1)
        tail *= .5 * 10 ** (-20 / 20) / max(1e-4, np.sqrt((tail ** 2).mean())) ; tail = np.clip(tail, -.8, .8); u = np.ones(len(tail)); u[:c] = np.linspace(0, 1, c); z = int(1.8 * r); u[-z:] *= np.linspace(1, 0, z); tail *= u[:, None]
        d = np.ones(len(x)); d[-c:] = np.linspace(1, 0, c); x *= d[:, None]; y = np.zeros((len(x) + len(tail) - c, 2), np.float32); y[:len(x)] = x; y[len(x) - c:] += tail; x = y
    wv = TMP / f'a{k}.wav'
    with wave.open(str(wv), 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr); o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    ins = ['-f', 'concat', '-safe', '0', '-i', lst, '-i', wv]; vf = f"[0:v]vignette=PI/10,noise=alls=2:allf=t,ass={ass}:fontsdir={ROOT / 'shots/bstory/fonts'}" + (",fade=t=in:st=14:d=0.15:color=white:enable='between(t,14,14.2)'" if k == 1 else '')
    if q:
        img = TMP / f'card{k}.png'; last = SHOTS[b - 1]; run('-sseof', '-0.2', '-i', H / 'clips' / (last[0] + '.mp4'), '-update', '1', img); card(img, k, q); ins += ['-loop', '1', '-framerate', '30', '-t', extra / 30, '-i', img]; vf += '[m];[2:v]format=yuv420p,setsar=1[e];[m]setsar=1,format=yuv420p[m2];[m2][e]concat=n=2:v=1:a=0'
    if '--cards' in sys.argv: return
    o = ROOT / f'exports/last-human-part{k}-vertical.mp4'; assert not o.exists() or '--replace' in sys.argv, 'export exists'; t = o.with_name(f'tmp-part{k}.mp4')
    run(*ins, '-filter_complex', vf + '[v]', '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', 19, '-preset', 'medium', '-maxrate', '12M', '-bufsize', '24M', '-threads', 6, '-pix_fmt', 'yuv420p', '-r', 30, '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-frames:v', n + extra, t); t.rename(o); print(o.name, n + extra, 'frames', round((n + extra) / 30, 1), 's from', round(t0, 1), 'to', round(t1, 1), o.stat().st_size // 2**20, 'MB', flush=True)
for a in sys.argv[1:]:
    if a.isdigit(): make(int(a))
