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
