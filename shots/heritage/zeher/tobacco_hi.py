"""ज़हर की कहानी (Hindi, Kahani Pitara): तंबाकू कंपनियों का झूठ. Same pictures as tobacco (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in tobacco.py: 'More doctors smoke Camels' ads (1946) after the ad agency gave doctors free cartons at medical meetings; 1950 Doll & Hill / Wynder & Graham lung-cancer studies;
1953 Wynder tar painted on mice -> tumours; 15 Dec 1953 CEOs met at the Plaza Hotel NY with PR firm Hill & Knowlton; 4 Jan 1954 'A Frank Statement to Cigarette Smokers' in 400+ papers
('we believe the products we make are not injurious to health'); 1963 B&W counsel Addison Yeaman 'nicotine is addictive... selling nicotine, an addictive drug'; 1969 B&W memo 'Doubt is our product';
at least four Marlboro-ad cowboys died of smoking diseases; 14 Apr 1994 seven CEOs told Congress 'nicotine is not addictive'; 1998 Master Settlement ~$206 billion;
2006 Judge Kessler: lied for over 50 years; WHO: ~100 million deaths in the 20th century, 8+ million a year now. No brand names on screen."""
from tobacco import STYLE
EP, TITLE, NEXT = 'तंबाकू का झूठ', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = '50 साल तक\\Nसब जानते थे'
CARDS = {}
CTA = 'अभी फ़ॉलो करें'
ASK = 'क्या आप उन डॉक्टरों पर भरोसा करते?|कमेंट में बताइए'
P = {}
C = 'tobacco/'
LINES = [
 ("पचास साल तक, सिगरेट कंपनियाँ जानती थीं, कि वो अपने ही ग्राहकों को मार रही हैं। और उन्होंने डॉक्टरों से कहलवाया, कि सिगरेट सेहत के लिए अच्छी है।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("उन्नीस सौ चालीस के दशक में, उनके विज्ञापन कहते थे: सबसे ज़्यादा डॉक्टर, हमारा ब्रांड पीते हैं।", [(C + 'doctor', ''), (C + 'doctor+', '')], 'mystery', False),
 ("और वो सर्वे? उनके विज्ञापन वालों ने, डॉक्टरों की मीटिंग में मुफ़्त सिगरेट के डिब्बे बांटे। फिर पूछा, आपकी जेब में कौन सा ब्रांड है?", [(C + 'cartons@.4', ''), (C + 'cartons+', '')], 'mystery', False),
 ("फिर उन्नीस सौ पचास में, ब्रिटेन और अमेरिका के वैज्ञानिकों को एक डरावनी बात पता चली। सिगरेट पीने वालों को, फेफड़ों का कैंसर हो रहा था।", [(C + 'xray', ''), (C + 'xray+', 'shake')], 'threat', True),
 ("उन्नीस सौ तिरपन में, एक वैज्ञानिक ने सिगरेट का टार, चूहों की पीठ पर लगाया। उन्हें ट्यूमर हो गए।", [(C + 'mice', ''), (C + 'mice+', '')], 'threat', False),
 ("ये ख़बर अख़बारों में छप गई। पहली बार, सिगरेट की बिक्री गिरने लगी।", [(C + 'paper', 'shake')], 'tense', False),
 ("तो दिसंबर उन्नीस सौ तिरपन में, सबसे बड़ी तंबाकू कंपनियों के मालिक, न्यू यॉर्क के एक आलीशान होटल में, चुपके से मिले।", [(C + 'plaza@.4', ''), (C + 'plaza+', '')], 'tense', True),
 ("उन्होंने एक पब्लिक रिलेशन्स कंपनी को काम पर रखा, और एक योजना बनाई।", [(C + 'plaza@.7', '')], 'tense', False),
 ("कुछ हफ़्तों बाद, चार सौ से ज़्यादा अख़बारों में एक विज्ञापन छपा। नाम था, ए फ़्रैंक स्टेटमेंट टू सिगरेट स्मोकर्स।", [(C + 'doorstep', '')], 'mystery', False),
 ("उसमें लिखा था: हमें विश्वास है, कि हमारे बनाए उत्पाद, सेहत के लिए हानिकारक नहीं हैं।", [(C + 'doorstep+', 'flash')], 'threat', True),
 ("उन्हें ये साबित नहीं करना था, कि सिगरेट सुरक्षित है। उन्हें बस, लोगों के मन में विज्ञान पर शक डालना था।", [(C + 'relief', ''), (C + 'relief+', '')], 'tense', False),
 ("सालों बाद, उनके अपने ही एक मेमो में, साफ़ साफ़ लिखा था। शक ही हमारा प्रोडक्ट है।", [(C + 'memo', 'flash')], 'threat', True),
 ("और उन्नीस सौ तिरसठ में, कंपनी के एक वकील ने लिखा: निकोटीन की लत लगती है। हम निकोटीन बेचने का धंधा करते हैं, एक नशे की चीज़।", [(C + 'memo+', ''), (C + 'hand', 'shake')], 'threat', False),
 ("उनके वैज्ञानिक जानते थे। उनके मालिक जानते थे। और जनता को, उल्टा बताया गया।", [(C + 'hand+', '')], 'tense', False),
 ("इसी बीच, एक दमदार काउबॉय, सिगरेट का चेहरा बन गया। मज़बूत। आज़ाद। कूल।", [(C + 'cowboy@.5', 'dust'), (C + 'cowboy+', '')], 'rise', False),
 ("उन काउबॉय का किरदार निभाने वाले, कम से कम चार आदमी, बाद में सिगरेट से हुई बीमारियों से मरे।", [(C + 'oldman', ''), (C + 'oldman+', '')], 'sad', True),
 ("उन्नीस सौ चौरानवे में, तंबाकू कंपनियों के सात मालिक, अमेरिकी संसद के सामने खड़े हुए। दायाँ हाथ उठाया, और सच बोलने की कसम खाई।", [(C + 'congress@.4', ''), (C + 'congress@.7', '')], 'tense', False),
 ("फिर एक एक करके, हर एक ने कहा: मेरे हिसाब से, निकोटीन की लत नहीं लगती।", [(C + 'congress+', 'flash')], 'threat', True),
 ("चार साल बाद, कंपनियाँ अमेरिकी राज्यों को, दो सौ बिलियन डॉलर से ज़्यादा देने पर राज़ी हुईं।", [(C + 'money', 'sparkle')], 'tense', False),
 ("दो हज़ार छह में, एक अमेरिकी जज ने फ़ैसला दिया, कि उन्होंने पचास साल से ज़्यादा, जनता से झूठ बोला था।", [(C + 'court', ''), (C + 'court+', '')], 'tense', True),
 ("लेकिन तब तक, नुकसान हो चुका था। बीसवीं सदी में, तंबाकू ने लगभग दस करोड़ लोगों की जान ली।", [(C + 'graves@.4', 'dust')], 'sad', False),
 ("और आज भी, ये हर साल, अस्सी लाख से ज़्यादा लोगों की जान लेता है।", [(C + 'graves+', '')], 'sad', True),
 ("वो जानते थे कि ये आपको मार रहा है। और हर सिगरेट के साथ, उन्होंने आपको शक बेचा।", [(C + 'ashtray', 'glow')], 'rise', True),
]
TARGET = 130
