"""English version of matangini.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = her life against the guns (lines 0, 1); question = what made her keep walking (0, 1, 24); head fake = both hands are hit and the flag still does not fall (17); re-hooks = lines 1, 15, 19."""
from matangini import LINES as _HI
LANG, PICS = 'en', 'matangini'
EP, TITLE, NEXT = 'Full Story', 'Matangini Hazra', 'Next story: Hampi'
HOOK = 'Guns ahead\\NFlag in hand'
CTA = 'Follow for the next story'
ASK = 'What gave her that courage?|Tell us in the comments'
CARDS = {}
KEYS = {'Matangini', 'forward', 'salt', 'Guns', 'tricolour', 'weapons', 'bullet', 'fall', 'flag', 'guns', 'jail'}
TITLES = [('salt', 'Salt was a crime', 'slide'), ('weapons', 'No weapons', 'slide'), ('Shots', 'Both hands hit', 'punch'), ('formed', 'Their own government', 'slide')]
TARGET = 105
TEXT = [
 "Guns were pointed at her. So why did this old grandmother not let go of the flag?",
 "This is Matangini Hazra. A widow over seventy, from Medinipur district in Bengal.",
 "She was born in Hogla village, near Tamluk, to a poor farming family. She never went to school.",
 "She was widowed at eighteen. Years later, at around sixty, she joined Gandhi's freedom movement.",
 "Back then, even making your own salt was a crime. Matangini made salt in Alinan village.",
 None,     # cut 25 Dec: setup line, viewers left here
 "She was arrested, and let go. Then she shouted at the Governor, go back! This time, six months in jail.",
 "Back home, she spun cotton on a wheel, and cared for smallpox patients. People called her Gandhi Buri, the old lady Gandhi.",
 "August, nineteen forty two. The Quit India movement began, and the big leaders were sent to jail.",
 "The people of Tamluk decided that on September twenty ninth, they would raise India's flag, the tricolour, over the police station and offices.",
 "The night before, trees were felled across the roads and wires were cut, so the army could not get there.",
 "At three in the afternoon, five marches set out from five directions. Hindus, Muslims, and many women.",
 "Ahead stood the soldiers, with sticks and guns. The marchers had no weapons.",
 "At the front of the northern march was Matangini. The tricolour in her hand.",
 "Near a pond called Ban Pukur, the road was narrow. There, the soldiers pushed everyone back.",
 "The people stopped. Now who would go forward?",
 "Matangini stepped forward again. A book by her comrades says she asked the soldiers to stop firing and join them.",
 "Shots were fired. They hit both her hands. But the flag did not fall.",
 "She kept walking. Then one bullet took her life. The tricolour was still in her hand.",
 "That day in Tamluk, others were martyred too. But the story did not end there.",
 "On December seventeenth, the people formed their own government. Its name was Tamralipta Jatiya Sarkar.",
 "It had its own courts, its own police stations, and help for the poor.",
 "It lasted about two years, and was closed in nineteen forty four, at Gandhi's request.",
 "In nineteen seventy seven, her statue was put up in Kolkata. It is said to be the first statue of a woman there after independence.",
 "Why did she not let go of the flag? Maybe because it was not hers alone. It belonged to everyone.",
 "She was over seventy, and she kept walking. Would you have? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('Every step forward could be her last. So what made her keep walking?', [(LINES[13][1][0][0], ''), (LINES[11][1][0][0], '')], 'tense', True))
