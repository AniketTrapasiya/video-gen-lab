"""Writes caption.txt, yt-title.txt, tags.txt into scheduled/en-<ep>-kv/ for the 27 English heritage Shorts."""
import re, sys, importlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
SCHED = Path.home() / '.local/share/video-gen-lab/scheduled'
TAIL_HT = '#IndianHistory #TrueStory #UnknownFacts #DidYouKnow #AnimatedStory #2DAnimation #StoryTime #latestreels #newreels2026 #viral #trending #explorepage #reelsviral #viralreels'
TAIL_TAGS = 'indian history, animated story, 2d animation, newcontent, new content, latest shorts, viral shorts, trending, shorts'
LEG = 'In this animated legend:'; TRUE = 'In this animated true story:'
N_LEG = 'Note: based on legend and old texts; versions differ between sources. The pictures are illustrations.'
D = {}
def ep(k, head, summary, kind, bullets, note, ht, title, tags): D[k] = dict(head=head, summary=summary, kind=kind, bullets=bullets, note=note, ht=ht, title=title, tags=tags)

ep('b1', "Bhangarh Fort: The Curse of India's Most Haunted Fort 👻 (Part 1)",
   "Bhangarh Fort in the Aravalli hills of Rajasthan is a ghost town where no one may stay after sunset. Founded by Raja Bhagwant Das of Amer in 1573 and later ruled by Madho Singh, a general of Akbar, it was once full of markets, mansions and temples. Part 1 of the Bhangarh legend: a holy man's condition, Princess Ratnavati and the sorcerer Singhia.",
   LEG, ["Baba Balu Nath's one condition: the palace shadow must never touch his hut", "Princess Ratnavati, whose beauty was famous far and wide", "The sorcerer Singhia and a bottle of enchanted perfume"],
   "Note: the fort and its founding are history; the stories of Ratnavati, Singhia and Balu Nath are Rajasthani folk legend. The pictures are illustrations.",
   '#BhangarhFort #Bhangarh #HauntedIndia #MostHauntedPlace #Rajasthan #IndianLegends',
   "Bhangarh Fort Curse: India's Most Haunted Fort | Part 1 #shorts",
   'bhangarh fort, bhangarh fort story, bhangarh curse, bhangarh fort history, most haunted place in india, haunted fort, rajasthan haunted fort, princess ratnavati, singhia sorcerer, bhangarh legend, alwar')
ep('b2', "Bhangarh Fort Curse: Why the Town Was Left Empty Forever 👻 (Part 2)",
   "Part 2 of the Bhangarh Fort legend from Rajasthan. Princess Ratnavati turns the sorcerer Singhia's spell against him, and his dying curse is said to doom the town. A war with Ajabgarh, the holy man Baba Balu Nath's broken condition, and the famine of 1783 complete the story of India's most haunted fort.",
   LEG, ["What Princess Ratnavati did with the enchanted perfume", "The sorcerer Singhia's last words", "Why the houses of Bhangarh still have no roofs"],
   "Note: the fort, the temples and the ASI sunset rule are real; the curse stories are folk legend and versions differ. The pictures are illustrations.",
   '#BhangarhFort #Bhangarh #HauntedIndia #MostHauntedPlace #Rajasthan #IndianLegends',
   "Bhangarh Fort Curse: Why No One Stays After Sunset | Part 2 #shorts",
   'bhangarh fort, bhangarh fort story, bhangarh curse, bhangarh fort at night, most haunted place in india, haunted fort, rajasthan haunted fort, princess ratnavati, singhia curse, bhangarh legend, ghost town india')
ep('k1', "Konark Sun Temple: The Boy Who Had One Night to Save 1200 Lives ☀️ (Part 1)",
   "The Konark Sun Temple in Odisha was built as a giant stone chariot for the Sun God, with 24 wheels and 7 horses, under King Narasimha Deva. Legend says 1200 craftsmen led by the sculptor Bishu Maharana worked for twelve years, but the crown stone would not stay. Then Bishu's twelve year old son, Dharmapada, arrived.",
   LEG, ["Why King Narasimha Deva wanted a stone chariot for the Sun God", "A sculptor who never saw his son's face for twelve years", "The king's order: the crown stone by sunrise, or 1200 heads"],
   N_LEG, '#KonarkSunTemple #Konark #Odisha #Dharmapada #SunTemple #IndianLegends',
   "Konark Sun Temple Legend: One Boy, One Night, 1200 Lives | Part 1 #shorts",
   'konark sun temple, konark temple story, konark sun temple history, konark legend, dharmapada, bishu maharana, odisha temple, sun temple odisha, konark mystery, black pagoda')
ep('k2', "Konark Sun Temple: Dharmapada and the Last Stone ☀️ (Part 2)",
   "Part 2 of the Konark Sun Temple legend from Odisha. At midnight, twelve year old Dharmapada climbs the temple where 1200 master craftsmen had failed. Then the legends of the Black Pagoda's giant magnet, the sand the British put inside in 1903, and the wheels that still tell time with sunlight.",
   LEG, ["How a child found the fault the masters missed", "The whispers that followed at dawn", "The magnet legend and why sailors called it the Black Pagoda"],
   "Note: the Dharmapada and magnet stories are legend; the 1903 sand filling and UNESCO status are history. The pictures are illustrations.",
   '#KonarkSunTemple #Konark #Odisha #Dharmapada #BlackPagoda #IndianLegends',
   "Konark Sun Temple Legend: Dharmapada and the Last Stone | Part 2 #shorts",
   'konark sun temple, konark temple story, dharmapada, dharmapada story, konark legend, black pagoda, konark magnet, odisha temple, konark wheel, ten rupee note temple')
ep('d3', "Dwarka Under the Sea: Did Scientists Find Krishna's Lost City? 🌊 (Secrets of Dwarka, Ep 1)",
   "The Mahabharata says Krishna's golden city of Dwarka sank into the sea. In the 1980s, marine archaeologist Dr S. R. Rao and his team found stone walls, round towers and stone anchors on the sea floor off Dwarka, Gujarat, and near Bet Dwarka. Episode 1 of Secrets of Dwarka: legend meets underwater archaeology.",
   LEG, ["How the Mahabharata describes the end of Dwarka", "What divers found on the sea floor", "Why the age of the sunken city is still debated"],
   "Note: the sinking is legend; the underwater finds are real, but their age and link to Krishna are debated. The pictures are illustrations.",
   '#Dwarka #DwarkaUnderwater #LostCity #SecretsOfDwarka #Krishna #Gujarat',
   "Dwarka Under the Sea: Krishna's Lost City Found? | Secrets of Dwarka Ep 1 #shorts",
   "dwarka, dwarka underwater, dwarka under sea, lost city of dwarka, krishna dwarka, sunken city india, dwarka archaeology, sr rao dwarka, bet dwarka, dwarka mystery, secrets of dwarka, gujarat")
ep('d1', "Dwarka: How Krishna's Golden City Rose From the Sea 🌊 (Secrets of Dwarka, Ep 2)",
   "Why did Lord Krishna leave Mathura and build Dwarka on the coast of Gujarat? Jarasandha attacked Mathura seventeen times, then came Kalayavana. Legend says the sea gave up land and Vishwakarma, builder of the gods, raised a city of gold in a single night. Episode 2 of Secrets of Dwarka.",
   LEG, ["Why Krishna led the Yadavas west to the sea", "A city of gold built in one night", "How Krishna came to be called Ranchhod"],
   N_LEG, '#Dwarka #Krishna #SecretsOfDwarka #GoldenCity #Mahabharata #Ranchhod',
   "Dwarka: How Krishna's Golden City Rose From the Sea | Secrets of Dwarka Ep 2 #shorts",
   "dwarka, dwarka story, krishna dwarka, golden city dwarka, how dwarka was built, krishna story, ranchhod, kalayavana, jarasandha, vishwakarma, secrets of dwarka, mahabharata")
ep('abbakka', "Rani Abbakka: The Queen Who Fought the Portuguese ⚔️",
   "Rani Abbakka, queen of Ullal on the coast of Karnataka, refused to pay tax to the Portuguese in the 16th century. From 1555 the Portuguese attacked again and again, each time with a bigger army. One night, with only 200 soldiers, she struck back. A forgotten warrior queen of south India.",
   TRUE, ["Why the spice port of Ullal caught Portugal's eye", "An empty throne, and a night attack", "The betrayal that came when strength could not win"],
   "Note: based on historical accounts and coastal legend; details such as the fire arrows differ between sources. The pictures are illustrations.",
   '#RaniAbbakka #Abbakka #Ullal #Karnataka #WarriorQueen #UnsungHeroes',
   "Rani Abbakka: The Queen Who Fought the Portuguese With 200 Men | True Story #shorts",
   'rani abbakka, abbakka chowta, rani abbakka story, queen of ullal, ullal, warrior queen india, portuguese in india, karnataka history, abbakka rani, unsung heroes, indian queen')
ep('lepakshi1', "Lepakshi Temple: The Hanging Pillar That Does Not Touch the Ground 🛕 (Part 1)",
   "The Lepakshi temple in Andhra Pradesh, home of Veerabhadra, has a hanging pillar: a stone pillar with a gap under it so thin you can pass a cloth through. Built about 500 years ago by the brothers Virupanna and Veeranna, officials of Vijayanagara king Achyuta Deva Raya. Part 1 of the Lepakshi story.",
   LEG, ["What happened when a British engineer tried to move the pillar", "How the roof may still stand", "The Jatayu legend behind the name Lepakshi"],
   "Note: the temple and pillar are real; the engineer and Jatayu stories are legend. The pictures are illustrations.",
   '#Lepakshi #LepakshiTemple #HangingPillar #AndhraPradesh #Vijayanagara #IndianTemples',
   "Lepakshi Temple: The Hanging Pillar Mystery Nobody Can Explain | Part 1 #shorts",
   'lepakshi temple, lepakshi hanging pillar, hanging pillar, lepakshi temple mystery, lepakshi, veerabhadra temple, andhra pradesh temple, vijayanagara, jatayu lepakshi, temple mystery india')
ep('lachit', "Lachit Borphukan: The General Who Fought the Mughals With a Fever ⚔️",
   "Lachit Borphukan, general of the Ahom kingdom of Assam, won back Guwahati from the Mughals in 1667. When Aurangzeb sent Raja Ram Singh with a huge army, Lachit chose to fight on the Brahmaputra. In March 1671, sick with a high fever, he went out on the river with seven boats. The story of the Battle of Saraighat.",
   TRUE, ["How the Ahoms won back Guwahati in one night", "Why Lachit chose the river over open plains", "A fevered general and seven boats against a Mughal fleet"],
   "Note: based on Ahom chronicles and Mughal records; some details are legend and numbers differ between sources. The pictures are illustrations.",
   '#LachitBorphukan #Lachit #Assam #Ahom #Saraighat #UnsungHeroes',
   "Lachit Borphukan: The Fevered General Who Stopped the Mughals | True Story #shorts",
   'lachit borphukan, lachit borphukan story, battle of saraighat, saraighat, ahom kingdom, assam history, lachit diwas, ahom vs mughal, brahmaputra battle, unsung heroes, northeast india')
ep('d4', "Rukmini Temple Dwarka: Why Rukmini Lives Far From Krishna 🛕 (Secrets of Dwarka, Ep 3)",
   "The Rukmini Devi temple stands about two kilometres outside Dwarka, Gujarat, away from Krishna's temple. The Skanda Purana says it began with the angry sage Durvasa and one sip of water. Episode 3 of Secrets of Dwarka: the legend, and the stone temple, believed to be about 800 years old, that stands there today.",
   LEG, ["The strange condition Durvasa set for Krishna and Rukmini", "One sip of water, and a curse", "Why devotees offer drinking water here"],
   N_LEG, '#RukminiTemple #Dwarka #Rukmini #Durvasa #SecretsOfDwarka #Krishna',
   "Rukmini Temple Dwarka: Why Is Rukmini Far From Krishna? | Secrets of Dwarka Ep 3 #shorts",
   'rukmini temple dwarka, rukmini devi temple, rukmini temple story, durvasa curse, rukmini curse, dwarka temple, krishna rukmini, dwarka, secrets of dwarka, skanda purana, gujarat temple')
ep('lepakshi2', "Lepakshi Temple: The Mystery of the Red Eye Marks on the Wall 🛕 (Part 2)",
   "Two red marks on a wall of the Lepakshi temple in Andhra Pradesh are said to be the eyes of its builder, Virupanna. Folklore says the Vijayanagara king punished him for spending the treasury. But about twenty inscriptions on the temple tell a different story. Part 2 of the Lepakshi story.",
   TRUE, ["The folk tale of Virupanna and the empty treasury", "Why the wedding hall has no roof", "What the stone inscriptions really say"],
   "Note: the eye story is folklore; scholars do not accept it as history. The pictures are illustrations.",
   '#Lepakshi #LepakshiTemple #Virupanna #AndhraPradesh #Vijayanagara #IndianTemples',
   "Lepakshi Temple: Whose Eyes Are on This Wall? Truth or Tale | Part 2 #shorts",
   'lepakshi temple, lepakshi temple story, lepakshi eyes, virupanna, lepakshi temple mystery, lepakshi unfinished mandapa, kalyana mandapa, andhra pradesh temple, vijayanagara, lepakshi history')
ep('adalaj', "Adalaj Stepwell: Who Really Built This 5 Storey Well? 🏛️",
   "The Adalaj stepwell near Ahmedabad, Gujarat, goes five storeys under the ground. Folk tales say Queen Rudabai finished it for Sultan Mahmud Begada and then gave her life in its waters. But a Sanskrit inscription on its own wall, dated 1499, tells another story. Folk tale versus the words carved in stone.",
   TRUE, ["What a stepwell is, and why dry Gujarat needed one", "The folk tale of Queen Rudabai and the Sultan", "What the 1499 inscription says, and what it leaves out"],
   "Note: the folk tale is legend; the inscription and building details are history. The pictures are illustrations.",
   '#AdalajStepwell #Adalaj #Stepwell #Gujarat #Ahmedabad #Rudabai',
   "Adalaj Stepwell: The Folk Tale vs the Inscription in Stone | True Story #shorts",
   'adalaj stepwell, adalaj ni vav, adalaj stepwell history, adalaj stepwell story, rani rudabai, stepwell gujarat, ahmedabad, mahmud begada, indian stepwell, gujarat history')
ep('d2', "Gandhari's Curse: Why a Mother Cursed Lord Krishna 🔱 (Secrets of Dwarka, Ep 4)",
   "After the Mahabharata war, Gandhari, mother of the hundred Kauravas, cursed Krishna: in 36 years his own clan, the Yadavas of Dwarka, would destroy itself. Then some Yadava boys played a joke on great sages, and a second curse followed. Episode 4 of Secrets of Dwarka.",
   LEG, ["Why Gandhari blamed Krishna for the war", "Samba's prank and the iron club", "What grew from the powder thrown into the sea"],
   N_LEG, '#Gandhari #GandhariCurse #Krishna #Mahabharata #SecretsOfDwarka #Dwarka',
   "Gandhari's Curse on Krishna: Did It Come True? | Secrets of Dwarka Ep 4 #shorts",
   "gandhari curse, gandhari curse krishna, gandhari, krishna story, yadava destruction, samba iron club, mahabharata story, dwarka, secrets of dwarka, end of yadavas, bhagavata purana")
ep('d5', "Krishna and Sudama: How One Fistful of Rice Changed a Fate 🍚 (Secrets of Dwarka, Ep 5)",
   "Krishna and Sudama studied in the same ashram as boys. Years later, Krishna was lord of golden Dwarka and Sudama was so poor there was nothing to eat at home. From the Bhagavata Purana: the story of a poor friend, four handfuls of flattened rice and Bet Dwarka in Gujarat. Episode 5 of Secrets of Dwarka.",
   LEG, ["A storm in the forest that two boys never forgot", "How Krishna welcomed his poor friend", "The bundle of rice Sudama was ashamed to show"],
   N_LEG, '#KrishnaSudama #Sudama #Krishna #BetDwarka #SecretsOfDwarka #Friendship',
   "Krishna and Sudama: One Fistful of Rice Changed Everything | Secrets of Dwarka Ep 5 #shorts",
   "krishna sudama, krishna sudama story, sudama, sudama rice, krishna and sudama friendship, bet dwarka, dwarka, krishna story, bhagavata purana, secrets of dwarka, friendship story")
ep('d6', "Gopi Talav Dwarka: Did the Gopis Turn Into Yellow Clay? 🪷 (Secrets of Dwarka, Ep 6)",
   "Gopi Talav near Dwarka, Gujarat, gives the yellow clay called gopi chandan that Krishna devotees wear as tilak. A local belief says the gopis of Vrindavan sank into this earth. But the Skanda Purana and the Garga Samhita tell it differently. Episode 6 of Secrets of Dwarka: three versions of one love story.",
   LEG, ["The gopis who waited for Krishna to come back", "Uddhava's chariot and a broken hope", "Where the gopi chandan clay comes from: three versions"],
   N_LEG, '#GopiTalav #GopiChandan #Gopis #Krishna #SecretsOfDwarka #Dwarka',
   "Gopi Talav Dwarka: Did the Gopis Turn Into Clay? | Secrets of Dwarka Ep 6 #shorts",
   "gopi talav, gopi talav dwarka, gopi chandan, gopi chandan tilak, gopis and krishna, radha krishna, uddhava, dwarka, skanda purana, secrets of dwarka, krishna story")
ep('d7', "Dwarkadhish Temple Flag: Who Climbs 150 Feet to Change It? 🚩 (Secrets of Dwarka, Ep 7)",
   "On top of the Dwarkadhish temple in Dwarka, Gujarat, flies a flag 52 yards long, changed several times a day. The Aboti Brahmin families climb the spire with no ladder and no machine. Why 52, who offers the flags, and what happened during Cyclone Biparjoy? Episode 7 of Secrets of Dwarka.",
   TRUE, ["Why the flag is exactly 52 yards long", "The families who climb the spire by hand", "Lightning, a cyclone and the days no flag went up"],
   "Note: the number of daily flag changes differs between sources (five or six). The pictures are illustrations.",
   '#DwarkadhishTemple #DwarkaFlag #Dwarka #Dwarkadhish #SecretsOfDwarka #Gujarat',
   "Dwarkadhish Temple Flag: Who Climbs Up to Change It? | Secrets of Dwarka Ep 7 #shorts",
   "dwarkadhish temple, dwarkadhish temple flag, dwarka flag, dwarka dhwaja, 52 yard flag, dwarka temple, aboti brahmin, cyclone biparjoy dwarka, dwarka, secrets of dwarka, gujarat temple")
ep('d8', "Krishna's Last Day: The Hunter's Arrow and Its Secret 🏹 (Secrets of Dwarka, Ep 8)",
   "Thirty six years after the Mahabharata war, at Prabhas near Somnath, Lord Krishna sat under a peepal tree. A hunter named Jara mistook his foot for a deer. From the Mahabharata and the Bhagavata Purana: the legend of Krishna's last day and Bhalka Tirth in Veraval, Gujarat. Episode 8, the finale of Secrets of Dwarka.",
   LEG, ["How Balarama left the world", "The hunter Jara and a red foot through the leaves", "The secret of the arrow's iron tip"],
   N_LEG, '#KrishnaLastDay #BhalkaTirth #Krishna #Somnath #SecretsOfDwarka #Mahabharata',
   "Krishna's Last Day: The Hunter's Arrow and Its Secret | Secrets of Dwarka Ep 8 #shorts",
   "krishna last day, krishna death story, jara hunter, bhalka tirth, somnath, prabhas, krishna arrow, end of krishna, mahabharata story, dwarka, secrets of dwarka, bhagavata purana")
ep('jhalkari', "Jhalkari Bai: Did She Ride Out Dressed as the Rani of Jhansi? ⚔️",
   "In 1858 the British besieged Jhansi, and Rani Lakshmibai escaped the fort by night. Legend says Jhalkari Bai, a Kori woman from Bhojla village, dressed as the queen and rode to the British camp so the real queen could get away. But what do the papers from that time say? A true story with a puzzle.",
   TRUE, ["The siege of Jhansi and the women at the cannons", "The disguise legend of Jhalkari Bai", "What the British report and Vishnubhat Godse wrote"],
   "Note: the disguise story is a legend not found in records of the time; historians differ. The pictures are illustrations.",
   '#JhalkariBai #Jhansi #RaniLakshmibai #1857Revolt #WomenWarriors #UnsungHeroes',
   "Jhalkari Bai: Did She Really Ride Out as the Rani of Jhansi? | True Story #shorts",
   'jhalkari bai, jhalkari bai story, rani of jhansi, rani lakshmibai, jhansi 1858, siege of jhansi, 1857 revolt, women warriors india, kori community, unsung heroes, indian freedom struggle')
ep('kailasa', "Kailasa Temple Ellora: Carved From One Single Rock 🏛️",
   "The Kailasa temple, cave 16 at Ellora in Maharashtra, is a whole temple cut from one rock, with no bricks and no mortar. Built about 1250 years ago under the Rashtrakuta kings, it was carved from the top down. An old Marathi legend, scholars' estimates and a copper plate from Baroda tell its story.",
   TRUE, ["The legend of a hungry queen and the sculptor Kokasa", "How a temple is cut from the top down", "How much stone was removed, and how long it may have taken"],
   "Note: the Kokasa story is legend; work estimates come from scholars and are not exact. The pictures are illustrations.",
   '#KailasaTemple #Ellora #ElloraCaves #Maharashtra #AncientIndia #Rashtrakuta',
   "Kailasa Temple Ellora: Carved From a Single Rock, Top to Bottom | True Story #shorts",
   'kailasa temple, kailasa temple ellora, kailash temple, ellora caves, ellora cave 16, kailasa temple mystery, rock cut temple, rashtrakuta, maharashtra, ancient india engineering')
ep('matangini', "Matangini Hazra: The Woman Over 70 Who Would Not Drop the Flag 🇮🇳",
   "Matangini Hazra, a widow over seventy from Medinipur in Bengal, was called Gandhi Buri. On 29 September 1942, during the Quit India movement, she led a march on the Tamluk police station with the tricolour in her hand. Then the soldiers opened fire. A forgotten heroine of India's freedom struggle.",
   TRUE, ["A widow at eighteen who joined Gandhi at about sixty", "Five marches from five directions to Tamluk", "What happened near the pond called Ban Pukur"],
   "Note: based on historical accounts and her comrades' writings; some details differ between sources. The pictures are illustrations.",
   '#MatanginiHazra #QuitIndia #Tamluk #Bengal #FreedomFighter #UnsungHeroes',
   "Matangini Hazra: The Old Woman Who Would Not Drop the Flag | True Story #shorts",
   'matangini hazra, matangini hazra story, gandhi buri, quit india movement, tamluk, medinipur, freedom fighter, women freedom fighters, tamralipta jatiya sarkar, unsung heroes, indian freedom struggle')
ep('hampi', "Hampi: Why Did a City as Big as Rome Suddenly Go Empty? 🏛️",
   "Hampi in Karnataka, on the Tungabhadra river, was Vijayanagara, capital of a mighty empire. A Portuguese traveller said it seemed as big as Rome. Then in 1565, four Deccan Sultanates joined hands against Rama Raya at the Battle of Talikota. What really emptied the city? The answer is not so simple.",
   TRUE, ["What travellers wrote about Vijayanagara's markets", "Rama Raya, the four sultans and the Battle of Talikota", "Was the whole city really wiped out?"],
   "Note: based on historical accounts; how much of the city was destroyed is still debated. The pictures are illustrations.",
   '#Hampi #Vijayanagara #BattleOfTalikota #Karnataka #LostCity #AncientIndia',
   "Hampi: Why Did a City as Big as Rome Suddenly Go Empty? | True Story #shorts",
   'hampi, hampi history, vijayanagara empire, battle of talikota, rama raya, hampi ruins, lost city india, hampi stone chariot, virupaksha temple, karnataka history, deccan sultanates')
ep('tirot', "Tirot Sing: The Khasi King Who Fought the British ⚔️",
   "Tirot Sing, King of Nongkhlaw in the Khasi hills of today's Meghalaya, agreed in 1826 to let the British build a road through his land. When trust broke, he led the Khasi warriors in a war of almost four years from the forests and mist. A story of a council, a road and a Khasi oath on salt and a sword.",
   TRUE, ["Why the Khasi council sent the liquor back", "How a road turned into a war", "Why a British officer licked salt off a sword"],
   "Note: British papers and Khasi folk tales tell his surrender differently. The pictures are illustrations.",
   '#TirotSing #Meghalaya #KhasiHills #Khasi #NortheastIndia #UnsungHeroes',
   "Tirot Sing: The Khasi King Who Fought the British for Nearly 4 Years | True Story #shorts",
   'tirot sing, u tirot sing, tirot sing story, khasi hills, meghalaya history, nongkhlaw, anglo khasi war, khasi king, northeast india history, unsung heroes, indian freedom struggle')
ep('gaidinliu', "Rani Gaidinliu: The 16 Year Old Girl the British Feared ⚔️",
   "Gaidinliu was born in 1915 in the Rongmei Naga community of Manipur. At about sixteen she told the hill villages not to pay taxes to the British, and the Assam Rifles hunted her across today's Assam, Nagaland and Manipur. Captured in 1932, she was jailed for life. Nehru named her Rani.",
   TRUE, ["The Heraka movement and her cousin Jadonang", "A teenage girl on the run from the Assam Rifles", "Why the British refused to free her"],
   "Note: based on historical accounts; some details differ between sources. The pictures are illustrations.",
   '#RaniGaidinliu #Gaidinliu #Manipur #Naga #NortheastIndia #UnsungHeroes',
   "Rani Gaidinliu: The 16 Year Old Girl the British Jailed for Life | True Story #shorts",
   'rani gaidinliu, gaidinliu, gaidinliu story, naga freedom fighter, manipur history, heraka movement, jadonang, northeast india history, women freedom fighters, unsung heroes, indian freedom struggle')
ep('q1', "Kuyili: The Forgotten Woman Warrior of Sivaganga 🔥 (Part 1)",
   "In 1772 the British East India Company and the Nawab of Arcot attacked Sivaganga in Tamil Nadu. Queen Velu Nachiyar fled into the forests and spent eight years training an army of women, named after the shepherd girl Udaiyal. Its commander was Kuyili. Part 1 of the story of Kuyili.",
   TRUE, ["Why the shepherd girl Udaiyal never spoke", "Queen Velu Nachiyar's oath and her army of women", "The British armoury that stood in the way"],
   "Note: based on Tamil history and folk tradition; Kuyili's story is not found in British records and details differ. The pictures are illustrations.",
   '#Kuyili #VeluNachiyar #Sivaganga #TamilNadu #WomenWarriors #UnsungHeroes',
   "Kuyili: The Forgotten Woman Warrior Who Became a Living Torch | Part 1 #shorts",
   'kuyili, kuyili story, velu nachiyar, rani velu nachiyar, sivaganga, udaiyal, women warriors india, tamil nadu history, sivaganga fort, unsung heroes, indian freedom struggle')
ep('q2', "Kuyili and Velu Nachiyar: The Day Sivaganga Was Won Back 🔥 (Part 2)",
   "Part 2 of the story of Kuyili. In 1780, on the festival of Vijayadashami, the women of the Udaiyal army entered Sivaganga fort as worshippers with flower baskets. Queen Velu Nachiyar gave the signal, and Kuyili turned to the British armoury. How the first Indian queen to defeat the British won her kingdom back.",
   TRUE, ["Swords hidden under baskets of flowers", "Kuyili's choice at the armoury", "Why Velu Nachiyar is called Veeramangai"],
   "Note: based on Tamil history and folk songs; Kuyili's story is not found in British records and details differ. The pictures are illustrations.",
   '#Kuyili #VeluNachiyar #Sivaganga #Veeramangai #WomenWarriors #UnsungHeroes',
   "Kuyili and Velu Nachiyar: How Sivaganga Was Won Back in 1780 | Part 2 #shorts",
   'kuyili, kuyili story, velu nachiyar, veeramangai, sivaganga, sivaganga fort, udaiyal army, women warriors india, tamil nadu history, unsung heroes, indian freedom struggle')
ep('p1', "Pavan Khind: Shivaji's Escape From Panhala and Baji Prabhu's Promise ⚔️ (Part 1)",
   "In 1660 Shivaji Maharaj was trapped in Panhala fort by Siddi Jauhar's army. On a night of pouring rain he escaped toward Vishalgad, while the barber Shiva Kashid rode out dressed as him. At the narrow pass of Ghodkhind, Baji Prabhu Deshpande made a promise. Part 1 of the Battle of Pavan Khind.",
   TRUE, ["The months long siege of Panhala", "Shiva Kashid, the barber who looked like Maharaj", "The promise at Ghodkhind: until three cannons fire"],
   "Note: based on Maratha history and tradition; numbers and some details differ between sources. The pictures are illustrations.",
   '#PavanKhind #BajiPrabhu #ShivajiMaharaj #ShivaKashid #Maratha #Panhala',
   "Pavan Khind: Shivaji's Escape and Baji Prabhu's Promise | Part 1 #shorts",
   'pavan khind, pawankhind, battle of pavan khind, baji prabhu deshpande, shivaji maharaj, shiva kashid, panhala fort, vishalgad, ghodkhind, maratha history, siddi jauhar')
ep('p2', "Pavan Khind: How 300 Warriors Held the Pass Until the Cannons Fired ⚔️ (Part 2)",
   "Part 2 of the Battle of Pavan Khind, 1660. Baji Prabhu Deshpande and three hundred warriors held the narrow pass of Ghodkhind against Siddi Masud's army while Shivaji Maharaj rode for Vishalgad. Every year, thousands still walk from Panhala to Pavankhind in the rain.",
   TRUE, ["Five hours in a narrow mountain pass", "The question Baji Prabhu kept asking", "How Ghodkhind got the name Pavankhind"],
   "Note: based on Maratha history and tradition; numbers and some details differ between sources. The pictures are illustrations.",
   '#PavanKhind #BajiPrabhu #ShivajiMaharaj #Maratha #Ghodkhind #Vishalgad',
   "Pavan Khind: 300 Warriors Held the Pass Until the Cannons Fired | Part 2 #shorts",
   'pavan khind, pawankhind, battle of pavan khind, baji prabhu deshpande, shivaji maharaj, ghodkhind, vishalgad, panhala to pavankhind, maratha history, shiva kashid, maratha warriors')

DEV = re.compile('[\u0900-\u097F]'); bad = 0
for k, d in D.items():
    m = importlib.import_module(f'{k}_en'); q = m.ASK.split('|')[0].strip()
    cap = f"{q} Tell us in the comments 👇\n\n{d['head']}\n\n{d['summary']}\n\n{d['kind']}\n" + '\n'.join('• ' + b for b in d['bullets']) + \
          f"\n\nFollow @kathaverse06 for more stories.\n\n{d['note']}\n\n#newcontent {d['ht']} {TAIL_HT}\n"
    tags = d['tags'] + ', ' + TAIL_TAGS; t = d['title']
    nt = len([x for x in tags.split(',')])
    err = []
    if not (60 <= len(t) <= 95) or not t.endswith(' #shorts'): err.append(f'title len {len(t)}')
    if len(cap) >= 2000: err.append(f'caption {len(cap)}')
    if len(tags) >= 380 or not (18 <= nt <= 24): err.append(f'tags {len(tags)} chars {nt} tags')
    if DEV.search(cap + t + tags): err.append('devanagari')
    print(f'{k:10s} title {len(t):3d} cap {len(cap):4d} tags {len(tags):3d}/{nt:2d} {" ".join(err)}'); bad += bool(err)
    if '--write' in sys.argv:
        f = SCHED / f'en-{k}-kv'; (f / 'caption.txt').write_text(cap); (f / 'yt-title.txt').write_text(t + '\n'); (f / 'tags.txt').write_text(tags + '\n')
print('problems:', bad)
