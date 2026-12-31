"""English version of d6.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the gopis may never see Krishna again (line 1); question = will he come, and did they turn to clay (0, 1); head fake = it is not Krishna in the chariot (6), and the scripture says they went home (20); re-hooks = lines 1, 6, 11, 17."""
from d6 import LINES as _HI
LANG, PICS = 'en', 'd6'
EP, TITLE, NEXT = 'Story 6', 'Secrets of Dwarka', 'Next story: Tirot Singh'
HOOK = 'Gopis turned\\Ninto yellow clay?'
CTA = 'Follow for the next story'
ASK = 'Which version do you believe?|Tell us in the comments'
CARDS = {}
KEYS = {'gopis', 'love', 'clay', 'waiting', 'lake', 'Radha', 'tilak', 'Krishna', 'Uddhava'}
TITLES = [('dressed', 'Not Krishna!', 'punch'), ('Sarovar', 'Gopi Sarovar', 'slide'), ('sank', 'They became clay', 'punch'), ('goodbye', 'The scripture disagrees', 'slide')]
TARGET = 105
TEXT = [
 "Legend says the gopis turned into clay right here. But why? And do the old scriptures agree?",
 "This is Gopi Talav, a lake in Gujarat near Dwarka. Its yellow clay is called gopi chandan, and devotees put it on their foreheads.",
 "In the Bhagavata Purana, the gopis, the cowherd women of Krishna's village, drop everything and run when they hear his flute.",
 "Then Krishna left for Mathura, and ended the cruel king Kansa. But he never came back. The gopis just kept waiting.",
 "A story in the Skanda Purana says Krishna sent his friend Uddhava to their village.",
 "The gopis saw the chariot and ran. Krishna is back! But inside was Uddhava, dressed like Krishna.",
 "Their hearts broke. The story says they fainted with grief.",
 "Radha, Lalita, Vishakha, all asked the same thing. How could Krishna be so hard hearted?",
 "Seeing their tears, Uddhava led them towards Krishna's city, Dwarka.",
 "All the way, they sang songs of Krishna's childhood.",
 "Near Dwarka was a lake, built by the demon architect Maya. Uddhava said, wait here.",
 "And then Krishna came. But not as a cowherd now. He came as the royal king of Dwarka.",
 "The gopis asked, did you forget our childhood together? Why did you leave us?",
 "Krishna said, I live inside everyone. So how can I ever be far from you?",
 "Their pain eased. Then they asked for a lake that would carry their name.",
 "Nearby, Krishna made a new lake, full of lotuses and swans. It was named Gopi Sarovar.",
 "So where does the clay story come from? It is a local folk belief.",
 "It is said that on an autumn full moon night, the gopis danced their last dance with Krishna here.",
 "They never wanted to be apart again. So they sank into this earth and became yellow clay.",
 "But in this chapter of the Skanda Purana, the gopis do not become clay. They say goodbye to Krishna and go home.",
 "And the Garga Samhita says gopi chandan came from the paste on the gopis' bodies.",
 "The stories differ, but all three share one thing. The love of the gopis.",
 "Even today, many Krishna devotees mix it with water and draw a tall tilak, a holy mark, on the forehead.",
 "The Garga Samhita says this tilak brings as much blessing as a bath in the Ganga.",
 "Have you ever worn a gopi chandan tilak? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('Krishna had left them behind. Would they ever see him again? And what happened to them here?', [(LINES[3][1][0][0], ''), (LINES[7][1][0][0], '')], 'tense', True))
