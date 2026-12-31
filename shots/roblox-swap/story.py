"""I Wished For His Life (rich boy / poor boy body swap): one narrator, clear pace, bright. python3 story.py voices | timeline"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
VOICE = 'sam'
S = []
def shot(i, d, text=None, style='cheerful', gap=.35): S.append((i, d, text, style, gap))
# 1 two boys, one gate
shot('0A', 4.0, "Two boys. Same birthday. Same wish: *I want his life.*", 'dramatic', .15)
shot('1A', 4.0, "Milo sold balloons outside the *tallest gate* in the city.", 'cheerful')
shot('1B', 4.0, "Behind that gate lived Zane, the *richest boy* in town.")
shot('1C', 4.0, "Milo saw Zane's golden car and thought, *lucky boy.*", 'wry')
shot('1D', 4.5, "Zane saw Milo laughing with his brothers and thought... *lucky boy.*", 'wry')
shot('1E', 4.5, "On their birthday, Zane got a cake as big as a car. And a *video call* from his dad.", 'wry')
shot('1F', 4.5, "Milo got a tiny cake, one candle, and a family singing *very badly.*", 'cheerful')
shot('1G', 4.5, "At the same second, both boys blew out the *candles.*", 'dramatic', .4)
shot('1H', 3.5, "Every light in the city blinked. And the wish had one rule: if they still wanted it at the next midnight... it would last *forever.*", 'dramatic')
# 2 Milo in the mansion
shot('2A', 4.5, "Milo woke up in a bed bigger than his whole house. In *Zane's body.*", 'excited', .5)
shot('2B', 4.0, "He looked in the mirror and screamed. Inside, he was still Milo. Then he *smiled.*", 'excited')
shot('2C', 4.0, "He slid into a pool. He ordered a tower of pizza. Forever sounded *perfect.*", 'excited')
shot('2D', 4.5, "The butler bowed to him. So Milo bowed back. Lower. *Much lower.*", 'wry')
shot('2E', 4.0, "At dinner, there were *eleven forks.* He used his hands.", 'wry')
# 3 Zane in the tiny house
shot('3A', 4.5, "Across town, Zane woke up squeezed between *three little brothers.*", 'cheerful', .5)
shot('3B', 4.0, "His shower was one bucket of *cold water.*", 'wry')
shot('3C', 4.0, "And Mum handed him a hundred potatoes to *peel.*", 'wry')
shot('3D', 4.5, "He tried to pay for the bus with a *gold card.* The driver laughed. Zane counted the hours to *midnight.*", 'wry')
# 4 the turn
shot('4A', 4.5, "But that night, Milo ate alone at a table for *twenty people.*", 'sad', .5)
shot('4B', 4.5, "His phone buzzed. Busy today, champ. Happy birthday. That was *all.*", 'sad')
shot('4C', 4.0, "In the tiny house, the power went *out.*", 'serious', .4)
shot('4D', 5.0, "Nobody complained. Mum lit a candle, and everyone made *shadow animals* on the wall.", 'warm')
shot('4E', 4.5, "And Zane laughed. Really laughed. For the *first time* in years. Now neither boy was sure he wanted to go *back.*", 'warm')
# 5 fixing each other's lives
shot('5A', 4.5, "Next morning, Milo walked into Zane's dad's office and asked one thing.", 'serious', .5)
shot('5B', 4.0, "Can we eat dinner together? *Just once?*", 'tender')
shot('5C', 4.5, "His dad stared at him. Then he *cancelled* every meeting.", 'warm')
shot('5D', 4.5, "Meanwhile, Zane turned the balloon cart into *wish balloons.*", 'excited')
shot('5E', 4.0, "By noon, the line went all the way *around the block.*", 'excited')
# 6 midnight
shot('6A', 4.0, "Midnight came. They could keep the wish forever. Both boys said *no.*", 'dramatic', .5)
shot('6B', 4.5, "Zane woke up in his own bed. His dad was waiting with *breakfast.*", 'warm')
shot('6C', 4.5, "Milo woke up at home, to a pile of money from the *wish balloons.*", 'warm')
shot('6D', 4.5, "That day, Zane walked out of the tall gate. Not to buy balloons. To *play.*", 'warm')
# 7 the twist
shot('7A', 5.0, "Years later, Milo found two hospital tags in an old box.", 'serious', .5)
shot('7B', 5.0, "Same hospital. Same day. Same *minute.*", 'dramatic', .4)
shot('7C', 4.5, "Were Zane and Milo *switched at birth?* Tell us in the comments.", 'serious')
shot('7D', 3.0)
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
