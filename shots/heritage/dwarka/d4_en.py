"""English version of d4.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = husband and wife parted (line 1); question = can Krishna undo it (1); head fake = the holy river comes for her (10); re-hooks = lines 1, 11, 16. Told as the Purana and local belief tell it."""
from d4 import LINES as _HI
LANG, PICS = 'en', 'd4'
EP, TITLE, NEXT = 'Story 3', 'Secrets of Dwarka', 'Next story: Curse of Dwarka'
HOOK = 'Why is Rukmini\\Nfar from Krishna?'
CTA = 'Follow for the next story'
ASK = "Was it Rukmini's fault?|Tell us in the comments"
CARDS = {}
KEYS = {'water', 'curse', 'condition', 'anger', 'thirsty', 'apart', 'fire', 'promised', 'twice', 'sorry'}
TITLES = [('condition', 'One condition', 'slide'), ('Ganga', 'A river burst out', 'slide'), ('blazed', 'The curse', 'punch'), ('twice', 'Twice every day', 'slide')]
TARGET = 105
TEXT = [
 "Why is Rukmini's temple far from Krishna? Legend says, because of one sip of water. How?",
 "In Dwarka, in Gujarat, stands Krishna's great temple. But the temple of his chief queen, Rukmini, is about two kilometres away, outside the town.",
 "The Skanda Purana tells the story. Durvasa, a sage famous for his anger, was staying near Dwarka.",
 "Krishna and Rukmini rode out in a chariot to invite him.",
 "Durvasa set a condition. Unhitch the horses. You two will pull this chariot yourselves.",
 "It is said Krishna agreed at once. Both lifted the chariot pole onto their shoulders.",
 "The sage sat in the chariot and said, go, go! The gods showered flowers from the sky.",
 "On the way, pulling the heavy chariot, Rukmini grew tired and thirsty.",
 "It is said she asked Krishna for water, and asked to go home.",
 "Krishna pressed the ground with his foot. And the Ganga, the holy river, burst out of the earth, clear and cool. It felt like a blessing.",
 "Rukmini drank. But she was tied to the chariot, and she did not ask the sage first.",
 "It is said Durvasa blazed up like fire. You drank without asking, he said. So you will live apart from Krishna.",
 "The sage stepped down and sat on the ground. Rukmini wept. How will I live without you?",
 "It is said Krishna promised, I will come to your home twice every day.",
 "And he said, whoever sees me but not you will get only half the reward of the pilgrimage.",
 "It is said a forest full of fruit grew there, Rukmini's forest. But by another curse, its fruit and water turned bad.",
 "In the end, Durvasa was sorry. But Krishna said, a sage's word must not prove false.",
 "And he told Rukmini, we can never truly be apart.",
 "Local belief says Rukmini did penance here for twelve years. The Purana does not give this number.",
 "Today a tall stone temple with a high spire stands here. It is believed to be from about the twelfth century.",
 "Its lower walls are carved with rows of elephants and people. The Archaeological Survey of India looks after it.",
 "Inside is a four armed idol of Rukmini, holding a conch, a discus, a mace and a lotus.",
 "The main offering here is water. Devotees give drinking water as their gift.",
 "A gazetteer from eighteen eighty four says the water of Dwarka, by the sea, is salty.",
 "It is believed that without seeing Rukmini, a pilgrimage to Dwarka is not complete.",
 "What do you think? Was Durvasa's curse fair, or far too harsh?",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI)]
LINES.insert(1, ('One sip. One angry sage. And a queen told to live apart from the one she loved. Could Krishna undo it?', [(LINES[9][1][0][0], ''), (LINES[11][1][0][0], '')], 'tense', True))
