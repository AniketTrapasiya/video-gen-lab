"""अनसुने योद्धा: रानी चेन्नम्मा और संगोल्ली रायण्णा (कित्तूर, कर्नाटक, 1824 से 1831). Same LINES/P format as tirot.py.
Sources: Wikipedia 'Kittur Chennamma', 'Sangolli Rayanna', 'St John Thackeray'; FIBIS wiki 'Kittur Rising' (Thackeray, Collector of Dharwar, horse artillery and 5th Native Infantry,
killed with two others on 23 October 1824; Deacon's force; surrender 4 December; Bailhongal; death 21 February 1829); GKToday 'Sangolli Rayanna and Resistance in Karnataka'
(capture April 1830 near Bidi on information from local informers, hanged 26 January 1831 at Nandagad on a banyan tree); hindutone.com and anantamias.com (sealed treasury, gates closed,
Elliot and Stevenson taken prisoner and released, larger force early December 1824); Government of India stamp 1977, Parliament statue 11 September 2007, Kittur Utsava 22 to 24 October.
Hedged: who killed Thackeray (Amatur Balappa, 'कहते हैं'); the terms of the hostages' release ('इस समझ पर'); the informers ('कहा जाता है'); the banyan sapling on his grave ('कहते हैं').
Left out because disputed or unverifiable: her birth year 1778 and her age at marriage, the year of her husband's death (1816), whether she or her dying son adopted Shivalingappa (said only 'गोद लेकर वारिस बनाया गया')
and the boy's age, the treasure's value ('15 lakh'), the letter to Elphinstone and its words, the exact date of the first battle (22 or 23 October, said only 'अक्टूबर'), number of soldiers and dead,
the second assault's day and the death of Munro, any speech or quote of the Rani, the cause of her death, Rayanna's capture year (1829 in some sources, April 1830 in others; said only that he was caught),
the claim that he dreamt of restoring Shivalingappa. The adopted heir is shown only by an empty crown on a cushion (no child drawn).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the whole kingdom and its treasury (line 1), the Company's rule that an adopted son cannot reign (5-7); question = can a small kingdom beat the Company (line 0);
head fake = Kittur wins, Thackeray dies, the hostages are freed on the understanding the fighting stops, it seems won (14-17), then a far bigger army and the fort falls (18-21, real);
second head fake = the queen is jailed, the story seems over, but Rayanna escaped (22-23, real); re-hooks = lines 6, 11, 18, 22, 27 (how long?), 29 (remember the date) paid off at 31."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'रानी चेन्नम्मा', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'झाँसी से पहले\\Nरानी की जंग'
CARDS = {}
KEYS = {'दरवाज़े', 'ख़ज़ाना', 'वारिस', 'कंपनी', 'तोपें', 'जीत', 'क़ैद', 'रायण्णा', 'फाँसी', 'गणतंत्र'}
TITLES = [('मुहर', 'ख़ज़ाने पर मुहर', 'punch'), ('धकेल', 'पहली जीत!', 'punch'), ('रुकी', 'कंपनी नहीं रुकी', 'slide'), ('बच', 'रायण्णा बच निकले', 'slide'), ('गणतंत्र', 'आज गणतंत्र दिवस', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आप दरवाज़े बंद करते?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1820s north karnataka, south india, historical, single image, no text, no letters, no writing")
RANI = "indian queen of the 1820s, adult woman about forty-five, brown skin, dark hair in a bun, small red bindi, green silk saree with gold border fully wrapped over both shoulders, long-sleeved blouse, gold jewellery, proud determined eyes"
RAYANNA = "kannada warrior of the 1820s, adult man about thirty, brown skin, thick black moustache, red wrapped turban, white tunic, orange waist sash, curved sword"
THACK = "british collector of the 1820s, adult man about forty, pale skin, brown side whiskers, dark blue tailcoat, white neckcloth, stern face"
KITTUR = "kittur soldiers of karnataka in the 1820s, adult men, brown skin, moustaches, red and white wrapped turbans, white tunics, swords, spears and matchlock guns"
REDS = "east india company sepoys of the 1820s in red coats, white trousers and tall black caps, muskets"
FORT = "a stone fort of the 1820s on flat land in north karnataka, thick dark basalt walls, round bastions, big wooden gate with iron spikes"
P = {
 'hook':     (f"solo, {RANI}, waist-up, head near the top, looking at the viewer, sword held upright, on a fort wall, smoky red sky, full frame picture, soft shadow at the bottom", 7301),
 'queen':    (f"solo, {RANI}, sitting on a carved wooden throne in a palace hall with south indian granite pillars carved with gods, no arches, oil lamps, calm strong face", 7302),
 'fort':     (f"{FORT}, green fields and palm trees around it, morning light, wide shot, no humans", 7303),
 'king':     ("solo, indian king of karnataka of the 1810s, adult man about fifty, brown skin, grey moustache, big red and gold wrapped turban, white silk robe, pearl necklace, kind dignified face, palace hall, waist-up", 7304),
 'lamp':     ("a small brass oil lamp just blown out, a thin line of smoke, beside a folded red and gold turban on a white cloth, dark palace room, no humans", 7305),
 'heir':     ("a small golden crown on a red velvet cushion on an empty carved throne, palace hall, oil lamps, soft light, no humans", 7306),
 'company':  ("three british officials of the 1820s in dark tailcoats, pale skin, side whiskers, standing around a table with a big map, colonial office, tall windows, serious faces", 7307),
 'thack':    (f"solo, {THACK}, sitting on a horse on a dusty road, pointing ahead, red-coat soldiers far behind, hot afternoon", 7308),
 'cannons':  (f"a column of {REDS} marching on a dusty road with horse-drawn brass cannons, palm trees, a dark stone fort far ahead, wide shot", 7309),
 'seal':     ("a heavy wooden treasury door with an iron padlock and a big red wax seal on a cord, stone wall, torch light, no humans", 7310),
 'gates':    (f"{KITTUR} pushing a huge wooden fort gate with iron spikes shut from inside, wooden beam ready to bar it, dust, dramatic low angle", 7311),
 'angry':    (f"solo, {RANI}, close-up face, eyes narrowed, chin raised, firm mouth, warm torch light, dark background", 7312),
 'battle':   (f"{KITTUR} charging out of an open fort gate with swords raised, dust and smoke, epic wide shot, evening light", 7313),
 'retreat':  (f"{REDS} pulling back across a dusty field, gun smoke, seen from a fort wall, far away", 7314),
 'hat':      ("a black british top hat lying in the dust beside a broken sword, gun smoke drifting, red evening light, no humans", 7315),
 'balappa':  (f"solo, kittur soldier of the 1820s, adult man, brown skin, thick moustache, red and white wrapped turban, white tunic, aiming a long matchlock gun over a stone parapet, gun smoke, side view", 7316),
 'captive':  ("two british officers of the 1820s in red coats, pale skin, sitting on a wooden bench in a stone room, worried faces, one turbaned indian guard with a spear at the door", 7317),
 'release':  (f"solo, {RANI}, standing beside a half-open fort gate at sunrise, looking out at an empty road, calm, back of a horse rider leaving far away", 7318),
 'army':     (f"a huge army of {REDS} with many big cannons spread across a plain in front of a dark stone fort, tents, seen from above, grey sky", 7319),
 'siege':    ("big cannons firing at a dark stone fort wall, smoke and dust bursting from the wall, grey sky, wide shot, no faces", 7320),
 'walls':    (f"{KITTUR} crouching on top of a stone fort wall behind the parapet, smoke around them, sunset, determined faces", 7321),
 'fall':     ("a broken big wooden fort gate hanging open, fallen stones, thin smoke, grey evening, no humans", 7322),
 'prison':   (f"solo, {RANI}, standing at a small barred window of a stone fort room, one oil lamp, evening light on her face, quiet strong face", 7323),
 'rayanna':  (f"solo, {RAYANNA}, standing on a rocky hilltop at dawn, hand on his sword hilt, wind, wide green land below, waist-up", 7324),
 'band':     ("indian village farmers and young men of the 1820s, adult men, brown skin, moustaches, turbans, white dhotis, holding sticks and swords around a campfire at night in a forest, listening", 7325),
 'raid':     ("indian fighters in turbans with burning torches running at night towards a small colonial office building with a veranda, seen from behind, dramatic", 7326),
 'forest':   ("dark thick forest of north karnataka at night, faint shapes of turbaned men running between trees, moonlight, mist", 7327),
 'banyan':   ("a huge old banyan tree with hanging roots alone near a village at dawn, mist, golden light, small stone memorial pillar under it, no humans", 7328),
 'statue':   ("present day, bronze statue of an indian queen in a saree on a rearing horse holding up a sword, on a high pedestal in a city circle, blue sky, no humans", 7329),
 'utsav':    ("present day, an old stone fort lit with many oil lamps and lights at night, festival crowd far below, fireworks, wide shot", 7330),
}
LINES = [
 ("रानी ने, अंग्रेज़ों पर, किले के दरवाज़े बंद किए। क्या एक छोटा सा राज्य, ईस्ट इंडिया कंपनी को हरा सकता था?", [('hook', 'glow'), ('angry', 'flash'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("दाँव पर था, पूरा राज्य, और उसका ख़ज़ाना। और ये जंग, झाँसी की रानी से, तैंतीस साल पहले की है।", [('fort', ''), ('heir', 'glow'), ('angry+', '')], 'tense', True),
 ("ये हैं रानी चेन्नम्मा। आज के बेलगावी ज़िले में, कित्तूर की रानी।", [('queen', ''), ('fort+', ''), ('queen+', '')], 'history', False),
 ("रानी चेन्नम्मा की शादी, कित्तूर के राजा मल्लसर्ज से हुई थी।", [('king', 'glow'), ('queen@.5,.3+', '')], 'warm', False),
 ("पहले राजा चल बसे। फिर अठारह सौ चौबीस में, उनका बेटा भी नहीं रहा।", [('lamp', 'hush'), ('lamp+', ''), ('prison@.5,.3', '')], 'sad', False),
 ("राज्य का अब कोई वारिस नहीं था। तो एक बच्चे, शिवलिंगप्पा को, गोद लेकर वारिस बनाया गया।", [('heir', 'glow'), ('heir+', '')], 'warm', False),
 ("पर ईस्ट इंडिया कंपनी ने कहा, गोद लिया बेटा, राजा नहीं बन सकता।", [('company', 'flash'), ('company+', '')], 'threat', True),
 ("यानी राज्य, और उसका पूरा ख़ज़ाना, सीधे कंपनी के हाथ में जाता।", [('company@.5,.4+', ''), ('heir@.5,.5+', 'hush')], 'threat', False),
 ("बाद में अंग्रेज़ों ने, यही चाल, कई राज्यों पर चली। झाँसी पर भी।", [('company@.3,.4', ''), ('heir', 'hush')], 'tense', False),
 ("धारवाड़ का अंग्रेज़ कलेक्टर, सेंट जॉन ठाकरे, कित्तूर पहुँचा।", [('thack', ''), ('thack+', '')], 'threat', False),
 ("उसके साथ, घोड़ों से खिंचने वाली तोपें, और सिपाहियों की टुकड़ी थी।", [('cannons', 'dust'), ('cannons+', '')], 'threat', False),
 ("उसने किले के ख़ज़ाने पर, ताला और मुहर लगवा दी।", [('seal', 'flash'), ('seal+', '')], 'tense', True),
 ("रानी ने ये फ़ैसला नहीं माना। और किले के बड़े दरवाज़े, अंदर से बंद करवा दिए।", [('angry', ''), ('gates', 'shake'), ('gates+', 'dust')], 'rise', True),
 ("अक्टूबर अठारह सौ चौबीस में, किले के बाहर, लड़ाई छिड़ गई।", [('battle', 'dust'), ('balappa', '')], 'threat', False),
 ("कित्तूर के सिपाहियों ने, कंपनी की फ़ौज को, पीछे धकेल दिया।", [('battle+', 'speed'), ('retreat', 'dust')], 'rise', True),
 ("इसी लड़ाई में, कलेक्टर ठाकरे मारा गया। कहते हैं, रानी के सेनानी, अमटूर बालप्पा के हाथों।", [('hat', 'hush'), ('balappa+', ''), ('hat+', '')], 'tense', True),
 ("दो अंग्रेज़ अफ़सर, स्टीवनसन और इलियट, बंदी बना लिए गए।", [('captive', ''), ('captive+', '')], 'tense', False),
 ("रानी ने उन्हें छोड़ दिया, इस समझ पर, कि अब लड़ाई रुकेगी। लगा, कित्तूर जीत गया।", [('release', 'glow'), ('release+', ''), ('fort@.5,.4+', 'glow')], 'warm', False),
 ("पर कंपनी नहीं रुकी। दिसंबर की शुरुआत में, पहले से कहीं बड़ी फ़ौज, किले के बाहर खड़ी थी।", [('army', 'dust'), ('army+', ''), ('angry+', '')], 'threat', True),
 ("बड़ी तोपें, किले की दीवारों पर, गोले बरसाने लगीं।", [('siege', 'shake'), ('siege+', 'dust')], 'threat', False),
 ("कित्तूर के सिपाही, टूटती दीवारों पर भी, डटे रहे।", [('walls', ''), ('walls+', 'dust')], 'rise', False),
 ("पर चार दिसंबर को, कित्तूर का किला, अंग्रेज़ों के हाथ चला गया।", [('fall', 'hush'), ('fall+', '')], 'sad', False),
 ("रानी चेन्नम्मा को पकड़कर, बैलहोंगल के किले में, क़ैद कर दिया गया। तो क्या, कहानी यहीं ख़त्म?", [('prison', ''), ('prison+', '')], 'sad', False),
 ("नहीं। रानी के एक सेनानी, संगोल्ली रायण्णा, बच निकले थे।", [('rayanna', 'glow'), ('rayanna+', '')], 'rise', True),
 ("रायण्णा ने, गाँव गाँव जाकर, किसानों और नौजवानों की टोली बनाई।", [('band', ''), ('band+', 'glow')], 'rise', False),
 ("वो अचानक, अंग्रेज़ी दफ़्तरों और ख़ज़ानों पर हमला करते, और जंगल में ग़ायब हो जाते।", [('raid', 'speed'), ('forest', ''), ('forest+', '')], 'tense', False),
 ("इसी बीच, इक्कीस फ़रवरी अठारह सौ उनतीस को, बैलहोंगल की क़ैद में, रानी चेन्नम्मा चल बसीं।", [('prison@.5,.3+', 'hush'), ('lamp@.5,.5+', ''), ('prison', 'hush')], 'sad', False),
 ("रायण्णा फिर भी लड़ते रहे। उनके साथ, शिवलिंगप्पा भी थे। पर कब तक?", [('rayanna@.5,.3+', ''), ('band@.5,.4+', '')], 'rise', False),
 ("अप्रैल अठारह सौ तीस में, रायण्णा पकड़े गए। कहा जाता है, कुछ लोगों की मुखबिरी से।", [('forest@.5,.5+', 'hush'), ('rayanna@.5,.3', '')], 'tense', True),
 ("छब्बीस जनवरी अठारह सौ इकतीस को, नंदगढ़ के पास, एक बरगद के पेड़ पर, उन्हें फाँसी दे दी गई। ये तारीख़ याद रखिए।", [('banyan', 'hush'), ('banyan+', ''), ('rayanna@.5,.3+', 'hush')], 'sad', False),
 ("कहते हैं, उनके एक साथी ने, उनकी समाधि पर, बरगद का पौधा लगाया। वो पेड़, आज भी वहाँ है।", [('banyan@.5,.6+', 'glow'), ('banyan@.5,.3', '')], 'warm', False),
 ("छब्बीस जनवरी। आज उसी दिन, हम गणतंत्र दिवस मनाते हैं।", [('rayanna@.5,.25+', 'glow'), ('banyan+', '')], 'rise', True),
 ("आज बेंगलुरु का बड़ा रेलवे स्टेशन, क्रांतिवीर संगोल्ली रायण्णा के नाम पर है।", [('rayanna', 'glow'), ('rayanna+', '')], 'warm', False),
 ("दो हज़ार सात से, संसद भवन में, रानी चेन्नम्मा की मूर्ति खड़ी है।", [('statue', 'glow'), ('statue+', '')], 'warm', False),
 ("और हर साल अक्टूबर में, कित्तूर में, रानी की उस पहली जीत का उत्सव मनाया जाता है।", [('utsav', 'sparkle'), ('utsav+', ''), ('queen@.5,.3+', 'glow')], 'warm', False),
 ("आप रानी की जगह होते, तो ख़ज़ाना सौंप देते, या दरवाज़े बंद करते? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
