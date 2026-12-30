"""कोणार्क भाग 2."""
from cast_k import BISHU, BOY, KING, TEMPLE, SITE
EP, TITLE, NEXT = 'भाग 2', 'कोणार्क का रहस्य', 'नाम लिखिए: धर्मपद'
HOOK = 'आधी रात\\Nआख़िरी पत्थर'
CARDS = {}
CTA = 'ये कहानी शेयर ज़रूर करें'
SEEDS = {2: 2, 18: 2}
P = {
 'climb':   (f"solo, {BOY}, climbing up the steep carved wall of a gigantic dark stone temple tower at midnight, full moon behind, wind, dangerous height", 1201),
 'child':   (f"solo, {BOY}, 7 years old, playing with small stones and old iron chisels in front of a village hut, warm afternoon light", 1202),
 'study':   (f"solo, {BOY}, kneeling on top of a temple tower at night, touching the stone joint with his hand, thinking hard, moonlight, oil lamp", 1203),
 'joint':   ("close-up of a huge stone joint at the top of a temple tower with iron clamps and a carved slot, moonlight, oil lamp light, no humans", 1204),
 'fit':     (f"solo, {BOY}, pushing a giant round stone into place with a wooden lever on top of a temple tower at night, straining, sparks of dust, moon", 1205),
 'done':    (f"{TEMPLE}, completed with a round crown stone at the very top, first light of dawn, glowing, majestic, no humans", 1206),
 'joy':     (f"many indian workers cheering and dancing with raised hands at dawn, behind them {TEMPLE}, joy, no dome", 1231),
 'whisper': ("group of worried indian workers whispering to each other in the shadows at dawn, suspicious glances", 1208),
 'worry':   ("close-up of an old indian worker with grey beard, afraid, whispering, dawn light", 1209),
 'eyes':    (f"solo, {BOY}, extreme close-up of his eyes, sad and quiet, dawn light, tears forming", 1210),
 'father':  (f"solo, {BISHU}, smiling proudly with tears in his eyes, dawn light, upper body", 1211),
 'top':     (f"solo, {BOY}, standing alone on the very top of a gigantic temple tower at dawn, seen from behind, the endless sea in front, wind, orange sky", 1212),
 'leap':    (f"solo, {BOY}, jumping off the top of a giant temple toward the sea at sunrise, arms open, silhouette against the sun, dramatic", 1213),
 'scream':  (f"solo, {BISHU}, on his knees on the beach at dawn, screaming in grief toward the sea, arms reaching out", 1214),
 'home':    ("indian workers returning to their village at sunset, children running to hug their fathers, warm golden light, thatched huts", 1232),
 'empty':   ("empty dark stone sanctum inside an ancient temple, an empty stone pedestal with no idol, a beam of light from above, dust, no humans", 1216),
 'magnet':  ("giant glowing magnetic crown stone on top of a dark temple tower at night, blue magnetic waves spreading over the sea, no humans", 1217),
 'ships':   ("old wooden sailing ships on a stormy sea at night, a ship compass needle spinning wildly, a dark temple tower on the shore far away", 1218),
 'pagoda':  ("dark silhouette of a huge black temple on the coast seen from a sailing ship deck, sailors pointing, misty sea, dusk", 1219),
 'fall':    ("the top tower of an ancient stone temple collapsing, huge stones falling, dust cloud, dramatic, no humans", 1220),
 'sand':    ("british colonial engineers in white uniforms and pith helmets supervising indian workers pouring sand into an ancient stone temple hall, 1900s, sepia tones", 1221),
 'ruin':    ("the real konark sun temple ruins today, the big square stone hall with a pyramid roof, carved walls, clear blue sky, tourists small in the distance", 1222),
 'wheel2':  ("giant carved stone chariot wheel of the konark sun temple at golden sunset, the shadow of a spoke falling across the wheel like a sundial, no humans", 1223),
 'sil':     (f"silhouette of a 12 years old indian boy standing in front of a giant rising sun above a dark stone temple tower, sea, golden light", 1224),
}
LINES = [
 ("बारह सौ उस्ताद हार चुके थे। और फिर, आधी रात को… एक बच्चा मंदिर की चोटी पर चढ़ा।", [('climb', 'flash')], 'hook', True),
 ("धर्मपद पत्थरों के बीच पला था। पिता के पुराने औज़ार, माँ ने बारह साल संभाल कर रखे थे।", [('child', 'dust')], 'warm', False),
 ("ऊपर पहुँचकर उसने देखा… ग़लती पत्थर में नहीं थी। ग़लती उसके नीचे की जोड़ में थी।", [('study', ''), ('joint', 'glow')], 'night', False),
 ("लोहे के कड़े। सही जगह। और पूरी ताक़त…", [('fit', 'shake')], 'rise', False),
 ("कलश अपनी जगह पर बैठ गया!", [('done', 'flash')], 'rise', True),
 ("सुबह से पहले, सूर्य मंदिर पूरा था। कारीगर ख़ुशी से नाचने लगे।", [('joy', 'sparkle')], 'rise', False),
 ("पर फिर, खुसर-फुसर शुरू हुई।", [('whisper', '')], 'tense', False),
 ("अगर राजा को पता चला, कि बारह सौ उस्तादों का काम एक बच्चे ने किया… तो हमारी इज़्ज़त जाएगी, और सज़ा फिर भी मिलेगी।", [('worry+', '')], 'tense', False),
 ("धर्मपद ने सब सुन लिया। उसने अपने पिता का चेहरा देखा… वो चेहरा, जो उसने कल पहली बार देखा था।", [('eyes+', ''), ('father', '')], 'sad', False),
 ("सूरज उगने वाला था। धर्मपद मंदिर की चोटी पर खड़ा हुआ…", [('top', 'dust')], 'sad', False),
 ("और समुद्र में कूद गया।", [('leap', 'flash')], 'sad', True),
 ("ताकि किसी को कुछ पता न चले। ताकि बारह सौ पिता, अपने बच्चों के पास लौट सकें।", [('scream', ''), ('home', '')], 'sad', False),
 ("कहते हैं, इस दुख के बाद इस मंदिर में कभी पूजा नहीं हुई।", [('empty', 'dust')], 'mystery', False),
 ("एक और किंवदंती कहती है, शिखर पर एक विशाल चुंबक था। इतना ताक़तवर, कि समुद्र में गुज़रते जहाज़ों के कंपास घूम जाते थे।", [('magnet', 'glow'), ('ships', 'rain')], 'mystery', False),
 ("नाविक इसे ब्लैक पगोडा कहने लगे। और कहते हैं, जब वो चुंबक निकाला गया… तो मंदिर का शिखर गिर गया।", [('pagoda', ''), ('fall', 'shake')], 'mystery', True),
 ("उन्नीस सौ तीन में, अंग्रेज़ों ने बचे हुए हिस्से को गिरने से बचाने के लिए, उसमें रेत भरकर बंद कर दिया। वो रेत सौ साल से ज़्यादा अंदर रही।", [('sand', ''), ('ruin', '')], 'history', False),
 ("आज ये यूनेस्को विश्व धरोहर है। इसका पहिया दस रुपये के नोट पर छपा है। और आज भी ये पहिये, धूप से सही समय बताते हैं।", [('wheel2', 'dust')], 'history', False),
 ("पर उस बच्चे का नाम… बहुत कम लोग जानते हैं। धर्मपद।", [('sil', 'glow')], 'end', False),
 ("ये नाम कमेंट में लिखिए… ताकि ये कहानी कभी ना मरे।", [('sil+', 'sparkle')], 'end', False),
]
