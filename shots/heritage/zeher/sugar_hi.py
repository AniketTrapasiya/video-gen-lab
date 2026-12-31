"""ज़हर की कहानी (Hindi, Kahani Pitara): चीनी का छिपाया सच. Same pictures as sugar (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in sugar.py: 1950s-60s heart disease top US killer; British scientist John Yudkin blamed sugar and was ridiculed; 1965 the Sugar Research Foundation paid three
Harvard scientists ~$6,500 (~$50,000 today) for a review, set its aim and saw drafts; published 1967 in the New England Journal of Medicine: fat is the problem, sugar played down, funding not disclosed;
one of them, Mark Hegsted, became head of nutrition at the USDA in 1977 and helped draft federal dietary advice; low-fat boom: fat taken out, sugar added; 1968 'Project 259' rat study hinting sugar
harm stopped before it finished; documents found by Cristin Kearns, published JAMA Internal Medicine 2016; Sugar Association: should have been more transparent;
US adult obesity ~13% (early 1960s) -> over 40%; WHO: 800+ million adults with diabetes. No logos, no text in pictures.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the health of a whole country (line 1); question = who paid, how did it come out (line 1); head fake = fat blamed, sugar added instead (12); re-hooks = lines 1, 3, 9, 14."""
from sugar import STYLE
EP, TITLE, NEXT = 'चीनी का सच', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = 'चीनी बचाने के लिए\\Nफ़ैट को फँसाया'
CARDS = {}
KEYS = {'फ़ैट', 'चीनी', 'डायबिटीज़', 'पैसे', 'समस्या', 'मोटापा', 'सौदा', 'चिट्ठियाँ', 'मज़ाक'}
LOW = (0, -2, -1)
TITLES = [('सौदा', 'एक गुप्त सौदा', 'slide'), ('फ़ैसला', 'दोषी: फ़ैट', 'punch'), ('चिट्ठियाँ', 'चिट्ठियाँ मिल गईं', 'punch'), ('डायबिटीज़', '80 करोड़ लोग', 'punch')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'क्या आप भी लो फ़ैट खाना खाकर बड़े हुए?|कमेंट में बताइए'
P = {}
C = 'sugar/'
LINES = [
 ("उन्नीस सौ साठ के दशक में, चीनी उद्योग ने चुपके से हार्वर्ड के वैज्ञानिकों को पैसे दिए, ताकि दिल की बीमारी का दोष, फ़ैट पर डाला जाए। और ये चाल, पचास साल तक चली।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("इसकी क़ीमत किसने चुकाई? और ये राज़ खुला कैसे?", [(C + 'heart', ''), (C + 'meeting+', '')], 'tense', True),
 ("अमेरिका में, दिल की बीमारी सबसे ज़्यादा जानें ले रही थी। एक ब्रिटिश वैज्ञानिक, जॉन यूडकिन ने, इसका दोष चीनी पर डाला।", [(C + 'heart', 'shake')], 'mystery', False),
 ("बाक़ी वैज्ञानिकों ने फ़ैट को दोषी बताया। यूडकिन का मज़ाक उड़ाया गया, और उन्हें किनारे कर दिया गया। पर क्यों?", [(C + 'laugh@.5', '')], 'sad', False),
 ("चीनी उद्योग परेशान था। तो उन्नीस सौ पैंसठ में, उनके रिसर्च ग्रुप ने एक सौदा किया।", [(C + 'meeting@.4', ''), (C + 'meeting+', '')], 'tense', False),
 ("उन्होंने हार्वर्ड के तीन वैज्ञानिकों को, लगभग साढ़े छह हज़ार डॉलर दिए। आज के हिसाब से, क़रीब पचास हज़ार।", [(C + 'cheque', 'sparkle')], 'tense', True),
 ("काम क्या था? दिल की बीमारी पर हुई रिसर्च का एक रिव्यू लिखना। उद्योग ने उन्हें मक़सद बताया, और ड्राफ़्ट भी पढ़े।", [(C + 'study', ''), (C + 'study+', '')], 'tense', False),
 ("उन्नीस सौ सड़सठ में, ये रिव्यू दुनिया के सबसे इज़्ज़तदार मेडिकल जर्नलों में से एक में छपा।", [(C + 'journal@.5', '')], 'mystery', False),
 ("फ़ैसला: असली समस्या फ़ैट है। और चीनी? उसे हल्का करके दिखाया गया।", [(C + 'fat', 'flash'), (C + 'journal+', '')], 'threat', True),
 ("और कहीं भी नहीं लिखा था, कि इसके पैसे किसने दिए।", [(C + 'cheque+', '')], 'threat', False),
 ("उनमें से एक वैज्ञानिक, बाद में अमेरिका के कृषि विभाग में पोषण के प्रमुख बने, और पूरे देश की खान पान की सलाह बनाने में मदद की।", [(C + 'govt', ''), (C + 'govt+', '')], 'tense', False),
 ("फिर आया लो फ़ैट का दौर। खाने से फ़ैट निकाल दिया गया।", [(C + 'shelves@.4', 'sparkle')], 'rise', False),
 ("लेकिन फ़ैट के बिना, खाने का स्वाद बिगड़ गया। तो कंपनियों ने वो चीज़ डाल दी, जिससे कोई नहीं डरता था। चीनी।", [(C + 'spoons', 'shake')], 'threat', True),
 ("उन्नीस सौ अड़सठ में, उद्योग ने चूहों पर एक स्टडी के पैसे दिए, जिसमें इशारा मिला कि चीनी नुकसानदेह है। फिर स्टडी पूरी होने से पहले ही, पैसे बंद कर दिए।", [(C + 'rats', ''), (C + 'rats+', '')], 'threat', False),
 ("दशकों तक, किसी को पता नहीं चला।", [(C + 'rats@.7', '')], 'mystery', False),
 ("फिर दो हज़ार सोलह में, पुराने रिकॉर्ड खंगालते हुए, एक रिसर्चर को वो चिट्ठियाँ मिल गईं।", [(C + 'archive', ''), (C + 'archive+', '')], 'tense', True),
 ("ये ख़बर पूरी दुनिया में फैल गई। चीनी उद्योग ने कहा, कि उन्हें और पारदर्शी रहना चाहिए था।", [(C + 'news@.5', '')], 'tense', False),
 ("लेकिन तब तक, अमेरिका में बड़ों का मोटापा, लगभग तेरह परसेंट से बढ़कर, चालीस परसेंट से ऊपर पहुंच चुका था।", [(C + 'family@.5', ''), (C + 'family+', '')], 'sad', False),
 ("बच्चे, चारों तरफ़ चीनी के बीच बड़े हुए।", [(C + 'kid', '')], 'sad', False),
 ("और आज, दुनिया भर में, अस्सी करोड़ से ज़्यादा बड़े लोग, डायबिटीज़ के साथ जी रहे हैं।", [(C + 'insulin', ''), (C + 'insulin+', '')], 'sad', True),
 ("कुछ हज़ार डॉलर, कुछ वैज्ञानिक… और पूरी दुनिया ने अपना खाना बदल दिया।", [(C + 'hook@.5', 'glow')], 'rise', True),
 ("क्या आप पैकेट पर, चीनी की मात्रा देखते हैं? कमेंट में बताइए।", [(C + 'hook', 'glow'), (C + 'hook+', '')], 'end', False),
]
TARGET = 130
