"""English version of d3.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): question = is it Krishna's city (line 0); stakes = a story millions believe, called false (1); head fake = historians say it never existed (11); re-hooks = lines 1, 12, 20. The epic is told as the epic, the finds as finds."""
from d3 import LINES as _HI
LANG, PICS = 'en', 'd3'
EP, TITLE, NEXT = 'Story 1', 'Secrets of Dwarka', 'Next story: The Golden City'
HOOK = 'Under the sea\\NKrishna\'s city?'
CTA = 'Follow for the next story'
ASK = "Is it really Krishna's city?|Tell us in the comments"
CARDS = {}
KEYS = {'golden', 'sea', 'arrow', 'sink', 'never', 'walls', 'pottery', 'debated', 'city'}
TITLES = [('rose', 'The sea rose', 'punch'), ('existed', 'Just a story?', 'slide'), ('walls', 'Walls under the sea', 'punch'), ('debated', 'How old is it?', 'slide')]
TARGET = 105
TEXT = [
 "Is Krishna's golden city really hidden under the sea? What did scientists find there?",
 "Today, crowds of pilgrims visit Krishna's temple in Dwarka, Gujarat. But it is said the real Dwarka lies under the sea in front of it.",
 "The Mahabharata tells how Dwarka ended. Krishna's clan, the Yadavas, were already gone. Krishna sat alone under a tree.",
 "A hunter named Jara mistook his foot for a deer, and shot an arrow.",
 "And Krishna left this earth.",
 "Arjuna reached Dwarka. He led the survivors out of the city.",
 "The moment the last man stepped out, the sea rose.",
 "Waves crashed over the palaces. The golden city began to sink before their eyes.",
 "Arjuna turned back to look. Where Dwarka stood, there was only water.",
 "For thousands of years, this was thought to be just a story.",
 "Historians said Dwarka never existed at all.",
 "Then in nineteen sixty three, there was a dig near the Dwarka temple. Very old pottery came out of the ground.",
 "In the nineteen eighties, marine archaeologist Doctor Rao and his team went down into the sea.",
 "And on the sea floor, they found long walls of cut stone.",
 "Round towers, like those of a fort.",
 "Stone anchors, used to tie old ships.",
 "Clay pots, beads, and seals.",
 "Near Bet Dwarka, an island close by, similar remains were found.",
 "Doctor Rao said this was a big fortified port city that sank into the sea.",
 "But how old is this city? That is still debated. Some say three and a half thousand years, some say less.",
 "Is this Krishna's Dwarka? No one can say for sure.",
 "But one thing is certain. Under that sea, stones cut by human hands really are there.",
 "And every evening, the people of Dwarka offer a lamp to that same sea.",
 "As if they still remember their lost city.",
 "So what do you think lies under that sea? Krishna's city, or just an old port?",
]
CUT = {1: 2, 3: 4}   # 25 Dec setup cut: Hindi line dropped -> kept Hindi line that takes its pictures (None = drop them)
_L = [list(h) for h in _HI]
for _i, _j in CUT.items():
    if _j is not None: _L[_j][1] = _L[_j][1] + _L[_i][1] if _j < _i else _L[_i][1] + _L[_j][1]
_HI = [tuple(h) for _i, h in enumerate(_L) if _i not in CUT]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('Millions believe it. Historians called it a myth. Then, divers went down to look.', [(LINES[13][1][0][0], ''), (LINES[12][1][0][0], '')], 'tense', True))
