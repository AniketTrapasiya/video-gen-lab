"""ज़हर की कहानी (Hindi, Kahani Pitara): बच्चों के दूध का घोटाला. Same pictures as formula (English), Hindi narration, ~130 s (user 27 Dec 2026).
Facts as in formula.py: formula pushed in poor countries in the 1960s-70s; saleswomen dressed as nurses ('milk nurses'); free samples in maternity wards until the mother's own milk dried up; tins expensive so
formula was watered down, mixed with unsafe water, bottles hard to sterilise -> diarrhoea, malnutrition; 1974 War on Want report 'The Baby Killer'; Swiss group's translation 'Nestle kills babies';
Nestle sued for libel, won in 1976 on the title, the judge told it to change its marketing; 1977 US boycott (INFACT); 1981 WHO Code on marketing breast-milk substitutes,
118 votes to 1 (USA against); Lancet 2016: better breastfeeding could save ~820,000 young children a year. Respectful pictures, no sick babies.
Story loop (docs/shorts-rules.md, 30 Dec): stakes = babies of the poorest mothers (line 0); question = how can milk kill, what happened to the company (line 1); head fake = the company wins the case, but the judge tells it to change (15, 16); re-hooks = lines 1, 7, 10, 15."""
from formula import STYLE
EP, TITLE, NEXT = 'बच्चों का दूध', 'ज़हर की कहानी', 'ऐसी ही सच्ची कहानियाँ: जल्द आ रही हैं'
HOOK = 'बच्चों का दूध\\Nजो जान ले गया'
CARDS = {}
KEYS = {'पानी', 'नर्सें', 'मुक़दमा', 'फ़ॉर्मूला', 'दूध', 'मुफ़्त', 'अमेरिका', 'बहिष्कार', 'जीत', 'जज'}
TITLES = [('नर्सें', 'मिल्क नर्सें', 'slide'), ('पानी', 'ढेर सारा पानी', 'slide'), ('जीत', 'केस जीत गई?', 'punch'), ('बहिष्कार', 'बहिष्कार शुरू', 'punch')]
CTA = 'अभी फ़ॉलो करें'
ASK = 'क्या इन कंपनियों को सज़ा मिलनी चाहिए थी?|कमेंट में बताइए'
P = {}
C = 'formula/'
LINES = [
 ("उन्नीस सौ सत्तर के दशक में, दुनिया की सबसे ग़रीब माँओं को बेचा गया एक डिब्बे का दूध, बच्चों की मौतों से जुड़ गया।", [(C + 'hook', 'flash'), (C + 'hook+', '')], 'hook', True),
 ("दूध से जान कैसे जा सकती है? और कंपनियों का क्या हुआ?", [(C + 'hook@.5', ''), (C + 'hook+', '')], 'tense', True),
 ("अमीर देशों में, बच्चे कम पैदा हो रहे थे। तो फ़ॉर्मूला दूध की कंपनियों ने, अफ़्रीका, एशिया, और लैटिन अमेरिका का रुख़ किया।", [(C + 'hq', '')], 'mystery', False),
 ("बड़े बड़े होर्डिंग्स पर, गोल मटोल, खुश बच्चे दिखते थे। संदेश सीधा था। मॉडर्न माँएं, फ़ॉर्मूला दूध देती हैं।", [(C + 'ad+', '')], 'tense', False),
 ("फिर आईं, मिल्क नर्सें। नर्स की वर्दी पहने हुए, सेल्स वाली औरतें।", [(C + 'nurse', ''), (C + 'nurse+', '')], 'threat', True),
 ("वो प्रसूति वार्ड में जातीं, और नई माँओं को, फ़ॉर्मूला के मुफ़्त डिब्बे थमा देतीं।", [(C + 'ward', ''), (C + 'ward+', '')], 'tense', False),
 ("लेकिन माँ का दूध, पिलाने से ही बनता रहता है। कुछ दिन स्तनपान बंद करो, और दूध सूखने लगता है।", [(C + 'dry', 'shake')], 'threat', False),
 ("जब मुफ़्त डिब्बे ख़त्म हुए, तो लौटने का रास्ता नहीं बचा। अब उन्हें दूध ख़रीदना पड़ता।", [(C + 'dry+', '')], 'sad', False),
 ("और एक डिब्बे में, परिवार की कमाई का बड़ा हिस्सा चला जाता था।", [(C + 'shop', ''), (C + 'shop+', '')], 'sad', False),
 ("तो माँएं उसे लंबा चलातीं। थोड़ा सा पाउडर, ढेर सारा पानी।", [(C + 'thin', '')], 'sad', False),
 ("और पानी? अक्सर नदी और कुओं का। न उसे उबालने का साधन, न बोतलें साफ़ करने का।", [(C + 'water@.4', ''), (C + 'water+', '')], 'threat', True),
 ("बच्चों को दस्त होने लगे। वो कुपोषित हो गए। क्लिनिक भरने लगे।", [(C + 'clinic@.5', ''), (C + 'clinic+', '')], 'sad', False),
 ("डॉक्टरों को पैटर्न दिखने लगा। कुछ ने इसे नाम दिया, कमर्शियोजेनिक मालन्यूट्रिशन। यानी, मार्केटिंग से पैदा हुई भूख।", [(C + 'doctor', ''), (C + 'doctor+', 'flash')], 'tense', True),
 ("उन्नीस सौ चौहत्तर में, ब्रिटेन की एक संस्था ने एक रिपोर्ट छापी। उसका नाम था: द बेबी किलर।", [(C + 'report', 'flash')], 'threat', True),
 ("स्विट्ज़रलैंड के एक ग्रुप ने उसका अनुवाद किया, एक नए नाम के साथ। नेस्ले बच्चों को मारती है।", [(C + 'report+', '')], 'threat', False),
 ("नेस्ले ने उन पर मुक़दमा कर दिया। और उन्नीस सौ छिहत्तर में, कंपनी वो केस जीत गई, उस नाम की वजह से।", [(C + 'court', ''), (C + 'court+', '')], 'tense', False),
 ("लेकिन जज ने नेस्ले से कहा, कि उसे फ़ॉर्मूला बेचने का अपना तरीक़ा बदलना होगा।", [(C + 'court@.7', '')], 'tense', False),
 ("उन्नीस सौ सतहत्तर में, अमेरिका में बहिष्कार शुरू हुआ। वो यूरोप तक फैला, और सालों चला।", [(C + 'protest@.5', 'dust'), (C + 'boycott', '')], 'rise', False),
 ("उन्नीस सौ इक्यासी में, विश्व स्वास्थ्य संगठन ने, ऐसी मार्केटिंग रोकने के एक नियम पर वोट किया। एक सौ अठारह देशों ने हाँ कहा। सिर्फ़ एक ने ना कहा। अमेरिका।", [(C + 'vote@.4', ''), (C + 'vote+', 'flash')], 'rise', True),
 ("कार्यकर्ता कहते हैं, कि आज भी, कई देशों में ये नियम तोड़े जाते हैं।", [(C + 'hq+', '')], 'tense', False),
 ("आज डॉक्टरों का अनुमान है, कि अगर ज़्यादा माँएं स्तनपान कराएं, तो हर साल आठ लाख से ज़्यादा छोटे बच्चों की जान बच सकती है।", [(C + 'mother@.5', 'glow')], 'sad', False),
 ("इसे मॉडर्न बताकर बेचा गया। सेहतमंद बताकर। पर दुनिया के लाखों सबसे ग़रीब बच्चों के लिए… ये दोनों में से कुछ भी नहीं था।", [(C + 'hope', 'glow')], 'rise', True),
 ("क्या ऐसे विज्ञापनों पर रोक लगनी चाहिए? कमेंट में बताइए।", [(C + 'hook', 'glow'), (C + 'hook+', '')], 'end', False),
]
TARGET = 130
