"""लेपाक्षी 2: दीवार पर आँखों के निशान. Same LINES/P format as d1.py. Sources: South Indian Inscriptions IX-2, ASI epigraphy report 1937-38,
Madras District Gazetteer Anantapur (1905), A. Gopala Rao (1969), D. Hanumantha Rao (1985), UNESCO Tentative List file (2022), The Hindu.
Hedged with 'कहते हैं' / 'लोककथा के अनुसार' / 'कथा' / 'मान्यता है': the temple paid for from the royal treasury, the empty treasury, the king's order, the self-blinding,
the stains as his eyes, 'Virupanna is weeping', the blind man wandering, the wedding of Shiva and Parvati on this spot, work stopping after him,
the village name coming from the eyes.
Left out because disputed: a building year (only 'the 1530s'), the king's coronation day, the name of the punishing king, Virupanna as 'treasurer' or 'governor',
any test of the stains, the exact pillar count (only 'about forty'), the 'largest painting' claim, the exact wall.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = Virupanna's eyes against the king's treasury (line 3, legend); question = whose eyes are these, and is it true (lines 0, 3);
head fake = the inscriptions never mention a punishment (line 15, real); re-hooks = lines 6, 13, 19, 21."""
EP, TITLE, NEXT = 'कहानी 2', 'लेपाक्षी के रहस्य', 'अगली कहानी: अडालज की वाव'
HOOK = 'दीवार पर\\Nकिसकी आँखें?'
CARDS = {}
KEYS = {'आँखें', 'ख़ज़ाना', 'विरुपन्ना', 'दाँव', 'हुक्म', 'शिलालेख', 'सज़ा', 'मनगढ़ंत', 'छत', 'राजा'}
TITLES = [('विरुपन्ना', 'विरुपन्ना', 'slide'), ('खाली', 'ख़ज़ाना खाली', 'punch'), ('पत्थर', 'पत्थर क्या कहते हैं?', 'slide'), ('मनगढ़ंत', 'मनगढ़ंत?', 'punch')]
TARGET = 105
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आँखों की कथा सच है या नहीं?|कमेंट में बताइए'
MUSIC = 1     # score palette (../score.py), set so neighbours in the release order sound different
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 16th century south india, vijayanagara granite temple, historical, single image, no text, no letters, no writing")
VIRUPANNA = "adult south indian nobleman, brown skin, black moustache, tall white conical cap, long white patterned coat, pearl necklace, white ash stripes on forehead"
KING = "adult vijayanagara king, brown skin, black moustache, tall golden conical cap, red and gold silk robe, gold necklaces"
P = {
 'hook':    ("solo, south indian nobleman, adult man, brown skin, thick black moustache, round wrapped white turban with a gold brooch, bare chest with a gold necklace and a white shawl over one shoulder, white dhoti, close-up face high in the frame, both hands covering his eyes, sorrow, warm lamp light on his face, two small dark red stains on the granite wall beside him, plain dark area below, no blood", 6241),
 'marks':   ("close view of an old plain granite block wall, two small rust red stains close together like a pair of eyes high on the wall, soft side light, mysterious, no humans", 6202),
 'temple':  ("a wide low walled south indian granite temple on a flat rocky hill, a stepped pyramid shaped gopuram gateway, small dravidian towers, coconut palms, grey boulders, morning light, blue sky, no humans", 6243),
 'king':    (f"solo, {KING}, sitting on a carved throne in a pillared stone court hall, oil lamps, royal, front view", 6204),
 'virup':   ("solo, south indian nobleman, adult man, brown skin, thick black moustache, round wrapped white turban with a gold brooch, bare chest with a gold necklace and a white shawl over one shoulder, white dhoti, standing on a rocky hill with folded hands, dry valley with granite boulders behind, morning light, calm proud smile, waist-up", 6245),
 'shrine':  ("a small old stone shiva shrine on a bare granite hilltop, a black shiva lingam seen in its doorway, one brass oil lamp, big boulders, dusk sky, no humans", 6206),
 'inscr':   ("close view of a weathered granite temple wall covered with long horizontal rows of tiny worn unreadable chisel grooves, low side light, a brass oil lamp on the floor in front, no humans", 6207),
 'build':   ("16th century south indian temple building site, a crowd of stone carvers in dhotis and turbans with hammers and chisels, tall granite pillars being raised with ropes and wooden scaffolding, dust, sunlight", 6208),
 'coins':   ("an open wooden chest full of small gold coins and cloth money bags on the stone floor of a dark treasury room, oil lamp light, seen from above at an angle, no humans", 6209),
 'empty':   (f"solo, {KING}, standing in a dark stone treasury room, looking down at an empty open wooden chest, torch light, angry face, side view", 6210),
 'order':   (f"solo, {KING}, close-up face, stern angry eyes, one arm stretched out pointing, court oil lamps behind, dramatic side light", 6211),
 'shadow':  ("the dark shadow of a man in a round turban holding both hands to his face, cast on a carved granite temple wall by torch light, night, no blood, no humans", 6252),
 'rainwall': ("close view of a dark wet granite block wall, two small red stains side by side, monsoon rain, thin streams of water running down from the stains, grey light, no humans", 6253),
 'wander':  ("solo, south indian nobleman, adult man, brown skin, thick black moustache, round wrapped white turban with a gold brooch, bare chest with a gold necklace and a white shawl over one shoulder, white dhoti, eyes closed, walking slowly with a wooden stick between carved granite pillars of an unfinished temple, dusk, lonely, no blood", 6254),
 'mandapa': ("16th century south indian vijayanagara temple, square granite pillars carved with gods and rearing horses, rows of free standing pillars under the open blue sky, no roof, no arches, stone courtyard, bright sunlight, no humans", 6255),
 'gods':    ("close-up of a square granite temple pillar with a life-size carved relief of a hindu god with a tall crown and four arms, side sunlight, south india, no humans", 6256),
 'wedding': ("carved granite relief on an indian temple pillar showing lord shiva, a man with matted hair, and goddess parvati, a woman in a saree, standing side by side holding hands, golden side light, no humans", 6257),
 'sky':     ("view straight up from between tall carved granite pillars to the open sky, no roof, two broken stone beams across the top, white clouds, birds flying, no humans", 6218),
 'grant':   ("solo, south indian king, adult man, brown skin, black moustache, gold crown, red silk robe, gold necklaces, holding a brass pot and pouring a thin stream of water, river bank at sunrise, ceremony, waist-up", 6259),
 'village': ("wide view of a small 16th century south indian village, thatched mud houses, green fields, a water tank, palm trees, bare granite hills behind, morning light, no humans", 6220),
 'pay':     ("solo, south indian nobleman, adult man, brown skin, thick black moustache, round wrapped white turban with a gold brooch, bare chest with a gold necklace and a white shawl over one shoulder, white dhoti, holding a small basket full of gold coins with both hands, green rice fields and palm trees behind, kind face, waist-up", 6261),
 'chariot': ("a tall wooden temple chariot with big carved wheels, decorated with flowers and orange flags, pulled with thick ropes by a crowd of devotees in dhotis and turbans, granite temple gateway behind, festival dust, low angle", 6222),
 'book':    ("a thick old closed book with a plain brown cloth cover on a wooden desk, a kerosene lamp, an ink pot and a dip pen beside it, a dark office room of the early 1900s, warm light, no humans", 6223),
 'scholar': ("solo, elderly south indian professor, adult man, dark brown skin, white hair, thick white moustache, glasses, white shirt, studying a carved granite temple pillar with a magnifying glass, daylight", 6264),
 'mural':   ("view straight up at an old temple ceiling painting, red ochre background, black outlines, a giant god veerabhadra in side view with many arms holding weapons, a tiny donor family with folded hands at his feet, faded colours, dim light, no humans", 6225),
 'lata':    ("close view of square granite temple pillars in rows, every face covered with carved repeating flower, stalk and creeper patterns, cool shade, sun rays, no humans", 6226),
 'saree':   ("a folded red silk saree with a wide golden border of flower and creeper patterns lying on a wooden handloom, sunlight from a window, close view, no humans", 6227),
}
LINES = [
 ("इस दीवार पर दो लाल निशान हैं। कहते हैं, ये किसी की आँखें हैं। किसकी?", [('hook', 'glow'), ('marks', ''), ('hook@.5,.3+', 'glow')], 'hook', True),
 ("ये है आंध्र प्रदेश का लेपाक्षी मंदिर। वही, लटकते खंभे वाला।", [('temple', ''), ('temple+', '')], 'history', False),
 ("पेनुकोंडा में, राजा अच्युत देव राय के अधिकारी थे, विरुपन्ना।", [('virup', ''), ('virup@.5,.25+', '')], 'history', False),
 ("कथा में, इनकी आँखें दाँव पर लगने वाली थीं। राजा के लौटने तक का ही वक़्त था।", [('virup@.5,.3+', ''), ('king', '')], 'tense', True),
 ("पहाड़ी पर शिव मंदिर पहले से था। पंद्रह सौ तीस के दशक में, विरुपन्ना ने उसे विशाल मंदिर बना दिया।", [('shrine', 'glow'), ('build', 'dust'), ('build+', 'dust')], 'history', False),
 ("लोककथा के अनुसार, राजा राजधानी में थे, और विरुपन्ना ने ख़ज़ाना मंदिर में लगाया।", [('coins', 'sparkle'), ('build@.3,.4+', 'dust')], 'tense', True),
 ("कहते हैं, राजा लौटे तो ख़ज़ाना खाली था। तब कल्याण मंडप बन रहा था। अब क्या होगा?", [('empty', ''), ('build@.7,.4+', 'dust')], 'tense', False),
 ("कथा में राजा का हुक्म आया, इसकी आँखें निकाल दो।", [('order', 'flash'), ('order@.5,.3+', '')], 'threat', True),
 ("कहते हैं, विरुपन्ना ने ख़ुद, अपनी आँखें दीवार पर दे मारीं।", [('shadow', 'shake'), ('marks+', '')], 'threat', True),
 ("कल्याण मंडप के पास, दो लाल धब्बे आज भी दिखाए जाते हैं। आँखों जितने पास।", [('mandapa@.3,.4+', ''), ('marks@.5,.35+', 'glow')], 'sad', False),
 ("बरसात में यहाँ पानी रिसता है। लोग कहते हैं, विरुपन्ना रो रहे हैं।", [('rainwall', 'rain'), ('rainwall+', 'rain')], 'sad', False),
 ("कहते हैं, अंधे विरुपन्ना अधूरे मंदिर में भटकते रहे।", [('wander', 'hush'), ('wander@.5,.3+', 'hush')], 'sad', False),
 ("कल्याण मंडप के करीब चालीस विशाल खंभे, खुले आसमान के नीचे हैं। छत नहीं।", [('mandapa', ''), ('mandapa+', 'dust')], 'mystery', False),
 ("खंभों पर विष्णु, ब्रह्मा और इंद्र आदमकद बने हैं। शिव पार्वती के विवाह के मेहमान।", [('gods', ''), ('wedding', 'glow')], 'mystery', False),
 ("मान्यता है, विवाह यहीं हुआ। कथा कहती है, विरुपन्ना के बाद काम रुका। पर क्या ये सच है?", [('wedding+', 'glow'), ('sky', '')], 'mystery', False),
 ("पर रुकिए, पत्थर कुछ और कहते हैं। दीवारों पर, करीब बीस शिलालेख खुदे हैं।", [('inscr@.5,.4+', 'flash'), ('inscr+', '')], 'rise', True),
 ("पंद्रह सौ इकतीस में, विरुपन्ना के कहने पर, राजा ने चेलविंडला गाँव मंदिर को दिया।", [('grant', ''), ('grant+', '')], 'rise', False),
 ("पंद्रह सौ अड़तीस में विरुपन्ना ने, एक सौ आठ सोने के सिक्कों से आधा गाँव ख़रीदकर, भगवान को चढ़ाया।", [('pay', ''), ('coins+', 'sparkle'), ('village', '')], 'rise', False),
 ("पंद्रह सौ इकतालीस में भी, राजा ने उन्हीं के कहने पर, रथ उत्सव के लिए गाँव दिया।", [('chariot', 'dust'), ('chariot+', 'dust')], 'rise', False),
 ("राजा की मौत से, करीब साल भर पहले। किसी शिलालेख में सज़ा का ज़िक्र नहीं। तो कथा आई कहाँ से?", [('king+', ''), ('inscr@.3,.6+', '')], 'rise', False),
 ("ये कथा, उन्नीस सौ पाँच की सरकारी किताब में मिलती है। करीब तीन सौ साठ साल बाद।", [('book', ''), ('marks@.5,.4+', ''), ('book+', '')], 'rise', True),
 ("शोध करने वाले दो विद्वान, इसे इतिहास नहीं मानते। एक ने इसे मनगढ़ंत कहा।", [('scholar', ''), ('scholar@.5,.3+', '')], 'rise', False),
 ("तो छत क्यों नहीं? कोई नहीं जानता। एक विद्वान कहते हैं काम छूटा, दूसरे, मंडप बाद में टूटा।", [('sky+', ''), ('mandapa@.5,.3+', ''), ('sky@.5,.7+', 'dust')], 'mystery', True),
 ("कुछ लोग लेपाक्षी नाम, इन्हीं आँखों से जोड़ते हैं। पर नाम पंद्रह सौ इकतीस में भी लिखा है।", [('hook+', ''), ('temple@.5,.4+', ''), ('inscr@.7,.5+', 'glow')], 'mystery', False),
 ("भीतर की छत पर, वीरभद्र का करीब चौबीस फ़ुट लंबा चित्र है। पैरों के पास, दान देने वाला परिवार।", [('mural', ''), ('mural+', ''), ('mural@.5,.8+', '')], 'warm', False),
 ("लता मंडप के खंभों के बेल बूटे, आज भी साड़ियों पर दिखते हैं।", [('lata', ''), ('saree', 'sparkle')], 'warm', False),
 ("वो निशान आज भी वहीं हैं। आपको क्या लगता है, सच या कथा? कमेंट में बताइए।", [('marks', 'glow'), ('hook@.5,.3+', 'glow')], 'end', False),
]
