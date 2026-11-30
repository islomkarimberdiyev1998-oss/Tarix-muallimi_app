from qlib import Topic, PLACES, REG
TOPICS = {}

# 3-mavzu. Sovet respublikalarida mustaqillik va SSSRning parchalanishi
t = Topic('y11j3', 11103); TOPICS['y11j3'] = t
t.B("1986-yilda Olmaotadagi talabalar namoyishi kimning tayinlanishiga qarshi bo‘lgan?", "G. V. Kolbin", "B. Yelsin", "M. Gorbachyov", "N. Nazarboyev", "Qozog‘iston rahbari etib G. V. Kolbin tayinlanishiga qarshi.")
t.B("1988-yilda Sumgait shahrida qanday mojaro bo‘lgan?", "ozarbayjon–arman mojarosi", "o‘zbek–qirg‘iz mojarosi", "qrim tatarlari namoyishi", "chechen urushi", "Ozarbayjon–arman mojarosi.")
t.B("1990-yilda O‘sh shahrida qanday mojaro yuz bergan?", "o‘zbek–qirg‘iz mojarosi", "ozarbayjon–arman mojarosi", "tojik fuqarolar urushi", "talabalar namoyishi", "O‘zbek–qirg‘iz mojarosi.")
t.B("Latviya, Litva va Estoniyada qanday tashkilotlar tuzildi?", "xalq frontlari", "GKCHP", "kasaba uyushmalari", "MDH bo‘limlari", "Xalq frontlari.")
t.B("1990-yilda ko‘plab respublikalarda nima qabul qilindi?", "mustaqillik deklaratsiyalari", "yangi ittifoq shartnomasi", "Federativ shartnoma", "MDH nizomi", "Mustaqillik deklaratsiyalari.")
t.B("GKCHP qanday tashkilot edi?", "Favqulodda holat bo‘yicha davlat qo‘mitasi", "Mustaqil davlatlar hamdo‘stligi", "Xalq fronti", "Milliy qutqarish qo‘mitasi", "Favqulodda holat bo‘yicha davlat qo‘mitasi (1991-yil avgust).")
t.B("1991-yil 8-dekabrda qaysi respublikalar rahbarlari SSSR tugatilganini e’lon qildi?", "Rossiya, Ukraina va Belorussiya", "Rossiya, Qozog‘iston va O‘zbekiston", "Ukraina, Moldova va Gruziya", "Latviya, Litva va Estoniya", "Rossiya, Ukraina, Belorussiya.")
t.B("1991-yil dekabrda Markaziy Osiyoning beshta respublikasi rahbarlari qayerda uchrashdi?", "Ashxobodda", "Olmaotada", "Toshkentda", "Minskda", "Turkmaniston poytaxti Ashxobodda.")
t.B("SSSR xalqaro huquq subyekti sifatida faoliyatini tugatgani qaysi shahardagi deklaratsiyada ta’kidlandi?", "Olmaota", "Ashxobod", "Minsk", "Moskva", "Olmaota deklaratsiyasi.")
t.B("Gruziya MDHdan qachon chiqdi?", "2009-yilda", "1991-yilda", "2014-yilda", "2001-yilda", "2009-yilda.")
t.B("MDHda assotsiatsiyalashgan a’zo bo‘lgan davlat qaysi?", "Turkmaniston", "Ukraina", "Gruziya", "Litva", "Turkmaniston.")
t.B("MDH bayrog‘i qachon qabul qilingan?", "1996-yil 19-yanvarda", "1991-yil 8-dekabrda", "1992-yilda", "2009-yilda", "1996-yil 19-yanvar.")
t.B("Markaziy Osiyo davlatlari rahbarlarining Maslahat uchrashuvlari qachondan tashkil qilingan?", "2019-yildan", "2016-yildan", "1991-yildan", "2024-yildan", "2019-yildan.")
t.B("«Markaziy Osiyo — 2040» konsepsiyasi qaysi uchrashuvda imzolangan?", "2024-yil avgust, Ostonadagi VI Maslahat uchrashuvi", "2019-yil, Toshkent", "1991-yil, Ashxobod", "2022-yil, Samarqand", "2024-yil avgust, Ostona.")
t.B("Turkiy Davlatlar Tashkilotining birinchi sammiti qachon va qayerda o‘tgan?", "1992-yil oktyabrda Anqarada", "2019-yilda Bokuda", "1991-yilda Olmaotada", "2009-yilda Istanbulda", "1992-yil oktyabr, Anqara.")
t.B("O‘zbekiston Turkiy Kengash sammitida yangi a’zo sifatida qachon qatnashdi?", "2019-yil 15-oktyabrda Bokuda", "1992-yilda Anqarada", "2016-yilda", "2024-yilda Ostonada", "2019-yil 15-oktyabr, Boku.")
t.NAT("1991-yil avgustda bir guruh sovet rahbarlari GKCHPni tuzdi.", "SSSRning parchalanish jarayoni yanada tezlashdi", "SSSR mustahkamlandi", "respublikalar mustaqillikdan voz kechdi", "qayta qurish to‘xtadi va SSSR saqlandi", "Parchalanish tezlashdi.")
t.NAT("Boltiqbo‘yi respublikalarida ommaviy namoyishlar boshlandi.", "xalq frontlari tuzilib, 1990-yilda bu respublikalar amalda SSSRdan chiqdi", "ular MDHga birinchi bo‘lib kirdi", "namoyishlar bostirilib, SSSR saqlandi", "ular Rossiyaga qo‘shildi", "SSSRdan chiqish.")
t.NAT("SSSR tarqalib, an’anaviy iqtisodiy aloqalar buzildi.", "Rossiya bilan munosabatlarni yangidan qurish murakkab kechdi", "aloqalar darhol tiklandi", "barcha respublikalar Rossiyaga qo‘shildi", "iqtisodiy o‘sish boshlandi", "Murakkab munosabatlar.")
t.NAT("2016-yil dekabrda Shavkat Mirziyoyev O‘zbekiston Prezidenti etib saylandi.", "Markaziy Osiyoda chegaralar ochilib, yaxshi qo‘shnichilik aloqalari tiklandi", "chegaralar yopildi", "MDH tarqatildi", "mintaqaviy aloqalar uzildi", "Chegaralar ochildi.")
t.TF("Latviya, Litva va Estoniya XXI asr boshida YI va NATOga a’zo bo‘ldi.", True, "To‘g‘ri.")
t.TF("Boltiqbo‘yi respublikalari 1991-yil oxirida MDH tarkibiga kirdi.", False, "Noto‘g‘ri: ular MDHga kirmagan.")
t.TF4([("SSSR parchalanishi natijasida erkin bozor iqtisodiyotiga o‘tildi.", True), ("Rossiya va Ukraina o‘rtasida Qora dengiz floti va Sevastopol maqomi bo‘yicha bahslar bo‘lgan.", True),
       ("O‘zbekiston SHHT, YXHT, IHT kabi tashkilotlar faoliyatida qatnashmoqda.", True), ("Ukraina hozir MDH faoliyatida faol qatnashmoqda.", False)],
      "4-noto‘g‘ri: Ukraina MDH faoliyatida qatnashmayapti.")
t.MUL([("1989-yilda Farg‘ona voqealari yuz bergan.", True),
       ("1987-yilda qrim tatarlarining milliy harakati tuzilgan.", True),
       ("SSSR parchalanishi ikki qutbli dunyoni mustahkamladi.", False)],
      "III noto‘g‘ri: «sovuq urush» va ikki qutbli dunyo tizimi barham topdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Olmaotadagi talabalar namoyishi", "Sumgaitdagi mojaro", "Farg‘ona voqealari", "O‘shdagi mojaro", "GKCHP tuzildi", "Turkiy davlatlarning Anqara sammiti"],
      "1986 → 1988 → 1989 → 1990 → 1991 → 1992.")
t.MATCH("Shaharlarni voqealar bilan moslashtiring.", ["Olmaota", "Ashxobod", "Anqara", "Boku"],
        ["1986-yilgi talabalar namoyishi va SSSR tugaganini ta’kidlagan deklaratsiya", "1991-yil dekabrdagi Markaziy Osiyo rahbarlari uchrashuvi", "1992-yilgi Turkiy davlatlar birinchi sammiti", "2019-yilda O‘zbekiston Turkiy Kengashga qo‘shilgan sammit", "Sumgait mojarosi"], 'abcd',
        "Olmaota – namoyish va deklaratsiya; Ashxobod – rahbarlar uchrashuvi; Anqara – 1992 sammit; Boku – 2019 sammit.")
t.VENN("MDH", "Turkiy Davlatlar Tashkiloti",
       [("Boltiqbo‘yidan tashqari sobiq respublikalar kirgan", 1), ("bayrog‘i 1996-yilda qabul qilingan", 1),
        ("birinchi sammiti Anqarada bo‘lgan", 2), ("Turkiya tashabbusi bilan", 2),
        ("O‘zbekiston a’zo bo‘lgan tashkilot", 3)],
       "O‘zbekiston ikkala tashkilotda ham qatnashadi.")
t.MAPMATCH('wasia', ['Olmaota', 'Ashxobod', 'Anqara', 'Boku'],
           ["1986-yilda talabalar namoyishi bo‘lgan shahar", "1991-yil dekabrda Markaziy Osiyo rahbarlari uchrashgan Turkmaniston poytaxti", "1992-yilda Turkiy davlatlar birinchi sammiti o‘tgan shahar", "2019-yilda O‘zbekiston Turkiy Kengash sammitida qatnashgan shahar"],
           "1 – Olmaota; 2 – Ashxobod; 3 – Anqara; 4 – Boku.")

# 4-mavzu. Rossiya Federatsiyasi
t = Topic('y11j4', 11104); TOPICS['y11j4'] = t
t.B("Rossiyada narxlar qachondan erkin qo‘yib yuborildi?", "1992-yil 1-yanvardan", "1991-yil avgustdan", "1993-yil dekabrdan", "1999-yildan", "1992-yil 1-yanvardan.")
t.B("1999-yilga kelib Rossiyaning tashqi qarzi qanchadan oshdi?", "130 milliard dollardan", "13 milliard dollardan", "1 trillion dollardan", "50 milliard dollardan", "130 mlrd dollardan.")
t.B("1990-yillardagi keskin iqtisodiy islohotlar qanday nom olgan?", "«shok terapiyasi»", "«qayta qurish»", "«yangi iqtisodiy siyosat»", "«ochiq eshiklar»", "«Shok terapiyasi».")
t.B("1993-yilda Xalq deputatlari syezdi va Oliy Sovetni tarqatgan prezident kim?", "Boris Yelsin", "Vladimir Putin", "Mixail Gorbachyov", "Dmitriy Medvedev", "Boris Yelsin.")
t.B("1993-yilda tuzilgan Rossiya davlat hokimiyatining yangi organlari qaysilar?", "Federatsiya Kengashi va Davlat Dumasi", "Oliy Sovet va Xalq deputatlari syezdi", "Senat va Kongress", "Reyxstag va Bundesrat", "Federatsiya Kengashi va Davlat Dumasi.")
t.B("Federativ shartnoma qachon imzolangan?", "1992-yil martda", "1993-yil dekabrda", "1994-yilda", "1991-yil dekabrda", "1992-yil mart.")
t.B("Federativ shartnomani qaysi subyektlar imzolamagan?", "Tatariston va Checheniston", "Boshqirdiston va Yoqutiston", "Tatariston va Boshqirdiston", "Checheniston va Ingushiya", "Tatariston va Checheniston.")
t.B("Tatariston prezidenti etib kim saylangan?", "M. Shaymiyev", "B. Yelsin", "V. Putin", "J. Dudayev", "M. Shaymiyev.")
t.B("Tatariston federal hokimiyat bilan vakolatlarni taqsimlash shartnomasini qachon imzoladi?", "1994-yilda", "1992-yilda", "2000-yilda", "1999-yilda", "1994-yilda.")
t.B("Checheniston bilan urush har ikki tomondan qancha qurbon oldi?", "120 mingdan ortiq", "12 ming", "1 million", "50 ming", "120 mingdan ortiq kishi.")
t.B("Bill Klinton Rossiyani qaysi norasmiy klubga taklif qildi?", "G7 («katta yettilik»)", "NATO", "SHHT", "BRIKS", "G7 ga.")
t.B("Rossiya va Yaponiya o‘rtasida tinchlik shartnomasi imzolanmasligiga sabab bo‘lgan muammo qaysi?", "Janubiy Kuril orollari", "Saxalin neft konlari", "Koreya masalasi", "Vladivostok porti", "Janubiy Kuril orollari muammosi.")
t.B("Vladimir Putin rasman Rossiya prezidenti etib qachon saylandi?", "2000-yil martda", "1999-yil dekabrda", "2008-yilda", "1996-yilda", "2000-yil mart.")
t.B("2008-yil avgustdagi Rossiya–Gruziya mojarosi qanday nom olgan?", "«Besh kunlik urush»", "«Olti kunlik urush»", "«Qrim urushi»", "«Kavkaz urushi»", "«Besh kunlik urush».")
t.B("Qrimda referendum qachon o‘tkazilgan?", "2014-yil 16-martda", "2022-yil 24-fevralda", "2008-yil avgustda", "1991-yil dekabrda", "2014-yil 16-mart.")
t.B("O‘zbekiston va Rossiya o‘rtasida diplomatik munosabatlar qachon o‘rnatilgan?", "1992-yil 20-martda", "1991-yil 8-dekabrda", "2017-yilda", "2022-yil sentyabrda", "1992-yil 20-mart.")
t.NAT("1992-yil 1-yanvardan narxlar erkin qo‘yib yuborildi.", "narxlar keskin ko‘tarilib, Rossiya aholisi urushdan keyin birinchi marta kamaya boshladi", "narxlar pasaydi", "aholi tez ko‘paydi", "inflyatsiya to‘xtadi", "Narxlar ko‘tarildi, aholi kamaydi.")
t.NAT("Oliy Sovet rahbariyati Yelsinning 1993-yilgi farmonini konstitutsiyaga xilof deb, unga qarshi chiqdi.", "Oliy Sovet binosi qo‘shin bilan o‘rab olinib, tankdan o‘qqa tutildi", "Yelsin iste’foga chiqdi", "farmon bekor qilindi", "Oliy Sovet kuchaydi", "Bino tankdan o‘qqa tutildi.")
t.NAT("NATO Yugoslaviya mojarosiga aralashib, Yugoslaviya hududini bombardimon qildi.", "Rossiya va AQSH munosabatlari sovuqlashdi", "Rossiya NATOga a’zo bo‘ldi", "Rossiya va AQSH ittifoq tuzdi", "NATO tarqatildi", "Munosabatlar sovuqlashdi.")
t.NAT("2022-yil 21-fevralda Rossiya Donetsk va Lugansk respublikalarini tan oldi.", "24-fevralda keng miqyosli maxsus harbiy operatsiya boshlanganligi e’lon qilindi", "Ukraina bilan tinchlik tuzildi", "Rossiya Donbassdan chiqdi", "BMT Rossiyani qo‘llab-quvvatladi", "Harbiy operatsiya boshlandi.")
t.TF("1993-yil dekabrda referendumda Rossiyaning yangi konstitutsiyasi ma’qullandi.", True, "To‘g‘ri.")
t.TF("Qrimning Rossiyaga qo‘shilishini jahonning ko‘pchilik davlatlari tan oldi.", False, "Noto‘g‘ri: ko‘pchilik davlatlar tan olmadi.")
t.TF4([("1992-yilda Tatariston o‘z davlat mustaqilligini e’lon qildi.", True), ("Yaponiya Rossiya iqtisodiyotiga katta investitsiya kiritgan.", True),
       ("Janubiy Koreya bilan aloqalar Rossiya–Shimoliy Koreya munosabatlarini sovuqlashtirdi.", True), ("Boris Yelsin 2000-yil martda iste’foga chiqqan.", False)],
      "4-noto‘g‘ri: Yelsin 1999-yil dekabrda iste’foga chiqqan.")
t.MUL([("2022-yil sentyabrda O‘zbekiston va Rossiya keng qamrovli strategik sheriklik deklaratsiyasini imzoladi.", True),
       ("Yelsin va Jorj Bush Hujum qurollarini qisqartirish shartnomasini imzolagan.", True),
       ("Federativ shartnomani barcha subyektlar istisnosiz imzolagan.", False)],
      "III noto‘g‘ri: Tatariston va Checheniston imzolamagan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["narxlar erkin qo‘yib yuborildi", "Oliy Sovet tarqatildi, yangi konstitutsiya", "Putin prezident etib saylandi", "«Besh kunlik urush»", "Qrimda referendum", "maxsus harbiy operatsiya e’lon qilindi"],
      "1992 → 1993 → 2000 → 2008 → 2014 → 2022.")
t.MATCH("Shaxslarni voqealar bilan moslashtiring.", ["Boris Yelsin", "Vladimir Putin", "M. Shaymiyev", "Bill Klinton"],
        ["1993-yilda Oliy Sovetni tarqatgan", "2000-yil martda prezident etib saylangan", "Tatariston prezidenti", "Rossiyani G7 ga taklif qilgan AQSH prezidenti", "Gruziya prezidenti"], 'abcd',
        "Yelsin – Oliy Sovet; Putin – 2000; Shaymiyev – Tatariston; Klinton – G7.")
t.VENN("Tatariston", "Checheniston",
       [("vakolatlarni taqsimlash shartnomasini imzoladi (1994)", 1), ("M. Shaymiyev prezident", 1),
        ("markaz bilan har qanday shartnomani rad etdi", 2), ("federal markaz bilan urush", 2),
        ("Federativ shartnomani imzolamagan", 3)],
       "Ikkalasi 1992-yilgi Federativ shartnomani imzolamagan.")
t.MAPMATCH('goldh', ['Moskva', 'Qozon', 'Grozniy', 'Qrim'],
           ["1993-yilda Oliy Sovet binosi tankdan o‘qqa tutilgan poytaxt", "1992-yilda mustaqilligini e’lon qilgan Tatariston poytaxti", "Federal markaz bilan urush bo‘lgan Checheniston poytaxti", "2014-yil 16-martda referendum o‘tkazilgan yarimorol"],
           "1 – Moskva; 2 – Qozon; 3 – Grozniy; 4 – Qrim.")

# 5-mavzu. Ukraina, Belarus va Moldova
t = Topic('y11j5', 11105); TOPICS['y11j5'] = t
t.B("Ukraina o‘z mustaqilligini qachon e’lon qilgan?", "1991-yil 24-avgustda", "1991-yil 25-avgustda", "1991-yil 27-avgustda", "1991-yil 8-dekabrda", "1991-yil 24-avgust.")
t.B("Ukrainaning birinchi prezidenti kim?", "Leonid Kravchuk", "Viktor Yushchenko", "Viktor Yanukovich", "Pyotr Poroshenko", "Leonid Kravchuk.")
t.B("Ukraina milliy valyutasi grivna qachon muomalaga kiritilgan?", "1996-yilda", "1991-yilda", "2004-yilda", "1994-yilda", "1996-yilda.")
t.B("Ukraina Konstitutsiyasi qachon qabul qilingan?", "1996-yilda", "1991-yilda", "1994-yilda", "2014-yilda", "1996-yilda.")
t.B("2004-yilgi uchinchi tur saylovda kim Ukraina prezidenti bo‘ldi?", "Viktor Yushchenko", "Viktor Yanukovich", "Leonid Kuchma", "Vladimir Zelenskiy", "«Bizning Ukraina» yetakchisi Viktor Yushchenko.")
t.B("Ukrainadagi 2013-yilgi ommaviy norozilik chiqishlari qanday nom olgan?", "«Yevromaydon»", "«Atirgullar inqilobi»", "«Baxmal inqilob»", "«Bizning Ukraina»", "«Yevromaydon».")
t.B("2014-yilda Ukraina prezidenti etib kim saylandi?", "Pyotr Poroshenko", "Vladimir Zelenskiy", "Viktor Yushchenko", "Viktor Yanukovich", "Pyotr Poroshenko.")
t.B("Ukraina sharqidagi mojaro bo‘yicha kelishuvlar qaysi shaharda imzolangan?", "Minskda", "Kiyevda", "Moskvada", "Berlinda", "Minsk (2014-yil sentyabr va 2015-yil fevral, Minsk-2).")
t.B("Vladimir Zelenskiy qachon prezidentlik saylovida g‘olib chiqqan?", "2019-yil aprelda", "2014-yilda", "2022-yil fevralda", "2010-yilda", "2019-yil aprel.")
t.B("2025-yil boshiga kelib Ukrainaning nechtadan ortiq aholisi yashash joyini tark etdi?", "5 milliondan", "1 milliondan", "500 mingdan", "20 milliondan", "5 milliondan ortiq.")
t.B("Belarusda Mustaqillik kuni qaysi sana nishonlanadi?", "3-iyul", "25-avgust", "24-avgust", "27-avgust", "3-iyul – Minskning 1944-yilda ozod qilingan sanasi.")
t.B("1994-yilda Belarus prezidenti etib kim saylangan?", "Aleksandr Lukashenko", "Leonid Kravchuk", "Mircha Snegur", "Eduard Shevardnadze", "Aleksandr Lukashenko.")
t.B("Belarusda belarus tilidan tashqari qaysi til davlat tili maqomini oldi?", "rus tili", "polyak tili", "ukrain tili", "ingliz tili", "Rus tili.")
t.B("Moldova o‘z mustaqilligini qachon e’lon qilgan?", "1991-yil 27-avgustda", "1991-yil 24-avgustda", "1990-yilda", "1991-yil 25-avgustda", "1991-yil 27-avgust.")
t.B("Moldovaning birinchi prezidenti kim?", "Mircha Snegur", "Igor Dodon", "Mayya Sandu", "Aleksandr Lukashenko", "Mircha Snegur.")
t.B("Moldovaning janubi-sharqidagi rusiyzabon aholi qanday respublika e’lon qildi?", "Dnestrbo‘yi Moldaviya Respublikasi", "Donetsk Xalq Respublikasi", "Gagauziya Respublikasi", "Qrim Respublikasi", "Dnestrbo‘yi Moldaviya Respublikasi.")
t.B("2020 va 2024-yillarda Moldova prezidentlik saylovida kim g‘olib chiqqan?", "Mayya Sandu", "Igor Dodon", "Mircha Snegur", "Vladimir Voronin", "Mayya Sandu.")
t.NAT("V. Yanukovich 2013-yilda Yevroittifoq bilan hamkorlik kelishuvini imzolashdan bosh tortdi.", "«Yevromaydon» norozilik chiqishlari boshlanib, Yanukovich Ukrainani tark etdi", "Ukraina YIga a’zo bo‘ldi", "Yanukovich qayta saylandi", "Rossiya bilan munosabatlar yaxshilandi", "Yevromaydon.")
t.NAT("Donetsk va Lugansk viloyatlarida rossiyaparast yetakchilar boshchiligida harakatlar qurolli qarama-qarshilikka aylandi.", "Ukraina antiterror operatsiyasini e’lon qilib, keng miqyosdagi urush harakatlari boshlandi", "viloyatlar tinch yo‘l bilan Ukrainada qoldi", "Minsk kelishuvi urushni butunlay to‘xtatdi", "Ukraina Rossiyaga qo‘shildi", "Urush harakatlari.")
t.NAT("1996-yilda Umumbelarus xalq yig‘ini rivojlanish yo‘nalishlarini tasdiqladi.", "2000-yilga kelib sanoat va aholi real daromadi inqirozdan oldingi darajadan oshdi", "Belarus iqtisodiyoti quladi", "Belarus Rossiyaga qo‘shildi", "eksport to‘xtadi", "Iqtisodiy yuksalish.")
t.NAT("1990-yilda Moldova Ruminiya bilan integratsiyalasha boshladi.", "rusiyzabon aholi orasida ayirmachilik kuchayib, qonli to‘qnashuv yuz berdi", "Moldova Ruminiyaga qo‘shildi", "barcha aholi integratsiyani qo‘llab-quvvatladi", "Moldova SSSRga qaytdi", "Dnestrbo‘yi mojarosi.")
t.TF("Moldova Yevropaning eng kambag‘al mamlakatlaridan biri hisoblanadi.", True, "To‘g‘ri.")
t.TF("Belarusning asosiy savdo hamkorlari G‘arbiy Yevropa davlatlari.", False, "Noto‘g‘ri: Rossiya va boshqa MDH davlatlari.")
t.TF4([("2025-yil 26-yanvarda A. Lukashenko yana prezident etib saylandi.", True), ("Moldovada mineral resurslar zaxirasi yo‘q.", True),
       ("Ukrainada XXI asr boshida kapitalistik iqtisodiyot yaratildi.", True), ("Minsk-2 kelishuvidan keyin urush butunlay to‘xtadi.", False)],
      "4-noto‘g‘ri: urush to‘xtamadi, 2017-yilda otishmalar yana boshlandi.")
t.MUL([("Rossiya va Belarus o‘rtasida Ittifoq davlatni tuzish shartnomasi imzolangan.", True),
       ("Mayya Sandu Moldovaning YIga integratsiyalashuv siyosatini olib bormoqda.", True),
       ("Igor Dodon G‘arb bilan yaqinlashish tarafdori bo‘lgan.", False)],
      "III noto‘g‘ri: Dodon Rossiya bilan yaxshi munosabatlar tarafdori bo‘lgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Ukraina mustaqilligini e’lon qildi", "Lukashenko prezident etib saylandi", "grivna muomalaga kiritildi", "Yushchenko prezident bo‘ldi", "Poroshenko prezident bo‘ldi", "Zelenskiy saylovda g‘olib chiqdi"],
      "1991 → 1994 → 1996 → 2004 → 2014 → 2019.")
t.MATCH("Rahbarlarni davlatlari bilan moslashtiring.", ["Leonid Kravchuk", "Aleksandr Lukashenko", "Mircha Snegur", "Mayya Sandu"],
        ["Ukrainaning birinchi prezidenti", "Belarus prezidenti", "Moldovaning birinchi prezidenti", "Moldovaning hozirgi prezidenti (2020, 2024)", "Gruziya prezidenti"], 'abcd',
        "Kravchuk – Ukraina; Lukashenko – Belarus; Snegur – Moldova; Sandu – Moldova (2020, 2024).")
t.VENN("Ukraina", "Moldova",
       [("grivna milliy valyutasi", 1), ("«Yevromaydon» harakati", 1),
        ("Dnestrbo‘yi mojarosi", 2), ("Mayya Sandu prezident", 2),
        ("1991-yil avgustda mustaqillik e’lon qilingan", 3)],
       "Ikkalasi 1991-yil avgustda mustaqillikni e’lon qilgan.")
t.MAPMATCH('europe', ['Kiyev', 'Minsk', 'Kishinyov', 'Donetsk'],
           ["«Yevromaydon» norozilik chiqishlari bo‘lgan poytaxt", "Ukraina sharqidagi mojaro bo‘yicha kelishuvlar imzolangan shahar", "Mayya Sandu prezident bo‘lgan Moldova poytaxti", "2014-yildan qurolli qarama-qarshilik bo‘lgan Ukraina sharqidagi viloyat markazi"],
           "1 – Kiyev; 2 – Minsk; 3 – Kishinyov; 4 – Donetsk.")

# 6-mavzu. Kavkazorti davlatlari
t = Topic('y11j6', 11106); TOPICS['y11j6'] = t
t.B("Ozarbayjonda mustaqillikning tiklangan kuni qaysi sana?", "18-oktyabr", "9-aprel", "21-sentyabr", "24-avgust", "18-oktyabr.")
t.B("Ozarbayjon Respublikasi qaysi davlatning huquqiy vorisi hisoblanadi?", "1918-yilgi Ozarbayjon Demokratik Respublikasi", "Shirvonshohlar davlati", "Ozarbayjon SSR", "Safaviylar davlati", "1918-yilgi Ozarbayjon Demokratik Respublikasi.")
t.B("1992-yilda Bokudagi davlat to‘ntarishidan keyin hokimiyatga kim keldi?", "Abulfayz Elchibey", "Ayaz Mutalibov", "Haydar Aliyev", "Ilhom Aliyev", "A. Elchibey boshchiligidagi Xalq fronti.")
t.B("1993-yilda Ozarbayjon prezidenti etib kim saylandi?", "Haydar Aliyev", "Ilhom Aliyev", "Abulfayz Elchibey", "Ayaz Mutalibov", "Haydar Aliyev.")
t.B("Tog‘li Qorabog‘ uchun urushda o‘t ochishni to‘xtatish kelishuviga qachon erishildi?", "1994-yilda", "1991-yilda", "2003-yilda", "2020-yilda", "1994-yilda.")
t.B("Ozarbayjon o‘zining xalqaro tan olingan barcha hududlari ustidan nazoratni qachon o‘rnatdi?", "2023-yilda", "2020-yilda", "1994-yilda", "2008-yilda", "2023-yilda.")
t.B("Gruziya Oliy Kengashi «Gruziya mustaqilligini tiklash to‘g‘risida akt»ni qachon qabul qildi?", "1991-yil 9-aprelda", "1991-yil 21-sentyabrda", "1992-yil iyunda", "2003-yilda", "1991-yil 9-aprel.")
t.B("Gruziyaning birinchi prezidenti kim?", "Zviad Gamsaxurdiya", "Eduard Shevardnadze", "Mixail Saakashvili", "Salome Zurabishvili", "Zviad Gamsaxurdiya.")
t.B("2003-yilda Gruziyadagi hokimiyat almashinuvi qanday nom olgan?", "«Atirgullar inqilobi»", "«Baxmal inqilob»", "«Yevromaydon»", "«Gruziya orzusi»", "«Atirgullar inqilobi».")
t.B("2012-yildagi parlament saylovida qaysi partiya g‘olib chiqqan?", "«Gruziya orzusi»", "«Bizning Gruziya»", "Xalq fronti", "Xalq demokratik partiyasi", "«Gruziya orzusi».")
t.B("Gruziyaning YIga a’zoligi masalasi qachongacha to‘xtatildi?", "2028-yilgacha", "2025-yilgacha", "2030-yilgacha", "2026-yilgacha", "2028-yilgacha.")
t.B("Armaniston mustaqillik deklaratsiyasi qachon qabul qilindi?", "1991-yil 21-sentyabrda", "1991-yil 9-aprelda", "1991-yil oktyabrda", "1918-yilda", "1991-yil 21-sentyabr.")
t.B("Armanistonning birinchi prezidenti kim?", "Levon Ter-Petrosyan", "Serj Sargsyan", "Nikol Pashinyan", "Robert Kocharyan", "Levon Ter-Petrosyan.")
t.B("2018-yilda Armanistonda hokimiyatga kelgan muxolifat yetakchisi kim?", "Nikol Pashinyan", "Serj Sargsyan", "Levon Ter-Petrosyan", "Ilhom Aliyev", "Nikol Pashinyan.")
t.B("Armanistondagi 2018-yilgi harakat qanday nom olgan?", "«Baxmal inqilob»", "«Atirgullar inqilobi»", "«Yevromaydon»", "«Qarag‘ay inqilobi»", "«Baxmal inqilob».")
t.B("2022-yilda Armanistonga nechaga yaqin rossiyalik IT mutaxassis ko‘chib kelgan?", "110 ming", "11 ming", "1 million", "50 ming", "110 mingga yaqin.")
t.NAT("Milliy Majlis Elchibeyni lavozimidan mahrum qilib, vakolatlarini Haydar Aliyevga berdi.", "H. Aliyev ziddiyatli ahvolni yumshatib, o‘n yil tinch taraqqiyotni ta’minladi", "Ozarbayjonda fuqarolar urushi kuchaydi", "Elchibey hokimiyatga qaytdi", "Ozarbayjon Armanistonga qo‘shildi", "Tinch taraqqiyot.")
t.NAT("2008-yil avgustda Gruziya, Rossiya, Janubiy Osetiya va Abxaziya ishtirokida harbiy to‘qnashuv bo‘ldi.", "Rossiya Abxaziya va Janubiy Osetiyaning mustaqilligini tan oldi", "Gruziya Abxaziyani to‘liq qaytardi", "Rossiya va Gruziya ittifoq tuzdi", "Janubiy Osetiya Gruziyaga qo‘shildi", "Rossiya mustaqillikni tan oldi.")
t.NAT("Serj Sargsyanning bosh vazirlikka saylanishiga qarshi norozilik namoyishlari boshlandi.", "u iste’foga chiqib, hokimiyatga Nikol Pashinyan keldi", "Sargsyan umrbod rahbar bo‘ldi", "Armaniston Rossiyaga qo‘shildi", "namoyishchilar qamaldi va o‘zgarish bo‘lmadi", "Pashinyan hokimiyatga keldi.")
t.NAT("2023-yilda Tog‘li Qorabog‘da Ozarbayjon suvereniteti tiklandi.", "Armaniston va Rossiya munosabatlarida sovuqlik yuzaga keldi", "Armaniston Rossiya bilan yanada yaqinlashdi", "Armaniston KXShTga ko‘proq badal to‘ladi", "Ozarbayjon Qorabog‘dan chiqdi", "Sovuqlik yuzaga keldi.")
t.TF("Armanistonda YIMning 50% dan ko‘pi xizmat ko‘rsatish sohasiga to‘g‘ri keladi.", True, "To‘g‘ri.")
t.TF("Z. Gamsaxurdiya millatlararo munosabatlarni yaxshilab, gruzin-abxaz mojarosini hal qildi.", False, "Noto‘g‘ri: u millatlararo munosabatlarni keskinlashtirib, mojaroni keltirib chiqardi.")
t.TF4([("1992-yil iyunda Shevardnadze gruzin-osetin urushini to‘xtatdi.", True), ("Saakashvili hukumati korrupsiyaga chek qo‘ydi.", True),
       ("2003-yil dekabrda H. Aliyev vafotidan keyin Ilhom Aliyev prezident bo‘ldi.", True), ("2025-yil martda Armaniston KXShTga badallarni oshirdi.", False)],
      "4-noto‘g‘ri: badal to‘lashdan bosh tortdi.")
t.MUL([("Ozarbayjon neft va gaz zaxirasiga boy.", True),
       ("2024-yil dekabrda Irakliy Kobaxidze Gruziya bosh vaziri etib saylandi.", True),
       ("Armanistonning Turkiya bilan chegaralari doimo ochiq bo‘lgan.", False)],
      "III noto‘g‘ri: Ozarbayjon va Turkiya bilan chegaralari amalda yopiq.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Gruziya mustaqillik akti", "H. Aliyev prezident etib saylandi", "Qorabog‘da o‘t ochishni to‘xtatish kelishuvi", "«Atirgullar inqilobi»", "«Besh kunlik urush»", "«Baxmal inqilob»"],
      "1991 → 1993 → 1994 → 2003 → 2008 → 2018.")
t.MATCH("Rahbarlarni davlatlari bilan moslashtiring.", ["Haydar Aliyev", "Eduard Shevardnadze", "Levon Ter-Petrosyan", "Nikol Pashinyan"],
        ["Ozarbayjon prezidenti (1993)", "Gamsaxurdiyadan keyin Gruziya rahbari", "Armanistonning birinchi prezidenti", "2018-yildan Armaniston rahbari", "Gruziya bosh vaziri (2024)"], 'abcd',
        "H. Aliyev – Ozarbayjon; Shevardnadze – Gruziya; Ter-Petrosyan – Armaniston; Pashinyan – Armaniston (2018).")
t.VENN("Gruziya", "Armaniston",
       [("«Atirgullar inqilobi»", 1), ("Abxaziya va Janubiy Osetiya muammosi", 1),
        ("«Baxmal inqilob»", 2), ("Tog‘li Qorabog‘ masalasida Rossiyaga tayangan", 2),
        ("1991-yilda referendum orqali mustaqillik", 3)],
       "Ikkala davlatda ham 1991-yilda referendum o‘tkazilgan.")
t.MAPMATCH('kavkazorti', ['Boku', 'Tbilisi', 'Yerevan', 'Tog‘li Qorabog‘'],
           ["1992-yilda davlat to‘ntarishi bo‘lgan Ozarbayjon poytaxti", "Gamsaxurdiyaga qarshi janglar bo‘lgan Gruziya poytaxti", "2018-yilgi «Baxmal inqilob» bo‘lgan Armaniston poytaxti", "Arman–ozarbayjon urushlari bo‘lgan hudud"],
           "1 – Boku; 2 – Tbilisi; 3 – Yerevan; 4 – Tog‘li Qorabog‘.")
