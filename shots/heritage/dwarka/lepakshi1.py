"""लेपाक्षी 1: हवा में लटका खंभा. Same LINES/P format as d1.py. Sources: Wikipedia, Outlook Traveller, 30 Stades, Deccan Herald, The Hindu.
Kept careful: engineer story = 'कहते हैं' (no name/date in good sources); one end of the pillar touches the floor today (Deccan Herald); pillar count 'करीब सत्तर' is the dance hall only (Deccan Herald 2017);
Nandi size sources differ (27x15 or 30x20 ft), so only 'एक ही पत्थर'. Jatayu = belief."""
EP, TITLE, NEXT = 'कहानी 1', 'लेपाक्षी के रहस्य', 'अगली कहानी: दीवार पर आँखों के निशान'
HOOK = 'हवा में लटका\\Nपत्थर का खंभा'
CARDS = {}
TARGET = 105
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'ये खंभा कैसे टिका है?|कमेंट में बताइए'
STYLE = ("masterpiece, best quality, score_7, safe, anime background art, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, ancient south india, granite temple, single image, no text, no letters, no writing")
HALL = "inside an ancient south indian vijayanagara granite temple hall, rows of carved stone pillars"
P = {
 'hook':   (f"{HALL}, one huge carved stone pillar hanging from the ceiling, its bottom floating above the stone floor, glowing light through the gap under it, mysterious, low angle, no humans", 6101),
 'gap':    ("extreme close-up at floor level, the flat square bottom of a carved granite pillar floating just above a stone floor, thin gap, bright light shining through the gap, dust, no humans", 6102),
 'cloth':  (f"two indian villagers, a man in white dhoti and a woman in a green saree, kneeling and pulling a long red cloth under the base of a big stone pillar, {HALL}", 6103),
 'temple': ("wide view of an ancient south indian stone temple with a tower on a low rocky granite hill, morning light, palm trees, blue sky, no humans", 6104),
 'hill':   ("aerial view of a round rocky hill shaped like a giant tortoise shell, small stone temple on top, green fields around, golden light, no humans", 6105),
 'king':   ("solo, an adult south indian vijayanagara king with moustache, tall cap crown, gold jewellery, silk robe, sitting on a throne in a royal court, oil lamps", 6106),
 'bros':   ("two adult indian noblemen brothers in white and gold clothes and turbans looking at a temple plan on a cloth, building site with stone blocks behind them", 6107),
 'build':  ("indian stone carvers with chisels and hammers carving tall granite pillars at a temple building site, dust, sunlight, scaffolding", 6108),
 'hall':   (f"{HALL}, many pillars with carved dancers and musicians, sun rays, dust, wide shot, no humans", 6109),
 'brit':   ("solo, a british colonial engineer from the 1900s, pith helmet, khaki suit, round glasses, lantern in hand, staring up at a carved stone pillar in a dark temple, curious", 6110),
 'lever':  ("a british colonial engineer in khaki pushing a long iron rod under a carved stone pillar, sweating, dark temple hall, dust falling", 6111),
 'shake':  (f"{HALL}, the stone ceiling cracking, dust and small stones falling, pillars shaking, danger, tilted view, no humans", 6112),
 'fear':   ("solo, a british colonial engineer in khaki, shocked frightened face, looking up, dust falling, lantern light, close-up", 6113),
 'roof':   (f"view straight up at a carved granite temple ceiling with a big stone lotus, beams resting on many pillars, light, no humans", 6114),
 'bird':   ("a giant wounded eagle with golden brown feathers lying on a rocky hill at sunset, one wing hurt, noble, sad, no humans", 6115),
 'rama':   ("lord rama, blue skin, adult man, long hair, simple orange forest clothes, bow on his back, kneeling beside a giant wounded eagle, touching its head gently, sunset", 6116),
 'nandi':  ("a gigantic nandi bull statue carved from a single granite rock, sitting, bells and garlands carved in stone, a tiny person standing in front of it, morning light", 6117),
 'naga':   ("a giant stone cobra with seven hoods carved from one granite boulder, sheltering a black shiva lingam between its coils, open sky, no humans", 6118),
 'wall':   ("an old dark stone temple wall with two small dark red stains side by side, a single oil lamp burning in front, mysterious, no humans", 6119),
 'idol':   ("a fierce armed dark stone idol of god veerabhadra with a tall crown inside a granite temple sanctum, seen through a carved doorway, oil lamps, incense smoke, no humans", 6120),
 'fort':   ("two adult indian noblemen brothers in white court robes and tall caps standing on the stone wall of a hill fort, orange flags, wide valley behind them, morning", 6121),
 'air':    ("a carved stone pillar seen from floor level, sky-blue light pouring through the thin gap under it, light rays on the stone floor, dark temple hall, no humans", 6122),
 'beams':  (f"{HALL}, view up at thick granite beams lying across the tops of several carved pillars, strong light and shadow, no humans", 6123),
 'music':  ("ancient granite temple pillar with a life-size carved stone god playing a drum, warm lamp light, detailed carving, no humans", 6124),
 'dancer': ("ancient granite temple pillar with a carved stone celestial dancer in a graceful dance pose, side light, dust in the air, no humans", 6125),
 'mural':  ("view straight up at an old temple ceiling painting in red, black and white, a giant standing god veerabhadra with many arms, tiny devotees beside him, faded colours, no humans", 6126),
}
LINES = [
 ("पत्थर का ये खंभा, हवा में लटका है। तो फिर, ये छत कैसे टिकी है?", [('hook', 'glow'), ('gap', 'glow'), ('hook+', 'glow')], 'hook', True),
 ("ये है आंध्र प्रदेश का लेपाक्षी मंदिर, वीरभद्र का। करीब पाँच सौ साल पुराना, कछुए जैसी पहाड़ी पर।", [('temple', ''), ('idol', 'glow'), ('hill', ''), ('temple@.5,.4+', '')], 'mystery', False),
 ("इसे बनवाया दो भाइयों ने, विरुपन्ना और वीरन्ना। विजयनगर के राजा अच्युत देव राय के, बड़े अधिकारी।", [('king', 'glow'), ('bros', ''), ('fort', ''), ('build', 'dust')], 'warm', False),
 ("मंदिर के नाट्य मंडप में, करीब सत्तर खंभे हैं। हर एक पर, बारीक नक्काशी।", [('hall', 'dust'), ('build+', 'dust')], 'warm', False),
 ("पर उनमें से एक, सबसे अलग है।", [('hook@.5,.7+', 'glow')], 'tense', True),
 ("उसके नीचे, एक पतली सी जगह खाली है। लोग उसमें से, कपड़ा निकाल देते हैं।", [('gap+', 'glow'), ('cloth', ''), ('cloth+', '')], 'mystery', False),
 ("इसका एक नाम है, अंतरिक्ष स्तंभ। यानी, हवा में टिका खंभा।", [('air', 'glow'), ('air+', 'glow')], 'mystery', False),
 ("कहते हैं, अंग्रेज़ों के ज़माने में, एक इंजीनियर इसका राज़ जानने आया।", [('brit', ''), ('brit+', '')], 'tense', False),
 ("उसने लोहे की छड़ लगाई, और खंभे को हिलाने की कोशिश की।", [('lever', 'dust'), ('lever+', 'dust')], 'threat', False),
 ("कहते हैं तभी, आसपास के खंभे भी हिलने लगे!", [('shake', 'shake')], 'threat', True),
 ("वो डर गया। उसे लगा, पूरी छत गिर जाएगी। और उसने, काम वहीं रोक दिया।", [('fear', 'dust'), ('shake+', 'dust'), ('fear+', '')], 'threat', False),
 ("आज ये खंभा, अपनी जगह से थोड़ा खिसका हुआ है। उसका एक कोना, ज़मीन को छूता है।", [('gap@.3,.6+', ''), ('hook@.5,.4+', ''), ('air@.4,.6+', '')], 'mystery', False),
 ("तो राज़ क्या है? ऊपर, पत्थर की मोटी बीमें, एक खंभे से दूसरे तक जाती हैं।", [('beams', ''), ('beams+', ''), ('roof', 'glow')], 'mystery', True),
 ("शायद छत का वज़न, बाकी खंभों पर बँटा हुआ है।", [('hall+', ''), ('roof+', '')], 'mystery', False),
 ("पर ये जानबूझकर बनाया गया, या बाद में हुआ? ये आज भी, पक्का नहीं पता।", [('beams@.4,.3+', ''), ('hook@.4,.8+', 'glow')], 'mystery', False),
 ("इन्हीं खंभों पर, देवता ढोल और वीणा बजा रहे हैं। और अप्सरा रंभा, नाच रही है।", [('music', 'glow'), ('dancer', 'glow'), ('dancer+', '')], 'warm', False),
 ("और छत पर है, वीरभद्र का विशाल चित्र। करीब चौबीस फ़ुट लंबा।", [('mural', ''), ('mural+', '')], 'rise', False),
 ("मान्यता है, रावण से लड़कर, जटायु इसी जगह गिरे थे।", [('bird', ''), ('bird+', '')], 'sad', True),
 ("श्री राम ने उनसे कहा, ले पक्षी। यानी, उठो पक्षी। और यही नाम पड़ गया, लेपाक्षी।", [('rama', 'glow'), ('rama+', 'glow'), ('bird@.5,.3+', '')], 'sad', False),
 ("मंदिर के पास, सात फन वाला नाग, शिवलिंग की रक्षा करता है। एक ही चट्टान से तराशा हुआ।", [('naga', ''), ('naga+', ''), ('naga@.5,.3+', '')], 'rise', False),
 ("और बाहर बैठा विशाल नंदी, इसी नाग की ओर देख रहा है।", [('nandi', ''), ('nandi+', '')], 'rise', False),
 ("पर इस मंदिर की एक दीवार पर, लाल निशान हैं। कहते हैं, वो किसी की आँखों के हैं।", [('wall', 'flash'), ('wall+', ''), ('wall@.5,.4+', '')], 'threat', True),
 ("वो आँखें किसकी हो सकती हैं? आपका अंदाज़ा क्या है?", [('wall@.4,.3+', '')], 'end', False),
]
