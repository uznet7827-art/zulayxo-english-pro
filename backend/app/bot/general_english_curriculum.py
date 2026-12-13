from __future__ import annotations

GENERAL_ENGLISH_CURRICULUM = [
    {
        "slug": "elementary-a1",
        "title": "🌱 Elementary (A1)",
        "description": "Boshlang'ich asos: To be, artikllar, Present Simple va kundalik grammatika",
        "sort_order": 1,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · To be, Pronouns & Articles",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Ingliz tilida 'to be' fe'li hozirgi zamonda am / is / are ko'rinishida ishlatiladi: "
                    "I am, He/She/It is, You/We/They are.\n"
                    "Noaniq artikl 'a' undosh tovush bilan boshlanadigan birlik otlar oldidan (a book), "
                    "'an' esa unli tovush bilan boshlanadigan otlar oldidan (an apple, an hour) qo'yiladi."
                ),
                "questions": [
                    ("My sister ___ a doctor at a clinic in Tashkent.", ["am", "is", "are", "be"], 1, "'My sister' = she (3-shaxs birlik), shuning uchun 'is' ishlatiladi."),
                    ("We ___ very happy to see you today.", ["am", "is", "are", "was"], 2, "'We' ko'plik olmoshiga hozirgi zamonda 'are' mos keladi."),
                    ("He waited for ___ hour at the bus stop.", ["a", "an", "the", "no article"], 1, "'hour' so'zida 'h' o'qilmaydi (/ˈaʊə/), unli tovush bilan boshlangani uchun 'an' qo'yiladi."),
                    ("___ are my favorite English books on the desk.", ["This", "That", "These", "It"], 2, "'books' ko'plikda va yaqinda turgani uchun 'These' ishlatiladi."),
                    ("Are you a student? — Yes, ___.", ["I'm", "I am", "you are", "she is"], 1, "Qisqa tasdiq javobda 'Yes, I am' to'liq shaklda yoziladi (Yes, I'm deyilmaydi)."),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Present Simple & Daily Routine",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Present Simple odatiy harakatlar va umumiy haqiqatlar uchun ishlatiladi.\n"
                    "He/She/It bilan fe'lga -s/-es qo'shiladi (She works). So'roq va inkorda do/does ishlatiladi: "
                    "Does she work? — She doesn't work."
                ),
                "questions": [
                    ("Aziz usually ___ up at 7 a.m. every morning.", ["wake", "wakes", "waking", "is wake"], 1, "3-shaxs birlik (Aziz = he) bilan Present Simple'da fe'lga '-s' qo'shiladi."),
                    ("___ your parents live in Samarkand?", ["Do", "Does", "Is", "Are"], 0, "'your parents' ko'plikda (they) bo'lgani uchun so'roq 'Do' bilan tuziladi."),
                    ("She ___ drink coffee in the evening.", ["don't", "doesn't", "isn't", "not"], 1, "3-shaxs birlikda inkor shakli 'doesn't + fe'l' bo'ladi."),
                    ("Water ___ at 100 degrees Celsius.", ["boil", "boils", "boiling", "is boil"], 1, "Tabiat qonuni va umumiy haqiqatlar Present Simple'da: Water boils."),
                    ("How often ___ to the gym?", ["do you go", "you go", "are you go", "does you go"], 0, "So'roq gap tartibi: How often + do + you + go?"),
                ],
            },
            {
                "unit_number": 3,
                "title": "Unit 3 · Past Simple & Irregular Verbs",
                "is_free": 0,
                "rule_uz": (
                    "Qoida: Past Simple o'tgan zamonda tugallangan harakatlar uchun ishlatiladi (yesterday, last week, in 2022).\n"
                    "To'g'ri fe'llarga -ed qo'shiladi (worked), noto'g'ri fe'llar 2-shaklini oladi (go -> went, buy -> bought). "
                    "Inkor va so'roqda 'did' kelganda fe'l 1-shaklda qoladi."
                ),
                "questions": [
                    ("Yesterday we ___ a very interesting film.", ["watch", "watched", "watching", "watches"], 1, "'Yesterday' o'tgan zamon ko'rsatkichi, 'watch' -> 'watched'."),
                    ("Did you ___ the email to the teacher?", ["sent", "send", "sending", "sends"], 1, "'Did' ishlatilganda asosiy fe'l 1-shaklda ('send') qoladi."),
                    ("She ___ a new laptop two days ago.", ["buy", "buyed", "bought", "buys"], 2, "'buy' noto'g'ri fe'l bo'lib, Past Simple shakli 'bought'."),
                    ("They ___ at home last night; they went to a cafe.", ["wasn't", "weren't", "didn't", "aren't"], 1, "'They' ko'plikda bo'lgani uchun 'to be' inkori 'weren't'."),
                    ("Where ___ you born?", ["did", "are", "were", "was"], 2, "'be born' iborasi 'you' bilan 'Where were you born?' shaklida ishlatiladi."),
                ],
            },
        ],
    },
    {
        "slug": "pre-intermediate-a2",
        "title": "📘 Pre-Intermediate (A2)",
        "description": "O'tgan davomli zamon, sifat darajalari va Present Perfect asoslari",
        "sort_order": 2,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Past Continuous vs Past Simple",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: O'tgan zamonda davom etib turgan harakat Past Continuous (was/were + V-ing) bilan, "
                    "uni kesib o'tgan qisqa harakat esa Past Simple bilan ifodalanadi.\n"
                    "Masalan: I was reading when the phone rang."
                ),
                "questions": [
                    ("I ___ dinner when my friend knocked on the door.", ["cooked", "was cooking", "am cooking", "cook"], 1, "Eshik taqillagan paytda ovqat pishirish jarayoni davom etayotgan edi: 'was cooking'."),
                    ("While they ___ in the park, it suddenly started to rain.", ["walked", "were walking", "walk", "are walking"], 1, "'While' ko'pincha davomli harakat (were walking) bilan keladi."),
                    ("What ___ at 8 p.m. yesterday evening?", ["did you do", "were you doing", "are you doing", "you did"], 1, "Aniq bir o'tgan vaqtda (at 8 p.m. yesterday) davom etayotgan ish: 'were you doing'."),
                    ("She dropped her keys while she ___ for the bus.", ["ran", "was running", "is running", "runs"], 1, "Yugurib ketayotgan paytda kaliti tushib ketdi: 'was running'."),
                    ("We were watching TV when the lights ___ out.", ["go", "went", "were going", "gone"], 1, "Chiroq o'chishi qisqa harakat bo'lgani uchun Past Simple ('went') ishlatiladi."),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Comparatives & Superlatives",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Qisqa sifatlarning qiyosiy darajasida -er (faster), orttirma darajasida the -est (the fastest) qo'shiladi.\n"
                    "Uzun sifatlar bilan more / the most ishlatiladi (more interesting, the most important). "
                    "Istisnolar: good -> better -> the best; bad -> worse -> the worst."
                ),
                "questions": [
                    ("This exercise is much ___ than the previous one.", ["easy", "easier", "more easy", "easiest"], 1, "'than' qiyosiy daraja talab qiladi: 'easy' -> 'easier'."),
                    ("Mount Everest is ___ mountain in the world.", ["higher", "the highest", "most high", "highest"], 1, "Dunyodagi eng baland cho'qqi — orttirma darajada 'the highest'."),
                    ("Health is ___ than money.", ["important", "more important", "most important", "importanter"], 1, "Ko'p bo'g'inli sifat qiyosiy darajada 'more important' bo'ladi."),
                    ("Today the traffic is ___ than yesterday.", ["badder", "worse", "worst", "more bad"], 1, "'bad' sifatining qiyosiy darajasi noto'g'ri shaklda 'worse'."),
                    ("She speaks English as ___ as a native speaker.", ["fluent", "fluently", "more fluently", "most fluently"], 1, "Fe'lni ('speaks') ta'riflash uchun ravish 'fluently' (as fluently as) kerak."),
                ],
            },
            {
                "unit_number": 3,
                "title": "Unit 3 · Present Perfect Experience",
                "is_free": 0,
                "rule_uz": (
                    "Qoida: Present Perfect (have/has + V3) hayotiy tajriba (ever, never) va hozir bilan bog'liq natija (already, just, yet) uchun ishlatiladi.\n"
                    "Aniq o'tgan vaqt (yesterday, in 2020) ko'rsatilganda esa faqat Past Simple ishlatiladi."
                ),
                "questions": [
                    ("Have you ___ visited London?", ["ever", "never", "yesterday", "ago"], 0, "Tajriba so'rashda so'roq gapda 'ever' ishlatiladi."),
                    ("I haven't finished my homework ___.", ["already", "just", "yet", "ever"], 2, "Inkor gap oxirida 'hali ... yo'q' ma'nosida 'yet' ishlatiladi."),
                    ("She ___ lived in Bukhara since 2019.", ["is", "was", "has", "have"], 2, "'since 2019' davom etayotgan holat bo'lib, Present Perfect ('has lived') talab qiladi."),
                    ("They have ___ arrived at the airport.", ["yet", "just", "since", "for"], 1, "Hozirgina kelishganini bildirish uchun 'have just arrived'."),
                    ("We ___ to the museum last Sunday.", ["have gone", "went", "have been", "go"], 1, "'last Sunday' aniq o'tgan vaqt bo'lgani uchun Past Simple ('went') ishlatiladi."),
                ],
            },
        ],
    },
    {
        "slug": "intermediate-b1",
        "title": "📗 Intermediate (B1)",
        "description": "Shart gaplar (Conditionals), majhul nisbat va modal fe'llar",
        "sort_order": 3,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Conditionals (0, 1, 2)",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: 1st Conditional (real kelajak): If + Present Simple, will + V1.\n"
                    "2nd Conditional (noreal/xayoliy hozirgi): If + Past Simple (were), would + V1.\n"
                    "Eslatma: 'If' qismida odatda 'will' yoki 'would' ishlatilmaydi."
                ),
                "questions": [
                    ("If it rains tomorrow, we ___ the picnic.", ["cancel", "will cancel", "would cancel", "cancelled"], 1, "1st Conditional: If + Present Simple, ... will + V1."),
                    ("If I ___ you, I would accept that scholarship offer.", ["am", "was", "were", "will be"], 2, "2nd Conditional'da maslahat berishda 'If I were you' ishlatiladi."),
                    ("She would travel more if she ___ more free time.", ["has", "had", "will have", "would have"], 1, "2nd Conditional shart qismida Past Simple ('had') keladi."),
                    ("If you heat ice, it ___.", ["melts", "will melt", "would melt", "melted"], 0, "0 Conditional (ilmiy/doimiy haqiqat): ikkala qism ham Present Simple."),
                    ("Unless you ___ harder, you won't pass the exam.", ["study", "don't study", "studied", "will study"], 0, "'Unless' = 'if not' bo'lgani uchun o'zidan keyin tasdiq shakl ('study') oladi."),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Passive Voice Essentials",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Majhul nisbat (Passive Voice) 'be + V3' formulasi bilan yasaladi:\n"
                    "Present: is/are + V3 (English is spoken here).\n"
                    "Past: was/were + V3 (The bridge was built in 1995)."
                ),
                "questions": [
                    ("This historical building ___ in the 18th century.", ["built", "was built", "is built", "has built"], 1, "O'tgan zamondagi majhul nisbat: 'was built'."),
                    ("Millions of emails ___ every single minute.", ["send", "are sent", "is sent", "sent"], 1, "Hozirgi zamon ko'plikda majhul nisbat: 'are sent'."),
                    ("The new library will ___ next month.", ["open", "be opened", "opened", "opening"], 1, "Kelasi zamon Passive Voice: 'will be + V3' -> 'will be opened'."),
                    ("Has the report ___ yet?", ["been signed", "signed", "be signed", "was signed"], 0, "Present Perfect Passive: 'Has ... been + V3'."),
                    ("Paper was invented ___ the Chinese.", ["with", "by", "from", "of"], 1, "Harakat bajaruvchisini ko'rsatish uchun 'by' predlogi qo'yiladi."),
                ],
            },
            {
                "unit_number": 3,
                "title": "Unit 3 · Reported Speech & Modals",
                "is_free": 0,
                "rule_uz": (
                    "Qoida: O'zlashtirma gapda (Reported Speech) zamon bir pog'ona orqaga suriladi: "
                    "will -> would, can -> could, Present -> Past.\n"
                    "Majburiyat uchun 'must/have to', tavsiya uchun 'should', ruxsat/ehtimollik uchun 'may/might' ishlatiladi."
                ),
                "questions": [
                    ("He said that he ___ call me the next day.", ["will", "would", "can", "shall"], 1, "Reported Speech'da 'will' -> 'would' ga aylanadi."),
                    ("You ___ wear a seatbelt when driving; it's the law.", ["might", "must", "could", "would"], 1, "Qonuniy majburiyat 'must' bilan ifodalanadi."),
                    ("She asked me where ___.", ["did I live", "I lived", "do I live", "live I"], 1, "Bilvosita so'roqda to'g'ri gap tartibi (ega + kesim): 'where I lived'."),
                    ("You ___ worry so much; everything is ready.", ["mustn't", "don't have to", "can't", "shouldn't to"], 1, "Zarurat yo'qligini bildirish uchun 'don't have to' ishlatiladi."),
                    ("They told us ___ noisy in the reading room.", ["not to be", "to not be", "don't be", "not being"], 0, "Buyruqning inkori Reported Speech'da 'told someone not to + V1' bo'ladi."),
                ],
            },
        ],
    },
    {
        "slug": "upper-intermediate-b2",
        "title": "📙 Upper-Intermediate (B2)",
        "description": "Mixed Conditionals, Relative Clauses va nozik ma'noli so'zlar",
        "sort_order": 4,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Mixed Conditionals & Wish",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Hozirgi holatdan afsuslanish: I wish + Past Simple (I wish I knew).\n"
                    "O'tgan zamondagi xatodan afsuslanish: I wish + Past Perfect (I wish I had studied).\n"
                    "3rd Conditional: If + Past Perfect, would have + V3."
                ),
                "questions": [
                    ("If she had taken the earlier train, she ___ the meeting.", ["wouldn't miss", "wouldn't have missed", "didn't miss", "won't miss"], 1, "3rd Conditional: o'tgan zamondagi noreal natija 'wouldn't have missed'."),
                    ("I wish I ___ taller so I could play basketball better.", ["am", "were", "had been", "will be"], 1, "Hozirgi holat haqidagi istakda 'I wish + were/Past Simple' ishlatiladi."),
                    ("He wishes he ___ all his money last summer.", ["didn't spend", "hadn't spent", "wouldn't spend", "hasn't spent"], 1, "O'tgan zamondagi afsuslanish uchun 'hadn't spent' (Past Perfect)."),
                    ("If I had studied medicine, I ___ a doctor now.", ["would be", "would have been", "am", "will be"], 0, "Mixed Conditional: o'tgan sabab (had studied) + hozirgi natija (would be now)."),
                    ("It's high time we ___ home.", ["go", "went", "will go", "have gone"], 1, "'It's high time + subject + Past Simple' tuzilmasi ishlatiladi."),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Relative Clauses & Participles",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Defining relative clause'da shaxs uchun who/that, narsa uchun which/that, egalik uchun whose ishlatiladi.\n"
                    "Vergul bilan ajratiladigan Non-defining clause'da esa 'that' ishlatilmaydi — faqat which/who qo'yiladi."
                ),
                "questions": [
                    ("The book, ___ was published in 1998, became a bestseller.", ["that", "which", "what", "whom"], 1, "Verguldan keyin (non-defining) 'that' ishlatilmaydi, faqat 'which' qo'yiladi."),
                    ("That's the student ___ essay won the national prize.", ["who", "whose", "whom", "which"], 1, "Egalikni ('talabaning inshosi') bildirish uchun 'whose' ishlatiladi."),
                    ("___ by the loud noise, the baby started crying.", ["Frightening", "Frightened", "Frighten", "To frighten"], 1, "Chaqaloq qo'rqitilgani (passive ma'no) uchun V3/Participle II ('Frightened') kerak."),
                    ("The city ___ I grew up has changed dramatically.", ["which", "where", "what", "who"], 1, "Joy ma'nosida ('u yerda ulg'ayganman') 'where' ishlatiladi."),
                    ("Everyone ___ attended the seminar received a certificate.", ["which", "who", "whose", "whom"], 1, "Shaxs ega vazifasida kelganda 'who' (yoki 'that') ishlatiladi."),
                ],
            },
            {
                "unit_number": 3,
                "title": "Unit 3 · Confusable Words & Nuances",
                "is_free": 0,
                "rule_uz": (
                    "Qoida: 'Affect' (fe'l) = ta'sir qilmoq, 'Effect' (ot) = natija.\n"
                    "'Fewer' sanaladigan ko'plik otlar bilan (fewer errors), 'Less' sanalmaydigan otlar bilan (less time) ishlatiladi.\n"
                    "'Imply' = ishora qilmoq, 'Infer' = xulosa chiqarmoq."
                ),
                "questions": [
                    ("Lack of sleep can seriously ___ your memory.", ["effect", "affect", "effective", "affection"], 1, "Gapda fe'l kerak: 'affect' = ta'sir ko'rsatmoq."),
                    ("There were ___ mistakes in your second essay.", ["less", "fewer", "little", "least"], 1, "'mistakes' sanaladigan ko'plik ot bo'lgani uchun 'fewer' ishlatiladi."),
                    ("From his tone, we ___ that he was disappointed.", ["implied", "inferred", "affected", "laid"], 1, "Tinglovchi mantiqiy xulosa chiqarganda 'infer' ishlatiladi."),
                    ("She ___ the documents carefully on the table.", ["lay", "laid", "lain", "lied"], 1, "'lay - laid - laid' obyekt ('the documents') talab qiladi."),
                    ("This hybrid car is very ___ on fuel.", ["economic", "economical", "economy", "economize"], 1, "'economical' = tejamkor, kam sarf qiladigan."),
                ],
            },
        ],
    },
    {
        "slug": "advanced-c1",
        "title": "🎓 Advanced (C1)",
        "description": "Inversion, Cleft sentences, Native Idioms va Cambridge C1 Context",
        "sort_order": 5,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Inversion & Cleft Sentences",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Gap boshida inkor yoki cheklovchi ravishlar kelganda (Seldom, Never, Hardly, Not only, Little) "
                    "yordamchi fe'l egadan oldinga chiqadi (Inversion): Seldom have I seen... / Hardly had she arrived when..."
                ),
                "questions": [
                    ("Seldom ___ such an eloquent speech at a student conference.", ["I have heard", "have I heard", "I heard", "did I heard"], 1, "'Seldom' gap boshida kelgani uchun inversiya: 'have I heard'."),
                    ("Hardly ___ the station when the train pulled in.", ["had we reached", "we had reached", "did we reached", "we reached"], 0, "'Hardly ... when' tuzilmasida 'had + subject + V3' ishlatiladi."),
                    ("Not only ___ late, but he also forgot the presentation slides.", ["he arrived", "did he arrive", "arrived he", "was he arrive"], 1, "'Not only' gap boshida kelganda yordamchi fe'l 'did he arrive' chiqadi."),
                    ("Little ___ that the decision would transform the entire industry.", ["they knew", "did they know", "knew they", "had they know"], 1, "'Little' ('umuman bilmas edi') inkor ma'nosida inversiya talab qiladi."),
                    ("It was her calm determination ___ inspired the whole team.", ["what", "that", "whoever", "which it"], 1, "Cleft sentence: 'It was X that ...' ta'kidlash uchun ishlatiladi."),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Native Idioms & Phrasal Verbs",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: C1 darajada fe'lli birikmalar va idiomalar kontekst orqali tabiiy nutqni beradi: "
                    "'call off' (bekor qilmoq), 'put up with' (chidamoq), 'bite the bullet' (qiyin ishga jur'at qilmoq), "
                    "'sit on the fence' (ikki o't orasida qolib qaror bermaslik)."
                ),
                "questions": [
                    ("Due to poor ticket sales, the organizers had to ___ the festival.", ["call off", "call on", "put off by", "turn down to"], 0, "'call off' = bekor qilmoq (cancel)."),
                    ("Stop ___ and tell us which proposal you actually support.", ["sitting on the fence", "breaking the ice", "hitting the sack", "cutting corners"], 0, "'sit on the fence' = hech bir tomonni tanlamay betaraf turish."),
                    ("We need to ___ a fresh marketing strategy before Friday.", ["come up with", "catch up with", "run out of", "look down on"], 0, "'come up with' = yangi g'oya yoki reja o'ylab topmoq."),
                    ("After six months of nonstop deadlines, I need a quiet week to ___.", ["wind down", "gloss over", "clam up", "tide over"], 0, "'wind down' = stressdan keyin dam olib tinchlanmoq."),
                    ("The spokesperson tried to ___ the severity of the data breach.", ["gloss over", "bring about", "stamp out", "fall back on"], 0, "'gloss over' = muammoni xaspo'shlab yuzaki ko'rsatmoq."),
                ],
            },
            {
                "unit_number": 3,
                "title": "Unit 3 · Cambridge C1 Context Cloze",
                "is_free": 0,
                "rule_uz": (
                    "Qoida: Cambridge C1 Reading & Use of English bo'limida so'zlarning aniq kollokatsiyalari tekshiriladi: "
                    "alleviate poverty, bridge the gap, exert influence, meticulous attention to detail."
                ),
                "questions": [
                    ("Remote work has blurred the ___ between professional and personal life.", ["boundary", "margin", "edge", "corner"], 0, "'blur the boundary between ...' — barqaror akademik kollokatsiya."),
                    ("The pilot program was designed to ___ the gap between school and industry.", ["bridge", "mend", "fasten", "join"], 0, "'bridge the gap' = tafovutni kamaytirmoq / bog'lamoq."),
                    ("Her ___ attention to detail prevented any costly errors.", ["meticulous", "fragile", "trivial", "abrupt"], 0, "'meticulous attention to detail' = o'ta sinchkov e'tibor."),
                    ("The new policy failed to ___ the desired effect on inflation.", ["exert", "yield", "bring", "produce"], 3, "'produce the desired effect' (yoki 'have the desired effect')."),
                    ("Critics argued the report was ___ and ignored opposing evidence.", ["biased", "impartial", "objective", "lucid"], 0, "Bir tomonlama yondashuv = 'biased'."),
                ],
            },
        ],
    },
    {
        "slug": "listening-lab",
        "title": "🎧 Listening & Audio Lab",
        "description": "Britaniya va Amerika talaffuzini tinglab tushunish (Eshitish -> Javob berish)",
        "sort_order": 6,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Daily Dialogues & Announcements",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: Listening bo'limida har bir savoldagi '🔊 Eshitish' tugmasini bosing, gapni diqqat bilan tinglang "
                    "va asosiy ma'no (vaqt, joy, maqsad) bo'yicha to'g'ri javobni belgilang."
                ),
                "questions": [
                    (
                        "🎧 Attention passengers: the 9:15 train to Manchester has been delayed by twenty minutes due to signal maintenance.",
                        ["The train leaves at 9:15 sharp", "The train is delayed by 20 minutes", "The train is cancelled", "The platform changed to 20"],
                        1,
                        "E'londa poyezd texnik sababga ko'ra 20 daqiqaga kechikkani aytildi.",
                    ),
                    (
                        "🎧 Excuse me, could you tell me where the nearest pharmacy is? — Go straight past the bank and turn left.",
                        ["Turn right after the bank", "Go straight past the bank and turn left", "The pharmacy is inside the bank", "It is closed today"],
                        1,
                        "Yo'nalish: bankdan to'g'ri o'tib chapga buriling.",
                    ),
                    (
                        "🎧 Hi Sarah, I won't make it to lunch today because my dentist appointment was moved to 1 p.m.",
                        ["They are having lunch at 1 p.m.", "Sarah is going to the dentist", "The speaker has a dentist appointment at 1 p.m.", "Lunch is moved to tomorrow"],
                        2,
                        "So'zlovchining tish shifokori qabuli soat 13:00 ga ko'chirilgan.",
                    ),
                    (
                        "🎧 Please remember to switch your phones to silent mode before entering the examination hall.",
                        ["Turn phones to silent before entering", "Phones are required for the test", "Leave the hall immediately", "Call the invigilator"],
                        0,
                        "Imtihon zaliga kirishdan oldin telefonni ovozsiz rejimga o'tkazish so'ralmoqda.",
                    ),
                    (
                        "🎧 Welcome to Green Valley Hotel. Breakfast is served from 7:00 to 10:30 on the second floor.",
                        ["Breakfast ends at 7:00", "Breakfast is on the ground floor", "Breakfast is served 7:00–10:30 on the 2nd floor", "Dinner starts at 10:30"],
                        2,
                        "Nonushta 2-qavatda soat 7:00 dan 10:30 gacha beriladi.",
                    ),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Workplace & Travel Listening",
                "is_free": 1,
                "rule_uz": (
                    "Qoida: B2 darajali tinglashda so'zlovchining ohangi, rad etish yoki rozi bo'lish iboralari "
                    "(unfortunately, however, rather than) hal qiluvchi ahamiyatga ega."
                ),
                "questions": [
                    (
                        "🎧 Although the hotel room was spotless, the street noise kept me awake all night.",
                        ["The room was dirty", "The hotel was very quiet", "The room was clean, but noisy outside", "The speaker slept deeply"],
                        2,
                        "'spotless' = juda toza, lekin ko'cha shovqini uxlashga qo'ymagan.",
                    ),
                    (
                        "🎧 Rather than printing fifty copies of the handbook, let's share a PDF link during the onboarding session.",
                        ["They will print 50 copies", "They prefer sharing a PDF link instead of printing", "Onboarding is cancelled", "Everyone must bring a printer"],
                        1,
                        "'Rather than printing' = chop etish o'rniga PDF havola ulashish taklif qilindi.",
                    ),
                    (
                        "🎧 We originally planned to launch in April, but supply delays pushed the release to mid-May.",
                        ["Launch happened in April", "Release moved to mid-May due to supply delays", "Supply was faster than expected", "The product was discontinued"],
                        1,
                        "Yetkazib berish kechikishi sababli chiqarish may oyi o'rtasiga surilgan.",
                    ),
                    (
                        "🎧 If you're booking a domestic flight, arriving ninety minutes ahead is usually plenty of time.",
                        ["Arrive 90 minutes before a domestic flight", "Arrive 4 hours before", "International flights need 10 minutes", "Skip check-in completely"],
                        0,
                        "Mahalliy reys uchun 90 daqiqa oldin kelish yetarli.",
                    ),
                    (
                        "🎧 I'd love to join the workshop, provided that it finishes before 5 p.m.",
                        ["Speaker refuses to join", "Speaker will join only if it ends before 5 p.m.", "Workshop starts at 5 p.m.", "Speaker stays until midnight"],
                        1,
                        "'provided that' = sharti bilan (soat 17:00 dan oldin tugasa qatnashadi).",
                    ),
                ],
            },
            {
                "unit_number": 3,
                "title": "Unit 3 · Academic & IELTS Listening (C1)",
                "is_free": 0,
                "rule_uz": (
                    "Qoida: Akademik C1 / IELTS tinglashda parafraza (synonym) va statistik farqlarga e'tibor bering: "
                    "masalan, 'plummeted' = keskin tushib ketdi, 'mitigate' = yumshatmoq."
                ),
                "questions": [
                    (
                        "🎧 While initial urban tree-planting costs are substantial, long-term cooling benefits far outweigh the expenditure.",
                        ["Planting trees is cheap initially", "Long-term benefits outweigh high initial costs", "Trees increase city heat", "The project was rejected"],
                        1,
                        "Boshlang'ich xarajat katta bo'lsa-da, uzoq muddatli foyda undan ustun.",
                    ),
                    (
                        "🎧 Interestingly, participants who took handwritten notes recalled conceptual ideas far better than laptop typists.",
                        ["Laptop users remembered more concepts", "Handwritten notes improved conceptual recall", "Both groups scored identically", "No notes were allowed"],
                        1,
                        "Qo'lda yozganlar tushunchalarni kompyuterda yozganlardan yaxshiroq eslab qolgan.",
                    ),
                    (
                        "🎧 The marine biologist cautioned that without stricter fishing quotas, local cod populations could collapse within a decade.",
                        ["Cod populations are growing rapidly", "Strict quotas are unnecessary", "Without stricter quotas, cod may collapse in 10 years", "Fishing was banned permanently"],
                        2,
                        "Qat'iy kvotalarsiz 10 yil ichida baliq populyatsiyasi yo'qolishi xavfi bor.",
                    ),
                    (
                        "🎧 Contrary to popular belief, bilingual children do not suffer language delays; rather, they show stronger executive control.",
                        ["Bilingualism causes severe delays", "Bilingual kids show stronger executive control", "Monolingual kids are always faster", "Language has no brain effect"],
                        1,
                        "Ikki tilli bolalarda kechikish emas, balki kuchliroq kognitiv nazorat kuzatiladi.",
                    ),
                    (
                        "🎧 To mitigate coastal erosion, engineers combined natural mangrove restoration with low-profile seawalls.",
                        ["They destroyed mangroves", "They combined mangroves with seawalls to reduce erosion", "Erosion stopped naturally", "Only concrete walls were used"],
                        1,
                        "Sohil eroziyasini kamaytirish uchun mangrovlar va himoya devorlari birgalikda qo'llangan.",
                    ),
                ],
            },
        ],
    },
]
