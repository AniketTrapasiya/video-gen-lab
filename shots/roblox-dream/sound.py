"""Sound for Scenes 3-19. From the repo root, PYTHONPATH=voicegen/deps:.pydeps python3 shots/roblox-dream/sound.py words|music|fx|voice|mix
Each step saves its own file in snd/, so the steps can run side by side; mix joins them into mix3.wav."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; ROOT = H.parents[1]; sys.path[:0] = [str(ROOT / 'audio-lib'), str(H)]; O = H / 'snd'; O.mkdir(exist_ok=True)
SR = 48000; TL = json.load(open(H / 'timeline.json')); A = {e['id']: e['start'] / 30 for e in TL}; D = {e['id']: e['n'] / 30 for e in TL}; LEN = (TL[-1]['start'] + TL[-1]['n']) / 30; N = int(LEN * SR); rng = np.random.default_rng(5)
CAST = dict(N=1.0, KAEL=1.14, LYRA=1.12, WREN=.94, WRENY=1.0, BROCK=1.12, YBROCK=1.3, ENGINE=.92, GIRL=1.12, CHILD=1.2, HOLLOW=.8)
def pcm(f, pitch=1.0, sr=SR): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-af', f'aresample={sr},asetrate={int(sr * pitch)},atempo={1 / pitch:.4f},aresample={sr}', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def fconv(x, ir): n = len(x) + len(ir) - 1; m = 1 << (n - 1).bit_length(); return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:n]
def band(x, lo=0, hi=1e9): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
def room(sec, bright=5000): t = np.arange(int(sec * SR)) / SR; q = rng.standard_normal((2, len(t))) * np.exp(-t * 6.9 / sec); q = np.stack([band(k, 150, bright) for k in q]); return q / np.sqrt((q ** 2).sum(1))[:, None]
def wet(x, sec, k, bright=5000): R = room(sec, bright); d = np.concatenate([x, np.zeros(R.shape[1] - 1)]); return d[:, None] * (1 - k * .4) + np.stack([fconv(x, r) for r in R], 1) * k
def tt(d): return np.arange(int(d * SR)) / SR
class Bus:
    def __init__(s): s.b = np.zeros((N + SR * 6, 2), np.float32)
    def add(s, at, a, v=1.0, pan=0.0):
        i = max(0, int(at * SR)); a = np.asarray(a); a = np.repeat(a[:, None], 2, 1) if a.ndim == 1 else a; a = a[:len(s.b) - i]; s.b[i:i + len(a)] += (a * v * np.array([1 - max(0, pan), 1 + min(0, pan)])).astype(np.float32)
    def save(s, name): np.save(O / name, s.b[:N])

# ------------------------------------------------------------------ words
def words():
    from vosk import KaldiRecognizer, Model, SetLogLevel
    SetLogLevel(-1); model = Model(str(ROOT / 'voices/stt/vosk-model-small-en-us-0.15')); out = []; bad = []
    for e in TL:
        for l in e['lines']:
            sh = l['text'].split(); f = H / 'v' / f"{l['id']}.wav"; f = f if f.exists() else H / 'v' / f"{l['id']}_0.wav"; a = pcm(f, 1.0, 16000); dur = len(a) / 16000; key = [w.strip("*.,!?").lower().replace('kael', 'kale') for w in sh]
            r = KaldiRecognizer(model, 16000, json.dumps([' '.join(key), '[unk]'])); r.SetWords(True); r.AcceptWaveform(np.concatenate([(a * 32767).astype(np.int16), np.zeros(8000, np.int16)]).tobytes()); got = [x for x in json.loads(r.FinalResult()).get('result', []) if x['word'] != '[unk]']; at = A[e['id']] + l['at']
            if [g['word'] for g in got] == key: t = [(g['start'], g['end']) for g in got]
            else: bad.append(l['id']); c = np.cumsum([0] + [len(k) + 2 for k in key]) / sum(len(k) + 2 for k in key) * dur; t = list(zip(c[:-1], c[1:]))
            out.append(dict(shot=e['id'], who=l['who'], words=[(w, round(at + p, 3), round(at + q, 3)) for w, (p, q) in zip(sh, t)]))
    json.dump(out, open(O / 'words.json', 'w')); print(len(out), 'lines; timed by length only:', bad)

# ------------------------------------------------------------------ voices
def voice():
    dry, b = np.zeros(N, np.float32), Bus()
    for e in TL:
        s = e['scene']
        for l in e['lines']:
            at = A[e['id']] + l['at']; w = l['who']
            if w == 'HOLLOW':
                mixd = np.zeros(int(4 * SR)); 
                for k, p in enumerate((.8, .62, .9, .7, 1.0, .75)):
                    f = H / 'v' / f"{l['id']}_{k}.wav"
                    if f.exists(): a = pcm(f, p); a = a / np.abs(a).max(); i = int(.02 * k * SR); mixd[i:i + len(a)] += a * (1, .45, .25, .3, .2, .35)[k]
                mixd = np.tanh(mixd * .9); g = tt(4); mixd += np.sin(2 * np.pi * 41 * g + 3 * np.sin(2 * np.pi * 27 * g)) * np.convolve(np.abs(mixd), np.ones(4800) / 4800, 'same') * .4; b.add(at, wet(mixd, 2.2, .3, 3500), .55 if e['id'] != '13C' else .42); i = int(at * SR); dry[i:i + len(mixd)] += mixd[:N - i] * .5; continue
            a = pcm(H / 'v' / f"{l['id']}.wav", CAST[w]); a = band(a, 75); a = a / np.sqrt(np.mean(a[np.abs(a) > .05 * np.abs(a).max()] ** 2)) * .15; a = np.tanh(a * 1.15) / 1.15
            if w == 'ENGINE': t = np.arange(len(a)) / SR; k = int(.011 * SR); a = .7 * a + .3 * a * np.sin(2 * np.pi * 62 * t); a[k:] += .4 * a[:-k]; x = wet(a, 2.0, .35)
            elif w == 'N': x = a
            elif e['id'] in ('18D', '18E'): x = wet(a, 1.8, .22 if w == 'KAEL' else .1)
            elif e['id'] == '19E': x = wet(band(a, 120, 1500), 2.4, .5) * 1.5
            elif s in (9, 14, 15, 16): x = wet(a, 1.8, .16)
            elif s in (3,): x = wet(a, 1.6, .15)
            else: x = wet(a, .5, .08)
            b.add(at, x, 1.35 if s in (8, 12) else 1); i = int(at * SR); dry[i:i + len(a)] += a[:N - i]
    b.save('voice.npy'); np.save(O / 'dry.npy', dry); print('voice peak', np.abs(b.b).max())

# ------------------------------------------------------------------ effects
def fx():
    b = Bus(); at = lambda sh, t: A[sh] + t
    ns = lambda d: rng.standard_normal(int(d * SR))
    def boom(d=2.2, f=46): t = tt(d); return np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-t * 9)) / 9 * 3)) * np.exp(-t * 2.6) + band(ns(d), 20, 260) * np.exp(-t * 6) * 1.6
    def thud(d=.35): t = tt(d); return np.sin(2 * np.pi * (70 * t + 4 * (1 - np.exp(-t * 30)))) * np.exp(-t * 14) + band(ns(d), 60, 900) * np.exp(-t * 32) * .9
    def whoosh(d=.8, lo=250, hi=2600): t = tt(d); return band(ns(d), lo, hi) * np.sin(np.pi * t / d) ** 2 * 1.6
    def ping(f=1568, d=1.4, k=4.5): t = tt(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)) * np.exp(-t * k)
    def click(hi=5000): t = tt(.05); return band(ns(.05), 700, hi) * np.exp(-t * 110) * 2
    def tick(f): t = tt(.09); return np.sin(2 * np.pi * f * t) * np.exp(-t * 55) + band(ns(.09), 900, 6000) * np.exp(-t * 90)
    def cubes(d, n, lo=180, hi=900):       # a crowd of blocks knocking together
        x = np.zeros(int((d + .2) * SR))
        for _ in range(n): i = int(rng.uniform(0, d) * SR); q = tick(rng.uniform(lo, hi)) * rng.uniform(.2, .8); x[i:i + len(q)] += q
        return x
    def bed(sh0, sh1, x_, v, fade=.4):
        a_, z_ = A[sh0], A[sh1] + D[sh1]; d = z_ - a_; x = x_(d); m = len(x); e = np.minimum(1, np.minimum(np.arange(m), m - np.arange(m)) / (fade * SR)); b.add(a_, x * e[:, None] if x.ndim == 2 else x * e, v)
    def stereo(lo, hi, mod=0.0, rate=.2): return lambda d: np.stack([band(ns(d), lo, hi) * (1 - mod + mod * np.sin(2 * np.pi * rate * tt(d) + p)) for p in (0, 1.2)], 1)
    def rain(d): return stereo(1800, 9000)(d) * .5 + stereo(300, 1200)(d) * .25
    def hum(*fs): return lambda d: sum(np.sin(2 * np.pi * f * tt(d) + k) / (k + 1) for k, f in enumerate(fs)) * (1 + .15 * np.sin(2 * np.pi * .3 * tt(d)))
    wind = stereo(150, 700, .5, .13); rumble = stereo(22, 110, .4, .5); city = stereo(80, 320, .2, .1)
    # beds
    bed('3A', '3D', stereo(120, 500, .1), .05); bed('4A', '4D', rain, .11); bed('5A', '5E', wind, .055); bed('5A', '6A', city, .04); bed('6C', '6D', wind, .07); bed('7A', '7C', wind, .045); bed('7C', '7E', rumble, .32); bed('8A', '8E', rumble, .35); bed('8F', '9A', stereo(200, 1800, .3, .8), .3)
    bed('9B', '9E', hum(55, 82.5, 110, 165), .06); bed('10A', '10F', stereo(500, 3000, .6, .17), .02); bed('11B', '11D', hum(120, 240, 360), .012); bed('12A', '12F', rumble, .3); bed('14A', '14F', rumble, .3); bed('14A', '16A', hum(55, 82.5, 110), .05); bed('16A', '16C', hum(55, 110, 220, 330), .07); bed('17A', '17F', stereo(1500, 5000, .5, .4), .008); bed('18A', '18F', wind, .045); bed('19A', '19C', hum(41, 62, 82), .06); bed('19D', '19E', wind, .04)
    def seq(sh, items):
        for t, x, v, *p in items: b.add(at(sh, t), x, v, p[0] if p else 0)
    def steps(sh, a, z, rate=5.2, v=.16):
        for k in range(int((z - a) * rate)): b.add(at(sh, a + k / rate), thud(.12), v, .25 * (-1) ** k)
    def birds(sh, n, v=.05):
        for _ in range(n):
            s0 = rng.uniform(0, D[sh] - .6); f = rng.uniform(2700, 4200); p = rng.uniform(-.8, .8)
            for k in range(rng.integers(2, 5)): t = tt(.09); b.add(at(sh, s0 + k * .12), np.sin(2 * np.pi * (f + 500 * np.sin(2 * np.pi * 22 * t)) * t) * np.sin(np.pi * t / .09), v, p)
    def sparkle(sh, a, z, n, v=.05, lo=0):
        for _ in range(n): b.add(at(sh, rng.uniform(a, z)), ping(rng.choice([1047, 1319, 1568, 1976, 2093, 2637, 3136]) * 2 ** lo, 1.2, 5), v * rng.uniform(.4, 1), rng.uniform(-.8, .8))
    clap = lambda: band(ns(.06), 700, 4500) * np.exp(-tt(.06) * 80) * 2
    for k in range(70): b.add(at('3A', 5.0) + rng.uniform(0, 4.3), clap(), rng.uniform(.05, .13), rng.uniform(-.8, .8))
    alarm = lambda f=300, d=.5: np.sign(np.sin(2 * np.pi * f * tt(d))) * np.minimum(1, (d - tt(d)) * 20) * .4
    sparkle('3A', .6, 5, 14, .04); seq('3B', [(2.3, alarm(180, .55), .2), (5.0, thud(), .5)]); seq('3C', [(.9, thud(.2), .15), (1.5, thud(.2), .13), (2.1, thud(.2), .11)]); seq('3D', [(k * .7, thud(.2), .16) for k in range(3)])
    seq('4A', [(k * .95 + .35, thud(), .5) for k in range(5)]); seq('4B', [(.55, thud(), .8), (.6, cubes(.5, 14, 90, 300), .5), (.9, thud(), .6)]); seq('4C', [(5.4, ping(880, .8, 7), .08)]); seq('4D', [(1.0, ping(1175, .8, 7), .07)])
    seq('5A', [(1.2, whoosh(.6), .2), (1.9, thud(), .5)]); seq('5C', [(1.2 + k * .35, click(), .12) for k in range(4)]); sparkle('5D', .5, 3, 7, .06)
    seq('6A', [(.4 + k * .9, ping(196, 2.4, 1.5), .22) for k in range(6)]); w = D['6B'] / 5; seq('6B', [(.55, thud(), .9), (.6, cubes(.5, 10), .4), (w + .5, thud(), .8), (w + .5, whoosh(.3, 200, 900), .4), *[(2 * w + .4 + k * .11, thud(.2), .5, -.5 + k * .2) for k in range(6)], (3 * w, whoosh(1.8, 200, 3000), .7), (3 * w + .5, np.sin(2 * np.pi * np.cumsum(np.linspace(1900, 900, int(1.4 * SR))) / SR) * np.exp(-tt(1.4)), .1), (D['6B'] - .35, boom(1.4), .9)])
    seq('6C', [(1.0, whoosh(.4), .2), (1.5, thud(.3), .5)]); steps('7A', 0, 3.2); steps('7B', 0, .8); seq('7C', [(.5, boom(2.4, 34), .7), (3.6, boom(2.4, 34), .8), (5.4, cubes(1, 40, 90, 400), .4)]); seq('7D', [(.2, band(ns(1.4), 250, 1400) * np.sin(np.pi * tt(1.4) / 1.4) ** 2, .35)])
    seq('7E', [(0, whoosh(.6), .4), (.6, thud(), .5), (3.2, boom(1.5, 36), .7), (3.3, cubes(3, 60, 90, 420), .4), (6.0, thud(), .8)])
    steps('8A', 0, 6); seq('8A', [(.1, boom(), .8), (.6, cubes(4.8, 90, 90, 420), .4), (2.1, whoosh(.7), .6), (3.6, whoosh(.6), .5)]); steps('8B', 0, 3.1, 5.6); seq('8B', [(.6, cubes(2.6, 60, 120, 700), .55), (3.1, boom(), .8), (4.0, whoosh(1.0, 90, 900), .9), (4.9, boom(1.4), 1.0)])
    seq('8C', [(0, cubes(1.5, 60, 150, 900), .5), (1.5, cubes(3.1, 50, 150, 700), .2), (.1, whoosh(1.4, 120, 1500), .6), (5.6, whoosh(.9), .5)]); steps('8D', 0, 4.8, 5.6); seq('8D', [(0, whoosh(3, 90, 900), .5), (3, whoosh(3, 90, 900), .5), (4.4, whoosh(1.0), .6), (5.6, thud(), .8)]); seq('8E', [(.2, thud(), .7), (1.6, thud(.2), .3), (2.6, whoosh(.9), .3), (4.0, thud(), .5), (4.7, boom(2.5, 32), .9)]); seq('8F', [(0, boom(3, 40), 1.2), (.1, cubes(2.4, 90, 90, 500), .7), (1.0, whoosh(3, 200, 2400), .5)])
    seq('9A', [(2.3, thud(), .8), (2.35, np.sin(2 * np.pi * 82 * tt(1.2)) * np.exp(-tt(1.2) * 3), .3), (3.8, click(), .6), (3.8, whoosh(.9), .6), (4.7, thud(.4), .9)]); seq('9C', [(.3 + k * .42, thud(.2), .25) for k in range(6)] + [(.3 + k * .42, ping(659 * 2 ** (k / 6), .9, 6), .06) for k in range(6)] + [(2.4, boom(1.4, 60), .5), (2.4, whoosh(1.1, 100, 900), .4)]); seq('9E', [(.75, boom(3, 50), .8), (.8, whoosh(1.4, 200, 5000), .5), (7.1, whoosh(.8), .5), (8.0, ping(1047, 2, 2), .25)]); sparkle('9E', 1, 8.2, 26, .05)
    whale = lambda d=2.4, f=150: np.sin(2 * np.pi * np.cumsum(f + 70 * np.sin(2 * np.pi * .45 * tt(d))) / SR) * np.sin(np.pi * tt(d) / d) ** 2
    seq('10A', [(0, whoosh(3.4, 200, 2600), .6), (3.4, whoosh(.4, 90, 700), .8), (4.2, thud(.4), .5), (5.4, thud(.4), .35), (5.0, whale(), .2, .4)]); sparkle('10A', 3.4, 9, 18, .05, -1); seq('10C', [(k * 1.1 + .1, whoosh(.5), .25) for k in range(3)] + [(k * 1.1 + .15, click(2500), .4) for k in range(3)]); seq('10D', [(2.1, whoosh(1.6, 120, 700), .15), (4.0, thud(.3), .5)]); seq('10E', [(.6, whoosh(1.4), .5), (2.6, thud(.4), .5), (2.9, whale(3), .35), (5.8, whale(2.4, 190), .25)]); seq('10F', [(1.0, click(2500), .4), (1.0, whoosh(.5), .2), (3.2, thud(.3), .55)]); seq('11A', [(3.7, click(2500), .4), (3.8, whoosh(1.1, 300, 5000), .3)]); seq('11B', [(k * .57, click(6000), .07) for k in range(12)]); seq('11E', [(3.95, boom(2, 40), 1.0), (4.0, ping(110, 2.5, 1.5), .4)])
    seq('12A', [(.5, boom(), 1.0), (1.2, boom(), .9), (.4, cubes(3.6, 130, 80, 380), .6)]); seq('12B', [(0, whoosh(3.5, 90, 1200), .6), (3.3, whoosh(3.6, 90, 1200), .6), (0, cubes(6.6, 110, 100, 600), .4)] + [(k * .32, click(2200), .3) for k in range(21)]); steps('12C', 0, 2.2, 5.8); seq('12C', [(2.3, whoosh(.9), .5), (3.3, boom(), 1.0), (3.3, cubes(1.6, 90, 120, 700), .8), (3.3, ping(330, 1.6, 3), .4), (4.4, cubes(1.6, 60, 90, 400), .5)])
    seq('12D', [(0, whoosh(1.0, 60, 500), .8), (1.0, boom(3, 38), 1.4), (1.05, cubes(3, 140, 90, 500), .8), (5.1, whoosh(.8), .4)]); steps('12D', 1.9, 6.6, 3); seq('12E', [(.4, whale(1.6, 210), .5), (1.7, boom(2.5), 1.4), (1.7, cubes(1.8, 90, 90, 500), .7), (3.8, boom(1.4, 70), .9), (3.8, ping(1319, 2.4, 2), .35), (3.85, ping(1976, 2, 3), .3), (5.4, whoosh(2, 50, 500), .8)]); seq('12F', [(.9, thud(.4), 1.0), (.9, cubes(.8, 30, 200, 1400), .6), (1.4, boom(1.8, 36), .9)]); snap = lambda: band(ns(.12), 900, 9000) * np.exp(-tt(.12) * 60) * 2; seq('12G', [(1.2, snap(), .6), (2.6, snap(), .7), (.1, np.sin(2 * np.pi * np.cumsum(np.linspace(180, 260, int(3.6 * SR))) / SR) * .4 * np.linspace(0, 1, int(3.6 * SR)), .12)])
    sparkle('13A', .8, 6, 44, .06); sparkle('13B', 0, 7, 20, .04); sparkle('13D', 0, 5.5, 24, .045); seq('13C', [(2.6, ping(523, 2.4, 2), .2), (.2, boom(2.4, 30), .4)]); seq('13D', [(.4, cubes(2.2, 40, 90, 350), .35), (3.4, thud(.4), .4)])
    seq('14A', [(.85, thud(.4), .9)] + [(k * .9, alarm(420), .1) for k in range(7)] + [(2.6 + k * .5, ping(330 - 20 * k, .8, 5), .12) for k in range(7)]); seq('14B', [(L_ - .6, whoosh(1.2, 80, 600), .4) for L_ in (5.2,)] + [(5.8, thud(.4), .5)]); hb = lambda: np.concatenate([thud(.22), np.zeros(int(.06 * SR)), thud(.3) * .7]); seq('14C', [(2.6 + k * 1.0, hb(), .5) for k in range(5)]); seq('14F', [(.3, whoosh(1, 60, 500), .7), (1.4, boom(3, 34), 1.2), (1.4, cubes(2, 110, 80, 400), .7), (2.9, np.sin(2 * np.pi * 48 * tt(4) + 2 * np.sin(2 * np.pi * 5 * tt(4))) * np.sin(np.pi * tt(4) / 4), .25)])
    seq('15D', [(3.1, ping(1319, 2, 3), .1), (5.9, click(3000), .1)]); seq('15E', [(1.3, whoosh(.6, 400, 2500), .15), (6.0, thud(.3), .12)]); seq('15F', [(3.0, thud(.4), .8), (3.02, np.sin(2 * np.pi * 131 * tt(1.6)) * np.exp(-tt(1.6) * 2.6), .25)] + [(2.0 + k * .45, thud(.2), .2) for k in range(3)]); seq('16A', [(.2, whoosh(.9, 300, 6000), .35), (6.6, boom(1.6, 60), .5), (6.6, ping(1047, 2, 2), .2)]); w = D['16B'] / 4; [sparkle('16B', k * w + .3, k * w + 1.4, 10, .05) for k in range(4)]
    c = D['16C'] * .62; seq('16C', [(0, whoosh(c + .3, 200, 6000) * np.linspace(.3, 1.4, int((c + .3) * SR)), .7), (c + .45, whoosh(.3), .3), (c + .85, thud(.4), 1.0), (c + .85, ping(784, 2, 2.5), .25)]); seq('16D', [(.4, cubes(3.8, 130, 200, 1200) * np.linspace(.3, 1, int(4.0 * SR)), .5), (.3, np.sin(2 * np.pi * np.cumsum(np.linspace(60, 240, int(4.2 * SR))) / SR) * np.linspace(0, 1, int(4.2 * SR)) ** 2, .2)]); sparkle('16D', 6.7, 9, 34, .06); sparkle('16E', 2.8, 6, 16, .05)
    birds('17A', 9); birds('17B', 7); birds('17C', 5); birds('17E', 4, .03); birds('17F', 5); sparkle('17A', .7, 3.4, 16, .06); steps('17A', 3.8, 4.9); steps('17B', 0, 2.1, 2.6, .1); seq('17C', [(.75, thud(), .4), (1.05, thud(), .6), (1.15, thud(), .5), (4.0, thud(.2), .2)]); seq('17E', [(1.2, tick(1400), .1), (1.6, tick(1500), .1), (3.3, thud(.2), .3)])
    seq('18C', [(1.4, click(3000), .06), (3.0, ping(1047, 3, 1.6), .16)]); sparkle('18C', 2.8, 5, 18, .06); sparkle('18D', 0, 3, 22, .05); sparkle('18E', 0, 10, 14, .025); seq('18E', [(3.0, whoosh(.8), .15), (4.05, thud(.3), .3)]); sparkle('18F', 2, 6, 22, .045)
    for k in range(5): b.add(at('18F', 6.9 + k * .62), wet(pcm(H / 'v' / '18F0.wav', 1.12 * .94 ** k), 3.4, .8, 2600 - 380 * k), .5 * .62 ** k)     # her call goes down and down
    seq('19A', [(0, whoosh(2.6, 200, 2400), .5), (3.6, ping(523, 3, 1.6), .25)]); beep = lambda: np.sin(2 * np.pi * 880 * tt(.13)) * np.minimum(1, (.13 - tt(.13)) * 40); seq('19B', [(q, x, v) for q in (1.6, 2.9, 3.9, 4.8, 5.6, 6.4, 7.2) for x, v in ((beep(), .1), (hb(), .45))] + [(5.85 + k * .42, click(4000), .3) for k in range(4)]); seq('19C', [(1.2, cubes(1.4, 24, 500, 1600), .25), (2.75, thud(.4), .8), (2.8, ping(1319, 3, 1.6), .22)]); seq('19D', [(.3, whoosh(1.2, 150, 1200), .2), (4.6, ping(1047, 2.4, 2), .12)]); knock = lambda: band(thud(.25), 90, 2000); seq('19E', [(q, knock(), 1.0) for q in (.7, 1.1, 1.5)] + [(1.9 + k * .6, thud(.2), .16) for k in range(5)]); seq('19F', [(.3, click(2500), .5), (.55, thud(.2), .3)]); sparkle('19G', 0, 2, 8, .03)
    b.save('fx.npy'); print('fx peak', np.abs(b.b).max())

# ------------------------------------------------------------------ music
def music():
    from fsynth import Band
    b = Band(str(ROOT / 'audio-lib' / 'GeneralUser-GS.sf2'), sr=SR); P = dict(str_=(0, 48), trem=(1, 44), piano=(2, 0), bass=(3, 43), harp=(4, 46), horn=(5, 60), choir=(6, 52), stac=(7, 45), pad=(8, 88), box=(10, 10), brass=(11, 61), cello=(12, 42), taiko=(13, 116), ooh=(14, 53), cel=(15, 8)); [(b.prog(c, p), b.cc(c, 91, 90 if n not in ('taiko', 'stac') else 45, t=0)) for n, (c, p) in P.items()]
    n = lambda i, k, t, d, v: b.note(P[i][0], int(k), t=float(t), d=float(d), v=int(max(1, min(127, v))))
    Z = lambda sh, t=0.0: A[sh] + t; End = lambda sh: A[sh] + D[sh]
    Am, F, C, G, Dm, E, Bb, Em, Gm = (57, 60, 64), (53, 57, 60), (55, 60, 64), (55, 59, 62), (57, 62, 65), (56, 59, 64), (58, 62, 65), (55, 59, 64), (55, 58, 62); root = {Am: 45, F: 41, C: 48, G: 43, Dm: 38, E: 40, Bb: 46, Em: 40, Gm: 43}
    THEME = (69, 72, 76, 74)
    def theme(t, inst='piano', gap=.75, v=66, up=0): [n(inst, k + up, t + i * gap, gap * 1.8, v) for i, k in enumerate(THEME)]
    def run(a, z, chords, bar, f):
        k = 0; t = a
        while t < z - .2: d = min(bar, z - t); f(t, d, chords[k % len(chords)], k, (t - a) / (z - a)); t += bar; k += 1
    def tender(a, z, v=1.0, ch=(Am, F, C, G), bar=2.6): run(a, z, ch, bar, lambda t, d, c, k, u: ([n('str_', q, t, d, 40 * v) for q in c], n('bass', root[c] , t, d, 36 * v), [n('piano', (c + (c[0] + 12, c[1] + 12, c[0] + 12))[i], t + i * bar / 6, bar / 3, 50 * v - (i % 2) * 8) for i in range(6) if i * bar / 6 < d]))
    def sad(a, z, v=1.0, ch=(Am, Em, F, C, Dm, Am, F, E), bar=3.4): run(a, z, ch, bar, lambda t, d, c, k, u: ([n('str_', q, t, d, 36 * v) for q in c], n('cello', c[(k * 2) % 3], t, d, 56 * v), [n('piano', q, t + i * .02, bar, 44 * v) for i, q in enumerate((root[c], c[1] + 12))], n('piano', c[2] + 12, t + bar / 2, bar / 2, 40 * v) if d > bar / 2 else 0))
    def wonder(a, z, v=1.0, ch=(C, G, Am, F), bar=2.2): run(a, z, ch, bar, lambda t, d, c, k, u: ([n(i, q + o, t, d, w * v) for q in c for i, o, w in (('str_', 0, 50), ('choir', 12, 40), ('pad', 0, 34))], n('bass', root[c], t, d, 48 * v), [n('harp', c[i % 3] + 12 * (1 + (i // 3) % 2), t + i * bar / 8, .7, (54 - 5 * (i % 2)) * v) for i in range(8) if i * bar / 8 < d], [n('cel', c[(i * 2) % 3] + 24, t + i * bar / 4 + bar / 8, .8, 40 * v) for i in range(4) if (i + .5) * bar / 4 < d]))
    def tension(a, z, v=1.0): run(a, z, (Am, Am, F, E), 2.0, lambda t, d, c, k, u: ([n('trem', q - 12, t, d, (40 + 24 * u) * v) for q in c], n('bass', root[c] - 12 if root[c] > 40 else root[c], t, d, 56 * v), [n('stac', root[c] + 12, t + i * .5, .2, (46 + 20 * u) * v) for i in range(4) if i * .5 < d]))
    def drone(a, z, v=1.0): [n(i, k, a, z - a, w * v) for i, k, w in (('bass', 33, 50), ('trem', 57, 26), ('pad', 45, 40), ('trem', 58, 14))]
    def chase(a, z, ch, bpm=152, v=1.0, big=False):
        B = 60 / bpm
        def f(t, d, c, k, u):
            r = root[c]
            for i in range(16):
                if i * B / 4 * 1.0 >= d: break
                q = (r + 12, r + 12, c[0], r + 12, c[1], r + 12, c[2], c[1])[i % 8]; n('stac', q, t + i * B / 2 * .5, .16, (74 if i % 4 == 0 else 56) * v)
            for i, w in ((0, 100), (.75, 70), (1.5, 84), (2, 96), (3, 80), (3.5, 74)):
                if i * B < d: n('taiko', 40 + (i % 1 > 0) * 5, t + i * B, .6, w * v)
            n('bass', r - 12 if r > 40 else r, t, d, 84 * v); [n('str_', q + 12, t, d, 62 * v) for q in c]
            if big: [n('brass', q, t, min(d, B * 2.6), 74 * v) for q in c]; [n('choir', q + 12, t, d, 78 * v) for q in c]
            elif k % 2: [n('horn', q, t, d, 62 * v) for q in c[:2]]
        run(a, z, ch, B * 4, f)
    def rise(a, z, v=1.0): m = 10; [n('trem', 45 + i * 2, a + i * (z - a) / m, (z - a) / m * 1.3, (34 + 6 * i) * v) for i in range(m)]; [n('str_', 57 + i, a + i * (z - a) / m, (z - a) / m * 1.2, (30 + 6 * i) * v) for i in range(m)]
    def hit(t, c=Am, v=110): [n(i, q + o, t, 1.6, v) for q in c for i, o in (('brass', -12), ('str_', 0))]; n('taiko', 36, t, 2, 120); n('bass', root[c] - 12, t, 2, 110)
    wonder(0, Z('3B', 2.2), .62); theme(Z('3C', 3.0 - .1) + 2.4 - 1.6, v=0) if False else None; theme(Z('3C', .1), v=50, gap=.8); tender(Z('3D'), End('4A'), .8); tension(Z('4B'), End('4B'), .7); tender(Z('4C'), End('4D'), .75, (F, C, Dm, G)); tender(Z('5A'), End('5C'), .85); theme(Z('5D', .3), 'cel', .8, 60); tender(Z('5D'), End('5E'), .7, (F, G, C, Am))
    drone(Z('6A'), Z('6B'), .9); tension(Z('6B'), End('6B') - .4, 1.0); drone(Z('6D', 1), End('7A'), .7); sad(Z('7B'), End('7B'), .8); tension(Z('7C'), End('7C') - .3, 1.0); tension(Z('7E'), End('7E'), 1.0); hit(Z('8A')); chase(Z('8A'), Z('8B', 4.6), (Am, F, Dm, E)); drone(Z('8C'), Z('8C', 5.4), 1.1); chase(Z('8C', 5.4), Z('8E', 4.2), (Am, F, G, E), 158); drone(Z('8E', 4.3), End('8E'), 1.3); hit(Z('8F'), Dm)
    tension(Z('9A'), Z('9A', 4.6), .8); drone(Z('9B'), End('9D'), .8); [n('cel', k, Z('9B', 2.6 + i * 1.1), 1.4, 46) for i, k in enumerate((69, 76, 72, 71, 69, 76, 77, 76, 72, 71, 69))]; rise(Z('9E', .6), Z('9E', 7.2), .9); wonder(Z('9E', 7.2), End('10A'), 1.15); wonder(Z('10B'), End('10B'), .8, (F, C, G, Am)); wonder(Z('10C'), Z('10C', 3.0), .9); sad(Z('10C', 3.0), End('10D'), .85); wonder(Z('10E'), Z('10F', 1.0), 1.1); tender(Z('10F', 1), End('10F'), .7)
    theme(Z('11A', .3), 'box', .95, 80, 12); sad(Z('11B'), Z('11E', 3.8), .8); hit(Z('11E', 3.95), Gm); chase(Z('12A', .5), End('12A'), (Dm, Bb), 100, 1.0, True); chase(Z('12B'), End('12D'), (Dm, Bb, Gm, E), 160, 1.0, True); chase(Z('12E'), Z('12E', 5.2), (Dm, F, C, Gm), 160, 1.05, True); rise(Z('12E', 5.2), Z('12F', .9), .9); tension(Z('12F', 1.0), End('12F') - .3, 1.1)
    wonder(Z('13A', .8), End('13A'), .8, (F, Am, C, G), 3.0); sad(Z('13B'), End('13C'), .9, (F, C, Am, G)); wonder(Z('13D'), End('13D'), .7, (F, C), 2.8); tension(Z('14A'), End('14A'), 1.0); sad(Z('14B'), Z('14C', 2.4), .8); [n('piano', k, Z('14C', 3.0 + i * 1.5), 2.4, 44) for i, k in enumerate((57, 64, 60))]; sad(Z('14D'), End('14E'), .85); rise(Z('14F'), Z('14F', 1.4), .8); sad(Z('14F', 1.4), End('14F'), 1.25, (Dm, Am, F, E))
    sad(Z('15A'), End('15C'), .85); theme(Z('15D', .2), 'piano', .8, 52); sad(Z('15D', 3.4), End('15E'), .8, (F, C, Dm, E)); drone(Z('16A'), Z('16A', 4), .8); rise(Z('16A', 4), End('16A'), 1.0); sad(Z('16B'), End('16B'), 1.0, (F, G, Am, C), 1.875); rise(Z('16C'), End('16C') - .5, 1.2); rise(Z('16D'), Z('16D', 4.5), 1.2)
    wonder(Z('16D', 6.6), End('16D'), 1.4, (C, F), 1.6); [n('piano', k, Z('16E', .2 + i * .9), 2.4, 46) for i, k in enumerate((72, 71, 69, 64))]; wonder(Z('17A'), End('17B'), .9, (C, G, F, C)); tender(Z('17C'), End('17C') - .2, .9, (F, C, G, C)); theme(Z('17E', .4), 'ooh', .62, 84); [n('str_', k, Z('17E', 4.4), 4, 34) for k in Am]; sad(Z('17F'), End('17F'), .85); tender(Z('18A'), End('18B'), .7, (F, C, Am, G), 3.0); rise(Z('18C', 1), Z('18C', 4.6), .55); wonder(Z('18D', .2), Z('18D', 2.6), .7, (F, C), 2.4)
    sad(Z('18D', 2.6), End('18E'), .72, (F, C, Dm, Am, F, G)); wonder(Z('18F'), Z('18F', 4.4), .75, (F, G), 2.2); drone(Z('19A'), End('19B'), .8); rise(Z('19C', 1.2), Z('19C', 2.7), .7); [n('pad', q, Z('19C', 2.7), 3.2, 50) for q in F]; theme(Z('19D', .8), 'piano', 1.9, 62); [n('str_', q, Z('19D', 1), 8, 28) for q in F]; [n('trem', q, Z('19E', 1.8), 5.6, 30) for q in (53, 57)]
    f5 = Z('19F', .8); [n('piano', q, f5, 5, w) for q, w in ((72, 92), (60, 60), (48, 70), (36, 60))]; [n(i, q + o, f5 + .9, End('19G') - f5 - 2.0, w) for q in C for i, o, w in (('str_', 0, 46), ('choir', 12, 44), ('pad', 0, 40))]; [n('harp', q, Z('19G', .3 + i * .5), 1.4, 46) for i, q in enumerate((60, 64, 67, 72, 76, 79, 84, 79, 76, 72))]
    m = b.render(LEN + 1)[:N]; np.save(O / 'music.npy', m.astype(np.float32)); print('music peak', np.abs(m).max())

def mix():
    v, m, f, d = (np.load(O / f'{k}.npy') for k in ('voice', 'music', 'fx', 'dry')); env = np.convolve(np.abs(d), np.ones(9600) / 9600, 'same') if False else np.repeat(np.abs(d)[:len(d) // 480 * 480].reshape(-1, 480).max(1), 480); env = np.pad(env, (0, len(d) - len(env)), 'edge'); K = 9600; cs = np.cumsum(np.insert(env, 0, 0)); env = np.pad((cs[K:] - cs[:-K]) / K, (K // 2, K - K // 2 - 1), 'edge')[:len(d)]; duck = 1 - .8 * np.clip(env * 14, 0, 1); J = SR // 2; e2 = np.sqrt(np.convolve((m[:len(m) // J * J] ** 2).mean(1).reshape(-1, J).mean(1), np.ones(9) / 9, 'same')) + 1e-4; g = np.clip((e2 / np.median(e2)) ** -.45, .4, 2.2); m = m * np.interp(np.arange(len(m)), np.arange(len(g)) * J + J / 2, g)[:, None]; m = m / np.sqrt(np.mean(m ** 2)) * .066; x = v * 1.5 + m * duck[:, None] + f * .42 * (1 - .85 * (1 - duck))[:, None]
    q = np.abs(x).max(1); x = x / np.maximum(1, np.maximum.accumulate(q * 0 + q.max()) / 2.2) if False else np.tanh(x * 1.05) ; e = np.ones(len(x)); n_ = int(1.2 * SR); e[-n_:] = np.linspace(1, 0, n_); x *= e[:, None]; x /= np.abs(x).max() / .95
    with wave.open(str(H / 'mix3.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    print('mix3.wav', round(len(x) / SR, 2)); r = lambda a, i, j: 20 * np.log10(np.sqrt(np.mean(a[int(i * SR):int(j * SR)] ** 2)) + 1e-9)
    for s in sorted({e['scene'] for e in TL}): E = [e for e in TL if e['scene'] == s]; i, j = E[0]['start'] / 30, (E[-1]['start'] + E[-1]['n']) / 30; print(s, *(f'{n} {r(a, i, j):.0f}' for n, a in (('voice', v), ('music', m), ('fx', f * .42), ('all', x))))
{'words': words, 'voice': voice, 'fx': fx, 'music': music, 'mix': mix}[sys.argv[1]]()
