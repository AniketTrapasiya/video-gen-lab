"""python3 check_ep.py <ep> [<ep> ...]: checks an episode module (format, picture names, length, speakable text) before any voice or picture is made.
Prints ERROR lines (must be fixed) and WARN lines (look at each); exit code 1 if there is any ERROR."""
import importlib, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
MOODS = {'hook', 'history', 'warm', 'sad', 'tense', 'night', 'threat', 'rise', 'mystery', 'end'}
FX = {'', 'glow', 'dust', 'sparkle', 'rain', 'flash', 'shake', 'zoom', 'speed', 'hush'}
REF = re.compile(r'^(?:([a-z0-9_]+)/)?([a-z0-9_]+)(?:@(\d*\.?\d+)(?:,(\d*\.?\d+))?)?(\+)?$')
WPS = 3.9      # words per second of the sped-up voice
def check(name):
    E, Wn = [], []; m = importlib.import_module(name)
    miss = [a for a in ('EP', 'TITLE', 'NEXT', 'HOOK', 'CTA', 'P', 'LINES') if not hasattr(m, a)]
    if miss: return [f'missing {", ".join(miss)}'], Wn, ''
    if m.NEXT.count(': ') != 1: E.append("NEXT must contain ': ' exactly once, like 'अगली कहानी: सोने की द्वारका'")
    hook = m.HOOK.split('\\N'); nw = sum(len(h.split()) for h in hook)
    if len(hook) > 2: E.append('HOOK: at most two lines (one \\\\N)')
    if not 3 <= nw <= 6: E.append(f'HOOK has {nw} words; the rule is three to six')
    if max(len(h) for h in hook) > 18: Wn.append(f'HOOK line of {max(len(h) for h in hook)} characters: over 18 the letters get smaller')
    if 'hook' not in m.P: E.append("P needs a picture named 'hook' (frame 0, poster, end card)")
    seeds = []
    for k, v in m.P.items():
        if not re.fullmatch(r'[a-z0-9_]+', k): E.append(f'picture name {k!r}: use lowercase letters, digits, _')
        if not (isinstance(v, tuple) and len(v) == 2 and isinstance(v[0], str) and isinstance(v[1], int)): E.append(f'picture {k}: need (english prompt, seed number)'); continue
        seeds.append(v[1])
        if re.search('[\u0900-\u097F]', v[0]): E.append(f'picture {k}: the prompt must be English only')
        if len(v[0]) > 420: Wn.append(f'picture {k}: prompt of {len(v[0])} characters, the model follows short prompts better (under 420)')
    if len(set(seeds)) != len(seeds): E.append('picture seeds must all be different')
    used, words, shots, hits = set(), 0, 0, 0
    for i, l in enumerate(m.LINES):
        if not (isinstance(l, tuple) and len(l) == 4): E.append(f'line {i}: need (text, [(picture, fx), ...], mood, hit)'); continue
        text, pics, mood, hit = l; n = len(text.split()); words += n; hits += bool(hit and i)
        if re.search(r'[0-9०-९]', text): E.append(f'line {i}: write numbers in Hindi words, no digits')
        if re.search(r'[A-Za-z]', text): E.append(f'line {i}: Latin letters in the spoken text')
        if re.search(r'[()\[\]{}/%&*#:;"]', text): Wn.append(f'line {i}: a sign the voice cannot speak ( ) / % & : ; " ...')
        if n > 24: Wn.append(f'line {i}: {n} words, split it into two lines')
        if mood not in MOODS: E.append(f'line {i}: mood {mood!r} not in {sorted(MOODS)}')
        if not isinstance(hit, bool): E.append(f'line {i}: hit must be True or False')
        if not (isinstance(pics, list) and pics): E.append(f'line {i}: needs at least one picture'); continue
        for p in pics:
            if not (isinstance(p, tuple) and len(p) == 2): E.append(f'line {i}: each picture is (name, fx)'); continue
            r = REF.match(p[0])
            if not r: E.append(f'line {i}: picture {p[0]!r} is not name, name+, name@x,y or name@x,y+'); continue
            if p[1] not in FX: E.append(f'line {i}: fx {p[1]!r} not in {sorted(FX)}')
            if r.group(1):
                if not (HERE / 'pics' / r.group(1) / 'up' / f'{r.group(2)}.png').exists(): E.append(f'line {i}: {p[0]}: that picture of another episode is not drawn')
            elif r.group(2) not in m.P: E.append(f'line {i}: picture {r.group(2)!r} is not in P')
            else: used.add(r.group(2))
        shots += len(pics); per = n / WPS / len(pics)
        if per > 2.6: Wn.append(f'line {i}: about {per:.1f} s per picture, add a picture or a + / @ angle')
    if m.LINES:
        t0 = m.LINES[0]; first = re.split(r'[।?!]', t0[0])[0]
        if t0[2] != 'hook': E.append("line 0: mood must be 'hook'")
        if m.LINES[-1][2] != 'end': E.append("last line: mood must be 'end'")
        if t0[3] is not True: Wn.append('line 0: hit should be True')
        if len(first.split()) > 9: Wn.append(f'line 0: first sentence has {len(first.split())} words; the premise or question must be spoken within 2 seconds')
        if '?' not in t0[0]: Wn.append('line 0: no question in the opening line')
        if t0[1] and not t0[1][0][0].startswith('hook'): Wn.append("line 0: the first picture should be 'hook'")
    for k in m.P:
        if k not in used: E.append(f'picture {k} is never used (it would be drawn for nothing)')
    n = len(m.LINES); secs = words / WPS + .12 + .08 * n + .14 * hits + 3.0
    if hasattr(m, 'TARGET'):
        if not 340 <= words <= 420: Wn.append(f'{words} words: aim for 370 to 400')
        if not 26 <= n <= 32: Wn.append(f'{n} lines: aim for 28 to 30')
        if not 22 <= len(m.P) <= 30: Wn.append(f'{len(m.P)} pictures: aim for 24 to 28')
    else: Wn.append('no TARGET: the voice keeps the fixed tempo 1.15')
    if shots and secs / shots > 2.3: Wn.append(f'average shot {secs / shots:.1f} s: add angles')
    return E, Wn, f'{name}: {n} lines, {words} words, {len(m.P)} pictures, {shots} shots, {hits + 1} hits, about {secs:.0f} s at {WPS} words/s'
if __name__ == '__main__':
    bad = 0
    for name in sys.argv[1:]:
        E, Wn, s = check(name); print(s)
        for e in E: print('  ERROR', e)
        for w in Wn: print('  WARN ', w)
        bad += bool(E)
    sys.exit(1 if bad else 0)
