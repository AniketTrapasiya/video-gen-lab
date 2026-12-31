"""English version of d1.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = all of Krishna's people (line 1); question = why leave, and what happened to the city (0, 1); head fake = the golden city is safe and rich (14); re-hooks = lines 1, 16, 21. Told as a legend."""
from d1 import LINES as _HI
LANG, PICS = 'en', 'd1'
EP, TITLE, NEXT = 'Story 2', 'Secrets of Dwarka', "Next story: Rukmini's Curse"
HOOK = 'Golden city\\Nfrom the sea'
CTA = 'Follow for the next story'
ASK = 'What would you have done?|Tell us in the comments'
CARDS = {}
KEYS = {'gold', 'golden', 'sea', 'seventeen', 'Kalayavana', 'burned', 'ashes', 'end', 'swallowed', 'debated'}
TITLES = [('seventeen', '17 attacks', 'punch'), ('single', 'In one night', 'slide'), ('look', 'Burned to ashes', 'punch'), ('swallowed', 'The sea took it back', 'punch')]
TARGET = 105
TEXT = [
 "The sea pulled back and gave up its land. And on it rose a city of gold. But why?",
 "This is the story of Dwarka. The city of Lord Krishna.",
 "Jarasandha, the king of Magadha, attacked Krishna's city, Mathura, seventeen times.",
 "Then came another enemy, Kalayavana. Thanks to a boon from Shiva, no warrior of Mathura could kill him.",
 "Krishna thought, to save my people, we must leave Mathura.",
 "All the Yadavas, Krishna's people, walked west. All the way to the edge of the sea.",
 "The shore was beautiful. But for so many people, there was far too little land.",
 "It is said Krishna asked the sea god for land. Twelve yojanas of it, a huge stretch.",
 "And the sea really stepped back.",
 "Then came Vishwakarma, the builder of the gods.",
 "It is said that in a single night, a whole city of gold and jewels stood ready.",
 "Tall palaces, wide roads, gardens, ponds, and a sea wall all around.",
 "Golden pots before every house, jewels on the roofs, and green emeralds in the floors.",
 "Krishna said, no one here shall be hungry or poor. And wealth rained on every home.",
 "It was named Dwarka, the city of gates. Devotees also call it the gate to moksha, to freedom.",
 "Then Krishna went back to Mathura. Alone, with no weapon, he stood before Kalayavana.",
 "Kalayavana chased him, but could not catch him. Krishna led him into a mountain cave.",
 "There slept an ancient king, Muchukunda. Kalayavana kicked him, and one look from the king burned him to ashes.",
 "Because he left the battle, people called Krishna Ranchhod, the one who left the war. But he had saved all his people.",
 "Here came Rukmini, his queen. Here came his poor friend Sudama, with a little flattened rice tied in a cloth.",
 "But every golden story has an end.",
 "Thirty six years after the Mahabharata war, Krishna left this world. And the same sea took Dwarka back.",
 "Arjuna led the survivors out. And behind them, the sea swallowed everything.",
 "Even today, old stones lie under the sea near Dwarka. But how old they are is still debated.",
 "If you were Krishna, what would you do? Leave Mathura, or stay and fight?",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('An enemy no warrior could kill was coming for his people. And one day, the sea would want its land back.', [(LINES[3][1][0][0], ''), (LINES[22][1][0][0], '')], 'tense', True))
