"""The Girl Who Was Afraid of Darkness: shots, lengths and lines as data. python3 story.py voices | timeline"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
CAST = dict(N=('sam', 1.0), NORA=('maya', 1.08), GRAN=('nina', .94), KID=('omar', 1.3), DEEP=('nina', .8))
f, s_, n = 'fast', 'slow', None
S = [('1A', 5.0, [('N', .15, 'serious', n, "Every night, Nora lights one candle. Because without it, something comes *CLOSER.*")]),
     ('1B', 4.0, [('NORA', .4, 'frightened', n, "Don't go out. Please don't go *OUT.*")]),
     ('1C', 5.0, [('N', .2, 'warm', f, "She even carried a lantern at noon. Everybody *LAUGHED.*"), ('KID', .3, 'excited', f, "Scared of the dark? *BABY!*")]),
     ('2A', 5.0, [('N', .3, 'dramatic', n, "Then one morning, in the middle of a blue sky, the sun switched *OFF.*")]),
     ('2B', 4.5, [('N', .3, 'serious', n, "It didn't set. It clicked off. Like a *LAMP.*")]),
     ('2C', 5.0, [('N', .7, 'whispering', n, "And out of every shadow, something stood *UP.*")]),
     ('2D', 4.5, [('N', .2, 'dramatic', f, "The monsters swallowed every light in *TOWN.*")]),
     ('2E', 4.0, [('GRAN', .4, 'frightened', f, "Run, Nora! Keep your candle *LIT!*")]),
     ('3A', 5.0, [('N', .4, 'dramatic', f, "She ran into the forest. The monsters ran *FASTER.*")]),
     ('3B', 5.0, [('N', .6, 'serious', n, "Then she fell. And there was nowhere left to *GO.*")]),
     ('3C', 7.0, [('N', .6, 'calm', n, "But the monster didn't touch her. It held its hands around her candle. And it began to *CRY.*")]),
     ('3D', 5.5, [('NORA', .5, 'tender', n, "You're not hunting us. You're looking for *SOMETHING.*")]),
     ('3E', 5.0, [('DEEP', .6, 'sad', s_, "They stole our *LIGHT.*")]),
     ('4A', 5.0, [('N', .3, 'calm', n, "It took her hand, and led her under the oldest tree in the *WORLD.*")]),
     ('4B', 6.0, [('N', .4, 'warm', n, "Long ago, all people lived down here. The dark was not scary. It was *HOME.*")]),
     ('4C', 5.5, [('N', .3, 'warm', n, "Every shadow carried a small light in its chest, and shared it with *EVERYONE.*")]),
     ('4D', 5.5, [('N', .3, 'serious', n, "But people wanted more. So one night, they took them *ALL.*")]),
     ('4E', 6.0, [('N', .3, 'serious', n, "They locked the lights inside an iron ball, set it on fire, and hung it in the *SKY.*")]),
     ('4F', 5.0, [('NORA', .7, 'frightened', n, "The sun... is a *PRISON.*")]),
     ('5A', 5.0, [('DEEP', .5, 'sad', n, "And now, the lights inside are *DYING.*")]),
     ('5B', 5.0, [('NORA', .5, 'serious', n, "Then I'll go up there, and let them *OUT.*")]),
     ('5C', 5.5, [('N', .3, 'sad', n, "But the way was completely dark. And her candle would scare the path *AWAY.*")]),
     ('5D', 6.5, [('N', .4, 'calm', n, "So the girl who was afraid of darkness blew it out *HERSELF.*")]),
     ('5E', 6.0, [('N', 1.2, 'warm', s_, "And for the first time, she could *SEE.*")]),
     ('6A', 6.0, [('N', .4, 'warm', n, "The monsters held each other's hands, and became a stairway to the *SUN.*")]),
     ('6B', 6.0, [('N', .5, 'calm', n, "Inside were a million little lights, cold, and *SHAKING.*")]),
     ('6C', 5.5, [('NORA', .6, 'tender', n, "I'm sorry. We forgot you were *ALIVE.*")]),
     ('6D', 4.5, [('NORA', .4, 'excited', f, "Go *HOME!*")]),
     ('7A', 6.5, [('N', .6, 'warm', n, "Every light fell back to its own shadow. And the monsters weren't monsters *ANYMORE.*")]),
     ('7B', 6.0, [('N', .4, 'warm', n, "The sun never came back. Nobody needed it. Now, the dark was full of *STARS.*")]),
     ('7C', 7.0, [('DEEP', .5, 'tender', n, "Shall I leave a light *ON?*"), ('NORA', .7, 'calm', n, "No. I like it *DARK.*")]),
     ('8A', 3.8, [])]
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
        m = round(max(d if not L else 0, d, t + (1.0 if i in ('3C', '3E', '4F', '5E', '7A', '7C') else .6)) * 30); out.append(dict(id=i, scene=int(i[:-1]), start=f0, n=m, lines=L)); f0 += m
    (H / 'timeline.json').write_text(json.dumps(out)); print(len(out), 'shots', round(f0 / 30, 1), 's', [(o['id'], round(o['n'] / 30, 1), [l['at'] for l in o['lines']], [l['end'] for l in o['lines']]) for o in out])
