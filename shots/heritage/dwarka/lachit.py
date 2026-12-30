"""अनसुने योद्धा: लाचित बरफुकन और सराईघाट की लड़ाई (1671). Same LINES/P format as abbakka.py.
Sources: E. Gait, A History of Assam (1906); S.K. Bhuyan, Lachit Barphukan and His Times (1947); J.N. Sarkar (1992) and P. Gogoi (1968) as quoted in Wikipedia; Government of India culture portal.
Hedged with 'कहते हैं' / 'ग्रंथ कहते हैं' / 'के अनुसार': water poured into the Mughal guns (chronicle), the Mughal army figures (Mughal court history, 'करीब'),
ten thousand dead at Alaboi (chronicle figure), the uncle story (legend, told only as a punishment, the act is never shown), Lachit's words on the boat (chronicle speech).
Left out because disputed or unverifiable: birth date 1622 and his age, the '70,000 soldiers' and cannon counts, the name of the Mughal naval officer who was killed, the fate of Firuz Khan,
the day of the battle, the cause, day and place of Lachit's death, the head-dress test and the gold sword gift, the astrologer and the oarsmen anecdotes, Bagh Hazarika, Guru Tegh Bahadur."""
EP, TITLE, NEXT = 'पूरी कहानी', 'लाचित बरफुकन', 'अगली कहानी: रुक्मिणी का श्राप'
HOOK = 'बुखार में सेनापति\\Nऔर सात नावें'
CARDS = {}
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'बुखार में आप लड़ने जाते?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 17th century assam, brahmaputra river, ahom kingdom, historical, single image, no text, no letters, no writing")
LACHIT = "ahom general of old assam, adult man, broad round face, brown skin, short moustache, round dark war-cap, dark grey cloth wrapped tightly around his body and knotted at the waist, long single-edged sword with a gold hilt"
AHOM = "ahom soldiers of old assam in dark cloth headwraps and dark grey waist cloths, bamboo bows, spears and round shields"
BOATS = "long low narrow wooden rowing war boats full of oarsmen and archers"
SHIPS = "large high-sided wooden mughal gunboats with rows of cannon and square sails"
RIVER = "wide brown brahmaputra river, pale sandbars, low green forested hills"
P = {
 'hook':     (f"solo, {LACHIT}, close-up face, sweat, fierce feverish eyes, raised sword, standing in a small wooden war boat, big warships and cannon smoke far behind, calm brown water below, low angle", 6301),
 'lachit':   (f"solo, {LACHIT}, standing on a high earthen rampart, {RIVER} far below, wind, morning light, proud", 6302),
 'office':   ("solo, ahom general of old assam, adult man, stern confident face, thick black moustache, brown skin, round dark war-cap, dark grey cloth wrapped around his body, sitting upright on a low wooden seat in a bamboo hall, oil lamps, commanding look, waist-up", 6343),
 'garhgaon': ("a 17th century mughal army of horsemen in turbans and war elephants marching between low bamboo huts with thatched grass roofs, palm and banana trees, muddy road, smoke, grey monsoon sky, rural assam, wide shot", 6344),
 'treaty':   ("a sad ahom king in a gold embroidered robe and gold headdress pushing a wooden chest of gold coins towards a mughal general in a turban and long green coat, inside a big canvas tent, dim light", 6305),
 'king':     (f"an ahom king in a gold embroidered robe and gold headdress sitting on a low wooden throne, pointing at {LACHIT}, who bows with folded hands, timber royal hall, thatched roof, oil lamps", 6306),
 'sail':     (f"hundreds of {BOATS} moving down a {RIVER}, monsoon clouds, seen from above, epic wide shot", 6307),
 'ladder':   (f"{AHOM} climbing tall bamboo ladders up the log and earth wall of a hill fort at night, burning torches, seen from below, tense", 6308),
 'cannon':   ("close-up of an old bronze cannon on a wooden carriage on a fort wall at night, water dripping out of its muzzle, a puddle below, moonlight, no humans", 6309),
 'ramsingh': ("solo, a dignified rajput prince, adult man of about forty, upturned moustache, red turban with a jewel, pearl necklaces, cream embroidered coat, hand on his sword hilt, standing before big canvas army tents, calm proud face, afternoon light", 6310),
 'army':     ("a huge 17th century mughal army on the march, horsemen in turbans with lances, war elephants, foot soldiers with matchlock guns, dust clouds, green plain, wide shot from a hill", 6311),
 'fleet':    (f"{SHIPS} sailing up a {RIVER}, seen from the water level, towering hulls, grey smoke, threatening", 6312),
 'hills':    (f"aerial view of a {RIVER} squeezed between a ring of forested hills, a small rocky island in the middle, long earthen ramparts along both banks, morning mist, no humans", 6313),
 'wall':     (f"{AHOM} standing guard in a long line on top of a high earthen rampart, a ditch with sharp bamboo stakes in front, a bronze cannon on a mud bastion, river behind, afternoon", 6314),
 'alaboi':   (f"mughal horsemen in turbans with lances charging in a cloud of dust across an open grassy plain towards a line of {AHOM}, low hills behind, dusk, seen from far", 6315),
 'council':  ("ahom commanders in dark cloth and round war-caps sitting in a circle on mats around a sand model of a river with tiny wooden toy boats, oil lamp light, timber hall, seen from above", 6316),
 'rampart':  (f"solo, {LACHIT}, seen from behind, holding a burning torch, looking at an unfinished earthen rampart at night, baskets and digging hoes lying on the ground, dark sky", 6317),
 'retreat':  (f"small {BOATS} turning around and rowing away fast towards the viewer, {SHIPS} firing cannon behind them, white smoke, brown river, panic", 6318),
 'sick':     ("solo, ahom general of old assam, adult man, thick black moustache, brown skin, lying ill under a blanket on a low wooden bed, eyes half closed, tired determined face, sweat, wet white cloth on his forehead, bamboo room, oil lamp, night", 6359),
 'carry':    (f"{LACHIT}, weak and ill, leaning on the shoulder of a young attendant in a white waist cloth, walking down wooden steps to a small war boat waiting at a river bank, hazy light", 6320),
 'seven':    (f"a few small {BOATS} rowing in a line straight towards {SHIPS}, seen from behind, white wake on brown water, cannon smoke, brave", 6321),
 'swarm':    (f"countless small {BOATS} rushing out from both banks of a {RIVER} towards the middle, cannon smoke rising from earthen ramparts on both shores, aerial view, epic", 6322),
 'bridge':   (f"a long line of small wooden war boats side by side stretching across a brown river from bank to bank, {AHOM} standing on them, big gunboats trapped in smoke beyond, low view along the line", 6323),
 'sink':     ("a large wooden mughal gunboat tilting and sinking in a brown river, torn burning sail, thick smoke, small rowing war boats circling it, no people visible, dramatic", 6324),
 'manas':    (f"mughal horsemen and big boats going away along a river into the distance at sunset, seen from behind, {AHOM} watching quietly from the bank with lowered spears", 6325),
 'maidam':   ("present day, a round grassy burial mound with a small white domed memorial on top in a quiet garden, tall trees, flowers, soft morning light, no humans", 6326),
 'statue':   ("present day, a gigantic bronze statue of a standing warrior with a round cap holding a long sword, on a tall stone pedestal, tiny visitors far below, blue sky, low angle", 6327),
 'medal':    ("solo, present day, a tall adult indian army officer, twenty five years old, brown skin, short black hair, moustache, white ceremonial uniform and peaked cap, gold medal on his chest, saluting, side view, parade ground, morning sun", 6368),
}
LINES = [
 ("सेनापति बुखार में था, नावें भाग रही थीं। फिर सिर्फ़ सात नावें लेकर, उसने क्या किया?", [('hook', 'glow'), ('hook+', 'glow')], 'hook', True),
 ("ये कहानी है लाचित बरफुकन की। असम के आहोम राज्य के सेनापति।", [('lachit', ''), ('office', 'glow'), ('lachit@.5,.25+', '')], 'history', False),
 ("सोलह सौ बासठ में, मुग़लों ने राजधानी गढ़गाँव जीत ली। फिर संधि में, आहोमों को गुवाहाटी देना पड़ा।", [('garhgaon', 'flash'), ('garhgaon+', 'dust'), ('treaty', '')], 'threat', True),
 ("नए राजा चक्रध्वज सिंह ने, लाचित को सेनापति चुना। सोलह सौ सड़सठ में, सेना नावों से गुवाहाटी की तरफ़ निकली।", [('king', 'glow'), ('sail', ''), ('sail+', 'speed')], 'rise', False),
 ("नवंबर की एक रात, सैनिक सीढ़ियों से इटाखुली किले पर चढ़े, गुवाहाटी जीत लिया।", [('ladder', 'shake'), ('ladder+', '')], 'night', True),
 ("ग्रंथ कहते हैं, जासूसों ने मुग़ल तोपों में पानी भरा था।", [('cannon', ''), ('cannon+', 'hush')], 'night', False),
 ("गुवाहाटी हारकर, औरंगज़ेब ने आमेर के राजा राम सिंह को भेजा।", [('ramsingh', 'flash'), ('ramsingh@.5,.25+', '')], 'threat', True),
 ("मुग़ल इतिहास के अनुसार, करीब तीस हज़ार पैदल, अठारह हज़ार घुड़सवार, और चालीस जंगी नावें।", [('army', 'dust'), ('fleet', '')], 'threat', False),
 ("लाचित पीछे हटे, फ़ौज को गुवाहाटी आने दिया। वहाँ पहाड़ियाँ थीं, मैदान नहीं।", [('hills', ''), ('hills+', 'hush')], 'tense', False),
 ("दोनों किनारों पर मिट्टी की दीवारें बनीं। दक्षिण में लाचित, उत्तर में अतन बुढ़ागोहाईं।", [('wall', 'dust'), ('wall@.7,.3+', '')], 'tense', False),
 ("सोलह सौ उनहत्तर में, अलाबोई के मैदान पर, ग्रंथों के अनुसार दस हज़ार आहोम सैनिक मारे गए।", [('alaboi', 'shake'), ('alaboi+', 'dust')], 'tense', True),
 ("आहोमों के पास घुड़सवार लगभग नहीं थे। तय हुआ, लड़ाई पानी पर होगी।", [('council', ''), ('council+', 'glow')], 'tense', False),
 ("कहते हैं, दीवार अधूरी रही, तो लाचित ने मामा को सज़ा दी। कहा, मामा देश से बड़ा नहीं।", [('rampart', ''), ('rampart+', 'hush'), ('wall+', '')], 'tense', False),
 ("मार्च सोलह सौ इकहत्तर। तोपों वाली मुग़ल नावें बढ़ीं, आहोम नावें भागने लगीं।", [('fleet+', 'flash'), ('retreat', 'speed')], 'threat', True),
 ("और लाचित, इटाखुली किले में, तेज़ बुखार में लेटे थे।", [('sick', ''), ('sick+', '')], 'threat', False),
 ("उन्होंने हमले का हुक्म भेजा। फिर सहारा लेकर उतरे, और सात नावें लेकर नदी में निकले।", [('carry', 'zoom'), ('seven', 'speed')], 'rise', True),
 ("कहते हैं, वो बोले, राजा ने प्रजा मुझे सौंपी है। क्या मैं लड़ाई छोड़कर लौट जाऊँ?", [('hook@.5,.3+', 'glow'), ('seven+', '')], 'rise', False),
 ("सेनापति को नदी पर देखकर, भागती नावें लौट आईं। दोनों किनारों से, नावें टूट पड़ीं।", [('retreat+', ''), ('swarm', 'speed')], 'rise', False),
 ("इतनी नावें जुटीं, कि नदी पर नावों का पुल बन गया। मुग़ल बेड़ा आगे पीछे से घिर गया।", [('bridge', 'flash'), ('bridge+', ''), ('swarm+', 'dust')], 'rise', True),
 ("मुग़ल बेड़े का एक बड़ा अफ़सर मारा गया। कई नावें डूबीं, बाकी लौटीं।", [('sink', 'shake'), ('sink+', 'dust')], 'rise', False),
 ("अप्रैल में राम सिंह पीछे हटे। लाचित का हुक्म था, लौटती फ़ौज को कोई नहीं लूटेगा।", [('manas', ''), ('manas+', '')], 'warm', False),
 ("करीब एक साल बाद, अप्रैल सोलह सौ बहत्तर में, लाचित चल बसे। जोरहाट के पास उनका मैदाम है।", [('lachit+', 'hush'), ('maidam', ''), ('maidam+', '')], 'sad', False),
 ("वहीं आज, उनकी एक सौ पच्चीस फ़ुट ऊँची मूर्ति है। चौबीस नवंबर को, असम लाचित दिवस मनाता है।", [('statue', 'glow'), ('statue+', ''), ('statue@.5,.2+', 'sparkle')], 'warm', False),
 ("उन्नीस सौ निन्यानवे से, राष्ट्रीय रक्षा अकादमी हर साल, उनके नाम का स्वर्ण पदक देती है।", [('medal', ''), ('medal+', 'sparkle')], 'warm', False),
 ("क्या आपने लाचित बरफुकन का नाम पहले सुना था? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
