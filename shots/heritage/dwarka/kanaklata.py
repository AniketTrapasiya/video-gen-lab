"""अनसुने योद्धा: कनकलता बरुआ (गोहपुर, असम, 20 सितंबर 1942). Same LINES/P format as adalaj.py.
Sources: Wikipedia (Kanaklata Barua, Mukunda Kakati; Flag of India for the 1931 Swaraj flag); Live History India, 'Kanaklata Barua: Assam's Teenage Martyr';
The Better India (2022, quoting ThePrint); The Assam Tribune, 'Rampati Rajkhowa, an unsung hero' and '1942 martyrs yet to receive proper recognition';
Know India / Wikipedia for the 1931 Congress flag (saffron, white, green, spinning wheel in the centre; the Ashoka chakra came on 22 July 1947).
Facts with two sources: born 22 December 1924 at Borangabari (Gohpur); mother died when she was five, father when she was about thirteen; left school after class three to care for the younger children;
the Mrityu Bahini; the plan to raise the flag at Gohpur police station on 20 September 1942; unarmed procession led by her with the flag; the officer's warning to turn back or be fired on;
she was shot, Mukunda Kakoti took the flag and was shot, both died that day; she was 17; statues of both before Gohpur police station; the titles Birbala/Shaheed; a Coast Guard ship named after her.
Hedged: the flag hoisted on the police station the same day by another young man ('कहते हैं'; Assam Tribune names Rampati Rajkhowa, The Better India says it was hoisted; name not spoken).
Left out because disputed or unverifiable: the size of the procession ('nearly 5,000', one report only), her reply 'you do your duty, I'll do mine', her refusal by the Azad Hind Fauj, that she led the women's wing,
who founded the Mrityu Bahini (Jyoti Prasad Agarwala or Pushpalata Das), the officer's name and who fired, 'point-blank' and a scuffle, the year of the Coast Guard ship (1997 or 2020), her last words, the time of day.
Pictures: she is always a young adult woman (17), never a child; her childhood is shown only by objects. Her death is shown only by the flag leaving her hand and being caught by another hand; no wound, fall or body.
The flag carried in 1942 is the Congress tricolour with a spinning wheel in the middle (not the chakra), and the text says so.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = her life against the guns (line 0), on one day, at one police station (1, 12); question = why did she keep walking, and will the flag go up on the station (lines 0-1),
answered only at line 29; head fake = the flag slips from her hand, it seems over, but Mukunda catches it before it falls (25-26, real); second = the 1942 tricolour had a spinning wheel, not the chakra (14, real);
re-hooks = lines 11 (no weapons, how to fight?), 13, 22 (who goes on?), 26, 28 (did the flag go up?)."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'कनकलता बरुआ', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'सत्रह साल की\\Nहाथ में तिरंगा'
CARDS = {}
KEYS = {'झंडा', 'तिरंगा', 'सत्रह', 'थाने', 'बंदूकों', 'गोली', 'चरखा', 'मुकुंद', 'शहीद', 'आज़ादी'}
TITLES = [('मृत्यु', 'मौत की सेना', 'slide'), ('चरखा', 'चक्र नहीं, चरखा', 'punch'), ('थाम', 'मुकुंद ने थामा', 'punch'), ('फहरा', 'कहते हैं, तिरंगा फहरा', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'सत्रह की उम्र में आप आगे बढ़ते?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1940s rural assam, brahmaputra valley, india, historical, single image, no text, no letters, no writing")
KANAK = "young assamese indian woman about twenty, adult, slim, light brown skin, black hair in a low bun, white mekhela chador with a thin red border, determined eyes"
FLAG = "tricolor flag, orange top stripe, white middle stripe with a small dark blue spinning wheel, green bottom stripe, on a bamboo pole"
MUKUNDA = "assamese indian man, adult about thirty, light brown skin, thin black moustache, white khadi kurta and dhoti, white cotton cap"
VILLAGERS = "adult assamese villagers, men in white dhotis and white cotton caps, women in white mekhela chadors"
POLICE = "1940s indian colonial police in khaki shirts, khaki shorts and flat khaki caps, rifles held upright"
P = {
 'hook':    (f"solo, {KANAK}, face high in the frame, looking at the viewer, holding {FLAG}, flag waving beside her, golden sky, waist-up, full frame picture", 7501),
 'flagc':   (f"low angle close view of {FLAG}, waving in strong wind against a pale blue monsoon sky, no humans", 7502),
 'kanak':   (f"solo, {KANAK}, standing on a village path between green rice fields, holding {FLAG}, soft morning light, full body", 7503),
 'village': ("small assamese village of bamboo houses with thatched roofs on stilts, tall areca nut palms, banana trees, green rice fields, misty morning, no humans", 7504),
 'river':   ("very wide brahmaputra river with sandbanks, green flat north bank with villages and tea bushes, blue hills far away, morning mist, no humans", 7505),
 'mother':  ("an empty doorway of a bamboo house, one small clay oil lamp burning on the floor, a folded white cloth beside it, evening, quiet, no humans", 7506),
 'slate':   ("a small black writing slate and a broken piece of chalk left on a wooden step, two old school books tied with string, warm afternoon light, no humans", 7507),
 'chores':  ("close-up of a young adult woman's hands winnowing rice on a round flat bamboo tray, grains flying, mud courtyard, morning sun", 7508),
 'meeting': (f"{VILLAGERS} sitting in a circle on the floor of a bamboo house at night around one kerosene lantern, serious faces, listening", 7509),
 'quit':    ("huge crowd of indian men in white cotton caps and white clothes filling a city ground, seen from behind, monsoon sky, 1942, wide shot", 7510),
 'jail':    ("empty prison cell with stone walls, a high barred window, one ray of light on a folded white blanket, no humans", 7511),
 'bahini':  ("a line of young adult assamese volunteers, men and women in white khadi clothes, standing shoulder to shoulder at dawn with right hands raised for an oath, green fields behind, front view", 7512),
 'pledge':  (f"solo, {KANAK}, right hand raised for an oath, serious eyes, dawn light on her face, waist-up", 7513),
 'thana':   ("a small 1940s colonial police station, long low wooden building with a tin roof and a veranda, a wooden gate and a tall empty flagpole in a dusty compound, palm trees, afternoon, no humans", 7514),
 'pole':    ("a folded tricolor flag with orange, white and green stripes lying on a wooden table beside a long bamboo pole and a clay oil lamp, night, no humans", 7515),
 'morning': (f"solo, {KANAK}, standing at the door of a bamboo house at sunrise, looking far away, wind in her hair, waist-up", 7516),
 'march':   (f"a very long procession of {VILLAGERS} walking on a raised mud road between flooded rice fields, aerial view, dust, daylight", 7517),
 'women':   (f"adult assamese women in white mekhela chadors walking side by side in a procession, determined brown faces, {FLAG} above them, front view", 7518),
 'lead':    (f"solo, {KANAK}, walking forward on a village road, holding with both hands {FLAG}, the flag waving above her, low angle, pale blue sky", 7519),
 'police':  (f"a line of {POLICE} standing in front of a wooden police station gate, seen from far, tense, afternoon", 7520),
 'warn':    ("solo, 1940s indian police officer, adult man, light brown skin, black moustache, khaki uniform and khaki cap, right hand raised palm out to say stop, stern face, police station veranda behind, waist-up", 7521),
 'crowd':   (f"{VILLAGERS} standing still on a dusty road, worried faces, some looking at each other, afternoon", 7522),
 'step':    (f"solo, {KANAK}, seen from behind, walking alone on an empty dusty road towards a wooden gate, holding {FLAG} high, long shadow", 7523),
 'fall':    ("a tricolor flag with orange, white and green stripes on a bamboo pole tilting in the air, thin white smoke, dust, pale sky, no humans", 7524),
 'hands':   ("close-up of a man's strong hand gripping a bamboo flag pole in mid air, the orange, white and green cloth of the flag blurred above, dust, dramatic light", 7525),
 'mukunda': (f"solo, {MUKUNDA}, holding {FLAG} high above his head, shouting, dust and thin smoke, low angle, waist-up", 7526),
 'roof':    ("silhouette of a young adult man standing on a tin roof at sunset, holding up a tricolor flag with orange, white and green stripes on a short pole, orange sky, seen from below", 7527),
 'lamp':    ("two small clay oil lamps and white flowers on a stone step at dusk, a folded tricolor flag beside them, no humans", 7528),
 'statue':  ("present day, two dark bronze statues on a stone pedestal with marigold garlands, a young indian woman in a mekhela chador holding a flag pole, and a man beside her, in front of a small police station, blue sky", 7529),
 'ship':    ("present day, a white indian coast guard patrol ship with a broad diagonal stripe on its hull cutting through blue sea waves, bright sun, no humans", 7530),
}
LINES = [
 ("सामने बंदूकें थीं, हाथ में झंडा। सत्रह साल की ये युवती, फिर भी आगे क्यों बढ़ी?", [('hook', 'glow'), ('police', ''), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("ये हैं कनकलता बरुआ, असम के गोहपुर की। दाँव पर थी उनकी जान। और सवाल था, क्या थाने पर, तिरंगा फहरेगा?", [('kanak', ''), ('thana', 'flash'), ('kanak@.5,.25+', '')], 'tense', True),
 ("जन्म, बाईस दिसंबर उन्नीस सौ चौबीस को। गाँव बरंगाबाड़ी, ब्रह्मपुत्र के उत्तर वाले किनारे पर।", [('village', ''), ('river', ''), ('river+', '')], 'history', False),
 ("पाँच साल की थीं, तब माँ चल बसीं। करीब तेरह की हुईं, तो पिता भी नहीं रहे।", [('mother', 'hush'), ('mother+', 'hush')], 'sad', False),
 ("तीसरी कक्षा के बाद, स्कूल छूट गया। छोटे भाई बहनों को, उन्होंने ही संभाला।", [('slate', ''), ('chores', ''), ('chores+', '')], 'sad', False),
 ("पर उन दिनों, गाँव गाँव में, एक ही शब्द गूँज रहा था। आज़ादी।", [('village+', ''), ('meeting', 'glow')], 'warm', False),
 ("आठ अगस्त उन्नीस सौ बयालीस। बंबई में, भारत छोड़ो का प्रस्ताव पास हुआ।", [('quit', 'flash'), ('quit+', '')], 'threat', True),
 ("गांधी जी ने कहा, करो या मरो। अगली सुबह, बड़े नेता जेल में थे।", [('quit@.5,.3+', ''), ('jail', 'hush')], 'threat', False),
 ("अब आंदोलन, गाँवों के आम लोगों के हाथ में था। किसान, छात्र, और औरतें।", [('meeting+', ''), ('march@.5,.4+', 'dust')], 'rise', False),
 ("असम के दरंग ज़िले में, नौजवानों ने एक दल बनाया। नाम था, मृत्यु बाहिनी।", [('bahini', 'flash'), ('bahini+', '')], 'rise', True),
 ("यानी, मौत की सेना। पर उनके पास हथियार नहीं थे, सिर्फ़ झंडा।", [('flagc', 'glow'), ('bahini@.5,.3+', '')], 'rise', False),
 ("कनकलता भी उसमें शामिल हुईं। उम्र, सिर्फ़ सत्रह साल। पर बिना हथियार, लड़ाई कैसी?", [('pledge', 'glow'), ('pledge+', '')], 'rise', False),
 ("योजना बनी, बीस सितंबर को, गोहपुर के पुलिस थाने पर, सबके सामने, तिरंगा फहराया जाएगा।", [('thana', ''), ('meeting@.5,.3+', '')], 'night', False),
 ("थाना, यानी अंग्रेज़ी राज की ताक़त। वहाँ झंडा, यानी एलान, ये ज़मीन हमारी है।", [('thana+', ''), ('flagc+', 'glow')], 'night', True),
 ("पर उस तिरंगे के बीच में, अशोक चक्र नहीं था। तब बीच में था, गांधी जी का चरखा।", [('flagc@.5,.5+', 'glow'), ('pole', ''), ('pole+', '')], 'mystery', True),
 ("और तय हुआ, जुलूस में सबसे आगे, झंडा लेकर चलेंगी, कनकलता।", [('morning', 'glow'), ('morning+', '')], 'rise', False),
 ("बीस सितंबर, उन्नीस सौ बयालीस। आसपास के गाँवों से, लोग जुटने लगे।", [('march', 'dust'), ('march+', '')], 'rise', True),
 ("जवान, बूढ़े, औरतें। किसी के हाथ में, कोई हथियार नहीं था।", [('women', ''), ('women+', '')], 'rise', False),
 ("सबसे आगे थीं कनकलता, दोनों हाथों में तिरंगा थामे।", [('lead', 'glow'), ('lead+', 'glow')], 'rise', False),
 ("जुलूस ने नारा लगाया, भारत छोड़ो। आवाज़, दूर खेतों तक गूँजी।", [('march@.5,.3+', 'dust'), ('women@.5,.3+', '')], 'rise', False),
 ("थाने के सामने, बंदूकों के साथ पुलिस खड़ी थी।", [('police+', 'flash'), ('thana@.5,.4+', '')], 'threat', True),
 ("थाने के अफ़सर ने चेतावनी दी, लौट जाओ, वरना गोली चलेगी।", [('warn', ''), ('warn+', '')], 'threat', False),
 ("लोग ठिठक गए, कुछ पीछे हटने लगे। अब आगे कौन जाए?", [('crowd', 'hush'), ('crowd+', '')], 'tense', False),
 ("कनकलता रुकीं नहीं। झंडा ऊँचा किया, और आगे बढ़ीं।", [('step', 'glow'), ('step+', ''), ('hook+', '')], 'tense', True),
 ("उन्हें पता था, आगे क्या हो सकता है। फिर भी, उनके क़दम नहीं रुके।", [('lead@.5,.3+', ''), ('step@.5,.4+', '')], 'tense', False),
 ("गोलियाँ चलीं। और झंडा, कनकलता के हाथ से छूट गया।", [('fall', 'shake'), ('fall+', 'dust')], 'sad', True),
 ("पर ज़मीन पर नहीं गिरा। पीछे से, मुकुंद काकोती ने, उसे थाम लिया।", [('hands', 'flash'), ('mukunda', 'glow')], 'rise', True),
 ("फिर गोली चली। मुकुंद काकोती भी, उसी दिन शहीद हुए।", [('mukunda+', 'shake'), ('fall@.5,.4+', 'hush')], 'sad', False),
 ("और कनकलता, सत्रह साल की उम्र में, वहीं शहीद हो गईं। तो क्या थाने पर, झंडा चढ़ा?", [('hands+', 'hush'), ('flagc@.5,.3+', 'hush')], 'sad', False),
 ("कहते हैं, उसी दिन, एक और नौजवान थाने पर चढ़ा, और तिरंगा फहरा दिया।", [('roof', 'glow'), ('roof+', 'glow')], 'rise', True),
 ("पाँच साल बाद, देश आज़ाद हुआ। पर वो दिन देखने के लिए, वो दोनों नहीं थे।", [('lamp', 'hush'), ('lamp+', 'hush')], 'sad', False),
 ("आज गोहपुर थाने के सामने, कनकलता और मुकुंद की मूर्तियाँ खड़ी हैं।", [('statue', 'sparkle'), ('statue@.5,.25+', '')], 'warm', False),
 ("असम उन्हें, बीरबाला और शहीद कनकलता कहकर याद करता है। उनके नाम पर स्कूल और पार्क भी हैं।", [('statue+', 'glow'), ('kanak+', 'glow')], 'warm', False),
 ("तटरक्षक बल के एक जहाज़ का नाम भी, कनकलता बरुआ है। वो आज भी, समुद्र में देश की रक्षा करता है।", [('ship', 'sparkle'), ('ship+', ''), ('ship@.4,.5+', '')], 'warm', False),
 ("एक हाथ से झंडा छूटा, तो दूसरे हाथ ने थाम लिया। शायद यही, आज़ादी की असली कहानी है।", [('hands@.5,.4+', 'glow'), ('flagc+', 'glow'), ('lead@.5,.25+', 'glow')], 'rise', False),
 ("सत्रह साल की उम्र में, उस भीड़ में आप होते, तो आगे बढ़ते? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
