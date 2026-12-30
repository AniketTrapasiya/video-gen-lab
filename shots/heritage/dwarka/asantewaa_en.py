"""English version of asantewaa.py: same pictures, English narration (Katha verse 06)."""
from asantewaa import LINES as _HI
LANG, PICS = 'en', 'asantewaa'
EP, TITLE, NEXT = 'Unsung Warriors', 'Yaa Asantewaa', 'For the next story: Follow'
HOOK = 'A golden stool\\NAnd a queen'
CTA = 'Follow for the next story'
ASK = 'What is most sacred to you?|Tell us in the comments'
CARDS = {}
TARGET = 130
TEXT = [
 'A golden stool no one sits on. Why did a nation go to war for it?',
 'This is Yaa Asantewaa, queen mother of Ejisu, in Ghana, West Africa.',
 'Like India, Ghana was falling under British rule. There too, a queen led the fight.',
 'The Asante kingdom lay deep in the rainforest. Its capital, Kumasi.',
 'Its most sacred treasure is the Golden Stool.',
 'Legend says a priest called it down from the sky, three centuries ago.',
 'It is believed to hold the soul of the nation.',
 'No one sits on it, not even the king.',
 'Yaa Asantewaa was born around the eighteen forties. She was a farmer.',
 'Her brother, chief of Ejisu, made her queen mother.',
 'Asante queen mothers helped choose chiefs and make decisions.',
 'In eighteen ninety six, the British seized King Prempeh and sent him away.',
 'Without their king, people were uneasy.',
 'In March nineteen hundred, Governor Frederick Hodgson arrived in Kumasi.',
 'He called the chiefs and demanded the Golden Stool.',
 'He asked why it had not been brought for him to sit on.',
 'Silence. Not even their king sits on it. And a foreigner wanted to?',
 'That night the chiefs met in secret. Some wanted a deal.',
 'Then Yaa Asantewaa stood. It is said she declared, if the men won\'t fight, the women will.',
 'It is said she fired a gun to seal her decision.',
 'The chiefs chose her to lead the war.',
 'The Golden Stool was hidden deep in the forest.',
 'British soldiers went searching, were surrounded, and fled to the fort.',
 'Kumasi\'s stone fort was ringed on every side.',
 'Asante fighters built log barricades and blocked the roads.',
 'Weeks passed, then months. Food ran low.',
 'After about three months, the governor and his wife slipped out at night.',
 'Then a large British army came and relieved the fort.',
 'But Yaa Asantewaa fought on in the forests for months.',
 'At last the chiefs gave in, one by one. She was captured.',
 'With about fifteen others, she was sent to the Seychelles, far across the Indian Ocean.',
 'She died there in nineteen twenty one, far from home.',
 'In nineteen twenty four, Prempeh returned, and she was laid to rest at home with honour.',
 'And the Golden Stool? The British never got it. The Asante still keep it.',
 'In nineteen fifty seven, Ghana became free. Ten years after India.',
 'Today in Ghana, her name means courage.',
 'What is most sacred in your family or country? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
