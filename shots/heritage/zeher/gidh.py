"""ज़हर की कहानी 1: गिद्ध (one complete video). LINES = (text, [(picture, fx)], mood, hit). Facts: Frank & Sudarshan study (about 500,000 extra deaths 2000-2005, an estimate); Prakash 2012 (97-99.9% decline); Oaks 2004; ban 2006."""
STYLE = ("masterpiece, best quality, score_7, safe, anime screencap, sharp lineart, clean cel shading, cinematic lighting, "
         "dramatic shadows, detailed background, rural north india 1990s, single image, no text, no letters, no writing")
EP, TITLE, NEXT = 'गिद्ध', 'ज़हर की कहानी', 'अगली कहानी: दुनिया को ज़हर'
HOOK = 'एक दवा\\N5 लाख मौतें'
CARDS = {}
CTA = 'ऐसी सच्ची कहानियों के लिए फ़ॉलो करें'
V = "vulture, scavenger bird with a short thick hooked yellow beak, pinkish naked wrinkled head like a turkey, long bare neck, white feather collar, dark brown wings"
P = {
 'hook':    (f"no humans, one huge {V}, perched on a dead leafless tree, blood red sky, dark clouds, low angle, large in frame, ominous", 5101),
 'eye':     (f"no humans, extreme close-up of the face and eye of an {V}, sad glowing eye, dark background", 5102),
 'flock':   ("no humans, a large flock of vultures landing on a dry field outside an indian village with mud houses, dust, golden light, wide shot", 5103),
 'shadow':  ("indian villagers in dhoti and saree looking up in fear at big vultures circling in the sky above their mud houses, seen from behind, afternoon", 5104),
 'cow':     ("an indian farmer in a white turban and kurta kneeling beside a sick white cow lying in a cowshed, holding a small medicine bottle, worried face, lantern light", 5105),
 'fall':    (f"no humans, an {V} falling down from a tree branch, wings limp, feathers in the air, grey sky, tragic, no blood", 5106),
 'feather': ("no humans, a single large brown feather lying on cracked dry earth, huge empty sky, dead tree far away, lonely, sunset", 5107),
 'river':   ("no humans, polluted indian village river at dawn, green dirty water, garbage and old cloth bundles on the bank, thick fog, flies, eerie", 5108),
 'dogs':    ("no humans, pack of stray dogs with glowing eyes in a dark indian village street at night, growling, one street lamp, fog, menacing", 5109),
 'hospital':("worried indian family sitting on a bench in the corridor of an old government hospital at night, mother in saree holding her child, dim light, sad", 5110),
 'lab':     ("a scientist in a white lab coat and glasses holding up a small glass medicine bottle to the light, shocked face, dark laboratory, microscope", 5111),
 'last':    (f"no humans, one lonely {V} sitting on a high rocky cliff, huge misty valley below, blue dusk", 5112),
 'wings':   (f"no humans, one majestic {V} spreading its huge wings in front of the rising sun, golden light, epic, large in frame", 5113),
}
LINES = [
 ("एक सस्ती सी दवा… और भारत में करीब पाँच लाख लोगों की मौत।", [('hook', 'flash')], 'hook', True),
 ("और सुराग छुपा था… मरते हुए गिद्धों में।", [('eye', 'glow')], 'mystery', False),
 ("कभी गाँव में कोई जानवर मरता, तो गिद्धों का झुंड उसे कुछ ही देर में साफ़ कर देता।", [('flock', 'dust')], 'history', False),
 ("लोग उन्हें मनहूस कहते थे।", [('shadow', '')], 'history', False),
 ("फिर नब्बे के दशक में, दर्द की एक दवा बहुत सस्ती हो गई। डाइक्लोफेनाक। किसान उसे अपनी बीमार गायों को देने लगे।", [('cow', 'dust'), ('cow+', '')], 'mystery', False),
 ("पर जो गिद्ध उन गायों की लाश खाता, उसके गुर्दे फेल हो जाते।", [('fall', 'shake')], 'threat', True),
 ("कुछ ही सालों में, गिद्धों की तीन बड़ी प्रजातियाँ, सत्तानवे फ़ीसदी से ज़्यादा ख़त्म हो गईं।", [('feather', 'dust')], 'sad', False),
 ("अब लाशें खुले में सड़ने लगीं। गंदगी पानी तक पहुँची।", [('river', '')], 'tense', False),
 ("आवारा कुत्ते बढ़े, और साथ में रेबीज़ का ख़तरा।", [('dogs', 'shake')], 'threat', True),
 ("वैज्ञानिकों ने हिसाब लगाया। सिर्फ़ पाँच साल में, करीब पाँच लाख ज़्यादा मौतें।", [('hospital', '')], 'sad', True),
 ("दो हज़ार चार में दवा का राज़ खुला। दो हज़ार छह में, जानवरों के लिए उस पर रोक लगी।", [('lab', '')], 'tense', False),
 ("पर गिद्ध आज भी, पूरी तरह नहीं लौटे।", [('last', 'dust')], 'sad', False),
 ("जिसे हम मौत की निशानी समझते थे… वही हमें ज़िंदा रख रहा था।", [('wings', 'glow')], 'rise', True),
]
