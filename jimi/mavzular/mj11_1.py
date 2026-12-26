from qlib import Topic
TOPICS = {}

# 1-mavzu. XX asr oxiri – XXI asr boshlarida xalqaro munosabatlar
t = Topic('e11j1', 11201); TOPICS['e11j1'] = t
t.B("Jahon tarixi eng yangi davrining uchinchi bosqichi qaysi yildan boshlanib, hozirgi kungacha bo‘lgan voqealarni o‘rganadi?", "1991-yildan", "1945-yildan", "1918-yildan", "2001-yildan", "1991-yildan.")
t.B("SSSRning tarqalib ketishi bilan qirq yildan ortiq hukmronlik qilgan qaysi dunyo tartibi yakuniga yetdi?", "ikki qutbli dunyo tartibi", "ko‘p qutbli dunyo tartibi", "Versal–Vashington tizimi", "Vena tizimi", "Ikki qutbli dunyo tartibi.")
t.B("1990-yillar boshlarida xalqaro munosabatlar tizimida tub burilishga nima sabab bo‘ldi?", "Markaziy va Sharqiy Yevropada sotsializmning qulashi va SSSRning parchalanishi", "Ikkinchi jahon urushining tugashi", "BMTning tuzilishi", "Xitoyda inqilob g‘alabasi", "Sotsializmning qulashi va SSSRning parchalanishi.")
t.B("Totalitar mafkura barham topgach vujudga kelgan mafkuraviy bo‘shliqqa qanday g‘oyalar kirib keldi?", "progressiv g‘oyalar bilan birga millatchilik, diniy mutaassiblik, tajovuzkorlik g‘oyalari", "faqat demokratik g‘oyalar", "faqat kommunistik g‘oyalar", "faqat liberal g‘oyalar", "Ijobiy va salbiy g‘oyalar birga kirib keldi.")
t.B("XXI asr boshlarida insoniyat duch kelgan eng xavfli muammolardan biri nima bo‘lib qoldi?", "xalqaro terrorizm", "feodal tarqoqlik", "qullik", "mustamlakachilik", "Xalqaro terrorizm.")
t.B("1993-yilda BMT Bosh Assambleyasining 48-sessiyasida xalqaro terrorizm xavfi haqida kim nutq so‘zlagan?", "Islom Karimov", "Bill Klinton", "Boris Yelsin", "Jorj Bush", "O‘zbekistonning birinchi Prezidenti Islom Karimov.")
t.B("XXI asr boshlarida muqobil markazlarga aylana boshlagan jadal rivojlanayotgan davlatlar qatoriga qaysilar kiradi?", "Xitoy, Hindiston, Braziliya, Turkiya", "Belgiya, Gollandiya, Daniya, Norvegiya", "Albaniya, Moldova, Gruziya, Armaniston", "Chili, Peru, Urugvay, Paragvay", "Xitoy, Hindiston, Braziliya, Turkiya, Saudiya Arabistoni, Meksika va boshqalar.")
t.B("Shanxay Hamkorlik Tashkiloti (SHHT) qanday tashkilot?", "mintaqaviy xavfsizlik va iqtisodiy hamkorlik tashkiloti", "harbiy blok", "neft eksport qiluvchilar tashkiloti", "sport tashkiloti", "Mintaqaviy xavfsizlik va iqtisodiy hamkorlik tashkiloti, 2001-yil.")
t.B("BRIKS nomi qanday hosil bo‘lgan?", "Braziliya, Rossiya, Hindiston, Xitoy va JAR nomlarining bosh harflaridan", "tashkilot asoschisi ismidan", "tashkil topgan shahar nomidan", "ingliz tilidagi «g‘isht» so‘zidan", "BRICS – besh davlat nomining bosh harflari.")
t.B("Jahon mamlakatlarining iqtisodiy, siyosiy, madaniy va diniy jihatdan birlashib borishi qanday ataladi?", "globallashuv", "modernizatsiya", "mintaqalashuv", "plyuralizm", "Globallashuv.")
t.B("An’anaviy jamiyatdan yangilangan jamiyatga, agrar sivilizatsiyadan industrial sivilizatsiyaga o‘tish jarayoni nima?", "modernizatsiya", "globallashuv", "integratsiya", "totalitarizm", "Modernizatsiya.")
t.B("«Sovuq urush» davrida kapitalistik dunyo va sotsialistik lagerga kirmagan barcha mamlakatlar qanday atalgan?", "«uchinchi dunyo»", "«ko‘p qutbli dunyo»", "«katta yettilik»", "«yangi dunyo»", "«Uchinchi dunyo».")
t.NAT("Sharqiy Yevropada sotsializm quladi va SSSR parchalandi.", "«ikki qutbli dunyo» modeli barham topib, ko‘p qutbli dunyo tashkil topa boshladi", "«sovuq urush» kuchaydi", "Varshava shartnomasi tashkiloti mustahkamlandi", "SSSR qayta tiklandi", "Ikki qutbli dunyo modeli barham topdi.")
t.NAT("2001-yil 11-sentyabrda Nyu-York va Vashingtonda terroristik aktlar amalga oshirildi.", "jahon jamoatchiligi terrorizmga qarshi birlashishga undaldi", "BMT tarqatib yuborildi", "AQSH NATOdan chiqdi", "«sovuq urush» qayta boshlandi", "Terrorizmga qarshi birlashuv.")
t.NAT("SHHT (2001) va BRIKS (2009) paydo bo‘lib, a’zolari safi kengaydi.", "jahondagi kuchlar nisbatiga ta’sir ko‘rsatib, ko‘p qutbli dunyo modeli shakllana boshladi", "ikki qutbli dunyo tiklandi", "globallashuv to‘xtadi", "BMT o‘z faoliyatini tugatdi", "Ko‘p qutbli dunyo modeli shakllana boshladi.")
t.TF("1990-yillar oxirida Tropik va Janubiy Afrika qonli urushlar, davlat to‘ntarishlari, partizanlik harakatlari maydoniga aylandi.", True, "To‘g‘ri.")
t.TF("BRIKS 2001-yilda, SHHT esa 2009-yilda tuzilgan.", False, "Noto‘g‘ri: SHHT – 2001, BRIKS – 2009.")
t.TF4([("XXI asr birinchi choragida jahon iqtisodiyotining integratsiyalashuvi jadallashdi.", True),
       ("Globallashuv kuchayib, mintaqalashuv jarayoni butunlay to‘xtadi.", False),
       ("Iqtisodiy hayotning globallashuvi va ekologiya muammolarining keskinlashuvi xalqaro barqarorlikka xavf soldi.", True),
       ("Ko‘p qutbli dunyoda bitta davlat boshqalaridan to‘liq ustun bo‘ladi.", False)],
      "2 – noto‘g‘ri: mintaqalashuv kuchaymoqda; 4 – noto‘g‘ri: ko‘p qutbli dunyoda bir-biridan ustun bo‘lmagan bir nechta markaz bo‘ladi.")
t.MUL([("Ikki qutbli dunyo tizimi qirq yildan ortiq hukmronlik qilgan.", True),
       ("XXI asr boshida G‘arb davlatlarining rivojlanayotgan mamlakatlar bilan yaqinlashuvi yuz berdi.", True),
       ("Xalqaro terrorizm faqat XXI asrda paydo bo‘lgan hodisa.", False)],
      "III noto‘g‘ri: terrorizm insoniyatga o‘tgan asrlardan buyon ma’lum.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["SSSR parchalandi", "BMT BA 48-sessiyasida xalqaro terrorizm xavfi haqida nutq so‘zlandi", "SHHT tuzildi", "Nyu-York va Vashingtonda terroristik aktlar sodir bo‘ldi", "BRIKS tuzildi"],
      "1991 → 1993 → 2001 → 2001-yil 11-sentyabr → 2009.")
t.VENN("SHHT", "BRIKS",
       [("2001-yilda tuzilgan", 1), ("mintaqaviy xavfsizlik tashkiloti", 1),
        ("2009-yilda tuzilgan", 2), ("nomi a’zo davlatlar nomlarining bosh harflaridan olingan", 2),
        ("ko‘p qutbli dunyo modelining shakllanishiga ta’sir ko‘rsatgan", 3)],
       "SHHT – 2001, xavfsizlik; BRIKS – 2009, bosh harflar; ikkalasi ko‘p qutbli dunyoga ta’sir qilgan.")
t.MAPN('globe', ['Nyu-York', 'London', 'Pekin', 'Braziliya'],
       "2001-yil 11-sentyabrda terroristik akt amalga oshirilgan shahar xaritada qaysi raqam bilan belgilangan?",
       "1 – Nyu-York (Vashington bilan birga).", ask_idx=0)

# 2-mavzu. Sharqiy Yevropada demokratik inqiloblar
t = Topic('e11j2', 11202); TOPICS['e11j2'] = t
t.B("Sharqiy Yevropada demokratik o‘zgarishlarni boshlab bergan mamlakat qaysi?", "Polsha", "Ruminiya", "Vengriya", "Bolgariya", "Polsha.")
t.B("1990-yilgi Polsha prezidentlik saylovida qaysi kasaba uyushmasi yetakchisi g‘alaba qozondi?", "«Birdamlik» yetakchisi Lex Valensa", "PBIP yetakchisi", "Milliy qutqarish qo‘mitasi raisi", "«Birlik» rahbari", "Lex Valensa.")
t.B("PBIP qisqartmasi nimani bildiradi?", "Polsha birlashgan ishchi partiyasi", "Polsha bosh ijroiya palatasi", "Pragadagi birlashgan islohot partiyasi", "Polsha bank instituti", "Polsha birlashgan ishchi partiyasi.")
t.B("Ruminiyada kommunistik rejimning qulashiga qaysi shahardagi tinch namoyishning o‘qqa tutilishi sabab bo‘ldi?", "Timishoara", "Buxarest", "Sofiya", "Budapesht", "1989-yil dekabr, Timishoara.")
t.B("Ruminiyada qo‘zg‘olon jarayonida hokimiyat qaysi organ qo‘liga o‘tdi?", "Milliy qutqarish qo‘mitasi", "«Birdamlik»", "Xalq fronti", "Davlat dumasi", "Milliy qutqarish qo‘mitasi.")
t.B("1990-yilgi saylovlarda Ruminiya prezidenti etib kim saylandi?", "Ion Iliesku", "Lex Valensa", "Slobodan Miloshevich", "Vatslav Gavel", "Milliy qutqarish qo‘mitasi raisi Ion Iliesku.")
t.B("Berlin devori qachon vayron bo‘ldi?", "1989-yil 9-noyabrda", "1990-yil 3-oktyabrda", "1991-yil 8-dekabrda", "1989-yil dekabrda", "1989-yil 9-noyabr.")
t.B("Ikki nemis davlatining birlashishiga asos bo‘lgan shartnoma qayerda imzolandi?", "Moskvada", "Bonnda", "Berlinda", "Parijda", "1990-yil, Moskva.")
t.B("Oltita respublikadan tashkil topgan Yugoslaviyadan 1991–1992-yillarda qaysi respublikalar ajralib chiqdi?", "Sloveniya, Xorvatiya, Bosniya va Makedoniya", "Serbiya va Chernogoriya", "Chexiya va Slovakiya", "Kosovo va Albaniya", "Sloveniya, Xorvatiya, Bosniya, Makedoniya.")
t.B("Serbiyada qaysi avtonom o‘lka bilan bog‘liq inqiroz vujudga keldi?", "Kosovo", "Bosniya", "Xorvatiya", "Sloveniya", "Kosovo.")
t.B("NATO qo‘shinlari Yugoslaviyani qachon bombardimon qildi?", "1999-yilda", "1991-yilda", "1995-yilda", "2006-yilda", "1999-yilda.")
t.B("Chernogoriya Serbiyadan qachon ajralib chiqdi?", "2006-yilgi referendum natijasida", "1992-yilda", "1999-yilda", "2008-yilda", "2006-yil referendumi; Yugoslaviya barham topdi.")
t.B("Chexiya va Slovakiya Respublikalari jahon xaritasida qachondan paydo bo‘ldi?", "1993-yil 1-yanvardan", "1992-yil 1-yanvardan", "1990-yil 3-oktyabrdan", "1989-yil 9-noyabrdan", "1993-yil 1-yanvardan.")
t.B("Demokratik inqiloblardan keyin Sharqiy Yevropa davlatlari rivojlanishning iqtisodiy va siyosiy yo‘nalishi etib nimani tanladi?", "Yevropa Ittifoqini", "Varshava shartnomasini", "MDHni", "SHHTni", "Yevropa Ittifoqini (YI).")
t.NAT("Yugoslaviyada sotsialistik tuzum quladi.", "millatchi va ayirmachi kuchlar faollashib, etnik ziddiyatlar keskinlashdi", "federatsiya mustahkamlandi", "Yugoslaviya YIga a’zo bo‘ldi", "mamlakat tinch rivojlandi", "Respublikalar ajralib chiqdi, etnik ziddiyatlar keskinlashdi.")
t.NAT("Bosniyada etnik nizolar avj oldi.", "BMT tinchliksevar kuchlari kiritilib, urush harakatlari to‘xtatildi", "Bosniya Serbiyaga qo‘shildi", "NATO Bosniyadan chiqdi", "mojaro Chexiyaga tarqaldi", "BMT tinchliksevar kuchlari kiritildi.")
t.NAT("Sharqiy Yevropada bozor iqtisodiyotiga jadal o‘tildi.", "inflyatsiya va ishsizlik o‘sib, turmush darajasi vaqtincha pasaydi", "narxlar darhol tushib ketdi", "ishsizlik butunlay yo‘qoldi", "sotsialistik tuzum tiklandi", "Vaqtinchalik qiyinchiliklar va norozilik.")
t.TF("Chexoslovakiya milliy muammolarni hal qilishning tinch yo‘lini tanladi.", True, "To‘g‘ri: 1992-yil referendumi, 1993-yil 1-yanvar.")
t.TF("Ruminiyada kommunistik rejim hech qanday to‘qnashuvsiz, tinch yo‘l bilan qulagan.", False, "Noto‘g‘ri: jiddiy harbiy to‘qnashuv bo‘lib, mingdan ortiq kishi halok bo‘ldi.")
t.MUL([("Polshada «Birdamlik» faoliyati SSSRdagi «qayta qurish»dan oldin boshlangan.", True),
       ("Kosovoning asosiy aholisi musulmon albanlardir.", True),
       ("1990–1992-yillarda Chexoslovakiya, Bolgariya, Vengriyada sotsialistik rejimlar saqlanib qoldi.", False)],
      "III noto‘g‘ri: bu mamlakatlarda sotsialistik rejimlar barham topdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Berlin devori vayron bo‘ldi", "Lex Valensa Polsha prezidenti etib saylandi", "Chexiya va Slovakiya mustaqil davlat sifatida paydo bo‘ldi", "NATO Yugoslaviyani bombardimon qildi", "Chernogoriya Serbiyadan ajralib chiqdi"],
      "1989 → 1990 → 1993 → 1999 → 2006.")
t.VENN("Polsha", "Ruminiya",
       [("«Birdamlik» kasaba uyushmasi", 1), ("Lex Valensa prezident bo‘lgan", 1),
        ("Timishoaradagi namoyish o‘qqa tutilgan", 2), ("Ion Iliesku prezident bo‘lgan", 2),
        ("sotsialistik rejim barham topgan", 3)],
       "Polsha – «Birdamlik», Valensa; Ruminiya – Timishoara, Iliesku; ikkalasida sotsialistik rejim qulagan.")
t.MAPN('europe', ['Varshava', 'Berlin', 'Praga', 'Belgrad'],
       "1999-yilda NATO bombardimon qilgan Yugoslaviyaning poytaxti xaritada qaysi raqam bilan belgilangan?",
       "4 – Belgrad.", ask_idx=3)

# 3-mavzu. Sovet davlatining parchalanishi
t = Topic('e11j3', 11203); TOPICS['e11j3'] = t
t.B("Qozog‘iston rahbari etib G. V. Kolbin tayinlanishiga qarshi talabalar namoyishi qayerda va qachon bo‘ldi?", "1986-yil, Olmaotada", "1988-yil, Sumgaitda", "1989-yil, Farg‘onada", "1990-yil, O‘shda", "1986-yil, Olmaota.")
t.B("1988-yilda ozarbayjon-arman mojarosi qaysi shaharda yuz berdi?", "Sumgaitda", "Boku", "Yerevanda", "Olmaotada", "Sumgait.")
t.B("1990-yilda o‘zbek-qirg‘iz mojarosi qaysi shaharda yuz berdi?", "O‘shda", "Andijonda", "Bishkekda", "Farg‘onada", "O‘sh shahrida.")
t.B("1987-yilda qaysi xalq o‘z avtonomiyasini tiklash uchun milliy harakat tuzdi?", "qrim tatarlari", "chechenlar", "boshqirdlar", "abxazlar", "Qrim tatarlari.")
t.B("GKCHP qanday tashkilot edi?", "Favqulodda holat bo‘yicha davlat qo‘mitasi", "Davlat xavfsizlik qo‘mitasi", "Kommunistik partiya markaziy qo‘mitasi", "Mustaqil davlatlar kengashi", "1991-yil avgust.")
t.B("1991-yil 8-dekabrda SSSR siyosiy birlik sifatida tugatilganligini qaysi davlatlar rahbarlari e’lon qildi?", "Rossiya, Ukraina va Belorussiya", "Rossiya, Qozog‘iston va O‘zbekiston", "Ukraina, Moldova va Gruziya", "Latviya, Litva va Estoniya", "Rossiya, Ukraina, Belorussiya.")
t.B("1991-yil dekabrda Markaziy Osiyoning beshta respublikasi rahbarlari qaysi shaharda uchrashdi?", "Ashxobodda", "Toshkentda", "Olmaotada", "Bishkekda", "Ashxobod.")
t.B("SSSR xalqaro huquq subyekti sifatida faoliyatini tugatganligi ta’kidlangan deklaratsiya qayerda qabul qilindi?", "Olmaotada", "Minskda", "Ashxobodda", "Moskvada", "1991-yil dekabr, Olmaota.")
t.B("Qaysi davlat 2009-yilda MDH tarkibidan chiqdi?", "Gruziya", "Turkmaniston", "Ukraina", "Moldova", "Gruziya.")
t.B("MDH faoliyatida Turkmaniston qanday maqomga ega?", "assotsiatsiyalashgan (hamfikr) a’zo", "to‘liq a’zo", "kuzatuvchi", "ta’sischi emas", "Assotsiatsiyalashgan a’zo.")
t.B("Rossiya bilan Ukraina o‘rtasida qaysi masalalarda keskin bahslar ketdi?", "Qora dengiz flotini bo‘lish va Sevastopol maqomi", "Kuril orollari", "Kaliningrad", "Boltiq dengizi floti", "Qora dengiz floti va Sevastopol.")
t.B("Mustaqil Davlatlar Hamdo‘stligining bayrog‘i qachon qabul qilingan?", "1996-yil 19-yanvarda", "1991-yil 8-dekabrda", "1992-yil 1-yanvarda", "1993-yil 22-yanvarda", "1996-yil 19-yanvar.")
t.B("Ko‘ppartiyaviylik prinsipi qaysi tushunchaning yorqin ifodasi?", "mafkuraviy plyuralizm (ko‘pfikrlilik)", "totalitarizm", "avtoritarizm", "rejali iqtisodiyot", "Mafkuraviy plyuralizm.")
t.NAT("1991-yil avgustda GKCHP tuzildi.", "SSSRning parchalanish jarayoni yanada tezlashdi", "SSSR mustahkamlandi", "Boltiqbo‘yi respublikalari SSSRga qaytdi", "«qayta qurish» boshlandi", "Parchalanish tezlashdi.")
t.NAT("SSSR parchalanishining salbiy ta’sirini kamaytirish zarurati tug‘ildi.", "Mustaqil Davlatlar Hamdo‘stligi tashkil qilindi", "Varshava shartnomasi tuzildi", "Yevropa Ittifoqi tuzildi", "SHHT tashkil topdi", "MDH tashkil qilindi.")
t.NAT("SSSR tarqalib ketdi.", "sobiq ittifoqdosh respublikalar o‘rtasidagi an’anaviy iqtisodiy aloqalar buzildi", "rejali iqtisodiyot kuchaydi", "Rossiyaning jahon xo‘jaligidagi ishtiroki keskin oshdi", "chegara muammolari yo‘qoldi", "An’anaviy iqtisodiy aloqalar buzildi.")
t.TF("1991-yil oxiriga kelib barcha sovet respublikalari mustaqil bo‘ldi.", True, "To‘g‘ri.")
t.TF("Boltiqbo‘yi respublikalari 1991-yil oxirida MDH tarkibiga kirdi.", False, "Noto‘g‘ri: Latviya, Litva, Estoniya MDHga kirmadi.")
t.TF4([("1990-yili ko‘plab respublikalar mustaqillik deklaratsiyalarini qabul qildi.", True),
       ("SSSR parchalanishi natijasida ikki qutbli dunyo tizimi barham topdi.", True),
       ("Ukraina MDH faoliyatida faol qatnashmoqda.", False),
       ("SSSR parchalangach respublika qonunlarining ittifoq qonunlariga nisbatan ustunligi ta’minlandi.", True)],
      "3 – noto‘g‘ri: Ukraina MDH faoliyatida qatnashmayapti.")
t.MUL([("Tojikiston va Moldovadagi fuqarolararo mojarolarni bartaraf qilishda Rossiya qatnashdi.", True),
       ("Mustaqillikka erishgan respublikalar Rossiya ta’siriga qaytadan tushib qolmaslik uchun ehtiyotkorlik bilan harakat qildi.", True),
       ("Sobiq sovet respublikalarining barchasida rejali iqtisodiyot saqlanib qoldi.", False)],
      "III noto‘g‘ri: asosiy qismi bozor iqtisodiyoti yo‘lini tanladi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Olmaotadagi talabalar namoyishi", "Sumgaitdagi ozarbayjon-arman mojarosi", "Farg‘ona voqealari", "O‘shdagi o‘zbek-qirg‘iz mojarosi", "GKCHPning tuzilishi"],
      "1986 → 1988 → 1989 → 1990 → 1991.")
t.VENN("Ashxobod uchrashuvi (1991)", "Olmaota uchrashuvi (1991)",
       [("Turkmaniston poytaxtida o‘tgan", 1), ("Markaziy Osiyoning beshta respublikasi rahbarlari ishtirok etgan", 1),
        ("Qozog‘istonda o‘tgan", 2), ("SSSR faoliyatini tugatganligi haqida deklaratsiya qabul qilingan", 2),
        ("1991-yil dekabrda bo‘lib o‘tgan", 3)],
       "Ashxobod – Markaziy Osiyo beshligi; Olmaota – deklaratsiya; ikkalasi 1991-yil dekabrda.")
t.MAPN('eurasia', ['Minsk', 'Olmaota', 'Ashxobod', 'Moskva'],
       "1991-yil dekabrda SSSR xalqaro huquq subyekti sifatida faoliyatini tugatganligi haqidagi deklaratsiya qabul qilingan shahar xaritada qaysi raqamda?",
       "2 – Olmaota.", ask_idx=1)

# 4-mavzu. 1991–2017-yillarda Rossiya Federatsiyasi
t = Topic('e11j4', 11204); TOPICS['e11j4'] = t
t.B("Rossiyada narxlar qachondan erkin qo‘yib yuborildi?", "1992-yil 1-yanvardan", "1991-yil 8-dekabrdan", "1993-yil dekabrdan", "1999-yil dekabrdan", "1992-yil 1-yanvardan.")
t.B("1999-yilga kelib Rossiyaning tashqi qarzi qancha bo‘ldi?", "130 milliard dollardan oshdi", "13 milliard dollar", "1,3 trillion dollar", "30 milliard dollar", "130 mlrd dollardan ortiq.")
t.B("1993-yilda Xalq deputatlari syezdi va Oliy Sovetni tarqatib yuborgan Rossiya prezidenti kim?", "Boris Yelsin", "Vladimir Putin", "Mixail Gorbachyov", "Dmitriy Medvedev", "Boris Yelsin.")
t.B("1993-yil farmoni bilan qaysi yangi hokimiyat organlariga saylovlar belgilandi?", "Federatsiya Kengashi va Davlat Dumasi", "Oliy Sovet va Xalq deputatlari syezdi", "Siyosiy byuro va Markaziy qo‘mita", "Senat va Vakillar palatasi", "Federatsiya Kengashi va Davlat Dumasi.")
t.B("Rossiyaning yangi Konstitutsiyasi qabul qilinishi bilan nima barham topdi?", "hokimiyatning sovet tizimi", "prezidentlik lavozimi", "federativ tuzum", "Davlat Dumasi", "Sovet tizimi barham topdi.")
t.B("1992-yil martda Federativ Shartnomani qaysi subyektlar imzolamadi?", "Tatariston va Checheniston", "Boshqirdiston va Yoqutiston", "Moskva va Sankt-Peterburg", "Qrim va Sevastopol", "Tatariston va Checheniston.")
t.B("Tatariston prezidenti etib kim saylangan edi?", "M. Shaymiyev", "B. Yelsin", "J. Dudayev", "V. Putin", "M. Shaymiyev.")
t.B("Tatariston federal hokimiyat bilan vakolatlarni taqsimlash to‘g‘risidagi shartnomani qachon imzoladi?", "1994-yilda", "1992-yilda", "1996-yilda", "2000-yilda", "1994-yilda.")
t.B("1994-yilda Rossiyani G7 ga taklif qilgan AQSH prezidenti kim?", "Bill Klinton", "Jorj Bush", "Barak Obama", "Ronald Reygan", "Bill Klinton.")
t.B("Rossiya bilan Yaponiya o‘rtasida tinchlik shartnomasi imzolanishiga qaysi muammo to‘sqinlik qildi?", "Janubiy Kuril orollari muammosi", "Saxalin neft koni", "Koreya muammosi", "Qora dengiz floti", "Janubiy Kuril orollari.")
t.B("Boris Yelsin qachon iste’foga chiqdi?", "1999-yil dekabrda", "2000-yil martda", "1996-yilda", "1993-yil dekabrda", "1999-yil dekabr.")
t.B("2008-yil avgustdagi Rossiya–Gruziya harbiy mojarosi qanday nom oldi?", "«Besh kunlik urush»", "«Olti kunlik urush»", "«Yuz kunlik urush»", "«Qishki urush»", "«Besh kunlik urush».")
t.B("2014-yil 16-martdagi referendumdan so‘ng Rossiya tarkibiga qaysi subyektlar kiritildi?", "Qrim Respublikasi va Sevastopol shahri", "Donetsk va Lugansk", "Abxaziya va Janubiy Osetiya", "Zaporojye va Xerson", "Qrim va Sevastopol; ko‘pchilik davlatlar tan olmadi.")
t.B("O‘zbekiston va Rossiya o‘rtasida diplomatik munosabatlar qachon o‘rnatilgan?", "1992-yil 20-martda", "1991-yil 8-dekabrda", "1993-yil 1-yanvarda", "2017-yilda", "1992-yil 20-mart.")
t.NAT("1992-yil 1-yanvardan narxlar erkin qo‘yib yuborildi.", "narxlar keskin ko‘tarilib, aholi soni urushdan keyin birinchi marta kamaya boshladi", "aholi farovonligi tez oshdi", "inflyatsiya to‘xtadi", "tashqi qarz yo‘qoldi", "Narxlar keskin oshdi, aholi kamaydi.")
t.NAT("Oliy Sovet rahbariyati prezident farmonini konstitutsiyaga xilof deb hisoblab, unga qarshi chiqdi.", "Oliy Sovet binosi qo‘shinlar tomonidan o‘rab olinib, tankdan o‘qqa tutildi", "prezident iste’foga chiqdi", "farmon bekor qilindi", "SSSR tiklandi", "Oliy Sovet binosi o‘qqa tutildi.")
t.NAT("NATOning Sharqqa kengayishi va 1999-yilda Yugoslaviyaning bombardimon qilinishi.", "Rossiya va AQSH munosabatlari sovuqlashdi", "Rossiya NATOga a’zo bo‘ldi", "G7 tarqatib yuborildi", "Rossiya–AQSH xartiyasi imzolandi", "Munosabatlar sovuqlashdi.")
t.TF("Janubiy Koreya bilan aloqalarning yo‘lga qo‘yilishi Rossiya va Shimoliy Koreya munosabatlarining sovuqlashuviga olib keldi.", True, "To‘g‘ri.")
t.TF("Keng miqyosli xususiylashtirish natijasida Rossiya 1990-yillardayoq haqiqiy bozor iqtisodiga o‘tdi.", False, "Noto‘g‘ri: haqiqiy bozor iqtisodiga o‘tilmadi.")
t.TF4([("1993-yil dekabrda Federatsiya Kengashi va Davlat Dumasiga saylovlar bo‘ldi.", True),
       ("Vladimir Putin 2000-yil martda prezident etib saylandi.", True),
       ("1992-yilda Tatariston ham o‘z davlat mustaqilligini e’lon qildi.", True),
       ("Hujum qurollarini qisqartirish to‘g‘risidagi shartnoma Rossiya va Xitoy o‘rtasida imzolangan.", False)],
      "4 – noto‘g‘ri: Rossiya va AQSH o‘rtasida (1993).")
t.MUL([("Yelsin va Jorj Bush Rossiya–AQSH hamkorligi va do‘stligi to‘g‘risidagi xartiyani imzolagan.", True),
       ("Yaponiya Rossiya iqtisodiyotiga katta investitsiya kiritdi.", True),
       ("Checheniston federal markaz bilan vakolatlarni taqsimlash shartnomasini birinchilardan bo‘lib imzoladi.", False)],
      "III noto‘g‘ri: Checheniston har qanday shartnomani rad etdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["narxlar erkin qo‘yib yuborildi", "Federativ Shartnoma imzolandi", "Federatsiya Kengashi va Davlat Dumasiga saylovlar bo‘ldi", "Yelsin iste’foga chiqdi", "Putin prezident etib saylandi", "«Besh kunlik urush»"],
      "1992-yil yanvar → 1992-yil mart → 1993-yil dekabr → 1999-yil dekabr → 2000-yil mart → 2008-yil avgust.")
t.VENN("Boris Yelsin", "Vladimir Putin",
       [("1993-yilda Oliy Sovetni tarqatib yuborgan", 1), ("1999-yil dekabrda iste’foga chiqqan", 1),
        ("2000-yil martda prezident etib saylangan", 2), ("kuchli davlat hokimiyati tarafdori ekanini ko‘rsatgan", 2),
        ("Rossiya Federatsiyasi prezidenti bo‘lgan", 3)],
       "Yelsin – 1993, 1999; Putin – 2000, kuchli hokimiyat; ikkalasi prezident.")
t.MAPN('rus', ['Moskva', 'Qozon', 'Grozniy', 'Qrim'],
       "Prezidenti M. Shaymiyev bo‘lgan, 1994-yilda federal markaz bilan shartnoma imzolagan respublikaning poytaxti xaritada qaysi raqamda?",
       "2 – Qozon (Tatariston).", ask_idx=1)
