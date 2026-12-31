"""ज़हर की कहानी (Hindi, Kahani Pitara): बल्ब की साज़िश (फ़ीबस कार्टेल). Same pictures as bulbs (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in bulbs.py (IEEE Spectrum 2014, Markus Krajewski): Dec 1924 in Geneva, the big bulb makers formed the Phoebus cartel;
bulbs then often lasted 1,500-2,000+ hours; they agreed on a 1,000-hour limit; samples tested in a central lab in Switzerland; makers whose bulbs lasted too long were fined; split world markets;
lasted until World War II; later US antitrust ruling against GE (1953); the Centennial Light in a Livermore, California fire station has glowed since 1901. Origin of 'planned obsolescence'.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the money of every family that buys a bulb (lines 1, 4); question = why do bulbs die so soon (line 1), how long can it stay secret (12); head fake = lasting longer earns a fine (10), and one bulb of 1901 still burns (17); re-hooks = lines 1, 4, 12, 15."""
from bulbs import STYLE
EP, TITLE, NEXT = 'बल्ब की साज़िश', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = 'बल्ब जानबूझकर\\Nफ़्यूज़ होते हैं?'
CARDS = {}
KEYS = {'ख़ुफ़िया', 'अदालत', 'फ़्यूज़', 'चुपके', 'फ़ीबस', 'जानबूझकर', 'नियम', 'बल्ब', 'जुर्माना'}
TITLES = [('फ़ीबस', 'फ़ीबस', 'slide'), ('नियम', 'सिर्फ़ 1000 घंटे', 'punch'), ('जुर्माना', 'ज़्यादा चला? जुर्माना!', 'punch'), ('छोटा', 'आज भी जल रहा है', 'slide')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'क्या आपकी चीज़ें पहले से जल्दी ख़राब होती हैं?|कमेंट में बताइए'
MUSIC = 1
P = {}
C = 'bulbs/'
LINES = [
 ("उन्नीस सौ चौबीस में, दुनिया की सबसे बड़ी बल्ब कंपनियों ने, एक ख़ुफ़िया समझौता किया। ताकि उनके बल्ब, जल्दी फ़्यूज़ हो जाएं।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("आप एक बल्ब ख़रीदते हैं। कुछ महीनों बाद… वो फ़्यूज़। कभी सोचा है, क्यों?", [(C + 'dark', '')], 'mystery', False),
 ("उस ज़माने में, बहुत से बल्ब, दो हज़ार घंटे तक चलने के लिए बनते थे।", [(C + 'edison@.5', 'sparkle')], 'mystery', False),
 ("कैलिफ़ोर्निया के एक फ़ायर स्टेशन में, एक बल्ब, उन्नीस सौ एक से जल रहा है।", [(C + 'old', ''), (C + 'old+', '')], 'mystery', True),
 ("लेकिन जो बल्ब हमेशा चले… उसे आप दोबारा कभी नहीं ख़रीदते।", [(C + 'dark+', '')], 'tense', False),
 ("तो दिसंबर उन्नीस सौ चौबीस में, जिनेवा में, यूरोप, अमेरिका, और जापान की सबसे बड़ी बल्ब कंपनियाँ, चुपके से मिलीं।", [(C + 'geneva@.5', 'dust'), (C + 'table', '')], 'tense', True),
 ("उन्होंने अपना नाम रखा, फ़ीबस।", [(C + 'table+', '')], 'tense', False),
 ("उन्होंने एक नया नियम तय किया। कोई भी बल्ब, एक हज़ार घंटे से ज़्यादा नहीं चलेगा।", [(C + 'shake', 'flash')], 'threat', True),
 ("इंजीनियरों से कहा गया, कि बल्ब के अंदर का तार कमज़ोर बनाओ। जानबूझकर।", [(C + 'factory@.4', ''), (C + 'thin', '')], 'threat', False),
 ("हर फ़ैक्ट्री के बल्ब, स्विट्ज़रलैंड की एक लैब में भेजे जाते, और तब तक जलाए जाते, जब तक फ़्यूज़ न हो जाएं।", [(C + 'lab@.5', ''), (C + 'lab+', '')], 'tense', False),
 ("और अगर आपके बल्ब ज़्यादा चल गए? तो जुर्माना भरो।", [(C + 'fine', 'shake')], 'threat', True),
 ("उन्होंने दुनिया को आपस में बाँट लिया। दाम ऊँचे रहे। बल्बों की उम्र छोटी होती गई।", [(C + 'shop', ''), (C + 'shop+', '')], 'tense', False),
 ("लोग बार बार ख़रीदते रहे, और कभी जान ही नहीं पाए, क्यों। पर ये राज़ कब तक छिपता?", [(C + 'dark@.5', '')], 'sad', False),
 ("ये गिरोह तभी टूटा, जब दूसरा विश्व युद्ध शुरू हुआ।", [(C + 'war', 'shake')], 'tense', False),
 ("बाद में, एक अमेरिकी अदालत ने, मुक़ाबला दबाने के लिए, इनमें से एक कंपनी के ख़िलाफ़ फ़ैसला दिया।", [(C + 'fine+', '')], 'tense', False),
 ("लेकिन ये सोच ज़िंदा रही। चीज़ें ऐसी बनाओ कि टूट जाएं, ताकि लोग फिर से ख़रीदें। इसे कहते हैं, प्लान्ड ऑब्सोलेसेंस।", [(C + 'phones', ''), (C + 'phones+', '')], 'threat', True),
 ("बहुत से लोग मानते हैं, कि ये आज भी ज़िंदा है, उन गैजेट्स में, जिन्हें हम हर साल फेंक देते हैं।", [(C + 'phones@.3', '')], 'sad', False),
 ("और कैलिफ़ोर्निया का वो छोटा सा बल्ब? आज भी जल रहा है। एक सौ बीस साल से भी ज़्यादा बाद।", [(C + 'centennial', 'glow')], 'rise', True),
 ("आपकी कौन सी चीज़, सबसे जल्दी ख़राब हुई? कमेंट में बताइए।", [(C + 'hook', 'glow'), (C + 'phones', '')], 'end', False),
]
TARGET = 130
