"""English version of pavankhind/p2.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the king is caught if the pass falls (line 1); question = can they hold until the cannons fire (0, 1); head fake = the king reaches the fort, but no cannon is heard yet (9); re-hooks = lines 1, 6, 8, 15."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'pavankhind'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_p2', _d / 'p2.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'p2'
EP, TITLE, NEXT = 'Part 2', 'Unsung Warriors: Pavankhind', 'Coming next: More unsung warriors'
HOOK = 'Three cannons\\NOne promise'
CTA = 'Please share this story'
ASK = 'Would you have held the pass?|Tell us in the comments'
CARDS = {}
KEYS = {'barber', 'trapped', 'thousands', 'sword', 'holy', 'cannons', 'fall', 'wounded', 'promise'}
TITLES = [('Five', 'Five hours', 'slide'), ('brother', 'Even his brother', 'punch'), ('echoed', 'Three cannons!', 'punch'), ('Pavankhind', 'The holy pass', 'slide')]
TARGET = 84
TEXT = [
 "Could three hundred warriors stop an army of thousands? Baji Prabhu promised to, until the cannons fired.",
 "Maharaj went on toward Vishalgad with half the warriors. The other three hundred stayed with Baji Prabhu.",
 "Then came Siddi Masud's army. Thousands of soldiers, wave after wave.",
 "Stones rained down from above. The enemy got trapped in the narrow pass.",
 "And at the very front was Baji Prabhu. A sword in each hand.",
 "One hour. Two hours. Five hours. Ghodkhind did not break.",
 "But one by one, the warriors began to fall. Even Baji's brother Phulaji.",
 "Baji Prabhu was wounded many times. But he kept standing. And he kept asking just one thing... have the cannons fired?",
 "Meanwhile, by evening, Maharaj reached Vishalgad.",
 "And then... the sound of three cannons echoed through the mountains!",
 "A smile came to Baji Prabhu's face. The promise was kept.",
 "And only then... did the warrior fall.",
 "Maharaj said, Baji's blood has made this pass holy. From today, its name will be Pavankhind, the holy pass.",
 "Even today, every year, thousands of people walk in the rain from Panhala to Pavankhind. On the very same path.",
 "But very few remember Shiva Kashid. The barber who died as Maharaj.",
 "One gave his face. The other gave his last breath.",
 "Because of them, the dream of Swarajya, self rule, stayed alive.",
 None,     # cut 25 Dec: setup line, viewers left here
 "Who moved you more, Baji Prabhu or Shiva Kashid? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec)
LINES.insert(1, ('If they failed, their king would be caught. And nobody knew when the cannons would fire.', [(LINES[2][1][0][0], ''), (LINES[7][1][0][0], '')], 'tense', True))
