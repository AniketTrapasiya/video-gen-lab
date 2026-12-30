"""भानगढ़ भाग 2."""
from cast_b import PRINCESS, TANTRIK, SADHU, KING, RUINS, TOWN
EP, TITLE, NEXT = 'भाग 2', 'भानगढ़ का श्राप', 'कमेंट करें: हाँ या ना'
HOOK = 'एक शीशी इत्र\\Nएक श्राप'
CARDS = {}
CTA = 'ये कहानी शेयर ज़रूर करें'
P = {
 'hook':    (f"solo, {TANTRIK}, screaming a curse with arms raised, red lightning in a dark stormy sky behind him, a fort on the hill, horror", 2201),
 'see':     (f"solo, {PRINCESS}, holding a small perfume bottle up to an oil lamp, studying it, red smoke curling inside the glass, palace room at night", 2202),
 'wise':    (f"solo, {PRINCESS}, close-up face, eyes glowing faintly with knowing, determined, dark background with faint glowing symbols", 2203),
 'pour':    (f"solo, {PRINCESS}, pouring a glowing red liquid from a small bottle onto a huge boulder outside a palace wall at night, moonlight", 2204),
 'rock':    ("a huge boulder glowing with red magical cracks starting to tremble on a hillside at night, small stones jumping, dust, no humans", 2205),
 'roll':    ("a giant boulder rolling fast down a rocky hill at night through dust, glowing red, crushing bushes, dramatic low angle, no humans", 2206),
 'run':     (f"solo, {TANTRIK}, terrified, looking back over his shoulder, running in a dark rocky valley, night, dust", 2207),
 'crash':   ("a giant boulder slamming into the ground at the foot of a hill, huge cloud of dust and rocks flying, night, red glow, no humans", 2208),
 'dying':   (f"solo, {TANTRIK}, lying on the ground covered in dust, one hand raised to the sky, cursing, eyes glowing red, night, no blood", 2209),
 'curse':   (f"solo, {TANTRIK}, extreme close-up of his glowing red eyes and mouth shouting, dark red smoke, horror", 2210),
 'storm':   (f"{TOWN}, at night, under a dark red stormy sky with lightning, terrified people looking up, no dome", 2211),
 'war':     ("rajput armies clashing in battle in front of a sandstone fort, swords and spears, dust, fire, 17th century india, epic", 2212),
 'fire':    ("a rajasthani fort town burning at night, smoke rising, silhouettes of soldiers, no dome", 2213),
 'veil':    ("a red silk veil caught on a broken stone palace balcony, blowing in the wind, smoke and dusk behind, sad, no humans", 2214),
 'sadhu':   (f"solo, {SADHU}, sitting in front of a small stone hut on a hill, eyes open, sad and stern, sunset light", 2215),
 'tall':    ("workers adding a tall new storey to a sandstone palace on a hill, scaffolding, an angry rajput king watching, 17th century", 2216),
 'shadow':  ("sunset on a rocky hill, a tall sandstone palace on the left casting a long dark shadow across the ground that covers a tiny stone hut on the right, wide shot, orange sky, no humans", 2241),
 'samadhi': ("small old stone samadhi shrine with a dome-less flat roof on a rocky hill near ruins, marigold flowers, evening light, no humans", 2218),
 'famine':  ("dry cracked earth, dead trees and empty clay pots outside an abandoned rajasthani village, scorching sun, families walking away with bundles", 2219),
 'roofless':(f"{RUINS}, close view of a street of roofless broken stone houses, empty doorways, wind, dust, no humans", 2220),
 'temples': ("perfectly preserved carved sandstone hindu temple with a tall shikhara spire standing among ruined houses, rajasthan, golden light, no humans, no dome", 2221),
 'dusk':    ("an indian security guard with a stick closing a big old wooden fort gate at dusk, tourists walking away, orange sky, ruins behind", 2222),
 'night':   (f"{RUINS}, at midnight, full moon behind the palace ruins, fog, glowing faint lights in empty windows, crows, horror, no humans", 2223),
}
LINES = [
 ("एक शीशी इत्र। एक तांत्रिक का काला जादू। और एक पूरा शहर… जो हमेशा के लिए वीरान हो गया।", [('hook', 'flash')], 'hook', True),
 ("राजकुमारी रत्नावती ने शीशी को दीये की रोशनी में देखा। कहते हैं, वो ख़ुद भी तंत्र विद्या जानती थी।", [('see', 'glow'), ('wise', '')], 'mystery', False),
 ("वो जादू पहचान गई। और उसने इत्र, महल के बाहर एक बड़ी चट्टान पर उड़ेल दिया।", [('pour', 'glow')], 'tense', False),
 ("और फिर… चट्टान हिलने लगी।", [('rock', 'shake')], 'threat', True),
 ("मंत्र का असर अब चट्टान पर था। वो लुढ़कती हुई, सीधे सिंघिया की ओर चल पड़ी।", [('roll', 'speed'), ('run', '')], 'threat', False),
 ("भागने का कोई रास्ता नहीं था।", [('run+', 'shake')], 'threat', False),
 ("चट्टान ने तांत्रिक को कुचल दिया।", [('crash', 'flash')], 'threat', True),
 ("पर मरते-मरते, सिंघिया ने श्राप दिया…", [('dying', 'hush')], 'night', False),
 ("भानगढ़ बर्बाद होगा। यहाँ कोई नहीं बचेगा। और कोई कभी यहाँ फिर से बस नहीं पाएगा।", [('curse+', 'flash'), ('storm', 'rain')], 'threat', True),
 ("कहते हैं, कुछ ही समय बाद अजबगढ़ से युद्ध हुआ। भानगढ़ तबाह हो गया। और राजकुमारी रत्नावती भी नहीं बचीं।", [('war', 'dust'), ('fire', ''), ('veil', '')], 'sad', False),
 ("एक दूसरी कहानी भी है। याद है, साधु बालू नाथ की शर्त?", [('sadhu', 'hush')], 'mystery', False),
 ("बरसों बाद एक राजा ने महल को और ऊँचा बनवा दिया। और महल की परछाईं… साधु की कुटिया पर जा पड़ी।", [('tall', 'dust'), ('shadow', '')], 'tense', True),
 ("उसी दिन से भानगढ़ उजड़ने लगा। बालू नाथ की समाधि, आज भी वहीं है।", [('samadhi', 'hush')], 'mystery', False),
 ("इतिहास कहता है, सत्रह सौ तिरासी के भयानक अकाल में, बचे हुए लोग भी भानगढ़ छोड़कर चले गए।", [('famine', 'dust')], 'sad', False),
 ("आज यहाँ के घरों पर छत नहीं है। लोग कहते हैं, जो भी छत बनाता है, वो टिकती ही नहीं।", [('roofless', 'hush')], 'mystery', False),
 ("पर मंदिर आज भी खड़े हैं। गोपीनाथ, सोमेश्वर, केशव राय… जैसे श्राप ने उन्हें छुआ ही न हो।", [('temples', 'sparkle')], 'mystery', False),
 ("भारतीय पुरातत्व सर्वेक्षण का बोर्ड आज भी यहाँ लगा है। सूर्योदय से पहले, और सूर्यास्त के बाद, यहाँ रुकना मना है।", [('dusk', '')], 'tense', False),
 ("श्राप सच था या सिर्फ़ एक कहानी? ये आज तक कोई नहीं जानता।", [('night', 'hush')], 'end', False),
 ("क्या आप रात को भानगढ़ जाएँगे? कमेंट में लिखिए… हाँ या ना।", [('night+', 'glow')], 'end', False),
]
