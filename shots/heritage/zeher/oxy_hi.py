"""ज़हर की कहानी (Hindi, Kahani Pitara): ऑक्सीकॉन्टिन. Same pictures as oxy (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in oxy.py: Purdue Pharma (Sackler family) launched OxyContin 1996 as a 12-hour painkiller; told doctors addiction risk was 'less than one percent', citing the 1980 one-paragraph Porter & Jick letter
(hospital patients, not long-term use); big rep bonuses, trips, gifts incl. a swing-music CD; sales $48M (1996) -> ~$1.1B (2000); for many it wore off early and the answer was higher doses;
'pseudoaddiction' promoted in its materials; crushing defeated the slow release; Appalachia hit first; many moved to heroin, then fentanyl;
2007 Purdue + 3 executives pleaded guilty (misbranding), ~$634M; Sacklers took >$10B out 2008-2017; Nov 2020 Purdue pleaded guilty to 3 federal felonies; museums removed the name;
the family denies wrongdoing; >500,000 US opioid overdose deaths (CDC). No logos or text in pictures.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = ordinary patients' lives (lines 0, 1); question = what did the company know, and who paid (line 1); head fake = the pill was sold as the safe one (4),
and after pleading guilty they kept selling (line 16); re-hooks = lines 1, 7, 9, 14, 16."""
from oxy import STYLE
EP, TITLE, NEXT = 'ऑक्सीकॉन्टिन', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = 'लत का ख़तरा\\N1% से भी कम?'
CARDS = {}
KEYS = {'गोली', 'लत', 'सबूत', 'डोज़', 'जुर्म', 'सैकलर', 'डॉक्टर', 'ओवरडोज़', 'हेरोइन', 'फ़ेंटानिल', 'परसेंट'}
TITLES = [('परसेंट', '1% से भी कम?', 'punch'), ('डोज़', 'डोज़ बढ़ा दो', 'punch'), ('अफ़सरों', 'जुर्म क़बूल', 'punch'), ('इनकार', 'ग़लती से इनकार', 'slide')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'इस नशे की महामारी की क़ीमत कौन चुकाए?|कमेंट में बताइए'
P = {}
C = 'oxy/'
LINES = [
 ("एक गोली। जिसके बारे में कहा गया, कि इसकी लत लगना लगभग नामुमकिन है। उसी ने एक ऐसी महामारी शुरू की, जिसने पाँच लाख से ज़्यादा अमेरिकियों की जान ले ली।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("कंपनी को क्या पता था? और क़ीमत किसने चुकाई?", [(C + 'rep@.3', ''), (C + 'patient+', '')], 'tense', True),
 ("वो गोली थी ऑक्सीकॉन्टिन। बनाती थी पर्ड्यू फ़ार्मा, जिसकी मालिक थी अरबपति सैकलर फ़ैमिली।", [(C + 'mansion', ''), (C + 'mansion+', '')], 'mystery', False),
 ("लेकिन डॉक्टर, ओपिऑइड दवाओं से डरते थे। वो जानते थे, कि इनकी लत कितनी बुरी लग सकती है।", [(C + 'doctor', ''), (C + 'doctor+', '')], 'mystery', False),
 ("तो पर्ड्यू ने डॉक्टरों से कहा, कि लत लगने का ख़तरा, एक परसेंट से भी कम है।", [(C + 'rep', ''), (C + 'rep+', 'flash')], 'tense', True),
 ("सबूत क्या था? उन्नीस सौ अस्सी का, एक मेडिकल जर्नल में छपा, बस एक पैराग्राफ़ का ख़त। अस्पताल के मरीज़ों के बारे में। लंबे समय तक दवा लेने पर, कोई असली स्टडी नहीं।", [(C + 'letter', ''), (C + 'letter+', '')], 'tense', False),
 ("सेल्स वालों की एक पूरी फ़ौज, बड़े बड़े बोनस के साथ निकल पड़ी। मुफ़्त सैर, तोहफ़े, यहाँ तक कि गोली के प्रचार के लिए, स्विंग म्यूज़िक की एक सीडी भी।", [(C + 'reps@.4', ''), (C + 'reps+', '')], 'rise', False),
 ("पहले साल की बिक्री थी, अड़तालीस मिलियन डॉलर। और दो हज़ार तक, एक बिलियन डॉलर से भी ज़्यादा। पर मरीज़ों का क्या हुआ?", [(C + 'money', 'sparkle'), (C + 'patient', '')], 'rise', False),
 ("लेकिन बहुत से मरीज़ों में, गोली बारह घंटे नहीं चलती थी। दर्द जल्दी लौट आता था, और साथ में तलब भी।", [(C + 'patient', ''), (C + 'patient+', 'shake')], 'threat', True),
 ("कंपनी का जवाब? डोज़ बढ़ा दो।", [(C + 'script', '')], 'tense', False),
 ("और जब मरीज़ों में लत के लक्षण दिखते, तो उनके कागज़ों में इसका एक नाम था। स्यूडो एडिक्शन। मतलब बस इतना: आपको और चाहिए।", [(C + 'script+', ''), (C + 'rep@.3', '')], 'threat', False),
 ("कुछ लोग गोलियाँ पीसने लगे, ताकि बारह घंटे का असर, एक ही बार में मिल जाए।", [(C + 'crush', 'shake')], 'threat', False),
 ("सबसे पहले मार पड़ी, अपलाचिया के छोटे शहरों पर। खदानों के मज़दूर, और काम पर चोट खाए लोग।", [(C + 'town@.5', 'dust'), (C + 'town+', '')], 'sad', False),
 ("नौजवानों को, अपने माँ बाप की अलमारी में गोलियाँ मिल गईं। फिर बात और बिगड़ी।", [(C + 'cabinet', '')], 'sad', False),
 ("और जब गोलियाँ मिलनी मुश्किल हुईं, तो बहुत से लोग हेरोइन की तरफ़ चले गए। फिर फ़ेंटानिल।", [(C + 'street', ''), (C + 'street+', 'shake')], 'threat', True),
 ("दो हज़ार सात में, पर्ड्यू और उसके तीन बड़े अफ़सरों ने, लत के बारे में लोगों को गुमराह करने का जुर्म क़बूल किया।", [(C + 'court', ''), (C + 'court+', '')], 'tense', True),
 ("उन्होंने छह सौ मिलियन डॉलर से ज़्यादा चुकाए। लगा, अब सब रुक जाएगा। पर गोली बिकती रही।", [(C + 'money+', '')], 'tense', False),
 ("उसके बाद के सालों में, सैकलर फ़ैमिली ने कंपनी से, दस बिलियन डॉलर से ज़्यादा निकाल लिए।", [(C + 'mansion@.3', 'sparkle')], 'tense', False),
 ("दो हज़ार बीस में, पर्ड्यू ने फिर से जुर्म क़बूल किया। इस बार, संघीय अपराधों का।", [(C + 'court@.6', 'flash')], 'threat', True),
 ("दुनिया भर के म्यूज़ियमों ने, अपनी दीवारों से सैकलर नाम हटा दिया।", [(C + 'museum', ''), (C + 'museum+', '')], 'tense', False),
 ("ये परिवार हमेशा से, किसी भी ग़लती से इनकार करता आया है।", [(C + 'mansion+', '')], 'mystery', False),
 ("इसी बीच, बच्चों की एक पूरी पीढ़ी, अपने माँ बाप के बिना बड़ी हुई।", [(C + 'child', ''), (C + 'child+', '')], 'sad', False),
 ("पाँच लाख से ज़्यादा अमेरिकी, ओपिऑइड के ओवरडोज़ से मर चुके हैं।", [(C + 'candles@.5', 'dust'), (C + 'empty', '')], 'sad', True),
 ("इसे दर्द ख़त्म करने वाली गोली बताकर बेचा गया। पर इसने, अमेरिका के इतिहास का सबसे जानलेवा नशे का संकट शुरू कर दिया।", [(C + 'hook@.5', 'glow')], 'rise', True),
 ("आपको क्या लगता है, असली ज़िम्मेदार कौन था? कमेंट में बताइए।", [(C + 'hook', 'glow'), (C + 'candles', 'dust')], 'end', False),
]
TARGET = 130
