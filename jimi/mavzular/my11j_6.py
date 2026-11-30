from qlib import Topic, PLACES, REG
TOPICS = {}

# 18-mavzu. Hindiston
t = Topic('y11j18', 11118); TOPICS['y11j18'] = t
t.B("1991-yilda tamil terrorchisi tomonidan o‘ldirilgan Hindiston bosh vaziri kim?", "Radjiv Gandi", "Indira Gandi", "Narasimha Rao", "Manmohan Singh", "Radjiv Gandi.")
t.B("1991-yildan bozor islohotlarining yangi bosqichini boshlagan hukumat rahbari kim?", "Narasimha Rao", "Atal Bihari Vajpayi", "Manmohan Singh", "Radjiv Gandi", "Narasimha Rao.")
t.B("Narasimha Rao hukumati qaysi valyutani devalvatsiya qildi?", "rupiya", "dollar", "kip", "lira", "Rupiya.")
t.B("Hindiston qaysi yildan g‘alla eksport qila boshladi?", "1992-yildan", "1991-yildan", "1998-yildan", "2004-yildan", "1992-yildan.")
t.B("1998-yil mart saylovidan so‘ng bosh vazir lavozimini kim egalladi?", "Atal Bihari Vajpayi", "Manmohan Singh", "Narasimha Rao", "Radjiv Gandi", "Atal Bihari Vajpayi.")
t.B("Vajpayi hukumati qaysi hududdagi musulmon separatizmini kuchsizlantirishga urindi?", "Kashmir", "Panjob", "Assam", "Bengaliya", "Kashmir.")
t.B("2000-yilda Hindistonning shimoli-g‘arbida nechta yangi shtat tashkil qilindi?", "uchta", "bitta", "beshta", "o‘nta", "Uchta.")
t.B("2004-yil may saylovlarida so‘llar bilan hamkorlikda qaysi partiya g‘olib chiqdi?", "Hindiston milliy kongressi", "Kommunistik partiya", "Musulmon ligasi", "Adolat partiyasi", "Hindiston milliy kongressi (HMK).")
t.B("2004-yildan Hindiston hukumatini kim boshqardi?", "Manmohan Singh", "Atal Bihari Vajpayi", "Narasimha Rao", "Radjiv Gandi", "Manmohan Singh.")
t.B("2023-yilda Hindiston YIM hajmi (XQP) bo‘yicha dunyoda nechanchi o‘ringa chiqdi?", "uchinchi", "birinchi", "beshinchi", "o‘ninchi", "Xitoy va AQSHdan keyin uchinchi.")
t.B("2024-yilda Hindiston kompyuter dasturlarini sotishdan qancha foyda oldi?", "150 milliard dollardan ortiq", "15 milliard dollar", "1,5 trillion dollar", "190 milliard dollar", "150 mlrd dollardan ortiq (2029-yilda 190 mlrd kutilmoqda).")
t.B("Kompyuter dasturlari sohasidagi yuqori malakali kadrlar soni bo‘yicha Hindiston nechanchi o‘rinda?", "AQSHdan keyin ikkinchi", "birinchi", "uchinchi", "Xitoydan keyin ikkinchi", "AQSHdan so‘ng ikkinchi.")
t.B("2025-yilga kelib Hindiston aholisi qanchadan oshdi?", "1 milliard 460 million", "1 milliard 140 million", "800 million", "2 milliard", "1 mlrd 460 mln kishidan.")
t.B("Hindistonda nechta qashshoq mavjud?", "230 million", "23 million", "460 million", "1 milliard", "230 million.")
t.B("Hindiston aholisining qancha qismi savodsiz?", "22% dan ortig‘i", "2% i", "50% i", "75% i", "22% dan ortig‘i.")
t.B("Qaysi shahar dunyoning eng yirik yuzta ilmiy-texnologik klasterlari qatoridan o‘rin olgan?", "Bangalor", "Karachi", "Dakka", "Kobul", "Bangalor (shuningdek Dehli, Chennay, Mumbay).")
t.B("Panjobdagi etnik muammo qaysi aholi guruhi bilan bog‘liq?", "sikhlar", "tamillar", "bengallar", "kashmirliklar", "Sikhlar.")
t.B("Janubiy Hindistonda qaysi xalq bilan bog‘liq etnik muammo bor?", "tamillar", "sikhlar", "bengallar", "uyg‘urlar", "Tamillar.")
t.B("2026-yilda Hindiston raqamli transformatsiya va IT sohasiga qancha mablag‘ ajratadi?", "85 milliard dollar", "8,5 milliard dollar", "850 milliard dollar", "150 milliard dollar", "85 milliard AQSH dollari.")
t.NAT("Jahon iqtisodiyotidagi tushkunlik sababli 1990-yillar boshida Hindistonda iqtisodiy o‘sish deyarli to‘xtadi.", "Narasimha Rao hukumati davlat sektorini qisqartirib, yirik korxonalarni xususiylashtirdi", "barcha korxonalar davlatlashtirildi", "Hindiston sotsialistik lagerga qo‘shildi", "islohotlar to‘xtatildi", "Bozor islohotlari.")
t.NAT("Vajpayi davrida iqtisodiyot yanada liberallashdi, yoshlar orasida ishsizlik o‘sdi.", "2004-yilgi saylovda Hindiston milliy kongressi so‘llar bilan hamkorlikda g‘olib chiqdi", "Vajpayi uchinchi marta saylandi", "ishsizlik yo‘qoldi", "Hindiston monarxiyaga aylandi", "HMK g‘alabasi.")
t.NAT("Hindiston ko‘p etnosli, ko‘p tilli, aholisi eng tez ko‘payayotgan mamlakat.", "etnik muammolar doimiy saqlanib qolmoqda", "etnik muammolar butunlay hal qilindi", "aholi kamaymoqda", "yagona til joriy etildi", "Etnik muammolar.")
t.NAT("Hindiston dunyoning yetakchi davlatlaridan biriga aylanishni maqsad qildi.", "yadro quroli va zamonaviy texnikaga ega kuchli armiya yaratildi", "Hindiston qurolsizlantirildi", "Hindiston xalqaro tashkilotlardan chiqdi", "armiya tarqatildi", "Kuchli armiya.")
t.TF("Hindiston yadro quroliga ega bo‘lgan kosmik davlat hisoblanadi.", True, "To‘g‘ri.")
t.TF("Hindiston BMT Xavfsizlik Kengashining doimiy a’zosi.", False, "Noto‘g‘ri: u doimiy a’zo bo‘lish uchun harakat qilmoqda.")
t.TF4([("Hindiston BRIKS va SHHT a’zosi.", True), ("Assamdagi etnik muammo bengallar bilan bog‘liq.", True),
       ("2000-yilda shimoli-g‘arbni rivojlantirish uchun birinchi marta maxsus vazirlik ta’sis etildi.", True), ("Hindiston tashqi siyosatida Markaziy Osiyoga e’tibor berilmaydi.", False)],
      "4-noto‘g‘ri: Markaziy Osiyo muhim o‘rin egallaydi, «Hindiston – Markaziy Osiyo» dialogi mavjud.")
t.MUL([("Vajpayi kabineti ko‘plab sohalarda davlat monopoliyasini bekor qildi.", True),
       ("2024-yilga kelib Hindiston «Nature Index» va «Global innovatsion indeks»da yuqori o‘rinlarga ko‘tarildi.", True),
       ("Hindiston yashash darajasi bo‘yicha Xitoydan ancha oldinda.", False)],
      "III noto‘g‘ri: yashash darajasi bo‘yicha Xitoydan ancha ortda.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Radjiv Gandi o‘ldirildi", "g‘alla eksporti boshlandi", "Vajpayi bosh vazir bo‘ldi", "uchta yangi shtat tashkil qilindi", "Manmohan Singh hukumati", "Hindiston YIM (XQP) bo‘yicha 3-o‘ringa chiqdi"],
      "1991 → 1992 → 1998 → 2000 → 2004 → 2023.")
t.MATCH("Rahbarlarni faoliyati bilan moslashtiring.", ["Narasimha Rao", "Atal Bihari Vajpayi", "Manmohan Singh", "Radjiv Gandi"],
        ["rupiya devalvatsiyasi va xususiylashtirish", "saylov islohotlari, Kashmir separatizmiga qarshi choralar", "HMK hukumati, mayda ishlab chiqaruvchilarni qo‘llab-quvvatlash", "1991-yilda tamil terrorchisi tomonidan o‘ldirilgan", "Hindiston mustaqilligini e’lon qilgan"], 'abcd',
        "Rao – islohotlar; Vajpayi – saylov islohotlari; Singh – HMK hukumati; R. Gandi – 1991.")
t.VENN("Vajpayi hukumati", "Manmohan Singh hukumati",
       [("Kashmir separatizmini kuchsizlantirish", 1), ("davlat monopoliyasini bekor qilish", 1),
        ("HMKning so‘llar bilan hamkorligi", 2), ("kamdaromad aholini oziq-ovqat bilan ta’minlashni yaxshilash va’dasi", 2),
        ("Hindiston Respublikasi hukumati", 3)],
       "Ikkalasi Hindiston hukumatlari.")
t.MAPN('india', ['Mumbay', 'Dehli', 'Kalkutta', 'Chennay'], "«Qashshoqlar va boylar shahri» deb ataladigan, ilmiy-texnologik klasterlardan biri bo‘lgan shahar xaritada qaysi raqamda?",
       "Mumbay.")

# 19-mavzu. Turkiya
t = Topic('y11j19', 11119); TOPICS['y11j19'] = t
t.B("Turkiyaga har yili nechta sayyoh keladi?", "40 milliondan ortiq", "4 million", "400 million", "10 million", "40 milliondan ortiq.")
t.B("Istanbul qaysi uch imperiyaning poytaxti bo‘lgan?", "Rim, Vizantiya, Usmoniylar", "Fors, Rim, Usmoniylar", "Saljuqiylar, Vizantiya, Usmoniylar", "Rim, Arab xalifaligi, Usmoniylar", "Rim, Vizantiya va Usmoniylar.")
t.B("Dunyoning yetti mo‘jizasidan qaysi biri Turkiya hududida joylashgan?", "Efesdagi Artemida ibodatxonasi", "Misr ehromlari", "Bobil osma bog‘lari", "Rodos kolossi", "Efesdagi Artemida ibodatxonasi (va Galikarnasdagi mavzoley).")
t.B("Turkiya qirg‘oqbo‘yi hududining uzunligi qancha?", "7 ming km dan ortiq", "700 km", "70 ming km", "2 ming km", "7 ming km dan ortiq.")
t.B("1993-yilda to‘satdan vafot etgan Turkiya prezidenti kim?", "Turgut O‘zal", "Sulaymon Demirel", "Ahmed Nejdet Sezar", "Byulent Ejevit", "Turgut O‘zal.")
t.B("1993-yilda Turgut O‘zal o‘rniga prezident etib kim saylandi?", "Sulaymon Demirel", "Najmiddin Erbakan", "Mesut Yilmaz", "Rejep Tayyip Erdo‘g‘an", "Sulaymon Demirel.")
t.B("1993-yildan hukumatni boshqargan «To‘g‘ri yo‘l» partiyasi yetakchisi kim?", "Tansu Chiller", "Mesut Yilmaz", "Byulent Ejevit", "Ahmet Dovuto‘g‘li", "Tansu Chiller.")
t.B("«Siyosiy islom» asoschisi, Erdo‘g‘anning ustozi hisoblangan siyosatchi kim?", "Najmiddin Erbakan", "Sulaymon Demirel", "Turgut O‘zal", "Fatxulloh Gulen", "Najmiddin Erbakan.")
t.B("Erbakan bosh vazirlikdan ozod etilgach, uning o‘rniga kim tayinlandi?", "Mesut Yilmaz", "Tansu Chiller", "Byulent Ejevit", "Ahmed Nejdet Sezar", "OVP yetakchisi Mesut Yilmaz.")
t.B("2000-yilda Turkiya prezidenti etib kim saylandi?", "Ahmed Nejdet Sezar", "Sulaymon Demirel", "Rejep Tayyip Erdo‘g‘an", "Turgut O‘zal", "Ahmed Nejdet Sezar.")
t.B("1999-yilgi saylovda g‘alaba qozongan Demokratik so‘l partiya yetakchisi kim?", "Byulent Ejevit", "Mesut Yilmaz", "Tansu Chiller", "Najmiddin Erbakan", "Byulent Ejevit.")
t.B("R. Erdo‘g‘an asos solgan partiya qanday nomlanadi?", "«Adolat va taraqqiyot» partiyasi", "«Ona vatan» partiyasi", "«To‘g‘ri yo‘l» partiyasi", "Demokratik so‘l partiya", "«Adolat va taraqqiyot» partiyasi (ATP).")
t.B("Parlament Erdo‘g‘anni qachon bosh vazir lavozimiga tasdiqladi?", "2003-yil martda", "2002-yilda", "2014-yilda", "2007-yilda", "2003-yil mart.")
t.B("2007-yildan qaysi o‘ta millatchi yashirin tashkilot bo‘yicha tergov boshlandi?", "«Ergenekon»", "«Nurchilar»", "«Hizbulloh»", "«Kulrang bo‘rilar»", "«Ergenekon».")
t.B("Turkiyada prezident qachon birinchi marta bevosita xalq tomonidan saylandi?", "2014-yilda", "2012-yilda", "2017-yilda", "2003-yilda", "2014-yilda.")
t.B("2014-yildan so‘ng bosh vazir lavozimini kim egalladi?", "Ahmet Dovuto‘g‘li", "Byulent Ejevit", "Mesut Yilmaz", "Tansu Chiller", "Ahmet Dovuto‘g‘li.")
t.B("Turkiya hukumati 2016-yilgi isyonni tashkil qilishda kimni aybladi?", "Fatxulloh Gulen", "Najmiddin Erbakan", "Mesut Yilmaz", "Ahmet Dovuto‘g‘li", "AQSHda yashayotgan Fatxulloh Gulen.")
t.B("Qaysi yilgi referendumda bosh vazir lavozimi bekor qilindi?", "2017-yilgi", "2012-yilgi", "2014-yilgi", "2018-yilgi", "2017-yil.")
t.B("Turkiya XVF oldidagi barcha qarzlarini qachon uzdi?", "2013-yilda", "2008-yilda", "2002-yilda", "2023-yilda", "2013-yilda.")
t.B("Sh. Mirziyoyev Turkiyaga qachon rasmiy tashrif bilan bordi?", "2024-yil 6-iyunda", "2017-yilda", "2018-yil sentyabrda", "2023-yil noyabrda", "2024-yil 6-iyun.")
t.B("Jinoyatchini javobgarlikka tortish uchun bir davlatdan boshqasiga berish nima deyiladi?", "ekstraditsiya", "deportatsiya", "devalvatsiya", "ratifikatsiya", "Ekstraditsiya.")
t.NAT("1995-yil oxiridagi saylov jamiyatda islom ta’siri o‘sganini ko‘rsatdi va hukumatni islomiy guruhlar vakili boshqardi.", "armiya rahbariyati prezidentni ogohlantirib, Erbakan bosh vazirlikdan ozod etildi", "armiya islomiy hukumatni qo‘llab-quvvatladi", "Erbakan prezident bo‘ldi", "parlament tarqatilib, monarxiya tiklandi", "Erbakan ozod etildi.")
t.NAT("2016-yilda harbiylar davlat to‘ntarishiga urindi.", "isyon bostirilib, 2018-yilgacha favqulodda holat e’lon qilindi", "harbiylar hokimiyatni egalladi", "Erdo‘g‘an iste’foga chiqdi", "Turkiya NATOdan chiqdi", "Favqulodda holat.")
t.NAT("Liraning qadrsizlanishi, Suriyadagi urush, migrantlar muammosi iqtisodiy ishonchga salbiy ta’sir ko‘rsatdi.", "Turkiyada moliyaviy beqarorlik yuzaga keldi", "lira dunyodagi eng barqaror valyutaga aylandi", "inflyatsiya yo‘qoldi", "migrantlar soni nolga tushdi", "Moliyaviy beqarorlik.")
t.NAT("Erdo‘g‘an moliya vazirining makroiqtisodiy siyosatini qo‘llab-quvvatladi.", "2002–2012-yillarda YIMning real o‘sishi 64% ni tashkil qildi", "YIM ikki barobar qisqardi", "Turkiya XVFdan yangi qarz oldi", "sanoat yopildi", "YIM 64% o‘sdi.")
t.TF("Istanbul Yevropa va Osiyoda joylashgan dunyodagi yagona shahar.", True, "To‘g‘ri.")
t.TF("Turkiya qirg‘oqlari faqat ikki dengiz bilan chegaralangan.", False, "Noto‘g‘ri: to‘rtta — Qora, Marmar, Egey va O‘rtayer dengizlari.")
t.TF4([("2016-yilda Istanbuldagi prezident qarorgohini F-16 samolyotlari bombardimon qildi.", True), ("Turkiya prokuraturasi «Nurchilar» tashkilotini konstitutsiyaga xilof deb topdi.", True),
       ("2017-yildan so‘ng O‘zbekiston–Turkiya savdo hajmi 2,5 barobar oshdi.", True), ("2008-yilda Turkiya XVF bilan yangi qarz shartnomasini imzoladi.", False)],
      "4-noto‘g‘ri: 2008-yilda Turkiya yangi qarz shartnomasini rad etdi.")
t.MUL([("1991-yilgi saylovda parlamentga OVP, SDP va TYP vakillari kirdi.", True),
       ("2018-yilgi muddatidan oldingi prezidentlik saylovida Erdo‘g‘an yana g‘olib chiqdi.", True),
       ("2015-yilgi parlament saylovidan keyin ATP hukmron partiya maqomini mustahkamladi.", False)],
      "III noto‘g‘ri: 2015-yilgi saylovda ATP hukmron partiya maqomidan mahrum bo‘ldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Turgut O‘zal vafot etdi", "Byulent Ejevit bosh vazir bo‘ldi", "Erdo‘g‘an bosh vazir etib tasdiqlandi", "Erdo‘g‘an birinchi bor xalq tomonidan prezident saylandi", "harbiy to‘ntarishga urinish", "bosh vazir lavozimi bekor qilindi"],
      "1993 → 1999 → 2003 → 2014 → 2016 → 2017.")
t.MATCH("Siyosatchilarni partiyalari bilan moslashtiring.", ["Tansu Chiller", "Mesut Yilmaz", "Byulent Ejevit", "Rejep Tayyip Erdo‘g‘an"],
        ["«To‘g‘ri yo‘l» partiyasi", "«Ona vatan» partiyasi", "Demokratik so‘l partiya", "«Adolat va taraqqiyot» partiyasi", "«Ergenekon»"], 'abcd',
        "Chiller – TYP; Yilmaz – OVP; Ejevit – DSP; Erdo‘g‘an – ATP.")
t.VENN("Turkiya 1990-yillarda", "Turkiya XXI asrda",
       [("Tansu Chiller hukumati", 1), ("Erbakan bosh vazirlikdan ozod etildi", 1),
        ("prezident xalq tomonidan to‘g‘ridan to‘g‘ri saylanmoqda", 2), ("bosh vazir lavozimi bekor qilindi", 2),
        ("armiya va islomiy guruhlar o‘rtasidagi ziddiyat", 3)],
       "Ikkala davrda ham armiya va islomiy guruhlar o‘rtasida ziddiyat bo‘lgan.")
t.MAPN('turkiya', ['Istanbul', 'Anqara', 'Ko‘nya', 'Malatya'], "Rim, Vizantiya va Usmoniylar imperiyalarining poytaxti bo‘lgan, Yevropa va Osiyoda joylashgan shahar xaritada qaysi raqamda?",
       "Istanbul.")
