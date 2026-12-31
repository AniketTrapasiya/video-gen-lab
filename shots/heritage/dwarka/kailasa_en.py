"""English version of kailasa.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the fasting queen's life (line 1, legend); question = how was it built without joining a stone, and in time (0, 1); head fake = it was started from the top (12); re-hooks = lines 1, 10, 12, 17."""
import os, runpy
_HI = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'old-scripts', 'kailasa-before-loop.py'))['LINES']   # 30 Dec: the Hindi story gained a line; the English text matches the line list before it
LANG, PICS = 'en', 'kailasa'
EP, TITLE, NEXT = 'Full Story', 'Kailasa Temple, Ellora', "Next story: Sudama's Rice"
HOOK = 'One single rock\\NOne whole temple'
CTA = 'Follow for the next story'
ASK = 'Could anyone build this today?|Tell us in the comments'
CARDS = {}
KEYS = {'wrong', 'temple', 'mountain', 'tower', 'top', 'vow', 'stone', 'hungry', 'rock', 'queen', 'legend'}
TITLES = [('vow', "The queen's vow", 'slide'), ('top', 'Start from the top!', 'punch'), ('wrong', 'One wrong strike', 'punch'), ('tons', '200,000 tons', 'slide')]
TARGET = 105
TEXT = [
 "How was this temple built without joining a single stone? No bricks. No mortar.",
 "This is the Kailasa temple, among the Ellora caves in Maharashtra, India.",
 "There are Buddhist, Hindu and Jain caves here. But step into cave sixteen, and a whole temple stands under the open sky.",
 "Its tower rises about thirty two metres above the courtyard. That is about ten floors.",
 "This story is about twelve hundred and fifty years old. The Rashtrakuta kings ruled here then.",
 "An old Marathi legend says a king fell very sick.",
 "The queen made a vow to Shiva. If the king gets well, I will build a temple.",
 "And until I see its tower, I will not eat.",
 "Legend says the king got well. But the builders said, a temple will take months.",
 "The tower is always built last. How would the hungry queen survive till then?",
 "Then a sculptor named Kokasa said, the queen will see the tower in one week.",
 "But how? He did not start from the bottom. He started from the top.",
 "In the legend, the tower was carved first, on the hilltop. And the queen could eat again.",
 "That is a legend. But scholars also believe the temple was cut from the top down.",
 "First, three deep trenches were cut into the hill. In the middle stood one giant rock.",
 "Then with chisels and hammers, the tower, roof, pillars and statues came out of that one rock.",
 "Imagine it. One wrong strike, and a broken piece can never be joined back.",
 "About two hundred thousand tons of stone were removed, by one estimate. Nobody knows exactly.",
 "How long did it take? One archaeologist worked out two hundred fifty workers, about five and a half years.",
 "The builder's name is not written on the temple. But a copper plate from Baroda names King Krishna Raja.",
 "Scholars believe it describes this very temple. It says even the gods were amazed to see it.",
 "And the sculptor himself cried out, how did I ever make this?",
 "Below runs a line of stone elephants, as if the whole temple rests on their backs.",
 "In one place, Ravana is shaking Mount Kailash. And above him, Shiva sits calmly.",
 "It is believed it was once coated in white plaster, like snowy Mount Kailash.",
 "Today Ellora is a World Heritage Site. And the temple is still part of the same hill.",
 "What seems harder to you, cutting a mountain, or thinking upside down? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('And in the legend, a queen could starve before its tower was ready. So how did they do it?', [(LINES[9][1][0][0], ''), (LINES[14][1][0][0], '')], 'tense', True))
