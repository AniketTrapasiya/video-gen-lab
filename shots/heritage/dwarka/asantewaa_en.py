"""English version of asantewaa.py: same pictures, English narration (Katha verse 06). Facts, sources, hedges and drops are in asantewaa.py.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a governor wants to sit on the stool that holds the nation's soul, a queen mother goes to war (0-1); question = could the British take it (2, again 27);
head fake = the trapped governor slips out, an army relieves the fort (26-27); the war is lost and she is exiled, yet the British never got the stool (29-33); re-hooks = lines 12, 15, 21, 27, 33."""
from asantewaa import LINES as _HI
LANG, PICS = 'en', 'asantewaa'
EP, TITLE, NEXT = 'Unsung Warriors', 'Yaa Asantewaa', 'For the next story: Follow'
HOOK = 'A golden stool\\NAnd a queen'
CTA = 'Follow for the next story'
ASK = 'What is most sacred to you?|Tell us in the comments'
CARDS = {}
KEYS = {'stool', 'soul', 'queen', 'governor', 'sit', 'fight', 'lead', 'fort', 'Seychelles', 'free'}
TITLES = [('sit', 'Sit on it?', 'punch'), ('lead', 'Leader of the war', 'slide'), ('ringed', 'Fort surrounded', 'punch'), ('got', 'The stool stayed safe', 'punch')]
TARGET = 130
TEXT = [
 'A golden stool not even the king sits on. A British governor wanted to sit on it. Then?',
 'It is believed to hold the soul of the nation. To save it, a queen mother went to war.',
 'Could the British take that stool? This is Yaa Asantewaa, queen mother of Ejisu, in Ghana.',
 'Like India, Ghana was falling under British rule.',
 'The Asante kingdom lay deep in the rainforest. Its capital, Kumasi.',
 'The Golden Stool is the most sacred treasure of the Asante.',
 'Legend says a priest called it down from the sky, more than three centuries ago.',
 'The living, the dead, and the unborn, all their souls. So no one sits on it.',
 'Yaa Asantewaa was born around the eighteen forties. She was a farmer.',
 'Her brother, chief of Ejisu, made her queen mother.',
 'Asante queen mothers helped choose chiefs and make decisions.',
 'In eighteen ninety six, the British seized King Prempeh and sent him away.',
 'Without their king, people were uneasy. But the real storm was still to come.',
 'In March nineteen hundred, Governor Frederick Hodgson arrived in Kumasi.',
 'He called the chiefs and demanded the Golden Stool.',
 'He asked why it had not been brought for him to sit on.',
 'Silence. Not even their king sits on it. And a foreigner wanted to?',
 'That night the chiefs met in secret. Many were afraid, some wanted a deal.',
 "Then Yaa Asantewaa stood. It is said she declared, if the men won't fight, the women will.",
 'It is said she fired a gun to seal her decision.',
 'The chiefs chose her to lead the war. A woman, at the head of it all.',
 'The Golden Stool was hidden deep in the forest.',
 'British soldiers went searching, were surrounded, and fled to the fort.',
 "Now Kumasi's stone fort was ringed on every side. The governor himself was trapped inside.",
 'Asante fighters built log barricades and blocked the roads.',
 'Weeks passed, then months. Food ran low.',
 'After about three months, the governor, his wife and soldiers slipped out at night.',
 'Then a large British army came and relieved the fort. What would happen to the stool now?',
 'But Yaa Asantewaa did not stop. For months, the fighting went on in the forests.',
 'At last the chiefs gave in, one by one. She was captured. The Asante lost the war.',
 'With about fifteen others, she was sent to the Seychelles, far across the Indian Ocean.',
 'She died there in nineteen twenty one, far from home.',
 'In nineteen twenty four, Prempeh returned, and she was laid to rest at home with honour.',
 'But the Golden Stool? The British never got it. The Asante still keep it.',
 'In nineteen fifty seven, Ghana became free. Ten years after India.',
 'Today in Ghana, her name means courage.',
 'What is most sacred in your family or country? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
