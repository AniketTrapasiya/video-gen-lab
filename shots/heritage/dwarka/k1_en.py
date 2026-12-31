"""English version of konark/k1.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = 1200 lives (line 0); question = can a boy do what 1200 masters could not (1); head fake = the temple is almost done, Bishu can almost go home (8); re-hooks = lines 7, 9, 17. Told as a legend."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'konark'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_k1', _d / 'k1.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'k1'
EP, TITLE, NEXT = 'Part 1', 'The Secret of Konark', 'Part 2: The Last Stone'
HOOK = 'One boy\\N1200 lives'
CTA = 'What happened next? Follow'
ASK = 'Could one boy save them all?|Tell us in the comments'
CARDS = {}
KEYS = {'legend', 'sunrise', 'slipped', 'heads', 'fear', 'Dharmapada', 'crown', 'lives'}
TITLES = [('slipped', 'It slipped!', 'punch'), ('lose', '1200 heads', 'punch'), ('Father', 'Just one night', 'slide')]
TARGET = 95
TEXT = [
 'A twelve year old boy. One night. And twelve hundred lives in his hands.',
 'This is the Konark Sun Temple in Odisha, India. Seven hundred years old. The Puranas say the Sun God once healed Krishna\'s son, Samba.',
 'In twelve fifty, King Narasimha Deva dreamed of a temple for the Sun God. A giant stone chariot. Twenty four wheels, and seven horses.',
 'Twelve hundred craftsmen were called. And their leader was the great sculptor, Bishu Maharana.',
 'The morning Bishu left home, his wife was expecting a baby. Bishu promised... I will come back the day the temple is done.',
 'But stone rose upon stone, and the years went by. One... five... ten... twelve years.',
 "Bishu never once saw his son's face. But one day, that son would come looking for him.",
 'At last the temple was almost finished. After twelve years, Bishu could almost go home. Just one job was left. The final stone on top... the crown stone.',
 'But that heavy stone would not stay. Every time, it slipped.',
 'The king lost his patience. He gave an order...',
 'If the crown stone is not in place by sunrise, all twelve hundred craftsmen will lose their heads.',
 'That same evening, a boy was walking from the seashore toward the temple. Twelve years old. His name... Dharmapada.',
 'His mother had said just one thing... go, my son, find your father.',
 'Bishu saw his son for the very first time. He hugged him... but in his eyes there was no joy. Only fear.',
 'My son, by tomorrow morning... your father may not be alive.',
 'Dharmapada looked up at the top of the tower. And he said...',
 'Father, just give me one night.',
]
CUT = {2: 1, 4: 3}   # 25 Dec setup cut: Hindi line dropped -> kept Hindi line that takes its pictures (None = drop them)
_L = [list(h) for h in _HI]
for _i, _j in CUT.items():
    if _j is not None: _L[_j][1] = _L[_j][1] + _L[_i][1] if _j < _i else _L[_i][1] + _L[_j][1]
_HI = [tuple(h) for _i, h in enumerate(_L) if _i not in CUT]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('By sunrise, he must do what twelve hundred masters could not. Can he? This is the legend of Konark.', [('swords', ''), ('lookup', '')], 'mystery', True))
