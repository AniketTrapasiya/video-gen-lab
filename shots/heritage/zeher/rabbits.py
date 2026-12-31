"""Poison Stories 7 (English, KathaVerse): Australia's rabbits. Long (~150 s written, sped to ~90 s).
Facts: Oct 1859 Thomas Austin released 24 wild rabbits at Barwon Park near Geelong, Victoria, for hunting ('a few rabbits could do little harm and might provide a touch of home');
within ~10 years about 2 million a year could be shot or trapped with no effect; spread ~100+ km a year, fastest of any colonising mammal; by the 1920s an estimated ~10 billion;
stripped vegetation, erosion, crop losses, helped push native animals (e.g. bilbies) toward extinction; Rabbit-Proof Fence in Western Australia 1901-1907, ~3,256 km system, rabbits got past it;
1950 myxomatosis killed up to 99% in places, survivors became resistant; 1995 calicivirus escaped from a test island (Wardang Island); still ~200 million rabbits; damage ~AU$200+ million a year.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a whole continent, its crops and native animals (line 1); question = how do you stop them (1); head fake = the virus kills up to 99% in places (14); re-hooks = lines 1, 13, 15."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, australia, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'The Rabbit Plague', 'Poison Stories', 'More true stories soon'
HOOK = '24 rabbits\\Nvs a continent'
CARDS = {}
KEYS = {'rabbits', 'invasion', 'harm', 'billion', 'extinction', 'fence', 'virus', 'percent', 'resistant', 'escaped'}
TITLES = [('billion', '10 billion rabbits', 'punch'), ('kilometres', '100 km a year', 'slide'), ('percent', '99% in some places', 'punch'), ('survivors', 'But the survivors...', 'slide')]
CTA = 'Follow for more true stories'
ASK = 'How would you have stopped the rabbits?|Tell us in the comments'
MUSIC = 4     # score palette (../score.py), set so neighbours in the release order sound different
AUSTIN = "1850s english gentleman settler, 40 years old man, mutton chop sideburns, top hat, dark frock coat"
P = {
 'hook':    ("solo, one cute small brown rabbit sitting on a hill, behind it a giant dark shadow of thousands of rabbits covering a dead brown landscape under a red sky, ominous", 5701),
 'ship':    ("a 19th century sailing ship arriving in a sunny australian bay, wooden crates on the deck, gum trees on the shore, wide shot", 5702),
 'austin':  (f"solo, {AUSTIN}, smiling proudly, standing in front of a grand stone country house in green australian countryside, upper body", 5703),
 'release': (f"{AUSTIN}, opening a wooden crate on the grass, small brown rabbits hopping out into the green fields, sunny, cheerful", 5704),
 'hunt':    ("1860s gentlemen in tweed jackets with hunting rifles walking through green grass, hunting dogs, australian countryside, sunny", 5705),
 'many':    ("hundreds of brown rabbits swarming across a farm field at dusk, eating everything, wide shot, alarming", 5706),
 'farmer':  ("solo, desperate 1880s australian farmer in a wide-brim hat kneeling in his ruined wheat field, holes and rabbits everywhere, dusk, sad", 5707),
 'waves':   ("a huge wave of thousands of rabbits pouring over a hill like a brown flood, dust clouds, aerial wide shot, australian outback, apocalyptic", 5708),
 'bare':    ("no humans, a barren eroded australian landscape, bare red soil, dead trees, dust storm, rabbit burrows everywhere, harsh sun", 5709),
 'bilby':   ("solo, a small sad native australian bilby with big ears alone in a dry empty desert at night, moonlight, lonely", 5710),
 'fence':   ("a very long wire fence stretching across the empty red outback to the horizon, men in hats building it with posts, 1900s, wide shot", 5711),
 'pile':    ("rabbits piled up against the outside of a long wire fence in the outback, dust, harsh sun, wide shot", 5712),
 'lab':     ("solo, 1950s australian scientist in a white coat looking at a test tube in a laboratory, rabbit cages behind him, serious", 5713),
 'back':    ("hundreds of rabbits returning across a green paddock at sunrise, wide shot, ominous", 5714),
 'island':  ("no humans, a small flat island in a blue sea with a research station of white huts, a few rabbit cages, flies in the air, calm but ominous", 5715),
 'today':   ("modern australian farmer on a quad bike looking at a field full of rabbits at dusk, tired face, wide shot", 5716),
 'end':     ("solo, one cute small brown rabbit sitting alone in a field of dry grass at sunset, looking at the camera, soft golden light", 5717),
}
LINES = [
 ('In eighteen fifty nine, one man released twenty four rabbits in Australia. They became the fastest spreading mammal invasion ever recorded.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('A fence. A virus. Nothing could finish them. So how did one small mistake threaten a whole continent?', [('fence', ''), ('lab', '')], 'tense', True),
 ('Thomas Austin, a rich landowner near Melbourne, missed hunting rabbits.', [('austin', ''), ('austin+', '')], 'mystery', False),
 ('So he had twenty four wild rabbits shipped over, and let them go on his estate.', [('release', ''), ('release+', 'sparkle')], 'rise', False),
 ('He reportedly said, a few rabbits could do little harm, and might give a touch of home.', [('hunt@.4', '')], 'mystery', False),
 ('But Australia had mild winters, open grassland, and almost no predators for rabbits.', [('many@.3', '')], 'tense', False),
 ('A female rabbit can have dozens of babies a year.', [('many+', 'shake')], 'tense', True),
 ('Within ten years, around two million rabbits could be shot or trapped every year, and it made no difference.', [('farmer', ''), ('farmer+', '')], 'threat', False),
 ('They spread across the country at more than a hundred kilometres a year.', [('waves@.5', 'dust'), ('waves+', '')], 'threat', True),
 ('By the nineteen twenties, there may have been ten billion of them.', [('waves@.3', 'shake')], 'threat', True),
 ('They ate the grass, the crops, the young trees. The soil blew away.', [('bare', 'dust'), ('bare+', '')], 'sad', False),
 ('Native animals lost their food and homes. Some were pushed toward extinction.', [('bilby', ''), ('bilby+', '')], 'sad', False),
 ('So Western Australia built a fence. More than three thousand kilometres long.', [('fence@.4', ''), ('fence+', '')], 'tense', False),
 ('The rabbits got past it.', [('pile', 'flash')], 'threat', True),
 ('In nineteen fifty, scientists released a deadly rabbit virus. In some places, it killed up to ninety nine percent. It looked like the end.', [('lab', ''), ('lab+', '')], 'tense', False),
 ('But the survivors were resistant. And they bred again.', [('back@.5', '')], 'threat', True),
 ('In nineteen ninety five, another rabbit virus being tested on an island... escaped to the mainland.', [('island', 'shake')], 'threat', False),
 ('Today, Australia still has around two hundred million rabbits. They cost farmers hundreds of millions of dollars every year.', [('today', ''), ('today+', '')], 'sad', False),
 ('Twenty four rabbits. A touch of home. And one of the worst environmental disasters a single man ever started.', [('end', 'glow')], 'rise', True),
]
TARGET = 90
