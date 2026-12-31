"""अनसुने योद्धा: नूर इनायत ख़ान, गुप्त नाम मेडलीन (पेरिस 1943, दाख़ाऊ 1944). International story with an Indian link. Same LINES/P format as tirot.py.
Sources: CWGC 'Section Officer Noor Inayat Khan' (with the London Gazette citation: first woman wireless operator sent into occupied France, 16 June 1943; refused to leave her post; betrayed after about three and a half months;
twice tried to escape; Karlsruhe, then Pforzheim; Dachau, killed on the morning of 13 September 1944, aged 30; raised to believe in non-violence); South Asian Heritage Trust (born 1 January 1914 in Moscow, Sufi father Hazrat Inayat Khan, American mother;
Suresnes near Paris; WAAF November 1940; SOE 1942; Madeleine, Prosper network; captured 13 October 1943; Pforzheim in chains, ten months; Dachau with three other women agents; last word 'Liberte'; Croix de Guerre 1946, George Cross 1949;
bronze bust in Gordon Square 2012, first memorial in Britain to an Asian woman); Historic UK (Tipu Sultan descent through her father, Twenty Jataka Tales 1939, Sufi non-violence, WAAF November 1940, flown 16 June 1943, betrayed by a Frenchwoman,
at least two escape attempts, solitary confinement in chains at Pforzheim, Dachau, George Cross); Spartacus Educational (Tipu Sultan, Jataka Tales 1939, flown with Diana Rowden and Cecily Lefort, refused order to return as the only operator left,
her messages found and used by the Germans); New Forest and Hampshire Wartime Association (Tipu Sultan, Beaulieu, instructors doubted her, Prosper arrests weeks after arrival, betrayed October 1943, two escape attempts from 84 Avenue Foch,
chains and solitary confinement, Dachau, Liberte, George Cross and Croix de Guerre); English Heritage and historylearningsite via search ('highly dangerous' at Pforzheim; roof escape attempt with two others, November 1943).
Hedged: her last word ('कहा जाता है', second-hand account); the Germans using her notebook to send false messages ('बताया जाता है'); 'about ten months' ('करीब').
Left out because disputed or unverifiable: who betrayed her and for how much (Renee Garry is only alleged), the exact transfer day (11 or 12 September), the night of torture and the manner of death (death shown only by four candles and a dove),
the 'princess' title, the harp, hair dye, Vera Atkins and her brother's warnings, the 2014 stamp, the Lysander type of plane, any quotes of hers. No swastikas or Nazi symbols in any picture.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a gentle woman raised on non-violence, alone with a hidden radio in enemy Paris, one slip and all is over (lines 0-1);
question = will she hold out (line 0), reopened by the instructors' doubt (11) and 'will she break now?' (25), answered: not one secret (26);
head fake = her network is arrested and London orders her home, she refuses and stays as the last operator (16-17, real); second = she reaches the roof, but is caught both times (22-23, real);
re-hooks = lines 7, 11, 16, 21, 25."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'नूर इनायत ख़ान', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'टीपू की वंशज\\Nब्रिटिश जासूस?'
CARDS = {}
KEYS = {'जासूस', 'अहिंसा', 'रेडियो', 'शक', 'मेडलीन', 'मना', 'धोखा', 'ज़ंजीरें', 'राज़', 'आज़ादी'}
TITLES = [('मेडलीन', 'गुप्त नाम: मेडलीन', 'slide'), ('पहली', 'पहली रेडियो ऑपरेटर', 'slide'), ('मना', 'लौटने से इनकार', 'punch'), ('राज़', 'एक भी राज़ नहीं', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'अहिंसा में पली नूर का फ़ैसला सही था?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1940s occupied france, paris, second world war era, historical, single image, no text, no letters, no writing, no symbols, no flags")
NOOR = "young indian woman of the 1940s, adult about twenty nine, light brown skin, dark brown eyes, short wavy dark brown hair, calm gentle face"
COAT = "grey wool coat and dark beret"
WAAF = "blue-grey 1940s british air force women's uniform and cap"
P = {
 'hook':     (f"solo, {NOOR}, {COAT}, close-up face, wearing radio headphones, listening intently, dim attic room, warm lamp light from the side, brave eyes, head near the top, full frame picture, soft shadow at the bottom", 7201),
 'tipu':     ("solo, an 18th century indian sultan, adult man, light brown skin, black moustache, green and gold robe, jeweled turban, sitting on a throne with tiger head carvings, regal, painting style", 7202),
 'moscow':   ("a snowy street of old moscow in 1914, onion-domed church, a horse sleigh, warm windows, evening, no humans visible", 7203),
 'father':   ("solo, indian sufi musician of the 1920s, adult man about forty, light brown skin, long dark beard, long wavy hair, cream robe, playing a long-necked indian string instrument, peaceful closed eyes", 7204),
 'home':     ("a white two-storey house with a garden and tall trees on a hill near paris, 1930s, soft morning light, no humans", 7205),
 'writer':   (f"solo, {NOOR}, younger, plain blue dress, writing at a wooden desk beside a window, drawings of animals spread around, lamp light, gentle smile", 7206),
 'book':     ("an open old illustrated children's storybook on a wooden table with painted pictures of a monkey and a deer in a forest, warm light, no humans", 7207),
 'tanks':    ("a column of grey 1940 army tanks rolling down a french country road lined with poplar trees, dust, grey sky, seen from far, no flags", 7208),
 'harbour':  ("a crowded old steamship leaving a french harbour in 1940, many refugees on deck, grey sea, gulls, seen from the dock", 7209),
 'waaf':     (f"solo, {NOOR}, {WAAF}, sitting at a radio desk with headphones, writing on a pad, 1940s wartime office, daylight", 7210),
 'morse':    ("close-up of a slim hand tapping a brass morse key on a wooden desk, wires, lamp light, no face", 7211),
 'officer':  ("solo, british officer of the 1940s, middle-aged man, pale skin, grey moustache, tweed jacket, reading a file at a desk with a doubtful frown, office, lamp", 7212),
 'file':     ("a plain beige paper file folder on a desk with a small black and white photo clipped to it, a pen, lamp light, no humans", 7213),
 'plane':    ("a small black single-engine plane landing in a dark french field at night under a full moon, three small torch lights on the grass, no humans visible", 7214),
 'paris':    ("a paris street in 1943, grey sky, few people in long coats, bicycles, an army truck parked by a cafe, the eiffel tower far away, no flags, no symbols", 7215),
 'radio':    ("an open brown suitcase with a 1940s radio set inside on a table in a small attic room, headphones, a long antenna wire to the window, no humans", 7216),
 'attic':    (f"solo, {NOOR}, {COAT}, tapping a morse key at a suitcase radio by a small attic window at night, headphones, tense face, lamp", 7217),
 'arrests':  ("a black 1940s car parked at night on a wet paris street, men in long dark coats and hats standing beside it, rain, seen from far away", 7218),
 'alone':    (f"solo, {NOOR}, {COAT}, walking alone along a wet paris street at night carrying a small brown suitcase, rain, lamp posts, seen from the side", 7219),
 'van':      ("a dark 1940s van with a round antenna loop on its roof driving slowly down an empty paris street at night, fog, no humans visible", 7220),
 'note':     ("close-up of a gloved hand passing a folded paper note under a small cafe table, 1940s, dim light", 7221),
 'empty':    ("an empty attic room with an open window, curtain blowing, a suitcase radio left open on the table, a chair knocked over, grey dawn, no humans", 7222),
 'roof':     ("paris rooftops and chimneys at night, searchlight beams in the sky, a small open skylight, no humans", 7223),
 'notebook': ("a small open notebook with neat lines of handwriting and a pencil on a dark desk, lamp light, no humans", 7224),
 'cell':     ("a small stone prison cell with a high barred window, a thin beam of light, an iron chain lying on the floor, no humans", 7225),
 'prisoner': (f"solo, {NOOR}, plain grey dress, sitting on a wooden bench in a dim stone cell, hands in her lap, calm brave face, light from a high window", 7226),
 'train':    ("a railway track disappearing into fog at dawn, autumn trees, cold light, no humans", 7227),
 'candles':  ("four white candles burning on a stone ledge, soft dawn light, quiet, no humans", 7228),
 'dove':     ("a white dove flying up into a pale golden dawn sky above a dark fence, rays of light, no humans", 7229),
 'medals':   ("a silver cross medal on a dark blue ribbon and a bronze cross medal on a red and green striped ribbon, lying on dark velvet, soft light, no humans", 7230),
 'bust':     ("present day, a bronze bust of a young woman with short wavy hair on a stone pedestal in a green london garden square, flowers in front, morning light", 7231),
 'end':      (f"solo, {NOOR}, {COAT}, waist-up, standing on a paris bridge at dawn, looking at the viewer, calm brave smile, wind, river and old buildings behind", 7232),
}
LINES = [
 ("टीपू सुल्तान की वंशज, नाज़ियों के पेरिस में जासूस। अहिंसा में पली ये लड़की, क्या टिक पाएगी?", [('hook', 'glow'), ('tipu', 'flash'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("दुश्मन के शहर में, एक छुपा रेडियो। एक चूक, और सब ख़त्म।", [('attic', ''), ('van', 'hush'), ('radio', '')], 'tense', True),
 ("ये कहानी है नूर इनायत ख़ान की। जन्म, उन्नीस सौ चौदह, मॉस्को में।", [('end', ''), ('moscow', ''), ('moscow+', '')], 'history', False),
 ("पिता इनायत ख़ान, भारत के सूफ़ी संगीतकार और गुरु थे। माँ, अमेरिका की थीं।", [('father', 'glow'), ('father+', '')], 'history', False),
 ("और पिता के वंश से, नूर, मैसूर के टीपू सुल्तान की वंशज थीं।", [('tipu+', 'glow'), ('tipu@.5,.3+', ''), ('end@.5,.3+', '')], 'history', True),
 ("परिवार पेरिस के पास बस गया। घर में सूफ़ी सीख थी, किसी से नफ़रत नहीं, हिंसा नहीं।", [('home', ''), ('home+', ''), ('father@.5,.4+', 'glow')], 'warm', False),
 ("नूर बच्चों के लिए कहानियाँ लिखती थीं। उन्नीस सौ उनतालीस में, जातक कथाओं की उनकी किताब छपी।", [('writer', ''), ('book', 'glow'), ('book+', '')], 'warm', False),
 ("फिर उन्नीस सौ चालीस में, जर्मन फ़ौज फ़्रांस में घुस आई। परिवार, इंग्लैंड पहुँच गया।", [('tanks', 'dust'), ('tanks+', 'shake'), ('harbour', '')], 'threat', True),
 ("अहिंसा में पली नूर के सामने, मुश्किल सवाल था। फिर भी उन्होंने, इस लड़ाई में मदद का फ़ैसला किया।", [('writer@.5,.3+', 'hush'), ('harbour+', ''), ('end', '')], 'tense', False),
 ("नवंबर उन्नीस सौ चालीस में, वो वायुसेना की महिला शाखा में गईं, और रेडियो चलाना सीखा।", [('waaf', ''), ('morse', ''), ('waaf+', '')], 'rise', False),
 ("उनकी अच्छी फ़्रेंच देखकर, एक गुप्त संस्था ने उन्हें चुना। उसका काम था, दुश्मन के इलाक़े में एजेंट भेजना।", [('file', ''), ('file+', ''), ('waaf@.5,.3+', '')], 'mystery', True),
 ("ट्रेनिंग में कुछ अफ़सरों को शक था। इतनी शांत और कोमल लड़की, ये ख़तरनाक काम कर पाएगी?", [('officer', ''), ('officer+', 'hush')], 'tense', True),
 ("पर नूर डटी रहीं। उनका गुप्त नाम रखा गया, मेडलीन।", [('file@.5,.4+', 'glow'), ('hook', 'flash')], 'mystery', True),
 ("सोलह जून उन्नीस सौ तैंतालीस। रात में, एक छोटे विमान ने, उन्हें फ़्रांस में उतार दिया।", [('plane', ''), ('plane+', 'speed')], 'night', False),
 ("वो पहली महिला रेडियो ऑपरेटर थीं, जिन्हें कब्ज़े वाले फ़्रांस में भेजा गया।", [('paris', ''), ('paris+', ''), ('attic', 'glow')], 'rise', True),
 ("उनका काम था, पेरिस से लंदन को, कोड में गुप्त संदेश भेजना।", [('radio', ''), ('attic+', ''), ('morse+', '')], 'tense', False),
 ("पर कुछ ही हफ़्तों में, उनके नेटवर्क के ज़्यादातर लोग पकड़े गए। अब नूर क्या करेंगी?", [('arrests', 'flash'), ('arrests+', 'hush'), ('alone@.5,.3', '')], 'threat', True),
 ("लंदन ने लौटने को कहा। नूर ने मना कर दिया। अब पेरिस में, रेडियो चलाने वाली, सिर्फ़ वही बची थीं।", [('alone', ''), ('alone+', ''), ('hook@.5,.3+', 'glow')], 'rise', True),
 ("वो बार बार ठिकाने बदलतीं, और संदेश भेजती रहीं।", [('alone@.5,.4+', 'speed'), ('attic', ''), ('radio+', '')], 'tense', False),
 ("दुश्मन की गाड़ियाँ, सड़कों पर रेडियो के सिग्नल ढूँढती घूमती थीं।", [('van', ''), ('van+', 'hush')], 'night', False),
 ("फिर अक्टूबर उन्नीस सौ तैंतालीस में, किसी ने धोखा दिया, और दुश्मन को उनका पता बता दिया।", [('note', 'flash'), ('note+', '')], 'threat', True),
 ("तेरह अक्टूबर को, नूर पकड़ी गईं। पर कहानी, यहाँ ख़त्म नहीं हुई।", [('empty', 'hush'), ('empty+', '')], 'sad', True),
 ("कैद में, उन्होंने दो बार भागने की कोशिश की। एक बार तो, दो साथियों के साथ, छत तक पहुँच गईं।", [('roof', 'speed'), ('roof+', ''), ('roof@.5,.4+', '')], 'night', True),
 ("दोनों बार, वो फिर पकड़ी गईं।", [('cell', 'hush'), ('cell+', '')], 'sad', False),
 ("बताया जाता है, उनकी नोटबुक में पुराने संदेश मिले, और दुश्मन ने लंदन को झूठे संदेश भेजे।", [('notebook', ''), ('notebook+', ''), ('morse@.5,.5+', 'hush')], 'mystery', False),
 ("फिर उन्हें जर्मनी की एक जेल भेजा गया, बहुत ख़तरनाक क़ैदी मानकर। क्या अब वो टूटेंगी?", [('train', ''), ('cell@.5,.4+', ''), ('prisoner', '')], 'sad', True),
 ("करीब दस महीने, अकेली कोठरी और ज़ंजीरें। फिर भी, उन्होंने एक भी राज़ नहीं खोला।", [('prisoner+', 'hush'), ('cell', ''), ('prisoner@.5,.3+', 'glow')], 'sad', True),
 ("सितंबर उन्नीस सौ चौवालीस में, तीन और महिला एजेंटों के साथ, उन्हें दाख़ाऊ कैंप ले जाया गया।", [('train+', 'hush'), ('train@.5,.6+', '')], 'sad', False),
 ("तेरह सितंबर की सुबह, वहीं, चारों की ज़िंदगी ख़त्म कर दी गई।", [('candles', 'hush'), ('candles+', '')], 'sad', False),
 ("कहा जाता है, नूर का आख़िरी शब्द था, लिबर्ते। यानी, आज़ादी।", [('dove', 'glow'), ('dove+', 'sparkle')], 'rise', True),
 ("तब उनकी उम्र, सिर्फ़ तीस साल थी।", [('candles@.5,.5+', 'hush'), ('end@.5,.3+', '')], 'sad', False),
 ("बाद में फ़्रांस ने, उन्हें युद्ध का सम्मान दिया, क्रोआ द गेर।", [('medals', 'glow'), ('medals@.7,.5+', '')], 'warm', False),
 ("और उन्नीस सौ उनचास में, ब्रिटेन ने, बहादुरी का बड़ा सम्मान, जॉर्ज क्रॉस।", [('medals@.3,.5+', 'sparkle'), ('medals+', '')], 'warm', False),
 ("दो हज़ार बारह में, लंदन में उनकी कांसे की मूर्ति लगी। ब्रिटेन में, किसी एशियाई महिला की पहली यादगार।", [('bust', 'glow'), ('bust+', ''), ('bust@.5,.3+', '')], 'warm', False),
 ("एक भारतीय सूफ़ी की बेटी, जिसने अहिंसा सीखी, पर ज़ुल्म के आगे सिर नहीं झुकाया।", [('end', 'glow'), ('end+', '')], 'rise', False),
 ("अहिंसा में पली नूर का, ये फ़ैसला, आपको सही लगता है? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
