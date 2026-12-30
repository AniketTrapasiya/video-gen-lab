"""Shared story score (25 Dec 2026, user: "need some different audio in background"). Every episode gets its own palette (key, tempo, scale, lead
instruments, drums), picked from its name or set with MUSIC = <palette index> in the story module, so videos no longer all sound alike.
Indian palettes for heritage stories, cinematic Western ones for Poison/Zeher. Sections still follow the story's moods.
Free and local: GeneralUser GS through fluidsynth (audio-lib/fsynth.py)."""
import hashlib, importlib, sys, wave
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / 'audio-lib'))
from fsynth import Band
SR = 48000
# slots: PAD, LEAD1, LEAD2, LEAD3, STR, PLUCK, LOW, HARP, BIGDRUM, CHOIR (9 = GM drums)
PAD, LEAD1, LEAD2, LEAD3, STR, PLUCK, LOW, HARP, BIGDRUM, CHOIR = 0, 1, 2, 3, 4, 5, 6, 7, 8, 10
SC = dict(bhairav=[0, 1, 4, 5, 7, 8, 10, 12, 13, 16], yaman=[0, 2, 4, 6, 7, 9, 11, 12, 14, 16], kafi=[0, 2, 3, 5, 7, 9, 10, 12, 14, 15],
          bhairavi=[0, 1, 3, 5, 7, 8, 10, 12, 13, 15], marwa=[0, 1, 4, 6, 7, 9, 11, 12, 13, 16], desh=[0, 2, 4, 5, 7, 9, 10, 12, 14, 16],
          minor=[0, 2, 3, 5, 7, 8, 10, 12, 14, 15], harmonic=[0, 2, 3, 5, 7, 8, 11, 12, 14, 15], dorian=[0, 2, 3, 5, 7, 9, 10, 12, 14, 15], phryg=[0, 1, 3, 5, 7, 8, 10, 12, 13, 15])
TABLA = [(0, 60, 1), (.5, 63, .6), (1, 61, .8), (1.5, 63, .5), (2, 60, .9), (2.75, 62, .7), (3, 61, .8), (3.5, 63, .6)]
DHOL = [(0, 36, 1), (.75, 38, .6), (1, 36, .8), (1.5, 42, .5), (2, 36, .9), (2.5, 38, .8), (3, 36, .7), (3.25, 38, .6), (3.5, 42, .5)]
DADRA = [(0, 60, 1), (1, 63, .6), (1.33, 61, .7), (2, 60, .9), (3, 62, .7), (3.33, 63, .5)]
PULSE = [(0, 36, 1), (1, 42, .5), (2, 36, .8), (2.5, 36, .6), (3, 42, .5)]
HEART = [(0, 36, 1), (.35, 36, .7), (2, 36, .9), (2.35, 36, .6)]
TAIKOS = [(0, 35, 1), (1.5, 35, .7), (2, 41, .9), (3, 35, .8), (3.5, 43, .7)]
TIMP = [(0, 41, 1), (1, 41, .6), (2, 43, .9), (3, 41, .7)]
# name, root, bpm, scale, second scale (pentatonic-ish for warm parts), programs per slot, light groove, big groove
INDIAN = [
    ('bhairav dusk', 50, 92, 'bhairav', [0, 2, 4, 7, 9, 12, 14, 16], dict(PAD=48, LEAD1=104, LEAD2=111, LEAD3=73, STR=49, PLUCK=45, LOW=57, HARP=46, BIGDRUM=116, CHOIR=52), TABLA, TAIKOS),
    ('yaman morning', 52, 100, 'yaman', [0, 2, 4, 7, 9, 12, 14, 16], dict(PAD=89, LEAD1=15, LEAD2=73, LEAD3=104, STR=48, PLUCK=46, LOW=60, HARP=46, BIGDRUM=47, CHOIR=53), DADRA, TIMP),
    ('kafi folk', 55, 108, 'kafi', [0, 3, 5, 7, 10, 12, 15, 17], dict(PAD=48, LEAD1=111, LEAD2=107, LEAD3=75, STR=49, PLUCK=105, LOW=58, HARP=46, BIGDRUM=116, CHOIR=52), DHOL, TAIKOS),
    ('bhairavi longing', 48, 84, 'bhairavi', [0, 3, 5, 7, 10, 12, 15, 17], dict(PAD=49, LEAD1=40, LEAD2=73, LEAD3=46, STR=48, PLUCK=45, LOW=42, HARP=46, BIGDRUM=47, CHOIR=53), DADRA, TIMP),
    ('marwa battle', 57, 96, 'marwa', [0, 4, 6, 7, 11, 12, 16, 18], dict(PAD=48, LEAD1=104, LEAD2=61, LEAD3=111, STR=44, PLUCK=45, LOW=57, HARP=46, BIGDRUM=116, CHOIR=52), DHOL, TAIKOS),
    ('desh monsoon', 53, 104, 'desh', [0, 2, 5, 7, 9, 12, 14, 17], dict(PAD=89, LEAD1=73, LEAD2=15, LEAD3=68, STR=49, PLUCK=107, LOW=60, HARP=46, BIGDRUM=117, CHOIR=53), TABLA, TIMP),
]
WESTERN = [
    ('piano and cello', 50, 84, 'minor', [0, 3, 7, 10, 12, 15], dict(PAD=89, LEAD1=0, LEAD2=42, LEAD3=40, STR=49, PLUCK=45, LOW=43, HARP=46, BIGDRUM=47, CHOIR=52), HEART, TIMP),
    ('dark pulse', 52, 96, 'phryg', [0, 3, 7, 10, 12, 15], dict(PAD=95, LEAD1=81, LEAD2=48, LEAD3=0, STR=44, PLUCK=45, LOW=38, HARP=46, BIGDRUM=116, CHOIR=53), PULSE, TAIKOS),
    ('choir and timpani', 48, 76, 'harmonic', [0, 3, 7, 11, 12, 15], dict(PAD=48, LEAD1=52, LEAD2=60, LEAD3=42, STR=49, PLUCK=45, LOW=57, HARP=46, BIGDRUM=47, CHOIR=52), TIMP, TIMP),
    ('music box unease', 57, 88, 'minor', [0, 3, 7, 10, 12, 15], dict(PAD=92, LEAD1=10, LEAD2=8, LEAD3=71, STR=49, PLUCK=45, LOW=42, HARP=46, BIGDRUM=47, CHOIR=53), HEART, TIMP),
    ('pizzicato investigation', 53, 104, 'dorian', [0, 3, 5, 7, 10, 12], dict(PAD=89, LEAD1=71, LEAD2=68, LEAD3=0, STR=48, PLUCK=45, LOW=43, HARP=46, BIGDRUM=117, CHOIR=53), PULSE, TAIKOS),
]


def palette(name, western, m=None):
    pal = WESTERN if western else INDIAN
    if m is not None and hasattr(m, 'MUSIC'): return pal[m.MUSIC % len(pal)]
    return pal[int(hashlib.md5(name.encode()).hexdigest(), 16) % len(pal)]


def make(name, timeline, out_dir, western=False):
    _, _, moods, total = timeline(name); m = importlib.import_module(name)
    pname, D, BPM, scale, warm, progs, light, big = palette(name, western, m); B = 60 / BPM; S = SC[scale]
    rng = np.random.default_rng(int(hashlib.md5(name.encode()).hexdigest(), 16) % 2 ** 32)
    b = Band(str(ROOT / 'audio-lib/GeneralUser-GS.sf2'), sr=SR)
    for k, prog in progs.items(): b.prog(globals()[k], prog); b.cc(globals()[k], 91, 70, t=0)

    def melody(ch, t0, t1, sc, root, step, v=80, legato=1.0):
        t, i = t0, 3
        while t < t1 - step * .5:
            i = int(np.clip(i + rng.choice([-2, -1, -1, 1, 1, 2, 0]), 0, len(sc) - 1)); d = step * rng.choice([1, 1, 2])
            b.note(ch, root + sc[i], t=t, d=min(d * legato, t1 - t), v=int(v + rng.integers(-8, 8))); t += d

    def drone(t0, t1, v=60):
        b.note(PAD, D - 12, t=t0, d=t1 - t0, v=v); b.note(PAD, D - 5, t=t0, d=t1 - t0, v=v - 8); b.note(PAD, D, t=t0, d=t1 - t0, v=v - 12)

    def drums(t0, t1, pattern, v=100):
        t = t0
        while t < t1 - .05:
            for off, key, s in pattern:
                if t + off * B < t1: b.note(9 if key < 100 else BIGDRUM, key, t=t + off * B, d=.2, v=int(v * s))
            t += 4 * B

    def section(mood, t0, t1):
        if mood == 'hook':
            b.note(9, 49, t=t0, d=2, v=120); b.note(BIGDRUM, 36, t=t0, d=2, v=127); b.note(LOW, D - 12, t=t0, d=2, v=110)
            drone(t0, t1, 70); b.note(LEAD2, D + 12, t=t0 + .3, d=t1 - t0 - .3, v=95); b.note(STR, D - 12, t=t0, d=t1 - t0, v=90)
        elif mood == 'history':
            drone(t0, t1); melody(LEAD1, t0 + .5, t1, S, D + 12, B, 85); drums(t0 + 4 * B, t1, light, 70)
        elif mood == 'warm':
            drone(t0, t1, 50); b.note(STR, D, t=t0, d=t1 - t0, v=60); b.note(STR, D + 7, t=t0, d=t1 - t0, v=55)
            melody(LEAD3, t0, t1, warm, D + 24, B, 82); drums(t0, t1, light[::2], 55)
        elif mood == 'sad':
            b.note(STR, D - 12, t=t0, d=t1 - t0, v=70); b.note(STR, D + 3, t=t0, d=t1 - t0, v=55)
            melody(LEAD3, t0 + .3, t1, S, D + 12, 2 * B, 78)
        elif mood in ('tense', 'night'):
            drone(t0, t1, 55); t = t0
            while t < t1 - .05:
                b.note(PLUCK if mood == 'tense' else HARP, D + S[int(rng.integers(0, 5))], t=t, d=B * .45, v=78); t += B / 2
            if mood == 'tense': drums(t0, t1, [(0, 35, .9), (2, 35, .7)], 90)
        elif mood == 'threat':
            drone(t0, t1, 70); drums(t0, t1, big, 115); t = t0
            while t < t1 - .05: b.note(LOW, D - 12 + rng.choice([0, 1]), t=t, d=B * 1.5, v=105); t += 2 * B
        elif mood == 'rise':
            drone(t0, t1, 70); b.note(STR, D, t=t0, d=t1 - t0, v=95); b.note(STR, D + 7, t=t0, d=t1 - t0, v=90); b.note(CHOIR, D + 12, t=t0, d=t1 - t0, v=75)
            melody(LEAD2, t0, t1, S, D + 12, B, 100); drums(t0, t1, big + light, 105)
        elif mood == 'mystery':
            drone(t0, t1, 60); melody(LEAD1, t0, t1, S, D, 1.5 * B, 80); melody(HARP, t0 + B, t1, S, D + 24, 2 * B, 50)
            drums(t0, t1, [(0, 35, .8)], 80)
        else:     # 'end' and anything unknown
            b.note(STR, D - 12, t=t0, d=t1 - t0, v=90); b.note(STR, D + 7, t=t0, d=t1 - t0, v=80); b.note(CHOIR, D + 12, t=t0, d=t1 - t0, v=80)
            melody(LEAD3, t0, max(t0, t1 - 2), warm, D + 24, 2 * B, 80); b.note(BIGDRUM, 36, t=max(t0, t1 - 2.2), d=2, v=120); b.note(9, 49, t=max(t0, t1 - 2.2), d=2, v=110)

    for mood, a, z in moods: section(mood, a, z)
    a = b.render(total + 3); a = a / max(1e-6, np.abs(a).max()) * .9
    out_dir.mkdir(exist_ok=True)
    with wave.open(str(out_dir / f'{name}.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print(name, round(total, 1), 's', pname, [x[0] for x in moods])
