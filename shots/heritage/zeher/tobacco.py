"""Poison Stories 3 (English, KathaVerse): Big Tobacco, 1940s-2006. Long (~150 s written, sped to ~90 s).
Facts: 'More doctors smoke Camels' ads (1946) after the ad agency gave doctors free cartons at medical meetings; Santa in cigarette Christmas ads; 1950 Doll & Hill / Wynder & Graham lung-cancer studies;
1953 Wynder tar painted on mice -> tumours; 15 Dec 1953 CEOs met at the Plaza Hotel NY with PR firm Hill & Knowlton; 4 Jan 1954 'A Frank Statement to Cigarette Smokers' in 400+ papers
('we believe the products we make are not injurious to health'); 1963 B&W counsel Addison Yeaman 'nicotine is addictive... selling nicotine, an addictive drug'; 1969 B&W memo 'Doubt is our product';
at least four Marlboro-ad cowboys died of smoking diseases (McLaren, McLean, Hammer, Lawson); 14 Apr 1994 seven CEOs told Congress 'nicotine is not addictive'; 1998 Master Settlement ~$206 billion;
2006 Judge Kessler: lied for over 50 years; WHO: ~100 million deaths in the 20th century, 8+ million a year now. No brand names on screen (no text in pictures)."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, 1950s america, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'Big Tobacco', 'Poison Stories', 'More true stories soon'
HOOK = 'They knew\\NFor 50 years'
CARDS = {}
CTA = 'Follow for more true stories'
ASK = 'Would you have trusted those doctors?|Tell us in the comments'
DOC = "1950s american doctor, 50 years old man, white coat, stethoscope around the neck, neat grey hair, friendly smile"
P = {
 'hook':     (f"solo, {DOC}, holding a lit cigarette, the cigarette smoke curling into the shape of a big skull behind him, dark red background, ominous, upper body", 5301),
 'doctor':   (f"solo, {DOC}, lighting a cigarette in a cosy wood-panelled doctor's office, warm lamp light, upper body", 5302),
 'cartons':  ("a smiling salesman in a suit handing out cigarette cartons to a crowd of doctors in white coats at a 1940s medical convention hall, banners without text, busy", 5303),
 'santa':    ("solo, santa claus smiling and smoking a cigarette in an armchair beside a decorated christmas tree, cosy 1950s living room, warm light, vintage illustration", 5304),
 'mother':   ("solo, 1950s housewife in a polka-dot dress smoking a cigarette while holding a smiling baby in a bright pastel kitchen, cheerful vintage colours", 5305),
 'street':   ("busy 1950s american city street, many men in hats and women in coats all smoking cigarettes, smoke in the air, wide shot, no close faces", 5306),
 'xray':     ("solo, worried 1950s doctor looking at a chest x-ray on a glowing lightbox, a dark shadow on one lung, dim room, side view", 5307),
 'mice':     ("solo, 1950s scientist in a lab coat and glasses painting black tar onto the back of a small white lab mouse with a tiny brush, laboratory with mouse cages, focused", 5308),
 'paper':    ("solo, shocked 1950s man in a hat reading a newspaper on a street corner, cigarette falling from his mouth, morning light", 5309),
 'plaza':    ("secret night meeting of six rich 1950s businessmen in dark suits around a long table in a luxury new york hotel room, chandelier, thick cigar smoke, city lights in the window, sinister", 5310),
 'doorstep': ("no humans, a rolled newspaper and milk bottles on the doorstep of a white 1950s suburban house, early morning sun, calm", 5311),
 'relief':   ("solo, relieved 1950s man in a hat smiling and lighting a new cigarette while holding a folded newspaper, city street, upper body", 5312),
 'memo':     ("no humans, a secret typed document with a red stamp lying on a dark wooden desk under a green desk lamp, a cigarette burning in a glass ashtray, night, noir", 5313),
 'hand':     ("close-up of a trembling hand with yellow-stained fingers reaching for a cigarette on a dark table, dramatic light", 5314),
 'cowboy':   ("solo, rugged handsome cowboy on a horse in a red desert canyon at sunset, smoking a cigarette, heroic, wide shot", 5315),
 'oldman':   ("solo, thin old man with a grey moustache lying in a hospital bed with an oxygen tube in his nose, cowboy hat on the bedside table, window light, sad", 5316),
 'congress': ("seven middle-aged men in dark suits standing in a row with right hands raised, taking an oath at a 1990s congressional hearing, wooden hall, camera flashes", 5317),
 'money':    ("no humans, huge stacks of dollar bills on a dark boardroom table, cigarette smoke drifting over them, cold light", 5318),
 'court':    ("no humans, a wooden judge's gavel on a desk in front of tall piles of documents in a courtroom, dramatic beam of light", 5319),
 'graves':   ("no humans, a vast field of grave stones stretching to the horizon under a grey sky, thin smoke drifting, wide shot, sad", 5320),
 'ashtray':  ("no humans, a glass ashtray overflowing with cigarette butts and one wilted red flower beside it, dark background, single spotlight", 5321),
}
LINES = [
 ('For fifty years, cigarette companies knew they were killing their own customers. And they used doctors to tell you it was healthy.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('In the forties, their ads said: more doctors smoke our brand than any other.', [('doctor', ''), ('doctor+', '')], 'mystery', False),
 ('The survey? Their ad men handed out free cartons to doctors at medical meetings, then asked which brand was in their pocket.', [('cartons@.4', ''), ('cartons+', '')], 'mystery', False),
 ('Then, in nineteen fifty, scientists in Britain and America found something terrifying. Smokers were getting lung cancer.', [('xray', ''), ('xray+', 'shake')], 'threat', True),
 ('In nineteen fifty three, a researcher painted cigarette tar onto the backs of mice. They grew tumours.', [('mice', ''), ('mice+', '')], 'threat', False),
 ('The news hit the papers. For the first time, sales started to fall.', [('paper', 'shake')], 'tense', False),
 ('So in December nineteen fifty three, the bosses of the biggest tobacco companies met in secret, at a luxury hotel in New York.', [('plaza@.4', ''), ('plaza+', '')], 'tense', True),
 ('They hired a public relations firm, and made a plan.', [('plaza@.7', '')], 'tense', False),
 ('A few weeks later, an advert appeared in over four hundred newspapers. A Frank Statement to Cigarette Smokers.', [('doorstep', '')], 'mystery', False),
 ('It said: we believe the products we make are not injurious to health.', [('doorstep+', 'flash')], 'threat', True),
 ("They didn't have to prove smoking was safe. They only had to make people doubt the science.", [('relief', ''), ('relief+', '')], 'tense', False),
 ('Years later, one of their own memos said it plainly. Doubt is our product.', [('memo', 'flash')], 'threat', True),
 ('And in nineteen sixty three, a company lawyer wrote: nicotine is addictive. We are in the business of selling nicotine, an addictive drug.', [('memo+', ''), ('hand', 'shake')], 'threat', False),
 ('Their scientists knew. Their bosses knew. The public was told the opposite.', [('hand+', '')], 'tense', False),
 ('Meanwhile, a rugged cowboy became the face of smoking. Tough. Free. Cool.', [('cowboy@.5', 'dust'), ('cowboy+', '')], 'rise', False),
 ('At least four of the men who played those cowboys later died of smoking diseases.', [('oldman', ''), ('oldman+', '')], 'sad', True),
 ('In nineteen ninety four, seven tobacco bosses stood before the U.S. Congress, raised their right hands, and swore to tell the truth.', [('congress@.4', ''), ('congress@.7', '')], 'tense', False),
 ('One by one, each of them said: I believe nicotine is not addictive.', [('congress+', 'flash')], 'threat', True),
 ('Four years later, the companies agreed to pay over two hundred billion dollars to American states.', [('money', 'sparkle')], 'tense', False),
 ('In two thousand six, a U.S. judge ruled they had lied to the public for over fifty years.', [('court', ''), ('court+', '')], 'tense', True),
 ('But by then, the damage was done. Tobacco killed around one hundred million people in the twentieth century.', [('graves@.4', 'dust')], 'sad', False),
 ('And it still kills more than eight million people, every single year.', [('graves+', '')], 'sad', True),
 ('They knew it was killing you. And with every cigarette, they sold you doubt.', [('ashtray', 'glow')], 'rise', True),
]
TARGET = 90
