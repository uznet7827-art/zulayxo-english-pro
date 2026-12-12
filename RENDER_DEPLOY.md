# Render.com ga joylash va har 10 daqiqada uyg‘otib turish (Keep-Alive) qo‘llanmasi

Render’ning bepul (**Free**) Web Service tarifi **15 daqiqa** hech qanday HTTP so‘rov kelmasa avtomatik uxlab qoladi (*spin down*). Loyiha bunga to‘liq moslab tayyorlandi:

- **Yagona Docker servis (`Dockerfile` + `render.yaml`)**: bitta Render Web Service ichida ham **FastAPI web serveri**, ham **`@Zulayxo1eng_bot` (Webhook rejimida)** avtomatik ishga tushadi (`RENDER_EXTERNAL_URL` orqali Telegram Webhook ulanadi).
- **Yengil `/ping` va `/api/health` nuqtalari**: ma’lumotlar bazasiga og‘irlik qilmasdan `< 1 ms` da `200 OK` javob qaytaradi (`GET` va `HEAD` so‘rovlarini qo‘llab-quvvatlaydi).
- **Linux Unicode PDF shriftlar**: `Dockerfile` ichida `fonts-dejavu-core` o‘rnatiladi, shuning uchun o‘zbekcha (`o‘`, `g‘`) va IPA belgili PDF qo‘llanmalar Render serverida xatosiz yaratiladi.

---

## 1-qadam: Loyihani GitHub ga yuklash

`ielts-cefr-platform` papkasi ichida alohida Git repozitoriy yarating (`.gitignore` allaqachon `.env` va maxfiy fayllarni himoya qiladi — **token hech qachon GitHub ga chiqmaydi**):

```bash
cd ielts-cefr-platform
git init
git add .
git commit -m "Deploy Zulayxo English Pro + Keep-Alive"
git branch -M main
git remote add origin https://github.com/<SIZNING_USERNAME>/<REPO_NOMI>.git
git push -u origin main
```

---

## 2-qadam: Render.com ga qo‘yish (Blueprint)

1. [render.com](https://render.com) ga kiring -> **New +** -> **Blueprint**.
2. GitHub repozitoriyingizni tanlang — Render avtomatik **`render.yaml`** ni o‘qiydi.
3. So‘raladigan `TELEGRAM_BOT_TOKEN` maydoniga **`@Zulayxo1eng_bot`** tokeningizni kiriting va **Apply** bosing.
4. Deploy tugagach sizga `https://zulayxo-english-pro.onrender.com` (yoki o‘xshash) manzil beriladi.
5. `https://<sizning-manzilingiz>.onrender.com/ping` ni ochib tekshiring -> `{"ok": true, "awake": true}` chiqadi va bot Telegram Webhook orqali ishga tushadi!

---

## 3-qadam: Har 10 daqiqada uyg‘otib turish (Keep-Alive tizimi)

Render uxlab qolmasligi uchun quyidagi **3 ta bepul usuldan istalgan birini** (yoki ikkitasini birga) yoqishingiz mumkin:

### A) **cron-job.org** (Eng aniq 10 daqiqalik cron — Tavsiya etiladi)
1. [cron-job.org](https://cron-job.org) da bepul hisob oching.
2. **Create Cronjob** tugmasini bosing:
   - **Title:** `Zulayxo English Pro Keep-Alive`
   - **URL:** `https://<sizning-manzilingiz>.onrender.com/ping`
   - **Execution schedule:** **Every `10` minutes** (`*/10 * * * *`)
   - **Request method:** `GET` (yoki `HEAD`)
3. **Create** bosing — endi har 10 daqiqada Render ga yengil `/ping` so‘rovi borib turadi.

### B) **UptimeRobot** (Har 5 daqiqada monitoring + ogohlantirish)
1. [uptimerobot.com](https://uptimerobot.com) ga kiring -> **Add New Monitor**.
2. **Monitor Type:** `HTTP(s)` -> **URL:** `https://<sizning-manzilingiz>.onrender.com/ping`.
3. **Monitoring Interval:** `5 minutes` (bepul tarif).

### C) **GitHub Actions Cron** (Loyihaning ichida tayyor yozilgan!)
Loyihangizda [keep-alive.yml](file:///C:/Users/ibrohim/.gemini/antigravity/scratch/ielts-cefr-platform/.github/workflows/keep-alive.yml) tayyor qo‘shib qo‘yildi (`*/10 * * * *`):
1. GitHub repozitoriyangizda: **Settings -> Secrets and variables -> Actions -> Variables** bo‘limiga kiring.
2. **New repository variable** -> Name: `RENDER_PING_URL`, Value: `https://<sizning-manzilingiz>.onrender.com/ping` qilib saqlang.
3. *(Eslatma: GitHub Actions ba’zan yuklama paytida cronni 5–15 daqiqaga kechiktirishi mumkin, shuning uchun `cron-job.org` yoki `UptimeRobot` ni asosiy qilib, GitHub Actions ni zaxira sifatida ishlatish eng ishonchli variant.)*

### D) O‘zingizdagi lokal `render-pinger-bot` orqali
Kompyuteringizdagi `scratch/render-pinger-bot` ichida ham saytingizga `/add https://<sizning-manzilingiz>.onrender.com/ping` buyrug‘ini berib qo‘shishingiz mumkin.

---

> **Muhim eslatma (Render Free Tarif):**
> 1. **750 soatlik limit:** Render bepul tarifida oyiga workspace bo‘yicha 750 soat beriladi (1 ta servis 24/7 uyg‘oq tursa ~744 soat ketadi — boshqa bepul servislar parallel ishlamasa yetadi).
> 2. **SQLite fayl tizimi:** Render Free container qayta deploy qilinsa yoki o‘chib yonsa, lokal SQLite (`ielts_platform.db`) boshlang‘ich holatga qaytadi. Doimiy saqlash kerak bo‘lganda tashqi PostgreSQL (Render Postgres / Neon) ulash mumkin.
