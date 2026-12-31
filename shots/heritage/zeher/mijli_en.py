"""Poison Stories 2 (English): Thomas Midgley. Same pictures as mijli (Hindi), English narration for KathaVerse06 / Ronin Reel. Facts as in mijli.py (never call his death an accident).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the air everyone breathes (line 0); question = how did one man do it twice, and what became of him (1); head fake = "Perfectly safe!" and then the safe new gas (11, 17); re-hooks = lines 1, 12, 16."""
from mijli import STYLE
LANG = 'en'
EP, TITLE, NEXT = 'Thomas Midgley', 'Poison Stories', 'More true stories soon'
HOOK = 'One man\\NTwo poisons'
CARDS = {}
KEYS = {'poison', 'poisoned', 'twice', 'lead', 'Ethyl', 'died', 'safe', 'brain', 'Freon', 'ozone', 'banned'}
TITLES = [('Butterflies', 'House of Butterflies', 'slide'), ('safe', 'Perfectly safe?', 'punch'), ('hole', 'A hole in the sky', 'punch')]
CTA = 'Follow for more true stories'
ASK = 'Was Midgley a hero or a villain?|Tell us in the comments'
P = {}
LINES = [
 ('One man poisoned the whole world. Not once... but twice. And the world called him a hero.', [('mijli/hook', 'flash'), ('mijli/hook+', '')], 'hook', True),
 ('So how did the same man do it twice? And what happened to him in the end?', [('mijli/candle', ''), ('mijli/ropes', '')], 'tense', True),
 ('His name was Thomas Midgley. A brilliant engineer at General Motors.', [('mijli/smile', ''), ('mijli/smile+', '')], 'mystery', False),
 ('To stop engines knocking, in nineteen twenty one he found an answer. Tetraethyl lead.', [('mijli/car@.7', ''), ('mijli/car+', 'flash')], 'tense', False),
 ('Lead had been known as a poison since Roman times. But it was cheap, and there was huge money in it.', [('mijli/money', 'sparkle')], 'tense', False),
 ("So people wouldn't be scared, they dropped the word lead from the name. They just called it Ethyl.", [('mijli/money+', '')], 'tense', False),
 ('Then the factory workers started acting strangely. They saw insects in the air.', [('mijli/butterfly', 'shake')], 'threat', True),
 ('People called the plant, the House of Butterflies.', [('mijli/butterfly+', '')], 'threat', False),
 ('In nineteen twenty four, five workers died at a single refinery. Dozens more went to hospital.', [('mijli/workers', 'shake'), ('mijli/ward', '')], 'threat', True),
 ('The newspapers exploded. Several cities banned the new petrol.', [('mijli/workers+', '')], 'tense', False),
 ('So Midgley called the press. He poured the same poison on his hands, and breathed it for a full minute.', [('mijli/press', ''), ('mijli/press+', '')], 'tense', False),
 ('See? Perfectly safe!', [('mijli/face', 'flash')], 'threat', True),
 ('What he hid... a year earlier, this same poison had made him so sick, he had to drop everything and go away to recover.', [('mijli/sick', ''), ('mijli/sick+', '')], 'mystery', False),
 ("The bans were lifted. And for the next fifty years, lead filled the world's air.", [('mijli/city@.3', 'dust')], 'tense', False),
 ('Children breathed that air every day. And lead attacks the brain.', [('mijli/kids', ''), ('mijli/kids+', '')], 'sad', False),
 ('In nineteen sixty five, a scientist named Clair Patterson raised the alarm. The oil industry tried to silence him.', [('mijli/patterson', ''), ('mijli/patterson+', '')], 'tense', False),
 ('But Midgley was not finished. He was already solving another problem. Fridges back then ran on toxic gases, and leaks were killing people.', [('mijli/fridge', ''), ('mijli/fridge+', 'shake')], 'mystery', False),
 ('He made a new gas, Freon. In front of everyone, he breathed it in, and blew out a candle.', [('mijli/candle', 'dust'), ('mijli/candle+', '')], 'tense', False),
 ('The world loved it. Fridges, air conditioners, spray cans... it was everywhere.', [('mijli/spray', 'sparkle')], 'rise', False),
 ('But in nineteen seventy four, scientists found these gases were eating the ozone layer.', [('mijli/ozone@.4', 'shake')], 'threat', True),
 ("The ozone layer shields us from the sun's harmful rays. Over Antarctica, a huge hole opened up.", [('mijli/ozone+', '')], 'threat', False),
 ('In nineteen forty, Midgley got polio. To get out of bed, he built a machine of ropes and pulleys.', [('mijli/ropes', ''), ('mijli/ropes+', '')], 'sad', False),
 ('Four years later... he was found dead, tangled in those same ropes.', [('mijli/empty', '')], 'sad', True),
 ('And his leaded petrol? It was finally banned worldwide in two thousand twenty one.', [('mijli/city', 'dust')], 'tense', False),
 ("One historian wrote, no single organism in Earth's history had such an impact on the atmosphere.", [('mijli/hook@.5', '')], 'tense', False),
 ('His inventions killed him... but first, they made the whole world sick.', [('mijli/child', 'glow')], 'rise', True),
]
TARGET = 90
