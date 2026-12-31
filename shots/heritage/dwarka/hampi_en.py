"""English version of hampi.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = one of the richest cities of its time (lines 1, 3); question = why did it empty and never rise again (0, 1); head fake = old books say all was destroyed, new research says otherwise (19, 20, real); re-hooks = lines 1, 12, 15, 19."""
from hampi import LINES as _HI
LANG, PICS = 'en', 'hampi'
EP, TITLE, NEXT = 'Full Story', 'Hampi', 'Next story: Gopi Lake'
HOOK = 'A city like Rome\\NWhy did it empty?'
CTA = 'Follow for the next story'
ASK = 'Why do you think it emptied?|Tell us in the comments'
CARDS = {}
KEYS = {'sultans', 'diamonds', 'killed', 'empty', 'cannons', 'captured', 'city', 'Rome', 'power', 'treasure', 'capital', 'fire'}
TITLES = [('Rome', 'As big as Rome', 'slide'), ('joined', 'Four against one', 'punch'), ('captured', 'The king is killed', 'punch'), ('houses', 'Empty houses', 'slide')]
TARGET = 105
TEXT = [
 "Why did a city as big as Rome suddenly go empty? The answer is not so simple.",
 "This is Hampi. In Karnataka, on the banks of the Tungabhadra river.",
 "Five hundred years ago, this was Vijayanagara, capital of a mighty empire. It is believed to be one of the richest cities of its time.",
 "In fourteen forty three, a Persian envoy wrote, no eye has seen, no ear has heard of a city like this.",
 "Then a Portuguese traveller, Paes, looked from a hill and wrote, it seemed as big as Rome.",
 "Its markets sold diamonds, rubies and pearls. And Hindus, Jains and Muslims all lived here.",
 "In the middle of the sixteenth century, the king was Sadashiva. But the real power was with Rama Raya.",
 "To the north were the Deccan Sultanates, four Muslim kingdoms. Bijapur, Ahmadnagar, Golconda and Bidar.",
 "These sultans fought each other. Rama Raya sided with one, then with another.",
 "The historian Firishta writes that Rama Raya's wife had adopted the Sultan of Bijapur as her son.",
 "Many historians today say the fight was not about religion, but about power.",
 "Rama Raya grew stronger and stronger. At last, four sultans joined hands.",
 "January twenty three, fifteen sixty five. Near the Krishna river, the Battle of Talikota was fought.",
 "Rama Raya was very old, yet he rode into battle himself.",
 "But the sultans' cannons were too strong. Rama Raya was captured, and killed.",
 "The royal family fled with the treasure. It is said, on five hundred and fifty elephants.",
 "The city was left behind. A Portuguese writer says local robbers came first.",
 "Then the sultans' armies arrived. Looting and fire went on for months.",
 "So was the whole city wiped out? Old books say yes.",
 "But new research says the damage was not the same everywhere. Royal buildings were the main target.",
 "Two years later, an Italian traveller wrote, the houses stand, but they are empty.",
 "The new ruler tried to bring the city back, but failed. The court moved south, to Penukonda.",
 "So it was not just the fire. The capital left too, and the glory never came back.",
 "Still, Hampi lives on. Prayers are still offered at the Virupaksha temple.",
 "And at the Vitthala temple, the stone chariot still stands.",
 "In nineteen eighty six, UNESCO named Hampi a World Heritage Site.",
 "What would you see first in Hampi, the stone chariot, or the Virupaksha temple? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('It had diamonds in its markets. Then came months of fire. Why did it never rise again?', [(LINES[5][1][0][0], ''), (LINES[17][1][0][0], '')], 'tense', True))
