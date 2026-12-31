"""रानी गाइदिन्ल्यू (1915-1993), मणिपुर की रोंगमेई नागा स्वतंत्रता सेनानी. Same LINES/P format as adalaj.py.
Sources: Wikipedia articles Rani Gaidinliu and Haipou Jadonang; Live History India (Aditi Shah, 2017); The Better India; Eastern Mirror Nagaland (on Jadonang); Prime Minister's Office and Sentinel Assam (2015 centenary, coin, as search extracts); aviation-defence-universe (Coast Guard ship, 2016); Padma Awards gazette 1982 (Padma Bhushan).
Ages hedged with 'करीब': the usual accounts say 13 when she joined and 16 when she was jailed; by the usual birth date, 26 January 1915, she was about 12 in 1927 and 17 in October 1932.
Hedged: Jadonang's guilt (convicted over the deaths of four traders, his supporters say falsely); her own charge (murder and abetment, she denied a part in the attack on the post and in building the fort); followers seeing a goddess in her.
Left out because disputed or unverifiable: the other birth date (26 October 1915), the 500 rupee reward, 'tortured in jail', her speeches in quotation marks, who led the Hangrum attack, the killing of the Kuki watchman and the tension with Kukis,
numbers of fighters and of executed followers, exact release day (1946 or 1947), her stand on conversion and the later religious and party disputes about her, the prophecies and magic stories, the 2010 date for the ship.
She is a minor until the jail years: always fully clothed in shawl and long skirt, never hurt or handled by anyone in a picture; arrest, trial and jail are shown by lanterns, doors, hills and letters.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = her freedom at sixteen (line 0); question = why was the empire afraid of a girl (line 0), how long can she hide (13); head fake = the movement was thought finished, then she steps forward (8, real); re-hooks = lines 8, 13, 18, 22."""
EP, TITLE, NEXT = 'पूरी कहानी', 'रानी गाइदिन्ल्यू', 'अगली कहानी: कृष्ण का आख़िरी दिन'
HOOK = 'सोलह साल की लड़की\\Nऔर उम्रक़ैद'
CARDS = {}
KEYS = {'नेहरू', 'फाँसी', 'उम्रक़ैद', 'जेल', 'आज़ादी', 'रानी', 'गाइदिन्ल्यू', 'टैक्स', 'क़िला'}
TITLES = [('लगा', 'आंदोलन ख़त्म?', 'slide'), ('माफ़', '10 साल का टैक्स माफ़', 'slide'), ('पकड़ी', 'पकड़ी गईं!', 'punch'), ('नेहरू', 'नेहरू मिलने आए', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'अंग्रेज़ उनसे क्यों डरे?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1930s northeast india, manipur naga hills, historical, single image, no text, no letters, no writing")
GIRL = "naga teenage girl of northeast india, light brown skin, long straight black hair, thick white handwoven shawl with red and black stripes wrapped around her shoulders, long dark woven skirt, bead necklace, dignified"
WOMAN = "naga woman of northeast india, adult woman of about thirty, light brown skin, black hair tied back, thick white handwoven shawl with red and black stripes, long dark woven skirt, bead necklace, dignified"
OLD = "old naga woman of northeast india, about seventy, light brown skin, wrinkled kind face, grey hair, thick white handwoven shawl with red and black stripes, bead necklace, dignified"
JADO = "naga leader, adult man of about twenty-five, light brown skin, short black hair, red and black handwoven shawl over a white shirt, bead necklace"
VILLAGE = "naga hill village of bamboo and thatch houses with steep roofs on a green ridge"
P = {
 'hook':    ("solo, naga teenage girl of northeast india, light brown skin, natural round face, bare forehead, long straight black hair, thick white handwoven shawl with red and black stripes wrapped around her shoulders, bead necklace, dignified, bust portrait, detailed expressive face, fearless calm eyes looking at the viewer, soft daylight on her face, misty blue hills and storm clouds behind her, full frame picture", 7041),
 'hills':   ("endless blue-green forested hills with white mist in the valleys, sunrise, aerial wide shot, no humans", 7002),
 'village': (f"{VILLAGE}, smoke from kitchen fires, morning mist, wide shot, no humans", 7003),
 'girl':    (f"solo, {GIRL}, standing on a grassy hilltop, seen from behind, looking over misty hills, wind, morning light", 7004),
 'basket':  ("solo, naga teenage girl of northeast india, light brown skin, natural round face, bare forehead, long straight black hair, thick white handwoven shawl with red and black stripes wrapped around her shoulders, bead necklace, dignified, long dark woven skirt, walking on a hill path with a bamboo basket on her back, gentle smile, bright sunlight on her face, terraced green fields", 7045),
 'jado':    (f"solo, {JADO}, standing on a rock and speaking, one hand raised, evening sky, hills behind, low angle", 7006),
 'gather':  ("crowd of adult naga villagers in red, black and white handwoven shawls sitting around a big bonfire at night, bamboo houses behind, seen from a distance", 7007),
 'shrine':  ("a simple bamboo and thatch prayer house on a green hilltop, a small fire burning in front of it, golden sunrise, no humans", 7008),
 'tax':     ("close-up of old silver coins, a brass ink pot and a thick closed ledger book on a wooden office table, oil lamp light, no humans", 7009),
 'office':  ("solo, a british colonial officer, adult man, pale skin, brown moustache, khaki uniform, sitting behind a wooden desk in a dim office, worried face, oil lamp, front view", 7010),
 'lamp':    ("a small clay oil lamp just gone out on a stone, a thin line of smoke rising, dark river and dawn sky behind, quiet, no humans", 7011),
 'lead':    ("solo, naga teenage girl of northeast india, light brown skin, natural round face, bare forehead, long straight black hair, thick white handwoven shawl with red and black stripes wrapped around her shoulders, bead necklace, dignified, detailed determined face, standing beside a bonfire at night, warm firelight on her face, dark hills behind, waist-up", 7052),
 'path':    ("a narrow muddy path going into a dark misty bamboo forest, moonlight, footprints in the mud, no humans", 7014),
 'search':  ("a line of adult soldiers in khaki uniforms and wide hats with lanterns walking up a forest hill path at night, seen from far behind, mist", 7015),
 'notice':  ("a blank sheet of paper nailed to a wooden post in a hill village, rain, grey sky, bamboo houses blurred behind, no humans", 7016),
 'shelter': ("solo, an old naga woman, wrinkled face, red and black handwoven shawl, closing the bamboo door of her house at night, a finger on her lips, firelight inside", 7017),
 'post':    ("a small wooden army post with a watch tower on a misty hill ridge, dark clouds, tense, seen from far, no humans", 7018),
 'fort':    ("a half-built wooden stockade of tall sharpened logs on a hilltop, piles of timber and ropes, misty dawn, no humans", 7019),
 'dawn':    ("many small lantern lights moving up a dark hill towards a sleeping bamboo village at dawn, blue mist, seen from far, no faces", 7020),
 'court':   ("an empty colonial courtroom, high wooden judge chair, a small wooden railing stand in front, one ray of light from a high window, dust, no humans", 7021),
 'door':    ("a heavy closed iron prison door with a small barred window in a thick stone wall, one ray of light on the floor, no humans", 7022),
 'window':  ("view through a small barred prison window, green misty hills and one flying bird far away, soft light, no humans", 7023),
 'nehru':   ("solo, indian national leader, adult man of about forty-seven, light brown skin, clean-shaven, white gandhi cap, white kurta, dark sleeveless waistcoat, walking in a stone prison corridor, thoughtful face, soft light", 7024),
 'letter':  ("close-up of a folded letter, an envelope and a fountain pen on a wooden desk, warm lamp light, a window with rain behind, no humans", 7025),
 'free':    (f"solo, {WOMAN}, walking out of a big open stone gate into bright morning sunlight, peaceful face, front view", 7026),
 'elder':   (f"solo, {OLD}, close-up face, gentle proud smile, green hills behind, golden evening light", 7027),
 'ship':    ("a modern grey-white armed coast guard patrol vessel, narrow fast hull, one gun on the front deck, radar mast, a diagonal blue and orange stripe on the hull, cutting through big waves on a blue sea, side view, no humans", 7068),
}
LINES = [
 ("सोलह साल की लड़की से, अंग्रेज़ सरकार क्यों डरी? इतनी, कि उसे उम्रक़ैद दे दी।", [('hook', 'glow'), ('door', ''), ('hook', 'glow')], 'hook', True),
 ("मणिपुर के पहाड़ों में, उन्नीस सौ पंद्रह में, गाइदिन्ल्यू का जन्म हुआ। रोंगमेई नागा समुदाय में।", [('hills', ''), ('village', ''), ('basket', '')], 'history', False),
 ("उनके रिश्ते के भाई जादोनांग ने, हेराका आंदोलन शुरू किया। यानी पुरखों के धर्म को बचाना, और सुधारना।", [('jado', 'glow'), ('shrine', 'glow'), ('shrine+', '')], 'history', False),
 ("जादोनांग का एक और सपना था, अंग्रेज़ों से आज़ाद, नागा लोगों का अपना राज।", [('gather', 'glow'), ('jado@.5,.3+', '')], 'rise', False),
 ("करीब तेरह साल की उम्र में, गाइदिन्ल्यू इस आंदोलन से जुड़ गईं।", [('girl', ''), ('girl+', 'glow')], 'rise', True),
 ("फिर उन्नीस सौ इकतीस में, अंग्रेज़ों ने जादोनांग को पकड़ लिया।", [('office', ''), ('office+', '')], 'threat', False),
 ("उन पर चार व्यापारियों की हत्या का मुक़दमा चला। उनके समर्थक कहते हैं, आरोप झूठा था।", [('court', ''), ('court+', 'dust')], 'tense', False),
 ("उनतीस अगस्त को, उन्हें फाँसी दे दी गई।", [('lamp', 'hush'), ('lamp+', 'hush')], 'sad', True),
 ("अंग्रेज़ों को लगा, आंदोलन ख़त्म। पर अब आगे आई, करीब सोलह साल की गाइदिन्ल्यू।", [('hills+', ''), ('lead', 'glow'), ('lead+', 'glow')], 'rise', True),
 ("उन्होंने लोगों से कहा, अंग्रेज़ सरकार को टैक्स मत दो।", [('tax', ''), ('tax+', '')], 'rise', False),
 ("कई गाँव उनके साथ खड़े हो गए। कुछ लोग उनमें, देवी का रूप देखते थे।", [('gather+', 'glow'), ('lead@.5,.3+', 'glow')], 'rise', False),
 ("अब सरकार ने खोज शुरू की। असम राइफल्स के जवान, पहाड़ों में भेजे गए।", [('search', ''), ('search+', '')], 'threat', True),
 ("ऐलान हुआ, जो गाँव उनका पता देगा, उसका दस साल का टैक्स माफ़।", [('notice', 'rain'), ('notice+', 'rain')], 'threat', False),
 ("पर वो गाँव गाँव घूमती रहीं, आज के असम, नागालैंड और मणिपुर में। पर कब तक?", [('path', ''), ('shelter', 'glow'), ('shelter+', '')], 'night', False),
 ("उन्नीस सौ बत्तीस में, उनके साथियों और असम राइफल्स के बीच, दो बार टक्कर हुई।", [('post', 'flash'), ('post+', 'dust')], 'threat', False),
 ("अक्टूबर में वो पुलोमी गाँव पहुँचीं। वहाँ साथी, लकड़ी का क़िला बना रहे थे।", [('fort', ''), ('fort+', '')], 'tense', False),
 ("क़िला अधूरा था। सत्रह अक्टूबर को, फ़ौज अचानक आ पहुँची, और गाइदिन्ल्यू पकड़ी गईं।", [('dawn', ''), ('dawn+', ''), ('fort@.5,.4+', 'hush')], 'threat', True),
 ("इंफाल में, करीब दस महीने मुक़दमा चला। आरोप था, हत्या में मदद का। सज़ा मिली, उम्रक़ैद।", [('court@.5,.4+', ''), ('door+', 'hush'), ('door@.5,.4', 'hush')], 'sad', True),
 ("गुवाहाटी, शिलांग, आइज़ोल, तुरा। जेलें बदलती रहीं, और साल गुज़रते रहे। क्या दुनिया उन्हें भूल गई थी?", [('window', ''), ('window+', '')], 'sad', False),
 ("उन्नीस सौ सैंतीस में, जवाहरलाल नेहरू, शिलांग जेल में उनसे मिले।", [('nehru', ''), ('nehru@.5,.2+', '')], 'warm', False),
 ("नेहरू ने उन्हें पहाड़ों की बेटी कहा, और नाम दिया, रानी।", [('girl@.5,.3+', 'glow'), ('hook@.5,.45+', 'glow')], 'rise', True),
 ("उनकी रिहाई के लिए, नेहरू ने ब्रिटेन की एक सांसद को चिट्ठी लिखी।", [('letter', ''), ('letter+', '')], 'warm', False),
 ("जवाब आया, नहीं। उन्हें छोड़ा, तो फिर अशांति हो सकती है।", [('office@.5,.3+', ''), ('window@.5,.4+', 'hush')], 'tense', False),
 ("करीब चौदह साल बाद, आज़ादी के समय, जेल का दरवाज़ा खुला।", [('free', 'glow'), ('free+', 'glow')], 'rise', True),
 ("पर अपने गाँव लौटने की इजाज़त, उन्नीस सौ बावन में मिली।", [('village@.5,.4+', ''), ('basket@.5,.4+', '')], 'warm', False),
 ("वो आगे भी, अपने लोगों के हक़ के लिए लड़ती रहीं। उन्नीस सौ बयासी में, पद्म भूषण मिला।", [('elder', 'glow'), ('elder+', 'sparkle')], 'rise', False),
 ("उन्नीस सौ तिरानवे में उनका निधन हुआ। आज तटरक्षक बल का एक जहाज़, उनके नाम पर है।", [('hills@.5,.4', 'hush'), ('ship', ''), ('ship+', '')], 'rise', False),
 ("क्या आपने रानी गाइदिन्ल्यू का नाम, पहले कभी सुना था? कमेंट में बताइए।", [('elder@.5,.3+', 'glow'), ('hook', 'glow')], 'end', False),
]
