"""English version of pavankhind/p1.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the king's life (line 1); question = who will stay behind (1), can he hold (17); head fake = the enemy thinks Shivaji is caught (11); re-hooks = lines 1, 5, 12, 14."""
import importlib.util, pathlib, sys
_d = pathlib.Path(__file__).resolve().parent.parent / 'pavankhind'; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location('_hi_p1', _d / 'p1.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); _HI = _m.LINES
LANG, PICS = 'en', 'p1'
EP, TITLE, NEXT = 'Part 1', 'Unsung Warriors: Pavankhind', 'Part 2: Three Cannons'
HOOK = '300 warriors\\NThousands of foes'
CTA = 'What happened next? Follow'
ASK = 'Would you have stayed with Baji?|Tell us in the comments'
CARDS = {}
KEYS = {'barber', 'hunger', 'trapped', 'pass', 'hold', 'truth', 'caught', 'killed', 'cannons', 'second', 'promise'}
TITLES = [('hunger', 'No way out', 'slide'), ('second', 'A second Shivaji', 'punch'), ('truth', 'The truth came out', 'punch'), ('narrow', 'One narrow pass', 'slide')]
TARGET = 90
TEXT = [
 "Three hundred warriors. Thousands of enemies ahead. And one promise... until the cannons fire, no one gets through.",
 None,     # cut 25 Dec: setup line, viewers left here
 None,     # cut 25 Dec: setup line, viewers left here
 "Sixteen sixty. Shivaji Maharaj, the great Maratha king, was trapped in Panhala fort by the huge army of Siddi Jauhar, a Bijapur general.",
 "Months went by. There was rain, there was hunger, and there was no way out.",
 "Then a plan was made. In the dark of night, Maharaj would escape to Vishalgad. Sixty kilometres away.",
 "But to fool the enemy, they needed a second Shivaji.",
 "Then Shiva Kashid stepped forward. A barber. Whose face looked very much like Maharaj.",
 "Shiva knew if he was caught, he would not survive. Still, he put on Maharaj's clothes.",
 "Midnight. Pouring rain. Two palanquins left the fort.",
 "In one was the real Maharaj, with six hundred warriors who ran down the forest path.",
 "In the other was Shiva Kashid. On purpose, right in the enemy's path.",
 "The enemy surrounded the palanquin. They thought Shivaji was caught.",
 "When the truth came out, Shiva Kashid was killed. But by then, Maharaj was far ahead.",
 "In anger, Siddi Masud set off in pursuit with thousands of soldiers.",
 "Morning began to break. Vishalgad was still far away. And the enemy was getting closer.",
 "Ahead was a narrow mountain pass, called Ghodkhind.",
 "Then Baji Prabhu Deshpande said... Maharaj, you go ahead. I will hold this pass.",
 "Until three cannons fire from Vishalgad, Baji will not fall. Do you think he can hold? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec)
LINES.insert(1, ('If that pass fell, their king would be caught. So who would stay behind and hold it?', [(LINES[14][1][0][0], ''), (LINES[15][1][0][0], '')], 'tense', True))
