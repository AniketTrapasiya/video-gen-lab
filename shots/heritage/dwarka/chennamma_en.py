"""English version of chennamma.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in chennamma.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the whole kingdom and its treasury (line 1), an adopted son cannot rule (5-7); question = can a small kingdom beat the Company (0);
head fake = Kittur wins and frees the hostages, it seems won (14-17), then a far bigger army and the fort falls (18-21, real); the queen is jailed, but Rayanna escaped (22-23, real);
re-hooks = lines 6, 11, 18, 22, 27, 29 (remember the date) paid off at 31."""
from chennamma import LINES as _HI
LANG, PICS = 'en', 'chennamma'
EP, TITLE, NEXT = 'Unsung Warriors', 'Rani Chennamma', 'For the next story: Follow'
HOOK = 'Before Jhansi\\NA queen at war'
CTA = 'Follow for the next story'
ASK = 'Would you have shut the gates?|Tell us in the comments'
CARDS = {}
KEYS = {'gates', 'treasury', 'heir', 'Company', 'cannons', 'won', 'imprisoned', 'Rayanna', 'hanged', 'Republic'}
TITLES = [('sealed', 'Treasury sealed', 'punch'), ('back', 'First victory!', 'punch'), ('army', 'A far bigger army', 'slide'), ('escaped', 'Rayanna escaped', 'slide'), ('Republic', 'Republic Day', 'punch')]
TARGET = 130
TEXT = [
 'A queen shut her fort gates on the British. Could one small kingdom beat the East India Company?',
 'At stake, the whole kingdom and its treasury. And this war came thirty three years before the Rani of Jhansi.',
 "This is Rani Chennamma, queen of Kittur, in today's Belagavi district of Karnataka.",
 'Chennamma was married to Raja Mallasarja of Kittur.',
 'First the king died. Then, in eighteen twenty four, their son died too.',
 'There was no heir. So a boy, Shivalingappa, was adopted as heir.',
 'But the East India Company said an adopted son could not rule.',
 'So the kingdom, and its treasury, would go to the Company.',
 'Later the British used this trick on many kingdoms. Jhansi too.',
 'The collector of Dharwad, St John Thackeray, came to Kittur.',
 'He brought horse-drawn cannons and soldiers.',
 'He had the fort treasury locked and sealed.',
 'The queen refused. She had the great fort gates shut from inside.',
 'In October eighteen twenty four, fighting broke out outside the fort.',
 'The soldiers of Kittur drove the Company troops back.',
 'Thackeray was killed. It is said her officer, Amatur Balappa, brought him down.',
 'Two British officers, Stevenson and Elliot, were taken prisoner.',
 'The queen freed them, on the understanding the fighting would stop. Kittur, it seemed, had won.',
 'But the Company did not stop. By early December, a far bigger army stood outside.',
 'Big cannons pounded the fort walls.',
 "Kittur's soldiers held on as the walls broke.",
 'But on December fourth, the fort fell.',
 'Rani Chennamma was captured and imprisoned at Bailhongal fort. Was this the end?',
 'No. Her officer Sangolli Rayanna had escaped.',
 'Rayanna went village to village, gathering farmers and young men.',
 'They struck British offices and treasuries, then vanished into the forest.',
 'On February twenty first, eighteen twenty nine, Rani Chennamma died in prison.',
 'Rayanna fought on, with Shivalingappa beside him. But for how long?',
 'In April eighteen thirty, Rayanna was caught. It is said informers betrayed him.',
 'On January twenty sixth, eighteen thirty one, near Nandagad, he was hanged from a banyan tree. Remember that date.',
 'It is said a friend planted a banyan on his grave. It still stands.',
 "January twenty sixth. Today, India's Republic Day.",
 "Bengaluru's main railway station now carries Sangolli Rayanna's name.",
 "Since two thousand seven, her statue has stood at India's Parliament.",
 'And every October, Kittur celebrates her first victory.',
 'Would you have handed over the treasury, or shut the gates? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
