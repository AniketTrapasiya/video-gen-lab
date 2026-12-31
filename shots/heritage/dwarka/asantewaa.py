"""अनसुने योद्धा: या असांतेवा (एजिसु, असांते, आज का घाना; सुनहरी चौकी की जंग, 1900). Same LINES/P format as adalaj.py.
Sources: Wikipedia (Yaa Asantewaa; War of the Golden Stool; Golden Stool, the last two drawing on Lady Hodgson's 'The Siege of Kumassi', 1901);
Encyclopedia.com, 'Yaa Asantewaa (c. 1850-1921)' (Women in World History: Besease, Ejisu/Edweso, her brother as Ejisuhene, Hodgson's demand to sit on the stool, the night council,
the siege of the fort for about three months, the night escape, fighting on at Ejisu and Offinso, capture late in 1900, exile in 1901 with fifteen others, return of her remains in 1924); search snippets from BlackPast and ModernGhana.
Facts with two sources: born about 1840 to 1850 at Besease near Ejisu; farmer; her brother, chief of Ejisu, made her queen mother; the king Prempeh I sent away by the British in 1896;
Governor Hodgson in Kumasi in March 1900 demanding the Golden Stool for himself to sit on; the stool never sat on, believed to hold the soul of the nation, legend of the priest bringing it from the sky;
the stool hidden in the forest and never handed over; the search party attacked and the British shut in Kumasi fort; the governor's breakout; a relief army; fighting for months after;
her capture and exile to the Seychelles with about fifteen others; her death there in 1921; Prempeh's return in 1924 and the burial of her remains at home; Asante annexed in 1902; Ghana free in 1957.
Hedged: her challenge to the chiefs ('कहा जाता है', paraphrase only, no quote: sources give different wordings); the gun she fired ('कहते हैं'); the legend of the stool ('कथा के अनुसार');
that she was the only woman ever chosen to lead an Asante war (said only as 'a woman at the head of the war').
Left out because disputed or unverifiable: exact birth year and age, the day of Hodgson's speech (often 28 March) and his exact words, the size of either army, the number of dead,
the date and manner of her capture (betrayed, surrendered, 1900 or 1901), the day of her death (5 or 17 October 1921), her baptism, her grandson Kofi Tene and his exile, the fake stool, the 1921 finders of the stool, the museum fire.
Why an Indian viewer should care: one line comparing it with India under the same empire (line 3) and Ghana's freedom ten years after India's (line 34).
Respect: the Golden Stool is never shown with anyone sitting on it or touching it; no British soldier is shown harming anyone; war is shown by forest, smoke, the fort and marching, no dead.
Pictures: west african people with dark brown skin, kente cloth and gold, asante buildings; Yaa Asantewaa as a generic painted likeness of a queen mother about sixty.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a British governor wants to sit on the stool that holds the nation's soul, a queen mother goes to war to save it (lines 0-1);
question = could the British take the stool (line 2), reopened when the fort is relieved (27); head fake = the governor, trapped in the fort, slips out at night and an army relieves it (26-27, real);
second head fake = the chiefs give in, she is captured and exiled, the Asante lose the war, yet the British never got the stool (29-33, real); re-hooks = lines 12, 15, 21, 27, 33."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'या असांतेवा', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'सोने की चौकी\\Nऔर एक रानी'
CARDS = {}
KEYS = {'चौकी', 'आत्मा', 'राजमाता', 'गवर्नर', 'बैठने', 'लड़ेंगी', 'अगुआ', 'किला', 'सेशेल्स', 'आज़ाद'}
TITLES = [('बैठने', 'चौकी पर बैठेगा?', 'punch'), ('अगुआ', 'जंग की अगुआ', 'slide'), ('घिरा', 'किला घिरा', 'punch'), ('लगी', 'चौकी बची रही', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आपके लिए सबसे पवित्र चीज़ क्या है?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1900 asante kingdom, ghana, west africa, tropical rainforest, historical, single image, no text, no letters, no writing")
YAA = "asante queen mother of ghana, west african woman about sixty, dark brown skin, short grey hair, wise stern face, colourful kente cloth wrapped over one shoulder, gold bead necklaces"
CHIEFS = "asante chiefs of ghana, west african men, dark brown skin, kente cloth wrapped like a toga over one shoulder, gold armbands"
WARRIORS = "asante warriors of ghana, west african men, dark brown skin, brown cloth around the waist, long flintlock muskets"
HODG = "british colonial governor of 1900, adult man in his fifties, pale skin, grey moustache, white colonial uniform, white sun helmet"
SOLDIERS = "colonial soldiers of 1900, west african men in khaki uniforms with rifles, led by a british officer in a white sun helmet"
STOOL = "the golden stool of the asante, a small sacred stool with a curved seat on a thick central pillar, completely covered in gold, small golden bells hanging from it, resting alone on a richly woven cloth"
P = {
 'hook':     (f"solo, {YAA}, face high in the frame, looking at the viewer, proud fierce eyes, golden light behind her, rainforest, waist-up, full frame picture", 7601),
 'stool':    (f"{STOOL}, on a low platform in a dark room, warm golden glow, no humans", 7602),
 'yaa':      (f"solo, {YAA}, standing in a red earth courtyard of an asante palace, hands folded, morning light, full body", 7603),
 'forest':   ("dense west african tropical rainforest, giant trees with buttress roots, hanging vines, mist, shafts of sunlight, no humans", 7604),
 'kumasi':   ("old asante town of ghana in 1900, houses with steep thatched roofs and red clay walls with white raised patterns, palm trees, red earth street, no humans", 7605),
 'sky':      ("a small golden stool with a curved seat floating down from dark storm clouds in a beam of golden light, over a forest, no humans", 7606),
 'soul':     ("a huge crowd of west african asante people in colourful kente cloth gathered in a wide courtyard, seen from behind, all facing a distant golden glow, big colourful umbrellas", 7607),
 'farm':     (f"solo, {YAA}, working a yam field with a short hoe, banana plants, rainforest edge, warm morning, side view", 7608),
 'ejisu':    (f"solo, {YAA}, standing under a huge colourful royal umbrella in a town square, attendants with drums blurred behind, afternoon", 7609),
 'prempeh':  ("a line of west african men in dark cloth walking away along a red dirt road into the rainforest, colonial soldiers with rifles beside them, seen from behind, grey sky", 7610),
 'empty':    ("an empty asante palace courtyard with red clay walls, dry leaves blowing, closed carved wooden doors, grey light, no humans", 7611),
 'hodgson':  (f"solo, {HODG}, standing on a wooden platform, speaking with one raised hand, a british flag pole behind him, bright sun, waist-up", 7612),
 'meeting':  (f"{CHIEFS} sitting in a long row on low stools under big umbrellas, listening, tense faces, wide shot, hot afternoon", 7613),
 'demand':   (f"solo, {HODG}, pointing his finger forward, demanding, arrogant face, close-up", 7614),
 'anger':    ("close-up of an old west african asante chief, dark brown skin, white beard, kente cloth over one shoulder, shocked angry eyes, sweat, harsh sunlight", 7615),
 'night':    (f"{CHIEFS} sitting in a circle around a fire at night in a forest clearing, worried faces, torch light", 7616),
 'speak':    (f"solo, {YAA}, standing by a fire at night, right fist raised, mouth open, speaking with fire in her eyes, low angle, waist-up", 7617),
 'gun':      (f"solo, {YAA}, holding a long flintlock musket pointed up at the night sky, a puff of white smoke from the muzzle, torch light, side view", 7618),
 'hide':     ("a faint golden glow hidden among the giant roots of a dark rainforest at night, ferns, fireflies, no humans", 7619),
 'search':   (f"{SOLDIERS} pushing through dense wet rainforest with rifles, heavy rain, dark green light, tense", 7620),
 'fort':     ("a white stone colonial fort of 1900 with thick walls, round corner towers and a heavy gate, in a clearing at the edge of a rainforest, grey clouds, no humans", 7621),
 'siege':    (f"{WARRIORS} crouching behind a long barricade of logs in the rainforest, a white stone fort far away through the trees, seen from behind, mist", 7622),
 'inside':   ("inside the courtyard of a stone colonial fort, tired thin colonial soldiers sitting in the shade against a wall, empty tins and water jars, heat haze", 7623),
 'escape':   ("a long line of people with lanterns slipping out of a stone fort gate at night into the rainforest, heavy rain, seen from far above", 7624),
 'army':     ("a long column of colonial soldiers of 1900 in khaki with rifles marching along a muddy path through the rainforest, carriers with loads behind, wide shot", 7625),
 'burn':     ("thick grey smoke rising above the trees of a distant rainforest village, red evening sky, no humans", 7626),
 'ship':     ("an old steamship of 1900 with one tall funnel sailing on a wide blue ocean, a small green tropical island with granite rocks far away, no humans", 7627),
 'exile':    ("solo, old west african woman about eighty, dark brown skin, white hair, plain white cloth over one shoulder, sitting on a wooden veranda of a tropical island house, looking at the sea, calm sad face", 7628),
 'return':   ("a long procession of west african asante people in dark red and black mourning cloth walking with drums under big umbrellas, dusk, wide shot", 7629),
 'festival': ("present day, a joyful asante festival in ghana, crowds in bright kente cloth, huge colourful umbrellas, drummers, sunny day, wide shot", 7630),
}
LINES = [
 ("सोने की चौकी, जिस पर राजा भी नहीं बैठता। एक अंग्रेज़ गवर्नर, उस पर बैठना चाहता था। फिर?", [('hook', 'glow'), ('stool', 'glow'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("माना जाता है, उसमें पूरे देश की आत्मा है। उसे बचाने, एक राजमाता जंग में उतरीं।", [('soul', ''), ('stool+', 'glow'), ('hook+', 'glow')], 'tense', True),
 ("क्या अंग्रेज़, वो चौकी छीन पाएँगे? ये कहानी है, या असांतेवा की। घाना में, एजिसु की राजमाता।", [('demand', ''), ('yaa', ''), ('yaa@.5,.25+', '')], 'history', True),
 ("भारत की तरह, घाना पर भी, अंग्रेज़ों का राज फैल रहा था।", [('forest', ''), ('kumasi', '')], 'history', False),
 ("ये था असांते राज्य, घने जंगलों के बीच। राजधानी थी, कुमासी।", [('kumasi+', ''), ('forest+', '')], 'history', False),
 ("सुनहरी चौकी, असांते लोगों की सबसे पवित्र चीज़ है।", [('stool', 'sparkle'), ('stool@.5,.4+', 'glow')], 'mystery', False),
 ("कथा के अनुसार, तीन सौ साल से भी पहले, एक पुजारी ने उसे आसमान से उतारा था।", [('sky', 'glow'), ('sky+', 'sparkle')], 'mystery', False),
 ("जो ज़िंदा हैं, जो गुज़र गए, और जो अभी पैदा होने हैं, सबकी आत्मा। इसीलिए उस पर, कोई नहीं बैठता।", [('soul+', 'glow'), ('soul@.5,.3+', ''), ('stool@.5,.6+', 'glow')], 'mystery', False),
 ("या असांतेवा का जन्म, अठारह सौ चालीस और पचास के बीच कभी हुआ। वो खेती करती थीं।", [('farm', ''), ('farm+', '')], 'history', False),
 ("उनके भाई, एजिसु के सरदार बने। तो उन्होंने बहन को, राजमाता बनाया।", [('ejisu', 'glow'), ('ejisu+', '')], 'history', False),
 ("असांते में राजमाता का बड़ा मान था। वो सरदार चुनने में, और सभा के फ़ैसलों में, साथ होती थीं।", [('ejisu@.5,.3+', ''), ('yaa+', ''), ('meeting@.5,.4+', '')], 'history', False),
 ("अठारह सौ छियानवे में, अंग्रेज़ों ने असांते राजा प्रेम्पे को, पकड़कर देश से दूर भेज दिया।", [('prempeh', 'hush'), ('prempeh+', '')], 'threat', True),
 ("राजा के बिना, लोग बेचैन थे। पर असली तूफ़ान, अभी बाकी था।", [('empty', 'hush'), ('empty+', '')], 'tense', False),
 ("मार्च उन्नीस सौ में, अंग्रेज़ गवर्नर फ़्रेडरिक हॉजसन, कुमासी पहुँचा।", [('hodgson', 'flash'), ('hodgson+', '')], 'threat', True),
 ("उसने सरदारों की सभा बुलाई, और सुनहरी चौकी माँगी।", [('meeting', ''), ('meeting+', '')], 'threat', False),
 ("उसने पूछा, वो चौकी, उसके बैठने के लिए, क्यों नहीं लाई गई?", [('demand', 'shake'), ('demand+', '')], 'threat', True),
 ("सभा में सन्नाटा छा गया। जिस पर राजा भी नहीं बैठता, उस पर एक विदेशी?", [('anger', 'hush'), ('anger+', '')], 'tense', False),
 ("उस रात, सरदार छिपकर मिले। कई डरे हुए थे, कुछ समझौता चाहते थे।", [('night', ''), ('night+', '')], 'night', False),
 ("तब या असांतेवा खड़ी हुईं। कहा जाता है, उन्होंने ललकारा, अगर मर्द नहीं लड़ेंगे, तो हम औरतें लड़ेंगी।", [('speak', 'flash'), ('speak+', ''), ('night@.5,.3+', '')], 'rise', True),
 ("कहते हैं, उन्होंने बंदूक चलाकर, अपना फ़ैसला सुना दिया।", [('gun', 'flash'), ('gun+', '')], 'rise', True),
 ("सरदारों ने उन्हें, जंग की अगुआ चुना। एक औरत, पूरी जंग के सबसे आगे।", [('speak@.5,.3+', 'glow'), ('siege', 'dust')], 'rise', False),
 ("सुनहरी चौकी, घने जंगल में छिपा दी गई।", [('hide', 'sparkle'), ('hide+', '')], 'mystery', False),
 ("अंग्रेज़ अफ़सर, सिपाही लेकर उसे ढूँढने निकले। पर जंगल में घिर गए, और किले में भागे।", [('search', 'speed'), ('search+', ''), ('fort', '')], 'tense', True),
 ("अब कुमासी का पत्थर का किला, चारों तरफ़ से घिरा था। गवर्नर ख़ुद, अंदर फँसा था।", [('fort+', ''), ('siege+', 'dust')], 'tense', False),
 ("असांते योद्धाओं ने, जंगल में लकड़ी के मोर्चे बनाए, और रास्ते बंद कर दिए।", [('siege@.5,.4+', ''), ('forest@.5,.3+', '')], 'tense', False),
 ("हफ़्ते बीते, फिर महीने। किले में खाना, घटता गया।", [('inside', 'hush'), ('inside+', '')], 'tense', False),
 ("करीब तीन महीने बाद, गवर्नर पत्नी और सिपाहियों के साथ, रात में निकल भागा।", [('escape', 'rain'), ('escape+', '')], 'night', True),
 ("फिर एक बड़ी अंग्रेज़ी फ़ौज आई, और किले को छुड़ा लिया। अब चौकी का क्या होगा?", [('army', 'dust'), ('army+', ''), ('hide@.5,.5', 'hush')], 'threat', True),
 ("पर या असांतेवा नहीं रुकीं। कई महीने, जंगलों में लड़ाई चलती रही।", [('hook@.5,.3+', 'glow'), ('burn', '')], 'tense', False),
 ("आख़िर सरदार एक एक कर हार गए। वो भी पकड़ी गईं। असांते, जंग हार गया।", [('burn+', 'hush'), ('empty@.5,.4+', 'hush')], 'sad', False),
 ("उन्हें, करीब पंद्रह साथियों के साथ, सेशेल्स भेज दिया गया। हिंद महासागर का एक दूर द्वीप।", [('ship', ''), ('ship+', '')], 'sad', False),
 ("वहीं, उन्नीस सौ इक्कीस में, उन्होंने आख़िरी साँस ली। घर लौटे बिना।", [('exile', 'hush'), ('exile+', 'hush')], 'sad', False),
 ("उन्नीस सौ चौबीस में, राजा प्रेम्पे लौटे। और या असांतेवा को भी, सम्मान से, अपनी मिट्टी में विदा किया गया।", [('return', ''), ('return+', ''), ('exile@.5,.3+', 'glow')], 'warm', False),
 ("पर सुनहरी चौकी? वो कभी अंग्रेज़ों के हाथ नहीं लगी। वो आज भी, असांते के पास है।", [('stool+', 'sparkle'), ('stool', 'glow'), ('hide@.5,.4+', '')], 'rise', True),
 ("उन्नीस सौ सत्तावन में, घाना आज़ाद हुआ। भारत की आज़ादी के, ठीक दस साल बाद।", [('festival', 'sparkle'), ('festival+', '')], 'warm', False),
 ("आज घाना में, या असांतेवा का नाम, हिम्मत की निशानी है।", [('yaa@.5,.3+', 'glow'), ('festival@.5,.3+', 'glow')], 'warm', False),
 ("आपके परिवार या देश की, सबसे पवित्र चीज़ क्या है? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
