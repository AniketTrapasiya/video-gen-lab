"""कैलाश मंदिर (गुफा 16), एलोरा, महाराष्ट्र. Same LINES/P format as adalaj.py.
Sources: Wikipedia (Kailasa Temple, Ellora; Ellora Caves), citing M. K. Dhavalikar, H. Goetz and K. V. Soundara Rajan; the Baroda copper plates of Karkaraja (c. 812-813) as translated by
R. G. Bhandarkar and J. F. Fleet (Indian Antiquary XII, Epigraphia Indica XIII); Live History India (2020); DailyArt Magazine; esamskriti.com; artincontext.org.
Hedged: the queen, her vow and the architect Kokasa (Marathi legend, 'कथा कहती है'); about two lakh tonnes of rock (a popular estimate, no primary source found, 'अंदाज़ा');
250 labourers in about five and a half years (Dhavalikar's calculation, not a record); the patron Krishnaraja I (copper plate, 'विद्वान मानते हैं'; Fleet read the verse differently); the white plaster ('माना जाता है').
Left out because disputed or unverifiable: any exact start or end date, 18 / 100 / 150 / 200 years of work, the 4 lakh tonne figure, Dantidurga as founder, the age of the Marathi text (10th or 15th-16th century),
the name Manikeshwar, 'largest in the world', Aurangzeb's supposed attempt to destroy it, where the cut rock went, which later kings added which parts, and every alien, lost-machine or 'impossible today' claim.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the fasting queen's life (line 2, legend); question = how was it built without joining a stone (0), how can the queen live that long (10); head fake = it was started from the top (12); re-hooks = lines 2, 9, 10, 12, 17."""
EP, TITLE, NEXT = 'पूरी कहानी', 'कैलाश मंदिर, एलोरा', 'अगली कहानी: सुदामा के चावल'
HOOK = 'एक चट्टान से\\Nपूरा मंदिर'
CARDS = {}
KEYS = {'भूखी', 'शिखर', 'पहाड़', 'चट्टान', 'ग़लत', 'रानी', 'ऊपर', 'व्रत', 'मंदिर'}
TITLES = [('हफ़्ते', 'सिर्फ़ एक हफ़्ता', 'slide'), ('शुरू', 'ऊपर से शुरू!', 'punch'), ('ग़लत', 'एक ग़लत चोट', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'ये मंदिर कैसे बना होगा?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 8th century india, deccan, dark basalt rock, historical, single image, no text, no letters, no writing")
TEMPLE = "a huge ancient hindu temple of dark grey-brown basalt with a stepped pyramid tower, standing in a deep open pit cut into a rocky hill, sheer rock walls on three sides"
QUEEN = "indian queen, adult woman, brown skin, long black braid, deep red silk saree, gold crown, gold necklaces, gentle tired eyes"
KING = "indian king, adult man, brown skin, black moustache, gold crown, bare chest with gold necklaces, white dhoti"
KOKASA = "indian master sculptor, adult man in his fifties, brown skin, short grey beard, white turban, bare chest, white dhoti, chisel in his hand, clever bright eyes"
MEN = "indian stone cutters, adult men with brown skin, moustaches, white turbans and short dhotis"
P = {
 'hook':    ("extreme low angle from a courtyard floor, a towering ancient hindu temple carved from one dark grey-brown rock, richly carved tiers of small shrines and hindu statues, small rounded dome with a pointed finial on top, dark carved doorway, wide stone steps, one tall free standing carved stone pillar beside it, sheer raw cliff walls on both sides, orange sunrise sky, golden light on the upper tower, deep shadow at the foot, epic, no humans", 6645),
 'hills':   ("a long low basalt cliff with a row of dark ancient cave temple doorways cut in it, green monsoon hills, small waterfall, morning, wide shot, no humans", 6602),
 'caves':   ("inside an ancient rock-cut cave hall, two rows of thick carved stone pillars, a calm seated buddha statue at the far end, soft light, no humans", 6603),
 'gate':    ("dark stone gateway passage, at its end a bright sunny courtyard with a carved stone temple, view from inside the shadow, no humans", 6604),
 'court':   ("extreme low angle from a courtyard floor, a towering ancient hindu temple carved from dark grey-brown rock, richly carved tiers of small shrines and statues, rounded octagonal dome on top, tall carved pillars, one tall free standing carved stone pillar beside it, sheer raw cliff walls on both sides, blue sky, sun rays, no humans", 6645),
 'tiny':    ("two tiny adult indian pilgrims in white seen from behind, standing at the foot of a towering dark carved stone temple, looking up, low angle", 6606),
 'court2':  (f"solo, {KING}, sitting on a carved throne in a pillared stone palace hall, oil lamps, front view, proud", 6607),
 'sick':    (f"solo, {KING}, lying ill on a carved wooden bed, eyes closed, sweat on his forehead, one oil lamp, dark palace room", 6608),
 'pray':    (f"solo, {QUEEN}, kneeling with folded hands before a black shiva lingam with flowers, oil lamps, dark stone shrine, side view", 6609),
 'vow':     (f"solo, {QUEEN}, close-up face, determined wet eyes, lamp light, dark background", 6610),
 'fast':    (f"solo, {QUEEN}, sitting by a palace window, a full plate of fruit untouched beside her, looking at a distant rocky hill, evening light", 6611),
 'well':    (f"solo, {KING}, standing healthy and smiling on a palace balcony at sunrise, arms open", 6612),
 'base':    (f"{MEN} laying the lowest stone blocks of a temple on flat ground, only a low foundation, ropes, wooden scaffold, noon sun", 6614),
 'kokasa':  (f"solo, {KOKASA}, close-up face, slight confident smile, warm lamp light, dark background", 6615),
 'top':     (f"solo, {KOKASA}, standing on top of a bare rocky hill, pointing straight down at the rock under his feet, huge sky, low angle", 6616),
 'tower':   ("a finished carved stone temple tower top rising out of the flat bare rock of a hill, only the top is carved, stone chips around it, sunrise, no humans", 6617),
 'eat':     (f"solo, {QUEEN}, smiling with happy tears, holding a small fruit in both hands, golden morning light", 6618),
 'trench':  ("view from above into a deep trench cut in a rocky hill, one giant rough solid uncut natural boulder of dark rock left standing in the middle, raw rough rock surface, tiny indian workers in white turbans with ropes, dust, sun rays", 6659),
 'chisel':  ("extreme close-up of two brown hands hitting an iron chisel with a hammer on dark rock, stone chips and sparks flying, sunlight", 6620),
 'carve':   (f"{MEN} sitting on ropes and ledges, carving a tall dark stone temple tower inside a deep rock pit, dust, sun rays, view from above", 6621),
 'crack':   (f"solo, {KOKASA}, holding his chisel still, a thin crack in the dark stone in front of him, tense face, sweat, side light", 6622),
 'rubble':  (f"a long line of {MEN} carrying baskets of broken rock on their heads up a ramp out of a deep pit, dust, sunset", 6623),
 'plate':   ("close-up of three flat rectangular copper sheets stacked on a dark wooden table, ancient copper inscription, rows of tiny worn engraved marks covering the metal, a copper ring through a hole at the edge, one ray of warm light, no humans", 6664),
 'gods':    ("glowing indian gods with gold crowns floating on golden clouds in a bright sky, looking down in wonder, sun rays, view from below", 6625),
 'eleph':   ("a row of big dark stone elephant statues side by side along the base of a stone temple, the temple wall resting on their backs, side light, no humans", 6626),
 'ravana':  ("a deep dark stone relief carving on a temple wall, a many-armed demon king crouching under a mountain and pushing it up, calm shiva and parvati seated above, side light, no humans", 6627),
 'white':   ("extreme low angle from a courtyard floor, a towering ancient hindu temple carved from rock and coated in bright white plaster, all white temple, richly carved tiers of small shrines and hindu statues, small rounded dome with a pointed finial on top, dark carved doorway, wide stone steps, one tall free standing carved stone pillar beside it, sheer raw cliff walls on both sides, deep blue sky, bright sunlight, no humans", 6645),
}
LINES = [
 ("बिना एक भी पत्थर जोड़े, ये मंदिर कैसे बना? न ईंट, न गारा।", [('hook', 'glow'), ('court', ''), ('hook+', 'glow')], 'hook', True),
 ("ये है कैलाश मंदिर, महाराष्ट्र में, एलोरा की गुफाओं के बीच।", [('hills', ''), ('hills+', '')], 'mystery', False),
 ("कथा में, इसका शिखर वक़्त पर न दिखता, तो एक रानी की जान चली जाती।", [('fast', 'hush'), ('top', '')], 'tense', True),
 ("यहाँ बौद्ध, हिंदू और जैन गुफाएँ हैं। पर सोलहवीं गुफा में जाओ, तो खुले आसमान के नीचे, पूरा मंदिर खड़ा है।", [('caves+', 'glow'), ('gate', ''), ('gate+', 'zoom'), ('court@.5,.35', 'glow')], 'mystery', False),
 ("इसका शिखर, आँगन से करीब बत्तीस मीटर ऊँचा है। यानी, करीब दस मंज़िल।", [('tiny', ''), ('tiny@.5,.3+', '')], 'mystery', False),
 ("बात करीब साढ़े बारह सौ साल पुरानी है। यहाँ राष्ट्रकूट राजाओं का राज था।", [('court2', 'glow'), ('court2+', '')], 'history', False),
 ("एक पुरानी मराठी कथा कहती है, एक राजा बहुत बीमार पड़ा।", [('sick', 'hush'), ('sick+', '')], 'sad', False),
 ("रानी ने शिव से मन्नत माँगी, राजा ठीक हो जाएँ, तो मैं मंदिर बनवाऊँगी।", [('pray', 'glow'), ('pray+', 'glow')], 'sad', False),
 ("और जब तक मंदिर का शिखर न देख लूँ, अन्न नहीं खाऊँगी।", [('vow', ''), ('vow+', '')], 'tense', True),
 ("कहते हैं, राजा ठीक हो गए। पर कारीगर बोले, मंदिर में तो महीनों लगेंगे।", [('well', 'glow'), ('base', 'dust')], 'tense', False),
 ("शिखर तो सबसे आख़िर में बनता है। तब तक, भूखी रानी कैसे जीती?", [('base+', 'dust'), ('fast', 'hush')], 'tense', False),
 ("तब कोकस नाम के शिल्पी ने कहा, रानी एक हफ़्ते में शिखर देख लेंगी।", [('kokasa', ''), ('kokasa+', '')], 'rise', True),
 ("पर कैसे? उसने मंदिर नीचे से नहीं, ऊपर से शुरू किया।", [('top', 'flash'), ('top+', 'zoom')], 'rise', True),
 ("कथा के अनुसार, पहाड़ की चोटी पर सबसे पहले शिखर तराशा गया। और रानी का व्रत खुल गया।", [('tower', 'glow'), ('tower+', ''), ('eat', 'sparkle')], 'warm', False),
 ("ये कथा है। पर विद्वान भी मानते हैं, मंदिर ऊपर से नीचे काटा गया।", [('hook@.5,.3+', ''), ('carve', 'dust')], 'mystery', False),
 ("पहले पहाड़ में, तीन गहरी खाइयाँ काटी गईं। बीच में बची, एक विशाल चट्टान।", [('trench', 'dust'), ('trench+', 'dust')], 'history', True),
 ("फिर छेनी और हथौड़े से, उसी चट्टान से, शिखर, छत, खंभे और मूर्तियाँ निकाली गईं।", [('chisel', 'shake'), ('carve+', 'dust')], 'history', False),
 ("सोचिए, एक ग़लत चोट, और टूटा हुआ हिस्सा वापस नहीं जुड़ता।", [('crack', 'hush'), ('chisel+', 'flash')], 'tense', False),
 ("अंदाज़ा है, करीब दो लाख टन पत्थर हटाया गया। पक्की गिनती किसी के पास नहीं।", [('rubble', 'dust'), ('rubble+', 'dust')], 'rise', False),
 ("समय कितना लगा? एक पुरातत्वविद का हिसाब है, ढाई सौ मज़दूर, तो करीब साढ़े पाँच साल।", [('carve@.5,.3+', 'dust'), ('trench@.4,.6+', '')], 'history', False),
 ("बनवाने वाले का नाम मंदिर पर नहीं लिखा। पर बड़ौदा के ताम्रपत्र में, राजा कृष्णराज का नाम है।", [('gate@.5,.4+', ''), ('plate', 'glow'), ('plate+', 'glow')], 'mystery', True),
 ("विद्वान मानते हैं, उसमें इसी मंदिर की बात है। लिखा है, इसे देखकर देवता भी चकित रह गए।", [('plate@.5,.4+', ''), ('gods', 'glow'), ('gods+', 'sparkle')], 'rise', False),
 ("और शिल्पी हैरान होकर बोला, अरे, ये मैंने कैसे बना लिया?", [('kokasa@.5,.3+', 'glow'), ('court@.5,.25+', 'glow')], 'rise', True),
 ("नीचे पत्थर के हाथियों की कतार है, जैसे पूरा मंदिर उनकी पीठ पर टिका हो।", [('eleph', ''), ('eleph+', '')], 'warm', False),
 ("एक जगह रावण, कैलाश पर्वत को हिला रहा है। और ऊपर शिव, शांत बैठे हैं।", [('ravana', 'shake'), ('ravana@.5,.3+', '')], 'warm', False),
 ("माना जाता है, कभी इस पर सफ़ेद पलस्तर था, बर्फ़ से ढके कैलाश जैसा।", [('white', 'sparkle'), ('white+', 'glow')], 'warm', False),
 ("आज एलोरा विश्व धरोहर है। और मंदिर, आज भी उसी पहाड़ का हिस्सा।", [('tiny+', ''), ('hook@.5,.4+', 'glow')], 'rise', False),
 ("आपको क्या ज़्यादा मुश्किल लगता है, पहाड़ काटना, या उल्टा सोचना? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
