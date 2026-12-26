from qlib import Topic, PLACES, REG
TOPICS = {}

# 17-mavzu. Yaponiya va Koreya
t = Topic('y9j17', 9117); TOPICS['y9j17'] = t
t.B("Portugallar Yaponiya qirg‘oqlariga qachon kelgan?", "1542-yilda", "1592-yilda", "1603-yilda", "1614-yilda", "1542-yil.")
t.B("Yaponiyada samuraylar toifasi qanday atalgan?", "Si", "No", "Ko", "Syo", "Si – samuraylar; No – dehqonlar; Ko – hunarmandlar; Syo – savdogarlar.")
t.B("Yaponiyada viloyatlarni nazorat qilgan feodallar qanday atalgan?", "daymyolar", "syogunlar", "mikadolar", "mandarinlar", "Daymyolar.")
t.B("Yaponiyada amalda siyosiy hokimiyat kimning qo‘lida edi?", "syogun", "mikado", "daymyo", "samuray", "Harbiy hukmdor – syogun.")
t.B("Tokugava Ieyasu qachon syogun unvonini qabul qilgan?", "1603-yilda", "1592-yilda", "1542-yilda", "1716-yilda", "1603-yil.")
t.B("Tokugava syogunligining poytaxti qaysi shahar?", "Edo (Tokio)", "Kioto", "Osaka", "Nagasaki", "Edo (zamonaviy Tokio).")
t.B("Tokugavalar Yaponiyani qachongacha boshqargan?", "1867-yilgacha", "1745-yilgacha", "1911-yilgacha", "1603-yilgacha", "1867-yilgacha.")
t.B("Xristian dinini taqiqlovchi qonun qachon chiqarilgan?", "1614-yilda", "1603-yilda", "1592-yilda", "1742-yilda", "1614-yil.")
t.B("Tokugava sulolasining islohotchi sakkizinchi syoguni kim?", "Yosimune", "Ienari", "Tokugava Ieyasu", "Oda Nobunaga", "Yosimune (1716–1745).")
t.B("Yosimune ma’muriy islohotida boshqaruvchilarning necha foizi almashtirildi?", "80 foizi", "50 foizi", "20 foizi", "100 foizi", "80 foizi.")
t.B("Yosimune poraxo‘rlik uchun qanday jazo belgilagan?", "o‘lim jazosi", "surgun", "jarima", "lavozimdan bo‘shatish", "O‘lim jazosi.")
t.B("Yosimune joriy etgan qonunlar to‘plami qanday ataladi?", "«100 moddali farmon»", "«Qonunlarning buyuk to‘plami»", "«Nizom-i-jadid»", "«Sudebnik»", "«100 moddali farmon».")
t.B("Yaponiya qo‘shini Koreyaga qachon bostirib kirgan?", "1592-yilda", "1627-yilda", "1637-yilda", "1542-yilda", "1592-yil.")
t.B("Yapon flotini tor-mor qilgan koreys flot qo‘mondoni kim?", "Li Sun Sin", "Yeongjo", "Kim Xondo", "Chon Son", "Li Sun Sin.")
t.B("1593-yilda Pxenyan va Seulni qaysi qo‘shinlar ozod qildi?", "Xitoy va Koreyaning birlashgan qo‘shinlari", "yapon qo‘shinlari", "manchjurlar", "portugallar", "Xitoy va Koreya qo‘shinlari.")
t.B("1637-yilgi shartnomaga ko‘ra Koreya qiroli kimning vassali bo‘ldi?", "manchjurlarning", "yaponlarning", "minlarning", "ruslarning", "Manchjurlarning.")
t.B("Koreya qiroli Yeongjo qaysi yillarda hukmronlik qilgan?", "1725–1776-yillarda", "1716–1745-yillarda", "1787–1837-yillarda", "1592–1637-yillarda", "1725–1776.")
t.B("XVII asrda paydo bo‘lgan, aktyorlari faqat erkaklar bo‘lgan yapon teatri qaysi?", "kabuki", "kunsyuy", "no", "Pekin operasi", "Kabuki.")
t.B("Xokku janrining eng mashhur namoyandasi kim?", "Masuo Basyo", "Kim Xondo", "Yosimune", "Li Myonuk", "Masuo Basyo.")
t.B("Sintoizmning asosiy xudosi kim?", "Quyosh ma’budasi Amaterasu", "Budda", "mikado", "Konfutsiy", "Amaterasu.")
t.NAT("Missionerlar xristianlikni zo‘r berib targ‘ib qildi, ularning ko‘pchiligi Yaponiyani bosib olishni maqsad qilgan edi.", "syogun xristianlikni taqiqlab, Yaponiya tashqi dunyodan o‘zini ajratib qo‘ydi", "Yaponiya xristian davlatiga aylandi", "Yaponiya Portugaliya mustamlakasi bo‘ldi", "budda dini taqiqlandi", "O‘zini o‘zi ajratish siyosati.")
t.NAT("Yosimune qo‘riq yerlarni o‘zlashtirishni rag‘batlantirib, sholi maydonlarini kengaytirdi.", "yaponlar uzoq vaqt oziq-ovqat muammosidan xalos bo‘ldi", "ocharchilik boshlandi", "dehqonlar yerdan ayrildi", "sholi ekish taqiqlandi", "Oziq-ovqat muammosi hal bo‘ldi.")
t.NAT("1742-yilda Yosimune yevropaliklarning tabiiy fanlar kitoblarini kiritishga ruxsat berdi.", "yaponlar matematika, astronomiya va tibbiyot bilimlarini rivojlantirdi", "yevropaliklar quvildi", "kitoblar yondirildi", "fanlar taqiqlandi", "Bilimlar rivojlandi.")
t.NAT("Ienari isrofgarchilik va poraxo‘rlikka qarshi kurash e’lon qilib, qat’iy tejamkorlik yuritdi.", "savdogarlar, sudxo‘rlar va dvoryanlar noroziligiga sabab bo‘ldi", "hamma uni qo‘llab-quvvatladi", "budjet xarajatlari oshdi", "poraxo‘rlik ko‘paydi", "Norozilik.")
t.TF("XVIII asr oxiriga kelib deyarli barcha samuraylar savodli edi.", True, "To‘g‘ri.")
t.TF("Yaponiyada imperator (mikado) davlatni bevosita boshqargan.", False, "Noto‘g‘ri: mikado «tirik xudo» edi, davlatni syogun boshqargan.")
t.TF4([("Portugallar Yaponiyaga o‘qotar qurollar olib kelgan.", True), ("1785-yilda Koreyada «Qonunlarning buyuk to‘plami» tuzilgan.", True),
       ("Koreyada «tog‘ va suvni tasvirlash» janrida Kim Xondo ijod qilgan.", True), ("O‘zini o‘zi ajratish siyosati 20 yil davom etgan.", False)],
      "4-noto‘g‘ri: 200 yildan ortiq davom etgan.")
t.MUL([("Yaponiyani birlashtirishda Oda Nobunaga va Toyotomi Xideyosi xizmati katta.", True),
       ("Yeongjo davrida so‘roqda oyoqlarni sindirish qiynog‘i taqiqlandi.", True),
       ("Manchjurlar Koreyaga birinchi marta 1592-yilda bostirib kirgan.", False)],
      "III noto‘g‘ri: manchjurlar 1627-yilda bostirib kirgan, 1592-yilda yaponlar kirgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["portugallar Yaponiyaga keldi", "yaponlar Koreyaga bostirib kirdi", "Tokugava Ieyasu syogun bo‘ldi", "xristianlik taqiqlandi", "manchjurlar Koreyaga bostirib kirdi", "Koreya manchjurlar vassali bo‘ldi"],
      "1542 → 1592 → 1603 → 1614 → 1627 → 1637.")
t.MATCH("Yapon atamalarini izohi bilan moslashtiring.", ["Mikado", "Syogun", "Samuray", "Daymyo"],
        ["imperator – «tirik xudo»", "amaldagi harbiy hukmdor", "harbiy-feodal tabaqa (xizmat qilish)", "viloyatni nazorat qilgan feodal", "savdogar"], 'abcd',
        "Mikado – imperator; syogun – harbiy hukmdor; samuray – harbiy tabaqa; daymyo – feodal.")
t.VENN("Yosimune", "Ienari",
       [("sakkizinchi syogun", 1), ("«100 moddali farmon»", 1),
        ("o‘n birinchi syogun", 2), ("ocharchilikka qarshi sholi zaxirasi yaratdi", 2),
        ("poraxo‘rlikka qarshi kurashdi", 3)],
       "Ikkalasi tokugava syogunlari, poraxo‘rlikka qarshi kurashgan.")
t.MAPMATCH('japko', ['Edo (Tokio)', 'Kioto', 'Seul', 'Pxenyan'],
           ["Tokugava syogunligining poytaxti", "Mikado qarorgohi bo‘lgan shahar", "1592-yilda yaponlar, keyin manchjurlar egallagan Koreya poytaxti", "1592-yilda yaponlar egallab, 1593-yilda ozod qilingan Koreya shahri"],
           "1 – Edo; 2 – Kioto; 3 – Seul; 4 – Pxenyan.")

# 18-mavzu. Usmoniylar imperiyasi
t = Topic('y9j18', 9118); TOPICS['y9j18'] = t
t.B("Usmoniylar imperiyasida viloyatlar nimalarga bo‘lingan?", "sanjoqlarga", "uyezdlarga", "provinsiyalarga", "kantonlarga", "Sanjoq (tuman)larga.")
t.B("Sanjoqlarni kim boshqargan?", "sanjoqbey", "vali", "vazir", "sipohiy", "Sanjoqbey.")
t.B("Usmoniylarning doimiy piyoda qo‘shini qanday atalgan?", "yanicharlar", "sipohiylar", "mamluklar", "samuraylar", "Yanicharlar («yangi qo‘shin»).")
t.B("Chaldiron jangi qachon bo‘lgan?", "1514-yilda", "1516-yilda", "1517-yilda", "1547-yilda", "1514-yil.")
t.B("Chaldiron jangidan keyin usmoniylar qaysi shaharni egalladi?", "Tabriz", "Isfahon", "Bag‘dod", "Qohira", "Safaviylar poytaxti Tabriz.")
t.B("1517-yilda Salim I armiyasi qaysi shaharga kirdi?", "Qohira", "Damashq", "Makka", "Bag‘dod", "Qohira.")
t.B("Ka’baning kalitini qo‘lga kiritgan sulton kim?", "Salim I", "Sulaymon I", "Salim III", "Mehmed II", "Salim I.")
t.B("Usmoniylar imperiyasi o‘z harbiy yutuqlarining eng cho‘qqisiga kimning davrida yetdi?", "Sulaymon I Qonunchi", "Salim I", "Salim III", "Mahmud II", "Sulaymon Qonunchi (1520–1566).")
t.B("1547-yilgi shartnomaga ko‘ra qaysi hudud Turkiya va Avstriya o‘rtasida bo‘lib olindi?", "Vengriya", "Polsha", "Serbiya", "Gretsiya", "Vengriya.")
t.B("Sulaymon Qonunchi necha marta harbiy yurishlarda qatnashgan?", "13 marta", "10 marta", "46 marta", "5 marta", "13 marta (10 tasi Yevropada).")
t.B("Mashhur barqut qaysi shaharda ishlab chiqarilgan?", "Bursa", "Konya", "Iznik", "Anqara", "Bursa.")
t.B("Iznik shahri nimasi bilan mashhur edi?", "kulolchilik", "gilam", "barqut", "temir buyumlar", "Kulolchilik.")
t.B("Fransiya savdogarlari Turkiyada necha foiz boj to‘lagan?", "3 foiz", "10 foiz", "30 foiz", "1 foiz", "Atigi 3 foiz.")
t.B("XVIII asrda Turkiya Rossiya bilan necha marta urushgan?", "besh marta", "ikki marta", "o‘n marta", "bir marta", "Besh marta.")
t.B("Salim III qachon taxtga kelgan?", "1789-yilda", "1520-yilda", "1683-yilda", "1807-yilda", "1789-yil.")
t.B("Salim III islohotlari qanday nom olgan?", "«Nizom-i-jadid» («Yangi tuzum»)", "«Tanzimot»", "«Qonunlarning buyuk to‘plami»", "«100 moddali farmon»", "«Nizom-i-jadid».")
t.B("Salim III davrida flot uchun nechta yirik harbiy kema qurildi?", "23 ta", "350 ta", "13 ta", "100 ta", "23 ta.")
t.B("«Sayohatnoma» asarining muallifi kim?", "Avliyo Chalabiy", "Kotib Chalabiy", "Sinon", "Mustafo Koshifzoda", "Avliyo Chalabiy.")
t.B("XVI asrning buyuk turk me’mori kim?", "Sinon", "Kotib Chalabiy", "Avliyo Chalabiy", "Xizir Xalifa Tabariy", "Me’mor Sinon.")
t.NAT("1514-yilda Chaldironda usmoniylar Safaviylarga qattiq zarba berdi.", "1515-yilgi sulhga ko‘ra Armanistonning bir qancha tumanlari Turkiyaga o‘tdi", "Turkiya Eronga qaram bo‘ldi", "Safaviylar Istanbulni egalladi", "usmoniylar Eronda mustahkam o‘rnashdi", "Armaniston tumanlari Turkiyaga o‘tdi.")
t.NAT("Usmoniylar imperiyasi hududi kengayib, yirik savdo yo‘llari Turkiya nazoratiga o‘tdi.", "markaziy hokimiyat va harbiy qudrat yanada yuksaldi", "imperiya parchalandi", "savdo to‘xtadi", "Turkiya Yevropaga qaram bo‘ldi", "Qudrat yuksaldi.")
t.NAT("Yevropa savdogarlariga past boj kabi imtiyozlar berildi.", "Turkiya bozorlari Yevropa tovarlariga to‘lib, mahalliy hunarmandchilikka zarba berildi", "hunarmandchilik gullab-yashnadi", "Turkiya eksporti oshdi", "Yevropa tovarlari taqiqlandi", "Hunarmandchilikka zarba.")
t.NAT("Salim III islohotlaridan yanicharlar va ruhoniylar norozi bo‘ldi.", "yanicharlar qo‘zg‘olon ko‘tarib, Salim IIIni o‘ldirdi, islohotlar bekor qilindi", "islohotlar to‘liq amalga oshdi", "yanicharlar tarqatildi", "Salim III kuchaydi", "Islohotlar bekor qilindi.")
t.TF("Sulaymon Qonunchi davrida imperiya maydoni butun Yevropa hududidan katta bo‘lgan.", True, "To‘g‘ri.")
t.TF("Usmoniy hunarmandchiligida yollanma ishchi kuchidan keng foydalanilgan.", False, "Noto‘g‘ri: mayda ishlab chiqarish hukmron bo‘lib, yollanma kuchdan foydalanilmagan.")
t.TF4([("Sultonning barcha fuqarolari uning qullari hisoblangan.", True), ("1683-yilgi Vena ostidagi mag‘lubiyat yevropaliklar foydasiga burilish yasadi.", True),
       ("Ushak va Konyada to‘qilgan gilamlar mashhur edi.", True), ("Usmoniylar Maltani muvaffaqiyatli bosib oldi.", False)],
      "4-noto‘g‘ri: Maltani bosib olishga urinish muvaffaqiyatsiz bo‘lgan.")
t.MUL([("Sipohiylar yerni harbiy majburiyat evaziga olgan.", True),
       ("To‘pqopi saroyidagi Bag‘dod va Ravon ko‘shklari XVII asr me’morchiligi namunasi.", True),
       ("Usmoniylar Venani 1547-yilda egallab oldi.", False)],
      "III noto‘g‘ri: Venani egallashga urinish muvaffaqiyatsiz tugagan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Chaldiron jangi", "usmoniylar Qohiraga kirdi", "Sulaymon I taxtga keldi", "Vengriya bo‘lib olindi", "Vena ostida mag‘lubiyat", "Salim III taxtga keldi"],
      "1514 → 1517 → 1520 → 1547 → 1683 → 1789.")
t.MATCH("Shaharlarni mashhur mahsulotlari bilan moslashtiring.", ["Bursa", "Konya", "Anqara", "Iznik"],
        ["barqut", "gilam", "echki junidan mato", "kulolchilik", "mis buyumlar"], 'abcd',
        "Bursa – barqut; Konya – gilam; Anqara – echki juni matosi; Iznik – kulolchilik.")
t.VENN("Salim I", "Sulaymon I Qonunchi",
       [("Chaldironda Safaviylarni yengdi", 1), ("Ka’ba kalitini qo‘lga kiritdi", 1),
        ("46 yil hukmronlik qildi", 2), ("Venani qamal qildi", 2),
        ("usmoniylar sultoni", 3)],
       "Ikkalasi usmoniylar sultonlari.")
t.MAPMATCH('mideast', ['Tabriz', 'Qohira', 'Makka', 'Belgrad'],
           ["1514-yilda usmoniylar egallagan Safaviylar poytaxti", "1517-yilda Salim I armiyasi kirgan Misr shahri", "Ka’ba joylashgan muqaddas shahar", "Sulaymon I bosib olib, Yevropaga yo‘l ochgan shahar"],
           "1 – Tabriz; 2 – Qohira; 3 – Makka; 4 – Belgrad.")

# 19-mavzu. Eron rivojlanish va qaramlik arafasida
t = Topic('y9j19', 9119); TOPICS['y9j19'] = t
t.B("Eronni yagona davlatga birlashtirgan Ardabil hokimi kim?", "Ismoil Safaviy", "Abbos I", "Nodirshoh", "Og‘a Muhammad", "Ismoil I Safaviy.")
t.B("Ismoil I qachon o‘zini shahanshoh deb e’lon qilgan?", "1502-yilda", "1514-yilda", "1587-yilda", "1736-yilda", "1502-yil, Tabrizni egallagach.")
t.B("Safaviylar davlatining dastlabki poytaxti qaysi shahar?", "Tabriz", "Isfahon", "Tehron", "Ardabil", "Tabriz.")
t.B("Ismoil I davrida qaysi mazhab Eronning davlat diniga aylandi?", "shia", "sunniy", "zardushtiylik", "xristianlik", "Shia mazhabi.")
t.B("Bir umrga, lekin meros bo‘lmaslik sharti bilan beriladigan yer egaligi shakli qanday atalgan?", "tiyul", "suyurg‘ol", "amlok", "iqto", "Tiyul.")
t.B("Safaviylar davlati qaysi shoh davrida qudrat cho‘qqisiga yetdi?", "Abbos I", "Ismoil I", "Sulton Husayn", "Taxmasp II", "Abbos I (1587–1629).")
t.B("Abbos I poytaxtni qaysi shaharga ko‘chirdi?", "Isfahonga", "Tehronga", "Sherozga", "Mashhadga", "Tabrizdan Isfahonga.")
t.B("Davlatga qarashli yerlar qanday atalgan?", "mulki devoniy (amlok)", "tiyul", "suyurg‘ol", "vaqf", "Mulki devoniy (amlok).")
t.B("1710-yilda dehqonlarning yerni tashlab ketishini taqiqlovchi farmon chiqargan hukmdor kim?", "Sulton Husayn", "Abbos I", "Nodirshoh", "Fotih Ali shoh", "Sulton Husayn.")
t.B("1722-yilda Eronga hujum qilgan afg‘onlar yetakchisi kim?", "Mir Mahmud", "Nodir Qulibek", "Og‘a Muhammad", "Karimxon", "Mir Mahmud.")
t.B("Nodirshoh qaysi turkman qabilasidan bo‘lgan?", "afshar", "qojar", "zend", "sur", "Afshar qabilasidan.")
t.B("Nodirshoh qachon o‘zini Eron shohi deb e’lon qildi?", "1736-yilda", "1722-yilda", "1747-yilda", "1758-yilda", "1736-yil.")
t.B("Nodirshoh qachon o‘ldirilgan?", "1747-yilda", "1736-yilda", "1739-yilda", "1796-yilda", "1747-yil.")
t.B("1758-yilda taxt uchun kurashda qaysi qabila g‘alaba qozondi?", "zend", "qojar", "afshar", "safaviy", "Zend qabilasi.")
t.B("Qojarlar poytaxtni qaysi shaharga ko‘chirdi?", "Tehronga", "Isfahonga", "Tabrizga", "Sherozga", "Tehron.")
t.B("Qojarlar sulolasi Eronda qachongacha hukmronlik qilgan?", "1925-yilgacha", "1796-yilgacha", "1911-yilgacha", "1857-yilgacha", "1925-yilgacha.")
t.B("1507-yilda portugallar Fors ko‘rfazidagi qaysi orolni egalladi?", "Hormuz", "Kipr", "Bahrayn", "Seylon", "Hormuz oroli.")
t.B("G‘arbda «Sharq Rafaeli» deb tan olingan miniatura ustasi kim?", "Kamoliddin Behzod", "Soib Tabriziy", "Xatoiy", "Mirza Shafiq", "Kamoliddin Behzod.")
t.B("Shoh Ismoilning taxallusi qanday bo‘lgan?", "Xatoiy", "Soib", "Behzod", "Afshar", "Xatoiy.")
t.NAT("XV asr oxirida Eron o‘zaro urushayotgan mustaqil hududlarga bo‘linib ketdi.", "mamlakat zaiflashib, Turkiya bosqini xavfi kuchaydi", "Eron qudratli davlatga aylandi", "Eron Hindistonni bosib oldi", "Turkiya Eronga qaram bo‘ldi", "Turkiya xavfi kuchaydi.")
t.NAT("XVIII asrdan tiyul yer egaligi ko‘payib, davlat yerlari va daromadi kamaydi; soliqlar oshirildi.", "dehqon xo‘jaliklari xonavayron bo‘lib, ichki savdo keskin kamaydi", "dehqonlar boyidi", "savdo gullab-yashnadi", "xazina to‘ldi", "Iqtisodiy inqiroz.")
t.NAT("1722-yilda afg‘onlar Mir Mahmud boshchiligida Eronga hujum qildi.", "Sulton Husayn hokimiyatni topshirdi, afg‘onlarga qaramlik davri boshlandi", "afg‘onlar tor-mor etildi", "Eron Afg‘onistonni egalladi", "Safaviylar kuchaydi", "Afg‘onlarga qaramlik.")
t.NAT("Safaviylar savdoda chet elliklarga keng imtiyozlar berdi.", "Eron Yevropa davlatlari uchun daromad manbaiga aylanib qoldi", "Eron eksporti oshib boyidi", "chet elliklar quvildi", "hunarmandchilik gullab-yashnadi", "Daromad manbaiga aylandi.")
t.TF("Nodirshoh shia mazhabi o‘rniga sunniy mazhabini davlat dini qilib o‘rnatdi.", True, "To‘g‘ri.")
t.TF("XVII asr o‘rtalarida ingliz «Ost Indiya» kompaniyasi Eronda gollandlarni ortda qoldirdi.", False, "Noto‘g‘ri: golland kompaniyasi inglizlarni ortda qoldirdi.")
t.TF4([("Abbos I Usmoniylarni yengib, Iroq va G‘ilonni qo‘shib oldi.", True), ("Abbos I muntazam qo‘shin barpo etdi.", True),
       ("Isfahonda Shoh masjidi va Chexel Sotun saroyi bunyod etildi.", True), ("Og‘a Muhammadxon 50 yil hukmronlik qildi.", False)],
      "4-noto‘g‘ri: u 1796-yilda shahanshoh bo‘lib, keyingi yili o‘ldirildi.")
t.MUL([("Nodirshoh imperiyasiga Xiva va Buxoro xonliklari ham kirgan.", True),
       ("Abbos I Sheroz va Isfahonda ingliz faktoriyalari ochishga ruxsat berdi.", True),
       ("Ismoil I suyurg‘ol yer egaligini kengaytirdi.", False)],
      "III noto‘g‘ri: u suyurg‘olni deyarli butunlay bekor qilib, tiyulni joriy etdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Ismoil I shahanshoh deb e’lon qilindi", "portugallar Hormuzni egalladi", "Abbos I taxtga keldi", "afg‘onlar Eronga hujum qildi", "Nodirshoh Eron shohi bo‘ldi", "qojarlar hokimiyatni egalladi"],
      "1502 → 1507 → 1587 → 1722 → 1736 → 1796.")
t.MATCH("Sulolalarni asoschi yoki vakili bilan moslashtiring.", ["Safaviylar", "Afshariylar", "Zendlar", "Qojarlar"],
        ["Ismoil I", "Nodirshoh", "1758-yilda g‘olib chiqqan qabila", "Og‘a Muhammad", "Mir Mahmud"], 'abcd',
        "Safaviylar – Ismoil I; afshariylar – Nodirshoh; zendlar – 1758; qojarlar – Og‘a Muhammad.")
t.VENN("Ismoil I", "Abbos I",
       [("Tabrizni poytaxt qildi", 1), ("tiyul yer egaligini joriy etdi", 1),
        ("poytaxtni Isfahonga ko‘chirdi", 2), ("ingliz kemalarini qabul qilishga ruxsat berdi", 2),
        ("Safaviylar sulolasi shohi", 3)],
       "Ikkalasi Safaviylar shohlari.")
t.MAPMATCH('iranafg', ['Tabriz', 'Isfahon', 'Tehron', 'Ormuz'],
           ["1502-yilda Safaviylar poytaxti etib belgilangan shahar", "Abbos I ko‘chirgan poytaxt, miniatura markazi", "Qojarlar poytaxti", "1507-yilda portugallar egallagan Fors ko‘rfazidagi orol"],
           "1 – Tabriz; 2 – Isfahon; 3 – Tehron; 4 – Hormuz.")

# 20-mavzu. Afrika: mustamlakachilikning boshlanishi
t = Topic('y9j20', 9120); TOPICS['y9j20'] = t
t.B("Sahroyi Kabirdan janubdagi mamlakatlar qanday ataladi?", "Tropik Afrika", "Shimoliy Afrika", "Janubiy Afrika", "Magrib", "Tropik Afrika.")
t.B("Kunene va Zambezi daryolaridan pastdagi hudud qanday ataladi?", "Janubiy Afrika", "Tropik Afrika", "Shimoliy Afrika", "Sharqiy Afrika", "Janubiy Afrika.")
t.B("1517-yilda Misr poytaxtini egallab vayron qilgan sulton kim?", "Salim I", "Sulaymon I", "Salim III", "Mehmed II", "Salim I.")
t.B("Misrda turk hukmronligiga qarshi harakatga qaysi masjid shayxlari boshchilik qildi?", "Al-Azhar", "Ka’ba", "Shoh masjidi", "Sulaymoniya", "Al-Azhar masjidi.")
t.B("Napoleonning Misrga yurishi qachon boshlangan?", "1798-yilda", "1795-yilda", "1517-yilda", "1574-yilda", "1798-yil.")
t.B("Korsarlar yetakchisi Arujdan keyin ularga kim boshchilik qildi?", "Xayriddin Barbarossa", "Ahmad Karamanli", "Husayn ibn Ali", "Mulay Ismoil", "Xayriddin Barbarossa (Sariq soqol).")
t.B("Xayriddin Ispaniyadan nechta morisk musulmonni Jazoir va Tunisga olib keldi?", "70 ming", "7 ming", "700 ming", "17 ming", "70 ming.")
t.B("Tripoli ispan armiyasi tomonidan qachon zabt etilgan?", "1510-yilda", "1574-yilda", "1517-yilda", "1504-yilda", "1510-yil.")
t.B("Otasi turk, onasi arab bo‘lganlar qanday atalgan?", "qulo‘g‘lilar", "morisklar", "korsarlar", "shariflar", "Qulo‘g‘lilar.")
t.B("Liviyada qulo‘g‘lilar hokimiyatiga kim boshchilik qilgan?", "Ahmad Karamanli", "Husayn ibn Ali", "Xayriddin", "Mulay Ismoil", "Ahmad Karamanli.")
t.B("Tunis turk qo‘shinlari tomonidan qachon zabt etilgan?", "1574-yilda", "1510-yilda", "1517-yilda", "1957-yilda", "1574-yil.")
t.B("Husayniylar sulolasi Tunisni qachongacha boshqargan?", "1957-yilgacha", "1798-yilgacha", "1911-yilgacha", "1830-yilgacha", "1957-yilgacha.")
t.B("1504-yilda tashkil topgan Sudan davlati qanday atalgan?", "Sennar sultonligi", "Darfur sultonligi", "Fung xonligi", "Shariflar imperiyasi", "Sennar sultonligi.")
t.B("Sudanning eng kuchli va boy davlati qaysi edi?", "Darfur sultonligi", "Sennar sultonligi", "Efiopiya", "Fung", "Darfur sultonligi.")
t.B("Marokashning yuksalishiga eng katta hissa qo‘shgan XVI asr sultoni kim?", "Ahmad al-Mansur", "Mulay Ismoil", "Sidi Muhammad", "Husayn ibn Ali", "Ahmad al-Mansur.")
t.B("Marokashni 55 yil boshqargan hukmdor kim?", "Mulay Ismoil", "Ahmad al-Mansur", "Sidi Muhammad ibn Abdulloh", "Ahmad Karamanli", "Mulay Ismoil.")
t.B("XVI–XVII asrlarda mustaqilligini saqlab qolgan yagona Afrika davlati qaysi?", "Efiopiya", "Misr", "Marokash", "Tunis", "Efiopiya (hukmdori – negus).")
t.B("Afrikaning g‘arbiy qirg‘og‘ida o‘rnashgan va qul savdosini boshlagan birinchi yevropaliklar kimlar?", "portugaliyaliklar", "inglizlar", "gollandlar", "fransuzlar", "Portugaliyaliklar.")
t.B("1530–1600-yillarda portugaliyaliklar Amerikaga qancha qul olib ketgan?", "1 mln ga yaqin", "15 mln", "70 ming", "100 ming", "1 mln ga yaqin.")
t.NAT("Xayriddin ispanlarga qarshi kurashda usmoniylardan yordam so‘radi.", "turklar yordamida Jazoir shaharlari ispanlardan ozod qilindi", "Jazoir Ispaniyaga qo‘shildi", "korsarlar tor-mor etildi", "Jazoir mustaqil respublika bo‘ldi", "Jazoir shaharlari ozod qilindi.")
t.NAT("Al-Azhar shayxlarining chaqirig‘i bilan 1795-yilda Qohira hunarmandlari va savdogarlari do‘konlarini yopdi.", "mamluklar shayxlar bilan muzokara boshlab, zo‘ravonlikka chek qo‘yishga va’da berdi", "mamluklar Qohirani tark etdi", "Napoleon Misrga keldi", "shayxlar qatl etildi", "Mamluklar va’da berdi.")
t.NAT("Al-Azhar fransuz bosqinchilariga qarshi xalq harakati markaziga aylandi.", "Napoleon Misrni tark etishga majbur bo‘ldi", "Misr Fransiyaga qo‘shildi", "Al-Azhar yopildi", "mamluklar Fransiyaga yordam berdi", "Napoleon Misrni tark etdi.")
t.NAT("Amerikada plantatsiyali xo‘jalik keng rivojlanib, qullar mehnatiga ehtiyoj ortdi.", "Afrikadagi qul bozorini egallash uchun Yevropa davlatlari o‘rtasida kuchli kurash boshlandi", "qul savdosi to‘xtadi", "Afrika boyidi", "qullik bekor qilindi", "Qul bozori uchun kurash.")
t.TF("Atlantika orqali qul savdosi jarayonida 60–70 million afrikalik halok bo‘lgan.", True, "To‘g‘ri.")
t.TF("Turklar istilosi Misrdagi ijtimoiy-iqtisodiy munosabatlarni tubdan o‘zgartirdi.", False, "Noto‘g‘ri: katta o‘zgarish kiritmadi, feodallar imtiyozlarini saqladi.")
t.TF4([("Portugallar qirg‘oqlarni «Oltin qirg‘oq», «Qul qirg‘og‘i» kabi zonalarga ajratgan.", True), ("1787-yilda inglizlar Serra-Leoneda qora tanlilar davlatini tuzgan.", True),
       ("XVII asr birinchi yarmida ispan mustamlakalariga qullarni Gollandiya yetkazgan.", True), ("Darfur savdosining asosiy tovari paxta bo‘lgan.", False)],
      "4-noto‘g‘ri: eng katta foyda keltiradigan tovar qullar bo‘lgan.")
t.MUL([("Liviya qulo‘g‘lilari usmoniylar ruxsatisiz Yevropa davlatlari bilan shartnoma imzolagan.", True),
       ("Tropik Afrika davlatlarida urug‘-qabila institutlari saqlanib qolgan.", True),
       ("Qulchilik Afrikada faqat yevropaliklar kelgandan keyin paydo bo‘lgan.", False)],
      "III noto‘g‘ri: avval ham patriarxal, xonaki ko‘rinishda mavjud edi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Sennar sultonligi tashkil topdi", "ispanlar Tripolini egalladi", "Salim I Qohirani egalladi", "turklar Tunisni zabt etdi", "Serra-Leonedagi tajriba", "Napoleonning Misrga yurishi"],
      "1504 → 1510 → 1517 → 1574 → 1787 → 1798.")
t.MATCH("Afrika mamlakatlarini voqealar bilan moslashtiring.", ["Jazoir", "Liviya", "Tunis", "Marokash"],
        ["Xayriddin Barbarossa korsarlari", "Ahmad Karamanli – qulo‘g‘lilar hokimiyati", "Husayniylar sulolasi", "shariflar va Mulay Ismoil", "negus hukmronligi"], 'abcd',
        "Jazoir – Xayriddin; Liviya – Karamanli; Tunis – husayniylar; Marokash – shariflar.")
t.VENN("Shimoliy Afrika", "Tropik Afrika",
       [("asosan arab xalqlari yashaydi", 1), ("XVI asrdan Usmoniylar tarkibiga kirdi", 1),
        ("asosan qora tanli xalqlar yashaydi", 2), ("urug‘-qabila institutlari saqlangan", 2),
        ("yevropaliklar mustamlakachiligi va qul savdosidan aziyat chekdi", 3)],
       "Ikkalasi ham yevropaliklar ekspansiyasiga duch keldi.")
t.MAPMATCH('mideast', ['Jazoir', 'Tripoli', 'Qohira', 'Efiopiya'],
           ["Xayriddin Barbarossa ispanlardan ozod qilgan shahar", "1510-yilda ispanlar zabt etgan Liviya shahri", "Al-Azhar masjidi joylashgan, 1517-yilda Salim I egallagan shahar", "XVI–XVII asrlarda mustaqilligini saqlab qolgan yagona davlat"],
           "1 – Jazoir; 2 – Tripoli; 3 – Qohira; 4 – Efiopiya.")
