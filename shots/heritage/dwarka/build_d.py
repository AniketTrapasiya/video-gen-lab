"""python3 build_p.py p1: vertical 1080x1920 Hindi narrated part -> exports/dwarka-<part>-vertical.mp4"""
import importlib, subprocess, sys
from pathlib import Path
sys.path.insert(1, str(Path(__file__).resolve().parents[2] / "anime/nameless"))
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import build as B
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(HERE))
from tl_d import timeline
W, H = B.W, B.H = 1080, 1920
SR, FPS = B.SR, 30
SPLIT = 2.3     # a picture on screen longer than this gets a second, closer angle
LEVEL = dict(hook=1, history=-1, warm=-1, sad=-2, tense=0, threat=1, rise=2, night=-1, mystery=0, end=1)   # dB


CARDPIC = dict(abbakka='hook', lepakshi1='hook', lachit='hook', lepakshi2='hook', adalaj='down', d1='city', d3='hook', d4='hook') | {k: 'hook' for k in ('d2', 'd5', 'd6', 'd7', 'd8', 'jhalkari', 'kailasa', 'matangini', 'hampi', 'tirot', 'gaidinliu', 'tilka', 'chennamma', 'kanaklata', 'alluri', 'noor', 'pilecki', 'asantewaa', 'onoda', 'leprosy')}
OUT = {k: f'dwarka-{k}.mp4' for k in ('d1','d2','d3','d4','d5','d6','d7','d8')} | {'abbakka': 'rani-abbakka.mp4', 'lepakshi1': 'lepakshi-1.mp4', 'lepakshi2': 'lepakshi-2.mp4', 'lachit': 'lachit-borphukan.mp4', 'adalaj': 'adalaj-ni-vav.mp4', 'jhalkari': 'jhalkari-bai.mp4', 'kailasa': 'kailasa-temple.mp4', 'matangini': 'matangini-hazra.mp4', 'hampi': 'hampi.mp4', 'tirot': 'tirot-sing.mp4', 'gaidinliu': 'rani-gaidinliu.mp4', 'k1': 'konark-1.mp4', 'k2': 'konark-2.mp4', 'b1': 'bhangarh-1.mp4', 'b2': 'bhangarh-2.mp4', 'q1': 'kuyili-1.mp4', 'q2': 'kuyili-2.mp4', 'p1': 'pavankhind-1.mp4', 'p2': 'pavankhind-2.mp4', 'tilka': 'tilka-manjhi.mp4', 'chennamma': 'kittur-chennamma.mp4', 'kanaklata': 'kanaklata-barua.mp4', 'alluri': 'alluri-sitarama-raju.mp4', 'noor': 'noor-inayat-khan.mp4', 'pilecki': 'witold-pilecki.mp4', 'asantewaa': 'yaa-asantewaa.mp4', 'onoda': 'hiroo-onoda.mp4', 'leprosy': 'leprosy-kusht-rog.mp4'}


def pics(name):     # an English version (d1_en) reuses the pictures of its Hindi episode (PICS = 'd1')
    return getattr(importlib.import_module(name), 'PICS', name)


def font(m):     # Devanagari font has no Latin letters
    return '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf' if getattr(m, 'LANG', 'hi') == 'en' else B.DEVA


def picture(name, p):     # 'v1/hook' or 'ep1/22' = a picture of another episode
    name = pics(name)
    if '/' in p: name, p = p.split('/')
    return Image.open(HERE / 'pics' / name / 'up' / f'{p}.png').convert('RGB')


def angles(shots):
    out = []
    for s in shots:
        if s['dur'] > SPLIT and s['fx'] != 'card':
            h = s['dur'] * .52; out += [dict(s, dur=h, close=False), dict(s, t=s['t'] + h, dur=s['dur'] - h, close=True, hit=False)]
        else: out.append(dict(s, close=False))
    for i, s in enumerate(out):
        s['i'] = i; s['f0'] = round(s['t'] * FPS); s['f1'] = round((s['t'] + s['dur']) * FPS)
    return out


def card_art(name, m):     # end card: sharp letters with a dark outline, no glow (user, 24 Dec: "make it clear")
    im = picture(name, CARDPIC.get(pics(name)) or m.LINES[0][1][0][0].rstrip('+').partition('@')[0]).convert('RGB'); w = im.height * W / H; im = im.resize((W, H), Image.LANCZOS, box=(im.width / 2 - w / 2, 0, im.width / 2 + w / 2, im.height)).filter(ImageFilter.GaussianBlur(3))
    y = np.abs(np.arange(H) - 950) / 480; shade = np.where(y < 1, .3, np.clip(.3 + (y - 1) * .5, .3, .6))[:, None, None]; base = np.asarray(im, np.float32) * shade
    tx = Image.fromarray(base.astype(np.uint8)); d = ImageDraw.Draw(tx); a, b = m.NEXT.split(': ', 1)
    FT = font(m)
    def put(txt, z, y, c):
        while d.textlength(txt, font=ImageFont.truetype(FT, z)) > W - 120: z -= 4
        d.text((W / 2, y), txt, font=ImageFont.truetype(FT, z), fill=c, anchor='mm', stroke_width=max(5, z // 14), stroke_fill=(0, 0, 0))
    if getattr(m, 'ASK', ''):     # 25 Dec (user): end on a story question so people comment, no follow button
        q, c = m.ASK.split('|', 1); put(m.TITLE, 140, 700, (255, 205, 70)); put(q, 92, 890, (255, 255, 255)); put(c, 100, 1030, (255, 225, 90)); return base, np.asarray(tx, np.float32)
    put(m.TITLE, 140, 700, (255, 205, 70)); put(a, 84, 890, (255, 255, 255)); put(b, 136, 1030, (255, 225, 90))
    f = ImageFont.truetype(FT, 60)
    while d.textlength(m.CTA, font=f) > W - 200: f = ImageFont.truetype(FT, f.size - 4)
    q = d.textlength(m.CTA, font=f) / 2 + 44; d.rounded_rectangle((W / 2 - q, 1180, W / 2 + q, 1290), 55, fill=(210, 25, 25)); d.text((W / 2, 1235), m.CTA, font=f, fill=(255, 255, 255), anchor='mm')
    return base, np.asarray(tx, np.float32)


def render(job):
    name, s, final = job; out = final.with_suffix('.part.mp4'); n = s['f1'] - s['f0']; fx = s['fx']; seed = s['i'] * 7 + 3; rng = np.random.default_rng(seed)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast',
                           '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
    near = s['p'].endswith('+'); p, _, foc = s['p'].rstrip('+').partition('@'); foc, _, fy = foc.partition(','); foc = float(foc or .5); m = importlib.import_module(name)
    if fx == 'card':
        base, full = card_art(name, m)
        for f in range(n): k = min(1, (f + 1) / 5); ff.stdin.write((base * (1 - k) + full * k).astype(np.uint8).tobytes())
        ff.stdin.close(); assert ff.wait() == 0; out.replace(final); return final
    img = picture(name, p); iw, ih = img.size; bh = min(ih, iw * H / W); bw = bh * W / H
    rain = [(B.rain_layer(seed, 800, 150, 150), 1500, .5), (B.rain_layer(seed + 9, 1200, 70, 110), 1000, .35)] if fx == 'rain' else []
    sl = B.speed_lines(seed) if fx == 'speed' else None
    if sl is not None: sl = np.asarray(Image.fromarray((sl * 255).astype(np.uint8)).resize((W, H)), np.float32) / 255
    parts = None
    if fx in ('dust', 'sparkle', 'glow'):
        k = 45; parts = dict(x=rng.uniform(0, W, k), y=rng.uniform(0, H, k), r=rng.integers(3, 9, k), vy=rng.uniform(-60, -10, k), ph=rng.uniform(0, 6.3, k), sp=rng.uniform(.6, 1.8, k))
        tint = np.array({'dust': (220, 230, 255), 'sparkle': (255, 220, 160), 'glow': (120, 230, 255)}[fx], np.float32); blobs = {r: B.blob(r) for r in range(3, 10)}
    fog = None
    if fx == 'hush': fog = np.asarray(Image.fromarray((rng.random((20, 24)) * 255).astype(np.uint8)).resize((W * 2, H), Image.BICUBIC), np.float32) / 255
    glyph = None
    if fx.startswith('letter'):
        gi = Image.new('L', (W, H)); ImageDraw.Draw(gi).text((W * .5, H * .42), (fx.partition(':')[2] or 'क'), font=ImageFont.truetype(B.DEVA, 340), fill=255, anchor='mm')
        glyph = np.asarray(gi, np.float32) / 255, np.asarray(gi.filter(ImageFilter.GaussianBlur(26)), np.float32) / 255
    base = 1.32 if s['close'] else 1.0; base *= 1.45 if near else 1; fast = fx in ('flash', 'zoom') or s['hit']
    if fast: z0, z1 = base * 1.02, base * 1.2
    elif fx == 'speed': z0, z1 = base * 1.14, base * 1.16
    else: z0, z1 = (base * 1.03, base * 1.14) if s['i'] % 2 else (base * 1.14, base * 1.03)
    cy = float(fy or .40) if s['close'] or near else .48; d = 1 if s['i'] % 2 else -1
    for f in range(n):
        t = f / FPS; u = f / max(1, n - 1); e = (1 - (1 - min(1, t / .25)) ** 3) * .75 + u * .25 if fast else u
        z = z0 + (z1 - z0) * e; cw, ch = bw / z, bh / z; amp = 0
        if fx in ('flash', 'shake') or s['hit']: amp = 24 * np.exp(-t * 6)
        sx, sy = amp * np.sin(t * 71), amp * np.cos(t * 57)
        if fx == 'speed': sx, sy = sx + 5 * np.sin(t * 90), sy + 5 * np.cos(t * 77)
        pan = d * (u - .5) * (.12 if fx == 'speed' else .04) * bw
        x0 = min(max(foc * iw - cw / 2 + pan + sx, 0), iw - cw); y0 = min(max(cy * ih - ch / 2 + sy, 0), ih - ch)
        fr = np.asarray(img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)), np.float32)
        if (fx == 'flash' or s['hit']) and f < 3 and s['t'] > .05: fr = fr * (.35 + .2 * f) + 165 - 45 * f
        if fx == 'glow': fr += np.array([8, 24, 36], np.float32) * (.5 + .5 * np.sin(t * 3))
        for lay, sp, op in rain:
            off = int(lay.shape[0] - H - (t * sp) % (lay.shape[0] - H)); fr += (255 - fr) * (lay[off:off + H, 60:60 + W] * op)[..., None] * .5
        if sl is not None: fr += (255 - fr) * (sl * (.4 + .2 * np.sin(f * 2.1)))[..., None]
        if fog is not None:
            ox = int(t * 60) % W; mk = fog[:, ox:ox + W][..., None]; k = min(1, .35 + u * .5); g = fr.mean(axis=2, keepdims=True); fr = fr * (1 - k * .8) + g * k * .8; fr = fr * (1 - mk * .4 * k) + 170 * mk * .4 * k
        if parts is not None:
            for j in range(len(parts['x'])):
                px = parts['x'][j] + 18 * np.sin(t * parts['sp'][j] + parts['ph'][j]); py = (parts['y'][j] + parts['vy'][j] * t) % H; r = int(parts['r'][j]); xa, ya = int(px) - r, int(py) - r
                if xa < 0 or ya < 0 or xa + 2 * r + 1 > W or ya + 2 * r + 1 > H: continue
                fr[ya:ya + 2 * r + 1, xa:xa + 2 * r + 1] += blobs[r][..., None] * (.35 + .35 * np.sin(t * 2 * parts['sp'][j] + parts['ph'][j])) * tint
        if glyph is not None:
            q = min(1, t / .25) * (.8 + .2 * np.sin(t * 6)); fr += glyph[1][..., None] * np.array([60, 220, 255], np.float32) * 1.4 * q; fr = fr * (1 - glyph[0][..., None] * q) + glyph[0][..., None] * q * np.array([205, 255, 255], np.float32)
        ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); assert ff.wait() == 0; out.replace(final); return final


def box(x, w):     # same as np.convolve(x, ones(w)/w, 'same'), but instant
    c = np.concatenate([[0.0], np.cumsum(np.asarray(x, np.float64))]); i = np.arange(len(x)) + (w - 1) // 2 + 1; return (c[np.clip(i, 0, len(x))] - c[np.clip(i - w, 0, len(x))]) / w


def sound(name, lines, shots, moods, total, path):
    N = int(total * SR); vo = np.zeros(N + SR, np.float32)
    for l in lines:
        a = raw(HERE / l['file']); a = a / np.sqrt((a[np.abs(a) > .02] ** 2).mean()) * .16; i = int(l['at'] * SR); vo[i:i + len(a)] += a[:len(vo) - i]
    m = raw(HERE / 'music' / f'{name}.wav'); m = np.pad(m, (0, max(0, N + SR - len(m))))[:N + SR]
    e = np.sqrt(np.maximum(box(m[:3 * SR] ** 2, 960), 0)); sk = max(0, int(np.argmax(e > .35 * e.max())) - 1200); c0, c1 = int(3.2 * SR), int(4.2 * SR); r = np.linspace(0, 1, c1 - c0)     # the first hit starts on frame 1, then back in step
    m = np.concatenate([m[sk:sk + c0], m[sk + c0:sk + c1] * np.sqrt(1 - r) + m[c0:c1] * np.sqrt(r), m[c1:]])
    g = np.zeros(len(m)); 
    for k, a, b in moods: g[int(a * SR):int(b * SR)] = LEVEL[k]
    g[int(total * SR):] = g[int(total * SR) - 1]; w = int(.5 * SR); g = box(np.pad(g, w, 'edge'), w)[w:-w][:len(m)]
    m = m / np.sqrt((m ** 2).mean()) * 10 ** (g / 20)
    talk = np.clip(box(np.abs(vo), SR // 4) * 25, 0, 1)
    m = m * .16 * 10 ** ((-6.0 - 6.5 * talk) / 20)
    fxs = np.zeros_like(vo); rng = np.random.default_rng(1)
    for s in shots:
        if s['hit'] and s['fx'] in ('flash', 'shake'): a = B.sfx('impact', rng); i = int(s['t'] * SR); fxs[i:i + len(a)] += a[:len(fxs) - i] * .12
    mix = (vo + m + fxs)[:N]; f = int(.5 * SR); mix[-f:] *= np.linspace(1, 0, f); B.write(path, np.tanh(mix * 1.2) * .8)
    return vo[:N], m[:N]


def raw(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout; return np.frombuffer(b, np.int16).astype(np.float32) / 32768




def captions(lines, total, m, path):
    ev = []; T = B.ts; CARDS = getattr(m, 'CARDS', {}); KEYS = getattr(m, 'KEYS', None); extra = ''
    if KEYS is not None:     # 30 Dec (user): new captions for stories that set KEYS = {'word', ...}: spoken word pops, key words get an orange box; TITLES = [(spoken word, title, 'slide'|'punch')]
        sys.path.insert(1, str(ROOT / 'tools/motion2d')); from captions import Subs, _clean, WHITE, BOX
        sb = Subs(104, font='Noto Sans' if getattr(m, 'LANG', 'hi') == 'en' else 'Noto Sans Devanagari', file=font(m)); todo = list(getattr(m, 'TITLES', []))
        for l in lines:
            if l['text'] in CARDS: continue
            __import__('captions').CAP_Y = 1500 if lines.index(l) in [k % len(lines) for k in getattr(m, 'LOW', ())] else 1330     # LOW = lines whose face sits where captions go
            sb.words(l['at'], l['words'], style='marker', keys=KEYS, end=l['at'] + l['dur'] + .05)
            for w in l['words']:
                for t in [t for t in todo if t[0] == _clean(w['w']) and l is not lines[0]]:
                    a = l['at'] + w['s']; (sb.slide if t[2] == 'slide' else sb.punch)(t[1], a, a + 1.5, y=1080, size=min(170, int(104 * 940 / sb._pil.getlength(t[1])))); todo.remove(t)     # title as big as fits the safe zone
        assert not todo, f'TITLES never spoken: {todo}'
        ev += [f"Dialogue: {l},{T(a)},{T(b)},{s},,0,0,0,,{x}" for l, a, b, s, x in sb.ev]
        fn = sb.font; extra = ''.join(f"Style: {n},{fn},{z},{c},{c},&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,{o},{sh},5,60,60,0,1\n" for n, z, c, o, sh in (('Cap2', sb.size, WHITE, 7, 3), ('Box', sb.size, BOX, 0, 0), ('Title', 150, WHITE, 9, 4), ('Flash', 10, WHITE, 0, 0)))
        ev = [e.replace(',Cap,,', ',Cap2,,') for e in ev]
    for l in lines:
        if KEYS is not None and l['text'] not in CARDS: continue
        ws = l['words']; groups, cur = [], []
        for w in ws:
            if cur and (len(cur) == 3 or len(' '.join(x['w'] for x in cur + [w])) > 15): groups.append(cur); cur = []
            cur.append(w)
            if w['w'][-1] in ',.!?:': groups.append(cur); cur = []
        if cur: groups.append(cur)
        for gi, g in enumerate(groups):
            end = l['at'] + (groups[gi + 1][0]['s'] if gi + 1 < len(groups) else l['dur'] + .05)
            for k, w in enumerate(g):
                a = l['at'] + w['s']; b = l['at'] + g[k + 1]['s'] if k + 1 < len(g) else end
                txt = ' '.join(('{\\c&H4DD2FF&}' + x['w'].strip(',.:') + '{\\c&HFFFFFF&}') if j == k else x['w'].strip(',.:') for j, x in enumerate(g))
                pop = '{\\fscx116\\fscy116\\t(0,90,\\fscx100\\fscy100)}' if k == 0 else ''
                big = l['text'] in CARDS
                ev.append(f"Dialogue: 1,{T(max(0, a))},{T(b + (.35 if big else 0))},{'Name' if big else 'Cap'},,0,0,0,,{pop}{txt}")
                if big: ev.append(f"Dialogue: 1,{T(a)},{T(b + .35)},Sub,,0,0,0,,{CARDS[l['text']]}")
    end = lines[-1]['at'] + lines[-1]['dur']
    ev.append(f"Dialogue: 2,{T(0)},{T(lines[1]['at'])},Hook,,0,0,0,,{{\\fs{min(100, 1830 // max(len(x) for x in m.HOOK.split(chr(92) + 'N')))}}}{m.HOOK}"); ev.append(f"Dialogue: 0,{T(lines[1]['at'])},{T(end)},Top,,0,0,0,,{m.TITLE}  ·  {m.EP}")
    st = lambda n, size, col, out, al, v, sp=0: f"Style: {n},{'Noto Sans' if getattr(m, 'LANG', 'hi') == 'en' else 'Noto Sans Devanagari'},{size},{col},{col},&H00000000,&H80000000,1,0,0,0,100,100,{sp},0,1,{out},3,{al},60,60,{v},1\n"
    path.write_text(f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
      + st('Cap', 96, '&H00FFFFFF', 8, 2, 560) + st('Hook', 100, '&H004DD2FF', 8, 8, 960) + st('Top', 44, '&H30FFFFFF', 3, 8, 170, 0) + st('Name', 210, '&H00FFFFFF', 10, 2, 560, 0) + st('Sub', 64, '&H004DD2FF', 6, 2, 480, 0)
      + extra + "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + '\n'.join(ev) + '\n')


def main(name, quick=False):
    m = importlib.import_module(name); lines, shots, moods, total = timeline(name); shots = angles(shots); work = HERE / 'work' / (name + __import__('os').environ.get('ZSUF', '')); work.mkdir(parents=True, exist_ok=True)
    jobs = [(name, s, work / f"{s['i']:02d}.mp4") for s in shots]
    def fresh(j):     # keep a clip that is newer than its picture (delete work/<ep>/*.mp4 after changing timing or effects)
        p_ = j[1]['p'].rstrip('+').partition('@')[0]; src = HERE / 'pics' / pics(name) / 'up' / f'{p_}.png'; return j[2].exists() and not (src.exists() and src.stat().st_mtime > j[2].stat().st_mtime)
    with Pool(6) as p:
        for _ in p.imap_unordered(render, [j for j in jobs if not fresh(j)]): pass
    (work / 'list.txt').write_text(''.join(f"file '{j[2]}'\n" for j in jobs)); sound(name, lines, shots, moods, total, work / 'audio.wav'); captions(lines, total, m, work / 'subs.ass')
    out = ROOT / 'exports' / (OUT[pics(name)].replace('.mp4', '-en.mp4') if getattr(m, 'LANG', 'hi') == 'en' else OUT[name])
    out = out.with_name(out.stem + __import__('os').environ.get('ZSUF', '') + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(work / 'list.txt'), '-i', str(work / 'audio.wav'), '-vf', f"ass={work / 'subs.ass'}", '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                    '-maxrate', '14M', '-bufsize', '28M', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', str(out)], check=True)
    print(out, round(total, 1), 's', len(shots), 'cuts')


if __name__ == '__main__': main(*sys.argv[1:])
