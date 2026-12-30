"""ज़हर की कहानी 2 (long: ~150 s written, sped to ~90 s): थॉमस मिजली (one complete video). Facts: lead petrol 1921, workers died and the hand demonstration Oct 1924, own lead poisoning 1923, Freon demonstration 1930, polio 1940, died 1944 in his own ropes (privately ruled a suicide, so never say 'accident'), leaded car petrol ended 2021."""
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, 1920s america, single image, no text, no letters, no writing")
EP, TITLE, NEXT = 'थॉमस मिजली', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = '1 आदमी\\N2 ज़हर'
CARDS = {}
CTA = 'अभी फ़ॉलो करें'
ASK = 'मिजली हीरो था या विलेन?|कमेंट में बताइए'
T = "1920s american engineer, 35 years old man, round face, round glasses, short neatly combed brown hair, clean shaven, dark three-piece suit and tie"
P = {
 'hook':    ("solo, a man in a dark suit seen from behind, standing in front of a giant planet earth covered in thick black and green poisonous smoke, dark red sky, ominous, large in frame", 5201),
 'smile':   (f"solo, {T}, confident smile, upper body, light shining on his glasses, dark laboratory behind him", 5202),
 'car':     (f"solo, {T}, pouring a liquid from a glass flask into the engine of a black 1920s automobile in a garage laboratory, smoke, warm lamp light", 5203),
 'money':   ("no humans, piles of dollar bills and gold coins beside a red 1920s gasoline pump at night, green glow, greed", 5204),
 'workers': ("frightened 1920s factory workers in overalls coughing in a dark chemical factory full of yellow fumes, pipes and tanks, one worker holding his head, no blood", 5205),
 'press':   (f"{T}, pouring liquid from a glass bottle over his own hands in front of shocked newspaper reporters with old cameras and hats, camera flashes, dramatic", 5206),
 'face':    (f"solo, {T}, close-up face, half of the face in black shadow, sly smile, glasses reflecting light", 5207),
 'sick':    ("solo, 1920s man with round glasses and brown hair lying ill in bed, pale face, sweating, medicine bottles on the table, dark bedroom, window light", 5208),
 'candle':  (f"solo, {T}, blowing white vapour toward a burning candle on a table on a stage, dark theatre, one spotlight", 5209),
 'ozone':   ("no humans, planet earth seen from space, a huge glowing dark hole in the blue atmosphere over antarctica, harsh sun rays, stars, epic", 5210),
 'ropes':   ("solo, a sad 50 years old man with round glasses lying in a bed under a blanket, looking up at ropes and pulleys hanging from a wooden frame above the bed, dim light", 5211),
 'empty':   ("no humans, an empty bed with crumpled white sheets, a wooden frame with pulleys and loose hanging ropes above it, cold morning light from a window, silent, eerie", 5212),
 'city':    ("huge traffic jam in a crowded modern city, thick brown smog, hazy orange sun, cars and buses, wide shot, no close faces", 5213),
 'butterfly': ("solo, frightened 1920s factory worker in overalls swatting at imaginary glowing butterflies and insects in the air around his head, dark chemical plant, hallucination, yellow fumes", 5215),
 'ward':    ("1920s hospital ward, rows of iron beds with sick factory workers, nurses in white caps, dim green light, sad, no blood", 5216),
 'kids':    ("two small children, a boy and a girl, playing hopscotch on a city sidewalk in the foreground, behind them old cars blowing grey exhaust smoke, 1960s american city, hazy air, full body", 5217),
 'patterson': ("solo, 1960s american scientist, 45 years old man, short dark hair, white lab coat, holding a glass test tube up to the light, worried face, laboratory full of glassware", 5218),
 'fridge':  ("no humans, an old 1920s refrigerator in a dark kitchen leaking green poisonous gas from its back, ominous", 5219),
 'spray':   ("no humans, many 1960s refrigerators, air conditioners and spray cans stacked in a bright shop, cheerful colours", 5220),
 'child':   ("solo, a small child seen from behind standing on a rooftop looking up at a grey smoky sky over a big city, one ray of sunlight, hopeful and sad", 5214),
}
LINES = [
 ("एक आदमी ने पूरी दुनिया को ज़हर दिया। एक बार नहीं… दो बार। और दुनिया उसे हीरो मानती रही।", [('hook', 'flash'), ('hook+', '')], 'hook', True),
 ("नाम था, थॉमस मिजली। जनरल मोटर्स का होशियार इंजीनियर।", [('smile', ''), ('smile+', '')], 'mystery', False),
 ("इंजन की खटखट रोकने के लिए, उन्नीस सौ इक्कीस में उसने जवाब ढूंढा। टेट्रा एथिल लेड। यानी, सीसा।", [('car@.7', ''), ('car+', 'flash')], 'tense', False),
 ("सीसा ज़हर है, ये रोमन ज़माने से पता था। पर ये सस्ता था, और इसमें पैसा बहुत था।", [('money', 'sparkle')], 'tense', False),
 ("लोग डरें नहीं, इसलिए नाम से लेड शब्द ही हटा दिया गया। बस, एथिल।", [('money+', '')], 'tense', False),
 ("फिर फ़ैक्टरी में मज़दूर अजीब हरकतें करने लगे। उन्हें हवा में कीड़े दिखते थे।", [('butterfly', 'shake')], 'threat', True),
 ("लोग उस फ़ैक्टरी को, तितलियों का घर कहने लगे।", [('butterfly+', '')], 'threat', False),
 ("उन्नीस सौ चौबीस में, एक ही रिफ़ाइनरी में पाँच मज़दूर मारे गए। दर्जनों अस्पताल पहुंचे।", [('workers', 'shake'), ('ward', '')], 'threat', True),
 ("अख़बारों में हंगामा मच गया। कई शहरों ने इस पेट्रोल पर रोक लगा दी।", [('workers+', '')], 'tense', False),
 ("तब मिजली ने पत्रकारों को बुलाया। वही ज़हर अपने हाथों पर डाला, और एक मिनट तक सूंघा।", [('press', ''), ('press+', '')], 'tense', False),
 ("देखिए, कोई ख़तरा नहीं!", [('face', 'flash')], 'threat', True),
 ("पर उसने एक बात छुपाई। एक साल पहले, वो ख़ुद इसी ज़हर से इतना बीमार हुआ था, कि उसे सब छोड़कर आराम करने जाना पड़ा।", [('sick', ''), ('sick+', '')], 'mystery', False),
 ("रोक हटा दी गई। और अगले पचास सालों तक, दुनिया की हवा में सीसा घुलता रहा।", [('city@.3', 'dust')], 'tense', False),
 ("बच्चे उसी हवा में सांस लेते रहे। और सीसा, सीधे दिमाग़ पर असर करता है।", [('kids', ''), ('kids+', '')], 'sad', False),
 ("उन्नीस सौ पैंसठ में, वैज्ञानिक क्लेयर पैटरसन ने चेतावनी दी। पर तेल कंपनियों ने उसकी आवाज़ दबाने की कोशिश की।", [('patterson', ''), ('patterson+', '')], 'tense', False),
 ("इसी बीच, मिजली एक और मुसीबत हल कर रहा था। तब के फ्रिज ज़हरीली गैसों से चलते थे, और रिसाव से लोग मर जाते थे।", [('fridge', ''), ('fridge+', 'shake')], 'mystery', False),
 ("उसने एक नई गैस बनाई, फ्रेऑन। और सबके सामने उसे सांस में भरकर, एक मोमबत्ती बुझा दी।", [('candle', 'dust'), ('candle+', '')], 'tense', False),
 ("दुनिया ख़ुश हो गई। फ्रिज, एसी, स्प्रे… हर जगह यही गैस।", [('spray', 'sparkle')], 'rise', False),
 ("पर उन्नीस सौ चौहत्तर में वैज्ञानिकों ने पाया, यही गैसें आसमान में ओज़ोन की परत खा रही हैं।", [('ozone@.4', 'shake')], 'threat', True),
 ("ओज़ोन ही सूरज की ख़तरनाक किरणों से हमें बचाती है। अंटार्कटिका के ऊपर, उसमें एक बड़ा छेद बन गया।", [('ozone+', '')], 'threat', False),
 ("उन्नीस सौ चालीस में, मिजली को पोलियो हो गया। बिस्तर से उठने के लिए, उसने रस्सियों और घिरनियों की एक मशीन बनाई।", [('ropes', ''), ('ropes+', '')], 'sad', False),
 ("चार साल बाद… वो उन्हीं रस्सियों में फंसा, मरा हुआ मिला।", [('empty', '')], 'sad', True),
 ("और उसका सीसे वाला पेट्रोल? पूरी दुनिया में, आख़िरकार दो हज़ार इक्कीस में बंद हुआ।", [('city', 'dust')], 'tense', False),
 ("एक इतिहासकार ने लिखा, धरती के वातावरण पर, किसी एक जीव ने इतना असर कभी नहीं डाला।", [('hook@.5', '')], 'tense', False),
 ("उसके आविष्कारों ने उसे मार दिया… पर उससे पहले, पूरी दुनिया को बीमार कर दिया।", [('child', 'glow')], 'rise', True),
]
TEMPO = 1.4     # Hindi at the 90 s speed (1.96x) was not understandable; 1.4x keeps it clear (~122 s). TARGET = 90 to force 90 s
