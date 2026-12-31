"""English version of onoda.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in onoda.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the war is over, he fights on 29 years and islanders die (0-1); question = who could stop him (1, again 7 and 21);
head fake = leaflet and family letters called tricks (8-10); Suzuki finds him, he refuses without his officer (21-22); answer = his old major reads the order (23-25); re-hooks = lines 7, 14, 18, 21, 29."""
from onoda import LINES as _HI
LANG, PICS = 'en', 'onoda'
EP, TITLE, NEXT = 'Unsung Warriors', 'Hiroo Onoda', 'For the next story: Follow'
HOOK = 'War ended\\NHe fought 29 years'
CTA = 'Follow for the next story'
ASK = 'Loyalty, or stubbornness?|Tell us in the comments'
CARDS = {}
KEYS = {'order', 'orders', 'leaflet', 'trick', 'died', 'thirty', 'alone', 'Suzuki', 'Taniguchi', 'pardoned'}
TITLES = [('orders', 'Never surrender', 'slide'), ('trick', 'An enemy trick?', 'punch'), ('alone', 'Now all alone', 'punch'), ('read', 'Combat ceased', 'punch')]
TARGET = 130
TEXT = [
 'The war was over. Yet this soldier kept fighting in the jungle for twenty nine years. Why?',
 'Meanwhile, ordinary islanders lost their lives. Every leaflet, every letter, he called a lie. So who could stop him?',
 'This is Hiroo Onoda, a Japanese lieutenant, on Lubang island, Philippines.',
 'In December nineteen forty four, Onoda, twenty two, was sent here, to stop any enemy landing.',
 'His orders: never surrender, and never take your own life.',
 'His book says his major promised, however long it takes, we will return.',
 'In February nineteen forty five, Americans landed. Onoda and three men hid in the jungle.',
 'August fifteenth, nineteen forty five. Japan surrendered. The war was over. But would Onoda accept it?',
 'In October, a leaflet said, the war ended on August fifteenth, come down from the mountains.',
 'Onoda called it an enemy trick. Leaflets dropped from planes, fakes too.',
 'In nineteen fifty two, letters and photos from home were dropped. Another trick, he decided.',
 'They lived on bananas, coconuts, and rice and cattle taken from villagers.',
 'This must be said plainly. Ordinary people of Lubang died in their raids.',
 'Farmers, fishermen, villagers. Islanders say about thirty died.',
 'For them, the jungle meant years of fear.',
 'In nineteen forty nine, Akatsu walked away, and surrendered the next year.',
 'In nineteen fifty four, Shimada was killed in a shootout.',
 'In October nineteen seventy two, police shot the last comrade, Kozuka.',
 "They were burning farmers' rice. Now Onoda was alone.",
 'Japan had changed. For Onoda, it was still nineteen forty four.',
 'In February nineteen seventy four, a strange visitor came. Norio Suzuki, a young Japanese traveller.',
 'On February twentieth, after four days of searching, they met. Would Onoda stop now?',
 "The war is long over, said Suzuki. Onoda said, without my officer's order, I will not stop.",
 'Suzuki went home with photos. Major Taniguchi, now a bookseller, was found.',
 'March ninth, nineteen seventy four. Old Taniguchi reached the jungle of Lubang.',
 'He read the order. Combat has ceased. All duties ended.',
 'Onoda was fifty two. After nearly twenty nine years, he laid down his arms.',
 'He gave his sword to President Marcos. His rifle still worked, with five hundred rounds.',
 'Marcos pardoned him for every crime.',
 'But for many families on Lubang, that pardon was hard.',
 'Japan welcomed him as a hero. Later, many questioned his story.',
 'In an age of fake news, this story is ours too. Refusing the truth costs so much.',
 'He later went to Brazil, then ran a jungle camp for young people in Japan.',
 'He died on January sixteenth, two thousand fourteen, aged ninety one.',
 'Was Onoda loyal, or blinded by stubbornness? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
