"""English version of konark/k2.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = everyone dies at sunrise (line 1); question = what did he see that 1200 masters missed (1); head fake = they were saved (5); re-hooks = lines 6, 9, 13. Told as a legend."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'konark'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_k2', _d / 'k2.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'k2'
EP, TITLE, NEXT = 'Part 2', 'The Secret of Konark', 'Remember the name: Dharmapada'
HOOK = 'Midnight\\NThe last stone'
CTA = 'Please share this story'
ASK = 'Would you have told the king the truth?|Tell us in the comments'
CARDS = {}
KEYS = {'sunrise', 'joint', 'saved', 'whispers', 'punished', 'legend', 'magnet', 'Dharmapada', 'locked'}
TITLES = [('locked', 'It fits!', 'punch'), ('whispers', 'Then, whispers', 'slide'), ('Pagoda', 'The Black Pagoda', 'slide'), ('sand', 'Filled with sand', 'slide')]
TARGET = 90
TEXT = [
 'Twelve hundred masters had failed. Then, at midnight... a child climbed to the top of the temple.',
 "Dharmapada had grown up with his father's old tools. At the top, he saw the fault. Not in the stone, but in the joint below it.",
 'Iron clamps. In the right place. And all his strength...',
 'The crown stone locked into place!',
 'Before dawn, the Sun Temple was complete. The craftsmen danced with joy. They were saved.',
 'But then, the whispers began.',
 'If the king finds out a child did the work of twelve hundred masters... we lose our honour, and we will be punished anyway.',
 "Dharmapada heard it all. He looked at his father's face... the face he had seen for the first time only yesterday.",
 'The sun was about to rise. Dharmapada stood on the top of the temple...',
 'And the legend says... he jumped into the sea.',
 'So that no one would ever know. So that twelve hundred fathers could go home to their children.',
 'It is said that after this sorrow, no worship was ever held in this temple.',
 'Another legend says there was a giant magnet on top. So strong that the compasses of passing ships would spin.',
 'Sailors began calling it the Black Pagoda. And it is said that when the magnet was taken out... the tower fell.',
 'In nineteen oh three, the British filled the remaining hall with sand to stop it from falling. That sand stayed inside for more than a hundred years.',
 'Today it is a UNESCO World Heritage Site. Its wheel is printed on the ten rupee note. And even today, these wheels tell the right time with sunlight.',
 'But the name of that boy... very few people know. Dharmapada.',
 'Remember his name... so this story never dies.',
]
CUT = {1: 2}   # 25 Dec setup cut: Hindi line dropped -> kept Hindi line that takes its pictures (None = drop them)
_L = [list(h) for h in _HI]
for _i, _j in CUT.items():
    if _j is not None: _L[_j][1] = _L[_j][1] + _L[_i][1] if _j < _i else _L[_i][1] + _L[_j][1]
_HI = [tuple(h) for _i, h in enumerate(_L) if _i not in CUT]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('If he failed too, they would all die at sunrise. But what did he see up there, that every master had missed?', [('study', ''), ('top', '')], 'tense', True))
