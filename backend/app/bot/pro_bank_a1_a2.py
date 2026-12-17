"""Pro question pack: A1 and A2 (original questions written for Zulayho Teaches English).

Each question is (prompt, correct_answer, [three wrong answers], Uzbek explanation).
Options are shuffled when the pack is loaded, so the correct answer is not always first.
"""
from __future__ import annotations

PRO_UNITS_A1_A2: dict[str, list[dict]] = {
    "elementary-a1": [
        {
            "unit_number": 4,
            "title": "Unit 4 · There is / There are & Prepositions of Place",
            "rule_uz": (
                "Qoida: Biror narsa borligini aytish uchun birlikda 'There is', ko'plikda 'There are' ishlatiladi. "
                "Joy predloglari: in (ichida), on (ustida), under (ostida), next to (yonida), between (orasida), behind (orqasida)."
            ),
            "questions": [
                ("There ___ two cafes near my house.", "are", ["is", "be", "am"], "'two cafes' ko'plik, shuning uchun 'There are'."),
                ("There ___ a big park in our city.", "is", ["are", "be", "were"], "'a big park' birlik, shuning uchun 'There is'."),
                ("The cat is sleeping ___ the table, on the floor.", "under", ["on", "in", "between"], "Stol ostida, polda = 'under the table'."),
                ("The bank is ___ the post office and the hotel.", "between", ["next", "behind of", "among of"], "Ikki narsa orasida = 'between ... and ...'."),
                ("Is there ___ milk in the fridge?", "any", ["a", "many", "an"], "So'roq gapda sanalmaydigan ot bilan 'any' ishlatiladi."),
            ],
        },
        {
            "unit_number": 5,
            "title": "Unit 5 · Can / Can't & Abilities",
            "rule_uz": (
                "Qoida: 'can' qobiliyat va ruxsatni bildiradi. 'can' dan keyin fe'l 1-shaklda, 'to'siz keladi: I can swim. "
                "Inkori: can't (cannot). So'roq: Can you...?"
            ),
            "questions": [
                ("My little brother can ___ very fast.", "run", ["runs", "to run", "running"], "'can' dan keyin fe'l 'to'siz va -s siz keladi: can run."),
                ("___ you speak Russian? — Yes, a little.", "Can", ["Do can", "Are", "Does"], "Qobiliyat haqida so'roq: 'Can you speak...?'"),
                ("I'm sorry, I ___ come to the party tonight.", "can't", ["don't can", "not can", "am not can"], "'can' inkori faqat 'can't / cannot'."),
                ("She can play the piano, but she can't ___.", "sing", ["sings", "to sing", "singing"], "'can't' dan keyin ham fe'l 1-shaklda."),
                ("___ I open the window? It's very hot.", "Can", ["Do", "Am", "Must to"], "Ruxsat so'rash: 'Can I...?'"),
            ],
        },
        {
            "unit_number": 6,
            "title": "Unit 6 · Present Continuous",
            "rule_uz": (
                "Qoida: Present Continuous hozir, aynan shu paytda bo'layotgan harakat uchun: am/is/are + fe'l-ing. "
                "Ko'rsatkichlar: now, right now, at the moment, Look!, Listen!"
            ),
            "questions": [
                ("Look! The children ___ in the garden.", "are playing", ["play", "plays", "is playing"], "'Look!' — hozir bo'layotgan harakat, 'children' ko'plik: are playing."),
                ("I ___ my homework right now, so I can't talk.", "am doing", ["do", "doing", "does"], "'right now' — Present Continuous: I am doing."),
                ("What ___ you reading at the moment?", "are", ["do", "is", "does"], "So'roq: What + are + you + reading?"),
                ("She ___ TV now; she is sleeping.", "isn't watching", ["doesn't watch", "not watching", "don't watching"], "Inkor: is not (isn't) + watching."),
                ("Listen! Someone ___ at the door.", "is knocking", ["knocks", "knocking", "are knocking"], "'Someone' birlik, hozirgi harakat: is knocking."),
            ],
        },
        {
            "unit_number": 7,
            "title": "Unit 7 · Countable & Uncountable: some / any / much / many",
            "rule_uz": (
                "Qoida: Sanaladigan otlar (apple, book) bilan 'many', sanalmaydigan otlar (water, money, bread) bilan 'much'. "
                "'some' — darak gapda, 'any' — inkor va so'roqda."
            ),
            "questions": [
                ("How ___ money do you have?", "much", ["many", "a lot", "few"], "'money' sanalmaydi, shuning uchun 'How much'."),
                ("How ___ students are in your class?", "many", ["much", "a little", "any"], "'students' sanaladi, ko'plik: 'How many'."),
                ("I'd like ___ water, please.", "some", ["any", "many", "a"], "Darak gapda (iltimosda) 'some' ishlatiladi."),
                ("We don't have ___ bread at home.", "any", ["some", "many", "a"], "Inkor gapda 'any' ishlatiladi."),
                ("There isn't ___ sugar in my tea.", "much", ["many", "a few", "few"], "'sugar' sanalmaydi: not much."),
            ],
        },
        {
            "unit_number": 8,
            "title": "Unit 8 · Possessives: 's, my / mine",
            "rule_uz": (
                "Qoida: Egalik 's bilan bildiriladi: Ali's car. Ot oldidan: my, your, his, her, our, their. "
                "Ot o'rnida yolg'iz: mine, yours, his, hers, ours, theirs."
            ),
            "questions": [
                ("This is ___ car. He bought it last year.", "Ali's", ["Alis", "Ali", "of Ali's"], "Egalik: Ali's car."),
                ("Is this bag yours? — Yes, it's ___.", "mine", ["my", "me", "I"], "Ot yo'q bo'lsa: mine (meniki)."),
                ("They love ___ new house.", "their", ["there", "they're", "theirs"], "Ot oldidan egalik: their house."),
                ("That isn't my phone. It's ___.", "hers", ["her", "she", "her's"], "Ot o'rnida: hers (uniki, ayol)."),
                ("The ___ room is upstairs; they share it.", "children's", ["childrens'", "childrens", "children"], "'children' noto'g'ri ko'plik, egalik: children's."),
            ],
        },
        {
            "unit_number": 9,
            "title": "Unit 9 · Imperatives & Object Pronouns",
            "rule_uz": (
                "Qoida: Buyruq gap fe'lning 1-shakli bilan boshlanadi: Open the door. Inkori: Don't + fe'l. "
                "Obyekt olmoshlari: me, you, him, her, it, us, them."
            ),
            "questions": [
                ("___ the window, please. It's cold.", "Close", ["Closes", "To close", "Closing"], "Buyruq gap fe'lning 1-shakli bilan: Close."),
                ("___ touch that! It's hot.", "Don't", ["Not", "No", "Doesn't"], "Inkor buyruq: Don't + fe'l."),
                ("I know Sara. I see ___ every day.", "her", ["she", "hers", "his"], "Obyekt sifatida: her (uni, ayol)."),
                ("Can you help ___? We are lost.", "us", ["we", "our", "ours"], "Obyekt: us (bizga)."),
                ("These shoes are nice. I want to buy ___.", "them", ["they", "it", "their"], "'shoes' ko'plik, obyekt: them."),
            ],
        },
        {
            "unit_number": 10,
            "title": "Unit 10 · Be going to (Plans)",
            "rule_uz": (
                "Qoida: Oldindan rejalashtirilgan ish uchun: am/is/are + going to + fe'l. "
                "Masalan: I am going to visit my grandma tomorrow."
            ),
            "questions": [
                ("I ___ visit my grandmother this weekend.", "am going to", ["going to", "am go to", "will going to"], "Reja: I am going to + fe'l."),
                ("They ___ buy a new car next month.", "are going to", ["is going to", "going", "are go to"], "'They' bilan: are going to."),
                ("What ___ you going to do after school?", "are", ["do", "will", "is"], "So'roq: What are you going to do?"),
                ("She ___ going to study tonight; she's tired.", "isn't", ["doesn't", "not", "don't"], "Inkor: is not (isn't) going to."),
                ("Look at those dark clouds! It ___ rain.", "is going to", ["going to", "goes to", "are going to"], "Ko'rinib turgan dalilga asoslangan bashorat: is going to."),
            ],
        },
        {
            "unit_number": 11,
            "title": "Unit 11 · Question Words & Word Order",
            "rule_uz": (
                "Qoida: So'roq so'zlari: What (nima), Where (qayerda), When (qachon), Who (kim), Why (nega), How (qanday). "
                "Tartib: So'roq so'zi + yordamchi fe'l + ega + asosiy fe'l: Where do you live?"
            ),
            "questions": [
                ("___ do you live? — In Bukhara.", "Where", ["When", "Who", "What time"], "Joy haqida: Where."),
                ("___ is your birthday? — In May.", "When", ["Where", "Who", "Which of"], "Vaqt haqida: When."),
                ("___ is that man? — He's my teacher.", "Who", ["What", "Whose of", "Where"], "Shaxs haqida: Who."),
                ("Which question about the lesson time is correct?", "What time does the lesson start?", ["What time the lesson starts?", "What time starts the lesson does?", "What time does start the lesson?"], "Tartib: So'roq so'zi + does + ega + fe'l."),
                ("___ are you sad? — Because I lost my keys.", "Why", ["How", "What", "When"], "Sabab haqida: Why — javob 'Because...' bilan."),
            ],
        },
    ],
    "pre-intermediate-a2": [
        {
            "unit_number": 4,
            "title": "Unit 4 · Will vs Be going to",
            "rule_uz": (
                "Qoida: 'will' — gapirayotgan paytda qabul qilingan qaror, va'da, taxmin: I'll help you. "
                "'be going to' — oldindan qilingan reja yoki aniq dalilga asoslangan bashorat."
            ),
            "questions": [
                ("The phone is ringing. — Don't worry, I ___ answer it.", "will", ["am going to", "going to", "am answer"], "Shu zahoti qabul qilingan qaror: I'll (will) answer."),
                ("We ___ travel to Turkey in July. We booked the tickets last week.", "are going to", ["will to", "going", "are will"], "Oldindan reja (chipta olingan): are going to."),
                ("I think it ___ be sunny tomorrow.", "will", ["is going", "goes to", "is"], "'I think' + shaxsiy taxmin: will."),
                ("I promise I ___ tell anyone your secret.", "won't", ["am not going", "don't", "not will"], "Va'da: will / won't."),
                ("Be careful! You ___ fall off that ladder!", "are going to", ["will going to", "go to", "are fall"], "Ko'rinib turgan xavf: are going to."),
            ],
        },
        {
            "unit_number": 5,
            "title": "Unit 5 · Must / Have to / Should",
            "rule_uz": (
                "Qoida: must — so'zlovchining kuchli fikri yoki qoida; have to — tashqi majburiyat; "
                "should — maslahat. mustn't = taqiqlangan; don't have to = shart emas."
            ),
            "questions": [
                ("You ___ smoke here. It's forbidden.", "mustn't", ["don't have to", "shouldn't to", "needn't to"], "Taqiq: mustn't."),
                ("Tomorrow is Sunday, so I ___ get up early.", "don't have to", ["mustn't", "haven't to", "must not to"], "Majburiyat yo'q (shart emas): don't have to."),
                ("You look tired. You ___ go to bed early.", "should", ["must to", "have", "should to"], "Maslahat: should + fe'l."),
                ("In Uzbekistan, drivers ___ drive on the right.", "have to", ["has to", "should to", "must to"], "Qonun bo'yicha majburiyat: have to (drivers — ko'plik)."),
                ("She ___ wear a uniform at her new job.", "has to", ["have to", "must to", "has"], "3-shaxs birlik: has to."),
            ],
        },
        {
            "unit_number": 6,
            "title": "Unit 6 · Adverbs of Frequency & Adjective vs Adverb",
            "rule_uz": (
                "Qoida: always, usually, often, sometimes, never asosiy fe'ldan oldin, 'to be' dan keyin keladi: "
                "She is always late / He never eats meat. Sifat otni, ravish fe'lni tasvirlaydi: quick -> quickly, good -> well."
            ),
            "questions": [
                ("Which sentence about being on time is correct?", "She is always on time.", ["She always is on time.", "Always she is on time.", "She is on time always is."], "'to be' dan keyin: is always."),
                ("Which sentence about a morning habit is correct?", "I usually drink tea in the morning.", ["I drink usually tea in the morning.", "Usually I drink tea usually.", "I drink tea usually in the morning always."], "Asosiy fe'ldan oldin: usually drink."),
                ("He drives very ___. I feel safe with him.", "carefully", ["careful", "care", "carefulness"], "Fe'lni (drives) ravish tasvirlaydi: carefully."),
                ("You speak English very ___!", "well", ["good", "goodly", "best"], "'good' ning ravishi — 'well'."),
                ("The test was ___; everyone passed.", "easy", ["easily", "ease", "easier than"], "'to be' dan keyin sifat: was easy."),
            ],
        },
        {
            "unit_number": 7,
            "title": "Unit 7 · Gerund or Infinitive (Basic)",
            "rule_uz": (
                "Qoida: enjoy, finish, mind, avoid dan keyin fe'l-ing: I enjoy reading. "
                "want, decide, hope, need, would like dan keyin to + fe'l: I want to learn."
            ),
            "questions": [
                ("I enjoy ___ English films.", "watching", ["to watch", "watch", "watched"], "'enjoy' + fe'l-ing."),
                ("She decided ___ a new job.", "to find", ["finding", "find", "found"], "'decide' + to + fe'l."),
                ("Have you finished ___ your essay?", "writing", ["to write", "write", "wrote"], "'finish' + fe'l-ing."),
                ("Would you like ___ some tea?", "to have", ["having", "have", "had"], "'would like' + to + fe'l."),
                ("Do you mind ___ the door?", "closing", ["to close", "close", "closed"], "'mind' + fe'l-ing."),
            ],
        },
        {
            "unit_number": 8,
            "title": "Unit 8 · Present Perfect: for / since, already / yet",
            "rule_uz": (
                "Qoida: have/has + V3. 'for' — davomiylik (for two years), 'since' — boshlanish nuqtasi (since 2020). "
                "'already' — darak gapda, 'yet' — inkor va so'roq gap oxirida."
            ),
            "questions": [
                ("I have lived in Tashkent ___ 2019.", "since", ["for", "from", "during"], "Boshlanish nuqtasi (yil): since."),
                ("She has worked here ___ five years.", "for", ["since", "during", "ago"], "Davomiylik: for five years."),
                ("Have you finished your homework ___?", "yet", ["already", "still", "since"], "So'roq gap oxirida: yet."),
                ("Don't worry, I have ___ booked the hotel.", "already", ["yet", "since", "ever yet"], "Darak gapda allaqachon: already."),
                ("He ___ never been to London.", "has", ["have", "is", "did"], "3-shaxs birlik: has + V3."),
            ],
        },
        {
            "unit_number": 9,
            "title": "Unit 9 · Too & Enough",
            "rule_uz": (
                "Qoida: too + sifat = haddan tashqari (salbiy): too hot. "
                "sifat + enough = yetarli: old enough. enough + ot: enough money."
            ),
            "questions": [
                ("This coffee is ___ hot to drink.", "too", ["enough", "very enough", "so much"], "Haddan tashqari (ichib bo'lmaydi): too hot."),
                ("He isn't old ___ to drive a car.", "enough", ["too", "much", "so"], "Sifat + enough: old enough."),
                ("We don't have ___ time to finish today.", "enough", ["too", "too much", "very"], "enough + ot: enough time."),
                ("These shoes are ___ small for me.", "too", ["enough", "very much", "so many"], "Juda kichik (kiyib bo'lmaydi): too small."),
                ("Is the room big ___ for ten people?", "enough", ["too", "so", "much"], "Sifatdan keyin: big enough."),
            ],
        },
        {
            "unit_number": 10,
            "title": "Unit 10 · Prepositions of Time: in / on / at",
            "rule_uz": (
                "Qoida: at — soat va aniq payt (at 5 o'clock, at night); on — kun va sana (on Monday, on 5 May); "
                "in — oy, yil, fasl, kun qismi (in July, in 2024, in the morning)."
            ),
            "questions": [
                ("The lesson starts ___ 9 o'clock.", "at", ["in", "on", "by at"], "Soat bilan: at."),
                ("My birthday is ___ March.", "in", ["on", "at", "by"], "Oy bilan: in."),
                ("We have a test ___ Friday.", "on", ["in", "at", "by"], "Hafta kuni bilan: on."),
                ("I usually read ___ the evening.", "in", ["at", "on", "by"], "Kun qismi: in the evening."),
                ("Many shops are closed ___ night.", "at", ["in", "on", "by"], "Turg'un ibora: at night."),
            ],
        },
        {
            "unit_number": 11,
            "title": "Unit 11 · Used to",
            "rule_uz": (
                "Qoida: 'used to + fe'l' — o'tmishdagi odat yoki holat, hozir yo'q: I used to play football. "
                "Inkor va so'roqda: didn't use to / Did you use to...?"
            ),
            "questions": [
                ("When I was a child, I ___ climb trees.", "used to", ["use to", "was used to", "used"], "O'tmishdagi odat: used to + fe'l."),
                ("She ___ like vegetables, but now she loves them.", "didn't use to", ["didn't used to", "used not like", "wasn't use to"], "Inkor: didn't use to."),
                ("Did you ___ live in Samarkand?", "use to", ["used to", "using to", "uses to"], "So'roq: Did you use to...?"),
                ("There ___ be a cinema here, but now it's a bank.", "used to", ["use to", "was used", "used be"], "O'tmishdagi holat: There used to be."),
                ("My father used to ___ a lot, but he stopped.", "smoke", ["smoking", "smoked", "smokes"], "'used to' dan keyin fe'l 1-shaklda."),
            ],
        },
    ],
}
