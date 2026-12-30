"""Sound, captions and final file for Scene 1 (run from the repo root):
PYTHONPATH=voicegen/deps:.pydeps python3 shots/roblox-dream/finish.py   -> exports/last-human-scene01-vertical.mp4 (needs all 420 frames; --sound only mixes)"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; ROOT = H.parents[1]; sys.path.insert(0, str(ROOT / 'audio-lib'))
SR, LEN = 48000, 14.0; N = int(SR * LEN); rng = np.random.default_rng(4)
LINES = [('n1', 0.2, 1.0, "In ten minutes, you will be the only person who *REMEMBERS* this boy."), ('k1', 5.9, 1.14, "Hello? Somebody... wake *UP!*"), ('n2', 10.3, 1.0, "And this is the night they *FORGOT* him.")]
def pcm(f, pitch): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-af', f'aresample={SR},asetrate={int(SR * pitch)},atempo={1 / pitch:.4f},aresample={SR}', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
from vosk import KaldiRecognizer, Model, SetLogLevel
SetLogLevel(-1); model = Model(str(ROOT / 'voices/stt/vosk-model-small-en-us-0.15'))
voice = np.zeros(N, np.float32); words = []
for n, at, pitch, text in LINES:
    a = pcm(H / 'voice' / f'{n}.wav', pitch); a = a / np.abs(a).max() * (0.85 if n[0] == 'n' else 0.75); i = int(at * SR); voice[i:i + len(a)] += a[:N - i]
    a16 = (np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a) * 32767).astype(np.int16)
    sh = text.split(); r = KaldiRecognizer(model, 16000, json.dumps([' '.join(w.strip('*.,!?').lower() for w in sh), '[unk]'])); r.SetWords(True); r.AcceptWaveform(np.concatenate([a16, np.zeros(8000, np.int16)]).tobytes())
    got = [x for x in json.loads(r.FinalResult()).get('result', []) if x['word'] != '[unk]']; assert len(got) == len(sh), (n, got)
    words.append([(w, at + g['start'], at + g['end']) for w, g in zip(sh, got)]); print(n, at, round(at + len(a) / SR, 2))
# ---- effects, stereo
fx = np.zeros((N, 2), np.float32); T = np.arange(N) / SR
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def add(at, a, pan=0.0):
    i = int(at * SR); a = a[:max(0, N - i)]; fx[i:i + len(a), 0] += a * (1 - max(0, pan)); fx[i:i + len(a), 1] += a * (1 + min(0, pan))
def tt(d): return np.arange(int(d * SR)) / SR
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def boom(d, v): t = tt(d); return (np.sin(2 * np.pi * (52 * t - 9 * t * t)) * np.exp(-t * 1.7) + lp(noise(d), 90) * np.exp(-t * 4) * 3) * np.minimum(1, t / .004) * v
wind = lp(noise(LEN), 40)[:N] * (0.5 + 0.3 * np.sin(T * 1.1)) * 0.55; add(0, wind, -.2)                       # wind on an empty street
hum = (np.sin(2 * np.pi * 100 * T) + .5 * np.sin(2 * np.pi * 200 * T)) * 0.018 * (T < 12.8); add(0, hum, .2)    # neon hum, dies with the lights
t = tt(1.6); add(1.1, lp(noise(1.6), 14) * np.sin(np.pi * t / 1.6) ** 2 * .7)                                    # camera whoosh
for k in range(26):                                                                                              # dream lights slipping away
    f = rng.choice([1047, 1319, 1568, 2093, 2637]); d = tt(.9); add(5.3 + k * .17 + rng.uniform(0, .08), np.sin(2 * np.pi * f * d * (1 - .1 * d)) * np.exp(-d * 6) * .05, rng.uniform(-.8, .8))
for k, at in enumerate(np.linspace(10.3, 12.75, 12)):                                                            # lamps clunk off, closer and closer
    d = tt(.3); add(at, (np.sin(2 * np.pi * 130 * d) * np.exp(-d * 25) + noise(.3) * np.exp(-d * 70) * .5) * (.12 + .035 * k), (-1) ** k * .5)
add(12.25, boom(1.7, .35)); add(12.82, boom(1.15, 1.0))                                                          # eyes open; the footstep
d = tt(1.7); f = 48 + 8 * np.sin(2 * np.pi * 5 * d); add(12.2, lp(2 * ((np.cumsum(f) / SR) % 1) - 1, 40) * np.sin(np.pi * d / 1.7) * .5)
# ---- music: Kael's theme, four notes only, over a dark pad
from fsynth import Band
b = Band(str(ROOT / 'audio-lib' / 'GeneralUser-GS.sf2'), sr=SR)
for ch, p in ((0, 48), (1, 52), (2, 0), (3, 43), (4, 47)): b.prog(ch, p); b.cc(ch, 91, 85, t=0)
for at, d, ch in ((0, 5, (45, 52, 57)), (5, 5, (41, 48, 57)), (10, 3.6, (38, 45, 53))):
    for k in ch: b.note(0, k, t=at, d=d, v=62); b.note(1, k + 12, t=at, d=d, v=38)
    b.note(3, ch[0] - 12, t=at, d=d, v=66)
for at, k in ((.5, 69), (1.4, 72), (2.3, 76), (3.4, 74), (7.6, 69), (8.2, 72), (8.8, 76), (9.5, 74)): b.note(2, k, t=at, d=1.4, v=66)
for k in range(12): b.note(0, 57 + (k % 2), t=10.4 + k * .2, d=.18, v=50 + k * 5)
mus = b.render(LEN + 1)[:N]; mus = mus / np.abs(mus).max()
env = np.convolve(np.abs(voice), np.ones(6000) / 6000, 'same'); duck = (1 - .55 * np.clip(env * 10, 0, 1))[:, None]
mix = voice[:, None] + mus * .34 * duck + fx * .62 * (1 - .4 * (1 - duck)); mix[int(13.9 * SR):] *= np.linspace(1, 0, N - int(13.9 * SR))[:, None]; mix /= np.abs(mix).max() / .95
with wave.open(str(H / 'mix.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
# ---- captions: one to three words, key word yellow; the first is on screen from frame 0
ts = lambda x: f'0:00:{x:05.2f}'; ev = []; ch = []
for L in words:
    cur = []
    for w in L:
        cur.append(w)
        if len(cur) == 3 or w[0].strip('*')[-1] in '.,!?' or '*' in w[0]: ch.append(cur); cur = []
    if cur: ch.append(cur)
for i, c in enumerate(ch):
    a = 0 if i == 0 else c[0][1]; e = c[-1][2] + .35; e = min(e, ch[i + 1][0][1]) if i + 1 < len(ch) else e
    txt = ' '.join('{\\c&H2CD5FF&\\fscx112\\fscy112}' + w.strip('*').replace('*', '') + '{\\r}' if '*' in w else w for w, _, _ in c)
    ev.append(f'Dialogue: 0,{ts(a)},{ts(e)},C,,0,0,0,,{txt}')
(H / 'cap.ass').write_text('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: C,Lato Black,104,&H00FFFFFF,&H00100810,&H80000000,0,1,7,3,2,100,140,500\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n' + '\n'.join(ev))
print('\n'.join(ev))
if '--sound' in sys.argv: sys.exit()
miss = [i for i in range(420) if not (H / 'frames-v' / f'{i:04d}.png').exists()]; assert not miss, f'{len(miss)} frames missing'
out = ROOT / 'exports/last-human-scene01-vertical.mp4'; assert not out.exists() or '--replace' in sys.argv, 'export exists'
vf = f"vignette=PI/10,noise=alls=4:allf=t,ass={H / 'cap.ass'}:fontsdir={ROOT / 'shots/bstory/fonts'},fade=t=out:st=13.75:d=0.2:color=white"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', str(H / 'frames-v/%04d.png'), '-i', str(H / 'mix.wav'), '-vf', vf, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', '-t', '14', str(out)], check=True); print(out)
