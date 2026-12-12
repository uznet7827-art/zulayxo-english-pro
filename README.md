# LinguaPeak — IELTS & CEFR Tayyorlov Platformasi

Python (**FastAPI + SQLite**) va **React + TypeScript + Tailwind CSS** asosida qurilgan zamonaviy IELTS/CEFR tayyorlov platformasi hamda **Capacitor Android** mobil ilova loyihasi.

## Asosiy imkoniyatlar
- **Kurslar va Unitlar:** Grammatika qoidalari, keng tarqalgan xatolar bo‘limi, progress foizi.
- **3D Flashcard Lug‘at:** IPA transkripsiya, o‘zbekcha tarjima, misol gaplar, brauzer ovozli talaffuzi (`speechSynthesis`) va o‘zlashtirish holati.
- **Taymerli Mock Imtihonlar:** Vaqt nazorati, Reading matni uchun ikki ustunli (split-screen) rejim, savollar navigatori, Band baholash va **Xatolarni qayta ishlash** rejimi.
- **`Ctrl + K` Tezkor Qidiruv:** Kurs, unit, lug‘at va mock imtihonlarni darhol topish.
- **Kirish tizimi:** Oddiy ro‘yxatdan o‘tish/kirish va **Telegram bot OTP** kodi oqimi.
- **Admin Panel:** Kurs, unit, so‘z va test savollarini bevosita brauzerdan qo‘shish va boshqarish.
- **PWA + Capacitor Android:** Oflayn kesh va `frontend/android` tayyor Android Gradle loyihasi.

## Demo hisoblar
- **O‘quvchi:** `student` / `student123`
- **Admin:** `admin` / `admin123`

## Ishga tushirish

### 1. Yagona serverda (FastAPI + build qilingan frontend)
```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
So‘ng brauzerda `http://127.0.0.1:8000` manzilini oching.

### 2. Backend testlarini ishlatish
```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest -v
```

### 3. Android APK yig‘ish (Capacitor)
```powershell
cd frontend
npm run cap:sync
cd android
.\gradlew.bat assembleDebug
```
> Eslatma: Android ilova telefon yoki emulyatordan serverga ulanishi uchun `frontend/.env` ichida `VITE_API_BASE_URL=http://10.0.2.2:8000` (emulyator uchun) yoki real server domeningizni ko‘rsatib qayta `npm run cap:sync` qiling.
