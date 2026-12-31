"""English version of adalaj.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the queen's life once the well is finished (line 1, legend); question = who built it, and why would she do that (0, 1); head fake = the inscription names the queen and has no battle, proposal or death (16, 18, real); re-hooks = lines 1, 8, 11, 18."""
import os, runpy
_HI = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'old-scripts', 'adalaj-before-loop.py'))['LINES']   # 30 Dec: the Hindi story gained a line; the English text matches the line list before it
LANG, PICS = 'en', 'adalaj'
EP, TITLE, NEXT = 'Full Story', 'Adalaj Stepwell', 'Next story: The Curse of Dwarka'
HOOK = 'Five floors\\NUnder the ground'
CTA = 'Follow for the next story'
ASK = 'Do you trust the folk tale?|Tell us in the comments'
CARDS = {}
KEYS = {'inscription', 'stone', 'queen', 'unfinished', 'answer', 'Legend', 'Sultan', 'killed', 'condition'}
TITLES = [('killed', 'Left unfinished', 'punch'), ('condition', "The queen's condition", 'slide'), ('answer', 'The answer is on the wall', 'slide'), ('built', 'Built by the queen', 'punch')]
TARGET = 105
TEXT = [
 'This five storey building was built under the ground. Who built it, a sultan, or a queen?',
 'This is the Adalaj stepwell in Gujarat, about eighteen kilometres north of Ahmedabad.',
 'A stepwell is a well you walk down into, step by step. In dry Gujarat, it gave people drinking water, and travellers shade.',
 'The year was fourteen ninety nine. Sultan Mahmud Begada ruled Gujarat. A local chief, Veer Singh Vaghela, ruled Dandahi, with his queen, Rudabai.',
 'According to folk tales, Veer Singh started this stepwell for his thirsty people.',
 "Legend says the work was unfinished when Veer Singh was killed fighting the Sultan's army.",
 'Legend says the Sultan then asked the queen to marry him.',
 "The queen set a condition. First, finish my husband's stepwell.",
 'Legend says the stepwell was finished, and the queen gave her life in its waters.',
 "It is also said that six graves nearby belong to the stepwell's builders.",
 'But did this really happen? The answer is on the wall of this very stepwell.',
 'In a niche of the upper gallery, a Sanskrit inscription is carved in marble.',
 'It begins with a prayer to Lord Ganesha. Then the date, in the old Hindu calendar, Samvat fifteen fifty five.',
 'That is Wednesday, the sixteenth of January, fourteen ninety nine. The same lunar date is now the spring festival, Vasant Panchami.',
 'The inscription says this stepwell was built by Queen Rudabai, the wife of Veer Singh.',
 'The cost, five hundred thousand one hundred and eleven tanka coins, from the royal treasury. In the victorious reign of King Mahmud.',
 'The inscription has no battle, no marriage, no condition, and no death of the queen.',
 'The stepwell is about seventy five metres long, made of sandstone, resting only on pillars and beams.',
 'Steps from three sides meet on one platform. Above, between eight pillars, is the open sky.',
 'At the end is an eight sided well, about sixteen metres deep to the bottom.',
 'The walls have rows of tiny elephants, the nine planets, and hanging lamps like those in mosques.',
 'Today it is a protected monument. Around November, evenings of music and lights have been held here.',
 'In twenty twenty three, the Cricket World Cup trophy was photographed here too.',
 "The inscription's last prayer. May this stepwell stand as long as the sun and the moon.",
 'What do you think, is the folk tale true, or the words written in stone? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('Legend says that on the day it was finished, a queen gave her life. Why would she do that?', [(LINES[7][1][0][0], ''), (LINES[8][1][0][0], '')], 'tense', True))
