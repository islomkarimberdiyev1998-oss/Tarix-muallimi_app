from qlib import Topic, PLACES, REG
TOPICS = {}

# 18-mavzu
t = Topic('y8u18', 8118); TOPICS['y8u18'] = t
t.B("Amir Temur o‘ziga voris va taxt valiahdi etib kimni vasiyat qildi?", "nabirasi Pirmuhammad Jahongirni", "Shohruxni", "Xalil Sultonni", "Ulug‘bekni", "Nabirasi Pirmuhammad Jahongirni.")
t.B("Pirmuhammad qaysi mulklarning hokimi edi?", "G‘azna, Kobul va Shimoliy Hind", "Xuroson", "Farg‘ona va Turkiston", "Ozarbayjon va Iroq", "G‘azna, Kobul, Shimoliy Hind.")
t.B("Amir Temur barpo etgan saltanat nechta o‘lka va viloyatni o‘z ichiga olgan?", "27 ta", "12 ta", "40 ta", "7 ta", "27 ta.")
t.B("1405-yil 18-martda Samarqandni o‘zboshimchalik bilan egallagan temuriy kim?", "Xalil Sulton", "Shohrux", "Pirmuhammad", "Sulton Husayn", "Mironshohning o‘g‘li Xalil Sulton.")
t.B("Pirmuhammad qachon suiqasd natijasida o‘ldirildi?", "1407-yil 22-fevralda", "1405-yil 18-martda", "1409-yil bahorida", "1408-yil 22-aprelda", "1407-yil 22-fevral.")
t.B("Pirmuhammadni o‘ldirgan suiqasdni kim uyushtirgan?", "vaziri Pirali Toz", "amir Xudoydot", "Xalil Sulton", "Qora Yusuf", "Vaziri Pirali Toz.")
t.B("1409-yil bahorida Xalil Sultonni Sheroz qishlog‘ida mag‘lub etib, asirga olgan kim?", "amir Xudoydot", "Shohrux", "Sulton Husayn Mirzo", "Pirmuhammad", "Turkiston va Farg‘ona hokimi amir Xudoydot.")
t.B("Mironshoh qachon va kim tomonidan o‘ldirildi?", "1408-yil 22-aprelda, Qora Yusuf tomonidan", "1407-yilda, Pirali Toz tomonidan", "1409-yilda, Xudoydot tomonidan", "1405-yilda, Xalil Sulton tomonidan", "1408-yil 22-aprel, Qora Yusuf.")
t.B("Shohrux davlatining markazi qaysi shahar edi?", "Hirot", "Samarqand", "Mashhad", "Buxoro", "Hirot.")
t.B("Shohrux Amir Temurning nechanchi o‘g‘li edi?", "to‘rtinchi", "birinchi", "ikkinchi", "uchinchi", "To‘rtinchi o‘g‘li, 1377-yilda tug‘ilgan.")
t.B("Shohrux qachon Xuroson hokimi etib tayinlangan?", "1397-yilda", "1405-yilda", "1409-yilda", "1377-yilda", "1397-yilda.")
t.B("Shohrux Xitoyga elchilarni qachon jo‘natdi?", "1419-yilda", "1422-yilda", "1441-yilda", "1447-yilda", "1419-yilda (1422-yilda qaytdi).")
t.B("1412–1430-yillarda Xitoy bilan necha marta elchilik almashuvi bo‘lgan?", "besh marta", "ikki marta", "o‘n marta", "bir marta", "Besh marta.")
t.B("1441–1444-yillarda Hindistonga elchi qilib yuborilgan tarixchi kim?", "Abdurazzoq Samarqandiy", "Hofiz Abru", "Sharafuddin Ali Yazdiy", "Shayx Nuriddin Murshidiy", "Abdurazzoq Samarqandiy.")
t.B("1444–1445-yillarda Makkaga ka’bapo‘sh kim boshchiligida jo‘natildi?", "Shayx Nuriddin Murshidiy", "Abdurazzoq Samarqandiy", "Xalil Sulton", "Pirali Toz", "Shayx Nuriddin Murshidiy.")
t.B("Shohrux qaysi yilgacha katta hududda boshqaruvni saqlab qoldi?", "1447-yilgacha", "1409-yilgacha", "1430-yilgacha", "1449-yilgacha", "1447-yilgacha.")
t.NAT("Amir Temur mamlakatni o‘g‘il va nabiralariga bo‘lib bergan edi.", "uning vafotidan keyin davlat parokandaligi kuchaydi", "davlat yanada mustahkamlandi", "barcha shahzodalar Pirmuhammadga bo‘ysundi", "davlat bir kunda birlashdi", "Parokandalik.")
t.NAT("Shohrux Xudoydot qo‘shinini yengib, Xalil Sultonni asirlikdan ozod qildi.", "Xalil Sulton Movarounnahr da’vosidan voz kechdi va Shohrux tinchlik o‘rnatdi", "Xalil Sulton Shohruxga qarshi chiqdi", "Xudoydot hokimiyatni egalladi", "Shohrux Xalil Sultonni qatl ettirdi", "Tinchlik o‘rnatildi.")
t.NAT("Shohrux hukmronligi davrida saltanat amalda ikki davlatga bo‘lindi.", "janubda poytaxti Hirot bo‘lgan Shohrux davlati, shimolda poytaxti Samarqand bo‘lgan Ulug‘bek davlati paydo bo‘ldi", "saltanat butunlay tarqab ketdi", "barcha yerlar Xalil Sultonga o‘tdi", "Samarqand Hirotga bo‘ysundi va yopildi", "Ikki markaz.")
t.NAT("Shohrux davrida diplomatik aloqalar mustahkamlandi.", "Xitoy, Hindiston, Misr va Usmoniylar bilan savdo va elchilik aloqalari kengaydi", "barcha qo‘shnilar bilan urush boshlandi", "elchilar qabul qilinmadi", "savdo to‘xtatildi", "Aloqalar kengaydi.")
t.TF("Shohrux deyarli 40 yil hukmronlik qildi.", True, "To‘g‘ri.")
t.TF("Pirmuhammad Samarqandga tezda yetib kelib, taxtni egalladi.", False, "Noto‘g‘ri: u uzoqda bo‘lib, Samarqandga tez kelolmadi; taxtni Xalil Sulton egalladi.")
t.TF4([("Shohrux Dehli sultonligi, Kalikut, Vijayanagar bilan aloqalar o‘rnatgan.", True), ("Sulton Husayn Mirzo Temurning qizidan tug‘ilgan nevarasi edi.", True),
       ("Movarounnahr boshqaruvi Ulug‘bekka topshirilgan.", True), ("Shohrux davrida Usmoniylar bilan urush davom etgan.", False)],
      "4-noto‘g‘ri: Usmoniylar bilan do‘stona munosabatlar o‘rnatilgan.")
t.MUL([("1405–1406-yillarda Xalil Sulton Shohrux va Pirmuhammad bilan to‘qnashgan.", True),
       ("Shohrux Mozandaron, Mashhad, Seyiston va Kirmonda hokimiyatini mustahkamlagan.", True),
       ("Amir Xudoydot Shohrux xizmatiga kirib, vazir bo‘lgan.", False)],
      "III noto‘g‘ri: Xudoydot mamlakatdan qochib ketgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Xalil Sulton Samarqandni egalladi", "Pirmuhammad o‘ldirildi", "Mironshoh o‘ldirildi", "Xalil Sulton Xudoydot asirligiga tushdi", "Shohrux Xitoyga elchi yubordi", "Shohrux vafot etdi"],
      "1405 → 1407 → 1408 → 1409 → 1419 → 1447.")
t.MATCH("Temuriylarni ularga oid voqealar bilan moslashtiring.", ["Pirmuhammad", "Xalil Sulton", "Mironshoh", "Shohrux"],
        ["Amir Temur vasiyat qilgan valiahd", "1405-yilda Samarqandni egallagan", "1408-yilda Qora Yusuf tomonidan o‘ldirilgan", "Hirotdan turib 40 yilga yaqin hukmronlik qilgan", "Abdurazzoq Samarqandiy"], 'abcd',
        "Pirmuhammad – valiahd; Xalil Sulton – Samarqand; Mironshoh – Qora Yusuf; Shohrux – Hirot.")
t.VENN("Shohrux davlati", "Ulug‘bek davlati",
       [("poytaxti Hirot", 1), ("Amudaryodan janubda", 1),
        ("poytaxti Samarqand", 2), ("Movarounnahr va Turkiston", 2),
        ("temuriylar hukmronligi", 3)],
       "Ikkalasida temuriylar hukmron.")
t.MAPN('iranafg', ['Hirot', 'Samarqand', 'Isfahon', 'Ray'], "Shohrux Mirzo davlatining markazi bo‘lgan shahar xaritada qaysi raqamda?",
       "Hirot.")

# 19-mavzu. Mirzo Ulug'bek
t = Topic('y8u19', 8119); TOPICS['y8u19'] = t
t.B("Mirzo Ulug‘bek qaysi yillarda yashagan?", "1394–1449-yillarda", "1377–1447-yillarda", "1336–1405-yillarda", "1438–1506-yillarda", "1394–1449.")
t.B("Shohrux 1409-yilda necha yoshli Ulug‘bekni Movarounnahr hokimi etib tayinladi?", "o‘n besh yoshli", "yigirma yoshli", "o‘n yoshli", "o‘ttiz yoshli", "O‘n besh yoshli.")
t.B("Ulug‘bek Mo‘g‘ulistonga yurishni qachon boshladi?", "1425-yilning erta bahorida", "1409-yilda", "1447-yilda", "1420-yilda", "1425-yil erta bahor.")
t.B("Mo‘g‘uliston yurishidan keltirilgan nefritdan nima yasattirildi?", "Amir Temur maqbarasi uchun qabrtosh", "taxt", "qilich", "muhr", "Amir Temur qabrtoshi.")
t.B("Ulug‘bek qoyatoshga «zafarnoma» yozdirgan joy qaysi?", "Jizzax yaqinidagi Ilono‘tdi darasi", "Ulug‘tog‘", "Issiqko‘l", "Konigil", "Ilono‘tdi darasi.")
t.B("Qo‘shin sonini bo‘rttirib ko‘rsatish uchun har bir jangchi besh yerda gulxan yoqish usuli qanday atalgan?", "arg‘ay o‘t", "savqul jaysh", "Yada", "tunkal", "«Arg‘ay o‘t».")
t.B("Shohrux qachon va qayerda vafot etdi?", "1447-yil 12-martda Rayda", "1449-yilda Samarqandda", "1405-yilda O‘trorda", "1447-yilda Hirotda", "1447-yil 12-mart, Ray viloyati.")
t.B("Shohruxdan keyin taxtni egallagan Boysunqurning o‘g‘li kim?", "Alouddavla", "Abdullatif", "Abulqosim Bobur", "Abu Said", "Alouddavla.")
t.B("1449-yil oktyabrda Ulug‘bek qaysi jangda o‘g‘li Abdullatifdan yengildi?", "Damashq qishlog‘i yaqinida", "Tarnob yaqinida", "Sheroz qishlog‘ida", "Issiqko‘l yonida", "Damashq qishlog‘i yaqinida.")
t.B("Ulug‘bekning o‘limiga yo‘l qo‘ygan Abdullatifni kim o‘ldirdi?", "Bobo Husayn bahodir", "Abulqosim Bobur", "Mironshoh Qavchin", "Alouddavla", "Bobo Husayn bahodir, 1450-yil may.")
t.B("Ulug‘bek qaysi yili Buxoroda madrasa qurdirdi?", "1417-yilda", "1420-yilda", "1433-yilda", "1428-yilda", "1417-yilda.")
t.B("Ulug‘bek G‘ijduvonda madrasani qachon qurdirdi?", "1433-yilda", "1417-yilda", "1420-yilda", "1437-yilda", "1433-yilda.")
t.B("«Zamonasining Aflotuni» deb nom olgan olim kim?", "Qozizoda Rumiy", "Ali Qushchi", "G‘iyosiddin Koshiy", "Muhammad Havofiy", "Qozizoda Rumiy.")
t.B("«O‘z davrining Ptolemeyi» nomini olgan Ulug‘bek shogirdi kim?", "Ali Qushchi", "Qozizoda Rumiy", "G‘iyosiddin Koshiy", "Iso Usturlobiy", "Ali Qushchi.")
t.B("Ulug‘bek rasadxonasi qachon bunyod etildi?", "1428–1429-yillarda", "1417-yilda", "1420-yilda", "1437-yilda", "1428–1429, Ko‘hak tepaligida.")
t.B("Rasadxona qoshidagi kutubxonada necha jild kitob bo‘lgan?", "15 000", "1 018", "683", "100", "15 000 jild.")
t.B("«Ziji jadidi Ko‘ragoniy»da nechta yulduz tartiblangan?", "1018", "1029", "683", "98", "1018 yulduz (1437).")
t.B("Ulug‘bek bir yilni qancha deb belgilagan?", "365 kun 5 soat 49 daqiqa 15 soniya", "365 kun 6 soat", "360 kun", "366 kun", "365 kun 5 soat 49 daqiqa 15 soniya.")
t.B("1473-yilda Istanbulga borib rasadxona qurgan olim kim?", "Ali Qushchi", "Qozizoda Rumiy", "Jon Grivs", "Havofiy", "Ali Qushchi.")
t.B("Ulug‘bek «Zij»ini Angliyaga olib ketgan Oksford professori kim?", "Jon Grivs", "Ioann Grinlo", "Kristofer Marlo", "Dagen Hort", "Jon Grivs (1638).")
t.B("Samarqanddagi Ulug‘bek madrasasining birinchi mudarrisi kim bo‘lgan?", "Mavlono Muhammad Havofiy", "Qozizoda Rumiy", "Ali Qushchi", "G‘iyosiddin Koshiy", "Shamsiddin Muhammad Havofiy.")
t.NAT("Ulug‘bek tamg‘a solig‘ini tikladi va yer solig‘ini kamaytirdi.", "bu boy mulkdorlarga yoqmay, ular Abdullatifni otasiga qarshi gijgijladi", "boylar Ulug‘bekni qo‘llab-quvvatladi", "savdo to‘xtadi", "Abdullatif otasiga sodiq qoldi", "Abdullatif isyoni.")
t.NAT("1448-yil bahorida Ulug‘bek va Abdullatifning 90 ming kishilik qo‘shini Tarnob yaqinida g‘alaba qozondi.", "Hirot qaytarib olindi", "Ulug‘bek asir tushdi", "Alouddavla Samarqandni egalladi", "Abdullatif halok bo‘ldi", "Hirot qaytarib olindi.")
t.NAT("Damashq qishlog‘i yaqinidagi jangdan keyin Samarqand amiri shahar darvozalarini berkitdi.", "Ulug‘bek Abdullatifga taslim bo‘lishga majbur bo‘ldi", "Ulug‘bek Hirotga qochdi", "Ulug‘bek g‘alaba qozondi", "Abdullatif asir tushdi", "Taslim bo‘ldi.")
t.NAT("Ali Qushchi Istanbulda rasadxona qurdi.", "Ulug‘bek «Zij»i Turkiyada tarqalib, Yevropaga yetib bordi", "«Zij» yo‘qolib ketdi", "Turkiyada astronomiya taqiqlandi", "Ali Qushchi Samarqandga qaytdi", "Zij Yevropaga yetdi.")
t.TF("Samarqand astronomlari dunyodagi ikkinchi globusni yasashgan.", True, "To‘g‘ri.")
t.TF("Ulug‘bek yilning uzunligini hisoblashda bir soatga xato qilgan.", False, "Noto‘g‘ri: u faqat 25 soniyaga xato qilgan.")
t.TF4([("Ulug‘bek madrasasida 1420-yil 21-sentyabrda 90 olim va talaba ishtirokida imtihon darsi o‘tdi.", True), ("Rasadxona balandligi 31 metr bo‘lgan.", True),
       ("Ulug‘bek maktabida 683 ta geografik punkt koordinatalari belgilangan.", True), ("«Risolayi Ulug‘bek»ning yagona nusxasi Samarqandda saqlanadi.", False)],
      "4-noto‘g‘ri: uning yagona nusxasi Hindistondagi Aligarx universiteti kutubxonasida.")
t.MUL([("Ulug‘bekning to‘rtinchi asari tarixga oid «Tarixi arba’ ulus».", True),
       ("Alisher Navoiy «Majolis un-nafois»da Ulug‘bek she’rlaridan namuna keltirgan.", True),
       ("Ulug‘bek Samarqandda 15 metrli quyosh soati o‘rnatgan.", False)],
      "III noto‘g‘ri: quyosh soati balandligi 50 metr bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Ulug‘bek Movarounnahr hokimi bo‘ldi", "Samarqand madrasasida imtihon darsi", "Mo‘g‘uliston yurishi", "rasadxona qurildi", "«Zij»da 1018 yulduz tartiblandi", "Ulug‘bek halok bo‘ldi"],
      "1409 → 1420 → 1425 → 1428–1429 → 1437 → 1449.")
t.MATCH("Olimlarni nomlari yoki unvonlari bilan moslashtiring.", ["Qozizoda Rumiy", "Ali Qushchi", "G‘iyosiddin Jamshid Koshiy", "Muhammad Havofiy"],
        ["«Zamonasining Aflotuni»", "«O‘z davrining Ptolemeyi»", "ulkan sekstantni o‘rnatishda yordam bergan", "Ulug‘bek madrasasining birinchi mudarrisi", "«Siyosatnoma» muallifi"], 'abcd',
        "Qozizoda – Aflotun; Ali Qushchi – Ptolemey; Koshiy – sekstant; Havofiy – mudarris.")
t.VENN("Ulug‘bek madrasasi", "Ulug‘bek rasadxonasi",
       [("1420-yilda qurib bitkazilgan", 1), ("Registon maydonida", 1),
        ("Ko‘hak tepaligida, 31 metr", 2), ("ulkan sekstant o‘rnatilgan", 2),
        ("Samarqandda Ulug‘bek tomonidan bunyod etilgan", 3)],
       "Ikkalasi Samarqandda Ulug‘bek tomonidan bunyod etilgan.")
t.MAPN('ca', ['Samarqand', 'Ko‘hna Urganch', 'Toshkent', 'Balx'], "1428–1429-yillarda Ulug‘bek rasadxonasi bunyod etilgan shahar xaritada qaysi raqamda?",
       "Samarqand.")

# 20-mavzu. Sulton Husayn Mirzo
t = Topic('y8u20', 8120); TOPICS['y8u20'] = t
t.B("Sulton Husayn Mirzo qaysi yillarda yashagan?", "1438–1506-yillarda", "1394–1449-yillarda", "1441–1501-yillarda", "1377–1447-yillarda", "1438–1506.")
t.B("Sulton Husayn Mirzo qaysi yillarda Xuroson hukmdori bo‘lgan?", "1469–1506-yillarda", "1451–1469-yillarda", "1409–1447-yillarda", "1458–1470-yillarda", "1469–1506.")
t.B("Sulton Husayn Mirzoning she’riy taxallusi qaysi?", "Husayniy", "Foniy", "Navoiy", "Bobur", "Husayniy.")
t.B("Sulton Husayn Mirzoning onasi kim?", "Feruzabegim", "Saroymulkxonim", "Bibixonim", "Xonzoda begim", "Feruzabegim.")
t.B("Bobur Sulton Husayn Mirzoni qanday ta’riflagan?", "«karim ut-tarafayn» – ikki tomonlama ulug‘", "«Sohibqiron»", "«Ko‘ragon»", "«Yildirim»", "«Karim ut-tarafayn».")
t.B("Sulton Husayn Mirzo 14 yoshida kimning saroyiga xizmatga kirgan?", "Abulqosim Boburning", "Ulug‘bekning", "Abu Saidning", "Shohruxning", "Abulqosim Boburning.")
t.B("1458-yilda Sulton Husayn 300 kishilik qo‘shin bilan qaysi viloyatni egalladi?", "Niso", "Hirot", "Balx", "Samarqand", "Niso, so‘ng Astrobod.")
t.B("1469-yilda kimning halok bo‘lishidan keyin Sulton Husayn Hirotni egalladi?", "Abu Said Mirzo", "Abulqosim Bobur", "Yodgor Muhammad", "Ulug‘bek", "Abu Said Mirzo.")
t.B("Navoiy Sulton Husaynni taxtga chiqishi bilan qaysi qasida bilan qutladi?", "«Hiloliya»", "«Xamsa»", "«Majolis un-nafois»", "«Risola»", "«Hiloliya».")
t.B("Sulton Husayn Navoiyni qanday vazifaga tayinladi?", "muhrdorlik", "vazirlik", "qozilik", "lashkarboshilik", "Muhrdorlik vazifasiga.")
t.B("1470-yil iyulida o‘z nomiga xutba o‘qitgan Shohrux avlodi kim?", "Yodgor Muhammad Mirzo", "Mo‘min Mirzo", "Badiuzzamon", "Abulqosim Bobur", "Yodgor Muhammad Mirzo.")
t.B("Mast holatda qatl farmoniga muhr bostirilgan, Badiuzzamonning o‘g‘li kim?", "Mo‘min Mirzo", "Yodgor Mirzo", "Abdullatif", "Muzaffar Mirzo", "Mo‘min Mirzo.")
t.B("Sulton Husayn Mirzo qachon vafot etdi?", "1506-yil bahorida", "1469-yilda", "1507-yilda", "1501-yilda", "1506-yil bahori, yurak xastaligidan.")
t.B("Hirotni shayboniylar qachon zabt etdi?", "1507-yilda", "1506-yilda", "1469-yilda", "1510-yilda", "1507-yilda.")
t.B("Sulton Husayn Mirzoning turk elchisini muhofaza qilish haqidagi farmoni qayerda saqlanadi?", "Istanbuldagi To‘pqopi muzeyi kutubxonasida", "Luvr muzeyida", "Ermitajda", "Hirot muzeyida", "To‘pqopi muzeyi kutubxonasida.")
t.B("Farmon qaysi yilda chiqarilgan?", "1474-yilda", "1469-yilda", "1506-yilda", "1480-yilda", "879-hijriy, 1474-milodiy yil.")
t.B("Sulton Husaynning Navoiyga bag‘ishlangan «Risola» asarini 1945-yilda kim topgan?", "turk olimi Ismoil Hikmat", "Jon Grivs", "Dagen Hort", "Abulhay Habibiy", "Ismoil Hikmat.")
t.B("Sulton Husayn Mirzo farmonlarini qanday ibora bilan boshlagan?", "«Abul G‘oziy Sulton Husayn so‘zimiz»", "«Amir Temur Ko‘ragon so‘zimiz»", "«Bismillah»", "«Farmoni oliy»", "«Abul G‘oziy Sulton Husayn so‘zimiz».")
t.NAT("Marvda Sulton Husaynga qarshi fitna uyushtirilib, shahar darvozalari berkitildi.", "u qishni Marv bilan Xiva oralig‘idagi biyobonda o‘tkazdi", "u Marvni darhol egalladi", "u Samarqandga ketdi", "u taslim bo‘ldi", "Biyobonda qishladi.")
t.NAT("Hukmronligining so‘nggi yillarida Sulton Husayn mayxo‘rlikka ruju qo‘ydi va saroyda fisq-fasod kuchaydi.", "Mo‘min Mirzo qatl etilib, mamlakatda parokandalik yuzaga keldi va bu Shayboniyxonga qulay imkon bo‘ldi", "davlat yanada kuchaydi", "Badiuzzamon otasiga sodiq qoldi", "Shayboniyxon Husaynga yordam berdi", "Parokandalik.")
t.NAT("Yodgor Muhammad Mirzo Sulton Husayn yo‘qligida xutba o‘qitib oldi.", "Navoiyning tadbirkorligi bilan Yodgor Mirzo qo‘lga olindi", "Yodgor Mirzo Hirotda hukmron bo‘ldi", "Navoiy Yodgor Mirzo tomoniga o‘tdi", "Sulton Husayn taxtdan voz kechdi", "Yodgor Mirzo qo‘lga olindi.")
t.NAT("Sulton Husayn Mirzo davrida madaniy-ma’rifiy va obodonchilik ishlariga alohida e’tibor berildi.", "Hirot Sharqning fan, madaniyat va hunarmandchilik markaziga aylandi", "Hirot tashlab ketildi", "madrasalar yopildi", "olimlar Hirotdan qochdi", "Hirot – madaniyat markazi.")
t.TF("Sulton Husayn Mirzoning shajarasi ikki tomondan Amir Temurga borib taqaladi.", True, "To‘g‘ri.")
t.TF("Sulton Husayn Mirzo fors tilida yozishni rag‘batlantirib, turkiy tilni cheklagan.", False, "Noto‘g‘ri: u turkiy tilda yozishni rag‘batlantirgan.")
t.TF4([("Navoiy «Majolis un-nafois»ning 8-majlisini Sulton Husayn ijodiga bag‘ishlagan.", True), ("Sulton Husaynning 14 o‘g‘il va 11 qizi bo‘lgan.", True),
       ("1463–1464-yillarda u Urganch, Xiva, Hazorasp, Tirsakni qo‘lga kiritgan.", True), ("Sulton Husayn Mirzo Samarqandda dafn etilgan.", False)],
      "4-noto‘g‘ri: u Hirotda o‘zi qurdirgan madrasa ichidagi maqbaraga dafn etilgan.")
t.MUL([("Sulton Husaynning 202 ta g‘azali ma’lum.", True),
       ("Uning g‘azallarining barchasi ramal bahrida yozilgan.", True),
       ("Sulton Husayn Mirzo Usmoniylar bilan dushmanlik siyosatini yuritgan.", False)],
      "III noto‘g‘ri: u Rum (Usmonli turk) mamlakati bilan yaqin, birodarona aloqa o‘rnatgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Sulton Husayn tug‘ildi", "Abulqosim Boburning Samarqandga yurishi", "Niso va Astrobodning egallanishi", "Hirotning egallanishi", "turk elchisi haqidagi farmon", "Sulton Husaynning vafoti"],
      "1438 → 1454 → 1458 → 1469 → 1474 → 1506.")
t.MATCH("Shaxslarni Sulton Husayn hayotidagi o‘rni bilan moslashtiring.", ["Feruzabegim", "Alisher Navoiy", "Mo‘min Mirzo", "Yodgor Muhammad Mirzo"],
        ["onasi, uni qamoqdan qutqargan", "do‘sti, muhrdor", "sevimli nabirasi, nohaq qatl etilgan", "1470-yilda o‘z nomiga xutba o‘qitgan raqib", "Shayboniyxon"], 'abcd',
        "Feruzabegim – ona; Navoiy – muhrdor; Mo‘min – nabira; Yodgor – raqib.")
t.VENN("Mirzo Ulug‘bek", "Sulton Husayn Mirzo",
       [("Samarqandda rasadxona qurdirgan", 1), ("«Ziji jadidi Ko‘ragoniy» muallifi", 1),
        ("Hirotda hukmronlik qilgan", 2), ("«Husayniy» taxallusi bilan she’rlar yozgan", 2),
        ("temuriy hukmdor, ilm va madaniyat homiysi", 3)],
       "Ikkalasi temuriy hukmdor, ilm-madaniyat homiysi.")
t.MAPN('iranafg', ['Niso', 'Hirot', 'Kobul', 'Isfahon'], "1458-yilda Sulton Husayn 300 kishilik qo‘shin bilan egallagan viloyat markazi xaritada qaysi raqamda?",
       "Niso.")

# 21-mavzu. Iqtisodiy munosabatlar
t = Topic('y8u21', 8121); TOPICS['y8u21'] = t
t.B("Amir Temur davrida yerdan olinadigan soliqning asosiy turi qaysi?", "xiroj", "tamg‘a", "fulus", "avorizot", "Xiroj.")
t.B("Savdo boji – savdogarlardan olinadigan soliq qanday atalgan?", "tamg‘a", "xiroj", "sari shumor", "avorizot", "Tamg‘a.")
t.B("Misdan yasalgan mayda chaqa pul qanday atalgan?", "fulus", "tanga", "miri", "dinor", "Fulus.")
t.B("Koriz, buloq va daryo suvi bilan sug‘oriladigan yerlardan hosilning qancha qismi xazinaga olingan?", "uchdan bir", "yarmi", "to‘rtdan bir", "o‘ndan bir", "Ikki hissasi egasiga, bir hissasi xazinaga.")
t.B("Mag‘lub etilgan aholidan olingan soliq qanday atalgan?", "sari shumor (jizya)", "tamg‘a", "xiroj", "kalon", "Sari shumor.")
t.B("Harbiy safarbarlik paytida yig‘ilgan favqulodda soliq qanday atalgan?", "avorizot", "xiroj", "tamg‘a", "ushr", "Avorizot.")
t.B("Amir Temur davrida 6 grammli tanganing to‘rtdan bir qismi – 1,5 grammli kumush tanga qanday atalgan?", "miri", "fulus", "dinor", "kepaki", "Miri (Temurning «Amir» unvonidan).")
t.B("Amir Temur tangalaridagi gerb nimadan iborat bo‘lgan?", "uchta kichik halqadan", "sherdan", "quyoshdan", "burgutdan", "Uchta kichik halqa.")
t.B("Ulug‘bek qachon fulusiy pullar islohotini o‘tkazdi?", "1428-yilda", "1417-yilda", "1437-yilda", "1449-yilda", "1428-yilda.")
t.B("Ulug‘bek zarb ettirgan yangi fuluslar xalq orasida qanday nom oldi?", "«fulusi adliya» – adolatli chaqa", "«miri»", "«kepaki»", "«sultoniy»", "«Fulusi adliya».")
t.B("Isfahon qamalida Saroymulkxonim maslahati bilan muvaqqat pul sifatida nimadan foydalanildi?", "suyakdan", "teridan", "qog‘ozdan", "yog‘ochdan", "Muhr bosilgan suyaklardan.")
t.B("Davlat yerlari qanday atalgan?", "mulki devoniy", "mulki vaqf", "mulk", "jamoa yerlari", "Mulki devoniy.")
t.B("Davlat yerlarini xizmat evaziga in’om qilish shakli qanday atalgan?", "suyurg‘ol", "iqto", "tarxon", "vaqf", "Suyurg‘ol.")
t.B("Barcha soliq va majburiyatlardan ozod qiluvchi yorliq qanday atalgan?", "tarxonlik yorlig‘i", "suyurg‘ol yorlig‘i", "tunkal", "farmon", "Tarxonlik yorlig‘i.")
t.B("Shohrux davrida Farg‘ona kimning suyurg‘oli edi?", "Mirzo Ahmad", "Shoh Malik", "Boysung‘ur", "Mirzo Qaydu", "Mirzo Ahmad.")
t.B("1401-yilda Baylakonda Araks daryosidan chiqarilgan kanal qanday nomlangan?", "Barlos kanali", "Angor kanali", "Eski Anhor", "Sultonband", "Barlos kanali.")
t.B("Navoiy tashabbusi bilan Tus viloyatida qurilgan suv ombori qaysi?", "Turuqband", "Sultonband", "Bandi amir", "Angor", "Turuqband.")
t.B("Ulug‘bek Buxoroning qaysi dashtiga suv chiqardi?", "Somonjuq", "Qarshi", "Mirzacho‘l", "Dashti Qipchoq", "Somonjuq dashti.")
t.NAT("Amir Temur raiyatni xonavayron qilish xazinaning kambag‘allashishiga olib kelishini uqtirdi.", "soliq yig‘ishda raiyatni og‘ir ahvolga solmaslik buyurildi", "soliqlar ikki barobar oshirildi", "raiyat soliqdan butunlay ozod qilindi", "xazina tarqatib yuborildi", "Raiyatni ayash.")
t.NAT("Ulug‘bek yengil vaznli chaqalarni man etib, bir xil vazndagi fuluslar zarb ettirdi.", "ichki chakana savdo uchun keng yo‘l ochildi", "savdo to‘xtadi", "pul qadrsizlandi", "zarbxonalar yopildi", "Ichki savdo rivoji.")
t.NAT("Suyurg‘ol egasi markaziy hukumatga bo‘ysunmasa,", "u suyurg‘ol huquqidan mahrum bo‘lib, viloyat boshqa shaxsga berilgan", "u mukofotlangan", "u mustaqil podsho bo‘lgan", "uning yerlari kengaytirilgan", "Huquqdan mahrum bo‘lgan.")
t.NAT("Sultonband tiklandi.", "Marv shahri va vodiysi suv bilan ta’minlandi", "Marv suv ostida qoldi", "Murg‘ob daryosi qurib qoldi", "Marv tashlab ketildi", "Marv suv bilan ta’minlandi.")
t.TF("Hosil to‘la pishib yetilmasidan soliq to‘plash qat’iyan man qilingan.", True, "To‘g‘ri.")
t.TF("Barlos kanalida kemalar qatnay olmagan.", False, "Noto‘g‘ri: uzunligi 60–70 km bo‘lgan bu kanalda kemalar qatnay olgan.")
t.TF4([("Soliqlar saraton, sumbula-mezon va qavs oylarida to‘plangan.", True), ("Ulug‘bek tamg‘a solig‘ini birmuncha oshirgan.", True),
       ("Shohrux va Ulug‘bek davrida Angor kanali qayta tiklangan.", True), ("Temurgacha xazina dargoh va vazirlik tamoyillari bilan idora qilingan.", False)],
      "4-noto‘g‘ri: Temurgacha faqat dargoh tamoyiliga asoslangan, Temur ikkalasini qo‘shgan.")
t.MUL([("Dehqonchilik yerlarining eng katta qismi davlat mulki hisoblangan.", True),
       ("Tarxon yorlig‘i olgan mulkdor ismiga «tarxon» so‘zi qo‘shilgan.", True),
       ("Ulug‘bek fuluslarni faqat Samarqandda zarb ettirgan.", False)],
      "III noto‘g‘ri: Buxoro, Samarqand, Qarshi, Termiz, Toshkent, Shohruxiya, Andijonda zarb ettirgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Barlos kanalining qazilishi", "Ulug‘bekning fulus islohoti", "Turuqband suv omborining qurilishi (Navoiy davri)"],
      "1401 → 1428 → XV asr 2-yarmi.")
t.MATCH("Soliq va to‘lovlarni ma’nosi bilan moslashtiring.", ["xiroj", "tamg‘a", "avorizot", "sari shumor"],
        ["yerdan olinadigan asosiy soliq", "savdo boji", "favqulodda harbiy soliq", "mag‘lub aholidan olinadigan jizya", "ijara haqi"], 'abcd',
        "Xiroj – yer; tamg‘a – savdo; avorizot – favqulodda; sari shumor – jizya.")
t.VENN("Suyurg‘ol", "Tarxonlik",
       [("davlat yerlarini xizmat evaziga in’om qilish", 1), ("egasiga amaldor tayinlash va soliq yig‘ish huquqi", 1),
        ("barcha soliq va majburiyatlardan ozod qilish", 2), ("ismga «tarxon» so‘zi qo‘shilgan", 2),
        ("oliy hukmdor tomonidan yorliq bilan berilgan", 3)],
       "Ikkalasi hukmdor yorlig‘i bilan berilgan.")
t.MAPN('iranafg', ['Marv', 'Isfahon', 'Kobul', 'Samarqand'], "Mo‘g‘ullar buzgan Sultonband to‘g‘oni tiklanib, suv bilan ta’minlangan shahar xaritada qaysi raqamda?",
       "Marv.")
