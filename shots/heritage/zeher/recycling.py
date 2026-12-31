"""Poison Stories 9 (English, KathaVerse): the plastic recycling story. Long (~150 s written, sped to ~90 s).
Facts (NPR + PBS Frontline 'Plastic Wars', 2020, from industry documents and interviews): a 1974 industry speech said there was 'serious doubt' recycling plastic would ever be economically viable;
late 1980s public anger at plastic; the industry funded recycling campaigns and ads; 1988 the Society of the Plastics Industry introduced the resin codes, numbers 1-7 inside chasing arrows,
printed even on plastics rarely recycled; Larry Thomas (former SPI president): 'If the public thinks that recycling is working, then they are not going to be as concerned about the environment';
much 'recycled' plastic shipped to Asia; 2018 China stopped taking most of it; only ~9% of all plastic ever made has been recycled (Geyer et al., 2017); US plastic recycling ~5-6% now;
2024 California's attorney general sued ExxonMobil over recycling claims, Exxon denies it. No logos, no text in pictures.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = what millions of families did every day (line 1); question = who knew, and when (1); head fake = recycling looks like the answer (6); re-hooks = lines 1, 3, 14."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'The Recycling Myth', 'Poison Stories', 'More true stories soon'
HOOK = 'Did they know\\Nit would fail?'
CARDS = {}
KEYS = {'recycle', 'doubt', 'doubted', 'never', 'arrows', 'dumped', 'nine', 'percent', 'burned', 'truth'}
TITLES = [('serious', 'Serious doubt', 'punch'), ('arrows', 'Three arrows', 'slide'), ('China', 'China said no', 'slide'), ('nine', 'Only 9%', 'punch')]
CTA = 'Follow for more true stories'
ASK = 'Do you still sort your plastic?|Tell us in the comments'
MUSIC = 0     # score palette (../score.py), set so neighbours in the release order sound different
P = {
 'hook':    ("solo, a smiling woman dropping a plastic bottle into a blue recycling bin, the bin's shadow on the wall behind her shaped like a giant mountain of garbage, dramatic lighting", 5901),
 'bins':    ("a happy family sorting plastic bottles into colourful recycling bins in a sunny suburban kitchen, cheerful", 5902),
 'boom':    ("no humans, a 1970s factory pouring out endless streams of colourful plastic bottles and bags on conveyor belts, bright, overwhelming", 5903),
 'speech':  ("1970s businessman in a brown suit speaking at a podium to a room of executives, cigarette smoke, serious faces, wood panelled hall", 5904),
 'beach':   ("no humans, a beach covered with plastic bottles and bags, a sad seagull standing among them, grey sky", 5905),
 'protest': ("1980s protesters holding blank placards in front of a city hall, angry crowd, sunny day", 5906),
 'ads':     ("a 1980s family watching a cheerful tv ad of a green recycling symbol made of arrows on an old tv set, living room, warm light", 5907),
 'symbol':  ("no humans, close-up of the bottom of a plastic container with an embossed triangle of chasing arrows, dramatic side light, macro", 5908),
 'exec':    ("solo, older retired businessman with white hair in a cardigan sitting in an armchair being interviewed, studio lights, thoughtful, regretful", 5909),
 'sort':    ("workers in a huge recycling sorting plant, mountains of mixed plastic on conveyor belts, most of it falling into a reject pile, noisy, grim", 5910),
 'ship':    ("a giant cargo ship stacked with bales of plastic waste sailing into a hazy asian port, sunset, wide shot", 5911),
 'village': ("no humans, mountains of plastic waste piled beside a river next to a small asian village, smoke from burning plastic, sad", 5912),
 'landfill':("no humans, a huge landfill of plastic waste stretching to the horizon, seagulls, bulldozers, grey sky, wide shot", 5913),
 'ocean':   ("underwater, a sea turtle swimming through floating plastic bags and bottles in blue water, sad", 5914),
 'court':   ("no humans, a courthouse with tall columns at dusk, a stack of legal documents on the steps, dramatic", 5915),
 'end':     ("solo, small child seen from behind standing at the edge of a beach covered in plastic, holding one bottle, sunset, sad and hopeful", 5916),
}
LINES = [
 ('For decades, we were told to recycle our plastic. Industry documents show some insiders doubted it would ever work.', [('hookc', 'flash'), ('hookc+', '')], 'hook', True),
 ('So who knew? And where did all that plastic really go?', [('landfill', ''), ('ship', '')], 'tense', True),
 ('Sorting bottles, washing tubs. Millions of families did it every day, believing it helped.', [('bins', ''), ('bins+', '')], 'mystery', False),
 ('But in nineteen seventy four, at an industry meeting, one speaker warned there was serious doubt that recycling plastic would ever be economically viable.', [('speech', ''), ('speech+', '')], 'tense', True),
 ('Plastic is hard to recycle. There are many types. They cannot be mixed. And new plastic is cheaper.', [('sort@.3', '')], 'tense', False),
 ('By the late eighties, the public was angry. Beaches were covered in it. Some places wanted to ban it.', [('beach', ''), ('protest', '')], 'threat', False),
 ('So the industry pushed a new answer. Recycling.', [('ads', 'flash')], 'threat', True),
 ('Ads promoted it. Recycling programmes were funded. The problem seemed solved.', [('ads+', '')], 'tense', False),
 ('But look closely at the bottle. In nineteen eighty eight, they introduced a little symbol. A number, inside three chasing arrows.', [('symbol', 'sparkle')], 'mystery', False),
 ('It went on almost every plastic item. Even the kinds that were almost never recycled.', [('symbol+', '')], 'threat', True),
 ('Years later, a former head of the industry group told reporters...', [('exec', '')], 'tense', False),
 ('If the public thinks that recycling is working, then they are not going to be as concerned about the environment.', [('exec+', 'flash')], 'threat', True),
 ('Much of the plastic people sorted was shipped overseas, to countries in Asia.', [('ship@.5', 'dust')], 'sad', False),
 ('A lot of it was dumped, or burned.', [('village', ''), ('village+', '')], 'sad', False),
 ('In twenty eighteen, China stopped taking most of the world\'s plastic waste. Suddenly, the truth was hard to hide.', [('landfill@.4', 'shake')], 'threat', True),
 ('Of all the plastic ever made, scientists estimate only about nine percent has been recycled.', [('landfill+', '')], 'sad', True),
 ('The rest is in landfills, burned, or floating in our oceans.', [('ocean', ''), ('ocean+', '')], 'sad', False),
 ('In twenty twenty four, California sued one of the biggest oil companies, accusing it of deceiving the public about recycling. The company denies it.', [('court', ''), ('court+', '')], 'tense', False),
 ('We did our part. We sorted. We washed. But the arrows on the bottle... were never the whole story.', [('end', 'glow')], 'rise', True),
]
TARGET = 90
