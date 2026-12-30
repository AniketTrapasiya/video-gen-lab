"""Poison Stories 4 (English, KathaVerse): OxyContin. Long (~150 s written, sped to ~90 s).
Facts: Purdue Pharma (Sackler family) launched OxyContin 1996 as a 12-hour painkiller; told doctors addiction risk was 'less than one percent', citing the 1980 one-paragraph Porter & Jick letter
(hospital patients, not long-term use); big rep bonuses, trips, gifts incl. the swing-music CD 'Get in the Swing with OxyContin'; sales $48M (1996) -> ~$1.1B (2000); for many it wore off early
(LA Times 2016) and the answer was higher doses; 'pseudoaddiction' promoted in its materials; crushing defeated the slow release (reformulated 2010); Appalachia hit first; many moved to heroin, then fentanyl;
2007 Purdue + 3 executives pleaded guilty (misbranding), ~$634M; Sacklers took >$10B out 2008-2017; Nov 2020 Purdue pleaded guilty to 3 federal felonies; museums (Louvre, Met, Tate...) removed the name;
the family denies wrongdoing; >500,000 US opioid overdose deaths (CDC). No logos or text in pictures."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, 1990s america, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'OxyContin', 'Poison Stories', 'More true stories soon'
HOOK = 'Less than 1%\\Naddictive?'
CARDS = {}
CTA = 'Follow for more true stories'
ASK = 'Who should pay for the opioid crisis?|Tell us in the comments'
REP = "1990s pharmaceutical sales rep, 30 years old man, slick short black hair, navy suit, red tie, big confident smile, leather briefcase"
P = {
 'hook':     ("solo, young man in a grey hoodie sitting on the floor against a wall in a dark bedroom, staring at an open orange pill bottle in his hand, white pills spilling on the floor, a big shadow of a skull on the wall behind him, red rim light, dramatic", 5421),
 'mansion':  ("no humans, a huge white mansion with columns and a fountain at dusk, luxury cars in the driveway, golden windows, wealthy", 5402),
 'launch':   ("a glamorous 1990s product launch in a hotel ballroom, people in suits clapping, a giant glowing pill bottle on a stage, spotlights, confetti", 5403),
 'doctor':   ("solo, cautious 1990s doctor, 50 years old woman, white coat, reading glasses, frowning at a pill bottle in her clinic office, window light, upper body", 5404),
 'rep':      (f"{REP}, sitting across a desk from a doctor in a white coat, sliding a glossy brochure toward her, clinic office, friendly", 5405),
 'letter':   ("no humans, an old medical journal open on a desk showing one tiny paragraph circled in red pen, magnifying glass, lamp light, close-up", 5406),
 'reps':     (f"a row of smiling 1990s sales reps in suits holding briefcases and gift bags walking out of a shiny office tower, morning sun, confident", 5407),
 'money':    ("no humans, mountains of dollar bills pouring out of giant pill bottles, golden light, greed", 5408),
 'patient':  ("solo, exhausted middle-aged construction worker in a flannel shirt sitting on the edge of his bed at night clutching his back in pain, a clock on the wall, a pill bottle on the nightstand, blue moonlight", 5409),
 'script':   ("close-up of a doctor's hand writing on a prescription pad, a stack of pill bottles nearby, cold office light", 5410),
 'crush':    ("close-up of hands crushing white pills with a spoon on a kitchen counter at night, dim yellow light, dark mood", 5411),
 'town':     ("a small appalachian mining town in a green valley, old houses, a coal mine, grey clouds, wide shot, quiet and sad", 5412),
 'cabinet':  ("solo, teenage boy in a hoodie opening a bathroom mirror cabinet full of orange pill bottles, seen from the side, dim night light, uneasy", 5413),
 'street':   ("no humans, a dark empty alley at night, a broken streetlight, litter, rain puddles, a lonely shadowy corner, grim", 5414),
 'court':    ("three men in expensive suits standing at a wooden table in a federal courtroom facing a judge, heads down, dramatic light from tall windows", 5415),
 'museum':   ("workers on a ladder removing large gold letters from a white marble wall in a grand art museum hall, the letters blurred, visitors watching", 5416),
 'child':    ("solo, little girl in pyjamas sitting alone on the stairs of a dark house holding a teddy bear, looking at the front door, sad, moonlight", 5417),
 'candles':  ("no humans, hundreds of small candles and photos at a street memorial at night, flowers, soft glow, mourning, wide shot", 5418),
 'empty':    ("no humans, an empty bed in a small bedroom, a pill bottle tipped over on the nightstand, morning light, silent, eerie", 5419),
}
LINES = [
 ('One pill. Sold as almost impossible to get hooked on. It started an epidemic that has killed more than half a million Americans.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('The pill was OxyContin, made by Purdue Pharma, owned by the billionaire Sackler family.', [('mansion', ''), ('mansion+', '')], 'mystery', False),
 ('But doctors were scared of opioids. They knew how addictive these drugs could be.', [('doctor', ''), ('doctor+', '')], 'mystery', False),
 ('So Purdue told them the risk of addiction was less than one percent.', [('rep', ''), ('rep+', 'flash')], 'tense', True),
 ('Their proof? A one paragraph letter in a medical journal from nineteen eighty, about patients in hospital. Not a real study of long-term use.', [('letter', ''), ('letter+', '')], 'tense', False),
 ('An army of sales reps went out with huge bonuses. Free trips, gifts, even a swing music CD to promote the pill.', [('reps@.4', ''), ('reps+', '')], 'rise', False),
 ('Sales went from forty eight million dollars in the first year, to over a billion by two thousand.', [('money', 'sparkle')], 'rise', False),
 ("But for many patients, the pill didn't last twelve hours. The pain came back early, with withdrawal.", [('patient', ''), ('patient+', 'shake')], 'threat', True),
 ("The company's answer? Give them a higher dose.", [('script', '')], 'tense', False),
 ('And when patients showed signs of addiction, their materials had a word for it. Pseudo-addiction. It just meant: you need more.', [('script+', ''), ('rep@.3', '')], 'threat', False),
 ('Some people crushed the pills, to get all twelve hours at once.', [('crush', 'shake')], 'threat', False),
 ('Small towns in Appalachia were hit first. Miners and workers, hurt on the job.', [('town@.5', 'dust'), ('town+', '')], 'sad', False),
 ("Teenagers found the pills in their parents' cabinets.", [('cabinet', '')], 'sad', False),
 ('And when the pills got hard to get, many turned to heroin. Then fentanyl.', [('street', ''), ('street+', 'shake')], 'threat', True),
 ('In two thousand seven, Purdue and three of its top executives pleaded guilty to misleading the public about addiction.', [('court', ''), ('court+', '')], 'tense', True),
 ('They paid over six hundred million dollars. And kept selling the pill.', [('money+', '')], 'tense', False),
 ('In the years that followed, the Sackler family took more than ten billion dollars out of the company.', [('mansion@.3', 'sparkle')], 'tense', False),
 ('In twenty twenty, Purdue pleaded guilty again. This time, to federal crimes.', [('court@.6', 'flash')], 'threat', True),
 ('Museums around the world took the Sackler name off their walls.', [('museum', ''), ('museum+', '')], 'tense', False),
 ('The family has always denied doing anything wrong.', [('mansion+', '')], 'mystery', False),
 ('Meanwhile, a whole generation of children grew up without their parents.', [('child', ''), ('child+', '')], 'sad', False),
 ('More than half a million Americans have died from opioid overdoses.', [('candles@.5', 'dust'), ('empty', '')], 'sad', True),
 ('It was sold as the pill that would end pain. Instead, it started the deadliest drug crisis in American history.', [('hook@.5', 'glow')], 'rise', True),
]
TARGET = 90
