"""The Boy Who Couldn't Die: one narrator, slow and clear, 3 minutes, bright. python3 story.py voices | timeline"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
VOICE = 'sam'
S = []
def shot(i, d, text=None, style='warm', gap=.35): S.append((i, d, text, style, gap))
# 1 the boy
shot('1A', 4.0, "Why am I the only one in this world who *cannot die?* My name is Kael.", 'dramatic', .2)
shot('1B', 4.0, "Here, every child is born with a small *golden spark* above their head.")
shot('1C', 4.0, "When a life ends, the spark gives you one *new life.*")
shot('1D', 4.0, "But Kael was born with *no spark* at all.", 'serious')
shot('1E', 4.5, "Yet when he fell from the highest tower, he stood up without a *scratch.*", 'serious')
shot('1F', 4.0, "People were afraid. They called him *cursed.*", 'sad')
shot('1G', 4.5, "Only one girl, *Lily,* would sit beside him.")
shot('1H', 5.0, "Every night, Kael drew her stars that nobody had ever *seen.*")
# 2 the stars
shot('2A', 4.0, "Then, one evening, a star *went out.*", 'serious', .5)
shot('2B', 4.0, "The next night, ten more were *gone.*", 'serious')
shot('2C', 5.0, "And here is the strange part. Nobody remembered they had ever been *there.*", 'serious')
shot('2D', 3.5, "Nobody, except *Kael.*", 'dramatic', .4)
shot('2E', 4.5, "Then the creatures came down. They were the *Star Eaters.*", 'dramatic')
shot('2G', 4.5, "Warriors swung their swords, but the blades went straight *through,* like smoke.", 'serious')
shot('2H', 4.5, "The creatures did not bite people. They ate their *memories.*", 'serious')
# 3 the loss
shot('3A', 4.0, "Mothers forgot their children. Friends forgot their *friends.*", 'sad')
shot('3B', 4.0, "Then a Star Eater reached for *Lily.*", 'frightened')
shot('3C', 4.0, "Kael jumped in front of her. It could not *hurt* him.", 'excited')
shot('3D', 4.0, "But he was too late. Lily looked at him and asked, *who are you?*", 'sad', .4)
shot('3E', 5.0, "That hurt more than any sword. So Kael followed the creatures to find out *why.*", 'serious')
# 4 the truth
shot('4A', 4.0, "He climbed to the top of the world, where the biggest one was *waiting.*", 'serious')
shot('4B', 4.0, "When Kael touched it, he did not get *hurt.* He remembered.", 'dramatic')
shot('4C', 4.5, "He saw another sky, full of the stars he used to *draw.*", 'warm')
shot('4D', 4.5, "Long before our world, there was *another one.* And it ended.", 'serious')
shot('4E', 4.5, "Everyone in it was forgotten. Everything, except *one memory.*", 'sad')
shot('4F', 4.0, "That memory became a boy. That boy was *Kael.*", 'dramatic', .5)
shot('4G', 4.5, "He could not die, because he was never born like *us.*", 'serious')
shot('4H', 5.0, "And the Star Eaters were the *forgetting* itself. No sword can cut that.", 'serious')
# 5 the choice
shot('5A', 4.0, "Only one thing could stop them. Someone had to *remember.*", 'serious')
shot('5B', 5.0, "If Kael gave all his memories to the sky, the stars would *return.*", 'warm')
shot('5C', 4.0, "But he would become an ordinary boy, who could *die.*", 'sad')
shot('5D', 4.0, "Kael thought of Lily. And he opened his *hands.*", 'warm', .5)
shot('5E', 5.0, "He remembered every star, one by one, and said its *name.*", 'excited')
shot('5F', 4.0, "The sky filled with light. The Star Eaters *faded away.*", 'excited')
# 6 home
shot('6A', 4.0, "In the morning, everyone remembered. But Kael had forgotten the *old world.*", 'warm')
shot('6B', 4.5, "Lily ran to him. She said, I know you. You draw me *stars.*", 'warm')
shot('6C', 4.5, "And above his head, for the first time, was a small *golden spark.*", 'warm', .5)
shot('6D', 5.0, "If you could keep only one memory forever, which would you *choose?*", 'calm')
shot('6E', 3.0)
def spoken(t): return t.replace('*', '')
if sys.argv[1] == 'voices':
    J = [dict(id=i, text=spoken(t), voice=VOICE, style=st, seed=1) for i, d, t, st, g in S if t]
    (H / 'v/jobs.json').write_text(json.dumps(J)); print(len(J), 'lines', sum(len(j['text'].split()) for j in J), 'words')
else:
    def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    out = []; f0 = 0; speech = 0
    for i, d, text, st, gap in S:
        L = []; need = d
        if text:
            x = load(H / 'v' / f'{i}.wav'); e = np.sqrt(np.square(x[:len(x) // 800 * 800].reshape(-1, 800)).mean(1)); e /= np.percentile(e, 95); lv = [int(v) for v in np.digitize(e, (.12, .42, .8))]
            dur = len(x) / 24000; speech += dur
            L.append(dict(id=i, who='N', at=gap, end=round(gap + dur, 3), text=text, mouth=lv)); need = max(d, gap + dur + .4)
        m = round((need if not text else gap + dur + .4) * 30); out.append(dict(id=i, scene=int(i[:-1]), start=f0, n=m, lines=L)); f0 += m
    (H / 'timeline.json').write_text(json.dumps(out)); print(len(out), 'shots', round(f0 / 30, 1), 's; speech', round(speech, 1), 's')
