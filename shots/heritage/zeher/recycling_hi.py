"""ज़हर की कहानी (Hindi, Kahani Pitara): प्लास्टिक रीसाइक्लिंग का सच. Same pictures as recycling (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in recycling.py (NPR + PBS Frontline 'Plastic Wars', 2020, from industry documents and interviews): a 1974 industry speech said there was 'serious doubt' recycling plastic would ever be economically viable;
late 1980s public anger at plastic; the industry funded recycling campaigns and ads; 1988 the Society of the Plastics Industry introduced the resin codes, numbers 1-7 inside chasing arrows,
printed even on plastics rarely recycled; Larry Thomas (former SPI president): 'If the public thinks that recycling is working, then they are not going to be as concerned about the environment';
much 'recycled' plastic shipped to Asia; 2018 China stopped taking most of it; only ~9% of all plastic ever made has been recycled (Geyer et al., 2017);
2024 California's attorney general sued ExxonMobil over recycling claims, Exxon denies it. No logos, no text in pictures.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the sea and the honest work of millions of families (lines 1, 2); question = where does the sorted plastic go (line 1); head fake = the arrows were printed even on things almost never recycled (9, real); re-hooks = lines 1, 6, 10, 12."""
from recycling import STYLE
EP, TITLE, NEXT = 'प्लास्टिक का सच', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = 'क्या उन्हें पता था\\Nये नाकाम होगा?'
CARDS = {}
KEYS = {'विदेश', 'तीर', 'धोखा', 'रीसाइकल', 'जला', 'सच', 'निशान', 'परसेंट', 'शक', 'प्लास्टिक'}
TITLES = [('गंभीर', 'गंभीर शक', 'punch'), ('निशान', 'तीन तीरों का निशान', 'slide'), ('चीन', 'चीन ने मना किया', 'slide'), ('नौ', 'सिर्फ़ 9%', 'punch')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'क्या आप अब भी अपना प्लास्टिक अलग करते हैं?|कमेंट में बताइए'
MUSIC = 0
P = {}
C = 'recycling/'
LINES = [
 ("दशकों तक, हमसे कहा गया, कि अपना प्लास्टिक रीसाइकल करो। लेकिन उद्योग के कागज़ात बताते हैं, कि कुछ अंदर के लोगों को ही शक था, कि ये कभी काम करेगा।", [(C + 'hookc', 'flash'), (C + 'hookc+', '')], 'hook', True),
 ("तो वो छांटा हुआ प्लास्टिक, आख़िर जाता कहाँ है?", [(C + 'sort', ''), (C + 'ship', '')], 'tense', True),
 ("बोतलें छांटना, डिब्बे धोना। लाखों परिवार ये रोज़ करते थे, ये मानकर कि इससे मदद मिलती है।", [(C + 'bins', ''), (C + 'bins+', '')], 'mystery', False),
 ("लेकिन उन्नीस सौ चौहत्तर में, उद्योग की एक मीटिंग में, एक वक्ता ने चेताया, कि इस पर गंभीर शक है, कि प्लास्टिक रीसाइकल करना, कभी फ़ायदे का सौदा बन पाएगा।", [(C + 'speech', ''), (C + 'speech+', '')], 'tense', True),
 ("प्लास्टिक को रीसाइकल करना मुश्किल है। इसकी कई क़िस्में हैं। उन्हें मिलाया नहीं जा सकता। और नया प्लास्टिक, सस्ता पड़ता है।", [(C + 'sort@.3', '')], 'tense', False),
 ("अस्सी के दशक के आख़िर तक, लोग ग़ुस्से में थे। समुद्र तट प्लास्टिक से ढके थे। कुछ जगहें इस पर रोक लगाना चाहती थीं।", [(C + 'beach', ''), (C + 'protest', '')], 'threat', False),
 ("तो उद्योग ने एक नया जवाब आगे बढ़ाया। रीसाइक्लिंग।", [(C + 'ads', 'flash')], 'threat', True),
 ("विज्ञापनों में इसका प्रचार हुआ। रीसाइक्लिंग के कार्यक्रमों को पैसे दिए गए।", [(C + 'ads+', '')], 'tense', False),
 ("उन्नीस सौ अठासी में, उन्होंने एक छोटा सा निशान पेश किया। तीन घूमते तीरों के बीच, एक नंबर।", [(C + 'symbol', 'sparkle')], 'mystery', False),
 ("ये लगभग हर प्लास्टिक की चीज़ पर छपने लगा। उन पर भी, जो लगभग कभी रीसाइकल नहीं होती थीं।", [(C + 'symbol+', '')], 'threat', True),
 ("सालों बाद, उद्योग के ग्रुप के एक पूर्व प्रमुख ने, पत्रकारों से कहा…", [(C + 'exec', '')], 'tense', False),
 ("अगर लोगों को लगे कि रीसाइक्लिंग काम कर रही है, तो वो पर्यावरण की उतनी फ़िक्र नहीं करेंगे।", [(C + 'exec+', 'flash')], 'threat', True),
 ("लोगों का छांटा हुआ बहुत सारा प्लास्टिक, विदेश भेज दिया गया, एशिया के देशों में।", [(C + 'ship@.5', 'dust')], 'sad', False),
 ("उसका बड़ा हिस्सा, फेंक दिया गया, या जला दिया गया।", [(C + 'village', ''), (C + 'village+', '')], 'sad', False),
 ("दो हज़ार अठारह में, चीन ने दुनिया का ज़्यादातर प्लास्टिक कचरा लेना बंद कर दिया। अचानक, सच छुपाना मुश्किल हो गया।", [(C + 'landfill@.4', 'shake')], 'threat', True),
 ("अब तक बने सारे प्लास्टिक में से, वैज्ञानिकों का अनुमान है, कि सिर्फ़ नौ परसेंट के आसपास ही रीसाइकल हुआ है।", [(C + 'landfill+', '')], 'sad', True),
 ("बाक़ी, कूड़े के पहाड़ों में है, जला दिया गया, या हमारे समुद्रों में तैर रहा है।", [(C + 'ocean', ''), (C + 'ocean+', '')], 'sad', False),
 ("दो हज़ार चौबीस में, कैलिफ़ोर्निया ने, सबसे बड़ी तेल कंपनियों में से एक पर मुक़दमा किया, ये आरोप लगाकर कि उसने रीसाइक्लिंग के बारे में लोगों को धोखा दिया। कंपनी इससे इनकार करती है।", [(C + 'court', ''), (C + 'court+', '')], 'tense', False),
 ("हमने अपना काम किया। हमने छांटा। हमने धोया। लेकिन बोतल पर बने वो तीर… कभी पूरी कहानी नहीं थे।", [(C + 'end', 'glow')], 'rise', True),
 ("क्या आप अब भी, अपना प्लास्टिक अलग करते हैं? कमेंट में बताइए।", [(C + 'hookc', 'glow'), (C + 'bins', '')], 'end', False),
]
TARGET = 130
