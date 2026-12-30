"""अनसुने योद्धा: पावनखिंड, भाग 1. LINES = (text, [(picture, fx)], mood, hit)."""
from cast_p import SHIVAJI, BAJI, SHIVA, ENEMY, MAVLE, FORT, PASS
EP, TITLE, NEXT = 'भाग 1', 'अनसुने योद्धा: पावनखिंड', 'भाग 2: तीन तोपें'
HOOK = 'तीन सौ योद्धा\\Nहज़ारों दुश्मन'
CARDS = {}
CTA = 'आगे क्या हुआ? अभी फ़ॉलो करें'
P = {
 'hook':    (f"solo, {BAJI}, standing alone in a narrow mountain pass in heavy rain, holding two swords, hundreds of enemy torches coming toward him in the dark, low angle, epic", 4101),
 'two':     (f"night in heavy rain, lightning, a closed wooden palanquin carried on long poles on the shoulders of four bearers, no wheels, a maratha warrior with a sword walking beside it as a guard, silhouettes", 4132),
 'fort':    (f"{FORT}, wide shot, dark storm clouds, rain, no humans", 4103),
 'siege':   (f"thousands of {ENEMY} camped around the foot of a hill fort with tents and cannons in the monsoon rain, campfires, wide shot", 4104),
 'jauhar':  ("adilshahi general siddi jauhar, 50 years old, dark skin, grey beard, green and gold turban, armour, smiling cruelly in a war tent, lamp light", 4105),
 'trapped': (f"solo, {SHIVAJI}, standing on a fort wall in the rain looking down at the enemy camp, worried but calm, night", 4106),
 'food':    ("empty grain storeroom inside a stone fort, few sacks left, rain dripping from the roof, tired soldiers sitting, gloomy", 4107),
 'plan':    (f"two men facing each other across a wooden table with a map and an oil lamp, left: {SHIVAJI}, right: {BAJI}, inside a stone room, rain outside, secret meeting, no other people", 4138),
 'shiva':   (f"solo, {SHIVA}, kneeling and bowing in front of a king in a lamp lit stone room, humble but brave", 4109),
 'same':    (f"two men standing side by side who look almost the same, both with pointed black beards, one in a royal saffron turban and white robe, one in plain clothes, lamp light, surprised soldiers around", 4110),
 'dress':   (f"solo, {SHIVA}, putting on a royal saffron turban with pearls, a white robe, looking into a bronze mirror, lamp light, serious face", 4111),
 'smile':   (f"solo, {SHIVA}, wearing a royal saffron turban, close-up face, gentle smile with tears, lamp light", 4112),
 'night':   ("a secret small fort gate opening at midnight in heavy rain, lightning, maratha soldiers slipping out quietly with two palanquins, no faces", 4113),
 'run':     (f"{MAVLE} running barefoot through a muddy forest path in heavy rain at night carrying a palanquin, lightning, fast motion", 4114),
 'caught':  (f"{ENEMY} surrounding a palanquin with torches in the rain, pulling out a man in a royal saffron turban, night", 4115),
 'tent':    (f"{SHIVA} in a royal saffron turban standing proudly with hands tied in front of an angry general in a war tent, lamp light", 4116),
 'end':     ("an empty royal saffron turban with pearl strings lying on wet mud in the rain at dawn, sad, no humans", 4117),
 'chase':   (f"hundreds of {ENEMY} on horses and foot chasing through rain and mud at dawn, angry general pointing ahead, epic", 4118),
 'close':   (f"{SHIVAJI} and tired {MAVLE} looking back at enemy torches far behind them on a rainy mountain road at dawn", 4119),
 'pass':    (f"{PASS}, at dawn, no humans", 4120),
 'vow':     (f"solo, {BAJI}, close-up face, rain running down, fierce eyes, determined, dark storm background", 4121),
}
LINES = [
 ("तीन सौ मावले। सामने हज़ारों दुश्मन। और एक वादा… जब तक तोप की आवाज़ नहीं आती, कोई आगे नहीं जाएगा।", [('hook', 'rain')], 'hook', True),
 ("ये कहानी है दो ऐसे योद्धाओं की, जिनके नाम बहुत कम लोग जानते हैं।", [('two', 'rain')], 'mystery', False),
 ("सन सोलह सौ साठ। पन्हाला का क़िला। अंदर थे छत्रपति शिवाजी महाराज।", [('fort', 'rain')], 'history', False),
 ("और बाहर, बीजापुर के सेनापति सिद्दी जौहर की विशाल फ़ौज। चारों तरफ़ से घेरा।", [('siege', 'rain'), ('jauhar', '')], 'threat', True),
 ("महीनों बीत गए। बारिश थी, भूख थी, और निकलने का कोई रास्ता नहीं।", [('trapped', 'rain'), ('food', '')], 'sad', False),
 ("तब एक योजना बनी। रात के अंधेरे में, महाराज विशालगढ़ निकलेंगे। साठ किलोमीटर दूर।", [('plan', '')], 'tense', False),
 ("पर दुश्मन को धोखा देने के लिए, एक और शिवाजी चाहिए था।", [('same', 'flash')], 'tense', True),
 ("तब आगे आया, शिवा काशिद। एक नाई। जिसका चेहरा, महाराज से बहुत मिलता था।", [('shiva', ''), ('same+', '')], 'warm', False),
 ("शिवा जानता था, पकड़ा गया तो बचेगा नहीं। फिर भी उसने महाराज के कपड़े पहन लिए।", [('dress', ''), ('smile+', 'glow')], 'sad', False),
 ("आधी रात। मूसलाधार बारिश। क़िले से दो पालकियाँ निकलीं।", [('night', 'rain')], 'night', False),
 ("एक में थे असली महाराज, और छह सौ मावले, जो जंगल के रास्ते दौड़ पड़े।", [('run', 'rain')], 'tense', False),
 ("दूसरी में शिवा काशिद। जानबूझकर, दुश्मन के रास्ते में।", [('caught', 'rain')], 'threat', True),
 ("दुश्मन ने पालकी घेर ली। उन्हें लगा, शिवाजी पकड़े गए।", [('tent', '')], 'tense', False),
 ("जब सच सामने आया, शिवा काशिद को मार दिया गया। पर तब तक, महाराज बहुत आगे निकल चुके थे।", [('end', 'rain')], 'sad', True),
 ("ग़ुस्से में सिद्दी मसूद, हज़ारों सैनिकों के साथ पीछा करने निकला।", [('chase', 'rain')], 'threat', False),
 ("सुबह होने लगी। विशालगढ़ अभी भी दूर था। और दुश्मन, क़रीब आ रहा था।", [('close', 'rain')], 'tense', False),
 ("सामने एक तंग घाटी थी। घोड़खिंड।", [('pass', 'rain')], 'tense', False),
 ("तब बाजी प्रभु देशपांडे ने कहा… महाराज, आप आगे जाइए। ये घाटी मैं रोकूँगा।", [('plan+', '')], 'rise', False),
 ("जब तक विशालगढ़ से तीन तोपों की आवाज़ नहीं आती… बाजी नहीं गिरेगा।", [('vow+', 'flash')], 'rise', True),
]
