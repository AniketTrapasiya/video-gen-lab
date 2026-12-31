"""अनसुने योद्धा: तिरोत सिंह (नोंगख्लाव, खासी पहाड़, 1829 से 1833). Same LINES/P format as adalaj.py.
Sources: R. B. Pemberton, Report on the Eastern Frontier of British India (1835: the treaty, the threat of a tax, 4 April 1829, the chiefs who would not give him up, the talks of September 1832, the salt oath, 13 January 1833, Dacca);
Memoir of the late David Scott (Calcutta 1832, with an eyewitness account of the 1826 assembly: 500 to 600 warriors, two days, the bottles sent back); H. Bareh, U Tirot Singh (house, two servants, 63 rupees, the tradition of the trick);
Wikipedia, Live History India and ETV Bharat (13 January 1833, 17 July 1835, D. R. Syiemlieh's research), ThePrint and India Today NE (17 July holiday).
Hedged: the capture by a trick ('खासी लोककथा'); the offer to rule again and his refusal ('कहते हैं', no quote); the cave (told only as the name people use, Krem Tirot).
Left out because disputed or unverifiable: birth year (1785 or about 1802), that he himself ordered the officers' deaths, the wound, the chief bribed with gold, the quarrel over the duars with Balaram Singh, the number of dead,
'better to die as an independent king' (from a play and later writers), the cause of death and the poison story, an older death date of January 1834, jail or house at the end (said only: a house later), the farewell of Bor Manik.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the freedom and land of his people (line 2); question = why did the officer lick salt off a sword (line 0); head fake = the oath saves his life but not his freedom (23); re-hooks = lines 8, 10, 18, 22."""
EP, TITLE, NEXT = 'पूरी कहानी', 'तिरोत सिंह', 'अगली कहानी: द्वारकाधीश का झंडा'
HOOK = 'तलवार पर नमक\\Nऔर एक क़सम'
CARDS = {}
KEYS = {'सड़क', 'नमक', 'आज़ादी', 'क़सम', 'क़ैद', 'शर्त', 'धोखे', 'भरोसा', 'तलवार', 'इनाम'}
TITLES = [('भरोसा', 'भरोसा टूट गया', 'punch'), ('इनाम', 'सिर पर इनाम', 'slide'), ('क़सम', 'नमक की क़सम', 'slide'), ('क़ैद', 'उम्र भर की क़ैद', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'तिरोत सिंह ने सही किया?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1830s khasi hills, meghalaya, india, green misty hills, historical, single image, no text, no letters, no writing")
TIROT = "khasi hill king of northeast india, adult man about thirty, light brown skin, thin black moustache, cream turban, dark red sleeveless embroidered tunic, white dhoti, silver necklace, proud eyes"
KHASI = "khasi hill warriors of northeast india, adult men, light brown skin, dark turbans, sleeveless tunics, white dhotis, bows, long swords and round shields"
SCOTT = "british official of the 1820s, stout adult man in his forties, pale skin, brown side whiskers, dark blue tailcoat, white neckcloth"
INGLIS = "british army officer of the 1830s, adult man about thirty, pale skin, short brown hair, side whiskers, red army coat with gold buttons"
REDS = "indian sepoys of the 1830s in red coats, white trousers and black caps, muskets"
P = {
 'hook':    (f"solo, {TIROT}, waist-up, his head near the top of the picture, looking at the viewer, right hand on the hilt of a long sword resting upright in front of him, misty green hills behind, morning light, full frame picture", 6941),
 'salt':    ("macro close-up of a wide flat steel sword blade held level in the air, a small neat pile of white salt crystals on top of the blade, warm light, blurred green hills behind, no humans", 6942),
 'tirot':   (f"solo, {TIROT}, standing on a green hilltop above clouds, hand on his sword hilt, wind, morning light, waist-up", 6903),
 'hills':   ("wide view of green rolling hills with deep gorges, waterfalls and low clouds, tall old standing stones on the grass, morning, no humans", 6904),
 'village': ("small hill village of thatched oval wooden houses on a green ridge, stone paths, pine trees, mist, no humans", 6905),
 'plains':  ("view from a high green hill down to a hazy flat plain with a wide silver river winding through it, gleams of sunshine, no humans", 6906),
 'scott':   (f"solo, {SCOTT}, standing on a hill path, pointing far away with a walking stick, green hills behind, daylight, waist-up", 6907),
 'fields':  ("flooded green rice fields on a plain at the foot of blue hills, small bamboo huts, warm evening light, no humans", 6908),
 'gather':  (f"hundreds of {KHASI} running down a green hill together, epic wide shot, bright sky", 6909),
 'debate':  ("adult indian hill tribe men in cream turbans and dark red sleeveless tunics sitting in a circle on green grass, brown faces, one man standing in the middle speaking with raised arm, sunset light, hills behind", 6950),
 'bottles': ("a row of dark glass rum bottles in an open wooden crate on grass, torch light, night, turbaned men sitting blurred far behind", 6911),
 'road':    ("adult hill labourers in turbans cutting a new dirt road along a steep green hillside with pickaxes and baskets, sunny morning, wide shot", 6912),
 'peon':    ("solo, indian government messenger, adult man, light brown skin, black moustache, white turban, white coat with a red sash and brass badge, arms folded, arrogant cold look, hill village path, daylight, waist-up", 6953),
 'doubt':   (f"solo, {TIROT}, close-up face in torch light at night, worried narrowed eyes, dark background", 6914),
 'attack':  (f"{KHASI} with burning torches running through mist at dawn towards a lone wooden bungalow on a hill, seen from behind, dramatic", 6915),
 'troops':  (f"a long column of {REDS} marching up a winding hill road, grey clouds, seen from a high cliff", 6916),
 'bowmen':  (f"two {KHASI} kneeling behind mossy rocks, pulling their bows, thick fog, tense, side view", 6917),
 'forest':  (f"dark wet hill forest with hanging roots, faint shapes of {KHASI} moving between trees, fog, green light", 6918),
 'cave':    ("a wide dark cave mouth in a mossy cliff, ferns, thin waterfall beside it, a few old swords and round shields leaning inside, no humans", 6919),
 'chiefs':  ("an old khasi chief, adult man, white moustache, light brown skin, big turban, dark shawl, sitting by a fire in a wooden house, shaking his head, stern face", 6920),
 'empty':   ("an empty burnt hill village, collapsed thatched houses, thin smoke, grey rain clouds, no humans", 6921),
 'talk':    ("a khasi hill king in a cream turban and dark red sleeveless tunic, adult man, thin moustache, and a british officer in a red army coat, adult man, pale skin, sitting on opposite sides of a fire in a wooden hall, serious faces", 6922),
 'ring':    (f"night, many small camp fires of soldiers forming a ring around a dark hill, seen from above, mist, no humans", 6923),
 'inglis':  (f"solo, {INGLIS}, holding a long sword flat with both hands near his face, small white salt on the blade, serious face, green hills behind", 6924),
 'arrive':  (f"{TIROT}, walking down a misty green hill, a line of turbaned warriors with tall bows behind him, dignified, front view, morning light", 6925),
 'boat':    (f"solo, {TIROT}, sitting in a wooden river boat, looking back at distant blue hills, evening, calm sad face", 6926),
 'house':   ("a small old brick bungalow with a veranda and wooden shutters among palm trees in 1830s bengal, high wall, hot still afternoon, no humans", 6927),
 'window':  (f"solo, {TIROT}, wrapped in a grey shawl, standing at a barred window, looking out at the evening sky, dark room, one oil lamp", 6928),
 'memory':  ("present day, tall old standing stones on a green hilltop with white flowers and one burning oil lamp in front, sunrise above clouds, no humans", 6929),
}
LINES = [
 ("एक अंग्रेज़ अफ़सर ने, तलवार से नमक क्यों चाटा? जवाब, इस पहाड़ी राजा की कहानी में।", [('hook', 'glow'), ('salt', 'flash'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("ये थे तिरोत सिंह, आज के मेघालय में, नोंगख्लाव के राजा। पर बड़े फ़ैसले, सभा करती थी।", [('tirot@.5,.2', ''), ('hills', ''), ('village', '')], 'history', False),
 ("दाँव पर थी, उनके लोगों की आज़ादी, और उनके पहाड़।", [('hills', ''), ('tirot', '')], 'tense', True),
 ("अठारह सौ छब्बीस में, पहाड़ों के दोनों तरफ़ अंग्रेज़ थे। अफ़सर डेविड स्कॉट को, बीच से सड़क चाहिए थी।", [('plains', ''), ('scott', ''), ('hills+', '')], 'history', False),
 ("बदले में तिरोत सिंह को, मैदान में, पुरखों वाली ज़मीन किराए पर मिलनी थी।", [('fields', 'glow'), ('tirot@.5,.25+', '')], 'history', False),
 ("सभा बुलाई गई। पाँच छह सौ योद्धा, तलवारें और धनुष लेकर जुटे।", [('gather', 'dust'), ('gather+', '')], 'rise', True),
 ("बहस लंबी चली। स्कॉट ने, जल्दी फ़ैसले के लिए, शराब की बोतलें भेजीं।", [('debate', ''), ('bottles', '')], 'warm', False),
 ("सभा ने बोतलें लौटा दीं। कहा, फ़ैसले से पहले नहीं पिएँगे।", [('bottles+', ''), ('debate+', 'glow')], 'warm', False),
 ("दूसरे दिन, आधी रात को, सड़क को हाँ मिली। डेढ़ साल, सब ठीक चला। फिर क्या बिगड़ा?", [('road', 'dust'), ('road+', '')], 'warm', False),
 ("फिर एक सरकारी चपरासी ने, झगड़े में धमकी दी, पहाड़ों पर भी टैक्स लगेगा।", [('peon', 'flash'), ('peon@.5,.3+', '')], 'threat', True),
 ("भरोसा टूट गया। शक हुआ, सड़क के पीछे, अंग्रेज़ी राज भी आ रहा है।", [('doubt', ''), ('road@.5,.4+', 'hush')], 'tense', False),
 ("चार अप्रैल अठारह सौ उनतीस को, नोंगख्लाव में हमला हुआ। दो अंग्रेज़ अफ़सर, और उनके कई लोग, मारे गए।", [('attack', 'shake'), ('attack+', 'dust'), ('village+', 'hush')], 'threat', True),
 ("अब अंग्रेज़ी फ़ौज आई, बंदूकों के साथ। सामने थे, तीर, तलवार और ढाल।", [('troops', 'dust'), ('bowmen', '')], 'threat', False),
 ("तो खासी योद्धा, जंगल से लड़े। अचानक हमला, फिर धुंध में ग़ायब।", [('forest', 'speed'), ('forest+', '')], 'tense', False),
 ("एक गुफा, आज भी तिरोत सिंह की गुफा कहलाती है।", [('cave', ''), ('cave+', '')], 'mystery', False),
 ("उन पर बड़ा इनाम रखा गया। पर कई सरदारों ने, उन्हें नहीं सौंपा।", [('chiefs', ''), ('chiefs+', 'glow')], 'rise', False),
 ("करीब चार साल बीत गए। गाँव उजड़े, साथी थकने लगे।", [('empty', 'hush'), ('bowmen+', '')], 'sad', False),
 ("बातचीत हुई, तो तिरोत सिंह ने माँगा, मेरा देश लौटाओ, सड़क छोड़ दो।", [('talk', ''), ('talk+', '')], 'tense', True),
 ("अंग्रेज़ नहीं माने। घेरा कसता गया। अब एक शर्त बची, राजा की जान न ली जाए।", [('ring', ''), ('ring+', ''), ('doubt+', '')], 'tense', False),
 ("और यहीं आई, वो खासी क़सम। अफ़सर इंग्लिस ने, तलवार की धार से नमक खाया। यानी, वादा पक्का।", [('inglis', 'flash'), ('salt+', 'glow'), ('inglis+', '')], 'mystery', True),
 ("तेरह जनवरी अठारह सौ तैंतीस। तिरोत सिंह आए, तीस धनुषधारी योद्धाओं के साथ।", [('arrive', 'glow'), ('arrive+', '')], 'rise', False),
 ("उनके मंत्री ने समझाया, लोग जान लें, राजा पकड़े नहीं गए, ख़ुद आए हैं।", [('arrive@.5,.3+', ''), ('hook+', 'glow')], 'rise', False),
 ("अंग्रेज़ी काग़ज़ यही कहते हैं। पर खासी लोककथा में, उन्हें धोखे से पकड़ा गया।", [('inglis@.5,.3+', 'hush'), ('ring@.5,.4+', '')], 'mystery', True),
 ("जान बची, आज़ादी नहीं। पहाड़ों से दूर, ढाका में, उम्र भर की क़ैद मिली।", [('boat', 'hush'), ('boat+', '')], 'sad', False),
 ("बाद में एक घर, दो सेवक, और महीने के तिरसठ रुपये मिले।", [('house', ''), ('house+', '')], 'sad', False),
 ("कहते हैं, अंग्रेज़ों के नीचे, फिर राजा बनने का प्रस्ताव आया। उन्होंने मना कर दिया।", [('window', ''), ('window+', 'glow')], 'rise', True),
 ("सत्रह जुलाई अठारह सौ पैंतीस को, ढाका में वो चल बसे। हर साल उसी दिन, मेघालय में छुट्टी होती है।", [('window@.5,.3+', 'hush'), ('memory', 'glow'), ('memory+', '')], 'warm', False),
 ("आप उस सभा में होते, तो सड़क को हाँ कहते? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
