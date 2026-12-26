from qlib import Topic, PLACES, REG
TOPICS = {}

# 6-mavzu. Chig'atoy ulusi
t = Topic('y8u6', 8106); TOPICS['y8u6'] = t
t.B("Chig‘atoy ulusining dastlabki poytaxti qaysi shahar bo‘lgan?", "Olmaliq", "Qarshi", "Samarqand", "Buxoro", "Olmaliq (1224–1266).")
t.B("Kebekxon davrida (1318–1326) Chig‘atoy ulusining poytaxti qaysi shahar edi?", "Qarshi", "Olmaliq", "Balx", "Termiz", "Qarshi.")
t.B("Mo‘g‘ullar buzgan Marvni suv bilan ta’minlovchi inshoot qaysi?", "Sultonband", "Bandi amir", "Qo‘rg‘oshin nova", "Darg‘om", "Sultonband.")
t.B("Chingizxon katta o‘g‘liga qachon Selenga daryosidan Irtishgacha bo‘lgan yerlarni bergan?", "1207-yilda", "1225-yilda", "1219-yilda", "1242-yilda", "1207-yilda.")
t.B("Movarounnahr va Yettisuv Chingizxonning qaysi o‘g‘liga ulus qilib berildi?", "Chig‘atoyga", "Jo‘chiga", "O‘qtoyga", "Tuluga", "Ikkinchi o‘g‘li Chig‘atoyga.")
t.B("Eron va Xuroson Chingizxonning qaysi o‘g‘liga berildi?", "Tuluga", "Jo‘chiga", "O‘qtoyga", "Chig‘atoyga", "Tuluga.")
t.B("Chingizxon o‘z valiahdi – oliy hukmdor etib kimni belgilagan?", "O‘qtoyni", "Jo‘chini", "Chig‘atoyni", "Tuluni", "Uchinchi o‘g‘li O‘qtoyni.")
t.B("Zamondoshlari Chig‘atoyni qanday ta’riflagan?", "«Yasoq qo‘riqchisi» (yasovul)", "«Islom himoyachisi»", "«Ulug‘ xon»", "«Sulton al-A’zam»", "«Yasoq qo‘riqchisi».")
t.B("Chig‘atoy qachon vafot etdi?", "1242-yilda", "1225-yilda", "1246-yilda", "1264-yilda", "1242-yilda.")
t.B("1238-yildan Movarounnahr noibi bo‘lgan Mahmud Yalavochning o‘g‘li kim?", "Mas’udbek", "Qora-Hulagu", "Yasu Munke", "Olg‘u", "Mas’udbek (1238–1289).")
t.B("1238-yilda Buxoroda qanday qo‘zg‘olon ko‘tarildi?", "Mahmud Torobiy qo‘zg‘oloni", "Muqanna qo‘zg‘oloni", "Rofe ibn Lays qo‘zg‘oloni", "Sarbadorlar qo‘zg‘oloni", "Mahmud Torobiy qo‘zg‘oloni.")
t.B("Mas’udbek Buxoroda qaysi madrasani bino qildi?", "Mas’udiya madrasasi", "Farjak madrasasi", "Nizomiya madrasasi", "Ulug‘bek madrasasi", "Mas’udiya (1000 ga yaqin talaba).")
t.B("Mas’udbek qaysi yili pul islohoti o‘tkazdi?", "1271-yilda", "1238-yilda", "1321-yilda", "1289-yilda", "1271-yilda.")
t.B("Chig‘atoy ulusining ilk musulmon hukmdori kim?", "Muborakshoh", "Tarmashirin", "Kebekxon", "Olg‘uxon", "Muborakshoh.")
t.B("Chig‘atoy ulusi xonligining haqiqiy asoschisi kim?", "Olg‘uxon", "Chig‘atoy", "Baroqxon", "Qora-Hulagu", "Olg‘uxon.")
t.B("Kebekxon zarb etgan tangalar xalq orasida qanday nom oldi?", "kepaki", "dirham", "fals", "dinor", "«Kepaki».")
t.B("Kebekxon pul islohotiga ko‘ra 1 dinor necha dirhamga teng edi?", "6", "10", "4", "12", "6 dirhamga.")
t.B("Movarounnahrdagi 10 minglik harbiy-ma’muriy birlik qanday atalgan?", "tuman", "o‘rchin", "ulus", "yurt", "Tuman (Sharqiy Turkistonda – o‘rchin).")
t.B("Islomni Chig‘atoy ulusining rasmiy diniga aylantirgan xon kim?", "Tarmashirin", "Kebekxon", "Muborakshoh", "Buzan", "Tarmashirin (Alouddin).")
t.B("Tarmashirinxonni ag‘darib, hokimiyatga kelgan jiyani kim?", "Buzan", "Qozonxon", "Ali Sulton", "Esan Buqa", "Buzan ibn Duva Temur.")
t.B("1343-yilda Chig‘atoy ulusi taxtiga kim o‘tirdi?", "Qozonxon", "Buzan", "Ali Sulton", "Tarmashirin", "Qozonxon.")
t.B("Termiz qanday nom bilan yuritila boshladi?", "«Madinat ar-rijol» (Mardlar shahri)", "«Qubbatul islom»", "«Madina at-tujjor»", "«Shahri sabz»", "«Madinat ar-rijol».")
t.NAT("Mo‘g‘ullar suv inshootlarini buzib tashladi.", "Balx va uning atroflari olti oy suv ofatini boshdan kechirdi", "dehqonchilik gullab-yashnadi", "shaharlar kengaydi", "suv yetishmovchiligi yo‘qoldi", "Olti oylik suv ofati.")
t.NAT("Mahmud Yalavoch Torobiy qo‘zg‘olonini bostirishda sustkashlik qildi deb hisoblandi.", "u Movarounnahr noibligidan chetlatildi va Shimoliy Xitoyga yuborildi", "u xon etib tayinlandi", "u qatl etildi", "u Buxoroni boshqarishda qoldi", "Chetlatildi.")
t.NAT("Mas’udbek 1271-yilda 16 ta shahar va viloyatda bir xil vaznli sof kumush tangalar zarb ettirdi.", "tovar-pul munosabatlari va savdo jonlandi", "savdo to‘xtadi", "kumush tangalar taqiqlandi", "shaharlar bo‘shab qoldi", "Savdo jonlandi.")
t.NAT("Muborakshoh islomni qabul qilgani mo‘g‘ul amaldorlari noroziligiga sabab bo‘ldi.", "norozilar Baroqxon atrofida birlashib, Xo‘jand yonidagi jangda Muborakshohni ag‘dardi", "Muborakshoh butun ulusni birlashtirdi", "Baroqxon islomni qabul qildi", "Xubilayxon Muborakshohni qo‘llab-quvvatladi", "Muborakshoh ag‘darildi.")
t.NAT("Tarmashirin ko‘chmanchi amirlarni dehqonchilik bilan shug‘ullanishga majbur qildi.", "ulusning sharqiy qismida unga qarshi isyon ko‘tarilib, u qatl etildi", "amirlar uni qo‘llab-quvvatladi", "u Xitoyni egalladi", "ulus birlashdi", "Isyon va qatl.")
t.NAT("1339-yilgi vabo karvonlar orqali Yevropaga yoyildi.", "«Qora o‘lim» natijasida Yevropa aholisining 30–40 foizi nobud bo‘ldi", "vabo Yevropaga yetib bormadi", "Yevropada hech kim kasallanmadi", "vabo Xitoyda boshlandi", "Qora o‘lim.")
t.TF("Kebekxon chig‘atoy xonlari orasida birinchi bo‘lib qarorgohini Movarounnahrga ko‘chirgan.", True, "To‘g‘ri.")
t.TF("Chig‘atoy O‘qtoyning Hirotni qayta qurish farmonini qo‘llab-quvvatlagan.", False, "Noto‘g‘ri: u buni otasining nizomiga zid deb, qattiq qarshilik ko‘rsatgan.")
t.TF4([("Rus «kopeyka»si «kepaki» nomining buzilgan shakli.", True), ("Ibn Battuta Kebekxonning ona tili turkiy bo‘lganini qayd etgan.", True),
       ("Chig‘atoy ulusining maydoni 1310-yilda 3 500 000 km² edi.", True), ("Muborakshoh islomni Samarqandda qabul qilganini e’lon qilgan.", False)],
      "4-noto‘g‘ri: u Toshkent vohasidagi Ohangaronda e’lon qilgan.")
t.MUL([("Mo‘g‘ullar Movarounnahrga ko‘chganlarni «qoraunas» deb atagan.", True),
       ("Movarounnahr mo‘g‘ullari Yettisuv va Sharqiy Turkiston mo‘g‘ullarini «jete» deb atagan.", True),
       ("Chingizxon yasosi bir dinni boshqalardan ustun qo‘yishni talab qilgan.", False)],
      "III noto‘g‘ri: yasoda dinlarga birdek munosabatda bo‘lish uqtirilgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Chingizxon o‘g‘illariga uluslarni bo‘lib berdi", "Chig‘atoy vafot etdi", "Olg‘u ulus xoni etib tayinlandi", "Mas’udbek pul islohoti", "Kebekxon taxtga o‘tirdi", "Qozonxon taxtga o‘tirdi"],
      "1225 → 1242 → 1260 → 1271 → 1318 → 1343.")
t.MATCH("Chig‘atoy xonlarini faoliyati bilan moslashtiring.", ["Olg‘uxon", "Muborakshoh", "Kebekxon", "Tarmashirin"],
        ["xonlikning haqiqiy asoschisi", "ilk musulmon xon", "«kepaki» tangalari va tuman islohoti", "islomni rasmiy dinga aylantirgan", "1343-yilda taxtga o‘tirgan"], 'abcd',
        "Olg‘u – asoschi; Muborakshoh – ilk musulmon; Kebek – islohotlar; Tarmashirin – rasmiy din.")
t.VENN("Mahmud Yalavoch", "Mas’udbek",
       [("1238-yilgacha Movarounnahr noibi", 1), ("Pekin gubernatori bo‘lgan", 1),
        ("Buxoroda Mas’udiya madrasasini qurgan", 2), ("1271-yilda pul islohoti o‘tkazgan", 2),
        ("Movarounnahr boshqaruvida katta nufuzga ega bo‘lgan", 3)],
       "Ikkalasi Movarounnahr boshqaruvida katta nufuzga ega bo‘lgan.")
t.MAPN('ca', ['Qarshi', 'Toshkent', 'Balx', 'Ko‘hna Urganch'], "Kebekxon saroy qurdirgan, nomi turkiy «saroy» so‘zidan olingan shahar xaritada qaysi raqamda?",
       "Qarshi.")

# 7-mavzu
t = Topic('y8u7', 8107); TOPICS['y8u7'] = t
t.B("Mo‘g‘ullar saltanatining poytaxti va ulug‘ xon qarorgohi qaysi shahar edi?", "Qoraqurum", "Olmaliq", "Pekin", "Saroy", "Qoraqurum.")
t.B("Qozonxonga qarshi isyonga kim boshchilik qildi?", "amir Qazag‘on", "Hoji Barlos", "Tug‘luq Temur", "Abdulloh", "Amir Qazag‘on.")
t.B("1345-yil kuzida amir Qazag‘on qayerda qo‘shin to‘pladi?", "Amudaryo qirg‘og‘idagi Soli Saroyda", "Qarshida", "Samarqandda", "Olmaliqda", "Soli Saroy hududida.")
t.B("Qozonxon vafotidan keyin davlat boshidagi amir qanday atalgan?", "«ulus amiri»", "«ulug‘ xon»", "«xoqon»", "«dorug‘a»", "«Ulus amiri».")
t.B("Amir Qazag‘on «soxta xon» qilib birinchi bo‘lib kimni taxtga ko‘targan?", "Donishmandchaxonni", "Bayonqulini", "Tug‘luq Temurni", "Qozonxonni", "O‘qtoy naslidan Donishmandchaxonni.")
t.B("Donishmandchadan keyin Qazag‘on taxtga Chig‘atoy naslidan kimni o‘tqazdi?", "Bayonqulini", "Abdullohni", "Buzanni", "Qozonxonni", "Bayonqulini.")
t.B("Amirzoda Abdullohni taxtdan ag‘dargan amir kim?", "Hoji Barlos", "Qazag‘on", "Tug‘luq Temur", "Husayn", "Barlos urug‘idan Hoji Barlos.")
t.B("1348-yilda Chig‘atoy ulusining sharqiy qismida kim hukmdor bo‘ldi?", "Tug‘luq Temur", "Qozonxon", "Abdulloh", "Bayonquli", "Tug‘luq Temur.")
t.B("Soliq va hashar ishlarini tartibga solish haqida yorliq chiqargan ulug‘ xoqon kim?", "Munke", "O‘qtoy", "Guyuk", "Xubilay", "Munke.")
t.B("Hunarmand va savdogarlar qaysi soliqni to‘lagan?", "tamg‘a", "qopchur", "kalon", "shulen", "Tamg‘a.")
t.B("Dehqonlar qaysi soliqni to‘lagan?", "kalon", "tamg‘a", "qopchur", "shulen", "Kalon.")
t.B("Ko‘chmanchilar mahsulot tarzida to‘laydigan soliq qanday atalgan?", "shulen", "kalon", "tamg‘a", "jiz’ya", "Shulen.")
t.B("Chig‘atoy ulusidagi soliq tizimini kim ishlab chiqqan?", "Mahmud Yalavoch", "Mas’udbek", "Kebekxon", "Qazag‘on", "Mahmud Yalavoch.")
t.B("Yo‘lovchilar otlarini almashtiradigan pochta bekati qanday atalgan?", "yom", "rabot", "karvonsaroy", "tim", "Yom.")
t.B("Munkaxonning onasi Buxoroda qaysi madrasani barpo etgan?", "«Xoniya»", "«Mas’udiya»", "«Nizomiya»", "«Farjak»", "«Xoniya» madrasasi.")
t.B("«Xoniya» madrasasiga mudarris etib kim tayinlangan?", "Sayfiddin Boxarziy", "Xoja Ali Romitaniy", "Bahouddin Naqshband", "Najmiddin Kubro", "Sayfiddin Boxarziy.")
t.B("Mo‘g‘ullar uchun Chingizxon qaysi yozuvni qabul qildi?", "uyg‘ur yozuvi", "arab yozuvi", "xitoy yozuvi", "sug‘d yozuvi", "Uyg‘ur yozuvi.")
t.B("Chig‘atoy ulusida farmon va zafarnomalarni yozuvchi uyg‘ur xattotlari qanday atalgan?", "baxshi", "munshiy", "mirzo", "dorug‘a", "Baxshi.")
t.B("Madrasada o‘qish o‘rtacha necha yil davom etgan?", "7–12 yil", "2–3 yil", "15–20 yil", "1 yil", "7–12 yil.")
t.NAT("Qashqadaryoda qish qattiq kelib, Qozonxon qo‘shinidagi otlarga qirg‘in keldi.", "amir Qazag‘on ikkinchi jangda Qozonxonni mag‘lub etdi", "Qozonxon g‘alaba qozondi", "Qazag‘on taslim bo‘ldi", "ulus birlashdi", "Qazag‘on g‘alabasi.")
t.NAT("Amir Qazag‘on Chig‘atoy xonlarini nomigagina taxtga ko‘tarish an’anasini joriy etdi.", "o‘zbek davlatchiligi tarixiga «qo‘g‘irchoq xon», «soxta xon» tushunchalari kirdi", "xonlar real hokimiyatni qo‘lga oldi", "amirlar hokimiyatdan chetlatildi", "Chingiziylar butunlay unutildi", "Soxta xon tushunchasi.")
t.NAT("Abdullohning adolatsiz va qattiqqo‘l siyosati amirlar isyoniga sabab bo‘ldi.", "Hoji Barlos boshchiligidagi amirlar uni taxtdan ag‘dardi va boshboshdoqlik avj oldi", "Abdulloh butun ulusni birlashtirdi", "amirlar Abdullohga sodiq qoldi", "Tug‘luq Temur Abdullohga yordam berdi", "Ag‘darilish va boshboshdoqlik.")
t.NAT("1348-yilda sharqiy qismda Tug‘luq Temur hukmdor bo‘ldi.", "Chig‘atoy ulusi rasman ikkiga bo‘linib ketdi", "ulus birlashdi", "g‘arbiy qism yo‘q bo‘ldi", "Qoraqurum poytaxtga aylandi", "Ulus ikkiga bo‘lindi.")
t.TF("Mo‘g‘ul hukmdorlari islomni qabul qilgach, uyg‘ur yozuvi o‘rnini arab yozuvi egallagan.", True, "To‘g‘ri.")
t.TF("Boshlang‘ich maktablarda qizlarga imom-xatiblar dars bergan.", False, "Noto‘g‘ri: qizlarga otinlar dars bergan.")
t.TF4([("Xoja Ali Romitaniy naqshbandiya silsilasida 12-maqomda zikr qilinadi.", True), ("Har bir madrasada 60–100 ga yaqin talaba ta’lim olgan.", True),
       ("Samarqanddagi Tamg‘achxon madrasasida o‘zlashtirishga qarab oylik maosh belgilangan.", True), ("Madrasa talabalari faqat 10–15 yoshli bolalar bo‘lgan.", False)],
      "4-noto‘g‘ri: talabalar yoshi 10 dan 40 gacha bo‘lgan.")
t.MUL([("«Maktab» so‘zi arabcha «kataba» – yozmoq fe’lidan kelib chiqqan.", True),
       ("Vaqf xonaqohlari kambag‘allarni ijtimoiy himoyalovchi manzil bo‘lgan.", True),
       ("Chig‘atoy ulusida faqat arab tili nufuzga ega bo‘lgan.", False)],
      "III noto‘g‘ri: uyg‘ur tili ham alohida nufuzga ega bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Qozonxon taxtga o‘tirdi", "amir Qazag‘on Soli Saroyda qo‘shin to‘pladi", "Tug‘luq Temur sharqiy qismda hukmdor bo‘ldi"],
      "1343 → 1345 → 1348.")
t.MATCH("Soliqlarni to‘lovchilari bilan moslashtiring.", ["tamg‘a", "qopchur", "kalon", "shulen"],
        ["hunarmand va savdogarlar", "chorvadorlar", "dehqonlar", "ko‘chmanchilar (mahsulot tarzida)", "ruhoniylar"], 'abcd',
        "Tamg‘a – hunarmand, savdogar; qopchur – chorvador; kalon – dehqon; shulen – ko‘chmanchi.")
t.VENN("Chig‘atoy ulusining g‘arbiy qismi", "Chig‘atoy ulusining sharqiy qismi",
       [("amir Qazag‘on hukmronligi", 1), ("Movarounnahr", 1),
        ("1348-yildan Tug‘luq Temur hukmdor", 2), ("Yettisuv va Sharqiy Turkiston", 2),
        ("xonlar real hokimiyatga ega bo‘lmay, amirlarga qaram bo‘lgan", 3)],
       "Ikkala qismda ham xonlar amirlarga qaram bo‘lgan.")
t.MAPN('ca', ['Buxoro', 'Ko‘hna Urganch', 'Termiz', 'Toshkent'], "XIII asrda «Xoniya» va «Mas’udiya» madrasalari bunyod etilgan shahar xaritada qaysi raqamda?",
       "Buxoro.")

# 8-mavzu. Ilm-fan
t = Topic('y8u8', 8108); TOPICS['y8u8'] = t
t.B("Jaloliddin Rumiy qaysi yillarda yashagan?", "1207–1272-yillarda", "1219–1293-yillarda", "1253–1325-yillarda", "1247–1326-yillarda", "1207–1272.")
t.B("Jaloliddin Rumiy asli qaysi shahardan bo‘lgan?", "Balx", "Konya", "Sheroz", "Dehli", "Balx.")
t.B("Rumiy nisbasini nima uchun olgan?", "umrining katta qismi Rum (Turkiya)da o‘tgani uchun", "Rimda tug‘ilgani uchun", "Rim tilini bilgani uchun", "otasining laqabi edi", "Rum davlatida yashagani uchun.")
t.B("Rumiyning 36 ming baytdan iborat dostoni qaysi?", "«Masnaviyi ma’naviy»", "«Guliston»", "«Xamsa»", "«Qisasi Rabg‘uziy»", "«Masnaviyi ma’naviy».")
t.B("«Guliston» va «Bo‘ston» asarlari muallifi kim?", "Sa’diy Sheroziy", "Jaloliddin Rumiy", "Amir Xusrav Dehlaviy", "Pahlavon Mahmud", "Sa’diy Sheroziy.")
t.B("Sa’diy Sharq mamlakatlari bo‘ylab necha yil sayohat qilgan?", "20 yil", "5 yil", "40 yil", "3 yil", "20 yillik sayohat.")
t.B("Amir Xusrav Dehlaviyning ota-bobolari asli qayerlik edi?", "Kesh (Shahrisabz)", "Balx", "Sheroz", "Xiva", "Kesh (Shahrisabz).")
t.B("Amir Xusrav Dehlaviyning mashhur dostonlar to‘plami qaysi?", "«Xamsa»", "«Masnaviyi ma’naviy»", "«Bo‘ston»", "«Haqiqatlar xazinasi»", "«Xamsa».")
t.B("Pahlavon Mahmud qaysi yillarda yashagan?", "1247–1326-yillarda", "1207–1272-yillarda", "1318–1389-yillarda", "1219–1293-yillarda", "1247–1326.")
t.B("Pahlavon Mahmud qanday nom olgan?", "«Puryovaliy» – pahlavonlar boshlig‘i", "«Balogardon»", "«Xo‘jayi Buzruk»", "«Hujjatul islom»", "«Puryovaliy».")
t.B("Pahlavon Mahmud qanday hunar bilan shug‘ullangan?", "po‘stindo‘zlik va telpakdo‘zlik", "zargarlik", "temirchilik", "kulolchilik", "Po‘stindo‘z va telpakdo‘z.")
t.B("Nosiriddin Rabg‘uziyning bizgacha yetib kelgan asari qaysi?", "«Qisasi Rabg‘uziy»", "«Haqiqatlar xazinasi»", "«Xamsa»", "«Guliston»", "«Qisasi Rabg‘uziy» («Qisasul anbiyo»).")
t.B("«Qisasi Rabg‘uziy» qachon yozilgan?", "1309-yilda", "1271-yilda", "1343-yilda", "1225-yilda", "1309-yilda.")
t.B("«Qisasi Rabg‘uziy» necha qismdan iborat?", "72", "36", "12", "100", "72 qism.")
t.B("Naqshbandiylik tariqatining asoschisi kim?", "Bahouddin Naqshband", "Xoja Ali Romitaniy", "Najmiddin Kubro", "Ahmad Yassaviy", "Bahouddin Naqshband (1318–1389).")
t.B("Bahouddin Naqshbandning asl ismi nima?", "Muhammad", "Ahmad", "Mahmud", "Ali", "Muhammad.")
t.B("Naqshband aqidasining shiori qaysi?", "«Dil ba yor-u dast ba kor»", "«Yo Vatan, yo sharofatli o‘lim!»", "«Kuch – adolatda»", "«Ilmdan boshqa najot yo‘q»", "«Dil ba yor-u dast ba kor».")
t.B("«Bahouddin» so‘zining ma’nosi nima?", "«dinning nuri»", "«dinning qilichi»", "«ulug‘ ustoz»", "«pahlavon»", "«Dinning nuri».")
t.NAT("Chig‘atoy ulusi davrida ilm-fan qo‘shni hududlarga nisbatan biroz oqsadi.", "shunga qaramay adabiyot, tafsir, tarixnavislik va hadis ilmi ma’lum darajada rivojlandi", "barcha fanlar butunlay yo‘qoldi", "ilm-fan eng yuqori cho‘qqiga chiqdi", "madrasalar faqat harbiy ishni o‘rgatdi", "Ayrim sohalar rivojlandi.")
t.NAT("Bahouddin yoshligida otasi bilan matolarga naqsh solish hunari bilan shug‘ullangan.", "u «Naqshband» laqabini olgan", "u «Rumiy» nisbasini olgan", "u «Puryovaliy» deb atalgan", "u hukmdor bo‘lgan", "Naqshband laqabi.")
t.NAT("Pahlavon Mahmud g‘oliblikdan tushgan mukofotlarni yetim-yesirlarga hadya etgan.", "xalq orasida saxovatli va adolatli inson sifatida hurmat qozongan", "u boy savdogarga aylangan", "u xalqdan uzoqlashgan", "u hukmdor bo‘lgan", "Hurmat qozongan.")
t.NAT("«Qisasi Rabg‘uziy» islomni qabul qilgan mo‘g‘ul beki Nosiriddin To‘qbug‘aning iltimosiga ko‘ra yozildi.", "asar payg‘ambarlar qissalari va diniy-axloqiy hikoyatlar asosida yaratildi", "asar mo‘g‘ul tilida yozildi", "asar faqat tarixiy xronika edi", "asar yoqib yuborildi", "Diniy-falsafiy asar.")
t.TF("Rumiy va Jaloliddin Manguberdi yaqin qarindosh bo‘lgan.", True, "To‘g‘ri: ikkalasi Sulton Takashning nabirasi.")
t.TF("Sa’diy Sheroziy Hindistonda vafot etgan.", False, "Noto‘g‘ri: u ona shahri Sherozda vafot etgan.")
t.TF4([("Rumiy Halab, Damashq va Bag‘dod madrasalarida o‘qigan.", True), ("XIII asr 2-yarmida Juzjoniy, Juvayniy, Rashiduddin, Nasaviy tarixiy asarlar yozgan.", True),
       ("Pahlavon Mahmud «Haqiqatlar xazinasi» masnaviysini yaratgani haqida ma’lumot bor.", True), ("Amir Xusrav Dehlaviy Sherozda yashab ijod qilgan.", False)],
      "4-noto‘g‘ri: u Dehlida sulton saroyida yashagan.")
t.MUL([("Rumiy arab, fors va turkiy tillarda ijod qilgan.", True),
       ("Pahlavon Mahmud XIV asr boshida o‘z hisobidan maqbara barpo etgan.", True),
       ("Bahouddin Naqshband hukmdorlardan sovg‘a olishni yaxshi ko‘rgan.", False)],
      "III noto‘g‘ri: u o‘z mehnati bilan kun ko‘rgan, hukmdorlardan tama qilmagan.")
t.CHR("Allomalarni tug‘ilgan yillari bo‘yicha joylashtiring.", ["Jaloliddin Rumiy", "Sa’diy Sheroziy", "Pahlavon Mahmud", "Amir Xusrav Dehlaviy", "Bahouddin Naqshband"],
      "1207 → 1219 → 1247 → 1253 → 1318.")
t.MATCH("Ijodkorlarni asarlari bilan moslashtiring.", ["Jaloliddin Rumiy", "Sa’diy Sheroziy", "Amir Xusrav Dehlaviy", "Nosiriddin Rabg‘uziy"],
        ["«Masnaviyi ma’naviy»", "«Guliston» va «Bo‘ston»", "«Xamsa»", "«Qisasi Rabg‘uziy»", "«Siyosatnoma»"], 'abcd',
        "Rumiy – Masnaviy; Sa’diy – Guliston; Dehlaviy – Xamsa; Rabg‘uziy – Qisasi Rabg‘uziy.")
t.VENN("Pahlavon Mahmud", "Bahouddin Naqshband",
       [("«Puryovaliy» – pahlavonlar boshlig‘i", 1), ("ruboiylari mashhur", 1),
        ("naqshbandiya tariqati asoschisi", 2), ("«Dil ba yor-u dast ba kor»", 2),
        ("o‘z mehnati bilan kun ko‘rib, topganini muhtojlarga ulashgan", 3)],
       "Ikkalasi halol mehnat va saxovat bilan tanilgan.")
t.MAPN('sasia', ['Balx', 'Dehli', 'Xiva', 'Buxoro'], "«Masnaviyi ma’naviy» muallifi Jaloliddin Rumiy asli qaysi shahardan? Xaritadagi raqamni toping.",
       "Balx.")
