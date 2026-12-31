"""English version of kuyili/q1.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a queen's lost husband and kingdom (line 1); question = who was this girl, what is her plan (1, 18); head fake = the army reaches the fort, but the armoury stands in the way (15); re-hooks = lines 1, 7, 11, 15."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'kuyili'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_q1', _d / 'q1.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'q1'
EP, TITLE, NEXT = 'Part 1', 'Unsung Warriors: Kuyili', 'Part 2: The Living Torch'
HOOK = 'One girl\\NBecame a torch'
CTA = 'What happened next? Follow'
ASK = "What was Kuyili's plan?|Tell us in the comments"
CARDS = {}
KEYS = {'oath', 'knife', 'torch', 'armoury', 'silent', 'forests', 'Udaiyal', 'Kuyili', 'life', 'problem', 'queen'}
TITLES = [('silent', 'She stayed silent', 'slide'), ('oath', "The queen's oath", 'slide'), ('problem', 'One problem', 'punch')]
TARGET = 92
TEXT = [
 "Seventeen eighty. A girl blew up a whole British armoury... by turning herself into a living torch.",
 'You will hardly find her name in history books. Today, hear the story of Kuyili.',
 'Seventeen seventy two. Sivaganga, a kingdom in Tamil Nadu, south India. Its queen, Velu Nachiyar, was no ordinary queen. Sword, horse, bow... and many languages.',
 'But that same year, the armies of the British East India Company and the Nawab of Arcot attacked Sivaganga.',
 'Near the temple of Kalaiyar Kovil, the king, Muthu Vaduganatha, was killed.',
 'The queen had to flee into the forests in the dark of night, with her little daughter.',
 'The British searched for her in every village. One day they reached a shepherd girl. Her name was Udaiyal.',
 'Tell us, where is the queen hiding? Udaiyal stayed silent.',
 'She gave her life... but she never opened her mouth.',
 'The queen swore an oath. I will return. And I will name my army... Udaiyal.',
 'For eight years, the queen trained an army of women. And the commander of that army was... Kuyili.',
 "Kuyili was the queen's most trusted friend. It is said she once saved the queen from a spy's knife.",
 'Hyder Ali, ruler of Mysore, joined her side. Horses, cannons and soldiers.',
 "Seventeen eighty. The queen's army stood before the fort of Sivaganga.",
 'But there was one problem. Inside the fort was the British armoury. Cannons, guns and gunpowder.',
 'As long as that armoury stands, Sivaganga cannot be won.',
 'Then Kuyili stepped forward. And she said...',
 'My queen, I know a way.',
]
CUT = {3: 2}   # 25 Dec setup cut: Hindi line dropped -> kept Hindi line that takes its pictures (None = drop them)
_L = [list(h) for h in _HI]
for _i, _j in CUT.items():
    if _j is not None: _L[_j][1] = _L[_j][1] + _L[_i][1] if _j < _i else _L[_i][1] + _L[_j][1]
_HI = [tuple(h) for _i, h in enumerate(_L) if _i not in CUT]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('A queen had lost her husband and her kingdom. And that armoury stood in her way. So who was this girl?', [(LINES[4][1][0][0], ''), (LINES[13][1][0][0], '')], 'tense', True))
