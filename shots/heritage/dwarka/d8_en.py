"""English version of d8.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = Krishna's last day (line 1); question = accident or curse, and what is the arrow's secret (0, 1); head fake = it was no deer (14), and the hunter is forgiven (17); re-hooks = lines 1, 5, 14, 18."""
from d8 import LINES as _HI
LANG, PICS = 'en', 'd8'
EP, TITLE, NEXT = 'Story 8', 'Secrets of Dwarka', 'Next story: New stories'
HOOK = "Krishna's\\Nlast day"
CTA = 'Follow for the next story'
ASK = 'Could you forgive like that?|Tell us in the comments'
CARDS = {}
KEYS = {'iron', 'secret', 'Jara', 'curse', 'Krishna', 'fish', 'heaven', 'God', 'deer', 'afraid', 'arrow', 'club'}
TITLES = [('left', 'One piece was left', 'slide'), ('God', 'It was no deer', 'punch'), ('swallowed', 'The secret of the arrow', 'punch')]
TARGET = 105
TEXT = [
 "How was Lord Krishna hit by a hunter's arrow? And what secret did that arrow hold?",
 "This is the legend of Krishna's last day, thirty six years after the great Mahabharata war. The place was Prabhas, near today's Somnath.",
 "That day, by the sea, Krishna's own clan, the Yadavas, fought each other and were almost wiped out.",
 "Two curses caused this. One from Queen Gandhari, who lost a hundred sons in the war. And one from sages, an iron club will destroy this clan.",
 "The club was ground to dust and thrown into the sea. But one piece was left. Remember this.",
 "After the fight, Krishna's elder brother Balarama sat down in meditation.",
 "The Mahabharata says a huge white serpent came out of him, and went into the sea. Balarama was gone.",
 None,     # cut 25 Dec: setup line, viewers left here
 "Krishna understood. Now it was his time to go as well.",
 "The Bhagavata Purana says he quietly sat down under a peepal tree.",
 "He rested one foot on his other thigh. His sole was red, like a lotus.",
 "In that same forest, a hunter was looking for deer. His name was Jara.",
 "Through the leaves, he saw something red. He thought it was a deer.",
 "He pulled his bow. The arrow flew, and struck Krishna's foot.",
 "Jara came closer, and began to shake. It was no deer. It was God himself.",
 "He fell at Krishna's feet. He said, I have sinned without knowing.",
 "But Krishna said, do not be afraid. What happened was my own wish.",
 "And he sent the very hunter who shot him to heaven.",
 "Now, the secret of the arrow. That last piece of iron had been swallowed by a fish.",
 "The fish was caught in a net, and Jara got the iron from its belly. From it, he made this arrow's tip.",
 "So the last piece of the sages' curse ended up right here.",
 "The Mahabharata says Krishna rose up, and the whole sky filled with light.",
 "People believe that with this, the age of Krishna ended, and the dark age of Kali began. Dwarka too sank into the sea.",
 "Today, in Veraval near Somnath, stands Bhalka Tirth. It is believed the arrow struck here.",
 "In the temple, Krishna lies resting, and beside him, Jara asks for forgiveness.",
 "A little away, by the river, is Dehotsarg Tirth. People believe he left for his heavenly home from here.",
 "Krishna forgave even the man who shot him. Could you? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ("It ended Krishna's time on earth. So was it an accident, or an old curse coming true?", [(LINES[12][1][0][0], ''), (LINES[3][1][0][0], '')], 'tense', True))
