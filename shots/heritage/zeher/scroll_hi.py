"""ज़हर की कहानी (Hindi, Kahani Pitara): इनफ़िनिट स्क्रॉल. Same pictures as scroll (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in scroll.py: Aza Raskin designed infinite scroll in 2006 (at Humanized) to make browsing smoother; later said he regretted how it is used; BBC 2018: he compared it to 'behavioural cocaine' sprinkled over the interface
and estimated it wastes the equivalent of about 200,000 human lifetimes every day; no natural stopping point; apps learned to keep people scrolling (autoplay, likes, notifications);
co-founded the Center for Humane Technology (with Tristan Harris); people average ~2.5 hours a day on social media;
2023 US Surgeon General advisory on social media and youth mental health; Australia's ban on social media for under-16s took effect Dec 2025. No logos or app names on screen.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the viewer's own time, and children's health (lines 1, 12); question = what did he see (line 1); head fake = the man who made it speaks against it (7); re-hooks = lines 1, 6, 11."""
from scroll import STYLE
EP, TITLE, NEXT = 'इनफ़िनिट स्क्रॉल', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = 'बनाने वाले को ही\\Nहै पछतावा'
CARDS = {}
KEYS = {'समय', 'पछतावा', 'डिप्रेशन', 'रोक', 'जुए', 'चेतावनी', 'कोकेन', 'स्क्रॉल', 'घंटा'}
LOW = (0,)
TITLES = [('गायब', '1 घंटा ग़ायब', 'punch'), ('लाख', 'हर दिन 2 लाख ज़िंदगियाँ', 'punch'), ('चेतावनी', 'डॉक्टर की चेतावनी', 'slide'), ('रोक', 'बच्चों पर रोक', 'punch')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'आज आपने कितने घंटे स्क्रॉल किया?|कमेंट में बताइए'
MUSIC = 0
P = {}
C = 'scroll/'
LINES = [
 ("दो हज़ार छह में, एक नौजवान डिज़ाइनर ने एक ऐसी चीज़ बनाई, जो आपने आज शायद सौ बार इस्तेमाल की होगी। सालों बाद उसने कहा, कि इसके इस्तेमाल के तरीक़े पर उसे पछतावा है।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("उसने ऐसा क्या देखा? और दाँव पर क्या है? आपका समय।", [(C + 'regret', ''), (C + 'hourglass', '')], 'tense', True),
 ("इनफ़िनिट स्क्रॉल। आप स्वाइप करते हैं, और हमेशा कुछ और आ जाता है।", [(C + 'thumb', ''), (C + 'thumb+', 'shake')], 'mystery', False),
 ("आज़ा रस्किन एक नौजवान डिज़ाइनर थे। उन्होंने सोचा, लोगों से क्लिक क्यों करवाना? अपने आप और लोड कर दो।", [(C + 'aza', ''), (C + 'aza+', '')], 'mystery', False),
 ("सोशल मीडिया ऐप्स को ये बहुत पसंद आया। जब नीचे कोई अंत ही नहीं, तो रुकने की कोई वजह भी नहीं।", [(C + 'world@.4', ''), (C + 'world+', '')], 'tense', True),
 ("फिर जोड़ा ऑटोप्ले। लाइक्स। नोटिफ़िकेशन। हर स्वाइप पर कुछ नया मिल सकता था, बिल्कुल जुए की मशीन की तरह।", [(C + 'casino', 'flash')], 'threat', True),
 ("बस एक और वीडियो। बस एक और पोस्ट। फिर आप नज़र उठाते हैं, और एक घंटा गायब।", [(C + 'night', ''), (C + 'night+', '')], 'tense', False),
 ("सालों बाद, रस्किन ने खुलकर बोलना शुरू किया, कि ये क्या बन गया है।", [(C + 'regret', '')], 'sad', False),
 ("उन्होंने इसकी तुलना की, बिहेवियरल कोकेन से, जो पूरे ऐप पर छिड़क दी गई हो।", [(C + 'cocaine', 'shake')], 'threat', True),
 ("उनका अनुमान था, कि इनफ़िनिट स्क्रॉल हर दिन, लगभग दो लाख इंसानों की पूरी ज़िंदगी जितना समय बर्बाद करता है।", [(C + 'hourglass', ''), (C + 'hourglass+', '')], 'threat', True),
 ("आज, लोग औसतन, हर दिन लगभग ढाई घंटे सोशल मीडिया पर बिताते हैं।", [(C + 'family@.5', '')], 'sad', False),
 ("परिवार एक ही मेज़ पर, पर अलग अलग दुनिया में।", [(C + 'family+', '')], 'sad', False),
 ("डॉक्टरों को नौजवानों की फ़िक्र होने लगी। घबराहट। डिप्रेशन। ख़राब नींद।", [(C + 'teen', ''), (C + 'teen+', '')], 'sad', False),
 ("दो हज़ार तेईस में, अमेरिका के सबसे बड़े डॉक्टर ने, सोशल मीडिया और नौजवानों की मानसिक सेहत पर चेतावनी जारी की।", [(C + 'doctor', 'flash')], 'tense', True),
 ("रस्किन ने आगे चलकर, एक ऐसा ग्रुप बनाने में मदद की, जो टेक्नोलॉजी को ज़्यादा इंसानी बनाने की कोशिश करता है।", [(C + 'regret+', '')], 'rise', False),
 ("और दो हज़ार पच्चीस के आख़िर में, ऑस्ट्रेलिया ने, सोलह साल से कम उम्र के बच्चों के लिए, सोशल मीडिया पर रोक लगा दी।", [(C + 'beach@.5', 'sparkle')], 'rise', False),
 ("वो हमारा एक क्लिक बचाना चाहते थे। पर दुनिया ने उससे कहीं बड़ी चीज़ खो दी। हमारा समय।", [(C + 'end', 'glow')], 'rise', True),
 ("आज आपने कितने घंटे स्क्रॉल किया? कमेंट में बताइए।", [(C + 'hook', 'glow'), (C + 'thumb', '')], 'end', False),
]
TARGET = 130
