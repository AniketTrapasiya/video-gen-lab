"""The Boy Who Could Stop Time for One Second: shots, lengths and lines as data. python3 story.py voices | timeline"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
CAST = dict(N=('sam', 1.0), THEO=('omar', 1.3), CAP=('bob', .95), OLD=('jon', .9))
f, s_, n = 'fast', 'slow', None
S = [('1A', 4.5, [('N', .15, 'serious', f, "Theo can stop time. But only for one second, and only once a *DAY.*")]),
     ('1B', 3.0, [('CAP', .5, 'excited', f, "One second? That's the weakest power *EVER!*")]),
     ('2A', 4.5, [('N', .2, 'warm', f, "The royal guard threw him out. Their best mages could stop time for an *HOUR.*")]),
     ('3A', 4.0, [('N', .3, 'dramatic', f, "Then something enormous came down from the *SKY.*")]),
     ('3B', 4.0, [('N', .3, 'dramatic', f, "All the mages froze it together. It kept *COMING.*")]),
     ('4A', 5.0, [('N', .3, 'serious', f, "But Theo saw what nobody else did. It had a castle. *THIS* castle.")]),
     ('4B', 3.5, [('THEO', .3, 'frightened', f, "That's not a meteor. That's *US!*")]),
     ('5A', 4.5, [('N', .3, 'serious', f, "It was the planet's own future, coming back to erase the *PRESENT.*")]),
     ('5B', 5.0, [('OLD', .4, 'sad', n, "We wasted all our time. So none of this should ever *BEGIN.*")]),
     ('6A', 4.5, [('N', .3, 'dramatic', f, "The two worlds would touch for one moment. And nobody could know *WHEN.*")]),
     ('6B', 4.5, [('N', .2, 'dramatic', f, "Too early, and he saves nothing. Too late, and nothing is *LEFT.*")]),
     ('7A', 4.0, [('THEO', .3, 'serious', n, "Not yet."), ('THEO', .45, 'serious', n, "Not yet."), ('THEO', .55, 'excited', f, "*NOW!*")]),
     ('7B', 5.0, [('N', .5, 'warm', n, "One second. Just enough to take his own future by the *HAND.*")]),
     ('8A', 3.5, [('THEO', .4, 'warm', n, "We still have *TIME.*")]),
     ('8B', 4.5, [('N', .5, 'warm', n, "And the future changed its *MIND.*")]),
     ('9A', 5.5, [('N', .4, 'warm', n, "Nobody laughs at one second anymore. It was enough to change *EVERYTHING.*")]),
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
        m = round(max(d if not L else 0, d * .8, t + ({'8A': 1.9, '8B': 2.6, '7B': 1.0, '4B': .7}.get(i, .9 if i in ('5B', '7A', '9A') else .3))) * 30); out.append(dict(id=i, scene=int(i[:-1]), start=f0, n=m, lines=L)); f0 += m
    (H / 'timeline.json').write_text(json.dumps(out)); print(len(out), 'shots', round(f0 / 30, 1), 's', [(o['id'], round(o['n'] / 30, 1), [l['at'] for l in o['lines']], [l['end'] for l in o['lines']]) for o in out])
