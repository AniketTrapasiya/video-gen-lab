"""English version of lepakshi1.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the whole roof could fall (line 1); question = what holds it up (0, 1); head fake = the beams share the weight, solved? (14); re-hooks = lines 1, 15, 22."""
from lepakshi1 import LINES as _HI
LANG, PICS = 'en', 'lepakshi1'
EP, TITLE, NEXT = 'Story 1', 'Secrets of Lepakshi', 'Next story: The Eye Marks on the Wall'
HOOK = 'A stone pillar\\Nhanging in air'
CTA = 'Follow for the next story'
ASK = 'How does this pillar stand?|Tell us in the comments'
CARDS = {}
KEYS = {'hangs', 'air', 'gap', 'secret', 'shake', 'scared', 'purpose', 'eyes', 'Lepakshi', 'roof'}
TITLES = [('shake', 'The pillars shook!', 'punch'), ('purpose', 'On purpose?', 'slide'), ('eyes', "Someone's eyes?", 'punch')]
TARGET = 105
TEXT = [
 "This stone pillar hangs in the air. So how does the roof stay up?",
 "This is the Lepakshi temple in Andhra Pradesh, home of Veerabhadra, a fierce form of Shiva. About five hundred years old, on a hill shaped like a tortoise.",
 "Two brothers built it, Virupanna and Veeranna. Both were high officials of King Achyuta Deva Raya of Vijayanagara.",
 "Its dance hall has about seventy pillars. Each one finely carved.",
 "But one of them is different from all the rest.",
 "Under it, there is a thin empty gap. People pass a cloth right through it.",
 "People even have a name for it. The pillar that stands on air.",
 "It is said that in British times, an engineer came to find its secret.",
 "He put an iron rod against it, and tried to move the pillar.",
 "It is said that right then, the pillars around it began to shake too!",
 "He got scared. He thought the whole roof would fall. And he stopped right there.",
 "Today this pillar sits slightly out of place. One corner touches the ground.",
 "So what is the secret? Above, thick stone beams run from one pillar to the next.",
 "Maybe the weight of the roof is shared by the other pillars. So, mystery solved?",
 "But was it built this way on purpose, or did it happen later? Nobody knows for sure, even today.",
 "On these same pillars, gods play drums and the veena, an Indian string instrument. And the heavenly dancer Rambha dances.",
 "And on the ceiling is a giant painting of Veerabhadra. About twenty four feet long.",
 "People believe that Jatayu, the great bird of the Ramayana, fell right here after fighting Ravana.",
 "Lord Rama told him, Le Pakshi. That means, rise, bird. And that became the name, Lepakshi.",
 "Near the temple, a seven hooded serpent guards a Shiva lingam. All carved from a single rock.",
 "And outside, a giant stone Nandi bull sits, looking towards this very serpent.",
 "But one wall of this temple has red marks. It is said they are someone's eyes.",
 "Whose eyes could they be? What is your guess?",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('It is said an engineer once tried to find out. And what happened next made him stop.', [(LINES[8][1][0][0], ''), (LINES[10][1][0][0], '')], 'tense', True))
