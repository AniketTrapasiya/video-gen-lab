"""द्वारका के रहस्य 1: सोने की नगरी. LINES = (text, [(picture, fx)], mood, hit)."""
from cast_d import KRISHNA, BALARAMA, YADAVA, DWARKA
EP, TITLE, NEXT = 'कहानी 2', 'द्वारका के रहस्य', 'अगली कहानी: रुक्मिणी का श्राप'
HOOK = 'समुद्र से निकली\\Nसोने की नगरी'
CARDS = {}
TARGET = 105
SEEDS = {19: 4}     # was line 22 before the 25 Dec setup cut
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आप होते तो क्या करते?|कमेंट में बताइए'
P = {
 'hook':    ("a magnificent golden city on a huge rock rising out of the ocean at sunrise, towers and temple spires of gold, waterfalls of sea water pouring off its walls, giant waves parting around it, glowing, epic low angle view, no humans", 5131),
 'krishna': (f"solo, {KRISHNA}, standing on a sea shore at sunset, looking at the ocean, wind in his hair, determined", 5102),
 'siege':   ("a huge ancient army with war elephants and chariots attacking the stone walls of ancient mathura city, dust, arrows in the sky, epic", 5103),
 'grief':   ("ancient indian villagers crying in a burned street of ancient mathura after a battle, smoke, broken carts, sad", 5104),
 'kala':    ("kalayavana, a terrifying giant warrior king in black armour with glowing red eyes, leading a dark army, storm clouds, menacing", 5105),
 'think':   (f"solo, {KRISHNA}, close-up face, thoughtful and serious, hand on chin, oil lamp light at night", 5136),
 'lead':    (f"{KRISHNA}, walking in front with a wooden staff, behind him a long line of indian villagers in turbans and dhotis with bullock carts, desert at dawn, long shadows, epic", 5137),
 'shore':   (f"crowd of {YADAVA} standing at the edge of a vast ocean, big waves crashing, no land ahead, worried faces, wide shot", 5108),
 'pray':    (f"solo, {KRISHNA}, standing in the sea waves with folded hands, praying to the ocean, side view, sunset", 5139),
 'samudra': ("samudra dev, the ocean god, a giant made of blue water with a pearl crown rising from the waves, kind majestic face", 5110),
 'recede':  ("the ocean water pulling back to reveal wet sand and new land, golden sunbeams through clouds, miracle, wide shot, no humans", 5111),
 'vish':    ("vishwakarma, the divine architect, old man with long white beard, golden crown, holding a golden measuring rod and tools, glowing, blueprints of a city", 5112),
 'night':   ("golden palaces rising magically out of the ground in one night under a full moon, sparkles of light, divine construction, no humans", 5113),
 'city':    (f"aerial view of {DWARKA} at sunrise, epic wide shot, no humans", 5114),
 'happy':   (f"happy {YADAVA} in a beautiful golden street with flowers and lamps, children playing, festival mood", 5115),
 'throne':  (f"solo, {KRISHNA}, sitting as a king on a golden throne in a grand palace hall, royal, calm smile", 5116),
 'two':     ("solo, a poor thin adult brahmin man with a grey beard and shaved head, white torn dhoti, bare chest, holding a small cloth bundle in both hands, standing in a golden palace hall, warm light, humble smile", 5147),
 'storm':   (f"dark storm clouds over {DWARKA}, lightning, giant waves rising behind the city walls, ominous, no humans", 5118),
 'sink':    ("giant ocean waves crashing over golden palaces, the golden city sinking into the sea, dramatic, no humans", 5119),
 'ruins':   ("underwater ancient stone walls and broken carved pillars on the sea floor, fish, sun rays from above, a scuba diver with a torch looking at them", 5120),
 'army':    ("solo, a proud ancient indian king with a thick moustache and gold crown standing on a war chariot, endless rows of war elephants, horses and red banners behind him, dust, sunset", 5121),
 'horde':   ("a vast dark army marching towards the stone walls of ancient mathura city, seen from the high wall, spears and torches, dust on the horizon, storm sky", 5122),
 'gate':    (f"solo, {KRISHNA}, empty hands, walking calmly out of a tall ancient stone city gate at sunrise, seen from the front, morning light on his face", 5153),
 'chase':   (f"{KRISHNA}, running fast up a rocky mountain path, looking back over his shoulder, a giant warrior in black armour chasing far behind him, dust, action", 5154),
 'cave':    ("solo, an ancient indian king with a very long white beard sitting up on a stone bed in a mountain cave, his eyes glowing with bright fire, dramatic light", 5125),
 'ash':     ("a giant warrior king in black armour dissolving into glowing embers and ash inside a cave, bright golden light, dramatic silhouette", 5126),
 'house':   ("a golden ancient indian palace house with shining golden pots in front of the door, jewelled roof, green emerald floor, morning light, no humans", 5127),
 'gift':    ("a smiling adult mother in a simple saree and her child standing at their doorway, gold coins falling gently from the sky like rain, warm light, ancient india", 5128),
 'rukmini': ("solo, princess rukmini, a beautiful adult indian queen in a red silk saree with gold jewellery and a small gold crown, standing in a golden palace doorway, flower garland in her hands, warm light, gentle face", 5160),
 'arjun':   ("solo, arjuna, an adult warrior with a bow on his back and a sad face, walking away on a road, giant sea waves covering a golden city far behind him", 5129),
}
LINES = [
 ("समुद्र ने पीछे हटकर ज़मीन दे दी। और उस पर बनी, सोने की नगरी। पर क्यों?", [('hook', 'glow'), ('recede', 'glow'), ('hook+', 'glow')], 'hook', True),
 ("ये कहानी है द्वारका की। श्रीकृष्ण की नगरी।", [('krishna', ''), ('krishna@.5,.3+', '')], 'mystery', False),
 ("मथुरा पर मगध के राजा जरासंध ने, सत्रह बार हमला किया।", [('siege', 'dust'), ('siege+', 'dust')], 'threat', True),
 ("फिर आया कालयवन। शिव के वरदान से, मथुरा का कोई योद्धा उसे मार नहीं सकता था।", [('kala', 'flash'), ('kala@.5,.3+', '')], 'threat', True),
 ("कृष्ण ने सोचा, प्रजा को बचाना है, तो मथुरा छोड़नी होगी।", [('think', ''), ('think+', '')], 'tense', False),
 ("पूरी यादव प्रजा, पश्चिम की ओर चल पड़ी। समुद्र के किनारे तक।", [('lead', 'dust'), ('lead+', 'dust')], 'warm', False),
 ("वहाँ किनारा तो सुंदर था, पर इतने लोगों के लिए, ज़मीन बहुत कम थी।", [('shore', ''), ('shore+', '')], 'mystery', False),
 ("कहते हैं, कृष्ण ने समुद्र देव से, बारह योजन ज़मीन माँगी।", [('pray', 'glow'), ('samudra', 'glow')], 'mystery', False),
 ("और समुद्र, सच में पीछे हट गया।", [('recede', 'flash')], 'rise', True),
 ("तब आए देवताओं के शिल्पी, विश्वकर्मा।", [('vish', 'sparkle')], 'rise', False),
 ("कहते हैं, एक ही रात में, सोने और रत्नों की पूरी नगरी खड़ी हो गई।", [('night', 'sparkle'), ('night+', 'sparkle')], 'rise', True),
 ("ऊँचे महल, चौड़ी सड़कें, बगीचे, तालाब, और चारों ओर समुद्र की दीवार।", [('city', ''), ('city+', '')], 'warm', False),
 ("घरों के आगे सोने के कलश थे, छतों पर रत्न, और फ़र्श में हरे पन्ने।", [('house', 'sparkle'), ('house+', 'sparkle')], 'warm', False),
 ("कृष्ण बोले, यहाँ कोई भूखा या गरीब न रहे। और हर घर में, धन बरसा।", [('gift', 'sparkle'), ('happy', '')], 'warm', False),
 ("नाम रखा गया द्वारका, यानी, द्वारों वाली नगरी। भक्त इसे, मोक्ष का द्वार भी मानते हैं।", [('city@.5,.2+', 'glow'), ('throne', 'glow')], 'warm', False),
 ("फिर कृष्ण मथुरा लौटे। और बिना हथियार, अकेले, कालयवन के सामने आ गए।", [('gate', ''), ('gate@.5,.3+', '')], 'tense', True),
 ("कालयवन पीछे दौड़ा, पर पकड़ नहीं सका। कृष्ण उसे, पहाड़ की एक गुफा में ले गए।", [('chase', 'dust'), ('chase+', 'dust')], 'tense', False),
 ("वहाँ राजा मुचुकुंद सोए थे। कालयवन ने लात मारी, और उनकी नज़र से, राख हो गया।", [('cave', ''), ('ash', 'flash')], 'rise', True),
 ("युद्ध छोड़ने के कारण, लोग कृष्ण को रणछोड़ कहने लगे। पर उन्होंने, अपनी पूरी प्रजा बचा ली थी।", [('lead@.5,.4+', 'dust'), ('happy+', ''), ('krishna+', 'glow')], 'rise', False),
 ("यहीं रुक्मिणी आईं। यहीं पोटली में, थोड़ा सा चिवड़ा लेकर, सुदामा आए।", [('rukmini', 'glow'), ('two', '')], 'warm', False),
 ("पर हर सोने की कहानी का, एक अंत होता है।", [('storm', 'flash')], 'threat', True),
 ("महाभारत युद्ध के छत्तीस साल बाद, कृष्ण चले गए। और यही समुद्र, द्वारका को वापस ले गया।", [('storm+', ''), ('sink', ''), ('sink+', '')], 'sad', True),
 ("बचे हुए लोगों को, अर्जुन बाहर ले गए। और उनके पीछे-पीछे, समुद्र सब डुबोता गया।", [('arjun', ''), ('arjun+', '')], 'sad', False),
 ("आज भी द्वारका के पास, समुद्र के नीचे पुराने पत्थर मिलते हैं। पर वे कितने पुराने हैं, इस पर बहस है।", [('ruins', ''), ('ruins+', ''), ('ruins@.5,.3+', '')], 'mystery', False),
 ("आप कृष्ण की जगह होते, तो क्या करते? मथुरा छोड़ते, या लड़ते?", [('rukmini@.5,.3+', ''), ('city+', '')], 'end', False),
]
