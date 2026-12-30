"""Poison Stories 10 (English, KathaVerse): the light-bulb cartel (Phoebus). Long (~150 s written, sped to ~90 s).
Facts (IEEE Spectrum 2014, Markus Krajewski): Dec 1924 in Geneva, the big bulb makers (Osram, Philips, GE affiliates, Associated Electrical Industries, Tokyo Electric...) formed the Phoebus cartel;
bulbs then often lasted 1,500-2,000+ hours; they agreed on a 1,000-hour limit; samples tested in a central lab in Switzerland; makers whose bulbs lasted too long were fined; split world markets;
lasted until World War II; later US antitrust ruling against GE (1953); the Centennial Light in a Livermore, California fire station has glowed since 1901. Origin of 'planned obsolescence'."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, 1920s, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'The Light Bulb Cartel', 'Poison Stories', 'More true stories soon'
HOOK = 'Your bulbs die\\Non purpose?'
CARDS = {}
CTA = 'Follow for more true stories'
ASK = 'Do your things break sooner than before?|Tell us in the comments'
MUSIC = 1     # score palette (../score.py), set so neighbours in the release order sound different
BOSS = "1920s european industrialist, 55 years old man, grey moustache, black three-piece suit, pocket watch chain, cold eyes"
P = {
 'hook':    (f"solo, {BOSS}, holding a glowing light bulb in front of his face, smirking, dark room lit only by the bulb, ominous, upper body", 6001),
 'dark':    ("no humans, a light bulb flickering and burning out in a cosy living room at night, a thin wisp of smoke, dark", 6002),
 'edison':  ("1900s inventor's workshop full of glowing light bulbs on wooden benches, warm golden light, wonder, no people", 6003),
 'old':     ("no humans, an old fire station garage with a vintage fire engine, a single dim old light bulb glowing on the ceiling, quiet night", 6004),
 'geneva':  ("a grand 1920s hotel by a lake in geneva at night, snow, glowing windows, mountains, elegant", 6005),
 'table':   (f"six 1920s industrialists in black suits around a long table, {BOSS} at the head, papers and light bulbs on the table, cigar smoke, chandelier, secret meeting", 6006),
 'shake':   ("close-up of two businessmen in black suits shaking hands over a table, a contract and a light bulb between them, sly", 6007),
 'factory': ("1920s light bulb factory, rows of women workers assembling glass bulbs on long tables, steam, industrial windows", 6008),
 'thin':    ("close-up of a glowing light bulb filament, very thin and fragile, sparks, macro, dramatic", 6009),
 'lab':     ("1920s swiss testing laboratory, hundreds of light bulbs glowing on racks, a technician in a white coat with a clipboard and a stopwatch, eerie light", 6010),
 'fine':    (f"solo, {BOSS}, angrily slamming his fist on a desk next to a long-lasting glowing bulb, office, dramatic", 6011),
 'shop':    ("a 1930s housewife buying light bulbs in a small hardware shop, shelves of bulb boxes with no words, warm light", 6012),
 'war':     ("no humans, a dark 1940s european city at night during a blackout, searchlights in the sky, ominous", 6013),
 'phones':  ("no humans, a pile of old smartphones, printers and broken gadgets in a junk heap, cold light", 6014),
 'centennial': ("no humans, a single old dim glowing light bulb hanging from a wire in a dark room, warm glow, peaceful, hopeful, close-up", 6015),
}
LINES = [
 ('In nineteen twenty four, the biggest light bulb makers in the world signed a secret deal, to make their bulbs burn out faster.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('You buy a light bulb. A few months later... it dies. Ever wondered why?', [('dark', '')], 'mystery', False),
 ('Back then, many bulbs were rated for up to two thousand hours.', [('edison@.5', 'sparkle')], 'mystery', False),
 ('In a fire station in California, one bulb has been glowing since nineteen oh one.', [('old', ''), ('old+', '')], 'mystery', True),
 ('But a bulb that lasts forever... is a bulb you never buy again.', [('dark+', '')], 'tense', False),
 ('So in December nineteen twenty four, in Geneva, the biggest bulb makers from Europe, America, and Japan met in secret.', [('geneva@.5', 'dust'), ('table', '')], 'tense', True),
 ('They called themselves Phoebus.', [('table+', '')], 'tense', False),
 ('They agreed on a new rule. No bulb could last more than one thousand hours.', [('shake', 'flash')], 'threat', True),
 ('Engineers were told to make the filaments weaker. On purpose.', [('factory@.4', ''), ('thin', '')], 'threat', False),
 ('Samples from every factory were sent to a laboratory in Switzerland, and burned until they died.', [('lab@.5', ''), ('lab+', '')], 'tense', False),
 ('And if your bulbs lasted too long? You paid a fine.', [('fine', 'shake')], 'threat', True),
 ('They split up the world between them. Prices stayed high. Bulbs got shorter lives.', [('shop', ''), ('shop+', '')], 'tense', False),
 ('People kept buying, again and again, and never knew why.', [('dark@.5', '')], 'sad', False),
 ('The cartel only fell apart when World War Two broke out.', [('war', 'shake')], 'tense', False),
 ('Later, an American court ruled against one of the companies for anti-competitive practices.', [('fine+', '')], 'tense', False),
 ('But the idea survived. Build things to break, so people buy them again. It is called planned obsolescence.', [('phones', ''), ('phones+', '')], 'threat', True),
 ('Many people believe it lives on, in the gadgets we throw away every year.', [('phones@.3', '')], 'sad', False),
 ('And that little bulb in California? Still glowing. More than a hundred and twenty years later.', [('centennial', 'glow')], 'rise', True),
]
TARGET = 90
