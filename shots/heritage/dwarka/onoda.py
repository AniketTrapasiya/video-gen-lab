"""अनसुने योद्धा: हिरू ओनोदा (लुबांग द्वीप, फ़िलिपींस, 1944 से 1974). International story: Japan and the Philippines. Same LINES/P format as tirot.py.
Not a hero story: it says plainly that people of Lubang died in his raids, and ends on the question whether it was loyalty or blind stubbornness.
Sources: Wikipedia, Hiroo Onoda (citing his memoir No Surrender, 1974, the NYT obituary of 17 January 2014 and B. Trefalt); History Hit, 'Hiroo Onoda: the Japanese soldier who refused to surrender';
History UK (history.co.uk), 'The Japanese soldier who kept on fighting after WW2 had finished'; nippon.com, '12 March 1974: holdout Onoda Hiroo returns to Japan'; Wikipedia, Norio Suzuki (explorer).
Two of these agree on: born 19 March 1922; sent to Lubang December 1944; guerrilla training (Nakano school, Futamata); orders never to surrender (and, Wikipedia, not to take his own life); US landing 28 February 1945;
three companions; leaflet of October 1945 ('the war ended on 15 August, come down from the mountains'); Yamashita leaflets; family letters and photos 1952; Akatsu left 1949 and surrendered 1950; Shimada killed 1954;
Kozuka killed October 1972 while burning villagers' rice; about 30 islanders killed (Wikipedia 'allegedly up to 30', History Hit 'about 30'); Suzuki found him 20 February 1974 after four days; Taniguchi, by then a bookseller,
relieved him on 9 March 1974; he handed over sword, rifle and 500 rounds; Marcos pardoned him; back in Japan 12 March 1974; Brazil, then a nature camp for young people; died 16 January 2014, aged 91.
Hedged: 'we will come back for you' (his own memoir, told as 'उनकी किताब के मुताबिक़'); the panda and snowman remark ('कहते हैं'; line dropped 30 Dec, not spoken now); the death toll ('लुबांग के लोगों के मुताबिक़, क़रीब तीस');
the doubts about his story (said only that many later questioned it).
Left out because disputed, single-source or unfit: the exact Taniguchi quote ('three years, five years'); the cruelty described in some victim accounts; the 1996 protest and the compensation for seven families
(one source; said only that the pardon was not easy for many families); Trefalt's point about his radio and newspapers and Tsuda Shin's claims; the declaration of death in 1959; the date of surrender (10 or 11 March);
the knife from his mother; the 8,000 people at the airport; his wife's later politics. The why-care line for Indian viewers is the one about fake news.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the war is over, yet he fights on for 29 years and islanders lose their lives (lines 0-1);
question = who could stop him (line 1), reopened 'will Onoda accept it?' (7) and 'will he stop now?' (21); head fake = a leaflet says the war is over, he calls it a trick, and then his family's letters too (8-10, real);
second head fake = Suzuki finds him and tells him, but he refuses without his officer's order (21-22, real); answer = his old major, now a bookseller, reads him the order (23-25);
re-hooks = lines 7, 14, 18, 21, 29."""
EP, TITLE, NEXT = 'अनसुने योद्धा', 'हिरू ओनोदा', 'अगली कहानी के लिए: फ़ॉलो करें'
HOOK = 'युद्ध ख़त्म\\Nफिर भी उनतीस साल'
CARDS = {}
KEYS = {'हुक्म', 'पर्चा', 'चाल', 'धोखा', 'मारे', 'तीस', 'अकेले', 'सुज़ुकी', 'तानिगुची', 'माफ़ी'}
TITLES = [('हुक्म', 'हथियार कभी मत डालना', 'slide'), ('चाल', 'दुश्मन की चाल?', 'punch'), ('अकेले', 'अब बिल्कुल अकेले', 'punch'), ('पढ़कर', 'लड़ाई बंद', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'वफ़ादारी थी या ज़िद?|कमेंट में बताइए'
TARGET = 130
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1940s to 1970s lubang island, philippines, dense tropical jungle, historical, single image, no text, no letters, no writing")
ONODA = "japanese army lieutenant of 1944, adult man about twenty two, light skin, short black hair, lean face, clean khaki army uniform, field cap, serious eyes"
OLD = ("japanese man about fifty, light skin, thin hard lined face, short black hair going grey, ragged faded khaki army uniform with patches, "
       "faded field cap, old bolt-action rifle on his shoulder, wary eyes")
MAJOR = "japanese army major of 1945, adult man about forty, light skin, short hair, khaki uniform, peaked cap, stern face"
TANI = "old japanese man about sixty, light skin, grey hair, round glasses, plain grey suit and tie, calm sad face"
SUZUKI = "young japanese traveller of the 1970s, adult man about twenty four, light skin, long shaggy black hair, t-shirt and jeans, backpack, friendly open smile"
FARMERS = "filipino rice farmers, adult men and women, brown skin, black hair, straw hats, simple cotton shirts"
P = {
 'hook':     (f"solo, {OLD}, close-up face, head near the top of the picture, looking at the viewer from between jungle leaves, full frame picture, soft shadow at the bottom", 7801),
 'leaflet':  ("a crumpled blank paper leaflet caught on a thorny jungle bush, rain drops, green light, no humans", 7802),
 'island':   ("aerial view of a green hilly tropical island in a blue sea, white beaches, jungle-covered mountains, small villages, no humans", 7803),
 'onoda':    (f"solo, {ONODA}, standing on a jungle ridge above the sea, holding binoculars, morning light, waist-up", 7804),
 'boat':     ("a small 1940s military boat approaching a dark tropical island at dusk, palm trees, calm sea, seen from behind", 7805),
 'major':    (f"solo, {MAJOR}, standing in a jungle tent, pointing firmly forward, oil lamp, waist-up", 7806),
 'landing':  ("1945, grey landing ships far out on the sea near a tropical beach, smoke on the horizon, seen from a jungle hill, no humans in front", 7807),
 'hide':     ("four japanese soldiers in khaki uniforms climbing into steep jungle mountains, seen from behind, mist, rifles on shoulders", 7808),
 'quiet':    ("a quiet tropical beach at sunset, a small white flag on a stick planted in the sand, waves, no humans", 7809),
 'read':     (f"solo, {ONODA}, crouching in the jungle, holding a paper leaflet, narrowed suspicious eyes, side light", 7810),
 'plane':    ("a small propeller plane flying low over green jungle hills, hundreds of white papers fluttering down, blue sky", 7811),
 'letters':  ("old letters and a small black and white family photo of an old japanese couple lying on wet jungle leaves, rain, no humans", 7812),
 'jungle':   (f"solo, {OLD}, moving carefully through dense jungle in heavy rain, rifle ready, side view", 7813),
 'food':     ("bananas and green coconuts on banana leaves beside a tiny hidden camp fire in the jungle, night, no humans", 7814),
 'village':  (f"a peaceful filipino village of nipa huts on stilts beside green rice fields, {FARMERS} working, palm trees, morning", 7815),
 'farmer':   (f"solo, filipino farmer, adult man, brown skin, straw hat, cotton shirt, worried face looking towards the dark jungle edge, evening", 7816),
 'candles':  ("small memorial candles and white flowers on a wooden table inside a nipa hut, a straw hat beside them, evening, no humans", 7817),
 'empty':    ("an empty doorway of a nipa hut at dusk, a woven basket of rice spilled on the floor, silence, no humans", 7818),
 'akatsu':   ("solo, lone japanese soldier in a ragged khaki uniform walking down a hill out of the jungle towards a village, seen from behind, morning light", 7819),
 'cap':      ("a faded japanese army field cap lying on a mossy rock in the jungle, rain, no humans", 7820),
 'rice':     ("a pile of harvested rice straw burning in a dark field at night, sparks rising, jungle edge behind, no humans", 7821),
 'alone':    (f"solo, {OLD}, sitting alone by a tiny fire at night in the jungle, cleaning his rifle, lonely, wide shot", 7822),
 'tokyo':    ("1970s tokyo street at night, neon lights, cars, crowds of people in 1970s clothes, busy and modern", 7823),
 'suzuki':   (f"solo, {SUZUKI}, walking along a jungle trail, looking around curiously, sunlight, waist-up", 7824),
 'meet':     (f"a japanese man about fifty in a ragged khaki army uniform with a rifle and a young japanese man with long shaggy hair and a t-shirt, sitting on opposite sides of a small campfire in the jungle, night", 7825),
 'books':    (f"solo, {TANI}, standing in a small crowded bookshop, holding a book, lamp light", 7826),
 'tani':     (f"solo, {TANI}, standing in a jungle clearing, reading aloud from a sheet of paper held in both hands, morning light", 7827),
 'salute':   (f"solo, {OLD}, standing at attention and saluting, tears in his eyes, jungle behind, waist-up", 7828),
 'sword':    ("close-up of two hands holding out a japanese sword in its scabbard, flat across both palms, formal hall, soft light", 7829),
 'phone':    ("close-up of a modern smartphone glowing in the dark in a hand, many bright message bubbles on the screen with no readable writing, blue light", 7830),
 'camp':     ("old japanese man about eighty, light skin, white hair, kind smile, outdoor jacket, standing in a green forest camp holding a coil of rope, sunlight, waist-up", 7831),
 'sunset':   ("present day, a calm beach of lubang island at sunset, a single lit candle on a rock, palm trees, no humans", 7832),
}
LINES = [
 ("युद्ध ख़त्म हो चुका था। पर ये सिपाही, उनतीस साल जंगल में लड़ता रहा। क्यों?", [('hook', 'glow'), ('leaflet', 'flash'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("इस बीच, द्वीप के आम लोगों की जानें गईं। हर पर्चा, हर चिट्ठी, उन्हें झूठ लगी। तो उन्हें, कौन रोक पाया?", [('candles', 'hush'), ('letters', ''), ('hook+', '')], 'tense', True),
 ("ये हैं हिरू ओनोदा, जापानी फ़ौज के लेफ़्टिनेंट। जगह, फ़िलिपींस का लुबांग द्वीप।", [('onoda@.5,.2', ''), ('island', ''), ('onoda+', '')], 'history', False),
 ("दिसंबर उन्नीस सौ चवालीस में, बाईस साल के ओनोदा यहाँ भेजे गए। काम था, दुश्मन को द्वीप पर उतरने से रोकना।", [('boat', ''), ('boat+', ''), ('onoda@.5,.3+', '')], 'history', False),
 ("हुक्म साफ़ था। हथियार कभी मत डालना, और अपनी जान भी मत लेना।", [('major', 'flash'), ('major+', '')], 'tense', True),
 ("उनकी किताब के मुताबिक़, मेजर तानिगुची ने कहा था, चाहे कितने साल लगें, हम लौटकर आएँगे।", [('major@.5,.3+', ''), ('onoda@.5,.25+', 'glow'), ('major@.5,.4', '')], 'mystery', False),
 ("फ़रवरी उन्नीस सौ पैंतालीस में, अमेरिकी फ़ौज उतरी। ओनोदा तीन साथियों के साथ, जंगल में छिप गए।", [('landing', 'dust'), ('hide', ''), ('hide+', '')], 'threat', True),
 ("पंद्रह अगस्त उन्नीस सौ पैंतालीस। जापान ने हार मानी। युद्ध ख़त्म। पर क्या ओनोदा मानेंगे?", [('quiet', 'hush'), ('quiet+', ''), ('island@.5,.5+', '')], 'sad', True),
 ("अक्टूबर में उन्हें एक पर्चा मिला। लिखा था, युद्ध पंद्रह अगस्त को ख़त्म हुआ, पहाड़ों से नीचे आओ।", [('leaflet+', ''), ('read', ''), ('read+', '')], 'mystery', True),
 ("ओनोदा ने सोचा, ये दुश्मन की चाल है। हवाई जहाज़ से गिराए पर्चे भी, नकली माने।", [('read@.5,.3+', ''), ('plane', ''), ('plane+', '')], 'tense', False),
 ("उन्नीस सौ बावन में, घरवालों की चिट्ठियाँ और फ़ोटो गिराए गए। ये भी धोखा लगा।", [('letters', 'hush'), ('letters+', '')], 'sad', False),
 ("वो केले, नारियल, और गाँव वालों से छीने चावल और मवेशियों पर जीते रहे।", [('food', ''), ('jungle', 'rain'), ('food+', '')], 'night', False),
 ("ये सच साफ़ कहना होगा। उनके छापों में, लुबांग के आम लोग मारे गए।", [('village', ''), ('farmer', ''), ('village+', 'hush')], 'sad', True),
 ("किसान, मछुआरे, गाँव वाले। लुबांग के लोगों के मुताबिक़, क़रीब तीस लोगों की जान गई।", [('candles', 'hush'), ('candles+', ''), ('empty', '')], 'sad', False),
 ("उनके लिए, जंगल बरसों का डर बन गया।", [('farmer+', ''), ('empty+', 'hush')], 'sad', False),
 ("उन्नीस सौ उनचास में, एक साथी, अकात्सु, अलग हो गया। अगले साल उसने हथियार डाल दिए।", [('akatsu', ''), ('akatsu+', '')], 'history', False),
 ("उन्नीस सौ चौवन में, दूसरा साथी, शिमादा, एक मुठभेड़ में मारा गया।", [('cap', 'hush'), ('cap+', '')], 'sad', False),
 ("अक्टूबर उन्नीस सौ बहत्तर में, आख़िरी साथी कोज़ुका भी, पुलिस की गोली से मारा गया।", [('rice', 'flash'), ('cap@.5,.4+', '')], 'threat', True),
 ("तब वो, किसानों के चावल के ढेर जला रहे थे। अब ओनोदा अकेले थे।", [('rice+', ''), ('alone', ''), ('alone+', '')], 'night', False),
 ("जापान बदल चुका था। पर ओनोदा के लिए, उन्नीस सौ चवालीस ही चल रहा था।", [('tokyo', ''), ('tokyo+', ''), ('jungle+', '')], 'mystery', False),
 ("फ़रवरी उन्नीस सौ चौहत्तर में, एक अजीब मेहमान आया। नोरियो सुज़ुकी, एक नौजवान जापानी घुमक्कड़।", [('suzuki', ''), ('suzuki+', ''), ('island@.5,.4', '')], 'warm', True),
 ("बीस फ़रवरी को, चार दिन की खोज के बाद, दोनों आमने सामने थे। क्या अब, ओनोदा रुकेंगे?", [('jungle@.5,.3+', 'flash'), ('meet', ''), ('meet+', '')], 'tense', True),
 ("सुज़ुकी ने बताया, युद्ध कब का ख़त्म है। ओनोदा बोले, अपने अफ़सर के हुक्म के बिना, नहीं रुकूँगा।", [('meet@.5,.4+', ''), ('hook+', ''), ('meet@.3,.4', '')], 'mystery', False),
 ("सुज़ुकी फ़ोटो लेकर जापान लौटा। मेजर तानिगुची को ढूँढा गया। वो अब किताबें बेचते थे।", [('tokyo@.5,.5+', ''), ('books', ''), ('books+', '')], 'warm', False),
 ("नौ मार्च उन्नीस सौ चौहत्तर। बूढ़े तानिगुची, लुबांग के जंगल में पहुँचे।", [('tani', 'glow'), ('tani+', '')], 'rise', True),
 ("हुक्म पढ़कर सुनाया। लड़ाई बंद। ख़ास दस्ते की सारी ड्यूटी ख़त्म।", [('tani@.5,.3+', ''), ('salute', ''), ('salute+', 'glow')], 'rise', False),
 ("ओनोदा बावन साल के थे। लगभग उनतीस साल बाद, उन्होंने हथियार रख दिए।", [('salute@.5,.3+', 'glow'), ('hook@.5,.3+', '')], 'sad', False),
 ("अपनी तलवार उन्होंने, राष्ट्रपति मार्कोस को सौंपी। राइफ़ल अब भी चालू थी, और पाँच सौ गोलियाँ।", [('sword', 'glow'), ('sword+', '')], 'history', False),
 ("मार्कोस ने उन्हें, हर अपराध की माफ़ी दे दी।", [('sword@.5,.4+', ''), ('village@.5,.4+', '')], 'history', False),
 ("पर लुबांग के कई परिवारों के लिए, ये माफ़ी आसान नहीं थी।", [('candles@.5,.4+', 'hush'), ('empty@.5,.4+', '')], 'sad', True),
 ("जापान में हीरो जैसा स्वागत हुआ। पर बाद में, कई लोगों ने उनकी कहानी पर सवाल उठाए।", [('tokyo@.5,.3', ''), ('alone@.5,.3+', '')], 'mystery', False),
 ("फ़ेक न्यूज़ के ज़माने में, ये कहानी हमारी भी है। सच सामने हो, फिर भी न मानना, कितना महँगा पड़ता है।", [('phone', 'glow'), ('phone+', ''), ('leaflet@.5,.4+', '')], 'tense', True),
 ("बाद में ओनोदा ब्राज़ील गए, फिर जापान में नौजवानों के लिए जंगल कैंप खोला।", [('camp', ''), ('camp+', '')], 'warm', False),
 ("सोलह जनवरी दो हज़ार चौदह को, इक्यानवे साल की उम्र में, उनका निधन हुआ।", [('sunset', 'hush'), ('sunset+', '')], 'sad', False),
 ("आपकी नज़र में, ओनोदा वफ़ादार थे, या ज़िद में अंधे? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
