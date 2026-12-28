# Natijalar serveri (@Tarixustoz_bot)

`server.py` — ishtirokchilar natijalarini yig‘adigan kichik server. Faqat Python 3 kerak, qo‘shimcha kutubxona o‘rnatilmaydi.

## Nima qiladi
- Mini App test tugagach natijani (to‘g‘ri javoblar soni, ball, birinchi urinish yoki mashq) serverga yuboradi.
- Ilova ochilganda telefondagi eski ballar ham serverga sinxronlanadi.
- **Hamma uchun:** «Reyting» sahifasida umumiy reyting chiqadi (o‘rin, ism, @username, liga, ball). Ishtirokchi bosilsa, Telegram’da u bilan yozishma ochiladi (username bo‘lsa).
- **Admin uchun:** «Reyting» sahifasida «Ishtirokchilar natijalari» tugmasi chiqadi. U yerda barcha ishtirokchilar, qidiruv, har birining urinishlari va mavzular bo‘yicha ballari bor. «Bot orqali yuborish» tugmasi bilan ishtirokchiga bot nomidan xabar yuboriladi.

Har bir so‘rov Telegram imzosi (`initData`) bilan tekshiriladi, shuning uchun hech kim o‘zini boshqa odam yoki admin qilib ko‘rsata olmaydi.

## Ishga tushirish
```bash
export BOT_TOKEN='123456:ABC...'          # @BotFather bergan token
export ADMIN_IDS='123456789'              # sizning Telegram ID ingiz (bir nechta bo‘lsa vergul bilan)
export ALLOW_ORIGIN='https://<ilova-manzili>'  # Mini App ochiladigan sayt manzili
export PORT=8080
python3 bot/server.py
```
Telegram ID ingizni @userinfobot orqali bilishingiz mumkin.

Server **HTTPS** orqali ochiq bo‘lishi kerak (masalan, nginx yoki Caddy orqasida, yoki Render/Railway kabi xostingda). Tekshirish uchun: `https://<server>/health` → `{"ok": true}`.

## Telegram Stars to‘lovlari
Pullik bo‘limlar **Telegram Stars (⭐)** bilan to‘lanadi. YaTT/MChJ, bank hisobi yoki provider token kerak emas.

1. Serverdagi `server.py` ni yangilang va PythonAnywhere’da **Reload** bosing.
2. Ilovada (admin sifatida): **Profil → Pullik xizmatlar → ⚙️ Sozlash (admin)**.
3. **🔌 Webhook’ni ulash** tugmasini bosing — holat «✅ Ulangan» bo‘lishi kerak.
   Shundan keyin bot yangilanishlarini (/start, /paysupport, to‘lov tasdiqlari) shu server qabul qiladi.
   Diqqat: agar botni boshqa dastur (polling yoki boshqa webhook) boshqarayotgan bo‘lsa, u yangilanish olmay qoladi.
4. Narxlarni ⭐ da kiriting va **Saqlash** bosing (0 — bepul).
5. Xaridlar ro‘yxati va pulni qaytarish ham shu sahifada. Foydalanuvchilar savol uchun botga `/paysupport` yozadi.

To‘lovdan tushgan Stars’ni @BotFather → bot → *Balance* (Fragment orqali) yechib olasiz.
Agar server boshqa manzilda ishlasa, `PUBLIC_URL` muhit o‘zgaruvchisiga uning `https://` manzilini yozing.

## Ilovaga ulash
`index.html` da ikki joyga server manzilini yozing:
1. `const API_URL='';` → `const API_URL='https://<server>';`
2. Yuqoridagi `Content-Security-Policy` ichida `connect-src 'self';` → `connect-src 'self' https://<server>;`

`API_URL` bo‘sh bo‘lsa, ilova avvalgidek ishlaydi: natijalar faqat telefonda saqlanadi.

## Xabar yetib borishi uchun
Bot faqat botni ishga tushirgan (/start) yoki ruxsat bergan foydalanuvchiga yoza oladi. Ilova birinchi test tugagach ishtirokchidan bir marta shunday ruxsat so‘raydi.

## Har juma «Faxriy yorliq»
Har juma soat 18:00 dan keyin (Toshkent vaqti) server o‘tgan 7 kunning eng faol o‘quvchilarini aniqlaydi
(eng ko‘p ball to‘plaganlar, kamida 2 ta test ishlaganlar; adminlar hisobga olinmaydi) va har biriga bot orqali
shaxsiy xabarda **faxriy yorliq** yuboradi: `bot/faxriy.jpg` rasmi + ism, o‘rin, testlar soni va ball.

1. `server.py` bilan birga `faxriy.jpg` faylini ham serverdagi o‘sha papkaga yuklang (bo‘lmasa faqat matn yuboriladi).
2. Taqdirlash juma kechqurun serverga kelgan birinchi so‘rovda avtomatik boshlanadi.
   Ishonchliroq bo‘lishi uchun PythonAnywhere → **Tasks** bo‘limida har kuni (masalan 19:00 UTC+5) shu buyruqni qo‘ying:
   `cd ~/<papka> && BOT_TOKEN=... DB_PATH=... python3 server.py award` — bir hafta uchun ikki marta yuborilmaydi.
3. Birinchi ishga tushirishda o‘tgan hafta taqdirlanmaydi — hisob keyingi jumadan boshlanadi.
4. Sozlash (ixtiyoriy): `AWARD_TOP` (necha kishi, standart 10), `AWARD_MIN` (haftada kamida nechta test, 2), `AWARD_HOUR` (soat, 18).
5. Admin: **Reyting → Ishtirokchilar natijalari** sahifasining yuqorisida joriy hafta yetakchilari, oxirgi taqdirlash
   natijasi va «Shu haftanikini hozir yuborish» tugmasi bor.

Yorliq faqat botni ishga tushirgan (/start) foydalanuvchiga yetib boradi.

## «CHEMPION» viktorinasi – g‘oliblarga sertifikat
Viktorina kuni (`VK_DAY`) soat 10:20 dan keyin (Toshkent) serverga kelgan birinchi so‘rovda har fan × daraja bo‘yicha
1–3-o‘rinlarga **CHEMPION sertifikati**, 4–7-o‘rinlarga **maqtov yorlig‘i** bot orqali shaxsiy xabarda yuboriladi
(bloklanganlar va adminlar hisobga olinmaydi; har kishiga bir marta, yetib bormaganlarga qayta bosganda yuboriladi).

1. `server.py` bilan birga shu fayllarni serverdagi o‘sha papkaga yuklang: `vk_cert_1.jpg` … `vk_cert_7.jpg`, `cert_font.ttf`, `cert_font2.ttf`.
2. Rasmga ism, maktab, fan, daraja va ball **Pillow** bilan yoziladi (PythonAnywhere’da o‘rnatilgan). Pillow bo‘lmasa – shablon va matn yuboriladi.
3. Admin: **Reyting → Ishtirokchilar natijalari → CHEMPION viktorinasi**: «Namunani menga yuborish» (o‘zingizga 1- va 4-o‘rin namunasi),
   «Sertifikatlarni hozir yuborish»; ro‘yxatda ✅ – yetib bordi, ⏳ – hali yo‘q.
4. Qo‘lda: `python3 server.py vkcert [--force]`.
Shablonlar `jimi/sertifikat/make.js` bilan yaratiladi (shriftlar – Playfair Display, Cinzel, SIL Open Font License).
