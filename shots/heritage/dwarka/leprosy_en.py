"""English version of leprosy.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in leprosy.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = one numb patch and a person loses home and family (lines 0-1), early treatment saves the nerves (35); question = was the fear right, can it be beaten (3);
head fake = 'fingers fall off' (5) is wrong, it attacks nerves (11-13); dapsone victory, then resistance (26-27); eliminated in 2005, yet over half of new cases in India (31-32); re-hooks = lines 6, 17, 25, 28, 32."""
from leprosy import LINES as _HI
LANG, PICS = 'en', 'leprosy'
EP, TITLE, NEXT = 'True Story', 'Leprosy', 'For the next story: Follow'
HOOK = 'Even family left\\NBut why?'
CTA = 'Follow for the next story'
ASK = 'Was the fear worse than the disease?|Tell us in the comments'
CARDS = {}
KEYS = {'fear', 'numb', 'bacterium', 'nerves', 'touch', 'colonies', 'serve', 'three', 'free', 'curable'}
TITLES = [('bacterium', 'Not a curse', 'punch'), ('nerves', 'It attacks nerves', 'slide'), ('three', 'Three drugs', 'punch'), ('free', 'Treatment is free', 'punch')]
TARGET = 130
TEXT = [
 'A disease so feared, even families walked away. Why?',
 'One numb patch, and a person could lose home and family.',
 'This is leprosy, also called Hansen\'s disease.',
 'Was that fear right? And can this disease be beaten?',
 'People called it punishment for sin. In parts of Europe, patients had to carry a bell.',
 'The biggest fear? That fingers rot and fall off.',
 'True? The answer hid in a microscope.',
 'Eighteen seventy three. Bergen, Norway. A doctor named Gerhard Hansen.',
 'In skin samples, he saw tiny rod shaped germs.',
 'Mycobacterium leprae. Not a curse, but a bacterium.',
 'It grows very slowly. Signs can take years.',
 'And it does not rot fingers. It attacks the nerves.',
 'Feeling fades. No heat, no pain.',
 'So burns and cuts go unnoticed. Repeated injuries do the real damage.',
 'It does not spread by touch. Not by handshakes, not by sitting close.',
 'It spreads by droplets, after months of close contact with an untreated person.',
 'About ninety five percent of people are naturally protected.',
 'But fear had won. Patients were sent to distant colonies.',
 'From eighteen sixty six, Hawaii exiled patients to Molokai, between sea and cliffs.',
 'In eighteen seventy three, Father Damien, a Belgian priest, came to serve them.',
 'He built homes and cared for the sick. He caught it too, and died in eighteen eighty nine.',
 'In India too, many were forced into separate shelters.',
 'But at Sevagram, Gandhi kept Parchure Shastri, a scholar with leprosy, close to him.',
 'Gandhi cared for him with his own hands.',
 'Near Warora, Baba Amte built Anandwan, where people farmed and lived with dignity.',
 'Care was not a cure. In nineteen forty one, the first effective drug was tested.',
 'Then came a cheap pill, dapsone. Victory, it seemed.',
 'But by nineteen sixty four, bacteria appeared that dapsone could not stop.',
 'So what now? Not one drug, but three, together.',
 'In nineteen eighty one, the World Health Organization recommended this combination.',
 'Since nineteen ninety five, they have been free for affected countries.',
 'In two thousand five, India declared leprosy eliminated as a public health problem.',
 'But it is not over. Over half the world\'s new cases are still in India.',
 'Only in twenty nineteen did leprosy stop being a ground for divorce.',
 'Every January thirtieth, the day Gandhi died, is Anti Leprosy Day in India.',
 'A pale or reddish numb patch? See a doctor. Early treatment saves the nerves.',
 'Leprosy is curable, and in India, treatment is free at government hospitals.',
 'Was the fear worse than the disease? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
