"""Joins the whole film: python3 shots/roblox-dream/finish_full.py [--draft] [--replace]   (--draft: small file from the shots that are ready)"""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parents[1]; TL = json.load(open(H / 'timeline.json')); draft = '--draft' in sys.argv; OFF = 33.5
def run(*c): return subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, c)], check=True)
def frames(f): return int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout.strip().strip(','))
ts = lambda x: f'{int(x // 3600)}:{int(x // 60) % 60:02d}:{x % 60:05.2f}'
def sec(s): h, m, q = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(q)
head = (H / 'cap2.ass').read_text().split('Dialogue:')[0]; ev = []
for f, o, end in (('cap.ass', 0, 14.0), ('cap2.ass', 14.0, OFF)):
    for l in (H / f).read_text().splitlines():
        if l.startswith('Dialogue:'): p = l.split(',', 3); ev.append(f'{p[0]},{ts(sec(p[1]) + o)},{ts(min(end, sec(p[2]) + o))},{p[3]}')
TOP = {'19B', '19C'}; E = {e['id']: OFF + (e['start'] + e['n']) / 30 for e in TL}; ch = []
for L in json.load(open(H / 'snd/words.json')):
    cur = []
    for w in L['words']:
        cur.append(w); big = sum(len(q[0]) for q in cur) > 11
        if len(cur) == 3 or big or w[0].strip('*')[-1] in '.,!?' or '*' in w[0]: ch.append((L['shot'], cur)); cur = []
    if cur: ch.append((L['shot'], cur))
for i, (s, c) in enumerate(ch):
    a = OFF + c[0][1]; e = min(OFF + c[-1][2] + .35, E[s], OFF + ch[i + 1][1][0][1] if i + 1 < len(ch) else 1e9)
    ev.append(f'Dialogue: 0,{ts(a)},{ts(max(e, a + .12))},C,,0,0,0,,' + ('{\\an8\\pos(540,200)}' if s in TOP else '') + ' '.join('{\\c&H2CD5FF&\\fscx112\\fscy112}' + w.replace('*', '') + '{\\r}' if '*' in w else w for w, *_ in c))
(H / 'cap_full.ass').write_text(head + '\n'.join(ev) + '\n'); print(len(ev), 'captions')
if '--captions' in sys.argv: sys.exit()
C = H / 'clips'; todo = [('S01', 420)] + [('S02', 585)] + [(e['id'], e['n']) for e in TL]; miss = [i for i, n in todo if not (C / f'{i}.mp4').exists()]
if not draft: assert not miss, f'{len(miss)} shots missing: {miss[:12]}'; wrong = [(i, n, frames(C / f'{i}.mp4')) for i, n in todo if frames(C / f'{i}.mp4') != n]; assert not wrong, wrong
if draft:
    k = next((j for j, (i, _) in enumerate(todo) if i in miss), len(todo)); todo = todo[:k]; print('draft up to', todo[-1][0])
(C / 'list.txt').write_text(''.join(f"file '{C / (i + '.mp4')}'\n" for i, _ in todo)); n = sum(k for _, k in todo)
lv = []                                             # bring the three mixes to one loudness before joining them
for f in ('mix.wav', 'mix2.wav', 'mix3.wav'):
    t = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(H / f), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; lv.append(float([l for l in t.splitlines() if l.strip().startswith('I:')][-1].split()[1]))
print('loudness', lv); g = [-14 - x for x in lv]; fc = ';'.join(f'[{i}:a]aresample=48000,atrim=0:{d},asetpts=PTS-STARTPTS,volume={g[i]:.2f}dB[a{i}]' for i, d in enumerate((14.0, 19.5, 700))) + ';[a0][a1][a2]concat=n=3:v=0:a=1,alimiter=limit=0.82:level=0:attack=2:release=60[a]'
run('-i', H / 'mix.wav', '-i', H / 'mix2.wav', '-i', H / 'mix3.wav', '-filter_complex', fc, '-map', '[a]', '-c:a', 'pcm_s16le', H / 'snd/full.wav')
out = Path('/tmp/claude-1000/s/527014596105/scratchpad/draft.mp4') if draft else ROOT / 'exports/last-human-full-vertical.mp4'; assert draft or not out.exists() or '--replace' in sys.argv, 'export exists'
vf = f"vignette=PI/10,{'scale=432:-2,' if draft else 'noise=alls=2:allf=t,'}ass={H / 'cap_full.ass'}:fontsdir={ROOT / 'shots/bstory/fonts'},fade=t=in:st=14:d=0.15:color=white:enable='between(t,14,14.2)'"
run('-f', 'concat', '-safe', '0', '-i', C / 'list.txt', '-i', H / 'snd/full.wav', '-vf', vf, '-c:v', 'libx264', '-crf', 26 if draft else 18, '-preset', 'veryfast' if draft else 'medium', '-maxrate', '16M', '-bufsize', '32M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', f'{n / 30:.4f}', out); print(out, n, 'frames', round(n / 30, 1), 's', out.stat().st_size // 2**20, 'MB')
