from qlib import Topic, PLACES, REG
TOPICS = {}

# 9-mavzu. Germaniya imperiyasi
t = Topic('y9j9', 9109); TOPICS['y9j9'] = t
t.B("XV–XVI asrlarda nemis yerlari qaysi imperiya tarkibida edi?", "german millati Muqaddas Rim imperiyasi", "Usmoniylar imperiyasi", "Vizantiya imperiyasi", "Gabsburglar monarxiyasi", "German millati Muqaddas Rim imperiyasi.")
t.B("O‘ttiz yillik urush qaysi yillarda bo‘lgan?", "1618–1648-yillarda", "1701–1714-yillarda", "1756–1763-yillarda", "1558–1583-yillarda", "1618–1648.")
t.B("O‘ttiz yillik urush qaysi sulh bilan tugagan?", "Vestfal sulhi", "Utrext sulhi", "Karlovits sulhi", "Nishtadt sulhi", "Vestfal sulhi (1648).")
t.B("Vestfal sulhidan so‘ng imperiya nechtadan ortiq mahalliy hokimliklardan iborat bo‘ldi?", "250 dan", "25 dan", "100 dan", "500 dan", "250 dan ortiq.")
t.B("Imperator odatda qaysi sulola vakili bo‘lgan?", "Gabsburglar", "Gogensollernlar", "Romanovlar", "Styuartlar", "Gabsburglar.")
t.B("Reyxstag XVIII asr davomida nechta qonun qabul qilgan?", "faqat ikkita", "o‘nta", "yuzta", "bitta ham", "Faqat ikkita.")
t.B("Prussiya qachon qirollik deb e’lon qilingan?", "1701-yilda", "1713-yilda", "1648-yilda", "1740-yilda", "1701-yil.")
t.B("«Qirol-askar» deb atalgan Prussiya qiroli kim?", "Fridrix Vilgelm I", "Fridrix II", "Lyudovik XIV", "Pyotr I", "Fridrix Vilgelm I.")
t.B("Fridrix II davrida Prussiya armiyasi necha kishiga yetdi?", "200 ming", "85 ming", "50 ming", "1 million", "200 ming (Fridrix Vilgelm I davrida 85 ming).")
t.B("Prussiya davlat daromadining qancha qismi armiyaga sarflangan?", "2/3 qismi", "1/3 qismi", "1/2 qismi", "1/4 qismi", "2/3 qismi.")
t.B("Qaysi shahar «Elbadagi Florensiya» deb atalgan?", "Drezden", "Leypsig", "Berlin", "Myunxen", "Drezden.")
t.B("Savdo va noshirlik markazi bo‘lgan qaysi shahar «Kichik Parij» deb atalgan?", "Leypsig", "Drezden", "Gamburg", "Lyubek", "Leypsig.")
t.B("Germaniya qaysi metallni ishlab chiqarish bo‘yicha dunyoda birinchi o‘rinda edi?", "mis", "temir", "oltin", "kumush", "Mis.")
t.B("«Hunarmandchilik ustavi» qachon qabul qilingan?", "1731-yilda", "1701-yilda", "1648-yilda", "1683-yilda", "1731-yil.")
t.B("Yevropada birinchi chinni manufakturasi qaysi shaharda tashkil topgan?", "Meysen", "Berlin", "Leypsig", "Drezden", "Meysen.")
t.B("XVIII asrda qaysi shahar to‘qimachilik manufakturasining markazi bo‘ldi?", "Berlin", "Leypsig", "Lyubek", "Meysen", "Berlin.")
t.B("Boltiq dengizidagi g‘alla savdosi qaysi shahar orqali o‘tgan?", "Lyubek", "Gamburg", "Leypsig", "Berlin", "Lyubek.")
t.B("1699-yilgi qaysi sulhga ko‘ra Turkiya Vengriyani tark etdi?", "Karlovits sulhi", "Vestfal sulhi", "Utrext sulhi", "Kampo-Formio sulhi", "Karlovits sulhi.")
t.NAT("O‘ttiz yillik urush Vestfal sulhi bilan tugadi.", "imperiyaning tarqoqligi uzoq davrga mustahkamlanib, Germaniya yagona davlat sifatida barham topdi", "Germaniya birlashdi", "imperator hokimiyati kuchaydi", "Germaniya Yevropada gegemon bo‘ldi", "Tarqoqlik mustahkamlandi.")
t.NAT("Saksoniya faol tashqi siyosatdan voz kechib, armiyani qisqartirdi.", "mablag‘lar boshqa sohalarga yo‘naltirilib, Saksoniya jadal rivojlandi", "Saksoniya bosib olindi", "Saksoniya qashshoqlashdi", "Saksoniya imperiyadan chiqdi", "Saksoniya rivojlandi.")
t.NAT("Amerikadan Yevropaga ko‘p oltin va kumush keltirildi.", "Germaniya misining ahamiyatiga jiddiy putur yetdi", "nemis misi qimmatlashdi", "Germaniya boyidi", "mis savdosi kuchaydi", "Mis ahamiyati pasaydi.")
t.NAT("1683-yilda Germaniya knyazliklari birinchi marta yakdil qaror qabul qilib, qo‘shin tuzdi.", "Vena ostonalarida usmoniylar tor-mor qilinib, Markaziy Yevropa bosqindan saqlab qolindi", "turklar Venani egalladi", "Germaniya Turkiyaga qaram bo‘ldi", "knyazliklar bir-biri bilan urushdi", "Vena ostida g‘alaba.")
t.TF("Germaniyaning muammolaridan biri dengizga chiqish yo‘lining deyarli yo‘qligi edi.", True, "To‘g‘ri.")
t.TF("O‘ttiz yillik urushdan keyin Yevropadagi siyosiy gegemonlik Germaniyaga o‘tdi.", False, "Noto‘g‘ri: Fransiyaga o‘tdi.")
t.TF4([("Fransiya Strasburg va Reynning chap qirg‘oq yerlarini egalladi.", True), ("Prussiya qo‘shinlarida qat’iy tayoq intizomi o‘rnatilgan.", True),
       ("Leypsig va Gamburg xalqaro savdoning muhim markazlari edi.", True), ("Nemislar Afrika, Hindiston va Xitoyda yirik mustamlakalarga ega bo‘ldi.", False)],
      "4-noto‘g‘ri: gollandlar va inglizlar bosimi tufayli bu intilish amalga oshmadi.")
t.MUL([("Fridrix Vilgelm I chetdan mato olib kelishni taqiqladi.", True),
       ("Aralash manufakturalarda qismlarni mayda hunarmandlar yasagan.", True),
       ("Bavariya kurfyurstlari XVIII asr oxirigacha imperiya taxtini egallab turgan.", False)],
      "III noto‘g‘ri: ular XVIII asr o‘rtalaridan takabburona rejalaridan voz kechgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["O‘ttiz yillik urush boshlandi", "Vestfal sulhi", "Vena ostida usmoniylar tor-mor qilindi", "Karlovits sulhi", "Prussiya qirollik deb e’lon qilindi", "«Hunarmandchilik ustavi»"],
      "1618 → 1648 → 1683 → 1699 → 1701 → 1731.")
t.MATCH("Shaharlarni ta’riflari bilan moslashtiring.", ["Drezden", "Leypsig", "Meysen", "Lyubek"],
        ["«Elbadagi Florensiya»", "«Kichik Parij»", "Yevropadagi birinchi chinni manufakturasi", "Boltiqdagi g‘alla savdosi shahri", "to‘qimachilik manufakturasi markazi"], 'abcd',
        "Drezden – Elbadagi Florensiya; Leypsig – Kichik Parij; Meysen – chinni; Lyubek – g‘alla savdosi.")
t.VENN("Prussiya", "Saksoniya",
       [("«qirol-askar» Fridrix Vilgelm I", 1), ("daromadning 2/3 qismi armiyaga", 1),
        ("faol tashqi siyosatdan voz kechdi", 2), ("Drezden va Leypsig shaharlari", 2),
        ("Muqaddas Rim imperiyasi tarkibidagi german monarxiyasi", 3)],
       "Ikkalasi imperiya tarkibidagi german monarxiyalari.")
t.MAPMATCH('europe', ['Leypsig', 'Lyubek', 'Vena', 'Strasburg'],
           ["Savdo va noshirlik markazi – «Kichik Parij»", "Boltiq dengizidagi g‘alla savdosi o‘tgan shahar", "1683-yilda ostonalarida usmoniylar tor-mor qilingan shahar", "Fransiya egallab olgan Reyn bo‘yidagi shahar"],
           "1 – Leypsig; 2 – Lyubek; 3 – Vena; 4 – Strasburg.")

# 10-mavzu. Rossiya — Buyuk knyazlikdan imperiya sari
t = Topic('y9j10', 9110); TOPICS['y9j10'] = t
t.B("Rossiya tarixida birinchi bor podsholik tojini kiygan hukmdor kim?", "Ivan IV", "Pyotr I", "Boris Godunov", "Mixail Romanov", "1547-yil, Ivan IV.")
t.B("Ivan IV birinchi Zemstvo soborini qachon chaqirgan?", "1549-yilda", "1547-yilda", "1565-yilda", "1613-yilda", "1549-yil.")
t.B("Zemstvo soborida qabul qilingan qonunlar to‘plami nima deb atalgan?", "Sudebnik", "Uyezd", "Oprichnina", "Votchina", "Sudebnik.")
t.B("Ivan IV 1565-yilda ajratib olgan yerlar qanday atalgan?", "oprichnina", "zemshchina", "votchina", "pomestye", "«Oprichnina» – «ajratib olingan».")
t.B("Ivan IV qanday laqab bilan atalgan?", "Grozniy (Dahshatli)", "Buyuk", "Osoyishta", "Donishmand", "«Grozniy».")
t.B("Oprichnina qachon bekor qilingan?", "1572-yilda", "1565-yilda", "1598-yilda", "1612-yilda", "1572-yil.")
t.B("Ryuriklar sulolasi Rossiyani necha yil boshqargan?", "700 yil", "300 yil", "500 yil", "1000 yil", "700 yil, 1598-yilda tugadi.")
t.B("1598-yilda Zemstvo sobori kimni podsho etib sayladi?", "Boris Godunov", "Mixail Romanov", "Fyodor Ivanovich", "Dmitriy Pojarskiy", "Boris Godunov.")
t.B("1612-yilda Moskvani polyaklardan ozod qilgan xalq lashkari rahbarlari kim?", "Kuzma Minin va Dmitriy Pojarskiy", "Boris Godunov va Fyodor", "Pugachyov va Razin", "Pyotr I va Menshikov", "Minin va Pojarskiy.")
t.B("Romanovlar sulolasining birinchi podshosi kim?", "Mixail Romanov", "Pyotr I", "Aleksey Mixaylovich", "Boris Godunov", "1613-yil, Mixail Romanov.")
t.B("Pyotr I qachon imperator deb e’lon qilingan?", "1721-yilda", "1689-yilda", "1703-yilda", "1725-yilda", "1721-yil.")
t.B("Sankt-Peterburgga qachon asos solingan?", "1703-yilda", "1721-yilda", "1689-yilda", "1755-yilda", "1703-yil.")
t.B("Rossiya Boltiq dengiziga chiqish huquqini qaysi shartnoma bilan oldi?", "Nishtadt shartnomasi", "Karlovits sulhi", "Vestfal sulhi", "Kampo-Formio sulhi", "1721-yil, Nishtadt.")
t.B("Qozon xonligi qachon zabt etilgan?", "1552-yilda", "1556-yilda", "1565-yilda", "1612-yilda", "1552-yil.")
t.B("Livon urushi qanday yakunlangan?", "Rossiyaning mag‘lubiyati bilan", "Rossiyaning g‘alabasi bilan", "durang bilan", "Shvetsiyaning bo‘ysunishi bilan", "Rossiyaning mag‘lubiyati bilan (1558–1583).")
t.B("Ukraina Rossiyaga qachon qo‘shib olingan?", "1654-yilda", "1667-yilda", "1613-yilda", "1721-yilda", "1654-yil.")
t.B("1773–1775-yillardagi dehqonlar urushiga kim boshchilik qilgan?", "Yemelyan Pugachyov", "Kuzma Minin", "Stepan Razin", "Dmitriy Pojarskiy", "Yemelyan Pugachyov.")
t.B("Moskva universiteti qachon kimning tashabbusi bilan tashkil qilingan?", "1755-yilda M. V. Lomonosov tashabbusi bilan", "1703-yilda Pyotr I tomonidan", "1721-yilda Yekaterina II tomonidan", "1613-yilda Romanovlar tomonidan", "1755-yil, Lomonosov.")
t.B("«Rus Leonardo da Vinchisi» deb atalgan ixtirochi kim?", "Ivan Kulibin", "Ivan Polzunov", "Lomonosov", "Chelyuskin", "Ivan Kulibin.")
t.B("Rus milliy teatrining asoschisi kim?", "F. G. Volkov", "D. I. Fonvizin", "G. D. Derjavin", "I. A. Krilov", "Savdogar F. G. Volkov.")
t.NAT("Ivan IV ning oprichnina siyosati natijasida shafqatsiz terror boshlandi.", "jamiyatda norozilik kuchayib, 1572-yilda oprichnina bekor qilindi", "boyarlar kuchayib ketdi", "mamlakat xo‘jaligi yuksaldi", "Ivan IV taxtdan voz kechdi", "Oprichnina bekor qilindi.")
t.NAT("1598-yilda farzandsiz Fyodor Ivanovich vafot etdi.", "ryuriklar sulolasi barham topdi, Boris Godunov podsho etib saylandi", "Romanovlar taxtga keldi", "Polsha Rossiyani bo‘ysundirdi", "Rossiya imperiya bo‘ldi", "Ryuriklar tugadi.")
t.NAT("Rossiya Shimoliy urushda Shvetsiya ustidan g‘alaba qozondi.", "Nishtadt shartnomasiga ko‘ra Boltiq dengiziga chiqish huquqini oldi", "Qora dengizga chiqdi", "Finlandiyani yo‘qotdi", "Polsha bilan birlashdi", "Boltiqqa chiqish.")
t.NAT("XVIII asrning ikkinchi yarmida krepostnoy zulm kuchaydi.", "Yemelyan Pugachyov boshchiligidagi dehqonlar urushi boshlandi", "krepostnoylik bekor qilindi", "dehqonlar yer oldi", "dvoryanlar imtiyozlari qisqardi", "Pugachyov urushi.")
t.TF("Laptevlar ekspeditsiyasi Shimoliy Muz okeanini Murmanskdan Chukotkagacha o‘rgandi.", True, "To‘g‘ri.")
t.TF("Ivan Polzunov va Kulibin mashinalari krepostnoy Rossiyada keng qo‘llanilgan.", False, "Noto‘g‘ri: ularga talab yo‘q, deyarli qo‘llanilmagan.")
t.TF4([("S. I. Chelyuskin Osiyoning eng shimoliy chekkasini kashf etdi.", True), ("1722-yilgi Kaspiy yurishida Boku zabt etildi.", True),
       ("Romanovlar Rossiyani 1917-yil fevralgacha boshqardi.", True), ("Yetti yillik urushdagi rus g‘alabasini Pyotr I mustahkamladi.", False)],
      "4-noto‘g‘ri: Pyotr III ning kaltabin siyosati g‘alabani yo‘qqa chiqardi.")
t.MUL([("Ivan IV boyarlar mavqeyini zaiflashtirishga intildi.", True),
       ("1667-yilgi sulhga ko‘ra chap qirg‘oq Ukraina Kiyev bilan Rossiyaga kirdi.", True),
       ("XVII asrda Rossiya Qora dengizga chiqish muammosini hal qildi.", False)],
      "III noto‘g‘ri: XVII asrda dengizga chiqish muammosi hal etilmadi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Ivan IV podsho tojini kiydi", "Qozon xonligi zabt etildi", "oprichnina joriy etildi", "Moskva polyaklardan ozod qilindi", "Ukraina Rossiyaga qo‘shildi", "Sankt-Peterburgga asos solindi"],
      "1547 → 1552 → 1565 → 1612 → 1654 → 1703.")
t.MATCH("Shaxslarni ular bilan bog‘liq voqealar bilan moslashtiring.", ["Ivan IV", "Mixail Romanov", "Pyotr I", "Lomonosov"],
        ["oprichnina", "Romanovlar sulolasi boshlandi", "Sankt-Peterburgga asos solindi", "Moskva universiteti", "dehqonlar urushi"], 'abcd',
        "Ivan IV – oprichnina; Mixail – Romanovlar; Pyotr I – Peterburg; Lomonosov – universitet.")
t.VENN("Boyarlar", "Dvoryanlar",
       [("votchina – vorisiy ota mulk yerlari", 1), ("Ivan IV hokimiyatiga qarshi zaiflashtirilgan", 1),
        ("xizmat uchun pomestye yeri olgan", 2), ("Ivan IV qo‘llab-quvvatlagan tabaqa", 2),
        ("feodal jamiyatning imtiyozli qatlami", 3)],
       "Ikkalasi feodal jamiyatning imtiyozli qatlamlari.")
t.MAPMATCH('rus', ['Qozon', 'Ashtarxon', 'Peterburg', 'Nishtadt'],
           ["1552-yilda zabt etilgan xonlik poytaxti", "1556-yilda zabt etilgan xonlik poytaxti", "1703-yilda asos solingan yangi poytaxt", "1721-yilda Rossiya–Shvetsiya tinchlik shartnomasi imzolangan Finlandiya shahri"],
           "1 – Qozon; 2 – Ashtarxon; 3 – Sankt-Peterburg; 4 – Nishtadt.")

# 11-mavzu. Shimoliy Amerika: yangi davlatning vujudga kelishi
t = Topic('y9j11', 9111); TOPICS['y9j11'] = t
t.B("Angliyaning Virjiniyadagi ilk manzilgohi qachon va qayerda tashkil qilingan?", "1607-yilda Jeymstaunda", "1620-yilda Plimutda", "1701-yilda Filadelfiyada", "1774-yilda Bostonda", "1607-yil, Jeymstaun.")
t.B("1620-yilda paydo bo‘lgan manzilgoh qaysi?", "Plimut (Massachusets)", "Jeymstaun", "Filadelfiya", "Nyu-York", "Plimut.")
t.B("Mustamlakalarda o‘ldirilgan har bir hindu uchun qancha to‘langan?", "50–100 funt sterling", "5–10 funt sterling", "1000 funt sterling", "1 funt sterling", "50–100 funt sterling.")
t.B("XVII asrda hindularning katta qismi qaysi kasallikdan qirildi?", "chechak", "vabo", "bezgak", "tif", "Chechak.")
t.B("Birinchi Qit’a Kongressi qachon va qayerda yig‘ildi?", "1774-yil sentyabrda Filadelfiyada", "1776-yil 4-iyulda Bostonda", "1787-yilda Nyu-Yorkda", "1783-yilda Parijda", "1774-yil sentyabr, Filadelfiya.")
t.B("Birinchi Qit’a Kongressida qaysi mustamlaka vakillari qatnashmagan?", "Jorjiya", "Virjiniya", "Massachusets", "Pensilvaniya", "Jorjiya.")
t.B("Amerika qurolli kuchlarining bosh qo‘mondoni etib kim tayinlangan?", "Jorj Vashington", "Tomas Jefferson", "Benjamin Franklin", "Jon Adams", "Virjiniyalik polkovnik Jorj Vashington.")
t.B("Mustaqillik Deklaratsiyasi asosan kimning zakovati mahsuli?", "Tomas Jefferson", "Jorj Vashington", "Benjamin Franklin", "Aleksandr Gamilton", "Tomas Jefferson.")
t.B("Mustaqillik Deklaratsiyasi qachon qabul qilingan?", "1776-yil 4-iyulda", "1774-yil sentyabrda", "1783-yilda", "1787-yil 17-sentyabrda", "1776-yil 4-iyul.")
t.B("Mustaqillik uchun urushda Amerikaga qaysi davlat qurol bilan yordam berdi?", "Fransiya", "Ispaniya", "Gollandiya", "Rossiya", "Fransiya.")
t.B("Buyuk Britaniya AQSH mustaqilligini qaysi sulh bilan tan oldi?", "1783-yilgi Parij sulhi", "1763-yilgi Parij sulhi", "Utrext sulhi", "Vestfal sulhi", "1783-yil, Parij sulhi.")
t.B("Yashinqaytargichni ixtiro qilgan «Amerika otalari»dan biri kim?", "Benjamin Franklin", "Jorj Vashington", "Jeyms Medison", "Tomas Jefferson", "Benjamin Franklin.")
t.B("AQSH Konstitutsiyasi qachon qabul qilingan?", "1787-yil 17-sentyabrda", "1776-yil 4-iyulda", "1789-yilda", "1783-yilda", "1787-yil 17-sentyabr.")
t.B("Konstitutsiyaga ko‘ra AQSH prezidenti necha yil muddatga saylanadi?", "4 yil", "6 yil", "5 yil", "7 yil", "4 yil.")
t.B("AQShning birinchi prezidenti qachon saylangan?", "1789-yilda", "1776-yilda", "1787-yilda", "1783-yilda", "1789-yil, Jorj Vashington.")
t.B("Yel universitetiga qachon asos solingan?", "1701-yilda", "1776-yilda", "1636-yilda", "1765-yilda", "1701-yil.")
t.B("1765-yilga kelib mustamlakalarda nechta haftalik jurnal nashr qilingan?", "26 ta", "75 ta", "100 ta", "9 ta", "26 ta.")
t.NAT("Britaniya parlamenti Amerika tadbirkorlariga taqiq va cheklovlar o‘rnatib, soliqlarni oshirdi.", "amerikaliklarning dastlabki norozilik chiqishlari boshlandi", "amerikaliklar Britaniyaga sodiqlik bildirdi", "mustamlakalar boyib ketdi", "soliqlar bekor qilindi", "Norozilik chiqishlari.")
t.NAT("Amerika va Fransiya o‘rtasida «Do‘stlik va tijorat bitimi» imzolandi.", "1782-yilda ingliz qo‘shinlarining asosiy qismi taslim bo‘ldi", "Fransiya Amerikani bosib oldi", "urush Britaniya g‘alabasi bilan tugadi", "Amerika Fransiyaga qaram bo‘ldi", "Ingliz qo‘shinlari taslim bo‘ldi.")
t.NAT("1787-yilda Filadelfiyada Federal Konvent ishlab, uzoq bahslar bo‘ldi.", "AQSH Konstitutsiyasi qabul qilinib, respublika tuzumi o‘rnatildi", "monarxiya o‘rnatildi", "shtatlar ajralib ketdi", "Britaniya hokimiyati tiklandi", "Konstitutsiya qabul qilindi.")
t.NAT("Mag‘rur hindular oq tanlilar uchun ishlashni xohlamadi, mustamlakalarda ishchi kuchi yetishmadi.", "XVII asrdan Afrikadan ko‘plab qora tanli qullar olib kelindi", "hindular plantatsiyalarda ishladi", "Yevropadan ishchilar kelmadi", "plantatsiyalar yopildi", "Afrikadan qullar.")
t.TF("4-iyul AQSHda Mustaqillik kuni sifatida nishonlanadi.", True, "To‘g‘ri.")
t.TF("Mustaqillik uchun urush asosan mamlakat janubida bo‘lib o‘tgan.", False, "Noto‘g‘ri: asosan shimolda bo‘lib o‘tgan.")
t.TF4([("1785-yilda AQSHda 75 ta gazeta nashr qilingan.", True), ("Benjamin Uest va Jon Singlton Kopli Yevropada tanilgan rassomlar bo‘ldi.", True),
       ("Parij muzokaralarida Franklin, Adams va Jey qatnashdi.", True), ("Shimoliy Amerikani asosan Ispaniya va Portugaliya egallagan.", False)],
      "4-noto‘g‘ri: asosan Angliya va Fransiya egallagan.")
t.MUL([("Amerika inqilobi milliy-ozodlik urushi shaklida o‘tdi.", True),
       ("Deklaratsiyada xalq suvereniteti prinsipi e’lon qilindi.", True),
       ("Birinchi Qit’a Kongressi darhol Britaniyadan ajralishni e’lon qildi.", False)],
      "III noto‘g‘ri: Kongress ajralish masalasini ko‘tarishga jur’at qilmadi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Jeymstaun tashkil qilindi", "Plimut manzilgohi paydo bo‘ldi", "Birinchi Qit’a Kongressi", "Mustaqillik Deklaratsiyasi", "Parij sulhi", "AQSH Konstitutsiyasi"],
      "1607 → 1620 → 1774 → 1776 → 1783 → 1787.")
t.MATCH("«Amerika otalari»ni faoliyati bilan moslashtiring.", ["Jorj Vashington", "Tomas Jefferson", "Benjamin Franklin", "J. Adams va J. Jey"],
        ["bosh qo‘mondon va birinchi prezident", "Mustaqillik Deklaratsiyasi muallifi", "yashinqaytargich ixtirochisi", "Parij muzokaralari ishtirokchilari", "Yel universiteti asoschisi"], 'abcd',
        "Vashington – qo‘mondon, prezident; Jefferson – Deklaratsiya; Franklin – yashinqaytargich; Adams va Jey – Parij muzokaralari.")
t.VENN("Mustaqillik Deklaratsiyasi (1776)", "AQSH Konstitutsiyasi (1787)",
       [("4-iyulda qabul qilingan", 1), ("Tomas Jefferson zakovati mahsuli", 1),
        ("4 yillik prezident lavozimini joriy qildi", 2), ("Federal Konventda qabul qilingan", 2),
        ("Filadelfiyada qabul qilingan", 3)],
       "Ikkalasi ham Filadelfiyada qabul qilingan.")
t.MAPN('usa_e', ['Filadelfiya', 'Jeymstaun', 'Boston', 'Chikago'], "1774-yilda Birinchi Qit’a Kongressi yig‘ilgan va 1787-yilda Konstitutsiya qabul qilingan shahar xaritada qaysi raqamda?",
       "Filadelfiya.")

# 12-mavzu. Lotin Amerikasi mustamlakachilik zulmi ostida
t = Topic('y9j12', 9112); TOPICS['y9j12'] = t
t.B("1519-yilda 600 nafar askari bilan atsteklar poytaxtini egallagan konkistador kim?", "Kortes", "Pisarro", "Kolumb", "Magellan", "Kortes.")
t.B("168 kishilik otryad bilan inklar armiyasini yenggan konkistador kim?", "Pisarro", "Kortes", "Atuey", "Vespuchchi", "Pisarro.")
t.B("Ispan mustamlakalarida butun hokimiyat kimning qo‘lida edi?", "vitse-qirol yoki general-kapitan", "kasiklar", "alkoldlar", "korrexidorlar", "Vitse-qirol yoki general-kapitan.")
t.B("Hindu qishloqlari tepasida kimlar turgan?", "kasiklar", "korrexidorlar", "gubernatorlar", "vitse-qirollar", "Hokimiyati nasliy kasiklar.")
t.B("Raqobatning oldini olish uchun mustamlakalarda nimani yetishtirish taqiqlangan?", "uzum va olxo‘ri", "shakarqamish", "paxta", "kofe", "Uzum, olxo‘ri, ipak qurti.")
t.B("400 yil davomida Amerikaga qancha qul olib kelingan?", "15 mln ga yaqin", "70 mln dan ortiq", "1 mln", "500 ming", "15 mln ga yaqin.")
t.B("Kubaning birinchi milliy qahramoni va Amerikaning birinchi isyonchisi kim?", "Atuey", "Kortes", "Pisarro", "Palmares", "Atuey.")
t.B("XVI asrda Markaziy Meksikada mahalliy aholi soni necha marta kamaygan?", "10 marta", "2 marta", "100 marta", "5 marta", "10 marta.")
t.B("Kon va plantatsiyalarga necha yoshdagi hindu erkaklar ajratilishi lozim edi?", "15–60 yosh", "18–40 yosh", "10–50 yosh", "20–70 yosh", "15 yoshdan 60 yoshgacha.")
t.B("Kubada shakarqamish yig‘imida qullar sutkasiga necha soat ishlagan?", "18–20 soat", "8–10 soat", "12 soat", "24 soat", "18–20 soat.")
t.B("Yevropalik va afrikalikning nikohidan tug‘ilgan farzand qanday ataladi?", "mulat", "metis", "sambo", "kreol", "Mulat.")
t.B("Hindu va afrikalikning nikohidan tug‘ilgan farzand qanday ataladi?", "sambo", "mulat", "metis", "kreol", "Sambo.")
t.B("Lotin Amerikasiga birinchi ko‘chib kelgan ispan va portugallarning avlodlari kimlar?", "kreollar", "metislar", "mulatlar", "sambolar", "Kreollar.")
t.B("Kuba hindulari qo‘zg‘oloni qachon bo‘lgan?", "1511–1512-yillarda", "1630–1697-yillarda", "1791-yilda", "1519-yilda", "1511–1512.")
t.B("XVI asrning 30-yillarida Peru hindulari qanday davlat tuzdi?", "Yangi Ink davlati", "Palma Respublikasi", "San-Domingo", "Atsteklar davlati", "Yangi Ink davlati.")
t.B("Braziliyadagi Palma Respublikasi qachondan qachongacha mavjud bo‘lgan?", "1630–1697-yillarda", "1511–1512-yillarda", "1519–1550-yillarda", "1791–1804-yillarda", "1630–1697.")
t.B("Palma Respublikasini kim boshqargan?", "Oqsoqollar Kengashi", "vitse-qirol", "kasik", "general-kapitan", "Oqsoqollar Kengashi.")
t.B("Gaiti orolidagi fransuz mustamlakasining fransuzcha nomi nima?", "San-Domingo", "San Salvador", "Palmares", "Yangi Ispaniya", "San-Domingo.")
t.NAT("Yevropaliklar Yangi Dunyoga vabo, o‘lat va tifni olib keldi.", "kasalliklarga ko‘nikmasi yo‘q mahalliy aholi qirilib ketdi", "hindular kasallikka chidamli chiqdi", "aholi ko‘paydi", "yevropaliklar ketib qoldi", "Aholi qirildi.")
t.NAT("Mahalliy aholi kamayib, ishchi kuchiga talab ortdi.", "Afrikadan qora tanli qullarni olib kelish boshlandi", "hindular ozod qilindi", "plantatsiyalar yopildi", "Yevropadan ishchilar keltirildi", "Afrikadan qullar.")
t.NAT("Shimoliy Amerikadagi inqilobiy voqealar Lotin Amerikasiga ta’sir qildi.", "ispan va portugal mustamlakalari o‘zaro savdo huquqini oldi, ustama soliq kamaytirildi", "mustamlakalar mustaqil bo‘ldi", "savdo taqiqlandi", "qullik bekor qilindi", "O‘zaro savdo huquqi.")
t.NAT("Gaitida qo‘zg‘olon ko‘tarildi.", "1791-yilgi dekret bilan Fransiya hududiga qadam qo‘ygan qullarga ozodlik berildi", "qo‘zg‘olon hech narsa bermadi", "Gaiti Ispaniyaga o‘tdi", "plantatorlar ozod qilindi", "1791-yilgi dekret.")
t.TF("Metislar, mulatlar va sambolar fuqarolik huquqlaridan mahrum edi.", True, "To‘g‘ri.")
t.TF("Ispan hukumati mustamlakalarda manufakturalar qurilishini rag‘batlantirgan.", False, "Noto‘g‘ri: manufakturalar qurilishiga to‘sqinlik qilgan.")
t.TF4([("Atuey ispanlar tomonidan gulxanda yoqilgan.", True), ("Gaitida 4–5 ming plantator qo‘lida 500 ming qul ishlagan.", True),
       ("XVIII asrdan mustamlakalarga ayol qullar ham olib kelina boshlandi.", True), ("Palma Respublikasining aholisi 200 ming kishi edi.", False)],
      "4-noto‘g‘ri: 20 ming aholisi bor edi.")
t.MUL([("Mustamlakalarda tuz, tamaki, qog‘oz savdosiga davlat monopoliyasi bor edi.", True),
       ("Hindular hokimiyat ruxsatisiz yashash joyini o‘zgartira olmasdi.", True),
       ("Mustamlakalar boshqa davlatlar bilan erkin savdo qila olardi.", False)],
      "III noto‘g‘ri: mustaqil savdo aloqalari o‘rnatish huquqi yo‘q edi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Kolumb Amerikani ochdi", "Kuba hindulari qo‘zg‘oloni", "Kortes atsteklar poytaxtini egalladi", "Palma Respublikasi e’lon qilindi", "Palma Respublikasi tugatildi", "qullarni ozod qiluvchi fransuz dekreti"],
      "1492 → 1511 → 1519 → 1630 → 1697 → 1791.")
t.MATCH("Irqiy guruhlarni kelib chiqishi bilan moslashtiring.", ["Metis", "Mulat", "Sambo", "Kreol"],
        ["yevropalik + hindu", "yevropalik + afrikalik", "hindu + afrikalik", "birinchi ko‘chib kelgan ispan va portugallar avlodi", "afrikalik qullar avlodi"], 'abcd',
        "Metis – yevropalik+hindu; mulat – yevropalik+afrikalik; sambo – hindu+afrikalik; kreol – ko‘chib kelganlar avlodi.")
t.VENN("Kortes", "Pisarro",
       [("600 nafar askar bilan", 1), ("atsteklar poytaxtini egalladi", 1),
        ("168 kishilik otryad bilan", 2), ("inklar armiyasini yengdi", 2),
        ("ispan konkistadori", 3)],
       "Ikkalasi ispan konkistadorlari.")
t.MAPMATCH('latam', ['Tenochtitlan', 'Kusko', 'Kuba', 'Braziliya'],
           ["1519-yilda Kortes egallagan atsteklar poytaxti", "Pisarro bo‘ysundirgan inklar davlati markazi", "1511–1512-yillarda Atuey boshchiligida hindular qo‘zg‘olon ko‘targan orol", "Qochoq qullar Palma Respublikasini tuzgan hudud"],
           "1 – Tenochtitlan; 2 – Kusko; 3 – Kuba; 4 – Braziliya.")
