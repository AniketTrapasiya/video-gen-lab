"""अनसुने योद्धा: रानी अब्बक्का चौटा, उल्लाल. Same LINES/P format as d1.py. Sources: Wikipedia (Abbakka Chowta), IGNCA.
Disputed, so not stated: exact year of the night attack and of Mascarenhas's death, number of Abbakkas. Fire arrows = legend, said with 'कहते हैं'."""
EP, TITLE, NEXT = 'पूरी कहानी', 'रानी अब्बक्का', 'अगली कहानी: सोने की द्वारका'
HOOK = '200 सैनिक\\Nऔर एक रानी'
CARDS = {}
SEEDS = {15: 2}     # line 15 was unclear with seed 1
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 16th century coastal south india, historical, single image, no text, no letters, no writing")
RANI = "indian warrior queen, adult woman, brown skin, long black braided hair, red and gold saree worn in warrior style, gold jewellery, small gold crown, fierce eyes"
PORT = "16th century portuguese soldiers, steel morion helmets, steel breastplates, muskets"
ULLAL = "ullal, a coastal kingdom of south india, palm trees, tiled roof wooden palaces, stone fort by the arabian sea"
P = {
 'hook':   (f"solo, {RANI}, holding a raised curved sword, burning ships on the dark sea behind her, night, sparks, epic low angle", 5401),
 'sea':    (f"three big portuguese sailing warships with white sails coming towards {ULLAL}, stormy evening, wide shot, no humans", 5402),
 'rani':   (f"solo, {RANI}, standing on a stone fort wall above the sea, wind, morning light, proud", 5403),
 'train':  (f"an adult indian warrior princess in a simple red saree practising sword fighting with an old bearded king teacher in a palace courtyard, morning light", 5404),
 'crown':  (f"solo, {RANI}, sitting on a carved wooden throne in a south indian palace hall, oil lamps, royal", 5405),
 'port':   ("indian harbour full of wooden trading boats, sacks of black pepper and spices, traders, palm trees, busy, golden light", 5406),
 'demand': (f"a proud portuguese captain with a beard, steel breastplate, pointing at a paper scroll in a south indian palace hall, soldiers behind him", 5407),
 'refuse': (f"solo, {RANI}, close-up face, angry, burning eyes, refusing, dramatic side light", 5408),
 'attack': (f"{PORT} jumping out of rowing boats onto a palm beach, charging, smoke, dawn, epic", 5409),
 'palace': (f"{PORT} standing inside a south indian palace hall at night, burning wooden pillars, empty throne", 5410),
 'mosque': (f"solo, {RANI}, a dark shawl over her head, standing in the doorway of a small old coastal mosque at night, moonlight, palm trees", 5411),
 'gather': (f"{RANI} speaking to a crowd of indian soldiers in turbans holding swords and torches at night, palm trees", 5412),
 'night':  (f"{RANI}, charging towards the viewer with a raised curved sword, shouting, many indian soldiers with swords and burning torches running right behind her, dark night, low angle, epic", 5433),
 'duel':   (f"solo, {RANI}, swinging her curved sword with both hands, bright sparks flying from the blade, fierce face, wind, burning palace behind her at night, dynamic action, low angle", 5434),
 'flee':   (f"{PORT} running away in panic towards rowing boats on a night beach, seen from behind, torches, sailing ships waiting in the distance", 5415),
 'arrows': ("hundreds of flaming fire arrows flying across the night sky towards wooden sailing warships, sails on fire, reflection on the sea, no humans", 5416),
 'allies': ("indian sailors, fishermen and soldiers of different faiths standing together on a wooden boat, holding oars and spears, sunrise, brave", 5417),
 'betray': ("an indian king in a dark blue robe and turban secretly giving a map to a portuguese captain in a dark room, single candle", 5418),
 'jail':   (f"solo, {RANI}, standing behind iron bars in a stone prison cell, a ray of light on her face, unbroken, brave", 5419),
 'ship':   ("a modern white coast guard patrol ship with a diagonal orange and blue stripe on its hull, a small deck gun at the front, sailing fast on a blue sea, side view, sunrise, white waves, no humans", 5420),
}
LINES = [
 ("सिर्फ़ दो सौ सैनिक, और सामने पुर्तगाल की फ़ौज। उस रात, इस रानी ने क्या किया?", [('hook', 'glow'), ('hook+', 'glow')], 'hook', True),
 ("ये कहानी है रानी अब्बक्का की। कर्नाटक के समुद्र किनारे, उल्लाल की रानी।", [('rani', ''), ('rani+', '')], 'mystery', False),
 ("उनके वंश में, राज भांजे या भांजी को मिलता था।", [('crown', 'glow')], 'warm', False),
 ("मामा ने उन्हें तलवार, और युद्ध की कला सिखाई। फिर, ताज सौंप दिया।", [('train', 'dust'), ('crown+', 'glow')], 'warm', False),
 ("उल्लाल का बंदरगाह, मसालों के व्यापार से भरा था।", [('port', '')], 'warm', False),
 ("और इसी पर, पुर्तगालियों की नज़र पड़ी।", [('sea', 'flash')], 'threat', True),
 ("उन्होंने कहा, हमें कर दो। वरना, युद्ध होगा।", [('demand', '')], 'threat', False),
 ("रानी का जवाब था, नहीं!", [('refuse', 'shake')], 'rise', True),
 ("पंद्रह सौ पचपन में, पुर्तगाली जहाज़ हमला करने आए। रानी डटकर लड़ीं, समझौता हुआ, और वो लौट गए।", [('attack', 'dust'), ('sea+', '')], 'threat', False),
 ("पर वो बार-बार आते रहे। हर बार, और बड़ी फ़ौज लेकर।", [('attack+', 'dust')], 'threat', False),
 ("एक दिन, सेनापति पेशोतो की फ़ौज, सीधे महल में घुस गई।", [('palace', 'flash')], 'threat', True),
 ("पर सिंहासन खाली था। रानी, निकल चुकी थीं।", [('palace+', '')], 'tense', False),
 ("कहते हैं, उन्होंने एक मस्जिद में शरण ली। और उसी रात, दो सौ सैनिक जुटाए।", [('mosque', ''), ('gather', 'dust')], 'tense', False),
 ("फिर अंधेरे में, रानी ने हमला बोल दिया।", [('night', 'shake')], 'rise', True),
 ("सेनापति पेशोतो मारा गया। उसके साथ, सत्तर पुर्तगाली सैनिक भी।", [('duel', 'flash'), ('duel+', '')], 'rise', True),
 ("बाकी फ़ौज, अपने जहाज़ों की तरफ़ भागी।", [('flee', '')], 'rise', False),
 ("कहते हैं, रानी अग्निबाण चलाती थीं। जलते हुए तीर, जो जहाज़ों को राख कर देते थे।", [('arrows', 'glow'), ('arrows+', 'glow')], 'rise', True),
 ("उनकी सेना में, हर धर्म के लोग थे। सब, एक साथ लड़ते थे।", [('allies', '')], 'warm', False),
 ("जब ताकत से नहीं जीते, तो पुर्तगालियों ने, धोखे का रास्ता चुना।", [('betray', '')], 'threat', True),
 ("रानी के अपने ही पति ने, दुश्मन का साथ दिया।", [('betray+', '')], 'sad', False),
 ("कहते हैं, रानी पकड़ी गईं। पर जेल में भी, वो लड़ती रहीं। आख़िरी साँस तक।", [('jail', ''), ('jail+', '')], 'sad', False),
 ("आज भारत के तटरक्षक दल का एक जहाज़, उन्हीं के नाम पर, समुद्र की रक्षा करता है।", [('ship', ''), ('ship+', '')], 'rise', False),
 ("क्या आपने, रानी अब्बक्का का नाम पहले सुना था? कमेंट में बताइए।", [('hook@.5,.2+', 'glow')], 'end', False),
]
