"""Poison Stories 11 (English, KathaVerse): Centralia, Pennsylvania. Long (~150 s written, sped to ~90 s).
Facts: coal-mining town, ~1,000+ people in 1981; May 1962 the town burned rubbish in an old strip-mine pit used as a landfill; the fire got into the anthracite mine tunnels beneath; attempts to dig it out and flood it failed;
smoke and carbon monoxide rose through cracks, gardens warm in winter; Feb 1981 12-year-old Todd Domboski fell into a sinkhole that opened in his grandmother's backyard, held a tree root, his cousin pulled him out,
the steam was found to carry deadly carbon monoxide; 1983 Congress set aside ~$42 million to move people out; 1992 the state took the buildings by eminent domain; 2002 the ZIP code was withdrawn;
Route 61 cracked (the closed stretch became 'Graffiti Highway', covered with dirt in 2020); 5 residents in the 2020 census; the fire could burn for another 250 years.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = about a thousand people live above the fire (line 1); question = why can nobody put it out (1); head fake = warm gardens look harmless (7); re-hooks = lines 1, 8, 12."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, pennsylvania, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'Centralia', 'Poison Stories', 'More true stories soon'
HOOK = 'This town has been\\Nburning since 1962'
CARDS = {}
KEYS = {'burning', 'thousand', 'fire', 'harmless', 'poisonous', 'deadly', 'cracked', 'five'}
TITLES = [('worked', 'Nothing worked', 'punch'), ('opened', 'The ground opened', 'punch'), ('monoxide', 'Deadly gas', 'punch'), ('fifty', '250 more years', 'punch')]
CTA = 'Follow for more true stories'
ASK = 'Would you have left Centralia?|Tell us in the comments'
MUSIC = 2     # score palette (../score.py), set so neighbours in the release order sound different
BOY = "12 years old american boy, short brown hair, red winter jacket, jeans"
P = {
 'hook':    ("an empty small-town road with white smoke rising from cracks in the asphalt, a glowing orange fire visible underground in cross-section below, bare winter trees, ominous", 6101),
 'town':    ("a busy small american coal-mining town in the 1950s, rows of wooden houses, a church, cars, green hills, sunny, wide shot", 6102),
 'mine':    ("coal miners with headlamps in a dark underground tunnel, black coal walls, 1950s, dramatic lamp light", 6103),
 'pit':     ("1962 town workers setting fire to a big pile of rubbish in an old open pit mine at the edge of a town, smoke rising, spring day", 6104),
 'tunnel':  ("underground cross-section, fire spreading through old coal mine tunnels beneath a small town, glowing orange, ominous", 6105),
 'dig':     ("1960s workers with bulldozers and hoses trying to dig and flood a smoking pit, steam clouds, grey sky", 6106),
 'garden':  ("a backyard in winter, snow everywhere except a strange patch of green grass with steam rising from the ground, eerie", 6107),
 'boy':     (f"solo, {BOY}, walking alone in a backyard on a cold grey day, steam rising from the ground nearby, curious, full body", 6108),
 'hole':    (f"solo, {BOY}, clinging to a tree root inside a smoking hole in the ground, only his head and arms visible, terrified, steam, dramatic", 6109),
 'cousin':  ("a teenage boy pulling a younger boy in a red jacket out of a smoking hole in a backyard by his arms, steam, desperate", 6110),
 'congress':("people in suits in a 1980s government hearing room, a man holding up a map, serious, wood panels", 6111),
 'leave':   ("families loading belongings into cars outside wooden row houses in a small town, smoke rising behind them, sad, 1980s", 6112),
 'demolish':("a bulldozer demolishing a row house in a small town, smoke from the ground in the background, grey sky", 6113),
 'road':    ("no humans, an abandoned cracked highway with huge fissures and smoke rising, bare trees, winter, eerie", 6114),
 'empty':   ("no humans, an empty grid of overgrown streets where a town used to be, only a church on a hill and a few trees, smoke rising, wide aerial shot", 6115),
 'end':     ("no humans, a single old house standing alone among bare trees, smoke rising from the ground around it, sunset, lonely", 6116),
}
LINES = [
 ('In nineteen sixty two, a small trash fire started under a town in Pennsylvania. More than sixty years later, it is still burning.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('About a thousand people lived right above it. So why could nobody put it out?', [('town', ''), ('road', '')], 'tense', True),
 ('Under the town of Centralia lay old mine tunnels, full of coal.', [('mine', '')], 'mystery', False),
 ('In May nineteen sixty two, the town burned its rubbish in an old pit.', [('pit', ''), ('pit+', '')], 'tense', False),
 ('The fire slipped through a gap in the rock... into the coal tunnels below.', [('tunnel', 'shake')], 'threat', True),
 ('They tried to dig it out. They tried to flood it. Nothing worked.', [('dig@.4', ''), ('dig+', '')], 'tense', False),
 ('Slowly, the fire spread under the houses. Smoke rose from cracks in the ground.', [('tunnel+', '')], 'threat', False),
 ('In winter, some gardens had no snow. The ground was warm. It almost looked harmless.', [('garden', 'dust')], 'mystery', False),
 ('It was not. In nineteen eighty one, a twelve year old boy was walking in his grandmother\'s backyard.', [('boy', ''), ('boy+', '')], 'mystery', False),
 ('Suddenly, the ground opened under his feet.', [('hole', 'shake')], 'threat', True),
 ('He grabbed a tree root, and hung on. Hot, poisonous steam poured out around him.', [('hole+', '')], 'threat', False),
 ('His cousin pulled him out. Tests found the steam was full of deadly carbon monoxide.', [('cousin', 'flash')], 'threat', True),
 ('The country finally paid attention. In nineteen eighty three, Congress set aside forty two million dollars to move people out.', [('congress', '')], 'tense', False),
 ('Most families left. Houses were torn down, one by one.', [('leave@.5', ''), ('demolish', '')], 'sad', False),
 ('The state took over the town. Later, even its postal code was taken away.', [('demolish+', '')], 'sad', False),
 ('The main road cracked open, and smoke poured out.', [('road', ''), ('road+', 'dust')], 'threat', False),
 ('In twenty twenty, only five people were still living there.', [('empty@.5', '')], 'sad', True),
 ('And experts say the fire has enough coal to burn for another two hundred and fifty years.', [('empty+', 'shake')], 'threat', True),
 ('One small trash fire. One town gone. And a fire that will outlive everyone who saw it start.', [('end', 'glow')], 'rise', True),
]
TARGET = 90
