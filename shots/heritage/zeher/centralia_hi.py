"""ज़हर की कहानी (Hindi, Kahani Pitara): सेंट्रेलिया. Same pictures as centralia (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in centralia.py: May 1962 rubbish burned in an old pit, fire entered the coal mine tunnels, digging and flooding failed, warm ground,
Feb 1981 12-year-old boy fell into a sinkhole in his grandmother's yard, held a root, cousin pulled him out, steam had deadly carbon monoxide,
1983 Congress set aside ~$42 million to move people out, state took the town, ZIP code withdrawn (2002), Route 61 cracked, 5 residents in 2020, could burn ~250 more years."""
from centralia import STYLE
EP, TITLE, NEXT = 'सेंट्रेलिया', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = '1962 से जल रहा\\Nएक शहर'
CARDS = {}
CTA = 'अभी फ़ॉलो करें'
ASK = 'क्या आप सेंट्रेलिया छोड़ देते?|कमेंट में बताइए'
MUSIC = 2
P = {}
C = 'centralia/'
LINES = [
 ("उन्नीस सौ बासठ में, अमेरिका के एक छोटे से शहर के नीचे, कूड़े की एक छोटी सी आग लगी। साठ साल से ज़्यादा हो गए… वो आग आज भी जल रही है।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("शहर का नाम था, सेंट्रेलिया। पेंसिल्वेनिया का एक छोटा सा, खुशहाल कोयला शहर।", [(C + 'town', ''), (C + 'town+', '')], 'mystery', False),
 ("शहर के नीचे, पुरानी खदानों की सुरंगें थीं। कोयले से भरी हुई।", [(C + 'mine', '')], 'mystery', False),
 ("मई उन्नीस सौ बासठ में, शहर ने अपना कूड़ा, एक पुराने गड्ढे में जला दिया।", [(C + 'pit', ''), (C + 'pit+', '')], 'tense', False),
 ("आग चट्टान की एक दरार से फिसली… और नीचे, कोयले की सुरंगों तक पहुंच गई।", [(C + 'tunnel', 'shake')], 'threat', True),
 ("लोगों ने आग को खोदकर निकालने की कोशिश की। पानी भरकर बुझाने की कोशिश की। कुछ काम नहीं आया।", [(C + 'dig@.4', ''), (C + 'dig+', '')], 'tense', False),
 ("धीरे धीरे, आग घरों के नीचे फैलती गई। ज़मीन की दरारों से धुआं निकलने लगा।", [(C + 'tunnel+', '')], 'threat', False),
 ("सर्दियों में, कुछ आंगनों में बर्फ़ टिकती ही नहीं थी। नीचे से ज़मीन गरम रहती थी।", [(C + 'garden', 'dust')], 'mystery', False),
 ("फिर उन्नीस सौ इक्यासी में, बारह साल का एक लड़का, अपनी दादी के आंगन में घूम रहा था।", [(C + 'boy', ''), (C + 'boy+', '')], 'mystery', False),
 ("अचानक, उसके पैरों के नीचे की ज़मीन फट गई।", [(C + 'hole', 'shake')], 'threat', True),
 ("उसने एक पेड़ की जड़ पकड़ ली, और लटका रहा। चारों तरफ़ से गरम, ज़हरीली भाप निकल रही थी।", [(C + 'hole+', '')], 'threat', False),
 ("उसके चचेरे भाई ने उसे बाहर खींच लिया। जांच में पता चला, उस भाप में जानलेवा कार्बन मोनोऑक्साइड गैस थी।", [(C + 'cousin', 'flash')], 'threat', True),
 ("तब जाकर देश जागा। उन्नीस सौ तिरासी में, अमेरिकी संसद ने लोगों को वहाँ से हटाने के लिए, बयालीस मिलियन डॉलर दिए।", [(C + 'congress', '')], 'tense', False),
 ("ज़्यादातर परिवार चले गए। घर, एक एक करके गिरा दिए गए।", [(C + 'leave@.5', ''), (C + 'demolish', '')], 'sad', False),
 ("सरकार ने पूरा शहर अपने कब्ज़े में ले लिया। बाद में, उसका डाक कोड भी हटा दिया गया।", [(C + 'demolish+', '')], 'sad', False),
 ("शहर की मुख्य सड़क फट गई, और उसकी दरारों से धुआं निकलने लगा।", [(C + 'road', ''), (C + 'road+', 'dust')], 'threat', False),
 ("दो हज़ार बीस में, वहाँ सिर्फ़ पाँच लोग बचे थे।", [(C + 'empty@.5', '')], 'sad', True),
 ("और जानकार कहते हैं, नीचे इतना कोयला है, कि ये आग अभी ढाई सौ साल और जल सकती है।", [(C + 'empty+', 'shake')], 'threat', True),
 ("कूड़े की एक छोटी सी आग। एक पूरा शहर ख़त्म। और एक ऐसी आग, जो उसे शुरू होते देखने वाले हर इंसान से ज़्यादा जिएगी।", [(C + 'end', 'glow')], 'rise', True),
]
TARGET = 130
