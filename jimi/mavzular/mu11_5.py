from qlib import Topic
TOPICS = {}

# 19-mavzu. O‘zbekistonning Rossiya, Xitoy va AQSH bilan munosabatlari
t = Topic('e11u19', 11319); TOPICS['e11u19'] = t
t.B("O‘zbekiston va Rossiya o‘rtasida Davlatlararo munosabatlar, Do‘stlik asoslari to‘g‘risidagi shartnoma qachon imzolandi?", "1992-yilda", "1998-yilda", "2004-yilda", "2005-yilda", "1992-yilda.")
t.B("O‘zbekiston va Rossiya o‘rtasida Strategik sheriklik to‘g‘risidagi shartnoma qachon imzolandi?", "2004-yilda", "1992-yilda", "2005-yilda", "2012-yilda", "2004-yilda.")
t.B("2005-yilda Moskvada O‘zbekiston va Rossiya o‘rtasida qanday shartnoma imzolandi?", "Ittifoqchilik munosabatlari to‘g‘risidagi shartnoma", "Strategik sheriklik to‘g‘risidagi shartnoma", "Do‘stlik asoslari to‘g‘risidagi shartnoma", "Chegara to‘g‘risidagi shartnoma", "Ittifoqchilik munosabatlari to‘g‘risida.")
t.B("Mustaqillik yillarida O‘zbekiston va Rossiya o‘rtasida nechtadan ortiq xalqaro shartnoma imzolandi?", "160 dan ortiq", "55 dan ortiq", "40 dan ortiq", "400 dan ortiq", "160 dan ortiq shartnoma va 40 dan ziyod boshqa hujjat.")
t.B("2017-yil aprelda Shavkat Mirziyoyevning Rossiyaga tashrifida umumiy qiymati qancha bo‘lgan hujjatlar imzolandi?", "16 mlrd dollarlik 55 hujjat", "23 mlrd dollarlik 105 hujjat", "8,5 mlrd dollarlik 40 hujjat", "60 mlrd dollarlik 400 hujjat", "16 mlrd dollar, 55 hujjat.")
t.B("Xitoy O‘zbekiston mustaqilligini qachon tan oldi?", "1991-yil 27-dekabrda", "1992-yil yanvarda", "1991-yil 1-sentabrda", "1992-yil martda", "1991-yil 27-dekabr.")
t.B("2012-yil iyunda Islom Karimovning Xitoyga tashrifida qanday hujjat imzolandi?", "Strategik sheriklik munosabatlari o‘rnatish to‘g‘risidagi qo‘shma bayonot", "Ittifoqchilik shartnomasi", "Chegara shartnomasi", "Do‘stlik asoslari to‘g‘risidagi shartnoma", "Strategik sheriklik to‘g‘risida qo‘shma bayonot.")
t.B("O‘zbekiston va Xitoy o‘rtasida Do‘stlik, hamkorlik va sheriklik munosabatlari to‘g‘risidagi shartnoma qachon imzolandi?", "2005-yilda", "2010-yilda", "2012-yilda", "2016-yilda", "2005-yilda.")
t.B("2017-yilda xorijiy mamlakatlar bilan imzolangan 60 mlrd dollarlik shartnomalarning qancha qismi Xitoy ulushiga to‘g‘ri keldi?", "35 foizi – 23 mlrd dollar", "50 foizi – 30 mlrd dollar", "25 foizi – 16 mlrd dollar", "10 foizi – 6 mlrd dollar", "35 % – 23 mlrd dollar.")
t.B("Shavkat Mirziyoyevning Xitoyga davlat tashrifi qachon bo‘ldi?", "2017-yil 11–13-mayda", "2017-yil aprelda", "2017-yil sentabrda", "2017-yil noyabrda", "2017-yil 11–13-may.")
t.B("O‘zbekiston va AQSH o‘rtasida diplomatik aloqalar qachon o‘rnatildi?", "1992-yil fevralda", "1992-yil martda", "1996-yil iyunda", "1991-yil dekabrda", "1992-yil fevral, AQSH davlat kotibi tashrifi.")
t.B("Toshkentda birinchi bo‘lib qaysi davlatning elchixonasi ochildi?", "AQSHning", "Rossiyaning", "Xitoyning", "Turkiyaning", "1992-yil mart – AQSH elchixonasi.")
t.B("1996-yil iyunda AQSHga tashrifida Islom Karimov qaysi AQSH Prezidenti bilan uchrashdi?", "Bill Klinton", "Jorj Bush", "Barak Obama", "Donald Tramp", "Bill Klinton.")
t.B("2002-yilda Islom Karimov Amerika jamoatchiligi tomonidan qanday mukofot bilan taqdirlandi?", "«Xalqaro miqyosdagi lider»", "«Tinchlik elchisi»", "«Yil odami»", "«Ozodlik medali»", "«Xalqaro miqyosdagi lider».")
t.B("Shavkat Mirziyoyev va Donald Tramp ilk bor qayerda uchrashdi?", "Ar-Riyodda", "Vashingtonda", "Nyu-Yorkda", "Toshkentda", "2017-yil may, Ar-Riyod sammiti.")
t.NAT("1996-yil iyunda Islom Karimov boshliq davlat delegatsiyasi AQSHda bo‘ldi.", "chet el sarmoyasi uchun respublikada yaratilgan sharoitlar haqidagi axborot taqchilligi bartaraf etildi", "AQSH elchixonasi yopildi", "O‘zbekiston NATOga kirdi", "diplomatik aloqalar uzildi", "Axborot taqchilligi bartaraf etildi.")
t.NAT("2013-yil aprelda Islom Karimov va Vladimir Putin Moskvada uchrashdi.", "ikki mamlakat hamkorligining yanada rivojlanishiga yangi turtki berildi", "diplomatik aloqalar to‘xtatildi", "O‘zbekiston MDHdan chiqdi", "chegara yopildi", "Hamkorlikka yangi turtki.")
t.TF("2017-yil sentabrda Shavkat Mirziyoyev BMTning 72-sessiyasi munosabati bilan AQSHda bo‘ldi.", True, "To‘g‘ri.")
t.TF("O‘zbekistonning AQSHdagi elchixonasi 1992-yilda ochildi.", False, "Noto‘g‘ri: 1996-yilda ochildi.")
t.TF4([("2012-yilda Toshkentda strategik sheriklikni chuqurlashtirish to‘g‘risidagi deklaratsiya qabul qilindi.", True),
       ("Xitoy bilan diplomatik munosabatlar 1992-yil yanvarda o‘rnatildi.", True),
       ("Shavkat Mirziyoyevning Xitoyga tashrifida 105 ta ikki tomonlama hujjat imzolandi.", True),
       ("XXR Raisi O‘zbekistonga birinchi marta 2017-yilda tashrif buyurdi.", False)],
      "4 – noto‘g‘ri: XXR Raisi 2010-yilda O‘zbekistonga tashrif buyurgan.")
t.MUL([("1998-yilda Rossiya bilan 1998–2007-yillar uchun iqtisodiy hamkorlikni chuqurlashtirish shartnomasi imzolandi.", True),
       ("2014–2018-yillarga mo‘ljallangan O‘zbekiston–Xitoy Strategik sheriklik dasturi qabul qilindi.", True),
       ("Islom Karimov 2002-yil martda AQSHga tashrifida Bill Klinton bilan uchrashdi.", False)],
      "III noto‘g‘ri: Bill Klinton bilan 1996-yilda uchrashgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Rossiya bilan Do‘stlik asoslari to‘g‘risidagi shartnoma", "Islom Karimov va Bill Klinton uchrashuvi", "Rossiya bilan Strategik sheriklik shartnomasi", "Rossiya bilan Ittifoqchilik munosabatlari shartnomasi", "Xitoy bilan Strategik sheriklik to‘g‘risidagi qo‘shma bayonot", "Mirziyoyevning Xitoyga davlat tashrifi"],
      "1992 → 1996 → 2004 → 2005 → 2012 → 2017.")
t.VENN("Rossiya", "Xitoy",
       [("2005-yil – Ittifoqchilik munosabatlari to‘g‘risidagi shartnoma", 1), ("2017-yil aprel – 16 mlrd dollarlik 55 hujjat", 1),
        ("2005-yil – Do‘stlik, hamkorlik va sheriklik shartnomasi", 2), ("2017-yil may – 23 mlrd dollarlik 105 hujjat", 2),
        ("2017-yilda Shavkat Mirziyoyev davlat tashrifi bilan bordi", 3)],
       "Rossiya – ittifoqchilik, 55 hujjat; Xitoy – 105 hujjat; ikkalasiga 2017-yilda tashrif.")
t.MAPN('globe', ['Moskva', 'Pekin', 'Vashington', 'Ar-Riyod'],
       "Shavkat Mirziyoyev va Donald Tramp ilk bor uchrashgan shahar xaritada qaysi raqamda?",
       "4 – Ar-Riyod.", ask_idx=3)

# 20-mavzu. Yaponiya, Koreya Respublikasi va Hindiston bilan aloqalar
t = Topic('e11u20', 11320); TOPICS['e11u20'] = t
t.B("O‘zbekiston va Yaponiya o‘rtasida diplomatik munosabatlar qachon o‘rnatildi?", "1992-yil yanvarda", "1992-yil martda", "1994-yil mayda", "2002-yil iyulda", "1992-yil yanvar.")
t.B("2002-yilda Islom Karimovning Yaponiyaga tashrifida qaysi Bosh vazir bilan qo‘shma bayonot imzolandi?", "Jun’itiro Koidzumi", "Sindzo Abe", "Narasimxa Rao", "Park Geunhe", "Jun’itiro Koidzumi.")
t.B("2004-yilda Tokiodagi Soka universiteti hududida kimga haykal o‘rnatildi?", "Alisher Navoiyga", "Amir Temurga", "Mirzo Ulug‘bekka", "Imom Buxoriyga", "Alisher Navoiyga.")
t.B("2015-yil oktabrda Sindzo Abe tashrifida umumiy qiymati qancha bo‘lgan qo‘shma loyihalarga kelishildi?", "8,5 mlrd dollardan ko‘proq", "16 mlrd dollar", "23 mlrd dollar", "1,5 mlrd dollar", "8,5 mlrd dollardan ortiq.")
t.B("O‘zbekiston va Hindiston o‘rtasida diplomatik munosabatlar o‘rnatilishi to‘g‘risidagi bayonnoma qachon va qayerda imzolandi?", "1992-yil martda Toshkentda", "1991-yil avgustda Dehlida", "1993-yil mayda Toshkentda", "1992-yil yanvarda Dehlida", "1992-yil mart, Toshkent.")
t.B("Islom Karimovning Hindistonga birinchi rasmiy tashrifi qachon bo‘lgan?", "1991-yil avgustda", "1993-yilda", "2011-yil mayda", "1992-yil martda", "1991-yil avgust.")
t.B("1993-yil mayda O‘zbekistonga davlat tashrifi bilan kelgan Hindiston Bosh vaziri kim?", "Narasimxa Rao", "Manmoxan Singx", "Narendra Modi", "Indira Gandi", "Narasimxa Rao.")
t.B("2015-yil iyunda O‘zbekistonga rasmiy tashrif buyurgan Hindiston Bosh vaziri kim?", "Narendra Modi", "Manmoxan Singx", "Narasimxa Rao", "Atal Bixari Vajpayi", "Narendra Modi.")
t.B("O‘zbekistonda Hindiston sarmoyasi ishtirokida nechtadan ortiq korxona faoliyat yuritmoqda?", "60 dan ortiq", "400 dan ortiq", "40 ga yaqin", "160 dan ortiq", "60 dan ortiq.")
t.B("O‘zbekistonda Koreya investitsiyasi ishtirokida nechtadan ortiq korxona faoliyat yuritmoqda?", "400 dan ortiq", "60 dan ortiq", "40 dan ortiq", "1000 dan ortiq", "400 dan ortiq.")
t.B("Diplomatik munosabatlar o‘rnatilgandan buyon O‘zbekiston va Koreya Respublikasi o‘rtasida necha marta oliy darajadagi uchrashuv bo‘ldi?", "12 marta", "5 marta", "11 marta", "21 marta", "12 marotaba.")
t.B("2014-yil iyunda O‘zbekistonga rasmiy tashrif buyurgan Koreya Respublikasi Prezidenti kim?", "Park Geunhe", "Mun Chje In", "Li Myonbak", "Kim Dechjun", "Park Geunhe.")
t.B("Shavkat Mirziyoyev Koreya Respublikasiga qachon rasmiy tashrif bilan bordi?", "2017-yil noyabrda", "2017-yil mayda", "2012-yil sentabrda", "2014-yil iyunda", "2017-yil noyabr, Mun Chje In taklifi bilan.")
t.B("Toshkentda Koreya ta’lim markazi qachondan beri faoliyat yuritmoqda?", "1992-yildan", "2002-yildan", "2012-yildan", "1997-yildan", "1992-yildan.")
t.B("Janubi-sharqiy Osiyo mintaqasi nechta rivojlanayotgan mamlakatni o‘z ichiga oladi?", "o‘nta", "beshta", "o‘n ikkita", "sakkizta", "O‘nta.")
t.NAT("2011-yil fevralda O‘zbekiston Prezidenti Yaponiyaga rasmiy tashrif buyurdi.", "yapon texnologiyalari va investitsiyalarini neft-gaz, kimyo, energetika kabi sohalarga jalb etish bitimlari tuzildi", "diplomatik munosabatlar o‘rnatildi", "Navoiy haykali o‘rnatildi", "Koidzumi bilan qo‘shma bayonot imzolandi", "Yuqori texnologiyalar bo‘yicha bitimlar.")
t.NAT("1993-yil mayda Narasimxa Rao O‘zbekistonga davlat tashrifi bilan keldi.", "davlatlararo munosabatlar va hamkorlik prinsiplari to‘g‘risidagi shartnoma imzolandi", "diplomatik aloqalar uzildi", "Hindiston ShHTga a’zo bo‘ldi", "Toshkentda Koreya ta’lim markazi ochildi", "Hamkorlik prinsiplari shartnomasi.")
t.TF("2017-yilda Koreya Respublikasida «O‘zbekiston Respublikasi Prezidenti Shavkat Mirziyoyev» nomli kitob koreys tilida chop etildi.", True, "To‘g‘ri.")
t.TF("2016-yilga qadar Islom Karimov Hindistonga o‘n marotaba tashrif buyurgan.", False, "Noto‘g‘ri: besh marotaba.")
t.TF4([("2006-yil avgustda Yaponiya va O‘zbekiston rahbarlarining uchrashuvi O‘zbekistonda bo‘ldi.", True),
       ("2006-yilda Hindiston Bosh vaziri M.Singx O‘zbekistonga rasmiy tashrif buyurdi.", True),
       ("O‘zbekiston rahbarining Koreya Respublikasiga 2012-yil sentabrdagi tashrifida Qo‘shma bayonot qabul qilindi.", True),
       ("O‘zbekiston va Koreya Respublikasi o‘rtasida diplomatik munosabatlar 1995-yilda o‘rnatildi.", False)],
      "4 – noto‘g‘ri: 1992-yil yanvarda o‘rnatilgan.")
t.MUL([("Janubi-sharqiy Osiyoda Indoneziya, Malayziya, Singapur va Tailand rivojlanish sur’atlari bilan ajralib turadi.", True),
       ("O‘zbekiston va Hindiston o‘rtasida 40 ga yaqin hujjat qabul qilingan.", True),
       ("Samarqandda Yapon tili va madaniyati markazi 1992-yildan faoliyat yuritmoqda.", False)],
      "III noto‘g‘ri: darslikda Samarqand davlat jahon tillari institutidagi Koreys tili va madaniyati markazi tilga olingan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Karimovning Hindistonga birinchi rasmiy tashrifi", "Narasimxa Raoning O‘zbekistonga tashrifi", "Tokioda Navoiy haykali o‘rnatildi", "Karimovning Koreya Respublikasiga tashrifi", "Park Geunhening O‘zbekistonga tashrifi", "Sindzo Abening O‘zbekistonga tashrifi"],
      "1991 → 1993 → 2004 → 2012 → 2014 → 2015.")
t.VENN("Yaponiya", "Koreya Respublikasi",
       [("2004-yilda Tokioda Navoiy haykali o‘rnatildi", 1), ("2015-yil – Sindzo Abe tashrifi", 1),
        ("400 dan ortiq qo‘shma korxona", 2), ("1992-yildan Toshkentda ta’lim markazi", 2),
        ("diplomatik munosabatlar 1992-yil yanvarda o‘rnatilgan", 3)],
       "Yaponiya – Navoiy haykali, Abe; Koreya – 400 korxona, ta’lim markazi; ikkalasi 1992-yil yanvar.")
t.MAPN('globe', ['Tokio', 'Dehli', 'Moskva', 'Vashington'],
       "2004-yilda Soka universiteti hududida Alisher Navoiy haykali o‘rnatilgan shahar xaritada qaysi raqamda?",
       "1 – Tokio.", ask_idx=0)

# 21-mavzu. BMT doirasidagi faoliyat va tinchlikparvar tashqi siyosat
t = Topic('e11u21', 11321); TOPICS['e11u21'] = t
t.B("O‘zbekiston BMTga qachon qabul qilindi?", "1992-yil 2-martda", "1991-yil 31-avgustda", "1993-yil 28-sentabrda", "1992-yil yanvarda", "1992-yil 2-mart.")
t.B("Islom Karimov BMT Bosh Assambleyasining qaysi sessiyasida ilk bor ma’ruza qildi?", "48-sessiyasida (1993-yil 28-sentabr)", "50-sessiyasida", "55-sessiyasida", "72-sessiyasida", "48-sessiya, 1993-yil 28-sentabr.")
t.B("1993-yilgi ma’ruzada Markaziy Osiyoni qanday zona deb e’lon qilish taklif etildi?", "yadro quroldan holi zona", "erkin iqtisodiy zona", "demilitarizatsiyalashgan zona", "ekologik ofat zonasi", "Yadro quroldan holi zona.")
t.B("Toshkentda BMT vakolatxonasi qachon ish boshladi?", "1993-yil oktabrda", "1992-yil martda", "1995-yil sentabrda", "2002-yil oktabrda", "1993-yil oktabr.")
t.B("2000-yilgi «Ming yillik sammit»ida Islom Karimov qaysi davlatlarni Xavfsizlik Kengashining doimiy a’zolari tarkibiga kiritishni taklif qildi?", "Germaniya va Yaponiyani", "Hindiston va Braziliyani", "Italiya va Kanadani", "Turkiya va Eronni", "Germaniya va Yaponiya.")
t.B("O‘zbekiston Prezidenti tashabbusi bilan 2001-yilda BMT Xavfsizlik Kengashining qanday qo‘mitasi ta’sis etildi?", "terrorizmga qarshi kurash bo‘yicha maxsus qo‘mita", "Orol muammosi qo‘mitasi", "yadro qurolsizlanish qo‘mitasi", "giyohvandlikka qarshi qo‘mita", "Terrorizmga qarshi kurash qo‘mitasi.")
t.B("2017-yil iyunda O‘zbekistonga tashrif buyurgan BMT Bosh kotibi kim?", "Antoniu Guterrish", "Pan Gi Mun", "Kofi Annan", "Butros Gali", "Antoniu Guterrish.")
t.B("Shavkat Mirziyoyev BMT Bosh Assambleyasining 72-sessiyasida qachon nutq so‘zladi?", "2017-yil 19-sentabrda", "2017-yil 4-dekabrda", "2016-yil sentabrda", "2018-yil sentabrda", "2017-yil 19-sentabr.")
t.B("O‘zbekiston YUNESKOga a’zolikka qachon qabul qilindi?", "1993-yil 29-oktabrda", "1992-yil 2-martda", "1995-yil iyulda", "1996-yil oktabrda", "1993-yil 29-oktabr, Parij.")
t.B("YUNESKO qarori bilan Samarqandda qanday institut tashkil etildi?", "Markaziy Osiyo tadqiqotlari xalqaro instituti", "Temuriylar tarixi instituti", "Sharqshunoslik instituti", "Arxeologiya instituti", "Markaziy Osiyo tadqiqotlari xalqaro instituti (1995).")
t.B("O‘zbekiston va Afg‘oniston o‘rtasida diplomatik aloqalar qachon o‘rnatildi?", "1992-yil 13-oktabrda", "1992-yil 2-martda", "1997-yilda", "2017-yil yanvarda", "1992-yil 13-oktabr.")
t.B("1997-yilda Islom Karimov afg‘on muammosini hal qilish uchun qanday muloqot guruhini tuzishni taklif qildi?", "«6+2»", "«5+1»", "«3+3»", "«Shanxay beshligi»", "«6+2».")
t.B("Afg‘oniston tarixidagi eng birinchi zamonaviy temir yo‘l qaysi yo‘nalishda qurildi?", "Termiz – Hayraton – Mozori Sharif", "Termiz – Qobul", "Qarshi – Hirot", "Kushka – Hirot", "Termiz – Hayraton – Mozori Sharif, 2010-yil.")
t.B("2017-yil 4-dekabrda O‘zbekistonga rasmiy tashrif bilan kelgan Afg‘oniston Prezidenti kim?", "Muhammad Ashraf G‘ani", "Hamid Karzay", "Burhoniddin Rabboniy", "Najibulla", "Muhammad Ashraf G‘ani; 16 hujjat imzolandi.")
t.B("Orolni qutqarish xalqaro jamg‘armasi (OQXJ) qachon tashkil etildi?", "1993-yilda", "1995-yilda", "2010-yilda", "2013-yilda", "1993-yilda.")
t.B("Amudaryo yuqori qismida qurilayotgan balandligi 350 metrli GES qaysi?", "Rog‘un GES", "Qambarota GES", "Norak GES", "Chorvoq GES", "Rog‘un GES.")
t.NAT("1999-yilda Toshkentda «6+2» muloqot guruhining xalqaro anjumani o‘tkazildi.", "birinchi bor Afg‘onistonda o‘zaro nifoqlashayotgan kuchlar vakillari umumiy muzokaralar davrasida jamlandi", "Afg‘onistonda urush tugadi", "Afg‘oniston BMTdan chiqarildi", "«6+2» guruhi tarqatib yuborildi", "Afg‘on kuchlari bir davraga jamlandi.")
t.NAT("Shavkat Mirziyoyev prezident lavozimiga kirishgach, 2017-yil yozida O‘zbekiston Rog‘un masalasida bayonot berdi.", "O‘zbekiston Rog‘un GES qurilishiga qarshi emasligini, faqat milliy manfaatlari hisobga olinishi lozimligini ma’lum qildi", "O‘zbekiston Rog‘unni qurishni o‘z zimmasiga oldi", "Tojikiston bilan aloqalar uzildi", "Rog‘un qurilishi butunlay to‘xtatildi", "Pozitsiya biroz o‘zgardi.")
t.TF("Tojikiston va O‘zbekiston o‘rtasidagi munosabatlar transchegaraviy daryolarni boshqarishdagi hamkorlik yo‘qligi tufayli murakkab bo‘lib qoldi.", True, "To‘g‘ri.")
t.TF("Shavkat Mirziyoyevning BMT Bosh Assambleyasidagi ilk ma’ruzasi 48-sessiyada bo‘ldi.", False, "Noto‘g‘ri: 2017-yil sentabrda, 72-sessiyada; 48-sessiyada Islom Karimov so‘zlagan.")
t.TF4([("2002-yil oktabrda BMT Bosh kotibi Kofi Annan O‘zbekistonga tashrif buyurdi.", True),
       ("2010-yil aprelda BMT Bosh kotibi Pan Gi Mun O‘zbekistonga tashrif buyurdi.", True),
       ("1995-yil 24-oktabrda Nyu-Yorkda BMTning 50 yilligi munosabati bilan Islom Karimov nutq so‘zladi.", True),
       ("O‘zbekiston BMTning Jahon sog‘liqni saqlash tashkilotiga a’zo emas.", False)],
      "4 – noto‘g‘ri: O‘zbekiston JSST a’zosi.")
t.MUL([("72-sessiyadagi nutqda Yoshlar huquqlari to‘g‘risidagi xalqaro konvensiyani ishlab chiqish taklif qilindi.", True),
       ("72-sessiyadagi nutqda «Ma’rifat va diniy bag‘rikenglik» rezolyutsiyasini qabul qilish taklif etildi.", True),
       ("1996-yil oktabrda Parijda Mirzo Ulug‘bekka bag‘ishlangan haftalik anjuman bo‘ldi.", False)],
      "III noto‘g‘ri: 1996-yilda Amir Temurga; Ulug‘bek haftaligi 1994-yil oktabrda bo‘lgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["O‘zbekiston BMTga qabul qilindi", "O‘zbekiston YUNESKOga qabul qilindi", "«6+2» muloqot guruhi tashabbusi", "«Ming yillik sammit»", "Termiz – Hayraton – Mozori Sharif temir yo‘li ishga tushdi", "Shavkat Mirziyoyevning 72-sessiyadagi nutqi"],
      "1992 → 1993 → 1997 → 2000 → 2010 → 2017.")
t.VENN("I.Karimov", "Sh.Mirziyoyev",
       [("1993-yil, 48-sessiya", 1), ("Markaziy Osiyoni yadro quroldan holi zona deb e’lon qilish", 1),
        ("2017-yil, 72-sessiya", 2), ("«Ma’rifat va diniy bag‘rikenglik» rezolyutsiyasi", 2),
        ("Orol dengizi muammosiga e’tibor qaratdi", 3)],
       "Karimov – 48-sessiya, yadrosiz zona; Mirziyoyev – 72-sessiya, ma’rifat; ikkalasi Orol muammosi.")
t.MAPN('globe', ['Nyu-York', 'Parij', 'Toshkent', 'Tokio'],
       "1993-yil 29-oktabrda O‘zbekistonni YUNESKOga qabul qilish marosimi bo‘lgan shahar xaritada qaysi raqamda?",
       "2 – Parij.", ask_idx=1)

# 22-mavzu. Mintaqaviy tashkilotlar doirasida ko‘ptomonlama hamkorlik
t = Topic('e11u22', 11322); TOPICS['e11u22'] = t
t.B("1991-yil 8-dekabrda qaysi davlatlar rahbarlari Minskda MDHga asos soldi?", "Belarus, Rossiya va Ukraina", "Rossiya, Qozog‘iston va O‘zbekiston", "Rossiya, Ukraina va Moldova", "Belarus, Rossiya va Qozog‘iston", "Belarus, Rossiya, Ukraina.")
t.B("1991-yil 21-dekabrda 11 davlat boshliqlari qayerda uchrashib MDHga a’zo bo‘ldi?", "Almatida", "Minskda", "Moskvada", "Toshkentda", "Almati.")
t.B("MDH Nizomi qachon va qayerda qabul qilindi?", "1993-yil yanvarda Minskda", "1993-yil dekabrda Ashxobodda", "1994-yil oktabrda Moskvada", "1991-yil dekabrda Almatida", "1993-yil yanvar, Minsk.")
t.B("1993-yil dekabrda Ashxobodda qaysi davlat MDHga qabul qilindi?", "Gruziya", "Ozarbayjon", "Moldova", "Turkmaniston", "Gruziya – tarkib 12 davlatga yetdi.")
t.B("MDH Davlatlararo iqtisodiy qo‘mitasining shtab-kvartirasi qayerda?", "Moskvada", "Minskda", "Almatida", "Toshkentda", "Moskva.")
t.B("MDH bayrog‘i qachon qabul qilindi?", "1996-yilda", "1993-yilda", "1991-yilda", "2004-yilda", "1996-yilda.")
t.B("2005-yil avgustda Turkmaniston MDHda qanday maqom oldi?", "kuzatuvchi (tashkiliy a’zo)", "to‘la huquqli a’zo", "muloqot bo‘yicha sherik", "raislik qiluvchi davlat", "Kuzatuvchi maqomi.")
t.B("Islom Karimov mintaqa xalqlari aloqalarini mustahkamlash uchun qanday g‘oyani ilgari surdi?", "«Turkiston – umumiy uyimiz»", "«Buyuk Turon»", "«Yevroosiyo ittifoqi»", "«Ipak yo‘li – do‘stlik yo‘li»", "«Turkiston – umumiy uyimiz».")
t.B("ShHT Yevroosiyo hududining qancha qismini egallaydi?", "61 %", "41 %", "25 %", "80 %", "61 %.")
t.B("ShHTning shtab-kvartirasi qayerda joylashgan?", "Pekinda", "Shanxayda", "Moskvada", "Toshkentda", "Pekin.")
t.B("«Shanxay beshligi» qachon vujudga keldi?", "1996-yilda", "2001-yilda", "2000-yilda", "1999-yilda", "1996-yil 26-aprel shartnomasi.")
t.B("O‘zbekiston «Shanxay beshligi» sammitida birinchi marta kuzatuvchi sifatida qayerda ishtirok etdi?", "2000-yilda Dushanbeda", "1999-yilda Bishkekda", "1998-yilda Almatida", "2001-yilda Shanxayda", "2000-yil, Dushanbe.")
t.B("O‘zbekistonning qo‘shilishi munosabati bilan «Shanxay forumi» nomi qanday o‘zgartirildi?", "Shanxay Hamkorlik Tashkiloti – ShHT", "Shanxay oltiligi", "Yevroosiyo hamkorlik tashkiloti", "Markaziy Osiyo hamkorligi", "ShHT, 2001-yil.")
t.B("2007-yildan ShHT Bosh kotibi lavozimini birinchi bo‘lib kim egalladi?", "Bulat Nurgaliyev", "Rashid Alimov", "Vladimir Norov", "Nursulton Nazarboyev", "Bulat Nurgaliyev (Qozog‘iston).")
t.B("Hindiston va Pokiston ShHTga a’zo sifatida qachon qabul qilindi?", "2017-yil Ostona sammitida", "2016-yil Toshkent sammitida", "2005-yilda", "2004-yil Toshkent sammitida", "2017-yil, Ostona.")
t.NAT("2001-yilda O‘zbekiston «Shanxay forumi»ga to‘la huquqli a’zo bo‘ldi.", "«Terrorchilik, ayirmachilik va ekstremizmga qarshi kurash to‘g‘risida Shanxay konvensiyasi» imzolandi", "tashkilot tarqatib yuborildi", "Rossiya tashkilotdan chiqdi", "shtab-kvartira Toshkentga ko‘chirildi", "Shanxay konvensiyasi imzolandi.")
t.NAT("2008-yil avgustda Gruziya MDHdan chiqish istagini bildirdi.", "2009-yil avgustdan Gruziyaning MDHga a’zoligi to‘xtatildi", "Gruziya ShHTga a’zo bo‘ldi", "MDH tarkibi 13 davlatga yetdi", "Turkmaniston MDHdan chiqdi", "A’zolik to‘xtatildi.")
t.TF("2004-yil sentabrda Ostonadagi MDH sammitida terrorizmga qarshi kurash bo‘yicha «Xavfsizlik Kengashi»ni tuzishga qaror qilindi.", True, "To‘g‘ri.")
t.TF("ShHTning rasmiy tillari ingliz va xitoy tillaridir.", False, "Noto‘g‘ri: rus va xitoy tillari.")
t.TF4([("2002-yil Sankt-Peterburg sammitida ShHT Xartiyasi imzolandi.", True),
       ("2004-yilda ShHTning Toshkent sammiti bo‘lib o‘tdi.", True),
       ("2005-yilda Hindiston, Eron va Pokistonga kuzatuvchi maqomi berildi.", True),
       ("ShHT Kotibiyati 2002-yil yanvardan ish boshladi.", False)],
      "4 – noto‘g‘ri: Kotibiyat 2004-yil yanvardan ish boshlagan.")
t.MUL([("Bugungi kunda MDH tarkibiga 10 ta a’zo davlat va bitta kuzatuvchi kiradi.", True),
       ("2016-yildan ShHT Bosh kotibi lavozimida Tojikiston vakili Rashid Alimov faoliyat ko‘rsatmoqda.", True),
       ("Turkiya ShHTga to‘la huquqli a’zo bo‘lgan.", False)],
      "III noto‘g‘ri: Turkiya muloqot bo‘yicha sherik.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Minskda MDHga asos solindi", "Ashxobodda Gruziya MDHga qabul qilindi", "«Shanxay beshligi» vujudga keldi", "ShHT tashkil etildi", "Turkmaniston MDHda kuzatuvchi maqomini oldi", "Hindiston va Pokiston ShHTga a’zo bo‘ldi"],
      "1991 → 1993 → 1996 → 2001 → 2005 → 2017.")
t.VENN("MDH", "ShHT",
       [("1991-yilda tashkil etilgan", 1), ("Davlatlararo iqtisodiy qo‘mitasi Moskvada", 1),
        ("shtab-kvartirasi Pekinda", 2), ("Mintaqaviy antiterror tuzilmasi (MATT)", 2),
        ("O‘zbekiston a’zo bo‘lgan tashkilot", 3)],
       "MDH – 1991, DIQ Moskvada; ShHT – Pekin, MATT; ikkalasiga O‘zbekiston a’zo.")
t.MAPN('eurasia', ['Minsk', 'Olmaota', 'Moskva', 'Ashxobod'],
       "1991-yil 8-dekabrda Belarus, Rossiya va Ukraina rahbarlari MDHga asos solgan shahar xaritada qaysi raqamda?",
       "1 – Minsk.", ask_idx=0)
