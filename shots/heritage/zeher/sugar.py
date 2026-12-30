"""Poison Stories 6 (English, KathaVerse): the sugar cover-up. Long (~150 s written, sped to ~90 s).
Facts: 1950s-60s heart disease top US killer; British scientist John Yudkin blamed sugar ('Pure, White and Deadly', 1972) and was ridiculed; 1965 the Sugar Research Foundation (John Hickson) paid three
Harvard scientists ~$6,500 (~$50,000 today) for a review, set its aim and saw drafts; published 1967 in the New England Journal of Medicine: fat is the problem, sugar played down, funding not disclosed;
one of them, Mark Hegsted, became head of nutrition at the USDA in 1977 and helped draft federal dietary advice; low-fat boom: fat taken out, sugar added; 1968 'Project 259' rat study hinting sugar
harm stopped before it finished (PLOS Biology 2017); documents found by Cristin Kearns, published JAMA Internal Medicine 2016; Sugar Association: should have been more transparent;
US adult obesity ~13% (early 1960s) -> over 40%; WHO: 800+ million adults with diabetes. No logos, no text in pictures."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, 1960s america, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'The Sugar Cover-up', 'Poison Stories', 'More true stories soon'
HOOK = 'They paid scientists\\Nto blame fat'
CARDS = {}
CTA = 'Follow for more true stories'
ASK = 'Did you grow up eating low fat food?|Tell us in the comments'
PROF = "1960s harvard professor, 50 years old man, grey suit, bow tie, horn-rimmed glasses, thinning hair"
P = {
 'hook':    (f"solo, {PROF}, sly smile, holding up a big silver spoon full of white sugar, a giant shadow of a skull on the wall behind him, dark red background, ominous, upper body", 5621),
 'heart':   ("solo, 1960s businessman in a suit clutching his chest in pain on a city sidewalk, briefcase falling, people turning, dramatic", 5602),
 'yudkin':  ("solo, 1970s british scientist, 60 years old man, bald with white hair at the sides, glasses, tweed jacket, pointing at a bowl of sugar in his study, serious", 5603),
 'laugh':   ("a group of 1960s scientists in suits laughing and pointing at a lone older man in a tweed jacket at a conference, he looks down, humiliated", 5604),
 'meeting': ("1960s sugar industry boss in a pinstripe suit shaking hands with a professor in a bow tie in a wood-panelled office, an envelope of cash on the desk, sly smiles", 5605),
 'cheque':  ("no humans, close-up of a cheque and a fountain pen on a polished desk beside a silver sugar bowl, warm lamp light", 5606),
 'study':   (f"solo, {PROF}, writing at a desk covered in papers late at night, a sugar bowl beside him, lamp light, upper body", 5607),
 'journal': ("no humans, a famous medical journal lying open on a desk, a drawing of a fat steak circled in red, sugar cubes hidden in shadow at the edge, dramatic light", 5608),
 'fat':     ("no humans, a plate of bacon, butter and fried eggs under a harsh spotlight on a dark table, ominous, as if accused", 5609),
 'govt':    (f"{PROF}, standing in a 1970s government office handing a thick report to officials in suits, american flag, fluorescent light", 5610),
 'shelves': ("no humans, 1980s supermarket aisle full of colourful low-fat yoghurts, cereals and snacks, bright and cheerful, packages with no words", 5611),
 'spoons':  ("no humans, close-up of many teaspoons of white sugar being poured into a pot of yoghurt, factory, harsh light", 5612),
 'rats':    ("solo, 1960s scientist in a lab coat closing a door on rows of lab rat cages, switching off the light, secretive, dim laboratory", 5613),
 'archive': ("solo, determined woman researcher in modern clothes reading old yellowed documents in a dusty library archive, boxes of files, lamp light", 5614),
 'news':    ("busy modern newsroom, journalists at screens, one woman holding up an old document to a camera crew, excited", 5615),
 'family':  ("modern american family of four eating fast food and sugary drinks at a kitchen table, tired faces, harsh light, overweight parents", 5616),
 'kid':     ("solo, small boy in a supermarket staring up at a wall of colourful candy and sugary cereal boxes, boxes with no words, bright, overwhelming", 5617),
 'insulin': ("close-up of a hand holding a blood sugar test meter and a finger prick, kitchen table, cold morning light", 5618),
}
LINES = [
 ('In the nineteen sixties, the sugar industry secretly paid Harvard scientists to blame fat for heart disease. And it worked for fifty years.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('Heart disease was killing more Americans than anything. A British scientist, John Yudkin, blamed sugar.', [('heart', 'shake')], 'mystery', False),
 ('Other scientists blamed fat. Yudkin was mocked, and pushed aside.', [('laugh@.5', '')], 'sad', False),
 ('The sugar industry was worried. So in nineteen sixty five, their research group made a deal.', [('meeting@.4', ''), ('meeting+', '')], 'tense', False),
 ('They paid three Harvard scientists about six thousand five hundred dollars. Around fifty thousand today.', [('cheque', 'sparkle')], 'tense', True),
 ('Their job? Write a review of heart disease research. The industry told them the aim, and read the drafts.', [('study', ''), ('study+', '')], 'tense', False),
 ('In nineteen sixty seven, it was published in one of the most respected medical journals in the world.', [('journal@.5', '')], 'mystery', False),
 ('The verdict: fat was the problem. Sugar? Played down.', [('fat', 'flash'), ('journal+', '')], 'threat', True),
 ("And nowhere did it say who had paid for it.", [('cheque+', '')], 'threat', False),
 ('One of those scientists later became head of nutrition at the U.S. Department of Agriculture, and helped shape national diet advice.', [('govt', ''), ('govt+', '')], 'tense', False),
 ('Then came the low-fat boom. Fat was taken out of food.', [('shelves@.4', 'sparkle')], 'rise', False),
 ('But without fat, food tasted bad. So companies added the one thing nobody feared. Sugar.', [('spoons', 'shake')], 'threat', True),
 ('In nineteen sixty eight, the industry funded a study in rats that hinted sugar was harmful. Then it stopped the funding, before it finished.', [('rats', ''), ('rats+', '')], 'threat', False),
 ('For decades, nobody knew.', [('rats@.7', '')], 'mystery', False),
 ('Then, in two thousand sixteen, a researcher digging through old archives found the letters.', [('archive', ''), ('archive+', '')], 'tense', True),
 ('The story went around the world. The sugar industry said it should have been more transparent.', [('news@.5', '')], 'tense', False),
 ('But by then, adult obesity in America had gone from about thirteen percent, to over forty.', [('family@.5', ''), ('family+', '')], 'sad', False),
 ('Children grew up surrounded by sugar.', [('kid', '')], 'sad', False),
 ('And today, more than eight hundred million adults around the world live with diabetes.', [('insulin', ''), ('insulin+', '')], 'sad', True),
 ('A few thousand dollars, a few scientists... and the whole world changed what it ate.', [('hook@.5', 'glow')], 'rise', True),
]
TARGET = 90
