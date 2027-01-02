"""«Zanjir» – kunlik 30 talik test (yangi darsliklar, 5–11-sinf), PDF.
Har kun: N -> (sana, [savollar]). Savol: (tur, sinf, matn, [TO‘G‘RI, xato, xato, xato]).
Variantlar zanjir.py da barqaror aralashtiriladi va kalit tuziladi.
Turlar: oddiy, moslash, xron, tn (to‘g‘ri/noto‘g‘ri), ortiqcha, nuqta, sabab, hisob, tanlash (bir nechta to‘g‘ri).
"""

DAYS = {}

DAYS[1] = ('2026-12-15', [
    # ---- 5–6-sinf ----
    ('hisob', 5, "Mil. avv. 330-yildan milodiy 70-yilgacha necha yil o‘tgan? (Eslatma: «0-yil» bo‘lmagan.)",
     ["399 yil", "400 yil", "260 yil", "401 yil"]),
    ('oddiy', 5, "Quyidagilardan qaysi biri arxeologik (moddiy) manba hisoblanadi?",
     ["qazishmada topilgan sopol idish parchasi", "«Boburnoma» asari", "xalq dostoni «Alpomish»", "tarixchining kundaligi"]),
    ('moslash', 6, "Qadimgi davlatlarni ularga xos ma’lumotlar bilan moslashtiring.\n"
     "1) Qadimgi Misr; 2) Bobil; 3) Qadimgi Hindiston; 4) Qadimgi Xitoy.\n"
     "a) Hammurapi qonunlari; b) varna tizimi; c) piramidalar; d) Buyuk devor.",
     ["1-c, 2-a, 3-b, 4-d", "1-a, 2-c, 3-b, 4-d", "1-c, 2-b, 3-a, 4-d", "1-c, 2-a, 3-d, 4-b"]),
    ('tn', 6, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Zardushtiylarning muqaddas kitobi – «Avesto».\n"
     "2) Spitamen Kir II ga qarshi qo‘zg‘olon ko‘targan.\n"
     "3) Marafon jangi mil. avv. 490-yilda bo‘lgan.",
     ["T, N, T", "T, T, N", "N, N, T", "T, T, T"]),
    ('ortiqcha', 6, "Ortiqcha javobni toping: qadimgi Xorazm yodgorliklari.",
     ["Afrosiyob", "Tuproqqal’a", "Qo‘yqirilganqal’a", "Ayozqal’a"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\nMil. avv. 329-yilda … A … qo‘shinlari O‘rta Osiyoga bostirib kirdi. "
     "Ularga qarshi so‘g‘dlik sarkarda … B … boshchiligida qo‘zg‘olon ko‘tarildi.",
     ["A – Aleksandr Makedonskiy; B – Spitamen", "A – Kir II; B – To‘maris", "A – Doro I; B – Shiroq", "A – Aleksandr Makedonskiy; B – Muqanna"]),
    ('oddiy', 6, "Kushon podsholigining eng qudratli podshosi, buddaviylikni qo‘llab-quvvatlagan hukmdor kim?",
     ["Kanishka", "Kujula Kadfiz", "Doro I", "Ashoka"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Aleksandrning O‘rta Osiyoga yurishi; 2) Kir II ning massagetlar bilan jangda halok bo‘lishi; "
     "3) Kushon podsholigining tashkil topishi; 4) Doro I ning saklarga yurishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Ismoil Somoniy maqbarasi qaysi shaharda joylashgan?",
     ["Buxoroda", "Samarqandda", "Termizda", "Marvda"]),
    ('moslash', 7, "Allomalarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1) Muhammad al-Xorazmiy; 2) Ahmad al-Farg‘oniy; 3) Abu Rayhon Beruniy; 4) Abu Ali ibn Sino.\n"
     "a) «Hindiston» asari; b) «Tib qonunlari»; c) algebra fanining asoschisi; d) Nil daryosida suv o‘lchagich qurdirgan.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('oddiy', 7, "800-yilda Rimda imperator toji kiygan franklar qiroli kim?",
     ["Buyuk Karl", "Xlodvig", "Karl Martell", "Pipin Qisqa"]),
    ('sabab', 7, "751-yilgi Talas jangining madaniy oqibati sifatida qaysi biri ko‘rsatiladi?",
     ["qog‘oz tayyorlash sirining Samarqandga, keyin Arab dunyosiga tarqalishi",
      "Xitoyning O‘rta Osiyoni butunlay bosib olishi",
      "Buyuk ipak yo‘lining butunlay to‘xtab qolishi",
      "buddaviylikning Movarounnahrda davlat diniga aylanishi"]),
    ('oddiy', 7, "Qoraxoniylar davlatida islomni birinchi bo‘lib qabul qilgan hukmdor kim?",
     ["Sotuq Bug‘raxon", "Ismoil Somoniy", "Mahmud G‘aznaviy", "Alptegin"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1220-yilda Xo‘jand mudofaasiga boshchilik qilgan sarkarda kim?",
     ["Temur Malik", "G‘oyirxon", "Jaloliddin Manguberdi", "Najmiddin Kubro"]),
    ('xron', 8, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Anqara jangi; 2) Mahmud Torobiy qo‘zg‘oloni; 3) Chingizxonning O‘tror qamali; 4) Amir Temurning Balx qurultoyida oliy hukmdor deb e’lon qilinishi.",
     ["3, 2, 4, 1", "2, 3, 4, 1", "3, 4, 2, 1", "3, 2, 1, 4"]),
    ('tanlash', 8, "Faqat Mirzo Ulug‘bekka oid ma’lumotlarni tanlang.\n"
     "1) Samarqandda rasadxona qurdirgan; 2) «Ziji jadidi Ko‘ragoniy» asarini yaratgan; "
     "3) 1402-yilda Anqara jangida g‘alaba qozongan; 4) Buxoro va G‘ijduvonda madrasa qurdirgan; 5) «Xamsa»ni yozgan.",
     ["1, 2, 4", "1, 3, 5", "2, 3, 4", "1, 2, 5"]),
    ('oddiy', 8, "Yuz yillik urushda Orlean qamalini yorib o‘tgan fransuz qahramoni kim?",
     ["Janna d’Ark", "Karl VII", "Edvard III", "Jan Gus"]),
    ('oddiy', 8, "1453-yilda Konstantinopolni egallagan usmonli sulton kim?",
     ["Mehmed II", "Boyazid I", "Sulaymon Qonuniy", "Murod I"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Alisher Navoiyning «Xamsa»si beshta dostondan iborat.\n"
     "2) Ulug‘bek rasadxonasi Buxoroda qurilgan.\n"
     "3) Amir Temur 1405-yilda O‘trorda vafot etgan.",
     ["T, N, T", "T, T, N", "N, N, T", "T, N, N"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "Muhammad Shayboniyxon qaysi yili va qayerda halok bo‘lgan?",
     ["1510-yilda Marv yaqinida", "1512-yilda G‘ijduvonda", "1501-yilda Saripulda", "1507-yilda Hirotda"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: Xiva shahridagi obidalar.",
     ["Sherdor madrasasi", "Kalta minor", "Toshhovli saroyi", "Islomxo‘ja minorasi"]),
    ('moslash', 9, "Ma’rifatparvarlarni ularning asarlari bilan moslashtiring.\n"
     "1) Sharl Monteskye; 2) Jan-Jak Russo; 3) Volter.\n"
     "a) «Ijtimoiy shartnoma haqida»; b) «Qonunlar ruhi haqida»; c) «Kandid».",
     ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-c, 2-a, 3-b"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n1709-yilda Farg‘ona vodiysida ming urug‘idan bo‘lgan … A … yangi xonlikka asos soldi. "
     "1756-yilda Buxoroda … B … sulolasi hukmronligi boshlandi.",
     ["A – Shohruxbiy; B – mang‘itlar", "A – Olimxon; B – mang‘itlar", "A – Shohruxbiy; B – ashtarxoniylar", "A – Norbo‘tabiy; B – qo‘ng‘irotlar"]),
    ('sabab', 9, "Fransiya inqilobining (1789) asosiy sabablaridan biri qaysi?",
     ["qirol mutlaq hokimiyati va «uchinchi toifa»ning huquqsizligi, davlat moliyaviy inqirozi",
      "Napoleonning Rossiyaga yurishidagi mag‘lubiyati",
      "Fransiyaning Germaniya bilan birlashishi",
      "Fransiyada krepostnoylik huquqining 1861-yilda bekor qilinishi"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1865-yilda Toshkentni egallagan rus qo‘shinlariga kim qo‘mondonlik qilgan?",
     ["M. G. Chernyayev", "K. P. fon Kaufman", "M. D. Skobelev", "A. N. Kuropatkin"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) O‘zbekiston SSRning tuzilishi; 2) Turkiston muxtoriyatining e’lon qilinishi; "
     "3) poytaxtning Samarqanddan Toshkentga ko‘chirilishi; 4) Buxoro Xalq Sovet Respublikasining tuzilishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    ('oddiy', 10, "Mahmudxo‘ja Behbudiy 1913-yilda Samarqandda chiqara boshlagan jurnal qaysi?",
     ["«Oyina»", "«Sadoi Turkiston»", "«Taraqqiy»", "«Turkiston viloyatining gazeti»"]),
    ('sabab', 10, "1916-yilgi xalq qo‘zg‘oloniga bevosita sabab bo‘lgan voqea qaysi?",
     ["mahalliy aholini front orti ishlariga safarbar qilish haqidagi 25-iyun farmoni",
      "Turkiston muxtoriyatining tugatilishi",
      "Qo‘qon xonligining tugatilishi",
      "O‘zbekiston SSRning tashkil topishi"]),
    # ---- 11-sinf ----
    ('moslash', 11, "Davlat ramzlarini ular qabul qilingan sanalar bilan moslashtiring.\n"
     "1) Davlat bayrog‘i; 2) Davlat gerbi; 3) Davlat madhiyasi.\n"
     "a) 1992-yil 2-iyul; b) 1991-yil 18-noyabr; c) 1992-yil 10-dekabr.",
     ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-c, 2-a, 3-b"]),
    ('nuqta', 11, "Nuqtalar o‘rnini to‘ldiring.\n2022–2026-yillarga mo‘ljallangan Yangi O‘zbekistonning taraqqiyot strategiyasi … A … ta "
     "ustuvor yo‘nalish va … B … ta maqsaddan iborat.",
     ["A – 7; B – 100", "A – 5; B – 100", "A – 7; B – 50", "A – 5; B – 70"]),
])

DAYS[2] = ('2026-12-16', [
    # ---- 5-sinf ----
    ('oddiy', 5, "«Tarixning otasi» deb kim ataladi?",
     ["Gerodot", "Fukidid", "Arastu", "Abu Rayhon Beruniy"]),
    ('hisob', 5, "Mil. avv. 776-yil (ilk Olimpiya o‘yinlari) qaysi asrga to‘g‘ri keladi?",
     ["mil. avv. VIII asr", "mil. avv. VII asr", "mil. avv. IX asr", "milodiy VIII asr"]),
    ('oddiy', 5, "Neandertal bolaning qabri topilgan Teshiktosh g‘ori qaysi viloyatda joylashgan?",
     ["Surxondaryo viloyatida", "Farg‘ona viloyatida", "Navoiy viloyatida", "Xorazm viloyatida"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Selung‘ur g‘ori Farg‘ona vodiysida joylashgan.\n"
     "2) Taqvim – vaqtni hisoblash tizimi.\n"
     "3) Bir asr – 1000 yil.",
     ["T, T, N", "T, N, N", "N, T, T", "T, T, T"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Misrda yozuv materiali sifatida ishlatilgan o‘simlik qaysi?",
     ["papirus", "pergament", "bambuk", "qayin po‘stlog‘i"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Rimda respublika o‘rnatilishi; 2) Marafon jangi; 3) Ahamoniylar davlatining tashkil topishi; "
     "4) Rimliklarning Karfagenni vayron qilishi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "1, 2, 3, 4"]),
    ('ortiqcha', 6, "Ortiqcha javobni toping: qadimgi yunon faylasuflari.",
     ["Yuliy Sezar", "Suqrot", "Platon", "Arastu"]),
    ('sabab', 6, "Qadimgi Misrda dehqonchilik rivojlanishining asosiy sababi nima edi?",
     ["Nil daryosining har yili toshib, yerlarni unumdor loyqa bilan qoplashi",
      "mamlakatda yog‘ingarchilik ko‘p bo‘lishi", "temir omochning keng tarqalgani", "Misrning dengizdan uzoqda joylashgani"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Payg‘ambarimiz Muhammad (s.a.v.) Makkadan Madinaga qaysi yili hijrat qilgan?",
     ["622-yilda", "610-yilda", "630-yilda", "632-yilda"]),
    ('moslash', 7, "Davlatlarni ularning poytaxtlari bilan moslashtiring.\n"
     "1) G‘aznaviylar; 2) Qoraxoniylar; 3) Somoniylar; 4) Saljuqiylar.\n"
     "a) Buxoro; b) G‘azna; c) Marv; d) Qashqar.",
     ["1-b, 2-d, 3-a, 4-c", "1-b, 2-a, 3-d, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-d, 3-c, 4-a"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\n1066-yilda Normandiya gersogi … A … Angliyani bosib oldi va "
     "… B … jangida g‘alaba qozondi.",
     ["A – Vilgelm; B – Gastings", "A – Buyuk Karl; B – Gastings", "A – Vilgelm; B – Puate", "A – Richard; B – Kresi"]),
    ('tanlash', 7, "Faqat Ibn Sinoga oid ma’lumotlarni tanlang.\n"
     "1) «Tib qonunlari» asarini yozgan; 2) Buxoro yaqinidagi Afshona qishlog‘ida tug‘ilgan; "
     "3) «Hindiston» asarini yozgan; 4) Hamadonda vafot etgan.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Samarqanddagi Ulug‘bek madrasasi qaysi maydonda joylashgan?",
     ["Registonda", "Shohizindada", "Afrosiyobda", "Bibixonim maydonida"]),
    ('xron', 8, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Amir Temurning Hindiston yurishi; 2) Kulikovo jangi; 3) Grunvald jangi; "
     "4) Amir Temurning Terak daryosi bo‘yida To‘xtamishni yengishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    ('sabab', 8, "Buyuk geografik kashfiyotlarning asosiy sabablaridan biri qaysi?",
     ["Sharq mamlakatlariga yangi dengiz yo‘lini izlash", "Yevropada aholining kamayib ketishi",
      "Amerikada oltin konlari borligi oldindan ma’lum bo‘lgani", "Buyuk ipak yo‘lining qayta jonlanishi"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Zahiriddin Muhammad Bobur Andijonda tug‘ilgan.\n"
     "2) «Boburnoma» arab tilida yozilgan.\n"
     "3) Bobur 1526-yilda Panipat jangida g‘alaba qozongan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1757-yilgi Plessi jangida kim g‘alaba qozongan?",
     ["Ingliz Ost-Hind kompaniyasi qo‘shini", "Bengal navobi qo‘shini", "Fransuz qo‘shini", "Boburiylar qo‘shini"]),
    ('moslash', 9, "Ixtirochilarni ixtirolar bilan moslashtiring.\n"
     "1) Jeyms Uatt; 2) Jorj Stefenson; 3) Robert Fulton; 4) Samuel Morze.\n"
     "a) parovoz; b) telegraf alifbosi; c) takomillashgan bug‘ mashinasi; d) paroxod.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: Qo‘qon xonlari.",
     ["Subhonqulixon", "Olimxon", "Umarxon", "Madalixon"]),
    ('hisob', 9, "Xiva xonligi 1511-yilda tashkil topib, 1920-yilda tugatilgan. U necha yil mavjud bo‘lgan?",
     ["409 yil", "419 yil", "399 yil", "411 yil"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n1776-yil 4-iyulda Shimoliy Amerika mustamlakalari … A … ni qabul qildi; "
     "AQShning birinchi prezidenti … B … bo‘ldi.",
     ["A – Mustaqillik deklaratsiyasi; B – Jorj Vashington", "A – Konstitutsiya; B – Jorj Vashington",
      "A – Mustaqillik deklaratsiyasi; B – Tomas Jefferson", "A – Huquqlar billi; B – Avraam Linkoln"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "Turkiston ASSR qachon tuzilgan?",
     ["1918-yil aprelda", "1917-yil noyabrda", "1924-yil oktabrda", "1920-yil sentabrda"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Birinchi jahon urushi 1918-yilda boshlangan.\n"
     "2) O‘zbekiston SSR 1924-yilda tuzilgan.\n"
     "3) Germaniya 1945-yil may oyida taslim bo‘lgan.",
     ["N, T, T", "T, T, T", "N, N, T", "T, T, N"]),
    ('sabab', 10, "1929-yilda boshlangan «Buyuk depressiya»ga turtki bo‘lgan voqea qaysi?",
     ["Nyu-York fond birjasidagi keskin qulash", "Birinchi jahon urushining boshlanishi",
      "AQShda qullikning bekor qilinishi", "Versal shartnomasining imzolanishi"]),
    ('tanlash', 10, "Faqat Ikkinchi jahon urushiga oid voqealarni tanlang.\n"
     "1) Stalingrad jangi; 2) Versal tinchlik shartnomasi; 3) Ittifoqchilarning Normandiyaga desant tushirishi; "
     "4) Yalta (Qrim) konferensiyasi.",
     ["1, 3, 4", "1, 2, 3", "2, 3, 4", "1, 2, 4"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekiston Mustaqil Davlatlar Hamdo‘stligi (MDH) a’zosi bo‘lgan Olmaota uchrashuvi qachon bo‘lgan?",
     ["1991-yil 21-dekabrda", "1991-yil 8-dekabrda", "1992-yil 2-martda", "1991-yil 31-avgustda"]),
    ('oddiy', 11, "Shanxay hamkorlik tashkiloti (ShHT) qaysi yili tuzilgan?",
     ["2001-yilda", "1996-yilda", "2005-yilda", "1999-yilda"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: Markaziy Osiyo davlatlarining poytaxtlari.",
     ["Boku", "Astana", "Bishkek", "Dushanbe"]),
    ('xron', 11, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) O‘zbekiston Respublikasi Konstitutsiyasining qabul qilinishi; 2) Yangi tahrirdagi Konstitutsiya bo‘yicha referendum; "
     "3) O‘zbekistonning BMTga a’zo bo‘lishi; 4) Shanxay hamkorlik tashkilotining tuzilishi.",
     ["3, 1, 4, 2", "1, 3, 4, 2", "3, 4, 1, 2", "1, 3, 2, 4"]),
    ('hisob', 11, "O‘zbekiston mustaqilligi 1991-yilda e’lon qilingan. 2026-yilda mustaqillikning nechanchi yilligi nishonlanadi?",
     ["35 yilligi", "34 yilligi", "36 yilligi", "25 yilligi"]),
])

DAYS[3] = ('2026-12-17', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Qadimgi tangalarni o‘rganadigan fan qanday ataladi?",
     ["numizmatika", "arxeologiya", "epigrafika", "geraldika"]),
    ('oddiy', 5, "Tarixiy voqealarni vaqt bo‘yicha (yil, asr) tartiblab o‘rganadigan yordamchi fan qaysi?",
     ["xronologiya", "etnografiya", "toponimika", "paleografiya"]),
    ('hisob', 5, "Milodiy 1453-yil qaysi asrga to‘g‘ri keladi?",
     ["XV asr", "XIV asr", "XVI asr", "XIII asr"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Arxeologlar qazishmalar orqali moddiy manbalarni o‘rganadi.\n"
     "2) Mil. avv. 100-yil mil. avv. 50-yildan keyin kelgan.\n"
     "3) Etnografiya xalqlarning urf-odatlari va turmushini o‘rganadi.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Mesopotamiyada (Ikki daryo oralig‘ida) vujudga kelgan yozuv qaysi?",
     ["mixxat", "iyeroglif", "finikiya alifbosi", "run yozuvi"]),
    ('moslash', 6, "Unvonlarni ularning ma’nosi bilan moslashtiring.\n"
     "1) Fir’avn; 2) Konsul; 3) Strateg; 4) Satrap.\n"
     "a) Ahamoniylar davlatida viloyat noibi; b) Misr hukmdori; c) Afinada harbiy sarkarda; d) Rim respublikasida oliy mansabdor.",
     ["1-b, 2-d, 3-c, 4-a", "1-b, 2-c, 3-d, 4-a", "1-a, 2-d, 3-c, 4-b", "1-b, 2-d, 3-a, 4-c"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\nMil. avv. 480-yilda … A … darasida 300 spartalik shoh … B … boshchiligida "
     "fors qo‘shiniga qarshi qahramonona jang qilgan.",
     ["A – Fermopil; B – Leonid", "A – Fermopil; B – Perikl", "A – Salamin; B – Leonid", "A – Marafon; B – Miltiad"]),
    ('ortiqcha', 6, "Ortiqcha javobni toping: qadimgi dunyoning yetti mo‘jizasi.",
     ["Buyuk Xitoy devori", "Misr piramidalari", "Bobilning osma bog‘lari", "Rodos kolossi"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Ummaviylar xalifaligining poytaxti qaysi shahar bo‘lgan?",
     ["Damashq", "Bag‘dod", "Madina", "Qohira"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Bag‘dod shahriga asos solinishi; 2) Hijrat; 3) Talas jangi; 4) Birinchi salib yurishi.",
     ["2, 3, 1, 4", "2, 1, 3, 4", "3, 2, 1, 4", "2, 3, 4, 1"]),
    ('sabab', 7, "Salib yurishlarining boshlanishiga bevosita turtki bo‘lgan voqea qaysi?",
     ["Rim papasining Quddusni «ozod qilish»ga chaqirig‘i (1095)", "mo‘g‘ullar bosqini",
      "Buyuk geografik kashfiyotlar", "Reformatsiya harakati"]),
    ('hisob', 7, "Abu Rayhon Beruniy 973-yilda tug‘ilib, 1048-yilda vafot etgan. U taxminan necha yil umr ko‘rgan?",
     ["75 yil", "85 yil", "65 yil", "73 yil"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Husayn Boyqaro davrida yashagan, «Ravzat us-safo» asarining muallifi bo‘lgan tarixchi kim?",
     ["Mirxond", "Sharafiddin Ali Yazdiy", "Nizomiddin Shomiy", "Hofizi Abru"]),
    ('moslash', 8, "Sayyohlarni ularning kashfiyotlari bilan moslashtiring.\n"
     "1) Xristofor Kolumb; 2) Vasko da Gama; 3) Fernan Magellan; 4) Bartolomeu Diash.\n"
     "a) Hindistonga dengiz yo‘li; b) Yaxshi Umid burni; c) Amerika qirg‘oqlari; d) dunyo bo‘ylab birinchi suzish.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-b, 3-d, 4-a", "1-c, 2-a, 3-b, 4-d"]),
    ('ortiqcha', 8, "Ortiqcha javobni toping: temuriy hukmdorlar.",
     ["Muhammad Shayboniyxon", "Shohrux", "Mirzo Ulug‘bek", "Husayn Boyqaro"]),
    ('tanlash', 8, "Faqat Uyg‘onish davri san’atiga oid ma’lumotlarni tanlang.\n"
     "1) Leonardo da Vinchi «Mona Liza»ni chizgan; 2) Mikelanjelo «Dovud» haykalini yaratgan; "
     "3) Napoleon fuqarolik kodeksini qabul qilgan; 4) Rafael «Sikstin Madonnasi»ni chizgan.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1601-yildan Buxoro xonligida hukmronlik qilgan sulola qaysi?",
     ["Ashtarxoniylar (Joniylar)", "Shayboniylar", "Mang‘itlar", "Qo‘ng‘irotlar"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) AQSh Mustaqillik deklaratsiyasi; 2) Fransiya inqilobining boshlanishi; 3) Vena kongressi; "
     "4) Angliyadagi «Shonli inqilob».",
     ["4, 1, 2, 3", "1, 4, 2, 3", "4, 2, 1, 3", "4, 1, 3, 2"]),
    ('sabab', 9, "Sanoat to‘ntarishi birinchi bo‘lib Angliyada boshlanishining sabablaridan biri qaysi?",
     ["mustamlakalardan katta kapital to‘planishi va arzon ishchi kuchi mavjudligi", "Angliyada krepostnoylik hukm surgani",
      "Angliyada ko‘mir va temir umuman yo‘qligi", "Angliyaning dengiz savdosidan uzilib qolgani"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Qo‘qon xonligining poytaxti Qo‘qon shahri bo‘lgan.\n"
     "2) XIX asrda Xiva xonligida qo‘ng‘irotlar sulolasi hukmronlik qilgan.\n"
     "3) Buxoro amirligining poytaxti Samarqand bo‘lgan.",
     ["T, T, N", "T, N, N", "N, T, T", "T, T, T"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1917-yil noyabr oxirida Qo‘qonda e’lon qilingan davlat qanday nomlangan?",
     ["Turkiston muxtoriyati", "Turkiston ASSR", "Alash O‘rda", "Buxoro Xalq Sovet Respublikasi"]),
    ('moslash', 10, "Voqealarni yillari bilan moslashtiring.\n"
     "1) Versal tinchlik shartnomasi; 2) BMTning tashkil topishi; 3) Berlin devorining qurilishi; 4) SSSRning parchalanishi.\n"
     "a) 1961; b) 1919; c) 1991; d) 1945.",
     ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-a, 3-d, 4-c", "1-b, 2-d, 3-c, 4-a"]),
    ('nuqta', 10, "Nuqtalar o‘rnini to‘ldiring.\n1941-yil 22-iyunda … A … SSSRga hujum qildi; 1945-yil 9-may – … B … kuni sifatida nishonlangan.",
     ["A – Germaniya; B – G‘alaba", "A – Yaponiya; B – G‘alaba", "A – Germaniya; B – Mustaqillik", "A – Italiya; B – Konstitutsiya"]),
    ('hisob', 10, "Turkiston general-gubernatorligi 1867-yilda, Turkiston ASSR esa 1918-yilda tuzilgan. Ular orasida necha yil o‘tgan?",
     ["51 yil", "50 yil", "61 yil", "41 yil"]),
    ('oddiy', 10, "Abdurauf Fitratning «Munozara» asari 1909-yilda qayerda nashr etilgan?",
     ["Istanbulda", "Toshkentda", "Buxoroda", "Qozonda"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "Yangi tahrirdagi O‘zbekiston Respublikasi Konstitutsiyasi qachon referendum orqali qabul qilingan?",
     ["2023-yil 30-aprelda", "2022-yil 8-dekabrda", "2023-yil 1-mayda", "2021-yil 24-oktabrda"]),
    ('sabab', 11, "Orol dengizi qurib borishining asosiy sababi nima?",
     ["Amudaryo va Sirdaryo suvining sug‘orish uchun haddan tashqari ko‘p olinishi", "kuchli zilzilalar",
      "dengizga yangi daryolar quyilmay qolgani", "dengiz tubida neft qazib olinishi"]),
    ('tn', 11, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) O‘zbekiston mustaqilligi 1991-yil 1-sentabrda e’lon qilingan.\n"
     "2) O‘zbekiston 1992-yilda BMTga a’zo bo‘lgan.\n"
     "3) 2007-yilda Toshkent «Islom madaniyati poytaxti» deb e’lon qilingan.",
     ["N, T, T", "T, T, T", "N, N, T", "T, T, N"]),
    ('tanlash', 11, "O‘zbekiston a’zo bo‘lgan xalqaro tashkilotlarni tanlang.\n"
     "1) Shanxay hamkorlik tashkiloti; 2) NATO; 3) Mustaqil Davlatlar Hamdo‘stligi; 4) Yevropa Ittifoqi.",
     ["1, 3", "1, 2, 3", "3, 4", "1, 4"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: O‘zbekiston bilan chegaradosh davlatlar.",
     ["Xitoy", "Qozog‘iston", "Turkmaniston", "Afg‘oniston"]),
])

DAYS[4] = ('2026-12-18', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Bronza davriga oid ilk shaharsimon manzilgoh – Sopollitepa qaysi viloyatda joylashgan?",
     ["Surxondaryo viloyatida", "Xorazm viloyatida", "Toshkent viloyatida", "Andijon viloyatida"]),
    ('hisob', 5, "XX asr qaysi yillarni o‘z ichiga oladi?",
     ["1901–2000-yillar", "1900–1999-yillar", "2001–2100-yillar", "1801–1900-yillar"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: yozma tarixiy manbalar.",
     ["qadimgi sopol idish", "«Avesto»", "«Boburnoma»", "«Qutadg‘u bilig»"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Bir mingyillik – 100 yil.\n"
     "2) «Miloddan avvalgi» – Iso Masih tug‘ilgunga qadar bo‘lgan davr.\n"
     "3) Arxeologiya qazishmalar orqali o‘tmishni o‘rganadi.",
     ["N, T, T", "T, T, T", "N, N, T", "T, N, T"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Afina demokratiyasining «oltin davri» qaysi davlat arbobi nomi bilan bog‘liq?",
     ["Perikl", "Leonid", "Kserks", "Gannibal"]),
    ('moslash', 6, "Tarixiy shaxslarni ular bog‘liq davlatlar bilan moslashtiring.\n"
     "1) Gannibal; 2) Spitamen; 3) Kir II; 4) Romul.\n"
     "a) Rim (afsonaviy asoschi); b) Karfagen; c) Ahamoniylar; d) Sug‘d.",
     ["1-b, 2-d, 3-c, 4-a", "1-d, 2-b, 3-c, 4-a", "1-b, 2-c, 3-d, 4-a", "1-b, 2-d, 3-a, 4-c"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Aleksandr Makedonskiyning vafoti; 2) Kanishka hukmronligi; 3) Kir IIning massagetlarga yurishi; "
     "4) Rim imperiyasining G‘arbiy va Sharqiy qismlarga bo‘linishi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    ('sabab', 6, "G‘arbiy Rim imperiyasi qulashining asosiy sabablaridan biri qaysi?",
     ["ichki inqiroz va varvar qabilalarining hujumlari", "Buyuk ipak yo‘lining ochilishi",
      "o‘qotar qurollarning paydo bo‘lishi", "mo‘g‘ullar bosqini"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Abbosiylar xalifaligining poytaxti qaysi shahar bo‘lgan?",
     ["Bag‘dod", "Damashq", "Makka", "Kordova"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\nMuhammad al-Xorazmiy Bag‘doddagi … A … da ishlagan va … B … asarida "
     "o‘nlik sanoq tizimini bayon qilgan.",
     ["A – «Bayt ul-hikma»; B – «Hind hisobi haqida kitob»", "A – Nizomiya madrasasi; B – «Hind hisobi haqida kitob»",
      "A – «Bayt ul-hikma»; B – «Tib qonunlari»", "A – Ma’mun akademiyasi; B – «Hindiston»"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: Somoniylar sulolasi hukmdorlari.",
     ["Mahmud G‘aznaviy", "Ismoil Somoniy", "Nasr II", "Nuh II"]),
    ('tanlash', 7, "Faqat Vizantiya imperiyasiga oid ma’lumotlarni tanlang.\n"
     "1) Poytaxti – Konstantinopol; 2) Yustinian davrida qonunlar to‘plami tuzilgan; "
     "3) 476-yilda qulagan; 4) Avliyo Sofiya sobori qurilgan.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Mirzo Ulug‘bek rasadxonasining qoldiqlarini 1908-yilda kim topgan?",
     ["V. L. Vyatkin", "V. V. Bartold", "G. A. Pugachenkova", "M. E. Masson"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Amir Temur 1402-yilda Anqara jangida Boyazid Iyildirimni yenggan.\n"
     "2) Amir Temur Oltin O‘rda xoni To‘xtamishga qarshi kurashmagan.\n"
     "3) Shohrux Mirzo davrida davlat poytaxti Hirot bo‘lgan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    ('sabab', 8, "1453-yilda Konstantinopol qulashi Yevropada qanday oqibatga olib keldi?",
     ["Sharqqa yangi savdo yo‘llari izlash kuchaydi", "Rim imperiyasi qayta tiklandi",
      "salib yurishlari boshlandi", "Yevropada feodalizm tugadi"]),
    ('xron', 8, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Kolumbning Amerikaga yetib borishi; 2) Lyuterning 95 tezisi; 3) Gutenbergning kitob bosish dastgohi; "
     "4) Magellan ekspeditsiyasining boshlanishi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "Qo‘qon xonligi Rossiya imperiyasi tomonidan qaysi yili tugatilgan?",
     ["1876-yilda", "1868-yilda", "1873-yilda", "1865-yilda"]),
    ('moslash', 9, "Hukmdorlarni ular boshqargan davlatlar bilan moslashtiring.\n"
     "1) Muhammad Rahimxon II (Feruz); 2) Amir Muzaffar; 3) Xudoyorxon.\n"
     "a) Buxoro amirligi; b) Qo‘qon xonligi; c) Xiva xonligi.",
     ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"]),
    ('tanlash', 9, "Faqat Fransiya inqilobiga (1789) oid voqealarni tanlang.\n"
     "1) Bastiliya qal’asining olinishi; 2) «Inson va fuqaro huquqlari deklaratsiyasi»; "
     "3) «Boston choy ziyofati»; 4) Lyudovik XVIning qatl etilishi.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('hisob', 9, "Rossiya imperiyasi Toshkentni 1865-yilda egallagan, Qo‘qon xonligini esa 1876-yilda tugatgan. Oradan necha yil o‘tgan?",
     ["11 yil", "10 yil", "12 yil", "21 yil"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n1861-yilda Rossiyada … A … bekor qilindi; bu islohotni imperator … B … amalga oshirdi.",
     ["A – krepostnoylik huquqi; B – Aleksandr II", "A – krepostnoylik huquqi; B – Nikolay I",
      "A – monarxiya; B – Aleksandr II", "A – qullik; B – Pyotr I"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "Jadidlar ochgan «usuli savtiya» maktablarida o‘qitish nimaga asoslangan edi?",
     ["harflarni tovush usulida o‘rgatishga", "matnlarni faqat yodlatishga",
      "faqat arab tilida o‘qitishga", "faqat rus tilida o‘qitishga"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Toshkent zilzilasi; 2) Turkiston muxtoriyatining tugatilishi; 3) Ikkinchi jahon urushining boshlanishi; "
     "4) O‘zbekiston SSRning tuzilishi.",
     ["2, 4, 3, 1", "4, 2, 3, 1", "2, 3, 4, 1", "2, 4, 1, 3"]),
    ('sabab', 10, "Ikkinchi jahon urushi yillarida O‘zbekistonga yuzlab sanoat korxonalari ko‘chirib keltirilishining sababi nima edi?",
     ["korxonalarni front chizig‘i yaqinidagi hududlardan xavfsiz orqa hududga ko‘chirish",
      "O‘zbekistonda ishchi kuchining ortiqchaligi", "korxonalarni xorijga sotish", "O‘zbekistonning mustaqillikka erishgani"]),
    ('ortiqcha', 10, "Ortiqcha javobni toping: jadidchilik harakati namoyandalari.",
     ["Dukchi eshon", "Mahmudxo‘ja Behbudiy", "Abdurauf Fitrat", "Munavvar qori Abdurashidxonov"]),
    ('hisob', 10, "SSSR 1922-yilda tuzilib, 1991-yilda tarqalgan. U necha yil mavjud bo‘lgan?",
     ["69 yil", "70 yil", "68 yil", "59 yil"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "Shavkat Mirziyoyev birinchi marta qachon O‘zbekiston Prezidenti etib saylangan?",
     ["2016-yil 4-dekabrda", "2016-yil 8-sentabrda", "2017-yil 4-dekabrda", "2015-yil 29-martda"]),
    ('moslash', 11, "Xalqaro tashkilotlarni ularning qarorgohlari bilan moslashtiring.\n"
     "1) BMT; 2) YuNESKO; 3) ShHT kotibiyati; 4) MDH Ijroiya qo‘mitasi.\n"
     "a) Parij; b) Minsk; c) Nyu-York; d) Pekin.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ('tn', 11, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) O‘zbekiston 2019-yilda Turkiy tilli davlatlar hamkorlik kengashiga a’zo bo‘lgan.\n"
     "2) 2021-yilda BMT Bosh Assambleyasi Orolbo‘yini ekologik innovatsiyalar va texnologiyalar hududi deb e’lon qilgan.\n"
     "3) O‘zbekiston 2023-yilda NATOga a’zo bo‘lgan.",
     ["T, T, N", "T, T, T", "N, T, N", "T, N, N"]),
    ('sabab', 11, "2017-yilda O‘zbekistonda milliy valyutaning erkin almashinuvi joriy etilishidan asosiy maqsad nima edi?",
     ["tadbirkorlik va investitsiya muhitini yaxshilash", "chet el valyutasini taqiqlash",
      "import mahsulotlarini butunlay to‘xtatish", "banklarni davlat tasarrufidan chiqarish"]),
])

DAYS[5] = ('2026-12-19', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Qadimgi yozuvlarni o‘qish va o‘rganish bilan shug‘ullanadigan yordamchi tarix fani qanday ataladi?",
     ["epigrafika", "numizmatika", "geraldika", "arxeologiya"]),
    ('hisob', 5, "Mil. avv. 329-yildan milodiy 2026-yilgacha necha yil o‘tgan? (Eslatma: «0-yil» bo‘lmagan.)",
     ["2354 yil", "2355 yil", "1697 yil", "2356 yil"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: tosh davri bosqichlari.",
     ["bronza davri", "paleolit", "mezolit", "neolit"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Gerb – davlat yoki shaharning rasmiy ramziy belgisi.\n"
     "2) Bir asr – 1000 yil.\n"
     "3) Muzeylarda tarixiy ashyolar saqlanadi.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Mil. avv. 221-yilda Xitoyni birlashtirgan imperator kim?",
     ["Sin Shi Xuandi", "Lyu Ban", "U-di", "Konfutsiy"]),
    ('moslash', 6, "Qadimgi yodgorliklarni ular joylashgan mamlakatlar bilan moslashtiring.\n"
     "1) Parfenon; 2) Kolizey; 3) Xeops piramidasi; 4) Persepol.\n"
     "a) Misr; b) Yunoniston; c) Eron; d) Italiya.",
     ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-d, 3-c, 4-a", "1-b, 2-a, 3-d, 4-c"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Mil. avv. 216-yilda … A … yaqinidagi jangda karfagenlik sarkarda … B … Rim qo‘shinini tor-mor etdi.",
     ["A – Kanna; B – Gannibal", "A – Zama; B – Gannibal", "A – Kanna; B – Spartak", "A – Marafon; B – Leonid"]),
    ('sabab', 6, "Qadimgi Yunonistonda ko‘plab mustaqil shahar-davlatlar (polislar) shakllanishining asosiy sababi nima?",
     ["tog‘li relyef hududni alohida vodiylarga bo‘lib turgani", "Nil daryosining toshqinlari",
      "Rim imperiyasining bosqini", "yunonlarning ko‘chmanchi chorvachilik bilan shug‘ullangani"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Buxorodagi Ismoil Somoniy maqbarasi qaysi qurilish materialidan bunyod etilgan?",
     ["pishiq g‘isht", "marmar", "yog‘och", "xom g‘isht va somon"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Dandanakan jangi; 2) Qoraxoniylarning Buxoroni egallashi; 3) Qatvon jangi; 4) Talas jangi.",
     ["4, 2, 1, 3", "4, 1, 2, 3", "2, 4, 1, 3", "4, 2, 3, 1"]),
    ('tanlash', 7, "Faqat Mahmud G‘aznaviyga oid ma’lumotlarni tanlang.\n"
     "1) Hindistonga ko‘p marta yurish qilgan;\n2) poytaxti G‘azna bo‘lgan;\n3) 1040-yilda Dandanakan jangida qatnashgan;\n"
     "4) saroyida Firdavsiy «Shohnoma»ni taqdim etgan.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('oddiy', 7, "Yevropada Uyg‘onish davri dastlab qaysi mamlakatda boshlangan?",
     ["Italiyada", "Fransiyada", "Angliyada", "Ispaniyada"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Amir Temur haqidagi «Zafarnoma» asarini 1425-yilda yozgan tarixchi kim?",
     ["Sharafiddin Ali Yazdiy", "Mirxond", "Abdurazzoq Samarqandiy", "Hofizi Abru"]),
    ('moslash', 8, "Me’moriy obidalarni ularni qurdirgan shaxslar bilan moslashtiring.\n"
     "1) Oqsaroy (Shahrisabz); 2) Ulug‘bek madrasasi (Buxoro); 3) Gavharshod masjidi (Mashhad).\n"
     "a) Mirzo Ulug‘bek; b) Gavharshodbegim; c) Amir Temur.",
     ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"]),
    ('ortiqcha', 8, "Ortiqcha javobni toping: Buyuk geografik kashfiyotlar davri dengizchilari.",
     ["Marko Polo", "Vasko da Gama", "Fernan Magellan", "Bartolomeu Dias"]),
    ('hisob', 8, "Amir Temur 1336-yilda tug‘ilgan, 1370-yilda oliy hukmdor deb e’lon qilingan. U necha yoshida hokimiyatga kelgan?",
     ["34 yoshida", "36 yoshida", "30 yoshida", "44 yoshida"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "Samarqanddagi Sherdor madrasasini kim qurdirgan?",
     ["Yalangto‘shbiy", "Abdullaxon II", "Imomqulixon", "Mirzo Ulug‘bek"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Nodirshohning Buxoroga yurishi; 2) Qo‘qon xonligining tashkil topishi; 3) Ashtarxoniylarning hokimiyatga kelishi; "
     "4) Mang‘itlar sulolasi hukmronligining boshlanishi.",
     ["3, 2, 1, 4", "2, 3, 1, 4", "3, 1, 2, 4", "3, 2, 4, 1"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) «Shajarayi turk» asarini Abulg‘ozi Bahodirxon yozgan.\n"
     "2) Qo‘qon xonligining poytaxti Xo‘jand bo‘lgan.\n"
     "3) 1868-yildan «Meydzi islohotlari» Yaponiyada o‘tkazilgan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    ('sabab', 9, "1861-yilda AQShda fuqarolar urushi boshlanishining asosiy sababi nima edi?",
     ["janubiy shtatlardagi quldorlik masalasi bo‘yicha shimol va janub o‘rtasidagi ziddiyat",
      "Angliyaning AQShga hujumi", "Ispaniya bilan mustamlakalar uchun kurash", "Buyuk depressiya"]),
    ('moslash', 9, "Hukmdorlarni ularning davlatlari bilan moslashtiring.\n"
     "1) Pyotr I; 2) Napoleon Bonapart; 3) Abdullaxon II.\n"
     "a) Fransiya; b) Buxoro xonligi; c) Rossiya.",
     ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "Xitoyda chet elliklarga qarshi «boksyorlar» (ixetuan) qo‘zg‘oloni qaysi yillarda bo‘lgan?",
     ["1899–1901-yillarda", "1850–1864-yillarda", "1840–1842-yillarda", "1911–1912-yillarda"]),
    ('nuqta', 10, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1924-yilda milliy-hududiy chegaralanish natijasida … A … SSR tuzildi, uning dastlabki poytaxti … B … bo‘ldi.",
     ["A – O‘zbekiston; B – Samarqand", "A – O‘zbekiston; B – Toshkent", "A – Turkiston; B – Toshkent", "A – O‘zbekiston; B – Buxoro"]),
    ('oddiy', 10, "1961-yil 12-aprelda koinotga birinchi bo‘lib parvoz qilgan inson kim?",
     ["Yuriy Gagarin", "Nil Armstrong", "German Titov", "Aleksey Leonov"]),
    ('tanlash', 10, "Faqat «sovuq urush» davriga oid voqealarni tanlang.\n"
     "1) Karib inqirozi; 2) Berlin devorining qurilishi; 3) Versal tinchlik shartnomasi; 4) Koreya urushi.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('hisob', 10, "Toshkent zilzilasi 1966-yilda, Ikkinchi jahon urushining tugashi esa 1945-yilda bo‘lgan. Ular orasida necha yil o‘tgan?",
     ["21 yil", "19 yil", "23 yil", "11 yil"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekiston Respublikasi Birlashgan Millatlar Tashkilotiga qachon a’zo bo‘lgan?",
     ["1992-yil 2-martda", "1991-yil 31-avgustda", "1992-yil 8-dekabrda", "1993-yil 1-yanvarda"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: 1991-yil 21-dekabrda Olma-otada MDHga qo‘shilgan davlatlar.",
     ["Litva", "O‘zbekiston", "Qozog‘iston", "Tojikiston"]),
    ('xron', 11, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Yevropa Ittifoqi tuzilishi to‘g‘risidagi Maastrixt shartnomasi; 2) Germaniyaning birlashishi; "
     "3) Buyuk Britaniyaning Yevropa Ittifoqidan chiqishi; 4) yevroning naqd pul sifatida muomalaga kiritilishi.",
     ["2, 1, 4, 3", "1, 2, 4, 3", "2, 4, 1, 3", "2, 1, 3, 4"]),
    ('sabab', 11, "Konstitutsiyaning yangi tahriri (2023) qabul qilinishining asosiy maqsadlaridan biri qaysi?",
     ["inson huquq va erkinliklari kafolatlarini kuchaytirish, O‘zbekistonni ijtimoiy davlat sifatida mustahkamlash",
      "O‘zbekistonni monarxiyaga aylantirish", "davlat tilini o‘zgartirish", "Oliy Majlisni bir palatali qilish"]),
])

DAYS[6] = ('2026-12-20', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Gerblarni o‘rganadigan yordamchi tarix fani qanday ataladi?",
     ["geraldika", "epigrafika", "numizmatika", "paleografiya"]),
    ('hisob', 5, "Mil. avv. 530-yildan mil. avv. 329-yilgacha necha yil o‘tgan?",
     ["201 yil", "859 yil", "199 yil", "211 yil"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Toshkent – O‘zbekiston Respublikasining poytaxti.\n"
     "2) Arxeolog – qazishma ishlarini olib boradigan olim.\n"
     "3) Xronologiya – qadimgi tangalarni o‘rganadigan fan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: moddiy (ashyoviy) tarixiy manbalar.",
     ["«Avesto»", "sopol idish", "qadimgi tanga", "bronza qurol"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Hindistonda vujudga kelgan, asoschisi Siddxartha Gautama bo‘lgan din qaysi?",
     ["buddaviylik", "zardushtiylik", "xristianlik", "islom"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Aleksandr Makedonskiyning vafoti; 2) Marafon jangi; 3) Rimda respublika o‘rnatilishi; 4) Karfagenning vayron etilishi.",
     ["3, 2, 1, 4", "2, 3, 1, 4", "3, 1, 2, 4", "3, 2, 4, 1"]),
    ('tanlash', 6, "Faqat Qadimgi Misrga oid ma’lumotlarni tanlang.\n"
     "1) davlat boshlig‘i – fir’avn; 2) piramidalar qurilgan; 3) mixxat yozuvi yaratilgan; 4) yozuv uchun papirusdan foydalanilgan.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('moslash', 6, "Xudolarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1) Zevs; 2) Ra; 3) Yupiter; 4) Axura Mazda.\n"
     "a) Misrda quyosh xudosi; b) yunonlarning bosh xudosi; c) rimliklarning bosh xudosi; d) zardushtiylikda ezgulik xudosi.",
     ["1-b, 2-a, 3-c, 4-d", "1-c, 2-a, 3-b, 4-d", "1-b, 2-d, 3-c, 4-a", "1-a, 2-b, 3-c, 4-d"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "1218-yilda Chingizxon yuborgan savdo karvonini qirdirgan O‘tror hokimi kim?",
     ["G‘oyirxon (Inolchiq)", "Temur Malik", "Jaloliddin Manguberdi", "Najmiddin Kubro"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1096-yilda … A … ning chaqirig‘i bilan birinchi … B … yurishi boshlandi.",
     ["A – Rim papasi Urban II; B – salib", "A – Buyuk Karl; B – salib", "A – Rim papasi Urban II; B – mo‘g‘ul", "A – Vizantiya imperatori; B – arab"]),
    ('hisob', 7, "Imom al-Buxoriy 810-yilda tug‘ilib, 870-yilda vafot etgan. U necha yil umr ko‘rgan?",
     ["60 yil", "50 yil", "70 yil", "65 yil"]),
    ('moslash', 7, "Asarlarni ularning mualliflari bilan moslashtiring.\n"
     "1) «Qutadg‘u bilig»; 2) «Devonu lug‘otit turk»; 3) «Hibat ul-haqoyiq»; 4) «Shohnoma».\n"
     "a) Yusuf Xos Hojib; b) Mahmud Koshg‘ariy; c) Ahmad Yugnakiy; d) Abulqosim Firdavsiy.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Amir Temur qayerda tavallud topgan?",
     ["Kesh yaqinidagi Xo‘ja Ilg‘or qishlog‘ida", "Samarqandda", "Buxoroda", "O‘trorda"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Bobur 1526-yilda Panipat jangida g‘alaba qozongan.\n"
     "2) Mirzo Ulug‘bek Buxoroda ham madrasa qurdirgan.\n"
     "3) Anqara jangi 1405-yilda bo‘lgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('sabab', 8, "Xristofor Kolumbning Hindistonga g‘arb tomonga suzib borishga qaror qilishiga qaysi qarash asos bo‘lgan?",
     ["Yer shar shaklida bo‘lgani uchun g‘arbga suzib ham Sharqqa yetish mumkin degan qarash",
      "Amerika qit’asi avvaldan ma’lum bo‘lgani", "Afrika atrofidan yo‘l yopiq ekani isbotlangani", "Hindistonning Yevropaga eng yaqin mamlakat ekani"]),
    ('xron', 8, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Panipat jangi; 2) Husayn Boyqaroning vafoti; 3) Mirzo Ulug‘bekning halok bo‘lishi; 4) Shayboniyxonning Samarqandni egallashi.",
     ["3, 4, 2, 1", "3, 2, 4, 1", "4, 3, 2, 1", "3, 4, 1, 2"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1804-yilda xon deb e’lon qilinib, Xivada qo‘ng‘irotlar sulolasi hukmronligini rasmiylashtirgan hukmdor kim?",
     ["Eltuzarxon", "Abulg‘ozi Bahodirxon", "Asfandiyorxon", "Muhammad Rahimxon II"]),
    ('moslash', 9, "Olimlarni ularning kashfiyotlari bilan moslashtiring.\n"
     "1) Isaak Nyuton; 2) Nikolay Kopernik; 3) Galileo Galiley; 4) Charlz Darvin.\n"
     "a) butun olam tortishish qonuni; b) geliotsentrik (Quyosh markazli) tizim; c) teleskop yordamida osmon jismlarini kuzatish; "
     "d) «Turlarning kelib chiqishi» asari.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('hisob', 9, "Buxoro amirligida mang‘itlar sulolasi 1756-yildan 1920-yilgacha hukmronlik qilgan. Bu necha yil davom etgan?",
     ["164 yil", "154 yil", "174 yil", "146 yil"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1873-yilda … A … shartnomasiga ko‘ra … B … xonligi Rossiya imperiyasining protektoratiga aylandi.",
     ["A – Gandimiyon; B – Xiva", "A – Gandimiyon; B – Qo‘qon", "A – Brest; B – Xiva", "A – Turkmanchoy; B – Buxoro"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: Buxoro amirligi hukmdorlari (mang‘itlar).",
     ["Xudoyorxon", "Amir Haydar", "Amir Nasrullo", "Amir Muzaffar"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1898-yilgi Andijon qo‘zg‘oloniga kim boshchilik qilgan?",
     ["Dukchi eshon", "Alimqul amirlashkar", "Po‘latxon", "Mahmud Torobiy"]),
    ('moslash', 10, "Shaxslarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1) Fayzulla Xo‘jayev; 2) Abdulla Qodiriy; 3) Sobir Rahimov; 4) Sharof Rashidov.\n"
     "a) Buxoro Xalq Sovet Respublikasi hukumati raisi; b) «O‘tkan kunlar» romani muallifi; "
     "c) o‘zbek xalqidan chiqqan birinchi general; d) 1959–1983-yillarda O‘zbekiston Kompartiyasi MK birinchi kotibi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-d, 2-b, 3-c, 4-a"]),
    ('sabab', 10, "Ikkinchi jahon urushi boshlanishiga bevosita sabab bo‘lgan voqea qaysi?",
     ["1939-yil 1-sentabrda Germaniyaning Polshaga hujumi", "Sarayevoda Frans Ferdinandning o‘ldirilishi",
      "Yaponiyaning Pyorl-Xarborga hujumi", "Germaniyaning SSSRga hujumi"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Turkiston muxtoriyati Qo‘qonda e’lon qilingan.\n"
     "2) 1930-yilda O‘zbekiston SSR poytaxti Toshkentga ko‘chirilgan.\n"
     "3) SSSR 1917-yilda tuzilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Berlin devorining qulatilishi; 2) Karib inqirozi; 3) NATOning tuzilishi; 4) Chernobil AES dagi halokat.",
     ["3, 2, 4, 1", "2, 3, 4, 1", "3, 4, 2, 1", "3, 2, 1, 4"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekiston Respublikasining Davlat madhiyasi qachon qabul qilingan?",
     ["1992-yil 10-dekabrda", "1991-yil 18-noyabrda", "1992-yil 2-iyulda", "1992-yil 8-dekabrda"]),
    ('tanlash', 11, "Faqat Markaziy Osiyo davlatlarini tanlang.\n"
     "1) Qirg‘iziston; 2) Ozarbayjon; 3) Tojikiston; 4) Turkmaniston.",
     ["1, 3, 4", "1, 2, 3", "2, 3, 4", "1, 2, 4"]),
    ('hisob', 11, "O‘zbekiston Konstitutsiyasi 1992-yilda qabul qilingan, yangi tahriri esa 2023-yilda. Ular orasida necha yil o‘tgan?",
     ["31 yil", "30 yil", "32 yil", "29 yil"]),
    ('sabab', 11, "SSSR tarqalishining asosiy sabablaridan biri qaysi?",
     ["chuqur iqtisodiy inqiroz va ittifoqdosh respublikalarda mustaqillikka intilishning kuchayishi",
      "Germaniyaning SSSRga hujumi", "Varshava Shartnomasi Tashkilotining tuzilishi", "BMTning qarori"]),
])

DAYS[7] = ('2026-12-21', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Tarixiy hujjatlar saqlanadigan muassasa qanday ataladi?",
     ["arxiv", "muzey", "teatr", "rasadxona"]),
    ('hisob', 5, "Mil. avv. I asr qaysi yillarni o‘z ichiga oladi?",
     ["mil. avv. 100–1-yillar", "mil. avv. 1–100-yillar", "milodiy 1–100-yillar", "mil. avv. 200–101-yillar"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Sopollitepa – bronza davri yodgorligi.\n"
     "2) Teshiktosh g‘ori Xorazm vohasida joylashgan.\n"
     "3) Muzeydagi qadimgi buyumlar tarixiy manba hisoblanadi.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: O‘zbekiston Respublikasining davlat ramzlari.",
     ["Davlat tili", "Davlat bayrog‘i", "Davlat gerbi", "Davlat madhiyasi"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Misrda marhumlarning jasadini uzoq saqlash usuli qanday atalgan?",
     ["mumiyolash", "kuydirish", "qoyaga ko‘mish", "ostodonga solish"]),
    ('moslash', 6, "Qadimgi yunon allomalarini ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1) Gomer; 2) Gerodot; 3) Arastu; 4) Arximed.\n"
     "a) «Iliada» dostoni muallifi; b) «Tarix» asari muallifi; c) Aleksandr Makedonskiyning ustozi; d) richag qonunini kashf etgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Rim respublikasini xalq yig‘ini va … A … boshqargan; har yili ikki nafar … B … saylangan.",
     ["A – senat; B – konsul", "A – fir’avn; B – konsul", "A – senat; B – imperator", "A – areopag; B – tribun"]),
    ('sabab', 6, "Buyuk Xitoy devori qurilishining asosiy sababi nima edi?",
     ["shimoldagi ko‘chmanchilar hujumidan himoyalanish", "Nil daryosi toshqinlaridan saqlanish",
      "Rim imperiyasi bilan chegarani belgilash", "dengiz qaroqchilaridan himoyalanish"]),
    # ---- 7-sinf ----
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Buyuk Karlning imperator toji kiyishi; 2) hijrat; 3) Talas jangi; 4) Ismoil Somoniyning Amr ibn Laysni yengishi.",
     ["2, 3, 1, 4", "2, 1, 3, 4", "3, 2, 1, 4", "2, 3, 4, 1"]),
    ('tanlash', 7, "Faqat Muhammad al-Xorazmiyga oid ma’lumotlarni tanlang.\n"
     "1) «Al-jabr val-muqobala» asarini yozgan; 2) Bag‘doddagi «Bayt ul-hikma»da ishlagan; "
     "3) «Tib qonunlari» asarini yozgan; 4) «algoritm» so‘zi uning nomidan kelib chiqqan.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: mo‘g‘ul bosqiniga qarshi kurashganlar.",
     ["Qutayba ibn Muslim", "Temur Malik", "Jaloliddin Manguberdi", "Najmiddin Kubro"]),
    ('oddiy', 7, "Rim papasi Urban II chaqirig‘i bilan birinchi salib yurishi qaysi yili boshlangan?",
     ["1096-yilda", "1066-yilda", "1215-yilda", "1453-yilda"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Alisher Navoiyning «Xamsa»si nechta dostondan iborat?",
     ["beshta", "uchta", "to‘rtta", "yettita"]),
    ('moslash', 8, "Shaharlarni ulardagi obidalar bilan moslashtiring.\n"
     "1) Samarqand; 2) Shahrisabz; 3) Turkiston; 4) Buxoro.\n"
     "a) Bibixonim masjidi; b) Oqsaroy; c) Ahmad Yassaviy maqbarasi; d) Ulug‘bek madrasasi (1417).",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-d, 2-b, 3-c, 4-a"]),
    ('hisob', 8, "Amir Temur 1336-yilda tug‘ilib, 1405-yilda vafot etgan. U necha yil umr ko‘rgan?",
     ["69 yil", "71 yil", "65 yil", "59 yil"]),
    ('sabab', 8, "Amir Temur vafotidan keyin uning davlati zaiflashishining asosiy sababi nima edi?",
     ["temuriy shahzodalar o‘rtasidagi taxt uchun kurash", "arablar bosqini",
      "Rossiya imperiyasining hujumi", "Buyuk ipak yo‘lining ochilishi"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "Abdullaxon II davrida Buxoroda qurilgan gumbazli savdo inshootlari qanday ataladi?",
     ["toqlar", "rabotlar", "sardobalar", "xonaqohlar"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) AQSh Konstitutsiyasining qabul qilinishi; 2) Napoleonning imperator deb e’lon qilinishi; "
     "3) Vena kongressi; 4) Yetti yillik urushning boshlanishi.",
     ["4, 1, 2, 3", "1, 4, 2, 3", "4, 2, 1, 3", "4, 1, 3, 2"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Qo‘qon xonligiga Shohruxbiy asos solgan.\n"
     "2) Ashtarxoniylar Buxoroda 1601-yildan hukmronlik qilgan.\n"
     "3) Xiva xonligining poytaxti XIX asrda Urganch bo‘lgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('sabab', 9, "Yaponiyada «Meydzi islohotlari» qanday natijaga olib kelgan?",
     ["mamlakat qisqa muddatda sanoatlashib, kuchli davlatga aylangan", "Yaponiya Xitoyning mustamlakasiga aylangan",
      "syogunlar hokimiyati yanada kuchaygan", "Yaponiya tashqi dunyodan butunlay yopilgan"]),
    ('hisob', 9, "Ashtarxoniylar Buxoroda 1601-yildan 1756-yilgacha hukmronlik qilgan. Bu necha yil davom etgan?",
     ["155 yil", "145 yil", "165 yil", "156 yil"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1867-yilda tuzilgan Turkiston general-gubernatorligining markazi qaysi shahar bo‘lgan?",
     ["Toshkent", "Samarqand", "Qo‘qon", "Verniy"]),
    ('nuqta', 10, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1920-yil aprelda … A … Xalq Sovet Respublikasi, sentabr–oktabrda esa … B … Xalq Sovet Respublikasi tuzildi.",
     ["A – Xorazm; B – Buxoro", "A – Buxoro; B – Xorazm", "A – Turkiston; B – Buxoro", "A – Xorazm; B – Turkiston"]),
    ('tanlash', 10, "Faqat jadidchilik harakati namoyandalarini tanlang.\n"
     "1) Mahmudxo‘ja Behbudiy; 2) Abdurauf Fitrat; 3) K. P. fon Kaufman; 4) Munavvar qori Abdurashidxonov.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('hisob', 10, "Ikkinchi jahon urushi 1939-yilda boshlanib, 1945-yilda tugagan. U necha yil davom etgan?",
     ["6 yil", "4 yil", "5 yil", "7 yil"]),
    ('moslash', 10, "Yillarni voqealar bilan moslashtiring.\n"
     "1) 1945-yil; 2) 1957-yil; 3) 1961-yil; 4) 1969-yil.\n"
     "a) BMT tuzildi; b) Yerning birinchi sun’iy yo‘ldoshi uchirildi; c) Yu. Gagarin koinotga uchdi; d) inson ilk bor Oyga qadam qo‘ydi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekiston Respublikasi Qurolli Kuchlari qachon tashkil etilgan?",
     ["1992-yil 14-yanvarda", "1991-yil 31-avgustda", "1992-yil 2-martda", "1993-yil 9-mayda"]),
    ('xron', 11, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) so‘mning yagona to‘lov vositasi sifatida muomalaga kiritilishi; 2) Konstitutsiyaning qabul qilinishi; "
     "3) Harakatlar strategiyasining qabul qilinishi; 4) davlat mustaqilligining e’lon qilinishi.",
     ["4, 2, 1, 3", "2, 4, 1, 3", "4, 1, 2, 3", "4, 2, 3, 1"]),
    ('tn', 11, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Oliy Majlis Qonunchilik palatasi va Senatdan iborat.\n"
     "2) Yangi tahrirdagi Konstitutsiyaga ko‘ra Prezident 7 yil muddatga saylanadi.\n"
     "3) Senat a’zolarining barchasi xalq tomonidan to‘g‘ridan to‘g‘ri saylanadi.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: YuNESKOning Butunjahon merosi ro‘yxatiga kiritilgan O‘zbekiston shaharlarining tarixiy markazlari.",
     ["Toshkent", "Xiva (Ichan qal’a)", "Buxoro", "Shahrisabz"]),
])

DAYS[8] = ('2026-12-22', [
    # ---- 5-sinf ----
    ('hisob', 5, "Milodiy 2026-yil qaysi asr va qaysi ming yillikka to‘g‘ri keladi?",
     ["XXI asr, III ming yillik", "XX asr, II ming yillik", "XXI asr, II ming yillik", "XX asr, III ming yillik"]),
    ('oddiy', 5, "Qadimgi Yunonistonda ilk Olimpiya o‘yinlari qachon o‘tkazilgan?",
     ["mil. avv. 776-yilda", "mil. avv. 490-yilda", "milodiy 776-yilda", "mil. avv. 1200-yilda"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) «Avesto» – zardushtiylikning muqaddas kitobi.\n"
     "2) Zardushtiylikda olov muqaddas sanalgan.\n"
     "3) «Avesto» Qadimgi Xitoyda yozilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: hozirgi O‘zbekiston hududida joylashgan qadimgi davlat va viloyatlar.",
     ["Finikiya", "Baqtriya", "So‘g‘diyona", "Xorazm"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Hindistonda jamiyatning to‘rt tabaqaga bo‘linishi qanday atalgan?",
     ["varna", "polis", "nom", "patritsiy"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Peloponnes urushining boshlanishi; 2) Rim shahriga asos solinishi; 3) Aleksandrning Sharqqa yurishi boshlanishi; 4) Salamin dengiz jangi.",
     ["2, 4, 1, 3", "2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"]),
    ('tanlash', 6, "Faqat Qadimgi Xitoyga oid ma’lumotlarni tanlang.\n"
     "1) Konfutsiy ta’limoti; 2) ieroglif yozuvi; 3) papirusga yozish; 4) Buyuk Xitoy devori.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('sabab', 6, "Qadimgi Misrda geometriya va astronomiya bilimlari rivojlanishining asosiy sababi nima edi?",
     ["Nil toshqinidan keyin yerlarni qayta o‘lchash va toshqin vaqtini oldindan bilish zarurati", "Rim bilan urushlar",
      "dengiz savdosining yo‘qligi", "temirchilikning paydo bo‘lishi"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "962-yilda Muqaddas Rim imperiyasiga asos solgan german qiroli kim?",
     ["Otton I", "Buyuk Karl", "Xlodvig", "Fridrix Barbarossa"]),
    ('moslash', 7, "Allomalarni ularning asarlari bilan moslashtiring.\n"
     "1) Abu Rayhon Beruniy; 2) Ibn Sino; 3) Abu Nasr Forobiy; 4) Mahmud Koshg‘ariy.\n"
     "a) «Qadimgi xalqlardan qolgan yodgorliklar»; b) «Tib qonunlari»; c) «Fozil odamlar shahri»; d) «Devonu lug‘otit turk».",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Arab xalifaligining poytaxti Umaviylar davrida … A …, Abbosiylar davrida esa … B … shahri bo‘lgan.",
     ["A – Damashq; B – Bag‘dod", "A – Bag‘dod; B – Damashq", "A – Makka; B – Bag‘dod", "A – Damashq; B – Qohira"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: G‘aznaviylar hukmdorlari.",
     ["Ismoil Somoniy", "Sabuktegin", "Mahmud G‘aznaviy", "Mas’ud G‘aznaviy"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "«Mona Liza» («Jokonda») asarini yaratgan Uyg‘onish davri rassomi kim?",
     ["Leonardo da Vinchi", "Rafael Santi", "Mikelanjelo", "Albrext Dyurer"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Shohrux poytaxtni Hirotga ko‘chirgan.\n"
     "2) Husayn Boyqaro davrida Hirot madaniy markazga aylangan.\n"
     "3) Bobur 1526-yilda Panipat jangida mag‘lubiyatga uchragan.",
     ["T, T, N", "T, T, T", "N, T, N", "T, N, N"]),
    ('sabab', 8, "Buyuk geografik kashfiyotlarning asosiy sabablaridan biri nima edi?",
     ["Sharqqa olib boruvchi savdo yo‘llarining Usmonlilar tomonidan to‘silishi va ziravorlarga ehtiyoj", "Yevropada aholining kamayishi",
      "Amerika bilan savdo aloqalarining mavjudligi", "salib yurishlarining boshlanishi"]),
    ('hisob', 8, "Mirzo Ulug‘bek 1409-yilda Samarqand hokimi bo‘lib, 1449-yilda halok bo‘lgan. U necha yil hukmronlik qilgan?",
     ["40 yil", "38 yil", "45 yil", "36 yil"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1653-yilda Angliyada «lord-protektor» unvonini olgan inqilob yetakchisi kim?",
     ["Oliver Kromvel", "Karl I", "Vilgelm Oranskiy", "Jon Lokk"]),
    ('moslash', 9, "Ixtirochilarni ularning ixtirolari bilan moslashtiring.\n"
     "1) J. Uatt; 2) R. Fulton; 3) J. Stefenson; 4) S. Morze.\n"
     "a) bug‘ mashinasini takomillashtirgan; b) paroxod; c) parovoz; d) telegraf alifbosi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Bastiliyaning olinishi; 2) Qo‘qon xonligining tashkil topishi; 3) Nodirshohning Buxoroga yurishi; 4) Napoleonning Rossiyaga yurishi.",
     ["2, 3, 1, 4", "3, 2, 1, 4", "2, 1, 3, 4", "2, 3, 4, 1"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Yaponiyada 1603-yilda … A … syogunati o‘rnatilib, syogun qarorgohi … B … shahri bo‘lgan.",
     ["A – Tokugava; B – Edo", "A – Minamoto; B – Kioto", "A – Tokugava; B – Kioto", "A – Asikaga; B – Edo"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: Qo‘qon xonlari.",
     ["Muhammad Rahimxon", "Olimxon", "Umarxon", "Xudoyorxon"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1929–1933-yillardagi «Buyuk depressiya» qaysi mamlakatda birja inqirozi bilan boshlangan?",
     ["AQSh", "Germaniya", "Buyuk Britaniya", "Fransiya"]),
    ('sabab', 10, "AQShda F. Ruzvelt «Yangi kurs» siyosatini joriy etishining asosiy sababi nima edi?",
     ["mamlakatni Buyuk depressiya inqirozidan olib chiqish", "Birinchi jahon urushiga kirish",
      "mustamlakalarni ko‘paytirish", "SSSR bilan ittifoq tuzish"]),
    ('hisob', 10, "Turkiston general-gubernatorligi 1867-yilda tuzilib, 1917-yilda tugatilgan. U necha yil mavjud bo‘lgan?",
     ["50 yil", "52 yil", "48 yil", "47 yil"]),
    ('tanlash', 10, "Ikkinchi jahon urushida Gitlerga qarshi koalitsiyaning asosiy a’zolarini tanlang.\n"
     "1) AQSh; 2) Buyuk Britaniya; 3) SSSR; 4) Italiya.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Germaniyada Gitlerning hokimiyatga kelishi; 2) Versal tinchlik shartnomasi; 3) Myunxen kelishuvi; 4) Millatlar Ligasining tashkil topishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "Nyu-Yorkdagi Butunjahon savdo markaziga terrorchilik hujumi qaysi yili sodir bo‘lgan?",
     ["2001-yil 11-sentabrda", "1999-yil 11-sentabrda", "2003-yil 20-martda", "2005-yil 7-iyulda"]),
    ('tn', 11, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) O‘zbekiston Davlat bayrog‘i 1991-yil 18-noyabrda qabul qilingan.\n"
     "2) O‘zbekiston Davlat gerbi 1992-yil 2-iyulda qabul qilingan.\n"
     "3) O‘zbekiston 1992-yilda Yevropa Ittifoqiga a’zo bo‘lgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('hisob', 11, "Buyuk Britaniya 1973-yilda Yevropa hamjamiyatiga qo‘shilib, 2020-yilda Yevropa Ittifoqidan chiqqan. U necha yil a’zo bo‘lgan?",
     ["47 yil", "45 yil", "49 yil", "43 yil"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: Markaziy Osiyo davlatlari.",
     ["Ozarbayjon", "Qozog‘iston", "Qirg‘iziston", "Tojikiston"]),
])

DAYS[9] = ('2026-12-23', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Fors podshosi Kir II qo‘shinini tor-mor etgan massagetlar malikasi kim?",
     ["To‘maris", "Zarina", "Barchin", "Gulnor"]),
    ('hisob', 5, "Uch ming yillik necha asrdan iborat?",
     ["30 asr", "3 asr", "300 asr", "13 asr"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Shiroq – sak cho‘poni.\n"
     "2) Shiroq Doro I qo‘shinini suvsiz cho‘lga boshlab borgan.\n"
     "3) Shiroq Aleksandr Makedonskiyga qarshi qo‘zg‘olonga boshchilik qilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: qadimgi sivilizatsiyalar shakllangan daryo vodiylari.",
     ["Volga", "Nil", "Dajla", "Hind"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Rimda respublika tuzumiga barham berib, birinchi imperator bo‘lgan hukmdor kim?",
     ["Oktavian Avgust", "Yuliy Sezar", "Neron", "Konstantin I"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Afinada qarz qulligini bekor qilgan … A … islohotlari o‘tkazilgan, Spartaning qonunlari esa an’anaga ko‘ra … B … nomi bilan bog‘lanadi.",
     ["A – Solon; B – Likurg", "A – Likurg; B – Solon", "A – Perikl; B – Likurg", "A – Solon; B – Leonid"]),
    ('moslash', 6, "Dunyoning yetti mo‘jizasidan to‘rttasini ular joylashgan joy bilan moslashtiring.\n"
     "1) Xeops piramidasi; 2) Osma bog‘lar; 3) Zevs haykali; 4) Rodos kolossi.\n"
     "a) Misr; b) Bobil; c) Olimpiya; d) Rodos oroli.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('sabab', 6, "G‘arbiy Rim imperiyasi qulashining asosiy sabablaridan biri nima edi?",
     ["ichki inqiroz va german qabilalarining bosqinlari", "Xitoy bilan urush",
      "Buyuk ipak yo‘lining yopilishi", "Misrning Rimdan ajralib chiqishi"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "762-yilda Bag‘dod shahriga asos solgan Abbosiy xalifa kim?",
     ["al-Mansur", "Horun ar-Rashid", "al-Ma’mun", "Abu Bakr"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Muqanna qo‘zg‘oloni; 2) Qoraxoniylarning Buxoroni egallashi; 3) Qutayba ibn Muslimning Movarounnahrga yurishlari boshlanishi; "
     "4) Somoniylar davlatining tashkil topishi.",
     ["3, 1, 4, 2", "1, 3, 4, 2", "3, 4, 1, 2", "3, 1, 2, 4"]),
    ('tanlash', 7, "Faqat Muhammad Xorazmshohga oid ma’lumotlarni tanlang.\n"
     "1) uning davrida O‘tror voqeasi (1218) sodir bo‘lgan; 2) Bag‘dod xalifaligini tugatgan; "
     "3) Xorazmshohlar davlati uning davrida eng katta hududga ega bo‘lgan; 4) Kaspiy dengizidagi orolda vafot etgan.",
     ["1, 3, 4", "1, 2, 3", "2, 3, 4", "1, 2, 4"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: o‘rta asrlarda Yevropada ochilgan universitetlar.",
     ["Al-Azhar", "Boloniya", "Parij (Sorbonna)", "Oksford"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Boburdan keyin Hindistonda taxtga o‘tirgan uning o‘g‘li kim?",
     ["Humoyun", "Akbar", "Komron", "Shoh Jahon"]),
    ('moslash', 8, "Boburiy hukmdorlarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1) Bobur; 2) Humoyun; 3) Akbar; 4) Shoh Jahon.\n"
     "a) Panipat jangida (1526) g‘alaba qozongan; b) Sher Shohdan mag‘lub bo‘lib, Eronga ketgan; "
     "c) «Din-i ilohiy» ta’limotini joriy etgan; d) Toj Mahalni qurdirgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('hisob', 8, "Amir Temur 1370-yilda hokimiyatni qo‘lga olib, 1405-yilda vafot etgan. U necha yil hukmronlik qilgan?",
     ["35 yil", "33 yil", "37 yil", "45 yil"]),
    ('nuqta', 8, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1453-yilda sulton … A … boshchiligidagi usmonli turklar … B … shahrini egallab, Vizantiya imperiyasiga barham berdi.",
     ["A – Mehmed II; B – Konstantinopol", "A – Boyazid I; B – Konstantinopol", "A – Mehmed II; B – Rim", "A – Sulaymon I; B – Afina"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1871-yilda Germaniyani yagona imperiyaga birlashtirgan «temir kansler» kim?",
     ["Otto fon Bismark", "Vilgelm II", "Fridrix II", "Klemens Metternix"]),
    ('tanlash', 9, "Faqat AQSh mustaqilligi uchun urushga oid ma’lumotlarni tanlang.\n"
     "1) 1776-yilda Mustaqillik deklaratsiyasi qabul qilingan; 2) armiya qo‘mondoni – Jorj Vashington; "
     "3) Saratoga jangi; 4) Vaterloo jangi.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('moslash', 9, "Voqealarni ular sodir bo‘lgan yillar bilan moslashtiring.\n"
     "1) Niderlandiya inqilobining boshlanishi; 2) Angliya inqilobining boshlanishi; 3) Fransuz inqilobining boshlanishi; "
     "4) Rossiyada krepostnoylikning bekor qilinishi.\n"
     "a) 1566-yil; b) 1640-yil; c) 1789-yil; d) 1861-yil.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('sabab', 9, "Rossiya imperiyasining O‘rta Osiyoni bosib olishining asosiy sabablaridan biri nima edi?",
     ["sanoat uchun paxta xomashyosi va bozorga ehtiyoj hamda Angliya bilan raqobat", "Xitoyning hujum xavfi",
      "O‘rta Osiyo xonliklarining Rossiyaga hujumi", "Yevropada urushlarning tugashi"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Muhammad Rahimxon II Feruz taxallusi bilan she’rlar yozgan.\n"
     "2) 1873-yilgi shartnomadan keyin Xiva xonligi Rossiyaga qaram bo‘lib qolgan.\n"
     "3) Xivadagi Islomxo‘ja minorasi XVI asrda qurilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "Ikkinchi jahon urushi Yaponiyaning taslim bo‘lishi to‘g‘risidagi aktning imzolanishi bilan qachon yakunlangan?",
     ["1945-yil 2-sentabrda", "1945-yil 9-mayda", "1945-yil 6-avgustda", "1946-yil 1-yanvarda"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Xirosimaga atom bombasining tashlanishi; 2) Yalta konferensiyasi; 3) Yaponiyaning Perl-Xarborga hujumi; 4) Potsdam konferensiyasi.",
     ["3, 2, 4, 1", "2, 3, 4, 1", "3, 4, 2, 1", "3, 2, 1, 4"]),
    ('hisob', 10, "O‘zbekiston SSR 1924-yilda tuzilib, 1991-yilda mustaqillikka erishib, SSSR tarkibidan chiqqan. U SSSR tarkibida necha yil bo‘lgan?",
     ["67 yil", "69 yil", "65 yil", "74 yil"]),
    ('nuqta', 10, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1918-yil aprelda Toshkentda … A … tuzildi; 1924-yilgi milliy-hududiy chegaralanish natijasida … B … tashkil topdi.",
     ["A – Turkiston ASSR; B – O‘zbekiston SSR", "A – O‘zbekiston SSR; B – Turkiston ASSR",
      "A – Turkiston muxtoriyati; B – Buxoro XSR", "A – Turkiston ASSR; B – Xorazm XSR"]),
    ('tanlash', 10, "Faqat 1937–1938-yillardagi qatag‘on qurboni bo‘lgan adiblarni tanlang.\n"
     "1) Abdulla Qodiriy; 2) Cho‘lpon; 3) Abdurauf Fitrat; 4) G‘afur G‘ulom.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "Toshkent 2007-yilda qanday nomga sazovor bo‘lgan?",
     ["Islom madaniyati poytaxti", "Yevropa madaniyat poytaxti", "Olimpiya poytaxti", "Turkiy dunyo madaniyat poytaxti"]),
    ('xron', 11, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Yevropa Ittifoqiga 10 ta davlatning qo‘shilishi; 2) Buyuk Britaniyada Brexit referendumi; 3) Maastrixt shartnomasi; "
     "4) yevroning naqd pul sifatida muomalaga kiritilishi.",
     ["3, 4, 1, 2", "3, 1, 4, 2", "4, 3, 1, 2", "3, 4, 2, 1"]),
    ('tanlash', 11, "O‘zbekiston a’zo bo‘lgan xalqaro tashkilotlarni tanlang.\n"
     "1) BMT; 2) Shanxay hamkorlik tashkiloti; 3) Mustaqil Davlatlar Hamdo‘stligi; 4) NATO.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('sabab', 11, "Yevropa Ittifoqida yagona valyuta – yevroning joriy etilishidan asosiy maqsad nima edi?",
     ["a’zo davlatlar o‘rtasidagi savdo va iqtisodiy integratsiyani kuchaytirish", "AQSh dollarini taqiqlash",
      "NATO harbiy xarajatlarini qisqartirish", "Yevropa davlatlarining chegaralarini o‘zgartirish"]),
])

DAYS[10] = ('2026-12-24', [
    # ---- 5-sinf ----
    ('oddiy', 5, "1453-yil qaysi asrga to‘g‘ri keladi?",
     ["XV asr", "XIV asr", "XVI asr", "XIII asr"]),
    ('tanlash', 5, "Moddiy tarixiy manbalarni tanlang.\n"
     "1) qadimgi tanga; 2) sopol idish; 3) yilnoma; 4) qal’a xarobasi.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: hozirgi O‘zbekiston hududidagi qadimgi tarixiy-madaniy viloyatlar.",
     ["Rim", "So‘g‘d", "Baqtriya", "Xorazm"]),
    ('oddiy', 5, "Buyuk ipak yo‘li qachon shakllana boshlagan?",
     ["mil. avv. II asrda", "milodiy X asrda", "mil. avv. VIII asrda", "milodiy XV asrda"]),
    # ---- 6-sinf ----
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Ossuriya poytaxti Nineviyaning qulashi; 2) Hammurapi qonunlarining yaratilishi; "
     "3) Aleksandr Makedonskiyning Persepolni yondirishi; 4) Kir II ning Bobilni egallashi.",
     ["2, 1, 4, 3", "1, 2, 4, 3", "2, 4, 1, 3", "2, 1, 3, 4"]),
    ('moslash', 6, "Qadimgi davlatlarni ularning poytaxtlari bilan moslashtiring.\n"
     "1) Ossuriya; 2) Xett podsholigi; 3) Qin (Xitoy); 4) Ahamoniylar.\n"
     "a) Nineviya; b) Xattusa; c) Syanyan; d) Suza.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('tn', 6, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Buyuk Xitoy devori Qin Shi Xuandi davrida yaxlit qurila boshlagan.\n"
     "2) Xan sulolasi davrida Buyuk ipak yo‘li ochilgan.\n"
     "3) Lao-szi Qadimgi Hindistonda yashagan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('oddiy', 6, "Qadimgi Hindistonda jamiyatning qat’iy guruhlarga bo‘linishi qanday atalgan?",
     ["kastalar tizimi", "polis tizimi", "satrapiyalar", "nomlar"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "1206-yilda Hindistonda tashkil topgan davlat qanday nomlangan?",
     ["Dehli sultonligi", "Boburiylar davlati", "Gupta davlati", "Mauryalar davlati"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\n"
     "751-yilda … A … daryosi bo‘yidagi jangda arablar … B … qo‘shinini yengdi.",
     ["A – Talas; B – Xitoy (Tan)", "A – Sirdaryo; B – Turk xoqonligi", "A – Talas; B – Vizantiya", "A – Amudaryo; B – Xitoy (Tan)"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Normandlarning Angliyani bosib olishi; 2) Karl Buyukning imperator deb e’lon qilinishi; "
     "3) Angliyada «Buyuk erkinliklar xartiyasi»ning qabul qilinishi; 4) Verden shartnomasi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: Somoniylar hukmdorlari.",
     ["Alp Arslon", "Ismoil Somoniy", "Nasr II", "Nuh II"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1480-yilda Ugra daryosidagi «turish»dan keyin rus yerlari qaysi davlat hukmronligidan ozod bo‘lgan?",
     ["Oltin O‘rda", "Litva knyazligi", "Usmonlilar imperiyasi", "Livon ordeni"]),
    ('moslash', 8, "Sulolalar va hukmronliklarni ular boshlangan yillar bilan moslashtiring.\n"
     "1) Yaponiyada Kamakura syogunligi; 2) Yaponiyada Asikaga syogunligi; 3) Xitoyda Min sulolasi; 4) Koreyada Choson sulolasi.\n"
     "a) 1192-yil; b) 1338-yil; c) 1368-yil; d) 1392-yil.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Amir Temur 1395-yilda To‘xtamishni Terek daryosi bo‘yida tor-mor etgan.\n"
     "2) Amir Temur 1398-yilda Hindistonga yurish qilgan.\n"
     "3) Amir Temur Misrni bosib olib, Qohirada taxtga o‘tirgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('hisob', 8, "Yuz yillik urush 1337-yilda boshlanib, 1453-yilda tugagan. U aslida necha yil davom etgan?",
     ["116 yil", "100 yil", "106 yil", "126 yil"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "Buxoro amirligida Mang‘itlar sulolasiga asos solgan hukmdor kim?",
     ["Muhammad Rahimbiy", "Amir Haydar", "Amir Nasrullo", "Amir Muzaffar"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Vestfaliya sulhi; 2) Ispaniyaning «Yengilmas armada»si mag‘lubiyati; 3) Vena kongressi; "
     "4) Napoleon Bonapartning imperator deb e’lon qilinishi.",
     ["2, 1, 4, 3", "1, 2, 4, 3", "2, 4, 1, 3", "2, 1, 3, 4"]),
    ('sabab', 9, "Sanoat to‘ntarishi birinchi bo‘lib Angliyada boshlanishining asosiy sabablaridan biri nima edi?",
     ["to‘plangan kapital, mustamlakalardan keladigan xomashyo va arzon ishchi kuchi", "Angliyada qishloq xo‘jaligining yo‘qligi",
      "Fransiyaning Angliyaga yordami", "Angliyada qirollik hokimiyatining tugatilishi"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1868-yilgi shartnomaga ko‘ra Buxoro amirligi … A … va … B … shaharlarini Rossiyaga berishga majbur bo‘ldi.",
     ["A – Samarqand; B – Kattaqo‘rg‘on", "A – Toshkent; B – Xo‘jand", "A – Buxoro; B – Qarshi", "A – Samarqand; B – Termiz"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: Buxoro amirligining Mang‘it hukmdorlari.",
     ["Madalixon", "Shohmurod", "Amir Haydar", "Amir Nasrullo"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1917-yil fevralda Rossiyada sodir bo‘lgan inqilob natijasida nima yuz berdi?",
     ["monarxiya ag‘darildi", "bolsheviklar hokimiyatni egalladi", "SSSR tuzildi", "krepostnoylik bekor qilindi"]),
    ('moslash', 10, "Respublikalarni ular tuzilgan yillar bilan moslashtiring.\n"
     "1) Turkiston ASSR; 2) Xorazm XSR; 3) Tojikiston SSR; 4) O‘zbekiston SSR.\n"
     "a) 1918-yil; b) 1920-yil; c) 1929-yil; d) 1924-yil.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('hisob', 10, "Ikkinchi jahon urushi 1939-yil 1-sentabrda boshlanib, 1945-yil 2-sentabrda tugagan. U necha yil davom etgan?",
     ["6 yil", "5 yil", "4 yil", "7 yil"]),
    ('tanlash', 10, "1920–1930-yillarda O‘zbekistonda amalga oshirilgan siyosatga oid ma’lumotlarni tanlang.\n"
     "1) qishloq xo‘jaligini kollektivlashtirish; 2) «hujum» harakati; 3) Chernobil AES qurilishi; 4) savodsizlikni tugatish.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('nuqta', 10, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1925-yilda O‘zbekiston SSR poytaxti … A … etib belgilandi, 1930-yilda poytaxt … B … ga ko‘chirildi.",
     ["A – Samarqand; B – Toshkent", "A – Toshkent; B – Samarqand", "A – Buxoro; B – Toshkent", "A – Samarqand; B – Buxoro"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekistonda Prezident lavozimi qachon joriy etilgan?",
     ["1990-yil 24-martda", "1991-yil 31-avgustda", "1992-yil 8-dekabrda", "1994-yil 1-iyulda"]),
    ('xron', 11, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) O‘zbekiston Konstitutsiyasining qabul qilinishi; 2) so‘mning muomalaga kiritilishi; "
     "3) O‘zbekiston mustaqilligining e’lon qilinishi; 4) Konstitutsiyaning yangi tahriri bo‘yicha referendum.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    ('moslash', 11, "Xalqaro tashkilotlarni ularning bosh qarorgohi joylashgan shaharlar bilan moslashtiring.\n"
     "1) BMT; 2) NATO; 3) Shanxay hamkorlik tashkiloti; 4) MDH.\n"
     "a) Nyu-York; b) Bryussel; c) Pekin; d) Minsk.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ('sabab', 11, "SSSR parchalanishining asosiy sabablaridan biri nima edi?",
     ["chuqur iqtisodiy inqiroz va ittifoqdosh respublikalarning mustaqillikka intilishi", "AQSh bilan bevosita urush",
      "Xitoyning SSSR hududini bosib olishi", "Ikkinchi jahon urushidagi mag‘lubiyat"]),
])

DAYS[11] = ('2026-12-25', [
    # ---- 5-sinf ----
    ('hisob', 5, "O‘zbekiston 1991-yilda mustaqillikka erishgan. 2026-yilda mustaqillikka necha yil to‘ladi?",
     ["35 yil", "34 yil", "36 yil", "25 yil"]),
    ('oddiy', 5, "Mixxat yozuvini dastlab qaysi xalq ixtiro qilgan?",
     ["shumerlar", "misrliklar", "xitoyliklar", "finikiyaliklar"]),
    ('tanlash', 5, "Og‘zaki tarixiy manbalarni tanlang.\n"
     "1) doston; 2) afsona; 3) qadimgi tanga; 4) rivoyat.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: qadimgi dunyoning yetti mo‘jizasi.",
     ["Buyuk Xitoy devori", "Misr piramidalari", "Bobilning osma bog‘lari", "Rodos kolossi"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "«Gilgamish haqida doston» qaysi qadimgi o‘lkada yaratilgan?",
     ["Ikki daryo oralig‘i (Mesopotamiya)", "Qadimgi Misr", "Qadimgi Hindiston", "Qadimgi Xitoy"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Rim shahrining asos solinishi; 2) Marafon jangi; 3) Birinchi Olimpiya o‘yinlari; "
     "4) Rim imperiyasining G‘arbiy va Sharqiy qismlarga bo‘linishi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    ('moslash', 6, "Qadimgi inshootlarni ular joylashgan joy bilan moslashtiring.\n"
     "1) Xeops piramidasi; 2) Parfenon; 3) Kolizey; 4) Ur zikkurati.\n"
     "a) Afina; b) Mesopotamiya; c) Misr; d) Rim.",
     ["1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-b, 2-a, 3-d, 4-c", "1-c, 2-a, 3-b, 4-d"]),
    ('tn', 6, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Rim respublikasida har yili ikki konsul saylangan.\n"
     "2) Spartada o‘g‘il bolalar 7 yoshdan harbiy tarbiyaga berilgan.\n"
     "3) Marafon jangida forslar g‘alaba qozongan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "V asr o‘rtalarida O‘rta Osiyoda hukmronlik o‘rnatib, Eron Sosoniylarini ham o‘lpon to‘lashga majbur qilgan davlat qaysi?",
     ["Eftaliylar davlati", "Turk xoqonligi", "Kushon podsholigi", "Somoniylar davlati"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1040-yilda … A … jangida saljuqiylar … B … qo‘shinini tor-mor etdi.",
     ["A – Dandanakan; B – G‘aznaviylar", "A – Dandanakan; B – Qoraxoniylar", "A – Malazgird; B – G‘aznaviylar", "A – Talas; B – Vizantiya"]),
    ('oddiy', 7, "962-yilda Muqaddas Rim imperiyasiga kim asos solgan?",
     ["Otton I", "Karl Buyuk", "Fridrix Barbarossa", "Xlodvig"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: Amir Temur davrida Samarqandda bunyod etilgan inshootlar.",
     ["Oqsaroy", "Bibixonim masjidi", "Go‘ri Amir maqbarasi", "Ko‘ksaroy"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1552-yilda Qozon xonligini bosib olgan rus podshosi kim?",
     ["Ivan IV (Grozniy)", "Pyotr I", "Ivan III", "Mixail Romanov"]),
    ('xron', 8, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Ashtarxoniylar sulolasi hukmronligining boshlanishi; 2) Panipat jangi; "
     "3) Shayboniyxonning Samarqandni egallashi; 4) Nodirshohning Buxoroga yurishi.",
     ["3, 2, 1, 4", "2, 3, 1, 4", "3, 1, 2, 4", "3, 2, 4, 1"]),
    ('sabab', 8, "Yevropada Reformatsiya harakati boshlanishining sabablaridan biri nima edi?",
     ["katolik cherkovining indulgensiya sotishi va boylik to‘plashiga qarshi norozilik", "Usmonlilarning Venani egallashi",
      "Amerikaning kashf etilishi natijasida oltin tanqisligi", "Yuz yillik urushda Angliyaning g‘alabasi"]),
    ('tanlash', 8, "Pyotr I islohotlarini tanlang.\n"
     "1) Senatning tuzilishi; 2) muntazam armiya va flotning yaratilishi; "
     "3) krepostnoylik huquqining bekor qilinishi; 4) poytaxtning Peterburgga ko‘chirilishi.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "Italiyaning birlashuvi uchun kurashda «Qizil ko‘ylaklilar» ko‘ngillilar otryadiga kim boshchilik qilgan?",
     ["Juzeppe Garibaldi", "Kamillo Kavur", "Juzeppe Madzini", "Viktor Emmanuil II"]),
    ('moslash', 9, "XIX asr davlatlari va hukmdorlarini moslashtiring.\n"
     "1) Buxoro amirligi; 2) Xiva xonligi; 3) Qo‘qon xonligi; 4) Turkiston general-gubernatorligi.\n"
     "a) Umarxon; b) K. P. fon Kaufman; c) Amir Nasrullo; d) Muhammad Rahimxon II (Feruz).",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('hisob', 9, "Qo‘qon xonligi 1709-yilda tashkil topib, 1876-yilda tugatilgan. Xonlik necha yil mavjud bo‘lgan?",
     ["167 yil", "157 yil", "177 yil", "176 yil"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) 1898-yilgi Andijon qo‘zg‘oloniga Dukchi eshon boshchilik qilgan.\n"
     "2) 1892-yilgi «Vabo qo‘zg‘oloni» Samarqandda bo‘lib o‘tgan.\n"
     "3) 1916-yilgi qo‘zg‘olon mardikorlikka olish haqidagi farmonga qarshi ko‘tarilgan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: XIX asrda O‘rta Osiyoda mavjud bo‘lgan davlatlar.",
     ["Oltin O‘rda", "Buxoro amirligi", "Xiva xonligi", "Qo‘qon xonligi"]),
    # ---- 10-sinf ----
    ('sabab', 10, "Birinchi jahon urushining boshlanishiga nima bahona bo‘lgan?",
     ["Sarayevoda Avstriya-Vengriya taxt vorisi Frans Ferdinandning o‘ldirilishi", "Germaniyaning Polshaga hujumi",
      "AQShning Pyorl-Xarborga hujumi", "Rossiyada fevral inqilobi"]),
    ('oddiy', 10, "Ikkinchi jahon urushi qachon va qanday voqea bilan boshlangan?",
     ["1939-yil 1-sentabr, Germaniyaning Polshaga hujumi", "1941-yil 22-iyun, Germaniyaning SSSRga hujumi",
      "1914-yil 1-avgust, Germaniyaning Rossiyaga urush e’lon qilishi", "1938-yil, Avstriyaning Germaniyaga qo‘shib olinishi"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) NATOning tuzilishi; 2) Versal tinchlik shartnomasi; 3) BMTning tashkil topishi; 4) «Buyuk depressiya»ning boshlanishi.",
     ["2, 4, 3, 1", "4, 2, 3, 1", "2, 3, 4, 1", "2, 4, 1, 3"]),
    ('tanlash', 10, "1937–1938-yillardagi qatag‘on qurbonlari bo‘lgan o‘zbek adiblarini tanlang.\n"
     "1) Abdulla Qodiriy; 2) Cho‘lpon; 3) Abdurauf Fitrat; 4) G‘afur G‘ulom.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('nuqta', 10, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1979-yil dekabrda sovet qo‘shinlari … A … ga kiritildi va u yerdan … B … -yilda to‘liq olib chiqildi.",
     ["A – Afg‘oniston; B – 1989", "A – Afg‘oniston; B – 1985", "A – Eron; B – 1989", "A – Pokiston; B – 1991"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "1997-yilda Buyuk Britaniya Xitoyga qaysi hududni qaytarib bergan?",
     ["Gonkong", "Makao", "Tayvan", "Singapur"]),
    ('tn', 11, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) O‘zbekiston Yevropa Ittifoqiga a’zo bo‘lgan.\n"
     "2) Yugoslaviya XX asr oxirida bir necha mustaqil davlatlarga bo‘linib ketgan.\n"
     "3) Nelson Mandela 1994-yilda JARning birinchi qora tanli prezidenti bo‘lgan.",
     ["N, T, T", "T, T, T", "N, N, T", "N, T, N"]),
    ('moslash', 11, "Voqealarni ular sodir bo‘lgan yillar bilan moslashtiring.\n"
     "1) Jahon savdo tashkilotining (JST) tuzilishi; 2) naqd yevroning muomalaga kiritilishi; "
     "3) JSST tomonidan COVID-19 pandemiyasining e’lon qilinishi; 4) Iroq urushining boshlanishi.\n"
     "a) 2002; b) 2020; c) 1995; d) 2003.",
     ["1-c, 2-a, 3-b, 4-d", "1-a, 2-c, 3-b, 4-d", "1-c, 2-d, 3-b, 4-a", "1-c, 2-a, 3-d, 4-b"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: Markaziy Osiyo davlatlari.",
     ["Ozarbayjon", "Qozog‘iston", "Tojikiston", "Turkmaniston"]),
])

DAYS[12] = ('2026-12-26', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Tarixda 100 yillik vaqt oralig‘i nima deb ataladi?",
     ["asr", "ming yillik", "o‘n yillik", "era"]),
    ('hisob', 5, "Mil. avv. 500-yildan mil. avv. 200-yilgacha necha yil o‘tgan?",
     ["300 yil", "700 yil", "250 yil", "200 yil"]),
    ('tanlash', 5, "Hozirgi O‘zbekiston hududidagi qadimgi shaharlarni tanlang.\n"
     "1) Afrosiyob; 2) Termiz; 3) Karfagen; 4) Ko‘hna Urganch.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('oddiy', 5, "Odamlar mehnat qurollari yasashda dastlab qaysi metalldan foydalana boshlagan?",
     ["mis", "temir", "po‘lat", "alyuminiy"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "«Mahobxorat» va «Ramayana» dostonlari qaysi qadimgi mamlakatda yaratilgan?",
     ["Hindiston", "Xitoy", "Misr", "Yunoniston"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Mil. avv. 331-yilda … A … jangida Aleksandr Makedonskiy fors shohi … B … qo‘shinini tor-mor etdi.",
     ["A – Gavgamela; B – Doro III", "A – Marafon; B – Doro III", "A – Gavgamela; B – Kserks", "A – Issa; B – Kir II"]),
    ('ortiqcha', 6, "Ortiqcha javobni toping: Qadimgi Yunoniston xudolari.",
     ["Osiris", "Zevs", "Poseydon", "Afina"]),
    ('tanlash', 6, "Qadimgi Xitoy ixtirolarini tanlang.\n"
     "1) qog‘oz; 2) kompas; 3) harfli alifbo; 4) ipak gazlamasi.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Qur’oni karimning eng qadimgi nusxalaridan biri – «Usmon mushafi» hozir qaysi shaharda saqlanadi?",
     ["Toshkent", "Samarqand", "Buxoro", "Xiva"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Bag‘dod shahriga asos solinishi; 2) Hijrat; 3) Abbosiylar xalifaligining tashkil topishi; "
     "4) Umaviylar xalifaligining tashkil topishi.",
     ["2, 4, 3, 1", "2, 3, 4, 1", "4, 2, 3, 1", "2, 4, 1, 3"]),
    ('moslash', 7, "Sulolalarni ularning poytaxtlari bilan moslashtiring.\n"
     "1) Somoniylar; 2) G‘aznaviylar; 3) Qoraxoniylar; 4) Xorazmshoh-anushteginlar.\n"
     "a) Bolasog‘un; b) Urganch (Gurganj); c) Buxoro; d) G‘azna.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('tn', 7, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Husayn Boyqaro Samarqandda hukmronlik qilgan.\n"
     "2) Shohruh davlat poytaxtini Hirotga ko‘chirgan.\n"
     "3) Ulug‘bek madrasasi Samarqanddagi Registon maydonida joylashgan.",
     ["N, T, T", "T, T, T", "N, N, T", "N, T, N"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "Hindistonda «Din-i Ilohiy» ta’limotini ilgari surgan va diniy bag‘rikenglik siyosatini olib borgan boburiy hukmdor kim?",
     ["Akbar", "Humoyun", "Shoh Jahon", "Avrangzeb"]),
    ('hisob', 8, "Shayboniylar Movarounnahrda 1500-yildan 1601-yilgacha hukmronlik qilgan. Ularning hukmronligi necha yil davom etgan?",
     ["101 yil", "111 yil", "99 yil", "91 yil"]),
    ('ortiqcha', 8, "Ortiqcha javobni toping: Ashtarxoniylar sulolasi hukmdorlari.",
     ["Abdullaxon II", "Imomqulixon", "Subhonqulixon", "Abdulazizxon"]),
    ('oddiy', 8, "1600-yilda Angliyada Hindiston va Sharq mamlakatlari bilan savdo qilish uchun qanday kompaniya tuzilgan?",
     ["Ost-Indiya kompaniyasi", "Gudzon ko‘rfazi kompaniyasi", "Moskva kompaniyasi", "Levant kompaniyasi"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1853–1856-yillardagi Qrim urushida Rossiya qaysi davlatlar ittifoqiga qarshi urushgan?",
     ["Usmonli imperiyasi, Angliya, Fransiya va Sardiniya", "Germaniya va Avstriya-Vengriya", "Shvetsiya va Polsha", "Yaponiya va AQSh"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Germaniya imperiyasining e’lon qilinishi; 2) Vena kongressi; 3) AQShda Fuqarolar urushining boshlanishi; "
     "4) Fransiyada inqilobning boshlanishi.",
     ["4, 2, 3, 1", "2, 4, 3, 1", "4, 3, 2, 1", "4, 2, 1, 3"]),
    ('tanlash', 9, "Turkiston jadidlarini tanlang.\n"
     "1) Munavvar qori Abdurashidxonov; 2) Mahmudxo‘ja Behbudiy; 3) Abdulla Avloniy; 4) Amir Muzaffar.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('sabab', 9, "Rossiya imperiyasining O‘rta Osiyoni bosib olishga intilishining asosiy sabablaridan biri nima edi?",
     ["sanoat uchun xomashyo (ayniqsa paxta) manbai va mahsulot bozoriga ega bo‘lish", "Hindistonni Angliyadan himoya qilish",
      "O‘rta Osiyo xonliklarining Rossiyaga hujum qilishi", "Rossiyada g‘alla yetishmasligi"]),
    ('oddiy', 9, "1870-yildan Toshkentda chiqa boshlagan o‘zbek tilidagi birinchi gazeta qanday nomlangan?",
     ["«Turkiston viloyatining gazeti»", "«Taraqqiy»", "«Oyina»", "«Sadoi Turkiston»"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1949-yil oktabrda Xitoy Xalq Respublikasini e’lon qilgan rahbar kim?",
     ["Mao Szedun", "Chan Kayshi", "Sun Yatsen", "Den Syaopin"]),
    ('moslash', 10, "Ikkinchi jahon urushi davridagi davlatlar va ularning rahbarlarini moslashtiring.\n"
     "1) Germaniya; 2) Italiya; 3) AQSh; 4) Buyuk Britaniya.\n"
     "a) F. Ruzvelt; b) U. Cherchill; c) A. Gitler; d) B. Mussolini.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a", "1-c, 2-a, 3-d, 4-b"]),
    ('hisob', 10, "Birinchi jahon urushi 1918-yilda tugagan, Ikkinchi jahon urushi esa 1939-yilda boshlangan. Ular orasida necha yil o‘tgan?",
     ["21 yil", "20 yil", "25 yil", "19 yil"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Qishloq xo‘jaligini yoppasiga kollektivlashtirish 1950-yillarda boshlangan.\n"
     "2) SSSR 1922-yil dekabrda tashkil topgan.\n"
     "3) Yangi iqtisodiy siyosat (NEP) 1921-yilda joriy etilgan.",
     ["N, T, T", "T, T, T", "N, N, T", "T, T, N"]),
    ('ortiqcha', 10, "Ortiqcha javobni toping: Ikkinchi jahon urushidagi antigitler koalitsiyasi davlatlari.",
     ["Yaponiya", "SSSR", "AQSh", "Buyuk Britaniya"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekiston Respublikasi Davlat madhiyasi so‘zlarining muallifi kim?",
     ["Abdulla Oripov", "Erkin Vohidov", "G‘afur G‘ulom", "Muhammad Yusuf"]),
    ('nuqta', 11, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1991-yil dekabrda … A … kelishuvi bilan SSSR tugatilib, … B … tuzildi.",
     ["A – Belovej; B – Mustaqil Davlatlar Hamdo‘stligi", "A – Belovej; B – Yevropa Ittifoqi",
      "A – Yalta; B – Mustaqil Davlatlar Hamdo‘stligi", "A – Potsdam; B – Shanxay hamkorlik tashkiloti"]),
    ('tanlash', 11, "O‘zbekiston a’zo bo‘lgan xalqaro tashkilotlarni tanlang.\n"
     "1) BMT; 2) MDH; 3) Shanxay hamkorlik tashkiloti; 4) NATO.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('oddiy', 11, "2022-yil sentabrda Samarqandda qaysi xalqaro tashkilot davlat rahbarlarining sammiti bo‘lib o‘tgan?",
     ["Shanxay hamkorlik tashkiloti", "Yevropa Ittifoqi", "NATO", "Arab davlatlari ligasi"]),
])

DAYS[13] = ('2026-12-27', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Tosh asrining eng qadimgi va eng uzoq davom etgan bosqichi qanday ataladi?",
     ["paleolit (qadimgi tosh asri)", "mezolit (o‘rta tosh asri)", "neolit (yangi tosh asri)", "eneolit (mis-tosh asri)"]),
    ('tanlash', 5, "O‘zbekiston hududidagi tosh asri yodgorliklarini tanlang.\n"
     "1) Obirahmat; 2) Teshiktosh; 3) Afrosiyob; 4) Ko‘lbuloq.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('hisob', 5, "Xristofor Kolumb Amerikaga 1492-yilda yetib borgan. 2026-yilgacha necha yil o‘tgan?",
     ["534 yil", "524 yil", "544 yil", "434 yil"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: qadimgi yozuv turlari.",
     ["kompas", "mixxat yozuvi", "iyeroglif yozuvi", "alifbo yozuvi"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Misrda xalq tomonidan «tirik xudo» deb hisoblangan hukmdor qanday atalgan?",
     ["fir’avn", "konsul", "imperator", "arxont"]),
    ('moslash', 6, "Qadimgi yunon olimlarini ular shug‘ullangan fan bilan moslashtiring.\n"
     "1) Pifagor; 2) Gerodot; 3) Gippokrat; 4) Arximed.\n"
     "a) tarix; b) tibbiyot; c) matematika; d) mexanika.",
     ["1-c, 2-a, 3-b, 4-d", "1-a, 2-c, 3-b, 4-d", "1-c, 2-b, 3-a, 4-d", "1-c, 2-a, 3-d, 4-b"]),
    ('sabab', 6, "G‘arbiy Rim imperiyasi qulashining asosiy sabablaridan biri nima edi?",
     ["chuqur ichki inqiroz va german qabilalarining (varvarlarning) hujumlari", "Xitoy qo‘shinlarining bosqini",
      "arablarning Rimni egallashi", "Rim aholisining Amerikaga ko‘chib ketishi"]),
    ('tn', 6, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Aleksandr Makedonskiy yoshligida Aristotelning shogirdi bo‘lgan.\n"
     "2) Aleksandr Makedonskiy Xitoyni bosib olgan.\n"
     "3) Spitamen yunon-makedon qo‘shinlariga qarshi kurashga boshchilik qilgan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "750-yilda Umaviylar xalifaligining ag‘darilishida muhim rol o‘ynagan xurosonlik sarkarda kim?",
     ["Abu Muslim", "Qutayba ibn Muslim", "Muqanna", "Rofe ibn Lays"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1258-yilda … A … boshchiligidagi mo‘g‘ullar … B … shahrini egallab, Abbosiylar xalifaligiga barham berdi.",
     ["A – Hulagu; B – Bag‘dod", "A – Botu; B – Bag‘dod", "A – Hulagu; B – Damashq", "A – Chingizxon; B – Qohira"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Shohruh hukmronligining boshlanishi; 2) Anqara jangi; 3) Ulug‘bek rasadxonasining qurilishi; "
     "4) Amir Temurning To‘xtamish ustidan Terek bo‘yidagi g‘alabasi.",
     ["4, 2, 1, 3", "2, 4, 1, 3", "4, 1, 2, 3", "4, 2, 3, 1"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: Xorazmshoh-anushteginlar hukmdorlari.",
     ["Alptegin", "Otsiz", "Takash", "Alouddin Muhammad"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1557-yilda Abdullaxon II Shayboniylar davlatining poytaxtini qaysi shaharga ko‘chirgan?",
     ["Buxoro", "Samarqand", "Toshkent", "Termiz"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Yermak Sibir xonligiga qarshi yurish qilgan.\n"
     "2) Ivan IV Rossiyada birinchi bo‘lib rasman «podsho» unvonini olgan.\n"
     "3) Pyotr I Shimoliy urushda Shvetsiya ustidan g‘alaba qozongan.",
     ["T, T, T", "T, T, N", "T, N, T", "N, T, T"]),
    ('moslash', 8, "XVI–XVII asr sulolalarini ular hukmronlik qilgan mamlakatlar bilan moslashtiring.\n"
     "1) Shayboniylar; 2) Safaviylar; 3) Boburiylar; 4) Min.\n"
     "a) Hindiston; b) Xitoy; c) Movarounnahr (Buxoro xonligi); d) Eron.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('hisob', 8, "Romanovlar sulolasi Rossiyada 1613-yildan 1917-yilgacha hukmronlik qilgan. Bu necha yil davom etgan?",
     ["304 yil", "294 yil", "314 yil", "300 yil"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1869-yilda ochilgan, O‘rta yer dengizini Qizil dengiz bilan bog‘lagan kanal qaysi?",
     ["Suvaysh kanali", "Panama kanali", "Kiyl kanali", "Korinf kanali"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Yaponiyada Meyji islohotlarining boshlanishi; 2) Hindistonda sipohiylar qo‘zg‘oloni; "
     "3) Birinchi «opiy» urushi; 4) Xitoyda Taypinlar qo‘zg‘olonining boshlanishi.",
     ["3, 4, 2, 1", "4, 3, 2, 1", "3, 2, 4, 1", "3, 4, 1, 2"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Lotin Amerikasida ispan mustamlakachiligiga qarshi kurashgan … A … «Ozodlik beruvchi» deb atalgan; "
     "uning nomi bilan … B … davlati nomlangan.",
     ["A – Simon Bolivar; B – Boliviya", "A – Simon Bolivar; B – Venesuela", "A – Migel Idalgo; B – Boliviya", "A – Xose San-Martin; B – Argentina"]),
    ('tanlash', 9, "1860–1870-yillarda Rossiya imperiyasi tomonidan bosib olingan shaharlarni tanlang.\n"
     "1) Toshkent; 2) Samarqand; 3) Xo‘jand; 4) Buxoro.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('sabab', 9, "1905–1907-yillardagi Rossiya inqilobining sabablaridan biri nima edi?",
     ["rus-yapon urushidagi mag‘lubiyat va ishchi-dehqonlarning og‘ir ahvoli", "Birinchi jahon urushidagi mag‘lubiyat",
      "krepostnoylik huquqining bekor qilinishi", "SSSRning tashkil topishi"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1918–1920-yillarda Turkistonda sovet hokimiyatiga qarshi qurolli kurash qatnashchilari sovet manbalarida qanday nomlangan?",
     ["«bosmachilar» (aslida – istiqlolchilar)", "jadidlar", "qadimchilar", "«yosh buxoroliklar»"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) SSSRda «qayta qurish» siyosatining e’lon qilinishi; 2) birinchi sun’iy yo‘ldoshning uchirilishi; "
     "3) Yu. Gagarinning koinotga parvozi; 4) sovet qo‘shinlarining Afg‘onistonga kiritilishi.",
     ["2, 3, 4, 1", "3, 2, 4, 1", "2, 4, 3, 1", "2, 3, 1, 4"]),
    ('moslash', 10, "Shaxslarni ularning lavozimi bilan moslashtiring.\n"
     "1) Fayzulla Xo‘jayev; 2) Yo‘ldosh Oxunboboyev; 3) Sharof Rashidov; 4) Islom Karimov.\n"
     "a) O‘zbekiston Kompartiyasi MK birinchi kotibi (1959–1983); b) O‘zbekiston Respublikasining birinchi Prezidenti; "
     "c) O‘zSSR Xalq Komissarlari Sovetining birinchi raisi; d) O‘zSSR MIK raisi.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Toshkent metrosi 1977-yilda ishga tushirilgan.\n"
     "2) «Paxta ishi» 1950-yillarda boshlangan.\n"
     "3) 1989-yilda o‘zbek tiliga davlat tili maqomi berilgan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    ('ortiqcha', 10, "Ortiqcha javobni toping: Ikkinchi jahon urushidan keyin tuzilgan harbiy-siyosiy bloklar.",
     ["Antanta", "NATO", "Varshava Shartnomasi Tashkiloti", "SEATO"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekistonda «Xotira va qadrlash kuni» qachon nishonlanadi?",
     ["9-may", "1-sentabr", "8-dekabr", "14-yanvar"]),
    ('hisob', 11, "O‘zbekiston 1992-yilda BMTga a’zo bo‘lgan. 2026-yilda uning BMTdagi a’zoligiga necha yil to‘ladi?",
     ["34 yil", "35 yil", "33 yil", "32 yil"]),
    ('sabab', 11, "Orol dengizi fojiasining asosiy sababi nima?",
     ["Amudaryo va Sirdaryo suvlarining sug‘orish uchun haddan tashqari ko‘p olinishi", "kuchli zilzilalar",
      "dengizga neft quyilishi", "iqlimning keskin sovishi"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: O‘zbekiston Respublikasi viloyatlari.",
     ["O‘sh", "Navoiy", "Jizzax", "Sirdaryo"]),
])

DAYS[14] = ('2026-12-28', [
    # ---- 5-sinf ----
    ('hisob', 5, "XXI asr 2001-yildan boshlangan. 2026-yil XXI asrning nechanchi yili hisoblanadi?",
     ["26-yili", "25-yili", "27-yili", "21-yili"]),
    ('oddiy', 5, "Hijriy yil hisobi qaysi yildan boshlanadi?",
     ["622-yildan", "570-yildan", "632-yildan", "751-yildan"]),
    ('tanlash', 5, "Tarixiy manbalar saqlanadigan va o‘rganiladigan joylarni tanlang.\n"
     "1) muzey; 2) arxiv; 3) kutubxona; 4) stadion.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: tarix faniga yordam beruvchi fanlar.",
     ["geometriya", "arxeologiya", "numizmatika", "etnografiya"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi yunon mualliflari Amudaryo va Sirdaryoni qanday nomlar bilan atashgan?",
     ["Oks va Yaksart", "Dajla va Furot", "Ind va Gang", "Nil va Iordan"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Qadimgi Farg‘ona davlati Xitoy manbalarida … A … deb atalgan; Xitoy imperatorlari u yerning mashhur … B … ni qo‘lga kiritishga intilgan.",
     ["A – Davan; B – «samoviy» otlari (arg‘umoqlar)", "A – Qang‘; B – ipak gazlamalari", "A – Davan; B – oltin konlari", "A – Baqtriya; B – «samoviy» otlari"]),
    ('moslash', 6, "Qadimgi davlatlarni ular joylashgan hududlar bilan moslashtiring.\n"
     "1) Qang‘ davlati; 2) Davan; 3) Baqtriya; 4) Xorazm.\n"
     "a) Farg‘ona vodiysi; b) Amudaryoning quyi oqimi; c) Sirdaryoning o‘rta oqimi; d) Amudaryoning yuqori oqimi.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-d, 2-a, 3-c, 4-b"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Aleksandr Makedonskiyning O‘rta Osiyoga yurishi; 2) Yunon-Baqtriya podsholigining tashkil topishi; "
     "3) Kir II ning massagetlarga qarshi yurishi; 4) Kushon podsholigining tashkil topishi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "VI asr o‘rtalarida Turk xoqonligiga asos solgan hukmdor kim?",
     ["Bumin", "Istami", "Muqanxon", "Tardu"]),
    ('tn', 7, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) 1141-yildagi Katvon jangida qoraxitoylar yengilgan.\n"
     "2) Sotuq Bug‘roxon islomni qabul qilgan ilk qoraxoniy hukmdor bo‘lgan.\n"
     "3) Sulton Sanjar Saljuqiylar davlatining sultoni bo‘lgan.",
     ["N, T, T", "T, T, T", "N, N, T", "N, T, N"]),
    ('sabab', 7, "1365-yilda Samarqandda sarbadorlar harakati ko‘tarilishining asosiy sababi nima edi?",
     ["mo‘g‘ul qo‘shinlarining Samarqandga hujumi va bosqinchilar zulmi", "Amir Temurning Samarqandni qamal qilishi",
      "arab xalifaligining yangi soliqlar joriy qilishi", "Oltin O‘rda xonining Samarqandni poytaxt qilishi"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: Chig‘atoy ulusi xonlari.",
     ["Botuxon", "Kebekxon", "Tarmashirin", "Qozonxon"]),
    # ---- 8-sinf ----
    ('hisob', 8, "Grigoriy taqvimi Yevropada 1582-yilda, Rossiyada esa 1918-yilda joriy etilgan. Oradan necha yil o‘tgan?",
     ["336 yil", "326 yil", "346 yil", "236 yil"]),
    ('xron', 8, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Martin Lyuterning 95 tezisi; 2) Parijda Varfolomey kechasi; 3) Vestfaliya sulhi; 4) Fransiyada Nant ediktining qabul qilinishi.",
     ["1, 2, 4, 3", "2, 1, 4, 3", "1, 4, 2, 3", "1, 2, 3, 4"]),
    ('tanlash', 8, "XVI asrda Movarounnahrda bunyod etilgan obidalarni tanlang.\n"
     "1) Buxorodagi Mir Arab madrasasi; 2) Toshkentdagi Ko‘kaldosh madrasasi; 3) Bibixonim masjidi; "
     "4) Buxorodagi Abdullaxon madrasasi.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('oddiy', 8, "1526-yilda Mohach jangida Usmonli qo‘shinlari qaysi davlat qo‘shinini tor-mor etgan?",
     ["Vengriya", "Polsha", "Rossiya", "Ispaniya"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "Munis boshlagan «Firdavs ul-iqbol» tarixiy asarini davom ettirgan xivalik tarixchi va shoir kim?",
     ["Muhammad Rizo Ogahiy", "Bayoniy", "Feruz", "Furqat"]),
    ('moslash', 9, "XIX asr ixtirolarini ularning mualliflari bilan moslashtiring.\n"
     "1) telefon; 2) telegraf alifbosi; 3) radio; 4) benzinli avtomobil.\n"
     "a) S. Morze; b) K. Bens; c) A. Bell; d) A. Popov.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) 1861-yilda Rossiyada krepostnoylik huquqi bekor qilingan.\n"
     "2) Italiyaning birlashuvi 1918-yilda yakunlangan.\n"
     "3) Germaniya imperiyasi 1871-yilda Versal saroyida e’lon qilingan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: XIX asr ixtirolari.",
     ["internet", "telefon", "fotografiya", "bug‘ parovozi"]),
    ('sabab', 9, "AQShda 1861–1865-yillardagi Fuqarolar urushining asosiy sababi nima edi?",
     ["Shimol va Janub shtatlari o‘rtasidagi qullik masalasidagi kelishmovchilik", "Angliyaning AQShga hujumi",
      "Meksika bilan chegara nizosi", "Fransiyaning Luizianani qaytarib olishga urinishi"]),
    # ---- 10-sinf ----
    ('nuqta', 10, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1943-yilgi … A … konferensiyasida SSSR, AQSh va Buyuk Britaniya rahbarlari Yevropada … B … ochish to‘g‘risida kelishib oldi.",
     ["A – Tehron; B – ikkinchi frontni", "A – Potsdam; B – ikkinchi frontni", "A – Tehron; B – BMTni", "A – Myunxen; B – harbiy bazalarni"]),
    ('hisob', 10, "O‘zbekiston SSR 1924-yilda tuzilgan, O‘zbekiston 1991-yilda mustaqillikka erishgan. O‘zbekiston necha yil SSSR tarkibida bo‘lgan?",
     ["67 yil", "77 yil", "57 yil", "69 yil"]),
    ('tanlash', 10, "1945–1950-yillarda mustaqillikka erishgan davlatlarni tanlang.\n"
     "1) Hindiston; 2) Indoneziya; 3) Kanada; 4) Pokiston.",
     ["1, 2, 4", "1, 2, 3", "2, 3, 4", "1, 3, 4"]),
    ('sabab', 10, "1920–1930-yillarda O‘zbekistonda paxta yakkahokimligi kuchayishining asosiy sababi nima edi?",
     ["markazning SSSRni «paxta mustaqilligi»ga erishtirish siyosati", "o‘zbek dehqonlarining g‘allani yoqtirmasligi",
      "paxtaning faqat O‘zbekistonda o‘sishi", "Angliyaning paxtaga bo‘lgan buyurtmalari"]),
    ('oddiy', 10, "Ikkinchi jahon urushi yillarida 14 nafar yetim bolani asrab olgan toshkentlik oila kimlarning oilasi edi?",
     ["Shoahmad va Bahri Shomahmudovlar", "Yo‘ldosh va Saodat Oxunboboyevlar", "Usmon va Zulfiya Yusupovlar", "Sobir va Halima Rahimovlar"]),
    # ---- 11-sinf ----
    ('xron', 11, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Shanxay hamkorlik tashkilotining tuzilishi; 2) MDHning tuzilishi; 3) Samarqanddagi ShHT sammiti; "
     "4) Toshkentning «Islom madaniyati poytaxti» deb e’lon qilinishi.",
     ["2, 1, 4, 3", "1, 2, 4, 3", "2, 4, 1, 3", "2, 1, 3, 4"]),
    ('moslash', 11, "BMT Bosh kotiblarini ularning vatani bilan moslashtiring.\n"
     "1) Kofi Annan; 2) Pan Gi Mun; 3) Antoniu Guterrish; 4) Butros Butros-G‘oliy.\n"
     "a) Portugaliya; b) Misr; c) Gana; d) Janubiy Koreya.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: Yevropa Ittifoqiga a’zo davlatlar.",
     ["Norvegiya", "Germaniya", "Fransiya", "Italiya"]),
    ('oddiy', 11, "Toshkent shahrining 2200 yilligi qaysi yili keng nishonlangan?",
     ["2009-yilda", "2007-yilda", "2011-yilda", "2001-yilda"]),
])

DAYS[15] = ('2026-12-29', [
    # ---- 5-sinf ----
    ('oddiy', 5, "O‘tmishdagi davlatlar chegaralari, janglar va savdo yo‘llarini ko‘rsatuvchi xarita qanday ataladi?",
     ["tarixiy xarita", "iqlim xaritasi", "yulduzlar xaritasi", "tabiiy xarita"]),
    ('hisob', 5, "Bir ming yillik 10 asrdan iborat. 3 ming yillik necha asrni tashkil etadi?",
     ["30 asr", "3 asr", "300 asr", "13 asr"]),
    ('tn', 5, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Numizmatika qadimgi yozuvlarni o‘rganadi.\n"
     "2) Qadimgi yunon tarixchisi Gerodot «tarix otasi» deb ataladi.\n"
     "3) Arxeologlar qadimgi buyumlarni qazishmalar orqali topadi.",
     ["N, T, T", "T, T, T", "N, N, T", "N, T, N"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: Qadimgi Misr bilan bog‘liq tushunchalar.",
     ["zikkurat", "piramida", "fir’avn", "papirus"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Bobil podshosi Navuxodonosor II davrida bunyod etilgan va dunyoning yetti mo‘jizasidan biri hisoblangan inshoot qaysi?",
     ["Bobilning osma bog‘lari", "Xeops piramidasi", "Parfenon", "Kolizey"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Punik urushlarining boshlanishi; 2) Salamin dengiz jangi; 3) Afinada Solon islohotlari; "
     "4) Vezuviy otilib, Pompey shahrining halok bo‘lishi.",
     ["3, 2, 1, 4", "2, 3, 1, 4", "3, 1, 2, 4", "3, 2, 4, 1"]),
    ('sabab', 6, "Qadimgi Yunonistonda ko‘plab mustaqil polislar (shahar-davlatlar) vujudga kelishining sabablaridan biri nima edi?",
     ["tog‘li relyef hududni bir-biridan ajralgan vodiylarga bo‘lib turgani", "Nil daryosining toshqinlari",
      "Rim imperiyasining farmoni", "yunonlarning ko‘chmanchi chorvachilik bilan shug‘ullangani"]),
    ('moslash', 6, "Qadimgi hukmdorlarni ular boshqargan davlatlar bilan moslashtiring.\n"
     "1) Ashoka; 2) Ramses II; 3) Navuxodonosor II; 4) Perikl.\n"
     "a) Bobil; b) Afina; c) Hindiston (Mauryalar); d) Misr.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "X asrda yozilgan «Buxoro tarixi» asarining muallifi kim?",
     ["Abu Bakr Narshaxiy", "Abu Rayhon Beruniy", "Mahmud Koshg‘ariy", "Abu Nasr Forobiy"]),
    ('tanlash', 7, "Mahmud G‘aznaviy saroyida bo‘lgan allomalarni tanlang.\n"
     "1) Abu Rayhon Beruniy; 2) Abulqosim Firdavsiy; 3) Unsuriy; 4) Alisher Navoiy.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('nuqta', 7, "Nuqtalar o‘rnini to‘ldiring.\n"
     "XIV asrda Buxoroda yashagan … A … tariqatining asoschisi – … B … «Dil ba yoru, dast ba kor» shiorini ilgari surgan.",
     ["A – naqshbandiya; B – Bahouddin Naqshband", "A – yassaviya; B – Bahouddin Naqshband",
      "A – naqshbandiya; B – Ahmad Yassaviy", "A – kubroviya; B – Najmiddin Kubro"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Kebekxonning pul islohoti; 2) Xorazmshoh Muhammadning qoraxitoylarni yengishi; "
     "3) Amir Temurning oliy hukmdor deb e’lon qilinishi; 4) Chingizxonning Movarounnahrga yurishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1512-yilda Xiva (Xorazm) xonligiga asos solgan sulola qaysi?",
     ["Arabshohiylar (Elbarsxon)", "Shayboniylar", "Ashtarxoniylar", "Qo‘ng‘irotlar"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Hindistonda Boburiylar davlatiga 1526-yilda asos solingan.\n"
     "2) Boburiylar davlati Xitoyda tashkil topgan.\n"
     "3) Agradagi Toj Mahal maqbarasini Shoh Jahon qurdirgan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    ('sabab', 8, "XVII asr o‘rtalarida Angliyada inqilob boshlanishining asosiy sababi nima edi?",
     ["qirolning mutlaq hokimiyatga intilishi va parlament bilan ziddiyati", "Ispaniyaning Angliyani bosib olishi",
      "Amerikaning mustaqillik e’lon qilishi", "Fransiyada inqilob boshlangani"]),
    ('ortiqcha', 8, "Ortiqcha javobni toping: Uyg‘onish davri rassomlari.",
     ["Pablo Pikasso", "Leonardo da Vinchi", "Rafael Santi", "Mikelanjelo Buonarroti"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1848-yilda «Kommunistik partiya manifesti»ni kimlar yozgan?",
     ["K. Marks va F. Engels", "V. Lenin va I. Stalin", "Volter va J.-J. Russo", "A. Smit va D. Rikardo"]),
    ('hisob', 9, "AQShda Mustaqillik deklaratsiyasi 1776-yilda qabul qilingan, Fuqarolar urushi esa 1861-yilda boshlangan. Oradan necha yil o‘tgan?",
     ["85 yil", "75 yil", "95 yil", "65 yil"]),
    ('tanlash', 9, "XIX asrda Buxoro amirligini boshqargan hukmdorlarni tanlang.\n"
     "1) Amir Haydar; 2) Amir Nasrullo; 3) Amir Muzaffar; 4) Xudoyorxon.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('moslash', 9, "Jadid ma’rifatparvarlarini ularning asarlari bilan moslashtiring.\n"
     "1) Mahmudxo‘ja Behbudiy; 2) Abdulla Avloniy; 3) Abdurauf Fitrat; 4) Munavvar qori.\n"
     "a) «Munozara»; b) «Adibi avval»; c) «Padarkush»; d) «Turkiy guliston yoxud axloq».",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Qo‘qon xonligining tugatilishi; 2) Toshkentning bosib olinishi; 3) Jizzax qo‘zg‘oloni; 4) Samarqandning bosib olinishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1927-yildan O‘zbekistonda boshlangan «Hujum» harakati nimaga qaratilgan edi?",
     ["xotin-qizlarni paranjidan ozod qilib, ijtimoiy hayotga jalb etishga", "boylarning yerlarini tortib olishga",
      "sanoat korxonalarini qurishga", "savodsizlikni tugatishga"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) BMT Ustavi 1945-yilda San-Fransisko konferensiyasida qabul qilingan.\n"
     "2) Nyurnberg sudida fashist harbiy jinoyatchilari sud qilingan.\n"
     "3) «Marshall rejasi» SSSR iqtisodiyotini tiklash uchun ishlab chiqilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('moslash', 10, "«Sovuq urush» voqealarini ular sodir bo‘lgan yillar bilan moslashtiring.\n"
     "1) Berlin devorining qurilishi; 2) Karib inqirozi; 3) Koreya urushining boshlanishi; 4) Varshava Shartnomasi Tashkilotining tuzilishi.\n"
     "a) 1950; b) 1955; c) 1961; d) 1962.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('hisob', 10, "Ikkinchi jahon urushidagi G‘alaba 1945-yilda qo‘lga kiritilgan. 2026-yilda G‘alabaga necha yil to‘ladi?",
     ["81 yil", "80 yil", "71 yil", "91 yil"]),
    ('ortiqcha', 10, "Ortiqcha javobni toping: SSSR rahbarlari.",
     ["F. Ruzvelt", "I. Stalin", "N. Xrushchyov", "L. Brejnev"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekiston Respublikasi Davlat bayrog‘ida nechta yulduz tasvirlangan?",
     ["12 ta", "10 ta", "14 ta", "7 ta"]),
    ('tanlash', 11, "Markaziy Osiyo davlatlaridan Kaspiy dengiziga chiqish yo‘li bor davlatlarni tanlang.\n"
     "1) Qozog‘iston; 2) Turkmaniston; 3) O‘zbekiston; 4) Tojikiston.",
     ["1, 2", "1, 3", "2, 4", "3, 4"]),
    ('nuqta', 11, "Nuqtalar o‘rnini to‘ldiring.\n"
     "2001-yilda … A … shahrida Shanxay hamkorlik tashkiloti tuzildi; uning Mintaqaviy aksilterror tuzilmasi … B … da joylashgan.",
     ["A – Shanxay; B – Toshkent", "A – Pekin; B – Toshkent", "A – Shanxay; B – Moskva", "A – Olmaota; B – Bishkek"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: Turkiy davlatlar tashkilotining a’zo davlatlari.",
     ["Tojikiston", "Turkiya", "Qozog‘iston", "Ozarbayjon"]),
])

DAYS[16] = ('2026-12-30', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Ibtidoiy odamlar isinish, ovqat pishirish va yirtqich hayvonlardan himoyalanish uchun nimadan foydalanishni o‘rganishgan?",
     ["olovdan", "elektrdan", "bug‘ mashinasidan", "temir pechdan"]),
    ('tanlash', 5, "Qadimgi odamlarning ixtirolarini tanlang.\n"
     "1) kamon va o‘q; 2) sopol idish; 3) g‘ildirak; 4) bug‘ mashinasi.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('hisob', 5, "Alisher Navoiy 1441-yilda tug‘ilgan. 2026-yilda uning tavalludiga necha yil to‘ladi?",
     ["585 yil", "575 yil", "595 yil", "485 yil"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: ibtidoiy odamlarning mashg‘ulotlari.",
     ["kitob bosish", "ovchilik", "termachilik", "baliqchilik"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Rozetta toshidagi yozuvlar asosida Misr iyerogliflarini birinchi bo‘lib o‘qigan olim kim?",
     ["Fransua Shampolon", "Gerodot", "Genrix Shliman", "Vasiliy Bartold"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Gomerning … A … dostonida yunonlarning … B … shahri uchun olib borgan urushi tasvirlangan.",
     ["A – «Iliada»; B – Troya", "A – «Odisseya»; B – Sparta", "A – «Iliada»; B – Karfagen", "A – «Avesto»; B – Troya"]),
    ('tn', 6, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Aristotel Rimda Yuliy Sezarning ustozi bo‘lgan.\n"
     "2) Sokrat Afinada yashagan faylasuf bo‘lgan.\n"
     "3) Aflotun (Platon) Sokratning shogirdi bo‘lgan.",
     ["N, T, T", "T, T, T", "N, N, T", "N, T, N"]),
    ('moslash', 6, "Qadimgi yodgorliklarni ular joylashgan hududlar bilan moslashtiring.\n"
     "1) Afrosiyob; 2) Tuproqqal’a; 3) Dalvarzintepa; 4) Erqo‘rg‘on.\n"
     "a) Qashqadaryo; b) Xorazm; c) Samarqand; d) Surxondaryo.",
     ["1-c, 2-b, 3-d, 4-a", "1-b, 2-c, 3-d, 4-a", "1-c, 2-d, 3-b, 4-a", "1-c, 2-b, 3-a, 4-d"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Afrosiyobdagi devoriy suratlarda elchilarni qabul qilayotgani tasvirlangan VII asr Samarqand hukmdori kim?",
     ["Varxuman", "Devashtich", "G‘urak", "Tarxun"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Tohiriylar davlatining tashkil topishi; 2) Ismoil Somoniyning Amr ibn Laysni yengishi; "
     "3) Muqanna qo‘zg‘oloni; 4) Qoraxoniylarning Buxoroni egallashi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    ('sabab', 7, "Mo‘g‘ullar bosqini arafasida Xorazmshohlar davlati zaiflashuvining sabablaridan biri nima edi?",
     ["Muhammad Xorazmshoh bilan onasi Turkon xotun o‘rtasidagi kelishmovchilik va amirlarning tarqoqligi",
      "davlatning Amir Temur tomonidan bosib olingani", "arablarning shimoldan hujumi", "Xorazmshohning Xitoyga ko‘chib ketgani"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: mo‘g‘ul bosqinchilariga qarshi kurashgan qahramonlar.",
     ["Mahmud Yalavoch", "Temur Malik", "Jaloliddin Manguberdi", "Najmiddin Kubro"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1703-yilda Pyotr I asos solgan va keyinchalik Rossiya poytaxti bo‘lgan shahar qaysi?",
     ["Sankt-Peterburg", "Moskva", "Novgorod", "Kiyev"]),
    ('moslash', 8, "Hukmdorlarni ular mansub bo‘lgan sulolalar bilan moslashtiring.\n"
     "1) Abdullaxon II; 2) Imomqulixon; 3) Muhammad Rahimbiy; 4) Elbarsxon.\n"
     "a) Mang‘itlar; b) Arabshohiylar; c) Shayboniylar; d) Ashtarxoniylar.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('hisob', 8, "Pyotr I 1682-yildan 1725-yilgacha hukmronlik qilgan. Uning hukmronligi necha yil davom etgan?",
     ["43 yil", "33 yil", "53 yil", "41 yil"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Xristofor Kolumb Ispaniya qirolligi xizmatida bo‘lgan.\n"
     "2) Vasko da Gama Amerikani kashf etgan.\n"
     "3) Magellan ekspeditsiyasi dunyo bo‘ylab birinchi sayohatni amalga oshirgan.",
     ["T, N, T", "T, T, T", "N, N, T", "T, N, N"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1815-yilda Napoleon uzil-kesil mag‘lubiyatga uchragan jang qaysi?",
     ["Vaterloo jangi", "Borodino jangi", "Austerlis jangi", "Leypsig jangi"]),
    ('sabab', 9, "Yaponiyada Meyji islohotlari o‘tkazilishining asosiy sababi nima edi?",
     ["mamlakatni modernizatsiya qilib, G‘arb davlatlariga qaramlikdan saqlanish zarurati", "Xitoyning Yaponiyani bosib olishi",
      "Rossiyaning talabi", "syogunlarning Amerikaga ko‘chib ketishi"]),
    ('tanlash', 9, "XIX asr oxirida Rossiya imperiyasi tarkibidagi Turkiston o‘lkasi ma’muriy birliklarini tanlang.\n"
     "1) Sirdaryo viloyati; 2) Kaspiyorti viloyati; 3) Samarqand viloyati; 4) Buxoro amirligi.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1876-yilda Qo‘qon xonligi tugatilib, uning o‘rnida … A … viloyati tuzildi; uning birinchi harbiy gubernatori … B … bo‘ldi.",
     ["A – Farg‘ona; B – M. D. Skobelev", "A – Farg‘ona; B – K. P. fon Kaufman", "A – Sirdaryo; B – M. D. Skobelev", "A – Samarqand; B – M. G. Chernyayev"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: XIX asr Qo‘qon adabiy muhiti shoirlari.",
     ["Alisher Navoiy", "Muqimiy", "Furqat", "Zavqiy"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1939-yilda xalq hashari yo‘li bilan 45 kunda qazilgan yirik kanal qaysi?",
     ["Katta Farg‘ona kanali", "Qarshi magistral kanali", "Amu-Buxoro kanali", "Qoraqum kanali"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Qoraqalpog‘iston ASSRning O‘zSSR tarkibiga kiritilishi; 2) SSSRning tuzilishi; "
     "3) Tojikistonning ittifoqdosh respublikaga aylanishi; 4) O‘zSSRning tuzilishi.",
     ["2, 4, 3, 1", "4, 2, 3, 1", "2, 3, 4, 1", "2, 4, 1, 3"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Toshkentdagi kuchli zilzila 1986-yilda sodir bo‘lgan.\n"
     "2) Sharof Rashidov 1959–1983-yillarda O‘zbekiston Kompartiyasi MK birinchi kotibi bo‘lgan.\n"
     "3) «Paxta ishi» 1980-yillarda avj olgan.",
     ["N, T, T", "T, T, T", "N, N, T", "N, T, N"]),
    ('sabab', 10, "«Sovuq urush» boshlanishining asosiy sababi nima edi?",
     ["SSSR va AQSh boshchiligidagi bloklar o‘rtasidagi mafkuraviy va geosiyosiy raqobat", "Germaniyaning qayta qurollanishi",
      "Yaponiyaning AQShga hujumi", "Millatlar Ligasining tarqatib yuborilishi"]),
    ('ortiqcha', 10, "Ortiqcha javobni toping: Ikkinchi jahon urushidagi bosqinchi «o‘q» davlatlari.",
     ["Fransiya", "Germaniya", "Italiya", "Yaponiya"]),
    # ---- 11-sinf ----
    ('hisob', 11, "Toshkentda Amir Temur haykali 1993-yilda o‘rnatilgan. 2026-yilda o‘rnatilganiga necha yil to‘ladi?",
     ["33 yil", "23 yil", "35 yil", "31 yil"]),
    ('moslash', 11, "Muzey va tarixiy obidalarni ular joylashgan shaharlar bilan moslashtiring.\n"
     "1) Temuriylar tarixi davlat muzeyi; 2) Ichan qal’a; 3) I. Savitskiy nomidagi san’at muzeyi; 4) Ulug‘bek rasadxonasi muzeyi.\n"
     "a) Samarqand; b) Nukus; c) Toshkent; d) Xiva.",
     ["1-c, 2-d, 3-b, 4-a", "1-d, 2-c, 3-b, 4-a", "1-c, 2-b, 3-d, 4-a", "1-c, 2-d, 3-a, 4-b"]),
    ('tanlash', 11, "Tarixiy markazlari UNESCO Butunjahon merosi ro‘yxatiga kiritilgan O‘zbekiston shaharlarini tanlang.\n"
     "1) Xiva; 2) Buxoro; 3) Shahrisabz; 4) Navoiy.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('oddiy', 11, "Temuriylar tarixi davlat muzeyi Toshkentda qaysi yili ochilgan?",
     ["1996-yilda", "1991-yilda", "2001-yilda", "1993-yilda"]),
])

DAYS[17] = ('2026-12-31', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Quyidagilardan qaysi biri yozma tarixiy manbaga kiradi?",
     ["qo‘lyozma kitob", "sopol ko‘za", "tosh bolta", "suyak igna"]),
    ('nuqta', 5, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Qadimgi odamlar tosh qurollardan keyin … A … , so‘ngra esa … B … qurollardan foydalana boshlagan.",
     ["A – mis va bronza; B – temir", "A – temir; B – bronza", "A – oltin; B – temir", "A – temir; B – mis"]),
    ('hisob', 5, "Samarqand shahrining 2750 yillik yubileyi 2007-yilda nishonlangan. 2026-yilda shahar necha yoshda bo‘ladi?",
     ["2769 yil", "2759 yil", "2779 yil", "2766 yil"]),
    ('tanlash', 5, "Odamlar eng qadimda qo‘lga o‘rgatgan uy hayvonlarini tanlang.\n"
     "1) it; 2) qo‘y; 3) echki; 4) sher.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Rimda mil. avv. 509-yilda podsho hokimiyati ag‘darilgach o‘rnatilgan, senat va saylanadigan konsullar boshqargan davlat tuzumi qanday nomlanadi?",
     ["respublika", "monarxiya", "tiraniya", "imperiya"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Spartak qo‘zg‘oloni; 2) G‘arbiy Rim imperiyasining qulashi; 3) Rimda respublika o‘rnatilishi; 4) Iskandar Makedonskiyning vafoti.",
     ["3, 4, 1, 2", "4, 3, 1, 2", "3, 1, 4, 2", "3, 4, 2, 1"]),
    ('moslash', 6, "Qadimgi davlatlarni ularning hukmdorlari bilan moslashtiring.\n"
     "1) Ahamoniylar; 2) Makedoniya; 3) Bobil; 4) Qadimgi Misr.\n"
     "a) Xammurapi; b) Tutanxamon; c) Kir II; d) Filipp II.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a", "1-a, 2-d, 3-c, 4-b"]),
    ('ortiqcha', 6, "Ortiqcha javobni toping: Xitoyda kashf etilgan ixtirolar.",
     ["papirus", "qog‘oz", "kompas", "porox"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "«Buyuk ipak yo‘li» atamasini fanga birinchi bo‘lib kiritgan nemis olimi kim?",
     ["Ferdinand fon Rixtgofen", "Aleksandr fon Gumboldt", "Genrix Shliman", "Karl Ritter"]),
    ('tn', 7, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Islom dini VII asrda Arabiston yarimorolida vujudga kelgan.\n"
     "2) Abbosiylar xalifaligining poytaxti Bag‘dod shahri bo‘lgan.\n"
     "3) Arablar Movarounnahrni XII asrda bosib olgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('sabab', 7, "VIII asr boshida arablarning Movarounnahrni bosib olishiga imkon bergan sabablardan biri nima edi?",
     ["mahalliy hukmdorlarning tarqoqligi va o‘zaro nizolari", "o‘qotar qurollarning qo‘llanilgani",
      "mo‘g‘ullar bilan tuzilgan ittifoq", "Amir Temurning yordami"]),
    ('moslash', 7, "Temuriylar davri obidalarini ular joylashgan shaharlar bilan moslashtiring.\n"
     "1) Oqsaroy; 2) Go‘ri Amir; 3) Ahmad Yassaviy maqbarasi; 4) Musallo majmuasi.\n"
     "a) Turkiston; b) Hirot; c) Shahrisabz; d) Samarqand.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a", "1-c, 2-a, 3-d, 4-b"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1588-yilda Ispaniyaning «Yengilmas armada»sini tor-mor keltirgan davlat qaysi?",
     ["Angliya", "Fransiya", "Gollandiya", "Portugaliya"]),
    ('xron', 8, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Qo‘qon xonligining tashkil topishi; 2) Shayboniyxonning Movarounnahrni egallashi; "
     "3) Buxoroda mang‘itlar sulolasining hokimiyatga kelishi; 4) Ashtarxoniylar sulolasining hokimiyatga kelishi.",
     ["2, 4, 1, 3", "2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"]),
    ('tn', 8, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Nikolay Kopernik Yer Quyosh atrofida aylanadi degan ta’limotni ilgari surgan.\n"
     "2) Galileo Galiley teleskop yordamida osmon jismlarini kuzatgan.\n"
     "3) Isaak Nyuton bug‘ mashinasini ixtiro qilgan.",
     ["T, T, N", "T, T, T", "N, T, N", "T, N, N"]),
    ('ortiqcha', 8, "Ortiqcha javobni toping: Qo‘qon xonlari.",
     ["Abulfayzxon", "Olimxon", "Umarxon", "Xudoyorxon"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1867-yilda tuzilgan Turkiston general-gubernatorligining ma’muriy markazi qaysi shahar bo‘lgan?",
     ["Toshkent", "Samarqand", "Qo‘qon", "Buxoro"]),
    ('moslash', 9, "Ixtirochilarni ixtirolari bilan moslashtiring.\n"
     "1) Tomas Edison; 2) Aleksandr Bell; 3) Karl Bens; 4) Vilgelm Rentgen.\n"
     "a) telefon; b) X-nurlar; c) cho‘g‘lanma lampa; d) benzinli avtomobil.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-d, 2-a, 3-c, 4-b"]),
    ('hisob', 9, "Orenburg–Toshkent temir yo‘li 1906-yilda ishga tushirilgan. 2026-yilda bunga necha yil to‘ladi?",
     ["120 yil", "110 yil", "130 yil", "116 yil"]),
    ('nuqta', 9, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1857–1859-yillarda Hindistonda inglizlarga qarshi … A … qo‘zg‘oloni bo‘lib o‘tdi; undan so‘ng Hindiston bevosita … B … tojiga bo‘ysundirildi.",
     ["A – sipohiylar; B – Britaniya", "A – taypinlar; B – Britaniya", "A – sipohiylar; B – Fransiya", "A – boksyorlar; B – Portugaliya"]),
    ('sabab', 9, "XIX asrda Angliya va Rossiya o‘rtasidagi «Katta o‘yin» deb atalgan raqobatning asosiy sababi nima edi?",
     ["O‘rta Osiyo va unga tutash hududlarda ta’sir doirasi uchun kurash", "Amerikadagi mustamlakalar uchun kurash",
      "Afrikadagi oltin konlari uchun kurash", "Yevropada taxt vorisligi masalasi"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1924-yilda tuzilgan O‘zbekiston SSRning dastlabki poytaxti qaysi shahar bo‘lgan?",
     ["Samarqand", "Toshkent", "Buxoro", "Qo‘qon"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Toshkent zilzilasi; 2) Turkiston muxtoriyatining e’lon qilinishi; 3) Ikkinchi jahon urushining boshlanishi; 4) Milliy-hududiy chegaralash.",
     ["2, 4, 3, 1", "4, 2, 3, 1", "2, 3, 4, 1", "2, 4, 1, 3"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Stalingrad jangi 1942–1943-yillarda bo‘lgan.\n"
     "2) Yuriy Gagarin 1961-yilda koinotga uchgan birinchi inson bo‘lgan.\n"
     "3) Berlin devori 1989-yilda qurilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('ortiqcha', 10, "Ortiqcha javobni toping: Ikkinchi jahon urushida Gitlerga qarshi koalitsiyaning yetakchi davlatlari.",
     ["Italiya", "SSSR", "AQSH", "Buyuk Britaniya"]),
    ('tanlash', 10, "Sovet davrida O‘zbekistonda amalga oshirilgan siyosatni tanlang.\n"
     "1) qishloq xo‘jaligini jamoalashtirish; 2) paxta yakkahokimligi; 3) ommaviy qatag‘onlar; 4) usuli jadid maktablarining keng ochilishi.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "2022-yil sentabrida Shanxay hamkorlik tashkiloti (SHHT) davlat rahbarlari sammiti O‘zbekistonning qaysi shahrida o‘tgan?",
     ["Samarqand", "Toshkent", "Buxoro", "Xiva"]),
    ('moslash', 11, "Markaziy Osiyo davlatlarini ularning poytaxtlari bilan moslashtiring.\n"
     "1) Qozog‘iston; 2) Qirg‘iziston; 3) Tojikiston; 4) Turkmaniston.\n"
     "a) Dushanbe; b) Ashxobod; c) Astana; d) Bishkek.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('hisob', 11, "2007-yilda Toshkent «Islom madaniyati poytaxti» deb e’lon qilingan. 2026-yilda bunga necha yil to‘ladi?",
     ["19 yil", "17 yil", "21 yil", "29 yil"]),
    ('tanlash', 11, "YUNESKO Butunjahon merosi ro‘yxatiga tarixiy markazi kiritilgan O‘zbekiston shaharlarini tanlang.\n"
     "1) Xiva; 2) Buxoro; 3) Shahrisabz; 4) Nukus.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
])

DAYS[18] = ('2027-01-01', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Tarixiy voqealar yil sayin ketma-ket yozib borilgan asar nima deb ataladi?",
     ["yilnoma (solnoma)", "doston", "ertak", "maqol"]),
    ('nuqta', 5, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Milodiy yil hisobi … A … tug‘ilgan yildan, hijriy yil hisobi esa … B … ning Makkadan Madinaga ko‘chgan yilidan boshlanadi.",
     ["A – Iso Masih; B – Muhammad payg‘ambar", "A – Muhammad payg‘ambar; B – Iso Masih",
      "A – Iskandar Zulqarnayn; B – Muhammad payg‘ambar", "A – Iso Masih; B – Amir Temur"]),
    ('hisob', 5, "Mirzo Ulug‘bek 1394-yilda tug‘ilib, 1449-yilda vafot etgan. U necha yil umr ko‘rgan?",
     ["55 yil", "45 yil", "65 yil", "50 yil"]),
    ('ortiqcha', 5, "Ortiqcha javobni toping: moddiy tarixiy manbalar.",
     ["xalq qo‘shig‘i", "qadimgi tanga", "sopol idish", "tosh qurol"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Hozirgi «arab raqamlari» va o‘nlik sanoq tizimi dastlab qaysi qadimgi mamlakatda paydo bo‘lgan?",
     ["Hindistonda", "Misrda", "Yunonistonda", "Rimda"]),
    ('xron', 6, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Marafon jangi; 2) Troya urushi; 3) Iskandar Makedonskiyning Sharqqa yurishi boshlanishi; 4) Perikl davrida Afinaning gullab-yashnashi.",
     ["2, 1, 4, 3", "1, 2, 4, 3", "2, 4, 1, 3", "2, 1, 3, 4"]),
    ('tn', 6, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Buyuk Xitoy devori Shi Xuandi davrida birlashtirilib, kengaytirilgan.\n"
     "2) Buddaviylik dini Hindistonda vujudga kelgan.\n"
     "3) Konfutsiy Qadimgi Misrda yashagan faylasuf bo‘lgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('sabab', 6, "Qadimgi misrliklarning o‘liklarni mumiyolash odatining asosiy sababi nima edi?",
     ["o‘limdan keyingi hayotga ishonish", "kasalliklarning tarqalishini to‘xtatish",
      "qabr toshlariga yozuv bitish", "Nil daryosining toshqinlari"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "VIII asr o‘rtalaridan Samarqandda ishlab chiqarila boshlagan va butun Sharqda mashhur bo‘lgan mahsulot qaysi?",
     ["qog‘oz", "chinni", "shisha", "porox"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Karl Buyukning imperator deb e’lon qilinishi; 2) Vizantiya imperiyasining qulashi; "
     "3) Angliyada «Buyuk erkinliklar xartiyasi»ning qabul qilinishi; 4) Gastings jangi.",
     ["1, 4, 3, 2", "4, 1, 3, 2", "1, 3, 4, 2", "1, 4, 2, 3"]),
    ('moslash', 7, "Shaharlarni ularning qadimgi nomlari bilan moslashtiring.\n"
     "1) Samarqand; 2) Toshkent; 3) Xo‘jand; 4) Termiz.\n"
     "a) Aleksandriya Esxata; b) Tarmita; c) Maroqand; d) Choch.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('ortiqcha', 7, "Ortiqcha javobni toping: Muqaddas Rim imperiyasi imperatorlari.",
     ["Lyudovik XIV", "Otto I", "Fridrix Barbarossa", "Karl V"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1557-yilda Buxoro xonligi poytaxtini Samarqanddan Buxoroga ko‘chirgan shayboniy hukmdor kim?",
     ["Abdullaxon II", "Muhammad Shayboniyxon", "Ubaydullaxon", "Imomqulixon"]),
    ('moslash', 8, "Mualliflarni ularning asarlari bilan moslashtiring.\n"
     "1) Tomas Mor; 2) Nikkolo Makiavelli; 3) Migel de Servantes; 4) Uilyam Shekspir.\n"
     "a) «Hukmdor»; b) «Gamlet»; c) «Utopiya»; d) «Don Kixot».",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ('hisob', 8, "Abdullaxon II Buxoro xonligini 1583-yildan 1598-yilgacha boshqargan. Uning hukmronligi necha yil davom etgan?",
     ["15 yil", "25 yil", "13 yil", "18 yil"]),
    ('sabab', 8, "XVII asr o‘rtalarida Angliyada inqilob boshlanishining asosiy sabablaridan biri nima edi?",
     ["qirol Karl I ning parlamentni inobatga olmay, mutlaq hokimiyat yuritishga intilishi",
      "Angliyaning Ispaniya tomonidan bosib olinishi", "Amerikaning kashf etilishi", "Napoleonning Angliyaga hujumi"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1861–1865-yillardagi fuqarolar urushida AQShning Shimoliy shtatlariga rahbarlik qilgan va quldorlikni bekor qilgan prezident kim?",
     ["Avraam Linkoln", "Jorj Vashington", "Tomas Jefferson", "Franklin Ruzvelt"]),
    ('xron', 9, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Andijon qo‘zg‘oloni; 2) Orenburg–Toshkent temir yo‘lining ishga tushirilishi; "
     "3) Toshkentning Rossiya imperiyasi tomonidan bosib olinishi; 4) Turkiston general-gubernatorligining tuzilishi.",
     ["3, 4, 1, 2", "4, 3, 1, 2", "3, 1, 4, 2", "3, 4, 2, 1"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Italiya 1861-yilda yagona qirollik sifatida birlashgan.\n"
     "2) Germaniya imperiyasi 1871-yilda e’lon qilingan.\n"
     "3) Yaponiya XIX asrda Angliyaning mustamlakasiga aylangan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('ortiqcha', 9, "Ortiqcha javobni toping: Xiva xonlari.",
     ["Amir Muzaffar", "Olloqulixon", "Muhammad Rahimxon II (Feruz)", "Asfandiyorxon"]),
    ('moslash', 9, "Ma’rifatparvarlarni ularning asarlari bilan moslashtiring.\n"
     "1) Ahmad Donish; 2) Muqimiy; 3) Mahmudxo‘ja Behbudiy; 4) Abdulla Avloniy.\n"
     "a) «Padarkush»; b) «Turkiy guliston yoxud axloq»; c) «Navodir ul-vaqoe»; d) «Tanobchilar».",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a", "1-c, 2-a, 3-d, 4-b"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "Ikkinchi jahon urushi yillarida o‘zbek oilalari yetimlarni asrab olganini tasvirlagan «Sen yetim emassan» she’rining muallifi kim?",
     ["G‘afur G‘ulom", "Hamid Olimjon", "Oybek", "Abdulla Qahhor"]),
    ('moslash', 10, "Ikkinchi jahon urushi davridagi davlatlarni ularning rahbarlari bilan moslashtiring.\n"
     "1) Germaniya; 2) Italiya; 3) Buyuk Britaniya; 4) AQSH.\n"
     "a) Benito Mussolini; b) Franklin Ruzvelt; c) Adolf Gitler; d) Uinston Cherchill.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ('hisob', 10, "Toshkentda 1966-yil 26-aprelda kuchli zilzila sodir bo‘lgan. 2026-yilda bu fojiaga necha yil to‘ladi?",
     ["60 yil", "50 yil", "56 yil", "66 yil"]),
    ('sabab', 10, "Rossiyada 1917-yil fevral inqilobining sabablaridan biri nima edi?",
     ["Birinchi jahon urushi tufayli xo‘jalik vayronagarchiligi va ocharchilik", "Ikkinchi jahon urushining boshlanishi",
      "SSSRning parchalanishi", "Napoleonning Moskvaga yurishi"]),
    ('tanlash', 10, "Ikkinchi jahon urushi yillarida O‘zbekistonga ko‘chirib keltirilganlarni tanlang.\n"
     "1) sanoat korxonalari; 2) aholi va bolalar; 3) ilmiy va madaniy muassasalar; 4) Moskva Kremli.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "Toshkent shahrining 2200 yillik yubileyi qaysi yili keng nishonlangan?",
     ["2009-yilda", "2007-yilda", "2011-yilda", "1999-yilda"]),
    ('xron', 11, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) O‘zbekistonning BMTga a’zo bo‘lishi; 2) O‘zbekiston mustaqilligining e’lon qilinishi; "
     "3) Samarqandda SHHT sammitining o‘tkazilishi; 4) Shanxay hamkorlik tashkilotining tuzilishi.",
     ["2, 1, 4, 3", "1, 2, 4, 3", "2, 4, 1, 3", "2, 1, 3, 4"]),
    ('tn', 11, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) NATO 1949-yilda tuzilgan.\n"
     "2) SSSR 1991-yilda tarqalib ketgan.\n"
     "3) Yevropa Ittifoqining asosiy muassasalari Vena shahrida joylashgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('ortiqcha', 11, "Ortiqcha javobni toping: mustaqil O‘zbekistonda nishonlanadigan bayramlar.",
     ["Oktabr inqilobi kuni", "Mustaqillik kuni", "Konstitutsiya kuni", "Xotira va qadrlash kuni"]),
])

DAYS[19] = ('2027-01-02', [
    # ---- 5-sinf ----
    ('oddiy', 5, "Tosh davri odamlari yashagan Obirahmat g‘ori O‘zbekistonning qaysi viloyatida joylashgan?",
     ["Toshkent viloyatida", "Xorazm viloyatida", "Navoiy viloyatida", "Sirdaryo viloyatida"]),
    ('tanlash', 5, "Qadimgi odamlar ovda foydalangan qurollarni tanlang.\n"
     "1) nayza; 2) kamon va o‘q; 3) tosh bolta; 4) miltiq.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('hisob', 5, "Bir asr 100 yilga teng. XIV asr qaysi yillarni o‘z ichiga oladi?",
     ["1301–1400-yillar", "1401–1500-yillar", "1201–1300-yillar", "1300–1399-yillar"]),
    ('sabab', 5, "Qadimgi odamlar ko‘pincha daryo bo‘ylarida yashashni afzal ko‘rgan. Buning sababi nima?",
     ["suv, baliq va unumdor yerlarning mavjudligi", "daryolarda kemalar ko‘p bo‘lgani",
      "daryo bo‘yida qor yog‘magani", "daryolarda shaharlar qurilgani"]),
    # ---- 6-sinf ----
    ('oddiy', 6, "Qadimgi Yunonistonda «tibbiyotning otasi» deb atalgan hakim kim?",
     ["Gippokrat", "Gerodot", "Pifagor", "Arximed"]),
    ('moslash', 6, "Dinlarni ular vujudga kelgan mamlakatlar bilan moslashtiring.\n"
     "1) buddaviylik; 2) konfutsiylik; 3) zardushtiylik; 4) iudaizm.\n"
     "a) Falastin; b) Xitoy; c) Hindiston; d) O‘rta Osiyo va Eron.",
     ["1-c, 2-b, 3-d, 4-a", "1-b, 2-c, 3-d, 4-a", "1-c, 2-d, 3-b, 4-a", "1-c, 2-b, 3-a, 4-d"]),
    ('nuqta', 6, "Nuqtalar o‘rnini to‘ldiring.\n"
     "Zardushtiylikda ezgulik xudosi … A … , yovuzlik kuchlarining boshlig‘i esa … B … deb atalgan.",
     ["A – Axuramazda; B – Axriman", "A – Axriman; B – Axuramazda", "A – Mitra; B – Axuramazda", "A – Axuramazda; B – Osiris"]),
    ('ortiqcha', 6, "Ortiqcha javobni toping: qadimgi Xorazm yodgorliklari.",
     ["Afrosiyob", "Tuproqqal’a", "Jonbosqal’a", "Ayozqal’a"]),
    # ---- 7-sinf ----
    ('oddiy', 7, "Amir Temur qo‘shinlari 1398-yilgi Hindiston yurishida qaysi shaharni egallagan?",
     ["Dehli", "Bag‘dod", "Damashq", "Anqara"]),
    ('tn', 7, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Vizantiya imperiyasining poytaxti Konstantinopol bo‘lgan.\n"
     "2) Karl Buyuk franklar qiroli bo‘lgan.\n"
     "3) Salib yurishlari XX asrda bo‘lib o‘tgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('hisob', 7, "Mirzo Ulug‘bek Movarounnahrni 1409-yildan 1449-yilgacha boshqargan. U necha yil hukmronlik qilgan?",
     ["40 yil", "30 yil", "45 yil", "35 yil"]),
    ('xron', 7, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) Qoraxoniylar davlatining tashkil topishi; 2) Mo‘g‘ullar bosqini; 3) Amir Temurning hokimiyatga kelishi; 4) Arablar bosqini.",
     ["4, 1, 2, 3", "1, 4, 2, 3", "4, 2, 1, 3", "4, 1, 3, 2"]),
    # ---- 8-sinf ----
    ('oddiy', 8, "1613-yilda Rossiyada hokimiyatga kelgan va 1917-yilgacha hukmronlik qilgan sulola qaysi?",
     ["Romanovlar", "Ryurikovichlar", "Burbonlar", "Gabsburglar"]),
    ('tanlash', 8, "Buxoro xonligining shayboniy hukmdorlarini tanlang.\n"
     "1) Muhammad Shayboniyxon; 2) Ubaydullaxon; 3) Abdullaxon II; 4) Umarxon.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
    ('nuqta', 8, "Nuqtalar o‘rnini to‘ldiring.\n"
     "1600-yilda Angliyada … A … kompaniyasi tuzilib, u asta-sekin … B … ni o‘z nazoratiga ola boshladi.",
     ["A – Ost-Indiya; B – Hindiston", "A – Vest-Indiya; B – Xitoy", "A – Ost-Indiya; B – Amerika", "A – Gudzon; B – Hindiston"]),
    ('ortiqcha', 8, "Ortiqcha javobni toping: Buxoro xonligidagi ashtarxoniy hukmdorlar.",
     ["Muhammad Shayboniyxon", "Boqi Muhammad", "Imomqulixon", "Subhonqulixon"]),
    # ---- 9-sinf ----
    ('oddiy', 9, "1920-yilda hokimiyatdan ag‘darilgan Buxoro amirligining so‘nggi amiri kim?",
     ["Sayyid Olimxon", "Amir Muzaffar", "Amir Abdulahad", "Amir Nasrullo"]),
    ('moslash', 9, "Mamlakatlarni ularning XIX asrdagi birlashuvi va yangilanishiga rahbarlik qilgan arboblar bilan moslashtiring.\n"
     "1) Germaniya; 2) Italiya; 3) AQSH; 4) Yaponiya.\n"
     "a) Kamillo Kavur; b) imperator Mutsuxito; c) Otto fon Bismark; d) Avraam Linkoln.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ('tn', 9, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Xiva xonligi 1873-yilda Rossiya protektoratiga aylangan.\n"
     "2) Buxoro amirligi 1920-yilda tugatilgan.\n"
     "3) Qo‘qon xonligi 1900-yilda tugatilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    ('hisob', 9, "Napoleon Bonapart 1804-yilda imperator deb e’lon qilingan va 1815-yilda Vaterloo jangida yengilgan. Oradan necha yil o‘tgan?",
     ["11 yil", "9 yil", "13 yil", "15 yil"]),
    ('sabab', 9, "XIX asr oxiri – XX asr boshida Turkistonda jadidchilik harakati vujudga kelishining asosiy sababi nima edi?",
     ["jamiyatni qoloqlikdan chiqarish va zamonaviy ta’limga ehtiyoj", "Ikkinchi jahon urushining boshlanishi",
      "mo‘g‘ullar bosqini", "xonliklarning birlashib, yagona imperiya tuzishi"]),
    # ---- 10-sinf ----
    ('oddiy', 10, "1945-yil 9-avgustda AQSh ikkinchi atom bombasini tashlagan Yaponiya shahri qaysi?",
     ["Nagasaki", "Tokio", "Osaka", "Kioto"]),
    ('moslash', 10, "Jadidlarni ular chiqargan yoki tashkil etgan nashr va to‘garaklar bilan moslashtiring.\n"
     "1) Mahmudxo‘ja Behbudiy; 2) Munavvar qori Abdurashidxonov; 3) Abdulla Avloniy; 4) Abdurauf Fitrat.\n"
     "a) «Turon» teatr truppasi; b) «Munozara» asari; c) «Oyina» jurnali; d) «Xurshid» gazetasi.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ('xron', 10, "Voqealarni xronologik tartibda joylashtiring.\n"
     "1) BMTning tuzilishi; 2) Versal tinchlik shartnomasi; 3) Stalingrad jangi; 4) Germaniyaning Polshaga hujumi.",
     ["2, 4, 3, 1", "4, 2, 3, 1", "2, 3, 4, 1", "2, 4, 1, 3"]),
    ('ortiqcha', 10, "Ortiqcha javobni toping: sovet davrida O‘zbekistonda qurilgan inshootlar.",
     ["Registon maydonidagi madrasalar", "Katta Farg‘ona kanali", "Farhod GESi", "Toshkent metrosi"]),
    ('tn', 10, "Ma’lumotlarning to‘g‘ri (T) yoki noto‘g‘ri (N) ekanini aniqlang.\n"
     "1) Katta Farg‘ona kanali 1939-yilda xalq hashari bilan qurilgan.\n"
     "2) 1966-yilda Toshkentda kuchli zilzila sodir bo‘lgan.\n"
     "3) O‘zbekiston SSR 1950-yilda tuzilgan.",
     ["T, T, N", "T, T, T", "T, N, N", "N, T, N"]),
    # ---- 11-sinf ----
    ('oddiy', 11, "O‘zbekiston Respublikasi Davlat gerbining markazida tasvirlangan, baxt va erkinlik ramzi bo‘lgan afsonaviy qush qaysi?",
     ["Humo", "Semurg‘", "Burgut", "Lochin"]),
    ('sabab', 11, "Mustaqillikdan so‘ng O‘zbekistonda milliy valyuta – so‘m joriy etilishining asosiy sababi nima edi?",
     ["iqtisodiy mustaqillikni ta’minlash va o‘z pul tizimini yaratish", "SSSRning qayta tiklanishi",
      "Yevropa Ittifoqiga a’zo bo‘lish", "oltin zaxiralarining tugashi"]),
    ('hisob', 11, "Amir Temur 1336-yilda tug‘ilgan. Uning tavalludining 660 yilligi qaysi yili keng nishonlangan?",
     ["1996-yilda", "2006-yilda", "1986-yilda", "1991-yilda"]),
    ('tanlash', 11, "XXI asrdagi global muammolarni tanlang.\n"
     "1) iqlim o‘zgarishi; 2) xalqaro terrorizm; 3) pandemiyalar; 4) dinozavrlarning yo‘qolib ketishi.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 4", "1, 3, 4"]),
])
