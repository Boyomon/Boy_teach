# EDU AI Platform

React + FastAPI + PostgreSQL asosidagi 5–11-sinflar uchun AI ta'lim platformasi.

## Ishga tushirish
1. `.env.example` dan `.env` nusxa oling.
2. `.env` ichida `OPENAI_API_KEY` qiymatini kiriting. Kalit faqat backendda turadi.
3. Docker Desktop ochiq bo'lsin.
4. Terminalda: `docker compose up --build`
5. Frontend: http://localhost:5173 | API: http://localhost:8000/docs

Kalitsiz ham demo rejimda ishlaydi. Admin yaratish: avval ro'yxatdan o'ting, so'ng DB ichida `UPDATE users SET role='admin' WHERE email='emailingiz';` bajaring.

Bu ishga tushadigan MVP/starter. Ommaviy foydalanishdan oldin HTTPS, rate limiting, monitoring, zaxira nusxa, ota-ona/maktab roziligi, maxfiylik siyosati va professional xavfsizlik tekshiruvi zarur.
