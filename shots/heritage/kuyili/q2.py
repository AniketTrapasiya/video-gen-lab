"""अनसुने योद्धा: कुयिली, भाग 2."""
from cast_q import KUYILI, QUEEN, UDAIYAL, REDCOATS, FORT
EP, TITLE, NEXT = 'भाग 2', 'अनसुने योद्धा: कुयिली', 'कमेंट करें: जय कुयिली'
HOOK = 'फूलों की टोकरी\\Nउसमें तलवारें'
CARDS = {}
CTA = 'ये कहानी शेयर ज़रूर करें'
P = {
 'hook':    ("close-up of a woven basket full of jasmine and marigold flowers, the shining steel blade of a sword hidden underneath, lamp light, dramatic", 3201),
 'festival':(f"vijayadashami festival inside {FORT}, oil lamps, flower garlands, crowds of tamil women in colourful sarees carrying flower baskets to the temple", 3202),
 'enter':   (f"tamil women in sarees carrying flower baskets walking through a big fort gate past {REDCOATS} guards who are not paying attention, morning", 3203),
 'kuyili':  (f"solo, {KUYILI}, wearing a plain devotee saree with a flower basket, walking with eyes looking sideways, sharp and alert, temple courtyard", 3204),
 'signal':  (f"solo, {QUEEN}, raising her hand as a signal outside the fort walls, army behind her, dawn, fierce", 3205),
 'fight':   (f"solo, {QUEEN}, two swords clashing with a british soldier in a red coat in a stone temple courtyard, yellow flower petals flying in the air, dynamic action, sparks, no gore", 3306),
 'door':    (f"solo, {KUYILI}, seen from behind, looking at a heavy wooden door of a gunpowder storehouse guarded by two redcoat soldiers, chaos around", 3207),
 'ghee':    (f"solo, {KUYILI}, holding a big brass pot of temple ghee, oil lamps all around, determined face, glowing light", 3208),
 'lamp':    ("close-up of a womans hand lifting a small burning clay oil lamp, flame bright, dark background, dramatic", 3209),
 'run':     ("solo, 1girl, adult woman warrior seen from behind, long braid, running toward an open wooden door, orange fire glowing around her, sparks, dark stone corridor, full body, dramatic, no gore", 3310),
 'boom':    ("a huge gunpowder explosion inside a stone fort, giant fireball and smoke rising into the sky, debris flying, night turning orange, no humans", 3211),
 'flee':    (f"{REDCOATS} running away in panic through smoke, muskets dropped, fort courtyard, fire behind", 3212),
 'victory': (f"solo, {QUEEN}, riding a white horse through the fort gate in triumph, sword raised, people cheering, golden morning", 3213),
 'throne':  (f"solo, {QUEEN}, sitting on a royal throne in a stone palace hall, calm and strong, oil lamps, low angle", 3214),
 'veeram':  (f"solo, {QUEEN}, standing tall in front of the sunrise, wind in her saree, heroic portrait, upper body", 3215),
 'ash':     ("a burnt broken stone storehouse at dawn, smoke rising, ashes, a single burnt sword on the ground, sad quiet, no humans", 3216),
 'spirit':  (f"solo, {KUYILI}, standing on top of a stone fort wall at sunrise, eyes closed, peaceful smile, golden light rays behind her, golden sparkles, upper body", 3317),
 'banner':  ("tamil women warriors marching proudly with saffron banners on poles, plain cloth flags, golden afternoon, palm trees", 3218),
 'song':    ("old tamil village folk singers singing at night around a fire, children listening, drum and cymbals, warm light", 3219),
 'three':   ("3girls, three indian women standing side by side, center woman in a red saree with a sword, left woman in a dark green saree, right woman in a brown saree with a wooden staff, golden sunset, stone fort far behind, heroic", 3320),
}
LINES = [
 ("एक त्योहार। फूलों की टोकरियाँ। और उन फूलों के नीचे… तलवारें।", [('hook', 'flash')], 'hook', True),
 ("सत्रह सौ अस्सी, विजयादशमी का दिन। उस दिन औरतें, क़िले के राजराजेश्वरी मंदिर में पूजा करने जा सकती थीं।", [('festival', 'sparkle')], 'warm', False),
 ("उदैयाल फ़ौज की औरतें, भक्तों के भेस में क़िले के अंदर पहुँच गईं। सबसे आगे थी, कुयिली।", [('enter', 'dust'), ('kuyili', '')], 'tense', False),
 ("बाहर रानी ने इशारा किया… और मंदिर के अंदर, जंग शुरू हो गई!", [('signal', ''), ('fight', 'flash')], 'threat', True),
 ("पर कुयिली की नज़र कहीं और थी। बारूदख़ाने पर।", [('door', '')], 'tense', False),
 ("उसने मंदिर के दीयों का सारा घी, अपने ऊपर उड़ेल लिया।", [('ghee', 'glow')], 'night', False),
 ("फिर एक जलता हुआ दीया उठाया…", [('lamp', 'glow')], 'night', True),
 ("और आग की लपटों में लिपटी, सीधे बारूदख़ाने में कूद गई।", [('run', 'flash')], 'threat', True),
 ("एक ज़ोरदार धमाका! अंग्रेज़ों का सारा बारूद, एक पल में राख।", [('boom', 'shake'), ('flee', '')], 'threat', True),
 ("बिना हथियारों के अंग्रेज़ टिक नहीं पाए। आठ साल बाद, रानी वेलु नाचियार ने अपना शिवगंगा वापस जीत लिया।", [('victory', 'sparkle')], 'rise', False),
 ("वो भारत की पहली रानी बनीं, जिन्होंने अंग्रेज़ों को युद्ध में हराया। झाँसी की रानी से भी सतहत्तर साल पहले।", [('throne', ''), ('veeram', 'glow')], 'rise', False),
 ("तमिलनाडु में आज भी, उन्हें वीरमंगई कहते हैं। वीर नारी।", [('veeram@.5,.12+', 'sparkle')], 'rise', False),
 ("पर कुयिली? उसका न कोई महल था, न कोई ताज। बस राख… और एक वादा, जो उसने निभाया।", [('ash', 'dust')], 'sad', False),
 ("कहते हैं, वो भारत की आज़ादी की लड़ाई की, पहली आत्मबलिदानी योद्धा थी।", [('spirit', 'sparkle')], 'sad', False),
 ("और उदैयाल? वो चरवाहन लड़की, जिसने मुँह नहीं खोला। उसका नाम, रानी की फ़ौज बनकर ज़िंदा रहा।", [('banner', 'dust')], 'warm', False),
 ("ये कहानी अंग्रेज़ों की किताबों में नहीं मिलती। ये ज़िंदा रही, तमिल लोकगीतों में।", [('song', '')], 'mystery', False),
 ("कुयिली। उदैयाल। वेलु नाचियार।", [('three', 'glow')], 'end', False),
 ("ऐसे अनसुने योद्धाओं की कहानियाँ, हम लाते रहेंगे।", [('three+', 'sparkle')], 'end', False),
 ("अगर आपने ये नाम पहली बार सुना, तो कमेंट में लिखिए… जय कुयिली।", [('spirit+', 'glow')], 'end', False),
]
