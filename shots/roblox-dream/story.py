"""The whole script as data: every shot of scenes 3-19, its length and its spoken lines. python3 story.py voices | python3 story.py timeline"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
# voice, pitch, extra gain
CAST = dict(N=('sam', 1.0), KAEL=('omar', 1.14), LYRA=('sofia', 1.12), WREN=('nina', .94), WRENY=('nina', 1.0), BROCK=('bob', 1.12), YBROCK=('omar', 1.3), ENGINE=('aliya', .92), GIRL=('maya', 1.12), CHILD=('maya', 1.2), HOLLOW=('nina', .8))
S = {}
def shot(i, d, *lines): S.setdefault(int(i[:-1]), []).append((i, d, lines))      # line = (who, start or gap, style, pace, text)
f, s_, n = 'fast', 'slow', None
shot('3A', 7, ('N', .4, 'warm', f, "At five years old, every child is given one dream. It stays in their chest *FOREVER.*"))
shot('3B', 5, ('ENGINE', 2.4, 'documentary', s_, "Dreams detected. *ZERO.*"))
shot('3C', 6, ('N', .9, 'sad', n, "That had never happened *BEFORE.*"), ('CHILD', .5, 'calm', n, "Mum, is he *BROKEN?*"))
shot('3D', 6, ('N', .8, 'warm', n, "Only one person stayed. An old woman who sold *NOODLES.*"))
shot('4A', 5, ('N', .3, 'serious', f, "No dream meant no school, no home, and no *DOORS.*"))
shot('4B', 7, ('BROCK', 1.3, 'excited', f, "My dream powers a whole street! What do you power, Zero? *NOTHING!*"))
shot('4C', 6.5, ('WREN', 1.2, 'warm', n, "You know what's good about an empty cup, Kael? It has *ROOM.*"))
shot('4D', 3.2)
shot('5A', 4.5, ('N', .5, 'warm', n, "Only one person ever sat with him. *LYRA.*"))
shot('5B', 9, ('LYRA', .4, 'warm', n, "My book says there used to be stars. The city got too *BRIGHT.*"), ('LYRA', .7, 'calm', n, "If you had one dream, what would it *BE?*"))
shot('5C', 7.5, ('KAEL', 3.0, 'warm', s_, "A star. Just one. So you could *SEE* it."))
shot('5D', 4.5, ('LYRA', 1.0, 'warm', n, "I'm keeping this until I'm a *HUNDRED.*"))
shot('5E', 8, ('KAEL', .5, 'sad', s_, "What if there's really nothing in *HERE?*"), ('LYRA', 1.2, 'warm', n, "Then there's lots of space for *ME.*"))
shot('6A', 4.5, ('N', .4, 'serious', n, "Then, at midnight, the whole city fell asleep. At *ONCE.*"))
shot('6B', 6.4)
shot('6C', 6, ('LYRA', 2.4, 'frightened', f, "What... what *HAPPENED?*"), ('KAEL', .4, 'frightened', n, "You let *GO.*"))
shot('6D', 5, ('N', .5, 'calm', n, "As long as she was touching him, she stayed *AWAKE.*"))
shot('7A', 5, ('LYRA', 1.2, 'whispering', n, "Something is stealing their *DREAMS.*"))
shot('7B', 5, ('KAEL', 1.5, 'sad', s_, "Wren? Wren, *PLEASE.*"))
shot('7C', 6.5, ('N', 1.4, 'serious', s_, "The old people had a name for it. The *HOLLOW.*"))
shot('7D', 5.5, ('HOLLOW', 2.2, 'whispering', s_, "Give it *BACK.*"))
shot('7E', 7)
shot('8A', 6, ('KAEL', 1.0, 'excited', f, "Don't let *GO!*"))
shot('8B', 5.5)
shot('8C', 6.5, ('LYRA', 1.6, 'whispering', n, "It can't *TOUCH* you."), ('N', .4, 'serious', n, "There was nothing in him to *TAKE.*"))
shot('8D', 7)
shot('8E', 7, ('LYRA', 4.4, 'frightened', n, "It's behind us, *ISN'T* it?"))
shot('8F', 4.5, ('LYRA', 1.6, 'frightened', f, "*KAEL!*"))
shot('9A', 5)
shot('9B', 6, ('N', .8, 'calm', n, "Under the city, where every pipe *ENDED,* was the Dream Engine."))
shot('9C', 5.5, ('ENGINE', 2.9, 'documentary', s_, "Welcome back, *KAEL.*"))
shot('9D', 5.5, ('LYRA', .6, 'frightened', n, "Why does it know your *NAME?*"), ('KAEL', .5, 'frightened', n, "I've never been *HERE.*"))
shot('9E', 8.5, ('ENGINE', .4, 'documentary', n, "Power at four percent. All stolen dreams are *INSIDE.*"), ('LYRA', .3, 'excited', f, "Then let's go and get them *BACK!*"))
shot('10A', 9, ('N', 2.2, 'warm', n, "A thousand years of dreams. Every single one the city ever *BURNED.*"))
shot('10B', 5, ('KAEL', 1.4, 'tender', s_, "So this is what it's *LIKE.*"))
shot('10C', 6, ('YBROCK', 3.3, 'sad', n, "Don't go. *PLEASE.*"))
shot('10D', 4.5, ('N', .5, 'calm', n, "Even Brock was only somebody who missed his *DAD.*"))
shot('10E', 8.5, ('KAEL', 5.2, 'excited', f, "Lyra! I'm in somebody's *DREAM!*"))
shot('10F', 8, ('KAEL', 4.2, 'warm', n, "What was *IT?*"), ('LYRA', .4, 'calm', n, "Nothing. Just my favourite *ONE.*"))
shot('11A', 5, ('N', 1.0, 'calm', n, "And one dream was about *HIM.*"))
shot('11B', 7.5, ('WRENY', .7, 'serious', n, "The Hollow is waking. It takes anyone who dreams. So I made a boy who *DOESN'T.*"))
shot('11C', 5.5, ('KAEL', 1.5, 'sad', s_, "I wasn't born. I was *BUILT.*"))
shot('11D', 8, ('WRENY', 2.0, 'sad', n, "He was meant to be a key. But he looked at me. So I took him *HOME.*"))
shot('11E', 5, ('LYRA', .9, 'warm', n, "Keys don't fold paper *STARS.*"))
shot('12A', 5, ('HOLLOW', 2.0, 'dramatic', s_, "Give it *BACK!*"))
shot('12B', 7, ('LYRA', 1.0, 'excited', f, "Hold on to *SOMETHING!*"))
shot('12C', 7, ('N', 3.6, 'dramatic', f, "Everything he broke grew *BACK.*"))
shot('12D', 7)
shot('12E', 7.5)
shot('12F', 6.5, ('LYRA', 3.0, 'frightened', f, "Kael, I can't *FEEL* my hands!"))
shot('12G', 4)
shot('13A', 6, ('N', .9, 'calm', s_, "It wasn't made of darkness. It was made of *DREAMS.*"))
shot('13B', 7, ('KAEL', .9, 'tender', s_, "Every dream they burned, and nobody *REMEMBERED.* That's *YOU.*"))
shot('13C', 7.5, ('HOLLOW', .8, 'whispering', s_, "Give it *BACK.*"), ('KAEL', .5, 'tender', n, "You're not stealing them. You want to go *HOME.*"))
shot('13D', 5.5, ('N', 1.2, 'serious', n, "The monster was everything the city had *FORGOTTEN.*"))
shot('14A', 5.5, ('ENGINE', 1.2, 'documentary', n, "Power at one percent. Sleepers will not *WAKE.*"))
shot('14B', 8, ('KAEL', .9, 'serious', n, "Can you give the dreams back? Every morning, to *EVERYONE?*"), ('ENGINE', .4, 'documentary', s_, "Yes. With the *KEY.*"))
shot('14C', 7.5, ('ENGINE', .5, 'documentary', n, "But the Engine must burn something to start. Every memory of *YOU.*"))
shot('14D', 7, ('LYRA', .5, 'sad', f, "No. No! They didn't even *LIKE* you! You don't owe them *ANYTHING!*"))
shot('14E', 5, ('KAEL', 1.8, 'tender', s_, "They were just as empty as *ME.*"))
shot('14F', 8, ('N', 3.0, 'serious', n, "The monster held up the roof. It was buying them *TIME.*"))
shot('15A', 8.5, ('LYRA', 1.0, 'sad', n, "If you untie it, I'll fall asleep. And when I wake *UP...*"), ('KAEL', .5, 'tender', s_, "You won't be *SAD.*"))
shot('15B', 6, ('LYRA', 1.2, 'sad', s_, "I want to be *SAD.*"))
shot('15C', 9.5, ('LYRA', .5, 'sad', n, "I'll find you. I don't know how. But I'll *FIND* you."), ('KAEL', .5, 'tender', n, "I know. You never listen to *ANYONE.*"))
shot('15D', 8, ('N', 3.6, 'calm', n, "He told the star something. You'll hear it *LATER.*"))
shot('15E', 9, ('LYRA', 3.2, 'whispering', s_, "Kael... Kael..."))
shot('15F', 5)
shot('16A', 7.5, ('ENGINE', .8, 'documentary', s_, "Dreams detected. *ZERO.*"), ('KAEL', .5, 'serious', n, "I know. That's why there's *ROOM.*"))
shot('16B', 7.5, ('N', .8, 'sad', n, "One by one, he was taken out of every *DAY* he had ever lived."))
shot('16C', 6)
shot('16D', 9)
shot('16E', 6, ('KAEL', 2.0, 'whispering', s_, "Goodnight, *LYRA.*"))
shot('17A', 8, ('GIRL', 4.2, 'excited', f, "Daddy! I was a whale! I *REMEMBER!*"))
shot('17B', 6.5, ('N', .5, 'warm', n, "For the first time in a thousand years, everyone remembered *EVERYTHING.*"))
shot('17C', 8.5, ('BROCK', 4.4, 'calm', n, "Here. My dad used to *HELP* me, too."))
shot('17D', 4.5, ('N', .9, 'sad', s_, "Everything, except one *BOY.*"))
shot('17E', 8.5, ('WREN', 4.6, 'calm', s_, "Now, who did I make *THAT* for?"))
shot('17F', 7, ('LYRA', 1.6, 'calm', n, "Excuse me. Do you know whose this *IS?*"))
shot('18A', 6, ('N', 1.0, 'warm', n, "The city burned less now. So the stars came *BACK.*"))
shot('18B', 6.5, ('LYRA', 1.2, 'sad', s_, "Why am I crying? Who did I *LOSE?*"))
shot('18C', 5)
shot('18D', 10, ('KAEL', 2.4, 'tender', n, "Hi. You don't know me. The Engine took everyone's memories of me. But it never asked for *MINE.*"))
shot('18E', 10, ('KAEL', .6, 'tender', n, "So this one's yours. We sat here. You fell doing a cartwheel. It was the best day I ever *HAD.*"))
shot('18F', 9.5, ('LYRA', 5.6, 'whispering', s_, "*KAEL.*"))
shot('19A', 6, ('ENGINE', 3.0, 'documentary', n, "Memory detected. One *PERSON.*"))
shot('19B', 8, ('ENGINE', .8, 'documentary', s_, "Unknown dreamer, inside the Engine. *NAME...*"))
shot('19C', 6, ('N', 1.2, 'calm', s_, "Forgotten things don't disappear. They go *DOWN* there."))
shot('19D', 9)
shot('19E', 7.5, ('LYRA', 3.0, 'whispering', s_, "Kael? Are you in *THERE?*"))
shot('19F', 4.5, ('ENGINE', .8, 'tender', s_, "First dream, *BEGINNING.*"))
shot('19G', 7)
def lines():
    for sc, shots in S.items():
        for i, d, ls in shots:
            for k, l in enumerate(ls): yield f'{i}{k}', i, l
SAY = {'Kael': 'Kale', 'KAEL': 'Kale'}
def spoken(t):
    t = t.replace('*', '')
    for a, b in SAY.items(): t = t.replace(a, b)
    return ' '.join(w.capitalize() if w.isupper() and len(w.strip(".,!?'")) > 1 and k == 0 else w.lower() if w.isupper() and len(w.strip(".,!?'")) > 1 else w for k, w in enumerate(t.split()))
if __name__ == '__main__' and sys.argv[1] == 'voices':
    jobs = []
    for lid, i, (who, at, style, pace, text) in lines():
        vs = ['nina', 'omar', 'sofia', 'sam', 'jon', 'maya'] if who == 'HOLLOW' else [CAST[who][0]]
        for k, v in enumerate(vs): jobs.append(dict(id=lid + (f'_{k}' if len(vs) > 1 else ''), text=spoken(text), voice=v, style=style, seed=1, **({'pace': pace} if pace else {})))
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    for k in range(n): (H / 'v' / f'jobs{k}.json').write_text(json.dumps(jobs[k::n], indent=0))
    print(len(jobs))
if __name__ == '__main__' and sys.argv[1] == 'timeline':
    import subprocess, wave
    import numpy as np
    def load(p, sr=24000): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    out = []; f0 = 0; est = 0
    for sc, shots in S.items():
        for i, d, ls in shots:
            t = 0; L = []
            for k, (who, at, st, pace, text) in enumerate(ls):
                p = H / 'v' / f'{i}{k}{"_0" if who == "HOLLOW" else ""}.wav'; at = t + at
                if p.exists():
                    x = load(p); q = 800; e = np.sqrt(np.square(x[:len(x) // q * q].reshape(-1, q)).mean(1)); e = e / np.percentile(e, 95); lv = [int(v) for v in np.digitize(e, (.12, .42, .8))]
                    for j in range(1, len(lv) - 1, 2):
                        if lv[j] and lv[j - 1] and abs(lv[j] - lv[j - 1]) == 2: lv[j] = lv[j - 1]
                    dur = len(x) / 24000
                else: est += 1; dur = len(text.split()) * .36; lv = [(j // 3) % 3 + 1 for j in range(int(dur * 30))]
                L.append(dict(id=f'{i}{k}', who=who, at=round(at, 3), end=round(at + dur, 3), text=text, mouth=lv)); t = at + dur
            hold = 2.0 if i in ('15B', '18F') else 1.2 if i in ('15E', '16E', '17E') else .5
            n = round(max(d, t + hold) * 30); out.append(dict(id=i, scene=sc, start=f0, n=n, lines=L)); f0 += n
    (H / 'timeline.json').write_text(json.dumps(out)); print('shots', len(out), 'seconds', round(f0 / 30, 1), 'lines estimated', est, 'longer than planned:', [(o['id'], round(o['n'] / 30, 1)) for o, (i, d, l) in zip(out, [x for v in S.values() for x in v]) if o['n'] > d * 30 + 8])
