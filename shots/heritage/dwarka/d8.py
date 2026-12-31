"""द्वारका के रहस्य: कृष्ण का आख़िरी दिन (भालका तीर्थ, शिकारी जरा). Same LINES/P format as d4.py. Answers the piece of iron left open at the end of d2.py.
Sources: Mahabharata, Mausala Parva 1-4 (tr. K. M. Ganguli, first edition scans on Wikisource); Bhagavata Purana 11.1, 11.30, 11.31 (tr. BBT); Vishnu Purana 5.37 (tr. Wilson);
Shree Somnath Trust (somnath.org), Bhakti Bharat, Wikipedia (Bhalka) and Gujarat Tourism (search extract) for the places today.
Told as scripture or belief ('महाभारत में लिखा है', 'भागवत पुराण में', 'माना जाता है', 'मान्यता है'): everything. Spoken words are short paraphrases of the translations.
Where the texts differ: Krishna sits under a peepal with his left foot on his thigh in the Bhagavata (told here), lies down in yoga in the Mahabharata; the fish and the arrow tip made of the last piece of iron
are in the Bhagavata and Vishnu Purana, not in the Mausala Parva; the white serpent is in the Mahabharata and Vishnu Purana.
Left out because disputed or not in these texts: the date 3102 BCE, his age, Jara as the reborn Bali, the name Bhalka from 'arrow', the peepal at the temple being the same tree, the soles as his only weak spot
(a translator's footnote), bathing at the Triveni, an exact distance (sources say 4 or 5 km), the cremation, Arjuna's journey and the sinking in detail (d3).
The wave over the city is the finished picture d3/wave.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the last day of Krishna (line 1); question = how did the arrow hit him, what is its secret (0, 4); head fake = it was no deer (14), and the hunter is forgiven (17); re-hooks = lines 4, 8, 14, 18."""
from cast_d import KRISHNA
EP, TITLE, NEXT = 'कहानी 8', 'द्वारका के रहस्य', 'अगली कहानी: नई कहानियाँ'
HOOK = 'कृष्ण का\\Nआख़िरी दिन'
CARDS = {}
KEYS = {'शिकारी', 'तीर', 'कृष्ण', 'मछली', 'टुकड़ा', 'राज़', 'श्रीकृष्ण', 'माफ़', 'जरा', 'श्राप', 'मूसल', 'हिरण'}
TITLES = [('टुकड़ा', 'एक टुकड़ा बच गया', 'slide'), ('लगा', 'हिरण?', 'slide'), ('भगवान', 'हिरण नहीं, भगवान', 'punch'), ('राज़', 'तीर का राज़', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'श्राप सच हुआ या संयोग?|कमेंट में बताइए'
TARGET = 105
JARA = "adult indian forest hunter, dark brown skin, black beard, long tied black hair, cloth headband, bare chest, short brown dhoti"
BALA = "balarama, adult indian man, fair skin, strong, black hair, golden crown, blue dhoti, bare chest"
SAGE = "old indian sage, adult man, brown skin, long white beard, white hair in a top knot, saffron robe, rudraksha beads"
P = {
 'hook':    (f"solo, {KRISHNA}, waist-up, his head near the top of the picture, calm sad eyes looking at the viewer, dark forest behind, one golden ray of light, soft shadow at the bottom, full frame picture", 5801),
 'arrow':   ("close-up of a single straight thin wooden arrow flying through the air, sharp dark iron arrowhead in front, white feathers at the back, dark green forest blurred behind, motion lines, side view, no humans", 5842),
 'shore':   ("a wide empty sea shore at sunset, tall reeds, calm waves, orange sky, no humans", 5803),
 'fallen':  ("golden crowns, armlets and broken reeds lying on the wet sand of a sea shore, dusk, silent, no humans", 5805),
 'gandhari': ("solo, queen gandhari, old indian woman, brown skin, long grey hair, plain white saree over her head, a black cloth tied over her eyes, one hand raised, dark red sky", 5806),
 'sage':    (f"solo, {SAGE}, close-up face, angry eyes, orange glow, dark background", 5807),
 'pestle':  ("one heavy thick dark iron rod standing upright on a stone floor, glowing dull red, smoke around it, no humans", 5808),
 'piece':   ("one small sharp piece of dark iron sinking in deep blue sea water, bubbles, sun rays from above, close-up, no humans", 5809),
 'bala':    (f"solo, {BALA}, sitting cross-legged in meditation under a big tree beside the sea, eyes closed, peaceful, evening", 5810),
 'serpent': ("a gigantic white cobra snake with many hooded heads like shesha naga, shining white scales, rising from sea waves at dusk, calm and majestic, soft moonlight, no humans", 5851),
 'alone':   (f"solo, {KRISHNA}, seen from behind, walking alone into a quiet green forest, evening light through the trees", 5812),
 'tree':    (f"solo, {KRISHNA}, sitting under a large peepal tree, legs crossed, one foot resting on his thigh, eyes closed, peaceful, golden evening light", 5813),
 'calm':    (f"solo, {KRISHNA}, extreme close-up face, eyes closed, peaceful, golden light, leaves behind", 5814),
 'jara':    (f"solo, {JARA}, walking quietly through a dark green forest with a wooden bow in his hand, watchful eyes", 5815),
 'leaves':  ("something small and reddish seen through a gap between dark green leaves, blurred, mysterious, evening light, close-up, no humans", 5816),
 'deer':    ("one brown spotted deer standing between forest trees at dusk, looking at the viewer, soft light, no humans", 5817),
 'draw':    (f"solo, {JARA}, side view, drawing a wooden bow, half hidden behind leaves, focused eyes, evening forest", 5818),
 'shock':   ("solo, adult indian forest hunter, brown skin, black beard, long tied black hair, cloth headband, brown cloth over one shoulder, close-up face, frightened regretful eyes full of tears, hand over his mouth, golden light on his face, dark forest", 5859),
 'beg':     (f"solo, {JARA}, kneeling on the forest floor with folded hands, head bowed, tears, golden light falling on him from above", 5820),
 'bless':   (f"solo, {KRISHNA}, one open palm raised in blessing, gentle forgiving smile, peepal leaves behind, golden light, waist-up", 5821),
 'net':     ("two adult indian fishermen with black moustaches, white turbans and dhotis, pulling a fishing net with one big silver fish onto a wooden boat, morning sea", 5822),
 'forge':   (f"solo, {JARA}, sitting by a small fire at night, tying a dark iron tip to a wooden arrow, close view", 5823),
 'light':   ("a pillar of golden light rising from a peepal tree into the evening sky, one peacock feather floating in the air, no humans", 5824),
 'sky':     ("the whole evening sky filled with golden light above dark forest treetops, glowing clouds, faint shining figures among the clouds, wide shot", 5825),
 'temple':  ("a carved sandstone indian temple with a tall shikhara and a saffron flag, green peepal and banyan trees around it, present day, sunny, pilgrims walking", 5827),
 'idol':    ("inside a hindu temple shrine, a white marble statue of lord krishna, male, flat chest, peacock feather crown, yellow cloth dhoti, sitting leaning back under a carved stone tree with one foot on his knee, marigold garlands, warm lamp light, front view", 5868),
 'river':   ("a quiet river bank with stone steps, a small white marble temple pavilion, burning clay lamps and flowers at sunset, no humans", 5829),
}
LINES = [
 ("भगवान कृष्ण को, एक शिकारी का तीर कैसे लगा? और उस तीर में, कौन सा राज़ था?", [('hook', 'glow'), ('arrow', 'speed'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("ये श्रीकृष्ण के आख़िरी दिन की कथा है, महाभारत युद्ध के छत्तीस साल बाद। जगह थी प्रभास, आज के सोमनाथ के पास।", [('shore', ''), ('shore+', ''), ('shore@.5,.35+', '')], 'mystery', False),
 ("उस दिन समुद्र किनारे, श्रीकृष्ण का कुल, यादव, आपस में लड़कर, लगभग मिट गया था।", [('fallen', 'hush'), ('fallen+', '')], 'sad', True),
 ("ये दो श्रापों का असर था। एक गांधारी का, और दूसरा ऋषियों का, कि लोहे का एक मूसल, इस कुल को मिटा देगा।", [('gandhari', 'flash'), ('gandhari+', ''), ('pestle', 'glow'), ('pestle+', '')], 'threat', False),
 ("मूसल को पीसकर, समुद्र में फेंक दिया गया। पर एक टुकड़ा बच गया। इसे याद रखिए।", [('piece', ''), ('piece+', 'glow')], 'mystery', False),
 ("लड़ाई के बाद, श्रीकृष्ण के बड़े भाई बलराम, ध्यान में बैठ गए।", [('bala', ''), ('bala+', 'glow')], 'sad', False),
 ("महाभारत में लिखा है, उनके भीतर से, एक विशाल सफ़ेद नाग निकला, और समुद्र में चला गया।", [('bala@.5,.3+', 'glow'), ('serpent', 'glow'), ('serpent@.5,.12+', '')], 'mystery', True),
 ("बलराम को, शेषनाग का अवतार माना जाता है। वो अपने धाम लौट गए।", [('serpent@.5,.2', ''), ('shore@.5,.4', 'hush')], 'sad', False),
 ("श्रीकृष्ण समझ गए, अब उनके जाने का समय भी आ गया है। पर कैसे?", [('hook+', ''), ('alone', '')], 'sad', False),
 ("भागवत पुराण में है, वो चुपचाप, एक पीपल के नीचे जा बैठे।", [('alone+', ''), ('tree', 'glow')], 'mystery', False),
 ("एक पैर, दूसरी जाँघ पर रखा। उनका तलवा, कमल जैसा लाल था।", [('tree+', ''), ('calm', 'glow')], 'mystery', False),
 ("उसी जंगल में, एक शिकारी हिरण ढूँढ रहा था। उसका नाम था, जरा।", [('jara', ''), ('jara+', '')], 'tense', False),
 ("पत्तों के बीच, उसे कुछ लाल सा दिखा। उसे लगा, हिरण है।", [('leaves', ''), ('deer', '')], 'tense', False),
 ("उसने धनुष खींचा। तीर चला, और श्रीकृष्ण के पैर में जा लगा।", [('draw', ''), ('arrow+', 'speed'), ('light@.5,.6', 'flash')], 'threat', True),
 ("जरा पास आया, तो काँप उठा। वहाँ हिरण नहीं, स्वयं भगवान थे।", [('shock', 'flash'), ('shock+', '')], 'tense', False),
 ("वो पैरों में गिर पड़ा। बोला, मुझसे अनजाने में, पाप हो गया।", [('beg', ''), ('beg+', '')], 'sad', False),
 ("पर श्रीकृष्ण ने कहा, डरो मत। जो हुआ, मेरी ही इच्छा से हुआ।", [('bless', 'glow'), ('bless+', 'glow')], 'warm', True),
 ("और अपने शिकारी को ही, उन्होंने स्वर्ग भेज दिया।", [('beg@.5,.35+', 'glow'), ('sky@.5,.4', 'glow')], 'warm', False),
 ("अब सुनिए, तीर का राज़। लोहे का वो बचा हुआ टुकड़ा, एक मछली निगल गई थी।", [('arrow@.5,.5', ''), ('piece@.5,.5+', ''), ('net', '')], 'mystery', True),
 ("मछली जाल में फँसी, और उसके पेट का लोहा, जरा को मिला। उसी से बनी, इस तीर की नोक।", [('net+', ''), ('forge', 'glow'), ('forge+', 'glow')], 'mystery', False),
 ("यानी ऋषियों के श्राप का आख़िरी टुकड़ा, यहाँ पहुँचा था।", [('sage+', ''), ('arrow@.5,.4+', 'flash')], 'mystery', False),
 ("महाभारत कहती है, श्रीकृष्ण ऊपर उठे, और पूरा आसमान, रोशनी से भर गया।", [('light', 'glow'), ('sky', 'glow')], 'rise', True),
 ("मान्यता है, इसी के साथ, द्वापर युग ख़त्म हुआ, और कलियुग शुरू। द्वारका भी, समुद्र में समा गई।", [('sky+', ''), ('d3/wave', 'dust'), ('d3/wave+', 'dust')], 'threat', False),
 ("आज वेरावल में, सोमनाथ के पास, भालका तीर्थ है। माना जाता है, तीर यहीं लगा था।", [('temple', ''), ('temple+', ''), ('temple@.5,.3+', '')], 'history', False),
 ("मंदिर में, श्रीकृष्ण लेटे हुए हैं, और पास में जरा, माफ़ी माँग रहा है।", [('idol', 'glow'), ('idol@.1,.62+', '')], 'warm', False),
 ("कुछ दूर, नदी किनारे देहोत्सर्ग तीर्थ है। मान्यता है, वो यहीं से अपने धाम गए।", [('river', 'glow'), ('river+', '')], 'warm', False),
 ("जिसने तीर मारा, श्रीकृष्ण ने उसे भी माफ़ कर दिया। क्या आप कर पाते? कमेंट में बताइए।", [('bless@.5,.3+', 'glow'), ('calm+', 'glow'), ('hook', 'glow')], 'end', False),
]
