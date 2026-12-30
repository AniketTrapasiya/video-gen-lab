"""English version of kanaklata.py: same pictures, English narration (Katha verse 06)."""
from kanaklata import LINES as _HI
LANG, PICS = 'en', 'kanaklata'
EP, TITLE, NEXT = 'Unsung Warriors', 'Kanaklata Barua', 'For the next story: Follow'
HOOK = 'Seventeen, unarmed\\NFlag in hand'
CTA = 'Follow for the next story'
ASK = 'At seventeen, would you step forward?|Tell us in the comments'
CARDS = {}
TARGET = 130
TEXT = [
 'Guns ahead, a flag in her hands. Why did this seventeen year old keep walking?',
 'This is Kanaklata Barua of Gohpur, Assam. Few people know her name.',
 'Born December twenty second, nineteen twenty four, in Borangabari, on the Brahmaputra\'s north bank.',
 'Her mother died when she was five. At about thirteen, she lost her father too.',
 'She left school after class three to raise her younger siblings.',
 'But one word was echoing through every village. Freedom.',
 'August eighth, nineteen forty two. In Bombay, Quit India was declared.',
 'Gandhi said, do or die. By the next morning, the leaders were in jail.',
 'Now ordinary villagers carried the movement. Farmers, students, women.',
 'In Darrang district, young people formed a group called Mrityu Bahini.',
 'The army of death. But with no weapons, only a flag.',
 'Kanaklata joined. She was just seventeen.',
 'The plan was to raise the tricolour over Gohpur police station on September twentieth.',
 'A police station meant British power. A flag on it said, this land is ours.',
 'And that tricolour had no Ashoka wheel. In its middle was Gandhi\'s spinning wheel.',
 'It was decided. Kanaklata would lead the march, carrying the flag.',
 'September twentieth, nineteen forty two. People gathered from nearby villages.',
 'Young men, old men, women. Not one weapon among them.',
 'At the front, Kanaklata, the tricolour in both hands.',
 'They shouted, Quit India. The sound rolled across the fields.',
 'Armed police stood in front of the station.',
 'The officer warned them. Turn back, or we fire.',
 'People froze. Some stepped back. Who would go on?',
 'Kanaklata did not stop. She raised the flag and walked on.',
 'She knew what could happen. Still, she kept walking.',
 'Shots rang out. The flag slipped from her hands.',
 'But it never touched the ground. Mukunda Kakoti caught it.',
 'Another shot. Mukunda Kakoti also died that day.',
 'And Kanaklata, at seventeen, died there, a martyr.',
 'It is said another young man climbed the station that day and raised the tricolour.',
 'Five years later, India was free. Neither of them lived to see it.',
 'Today, statues of Kanaklata and Mukunda stand before Gohpur police station.',
 'Assam calls her Birbala, the brave girl. Schools and a park carry her name.',
 'A Coast Guard ship is named Kanaklata Barua. It still guards India\'s seas.',
 'When the flag left one hand, another caught it. Maybe that is freedom\'s real story.',
 'At seventeen, in that crowd, would you step forward? Tell us in the comments.',
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
