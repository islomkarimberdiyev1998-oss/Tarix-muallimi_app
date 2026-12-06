from qlib import Topic, PLACES, REG
TOPICS = {}

# 24-mavzu. Falastin va Isroil
t = Topic('y11j24', 11124); TOPICS['y11j24'] = t
t.B("Falastinliklar kurashiga boshchilik qilish uchun qanday tashkilot tuzildi?", "Falastinni ozod qilish tashkiloti (FOQT)", "«Hamas»", "«Hizbulloh»", "«Likud»", "FOQT.")
t.B("FOQTga uzoq yillar kim boshchilik qildi?", "Yosir Arofat", "Mahmud Abbos", "Is’hoq Rabin", "Ariel Sharon", "Yosir Arofat.")
t.B("1991-yilda Yaqin Sharq bo‘yicha xalqaro konferensiya qayerda o‘tdi?", "Madridda", "Osloda", "Kemp Devidda", "Vashingtonda", "Madridda.")
t.B("Isroil va FOQT o‘rtasidagi muzokaralar qaysi poytaxtda davom ettirildi?", "Osloda", "Parijda", "Qohirada", "Ammanda", "Norvegiya poytaxti Osloda.")
t.B("Isroil va FOQT bir-birini tan olganini qachon e’lon qildi?", "1993-yilda", "1991-yilda", "1987-yilda", "2000-yilda", "1993-yilda.")
t.B("Birinchi Falastin intifadasi qachon boshlandi?", "1987-yilda", "1993-yilda", "2000-yilda", "1967-yilda", "1987-yilda.")
t.B("1994-yilda tashkil qilingan Falastin milliy ma’muriyatining siyosiy markazi qaysi shahar?", "Romalloh", "Quddus", "G‘azo", "Hevron", "Romalloh.")
t.B("1994-yilda Nobel tinchlik mukofotiga sazovor bo‘lgan Isroil bosh vaziri kim?", "Is’hoq Rabin", "Ehud Barak", "Ariel Sharon", "Binyamin Netanyaxu", "Is’hoq Rabin (Y. Arofat bilan).")
t.B("Is’hoq Rabin qachon o‘ldirildi?", "1995-yilda", "1994-yilda", "1996-yilda", "2000-yilda", "1995-yilda, mutaassib yahudiy tomonidan.")
t.B("1990-yillarda sobiq SSSRdan Isroilga necha kishi ko‘chib keldi?", "600 ming", "60 ming", "6 million", "100 ming", "600 ming kishi.")
t.B("2000-yilda Falastin muammosi bo‘yicha muzokaralar qaysi shaharda o‘tdi?", "Kemp Devidda", "Osloda", "Madridda", "Vashingtonda", "Kemp Devidda, Bill Klinton vositachiligida.")
t.B("Kemp Devid muzokaralarida asosiy kelishmovchilik nimada edi?", "Quddus shahrini bo‘lib olishda", "G‘azo sektorida", "Jo‘lon tepaliklarida", "Sinayda", "Quddus masalasi.")
t.B("2001-yilda Isroil bosh vaziri etib kim saylandi?", "Ariel Sharon", "Ehud Barak", "Is’hoq Rabin", "Binyamin Netanyaxu", "Ariel Sharon.")
t.B("2003-yilda Falastin muammosini hal qilish bo‘yicha qanday reja qabul qilindi?", "«Yo‘l xaritasi»", "«Oslo bitimi»", "«Kemp Devid kelishuvi»", "«Ikki davlat yechimi»", "«Yo‘l xaritasi».")
t.B("Arofatdan keyin Falastin avtonomiyasi raisi etib kim saylandi?", "Mahmud Abbos", "Is’hoq Rabin", "Ehud Barak", "Ariel Sharon", "Mahmud Abbos.")
t.B("Falastin qachon kuzatuvchi davlat maqomida BMT faoliyatida qatnashish huquqini oldi?", "2012-yilda", "2017-yilda", "1994-yilda", "2006-yilda", "2012-yilda.")
t.B("2017-yilga kelib Falastin davlatini nechaga yaqin davlat tan oldi?", "140 ga yaqin", "40 ga yaqin", "190 ga yaqin", "14 ta", "140 ga yaqin.")
t.B("2022-yil dekabr saylovida qaysi blok g‘alaba qozondi?", "«Likud»", "«Hamas»", "«Hizbulloh»", "FOQT", "«Likud»; bosh vazir — B. Netanyaxu.")
t.B("AQSH har yili Isroilga qancha beminnat yordam ko‘rsatadi?", "3 milliard dollar", "300 million dollar", "30 milliard dollar", "1 milliard dollar", "3 milliard dollar.")
t.B("Falastin xalqi milliy bayramini qaysi kuni nishonlaydi?", "15-noyabr", "13-iyun", "4-iyul", "2-dekabr", "15-noyabr — Falastin Davlati e’lon qilingan kun.")
t.B("O‘zbekiston maxsus charter reys orqali nechta falastinlik bola va ayolni olib keldi?", "100 nafar", "500 nafar", "1000 nafar", "50 nafar", "100 nafar.")
t.NAT("1987-yilda Birinchi Falastin intifadasi boshlandi.", "FOQT bilan Isroil o‘rtasida muzokaralar boshlanib, Osloda kelishuv imzolandi", "Isroil tarqatib yuborildi", "FOQT tarqatildi", "Falastin Isroilga qo‘shildi", "Oslo kelishuvi.")
t.NAT("Kemp Devid muzokaralari natijasiz yakunlandi.", "Isroil bosh vaziri Ehud Barak iste’foga chiqdi", "Falastin davlati tan olindi", "Quddus falastinliklarga berildi", "urush butunlay to‘xtadi", "Barak iste’fosi.")
t.NAT("2006-yilda G‘azoda «Hamas» g‘alaba qozonib, Isroilni tan olmadi.", "2006-yil yozida Isroil va «Hamas» o‘rtasida janglar boshlandi", "Hamas Isroil bilan ittifoq tuzdi", "Yo‘l xaritasi to‘liq amalga oshdi", "G‘azo Isroilga berildi", "Janglar.")
t.NAT("Falastinliklarga qilingan yon bosishlardan Isroil jamiyatining bir qismi norozi bo‘ldi.", "1995-yilda I. Rabin mutaassib yahudiy tomonidan o‘ldirildi", "Rabin Nobel mukofotidan voz kechdi", "Isroil FOQTga qo‘shildi", "Oslo bitimi bekor qilindi", "Rabin o‘ldirildi.")
t.TF("Falastinda aholining 90% dan ortig‘i savodli.", True, "To‘g‘ri.")
t.TF("G‘azo sektori Isroilning sharqiy qismida, Iordan daryosi bo‘yida joylashgan.", False, "Noto‘g‘ri: Isroilning g‘arbiy qismida, O‘rtayer dengizi bo‘yida.")
t.TF4([("1996-yil yanvarda Y. Arofat boshchiligida Falastin qonunchilik kengashi saylandi.", True), ("Netanyaxu 1996–1999 va 2009–2021-yillarda ham bosh vazir bo‘lgan.", True),
       ("Isroil xo‘jaligi postindustrial modelga moslashdi.", True), ("Hevron shahri Isroil nazoratida qoldirildi.", False)],
      "4-noto‘g‘ri: Hevron Falastin ma’muriyati ixtiyoriga o‘tdi.")
t.MUL([("Isroilda harbiy sanoat kompleksi elektronika va olmosga ishlov berishning rivojlanishiga olib keldi.", True),
       ("2025-yil iyundagi Isroil–Eron to‘qnashuvi «O‘n ikki kunlik urush» deb ataldi.", True),
       ("Falastin kurashini SSSR va arab davlatlari qo‘llab-quvvatlamagan.", False)],
      "III noto‘g‘ri: arab davlatlari va SSSR qo‘llab-quvvatlagan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Birinchi intifada", "Madrid konferensiyasi", "Falastin milliy ma’muriyati tuzildi", "Kemp Devid muzokaralari", "«Yo‘l xaritasi» qabul qilindi", "Falastin BMTda kuzatuvchi maqomini oldi"],
      "1987 → 1991 → 1994 → 2000 → 2003 → 2012.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Yosir Arofat", "Is’hoq Rabin", "Ehud Barak", "Mahmud Abbos"],
        ["Falastin milliy ma’muriyati rahbari (1994)", "1995-yilda o‘ldirilgan Isroil bosh vaziri", "Kemp Devid muzokaralaridan keyin iste’foga chiqqan", "BMT Bosh Assambleyasida so‘zlagan Falastin avtonomiyasi raisi", "«Likud» bloki yetakchisi"], 'abcd',
        "Arofat – 1994; Rabin – 1995; Barak – iste’fo; Abbos – BMTda nutq.")
t.VENN("Falastin", "Isroil",
       [("FOQT va Falastin milliy ma’muriyati", 1), ("siyosiy markazi Romalloh", 1),
        ("«Likud» bloki", 2), ("sobiq SSSRdan 600 ming immigrant", 2),
        ("Quddus shahriga da’vo qiladi", 3)],
       "Quddus masalasi ikki tomon o‘rtasidagi asosiy muammo.")
t.MAPN('levant', ['G‘azo', 'Amman', 'Bayrut', 'Damashq'], "1967-yilda Isroil bosib olgan, 2005-yilda isroilliklar chiqib ketgan O‘rtayer dengizi bo‘yidagi hudud xaritada qaysi raqamda?",
       "G‘azo sektori.")

# 25-mavzu. Lotin Amerikasi
t = Topic('y11j25', 11125); TOPICS['y11j25'] = t
t.B("Lotin Amerikasi qancha hududni egallaydi?", "20 million kv. km", "2 million kv. km", "50 million kv. km", "665 million kv. km", "20 million kv. km.")
t.B("Lotin Amerikasida nechta mustaqil davlat bor?", "33 ta", "20 ta", "43 ta", "16 ta", "33 ta.")
t.B("2025-yil boshida Lotin Amerikasi aholisi qanchadan oshdi?", "665 million", "1,5 milliard", "330 million", "1 milliard", "665 million kishidan.")
t.B("Neoliberal model qaysi rahbar davrida Chilida muvaffaqiyatli amalga oshirilgan?", "Augusto Pinochet", "Salvador Alyende", "Fidel Kastro", "Xuan Peron", "Augusto Pinochet.")
t.B("Mintaqada birinchi bo‘lib neoliberal islohotlar yo‘liga kirgan mamlakat qaysi?", "Meksika", "Argentina", "Braziliya", "Chili", "Meksika.")
t.B("Meksikada moliyaviy-iqtisodiy inqiroz qachon boshlandi?", "1994-yil dekabrda", "2001-yilda", "2008-yilda", "1959-yilda", "1994-yil dekabr.")
t.B("Meksika inqirozi natijasida nechta korxona xonavayron bo‘ldi?", "20 ming", "2 ming", "200 ming", "80 ming", "20 ming.")
t.B("2001-yilda jahon tarixidagi eng yirik defoltni qaysi mamlakat e’lon qildi?", "Argentina", "Meksika", "Braziliya", "Venesuela", "Argentina.")
t.B("Argentina defolti necha milliard dollarlik qarzni to‘lay olmaslikni anglatardi?", "80 milliard", "8 milliard", "800 milliard", "20 milliard", "80 milliard dollar.")
t.B("AQSHning mintaqadagi yetakchiligini tan olmaydigan model qanday nomlanadi?", "venesuelacha variant", "kolumbiyacha variant", "braziliyacha variant", "meksikacha variant", "Venesuelacha (jangovar) variant.")
t.B("AQSH bilan pragmatik hamkorlik tarafdori bo‘lgan model qaysi?", "braziliyacha variant", "venesuelacha variant", "kolumbiyacha variant", "kubacha variant", "Braziliyacha variant.")
t.B("Kubada qaysi yili inqilob bo‘lib, kommunistik rejim shakllangan?", "1959-yilda", "1994-yilda", "1917-yilda", "1973-yilda", "1959-yilda.")
t.B("Mintaqaning qaysi uch davlati G20 ga a’zo bo‘ldi?", "Braziliya, Meksika, Argentina", "Chili, Peru, Kolumbiya", "Kuba, Venesuela, Boliviya", "Braziliya, Chili, Urugvay", "Braziliya, Meksika va Argentina.")
t.B("Meksika qachon Shimoliy Amerika erkin savdo zonasiga kirdi?", "1994-yilda", "2008-yilda", "2001-yilda", "1959-yilda", "1994-yilda.")
t.B("Hozir Meksika eksportining necha foizi sanoat mahsulotlari?", "80%", "75%", "25%", "50%", "80%.")
t.B("Lotin Amerikasining qaysi davlati BRIKS a’zosi?", "Braziliya", "Argentina", "Meksika", "Chili", "Braziliya.")
t.B("2002, 2006 va 2022-yillarda Braziliya prezidenti etib kim saylandi?", "Luis Inasiu Lula da Silva", "Xaver Miley", "Nestor Kirshner", "Ugo Chaves", "Lula da Silva.")
t.B("2003-yilda Argentina prezidenti etib kim saylandi?", "Nestor Kirshner", "Kristina de Kirshner", "Xaver Miley", "Xuan Peron", "Nestor Kirshner.")
t.B("2003–2012-yillarda Argentina YIMining o‘rtacha o‘sish sur’ati qancha bo‘ldi?", "7,1%", "1,7%", "17%", "0,7%", "7,1%.")
t.B("2023-yilda Argentina prezidenti etib kim saylandi?", "Xaver Miley", "Kristina de Kirshner", "Nestor Kirshner", "Lula da Silva", "Xaver Miley.")
t.B("Kredit shartnomasi bo‘yicha majburiyatlarni bajarmaslik nima deyiladi?", "defolt", "populizm", "devalvatsiya", "diversifikatsiya", "Defolt (ingl. default).")
t.NAT("1994-yil dekabrda Meksikada moliyaviy inqiroz boshlandi.", "kapital ommaviy ravishda AQSHga ko‘chdi va peso keskin tushib ketdi", "peso qadri oshdi", "Meksikaga kapital oqib keldi", "Meksika NAFTAdan chiqdi", "Peso tushdi.")
t.NAT("2001-yilda Argentina defolt e’lon qildi.", "Lotin Amerikasidagi neoliberal eksperimentlarga nuqta qo‘yildi", "neoliberal islohotlar kuchaydi", "Argentina eng boy davlatga aylandi", "Argentina BRIKSga a’zo bo‘ldi", "Neoliberal eksperimentlar tugadi.")
t.NAT("Sotsialistik rejim barbod bo‘lib, Kuba tashqi yordamdan mahrum bo‘ldi.", "bu avvalo aholining ahvoliga salbiy ta’sir ko‘rsatdi", "Kuba aholisi boyib ketdi", "Kuba AQSH shtatiga aylandi", "Kubada sanksiyalar bekor qilindi", "Aholi ahvoli yomonlashdi.")
t.NAT("Aholining an’anaviy partiyalarga ishonchi so‘ndi.", "XXI asr boshida Braziliya, Peru, Venesuela, Ekvadorda hokimiyatga yangi, mustaqil nomzodlar keldi", "kommunistik partiyalar hokimiyatni egalladi", "diktaturalar tiklandi", "saylovlar bekor qilindi", "Mustaqil nomzodlar.")
t.TF("XXI asr boshida Lotin Amerikasi o‘z tarixida birinchi marta diktaturalarsiz rivojlanish yo‘liga kirdi.", True, "To‘g‘ri.")
t.TF("Xaver Miley Argentinaning BRIKSga a’zo bo‘lishini e’lon qildi.", False, "Noto‘g‘ri: u BRIKSga a’zo bo‘lmasligini e’lon qilib, AQSH bilan yaqinlashdi.")
t.TF4([("Meksikaga 1994–2010-yillarda kiritilgan chet el investitsiyalari to‘rt barobar o‘sdi.", True), ("Bu investitsiyalarning 75% i AQSH ulushiga to‘g‘ri keladi.", True),
       ("2024-yil martda Argentinada yillik inflyatsiya 100% dan oshdi.", True), ("Lotin Amerikasidagi partiyaviy tizim Yevropa standartlariga to‘liq mos keladi.", False)],
      "4-noto‘g‘ri: mos tushmaydi, dohiyparastlik va populizm xos.")
t.MUL([("Boliviya, Gvatemala, Peru, Meksika, Ekvadorda hindular aholining 25–50% ini tashkil qilgan.", True),
       ("Kolumbiyacha variant AQSH bilan do‘stona munosabatlar tarafdori.", True),
       ("XX asr oxirida Lotin Amerikasida kommunistik partiyalar mavqeyi kuchaydi.", False)],
      "III noto‘g‘ri: kommunistik partiyalar o‘z mavqeyini yo‘qotdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Kuba inqilobi", "Meksika moliyaviy inqirozi", "Argentina defolti", "Nestor Kirshner prezident bo‘ldi", "Kristina de Kirshner prezident bo‘ldi", "Xaver Miley prezident bo‘ldi"],
      "1959 → 1994 → 2001 → 2003 → 2007 → 2023.")
t.MATCH("Mamlakatlarni AQSH bilan munosabat modellari bilan moslashtiring.", ["Venesuela", "Kolumbiya", "Braziliya", "Meksika"],
        ["lotin amerikacha sotsializmga intiluvchi jangovar variant", "xavfsizlik manfaatlari asosida do‘stona munosabat (kolumbiyacha variant)", "pragmatik hamkorlik (braziliyacha variant)", "kolumbiyacha variantga kiruvchi, NAFTA a’zosi", "AQSH tarkibiga kirgan"], 'abcd',
        "Venesuela – jangovar; Kolumbiya – do‘stona; Braziliya – pragmatik; Meksika – kolumbiyacha variant.")
t.VENN("Braziliya", "Argentina",
       [("BRIKS a’zosi", 1), ("Lula da Silva prezidentligi", 1),
        ("2001-yildagi eng yirik defolt", 2), ("Kirshnerlar va Xaver Miley prezidentligi", 2),
        ("G20 a’zosi", 3)],
       "Ikkalasi G20 a’zosi.")
t.MAPN('latam', ['Buenos-Ayres', 'Mexiko', 'Karakas', 'Santyago'], "2001-yilda jahon tarixidagi eng yirik defoltni e’lon qilgan mamlakat poytaxti xaritada qaysi raqamda?",
       "Buenos-Ayres.")
