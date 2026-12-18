"""Attestatsiya namunasi · 5-variant (50 savol): 1–35 – tarix, 36–50 – kasb standarti va pedagogik mahorat.
Qolip att_y.py dagidek: (cat, matn, [TO‘G‘RI, xato, xato, xato], rasm?) – att_y.py VARIANTS ga ulanadi.
"""
T, PM, KS = 'Tarix', 'Pedagogik mahorat', 'Kasb standarti'

V5 = [
    # 1
    (T, "Tosh davri bosqichlarini ularga xos yangiliklar bilan moslashtiring.\n"
        "1) paleolit\n2) mezolit\n3) neolit\n4) eneolit\n"
        "a) olovdan foydalanishni o‘rganish, ovchilik va termachilik;\n"
        "b) o‘q-yoyning ixtiro qilinishi;\n"
        "c) sopol idishlar yasash, dehqonchilik va chorvachilikka o‘tish;\n"
        "d) misdan qurollar yasashning boshlanishi;\n"
        "e) temirdan qurollar yasashning keng tarqalishi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-c, 4-e"]),
    # 2
    (T, "Doira shaklida qurilgan, ham ibodatxona, ham osmon jismlarini kuzatish joyi bo‘lgan deb taxmin qilinadigan "
        "qadimgi Xorazm yodgorligini aniqlang.",
     ["Qo‘yqirilganqal’a", "Tuproqqal’a", "Sopollitepa", "Jarqo‘ton"]),
    # 3
    (T, "Aleksandr Makedonskiyning O‘rta Osiyoga yurishiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) mil. avv. 329-yilda O‘rta Osiyoga bostirib kirgan;\n"
        "2) Spitamen boshchiligidagi qattiq qarshilikka duch kelgan;\n"
        "3) baqtriyalik Roksanaga uylangan;\n"
        "4) massagetlar malikasi To‘maris bilan jangda halok bo‘lgan;\n"
        "5) Maroqandani poytaxt qilib, umrining oxirigacha shu yerda yashagan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 4
    (T, "Qadimgi Xitoy tarixiga oid shaxslarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) Konfutsiy\n2) Sin Shi Xuandi\n3) Lao-szi\n4) Sima Szyan\n"
        "a) axloqiy ta’limot asoschisi, fikrlari «Suhbat va mulohazalar» kitobida jamlangan;\n"
        "b) mil. avv. 221-yilda Xitoyni yagona davlatga birlashtirgan;\n"
        "c) daosizm ta’limoti asoschisi hisoblanadi;\n"
        "d) «Tarixiy xotiralar» asarining muallifi;\n"
        "e) Xan sulolasi davrida G‘arbiy o‘lkaga elchi bo‘lib borgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-c, 2-b, 3-a, 4-d", "1-a, 2-b, 3-c, 4-e", "1-a, 2-d, 3-c, 4-b"]),
    # 5
    (T, "Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.\n"
        "a) asoschisi Siddxartha Gautama;\n"
        "b) Hindistonda vujudga kelgan;\n"
        "c) muqaddas kitobi – Qur’on;\n"
        "d) VII asrda Arabiston yarimorolida vujudga kelgan;\n"
        "e) jahon dinlaridan biri hisoblanadi.",
     ["I-a, b; II-c, d; III-e", "I-a; II-c, d; III-b, e", "I-a, b; II-c; III-d, e", "I-b; II-c, d; III-a, e"],
     ('venn', 'Buddaviylik', 'Islom')),
    # 6
    (T, "V asrda Sosoniylar shohi Perozni yengib, Eronni o‘ziga o‘lpon to‘lashga majbur qilgan davlatni aniqlang.",
     ["Eftaliylar davlati", "Kushon podsholigi", "Turk xoqonligi", "Qang‘ davlati"]),
    # 7
    (T, "«Fuqarolik huquqi majmuasi»ni tuzdirgan va Konstantinopolda Avliyo Sofiya ibodatxonasini qurdirgan Vizantiya imperatorini aniqlang.",
     ["Yustinian I", "Konstantin I", "Oktavian Avgust", "Feodosiy I"]),
    # 8
    (T, "Franklar tarixiga oid voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Verden shartnomasi\n2) Xlodvigning xristianlikni qabul qilishi\n3) Puatye jangi\n"
        "4) Buyuk Karlning Rimda imperator tojini kiyishi",
     ["2, 3, 4, 1", "3, 2, 4, 1", "2, 4, 3, 1", "2, 3, 1, 4"]),
    # 9
    (T, "VIII asrda Movarounnahrda arab xalifaligiga qarshi ko‘tarilgan «oq kiyimlilar» harakatiga rahbarlik qilgan shaxsni aniqlang.",
     ["Muqanna (Hoshim ibn Hakim)", "Rofe’ ibn Lays", "Abu Muslim", "Spitamen"]),
    # 10
    (T, "1040-yilgi Dandanakan jangining natijasini aniqlang.",
     ["Saljuqiylar G‘aznaviy sulton Mas’udni yengib, Xurosonni egallashdi",
      "G‘aznaviylar Qoraxoniylarni yengib, Movarounnahrni egallashdi",
      "Qoraxitoylar Saljuqiy sulton Sanjarni yengishdi",
      "Mo‘g‘ullar Xorazmshohlar davlatini tugatishdi"]),
    # 11
    (T, "1238-yilda Buxoroda mo‘g‘ul hukmronligiga qarshi ko‘tarilgan qo‘zg‘olon rahbarini aniqlang.",
     ["Mahmud Torobiy", "Temur Malik", "Najmiddin Kubro", "Jaloliddin Manguberdi"]),
    # 12
    (T, "Amir Temur davlatini boshqarish tizimiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) muhim davlat ishlari qurultoy va kengashlarda muhokama qilingan;\n"
        "2) markaziy boshqaruv – devonda vazirlar faoliyat yuritgan;\n"
        "3) davlat boshqaruvida «Kuch – adolatdadir» tamoyiliga tayanilgan;\n"
        "4) buddaviylik davlat dini deb e’lon qilingan;\n"
        "5) davlatni bir vaqtda ikki xoqon boshqargan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 13
    (T, "Me’moriy obidalarni ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Oqsaroy\n2) Bibixonim masjidi\n3) Ulug‘bek rasadxonasi\n4) Go‘ri Amir\n"
        "a) Shahrisabzda Amir Temur qurdirgan saroy;\n"
        "b) Hindiston yurishidan so‘ng 1399-yilda Samarqandda qurila boshlangan jome masjidi;\n"
        "c) Ko‘hak tepaligida qurilgan, ulkan sekstanti bilan mashhur;\n"
        "d) Amir Temur va temuriylar dafn etilgan maqbara;\n"
        "e) Buxorodagi Somoniylar sulolasi maqbarasi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 14
    (T, "Uyg‘onish davri namoyandalarini ularning asarlari bilan moslashtiring.\n"
        "1) Leonardo da Vinchi\n2) Mikelanjelo Buonarroti\n3) Rafael Santi\n4) Dante Aligyeri\n"
        "a) «Jakonda» («Mona Liza»);\nb) «Dovud» haykali;\nc) «Sikstin madonnasi»;\nd) «Ilohiy komediya»;\ne) «Dekameron».",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-c, 4-e"]),
    # 15
    (T, "Angliyadagi XVII asr inqilobi davrida 1649-yilda qatl etilgan qirolni aniqlang.",
     ["Karl I", "Genrix VIII", "Yakov II", "Karl II"]),
    # 16
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Vaterloo jangi\n2) Napoleonning imperator deb e’lon qilinishi\n3) Napoleonning Rossiyaga yurishi\n"
        "4) Bastiliya qamoqxonasining egallanishi\n5) «18-brumer» davlat to‘ntarishi",
     ["4, 5, 2, 3, 1", "4, 2, 5, 3, 1", "5, 4, 2, 3, 1", "4, 5, 3, 2, 1"]),
    # 17
    (T, "1776-yilgi AQSH Mustaqillik deklaratsiyasi matnining asosiy muallifini aniqlang.",
     ["Tomas Jefferson", "Jorj Vashington", "Avraam Linkoln", "Aleksandr Gamilton"]),
    # 18
    (T, "1868-yilda Rossiya bilan tuzilgan shartnomadan so‘ng Buxoro amirligi Rossiyaga qaram bo‘lib qolgan davrda "
        "hukmronlik qilgan amirni aniqlang.",
     ["Amir Muzaffar", "Amir Nasrullo", "Amir Shohmurod", "Sayyid Olimxon"]),
    # 19
    (T, "Xaritada raqamlar bilan belgilangan shaharlarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) 1 raqami bilan belgilangan shahar\n2) 2 raqami bilan belgilangan shahar\n3) 3 raqami bilan belgilangan shahar\n"
        "a) Kushonlar davrida buddaviylik markazlaridan biri, Qoratepa va Fayoztepa yodgorliklari joylashgan;\n"
        "b) Amir Temurning ona yurti, Oqsaroy qurilgan;\n"
        "c) Xorazmshohlar poytaxti Gurganj;\n"
        "d) Qo‘qon xonligining poytaxti.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"],
     ('map', [56, 36, 70, 44], [('1', 67.28, 37.22), ('2', 66.83, 39.05), ('3', 59.15, 42.33)])),
    # 20
    (T, "1865-yil may oyida Toshkent mudofaasi chog‘ida halok bo‘lgan Qo‘qon xonligi lashkarboshisini aniqlang.",
     ["Alimqul amirlashkar", "Xudoyorxon", "Po‘latxon", "Dukchi eshon"]),
    # 21
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1913-yildan Samarqandda … A … muharrirligida «Oyna» jurnali chiqa boshladi. 1914-yilda Toshkentda … B … teatr "
        "truppasi «Padarkush» dramasini sahnalashtirdi. Abdulla Avloniy … C … asarini yozgan.\n"
        "1) Mahmudxo‘ja Behbudiy\n2) «Turon»\n3) «Turkiy guliston yoxud axloq»\n4) «Sadoi Turkiston»\n"
        "5) Abdurauf Fitrat\n6) «Munozara»",
     ["A-1, B-2, C-3", "A-5, B-2, C-3", "A-1, B-4, C-3", "A-1, B-2, C-6"]),
    # 22
    (T, "1917-yilgi Fevral inqilobining natijasini aniqlang.",
     ["Rossiyada monarxiya ag‘darilib, Muvaqqat hukumat tuzildi",
      "Rossiya Germaniya bilan Brest tinchlik shartnomasini imzoladi",
      "Sovet Sotsialistik Respublikalari Ittifoqi tuzildi",
      "Turkiston muxtoriyati tugatildi"]),
    # 23
    (T, "1938-yilda qatag‘on qurboni bo‘lgan, O‘zbekiston SSR Xalq Komissarlari Soveti raisi lavozimida ishlagan davlat arbobini aniqlang.",
     ["Fayzulla Xo‘jayev", "Sharof Rashidov", "Usmon Yusupov", "Yo‘ldosh Oxunboboyev"]),
    # 24
    (T, "Fashistlar Germaniyasining SSSRga hujum qilish rejasi qanday nomlangan?",
     ["«Barbarossa»", "«Tayfun»", "«Sitadel»", "«Overlord»"]),
    # 25
    (T, "Birlashgan Millatlar Tashkilotiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Ustavi San-Fransisko konferensiyasida qabul qilingan;\n"
        "2) 1945-yil 24-oktabrda tashkil topgan;\n"
        "3) bosh qarorgohi Nyu-York shahrida joylashgan;\n"
        "4) O‘zbekiston 1992-yil 2-martda BMTga a’zo bo‘lgan;\n"
        "5) Xavfsizlik Kengashi 10 ta doimiy a’zodan iborat.",
     ["1, 2, 3, 4", "1, 2, 5", "2, 3, 5", "1, 3, 4, 5"]),
    # 26
    (T, "Ikkinchi jahon urushidan so‘ng G‘arbiy Yevropa davlatlari iqtisodiyotini tiklash uchun AQSH tomonidan amalga oshirilgan yordam dasturi qanday nomlangan?",
     ["Marshall rejasi", "Dauez rejasi", "«Yangi kurs»", "Yung rejasi"]),
    # 27
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Chernobil AES dagi halokat\n2) M. Gorbachyovning KPSS MK Bosh kotibi bo‘lishi\n"
        "3) sovet qo‘shinlarining Afg‘onistonga kiritilishi\n4) SSSRning tarqalishi\n5) Berlin devorining qulatilishi",
     ["3, 2, 1, 5, 4", "2, 3, 1, 5, 4", "3, 1, 2, 5, 4", "3, 2, 5, 1, 4"]),
    # 28
    (T, "O‘zbekiston milliy valyutasi – so‘m yagona to‘lov vositasi sifatida to‘liq muomalaga kiritilgan sanani aniqlang.",
     ["1994-yil 1-iyul", "1993-yil 15-noyabr", "1991-yil 31-avgust", "1992-yil 8-dekabr"]),
    # 29
    (T, "«Harakatlar strategiyasi» (2017–2021) ning mantiqiy davomi sifatida 2022-yil yanvarda qabul qilingan hujjatni aniqlang.",
     ["2022–2026-yillarga mo‘ljallangan Yangi O‘zbekistonning taraqqiyot strategiyasi",
      "Kadrlar tayyorlash milliy dasturi",
      "O‘zbekiston Respublikasining Mustaqillik deklaratsiyasi",
      "«Ta’lim to‘g‘risida»gi birinchi qonun"]),
    # 30
    (T, "Germaniyaning birlashishi qachon sodir bo‘lgan?",
     ["1990-yil 3-oktabrda", "1989-yil 9-noyabrda", "1991-yil 25-dekabrda", "1949-yil 23-mayda"]),
    # 31
    (T, "Ikkinchi jahon urushi qachon va qanday voqea bilan yakunlangan?",
     ["1945-yil 2-sentabrda Yaponiyaning taslim bo‘lish aktini imzolashi bilan",
      "1945-yil 9-mayda Berlinning egallanishi bilan",
      "1945-yil 6-avgustda Xirosimaga atom bombasi tashlanishi bilan",
      "1945-yil 24-oktabrda BMTning tashkil topishi bilan"]),
    # 32
    (T, "«Boburnoma»da Farg‘ona viloyati, uning shaharlari, mevalari, xalqi va hukmdorlari, Kobul va Hindistonning tabiati, "
        "xo‘jaligi hamda urf-odatlari batafsil tasvirlangan. Asarning tarixiy manba sifatidagi ahamiyati haqidagi eng asosli xulosani aniqlang.",
     ["XV–XVI asrlarda Movarounnahr, Afg‘oniston va Hindistonning siyosiy tarixi, geografiyasi va xo‘jaligini o‘rganishda muhim birlamchi manba",
      "Faqat badiiy to‘qimalardan iborat bo‘lgani uchun tarixiy manba hisoblanmaydi",
      "Faqat Hindiston tarixini o‘rganish uchun ahamiyatli",
      "Asar XIX asrda yozilgani sababli o‘rta asrlar tarixini o‘rganishga yaramaydi"]),
    # 33
    (T, "To‘g‘ri moslashtirilgan javobni aniqlang. (A – Buxoro amirligi; B – Xiva xonligi; C – har ikkalasi uchun umumiy)\n"
        "1) mang‘itlar sulolasi hukmronlik qilgan;\n"
        "2) qo‘ng‘irotlar sulolasi hukmronlik qilgan;\n"
        "3) 1920-yilda Xalq Sovet Respublikasiga aylantirilgan;\n"
        "4) so‘nggi hukmdori Sayyid Olimxon bo‘lgan;\n"
        "5) Asfandiyorxon hukmronlik qilgan;\n"
        "6) Rossiya imperiyasining protektorati bo‘lgan.",
     ["A-1, 4; B-2, 5; C-3, 6", "A-1, 5; B-2, 4; C-3, 6", "A-1, 4; B-2, 3; C-5, 6", "A-2, 4; B-1, 5; C-3, 6"]),
    # 34
    (T, "Tarixiy voqealarni tahlil qilib, natijasi «to‘g‘ri» yoki «noto‘g‘ri» ekanligini aniqlang.\n"
        "1) 1453-yilda Konstantinopolni usmonlilar egalladi → Vizantiya imperiyasi barham topdi;\n"
        "2) 1588-yilda «Yengilmas armada» tor-mor etildi → Ispaniyaning dengizdagi hukmronligi yanada mustahkamlandi;\n"
        "3) 1648-yilda Vestfaliya sulhi tuzildi → O‘ttiz yillik urush tugadi;\n"
        "4) 1683-yilda Vena ostonasida jang bo‘ldi → usmonlilar Venani egallab, Avstriyani tugatdi.",
     ["1-to‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri", "1-to‘g‘ri, 2-to‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri",
      "1-noto‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri", "1-to‘g‘ri, 2-noto‘g‘ri, 3-noto‘g‘ri, 4-to‘g‘ri"]),
    # 35
    (T, "Muhammad Shayboniyxonning 1510-yilda Marv yaqinida Safaviy Shoh Ismoil qo‘shinidan yengilib, halok bo‘lishi qanday oqibatga olib keldi?",
     ["Bobur Safaviylar ko‘magida 1511-yilda Samarqandni qisqa muddatga egalladi",
      "Shayboniylar butun Eronni bosib oldi",
      "Xiva xonligi Buxoro xonligi tarkibiga qo‘shib olindi",
      "Bobur Hindistonda Boburiylar davlatiga asos soldi"]),
    # 36
    (PM, "Pedagogik texnologiyaning an’anaviy o‘qitishdan asosiy farqi nimada?",
     ["Ta’lim jarayoni oldindan loyihalanib, kafolatlangan natijaga erishishga yo‘naltirilgani",
      "Darsda faqat texnik vositalardan foydalanilishi",
      "O‘qituvchining dars davomida faqat ma’ruza o‘qishi",
      "Baholashning butunlay bekor qilinishi"]),
    # 37
    (PM, "«Aqliy hujum» metodining asosiy qoidasini aniqlang.",
     ["G‘oyalar bildirilayotganda ular tanqid qilinmaydi va baholanmaydi",
      "Faqat to‘g‘ri deb hisoblangan fikrlar yozib olinadi",
      "Har bir o‘quvchi faqat bitta fikr aytishi mumkin",
      "Fikrlarni faqat o‘qituvchi bildiradi"]),
    # 38
    (KS, "Summativ (yakuniy) baholashning vazifasi to‘g‘ri ko‘rsatilgan javobni aniqlang.",
     ["Bo‘lim, chorak yoki o‘quv yili yakunida o‘quvchining ta’lim natijalariga erishganlik darajasini aniqlash",
      "Har bir dars davomida o‘quvchiga yo‘naltiruvchi fikr-mulohaza berish",
      "Dars boshida o‘quvchilarning kayfiyatini aniqlash",
      "O‘quvchilarni ota-onalar oldida taqqoslash"]),
    # 39
    (PM, "O‘quvchilar guruhlarga bo‘linib, mavzuning bir qismini «ekspert» sifatida o‘rganadi va so‘ng asosiy guruhiga qaytib, "
         "boshqalarga o‘rgatadi. Bu qaysi metod?",
     ["«Zig-zag» («Arra»)", "«Aqliy hujum»", "«Klaster»", "«Sinkveyn»"]),
    # 40
    (KS, "O‘qituvchining raqamli kompetentligini namoyon etadigan harakatni aniqlang.",
     ["Elektron ta’lim platformasida interaktiv topshiriqlar yaratib, o‘quvchilar natijalarini tahlil qilish",
      "Darsda faqat bo‘r va doskadan foydalanish",
      "Taqdimotni boshqa o‘qituvchidan olib, o‘zgartirmasdan namoyish etish",
      "Telefonni darsda faqat shaxsiy suhbat uchun ishlatish"]),
    # 41
    (PM, "Bir nechta didaktik maqsadni (takrorlash, yangi bilim berish, mustahkamlash) birlashtirgan, maktabda eng ko‘p "
         "qo‘llaniladigan dars turi qaysi?",
     ["Aralash (kombinatsiyalashgan) dars", "Nazorat darsi", "Takrorlash-umumlashtirish darsi", "Ma’ruza darsi"]),
    # 42
    (KS, "O‘quvchi so‘nggi haftalarda darsda doimiy chalg‘iyapti va topshiriqlarni bajarmayapti. O‘qituvchining birinchi navbatdagi to‘g‘ri harakatini aniqlang.",
     ["O‘quvchi bilan alohida xayrixoh suhbat o‘tkazib, sababini aniqlash va zarur bo‘lsa psixolog hamda ota-onasi bilan hamkorlik qilish",
      "Sinf oldida tanbeh berib, jurnalga «2» qo‘yish",
      "O‘quvchini darsdan chiqarib yuborish",
      "E’tibor bermasdan darsni davom ettirish"]),
    # 43
    (PM, "Ko‘rgazmalilik tamoyilini «didaktikaning oltin qoidasi» deb atagan pedagogni aniqlang.",
     ["Yan Amos Komenskiy", "Jan Jak Russo", "Konstantin Ushinskiy", "Abdulla Avloniy"]),
    # 44
    (KS, "Diagrammada sinfda yangi interfaol metodlar qo‘llanilgan chorak davomida o‘tkazilgan uchta test natijalari (o‘rtacha ball, %) "
         "berilgan. Eng asosli xulosani aniqlang.",
     ["O‘quvchilar natijasi izchil oshgan – qo‘llanilgan metodlar samarali bo‘lgan",
      "Natijalar pasaygan – metodlardan voz kechish kerak",
      "Natijalar o‘zgarmagan – metodlar hech qanday ta’sir ko‘rsatmagan",
      "Faqat oraliq testda natija oshgan, yakuniyda pasaygan"],
     ('bar', 'Test natijalari (o‘rtacha ball, %)',
      [('Boshlang‘ich', 48), ('Oraliq', 61), ('Yakuniy', 77)])),
    # 45
    (KS, "Fanlararo bog‘lanishga misol bo‘la oladigan vaziyatni aniqlang.",
     ["Tarix darsida Ulug‘bekning «Ziji jadidi Ko‘ragoniy» asari haqida so‘zlab, uni astronomiya va matematika bilimlari bilan bog‘lash",
      "Tarix darsida faqat darslik matnini qayta hikoya qilish",
      "Tarix darsida o‘tgan mavzuni takrorlash",
      "Tarix darsida faqat sanalarni yod oldirish"]),
    # 46
    (PM, "«Tarbiya biz uchun yo hayot – yo mamot, yo najot – yo halokat, yo saodat – yo falokat masalasidir» degan fikr muallifini aniqlang.",
     ["Abdulla Avloniy", "Mahmudxo‘ja Behbudiy", "Abdurauf Fitrat", "Munavvar qori Abdurashidxonov"]),
    # 47
    (KS, "Insho (esse) ishini baholashda shaffoflik va xolislikni ta’minlashning eng to‘g‘ri yo‘li qaysi?",
     ["Baholash mezonlarini (rubrikani) topshiriq berilishidan oldin o‘quvchilarga tanishtirish",
      "Baholash mezonlarini o‘quvchilardan sir saqlash",
      "Faqat insho hajmiga qarab baho qo‘yish",
      "Barcha o‘quvchilarga bir xil baho qo‘yish"]),
    # 48
    (PM, "«Pedagogik takt» tushunchasi to‘g‘ri ifodalangan javobni aniqlang.",
     ["O‘qituvchining o‘quvchilar bilan muomalada me’yor, odob va hurmatga amal qilish, vaziyatga mos ta’sir usulini tanlay olishi",
      "O‘qituvchining darsni qo‘ng‘iroq chalinishi bilan aniq boshlashi",
      "Dars rejasining aniq vaqt taqsimoti",
      "O‘qituvchining faqat qat’iy talabchanligi"]),
    # 49
    (KS, "O‘qituvchining kasbiy portfoliosiga kiritilishi maqsadga muvofiq bo‘lgan materiallarni aniqlang.\n"
         "1) ochiq dars ishlanmalari va ularning tahlili;\n"
         "2) malaka oshirish sertifikatlari;\n"
         "3) o‘quvchilar yutuqlarini tasdiqlovchi hujjatlar;\n"
         "4) o‘quvchilarning shaxsiy ma’lumotlari va telefon raqamlari;\n"
         "5) hamkasblarning ruxsatsiz olingan dars ishlanmalari.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 50
    (PM, "Metodlarni ularning mazmuni bilan moslashtiring.\n"
         "1) FSMU (fikr, sabab, misol, umumlashtirish)\n2) Venn diagrammasi\n3) Xronologik lenta\n"
         "a) o‘z fikrini sabab va misollar bilan asoslab, xulosa chiqarish;\n"
         "b) ikki obyektning umumiy va farqli jihatlarini taqqoslash;\n"
         "c) voqealarni vaqt o‘qida ketma-ket joylashtirish;\n"
         "d) tushunchaga besh qatorli ta’rif berish.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
]
