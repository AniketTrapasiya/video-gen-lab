"""अडालज की वाव (रूडाबाई नी वाव), गांधीनगर, गुजरात. Same LINES/P format as d1.py.
Sources: the well's Sanskrit inscription (Burgess and Cousens 1897; K. H. Dhruva in Commissariat, A History of Gujarat, 1938), Burgess 1874 and 1905, Forbes's Ras Mala 1856, Bombay Gazetteer 1879, Gujarat Tourism, IANS.
Hedged with 'कहते हैं' / 'लोककथा के अनुसार': Veer Singh began the well; the battle with the sultan's army and his death; the sultan's marriage proposal; the queen's condition; her death in the well; the six graves said to be the masons'.
Left out because disputed: the 1498 date and any start-of-building date, the overseer's name (Maham or Marana), the purpose clause (for all / for her husband), the rupee value of the tankas, the meaning of 'Begada', exact storey, pillar and degree figures, the missing dome, the killing of the masons, the queen's spirit.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the queen's life once the well is finished (line 1, legend); question = who built it, sultan or queen (line 0);
head fake = the inscription names the queen and has no battle, proposal or death (lines 15, 17, real); re-hooks = lines 6, 8, 11, 17."""
EP, TITLE, NEXT = 'पूरी कहानी', 'अडालज की वाव', 'अगली कहानी: द्वारका का श्राप'
HOOK = 'पाँच मंज़िलें\\Nज़मीन के नीचे'
CARDS = {}
KEYS = {'सुल्तान', 'रानी', 'जान', 'दाँव', 'शर्त', 'अधूरा', 'लेख', 'जवाब', 'लोककथा'}
TITLES = [('मारे', 'वाव अधूरी', 'punch'), ('शर्त', 'रानी की शर्त', 'slide'), ('जवाब', 'जवाब दीवार पर', 'slide'), ('बनवाई', 'रानी ने बनवाई', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'लोककथा सच या शिलालेख?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 15th century gujarat, carved sandstone stepwell, historical, single image, no text, no letters, no writing")
RANI = "indian rajput queen, adult woman, brown skin, black hair, red and gold veil over her head, red bodice, long red skirt with gold border, gold forehead ornament, gold bangles, calm proud eyes"
SULTAN = "indian sultan, tall heavy adult man in his fifties, very long black beard down to his waist, huge moustache curled upward, white turban with a jewel, long dark green robe, gold sash, dignified"
RANI2 = "rajput queen, adult woman, red and gold veil over her head, long red skirt with gold border"     # the same queen, short form for two-person pictures
VEER = "rajput chief, adult man, black moustache, saffron turban, white knee-length side-tied tunic, red waist sash, sword at his side"
VAV = "deep indian stepwell, storeys of carved golden-brown sandstone pillars and beams, long stone stairs going down to dark green water"
P = {
 'hook':    (f"solo, {RANI}, close-up face high in the frame, looking at the viewer, serious, behind her storeys of carved sandstone stepwell pillars and stairs going down to dark water, sun rays, plain dark steps below", 6401),
 'down':    (f"view from the top step straight down a {VAV}, pillared stone bridges crossing above the stairs one behind another, bands of sun and deep shade, pigeons, no humans", 6402),
 'plain':   ("wide view of a flat dry dusty plain with thorn bushes, in the middle a long low sandstone wall with two small stone turrets and broad steps leading down into the earth, hot noon sun, no humans", 6403),
 'water':   (f"adult indian village women in bright skirts and veils walking down the stairs with brass water pots on their heads, seen from behind, {VAV}, morning light", 6404),
 'rest':    ("solo, a tired indian traveller in a white turban and dhoti sleeping against a carved sandstone pillar in a shaded stepwell gallery, clay water pot beside him, blinding hot sunlight outside", 6405),
 'sultan':  (f"solo, {SULTAN}, sitting on a low cushioned throne in a pillared stone court hall, a royal parasol above him, oil lamps, front view", 6406),
 'beard':   (f"solo, {SULTAN}, close-up face, stern calm eyes, side light, dark background", 6407),
 'veer':    ("solo, rajput chief, adult man, brown skin, thick black moustache, saffron turban, white long tunic, red waist sash, sword at his side, standing on a sandstone terrace and pointing at a dry plain, morning light, proud", 6448),
 'dig':     ("building site in a deep long trench, indian labourers carrying baskets of earth, stone cutters with chisels and mallets, sandstone blocks on wooden rollers, timber scaffold, ropes, dust, sunlight", 6409),
 'battle':  ("a crowd of 15th century indian horsemen with lances, curved swords and round shields charging across a dusty plain, banners, clouds of dust, dark silhouettes against a red sunset, low angle", 6410),
 'ask':     ("solo, indian sultan, tall heavy adult man in his fifties, brown skin, very long black beard, white turban with a jewel, long dark green robe, holding out one open hand, speaking, half-built sandstone pillars behind him, evening", 6451),
 'cond':    ("solo, indian rajput queen, adult woman, brown skin, black hair, red and gold veil over her head, long-sleeved red blouse, waist fully covered by a red and gold saree, gold forehead ornament, one hand raised, firm brave face, half-built carved sandstone pillars and timber scaffold behind her, evening light, upper body", 6452),
 'built':   (f"low angle view from the bottom of a finished {VAV}, five storeys of pillared pavilions rising above to a strip of blue sky, sun rays, no humans", 6413),
 'still':   ("still dark green water at the bottom of a sandstone stepwell, one small clay oil lamp burning on a wet stone step, marigold petals floating, dusk, quiet, no humans", 6414),
 'graves':  ("a row of low plain stone grave platforms on dry ground beside a low sandstone wall, one thorn tree, long evening shadows, quiet, no humans", 6415),
 'slab':    ("close-up of an old pale marble tablet set in a carved sandstone wall, its surface covered with many rows of tiny worn chisel marks, one ray of sunlight, dust, no humans", 6456),
 'ganesh':  ("lord ganesha statue, elephant head with a curved trunk and big ears, four arms, round belly, sitting, carved from golden sandstone in a small wall niche, clay oil lamp and marigold flowers in front, warm light, no humans", 6457),
 'queen':   ("solo, indian rajput queen, adult woman, brown skin, black hair, red and gold veil over her head, long-sleeved red blouse, waist fully covered by a red and gold saree, gold forehead ornament, standing at the top of stone stairs, looking down into a stepwell, yellow mustard flowers beside her, soft winter morning light", 6458),
 'coins':   ("an open wooden treasure chest with iron bands overflowing with plain silver coins, cloth money bags beside it on a stone floor, oil lamp light, no humans", 6419),
 'landing': ("view straight up from a sunken square stone court, carved sandstone pillars carrying a ring of stone beams around an octagonal opening of bright blue sky, pigeons flying, no humans", 6420),
 'shaft':   ("view down into an octagonal well shaft open to the sky, tiers of carved sandstone galleries with low parapets around the eight-sided void, round pool of dark green water far below, no humans", 6421),
 'eleph':   ("extreme close-up of a long band of tiny carved elephants walking in a row on a golden-brown sandstone wall, leafy creeper carving above, side light, no humans", 6422),
 'graha':   ("a worn sandstone frieze over a stone doorway, a row of small seated deity figures carved in relief, soft light from the side, old and respectful, no humans", 6423),
 'lamp':    ("close-up of a carved sandstone wall niche, inside it a carved stone lamp hanging on a chain surrounded by flower and leaf patterns, golden light, no humans", 6424),
 'fest':    ("night, present day, an old sandstone stepwell with carved pillars lit in warm amber light, indian musicians with tabla and sitar sitting on a low stage, dark heads of a seated crowd in front, stars", 6425),
 'trophy':  ("a shining golden trophy cup with a globe on top standing on a sandstone step, carved stepwell pillars and stairs behind it, morning sunlight, present day, no humans", 6426),
 'sunmoon': ("wide evening sky over a dry plain, low orange sun on the horizon at the left and a pale full moon high at the right, one smooth purple and orange sky, a dark stepwell pavilion silhouette below, no humans", 6467),
}
LINES = [
 ("ये पाँच मंज़िला इमारत, ज़मीन के नीचे बनी है। इसे किसने बनवाया, सुल्तान ने, या रानी ने?", [('hook', 'glow'), ('down', ''), ('hook@.5,.25+', 'glow')], 'hook', True),
 ("लोककथा में, इसी वाव के लिए, एक रानी की जान दाँव पर थी। वाव पूरी होते ही, उसे सुल्तान से शादी करनी थी।", [('cond@.5,.25+', 'flash'), ('ask+', ''), ('cond', '')], 'tense', True),
 ("ये है गांधीनगर के पास, अडालज की वाव। अहमदाबाद से करीब अठारह किलोमीटर उत्तर।", [('plain', 'dust'), ('plain+', 'dust')], 'mystery', False),
 ("वाव, यानी सीढ़ियों वाला कुआँ। सूखे गुजरात में, यहीं पीने का पानी मिलता था, और मुसाफ़िरों को छाँव।", [('water', ''), ('down+', ''), ('rest', '')], 'mystery', False),
 ("साल था चौदह सौ निन्यानवे, सुल्तान महमूद बेगड़ा का राज। दंडाही के सरदार थे वीर सिंह वाघेला, और रानी रूडाबाई।", [('sultan', 'glow'), ('veer', ''), ('veer+', '')], 'history', False),
 ("लोककथा के अनुसार, वीर सिंह ने प्यासी प्रजा के लिए, ये वाव शुरू करवाई।", [('dig', 'dust'), ('dig+', 'dust')], 'warm', False),
 ("कहते हैं, काम अधूरा था, तभी सुल्तान की फ़ौज से लड़ते हुए, वीर सिंह मारे गए। अब वाव का क्या होगा?", [('battle', 'flash'), ('battle+', 'dust'), ('dig@.5,.4+', 'hush')], 'threat', True),
 ("कहते हैं, फिर सुल्तान ने रानी को, शादी का प्रस्ताव दिया।", [('ask', ''), ('ask+', '')], 'tense', False),
 ("रानी ने शर्त रखी, पहले मेरे पति की वाव पूरी करवाइए। पर रानी के मन में कुछ और था।", [('cond', ''), ('cond@.5,.25+', '')], 'tense', False),
 ("कहते हैं, वाव पूरी हुई, और रानी ने उसी के पानी में, जान दे दी।", [('built', ''), ('still', 'hush')], 'sad', True),
 ("ये भी कहते हैं, पास की छह कब्रें, वाव के कारीगरों की हैं।", [('graves', 'hush'), ('graves+', '')], 'sad', False),
 ("पर क्या सच में ऐसा हुआ? जवाब, इसी वाव की दीवार पर है।", [('slab', 'flash'), ('slab+', 'glow')], 'mystery', True),
 ("ऊपरी गलियारे के एक आले में, संगमरमर पर संस्कृत का लेख खुदा है।", [('down@.5,.3+', ''), ('slab@.5,.4+', 'glow')], 'mystery', False),
 ("लेख गणेश जी को प्रणाम से शुरू होता है। फिर तारीख़, संवत पंद्रह सौ पचपन, माघ सुदी पंचमी।", [('ganesh', 'glow'), ('ganesh+', 'glow'), ('slab@.5,.5', '')], 'mystery', False),
 ("बुधवार, सोलह जनवरी चौदह सौ निन्यानवे। आज इसी तिथि को, वसंत पंचमी मनाते हैं।", [('queen', 'sparkle'), ('queen@.5,.3+', '')], 'mystery', False),
 ("लेख कहता है, ये वाव रानी रूडाबाई ने बनवाई, वीर सिंह की पत्नी ने।", [('hook+', 'flash'), ('built+', 'glow')], 'rise', True),
 ("खर्च, पाँच लाख एक सौ ग्यारह टंके, शाही ख़ज़ाने से। और समय, बादशाह महमूद का विजयी राज।", [('coins', 'sparkle'), ('coins+', 'sparkle'), ('beard+', '')], 'rise', False),
 ("लेख में न लड़ाई है, न शादी की बात, न शर्त, न रानी की मौत। तो ये दीवारें और क्या बताती हैं?", [('battle@.5,.4+', 'hush'), ('still+', 'hush'), ('built@.5,.4+', 'glow')], 'rise', True),
 ("वाव करीब पचहत्तर मीटर लंबी है, बलुआ पत्थर की, सिर्फ़ खंभों और बीमों पर टिकी।", [('built@.5,.35', 'zoom'), ('down@.5,.4+', '')], 'history', True),
 ("तीन तरफ़ से सीढ़ियाँ, एक चबूतरे पर मिलती हैं। ऊपर आठ खंभों के बीच, खुला आसमान।", [('landing', ''), ('landing+', 'glow')], 'history', False),
 ("आख़िर में आठ कोनों वाला कुआँ है, तल तक करीब सोलह मीटर गहरा।", [('shaft', ''), ('shaft@.5,.6+', '')], 'history', False),
 ("दीवारों पर नन्हे हाथियों की कतार है, नवग्रह हैं, और मस्जिदों जैसे लटकते दीये।", [('eleph', ''), ('graha', ''), ('lamp+', 'glow')], 'warm', False),
 ("आज ये संरक्षित स्मारक है। नवंबर के आसपास, रोशनी में संगीत की शाम सजती रही है।", [('fest', 'glow'), ('fest+', 'sparkle')], 'rise', False),
 ("दो हज़ार तेईस में, क्रिकेट विश्व कप की ट्रॉफ़ी की तस्वीर भी, यहीं खिंची।", [('trophy', 'sparkle'), ('trophy+', 'sparkle')], 'rise', False),
 ("लेख की आख़िरी दुआ, ये वाव तब तक खड़ी रहे, जब तक सूरज और चाँद हैं।", [('sunmoon', 'glow'), ('sunmoon+', '')], 'rise', True),
 ("आपको क्या लगता है, लोककथा सच है, या पत्थर पर लिखी बात? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
