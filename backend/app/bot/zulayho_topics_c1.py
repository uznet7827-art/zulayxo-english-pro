"""Zulayho Teaches English — C1 Grammar (1-30) & C1 Vocabulary (1-30) curriculum."""
from __future__ import annotations

C1_TOPICS: list[dict] = [
    # ==================== C1 GRAMMAR (1-30) ====================
    {
        "track": "grammar", "num": 1, "title": "📘 G1 · Advanced Tense and Aspect Systems",
        "rule_uz": "Qoida: C1 darajada zamon + aspekt (simple/continuous/perfect) ma'noni noziklashtiradi: 'will + V1' hozirgi odat/taxmin uchun (That'll be the courier!), Future Perfect Continuous (will have been + V-ing) ma'lum nuqtagacha davom etgan muddatni ko'rsatadi.",
        "questions": [
            ("By September, Dr. Karimov ___ at the university for thirty years.", "will have been lecturing", ["will lecture", "is lecturing", "lectures"], "Kelajakdagi nuqtagacha ('By September') davom etgan muddat ('for 30 years') -> Future Perfect Continuous."),
            ("There's someone ringing the doorbell. — That ___ be the delivery driver.", "will", ["would", "shall", "must to"], "Hozirgi vaziyat haqidagi kuchli mantiqiy taxmin uchun modal 'will' ishlatiladi."),
            ("I've ___ to reach the director all afternoon, yet her line remains engaged.", "been trying", ["tried", "try", "trying"], "Natijasiz davom etayotgan qayta-qayta urinish — Present Perfect Continuous."),
        ],
    },
    {
        "track": "grammar", "num": 2, "title": "📘 G2 · Narrative Tenses and Complex Time Relationships",
        "rule_uz": "Qoida: Badiiy va akademik bayonda voqealar ketma-ketligini nozik bog'lash: 'Scarcely/Hardly had ... when ...', 'No sooner had ... than ...', 'was to become' (taqdirdagi kelajak).",
        "questions": [
            ("Hardly ___ the podium when the microphone gave a sharp squeak.", "had she reached", ["she reached", "did she reached", "she had reached"], "'Hardly' gap boshida kelganda inversiya: Hardly + had + S + V3 ... when."),
            ("At 22 he published a minor paper that ___ redefine modern linguistics.", "was to", ["would have", "has been", "were to"], "O'tmish nuqtai nazaridan keyinchalik haqiqatda ro'y bergan kelajak taqdir — 'was to + V1'."),
            ("Scarcely had the decree been signed ___ protests erupted.", "when", ["than", "after", "while"], "'Scarcely/Hardly ... when', lekin 'No sooner ... than' juftligi qo'llanadi."),
        ],
    },
    {
        "track": "grammar", "num": 3, "title": "📘 G3 · Advanced Modal Verbs and Modal Perfects",
        "rule_uz": "Qoida: C1 modal iboralar: 'might as well + V1' (boshqa iloji yo'q, shunday qilgan ma'qul), 'couldn't possibly + V1' (aslo imkonsiz), 'shouldn't have + V3', 'could have + V3' (ehtimol/sal qoldi: I could have killed myself!).",
        "questions": [
            ("Since the train is delayed by an hour, we ___ well grab a coffee.", "might as", ["should as", "must as", "ought to"], "'Baribir boshqa ish yo'q, ... qila qolaylik' iborasi — 'might as well'."),
            ("Be careful on those icy steps! You ___ easily have broken your wrist.", "could", ["must", "ought", "would to"], "O'tmishda sodir bo'lishi mumkin bo'lgan xavf — 'could have + V3'."),
            ("She ___ have been thrilled to receive an unconditional Cambridge offer!", "must", ["can't", "needn't", "wouldn't to"], "O'tmishdagi hissiyotga doir deyarli 100% mantiqiy xulosa — 'must have been'."),
        ],
    },
    {
        "track": "grammar", "num": 4, "title": "📘 G4 · Advanced Conditional Structures",
        "rule_uz": "Qoida: C1 shart konstruksiyalari: 'But for + ot' / 'Without + ot' (= If it weren't for / hadn't been for), 'Were it not for...', 'Provided that...', 'Even if...'. 'Suppose/Imagine' ham shart gap yasaydi.",
        "questions": [
            ("___ your timely intervention, the experiment would have failed completely.", "But for", ["Unless", "In case of", "Provided"], "Otdan oldin kelib 'Agar ... bo'lmaganida edi' ma'nosini beruvchi ibora — 'But for'."),
            ("___ the city not invested in metro lines, gridlock would be unbearable today.", "Had", ["Did", "Were", "Should"], "'If the city had not invested' gapining inversiyali qisqa shakli — 'Had the city not...'."),
            ("Even if they ___ to triple the budget now, the deadline cannot move.", "were", ["will", "are", "would"], "'Even if + subject + were to + V1' noreal kelajak shartini bildiradi."),
        ],
    },
    {
        "track": "grammar", "num": 5, "title": "📘 G5 · Mixed Conditionals (Advanced Usage)",
        "rule_uz": "Qoida: Murakkab aralash shartlar: O'tmish sababi + Hozirgi davomiy holat (If + had been V-ing, would be + V-ing) YOKI Doimiy xarakter + O'tmish oqibati + Hozirgi natija zanjiri.",
        "questions": [
            ("Had she been paying attention during the briefing, she ___ confused right now.", "wouldn't be", ["wouldn't have been", "isn't", "won't be"], "O'tmishdagi davomiy shart -> HOZIRGI natija ('right now'): wouldn't be."),
            ("If Timur weren't so stubborn by nature, he ___ apologised days ago.", "would have", ["would", "will have", "had"], "Doimiy shaxsiyat xususiyati -> o'tmishdagi natija ('days ago'): would have + V3."),
            ("Were I fluent in Mandarin, I ___ spent last summer interning in Shanghai.", "could have", ["can have", "will have", "had"], "Hozirgi noreal holat ('Were I...') -> o'tmishdagi imkoniyat ('could have + V3')."),
        ],
    },
    {
        "track": "grammar", "num": 6, "title": "📘 G6 · Inversion after Negative and Restrictive Adverbials",
        "rule_uz": "Qoida: Gap boshiga chiqqanda inversiya (yordamchi fe'l + Ega) talab qiluvchilar: Seldom, Rarely, Never, Little, Only after/when/if (E'TIBOR: inversiya ASOSIY gap qismida!), Not until..., Under no circumstances, On no account.",
        "questions": [
            ("Under no circumstances ___ share your bank PIN with anyone.", "should you", ["you should", "you will", "must you to"], "'Under no circumstances' dan keyin inversiya keladi: should you."),
            ("Only after reading the footnote ___ the hidden irony.", "did I grasp", ["I grasped", "grasped I", "did I grasped"], "'Only after + V-ing' bo'lganda inversiya ikkinchi (asosiy) gapda bo'ladi: did I grasp."),
            ("Not until midnight ___ home from the regional debate tournament.", "did the finalists arrive", ["the finalists arrived", "arrived the finalists", "did the finalists arrived"], "'Not until...' gap boshida bo'lsa, asosiy gap inversiya oladi."),
        ],
    },
    {
        "track": "grammar", "num": 7, "title": "📘 G7 · Inverted Conditionals (Had / Were / Should)",
        "rule_uz": "Qoida: Rasmiy akademik/ish uslubi: Should + S + V1 (1-tur: Should anyone object...), Were + S + to V1 (2-tur: Were she to resign...), Had + S + (not) + V3 (3-tur — ESDA TUTING: inkorda 'not' egadan KEYIN keladi: Had he NOT helped — 'Hadn't he helped' XATO!).",
        "questions": [
            ("___ he not double-checked the coordinates, the probe would have drifted.", "Had", ["Hadn't", "Were", "Should"], "Inversiyali shart gapda 'not' egadan KEYIN keladi ('Had he not...')."),
            ("___ any student wish to appeal the grade, forms are available online.", "Should", ["Were", "Had", "If should"], "1-shartli rasmiy taklif/shart: Should + subject + V1."),
            ("___ the ministry to abolish entrance exams, universities would rely on interviews.", "Were", ["Had", "Should", "Was"], "2-shartli gipotetik rasmiy inversiya: Were + S + to V1."),
        ],
    },
    {
        "track": "grammar", "num": 8, "title": "📘 G8 · Cleft Sentences (It-Cleft and Wh-Cleft)",
        "rule_uz": "Qoida: It-cleft: It was NOT UNTIL + vaqt + THAT...; It is precisely X that/who... Wh-cleft: What + gap + is/was + to V1; The reason why / The thing that / All (that) + gap + is...",
        "questions": [
            ("It was only when I moved abroad ___ how much I missed homemade non.", "that I realised", ["when I realised", "what I realised", "did I realised"], "It-cleft tuzilmasida vaqt iborasidan keyin 'when' EMAS, 'that' qo'yiladi!"),
            ("All she ever wanted ___ a fair opportunity to showcase her research.", "was", ["were", "that was", "what was"], "'All (that) she wanted' birlik ma'no -> fe'l 'was' bo'ladi."),
            ("What the board decided to do next ___ launch a pilot programme in three schools.", "was", ["is been", "were", "did"], "Wh-cleft gapda ('What ... did/decided') fe'l 'is/was' bilan bog'lanadi."),
        ],
    },
    {
        "track": "grammar", "num": 9, "title": "📘 G9 · Fronting and Topicalisation",
        "rule_uz": "Qoida: Fronting — urg'u yoki stilistik bog'lanish uchun to'ldiruvchi, sifat yoki o'rin ravishini gap boshiga olib chiqish: 'Strange as it may seem...', 'Up went the balloon!', 'Such was the force of the wind that...'.",
        "questions": [
            ("___ as it may sound, waking at 5 a.m. dramatically boosted her energy.", "Strange", ["Although strange", "Strangely", "How strange"], "'Sifat + as/though + S + may seem' fronting tuzilmasi ('G'alati tuyulsa ham')."),
            ("___ was the public outcry that the council immediately withdrew the bill.", "Such", ["So", "What", "How"], "'Such + be + noun + that...' inversiyali urg'u tuzilmasi."),
            ("At the foot of the snowy ridge ___ a tiny wooden observatory.", "stood", ["standing", "did stand", "is stood"], "O'rin iborasi gap boshiga chiqqanda fe'l egadan oldin kelishi mumkin: stood a tiny observatory."),
        ],
    },
    {
        "track": "grammar", "num": 10, "title": "📘 G10 · Emphatic Structures (Do / Does / Did)",
        "rule_uz": "Qoida: Kuchaytiruvchi yordamchi fe'l: oddiy tasdiq gapda qarama-qarshilikni keskin ta'kidlash yoki samimiy hisni bildirish uchun DO / DOES / DID + V1 ishlatiladi: 'She DID warn you!', 'Do sit down!'. Shuningdek 'on earth / whatsoever'.",
        "questions": [
            ("I know it looks rough, yet you ___ make remarkable progress this term!", "did", ["were", "have", "are"], "Tasdiq gapda harakatga kuchli urg'u berish — 'you DID make'."),
            ("___ let me know if the updated PDF arrives cleanly.", "Do", ["Make", "Be", "Are"], "Samimiy iltimos buyrug'ini kuchaytirish — 'Do let me know!'."),
            ("There is no evidence ___ to support that rumour.", "whatsoever", ["whenever", "whoever", "however"], "'mutlaqo hech qanday' ma'nosida inkor otdan keyin 'whatsoever' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 11, "title": "📘 G11 · Advanced Passive Constructions",
        "rule_uz": "Qoida: GET-passive kutilmagan/salbiy hodisa (got caught, got promoted). Gerundiy passivi: being + V3 ('I dislike being interrupted'). Infinitiv passivi: to be + V3 / to have been + V3.",
        "questions": [
            ("Most introverts hate ___ interrupted mid-sentence during discussions.", "being", ["to being", "having", "to be been"], "'hate / dislike + V-ing' majhul shakli — 'being + V3'."),
            ("How did the confidential spreadsheet ___ leaked to competitors?", "get", ["becoming", "made", "been"], "Kutilmagan salbiy hodisa uchun jonli nutqda 'get + V3' ishlatiladi."),
            ("The manuscripts appear ___ damaged long before the restoration began.", "to have been", ["to be being", "being", "to had been"], "Oldinroq sodir bo'lgan passiv holat: 'appear to have been + V3'."),
        ],
    },
    {
        "track": "grammar", "num": 12, "title": "📘 G12 · Impersonal Passive Structures",
        "rule_uz": "Qoida: Akademik matnda umumiy fikr/mish-mishni yetkazish (say, think, allege, estimate, rumour): 1) It is estimated that prices will rise. 2) Prices are estimated to rise / to have risen / to be rising.",
        "questions": [
            ("The lost citadel is rumoured ___ beneath the desert dunes.", "to lie", ["lying", "that it lies", "to be lain"], "Shaxsiy bo'lmagan passiv: 'Subject + is rumoured + to + V1'."),
            ("Three rare portraits are alleged ___ stolen from the archive last decade.", "to have been", ["to be", "having been", "to have"], "O'tgan o'g'irlikka ishora qilingani uchun 'to have been stolen'."),
            ("___ is widely believed that bilingualism delays cognitive decline.", "It", ["There", "That", "What"], "Shaxssiz majhul tuzilma boshi: 'It is widely believed that...'."),
        ],
    },
    {
        "track": "grammar", "num": 13, "title": "📘 G13 · Advanced Causative Structures",
        "rule_uz": "Qoida: HAVE sb DOING sth ('kimnidir biror holatga keltirmoq/qo'ymoq': The comedian had everyone laughing), WON'T HAVE sb DOING sth ('bunga yo'l qo'ymayman!'), CAUSE sth TO DO, FORCE/COMPEL sb TO DO.",
        "questions": [
            ("Her witty opening anecdote soon had the entire hall ___.", "laughing", ["laugh", "to laugh", "laughed"], "'have someone doing something' = kimnidir shunday qilishga undamoq/olib kelmoq."),
            ("The strict principal won't have students ___ late without a valid note.", "arriving", ["to arrive", "arrived", "arrive to"], "'won't have somebody + V-ing' = bunga toqat qilmayman / ruxsat bermayman."),
            ("Severe frost caused several water pipes ___ overnight.", "to burst", ["burst", "bursting", "bursted"], "'cause + object + to + V1' (to bilan keladi!)."),
        ],
    },
    {
        "track": "grammar", "num": 14, "title": "📘 G14 · Advanced Reported Speech",
        "rule_uz": "Qoida: Agar nutq paytida aytilgan narsa HOZIR HAM dolzarb/rejada bo'lsa, zamonni orqaga surmaslik mumkin. 'Could/would/should/might/ought to' o'zgarmaydi; 'must' (majburiyat) -> 'had to' ga o'tadi, 'must' (taxmin) o'zgarmaydi.",
        "questions": [
            ("Direct: 'I must finish my thesis tonight.' -> She stressed that she ___ finish it that night.", "had to", ["musted", "should to", "has to"], "Majburiyat bildirgan 'must' bilvosita nutqda 'had to' ga o'tadi."),
            ("Direct: 'He must be joking!' -> She remarked that he ___ be joking.", "must", ["had to", "had been", "ought"], "Mantiqiy taxmin bildirgan 'must' bilvosita nutqda o'zgarmaydi."),
            ("Wait — did Javohir say the seminar ___ at 3 today? Let's hurry!", "starts", ["had started", "would started", "starting"], "Hali kelajakda bo'ladigan dolzarb jadval o'zgarishsiz qolishi mumkin."),
        ],
    },
    {
        "track": "grammar", "num": 15, "title": "📘 G15 · Reporting Verbs and Complex Reporting Patterns",
        "rule_uz": "Qoida: Murakkab fe'l qoliplari: INSIST ON + (someone's) V-ing / THAT + S + (should) V1; ACCUSE sb OF + V-ing; CONGRATULATE sb ON + V-ing; BLAME sb FOR + V-ing; WARN sb AGAINST + V-ing.",
        "questions": [
            ("The safety inspector warned workers ___ entering the tunnel without helmets.", "against", ["not to", "from to", "about not"], "'warn someone against + V-ing' (yoki warn sb not to V1)."),
            ("Ms. Zulayho congratulated the whole group ___ achieving 90% accuracy.", "on", ["for to", "with", "about"], "'congratulate somebody ON + V-ing / noun' (tabriklamoq)."),
            ("Opponents accused the company ___ concealing environmental test results.", "of", ["for", "with", "about"], "'accuse someone OF + V-ing' (ayblamoq)."),
        ],
    },
    {
        "track": "grammar", "num": 16, "title": "📘 G16 · Participle Clauses and Reduced Clauses",
        "rule_uz": "Qoida: Sifatdoshli gapda EGA bir xil bo'lishi SHART! ('Walking down the street, a brick fell' = XATO, g'isht yurmaydi -> dangling participle!). Shuningdek: 'Not having + V3' (inkor sabab), 'Given / Judging from...'.",
        "questions": [
            ("___ never visited Samarkand before, the guests were amazed by Registan.", "Having", ["Being", "To have", "Have"], "'Chunki ilgari bormagan edilar' ma'nosida sabab sifatdoshi: Having never visited..."),
            ("___ carefully at room temperature, the serum remains effective for a month.", "Stored", ["Storing", "Having store", "To storing"], "Majhul shart ma'nosi ('If it is stored...'): Stored carefully..."),
            ("___ not received a confirmation email, I contacted the admissions office.", "Having", ["Being", "Did", "Had"], "Inkor sabab tartibi: 'Not having received...' yoki 'Having not received...'."),
        ],
    },
    {
        "track": "grammar", "num": 17, "title": "📘 G17 · Absolute Constructions",
        "rule_uz": "Qoida: Mutlaq konstruksiya (Absolute Construction) bosh gap egasidan FARQLI egaga ega bo'lgan mustaqil tasviriy iboradir: '[Ot] + V-ing/V3/sifat' yoki 'With + [Ot] + V-ing/sifat'.\nMisol: Weather permitting, we'll dine outside. All tasks completed, he left.",
        "questions": [
            ("Weather ___, the outdoor graduation ceremony will start at 5 p.m.", "permitting", ["permitted", "permits", "to permit"], "Turg'un mutlaq ibora: 'Weather permitting' (= Ob-havo yo'l bersa)."),
            ("___ all equipment packed neatly away, the crew locked the studio.", "With", ["Because", "Having", "Despite of"], "Boshqa egali tasvir: 'With + noun + V3' (With all equipment packed...)."),
            ("Her voice ___ with excitement, Malika announced our team's victory.", "trembling", ["trembled", "to tremble", "was tremble"], "Mustaqil tasviriy ega ('Her voice') + faol V-ing ('trembling')."),
        ],
    },
    {
        "track": "grammar", "num": 18, "title": "📘 G18 · Advanced Relative Clauses",
        "rule_uz": "Qoida: Miqdor + OF + WHOM / WHICH: 'many of whom', 'all of which', 'the majority of whom', 'none of which'. Shuningdek WHATEVER / WHOEVER / WHICHEVER ('qaysi biri bo'lmasin').",
        "questions": [
            ("Forty applicants attended the interview, most of ___ spoke three languages.", "whom", ["who", "them", "which"], "Miqdor/son + 'of' dan keyin odamlar uchun 'whom' (them EMAS, chunki bitta gap!) keladi."),
            ("They offered five elective modules, none of ___ clashed with my schedule.", "which", ["that", "them", "what"], "Narsalar ('modules') bilan 'none of which' qo'llanadi."),
            ("___ method you choose, consistency matters far more than speed.", "Whichever", ["Whatever of", "However", "Who"], "Cheklangan variantlardan birini tanlashda 'Whichever + noun' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 19, "title": "📘 G19 · Non-finite Clauses (Infinitive, -ing and -ed Clauses)",
        "rule_uz": "Qoida: Egasiz/qisqa bog'lanishlar: Infinitiv natija/maqsad uchun ('He woke up ONLY TO FIND snow everywhere' = kutilmagan natija!); '-ing' bir vaqtda; '-ed' passiv holat; 'For + obj + to V1' (It's essential for you to arrive early).",
        "questions": [
            ("She rushed to the gate, only ___ that the plane had already pushed back.", "to discover", ["discovering", "discovered", "to discovering"], "Kutilmagan umidsiz natijani ifodalash qolipi: 'only to + V1'."),
            ("It is vital ___ every candidate to verify their passport details beforehand.", "for", ["of", "to", "that"], "'sifat + for someone + to V1' tuzilmasi ('of' faqat xarakter sifatlarida: kind of you)."),
            ("It was extraordinarily generous ___ you to mentor first-year students free of charge.", "of", ["for", "from", "to"], "Odamning fazilatini baholovchi sifat ('generous, kind, foolish') dan keyin 'of + person' keladi!"),
        ],
    },
    {
        "track": "grammar", "num": 20, "title": "📘 G20 · Complex Gerund and Infinitive Patterns",
        "rule_uz": "Qoida: Perfect Gerund/Infinitive (harakat OLDIN sodir bo'lganini ta'kidlash): 'She was proud of having won', 'He claims to have met the author'. Egalik + Gerundiy (rasmiy): 'Do you mind MY opening the window?'.",
        "questions": [
            ("He proudly claimed ___ climbed all seven continental summits in his twenties.", "to have", ["to", "having", "to had"], "'claim' dan keyin o'tmishdagi harakat uchun Perfect Infinitive: 'to have + V3'."),
            ("Would you object to ___ rescheduling tomorrow's session by thirty minutes?", "my", ["I", "me to", "mine"], "'object to + possessive/object + V-ing' rasmiy qolipi: my rescheduling."),
            ("She was accused of ___ forged the laboratory safety signatures.", "having", ["to have", "have", "had"], "Predlog ('of') dan keyin oldingi jinoyat -> Perfect Gerund: 'having + V3'."),
        ],
    },
    {
        "track": "grammar", "num": 21, "title": "📘 G21 · Subjunctive Mood",
        "rule_uz": "Qoida: Istak/talab mayli (Mandative Subjunctive): suggest, demand, insist, recommend, propose, vital, essential, imperative + THAT + S + [fe'lning to'g'ridan-to'g'ri 1-shakli, -s YO'Q, 'be'!] (yoki 'should + V1').\nMisol: The committee insisted that he resign / be present.",
        "questions": [
            ("The panel recommended that the applicant ___ her portfolio before Friday.", "submit", ["submits", "submitted", "to submit"], "'recommend that + S + V1' (3-shaxs birlikda ham -s qo'yilmaydi!)."),
            ("It is imperative that every visitor ___ escorted inside the cleanroom.", "be", ["is", "are", "was"], "Subjunctive da 'to be' fe'li barcha shaxslar uchun 'be' shaklida qoladi."),
            ("Regulations demand that no hazardous material ___ left unattended.", "be", ["is", "will be", "were be"], "Inkor subjunctive ham 'not be' / 'no ... be' tarzida keladi."),
        ],
    },
    {
        "track": "grammar", "num": 22, "title": "📘 G22 · Wish / If Only / Would Rather / It's Time",
        "rule_uz": "Qoida: O'ZIMIZ uchun: 'I'd rather + V1' (I'd rather stay). BOSHQA ODAM uchun hozir/kelajak: 'I'd rather you + Past Simple' (I'd rather you came tomorrow). IT'S (HIGH) TIME + S + Past Simple ('Allaqachon ... vaqti keldi!').",
        "questions": [
            ("It's high time the city ___ in quieter electric buses.", "invested", ["invests", "will invest", "has invest"], "'It's (high) time + subject + Past Simple' hozirgi kechikkan zaruratni bildiradi."),
            ("I'd rather you ___ anyone about my promotion until the official memo.", "didn't tell", ["don't tell", "not to tell", "won't tell"], "Boshqa odamga ('you') qaratilgan istakda 'would rather + S + Past Simple' keladi."),
            ("Personally, I would rather ___ by train than fly in stormy weather.", "travel", ["to travel", "travelling", "travelled"], "Ega o'zi haqida gapirganda 'would rather + V1' ('to' siz!) ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 23, "title": "📘 G23 · Advanced Hedging and Tentative Language",
        "rule_uz": "Qoida: Akademik ehtiyotkorlik (Hedging): keskin 'This proves' o'rniga muloyim ilmiy iboralar: 'appear/seem to', 'tend to', 'is likely to', 'may partly explain', 'to some extent', 'arguably', 'suggest rather than prove'.",
        "questions": [
            ("Which sentence uses appropriate academic hedging rather than an absolute claim?", "Sleep deprivation tends to impair memory recall.", ["Lack of sleep always destroys human memory.", "Every tired student fails their exams.", "Fatigue proves your brain stops functioning."], "Ilmiy uslubda 'tend to / may / appear to' yumshatuvchi (hedging) vositalar qo'llanadi."),
            ("The new subsidy policy ___ likely to narrow regional income gaps slightly.", "appears", ["proves", "forces", "guarantees"], "'appear likely to' — akademik ehtiyotkor bashorat."),
            ("Early literacy programmes may ___ explain the sharp rise in test scores.", "partly", ["utterly", "undoubtedly", "always"], "Sababning bir qismini kamtarona ko'rsatish — 'may partly explain'."),
        ],
    },
    {
        "track": "grammar", "num": 24, "title": "📘 G24 · Advanced Discourse Markers and Cohesion",
        "rule_uz": "Qoida: Bog'lovchi markerlar: ALBEIT ('garchi ... bo'lsa-da', sifat/qisqa ibora oldidan), NONETHELESS ('shunga qaramay'), CONVERSELY ('aksincha'), INASMUCH AS ('shu darajadaki / chunki'), BY CONTRAST.",
        "questions": [
            ("The restoration succeeded brilliantly, ___ at a much higher cost than planned.", "albeit", ["however", "whereas", "moreover"], "'albeit + prepositional phrase / adjective' ('garchi ... bo'lsa-da') qisqa e'tiroz kiritadi."),
            ("Northern regions saw record rainfall; ___, southern valleys endured severe drought.", "conversely", ["consequently", "furthermore", "similarly"], "Qarama-qarshi holatni keskin taqqoslash — 'conversely' / 'by contrast'."),
            ("The initial sample was tiny; ___, the trend proved consistent in larger trials.", "nonetheless", ["therefore", "specifically", "besides"], "'Shunga qaramasdan' rasmiy zidlovchi — 'nonetheless'."),
        ],
    },
    {
        "track": "grammar", "num": 25, "title": "📘 G25 · Ellipsis and Substitution",
        "rule_uz": "Qoida: Qisqartirish (Ellipsis): takroriy fe'l/infinitivni tashlab faqat 'to' ni qoldirish ('You don't have to stay unless you want to!'), modaldan keyin fe'lni tushirish ('I can't speak Spanish, though Sara can'), 'neither/so do I'.",
        "questions": [
            ("She asked me to attend the Saturday workshop, yet I honestly don't want ___.", "to", ["to attend it not", "wanting", "so"], "Infinitiv takrorini qisqartirishda oxirida 'to' ning o'zi qoldiriladi: don't want to."),
            ("Have they signed the contract yet? — Well, they certainly ought ___ by now.", "to have", ["have", "to be", "did"], "Perfect infinitive qisqartmasi: 'ought to have' (signed tushib qoladi)."),
            ("Jamshid rarely misses a morning run, and ___ does his younger sister.", "neither", ["so", "either", "too"], "'rarely' inkor ma'noli bo'lgani uchun tasdiqlashda 'neither / nor does...' keladi!"),
        ],
    },
    {
        "track": "grammar", "num": 26, "title": "📘 G26 · Advanced Determiners and Quantifiers",
        "rule_uz": "Qoida: A NUMBER OF + ko'plik ot -> KO'PLIK fe'l ('A number of errors were found'). THE NUMBER OF + ko'plik ot -> BIRLIK fe'l ('The number of applicants has doubled'). NONE OF + sanalmaydigan -> birlik; + ko'plik -> rasmiy birlik yoki ko'plik.",
        "questions": [
            ("The number of C1 certificates issued this year ___ risen by 40 percent.", "has", ["have", "were", "are"], "'The number of...' (= soni) egasi birlikda bo'lgani uchun 'has' oladi!"),
            ("A growing number of graduates ___ opting for remote careers.", "are", ["is", "was", "has"], "'A number of...' (= ko'pgina) ko'plik ma'nosida 'are' oladi!"),
            ("Every single piece of equipment, including the tripods, ___ inspected.", "was", ["were", "are", "have been"], "'Every single piece' va 'including...' birlik fe'l ('was') talab qiladi."),
        ],
    },
    {
        "track": "grammar", "num": 27, "title": "📘 G27 · Complex Article Usage",
        "rule_uz": "Qoida: Noyob va umumiy artikl qoidalari: 'The' + kashfiyot/tur ('The printing press changed history'), 'A/an' + odam ismining asari ('a Picasso'), ma'no o'zgarganda sanalmaydiganga 'a' ('a profound knowledge of law').",
        "questions": [
            ("___ invention of the compass transformed global maritime trade.", "The", ["A", "An", "No article"], "Aniq tarixiy ixtiro + 'of...' aniqlovchisi bilan 'The' keladi."),
            ("She possesses ___ deep understanding of Central Asian architecture.", "a", ["no article", "the many", "an"], "'understanding' + sifat + 'of...' konstruksiyasida 'a deep understanding' ishlatiladi."),
            ("Art collectors paid millions for ___ previously unknown Rembrandt.", "a", ["the one", "no article", "an"], "Muayyan rassomning bitta asarini atashda 'a Rembrandt' deyiladi."),
        ],
    },
    {
        "track": "grammar", "num": 28, "title": "📘 G28 · Advanced Prepositional and Phrasal Structures",
        "rule_uz": "Qoida: Murakkab predlogli birikmalar: BY MEANS OF (orqali), ON BEHALF OF (nomidan), WITH REGARD TO / IN TERMS OF (nuqtai nazaridan), IRRESPECTIVE OF (qat'i nazar), IN ACCORDANCE WITH (muvofiq).",
        "questions": [
            ("Scholarship grants are awarded strictly on merit, ___ of applicants' background.", "irrespective", ["depending", "regarding", "despite"], "'qat'i nazar' ma'nosida 'irrespective of' (yoki regardless of) ishlatiladi."),
            ("___ behalf of all students, we thank Ms. Zulayho for her dedication.", "On", ["In", "By", "For"], "'Kimningdir nomidan' — 'On behalf of'."),
            ("All financial records must be kept ___ accordance with national standards.", "in", ["on", "by", "at"], "'Qoidaga muvofiq ravishda' — 'in accordance with'."),
        ],
    },
    {
        "track": "grammar", "num": 29, "title": "📘 G29 · Parallel Structures and Syntactic Complexity",
        "rule_uz": "Qoida: Parallelizm (Parallelism): 'not only ... but also', 'both ... and', 'neither ... nor', 'rather than' ikki tarafida bir xil grammatik shakl (ot+ot, V-ing+V-ing, to V1+to V1) kelishi shart!",
        "questions": [
            ("Success in writing depends not only on rich vocabulary but also ___.", "on clear organisation", ["organise clearly", "clear organising it", "that organise"], "Parallelizm: 'not only ON + noun' -> 'but also ON + noun'."),
            ("Good mentors prefer encouraging curiosity rather than ___ rote memorisation.", "enforcing", ["to enforce", "enforced", "enforce it"], "'encouraging (V-ing) ... rather than enforcing (V-ing)' parallel keladi."),
            ("Neither the researchers nor the lead analyst ___ prepared for that anomaly.", "was", ["were been", "are", "have"], "'Neither A nor B' da fe'l yaqinroq ega ('the lead analyst' — birlik) ga moslashadi: was."),
        ],
    },
    {
        "track": "grammar", "num": 30, "title": "📘 G30 · Advanced Sentence Transformation and Grammar Accuracy",
        "rule_uz": "Qoida: Cambridge CAE Part 4 transformatsiya sirlari: so/such inversiyasi ('So intense was the heat that...'), 'Little did I know', 'No matter how + adj', 'Much as I respect...' (= Garchi juda hurmat qilsam-da).",
        "questions": [
            ("___ as I admire his ambition, I cannot endorse such risky shortcuts.", "Much", ["Very", "More", "Although"], "'Much as + S + verb' = 'Garchi shunchalik ... bo'lsa-da'."),
            ("So complex ___ the legal wording that even lawyers paused to re-read it.", "was", ["had", "did", "were being"], "'So + sifat + be + ega + that' inversiyasi: So complex was the legal wording..."),
            ("No matter ___ carefully we plan, minor surprises can always arise.", "how", ["what", "so", "which"], "Ravish/sifatdan oldin keluvchi 'qanchalik ... bo'lmasin' — 'No matter how'."),
        ],
    },

    # ==================== C1 VOCABULARY (1-30) ====================
    {
        "track": "vocabulary", "num": 1, "title": "📚 V1 · Human Psychology and Cognitive Processes",
        "rule_uz": "So'z boyligi: Kognitiv fan — heuristic (tezkor aqliy qoida), metacognition (o'z fikrlashini anglash), confirmation bias (o'z qarashini tasdiqlovchi dalil izlash), introspection (o'zini tahlil qilish), neuroplasticity, retention (xotirada saqlash).",
        "questions": [
            ("Ignoring contradictory evidence and seeking only views that agree with us is ___ bias.", "confirmation", ["heuristic", "introspective", "rational"], "O'z fikrini tasdiqlovchi ma'lumotga moyillik — 'confirmation bias'."),
            ("Spaced repetition dramatically improves long-term vocabulary ___.", "retention", ["bias", "distraction", "fatigue"], "Bilimni uzoq xotirada saqlab qolish — 'retention'."),
            ("Thinking critically about how you learn best is called ___.", "metacognition", ["introversion", "conformity", "conditioning"], "O'z o'rganish va fikrlash jarayonini nazorat qilish — 'metacognition'."),
        ],
    },
    {
        "track": "vocabulary", "num": 2, "title": "📚 V2 · Personality, Identity and Human Behaviour",
        "rule_uz": "So'z boyligi: C1 xulq-atvor — gregarious (jamoasevar/kirishimli), meticulous (nihoyatda sinchkov), aloof (sovuq/masofa saqlovchi), pragmatic (amaliyotchi), capricious (injiq/o'zgaruvchan), candour (samimiy ochiqlik).",
        "questions": [
            ("Unlike her ___ sister who loved crowded galas, Leyla preferred quiet reading.", "gregarious", ["aloof", "meticulous", "cynical"], "Odamlar davrasini yaxshi ko'radigan kirishimli — 'gregarious'."),
            ("Editors value ___ proofreading that catches even a misplaced comma.", "meticulous", ["capricious", "negligent", "hasty"], "Har bir mayda detalga sinchkovlik bilan qarash — 'meticulous'."),
            ("Though polite, he remained somewhat ___ and rarely shared personal stories.", "aloof", ["affable", "gregarious", "candid"], "Boshqalardan sovuqroq masofa saqlaydigan — 'aloof'."),
        ],
    },
    {
        "track": "vocabulary", "num": 3, "title": "📚 V3 · Emotional Intelligence and Interpersonal Dynamics",
        "rule_uz": "So'z boyligi: Hissiy intellekt — disarm tension (keskinlikni yumshatmoq), tact, self-regulation, rapport, validate feelings, foster cohesion (jamoaviylikni kuchaytirmoq), patronising (mensimay/tepadan qaraydigan).",
        "questions": [
            ("Nobody likes a ___ tone that treats adult colleagues like naughty pupils.", "patronising", ["empathetic", "tactful", "humble"], "Kibr bilan yuqoridan pastga qarab gapirish ohangi — 'patronising'."),
            ("A gentle joke at the right moment can instantly ___ mounting tension.", "disarm", ["ignite", "escalate", "amplify"], "Taranglikni yumshatib bartaraf etish — 'disarm tension'."),
            ("Mutual respect and active listening ___ strong team cohesion.", "foster", ["undermine", "fracture", "alienate"], "Ijobiy muhitni rivojlantirib kuchaytirish — 'foster'."),
        ],
    },
    {
        "track": "vocabulary", "num": 4, "title": "📚 V4 · Philosophy, Ethics and Moral Dilemmas",
        "rule_uz": "So'z boyligi: Falsafa va axloq — utilitarian (umumiy foydani ko'zlovchi), moral imperative, relativism, autonomy (mustaqillik), conundrum (chigal dilemma), unscrupulously (vijdonsizlarcha), virtue (fazilat).",
        "questions": [
            ("AI self-driving software faces a classic moral ___ in emergency decisions.", "conundrum", ["consensus", "virtue", "symmetry"], "Hal qilish qiyin bo'lgan chigal axloqiy masala — 'conundrum / dilemma'."),
            ("Patient ___ means individuals have the right to consent to medical care.", "autonomy", ["submission", "dependency", "relativism"], "Mustaqil qaror qabul qilish erkinligi — 'autonomy'."),
            ("Honesty and courage were celebrated as civic ___ by ancient philosophers.", "virtues", ["flaws", "biases", "pretexts"], "Yuksak insoniy fazilatlar — 'virtues'."),
        ],
    },
    {
        "track": "vocabulary", "num": 5, "title": "📚 V5 · Politics, Power and Governance",
        "rule_uz": "So'z boyligi: Boshqaruv — bureaucracy (byurokratiya), decentralisation (markazsizlashtirish), checks and balances (tiyib turish tizimi), mandate (mandat/vakolat), grassroots (quyi xalq tashabbusi), reformist.",
        "questions": [
            ("Excessive ___ can slow down permits and frustrate small business owners.", "bureaucracy", ["autonomy", "innovation", "transparency"], "Ortiqcha qog'ozbozlik va rasmiyatchilik — 'bureaucracy'."),
            ("Constitutional ___ and balances prevent any single branch from seizing total power.", "checks", ["tariffs", "grants", "polls"], "Hokimiyatlar muvozanat mexanizmi — 'checks and balances'."),
            ("___ campaigns started by local neighbours often transform municipal parks.", "Grassroots", ["Top-down", "Unilateral", "Autocratic"], "Oddiy fuqarolar tashabbusi bilan boshlangan harakat — 'grassroots'."),
        ],
    },
    {
        "track": "vocabulary", "num": 6, "title": "📚 V6 · International Relations and Diplomacy",
        "rule_uz": "So'z boyligi: Geosiyosat — multilateral (ko'p tomonlama), ratification (ratifikatsiya/tasdiqlash), envoy (elchi/vakil), détente (keskinlikni yumshatish), sovereignty, geopolitical leverage, embargo.",
        "questions": [
            ("Solving ocean plastic requires ___ cooperation across dozens of nations.", "multilateral", ["bilateral", "insular", "domestic"], "Ko'plab davlatlar ishtirokidagi hamkorlik — 'multilateral'."),
            ("Once signed, a treaty still requires parliamentary ___ to become binding law.", "ratification", ["escalation", "violation", "veto"], "Shartnomaning qonuniy kuchga kirishi uchun tasdiqlanishi — 'ratification'."),
            ("A special diplomatic ___ flew to the capital to mediate peace talks.", "envoy", ["protester", "consumer", "auditor"], "Maxsus diplomatik vakil / elchi — 'envoy'."),
        ],
    },
    {
        "track": "vocabulary", "num": 7, "title": "📚 V7 · Economics, Globalisation and Financial Systems",
        "rule_uz": "So'z boyligi: Makroiqtisodiyot — austerity (tejamkorlik siyosati), liquidity (likvidlik), volatility (o'zgaruvchanlik), deregulation, disparity (tafovut), fiscal stimulus, protectionism.",
        "questions": [
            ("Sharp ___ in commodity markets makes long-term forecasting challenging.", "volatility", ["stability", "liquidity", "prosperity"], "Narxlarning keskin tebranuvchanligi — 'volatility'."),
            ("During downturns, central banks inject ___ to keep credit flowing.", "liquidity", ["austerity", "disparity", "tariffs"], "Moliya tizimidagi naqd mablag' aylanish qobiliyati — 'liquidity'."),
            ("Severe budget cuts during tough economic times are known as ___ measures.", "austerity", ["stimulus", "luxury", "subsidy"], "Davlat xarajatlarini keskin qisqartirish siyosati — 'austerity'."),
        ],
    },
    {
        "track": "vocabulary", "num": 8, "title": "📚 V8 · Business Strategy and Corporate Leadership",
        "rule_uz": "So'z boyligi: Strategiya — synergy (qo'shma samaradorlik), pivot (yo'nalishni o'zgartirmoq), acquisition (sotib olib qo'shish), scalability (kengayuvchanlik), niche market (tor ixtisoslashgan bozor), foresight (oldindan ko'rish).",
        "questions": [
            ("Software products boast high ___ because serving a million users costs little extra.", "scalability", ["bankruptcy", "stagnation", "scarcity"], "Xarajatsiz tez kengaya olish xususiyati — 'scalability'."),
            ("Seeing demand shift online, the bookshop made a timely ___ into e-learning.", "pivot", ["layoff", "merger", "setback"], "Strategik yo'nalishni tez o'zgartirish — 'pivot'."),
            ("Merging two research labs created powerful ___ that accelerated patents.", "synergy", ["friction", "monopoly", "debt"], "Birgalikdagi harakatdan chiqadigan qo'shimcha kuchli samara — 'synergy'."),
        ],
    },
    {
        "track": "vocabulary", "num": 9, "title": "📚 V9 · Science, Research and Technological Innovation",
        "rule_uz": "So'z boyligi: Ilmiy metodologiya — paradigm shift (tub burilish), empirical, rigorous (qat'iy/aniq), anomaly (chetlashish), longitudinal study (ko'p yillik tadqiqot), corroborate (tasdiqlamoq).",
        "questions": [
            ("The telescope images revealed an unexpected ___ that puzzled astrophysicists.", "anomaly", ["hypothesis", "paradigm", "formula"], "Umumiy qoidadan chiqadigan g'ayrioddiy og'ish — 'anomaly'."),
            ("Quantum computing promises a genuine ___ shift in cryptography.", "paradigm", ["routine", "minor", "trivial"], "Ilmiy qarashlardagi tub inqilobiy o'zgarish — 'paradigm shift'."),
            ("Independent archaeological finds ___ the historian's written records.", "corroborated", ["contradicted", "fabricated", "neglected"], "Mavjud dalillarni mustahkam tasdiqlash — 'corroborate'."),
        ],
    },
    {
        "track": "vocabulary", "num": 10, "title": "📚 V10 · Artificial Intelligence and Emerging Technologies",
        "rule_uz": "So'z boyligi: Sun'iy intellekt — neural network, algorithmic bias, synthetic media, generative AI, transparency, alignment (inson qadriyatlariga moslash), hallucination (yolg'on fakt to'qish), augment (kuchaytirmoq).",
        "questions": [
            ("Rather than replacing doctors, diagnostic AI should ___ human clinical judgement.", "augment", ["obstruct", "displace", "conceal"], "Inson imkoniyatini to'ldirib kuchaytirish — 'augment'."),
            ("If training data lacks diversity, hiring tools can suffer from algorithmic ___.", "bias", ["empathy", "integrity", "efficiency"], "Ma'lumotlardagi noto'g'ri og'ish / tarafkashlik — 'algorithmic bias'."),
            ("AI ___ aims to ensure powerful autonomous systems respect human ethics.", "alignment", ["glitch", "encryption", "latency"], "AI maqsadlarini inson qadriyatlari bilan uyg'unlashtirish — 'alignment'."),
        ],
    },
    {
        "track": "vocabulary", "num": 11, "title": "📚 V11 · Environmental Sustainability and Ecological Challenges",
        "rule_uz": "So'z boyligi: Ekotizim — circular economy (aylanma iqtisodiyot), watershed (burilish nuqtasi / suv havzasi), finite resources (cheklangan resurslar), ecological footprint, degradation (tanazzul), rewilding.",
        "questions": [
            ("A ___ economy designs products to be repaired, reused, and endlessly recycled.", "circular", ["linear", "disposable", "fossil"], "Chiqindisiz qayta aylanuvchi iqtisodiy model — 'circular economy'."),
            ("Soil ___ caused by over-irrigation threatens long-term agricultural yields.", "degradation", ["conservation", "fertility", "restoration"], "Yer sifati va ekotizimning yomonlashishi — 'degradation'."),
            ("Humanity must respect that minerals and freshwater are ___ resources.", "finite", ["infinite", "limitless", "perpetual"], "Cheklangan, tugaydigan zaxiralar — 'finite resources'."),
        ],
    },
    {
        "track": "vocabulary", "num": 12, "title": "📚 V12 · Climate Policy and Global Environmental Issues",
        "rule_uz": "So'z boyligi: Iqlim siyosati — decarbonisation, carbon pricing, climate resilience, adaptation vs mitigation, binding target (majburiy maqsad), greenwashing (soxta yashil reklama), ratify.",
        "questions": [
            ("Claiming a plastic bottle is 'eco-friendly' without real change is called ___.", "greenwashing", ["decarbonising", "rewilding", "mitigation"], "Soxta ekologik imij yaratish firibgarligi — 'greenwashing'."),
            ("Voluntary pledges failed, so delegates pushed for legally ___ emissions targets.", "binding", ["optional", "vague", "tentative"], "Bajarilishi qonunan majburiy bo'lgan — 'legally binding'."),
            ("Building coastal flood barriers is an example of climate ___, not mitigation.", "adaptation", ["extinction", "greenwashing", "emission"], "O'zgargan iqlim sharoitiga moslashish chorasi — 'adaptation'."),
        ],
    },
    {
        "track": "vocabulary", "num": 13, "title": "📚 V13 · Education, Pedagogy and Academic Discourse",
        "rule_uz": "So'z boyligi: Pedagogika — scaffolding (bosqichma-bosqich tayanch berish), formative assessment, rote learning (ko'r-ko'rona yodlash), critical inquiry, curriculum alignment, differentiated instruction, autonomy.",
        "questions": [
            ("Replacing passive ___ learning with problem-based projects sparks creativity.", "rote", ["deep", "holistic", "reflective"], "Ma'nosini tushunmay mexanik yodlab olish — 'rote learning'."),
            ("Teachers use ___ — breaking hard tasks into guided steps — until learners excel independently.", "scaffolding", ["punishment", "censorship", "exclusion"], "O'quvchiga bosqichma-bosqich tayanch ko'mak berish usuli — 'scaffolding'."),
            ("Weekly quizzes that guide teaching before final exams are ___ assessment.", "formative", ["punitive", "obsolete", "static"], "Jarayon davomida yo'naltiruvchi baholash — 'formative assessment'."),
        ],
    },
    {
        "track": "vocabulary", "num": 14, "title": "📚 V14 · Linguistics and Language Acquisition",
        "rule_uz": "So'z boyligi: Tilshunoslik — syntax (gap tuzilishi), pragmatics (kontekstual ma'no), lingua franca (umumiy aloqa tili), register (nutq uslubi), fossilisation (xatoning qotib qolishi), comprehensible input, morphology.",
        "questions": [
            ("English currently serves as the primary ___ franca for global aviation and science.", "lingua", ["vernacular", "syntax", "dialect"], "Turli xalqlar orasidagi umumiy muloqot tili — 'lingua franca'."),
            ("Understanding why 'Could you possibly...?' sounds softer involves linguistic ___.", "pragmatics", ["orthography", "phonetics", "syllable"], "Tilning ijtimoiy vaziyat va maqsadga ko'ra qo'llanilishini o'rganuvchi soha — 'pragmatics'."),
            ("Adapting from slang with friends to formal prose at work shows control of ___.", "register", ["accent", "fossilisation", "morphology"], "Vaziyatga mos rasmiy/norasmiy til uslubi — 'register'."),
        ],
    },
    {
        "track": "vocabulary", "num": 15, "title": "📚 V15 · Literature, Literary Criticism and Interpretation",
        "rule_uz": "So'z boyligi: Adabiy tanqid — allegory (allegoriya/ramziy hikoya), juxtaposition (qarama-qarshi yonma-yon qo'yish), unreliable narrator, motif (takroriy mavzu/ramz), ambiguity (ko'p ma'nolilik), foreshadowing (oldindan ishora).",
        "questions": [
            ("Small clues in Chapter 1 hinting at the ending are an example of ___.", "foreshadowing", ["plagiarism", "satire", "denouement"], "Keyingi voqealarga oldindan badiiy ishora berish — 'foreshadowing'."),
            ("Placing palace wealth directly beside street poverty creates stark ___.", "juxtaposition", ["monologue", "ambiguity", "rhyme"], "Keskin kontrast hosil qilish uchun ikki manzarani yonma-yon qo'yish — 'juxtaposition'."),
            ("An ___ narrator forces readers to question whether the story is biased or true.", "unreliable", ["omniscient", "objective", "editorial"], "Hikoyani xolis aytmaydigan, shubhali roviy — 'unreliable narrator'."),
        ],
    },
    {
        "track": "vocabulary", "num": 16, "title": "📚 V16 · Art, Aesthetics and Cultural Expression",
        "rule_uz": "So'z boyligi: Estetika — avant-garde (tajribaviy ilg'or san'at), patronage (homiylik), evocative (chuqur ta'sirli), minimalist, ephemeral (lahzalik/o'tkinchi), tactile (tegish orqali seziladigan), curate (saralamoq).",
        "questions": [
            ("Ice sculptures are inherently ___, melting away within hours of creation.", "ephemeral", ["eternal", "monumental", "static"], "Qisqa muddatli, lahzalik va o'tkinchi — 'ephemeral'."),
            ("It took months to ___ fifty rare ceramics for the winter exhibition.", "curate", ["vandalise", "replicate", "erase"], "Ko'rgazma asarlarini did bilan saralab tayyorlash — 'curate'."),
            ("Artists pushed boundaries with bold ___ works that broke classical norms.", "avant-garde", ["conventional", "mundane", "derivative"], "Yangilikka intiluvchi eksperimental ilg'or yo'nalish — 'avant-garde'."),
        ],
    },
    {
        "track": "vocabulary", "num": 17, "title": "📚 V17 · Media Discourse and Information Manipulation",
        "rule_uz": "So'z boyligi: Mediasavodxonlik — framing (voqeani bir rakursda taqdim etish), spin (foydali talqin berish), disinformation (qasddan yolg'on tarqatish), selective omission, corroborate, corroborate, partisan.",
        "questions": [
            ("Unlike accidental mistakes, ___ is false content deliberately spread to deceive.", "disinformation", ["journalism", "reporting", "citation"], "Qasddan chalg'itish uchun tarqatiladigan yolg'on — 'disinformation'."),
            ("News outlets shape public reaction through ___ — choosing which angle to highlight.", "framing", ["auditing", "archiving", "translating"], "Muammoni muayyan ramka va rakursda taqdim etish — 'framing'."),
            ("Political analysts offered their own ___ on the disappointing poll numbers.", "spin", ["transcript", "citation", "evidence"], "Noqulay faktni foydali qilib burib ko'rsatish — 'spin'."),
        ],
    },
    {
        "track": "vocabulary", "num": 18, "title": "📚 V18 · Journalism, Propaganda and Public Opinion",
        "rule_uz": "So'z boyligi: Jurnalistika — investigative journalism (surishtiruv jurnalistikasi), whistleblower (ichki qonunbuzarlikni fosh etuvchi), editorial (tahririyat maqolasi), rhetoric (ritorika), polarise (qutblashtirmoq), impartial (xolis).",
        "questions": [
            ("A brave ___ leaked documents exposing illegal river dumping by the factory.", "whistleblower", ["advertiser", "subscriber", "columnist"], "Tashkilot ichidagi qonunbuzarlikni oshkor qiluvchi shaxs — 'whistleblower'."),
            ("Extreme headlines can ___ society, pushing groups further apart.", "polarise", ["unify", "reconcile", "placate"], "Jamiyatni ikki keskin qutbga bo'lib yuborish — 'polarise'."),
            ("Reporters must remain ___ and give equal voice to verified perspectives.", "impartial", ["partisan", "sensational", "fabricated"], "Hech bir tomonga og'maydigan xolis — 'impartial'."),
        ],
    },
    {
        "track": "vocabulary", "num": 19, "title": "📚 V19 · Sociology and Social Structures",
        "rule_uz": "So'z boyligi: Sotsiologiya — social mobility (ijtimoiy ko'tarilish imkoniyati), stratification (qatlamlanish), meritocracy (qobiliyatga ko'ra yuksalish), cohesion, norm, demographic shift, institutional.",
        "questions": [
            ("Quality public schools fuel upward social ___ regardless of family income.", "mobility", ["stratification", "isolation", "stagnation"], "Insonning bilim orqali ijtimoiy mavqeyini ko'tarishi — 'social mobility'."),
            ("In a true ___, advancement depends on talent and effort rather than connections.", "meritocracy", ["bureaucracy", "monopoly", "nepotism"], "Lavozim va yutuq faqat bilim-salohiyatga asoslanadigan tizim — 'meritocracy'."),
            ("Urban clubs strengthen social ___ across diverse generations.", "cohesion", ["friction", "hierarchy", "fragmentation"], "Jamiyat a'zolari orasidagi hamjihatlik va birdamlik — 'social cohesion'."),
        ],
    },
    {
        "track": "vocabulary", "num": 20, "title": "📚 V20 · Inequality, Discrimination and Human Rights",
        "rule_uz": "So'z boyligi: Inson huquqlari — systemic barrier (tizimli to'siq), disenfranchised (huquqlardan mahrum etilgan), redress (adolatni tiklash/tuzatish), equitable (haqqoniy/adolatli), prejudice, civil liberties.",
        "questions": [
            ("Providing ramps and Braille signs creates an ___ learning environment for all.", "equitable", ["arbitrary", "exclusive", "prejudiced"], "Har kimning ehtiyojini hisobga oluvchi adolatli muhit — 'equitable'."),
            ("Courts exist to provide legal ___ when citizens' rights are violated.", "redress", ["prejudice", "neglect", "exemption"], "Buzilgan huquq va zararni qonuniy tiklash — 'redress'."),
            ("Decades of underinvestment left rural clinics facing ___ challenges.", "systemic", ["trivial", "fleeting", "coincidental"], "Butun tizimga ildiz otgan — 'systemic'."),
        ],
    },
    {
        "track": "vocabulary", "num": 21, "title": "📚 V21 · Law, Justice and Legal Systems",
        "rule_uz": "So'z boyligi: Yuridik ingliz tili — precedent (sud pretsedenti), jurisdiction (yurisdiksiya/vakolat doirasi), litigation (sudlashuv), acquit (oqlamoq), statute (qonun hujjati), due process (qonuniy tartib-taomil), liability.",
        "questions": [
            ("After finding no reliable DNA match, the judge chose to ___ the defendant.", "acquit", ["indict", "convict", "litigate"], "Sud tomonidan aybsiz deb oqlash — 'acquit'."),
            ("The Supreme Court ruling set a landmark legal ___ for digital privacy cases.", "precedent", ["statute only", "verdict", "claim"], "Keyingi sud ishlari uchun namuna bo'ladigan qaror — 'precedent'."),
            ("Every accused person is entitled to ___ process and fair representation.", "due", ["fast", "harsh", "arbitrary"], "Qonunda belgilangan adolatli sud jarayoni kafolati — 'due process'."),
        ],
    },
    {
        "track": "vocabulary", "num": 22, "title": "📚 V22 · Medicine, Public Health and Bioethics",
        "rule_uz": "So'z boyligi: Bioetika — informed consent (ongli rozilik), pathogen (kasallik qo'zg'atuvchi), epidemiology, palliative care, genomic screening, prophylaxis (profilaktika), eradicate (butunlay yo'q qilmoq).",
        "questions": [
            ("Global vaccination campaigns managed to ___ smallpox completely in 1980.", "eradicate", ["trigger", "diagnose", "mutate"], "Kasallikni yer yuzidan butunlay yo'q qilish — 'eradicate'."),
            ("Doctors must obtain signed ___ consent before performing surgery.", "informed", ["forced", "implied", "hasty"], "Bemorning xavf-xatarlarni bilgan holda bergan roziligi — 'informed consent'."),
            ("___ focuses on relieving pain and improving quality of life in serious illness.", "Palliative care", ["Epidemiology", "Pathology", "Surgery"], "Og'riqni yengillashtiruvchi parvarish — 'palliative care'."),
        ],
    },
    {
        "track": "vocabulary", "num": 23, "title": "📚 V23 · Mental Health and Psychological Well-being",
        "rule_uz": "So'z boyligi: Psixologik barqarorlik — cognitive behavioural therapy (CBT), ruminating (bir fikrni tinmay chaynab o'ylash), burnout, emotional regulation, comorbidity, therapeutic alliance, trauma-informed.",
        "questions": [
            ("Constantly ___ over past mistakes feeds anxiety rather than solving problems.", "ruminating", ["meditating", "delegating", "thriving"], "Salbiy fikrni miyada qayta-qayta aylantiraverish — 'ruminating'."),
            ("Healthy emotional ___ prevents minor setbacks from ruining your entire day.", "regulation", ["suppression", "burnout", "trauma"], "Hissiyotlarni sog'lom boshqarish — 'emotional regulation'."),
            ("Building trust forms the core of a strong ___ alliance between client and counsellor.", "therapeutic", ["corporate", "competitive", "bureaucratic"], "Shifobaxsh psixologik hamkorlik — 'therapeutic alliance'."),
        ],
    },
    {
        "track": "vocabulary", "num": 24, "title": "📚 V24 · Urban Development and Demographic Change",
        "rule_uz": "So'z boyligi: Demografiya — ageing population (aholi qarishi), fertility rate, transit-oriented development, gentrification, megacity, strain on services (xizmatlarga bosim), revitalise.",
        "questions": [
            ("Rising life expectancy and lower birth rates lead to an ___ population.", "ageing", ["expanding youth", "declining age", "rural"], "Keksa yoshdagilar ulushi ortib borishi — 'ageing population'."),
            ("Rapid influx into megacities puts immense ___ on water and transit infrastructure.", "strain", ["relief", "surplus", "harmony"], "Tizimga tushadigan og'ir yuk / bosim — 'put strain on'."),
            ("Planners converted an abandoned rail yard to ___ the eastern district.", "revitalise", ["deplete", "congest", "neglect"], "Hududga yangi hayot va joziba qaytarish — 'revitalise'."),
        ],
    },
    {
        "track": "vocabulary", "num": 25, "title": "📚 V25 · Migration, Cultural Diversity and Multiculturalism",
        "rule_uz": "So'z boyligi: Madaniyatlararo muloqot — acculturation (madaniy moslashuv), transnational ties, xenophobia (begonalardan qo'rqish/yoqtirmaslik), pluralism, remittance (pul o'tkazmalari), heritage preservation.",
        "questions": [
            ("Education promotes respect and counters ___ toward minority groups.", "xenophobia", ["pluralism", "hospitality", "empathy"], "Chet ellik va o'zga madaniyat vakillariga nafrat/qo'rquv — 'xenophobia'."),
            ("Cultural ___ embraces multiple traditions thriving peacefully side by side.", "pluralism", ["assimilation", "isolation", "homogenisation"], "Turli madaniyatlarning teng va hurmat bilan yashashi — 'pluralism'."),
            ("___ is the gradual adaptation of customs when two cultures interact closely.", "Acculturation", ["Segregation", "Deportation", "Polarisation"], "Ikki madaniyat uchrashuvidagi o'zaro moslashuv — 'acculturation'."),
        ],
    },
    {
        "track": "vocabulary", "num": 26, "title": "📚 V26 · Conflict Resolution and Negotiation",
        "rule_uz": "So'z boyligi: Strategik muzokara — stalemate (boshi berk ko'cha), arbitration (hakamlik sudi), de-escalate, mutual concession, leverage (bosim/ustunlik richagi), broker a deal (kelishuvga vositachilik qilmoq).",
        "questions": [
            ("Skilled diplomats worked overnight to ___ a ceasefire agreement.", "broker", ["provoke", "sabotage", "escalate"], "Muzokara orqali kelishuv tuzishga erishish — 'broker a deal/agreement'."),
            ("With neither side budging, the union talks hit a frustrating ___.", "stalemate", ["breakthrough", "synergy", "consensus"], "Hech bir tomon siljimaydigan boshi berk holat — 'stalemate'."),
            ("Both partners agreed to independent ___ rather than an expensive court battle.", "arbitration", ["litigation", "escalation", "retaliation"], "Xolis hakam orqali nizoni hal qilish — 'arbitration'."),
        ],
    },
    {
        "track": "vocabulary", "num": 27, "title": "📚 V27 · Abstract Concepts and Intellectual Debate",
        "rule_uz": "So'z boyligi: Abstrakt tahlil — dichotomy (ikki qarama-qarshi bo'linish), caveat (ogohlantirish/cheklov sharti), extrapolate (kengaytirib xulosa chiqarmoq), substantiate (dalil bilan asoslamoq), nuance, ubiquitous.",
        "questions": [
            ("You must ___ bold claims with verifiable data before publishing.", "substantiate", ["fabricate", "dismiss", "speculate"], "Da'voni aniq dalillar bilan asoslash — 'substantiate'."),
            ("We should not ___ nationwide habits from one tiny focus group without a ___.", "caveat", ["triumph", "consensus", "slogan"], "Xulosaga qo'shiladigan muhim shart / ogohlantirish — 'caveat'."),
            ("Smartphones have become nearly ___ — present in almost every pocket worldwide.", "ubiquitous", ["obsolete", "scarce", "ephemeral"], "Hamma joyda uchraydigan — 'ubiquitous'."),
        ],
    },
    {
        "track": "vocabulary", "num": 28, "title": "📚 V28 · Academic Vocabulary and Formal Register",
        "rule_uz": "So'z boyligi: C1 akademik leksika — exacerbate (yomonlashtirmoq), alleviate (yengillashtirmoq), delineate (aniq belgilab bermoq), precursor (o'tmishdosh/darakchi), unprecedented (misli ko'rilmagan), viable (yashovchan).",
        "questions": [
            ("Ignoring early maintenance will only ___ future infrastructure costs.", "exacerbate", ["alleviate", "mitigate", "rectify"], "Muammoni yanada og'irlashtirish — 'exacerbate'."),
            ("Solar desalination offers a ___ solution for arid coastal towns.", "viable", ["futile", "obsolete", "negligible"], "Amalda ishlaydigan, hayotiy/samarali — 'viable'."),
            ("Global collaboration during that campaign reached an ___ scale.", "unprecedented", ["ordinary", "ambiguous", "mundane"], "Tarixda avval hech kuzatilmagan — 'unprecedented'."),
        ],
    },
    {
        "track": "vocabulary", "num": 29, "title": "📚 V29 · Advanced Idioms, Collocations and Phrasal Verbs",
        "rule_uz": "So'z boyligi: C1 iboralar — double-edged sword (ikki qirrali qilich), read between the lines (tagma'noni anglamoq), throw caution to the wind, do away with (bekor qilmoq), iron out (mayda muammolarni hal qilmoq).",
        "questions": [
            ("Before launch day, engineers met to ___ out a few remaining bugs.", "iron", ["burn", "throw", "put"], "Kichik muammolarni silliqlab bartaraf etish — 'iron out'."),
            ("Social media is a ___ sword: it connects learners yet fuels distraction.", "double-edged", ["silver-lined", "single-handed", "sharp-tongued"], "Ham foydali, ham zararli tomoni bor hodisa — 'a double-edged sword'."),
            ("If you read between the ___, her polite email actually declines our offer.", "lines", ["pages", "words", "margins"], "Yozilmagan yashirin ma'noni tushunib olish — 'read between the lines'."),
        ],
    },
    {
        "track": "vocabulary", "num": 30, "title": "📚 V30 · Nuance, Connotation, Synonyms and Word Formation",
        "rule_uz": "So'z boyligi: Konnotatsiya va so'z yasalishi — frugal (tejamkor — ijobiy) vs stingy/miserly (xasis — salbiy); slender vs scrawny; curious vs nosy; -ise/-ify/-en fe'l yasovchilari (clarity -> clarify, length -> lengthen).",
        "questions": [
            ("Which word has a POSITIVE connotation for spending money carefully?", "frugal", ["stingy", "miserly", "cheap"], "'frugal / thrifty' — oqilona tejamkor (ijobiy), 'stingy/miserly' — xasis (salbiy)."),
            ("Form the correct verb from the noun 'clarity': 'Could you ___ point three?'", "clarify", ["clarise", "clarity-fy", "claren"], "'clarity' / 'clear' so'zidan fe'l — 'clarify' (oydinlashtirmoq)."),
            ("Which adjective carries a NEGATIVE connotation meaning overly curious about private affairs?", "nosy", ["inquisitive", "observant", "studious"], "'inquisitive' qiziquvchan (ijobiy), 'nosy' esa boshqalar ishiga burun suquvchi (salbiy)."),
        ],
    },
]
