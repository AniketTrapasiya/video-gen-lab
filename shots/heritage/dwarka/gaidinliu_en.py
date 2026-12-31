"""English version of gaidinliu.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = her freedom at sixteen (lines 0, 1); question = why was an empire afraid of a girl, how long can she hold out (0, 1); head fake = the movement was thought finished, then she steps forward (8, real); re-hooks = lines 1, 8, 13, 22."""
from gaidinliu import LINES as _HI
LANG, PICS = 'en', 'gaidinliu'
EP, TITLE, NEXT = 'Full Story', 'Rani Gaidinliu', "Next story: Krishna's Last Day"
HOOK = 'A girl of sixteen\\NJailed for life'
CTA = 'Follow for the next story'
ASK = 'Why did the British fear her?|Tell us in the comments'
CARDS = {}
KEYS = {'captured', 'sixteen', 'hanged', 'prison', 'freed', 'hunt', 'tax', 'Rani', 'taxes', 'afraid', 'goddess', 'jail'}
TITLES = [('hanged', 'Her leader was hanged', 'punch'), ('hunt', 'The hunt begins', 'punch'), ('suddenly', 'Captured', 'punch'), ('fourteen', '14 years later', 'slide')]
TARGET = 105
TEXT = [
 "Why was the British government afraid of a sixteen year old girl? So afraid, they jailed her for life.",
 "This story is from the hills of Manipur, in India's north east. Gaidinliu was born there in nineteen fifteen, in the Rongmei Naga community.",
 "Her cousin Jadonang started the Heraka movement, to save the faith of their ancestors, and reform it.",
 "Jadonang had another dream. A Naga kingdom of their own, free from the British.",
 "At about thirteen, Gaidinliu joined this movement.",
 None,     # cut 25 Dec: setup line, viewers left here
 "In nineteen thirty one, the British arrested Jadonang for the murder of four traders. His supporters say the charge was false.",
 "On August twenty nine, he was hanged.",
 "The British thought the movement was over. But now Gaidinliu stepped forward, about sixteen years old.",
 "She told the people, do not pay taxes to the British government.",
 "Many villages stood with her. Some people saw a goddess in her.",
 "Now the government began the hunt. Soldiers of the Assam Rifles were sent into the hills.",
 "It was announced, any village that tells where she is will pay no tax for ten years.",
 "But she kept moving from village to village, in today's Assam, Nagaland and Manipur.",
 "In nineteen thirty two, her followers clashed twice with the Assam Rifles.",
 "In October she reached Pulomi village. There her followers were building a wooden fort.",
 "The fort was not finished. On October seventeen, the army arrived suddenly, and Gaidinliu was captured.",
 "In Imphal, the trial went on for about ten months. The charge, helping in murder. The sentence, life in prison.",
 "Guwahati, Shillong, Aizawl, Tura. The jails kept changing, and the years kept passing.",
 "In nineteen thirty seven, Jawaharlal Nehru met her in Shillong jail.",
 "Nehru called her the daughter of the hills, and gave her the name Rani.",
 "For her release, Nehru wrote a letter to a British member of parliament.",
 "The answer was no. If she was freed, there might be trouble again.",
 "About fourteen years later, at the time of independence, the prison door opened.",
 "But permission to return to her own village came only in nineteen fifty two.",
 "She kept fighting for her people's rights. In nineteen eighty two, she received the Padma Bhushan.",
 "She passed away in nineteen ninety three. Today a Coast Guard ship is named after her.",
 "At sixteen, would you have stood up to an empire like she did? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('She had no crown and no kingdom. Only the hills to hide in. So how long could she hold out?', [(LINES[11][1][0][0], ''), (LINES[12][1][0][0], '')], 'tense', True))
