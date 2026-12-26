from qlib import Topic, PLACES, REG
TOPICS = {}

# 11-mavzu. Buyuk Britaniya
t = Topic('y11j11', 11111); TOPICS['y11j11'] = t
t.B("M. Tetcherdan keyin Buyuk Britaniya bosh vaziri etib kim saylangan?", "Jon Meyjor", "Entoni Bler", "Gordon Braun", "Devid Kemeron", "Jon Meyjor.")
t.B("1997-yilgi parlament saylovlarida qaysi partiya g‘olib chiqdi?", "Leyboristlar partiyasi", "Konservatorlar partiyasi", "Liberal-demokratlar", "Shotlandiya milliy partiyasi", "Leyboristlar partiyasi.")
t.B("1997-yilda hukumat boshlig‘i bo‘lgan leyboristlar yetakchisi kim?", "Entoni Bler", "Gordon Braun", "Jon Meyjor", "Kir Starmer", "Entoni Bler.")
t.B("Bler kabinetining asosiy yo‘nalishi qanday islohot edi?", "konstitutsion islohot", "harbiy islohot", "agrar islohot", "valyuta islohoti", "Konstitutsion islohot (Shotlandiya va Uelsga avtonomiya).")
t.B("Shotlandiya va Uels milliy assambleyalariga saylovlar qachon o‘tkazildi?", "1999-yilda", "1997-yilda", "2014-yilda", "2003-yilda", "1999-yilda.")
t.B("Bler siyosatidan norozi bo‘lib iste’foga chiqqan tashqi ishlar vaziri kim?", "Robin Kuk", "Gordon Braun", "Devid Kemeron", "Boris Jonson", "Robin Kuk.")
t.B("2005-yilda Londondagi terroristik aktlar uchun qaysi tashkilot javobgarlikni o‘z zimmasiga oldi?", "«Al-Qoida»", "«ISHID»", "«Hamas»", "«Tolibon»", "«Al-Qoida».")
t.B("2007-yilda Blerdan keyin bosh vazir bo‘lgan leyborist kim?", "Gordon Braun", "Devid Kemeron", "Tereza Mey", "Jon Meyjor", "Gordon Braun.")
t.B("2010-yilda bosh vazir bo‘lgan konservatorlar yetakchisi kim?", "Devid Kemeron", "Boris Jonson", "Rishi Sunak", "Tereza Mey", "Devid Kemeron.")
t.B("2014-yil sentyabrdagi Shotlandiya referendumida necha foiz aholi mustaqillik uchun ovoz berdi?", "45%", "55%", "50%", "33%", "45%.")
t.B("Kemeron iste’fosidan keyin bosh vazir kim bo‘ldi?", "Tereza Mey", "Boris Jonson", "Gordon Braun", "Rishi Sunak", "Tereza Mey.")
t.B("2019-yil iyulda bosh vazir lavozimini kim egalladi?", "Boris Jonson", "Tereza Mey", "Rishi Sunak", "Kir Starmer", "Boris Jonson.")
t.B("2022-yil oktyabrda qirol Karl III kimni bosh vazir etib tayinladi?", "Rishi Sunak", "Kir Starmer", "Boris Jonson", "Liz Trass", "Rishi Sunak.")
t.B("2024-yilgi saylovdan keyin bosh vazir bo‘lgan leyboristlar yetakchisi kim?", "Kir Starmer", "Rishi Sunak", "Gordon Braun", "Entoni Bler", "Kir Starmer.")
t.B("Britaniya tarixidagi eng uzoq hukmronlik qilgan monarx kim?", "Qirolicha Yelizaveta II", "Qirolicha Viktoriya", "Karl III", "Georg VI", "Yelizaveta II (1952–2022), 70 yil.")
t.B("Ichki bozorni chet el raqobatidan himoya qilish siyosati nima deyiladi?", "proteksionizm", "neokonservatizm", "multikulturalizm", "globallashuv", "Proteksionizm.")
t.B("O‘zbekiston va Buyuk Britaniya o‘rtasida sheriklik va hamkorlik bitimi qachon imzolangan?", "2019-yil 31-oktyabrda", "2016-yil iyunda", "2020-yil 31-yanvarda", "1997-yilda", "2019-yil 31-oktyabr.")
t.NAT("1990-yillar boshida Britaniya iqtisodiyoti uzoq retsessiyada edi, Meyjor mustaqil kurs ishlab chiqa olmadi.", "1997-yilgi saylovlarda leyboristlar g‘olib chiqdi", "konservatorlar mutlaq g‘alaba qozondi", "Tetcher hokimiyatga qaytdi", "Britaniya YIdan chiqdi", "Leyboristlar g‘alabasi.")
t.NAT("2003-yilda Britaniya Iroqqa qarshi koalitsiyada AQSHning asosiy ittifoqchisi bo‘ldi.", "ko‘pchilik inglizlar urushga qarshi chiqib, tashqi ishlar vaziri Robin Kuk iste’foga chiqdi", "barcha inglizlar urushni qo‘llab-quvvatladi", "Bler darhol iste’foga chiqdi", "Britaniya NATOdan chiqdi", "Robin Kuk iste’fosi.")
t.NAT("2016-yilgi referendumda aholining 50% dan oshig‘i YIdan chiqish uchun ovoz berdi.", "Devid Kemeron iste’foga chiqib, Tereza Mey bosh vazir bo‘ldi", "Kemeron uchinchi muddatga qoldi", "Breksit bekor qilindi", "Shotlandiya mustaqil bo‘ldi", "Kemeron iste’fosi.")
t.NAT("2022-yilda Boris Jonson pandemiya taqiqlarini buzib ziyofat uyushtirganlikda ayblandi.", "Jonson bosh vazir va partiya yetakchisi lavozimlaridan iste’foga chiqdi", "Jonson qayta saylandi", "konservatorlar ko‘pchilikni oshirdi", "parlament tarqatildi", "Jonson iste’fosi.")
t.TF("London metrosi dunyodagi dastlabki metro hisoblanadi.", True, "To‘g‘ri.")
t.TF("Gordon Braun tashqi savdoda proteksionizm siyosatini qo‘llab-quvvatlagan.", False, "Noto‘g‘ri: u globallashuv tarafdori bo‘lib, proteksionizmga qarshi chiqqan.")
t.TF4([("XXI asr boshida Britaniyada ishsizlik va inflyatsiya o‘n yillikdagi eng past darajada edi.", True), ("Breksit shartlari parlament quyi palatasida uch marta muhokama qilindi.", True),
       ("Kir Starmer Rossiyaga qarshi sanksiyalarni kuchaytirish tarafdori.", True), ("2008-yilgi inqirozda Braunning harakatlari uning reytingini pasaytirdi.", False)],
      "4-noto‘g‘ri: uning qat’iy harakatlari reytingini oshirdi.")
t.MUL([("Bler hukumati 100 ga yaqin shifoxona va tibbiyot markazini sotishni e’lon qildi.", True),
       ("XX asrning ikkinchi yarmida Britaniya mustamlaka imperiyasi to‘liq tugatildi.", True),
       ("Shotlandiya 2014-yilgi referendum natijasida mustaqil bo‘ldi.", False)],
      "III noto‘g‘ri: faqat 45% mustaqillik uchun ovoz berdi, Shotlandiya ajralmadi.")
t.CHR("Bosh vazirlarni lavozimga kelish tartibida joylashtiring.", ["Entoni Bler", "Gordon Braun", "Devid Kemeron", "Tereza Mey", "Boris Jonson", "Rishi Sunak"],
      "1997 → 2007 → 2010 → 2016 → 2019 → 2022.")
t.MATCH("Bosh vazirlarni ular davridagi voqealar bilan moslashtiring.", ["Entoni Bler", "Devid Kemeron", "Tereza Mey", "Boris Jonson"],
        ["Iroqqa qarshi koalitsiyada qatnashish", "Breksit referendumi va’dasi", "Breksit shartlari parlamentda uch marta muhokama qilindi", "bosh vazirligi asosan pandemiyaga to‘g‘ri keldi", "Shotlandiya va Uels assambleyalari bekor qilindi"], 'abcd',
        "Bler – Iroq; Kemeron – referendum; Mey – Breksit shartlari; Jonson – pandemiya.")
t.VENN("Leyboristlar", "Konservatorlar",
       [("Entoni Bler va Gordon Braun", 1), ("Kir Starmer (2024)", 1),
        ("Devid Kemeron va Tereza Mey", 2), ("Boris Jonson va Rishi Sunak", 2),
        ("Britaniyaning yetakchi partiyalaridan biri", 3)],
       "Ikkalasi Britaniyaning yetakchi partiyalari.")
t.MAPN('britain', ['Shotlandiya', 'London', 'Uels', 'Irlandiya'], "2014-yil sentyabrda Buyuk Britaniyadan ajralib chiqish masalasida referendum o‘tkazilgan hudud xaritada qaysi raqamda?",
       "Shotlandiya.")

# 12-mavzu. Fransiya
t = Topic('y11j12', 11112); TOPICS['y11j12'] = t
t.B("Fransiya sotsialistik partiyasi yetakchisi qaysi prezident davrida iqtisodiy o‘sish sur’ati juda past bo‘lgan?", "Fransua Mitteran", "Jak Shirak", "Nikola Sarkozi", "Emmanuel Makron", "Fransua Mitteran.")
t.B("1995-yilgi prezidentlik saylovida kim g‘olib chiqdi?", "Jak Shirak", "Fransua Mitteran", "Nikola Sarkozi", "Fransua Olland", "Jak Shirak.")
t.B("La-Mansh bo‘g‘ozi ostidan o‘tgan tunnel qanday nomlanadi?", "Yevrotunnel", "Sen-Gotard tunneli", "Simplon tunneli", "Mont-Blan tunneli", "Yevrotunnel.")
t.B("Yevrotunnel qachon tantanali ravishda ochildi?", "1994-yil mayda", "1987-yilda", "1802-yilda", "2000-yilda", "1994-yil may.")
t.B("Yevrotunnel qurish g‘oyasi qachon taklif etilgan?", "1802-yilda", "1987-yilda", "1886-yilda", "1950-yilda", "1802-yilda.")
t.B("Yevrotunnel orqali Parijdan Londongacha qancha vaqtda yetib borish mumkin?", "2 soat-u 15 daqiqada", "5 soatda", "45 daqiqada", "1 kunda", "2 soat 15 daqiqa.")
t.B("2007-yilda Fransiya prezidenti etib kim saylandi?", "Nikola Sarkozi", "Fransua Olland", "Jak Shirak", "Emmanuel Makron", "Nikola Sarkozi.")
t.B("2012-yilda prezident bo‘lgan FSP lideri kim?", "Fransua Olland", "Nikola Sarkozi", "Fransua Mitteran", "Marin Le Pen", "Fransua Olland.")
t.B("2015-yil noyabrda qaysi shaharda terroristik akt sodir etilib, yuzdan ortiq kishi halok bo‘ldi?", "Parijda", "Marselda", "Lionda", "Nitsada", "Parijda.")
t.B("2017-yilgi saylovda g‘alaba qozongan «Olg‘a!» harakati vakili kim?", "Emmanuel Makron", "Marin Le Pen", "Fransua Olland", "Nikola Sarkozi", "Emmanuel Makron.")
t.B("2017-yilda prezidentlik saylovining ikkinchi turiga chiqib, 34% ga yaqin ovoz olgan kim?", "Marin Le Pen", "Fransua Olland", "Jak Shirak", "Nikola Sarkozi", "Milliy front vakili Marin Le Pen.")
t.B("Immigrantlar va ularning avlodlari Fransiya aholisining qancha qismini tashkil qiladi?", "20,9% ga yaqin", "5%", "50%", "2%", "20,9% ga yaqin.")
t.B("Fransiyada nechtadan ortiq masjid faoliyat yuritadi?", "2200 dan", "220 dan", "22 000 dan", "1000 dan", "2200 dan ortiq.")
t.B("Nyu-Yorkdagi Ozodlik haykalini yaratgan fransuz haykaltaroshi kim?", "Ogyust Bartoldi", "Ogyust Roden", "Gyustav Eyfel", "Antuan Vatto", "Ogyust Bartoldi.")
t.B("Madaniyatlar xilma-xilligini saqlab qolishga yo‘naltirilgan siyosat nima deyiladi?", "multikulturalizm", "proteksionizm", "neokonservatizm", "globallashuv", "Multikulturalizm.")
t.B("2025-yil martda Parijda O‘zbekiston va Fransiya qanday hujjat qabul qildi?", "Strategik sheriklik o‘rnatish to‘g‘risidagi qo‘shma deklaratsiya", "Erkin savdo bitimi", "Harbiy ittifoq shartnomasi", "Vizasiz rejim kelishuvi", "Strategik sheriklik to‘g‘risidagi qo‘shma deklaratsiya.")
t.NAT("Sharqiy Yevropada kommunistik rejimlar quladi, SSSR tarqaldi.", "sotsialistik qadriyatlar obro‘sizlanib, 1993-yilgi saylovda o‘ng kuchlar ko‘pchilik o‘ringa ega bo‘ldi", "sotsialistlar obro‘si oshdi", "Fransiya kommunistik davlatga aylandi", "o‘ng kuchlar tarqatildi", "O‘ng kuchlar g‘alabasi.")
t.NAT("Ilmiy-texnik inqilob shiddat bilan rivojlandi.", "elektronika va informatika o‘sib, metallurgiya va ko‘mir qazib chiqarish inqirozga yuz tutdi", "ko‘mir sanoati gullab-yashnadi", "temir yo‘llar yopildi", "Fransiya agrar mamlakatga aylandi", "Postindustrial jamiyat.")
t.NAT("Olland davrida migrantlar oqimi kuchayib, terroristik aktlar takrorlandi.", "Olland eng nufuzsiz prezident bo‘lib, 2017-yilgi saylovga nomzodini qo‘ymadi", "Olland ikkinchi muddatga saylandi", "migrantlar oqimi to‘xtadi", "Milliy front tarqatildi", "Olland nomzodini qo‘ymadi.")
t.NAT("Migrantlar soni ko‘payib, terrorizm xavfi kuchaydi.", "o‘ng Milliy front partiyasining obro‘si ortdi", "Milliy front tarqatildi", "multikulturalizm siyosati muvaffaqiyat qozondi", "immigratsiya to‘xtadi", "Milliy front obro‘si oshdi.")
t.TF("Fransiyada soatiga 250–300 km tezlikda yuradigan temir yo‘llar tarmog‘i bor.", True, "To‘g‘ri.")
t.TF("Yevrotunnel Germaniya bilan hamkorlikda qurilgan.", False, "Noto‘g‘ri: Angliya bilan hamkorlikda qurilgan.")
t.TF4([("Yevrotunnel qurilishida 13 ming ishchi va injener qatnashgan.", True), ("Ozodlik haykali 1886-yilda AQSHda rasman ochilgan.", True),
       ("Makron Germaniya bilan hamkorlikda YIni mustahkamlash tarafdori.", True), ("Sarkozi Fransiya sotsialistik partiyasi yetakchisi bo‘lgan.", False)],
      "4-noto‘g‘ri: Sarkozi o‘ng konservativ «Xalq harakati uchun ittifoq» partiyasi yetakchisi.")
t.MUL([("1996-yildan Fransiyada YIM o‘sish sur’ati va shaxsiy iste’mol oshdi.", True),
       ("Shirak Fransiyaga YI «yetakchisi» rolini qaytarishga intilgan.", True),
       ("Fransiyada multikulturalizm siyosati to‘liq muvaffaqiyat qozongan.", False)],
      "III noto‘g‘ri: multikulturalizm siyosati amalda barbod bo‘lgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["o‘ng kuchlar parlamentda ko‘pchilikni oldi", "Yevrotunnel ochildi", "Jak Shirak prezident bo‘ldi", "Sarkozi prezident bo‘ldi", "Olland prezident bo‘ldi", "Makron g‘alaba qozondi"],
      "1993 → 1994 → 1995 → 2007 → 2012 → 2017.")
t.MATCH("Prezidentlarni partiya/harakatlari bilan moslashtiring.", ["Fransua Mitteran", "Nikola Sarkozi", "Emmanuel Makron", "Marin Le Pen (nomzod)"],
        ["Fransiya sotsialistik partiyasi", "«Xalq harakati uchun ittifoq»", "«Olg‘a!» harakati", "Milliy front", "«Yashillar»"], 'abcd',
        "Mitteran – FSP; Sarkozi – Xalq harakati uchun ittifoq; Makron – Olg‘a!; Le Pen – Milliy front.")
t.VENN("Fransua Olland", "Emmanuel Makron",
       [("FSP lideri", 1), ("Fransiya tarixidagi eng nufuzsiz prezident", 1),
        ("«Olg‘a!» harakati vakili", 2), ("Ukrainaga yordamda Yevropada yetakchilikka intiladi", 2),
        ("Fransiya prezidenti bo‘lgan", 3)],
       "Ikkalasi Fransiya prezidentlari.")
t.MAPN('france', ['Parij', 'Lion', 'Marsel', 'Bordo'], "2015-yil noyabrda yuzdan ortiq kishi halok bo‘lgan terroristik akt sodir etilgan shahar xaritada qaysi raqamda?",
       "Parij.")

# 13-mavzu. Italiya
t = Topic('y11j13', 11113); TOPICS['y11j13'] = t
t.B("1993-yilgi referendumda Italiya aholisi qaysi saylov tizimidan voz kechdi?", "proporsional tizim", "majoritar tizim", "aralash tizim", "bilvosita saylov", "Proporsional tizim.")
t.B("Italiya kommunistik partiyasi qachon tarqalib ketdi?", "1991-yilda", "1993-yilda", "1989-yilda", "1996-yilda", "1991-yilda.")
t.B("1992-yil fevralda Italiyada qanday kampaniya boshlandi?", "«Halol qo‘llar»", "«Olg‘a, Italiya!»", "«Shimol ligasi»", "«Italiya mo‘jizasi»", "«Halol qo‘llar».")
t.B("«Halol qo‘llar» kampaniyasi davrida qaysi Italiya prezidenti iste’foga chiqdi?", "Franchesko Kossiga", "Serjo Mattarella", "Silvio Berluskoni", "Romano Prodi", "Franchesko Kossiga.")
t.B("«Halol qo‘llar» kampaniyasida jami necha kishi tergov ro‘yxatiga kiritildi?", "20 ming", "3 ming", "60 ming", "2 ming", "20 ming kishi.")
t.B("Ikki yil ichida poraxo‘rlikda ayblanib nechaga yaqin kishi qamoqqa olindi?", "uch mingga yaqin", "o‘n mingga yaqin", "uch yuzga yaqin", "yigirma mingga yaqin", "Uch mingga yaqin.")
t.B("1994-yilda «Shimol ligasi» va «Milliy alyans» asosida hukumatni kim shakllantirdi?", "Silvio Berluskoni", "Romano Prodi", "Massimo D’Alema", "Matteo Rensi", "Silvio Berluskoni.")
t.B("1996-yildan so‘l markazchilar koalitsiyasiga kim boshchilik qildi?", "Romano Prodi", "Silvio Berluskoni", "Massimo D’Alema", "Jorja Meloni", "Romano Prodi.")
t.B("Prodidan keyin bosh vazir lavozimini egallagan so‘l demokrat kim?", "Massimo D’Alema", "Matteo Rensi", "Silvio Berluskoni", "Franchesko Kossiga", "Massimo D’Alema.")
t.B("Urushdan keyingi ellik yil ichida Italiyada nechta hukumat almashdi?", "60 ta", "6 ta", "20 ta", "100 ta", "60 ta.")
t.B("Italiyaning davlat qarzi YIMga nisbatan qancha?", "130%", "13%", "50%", "300%", "130%.")
t.B("2014-yil fevraldan Italiya hukumatini kim boshqardi?", "Matteo Rensi", "Jorja Meloni", "Romano Prodi", "Silvio Berluskoni", "Matteo Rensi.")
t.B("Italiya tarixida Vazirlar Kengashi raisi bo‘lgan birinchi ayol kim?", "Jorja Meloni", "Angela Merkel", "Tereza Mey", "Marin Le Pen", "Jorja Meloni (2022).")
t.B("Italiya YIMining yillik o‘sishi 2024-yilda qancha bo‘ldi?", "0,7%", "4,66%", "10%", "2%", "0,7% (2022-yilda 4,66%).")
t.B("Mirziyoyevning Italiyaga tashrifi qachon bo‘ldi?", "2023-yil noyabrda", "2019-yilda", "2025-yil martda", "2022-yil oktyabrda", "2023-yil noyabr.")
t.NAT("«Halol qo‘llar» kampaniyasi hokimiyat yuqori qatlami va partiyalardagi ommaviy korrupsiyani ochib tashladi.", "1994-yilgi saylovlarda eski tizim qulab, yangi guruhlar oldingi maydonga chiqdi", "eski partiyalar mustahkamlandi", "korrupsiya kuchaydi", "mafiya hokimiyatga keldi", "Eski tizim quladi.")
t.NAT("Korrupsiyaga qarshi kurash e’lon qilgan Berluskonining o‘zi soliq qoidalarini buzganlikda ayblandi.", "u iste’foga chiqib, yangi hukumat partiyasizlardan tuzildi", "u umrbod bosh vazir bo‘ldi", "parlament tarqatilmadi va hukumat qoldi", "Italiya YIdan chiqdi", "Berluskoni iste’fosi.")
t.NAT("2000-yilgi mahalliy saylovlarda barcha shimoliy viloyatlarda o‘ng kuchlar g‘olib chiqdi.", "Massimo D’Alema iste’foga chiqdi", "D’Alema mustahkamlandi", "kommunistlar hokimiyatga keldi", "Prodi qaytib keldi va saylov bekor qilindi", "D’Alema iste’fosi.")
t.NAT("Rossiya–Ukraina urushi boshlandi, Meloni Rossiyaga qarshi qat’iy pozitsiya egalladi.", "Italiya iqtisodida muammolar paydo bo‘lib, YIM o‘sishi 4,66% dan 0,7% gacha tushdi", "YIM o‘sishi keskin oshdi", "davlat qarzi yo‘qoldi", "Italiya Rossiya bilan ittifoq tuzdi", "YIM o‘sishi pasaydi.")
t.TF("XX asr 90-yillarida Italiyada postindustrial jamiyat asoslari shakllandi.", True, "To‘g‘ri.")
t.TF("Italiya yuqori texnologik mahsulotlar ishlab chiqarishda dunyoda birinchi o‘rinda turadi.", False, "Noto‘g‘ri: bu sohada yetakchi davlatlardan ortda qolmoqda.")
t.TF4([("Italiyada kichik va o‘rta biznes korxonalarining asosiy qismi yoshlarga qarashli.", True), ("Rensi 2015-yildan ta’lim tizimini isloh qilishni boshladi.", True),
       ("Katolik cherkov 2000-yilda o‘nglarni qo‘llab-quvvatladi.", True), ("Italiyada hukumatlar barqaror bo‘lib, deyarli almashmagan.", False)],
      "4-noto‘g‘ri: siyosiy beqarorlik va hukumatlarning tez-tez almashishi an’anaga aylangan.")
t.MUL([("Italiya va O‘zbekiston strategik sheriklik munosabatlarini o‘rnatgan.", True),
       ("Urushdan keyingi iqtisodiy o‘sish «Italiya iqtisodiy mo‘jizasi» deb ataladi.", True),
       ("Berluskoni hukumati 1994-yildan 2000-yilgacha uzluksiz ishladi.", False)],
      "III noto‘g‘ri: hukumat faqat 1994-yil oxirigacha tura oldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Italiya kommunistik partiyasi tarqaldi", "«Halol qo‘llar» kampaniyasi boshlandi", "proporsional tizimdan voz kechish referendumi", "Berluskoni hukumati tuzildi", "Prodi koalitsiyasi hokimiyatga keldi", "Meloni Vazirlar Kengashi raisi bo‘ldi"],
      "1991 → 1992 → 1993 → 1994 → 1996 → 2022.")
t.MATCH("Siyosatchilarni faoliyati bilan moslashtiring.", ["Silvio Berluskoni", "Romano Prodi", "Matteo Rensi", "Jorja Meloni"],
        ["«Shimol ligasi» va «Milliy alyans» hukumati (1994)", "so‘l markazchilar koalitsiyasi (1996)", "soliqlarni pasaytirish va ta’lim islohoti (2014–2015)", "birinchi ayol Vazirlar Kengashi raisi (2022)", "Italiya prezidenti (1992)"], 'abcd',
        "Berluskoni – 1994; Prodi – 1996; Rensi – 2014; Meloni – 2022.")
t.VENN("Italiya 1990-yillarda", "Italiya XXI asrda",
       [("«Halol qo‘llar» kampaniyasi", 1), ("kommunistik partiya tarqaldi", 1),
        ("birinchi ayol hukumat rahbari", 2), ("davlat qarzi YIMning 130% i", 2),
        ("siyosiy beqarorlik va hukumatlar almashinuvi", 3)],
       "Ikkala davrda ham siyosiy beqarorlik kuzatilgan.")
t.MAPN('europe', ['Italiya', 'Fransiya', 'Ispaniya', 'Gretsiya'], "1992-yilda «Halol qo‘llar» kampaniyasi boshlangan mamlakat xaritada qaysi raqamda?",
       "Italiya.")
