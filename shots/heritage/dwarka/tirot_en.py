"""English version of tirot.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = his people's freedom (line 1); question = why the salt, and will the promise hold (0, 1); head fake = the oath saves his life but not his freedom (23); re-hooks = lines 1, 9, 18, 22."""
import os, runpy
_HI = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'old-scripts', 'tirot-before-loop.py'))['LINES']   # 30 Dec: the Hindi story gained a line; the English text matches the line list before it
LANG, PICS = 'en', 'tirot'
EP, TITLE, NEXT = 'Full Story', 'Tirot Sing', 'Next story: The Flag of Dwarkadhish'
HOOK = 'Salt on a sword\\NAnd a promise'
CTA = 'Follow for the next story'
ASK = 'Should he have trusted the oath?|Tell us in the comments'
CARDS = {}
KEYS = {'taxed', 'refused', 'salt', 'sword', 'reward', 'promise', 'oath', 'trickery', 'freedom', 'road', 'council', 'Trust'}
TITLES = [('taxed', 'Trust broken', 'punch'), ('guns', 'Guns against arrows', 'punch'), ('oath', 'The salt oath', 'slide'), ('spared', 'But never free', 'punch')]
TARGET = 105
TEXT = [
 "Why did a British officer lick salt off a sword? The answer lies in this hill king's story.",
 "This was Tirot Sing, King of Nongkhlaw, in the Khasi hills of today's Meghalaya, in India's north east. Big decisions were made by a council.",
 "In eighteen twenty six, the British held the plains on both sides of the hills. Officer David Scott wanted a road through them.",
 "In return, Tirot Sing would get his ancestral lands in the plains on lease.",
 "The council was called. Five or six hundred warriors gathered with swords and bows.",
 "The debate went on and on. To hurry it, Scott sent bottles of liquor.",
 "The council sent the bottles back. They said, we will not drink before we decide.",
 "On the second day, at midnight, the road got a yes. For a year and a half, all went well.",
 "Then a government messenger, in a quarrel, threatened that the hills would be taxed too.",
 "Trust was broken. They feared British rule was coming along with the road.",
 "On April four, eighteen twenty nine, Nongkhlaw was attacked. Two British officers and many of their men were killed.",
 "Now the British army came, with guns. Against them stood arrows, swords and shields.",
 "So the Khasi warriors fought from the forest. A sudden attack, then gone into the mist.",
 "One cave is still called the cave of Tirot Sing.",
 "A big reward was put on his head. But many chiefs refused to hand him over.",
 "Almost four years went by. Villages were ruined, and his men grew tired.",
 "In talks, Tirot Sing demanded, give my country back, and leave the road.",
 "The British refused. The net grew tighter. Only one condition was left, spare the king's life.",
 "And here came that Khasi oath. Officer Inglis ate salt from the edge of a sword. A promise sealed.",
 "January thirteen, eighteen thirty three. Tirot Sing came in, with thirty archers.",
 "His minister explained, let people know the king was not caught, he came himself.",
 "That is what British papers say. But in Khasi folk tales, he was captured by trickery.",
 "His life was spared, but not his freedom. Far from the hills, in Dhaka, he was jailed for life.",
 "Later he was given a house, two servants, and sixty three rupees a month.",
 "It is said he was offered to be king again, under the British. He refused.",
 "On July seventeen, eighteen thirty five, he died in Dhaka. Every year on that day, Meghalaya has a holiday.",
 "If you were in that council, would you have said yes to the road? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ("His people's freedom hung on that promise. Would it be kept?", [(LINES[18][1][0][0], ''), (LINES[12][1][0][0], '')], 'tense', True))
