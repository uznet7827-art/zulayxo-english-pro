"""Pro question pack: B1 and B2 (original questions written for Zulayho Teaches English).

Each question is (prompt, correct_answer, [three wrong answers], Uzbek explanation).
"""
from __future__ import annotations

PRO_UNITS_B1_B2: dict[str, list[dict]] = {
    "intermediate-b1": [
        {
            "unit_number": 4,
            "title": "Unit 4 · Present Perfect Continuous",
            "rule_uz": (
                "Qoida: have/has been + fe'l-ing — o'tmishda boshlanib hozirgacha davom etayotgan yoki hozirgina tugagan, "
                "natijasi ko'rinib turgan harakat: I have been waiting for an hour. She's tired because she has been running."
            ),
            "questions": [
                ("I ___ for you for over an hour! Where were you?", "have been waiting", ["am waiting", "waited", "have waited since"], "Hozirgacha davom etgan harakat + davomiylik: have been waiting."),
                ("Your eyes are red. ___ you been crying?", "Have", ["Did", "Are", "Were"], "So'roq: Have you been + -ing?"),
                ("She has been ___ English since she was ten.", "learning", ["learnt", "learn", "to learn"], "has been + fe'l-ing."),
                ("It ___ all day, so the streets are wet.", "has been raining", ["has rained since", "is raining for", "rains"], "Natijasi ko'rinib turgan uzoq davom etgan harakat."),
                ("How long ___ working at this company?", "have you been", ["are you", "did you", "do you"], "Davomiylik so'rog'i: How long have you been working?"),
            ],
        },
        {
            "unit_number": 5,
            "title": "Unit 5 · Past Perfect",
            "rule_uz": (
                "Qoida: had + V3 — o'tmishdagi boshqa harakatdan OLDIN sodir bo'lgan harakat: "
                "When I arrived, the film had already started."
            ),
            "questions": [
                ("When we got to the station, the train ___.", "had already left", ["already left", "has already left", "was already leaving"], "Bekatga kelishimizdan oldin ketib bo'lgan: had already left."),
                ("She was nervous because she ___ flown before.", "had never", ["has never", "never had", "was never"], "O'tmishdagi paytgacha tajriba yo'q: had never flown."),
                ("I ___ the book before I saw the film.", "had read", ["have read", "was reading", "read had"], "Filmdan oldingi harakat: had read."),
                ("After he ___ his homework, he went out.", "had finished", ["has finished", "finishing", "had finish"], "Birinchi harakat: had + V3 (finished)."),
                ("By the time the police arrived, the thief ___.", "had escaped", ["escaped already", "has escaped", "was escape"], "'By the time' + o'tmish — Past Perfect."),
            ],
        },
        {
            "unit_number": 6,
            "title": "Unit 6 · Defining Relative Clauses",
            "rule_uz": (
                "Qoida: who — odamlar uchun, which — narsalar uchun, that — ikkalasi uchun, where — joy, whose — egalik. "
                "The man who lives next door... / The city where I was born..."
            ),
            "questions": [
                ("The woman ___ lives next door is a nurse.", "who", ["which", "where", "whose"], "Odam haqida: who."),
                ("This is the phone ___ I bought yesterday.", "which", ["who", "where", "whom"], "Narsa haqida: which (yoki that)."),
                ("That's the hotel ___ we stayed last summer.", "where", ["which", "who", "when"], "Joy: where (= in which)."),
                ("I have a friend ___ father is a pilot.", "whose", ["who", "who's", "which"], "Egalik: whose father."),
                ("Which sentence with a relative clause is correct?", "The book that you gave me is great.", ["The book that you gave me it is great.", "The book who you gave me is great.", "The book you gave it me is great."], "'that' dan keyin 'it' takrorlanmaydi."),
            ],
        },
        {
            "unit_number": 7,
            "title": "Unit 7 · Everyday Phrasal Verbs",
            "rule_uz": (
                "Qoida: Phrasal verb = fe'l + predlog/ravish, ma'nosi ko'pincha butunlay o'zgaradi: "
                "look after (g'amxo'rlik qilmoq), give up (tashlamoq), find out (bilib olmoq), turn down (rad etmoq)."
            ),
            "questions": [
                ("Can you ___ my cat while I'm on holiday?", "look after", ["look for", "look up", "look into"], "'look after' = qarab turmoq, g'amxo'rlik qilmoq."),
                ("He finally ___ smoking last year.", "gave up", ["gave in", "gave out", "gave away"], "'give up' = (odatni) tashlamoq."),
                ("I need to ___ what time the museum opens.", "find out", ["find in", "find over", "find up"], "'find out' = bilib olmoq."),
                ("She ___ the job offer because the salary was too low.", "turned down", ["turned up", "turned over", "turned on"], "'turn down' = rad etmoq."),
                ("Please ___ your coat; it's warm in here.", "take off", ["take on", "take up", "take after"], "'take off' = (kiyimni) yechmoq."),
            ],
        },
        {
            "unit_number": 8,
            "title": "Unit 8 · Modals of Deduction: must / might / can't",
            "rule_uz": (
                "Qoida: must — deyarli aniq (90%): He must be tired. might/may/could — ehtimol (50%). "
                "can't — mumkin emas, deyarli aniq inkor: That can't be true."
            ),
            "questions": [
                ("She's been working for 12 hours. She ___ be exhausted.", "must", ["can't", "mustn't", "shouldn't"], "Mantiqiy xulosa (deyarli aniq): must be."),
                ("That ___ be Tom at the door — he's in Paris this week.", "can't", ["must", "might", "should"], "Imkonsiz: can't be."),
                ("Take an umbrella. It ___ rain later.", "might", ["must", "can't", "has to"], "Ehtimol: might."),
                ("He isn't answering. He ___ be asleep, I'm not sure.", "may", ["must", "can't", "has to"], "Ishonch yo'q, ehtimol: may."),
                ("You've just eaten a huge pizza. You ___ be hungry!", "can't", ["must", "might", "should"], "Mantiqan imkonsiz: can't be hungry."),
            ],
        },
        {
            "unit_number": 9,
            "title": "Unit 9 · Third Conditional",
            "rule_uz": (
                "Qoida: If + had + V3, would have + V3 — o'tmishdagi amalga oshmagan shart va natija: "
                "If I had studied, I would have passed. (O'qimadim, shuning uchun o'tmadim.)"
            ),
            "questions": [
                ("If I ___ the alarm, I wouldn't have been late.", "had heard", ["heard", "have heard", "would hear"], "Shart qismi: If + had + V3."),
                ("If she had asked me, I ___ her.", "would have helped", ["would help", "will have helped", "had helped"], "Natija qismi: would have + V3."),
                ("We would have won if our best player ___ injured.", "hadn't been", ["wasn't", "wouldn't be", "hasn't been"], "Shart qismi inkorda: hadn't been."),
                ("What would you have done if you ___ the money?", "had lost", ["lost", "would lose", "have lost"], "Third conditional: if + had + V3."),
                ("If they had left earlier, they ___ the train.", "wouldn't have missed", ["didn't miss", "won't miss", "hadn't missed"], "Natija inkorda: wouldn't have + V3."),
            ],
        },
        {
            "unit_number": 10,
            "title": "Unit 10 · Collocations: make / do / take / have",
            "rule_uz": (
                "Qoida: make — yaratish (make a mistake, make a decision, make money); do — ish, vazifa (do homework, do business); "
                "take — take a photo, take an exam; have — have a shower, have breakfast."
            ),
            "questions": [
                ("Everyone ___ mistakes when learning a language.", "makes", ["does", "takes", "has"], "Turg'un birikma: make a mistake."),
                ("I need to ___ my homework before dinner.", "do", ["make", "take", "have"], "do homework."),
                ("Can you ___ a photo of us, please?", "take", ["make", "do", "have"], "take a photo."),
                ("It's time to ___ a decision.", "make", ["do", "take part", "have"], "make a decision."),
                ("Let's ___ a break and drink some tea.", "take", ["do", "make", "get"], "take a break."),
            ],
        },
        {
            "unit_number": 11,
            "title": "Unit 11 · Linking Words: although / despite / however",
            "rule_uz": (
                "Qoida: although + gap (ega + fe'l); despite / in spite of + ot yoki fe'l-ing; "
                "however — yangi gap boshida, keyin vergul: It was late. However, we continued."
            ),
            "questions": [
                ("___ it was raining, we went for a walk.", "Although", ["Despite", "However", "In spite"], "Keyin to'liq gap (it was raining): Although."),
                ("___ the rain, we went for a walk.", "Despite", ["Although", "However", "Even"], "Keyin ot (the rain): Despite."),
                ("The hotel was expensive. ___, it was very comfortable.", "However", ["Although", "Despite", "Because"], "Yangi gap boshida, vergul bilan: However,"),
                ("In spite of ___ tired, she finished the report.", "being", ["she was", "be", "to be"], "In spite of + fe'l-ing: being."),
                ("I stayed at home ___ I was ill.", "because", ["although", "despite", "however"], "Sabab: because."),
            ],
        },
    ],
    "upper-intermediate-b2": [
        {
            "unit_number": 4,
            "title": "Unit 4 · Advanced Passive: have something done / It is said that",
            "rule_uz": (
                "Qoida: have/get + narsa + V3 — ishni boshqaga qildirmoq: I had my hair cut. "
                "Shaxssiz passiv: It is said that... / He is believed to be..."
            ),
            "questions": [
                ("I'm going to ___ next week.", "have my car repaired", ["repair my car by someone", "have repaired my car", "have my car repair"], "Boshqaga qildirish: have + obyekt + V3."),
                ("It ___ that the company will close next year.", "is said", ["says", "is saying", "said is"], "Shaxssiz passiv: It is said that..."),
                ("The painting is believed ___ by a famous artist.", "to have been painted", ["to paint", "being painted", "to have painted"], "O'tmishdagi passiv: to have been + V3."),
                ("She got her phone ___ at a shop near the station.", "fixed", ["fix", "to fix", "fixing"], "get + obyekt + V3: got her phone fixed."),
                ("The new bridge ___ by the end of next year.", "will have been built", ["will have built", "will be building", "is building"], "Kelasi zamon tugallangan passiv: will have been + V3."),
            ],
        },
        {
            "unit_number": 5,
            "title": "Unit 5 · Future Continuous & Future Perfect",
            "rule_uz": (
                "Qoida: will be + -ing — kelajakda ma'lum paytda davom etayotgan harakat; "
                "will have + V3 — kelajakdagi paytgacha tugallangan harakat (by + vaqt)."
            ),
            "questions": [
                ("This time tomorrow, I ___ on a beach in Antalya.", "will be lying", ["will lie", "will have lain", "am lying"], "Kelajakdagi aniq paytda davom etayotgan harakat."),
                ("By 2030, she ___ her PhD.", "will have finished", ["will finish", "will be finishing", "finishes"], "'By + vaqt' — Future Perfect."),
                ("Don't call me at 8 — I ___ dinner then.", "will be having", ["will have had", "have", "had"], "Shu paytda davom etadi: will be having."),
                ("By the time you arrive, we ___ all the food!", "will have eaten", ["will eat", "are eating", "ate"], "Kelishingizgacha tugaydi: will have eaten."),
                ("___ you be using the car this evening?", "Will", ["Are", "Do", "Have"], "Future Continuous so'rog'i: Will you be using...?"),
            ],
        },
        {
            "unit_number": 6,
            "title": "Unit 6 · Reported Questions & Reporting Verbs",
            "rule_uz": (
                "Qoida: Ko'chirma so'roqda tartib darak gapdek bo'ladi: She asked where I lived (where did I live emas). "
                "Ha/yo'q so'roqlari: if/whether. Fe'llar: suggest + -ing, advise sb to, deny + -ing, promise to."
            ),
            "questions": [
                ("She asked me where ___ before moving to Tashkent.", "I lived", ["did I live", "do I live", "I do live"], "Ko'chirma so'roqda darak tartibi: where I lived."),
                ("He asked ___ I could help him.", "if", ["that", "what", "do"], "Ha/yo'q so'rog'i: if / whether."),
                ("My teacher advised me ___ more.", "to read", ["reading", "read", "that read"], "advise + kishi + to + fe'l."),
                ("He denied ___ the window.", "breaking", ["to break", "break", "that broke"], "deny + fe'l-ing."),
                ("She suggested ___ to the cinema.", "going", ["to go", "go", "us to go"], "suggest + fe'l-ing."),
            ],
        },
        {
            "unit_number": 7,
            "title": "Unit 7 · Word Formation: Prefixes & Suffixes",
            "rule_uz": (
                "Qoida: Qo'shimchalar so'z turkumini o'zgartiradi: -tion/-ment/-ness (ot), -ful/-less/-ive/-able (sifat), -ly (ravish). "
                "Inkor prefikslari: un-, im-, in-, ir-, dis-."
            ),
            "questions": [
                ("Her ___ to the project was enormous.", "contribution", ["contribute", "contributive", "contributing"], "Ot kerak (her ... was): contribution."),
                ("It's ___ to drive without a licence.", "illegal", ["unlegal", "inlegal", "dislegal"], "'legal' ning inkori: illegal."),
                ("The instructions were completely ___; nobody understood them.", "useless", ["useful", "usage", "using"], "Ma'nosi: foydasiz — useless."),
                ("He is a very ___ person; he never tells lies.", "honest", ["honesty", "dishonest", "honestly"], "Sifat kerak va ma'no ijobiy: honest."),
                ("Thank you for your ___ — you've been very patient.", "patience", ["patient", "patiently", "impatient"], "Ot kerak (your ...): patience."),
            ],
        },
        {
            "unit_number": 8,
            "title": "Unit 8 · Articles (Advanced)",
            "rule_uz": (
                "Qoida: 'the' — yagona yoki ma'lum narsa (the sun, the Nile), daryolar, okeanlar, tog' tizmalari. "
                "Artiklsiz: ko'pchilik davlatlar, shaharlar, umumiy ma'nodagi ko'plik va sanalmaydigan otlar (Life is short)."
            ),
            "questions": [
                ("___ Amazon is the largest rainforest in the world.", "The", ["A", "An", "no article"], "Mashhur geografik obyekt: the Amazon."),
                ("She wants to study ___ medicine at university.", "no article", ["the", "a", "an"], "Fan nomi umumiy ma'noda: artiklsiz."),
                ("I visited ___ United Kingdom last year.", "the", ["a", "an", "no article"], "Birlashgan davlat nomlari: the UK, the USA."),
                ("___ honesty is the best policy.", "no article", ["The", "A", "An"], "Umumiy mavhum tushuncha: artiklsiz."),
                ("He plays ___ guitar in a band.", "the", ["a", "an", "no article"], "Musiqa asbobi chalish: play the guitar."),
            ],
        },
        {
            "unit_number": 9,
            "title": "Unit 9 · Gerund vs Infinitive: Meaning Change",
            "rule_uz": (
                "Qoida: stop doing (to'xtatmoq) / stop to do (biror narsa qilish uchun to'xtamoq); "
                "remember doing (qilganini eslamoq) / remember to do (qilishni unutmaslik); try doing (sinab ko'rmoq) / try to do (harakat qilmoq)."
            ),
            "questions": [
                ("He stopped ___ because it was bad for his health.", "smoking", ["to smoke", "smoke", "smoked"], "Odatni to'xtatdi: stopped smoking."),
                ("On the way home, we stopped ___ some bread.", "to buy", ["buying", "buy", "bought"], "Non olish UCHUN to'xtadik: stopped to buy."),
                ("Please remember ___ the lights before you leave.", "to turn off", ["turning off", "turn off", "turned off"], "Qilishni unutmang (kelajak): remember to do."),
                ("I remember ___ this film as a child.", "watching", ["to watch", "watch", "to have watch"], "O'tmishdagi voqeani eslash: remember doing."),
                ("If you can't sleep, try ___ a warm glass of milk.", "drinking", ["to drink", "drink", "drunk"], "Yechim sifatida sinab ko'rish: try doing."),
            ],
        },
        {
            "unit_number": 10,
            "title": "Unit 10 · Formal Register & IELTS Writing Linkers",
            "rule_uz": (
                "Qoida: Rasmiy yozuvda: Furthermore / Moreover (qo'shimcha), Nevertheless (shunga qaramay), "
                "Consequently / As a result (natija), In contrast (qarama-qarshi), get -> obtain, buy -> purchase."
            ),
            "questions": [
                ("Choose the most formal option: Many people ___ tickets online.", "purchase", ["buy up", "grab", "pick up"], "Rasmiy uslubda: purchase."),
                ("Prices rose sharply. ___, demand fell.", "Consequently", ["Moreover", "In contrast", "Although"], "Natija: Consequently."),
                ("Public transport is cheap. ___, it reduces pollution.", "Furthermore", ["Nevertheless", "Consequently", "Despite"], "Qo'shimcha dalil: Furthermore."),
                ("The plan was risky. ___, the board approved it.", "Nevertheless", ["Furthermore", "Therefore", "For example"], "Kutilganning aksi: Nevertheless."),
                ("Urban areas are crowded. ___, rural areas are quiet.", "In contrast", ["As a result", "Moreover", "In addition"], "Qarama-qarshi solishtirish: In contrast."),
            ],
        },
        {
            "unit_number": 11,
            "title": "Unit 11 · Dependent Prepositions",
            "rule_uz": (
                "Qoida: Ba'zi sifat va fe'llar ma'lum predlog bilan keladi: interested in, good at, afraid of, depend on, "
                "responsible for, apologise for, consist of, succeed in."
            ),
            "questions": [
                ("She's very interested ___ history.", "in", ["on", "about", "at"], "interested in."),
                ("Whether we go out depends ___ the weather.", "on", ["of", "from", "at"], "depend on."),
                ("He apologised ___ being late.", "for", ["about", "of", "to"], "apologise for + -ing."),
                ("The team consists ___ eleven players.", "of", ["in", "from", "with"], "consist of."),
                ("Who is responsible ___ this mess?", "for", ["of", "about", "on"], "responsible for."),
            ],
        },
    ],
}
