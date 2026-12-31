"""English version of d2.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = Krishna's whole clan (line 1); question = can the curse be stopped (0, 1); head fake = the iron is ground up, the danger seems over (18); re-hooks = lines 1, 12, 18, 20, 27."""
from d2 import LINES as _HI
LANG, PICS = 'en', 'd2'
EP, TITLE, NEXT = 'Story 4', 'Secrets of Dwarka', 'Next story: Jhalkari Bai'
HOOK = "A mother's curse\\Non Krishna"
CTA = 'Follow for the next story'
ASK = "Why didn't Krishna stop it?|Tell us in the comments"
CARDS = {}
KEYS = {'curses', 'iron', 'club', 'powder', 'pride', 'curse', 'grass', 'clan', 'cursed', 'danger', 'fish'}
TITLES = [('today', '36 years later', 'punch'), ('iron', 'An iron club', 'punch'), ('danger', 'Danger over?', 'slide'), ('sixth', 'The 36th year', 'punch')]
TARGET = 105
TEXT = [
 "Why did a mother curse Lord Krishna? And did the curse come true?",
 "A story from the Mahabharata. After an eighteen day war between cousins, the Kauravas and the Pandavas, only broken chariots were left on the field.",
 "Gandhari was the mother of the Kauravas. All her hundred sons were killed in this war. Not one came home.",
 "Before her stood Krishna, the lord of Dwarka, who had stood with the Pandavas.",
 "Gandhari asked, you could have stopped this war. Why did you not stop it?",
 "And she cursed him. Thirty six years from today, your clan too will fight itself and be destroyed.",
 "Krishna smiled softly. He said, yes. My clan will end only by fighting itself.",
 "Years passed. The golden city of Dwarka by the sea was full of joy.",
 "There lived Krishna's clan, the Yadavas. But now, pride was growing in them.",
 "One day, great sages came. Among them were Vishwamitra, Kanva and Narada.",
 "Some boys wanted to play a joke. They dressed Krishna's son Samba in women's clothes.",
 "And they asked the sages, she is going to be a mother. Tell us, what will she have?",
 "The sages understood everything. Their eyes turned red with insult.",
 "They said, this one will give birth to an iron club, and that club will destroy your whole clan.",
 "As the story goes, an iron club really came out. The boys shook with fear.",
 "Now this clan carried two curses. One from a mother, and one from the sages.",
 "King Ugrasena had the club ground into powder, and thrown into the sea.",
 "The danger seemed over. But the waves carried the powder back to the shore.",
 "The Bhagavata Purana says, from that powder, tall sharp grass grew along the shore.",
 "And one piece of iron that would not grind was swallowed by a fish. Remember this.",
 "Then the thirty sixth year came. Strange bad omens appeared in the sky.",
 "Krishna remembered Gandhari's words. He took everyone on a pilgrimage to the shore at Prabhasa.",
 "There the Yadavas drank wine. Old talk of the war turned into a fight.",
 "In anger, they pulled up that same grass. The story says every blade became an iron club.",
 "In their rage, they did not know their own people. Almost every Yadava warrior was wiped out.",
 "The mother's curse and the sages' curse came true on the very same day.",
 "But the piece of iron the fish swallowed, who was it meant for?",
 "What do you think? Why did Krishna not stop the curse? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('If it did, his whole clan would be destroyed. Could even Krishna stop it?', [(LINES[5][1][0][0], ''), (LINES[24][1][0][0], '')], 'tense', True))
