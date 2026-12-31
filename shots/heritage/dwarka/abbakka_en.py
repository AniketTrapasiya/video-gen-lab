"""English version of abbakka.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = her people and their port (line 1); question = how can so few win (1); head fake = the treaty, they go home (7); re-hooks = lines 1, 8, 17. Legends stay marked as legends."""
from abbakka import LINES as _HI
LANG, PICS = 'en', 'abbakka'
EP, TITLE, NEXT = 'Full Story', 'Rani Abbakka', 'Next story: Golden Dwarka'
HOOK = 'Two hundred men\\NAnd one queen'
CTA = 'Follow for the next story'
ASK = 'Had you heard of Abbakka?|Tell us in the comments'
CARDS = {}
KEYS = {'queen', 'tax', 'war', 'empty', 'dark', 'attacked', 'fire', 'betrayal', 'enemy', 'legend'}
TITLES = [('no', 'Her answer: no!', 'punch'), ('empty', 'The throne was empty', 'slide'), ('betrayal', 'Betrayed', 'punch')]
TARGET = 105
TEXT = [
 'Only two hundred soldiers, against the army of Portugal. What did this queen do that night?',
 'This is the story of Rani Abbakka, queen of Ullal, on the coast of Karnataka in south India.',
 'Her uncle taught her the sword and the art of war. Then he handed her the crown.',
 'Her port, Ullal, was rich with the spice trade. And that caught the eye of the Portuguese.',
 'They said, pay us tax. Or there will be war.',
 "The queen's answer was, no!",
 'In fifteen fifty five, Portuguese ships came to attack. The queen fought hard, a treaty was made, and they went back. It seemed to be over.',
 'But they kept coming back. Every time, with a bigger army.',
 'One day, the army of commander Peshoto marched straight into the palace.',
 'But the throne was empty. The queen was already gone.',
 'Legend says she took shelter in a mosque. And that same night, she gathered two hundred soldiers.',
 'Then, in the dark, the queen attacked.',
 'Commander Peshoto was killed. And with him, seventy Portuguese soldiers.',
 'The rest of the army ran back to their ships.',
 'Legend says the queen used fire arrows. Burning arrows that turned ships to ash.',
 'Her army had people of every religion. All of them fought together.',
 'When strength could not win, the Portuguese chose betrayal.',
 "The queen's own husband joined the enemy.",
 'Legend says the queen was captured. But even in prison, she kept fighting. Till her last breath.',
 'Today, a ship of the Indian Coast Guard carries her name, and guards the sea.',
 'Had you heard the name Rani Abbakka before? Tell us in the comments.',
]
CUT = {2: None, 4: 5}   # 25 Dec setup cut: Hindi line dropped -> kept Hindi line that takes its pictures (None = drop them)
_L = [list(h) for h in _HI]
for _i, _j in CUT.items():
    if _j is not None: _L[_j][1] = _L[_j][1] + _L[_i][1] if _j < _i else _L[_i][1] + _L[_j][1]
_HI = [tuple(h) for _i, h in enumerate(_L) if _i not in CUT]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('If she fell, her people and their port would fall with her. So how could so few beat an empire?', [(LINES[9][1][0][0], ''), (LINES[11][1][0][0], '')], 'tense', True))
