"""Zulayho Teaches English — A2 Grammar (1-30) & A2 Vocabulary (1-30) curriculum."""
from __future__ import annotations

A2_TOPICS: list[dict] = [
    # ==================== A2 GRAMMAR (1-30) ====================
    {
        "track": "grammar", "num": 1, "title": "📘 G1 · Present Simple vs Present Continuous (Advanced Practice)",
        "rule_uz": "Qoida: Ba'zi holat fe'llari (have, think, look, smell, taste) ma'no o'zgarganda -ing olishi mumkin: 'I have a car' (egalik = holat) vs 'I am having lunch' (harakat). Shuningdek 'always + Continuous' norozilikni bildiradi.\nMisol: She is always losing her keys!",
        "questions": [
            ("This soup ___ delicious! What herbs did you add?", "tastes", ["is tasting", "taste", "tasting"], "Ta'miga baho berishda 'taste' holat fe'li Present Simple'da keladi."),
            ("Wait a second, I ___ about your offer right now.", "am thinking", ["think", "thinks", "thought"], "'Think' fikrlash/o'ylash jarayoni ma'nosida Present Continuous oladi; fikr bildirishda esa 'I think'."),
            ("Why ___ you always ___ your phone at home?!", "are / leaving", ["do / leave", "is / leaving", "did / left"], "Takroriy bezovta qiluvchi odat uchun 'always + Present Continuous' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 2, "title": "📘 G2 · Past Simple (Regular and Irregular Verbs)",
        "rule_uz": "Qoida: O'tgan zamonda tugallangan ketma-ket harakatlar Past Simple bilan beriladi. Imlo: stop -> stopped, study -> studied. Noto'g'ri fe'llar: write -> wrote, take -> took, teach -> taught, catch -> caught.\nMisol: He entered the room, took off his coat, and sat down.",
        "questions": [
            ("Ms. Zulayho ___ us three new phrasal verbs yesterday.", "taught", ["teached", "taughted", "teach"], "'teach' noto'g'ri fe'lining o'tgan zamon shakli — 'taught'."),
            ("They ___ a taxi to the airport because it rained.", "caught", ["catched", "caughted", "catch"], "'catch' fe'lining Past Simple shakli 'caught'."),
            ("How long ago ___ the lesson finish?", "did", ["was", "does", "has"], "'ago' aniq o'tgan zamon ko'rsatkichi; asosiy fe'l ('finish') bilan so'roqda 'did' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 3, "title": "📘 G3 · Past Continuous",
        "rule_uz": "Qoida: Past Continuous (was/were + V-ing) o'tmishdagi ma'lum bir paytda (at 6 p.m. yesterday) yoki bir vaqtning o'zida (while) davom etgan jarayonni ko'rsatadi.\nMisol: At 8 p.m. yesterday, we were watching a film.",
        "questions": [
            ("At 4 p.m. yesterday, my parents ___ in the garden.", "were working", ["worked", "was working", "are working"], "O'tgan aniq soatda davom etgan harakat ('parents' ko'plik) -> 'were working'."),
            ("While I was cooking dinner, my sister ___ the table.", "was setting", ["sets", "has set", "is setting"], "Bir paytda davom etayotgan ikki parallel jarayon -> Past Continuous."),
            ("What ___ you doing when the lights went out?", "were", ["was", "did", "are"], "'you' bilan Past Continuous so'roq yordamchisi 'were'."),
        ],
    },
    {
        "track": "grammar", "num": 4, "title": "📘 G4 · Past Simple vs Past Continuous",
        "rule_uz": "Qoida: Fon (uzoq jarayon) — Past Continuous (when/while bilan); uni to'satdan kesib o'tgan qisqa harakat — Past Simple.\nMisol: While we were walking home (jarayon), it started to snow (qisqa harakat).",
        "questions": [
            ("Nargiza broke her cup while she ___ the dishes.", "was washing", ["washed", "is washing", "washes"], "'while' dan keyin davomiy fon harakat Past Continuous'da keladi."),
            ("We were driving to Bukhara when a deer ___ the road.", "crossed", ["was crossing", "cross", "crosses"], "Davom etayotgan harakatni kesib o'tgan qisqa voqea Past Simple'da bo'ladi."),
            ("I ___ asleep while I was reading that long article.", "fell", ["was falling", "fall", "fallen"], "Uxlab qolish bir lahzalik qisqa harakat -> 'fell'."),
        ],
    },
    {
        "track": "grammar", "num": 5, "title": "📘 G5 · Present Perfect (Introduction)",
        "rule_uz": "Qoida: Present Perfect (have/has + V3/-ed) o'tmishda boshlanib natijasi HOZIR ko'rinib turgan yoki aniq vaqti aytilmagan hayotiy tajribani bildiradi.\nMisol: Someone has broken the vase (natija: singan bo'laklar hozir yotibdi).",
        "questions": [
            ("Look at the kitchen floor — someone ___ some water.", "has spilled", ["spilled", "spills", "is spilling"], "Hozirgi natija ko'rinib turgani uchun Present Perfect ('has spilled') ishlatiladi."),
            ("They ___ visited Samarkand several times.", "have", ["has", "are", "did"], "'They' bilan 'have + V3' shakli qo'llanadi."),
            ("Where is Timur? — He has ___ to the bank.", "gone", ["went", "go", "going"], "'go' fe'lining 3-shakli (V3) 'gone'."),
        ],
    },
    {
        "track": "grammar", "num": 6, "title": "📘 G6 · Present Perfect with Ever / Never",
        "rule_uz": "Qoida: 'Ever' (biror marta) so'roq gaplarda, 'never' (hech qachon) tasdiq tuzilishli inkor ma'noli gaplarda have/has va V3 orasida keladi. 'Have been to' = borib qaytgan.\nMisol: Have you ever been to London? I have never tried sushi.",
        "questions": [
            ("Have you ___ ridden a camel in the desert?", "ever", ["never", "yet", "ago"], "Hayotiy tajriba so'roqlarida 'ever' ishlatiladi."),
            ("Malika has ___ flown on an airplane before.", "never", ["ever", "not never", "didn't"], "Ingliz tilida bir gapda ikki inkor bo'lmaydi: 'has never flown'."),
            ("My parents have ___ to Turkey twice — they loved Antalya.", "been", ["gone", "went", "being"], "Borib qaytib kelgan tajriba uchun 'have been to' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 7, "title": "📘 G7 · Present Perfect with Just / Already / Yet",
        "rule_uz": "Qoida: JUST (hozirgina) & ALREADY (allaqachon) — tasdiqda have/has dan keyin. YET (hali / allaqachon) — faqat so'roq va inkor gapning OXIRIDA keladi.\nMisol: I've just arrived. Have you finished yet?",
        "questions": [
            ("No thanks, I have ___ eaten lunch.", "already", ["yet", "yesterday", "ever"], "Tasdiq gap o'rtasida 'allaqachon' ma'nosida 'already' qo'llanadi."),
            ("Have you sent the report to the manager ___?", "yet", ["already", "just", "never"], "So'roq gap oxirida 'hali / allaqachon' uchun 'yet' ishlatiladi."),
            ("Don't walk on the floor! I have ___ mopped it.", "just", ["yet", "ago", "always"], "'hozirgina' ma'nosida have/has va V3 orasida 'just' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 8, "title": "📘 G8 · Present Perfect vs Past Simple",
        "rule_uz": "Qoida: Aniq o'tgan vaqt (yesterday, in 2020, two hours ago, When...?) bo'lsa — faqat Past Simple! Vaqt ko'rsatilmasa yoki hali tugamagan davr (today, this week, so far) bo'lsa — Present Perfect.\nMisol: I saw him yesterday. I have seen him twice today.",
        "questions": [
            ("My cousin ___ to Tashkent three years ago.", "moved", ["has moved", "have moved", "moves"], "'three years ago' aniq o'tgan vaqt -> Past Simple ('moved')."),
            ("I ___ three cups of tea so far today.", "have drunk", ["drank", "drink", "am drinking"], "'so far today' hali tugamagan vaqt oralig'i -> Present Perfect."),
            ("When ___ you buy this laptop?", "did", ["have", "were", "has"], "'When...?' aniq vaqtni so'ragani uchun Past Simple ('did') ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 9, "title": "📘 G9 · Future Forms (Will / Be Going To)",
        "rule_uz": "Qoida: WILL — nutq paytidagi tezkor qaror (I'll help you), va'da va taxmin (I think it will rain). BE GOING TO — oldindan tuzilgan reja va aniq dalilga asoslangan bashorat (Look at the dark clouds — it's going to rain!).",
        "questions": [
            ("Look at those black storm clouds! It ___ rain soon.", "is going to", ["will be", "shall", "goes to"], "Hozirgi ko'rinib turgan dalilga asoslangan bashorat — 'is going to'."),
            ("Wait, that bag looks heavy. I ___ carry it for you!", "will", ["am going", "carried", "to"], "Suvbat paytida darhol bildirilgan yordam qarori — 'will'."),
            ("Next summer we ___ visit our relatives in Fergana; we bought tickets.", "are going to", ["will be", "did", "can to"], "Oldindan rejalashtirilgan niyat uchun 'be going to' qo'llanadi."),
        ],
    },
    {
        "track": "grammar", "num": 10, "title": "📘 G10 · Present Continuous for Future Arrangements",
        "rule_uz": "Qoida: Boshqa odamlar bilan kelishib qo'yilgan, vaqti/joyi aniq yaqin kelajak tadbirlari (uchrashuv, chipta, doktor) uchun Present Continuous ishlatiladi.\nMisol: I'm meeting the dentist at 3 p.m. tomorrow.",
        "questions": [
            ("Aziza ___ to Istanbul tomorrow evening; her flight leaves at 8.", "is flying", ["flies", "flew", "has flown"], "Chipta olingan aniq kelishilgan safar -> Present Continuous ('is flying')."),
            ("What ___ you doing this Saturday night?", "are", ["will", "do", "have"], "Kelajakdagi shaxsiy rejalarni so'rashda Present Continuous tabiiy."),
            ("We ___ dinner with our professor at 7 p.m. tonight.", "are having", ["will having", "had", "has"], "Oldindan kelishilgan kechki ovqat -> 'are having'."),
        ],
    },
    {
        "track": "grammar", "num": 11, "title": "📘 G11 · Comparative and Superlative Adjectives",
        "rule_uz": "Qoida: Orttirma daraja: the + sifat-est (the tallest, the funniest) yoki the + most + uzun sifat (the most interesting). Noto'g'ri sifatlar: good -> better -> the best; bad -> worse -> the worst; far -> farther -> the farthest.",
        "questions": [
            ("Everest is ___ mountain in the world.", "the highest", ["highest", "the most high", "higher"], "Orttirma darajada sifat oldidan doim 'the' qo'yiladi: the highest."),
            ("That was ___ film I have ever seen!", "the worst", ["the baddest", "worst", "more bad"], "'bad' sifatining orttirma darajasi — 'the worst'."),
            ("Which subject do you find ___: physics or chemistry?", "more difficult", ["difficulter", "the most difficult", "difficult"], "Ikki narsa qiyoslanganda 'more + sifat' ishlatiladi."),
        ],
    },
    {
        "track": "grammar", "num": 12, "title": "📘 G12 · (Not) As ... As",
        "rule_uz": "Qoida: Tenglikni bildirish uchun 'as + oddiy sifat + as' (xuddi ... kabi); teng emaslikni bildirish uchun 'not as/so + sifat + as' (... darajada emas) ishlatiladi. O'rtada -er/more QO'YILMAYDI!\nMisol: Bus is not as fast as train.",
        "questions": [
            ("Silver is not as ___ as gold.", "expensive", ["more expensive", "expensiver", "most expensive"], "'as ... as' orasida sifat doim oddiy (boshlang'ich) darajada keladi."),
            ("Is Alisher as ___ as his older brother?", "tall", ["taller", "tallest", "more tall"], "'as + oddiy sifat + as' -> 'tall'."),
            ("Winter in Tashkent isn't ___ cold as winter in Moscow.", "as", ["than", "like", "more"], "Qiyosiy inkorda 'not as ... as' juftligi qo'llanadi."),
        ],
    },
    {
        "track": "grammar", "num": 13, "title": "📘 G13 · Adverbs of Manner",
        "rule_uz": "Qoida: Harakat tarzini bildiruvchi ravishlar odatda sifat + -ly bilan yasaladi: slow -> slowly, careful -> carefully, happy -> happily. Istisnolar: good -> well, fast -> fast, hard -> hard.\nMisol: She speaks English very well (good emas!).",
        "questions": [
            ("Please read the instructions ___ before answering.", "carefully", ["careful", "more careful", "carefull"], "'read' fe'lini ta'riflash uchun ravish kerak: carefully."),
            ("Jasur plays the guitar surprisingly ___.", "well", ["good", "goodly", "betterly"], "'good' sifatining ravish shakli 'well' dir."),
            ("The runner trained very ___ to win the gold medal.", "hard", ["hardly", "hards", "harder-ly"], "'qattiq/tirishib' ma'nosidagi ravish — 'hard' ('hardly' = deyarli yo'q degani!)."),
        ],
    },
    {
        "track": "grammar", "num": 14, "title": "📘 G14 · Adjectives Ending in -ed and -ing",
        "rule_uz": "Qoida: -ING sifatlar — his-tuyg'u SABABCHISINI (narsa/film/odam xususiyatini: boring film, tiring day) bildiradi. -ED sifatlar — odamning HISSIYOTINI (I am bored, she is tired) bildiradi.",
        "questions": [
            ("The lecture was so ___ that several students felt sleepy.", "boring", ["bored", "bore", "boringly"], "Ma'ruzaning o'zi zerikarli (sababchi) bo'lgani uchun '-ing': boring."),
            ("After climbing for five hours, the hikers were completely ___.", "exhausted", ["exhausting", "exhaust", "exhausts"], "Sayohatchilarning his qilgan charchog'i '-ed' bilan beriladi: exhausted."),
            ("I'm really ___ in learning about space exploration.", "interested", ["interesting", "interest", "interests"], "Odamning qiziqish hissi doim 'interested in' bo'ladi."),
        ],
    },
    {
        "track": "grammar", "num": 15, "title": "📘 G15 · Too / Enough",
        "rule_uz": "Qoida: TOO + sifat ('me'yordan ortiq/keragidan ko'p', salbiy ma'no: too hot to drink). Sifat + ENOUGH ('yetarli', sifatdan KEYIN! old enough) yoki ENOUGH + ot (otdan OLDIN! enough money).",
        "questions": [
            ("This suitcase is ___ heavy for me to lift alone.", "too", ["enough", "very much", "many"], "Haddan tashqari og'irlikni bildirishda sifatdan oldin 'too' keladi."),
            ("Is your brother ___ to get a driving licence?", "old enough", ["enough old", "too old", "old too"], "'enough' sifatdan KEYIN qo'yiladi: old enough."),
            ("Do we have ___ for everyone at the party?", "enough chairs", ["chairs enough", "too chairs", "many enough"], "'enough' otdan OLDIN qo'yiladi: enough chairs."),
        ],
    },
    {
        "track": "grammar", "num": 16, "title": "📘 G16 · Quantifiers (A Few / Few / A Little / Little)",
        "rule_uz": "Qoida: Sanaladigan ko'plik bilan: A FEW (ozgina, yetarli — ijobiy) vs FEW (juda kam, yetishmaydi). Sanalmaydigan ot bilan: A LITTLE (ozgina, yetarli) vs LITTLE (juda kam).\nMisol: I have a few close friends.",
        "questions": [
            ("I have ___ time left, so I can quickly check your essay!", "a little", ["a few", "few", "many"], "'time' sanalmaydi va vaqt yetarli (ijobiy) -> 'a little'."),
            ("Only ___ students knew the answer to the bonus question.", "a few", ["a little", "little", "much"], "'students' sanaladigan ko'plik -> 'a few'."),
            ("Hurry up! We have very ___ petrol left in the tank.", "little", ["few", "a few", "many"], "'petrol' sanalmaydi va deyarli tugagan (salbiy) -> 'little'."),
        ],
    },
    {
        "track": "grammar", "num": 17, "title": "📘 G17 · Articles (A / An / The / Zero Article)",
        "rule_uz": "Qoida: Nolinchi artikl (Zero article): umumiy ko'plik otlar (Dogs are loyal), sanalmaydiganlar umumiy ma'noda (Life is good), ovqat nomlari (have breakfast), sport (play tennis), davlat/shaharlar (Uzbekistan; lekin the USA, the UK).",
        "questions": [
            ("We usually have ___ breakfast at 7:30 a.m.", "no article", ["a", "the", "an"], "'have breakfast/lunch/dinner' iboralarida artikl qo'yilmaydi."),
            ("___ tigers are endangered animals in many regions.", "No article (Tigers)", ["The", "A", "An"], "Umuman barcha yo'lbarslar haqida ko'plikda gapirganda artikl qo'yilmaydi."),
            ("My sister dreams of visiting ___ United Kingdom one day.", "the", ["a", "no article", "an"], "'Kingdom / States / Republic' so'zlari bor davlatlar bilan 'the' keladi."),
        ],
    },
    {
        "track": "grammar", "num": 18, "title": "📘 G18 · Indefinite Pronouns (Somebody / Anybody / Nobody / Everybody)",
        "rule_uz": "Qoida: -one/-body (shaxslar), -thing (narsalar), -where (joylar). Some- (tasdiqda), Any- (inkor/so'roq), No- (tasdiq fe'l bilan inkor ma'no: Nobody called). Bular birlik fe'l oladi (Everybody is here!).",
        "questions": [
            ("Everything ___ ready for the guests' arrival.", "is", ["are", "were", "have"], "'Everything / Everybody / Somebody' doim birlik fe'l oladi: is."),
            ("Did ___ call while I was out of the office?", "anybody", ["nobody", "somebody not", "no one"], "So'roq gapda umumiy kimnidir so'rash uchun 'anybody / anyone' keladi."),
            ("I knocked on the door twice, but ___ answered.", "nobody", ["anybody", "not nobody", "everybody"], "Tasdiq fe'l ('answered') bilan inkor ma'noda 'nobody / no one' qo'llanadi."),
        ],
    },
    {
        "track": "grammar", "num": 19, "title": "📘 G19 · Relative Pronouns (Who / Which / That / Where)",
        "rule_uz": "Qoida: WHO — odamlar uchun; WHICH — narsa/hayvonlar uchun; THAT — odam va narsalar uchun; WHERE — joy (o'sha yerda ma'nosida).\nMisol: The town where I grew up. The woman who helped me.",
        "questions": [
            ("That is the teacher ___ helped me pass my IELTS exam.", "who", ["which", "where", "what"], "Odam ('teacher') haqida gap ketganda 'who' (yoki 'that') ishlatiladi."),
            ("This is the cafe ___ we met for the first time.", "where", ["which", "who", "whose"], "Joy ichida sodir bo'lgan harakat uchun 'where' ishlatiladi."),
            ("Have you seen the book ___ was on my desk?", "which", ["who", "where", "whom"], "Narsa ('book') uchun 'which' (yoki 'that') keladi."),
        ],
    },
    {
        "track": "grammar", "num": 20, "title": "📘 G20 · Modals of Obligation (Must / Have To / Should)",
        "rule_uz": "Qoida: MUST — ichki zarurat / qat'iy qoida. HAVE TO — tashqi majburiyat (ish/qonun talabi). SHOULD / SHOULDN'T — maslahat va tavsiya.\nMisol: You look pale; you should see a doctor.",
        "questions": [
            ("Passengers ___ fasten their seatbelts during take-off.", "must", ["shouldn't", "could to", "have"], "Qat'iy xavfsizlik talabi sifatida 'must' (to'g'ridan-to'g'ri V1 bilan) ishlatiladi."),
            ("You ___ eat so many sweets before dinner; it's unhealthy.", "shouldn't", ["mustn't to", "haven't to", "don't must"], "Yumshoq maslahat berishda 'shouldn't' (yemagan ma'qul) ishlatiladi."),
            ("Yesterday I ___ stay late at work to finish a project.", "had to", ["must", "musted", "should"], "'must' ning o'tgan zamon shakli yo'q, o'rniga 'had to' qo'llanadi."),
        ],
    },
    {
        "track": "grammar", "num": 21, "title": "📘 G21 · Mustn't vs Don't Have To",
        "rule_uz": "Qoida: MUHIM FARQ! MUSTN'T = qat'iyan taqiqlangan (mumkin emas!). DON'T HAVE TO / DOESN'T HAVE TO = shart emas, majburiy emas (xohlasangiz qiling).\nMisol: Tomorrow is Sunday, so I don't have to get up early.",
        "questions": [
            ("Entrance is free today, so you ___ buy a ticket.", "don't have to", ["mustn't", "can't", "needn't to"], "Bepul bo'lgani uchun sotib olish SHART EMAS -> 'don't have to'."),
            ("Students ___ use their mobile phones during the exam; it is forbidden.", "mustn't", ["don't have to", "doesn't have to", "need"], "Qat'iy taqiq ('forbidden') ma'nosida 'mustn't' ishlatiladi."),
            ("She ___ wear a uniform at her new IT company.", "doesn't have to", ["mustn't", "haven't to", "don't must"], "3-shaxs birlikda 'shart emas' -> 'doesn't have to'."),
        ],
    },
    {
        "track": "grammar", "num": 22, "title": "📘 G22 · Could / Couldn't (Past Ability and Polite Requests)",
        "rule_uz": "Qoida: COULD / COULDN'T — 1) O'tmishdagi qobiliyat (When I was 5, I could swim). 2) Hozirgi muloyim iltimos (Could you pass me the salt, please?).",
        "questions": [
            ("Mozart ___ compose music when he was only five years old.", "could", ["can", "was able", "couldn't to"], "O'tgan zamondagi qobiliyat uchun 'could' ishlatiladi."),
            ("___ you please speak a bit more slowly?", "Could", ["Do could", "Were", "Should"], "Muloyim iltimos so'rovi 'Could you please...?' bilan tuziladi."),
            ("The fog was so thick that drivers ___ see the road ahead.", "couldn't", ["can't", "didn't could", "wasn't"], "O'tgan zamonda imkonsizlik: 'couldn't'."),
        ],
    },
    {
        "track": "grammar", "num": 23, "title": "📘 G23 · May / Might (Possibility)",
        "rule_uz": "Qoida: MAY va MIGHT kelajakdagi yoki hozirgi ehtimollikni ('balki / mumkin') bildiradi: It may/might rain later. Inkori: may not / might not (qisqartma 'mayn't' DEYILMAYDI!).",
        "questions": [
            ("Take a jacket just in case — it ___ get chilly tonight.", "might", ["must", "can to", "ought"], "Ehtimoliy ob-havo ('balki salqinlashar') uchun 'might' (yoki 'may') mos keladi."),
            ("She isn't answering her phone; she ___ be in a meeting.", "may", ["cans", "is", "has"], "Taxmin/ehtimollik bildirish: 'she may be in a meeting'."),
            ("We ___ have time to visit the museum if traffic is bad.", "might not", ["mightn't to", "don't might", "mayn't to"], "Ehtimollikning inkori 'might not' (yoki 'may not') bilan yasaladi."),
        ],
    },
    {
        "track": "grammar", "num": 24, "title": "📘 G24 · Zero Conditional",
        "rule_uz": "Qoida: Zero Conditional (0-shartli gap) har doim to'g'ri bo'ladigan ilmiy fakt va qonunlarni bildiradi: If/When + Present Simple, Present Simple.\nMisol: If you heat ice, it melts.",
        "questions": [
            ("If you mix blue and yellow, you ___ green.", "get", ["will got", "got", "getting"], "Umumiy fakt (Zero Conditional): ikkala qism ham Present Simple ('get')."),
            ("Plants die if they ___ enough water.", "don't get", ["didn't get", "won't get", "aren't get"], "Ilmiy qonuniyat: 'if + don't get' (Present Simple)."),
            ("If you freeze water, it ___ into ice.", "turns", ["will turned", "is turn", "turned"], "Tabiat qonuni -> 3-shaxs birlikda 'turns'."),
        ],
    },
    {
        "track": "grammar", "num": 25, "title": "📘 G25 · First Conditional",
        "rule_uz": "Qoida: First Conditional (1-shartli gap) kelajakdagi real ehtimoliy natijani bildiradi: If + Present Simple, will + V1. ESDA TUTING: 'If' qismida WILL kelmaydi!\nMisol: If it rains tomorrow, we will stay at home.",
        "questions": [
            ("If Dilnoza studies hard, she ___ the exam easily.", "will pass", ["passes", "would pass", "passed"], "Natija qismi (real kelajak) 'will + V1' shaklida keladi."),
            ("We will miss the train if we ___ hurry!", "don't", ["won't", "didn't", "aren't"], "'If' li qismda kelajak ma'no bo'lsa ham Present Simple ishlatiladi ('don't')."),
            ("If the weather ___ nice on Sunday, we'll go hiking.", "is", ["will be", "was", "are"], "'If' dan keyin 'will be' emas, 'is' (Present Simple) qo'yiladi."),
        ],
    },
    {
        "track": "grammar", "num": 26, "title": "📘 G26 · Gerunds and Infinitives (Basic Patterns)",
        "rule_uz": "Qoida: Gerundiy (V-ing) gapda ega bo'lib (Swimming is healthy) yoki predlogdan keyin (good at drawing, interested in learning) keladi. Infinitiv (to + V1) maqsadni (I came to study) yoki sifatdan keyin (easy to learn) keladi.",
        "questions": [
            ("___ a foreign language takes patience and practice.", "Learning", ["Learn", "To learning", "Learned"], "Gap egasi vazifasida harakat gerundiy (-ing) bo'ladi: Learning."),
            ("Azamat is very good at ___ maths problems quickly.", "solving", ["solve", "to solve", "solved"], "Predlog ('at') dan keyin kelgan fe'l doim '-ing' oladi."),
            ("English grammar is easy ___ when you have clear examples.", "to understand", ["understanding", "understand", "understood"], "Sifat ('easy') dan keyin 'to + fe'l' keladi: easy to understand."),
        ],
    },
    {
        "track": "grammar", "num": 27, "title": "📘 G27 · Verb Patterns (Want / Need / Enjoy / Decide + Infinitive or -ing)",
        "rule_uz": "Qoida: TO + V1 oluvchi fe'llar: want, need, decide, hope, plan, promise, learn. V-ING oluvchi fe'llar: enjoy, finish, mind, avoid, keep, suggest, practice.\nMisol: She decided to move. I finished reading.",
        "questions": [
            ("We decided ___ our holiday in the mountains.", "to spend", ["spending", "spend", "spent"], "'decide' fe'li doim 'to + infinitive' talab qiladi: decided to spend."),
            ("Have you finished ___ your English essay yet?", "writing", ["to write", "write", "wrote"], "'finish' fe'lidan keyin faqat '-ing' keladi: finished writing."),
            ("I hope ___ my band score to 7.0 this year.", "to raise", ["raising", "raise", "raised"], "'hope' dan keyin 'to + V1' ishlatiladi: hope to raise."),
        ],
    },
    {
        "track": "grammar", "num": 28, "title": "📘 G28 · Passive Voice (Present Simple)",
        "rule_uz": "Qoida: Majhul nisbat (Present Simple Passive): am / is / are + V3 (-ed). Harakatni kim qilgani emas, nima bilan sodir bo'lgani muhim. Bajaruvchi 'by' bilan beriladi.\nMisol: Cotton is grown in Uzbekistan.",
        "questions": [
            ("Delicious palov ___ in almost every region of Uzbekistan.", "is cooked", ["cooks", "cooked", "are cooked"], "'palov' (birlik) o'zi pishmaydi, pishiriladi -> 'is cooked'."),
            ("These smartphones ___ in South Korea.", "are made", ["is made", "make", "making"], "'smartphones' ko'plik -> 'are made'."),
            ("How many languages ___ in Switzerland?", "are spoken", ["speak", "is spoken", "spoke"], "'languages' ko'plik va majhul nisbat -> 'are spoken'."),
        ],
    },
    {
        "track": "grammar", "num": 29, "title": "📘 G29 · Question Tags (Basic Forms)",
        "rule_uz": "Qoida: Tasdiq gap + inkor dum: You are ready, aren't you? Inkor gap + tasdiq dum: He didn't call, did he? 'I am' ning dumi istisno: 'aren't I?'.\nMisol: She works here, doesn't she?",
        "questions": [
            ("Your sister lives in London, ___?", "doesn't she", ["isn't she", "don't she", "does she"], "Present Simple tasdiq gap -> inkor yordamchi 'doesn't she?'."),
            ("You haven't seen my glasses anywhere, ___?", "have you", ["haven't you", "did you", "are you"], "Gap inkor ('haven't') bo'lgani uchun dum tasdiq ('have you?') bo'ladi."),
            ("I'm on time for the meeting, ___?", "aren't I", ["amn't I", "am not I", "isn't I"], "'I am' uchun question tag istisno tariqasida 'aren't I?' bo'ladi."),
        ],
    },
    {
        "track": "grammar", "num": 30, "title": "📘 G30 · Reflexive Pronouns (Myself / Yourself / Himself...)",
        "rule_uz": "Qoida: O'zlik olmoshlari: myself, yourself, himself, herself, itself, ourselves, yourselves, themselves. Ega va to'ldiruvchi bir kishi bo'lganda yoki 'o'zim/mustaqil' (by myself) ma'nosida keladi.\nMisol: Be careful not to cut yourself!",
        "questions": [
            ("Little Ali learned to tie his shoes by ___.", "himself", ["hisself", "him", "heself"], "3-shaxs erkak birlik uchun o'zlik olmoshi — 'himself' ('hisself' xato!)."),
            ("Help ___ to some fresh fruit on the table, everyone!", "yourselves", ["yourselfs", "you", "theirselves"], "Ko'pchilikka ('everyone') murojaat qilinganda ko'plik shakli 'yourselves' keladi."),
            ("She looked at ___ in the mirror and smiled.", "herself", ["her", "she", "myself"], "'She' o'ziga qaragani uchun 'herself' ishlatiladi."),
        ],
    },

    # ==================== A2 VOCABULARY (1-30) ====================
    {
        "track": "vocabulary", "num": 1, "title": "📚 V1 · Personality and Character Traits",
        "rule_uz": "So'z boyligi: Xarakter sifatlari — generous (saxiy), confident (o'ziga ishongan), patient (sabrli), reliable (ishonchli), stubborn (o'jar), ambitious (intiluvchan), cheerful (quvnoq), honest (halol).",
        "questions": [
            ("Someone you can always trust to keep promises is ___.", "reliable", ["stubborn", "impatient", "selfish"], "Va'dasida turadigan ishonchli inson — 'reliable'."),
            ("Farhod loves sharing his food and helping others. He is very ___.", "generous", ["mean", "jealous", "lazy"], "Saxiy va qo'li ochiq — 'generous'."),
            ("If you wait calmly in a long line without getting angry, you are ___.", "patient", ["rude", "nervous", "shy"], "Sabr-toqatli — 'patient'."),
        ],
    },
    {
        "track": "vocabulary", "num": 2, "title": "📚 V2 · Feelings and Emotions",
        "rule_uz": "So'z boyligi: Hissiyotlar — excited (hayajonlangan/shod), nervous (asabiy/xavotirli), disappointed (hafsalasi pir bo'lgan), proud (faxrlangan), relieved (yengil tortgan), embarrassed (uyalgan/noqulay ahvolda).",
        "questions": [
            ("When the exam finally ended and she passed, she felt deeply ___.", "relieved", ["jealous", "furious", "bored"], "Xavotir ketib yengil nafas olish — 'relieved'."),
            ("His parents felt very ___ when he won first prize.", "proud", ["disappointed", "ashamed", "afraid"], "Farzand yutug'idan faxrlanish — 'proud'."),
            ("I slipped on the wet floor in front of everyone and felt so ___.", "embarrassed", ["relaxed", "delighted", "curious"], "Odamlar oldida noqulay vaziyatga tushib uyalish — 'embarrassed'."),
        ],
    },
    {
        "track": "vocabulary", "num": 3, "title": "📚 V3 · Appearance and Fashion",
        "rule_uz": "So'z boyligi: Tashqi qiyofa va moda — casual (kundalik kiyim), smart (rasmiy/bejamkor), patterned (gulli/naqshli), plain (silliq/bir rangli), tight (tor), loose (keng), sunglasses, ponytail (dumcha soch).",
        "questions": [
            ("Jeans and a hoodie are examples of ___ clothes.", "casual", ["formal", "smart", "traditional"], "Kundalik qulay kiyim uslubi — 'casual'."),
            ("This shirt is too ___ around my shoulders; I need a larger size.", "tight", ["loose", "baggy", "plain"], "Tor kelayotgan kiyim — 'tight' (aksi: loose)."),
            ("A shirt with only one solid colour and no stripes or flowers is ___.", "plain", ["striped", "checked", "spotted"], "Naqshsiz bir xil rangli mato — 'plain'."),
        ],
    },
    {
        "track": "vocabulary", "num": 4, "title": "📚 V4 · Relationships and Friendship",
        "rule_uz": "So'z boyligi: Do'stlik — get on well with (chiqishib ketmoq), keep in touch (aloqada bo'lmoq), fall out with (urishib qolmoq), make up (yarashmoq), trust (ishonmoq), close friend (yaqin do'st), colleague (hamkasb).",
        "questions": [
            ("Even after moving abroad, we still ___ in touch every week.", "keep", ["make", "fall", "do"], "Aloqani saqlab qolish — 'keep in touch' (yoki stay in touch)."),
            ("Zarina and I ___ on really well; we share the same sense of humour.", "get", ["go", "take", "bring"], "Yaxshi chiqishib ketish iborasi — 'get on well with'."),
            ("Someone you work with in the same office is your ___.", "colleague", ["neighbour", "stranger", "relative"], "Birga ishlaydigan hamkasb — 'colleague'."),
        ],
    },
    {
        "track": "vocabulary", "num": 5, "title": "📚 V5 · Family Life and Relationships",
        "rule_uz": "So'z boyligi: Oilaviy hayot — only child (yolg'iz farzand), twins (egizaklar), bring up (tarbiyalamoq), grow up (ulg'aymoq), look after (g'amxo'rlik qilmoq), relative (qarindosh), wedding (to'y).",
        "questions": [
            ("Sardor has no brothers or sisters; he is an ___ child.", "only", ["alone", "single", "lonely"], "Oiladagi yolg'iz farzand — 'an only child'."),
            ("Who will ___ after your little sister while your parents are away?", "look", ["see", "take", "watch"], "Kimgadir g'amxo'rlik qilish/qarash — 'look after'."),
            ("I was born in Bukhara, but I ___ up in Tashkent.", "grew", ["brought", "went", "came"], "Voyaga yetish/o'sish — 'grow up' (Past: grew up)."),
        ],
    },
    {
        "track": "vocabulary", "num": 6, "title": "📚 V6 · Education and Learning",
        "rule_uz": "So'z boyligi: Ta'lim — pass/fail an exam (imtihondan o'tmoq/yiqilmoq), revise (takrorlamoq), take notes (yozib olmoq), attend lectures, certificate (sertifikat), term (semestr/chorak), degree (diplom darajasi).",
        "questions": [
            ("Students must ___ hard before final exams to remember key rules.", "revise", ["fail", "invent", "ignore"], "Imtihondan oldin mavzularni qayta takrorlash — 'revise'."),
            ("What is the opposite of 'pass an exam'?", "fail an exam", ["lose an exam", "drop an exam", "miss an exam"], "Imtihondan o'ta olmaslik — 'fail an exam'."),
            ("Always ___ notes when the teacher explains grammar rules.", "take", ["do", "say", "put"], "Qayd yozib olish — 'take notes' (yoki make notes)."),
        ],
    },
    {
        "track": "vocabulary", "num": 7, "title": "📚 V7 · Jobs, Careers and Workplaces",
        "rule_uz": "So'z boyligi: Ish va martaba — salary (oylik maosh), apply for a job (ishga ariza topshirmoq), interview (suhbat), full-time / part-time, earn money, employer (ish beruvchi), employee (xodim), retire (nafaqaga chiqmoq).",
        "questions": [
            ("To get that marketing position, you first need to ___ for it online.", "apply", ["ask", "enter", "demand"], "Ishga ariza topshirish — 'apply for a job'."),
            ("Students often choose a ___ job so they still have time for classes.", "part-time", ["full-time", "retired", "unemployed"], "Qisqa kunlik / yarim stavkali ish — 'part-time job'."),
            ("After working for 40 years, my grandfather decided to ___.", "retire", ["employ", "apply", "interview"], "Nafaqaga chiqish — 'retire'."),
        ],
    },
    {
        "track": "vocabulary", "num": 8, "title": "📚 V8 · Daily Routines and Lifestyle",
        "rule_uz": "So'z boyligi: Turmush tarzi — set an alarm (budilnik qo'ymoq), commute (ishga qatnamoq), spare time (bo'sh vaqt), take a break (tanaffus qilmoq), stay up late (kech uxlamoq), balance (muvozanat).",
        "questions": [
            ("It takes him 45 minutes to ___ from home to his downtown office.", "commute", ["retire", "arrange", "tidy"], "Uy va ish orasida muntazam qatnash — 'commute'."),
            ("I ___ up too late last night watching a documentary, so I'm sleepy.", "stayed", ["woke", "got", "slept"], "Tunda kechgacha uxlamasdan o'tirish — 'stay up late'."),
            ("Don't forget to ___ an alarm for 6:00 a.m.!", "set", ["put", "make", "do"], "Budilnikni sozlab qo'yish — 'set an alarm'."),
        ],
    },
    {
        "track": "vocabulary", "num": 9, "title": "📚 V9 · Housework and Household Chores",
        "rule_uz": "So'z boyligi: Uy yumushlari — do the washing-up (idish yuvmoq), do the laundry (kir yuvmoq), vacuum the carpet (changyutkichda tozalamoq), iron clothes (dazmollamoq), make the bed, take out the rubbish.",
        "questions": [
            ("Which chore uses a machine to suck dust off the carpet?", "vacuuming", ["ironing", "baking", "washing-up"], "Changyutkichda tozalash — 'vacuuming'."),
            ("After dinner, my brother and I always ___ the washing-up.", "do", ["make", "take", "put"], "Idish yuvish birikmasi 'do the washing-up' bo'ladi."),
            ("Don't leave the bedroom messy — remember to ___ your bed!", "make", ["do", "clean", "fix"], "O'rin-ko'rpani yig'ishtirish — 'make your bed'."),
        ],
    },
    {
        "track": "vocabulary", "num": 10, "title": "📚 V10 · Food, Cooking and Recipes",
        "rule_uz": "So'z boyligi: Pishirish usullari — boil (qaynatmoq), fry (qovurmoq), bake (duxovkada pishirmoq), grill (ko'mirda/grilda pishirmoq), chop (to'g'ramoq), stir (aralashtirmoq), ingredients (masalliqlar), spicy (achchiq).",
        "questions": [
            ("First, ___ the onions into small pieces with a sharp knife.", "chop", ["boil", "bake", "pour"], "Pichoqda mayda to'g'rash — 'chop'."),
            ("Bread and birthday cakes are usually cooked inside an oven — we ___ them.", "bake", ["boil", "freeze", "peel"], "Duxovkada pishirish — 'bake'."),
            ("Sugar, flour, eggs, and butter are the main ___ for this cake.", "ingredients", ["recipes", "menus", "meals"], "Taom tarkibidagi masalliqlar — 'ingredients'."),
        ],
    },
    {
        "track": "vocabulary", "num": 11, "title": "📚 V11 · Healthy Lifestyle and Fitness",
        "rule_uz": "So'z boyligi: Sog'lom turmush — balanced diet (muvozanatli ovqatlanish), work out (mashq qilmoq), keep fit (formada bo'lmoq), stretch (cho'zilmoq), avoid junk food, enough sleep, stay hydrated.",
        "questions": [
            ("Jogging three times a week helps me ___ fit.", "keep", ["do", "make", "take"], "Jismoniy formani saqlash — 'keep fit' (yoki stay fit)."),
            ("Burgers, chips, and sugary sodas are often called ___ food.", "junk", ["organic", "healthy", "fresh"], "Zararli fast-fud taomlar — 'junk food'."),
            ("Before running fast, athletes always ___ their muscles to avoid injury.", "stretch", ["skip", "gain", "rest"], "Mashqdan oldin mushaklarni qizitib cho'zish — 'stretch'."),
        ],
    },
    {
        "track": "vocabulary", "num": 12, "title": "📚 V12 · Illnesses, Symptoms and Health Problems",
        "rule_uz": "So'z boyligi: Kasallik belgilari — headache (bosh og'rig'i), sore throat (tomoq og'rig'i), cough (yo'tal), fever/temperature (isitma), flu (gripp), stomachache, prescription (retsept), recover (tuzalmoq).",
        "questions": [
            ("My throat hurts when I swallow — I have a ___ throat.", "sore", ["broken", "tall", "tired"], "Tomoq og'rishi — 'a sore throat'."),
            ("The doctor gave me a ___ so I could buy antibiotics at the pharmacy.", "prescription", ["recipe", "ticket", "receipt"], "Shifokor yozib beradigan dori retsepti — 'prescription' ('recipe' bu taom retsepti!)."),
            ("Her forehead feels very hot; she definitely has a ___.", "temperature", ["cough", "dentist", "band"], "Isitma ko'tarilishi — 'have a temperature / fever'."),
        ],
    },
    {
        "track": "vocabulary", "num": 13, "title": "📚 V13 · Travel and Holidays",
        "rule_uz": "So'z boyligi: Sayohat — book a hotel/flight (band qilmoq), pack a suitcase (chomadon yig'moq), sightseeing (diqqatga sazovor joylarni ko'rish), tour guide, souvenir, passport, luggage (yuk), delay (kechikish).",
        "questions": [
            ("Remember to ___ your hotel room early before the summer season.", "book", ["write", "pack", "drive"], "Xona yoki chiptani oldindan band qilish — 'book'."),
            ("Going around Rome to see the Colosseum and famous museums is called ___.", "sightseeing", ["packing", "commuting", "check-in"], "Diqqatga sazovor joylarni tomosha qilish — 'sightseeing'."),
            ("I bought this handmade magnet in Registan as a ___ for my friend.", "souvenir", ["luggage", "passport", "flight"], "Sayohatdan esdalik sovg'a — 'souvenir'."),
        ],
    },
    {
        "track": "vocabulary", "num": 14, "title": "📚 V14 · Transport and Public Services",
        "rule_uz": "So'z boyligi: Jamoat xizmatlari — timetable (jadval), fare (yo'l haqi), passenger (yo'lovchi), traffic jam (tirbandlik), miss a bus (avtobusga kech qolmoq), town hall (hokimiyat), fire station.",
        "questions": [
            ("Sorry I'm late — we got stuck in a huge ___ jam on the bridge.", "traffic", ["bus", "road", "car"], "Yo'ldagi avtomobil tirbandligi — 'traffic jam'."),
            ("How much is the bus ___ from the city centre to the airport?", "fare", ["salary", "fine", "tip"], "Transportdagi yo'l kira haqi — 'fare'."),
            ("If you arrive two minutes too late at the station, you will ___ the train.", "miss", ["lose", "fail", "drop"], "Poyezd yoki avtobusga ulgurmay qolish — 'miss the train'."),
        ],
    },
    {
        "track": "vocabulary", "num": 15, "title": "📚 V15 · Shopping and Consumer Goods",
        "rule_uz": "So'z boyligi: Xaridlar — department store (universam), queue (navbat), bargain (arzon yaxshi xarid), refund (pulni qaytarish), exchange (almashtirmoq), fitting room (kiyinib ko'rish xonasi), brand.",
        "questions": [
            ("These shoes don't fit properly; can I ___ them for a larger size?", "exchange", ["refund", "sell", "spend"], "Boshqa o'lchamga almashtirib olish — 'exchange'."),
            ("Where is the ___ room? I'd like to try on these trousers.", "fitting", ["waiting", "sitting", "living"], "Do'konda kiyim kiyib ko'rish xonasi — 'fitting room'."),
            ("If the jacket is damaged, you can ask the shop for a full ___.", "refund", ["bargain", "queue", "sale"], "Yaroqsiz mahsulot uchun pulni qaytarib berish — 'refund'."),
        ],
    },
    {
        "track": "vocabulary", "num": 16, "title": "📚 V16 · Money, Banking and Payments",
        "rule_uz": "So'z boyligi: Pul va bank — bank account (bank hisobi), save money (pul yig'moq), spend on (sarflamoq), lend (qarz bermoq) vs borrow (qarz olmoq), cash machine/ATM (bankomat), afford (qurbi yetmoq).",
        "questions": [
            ("Can I ___ 20 dollars from you until Friday?", "borrow", ["lend", "owe", "save"], "Kimdandir vaqtincha qarz olish — 'borrow from'; berish esa 'lend to'."),
            ("I really like that watch, but I can't ___ it right now.", "afford", ["cost", "earn", "waste"], "Moliyaviy qurbi yetish — 'afford'."),
            ("If you need cash on the street, look for the nearest ___.", "ATM", ["receipt", "wallet", "coin"], "Naqd pul beradigan bankomat — 'ATM / cash machine'."),
        ],
    },
    {
        "track": "vocabulary", "num": 17, "title": "📚 V17 · Technology and Social Media",
        "rule_uz": "So'z boyligi: Ijtimoiy tarmoqlar — upload/download, post a photo, share a link, follower (obunachi), comment, update (yangilamoq), delete (o'chirmoq), username, privacy settings (maxfiylik sozlamalari).",
        "questions": [
            ("Click here to ___ the new app onto your smartphone.", "download", ["upload", "delete", "print"], "Internetdan qurilmaga yuklab olish — 'download' (saytga yuklash esa 'upload')."),
            ("Never share private details publicly — check your ___ settings first.", "privacy", ["battery", "volume", "weather"], "Shaxsiy ma'lumotlarni yashirish sozlamalari — 'privacy settings'."),
            ("Hundreds of users left positive ___ under her English lesson video.", "comments", ["passwords", "buttons", "folders"], "Post ostida qoldiriladigan fikrlar — 'comments'."),
        ],
    },
    {
        "track": "vocabulary", "num": 18, "title": "📚 V18 · Communication and the Internet",
        "rule_uz": "So'z boyligi: Muloqot — send an email, attach a file (fayl biriktirmoq), reply to, chat online, video call, search engine (qidiruv tizimi), connection (ulanish), bookmark.",
        "questions": [
            ("Don't forget to ___ your CV file before sending the email.", "attach", ["reply", "click", "connect"], "Xatga fayl ilova qilish — 'attach a file'."),
            ("Why can't I open any websites? Oh, my Wi-Fi ___ is down.", "connection", ["keyboard", "attachment", "message"], "Internet tarmoq aloqasi — 'connection'."),
            ("Please ___ to my message as soon as you read it.", "reply", ["ask", "answer to", "tell"], "'Javob yozmoq' — 'reply to'."),
        ],
    },
    {
        "track": "vocabulary", "num": 19, "title": "📚 V19 · Entertainment and Media",
        "rule_uz": "So'z boyligi: OAV va ko'ngilochar soha — comedy, documentary (hujjatli film), cartoon, audience (tomoshabinlar), stage (sahna), episode (qism), subtitles (subtitr), review (taqriz), advertisement (reklama).",
        "questions": [
            ("A non-fiction film about nature, history, or real life is a ___.", "documentary", ["comedy", "cartoon", "thriller"], "Real hayot va faktlar haqidagi hujjatli film — 'documentary'."),
            ("I watch English movies with English ___ to improve my listening.", "subtitles", ["episodes", "reviews", "audiences"], "Ekrandagi matnli tarjima/yozuvlar — 'subtitles'."),
            ("Everyone in the theatre ___ clapped loudly at the end of the play.", "audience", ["stage", "channel", "review"], "Zaldagi tomoshabinlar jamoasi — 'audience'."),
        ],
    },
    {
        "track": "vocabulary", "num": 20, "title": "📚 V20 · Films, Music and Books",
        "rule_uz": "So'z boyligi: Kino, musiqa, kitob — novel (roman), author (muallif), chapter (bob), plot (syujet), character (qahramon), concert, lyrics (qo'shiq matni), instrument, soundtrack.",
        "questions": [
            ("The main story of a book or movie is called its ___.", "plot", ["cover", "lyrics", "chapter"], "Asar voqealar rivoji / syujeti — 'plot'."),
            ("A long fictional story published as a book is a ___.", "novel", ["poem", "newspaper", "magazine"], "Badiiy roman — 'novel'."),
            ("I love this song's melody, and the ___ are very meaningful too.", "lyrics", ["chapters", "subtitles", "authors"], "Qo'shiq so'zlari / matni — 'lyrics'."),
        ],
    },
    {
        "track": "vocabulary", "num": 21, "title": "📚 V21 · Sports and Physical Activities",
        "rule_uz": "So'z boyligi: Sport musobaqalari — score a goal (gol urmoq), win/lose a match, draw (durang), referee (hakam), stadium, team, championship, athlete, medal, beat an opponent (raqibni yengmoq).",
        "questions": [
            ("Both teams scored two goals, so the match ended in a ___.", "draw", ["win", "goal", "point"], "Hisob teng bo'lgan durang natija — 'a draw'."),
            ("Who makes sure players follow all the rules during a football game?", "the referee", ["the goalkeeper", "the fan", "the captain"], "O'yin qoidalarini nazorat qiluvchi hakam — 'referee'."),
            ("Uzbekistan ___ the opposing team 3–1 in the final!", "beat", ["won", "lost", "scored"], "'Raqib jamoani yengmoq' -> 'beat a team' ('win' esa 'match/prize' bilan ishlatiladi!)."),
        ],
    },
    {
        "track": "vocabulary", "num": 22, "title": "📚 V22 · Nature and the Environment",
        "rule_uz": "So'z boyligi: Tabiat va ekologiya — forest, valley (vodiy), desert (cho'l), ocean, pollution (ifloslanish), recycle (qayta ishlamoq), protect wildlife, plant trees, rubbish/waste (chiqindi).",
        "questions": [
            ("We should ___ glass bottles and paper instead of throwing them away.", "recycle", ["pollute", "waste", "destroy"], "Chiqindilarni qayta ishlash — 'recycle'."),
            ("Factory smoke and car exhaust cause serious air ___.", "pollution", ["protection", "nature", "valley"], "Atrof-muhit ifloslanishi — 'pollution'."),
            ("A dry, sandy area where very little rain falls is a ___.", "desert", ["jungle", "island", "valley"], "Quruq qumli cho'l — 'desert'."),
        ],
    },
    {
        "track": "vocabulary", "num": 23, "title": "📚 V23 · Weather and Climate",
        "rule_uz": "So'z boyligi: Iqlim hodisalari — thunderstorm (momaqaldiroq), lightning (chaqmoq), mild (iliq/mo'tadil), humid (nam), drought (qurg'oqchilik), flood (toshqin), forecast (ob-havo ma'lumoti), degrees Celsius.",
        "questions": [
            ("Heavy rain for three days caused a terrible ___ in the town.", "flood", ["drought", "breeze", "frost"], "Suv toshqini — 'flood'; suv tanqisligi esa 'drought'."),
            ("Let's check the weather ___ before planning our weekend trip.", "forecast", ["degree", "lightning", "climate"], "Ob-havo bashorati / ma'lumoti — 'weather forecast'."),
            ("During a ___, you see bright lightning and hear loud thunder.", "thunderstorm", ["drought", "heatwave", "mist"], "Chaqmoq va momaqaldiroqli bo'ron — 'thunderstorm'."),
        ],
    },
    {
        "track": "vocabulary", "num": 24, "title": "📚 V24 · Geography and Countries",
        "rule_uz": "So'z boyligi: Geografiya — continent (qit'a), capital city (poytaxt), border (chegara), coast (qirg'oq), island (orol), population (aholi soni), northern/southern/eastern/western.",
        "questions": [
            ("An area of land completely surrounded by water is an ___.", "island", ["ocean", "valley", "border"], "Har tomondan suv bilan o'ralgan yer — orol ('island')."),
            ("Asia is the largest ___ on Earth.", "continent", ["country", "capital", "region"], "Eng katta qit'a ('continent') — Osiyo."),
            ("Samarkand has a rich history, and Tashkent is the ___ of Uzbekistan.", "capital", ["border", "coast", "village"], "Mamlakat poytaxti — 'capital'."),
        ],
    },
    {
        "track": "vocabulary", "num": 25, "title": "📚 V25 · Cities, Buildings and Public Places",
        "rule_uz": "So'z boyligi: Shahar va binolar — skyscraper (osmono'par bino), bridge (ko'prik), square (maydon), palace (saroy), art gallery, crowded (gavjum), peaceful (osoyishta), suburbs (shahar cheti).",
        "questions": [
            ("A very tall modern building with dozens of floors is a ___.", "skyscraper", ["cottage", "castle", "bridge"], "Osmono'par baland bino — 'skyscraper'."),
            ("People live in the ___ if they want quieter streets outside the city centre.", "suburbs", ["squares", "galleries", "tunnels"], "Shahar atrofi / chetidagi turar joy hududlari — 'suburbs'."),
            ("On Saturday mornings, the market is so ___ you can barely walk.", "crowded", ["empty", "deserted", "silent"], "Odamlar bilan liq to'la, gavjum — 'crowded'."),
        ],
    },
    {
        "track": "vocabulary", "num": 26, "title": "📚 V26 · Directions and Giving Instructions",
        "rule_uz": "So'z boyligi: Yo'l ko'rsatish — go past (yonidan o'tib keting), take the second turning on the left (ikkinchi chap burilishga kiring), opposite (ro'parasida), pedestrian crossing (piyodalar o'tish joyi), follow the signs.",
        "questions": [
            ("Walk ___ the bank and you will see the school on your right.", "past", ["opposite", "under", "between"], "Biror bino yonidan o'tib ketish — 'walk past ...'."),
            ("The café is right ___ the cinema, on the other side of the street.", "opposite", ["inside", "along", "past"], "Ko'chaning narigi tomonida, ro'parada — 'opposite'."),
            ("Take the first ___ on the right after the roundabout.", "turning", ["crossing", "building", "side"], "'Birinchi burilishga kiring' — 'take the first turning'."),
        ],
    },
    {
        "track": "vocabulary", "num": 27, "title": "📚 V27 · Festivals, Celebrations and Traditions",
        "rule_uz": "So'z boyligi: Bayram va an'analar — celebrate (nishonlamoq), tradition (an'ana), fireworks (mushakbozlik), invite guests (mehmon chaqirmoq), decorate, national dish, gift/present, public holiday.",
        "questions": [
            ("At midnight on New Year's Eve, colourful ___ lit up the sky.", "fireworks", ["traditions", "guests", "dishes"], "Bayramda osmonga otiladigan mushaklar — 'fireworks'."),
            ("Navruz is an ancient spring ___ celebrated across Central Asia.", "festival", ["ticket", "uniform", "forecast"], "Xalq bayrami / sayil — 'festival'."),
            ("Families usually ___ their homes with balloons before a birthday party.", "decorate", ["celebrate", "invite", "perform"], "Uyni bezatish — 'decorate'."),
        ],
    },
    {
        "track": "vocabulary", "num": 28, "title": "📚 V28 · Experiences and Life Events",
        "rule_uz": "So'z boyligi: Hayot voqealari — be born, start school, graduate from university (universitetni bitirmoq), get married, get a driving licence, move house (ko'chib o'tmoq), win a prize, unforgettable.",
        "questions": [
            ("Next June my sister will ___ from medical university.", "graduate", ["born", "retire", "celebrate"], "Oliy o'quv yurtini tamomlash — 'graduate from university'."),
            ("After finding a bigger apartment, they decided to ___ house.", "move", ["shift", "change", "leave"], "Yangi uyga ko'chib o'tish — 'move house'."),
            ("Our trip to the mountains was truly ___ — we will remember it forever.", "unforgettable", ["boring", "ordinary", "common"], "Hech qachon unutilmaydigan — 'unforgettable'."),
        ],
    },
    {
        "track": "vocabulary", "num": 29, "title": "📚 V29 · Crime and Safety (Basic Vocabulary)",
        "rule_uz": "So'z boyligi: Xavfsizlik — thief (o'g'ri), steal (o'g'irlamoq), rob a bank (bankni talamoq), crime (jinoyat), witness (guvoh), lock the door, report to the police, emergency number.",
        "questions": [
            ("Always ___ your bicycle outside the shop so nobody can take it.", "lock", ["steal", "drop", "witness"], "Qulflab qo'yish — 'lock'."),
            ("A person who sees a crime or accident happen is called a ___.", "witness", ["thief", "robber", "officer"], "Hodisaga guvoh bo'lgan kishi — 'witness'."),
            ("Someone ___ my wallet on the crowded bus! ('took without permission')", "stole", ["robbed", "borrowed", "locked"], "Narsani o'g'irlash 'steal' (Past: stole) bo'ladi; 'rob' esa joy yoki odamni talash."),
        ],
    },
    {
        "track": "vocabulary", "num": 30, "title": "📚 V30 · Common Phrasal Verbs and Collocations",
        "rule_uz": "So'z boyligi: Muhim frazal fe'llar — look for (qidirmoq), turn on/off (yoqmoq/o'chirmoq), pick up (olib qo'ymoq/ko'tarmoq), give up (taslim bo'lmoq/tashlamoq), find out (bilib olmoq), take off (yechmoq / samolyot uchishi).",
        "questions": [
            ("I'm ___ for my glasses; have you seen them?", "looking", ["finding", "turning", "giving"], "Yo'qolgan narsani qidirish — 'look for'."),
            ("Learning English takes time, so don't ___ up!", "give", ["put", "take", "turn"], "Taslim bo'lmaslik, tashlab ketmaslik — 'don't give up'."),
            ("Please ___ off your muddy shoes before entering the room.", "take", ["put", "get", "turn"], "Kiyim yoki poyabzalni yechish — 'take off'."),
        ],
    },
]
