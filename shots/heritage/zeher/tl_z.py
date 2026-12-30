import importlib, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
LEAD, GAP, HIT, END = .12, .2, .4, 1.5     # end card 1.5 s (25 Dec retention check: long end cards lose the loop)
def timeline(name):
    """lines: start of each phrase; shots: every picture; moods: [mood, t0, t1]"""
    m = importlib.import_module(name); L = json.loads((HERE / f'{name}.json').read_text()); t = LEAD; lines, shots, moods = [], [], []
    for i, ((text, pics, mood, hit), l) in enumerate(zip(m.LINES, L)):
        if i and hit: t += HIT - GAP
        a = t if i else 0.0; span = t + l['dur'] + GAP - a; lines.append(dict(l, at=t, hit=hit))
        for k, (p, fx) in enumerate(pics): shots.append(dict(p=p, fx=fx, t=a + span * k / len(pics), hit=hit and k == 0, i=len(shots)))
        if not moods or moods[-1][0] != mood: moods.append([mood, a, 0])
        t += l['dur'] + GAP
    total = t + END; shots.append(dict(p='card', fx='card', t=t + .15, hit=True, i=len(shots)))
    for a, b in zip(shots, shots[1:] + [dict(t=total)]): a['dur'] = b['t'] - a['t']
    for a, b in zip(moods, moods[1:] + [[0, total]]): a[2] = b[1]
    return lines, shots, moods, total
if __name__ == '__main__':
    import sys; l, s, m, tot = timeline(sys.argv[1]); print(round(tot, 1), 's', len(s), 'pictures, longest', round(max(x['dur'] for x in s), 1)); [print(a, round(b, 2), round(c - b, 2)) for a, b, c in m]
