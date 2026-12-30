"""अनसुने योद्धा: कुयिली, भाग 1. LINES = (text, [(picture, fx)], mood, hit)."""
from cast_q import KUYILI, QUEEN, KING, UDAIYAL, REDCOATS, FORT
EP, TITLE, NEXT = 'भाग 1', 'अनसुने योद्धा: कुयिली', 'भाग 2: आग की मशाल'
HOOK = 'एक लड़की\\Nख़ुद बनी मशाल'
CARDS = {}
CTA = 'आगे क्या हुआ? अभी फ़ॉलो करें'
P = {
 'hook':    ("solo, tall adult indian woman warrior seen from behind, long braid, green saree tied for battle, sword in her hand, walking toward a stone fort at night, huge orange fire glow behind the fort walls, sparks in the air, low angle, large in frame, dramatic", 3131),
 'face':    (f"solo, {KUYILI}, close-up face, calm and fierce, firelight on her face, dark background", 3102),
 'fort':    (f"{FORT}, wide shot, golden morning light, birds, no humans", 3103),
 'royals':  ("a tamil king with a thick moustache and gold necklaces and his queen in a red and gold silk saree standing together on a palace balcony, proud, sunset", 3104),
 'sword':   (f"solo, {QUEEN}, practising sword fighting in a palace courtyard, dynamic pose, dust, morning light", 3105),
 'horse':   (f"solo, {QUEEN}, riding a galloping white horse with a bow on her back, red earth, palm trees, dust", 3106),
 'army':    (f"rows of {REDCOATS} marching with cannons on a red dirt road toward a stone fort in south india, palm trees, smoke", 3107),
 'cannon':  ("british cannons firing at the granite walls of a south indian fort, smoke and fire, 1770s battle, no close faces", 3108),
 'kingfall':(f"solo, {KING}, wounded, kneeling with his sword stuck in the ground in front of a dravidian stone temple, smoke, sad, no blood", 3109),
 'flee':    ("2girls, mother and daughter, a tamil queen in a red and gold saree holding hands with her small 6 years old daughter, both running through a dark forest at night, moonlight, looking back in fear", 3140),
 'village': (f"{REDCOATS} searching a small tamil village with thatched huts, villagers frightened, afternoon", 3111),
 'udaiyal': (f"solo, {UDAIYAL}, standing with her goats in a dry field, calm brave face, afternoon light", 3112),
 'threat':  (f"a british officer in a red coat pointing a sword at {UDAIYAL}, she stands straight with her chin up and lips shut, defiant, goats around", 3113),
 'staff':   ("a wooden shepherd staff lying alone on dry grass at sunset, goats standing quietly around it, sad, no humans", 3114),
 'oath':    (f"solo, {QUEEN}, raising her sword to the sky on a hilltop at dawn, tears in her eyes, fierce, wind", 3115),
 'train':   ("many tamil women warriors in sarees training with swords and silambam sticks in a forest camp, dust, morning", 3116),
 'leader':  (f"solo, {KUYILI}, standing in front of rows of women warriors, commanding, sword raised, upper body", 3117),
 'save':    (f"{KUYILI} catching the wrist of a hooded assassin holding a dagger behind {QUEEN}, dark tent, lamp light, action", 3118),
 'hyder':   ("indian sultan hyder ali of mysore, 55 years old, white turban, thick moustache, white robes, giving a sword to a tamil queen in a tent, cavalry outside", 3119),
 'cavalry': ("hundreds of indian horsemen and women soldiers marching with banners and cannons across red earth, palm trees, dust, epic", 3120),
 'before':  (f"{QUEEN} on horseback with her army facing a stone fort at dusk, seen from behind, tense", 3121),
 'arsenal': (f"dark british gunpowder storehouse inside a stone fort, stacked barrels of gunpowder, muskets and cannonballs, a {REDCOATS.split(' in ')[0]} guard, lantern light", 3122),
 'walls':   (f"{FORT}, at night, cannons on the walls, {REDCOATS} guarding with torches", 3123),
 'step':    (f"solo, {KUYILI}, stepping forward from a group of women warriors in a tent at night, everyone turning to look at her, lamp light", 3124),
 'brave':   (f"solo, {KUYILI}, close-up face, determined eyes, faint glow, lamp light, dark background", 3125),
}
LINES = [
 ("अट्ठारह सौ सत्तावन से भी सतहत्तर साल पहले… एक लड़की ने अंग्रेज़ों का पूरा बारूदख़ाना उड़ा दिया था। ख़ुद को मशाल बनाकर।", [('hook', 'flash')], 'hook', True),
 ("उसका नाम इतिहास की किताबों में शायद ही मिले। आज सुनिए… कुयिली की कहानी।", [('face', 'glow')], 'mystery', False),
 ("सत्रह सौ बहत्तर। तमिलनाडु का शिवगंगा राज्य। राजा मुथु वडुगनाथ, और रानी वेलु नाचियार।", [('fort', 'dust'), ('royals', '')], 'history', False),
 ("रानी कोई आम रानी नहीं थीं। तलवारबाज़ी, घुड़सवारी, तीरंदाज़ी, सिलंबम… और कई भाषाएँ।", [('sword', 'dust'), ('horse', '')], 'warm', False),
 ("पर उसी साल, ईस्ट इंडिया कंपनी और अर्काट के नवाब की फ़ौज ने, शिवगंगा पर हमला कर दिया।", [('army', 'dust'), ('cannon', 'shake')], 'threat', True),
 ("कालैयार कोविल के मंदिर के पास, राजा मुथु वडुगनाथ शहीद हो गए।", [('kingfall', '')], 'sad', False),
 ("रानी को अपनी छोटी बेटी के साथ, रात के अंधेरे में जंगलों में भागना पड़ा।", [('flee', 'rain')], 'tense', False),
 ("अंग्रेज़ उन्हें हर गाँव में ढूँढ रहे थे। एक दिन वो पहुँचे, एक चरवाहन लड़की के पास। नाम था, उदैयाल।", [('village', ''), ('udaiyal', '')], 'tense', False),
 ("बताओ, रानी कहाँ छुपी है? उदैयाल चुप रही।", [('threat', 'shake')], 'threat', True),
 ("उसने अपनी जान दे दी… पर मुँह नहीं खोला।", [('staff', 'dust')], 'sad', True),
 ("रानी ने क़सम खाई। मैं लौटूँगी। और अपनी फ़ौज का नाम रखूँगी… उदैयाल।", [('oath', 'glow')], 'rise', False),
 ("आठ साल तक, रानी ने औरतों की एक फ़ौज तैयार की। और उस फ़ौज की सेनापति बनी… कुयिली।", [('train', 'dust'), ('leader', '')], 'rise', False),
 ("कुयिली, रानी की सबसे भरोसेमंद साथी। कहते हैं, उसने एक बार रानी को, एक जासूस के छुरे से बचाया था।", [('save', 'flash')], 'tense', False),
 ("मैसूर के हैदर अली ने साथ दिया। घोड़े, तोपें, और सिपाही।", [('hyder', ''), ('cavalry', 'dust')], 'history', False),
 ("सत्रह सौ अस्सी। रानी की फ़ौज, शिवगंगा के क़िले के सामने खड़ी थी।", [('before', 'dust')], 'tense', False),
 ("पर एक मुश्किल थी। क़िले के अंदर अंग्रेज़ों का बारूदख़ाना था। तोपें, बंदूकें, गोला बारूद।", [('arsenal', '')], 'threat', False),
 ("जब तक वो बारूदख़ाना है, शिवगंगा जीता नहीं जा सकता।", [('walls', 'flash')], 'threat', True),
 ("तब कुयिली आगे आई। और बोली…", [('step', '')], 'rise', False),
 ("रानी माँ, मुझे एक रास्ता पता है।", [('brave+', 'glow')], 'rise', True),
]
