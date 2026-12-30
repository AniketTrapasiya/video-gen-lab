"""English version of alluri.py: same pictures, English narration (Katha verse 06)."""
from alluri import LINES as _HI
LANG, PICS = 'en', 'alluri'
EP, TITLE, NEXT = 'Unsung Warriors', 'Alluri Sitarama Raju', 'For the next story: Follow'
HOOK = 'Holy man raids\\NBritish police'
CTA = 'Follow for the next story'
ASK = 'Who should the forest belong to?|Tell us in the comments'
CARDS = {}
TARGET = 130
TEXT = [
 'Why was a holy man raiding British police stations? The answer lies in the forests of Andhra.',
 'This is Alluri Sitarama Raju, in the Eastern Ghats of Andhra, a century ago.',
 'Born around eighteen ninety seven, he became a monk at eighteen.',
 'He healed the sick with herbs, and the tribes trusted him.',
 'Koya and Konda Dora tribes lived here. The forest was their home, and their food.',
 'They farmed by burning patches of forest. Podu farming.',
 'British forest laws banned podu. Wood, grazing, everything was taxed.',
 'To survive, they did road work for very low pay.',
 "Raju first tried Gandhi's way. Khadi, no liquor, village councils.",
 'But petitions changed nothing. He decided to take up arms.',
 'Two Koya brothers, Gantam Dora and Mallu Dora, became his commanders.',
 'The British had guns. The tribes had bows and spears.',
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
 'Ten thousand rupees were offered for him.',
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
