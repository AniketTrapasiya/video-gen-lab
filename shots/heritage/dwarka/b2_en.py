"""English version of bhangarh/b2.py: same pictures, English narration (Katha verse 06)."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'bhangarh'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_b2', _d / 'b2.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'b2'
EP, TITLE, NEXT = 'Part 2', 'The Curse of Bhangarh', 'Comment: Yes or No'
HOOK = 'One perfume\\NOne curse'
CTA = 'Please share this story'
ASK = 'Would you go there at night?|Tell us in the comments'
CARDS = {}
TARGET = 90
TEXT = [
 "One bottle of perfume. One sorcerer's black magic. And a whole town... left empty forever.",
 'It is said Princess Ratnavati knew magic herself. She saw the spell in the bottle... and poured the perfume onto a big rock.',
 'And then... the rock began to move.',
 'Now the spell was on the rock. It rolled, straight toward Singhia. There was no way to escape.',
 'The rock crushed the sorcerer.',
 'But as he died, Singhia cursed them all...',
 'Bhangarh will be ruined. No one here will survive. And no one will ever live here again.',
 'It is said that soon after, there was a war with Ajabgarh. Bhangarh was destroyed. And Princess Ratnavati did not survive either.',
 "There is another story too. Remember the holy man, Baba Balu Nath, and his condition?",
 "Years later, a king made the palace even taller. And the palace's shadow... fell on the holy man's hut.",
 "From that day, Bhangarh began to empty. Balu Nath's tomb is still there today.",
 'History says that in the terrible famine of seventeen eighty three, the last people also left Bhangarh.',
 'Today the houses here have no roofs. People say any roof that is built never stays.',
 'But the temples still stand. Gopinath, Someshwar, Keshav Rai... as if the curse never touched them.',
 "The Archaeological Survey of India's board still stands here. Before sunrise and after sunset, no one may stay.",
 'Was the curse real, or just a story? No one knows to this day.',
 'Would you go to Bhangarh at night? Write in the comments... yes or no.',
]
CUT = {2: 1, 5: 4}   # 25 Dec setup cut: Hindi line dropped -> kept Hindi line that takes its pictures (None = drop them)
_L = [list(h) for h in _HI]
for _i, _j in CUT.items():
    if _j is not None: _L[_j][1] = _L[_j][1] + _L[_i][1] if _j < _i else _L[_i][1] + _L[_j][1]
_HI = [tuple(h) for _i, h in enumerate(_L) if _i not in CUT]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
