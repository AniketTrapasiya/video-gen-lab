"""The Boy Who Collected Broken Stars: shots, lengths and lines as data. python3 story.py voices | timeline"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
CAST = dict(N=('sam', 1.0), FINN=('omar', 1.26), BULLY=('bob', 1.34), DEEP=('nina', .8))
f, s_, n = 'fast', 'slow', None
S = [('1A', 4.5, [('N', .15, 'serious', f, "Every child here is born with a magic star. Finn got *THIS.*")]),
     ('1B', 3.4, [('BULLY', .3, 'excited', f, "That's not a star. That's *TRASH!*")]),
     ('2A', 5.0, [('N', .2, 'warm', f, "So he became the star collector, saving broken pieces nobody *WANTED.*")]),
     ('3A', 4.5, [('N', .4, 'dramatic', f, "Then one morning, something began eating the *SUN.*")]),
     ('3B', 3.6, [('FINN', .7, 'frightened', f, "My star... it's *PULLING* me!")]),
     ('4A', 6.0, [('N', .3, 'serious', f, "His broken pieces flew together. They were never stars. They were a *PRISON.*")]),
     ('4B', 5.0, [('DEEP', 1.5, 'whispering', s_, "Let me *OUT.*")]),
     ('5A', 5.0, [('DEEP', .5, 'whispering', n, "Your star was never broken. It is the *KEY.*")]),
     ('5B', 6.0, [('N', .2, 'serious', f, "Open it, and the sun comes back. Lock it, and the sky stays dark *FOREVER.*")]),
     ('6A', 5.0, [('FINN', .5, 'serious', n, "Nobody wanted these pieces. But I kept them *SAFE.*")]),
     ('6B', 4.0, [('FINN', .3, 'serious', f, "And I'm keeping *YOU,* too!")]),
     ('7A', 4.0, [('N', .7, 'sad', n, "The prison locked. And the sky went *BLACK.*")]),
     ('8A', 6.0, [('N', .3, 'warm', n, "So every child broke a piece off their own star, and threw it *UP.*")]),
     ('8B', 5.0, [('N', .5, 'warm', n, "Now every star was broken. And nobody *LAUGHED.*")]),
     ('9A', 4.0, [('DEEP', .8, 'whispering', s_, "I can *WAIT.*")]),
     ('9B', 3.6, [])]
def spoken(t): return ' '.join(w.capitalize() if k == 0 and w.isupper() and len(w) > 1 else w.lower() if w.isupper() and len(w.strip(".,!?'")) > 1 else w for k, w in enumerate(t.replace('*', '').split()))
if sys.argv[1] == 'voices':
    J = []
    for i, d, L in S:
        for k, (who, at, st, pace, text) in enumerate(L):
            for q, v in enumerate(('nina', 'omar', 'sofia', 'jon') if who == 'DEEP' else (CAST[who][0],)): J.append(dict(id=f'{i}{k}' + (f'_{q}' if who == 'DEEP' else ''), text=spoken(text), voice=v, style=st, seed=1, **({'pace': pace} if pace else {})))
    (H / 'v/jobs.json').write_text(json.dumps(J)); print(len(J))
else:
    def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    out = []; f0 = 0
    for i, d, ls in S:
        t = 0; L = []
        for k, (who, at, st, pace, text) in enumerate(ls):
            x = load(H / 'v' / f'{i}{k}{"_0" if who == "DEEP" else ""}.wav'); at = t + at; e = np.sqrt(np.square(x[:len(x) // 800 * 800].reshape(-1, 800)).mean(1)); e /= np.percentile(e, 95); lv = [int(v) for v in np.digitize(e, (.12, .42, .8))]; dur = len(x) / 24000 / (.85 if who == 'DEEP' else 1)
            for j in range(1, len(lv) - 1, 2):
                if lv[j] and lv[j - 1] and abs(lv[j] - lv[j - 1]) == 2: lv[j] = lv[j - 1]
            L.append(dict(id=f'{i}{k}', who=who, at=round(at, 3), end=round(at + dur, 3), text=text, mouth=lv)); t = at + dur
        m = round(max(d if not L else 0, d * .8, t + (.9 if i in ('4B', '7A', '8B', '9A') else .3)) * 30); out.append(dict(id=i, scene=int(i[:-1]), start=f0, n=m, lines=L)); f0 += m
    (H / 'timeline.json').write_text(json.dumps(out)); print(len(out), 'shots', round(f0 / 30, 1), 's', [(o['id'], round(o['n'] / 30, 1), [l['at'] for l in o['lines']], [l['end'] for l in o['lines']]) for o in out])
