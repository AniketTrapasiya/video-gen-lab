"""The Boy Born With Zero Magic: shots, lengths and lines as data. python3 story.py voices | timeline"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
CAST = dict(N=('sam', 1.0), MILO=('omar', 1.3), RIVAL=('bob', 1.3), MASTER=('bob', .92), SPELL=('aliya', .9))
f, s_, n = 'fast', 'slow', None
S = [('1A', 4.5, [('N', .15, 'serious', f, "Here, your magic number decides your whole life. Milo's was *ZERO.*")]),
     ('1B', 3.0, [('RIVAL', .3, 'excited', f, "No magic? Then clean the *FLOOR!*")]),
     ('2A', 5.0, [('N', .2, 'warm', f, "So he swept the magic academy every night, wishing for just one *SPARK.*")]),
     ('3A', 4.5, [('N', .2, 'dramatic', f, "Until someone opened the forbidden book, and set a hungry spell *FREE.*")]),
     ('3B', 4.0, [('N', .3, 'dramatic', f, "It began eating the entire *KINGDOM.*")]),
     ('4A', 4.5, [('N', .3, 'dramatic', f, "The strongest wizards attacked. The spell only got *BIGGER.*")]),
     ('4B', 4.0, [('MASTER', .4, 'frightened', f, "It's eating our *MAGIC!*")]),
     ('5A', 5.0, [('N', .5, 'serious', n, "But when it looked at Milo, it saw *NOTHING.*")]),
     ('5B', 4.0, [('MILO', .5, 'excited', f, "It eats magic. And I don't have *ANY!*")]),
     ('6A', 4.0, [('N', .3, 'dramatic', f, "So the boy with zero magic walked straight *INSIDE.*")]),
     ('7A', 4.5, [('N', .5, 'serious', n, "There was no monster in there. Only a *MACHINE.*")]),
     ('7B', 5.5, [('N', .2, 'serious', f, "The kingdom built it, to suck the life out of the earth and turn it into *MAGIC.*")]),
     ('8A', 5.0, [('SPELL', .5, 'sad', n, "I am not a curse. I am taking it all *BACK.*")]),
     ('8B', 4.5, [('MILO', .4, 'serious', n, "Then let me clean this up, *TOO.*")]),
     ('9A', 6.0, [('N', .6, 'warm', n, "Now everyone's number is zero. And nobody has to sweep *ALONE.*")]),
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
        m = round(max(d if not L else 0, d * .8, t + (.9 if i in ('4B', '8B', '9A') else .3)) * 30); out.append(dict(id=i, scene=int(i[:-1]), start=f0, n=m, lines=L)); f0 += m
    (H / 'timeline.json').write_text(json.dumps(out)); print(len(out), 'shots', round(f0 / 30, 1), 's', [(o['id'], round(o['n'] / 30, 1), [l['at'] for l in o['lines']], [l['end'] for l in o['lines']]) for o in out])
