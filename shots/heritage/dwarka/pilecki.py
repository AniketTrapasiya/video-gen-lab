"""अनसुने योद्धा: विटोल्ड पिलेत्स्की (पोलैंड, 1940 से 1948). International story. Same LINES/P format as tirot.py.
Sources: Wikipedia 'Witold Pilecki' (born 1901, cavalry officer, Secret Polish Army 9 November 1939, Warsaw round-up 19 September 1940, name Tomasz Serafinski, Auschwitz 21 to 22 September 1940,
number 4859, the underground ZOW, first report October 1940, reports carried out by released prisoners, radio transmitter until autumn 1942, escape from the bakery on the night shift of 26 to 27 April 1943
with two others, cut telephone line, Witold's Report, Warsaw Uprising 1944, arrest 8 May 1947, show trial, shot 25 May 1948 at Mokotow prison, burial place unknown, Order of the White Eagle 2006);
Holocaust Memorial Day Trust, hmd.org.uk (deliberate arrest 19 September 1940, two days held, number 4859 for two and a half years, first report out in October 1940 with a released inmate,
reached the government in exile in London in March 1941, radio from smuggled parts, April 1943 escape with two companions by removing the bolts of a heavy door, about 100 km in about a week,
arrest 1947, sham trial, executed 25 May 1948 at Mokotow, exonerated 1990); Jewish Virtual Library (Tomasz Serafinski, information to Britain from 1941, two companions, 25 May 1948, White Eagle 2006);
ANSA and Polskie Radio (execution 25 May 1948). India link: culture.pl, Smithsonian Magazine, Polish IPN 'Balachadi' (the Jam Saheb of Nawanagar sheltered Polish refugee children at Balachadi near Jamnagar from 1942;
numbers differ, 600 to 1,000, so said only 'सैकड़ों'; Square of the Good Maharaja in Warsaw).
Hedged: that almost no one else ever did this ('शायद ही किसी ने'); messages sent by the radio until autumn 1942 (line dropped 30 Dec, not spoken now); his plan of an uprising from inside ('योजना थी', no claim it was near).
Left out because disputed or unverifiable: the exact day of the escape (26 or 27 April, Easter night in another account; said only 'अप्रैल'), the names of his two companions, the five-man cells,
details of the plan with the Home Army and why it never came, the Gestapo hunt for the network, torture after his 1947 arrest, the name of the executioner, any last words or quotes,
death numbers in the camp (said only 'बेगुनाह लोगों की हत्या', no number), his wife and children (no children shown or named).
Pictures: no prisoner suffering, no camp horrors, no children; the camp only as wire, a gate, a candle; his death only as an empty chair in a beam of light.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a man walks into Auschwitz on purpose; if his real name comes out he is lost (lines 0-1);
question = will he ever get out alive, and will the truth get out (line 1); head fake = the uprising from inside waits for the secret army, the attack never comes (21-22, real);
second head fake = he escapes, writes his report, fights on; the war ends, but instead of a hero's honour his own new government arrests and shoots him (30-32, real);
re-hooks = lines 7, 14, 17, 22, 23, 30."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'विटोल्ड पिलेत्स्की', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'ख़ुद पकड़ा गया\\Nसच के लिए'
CARDS = {}
KEYS = {'जानबूझकर', 'आउशवित्ज़', 'नंबर', 'सच', 'रिपोर्ट', 'रेडियो', 'बोल्ट', 'सम्मान', 'गोली', 'बेक़सूर'}
TITLES = [('नंबर', 'क़ैदी नंबर 4859', 'punch'), ('रिपोर्ट', 'पहली रिपोर्ट बाहर', 'slide'), ('भाग', 'फ़रार', 'punch'), ('मुक़दमा', 'झूठा मुक़दमा', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आप ख़ुद अंदर जाते?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1940s occupied poland, europe, world war two era, muted cold colours, historical, single image, no text, no letters, no writing")
PIL = "polish man of the 1940s, adult man about forty, fair skin, short light brown hair combed back, clean-shaven, calm serious grey eyes, thin face"
COAT = f"{PIL}, dark grey wool overcoat, flat cap"
CAMP = f"{PIL}, very short hair, blue-grey striped prisoner jacket and round striped cap"
P = {
 'hook':     (f"solo, {COAT}, close-up face, head near the top, calm determined eyes looking at the viewer, barbed wire fence blurred behind in dawn fog, cold light, full frame picture, soft shadow at the bottom", 7401),
 'officer':  (f"solo, {PIL}, polish cavalry officer of the 1930s, khaki uniform, square-topped peaked cap, standing beside a brown horse, green meadow, morning light, waist-up", 7402),
 'palace':   ("a white indian palace with domes and arches beside a calm lake in gujarat, 1940s, palm trees, warm sunny morning, no humans", 7403),
 'invade':   ("a long column of grey military trucks and tanks on a country road in poland under dark clouds, 1939, seen from far away, no faces", 7404),
 'warsaw':   ("a grey empty street of old warsaw in 1940, tall old townhouses, cobblestones, red and white tram, cold autumn light, no humans", 7405),
 'secret':   (f"solo, {COAT}, sitting at a wooden table in a dim brick cellar, studying papers by one candle, serious face", 7406),
 'wire':     ("barbed wire on tall concrete fence posts at dawn, thick fog, wooden watchtower far away, cold blue light, no humans", 7407),
 'street':   ("1940 warsaw street, german soldiers in grey-green uniforms and steel helmets, a long line of men in overcoats and hats standing against a wall, seen from far away, grey morning", 7408),
 'stand':    (f"solo, {COAT}, standing very still among a crowd of men in hats, collar up, calm eyes looking straight ahead, grey street, waist-up", 7409),
 'papers':   ("close-up of a man's hand holding a small worn grey identity card with a tiny photo, cold light, blurred street behind", 7410),
 'train':    ("an old freight train standing at a small station at night in the rain, steam, one dim lamp, no humans", 7411),
 'gate':     ("a plain iron camp gate between brick buildings at night, lamps on posts, fog, barbed wire, no humans", 7412),
 'inside':   (f"solo, {CAMP}, standing still outside a red brick barrack at dawn, fog, calm watchful eyes, waist-up", 7413),
 'whisper':  ("two men in blue-grey striped prisoner jackets and caps, fair skin, talking quietly beside a red brick wall at dusk, side view, calm faces", 7414),
 'bread':    ("close-up of two hands in striped sleeves passing a small piece of dark bread from one to the other, soft light, dark background", 7415),
 'note':     ("close-up of a tiny folded paper note being hidden inside the hem of a grey wool coat, fingers, candle light", 7416),
 'road':     ("a lone man in a grey overcoat and hat walking away along an empty country road at dawn, fields, mist, seen from behind", 7417),
 'london':   ("a 1940s london office, desk with stacked papers and a black telephone, rain on the tall window, big ben tower far through the rain, no humans", 7418),
 'radio':    ("a homemade radio transmitter of wires, glass valves and a small dial hidden under lifted wooden floorboards, faint warm glow, dark room, no humans", 7419),
 'candle':   ("one small candle burning on a wooden windowsill, barbed wire outside the window at night, quiet, no humans", 7420),
 'plan':     (f"solo, {CAMP}, close-up face at night, eyes looking up, thinking, cold moonlight, dark background", 7421),
 'bakery':   ("a small brick bakery building with glowing windows beside a road at night, a fence and lamp posts far behind, spring night, no humans", 7422),
 'door':     ("close-up of hands quietly sliding a heavy iron bolt on a thick wooden door, night, dim warm light from behind", 7423),
 'wirecut':  ("a wooden telephone pole at night with a cut wire hanging down, stars, dark field, no humans", 7424),
 'fields':   ("three small figures of men running across a misty field towards a dark forest at dawn, seen from far behind, wide shot", 7425),
 'writing':  (f"solo, {PIL}, white shirt, writing on many pages at a wooden table by an oil lamp in a farmhouse room, night, focused face", 7426),
 'uprising': (f"solo, {PIL}, 1944, steel helmet, red and white armband on a grey jacket, crouching behind a barricade of stones in a ruined city street, dust, serious face", 7427),
 'arrest':   ("a long dark prison corridor with closed metal doors, one cold ceiling lamp, 1940s, no humans", 7428),
 'chair':    ("an empty wooden chair in a bare grey prison cell, a single beam of light from a small high window falling on it, dust in the air, no humans", 7429),
 'flowers':  ("present day, red and white flowers and many small candles in front of a grey stone memorial wall, soft morning light, no humans", 7430),
}
LINES = [
 ("कोई अपनी मर्ज़ी से, नाज़ी कैंप में क्यों जाएगा? एक आदमी गया। जानबूझकर।", [('hook', 'glow'), ('wire', 'flash'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("असली नाम खुला, तो बचना मुश्किल। और क्या वो, कभी ज़िंदा बाहर आ पाएगा?", [('papers', ''), ('gate', 'hush'), ('hook+', '')], 'tense', True),
 ("ये थे विटोल्ड पिलेत्स्की, पोलैंड की फ़ौज के, एक घुड़सवार अफ़सर।", [('officer', ''), ('officer+', '')], 'history', False),
 ("हमारे लिए क्यों ख़ास? इसी युद्ध में, जामनगर के महाराजा ने, सैकड़ों पोलिश बच्चों को घर दिया था।", [('palace', 'glow'), ('palace+', ''), ('officer@.5,.3+', '')], 'warm', False),
 ("सितंबर उन्नीस सौ उनतालीस में, हिटलर की जर्मनी ने, पोलैंड पर हमला किया। फिर सोवियत संघ ने भी।", [('invade', 'dust'), ('invade+', '')], 'threat', True),
 ("पोलैंड पर कब्ज़ा हो गया। पिलेत्स्की ने, वारसॉ में, एक गुप्त सेना बनाने में मदद की।", [('warsaw', 'hush'), ('secret', ''), ('secret+', '')], 'tense', False),
 ("उन्हीं दिनों, एक नए कैंप की ख़बरें आने लगीं। नाम था, आउशवित्ज़।", [('wire', ''), ('wire+', 'hush')], 'mystery', True),
 ("वहाँ गए लोग, कम ही लौटते थे। अंदर का सच, बाहर कोई नहीं जानता था।", [('gate', ''), ('gate+', ''), ('secret@.5,.3+', '')], 'mystery', False),
 ("तब पिलेत्स्की ने, एक ऐसा काम चुना, जो शायद ही किसी ने कभी किया हो।", [('secret@.5,.4', ''), ('hook@.5,.3+', 'glow')], 'rise', True),
 ("वो ख़ुद पकड़े जाएँगे, कैंप के अंदर जाएँगे, और वहाँ से ख़बरें बाहर भेजेंगे।", [('hook+', ''), ('wire@.5,.4+', ''), ('note', '')], 'rise', False),
 ("उन्नीस सितंबर उन्नीस सौ चालीस। वारसॉ की एक गली में, जर्मन सिपाही, लोगों को पकड़ रहे थे।", [('street', 'dust'), ('street+', '')], 'threat', False),
 ("पिलेत्स्की भागे नहीं। वो जानबूझकर, पकड़े गए लोगों के साथ खड़े रहे।", [('stand', ''), ('stand+', '')], 'tense', True),
 ("उनकी जेब में, एक नक़ली नाम का कागज़ था। तोमाश सेराफ़िन्स्की।", [('papers+', ''), ('papers@.5,.4+', '')], 'mystery', False),
 ("दो दिन बाद, वो आउशवित्ज़ पहुँचे। अब उनकी पहचान थी, एक नंबर। चार हज़ार आठ सौ उनसठ।", [('train', 'rain'), ('gate@.5,.4+', ''), ('inside', '')], 'sad', True),
 ("वहाँ हर दिन, डर और भूख थी। पर पिलेत्स्की का असली काम, अभी शुरू हुआ था।", [('inside+', 'hush'), ('inside@.5,.3+', '')], 'sad', False),
 ("उन्होंने धीरे धीरे, भरोसे के क़ैदियों की, छोटी गुप्त टोलियाँ बनाईं, जो एक दूसरे की मदद करतीं, और ख़बरें जुटातीं।", [('whisper', ''), ('whisper+', ''), ('bread', 'glow')], 'rise', False),
 ("अक्टूबर उन्नीस सौ चालीस में, उनकी पहली रिपोर्ट, कैंप से बाहर पहुँच गई।", [('note+', 'glow'), ('road', '')], 'rise', True),
 ("कैसे? जो क़ैदी रिहा होते, वो ख़बरें छुपाकर, बाहर ले जाते।", [('note@.5,.5+', ''), ('road+', '')], 'mystery', False),
 ("ये ख़बरें, वारसॉ से होकर, लंदन में बैठी, पोलैंड की सरकार तक पहुँचीं।", [('london', ''), ('london+', '')], 'history', False),
 ("कैंप के अंदर, चोरी छिपे जुटाए पुर्ज़ों से, एक रेडियो भी बनाया गया।", [('radio', 'glow'), ('radio+', ''), ('radio@.5,.4+', 'sparkle')], 'mystery', True),
 ("सच बाहर आया। कैंप में, बेगुनाह लोगों की हत्या हो रही थी, ज़्यादातर यहूदियों की।", [('candle', 'hush'), ('candle+', ''), ('wire@.5,.5', 'hush')], 'sad', False),
 ("पिलेत्स्की की योजना थी, बाहर की गुप्त सेना आए, तो अंदर से भी विद्रोह हो।", [('plan', ''), ('whisper@.5,.3', ''), ('wire+', '')], 'tense', False),
 ("पर वो हमला, कभी नहीं हुआ। और अंदर, ख़तरा हर दिन बढ़ता गया।", [('gate+', 'hush'), ('plan+', '')], 'tense', True),
 ("करीब ढाई साल बाद, उन्होंने तय किया, अब बाहर जाकर, ख़ुद सच बताना होगा। पर निकलें कैसे?", [('plan@.5,.3+', 'glow'), ('hook@.5,.3', ''), ('gate@.5,.5+', '')], 'rise', True),
 ("अप्रैल उन्नीस सौ तैंतालीस। रात की पाली में, वो कैंप के बाहर, एक बेकरी में थे।", [('bakery', ''), ('bakery+', '')], 'night', False),
 ("दो साथियों के साथ, उन्होंने चुपचाप, एक भारी दरवाज़े के बोल्ट खोले।", [('door', ''), ('door+', '')], 'tense', True),
 ("टेलीफ़ोन का तार काटा, और अंधेरे में, भाग निकले।", [('wirecut', 'flash'), ('fields', 'speed')], 'tense', True),
 ("करीब एक हफ़्ते तक, खेतों और जंगलों से, पैदल चले। करीब सौ किलोमीटर।", [('fields+', ''), ('road@.5,.4+', '')], 'rise', False),
 ("बाहर आकर, उन्होंने वो सब लिखा, जो अंदर देखा था। आज वो, विटोल्ड की रिपोर्ट कहलाती है।", [('writing', 'glow'), ('writing+', '')], 'warm', False),
 ("उन्नीस सौ चौवालीस में, वो वारसॉ के विद्रोह में भी लड़े।", [('uprising', 'dust'), ('uprising+', '')], 'tense', False),
 ("युद्ध ख़त्म हुआ। क्या अब, हीरो का सम्मान मिला? नहीं। पोलैंड में, अब कम्युनिस्ट सरकार थी।", [('warsaw+', 'hush'), ('warsaw@.5,.4+', ''), ('officer@.5,.3', '')], 'tense', True),
 ("उन्नीस सौ सैंतालीस में, उसी सरकार ने उन्हें गिरफ़्तार किया। झूठा मुक़दमा चला।", [('arrest', ''), ('arrest+', '')], 'threat', True),
 ("पच्चीस मई उन्नीस सौ अड़तालीस को, वारसॉ की एक जेल में, उन्हें गोली मार दी गई। उनकी क़ब्र, आज तक नहीं मिली।", [('chair', 'hush'), ('chair+', ''), ('candle@.5,.5+', 'hush')], 'sad', False),
 ("कम्युनिस्ट राज ख़त्म होने के बाद, पोलैंड ने उन्हें बेक़सूर माना। दो हज़ार छह में, देश का सबसे बड़ा सम्मान दिया।", [('flowers', 'glow'), ('flowers+', ''), ('officer@.5,.3+', '')], 'warm', False),
 ("आप उनकी जगह होते, तो क्या ख़ुद, उस गेट के अंदर जाते? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
