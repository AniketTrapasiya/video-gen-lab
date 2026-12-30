"""Sound, captions and final file for Scene 2: PYTHONPATH=voicegen/deps:.pydeps python3 shots/roblox-dream/finish2.py [--sound] [--replace]"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; ROOT = H.parents[1]; sys.path.insert(0, str(ROOT / 'audio-lib')); NF = 585
SR, LEN = 48000, NF / 30; N = int(SR * LEN); rng = np.random.default_rng(5)
LINES = [('n1', .35, 1.0, "This is Lumen City. It has no sun, no coal, and no wind. It runs on *DREAMS.*"), ('n2', 7.15, 1.0, "Every night, people sleep. The city takes their dreams, and burns them for *LIGHT.*"),
         ('g1', 13.15, 1.12, "Daddy, what did I dream *ABOUT?*"), ('f1', 15.85, 1.0, "Nobody remembers, sweetheart. Nobody *EVER* does.")]
def pcm(f, pitch): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-af', f'aresample={SR},asetrate={int(SR * pitch)},atempo={1 / pitch:.4f},aresample={SR}', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
from vosk import KaldiRecognizer, Model, SetLogLevel
SetLogLevel(-1); model = Model(str(ROOT / 'voices/stt/vosk-model-small-en-us-0.15')); voice = np.zeros(N, np.float32); words = []
for n, at, pitch, text in LINES:
    a = pcm(H / 'voice2' / f'{n}.wav', pitch); a = a / np.abs(a).max() * .82; i = int(at * SR); voice[i:i + len(a)] += a[:N - i]
    a16 = (np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a) * 32767).astype(np.int16); sh = text.split()
    r = KaldiRecognizer(model, 16000, json.dumps([' '.join(w.strip('*.,!?').lower() for w in sh), '[unk]'])); r.SetWords(True); r.AcceptWaveform(np.concatenate([a16, np.zeros(8000, np.int16)]).tobytes())
    got = [x for x in json.loads(r.FinalResult()).get('result', []) if x['word'] != '[unk]']; assert len(got) == len(sh), (n, [g['word'] for g in got]); words.append([(w, at + g['start'], at + g['end']) for w, g in zip(sh, got)]); print(n, at, round(at + len(a) / SR, 2))
fx = np.zeros((N, 2), np.float32); T = np.arange(N) / SR
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def add(at, a, pan=0.0): i = int(at * SR); a = a[:max(0, N - i)]; fx[i:i + len(a), 0] += a * (1 - max(0, pan)); fx[i:i + len(a), 1] += a * (1 + min(0, pan))
def tt(d): return np.arange(int(d * SR)) / SR
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def whoosh(at, d, v, k=14, pan=0): t = tt(d); add(at, lp(noise(d), k) * np.sin(np.pi * t / d) ** 2 * v, pan)
def ping(at, f, v, dec=5, pan=0): d = tt(1.2); add(at, (np.sin(2 * np.pi * f * d) + .4 * np.sin(4 * np.pi * f * d)) * np.exp(-d * dec) * v, pan)
w1 = tt(7); add(0, lp(noise(7), 30) * (.35 + .25 * np.sin(np.pi * w1 / 7)) * np.minimum(1, (7 - w1) * 3))                       # rushing air of the dive
whoosh(1.2, 1.5, 1.0, 22, -.4); d = tt(1.5); add(1.2, np.sin(2 * np.pi * (95 - 14 * d) * d) * np.sin(np.pi * d / 1.5) * .3, -.3)     # train
whoosh(2.8, 1.0, .9, 10, .2); d = tt(2.4); add(3.2, np.sin(2 * np.pi * np.cumsum(150 + 60 * np.sin(2 * np.pi * .45 * d)) / SR) * np.sin(np.pi * d / 2.4) ** 2 * .22, .3)   # bridge; whale song
for k in range(22): ping(3.9 + k * .055, rng.choice([1319, 1568, 1976, 2349, 2637]), .035, 7, rng.uniform(-.8, .8))                 # cubes scattering
for at in (4.9, 5.05, 5.15): d = tt(.12); add(at, noise(.12) * np.exp(-d * 40) * .4)
d = tt(1.8); add(5.15, sum(np.sin(2 * np.pi * f * d) for f in (110, 220, 330)) * np.exp(-d * 2.2) * .12)                              # title lights
for k in range(26): ping(7.75 + k * .15, 880 * 2 ** (rng.choice([0, 3, 7, 10, 12]) / 12), .03, 6, rng.uniform(-.6, .6))                # the dream travels
d = tt(3.9); add(7.7, np.sin(2 * np.pi * (300 - 45 * d) * d) * .035 * np.sin(np.pi * d / 3.9))
d = tt(.25); add(11.64, noise(.25) * np.exp(-d * 60) * .6); d = tt(1.3); add(11.66, (np.sin(2 * np.pi * 120 * d) + .5 * np.sin(2 * np.pi * 240 * d)) * np.exp(-d * 1.5) * .16)    # street light
for at in (13.0, 13.5, 14.2, 15.1, 16.4, 17.7, 18.9):
    for k in range(3): d = tt(.09); add(at + k * .12, np.sin(2 * np.pi * (3300 + 500 * np.sin(2 * np.pi * 22 * d)) * d) * np.sin(np.pi * d / .09) * .035, .5)                              # morning birds
from fsynth import Band
b = Band(str(ROOT / 'audio-lib' / 'GeneralUser-GS.sf2'), sr=SR)
for ch, p in ((0, 48), (1, 88), (2, 0), (3, 43), (4, 46), (5, 60)): b.prog(ch, p); b.cc(ch, 91, 85, t=0)
for at, d_, c in ((0, 1.75, (57, 64, 72)), (1.75, 1.75, (53, 60, 69)), (3.5, 1.65, (48, 55, 64)), (5.15, 1.85, (55, 62, 71)), (7, 2, (57, 64, 72)), (9, 2.6, (53, 60, 69)), (11.6, 1.5, (48, 55, 64)), (13, 2.8, (53, 60, 69)), (15.8, 2.2, (55, 60, 64)), (18, 1.5, (57, 60, 64))):
    v = 78 if at < 7 else 52 if at < 13 else 42
    for k in c: b.note(0, k, t=at, d=d_, v=v); b.note(1, k + 12, t=at, d=d_, v=v - 22)
    b.note(3, c[0] - 12, t=at, d=d_, v=v)
    if at < 7: b.note(5, c[2], t=at, d=d_, v=70); [b.note(4, c[k % 3] + 12 * (1 + (k // 3) % 2), t=at + k * d_ / 8, d=.4, v=58) for k in range(8)]
    elif at < 13: [b.note(4, c[k % 3] + 12, t=at + k * d_ / 6, d=.5, v=48) for k in range(6)]
for at, k in ((13.3, 69), (14.1, 72), (14.9, 76), (18.55, 74)): b.note(2, k, t=at, d=1.3, v=54)                                    # Kael's unfinished four notes, hidden under the clue
mus = b.render(LEN + 1)[:N]; mus = mus / np.abs(mus).max(); env = np.convolve(np.abs(voice), np.ones(6000) / 6000, 'same'); duck = (1 - .5 * np.clip(env * 10, 0, 1))[:, None]
mix = voice[:, None] + mus * .36 * duck + fx * .55 * (1 - .4 * (1 - duck)); k = int(.12 * SR); mix[-k:] *= np.linspace(1, 0, k)[:, None]; mix /= np.abs(mix).max() / .95
with wave.open(str(H / 'mix2.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
ts = lambda x: f'0:00:{x:05.2f}'; ev = []; ch = []
for L in words:
    cur = []
    for w in L:
        cur.append(w)
        if len(cur) == 3 or w[0].strip('*')[-1] in '.,!?' or '*' in w[0]: ch.append(cur); cur = []
    if cur: ch.append(cur)
for i, c in enumerate(ch):
    a = 0 if i == 0 else c[0][1]; e = c[-1][2] + .35; e = min(e, ch[i + 1][0][1]) if i + 1 < len(ch) else min(e, LEN)
    ev.append(f'Dialogue: 0,{ts(a)},{ts(e)},C,,0,0,0,,' + ('{\\an8\\pos(540,190)}' if 5 < a < 7 else '') + ' '.join('{\\c&H2CD5FF&\\fscx112\\fscy112}' + w.replace('*', '') + '{\\r}' if '*' in w else w for w, _, _ in c))
head = (H / 'cap.ass').read_text().split('Dialogue:')[0]; (H / 'cap2.ass').write_text(head + '\n'.join(ev)); print('\n'.join(e.split(',,0,0,0,,')[1] for e in ev))
if '--sound' in sys.argv: sys.exit()
F = H / 'frames-s02'; miss = [i for i in range(NF) if not (F / f'{i:04d}.png').exists()]; assert not miss, f'{len(miss)} frames missing'
out = ROOT / 'exports/last-human-scene02-vertical.mp4'; assert not out.exists() or '--replace' in sys.argv, 'export exists'
vf = f"vignette=PI/10,noise=alls=4:allf=t,ass={H / 'cap2.ass'}:fontsdir={ROOT / 'shots/bstory/fonts'},fade=t=in:st=0:d=0.15:color=white"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', str(F / '%04d.png'), '-i', str(H / 'mix2.wav'), '-vf', vf, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{LEN}', str(out)], check=True); print(out)
