"""अनसुने योद्धा: अल्लूरी सीताराम राजू (रंपा की बग़ावत, पूर्वी घाट, आंध्र, 1922 से 1924). Same LINES/P format as tirot.py.
Sources: Wikipedia, Alluri Sitarama Raju and Rampa Rebellion of 1922 (citing P. R. Rao 1991, A. R. Desai 1979, M. Mukherjee 2004, D. De 2022, A. Murali 1984 and 2017, D. Arnold 1982);
The Better India (birth 4 July 1897, sannyasi at 18, Madras Forest Act and podu, khadi, temperance and panchayat courts, 22 August 1922 Chintapalli with over 300 men,
Krishnadevipeta and Rajavommangi, two British officers killed in September 1922, 'Manyam Veerudu', Malabar Special Police, over Rs 40 lakh spent, tied to a tree and shot 7 May 1924, tomb at Krishnadevipeta, 4 July state festival);
Live History India (Kondadora and Koya tribes, podu ban, honey and timber rights, forced road work for low wages, herbal healing, 22 August 1922, Assam Rifles, capture 7 May 1924, tied to a tree and shot, district named after him);
The Hans India, 'Manyam Veerudu rattled British' (over 300 men, warnings before attacks 'reportedly', Scot and Heiter, Assam Rifles and Malabar Special Police, Rs 10,000 reward and Rs 1,000 for Gantam Dora and Mallu Dora, T. G. Rutherford April 1924 and his violence on villagers).
Hedged: the warnings sent to the police before a raid ('कहते हैं'); how he was caught (sources say betrayal, capture, or that he gave himself up, so the text says the stories differ); 'most' villagers did not give him up.
Left out because disputed or unverifiable: exact birth year (1897 or 1898) and place (Pandrangi, Mogallu or Bhimavaram), so only 'about 1897'; the name Sita from a girl he loved; the exact arms seized
(26 muskets and 2,500 rounds for three stations, or 11 guns and 1,390 cartridges at Chintapalli); the number of men (300 or 500, said only 'hundreds'); the day of the ghat ambush (23 or 24 September) and the officers' spelling;
the chili post (arrow with green chillies) and the signed lists of weapons left behind (one source each); the earlier reward of Rs 1,500; the place of the shooting (Koyyuru or Mampa) and whether there was a court martial;
Gandhi's homage and the Nehru and Bose quotes (not found in a second source); the 60 acres offered to him; Gantam Dora's death and Mallu Dora's later life; the airport and the Parliament statue; age at death given only as 'not even twenty seven'.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the tribes' forest, their home and food, and Raju's own life (line 1, paid at 24 and 31); question = why was a monk raiding British police stations (line 0),
answered step by step until 12, then: how long can bows hold against an empire (11, 24); head fake = the holy man does not take up arms first, he tries Gandhi's way, khadi, temperance, panchayats (8, real),
then decides petitions will not win the forest (9, real); second = he warns the police before a raid, yet the stations fall (16-17, hedged as in the sources); re-hooks = lines 8, 12, 16, 24 (will someone sell him?), 30."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'अल्लूरी सीताराम राजू', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'संन्यासी ने लूटे\\Nअंग्रेज़ी थाने'
CARDS = {}
KEYS = {'संन्यासी', 'थाने', 'जंगल', 'पोडू', 'बंदूकें', 'हथियार', 'इनाम', 'गोली', 'हक़', 'पंचायत'}
TITLES = [('पंचायत', 'पहले गांधी का रास्ता', 'slide'), ('चिंतापल्ली', 'पहला थाना', 'punch'), ('मन्यम', 'जंगल का वीर', 'slide'), ('इनाम', 'दस हज़ार का इनाम', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'जंगल पर पहला हक़ किसका?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1920s eastern ghats, andhra pradesh, south india, dense green forested hills, historical, single image, no text, no letters, no writing")
ALLURI = ("young indian holy man of the 1920s, adult man about twenty five, brown skin, thin black moustache and short black beard, long black hair tied back, "
          "plain saffron khadi kurta and dhoti, rudraksha bead necklace, a bow on his shoulder, calm fierce eyes")
KOYA = "adivasi tribal men of the eastern ghats, adult men, dark brown skin, bare chests, short white loincloths, red cloth headbands, bows and arrows and spears"
BROTHERS = "two adivasi tribal leaders, adult men, dark brown skin, thick black moustaches, red cloth headbands, bare chests, white loincloths, holding bows"
POLICE = "indian police constables of the 1920s in khaki uniforms and khaki turbans, rifles"
BRIT = "british police officer of the 1920s, adult man, pale skin, brown moustache, khaki uniform, sam browne belt, pith helmet"
P = {
 'hook':     (f"solo, {ALLURI}, waist-up, head near the top, looking at the viewer, dark green jungle behind, morning light, full frame picture, soft shadow at the bottom", 7701),
 'station':  ("a small 1920s colonial police station in a jungle clearing, whitewashed walls, red tiled roof, wooden veranda, night, many burning torches coming out of the dark trees, no humans in front", 7702),
 'alluri':   (f"solo, {ALLURI}, standing on a rocky hilltop above a sea of green forested hills, wind in his hair, morning light, waist-up", 7703),
 'ghats':    ("wide view of endless green forested hills of the eastern ghats, deep valleys, a winding river, low clouds, morning, no humans", 7704),
 'sadhu':    (f"solo, {ALLURI}, walking barefoot on a narrow forest path with a wooden staff, dappled sunlight, full body, side view", 7705),
 'herbs':    ("close-up of brown hands grinding green herbs and roots on a flat stone with a small stone roller, leaves and flowers around, warm light, no face", 7706),
 'tribe':    (f"a group of {KOYA} and adivasi women in simple cotton saris standing in front of thatched mud huts in a forest village, looking ahead with trust, daylight", 7707),
 'podu':     ("a patch of forest burning on a steep hillside, smoke rising, cleared ash fields nearby, green forest all around, evening light, no humans", 7708),
 'guard':    (f"a british forest guard in khaki uniform with a stick blocking adivasi tribal men carrying bundles of firewood on a forest path, the tribal men looking down, tense, daylight", 7709),
 'road':     ("thin adivasi labourers carrying baskets of stones on their heads, building a dirt road along a hillside, hot sun, a man in a khaki uniform watching, wide shot", 7710),
 'khadi':    (f"solo, {ALLURI}, sitting cross-legged in a hut, spinning cotton on a small wooden spinning wheel, oil lamp, calm face", 7711),
 'decide':   (f"solo, {ALLURI}, close-up face lit by a torch at night, determined eyes, dark forest behind", 7712),
 'brothers': (f"{BROTHERS}, standing side by side on a forest ridge, serious faces, waist-up, evening light", 7713),
 'bows':     ("close-up of simple wooden bows, bamboo arrows and iron-tipped spears lying on a cloth on the forest floor, no humans", 7714),
 'rifles':   ("inside a 1920s police station, a wooden rack of old bolt-action rifles and boxes of cartridges, a lantern on a desk, night, no humans", 7715),
 'march':    (f"hundreds of {KOYA} walking through a dark jungle at night with burning torches, seen from behind, epic wide shot", 7716),
 'attack':   (f"{KOYA} running across a clearing towards a small police station with a red tiled roof at night, torches, seen from behind, dramatic", 7717),
 'loot':     ("adivasi tribal men with red headbands carrying old rifles and wooden ammunition boxes out of a police station door at night, torch light, hurried", 7718),
 'arrow':    ("an arrow with a rolled paper tied to it, stuck in the wooden door of a 1920s police station, morning light, no humans", 7719),
 'hero':     (f"solo, {ALLURI}, standing on a big rock in the forest, raising his bow high, crowd of adivasi tribal men cheering below, low angle, sunlight", 7720),
 'ambush':   (f"{KOYA} lying hidden on high rocks above a narrow forest road in a steep valley, aiming bows and old rifles down, seen from behind, misty", 7721),
 'helmet':   ("a single white pith helmet lying on an empty dirt road in a forest valley, dust settling, evening light, no humans", 7722),
 'jungle':   (f"faint shapes of {KOYA} disappearing between huge trees into thick fog, green light, mysterious", 7723),
 'shelter':  ("an old adivasi woman in a simple cotton sari handing a leaf-wrapped food bundle into the dark forest at night, oil lamp, kind worried face", 7724),
 'assam':    ("a long column of 1920s colonial soldiers in khaki uniforms and slouch hats with rifles, climbing a steep jungle hill, seen from above, mist", 7725),
 'coins':    ("a pile of old silver rupee coins and a small cloth money bag on a wooden office table, oil lamp, dark room, no humans", 7726),
 'officer':  (f"solo, {BRIT}, stern cold face, standing in a burnt forest village, smoke behind, waist-up", 7727),
 'burnt':    ("an empty burnt adivasi village, collapsed thatched huts, thin smoke, grey sky, no humans", 7728),
 'capture':  (f"many {POLICE} spreading through a misty forest at dawn, seen from far away between tree trunks, tense", 7729),
 'tree':     ("a lone huge old tree in a forest clearing at dawn, one small burning oil lamp at its foot, birds flying away into the sky, no humans", 7730),
 'tomb':     ("present day, a small white memorial tomb in a green village with marigold garlands and one burning oil lamp in front, sunrise, no humans", 7731),
 'statue':   ("present day, a bronze statue of a young indian man with a moustache and a bow, in a town square with flowers at its feet, blue sky, low angle", 7732),
 'forest':   ("present day, lush green forested hills of the eastern ghats at sunrise, a small adivasi village with smoke, no humans", 7733),
}
LINES = [
 ("एक संन्यासी, अंग्रेज़ों के थाने क्यों लूट रहा था? जवाब, आंध्र के जंगलों में है।", [('hook', 'glow'), ('station', 'flash'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("ये हैं अल्लूरी सीताराम राजू। दाँव पर था, आदिवासियों का जंगल, और ख़ुद राजू की जान।", [('alluri@.5,.2', ''), ('ghats', ''), ('alluri+', '')], 'tense', True),
 ("क़रीब अठारह सौ सत्तानवे में जन्म। अठारह की उम्र में, संन्यास ले लिया।", [('sadhu', ''), ('sadhu+', ''), ('ghats+', '')], 'history', False),
 ("जड़ी बूटियों से बीमारों का इलाज किया। आदिवासी उन पर, आँख मूँदकर भरोसा करते।", [('herbs', 'glow'), ('tribe', ''), ('herbs+', '')], 'warm', False),
 ("पूर्वी घाट के इन पहाड़ों में, कोया और कोंडा दोरा आदिवासी रहते थे। जंगल ही उनका घर था, और रोटी भी।", [('forest@.5,.5', ''), ('tribe+', ''), ('ghats@.3,.5+', '')], 'warm', False),
 ("वो जंगल का एक टुकड़ा जलाकर, खेती करते थे। इसे पोडू खेती कहते हैं।", [('podu', 'dust'), ('podu+', '')], 'history', False),
 ("पर अंग्रेज़ों के जंगल क़ानून ने, पोडू पर रोक लगा दी। लकड़ी, चराई, सब पर पाबंदी और टैक्स।", [('guard', ''), ('guard+', ''), ('podu@.5,.4+', 'hush')], 'threat', True),
 ("पेट भरने के लिए, उन्हें सड़क बनाने की, कम पैसे वाली मज़दूरी में धकेला गया।", [('road', 'dust'), ('road+', '')], 'sad', False),
 ("तो क्या संन्यासी ने, सीधे हथियार उठाए? नहीं। पहले गांधी जी का रास्ता। खादी, नशाबंदी, और अंग्रेज़ी अदालत की जगह पंचायत।", [('sadhu@.5,.4+', ''), ('khadi', ''), ('tribe@.5,.3+', '')], 'warm', False),
 ("पर उन्हें लगा, जंगल का हक़ अर्ज़ियों से नहीं मिलेगा। उन्होंने हथियार उठाने का फ़ैसला किया।", [('decide', 'flash'), ('decide+', ''), ('decide@.5,.4', '')], 'tense', True),
 ("दो कोया भाई, गाम गंटम दोरा और गाम मल्लू दोरा, उनके सेनापति बने।", [('brothers', ''), ('brothers+', '')], 'rise', False),
 ("पर अंग्रेज़ों के पास बंदूकें थीं। आदिवासियों के पास, बस तीर और भाले।", [('bows', ''), ('rifles', ''), ('bows+', '')], 'tense', False),
 ("तो राजू ने सोचा, बंदूकें वहीं से लेंगे, जहाँ रखी हैं। पुलिस के थानों से।", [('decide@.5,.3+', ''), ('rifles+', 'glow'), ('station+', '')], 'mystery', True),
 ("बाईस अगस्त उन्नीस सौ बाईस। सैकड़ों आदिवासियों के साथ, राजू ने चिंतापल्ली थाने पर धावा बोला।", [('march', 'dust'), ('attack', 'shake'), ('march+', '')], 'threat', True),
 ("थाने से बंदूकें और गोलियाँ उठा ली गईं। यहीं से शुरू हुई, रंपा की बग़ावत।", [('loot', 'flash'), ('loot+', ''), ('attack+', 'dust')], 'rise', False),
 ("अगले दो दिन में, कृष्णदेवीपेटा और राजवोम्मंगी के थाने भी लूटे गए।", [('station@.5,.4+', ''), ('loot@.5,.3+', '')], 'rise', False),
 ("कहते हैं, हमले से पहले, राजू पुलिस को ख़बर भेज देते थे। दिन और वक़्त बताकर।", [('arrow', 'flash'), ('arrow+', ''), ('hook+', 'glow')], 'mystery', True),
 ("फिर भी थाने नहीं बचते थे। लोग उन्हें मन्यम वीरुडु कहने लगे, यानी जंगल का वीर।", [('hero', 'glow'), ('hero+', ''), ('hero@.5,.25+', '')], 'rise', False),
 ("सितंबर में, एक पहाड़ी घाटी में घात लगी। दो अंग्रेज़ अफ़सर मारे गए।", [('ambush', ''), ('ambush+', 'shake'), ('helmet', 'hush')], 'threat', True),
 ("बग़ावत पहाड़ों में फैलती गई। अद्दतीगला जैसे, दूसरे थानों पर भी हमले हुए।", [('march@.5,.4+', 'dust'), ('attack@.5,.4+', '')], 'rise', False),
 ("राजू के लड़ाके, गुरिल्ला लड़ाई लड़ते थे। अचानक हमला, फिर घने जंगल में ग़ायब।", [('jungle', 'speed'), ('jungle+', '')], 'tense', False),
 ("गाँव वाले उन्हें छिपाते, खाना देते, ख़बरें पहुँचाते।", [('shelter', ''), ('shelter+', 'glow'), ('jungle@.4,.3', '')], 'warm', False),
 ("अंग्रेज़ों ने, मालाबार स्पेशल पुलिस बुलाई।", [('assam@.5,.3', 'rain'), ('assam@.5,.6+', '')], 'threat', False),
 ("फिर आई असम राइफ़ल्स। सैकड़ों सिपाही राजू को ढूँढने लगे।", [('assam', 'dust'), ('assam+', ''), ('ghats@.5,.4+', '')], 'threat', False),
 ("राजू के सिर पर, दस हज़ार रुपये का इनाम रखा गया। क्या कोई अपना, उन्हें बेच देगा?", [('coins', 'glow'), ('coins+', ''), ('alluri@.5,.3+', '')], 'tense', True),
 ("गाँव वालों को लालच भी दिया गया, और सज़ा भी। फिर भी ज़्यादातर ने, उन्हें नहीं सौंपा।", [('burnt', 'hush'), ('tribe@.5,.4+', ''), ('burnt+', '')], 'sad', False),
 ("क़रीब दो साल लड़ाई चली। अंग्रेज़ों का ख़र्च, चालीस लाख रुपये से भी ज़्यादा।", [('jungle@.5,.4+', ''), ('coins@.5,.4+', '')], 'rise', False),
 ("अप्रैल उन्नीस सौ चौबीस में, नया अफ़सर रदरफ़ोर्ड आया। उसने गाँव वालों पर ज़ुल्म किए।", [('officer', ''), ('officer+', ''), ('burnt@.5,.4+', 'hush')], 'threat', True),
 ("मक़सद एक था, राजू का पता। पहाड़ों पर घेरा कसता गया।", [('capture', ''), ('capture+', '')], 'tense', False),
 ("मई उन्नीस सौ चौबीस। चिंतापल्ली के जंगलों में, राजू अंग्रेज़ों के हाथ आ गए।", [('capture@.5,.4+', 'hush'), ('decide+', '')], 'sad', True),
 ("कैसे पकड़े गए, इस पर किस्से अलग अलग हैं। कोई धोखा कहता है, कोई ख़ुद सामने आना।", [('sadhu@.5,.3+', ''), ('hook@.5,.3+', '')], 'mystery', False),
 ("सात मई उन्नीस सौ चौबीस को, उन्हें एक पेड़ से बाँधकर, गोली मार दी गई।", [('tree', 'hush'), ('tree+', '')], 'sad', True),
 ("उम्र, सत्ताईस भी नहीं। उनकी समाधि कृष्णदेवीपेटा में है।", [('tomb', 'glow'), ('tomb+', '')], 'sad', False),
 ("आज आंध्र प्रदेश में, उनके नाम पर एक ज़िला है। उनका जन्मदिन, चार जुलाई, राज्य उत्सव है।", [('statue', 'glow'), ('statue+', ''), ('forest', '')], 'warm', False),
 ("उनकी लड़ाई सिर्फ़ आज़ादी की नहीं थी। जंगल पर, जंगल के लोगों के हक़ की भी थी।", [('forest+', 'glow'), ('alluri@.5,.25+', '')], 'rise', False),
 ("आपके हिसाब से, जंगल पर पहला हक़ किसका होना चाहिए? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
