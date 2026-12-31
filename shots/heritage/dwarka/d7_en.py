"""English version of d7.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the climbers' lives (line 1); question = who climbs, and why so often (0, 1); head fake = the storm comes and, for once, no flag goes up (23); re-hooks = lines 1, 8, 16, 23."""
import os, runpy
_HI = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'old-scripts', 'd7-before-loop.py'))['LINES']   # 30 Dec: the Hindi story gained a line; the English text matches the line list before it
LANG, PICS = 'en', 'd7'
EP, TITLE, NEXT = 'Story 7', 'Secrets of Dwarka', 'Next story: Rani Gaidinliu'
HOOK = 'A giant flag\\Nchanged daily?'
CTA = 'Follow for the next story'
ASK = 'Would you climb that spire?|Tell us in the comments'
CARDS = {}
KEYS = {'machine', 'torn', 'ladder', 'storm', 'sky', 'faith', 'climb', 'courage', 'flag', 'danger', 'lightning'}
TITLES = [('Twenty', 'It counts the sky', 'slide'), ('ladder', 'No ladder', 'punch'), ('lightning', 'Lightning struck', 'punch'), ('danger', '3 days, no flag', 'slide')]
TARGET = 105
TEXT = [
 "Why is this flag changed many times a day? And who climbs up this high?",
 "This is the Dwarkadhish temple of Krishna, in Dwarka, Gujarat. Five storeys tall, on seventy two pillars.",
 "On its top flies a flag fifty two yards long. That is about one hundred fifty feet of cloth.",
 "But why fifty two? People believe it counts the whole sky.",
 "Twenty seven stars, twelve zodiac signs, ten directions, the sun, the moon, and Dwarkadhish himself. Exactly fifty two.",
 "The flag carries a sun and a moon. People believe, as long as they fly, Krishna stays here.",
 "The colours change too. Red, yellow, green, blue, saffron, white and pink.",
 "Now the big question. Who puts it up? This duty belongs to the Aboti Brahmin families of Dwarka.",
 "News reports say there are five or six such families, and they take turns.",
 "A spire about one hundred fifty feet high, and they climb it with no ladder and no machine.",
 "Strong sea wind, a new flag on the back, and only carved stone to hold on to.",
 "The old flag comes down, the new one goes up. And below, the crowd roars, Jai Dwarkadhish!",
 "The old tradition is five times a day. Three times in the morning, and twice in the evening.",
 "In July twenty twenty three, the temple committee decided to make it six times.",
 "A news report from twenty twenty five also says six. But many people still count five.",
 "But why so many times? Because every flag is a gift from a devoted family.",
 "The family carries the flag on their heads to the temple, singing and drumming. It is offered to God first, then raised to the top.",
 "So many families want to offer one that bookings fill up months in advance.",
 "But storms hit this coast too. In July twenty twenty one, lightning struck the flag.",
 "The flag was torn, but no one was hurt.",
 "In June twenty twenty three, Cyclone Biparjoy was coming. Two flags were raised on the spire together.",
 "People believe this keeps disaster away.",
 "Then the danger grew so much that for three days, no flag went up. The climbers' lives came first.",
 "The storm passed, and the flag flew again.",
 "So behind this flag is one family's faith, and one man's courage.",
 "If you got the chance, what colour flag would you offer? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('One slip from up there could cost a life. So who are they, and why take that risk every single day?', [(LINES[9][1][0][0], ''), (LINES[10][1][0][0], '')], 'tense', True))
