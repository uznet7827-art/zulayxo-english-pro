from __future__ import annotations

import json
from .auth import hash_password
from .database import db_session


def seed_database() -> None:
    with db_session() as conn:
        existing_courses = conn.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
        if existing_courses > 0:
            return

        # Seed demo users
        conn.execute(
            """
            INSERT INTO users (username, full_name, role, target_level, telegram_handle, password_hash, xp, streak_days)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            ("student", "Azizbek Karimov", "student", "IELTS 7.5", "@azizbek_ielts", hash_password("student123"), 420, 5),
        )
        conn.execute(
            """
            INSERT INTO users (username, full_name, role, target_level, telegram_handle, password_hash, xp, streak_days)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            ("admin", "Platform Admin", "admin", "C1 Mastery", "@admin_lingua", hash_password("admin123"), 1250, 14),
        )

        # Course 1
        c1_id = conn.execute(
            """
            INSERT INTO courses (slug, title_uz, title_en, subtitle_uz, subtitle_en, level, badge, accent_color, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "cefr-b2-c1-grammar",
                "CEFR B2-C1 Grammatika",
                "CEFR B2-C1 Grammar Mastery",
                "Inversion, Conditionals, Passive va murakkab gap konstruksiyalari",
                "Conditionals, inversion, passive voice, and complex sentence structures",
                "B2-C1",
                "MASHHUR",
                "blue",
                1,
            ),
        ).lastrowid

        # Course 2
        c2_id = conn.execute(
            """
            INSERT INTO courses (slug, title_uz, title_en, subtitle_uz, subtitle_en, level, badge, accent_color, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "ielts-academic-vocab",
                "IELTS Akademik Lug'at",
                "IELTS Academic Vocabulary",
                "Band 7.5+ uchun akademik so'zlar, kollokatsiyalar va talaffuz mashqlari",
                "High-frequency academic words, collocations, and pronunciation drills for Band 7.5+",
                "IELTS 7.5+",
                "YANGI",
                "emerald",
                2,
            ),
        ).lastrowid

        # Course 3
        c3_id = conn.execute(
            """
            INSERT INTO courses (slug, title_uz, title_en, subtitle_uz, subtitle_en, level, badge, accent_color, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "ielts-exam-strategies",
                "IELTS Reading & Writing Strategiyalari",
                "IELTS Reading & Writing Strategies",
                "True/False/Not Given, paragraf moslash va akademik bog'lovchilar",
                "True/False/Not Given tactics, paragraph matching, and Task 2 cohesion",
                "B2-C1",
                "PRO",
                "violet",
                3,
            ),
        ).lastrowid

        units_data = [
            # Course 1 Units
            (
                c1_id, 1,
                "Shart gaplar va Inversiya (Conditionals & Inversion)",
                "Conditionals & Negative Inversion",
                "2, 3-tur hamda aralash shart gaplar (Mixed Conditionals) va rasmiy inversiya",
                "Master 2nd, 3rd, mixed conditionals, and formal inverted structures",
                "Mixed Conditionals & Inversion (Had I known / Were she to...)",
                """### Asosiy qoida
IELTS Writing va CEFR C1 darajasida oddiy *If*-gaplar o'rniga **inversiya** ishlatish grammatik diapazon (Grammatical Range) balini keskin oshiradi.

1. **1-tur inversiya (`Should`):**
   - Oddiy: *If you need assistance, please contact us.*
   - Inversiya: **Should you need** assistance, please contact us.

2. **2-tur inversiya (`Were ... to`):**
   - Oddiy: *If the government invested more in renewable energy, emissions would drop.*
   - Inversiya: **Were the government to invest** more in renewable energy, emissions would drop.

3. **3-tur inversiya (`Had ...`):**
   - Oddiy: *If she had prepared earlier, she would have passed with Band 8.*
   - Inversiya: **Had she prepared** earlier, she would have passed with Band 8.

4. **Mixed Conditional (O'tgan sabab -> Hozirgi natija):**
   - *If I had taken that scholarship (past), I would be studying in London now (present).*""",
                "Inversiyada `If` so'zini tushirib qoldirish shart! \"If had I known\" deb yozish XATO; to'g'risi: \"Had I known\".",
                1,
            ),
            (
                c1_id, 2,
                "Majhul nisbat va Kauzativ (Passive & Causative)",
                "Advanced Passive & Causative Forms",
                "Akademik hisobotlarda ishlatiladigan shaxssiz majhul nisbat va Have/Get something done",
                "Impersonal reporting passives and causative structures for academic writing",
                "Impersonal Passive & Causative (It is believed that / Have sth done)",
                """### Akademik Majhul Nisbat
IELTS Task 2 va ilmiy matnlarda shaxsiy fikr o'rniga xolis ohang berish uchun ishlatiladi:

- **It is widely believed that** early language acquisition improves cognitive flexibility.
- **Urbanization is thought to have accelerated** over the past two decades.
- **Having been thoroughly reviewed**, the proposal was approved.

### Causative (`have / get + object + V3`)
Biror ishni boshqa birovga bajartirishni bildiradi:
- *The university **had the curriculum redesigned** by international experts.*""",
                "`It is said that...` konstruksiyasidan keyin `to + V1` qo'ymang: \"It is said to be...\" emas, \"He is said to be...\" yoki \"It is said that he is...\".",
                2,
            ),
            (
                c1_id, 3,
                "Aniqlovchi ergash gaplar (Relative & Participle Clauses)",
                "Relative & Participle Clauses",
                "Non-defining relative clauses, preposition + which/whom va V-ing / V3 qisqartmalar",
                "Non-defining clauses, formal prepositional relatives, and participle reductions",
                "Preposition + Which & Reduced Participle Clauses",
                """### Rasmiy Relative Clauses
- **Which** butun bir oldingi gapga ishora qilishi mumkin:
  *Public transport was subsidized, **which significantly reduced** traffic congestion.*
- Predlogni olmosh oldiga chiqarish (C1 uslub):
  *The framework **on which** this study relies was proposed in 2021.*

### Participle Clauses (Gapni ixchamlashtirish)
- Active: ***Having analyzed** the survey results, researchers noticed a clear trend.*
- Passive: ***Located** near the river, the campus enjoys mild summers.*""",
                "Non-defining relative clause (verguldan keyin) ichida `that` ishlatilmaydi! Faqat `which` yoki `who` qo'ying.",
                3,
            ),
            (
                c1_id, 4,
                "Taxmin va ehtimollik modallari (Modals of Deduction)",
                "Modals of Deduction & Academic Hedging",
                "Must have V3, can't have V3 va akademik mulohazada ehtiyotkor ohang (Hedging)",
                "Past deduction modals and academic hedging expressions",
                "Past Deduction (`must/might/can't have + V3`) & Hedging",
                """### O'tgan zamonga oid mantiqiy xulosa
- **100% ishonch (ijobiy):** *The streets are flooded; it **must have rained** heavily last night.*
- **Imkonsiz (inkor):** *She **can't have forgotten** the deadline — I reminded her twice.* (Eslatma: *mustn't have* ishlatilmaydi!)
- **Ehtimol:** *They **might/could have missed** the early train.*

### IELTS Writing'da Hedging (Keskin gapirmaslik)
- Keskin: *Technology destroys social skills.*
- Akademik: *Excessive screen time **may undermine** face-to-face communication.*""",
                "O'tgan zamondagi inkor xulosa uchun `mustn't have` emas, har doim `can't have + V3` yoki `couldn't have + V3` ishlating.",
                4,
            ),
            # Course 2 Units
            (
                c2_id, 1,
                "Atrof-muhit va Shaharsozlik (Environment & Urbanization)",
                "Environment & Urbanization",
                "Ekologiya, iqlim o'zgarishi va shahar infratuzilmasi bo'yicha Band 8 so'zlar",
                "Essential Band 8 vocabulary for climate policy, sustainability, and urban growth",
                "High-Impact Collocations for Environment Topics",
                """### IELTS Writing & Speaking uchun kuchli birikmalar
- **mitigate the effects of** — ta'sirini yumshatmoq (*policies to mitigate climate change*)
- **carbon footprint** — uglerod izi (*reduce one's carbon footprint*)
- **urban sprawl** — shaharning tartibsiz kengayishi
- **viable alternative** — amaliy/yaroqli muqobil variant

> **Maslahat:** Oddiy *big problem* o'rniga **pressing environmental challenge** iborasini qo'llang.""",
                "`Environment` so'zi sanalmaydigan ot sifatida ishlatiladi va odatda `the environment` shaklida aniq artikl bilan keladi.",
                1,
            ),
            (
                c2_id, 2,
                "Ta'lim va Ilmiy Tadqiqot (Education & Research)",
                "Education & Academic Research",
                "Oliy ta'lim, o'qitish metodikasi va empirik tadqiqotlarga oid akademik leksika",
                "Core academic lexis for pedagogy, curriculum reform, and empirical evidence",
                "Precision Verbs & Nouns in Education Essays",
                """### Akademik sinonimlar zanjiri
- *learn* -> **acquire knowledge / foster critical thinking**
- *teacher* -> **educator / academic mentor**
- *test* -> **standardized assessment / formative evaluation**
- *useful* -> **indispensable / instrumental in**

### Namuna gap
*Interactive learning environments **foster** autonomy and **bridge the gap** between theory and practice.*""",
                "`Research` va `knowledge` sanalmaydigan otlardir: \"researches\" yoki \"knowledges\" deb ko'plik qo'shimchasi qo'shilmaydi.",
                2,
            ),
            (
                c2_id, 3,
                "Texnologiya va Sun'iy Intellekt (Technology & AI)",
                "Technology & Digital Society",
                "Raqamli transformatsiya, avtomatlashtirish va axborot xavfsizligi lug'ati",
                "Vocabulary for automation, digital ethics, and technological disruption",
                "Nuanced Phrases for Tech & Society",
                """### Zamonaviy texnologiya iboralari
- **ubiquitous** — hamma joyda uchraydigan (*Smartphones have become ubiquitous.*)
- **double-edged sword** — ikki uchi o'tkir qilich (ham foydali, ham zararli jihati bor)
- **render obsolete** — eskirgan/keraksiz holga keltirmoq
- **digital divide** — raqamli tengsizlik (texnologiyaga kirishdagi farq)""",
                "`Technology` umumiy ma'noda artiklsiz keladi (`Technology has transformed...`), \"a technology\" faqat aniq bitta ixtiro nazarda tutilganda ishlatiladi.",
                3,
            ),
            # Course 3 Units
            (
                c3_id, 1,
                "Reading: True / False / Not Given sirlari",
                "Mastering True / False / Not Given",
                "False va Not Given orasidagi nozik farqni 3 bosqichda aniqlash texnikasi",
                "3-step verification method to separate False from Not Given under time pressure",
                "False vs Not Given: The Contradiction Test",
                """### 3 bosqichli tekshiruv
1. **Kalit so'zni toping:** Ism, sana, raqam yoki noyob atama orqali matndagi aniq joyni toping (skanerlash).
2. **Ma'no solishtiruvi (Paraphrase):** Savoldagi fe'l va miqdor ko'rsatkichlariga (`all`, `only`, `always`, `mainly`) e'tibor bering.
3. **Qarama-qarshilik testi:**
   - **TRUE:** Matn bayonotni aynan yoki sinonimlar bilan tasdiqlaydi.
   - **FALSE:** Matn bayonotga **to'g'ridan-to'g'ri zid** ma'lumot beradi.
   - **NOT GIVEN:** Matnda bu haqida umuman ma'lumot yo'q yoki tasdiqlash/inkor qilish uchun dalil yetarli emas.""",
                "O'z shaxsiy bilimingizga tayanmang! Savol hayotda to'g'ri bo'lsa ham, matnda yozilmagan bo'lsa javob `NOT GIVEN` bo'ladi.",
                1,
            ),
            (
                c3_id, 2,
                "Writing Task 2: Coherence & Cohesion",
                "Task 2 Paragraph Architecture",
                "PEEL tuzilmasi va tabiiy bog'lovchilar bilan Band 7.5+ insho yozish",
                "Using PEEL paragraph structure and subtle referencing for Band 7.5+ cohesion",
                "PEEL Method & Referencing Without Overusing Linking Words",
                """### PEEL Paragraf modeli
- **P (Point):** Asosiy g'oyani bitta aniq gapda ayting.
- **E (Explanation):** Nima uchun shundayligini izohlang.
- **E (Example):** Qisqa va ishonchli misol keltiring.
- **L (Link):** Fikrni savol mavzusiga bog'lab yakunlang.

> **Muhim:** Har bir gapni `Firstly`, `Moreover`, `Furthermore` bilan boshlamang. O'rniga **This trend**, **Such measures**, **Consequently** kabi ishora vositalaridan foydalaning.""",
                "Har gap boshida mexanik bog'lovchi (`In addition`, `Besides`) ishlatish IELTS mezonida `Cohesion` balini tushiradi.",
                2,
            ),
        ]

        unit_ids: dict[tuple[int, int], int] = {}
        for item in units_data:
            cid, unum = item[0], item[1]
            uid = conn.execute(
                """
                INSERT INTO units (
                    course_id, unit_number, title_uz, title_en, summary_uz, summary_en,
                    grammar_title, grammar_markdown, common_mistake_uz, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                item,
            ).lastrowid
            unit_ids[(cid, unum)] = uid

        vocab_rows = [
            # C1 U1
            (unit_ids[(c1_id, 1)], "feasible", "/ˈfiː.zə.bəl/", "adj", "amalga oshirsa bo'ladigan, imkonli", "possible to do easily or conveniently", "Were the budget approved, the project would be economically feasible.", "Agar byudjet tasdiqlansa, loyiha iqtisodiy jihatdan amalga oshirsa bo'ladigan bo'lardi."),
            (unit_ids[(c1_id, 1)], "hindsight", "/ˈhaɪnd.saɪt/", "noun", "keyinchalik anglash, ortga qarab tushunish", "understanding of a situation only after it has happened", "In hindsight, had we invested earlier, we would have saved millions.", "Keyinchalik qaraganda, agar ertaroq sarmoya kiritganimizda millionlab mablag' tejagan bo'lardik."),
            (unit_ids[(c1_id, 1)], "precipitate", "/prɪˈsɪp.ɪ.teɪt/", "verb", "tezlashtirib yubormoq, keltirib chiqarmoq", "to cause an undesirable event to happen suddenly", "Should interest rates rise sharply, it could precipitate a slowdown.", "Foiz stavkalari keskin oshsa, bu iqtisodiy sekinlashuvni keltirib chiqarishi mumkin."),
            (unit_ids[(c1_id, 1)], "unforeseen", "/ˌʌn.fɔːˈsiːn/", "adj", "kutilmagan, oldindan ko'rilmagan", "not anticipated or predicted", "Had it not been for unforeseen delays, the bridge would be open now.", "Kutilmagan kechikishlar bo'lmaganida, ko'prik hozir ochiq bo'lar edi."),
            # C1 U2
            (unit_ids[(c1_id, 2)], "attribute", "/əˈtrɪb.juːt/", "verb", "bog'lamoq, sabab qilib ko'rsatmoq", "to regard something as being caused by", "The rise in scores is widely attributed to interactive practice.", "Natijalar oshishi keng miqyosda interaktiv mashqlarga bog'lanmoqda."),
            (unit_ids[(c1_id, 2)], "scrutinize", "/ˈskruː.tɪ.naɪz/", "verb", "sinchiklab tekshirmoq", "to examine or inspect closely and thoroughly", "Every dataset must be scrutinized before it is published.", "Har bir ma'lumotlar to'plami chop etilishidan oldin sinchiklab tekshirilishi kerak."),
            (unit_ids[(c1_id, 2)], "delegate", "/ˈdel.ɪ.ɡeɪt/", "verb", "vazifani topshirmoq", "to entrust a task or responsibility to another person", "Managers often have routine reports delegated to junior analysts.", "Rahbarlar ko'pincha muntazam hisobotlarni kichik tahlilchilarga topshirtiradilar."),
            # C1 U3
            (unit_ids[(c1_id, 3)], "stem from", "/stem frʌm/", "phrasal verb", "kelib chiqmoq, asoslanmoq", "to originate in or be caused by", "Many reading errors stem from overlooking qualifiers, which lowers scores.", "Ko'plab o'qish xatolari aniqlovchi so'zlarni e'tiborsiz qoldirishdan kelib chiqadi, bu esa ballni pasaytiradi."),
            (unit_ids[(c1_id, 3)], "encompass", "/ɪnˈkʌm.pəs/", "verb", "qamrab olmoq, o'z ichiga olmoq", "to surround and include comprehensively", "The curriculum, which encompasses academic writing, takes 12 weeks.", "Akademik yozuvni ham qamrab oluvchi o'quv dasturi 12 hafta davom etadi."),
            # C1 U4
            (unit_ids[(c1_id, 4)], "plausible", "/ˈplɔː.zə.bəl/", "adj", "ishonarli, mantiqiy asosga ega", "seeming reasonable or probable", "A decline in funding is a plausible explanation for fewer labs.", "Moliyalashtirish kamayishi laboratoriyalar soni ozayishiga ishonarli izohdir."),
            (unit_ids[(c1_id, 4)], "corroborate", "/kəˈrɒb.ə.reɪt/", "verb", "tasdiqlamoq, dalillamoq", "to confirm or give support to a statement or theory", "The new findings corroborate what previous studies had suggested.", "Yangi topilmalar avvalgi tadqiqotlar taklif qilgan fikrni tasdiqlaydi."),
            # C2 U1
            (unit_ids[(c2_id, 1)], "mitigate", "/ˈmɪt.ɪ.ɡeɪt/", "verb", "yumshatmoq, zararni kamaytirmoq", "to make less severe, harmful, or painful", "Expanding green belts can mitigate urban heat islands.", "Yashil hududlarni kengaytirish shahardagi issiqlik orollarini yumshata oladi."),
            (unit_ids[(c2_id, 1)], "sustainable", "/səˈsteɪ.nə.bəl/", "adj", "barqaror, ekologik jihatdan davomli", "able to be maintained at a certain rate without depleting resources", "Solar microgrids offer a sustainable solution for rural towns.", "Quyosh mikrotarmoqlari qishloq shaharchalari uchun barqaror yechim beradi."),
            (unit_ids[(c2_id, 1)], "urban sprawl", "/ˈɜː.bən sprɔːl/", "noun", "shaharning tartibsiz kengayishi", "the uncontrolled expansion of urban areas", "Without zoning laws, urban sprawl threatens fertile farmland.", "Hududlash qonunlarisiz shaharning tartibsiz kengayishi unumdor yerlarga tahdid soladi."),
            (unit_ids[(c2_id, 1)], "viable", "/ˈvaɪ.ə.bəl/", "adj", "yaroqli, amaliy jihatdan ishlaydigan", "capable of working successfully; feasible", "Electric buses have become a viable alternative to diesel fleets.", "Elektrobuslar dizel transportiga amaliy muqobilga aylandi."),
            (unit_ids[(c2_id, 1)], "deplete", "/dɪˈpliːt/", "verb", "tugatmoq, zaxirani kamaytirmoq", "to use up the supply or resources of", "Overfishing continues to deplete marine ecosystems.", "Haddan tashqari baliq ovlash dengiz ekotizimlarini kamaytirishda davom etmoqda."),
            # C2 U2
            (unit_ids[(c2_id, 2)], "foster", "/ˈfɒs.tər/", "verb", "rivojlantirmoq, rag'batlantirmoq", "to encourage the development of something desirable", "Group debates foster analytical thinking among learners.", "Guruh bahslari o'quvchilarda tahliliy fikrlashni rivojlantiradi."),
            (unit_ids[(c2_id, 2)], "empirical", "/ɪmˈpɪr.ɪ.kəl/", "adj", "tajriba va kuzatuvga asoslangan", "based on observation or experience rather than pure theory", "The report presents empirical evidence from 40 schools.", "Hisobot 40 ta maktabdan olingan empirik dalillarni taqdim etadi."),
            (unit_ids[(c2_id, 2)], "curriculum", "/kəˈrɪk.jə.ləm/", "noun", "o'quv dasturi", "the subjects comprising a course of study", "Digital literacy was integrated into the national curriculum.", "Raqamli savodxonlik milliy o'quv dasturiga kiritildi."),
            (unit_ids[(c2_id, 2)], "indispensable", "/ˌɪn.dɪˈspen.sə.bəl/", "adj", "ajralmas, o'ta zarur", "absolutely necessary", "Consistent feedback is indispensable for language fluency.", "Doimiy fikr-mulohaza til ravonligi uchun o'ta zarurdir."),
            # C2 U3
            (unit_ids[(c2_id, 3)], "ubiquitous", "/juːˈbɪk.wɪ.təs/", "adj", "hamma joyda mavjud", "present, appearing, or found everywhere", "Cloud collaboration tools have become ubiquitous in modern offices.", "Bulutli hamkorlik vositalari zamonaviy ofislarda hamma joyda uchraydigan bo'lib qoldi."),
            (unit_ids[(c2_id, 3)], "obsolete", "/ˌɒb.səˈliːt/", "adj", "eskirgan, muomaladan chiqqan", "no longer produced or used; out of date", "Streaming platforms rendered physical DVDs largely obsolete.", "Striming platformalari jismoniy DVD disklarni deyarli eskirgan holga keltirdi."),
            (unit_ids[(c2_id, 3)], "automation", "/ˌɔː.təˈmeɪ.ʃən/", "noun", "avtomatlashtirish", "the use of largely automatic equipment in a process", "Automation boosts factory output while reshaping job skills.", "Avtomatlashtirish zavod unumdorligini oshirib, kasbiy ko'nikmalarni o'zgartiradi."),
            # C3 U1 & U2
            (unit_ids[(c3_id, 1)], "contradict", "/ˌkɒn.trəˈdɪkt/", "verb", "zid kelmoq, inkor etmoq", "to assert the opposite of a statement", "Notice whether the passage directly contradicts the claim.", "Matn ushbu da'voga to'g'ridan-to'g'ri zid kelishiga e'tibor bering."),
            (unit_ids[(c3_id, 1)], "qualifier", "/ˈkwɒl.ɪ.faɪ.ər/", "noun", "cheklovchi/aniqlovchi so'z (some, only, rarely)", "a word or phrase that restricts or modifies meaning", "Missing a qualifier like 'solely' turns True into False.", "'Solely' kabi aniqlovchi so'zni o'tkazib yuborish True javobini False'ga aylantiradi."),
            (unit_ids[(c3_id, 2)], "cohesion", "/kəʊˈhiː.ʒən/", "noun", "izchillik, gaplarning mantiqiy bog'lanishi", "the logical linking of ideas and sentences in writing", "Pronoun referencing creates natural cohesion across paragraphs.", "Olmoshlar bilan ishora qilish paragraflar orasida tabiiy bog'liqlik yaratadi."),
            (unit_ids[(c3_id, 2)], "consequently", "/ˈkɒn.sɪ.kwənt.li/", "adv", "natijada, shuning oqibatida", "as a result", "Tuition rose sharply; consequently, fewer students applied.", "Kontrakt narxi keskin oshdi; natijada kamroq talaba hujjat topshirdi."),
        ]

        for row in vocab_rows:
            conn.execute(
                """
                INSERT INTO vocabulary (unit_id, word, ipa, part_of_speech, translation_uz, definition_en, example_en, example_uz)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                row,
            )

        # Unit practice quizzes
        unit_questions = [
            (
                unit_ids[(c1_id, 1)], None, "", "",
                "_____ earlier about the schedule change, I would have arrived on time.",
                ["If I had told", "Had I been told", "Were I told", "Have I been told"],
                1,
                "3-tur shart gapda majhul nisbatli inversiya: 'Had I been told' = 'If I had been told'.",
                "Third conditional passive inversion uses 'Had + subject + been + V3'.",
                "Inversion",
            ),
            (
                unit_ids[(c1_id, 1)], None, "", "",
                "_____ to invest heavily in public transit, air quality would improve noticeably.",
                ["Were the city", "If the city", "Had the city", "Should the city"],
                0,
                "2-tur shart gap inversiyasi: 'Were + ega + to + V1'.",
                "Second conditional inversion follows the pattern 'Were + subject + to-infinitive'.",
                "Conditionals",
            ),
            (
                unit_ids[(c1_id, 1)], None, "", "",
                "If she had studied medicine ten years ago, she _____ as a surgeon today.",
                ["would work", "worked", "would have worked", "will work"],
                0,
                "Aralash shart gap (Mixed Conditional): o'tgan sabab (had studied) -> hozirgi natija (would work today).",
                "Mixed conditional linking a past hypothetical condition to a present result uses 'would + base verb'.",
                "Mixed Conditionals",
            ),
            (
                unit_ids[(c1_id, 2)], None, "", "",
                "The historic library is thought _____ in the late nineteenth century.",
                ["to build", "to have been built", "being built", "that it was built"],
                1,
                "O'tgan zamonga taalluqli shaxssiz majhul nisbatda 'is thought to have been + V3' ishlatiladi.",
                "To refer to a completed past action after 'is thought', use the perfect passive infinitive 'to have been built'.",
                "Passive Voice",
            ),
            (
                unit_ids[(c1_id, 2)], None, "", "",
                "We need to _____ before the conference starts tomorrow morning.",
                ["have printed the brochures", "get the brochures print", "have the brochures printed", "had the brochures printed"],
                2,
                "Kauzativ qoidasi: 'have + object + V3' -> 'have the brochures printed'.",
                "Causative structure requires 'have/get + object + past participle'.",
                "Causative",
            ),
            (
                unit_ids[(c1_id, 3)], None, "", "",
                "The council approved the bike-lane plan, _____ surprised many commuters.",
                ["that", "what", "which", "whom"],
                2,
                "Butun bir oldingi gapga ishora qiluvchi non-defining relative clause da faqat 'which' ishlatiladi.",
                "Use 'which' after a comma to refer to the entire preceding clause.",
                "Relative Clauses",
            ),
            (
                unit_ids[(c1_id, 4)], None, "", "",
                "He _____ the email because the server was completely offline all morning.",
                ["mustn't have sent", "can't have sent", "shouldn't sent", "needn't have sent"],
                1,
                "O'tgan zamonda biror ishning sodir bo'lishi imkonsizligini bildirish uchun 'can't have + V3' ishlatiladi.",
                "Use 'can't have + past participle' to express certainty that something was impossible in the past.",
                "Modals",
            ),
            (
                unit_ids[(c2_id, 1)], None, "", "",
                "Urban planners are seeking _____ alternatives to single-use plastics.",
                ["viable", "depleted", "obsolete", "scarce"],
                0,
                "'Viable alternative' — amalda qo'llash mumkin bo'lgan yaroqli muqobil variant degani.",
                "'Viable alternative' is a strong academic collocation meaning a practical, workable option.",
                "Collocations",
            ),
            (
                unit_ids[(c2_id, 2)], None, "", "",
                "Interactive projects are designed to _____ independent problem-solving.",
                ["foster", "deplete", "contradict", "mitigate"],
                0,
                "'Foster' fe'li ko'nikma yoki fikrlashni rivojlantirish/rag'batlantirish ma'nosida keladi.",
                "'Foster' collocates naturally with skills, innovation, and independent thinking.",
                "Academic Lexis",
            ),
            (
                unit_ids[(c2_id, 3)], None, "", "",
                "High-speed smartphones have become _____ in daily university life.",
                ["ubiquitous", "unforeseen", "feasible", "empirical"],
                0,
                "'Ubiquitous' — hamma joyda uchraydigan, keng tarqalgan.",
                "'Ubiquitous' means found everywhere.",
                "Vocabulary",
            ),
            (
                unit_ids[(c3_id, 1)], None, "", "",
                "If a reading statement is sensible in real life, but the passage never mentions it, what is the answer?",
                ["TRUE", "FALSE", "NOT GIVEN", "Cannot be tested"],
                2,
                "IELTS Reading da faqat matnda yozilgan ma'lumotga tayaniladi; matnda yo'q bo'lsa javob NOT GIVEN.",
                "Outside world knowledge does not count; unmentioned claims are always NOT GIVEN.",
                "Reading Strategy",
            ),
            (
                unit_ids[(c3_id, 2)], None, "", "",
                "Which technique improves IELTS Task 2 cohesion without repeating mechanical linkers?",
                ["Using 'Firstly, Secondly' in every sentence", "Referencing with 'This approach / Such policies'", "Writing one-sentence paragraphs", "Using informal abbreviations"],
                1,
                "'This approach' yoki 'Such policies' kabi bog'lovchi ishoralar yozuvni tabiiy va C1 darajada izchil qiladi.",
                "Demonstrative referencing ('This approach', 'Such policies') creates natural Band 7.5+ cohesion.",
                "Writing Cohesion",
            ),
        ]

        # Seed Mock Exams
        mock1_id = conn.execute(
            """
            INSERT INTO mock_exams (title_uz, title_en, description_uz, description_en, level, duration_minutes, exam_type, is_featured)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "CEFR B2-C1 Grammatika va Leksika Mock",
                "CEFR B2-C1 Grammar & Lexis Mock",
                "Taymerli 8 savollik imtihon: inversiya, modallar, akademik kollokatsiyalar va xatolar tahlili.",
                "Timed 8-question exam covering inversion, deduction modals, and academic collocations with full review.",
                "B2-C1",
                12,
                "Grammar & Lexis",
                1,
            ),
        ).lastrowid

        mock2_id = conn.execute(
            """
            INSERT INTO mock_exams (title_uz, title_en, description_uz, description_en, level, duration_minutes, exam_type, is_featured)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "IELTS Academic Reading Mini-Mock",
                "IELTS Academic Reading Mini-Mock",
                "Matn bilan ishlash: True/False/Not Given va ma'no tahlili (6 ta savol, 15 daqiqa).",
                "Passage-based reading practice with True/False/Not Given and inference questions (6 questions, 15 min).",
                "IELTS 7.0+",
                15,
                "Reading",
                1,
            ),
        ).lastrowid

        passage_text = (
            "Over the past decade, several Nordic and East Asian municipalities have experimented with "
            "car-free central districts to curb urban air pollution and revitalize local retail. "
            "In Oslo, officials initially replaced roughly 700 street-level parking spaces with bike lanes, "
            "benches, and pedestrian plazas. Contrary to predictions by some local shopkeepers who feared "
            "a sharp decline in foot traffic, pedestrian counts in the city center rose by 10 percent within "
            "two years. Urban economists note, however, that success depends heavily on reliable public transit: "
            "cities that restricted cars without expanding bus or metro frequency experienced commuter frustration "
            "rather than measurable emissions drops. Furthermore, researchers caution that short-term retail gains "
            "do not automatically guarantee lower citywide emissions if commuters simply drive longer routes around the perimeter."
        )

        mock_questions = [
            # Mock 1
            (
                None, mock1_id, "", "",
                "Hardly _____ the announcement when students began registering for the mock exam.",
                ["the site had posted", "had the site posted", "the site posted", "did the site posted"],
                1,
                "'Hardly' gap boshida kelganda yordamchi fe'l egadan oldinga chiqadi: 'Hardly had + ega + V3 ... when'.",
                "Negative adverbials like 'Hardly' at the start of a sentence trigger inversion: 'Hardly had + subject + V3'.",
                "Inversion",
            ),
            (
                None, mock1_id, "", "",
                "_____ by recent empirical data, the committee decided to revise the syllabus.",
                ["Convincing", "Having convinced", "Convinced", "To convince"],
                2,
                "Komitet ma'lumotlar tomonidan ishontirilgan (majhul ma'no), shuning uchun V3 participle 'Convinced' to'g'ri.",
                "The committee was convinced (passive meaning), so the past participle 'Convinced' is required.",
                "Participles",
            ),
            (
                None, mock1_id, "", "",
                "You _____ printed 50 copies; everyone already received the PDF digitally!",
                ["mustn't have", "needn't have", "can't have", "shouldn't"],
                1,
                "'Needn't have + V3' — bajarilgan, ammo aslida kerak bo'lmagan ishni bildiradi.",
                "'Needn't have + V3' expresses that a past action was unnecessary.",
                "Modals",
            ),
            (
                None, mock1_id, "", "",
                "Strict building codes can _____ the damage caused by seasonal floods.",
                ["mitigate", "proliferate", "fluctuate", "contradict"],
                0,
                "'Mitigate damage' — zararni kamaytirmoq/yumshatmoq ma'nosidagi barqaror akademik birikma.",
                "'Mitigate' means to reduce the severity of damage.",
                "Vocabulary",
            ),
            (
                None, mock1_id, "", "",
                "The report highlights three factors, none of _____ had been examined previously.",
                ["that", "them", "which", "whom"],
                2,
                "Verguldan keyin predlog + nisbiy olmosh: 'none of which'. ('None of them' uchun nuqta yoki 'and' kerak edi).",
                "After a comma joining two clauses without a conjunction, use 'none of which'.",
                "Relative Clauses",
            ),
            (
                None, mock1_id, "", "",
                "Should any participant _____ technical issues, our support desk remains open 24/7.",
                ["experiences", "experience", "experienced", "experiencing"],
                1,
                "'Should + ega + V1' inversiyasida asosiy fe'l har doim qo'shimchasiz infinitive (experience) shaklda keladi.",
                "After 'Should + subject' in conditional inversion, use the bare infinitive.",
                "Conditionals",
            ),
            (
                None, mock1_id, "", "",
                "AI tools have become _____ across design studios, transforming early prototyping.",
                ["ubiquitous", "fragile", "ambiguous", "obsolete"],
                0,
                "'Ubiquitous' — deyarli barcha joyda keng tarqalgan va ishlatiladigan.",
                "'Ubiquitous' means present everywhere.",
                "Vocabulary",
            ),
            (
                None, mock1_id, "", "",
                "It is essential that every applicant _____ the consent form before Friday.",
                ["signs", "signed", "sign", "will sign"],
                2,
                "'It is essential that + subject + bare infinitive (subjunctive)' rasmiy akademik ingliz tilida ishlatiladi.",
                "Mandative subjunctive after 'It is essential that' takes the base verb 'sign'.",
                "Subjunctive",
            ),
            # Mock 2 (Reading)
            (
                None, mock2_id, "Car-Free City Centers: Evidence from Urban Pilots", passage_text,
                "In Oslo, the removal of street parking immediately caused a 10 percent drop in downtown visitors.",
                ["TRUE", "FALSE", "NOT GIVEN"],
                1,
                "Matnda buning aksi yozilgan: piyodalar soni ikki yil ichida 10 foizga OSHGAN ('rose by 10 percent'). Demak FALSE.",
                "The passage states pedestrian counts rose by 10 percent, directly contradicting the claim (FALSE).",
                "T/F/NG",
            ),
            (
                None, mock2_id, "Car-Free City Centers: Evidence from Urban Pilots", passage_text,
                "Some shopkeepers in Oslo were originally worried that removing parking would hurt customer numbers.",
                ["TRUE", "FALSE", "NOT GIVEN"],
                0,
                "Matnda: 'some local shopkeepers who feared a sharp decline in foot traffic' — bu bayonotni to'liq tasdiqlaydi (TRUE).",
                "The text mentions shopkeepers feared a sharp decline in foot traffic, confirming the statement (TRUE).",
                "T/F/NG",
            ),
            (
                None, mock2_id, "Car-Free City Centers: Evidence from Urban Pilots", passage_text,
                "Oslo spent more money on bike lanes than on expanding its metro network.",
                ["TRUE", "FALSE", "NOT GIVEN"],
                2,
                "Matnda Osloning veloyo'lak va metroga sarflagan mablag'lari solishtirilmagan. Shuning uchun NOT GIVEN.",
                "No spending comparison between bike lanes and the metro network is mentioned (NOT GIVEN).",
                "T/F/NG",
            ),
            (
                None, mock2_id, "Car-Free City Centers: Evidence from Urban Pilots", passage_text,
                "According to urban economists, when do car restrictions fail to lower emissions?",
                [
                    "When local retail stores stay open later",
                    "When cities limit cars without improving public transit frequency",
                    "When pedestrian plazas include benches",
                    "When bike lanes replace exactly 700 parking spots",
                ],
                1,
                "Matnda: 'cities that restricted cars without expanding bus or metro frequency experienced commuter frustration rather than measurable emissions drops.'",
                "Economists note that restricting cars without expanding bus or metro frequency fails to deliver emission drops.",
                "Reading Detail",
            ),
            (
                None, mock2_id, "Car-Free City Centers: Evidence from Urban Pilots", passage_text,
                "Why do researchers warn about perimeter driving?",
                [
                    "Longer detours around the closed zone can offset emission reductions",
                    "Perimeter roads are too narrow for bicycles",
                    "Commuters refuse to walk inside plazas",
                    "Shopkeepers move their stores to the suburbs",
                ],
                0,
                "Oxirgi gapda haydovchilar markazni chetlab uzoqroq yo'ldan yurishi umumiy emissiyani kamaytirishga kafolat bermasligi ta'kidlangan.",
                "The final sentence warns that driving longer routes around the perimeter may prevent citywide emissions drops.",
                "Inference",
            ),
            (
                None, mock2_id, "Car-Free City Centers: Evidence from Urban Pilots", passage_text,
                "Which word in the passage is closest in meaning to 'reduce/limit'?",
                ["revitalize", "curb", "caution", "expand"],
                1,
                "'Curb urban air pollution' — shahar havosining ifloslanishini cheklamoq/kamaytirmoq ma'nosida.",
                "'Curb' means to restrain, limit, or keep under control.",
                "Vocabulary in Context",
            ),
        ]

        for q in mock_questions + unit_questions:
            conn.execute(
                """
                INSERT INTO questions (
                    unit_id, mock_id, passage_title, passage_text, prompt,
                    options_json, correct_index, explanation_uz, explanation_en, topic_tag
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (q[0], q[1], q[2], q[3], q[4], json.dumps(q[5]), q[6], q[7], q[8], q[9]),
            )
