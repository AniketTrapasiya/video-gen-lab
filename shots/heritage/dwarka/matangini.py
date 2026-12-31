"""अनसुने योद्धा: मातंगिनी हाज़रा (तमलुक, 29 सितंबर 1942). Same LINES/P format as adalaj.py.
Sources: August Revolution and Two Years' National Government in Midnapore (S. C. Samanta and others, Calcutta 1946, by the movement's own workers; read for 29 September: five processions at 3 p.m., the northern one led by Matangini Hazra,
the narrow way at Ban Pukur, both hands hit, the flag still held, the forehead); Who's Who of Indian Martyrs, vol. 1 (Hogla, 1870, the shout at the Governor, six months, died with the tricolour in her hand);
Banglapedia (Sonia Amin); Wikipedia (Matangini Hazra, Tamralipta Jatiya Sarkar); Business Standard / PTI.
Hedged: her words to the soldiers ('साथियों की किताब', indirect speech only); her age ('सत्तर पार', sources say 71, 72 or 73); birth year ('के आसपास'); first statue of a woman in Kolkata after independence ('कहते हैं'); why she held on ('शायद').
Left out because disputed or unverifiable: the size of her procession (6,000 in many articles, not in the workers' book), 'mostly women', the number of dead that day, the year of her salt arrest (1930 or 1932),
the number of bullets, 'Vande Mataram' as her last words, the husband's age, the officers' names, a soldier kicking the flag. Two boys killed near her are not told or shown.
Pictures: the firing and the death are shown only by the flag, the crowd and a lamp; no wound, no fall, no body.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = her life against the guns (lines 0, 12); question = why did she not let go of the flag (0, 15, 24); head fake = both arms are hit and the flag still does not fall (17); re-hooks = lines 7, 15, 19."""
EP, TITLE, NEXT = 'पूरी कहानी', 'मातंगिनी हाज़रा', 'अगली कहानी: हम्पी'
HOOK = 'सामने बंदूकें\\Nहाथ में झंडा'
CARDS = {}
KEYS = {'गोलियाँ', 'जेल', 'नमक', 'मातंगिनी', 'तिरंगा', 'झंडा', 'बंदूकें', 'आगे', 'गोली'}
TITLES = [('चेचक', 'गांधी बूढ़ी', 'slide'), ('पाँच', '5 जुलूस, 5 दिशाएँ', 'slide'), ('दोनों', 'झंडा नहीं गिरा', 'punch'), ('सरकार', 'अपनी सरकार', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आप होते तो आगे बढ़ते?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1940s rural bengal, india, historical, single image, no text, no letters, no writing")
MAT = "old bengali indian woman, about seventy years old, thin, wrinkled brown face, white hair, plain white cotton saree with its end over her head, no jewellery, calm brave eyes"
YOUNG = "young adult bengali indian woman, brown skin, black hair, plain white cotton saree over her head, no jewellery"
FLAG = "saffron white and green horizontal striped flag on a bamboo pole"
CROWD = "adult bengali villagers, men in white dhotis and women in cotton sarees"
GUARDS = "1940s indian colonial police in khaki shorts, khaki shirts and dark red turbans"
P = {
 'hook':    ("solo, old bengali indian woman, about seventy years old, thin, wrinkled brown face, white hair, plain white cotton saree with its end over her head, calm brave eyes, face high in the frame, looking at the viewer, holding a bamboo pole with the flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe, the flag waving beside her against a plain pale golden evening sky, waist-up, full frame picture", 6821),
 'mat':     ("solo, old bengali indian woman, about seventy years old, thin, wrinkled brown face, white hair, plain white cotton saree with its end over her head, calm brave eyes, standing on a village path between green rice fields, holding a bamboo pole with the flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe, soft morning light, full body", 6742),
 'village': ("small bengal village of mud huts with thatched roofs beside a pond, banana trees and coconut palms, green rice fields, misty morning, no humans", 6703),
 'hut':     ("adult bengali farmer in a white dhoti, brown skin, moustache, ploughing a wet rice field with two oxen, monsoon clouds, side view", 6704),
 'widow':   (f"solo, {YOUNG}, sitting alone in the doorway of a mud hut, looking away, one clay oil lamp beside her, evening, quiet", 6705),
 'years':   (f"solo, {MAT}, carrying a brass water pot on a path beside a pond, seen from behind, long evening shadows", 6706),
 'walkers': ("adult bengali villagers in white clothes walking along a village road, the man in front holding a bamboo pole with the flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe, seen from far, dust, morning sun", 6747),
 'salt':    (f"solo, {MAT}, sitting beside a clay stove, stirring a wide pot of boiling salt water, white steam, small pile of white salt on a leaf, open field", 6708),
 'road':    ("solo, old bengali indian woman, about seventy years old, thin, wrinkled brown face, white hair, plain white cotton saree with its end over her head, calm brave eyes, long white saree down to her ankles, walking barefoot on a long dry road under hot sun, tired but proud, wide shot, empty fields", 6749),
 'slogan':  ("solo, old bengali indian woman, about seventy years old, thin, wrinkled brown face, white hair, plain white cotton saree with its end over her head, calm brave eyes, right fist raised high in the air, mouth open, shouting, a big white colonial building with columns behind her, bright day, low angle", 6750),
 'jail':    ("empty prison cell with stone walls, a high barred window, one ray of light on a folded white blanket, no humans", 6711),
 'charkha': (f"solo, {MAT}, sitting on a mat spinning cotton thread on a wooden spinning wheel, mud hut veranda, warm light", 6712),
 'nurse':   (f"{MAT}, sitting beside an adult man lying under a blanket on a cot, holding a wet cloth and a clay bowl of water, dim mud hut, oil lamp", 6713),
 'quit':    ("huge crowd of indian men in white cotton caps and white clothes filling a city ground, seen from behind, monsoon sky, 1942, wide shot", 6714),
 'plan':    (f"adult bengali men in white dhotis sitting in a circle on the floor of a mud hut at night around one kerosene lantern, serious faces, whispering", 6715),
 'trees':   ("big fallen trees lying across a dark country road at night, moonlight, broken telegraph pole with hanging wires, mist, no humans", 6716),
 'march':   ("a very long procession of adult bengali villagers in white clothes walking on a raised road between flooded rice fields, afternoon, aerial view, dust", 6757),
 'women':   (f"adult bengali women in cotton sarees walking side by side in a procession, determined brown faces, a {FLAG} above them, afternoon sun, front view", 6718),
 'line':    (f"a line of {GUARDS} with wooden sticks and rifles held upright standing across a narrow town road, seen from far, tense, afternoon", 6719),
 'lead':    ("solo, old bengali indian woman, about seventy years old, thin, wrinkled brown face, white hair, plain white cotton saree with its end over her head, walking forward on a village road, holding with both hands a tall bamboo pole with the flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe, waving above her, pale blue sky, low angle, afternoon light", 6822),
 'pond':    ("a narrow road beside a still green village pond, bamboo and palm trees, long shadows, dust in the air, no humans", 6721),
 'back':    ("a crowd of adult bengali men with moustaches in white dhotis standing still on a narrow road between bamboo trees, worried faces, dust", 6762),
 'step':    ("solo, old bengali indian woman, about seventy years old, thin, wrinkled brown face, white hair, plain white cotton saree with its end over her head, calm brave eyes, seen from behind, walking alone on an empty narrow road, holding a tall bamboo pole with the flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe, low sun ahead, long shadow", 6763),
 'flag':    ("low angle close view of the flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe, on a bamboo pole, waving in strong wind, thin white smoke, pale golden evening sky, no humans", 6765),
 'flag2':   ("the flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe, on a bamboo pole standing alone in a field, pale golden evening sky, soft wind, thin smoke below, no humans", 6765),
 'lamp':    ("a small clay oil lamp and white flowers on the stone step of a quiet pond at dusk, reflection in still water, no humans", 6726),
 'court':   ("adult bengali villagers sitting on mats under a big banyan tree, an adult man in a white dhoti sitting at a small wooden table listening to them, lantern, evening", 6727),
 'relief':  ("adult bengali men giving rice from big sacks to villagers beside broken mud huts and fallen palm trees, flooded ground, grey sky after a storm", 6728),
 'statue':  ("present day, a dark bronze statue of an old indian grandmother, long-sleeved blouse and saree fully wrapped over both shoulders and over her hair, holding a tall plain pole, on a high stone pedestal with marigold garlands, green city park, blue sky, no humans", 6871),
}
LINES = [
 ("सामने बंदूकें थीं। फिर भी इस बूढ़ी दादी ने, झंडा क्यों नहीं छोड़ा?", [('hook', 'glow'), ('line', ''), ('hook@.62,.58+', 'glow')], 'hook', True),
 ("ये हैं मातंगिनी हाज़रा। बंगाल के मेदिनीपुर ज़िले की, सत्तर पार की एक विधवा।", [('mat', ''), ('mat@.5,.25+', '')], 'history', False),
 ("जन्म, तमलुक के पास होगला गाँव में, एक ग़रीब किसान परिवार में। वो कभी स्कूल नहीं गईं।", [('village', ''), ('hut', ''), ('hut+', '')], 'history', False),
 ("अठारह साल की उम्र में, वो विधवा हो गईं। बरसों बाद, करीब साठ की उम्र में, गांधी जी के आंदोलन से जुड़ीं।", [('widow', 'hush'), ('years', ''), ('walkers', 'dust')], 'sad', False),
 ("तब ख़ुद नमक बनाना भी, जुर्म था। मातंगिनी ने, आलिनान गाँव में नमक बनाया।", [('salt', 'glow'), ('salt+', '')], 'rise', False),
 ("पुलिस ने पकड़ा, दूर तक पैदल चलाया, फिर छोड़ दिया।", [('road', 'dust'), ('road+', '')], 'tense', False),
 ("फिर उन्होंने गवर्नर के सामने नारा लगाया, वापस जाओ। सज़ा मिली, छह महीने की जेल।", [('slogan', 'flash'), ('jail', 'hush')], 'tense', True),
 ("लौटकर वो चरखा चलातीं, और चेचक के मरीज़ों की सेवा करतीं। लोग कहने लगे, गांधी बूढ़ी। पर असली इम्तिहान, अभी बाक़ी था।", [('charkha', 'glow'), ('nurse', ''), ('charkha@.5,.3+', 'glow')], 'warm', False),
 ("अगस्त उन्नीस सौ बयालीस। भारत छोड़ो आंदोलन शुरू हुआ, और बड़े नेता जेल भेज दिए गए।", [('quit', 'flash'), ('quit+', ''), ('jail+', '')], 'threat', True),
 ("तमलुक के लोगों ने तय किया, उनतीस सितंबर को, थाने और दफ़्तरों पर तिरंगा फहराएँगे।", [('plan', 'glow'), ('plan+', '')], 'night', False),
 ("एक रात पहले, सड़कों पर पेड़ गिराए गए, तार काटे गए, ताकि फ़ौज न पहुँच सके।", [('trees', ''), ('trees+', 'dust')], 'night', False),
 ("दोपहर तीन बजे, पाँच दिशाओं से, पाँच जुलूस चले। हिंदू, मुसलमान, और बहुत सी औरतें।", [('march', ''), ('march+', 'dust'), ('women', '')], 'rise', True),
 ("आगे सिपाही खड़े थे, लाठियाँ और बंदूकें लेकर। जुलूस के पास, हथियार नहीं थे।", [('line+', 'flash'), ('women+', '')], 'threat', False),
 ("उत्तर वाले जुलूस के आगे थीं, मातंगिनी। हाथ में तिरंगा।", [('lead', 'glow'), ('lead+', 'glow')], 'rise', False),
 ("बान पुकुर नाम के तालाब के पास, रास्ता सँकरा था। वहाँ सिपाहियों ने, सबको पीछे धकेल दिया।", [('pond', ''), ('back', 'shake')], 'threat', False),
 ("लोग रुक गए। अब आगे कौन जाए?", [('back+', 'hush')], 'tense', False),
 ("मातंगिनी फिर बढ़ीं। साथियों की किताब कहती है, उन्होंने सिपाहियों से, गोली रोकने और साथ आने को कहा।", [('step', 'glow'), ('step+', ''), ('hook+', '')], 'tense', True),
 ("गोलियाँ चलीं। दोनों हाथों पर लगीं। पर झंडा, नहीं गिरा।", [('flag', 'shake'), ('flag+', 'glow')], 'rise', True),
 ("वो बढ़ती रहीं। फिर एक गोली ने, उनकी जान ले ली। तिरंगा, तब भी उनके हाथ में था।", [('flag@.5,.7+', ''), ('flag2', 'hush'), ('lamp', 'hush')], 'sad', True),
 ("उस दिन तमलुक में, और लोग भी शहीद हुए। पर बात वहीं ख़त्म नहीं हुई।", [('lamp+', 'hush'), ('march@.5,.3+', '')], 'sad', False),
 ("सत्रह दिसंबर को, लोगों ने अपनी सरकार बना ली। नाम था, ताम्रलिप्त जातीय सरकार।", [('plan@.5,.4+', 'flash'), ('flag2+', 'glow')], 'rise', True),
 ("उसकी अपनी अदालतें थीं, अपने थाने थे, और ग़रीबों के लिए मदद।", [('court', 'glow'), ('relief', '')], 'warm', False),
 ("वो करीब दो साल चली, और गांधी जी के कहने पर, उन्नीस सौ चवालीस में बंद हुई।", [('court+', ''), ('relief+', '')], 'history', False),
 ("उन्नीस सौ सतहत्तर में, कोलकाता में उनकी मूर्ति लगी। कहते हैं, आज़ादी के बाद वहाँ, किसी औरत की पहली मूर्ति।", [('statue', 'sparkle'), ('statue@.5,.25+', ''), ('statue@.5,.2', 'glow')], 'warm', False),
 ("झंडा क्यों नहीं छोड़ा? शायद इसलिए, कि वो अकेले उनका नहीं, सबका था।", [('lead@.5,.3+', 'glow'), ('flag2@.5,.3+', 'glow')], 'rise', False),
 ("आपके शहर में, किस अनसुने सेनानी की मूर्ति है? कमेंट में बताइए।", [('hook@.62,.55+', 'glow'), ('hook', 'glow')], 'end', False),
]
