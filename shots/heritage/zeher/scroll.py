"""Poison Stories 12 (English, KathaVerse): infinite scroll. Long (~150 s written, sped to ~90 s).
Facts: Aza Raskin designed infinite scroll in 2006 (at Humanized) to make browsing smoother; later said he regretted how it is used; BBC 2018: he compared it to 'behavioural cocaine' sprinkled over the interface
and estimated it wastes the equivalent of about 200,000 human lifetimes every day; no natural stopping point; apps learned to keep people scrolling (autoplay, likes, notifications);
co-founded the Center for Humane Technology (with Tristan Harris), appeared in 'The Social Dilemma' (2020); people average ~2.5 hours a day on social media;
2023 US Surgeon General advisory on social media and youth mental health; Australia's ban on social media for under-16s took effect Dec 2025. No logos or app names on screen.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the viewer's own time (line 1) and young people's health (12); question = what did he see (1); head fake = the man who made it speaks against it (7); re-hooks = lines 1, 6, 11."""
LANG = 'en'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, modern day, single image, no text, no letters, no writing, no logo")
EP, TITLE, NEXT = 'Infinite Scroll', 'Poison Stories', 'More true stories soon'
HOOK = 'Its inventor\\Nregrets it'
CARDS = {}
KEYS = {'regretted', 'time', 'Time', 'stop', 'slot', 'cocaine', 'Anxiety', 'Depression', 'warning', 'banned'}
LOW = (0,)     # the face is low in the first picture
TITLES = [('gone', '1 hour. Gone.', 'punch'), ('thousand', '200,000 lifetimes a day', 'punch'), ('warning', "A doctor's warning", 'slide'), ('banned', 'Banned under 16', 'punch')]
CTA = 'Follow for more true stories'
ASK = 'How many hours did you scroll today?|Tell us in the comments'
MUSIC = 0     # score palette (../score.py), set so neighbours in the release order sound different
AZA = "young american software designer, 22 years old man, curly dark hair, hoodie, friendly smile"
P = {
 'hook':    ("solo, teenager lying in bed at 3 am lit only by a phone screen, the light forming the shape of a skull on the wall behind, dark bedroom, ominous", 6201),
 'thumb':   ("close-up of a thumb swiping up on a phone screen, the screen glowing with blurred colourful images, dark background, motion", 6202),
 'old':     ("solo, 2000s office worker clicking a computer mouse in front of a big old monitor, bored, office cubicle, warm light", 6203),
 'aza':     (f"solo, {AZA}, typing code on a laptop in a small startup office at night, excited, monitors glowing, upper body", 6204),
 'idea':    (f"solo, {AZA}, looking at his laptop screen with a proud smile, a light bulb shining above his head, cosy office", 6205),
 'world':   ("busy modern subway train full of people all staring down at their phones, blue screen glow on their faces, nobody talking", 6206),
 'casino':  ("a glowing casino slot machine made of a giant smartphone, coins and colourful lights, dark background, hypnotic", 6207),
 'night':   ("solo, young woman in bed under a blanket scrolling her phone, a clock on the nightstand showing late night, blue glow, tired eyes", 6208),
 'regret':  ("solo, the same designer now 35 years old, short curly dark hair, simple black shirt, sitting alone on a stage under a spotlight, sad thoughtful face, upper body", 6209),
 'cocaine': ("no humans, white glittering powder sprinkled over a glowing smartphone screen on a dark table, dramatic light, ominous", 6210),
 'hourglass':("no humans, a giant hourglass with sand pouring down, inside it tiny people scrolling phones, dark background, surreal", 6211),
 'family':  ("a family at a dinner table, all four looking at their phones instead of each other, food going cold, sad lighting", 6212),
 'teen':    ("solo, sad teenage girl sitting on her bedroom floor holding her phone, tears in her eyes, scattered pillows, evening light", 6213),
 'doctor':  ("solo, serious middle-aged doctor in a white coat speaking at a press conference podium with microphones, american flag behind", 6214),
 'beach':   ("teenagers laughing and playing football on a sunny australian beach, no phones in sight, bright, joyful", 6215),
 'end':     ("solo, a hand putting a phone face-down on a table next to a window with a beautiful sunrise outside, peaceful, hopeful", 6216),
}
LINES = [
 ('In two thousand six, a young designer invented something you probably used a hundred times today. Years later, he said he regretted how it is used.', [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ('What did he see? And what is at stake? Your time.', [('regret', ''), ('hourglass', '')], 'tense', True),
 ('Infinite scroll. You swipe, and there is always more.', [('thumb', ''), ('thumb+', 'shake')], 'mystery', False),
 ('Aza Raskin was a young designer. He thought, why make people click? Just load more, automatically.', [('aza', ''), ('aza+', '')], 'mystery', False),
 ('Social media apps loved it. No bottom meant no reason to stop.', [('world@.4', ''), ('world+', '')], 'tense', True),
 ('Add autoplay. Add likes. Add notifications. Every swipe could bring something new, like a slot machine.', [('casino', 'flash')], 'threat', True),
 ('One more video. One more post. Then you look up, and an hour is gone.', [('night', ''), ('night+', '')], 'tense', False),
 ('Then, the man who made it started speaking out about what it had become.', [('regret', '')], 'sad', False),
 ('He compared it to behavioural cocaine, sprinkled all over the interface.', [('cocaine', 'shake')], 'threat', True),
 ('He estimated that infinite scroll wastes about two hundred thousand human lifetimes, every single day.', [('hourglass', ''), ('hourglass+', '')], 'threat', True),
 ('Today, people spend about two and a half hours a day on social media, on average.', [('family@.5', '')], 'sad', False),
 ('Families at the same table, in different worlds.', [('family+', '')], 'sad', False),
 ('Doctors started worrying about young people. Anxiety. Depression. Poor sleep.', [('teen', ''), ('teen+', '')], 'sad', False),
 ('In twenty twenty three, America\'s top doctor issued a warning about social media and young people\'s mental health.', [('doctor', 'flash')], 'tense', True),
 ('Raskin went on to co-found a group trying to make technology more humane.', [('regret+', '')], 'rise', False),
 ('And in late twenty twenty five, Australia banned social media for children under sixteen.', [('beach@.5', 'sparkle')], 'rise', False),
 ('He wanted to save us a click. Instead, the world lost something much bigger. Our time.', [('end', 'glow')], 'rise', True),
]
TARGET = 90
