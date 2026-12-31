"""हम्पी / विजयनगर, कर्नाटक: अमीर राजधानी, और 1565 की लड़ाई के बाद उसका उजड़ना. Same LINES/P format as adalaj.py.
Sources: R. Sewell, A Forgotten Empire (1900), which translates Domingo Paes and quotes Abdur Razzaq, Firishta, Couto and Federici; UNESCO World Heritage list 241 and the Ministry of Culture page; Wikipedia articles Hampi, Battle of Talikota and Rama Raya
(citing R. Eaton, R. Thapar, B. Stein, S. Subrahmanyam); abstract of Lycett and Morrison, 'The Fall of Vijayanagara Reconsidered', JESHO 56 (2013).
Hedged with 'माना जाता है' / 'लिखते हैं' / 'कहते हैं': among the largest and richest cities; Rama Raya's wife calling the Bijapur sultan her son (Firishta); 550 elephants of treasure and local robbers coming first (Couto); the war being political (many modern historians);
five or six months of looting (sources differ); the uneven damage (Lycett and Morrison; older books say the whole city was destroyed).
Travellers' words are given in short paraphrase: Razzaq 'the eye has never seen a place like it', Paes 'as large as Rome', Federici 'the houses stand still, but empty'.
Left out because disputed or unverifiable: army sizes and the count of the dead, population figures, 'second largest city in the world', Rama Raya's exact age (about 80 or 96), who killed him, the two Muslim commanders said to have changed sides,
the exact battlefield, the names of the communities Couto blames for looting, the outrages each side is accused of, the hen's-egg diamond, the claim that gold was sold in heaps on the street.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = one of the richest cities of its time (line 2); question = why did it go empty (line 0), who will save it (14); head fake = the old books say all was destroyed, new finds say otherwise (19, real); re-hooks = lines 2, 8, 14, 18."""
EP, TITLE, NEXT = 'पूरी कहानी', 'हम्पी', 'अगली कहानी: गोपी तालाब'
HOOK = 'रोम जैसा शहर\\Nखाली क्यों हुआ?'
CARDS = {}
KEYS = {'खाली', 'आग', 'तोपें', 'ख़ज़ाना', 'लूट', 'राजधानी', 'सत्ता', 'शहर', 'रोम', 'सुल्तानों'}
TITLES = [('रोम', 'रोम जितना बड़ा', 'slide'), ('मिला', '4 सुल्तान एक साथ', 'punch'), ('पकड़े', 'राम राय पकड़े गए', 'punch'), ('खोज', 'नई खोज क्या कहती है?', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आपके हिसाब से असली वजह क्या?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 16th century south india, vijayanagara, granite temples and huge boulders, historical, single image, no text, no letters, no writing")
RAMA = "old south indian ruler, adult man of about eighty, brown skin, white moustache, round wrapped gold silk turban with a jewel, pearl necklaces, white and gold silk robe, proud eyes"
SULTAN = "deccan sultan, adult man, light brown skin, short black beard, white turban with a jewel, long green silk coat, gold sash"
PAES = "portuguese traveller, adult man, short brown beard, black velvet cap, dark red 16th century doublet, white collar"
PERSIAN = "persian envoy, adult man, long black beard, large white turban, long blue robe"
CITY = "vast 16th century south indian city of white houses, granite temples with tall tiered gopuram towers, palm groves and water channels between boulder hills"
RUINS = "ruins of old granite halls and pillars among huge rounded boulders"
P = {
 'hook':    ("solo, old south indian king, adult man of about eighty, brown skin, white moustache, gold silk turban with a jewel, pearl necklaces, white and gold silk robe, stern eyes looking at the viewer, waist-up, his head near the top of the picture, behind him carved south indian temple towers under an orange smoky sky, full frame picture", 6841),
 'ruins':   ("wide view of ruins of an old south indian city, rows of broken carved granite pillars without a roof, dry grass, a wide empty stone street, a low rocky hill covered with small brown boulders behind, one tiered temple tower far away, sunrise, no humans", 6893),
 'river':   ("a wide calm river winding between hills of huge rounded granite boulders, a round basket boat on the water, palm trees, small stone shrines on the bank, morning mist, no humans", 6803),
 'city':    (f"aerial view of a {CITY}, golden evening light, epic wide shot, no humans", 6804),
 'gate':    (f"solo, {PERSIAN}, seen from behind, riding a horse towards a giant granite city gate with thick stone walls, morning sun, low angle", 6805),
 'paes':    (f"solo, {PAES}, standing on a granite boulder hilltop, seen from behind, looking down at a {CITY}, bright daylight", 6807),
 'market':  ("busy broad 16th century south indian market street, crowd of brown-skinned men in white dhotis and women in bright sarees, pillared stone shops on both sides, tall temple tower at the end, warm light", 6808),
 'gems':    ("close-up of small heaps of red rubies, green emeralds, clear diamonds and white pearls on a dark cloth at a market stall, sparkling sunlight, no humans", 6809),
 'guard':   ("solo, a royal guard, adult indian muslim man, trimmed black beard, white turban, long white tunic, round shield and spear, standing proudly before a carved granite palace gate, front view", 6811),
 'faiths':  ("an old indian street at morning, on the left a small carved granite hindu temple, on the right a small white indian mosque with one big round onion dome, golden crescent moon on top and two tall slim minarets, pigeons flying, no humans", 6891),
 'court':   (f"solo, {RAMA}, sitting on a carved gold throne in a pillared granite hall, oil lamps, front view, powerful", 6813),
 'crown':   ("a gold crown lying on a red velvet cushion on a stone seat in a dark empty pillared hall, one ray of light, no humans", 6814),
 'fort':    ("a huge 16th century deccan fort on a dry plateau, round stone bastions, domes and minarets inside the walls, green flags, dramatic clouds, wide shot, no humans", 6815),
 'chess':   ("close-up of an old ivory and dark wood chess set on a carved table, a king piece in front, oil lamp light, dark background, no humans", 6816),
 'visit':   ("a deccan sultan in a white turban and long green silk coat, adult man, bowing with folded hands, in front of him an old south indian queen, brown skin, wrinkled kind face, white hair, red silk saree covering her fully, gold jewellery, raising one hand in blessing, palace hall, lamps", 6857),
 'league':  ("two pairs of adult indian sultans facing each other across a low table with a map, four men, dark beards, jewelled turbans, silk coats, one red, one green, one blue, one yellow, royal tent, lamp light, side view", 6894),
 'army':    ("a huge 16th century indian army with war elephants, horsemen and banners marching across a dry plain near a river, dust clouds, seen from a hill, wide shot", 6819),
 'cannon':  ("a long row of bronze cannons on wooden wheels firing, orange flashes, thick white smoke rolling over a dry plain, side view, dramatic, no humans", 6820),
 'flag':    ("a torn orange royal banner on a broken pole stuck in dry earth, smoke drifting, red sunset, quiet empty plain, no humans", 6821),
 'flee':    ("side view of big indian elephants walking in a line at night, each elephant carrying large wooden chests on its back, riders with burning torches, stone city wall behind, blue moonlight, wide shot", 6862),
 'torches': ("dark silhouettes of a crowd of men with burning torches coming down a boulder hill towards a dark city at night, seen from far, tense", 6823),
 'fire':    ("a wooden royal palace on a high carved stone platform burning at night, big flames, sparks and smoke, no humans", 6824),
 'study':   ("solo, present day, indian archaeologist, adult woman, brown skin, black hair tied back, sun hat, long-sleeved khaki shirt, brushing dust from a carved stone base in an open ruin, bright daylight", 6825),
 'base':    ("a broad low empty stone platform with three square steps, long rows of carved elephants and horses on its sides, dry grass around it, bright sun, blue sky, side view, no humans", 6866),
 'empty':   ("an empty old indian street of white houses with open wooden doors, dry leaves, long shadows, a tiger walking alone down the middle, dusk, no humans", 6827),
 'temple':  ("present day, tall south indian gopuram temple gateway tower of pale cream stone, narrowing tiers with rows of small carved pillars and niches, barrel-shaped roof with a row of small golden finials, blue sky, small adult indian pilgrims in bright sarees and white dhotis walking to its gate, low angle", 6892),
 'chariot': ("a small stone temple shaped like a chariot with big carved granite wheels, standing in an open temple courtyard, golden sunrise, no humans", 6829),
}
LINES = [
 ("रोम जितना बड़ा शहर, अचानक खाली क्यों हो गया? जवाब इतना सीधा नहीं है।", [('hook', 'glow'), ('ruins', 'dust'), ('hook@.5,.42+', 'glow')], 'hook', True),
 ("ये है हम्पी। कर्नाटक में, तुंगभद्रा नदी के किनारे।", [('river', ''), ('river+', '')], 'mystery', False),
 ("पाँच सौ साल पहले, यहाँ विजयनगर साम्राज्य की राजधानी थी। माना जाता है, अपने समय के सबसे अमीर शहरों में। फिर एक लड़ाई ने, सब बदल दिया।", [('city', 'glow'), ('city+', ''), ('market', '')], 'history', False),
 ("चौदह सौ तैंतालीस में, फ़ारस के दूत ने लिखा, ऐसा शहर न आँखों ने देखा, न कानों ने सुना।", [('gate', 'dust'), ('gate+', 'dust'), ('market+', 'glow')], 'history', False),
 ("फिर पुर्तगाली यात्री पाएस ने, पहाड़ी से देखकर लिखा, ये रोम जितना बड़ा लगा।", [('paes', ''), ('paes+', '')], 'warm', False),
 ("बाज़ार में हीरे, माणिक और मोती बिकते थे। और हिंदू, जैन, मुसलमान, सब यहाँ रहते थे।", [('gems', 'sparkle'), ('faiths', 'glow'), ('guard', '')], 'warm', False),
 ("सोलहवीं सदी के बीच में, राजा थे सदाशिव। पर असली ताक़त थी, राम राय के हाथ में।", [('crown', 'glow'), ('court', ''), ('court@.5,.3+', '')], 'tense', True),
 ("उत्तर में दक्कन की सल्तनतें थीं। बीजापुर, अहमदनगर, गोलकुंडा और बीदर।", [('fort', ''), ('fort+', 'dust')], 'tense', False),
 ("ये सुल्तान आपस में लड़ते थे। राम राय कभी एक का साथ देते, कभी दूसरे का।", [('chess', ''), ('chess+', '')], 'tense', False),
 ("इतिहासकार फ़रिश्ता लिखते हैं, राम राय की पत्नी ने, बीजापुर के सुल्तान को बेटा माना था।", [('visit', 'glow'), ('visit+', 'glow')], 'warm', False),
 ("आज के कई इतिहासकार कहते हैं, झगड़ा धर्म का नहीं, सत्ता का था।", [('chess@.5,.3+', 'glow'), ('court+', '')], 'history', True),
 ("राम राय का दबदबा बढ़ता गया। आख़िर चार सुल्तानों ने हाथ मिला लिया।", [('league', ''), ('league+', '')], 'threat', False),
 ("तेईस जनवरी, पंद्रह सौ पैंसठ। कृष्णा नदी के पास, तालीकोटा की लड़ाई हुई।", [('army', 'dust'), ('army+', 'dust')], 'threat', True),
 ("राम राय बहुत बूढ़े थे, फिर भी ख़ुद मैदान में उतरे।", [('hook+', ''), ('army@.5,.4+', 'dust')], 'threat', False),
 ("पर सुल्तानों की तोपें भारी पड़ीं। राम राय पकड़े गए, और मार दिए गए। अब शहर को कौन बचाता?", [('cannon', 'flash'), ('flag', 'hush')], 'sad', True),
 ("शाही परिवार, ख़ज़ाना लेकर निकल गया। कहते हैं, साढ़े पाँच सौ हाथियों पर।", [('flee', ''), ('flee@.5,.8+', '')], 'night', False),
 ("पीछे रह गया शहर। एक पुर्तगाली लेखक के अनुसार, पहले आसपास के लुटेरे आए।", [('gate@.5,.3+', 'hush'), ('torches', ''), ('torches+', '')], 'night', False),
 ("फिर पहुँची, सुल्तानों की फ़ौज। लूट और आग, महीनों चली।", [('fire', 'flash'), ('fire+', 'glow')], 'threat', True),
 ("तो क्या पूरा शहर मिटा दिया गया? पुरानी किताबें कहती हैं, हाँ।", [('ruins@.5,.4', ''), ('ruins+', 'dust')], 'mystery', False),
 ("पर नई खोज कहती है, तबाही हर जगह एक जैसी नहीं थी। ज़्यादा निशाना, शाही इमारतें बनीं।", [('study', ''), ('study+', 'dust'), ('base', '')], 'mystery', True),
 ("दो साल बाद, एक इतालवी यात्री ने लिखा, घर खड़े हैं, पर खाली हैं।", [('empty', 'hush'), ('empty+', 'hush')], 'sad', False),
 ("नए शासक ने शहर बसाना चाहा, पर बसा नहीं। दरबार दक्षिण में, पेनुकोंडा चला गया।", [('crown@.5,.85+', 'hush'), ('flee@.5,.4', '')], 'sad', False),
 ("यानी सिर्फ़ आग नहीं। राजधानी भी चली गई, और रौनक फिर नहीं लौटी।", [('base+', 'dust'), ('flag+', 'hush')], 'sad', True),
 ("फिर भी हम्पी ज़िंदा है। विरुपाक्ष मंदिर में, आज भी पूजा होती है।", [('temple', 'glow'), ('temple+', '')], 'rise', True),
 ("और विट्ठल मंदिर में, पत्थर का रथ आज भी खड़ा है।", [('chariot', 'glow'), ('chariot+', 'glow')], 'rise', False),
 ("उन्नीस सौ छियासी में, यूनेस्को ने हम्पी को विश्व धरोहर माना।", [('river@.5,.4+', ''), ('ruins@.5,.3+', 'glow')], 'rise', False),
 ("आप हम्पी में पहले क्या देखेंगे, पत्थर का रथ, या विरुपाक्ष मंदिर? कमेंट में बताइए।", [('chariot@.5,.4', 'glow'), ('temple@.5,.3+', 'glow'), ('hook', 'glow')], 'end', False),
]
