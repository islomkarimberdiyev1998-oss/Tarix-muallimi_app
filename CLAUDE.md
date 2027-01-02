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
- Generatorlar: `jimi/metod5.py`, `jimi/metod6.py`, `jimi/metod7j.py`, `jimi/metod7u.py`, `jimi/metod10u.py`, `jimi/metod10j.py`.

## «Qiziqarli tarix»: tangalar va o‘yinlar
- `qz_*` bo‘limlari va Jumanji (`jm1`) **umumiy reytingga qo‘shilmaydi** —
  `🪙 tanga` beradi (`cnQuiz`, `cnGame` – `index.html`; server `in_rating()` va `leaderboard()` ham ularni chiqarib tashlaydi).
  Xronogame va Krossvord ham endi faqat tanga beradi, lekin avval olingan `xg-*`/`kr-*` ballari reytingda qoladi.
  Shaxmat/Shashka Elo reytingi alohida qoladi, g‘alabalar qo‘shimcha ravishda tanga beradi.
- Tangalar: oddiy bo‘limlar, anagramma, cheynvord, Xronogame bosqichi 5 tagacha (100% – 10);
  yozma/xarita/tarixiy mantiq (`CN_HARD`) 20 tagacha (100% – 40); krossvord 20, jon yo‘qotmasa 40;
  shaxmat/shashka partiyasi 10/20/40 (durang – yarmi, har daraja kuniga 3 marta).
- «Tarixiy qal’a» (`qalaScreen`, `QA_ST`) – tangalar sarflanadigan o‘yin, serversiz, kompyuterga qarshi.
  Ko‘rinish: hukmdorlar – animatsion multfilm portretlari (`QA_FACE`, `qaFace`: ko‘z qisadi, bosh tebranadi), davlat bayroqlari (`QA_FL`, `qaFlag`, hilpiraydi), `qaCrest`/`qaRuler`;
  xarita – izometrik orol, bitta SVG (`qaMapSvg`, proyeksiya `qaJ`, 3D bloklar `qaBox`/`qaRoofG`/`qaCyl`/`qaDome`): har yer bloklardan devorli alohida qo‘rg‘on (`qaWalls`), olinmagan – qora, sotib olinadigan – yorug‘roq (oltin chiziq, narx), keyingi bosqichdagi – xira 🔒; atrofi o‘rmon; 🔍 – yaqinlashtirish (`QA_ZM`);
  binolarda ishlayotgan aholi (`qaScene` → `{g: yer, s: [[x,y,svg]]}` chuqurlik bo‘yicha saralanadi, odam `qaP`/`qaM`, CSS animatsiyalar `.qa-sv .a*`).
- «Mantiqiy jumboq» (`qz_jumboq`, `jumboqScreen`, ma’lumot `MN_D`: davlat–hukmdor–poytaxt–davr) – 10/20/40.
- «So‘z zanjiri» (`qz_zanjir`, `zanjirScreen`, so‘zlar `wbAll()`: `qz_tshaxs`, `qz_davlat`, `qz_atama`, `MN_D`, `QA_ST`) – 5/7/10.


## «Tarix fani Olimpiadasi testlari» bo‘limi (`sections.olimpiada.topics`)
- Generator va andoza: `jimi/olimp.py` (`TESTS` ga yangi olimpiada qo‘shiladi: ball oraliqlari + kalit).
- Har savolda `b` (ball), testda `pm` = ballar yig‘indisi, `ord:1` (asl tartib), `fx:1` (variantlar A–D tartibida).
- Mashq variantlari (har sinfga 2 ta, `ol{G}v2`, `ol{G}v3`): `jimi/olimp_m9.py`, `olimp_m10.py`, `olimp_m11.py` – **faqat yangi darsliklar** mazmunidan
  (9: XVI–XIX asr, 10: XIX oxiri–1991, 11: 1991–hozir); to‘g‘ri javob birinchi yoziladi,
  `testc()` variantlarni barqaror aralashtiradi, kalitni tuzadi, Venn (`('venn',I,II)`) va yulduzchali xaritani (`('map',hudud,lon,lat)`) chizadi.
- Ilova to‘g‘ri javoblar ballini qo‘shadi; ligaga `PT_MAX` (50) ballikka aylantirib yoziladi. Savol ekrani – QUIZ dizayni (`.oq*`).

## Eski darslik — 5-sinf «Tarixdan hikoyalar»
- Generator: `jimi/eski5.py` (savollar `eski5_1..4.py`, yordamchi `eski5_q.py`, `tf()` – To‘g‘ri/Noto‘g‘ri) → `sections.eski.grades['5'].topics` (e5p0…e5p52). Savollar sodda.

## «Yangilangan darsliklar» — 6-sinf (2022, Qadimgi dunyo tarixi)
- Generator: `jimi/yangi6.py` (savollar `yangi6_1..4.py`, yordamchi `yangi6_q.py`) → `sections.yangi.grades['6'].topics`.
- Ligalar (`LG`, index.html): 60 ta, har 200 ballda bittadan (200…12 000), 4 davra (`LG_R1/R2/R3`); har liga uchun `LGG` da ikonka bo‘lishi shart.

## Ochkoni tangaga almashtirish
- Reyting sahifasida `exCard()`: 100 ochko → 10 🪙 tanga (`EX_R`/`EX_C`, serverda `EX_RATE`/`EX_COINS` – bir xil bo‘lishi shart); almashtirilgan ochko reytingdan ayiriladi.
- Server: `exchanges(user_id, rid, pts, coins)`, `/api/exchange` (`rid` takrorlansa qayta ayirilmaydi), `leaderboard()` ayiradi; `/api/sync`, `/api/me` → `ex`; ilova `setEx()` bilan tangani qo‘shadi (`ex_pts`, `ex_coins`).

## Bankdan qo‘shimcha variantlar (2-to‘lqin)
- `python3 jimi/bank_var2.py` → `ms-18`, `ms-19`, `att-y11`, `att-y12`, `ol{9,10,11}v4/v5` (`olimp.py` ularni saqlaydi). `bank_var.py` ni endi qayta ishga tushirmang – eski variantlar tarkibi o‘zgaradi.

## «Qiziqarli tarix» → «Tarixiy mantiq» (`sections.qz_mantiq`)
- Generator: `jimi/mantiq.py` – rasmli savollar (`img/qz/mantiq/mN.jpg`), javob yoziladi (`w`).
- Ikonka: `img/qz/mantiq.svg`; `QZ` ro‘yxatida (index.html) `qz_mantiq`.

## Instagram kartochkalari
- `node jimi/insta/cards.js [kun] [soni]` → `jimi/insta/out/kun-N/` (gitignore): har savolga `NNN-savol.png`, `NNN-javob.png` (1080×1080) va `matnlar.txt` (post matni, xeshteglar, kalit).
- Savollar ikkala JSON dan, qat’iy tartibda; har kun keyingilari olinadi (takrorlanmaydi).

## «Pedagogika + Kasb standarti» bo‘limi (`sections.pedagogika`)
- Generator: `jimi/ped_att.py` ← `jimi/ped_att_data.json` (attestatsiya namunasidagi 5 variantning 36–50-testlari, tahlilsiz) → `ped-at1…ped-at5` (15 tadan). Bo‘lim to‘liq qayta yoziladi.

## «Attestatsiya» bo‘limi – namunaviy variantlar
- Generator: `jimi/att_y.py` → `att-y1`, `att-y2`, `att-y3`…`att-y6` (`att_y3.py`…`att_y6.py`) (50 savol: 1–35 `cat:'Tarix'`, 36–50 – kasb standarti / pedagogik mahorat; `exam:1`, `min:120`).
  To‘g‘ri javob birinchi yoziladi, variantlar barqaror aralashtiriladi; Venn, xarita (raqamli belgilar) va ustunli diagramma rasmlari `img/q/att-y*-N.svg`.

## Sulolalar va 6-sinf «Shaxsni top»
- Sulolalar (`SUL`, `sulolaScreen`) – Kurslar → 📚 Qo‘llanma → 👑 Sulolalar (Qiziqarli tarixda emas).
- `jimi/shaxs6.py`: suratli savollar ta’rif bo‘yicha beriladi, surat `ri` maydonida – faqat to‘g‘ri javobdan keyin ko‘rsatiladi.

## «Cheynvord» o‘yini (`sections.qz_soz.puzzles`)
- Generator: `jimi/soz.py` (mavzu → so‘z + izoh) → 12×12 harflar to‘ri, so‘zlar faqat o‘ngga/pastga; ch, sh, g‘, o‘ – bitta katak; har so‘z to‘rda bir marta uchraydi.
- Ilovada `sozList()`/`sozPlay()`: surib yoki birinchi va oxirgi harfni bosib belgilanadi, to‘g‘ri bo‘lsa 👍 va izoh; natija `localStorage` `sz_<id>`.

## «Anagramma» (Qiziqarli tarix, `anagram.json`)
- Generator: `jimi/anagram.py` → `anagram.json` (alohida fayl, ilova bo‘limni ochganda yuklaydi): yangi darsliklar 5–11-sinf, har mavzuga 5 ta.
- So‘z – mavzu savolining to‘g‘ri javobi (son, kelishik qo‘shimchasi, «va» bo‘lganlar tashlanadi), shart – savol; yetmaganlari `jimi/anagram_qo.py` (`QO[mavzu_id]`).
- Harflar barqaror aralashtiriladi; o‘, g‘ – bitta harf. Ilovada `anList()`/`anPlay()`, natija `localStorage` `an_<id>`.

## «Atamalar» (Qiziqarli tarix, `sections.qz_atama`)
- Generator: `jimi/atama.py` ← `jimi/atama_data.json` (tarix atamalari lug‘ati, 4 qism: 6–11-sinf, 11 kitob, 2763 atama). Bo‘lim to‘liq qayta yoziladi.
- Savol – izoh (atama «……» bilan yashiriladi), javob – atama, 3 ta variant shu kitobdan; har kitob ~25 talik testlar, `grp` – ro‘yxatdagi sarlavha.
- Savol ekrani – rasmdagi dizayn (`.aq*`: katakli binafsha fon, sariq–pushti hoshiyali savol oynasi, a–d tugmalar). `jimi/qiziq.py` endi qz_atama ni yozmaydi.

## Bosh sahifa – «Kun aforizmi»; Reyting – shohsupa
- `APH` (index.html) – `[aforizm, muallif]` ro‘yxati, har kuni bittasi (`day % APH.length`); muallif qavs ichida.
- Reytinglar (umumiy, Tezkor quiz, Shaxmat/Shashka) 100 tadan sahifalab beriladi (`off`, `RATE_MAX` 1 000 000; ilovada `moreRows` – «Yana ko‘rsatish»).
- `podium(top)` – 1-2-3 o‘rinlar shohsupasi Reyting sahifasida («Umumiy reyting» kartasi, `topCard`), ism va ballar `/api/top` dan.

## Milliy sertifikat variantlari
- `jimi/ms_variant2..6.py` – har biri `ms-N` (35 test + 10 yozma); 6-variant mavjud bo‘lsa almashtiradi.
- `jimi/ms_variant11..13.py` → `ms-11`…`ms-13` (umumiy yordamchi `jimi/ms_q.py`: `mc`, `map`, `venn`, `af`, `wq`, `save`).
- `jimi/ms_pdf.py` ← `jimi/ms_pdf_data.json` → `ms-7`…`ms-10` (2025-yil may sinovlari: 23-may, 24-may va 2 ta namunaviy variant); xarita `img/q/msN-map1.jpg`, Venn `msN-venn1.svg` (skript chizadi). Muallif ismlari va havolalar yozilmaydi.

- `python3 jimi/bank_var.py` – savollar bankidan (yangi darsliklar 6–11) takrorsiz variantlar: `ms-14…ms-17` va `att-y7…att-y10` (yo‘lakda 8–11-kataklar) (36–50 – `pedagogika` to‘plamlaridan).
- `python3 jimi/ms_print.py [ms-7]` – ilovadagi variantni (35 test + 10 yozma) javobsiz PDF qiladi → `mita_out/msprint/` (+ `-kalit.txt`).

## «Mita» qo‘llanma kartalari
- `python3 jimi/mita/qollanma.py [id|all]` ← `jimi/mita/qollanma_data.py` (`QOL`: id, sarlavha, [(ma’lumot, javob)]) → `mita_out/qollanma/`:
  jadval-rasm `qollanma_ID.jpg` (№ | Savol / Ma’lumot | Javob, yillar qizil, pastda @tarix_muallimi) va nusxa olinadigan matn `qollanma_ID.txt` («✅ ma’lumot» / «➖ javob»).
- Qator 3-elementi – o‘z stikeri (✅ o‘rniga); mavzu 4-elementi `{'font':'cinzel','txt':'bold'}` – rasmda javob Cinzel shriftida, matnda Unicode qalin harflarda (namuna: `yunon_xudolari`).

## «tarix_muallimi Xronologiya Kitob» va «Xronogame»
- `python3 jimi/xrono.py <PDF...>` ← xronologiya PDF’lari (6–11-sinf, yangi darsliklar) → `xrono.json` (faqat sana va voqea; mualliflar yozilmaydi), ilova ochganda yuklaydi.
- Kurslar → 📚 Qo‘llanma → «tarix_muallimi Xronologiya Kitob» (`xrList`/`xrBook`: bo‘limlar, qidiruv).
- Qiziqarli tarix → «Xronogame» (`QZ` `qz_xrono`, `xgScreen`/`xgPlay`): 70 bosqichli yo‘lak (chetida 622, 1370, 1501, 1776, 1991), har bosqichda 6 yil (yashil, o‘sish tartibida) – 6 voqea (sariq), 3 yurakcha; 👍/✋; 0 xato ⭐⭐⭐, 1 – ⭐⭐, 2 – ⭐; o‘tilgan bosqich tanga beradi (`xgCoin`: ⭐⭐⭐ – 10, kuniga bir marta; avval olingan `xg-K` ballari reytingda qoladi). Holat `localStorage` `xg_st`.

## «Zanjir» – kunlik 30 talik test PDF
- `python3 jimi/zanjir/zanjir.py N` ← `jimi/zanjir/zanjir_data.py` (`DAYS[N] = (sana, 30 savol)`; savol: (tur, sinf, matn, [to‘g‘ri, xato×3])) → `mita_out/zanjir/Zanjir-N.pdf` + `-kalit.txt`.
- Faqat yangi darsliklar (5–11-sinf), turli test turlari (oddiy, moslash, xron, tn, ortiqcha, nuqta, sabab, hisob, tanlash); oxirgi sahifa – javoblar kaliti. Har kuni N bittaga oshadi (№1 – 15.12.2026).

## «Bob testi» – boblar bo‘yicha PDF testlar
- `python3 jimi/bobtest.py [6 7j 7u 8j 8u]` → `mita_out/bobtest/<kitob>/<kitob>-NN-test.pdf` (+ `-kalit.txt`): yangi darslik mavzulari ketma-ket 10 bobga (savollar soni bo‘yicha) bo‘linadi, har bobga 30 test bankdan (mavzulardan teng, barqaror seed); kalit oxirgi sahifada. Uslub – «Zanjir».

## «Krossvord» (Qiziqarli tarix, `sections.qz_kross.puzzles`)
- Generator: `jimi/kross.py` (so‘zlar ro‘yxati `P`: 6-sinf, 7j, 7u, 8j, 8u – atama / joy / shaxs) → gorizontal va vertikal kesishgan to‘r (≤15×15, o‘/g‘ – bitta katak).
- Ilovada `krList()`/`krPlay()`: savolni bosib javob yoziladi; 5 ta jon (xato – 1 jon); yechilsa 20 tanga, jon yo‘qotmasa 40 (kuniga bir marta; avval olingan `kr-<id>` ballari reytingda qoladi). Fon `img/qz/kross_bg.svg` (o‘rmon, kamon, qilich, Xitoy devori, ilk samolyot, lochin, Registon). Holat `localStorage` `kr_<id>`.
- `jvBadge()` – 2026-yil 21-dekabrgacha test sahifalarida (`start`, `ask`) past burchakda `img/javohir.jpg` va «Javohir bizning faxrimiz».

## «CHEMPION» viktorinasi (29-dekabr, 09:00–10:00, o‘quvchilar uchun; avvalgi nomi «MITA viktorinasi»)
- Bosh sahifada qizil «CHEMPION viktorinasida ishtirok eting!» banneri (`vkBanner`, `VK_T1` gacha) → `vkScreen`: «⚠️ Muhim eslatma», ariza (ism, familiya, maktab, fan, daraja: `68`, `69`, `610`, `611` – 6–8 … 6–11-sinf «(ikkinchi chorakgacha)»).
- 29-dekabr 09:00–10:00 (Toshkent): «Boshlash» – 40 savol, bir marta, 10:00 da yakunlanadi (`vkStart`/`vkFinish`, EX imtihon dvigateli, `t.vk`); shu oraliqda baza qulflanadi (`vkLock()` – bosh sahifa bo‘limlari va Kurslar → Qo‘llanma, admin mustasno).
- Savollar: `python3 jimi/viktorina.py` → `vk.json`: oldingi sinflar – butun darslik, oxirgi sinf – `CUT` (ikkinchi chorak oxiri); murakkab savollar + 5 ta xarita/Venn; olimpiada nisbatidagi ball `b` (1–10: 0,65; 11–25: 1,2; 26–40: 1,7 = 50), to‘g‘ri javob o‘rni teng.
- Fanlar (`VK_FAN`, ikonkali): tarix, ingliz, ona, rus, matem, fizika, kimyo, bio, geo, huquq. Savollar: tarix – `vk.json` `cls`, boshqa fan – `vk.json` `fan[<fan>].cls[<daraja>]` (`{title, questions}`); bo‘lmasa formada «tez orada» (tanlab bo‘lmaydi).
- Matematika: `python3 jimi/chempion_matem.py` → `vk.json` `fan.matem` (olimpiada III bosqichi qolipida 9/10/11-sinf, 30 savol: 0,9/1,5/2,6 = 50 ball; 68 ← 9-sinf testi; javoblar skriptda assert bilan tekshiriladi) + javobsiz PDF `mita_out/chempion/`. `viktorina.py` `fan` ni saqlab qoladi.
- Fizika, Kimyo, Biologiya, Ona tili, Rus tili, Ingliz tili, Geografiya, Huquq: `python3 jimi/vkfan.py` ← `jimi/vkfan/<fan>.py` (`L[daraja]` = 30 ta, to‘g‘ri javob birinchi; olimpiada namunalariga yaqin, lekin bir xil emas) → `vk.json` `fan` (boshqa fanlarni o‘chirmaydi); ball 1–10: 0,9; 11–20: 1,5; 21–30: 2,6 (= 50).
- Eski arizalar (`VK_ROUND`, server): `settings.vk_round` boshqacha bo‘lsa, bir marta `vk_apps_arx` ga nusxa olinib, daraja `68` dan boshqa bo‘lmagan (eski sinf formatidagi) arizalar 6–8-sinf (`68`, fan `tarix`) ga o‘tkaziladi.
- Server (`bot/server.py`): `vk_apps` (+`school`, `fan`), `vk_res` (+`ball`, `fan`); `/api/admin/vk` → `groups` (fan × daraja); `/api/vk/me`, `/api/vk/apply`, `/api/vk/result` (faqat `VK_DAY` 09:00–10:15), `/api/admin/vk` – daraja bo‘yicha reyting (ball ↓, vaqt ↑): 1–3 – CHEMPION sertifikati, 4–7 – maqtov yorlig‘i (`award`).
- Sertifikatlar: `node jimi/sertifikat/make.js` → `bot/vk_cert_1..7.jpg` (1–3 CHEMPION, 4–7 maqtov; `--namuna` → `mita_out/sertifikat/`); server `run_vk_cert()` – `VK_DAY` 10:20 dan keyin avtomatik (`maybe_vkcert`), ism/maktab/fan·daraja·ball Pillow bilan (`vk_cert_img`, `bot/cert_font*.ttf`), jadval `vk_cert`; admin `/api/admin/vk/cert` (`{test:o‘rin}` – namuna o‘ziga), `python3 server.py vkcert`.

## Kanalga avtomatik joylash (@tarix_muallimi)
- `python3 jimi/kanal.py SANA [KUN_SONI]` → `kanal/SANA/` (repoga commit, main ga): 06:00 kun aforizmi (motivatsion rasm, `APH`), 08:00 Zanjir PDF, 09–13 va 15–19 – 10 ta savol: 5 tasi rasmli (09 va 18 «Tarixiy shaxsni toping?» ← `qz_tshaxs`, 13 «Tarixiy davlatni toping?» ← `qz_davlat`, `guess_html`; 11 va 16 – Mita rasmi), 5 tasi (10, 12, 15, 17, 19) nusxa olinadigan matn (`text_q`); 14:00 Mini sertifikat – matn (10 test + kalit), 20:00 nusxa olinadigan matnli test (`type:'text'`). Toshkent vaqti.
- Qo‘lda yozilgan kunlar (`mita_data`, `zanjir_data`) bo‘lsa o‘shalar, bo‘lmasa bankdan barqaror tanlanadi. Hozir 31.01.2027 gacha tayyor – tugashidan oldin davomi yaratiladi. 7 kundan eskilari o‘chadi.
- Server (`bot/server.py`): `kanal_tick()` – `KANAL_SRC` (main, keyin branch) dan `kanal.json` ni o‘qib, vaqti kelgan postni `sendPhoto`/`sendDocument`/`sendMessage` bilan kanalga yuboradi (`kanal_log`, bir marta; 3 soatdan kechikkani tashlanadi). Ishga tushishi: har so‘rovda `maybe_kanal()` (minutiga 1) va `GET /kanal/tick` (PythonAnywhere Tasks dagi curl tsikli).
- PythonAnywhere WSGI `from server import application` bo‘lishi kerak (eski `tm_server6` emas).

## «Savol-javob» va «Majburiy fan» (bosh sahifa, SECS oxirida)
- `python3 jimi/savjav.py` → `savjav.json` (`{mavzu_id: [[savol, javob, izoh?]]}`, ilova bo‘limni ochganda yuklaydi): eski va yangi darsliklar mavzulari bo‘yicha oddiy savol–javob.
  Manbalar: mavzu testlari (oddiy bir qatorlilar, «Voqea natijasi» → «… Natijasi qanday bo‘ldi?»), boshqa nashrdagi mos mavzu, metodik/olimpiada/milliy/qiziqarli bo‘limlar, atamalar lug‘ati, xrono.json – TF-IDF moslik (`MIN_SC`). Soni: `target()` – kichik ~20, o‘rtacha 40–45, katta 60+.
- Ilovada `sjScreen` (Yangi/Eski, muqovalar `cov`) → `sjTopics` → `sjTopic` («Javobni ko‘rish», «Hammasini ochish»).
- «Majburiy fan» (`sections.majburiy`): `python3 jimi/majburiy.py` → Tarix va Matematika 7 tadan, Ona tili 4 variant × 10 test (`mj-t/m1..7`, `mj-o1..4`, `grp` – fan nomi); ball umumiy reytingga qo‘shiladi; ekranda uch fan yonma-yon ustunlarda (`.mjg`, `topicsScreen`); ranglar: tarix – tillarang, ona tili – binafsha, matematika – ko‘k (ustun va test sahifalari, `data-mj`, `mjTint`).
  Tarix bankdan (6-sinf 1–5, 19–21, 33–42-§ va 7–11 O‘zbekiston tarixi), ona tili `jimi/majburiy_ona.py`, matematika javoblari skriptda hisoblanadi.
  Foydalanuvchi bergan testlar – `jimi/majburiy_pdf.py` (`mj-m4..m7` matematika, `mj-o4` ona tili – kalit foydalanuvchidan; A–D tartibida `fx:1`, ishlanishi bilan; kanal nomlari yozilmaydi).
## Soxta ballar – bloklash (admin)
- Reyting → admin → ishtirokchi sahifasida «🚫 Ballarini o‘chirish va bloklash» (`/api/admin/ban {id, ban}`): `points` o‘chiriladi, `users.banned=1` – `/api/sync` va `/api/result` qabul qilinmaydi, `leaderboard()` va faxriy yorliqdan chiqariladi; «Blokdan chiqarish» – ballar qaytmaydi. Admin ro‘yxatida 🚫 belgisi.

## «Milliy sertifikat uslubida» 50 talik PDF testlar
- `python3 jimi/mstest.py [6 8j 8u] [--javobsiz]` (javobsiz – PDF da kalit sahifasi yo‘q, `-javobsiz.pdf`) → `mita_out/mstest/<Nom>.pdf` (+ `-kalit.txt`): 1–37 A–D (Venn/xarita ham, to‘g‘ri javob o‘rni teng taqsimlanadi), 38–40 moslashtirish A–F, 41–50 yozma (a, b); jami 60 ball. Mavzu oralig‘i `RANGES` da (6: 1–21-§, 8j: 1–15, 8u: 1–99-bet ≈ 1–13-mavzu, 10u: 1–100-bet ≈ 1–16-mavzu – taxminiy; 10m: 1–17-mavzu, Turkiston muxtoriyatigacha; butun kitob: 6t 7j 7u 8jt 8ut 9j 9u). Uslub – «Bob testi».

- `python3 jimi/mstest.py s6 s7 s8 s9 s10 s11 [--javobsiz]` – har sinfga bitta variant (7–11: O‘zbekiston + jahon tarixi aralash, butun darsliklar) → `<sinf>-sinf-milliy-sertifikat*.pdf`.
- `python3 jimi/msguruh.py` → `mita_out/msguruh/NN-<kitob>.pdf` (+ `-kalit.txt`): barcha yangi darsliklar (6–11), mavzular 5–7 tadan guruh, har guruhga 40 talik javobsiz test (37 A–D + 3 moslashtirish, yozma yo‘q).
- `python3 jimi/yopiq.py` – har sinfga (6: 1–21-§, 10u: 1–26) alohida 50 talik A–D javobsiz PDF.

- `python3 jimi/qollanma611.py` ← `jimi/qollanma611_data.py` → `mita_out/qollanma/tarix-6-11-qollanma.pdf`: 6–11-sinf tayanch qo‘llanmasi (sanalar, shaxslar, atamalar, «Adashtirmang», «Eslab qoling»).

- `python3 jimi/toplam.py` → `mita_out/toplam/`: 6-sinf §1–21 100 yopiq + 100 ochiq, 8-sinf jahon+O‘zbekiston aralash 20 talik 2 variant (javobsiz, kalit alohida).

## «Mavzu testi» – tanlangan mavzular bo‘yicha PDF (javob har savol ostida)
- `python3 jimi/mavzutest.py <sinf> <mavzu raqamlari…>` (masalan `5 25 26 27`) → `mita_out/mavzutest/<sinf>-sinf-<…>-mavzu.pdf` (javobli) + `-oquvchi.pdf` (javobsiz, F.I.Sh., kalit oxirgi sahifada) + `-kalit.txt`: yangi darslik (questions.json) mavzularining barcha testlari, har savol ostida «✅ Javob» va izoh; to‘g‘ri javob o‘rni A–D bo‘yicha teng.

## «Tezkor quiz» (bosh sahifa, SECS oxirida, `tq:1`)
- `python3 jimi/tezkor.py` → `tezkor.json` (ilova bo‘limni ochganda yuklaydi): yangi va eski darsliklar (5–11-sinf) mavzulari raqami bo‘yicha 5 tadan guruh (1–5, 6–10 …; savoli kam guruh oldingisiga qo‘shiladi), har guruhga 20 test, 15 daqiqa, to‘g‘ri javob – 1 ball; id `tq-<y|e><sinf><j|u|>-N`.
- Ilovada `tqScreen` (Yangi/Eski) → `tqBook` → `tqQuiz` (mavzular, ism-familiya, «Boshlash», reyting jadvali `tqTable`: o‘rin, ism familiya, ball, vaqt) → EX dvigateli (`t.tq`) → `tqFinish` (xatolar ro‘yxati). Natija `localStorage` `tq_done`, ism `tq_name`.
- Server: `tq_res` (user_id, qid – PK, faqat birinchi urinish), `/api/tq/result`, `/api/tq/top` (ball ↓, vaqt ↑, bloklanganlar chiqmaydi), `/api/tq/mine`.
- Maxsus «Yillar» quizlari: `jimi/tezkor_yil.py` (`YIL`: id `tq-<≤8 belgi>-N`, kitob, mavzular, (mavzu, yil, voqea)) – kitob oxiriga qo‘shiladi (25 savol, variantlar – yaqin yillar). Guruhga havola `https://t.me/Tarixustoz_bot?startapp=tq_<id>` (`tqDeep()` quizni ochadi).

## «Shaxmat» (Qiziqarli tarix, `QZ` `qz_shaxmat`, `ch:'ch'`)
- `shaxmat.js` – qoidalar (`Pos`, perft bilan tekshirilgan) va kompyuter raqib (`think(moves, lv, ms)`): sahifada `window.Shax`, shu faylning o‘zi Web Worker (CSP `worker-src 'self'`).
- Ilovada `chScreen` (daraja, vaqt, set, reyting, reglament) → `chGame`; holat `localStorage` `ch_st`, mening reytingim `ch_me`, yuborilmagan natijalar `ch_q`. Ochko yarimtalarda saqlanadi (2/1/0).
- Set 3/5/7 partiya; g‘alaba 👍, durang 🤝, mag‘lubiyat 👎; set g‘alabasi – `img/qz/shax_win.png`. Vaqtlar `CH_TC`.
- Server: `ch_users`, `ch_games`, `/api/ch/result` (partiya bir marta), `/api/ch/top`; Elo – `ch_elo` (ilovadagi `chElo` bilan bir xil bo‘lishi shart), boshlang‘ich 1000, umumiy ligaga qo‘shilmaydi.

## «Shashka» (Qiziqarli tarix, `QZ` `qz_shashka`, `ch:'sh'`)
- Ekranlar shaxmat bilan umumiy (`ch…` funksiyalari), joriy o‘yin `GK` (`ch`/`sh`), farqlari `GG[GK]`; `localStorage` `sh_st`, `sh_me`, `sh_q`, `sh_op`.
- `shashka.js` – 64 katakli rus shashkasi (majburiy urish, orqaga urish, uchar damka, urish paytida damka bo‘lib davom etish) va raqib; `window.Shash` / Web Worker. Yurish – kataklar zanjiri (`c3e5g7`).
- Durang: 3 marta takrorlanish, 15 yurish faqat damkalar, kelishuv. Server: `sh_users`, `sh_games`, `/api/sh/result`, `/api/sh/top` (shaxmat bilan bitta kod, `k` – old qo‘shimcha).

## Reklama videosi (Mini App)
- `jimi/reklama/src/`: `cap.js` (playwright – ilova ekranlari, `node cap.js <papka>`), `tts.py` (o‘zbekcha ovoz – edge-tts `uz-UZ-SardorNeural`, proxy CA `/root/.ccr/ca-bundle.crt`), `lines.txt` (har qator – bitta sahna), `music.py` (128 BPM shiddatli musiqa, «BEPUL» oldidan riser), `render.py` (PIL kadrlar + ffmpeg → `reklama.mp4`, ovoz ostida musiqa pasayadi). Ekran suratlari `jimi/reklama/*.jpg`.
- «Orbita» videosi: `python3 jimi/reklama/src/orbita.py <papka>` – qahramon reaksiyalari (`boy0..3`, `old0..3` + rembg `isnet-anime` niqoblari `*_m.png`) atrofida darslik muqovalari (`COV`) va bo‘lim kartalari aylanadi → `<papka>/orbita.mp4` (29,5 s). To‘liq 7 sahnali variant (61 s): `orbita2.py <papka>`. O‘zbekcha ovoz: `voice.py <papka>`.

## «Mario» – mavzulashgan testlar (5–11-sinf)
- `python3 jimi/mario.py [5 6 7j 7u … 11j 11u]` → `mita_out/mario/[kitob/]`: javobsiz PDF (40 test, mavzu sarlavhalari bilan) + kalit; 6-sinf – 9 guruh (1–5, 6–10 … 46–50), 7–11 – ketma-ket 5–7 mavzu (7u da 11–12).

## Qo‘shimcha kitoblar – «Yangilangan darsliklar», 11-sinf tagida (`kitoblar.json`)
- `us1` – «Qamariddin Usmonov 1-qism» (O‘zbekiston 1917–1991, 19 mavzu), `us2` – «Qamariddin Usmonov 2-qism» (istiqlol davri, 22), `lf` – «Mo‘yli Falsafa: Jahon tarixi» (1918–2008, 36).
- `python3 jimi/kitob/build.py` ← `jimi/kitob/<kitob>-NN.txt` (`# mavzu nomi`, keyin `savol|to‘g‘ri|xato|xato|xato`) → `kitoblar.json`; har mavzuga 70 test. Mavzu fayli yo‘q bo‘lsa – hali tuzilmagan.
- Qoida: son, foiz, yil, sana va voqea-hikoya savol qilinmaydi – faqat joy nomlari, ismlar, atamalar, tashkilotlar, shartnomalar. Skript raqamli qatorni rad etadi.

## `/cloud-to-zoom` – bulutdan zoom videosi (loyiha skill'i)
- `.claude/skills/cloud-to-zoom/` (`SKILL.md`, `cloud_zoom.py RASM CHIQISH.mp4 [--x --y] [--dur] [--zoom] [--size]`) → `mita_out/teaser/` (gitignore): bulut bilan boshlanib, bulutlar tarqaladi, kamera nishonga yaqinlashadi.

## Video effektlar – 17 ta loyiha skill'i (`/orbit`, `/glass-type` …)
- Dvigatel `.claude/skills/video-fx/fx.py EFFEKT KIRISH CHIQISH.mp4 [--text --items --imgs --bg --next --x --y --dur --size --music]` (rasm yoki video → MP4; odam niqobi – rembg `u2net_human_seg`). Har effektga `.claude/skills/<effekt>/SKILL.md`. Natija `mita_out/fx/`.
- Effektlar: orbit, couch-wall, ui-world, frame-break, digital-zoom, phone-mockup, checklist, headline-wall, zoom-through-cut, chart-grow, pull-back-reveal, green-screen, paper-cut, doodle-boil, vertigo, cover-story, glass-type.

## Darsliklar sahifalari foni
- `python3 jimi/fon_kitob.py` → `img/fon/yangi.jpg`, `eski.jpg` (muqovalar `COV` dan, javonda sinf tartibida); `gradesScreen` da `.fon`. Muqova o‘zgarsa skriptni qayta ishga tushiring.
- Shu ikki skript bosh sahifa kartalari belgisini ham yasaydi: `img/fon/ic_{eski,yangi,milliy}.jpg` (emoji o‘rniga, `.sec img.ic.pic`).
- Darslik belgilari – 7, 8, 9-sinf kitoblari. Olimpiada: `img/fon/olimp.jpg` (foydalanuvchi bergan rasm, bo‘lim sahifasi tepasida) va `ic_olimp.jpg` (karta belgisi).
- Qiziqarli tarix kartasi belgisi – `img/fon/ic_qiziq.jpg` (foydalanuvchi bergan «Strategy Games» gerbi).
- Majburiy fan kartasi belgisi – `img/fon/ic_majburiy.webp` (foydalanuvchi bergan «Majburiy fanlar» gerbi, shaffof fon).
- Tezkor quiz va Savol-javob kartalari – `img/fon/ic_tezkor.jpg`, `ic_savjav.webp` (foydalanuvchi bergan rasmlar).
- Diagnostik testlar kartasi – `img/fon/ic_diag.webp` (foydalanuvchi bergan rasm, shaffof fon).
- `python3 jimi/fon_sert.py` → `img/fon/milliy.jpg` (Milliy sertifikat sahifasi, `epScreen`). Faqat «NAMUNA» bezak sertifikatlar – haqiqiy odamning sertifikati, surati yoki raqamlari ishlatilmaydi.

## «Ustozlar uchun» bo‘limi (`ustozScreen`, avatar `img/ustoz.jpg`)
- Bosh sahifada `SECS` dagi `ustoz` (`uz0:1`); `uz:1` bo‘limlar (attestatsiya, metodik, pedagogika) faqat uning ichida ko‘rinadi.
- `oyinlar.js`: ta’limiy o‘yinlar (arqon tortish, baraban, juftini top, ballik savollar – reytingga qo‘shilmaydi) va interfaol metodlar (`METODLAR`). Rasmlar `img/oyin/`.
- Savollar: `python3 jimi/oyin.py` → `oyin/5.json`…`11.json` (`books[""|uz|jahon]` – mavzular ilova tartibida; `q` – aralash daraja, `w` – «Juftini top» so‘zlari).
- Har o‘yinda: sinf → (7–11) kitob → mavzu rangli yumaloq raqamlardan (`oySetup`). «Juftini top» – 5×4 yopiq katak, bir xil so‘z juftlari.
