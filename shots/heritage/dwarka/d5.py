"""द्वारका के रहस्य: बेट द्वारका और सुदामा के चावल. Same LINES/P format as d4.py.
Sources: Bhagavata Purana 10.80-10.81 (tr. BBT, vedabase); Wikipedia (Bet Dwarka, Sudama, Sudarshan Setu); Incredible India (Beyt Dwarka); Inditales (Beyt Dwarka); press search results on the bridge, 25 Feb 2024.
Told as scripture or belief ('भागवत पुराण की कथा', 'मान्यता है', 'भागवत कहती है'): the whole Sudama story; that the meeting took place on Bet Dwarka (local tradition, the Purana only says Dwarka);
the gift of rice to temple Brahmins in Sudama's memory. Spoken words are short paraphrases of the translation.
The verses call him only 'a certain brahmana'; the name Sudama is from the commentaries and popular tradition (said in the caption). His gift there is four handfuls of flat rice (चिवड़ा); Krishna eats one handful.
Left out because disputed or not in the Purana: the childhood lie about the chickpeas, the wife's name Sushila, Krishna running barefoot, the three handfuls and three worlds, Porbandar as his birthplace,
'bet' = 'gift' as the origin of the name (it also simply means island), the conch-demon Shankhasura, who founded the temple and its age, 'Krishna's own palace', the exact distance and length of the bridge,
the age of the undersea finds (told in d3).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = a hungry family, and the shame of a poor friend at a golden palace (lines 3, 8); question = will Krishna know him, what will he give (8, 15);
head fake = he goes home with nothing, and the hut is gone (19-21); re-hooks = lines 6, 8, 13, 19, 21."""
from cast_d import KRISHNA
EP, TITLE, NEXT = 'कहानी 5', 'द्वारका के रहस्य', 'अगली कहानी: मातंगिनी हाज़रा'
HOOK = 'मुट्ठी भर चावल\\Nसोने का महल'
CARDS = {}
KEYS = {'सुदामा', 'गरीब', 'ख़ाली', 'चिवड़ा', 'मुट्ठी', 'झोपड़ी', 'महल', 'ग़ायब', 'गले', 'मित्र'}
TITLES = [('गरीब', 'राजा और गरीब', 'slide'), ('चिवड़ा', 'चार मुट्ठी चिवड़ा', 'slide'), ('ग़ायब', 'झोपड़ी ग़ायब!', 'punch')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आप होते तो कुछ माँगते?|कमेंट में बताइए'
TARGET = 105
SUDAMA = "sudama, a thin poor adult indian brahmin man, brown skin, short grey beard, shaved head with a small top knot, bare chest with a white sacred thread, torn white dhoti"
WIFE = "adult indian woman, brown skin, thin face, black hair in a bun, faded patched green saree over her head"
RUKMINI = "queen rukmini, adult indian woman, brown skin, long black braid, red and gold silk saree, small gold crown"
P = {
 'hook':    ("solo, a very thin frail old indian brahmin man, narrow bony shoulders, brown skin, short grey beard, shaved head with a small grey top knot, a torn white cotton shawl around his shoulders, close-up, kind gentle face high in the frame, tearful happy eyes, raised eyebrows, holding a small round knotted cloth pouch in both hands at his chest, bright golden palace behind him, soft shadow at the bottom, full frame picture", 5541),
 'ashram':  ("a small forest ashram with thatched huts, two teenage indian boys in yellow dhotis sitting on the grass before an old white-bearded teacher under a big tree, morning light", 5502),
 'wood':    ("two teenage indian boys in yellow dhotis carrying bundles of firewood on their shoulders on a green forest path, seen from behind, dark clouds above", 5503),
 'storm':   ("two teenage indian boys in yellow dhotis walking hand in hand through a dark forest in heavy rain, seen from behind, lightning, wet leaves", 5504),
 'lord':    (f"solo, {KRISHNA}, standing on a golden palace balcony above the sea, morning light, waist-up", 5505),
 'hut':     ("a tiny broken mud hut with a torn thatched roof, a cold clay stove and one empty clay pot in front, dry ground, evening, no humans", 5506),
 'poor':    ("solo, a very thin frail old indian brahmin man, narrow bony shoulders, brown skin, long grey beard, shaved head with a small grey top knot, a torn white cotton shawl around his shoulders, white dhoti, sitting on the ground in front of a mud hut wall, tired but peaceful eyes, evening light", 5547),
 'wife':    (f"solo, {WIFE}, speaking gently, hands folded, inside a dim mud hut, light from a small oil lamp, waist-up", 5508),
 'think':   ("solo, a very thin frail old indian brahmin man, narrow bony shoulders, brown skin, long grey beard, shaved head with a small grey top knot, a torn white cotton shawl around his shoulders, close-up face, thinking, gentle hopeful eyes, looking up at the evening sky, soft light", 5549),
 'ricehands': ("close-up of two brown adult hands holding a handful of white flat rice flakes over a clay bowl, warm lamp light, simple mud hut", 5510),
 'bundle':  ("close-up of a small round pouch of old patched white cloth, tied at the top with a knot, slightly open, white rice flakes spilling out of it on a mud floor, warm lamp light, no humans", 5551),
 'walk':    ("solo, a very thin frail old indian brahmin man, narrow bony shoulders, brown skin, short grey beard, shaved head with a small grey top knot, a torn white cotton shawl around his shoulders, white dhoti, walking on a long dusty village road, leaning on a thin wooden walking stick, a small round cloth pouch in his other hand, hopeful gentle face, hot sun, wide shot", 5552),
 'island':  ("a long low green island in a calm blue sea with small old white temples and palm trees, wooden sailing boats around it, morning, wide shot from above, no humans", 5513),
 'gate':    (f"{SUDAMA}, seen from behind, small, standing before a huge golden palace gate, two tall adult indian guards with moustaches and spears", 5514),
 'rise':    ("solo, lord krishna, adult man, blue skin, kind gentle face, golden crown with a peacock feather, yellow silk dhoti, gold necklaces, standing up from a golden seat, arms opened wide in welcome, warm loving smile, soft happy eyes, golden palace hall, bright light on his face", 5555),
 'hug':     ("two men hugging, lord krishna, adult man, blue skin, kind gentle face, golden crown with a peacock feather, yellow silk dhoti, gold necklaces, embracing a thin old bald man with a grey beard and a torn white shawl, bare head, the old man rests his head on his shoulder, both eyes closed, tears, golden hall", 5556),
 'feet':    ("lord krishna, adult man with dark blue skin, golden crown, yellow dhoti, kneeling on the floor beside a golden bowl of water and a brass jug, humble smile, golden palace hall", 5517),
 'fan':     (f"solo, {RUKMINI}, standing in a golden palace hall, holding a white yak-tail fan, gentle respectful smile, waist-up", 5518),
 'talk':    ("solo, lord krishna, adult man, blue skin, kind gentle face, golden crown with a peacock feather, yellow silk dhoti, gold necklaces, sitting on a cushioned golden seat, gentle closed-mouth smile, soft happy eyes, warm lamp light on his face, night, palace window", 5559),
 'hide':    ("solo, a very thin frail old indian brahmin man, narrow bony shoulders, brown skin, short grey beard, shaved head with a small grey top knot, a torn white cotton shawl around his shoulders, white dhoti, head bowed, shy embarrassed face, eyes lowered, hugging a small round cloth pouch under his shawl, golden palace hall, waist-up", 5560),
 'eat':     (f"solo, {KRISHNA}, close-up, lifting a handful of white rice flakes to his mouth, eyes closed with joy, warm golden light", 5521),
 'stop':    (f"solo, {RUKMINI}, close-up, one hand held out to stop, knowing smile, golden light", 5522),
 'leave':   ("solo, a very thin frail old indian brahmin man, narrow bony shoulders, brown skin, long grey beard, shaved head with a small grey top knot, a torn white cotton shawl around his shoulders, white dhoti, walking away from the city on a country road at sunrise, empty hands, peaceful gentle smile, golden towers far behind him", 5563),
 'palace':  ("a shining golden palace with gardens and a lotus pond standing alone in a small poor village of mud huts, bright sun rays, low angle, no humans", 5524),
 'wife2':   ("solo, adult indian woman, brown skin, black hair, bright green silk saree with gold border, gold necklaces, standing in a golden doorway, happy smile", 5525),
 'temple':  ("pilgrims in colourful indian clothes in the courtyard of an old white flat-roofed indian temple with carved wooden balconies, saffron flags, present day, sunny", 5526),
 'bridge':  ("a long modern white cable-stayed bridge with tall towers over a calm blue sea, leading to a low green island, present day, golden morning, no humans", 5527),
}
LINES = [
 ("एक मुट्ठी चावल ने, सुदामा की क़िस्मत कैसे बदली? जबकि उन्होंने कुछ माँगा ही नहीं।", [('hook', 'glow'), ('ricehands', ''), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("भागवत पुराण की कथा है। कृष्ण और सुदामा, बचपन में एक ही आश्रम में पढ़ते थे।", [('ashram', ''), ('ashram+', ''), ('ashram@.5,.6+', '')], 'warm', False),
 ("एक दिन जंगल में, तेज़ आँधी और बारिश आई। अँधेरे में, दोनों ने एक दूसरे का हाथ पकड़े रखा।", [('wood', ''), ('storm', 'rain'), ('storm+', 'rain')], 'tense', False),
 ("बड़े होकर कृष्ण, सोने की द्वारका के स्वामी बने। और सुदामा इतने गरीब, कि घर में खाने को कुछ नहीं।", [('lord', 'glow'), ('poor', ''), ('hut', 'hush')], 'sad', True),
 ("पत्नी ने कहा, कृष्ण तो आपके मित्र हैं। एक बार उनसे मिल आइए।", [('wife', ''), ('wife+', '')], 'warm', False),
 ("सुदामा धन नहीं चाहते थे। पर मित्र को देखने का, मन बहुत था।", [('think', ''), ('think+', '')], 'warm', False),
 ("पर ख़ाली हाथ कैसे जाएँ? पत्नी पड़ोस से, चार मुट्ठी चिवड़ा माँग लाईं। यानी, चपटा चावल।", [('wife@.5,.3', ''), ('ricehands', ''), ('ricehands+', '')], 'warm', False),
 ("उसे एक फटे कपड़े में बाँधा, और सुदामा द्वारका की ओर चल पड़े।", [('bundle', ''), ('walk', 'dust')], 'rise', False),
 ("रास्ते भर सोचते रहे, क्या मुझे कृष्ण से मिलने देंगे?", [('walk@.5,.2+', 'dust'), ('think@.5,.3', '')], 'tense', False),
 ("मान्यता है, ये मुलाक़ात बेट द्वारका में हुई। गुजरात में, ओखा के पास एक टापू।", [('island', ''), ('island+', 'sparkle'), ('island@.5,.6+', '')], 'mystery', True),
 ("पहरेदारों के बीच से, सुदामा महल में पहुँचे। सामने थे, श्रीकृष्ण।", [('gate', ''), ('gate+', '')], 'tense', False),
 ("कृष्ण तुरंत उठे, और उन्हें गले लगा लिया। उनकी आँखों से, आँसू बह निकले।", [('rise', 'glow'), ('hug', 'glow'), ('hug+', '')], 'warm', True),
 ("फिर उन्होंने अपने हाथों से, सुदामा के थके हुए पैर धोए।", [('feet', ''), ('feet+', 'glow')], 'warm', False),
 ("रानी रुक्मिणी पंखा झलने लगीं। महल के लोग हैरान थे, ये गरीब मेहमान है कौन?", [('fan', ''), ('fan+', ''), ('gate@.5,.6', '')], 'warm', False),
 ("दोनों देर तक बातें करते रहे। वही आश्रम, वही जंगल, वही बारिश।", [('talk', ''), ('storm@.5,.4', 'rain')], 'warm', False),
 ("फिर कृष्ण ने पूछा, मेरे लिए क्या लाए हो?", [('talk+', ''), ('talk@.5,.3+', '')], 'tense', False),
 ("सुदामा ने शर्म से सिर झुका लिया। सोने के महल में, वो चिवड़ा कैसे दिखाते?", [('hide', ''), ('hide+', '')], 'sad', False),
 ("पर कृष्ण ने पोटली खींच ली। और एक मुट्ठी चिवड़ा, बड़े प्यार से खा लिया।", [('bundle+', 'flash'), ('eat', 'glow')], 'rise', True),
 ("दूसरी मुट्ठी उठाई, तो रुक्मिणी ने हाथ रोक लिया। बोलीं, बस, इतना ही बहुत है।", [('eat+', ''), ('stop', ''), ('stop+', 'sparkle')], 'mystery', False),
 ("सुबह सुदामा घर चले। न उन्होंने कुछ माँगा, न कृष्ण ने कुछ बताया। क्या वो ख़ाली हाथ लौट रहे थे?", [('leave', ''), ('leave+', '')], 'mystery', False),
 ("लगा तो यही। फिर भी सुदामा ख़ुश थे। मित्र ने गले जो लगाया था।", [('leave@.5,.35+', ''), ('hug@.5,.3+', 'glow')], 'warm', False),
 ("पर घर पहुँचे, तो झोपड़ी ग़ायब थी। वहाँ जगमगाता महल था। पर पत्नी कहाँ थीं?", [('hook@.5,.3+', 'flash'), ('palace', 'sparkle')], 'rise', True),
 ("अंदर से, गहनों में सजी, उनकी पत्नी बाहर आईं।", [('wife2', 'glow'), ('wife2+', '')], 'rise', False),
 ("अब सुदामा समझे। जो उन्होंने माँगा नहीं, मित्र ने, चुपचाप दे दिया था।", [('palace+', 'glow'), ('lord@.5,.3+', 'glow')], 'rise', True),
 ("भागवत कहती है, महल में भी सुदामा सादगी से रहे, और कृष्ण को कभी नहीं भूले।", [('think@.5,.35+', ''), ('palace@.5,.6+', '')], 'warm', False),
 ("आज बेट द्वारका में, कृष्ण का मंदिर है। सुदामा की याद में, भक्त यहाँ चावल दान करते हैं।", [('temple', ''), ('temple+', ''), ('ricehands@.5,.4', 'glow')], 'warm', False),
 ("पहले यहाँ नाव से जाते थे। दो हज़ार चौबीस में, समुद्र पर पुल भी बन गया।", [('island@.5,.4', ''), ('bridge', 'glow'), ('bridge+', '')], 'history', False),
 ("आपका कौन सा दोस्त, बिना कहे सब समझ जाता है? कमेंट में उसका नाम लिखिए।", [('hug@.5,.3', 'glow'), ('hook', 'glow')], 'end', False),
]
