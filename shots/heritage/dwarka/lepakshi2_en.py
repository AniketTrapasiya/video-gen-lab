"""English version of lepakshi2.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the builder's sight against a king's gold (line 1, legend); question = whose eyes, and is it true (0, 1); head fake = no inscription mentions a punishment (19, real); re-hooks = lines 1, 7, 15, 22."""
import os, runpy
_HI = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'old-scripts', 'lepakshi2-before-loop.py'))['LINES']   # 30 Dec: the Hindi story gained a line; the English text matches the line list before it
LANG, PICS = 'en', 'lepakshi2'
EP, TITLE, NEXT = 'Story 2', 'Secrets of Lepakshi', 'Next story: The Adalaj Stepwell'
HOOK = 'Whose eyes are\\Non this wall?'
CTA = 'Follow for the next story'
ASK = 'Were those really his eyes?|Tell us in the comments'
CARDS = {}
KEYS = {'stones', 'punishment', 'tale', 'roof', 'blind', 'treasury', 'crying', 'eyes', 'Virupanna'}
TITLES = [('empty', 'The treasury was empty', 'punch'), ('stones', 'What the stones say', 'slide'), ('history', 'Made up?', 'punch')]
TARGET = 105
TEXT = [
 "This wall has two red marks. It is said they are someone's eyes. Whose?",
 "This is the Lepakshi temple in Andhra Pradesh, in south India. The one with the hanging pillar.",
 "Its builder, Virupanna, was an officer of King Achyuta Deva Raya of Vijayanagara.",
 "A Shiva temple already stood on the hill. In the fifteen thirties, Virupanna turned it into a giant temple.",
 "Folklore says the king was away in his capital, and Virupanna spent the royal treasury on the temple.",
 "It is said that when the king returned, the treasury was empty. And the wedding hall was still being built.",
 "In the story, the king's order came. Take out his eyes.",
 "It is said Virupanna himself threw his own eyes against the wall.",
 "Near the wedding hall, two red stains are still shown today. As close together as two eyes.",
 "In the rains, water seeps through here. People say, Virupanna is crying.",
 "It is said the blind Virupanna wandered through the unfinished temple.",
 "The wedding hall has about forty giant pillars, standing under the open sky. No roof.",
 "Vishnu, Brahma and Indra are carved life size on the pillars. Guests at the wedding of Shiva and Parvati.",
 "People believe the wedding happened here. The story says work stopped after Virupanna.",
 "But the stones tell something else. About twenty inscriptions are carved on the walls.",
 "In fifteen thirty one, at Virupanna's request, the king gave a village, Chelvindla, to the temple.",
 "In fifteen thirty eight, Virupanna bought half a village for one hundred and eight gold coins, and gave it to God.",
 "In fifteen forty one too, at his request, the king gave a village for the chariot festival.",
 "That was about a year before the king died. No inscription mentions any punishment.",
 "This story appears in a government book from nineteen oh five. About three hundred and sixty years later.",
 "Two scholars who studied it do not accept it as history. One called it made up.",
 "So why no roof? Nobody knows. One scholar says the work was left unfinished. Another, that the hall fell later.",
 "Some link the name Lepakshi to these eyes. But the name was already written in fifteen thirty one.",
 "On the inner ceiling is a painting of Veerabhadra, about twenty four feet long. At his feet, the family who paid for it.",
 "The vine patterns on the pillars of the temple still appear on sarees today.",
 "Those marks are still there. What do you think, truth or tale? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ("The story says the man who built this temple lost them over a king's gold. But is it even true?", [(LINES[6][1][0][0], ''), (LINES[4][1][0][0], '')], 'tense', True))
