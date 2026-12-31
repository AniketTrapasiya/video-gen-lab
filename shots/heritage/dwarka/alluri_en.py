"""English version of alluri.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in alluri.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the tribes' forest and Raju's own life (line 1, paid at 24 and 31); question = why was a monk raiding police stations (0), then how long can bows hold (11, 24);
head fake = he does not take up arms first, he tries Gandhi's way (8, real), then decides petitions will not win the forest (9, real); he warns the police, yet the stations fall (16-17, hedged);
re-hooks = lines 8, 12, 16, 24, 30."""
from alluri import LINES as _HI
LANG, PICS = 'en', 'alluri'
EP, TITLE, NEXT = 'Unsung Warriors', 'Alluri Sitarama Raju', 'For the next story: Follow'
HOOK = 'Holy man raids\\NBritish police'
CTA = 'Follow for the next story'
ASK = 'Who should the forest belong to?|Tell us in the comments'
CARDS = {}
KEYS = {'monk', 'stations', 'forest', 'podu', 'guns', 'arms', 'reward', 'shot', 'right', 'councils'}
TITLES = [('councils', "First, Gandhi's way", 'slide'), ('Chintapalli', 'The first station', 'punch'), ('Manyam', 'Hero of the forest', 'slide'), ('rupees', 'A reward of 10,000', 'punch')]
TARGET = 130
TEXT = [
 'Why was a holy man raiding British police stations? The answer lies in the forests of Andhra.',
 'This is Alluri Sitarama Raju. At stake, the forest of the tribes, and his own life.',
 'Born around eighteen ninety seven, he became a monk at eighteen.',
 'He healed the sick with herbs, and the tribes trusted him.',
 'In these hills of the Eastern Ghats lived the Koya and Konda Dora tribes. The forest was their home, and their food.',
 'They farmed by burning patches of forest. Podu farming.',
 'British forest laws banned podu. Wood, grazing, everything was taxed.',
 'To survive, they did road work for very low pay.',
 "So did the monk reach for weapons? No. First, Gandhi's way. Khadi, no liquor, village councils.",
 'But the forest would not be won by petitions. He decided to take up arms.',
 'Two Koya brothers, Gantam Dora and Mallu Dora, became his commanders.',
 'But the British had guns. The tribes had only bows and spears.',
 'So Raju would take guns from police stations.',
 'August twenty second, nineteen twenty two. Hundreds stormed Chintapalli police station.',
 'They carried off rifles and ammunition. The Rampa rebellion had begun.',
 'Within two days, two more stations fell.',
 'It is said Raju warned the police before a raid, naming the day and time.',
 'Still they fell. People called him Manyam Veerudu, hero of the forest.',
 'In September, an ambush in a mountain pass. Two British officers were killed.',
 'The rebellion spread. More stations were attacked.',
 'His fighters struck suddenly, then vanished into the forest.',
 'Villagers hid them, fed them, and passed them news.',
 'The British brought in the Malabar Special Police.',
 'Then the Assam Rifles. Hundreds of soldiers hunted for Raju.',
 'A reward of ten thousand rupees was put on his head. Would one of his own sell him?',
 'Villagers were bribed and punished. Still, most never gave him up.',
 'The fight lasted two years, and cost the British over four million rupees.',
 'In April nineteen twenty four, a new officer, Rutherford, brutalised the villagers.',
 'His one goal was Raju. The net tightened.',
 'In May nineteen twenty four, in the Chintapalli forests, Raju was caught.',
 'Stories differ on how. Some say betrayal, some say he came forward.',
 'On May seventh, he was tied to a tree and shot.',
 'He was not even twenty seven. His tomb is at Krishnadevipeta.',
 'Today a district bears his name. His birthday is a state festival.',
 "He fought not only for freedom, but for forest people's right to their forest.",
 'Who should the forest belong to first? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
