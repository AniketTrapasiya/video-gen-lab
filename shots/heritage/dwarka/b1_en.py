"""English version of bhangarh/b1.py: same pictures, English narration (Katha verse 06)."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'bhangarh'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_b1', _d / 'b1.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'b1'
EP, TITLE, NEXT = 'Part 1', 'The Curse of Bhangarh', "Part 2: The Sorcerer's Curse"
HOOK = 'After sunset\\NNo one may stay'
CTA = 'What happened next? Follow'
ASK = 'What did the princess see?|Tell us in the comments'
CARDS = {}
TARGET = 95
TEXT = [
 'There is a fort in Rajasthan, India... where no one is allowed to stay after sunset.',
 'This is Bhangarh, in the Aravalli hills. A ghost town today. But once, it was full of markets, mansions and temples, glowing with oil lamps.',
 "Raja Bhagwant Das of Amer founded it in fifteen seventy three. Later his son, Madho Singh, a general of the Mughal emperor Akbar, ruled here.",
 'But before this town was built, a condition was set. On the hill lived a holy man, Baba Balu Nath.',
 'He said, build your town... but the shadow of your palace must never fall on my hut.',
 'Remember this condition.',
 'Years later, a princess was born in this royal family. Ratnavati.',
 'It is said her beauty was famous in kingdoms far and wide. Proposals came from great royal families.',
 'But in the same town lived a sorcerer. His name was Singhia. A master of black magic.',
 'One day in the market, Singhia saw the princess... and decided, she will be mine.',
 'He knew a sorcerer could never marry a princess. So he chose black magic.',
 "One day, the princess's maid came to the market to buy perfume.",
 'Singhia secretly cast a spell on that bottle of perfume.',
 'Now whoever wore this perfume... would be pulled, straight to the sorcerer.',
 'The maid brought the bottle to the palace. The princess took it in her hand...',
 'And her eyes froze on the bottle. Something was wrong.',
 'What do you think the princess saw in that bottle?',
]
CUT = {3: 2, 4: 1}   # 25 Dec setup cut: Hindi line dropped -> kept Hindi line that takes its pictures (None = drop them)
_L = [list(h) for h in _HI]
for _i, _j in CUT.items():
    if _j is not None: _L[_j][1] = _L[_j][1] + _L[_i][1] if _j < _i else _L[_i][1] + _L[_j][1]
_HI = [tuple(h) for _i, h in enumerate(_L) if _i not in CUT]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
