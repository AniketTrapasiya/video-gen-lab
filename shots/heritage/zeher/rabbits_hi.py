"""ज़हर की कहानी (Hindi, Kahani Pitara): ऑस्ट्रेलिया के ख़रगोश. Same pictures as rabbits (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in rabbits.py: Oct 1859 Thomas Austin released 24 wild rabbits at Barwon Park near Geelong, Victoria, for hunting ('a few rabbits could do little harm and might provide a touch of home');
within ~10 years about 2 million a year could be shot or trapped with no effect; spread ~100+ km a year, fastest of any colonising mammal; by the 1920s an estimated ~10 billion;
stripped vegetation, erosion, crop losses, helped push native animals (e.g. bilbies) toward extinction; Rabbit-Proof Fence in Western Australia 1901-1907, ~3,256 km system, rabbits got past it;
1950 myxomatosis killed up to 99% in places, survivors became resistant; 1995 calicivirus escaped from a test island (Wardang Island); still ~200 million rabbits; damage ~AU$200+ million a year.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a whole continent, its farms and animals (line 1); question = how can 24 rabbits beat a continent (line 1); head fakes = the fence fails (13), the virus stops working (15), both real; re-hooks = lines 1, 5, 12, 14."""
from rabbits import STYLE
EP, TITLE, NEXT = 'ऑस्ट्रेलिया के ख़रगोश', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = '24 ख़रगोश\\Nबनाम एक महाद्वीप'
CARDS = {}
KEYS = {'ख़रगोश', 'चौबीस', 'ख़रगोशों', 'नुकसान', 'बाड़', 'परसेंट', 'अरब', 'वायरस'}
TITLES = [('अरब', '10 अरब ख़रगोश', 'punch'), ('बाड़', '3000 किमी की बाड़', 'slide'), ('निन्यानवे', 'कहीं 99% ख़त्म', 'punch'), ('बचे', 'पर जो बच गए...', 'slide')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'आप इन ख़रगोशों को कैसे रोकते?|कमेंट में बताइए'
MUSIC = 4
P = {}
C = 'rabbits/'
LINES = [
 ("अठारह सौ उनसठ में, एक आदमी ने ऑस्ट्रेलिया में, चौबीस ख़रगोश छोड़े। वो इतिहास में दर्ज, किसी भी स्तनधारी जानवर का, सबसे तेज़ फैलने वाला हमला बन गए।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("चौबीस ख़रगोश, पूरे महाद्वीप को कैसे हरा सकते हैं?", [(C + 'many', ''), (C + 'release', '')], 'tense', True),
 ("थॉमस ऑस्टिन, मेलबर्न के पास का एक अमीर ज़मींदार, ख़रगोशों के शिकार को याद करता था।", [(C + 'austin', ''), (C + 'austin+', '')], 'mystery', False),
 ("तो उसने चौबीस जंगली ख़रगोश, जहाज़ से मंगवाए, और अपनी ज़मीन पर छोड़ दिए।", [(C + 'release', ''), (C + 'release+', 'sparkle')], 'rise', False),
 ("कहा जाता है, उसने कहा था, कुछ ख़रगोश क्या ही नुकसान करेंगे, उल्टा घर की थोड़ी याद दिलाएंगे।", [(C + 'hunt@.4', '')], 'mystery', False),
 ("लेकिन ऑस्ट्रेलिया में, सर्दियाँ हल्की थीं, घास के खुले मैदान थे, और ख़रगोशों का शिकार करने वाला, लगभग कोई जानवर नहीं था।", [(C + 'many@.3', '')], 'tense', False),
 ("एक मादा ख़रगोश, साल में दर्जनों बच्चे पैदा कर सकती है।", [(C + 'many+', 'shake')], 'tense', True),
 ("दस साल के अंदर, हर साल लगभग बीस लाख ख़रगोश, मारे या पकड़े जा सकते थे। और फिर भी कोई फ़र्क़ नहीं पड़ता था।", [(C + 'farmer', ''), (C + 'farmer+', '')], 'threat', False),
 ("वो हर साल, सौ किलोमीटर से भी ज़्यादा, पूरे देश में फैलते गए।", [(C + 'waves@.5', 'dust'), (C + 'waves+', '')], 'threat', True),
 ("उन्नीस सौ बीस के दशक तक, शायद उनकी गिनती, दस अरब तक पहुंच गई थी।", [(C + 'waves@.3', 'shake')], 'threat', True),
 ("वो घास खा गए, फ़सलें खा गए, नए पेड़ खा गए। मिट्टी हवा में उड़ गई।", [(C + 'bare', 'dust'), (C + 'bare+', '')], 'sad', False),
 ("देसी जानवरों का खाना और घर छिन गया। कुछ तो, ख़त्म होने की कगार पर पहुंच गए।", [(C + 'bilby', ''), (C + 'bilby+', '')], 'sad', False),
 ("तो पश्चिमी ऑस्ट्रेलिया ने एक बाड़ बनाई। तीन हज़ार किलोमीटर से भी लंबी। क्या वो रुक गए?", [(C + 'fence@.4', ''), (C + 'fence+', '')], 'tense', False),
 ("ख़रगोश उसे भी पार कर गए।", [(C + 'pile', 'flash')], 'threat', True),
 ("उन्नीस सौ पचास में, वैज्ञानिकों ने ख़रगोशों का एक जानलेवा वायरस छोड़ा। कुछ जगहों पर, उसने निन्यानवे परसेंट को मार डाला। लगा, लड़ाई जीत ली।", [(C + 'lab', ''), (C + 'lab+', '')], 'tense', False),
 ("लेकिन जो बचे, उन पर वायरस का असर नहीं होता था। और वो फिर से बढ़ने लगे।", [(C + 'back@.5', '')], 'threat', True),
 ("उन्नीस सौ पचानवे में, एक टापू पर टेस्ट हो रहा, ख़रगोशों का एक और वायरस… निकलकर ज़मीन तक पहुंच गया।", [(C + 'island', 'shake')], 'threat', False),
 ("आज भी, ऑस्ट्रेलिया में लगभग बीस करोड़ ख़रगोश हैं। वो हर साल, किसानों को सैकड़ों मिलियन डॉलर का नुकसान पहुंचाते हैं।", [(C + 'today', ''), (C + 'today+', '')], 'sad', False),
 ("चौबीस ख़रगोश। घर की थोड़ी सी याद। और किसी एक इंसान की शुरू की हुई, सबसे बुरी पर्यावरण आपदाओं में से एक।", [(C + 'end', 'glow')], 'rise', True),
 ("आप इन ख़रगोशों को कैसे रोकते? कमेंट में बताइए।", [(C + 'hook', 'glow'), (C + 'today', '')], 'end', False),
]
TARGET = 130
