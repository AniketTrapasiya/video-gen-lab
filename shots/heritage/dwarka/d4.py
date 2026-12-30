"""द्वारका के रहस्य: रुक्मिणी का श्राप (रुक्मिणी देवी मंदिर, द्वारका). Same LINES/P format as d1.py.
Sources: Skanda Purana, Prabhasa Khanda, Dvaraka Mahatmya ch. 2-3 (Sanskrit, Wikisource); Gazetteer of the Bombay Presidency vol. VIII (1884);
K. F. Sompura, Structural Temples of Gujarat (1968); ASI list of protected monuments; Gujarat Tourism; Incredible India; Utsav portal; Outlook; Wikipedia.
Hedged with 'कहते हैं' / 'मान्यता है': the whole Durvasa story (invitation, the chariot pulled by Krishna and Rukmini, the Ganga from the ground,
the curse, Krishna's promise of two visits a day and the half fruit of the yatra, Rukmini's grove and the second curse, Durvasa's regret),
the twelve years of penance (local belief, said to be absent from the Purana), the temple's age ('माना जाता है, करीब बारहवीं सदी'), the yatra being incomplete without her.
Left out because disputed: where Durvasa stayed (Gomati bank or Pindara), the right toe, a term of the curse as scripture, the curse on all Dwarka's water,
the 2,500-year age, any builder, the wedding procession and its date, the Durvasa shrine inside Dwarkadhish, 'older than Dwarkadhish', the Mahabharata version."""
from cast_d import KRISHNA
EP, TITLE, NEXT = 'कहानी 3', 'द्वारका के रहस्य', 'अगली कहानी: द्वारका का श्राप'
HOOK = 'कृष्ण से दूर\\Nरुक्मिणी क्यों?'
CARDS = {}
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'क्या रुक्मिणी की ग़लती थी?|कमेंट में बताइए'
TARGET = 105
RUKMINI = "queen rukmini, adult indian woman, long black braid, red and gold silk saree, small gold crown, gold necklaces, gentle face"
DURVASA = "sage durvasa, very tall thin old ascetic, long grey beard, matted hair in a top knot, weathered olive skin, ragged saffron cloth, wooden staff, stern face"
TEMPLE = "a small old hindu temple of honey-coloured sandstone, tall curving carved shikhara spire with a saffron triangular flag, a low pale domed hall beside it, on a plain raised stone platform"
P = {
 'hook':       (f"solo, {RUKMINI}, close-up face high in the frame, a tear on her cheek, sad eyes looking far away, a tiny distant temple spire with a flag far behind her, sunset sky, plain empty sand in the lower half", 5601),
 'dwarkadhish': ("a towering five-storey ancient hindu stone temple with a very tall carved shikhara spire and a huge triangular flag, on the bank of a creek, wide stone steps going down to the water, pilgrims on the steps, morning light, low angle", 5602),
 'temple':     (f"{TEMPLE}, standing alone on flat treeless sandy ground under a big open sky, a creek with white birds at one side, evening light, wide shot, no humans", 5603),
 'scroll':     ("an old bundle of blank palm leaves tied with a red thread lying open on a low carved wooden stand, a burning oil lamp beside it, dark stone temple room, warm light, close-up, no humans", 5604),
 'durvasa':    (f"solo, {DURVASA}, sitting cross-legged in meditation on a sea shore, a glowing aura of heat around him, waves behind, noon light", 5605),
 'ride':       ("a golden horse chariot with two white horses racing along a sandy sea shore, a blue-skinned prince in yellow and a brown-skinned queen in a red saree sitting in it, seen small from far away, side view, morning light, dust", 5646),
 'face':       (f"solo, {DURVASA}, close-up face, burning stern eyes, one hand raised with a pointing finger, harsh side light", 5607),
 'horses':     ("two white horses standing free without harness beside an empty golden royal chariot, its long wooden pole resting on the sand, sea shore, morning, no humans", 5608),
 'pull':       (f"{KRISHNA} and {RUKMINI} walking side by side towards the viewer, pulling a golden chariot, its wooden yoke pole resting on their shoulders, dusty road, calm faces, low angle", 5609),
 'flowers':    ("hundreds of pink and yellow flower petals falling from a bright golden sky, sun rays through clouds, view from below, no humans", 5650),
 'tired':      (f"solo, {RUKMINI}, close-up face, very tired, a loose strand of hair, dry lips, half closed eyes, sweat on her forehead, a wooden pole on her shoulder, harsh noon sun, dusty road", 5611),
 'ask':        ("solo, queen rukmini, adult indian woman, light brown skin, black braided hair, red silk saree with gold border, full blouse, gold jewellery, small gold crown, dry lips, tired pleading eyes, one hand on her throat, dusty hot road, bright sun, waist-up", 5652),
 'foot':       ("extreme close-up of a dark blue foot with a gold anklet pressing down on dry cracked earth, a jet of clear sparkling water bursting up from the ground beside it, water drops, sunlight, no face", 5613),
 'drink':      (f"solo, {RUKMINI}, kneeling, drinking clear water from her cupped hands, a wooden pole still on her shoulder, a small spring of water rising from dry ground in front of her, relief on her face", 5614),
 'anger':      (f"solo, {DURVASA}, standing up in anger on a golden chariot, eyes glowing red, beard blowing in the wind, one arm stretched out pointing down, orange fire-like aura, dusk sky, low angle", 5615),
 'curse':      (f"{DURVASA}, sitting on bare ground, one hand raised, and {RUKMINI}, standing in front of him with both hands over her face, crying, dusty plain, evening", 5616),
 'vow':        (f"solo, {KRISHNA}, close-up, one hand raised in blessing, kind eyes, golden light behind his head, evening sky", 5617),
 'darshan':    ("adult indian pilgrims in bright red, yellow, green and blue sarees and kurtas, bare heads, seen from behind, walking up the steps of a carved sandstone temple, sunny morning", 5658),
 'grove':      ("a lush garden of flowering trees heavy with ripe fruit, a clear stream running through it towards the sea, butterflies, soft morning light, wide shot, no humans", 5619),
 'dry':        ("a dead garden of bare leafless trees, fallen dry blossoms, white salt crust on cracked ground, a dull grey muddy stream, grey sky, wide shot, no humans", 5620),
 'sorry':      (f"solo, {DURVASA}, kneeling on the ground with bowed head and joined hands, tears on his face, soft light, humble", 5621),
 'together':   ("solo, queen rukmini, adult indian woman, light brown skin, black braided hair, red silk saree with gold border, full blouse, gold jewellery, small gold crown, happy tears, soft smile, looking up, golden light on her face, one peacock feather held in her hands, warm sunset sky", 5662),
 'tapas':      (f"solo, {RUKMINI}, sitting cross-legged in meditation with closed eyes on flat sandy ground, the sea far behind her, dawn light, calm", 5623),
 'carve':      ("close-up of an old weathered sandstone temple wall, a carved row of small elephants walking in a line, a carved row of small human figures above them, pitted stone worn by sea wind, side light, no humans", 5624),
 'idol':       ("a black stone statue of a hindu goddess with four arms standing in a temple shrine, fully covered in a long red silk saree down to the floor, golden crown, marigold garlands, oil lamps, respectful, front view, no humans", 5665),
 'water':      ("a shining brass pot full of clear water with a red flower beside it on a stone step in front of a temple sanctum doorway, oil lamps, warm light, close-up, no humans", 5626),
 'well':       ("an old round stone well on a flat dry coast, a rope and a brass bucket on its rim, the sea close behind it, thorny shrubs, white salt on the ground, noon light, no humans", 5627),
 'clan':       ("a golden ancient indian city by the sea under dark storm clouds, a broken golden crown lying on wet sand in the foreground, red sunset, ominous, no humans", 5628),
}
LINES = [
 ("रुक्मिणी का मंदिर, कृष्ण से दूर क्यों है? कहते हैं, वजह थी पानी का एक घूँट। कैसे?", [('hook', 'glow'), ('pull', 'dust'), ('drink', 'sparkle')], 'hook', True),
 ("द्वारका में कृष्ण का द्वारकाधीश मंदिर है। पर पटरानी रुक्मिणी का मंदिर, करीब दो किलोमीटर दूर, नगर के बाहर है।", [('dwarkadhish', ''), ('temple', ''), ('temple@.5,.35+', '')], 'mystery', False),
 ("स्कंद पुराण की कथा कहती है, गुस्से के लिए मशहूर दुर्वासा ऋषि, द्वारका के पास ठहरे थे।", [('scroll', 'glow'), ('durvasa', 'glow'), ('durvasa@.5,.3+', 'glow')], 'mystery', False),
 ("कृष्ण और रुक्मिणी रथ लेकर, उन्हें न्योता देने निकले।", [('ride', 'dust'), ('ride+', 'dust')], 'warm', False),
 ("दुर्वासा ने शर्त रखी, घोड़े खोल दो। ये रथ, तुम दोनों खुद खींचोगे।", [('face', 'shake'), ('horses', '')], 'tense', True),
 ("कहते हैं, कृष्ण तुरंत मान गए। दोनों ने रथ का डंडा कंधों पर उठाया।", [('pull', 'dust'), ('pull@.5,.3+', 'dust')], 'tense', False),
 ("ऋषि रथ पर बैठे और बोले, चलो, चलो! आकाश से देवताओं ने फूल बरसाए।", [('face+', ''), ('flowers', 'sparkle')], 'tense', False),
 ("रास्ते में, भारी रथ खींचते-खींचते रुक्मिणी थक गईं, उन्हें प्यास लगी।", [('tired', 'dust'), ('tired@.5,.3+', 'dust')], 'sad', False),
 ("कहते हैं, उन्होंने कृष्ण से पानी माँगा, और घर ले चलने को कहा।", [('ask', ''), ('ask+', '')], 'sad', False),
 ("तब कृष्ण ने पाँव से ज़मीन दबाई, और धरती से गंगा फूट पड़ी, साफ़ और ठंडी।", [('foot', 'flash'), ('foot+', 'sparkle')], 'rise', True),
 ("रुक्मिणी ने पानी पी लिया। पर वो रथ में जुती थीं, और ऋषि से पूछा नहीं।", [('drink', 'sparkle'), ('drink@.5,.35+', '')], 'threat', False),
 ("कहते हैं, दुर्वासा आग की तरह भड़क उठे। बोले, बिना पूछे पानी पिया, इसलिए कृष्ण से अलग रहोगी।", [('anger', 'flash'), ('anger@.5,.3+', 'shake'), ('curse', '')], 'threat', True),
 ("ऋषि रथ से उतरकर ज़मीन पर बैठ गए। रुक्मिणी रो पड़ीं, आपके बिना कैसे रहूँगी?", [('curse+', ''), ('hook@.5,.3+', '')], 'sad', False),
 ("कहते हैं, कृष्ण ने वचन दिया, मैं रोज़ दो बार तुम्हारे घर आऊँगा।", [('vow', 'glow'), ('vow+', 'glow')], 'warm', False),
 ("और कहा, जो मेरे दर्शन करे, तुम्हारे नहीं, उसे यात्रा का आधा ही फल मिलेगा।", [('darshan', ''), ('darshan+', '')], 'warm', False),
 ("कहते हैं, वहाँ फलों से लदा रुक्मिणी वन उगा। पर दूसरे श्राप से, उसके फल और पानी बिगड़ गए।", [('grove', 'sparkle'), ('dry', 'flash'), ('dry+', 'hush')], 'threat', True),
 ("आख़िर में दुर्वासा पछताए। पर कृष्ण बोले, ऋषि का वचन झूठा न हो।", [('sorry', ''), ('vow@.5,.3+', '')], 'warm', False),
 ("और रुक्मिणी से कहा, हम सच में कभी अलग नहीं हो सकते।", [('together', 'glow'), ('together+', 'glow')], 'warm', False),
 ("स्थानीय मान्यता है, रुक्मिणी ने यहीं बारह साल तप किया। पुराण में ये गिनती नहीं है।", [('tapas', ''), ('tapas+', '')], 'history', False),
 ("आज यहाँ ऊँचे शिखर वाला पत्थर का मंदिर है। माना जाता है, करीब बारहवीं सदी का।", [('temple+', 'glow'), ('temple@.6,.3+', '')], 'history', True),
 ("इसके निचले हिस्से में, हाथियों और इंसानों की कतारें खुदी हैं। भारतीय पुरातत्व सर्वेक्षण इसे सँभालता है।", [('carve', ''), ('carve+', '')], 'history', False),
 ("भीतर रुक्मिणी की चार भुजाओं वाली मूर्ति है। हाथों में शंख, चक्र, गदा और कमल।", [('idol', 'glow'), ('idol@.5,.3+', 'glow')], 'history', False),
 ("यहाँ मुख्य प्रसाद पानी है। भक्त पीने के पानी का दान करते हैं, यानी जल दान।", [('water', 'sparkle'), ('water+', '')], 'history', False),
 ("अठारह सौ चौरासी के गज़ेटियर में लिखा है, समुद्र किनारे द्वारका का पानी खारा है।", [('well', ''), ('well+', 'dust')], 'history', False),
 ("मान्यता है, रुक्मिणी के दर्शन के बिना, द्वारका की यात्रा पूरी नहीं होती।", [('darshan@.5,.4+', ''), ('idol+', 'glow')], 'history', False),
 ("आपको क्या लगता है, दुर्वासा का श्राप सही था, या बहुत कठोर?", [('clan', 'flash'), ('clan+', '')], 'end', True),
]
