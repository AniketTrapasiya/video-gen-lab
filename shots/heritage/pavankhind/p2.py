"""अनसुने योद्धा: पावनखिंड, भाग 2."""
from cast_p import SHIVAJI, BAJI, ENEMY, MAVLE, FORT, PASS
EP, TITLE, NEXT = 'भाग 2', 'अनसुने योद्धा: पावनखिंड', 'कमेंट करें: जय बाजी प्रभु'
HOOK = 'तीन तोपें\\Nएक वादा'
CARDS = {}
CTA = 'ये कहानी शेयर ज़रूर करें'
P = {
 'hook':    (f"solo, {BAJI}, wounded, kneeling on one knee in a muddy mountain pass in the rain, two swords in hands, looking up at the sky, waiting, epic, no blood", 4201),
 'split':   (f"{SHIVAJI} on horseback riding away up a rainy mountain road, looking back with pain in his eyes at warriors staying behind", 4202),
 'line':    (f"{MAVLE} taking positions on rocks and cliffs of a narrow pass in heavy rain, three hundred men, swords ready, wide shot", 4203),
 'come':    (f"waves of {ENEMY} charging into a narrow muddy mountain pass in the rain, war cries, wide shot", 4204),
 'rocks':   (f"{MAVLE} pushing huge boulders off a cliff onto enemy soldiers in a narrow pass below, rain, dramatic high angle", 4205),
 'fight':   (f"solo, {BAJI}, spinning with a sword in each hand fighting many enemies in a narrow muddy pass, rain splashing, dynamic action, no gore", 4206),
 'hours':   (f"{PASS}, many hours of battle, broken spears and shields in the mud, rain, smoke, no close faces", 4207),
 'fall':    (f"maratha warriors falling one by one in a rainy mountain pass, a young warrior catching his falling brother, sad, no blood", 4208),
 'wound':   (f"solo, {BAJI}, badly wounded, breathing hard, leaning on his sword in the rain, still standing, fierce eyes, no blood", 4209),
 'ask':     (f"solo, {BAJI}, close-up face, rain and mud, looking toward the distant mountains, listening, desperate hope", 4210),
 'climb':   (f"{SHIVAJI} and soldiers climbing the steep path to a hill fort gate at evening in the rain, almost there, exhausted", 4211),
 'cannon':  ("three cannons firing from the black stone walls of a hill fort at dusk, big flashes and smoke clouds, rain, booming, no humans", 4212),
 'hear':    (f"solo, {BAJI}, hearing a distant cannon, a small smile on his face, eyes closing, rain, dusk light", 4213),
 'peace':   (f"solo, {BAJI}, lying peacefully on the ground in the rain with his two swords beside him, eyes closed, calm smile, golden dusk light from above, no blood", 4214),
 'king':    (f"solo, {SHIVAJI}, standing on a fort wall at dusk with tears in his eyes, hand on his heart, rain stopping, sad", 4215),
 'pavan':   (f"{PASS}, after the rain, sunbeams breaking through the clouds into the green pass, peaceful, holy, no humans", 4216),
 'today':   ("green misty mountain pass in the western ghats today, a small stone memorial with saffron flag, trekkers walking in monsoon rain, wide shot", 4217),
 'shiva':   ("an empty royal saffron turban with pearl strings on a stone, a lamp burning beside it, monsoon mist, respectful, no humans", 4218),
 'temple':  (f"two glowing golden silhouettes of maratha warriors standing on a mountain ridge at sunrise above clouds, one with two swords, saffron flag waving, epic", 4219),
}
LINES = [
 ("क्या तीन सौ योद्धा हज़ारों की फ़ौज रोक सकते थे? बाजी प्रभु ने रोकी, तोप की आवाज़ आने तक।", [('hook', 'rain')], 'hook', True),
 ("महाराज आधे मावलों के साथ विशालगढ़ की ओर बढ़े। बाकी तीन सौ, बाजी प्रभु के साथ रुक गए।", [('split', 'rain'), ('line', 'rain')], 'sad', False),
 ("फिर आई सिद्दी मसूद की फ़ौज। हज़ारों सैनिक, एक के बाद एक लहर।", [('come', 'rain')], 'threat', True),
 ("ऊपर से पत्थर गिरे। तंग घाटी में दुश्मन फँसता गया।", [('rocks', 'shake')], 'threat', False),
 ("और सबसे आगे थे बाजी प्रभु। दोनों हाथों में तलवार। दांडपट्टा।", [('fight', 'speed')], 'rise', True),
 ("एक घंटा। दो घंटे। पाँच घंटे। घोड़खिंड नहीं टूटी।", [('hours', 'rain')], 'rise', False),
 ("पर एक-एक करके मावले गिरने लगे। बाजी के भाई फुलाजी भी।", [('fall', 'rain')], 'sad', False),
 ("बाजी प्रभु को कई घाव लगे। पर वो खड़े रहे। बस एक ही बात पूछते रहे… तोप की आवाज़ आई?", [('wound', 'rain'), ('ask', '')], 'sad', False),
 ("उधर, शाम होते-होते, महाराज विशालगढ़ पहुँच गए।", [('climb', 'rain')], 'tense', False),
 ("और फिर… पहाड़ों में गूँजी, तीन तोपों की आवाज़!", [('cannon', 'flash')], 'rise', True),
 ("बाजी प्रभु के चेहरे पर मुस्कान आई। वादा पूरा हो गया था।", [('hear', 'glow')], 'sad', False),
 ("और तब जाकर… वो योद्धा गिरा।", [('peace', 'sparkle')], 'sad', True),
 ("महाराज ने कहा, इस घाटी को बाजी के ख़ून ने पवित्र किया है। आज से इसका नाम होगा… पावनखिंड।", [('king', 'rain'), ('pavan', 'sparkle')], 'rise', False),
 ("आज भी हर साल, हज़ारों लोग बारिश में, पन्हाला से पावनखिंड तक पैदल चलते हैं। उसी रास्ते पर।", [('today', 'rain')], 'history', False),
 ("पर बहुत कम लोग, शिवा काशिद को याद करते हैं। वो नाई, जो महाराज बनकर मरा।", [('shiva', 'glow')], 'sad', False),
 ("एक ने अपना चेहरा दिया। दूसरे ने अपनी आख़िरी साँस।", [('temple', 'glow')], 'end', False),
 ("इन्हीं की वजह से, स्वराज्य का सपना ज़िंदा रहा।", [('temple+', 'sparkle')], 'end', False),
 ("ऐसे अनसुने योद्धाओं की कहानियाँ, हम लाते रहेंगे।", [('pavan+', 'sparkle')], 'end', False),
 ("कमेंट में लिखिए… जय बाजी प्रभु। जय शिवा काशिद।", [('hook+', 'glow')], 'end', False),
]
