"""The Player Who Never Logged Out: shots, lengths and lines as data. python3 story.py voices | timeline
Vertical remake of shots/player-never-logged-out (the original is untouched). Alex=omar, Mia=sofia, Jack=bob, Ethan=jon, narrator=sam."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
CAST = dict(N=('sam', 1.0), ALEX=('omar', 1.12), MIA=('sofia', 1.08), JACK=('bob', 1.08), ETHAN=('jon', 1.0), ENGINE=('aliya', .92))
f, n, s_ = 'fast', None, 'slow'
S = []
def shot(i, d, *L): S.append((i, d, L))      # line = (who, gap, style, pace, text)
# cold open
shot('1A', 2.4, ('ETHAN', .5, 'whispering', n, "You said you'd come *BACK.*"))
shot('1B', 2.2)
shot('1C', 2.6, ('N', .15, 'dramatic', f, "Midnight. Three friends, one private *WORLD.*"))
shot('1D', 2.0, ('JACK', .1, 'excited', f, "Last one there buys *SNACKS!*"))
shot('1E', 2.0)
shot('1F', 2.4, ('MIA', .15, 'serious', f, "Wait. A fourth player just *JOINED.*"))
shot('1G', 2.6, ('ETHAN', .35, 'calm', n, "Hello, *ALEX.*"))
# warning
shot('2A', 2.4, ('ALEX', .15, 'serious', f, "Who *ARE* you?"))
shot('2B', 3.0, ('ETHAN', .15, 'serious', f, "At midnight, this world gets *DELETED.*"))
shot('2C', 2.2, ('JACK', .15, 'wry', f, "Nice *PRANK,* dude."))
shot('2D', 2.0)
shot('2E', 2.4, ('MIA', .1, 'frightened', f, "The clock is going *BACKWARDS!*"))
# erasure
shot('3A', 2.4)
shot('3B', 2.0, ('MIA', .1, 'excited', f, "*RUN!*"))
shot('3C', 2.2)
shot('3D', 2.2, ('N', .1, 'dramatic', f, "Their city was being *ERASED.*"))
shot('3E', 2.2)
shot('3F', 2.4, ('ETHAN', .1, 'serious', f, "Under the old station. *HURRY!*"))
# underground
shot('4A', 2.4)
shot('4B', 2.8, ('N', .2, 'serious', f, "Down there, every world had a *SWITCH.*"))
shot('4C', 2.4, ('MIA', .15, 'frightened', f, "Ours says *DELETE.*"))
shot('4D', 2.6, ('ALEX', .2, 'serious', n, "I know that *MARK.*"))
# memory
shot('5A', 3.0, ('N', .3, 'warm', n, "He and Ethan carved it when they were *LITTLE.*"))
shot('5B', 2.8, ('ALEX', .2, 'cheerful', f, "Best friends. *FOREVER.*"))
shot('5C', 3.0, ('ETHAN', .2, 'sad', n, "Promise you'll log back *IN?*"))
shot('5D', 2.6, ('N', .3, 'sad', n, "Alex never *DID.*"))
shot('5E', 2.6, ('ALEX', .3, 'sad', n, "Ethan... you *WAITED?*"))
shot('5F', 2.2, ('ETHAN', .3, 'calm', n, "Every *NIGHT.*"))
# betrayal
shot('6A', 3.0, ('JACK', .1, 'frightened', f, "It offered me unlimited credits. I clicked *YES!*"))
shot('6B', 2.2, ('ENGINE', .2, 'serious', f, "Final reset. *STARTED.*"))
shot('6C', 2.8)
shot('6D', 2.4, ('ETHAN', .1, 'excited', f, "That's the *ERASER!*"))
# chase
shot('7A', 2.2)
shot('7B', 2.0)
shot('7C', 1.8, ('JACK', .15, 'frightened', f, "*ALEX!*"))
shot('7D', 3.2, ('ALEX', 1.1, 'excited', f, "I've *GOT* you!"))
shot('7E', 2.2, ('ETHAN', .1, 'excited', f, "Go! I'll *HOLD* it!"))
shot('7F', 2.4)
# choice
shot('8A', 2.8, ('ENGINE', .2, 'serious', n, "One player must stay *CONNECTED.*"))
shot('8B', 2.4, ('ALEX', .1, 'excited', f, "Then *I'll* stay!"))
shot('8C', 3.0, ('ETHAN', .2, 'warm', n, "No. You have people *WAITING.*"))
shot('8D', 2.4, ('ALEX', .2, 'sad', n, "I won't leave you *AGAIN.*"))
shot('8E', 3.0, ('ETHAN', .2, 'warm', s_, "You came back. That's *ENOUGH.*"))
shot('8F', 2.6)
shot('8G', 2.4)
# return and twist
shot('9A', 2.8, ('N', .4, 'warm', n, "The sun came up. The city was still *THERE.*"))
shot('9B', 2.4, ('JACK', .2, 'sad', n, "I'll earn your trust *BACK.*"))
shot('9C', 2.4, ('MIA', .2, 'warm', n, "We rebuild it. *TOGETHER.*"))
shot('10A', 2.4)
shot('10B', 2.6, ('N', .2, 'serious', n, "One friend request. From *ETHAN.*"))
shot('10C', 2.6, ('ALEX', .5, 'whispering', n, "But you're *OFFLINE...*"))
shot('10D', 3.0, ('ETHAN', .5, 'whispering', s_, "I never logged *OUT.*"))
shot('10E', 3.4, ('ETHAN', .9, 'frightened', f, "Alex... who is *THAT?*"))
shot('10F', 4.0)
def spoken(t): return ' '.join(w.capitalize() if k == 0 and w.isupper() and len(w) > 1 else w.lower() if w.isupper() and len(w.strip(".,!?'")) > 1 else w for k, w in enumerate(t.replace('*', '').split()))
if sys.argv[1] == 'voices':
    J = [dict(id=f'{i}{k}', text=spoken(text), voice=CAST[who][0], style=st, seed=1, **({'pace': pace} if pace else {})) for i, d, L in S for k, (who, at, st, pace, text) in enumerate(L)]
    (H / 'v/jobs.json').write_text(json.dumps(J)); print(len(J))
else:
    def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    out = []; f0 = 0
    for i, d, ls in S:
        t = 0; L = []
        for k, (who, at, st, pace, text) in enumerate(ls):
            x = load(H / 'v' / f'{i}{k}.wav'); at = t + at; e = np.sqrt(np.square(x[:len(x) // 800 * 800].reshape(-1, 800)).mean(1)); e /= np.percentile(e, 95); lv = [int(v) for v in np.digitize(e, (.12, .42, .8))]
            dur = len(x) / 24000 / CAST[who][1]
            L.append(dict(id=f'{i}{k}', who=who, at=round(at, 3), end=round(at + dur, 3), text=text, mouth=lv)); t = at + dur
        m = round(max(d, t + .25) * 30); out.append(dict(id=i, scene=int(i[:-1]), start=f0, n=m, lines=L)); f0 += m
    (H / 'timeline.json').write_text(json.dumps(out)); print(len(out), 'shots', round(f0 / 30, 1), 's')
