"""द्वारका के रहस्य: द्वारकाधीश मंदिर का बावन गज का झंडा (ध्वजा जी). Same LINES/P format as d1.py. Set in the present day.
Sources: ETV Bharat Gujarati (3 July 2023), Jamawat (13 July 2023), The News Inside (29 July 2023), GNT (26 Nov 2025), hindu-blog.com (June 2023), bhaktibharat.com, TripSaffron (2026 guide), devbhumidwarka.in, Wikipedia (Dwarkadhish Temple);
Gujarat Tak (12 June 2023, the two flags); read as search extracts only: India.com, Tribune and Republic (lightning, July 2021), pravase.co.in (the 52 officers).
How many times a day: the old practice is five (three morning, two evening); the temple committee made it six in July 2023; GNT still reports six in Nov 2025, but VTV called the sixth a 15-day measure and 2026 guides say five. So both numbers are told.
Who climbs: men of five or six Aboti Brahmin families of Dwarka, in turns, without ladder or machine (ETV Bharat, The News Inside).
Hedged with 'मान्यता है' / 'ख़बरों के मुताबिक': the meaning of 52, the sun and moon, two flags turning a storm away, the climb.
Left out because disputed or unverifiable: the spire's exact height (43 to 78 m; we say about 150 feet, as the Gujarati reports do), Wikipedia's 15 m flag and 'four times a day', 'against the wind' as a miracle, the temple's age,
exact flag times and prices, a colour for each weekday, the coconut thrown from the top (one source), an inner staircase, 'first time in history' for the three days without a flag, the 2023 dispute between the families and the committee.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the climbers' lives (lines 2, 11); question = who climbs, why so often (line 0); head fake = the storm comes and, for once, no flag goes up (23); re-hooks = lines 2, 8, 16, 23."""
from cast_d import KRISHNA
EP, TITLE, NEXT = 'कहानी 7', 'द्वारका के रहस्य', 'अगली कहानी: रानी गाइदिन्ल्यू'
HOOK = 'बावन गज का\\Nझंडा रोज़ क्यों?'
CARDS = {}
KEYS = {'झंडा', 'झंडे', 'बावन', 'जान', 'बिजली', 'तूफ़ान', 'सीढ़ी', 'मशीन', 'हिम्मत', 'ख़तरा'}
TITLES = [('गज', '52 गज का झंडा', 'slide'), ('चढ़ाता', 'कौन चढ़ता है?', 'slide'), ('बिजली', 'बिजली गिरी!', 'punch'), ('ख़तरा', '3 दिन, कोई झंडा नहीं', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'क्या आप शिखर पर चढ़ पाते?|कमेंट में बताइए'
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, present day gujarat, hindu temple town by the sea, single image, no text, no letters, no writing")
TEMPLE = "a towering five-storey ancient hindu temple of pale grey-brown sandstone with a very tall carved shikhara spire"
FLAG = "a huge long triangular saffron flag"
CLIMBER = "indian temple priest, adult man, lean, brown skin, short black hair, black moustache, bare chest with a white sacred thread, saffron dhoti tied tight at the knees"
FAMILY = "indian family of adults, women in bright sarees, men in white kurtas and red turbans"
P = {
 'hook':    (f"solo, {CLIMBER}, clinging to the top of a carved stone temple spire high in the frame, {FLAG} flying above him, fierce focused face, huge empty sky, tiny town and dark blue sea far below, high angle", 5701),
 'temple':  (f"{TEMPLE}, {FLAG} flying from its top, blue sky, morning light, low angle, no humans", 5702),
 'river':   (f"{TEMPLE} seen across a calm river near the sea, stone steps going down to the water, small boats, sunrise, wide shot, no humans", 5703),
 'pillars': ("inside an old hindu temple hall, rows of carved sandstone pillars, soft sun rays, polished stone floor, no humans", 5704),
 'flag':    (f"close view of {FLAG} waving in strong wind on top of a carved stone temple spire, bright sky, white clouds, no humans", 5705),
 'cloth':   ("a very long saffron silk cloth spread out along a stone temple courtyard, adult indian men in white kurtas holding its edges, seen from above", 5706),
 'stars':   ("a dark stone temple spire with a long flag under a night sky full of bright stars and the milky way, no humans", 5707),
 'zodiac':  ("a giant glowing golden wheel of stars in a deep blue night sky, twelve bright constellations around it, magical, no humans", 5708),
 'krishna': (f"solo, {KRISHNA}, close-up face, kind open eyes, golden halo behind his head, bright soft light on his face, warm golden background", 5750),
 'court':   (f"solo, {KRISHNA}, golden crown, sitting on a golden throne in a bright palace hall, a few adult indian ministers in turbans standing on both sides, daylight", 5752),
 'sunmoon': ("a saffron orange silk temple flag waving in the wind, one simple golden embroidered sun disc with straight pointed rays in the middle of the cloth, plain disc, blue sky, warm sunlight, carved temple spire far behind, no humans", 5791),
 'colours': ("seven folded silk cloths in a row, red, yellow, green, blue, orange, white and pink, on a wooden table in a temple, flower petals, no humans", 5712),
 'face':    (f"solo, {CLIMBER}, close-up face, calm brave eyes, looking up, temple stone behind him, morning light", 5713),
 'men':     (f"three {CLIMBER.replace('adult man', 'adult men')}, standing side by side on a temple terrace, arms folded, proud, sunrise", 5714),
 'climb':   (f"solo, {CLIMBER}, climbing up a steep carved stone temple spire with bare hands, a rolled saffron cloth tied on his back, seen from below, bright sky", 5715),
 'hands':   ("extreme close-up of two brown adult hands gripping carved temple stone, dust, wind, sea far below out of focus", 5716),
 'raise':   (f"solo, {CLIMBER}, standing at the top of a temple spire, pulling a rope, {FLAG} opening in the wind, sun behind him, seen from far", 5717),
 'crowd':   ("a crowd of adult indian pilgrims in bright sarees, white kurtas and turbans in a temple courtyard, seen from behind, arms raised towards a tall carved temple spire with an orange flag, sunny day", 5758),
 'evening': (f"{TEMPLE} at sunset, purple and orange sky, {FLAG} flying from its top as a dark silhouette, oil lamps on the river steps, no humans", 5719),
 'meeting': ("adult indian temple officials in white kurtas sitting around a wooden table in an office, a folded saffron flag on the table, serious talk, daylight", 5720),
 'proc':    (f"a happy {FAMILY} walking in a temple street procession, a woman in front carrying a folded red flag in a basket on her head, drummers behind", 5721),
 'offer':   ("solo, an adult indian woman in a red saree, close-up, eyes closed, holding a folded saffron flag in both hands before a glowing temple doorway, oil lamps", 5722),
 'bolt':    ("a huge lightning bolt striking the tall curved carved spire of a north indian hindu temple, pale sandstone, round ribbed stone disc and golden pot at the top, a plain long triangular orange flag flying from it, black storm clouds, rain, no humans", 5763),
 'cyclone': ("giant grey sea waves crashing on a coast below a tall stone temple spire, dark swirling cyclone clouds, bent palm trees, rain, no humans", 5724),
 'two':     ("the tall curved carved spire of a north indian hindu temple, pale sandstone, round ribbed stone disc and golden pot at the top, two plain long triangular orange flags flying side by side from its top, both saffron orange, dark storm sky, strong wind, no humans", 5765),
 'bare':    ("a tall stone temple spire with an empty bare flagpole, heavy rain, dark grey sky, no humans", 5726),
 'calm':    ("the tall curved carved spire of a north indian hindu temple, pale sandstone, round ribbed stone disc and golden pot at the top, a plain long triangular orange flag flying from it, bright rainbow, clear golden light after rain, wet stone shining, no humans", 5767),
}
LINES = [
 ("ये झंडा, दिन में कई बार क्यों बदलता है? और इतनी ऊँचाई पर, चढ़ता कौन है?", [('hook', 'glow'), ('flag', ''), ('hook+', 'glow')], 'hook', True),
 ("ये है गुजरात की द्वारका का, द्वारकाधीश मंदिर। गोमती किनारे, पाँच मंज़िला, बहत्तर खंभों पर टिका।", [('river', ''), ('temple', 'glow'), ('pillars', 'glow')], 'mystery', False),
 ("इसे चढ़ाने वाले, हर बार, अपनी जान का जोखिम उठाते हैं। आख़िर क्यों?", [('climb@.5,.4+', 'zoom'), ('face', '')], 'tense', True),
 ("इसके शिखर पर लहराता है, बावन गज का झंडा। यानी, करीब डेढ़ सौ फ़ुट कपड़ा।", [('flag+', ''), ('cloth', '')], 'mystery', True),
 ("पर बावन ही क्यों? मान्यता है, इसमें पूरा आसमान गिना गया है।", [('stars', 'sparkle'), ('stars+', 'sparkle')], 'mystery', False),
 ("सत्ताईस नक्षत्र, बारह राशियाँ, दस दिशाएँ, फिर सूरज, चाँद, और खुद द्वारकाधीश। पूरे बावन।", [('zodiac', 'sparkle'), ('zodiac+', 'glow'), ('krishna', 'glow'), ('court', '')], 'mystery', False),
 ("झंडे पर सूरज और चाँद बने हैं। मान्यता है, जब तक ये हैं, कृष्ण यहाँ हैं।", [('sunmoon', 'glow'), ('sunmoon+', 'glow')], 'warm', False),
 ("रंग भी बदलते हैं। लाल, पीला, हरा, नीला, केसरिया, सफ़ेद और गुलाबी।", [('colours', 'sparkle'), ('colours+', '')], 'warm', False),
 ("अब सवाल, इसे चढ़ाता कौन है? ये सेवा, द्वारका के अबोटी ब्राह्मण परिवार करते हैं।", [('face@.5,.2', ''), ('face@.5,.2+', 'glow')], 'tense', True),
 ("ख़बरों के मुताबिक, ऐसे पाँच-छह परिवार हैं, जो बारी-बारी से ये काम निभाते हैं।", [('men', ''), ('men+', '')], 'history', False),
 ("करीब डेढ़ सौ फ़ुट ऊँचा शिखर, और वो बिना सीढ़ी, बिना मशीन, चढ़ जाते हैं।", [('climb', ''), ('climb+', 'zoom')], 'tense', True),
 ("समुद्र की तेज़ हवा, साथ में नया झंडा, और पकड़ने को, तराशे हुए पत्थर।", [('hands', 'dust'), ('hook@.5,.3+', '')], 'tense', False),
 ("पुराना झंडा उतरता है, नया चढ़ता है। और नीचे गूँजता है, जय द्वारकाधीश!", [('raise', 'flash'), ('crowd', '')], 'rise', True),
 ("पुरानी परंपरा है, दिन में पाँच बार। तीन बार सुबह, और दो बार शाम को।", [('temple+', 'glow'), ('evening', 'glow')], 'history', False),
 ("जुलाई दो हज़ार तेईस में, मंदिर समिति ने, इसे छह बार करने का फ़ैसला लिया।", [('meeting', ''), ('meeting+', '')], 'history', False),
 ("दो हज़ार पच्चीस की एक ख़बर भी छह बताती है। पर कई लोग, आज भी पाँच ही गिनाते हैं।", [('flag@.5,.4+', ''), ('evening+', '')], 'history', False),
 ("पर इतनी बार क्यों? क्योंकि हर झंडा, किसी भक्त परिवार की भेंट होता है।", [('offer', 'glow'), ('offer+', 'glow')], 'warm', True),
 ("परिवार झंडे को सिर पर रखकर, गाते-बजाते मंदिर लाता है। पहले भगवान को चढ़ता है, फिर शिखर पर।", [('proc', 'sparkle'), ('proc+', ''), ('raise+', '')], 'warm', False),
 ("भेंट देने वाले इतने हैं, कि बुकिंग महीनों पहले भर जाती है।", [('crowd+', ''), ('cloth+', '')], 'warm', False),
 ("पर समुद्र किनारे, तूफ़ान भी आते हैं। जुलाई दो हज़ार इक्कीस में, झंडे पर बिजली गिरी।", [('cyclone', 'rain'), ('bolt', 'flash')], 'threat', True),
 ("झंडा फट गया, पर किसी को चोट नहीं आई।", [('bolt+', 'rain')], 'threat', False),
 ("जून दो हज़ार तेईस में, बिपरजॉय तूफ़ान आ रहा था। तब शिखर पर, एक साथ दो झंडे चढ़ाए गए।", [('cyclone+', 'rain'), ('two', ''), ('two+', '')], 'threat', False),
 ("मान्यता है, इससे संकट टल जाता है।", [('two@.5,.3+', 'glow')], 'mystery', False),
 ("फिर ख़तरा इतना बढ़ा, कि तीन दिन, कोई झंडा नहीं चढ़ा। चढ़ने वालों की जान, पहले थी। क्या परंपरा टूट गई?", [('bare', 'rain'), ('bare+', 'hush'), ('face@.5,.3+', '')], 'sad', True),
 ("तूफ़ान गुज़रा, और झंडा फिर लहराने लगा।", [('calm', 'glow')], 'rise', False),
 ("यानी इस झंडे के पीछे, एक परिवार की श्रद्धा है, और एक इंसान की हिम्मत।", [('offer@.5,.3+', 'glow'), ('climb@.5,.4+', ''), ('calm+', 'glow')], 'rise', False),
 ("आपको मौका मिले, तो किस रंग का झंडा चढ़ाएँगे? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
