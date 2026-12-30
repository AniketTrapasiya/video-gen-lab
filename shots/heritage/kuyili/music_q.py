"""python3 music_q.py q1: a local score (GeneralUser GS through fluidsynth, free) whose sections match the story's moods -> music/q1.wav"""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(ROOT / 'audio-lib')); sys.path.insert(0, str(HERE))
from fsynth import Band
from tl_q import timeline
SR = 48000; BPM = 92; B = 60 / BPM
D = 50                                       # D3
RAGA = [0, 1, 4, 5, 7, 8, 10, 12, 13, 16]     # phrygian dominant (Bhairav-like colour)
PENTA = [0, 2, 4, 7, 9, 12, 14, 16]
DRONE, SITAR, SHEHNAI, FLUTE, STR, PIZZ, BRASS, HARP, TAIKO, CHOIR = 0, 1, 2, 3, 4, 5, 6, 7, 8, 10     # 9 = drums
def melody(b, ch, t0, t1, scale, root, step, rng, v=80, legato=1.0):
    t, i = t0, 3
    while t < t1 - step * .5:
        i = int(np.clip(i + rng.choice([-2, -1, -1, 1, 1, 2, 0]), 0, len(scale) - 1)); d = step * rng.choice([1, 1, 2])
        b.note(ch, root + scale[i], t=t, d=min(d * legato, t1 - t), v=int(v + rng.integers(-8, 8))); t += d
def drone(b, t0, t1, v=60):
    b.note(DRONE, D - 12, t=t0, d=t1 - t0, v=v); b.note(DRONE, D - 5, t=t0, d=t1 - t0, v=v - 8); b.note(DRONE, D, t=t0, d=t1 - t0, v=v - 12)
def drums(b, t0, t1, pattern, v=100):        # pattern: list of (beat offset, key, vel scale) per 4-beat bar
    t = t0
    while t < t1 - .05:
        for off, key, s in pattern:
            if t + off * B < t1: b.note(9, key, t=t + off * B, d=.2, v=int(v * s))
        t += 4 * B
TABLA = [(0, 60, 1), (.5, 63, .6), (1, 61, .8), (1.5, 63, .5), (2, 60, .9), (2.75, 62, .7), (3, 61, .8), (3.5, 63, .6)]
TAIKOS = [(0, 35, 1), (1.5, 35, .7), (2, 41, .9), (3, 35, .8), (3.5, 43, .7)]
def section(b, mood, t0, t1, rng):
    if mood == 'hook':
        b.note(9, 52 if False else 49, t=t0, d=2, v=120); b.note(TAIKO, 36, t=t0, d=2, v=127); b.note(BRASS, D - 12, t=t0, d=2, v=110)
        drone(b, t0, t1, 70); b.note(SHEHNAI, D + 12, t=t0 + .3, d=t1 - t0 - .3, v=95); b.note(STR, D - 12, t=t0, d=t1 - t0, v=90)
    elif mood == 'history':
        drone(b, t0, t1); melody(b, SITAR, t0 + .5, t1, RAGA, D + 12, B, rng, 85); drums(b, t0 + 4 * B, t1, TABLA, 70)
    elif mood == 'warm':
        drone(b, t0, t1, 50); b.note(STR, D, t=t0, d=t1 - t0, v=60); b.note(STR, D + 7, t=t0, d=t1 - t0, v=55)
        melody(b, FLUTE, t0, t1, PENTA, D + 24, B, rng, 82); drums(b, t0, t1, TABLA[::2], 55)
    elif mood == 'sad':
        b.note(STR, D - 12, t=t0, d=t1 - t0, v=70); b.note(STR, D + 3, t=t0, d=t1 - t0, v=55)
        melody(b, FLUTE, t0 + .3, t1, RAGA, D + 12, 2 * B, rng, 78)
    elif mood in ('tense', 'night'):
        drone(b, t0, t1, 55); t = t0
        while t < t1 - .05:
            b.note(PIZZ if mood == 'tense' else HARP, D + RAGA[int(rng.integers(0, 5))], t=t, d=B * .45, v=78); t += B / 2
        if mood == 'tense': drums(b, t0, t1, [(0, 35, .9), (2, 35, .7)], 90)
    elif mood == 'threat':
        drone(b, t0, t1, 70); drums(b, t0, t1, TAIKOS, 115); t = t0
        while t < t1 - .05: b.note(BRASS, D - 12 + rng.choice([0, 1]), t=t, d=B * 1.5, v=105); t += 2 * B
    elif mood == 'rise':
        drone(b, t0, t1, 70); b.note(STR, D, t=t0, d=t1 - t0, v=95); b.note(STR, D + 7, t=t0, d=t1 - t0, v=90); b.note(CHOIR, D + 12, t=t0, d=t1 - t0, v=75)
        melody(b, SHEHNAI, t0, t1, RAGA, D + 12, B, rng, 100); drums(b, t0, t1, TAIKOS + TABLA, 105)
    elif mood == 'mystery':
        drone(b, t0, t1, 60); melody(b, SITAR, t0, t1, RAGA, D, 1.5 * B, rng, 80); melody(b, HARP, t0 + B, t1, RAGA, D + 24, 2 * B, rng, 50)
        drums(b, t0, t1, [(0, 35, .8)], 80)
    elif mood == 'end':
        b.note(STR, D - 12, t=t0, d=t1 - t0, v=90); b.note(STR, D + 7, t=t0, d=t1 - t0, v=80); b.note(CHOIR, D + 12, t=t0, d=t1 - t0, v=80)
        melody(b, FLUTE, t0, t1 - 2, PENTA, D + 24, 2 * B, rng, 80); b.note(TAIKO, 36, t=t1 - 2.2, d=2, v=120); b.note(9, 49, t=t1 - 2.2, d=2, v=110)
def main(name):
    _, _, moods, total = timeline(name); rng = np.random.default_rng(7)
    b = Band(str(ROOT / 'audio-lib/GeneralUser-GS.sf2'), sr=SR)
    for ch, prog in ((DRONE, 48), (SITAR, 104), (SHEHNAI, 111), (FLUTE, 73), (STR, 49), (PIZZ, 45), (BRASS, 57), (HARP, 46), (TAIKO, 116), (CHOIR, 52)): b.prog(ch, prog); b.cc(ch, 91, 70, t=0)
    for mood, a, z in moods: section(b, mood, a, z, rng)
    a = b.render(total + 3); a = a / max(1e-6, np.abs(a).max()) * .9
    (HERE / 'music').mkdir(exist_ok=True); import wave
    with wave.open(str(HERE / 'music' / f'{name}.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print(name, round(total, 1), 's', [m[0] for m in moods])
if __name__ == '__main__': main(sys.argv[1])
