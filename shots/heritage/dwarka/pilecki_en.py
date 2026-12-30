"""English version of pilecki.py: same pictures, English narration (Katha verse 06)."""
from pilecki import LINES as _HI
LANG, PICS = 'en', 'pilecki'
EP, TITLE, NEXT = 'Unsung Warriors', 'Witold Pilecki', 'For the next story: Follow'
HOOK = 'He got arrested\\Non purpose'
CTA = 'Follow for the next story'
ASK = 'Would you have gone in?|Tell us in the comments'
CARDS = {}
TARGET = 130
TEXT = [
 'Who walks into a Nazi prison by choice? One man did. On purpose.',
 'This is Witold Pilecki, a Polish cavalry officer.',
 'Why care in India? In this war, the Maharaja of Jamnagar sheltered hundreds of Polish children.',
 "In September nineteen thirty nine, Germany, then the Soviet Union, invaded Poland.",
 'Poland was occupied. In Warsaw, Pilecki helped build a secret army.',
 'Then came news of a new camp. Auschwitz.',
 'Few who went there came back. No one outside knew the truth.',
 'So Pilecki chose a mission almost no one ever has.',
 'He would get caught, go inside, and send the news out.',
 'September nineteenth, nineteen forty. German soldiers were rounding up people in Warsaw.',
 'Pilecki did not run. He stood with the captured men.',
 'His papers carried a false name. Tomasz Serafinski.',
 'Two days later he reached Auschwitz. Now he was a number. Four eight five nine.',
 'Fear and hunger, every day. But his work had just begun.',
 'Slowly he gathered prisoners he could trust, in small secret groups.',
 'They helped one another, and quietly collected news.',
 'In October nineteen forty, his first report got out.',
 'How? Released prisoners carried the news out, hidden.',
 "Through Warsaw, it reached Poland's government in exile, in London.",
 'Inside, a radio was even built from smuggled parts.',
 'It is said it sent messages until autumn nineteen forty two.',
 'The truth came out. Innocent people were being murdered there, most of them Jews.',
 'His plan was a rising inside, when the secret army attacked.',
 'But that attack never came, and the danger grew.',
 'After two and a half years, he chose to escape and tell the truth himself.',
 'April nineteen forty three. He was on a night shift in a bakery outside the camp.',
 'With two comrades, he quietly slid back the bolts of a heavy door.',
 'They cut the telephone wire and slipped into the dark.',
 'For a week they walked through fields and forests. About a hundred kilometres.',
 "Free, he wrote it all down. It is called Witold's Report.",
 'In nineteen forty four, he fought in the Warsaw Uprising.',
 'The war ended. But Poland now had a communist government.',
 'In nineteen forty seven, it arrested him. The trial was a sham.',
 'On May twenty fifth, nineteen forty eight, he was shot in a Warsaw prison. No grave was ever found.',
 'After communism, Poland cleared his name, and in two thousand six gave him its highest honour.',
 'Would you have walked through that gate yourself? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
