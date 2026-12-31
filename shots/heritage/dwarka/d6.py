"""द्वारका के रहस्य: गोपी तालाब और गोपी चंदन. Same LINES/P format as d1.py.
Sources: Skanda Purana, Prabhasa Khanda, Dvaraka Mahatmya ch. 12-13 (G. V. Tagare's translation, wisdomlib); Garga Samhita, Dvaraka Khanda 6.15 (wisdomlib); greenmesg.org summary of the same chapters;
Bhagavata Purana 10.29 (the flute); hindu-blog.com and tirthayatra.org (place, local belief); Zee News, trawell.in and indianetzone.com read as search extracts only (distance, Sharad Purnima).
Told as scripture: Uddhava's visit, the gopis' grief, the journey to Dwarka, the Maya lake, Krishna's words, the new lake named after the gopis (Skanda Purana); the clay from the gopis' body paste and the merit of the tilak (Garga Samhita).
Hedged with 'कहते हैं' / 'मान्यता है': the last raas on Sharad Purnima, the gopis merging into the earth and becoming yellow clay (local belief; the Skanda Purana chapter ends with them taking leave, and we say so).
Speeches are short paraphrases of the Purana's verses.
Left out because disputed or unverifiable: the number of gopis, any age of the lake ('5,000 years'), the 12 km distance, Arjuna and the bandits at this lake, Vishwakarma as its builder, chakra marks in the clay, medical or mineral claims, the Vasudeva Upanishad's origin story.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the gopis may never see Krishna again (line 3); question = did they really turn to clay (0), will he come (3, 10); head fake = it is not Krishna in the chariot (5), and the scripture says they went home (19); re-hooks = lines 3, 5, 10, 16."""
from cast_d import KRISHNA, STYLE
EP, TITLE, NEXT = 'कहानी 6', 'द्वारका के रहस्य', 'अगली कहानी: तिरोत सिंह'
HOOK = 'गोपियाँ बनीं\\Nपीली मिट्टी?'
CARDS = {}
KEYS = {'प्रेम', 'कृष्ण', 'बिछड़ना', 'गोपियाँ', 'सरोवर', 'तिलक', 'मिट्टी', 'गोपियों', 'उद्धव'}
TITLES = [('कपड़े', 'कृष्ण नहीं, उद्धव', 'slide'), ('पड़ा', 'गोपी सरोवर', 'slide'), ('समा', 'मिट्टी बन गईं', 'punch'), ('लौट', 'ग्रंथ कुछ और कहता है', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'आप कौन सी कथा मानते हैं?|कमेंट में बताइए'
TARGET = 105
GOPI = "indian cowherd woman, adult, brown skin, long black braid, yellow veil over her head, red full-sleeved blouse, long blue skirt, silver jewellery"
GOPIS = "adult indian cowherd women in bright yellow, red and green veils, full-sleeved blouses and long skirts"
UDDHAVA = "uddhava, adult indian man, brown skin, clean-shaven kind face, yellow silk dhoti and shawl, small gold crown, pearl necklace"
LAKE = "a quiet lake with pink lotuses and white geese, yellow clay banks"
P = {
 'hook':    (f"solo, indian cowherd woman, adult, brown skin, long black braid, wide yellow veil over her head and wrapped loosely around her shoulders and front, red loose blouse, silver jewellery, head near the top of the picture, tears in her eyes, soft smile, golden dust particles rising from her veil, sunset lake behind her, full frame picture", 5641),
 'talav':   ("present day, a small calm pond with stone steps, a few small white hindu temples on the bank, flat dry coastal land, morning light, wide shot, no humans", 5602),
 'clay':    ("close-up of two brown adult hands holding a lump of smooth pale yellow clay, wet yellow earth below, sunlight", 5603),
 'braj':    (f"a crowd of {GOPIS} carrying clay milk pots on their heads, green village meadow with white cows, happy, morning light", 5604),
 'flute':   (f"solo, {KRISHNA}, playing a bamboo flute under a big flowering tree by a river, white cow behind him, moonlight", 5605),
 'run':     (f"{GOPIS} running happily through a moonlit forest path, seen from behind, veils flying, fireflies", 5606),
 'leave':   (f"solo, {KRISHNA}, standing on a golden chariot on a dusty village road, thatched huts behind, looking back with sad kind eyes, bright sunrise light on his face", 5647),
 'wait':    (f"solo, {GOPI}, seen from behind, standing alone at a village gate, looking down a long empty road, dusk", 5608),
 'uddhava': (f"solo, {UDDHAVA}, calm gentle smile, soft half-closed eyes, standing on a golden chariot, village huts and green trees behind, morning light, waist-up", 5649),
 'chariot': (f"{GOPIS} running towards a golden chariot far away on a village road, seen from behind, dust, bright morning", 5610),
 'broken':  (f"solo, {GOPI}, close-up face, shocked, tears falling, one hand on her heart, grey soft light", 5611),
 'fall':    (f"a group of {GOPIS} sitting on the ground, crying, heads bowed, clay pots lying beside them, village road, soft grey light", 5612),
 'radha':   ("solo, radha, adult indian woman, fair skin, wide blue veil over her head and wrapped loosely around her shoulders and front, pink loose blouse, gold jewellery, close-up face, hurt proud eyes, tears, evening light", 5653),
 'journey': (f"a long line of {GOPIS} walking across a dry sandy plain behind a golden chariot, wide shot, sunset, long shadows", 5614),
 'sing':    (f"three {GOPIS} walking side by side and singing, hopeful faces, one holding small brass cymbals, golden evening light", 5615),
 'maya':    (f"{LAKE}, carved ancient stone steps, a distant golden city on the horizon, magical blue mist, dawn, no humans", 5616),
 'king':    (f"solo, {KRISHNA}, richly dressed as a king, long gold and red silk cape, standing under a white royal umbrella, front view, bright golden sunlight on his face", 5657),
 'ask':     (f"solo, {GOPI}, standing by a lake, one open hand held out, speaking, pained questioning eyes, waist-up, morning light", 5618),
 'heart':   (f"solo, {KRISHNA}, close-up, hand on his chest, kind eyes, a soft golden light glowing at his heart, sunlit lake behind, bright morning light", 5659),
 'bath':    (f"{GOPIS} standing at the edge of a lake, fully clothed, touching the water with their hands, calm smiles, lotuses, morning sun rays", 5620),
 'make':    (f"solo, {KRISHNA}, short black hair, standing at a lake shore in daylight, one hand raised, clear water springing up from the earth in front of him, lotus flowers opening, bright golden sunlight", 5661),
 'newlake': (f"aerial view of {LAKE}, bright sun, sparkling clear water, green trees, no humans", 5622),
 'raas':    (f"{GOPIS} dancing in a big circle by a lake at night under a huge full moon, dark blue krishna in a yellow dhoti playing a flute in the middle, seen from far", 5623),
 'merge':   (f"solo, {GOPI}, eyes closed, peaceful smile, her skirt and veil turning into golden dust that settles on a yellow lake shore, full moon", 5624),
 'earth':   ("a smooth yellow clay lake shore at night glowing softly like gold, full moon reflected in the water, lotus flowers, no humans", 5625),
 'scroll':  ("an old bundle of blank palm leaves tied with a red thread lying open on a carved wooden stand, a burning oil lamp beside it, dark stone room, close-up, no humans", 5626),
 'tilak':   ("solo, present day, an adult indian man, brown skin, grey moustache, white shawl, close-up face, eyes closed, a pale yellow u-shaped tilak mark on his forehead, soft morning light", 5627),
}
LINES = [
 ("कहते हैं, यहाँ गोपियाँ मिट्टी बन गईं। पर क्यों? और क्या ग्रंथ भी यही कहते हैं?", [('hook', 'glow'), ('earth', 'glow'), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("ये है गोपी तालाब, द्वारका के पास। यहाँ की पीली मिट्टी को गोपी चंदन कहते हैं।", [('talav', ''), ('clay', 'glow'), ('clay+', '')], 'mystery', False),
 ("भागवत पुराण में, ब्रज की गोपियाँ, कृष्ण की बांसुरी सुनते ही, सब काम छोड़कर दौड़ पड़ती हैं।", [('braj', ''), ('flute', 'glow'), ('run', 'sparkle')], 'warm', False),
 ("फिर कृष्ण मथुरा चले गए, और कंस का अंत किया। पर गोकुल नहीं लौटे। गोपियाँ, बस राह देखती रहीं। क्या वो फिर कभी मिले?", [('leave', 'dust'), ('wait', 'hush'), ('wait@.5,.25+', '')], 'sad', True),
 ("स्कंद पुराण की कथा है, कृष्ण ने अपने मित्र उद्धव को, गोकुल भेजा।", [('uddhava', ''), ('uddhava@.5,.25+', '')], 'history', False),
 ("रथ देखकर गोपियाँ दौड़ीं, कि कृष्ण आ गए! पर उसमें, कृष्ण जैसे कपड़े पहने, उद्धव थे।", [('chariot', 'dust'), ('uddhava@.5,.3+', '')], 'tense', True),
 ("उनका दिल टूट गया। कथा कहती है, वो दुख से बेहोश होकर गिर पड़ीं।", [('broken', 'hush'), ('fall', '')], 'sad', False),
 ("राधा, ललिता, विशाखा, सबकी एक ही शिकायत थी, कृष्ण इतने कठोर कैसे हो गए?", [('radha', ''), ('radha+', '')], 'sad', False),
 ("उनके आँसू देखकर, उद्धव उन्हें कृष्ण की नगरी, द्वारका की ओर ले चले।", [('journey', 'dust'), ('journey+', 'dust')], 'rise', False),
 ("रास्ते भर वो, कृष्ण के बचपन के गीत गाती रहीं।", [('sing', ''), ('sing+', 'glow')], 'warm', False),
 ("द्वारका के पास एक सरोवर था, मय दानव का बनाया हुआ। उद्धव बोले, यहीं रुकिए। पर क्या कृष्ण आएँगे?", [('maya', 'glow'), ('maya+', '')], 'mystery', False),
 ("और फिर, कृष्ण आए। पर अब वो ग्वाले नहीं, राजसी ठाठ वाले द्वारकाधीश थे।", [('king', 'flash'), ('king@.5,.3+', 'glow')], 'rise', True),
 ("गोपियों ने पूछा, बचपन का साथ भूल गए? हमें छोड़ क्यों दिया?", [('ask', ''), ('broken+', '')], 'sad', False),
 ("कृष्ण ने समझाया, मैं हर किसी के भीतर रहता हूँ। फिर तुमसे दूर कैसे?", [('heart', 'glow'), ('heart@.5,.35+', 'glow')], 'warm', False),
 ("उनका दुख हल्का हुआ। फिर उन्होंने माँगा, एक सरोवर, जो हमारे नाम का हो।", [('bath', 'sparkle'), ('ask@.5,.25+', '')], 'warm', False),
 ("कृष्ण ने पास ही, कमल और हंसों से भरा, नया सरोवर बनाया। नाम पड़ा, गोपी सरोवर।", [('make', 'sparkle'), ('newlake', 'sparkle'), ('newlake+', '')], 'rise', True),
 ("तो फिर, मिट्टी वाली बात कहाँ से आई? वो यहाँ की लोक मान्यता है।", [('clay@.5,.4+', 'hush'), ('talav@.6,.4+', '')], 'mystery', False),
 ("कहते हैं, शरद पूर्णिमा की रात, गोपियों ने यहीं, कृष्ण के साथ आख़िरी रास किया।", [('raas', 'sparkle'), ('raas@.5,.75+', 'glow')], 'night', False),
 ("वो फिर बिछड़ना नहीं चाहती थीं। इसलिए इसी धरती में समा गईं, और पीली मिट्टी बन गईं।", [('merge', 'glow'), ('merge+', 'sparkle'), ('earth+', 'glow')], 'night', True),
 ("पर स्कंद पुराण के इस अध्याय में, गोपियाँ मिट्टी नहीं बनतीं। वो कृष्ण से विदा लेकर, लौट जाती हैं।", [('scroll', 'flash'), ('scroll+', ''), ('journey@.5,.4+', '')], 'mystery', True),
 ("और गर्ग संहिता कहती है, गोपी चंदन, गोपियों के शरीर पर लगे लेप से बना।", [('scroll@.5,.4+', 'glow'), ('clay@.5,.5', 'glow')], 'mystery', False),
 ("कथाएँ अलग हैं, पर तीनों में एक ही बात है, गोपियों का प्रेम।", [('hook@.5,.3+', 'glow'), ('flute+', 'glow')], 'warm', False),
 ("आज भी कई वैष्णव भक्त, इसे पानी में घोलकर, माथे पर खड़ा तिलक लगाते हैं।", [('tilak', ''), ('tilak+', 'glow')], 'warm', False),
 ("गर्ग संहिता में, इस तिलक का पुण्य, गंगा स्नान के बराबर बताया गया है।", [('tilak@.5,.25+', 'glow'), ('newlake@.5,.6+', 'sparkle')], 'warm', False),
 ("क्या आपने कभी, गोपी चंदन का तिलक लगाया है? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
