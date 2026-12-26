from qlib import Topic, PLACES, REG
TOPICS = {}

# 21-mavzu. Buyuk Britaniyaning yuksalishi
t = Topic('y9j21', 9121); TOPICS['y9j21'] = t
t.B("Dunyodagi birinchi temir yo‘lni kim qurgan?", "Jorj Stefenson", "Jeyms Uatt", "Edmund Kartrayt", "Charlz Dilk", "Jorj Stefenson.")
t.B("Dunyodagi birinchi temir yo‘l qachon qurilgan?", "1825-yilda", "1810-yilda", "1832-yilda", "1848-yilda", "1825-yil, 40 km.")
t.B("Ishchilarning ittifoqlarga birlashishini taqiqlagan qonun qaysi yili qabul qilingan edi?", "1799-yilda", "1825-yilda", "1832-yilda", "1867-yilda", "1799-yilgi qonun bekor qilindi.")
t.B("Angliyadagi kasaba uyushmalari qanday atalgan?", "tred-yunionlar", "chartistlar", "luddchilar", "dominionlar", "Tred-yunionlar.")
t.B("Proletariatning birinchi mustaqil umummamlakat harakati qaysi?", "chartizm", "luddchilik", "puritanlik", "tred-yunionizm", "Chartizm (1836–1848).")
t.B("1848-yilda Angliyada qancha paxta qayta ishlangan?", "588 mln funt", "120 mln funt", "300 mln funt", "1 mlrd funt", "588 mln funt (1820-yilda 120 mln).")
t.B("1810-yilda Angliya sanoatida nechta bug‘ mashinasi ishlatilgan?", "5 mingta", "15 mingta", "26 mingta", "500 ta", "5 mingta.")
t.B("XIX asr 30–40-yillarida Angliya qanday nom oldi?", "«dunyo ustaxonasi»", "«dengizlar malikasi»", "«Qirol-Quyosh»", "«Kichik Parij»", "«Dunyo ustaxonasi».")
t.B("XIX asrda Britaniya qanday atala boshlandi?", "«Quyosh hech qachon botmaydigan imperiya»", "«Kunchiqar mamlakat»", "«Yengilmas armada»", "«Dunyo bankiri» imperiyasi", "«Quyosh hech qachon botmaydigan imperiya».")
t.B("Trafalgar jangi qachon bo‘lgan?", "1805-yilda", "1812-yilda", "1815-yilda", "1839-yilda", "1805-yil.")
t.B("Birinchi afyun urushi qaysi yillarda bo‘lgan?", "1839–1842-yillarda", "1856–1860-yillarda", "1805–1815-yillarda", "1825–1832-yillarda", "1839–1842.")
t.B("Birinchi afyun urushi natijasida inglizlar qaysi hududni bosib oldi?", "Gonkong", "Tayvan", "Shanxay", "Makao", "Gonkong.")
t.B("Yangi Zelandiya Angliya tomonidan qachon bosib olingan?", "1840-yilda", "1842-yilda", "1843-yilda", "1867-yilda", "1840-yil.")
t.B("Hindistonda necha million aholi yashagan?", "300 mln", "100 mln", "36 mln", "30 mln", "300 mln – Britaniyadan 10 barobar ko‘p.")
t.B("1875-yilda Angliya Suvaysh kanalining necha foiz aksiyasini sotib oldi?", "45 foiz", "50 foiz", "25 foiz", "100 foiz", "45 foiz (Misr hukmdori Ismoildan).")
t.B("1832-yilgi parlament islohotiga ko‘ra yirik sanoat markazlariga nechta o‘rin ajratildi?", "144 ta", "40 ta", "300 ta", "13 ta", "144 o‘rin.")
t.B("Islohotdan keyin 9 yoshgacha bolalar uchun nima belgilandi?", "mehnat qilish taqiqlandi", "8 soatlik ish kuni", "12 soatlik ish kuni", "bepul ta’lim", "9 yoshgacha bolalar mehnati taqiqlandi.")
t.B("Kanada qachon dominion maqomini oldi?", "1867-yilda", "1832-yilda", "1840-yilda", "1875-yilda", "1867-yil.")
t.B("«Yanada Buyuk Britaniya» asarining muallifi kim?", "Charlz Dilk", "Jorj Stefenson", "Ismoil I", "Kutuzov", "Charlz Dilk.")
t.NAT("1824-yilda parlament Angliyadan tashqariga mashinalar olib chiqishga qisman ruxsat berdi.", "mashinasozlik jadal rivojlandi", "mashinasozlik to‘xtadi", "bug‘ mashinalari taqiqlandi", "eksport kamaydi", "Mashinasozlik rivojlandi.")
t.NAT("Temir yo‘l qurilishi boshlandi.", "cho‘yan, temir va po‘latga ehtiyoj oshib, parovozsozlik paydo bo‘ldi", "metallurgiya to‘xtadi", "yuk tashish qimmatlashdi", "ichki bozor torayib qoldi", "Parovozsozlik paydo bo‘ldi.")
t.NAT("Inglizlar Afg‘onistonga bostirib kirib, afg‘on xalqining mardonavor qarshiligiga uchradi.", "1842-yilda amir bilan sulh tuzib, vaqtincha bosib olishdan voz kechdi", "Afg‘oniston mustamlakaga aylandi", "Afg‘oniston Hindistonni bosib oldi", "inglizlar Kobulni poytaxt qildi", "Sulh tuzildi.")
t.NAT("1825-yilda parlament ish tashlashni taqiqlovchi qonun qabul qildi.", "ishchilar noroziligi kuchayib, 1832-yilda parlament islohoti o‘tkazildi", "ishchilar qonunni qo‘llab-quvvatladi", "tred-yunionlar tarqatildi", "parlament tarqatildi", "1832-yilgi islohot.")
t.TF("XIX asr 70-yillaridan Angliya jahon sanoatidagi yetakchiligini yo‘qota boshladi.", True, "To‘g‘ri.")
t.TF("1832-yilgi islohotdan so‘ng hukumat faqat yuqori palata oldida javobgar bo‘ldi.", False, "Noto‘g‘ri: faqat quyi palata oldida javobgar bo‘ldi.")
t.TF4([("1867-yilgi islohot shaharlarda uyi bor erkaklarga saylov huquqini berdi.", True), ("Kanada, Avstraliya va Yangi Zelandiya «oq koloniyalar» edi.", True),
       ("Trafalgar jangida inglizlar fransuz flotini tor-mor qildi.", True), ("Qit’a qamali Angliya savdosiga foyda keltirdi.", False)],
      "4-noto‘g‘ri: Yevropa portlari yopilib, Angliya savdosi katta zarar ko‘rdi.")
t.MUL([("Dominion – Britaniya qirolini davlat boshlig‘i deb tan oluvchi o‘zini o‘zi boshqaradigan davlat.", True),
       ("Inglizlar Hindistonda Sind vodiysi va Kashmirni bosib oldi.", True),
       ("Charlz Dilk «erkin savdo»ni kuchaytirishni taklif qildi.", False)],
      "III noto‘g‘ri: u «erkin savdo» o‘rniga «adolatli savdo»ni taklif qildi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Trafalgar jangi", "birinchi temir yo‘l qurildi", "birinchi parlament islohoti", "Birinchi afyun urushi boshlandi", "Kanadaga dominion maqomi berildi", "Suvaysh kanali aksiyalari sotib olindi"],
      "1805 → 1825 → 1832 → 1839 → 1867 → 1875.")
t.MATCH("Atamalarni izohi bilan moslashtiring.", ["Tred-yunion", "Chartizm", "Dominion", "«Oq koloniyalar»"],
        ["kasaba uyushmasi", "1836–1848-yillardagi ishchilar harakati", "o‘zini o‘zi boshqaruvchi, Britaniya qirolini tan oluvchi davlat", "yevropalik ko‘chmanchilar o‘zlashtirgan hududlar", "mashina buzuvchilar"], 'abcd',
        "Tred-yunion – kasaba uyushmasi; chartizm – ishchilar harakati; dominion – o‘zini o‘zi boshqarish; oq koloniyalar – ko‘chmanchilar hududi.")
t.VENN("1832-yilgi islohot", "1867-yilgi islohot",
       [("sanoat markazlariga 144 o‘rin", 1), ("hukumat quyi palata oldida javobgar", 1),
        ("o‘z uyiga ega erkaklarga saylov huquqi", 2), ("ikkinchi parlament islohoti", 2),
        ("saylov tartibini o‘zgartirdi", 3)],
       "Ikkalasi parlament saylov tizimini isloh qildi.")
t.MAPMATCH('globe', ['Gonkong', 'Avstraliya', 'Kanada', 'Suvaysh kanali'],
           ["Birinchi afyun urushi natijasida inglizlar bosib olgan hudud", "Yangi Zelandiya bilan birga «oq koloniyalar» qatoridagi mustamlaka", "1867-yilda dominion maqomini olgan mustamlaka", "1875-yilda Angliya aksiyalarining nazorat paketini olgan kanal"],
           "1 – Gonkong; 2 – Avstraliya; 3 – Kanada; 4 – Suvaysh kanali.")

# 22-mavzu. Fransiya inqilob va imperiyalar davrida
t = Topic('y9j22', 9122); TOPICS['y9j22'] = t
t.B("Napoleon Bonapart qayerda tug‘ilgan?", "Korsika orolida", "Elba orolida", "Parijda", "Avliyo Yelena orolida", "Korsika oroli, Ayachcho shahri.")
t.B("Senat Napoleonni qachon «Fransuzlar imperatori» deb e’lon qildi?", "1804-yilda", "1799-yilda", "1807-yilda", "1812-yilda", "1804-yil.")
t.B("Birinchi imperiya qaysi yillarda mavjud bo‘lgan?", "1804–1814-yillarda", "1799–1815-yillarda", "1852–1870-yillarda", "1830–1848-yillarda", "1804–1814.")
t.B("«Uch imperator jangi» deb nom olgan jang qaysi?", "Austerlis jangi", "Borodino jangi", "Leypsig jangi", "Vaterloo jangi", "Austerlis.")
t.B("Napoleonning Buyuk Britaniyaga qarshi siyosati qanday nomlangan?", "qit’a qamali", "Muqaddas ittifoq", "Iyul monarxiyasi", "Vatan urushi", "«Qit’a qamali».")
t.B("Rossiya 1807-yilda Napoleon bilan qaysi shartnomani imzoladi?", "Tilzit shartnomasi", "Vena shartnomasi", "Nishtadt shartnomasi", "Parij shartnomasi", "Tilzit shartnomasi.")
t.B("1812-yilgi urush Rossiya tarixiga qanday nom bilan kirgan?", "«Vatan urushi»", "«Shimoliy urush»", "«Qrim urushi»", "«Livon urushi»", "«Vatan urushi».")
t.B("Borodino jangi qachon bo‘lgan?", "1812-yil 7-sentyabrda", "1813-yilda", "1815-yilda", "1807-yilda", "1812-yil 7-sentyabr.")
t.B("Chekinayotgan fransuzlarni ta’qib qilgan rus armiyasi qo‘mondoni kim?", "M. I. Kutuzov", "A. V. Suvorov", "Pyotr I", "Aleksandr I", "M. I. Kutuzov.")
t.B("«Xalqlar jangi» qayerda bo‘lgan?", "Leypsig ostonasida", "Borodinoda", "Vaterlooda", "Austerlisda", "1813-yil, Leypsig.")
t.B("1814-yilda Napoleon qayerga surgun qilingan?", "Elba oroliga", "Avliyo Yelena oroliga", "Korsikaga", "Maltaga", "Elba oroli.")
t.B("Napoleon taxtga qaytib, necha kun hukmronlik qildi?", "100 kun", "72 kun", "30 kun", "1 yil", "100 kun.")
t.B("Vaterloo jangi qachon bo‘lgan?", "1815-yilda", "1814-yilda", "1813-yilda", "1821-yilda", "1815-yil.")
t.B("Vena Kongressiga ko‘ra Fransiya qaysi yilgi chegarasigacha qisqartirildi?", "1789-yilgi", "1804-yilgi", "1799-yilgi", "1815-yilgi", "1789-yilgi chegaralargacha.")
t.B("«Muqaddas ittifoq»ni qaysi davlatlar monarxlari tuzgan?", "Rossiya, Avstriya va Prussiya", "Angliya, Fransiya va Rossiya", "Prussiya, Gollandiya va Angliya", "Avstriya, Ispaniya va Italiya", "Rossiya, Avstriya, Prussiya (1815-yil 26-sentyabr).")
t.B("1830-yilgi inqilobdan keyin taxtga kim o‘tqazildi?", "Lui Filipp", "Karl X", "Lyudovik XVIII", "Napoleon III", "Lui Filipp («Iyul monarxiyasi»).")
t.B("Fransiyada ikkinchi respublika qachon e’lon qilingan?", "1848-yil 25-fevralda", "1830-yil iyulda", "1852-yil 2-dekabrda", "1870-yil 4-sentyabrda", "1848-yil 25-fevral.")
t.B("Lui Napoleon Bonapart qachon Napoleon III nomi bilan imperator deb e’lon qilindi?", "1852-yil 2-dekabrda", "1848-yil dekabrda", "1851-yilda", "1870-yilda", "1852-yil 2-dekabr.")
t.B("Suvaysh kanali qachon ochilgan?", "1869-yilda", "1875-yilda", "1852-yilda", "1848-yilda", "1869-yil.")
t.B("Parij Kommunasi necha kun faoliyat yuritgan?", "72 kun", "100 kun", "54 kun", "30 kun", "72 kun (1871).")
t.NAT("Aholi tinimsiz urushlardan charchab, bosib olingan hududlarda ozodlik harakatlari kuchaydi.", "Napoleon noroziliklarni bostirish uchun 1812-yilda Rossiyaga qarshi urush boshladi", "Napoleon taxtdan voz kechdi", "qit’a qamali bekor qilindi", "Fransiya Angliya bilan ittifoq tuzdi", "Rossiyaga yurish.")
t.NAT("1830-yilda Karl X parlamentni tarqatib, saylov huquqlarini cheklashni e’lon qildi.", "Parijda inqilob boshlanib, Karl X chet elga qochdi", "Karl X hokimiyati mustahkamlandi", "Napoleon qaytdi", "Fransiya imperiyaga aylandi", "1830-yilgi inqilob.")
t.NAT("1846-yildagi qahraton qishda g‘alla nobud bo‘lib, non narxi oshdi va ishsizlik ko‘paydi.", "1848-yil fevralda inqilob bo‘lib, Iyul monarxiyasi quladi", "monarxiya mustahkamlandi", "ishchilar maoshi oshdi", "Fransiya Angliyani bosib oldi", "1848-yilgi inqilob.")
t.NAT("Suvaysh kanali ochildi.", "kemalarga Afrikani aylanib o‘tishga hojat qolmay, yo‘l 8 ming km ga qisqardi", "dengiz yo‘li uzaydi", "savdo kamaydi", "kanal yopildi", "Yo‘l 8 ming km qisqardi.")
t.TF("Vena Kongressi qul savdosini taqiqlovchi deklaratsiya qabul qildi.", True, "To‘g‘ri.")
t.TF("1870-yilgi urushda Fransiya Prussiyani yengdi.", False, "Noto‘g‘ri: 1870-yil 2-sentyabrda Fransiya armiyasi taslim bo‘ldi.")
t.TF4([("Napoleon Avliyo Yelena orolida 1821-yilda vafot etdi.", True), ("1848-yilda 21 yoshga to‘lgan barcha erkaklarga saylov huquqi berildi.", True),
       ("Ikkinchi imperiya davrida po‘lat ishlab chiqarish sakkiz marta ko‘paydi.", True), ("Lyudovik XVIII Lyudovik XVI ning o‘g‘li edi.", False)],
      "4-noto‘g‘ri: Lyudovik XVIII Lyudovik XVI ning ukasi edi.")
t.MUL([("Vena Kongressiga ko‘ra Angliya Malta va Seylon orollarini oldi.", True),
       ("Ikkinchi imperiyada ish kuni 14–16 soat davom etgan.", True),
       ("Lui Filipp 1848-yilgi inqilobdan keyin Rossiyaga qochdi.", False)],
      "III noto‘g‘ri: u Buyuk Britaniyaga qochib ketgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Napoleon imperator deb e’lon qilindi", "Borodino jangi", "«Xalqlar jangi»", "Vaterloo jangi", "Iyul monarxiyasi", "Napoleon III imperator bo‘ldi"],
      "1804 → 1812 → 1813 → 1815 → 1830 → 1852.")
t.MATCH("Hukmdorlarni ular bilan bog‘liq voqealar bilan moslashtiring.", ["Napoleon I", "Lyudovik XVIII", "Lui Filipp", "Napoleon III"],
        ["qit’a qamali siyosati", "burbonlar hokimiyatining tiklanishi", "«Iyul monarxiyasi»", "Ikkinchi imperiya", "Muqaddas ittifoq"], 'abcd',
        "Napoleon I – qit’a qamali; Lyudovik XVIII – burbonlar; Lui Filipp – Iyul monarxiyasi; Napoleon III – Ikkinchi imperiya.")
t.VENN("Birinchi imperiya", "Ikkinchi imperiya",
       [("Napoleon I", 1), ("Vaterloo bilan tugadi", 1),
        ("Napoleon III", 2), ("Prussiya bilan urushda quladi", 2),
        ("Fransiyada monarxiyaning imperiya shakli", 3)],
       "Ikkalasi ham Bonapartlar boshchiligidagi imperiyalar.")
t.MAPMATCH('europe', ['Borodino', 'Leypsig', 'Vaterloo', 'Elba oroli'],
           ["1812-yil 7-sentyabrdagi hal qiluvchi jang joyi", "1813-yilgi «Xalqlar jangi» bo‘lgan shahar", "1815-yilda Napoleon butunlay tor-mor etilgan qishloq", "1814-yilda Napoleon surgun qilingan orol"],
           "1 – Borodino; 2 – Leypsig; 3 – Vaterloo; 4 – Elba.")

# 23-mavzu. Germaniya va Italiyaning birlashishi
t = Topic('y9j23', 9123); TOPICS['y9j23'] = t
t.B("Muqaddas Rim imperiyasi qachon tarqalib ketgan?", "1806-yilda", "1815-yilda", "1848-yilda", "1871-yilda", "1806-yil.")
t.B("1815-yilda Vena kongressida qanday ittifoq tuzildi?", "German ittifoqi", "Shimoliy Germaniya ittifoqi", "Muqaddas ittifoq", "Reyn ittifoqi", "German ittifoqi.")
t.B("German ittifoqi nechta mustaqil davlat va erkin shahardan iborat edi?", "34 davlat va 4 shahar", "250 davlat", "10 davlat va 2 shahar", "16 davlat", "34 ta davlat va 4 ta erkin shahar.")
t.B("German ittifoqining doimiy raisi qaysi davlat vakili edi?", "Avstriya", "Prussiya", "Bavariya", "Saksoniya", "Avstriya vakili.")
t.B("1848-yilda Fransiyadagi fevral inqilobi ta’sirida qayerda qo‘zg‘olon boshlandi?", "Berlinda", "Venada", "Myunxenda", "Gamburgda", "Berlinda.")
t.B("Feodalizm elementlari saqlanib qolgan, burjuaziya hokimiyatga ega bo‘lmagan kapitalizm yo‘li qanday ataladi?", "prusscha yo‘l", "amerikacha yo‘l", "inglizcha yo‘l", "fransuzcha yo‘l", "Prusscha yo‘l.")
t.B("Ko‘plab davlatlarni qurol bilan ta’minlagan nemis sanoatchisi kim?", "Alfred Krupp", "Borzig", "Simens", "fon Unru", "Alfred Krupp.")
t.B("«Temir kansler» deb atalgan davlat arbobi kim?", "Otto fon Bismark", "Vilgelm I", "Kamillo Kavur", "Juzeppe Madzini", "Otto fon Bismark.")
t.B("Prussiya Avstriya ustidan qachon g‘alaba qozondi?", "1866-yilda", "1848-yilda", "1871-yilda", "1815-yilda", "1866-yil.")
t.B("Vilgelm I qayerda Germaniya imperatori deb e’lon qilindi?", "Versal saroyida", "Berlinda", "Potsdamda", "Venada", "1871-yil yanvar, Versal saroyi.")
t.B("1807-yilda Neapolitan qirolligida paydo bo‘lgan maxfiy tashkilot qaysi?", "karbonariylar", "«Yosh Italiya»", "Risorjimento", "gyozlar", "Karbonariylar («ko‘mirchilar»).")
t.B("«Risorjimento» gazetasini 1847-yilda kim nashr qilgan?", "Kamillo Kavur", "Juzeppe Madzini", "Juzeppe Garibaldi", "Viktor Emmanuil", "Graf Kamillo Kavur.")
t.B("«Risorjimento» so‘zi qanday ma’noni anglatadi?", "uyg‘onish", "birlashish", "ozodlik", "ko‘mirchi", "«Uyg‘onish».")
t.B("«Yosh Italiya» tashkilotini kim tuzgan?", "Juzeppe Madzini", "Garibaldi", "Kavur", "Viktor Emmanuil", "Juzeppe Madzini.")
t.B("1860-yilda Sitsiliyaga kelib tushgan xalq qahramoni kim?", "Juzeppe Garibaldi", "Kavur", "Madzini", "Viktor Emmanuil II", "Juzeppe Garibaldi.")
t.B("Yagona Italiya qirolligi qachon e’lon qilindi?", "1861-yil 17-martda", "1860-yilda", "1866-yilda", "1870-yilda", "1861-yil 17-mart.")
t.B("Yagona Italiyaning birinchi qiroli kim?", "Viktor Emmanuil II", "Garibaldi", "Kavur", "Napoleon III", "Viktor Emmanuil II.")
t.B("Italiya Venetsiyani qachon egalladi?", "1866-yilda", "1861-yilda", "1870-yilda", "1848-yilda", "1866-yil.")
t.B("Rim qachon birlashgan Italiyaning poytaxtiga aylandi?", "1870-yilda", "1861-yilda", "1866-yilda", "1871-yilda", "1870-yil.")
t.NAT("German ittifoqi davlatlari o‘rtasida bojxona to‘siqlari bor, yagona valuta va o‘lchov birliklari yo‘q edi.", "milliy bozor va sanoatning rivojlanishiga salbiy ta’sir ko‘rsatdi", "sanoat tez rivojlandi", "Germaniya darhol birlashdi", "savdo gullab-yashnadi", "Salbiy ta’sir.")
t.NAT("1848-yilda Berlin ko‘chalari barrikadalar bilan qamrab olindi.", "Prussiya qiroli Millat majlisiga saylov va konstitutsiya va’da qildi", "qirol taxtdan voz kechdi", "Germaniya respublika bo‘ldi", "Avstriya Prussiyani bosib oldi", "Konstitutsiya va’da qilindi.")
t.NAT("1866-yilda Prussiya Avstriyani yengdi.", "Bismark Shimoliy Germaniya ittifoqini tuzishga erishdi", "Avstriya Germaniyani birlashtirdi", "Prussiya tarqatildi", "German ittifoqi kuchaydi", "Shimoliy Germaniya ittifoqi.")
t.NAT("1870-yilda Fransiya Germaniya bilan urushda mag‘lub bo‘lib, Rimdan qo‘shinlarini olib chiqdi.", "«Abadiy shahar» birlashgan Italiyaning poytaxtiga aylandi", "Rim Fransiyaga qo‘shildi", "papa Italiyani boshqardi", "Avstriya Rimni egalladi", "Rim poytaxt bo‘ldi.")
t.TF("Shimoliy Germaniya ittifoqi konstitutsiyasi 1919-yilgacha amal qilgan.", True, "To‘g‘ri: Veymar konstitutsiyasigacha.")
t.TF("Italiya Fransiya ko‘magi evaziga Savoyya va Nitsani o‘ziga qo‘shib oldi.", False, "Noto‘g‘ri: Savoyya va Nitsadan Fransiya foydasiga voz kechdi.")
t.TF4([("1850-yilgi farmon faqat ikkinchi darajali feodal qaramliklarni bepul bekor qildi.", True), ("Garibaldi qo‘shini Neapol qirolligini tugatdi.", True),
       ("Kavur Italiyaning birinchi bosh vaziri bo‘lgan.", True), ("Napoleon ag‘darilgach, Italiya to‘liq mustaqil bo‘ldi.", False)],
      "4-noto‘g‘ri: fransuzlar zulmi avstriyaliklar zulmi bilan almashdi.")
t.MUL([("Borzig XIX asr 50–60-yillarida dunyodagi eng yirik lokomotiv zavodi egasi edi.", True),
       ("Italiya qirolligida ikki palatali parlament joriy etildi.", True),
       ("German ittifoqida umumiy armiya va umumiy moliya bor edi.", False)],
      "III noto‘g‘ri: umumiy qonunchilik, armiya, moliya yo‘q edi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["karbonariylar tashkiloti paydo bo‘ldi", "German ittifoqi tuzildi", "«Risorjimento» gazetasi nashr qilindi", "Garibaldi Sitsiliyaga tushdi", "Italiya qirolligi e’lon qilindi", "Vilgelm I Germaniya imperatori bo‘ldi"],
      "1807 → 1815 → 1847 → 1860 → 1861 → 1871.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Otto fon Bismark", "Kamillo Kavur", "Juzeppe Madzini", "Juzeppe Garibaldi"],
        ["Germaniyani birlashtirgan «Temir kansler»", "«Risorjimento» gazetasi va birinchi bosh vazir", "«Yosh Italiya» tashkiloti asoschisi", "Sitsiliya va Neapolni ozod qilgan xalq qahramoni", "lokomotiv zavodi egasi"], 'abcd',
        "Bismark – Germaniya; Kavur – Risorjimento; Madzini – Yosh Italiya; Garibaldi – Sitsiliya.")
t.VENN("Germaniyaning birlashishi", "Italiyaning birlashishi",
       [("Prussiya yetakchiligida", 1), ("Versalda imperiya e’lon qilindi", 1),
        ("Garibaldi yurishlari", 2), ("Sardiniya qiroli boshchiligida", 2),
        ("Avstriya ustidan g‘alaba muhim rol o‘ynadi", 3)],
       "Ikkala birlashuvda ham Avstriya ustidan g‘alaba hal qiluvchi bo‘ldi.")
t.MAPMATCH('italy', ['Palermo', 'Neapol', 'Venetsiya', 'Rim'],
           ["1860-yilda Garibaldi egallagan Sitsiliya shahri", "Garibaldi tugatgan qirollik poytaxti", "1866-yilda Italiya egallagan shahar", "1870-yilda poytaxt bo‘lgan «Abadiy shahar»"],
           "1 – Palermo; 2 – Neapol; 3 – Venetsiya; 4 – Rim.")

# 24-mavzu. Rossiya: taraqqiyotning o‘zgacha yo‘li
t = Topic('y9j24', 9124); TOPICS['y9j24'] = t
t.B("Rossiyada yerning erkin savdosiga qachon ruxsat berilgan?", "1801-yilda", "1803-yilda", "1818-yilda", "1861-yilda", "1801-yil.")
t.B("Dehqonlarga zavod va fabrikalar qurishga qachon ruxsat berilgan?", "1818-yilda", "1801-yilda", "1803-yilda", "1837-yilda", "1818-yil.")
t.B("Rossiyadagi ilk paroxod qanday atalgan?", "«Yelizaveta»", "«Avrora»", "«Neva»", "«Sankt-Peterburg»", "1815-yil, «Yelizaveta».")
t.B("Rossiyadagi birinchi temir yo‘l qaysi shaharlarni bog‘lagan?", "Sankt-Peterburg va Sarskoye Selo", "Moskva va Peterburg", "Moskva va Qozon", "Kiyev va Odessa", "1837-yil, Peterburg – Sarskoye Selo.")
t.B("1861-yilgi islohot arafasida Rossiyada necha chaqirim temir yo‘l bor edi?", "1500", "15000", "500", "150", "1500 chaqirim – Angliyadan 15 marta kam.")
t.B("1808-yilda yarmarkalarda dehqonlarni sotishni taqiqlagan imperator kim?", "Aleksandr I", "Nikolay I", "Aleksandr II", "Pavel I", "Aleksandr I.")
t.B("Dekabristlar qo‘zg‘oloni qachon bo‘lgan?", "1825-yil 14-dekabrda", "1861-yil 19-fevralda", "1812-yilda", "1801-yilda", "1825-yil 14-dekabr.")
t.B("Dekabristlar qo‘zg‘oloni qaysi imperatorning taxtga chiqish marosimiga belgilangan edi?", "Nikolay I", "Aleksandr I", "Aleksandr II", "Pyotr III", "Nikolay I.")
t.B("Dekabristlardan nechta kishi qatl etilgan?", "besh kishi", "120 kishi", "o‘n kishi", "bir kishi", "Besh kishi (120 kishi Sibirga surgun).")
t.B("Rus inqilobiy-demokratik mafkurasining asoschilari kimlar?", "V. G. Belinskiy va A. I. Gersen", "Bakunin va Lavrov", "Pushkin va Lermontov", "Glinka va Chaykovskiy", "Belinskiy va Gersen.")
t.B("Narodniklikning anarxistik (isyonchilik) yo‘nalishi yetakchisi kim?", "M. A. Bakunin", "P. L. Lavrov", "P. N. Tkachyov", "A. I. Gersen", "M. A. Bakunin.")
t.B("Narodniklikning fitnachilik yo‘nalishi yetakchisi kim?", "P. N. Tkachyov", "M. A. Bakunin", "P. L. Lavrov", "V. G. Belinskiy", "P. N. Tkachyov.")
t.B("Qrim urushi qaysi yillarda bo‘lgan?", "1853–1856-yillarda", "1817–1864-yillarda", "1806–1812-yillarda", "1804–1813-yillarda", "1853–1856.")
t.B("Krepostnoylikni bekor qilish to‘g‘risidagi manifest qachon imzolangan?", "1861-yil 19-fevralda", "1825-yil 14-dekabrda", "1856-yilda", "1864-yilda", "1861-yil 19-fevral, Aleksandr II.")
t.B("Dehqonlar yer uchun qarzni necha yil davomida to‘lashi kerak edi?", "49 yil", "19 yil", "25 yil", "100 yil", "49 yil.")
t.B("Gruziya Rossiya tarkibiga qachon qo‘shib olingan?", "1801-yilda", "1813-yilda", "1832-yilda", "1864-yilda", "1801-yil, Aleksandr I manifesti.")
t.B("1812-yilgi Buxarest shartnomasiga ko‘ra Rossiyaga qaysi hudud qo‘shildi?", "Moldaviyaning sharqiy qismi", "Polsha", "Gruziya", "Ozarbayjon", "Moldaviyaning sharqiy qismi.")
t.B("Kavkaz urushi qaysi yillarda bo‘lgan?", "1817–1864-yillarda", "1853–1856-yillarda", "1804–1813-yillarda", "1806–1812-yillarda", "1817–1864.")
t.B("1854-yilda barpo qilingan Verniy qal’asi hozirgi qaysi shahar?", "Olmaota", "Toshkent", "Bishkek", "Chimkent", "Olmaota.")
t.NAT("Krepostnoy dehqonlar mehnati sanoatda juda unumsiz edi.", "Rossiya qoloq agrar mamlakat bo‘lib qolaverdi", "Rossiya sanoatda Angliyadan o‘zib ketdi", "texnik taraqqiyot tezlashdi", "krepostnoylik kuchaydi va sanoat o‘sdi", "Qoloq agrar mamlakat.")
t.NAT("1853–1856-yillardagi Qrim urushida Rossiya mag‘lub bo‘ldi.", "1861-yilda Aleksandr II krepostnoylikni bekor qilish manifestini imzoladi", "krepostnoylik kuchaytirildi", "Rossiya Qrimni yo‘qotdi", "dekabristlar hokimiyatga keldi", "Krepostnoylik bekor qilindi.")
t.NAT("Gruziya Rossiyaga qo‘shib olindi.", "Rossiyaning Eron va Usmoniylar imperiyasi bilan to‘qnashuviga olib keldi", "Eron Rossiyaga qo‘shildi", "Kavkaz tinchidi", "Turkiya Rossiyaga yordam berdi", "Eron va Turkiya bilan to‘qnashuv.")
t.NAT("1854-yilda Sirdaryo va Sibir harbiy liniyalari hamda Verniy qal’asi barpo qilindi.", "O‘rta Osiyoga bostirib kirish uchun istehkom yaratildi", "O‘rta Osiyo bilan savdo to‘xtadi", "Qozog‘iston mustaqil bo‘ldi", "Qo‘qon xonligi kuchaydi", "O‘rta Osiyoga yurish uchun istehkom.")
t.TF("1861-yilgi islohot bilan dehqonlarni sotish va hadya qilish taqiqlandi.", True, "To‘g‘ri.")
t.TF("Islohotga ko‘ra pomeshchiklar barcha yerlarini dehqonlarga berdi.", False, "Noto‘g‘ri: pomeshchik yerning 1/3, cho‘lda 1/2 qismini saqlab qoldi.")
t.TF4([("1832-yilda Polsha qirolligi Rossiya tarkibiy qismi deb e’lon qilindi.", True), ("Rus kompozitorlari orasida Glinka va Chaykovskiy bor.", True),
       ("Isaakiyev ibodatxonasi rus klassitsizmi namunasi.", True), ("P. L. Lavrov dehqonlar inqilobga to‘liq tayyor deb hisoblagan.", False)],
      "4-noto‘g‘ri: Lavrov dehqonlar tayyor emas, tashviqot kerak deb hisoblagan.")
t.MUL([("Volga bo‘yida yetishtirilgan don Moskvaga ikki yildan keyin yetib kelardi.", True),
       ("1809-yilda dehqonlarni katorga qilish taqiqlandi.", True),
       ("Dekabristlar qo‘zg‘oloni Moskvadagi Qizil maydonda bo‘lgan.", False)],
      "III noto‘g‘ri: Sankt-Peterburgdagi Senat maydonida bo‘lgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Gruziya Rossiyaga qo‘shildi", "Buxarest shartnomasi", "Dekabristlar qo‘zg‘oloni", "birinchi temir yo‘l", "Qrim urushi boshlandi", "krepostnoylik bekor qilindi"],
      "1801 → 1812 → 1825 → 1837 → 1853 → 1861.")
t.MATCH("Narodniklik yo‘nalishlarini yetakchilari bilan moslashtiring.", ["Anarxistik (isyonchilik)", "Tashviqotchilik", "Fitnachilik", "Inqilobiy-demokratik mafkura"],
        ["M. A. Bakunin", "P. L. Lavrov", "P. N. Tkachyov", "V. G. Belinskiy va A. I. Gersen", "Kutuzov"], 'abcd',
        "Anarxistik – Bakunin; tashviqotchilik – Lavrov; fitnachilik – Tkachyov; inqilobiy-demokratik – Belinskiy va Gersen.")
t.VENN("Aleksandr I", "Aleksandr II",
       [("yarmarkalarda dehqonlarni sotishni taqiqladi", 1), ("Gruziyani qo‘shib olish manifesti", 1),
        ("krepostnoylikni bekor qildi", 2), ("1860–70-yillardagi islohotlar", 2),
        ("Rossiya imperatori", 3)],
       "Ikkalasi Rossiya imperatorlari.")
t.MAPMATCH('eurasia2', ['Peterburg', 'Polsha', 'Ozarbayjon', 'Verniy (Almati)'],
           ["Senat maydonida dekabristlar qo‘zg‘oloni bo‘lgan shahar", "1832-yilda Rossiya imperiyasining tarkibiy qismi deb e’lon qilingan qirollik", "1804–1806-yillarda asosiy qismi Rossiyaga qo‘shib olingan hudud", "1854-yilda barpo qilingan qal’a (hozirgi Olmaota)"],
           "1 – Peterburg; 2 – Polsha; 3 – Ozarbayjon; 4 – Verniy.")
