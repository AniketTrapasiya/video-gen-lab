"""English version of onoda.py: same pictures, English narration (Katha verse 06)."""
from onoda import LINES as _HI
LANG, PICS = 'en', 'onoda'
EP, TITLE, NEXT = 'Unsung Warriors', 'Hiroo Onoda', 'For the next story: Follow'
HOOK = 'War ended\\NHe fought 29 years'
CTA = 'Follow for the next story'
ASK = 'Loyalty, or stubbornness?|Tell us in the comments'
CARDS = {}
TARGET = 130
TEXT = [
 'Why did this soldier fight twenty nine years after the war? The answer is one order.',
 'This is Hiroo Onoda, a Japanese lieutenant, on Lubang island, Philippines.',
 'December nineteen forty four. Onoda, twenty two, was sent here.',
 'A guerrilla expert, he was to stop any enemy landing.',
 'His orders: never surrender, and never take your own life.',
 'His book says his major promised, however long it takes, we will return.',
 'In February nineteen forty five, Americans landed. Onoda and three men hid.',
 'August fifteenth, nineteen forty five. Japan surrendered.',
 'In October, a leaflet said, the war is over, come down from the mountains.',
 'Onoda called it a trick. Leaflets from planes, fakes too.',
 'In nineteen fifty two, letters and photos from home fell. Another trick, he decided.',
 'They lived on bananas, coconuts, and rice and cattle taken from villagers.',
 'This must be said plainly. Ordinary people of Lubang died in their raids.',
 'Farmers, fishermen. Islanders say about thirty died.',
 'For them, the jungle meant years of fear.',
 'In nineteen forty nine, Akatsu walked away, and later surrendered.',
 'In nineteen fifty four, Shimada was killed in a shootout.',
 'In October nineteen seventy two, police shot the last comrade, Kozuka.',
 "They were burning farmers' rice. Now Onoda was alone.",
 'Japan had changed. For Onoda, it was still nineteen forty four.',
 'In February nineteen seventy four, Norio Suzuki came, a young Japanese traveller.',
 'He reportedly told friends he would find Onoda, a panda, and the yeti, in that order.',
 'On February twentieth, after four days, they met.',
 'The war is long over, said Suzuki. Onoda said, only my officer can stop me.',
 'Suzuki went home with photos. Major Taniguchi, now a bookseller, was found.',
 'March ninth, nineteen seventy four. Taniguchi reached the jungle.',
 'He read the order. Combat has ceased. All duties ended.',
 'Onoda was fifty two. After nearly twenty nine years, he laid down his arms.',
 'He gave his sword to President Marcos. His rifle still worked.',
 'Marcos pardoned him.',
 'But for many families on Lubang, that pardon was hard.',
 'Japan welcomed him as a hero. Later, many questioned his story.',
 'In an age of fake news, this story is ours too. Refusing the truth costs so much.',
 'He later ranched in Brazil, then ran a nature camp in Japan.',
 'He died in January two thousand fourteen, aged ninety one.',
 'Was Onoda loyal, or blinded by stubbornness? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
