"""English version of d5.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a hungry family and a poor friend's shame (lines 1, 4, 9); question = will Krishna remember him (1, 9); head fake = he goes home with nothing, and the hut is gone (20-22); re-hooks = lines 1, 9, 16, 22."""
from d5 import LINES as _HI
LANG, PICS = 'en', 'd5'
EP, TITLE, NEXT = 'Story 5', 'Secrets of Dwarka', 'Next story: Matangini Hazra'
HOOK = 'A fistful of rice\\NA golden palace'
CTA = 'Follow for the next story'
ASK = 'Who is your Krishna-like friend?|Tell us in the comments'
CARDS = {}
KEYS = {'nothing', 'poor', 'friend', 'palace', 'empty', 'Sudama', 'rice', 'fistful', 'gone', 'hugged'}
TITLES = [('poor', 'One rich, one poor', 'slide'), ('handfuls', '4 handfuls of rice', 'slide'), ('gone', 'The hut was gone!', 'punch')]
TARGET = 105
TEXT = [
 "How did one fistful of rice change Sudama's fate? When he never asked for anything?",
 "This story is from the Bhagavata Purana. As boys, Krishna and Sudama studied in the same ashram.",
 "One day in the forest, a fierce storm caught them. In the dark, they held each other's hands tight.",
 "When they grew up, Krishna became lord of golden Dwarka. And Sudama was so poor, there was nothing to eat at home.",
 "His wife said, Krishna is your friend. Go and meet him once.",
 "Sudama did not want money. But he longed to see his friend.",
 "But how could he go empty handed? His wife borrowed four handfuls of flattened rice from the neighbours.",
 "She tied it in a torn cloth, and Sudama set off for Dwarka.",
 "All the way he wondered, will they even let me meet Krishna?",
 "It is believed they met at Bet Dwarka. An island near Okha, in Gujarat.",
 "Past the guards, Sudama reached the palace. And there stood Krishna.",
 "Krishna jumped up and hugged him. Tears flowed from his eyes.",
 "Then with his own hands, he washed Sudama's tired feet.",
 "Queen Rukmini began to fan him. The palace was stunned. Who is this poor guest?",
 "The two talked for a long time. The same ashram, the same forest, the same rain.",
 "Then Krishna asked, what did you bring for me?",
 "Sudama bowed his head in shame. How could he show plain rice in a golden palace?",
 "But Krishna pulled the bundle away. And lovingly ate one fistful of the rice.",
 "When he picked up a second fistful, Rukmini held his hand. She said, enough, this is plenty.",
 "In the morning, Sudama left for home. He asked for nothing, and Krishna said nothing.",
 "His hands were empty, but he was happy. His friend had hugged him.",
 "But when he reached home, the hut was gone. In its place stood a shining palace.",
 "Out came his wife, dressed in jewels.",
 "Now Sudama understood. What he never asked for, his friend had quietly given.",
 "The Bhagavata says, even in the palace, Sudama lived simply, and never forgot Krishna.",
 "Today Bet Dwarka has a temple of Krishna. In Sudama's memory, devotees offer rice here.",
 "People once came here by boat. In twenty twenty four, a bridge was built over the sea.",
 "Do you have a friend who understands everything without a word? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('His family had nothing to eat. And his old friend now lived in a golden palace. Would Krishna even remember him?', [(LINES[3][1][0][0], ''), (LINES[10][1][0][0], '')], 'tense', True))
