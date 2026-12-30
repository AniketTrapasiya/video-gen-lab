"""Poison Stories 5 (English, KathaVerse): the baby-formula scandal (Nestle and other formula makers, 1970s). Long (~150 s written, sped to ~90 s).
Facts: formula pushed in poor countries in the 1960s-70s; saleswomen dressed as nurses ('milk nurses'); free samples in maternity wards until the mother's own milk dried up; tins expensive so
formula was watered down, mixed with unsafe water, bottles hard to sterilise -> diarrhoea, malnutrition; 1974 War on Want report 'The Baby Killer'; Swiss group's translation 'Nestle kills babies';
Nestle sued for libel, won in 1976 on the title, the judge told it to change its marketing, activists fined 300 francs; 1977 US boycott (INFACT); 1981 WHO Code on marketing breast-milk substitutes,
118 votes to 1 (USA against); 1984 boycott suspended, relaunched 1988 over violations; Lancet 2016: better breastfeeding could save ~820,000 young children a year. Respectful pictures, no sick babies."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, 1970s, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'The Baby Milk Scandal', 'Poison Stories', 'More true stories soon'
HOOK = 'Baby milk\\Nthat killed babies'
CARDS = {}
CTA = 'Follow for more true stories'
ASK = 'Should these companies have been punished?|Tell us in the comments'
NURSE = "smiling young saleswoman dressed as a nurse, white nurse uniform and white cap, holding a tin of baby formula"
P = {
 'hook':    ("no humans, a baby bottle of milk on a wooden table, its long shadow on the wall shaped like a skull, dark room, single beam of light, ominous", 5501),
 'mother':  ("solo, young african mother in a colourful wrap dress breastfeeding her baby peacefully under a tree in a village, warm golden light, tender, modest", 5502),
 'ad':      ("a big roadside billboard with a painting of a chubby smiling human baby next to a large plain tin can, above a dusty 1970s african town street, people walking past, the billboard has no words", 5521),
 'nurse':   (f"solo, {NURSE}, standing in a crowded maternity ward, upper body, friendly", 5504),
 'ward':    (f"{NURSE}, handing a free tin of formula to a tired young mother lying in a hospital bed with her newborn, 1970s hospital ward in asia, ceiling fans", 5505),
 'dry':     ("solo, worried young mother sitting on a bed holding her crying newborn, an empty baby bottle beside her, small home, dim light, sad", 5506),
 'shop':    ("solo, poor young father in a small village shop staring at the high price of a tin of baby formula on a shelf, coins in his open hand, worried", 5507),
 'water':   ("solo, young mother scooping water from a muddy river into a baby bottle, village in the background, hazy morning", 5508),
 'thin':    ("solo, young mother putting just a tiny spoon of powder into a big bottle of water, kitchen made of tin and wood, dim light, sad", 5509),
 'clinic':  ("crowded rural clinic, long line of mothers holding babies wrapped in cloth waiting to see a worried doctor, ceiling fan, 1970s, no sick faces shown", 5510),
 'doctor':  ("solo, angry young doctor in a white coat holding up an empty formula tin, clinic background, determined face, upper body", 5511),
 'report':  ("no humans, a stack of small booklets with a black cover with a baby bottle drawn on it, on a desk, typewriter beside it, dramatic lamp light", 5512),
 'court':   ("1970s european courtroom, lawyers in black robes, a judge at a high wooden bench, young activists sitting nervously, tall windows", 5513),
 'protest': ("large crowd of protesters holding blank placards and baby bottles marching in a 1970s american city street, megaphones, autumn", 5514),
 'boycott': ("solo, 1970s american woman in a supermarket putting a chocolate bar back on the shelf, determined face, colourful aisle", 5515),
 'vote':    ("a large international assembly hall, many delegates in suits raising their hands to vote, flags without symbols, dramatic", 5516),
 'hq':      ("no humans, a modern glass corporate headquarters beside a calm lake with mountains behind it, clear sky, cold and corporate", 5517),
 'hope':    ("solo, young mother smiling and holding her healthy baby up to the sunrise in a village, warm golden light, hopeful", 5518),
}
LINES = [
 ('In the nineteen seventies, a baby milk sold to the poorest mothers in the world was linked to the deaths of babies.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('Birth rates were falling in rich countries. So formula companies turned to Africa, Asia, and Latin America.', [('hq', '')], 'mystery', False),
 ('Billboards showed fat, happy babies. The message was simple. Modern mothers use formula.', [('ad+', '')], 'tense', False),
 ('Then came the milk nurses. Saleswomen, dressed in nurse uniforms.', [('nurse', ''), ('nurse+', '')], 'threat', True),
 ('They walked into maternity wards, and handed new mothers free tins of formula.', [('ward', ''), ('ward+', '')], 'tense', False),
 ("But a mother's milk works on use. Stop breastfeeding for a few days, and it starts to dry up.", [('dry', 'shake')], 'threat', False),
 ('When the free samples ran out, there was no going back. Now they had to buy it.', [('dry+', '')], 'sad', False),
 ("And one tin could cost a big part of a family's income.", [('shop', ''), ('shop+', '')], 'sad', False),
 ('So mothers made it stretch. A little powder, a lot of water.', [('thin', '')], 'sad', False),
 ("And the water? Often from rivers and wells. With no way to boil it, or clean the bottles.", [('water@.4', ''), ('water+', '')], 'threat', True),
 ('Babies got diarrhoea. They became malnourished. Clinics filled up.', [('clinic@.5', ''), ('clinic+', '')], 'sad', False),
 ('Doctors started to see the pattern. Some called it commerciogenic malnutrition. Hunger caused by marketing.', [('doctor', ''), ('doctor+', 'flash')], 'tense', True),
 ('In nineteen seventy four, a British charity published a report. Its title: The Baby Killer.', [('report', 'flash')], 'threat', True),
 ('A Swiss group translated it, with a new title. Nestle kills babies.', [('report+', '')], 'threat', False),
 ('Nestle sued them. And in nineteen seventy six, the company won, on the title.', [('court', ''), ('court+', '')], 'tense', False),
 ('But the judge told Nestle it had to change the way it sold formula.', [('court@.7', '')], 'tense', False),
 ('In nineteen seventy seven, a boycott began in America. It spread to Europe, and lasted years.', [('protest@.5', 'dust'), ('boycott', '')], 'rise', False),
 ('In nineteen eighty one, the World Health Organization voted on a code to stop this kind of marketing. One hundred eighteen countries said yes. Only one said no. The United States.', [('vote@.4', ''), ('vote+', 'flash')], 'rise', True),
 ('Activists say the rules are still broken, in many countries, to this day.', [('hq+', '')], 'tense', False),
 ('Today, doctors estimate better breastfeeding could save more than eight hundred thousand young children every year.', [('mother@.5', 'glow')], 'sad', False),
 ("They sold it as modern. As healthy. But for millions of the world's poorest babies... it was neither.", [('hope', 'glow')], 'rise', True),
]
TARGET = 90
