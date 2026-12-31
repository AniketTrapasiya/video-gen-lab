"""English version of kuyili/q2.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the whole plan at the gate (line 1); question = how will Kuyili reach the armoury (1); head fake = the battle starts, but her eyes are somewhere else (5); re-hooks = lines 1, 5, 7, 13."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'kuyili'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_q2', _d / 'q2.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'q2'
EP, TITLE, NEXT = 'Part 2', 'Unsung Warriors: Kuyili', 'Coming next: More unsung warriors'
HOOK = 'Flower baskets\\NSwords inside'
CTA = 'Please share this story'
ASK = 'Why was Kuyili forgotten?|Tell us in the comments'
CARDS = {}
KEYS = {'first', 'swords', 'flowers', 'flames', 'lamp', 'folk', 'armoury', 'Kuyili', 'signal', 'blast', 'ash'}
TITLES = [('signal', 'The signal', 'slide'), ('blast', 'The armoury is gone', 'punch'), ('Seventy', '77 years before Jhansi', 'slide')]
TARGET = 86
TEXT = [
 "A festival. Baskets of flowers. And under those flowers... swords.",
 "Seventeen eighty, the festival of Vijayadashami. That day, women were allowed into the fort to pray at its temple.",
 "The women of the Udaiyal army entered the fort dressed as worshippers. At the front was Kuyili.",
 "Outside, the queen gave the signal... and inside the temple, the battle began!",
 "But Kuyili's eyes were somewhere else. On the armoury.",
 "She poured all the ghee, the butter oil from the temple lamps, over herself.",
 "Then she picked up a burning lamp...",
 "And wrapped in flames, she leapt straight into the armoury.",
 "A huge blast! All the British gunpowder, turned to ash in a moment.",
 "Without weapons, the British could not hold on. After eight years, Queen Velu Nachiyar won back her Sivaganga.",
 "She became the first Indian queen to defeat the British in battle. Seventy seven years before the Rani of Jhansi.",
 "In Tamil Nadu, she is still called Veeramangai. The brave woman.",
 "But Kuyili? She had no palace, no crown. Only ashes... and a promise she kept.",
 "It is said she was the first warrior of India's freedom struggle to give her life this way.",
 "And Udaiyal? The shepherd girl who never spoke. Her name lived on as the queen's army.",
 "This story is not found in British books. It stayed alive in Tamil folk songs.",
 "Kuyili. Udaiyal. Velu Nachiyar.",
 None,     # cut 25 Dec: setup line, viewers left here
 "Kuyili chose the fire, so that others could win. Could you have made that choice? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec)
LINES.insert(1, ('If one guard looked under them, it was all over. So how would Kuyili reach the armoury?', [(LINES[2][1][0][0], ''), (LINES[4][1][0][0], '')], 'tense', True))
