"""English version of pilecki.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in pilecki.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = into Auschwitz on purpose, if his real name comes out he is lost (0-1); question = will he get out alive (1);
head fake = the secret army's attack never comes (21-22); he escapes, but instead of honour his own government shoots him (30-32); re-hooks = lines 7, 14, 17, 22, 23, 30."""
from pilecki import LINES as _HI
LANG, PICS = 'en', 'pilecki'
EP, TITLE, NEXT = 'Unsung Warriors', 'Witold Pilecki', 'For the next story: Follow'
HOOK = 'He got arrested\\Non purpose'
CTA = 'Follow for the next story'
ASK = 'Would you have gone in?|Tell us in the comments'
CARDS = {}
KEYS = {'purpose', 'Auschwitz', 'number', 'truth', 'report', 'radio', 'bolts', 'hero', 'shot', 'cleared'}
TITLES = [('number', 'Prisoner 4859', 'punch'), ('report', 'First report out', 'slide'), ('ran', 'Escaped', 'punch'), ('sham', 'A sham trial', 'punch')]
TARGET = 130
TEXT = [
 'Who walks into a Nazi camp by choice? One man did. On purpose.',
 'If his real name came out, survival was unlikely. Would he ever get out alive?',
 'This is Witold Pilecki, a Polish cavalry officer.',
 'Why should India care? In this war, the Maharaja of Jamnagar sheltered hundreds of Polish children.',
 'In September nineteen thirty nine, Germany, then the Soviet Union, invaded Poland.',
 'Poland was occupied. In Warsaw, Pilecki helped build a secret army.',
 'Then came news of a new camp. Auschwitz.',
 'Few who went there came back. No one outside knew the truth.',
 'So Pilecki chose a mission almost no one ever has.',
 'He would get caught, go inside, and send the news out.',
 'September nineteenth, nineteen forty. German soldiers were rounding up people in Warsaw.',
 'Pilecki did not run. He stood with the captured men, on purpose.',
 'His papers carried a false name. Tomasz Serafinski.',
 'Two days later he reached Auschwitz. Now he was a number. Four eight five nine.',
 'Fear and hunger, every day. But his real work had just begun.',
 'Slowly he built small secret groups of trusted prisoners, who helped each other and gathered news.',
 'In October nineteen forty, his first report got out.',
 'How? Released prisoners carried the news out, hidden.',
 "Through Warsaw, it reached Poland's government in exile, in London.",
 'Inside, a radio was even built from smuggled parts.',
 'The truth came out. Innocent people were being murdered there, most of them Jews.',
 'His plan was a rising inside, when the secret army attacked from outside.',
 'But that attack never came. And inside, the danger grew every day.',
 'After about two and a half years, he decided to get out and tell the truth himself. But how?',
 'April nineteen forty three. He was on a night shift in a bakery outside the camp.',
 'With two comrades, he quietly slid back the bolts of a heavy door.',
 'They cut the telephone wire and ran into the dark.',
 'For about a week they walked through fields and forests. About a hundred kilometres.',
 "Free, he wrote it all down. It is called Witold's Report.",
 'In nineteen forty four, he fought in the Warsaw Uprising.',
 'The war ended. Was he honoured as a hero? No. Poland now had a communist government.',
 'In nineteen forty seven, that government arrested him. The trial was a sham.',
 'On May twenty fifth, nineteen forty eight, he was shot in a Warsaw prison. No grave was ever found.',
 'After communism, Poland cleared his name, and in two thousand six gave him its highest honour.',
 'Would you have walked through that gate yourself? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
