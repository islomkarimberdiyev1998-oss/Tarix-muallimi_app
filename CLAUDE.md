# Tarix muallim — Telegram Mini App

- `index.html` — butun ilova (bitta fayl).
- `questions.json` — asosiy savollar; `questions2.json` — eski darsliklar (7–11-sinf),
  `sections.eski.grades[G].books[jahon|uz].topics`.
- Savol formati: `{q, a:[to'g'ri, ...], c:0, e, t?, img?}`.
- `img/q/` — savollardagi xarita va Eyler–Venn rasmlari.

## "Jimi"
Foydalanuvchi **"Jimi"** desa — bu savollar tuzishning kelishilgan namunasi.
Qoidalar, savol turlari, tarkibi va asboblar: `jimi/README.md`.
Asboblar `jimi/` papkasida (`qlib.py`, `build.py`, `ovl.py`, `t20.js`, `mapgen/`).

## «Tarix fani metodikasi» bo‘limi (`sections.metodik`)
- Savollar **maktab darsligidan olinmaydi** — faqat metodik qo‘llanmadagi qo‘shimcha
  adabiyotlar (tarixiy hujjatlar, xotiralar, tarixchilar asarlari, gazetalar) va
  darslikda yo‘q yangi ma’lumotlardan.
- Darslik testlari (`questions2.json`, shu sinf) bilan ustma-ust tushgan savollar olib tashlanadi.
- Generatorlar: `jimi/metod5.py`, `jimi/metod6.py`, `jimi/metod7j.py`, `jimi/metod10u.py`.

## «Qiziqarli tarix»: tangalar va o‘yinlar
- `qz_*` bo‘limlari (va Jumanji `jm1`) **umumiy reytingga qo‘shilmaydi** — `🪙 tanga` beradi
  (`cnQuiz`, `cnGame` – `index.html`; server `in_rating()` va `leaderboard()` ham ularni chiqarib tashlaydi).
- Tangalar: oddiy bo‘limlar 5 tagacha (100% – 10), yozma/xarita 20 tagacha (100% – 40),
  shaxmat/shashka g‘alabasi 10/20/40. «Tarixiy qal’a» (`qalaScreen`, `QA_ST`) – serversiz, kompyuterga qarshi.
- Mantiq (`mantiqScreen`, ma’lumot `MN_D`: davlat–hukmdor–poytaxt–davr) – g‘alaba 10/20/40;
  anagramma (`anagramScreen`, so‘zlar `qz_tshaxs`, `qz_davlat`, `qz_atama` dan) – 5/7/10 tangagacha.
- Krossvord (`krossScreen`, har safar `krBuild` tuzadi) – 10/20/40; so‘z zanjiri (`zanjirScreen`) – 5/7/10.
  Ikkalasi `wbAll()` so‘zlar bazasidan (anagramma + `MN_D` + `QA_ST` qo‘shnilari) foydalanadi.
- Xronologiya (`xronScreen`, voqealar `qz_yil` kartalari + `XR_EX`) – 5 bosqichda voqealarni tartiblash, 5/7/10 tangagacha.
