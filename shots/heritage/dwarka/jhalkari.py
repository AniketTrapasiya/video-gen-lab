"""अनसुने योद्धा: झलकारी बाई (झाँसी, 1858). Same LINES/P format as adalaj.py.
Records of the time, told as fact: Sir Hugh Rose's despatch on Jhansi (30 April 1858, printed in G. W. Forrest, Selections, vol. 4, 1912): the siege, women seen working in the batteries and carrying ammunition,
the storming on 3 April, the Rani's flight, the pursuit to Bhander and the unfinished breakfast; Thomas Lowe, Central India during the Rebellion (1860): the same dates, the fort found empty on the morning of 5 April;
Vishnubhat Godse, Majha Pravas (eyewitness, printed 1907): the Rani rode out with a maid on another horse. Also Wikipedia (Siege of Jhansi, Rani of Jhansi, Jhalkaribai), India Post (stamp of 22 July 2001), President's office and Pioneer (Bhopal statue).
Later tradition, always told with 'कहते हैं' / 'कहानी': her village, family, likeness to the Rani, women's unit, husband Puran, the disguise, the ride to the camp, being recognised, both endings.
The disguise as told today is in Vrindavan Lal Verma's novel Jhansi Ki Rani (1946; the text was read), where she is freed after a week; neither Rose nor Lowe mentions a false Rani.
Left out because disputed or unverifiable: birth date 22 November 1830, the tiger and leopard stories, the death dates (4 or 5 April 1857/1858, 1881), Rose's 'one per cent of Indian women' line (it is dialogue in the novel),
the traitor Dulhaju, how the Rani left the fort (jump on horseback, window), numbers of defenders and dead, and the claim that Godse names Jhalkari as a maid (often repeated; the maid of the escape has no name in the passage read).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the life of the besieged Rani (line 2); question = who rode out as the Rani, and is it true (line 0); head fake = the papers of the time never mention a false Rani (20, real); re-hooks = lines 1, 10, 15, 20, 23."""
EP, TITLE, NEXT = 'पूरी कहानी', 'झलकारी बाई', 'अगली कहानी: कैलाश मंदिर'
HOOK = 'रानी के वेश में\\Nकौन थी?'
CARDS = {}
KEYS = {'काग़ज़', 'असली', 'छावनी', 'रानी', 'वेश', 'पहेली', 'नकली', 'झलकारी', 'नाम'}
TITLES = [('घेर', 'झाँसी घिर गई', 'punch'), ('शक्ल', 'रानी जैसी शक्ल', 'slide'), ('छावनी', 'सीधे दुश्मन के बीच', 'punch'), ('नकली', 'काग़ज़ चुप हैं', 'slide')]
CTA = 'अगली कहानी के लिए फ़ॉलो करें'
ASK = 'झलकारी की कहानी सच है?|कमेंट में बताइए'
MUSIC = 2     # score palette (../score.py), set so neighbours in the release order sound different
TARGET = 105
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, dramatic shadows, "
         "detailed background, 1850s india, jhansi, bundelkhand, historical, single image, no text, no letters, no writing")
JHAL = "indian woman soldier, adult woman, dark brown skin, black hair tied in a bun, plain maroon cotton saree tucked for riding, leather sword belt, simple glass bead necklace, brave eyes"
DISG = "indian woman warrior dressed as a queen, adult woman, dark brown skin, black hair, white turban with a jewel, cream silk saree tucked for riding, green glass bead necklace, brave eyes"
RANI = "indian maratha queen, adult woman, light brown skin, black hair, white turban with a pearl string, pink silk saree tucked for riding, pearl necklace, curved sword"
ROSE = "british general of the 1850s, adult man in his fifties, pale skin, grey side whiskers, red army coat with gold buttons"
REDS = "british soldiers of the 1850s in red coats and white cap covers"
P = {
 'hook':    (f"solo, {DISG}, close-up face high in the frame, looking at the viewer, sitting on a brown horse, dawn light, blurred white army tents behind, soft shadow at the bottom, full frame picture", 6501),
 'fort':    ("wide view of a huge grey stone fort on a rocky hill above an old indian walled town, dry land, clear morning light, no humans", 6502),
 'revolt':  ("a crowd of indian soldiers and villagers in turbans marching at dusk with burning torches and swords, seen from the side, dust, orange sky", 6503),
 'rani':    (f"solo, {RANI}, standing on a stone fort balcony, hand on her sword hilt, proud calm face, morning light, waist-up", 6504),
 'heir':    (f"a {RANI}, sitting on a low throne with a small indian prince boy in a turban sitting beside her, stone palace hall, oil lamps, front view, calm", 6505),
 'siege':   (f"long rows of white army tents and {REDS} on a dry plain, a big stone fort on a hill far behind, hot hazy sunlight, wide shot", 6506),
 'rose':    ("solo, old british general of the 1850s, adult man of about fifty-five, pale pink skin, grey hair, big grey side whiskers and moustache, red army coat with gold buttons, holding a small brass hand telescope to his eye, rocky ridge, bright daylight, waist-up", 6547),
 'wall':    ("a long high thick stone city wall with round bastions, old bronze cannon looking out over the top, low angle, blue sky, no humans", 6508),
 'shells':  ("night sky over an old indian walled town, glowing cannon shells falling in long arcs, orange smoke, dark stone fort silhouette, wide shot, no humans", 6509),
 'repair':  ("adult indian townsmen in turbans and women in sarees stacking stones to repair a broken city wall at night, torch light, seen from behind", 6510),
 'report':  ("close-up of an adult man's pale hand in a red coat sleeve writing with a quill pen on paper covered in tiny scribbled lines, candle light, dark tent", 6511),
 'women':   ("adult indian women in cotton sarees carrying round iron cannonballs in baskets along the top of a stone fort wall, a bronze cannon beside them, smoke, afternoon sun", 6512),
 'gunner':  ("solo, adult indian woman in a plain blue saree, brown skin, soot on her cheek, standing beside a big bronze cannon on a fort wall, holding a burning torch, determined face, smoke", 6513),
 'tatya':   ("a large army of indian horsemen and foot soldiers in turbans with flags crossing a shallow rocky river at sunset, dust, wide shot from far", 6514),
 'ladders': (f"{REDS} climbing tall wooden ladders against a high stone city wall in blue moonlight, smoke, seen from below, tense", 6515),
 'street':  ("narrow old indian town street at dusk, thick smoke, broken doors, small fires, abandoned swords and shields on the ground, no humans", 6516),
 'trapped': (f"solo, {RANI}, seen from behind, looking down from a dark fort window at a smoking town far below, night, orange glow", 6517),
 'teller':  ("an old indian grandmother with white hair in a cotton saree telling a story beside a clay oil lamp in a mud house courtyard, adult villagers sitting around her, starry night", 6518),
 'village': ("a small bundelkhand village of mud houses with tiled roofs, neem tree, a wooden handloom with white cloth in an open veranda, stone fort on a far hill, morning, no humans", 6519),
 'jhal':    ("solo, indian woman soldier, adult woman, dark brown skin, black hair tied in a bun, full maroon blouse with sleeves covering both shoulders, maroon cotton saree tucked for riding, leather sword belt, holding a sword, village lane, morning light, brave eyes, waist-up", 6560),
 'train':   (f"adult indian women in tucked cotton sarees practising with swords and round shields in a stone fort courtyard, {JHAL} in front, dust, morning sun", 6521),
 'puran':   ("solo, indian gunner, adult man, dark brown skin, thick black moustache, white turban, white cotton tunic, standing beside a bronze cannon on a fort wall, smoke, serious face", 6522),
 'escape':  (f"solo, {RANI}, riding a white horse fast through a dark stone gate at night, torch light behind, motion, side view", 6523),
 'dress':   ("solo, indian woman warrior, adult woman, dark brown skin, full cream blouse with long sleeves, cream silk saree, green glass bead necklace, white turban with a jewel, both hands adjusting the turban, looking into a small mirror, mud house room, one oil lamp, determined face, waist-up", 6564),
 'ride':    (f"solo, {DISG}, riding a brown horse slowly towards rows of white army tents, seen from behind, misty dawn, wide shot", 6525),
 'camp':    (f"{DISG}, sitting upright on a brown horse, surrounded by surprised {REDS} standing on the ground, white tents, dawn light, low angle", 6526),
 'meal':    ("inside an empty open field tent at morning, a brass plate with half eaten flatbread and a brass cup on a carpet, fallen cushion, hoof marks in the dust outside, no humans", 6527),
 'priest':  ("solo, elderly maharashtrian brahmin scholar, adult man, brown skin, clean-shaven, small round red and white pagdi turban, white dhoti and white shawl, writing with a reed pen on loose paper sheets, oil lamp, night", 6568),
 'statue':  ("present day, a tall bronze statue of an indian woman warrior on a horse holding a raised sword, stone pedestal with marigold garlands, city park, blue sky, low angle, no humans", 6529),
}
LINES = [
 ("झाँसी की रानी बनकर, अंग्रेज़ों के सामने कौन गई? और क्या ये सच है?", [('hook', 'glow'), ('camp', ''), ('hook@.5,.36+', 'glow')], 'hook', True),
 ("लोग कहते हैं, झलकारी बाई। पर इस कहानी में, एक पहेली है।", [('jhal', ''), ('fort', '')], 'mystery', False),
 ("दाँव पर थी, किले में घिरी, रानी की जान।", [('trapped', ''), ('rani+', '')], 'tense', True),
 ("साल था अठारह सौ अट्ठावन। रानी लक्ष्मीबाई के गोद लिए बेटे को, अंग्रेज़ों ने वारिस नहीं माना था।", [('revolt', 'dust'), ('rani', ''), ('heir', '')], 'history', False),
 ("मार्च में जनरल ह्यूग रोज़ की फ़ौज ने, झाँसी को घेर लिया। कई दिन गोले बरसे, दीवार टूटती, लोग फिर जोड़ देते।", [('siege', 'dust'), ('wall', ''), ('shells', 'shake'), ('repair', 'dust')], 'threat', True),
 ("जनरल रोज़ ने अपनी रिपोर्ट में, एक ख़ास बात लिखी।", [('report', ''), ('rose@.5,.3+', '')], 'mystery', False),
 ("झाँसी की औरतें, तोपों के पास काम करती, और गोला बारूद ढोती दिखीं।", [('women', 'dust'), ('gunner', 'flash')], 'rise', True),
 ("ये उसी समय का काग़ज़ है। पर उन औरतों का नाम नहीं लिखा।", [('report+', ''), ('gunner@.5,.3+', '')], 'mystery', False),
 ("तात्या टोपे करीब बीस हज़ार लोग लेकर आए। पर बेतवा के पास, हार गए।", [('tatya', 'dust'), ('tatya+', '')], 'tense', False),
 ("तीन अप्रैल को अंग्रेज़, सीढ़ियों और टूटी दीवार से, शहर में घुस आए।", [('ladders', 'shake'), ('ladders+', '')], 'threat', True),
 ("रानी किले में घिर गईं। अब बाहर कैसे निकलें?", [('street', 'dust'), ('trapped', '')], 'tense', False),
 ("यहीं से वो कहानी शुरू होती है, जो लोग सुनाते आए हैं।", [('teller', 'glow'), ('teller+', 'glow')], 'mystery', False),
 ("कहते हैं, झलकारी झाँसी के पास, भोजला गाँव की थीं, एक साधारण कोरी परिवार से।", [('village', ''), ('jhal+', '')], 'warm', False),
 ("कहते हैं, उनकी शक्ल रानी से मिलती थी, और वो महिला टुकड़ी में थीं।", [('jhal@.5,.25+', ''), ('train', 'dust')], 'warm', False),
 ("उनके पति पूरन, कहते हैं, झाँसी की तोप चलाते थे।", [('puran', ''), ('puran+', '')], 'warm', False),
 ("चार अप्रैल की रात, रानी किले से निकलीं। अब अंग्रेज़ पीछा करने वाले थे।", [('escape', 'speed'), ('escape+', 'speed')], 'night', True),
 ("कहते हैं, तब झलकारी ने रानी जैसे कपड़े पहने, और घोड़े पर, सीधे अंग्रेज़ी छावनी चली गईं।", [('dress', 'glow'), ('ride', ''), ('ride+', '')], 'night', False),
 ("कहानी में, सिपाहियों ने पूछा, कौन? वो बोलीं, झाँसी की रानी। ताकि असली रानी दूर निकल जाएँ।", [('camp@.5,.3+', 'flash'), ('hook+', 'glow'), ('escape@.4,.4+', 'speed')], 'rise', True),
 ("फिर वो पहचानी गईं। कोई कहता है, वहीं शहीद हुईं। कोई कहता है, उन्हें छोड़ दिया गया।", [('camp+', 'hush'), ('ride@.5,.4+', 'hush')], 'sad', False),
 ("अब उस समय के काग़ज़ देखिए। रिपोर्ट में, रानी के निकलने का हाल है।", [('report@.5,.5', 'flash'), ('trapped+', '')], 'mystery', True),
 ("घुड़सवार पीछे दौड़े। भांडेर में रानी का, अधूरा नाश्ता तक मिला। पर नकली रानी का, कोई ज़िक्र नहीं। तो क्या ये कहानी झूठ है?", [('meal', ''), ('meal+', ''), ('rose+', '')], 'mystery', False),
 ("उन दिनों झाँसी में रहे, विष्णुभट गोडसे ने लिखा, रानी के साथ एक दासी भी निकली।", [('priest', ''), ('priest+', 'glow')], 'mystery', False),
 ("वेश बदलने की कहानी, वृंदावनलाल वर्मा के उपन्यास में है। वो छपा, करीब अट्ठासी साल बाद।", [('dress+', ''), ('teller@.5,.4+', '')], 'history', False),
 ("पक्का नहीं कह सकते। रिपोर्ट में औरतें हैं, पर उनके नाम नहीं।", [('women+', 'hush'), ('gunner+', 'glow')], 'rise', True),
 ("झलकारी की याद, कोरी समाज ने संभाली। दो हज़ार एक में, भारत ने उन पर डाक टिकट निकाला।", [('village+', ''), ('statue', 'sparkle')], 'warm', False),
 ("भोपाल में उनकी मूर्ति है। जो नाम रिपोर्ट में नहीं, वो लोगों को याद है।", [('statue+', 'glow'), ('jhal@.5,.3', 'glow')], 'rise', False),
 ("आपने झलकारी बाई की कहानी, पहली बार किससे सुनी? कमेंट में बताइए।", [('hook@.5,.25+', 'glow'), ('hook', 'glow')], 'end', False),
]
