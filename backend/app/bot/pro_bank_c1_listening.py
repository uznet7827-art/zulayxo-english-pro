"""Pro question pack: C1 and Listening (original questions written for Zulayho Teaches English).

Listening units use short transcripts in the IELTS Listening style (form completion,
directions, academic talks, speaker attitude). Each question is
(prompt, correct_answer, [three wrong answers], Uzbek explanation).
"""
from __future__ import annotations

PRO_UNITS_C1_LISTENING: dict[str, list[dict]] = {
    "advanced-c1": [
        {
            "unit_number": 4,
            "title": "Unit 4 · Academic Collocations",
            "rule_uz": (
                "Qoida: C1 va IELTS Writing'da so'zlar tabiiy juftliklarda keladi: conduct research, pose a threat, "
                "draw a conclusion, play a crucial role, reach a consensus, raise awareness."
            ),
            "questions": [
                ("Scientists ___ extensive research into the effects of sleep.", "conducted", ["made", "did up", "took"], "Turg'un birikma: conduct research."),
                ("Plastic waste ___ a serious threat to marine life.", "poses", ["makes up", "gives", "puts"], "pose a threat."),
                ("From the data, we can ___ several conclusions.", "draw", ["pull", "make up", "take out"], "draw a conclusion."),
                ("Teachers play a ___ role in shaping children's values.", "crucial", ["heavy", "strong", "high"], "play a crucial role."),
                ("The campaign aims to ___ awareness of mental health.", "raise", ["rise", "lift up", "grow"], "raise awareness ('rise' o'timsiz fe'l)."),
            ],
        },
        {
            "unit_number": 5,
            "title": "Unit 5 · Subjunctive & Formal Structures",
            "rule_uz": (
                "Qoida: Rasmiy uslubda essential, vital, recommend, insist, suggest + that + ega + fe'lning oddiy shakli: "
                "It is essential that he be present. They insisted that she leave. 'It's high time + Past Simple' — allaqachon vaqti keldi."
            ),
            "questions": [
                ("It is essential that every candidate ___ on time.", "arrive", ["arrives", "will arrive", "arrived"], "Subjunctive: that + ega + fe'lning oddiy shakli (arrive)."),
                ("The doctor recommended that he ___ more exercise.", "take", ["takes", "took", "taking"], "recommend that + subjunctive: take."),
                ("It's high time we ___ action on climate change.", "took", ["take", "will take", "have taken"], "It's high time + Past Simple."),
                ("They insisted that the meeting ___ postponed.", "be", ["is", "was being", "will be"], "insist that + be (passiv subjunctive)."),
                ("I'd rather you ___ smoke in the house.", "didn't", ["don't", "won't", "not"], "I'd rather + boshqa shaxs + Past Simple: didn't."),
            ],
        },
        {
            "unit_number": 6,
            "title": "Unit 6 · Hedging & Academic Tone",
            "rule_uz": (
                "Qoida: Ilmiy uslubda qat'iy da'volar yumshatiladi: It appears that..., tends to, may suggest, "
                "is likely to, to some extent. 'Proves' o'rniga 'suggests', 'always' o'rniga 'generally'."
            ),
            "questions": [
                ("Choose the best academic sentence.", "The results suggest that diet may affect memory.", ["The results prove diet always changes memory.", "Diet totally changes memory, obviously.", "Everyone knows diet changes memory."], "Hedging: suggest, may."),
                ("Older adults ___ to be more cautious with new technology.", "tend", ["are always", "must", "do always"], "Umumlashtirishni yumshatish: tend to."),
                ("It ___ that the policy has had a positive effect.", "appears", ["proves", "is sure", "knows"], "It appears that... — yumshatilgan xulosa."),
                ("Prices are ___ to rise further next year.", "likely", ["certainly sure", "possible", "probable to"], "be likely to + fe'l."),
                ("The theory is correct ___, but it has limitations.", "to some extent", ["at all", "for always", "in no way"], "Qisman to'g'ri: to some extent."),
            ],
        },
        {
            "unit_number": 7,
            "title": "Unit 7 · Participle Clauses & Nominalisation",
            "rule_uz": (
                "Qoida: Participle clause gapni qisqartiradi: Having finished the report, she left (hisobotni tugatib, ketdi). "
                "Nominalisation — fe'lni otga aylantirish: 'prices increased' -> 'the increase in prices'."
            ),
            "questions": [
                ("___ the report, she submitted it to her manager.", "Having finished", ["Finished", "To finish", "Have finished"], "Avval tugatib, keyin: Having + V3."),
                ("___ in 1889, the Eiffel Tower attracts millions of visitors.", "Built", ["Building", "Having built", "To build"], "Passiv ma'no (qurilgan): Built."),
                ("___ the bus, I saw my old teacher.", "While waiting for", ["Waited for", "While waited", "Wait for"], "Bir vaqtdagi harakat: While + -ing."),
                ("Choose the nominalised version of 'Unemployment rose sharply.'", "There was a sharp rise in unemployment.", ["Unemployment was rising sharply up.", "A sharp unemployment rose.", "Sharply rose the unemployment."], "rise (fe'l) -> a rise in (ot)."),
                ("___ by the noise, the baby started crying.", "Frightened", ["Frightening", "Having frightened", "Frighten"], "Passiv ma'no (qo'rqitilgan): Frightened."),
            ],
        },
        {
            "unit_number": 8,
            "title": "Unit 8 · Native Idioms II",
            "rule_uz": (
                "Qoida: Idiomalar so'zma-so'z tarjima qilinmaydi: a blessing in disguise (yashirin baraka), "
                "cut corners (ishni chala qilmoq), the last straw (sabr kosasi to'lishi), on the fence (ikkilanib turmoq)."
            ),
            "questions": [
                ("Losing that job was a blessing in ___; I found a much better one.", "disguise", ["secret", "hiding", "costume"], "a blessing in disguise — avval yomon tuyulgan, keyin foydali bo'lgan narsa."),
                ("The builders ___ corners, and now the roof leaks.", "cut", ["broke", "turned", "made"], "cut corners — pul/vaqt tejash uchun ishni chala qilmoq."),
                ("His rude comment was the last ___; she quit the next day.", "straw", ["drop", "stone", "line"], "the last straw — sabr kosasini to'ldirgan oxirgi narsa."),
                ("I'm still on the ___ about whether to move abroad.", "fence", ["wall", "edge", "line"], "on the fence — qaror qilolmay ikkilanmoq."),
                ("Don't worry about the test; it'll be a piece of ___.", "cake", ["bread", "pie", "sugar"], "a piece of cake — juda oson."),
            ],
        },
        {
            "unit_number": 9,
            "title": "Unit 9 · Phrasal Verbs II (C1)",
            "rule_uz": (
                "Qoida: C1 darajadagi phrasal verb'lar: come up with (o'ylab topmoq), bring about (sabab bo'lmoq), "
                "phase out (bosqichma-bosqich to'xtatmoq), rule out (inkor etmoq, istisno qilmoq), carry out (amalga oshirmoq)."
            ),
            "questions": [
                ("We need to ___ a solution before Friday.", "come up with", ["come down with", "come across", "come round to"], "come up with — o'ylab topmoq."),
                ("The new law ___ major changes in education.", "brought about", ["brought up", "brought down", "brought round"], "bring about — sabab bo'lmoq, olib kelmoq."),
                ("The government plans to ___ petrol cars by 2035.", "phase out", ["phase in", "put off", "set up"], "phase out — bosqichma-bosqich to'xtatmoq."),
                ("Police have not ___ the possibility of murder.", "ruled out", ["ruled over", "turned out", "left over"], "rule out — istisno qilmoq."),
                ("The experiment was ___ by a team of experts.", "carried out", ["carried on", "carried off", "carried away"], "carry out — amalga oshirmoq."),
            ],
        },
        {
            "unit_number": 10,
            "title": "Unit 10 · Word Formation (C1)",
            "rule_uz": (
                "Qoida: C1 so'z yasash: -ity, -ance/-ence, -ism, -ise/-ize; inkor prefikslar mis-, over-, under-. "
                "Masalan: rely -> reliability, persist -> persistence, modern -> modernise."
            ),
            "questions": [
                ("The ___ of the data has been questioned by experts.", "reliability", ["reliable", "reliance on", "relying"], "Ot kerak: reliability (ishonchlilik)."),
                ("Success in research requires great ___.", "persistence", ["persistent", "persist", "persistently"], "Ot kerak: persistence."),
                ("The factory needs to ___ its equipment.", "modernise", ["modernity", "modernly", "modernism"], "Fe'l kerak: modernise."),
                ("I'm afraid you have ___ my words; I meant something else.", "misinterpreted", ["overinterpreted", "uninterpreted", "disinterpreted"], "Noto'g'ri tushunmoq: misinterpret."),
                ("Many workers feel ___ and overworked.", "underpaid", ["overpaid", "mispaid", "dispaid"], "Kam haq to'lanadigan: underpaid."),
            ],
        },
        {
            "unit_number": 11,
            "title": "Unit 11 · Key Word Transformations",
            "rule_uz": (
                "Qoida: Cambridge C1 'key word transformation' — ma'noni saqlagan holda gapni boshqacha tuzish. "
                "Masalan: 'I regret not studying' = 'I wish I had studied'."
            ),
            "questions": [
                ("'I regret not studying harder.' = I wish I ___ harder.", "had studied", ["studied", "would study", "have studied"], "O'tmishdagi afsus: wish + Past Perfect."),
                ("'It wasn't necessary for you to bring food.' = You ___ food.", "needn't have brought", ["mustn't have brought", "didn't need bring", "needn't bring"], "Qilingan, lekin keraksiz edi: needn't have + V3."),
                ("'They say he is very rich.' = He ___ very rich.", "is said to be", ["says to be", "is saying to be", "said is"], "Shaxsli passiv: He is said to be..."),
                ("'As soon as I arrived, it started to rain.' = No sooner ___ than it started to rain.", "had I arrived", ["I had arrived", "did I arrive", "I arrived"], "Inversiya: No sooner had I arrived than..."),
                ("'It's possible that she forgot.' = She ___ forgotten.", "may have", ["must have", "can't have", "should have"], "O'tmishdagi ehtimol: may have + V3."),
            ],
        },
    ],
    "listening-lab": [
        {
            "unit_number": 4,
            "title": "Unit 4 · Shopping & Prices",
            "rule_uz": (
                "Qoida: Tinglashda narx, chegirma va o'zgartirishlarga e'tibor bering. Gapiruvchi ko'pincha avval bitta raqamni aytib, "
                "keyin uni tuzatadi (‘actually...’, ‘sorry, I mean...’) — to'g'ri javob oxirgi aytilgani."
            ),
            "questions": [
                ("Transcript: 'The jacket was 80 dollars, but today there's a 25 percent discount.' — How much is it today?", "60 dollars", ["55 dollars", "80 dollars", "25 dollars"], "80 ning 25 foizi 20, 80 − 20 = 60."),
                ("Transcript: 'I'd like two coffees... actually, make that three, and one tea.' — How many coffees?", "three", ["two", "four", "one"], "'actually, make that three' — tuzatilgan raqam to'g'ri."),
                ("Transcript: 'Card payments only over ten pounds; below that, cash please.' — A 7-pound item must be paid by...", "cash", ["card", "cheque", "phone only"], "10 funtdan kam — naqd pul."),
                ("Transcript: 'Buy one, get one free on all T-shirts.' — If you buy 2 T-shirts, you pay for...", "one T-shirt", ["two T-shirts", "none", "half a T-shirt"], "'Buy one, get one free' — bittasiga to'laysiz."),
                ("Transcript: 'The shop opens at nine on weekdays, but at ten on Saturdays.' — What time does it open on Saturday?", "10:00", ["9:00", "9:30", "11:00"], "Shanba kuni — o'nda."),
            ],
        },
        {
            "unit_number": 5,
            "title": "Unit 5 · Directions & Places (Map Labelling)",
            "rule_uz": (
                "Qoida: Xarita topshiriqlarida yo'nalish so'zlari muhim: opposite (ro'parasida), next to (yonida), "
                "on the corner (burchakda), go past (yonidan o'tib), turn left/right."
            ),
            "questions": [
                ("Transcript: 'The library is opposite the bank.' — Where is the library?", "across from the bank", ["inside the bank", "behind the bank", "next to the bank"], "opposite = ro'parasida (across from)."),
                ("Transcript: 'Go past the museum and take the second left.' — After the museum you...", "turn at the second street on the left", ["turn at the first street on the left", "turn right", "go into the museum"], "second left = chapdagi ikkinchi ko'cha."),
                ("Transcript: 'The café is on the corner of Park Road and High Street.' — The café is...", "where two streets meet", ["in the middle of Park Road", "inside the park", "far from High Street"], "on the corner — ikki ko'cha kesishgan joyda."),
                ("Transcript: 'The toilets are at the far end of the hall, just past the lifts.' — The toilets are...", "after the lifts", ["before the lifts", "inside the lifts", "at the entrance"], "just past = sal o'tib."),
                ("Transcript: 'Car park B is closed, so please use car park C behind the stadium.' — Where should visitors park?", "behind the stadium", ["car park B", "in front of the stadium", "on the street"], "B yopiq, C — stadion orqasida."),
            ],
        },
        {
            "unit_number": 6,
            "title": "Unit 6 · Phone Messages & Appointments (Form Completion)",
            "rule_uz": (
                "Qoida: IELTS 1-bo'limda ism, raqam va sana harflab aytiladi. 'double' — ikki marta takrorlanadi (double seven = 77), "
                "'oh' — nolni bildiradi. Ko'chirib yozishda imloga e'tibor bering."
            ),
            "questions": [
                ("Transcript: 'My phone number is oh-seven-seven, double five, three-two-one.' — Write the number.", "0775 5321", ["07753 321", "0775 321", "077 55 3 21 1"], "oh = 0, double five = 55: 0775 5321."),
                ("Transcript: 'My surname is Karimova — K-A-R-I-M-O-V-A.' — The surname is...", "Karimova", ["Carimova", "Karimova-A", "Karimowa"], "Harflab aytilgan imlo: K-A-R-I-M-O-V-A."),
                ("Transcript: 'Can we move the appointment from Tuesday to Thursday, same time?' — The new day is...", "Thursday", ["Tuesday", "Wednesday", "Friday"], "Yangi kun: Thursday."),
                ("Transcript: 'The appointment is at quarter to three.' — What time is it?", "2:45", ["3:15", "3:45", "2:15"], "quarter to three = uchga chorak qoldi = 2:45."),
                ("Transcript: 'Please arrive 15 minutes early; the session starts at 10:30.' — When should you arrive?", "10:15", ["10:30", "10:45", "10:00"], "10:30 dan 15 daqiqa oldin = 10:15."),
            ],
        },
        {
            "unit_number": 7,
            "title": "Unit 7 · Campus & University Life (IELTS Section 3)",
            "rule_uz": (
                "Qoida: 3-bo'limda ikki-uch talaba suhbatlashadi. Kim nima deyayotganiga va kelishilgan yakuniy qarorga e'tibor bering: "
                "dastlabki taklif ko'pincha keyin o'zgaradi."
            ),
            "questions": [
                ("Transcript: A: 'Shall we do the survey online?' B: 'Hmm, response rates are low. Let's do face-to-face interviews.' A: 'OK, agreed.' — They decide to use...", "face-to-face interviews", ["an online survey", "a phone survey", "both methods"], "Yakuniy kelishuv: face-to-face interviews."),
                ("Transcript: 'The essay deadline was the 10th, but the tutor has extended it by a week.' — New deadline?", "the 17th", ["the 10th", "the 3rd", "the 14th"], "10 + 7 = 17."),
                ("Transcript: 'I'll write the introduction, and you can do the literature review, Sam.' — Who writes the literature review?", "Sam", ["the speaker", "the tutor", "both of them"], "'you can do the literature review, Sam' — Sam."),
                ("Transcript: 'The library is usually open until ten, but during exams it stays open all night.' — During exams the library...", "never closes", ["closes at ten", "closes early", "is closed"], "all night = tun bo'yi ochiq."),
                ("Transcript: 'Our main problem was the small sample — only 20 people.' — What was the weakness?", "too few participants", ["too many questions", "no tutor support", "a late deadline"], "small sample = ishtirokchilar kam."),
            ],
        },
        {
            "unit_number": 8,
            "title": "Unit 8 · Academic Lectures (IELTS Section 4)",
            "rule_uz": (
                "Qoida: 4-bo'lim — bitta ma'ruzachi. Signal so'zlar ma'ruza tuzilishini ko'rsatadi: firstly, another factor, "
                "however, to sum up. Raqamlar va sabab-oqibatni aniq eshiting."
            ),
            "questions": [
                ("Transcript: 'Bees are vital because around one third of the food we eat depends on pollination.' — What fraction depends on pollination?", "about one third", ["about one half", "about a quarter", "almost all"], "one third = uchdan bir."),
                ("Transcript: 'The main cause of the decline was not disease, as many believed, but habitat loss.' — The main cause was...", "habitat loss", ["disease", "climate", "hunting"], "'not disease... but habitat loss' — asosiy sabab."),
                ("Transcript: 'To sum up, early urban planning focused on transport, not housing.' — Early planning focused on...", "transport", ["housing", "parks", "schools"], "'focused on transport, not housing'."),
                ("Transcript: 'The population doubled between 1950 and 2000, from 3 to 6 million.' — Population in 2000?", "6 million", ["3 million", "9 million", "12 million"], "doubled: 3 -> 6 million."),
                ("Transcript: 'However, recent studies challenge this traditional view.' — The speaker is about to present...", "a different opinion", ["an example of the same view", "a summary", "a definition"], "'However... challenge' — qarama-qarshi fikr keladi."),
            ],
        },
        {
            "unit_number": 9,
            "title": "Unit 9 · Numbers, Dates & Spelling Traps",
            "rule_uz": (
                "Qoida: Raqamlar tuzog'i: fifteen (15) va fifty (50) urg'usi farq qiladi; sanalar 'the third of May' yoki 'May the third'. "
                "IELTS javob varag'ida raqamlarni raqam bilan yozish mumkin."
            ),
            "questions": [
                ("Transcript: 'The room number is fifteen — that's one-five.' — Room number?", "15", ["50", "51", "105"], "one-five = 15."),
                ("Transcript: 'The course starts on the twenty-first of September.' — Start date?", "21 September", ["20 September", "1 September", "21 November"], "twenty-first = 21."),
                ("Transcript: 'The fee is two hundred and forty pounds per term.' — Fee per term?", "£240", ["£204", "£2,040", "£24"], "two hundred and forty = 240."),
                ("Transcript: 'The postcode is S-W-nine, three-A-B.' — Postcode?", "SW9 3AB", ["SW93 AB", "S9W 3AB", "SW9 38B"], "Harf-raqamlar tartibida: SW9 3AB."),
                ("Transcript: 'The bus leaves every twenty minutes, starting at 7:10.' — When is the second bus?", "7:30", ["7:20", "7:40", "7:10"], "7:10 + 20 daqiqa = 7:30."),
            ],
        },
        {
            "unit_number": 10,
            "title": "Unit 10 · Speaker Attitude & Inference",
            "rule_uz": (
                "Qoida: Ba'zan javob to'g'ridan-to'g'ri aytilmaydi — ohang va so'zlardan xulosa qilinadi: "
                "'I suppose it was OK' (unchalik yoqmagan), 'I couldn't have asked for more' (juda mamnun)."
            ),
            "questions": [
                ("Transcript: 'The hotel? Well... I suppose it was OK for one night.' — How did the speaker feel?", "not very impressed", ["delighted", "angry", "excited"], "'I suppose it was OK' — unchalik yoqmagan."),
                ("Transcript: 'The staff were amazing. I couldn't have asked for more.' — The speaker is...", "very satisfied", ["disappointed", "unsure", "bored"], "'couldn't have asked for more' — juda mamnun."),
                ("Transcript: 'I'd love to come, but I've got an exam the next morning.' — Will the speaker come?", "probably not", ["definitely yes", "yes, after the exam", "he is the organiser"], "'I'd love to, but...' — muloyim rad."),
                ("Transcript: 'Another meeting? That's the third one this week!' — The speaker feels...", "annoyed", ["pleased", "relieved", "grateful"], "Norozilik ohangi: annoyed."),
                ("Transcript: 'Honestly, the lecture went way over my head.' — The speaker means the lecture was...", "too difficult to understand", ["too easy", "very funny", "too short"], "go over someone's head — tushunib bo'lmaydigan darajada qiyin."),
            ],
        },
    ],
}
