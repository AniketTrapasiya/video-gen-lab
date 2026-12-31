"""Poison Stories 8 (English, KathaVerse): Love Canal, Niagara Falls NY. Long (~150 s written, sped to ~90 s).
Facts: unfinished canal; 1942-1953 Hooker Chemical buried ~21,800 tons of chemical waste in it, capped with clay; 1953 sold to the school board for $1 with a deed warning about the chemicals;
99th Street School opened 1955, homes built around; 1970s heavy rain/snow, barrels and chemicals surfaced, sludge in basements, children burned playing; Lois Gibbs (son sick) organised the homeowners;
reported miscarriages and birth defects; Aug 1978 President Carter declared a federal health emergency, the first for a man-made disaster; hundreds then 800+ families relocated;
led to the Superfund law (1980); 1995 Occidental (Hooker's owner) agreed to pay $129 million. Respectful pictures, no injured children shown.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = children and 800+ families (lines 0, 1); question = who knew, and who will make them listen (1); head fake = a new school and quiet green streets (7); re-hooks = lines 1, 8, 11."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, 1970s america, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'Love Canal', 'Poison Stories', 'More true stories soon'
HOOK = 'A school built\\Non a toxic dump'
CARDS = {}
KEYS = {'chemical', 'toxic', 'sick', 'warned', 'dollar', 'poison', 'burns', 'emergency', 'million'}
TITLES = [('dollar', 'For just $1', 'punch'), ('warned', 'The deed warned them', 'punch'), ('mother', 'One mother stood up', 'slide'), ('declared', 'Emergency declared', 'punch')]
CTA = 'Follow for more true stories'
ASK = 'Would you send your kids to that school?|Tell us in the comments'
MUSIC = 3     # score palette (../score.py), set so neighbours in the release order sound different
MOM = "1970s american housewife, 27 years old woman, short brown curly hair, big glasses, plaid shirt, determined"
P = {
 'hook':    ("a cheerful 1950s brick elementary school with children playing in the yard, but underneath the ground in cross-section rows of rusty leaking barrels of glowing green toxic waste, ominous", 5801),
 'canal':   ("no humans, an abandoned half-dug canal trench in a field near a big waterfall mist on the horizon, 1900s, overgrown, wide shot", 5802),
 'dump':    ("1940s workers in overalls rolling hundreds of rusty metal barrels into a muddy trench, a chemical factory with smokestacks behind, grey sky", 5803),
 'clay':    ("a bulldozer covering a muddy trench with clay and soil, 1950s, grey sky, smoke stacks far away, wide shot", 5804),
 'deal':    ("1950s businessman in a suit handing a single dollar bill and a document to a smiling school official across a desk, office, sly", 5805),
 'school':  ("a new 1950s brick elementary school with a flag pole, children running into the doors, bright sunny day, cheerful", 5806),
 'street':  ("a quiet 1960s american suburban street with small neat houses, lawns, kids on bikes, sunny, peaceful, wide shot", 5807),
 'rain':    ("no humans, heavy rain pouring on a suburban backyard at night, a rusty barrel pushing up out of the muddy lawn, oozing black liquid, ominous", 5808),
 'basement':("solo, worried 1970s father with a flashlight standing on the stairs of a basement, black oily sludge seeping through the cracked walls, smell, dark", 5809),
 'puddle':  ("no humans, a strange rainbow-coloured puddle in a school field, a dropped child's ball beside it, dead grass around, grey sky, eerie", 5810),
 'mom':     (f"solo, {MOM}, holding a clipboard, knocking on a neighbour's front door, autumn, upper body", 5811),
 'meeting': (f"{MOM}, speaking angrily into a microphone in a crowded school gym full of worried parents, 1970s, dramatic", 5812),
 'fence':   ("a tall chain-link fence with warning signs without words around empty boarded-up houses, grey sky, abandoned toys on a lawn, sad", 5813),
 'trucks':  ("families loading furniture into moving trucks on a suburban street, sad faces, children holding toys, 1978, overcast", 5814),
 'capitol': ("no humans, the white dome of a government capitol building at dusk, dramatic clouds, flags", 5815),
 'empty':   ("no humans, an empty overgrown field with a high fence where a neighbourhood once stood, a single old swing set, sunset, silent", 5816),
}
LINES = [
 ('In the nineteen fifties, an American town built a school on top of twenty thousand tons of buried chemical waste. Then the children got sick.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('There was a warning. So why did nobody stop it? And who finally made them listen?', [('school', ''), ('mom', '')], 'tense', True),
 ('In the forties, a chemical company turned an old canal near Niagara Falls into a dump.', [('dump', ''), ('dump+', '')], 'tense', False),
 ('For eleven years, it buried barrels of toxic waste there. Around twenty one thousand tons.', [('dump@.3', 'shake')], 'threat', True),
 ('Then it covered the pit with clay.', [('clay', '')], 'tense', False),
 ('The town was growing, and needed a school. So the company sold the land to the school board. For one dollar.', [('deal', ''), ('deal+', '')], 'tense', True),
 ('The deed even warned there were chemicals underground. The school was built anyway.', [('school', ''), ('school+', '')], 'tense', False),
 ('Then came hundreds of homes. Young families, who had no idea what was under their lawns. For years, it looked like a perfect place to grow up.', [('street@.4', ''), ('street+', '')], 'mystery', False),
 ('Then the ground gave its secret back. In the nineteen seventies, heavy rain and snow pushed the buried barrels up to the surface.', [('rain', 'shake')], 'threat', True),
 ('Black sludge seeped into basements. A chemical smell hung in the air.', [('basement', ''), ('basement+', '')], 'threat', False),
 ('Children playing outside came home with burns. Families reported miscarriages, and birth defects.', [('puddle', '')], 'sad', False),
 ('One mother, whose son kept getting sick, started knocking on every door. Her name was Lois Gibbs.', [('mom', ''), ('mom+', '')], 'tense', False),
 ('She gathered the neighbours, and forced the government to listen.', [('meeting@.5', ''), ('meeting+', '')], 'rise', True),
 ('In nineteen seventy eight, the U.S. President declared a federal health emergency. The first ever for a man-made disaster.', [('capitol', 'flash')], 'threat', True),
 ('More than eight hundred families were moved out. Their homes were fenced off.', [('trucks@.5', ''), ('fence', '')], 'sad', False),
 ('The disaster led America to create the Superfund law, to clean up toxic sites across the country.', [('capitol+', '')], 'rise', False),
 ("Years later, the company's owner agreed to pay one hundred twenty nine million dollars.", [('deal@.3', '')], 'tense', False),
 ('A school. A playground. Hundreds of homes. All sold on top of poison, for one dollar.', [('empty', 'glow')], 'sad', True),
]
TARGET = 90
