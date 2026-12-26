"""Olimpiada mashq variantlari – 11-sinf, faqat YANGI darsliklar asosida:
Jahon tarixi (XX asr oxiri – XXI asrning birinchi choragi) va O‘zbekiston tarixi (1991-yildan hozirgi kungacha).
Har savol: (matn, [TO‘G‘RI, xato, xato, xato]) – variantlar olimp.py da aralashtiriladi.
Ball: 1–10 – 1,3; 11–25 – 2,4; 26–40 – 3,4 (jami 100).
"""

V = []

# ===================== 11-sinf · Mashq varianti 1 =====================
V.append(('ol11v2', 11, '11-sinf · Mashq varianti 1 (yangi darslik)', [
    ("O‘zbekiston Respublikasining davlat mustaqilligi qachon e’lon qilingan?",
     ["1991-yil 31-avgustda", "1991-yil 1-sentabrda", "1991-yil 18-noyabrda", "1992-yil 8-dekabrda"]),
    ("O‘zbekiston Respublikasi Konstitutsiyasi qachon qabul qilingan?",
     ["1992-yil 8-dekabrda", "1991-yil 31-avgustda", "1992-yil 2-iyulda", "1994-yil 1-iyulda"]),
    ("O‘zbekiston qachon Birlashgan Millatlar Tashkilotiga a’zo bo‘lgan?",
     ["1992-yil 2-martda", "1991-yil 21-dekabrda", "1993-yil 29-oktabrda", "1995-yil 12-dekabrda"]),
    ("O‘zbekiston Respublikasi Davlat bayrog‘i qaysi yili qabul qilingan?",
     ["1991-yilda", "1992-yilda", "1993-yilda", "1990-yilda"]),
    ("O‘zbekiston Respublikasi Davlat madhiyasi so‘zlarining muallifi kim?",
     ["Abdulla Oripov", "Erkin Vohidov", "Muhammad Yusuf", "Mutal Burhonov"]),
    ("Mustaqil Davlatlar Hamdo‘stligi (MDH) qaysi yili tuzilgan?",
     ["1991-yilda", "1992-yilda", "1993-yilda", "1989-yilda"]),
    ("Germaniya qaysi yili qayta birlashgan?",
     ["1990-yilda", "1989-yilda", "1991-yilda", "1993-yilda"]),
    ("AQSHda 2001-yil 11-sentabrda qaysi shaharda terrorchilik hujumi natijasida «egizak minoralar» qulagan?",
     ["Nyu-Yorkda", "Vashingtonda", "Chikagoda", "Bostonda"]),
    ("2016-yil dekabrda O‘zbekiston Respublikasi Prezidenti etib saylangan shaxs kim?",
     ["Shavkat Mirziyoyev", "Islom Karimov", "Nigmatilla Yo‘ldoshev", "Abdulla Aripov"]),
    ("2020-yil 31-yanvarda Yevropa Ittifoqi tarkibidan chiqqan davlat qaysi?",
     ["Buyuk Britaniya", "Gretsiya", "Norvegiya", "Shveytsariya"]),
    # ---- 11–25: 2,4 ball ----
    ("O‘zbekiston Respublikasi Qurolli Kuchlari qachon tashkil etilgan?",
     ["1992-yil 14-yanvarda", "1991-yil 31-avgustda", "1993-yil 23-fevralda", "1992-yil 9-mayda"]),
    ("Milliy valyuta – so‘m qachon muomalaga kiritilgan?",
     ["1994-yil 1-iyulda", "1993-yil 15-noyabrda", "1992-yil 8-dekabrda", "1995-yil 1-yanvarda"]),
    ("2017–2021-yillarda O‘zbekiston Respublikasini rivojlantirishning nechta ustuvor yo‘nalishi bo‘yicha Harakatlar strategiyasi qabul qilingan?",
     ["5 ta", "7 ta", "3 ta", "10 ta"]),
    ("2022–2026-yillarga mo‘ljallangan Yangi O‘zbekistonning taraqqiyot strategiyasi nechta ustuvor yo‘nalishdan iborat?",
     ["7 ta", "5 ta", "4 ta", "100 ta"]),
    ("Oliy Majlisning ikki palatali tizimga o‘tishi qaysi yildagi referendumda ma’qullangan?",
     ["2002-yilda", "1995-yilda", "2005-yilda", "2023-yilda"]),
    ("Shanxay hamkorlik tashkilotiga O‘zbekiston qaysi yili a’zo bo‘lgan?",
     ["2001-yilda", "1996-yilda", "2005-yilda", "2017-yilda"]),
    ("Turkiy kengashga (hozirgi Turkiy davlatlar tashkilotiga) O‘zbekiston qaysi yili a’zo bo‘lgan?",
     ["2019-yilda", "2009-yilda", "2021-yilda", "2014-yilda"]),
    ("Yangi tahrirdagi O‘zbekiston Respublikasi Konstitutsiyasi qaysi yili umumxalq referendumida qabul qilingan?",
     ["2023-yilda", "2021-yilda", "2019-yilda", "2024-yilda"]),
    ("Yevropa Ittifoqini tashkil etish haqidagi shartnoma 1992-yilda qaysi shaharda imzolangan?",
     ["Maastrixtda", "Rimda", "Lissabonda", "Bryusselda"]),
    ("1997-yilda Buyuk Britaniya tomonidan Xitoyga qaytarilgan hudud qaysi?",
     ["Gonkong", "Makao", "Tayvan", "Singapur"]),
    ("Janubiy Afrika Respublikasining birinchi qora tanli prezidenti kim bo‘lgan?",
     ["Nelson Mandela", "Kofi Annan", "Patris Lumumba", "Desmond Tutu"]),
    ("Rossiya Federatsiyasining birinchi prezidenti kim bo‘lgan?",
     ["Boris Yelsin", "Mixail Gorbachyov", "Vladimir Putin", "Dmitriy Medvedev"]),
    ("2010–2011-yillarda arab mamlakatlarida boshlangan norozilik to‘lqini qanday nom bilan atalgan?",
     ["«Arab bahori»", "«Rangli inqiloblar»", "«Bag‘dod shartnomasi»", "«Sahrodagi bo‘ron»"]),
    ("2003-yilda Gruziyada sodir bo‘lgan siyosiy o‘zgarishlar qanday nom bilan mashhur?",
     ["«Atirgullar inqilobi»", "«Lola inqilobi»", "«To‘q sariq inqilob»", "«Baxmal inqilob»"]),
    ("Isroil va Falastin ozodlik tashkiloti o‘rtasidagi Oslo kelishuvlari qaysi yili imzolangan?",
     ["1993-yilda", "1978-yilda", "1948-yilda", "2005-yilda"]),
    # ---- 26–40: 3,4 ball ----
    ("Davlat ramzlarini ular qabul qilingan sanalar bilan moslashtiring.\n"
     "1. Davlat bayrog‘i; 2. Davlat gerbi; 3. Davlat madhiyasi.\n"
     "a) 1991-yil 18-noyabr; b) 1992-yil 2-iyul; c) 1992-yil 10-dekabr; d) 1994-yil 1-iyul.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. O‘zbekistonning BMTga a’zo bo‘lishi;\n2. Konstitutsiyaning qabul qilinishi;\n"
     "3. Mustaqillik e’lon qilinishi;\n4. Milliy valyuta – so‘mning muomalaga kiritilishi.",
     ["3, 1, 2, 4", "3, 2, 1, 4", "1, 3, 2, 4", "3, 1, 4, 2"]),
    ("Harakatlar strategiyasining (2017–2021) ustuvor yo‘nalishlariga oid to‘g‘ri javoblarni aniqlang.\n"
     "1. Davlat va jamiyat qurilishi tizimini takomillashtirish;\n"
     "2. Qonun ustuvorligini ta’minlash va sud-huquq tizimini isloh qilish;\n"
     "3. Iqtisodiyotni rivojlantirish va liberallashtirish;\n"
     "4. Kosmik dasturni amalga oshirish;\n"
     "5. Xavfsizlik, millatlararo totuvlik va diniy bag‘rikenglik, chuqur o‘ylangan tashqi siyosat.",
     ["1, 2, 3, 5", "1, 2, 4", "2, 3, 4, 5", "1, 3, 4"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) 1949-yilda tuzilgan;\n"
     "b) 2001-yilda hozirgi nomi bilan tashkil topgan;\n"
     "c) shtab-kvartirasi Bryusselda joylashgan;\n"
     "d) O‘zbekiston uning to‘la huquqli a’zosi;\n"
     "e) xalqaro tashkilot hisoblanadi.",
     ["I-a,c; II-b,d; III-e", "I-a,d; II-b,c; III-e", "I-a,c; II-d,e; III-b", "I-c,e; II-b,d; III-a"],
     ('venn', 'NATO', 'ShHT')),
    ("Shaharlarni ularning yubileylari nishonlangan yillar bilan moslashtiring.\n"
     "1. Buxoro va Xiva – 2500 yillik; 2. Termiz – 2500 yillik; 3. Samarqand – 2750 yillik; 4. Toshkent – 2200 yillik.\n"
     "a) 1997-yil; b) 2002-yil; c) 2007-yil; d) 2009-yil.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ("Davlatlarni ularda sodir bo‘lgan «rangli inqiloblar» bilan moslashtiring.\n"
     "1. Gruziya (2003); 2. Ukraina (2004); 3. Qirg‘iziston (2005).\n"
     "a) «Atirgullar inqilobi»; b) «To‘q sariq inqilob»; c) «Lola inqilobi»; d) «Baxmal inqilob».",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-d, 2-b, 3-c"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. 1991-yil 29-dekabrda O‘zbekistonda Prezident saylovi va mustaqillik bo‘yicha referendum o‘tkazilgan.\n"
     "2. O‘zbekiston Respublikasining birinchi Prezidenti Islom Karimov bo‘lgan.\n"
     "3. 1995-yilda O‘zbekiston BMT tomonidan doimiy betaraf davlat sifatida tan olingan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Markaziy Osiyo davlatlariga oid to‘g‘ri ma’lumotni toping.",
     ["1995-yilda Turkmaniston BMT tomonidan doimiy betaraf davlat sifatida tan olingan",
      "1997-yilda Qirg‘iziston poytaxti O‘shga ko‘chirilgan",
      "1991-yilda Tojikiston MDHga a’zo bo‘lmagan yagona Markaziy Osiyo davlati bo‘lgan",
      "2005-yilda Qozog‘istonda «Lola inqilobi» sodir bo‘lgan"]),
    ("XX asr oxiri – XXI asr boshidagi voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Brexit – Buyuk Britaniyaning YeIdan chiqishi;\n2. Yevro naqd pullarining muomalaga kiritilishi;\n"
     "3. Berlin devorining qulashi;\n4. «Arab bahori»ning boshlanishi.",
     ["3, 2, 4, 1", "3, 4, 2, 1", "2, 3, 4, 1", "3, 2, 1, 4"]),
    ("O‘zbekistondagi islohotlarga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. 2017-yil sentabrda milliy valyutaning erkin konvertatsiyasi joriy etilgan;\n"
     "2. Oliy Majlis 2005-yildan ikki palatali parlament sifatida ish boshlagan;\n"
     "3. 2017-yil «Xalq bilan muloqot va inson manfaatlari yili» deb e’lon qilingan;\n"
     "4. 2023-yilgi Konstitutsiyada O‘zbekiston «ijtimoiy davlat» ekani belgilangan;\n"
     "5. Milliy valyuta so‘m 1991-yilda muomalaga kiritilgan.",
     ["1, 2, 3, 4", "1, 2, 5", "2, 3, 5", "1, 4, 5"]),
    ("Davlat rahbarlarini ular boshqargan mamlakatlar bilan moslashtiring.\n"
     "1. Rajab Toyyib Erdo‘g‘an; 2. Angela Merkel; 3. Barak Obama; 4. Si Szinpin.\n"
     "a) Turkiya; b) Germaniya; c) AQSH; d) Xitoy.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-c, 2-b, 3-a, 4-d"]),
    ("«Mamlakat – yil – voqea» mos berilgan javobni toping.",
     ["Chexoslovakiya – 1993 – Chexiya va Slovakiyaga bo‘lindi",
      "Germaniya – 1995 – GFR va GDR birlashdi",
      "Xitoy – 1990 – Makao Portugaliyadan qaytarib olindi",
      "SSSR – 1985 – Belovej kelishuvi imzolandi"]),
    ("O‘zbekiston tashqi siyosatiga oid voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. ShHTga a’zo bo‘lish;\n2. Turkiy kengashga a’zo bo‘lish;\n3. BMTga a’zo bo‘lish;\n4. MDHga a’zo bo‘lish.",
     ["4, 3, 1, 2", "3, 4, 1, 2", "4, 1, 3, 2", "4, 3, 2, 1"]),
    ("Yaqin Sharqqa oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. 1991-yilda «Sahrodagi bo‘ron» operatsiyasi natijasida Quvayt ozod qilingan;\n"
     "2. 2003-yilda AQSH va ittifoqchilari Iroqqa qo‘shin kiritgan;\n"
     "3. 1993-yilda Oslo kelishuvlari imzolangan;\n"
     "4. 1979-yilda Iroqda islom inqilobi sodir bo‘lgan;\n"
     "5. Suriyada 1990-yilda «Arab bahori» boshlangan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    ("Xaritada yulduzcha bilan belgilangan shahar tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["2022-yil sentabrda bu shaharda ShHT davlat rahbarlari kengashining sammiti bo‘lib o‘tgan",
      "1997-yilda bu shahar mustaqil davlat poytaxtiga aylantirilgan",
      "2002-yilda bu shaharning 2500 yillik yubileyi nishonlangan",
      "1991-yil dekabrda bu yerda MDHni tuzish haqidagi bayonnoma imzolangan"],
     ('map', 'casia', 66.96, 39.65)),
]))

# ===================== 11-sinf · Mashq varianti 2 =====================
V.append(('ol11v3', 11, '11-sinf · Mashq varianti 2 (yangi darslik)', [
    ("O‘zbekiston Respublikasi Davlat gerbi qachon qabul qilingan?",
     ["1992-yil 2-iyulda", "1991-yil 18-noyabrda", "1992-yil 10-dekabrda", "1993-yil 1-sentabrda"]),
    ("O‘zbekistonda Mustaqillik kuni qaysi sanada nishonlanadi?",
     ["1-sentabrda", "31-avgustda", "8-dekabrda", "21-martda"]),
    ("Yangi tahrirdagi Konstitutsiya bo‘yicha umumxalq referendumi qachon bo‘lib o‘tgan?",
     ["2023-yil 30-aprelda", "2022-yil 8-dekabrda", "2023-yil 1-sentabrda", "2021-yil 24-oktabrda"]),
    ("O‘zbekiston Respublikasining birinchi Prezidenti kim bo‘lgan?",
     ["Islom Karimov", "Shavkat Mirziyoyev", "Shukrullo Mirsaidov", "Rafiq Nishonov"]),
    ("Varshava Shartnomasi Tashkiloti qaysi yili tarqatib yuborilgan?",
     ["1991-yilda", "1989-yilda", "1993-yilda", "1999-yilda"]),
    ("Yevropa Ittifoqining yagona valyutasi qanday nomlanadi?",
     ["yevro", "ekyu", "dollar", "frank"]),
    ("2000-yilda Rossiya Federatsiyasi prezidenti etib saylangan shaxs kim?",
     ["Vladimir Putin", "Boris Yelsin", "Dmitriy Medvedev", "Yevgeniy Primakov"]),
    ("AQSHning birinchi afroamerikalik prezidenti kim?",
     ["Barak Obama", "Jorj Bush", "Bill Klinton", "Donald Tramp"]),
    ("2020-yilda butun dunyoni qamrab olgan pandemiya qanday kasallik bilan bog‘liq?",
     ["koronavirus (COVID-19)", "vabo", "ispan grippi", "chechak"]),
    ("Qozog‘iston poytaxti 1997-yilda Olmaotadan qaysi shaharga ko‘chirilgan?",
     ["Astana (o‘sha paytdagi Akmola)", "Shimkent", "Qarag‘anda", "Aqto‘be"]),
    # ---- 11–25: 2,4 ball ----
    ("1993-yil 15-noyabrda O‘zbekistonda muomalaga kiritilgan vaqtinchalik pul birligi qanday nomlangan?",
     ["so‘m-kupon", "rubl", "tanga", "manat"]),
    ("O‘zbekiston Respublikasi Konstitutsiyaviy sudi qaysi yili tashkil etilgan?",
     ["1995-yilda", "1991-yilda", "2002-yilda", "2017-yilda"]),
    ("2016–2017-yillarda tashkil etilgan, fuqarolar Prezidentga murojaat yo‘llaydigan tizim qanday nomlanadi?",
     ["Virtual qabulxona va Xalq qabulxonalari", "Oliy Majlis Senati", "Ombudsman instituti", "Mahalla instituti"]),
    ("Toshkentda tashkil etilgan Imom Buxoriy, Imom Termiziy kabi allomalar merosini o‘rganuvchi markaz qaysi?",
     ["O‘zbekistondagi Islom sivilizatsiyasi markazi", "Temuriylar tarixi davlat muzeyi",
      "Fanlar akademiyasi Sharqshunoslik instituti", "Xalqaro Karvonsaroy markazi"]),
    ("O‘zbekistonda 1996-yilda tashkil etilgan Temuriylar tarixi davlat muzeyi kimning tavalludining 660 yilligiga bag‘ishlangan?",
     ["Amir Temur", "Mirzo Ulug‘bek", "Alisher Navoiy", "Zahiriddin Muhammad Bobur"]),
    ("2024-yilgi Parij Olimpiada o‘yinlarida O‘zbekiston terma jamoasi nechta oltin medal qo‘lga kiritgan?",
     ["8 ta", "5 ta", "3 ta", "10 ta"]),
    ("Shanxay hamkorlik tashkilotining Mintaqaviy aksilterror tuzilmasi (MATT) ijroiya qo‘mitasi qaysi shaharda joylashgan?",
     ["Toshkentda", "Pekinda", "Moskvada", "Ostonada"]),
    ("Markaziy Osiyo davlatlari rahbarlarining maslahat uchrashuvlari 2018-yildan qayerda boshlangan?",
     ["Ostonada (Astanada)", "Toshkentda", "Bishkekda", "Ashxobodda"]),
    ("Yevropa Ittifoqida yevro naqd pullari qaysi yildan muomalaga kiritilgan?",
     ["2002-yildan", "1992-yildan", "1999-yildan", "2008-yildan"]),
    ("1992-yilda Yugoslaviyadan ajralib chiqqan va 1992–1995-yillarda urush bo‘lgan respublika qaysi?",
     ["Bosniya va Gersegovina", "Sloveniya", "Chernogoriya", "Makedoniya"]),
    ("Xitoyda «bir mamlakat – ikki tizim» tamoyilini ilgari surgan islohotchi rahbar kim?",
     ["Den Syaoping", "Mao Szedun", "Si Szinpin", "Chjou Enlay"]),
    ("Hindiston va Pokiston qaysi yili yadro quroli sinovlarini o‘tkazgan?",
     ["1998-yilda", "1985-yilda", "1991-yilda", "2005-yilda"]),
    ("1991-yilda «Sahrodagi bo‘ron» operatsiyasi natijasida Iroq bosqinidan ozod qilingan davlat qaysi?",
     ["Quvayt", "Saudiya Arabistoni", "Qatar", "Bahrayn"]),
    ("Ozarbayjon 2020-yilgi «44 kunlik urush» natijasida qaysi hududdagi yerlarini qaytarib olgan?",
     ["Tog‘li Qorabog‘ va uning atrofi", "Abxaziya", "Janubiy Osetiya", "Naxichevan"]),
    ("Turkiyada 2023-yilda nishonlangan sana – Turkiya Respublikasi tashkil topganiga necha yil to‘lgani?",
     ["100 yil", "75 yil", "50 yil", "125 yil"]),
    # ---- 26–40: 3,4 ball ----
    ("O‘zbekistondagi yubiley tadbirlarini ular nishonlangan yillar bilan moslashtiring.\n"
     "1. Amir Temur tavalludining 660 yilligi; 2. «Alpomish» dostonining 1000 yilligi; 3. Imom al-Buxoriy tavalludining 1225 yilligi.\n"
     "a) 1996-yil; b) 1999-yil; c) 1998-yil; d) 2007-yil.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Harakatlar strategiyasining qabul qilinishi;\n2. Oliy Majlisning ikki palatali tizimga o‘tishi;\n"
     "3. Yangi tahrirdagi Konstitutsiyaning qabul qilinishi;\n4. so‘mning muomalaga kiritilishi.",
     ["4, 2, 1, 3", "2, 4, 1, 3", "4, 1, 2, 3", "4, 2, 3, 1"]),
    ("Taraqqiyot strategiyasiga (2022–2026) oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. 7 ta ustuvor yo‘nalish va 100 ta maqsaddan iborat;\n"
     "2. Inson qadrini yuksaltirish asosiy g‘oyalardan biri hisoblanadi;\n"
     "3. 2017-yilda qabul qilingan;\n"
     "4. Harakatlar strategiyasining mantiqiy davomi hisoblanadi;\n"
     "5. 5 ta ustuvor yo‘nalishdan iborat.",
     ["1, 2, 4", "1, 3, 5", "2, 3, 5", "3, 4, 5"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) 1949-yilda tashkil topgan;\n"
     "b) Mustaqil Davlatlar Hamdo‘stligi tarkibidagi davlat;\n"
     "c) Den Syaoping islohotlari amalga oshirilgan;\n"
     "d) 1991-yilgacha SSSR tarkibida bo‘lgan;\n"
     "e) BMT Xavfsizlik Kengashining doimiy a’zosi.",
     ["I-a,c; II-b,d; III-e", "I-a,b; II-c,d; III-e", "I-a,c; II-d,e; III-b", "I-c,e; II-b,d; III-a"],
     ('venn', 'Xitoy', 'Rossiya')),
    ("Xalqaro tashkilotlarni ular tuzilgan yillar bilan moslashtiring.\n"
     "1. Yevropa Ittifoqi (Maastrixt shartnomasi); 2. Shanxay hamkorlik tashkiloti; 3. Mustaqil Davlatlar Hamdo‘stligi; 4. ASEAN.\n"
     "a) 1992-yil; b) 2001-yil; c) 1991-yil; d) 1967-yil.",
     ["1-a, 2-b, 3-c, 4-d", "1-c, 2-b, 3-a, 4-d", "1-a, 2-d, 3-c, 4-b", "1-a, 2-b, 3-d, 4-c"]),
    ("O‘zbekiston sportchilariga oid to‘g‘ri juftlikni toping.",
     ["Artur Taymazov – erkin kurash bo‘yicha Olimpiada chempioni",
      "Ruslan Chagayev – figurali uchish bo‘yicha jahon chempioni",
      "Oksana Chusovitina – shaxmat bo‘yicha jahon chempioni",
      "Rishod Sobirov – boks bo‘yicha Olimpiada chempioni"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. 1991-yil dekabrda Belovej kelishuvi Rossiya, Ukraina va Belarus rahbarlari tomonidan imzolangan.\n"
     "2. 1991-yil 21-dekabrda Olmaotada 11 ta davlat MDHga qo‘shilganini tasdiqlagan.\n"
     "3. O‘zbekiston MDHga a’zo bo‘lmagan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Sharqiy Yevropa mamlakatlaridagi o‘zgarishlarga oid to‘g‘ri ma’lumotni toping.",
     ["1989-yilda Chexoslovakiyada «baxmal inqilob» sodir bo‘lgan",
      "1989-yilda Polshada «To‘q sariq inqilob» sodir bo‘lgan",
      "1999-yilda GFR va GDR birlashgan",
      "1985-yilda Yugoslaviya parchalanib ketgan"]),
    ("Davlatlarni ularning poytaxtlari bilan moslashtiring.\n"
     "1. Qozog‘iston; 2. Qirg‘iziston; 3. Tojikiston; 4. Turkmaniston.\n"
     "a) Astana; b) Bishkek; c) Dushanbe; d) Ashxobod.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-c, 3-b, 4-d"]),
    ("Jahon tarixidagi voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Varshava Shartnomasi Tashkilotining tarqatilishi;\n2. AQSHdagi 11-sentabr terrorchilik hujumlari;\n"
     "3. COVID-19 pandemiyasining e’lon qilinishi;\n4. Gonkongning Xitoyga qaytarilishi.",
     ["1, 4, 2, 3", "4, 1, 2, 3", "1, 2, 4, 3", "1, 4, 3, 2"]),
    ("O‘zbekistonning qo‘shni davlatlar bilan munosabatlariga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. 2017-yildan keyin Markaziy Osiyo davlatlari bilan chegara masalalari faol hal etila boshlangan;\n"
     "2. Termiz – Hayraton – Mozori Sharif temir yo‘li O‘zbekiston tomonidan qurilgan;\n"
     "3. 2018-yilda Markaziy Osiyo rahbarlarining birinchi maslahat uchrashuvi o‘tkazilgan;\n"
     "4. O‘zbekiston Turkiy davlatlar tashkilotining asoschisi sifatida 2009-yilda unga a’zo bo‘lgan;\n"
     "5. O‘zbekiston ShHTning yagona asoschi bo‘lmagan a’zosi hisoblanadi.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    ("«Mamlakat – rahbar – ma’lumot» mos berilgan javobni toping.",
     ["Germaniya – Angela Merkel – 2005–2021-yillarda federal kansler bo‘lgan",
      "Buyuk Britaniya – Margaret Tetcher – Brexit referendumini o‘tkazgan",
      "Fransiya – Sharl de Goll – 2017-yilda prezident etib saylangan",
      "AQSH – Barak Obama – 2001-yilda prezident bo‘lgan"]),
    ("O‘zbekiston ijtimoiy-iqtisodiy hayotiga oid voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. so‘mning erkin konvertatsiyasi joriy etilishi;\n2. so‘m-kuponning muomalaga kiritilishi;\n"
     "3. Taraqqiyot strategiyasining qabul qilinishi;\n4. so‘mning muomalaga kiritilishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    ("Osiyo mamlakatlariga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. 1999-yilda Makao Xitoyga qaytarilgan;\n"
     "2. Janubiy Koreya «Osiyo yo‘lbarslari» qatoriga kiradi;\n"
     "3. 1998-yilda Hindiston va Pokiston yadro sinovlarini o‘tkazgan;\n"
     "4. Yaponiya 1991-yilda BMTga a’zo bo‘lgan;\n"
     "5. Afg‘onistonda 1992-yilda Tolibon harakati hokimiyatni egallagan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "2, 4, 5"]),
    ("Xaritada yulduzcha bilan belgilangan shahar tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["2002-yilda bu shaharning 2500 yillik yubileyi nishonlangan; bu yerdan Afg‘onistonga temir yo‘l o‘tadi",
      "2007-yilda bu shaharning 2750 yillik yubileyi nishonlangan",
      "2009-yilda bu shaharning 2200 yillik yubileyi nishonlangan",
      "2022-yilda bu yerda ShHT sammiti bo‘lib o‘tgan"],
     ('map', 'casia', 67.28, 37.22)),
]))
