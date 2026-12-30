"""English version of lachit.py: same pictures, English narration (Katha verse 06)."""
from lachit import LINES as _HI
LANG, PICS = 'en', 'lachit'
EP, TITLE, NEXT = 'Full Story', 'Lachit Borphukan', "Next story: Rukmini's Curse"
HOOK = 'A fevered general\\NAnd seven boats'
CTA = 'Follow for the next story'
ASK = 'Would you fight with a fever?|Tell us in the comments'
CARDS = {}
TARGET = 105
TEXT = [
 'The general had a fever, and his boats were fleeing. Then, with just seven boats, what did he do?',
 'This is the story of Lachit Borphukan, general of the Ahom kingdom of Assam, in northeast India.',
 'In sixteen sixty two, the Mughal empire captured the Ahom capital, Garhgaon. In the treaty that followed, the Ahoms had to give up Guwahati.',
 'The new king, Chakradhwaj Singha, chose Lachit as his general. In sixteen sixty seven, the army set out by boat towards Guwahati.',
 'One night in November, soldiers climbed ladders up the Itakhuli fort, and won Guwahati back.',
 'The old chronicles say spies had filled the Mughal cannons with water.',
 'After losing Guwahati, the emperor Aurangzeb sent Raja Ram Singh of Amber.',
 'Mughal records say about thirty thousand foot soldiers, eighteen thousand horsemen, and forty war boats.',
 'Lachit pulled back, and let that army come to Guwahati. There were hills there, not open plains.',
 'Mud walls rose on both banks of the river. Lachit in the south, Atan Burhagohain in the north.',
 'In sixteen sixty nine, on the plain of Alaboi, the chronicles say ten thousand Ahom soldiers died.',
 'The Ahoms had almost no horsemen. So it was decided. The fight would be on the water.',
 'Legend says one wall was left unfinished, and Lachit punished his own uncle. He said, my uncle is not greater than my country.',
 'March, sixteen seventy one. Mughal boats with cannons moved in, and the Ahom boats began to flee.',
 'And Lachit lay in the Itakhuli fort, with a high fever.',
 'He sent the order to attack. Then, leaning on his men, he came down, and went out on the river with seven boats.',
 'Legend says he spoke. The king trusted me with his people. Shall I leave the fight and go home?',
 'Seeing their general on the river, the fleeing boats turned back. From both banks, boats charged in.',
 'So many boats joined, they made a bridge across the river. The Mughal fleet was trapped, front and back.',
 'A senior officer of the Mughal fleet was killed. Many boats sank. The rest turned back.',
 'In April, Ram Singh retreated. Lachit ordered that no one would loot the army going home.',
 'About a year later, in April sixteen seventy two, Lachit died. His burial mound stands near Jorhat.',
 'There today stands his statue, one hundred and twenty five feet tall. On November twenty fourth, Assam celebrates Lachit Day.',
 'Since nineteen ninety nine, the National Defence Academy gives a gold medal in his name every year.',
 'Had you heard the name Lachit Borphukan before? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
