"""Zulayho Teaches English — A1 Grammar (1-30) & A1 Vocabulary (1-30) curriculum."""
from __future__ import annotations

A1_TOPICS: list[dict] = [
    # ==================== A1 GRAMMAR (1-30) ====================
    {
        "track": "grammar", "num": 1, "title": "📘 G1 · English Alphabet",
        "rule_uz": "Qoida: Ingliz alifbosi 26 ta harfdan iborat: 5 ta unli (A, E, I, O, U) va 21 ta undosh ('Y' ba'zan yarim unli). Harflar nomi (letter name) va so'zdagi tovushi (sound) farqlanadi.\nMisol: Apple [æ], Cake [eɪ], Hour [aʊə] ('h' talaffuz qilinmaydi).",
        "questions": [
            ("How many letters are there in the English alphabet?", "26", ["24", "28", "32"], "Ingliz alifbosida jami 26 ta harf mavjud."),
            ("Which group consists ONLY of English vowel letters?", "A, E, I, O, U", ["A, B, C, D, E", "B, F, K, M, T", "E, I, O, R, S"], "Ingliz tilidagi 5 ta asosiy unli harf: A, E, I, O, U."),
            ("In which word is the first letter silent (not pronounced)?", "hour", ["happy", "hotel", "hand"], "'Hour' so'zining boshidagi 'h' harfi o'qilmaydi (/ˈaʊər/)."),
        ],
    },
    {
        "track": "grammar", "num": 2, "title": "📘 G2 · Subject Pronouns",
        "rule_uz": "Qoida: Kishilik ega olmoshlari (Subject Pronouns) gapda ish-harakatni bajaruvchi egasi bo'lib keladi: I (men), You (sen/siz), He (u - erkak), She (u - ayol), It (u - narsa/hayvon), We (biz), They (ular).\nMisol: Ali -> He. Ali and Vali -> They.",
        "questions": [
            ("___ is my best friend. (talking about Dilnoza)", "She", ["He", "It", "We"], "Ayol kishi (Dilnoza) uchun 'She' olmoshi qo'llanadi."),
            ("Look at that new car! ___ is very fast.", "It", ["He", "She", "They"], "Birlikdagi jonsiz narsa (car) uchun 'It' ishlatiladi."),
            ("Madina and I are classmates. ___ study together.", "We", ["They", "You", "She"], "'Madina and I' = biz, shuning uchun 'We' olmoshi keladi."),
        ],
    },
    {
        "track": "grammar", "num": 3, "title": "📘 G3 · Verb To Be (Am / Is / Are)",
        "rule_uz": "Qoida: 'To be' fe'li hozirgi zamonda am / is / are shaklida tuslanadi: I am, He/She/It is, You/We/They are. Inkorda 'not' qo'shiladi (isn't, aren't).\nMisol: I am a student. They are at school.",
        "questions": [
            ("Where ___ your English teacher from?", "is", ["am", "are", "be"], "'your English teacher' 3-shaxs birlik bo'lgani uchun 'is' ishlatiladi."),
            ("I ___ tired today, so I want to rest.", "am", ["is", "are", "be"], "'I' olmoshi doim 'am' bilan keladi."),
            ("___ your brothers at home right now?", "Are", ["Is", "Am", "Be"], "'your brothers' ko'plikda (they), shuning uchun so'roq 'Are' bilan boshlanadi."),
        ],
    },
    {
        "track": "grammar", "num": 4, "title": "📘 G4 · Possessive Adjectives",
        "rule_uz": "Qoida: Egalik sifatlari ot oldidan kelib kimnikiligini bildiradi: my (mening), your (sening/sizning), his (uning-erkak), her (uning-ayol), its (uning-narsa), our (bizning), their (ularning).\nMisol: This is my bag. Her name is Sara.",
        "questions": [
            ("This is Aziz. ___ father is an engineer.", "His", ["He", "Her", "Its"], "Erkak kishiga tegishlilik 'his' (uning) bilan ifodalanadi."),
            ("We love ___ English lessons very much.", "our", ["we", "us", "their"], "'We' egalik sifati sifatida 'our' (bizning) bo'ladi."),
            ("The cat is drinking ___ milk.", "its", ["it's", "his", "their"], "Hayvon/narsaga tegishlilik 'its' (apostrofsiz!) yoziladi."),
        ],
    },
    {
        "track": "grammar", "num": 5, "title": "📘 G5 · Articles (A / An / The)",
        "rule_uz": "Qoida: Birlik sanaladigan otlar oldidan undosh tovushda 'a' (a pen), unli tovushda 'an' (an egg, an umbrella) qo'yiladi. Aniq yoki oldin tilga olingan narsa uchun 'the' ishlatiladi.\nMisol: I see a dog. The dog is black.",
        "questions": [
            ("She ate ___ orange after breakfast.", "an", ["a", "the", "no article"], "'orange' unli tovush bilan boshlangani uchun 'an' artikli qo'yiladi."),
            ("My uncle works at ___ university in London.", "a", ["an", "no article", "any"], "'university' /juː/ undosh tovushi bilan boshlangani uchun 'a' ishlatiladi."),
            ("Please close ___ window near your desk.", "the", ["a", "an", "some"], "Tinglovchiga aniq ma'lum bo'lgan deraza nazarda tutilgani uchun 'the' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 6, "title": "📘 G6 · Singular and Plural Nouns",
        "rule_uz": "Qoida: Ko'plik asosan -s/-es bilan yasaladi (book -> books, box -> boxes, city -> cities). Noto'g'ri ko'plik shakllarini yodlash zarur: man -> men, woman -> women, child -> children, foot -> feet, tooth -> teeth.\nMisol: Two children are playing.",
        "questions": [
            ("There are five ___ playing in the yard.", "children", ["childs", "childes", "child"], "'child' so'zining ko'plik shakli noto'g'ri yasaladi: children."),
            ("She bought two ___ of fresh tomatoes.", "boxes", ["boxs", "box", "boxies"], "-x bilan tugagan otlarga ko'plikda '-es' qo'shiladi: boxes."),
            ("Brush your ___ twice a day.", "teeth", ["tooths", "toothes", "teeths"], "'tooth' (tish) so'zining ko'pligi 'teeth' (tishlar)."),
        ],
    },
    {
        "track": "grammar", "num": 7, "title": "📘 G7 · Demonstrative Pronouns (This / That / These / Those)",
        "rule_uz": "Qoida: Yaqindagi birlik: This (bu), uzoqdagi birlik: That (ana u). Yaqindagi ko'plik: These (bular), uzoqdagi ko'plik: Those (ana ular).\nMisol: This pen is mine; those keys over there are yours.",
        "questions": [
            ("___ shoes in my hand are very comfortable.", "These", ["This", "That", "Those"], "Qo'lda (yaqinda) va ko'plikda ('shoes') bo'lgani uchun 'These'."),
            ("Look at ___ mountain far away!", "that", ["this", "these", "those"], "Uzoqda va birlikda ('mountain') bo'lgani uchun 'that'."),
            ("Are ___ notebooks over there yours?", "those", ["that", "this", "these"], "'over there' uzoqni, 'notebooks' esa ko'plikni bildiradi -> 'those'."),
        ],
    },
    {
        "track": "grammar", "num": 8, "title": "📘 G8 · Have Got / Has Got",
        "rule_uz": "Qoida: Egalikni bildirish uchun I/You/We/They bilan 'have got' ('ve got), He/She/It bilan 'has got' ('s got) ishlatiladi. So'roqda Have/Has oldinga chiqadi.\nMisol: She has got blue eyes. Have you got a car?",
        "questions": [
            ("Timur ___ got a new bicycle.", "has", ["have", "is", "are"], "3-shaxs birlik (Timur = he) bilan 'has got' ishlatiladi."),
            ("___ they got any homework today?", "Have", ["Has", "Do", "Are"], "'they' bilan so'roq 'Have they got...?' tarzida tuziladi."),
            ("I ___ got enough time right now.", "haven't", ["hasn't", "don't", "amn't"], "'I' bilan 'have got' ning inkor shakli: haven't got."),
        ],
    },
    {
        "track": "grammar", "num": 9, "title": "📘 G9 · There Is / There Are",
        "rule_uz": "Qoida: Biror joyda narsa/odam borligini aytishda birlik uchun 'There is', ko'plik uchun 'There are' ishlatiladi. Inkor: There isn't / There aren't.\nMisol: There is a lamp on the table. There are two chairs.",
        "questions": [
            ("___ a large supermarket next to our house.", "There is", ["There are", "They are", "It have"], "Birlikdagi ot ('a large supermarket') bilan 'There is' keladi."),
            ("How many students ___ in your class?", "are there", ["is there", "there are", "have there"], "Ko'plik so'roq gapda 'are there' tartibi qo'llanadi."),
            ("___ any apples in the fridge?", "Are there", ["Is there", "There is", "Have there"], "'any apples' ko'plik bo'lgani uchun 'Are there' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 10, "title": "📘 G10 · Possessive Case ('s)",
        "rule_uz": "Qoida: Birlikdagi jonli otlarga 's qo'shiladi (Sara's book). -s bilan tugagan ko'plik otlarga esa faqat apostrof (') qo'yiladi (students' books).\nMisol: My sister's room. The boys' football.",
        "questions": [
            ("This is ___ phone; he left it here.", "Farrukh's", ["Farrukh", "Farrukhs", "Farrukh is"], "Birlikdagi ismga egalik qo'shimchasi 's bilan yoziladi: Farrukh's."),
            ("The ___ coats are hanging near the entrance.", "teachers'", ["teacher's", "teachers's", "teacher"], "Ko'p o'qituvchilar haqida gap ketganda '-s' dan keyin faqat apostrof qo'yiladi: teachers'."),
            ("We stayed at my ___ house last weekend.", "grandparents'", ["grandparent", "grandparents's", "grandparent'"], "Bobo va buvi (ko'plik 'grandparents') -> 'grandparents''."),
        ],
    },
    {
        "track": "grammar", "num": 11, "title": "📘 G11 · Countable and Uncountable Nouns",
        "rule_uz": "Qoida: Sanaladigan otlar (book, apple) ko'plik shaklini va a/an artiklini oladi. Sanalmaydigan otlar (water, sugar, money, information, advice, bread) doim birlikda keladi va a/an olmaydi.\nMisol: Two bottles of water (lekin 'two waters' emas).",
        "questions": [
            ("Which noun is UNCOUNTABLE in English?", "information", ["chair", "minute", "tomato"], "'information' sanalmaydigan ot bo'lib, ko'plikka o'tmaydi va 'an' olmaydi."),
            ("Can you give me some ___ on learning English?", "advice", ["advices", "an advice", "many advice"], "'advice' (maslahat) ingliz tilida sanalmaydigan otdir."),
            ("We need to buy ___ for the picnic.", "some bread", ["two breads", "a bread", "many bread"], "'bread' sanalmaydigan ot, shuning uchun 'some bread' to'g'ri."),
        ],
    },
    {
        "track": "grammar", "num": 12, "title": "📘 G12 · Some / Any",
        "rule_uz": "Qoida: 'Some' tasdiq gaplarda va iltimos/taklif so'roqlarida (Would you like some tea?) ishlatiladi. 'Any' oddiy so'roq va inkor gaplarda keladi.\nMisol: I have some money. Do you have any questions?",
        "questions": [
            ("There isn't ___ milk left in the bottle.", "any", ["some", "a", "many"], "Inkor gapda sanalmaydigan ot bilan 'any' ishlatiladi."),
            ("Would you like ___ sugar in your coffee?", "some", ["any", "a", "few"], "Taklif (Would you like...?) so'roqlarida 'some' qo'llanadi."),
            ("She bought ___ new magazines at the kiosk.", "some", ["any", "much", "a"], "Tasdiq gapda ko'plik ot bilan 'some' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 13, "title": "📘 G13 · Much / Many / A Lot Of",
        "rule_uz": "Qoida: 'Many' — sanaladigan ko'plik otlar bilan; 'Much' — sanalmaydigan otlar bilan (asosan so'roq/inkorda); 'A lot of / Lots of' — ikkalasi bilan (asosan tasdiqda).\nMisol: How much time? How many friends? A lot of books.",
        "questions": [
            ("How ___ water do you drink every day?", "much", ["many", "few", "a lot"], "'water' sanalmaydigan ot bo'lgani uchun 'How much' ishlatiladi."),
            ("There are ___ cars on the main road this morning.", "a lot of", ["much", "a little", "very"], "Tasdiq gapda sanaladigan ko'plik ot ('cars') bilan 'a lot of' tabiiy keladi."),
            ("I don't have ___ free time during exams.", "much", ["many", "few", "several"], "Inkor gapda sanalmaydigan ot ('time') bilan 'much' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 14, "title": "📘 G14 · Prepositions of Place",
        "rule_uz": "Qoida: O'rin predloglari: in (ichida), on (ustida/yuzasida), under (ostida), behind (orqasida), in front of (oldida), next to (yonida), between (orasida).\nMisol: The keys are on the table, next to the phone.",
        "questions": [
            ("The cat is sleeping ___ the sofa.", "under", ["between", "into", "of"], "Divan ostida ma'nosida 'under the sofa' ishlatiladi."),
            ("The bank is ___ the post office and the pharmacy.", "between", ["among", "next", "under"], "Ikki narsa orasida bo'lganda 'between ... and ...' qo'llanadi."),
            ("Please put the plates ___ the table.", "on", ["in", "at", "between"], "Stol yuzasi/ustiga qo'yishda 'on' predlogi ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 15, "title": "📘 G15 · Prepositions of Time (In / On / At)",
        "rule_uz": "Qoida: AT — aniq soat/vaqt (at 7:00, at night, at noon). ON — kunlar va sanalar (on Monday, on 5th May). IN — oy, yil, fasl, kun qismi (in July, in 2025, in the morning).\nMisol: My birthday is on May 12th.",
        "questions": [
            ("Our English lesson starts ___ 9 o'clock.", "at", ["on", "in", "by"], "Aniq soat oldidan doim 'at' predlogi qo'yiladi."),
            ("We don't go to school ___ Sundays.", "on", ["in", "at", "for"], "Hafta kunlari oldidan 'on' ishlatiladi (on Sundays)."),
            ("It often snows heavily ___ January.", "in", ["on", "at", "to"], "Oylar nomi oldidan 'in' predlogi qo'yiladi (in January)."),
        ],
    },
    {
        "track": "grammar", "num": 16, "title": "📘 G16 · Present Simple",
        "rule_uz": "Qoida: Present Simple muntazam takrorlanadigan odatlar va umumiy haqiqatlarni bildiradi. He/She/It bilan fe'lga -s/-es qo'shiladi (go -> goes, study -> studies).\nMisol: The sun rises in the east. He studies every evening.",
        "questions": [
            ("My brother ___ English at a language center.", "teaches", ["teach", "teaching", "teachs"], "'My brother' (he) bilan '-ch' da tugagan fe'lga '-es' qo'shiladi: teaches."),
            ("Birds ___ south before winter arrives.", "fly", ["flies", "flying", "to fly"], "'Birds' ko'plik (they) bo'lgani uchun fe'lga -s qo'shilmaydi."),
            ("Anvar usually ___ his homework after dinner.", "does", ["do", "is do", "doing"], "'Anvar' 3-shaxs birlik -> 'do' fe'li 'does' shaklida keladi."),
        ],
    },
    {
        "track": "grammar", "num": 17, "title": "📘 G17 · Present Simple (Negative and Interrogative Forms)",
        "rule_uz": "Qoida: Present Simple inkor va so'roq gaplarda do/does yordamchi fe'llari ishlatiladi, asosiy fe'ldan -s tushib qoladi! I/You/We/They -> do/don't; He/She/It -> does/doesn't.\nMisol: Does he play tennis? No, he doesn't.",
        "questions": [
            ("___ your sister like classical music?", "Does", ["Do", "Is", "Has"], "3-shaxs birlik ('your sister') bilan so'roq 'Does' yordamida tuziladi."),
            ("They ___ eat fast food very often.", "don't", ["doesn't", "aren't", "not"], "'They' bilan inkor shakli 'don't' + asosiy fe'l bo'ladi."),
            ("Where ___ your friend work?", "does", ["do", "is", "are"], "Maxsus so'roq: Where + does + your friend + work?"),
        ],
    },
    {
        "track": "grammar", "num": 18, "title": "📘 G18 · Adverbs of Frequency",
        "rule_uz": "Qoida: Takrorlanish ravishlari: always (100%), usually (80%), often (60%), sometimes (40%), rarely (15%), never (0%). Ular asosiy fe'ldan OLDIN, lekin 'to be' (am/is/are) dan KEYIN keladi.\nMisol: She always arrives early. She is always happy.",
        "questions": [
            ("Which word order is CORRECT?", "He is never late.", ["He never is late.", "Never he is late.", "He late is never."], "Ravish 'to be' fe'lidan keyin keladi: He is never late."),
            ("I ___ drink green tea in the morning.", "usually", ["am usually", "usually am", "don't never"], "Asosiy fe'l ('drink') dan oldin ravish qo'yiladi: I usually drink."),
            ("She is vegetarian, so she ___ eats meat.", "never", ["always", "often", "usually"], "Vegetarian go'sht yemagani uchun 'never' (hech qachon) mos keladi."),
        ],
    },
    {
        "track": "grammar", "num": 19, "title": "📘 G19 · Imperatives",
        "rule_uz": "Qoida: Buyruq gaplar (Imperatives) fe'lning 1-shakli (to'g'ridan-to'g'ri 'to' siz) bilan boshlanadi. Bo'lishsiz buyruq uchun 'Don't' + fe'l ishlatiladi.\nMisol: Open the window, please. Don't run in the corridor!",
        "questions": [
            ("___ quiet, please! The baby is sleeping.", "Be", ["Are", "Is", "To be"], "Buyruq gapda fe'lning asosiy shakli 'Be' ishlatiladi."),
            ("___ touch that hot iron!", "Don't", ["Doesn't", "Not", "No"], "Taqiq/bo'lishsiz buyruq 'Don't + fe'l' bilan yasaladi."),
            ("___ your seatbelt before driving.", "Fasten", ["Fastens", "Fastening", "To fasten"], "Buyruq shaklida fe'lga qo'shimcha qo'shilmaydi: Fasten."),
        ],
    },
    {
        "track": "grammar", "num": 20, "title": "📘 G20 · Can / Can't (Ability and Permission)",
        "rule_uz": "Qoida: 'Can' qobiliyatni ('qila olmoq') yoki ruxsatni bildiradi. Barcha shaxslar uchun bir xil ishlatiladi (-s olmaydi!) va undan keyin fe'l 'to' siz keladi.\nMisol: She can swim well. Can I borrow your pen?",
        "questions": [
            ("Dilshod ___ speak three languages fluently.", "can", ["cans", "can to", "is can"], "Modal fe'l 'can' 3-shaxs birlikda '-s' olmaydi va 'to' siz keladi."),
            ("Excuse me, ___ I open the window?", "can", ["do can", "am", "does"], "Ruxsat so'rashda 'Can I ...?' tuzilmasi ishlatiladi."),
            ("Penguins have wings, but they ___ fly.", "can't", ["don't can", "not can", "aren't can"], "'can' ning inkori 'can't' (cannot), 'don't' ishlatilmaydi."),
        ],
    },
    {
        "track": "grammar", "num": 21, "title": "📘 G21 · Present Continuous",
        "rule_uz": "Qoida: Present Continuous ayni damda (now, at the moment, Look!, Listen!) davom etayotgan harakatni bildiradi: am/is/are + V-ing.\nMisol: Listen! Someone is playing the piano.",
        "questions": [
            ("Shh! The students ___ a test right now.", "are writing", ["write", "writes", "is writing"], "'right now' va ko'plik ('students') bilan 'are writing'."),
            ("Look! It ___ outside.", "is raining", ["rains", "rain", "raining"], "'Look!' ayni damdagi jarayon -> 'is raining'."),
            ("What ___ doing at the moment?", "is Malika", ["Malika is", "does Malika", "are Malika"], "So'roq tartibi: What + is + Malika + doing?"),
        ],
    },
    {
        "track": "grammar", "num": 22, "title": "📘 G22 · Present Simple vs Present Continuous",
        "rule_uz": "Qoida: Present Simple — doimiy odat (every day, usually). Present Continuous — hozirgi vaqtinchalik jarayon (now, today, this week). Holat fe'llari (know, like, want, love) odatda -ing olmaydi.\nMisol: I usually walk, but today I'm taking a bus.",
        "questions": [
            ("Kamola usually drinks tea, but today she ___ coffee.", "is having", ["has", "have", "having"], "'usually' -> Present Simple, 'today' (vaqtinchalik istisno) -> Present Continuous ('is having')."),
            ("I ___ the answer to your question right now.", "know", ["am knowing", "knowing", "knows"], "'know' holat fe'li bo'lgani uchun Continuous zamonda ishlatilmaydi."),
            ("Every Saturday my father ___ the car.", "washes", ["is washing", "wash", "washing"], "'Every Saturday' muntazam odat -> Present Simple ('washes')."),
        ],
    },
    {
        "track": "grammar", "num": 23, "title": "📘 G23 · Object Pronouns",
        "rule_uz": "Qoida: To'ldiruvchi olmoshlar (Object Pronouns) fe'l yoki predlogdan KEYIN keladi: me (meni/menga), you (seni), him (uni-erkak), her (uni-ayol), it (uni), us (bizni), them (ularni).\nMisol: Help me! Wait for them.",
        "questions": [
            ("Where are my keys? I can't find ___.", "them", ["they", "their", "it"], "'keys' ko'plik bo'lgani uchun fe'ldan keyin 'them' ishlatiladi."),
            ("Aziza is kind. Everybody in the group likes ___.", "her", ["she", "hers", "him"], "Ayol kishi uchun to'ldiruvchi olmosh — 'her'."),
            ("Please tell ___ the truth about what happened.", "us", ["we", "our", "ours"], "'tell' fe'lidan keyin 'we' emas, to'ldiruvchi 'us' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 24, "title": "📘 G24 · Wh-Questions (What / Where / When / Who / Why / How)",
        "rule_uz": "Qoida: So'roq so'zlari: What (nima), Where (qayerda), When (qachon), Who (kim), Why (nega -> javobi Because), How (qanday / nechta: How many, How old).\nMisol: Why are you smiling? Because I passed the exam.",
        "questions": [
            ("___ does the train leave? — At 6:30 a.m.", "When", ["Where", "Who", "Why"], "Vaqt so'ralganda 'When' (qachon) so'roq so'zi qo'llanadi."),
            ("___ are you wearing a coat? — Because it is freezing.", "Why", ["What", "When", "Who"], "Sabab so'ralganda 'Why' ishlatiladi (javobi 'Because' bilan boshlanadi)."),
            ("___ sits next to you in class?", "Who", ["What", "Where", "When"], "Shaxs (kim?) so'ralganda 'Who' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 25, "title": "📘 G25 · Like / Love / Hate + Noun or -ing",
        "rule_uz": "Qoida: Like / love / enjoy / hate fe'llaridan keyin ot (music, cats) YOKI harakatning -ing shakli (V-ing) keladi: I love reading.\nMisol: She hates waking up early on cold mornings.",
        "questions": [
            ("My younger brother loves ___ cartoons after school.", "watching", ["watch", "watches", "watched"], "'love' fe'lidan keyin harakat '-ing' shaklida keladi: love watching."),
            ("Do you enjoy ___ in the park?", "jogging", ["jog", "to jogging", "jogs"], "'enjoy' fe'lidan keyin doim gerundiy (-ing) ishlatiladi: enjoy jogging."),
            ("I hate ___ in long queues at the supermarket.", "waiting", ["wait", "waits", "to waiting"], "'hate + V-ing' qoidasiga ko'ra 'waiting' to'g'ri."),
        ],
    },
    {
        "track": "grammar", "num": 26, "title": "📘 G26 · Would Like",
        "rule_uz": "Qoida: 'Would like' ('d like) xohish va muloyim taklifni bildiradi: 'I'd like + ot' yoki 'I'd like + to + V1'. Like — umumiy yoqtirish, would like — hozir xohlash.\nMisol: Would you like to join us? I'd like a cup of tea.",
        "questions": [
            ("I'm thirsty. I'd like ___ a glass of cold water.", "to drink", ["drinking", "drink", "drank"], "'would like' dan keyin fe'l 'to + V1' shaklida keladi: to drink."),
            ("___ you like a slice of homemade cake?", "Would", ["Do", "Are", "Can"], "Muloyim taklif uchun 'Would you like...?' ishlatiladi."),
            ("We ___ like to visit Khiva next spring.", "would", ["are", "do", "have"], "Kelajakdagi istakni muloyim bildirish: 'We would like to visit'."),
        ],
    },
    {
        "track": "grammar", "num": 27, "title": "📘 G27 · Was / Were",
        "rule_uz": "Qoida: 'To be' ning o'tgan zamon shakli: I/He/She/It -> was (wasn't); You/We/They -> were (weren't). So'roqda Was/Were eganing oldiga o'tadi.\nMisol: Where were you yesterday? I was at the library.",
        "questions": [
            ("Where ___ you last night at 9 p.m.?", "were", ["was", "are", "did"], "'you' bilan o'tgan zamonda 'to be' shakli 'were' bo'ladi."),
            ("The weather ___ sunny and warm yesterday.", "was", ["were", "is", "did"], "'The weather' birlikda bo'lgani uchun 'was' qo'yiladi."),
            ("They ___ at the office on Sunday because it was closed.", "weren't", ["wasn't", "didn't", "aren't"], "'They' uchun o'tgan zamon inkori: weren't."),
        ],
    },
    {
        "track": "grammar", "num": 28, "title": "📘 G28 · Basic Conjunctions (And / But / Or / Because)",
        "rule_uz": "Qoida: Bog'lovchilar: AND (va — qo'shish), BUT (lekin — qarama-qarshilik), OR (yoki — tanlov), BECAUSE (chunki — sabab), SO (shuning uchun — natija).\nMisol: I was tired, but I finished my work.",
        "questions": [
            ("I wanted to go out, ___ it started raining heavily.", "but", ["because", "and", "or"], "Ikki qarama-qarshi fikrni bog'lash uchun 'but' (lekin) ishlatiladi."),
            ("She stayed at home ___ she had a headache.", "because", ["but", "or", "so"], "Sababni tushuntirishda 'because' (chunki) keladi."),
            ("Would you prefer tea ___ coffee?", "or", ["but", "because", "so"], "Tanlov bildirish uchun 'or' (yoki) ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 29, "title": "📘 G29 · Comparative Adjectives",
        "rule_uz": "Qoida: Qiyosiy daraja: qisqa sifatlarga -er + than (taller than, bigger than); uzun (2+ bo'g'in) sifatlarga more + sifat + than (more expensive than). Istisnolar: good -> better, bad -> worse.\nMisol: Samarkand is older than New York.",
        "questions": [
            ("This exercise is ___ than the previous one.", "easier", ["more easy", "easyer", "easiest"], "-y bilan tugagan qisqa sifatda -ier yasaladi: easy -> easier."),
            ("A train ticket is usually ___ than a plane ticket.", "cheaper", ["more cheap", "cheapest", "cheap"], "Qisqa sifat 'cheap' qiyosiy darajada 'cheaper' bo'ladi."),
            ("Your English pronunciation is much ___ now!", "better", ["gooder", "more good", "best"], "'good' sifatining qiyosiy darajasi noto'g'ri yasaladi: better."),
        ],
    },
    {
        "track": "grammar", "num": 30, "title": "📘 G30 · Basic Past Simple (Regular and Irregular Verbs)",
        "rule_uz": "Qoida: Past Simple tugallangan o'tgan harakatlar uchun: to'g'ri fe'llar + -ed (played, stopped), noto'g'ri fe'llar 2-shakl (see -> saw, go -> went). So'roq/inkor: Did / Didn't + V1.\nMisol: Did you see Ali? Yes, I saw him an hour ago.",
        "questions": [
            ("We ___ to Bukhara by high-speed train last month.", "went", ["go", "goed", "gone"], "'go' noto'g'ri fe'lining Past Simple 2-shakli 'went'."),
            ("Did Madina ___ her grandmother on Sunday?", "visit", ["visited", "visiting", "visits"], "'Did' kelgan so'roq gapda asosiy fe'l 1-shaklda ('visit') qoladi."),
            ("He ___ watch TV yesterday; he studied until midnight.", "didn't", ["wasn't", "don't", "not"], "Oddiy fe'lning o'tgan zamon inkorida 'didn't + V1' ishlatiladi."),
        ],
    },

    # ==================== A1 VOCABULARY (1-30) ====================
    {
        "track": "vocabulary", "num": 1, "title": "📚 V1 · Greetings and Introductions",
        "rule_uz": "So'z boyligi: Salomlashish va tanishish iboralari — Nice to meet you (Tanishganimdan xursandman), How are you? (Qalaysiz?), My name is... (Mening ismim...), See you soon (Tez orada ko'rishamiz), Good morning/afternoon/evening.",
        "questions": [
            ("What is the polite reply when someone says 'Nice to meet you'?", "Nice to meet you too!", ["See you yesterday!", "Excuse me, goodbye.", "My name are fine."], "'Nice to meet you' ga 'Nice to meet you too!' deb javob beriladi."),
            ("Which greeting is best at 8:30 in the morning?", "Good morning", ["Good night", "Good evening", "Goodbye"], "Ertalab soat 12:00 gacha 'Good morning' deyiladi."),
            ("'How's it going?' means the same as:", "How are you?", ["Where are you going?", "What is your job?", "Who are you?"], "'How's it going?' — norasmiy 'Ishlaringiz qalay / Qalaysiz?' degani."),
        ],
    },
    {
        "track": "vocabulary", "num": 2, "title": "📚 V2 · Numbers (0–100)",
        "rule_uz": "So'z boyligi: Sonlar — 13 thirteen, 14 fourteen, 15 fifteen; o'nliklar -ty bilan tugaydi: 30 thirty, 40 forty ('u' yo'q!), 50 fifty, 100 one hundred.\nDiqqat: 14 (fourteen) vs 40 (forty) imlosiga e'tibor bering.",
        "questions": [
            ("Which number is spelled CORRECTLY?", "forty", ["fourty", "forteen", "fifteen-ty"], "40 soni inglizchada 'u' siz 'forty' shaklida yoziladi."),
            ("What comes directly after sixty-nine (69)?", "seventy", ["sixty-ten", "seventeen", "eighty"], "69 dan keyin 70 (seventy) keladi."),
            ("How do you write 15 in words?", "fifteen", ["fiveteen", "fifty", "fifteen-one"], "15 soni 'fifteen' tarzida yoziladi (50 esa 'fifty')."),
        ],
    },
    {
        "track": "vocabulary", "num": 3, "title": "📚 V3 · Countries and Nationalities",
        "rule_uz": "So'z boyligi: Davlat va millatlar — Uzbekistan / Uzbek, England (the UK) / British, the USA / American, Turkey / Turkish, Japan / Japanese, France / French, Germany / German, Spain / Spanish.\nEslatma: Davlat va millatlar bosh harf bilan yoziladi.",
        "questions": [
            ("Akmal is from Japan. He is ___.", "Japanese", ["Japanian", "Japanish", "Japaner"], "Yaponiyadan kelgan kishi 'Japanese' deyiladi."),
            ("People who come from Turkey are ___.", "Turkish", ["Turkese", "Turkeyan", "Turkan"], "Turkiya millati/tili — 'Turkish'."),
            ("Sophia lives in Paris, the capital of ___.", "France", ["French", "Spain", "Italy"], "Parij Fransiya ('France') poytaxti; 'French' esa fransuz millati/tili."),
        ],
    },
    {
        "track": "vocabulary", "num": 4, "title": "📚 V4 · Personal Information",
        "rule_uz": "So'z boyligi: Shaxsiy ma'lumotlar — first name (ism), surname / last name (familiya), age (yosh), address (manzil), phone number (telefon raqam), email, nationality (millat), marital status (oilaviy holat: single/married).",
        "questions": [
            ("In 'Karimov Jasur', 'Karimov' is his ___.", "surname", ["first name", "address", "age"], "'Surname' (yoki last name) familiyani bildiradi."),
            ("When a form asks 'Are you married or ___?', which word completes it?", "single", ["tall", "friendly", "clever"], "Oilaviy holatda 'married' (turmush qurgan) ning aksi 'single' (bo'ydoq/turmush qurmagan)."),
            ("Where do you live? — This asks about your ___.", "address", ["nationality", "hobby", "signature"], "Yashash manzili inglizchada 'address' deb ataladi."),
        ],
    },
    {
        "track": "vocabulary", "num": 5, "title": "📚 V5 · Family Members",
        "rule_uz": "So'z boyligi: Oila a'zolari — parents (ota-ona), mother/father, brother/sister, husband (er), wife (xotin), son (o'g'il), daughter (qiz), aunt (xola/amma), uncle (amaki/tog'a), cousin (amakivachcha/xolavachcha).",
        "questions": [
            ("Your mother's brother is your ___.", "uncle", ["aunt", "cousin", "nephew"], "Ona yoki otaning akasi/ukasi 'uncle' deb ataladi."),
            ("Your aunt's son or daughter is your ___.", "cousin", ["brother", "nephew", "uncle"], "Xola, amma, tog'a yoki amakining farzandi 'cousin' deyiladi."),
            ("Mr. and Mrs. Smith have two ___: a boy and a girl.", "children", ["parents", "wives", "uncles"], "O'g'il va qiz farzandlar birgalikda 'children' (farzandlar) bo'ladi."),
        ],
    },
    {
        "track": "vocabulary", "num": 6, "title": "📚 V6 · Jobs and Occupations",
        "rule_uz": "So'z boyligi: Kasblar (doim 'a/an' artikli bilan!) — a doctor, a nurse (hamshira), a teacher, an engineer, a chef (oshpaz), a pilot, a police officer, a driver, a shop assistant (sotuvchi).\nMisol: She is an architect.",
        "questions": [
            ("Who prepares delicious meals in a restaurant?", "a chef", ["a pilot", "a dentist", "a mechanic"], "Restoranda taom pishiruvchi oshpaz 'a chef' deyiladi."),
            ("Who looks after patients alongside doctors in a hospital?", "a nurse", ["an accountant", "a driver", "a builder"], "Shifoxonada bemorlarga qaraydigan hamshira — 'a nurse'."),
            ("Which job designs bridges, machines, or software?", "an engineer", ["a waiter", "a barber", "a farmer"], "Muhandis inglizchada 'an engineer' deb ataladi."),
        ],
    },
    {
        "track": "vocabulary", "num": 7, "title": "📚 V7 · Days of the Week, Months and Seasons",
        "rule_uz": "So'z boyligi: Kunlar (Monday–Sunday), Oylar (January–December), Fasllar (spring — bahor, summer — yoz, autumn/fall — kuz, winter — qish). Kun va oylar doim bosh harfda yoziladi.",
        "questions": [
            ("Which day comes right between Wednesday and Friday?", "Thursday", ["Tuesday", "Saturday", "Monday"], "Chorshanba (Wednesday) va juma (Friday) orasida payshanba (Thursday) keladi."),
            ("In which season do leaves turn yellow and fall from trees?", "autumn", ["spring", "summer", "winter"], "Barglar sarg'ayib to'kiladigan fasl — 'autumn' (kuz)."),
            ("Which month is the shortest of the year?", "February", ["January", "April", "March"], "Eng qisqa oy (28 yoki 29 kun) — fevral ('February')."),
        ],
    },
    {
        "track": "vocabulary", "num": 8, "title": "📚 V8 · Time and Dates",
        "rule_uz": "So'z boyligi: Vaqt aytish — o'clock (aniq soat), half past (yarim: half past 3 = 3:30), quarter past (15 daqiqa o'tdi), quarter to (15 daqiqa kam). Sana: the first (1st), the second (2nd), the third (3rd).",
        "questions": [
            ("What time is 'half past seven'?", "7:30", ["7:15", "6:30", "7:45"], "'Half past seven' = yetti yarim (7:30)."),
            ("How do you say '8:45' using 'quarter'?", "a quarter to nine", ["a quarter past eight", "a quarter to eight", "half past eight"], "9 ga 15 daqiqa kam -> 'a quarter to nine'."),
            ("How is the date '3 May' spoken in English?", "the third of May", ["three of May", "the threeth of May", "May thirty"], "Sanalar tartib son bilan o'qiladi: the third of May."),
        ],
    },
    {
        "track": "vocabulary", "num": 9, "title": "📚 V9 · Colours and Shapes",
        "rule_uz": "So'z boyligi: Ranglar — red, blue, green, yellow, orange, purple (binafsha), pink (pushti), brown, grey, black, white. Shakllar — circle (doira), square (kvadrat), triangle (uchburchak), rectangle (to'rtburchak).",
        "questions": [
            ("What colour do you get when you mix red and white?", "pink", ["purple", "orange", "green"], "Qizil va oq qo'shilganda pushti ('pink') rang hosil bo'ladi."),
            ("Which shape has three straight sides and three angles?", "triangle", ["circle", "square", "rectangle"], "Uchta tomoni bor shakl — uchburchak ('triangle')."),
            ("A football pitch is shaped like a ___.", "rectangle", ["triangle", "circle", "star"], "Futbol maydoni shakli to'rtburchak ('rectangle')."),
        ],
    },
    {
        "track": "vocabulary", "num": 10, "title": "📚 V10 · Classroom Objects and School Supplies",
        "rule_uz": "So'z boyligi: Sinf buyumlari — board (doska), desk (parta), notebook (daftar), pen/pencil, eraser/rubber (o'chirg'ich), ruler (chizg'ich), scissors (qaychi), backpack (ryukzak), sharpener (ochqich).",
        "questions": [
            ("Which item do you use to draw a straight line or measure centimetres?", "a ruler", ["an eraser", "a sharpener", "a glue stick"], "Chiziq chizish va o'lchash uchun chizg'ich ('ruler') ishlatiladi."),
            ("You made a mistake with your pencil. What do you need?", "an eraser", ["a ruler", "a stapler", "a marker"], "Qalam yozuvini o'chirish uchun o'chirg'ich ('eraser' / 'rubber') kerak."),
            ("Where do students keep all their textbooks when walking to school?", "backpack", ["blackboard", "chalk", "dictionary"], "Darsliklar solinadigan maktab sumkasi — 'backpack'."),
        ],
    },
    {
        "track": "vocabulary", "num": 11, "title": "📚 V11 · School Subjects",
        "rule_uz": "So'z boyligi: Maktab fanlari — Mathematics (Maths), History (tarix), Geography (geografiya), Biology (biologiya), Chemistry (kimyo), Physics (fizika), Literature (adabiyot), Art (tasviriy san'at), PE (jismoniy tarbiya).",
        "questions": [
            ("In which subject do students study maps, rivers, and mountains?", "Geography", ["Chemistry", "History", "Maths"], "Xaritalar, daryolar va tog'larni 'Geography' fanida o'rganamiz."),
            ("In which class do you learn about past events and ancient empires?", "History", ["Physics", "Biology", "Art"], "O'tmish voqealari va qadimgi davlatlarni 'History' (tarix) o'rgatadi."),
            ("What does 'PE' stand for at school?", "Physical Education", ["Private English", "Public Exam", "Physics Exercise"], "'PE' — Physical Education (jismoniy tarbiya) qisqartmasi."),
        ],
    },
    {
        "track": "vocabulary", "num": 12, "title": "📚 V12 · Daily Routines and Activities",
        "rule_uz": "So'z boyligi: Kundalik odatlar — wake up (uyg'onmoq), get up (o'rindan turmoq), brush my teeth (tish yuvmoq), have breakfast/lunch/dinner, get dressed (kiyinmoq), go to work/school, take a shower, go to bed.",
        "questions": [
            ("What do you usually do right before putting on your school clothes?", "take a shower", ["go to bed", "have dinner", "fall asleep"], "Kiyinishdan oldin dush qabul qilish — 'take a shower'."),
            ("Complete the phrase: 'I always ___ my teeth after meals.'", "brush", ["wash", "comb", "dress"], "Tish yuvish inglizchada 'brush my teeth' birikmasi bilan aytiladi."),
            ("At 10:30 p.m., I feel sleepy and ___.", "go to bed", ["wake up", "get dressed", "have breakfast"], "Uxlash uchun yotish — 'go to bed'."),
        ],
    },
    {
        "track": "vocabulary", "num": 13, "title": "📚 V13 · Food and Drinks",
        "rule_uz": "So'z boyligi: Taom va ichimliklar — bread, cheese, butter, egg, soup, rice, chicken, beef (mol go'shti), fish, tea, coffee, juice, sparkling/still water. O'lcham: a cup of tea, a slice of bread.",
        "questions": [
            ("Which one is a DRINKS item, not food?", "orange juice", ["cheese", "soup", "chicken"], "'orange juice' (apelsin sharbati) ichimlikdir."),
            ("Which dairy product is yellow or white and often put in sandwiches?", "cheese", ["rice", "pepper", "bread"], "Sut mahsuloti bo'lib buterbrodga solinadigan narsa — 'cheese' (pishloq)."),
            ("Choose the natural collocation: 'Would you like a ___ of pizza?'", "slice", ["cup", "bottle", "jar"], "Pitsaning bir bo'lagi 'a slice of pizza' deyiladi."),
        ],
    },
    {
        "track": "vocabulary", "num": 14, "title": "📚 V14 · Fruits and Vegetables",
        "rule_uz": "So'z boyligi: Mevalar — apple, banana, pear (nok), peach (shaftoli), grape (uzum), strawberry (qulupnay), watermelon (tarvuz). Sabzavotlar — potato, tomato, carrot (sabzi), onion (piyoz), cucumber (bodring), cabbage (karam).",
        "questions": [
            ("Which of these is a VEGETABLE?", "carrot", ["peach", "grape", "strawberry"], "'carrot' (sabzi) sabzavot; qolganlari meva."),
            ("Which fruit is large, green outside, red inside, and eaten in summer?", "watermelon", ["lemon", "pear", "onion"], "Tashi yashil, ichi qizil yozgi meva — 'watermelon' (tarvuz)."),
            ("People often cry when they chop a(n) ___ for soup.", "onion", ["cucumber", "banana", "apple"], "To'g'raganda ko'zni yoshlantiradigan sabzavot — 'onion' (piyoz)."),
        ],
    },
    {
        "track": "vocabulary", "num": 15, "title": "📚 V15 · Animals and Pets",
        "rule_uz": "So'z boyligi: Uy hayvonlari (pets) — dog, cat, parrot, rabbit, goldfish. Ferma va yovvoyi hayvonlar — horse, cow (sigir), sheep (qo'y), lion, tiger, elephant, giraffe (jirafa), monkey.",
        "questions": [
            ("Which animal has a very long neck to reach high tree leaves?", "giraffe", ["rabbit", "goldfish", "cow"], "Juda uzun bo'yinli hayvon — 'giraffe'."),
            ("Which farm animal gives us wool and has the same singular and plural form?", "sheep", ["horse", "dog", "lion"], "'sheep' (qo'y) birlikda ham, ko'plikda ham 'sheep' bo'ladi."),
            ("Which animal is a common house pet that likes chasing mice?", "cat", ["tiger", "elephant", "bear"], "Sichqon ovlaydigan uy hayvoni — 'cat' (mushuk)."),
        ],
    },
    {
        "track": "vocabulary", "num": 16, "title": "📚 V16 · Parts of the Body",
        "rule_uz": "So'z boyligi: Tana a'zolari — head, face, eyes, ears, nose, mouth, neck, shoulder (yelka), arm (qo'l), hand (kaft), finger (qo'l barmog'i), leg (oyoq), knee (tizza), foot/feet (oyoq panjasi), toe (oyoq barmog'i).",
        "questions": [
            ("Which body part connects your head to your shoulders?", "neck", ["knee", "elbow", "ankle"], "Boshni yelka bilan bog'lovchi qism — 'neck' (bo'yin)."),
            ("You have five ___ on each hand and five toes on each foot.", "fingers", ["knees", "ears", "legs"], "Qo'l barmoqlari 'fingers', oyoq barmoqlari esa 'toes' deyiladi."),
            ("Which part of your leg bends in the middle?", "knee", ["wrist", "nose", "shoulder"], "Oyoqning bukiladigan o'rta qismi — 'knee' (tizza)."),
        ],
    },
    {
        "track": "vocabulary", "num": 17, "title": "📚 V17 · Clothes and Accessories",
        "rule_uz": "So'z boyligi: Kiyimlar — shirt (ko'ylak), T-shirt, trousers/pants (shim), jeans, dress (ayollar ko'ylagi), skirt (yubka), jacket, coat (palto), shoes, boots, socks. Aksessuarlar — hat, scarf (sharf), glasses, belt (kamar).",
        "questions": [
            ("What do you wear around your neck when it snows outside?", "a scarf", ["socks", "a belt", "trousers"], "Qishda bo'yinga o'raladigan kiyim — 'a scarf' (sharf)."),
            ("Always put on clean ___ before putting on your trainers.", "socks", ["hats", "scarves", "glasses"], "Krossovkadan oldin paypoq ('socks') kiyiladi."),
            ("Which accessory helps hold your trousers in place?", "a belt", ["a glove", "a jacket", "a skirt"], "Shimni ushlab turadigan kamar — 'a belt'."),
        ],
    },
    {
        "track": "vocabulary", "num": 18, "title": "📚 V18 · Appearance and Personality",
        "rule_uz": "So'z boyligi: Tashqi ko'rinish — tall/short, slim/plump, curly/straight hair (jingalak/tekis soch), beard (soqol). Xarakter — kind (mehribon), friendly (do'stona), funny, hard-working (mehnatkash), polite (odobli), shy (uyatchan).",
        "questions": [
            ("Which adjective describes hair that has lots of waves and loops?", "curly", ["straight", "tall", "polite"], "Jingalak soch inglizchada 'curly hair' deyiladi."),
            ("A person who always says 'please' and 'thank you' is ___.", "polite", ["lazy", "short", "curly"], "Xushmuomala va odobli inson 'polite' deb ta'riflanadi."),
            ("What is the opposite of 'friendly' and outgoing?", "shy", ["slim", "tall", "kind"], "Kirishimli/do'stonaning aksi — tortinchoq ('shy')."),
        ],
    },
    {
        "track": "vocabulary", "num": 19, "title": "📚 V19 · House and Furniture",
        "rule_uz": "So'z boyligi: Uy va mebellar — apartment/flat (kvartira), roof (tom), stairs (zina), garden (bog'), sofa (divan), armchair (kreslo), wardrobe (kiyim javoni), bookshelf, bed, rug/carpet (gilam), mirror (ko'zgu).",
        "questions": [
            ("Where do you hang your coats and keep clean shirts?", "wardrobe", ["fridge", "shower", "stairs"], "Kiyim saqlanadigan shkaf — 'wardrobe'."),
            ("You can look at yourself in a ___ while brushing your hair.", "mirror", ["carpet", "sofa", "shelf"], "O'zingizga qaraydigan ko'zgu — 'mirror'."),
            ("To go from the first floor to the second floor inside a house, you walk up the ___.", "stairs", ["roof", "garden", "wardrobe"], "Qavatlar orasidan chiqiladigan zina — 'stairs'."),
        ],
    },
    {
        "track": "vocabulary", "num": 20, "title": "📚 V20 · Rooms and Household Objects",
        "rule_uz": "So'z boyligi: Xonalar — living room (mehmonxona), kitchen (oshxona), bedroom (yotoqxona), bathroom (hammom), hall (dahliz). Jihozlar — fridge (muzlatgich), oven/cooker (plita), sink (rakovina), towel (sochiq), pillow (yostiq).",
        "questions": [
            ("In which room do you usually find an oven, a fridge, and a kettle?", "kitchen", ["bathroom", "bedroom", "garage"], "Plita, muzlatgich va choynak oshxonada ('kitchen') turadi."),
            ("What soft object do you put under your head when sleeping?", "a pillow", ["a sink", "a towel", "a cooker"], "Uxlaganda bosh tagiga qo'yiladigan yostiq — 'a pillow'."),
            ("You dry your hands with a ___ after washing them.", "towel", ["blanket", "mirror", "curtain"], "Qo'lni artadigan sochiq — 'towel'."),
        ],
    },
    {
        "track": "vocabulary", "num": 21, "title": "📚 V21 · Hobbies and Free-time Activities",
        "rule_uz": "So'z boyligi: Bo'sh vaqt mashg'ulotlari — reading books, drawing/painting, taking photos (suratga olish), cooking, listening to music, playing chess/board games, gardening (bog'dorchilik), cycling (velosiped haydash).",
        "questions": [
            ("Complete the hobby phrase: 'I enjoy ___ photos of mountains.'", "taking", ["making", "doing", "playing"], "Suratga olish doim 'take photos' birikmasi bilan keladi."),
            ("What verb goes with 'chess' and 'board games'?", "play", ["do", "make", "go"], "Shaxmat va stol o'yinlari oldidan 'play' ishlatiladi."),
            ("Using paints and brushes to create a picture is called ___.", "painting", ["cycling", "reading", "gardening"], "Bo'yoq va mo'yqalam bilan rasm chizish — 'painting'."),
        ],
    },
    {
        "track": "vocabulary", "num": 22, "title": "📚 V22 · Sports and Games",
        "rule_uz": "So'z boyligi: Sport fe'llari — PLAY (to'pli/jamoaviy o'yinlar: football, tennis, basketball); GO (-ing sportlar: swimming, running, skiing); DO (yakka/jangovar sportlar: karate, judo, yoga, gymnastics).",
        "questions": [
            ("Which verb completes: 'We ___ swimming every Friday'?", "go", ["play", "do", "make"], "'-ing' bilan tugagan sport turlari oldidan 'go' qo'yiladi: go swimming."),
            ("Which verb goes with 'karate' and 'yoga'?", "do", ["play", "go", "take"], "Yakka mashq va jangovar sportlar bilan 'do' ishlatiladi: do karate."),
            ("In which sport do players try to hit a ball over a net with a racket?", "tennis", ["swimming", "cycling", "judo"], "Raketka bilan to'r ustidan to'p uriladigan sport — 'tennis'."),
        ],
    },
    {
        "track": "vocabulary", "num": 23, "title": "📚 V23 · Weather and Seasons",
        "rule_uz": "So'z boyligi: Ob-havo — sunny (quyoshli), cloudy (bulutli), rainy (yomg'irli), windy (shamolli), snowy (qorli), foggy (tumanli), warm/cool/cold/hot/freezing (juda sovuq). Savol: What's the weather like?",
        "questions": [
            ("When it is difficult to see far down the road because of grey mist, it is ___.", "foggy", ["sunny", "windy", "warm"], "Yo'lni ko'rish qiyin bo'lgan tumanli ob-havo — 'foggy'."),
            ("Take an umbrella! Look at those dark clouds — it's going to be ___.", "rainy", ["sunny", "dry", "hot"], "Soyabon olishga undaydigan ob-havo — 'rainy' (yomg'irli)."),
            ("How do you ask about today's weather?", "What's the weather like?", ["How looks the weather?", "What weather is doing?", "Who is weather?"], "Ob-havoni so'rashning tabiiy shakli: 'What's the weather like?'"),
        ],
    },
    {
        "track": "vocabulary", "num": 24, "title": "📚 V24 · Places in Town",
        "rule_uz": "So'z boyligi: Shahar joylari — hospital (kasalxona), pharmacy/chemist's (dorixona), post office (pochta), bank, bakery (novvoyxona), library (kutubxona), bookshop (kitob do'koni), railway station (vokzal), museum.",
        "questions": [
            ("Where do you go if you want to BORROW a book for two weeks without buying it?", "library", ["bookshop", "bakery", "pharmacy"], "Kitobni vaqtincha o'qishga olish joyi — 'library' (kutubxona); sotib olish joyi — 'bookshop'."),
            ("You need some medicine for a cold. Go to the ___.", "pharmacy", ["bakery", "museum", "bank"], "Dori sotib olinadigan joy — 'pharmacy' (dorixona)."),
            ("Fresh bread and croissants are baked every morning at the ___.", "bakery", ["post office", "library", "station"], "Non va pishiriqlar sotiladigan joy — 'bakery'."),
        ],
    },
    {
        "track": "vocabulary", "num": 25, "title": "📚 V25 · Transport and Vehicles",
        "rule_uz": "So'z boyligi: Transport — bus, train, underground/metro, tram (tramvay), plane, boat/ship (kema), taxi, bicycle/bike. Predloglar: BY bus/train/car, lekin ON foot (piyoda)! Get on/off a bus.",
        "questions": [
            ("My office is very close, so I usually go there ___ foot.", "on", ["by", "in", "with"], "'Piyoda' iborasi doim 'on foot' shaklida qo'llanadi."),
            ("Which vehicle travels under the ground inside large cities?", "the underground", ["a tram", "a ferry", "a coach"], "Yer osti poyezdi — 'the underground' (yoki metro/subway)."),
            ("You buy a ticket and wait at the ___ before catching a train.", "platform", ["runway", "garage", "harbour"], "Poyezd kutiladigan joy — 'platform' (perron)."),
        ],
    },
    {
        "track": "vocabulary", "num": 26, "title": "📚 V26 · Shopping and Money",
        "rule_uz": "So'z boyligi: Xarid qilish — customer (xaridor), price (narx), cheap (arzon), expensive (qimmat), discount (chegirma), cash (naqd pul), credit card, receipt (chek), pay for something, try on (kiyib ko'rmoq).",
        "questions": [
            ("What paper does the cashier give you after you pay for your items?", "a receipt", ["a wallet", "a price", "a coin"], "To'lovdan keyin beriladigan xarid cheki — 'a receipt' (p harfi o'qilmaydi!)."),
            ("If a 100-dollar jacket is sold for 70 dollars, there is a 30% ___.", "discount", ["receipt", "cash", "change"], "Narx tushirilishi chegirma — 'discount' deyiladi."),
            ("Excuse me, can I ___ this coat on before buying it?", "try", ["wear", "dress", "pay"], "Do'konda kiyimni o'lchab ko'rish — 'try on'."),
        ],
    },
    {
        "track": "vocabulary", "num": 27, "title": "📚 V27 · Common Verbs and Actions",
        "rule_uz": "So'z boyligi: Asosiy kundalik fe'llar — open/close, give/take, buy/sell, push/pull (itarmoq/tortmoq), sit/stand, listen/hear, look/watch, smile/laugh, wait for (kutmoq), arrive at/in (yetib kelmoq).",
        "questions": [
            ("If a door sign says '___', you move it towards yourself.", "Pull", ["Push", "Drop", "Carry"], "Eshikni o'zingizga qarab tortish — 'Pull'; itarish — 'Push'."),
            ("What is the opposite verb of 'sell'?", "buy", ["give", "send", "borrow"], "'Sotmoq' (sell) fe'lining aksi — 'sotib olmoq' (buy)."),
            ("We have to ___ for the bus at the corner.", "wait", ["look", "listen", "stay"], "Biror narsani kutish 'wait for' fe'li bilan ifodalanadi."),
        ],
    },
    {
        "track": "vocabulary", "num": 28, "title": "📚 V28 · Common Adjectives and Opposites",
        "rule_uz": "So'z boyligi: Sifat juftliklari — big/small, fast/slow, clean/dirty (toza/kir), light/heavy (yengil/og'ir), noisy/quiet (shovqinli/tinch), safe/dangerous, early/late, full/empty (to'la/bo'sh).",
        "questions": [
            ("What is the opposite of 'heavy' (when carrying a suitcase)?", "light", ["dirty", "empty", "quiet"], "Og'ir ('heavy') so'zining aksi — yengil ('light')."),
            ("Please speak softly; this library is a very ___ place.", "quiet", ["noisy", "dangerous", "dirty"], "Shovqinsiz, tinch joy — 'quiet'."),
            ("My glass has no water left in it; it is completely ___.", "empty", ["full", "cheap", "clean"], "Ichida hech narsa qolmagan, bo'sh — 'empty'."),
        ],
    },
    {
        "track": "vocabulary", "num": 29, "title": "📚 V29 · Technology and Electronic Devices",
        "rule_uz": "So'z boyligi: Texnologiya — smartphone, laptop, tablet, screen (ekran), keyboard (klaviatura), headphones (quloqchin), charger (quvvatlagich), Wi-Fi, password (parol), download (yuklab olmoq), turn on/off.",
        "questions": [
            ("My phone battery is at 2%! Do you have a ___?", "charger", ["keyboard", "printer", "mouse"], "Batareyani quvvatlash qurilmasi — 'charger'."),
            ("Use a strong ___ to keep your email account safe.", "password", ["screen", "website", "speaker"], "Akkauntni himoyalovchi maxfiy kalit so'z — 'password'."),
            ("I wear ___ on the bus so I don't disturb other passengers with music.", "headphones", ["cameras", "chargers", "monitors"], "Musiqani yolg'iz tinglash uchun quloqchin — 'headphones'."),
        ],
    },
    {
        "track": "vocabulary", "num": 30, "title": "📚 V30 · Directions and Places",
        "rule_uz": "So'z boyligi: Yo'nalish so'rash — turn left/right (chapga/o'ngga burilmoq), go straight on (to'g'riga yuring), cross the street (ko'chadan o'ting), at the corner (burchakda), traffic lights (svetofor), roundabout (aylanma yo'l).",
        "questions": [
            ("Walk straight ahead and ___ left at the traffic lights.", "turn", ["go", "take", "cross"], "Chapga yoki o'ngga burilish 'turn left / turn right' deyiladi."),
            ("Cars must stop when the ___ turn red.", "traffic lights", ["corners", "maps", "bridges"], "Qizil/yashil chiroqli svetofor — 'traffic lights'."),
            ("Go ___ the street at the zebra crossing.", "across", ["between", "under", "on"], "Ko'chani kesib o'tish 'go across the street' (yoki cross the street) bo'ladi."),
        ],
    },
]
