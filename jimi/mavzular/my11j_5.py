from qlib import Topic, PLACES, REG
TOPICS = {}

# 14-mavzu. Osiyo, Afrika va Lotin Amerikasi
t = Topic('y11j14', 11114); TOPICS['y11j14'] = t
t.B("2025-yilga kelib Yer yuzi aholisi qancha kishidan ortib ketdi?", "8,2 milliard", "6,5 milliard", "10 milliard", "7 milliard", "8,2 milliard kishidan.")
t.B("Yer yuzi aholisining necha foizi Osiyo, Afrika va Lotin Amerikasida yashaydi?", "75%", "40%", "50%", "90%", "75%.")
t.B("Xarid qilish qobiliyati pariteti bo‘yicha jahon YIMning qancha qismi Osiyo, Afrika va Lotin Amerikasi hissasiga to‘g‘ri keladi?", "taxminan 40%", "taxminan 75%", "taxminan 10%", "taxminan 90%", "Taxminan 40%.")
t.B("XX asr oxirida Sahroyi Kabirdan janubdagi 43 ta Afrika mamlakatining nechtasida aholi jon boshiga daromad o‘sgan?", "8 tasida", "2 tasida", "43 tasida", "20 tasida", "Faqat 8 tasida.")
t.B("XX asr oxirida 16 ta arab mamlakatining nechtasida aholi jon boshiga daromad o‘sishi kuzatilgan?", "2 tasida", "8 tasida", "16 tasida", "10 tasida", "Faqat 2 tasida.")
t.B("Turkiy tilli davlatlarning birinchi sammiti qaysi shaharda bo‘lib o‘tdi?", "Anqarada", "Istanbulda", "Bokuda", "Cho‘lponotada", "Anqarada, Turgut O‘zal tashabbusi bilan.")
t.B("Turkiy tilli davlatlar birinchi sammiti kimning tashabbusi bilan o‘tkazildi?", "Turgut O‘zal", "Rajab Toyyib Erdo‘g‘an", "Mustafo Kamol", "Sulaymon Demirel", "Turgut O‘zal.")
t.B("Sh. Mirziyoyev qaysi sammitda faxriy mehmon sifatida ishtirok etdi?", "2018-yil sentyabrda Cho‘lponotada", "2019-yil oktyabrda Bokuda", "2016-yilda Anqarada", "2021-yilda Istanbulda", "2018-yil sentyabr, Cho‘lponota.")
t.B("O‘zbekiston qaysi bitimni ratifikatsiya qilib, 2019-yilda tuzilmaga rasmiy qo‘shildi?", "Naxichevan bitimini", "Minsk bitimini", "Olmaota bitimini", "Anqara bitimini", "Naxichevan bitimini.")
t.B("Turkiy Davlatlar Tashkilotiga a’zo davlatlar aholisi taxminan qancha?", "150 million", "50 million", "500 million", "1 milliard", "Taxminan 150 million.")
t.B("1990-yildan beri Afrika mamlakatlarida nechta davlat to‘ntarishi amalga oshirilgan?", "27 ta", "17 ta", "7 ta", "43 ta", "27 ta (17 tasi 2020-yildan so‘ng).")
t.B("Afrika aholisi 1955-yilda qancha bo‘lgan?", "252 million", "1,54 milliard", "500 million", "100 million", "252 million (2025-yilda 1,54 milliard).")
t.B("Qaysi mamlakat nisbatan past rivojlangan mamlakatlar guruhiga kiradi?", "Nepal", "Singapur", "Kuvayt", "Chili", "Nepal (birinchi guruh).")
t.B("Qaysi mamlakat iqtisodiy o‘sish darajasi o‘rtacha bo‘lgan ikkinchi guruhga kiradi?", "Misr", "Janubiy Koreya", "Gaiti", "Laos", "Misr.")
t.B("Qaysi mamlakat yangi industrial mamlakatlar guruhiga kiradi?", "Malayziya", "Bangladesh", "Boliviya", "Kambodja", "Malayziya.")
t.B("Jamiyat asoslarini zamonaviy talablarga javob beradigan texnologiyalar orqali uzluksiz yangilash jarayoni nima deyiladi?", "modernizatsiya", "urbanizatsiya", "paritet", "proteksionizm", "Modernizatsiya (frans. moderne — eng yangi).")
t.B("Qaysi Lotin Amerikasi davlati hamon xalqaro yordamga muhtoj?", "Gaiti", "Chili", "Braziliya", "Meksika", "Gaiti.")
t.B("Tropik Afrikada deyarli barcha yirik konlar qaysi davlat hududida joylashgan?", "Janubiy Afrika Respublikasi", "Nigeriya", "Misr", "Jazoir", "Janubiy Afrika Respublikasi.")
t.NAT("SSSR tarqalib ketdi.", "undan yordam olib turgan Osiyo, Afrika va Lotin Amerikasi mamlakatlari og‘ir sharoitga tushib qoldi", "bu mamlakatlarda yordam ko‘paydi", "barcha mamlakatlar tezda boyidi", "Lotin Amerikasi SSSRga qo‘shildi", "Og‘ir sharoit.")
t.NAT("Tibbiyot yutuqlari umr ko‘rishni ikki barobar oshirib, bolalar o‘limini kamaytirdi.", "Osiyo va Afrikada «demografik portlash» yuz berdi", "aholi soni kamaydi", "ishsizlik yo‘qoldi", "qishloq xo‘jaligi yo‘q bo‘ldi", "Demografik portlash.")
t.NAT("Kuvayt, Bahrayn, Saudiya Arabistoni, BAAda yirik neft va gaz zaxiralari topildi.", "1980-yillarga kelib ular iqtisodiyotni modernizatsiya qildi", "ular eng qashshoq mamlakatlarga aylandi", "ular sotsialistik yo‘lni tanladi", "neft qazish taqiqlandi", "Modernizatsiya.")
t.NAT("Yangi industrial mamlakatlarda mehnatsevarlik, barkamollikka intilish va qat’iy tartib an’analari mavjud edi.", "bu xitoy-konfutsiy an’analari jadal iqtisodiy o‘sishning asosini tashkil qildi", "iqtisodiyot inqirozga yuz tutdi", "sanoat yo‘qoldi", "ular sotsializm yo‘lini tanladi", "Jadal o‘sish.")
t.TF("Past rivojlangan mamlakatlarda YIMning 2/3 qismini agrar soha tashkil qiladi.", True, "To‘g‘ri.")
t.TF("Yangi industrial mamlakatlarda davlat va jamoat sektori kengaytirildi.", False, "Noto‘g‘ri: davlat va jamoat sektori qisqartirildi, iqtisodiyot liberallashtirildi.")
t.TF4([("Turkiy Davlatlar Tashkiloti a’zolarining yillik o‘sish sur’ati o‘rtacha 6–9% ni tashkil etadi.", True), ("Bu mamlakatlar aholisining 3/4 qismini kambag‘allar tashkil qiladi.", True),
       ("Chili, Argentina, Urugvay ham yangi industrial mamlakatlar qatoriga kiritiladi.", True), ("Past rivojlangan mamlakatlarda sanoat va transport yaxshi rivojlangan.", False)],
      "4-noto‘g‘ri: ularda sanoat va transport yaxshi rivojlanmagan.")
t.MUL([("Afrika aholisi so‘nggi yetmish yilda olti barobardan ko‘proqqa o‘sdi.", True),
       ("Rivojlanayotgan mamlakatlar iqtisodiyoti jahon bozori konyunkturasiga bog‘liq.", True),
       ("Turkiy tilli davlatlar birinchi sammitida Tojikiston ham ishtirok etdi.", False)],
      "III noto‘g‘ri: Ozarbayjon, Qozog‘iston, Qirg‘iziston, Turkmaniston, Turkiya, O‘zbekiston ishtirok etdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Afrika aholisi 252 million kishi edi", "neft mamlakatlari iqtisodiyotni modernizatsiya qildi (1980-yillar)", "Mirziyoyev Cho‘lponota sammitida", "O‘zbekiston turkiy tuzilmaga rasman qo‘shildi", "Afrika aholisi 1,54 milliardga yetdi"],
      "1955 → 1980-yillar → 2018 → 2019 → 2025.")
t.MATCH("Mamlakatlarni rivojlanish guruhlari bilan moslashtiring.", ["Afg‘oniston", "Peru", "Singapur", "Kuvayt"],
        ["nisbatan past rivojlangan mamlakatlar", "iqtisodiy o‘sishi o‘rtacha mamlakatlar", "yangi industrial mamlakatlar", "ikkinchi guruhdagi neft qazib chiqaruvchi mamlakatlar", "postindustrial mamlakatlar"], 'abcd',
        "Afg‘oniston – 1-guruh; Peru – 2-guruh; Singapur – YIM; Kuvayt – neft mamlakati.")
t.VENN("Past rivojlangan mamlakatlar", "Yangi industrial mamlakatlar",
       [("iqtisodiyotda agrar soha ustuvor", 1), ("60–90% aholi yersiz kambag‘allar", 1),
        ("chet el kapitalini jalb qilish", 2), ("transmilliy korporatsiyalarni jalb qilish", 2),
        ("Osiyo, Afrika va Lotin Amerikasida joylashgan", 3)],
       "Ikkalasi ham shu mintaqalarda joylashgan.")
t.MAPN('wasia', ['Anqara', 'Cho‘lponota', 'Naxichevan', 'Ashxobod'], "2018-yil sentyabrda Sh. Mirziyoyev faxriy mehmon sifatida ishtirok etgan turkiy davlatlar sammiti o‘tgan shahar xaritada qaysi raqamda?",
       "Cho‘lponota.")

# 15-mavzu. Xitoy
t = Topic('y11j15', 11115); TOPICS['y11j15'] = t
t.B("1989-yilda Pekinning qaysi maydonidagi talabalar namoyishi bostirildi?", "Tyananmen", "Gugun", "Tyantszin", "Syangan", "Tyananmen maydoni.")
t.B("Tyananmen voqealarida nechaga yaqin odam halok bo‘ldi?", "5 mingga yaqin", "500 ga yaqin", "50 mingga yaqin", "100 ga yaqin", "5 mingga yaqin.")
t.B("1992-yilgi XKP XIV syezdida islohotlar maqsadi qanday belgilandi?", "bozor iqtisodiyotiga asoslangan sotsializm qurish", "kommunizm qurish", "ko‘ppartiyaviylikni joriy etish", "monarxiyani tiklash", "Bozor iqtisodiyotiga asoslangan sotsializm.")
t.B("Xitoy islohotlarining «otasi» kim?", "Den Syaopin", "Mao Szedun", "Szyan Szemin", "Xu Szintao", "Den Syaopin (1997-yilda vafot etgan).")
t.B("Den Syaopindan keyin kelishuvchanlik siyosatini olib borgan XKP yetakchisi kim?", "Szyan Szemin", "Xu Szintao", "Si Szinpin", "Mao Szedun", "Szyan Szemin.")
t.B("2003-yildan XKPni kim boshqardi?", "Xu Szintao", "Szyan Szemin", "Si Szinpin", "Den Syaopin", "Xu Szintao.")
t.B("Si Szinpin qachon XXR Raisi lavozimini egalladi?", "2013-yilda", "2012-yilda", "2018-yilda", "2003-yilda", "2013-yilda (2012-yilda XKP bosh kotibi).")
t.B("2018-yilda konstitutsiyaga kimning g‘oyalari kiritildi?", "Si Szinpin", "Xu Szintao", "Szyan Szemin", "Sun Yatsen", "Si Szinpin g‘oyalari.")
t.B("«Xitoy orzusi»ga ko‘ra XXRning yuz yilligida qaysi marraga erishish ko‘zda tutilgan?", "jahonning rivojlangan mamlakatlari qatoridan o‘rin olish", "«o‘rtacha farovonlik»", "kommunizm qurish", "Tayvan bilan birlashish", "2049-yilda rivojlangan mamlakatlar qatoriga kirish.")
t.B("«Boy bo‘lish — bu juda yaxshi» degan so‘zlar kimga tegishli?", "Den Syaopin", "Mao Szedun", "Si Szinpin", "Konfutsiy", "Den Syaopin.")
t.B("Den Syaopin nechta qirg‘oqbo‘yi viloyatini maxsus iqtisodiy zona deb e’lon qildi?", "to‘rtta", "ikkita", "o‘nta", "bitta", "To‘rtta.")
t.B("Xitoy YIM hajmi bo‘yicha qaysi yili Yaponiyani quvib o‘tdi?", "2010-yilda", "2008-yilda", "1997-yilda", "2025-yilda", "2010-yilda.")
t.B("Gonkong qachongacha Britaniya hududi bo‘lgan?", "1997-yilgacha", "1999-yilgacha", "1949-yilgacha", "2010-yilgacha", "1997-yilgacha.")
t.B("Makao (Aomen) 1999-yilgacha qaysi davlat hududi edi?", "Portugaliya", "Buyuk Britaniya", "Ispaniya", "Fransiya", "Portugaliya.")
t.B("Gonkong va Makaoda qanday tamoyil amal qiladi?", "«bir mamlakat, ikki tizim»", "«bitta oila — bitta farzand»", "«bir makon, bir yo‘l»", "«islohotlar va ochiqlik»", "«Bir mamlakat, ikki tizim».")
t.B("2013-yilda Si Szinpin qanday tashabbus bilan chiqdi?", "Ipak yo‘li va Dengiz Ipak yo‘li iqtisodiy kamarini yaratish", "«Bitta oila — bitta farzand»", "maxsus iqtisodiy zonalar tuzish", "jamoa xo‘jaliklarini tiklash", "Ipak yo‘li iqtisodiy kamari.")
t.B("Xitoy sanoatini modernizatsiya qilishga qaratilgan davlat strategiyasi qanday nomlanadi?", "«Made in China – 2025»", "«Xitoy orzusi»", "«Abenomika»", "«Bir mamlakat, ikki tizim»", "«Made in China – 2025».")
t.B("O‘zbekistonda xitoy kapitali ishtirokida nechta korxona faoliyat yuritmoqda?", "84 ta", "726 ta", "33 ta", "22 ta", "84 ta.")
t.NAT("Xitoyda uzoq yillar «bitta oila — bitta farzand» siyosati olib borildi.", "yoshlar soni keksa avlodga nisbatan kamayib, aholi tez keksaymoqda", "aholi keskin yosharib ketdi", "ishsizlik yo‘qoldi", "tug‘ilish keskin oshdi", "Aholining keksayishi.")
t.NAT("Islohotlar natijasida iqtisodiy o‘sish yiliga 19–20% ga yetdi.", "inflyatsiya kuchaydi va 80-yillar oxirida o‘sish 9–10% ga tushdi", "inflyatsiya yo‘qoldi", "islohotlar to‘xtatildi", "Xitoy kommunizmdan voz kechdi", "Inflyatsiya.")
t.NAT("Energiya sarfi yuqori og‘ir sanoat jadal rivojlandi.", "zaharli gazlar Xitoy shaharlarida og‘ir ekologik sharoitni vujudga keltirdi", "havo tozalandi", "sanoat yopildi", "qishloqlar yo‘qoldi", "Ekologik muammolar.")
t.NAT("2025-yilda AQSH Xitoydan kelayotgan barcha tovarlarga boj joriy etdi.", "Xitoy AQSHdan qishloq xo‘jaligi mahsulotlari importiga boj joriy qildi", "Xitoy barcha bojlarni bekor qildi", "ikki davlat ittifoq tuzdi", "Xitoy AQSHga yaqinlashdi", "Javob bojlari — savdo urushi.")
t.TF("Xitoy internetga qaramlikni kasallik sifatida rasman tan olgan dunyodagi birinchi davlat.", True, "To‘g‘ri.")
t.TF("SHUARda 2020-yilda xanlar salmog‘i 80% ga yaqin bo‘lgan.", False, "Noto‘g‘ri: 40% ga yaqin.")
t.TF4([("XX asrning oxirgi yigirma yilida XXR YIMi olti barobardan ko‘proqqa o‘sdi.", True), ("1997-yilda «Davlat sektorini modernizatsiya qilish dasturi» qabul qilindi.", True),
       ("Si Szinpin davrida XXR Raisi lavozimidagi ikki muddatlik cheklov olib tashlandi.", True), ("Tayvan masalasi to‘liq hal qilingan.", False)],
      "4-noto‘g‘ri: Tayvan masalasi bahsli bo‘lib, yechimini topmagan.")
t.MUL([("Islohotlar uchun Mao Szedun davridagi jamoa xo‘jaliklari tugatildi.", True),
       ("2024-yil oktyabrda XXRning 75 yilligi nishonlandi.", True),
       ("2008-yilgi jahon inqirozida Xitoy iqtisodi qisqarib ketdi.", False)],
      "III noto‘g‘ri: inqiroz davrida ham o‘sish sur’ati yuqoriligicha qoldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Tyananmen voqealari", "XKP XIV syezdi", "Gonkong Xitoyga qaytdi", "Xu Szintao XKP yetakchisi bo‘ldi", "Xitoy YIM bo‘yicha Yaponiyani quvib o‘tdi", "Si Szinpin g‘oyalari konstitutsiyaga kiritildi"],
      "1989 → 1992 → 1997 → 2003 → 2010 → 2018.")
t.MATCH("Xitoy rahbarlarini faoliyati bilan moslashtiring.", ["Den Syaopin", "Szyan Szemin", "Xu Szintao", "Si Szinpin"],
        ["maxsus iqtisodiy zonalar tashkil qildi", "jamiyat barcha qatlamlariga kelishuvchanlik siyosati", "bozor iqtisodiyotiga o‘tish kursi konstitutsiyada qonunlashtirildi", "«Xitoy orzusi» va Ipak yo‘li iqtisodiy kamari", "«madaniy inqilob»ni boshladi"], 'abcd',
        "Den Syaopin – iqtisodiy zonalar; Szyan Szemin – kelishuvchanlik; Xu Szintao – konstitutsiyaviy o‘zgarishlar; Si Szinpin – Xitoy orzusi.")
t.VENN("Gonkong", "Makao",
       [("1997-yilgacha Britaniya hududi", 1), ("xitoycha nomi Syangan", 1),
        ("1999-yilgacha Portugaliya hududi", 2), ("xitoycha nomi Aomen", 2),
        ("«bir mamlakat, ikki tizim» amal qiluvchi maxsus ma’muriy hudud", 3)],
       "Ikkalasi ham XXRning maxsus ma’muriy hududlari.")
t.MAPN('eastasia', ['Pekin', 'Shanxay', 'Gonkong', 'Tayvan'], "1997-yilgacha Britaniya hududi bo‘lgan, hozir «bir mamlakat, ikki tizim» tamoyili amal qiluvchi hudud xaritada qaysi raqamda?",
       "Gonkong.")

# 16-mavzu. Yaponiya va Koreya
t = Topic('y11j16', 11116); TOPICS['y11j16'] = t
t.B("Yaponiya iqtisodiyotining eng rivojlangan davri qaysi yillar bo‘ldi?", "XX asrning 80-yillari", "XX asrning 90-yillari", "XXI asr boshi", "XX asrning 50-yillari", "80-yillar.")
t.B("Yaponiyada iqtisodiy o‘sish pasaygan 1990-yillar qanday nom oldi?", "«yo‘qotilgan o‘n yillik»", "«oltin o‘n yillik»", "«Abenomika»", "«Osiyo inqirozi»", "«Yo‘qotilgan o‘n yillik».")
t.B("1996-yilda «olti islohot» dasturini e’lon qilgan LDP yetakchisi kim?", "Ryutaro Xasimoto", "Sindzo Abe", "Dzyunitiro Koidzumi", "Keydzo Obuti", "Ryutaro Xasimoto.")
t.B("R. Xasimoto tashqi siyosatda qanday konsepsiyani tatbiq etishga urindi?", "«yevroosiyochilik»", "«Xitoy orzusi»", "«bir mamlakat, ikki tizim»", "«neokonservatizm»", "«Yevroosiyochilik».")
t.B("Xasimoto qaysi terroristik sekta faoliyatiga chek qo‘ygan?", "«Aum Sinrikyo»", "«Al-Qoida»", "«Yakudza»", "«Qizil armiya»", "«Aum Sinrikyo».")
t.B("1990-yillarda dunyoda ishlab chiqarilgan videoapparaturaning necha foizi Yaponiya hissasiga to‘g‘ri kelgan?", "90%", "50%", "2/3", "25%", "90% (sanoat robotlarining 2/3 qismi).")
t.B("2000-yilda Keydzo Obuti vafotidan so‘ng bosh vazir kim bo‘ldi?", "Yosiro Mori", "Dzyunitiro Koidzumi", "Sindzo Abe", "Ryutaro Xasimoto", "Yosiro Mori.")
t.B("2001-yilda bosh vazir bo‘lib, tizimli islohotlarni amalga oshirgan kim?", "Dzyunitiro Koidzumi", "Sindzo Abe", "Yosiro Mori", "Ryutaro Xasimoto", "Dzyunitiro Koidzumi.")
t.B("Sindzo Abening iqtisodiy islohotlari qanday nom oldi?", "«Abenomika»", "«Womenomics»", "«olti islohot»", "«yevroosiyochilik»", "«Abenomika».")
t.B("«Abenomika» natijasida Yaponiya davlat qarzi YIMga nisbatan qanchaga yetdi?", "250%", "130%", "50%", "100%", "250%.")
t.B("2024-yilda YIM bo‘yicha Yaponiya dunyoda nechanchi o‘rinda?", "to‘rtinchi", "ikkinchi", "birinchi", "o‘ninchi", "AQSH, Xitoy, Germaniyadan keyin 4-o‘rin.")
t.B("Yaponiyada rahbarlik lavozimlarida ayollar hissasi qancha?", "5%", "50%", "25%", "1%", "5%.")
t.B("O‘zbekiston–Yaponiya munosabatlari qachon strategik sheriklik xarakteriga ega bo‘ldi?", "2002-yilda", "2019-yilda", "1992-yilda", "2012-yilda", "2002-yilda.")
t.B("Koreya yarimorolidagi urush qachon sulh bilan yakunlandi?", "1953-yil 27-iyulda", "1948-yilda", "1991-yil 17-sentyabrda", "1950-yilda", "1953-yil 27-iyul.")
t.B("Ikkala Koreya davlati qachon BMTga a’zo bo‘ldi?", "1991-yil 17-sentyabrda", "1953-yil 27-iyulda", "1948-yilda", "1992-yilda", "1991-yil 17-sentyabr.")
t.B("1994-yilgacha Shimoliy Koreyani kim boshqargan?", "Kim Ir Sen", "Kim Chen Ir", "Kim Chen In", "Kim Yen Sam", "Kim Ir Sen.")
t.B("2011-yildan Shimoliy Koreyada hokimiyatga kim keldi?", "Kim Chen In", "Kim Chen Ir", "Kim Ir Sen", "Kim Yen Sam", "Kim Chen In.")
t.B("1992-yilgi Janubiy Koreya saylovida g‘alaba qozongan «Adolat» partiyasi yetakchisi kim?", "Kim Yen Sam", "Kim Chen Ir", "Kim Ir Sen", "Pak Chon Xi", "Kim Yen Sam.")
t.B("Janubiy Koreya YIMi 2023-yilda qanchaga yetdi?", "1,7 trillion dollar", "2,3 milliard dollar", "4 trillion dollar", "48 600 dollar", "1,7 trillion dollar (dunyoda 13-o‘rin).")
t.B("O‘zbekistonda Janubiy Koreya kapitali ishtirokida nechta korxona faoliyat yuritmoqda?", "726 ta", "84 ta", "33 ta", "11 ming", "726 ta.")
t.NAT("80-yillarda ko‘chmas mulk va aksiyalar bozorida chayqovchilik avjiga chiqdi.", "1990-yillarda ko‘chmas mulk va aksiyalar narxi keskin tushib, bank sohasi inqirozga uchradi", "Yaponiya iqtisodiyoti o‘sishda davom etdi", "aksiyalar narxi keskin oshdi", "Yaponiya eksportni to‘xtatdi", "1990-yillar inqirozi.")
t.NAT("Yaponiya iqtisodiyoti tashqi bozorga kuchli bog‘liq edi.", "1997–1998-yillardagi «Osiyo inqirozi» Yaponiya uchun katta qiyinchiliklar tug‘dirdi", "Osiyo inqirozi Yaponiyaga ta’sir qilmadi", "Yaponiya eng boy davlatga aylandi", "Yaponiya importni to‘xtatdi", "Osiyo inqirozi qiyinchiliklari.")
t.NAT("1997-yil oxirida Janubiy Koreya chuqur moliyaviy-iqtisodiy inqirozga uchradi.", "Jahon valyuta fondi va boshqa tashkilotlar unga 50 milliard dollardan ortiq kredit ajratdi", "Janubiy Koreya Shimoliy Koreyaga qo‘shildi", "Janubiy Koreya BMTdan chiqdi", "Janubiy Koreya qarzlarini to‘lamadi", "50 mlrd dollar kredit.")
t.NAT("SSSR va boshqa sotsialistik davlatlar inqirozga yuz tutdi.", "ulardan yordam ololmay qolgan Shimoliy Koreya og‘ir iqtisodiy qiyinchiliklarni boshdan kechirdi", "Shimoliy Koreya boyib ketdi", "Shimoliy Koreya demokratik davlatga aylandi", "Koreya birlashdi", "Og‘ir qiyinchiliklar.")
t.TF("Sindzo Abe 2006–2007 va 2012–2020-yillarda Yaponiya hukumatini boshqargan.", True, "To‘g‘ri.")
t.TF("1948-yilda shimolda Koreya Respublikasi tashkil topgan.", False, "Noto‘g‘ri: janubda Koreya Respublikasi, shimolda KXDR tashkil topgan.")
t.TF4([("Janubiy Koreyada 11 mingdan ortiq o‘zbekistonlik talaba ta’lim olmoqda.", True), ("2019-yilda O‘zbekiston–Koreya munosabatlari alohida strategik sheriklik darajasiga ko‘tarildi.", True),
       ("Mirziyoyev 2019-yil dekabrda Yaponiyaga rasmiy tashrif bilan borgan.", True), ("Janubiy Koreyada sobiq prezidentlar poraxo‘rlik uchun javobgarlikka tortilmagan.", False)],
      "4-noto‘g‘ri: sobiq prezidentlar poraxo‘rlikda ayblanib, uzoq muddatli qamoqqa hukm qilingan.")
t.MUL([("Xasimotoning «olti islohot» dasturida soliq va ta’lim islohotlari bor edi.", True),
       ("Shimoliy Koreya Xitoy va Rossiya yordamiga tayanib yadro quroliga ega armiya barpo qildi.", True),
       ("«Abenomika» natijasida Yaponiyada iqtisodiy o‘sish sur’ati keskin oshdi.", False)],
      "III noto‘g‘ri: ishsizlik pasaydi, eksport ko‘paydi, ammo o‘sish sur’ati pastligicha qoldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Koreyada ikki davlat tashkil topdi", "Koreya urushi sulh bilan yakunlandi", "ikkala Koreya BMTga a’zo bo‘ldi", "Xasimoto «olti islohot» dasturini e’lon qildi", "Koidzumi bosh vazir bo‘ldi", "Kim Chen In hokimiyatga keldi"],
      "1948 → 1953 → 1991 → 1996 → 2001 → 2011.")
t.MATCH("Rahbarlarni davlatlari bilan moslashtiring.", ["Ryutaro Xasimoto", "Kim Yen Sam", "Kim Chen Ir", "Dzyunitiro Koidzumi"],
        ["Yaponiya bosh vaziri (1996)", "Janubiy Koreya («Adolat» partiyasi, 1992)", "Shimoliy Koreya rahbari (1994–2011)", "Yaponiya bosh vaziri (2001)", "Xitoy rahbari"], 'abcd',
        "Xasimoto – 1996; Kim Yen Sam – 1992; Kim Chen Ir – 1994–2011; Koidzumi – 2001.")
t.VENN("Shimoliy Koreya", "Janubiy Koreya",
       [("shaxsga sig‘inish va totalitar diktatura", 1), ("yadro quroliga ega armiya", 1),
        ("G‘arb davlatlari yordamiga tayangan", 2), ("xotira chiplari va kemalar ishlab chiqarishda yetakchi", 2),
        ("1991-yil 17-sentyabrda BMTga a’zo bo‘lgan", 3)],
       "Ikkalasi 1991-yilda BMTga a’zo bo‘lgan.")
t.MAPN('japko', ['Tokio', 'Osaka', 'Seul', 'Pxenyan'], "1948-yilda yarimorolning janubida tashkil topgan Koreya Respublikasining poytaxti xaritada qaysi raqamda?",
       "Seul.")

# 17-mavzu. Janubi-sharqiy Osiyo
t = Topic('y11j17', 11117); TOPICS['y11j17'] = t
t.B("Vyetnam Kommunistik partiyasining qaysi syezdi 1991-yilda islohotlar kursini e’lon qildi?", "VII syezdi", "XIV syezdi", "V syezdi", "X syezdi", "VII syezd.")
t.B("XX asrning so‘nggi yillarida Vyetnamda iqtisodiy o‘sish yiliga qancha bo‘ldi?", "9%", "20%", "3%", "15%", "9%.")
t.B("Vyetnam sholi eksporti bo‘yicha dunyoda nechanchi o‘rinda?", "ikkinchi", "birinchi", "uchinchi", "o‘ninchi", "Ikkinchi (oziq-ovqat eksporti bo‘yicha Osiyoda birinchi).")
t.B("Kambodjada hokimiyatni Oliy Milliy Kengashga berish qaysi konferensiyada qaror qilindi?", "1991-yil oktyabrdagi Parij konferensiyasida", "Jeneva konferensiyasida", "Bandung konferensiyasida", "Manila konferensiyasida", "Parij konferensiyasi, 1991-yil oktyabr.")
t.B("Kambodja qachon ASEANning teng huquqli a’zosi bo‘ldi?", "1999-yilda", "1991-yilda", "2002-yilda", "1995-yilda", "1999-yilda.")
t.B("Laosda konstitutsiya qachon qabul qilindi?", "1991-yilda", "1999-yilda", "2021-yilda", "1975-yilda", "1991-yilda.")
t.B("Laosdagi yagona siyosiy partiya qanday nomlanadi?", "Laos Xalq demokratik partiyasi", "Xalq adolati partiyasi", "Malayziya birlashgan milliy partiyasi", "Filippin federal partiyasi", "Laos Xalq demokratik partiyasi.")
t.B("Laos milliy valyutasi qanday nomlanadi?", "kip", "dong", "ringgit", "rupiya", "Kip.")
t.B("1995-yil aprel saylovlarida Malayziyada qaysi partiya g‘alaba qozondi?", "Malayziya birlashgan milliy partiyasi", "Xalq adolati partiyasi", "Laos Xalq demokratik partiyasi", "Filippin federal partiyasi", "MBMP, doktor Mahathir bin Muhammad boshchiligida.")
t.B("2022-yil noyabrdagi saylovda Malayziyada kim rahbarligidagi partiya g‘alaba qozondi?", "Anvar Ibrohim", "Mahathir bin Muhammad", "Joko Vidodo", "Rodrigo Duterte", "Anvar Ibrohim (Xalq adolati partiyasi).")
t.B("Malayziyada turizmdan keladigan daromad YIMning qancha qismini tashkil qiladi?", "15% dan ortig‘ini", "5% ni", "50% ni", "1% ni", "15% dan ortig‘i.")
t.B("Indoneziya nechta oroldan iborat?", "17 mingdan ko‘proq", "7 mingga yaqin", "1 mingga yaqin", "100 ga yaqin", "17 mingdan ko‘proq.")
t.B("Indoneziyani 32 yil muttasil boshqarib, iste’foga chiqqan prezident kim?", "Suxarto", "Joko Vidodo", "Susilo Bambang Yudoyono", "Prabovo Subianto", "Suxarto.")
t.B("1999-yilgi referendumda qaysi hudud aholisi mustaqillik uchun ovoz berdi?", "Sharqiy Timor", "Sumatra", "Kalimantan", "Yava", "Sharqiy Timor (2002-yilda suveren davlat).")
t.B("2024-yilgi Indoneziya prezidentlik saylovida kim g‘olib chiqdi?", "Prabovo Subianto", "Joko Vidodo", "Suxarto", "Ferdinand Markos", "Prabovo Subianto.")
t.B("Filippin o‘z mustaqilligini qachon e’lon qilgan?", "1946-yil 4-iyulda", "1965-yilda", "1999-yilda", "1991-yilda", "1946-yil 4-iyul.")
t.B("Filippin 350 yildan ortiq qaysi davlat mustamlakasi bo‘lgan?", "Ispaniya", "AQSH", "Portugaliya", "Gollandiya", "Ispaniya (keyin 50 yilga yaqin AQSH).")
t.B("2025-yil martda Xalqaro jinoyat sudi tomonidan qamoqqa olingan sobiq Filippin prezidenti kim?", "Rodrigo Duterte", "Ferdinand Markos", "Suxarto", "Anvar Ibrohim", "Rodrigo Roa Duterte.")
t.B("Singapurning maydoni qancha?", "735,7 kv. km", "7357 kv. km", "73,5 kv. km", "73 570 kv. km", "735,7 kv. km.")
t.B("Singapur Nyu-York va Londondan keyin nechanchi moliya markaziga aylandi?", "uchinchi", "ikkinchi", "birinchi", "beshinchi", "Uchinchi.")
t.NAT("1991-yilgi VKP VII syezdi erkin tadbirkorlikka ruxsat berdi.", "Vyetnamda barqaror iqtisodiy o‘sish ta’minlandi", "Vyetnam iqtisodiyoti qulab tushdi", "chet el kapitali chiqib ketdi", "dehqonlar yersiz qoldi", "Barqaror o‘sish.")
t.NAT("1990-yillardagi «Osiyo inqirozi» davrida Indoneziyada iqtisodiy o‘sish pasayib ketdi.", "aholining ommaviy noroziligi natijasida Suxarto iste’foga chiqdi", "Suxarto yana 32 yil hukmronlik qildi", "Indoneziya sotsialistik davlatga aylandi", "saylovlar bekor qilindi", "Suxarto iste’fosi.")
t.NAT("Duterte davrida narkotik savdosida gumon qilingan bir necha ming kishi sudsiz o‘ldirildi.", "jamoatchilik noroziligi kuchayib, u insoniylikka qarshi jinoyatlarda gumon qilindi", "u Nobel mukofotini oldi", "narkotik savdosi qonuniylashtirildi", "Filippin ASEANdan chiqdi", "Xalqaro sudga tortildi.")
t.NAT("Singapur ta’lim sohasiga katta mablag‘ sarfladi, asosiy o‘qish tili ingliz tili bo‘ldi.", "qisqa muddatda yuqori malakali mutaxassislar yetishtirildi", "ishsizlik keskin oshdi", "Singapur agrar davlatga aylandi", "ta’lim darajasi pasaydi", "Malakali mutaxassislar.")
t.TF("2021-yilgi Laos parlament saylovida mustaqil nomzodlar ham ishtirok etdi.", True, "To‘g‘ri.")
t.TF("Filippin ananas yetishtirish bo‘yicha dunyoda birinchi o‘rinda.", False, "Noto‘g‘ri: 3-o‘rinda.")
t.TF4([("2004-yildan Indoneziyada to‘g‘ridan to‘g‘ri prezidentlik saylovi o‘tkaziladi.", True), ("Filippinning eng yirik shahri — Keson Siti.", True),
       ("1990-yillar oxirida Singapurda ishsizlik 3% gacha kamaydi.", True), ("Vyetnam, Kambodja va Laos kapitalistik rivojlanish yo‘lini tanlagan.", False)],
      "4-noto‘g‘ri: ular taraqqiyotning sotsialistik yo‘lini tanlagan.")
t.MUL([("Janubiy Koreya, Tayvan, Singapur, Gonkong «Osiyo yo‘lbarslari» deb ataladi.", True),
       ("Singapur neftni qayta ishlash bo‘yicha dunyoning uchinchi markaziga aylandi.", True),
       ("2023-yilda Malayziya YIM hajmi bo‘yicha dunyoda 3-o‘rinni egalladi.", False)],
      "III noto‘g‘ri: 31-o‘rinni egalladi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Filippin mustaqilligi e’lon qilindi", "VKP VII syezdi", "Kambodja ASEANga a’zo bo‘ldi", "Sharqiy Timor suveren davlatga aylandi", "Duterte prezident bo‘ldi", "Anvar Ibrohim partiyasi g‘alabasi"],
      "1946 → 1991 → 1999 → 2002 → 2016 → 2022.")
t.MATCH("Rahbarlarni mamlakatlari bilan moslashtiring.", ["Mahathir bin Muhammad", "Joko Vidodo", "Ferdinand Romualdes Markos", "Suxarto"],
        ["Malayziya", "Indoneziya (2014, 2019)", "Filippin (2022)", "Indoneziya (32 yil boshqargan)", "Vyetnam"], 'abcd',
        "Mahathir – Malayziya; Vidodo – Indoneziya; Markos – Filippin; Suxarto – Indoneziya.")
t.VENN("Indoneziya", "Filippin",
       [("17 mingdan ortiq orol", 1), ("Sharqiy Timor ajralib chiqdi", 1),
        ("poytaxti Manila", 2), ("350 yildan ortiq Ispaniya mustamlakasi", 2),
        ("Janubi-sharqiy Osiyodagi orol davlat", 3)],
       "Ikkalasi orollarda joylashgan JSHO davlatlari.")
t.MAPN('seasia', ['Singapur', 'Manila', 'Jakarta', 'Xanoy'], "Maydoni 735,7 kv. km bo‘lgan, Nyu-York va Londondan keyin uchinchi moliya markaziga aylangan davlat xaritada qaysi raqamda?",
       "Singapur.")
