"""English version of noor.py: same pictures, English narration (Katha verse 06)."""
from noor import LINES as _HI
LANG, PICS = 'en', 'noor'
EP, TITLE, NEXT = 'Unsung Warriors', 'Noor Inayat Khan', 'For the next story: Follow'
HOOK = "Tipu's descendant\\NA British spy?"
CTA = 'Follow for the next story'
ASK = 'Was her choice right?|Tell us in the comments'
CARDS = {}
TARGET = 130
TEXT = [
 'Why did a descendant of Tipu Sultan spy for the British? In Nazi occupied Paris?',
 'This is Noor Inayat Khan. Born January first, nineteen fourteen, in Moscow.',
 'Her father, Inayat Khan, was an Indian Sufi musician. Her mother, American.',
 'Through him, Noor descended from Tipu Sultan of Mysore. Her link to India.',
 'They settled near Paris. Music, and a Sufi rule: hate no one, harm no one.',
 'Noor wrote for children. In nineteen thirty nine, her book of Jataka tales came out.',
 'Then in nineteen forty, Germany invaded France.',
 "Noor's family escaped to England.",
 'Raised on non violence, Noor faced a hard choice. Still, she chose to help.',
 "In November nineteen forty, she joined the women's air force and trained on radio.",
 'Her fluent French caught the eye of a secret service sending agents behind enemy lines.',
 'Some instructors doubted her. Could someone so gentle do such dangerous work?',
 'But Noor held on. Her code name: Madeleine.',
 'June sixteenth, nineteen forty three. A small plane landed her in France by night.',
 'She was the first woman radio operator sent into occupied France.',
 'Her job: send coded messages from Paris to London.',
 'Within weeks, most of her network in Paris was arrested.',
 'London told her to come home. Noor refused. She was the last radio operator in Paris.',
 'She kept moving, carrying her radio, still sending messages.',
 'Enemy vans prowled the streets, hunting radio signals.',
 'Then in October nineteen forty three, someone betrayed her address.',
 'On October thirteenth, Noor was arrested.',
 'She tried to escape twice. Once, with two other prisoners, she reached the roof.',
 'Both times, she was caught.',
 'It is said her notebook helped the enemy fool London.',
 'She was sent to a prison in Germany, marked highly dangerous.',
 'About ten months alone, in chains. She gave away no secrets.',
 'In September nineteen forty four, she and three other women agents were taken to Dachau.',
 'On the morning of September thirteenth, all four lives were ended.',
 'It is said her last word was liberté. Freedom.',
 'She was only thirty.',
 'France later gave her the Croix de Guerre.',
 'And in nineteen forty nine, Britain awarded her the George Cross, for bravery.',
 "In twenty twelve, London unveiled her bronze bust. Britain's first memorial to an Asian woman.",
 'A Sufi daughter of India, who learned non violence, but never bowed to cruelty.',
 'She was raised on non violence. Was her choice right? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
