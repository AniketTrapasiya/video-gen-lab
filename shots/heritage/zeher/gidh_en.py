"""Poison Stories 1 (English): the vultures. Same pictures as gidh (Hindi), English narration for KathaVerse06 / Ronin Reel. Facts as in gidh.py."""
from gidh import STYLE
LANG = 'en'
EP, TITLE, NEXT = 'The Vultures', 'Poison Stories', 'Next story: Poisoned Twice'
HOOK = 'One cheap drug\\N500,000 deaths'
CARDS = {}
CTA = 'Follow for more true stories'
P = {}
LINES = [
 ("One cheap painkiller... and about half a million people dead in India.", [('gidh/hook', 'flash')], 'hook', True),
 ("And the clue was hidden... in dying vultures.", [('gidh/eye', 'glow')], 'mystery', False),
 ("Whenever an animal died near an Indian village, a flock of vultures cleaned it up within hours.", [('gidh/flock', 'dust')], 'history', False),
 ("People called them bad luck.", [('gidh/shadow', '')], 'history', False),
 ("Then, in the nineteen nineties, a painkiller became very cheap. Diclofenac. Farmers started giving it to their sick cows.", [('gidh/cow', 'dust'), ('gidh/cow+', '')], 'mystery', False),
 ("But every vulture that fed on those cows... suffered kidney failure.", [('gidh/fall', 'shake')], 'threat', True),
 ("Within a few years, India's three main vulture species fell by more than ninety seven percent.", [('gidh/feather', 'dust')], 'sad', False),
 ("Now carcasses rotted in the open. The filth reached the water.", [('gidh/river', '')], 'tense', False),
 ("Stray dogs multiplied, and with them, rabies.", [('gidh/dogs', 'shake')], 'threat', True),
 ("Scientists did the math. In just five years, about half a million extra deaths.", [('gidh/hospital', '')], 'sad', True),
 ("In two thousand four, the drug's secret came out. In two thousand six, India banned it for animals.", [('gidh/lab', '')], 'tense', False),
 ("But the vultures still haven't fully come back.", [('gidh/last', 'dust')], 'sad', False),
 ("The bird we called a sign of death... was keeping us alive.", [('gidh/wings', 'glow')], 'rise', True),
]
