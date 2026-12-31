"""सच्ची कहानी: कुष्ठ रोग (हैन्सन्स डिज़ीज़). क्या है, लोग क्यों डरते थे, और ये कैसे ठीक होने लगा. Same LINES/P format as noor.py.
Sources: WHO fact sheet 'Leprosy' (M. leprae; droplets from nose and mouth of an untreated person after prolonged close contact, not casual contact; skin patches with reduced
sensation, nerve damage; curable with MDT, 6 or 12 months; WHO supplies MDT free; about 200,000 new cases a year); CDC 'About Hansen's disease' (slow-growing bacteria; signs can take
up to 20 years; not spread by shaking hands, sitting nearby or talking; about 95% of people cannot get it; lost feeling leads to unnoticed burns and cuts; fingers and toes do not simply
fall off; curable); WHO Weekly Epidemiological Record 79/27 '25 years of MDT' and WHO leprosy treatment page (study group recommended MDT 1981, page also says 1982; free since 1995;
dapsone, rifampicin, clofazimine); Tidsskriftet 2023 and Univ. of Bergen (Hansen saw rod-shaped bodies in Bergen, 1873); CDC/NIAID archive and Wikipedia 'Guy Henry Faget' (Promin tried
at Carville from March 1941, dapsone tablets later, dapsone resistance first noted 1964); NPS Kalaupapa pages (exile from 1866; Father Damien arrived 10 May 1873, diagnosed 1884, died
15 April 1889); mkgandhi.org and gandhiashramsevagram.org, Live History India (Parchure Shastri, Sanskrit scholar, a hut near Gandhi's at Sevagram, Gandhi tended him); Wikipedia 'Baba
Amte', Tribune, rural.tourism.gov.in (Anandwan near Warora, Maharashtra); WHO India feature (Anti-Leprosy Day 30 January, Gandhi's martyrdom day; 2019-20 India 56.6% of global new
cases); PIB 2025 document and DGHS NLEP page (national elimination December 2005, under 1 in 10,000; all NLEP services free at government facilities); Bar & Bench, LiveLaw, PRS
(Personal Laws (Amendment) Act 2019 removed leprosy as a ground for divorce); Science Museum Group clapper record and Newcastle Univ. (bell or clapper in medieval Europe).
Hedged: 'करीब पंचानवे प्रतिशत'; 'कई हिस्सों में' for the bell or clapper (historians say the rule was not everywhere); 'कभी बीस साल तक'; 'आधे से ज़्यादा' for India's share (56-66% across years).
Left out because disputed or unverifiable: 'first bacterium ever linked to a human disease'; the exact years Parchure Shastri came to Sevagram (1939 or 1940) and Anandwan was founded
(1949 or 1951); the MDT year 1982; the treatment length (WHO 6-12 months, CDC 1-2 years); '16 million cured'; the Lepers Act 1898 repeal year; Damien's quotes; any ancient-text name or date.
Sensitive: no wounds or deformity in any picture; disease shown only by a pale patch, a bandaged hand, a closed gate, a bell; 'कुष्ठ रोग से प्रभावित लोग', never a label word.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = one numb patch and a person loses home, village and family (lines 0-1), and only early treatment saves the nerves (line 35);
question = was the fear right, and can it be beaten (line 3); head fake = 'fingers rot and fall off' (line 5) is wrong: it attacks nerves, unfelt injuries do the harm (lines 11-13, real);
second head fake = dapsone looked like victory, then resistant bacteria by 1964 (lines 26-27, real); third = eliminated in 2005, yet over half of new cases are in India (lines 31-32, real);
re-hooks = lines 6, 17, 25, 28, 32."""
EP, TITLE, NEXT = 'सच्ची कहानी', 'कुष्ठ रोग', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'अपनों ने भी छोड़ा\\Nपर क्यों?'
CARDS = {}
KEYS = {'डर', 'सुन्न', 'जीवाणु', 'नसों', 'छूने', 'बस्तियों', 'सेवा', 'तीन', 'मुफ़्त', 'ठीक'}
TITLES = [('जीवाणु', 'श्राप नहीं, जीवाणु', 'punch'), ('नसों', 'असली हमला नसों पर', 'slide'), ('तीन', 'तीन दवाएँ', 'punch'), ('मुफ़्त', 'इलाज मुफ़्त', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'डर बड़ा था या बीमारी?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, soft shadows, "
         "detailed background, historical, gentle respectful mood, single image, no text, no letters, no writing, no blood, no wounds")
WOMAN = "indian village woman, adult about thirty five, brown skin, black hair in a low bun, plain faded blue cotton saree with the end over her head, small red bindi, gentle face"
HANSEN = "norwegian doctor of the 1870s, adult man about thirty, pale skin, light brown hair, full short brown beard, dark three-piece suit, white shirt"
DAMIEN = "belgian catholic priest of the 1870s, adult man about thirty five, pale sunburnt skin, short dark hair, small round spectacles, plain black cassock"
GANDHI = "elderly indian man, very thin frail, narrow bony shoulders, bald head, round wire spectacles, short white moustache, white cotton dhoti, white shawl over one shoulder"
AMTE = "indian man in his thirties, brown skin, short black hair, thick black moustache, plain white kurta and pyjama"
DOCTOR = "indian woman doctor, adult about thirty, brown skin, black hair tied back, white coat, stethoscope around her neck, kind smile"
P = {
 'hook':    (f"solo, {WOMAN}, close-up face high in the frame, looking at the viewer, sad teary eyes, standing behind the bars of an old closed iron gate, evening light, full frame picture, soft shadow at the bottom", 7901),
 'patch':   ("close-up of the brown forearm of an adult indian woman, one small smooth pale lighter oval patch on the skin, a fingertip touching it gently, soft clean light, healthy skin, no wounds", 7902),
 'gate':    ("an old indian village house with a closed wooden door, a small tied cloth bundle left on the stone step, dusk, long shadows, quiet, no humans", 7903),
 'walk':    (f"solo, {WOMAN}, seen from behind, walking alone on a dusty village road with a cloth bundle, long shadow, orange dusk sky", 7904),
 'scroll':  ("old palm-leaf manuscripts tied with string beside a small clay oil lamp on a low wooden table, warm lamp light, dust, no humans", 7905),
 'bell':    ("a small old brass hand bell and a wooden clapper lying on a wet cobbled medieval european street, fog, closed wooden doors of stone houses behind, grey morning, no humans", 7906),
 'bergen':  ("19th century norwegian harbour town, rows of wooden houses with steep roofs along a fjord, sailing boats, green mountains, grey cloudy sky, no humans", 7907),
 'hansen':  (f"solo, {HANSEN}, looking into an old brass microscope on a wooden desk, glass slides, oil lamp, tall window, focused face, upper body", 7908),
 'micro':   ("an old brass microscope on a wooden desk beside a tall window, glass slides and a notebook with a pen, oil lamp, 1870s laboratory, no humans", 7909),
 'rods':    ("view through a microscope, a bright round circle of light, many tiny thin red rod-shaped bacteria in small clusters on a pale blue background, dark edges, scientific, no text", 7910),
 'slow':    ("an old wooden hourglass with sand slowly falling, standing on a desk by a window, light changing from morning to evening, dust in the light, no humans", 7911),
 'nerve':   ("glowing blue lines of nerves branching through the outline of a human arm and open hand, soft medical illustration on a dark background, calm, no skin, no text", 7912),
 'hot':     ("close-up of a brown adult hand holding a steaming steel cup of hot tea, steam rising, kitchen window light, calm", 7913),
 'bandage': ("close-up of an adult brown hand wrapped in a clean white cotton bandage resting gently on a lap, plain cotton clothes, soft warm light, no blood, no wounds visible", 7914),
 'hands':   ("close-up of two adult brown hands in a warm friendly handshake, soft golden light, blurred village background", 7915),
 'cough':   ("solo, adult indian man, brown skin, short black hair, grey shirt, coughing into his elbow, tiny droplets glinting in a beam of sunlight, dim room, side view", 7916),
 'crowd':   ("a crowd of smiling indian people of all ages walking on a sunny busy market street, men women and elderly, bright clothes, healthy, wide shot", 7917),
 'molokai': ("huge green sea cliffs dropping to a flat lonely peninsula with small white wooden houses and a small white church, blue pacific ocean, hawaii, 1870s, no humans", 7918),
 'damien':  (f"solo, {DAMIEN}, sleeves rolled up, carrying wooden planks to build a small wooden house, palm trees, tropical sun, determined kind face", 7919),
 'candle':  ("one candle burning on a wooden windowsill beside a small plain wooden cross, dark ocean and stars outside, quiet, no humans", 7920),
 'ashram':  ("a row of low whitewashed huts with red tiled roofs behind a closed old iron gate, a big neem tree, dry indian countryside, 1930s, no humans", 7921),
 'gandhi':  (f"solo, {GANDHI}, sitting on a mat on a mud floor, holding a brass bowl of water and a folded white cloth, gentle caring face, simple mud hut, morning light", 7922),
 'kuti':    ("a small simple mud-walled hut with a sloping clay tile roof, a rope cot and a clay water pot inside the open doorway, indian ashram, trees, morning light, no humans", 7923),
 'amte':    (f"solo, {AMTE}, standing on dry rocky barren land holding a hoe, sunrise behind him, determined calm face, maharashtra countryside", 7924),
 'farm':    ("indian men and women working together in green vegetable fields, some with clean white bandaged hands, no blood, smiling, carrying baskets, morning sun, wide shot", 7925),
 'vial':    ("1940s glass medicine vials and an old glass syringe on a white enamel hospital tray, metal hospital bed blurred behind, soft window light, no humans", 7926),
 'pills':   ("close-up of a few small round white tablets in an open adult brown palm, soft light, hopeful", 7927),
 'mdt':     ("three small neat piles of medicine on a white table: red capsules, small white tablets and dark brown soft round capsules, soft clean light, no packets, no text", 7928),
 'doctor':  (f"solo, {DOCTOR}, standing in a small village health centre room, holding a sheet of blister-packed pills, warm morning light, upper body", 7929),
 'clinic':  ("a small rural indian government health centre building with pale yellow walls and a veranda, patients waiting on a bench, neem tree, morning, no signboards", 7930),
 'gavel':   ("a wooden judge's gavel resting on a closed thick old law book on a dark wooden desk, soft light, no text, no humans", 7931),
 'smile':   (f"solo, {WOMAN}, smiling warmly, standing in an open iron gate, sunlight, flowers by the gate, upper body", 7932),
 'diya':    ("a pair of round wire spectacles and a folded white khadi cloth beside a small lit clay oil lamp on a low wooden table, marigold petals, calm, no humans", 7933),
}
LINES = [
 ("एक बीमारी, जिसके डर से अपने छोड़ देते थे। क्यों?", [('hook', 'glow'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("त्वचा पर एक सुन्न दाग, और इंसान घर, गाँव, परिवार, सब खो सकता था।", [('patch', 'flash'), ('gate', 'hush'), ('walk', '')], 'tense', True),
 ("ये है कुष्ठ रोग, यानी लेप्रोसी, या हैन्सन्स डिज़ीज़।", [('patch+', ''), ('walk+', '')], 'mystery', False),
 ("क्या ये डर सही था? और क्या इसे हराया जा सकता है?", [('hook+', 'glow'), ('rods', 'flash'), ('gate+', '')], 'mystery', True),
 ("लोग इसे पाप की सज़ा मानते थे। यूरोप में कहीं कहीं, मरीज़ों को घंटी लेकर चलना पड़ता था।", [('scroll', 'glow'), ('bell', 'hush'), ('bell+', '')], 'sad', False),
 ("और सबसे बड़ा डर, कि इसमें उँगलियाँ गलकर गिर जाती हैं।", [('bandage', 'hush'), ('walk@.5,.4+', '')], 'tense', True),
 ("पर क्या सच में ऐसा होता है? जवाब, एक सूक्ष्मदर्शी में छुपा था।", [('micro', 'glow'), ('micro+', '')], 'mystery', True),
 ("अठारह सौ तिहत्तर, नॉर्वे का बर्गन शहर। डॉक्टर गेरहार्ड हैन्सन।", [('bergen', ''), ('hansen', ''), ('hansen@.5,.3+', '')], 'history', False),
 ("मरीज़ों की त्वचा के नमूनों में, उन्हें छड़ों जैसे कीटाणु दिखे।", [('hansen+', ''), ('rods', 'zoom'), ('rods+', '')], 'mystery', True),
 ("माइकोबैक्टीरियम लेप्री। यानी श्राप नहीं, एक जीवाणु की बीमारी।", [('rods@.4,.5+', 'flash'), ('scroll+', '')], 'rise', True),
 ("ये जीवाणु बहुत धीरे बढ़ता है। असर दिखने में बरसों लगते हैं।", [('slow', ''), ('slow+', '')], 'mystery', False),
 ("और ये उँगलियाँ नहीं गलाता। असल में, ये नसों पर हमला करता है।", [('nerve', 'flash'), ('nerve+', 'glow')], 'rise', True),
 ("नसें कमज़ोर हों, तो एहसास चला जाता है। न गर्मी का पता, न चुभन का।", [('nerve@.6,.6+', ''), ('hot', ''), ('hot+', '')], 'tense', False),
 ("तो जलने या कटने पर दर्द नहीं होता। बार बार की चोटें ही, असली नुकसान करती हैं।", [('hot@.5,.4+', 'hush'), ('bandage', ''), ('bandage+', '')], 'sad', False),
 ("और ये छूने से नहीं फैलता। हाथ मिलाने, या पास बैठने से भी नहीं।", [('hands', 'glow'), ('hands+', ''), ('crowd@.5,.5+', '')], 'warm', True),
 ("ये फैलता है, बिना इलाज वाले मरीज़ से, महीनों के क़रीबी संपर्क में, साँस की बूँदों से।", [('cough', ''), ('cough+', ''), ('cough@.4,.4+', '')], 'mystery', False),
 ("और करीब पंचानवे प्रतिशत लोगों का शरीर, इसे ख़ुद ही हरा देता है।", [('crowd', 'sparkle'), ('crowd+', '')], 'warm', False),
 ("पर डर अपना काम कर चुका था। मरीज़ों को दूर बस्तियों में भेजा जाने लगा।", [('ashram', 'hush'), ('ashram+', '')], 'sad', True),
 ("हवाई के मोलोकाई द्वीप पर, अठारह सौ छियासठ से, लोग समंदर और चट्टानों के बीच भेजे गए।", [('molokai', ''), ('molokai+', ''), ('molokai@.3,.6+', '')], 'sad', False),
 ("अठारह सौ तिहत्तर में, बेल्जियम के पादरी फ़ादर डेमियन, उनकी सेवा करने वहाँ पहुँचे।", [('damien', 'glow'), ('damien@.5,.3+', '')], 'warm', False),
 ("उन्होंने घर बनवाए, देखभाल की। फिर उन्हें भी ये बीमारी हुई, और अठारह सौ नवासी में निधन।", [('damien+', ''), ('candle', 'hush'), ('candle+', '')], 'sad', False),
 ("भारत में भी, बहुत से लोगों को घर छोड़कर, अलग आश्रमों में रहना पड़ा।", [('ashram@.5,.6+', ''), ('walk', 'hush')], 'sad', False),
 ("पर सेवाग्राम में, गांधी जी ने कुष्ठ रोग से प्रभावित, संस्कृत विद्वान परचुरे शास्त्री को पास रखा।", [('kuti', 'glow'), ('gandhi', ''), ('gandhi@.5,.3+', '')], 'warm', False),
 ("उनके लिए कुटिया बनी, और गांधी जी ख़ुद उनकी सेवा करते।", [('kuti+', ''), ('gandhi+', 'glow')], 'warm', False),
 ("वरोरा के पास, बाबा आमटे ने आनंदवन बसाया, जहाँ लोग खेती करके, इज़्ज़त से जीते।", [('amte', 'glow'), ('farm', ''), ('farm+', 'sparkle')], 'rise', False),
 ("पर बीमारी के लिए दवा चाहिए थी। उन्नीस सौ इकतालीस में, पहली असरदार दवा आज़माई गई।", [('vial', ''), ('vial+', 'glow'), ('amte@.5,.3+', '')], 'mystery', True),
 ("फिर आई एक सस्ती गोली, डैप्सोन। लगा, जीत हो गई।", [('pills', 'sparkle'), ('pills+', 'glow')], 'rise', False),
 ("पर उन्नीस सौ चौंसठ तक, ऐसे जीवाणु मिलने लगे, जिन पर डैप्सोन असर नहीं करती थी।", [('rods+', 'flash'), ('rods@.6,.4+', 'shake'), ('pills@.5,.5', 'hush')], 'threat', True),
 ("तो अब क्या? जवाब था, एक नहीं, तीन दवाएँ, एक साथ।", [('mdt', 'flash'), ('mdt+', '')], 'rise', True),
 ("उन्नीस सौ इक्यासी में, विश्व स्वास्थ्य संगठन ने, यही इलाज अपनाने की सलाह दी।", [('mdt@.3,.5+', ''), ('mdt@.5,.5+', ''), ('mdt@.7,.5+', '')], 'rise', False),
 ("उन्नीस सौ पचानवे से, ये दवाएँ प्रभावित देशों को मुफ़्त मिलती हैं।", [('doctor', 'glow'), ('doctor@.5,.3+', '')], 'rise', False),
 ("दो हज़ार पाँच में, भारत ने इसे जन स्वास्थ्य समस्या के रूप में ख़त्म घोषित किया।", [('clinic', 'sparkle'), ('clinic+', '')], 'rise', False),
 ("पर कहानी ख़त्म नहीं हुई। आज भी, दुनिया के आधे से ज़्यादा नए मरीज़ भारत में हैं।", [('patch', 'flash'), ('clinic@.5,.6+', ''), ('patch+', '')], 'tense', True),
 ("दो हज़ार उन्नीस में, संसद ने कुष्ठ रोग को तलाक़ के आधारों से हटाया।", [('gavel', ''), ('gavel+', 'glow')], 'history', False),
 ("हर तीस जनवरी, गांधी जी की पुण्यतिथि पर, कुष्ठ रोग विरोधी दिवस मनाया जाता है।", [('diya', 'glow'), ('diya+', 'glow')], 'warm', False),
 ("त्वचा पर हल्का या लाल सा सुन्न दाग दिखे, तो डॉक्टर को दिखाइए। जल्दी इलाज, तो नसें बचती हैं।", [('patch@.5,.5+', ''), ('doctor', ''), ('doctor+', '')], 'rise', True),
 ("कुष्ठ रोग पूरी तरह ठीक होता है, और सरकारी अस्पतालों में इलाज मुफ़्त है।", [('smile', 'glow'), ('smile+', 'sparkle'), ('clinic', '')], 'rise', False),
 ("डर बड़ा था, या बीमारी? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('smile@.5,.3+', 'glow')], 'end', False),
]
