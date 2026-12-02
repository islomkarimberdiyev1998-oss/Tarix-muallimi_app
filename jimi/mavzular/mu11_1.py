from qlib import Topic
TOPICS = {}
UZ = 'uzb'

# 1-mavzu. O‘zbekiston Respublikasi mustaqilligining qo‘lga kiritilishi
t = Topic('e11u1', 11301); TOPICS['e11u1'] = t
t.B("O‘zbekiston SSRning Mustaqillik Deklaratsiyasi qachon qabul qilindi?", "1990-yil 20-iyunda", "1991-yil 31-avgustda", "1990-yil 24-martda", "1991-yil 1-sentabrda", "Oliy Kengashning II sessiyasida, 1990-yil 20-iyun.")
t.B("Sovet Ittifoqida davlat to‘ntarishi qachon sodir etildi?", "1991-yil 19–21-avgustda", "1991-yil 8-dekabrda", "1990-yil 20-iyunda", "1991-yil 31-avgustda", "1991-yil 19–21-avgust.")
t.B("1991-yil 21-avgustdagi qo‘shma majlisda qanday qaror qabul qilindi?", "SSSR GKChPning O‘zbekiston Konstitutsiyasi va qonunlariga zid hujjatlari O‘zbekistonda amal qilmaydi", "O‘zbekiston SSSR tarkibida qoladi", "Prezident iste’foga chiqadi", "Konstitutsiya qabul qilinadi", "GKChP hujjatlari amal qilmaydi.")
t.B("1991-yil 25-avgustdagi Prezident farmoni bilan qaysi idoralar respublika tasarrufiga olindi?", "Ichki ishlar vazirligi va Davlat xavfsizligi komiteti", "Mudofaa vazirligi va Bosh shtab", "Moliya vazirligi va Davlat banki", "Oliy sud va Prokuratura", "IIV va DXK.")
t.B("O‘zbekiston Kompartiyasi KPSS bilan har qanday aloqani to‘xtatishga qachon qaror qildi?", "1991-yil 28-avgustda", "1991-yil 25-avgustda", "1991-yil 31-avgustda", "1991-yil 1-sentabrda", "28-avgustdagi qo‘shma Plenum.")
t.B("O‘zbekiston Respublikasining davlat mustaqilligi qaysi kuni e’lon qilindi?", "1991-yil 31-avgustda", "1991-yil 1-sentabrda", "1990-yil 20-iyunda", "1992-yil 8-dekabrda", "Oliy Kengashning navbatdan tashqari VI sessiyasi, 31-avgust.")
t.B("«O‘zbekiston Respublikasining davlat mustaqilligi asoslari to‘g‘risida»gi qonun nechta moddadan iborat edi?", "17 ta", "128 ta", "158 ta", "26 ta", "17 moddadan iborat.")
t.B("O‘zbekiston Respublikasining Mustaqillik kuni qaysi sana deb belgilandi?", "1-sentabr", "31-avgust", "8-dekabr", "20-iyun", "1-sentabr.")
t.B("1991-yil 6-sentabrdagi Prezident farmoni bilan qanday vazirlik tuzildi?", "Mudofaa ishlari vazirligi", "Tashqi ishlar vazirligi", "Ichki ishlar vazirligi", "Favqulodda vaziyatlar vazirligi", "Mudofaa ishlari vazirligi.")
t.B("Konstitutsiya loyihasini tayyorlash bo‘yicha komissiya necha kishidan iborat edi?", "64 kishidan", "150 kishidan", "17 kishidan", "250 kishidan", "Islom Karimov boshchiligida 64 kishi.")
t.B("Konstitutsiya loyihasining dastlabki varianti nechta moddadan iborat edi?", "158 ta", "149 ta", "128 ta", "17 ta", "158 modda; ikkinchi varianti – 149 modda.")
t.B("Konstitutsiya loyihasining umumxalq muhokamasida qancha taklif va mulohazalar bildirildi?", "6 mingdan ortiq", "600 ga yaqin", "60 mingdan ortiq", "80 ga yaqin", "6 mingdan ortiq.")
t.B("O‘zbekiston Respublikasi Konstitutsiyasi qachon qabul qilindi?", "1992-yil 8-dekabrda", "1991-yil 31-avgustda", "1992-yil 10-dekabrda", "1991-yil 18-noyabrda", "XI sessiya, 1992-yil 8-dekabr.")
t.B("O‘zbekiston Respublikasi Konstitutsiyasi qanday tuzilgan?", "6 bo‘lim, 26 bob, 128 modda", "6 bo‘lim, 158 modda", "5 bo‘lim, 20 bob, 100 modda", "8 bo‘lim, 30 bob, 149 modda", "6 bo‘lim, 26 bob, 128 modda.")
t.B("«O‘zbekiston Respublikasining davlat bayrog‘i to‘g‘risida»gi qonun qachon qabul qilindi?", "1991-yil 18-noyabrda", "1992-yil 2-iyulda", "1992-yil 10-dekabrda", "1991-yil 15-fevralda", "VIII sessiya, 1991-yil 18-noyabr.")
t.B("Davlat gerbi to‘g‘risidagi qonun qachon qabul qilindi?", "1992-yil 2-iyulda", "1991-yil 18-noyabrda", "1992-yil 10-dekabrda", "1992-yil 8-dekabrda", "X sessiya, 1992-yil 2-iyul.")
t.B("O‘zbekiston Davlat madhiyasi matni va musiqasi mualliflari kimlar?", "Abdulla Oripov va Mutal Burhonov", "Erkin Vohidov va Mutal Burhonov", "Abdulla Oripov va Yunus Rajabiy", "G‘afur G‘ulom va To‘xtasin Jalilov", "Shoir Abdulla Oripov, bastakor Mutal Burhonov.")
t.NAT("1991-yil 19–21-avgustda Moskvada GKChP tuzilib, davlat to‘ntarishi sodir etildi.", "O‘zbekiston rahbariyati GKChP hujjatlari respublikada amal qilmasligini e’lon qildi", "O‘zbekiston GKChPni qo‘llab-quvvatladi", "O‘zbekiston SSSRda qolishga qaror qildi", "Konstitutsiya bekor qilindi", "GKChP hujjatlari rad etildi.")
t.NAT("Konstitutsiya loyihasining dastlabki varianti hali mukammal emas edi.", "1992-yil bahorida 149 moddadan iborat ikkinchi varianti ishlab chiqildi", "loyiha darhol qabul qilindi", "Konstitutsiya ishlab chiqish to‘xtatildi", "loyiha SSSR Konstitutsiyasi bilan almashtirildi", "Ikkinchi variant ishlab chiqildi.")
t.TF("Yangi Konstitutsiya tayyorlash g‘oyasi Islom Karimov tomonidan 1990-yil martida ilgari surilgan.", True, "To‘g‘ri.")
t.TF("Konstitutsiyaviy komissiya Konstitutsiya ustida yarim yil ishladi.", False, "Noto‘g‘ri: 2,5 yil ishladi.")
t.TF4([("1991-yil 5-sentabrda Toshkentdagi Lenin nomidagi maydon Mustaqillik maydoni deb nomlandi.", True),
       ("1991-yil 15-fevralda «O‘zbekistonning davlat ramzlari to‘g‘risida» qaror qabul qilindi.", True),
       ("Konstitutsiya qabul qilingan sessiyada deputatlar loyihaga 800 dan ortiq o‘zgartish kiritdi.", False),
       ("1991-yil 26-avgustda Oliy Kengash 31-avgustda sessiya chaqirishga qaror qildi.", True)],
      "3 – noto‘g‘ri: 80 ga yaqin o‘zgartirish, qo‘shimcha va aniqlik kiritildi.")
t.MUL([("Mustaqillik Deklaratsiyasi mustaqillik uchun kurashning yangi bosqichini boshlab berdi.", True),
       ("31-avgustda «O‘zbekiston Respublikasining Davlat mustaqilligi to‘g‘risidagi Oliy Kengash Bayonoti» qabul qilindi.", True),
       ("Davlat madhiyasi to‘g‘risidagi qonun 1991-yil 18-noyabrda qabul qilingan.", False)],
      "III noto‘g‘ri: madhiya to‘g‘risidagi qonun 1992-yil 10-dekabrda qabul qilingan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Mustaqillik Deklaratsiyasi qabul qilindi", "GKChP hujjatlari amal qilmasligi haqida qaror", "davlat mustaqilligi e’lon qilindi", "Davlat bayrog‘i to‘g‘risidagi qonun", "Davlat gerbi to‘g‘risidagi qonun", "Konstitutsiya qabul qilindi"],
      "1990-yil 20-iyun → 1991-yil 21-avgust → 1991-yil 31-avgust → 1991-yil 18-noyabr → 1992-yil 2-iyul → 1992-yil 8-dekabr.")
t.VENN("Mustaqillik Deklaratsiyasi", "Mustaqillik asoslari to‘g‘risidagi qonun",
       [("1990-yil 20-iyunda qabul qilingan", 1), ("O‘zbekiston SSR davrida qabul qilingan", 1),
        ("1991-yil 31-avgustda qabul qilingan", 2), ("17 moddadan iborat", 2),
        ("g‘oyalari Konstitutsiyada to‘la mujassamlashgan", 3)],
       "Deklaratsiya – 1990; qonun – 1991, 17 modda; ikkalasining g‘oyalari Konstitutsiyada.")
t.MAPN(UZ, ['Toshkent', 'Samarqand', 'Buxoro', 'Nukus'],
       "1991-yil 5-sentabrda Lenin nomidagi maydoni Mustaqillik maydoni deb nomlangan shahar xaritada qaysi raqamda?",
       "1 – Toshkent.", ask_idx=0)

# 2-mavzu. Milliy davlatchilikning shakllanishi va rivojlanishi
t = Topic('e11u2', 11302); TOPICS['e11u2'] = t
t.B("O‘zbekistonda prezidentlik instituti qachon vujudga keldi?", "1990-yil 24-martda", "1991-yil 29-dekabrda", "1990-yil 1-noyabrda", "1991-yil 18-noyabrda", "1990-yil 24-mart.")
t.B("«O‘zbekiston Respublikasi Prezidenti saylovi to‘g‘risida»gi qonun qachon qabul qilindi?", "1991-yil 18-noyabrda", "1990-yil 24-martda", "1991-yil 29-dekabrda", "1992-yil 4-yanvarda", "1991-yil 18-noyabr.")
t.B("1991-yil 29-dekabrdagi prezidentlik saylovida Islom Karimovning raqibi kim edi?", "«Erk» partiyasi vakili Saloy Madaminov (Muhammad Solih)", "Shukrullo Mirsaidov", "Abdulhoshim Mutalov", "O‘tkir Sultonov", "Saloy Madaminov.")
t.B("1991-yilgi saylovda Islom Karimov necha foiz ovoz oldi?", "86 foiz", "12,3 foiz", "88,1 foiz", "90,39 foiz", "86 foiz.")
t.B("2002-yil 27-yanvardagi referendumda prezidentlik vakolati qanday o‘zgartirildi?", "5 yildan 7 yilga uzaytirildi", "7 yildan 5 yilga qisqartirildi", "4 yildan 5 yilga uzaytirildi", "bekor qilindi", "5 yildan 7 yilga.")
t.B("2016-yil 4-dekabrdagi saylovda Shavkat Mirziyoyev necha foiz ovoz bilan prezident etib saylandi?", "88,61 %", "86 %", "90,39 %", "88,1 %", "88,61 %.")
t.B("1990–1994-yillarda O‘zbekiston parlamenti qanday nomlangan va necha deputatdan iborat edi?", "Oliy Kengash, 150 deputat", "Oliy Majlis, 250 deputat", "Senat, 100 senator", "Qonunchilik palatasi, 150 deputat", "Oliy Kengash, 150 deputat.")
t.B("Ikki palatali Oliy Majlis qachondan ish boshladi?", "2005-yildan", "1995-yildan", "2002-yildan", "1991-yildan", "2005-yildan.")
t.B("Senatga Qoraqalpog‘iston, viloyatlar va Toshkent shahridan necha nafardan senator saylanadi?", "6 nafardan", "16 nafardan", "10 nafardan", "4 nafardan", "6 nafardan, jami 84; 16 nafarini Prezident tayinlaydi.")
t.B("Vitse-prezident lavozimi qachon tugatilib, Bosh vazir lavozimi ta’sis etildi?", "1992-yil 4-yanvarda", "1990-yil 15-noyabrda", "1995-yil mayda", "2003-yilda", "1992-yil 4-yanvar.")
t.B("O‘zbekistonda vitse-prezident lavozimida kim faoliyat yuritgan?", "Shukrullo Mirsaidov", "Abdulhoshim Mutalov", "O‘tkir Sultonov", "Abdulla Aripov", "Shukrullo Mirsaidov (1990–1992).")
t.B("2003–2016-yillarda O‘zbekiston Bosh vaziri kim bo‘lgan?", "Shavkat Mirziyoyev", "O‘tkir Sultonov", "Abdulhoshim Mutalov", "Abdulla Aripov", "Shavkat Mirziyoyev.")
t.B("O‘zbekistonda o‘lim jazosi qachondan bekor qilindi?", "2008-yil 1-yanvardan", "2000-yil 1-yanvardan", "2017-yil 21-fevraldan", "1995-yildan", "2008-yil 1-yanvar.")
t.B("«Vatan himoyachilari kuni» qaysi sana?", "14-yanvar", "1-sentabr", "8-dekabr", "6-sentabr", "14-yanvar.")
t.B("Andijon, Namangan va Farg‘ona viloyatlari qaysi harbiy okrug tarkibiga kiradi?", "Sharqiy harbiy okrug", "Markaziy harbiy okrug", "Toshkent harbiy okrugi", "Janubi-g‘arbiy maxsus harbiy okrug", "Sharqiy harbiy okrug.")
t.B("Prezident huzurida Xavfsizlik kengashi qachon tuzildi?", "1995-yil mayda", "1992-yilda", "2018-yil 9-yanvarda", "1991-yil 6-sentabrda", "1995-yil may.")
t.NAT("Prezident Shavkat Mirziyoyevning 2017-yil 21-fevraldagi farmoni qabul qilindi.", "Oliy sud va Oliy xo‘jalik sudi birlashtirilib, yagona Oliy sud tashkil etildi", "o‘lim jazosi tiklandi", "Konstitutsiyaviy sud tugatildi", "harbiy sudlar tugatildi", "Yagona Oliy sud tashkil etildi.")
t.NAT("2002-yil 27-yanvarda referendum o‘tkazildi.", "uning asosida Oliy Majlis Qonunchilik palatasi va Senatdan iborat ikki palatali parlamentga aylandi", "parlament tarqatib yuborildi", "Oliy Kengash tiklandi", "prezidentlik lavozimi bekor qilindi", "Ikki palatali parlament.")
t.TF("Prezident mamlakat Qurolli Kuchlarining Oliy Bosh Qo‘mondoni hisoblanadi.", True, "To‘g‘ri: Konstitutsiyaning 93-moddasi.")
t.TF("1995–2004-yillarda Oliy Majlis ikki palatali bo‘lgan.", False, "Noto‘g‘ri: 250 deputatdan iborat bir palatali bo‘lgan.")
t.TF4([("2008-yildan fuqarolarni qamoqqa olishga sanksiya berish huquqi prokuraturadan sudlarga o‘tkazildi.", True),
       ("Sudyalikka birinchi marta besh yilga, ikkinchi marta o‘n yilga tayinlanadi.", True),
       ("2016-yil 14-dekabrdan Abdulla Aripov Bosh vazir etib tasdiqlandi.", True),
       ("Qurolli Kuchlarning jangovar holatga shayligi 5 soatdan 3 kunga uzaytirildi.", False)],
      "4 – noto‘g‘ri: shaylik 5 kundan 3 soatga yetkazildi.")
t.MUL([("O‘zbekistonda sud ishlari o‘zbek, qoraqalpoq yoki joydagi ko‘pchilik aholi tilida yuritiladi.", True),
       ("2018-yil 9-yanvarda «Mudofaa doktrinasi to‘g‘risida»gi qonun qabul qilindi.", True),
       ("O‘zbekistonda favqulodda sudlar tuzishga ruxsat beriladi.", False)],
      "III noto‘g‘ri: favqulodda sudlar tuzishga yo‘l qo‘yilmaydi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["prezidentlik instituti joriy etildi", "birinchi muqobil prezidentlik saylovi", "Xavfsizlik kengashi tuzildi", "prezidentlik vakolati 7 yilga uzaytirildi", "ikki palatali Oliy Majlis ish boshladi", "o‘lim jazosi bekor qilindi"],
      "1990 → 1991 → 1995 → 2002 → 2005 → 2008.")
t.VENN("Qonunchilik palatasi", "Senat",
       [("quyi palata", 1), ("150 deputatdan iborat", 1),
        ("yuqori palata", 2), ("16 nafar a’zosini Prezident tayinlaydi", 2),
        ("Oliy Majlis tarkibiga kiradi", 3)],
       "Qonunchilik palatasi – quyi, 150; Senat – yuqori, 100; ikkalasi Oliy Majlisda.")
t.MAPN(UZ, ['Nukus', 'Buxoro', 'Samarqand', 'Andijon'],
       "Sharqiy harbiy okrugga kiruvchi viloyat markazi xaritada qaysi raqamda?",
       "4 – Andijon; 1 – Nukus (Shimoli-g‘arbiy), 2 – Buxoro (Janubi-g‘arbiy), 3 – Samarqand (Markaziy).", ask_idx=3)

# 3-mavzu. Fuqarolik jamiyati g‘oyasining rivojlanish tarixi
t = Topic('e11u3', 11303); TOPICS['e11u3'] = t
t.B("«O‘zbekiston Respublikasining mahalliy hokimiyat idoralarini qayta tashkil etish to‘g‘risida»gi qonun qachon qabul qilindi?", "1992-yil 4-yanvarda", "1991-yil 18-noyabrda", "1999-yilda", "2004-yilda", "1992-yil 4-yanvar.")
t.B("1992-yilda ilk bor nechta viloyatda hokimlar tayinlandi?", "12 ta", "14 ta", "6 ta", "20 ta", "Toshkent shahri va 12 ta viloyatda.")
t.B("Konstitutsiyaning qaysi bobi «Mahalliy davlat hokimiyati asoslari» deb nomlangan?", "XXI bobi", "XX bobi", "XXVI bobi", "XII bobi", "XXI bob.")
t.B("Konstitutsiya mahalliy vakillik organlarining nechta bo‘g‘inli tizimini mustahkamladi?", "ikki bo‘g‘inli", "uch bo‘g‘inli", "to‘rt bo‘g‘inli", "bir bo‘g‘inli", "Quyi bo‘g‘in olib tashlandi.")
t.B("Hokimlarning vakolat muddati necha yil?", "besh yil", "ikki yarim yil", "yetti yil", "to‘rt yil", "Konstitutsiyaning 101-moddasi – besh yil.")
t.B("Viloyat va Toshkent shahar hokimini kim tayinlaydi?", "O‘zbekiston Respublikasi Prezidenti", "Bosh vazir", "Oliy Majlis", "viloyat Kengashi", "Prezident.")
t.B("Fuqarolar yig‘ini raisi (oqsoqoli) qancha muddatga saylanadi?", "ikki yarim yil", "besh yil", "bir yil", "yetti yil", "Konstitutsiyaning 105-moddasi.")
t.B("«Fuqarolarning o‘zini o‘zi boshqarish organlari to‘g‘risida»gi qonun qachon qabul qilindi?", "1999-yilda", "1992-yilda", "2004-yilda", "2017-yilda", "1999-yilda.")
t.B("O‘zbekiston Prezidenti bo‘lib saylanish uchun nomzod necha yoshdan kam bo‘lmasligi kerak?", "35 yosh", "25 yosh", "21 yosh", "18 yosh", "35 yosh.")
t.B("Markaziy saylov komissiyasi qachondan doimiy organ sifatida tashkil etildi?", "2014-yildan", "1998-yildan", "1991-yildan", "2008-yildan", "1998-yildan muvaqqat, 2014-yildan doimiy.")
t.B("Mustaqillik davrida tashkil topgan ilk siyosiy partiya qaysi?", "O‘zbekiston Xalq demokratik partiyasi", "O‘zLiDeP", "«Adolat» sotsial-demokratik partiyasi", "«Milliy tiklanish»", "XDP, 1991-yil noyabr.")
t.B("O‘zbekiston Liberal-demokratik partiyasi qachon tashkil topdi?", "2003-yil noyabrda", "1991-yil noyabrda", "1995-yil iyunda", "2008-yil avgustda", "2003-yil noyabr.")
t.B("«Milliy tiklanish» demokratik partiyasi qaysi partiya bilan 2008-yilda birlashdi?", "«Fidokorlar» milliy demokratik partiyasi", "«Adolat»", "XDP", "O‘zLiDeP", "«Fidokorlar».")
t.B("O‘zbekiston Ekologik harakati qachon tashkil topdi?", "2008-yil avgustda", "2003-yil noyabrda", "1995-yil iyunda", "2017-yilda", "2008-yil avgust.")
t.B("2008-yilgi qonunga ko‘ra Qonunchilik palatasining nechta deputati Ekologik harakatdan saylanishi belgilandi?", "15 ta", "135 ta", "16 ta", "6 ta", "15 ta; jami 150 deputat.")
t.NAT("Konstitutsiya mahalliy vakillik organlarining quyi bo‘g‘inini olib tashladi.", "ular o‘rniga fuqarolarning o‘zini o‘zi boshqarish organlari tuziladigan bo‘ldi", "tuman Kengashlari tugatildi", "hokimlik lavozimi bekor qilindi", "Sovetlar tiklandi", "Fuqarolar yig‘inlari tuzildi.")
t.NAT("2017-yil 22-dekabrda Prezidentning Oliy Majlisga Murojaatnomasi e’lon qilindi.", "Ekologik harakat 15 ta belgilangan o‘rinsiz, boshqa partiyalar bilan teng raqobatda saylanishi taklif etildi", "Ekologik harakat tugatildi", "partiyalar taqiqlandi", "Senat tarqatildi", "Teng raqobat taklifi.")
t.TF("O‘zbekistonda mahalliy o‘zini o‘zi boshqarish «fuqarolarning o‘zini o‘zi boshqarishi» deb ataladi.", True, "To‘g‘ri.")
t.TF("Oliy Majlisga deputat bo‘lib saylanish uchun 35 yoshga to‘lish shart.", False, "Noto‘g‘ri: 25 yosh; 35 yosh – Prezident uchun.")
t.TF4([("Viloyat Kengashlariga 60 tadan ko‘p bo‘lmagan deputat saylanadi.", True),
       ("Saylovlar dekabr oyi 3-o‘n kunligining 1-yakshanbasida o‘tkaziladi.", True),
       ("O‘zLiDeP ijtimoiy himoyaga muhtoj aholi manfaatlarini ifodalaydi.", False),
       ("18 yoshga to‘lgan fuqarolar saylash huquqiga ega.", True)],
      "3 – noto‘g‘ri: O‘zLiDeP mulkdorlar, tadbirkorlar, fermerlar manfaatlarini ifodalaydi.")
t.MUL([("Viloyat hokimlari va Toshkent shahar hokimi Prezidentning shu joylardagi vakili hisoblanadi.", True),
       ("«Milliy tiklanish» partiyasi 1995-yil iyunda tuzilgan.", True),
       ("Tuman hokimini bevosita Prezident tayinlaydi.", False)],
      "III noto‘g‘ri: tuman hokimini viloyat hokimi tayinlaydi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["XDP tashkil topdi", "mahalliy hokimiyat idoralarini qayta tashkil etish to‘g‘risidagi qonun", "«Milliy tiklanish» partiyasi tuzildi", "O‘zLiDeP tashkil topdi", "Ekologik harakat tashkil topdi", "Markaziy saylov komissiyasi doimiy organga aylandi"],
      "1991 → 1992 → 1995 → 2003 → 2008 → 2014.")
t.VENN("Mahalliy vakillik organlari", "Ijroiya hokimiyati",
       [("xalq deputatlari Kengashlari", 1), ("asosiy ish shakli – sessiya", 1),
        ("hokim va uning apparati", 2), ("hokim – hududdagi oliy mansabdor shaxs", 2),
        ("vakolat muddati besh yil", 3)],
       "Vakillik – Kengashlar, sessiya; ijroiya – hokim; ikkalasida muddat besh yil.")
t.MAPN(UZ, ['Nukus', 'Toshkent', 'Qarshi', 'Namangan'],
       "Qoraqalpog‘iston Respublikasining poytaxti xaritada qaysi raqamda?",
       "1 – Nukus.", ask_idx=0)

# 4-mavzu. Fuqarolik jamiyati rivojlanishining asosiy bosqichlari va istiqbollari
t = Topic('e11u4', 11304); TOPICS['e11u4'] = t
t.B("2000-yildan bugungi kungacha bo‘lgan bosqichning asosiy tamoyili qanday atalgan?", "«Kuchli davlatdan – kuchli jamiyat sari»", "«Avval iqtisod, keyin siyosat»", "«Xalq bilan muloqot»", "«Harakatlar strategiyasi»", "«Kuchli davlatdan – kuchli jamiyat sari».")
t.B("2002-yilgi Oliy Majlisning IX sessiyasida islohotlarga doir nechta ustuvor yo‘nalish belgilandi?", "yettita", "beshta", "oltita", "o‘nta", "Yettita.")
t.B("«Mamlakatimizda demokratik islohotlarni yanada chuqurlashtirish va fuqarolik jamiyatini rivojlantirish konsepsiyasi» qachon e’lon qilindi?", "2010-yil 12-noyabrda", "2002-yilda", "2017-yil 7-fevralda", "2016-yil 28-dekabrda", "2010-yil 12-noyabr.")
t.B("Konsepsiya nechta qismdan iborat edi?", "olti", "besh", "yetti", "to‘rt", "Olti qism.")
t.B("Konsepsiyaga ko‘ra Bosh vazir nomzodini kim taklif etadigan bo‘ldi?", "saylovda eng ko‘p o‘rin olgan siyosiy partiya", "Senat", "Konstitutsiyaviy sud", "Markaziy saylov komissiyasi", "Eng ko‘p o‘rin olgan partiya.")
t.B("Axborot sohasini isloh qilish doirasida qancha qonun hujjatlari qabul qilindi?", "10 ga yaqin", "100 ga yaqin", "2 ta", "50 ga yaqin", "10 ga yaqin.")
t.B("Bosh vazirning virtual qabulxonasi qachon ochildi?", "2016-yil sentabrda", "2017-yil fevralda", "2016-yil dekabrda", "2010-yil noyabrda", "2016-yil sentabr, pm.gov.uz.")
t.B("2017-yil qanday nom bilan e’lon qilindi?", "«Xalq bilan muloqot va inson manfaatlari yili»", "«Yoshlar yili»", "«Faol tadbirkorlik yili»", "«Obod mahalla yili»", "«Xalq bilan muloqot va inson manfaatlari yili».")
t.B("Xalq qabulxonalari qaysi farmonga binoan tashkil etildi?", "2016-yil 28-dekabrdagi farmon", "2017-yil 7-fevraldagi farmon", "2017-yil 21-fevraldagi farmon", "2010-yil 12-noyabrdagi farmon", "2016-yil 28-dekabr.")
t.B("Harakatlar strategiyasi qaysi farmon bilan tasdiqlandi?", "2017-yil 7-fevraldagi farmon", "2016-yil 28-dekabrdagi farmon", "2017-yil 21-fevraldagi farmon", "2018-yil 9-yanvardagi qonun", "2017-yil 7-fevral.")
t.B("Harakatlar strategiyasi nechta ustuvor yo‘nalishdan iborat?", "5 ta", "7 ta", "6 ta", "14 ta", "Beshta.")
t.B("Harakatlar strategiyasini amalga oshirish bo‘yicha necha kishilik Milliy komissiya tuzildi?", "14 kishilik", "5 kishilik", "64 kishilik", "150 kishilik", "Prezident rahbarligida 14 kishi.")
t.B("Harakatlar strategiyasidagi qizil rang nimaning ramzi?", "hayot va aholining munosib turmush tarzini ta’minlash", "qonun ustuvorligi", "tinchliksevarlik", "iqtisodiy kuch-qudrat", "IV yo‘nalish – ijtimoiy soha.")
t.B("Harakatlar strategiyasidagi tillarang qaysi yo‘nalishni bildiradi?", "iqtisodiyotni rivojlantirish va liberallashtirish", "ijtimoiy sohani rivojlantirish", "sud-huquq tizimini isloh qilish", "davlat va jamiyat qurilishi", "III yo‘nalish.")
t.NAT("Prezidentning virtual va Xalq qabulxonalari tashkil etildi.", "bir milliondan ortiq fuqaro o‘z dolzarb muammolarini hal qildi", "murojaatlar soni kamaydi", "hokimliklar tugatildi", "sudlar faoliyati to‘xtadi", "Million fuqaro muammosi hal bo‘ldi.")
t.NAT("Jinoiy jazolar liberallashtirildi.", "jinoyatlar tasnifi o‘zgartirildi, sanksiya berish huquqi sudlarga o‘tkazildi", "o‘lim jazosi kuchaytirildi", "advokatura tugatildi", "sudlar prokuraturaga bo‘ysundirildi", "Tasnif o‘zgardi, sanksiya sudlarga.")
t.TF("Harakatlar strategiyasi 5 bosqichda amalga oshirilib, har biri bo‘yicha bir yillik davlat dasturi tasdiqlanadi.", True, "To‘g‘ri.")
t.TF("Harakatlar strategiyasidagi oq rang qonun ustuvorligi ramzidir.", False, "Noto‘g‘ri: oq rang – tinchlik va soflik; qonun ustuvorligi – siyohrang.")
t.TF4([("Moviy havorang – Amir Temur davlati bayrog‘ining rangi.", True),
       ("Konsepsiya sud-huquq tizimida advokatura institutini takomillashtirishni ko‘zda tutdi.", True),
       ("Mirziyoyev BMT BA 72-sessiyasida Xalq qabulxonalari haqida gapirdi.", True),
       ("Tezkor davlat xizmatlari agentligi g‘oyasi 2010-yilda ilgari surilgan.", False)],
      "4 – noto‘g‘ri: 2017-yil dekabrda, Konstitutsiyaning 25 yilligida.")
t.MUL([("Xalq qabulxonalari xodimlari Prezident devonining xodimlari hisoblanadi.", True),
       ("Davlat siyosatining bosh yo‘li – «fuqaro – jamiyat – davlat» prinsipini joriy etish.", True),
       ("Harakatlar strategiyasi 2010–2015-yillarga mo‘ljallangan.", False)],
      "III noto‘g‘ri: 2017–2021-yillarga mo‘ljallangan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Oliy Majlis IX sessiyasida yetti ustuvor yo‘nalish belgilandi", "fuqarolik jamiyatini rivojlantirish konsepsiyasi", "Bosh vazirning virtual qabulxonasi ochildi", "Xalq qabulxonalari tashkil etildi", "Harakatlar strategiyasi tasdiqlandi"],
      "2002 → 2010 → 2016-yil sentabr → 2016-yil dekabr → 2017-yil fevral.")
t.VENN("2010-yilgi Konsepsiya", "Harakatlar strategiyasi",
       [("Islom Karimov ma’ruzasida e’lon qilingan", 1), ("olti qismdan iborat", 1),
        ("2017-yil 7-fevraldagi farmon bilan tasdiqlangan", 2), ("beshta ustuvor yo‘nalishdan iborat", 2),
        ("demokratik islohotlarni chuqurlashtirishga qaratilgan", 3)],
       "Konsepsiya – Karimov, 6 qism; Strategiya – 2017, 5 yo‘nalish; ikkalasi islohot dasturi.")
t.MAPN(UZ, ['Toshkent', 'Urganch', 'Termiz', 'Farg‘ona'],
       "Oliy Majlis binosi joylashgan poytaxt xaritada qaysi raqamda?",
       "1 – Toshkent.", ask_idx=0)
