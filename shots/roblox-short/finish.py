"""Joins a short block film: python3 shots/roblox-short/finish.py <film folder> <export name> [--replace] [--draft]"""
import json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent; H = R.parent / sys.argv[1]; ROOT = R.parents[1]; TL = json.load(open(H / 'timeline.json')); C = {}; exec((H / 'score.py').read_text(), C)
ts = lambda x: f'{int(x // 3600)}:{int(x // 60) % 60:02d}:{x % 60:05.2f}'
E = {e['id']: (e['start'] + e['n']) / 30 for e in TL}; ch = []; ev = []; n = sum(e['n'] for e in TL)
for L in json.load(open(H / 'snd/words.json')):
    cur = []
    for w in L['words']:
        cur.append(w)
        if len(cur) == 3 or sum(len(q[0]) for q in cur) > 11 or w[0].strip('*')[-1] in '.,!?' or '*' in w[0]: ch.append((L['shot'], cur)); cur = []
    if cur: ch.append((L['shot'], cur))
for i, (s, c) in enumerate(ch):
    a = c[0][1] if i else 0; e = min(c[-1][2] + .35, E[s], ch[i + 1][1][0][1] if i + 1 < len(ch) else 1e9); ev.append(f'Dialogue: 0,{ts(a)},{ts(max(e, a + .12))},C,,0,0,0,,' + ' '.join('{\\c&H2CD5FF&\\fscx112\\fscy112}' + w.replace('*', '') + '{\\r}' if '*' in w else w for w, *_ in c))
WIDE = '--wide' in sys.argv
ev.append(f"Dialogue: 1,0:00:00.00,0:00:02.60,C,,0,0,0,,{{\\an8\\pos({960 if WIDE else 540},{110 if WIDE else 190})\\fs{84 if WIDE else 92}}}{C['HOOK']}")
hdr = (R.parent / 'roblox-dream/cap2.ass').read_text().split('Dialogue:')[0]
if WIDE: hdr = hdr.replace('PlayResX: 1080', 'PlayResX: 1920').replace('PlayResY: 1920', 'PlayResY: 1080').replace('Lato Black,104,', 'Lato Black,76,').replace(',2,100,140,500', ',2,200,200,90')
(H / 'cap.ass').write_text(hdr + '\n'.join(ev) + '\n'); K = H / 'clips'; draft = '--draft' in sys.argv
def clip(i): return H / 'card' / f'{i}.mp4' if (H / 'card' / f'{i}.mp4').exists() else K / f'{i}.mp4'  # clean 2D end card from endcard.py wins
def frames(f): return int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout.strip().strip(','))
bad = [(e['id'], e['n']) for e in TL if not clip(e['id']).exists() or frames(clip(e['id'])) != e['n']]; assert not bad, bad
(K / 'list.txt').write_text(''.join(f"file '{clip(e["id"])}'\n" for e in TL)); out = ROOT / 'exports' / sys.argv[2]; assert not out.exists() or '--replace' in sys.argv, 'export exists'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', K / 'list.txt', '-i', H / 'mix.wav', '-vf', f"vignette=PI/10,noise=alls=2:allf=t,ass={H / 'cap.ass'}:fontsdir={ROOT / 'shots/bstory/fonts'}", '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-maxrate', '14M', '-bufsize', '28M', '-threads', '8', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', f'{n / 30:.4f}', str(out)], check=True); print(out, round(n / 30, 1), 's', len(ev), 'captions', out.stat().st_size // 2**20, 'MB')
