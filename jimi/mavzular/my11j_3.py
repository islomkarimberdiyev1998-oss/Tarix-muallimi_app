from qlib import Topic, PLACES, REG
TOPICS = {}

# 7-mavzu. Markaziy Osiyo davlatlari
t = Topic('y11j7', 11107); TOPICS['y11j7'] = t
t.B("Qozog‘iston o‘z mustaqilligini qachon e’lon qilgan?", "1991-yil 16-dekabrda", "1991-yil 31-avgustda", "1991-yil 9-sentyabrda", "1991-yil 26-oktyabrda", "1991-yil 16-dekabr.")
t.B("Qozog‘istonning birinchi prezidenti kim?", "Nursulton Nazarboyev", "Qosim-Jomart Toqayev", "Asqar Akayev", "Saparmurod Niyozov", "Nursulton Nazarboyev.")
t.B("Qozog‘iston milliy valyutasi qanday nomlanadi?", "tenge", "som", "manat", "somoni", "Tenge (1993-yil noyabr).")
t.B("1998-yildan «Ostona» deb atala boshlagan shahar oldin qanday nomlangan?", "Oqmola", "Olmaota", "Qarag‘anda", "Chimkent", "Oqmola.")
t.B("Qozog‘istonda nechaga yaqin etno-madaniy birlashma faoliyat yuritadi?", "820", "130", "22", "100", "820 ga yaqin.")
t.B("2022-yil yanvardagi namoyishlardan keyin vaziyatni qaysi tashkilot qo‘shinlari tinchlantirdi?", "Kollektiv xavfsizlik shartnomasi tashkiloti (ODKB)", "NATO", "SHHT", "BMT", "ODKB qo‘shinlari.")
t.B("2022-yilda Qozog‘istonda qanday konsepsiya e’lon qilindi?", "«Yangi Qozog‘iston»", "«Markaziy Osiyo — 2040»", "«Qozog‘iston — 2050»", "«Ostona yo‘li»", "«Yangi Qozog‘iston».")
t.B("Turkmaniston mustaqilligi uchun referendum qachon o‘tkazilgan?", "1991-yil 26-oktyabrda", "1991-yil 16-dekabrda", "1991-yil 31-avgustda", "1999-yilda", "1991-yil 26-oktyabr.")
t.B("1999-yildan umrbod davlat boshlig‘i bo‘lgan Turkmaniston rahbari kim?", "Saparmurod Niyozov", "Gurbanguli Berdimuhamedov", "Serdar Berdimuhamedov", "Emomali Rahmonov", "Saparmurod Niyozov.")
t.B("2022-yilda Turkmaniston prezidenti etib kim saylandi?", "Serdar Berdimuhamedov", "Gurbanguli Berdimuhamedov", "Saparmurod Niyozov", "Qosim-Jomart Toqayev", "Serdar Berdimuhamedov.")
t.B("Tojikiston o‘z mustaqilligini qachon e’lon qilgan?", "1991-yil 9-sentyabrda", "1991-yil 31-avgustda", "1994-yilda", "1997-yilda", "1991-yil 9-sentyabr.")
t.B("Tojikistondagi fuqarolar urushi qaysi yillarda bo‘lgan?", "1992–1997-yillarda", "1991–1994-yillarda", "1994–2000-yillarda", "1990–1992-yillarda", "1992–1997.")
t.B("Tojikistondagi fuqarolar urushida taxminan necha kishi halok bo‘lgan?", "150 ming", "15 ming", "1,5 million", "50 ming", "Taxminan 150 ming.")
t.B("1994-yilda Tojikiston prezidenti etib kim saylangan?", "Emomali Rahmonov", "Asqar Akayev", "Saparmurod Niyozov", "Kurmanbek Bakiyev", "Emomali Rahmonov.")
t.B("Qirg‘iziston o‘z mustaqilligini qachon e’lon qilgan?", "1991-yil 31-avgustda", "1991-yil 9-sentyabrda", "1991-yil 16-dekabrda", "1991-yil 26-oktyabrda", "1991-yil 31-avgust.")
t.B("2005-yildagi «Lolalar inqilobi» natijasida Qirg‘izistonda hokimiyatga kim keldi?", "Kurmanbek Bakiyev", "Asqar Akayev", "Almazbek Atambayev", "Sadir Japarov", "Kurmanbek Bakiyev.")
t.B("Qirg‘iziston oltin qazib chiqarishda MDHda nechanchi o‘rinda?", "uchinchi", "birinchi", "ikkinchi", "beshinchi", "Rossiya va O‘zbekistondan keyin uchinchi.")
t.B("Davlat ixtiyoriga qaytarilgan Qirg‘izistondagi yirik oltin koni qaysi?", "Qumtor", "Muruntov", "Qalmoqqir", "Zarafshon", "Qumtor.")
t.B("2020-yilda O‘zbekiston qaysi tashkilotga raislik qildi?", "MDH", "SHHT", "BMT", "TDT", "MDH.")
t.NAT("Qozog‘istonda Nazarboyev iste’fodan keyin ham davlat ishlariga aralashdi, Toqayev saylangach norozilik kuchaydi.", "2022-yil yanvarda yirik namoyishlar bo‘lib, yuzlab odamlar jabrlandi", "Nazarboyev qayta prezident bo‘ldi", "Qozog‘iston MDHdan chiqdi", "konstitutsiya bekor qilindi", "2022-yil yanvar namoyishlari.")
t.NAT("Turkmanistonda tabiiy gazning juda katta zaxirasi bor.", "ko‘plab mamlakatlar va transmilliy korporatsiyalar jalb qilindi", "gaz qazib olish taqiqlandi", "Turkmaniston gazni import qila boshladi", "iqtisodiyot butunlay to‘xtadi", "Korporatsiyalar jalb qilindi.")
t.NAT("Tojikistonda mustaqillikdan keyin mahalliy elitalar o‘rtasida hokimiyat uchun kurash boshlandi.", "1992–1997-yillarda fuqarolar urushi bo‘lib, katta iqtisodiy zarar ko‘rildi", "mamlakat tinch rivojlandi", "Tojikiston Rossiyaga qo‘shildi", "hokimiyat bir partiyaga o‘tdi va urush bo‘lmadi", "Fuqarolar urushi.")
t.NAT("Sadir Japarov referendum orqali prezident vakolatlarini kengaytirdi.", "keng miqyosli islohotlar amalga oshib, iqtisodiy o‘sish boshlandi", "parlament ta’siri kuchaydi", "Qumtor xorijga sotildi", "Qirg‘iziston MDHdan chiqdi", "Islohotlar va o‘sish.")
t.TF("Qozog‘istonda MDHda yagona uyg‘ur, koreys va nemis teatrlari ishlab turibdi.", True, "To‘g‘ri.")
t.TF("Turkmaniston iqtisodi mustaqillik yillarida inqirozsiz rivojlangan.", False, "Noto‘g‘ri: 1998-yilda YIM 1991-yilga nisbatan ikki barobar kamaygan.")
t.TF4([("Qozog‘iston iqtisodiyotining asosiy sohalari neft, gaz va metallurgiya.", True), ("Tojikiston tog‘li o‘lka bo‘lgani uchun gidroenergetika imkoniyatlari katta.", True),
       ("2011-yilda Almazbek Atambayev Qirg‘iziston prezidenti etib saylandi.", True), ("Q. J. Toqayev 2029-yilgi saylovda nomzodini qo‘yishini aytgan.", False)],
      "4-noto‘g‘ri: u nomzodini qo‘ymasligini bildirgan.")
t.MUL([("2018-yil 12-dekabrda BMT «Ma’rifat va diniy bag‘rikenglik» rezolyutsiyasini qabul qildi.", True),
       ("2021-yil 18-mayda Orolbo‘yini ekologik innovatsiyalar hududiga aylantirish rezolyutsiyasi qabul qilindi.", True),
       ("Tojikiston SHHT va KXShTga a’zo emas.", False)],
      "III noto‘g‘ri: Tojikiston SHHT va KXShTga qo‘shilgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["tenge muomalaga kiritildi", "Emomali Rahmonov prezident bo‘ldi", "Ostona nomi berildi", "«Lolalar inqilobi»", "Nazarboyev iste’foga chiqdi", "«Yangi Qozog‘iston» konsepsiyasi"],
      "1993 → 1994 → 1998 → 2005 → 2019 → 2022.")
t.MATCH("Rahbarlarni davlatlari bilan moslashtiring.", ["Nursulton Nazarboyev", "Saparmurod Niyozov", "Emomali Rahmonov", "Asqar Akayev"],
        ["Qozog‘iston", "Turkmaniston", "Tojikiston", "Qirg‘iziston", "Ozarbayjon"], 'abcd',
        "Nazarboyev – Qozog‘iston; Niyozov – Turkmaniston; Rahmonov – Tojikiston; Akayev – Qirg‘iziston.")
t.VENN("Qozog‘iston", "Qirg‘iziston",
       [("820 ga yaqin etno-madaniy birlashma", 1), ("poytaxt Oqmolaga ko‘chirilgan", 1),
        ("«Lolalar inqilobi»", 2), ("Qumtor oltin koni", 2),
        ("1991-yilda mustaqillik e’lon qilingan", 3)],
       "Ikkalasi 1991-yilda mustaqillikni e’lon qilgan.")
t.MAPMATCH('tsent', ['Astana', 'Ashxobod', 'Dushanbe', 'Bishkek'],
           ["1998-yildan «Ostona» deb atalgan Qozog‘iston poytaxti", "1999-yildan umrbod rahbar bo‘lgan Niyozov davlati poytaxti", "1992–1997-yillarda fuqarolar urushi bo‘lgan davlat poytaxti", "Qumtor oltin koni joylashgan davlat poytaxti"],
           "1 – Ostona; 2 – Ashxobod; 3 – Dushanbe; 4 – Bishkek.")

# 8-mavzu. G‘arb mamlakatlarida integratsiya
t = Topic('y11j8', 11108); TOPICS['y11j8'] = t
t.B("Yevropa Ittifoqi nechta davlatni birlashtiradi?", "27 ta", "15 ta", "29 ta", "25 ta", "27 ta.")
t.B("YI aholisi qanchadan ortiq?", "448 milliondan", "300 milliondan", "1 milliarddan", "100 milliondan", "448 mln dan ortiq (dunyo aholisining 6% ga yaqini).")
t.B("YI shiori qanday?", "«Xilma-xillik birligi»", "«Erkinlik, Tenglik, Birodarlik»", "«Birlikda kuch»", "«Yagona Yevropa»", "«Xilma-xillik birligi».")
t.B("YI a’zolari soni qachon 15 taga yetdi?", "1996-yilda", "2002-yilda", "1993-yilda", "2004-yilda", "1996-yilda.")
t.B("2002-yilda YIga o‘nta yangi a’zo qaysi shaharda taklif qilindi?", "Kopengagenda", "Bryusselda", "Maastrixtda", "Lyuksemburgda", "Kopengagen (Daniya).")
t.B("Yangi a’zolarga ichki muammolarini hal qilish uchun YI qancha subsidiya ajratdi?", "1 milliard yevro", "54 milliard yevro", "100 million yevro", "10 milliard yevro", "1 mlrd yevro.")
t.B("Yagona Yevropa fuqaroligini ta’minlagan shartnoma qaysi?", "Maastrixt shartnomasi", "Shengen shartnomasi", "Parij shartnomasi", "Rim shartnomasi", "Maastrixt shartnomasi (1993).")
t.B("Yagona valyuta — yevro qachon joriy qilingan?", "2002-yilda", "1993-yilda", "1999-yilda", "1985-yilda", "2002-yilda.")
t.B("2025-yildan Shengen zonasi nechta davlatdan iborat?", "29 ta", "27 ta", "15 ta", "25 ta", "29 ta.")
t.B("YI tinchlik bo‘yicha Nobel mukofotiga qachon sazovor bo‘lgan?", "2012-yilda", "2002-yilda", "1993-yilda", "2020-yilda", "2012-yilda.")
t.B("YI shtab-kvartirasi qayerda joylashgan?", "Bryusselda", "Strasburgda", "Parijda", "Berlinda", "Bryussel (Belgiya).")
t.B("Buyuk Britaniyaning YIdan chiqish referendumi qachon bo‘lgan?", "2016-yil iyunda", "2020-yil yanvarda", "2012-yilda", "2002-yilda", "2016-yil iyun.")
t.B("Buyuk Britaniyaning YIga a’zoligi qachon to‘xtatildi?", "2020-yil 31-yanvarda", "2016-yil iyunda", "2019-yilda", "2022-yilda", "2020-yil 31-yanvar.")
t.B("YI — Markaziy Osiyo birinchi sammiti qachon va qayerda o‘tdi?", "2025-yil aprelda Samarqandda", "2022-yilda Ostonada", "2023-yilda Cho‘ponotada", "2023-yilda Lyuksemburgda", "2025-yil aprel, Samarqand.")
t.B("So‘nggi yetti yilda YI va Markaziy Osiyo tovar ayirboshlash hajmi qancha bo‘ldi?", "54 milliard yevro", "1 milliard yevro", "448 milliard yevro", "5 milliard yevro", "54 mlrd yevro.")
t.B("Toshkentda qaysi bankning ofisini ochish to‘g‘risida bitim imzolandi?", "Yevropa investitsiya banki", "Jahon banki", "Osiyo taraqqiyot banki", "Xalqaro valyuta fondi", "Yevropa investitsiya banki.")
t.NAT("1993-yilda Maastrixt shartnomasi kuchga kirdi.", "YI fuqarolari vizasiz istalgan a’zo mamlakatda yashab, mahalliy saylovlarda qatnasha oldi", "chegaralar yopildi", "yevro bekor qilindi", "YI tarqatildi", "Yagona Yevropa fuqaroligi.")
t.NAT("YIda Germaniya va Fransiyaning siyosiy bosimidan norozilik kuchaydi.", "2016-yilda Buyuk Britaniyada YIdan chiqish uchun ovoz berildi", "Germaniya YIdan chiqdi", "Fransiya yetakchilikdan voz kechdi", "YI kengayishi to‘xtadi", "Breksit referendumi.")
t.NAT("2022-yil fevralda Rossiya va Ukraina o‘rtasida keng miqyosli urush boshlandi.", "YI Ukrainaga yordam ko‘rsatib, Rossiyaga qarshi keng miqyosli sanksiyalar e’lon qildi", "YI Rossiyani qo‘llab-quvvatladi", "YI betaraf qoldi", "YI Rossiya bilan ittifoq tuzdi", "Sanksiyalar.")
t.NAT("2025-yil aprelda Samarqandda YI — Markaziy Osiyo sammiti bo‘ldi.", "ikki mintaqa munosabatlarini strategik hamkorlik darajasiga ko‘tarishga kelishildi", "aloqalar uzildi", "YI Markaziy Osiyoga sanksiya qo‘ydi", "sammit natijasiz tugadi", "Strategik hamkorlik.")
t.TF("Har kuni 3,5 milliondan ortiq odam YI ichki chegaralarini hujjatsiz kesib o‘tadi.", True, "To‘g‘ri.")
t.TF("Buyuk Britaniya 2002-yilda yevroni o‘z valyutasi sifatida qabul qilgan.", False, "Noto‘g‘ri: yevro Buyuk Britaniyadan tashqari joriy qilingan.")
t.TF4([("Kanar orollari YIning dengizorti hududlariga kiradi.", True), ("2002-yildagi Kopengagen uchrashuvida Turkiyaning a’zoligi hal qilinmadi.", True),
       ("Yevroparlamentga to‘g‘ridan to‘g‘ri saylovlar o‘tkaziladi.", True), ("Yevro 1979–1998-yillarda naqd pul sifatida muomalada bo‘lgan.", False)],
      "4-noto‘g‘ri: bu davrda Yevropa valyuta birligi (ECU) qo‘llanilgan, yevro 2002-yildan.")
t.MUL([("YI pandemiyani ommaviy emlash va milliy sog‘liqni saqlash tizimlarini qo‘llab-quvvatlash orqali yengdi.", True),
       ("1985-yilda Shengen shartnomasi imzolangan.", True),
       ("YI iqtisodiy birikmadan siyosiy tashkilotga aylanmagan.", False)],
      "III noto‘g‘ri: umumiy institutlarga ega siyosiy tashkilot darajasiga yetgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Shengen shartnomasi imzolandi", "Maastrixt shartnomasi kuchga kirdi", "YI a’zolari 15 taga yetdi", "yevro joriy qilindi", "YI Nobel tinchlik mukofotini oldi", "Breksit referendumi"],
      "1985 → 1993 → 1996 → 2002 → 2012 → 2016.")
t.MATCH("Atamalarni izohi bilan moslashtiring.", ["Sanksiya", "Subsidiya", "Restrukturizatsiya", "Shengen zonasi"],
        ["aybdorni jazolashga qaratilgan chora", "moliyaviy yoki moddiy yordam", "qarz to‘lash shartlarini qayta ko‘rib chiqish", "ichki chegaralarda pasport talab qilinmaydigan hudud", "yagona valyuta"], 'abcd',
        "Sanksiya – jazo chorasi; subsidiya – yordam; restrukturizatsiya – qarz shartlari; Shengen – vizasiz hudud.")
t.VENN("Yevropa Ittifoqi", "Shengen zonasi",
       [("27 ta davlat", 1), ("yagona Yevropa fuqaroligi", 1),
        ("29 ta davlat (2025)", 2), ("ichki chegaralarda pasport talab qilinmaydi", 2),
        ("Yevropa integratsiyasining namunasi", 3)],
       "Ikkalasi Yevropa integratsiyasi namunasi.")
t.MAPMATCH('eurasia', ['Bryussel', 'Kopengagen', 'Astana', 'Samarqand'],
           ["YI shtab-kvartirasi joylashgan shahar", "2002-yilda YIga o‘nta yangi a’zo taklif qilingan shahar", "2022-yilda YI — MO oliy darajadagi uchrashuvi o‘tgan shahar", "2025-yil aprelda YI — MO birinchi sammiti o‘tgan shahar"],
           "1 – Bryussel; 2 – Kopengagen; 3 – Ostona; 4 – Samarqand.")

# 9-mavzu. Amerika Qo‘shma Shtatlari
t = Topic('y11j9', 11109); TOPICS['y11j9'] = t
t.B("B. Klinton davrida AQSHni ijtimoiy davlatga aylantirish siyosati qanday nom olgan?", "«yangi iqtisodiy falsafa»", "«yangi kurs»", "«Pauell doktrinasi»", "«Amerikaning buyukligi»", "«Yangi iqtisodiy falsafa».")
t.B("2007–2008-yillarda AQSH moliya sektorida boshlangan inqiroz 2009-yilga kelib nimaga aylandi?", "global retsessiyaga", "Buyuk depressiyaga", "savdo urushiga", "pandemiyaga", "Dunyo miqyosidagi global retsessiyaga.")
t.B("2009-yilda dunyoda ishsizlar soni qanchaga yaqinlashdi?", "200 million", "20 million", "2 milliard", "50 million", "200 mln ga yaqin.")
t.B("1992-yilgi saylovda Jorj Bushni kim yutdi?", "Bill Klinton", "Barak Obama", "Donald Tramp", "Jozef Bayden", "Yosh demokrat Bill Klinton.")
t.B("Barak Obama AQSHning nechanchi prezidenti?", "44-prezidenti", "43-prezidenti", "45-prezidenti", "47-prezidenti", "44-prezidenti.")
t.B("AQSH tarixidagi yagona qora tanli prezident kim?", "Barak Obama", "Bill Klinton", "Jozef Bayden", "Kolin Pauell", "Barak Obama (2009–2017).")
t.B("2016-yilgi prezidentlik saylovida qaysi demokrat nomzod yutqazdi?", "Hillari Klinton", "Jozef Bayden", "Barak Obama", "Bill Klinton", "Hillari Klinton.")
t.B("Barak Obama Nobel tinchlik mukofotini qachon oldi?", "2009-yilda", "2012-yilda", "2016-yilda", "2001-yilda", "2009-yilda.")
t.B("2001-yil 11-sentyabrdagi teraktlarda nechtadan ortiq odam halok bo‘lgan?", "3000 dan", "300 dan", "30 000 dan", "1000 dan", "3000 dan ortiq.")
t.B("Bayden hukumati tashqi siyosatda qaysi doktrinaga amal qilishini bildirdi?", "Pauell doktrinasi", "Monro doktrinasi", "Trumen doktrinasi", "Bush doktrinasi", "Pauell doktrinasi.")
t.B("AQSH qo‘shinlari Afg‘onistondan qachon olib chiqildi?", "2021-yil 31-avgustda", "2014-yilda", "2001-yilda", "2025-yilda", "2021-yil 31-avgust.")
t.B("Bayden davrida AQSH Ukrainaga qancha harbiy yordam ko‘rsatdi?", "66,5 milliard dollardan ko‘proq", "6,5 milliard dollar", "100 million dollar", "1 trillion dollar", "66,5 mlrd dollardan ko‘proq.")
t.B("2025-yil martda AQSH–Rossiya va AQSH–Ukraina muzokaralari qayerda boshlandi?", "Ar-Riyodda", "Istanbulda", "Jenevada", "Minskda", "Ar-Riyod (Saudiya Arabistoni).")
t.B("2025-yil may oyida AQSH va Xitoy tariflarni kamaytirishga qayerda kelishdi?", "Jenevada", "Ar-Riyodda", "Pekinda", "Vashingtonda", "Jeneva.")
t.B("Kelishuvga ko‘ra AQSH Xitoy tovarlariga boj to‘lovini qanchaga pasaytirdi?", "145% dan 30% ga", "125% dan 10% ga", "100% dan 50% ga", "30% dan 10% ga", "145% dan 30% ga.")
t.B("2025-yil 22-iyunda AQSH Eronning qaysi hududlaridagi zavodlarni bombardimon qildi?", "Fordo va Natanz", "Tehron va Isfahon", "Tabriz va Mashhad", "Sheroz va Qum", "Fordo va Natanz.")
t.B("Markaziy Osiyo va AQSH yetakchilarining birinchi sammiti qaysi formatda o‘tgan?", "«C5+1»", "«G7»", "«BRIKS»", "«MO–YI»", "«C5+1» (2023).")
t.NAT("2007–2008-yillarda AQSH moliya sektorida inqiroz boshlandi.", "2008-yilgi saylovda demokrat Barak Obama prezident etib saylandi", "respublikachilar o‘rnini mustahkamladi", "AQSH iqtisodiyoti darhol o‘sdi", "saylovlar qoldirildi", "Obama saylandi.")
t.NAT("Obamaning ikkinchi muddatida Iroq va Suriyadagi vaziyat og‘irlashib, terroristik xavf kuchaydi.", "2016-yilgi saylovda demokratlar yutqazib, Donald Tramp saylandi", "Obama uchinchi muddatga saylandi", "AQSH NATOdan chiqdi", "Hillari Klinton g‘alaba qozondi", "Tramp saylandi.")
t.NAT("Bayden ilk debatlarda muvaffaqiyatsizlikka uchradi.", "2024-yil iyulda saylovda ishtirok etishdan voz kechdi", "ikkinchi muddatga saylandi", "Tramp nomzodini qaytarib oldi", "saylov qoldirildi", "Saylovdan voz kechdi.")
t.NAT("2025-yil aprelidan Tramp hukumati importga 100% dan oshiq boj kiritdi.", "Kanada, Meksika va YI noroziligi kuchayib, Xitoy bilan «savdo urushi» boshlandi", "xalqaro savdo erkinlashdi", "Xitoy AQSH tovarlariga bojni bekor qildi", "import ko‘paydi", "Savdo urushi.")
t.TF("Bayden Trampning JSST va Parij iqlim kelishuvidan chiqish farmonlarini bekor qildi.", True, "To‘g‘ri.")
t.TF("2025-yil 15-mayda Istanbuldagi uchrashuv urushni to‘xtatish bilan ijobiy yakunlandi.", False, "Noto‘g‘ri: uchrashuv ijobiy yakun topmadi.")
t.TF4([("1994-yilgi oraliq saylovlarda demokratlar qaqshatqich mag‘lubiyatga uchradi.", True), ("1789-yildan beri AQSHda 47 nafar siyosatchi prezident bo‘lgan.", True),
       ("2018-yil mayda Shavkat Mirziyoyev AQSHga ilk rasmiy tashrif buyurdi.", True), ("AQSHning Eronni bombardimon qilishini Rossiya va Xitoy qo‘llab-quvvatladi.", False)],
      "4-noto‘g‘ri: Rossiya, Xitoy, Saudiya Arabistoni, O‘mon keskin qoraladi.")
t.MUL([("Tramp 2017-yil noyabrda Xitoyga tashrif buyurib, savdo kelishuvlariga erishdi.", True),
       ("2021–2024-yillar COVID-19 dan keyingi jadal iqtisodiy o‘sish davri bo‘ldi.", True),
       ("Klinton ma’muriyati harbiy sohani yagona ustuvor yo‘nalish deb e’lon qildi.", False)],
      "III noto‘g‘ri: ijtimoiy sohani ustuvor yo‘nalish deb e’lon qildi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Klinton Bushni yutdi", "11-sentyabr teraktlari", "Obama prezident etib saylandi", "Tramp birinchi marta saylandi", "AQSH qo‘shinlari Afg‘onistondan chiqdi", "Fordo va Natanz bombardimoni"],
      "1992 → 2001 → 2008 → 2016 → 2021 → 2025.")
t.MATCH("Prezidentlarni ular bilan bog‘liq voqealar bilan moslashtiring.", ["Bill Klinton", "Barak Obama", "Donald Tramp", "Jozef Bayden"],
        ["«yangi iqtisodiy falsafa»", "2009-yilda Nobel tinchlik mukofoti", "AQSH tarixidagi eng yirik deportatsiya dasturi", "Afg‘onistondan qo‘shinlarni olib chiqish", "11-sentyabr teraktlari"], 'abcd',
        "Klinton – yangi iqtisodiy falsafa; Obama – Nobel; Tramp – deportatsiya; Bayden – Afg‘oniston.")
t.VENN("Donald Tramp", "Jozef Bayden",
       [("importga yuqori boj to‘lovlari", 1), ("Meksika chegarasida devor qurish farmoni", 1),
        ("Pauell doktrinasi", 2), ("Ukrainaga 66,5 mlrd dollar yordam", 2),
        ("AQSH prezidenti bo‘lgan", 3)],
       "Ikkalasi AQSH prezidentlari.")
t.MAPMATCH('globe', ['Vashington', 'Jeneva', 'Ar-Riyod', 'Kobul'],
           ["2001-yil 11-sentyabrda Mudofaa vazirligi binosiga samolyot urilgan shahar", "2025-yil mayda AQSH–Xitoy tariflar muzokarasi o‘tgan shahar", "2025-yil martda AQSH–Rossiya muzokaralari boshlangan shahar", "2021-yil avgustda AQSH qo‘shinlari olib chiqilgan mamlakat poytaxti"],
           "1 – Vashington; 2 – Jeneva; 3 – Ar-Riyod; 4 – Kobul.")

# 10-mavzu. Germaniya Federativ Respublikasi
t = Topic('y11j10', 11110); TOPICS['y11j10'] = t
t.B("Yagona Germaniya davlati qachon tashkil topganligi e’lon qilindi?", "1990-yil 3-oktyabrda", "1989-yil 9-noyabrda", "1991-yil 1-yanvarda", "1990-yil 1-iyulda", "1990-yil 3-oktyabr.")
t.B("GDRda bozor mexanizmlarini joriy qilish asosan kim tomonidan moliyalashtirildi?", "GFR", "SSSR", "AQSH", "YI", "GFR tomonidan.")
t.B("1994-yilgi saylovda qaysi koalitsiya pozitsiyasi mustahkamlandi?", "xristian-demokratlar va liberallar", "sotsial-demokratlar va «Yashillar»", "kommunistlar va sotsialistlar", "faqat «Yashillar»", "Xristian-demokratlar va liberallar.")
t.B("1998-yilgi parlament saylovida qaysi partiya g‘olib chiqdi?", "GSDP", "XDI", "«Yashillar»", "Liberallar", "Germaniya sotsial-demokratik partiyasi.")
t.B("1998-yildan islohotlarni boshlagan kansler kim?", "Gerxard Shryoder", "Angela Merkel", "Olaf Shols", "Gelmut Kol", "Gerxard Shryoder.")
t.B("XXI asr boshida Germaniya YIM hajmi bo‘yicha dunyoda nechanchi o‘rinni egalladi?", "uchinchi", "birinchi", "beshinchi", "ikkinchi", "Uchinchi.")
t.B("Germaniyaning birinchi ayol kansleri kim?", "Angela Merkel", "Ursula fon der Lyayen", "Annalena Berbok", "Salome Zurabishvili", "Angela Merkel (2005).")
t.B("Angela Merkel qaysi partiyaga boshchilik qilgan?", "XDI (Xristian-demokratik ittifoqi)", "GSDP", "«Yashillar»", "XSI", "XDI.")
t.B("2017-yil sentyabrdagi saylovda Merkel koalitsiyasi necha foiz ovoz oldi?", "33%", "50%", "25%", "45%", "33%.")
t.B("2021-yilgi saylovdan keyin kansler lavozimini kim egalladi?", "Olaf Shols", "Fridrix Mers", "Angela Merkel", "Gerxard Shryoder", "Olaf Shols.")
t.B("Rossiya va Germaniya o‘rtasidagi Boltiq dengizi tubidan o‘tgan gaz quvuri qanday nomlangan?", "«Shimoliy oqim»", "«Janubiy oqim»", "«Turk oqimi»", "«Druzhba»", "«Shimoliy oqim».")
t.B("2023-yilning o‘zida Germaniya kimyo sanoatining nechta zavodi yopildi?", "360 ta", "36 ta", "3600 ta", "100 ta", "360 ta.")
t.B("2025-yil fevraldagi saylovda kim boshchiligidagi blok g‘olib chiqdi?", "Fridrix Mers", "Olaf Shols", "Angela Merkel", "Gerxard Shryoder", "Fridrix Mers (XDI va XSI).")
t.B("2019-yilda Mirziyoyevning Germaniyaga tashrifida nechta hujjat imzolandi?", "9 ta", "16 ta", "33 ta", "3 ta", "9 ta (2023-yilda yana 16 ta).")
t.B("Germaniyada hukumat rahbari qanday ataladi?", "kansler", "prezident", "bosh vazir", "kantsler-gubernator", "Kansler.")
t.NAT("Ikki Germaniya birlashdi.", "GDRdagi iqtisodiy qoloqlikni bartaraf qilish vazifasi keskin qo‘yildi", "GFR iqtisodiyoti zaiflashib, GDR yetakchilik qildi", "ishsizlik yo‘qoldi", "Germaniya YIdan chiqdi", "GDR qoloqligini bartaraf etish.")
t.NAT("2005-yil bir qator hududlardagi saylovlarda hukmron partiya mag‘lub bo‘ldi.", "Shryoder navbatdan tashqari saylov e’lon qildi, natijada Merkel kansler bo‘ldi", "Shryoder umrbod kansler bo‘ldi", "parlament tarqatilib, saylov bo‘lmadi", "GSDP mutlaq g‘alaba qozondi", "Merkel kansler bo‘ldi.")
t.NAT("2015-yil oxirida Suriya va boshqa mamlakatlardan qochoqlar oqimi kuchaydi.", "Merkel va XDI obro‘si pasaydi", "Merkel obro‘si keskin oshdi", "Germaniya qochoqlarni qabul qilmadi", "XDI saylovda 50% oldi", "Obro‘ pasaydi.")
t.NAT("Rossiyaga qarshi sanksiyalar va «Shimoliy oqim» portlatilishi uglevodorod tanqisligiga olib keldi.", "ko‘plab zavodlar yopilib, Germaniya iqtisodiyoti retsessiyaga tushdi", "iqtisodiyot tez o‘sdi", "gaz narxi tushdi", "yangi zavodlar ochildi", "Retsessiya.")
t.TF("Germaniyada taksi avtomobillarining 80% i «Mercedes-Benz».", True, "To‘g‘ri.")
t.TF("Germaniya 2014-yilda Qrimning Rossiyaga qo‘shilishini qo‘llab-quvvatladi.", False, "Noto‘g‘ri: qarshi qat’iy pozitsiya egallab, sanksiyalar e’lon qildi.")
t.TF4([("Merkel GFR tarixidagi eng yosh federal kansler bo‘lgan.", True), ("«Volkswagen» bir qator zavodlarining yopilishini e’lon qildi.", True),
       ("1990-yillarda Germaniyada ishsizlik misli ko‘rilmagan darajaga yetdi.", True), ("Germaniya iqtisodiyoti 2009-yildayoq inqirozdan oldingi o‘sish sur’atiga qaytdi.", False)],
      "4-noto‘g‘ri: faqat 2014-yilga kelib tiklandi.")
t.MUL([("«Yashillar» partiyasi atom energiyasidan foydalanishga qarshi.", True),
       ("Shryoder islohotlari kichik va o‘rta biznesni qo‘llab-quvvatlashni ko‘zlagan.", True),
       ("2025-yildagi saylovda bir partiya hukumatni yolg‘iz tuzishga yetarli ovoz oldi.", False)],
      "III noto‘g‘ri: ovoz yetarli bo‘lmagani uchun koalitsion hukumat tuzildi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Germaniya birlashdi", "GSDP saylovda g‘olib chiqdi", "Merkel kansler bo‘ldi", "Merkel koalitsiyasi 33% ovoz oldi", "Olaf Shols kansler bo‘ldi", "Fridrix Mers bloki g‘olib chiqdi"],
      "1990 → 1998 → 2005 → 2017 → 2021 → 2025.")
t.MATCH("Kanslerlarni partiyalari bilan moslashtiring.", ["Gerxard Shryoder", "Angela Merkel", "Olaf Shols", "Fridrix Mers"],
        ["GSDP (1998)", "XDI (2005)", "GSDP (2021)", "XDI va XSI bloki (2025)", "«Yashillar»"], 'abcd',
        "Shryoder – GSDP; Merkel – XDI; Shols – GSDP; Mers – XDI/XSI.")
t.VENN("Angela Merkel", "Olaf Shols",
       [("birinchi ayol kansler", 1), ("qochoqlar muammosi davrida obro‘si pasaygan", 1),
        ("kanslerligi Rossiya–Ukraina urushiga to‘g‘ri keldi", 2), ("GSDP vakili", 2),
        ("GFR federal kansleri bo‘lgan", 3)],
       "Ikkalasi GFR federal kanslerlari.")
t.MAPN('europe', ['Berlin', 'Parij', 'Varshava', 'Vena'], "Dunyodagi eng katta hayvonot bog‘i (Zoologischer Garten) joylashgan Germaniya shahri xaritada qaysi raqamda?",
       "Berlin.")
