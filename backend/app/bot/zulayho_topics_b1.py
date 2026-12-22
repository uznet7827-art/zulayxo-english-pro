"""Zulayho Teaches English — B1 Grammar (1-30) & B1 Vocabulary (1-30) curriculum."""
from __future__ import annotations

B1_TOPICS: list[dict] = [
    # ==================== B1 GRAMMAR (1-30) ====================
    {
        "track": "grammar", "num": 1, "title": "📘 G1 · Present Tenses Review",
        "rule_uz": "Qoida: Present Simple (doimiy faktlar, jadval — The train leaves at 6), Present Continuous (hozirgi va o'zgarayotgan jarayon — Prices are rising), Present Perfect (hozirgi natija va tajriba).\nMisol: She has lived here since 2019 and teaches maths.",
        "questions": [
            ("Our flight to Istanbul ___ at 06:15 tomorrow morning according to the schedule.", "departs", ["is departing", "has departed", "depart"], "Rasmiy qatnov jadvallari (timetables) uchun Present Simple ishlatiladi."),
            ("More and more young people ___ coding online nowadays.", "are learning", ["learn", "have learnt", "learnt"], "'nowadays / these days' bilan hozirgi rivojlanayotgan tendensiya -> Present Continuous."),
            ("She ___ in this district for five years and knows everyone.", "has lived", ["lives", "is living", "lived"], "O'tmishda boshlanib hozirgacha davom etayotgan holat -> Present Perfect."),
        ],
    },
    {
        "track": "grammar", "num": 2, "title": "📘 G2 · Past Tenses Review",
        "rule_uz": "Qoida: Past Simple (ketma-ket tugallangan voqealar), Past Continuous (o'sha paytdagi fon jarayoni), Past Perfect (boshqa o'tgan voqeadan OLDIN sodir bo'lgan harakat: had + V3).\nMisol: When we arrived, the lecture had already begun.",
        "questions": [
            ("By the time the ambulance arrived, the driver ___ conscious again.", "had become", ["became", "was becoming", "becomes"], "Boshqa o'tgan harakatdan ('arrived') oldingi natija — Past Perfect."),
            ("While Farrukh was fixing the printer, his phone ___ three times.", "rang", ["was ringing", "had rung", "rings"], "Fon jarayoni ('was fixing') davomida sodir bo'lgan qisqa harakatlar — Past Simple."),
            ("I first met Nilufar while we ___ in Warsaw.", "were studying", ["studied", "had studied", "study"], "Uzoq davom etayotgan fon harakati — Past Continuous."),
        ],
    },
    {
        "track": "grammar", "num": 3, "title": "📘 G3 · Present Perfect vs Present Perfect Continuous",
        "rule_uz": "Qoida: Present Perfect (have/has + V3) — tugallangan NATIJA va soniga urg'u (I've read 3 chapters). Present Perfect Continuous (have/has been + V-ing) — harakatning DAVOMIYLIGI va jarayoniga urg'u (I've been reading all morning).",
        "questions": [
            ("You look out of breath! Have you ___?", "been running", ["run", "running", "ran"], "Yaqindagina to'xtagan jismoniy jarayon izi ko'ringanda Present Perfect Continuous keladi."),
            ("Jamshid has ___ four IELTS mock essays this week.", "written", ["been writing", "wrote", "write"], "Aniq son/natija ('four essays') ko'rsatilganda oddiy Present Perfect ishlatiladi."),
            ("How long have you ___ English with Ms. Zulayho?", "been studying", ["studied", "study", "studying"], "'How long...?' bilan davomiylikka urg'u berganda Present Perfect Continuous tabiiy."),
        ],
    },
    {
        "track": "grammar", "num": 4, "title": "📘 G4 · Present Perfect vs Past Simple",
        "rule_uz": "Qoida: FOR + davomiylik (for 3 years), SINCE + boshlanish nuqtasi (since 2021) — hozirgacha davom etsa Present Perfect. Tugagan davr (in 2021, last month, 5 years ago) — faqat Past Simple!",
        "questions": [
            ("We haven't had a proper team meeting ___ last November.", "since", ["for", "ago", "during"], "Aniq boshlanish nuqtasi ('last November') bilan 'since' qo'llanadi."),
            ("Did you see the eclipse when it ___ in 2023?", "happened", ["has happened", "happens", "had happened"], "Aniq tugagan yil ('in 2023') faqat Past Simple talab qiladi."),
            ("Kamron has worked at that clinic ___ six months.", "for", ["since", "ago", "from"], "Vaqt oralig'i ('six months') oldidan 'for' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 5, "title": "📘 G5 · Past Perfect",
        "rule_uz": "Qoida: Past Perfect (had + V3) o'tmishdagi ikki voqeadan qaysi biri BIRINCHI sodir bo'lganini aniq ko'rsatadi.\nMisol: I couldn't enter the flat because I had forgotten my keys.",
        "questions": [
            ("Sara felt nervous before her speech because she ___ in public before.", "had never spoken", ["never spoke", "has never spoken", "didn't speak"], "O'tgan voqeadan ('felt nervous') oldingi tajriba — Past Perfect."),
            ("After the guests ___ left, we cleaned the dining hall.", "had", ["have", "were", "did"], "'After + S + had + V3' o'tmishda avval tugagan harakatni bildiradi."),
            ("He realized he ___ his wallet at the cafe.", "had left", ["left", "has left", "leaves"], "Payqashidan ('realized') oldin unutib qoldirgani uchun 'had left'."),
        ],
    },
    {
        "track": "grammar", "num": 6, "title": "📘 G6 · Past Perfect vs Past Simple",
        "rule_uz": "Qoida: Ketma-ket bir xil tartibda bo'lgan voqealar uchun Past Simple yetarli (He opened the door and walked in). Vaqt tartibi orqaga sakrasa (chunki bundan oldin...) Past Perfect ishlatiladi.",
        "questions": [
            ("The film ___ when we reached the cinema, so we missed the opening scene.", "had already started", ["already started", "has already started", "was starting"], "Yetib borgunimizcha allaqachon boshlanib bo'lgan -> Past Perfect."),
            ("She unlocked the office, switched on her computer, and ___ her emails.", "checked", ["had checked", "has checked", "was checking"], "Oddiy ketma-ket harakatlar silsilasi Past Simple'da beriladi."),
            ("When Aziz got to the station, the bus had already ___.", "departed", ["depart", "departing", "departs"], "'had + V3' tuzilmasi -> departed."),
        ],
    },
    {
        "track": "grammar", "num": 7, "title": "📘 G7 · Future Forms (Will / Going To / Present Continuous)",
        "rule_uz": "Qoida: WILL (tezkor qaror/va'da/taklif), BE GOING TO (shaxsiy niyat/dalilli bashorat), PRESENT CONTINUOUS (aniq vaqt-joyi kelishilgan uchrashuv).\nMisol: Wait, I'll open it! / I'm meeting Bobur at 5.",
        "questions": [
            ("Look! That cyclist is riding too fast on ice — he ___ fall!", "is going to", ["will", "is", "falls"], "Ko'z oldimizdagi aniq dalil -> 'is going to'."),
            ("I've already booked the room; we ___ a workshop next Tuesday at 2 p.m.", "are holding", ["will hold", "hold", "held"], "Joy band qilingan aniq tadbir — Present Continuous."),
            ("Don't worry about the report, I promise I ___ email it before noon.", "will", ["am going", "have", "did"], "Va'da berishda 'will' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 8, "title": "📘 G8 · Future Continuous",
        "rule_uz": "Qoida: Future Continuous (will be + V-ing) kelajakdagi ma'lum bir lahzada (this time tomorrow, at 9 p.m. tonight) davom etayotgan bo'ladigan harakatni bildiradi.\nMisol: This time next week, I will be lying on the beach.",
        "questions": [
            ("At 10 a.m. tomorrow, the candidates ___ their listening paper.", "will be taking", ["will take", "are take", "took"], "Kelajakdagi aniq soatda davom etadigan jarayon -> 'will be taking'."),
            ("Don't phone me between 7 and 8 tonight; we ___ dinner.", "will be having", ["will have", "had", "are have"], "Belgilangan oraliqda davom etuvchi ish -> Future Continuous."),
            ("In five years' time, millions more people ___ electric vehicles.", "will be driving", ["drive", "drove", "have driven"], "'In five years' time' davomli jarayon taxmini -> 'will be driving'."),
        ],
    },
    {
        "track": "grammar", "num": 9, "title": "📘 G9 · Future Time Clauses (When / As Soon As / Until / Before)",
        "rule_uz": "Qoida: Kelajak ma'nosini bersa ham when, as soon as, until, before, after bog'lovchilaridan KEYIN kelajak zamon (will) EMAS, Present Simple (yoki Present Perfect) ishlatiladi!\nMisol: Call me as soon as you arrive (will arrive emas!).",
        "questions": [
            ("Please text me as soon as your plane ___ in Dubai.", "lands", ["will land", "landed", "is going land"], "'as soon as' ergash gapida kelajak o'rniga Present Simple ('lands') keladi."),
            ("We won't start the presentation until everyone ___ ready.", "is", ["will be", "was", "would be"], "'until' dan keyin 'will be' qo'yilmaydi -> 'is'."),
            ("Lock all windows before you ___ the building.", "leave", ["will leave", "left", "are leave"], "'before' vaqt ergash gapida Present Simple ('leave') ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 10, "title": "📘 G10 · Second Conditional",
        "rule_uz": "Qoida: Second Conditional (2-shartli gap) hozirgi yoki kelajakdagi xayoliy, amalga oshishi qiyin vaziyatni bildiradi: If + Past Simple (be -> were), would + V1.\nMisol: If I had a million dollars, I'd build a library. If I were you...",
        "questions": [
            ("If I ___ you, I would accept that scholarship immediately.", "were", ["am", "would be", "have been"], "Maslahat va xayoliy shartda barcha shaxslar uchun 'If I were you' qo'llanadi."),
            ("What would you buy first if you ___ a huge prize?", "won", ["win", "would win", "had won"], "2-shartli gapning 'If' qismida Past Simple ('won') keladi."),
            ("If we lived closer to the sea, we ___ go swimming every evening.", "would", ["will", "can", "did"], "Xayoliy natija qismi 'would + V1' shaklida bo'ladi."),
        ],
    },
    {
        "track": "grammar", "num": 11, "title": "📘 G11 · Zero, First and Second Conditionals",
        "rule_uz": "Qoida: Farqlash kaliti: 0-tur (har doim fakt: Pres -> Pres), 1-tur (real kelajak: Pres -> will + V1), 2-tur (xayoliy/noreal hozir: Past -> would + V1).\nMisol: If she speaks (real) vs If she spoke Chinese (xayoliy).",
        "questions": [
            ("If metal gets very hot, it ___ (scientific fact).", "expands", ["would expand", "expanded", "will expanded"], "Har doim to'g'ri ilmiy fakt -> Zero Conditional ('expands')."),
            ("If Dilbar catches the 8:00 train, she ___ here by nine.", "will be", ["would be", "was", "is been"], "Real kelajak imkoniyati -> First Conditional ('will be')."),
            ("If humans didn't need sleep, we ___ have eight extra hours daily.", "would", ["will", "shall", "had"], "Noreal gipotetik holat ('didn't need') -> Second Conditional ('would')."),
        ],
    },
    {
        "track": "grammar", "num": 12, "title": "📘 G12 · Third Conditional (Introduction)",
        "rule_uz": "Qoida: Third Conditional o'tmishda bo'lib o'tgan va endi O'ZGARTIRIB BO'LMAYDIGAN pushaymon yoki xayoliy natijani bildiradi: If + had + V3, would have + V3.\nMisol: If I had studied harder, I would have passed.",
        "questions": [
            ("If you had set an alarm, you ___ overslept this morning!", "wouldn't have", ["wouldn't", "won't have", "didn't"], "3-shartli gap natijasi: would/wouldn't + have + V3."),
            ("We would have caught the ferry if we ___ left home ten minutes earlier.", "had", ["would have", "have", "were"], "3-shartli gapning 'If' qismida 'had + V3' keladi."),
            ("If Madina ___ me about the deadline, I wouldn't have submitted it late.", "had told", ["told", "would tell", "tells"], "O'tmishdagi noreal shart — 'had told'."),
        ],
    },
    {
        "track": "grammar", "num": 13, "title": "📘 G13 · Wish + Past Simple",
        "rule_uz": "Qoida: Hozirgi holatdan norozilik yoki o'zgartirish istagi ('Qaniydi hozir ... bo'lsam'): I wish / If only + Past Simple (be -> were!).\nMisol: I wish I spoke five languages. I wish it weren't raining.",
        "questions": [
            ("It's raining heavily! I wish I ___ an umbrella with me.", "had", ["have", "will have", "would have"], "Hozirga nisbatan afsus/istak: I wish + Past Simple ('had')."),
            ("I wish I ___ taller so I could reach that top shelf.", "were", ["am", "be", "will be"], "'I wish' dan keyin 'to be' fe'li 'were' (yoki was) shaklini oladi."),
            ("Zulayho wishes her students ___ so worried about grammar mistakes.", "weren't", ["aren't", "won't be", "don't be"], "Hozirgi vaziyatning aksini istash -> 'weren't'."),
        ],
    },
    {
        "track": "grammar", "num": 14, "title": "📘 G14 · Passive Voice (Present and Past Simple)",
        "rule_uz": "Qoida: Present Simple Passive: am/is/are + V3. Past Simple Passive: was/were + V3. Harakatni kim bajarganini aytish uchun 'by', qurol/vositani aytish uchun 'with' ishlatiladi.\nMisol: Registan was built centuries ago.",
        "questions": [
            ("The Silk Road cities ___ visited by thousands of merchants long ago.", "were", ["was", "are", "did"], "O'tgan zamon ko'plik ('cities') majhul nisbat -> 'were visited'."),
            ("This ancient manuscript ___ discovered in a library in Bukhara.", "was", ["were", "is been", "has"], "Birlik ot ('manuscript') o'tgan zamon majhul nisbati -> 'was discovered'."),
            ("English ___ taught as a core subject in our school.", "is", ["does", "are", "has"], "Hozirgi zamon birlik majhul nisbat -> 'is taught'."),
        ],
    },
    {
        "track": "grammar", "num": 15, "title": "📘 G15 · Passive Voice (Present Perfect and Future)",
        "rule_uz": "Qoida: Present Perfect Passive: have/has + BEEN + V3 (All tickets have been sold). Future Passive: will + BE + V3 (Results will be announced tomorrow).",
        "questions": [
            ("Great news! All the new classroom tablets ___ already been delivered.", "have", ["are", "were", "has"], "'tablets' ko'plik -> 'have already been delivered'."),
            ("The final exam results will ___ published on the portal next Monday.", "be", ["been", "being", "is"], "Kelajak majhul nisbati: will + be + V3."),
            ("Has the bridge ___ repaired yet?", "been", ["be", "being", "was"], "Present Perfect Passive so'rog'ida 'has + subject + been + V3' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 16, "title": "📘 G16 · Reported Speech (Statements)",
        "rule_uz": "Qoida: Bilvosita nutqda bosh fe'l o'tgan zamonda (said/told) bo'lsa, zamon bir qadam orqaga suriladi: Present Simple -> Past Simple; will -> would; can -> could. 'Tell' dan keyin odam shart (told me), 'say' dan keyin 'to me'.",
        "questions": [
            ("Direct: 'I am tired.' -> Reported: She said that she ___ tired.", "was", ["is", "were", "will be"], "Bosh fe'l ('said') o'tgan zamonda bo'lgani uchun 'am' -> 'was' ga o'zgaradi."),
            ("Sarvar ___ me that he would join our speaking club.", "told", ["said", "spoke", "talked"], "O'zidan keyin to'g'ridan-to'g'ri to'ldiruvchi ('me') oluvchi fe'l — 'told'."),
            ("Direct: 'We will finish tomorrow.' -> He said they ___ finish the next day.", "would", ["will", "can", "shall"], "Bilvosita nutqda 'will' -> 'would' ga almashadi."),
        ],
    },
    {
        "track": "grammar", "num": 17, "title": "📘 G17 · Reported Speech (Questions and Commands)",
        "rule_uz": "Qoida: Bilvosita so'roqda so'z tartibi DARAK gapga o'tadi (do/does/did tushib qoladi!): He asked where I lived (where did I live EMAS!). Ha/yo'q so'roqda 'if/whether'. Buyruqda: asked/told + obj + (not) to + V1.",
        "questions": [
            ("The teacher asked me where ___.", "I lived", ["did I live", "do I live", "lived I"], "Bilvosita so'roqda darak gap tartibi (ega + fe'l) saqlanadi: where I lived."),
            ("She asked us ___ our phones off during the test.", "to switch", ["switch", "switching", "switched"], "Iltimos/buyruqni yetkazishda 'ask/tell someone to + V1' ishlatiladi."),
            ("He asked me ___ I had finished the homework.", "whether", ["that", "what", "which"], "Ha/yo'q so'rog'i bilvosita nutqqa 'if' yoki 'whether' bilan ulanadi."),
        ],
    },
    {
        "track": "grammar", "num": 18, "title": "📘 G18 · Relative Clauses (Defining and Non-defining)",
        "rule_uz": "Qoida: Defining (aniqlovchi — vergulsiz, 'that' mumkin). Non-defining (izohlovchi — IKKI TOMONDAN VERGUL bilan ajratiladi, 'THAT' ISHLATILMAYDI!).\nMisol: My sister, who lives in Seoul, is a designer.",
        "questions": [
            ("Samarkand, ___ is famous for Registan Square, attracts tourists worldwide.", "which", ["that", "what", "where"], "Vergul bilan ajratilgan Non-defining clause da narsa/joy uchun 'that' EMAS, faqat 'which' ishlatiladi!"),
            ("Do you know the student ___ essay won the national contest?", "whose", ["who", "whom", "which"], "Egalik ('uning essesi') ma'nosida 'whose' nisbiy olmoshi keladi."),
            ("Here is the exact reason ___ I chose this course.", "why", ["which", "what", "who"], "'reason' so'zidan keyin sabab uchun 'why' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 19, "title": "📘 G19 · Modal Verbs of Deduction (Must / Might / Can't)",
        "rule_uz": "Qoida: Hozirgi xulosa darajalari: MUST BE = 95% aminman ('albatta shunday'). MIGHT / COULD BE = balki (50%). CAN'T BE = bo'lishi mumkin emas! ('mustn't be' EMAS!).\nMisol: The lights are off — they can't be at home.",
        "questions": [
            ("He has been driving for twelve hours without rest; he ___ be exhausted!", "must", ["can't", "might not", "should"], "Mantiqiy 95% ishonchli xulosa — 'must be'."),
            ("That ___ be Laylo's car — she sold it last month!", "can't", ["mustn't", "shouldn't", "mayn't"], "'Bo'lishi mumkin emas' ma'nosida mantiqiy inkor 'can't' bo'ladi ('mustn't' emas!)."),
            ("Don't throw that key away; it ___ belong to the back gate.", "might", ["can't", "mustn't", "ought"], "Ehtimoliy taxmin — 'might'."),
        ],
    },
    {
        "track": "grammar", "num": 20, "title": "📘 G20 · Modal Verbs of Obligation and Advice",
        "rule_uz": "Qoida: Ought to = should (maslahat/burch). Had better + V1 ('... qilganingiz ma'qul, bo'lmasa oqibati yomon'). Needn't = don't need to (shart emas).\nMisol: You'd better hurry or you'll miss the flight.",
        "questions": [
            ("You ___ better back up your files before updating the system.", "had", ["would", "should", "must"], "Ogohlantiruvchi kuchli maslahat tuzilmasi: had better + V1."),
            ("Everyone ought ___ check their answers carefully before submitting.", "to", ["for", "at", "that"], "'ought' modal fe'li 'to' yuklamasi bilan keladi: ought to."),
            ("You needn't ___ so much food; only three guests are coming.", "cook", ["to cook", "cooking", "cooked"], "'needn't' dan keyin fe'l 'to' siz (bare infinitive) keladi."),
        ],
    },
    {
        "track": "grammar", "num": 21, "title": "📘 G21 · Modal Verbs in the Past (Should Have / Could Have)",
        "rule_uz": "Qoida: SHOULD HAVE + V3 = '... qilishing kerak edi, lekin qilmading' (tanqid/afsus). COULD HAVE + V3 = '... qilish imkoning bor edi, lekin qilmading'.\nMisol: You should have told me earlier!",
        "questions": [
            ("Look at this traffic jam — we ___ taken the metro instead!", "should have", ["should", "must", "had to"], "O'tmishdagi xato uchun afsus: 'should have + V3'."),
            ("Why didn't you ask me? I ___ helped you carry those boxes.", "could have", ["can have", "should", "must"], "O'tmishda bajarish mumkin bo'lgan imkoniyat — 'could have + V3'."),
            ("You shouldn't ___ spoken so rudely to the customer yesterday.", "have", ["had", "be", "to have"], "'shouldn't have + V3' o'tmishdagi noto'g'ri ishni tanqid qiladi."),
        ],
    },
    {
        "track": "grammar", "num": 22, "title": "📘 G22 · Gerunds and Infinitives (Advanced Patterns)",
        "rule_uz": "Qoida: Stop/Remember/Forget ma'nosiga ko'ra o'zgaradi! STOP + V-ing = odatni tashlamoq (stopped smoking). STOP + to V1 = biror ish uchun to'xtamoq (stopped to rest). REMEMBER + to V1 = unutmaslik (esdan chiqarmaslik).",
        "questions": [
            ("Don't forget ___ the lights before leaving the classroom!", "to turn off", ["turning off", "turn off", "turned off"], "Kelajakdagi vazifani esdan chiqarmaslik: forget/remember + to V1."),
            ("On our drive home, we stopped ___ some fresh fruit by the road.", "to buy", ["buying", "buy", "bought"], "'biror maqsadda to'xtamoq' -> stop + to buy."),
            ("I'll never forget ___ Registan Square for the first time at sunset.", "seeing", ["to see", "see", "saw"], "O'tmishdagi yorqin xotirani eslash — remember/forget + V-ing."),
        ],
    },
    {
        "track": "grammar", "num": 23, "title": "📘 G23 · Used To / Would (Past Habits)",
        "rule_uz": "Qoida: USED TO + V1 — o'tmishdagi odatlar VA holatlar (I used to live in Nukus; I used to have long hair). WOULD + V1 — faqat o'tmishdagi takroriy HARAKATLAR (holat fe'llari live/have/be bilan ISHLATILMAYDI!).",
        "questions": [
            ("There ___ be an old cinema on this street, but now it's a park.", "used to", ["would", "use to", "was used"], "O'tmishdagi holat/mavjudlik ('be') uchun faqat 'used to' ishlatiladi, 'would' emas!"),
            ("Did your family ___ celebrate Navruz in the village when you were young?", "use to", ["used to", "would", "using to"], "'Did' so'roq va inkorida '-d' tushib qoladi: Did ... use to?"),
            ("Every summer our grandfather ___ tell us folk stories under the walnut tree.", "would", ["used", "use to", "was"], "O'tmishdagi takroriy harakat ('tell') uchun 'would' (yoki used to) to'g'ri keladi."),
        ],
    },
    {
        "track": "grammar", "num": 24, "title": "📘 G24 · Be Used To / Get Used To",
        "rule_uz": "Qoida: BE USED TO + V-ing / Noun = '...ga o'rganib qolgan bo'lmoq (odatiga kirgan)'. GET USED TO + V-ing / Noun = '...ga ko'nikmoq, o'rgana boshlamoq'. DIQQAT: bu yerda 'to' predlog, shuning uchun keyin V-ing keladi!",
        "questions": [
            ("At first waking up at 5 a.m. was tough, but I'm getting used to ___ it now.", "doing", ["do", "did", "done"], "'get used to' dan keyin fe'l '-ing' (gerundiy) shaklida keladi."),
            ("Living in a big city feels noisy unless you ___ used to the traffic.", "are", ["do", "have", "were been"], "Holat sifatida ko'nikkanlik: 'be used to' -> are used to."),
            ("It took two months for her to get used to ___ on the left side in the UK.", "driving", ["drive", "drove", "be drive"], "'get used to + V-ing' qoidasi: driving."),
        ],
    },
    {
        "track": "grammar", "num": 25, "title": "📘 G25 · Causative Have (Introduction)",
        "rule_uz": "Qoida: Have/Get + something + V3 — biror ishni o'zingiz emas, MUTAXASSISGA (sartarosh, usta, shifokor) qildirishingizni bildiradi.\nMisol: I had my hair cut yesterday (sochimni oldirdim).",
        "questions": [
            ("Azamat is having his car ___ at the garage today.", "repaired", ["repair", "repairing", "to repair"], "Kauzativ tuzilma: have + object ('his car') + V3 ('repaired')."),
            ("Where did you ___ your suit cleaned?", "have", ["make", "do", "take"], "Xizmat buyurtma qilish: 'have/get + object + V3'."),
            ("We need to get our air conditioner ___ before July.", "checked", ["check", "checking", "to check"], "'get + something + V3' -> checked."),
        ],
    },
    {
        "track": "grammar", "num": 26, "title": "📘 G26 · Question Tags",
        "rule_uz": "Qoida: Murakkab Question Tags: Let's go -> shall we? Buyruq (Open the door) -> will you? Everyone/Someone -> they! Nobody/Nothing -> tasdiq dum (Nothing is wrong, is it?).",
        "questions": [
            ("Let's review Unit 10 together before the quiz, ___?", "shall we", ["will we", "aren't we", "don't we"], "'Let's...' taklifi bilan doim 'shall we?' dumi ishlatiladi."),
            ("Nobody called for me this morning, ___?", "did they", ["didn't they", "did he", "was it"], "'Nobody' inkor ma'noli va ko'plik olmoshiga ('they') ega -> 'did they?'."),
            ("Everyone enjoyed the graduation ceremony, ___?", "didn't they", ["didn't he", "did they", "wasn't it"], "'Everyone/Everybody' uchun dumi 'they' bilan keladi: didn't they?"),
        ],
    },
    {
        "track": "grammar", "num": 27, "title": "📘 G27 · Indirect Questions",
        "rule_uz": "Qoida: Muloyim bilvosita savollar ('Could you tell me...', 'Do you know...', 'I'd like to know...') dan keyin oddiy darak gap tartibi (Ega + Fe'l) keladi va 'do/does/did' qo'yilmaydi!\nMisol: Do you know where the station is?",
        "questions": [
            ("Could you tell me what time ___?", "the museum opens", ["does the museum open", "opens the museum", "is the museum open"], "Bilvosita savol ichida darak gap tartibi keladi: what time the museum opens."),
            ("Do you happen to know ___ there is a pharmacy nearby?", "whether", ["that", "what", "which"], "Ha/yo'q bilvosita savollar 'if' yoki 'whether' bilan bog'lanadi."),
            ("I'd love to know how much ___.", "this course costs", ["does this course cost", "costs this course", "is costing this course"], "'I'd love to know + Ega + Fe'l' -> this course costs."),
        ],
    },
    {
        "track": "grammar", "num": 28, "title": "📘 G28 · Comparatives and Superlatives (Advanced Structures)",
        "rule_uz": "Qoida: Kuchaytirgichlar: much / far / a lot + comparative (much faster), a bit / slightly + comparative (biroz tezroq). Juft qiyos: 'The + comparative..., the + comparative...' (The more you read, the smarter you get).",
        "questions": [
            ("The earlier we leave tomorrow, ___ traffic we'll encounter.", "the less", ["the least", "lesser", "fewer"], "'The + comparative ..., the + comparative ...' ('traffic' sanalmaydi -> 'the less')."),
            ("This new method is ___ more efficient than the old system.", "far", ["very", "too", "many"], "'more efficient' qiyosiy darajasini 'very' emas, 'far / much / a lot' kuchaytiradi."),
            ("The more you practice speaking, the ___ confident you become.", "more", ["most", "much", "many"], "'The more ..., the more confident ...' mutanosib o'zgarish tuzilmasi."),
        ],
    },
    {
        "track": "grammar", "num": 29, "title": "📘 G29 · Linking Words and Discourse Markers",
        "rule_uz": "Qoida: Qarama-qarshilik: Although / Even though + Gap (Ega+Fe'l) vs Despite / In spite of + Ot / V-ing! Maqsad: In order to / So as to + V1 vs So that + Gap.\nMisol: Although it rained, we went out = Despite the rain, we went out.",
        "questions": [
            ("___ the heavy snow, all morning flights left on time.", "Despite", ["Although", "Even though", "Whereas"], "Otdan ('the heavy snow') oldin faqat 'Despite' / 'In spite of' qo'llanadi."),
            ("___ she felt nervous, Nigora delivered a brilliant speech.", "Although", ["Despite", "In spite of", "Because of"], "To'liq gap ('she felt nervous') oldidan 'Although' keladi."),
            ("He took detailed notes ___ he could revise easily before the test.", "so that", ["in order to", "despite", "due to"], "O'zidan keyin Ega+Fe'l ('he could...') oluvchi maqsad bog'lovchisi — 'so that'."),
        ],
    },
    {
        "track": "grammar", "num": 30, "title": "📘 G30 · Articles and Determiners (Advanced Review)",
        "rule_uz": "Qoida: EACH vs EVERY (each — yakka 2+ dan har biri; every — 3+ umumiy guruh). BOTH (ikkalasi, ko'plik), NEITHER / EITHER (birlik fe'l: Neither answer is right). THE + sifat = butun guruh (the rich, the elderly).",
        "questions": [
            ("Neither of the two proposals ___ approved by the board.", "was", ["were", "are", "have"], "'Neither of...' rasmiy ingliz tilida birlik fe'l ('was') oladi."),
            ("Both candidates ___ qualified for the scholarship.", "are", ["is", "was", "has"], "'Both + ko'plik ot' doim ko'plik fe'l ('are') bilan keladi."),
            ("Public transport should be made more accessible for ___ elderly.", "the", ["an", "a", "those"], "'the + sifat' butun toifa odamlarni (keksalar) ko'plikda bildiradi."),
        ],
    },

    # ==================== B1 VOCABULARY (1-30) ====================
    {
        "track": "vocabulary", "num": 1, "title": "📚 V1 · Personality Traits and Human Behaviour",
        "rule_uz": "So'z boyligi: Xulq-atvor — ambitious (shuhratparast/intiluvchan), considerate (boshqalarni o'ylaydigan), extrovert/introvert, stubborn (qaysar), sympathetic (hamdard), sensible (mulohazali) vs sensitive (ta'sirchan).",
        "questions": [
            ("A ___ person thinks carefully and makes practical, wise decisions.", "sensible", ["sensitive", "stubborn", "careless"], "'Sensible' — aql-idrokli, mulohazali; 'sensitive' — nozik/ta'sirchan."),
            ("It was very ___ of him to give up his seat to the elderly woman.", "considerate", ["selfish", "ambitious", "stubborn"], "O'zgalar qulayligini o'ylaydigan inson — 'considerate'."),
            ("Someone who easily gets hurt by criticism is emotionally ___.", "sensitive", ["sensible", "reliable", "arrogant"], "Ko'ngli nozik, tez ta'sirlanadigan — 'sensitive'."),
        ],
    },
    {
        "track": "vocabulary", "num": 2, "title": "📚 V2 · Emotions, Feelings and Mental States",
        "rule_uz": "So'z boyligi: Ruhiy holatlar — anxious (xavotirli), frustrated (asabiylashgan/noiloj), thrilled (juda xursand), overwhelmed (bosim ostida qolgan), grateful (minnatdor), stunned (hayratdan qotgan).",
        "questions": [
            ("Before speaking in front of 200 people, many learners feel ___.", "anxious", ["thrilled", "grateful", "delighted"], "Hayajon va xavotir aralash his — 'anxious'."),
            ("She felt completely ___ by the amount of homework due the next day.", "overwhelmed", ["cheerful", "relieved", "confident"], "Vazifalar ko'pligidan bosim ostida qolish — 'overwhelmed'."),
            ("We are deeply ___ to everyone who supported our charity project.", "grateful", ["frustrated", "envious", "anxious"], "Samimiy minnatdor bo'lish — 'grateful'."),
        ],
    },
    {
        "track": "vocabulary", "num": 3, "title": "📚 V3 · Relationships and Social Interaction",
        "rule_uz": "So'z boyligi: Ijtimoiy aloqalar — acquaintance (tanish), bond (rishta), compromise (murosa), look up to (hurmat qilmoq), put up with (chidamoq), drift apart (uzoqlashib ketmoq), mutual trust.",
        "questions": [
            ("I don't know Davron well — he's just an ___ from my university.", "acquaintance", ["ancestor", "opponent", "employer"], "Yaqin do'st emas, shunchaki tanish — 'acquaintance'."),
            ("Good teamwork requires both sides to reach a ___ when they disagree.", "compromise", ["conflict", "rivalry", "complaint"], "Ikki tomon rozi bo'ladigan o'rta yechim / murosa — 'compromise'."),
            ("Younger learners often look ___ to confident mentors.", "up", ["down", "away", "off"], "Kimnidir hurmat qilish va o'rnak olish — 'look up to'."),
        ],
    },
    {
        "track": "vocabulary", "num": 4, "title": "📚 V4 · Education Systems and Academic Life",
        "rule_uz": "So'z boyligi: Akademik hayot — curriculum (o'quv dasturi), scholarship (stipendiya), deadline (oxirgi muddat), assignment (topshiriq), compulsory (majburiy), fluent (ravon), attend, graduate.",
        "questions": [
            ("Mathematics and English are ___ subjects; every student must take them.", "compulsory", ["optional", "voluntary", "rare"], "Barcha uchun majburiy fanlar — 'compulsory'."),
            ("She won a full ___ to study computer science in Germany.", "scholarship", ["tuition", "assignment", "timetable"], "Ta'lim granti / stipendiya — 'scholarship'."),
            ("Remember that the ___ for submitting your essay is Friday at 5 p.m.", "deadline", ["curriculum", "semester", "lecture"], "Topshirishning oxirgi muddati — 'deadline'."),
        ],
    },
    {
        "track": "vocabulary", "num": 5, "title": "📚 V5 · Career Development and Professional Skills",
        "rule_uz": "So'z boyligi: Kasbiy o'sish — promotion (lavozim ko'tarilishi), qualification (malaka), CV/résumé, leadership (yetakchilik), negotiate (muzokara qilmoq), deadline, intern (amaliyotchi), redundant (qisqartirishga tushgan).",
        "questions": [
            ("After leading two major projects, Dilshod got a ___ to Senior Manager.", "promotion", ["redundancy", "resignation", "retirement"], "Yuqori lavozimga ko'tarilish — 'promotion'."),
            ("Strong communication and time-management ___ are valued by all employers.", "skills", ["salaries", "interviews", "vacancies"], "Kasbiy ko'nikmalar — 'skills'."),
            ("During the summer, she worked as an unpaid ___ to gain experience.", "intern", ["director", "client", "consultant"], "Tajriba orttirayotgan amaliyotchi — 'intern'."),
        ],
    },
    {
        "track": "vocabulary", "num": 6, "title": "📚 V6 · Workplaces and Employment",
        "rule_uz": "So'z boyligi: Ish muhiti — vacancy (bo'sh ish o'rni), flexible hours (moslashuvchan jadval), work remotely (masofadan ishlamoq), shift (smena), colleague, resign (ishdan bo'shamoq), workload (ish hajmi).",
        "questions": [
            ("Many software developers prefer to work ___ from home twice a week.", "remotely", ["strictly", "physically", "loudly"], "Masofadan ishlash — 'work remotely'."),
            ("The hospital advertises a new ___ for an experienced paediatrician.", "vacancy", ["salary", "pension", "overtime"], "Bo'sh ish o'rni e'loni — 'vacancy'."),
            ("Factory workers often rotate between morning and night ___.", "shifts", ["careers", "budgets", "degrees"], "Ish smenalari — 'shifts'."),
        ],
    },
    {
        "track": "vocabulary", "num": 7, "title": "📚 V7 · Technology and Artificial Intelligence",
        "rule_uz": "So'z boyligi: Texnologiya va AI — artificial intelligence, automation (avtomatlashtirish), algorithm, breakthrough (kashfiyot/burilish), gadget, upgrade (yangilamoq), user-friendly, cybersecurity.",
        "questions": [
            ("Medical researchers celebrated a major ___ in early disease detection.", "breakthrough", ["glitch", "virus", "outage"], "Ilm-fandagi katta yutuq/kashfiyot — 'breakthrough'."),
            ("This app is very ___, so even beginners can use it effortlessly.", "user-friendly", ["outdated", "complicated", "fragile"], "Foydalanuvchiga qulay va tushunarli — 'user-friendly'."),
            ("Factories use ___ to perform repetitive tasks faster with robots.", "automation", ["handwriting", "decoration", "persuasion"], "Ishlarni texnika yordamida avtomatlashtirish — 'automation'."),
        ],
    },
    {
        "track": "vocabulary", "num": 8, "title": "📚 V8 · Social Media and Digital Communication",
        "rule_uz": "So'z boyligi: Raqamli muloqot — go viral (tez tarqalmoq), influencer, misinformation (yolg'on axborot), notification (bildirishnoma), scroll (sahifani surish), subscribe, digital footprint (raqamli iz).",
        "questions": [
            ("Her 60-second grammar video went ___ and reached a million views overnight.", "viral", ["offline", "silent", "private"], "Internetda yashin tezligida tarqalish — 'go viral'."),
            ("Always fact-check dramatic headlines to avoid spreading ___.", "misinformation", ["notifications", "subscriptions", "profiles"], "Tekshirilmagan yolg'on ma'lumot — 'misinformation'."),
            ("Turn off unnecessary app ___ while studying so you stay focused.", "notifications", ["influencers", "comments", "followers"], "Ekranga chiqib chalg'ituvchi bildirishnomalar — 'notifications'."),
        ],
    },
    {
        "track": "vocabulary", "num": 9, "title": "📚 V9 · Environment and Climate Change",
        "rule_uz": "So'z boyligi: Ekologiya — global warming, greenhouse gases (issiqxona gazlari), renewable energy (qayta tiklanadigan energiya: solar/wind), deforestation (o'rmonlarni kesish), carbon footprint, extinct (yo'qolib ketgan).",
        "questions": [
            ("Solar and wind power are the cleanest forms of ___ energy.", "renewable", ["fossil", "nuclear", "exhausted"], "Tugamaydigan va qayta tiklanadigan energiya — 'renewable energy'."),
            ("Cutting down vast tropical rainforests is known as ___.", "deforestation", ["recycling", "conservation", "irrigation"], "O'rmonlarni ommaviy kesish — 'deforestation'."),
            ("Protecting habitats prevents rare species from becoming ___.", "extinct", ["renewable", "common", "solar"], "Butunlay qirilib/yo'qolib ketish — 'become extinct'."),
        ],
    },
    {
        "track": "vocabulary", "num": 10, "title": "📚 V10 · Global Issues and Social Problems",
        "rule_uz": "So'z boyligi: Global muammolar — poverty (qashshoqlik), homelessness (uysizlik), inequality (tengsizlik), charity (xayriya), volunteer (ko'ngilli), famine (ocharchilik), clean water access, donate.",
        "questions": [
            ("Hundreds of students worked as ___ to plant trees around the city.", "volunteers", ["donors", "investors", "clients"], "Beg'araz yordam beruvchi ko'ngillilar — 'volunteers'."),
            ("Expanding quality education is one of the best ways to reduce ___.", "poverty", ["charity", "equality", "prosperity"], "Qashshoqlikni kamaytirish — 'reduce poverty'."),
            ("She decided to ___ ten percent of her salary to a local orphanage.", "donate", ["waste", "borrow", "consume"], "Xayriyaga pul ajratish — 'donate'."),
        ],
    },
    {
        "track": "vocabulary", "num": 11, "title": "📚 V11 · Health, Medicine and Well-being",
        "rule_uz": "So'z boyligi: Tibbiyot — immune system (immunitet), symptom (alomat), treatment (davolash), vaccine (vaksina), prevent (oldini olmoq), nutrition (ovqatlanish), mental health (ruhiy salomatlik).",
        "questions": [
            ("Washing hands regularly helps ___ the spread of seasonal viruses.", "prevent", ["spread", "cause", "ignore"], "Kasallik tarqalishining oldini olish — 'prevent'."),
            ("Fever and fatigue are common ___ of influenza.", "symptoms", ["treatments", "vaccines", "remedies"], "Kasallik belgilari/alomatlari — 'symptoms'."),
            ("Regular exercise strengthens both physical fitness and ___ well-being.", "mental", ["artificial", "financial", "urban"], "Ruhiy salomatlik — 'mental well-being'."),
        ],
    },
    {
        "track": "vocabulary", "num": 12, "title": "📚 V12 · Lifestyle and Personal Development",
        "rule_uz": "So'z boyligi: Shaxsiy rivojlanish — self-discipline (o'zini intizomga solish), productivity (unumdorlik), procrastinate (ishni keyinga surmoq), set goals (maqsad qo'ymoq), mindset (fikrlash tarzi), habit (odat).",
        "questions": [
            ("Stopping yourself from scrolling social media when you should study requires ___.", "self-discipline", ["procrastination", "laziness", "luxury"], "O'zini boshqara olish intizomi — 'self-discipline'."),
            ("If you keep ___ and leaving tasks until the last night, stress increases.", "procrastinating", ["succeeding", "achieving", "balancing"], "Ishlarni keyinga surib yurish — 'procrastinate'."),
            ("Adopting a growth ___ helps learners view mistakes as lessons.", "mindset", ["salary", "symptom", "schedule"], "Rivojlanishga yo'naltirilgan tafakkur tarzi — 'growth mindset'."),
        ],
    },
    {
        "track": "vocabulary", "num": 13, "title": "📚 V13 · Travel Experiences and Tourism",
        "rule_uz": "So'z boyligi: Turizm — destination (manzil), itinerary (sayohat rejasi), accommodation (turar joy), breathtaking (hayratlanarli), local cuisine (mahalliy taomlar), eco-tourism, broaden your horizons.",
        "questions": [
            ("Our detailed ___ lists every museum, hotel, and train time for the trip.", "itinerary", ["luggage", "visa", "souvenir"], "Sayohatning bosqichma-bosqich kunlik rejasi — 'itinerary'."),
            ("The view of the Chimgan peaks at sunrise was truly ___!", "breathtaking", ["exhausting", "crowded", "delayed"], "Ko'zni quvontiradigan hayratlanarli manzara — 'breathtaking'."),
            ("Travelling to new countries helps young people ___ their horizons.", "broaden", ["narrow", "shorten", "close"], "Dunyoqarashni kengaytirish iborasi — 'broaden your horizons'."),
        ],
    },
    {
        "track": "vocabulary", "num": 14, "title": "📚 V14 · Culture, Traditions and Customs",
        "rule_uz": "So'z boyligi: Madaniyat — heritage (meros), hospitality (mehmondo'stlik), preserve (asrab-avaylamoq), generation (avlod), custom (urf-odat), diverse (turli-tuman), pass down (avloddan-avlodga o'tkazmoq).",
        "questions": [
            ("Uzbek ___ is famous: guests are always welcomed with warm tea and palov.", "hospitality", ["pollution", "protest", "architecture"], "Mehmondo'stlik madaniyati — 'hospitality'."),
            ("Ancient crafts and folk songs are passed ___ from one generation to the next.", "down", ["out", "off", "away"], "An'analarni avlodlarga meros qoldirish — 'pass down'."),
            ("Museums play a vital role in ___ a nation's cultural heritage.", "preserving", ["destroying", "ignoring", "replacing"], "Madaniy merosni asrab-avaylash — 'preserving'."),
        ],
    },
    {
        "track": "vocabulary", "num": 15, "title": "📚 V15 · Crime, Law and Justice",
        "rule_uz": "So'z boyligi: Qonun va adolat — commit a crime, arrest (hibsga olmoq), suspect (gumondor), trial (sud jarayoni), judge (sudya), jury, evidence (dalil), sentence (hukm), innocent / guilty (aybsiz / aybdor).",
        "questions": [
            ("Without clear ___, the court cannot prove the suspect's guilt.", "evidence", ["verdict", "theft", "crime"], "Sudda aybni isbotlovchi dalil — 'evidence'."),
            ("The police ___ the suspect shortly after reviewing CCTV footage.", "arrested", ["judged", "punished", "witnessed"], "Politsiya tomonidan qo'lga olish — 'arrested'."),
            ("Because he was in another city at the time, the court declared him ___.", "innocent", ["guilty", "criminal", "illegal"], "Aybsiz deb topilgan — 'innocent'."),
        ],
    },
    {
        "track": "vocabulary", "num": 16, "title": "📚 V16 · Media, Advertising and Marketing",
        "rule_uz": "So'z boyligi: Media va marketing — target audience (maqsadli auditoriya), brand loyalty, slogan (shior), promote (targ'ib qilmoq), biased (xolis bo'lmagan), headline (sarlavha), commercial (reklama roligi).",
        "questions": [
            ("Before launching a campaign, marketers identify their ___ audience.", "target", ["casual", "innocent", "crowded"], "Mahsulot mo'ljallangan asosiy mijozlar guruhi — 'target audience'."),
            ("A catchy short phrase used to sell a brand, like 'Just Do It', is a ___.", "slogan", ["headline", "brochure", "receipt"], "Brendning esda qolarli shiori — 'slogan'."),
            ("Quality journalism must remain objective rather than ___ toward one side.", "biased", ["viral", "fluent", "broad"], "Bir tomonlama tarafkashlik qiluvchi — 'biased'."),
        ],
    },
    {
        "track": "vocabulary", "num": 17, "title": "📚 V17 · Money, Finance and Economy",
        "rule_uz": "So'z boyligi: Moliya — budget (byudjet), inflation (inflyatsiya), invest (sarmoya kiritmoq), interest rate (foiz stavkasi), debt (qarz), income (daromad), expense (xarajat), currency (valyuta).",
        "questions": [
            ("When ___ rises rapidly, the same amount of money buys fewer goods.", "inflation", ["income", "investment", "profit"], "Narxlarning umumiy oshib borishi — 'inflation'."),
            ("Tracking monthly ___ like rent and groceries helps you save better.", "expenses", ["incomes", "salaries", "profits"], "Oylik sarf-xarajatlar — 'expenses'."),
            ("Many entrepreneurs ___ their profits back into growing their company.", "invest", ["borrow", "owe", "waste"], "Foydani qayta sarmoya qilish — 'invest'."),
        ],
    },
    {
        "track": "vocabulary", "num": 18, "title": "📚 V18 · Science and Scientific Discoveries",
        "rule_uz": "So'z boyligi: Fan — conduct an experiment (tajriba o'tkazmoq), hypothesis (faraz), observe (kuzatmoq), data/results, prove (isbotlamoq), researcher (tadqiqotchi), laboratory, advance (taraqqiyot).",
        "questions": [
            ("Scientists ___ several experiments to test whether their theory worked.", "conducted", ["invented", "discovered", "observed"], "Tajriba o'tkazish kollokatsiyasi: 'conduct/carry out an experiment'."),
            ("Before starting the test, every scientist forms a ___ to be tested.", "hypothesis", ["discovery", "symptom", "diagram"], "Ilmiy faraz — 'hypothesis'."),
            ("Alexander Fleming ___ penicillin by chance in 1928.", "discovered", ["invented", "manufactured", "designed"], "Tabiatda bor narsani topish — 'discover' (yangi qurilma yaratish esa 'invent')."),
        ],
    },
    {
        "track": "vocabulary", "num": 19, "title": "📚 V19 · Arts, Literature and Entertainment",
        "rule_uz": "So'z boyligi: San'at — masterpiece (shoh asar), exhibition (ko'rgazma), sculpture (haykal), biography (tarjimai hol), genre (janr), criticize, portrait, performance (ijro).",
        "questions": [
            ("The new photography ___ at the Tashkent Art Hall runs until Sunday.", "exhibition", ["sculpture", "biography", "audience"], "San'at ko'rgazmasi — 'exhibition'."),
            ("A book written about someone else's real life is called a ___.", "biography", ["novel", "fiction", "poetry"], "Boshqa shaxs hayoti haqidagi asar — 'biography'."),
            ("Many critics consider this 16th-century painting a true ___.", "masterpiece", ["rehearsal", "chapter", "genre"], "Eng mukammal shoh asar — 'masterpiece'."),
        ],
    },
    {
        "track": "vocabulary", "num": 20, "title": "📚 V20 · Politics and Society (Basic Vocabulary)",
        "rule_uz": "So'z boyligi: Jamiyat va boshqaruv — government, citizen (fuqaro), vote (ovoz bermoq), election (saylov), law/regulation (qonun), tax (soliq), community, public policy, rights (huquqlar).",
        "questions": [
            ("Every adult ___ has the right to vote in national elections.", "citizen", ["tourist", "witness", "candidate"], "Mamlakat fuqarosi — 'citizen'."),
            ("Parliament passed a new ___ to protect historic buildings.", "law", ["vote", "tax", "election"], "Qonun qabul qilish — 'pass a law'."),
            ("Local ___ projects brought neighbours together to build a playground.", "community", ["election", "tax", "court"], "Mahalla/jamoatchilik loyihalari — 'community projects'."),
        ],
    },
    {
        "track": "vocabulary", "num": 21, "title": "📚 V21 · City Life and Urban Development",
        "rule_uz": "So'z boyligi: Shahar rivoji — infrastructure (infratuzilma), congestion (tirbandlik), pedestrian zone (piyodalar hududi), resident (aholi), green space (yashil hudud), renovate (ta'mirlamoq), modernise.",
        "questions": [
            ("Expanding metro lines reduces road ___ during morning rush hour.", "congestion", ["renovation", "architecture", "facility"], "Ko'chalardagi tirbandlik — 'traffic congestion'."),
            ("Adding parks provides vital ___ space for apartment residents.", "green", ["pedestrian", "crowded", "industrial"], "Shahar bog'lari va yashil maydonlar — 'green space'."),
            ("Good transport, water, and power networks form a city's core ___.", "infrastructure", ["suburbs", "atmosphere", "heritage"], "Asosiy shahar infratuzilmasi — 'infrastructure'."),
        ],
    },
    {
        "track": "vocabulary", "num": 22, "title": "📚 V22 · Housing and Accommodation",
        "rule_uz": "So'z boyligi: Turar joy — rent (ijaraga olmoq), landlord (uy egasi), tenant (ijarachi), furnished (mebelli), deposit (garov puli), utility bills (kommunal to'lovlar), spacious (keng).",
        "questions": [
            ("The living room is bright and ___ enough for a big dining table.", "spacious", ["cramped", "furnished", "damp"], "Keng va shinam xona — 'spacious'."),
            ("A person who pays monthly rent to live in someone's flat is a ___.", "tenant", ["landlord", "neighbour", "builder"], "Ijarada turuvchi — 'tenant' (uy egasi esa 'landlord')."),
            ("Water, gas, and electricity payments are known as ___ bills.", "utility", ["deposit", "rent", "furniture"], "Kommunal xizmat to'lovlari — 'utility bills'."),
        ],
    },
    {
        "track": "vocabulary", "num": 23, "title": "📚 V23 · Food Culture and Nutrition",
        "rule_uz": "So'z boyligi: Ovqatlanish madaniyati — nutritious (to'yimli), protein, carbohydrate, processed food (qayta ishlangan taom), portion (porsiya), savoury (sho'r/mazali, shirin emas), homemade, organic.",
        "questions": [
            ("Lentils, eggs, and fish are rich sources of ___.", "protein", ["sugar", "caffeine", "flavour"], "Oqsilga boy mahsulotlar — 'protein'."),
            ("Foods packed with artificial preservatives are called ___ foods.", "processed", ["organic", "raw", "fresh"], "Sanoatda qayta ishlangan mahsulotlar — 'processed foods'."),
            ("Fresh vegetables and whole grains make up a ___ meal.", "nutritious", ["tasteless", "junk", "frozen"], "Foydali va to'yimli ovqat — 'nutritious'."),
        ],
    },
    {
        "track": "vocabulary", "num": 24, "title": "📚 V24 · Sports, Competition and Achievement",
        "rule_uz": "So'z boyligi: Musobaqa va g'alaba — tournament (turnir), opponent (raqib), trophy (kubok), stamina (chidamlilik), set a record (rekord o'rnatmoq), sportsmanship (halol o'yin), qualify (saralashdan o'tmoq).",
        "questions": [
            ("Running a 42 km marathon requires extraordinary physical ___.", "stamina", ["trophy", "score", "audience"], "Uzoq davom etuvchi chidamlilik — 'stamina'."),
            ("Shaking hands with your ___ after losing shows great sportsmanship.", "opponent", ["referee", "coach", "sponsor"], "Musobaqadagi raqib — 'opponent'."),
            ("After winning the regional cup, the team ___ for the national finals.", "qualified", ["scored", "drew", "retired"], "Keyingi bosqichga yo'llanma olish — 'qualify for'."),
        ],
    },
    {
        "track": "vocabulary", "num": 25, "title": "📚 V25 · Communication and Body Language",
        "rule_uz": "So'z boyligi: Tana tili — gesture (imo-ishora), eye contact (ko'z aloqasi), nod (bosh irg'amoq — ha), shake head (yo'q), shrug (yelka qismoq), tone of voice (ovoz ohangi), interrupt (gapini bo'lmoq).",
        "questions": [
            ("If you don't know the answer, people often ___ their shoulders.", "shrug", ["nod", "shake", "clap"], "Bilmaslik ishorasi sifatida yelka qisish — 'shrug'."),
            ("Maintaining friendly ___ contact shows confidence during an interview.", "eye", ["hand", "face", "voice"], "Suhbatda ko'z bilan aloqa ushlash — 'eye contact'."),
            ("In most cultures, people ___ their head up and down to say yes.", "nod", ["shrug", "frown", "wave"], "'Ha' deb bosh irg'ash — 'nod'."),
        ],
    },
    {
        "track": "vocabulary", "num": 26, "title": "📚 V26 · Success, Failure and Ambitions",
        "rule_uz": "So'z boyligi: Muvaffaqiyat va maqsad — achieve (erishmoq), overcome an obstacle (to'siqni yengmoq), determination (qat'iyat), fulfil a dream, setback (muvaffaqiyatsizlik/to'siq), effort (harakat), motivate.",
        "questions": [
            ("With steady ___ and daily practice, anyone can reach C1 level.", "determination", ["setback", "hesitation", "luck"], "Qat'iyat va iroda — 'determination'."),
            ("Even after a minor ___, successful learners adjust their plan and continue.", "setback", ["trophy", "promotion", "ambition"], "Vaqtinchalik ortga ketish yoki qiyinchilik — 'setback'."),
            ("She worked tirelessly to ___ every obstacle in her path.", "overcome", ["achieve", "fail", "avoid"], "To'siqlarni yengib o'tish — 'overcome an obstacle'."),
        ],
    },
    {
        "track": "vocabulary", "num": 27, "title": "📚 V27 · Problems, Solutions and Decision-making",
        "rule_uz": "So'z boyligi: Qaror qabul qilish — pros and cons (afzallik va kamchiliklar), weigh options (imkoniyatlarni taroziga solmoq), resolve a conflict, come up with a solution, consequence (oqibat), effective.",
        "questions": [
            ("Before changing jobs, list the ___ and cons of both offers.", "pros", ["benefits", "results", "sides"], "'Afzallik va kamchiliklar' turg'un iborasi — 'pros and cons'."),
            ("Every major decision has long-term ___, so think ahead.", "consequences", ["solutions", "clues", "options"], "Qarorning kelajakdagi oqibatlari — 'consequences'."),
            ("Who came ___ with this clever solution to our scheduling issue?", "up", ["in", "off", "over"], "Yangi g'oya yoki yechim o'ylab topish — 'come up with'."),
        ],
    },
    {
        "track": "vocabulary", "num": 28, "title": "📚 V28 · News, Events and Current Affairs",
        "rule_uz": "So'z boyligi: Yangiliklar — breaking news (so'nggi tezkor xabar), broadcast (efirga uzatmoq), journalist, issue (masala), protest, summit (sammit), update (yangilanish), witness account.",
        "questions": [
            ("World leaders met at an international climate ___ in Geneva.", "summit", ["broadcast", "headline", "bulletin"], "Davlat rahbarlari oliy darajadagi uchrashuvi — 'summit'."),
            ("The live TV ___ of the match reached millions of households.", "broadcast", ["journalist", "headline", "edition"], "Jonli efir uzatilishi — 'broadcast'."),
            ("When major events happen suddenly, channels interrupt shows for ___ news.", "breaking", ["broken", "ancient", "weekly"], "Tezkor shoshilinch yangiliklar — 'breaking news'."),
        ],
    },
    {
        "track": "vocabulary", "num": 29, "title": "📚 V29 · Idioms, Collocations and Phrasal Verbs",
        "rule_uz": "So'z boyligi: B1 ibora va frazal fe'llar — piece of cake (juda oson), once in a blue moon (juda kamdan-kam), make up one's mind (qaror qilmoq), run out of (tugab qolmoq), put off (kechiktirmoq).",
        "questions": [
            ("Don't ___ off today's revision until tomorrow morning!", "put", ["give", "take", "turn"], "Keyinga surish / kechiktirish — 'put off'."),
            ("Oh, that grammar quiz was a ___ of cake — I got 100%!", "piece", ["slice", "bite", "loaf"], "Juda oson ish — 'a piece of cake'."),
            ("We've run ___ of printer paper; could you buy a new pack?", "out", ["off", "away", "down"], "Zaxira tugab qolishi — 'run out of'."),
        ],
    },
    {
        "track": "vocabulary", "num": 30, "title": "📚 V30 · Word Formation (Prefixes, Suffixes and Word Families)",
        "rule_uz": "So'z boyligi: So'z yasash — Inkor prefikslar: un- (unhappy), im- (impossible: p/m oldidan), il- (illegal: l oldidan), dis- (disagree). Sifat/ot suffikslari: -tion (create -> creation), -ness (kind -> kindness), -less (care -> careless).",
        "questions": [
            ("Which negative prefix correctly forms the opposite of 'patient'?", "im- (impatient)", ["un- (unpatient)", "dis- (dispatient)", "il- (ilpatient)"], "'p' va 'm' harflaridan oldin odatda 'im-' prefiksi keladi: impatient."),
            ("Complete with the correct noun form: 'She thanked the host for his ___ (generous).'", "generosity", ["generousness", "generousity", "generousment"], "'generous' sifatidan yasaladigan ot — 'generosity'."),
            ("Because of his ___ driving, the mirror broke. (care)", "careless", ["careful", "caring", "carefulness"], "'E'tiborsiz / ehtiyotsiz' ma'nosida '-less' suffiksi: careless."),
        ],
    },
]
