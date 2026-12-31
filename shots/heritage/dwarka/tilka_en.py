"""English version of tilka.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in tilka.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the freedom of the hills (line 1) under a Company that taxed even in the famine (3-4); question = arrow or fever (0), never settled (24);
head fake = will troops climb the hills? No, the young collector chooses friendship (6-9, documented); the folk arrow (18-19) vs papers recording fever and death at sea (20-22, documented);
Tilka's name is not in the records (12); re-hooks = lines 6, 10, 12, 17, 25."""
from tilka import LINES as _HI
LANG, PICS = 'en', 'tilka'
EP, TITLE, NEXT = 'Unsung Warriors', 'Tilka Manjhi', 'For the next story: Follow'
HOOK = 'An arrow or a fever?\\NTwo stories'
CTA = 'Follow for the next story'
ASK = 'Records or memory: which do you trust?|Tell us in the comments'
CARDS = {}
KEYS = {'arrow', 'fever', 'taxes', 'famine', 'friendship', 'legend', 'papers', 'treasure', 'hanged', 'proof'}
TITLES = [('friendship', 'Not a sword: friendship', 'slide'), ('splits', 'Two stories', 'punch'), ('poisoned', 'A poisoned arrow?', 'punch'), ('month', 'The papers say: fever', 'slide')]
TARGET = 130
TEXT = [
 "An arrow, or a fever? One British officer's death has two stories.",
 'Eighteenth century Bihar, the green Rajmahal hills. At stake, the freedom of these hills.',
 'Here lived the Paharia people. Forests, bows, and their own freedom.',
 'In seventeen sixty five, the East India Company took the taxes of Bengal and Bihar.',
 'In seventeen seventy, a terrible famine struck. The taxes never stopped.',
 'Between hills and plains, raids kept growing. The Company was worried.',
 'Then a young collector came to Bhagalpur, Augustus Cleveland. Would troops now march into the hills?',
 'No. Only about twenty five, he chose friendship over the sword.',
 'Hill chiefs got money, no taxes, and their own assembly.',
 'Young hill men became a corps of archers, later the Bhagalpur Hill Rangers.',
 'Many chiefs agreed. But the folk story says one young man refused.',
 'His name was Tilka Manjhi. Some call him Santhal, some Paharia.',
 'British papers never use that name. Some think he was their Jabra Paharia.',
 'So his story comes from memories, songs, and books written much later.',
 'To Tilka, this was divide and rule. Money for some, nothing for the rest.',
 'The land and forests belonged to the hill people, not a company.',
 'Legend says he looted Company treasure and fed the hungry.',
 'Then came seventeen eighty four. And here, the story splits in two.',
 "The people's story first. Tilka hid high in a tree. Cleveland passed below.",
 'A poisoned arrow flew. The collector was wounded.',
 'Now the British papers. In them, there is no arrow.',
 'Cleveland had a fever for a month, and sailed for his health.',
 'On January thirteenth, seventeen eighty four, he died aboard the ship Atlas, aged twenty nine.',
 'His grave is in Calcutta. Bhagalpur has a monument to him.',
 'So which is true? Arrow, fever, or both? No one knows for sure.',
 'And what became of Tilka? The legend says he kept fighting from the forests.',
 'Company troops surrounded the forest and cut off food.',
 'The story says one of his own gave him away. Tilka was captured.',
 'It is said he was tied behind horses and brought to Bhagalpur.',
 'And in the town centre, he was hanged from a banyan tree.',
 'Today that spot is called Tilka Manjhi Chowk. His statue stands there.',
 'In nineteen ninety one, Bhagalpur University became Tilka Manjhi Bhagalpur University.',
 'Some call him the first tribal warrior against the British. Historians ask for proof.',
 'But in Bihar and Jharkhand, his name is still spoken with respect.',
 "Official papers, or people's memory? Which do you believe? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
