"""अनसुने योद्धा: तिलका माँझी (राजमहल की पहाड़ियाँ, भागलपुर, 1770 से 1785). Same LINES/P format as tirot.py.
Sources: Dictionary of Indian Biography (Buckland 1906), 'Cleveland, Augustus' (collector and judge of Bhagalpur, Monghyr and Rajmahal; died at sea on the Atlas in January 1784 going home for his health;
buried in South Park Street, Calcutta; a monument at Bhagalpur praising conciliation); Wikipedia 'Augustus Clevland' (born 1754, died 13 January 1784 aged 29 after a month of fever, aboard the Atlas);
The Statesman 'Bhaugulpoor Tales' and Rupa, The Great Tribal Warriors of Bharat (pensions and rent-free land to Paharia chiefs, hill assemblies, the corps of hill archers that became the Bhagalpur Hill Rangers, disbanded after 1857);
Wikipedia 'Tilka Majhi' and its talk page (D. N. Verma, K. S. Singh, Basu 2024: no contemporary record names Tilka Manjhi, British records speak of a 'Jabra/Jaora Pahadia', Santhal or Paharia unsure;
statue at Bhagalpur 1984-85, university renamed 1991); Forward Press 2020 and Jhardharohar (the popular account: treasury shared, poisoned arrow from a tree, siege, betrayal, dragged by horses, banyan tree);
TMBU university history page (renamed 1991). Bengal diwani 1765 and the 1770 famine with full revenue collection: standard history.
Hedged: the WHOLE Tilka story is told as 'लोककथा / कथा के अनुसार / कहा जाता है'; that he was the Jabra Pahadia of the records ('कुछ लेखक मानते हैं'); the arrow (set against the documented illness at sea, left open);
the treasury and the sharing; the betrayal, the horses and the banyan tree; 'first adivasi fighter' given as what some say, with historians asking for proof.
Left out because disputed or unverifiable: birth date 11 February 1750, birthplace Tilakpur, father Sundara Murmu, palm tree or banyan for the ambush, the date of the hanging (1784 or 13 January 1785),
the 'Mukti Dal', the sal-leaf messages, Eyre Coote leading the attack, the informant's reward, the ten thousand Santals, the Tilapore forest, any words or quotes of Tilka, the claim that the figure was invented in 1970.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the freedom of the hills (line 1) under a Company that took taxes even in the famine (3-4); in the folk story, the archer's life (paid at 27-29); question = arrow or fever, how did the collector die (line 0),
never settled (24); head fake = a young collector arrives, will troops climb the hills? No, he chooses friendship, pensions and an archer corps (6-9, documented); second = the folk arrow (18-19) vs the British
papers, which record a month of fever and death at sea (20-22, documented); third = Tilka's name is not in the records at all (12); re-hooks = lines 6, 10, 12, 17, 25."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'तिलका माँझी', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'एक तीर या बुखार?\\Nदो कहानियाँ'
CARDS = {}
KEYS = {'तीर', 'बुखार', 'लगान', 'अकाल', 'दोस्ती', 'लोककथा', 'काग़ज़ों', 'ख़ज़ाना', 'फाँसी', 'सबूत'}
TITLES = [('दोस्ती', 'तलवार नहीं, दोस्ती', 'slide'), ('बँट', 'दो कहानियाँ', 'punch'), ('ज़हर', 'ज़हरीला तीर?', 'punch'), ('बुखार', 'काग़ज़ों में: बुखार', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'काग़ज़ या लोगों की याद, आप किसे मानेंगे?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1780s rajmahal hills, bihar, eastern india, green forested hills, historical, single image, no text, no letters, no writing")
TILKA = "adivasi archer of the rajmahal hills of eastern india, adult man about thirty, dark brown skin, long black hair tied back, thin moustache, white cloth wrapped at the waist, red cloth band on his forehead, long bamboo bow"
CLEV = "british east india company collector of the 1780s, young adult man about twenty five, pale skin, white powdered hair tied back, dark green tailcoat, white neckcloth"
HILLMEN = "adivasi hill men of eastern india, adult men, dark brown skin, white waist cloths, red forehead bands, bamboo bows and arrows"
REDS = "indian sepoys of the 1780s in red coats, white trousers and dark turbans, muskets"
P = {
 'hook':     (f"solo, {TILKA}, close-up face, pulling the bow string to his cheek, among green leaves high in a tree, fierce eyes, head near the top, morning light, full frame picture, soft shadow at the bottom", 7101),
 'cabin':    (f"solo, {CLEV}, lying ill in a narrow wooden bunk in an old ship cabin, sweat on his pale face, eyes half closed, one swinging oil lamp, night", 7102),
 'hills':    ("wide view of low green forested hills above a wide hazy river plain, the ganges river shining far away, morning mist, no humans", 7103),
 'village':  ("small hill village of mud huts with thatched roofs among tall sal trees on a green slope, smoke from a cooking fire, evening, no humans", 7104),
 'hillmen':  (f"a group of {HILLMEN} standing on a rocky hilltop looking down at the plains, wind, morning light, seen from behind", 7105),
 'ledger':   ("an old leather account book open on a wooden desk with a feather quill pen and piles of silver coins, east india company office, candle light, no humans", 7106),
 'famine':   ("a dry cracked empty rice field under a hot white sky, a lone dead tree, an empty clay pot on the ground, no humans", 7107),
 'raid':     (f"{HILLMEN} running down a forested hill at dusk, bows in hand, dust, wide shot", 7108),
 'clev':     (f"solo, {CLEV}, standing on the veranda of a white colonial bungalow, hands behind his back, thoughtful face, palm trees, afternoon, waist-up", 7109),
 'assembly': ("adivasi hill chiefs, adult men, dark brown skin, white turbans and white shawls, sitting in a circle on mats under a huge old tree, one chief speaking with raised hand, daylight", 7110),
 'coins':    ("close-up of a pale hand in a green coat sleeve placing a small cloth bag of silver coins into a dark brown open palm, warm light", 7111),
 'rangers':  ("a long row of adivasi archers in dark green jackets and white waist cloths standing at attention with long bows, dusty parade ground, 1780s, morning", 7112),
 'tilka':    (f"solo, {TILKA}, standing on a big rock above the forest, holding his bow, wind in his hair, proud calm face, morning light, waist-up", 7113),
 'records':  ("old yellowed paper documents with faded illegible handwriting, a red wax seal and a quill on a dusty table, candle light, no humans", 7114),
 'fire':     ("village people sitting around a fire at night listening to an old storyteller, adult man with white hair, dark brown skin, white shawl, sparks rising, seen from behind the listeners", 7115),
 'refuse':   (f"solo, {TILKA}, seen from behind, walking away up a forest path, a small cloth bag of coins left lying on a rock in front, evening light", 7116),
 'forest':   ("dense sal forest with tall straight trunks, rays of sunlight through the leaves, red earth path, no humans", 7117),
 'chest':    ("an open wooden chest of silver coins on a forest floor at night, burning torch light, no humans", 7118),
 'share':    ("poor thin villagers, adult men and women, dark brown skin, very thin frail, receiving rice from big baskets in a village at dusk, warm light", 7119),
 'split':    ("an arrow and a feather quill pen lying crossed on an old hand-drawn map, candle light, dramatic shadows, no humans", 7120),
 'ambush':   ("view from high in a tree through green leaves down to a dirt road where a british man in a green coat rides past on a brown horse, morning light", 7121),
 'arrow':    ("close-up of a single arrow flying fast through the air between green leaves, motion blur, no humans", 7122),
 'ship':     ("an 18th century three-masted sailing ship on a wide grey river mouth at dusk, sails half up, calm water, no humans", 7123),
 'grave':    ("an old white stone tomb with a small obelisk among other old tombs and tall trees in a quiet cemetery, morning light, no humans", 7124),
 'jungle':   (f"solo, {TILKA}, running low between tall trees in a misty forest, bow in hand, determined face, side view", 7125),
 'siege':    (f"a line of {REDS} standing at the edge of a dark forest at dusk, campfires behind them, smoke", 7126),
 'betray':   ("a shadowy adult man in a dark shawl whispering to a british officer in a red coat outside a tent at night, lantern light, faces half hidden", 7127),
 'rope':     ("a coil of thick rope lying in the dust of a dirt road with hoofprints, evening light, no humans", 7128),
 'banyan':   ("a huge old banyan tree with hanging roots in an empty town square at dusk, a single small oil lamp burning at its foot, no humans", 7129),
 'statue':   ("present day, a stone statue of an adivasi archer holding a bow on a tall pedestal at a busy crossroads of an indian town, marigold garlands, daylight", 7130),
 'univ':     ("present day, a large old indian university building with a white gate and gardens, students walking, sunny day", 7131),
 'memory':   ("present day, sunrise over green forested hills, a bamboo bow and an arrow leaning against a rock with orange marigold flowers, no humans", 7132),
}
LINES = [
 ("एक तीर, या एक बुखार? एक अंग्रेज़ अफ़सर की मौत की, दो कहानियाँ हैं।", [('hook', 'glow'), ('cabin', 'flash'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("अठारहवीं सदी का बिहार, राजमहल की हरी पहाड़ियाँ। दाँव पर थी, इन पहाड़ों की आज़ादी।", [('hills', ''), ('hills+', ''), ('village', '')], 'history', False),
 ("इन पहाड़ों में, पहाड़िया लोग रहते थे। जंगल, तीर कमान, और अपनी आज़ादी।", [('hillmen', ''), ('village+', ''), ('hillmen+', 'glow')], 'history', False),
 ("सत्रह सौ पैंसठ में, बंगाल और बिहार का लगान वसूलने का हक़, ईस्ट इंडिया कंपनी को मिल गया।", [('ledger', ''), ('ledger+', ''), ('hills@.5,.6+', '')], 'history', False),
 ("सत्रह सौ सत्तर में, भयानक अकाल पड़ा। पर कंपनी का लगान नहीं रुका।", [('famine', 'hush'), ('famine+', ''), ('ledger@.4,.5+', '')], 'sad', True),
 ("पहाड़ और मैदान के बीच, झगड़े और हमले बढ़ते गए। कंपनी परेशान थी।", [('raid', 'dust'), ('raid+', 'speed')], 'tense', False),
 ("फिर भागलपुर में आया, एक जवान अंग्रेज़ कलेक्टर, ऑगस्टस क्लीवलैंड। तो क्या अब, पहाड़ों पर फ़ौज चढ़ेगी?", [('clev', 'flash'), ('clev@.5,.3+', '')], 'threat', True),
 ("नहीं। उम्र बस पच्चीस के आसपास, पर उसने तलवार के बजाय, दोस्ती का रास्ता चुना।", [('clev+', ''), ('assembly', 'glow')], 'warm', False),
 ("पहाड़ी सरदारों को हर साल पैसा, लगान से छूट, और पहाड़ों में अपनी सभा।", [('coins', 'glow'), ('assembly+', ''), ('coins+', '')], 'warm', False),
 ("पहाड़ी नौजवानों से, तीरंदाज़ों की एक पलटन बनी। आगे चलकर, भागलपुर हिल रेंजर्स।", [('rangers', 'dust'), ('rangers+', '')], 'warm', False),
 ("बहुत से सरदार मान गए। पर लोककथा कहती है, एक नौजवान नहीं माना।", [('assembly@.5,.4+', ''), ('tilka', 'flash'), ('tilka@.5,.25+', '')], 'rise', True),
 ("उसका नाम था, तिलका माँझी। कोई उन्हें संथाल बताता है, कोई पहाड़िया।", [('tilka+', 'glow'), ('hook', '')], 'rise', False),
 ("उस दौर के अंग्रेज़ी काग़ज़ों में, ये नाम नहीं मिलता। कुछ लेखक मानते हैं, वहाँ लिखा जाबरा पहाड़िया, यही थे।", [('records', ''), ('records+', 'hush'), ('tilka@.5,.3+', '')], 'mystery', True),
 ("इसलिए उनकी कहानी, लोगों की यादों, गीतों, और बाद की किताबों से आई है।", [('fire', 'glow'), ('fire+', '')], 'mystery', False),
 ("कथा के अनुसार, तिलका को ये तरीक़ा, लोगों को बाँटने वाला लगा। कुछ सरदारों को पैसा, बाकी को कुछ नहीं।", [('coins@.5,.5+', ''), ('refuse', ''), ('refuse+', '')], 'tense', False),
 ("वो मानते थे, ये ज़मीन और जंगल, पहाड़ के लोगों के हैं, किसी कंपनी के नहीं।", [('forest', 'glow'), ('forest+', ''), ('tilka+', '')], 'rise', False),
 ("लोककथा कहती है, उन्होंने कंपनी का ख़ज़ाना लूटा, और भूखे लोगों में बाँट दिया।", [('chest', 'flash'), ('share', 'glow'), ('share+', '')], 'rise', True),
 ("फिर आया, सत्रह सौ चौरासी का साल। और यहीं से, कहानी दो रास्तों में बँट जाती है।", [('split', ''), ('split+', 'hush')], 'mystery', False),
 ("पहली कहानी, लोगों की। तिलका एक ऊँचे पेड़ पर छिपे थे। नीचे से, क्लीवलैंड गुज़रा।", [('hook@.5,.3+', ''), ('ambush', ''), ('ambush+', '')], 'tense', False),
 ("एक ज़हर बुझा तीर चला। और अंग्रेज़ कलेक्टर, घायल हो गया।", [('arrow', 'speed'), ('hook', 'flash')], 'threat', True),
 ("अब दूसरी कहानी, अंग्रेज़ी काग़ज़ों की। उनमें, कोई तीर नहीं लिखा।", [('records@.5,.5+', 'hush'), ('split@.5,.4+', '')], 'mystery', False),
 ("उनमें लिखा है, क्लीवलैंड करीब एक महीना बुखार में रहा, और सेहत के लिए, जहाज़ से निकला।", [('cabin', ''), ('ship', ''), ('cabin+', '')], 'sad', False),
 ("तेरह जनवरी सत्रह सौ चौरासी को, एटलस जहाज़ पर, उसकी मौत हो गई। उम्र, सिर्फ़ उनतीस।", [('ship+', 'hush'), ('cabin@.5,.4+', ''), ('ship@.5,.6+', '')], 'sad', False),
 ("कलकत्ता में उसकी क़ब्र है। और भागलपुर में, उसकी याद में एक स्मारक।", [('grave', ''), ('grave+', '')], 'sad', False),
 ("तो सच क्या है? तीर, या बुखार? या तीर का घाव, और फिर बुखार? पक्का, कोई नहीं जानता।", [('split', 'flash'), ('arrow', ''), ('split+', 'hush')], 'mystery', True),
 ("और तिलका का क्या हुआ? लोककथा कहती है, वो जंगलों में छिपकर, लड़ते रहे।", [('jungle', 'speed'), ('jungle+', ''), ('forest@.5,.5+', '')], 'rise', False),
 ("कंपनी की फ़ौज ने, जंगल को घेर लिया। खाने का रास्ता काट दिया गया।", [('siege', 'dust'), ('siege+', '')], 'threat', False),
 ("कथा के अनुसार, अपने ही किसी आदमी ने भेद दे दिया। और तिलका पकड़े गए।", [('betray', ''), ('betray+', 'hush')], 'night', True),
 ("कहा जाता है, उन्हें घोड़ों के पीछे बाँधकर, भागलपुर लाया गया।", [('rope', 'hush'), ('rope+', '')], 'sad', False),
 ("और शहर के बीच, एक बरगद के पेड़ पर, उन्हें फाँसी दे दी गई।", [('banyan', 'hush'), ('banyan+', ''), ('banyan@.5,.7+', 'glow')], 'sad', False),
 ("आज भागलपुर में, उसी जगह को, तिलका माँझी चौक कहते हैं। वहाँ, उनकी मूर्ति खड़ी है।", [('statue', 'glow'), ('statue+', ''), ('statue@.5,.3+', '')], 'warm', False),
 ("उन्नीस सौ इक्यानवे में, भागलपुर विश्वविद्यालय का नाम बदला। अब वो, तिलका माँझी भागलपुर विश्वविद्यालय है।", [('univ', ''), ('univ+', 'sparkle')], 'warm', False),
 ("कुछ लोग उन्हें, अंग्रेज़ों से लड़ने वाला, पहला आदिवासी योद्धा कहते हैं। कुछ इतिहासकार, सबूत माँगते हैं।", [('records+', ''), ('tilka', 'glow'), ('fire@.5,.4+', '')], 'mystery', False),
 ("पर बिहार और झारखंड में, उनका नाम आज भी, बड़े सम्मान से लिया जाता है।", [('memory', 'glow'), ('memory+', '')], 'warm', False),
 ("सरकारी काग़ज़, या लोगों की याद? आप किस कहानी को मानेंगे? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
