"""द्वारका के रहस्य: द्वारका के श्राप (गांधारी का श्राप, ऋषियों का श्राप और लोहे का मूसल). Same LINES/P format as d4.py. The answer to the last piece of iron is in d8.py.
Sources: Mahabharata, tr. K. M. Ganguli: Stri Parva 25 (Gandhari's curse, 'the thirty-sixth year', Krishna's faint smile and reply), Mausala Parva 1-4 (the sages, Samba, the bolt, the powder in the sea,
Prabhasa, the wine, the quarrel, the eraka grass); Bhagavata Purana 11.1 and 11.30 (tr. BBT); Vishnu Purana 5.37 (tr. Wilson).
Told as scripture ('कथा के अनुसार', 'भागवत पुराण में'): everything. Spoken words are short paraphrases of the translations. Only sages named in all three texts are named.
The powder growing into reeds and the piece swallowed by a fish come from the Bhagavata and Vishnu Purana; the Mausala Parva only says the powder was thrown into the sea.
Left out because the texts differ or it is not needed: where the prank happened (Dwarka in the Mahabharata, Pindaraka in the Puranas), who told the king, Krishna himself taking up the grass,
the deaths of Satyaki, Kritavarma and Pradyumna by name, the death penalty for making wine, any number of dead or calendar date, 'no one survived' (women, children, old people and Vajra did),
Balarama's and Krishna's departure and the sinking (d8, d3).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = Krishna's whole clan, 36 years (line 5); question = will the curse come true (lines 0, 6); head fake = the iron is ground up, danger seems over (17);
re-hooks = lines 6, 11, 17, 19, 26."""
from cast_d import KRISHNA, DWARKA
EP, TITLE, NEXT = 'कहानी 4', 'द्वारका के रहस्य', 'अगली कहानी: झलकारी बाई'
HOOK = 'एक माँ का श्राप\\Nकृष्ण को'
CARDS = {}
KEYS = {'श्राप', 'छत्तीसवें', 'छत्तीसवाँ', 'छत्तीस', 'मूसल', 'घमंड', 'ख़तरा', 'घास', 'लोहे', 'मछली'}
TITLES = [('छत्तीसवें', '36 साल बाद', 'punch'), ('मूसल', 'लोहे का मूसल', 'punch'), ('ख़तरा', 'ख़तरा टल गया?', 'slide'), ('छत्तीसवाँ', '36वाँ साल', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'कृष्ण ने श्राप क्यों माना?|कमेंट में बताइए'
MUSIC = 4     # score palette (../score.py), set so neighbours in the release order sound different
TARGET = 105
GANDHARI = "queen gandhari, old indian woman, brown skin, long grey hair, plain white saree over her head, a black cloth tied over her eyes"
SAGE = "old indian sage, adult man, brown skin, long white beard, white hair in a top knot, saffron robe, rudraksha beads"
PRINCE = "young adult indian man, brown skin, thin black moustache, short black hair, gold earrings, bare chest, orange silk dhoti"
P = {
 'hook':    ("solo, queen gandhari, old indian woman, brown skin, long grey hair, plain white saree over her head, a black cloth tied over her eyes, tears on her cheeks, mouth open shouting in grief, one arm raised, wind, dark red stormy sky, full frame, long white saree filling the lower part, dramatic low light", 5241),
 'armies':  ("two huge ancient indian armies standing face to face on a dusty plain, close rows of war elephants, chariots, spears and flags on both sides, sunrise, view from above, epic, crowded", 5242),
 'field':   ("an empty battlefield at dusk after a war, broken wooden chariot wheels, fallen torn flags, thin smoke, red sky, silent, no humans", 5203),
 'blind':   (f"solo, {GANDHARI}, sitting on a carved wooden throne in a dim palace hall, hands folded in her lap, dignified, oil lamp light", 5204),
 'lamps':   ("many rows of small clay oil lamps on a dark stone floor, most of them gone out with thin smoke rising, only one still burning, night, no humans", 5205),
 'grief':   (f"solo, {GANDHARI}, kneeling on the ground beside a broken chariot wheel, head bowed, both hands on the earth, dusk", 5206),
 'krishna': (f"solo, {KRISHNA}, standing on a dusty plain at dusk, head slightly bowed with respect, sad calm eyes, waist-up", 5207),
 'ask':     ("solo, queen gandhari, old indian woman, brown skin, long grey hair, plain white saree over her head, a black cloth tied over her eyes, pointing one finger forward, accusing, dusk battlefield behind, waist-up", 5248),
 'curse':   (f"solo, {GANDHARI}, low angle, arm raised to the stormy red sky, white saree blowing in the wind, lightning behind her", 5209),
 'smile':   (f"solo, {KRISHNA}, extreme close-up face, faint sad smile, eyes half closed, soft golden light, dark background", 5210),
 'city':    (f"wide view of {DWARKA}, sunny morning, small wooden ships in the harbour, no humans", 5211),
 'proud':   ("three young adult indian men with black moustaches, bare chests, silk dhotis and gold jewellery, laughing loudly with arms crossed in a golden palace courtyard, arrogant", 5212),
 'sages':   (f"three men, each an {SAGE}, walking with wooden staffs through a palace garden gate, morning light, calm", 5213),
 'samba':   ("solo, young adult indian prince, man, thin black moustache, dressed in a full red saree with a full blouse and a red veil over his head as a disguise, fully covered, trying not to laugh, palace garden", 5254),
 'joke':    (f"solo, {PRINCE}, folded hands, mocking grin, bowing in a palace garden, waist-up, sunny", 5215),
 'angry':   (f"solo, {SAGE}, close-up face, furious wide eyes, frowning, orange glow on his face, dark background", 5216),
 'pestle':  ("one heavy thick dark iron rod standing upright on a palace garden floor, glowing dull red, smoke around it, ominous, no humans", 5217),
 'afraid':  ("solo, young adult indian prince, man, thin black moustache, gold necklace, orange silk dhoti and shawl, stepping back in fear, wide scared eyes, dark palace garden, dim red light from below", 5258),
 'grind':   ("two strong adult indian workmen with moustaches, white turbans and dhotis, grinding dark metal on a big round stone, sparks flying, sea shore, cloudy sky", 5219),
 'throw':   ("solo, an adult indian workman with a moustache, white turban and dhoti, seen from behind, throwing dark powder from a basket into sea waves, grey sky", 5220),
 'wave':    ("a sea wave washing dark glittering iron powder onto wet sand, close-up of the shore, evening light, no humans", 5221),
 'reeds':   ("tall sharp blade-like green reeds growing thickly along a sea shore, dark clouds, strong wind, ominous, no humans", 5222),
 'fish':    ("one big silver fish swimming deep underwater with its mouth open, a small black sharp stone-like shard sinking in front of it, blue sea, sun rays, no humans", 5263),
 'omen':    ("a dark sky over ancient indian golden domes, a dim sun with a ring around it, black birds circling, dust storm, no humans", 5224),
 'journey': ("a long line of horse chariots and people in ancient indian dress travelling along a sea shore, seen from far away, golden evening, banners", 5225),
 'quarrel': ("two muscular adult indian warriors, men, short black hair, thick black moustaches, broad bare chests, gold armlets, dhotis, shouting angrily at each other, fists raised, sea shore at dusk, torch light", 5266),
 'fight':   ("dark silhouettes of ancient indian men fighting each other with long grass reeds on a sea shore, dust clouds, red sunset, crowded, wide shot, no blood", 5267),
}
LINES = [
 ("एक माँ ने, भगवान कृष्ण को श्राप क्यों दिया? और क्या वो सच हुआ?", [('hook', 'flash'), ('krishna@.5,.3+', ''), ('hook@.5,.55+', '')], 'hook', True),
 ("महाभारत की कथा है। कौरव और पांडवों के अठारह दिन के युद्ध के बाद, मैदान में सिर्फ़ टूटे रथ बचे।", [('armies', 'dust'), ('field', 'dust'), ('field+', 'hush')], 'history', False),
 ("कौरवों की माँ गांधारी के, सौ बेटे इस युद्ध में मारे गए। एक भी घर नहीं लौटा।", [('blind', ''), ('blind@.5,.3+', ''), ('lamps', 'hush'), ('grief', '')], 'sad', False),
 ("उनके सामने खड़े थे श्रीकृष्ण, द्वारका के स्वामी, जो पांडवों के साथ थे।", [('krishna', ''), ('krishna+', '')], 'tense', False),
 ("गांधारी ने पूछा, आप ये युद्ध रोक सकते थे। फिर रोका क्यों नहीं?", [('ask', ''), ('ask+', '')], 'tense', False),
 ("और श्राप दिया, आज से छत्तीसवें साल, आपका कुल भी, आपस में लड़कर मिट जाएगा।", [('curse', 'flash'), ('curse+', 'flash'), ('hook+', '')], 'threat', True),
 ("श्रीकृष्ण हल्का सा मुस्कुराए। बोले, मेरा कुल आपस में ही लड़कर मिटेगा। तो क्या ये श्राप टल सकता था?", [('smile', 'glow'), ('smile+', 'glow'), ('krishna@.5,.25', '')], 'mystery', False),
 ("साल बीतते गए। समुद्र किनारे सोने की द्वारका, सुख से भरी थी।", [('city', 'sparkle'), ('city+', '')], 'warm', False),
 ("वहाँ रहता था श्रीकृष्ण का कुल, यादव। पर अब उनमें, घमंड बढ़ने लगा था।", [('city@.5,.6+', ''), ('proud', ''), ('proud+', '')], 'tense', False),
 ("एक दिन, बड़े बड़े ऋषि आए। उनमें थे विश्वामित्र, कण्व और नारद।", [('sages', ''), ('sages+', '')], 'mystery', False),
 ("कुछ लड़कों को मज़ाक़ सूझा। उन्होंने श्रीकृष्ण के बेटे सांब को, औरत के कपड़े पहना दिए।", [('samba', ''), ('samba@.5,.3+', '')], 'tense', False),
 ("और ऋषियों से पूछा, ये माँ बनने वाली है। बताइए, इसे क्या होगा?", [('joke', ''), ('joke+', '')], 'tense', False),
 ("ऋषि सब समझ गए। अपमान से, उनकी आँखें लाल हो गईं।", [('angry', 'flash'), ('angry+', '')], 'threat', True),
 ("उन्होंने कहा, इससे लोहे का मूसल निकलेगा, और वही तुम्हारे कुल को मिटा देगा।", [('angry@.5,.3', ''), ('pestle', 'flash')], 'threat', False),
 ("कथा के अनुसार, सच में लोहे का मूसल निकला। लड़के डर से काँप गए।", [('pestle+', 'glow'), ('afraid', '')], 'threat', True),
 ("अब इस कुल पर दो श्राप थे। एक माँ का, और एक ऋषियों का।", [('curse@.5,.35+', ''), ('angry@.5,.4+', '')], 'mystery', False),
 ("राजा उग्रसेन ने मूसल को पिसवाकर चूरा करवाया, और समुद्र में फिंकवा दिया।", [('grind', 'dust'), ('throw', '')], 'tense', False),
 ("लगा, ख़तरा टल गया। पर लहरें वो चूरा, किनारे पर वापस ले आईं।", [('throw+', ''), ('wave', '')], 'mystery', False),
 ("भागवत पुराण में लिखा है, उसी चूरे से किनारे पर, लंबी और तेज़ घास उग आई।", [('reeds', ''), ('reeds+', '')], 'mystery', True),
 ("और लोहे का एक टुकड़ा, जो पिसा नहीं था, एक मछली निगल गई। इसे याद रखिए।", [('fish', ''), ('fish+', 'glow')], 'mystery', False),
 ("फिर छत्तीसवाँ साल आया। आसमान में, अजीब अपशकुन दिखने लगे।", [('omen', 'dust'), ('omen+', '')], 'threat', False),
 ("श्रीकृष्ण को गांधारी की बात याद आई। वो सबको तीर्थ के लिए, प्रभास तट ले गए।", [('smile@.5,.4+', ''), ('journey', ''), ('journey+', 'dust')], 'history', False),
 ("वहाँ यादवों ने शराब पी। युद्ध की पुरानी बातों पर, झगड़ा शुरू हो गया।", [('quarrel', ''), ('quarrel+', ''), ('quarrel@.5,.3', '')], 'tense', False),
 ("ग़ुस्से में उन्होंने, वही घास उखाड़ी। कथा कहती है, हर तिनका, लोहे का मूसल बन गया।", [('reeds@.5,.6+', 'flash'), ('fight', 'dust'), ('pestle@.5,.5+', 'flash')], 'threat', True),
 ("अपनों ने अपनों को नहीं पहचाना। यादवों के लगभग सारे योद्धा मिट गए।", [('fight+', 'dust'), ('fight@.5,.4', ''), ('lamps+', 'hush')], 'sad', False),
 ("माँ का श्राप, और ऋषियों का श्राप, एक ही दिन सच हो गए।", [('grief+', ''), ('reeds@.5,.4', 'hush')], 'sad', True),
 ("पर मछली ने जो लोहे का टुकड़ा निगला था, वो किसके लिए था?", [('fish@.5,.5+', 'glow'), ('fish', ''), ('wave+', '')], 'mystery', True),
 ("आपको क्या लगता है, श्रीकृष्ण ने श्राप को रोका क्यों नहीं? कमेंट में बताइए।", [('smile+', 'glow'), ('hook', 'glow')], 'end', False),
]
