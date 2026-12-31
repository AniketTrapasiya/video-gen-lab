"""English version of noor.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in noor.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a gentle woman, a hidden radio in enemy Paris, one slip and all is over (0-1); question = could she hold out (0), reopened at 11 and 25, answered at 26;
head fake = network arrested, London orders her home, she refuses (16-17); roof escape, caught both times (22-23); re-hooks = lines 7, 11, 16, 21, 25."""
from noor import LINES as _HI
LANG, PICS = 'en', 'noor'
EP, TITLE, NEXT = 'Unsung Warriors', 'Noor Inayat Khan', 'For the next story: Follow'
HOOK = "Tipu's descendant\\NA British spy?"
CTA = 'Follow for the next story'
ASK = 'Was her choice right?|Tell us in the comments'
CARDS = {}
KEYS = {'spy', 'violence', 'radio', 'doubted', 'Madeleine', 'refused', 'betrayed', 'chains', 'secret', 'Freedom'}
TITLES = [('Madeleine', 'Code name: Madeleine', 'slide'), ('first', 'First woman radio operator', 'slide'), ('refused', 'She refused to leave', 'punch'), ('gave', 'Not one secret', 'punch')]
TARGET = 130
TEXT = [
 'A descendant of Tipu Sultan, a spy in Nazi Paris. Raised on non violence, could she hold out?',
 'A hidden radio in an enemy city. One slip, and it was all over.',
 'This is Noor Inayat Khan. Born in nineteen fourteen, in Moscow.',
 'Her father, Inayat Khan, was an Indian Sufi musician. Her mother, American.',
 'Through him, Noor descended from Tipu Sultan of Mysore.',
 'They settled near Paris, with a Sufi rule: hate no one, harm no one.',
 'Noor wrote for children. In nineteen thirty nine, her book of Jataka tales came out.',
 'Then in nineteen forty, Germany invaded France. The family reached England.',
 'Raised on non violence, Noor faced a hard choice. Still, she chose to help.',
 "In November nineteen forty, she joined the women's air force and trained on radio.",
 'Her fluent French caught the eye of a secret service sending agents behind enemy lines.',
 'Some instructors doubted her. Could a girl so gentle do such dangerous work?',
 'But Noor held on. Her code name: Madeleine.',
 'June sixteenth, nineteen forty three. A small plane landed her in France by night.',
 'She was the first woman radio operator sent into occupied France.',
 'Her job: send coded messages from Paris to London.',
 'Within weeks, most of her network was arrested. What would Noor do now?',
 'London told her to come home. Noor refused. She was the last radio operator in Paris.',
 'She kept moving, still sending messages.',
 'Enemy vans prowled the streets, hunting radio signals.',
 'Then in October nineteen forty three, someone betrayed her address.',
 'On October thirteenth, Noor was arrested. But the story did not end there.',
 'She tried to escape twice. Once, with two other prisoners, she reached the roof.',
 'Both times, she was caught.',
 'It is said her notebook helped the enemy fool London.',
 'She was sent to a prison in Germany, marked highly dangerous. Would she break now?',
 'About ten months alone, in chains. She gave away not one secret.',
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
