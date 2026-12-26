from qlib import Topic, PLACES, REG
TOPICS = {}

# 1-mavzu. XX asr oxiri – XXI asr birinchi choragida xalqaro munosabatlar
t = Topic('y11j1', 11101); TOPICS['y11j1'] = t
t.B("Jahon tarixi eng yangi davrining uchinchi bosqichi qachondan boshlanadi?", "1991-yildan", "1945-yildan", "1989-yildan", "2001-yildan", "1991-yildan hozirgi kungacha.")
t.B("Xalqaro munosabatlarda qirq yildan ortiq hukmronlik qilgan dunyo tartibi qaysi?", "ikki qutbli dunyo", "ko‘p qutbli dunyo", "bir qutbli dunyo", "uchinchi dunyo", "Ikki qutbli dunyo tartibi.")
t.B("«Ikki qutbli dunyo» barham topishi qanday dunyoning tashkil topishiga sabab bo‘ldi?", "ko‘p qutbli dunyo", "bir qutbli dunyo", "totalitar dunyo", "agrar dunyo", "Ko‘p qutbli dunyo.")
t.B("1990-yillar oxirida qaysi mintaqa qonli urushlar va davlat to‘ntarishlari maydoniga aylandi?", "Tropik va Janubiy Afrika", "Lotin Amerikasi", "Janubi-sharqiy Osiyo", "Shimoliy Yevropa", "Tropik va Janubiy Afrika.")
t.B("XXI asr boshlarida insoniyat duch kelgan eng xavfli muammolardan biri qaysi?", "xalqaro terrorizm", "qullik", "feodal tarqoqlik", "krepostnoylik", "Xalqaro terrorizm.")
t.B("2001-yil 11-sentyabrdagi terroristik aktlar qaysi shaharlarda sodir bo‘lgan?", "Nyu-York va Vashington", "London va Parij", "Moskva va Kiyev", "Madrid va Rim", "Nyu-York va Vashington.")
t.B("Islom Karimov BMT Bosh Assambleyasining qaysi sessiyasida xalqaro terrorizm xavfi haqida so‘zlagan?", "48-sessiyasida (1993)", "78-sessiyasida (2023)", "72-sessiyasida (2017)", "56-sessiyasida (2001)", "1993-yil, 48-sessiya.")
t.B("SHHT qachon tuzilgan?", "2001-yilda", "2009-yilda", "1991-yilda", "1996-yilda", "2001-yilda.")
t.B("BRIKS qachon tuzilgan?", "2009-yilda", "2001-yilda", "1999-yilda", "2014-yilda", "2009-yilda.")
t.B("BRIKS nomidagi harflar qaysi davlatlarni bildiradi?", "Braziliya, Rossiya, Hindiston, Xitoy, JAR", "Belarus, Ruminiya, Italiya, Kanada, Shvetsiya", "Britaniya, Rossiya, Iroq, Koreya, Suriya", "Bolgariya, Rossiya, Indoneziya, Kuba, Serbiya", "Braziliya, Rossiya, Hindiston, Xitoy, JAR.")
t.B("Shavkat Mirziyoyev BMT BAning qaysi sessiyasida «Jahon miqyosida ishonch inqirozi kuzatilmoqda» degan?", "78-sessiyasida", "48-sessiyasida", "72-sessiyasida", "80-sessiyasida", "2023-yil sentyabr, 78-sessiya.")
t.B("COVID-19 pandemiyasi qachon butun dunyoga tarqalgan?", "2020-yil boshida", "2019-yil oxirida", "2021-yil o‘rtasida", "2022-yilda", "2020-yil boshida.")
t.B("JSST ma’lumotiga ko‘ra 2025-yil boshigacha dunyoda nechtadan ortiq odam COVID-19 bilan kasallangan?", "777 milliondan", "7 milliondan", "77 milliondan", "1 milliarddan", "777 mln dan ortiq (7 mln dan ortiq vafot).")
t.B("Jahon mamlakatlarining iqtisodiy, siyosiy, madaniy jihatdan birlashib borish jarayoni nima?", "globallashuv", "modernizatsiya", "totalitarizm", "mintaqalashuv", "Globallashuv.")
t.B("Agrar sivilizatsiyadan industrial sivilizatsiyaga o‘tish jarayoni nima deyiladi?", "modernizatsiya", "globallashuv", "integratsiya", "totalitarizm", "Modernizatsiya.")
t.B("Dastlab kapitalistik dunyo va sotsialistik lagerga kirmagan mamlakatlar qanday atalgan?", "«uchinchi dunyo»", "«ko‘p qutbli dunyo»", "«ikki qutbli dunyo»", "«yangi dunyo»", "«Uchinchi dunyo».")
t.NAT("Totalitar mafkura barham topib, mafkuraviy bo‘shliq vujudga keldi.", "progressiv g‘oyalar bilan birga millatchilik va diniy mutaassiblik g‘oyalari kirib keldi, lokal urushlar xavfi kuchaydi", "dunyo butunlay tinchidi", "barcha mojarolar to‘xtadi", "ikki qutbli dunyo tiklandi", "Lokal urushlar xavfi kuchaydi.")
t.NAT("2001-yil 11-sentyabrda AQSHda terroristik aktlar sodir bo‘ldi.", "jahon jamoatchiligi terrorizmga qarshi birlashishga undaldi", "terrorizm yo‘qoldi", "AQSH xalqaro munosabatlardan chiqdi", "BMT tarqatildi", "Terrorizmga qarshi birlashish.")
t.NAT("SHHT va BRIKS kabi tashkilotlar paydo bo‘lib, a’zolari kengaydi.", "jahondagi kuchlar nisbatiga ta’sir ko‘rsatib, ko‘p qutbli dunyo shakllana boshladi", "ikki qutbli dunyo kuchaydi", "Xitoy va Hindiston zaiflashdi", "xalqaro savdo to‘xtadi", "Ko‘p qutbli dunyo shakllandi.")
t.NAT("2020-yilda COVID-19 pandemiyasi tarqaldi.", "fond birjalarida narxlar tushib, neft va oltin narxi pasaydi, ko‘plab korxonalar to‘xtadi", "jahon iqtisodiyoti tez o‘sdi", "neft narxi keskin oshdi", "onlayn ta’lim kamaydi", "Iqtisodiyotga katta zarba.")
t.TF("Pandemiya davrida masofaviy ish va onlayn ta’limning oshishi raqamli texnologiyalar ahamiyatini oshirdi.", True, "To‘g‘ri.")
t.TF("XXI asr boshida globallashuv kuchayib, mintaqalashuv jarayoni butunlay to‘xtadi.", False, "Noto‘g‘ri: globallashuv susayib, mintaqalashuv kuchaymoqda.")
t.TF4([("Xitoy, Hindiston, Braziliya, Turkiya xalqaro munosabatlarga kuchli ta’sir ko‘rsata boshladi.", True), ("Pandemiya yuk va yo‘lovchi tashish sohalariga katta zarar yetkazdi.", True),
       ("COVID-19 dan 2025-yil boshigacha 7 milliondan ortiq kishi vafot etgan.", True), ("SSSR parchalanishi ikki qutbli dunyoni mustahkamladi.", False)],
      "4-noto‘g‘ri: ikki qutbli dunyo barham topdi.")
t.MUL([("Isroil va «Hamas» o‘rtasidagi urush jahon hamjamiyati oldidagi muammolardan biri.", True),
       ("XXI asr birinchi choragida jahon iqtisodiyotining integratsiyalashuvi jadallashdi.", True),
       ("SHHT harbiy blok sifatida 1991-yilda tuzilgan.", False)],
      "III noto‘g‘ri: SHHT 2001-yilda mintaqaviy xavfsizlik va iqtisodiy hamkorlik tashkiloti sifatida tuzilgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["uchinchi bosqich boshlandi (SSSR tarqaldi)", "Islom Karimovning BMT 48-sessiyasidagi nutqi", "SHHT tuzildi va 11-sentyabr terakti", "BRIKS tuzildi", "COVID-19 pandemiyasi", "Mirziyoyevning BMT 78-sessiyasidagi nutqi"],
      "1991 → 1993 → 2001 → 2009 → 2020 → 2023.")
t.MATCH("Atamalarni izohi bilan moslashtiring.", ["Globallashuv", "Modernizatsiya", "Ko‘p qutbli dunyo", "Uchinchi dunyo"],
        ["mamlakatlarning iqtisodiy, siyosiy, madaniy birlashuvi", "agrar jamiyatdan industrial jamiyatga o‘tish", "bir-biridan ustun bo‘lmagan bir nechta markazli dunyo", "ikki lagerga kirmagan mamlakatlar", "ikki qutbli dunyo"], 'abcd',
        "Globallashuv – birlashuv; modernizatsiya – yangilanish; ko‘p qutbli dunyo – bir necha markaz; uchinchi dunyo – lagerlarga kirmaganlar.")
t.VENN("SHHT", "BRIKS",
       [("2001-yilda tuzilgan", 1), ("mintaqaviy xavfsizlik tashkiloti", 1),
        ("2009-yilda tuzilgan", 2), ("nomi a’zolar bosh harflaridan", 2),
        ("ko‘p qutbli dunyo shakllanishiga ta’sir ko‘rsatgan", 3)],
       "Ikkalasi ko‘p qutbli dunyo shakllanishiga ta’sir qilgan.")
t.MAPMATCH('globe', ['Nyu-York', 'Shanxay', 'Braziliya', 'Janubiy Afrika Respublikasi'],
           ["2001-yil 11-sentyabrda terakt sodir bo‘lgan shahar", "2001-yilda tuzilgan hamkorlik tashkiloti nomidagi shahar", "BRIKS nomidagi «B» harfi bilan belgilangan davlat", "BRIKS tarkibidagi yagona Afrika davlati"],
           "1 – Nyu-York; 2 – Shanxay; 3 – Braziliya; 4 – JAR.")

# 2-mavzu. Sharqiy Yevropada demokratik inqiloblar
t = Topic('y11j2', 11102); TOPICS['y11j2'] = t
t.B("Sharqiy Yevropada demokratik o‘zgarishlarni boshlab bergan mamlakat qaysi?", "Polsha", "Ruminiya", "Vengriya", "Bolgariya", "Polsha.")
t.B("Polshadagi muxolifat kasaba uyushmasi qanday nomlangan?", "«Birdamlik»", "«Qayta qurish»", "«Milliy qutqarish»", "«Plyuralizm»", "«Birdamlik».")
t.B("1990-yilda Polsha prezidenti etib kim saylandi?", "Lex Valensa", "Ion Iliesku", "Vatslav Gavel", "Boris Yelsin", "«Birdamlik» yetakchisi Lex Valensa.")
t.B("Siyosiy plyuralizm nimani anglatadi?", "ko‘pfikrlilik", "bir partiyaviylik", "totalitarizm", "markazlashuv", "Ko‘pfikrlilik.")
t.B("Ruminiyada qo‘zg‘olon qaysi shahardagi tinch namoyishning o‘qqa tutilishidan boshlangan?", "Timishoara", "Buxarest", "Sofiya", "Budapesht", "1989-yil dekabr, Timishoara.")
t.B("Ruminiyada hokimiyat qaysi qo‘mita qo‘liga o‘tdi?", "Milliy qutqarish qo‘mitasi", "Davlat favqulodda qo‘mitasi", "«Birdamlik» qo‘mitasi", "Xalq fronti", "Milliy qutqarish qo‘mitasi.")
t.B("1990-yilda Ruminiya prezidenti etib kim saylandi?", "Ion Iliesku", "Lex Valensa", "Nikolae Chaushesku", "Slobodan Miloshevich", "Ion Iliesku.")
t.B("Berlin devori qachon qulagan?", "1989-yil 9-noyabrda", "1990-yil 3-oktyabrda", "1991-yil 25-dekabrda", "1989-yil dekabrda", "1989-yil 9-noyabr.")
t.B("«Germaniya bilan munosabatlarni uzil-kesil tartibga solish to‘g‘risida»gi shartnoma qayerda imzolangan?", "Moskvada", "Berlinda", "Bonnda", "Parijda", "1990-yil, Moskva.")
t.B("Yugoslaviya Federativ Respublikasi nechta respublikadan iborat edi?", "oltita", "to‘rtta", "beshta", "sakkizta", "Oltita.")
t.B("Kosovoning asosiy aholisi kimlar?", "musulmon albanlar", "serblar", "xorvatlar", "makedonlar", "Musulmon albanlar.")
t.B("NATO qo‘shinlari Yugoslaviyani qachon bombardimon qilgan?", "1999-yilda", "1991-yilda", "2006-yilda", "1995-yilda", "1999-yilda.")
t.B("Chernogoriya Serbiyadan qachon ajralib chiqdi?", "2006-yilda", "1992-yilda", "1999-yilda", "2008-yilda", "2006-yilgi referendum natijasida.")
t.B("Chexiya va Slovakiya qachon mustaqil davlatlar sifatida paydo bo‘ldi?", "1993-yil 1-yanvarda", "1992-yilda", "1989-yilda", "2004-yilda", "1993-yil 1-yanvar.")
t.B("Bosniyadagi etnik nizolarni to‘xtatish uchun qaysi kuchlar kiritildi?", "BMT tinchliksevar kuchlari", "NATO qo‘shinlari", "Rossiya armiyasi", "Serbiya armiyasi", "BMT tinchliksevar kuchlari.")
t.NAT("1989-yildagi Polsha saylovlari PBIP obro‘si tushib ketganini ko‘rsatdi.", "1990-yilda «Birdamlik» yetakchisi Lex Valensa prezident etib saylandi", "PBIP yana hokimiyatni mustahkamladi", "Polsha SSSRga qo‘shildi", "saylovlar bekor qilindi", "Valensa saylandi.")
t.NAT("GDRda ijtimoiy-iqtisodiy va siyosiy inqiroz avj oldi.", "1989-yil noyabrda Berlin devori quladi, 1990-yilda ikki nemis davlati birlashdi", "GDR kuchaydi", "GFR GDRga qo‘shildi va sotsializm tiklandi", "Berlin devori mustahkamlandi", "Germaniya birlashdi.")
t.NAT("Yugoslaviyada sotsialistik tuzum qulab, millatchi va ayirmachi kuchlar faollashdi.", "1991–1992-yillarda Sloveniya, Xorvatiya, Bosniya va Makedoniya ajralib chiqdi", "Yugoslaviya mustahkamlandi", "barcha respublikalar Serbiyaga qo‘shildi", "Yugoslaviya YIga kirdi", "Respublikalar ajralib chiqdi.")
t.NAT("Sharqiy Yevropada bozor iqtisodiga jadal o‘tildi.", "inflyatsiya va ishsizlik o‘sib, aholi turmush darajasi vaqtincha pasaydi", "inflyatsiya yo‘qoldi", "ishsizlik darhol tugadi", "sotsializm qaytdi", "Vaqtincha qiyinchiliklar.")
t.TF("Chexoslovakiya milliy muammolarni hal qilishning tinch yo‘lini tanladi.", True, "To‘g‘ri.")
t.TF("Ruminiyada kommunistik rejim qon to‘kilmasdan, tinch yo‘l bilan qulagan.", False, "Noto‘g‘ri: jiddiy harbiy to‘qnashuv oqibatida qulagan, mingdan ortiq kishi halok bo‘lgan.")
t.TF4([("Sharqiy Yevropa davlatlari rivojlanish yo‘nalishi sifatida Yevropa Ittifoqini tanladi.", True), ("Kosovo albanlari «Kosovo Respublikasi»ni e’lon qildi.", True),
       ("Vengriya va Slovakiya rahbarlari Rossiya bilan iqtisodiy munosabatlarni tiklash tarafdori.", True), ("2025-yilga kelib Kosovo va Serbiya munosabatlari to‘liq yaxshilandi.", False)],
      "4-noto‘g‘ri: munosabat keskinligicha qolmoqda.")
t.MUL([("XXI asr boshida Sharqiy Yevropa davlatlarining asosiy qismi YI va NATOga a’zo bo‘ldi.", True),
       ("Polshada «Birdamlik» harakati SSSRdagi «qayta qurish»dan oldin boshlangan.", True),
       ("Chexoslovakiya bo‘linishi qonli urush bilan kechgan.", False)],
      "III noto‘g‘ri: referendum asosida tinch yo‘l bilan bo‘lingan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Berlin devori quladi", "Ion Iliesku prezident bo‘ldi", "Chexiya va Slovakiya paydo bo‘ldi", "NATO Yugoslaviyani bombardimon qildi", "Chernogoriya ajralib chiqdi", "Rossiya–Ukraina ziddiyati boshlandi"],
      "1989 → 1990 → 1993 → 1999 → 2006 → 2014.")
t.MATCH("Mamlakatlarni voqealar bilan moslashtiring.", ["Polsha", "Ruminiya", "Chexoslovakiya", "Yugoslaviya"],
        ["«Birdamlik» va Lex Valensa", "Timishoara qo‘zg‘oloni", "referendum orqali tinch bo‘linish", "Kosovo inqirozi va NATO bombardimoni", "Berlin devorining qulashi"], 'abcd',
        "Polsha – Birdamlik; Ruminiya – Timishoara; Chexoslovakiya – tinch bo‘linish; Yugoslaviya – Kosovo.")
t.VENN("Polshadagi o‘zgarishlar", "Ruminiyadagi o‘zgarishlar",
       [("«Birdamlik» kasaba uyushmasi", 1), ("tinch yo‘l bilan amalga oshdi", 1),
        ("Timishoara qo‘zg‘oloni", 2), ("mingdan ortiq kishi halok bo‘ldi", 2),
        ("1990-yilda yangi prezident saylandi", 3)],
       "Ikkala mamlakatda ham 1990-yilda yangi prezident saylangan.")
t.MAPMATCH('europe', ['Polsha', 'Berlin', 'Ruminiya', 'Kosovo'],
           ["Sharqiy Yevropada demokratik o‘zgarishlarni boshlab bergan mamlakat", "1989-yil 9-noyabrda devori qulagan shahar", "Timishoarada qo‘zg‘olon boshlangan mamlakat", "Musulmon albanlar o‘z respublikasini e’lon qilgan o‘lka"],
           "1 – Polsha; 2 – Berlin; 3 – Ruminiya; 4 – Kosovo.")
