from __future__ import annotations

import json
from ..database import db_session

ENGLISH_PRO_CURRICULUM = [
    {
        "slug": "native-idioms-phrasals",
        "title": "💬 Native Idioms & Phrasal Verbs",
        "description": "British Council & C1 Advanced darajasidagi jonli iboralar va fe'lli birikmalar",
        "sort_order": 1,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Phrasal Verbs in Action",
                "questions": [
                    (
                        "Due to poor ticket sales, the organizers were forced to ___ the music festival.",
                        ["call off", "call on", "call out", "put off by"],
                        0,
                        "'call off' = bekor qilmoq (cancel). 'put off' esa vaqtincha kechiktirmoq degani.",
                    ),
                    (
                        "I honestly don't know how she manages to ___ his constant complaints every day.",
                        ["put up with", "face up to", "catch up on", "make up for"],
                        0,
                        "'put up with' = yoqimsiz holat yoki xulqqa sabr bilan chidamoq (tolerate).",
                    ),
                    (
                        "Negotiations broke down completely, so both teams had to ___ their backup plan.",
                        ["fall back on", "carry out", "phase out", "press ahead"],
                        0,
                        "'fall back on' = reja ishlamay qolganda zaxira variantiga tayanmoq.",
                    ),
                    (
                        "The spokesperson tried to ___ the severity of the data breach during the press briefing.",
                        ["gloss over", "stamp out", "draw out", "bring about"],
                        0,
                        "'gloss over' = jiddiy xato yoki muammoni xaspo‘shlab, yuzaki ko‘rsatishga urinmoq.",
                    ),
                    (
                        "After six months of nonstop deadlines, I need a quiet week by the sea to ___.",
                        ["wind down", "spruce up", "knuckle under", "tide over"],
                        0,
                        "'wind down' = og‘ir ish yoki stressdan keyin sekin dam olib tinchlanmoq.",
                    ),
                    (
                        "Working sixty hours a week without rest will eventually ___ your concentration.",
                        ["tell on", "wear off", "knock back", "break into"],
                        0,
                        "'tell on' (C1 ma'nosi) = vaqt o‘tishi bilan sog‘liq yoki samaradorlikka salbiy ta'sir ko‘rsatmoq.",
                    ),
                    (
                        "We need to ___ an innovative marketing strategy before Friday's board meeting.",
                        ["come up with", "catch up with", "keep up with", "run out of"],
                        0,
                        "'come up with' = yangi g‘oya, yechim yoki reja o‘ylab topmoq.",
                    ),
                    (
                        "Employees decided to ___ against unfair scheduling and demand clearer contracts.",
                        ["rise up", "knuckle down", "give in", "back out"],
                        0,
                        "'rise up against' = adolatsiz tartibga qarshi bosh ko‘tarmoq / norozilik bildirmoq.",
                    ),
                    (
                        "The real reason behind the delay finally ___ when the audit was published.",
                        ["came out", "turned off", "brought up", "made out"],
                        0,
                        "'come out' = yashirin haqiqat yoki fakt oxir-oqibat oshkor bo‘lmoq.",
                    ),
                    (
                        "Could you lend me some cash until Monday just to ___ over the weekend?",
                        ["tide me", "hold me", "push me", "keep me"],
                        0,
                        "'tide someone over' = qiyin paytda keyingi maosh/imkoniyatgacha yetib turishiga ko‘maklashmoq.",
                    ),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Real C1 Workplace & Daily Idioms",
                "questions": [
                    (
                        "When asked who leaked the confidential report, Sam completely ___ and refused to speak.",
                        ["clammed up", "missed the boat", "faced the music", "walked on air"],
                        0,
                        "'clam up' = to‘satdan jim bo‘lib qolmoq, qo‘rquv yoki sir sabab gapirmay qo‘ymoq.",
                    ),
                    (
                        "Constantly micromanaging designers really ___ the entire creative workflow.",
                        ["throws a spanner in the works", "breaks the ice", "hits the nail on the head", "steals someone's thunder"],
                        0,
                        "'throw a spanner in the works' (US: wrench) = ish jarayoniga to‘sqinlik qilib rejalarni buzmoq.",
                    ),
                    (
                        "The board was deeply skeptical at first, yet Sara managed to ___ with sharp evidence.",
                        ["win them over", "spill the beans", "steal the show", "burn both ends"],
                        0,
                        "'win someone over' = shubhali tinglovchilarni ishonchli dalillar bilan o‘z tomoniga og‘dirmoq.",
                    ),
                    (
                        "Everyone makes mistakes early in their career — stop ___ yourself ___ over one email.",
                        ["beating / up", "throwing / under", "passing / down", "letting / out"],
                        0,
                        "'beat yourself up (over something)' = bitta xato uchun o‘zini haddan tashqari koyimoq.",
                    ),
                    (
                        "Launching a tech business requires tough decisions and a willingness to ___ when funds are tight.",
                        ["bite the bullet", "jump the gun", "pull someone's leg", "miss the boat"],
                        0,
                        "'bite the bullet' = yoqimsiz yoki qiyin ishni cho‘zmasdan jasorat bilan bajarishga kirishmoq.",
                    ),
                    (
                        "He accidentally revealed the surprise promotion, letting the ___ out of the bag.",
                        ["cat", "dog", "bird", "mouse"],
                        0,
                        "'let the cat out of the bag' = bilmasdan maxfiy sirni oshkor qilib qo‘ymoq.",
                    ),
                    (
                        "When the accounts showed sudden gaps, the auditors began to ___.",
                        ["smell a rat", "catch a bird", "find a fox", "chase a shadow"],
                        0,
                        "'smell a rat' = bu yerda qandaydir hiyla yoki halol bo‘lmagan ish borligini sezmoq.",
                    ),
                    (
                        "Calm down — arguing over font size on slide three is just a storm in a ___.",
                        ["teacup", "bucket", "kettle", "pitcher"],
                        0,
                        "'a storm in a teacup' = arzimagan mayda narsa ustida katta shovqin ko‘tarish.",
                    ),
                    (
                        "Her promotion came as such a shock that you could have knocked me down with a ___.",
                        ["feather", "hammer", "brick", "stone"],
                        0,
                        "'knock someone down with a feather' = haddan tashqari hayron bo‘lib qolmoq.",
                    ),
                    (
                        "Wait for official confirmation before celebrating; we shouldn't ___ too early.",
                        ["jump the gun", "call it a day", "face the music", "cut corners"],
                        0,
                        "'jump the gun' = vaqtidan oldin shoshma-shosharlik bilan harakat qilmoq.",
                    ),
                ],
            },
        ],
    },
    {
        "slug": "error-spotting-c1",
        "title": "📝 Error Spotting (Xatoni Top!)",
        "description": "CEFR B2–C1 imtihonlarida eng ko‘p uchraydigan yashirin grammatik xatolar",
        "sort_order": 2,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Inversion, Subjunctive & Causative",
                "questions": [
                    (
                        "Fix the sentence: 'Rarely I have heard such a clear explanation from a newcomer.'",
                        [
                            "Rarely have I heard such a clear explanation...",
                            "Rarely I had heard such a clear explanation...",
                            "Seldomly have I heard such a clear explanation...",
                            "No error",
                        ],
                        0,
                        "Gap boshida inkor/cheklovchi ravish ('Rarely', 'Seldom', 'Never') kelsa inversiya kerak: Rarely have I heard.",
                    ),
                    (
                        "Fix the sentence: 'The committee recommended that every candidate submits their CV before Monday.'",
                        [
                            "...every candidate will submit their CV...",
                            "...every candidate submitted their CV...",
                            "...every candidate submit their CV...",
                            "No error",
                        ],
                        2,
                        "Subjunctive mood ('recommend / insist / demand that'): shaxsdan qat'i nazar fe'lning asosiy shakli ('submit') keladi.",
                    ),
                    (
                        "Fix the sentence: 'We need to have our heating system repair before freezing weather arrives.'",
                        [
                            "...have our heating system repaired...",
                            "...get our heating system repairing...",
                            "...have our heating system to repair...",
                            "No error",
                        ],
                        0,
                        "Majhul kauzativ ('have something done') tuzilmasida fe'lning V3 shakli ('repaired') ishlatiladi.",
                    ),
                    (
                        "Fix the sentence: 'If she accepted the Zurich fellowship last spring, she would be living in Europe now.'",
                        [
                            "If she has accepted...",
                            "If she had accepted the Zurich fellowship last spring...",
                            "If she accepted ..., she will be living...",
                            "No error",
                        ],
                        1,
                        "Mixed Conditional: o‘tgan shart ('If had accepted') hozirgi natijaga ('would be living now') ta'sir qiladi.",
                    ),
                    (
                        "Fix the sentence: 'Despite of feeling exhausted, he delivered an insightful presentation.'",
                        [
                            "Despite feeling exhausted...",
                            "In spite feeling exhausted...",
                            "Although feeling exhausted, he delivered...",
                            "No error",
                        ],
                        0,
                        "'Despite' dan keyin 'of' ishlatilmaydi! To‘g‘ri variant: 'Despite feeling' yoki 'In spite of feeling'.",
                    ),
                    (
                        "Fix the sentence: 'The biologist, to who the research grant was awarded, thanked her team.'",
                        [
                            "...whom the grant was awarded...",
                            "...to whom the research grant was awarded...",
                            "...to that the research grant was awarded...",
                            "No error",
                        ],
                        1,
                        "Oldqo‘shimchadan ('to') keyin shaxs uchun 'who' emas, obyekt shakli 'whom' keladi ('to whom').",
                    ),
                    (
                        "Fix the sentence: 'There is too much equipments in this lab, and some of them must be moved.'",
                        [
                            "There are too many equipments...",
                            "There is too much equipment in this lab, and some of it must be moved.",
                            "There are too much equipment...",
                            "No error",
                        ],
                        1,
                        "'equipment' sanalmaydigan ot (uncountable): '-s' olmaydi, birlik fe'l va 'it' olmoshi bilan keladi.",
                    ),
                    (
                        "Fix the sentence: 'Hardly had the ferry docked than passengers rushed toward the exit.'",
                        [
                            "Hardly had the ferry docked when passengers rushed...",
                            "Hardly the ferry had docked when...",
                            "No sooner had the ferry docked when...",
                            "No error",
                        ],
                        0,
                        "Kollokatsiya juftligi: 'Hardly / Scarcely ... when', lekin 'No sooner ... than'.",
                    ),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Clause Traps & Agreement",
                "questions": [
                    (
                        "Identify the grammatically CORRECT sentence:",
                        [
                            "Neither the director nor the coordinators was informed in advance.",
                            "Neither the director nor the coordinators were informed in advance.",
                            "Neither the director or the coordinators were informed.",
                            "Neither the director nor the coordinators were informing.",
                        ],
                        1,
                        "'Neither A nor B' tuzilmasida fe'l yaqinroq egaga ('coordinators' — ko‘plik) moslashadi -> 'were'.",
                    ),
                    (
                        "Fix the sentence: 'Look at the clock! It's high time we finish auditing the files.'",
                        [
                            "...we finished auditing the files.",
                            "...we will finish auditing...",
                            "...we have finished auditing...",
                            "No error",
                        ],
                        0,
                        "'It's (high) time + Subject + V2 (Past Simple)' konstruksiyasi kechikilgan zaruratni bildiradi.",
                    ),
                    (
                        "Which sentence uses a participle clause WITHOUT creating a dangling modifier?",
                        [
                            "Walking through the museum, the ancient sculptures amazed us.",
                            "Walking through the museum, we were amazed by the ancient sculptures.",
                            "Having finished dinner, the waiter brought the bill.",
                            "Being very heavy, John dropped the crate.",
                        ],
                        1,
                        "Participle qisqartma gapning egasi asosiy gap egasi bilan bir xil bo‘lishi shart ('Walking..., we...').",
                    ),
                    (
                        "Fix the error: 'Not only the budget was cut, but also two regional offices closed.'",
                        [
                            "Not only was the budget cut, but two regional offices also closed.",
                            "Not only did the budget cut...",
                            "Only not the budget was cut...",
                            "No error",
                        ],
                        0,
                        "Gap boshida 'Not only' kelsa birinchi qismda inversiya yasaladi: 'Not only was the budget cut...'.",
                    ),
                    (
                        "Choose the accurate continuation: 'There were twenty applications, none of ___ met every criterion.'",
                        ["them", "whom", "which", "what"],
                        2,
                        "Verguldan keyin qo‘shma gapni bog‘lash uchun 'them' emas, nisbiy olmosh 'which' kerak: 'none of which'.",
                    ),
                    (
                        "Fix the sentence: 'I would rather you don't share those draft figures before tomorrow.'",
                        [
                            "I would rather you didn't share those draft figures...",
                            "I would rather you haven't shared...",
                            "I would rather you not sharing...",
                            "No error",
                        ],
                        0,
                        "'would rather + boshqa ega' hozirgi/kelasi istak uchun Past Simple oladi: 'you didn't share'.",
                    ),
                    (
                        "Choose the accurate sentence:",
                        [
                            "She is one of the few engineers who speaks three languages fluently.",
                            "She is one of the few engineers who speak three languages fluently.",
                            "She is one of the few engineer who speaks...",
                            "She is one of the few engineers whom speak...",
                        ],
                        1,
                        "'one of the plural nouns who + plural verb': bu yerda 'who' ko‘plikdagi 'engineers' ga bog‘lanadi -> 'speak'.",
                    ),
                ],
            },
        ],
    },
    {
        "slug": "c1-context-cloze",
        "title": "📖 Cambridge C1 Context Cloze",
        "description": "Real Cambridge C1 Part 1 matn ichida so‘z tanlash va kollokatsiyalar",
        "sort_order": 3,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Urban Agriculture & Society Cloze",
                "questions": [
                    (
                        "Urban agriculture has grown from a fringe hobby into a ___ movement across major global cities.",
                        ["widespread", "broad", "tall", "steep"],
                        0,
                        "'widespread movement' — ko‘p joylarda keng tarqalgan harakat uchun tabiiy C1 kollokatsiyasi.",
                    ),
                    (
                        "Vacant lots and neglected rooftops are increasingly being ___ into productive green spaces.",
                        ["converted", "altered", "switched", "bent"],
                        0,
                        "'be converted into' — bir maqsaddagi joyni boshqa foydali shakliga aylantirmoq.",
                    ),
                    (
                        "Beyond supplying fresh vegetables, community gardens also ___ a vital social function.",
                        ["serve", "achieve", "execute", "deliver to"],
                        0,
                        "Qat'iy inglizcha birikma: 'serve a function / purpose' (vazifa bajarmoq).",
                    ),
                    (
                        "Shared neighborhood allotments have been shown to ___ a strong sense of belonging.",
                        ["foster", "harvest", "manufacture", "erect"],
                        0,
                        "'foster a sense of community / belonging' — ijobiy muhit va birdamlikni rivojlantirmoq.",
                    ),
                    (
                        "Growers test urban soil carefully and take precautions to ___ public health.",
                        ["safeguard", "cover", "lock", "hold"],
                        0,
                        "'safeguard public health' — jamoat salomatligini himoyalash uchun rasmiy C1 birikma.",
                    ),
                    (
                        "Municipal planners are finally starting to ___ the potential of community green roofs.",
                        ["appreciate", "catch", "win", "notice into"],
                        0,
                        "'appreciate the potential / value of' — imkoniyat va ahamiyatini munosib baholamoq.",
                    ),
                    (
                        "For densely crowded cities, expanding parks is no longer a luxury but an absolute ___.",
                        ["necessity", "demand", "urge", "command"],
                        0,
                        "'an absolute necessity' — mutlaq zarurat (barqaror inglizcha juftlik).",
                    ),
                    (
                        "Ultimately, residents will need to ___ a completely new mindset regarding sustainable food.",
                        ["adopt", "assume on", "adjust to", "capture"],
                        0,
                        "'adopt a mindset / approach' — yangi fikrlash tarzini qabul qilib qo‘llamoq.",
                    ),
                ],
            },
            {
                "unit_number": 2,
                "title": "Unit 2 · Academic & Natural Collocations",
                "questions": [
                    (
                        "The research findings ___ light on why adolescent sleep cycles naturally shift later.",
                        ["shed", "spill", "pour", "spark over"],
                        0,
                        "'shed / throw light on something' — ilmiy masalaga oydinlik kiritmoq.",
                    ),
                    (
                        "The report drew a sharp ___ between emergency relief and long-term economic reform.",
                        ["distinction", "border", "separation", "gap"],
                        0,
                        "'draw a sharp distinction between A and B' — aniq farq chizig‘ini ko‘rsatmoq.",
                    ),
                    (
                        "Public campaigns aim to ___ awareness about preventive nutrition in rural clinics.",
                        ["raise", "rise", "lift", "heighten up"],
                        0,
                        "'raise awareness' (o‘timli fe'l) — xabardorlikni oshirmoq; 'rise' obyekt olmaydi.",
                    ),
                    (
                        "Digital archives give historians ___ access to nineteenth-century manuscripts.",
                        ["unprecedented", "unstoppably", "overdone", "narrowed"],
                        0,
                        "'unprecedented access' — ilgari hech kuzatilmagan keng kirish imkoniyati.",
                    ),
                    (
                        "Failure to follow updated aviation standards may ___ severe regulatory penalties.",
                        ["incur", "gain", "achieve", "collect up"],
                        0,
                        "'incur penalties / costs' — jarima yoki xarajatlarga duchor bo‘lmoq.",
                    ),
                    (
                        "Her keynote speech truly struck a ___ with young teachers entering the profession.",
                        ["chord", "string", "wire", "bell"],
                        0,
                        "'strike a chord with someone' — tinglovchilar qalbiga yetib bormoq, aks-sado bermoq.",
                    ),
                    (
                        "It is ___ likely that hybrid work models will stay common across global tech hubs.",
                        ["highly", "heavily", "largely", "thickly"],
                        0,
                        "Ehtimollik darajasi uchun 'highly likely / improbable' kollokatsiyasi ishlatiladi.",
                    ),
                ],
            },
        ],
    },
    {
        "slug": "key-word-transformations",
        "title": "🔄 Key Word Transformations",
        "description": "Cambridge CAE Part 4: kalit so‘z yordamida gap ma'nosini saqlab qayta tuzish",
        "sort_order": 4,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Cambridge C1 Transformations",
                "questions": [
                    (
                        "Rewrite using TELLING: 'It's impossible to predict the mountain weather here.' -> There is ___ what the weather will be like.",
                        ["no telling", "no speaking", "not saying", "hardly telling to"],
                        0,
                        "'There is no telling what/when...' — oldindan aytib bo‘lmaydi degan tayyor C1 tuzilmasi.",
                    ),
                    (
                        "Rewrite using CAME: 'Mark was disappointed not to win the fellowship.' -> Not winning ___ Mark.",
                        ["came as a disappointment to", "came for disappointment", "went as disappointing to", "arrived disappointing"],
                        0,
                        "'come as a disappointment / shock to someone' — kimdir uchun kutilmagan ko‘ngilsizlik bo‘lmoq.",
                    ),
                    (
                        "Rewrite using BEEN: 'I'm sure Sarah wasn't serious about quitting.' -> Sarah ___ when she said she'd quit.",
                        ["can't have been serious", "mustn't be serious", "shouldn't have been", "couldn't be having serious"],
                        0,
                        "O‘tgan zamondagi qat'iy inkor taxmin ('I'm sure ... wasn't'): 'can't have + V3'.",
                    ),
                    (
                        "Rewrite using PROSPECT: 'Lucas is unlikely to get that promotion.' -> There is little ___ the promotion.",
                        ["prospect of Lucas getting", "prospect for Lucas get", "prospecting Lucas to get", "prospect that got"],
                        0,
                        "'there is little prospect of + someone + V-ing' — ehtimoli juda kam degan ma'no.",
                    ),
                    (
                        "Rewrite using WERE: 'If you change your mind, let me know.' -> ___ mind, let me know.",
                        ["Should you change your", "Were you to change your", "Were you changing", "Both A and B (B uses WERE correctly!)"],
                        1,
                        "Kalit so‘z WERE berilganda 2-shart inversiyasi: 'Were you to change your mind...'.",
                    ),
                    (
                        "Rewrite using ACCOUNT: 'Under no circumstances should you reveal your PIN.' -> On ___ reveal your PIN.",
                        ["no account must you", "any account shouldn't you", "account not should you", "your account never"],
                        0,
                        "'On no account + modal + subject + verb' — hech qanday holatda (inversiya bilan!).",
                    ),
                    (
                        "Rewrite using OBJECTED: 'She complained about us changing the schedule without asking.' -> She objected ___ the schedule.",
                        ["to our changing", "for we changing", "against us to change", "that we change"],
                        0,
                        "'object to + possessive/object + gerund': bu yerda 'to' predlog -> 'objected to our changing'.",
                    ),
                    (
                        "Rewrite using MATTER: 'We arrived right before the storm hit.' -> It was just a ___ before the storm hit.",
                        ["matter of moments", "matter to seconds", "case for timing", "point of minutes"],
                        0,
                        "'a matter of minutes / moments' — sanoqli soniyalar/daqiqalar masalasi.",
                    ),
                    (
                        "Rewrite using BUT: 'If it hadn't been for your quick thinking, we would have lost the file.' -> ___ quick thinking, we'd have lost it.",
                        ["But for your", "Except of your", "Without had your", "Not only your"],
                        0,
                        "'But for + noun phrase' = If it hadn't been for... (bo‘lmaganda edi).",
                    ),
                    (
                        "Rewrite using FAR: 'To the best of my memory, the museum opens at nine.' -> As ___ aware, it opens at nine.",
                        ["far as I'm", "far from I am", "long as I", "much as I'm"],
                        0,
                        "Rasmiy kirish iborasi: 'As far as I'm aware / concerned' — mening bilishimcha.",
                    ),
                ],
            },
        ],
    },
    {
        "slug": "confusable-words-nuances",
        "title": "⚖️ Confusable Words & Usage",
        "description": "Affect/Effect, Lay/Lie, Imply/Infer, Fewer/Less va nozik farqlar",
        "sort_order": 5,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Classic C1 Word Traps",
                "questions": [
                    (
                        "Implementing a four-day workweek could profoundly ___ productivity across service sectors.",
                        ["affect", "effect", "effectuate to", "affective"],
                        0,
                        "Bu yerda fe'l kerak: 'affect' = ta'sir ko‘rsatmoq; 'effect' esa odatda ot ('natija').",
                    ),
                    (
                        "The committee hopes to ___ meaningful fiscal reform without disrupting small shops.",
                        ["effect", "affect into", "effecting to", "affective"],
                        0,
                        "C1 istisno: 'to effect reform / change' fe'l sifatida 'islohotni amalga oshirmoq / natijaga erishmoq' degani.",
                    ),
                    (
                        "She has ___ awake since four in the morning worrying about her dissertation.",
                        ["lain", "laid", "layed", "lied down"],
                        0,
                        "'lie' (yotmoq, o‘timsiz): lie - lay - lain! Present Perfect: 'has lain'.",
                    ),
                    (
                        "The archivist carefully ___ the fragile parchment on the velvet tray.",
                        ["laid", "lain", "lied", "layed"],
                        0,
                        "'lay' (qo‘ymoq, o‘timli — 'the parchment' obyekt bor!): lay - laid - laid.",
                    ),
                    (
                        "From his hesitant replies, the interviewer could ___ that he hadn't tested the prototype.",
                        ["infer", "imply", "impel", "allude"],
                        0,
                        "Yodda tuting: So‘zlovchi 'imply' (ishora qiladi), tinglovchi/kuzatuvchi 'infer' (xulosa chiqaradi)!",
                    ),
                    (
                        "The manager's terse email seemed to ___ that budget cuts were imminent.",
                        ["imply", "infer", "refer", "conclude"],
                        0,
                        "Yozuvchi yoki xabar bilvosita ishora qilsa — 'imply' ishlatiladi.",
                    ),
                    (
                        "The newborn's ___ crying all night without a single break kept everyone awake.",
                        ["continuous", "continual", "consecutive", "successive"],
                        0,
                        "'continuous' = hech qanday tanaffussiz davom etadigan; 'continual' = tez-tez uzilishlar bilan takrorlanadigan.",
                    ),
                    (
                        "Due to automated checks, the lab made ___ clerical mistakes while spending ___ paper.",
                        ["fewer / less", "less / fewer", "fewer / fewer", "less / less"],
                        0,
                        "Sanaladigan ko‘plik ('mistakes') bilan 'fewer', sanalmaydigan massa ('paper / time') bilan 'less'.",
                    ),
                    (
                        "Hybrid cars are far more ___ on fuel during congested city commutes.",
                        ["economical", "economic", "economist", "economy"],
                        0,
                        "'economical' = tejamkor (yonilg‘i/xarajatda); 'economic' = iqtisodiyotga oid.",
                    ),
                    (
                        "Academic integrity is one of the core ___ guiding peer-reviewed research.",
                        ["principles", "principals", "principled", "premises"],
                        0,
                        "'principle' = tamoyil/qoida; 'principal' = maktab direktori yoki asosiy (sifat).",
                    ),
                ],
            },
        ],
    },
    {
        "slug": "ielts-academic-style",
        "title": "🎓 IELTS Writing & Academic Style",
        "description": "Hedging, Nominalisation, Cohesion va Band 8.0 akademik uslub",
        "sort_order": 6,
        "units": [
            {
                "unit_number": 1,
                "title": "Unit 1 · Hedging, Nominalisation & Cohesion",
                "questions": [
                    (
                        "Which sentence demonstrates balanced academic HEDGING for an IELTS Writing Task 2 essay?",
                        [
                            "Social media always ruins teenagers' focus permanently.",
                            "Excessive social media use may undermine sustained attention among some adolescents.",
                            "Clearly social media destroys every young brain.",
                            "Maybe possibly it could perhaps affect kids.",
                        ],
                        1,
                        "Balanced hedging ('may', 'some') mutlaq da'vodan saqlaydi, lekin haddan ortiq ikkilanishga ham tushmaydi.",
                    ),
                    (
                        "Replace the absolute statement academically: 'Older citizens sleep less.'",
                        [
                            "Older citizens tend to sleep for shorter durations.",
                            "Older citizens inevitably never sleep long.",
                            "All older citizens do sleep less.",
                            "Older citizens are always awake.",
                        ],
                        0,
                        "'tend to' — umumiy tendensiyani bildiruvchi eng tabiiy akademik hedge iborasi.",
                    ),
                    (
                        "Which sentence uses NOMINALISATION effectively for IELTS Academic style?",
                        [
                            "The price jumped rapidly between 2015 and 2020.",
                            "There was a rapid escalation in prices between 2015 and 2020.",
                            "Prices went super high very quickly.",
                            "Because prices rose fast, people complained.",
                        ],
                        1,
                        "Nominalisation: fe'l+ravish ('jumped rapidly') -> ixcham ot ibora ('a rapid escalation in prices').",
                    ),
                    (
                        "Convert using nominalisation: 'Children are consuming more sugary drinks.'",
                        [
                            "The rising consumption of sugary beverages among children...",
                            "When kids drink sugary things more...",
                            "Too much drinking by children of sugar...",
                            "Kids are consuming sugar heavily...",
                        ],
                        0,
                        "'consuming' fe'lini 'consumption of' otiga aylantirish Task 1/2 uslubini darhol rasmiylashtiradi.",
                    ),
                    (
                        "How does nominalisation ('This dramatic shift...') improve paragraph cohesion?",
                        [
                            "It encapsulates the whole previous idea into one short noun phrase before the next point.",
                            "It replaces every comma in the essay.",
                            "It turns every verb into future tense.",
                            "It avoids linking paragraphs completely.",
                        ],
                        0,
                        "'This shift / This proliferation' kabi yig‘uvchi ot iboralar oldingi gapni keyingisiga silliq bog‘laydi.",
                    ),
                    (
                        "Choose the strongest formal contrast linker: 'Remote work cuts commuting time. ___, it can weaken team cohesion.'",
                        ["Conversely", "Plus", "Anyway", "So"],
                        0,
                        "'Conversely' (aksincha, qarama-qarshi jihatdan) C1 akademik qarama-qarshilik bog‘lovchisidir.",
                    ),
                    (
                        "Which opening avoids swept generalization while framing consensus?",
                        [
                            "Everybody on earth admits that AI changes jobs.",
                            "It is widely recognized that automation reshapes labor demand.",
                            "No person could ever disagree about AI.",
                            "Definitely every company hates humans.",
                        ],
                        1,
                        "Shaxssiz akademik kirish ('It is widely recognized that...') xolis va vazmin ohang yaratadi.",
                    ),
                    (
                        "Choose the academic synonym for 'a lot of bad effects': 'Poor urban drainage poses ___ for coastal residents.'",
                        ["adverse consequences", "very bad things", "big troubles", "sad results"],
                        0,
                        "'adverse consequences / detrimental impacts' — Band 8+ Lexical Resource namunasidir.",
                    ),
                ],
            },
        ],
    },
]


# Original Internet-Sourced Expression & Nuance Deck (Idioms, Phrasals & Confusable Pairs)
ENGLISH_PRO_CARDS = [
    # Idioms (kind='idiom')
    ("idiom", "Throw a spanner in the works", "Ish rejasini buzib yubormoq / to‘sqinlik qilmoq", "Tashkilot yoki jamoaning silliq ketayotgan jarayonini kutilmagan harakat bilan izdan chiqarish.", "Micromanaging every step really throws a spanner in the works."),
    ("idiom", "Bite the bullet", "Og‘ir ishga tishini tishga qo‘yib kirishmoq", "Qiyin yoki yoqimsiz qarorni ortga surmasdan jasorat bilan qabul qilish.", "We had to bite the bullet and restructure the whole budget."),
    ("idiom", "Clam up", "Birdan jim bo‘lib qolmoq", "Qo‘rquv, uyalish yoki sirni yashirish sabab og‘iz ochmay qo‘yish.", "When asked about the missing contract, he suddenly clammed up."),
    ("idiom", "Win someone over", "Shubhalanayotgan odamni o‘ziga og‘dirmoq", "Ishonchsizlik bildirgan tinglovchini mantiq va dalil bilan ishontirish.", "Her live demo quickly won the skeptical investors over."),
    ("idiom", "A storm in a teacup", "Arzimagan narsadan vahima yasash", "Mayda muammo ustida haddan ortiq shovqin va janjal ko‘tarish.", "The debate over office mug colors was a storm in a teacup."),
    ("idiom", "Smell a rat", "Hiyla yoki g‘irromlik borligini sezmoq", "Kimningdir gapi yoki hujjati shubhali tuyulib, aldamchilikni his qilish.", "When the numbers didn't add up, the accountant smelled a rat."),
    ("idiom", "Let the cat out of the bag", "Bilmasdan sirni ochib qo‘ymoq", "Yashirin reja yoki syurprizni tasodifan aytib yuborish.", "Don't mention the farewell party — you'll let the cat out of the bag."),
    ("idiom", "Beat yourself up", "O‘zini haddan ortiq ayblab qiynamoq", "Bitta xato tufayli o‘zini uzoq vaqt koyib yurish.", "Everyone misreads a question once — don't beat yourself up over it."),
    ("idiom", "Jump the gun", "Vaqtidan oldin shoshilmoq", "Rasmiy ruxsat yoki tayyorgarlik tugamasdan harakat boshlab yuborish.", "Wait for the signed offer before resigning; don't jump the gun."),
    ("idiom", "Cut corners", "Sifat hisobiga ishni chala qilmoq", "Vaqt yoki pul tejash uchun muhim bosqichlarni tashlab ketish.", "Cheap builders often cut corners on insulation."),
    # Phrasal Verbs (kind='phrasal')
    ("phrasal", "Gloss over", "Muammoni xaspo‘shlab ketmoq", "Jiddiy xatoni go‘yo arzimas narsadek tez va yuzaki eslab o‘tish.", "The annual report glossed over the third-quarter losses."),
    ("phrasal", "Fall back on", "Zaxira rejasiga suyanmoq", "Asosiy reja ishlamay qolganda avvalgi xavfsiz yechimga qaytish.", "It helps to have teaching experience to fall back on."),
    ("phrasal", "Put up with", "Chidamoq / toqat qilmoq", "Yoqimsiz shovqin, kechikish yoki xulqqa sabr bilan bardosh berish.", "Commuters shouldn't have to put up with broken heating."),
    ("phrasal", "Wind down", "Ishdan so‘ng dam olib tinchlanmoq", "Kuchli bosim yoki imtihon haftasidan keyin sekin hordiq chiqarish.", "I listen to acoustic music at night to wind down."),
    ("phrasal", "Tell on", "Salbiy ta'sirini ko‘rsatmoq (C1)", "Uzoq davom etgan charchoq yoki stress sog‘liq/natijada sezila boshlashi.", "Late-night shifts started to tell on his memory."),
    ("phrasal", "Call off", "Butunlay bekor qilmoq", "Belgilangan tadbir, uchrashuv yoki loyihani to‘xtatish (cancel).", "Dense fog forced the airport to call off three flights."),
    ("phrasal", "Come up with", "Yangi g‘oya/yechim o‘ylab topmoq", "Muammoga ijodiy taklif yoki reja taklif qilish.", "Our lab came up with a faster diagnostic format."),
    ("phrasal", "Tide over", "Qiyin paytda vaqtincha yordam bermoq", "Keyingi imkoniyatgacha yetib olishga ko‘maklashish.", "This small grant will tide the startup over until autumn."),
    # Confusable Word Pairs (kind='nuance')
    ("nuance", "Affect vs Effect", "Ta'sir qilmoq (V) vs Natija (N)", "'Affect' — ta'sir etmoq (fe'l). 'Effect' — natija (ot); ammo C1 uslubda 'to effect reform' = islohotni amalga oshirmoq.", "Noise affects focus / Adverse effects / Effect change."),
    ("nuance", "Imply vs Infer", "Ishora qilmoq vs Xulosa chiqarmoq", "Speaker/matn bilvosita aytsa 'imply'; tinglovchi/o‘quvchi mantiqiy xulosa chiqarsa 'infer'.", "His silence implied doubt; we inferred he disagreed."),
    ("nuance", "Lie vs Lay (lain / laid)", "Yotmoq (o‘timsiz) vs Qo‘ymoq (o‘timli)", "'Lie - lay - lain' obyekt olmaydi. 'Lay - laid - laid' albatta to‘ldiruvchi (narsa) talab qiladi.", "She lay on the sofa / He laid the book on the table."),
    ("nuance", "Continual vs Continuous", "Tez-tez takrorlanuvchi vs Uzluksiz", "'Continual' — tanaffuslar bilan qaytariladigan; 'Continuous' — bir soniya ham to‘xtamaydigan.", "Continual Wi-Fi drops vs Continuous 24-hour hum."),
    ("nuance", "Fewer vs Less", "Sanaladigan ko‘plik vs Sanalmaydigan", "Sanaladigan otlar ('errors, essays') bilan 'fewer'; massa/vaqt/resurs bilan 'less'.", "Fewer mistakes, less time wasted."),
    ("nuance", "Economic vs Economical", "Iqtisodiy vs Tejamkor", "'Economic' mamlakat/bozor iqtisodiga oid; 'Economical' kam xarajat va tejamkor degani.", "Economic growth / An economical hybrid engine."),
]


def seed_english_pro_data() -> None:
    from .general_english_curriculum import GENERAL_ENGLISH_CURRICULUM

    curriculum_version = "zulayho_general_v2"
    with db_session() as conn:
        meta_row = conn.execute(
            "SELECT val FROM bot_meta WHERE key = 'curriculum_v'"
        ).fetchone()
        if not meta_row or meta_row["val"] != curriculum_version:
            # Cleanly migrate bot categories & units to Zulayho Teaches English 6-level General English
            conn.execute("DELETE FROM bot_questions")
            conn.execute("DELETE FROM bot_units")
            conn.execute("DELETE FROM bot_categories")
            conn.execute("DELETE FROM tg_topic_stats")
            conn.execute("DELETE FROM tg_wrong_answers")
            conn.execute("DELETE FROM tg_inline_sessions")
            # the packs were wiped with the units above, so let them be added again
            conn.execute("DELETE FROM bot_meta WHERE key LIKE 'pack:%'")
            conn.execute(
                "INSERT OR REPLACE INTO bot_meta (key, val) VALUES ('curriculum_v', ?)",
                (curriculum_version,),
            )

        existing_cats = conn.execute("SELECT COUNT(*) FROM bot_categories").fetchone()[0]
        if existing_cats == 0:
            for cat in GENERAL_ENGLISH_CURRICULUM:
                cat_id = conn.execute(
                    """
                    INSERT INTO bot_categories (slug, title, description, sort_order)
                    VALUES (?, ?, ?, ?)
                    """,
                    (cat["slug"], cat["title"], cat["description"], cat["sort_order"]),
                ).lastrowid

                for unit in cat["units"]:
                    unit_id = conn.execute(
                        """
                        INSERT INTO bot_units (category_id, unit_number, title, is_free, rule_uz)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            cat_id,
                            unit["unit_number"],
                            unit["title"],
                            int(unit.get("is_free", 1)),
                            unit.get("rule_uz", ""),
                        ),
                    ).lastrowid

                    for prompt, options, correct_index, explanation in unit["questions"]:
                        conn.execute(
                            """
                            INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation)
                            VALUES (?, ?, ?, ?, ?)
                            """,
                            (unit_id, prompt, json.dumps(options, ensure_ascii=False), correct_index, explanation),
                        )

        from .pro_pack import apply_free_tier, reset_menu_labels, seed_pro_pack
        from .zulayho_topics_pack import seed_zulayho_topics_pack

        seed_pro_pack(conn)
        apply_free_tier(conn)
        seed_zulayho_topics_pack(conn)
        reset_menu_labels(conn)

        cards_cnt = conn.execute("SELECT COUNT(*) FROM english_cards").fetchone()[0]
        if cards_cnt == 0:
            for kind, term_en, short_uz, expl_uz, ex in ENGLISH_PRO_CARDS:
                conn.execute(
                    """
                    INSERT INTO english_cards (kind, term_en, short_uz, explanation_uz, example_text)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (kind, term_en, short_uz, expl_uz, ex),
                )
