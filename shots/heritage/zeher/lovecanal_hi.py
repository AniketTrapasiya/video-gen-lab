"""ज़हर की कहानी (Hindi, Kahani Pitara): लव कैनाल. Same pictures as lovecanal (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in lovecanal.py: unfinished canal; 1942-1953 Hooker Chemical buried ~21,800 tons of chemical waste in it, capped with clay; 1953 sold to the school board for $1 with a deed warning about the chemicals;
99th Street School opened 1955, homes built around; 1970s heavy rain/snow, barrels and chemicals surfaced, sludge in basements, children burned playing; Lois Gibbs (son sick) organised the homeowners;
reported miscarriages and birth defects; Aug 1978 President Carter declared a federal health emergency, the first for a man-made disaster; 800+ families relocated;
led to the Superfund law (1980); 1995 Occidental (Hooker's owner) agreed to pay $129 million. Respectful pictures, no injured children shown.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the children of the school and the families above the dump (lines 0, 7); question = did anyone know, who brought out the truth (line 1); head fake = the danger was written in the deed and they built anyway (6, real); re-hooks = lines 1, 7, 10, 11."""
from lovecanal import STYLE
EP, TITLE, NEXT = 'लव कैनाल', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = 'ज़हरीले कचरे पर\\Nबना एक स्कूल'
CARDS = {}
KEYS = {'डॉलर', 'ज़हरीले', 'चेतावनी', 'ड्रम', 'केमिकल', 'कीचड़', 'माँ', 'स्कूल', 'बच्चे', 'ज़हर'}
TITLES = [('डॉलर', 'सिर्फ़ 1 डॉलर', 'punch'), ('चेतावनी', 'चेतावनी लिखी थी', 'punch'), ('लोइस', 'एक माँ आगे आई', 'slide'), ('आपातकाल', 'आपातकाल घोषित', 'punch')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'क्या आप अपने बच्चों को उस स्कूल में भेजते?|कमेंट में बताइए'
MUSIC = 3
P = {}
C = 'lovecanal/'
LINES = [
 ("उन्नीस सौ पचास के दशक में, अमेरिका के एक शहर ने, बीस हज़ार टन दबे हुए केमिकल कचरे के ऊपर, एक स्कूल बना दिया। फिर बच्चे बीमार पड़ने लगे।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("क्या किसी को पता था? और सच सामने कौन लाया?", [(C + 'school', ''), (C + 'mom', '')], 'tense', True),
 ("उन्नीस सौ चालीस के दशक में, एक केमिकल कंपनी ने, नायग्रा फ़ॉल्स के पास की एक पुरानी नहर को, कूड़ाघर बना दिया।", [(C + 'dump', ''), (C + 'dump+', '')], 'tense', False),
 ("ग्यारह साल तक, वो वहाँ ज़हरीले कचरे के ड्रम दबाती रही। लगभग इक्कीस हज़ार टन।", [(C + 'dump@.3', 'shake')], 'threat', True),
 ("फिर उसने उस गड्ढे को, चिकनी मिट्टी से ढक दिया।", [(C + 'clay', '')], 'tense', False),
 ("शहर बढ़ रहा था, और उसे एक स्कूल चाहिए था। तो कंपनी ने वो ज़मीन, स्कूल बोर्ड को बेच दी। सिर्फ़ एक डॉलर में।", [(C + 'deal', ''), (C + 'deal+', '')], 'tense', True),
 ("ज़मीन के कागज़ों में चेतावनी तक लिखी थी, कि नीचे केमिकल दबे हैं। फिर भी स्कूल बना दिया गया।", [(C + 'school', ''), (C + 'school+', '')], 'tense', False),
 ("फिर बने सैकड़ों घर। नौजवान परिवार, जिन्हें कोई अंदाज़ा नहीं था, कि उनके आंगन के नीचे क्या है।", [(C + 'street@.4', ''), (C + 'street+', '')], 'mystery', False),
 ("उन्नीस सौ सत्तर के दशक में, भारी बारिश और बर्फ़ ने, दबे हुए ड्रमों को ऊपर धकेल दिया।", [(C + 'rain', 'shake')], 'threat', True),
 ("काला कीचड़, घरों के तहखानों में रिसने लगा। हवा में केमिकल की बदबू भर गई।", [(C + 'basement', ''), (C + 'basement+', '')], 'threat', False),
 ("बाहर खेलने वाले बच्चे, जलन लेकर घर लौटते। परिवारों ने गर्भपात, और जन्म से विकलांग बच्चों की शिकायतें कीं।", [(C + 'puddle', '')], 'sad', False),
 ("एक माँ, जिसका बेटा बार बार बीमार पड़ता था, हर दरवाज़ा खटखटाने लगी। उसका नाम था, लोइस गिब्स।", [(C + 'mom', ''), (C + 'mom+', '')], 'tense', False),
 ("उसने पड़ोसियों को इकट्ठा किया, और सरकार को सुनने पर मजबूर कर दिया।", [(C + 'meeting@.5', ''), (C + 'meeting+', '')], 'rise', True),
 ("उन्नीस सौ अठहत्तर में, अमेरिका के राष्ट्रपति ने, संघीय स्वास्थ्य आपातकाल घोषित किया। इंसानों की बनाई किसी आपदा के लिए, पहली बार।", [(C + 'capitol', 'flash')], 'threat', True),
 ("आठ सौ से ज़्यादा परिवारों को वहाँ से हटाया गया। उनके घरों के चारों तरफ़, बाड़ लगा दी गई।", [(C + 'trucks@.5', ''), (C + 'fence', '')], 'sad', False),
 ("इसी हादसे के बाद, अमेरिका ने सुपरफ़ंड क़ानून बनाया, ताकि पूरे देश में ज़हरीली जगहों की सफ़ाई हो सके।", [(C + 'capitol+', '')], 'rise', False),
 ("सालों बाद, कंपनी की मालिक कंपनी, एक सौ उनतीस मिलियन डॉलर देने पर राज़ी हुई।", [(C + 'deal@.3', '')], 'tense', False),
 ("एक स्कूल। एक खेल का मैदान। सैकड़ों घर। सब ज़हर के ऊपर, एक डॉलर में बेच दिए गए।", [(C + 'empty', 'glow')], 'sad', True),
 ("क्या आप उस मोहल्ले में घर ख़रीदते? कमेंट में बताइए।", [(C + 'hook', 'glow'), (C + 'street', '')], 'end', False),
]
TARGET = 130
