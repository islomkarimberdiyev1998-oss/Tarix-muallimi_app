"""Attestatsiya namunasi · 3-variant (50 savol): 1–35 – tarix, 36–50 – kasb standarti va pedagogik mahorat.
Qolip att_y.py dagidek: (cat, matn, [TO‘G‘RI, xato, xato, xato], rasm?) – att_y.py VARIANTS ga ulanadi.
"""
T, PM, KS = 'Tarix', 'Pedagogik mahorat', 'Kasb standarti'

V3 = [
    # 1
    (T, "Arxeologik topilmalarni ular topilgan yodgorliklar bilan moslashtiring.\n"
        "1) Teshiktosh g‘ori\n2) Sarazm\n3) Sopollitepa\n4) Afrosiyob\n"
        "a) neandertal bola skeleti topilgan;\n"
        "b) Zarafshon vodiysidagi qadimgi dehqonchilik manzilgohi, «Sarazm malikasi» qabri topilgan;\n"
        "c) Surxon vohasidagi bronza davri ilk shahar-qishlog‘i;\n"
        "d) qadimgi Samarqand xarobalari, «Elchilar devoriy surati» topilgan;\n"
        "e) Xorazmdagi Kushonlar davri saroy yodgorligi.",
     ["1-a, 2-b, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-c, 4-e"]),
    # 2
    (T, "Zardushtiylik diniga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) muqaddas kitobi – «Avesto»;\n"
        "2) ezgulik xudosi – Axura Mazda, yovuzlik timsoli – Axriman;\n"
        "3) olov muqaddas hisoblangan;\n"
        "4) payg‘ambari – Siddxartha Gautama;\n"
        "5) marhumlar jasadini yerga ko‘mish asosiy marosim bo‘lgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 5", "1, 3, 4"]),
    # 3
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Makedoniyalik Aleksandrning O‘rta Osiyoga yurishi;\n"
        "2) Kir II ning massagetlar bilan jangda halok bo‘lishi;\n"
        "3) Kushon podsholigining tashkil topishi;\n"
        "4) Eftaliylar davlatining Turk xoqonligi va Sosoniylar tomonidan tugatilishi.",
     ["2, 1, 3, 4", "1, 2, 3, 4", "2, 3, 1, 4", "2, 1, 4, 3"]),
    # 4
    (T, "Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.\n"
        "a) «Al-jabr val-muqobala» asarini yozgan;\n"
        "b) «Tib qonunlari» asarini yozgan;\n"
        "c) Bag‘doddagi «Bayt ul-hikma»da faoliyat yuritgan;\n"
        "d) Buxoro amiri Nuh ibn Mansurni davolagan;\n"
        "e) O‘rta Osiyolik qomusiy olim.",
     ["I-a, c; II-b, d; III-e", "I-a, d; II-b, c; III-e", "I-a, c; II-d, e; III-b", "I-c, e; II-b, d; III-a"],
     ('venn', 'Al-Xorazmiy', 'Ibn Sino')),
    # 5
    (T, "Arab xalifaligiga qarshi qo‘zg‘olonlarni ularning rahbarlari bilan moslashtiring.\n"
        "1) «Oq kiyimlilar» qo‘zg‘oloni (776–783)\n2) Samarqanddagi qo‘zg‘olon (806–810)\n3) Buxorodagi qo‘zg‘olon (1238)\n"
        "a) Muqanna;\nb) Rofe ibn Lays;\nc) Mahmud Torobiy;\nd) Abu Muslim.",
     ["1-a, 2-b, 3-c", "1-d, 2-b, 3-c", "1-a, 2-c, 3-b", "1-b, 2-a, 3-c"]),
    # 6
    (T, "Somoniylar davlatining tugatilishiga olib kelgan asosiy sabab haqidagi eng asosli xulosani toping.",
     ["Markaziy hokimiyatning zaiflashuvi, turkiy harbiy guruhlar va mahalliy hokimlarning kuchayishi davlatni qo‘shnilar hujumiga zaif qildi",
      "Somoniylar islomni qabul qilmagani uchun xalifalik ularga qarshi salib yurishi e’lon qildi",
      "Mo‘g‘ullar bosqini natijasida Buxoro vayron qilindi",
      "Somoniylar o‘z ixtiyori bilan hokimiyatni Saljuqiylarga topshirdi"]),
    # 7
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1219-yilda Chingizxon qo‘shinlari … A … shahrini qamal qildi. Shahar hokimi … B … qahramonona mudofaa qildi. "
        "Xo‘jand mudofaasiga esa … C … boshchilik qildi. Xorazmshoh … D … Kaspiy dengizidagi orolda vafot etdi.\n"
        "1) O‘tror\n2) G‘oyirxon\n3) Temur Malik\n4) Muhammad\n5) Jaloliddin\n6) Buxoro",
     ["A-1, B-2, C-3, D-4", "A-6, B-2, C-3, D-4", "A-1, B-3, C-2, D-4", "A-1, B-2, C-3, D-5"]),
    # 8
    (T, "Amir Temurning yurishlarini xronologik ketma-ketlikda joylashtiring.\n"
        "1) Hindistonga yurish (Dehlining egallanishi);\n2) Anqara jangi;\n3) Terek bo‘yidagi jang (To‘xtamish ustidan g‘alaba);\n4) Xitoyga yurishning boshlanishi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    # 9
    (T, "Temuriylar davri me’moriy obidalarini ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Oqsaroy\n2) Bibixonim masjidi\n3) Go‘ri Amir maqbarasi\n4) Ulug‘bek madrasasi (Samarqand)\n"
        "a) Shahrisabzda qurilgan, peshtoqida «Agar qudratimizga shubhang bo‘lsa, biz qurgan binolarga boq» degan yozuv bo‘lgan;\n"
        "b) Hindiston yurishidan so‘ng Samarqandda qurilgan jome masjid;\n"
        "c) dastlab Muhammad Sulton uchun qurilgan, keyin temuriylar xilxonasiga aylangan;\n"
        "d) Registon maydonidagi eng qadimgi bino, ilmiy markaz bo‘lgan;\n"
        "e) Hirotda Gavharshodbegim qurdirgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-c, 4-e"]),
    # 10
    (T, "Mirzo Ulug‘bek faoliyatiga oid noto‘g‘ri ma’lumotni toping.",
     ["Ulug‘bek 1447–1449-yillarda Hirotda hukmronlik qilib, u yerda rasadxona qurdirgan",
      "Ulug‘bek «Ziji jadidi Ko‘ragoniy» asarini yaratgan",
      "Ulug‘bek 1428-yilda pul islohoti o‘tkazgan",
      "Ulug‘bek Buxoro, Samarqand va G‘ijduvonda madrasalar qurdirgan"]),
    # 11
    (T, "Shayboniylar va Ashtarxoniylar davri tarixiy asarlarini mualliflari bilan moslashtiring.\n"
        "1) «Abdullanoma»\n2) «Mehmonnomayi Buxoro»\n3) «Shajarayi turk»\n4) «Tarixi Muqimxoniy»\n"
        "a) Hofiz Tanish Buxoriy;\nb) Fazlulloh ibn Ro‘zbehon;\nc) Abulg‘ozi Bahodirxon;\nd) Muhammad Yusuf Munshiy;\ne) Zahiriddin Muhammad Bobur.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-e, 3-c, 4-d"]),
    # 12
    (T, "Uch xonlik davriga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Qo‘qon xonligiga 1709-yilda Shohruxbiy asos solgan;\n"
        "2) Buxoroda mang‘itlar sulolasi 1756-yildan hukmronlik qilgan;\n"
        "3) Xiva xonligida qo‘ng‘irotlar sulolasi XVIII asr oxiridan hokimiyatni egallagan;\n"
        "4) Qo‘qon xonligining poytaxti Marg‘ilon bo‘lgan;\n"
        "5) Buxoro amirligi 1740-yilda Nodirshohni mag‘lub etgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 13
    (T, "Xaritada raqamlar bilan belgilangan shaharlardan qaysi biri 1709–1876-yillarda mavjud bo‘lgan xonlikning poytaxti bo‘lgan?",
     ["3", "1", "2", "4"],
     ('map', [58, 37, 74, 44], [(1, 60.36, 41.38), (2, 64.42, 39.77), (3, 70.94, 40.53), (4, 69.24, 41.30)])),
    # 14
    (T, "Rossiya imperiyasining O‘rta Osiyoni bosib olishiga oid voqealarni ularning sanalari bilan moslashtiring.\n"
        "1) Toshkentning egallanishi\n2) Samarqandning egallanishi\n3) Xivaning egallanishi\n4) Qo‘qon xonligining tugatilishi\n"
        "a) 1865-yil;\nb) 1868-yil;\nc) 1873-yil;\nd) 1876-yil;\ne) 1881-yil.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 15
    (T, "Turkistonda chor hukumatining mustamlakachilik siyosati natijasi sifatida eng asosli xulosani toping.",
     ["O‘lka iqtisodiyoti metropoliya uchun xomashyo (ayniqsa paxta) yetkazib beruvchi hududga aylantirildi",
      "O‘lkada og‘ir sanoat jadal rivojlanib, Rossiyadan mustaqil iqtisodiyot shakllandi",
      "Mahalliy aholiga Rossiya fuqarolari bilan teng siyosiy huquqlar berildi",
      "Chor hukumati mahalliy maktab va madrasalarni moliyalashtirib, jadid maktablarini qo‘llab-quvvatladi"]),
    # 16
    (T, "Jadidchilik harakatiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) jadidlar «usuli savtiya» maktablarini ochgan;\n"
        "2) Behbudiy «Oyina» jurnalini Samarqandda chiqargan;\n"
        "3) Munavvar qori «Sadoi Turkiston» gazetasining muharriri bo‘lgan;\n"
        "4) jadidlar chor hukumatining paxta siyosatini qo‘llab-quvvatlagan;\n"
        "5) «Padarkush» dramasini Abdulla Avloniy yozgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 17
    (T, "1916-yilgi qo‘zg‘olonga oid noto‘g‘ri ma’lumotni toping.",
     ["Qo‘zg‘olonga Turkiston muxtoriyatining tugatilishi sabab bo‘lgan",
      "Qo‘zg‘olon Jizzax uyezdida eng kuchli tus olgan",
      "Qo‘zg‘olonga 25-iyun «mardikorlik» farmoni sabab bo‘lgan",
      "Qo‘zg‘olon chor qo‘shinlari tomonidan shafqatsiz bostirilgan"]),
    # 18
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Buxoro Xalq Sovet Respublikasining tuzilishi;\n2) Turkiston muxtoriyatining e’lon qilinishi;\n"
        "3) O‘zbekiston SSRning tuzilishi;\n4) Turkiston ASSRning tuzilishi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    # 19
    (T, "Statistik diagrammada O‘zbekiston SSRda paxta tayyorlash hajmi (mln tonna) berilgan. "
        "Diagramma ma’lumotlari asosida to‘g‘ri xulosani toping.",
     ["1980-yilda paxta tayyorlash 1940-yildagiga nisbatan 3 baravardan ko‘proq oshgan",
      "1960-yilda paxta tayyorlash 1980-yildagidan ko‘p bo‘lgan",
      "Paxta tayyorlash 1940–1980-yillarda kamayib borgan",
      "1950-yilda paxta tayyorlash 6 mln tonnadan oshgan"],
     ('bar', 'O‘zbekiston SSRda paxta tayyorlash (mln t)', [('1940', 1.4), ('1950', 2.2), ('1960', 2.8), ('1970', 4.5), ('1980', 6.2)])),
    # 20
    (T, "Ikkinchi jahon urushi yillarida O‘zbekistonga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Respublikaga yuzlab sanoat korxonalari evakuatsiya qilingan;\n"
        "2) Shoahmad Shomahmudov oilasi 14 nafar yetim bolani asrab olgan;\n"
        "3) Sobir Rahimov general-mayor unvoniga sazovor bo‘lgan;\n"
        "4) urush yillarida O‘zbekistonda paxta yetishtirish to‘xtatilgan;\n"
        "5) Farhod GESi 1970-yillarda qurilgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 21
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, matnni to‘ldiring.\n"
        "1991-yil … A … da O‘zbekiston Respublikasining davlat mustaqilligi e’lon qilindi. 1991-yil … B … da "
        "Prezident saylovi va referendum o‘tkazildi. 1992-yil … C … da Konstitutsiya qabul qilindi.\n"
        "1) 31-avgust\n2) 29-dekabr\n3) 8-dekabr\n4) 1-sentabr\n5) 2-mart",
     ["A-1, B-2, C-3", "A-4, B-2, C-3", "A-1, B-3, C-2", "A-1, B-2, C-5"]),
    # 22
    (T, "Qadimgi Sharq davlatlarini ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Qadimgi Misr\n2) Bobil\n3) Qadimgi Hindiston\n4) Qadimgi Xitoy\n"
        "a) Xeops piramidasi qurilgan;\nb) Hammurapi qonunlari yaratilgan;\nc) varna tizimi mavjud bo‘lgan;\nd) Buyuk Xitoy devori qurila boshlagan;\ne) Fermopil jangi bo‘lgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 23
    (T, "Qadimgi Rim tarixiga oid voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Spartak qo‘zg‘oloni;\n2) G‘arbiy Rim imperiyasining qulashi;\n3) Rimning Karfagen ustidan g‘alabasi (Punik urushlari);\n4) Oktavianning «Avgust» unvonini olishi.",
     ["3, 1, 4, 2", "1, 3, 4, 2", "3, 4, 1, 2", "3, 1, 2, 4"]),
    # 24
    (T, "O‘rta asrlar Yevropasiga oid to‘g‘ri ma’lumotni toping.",
     ["1215-yilda Angliyada «Erkinlikning buyuk xartiyasi» qabul qilingan",
      "800-yilda Xlodvig Rimda imperator toji kiygan",
      "1066-yilda Gastings jangida anglo-sakslar normannlarni yenggan",
      "Yuz yillik urush Ispaniya va Portugaliya o‘rtasida bo‘lgan"]),
    # 25
    (T, "Buyuk geografik kashfiyotlarning oqibati sifatida eng asosli xulosani toping.",
     ["Jahon savdo yo‘llari Atlantika okeaniga ko‘chib, Buyuk ipak yo‘lining ahamiyati pasaydi",
      "Yevropa davlatlari mustamlakalardan butunlay voz kechdi",
      "O‘rta Osiyo orqali o‘tuvchi karvon yo‘llarining ahamiyati keskin oshdi",
      "Amerikadagi tub aholi soni bir necha baravar ko‘paydi"]),
    # 26
    (T, "Yangi davr inqiloblarini ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Angliya inqilobi\n2) Fransiya inqilobi\n3) Shimoliy Amerikadagi mustaqillik urushi\n"
        "a) qirol Karl I qatl etilgan, Oliver Kromvel lord-protektor bo‘lgan;\n"
        "b) Bastiliya egallangan, «Inson va fuqaro huquqlari deklaratsiyasi» qabul qilingan;\n"
        "c) 1776-yilda Mustaqillik deklaratsiyasi qabul qilingan;\n"
        "d) Meydzi islohotlari boshlangan.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 27
    (T, "Germaniya va Italiyaning birlashuviga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Germaniya imperiyasi 1871-yilda Versal saroyida e’lon qilingan;\n"
        "2) Otto fon Bismark «temir kansler» nomini olgan;\n"
        "3) Juzeppe Garibaldi «Mingta qizil ko‘ylakli» yurishiga boshchilik qilgan;\n"
        "4) Italiyani birlashtirishga Napoleon Bonapart rahbarlik qilgan;\n"
        "5) Germaniyani birlashtirishga Avstriya rahbarlik qilgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 28
    (T, "Birinchi jahon urushining natijasi haqidagi eng asosli xulosani toping.",
     ["To‘rtta imperiya (Rossiya, Germaniya, Avstriya-Vengriya, Usmoniylar) qulab, Yevropa xaritasi o‘zgardi",
      "Germaniya o‘z hududini kengaytirib, Yevropadagi yetakchi davlatga aylandi",
      "Urushdan so‘ng BMT tashkil topdi",
      "Urush natijasida AQSH xalqaro siyosatdan butunlay chetlashdi va iqtisodiy inqirozga uchradi"]),
    # 29
    (T, "Ikkinchi jahon urushi davridagi anjumanlarni ular o‘tkazilgan joy bilan moslashtiring.\n"
        "1) 1943-yilgi konferensiya\n2) 1945-yil fevraldagi konferensiya\n3) 1945-yil iyul–avgustdagi konferensiya\n"
        "a) Tehron;\nb) Yalta;\nc) Potsdam;\nd) Myunxen.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-d, 2-b, 3-c"]),
    # 30
    (T, "«Sovuq urush» davriga oid to‘g‘ri ma’lumotni toping.",
     ["1961-yilda Berlin devori qurilgan, 1989-yilda u qulatilgan",
      "1962-yilda Vetnam raketa inqirozi sodir bo‘lgan",
      "NATO 1955-yilda SSSR tashabbusi bilan tuzilgan",
      "Varshava Shartnomasi Tashkiloti 1949-yilda AQSH tashabbusi bilan tuzilgan"]),
    # 31
    (T, "Mamlakatlarni ulardagi islohotlar bilan moslashtiring.\n"
        "1) Yaponiya (XIX asr)\n2) Usmoniylar imperiyasi (XIX asr)\n3) Xitoy (XX asr oxiri)\n4) SSSR (1985-yildan)\n"
        "a) Meydzi islohotlari;\nb) Tanzimot;\nc) Den Syaoping islohotlari;\nd) «Qayta qurish»;\ne) «Yangi yo‘l».",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 32
    (T, "O‘zbekiston Respublikasining xalqaro tashkilotlarga a’zo bo‘lishini xronologik ketma-ketlikda joylashtiring.\n"
        "1) Shanxay hamkorlik tashkiloti;\n2) Birlashgan Millatlar Tashkiloti;\n3) Turkiy kengash;\n4) YUNESKO.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    # 33
    (T, "A – «O‘zbekiston tarixiga oid», B – «Jahon tarixiga oid», C – «ikkalasiga ham oid» guruhlariga ko‘ra to‘g‘ri taqsimlangan javobni toping.\n"
        "1) 1865-yilda Toshkentning egallanishi;\n2) 1871-yilda Germaniya imperiyasining e’lon qilinishi;\n"
        "3) 1966-yilgi Toshkent deklaratsiyasi (Hindiston–Pokiston);\n4) 1945-yilda Potsdam konferensiyasi.",
     ["A-1; B-2, 4; C-3", "A-1, 3; B-2, 4; C-yo‘q", "A-1; B-2; C-3, 4", "A-3; B-2, 4; C-1"]),
    # 34
    (T, "Tarixiy manbalarni ularning turi bilan moslashtiring.\n"
        "1) «Boburnoma»\n2) Afrosiyob devoriy suratlari\n3) Mug‘ tog‘idan topilgan so‘g‘d hujjatlari\n4) Kushon tangalari\n"
        "a) memuar (yozma manba);\nb) tasviriy manba;\nc) arxiv hujjatlari (yozma manba);\nd) numizmatik manba.",
     ["1-a, 2-b, 3-c, 4-d", "1-c, 2-b, 3-a, 4-d", "1-a, 2-d, 3-c, 4-b", "1-b, 2-a, 3-c, 4-d"]),
    # 35
    (T, "Yangi O‘zbekistondagi islohotlarga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 2017–2021-yillarga mo‘ljallangan Harakatlar strategiyasi 5 ta ustuvor yo‘nalishdan iborat;\n"
        "2) 2022–2026-yillarga mo‘ljallangan Taraqqiyot strategiyasi 7 ta ustuvor yo‘nalishni o‘z ichiga oladi;\n"
        "3) 2023-yilda yangi tahrirdagi Konstitutsiya referendum orqali qabul qilingan;\n"
        "4) 2017-yilda milliy valyuta so‘m muomalaga kiritilgan;\n"
        "5) Oliy Majlis 2023-yildan ikki palatali parlamentga aylangan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 36
    (KS, "Kasb standartiga ko‘ra o‘qituvchining qaysi harakati o‘quvchilarning individual xususiyatlarini hisobga olishga misol bo‘ladi?",
     ["«Amir Temur saltanati» mavzusida o‘quvchilarga darajasiga qarab uch xil murakkablikdagi topshiriqlar berdi",
      "Barcha o‘quvchilarga bir xil topshiriq berib, bir xil vaqt ajratdi",
      "Faqat a’lochi o‘quvchilardan so‘rab, qolganlarini tinglovchi sifatida qoldirdi",
      "O‘quvchilarga mavzuni darslikdan ko‘chirib yozishni topshirdi"]),
    # 37
    (KS, "Baholash turlarini ularga oid misollar bilan moslashtiring.\n"
         "1) diagnostik baholash\n2) formativ (shakllantiruvchi) baholash\n3) summativ (yakuniy) baholash\n"
         "a) bo‘lim boshida o‘quvchilarning mavzu bo‘yicha dastlabki bilimini aniqlash uchun qisqa so‘rovnoma;\n"
         "b) dars davomida «svetofor» kartochkalari orqali tushunish darajasini aniqlash va izoh berish;\n"
         "c) chorak oxirida nazorat ishi o‘tkazib, baho qo‘yish;\n"
         "d) o‘quvchining darsga kechikkani uchun bahosini pasaytirish.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 38
    (KS, "SMART tamoyiliga ko‘ra to‘g‘ri tuzilgan dars maqsadini toping.",
     ["Dars oxirida o‘quvchilar 1916-yilgi qo‘zg‘olonning kamida uchta sababini manbalarga tayanib izohlay oladi",
      "O‘quvchilar 1916-yilgi qo‘zg‘olonni yaxshi bilib oladi",
      "O‘quvchilarda tarixga qiziqish uyg‘otiladi",
      "Mavzu to‘liq o‘tib bo‘linadi"]),
    # 39
    (KS, "O‘qituvchining kasbiy rivojlanish shakllarini ularga oid misollar bilan moslashtiring.\n"
         "1) o‘zaro dars kuzatuvi\n2) refleksiya\n3) metodik birlashma\n"
         "a) hamkasbi darsiga kirib, kelishilgan mezonlar asosida fikr-mulohaza bildirish;\n"
         "b) o‘tkazgan darsini tahlil qilib, kelgusida nimani o‘zgartirishini yozib borish;\n"
         "c) fan o‘qituvchilari yig‘ilishida tajriba almashish va metodik masalalarni muhokama qilish;\n"
         "d) ma’muriyat tomonidan jarima qo‘llash.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 40
    (KS, "Inklyuziv ta’lim tamoyiliga mos keladigan holatni toping.",
     ["Ko‘rishida muammosi bor o‘quvchi uchun tarixiy xaritalar kattalashtirilgan va bo‘rtma shaklda tayyorlandi",
      "Alohida ehtiyojli o‘quvchi sinfdan chiqarilib, kutubxonada mustaqil o‘qishga yuborildi",
      "Alohida ehtiyojli o‘quvchiga hech qanday topshiriq berilmadi",
      "Barcha o‘quvchilardan bir xil tezlikda yozish talab qilindi"]),
    # 41
    (PM, "Tarix darsida qo‘llangan metodlarni ularning nomi bilan moslashtiring.\n"
         "1) O‘quvchilar «Temur tuzuklari»dan parchani o‘qib, muallif nuqtayi nazarini aniqladi\n"
         "2) Sinf ikki guruhga bo‘linib, «Jadidchilik – islohotmi yoki inqilob?» mavzusida bahslashdi\n"
         "3) O‘quvchilar Amir Temur va uning zamondoshlari rolini ijro etib, «qurultoy» sahnasini o‘tkazdi\n"
         "4) Har bir guruh mavzuning bir qismini o‘rganib, so‘ng boshqa guruhlarga o‘rgatdi\n"
         "a) manba bilan ishlash;\nb) debat;\nc) rolli o‘yin;\nd) «Arra» (Jigsaw);\ne) «Aqliy hujum».",
     ["1-a, 2-b, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-e, 2-b, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    # 42
    (PM, "Pedagogik mahorat tarkibiy qismlarini ularga oid misollar bilan moslashtiring.\n"
         "1) pedagogik texnika\n2) pedagogik takt\n3) nutq madaniyati\n"
         "a) o‘qituvchi ovozi, mimika va imo-ishoralardan o‘rinli foydalanadi;\n"
         "b) o‘quvchining xatosini sinf oldida kamsitmasdan to‘g‘rilaydi;\n"
         "c) tarixiy atamalarni aniq, adabiy til me’yorlarida talaffuz qiladi;\n"
         "d) dars jadvalini tuzadi.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 43
    (PM, "Qaysi holatda o‘qituvchi muammoli ta’lim usulini qo‘llagan?",
     ["«Nima uchun Somoniylar davlati qudratli bo‘lsa-da, X asr oxirida qulab tushdi?» degan savol qo‘yib, o‘quvchilarni manbalar asosida javob izlashga undadi",
      "Mavzuni o‘zi bayon qilib, o‘quvchilarga konspekt yozdirdi",
      "O‘quvchilarga sanalarni yod olishni topshirdi",
      "Darslikdagi savollarga javoblarni doskaga yozib berdi"]),
    # 44
    (PM, "Ta’lim tamoyillarini ularga oid misollar bilan moslashtiring.\n"
         "1) izchillik va tizimlilik\n2) nazariyaning amaliyot bilan bog‘liqligi\n3) ilmiylik\n"
         "a) mavzular xronologik tartibda, oddiydan murakkabga qarab o‘rganildi;\n"
         "b) o‘quvchilar o‘z mahallasi tarixini o‘rganib, loyiha tayyorladi;\n"
         "c) darsda tasdiqlangan arxeologik va yozma manbalarga tayanildi;\n"
         "d) o‘qituvchi faqat o‘z shaxsiy taxminlariga tayanib dars o‘tdi.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 45
    (PM, "Darsda intizom buzilganda pedagogik jihatdan eng to‘g‘ri harakatni toping.",
     ["Darsni to‘xtatmay, intizomni buzayotgan o‘quvchi yoniga borib, unga ko‘z bilan ishora qilish va topshiriqqa jalb etish",
      "O‘quvchini butun sinf oldida baland ovozda koyish",
      "O‘quvchini dars oxirigacha sinfdan chiqarib yuborish",
      "Intizomni buzgan o‘quvchi tufayli butun sinfga past baho qo‘yish"]),
    # 46
    (KS, "Kasb standarti talablariga ko‘ra o‘qituvchining raqamli kompetensiyasiga oid to‘g‘ri fikrlarni aniqlang.\n"
         "1) elektron ta’lim resurslaridan dars maqsadiga mos holda foydalanish;\n"
         "2) o‘quvchilarga internetdagi ma’lumotlarning ishonchliligini tekshirishni o‘rgatish;\n"
         "3) shaxsiy ma’lumotlar xavfsizligiga rioya qilish;\n"
         "4) darsning butun vaqtini videoroliklarni ko‘rsatishga sarflash;\n"
         "5) o‘quvchilarning ijtimoiy tarmoqdagi shaxsiy sahifalarini ularning roziligisiz kuzatish.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 47
    (KS, "O‘quvchiga beriladigan qaysi qayta aloqa (fikr-mulohaza) samarali hisoblanadi?",
     ["«Insho rejasi aniq; sabab va oqibatlarni yaxshi ajratgansan. Keyingi safar har bir fikringni manbadan dalil bilan mustahkamla»",
      "«Yaxshi, 5 baho»",
      "«Yana ko‘p ishlashing kerak»",
      "«Avvalgisidan yomonroq»"]),
    # 48
    (KS, "Ota-onalar bilan hamkorlikning samarali shaklini toping.",
     ["O‘quvchining yutuq va qiyinchiliklari haqida muntazam individual suhbat o‘tkazib, uyda qo‘llab-quvvatlash bo‘yicha aniq tavsiyalar berish",
      "Faqat o‘quvchi muammo qilganda ota-onani maktabga chaqirish",
      "Ota-onalar yig‘ilishida o‘quvchilarning past baholarini ismma-ism o‘qib eshittirish",
      "Ota-onalar bilan aloqani faqat chorak oxirida kundalik orqali amalga oshirish"]),
    # 49
    (PM, "O‘quv mashg‘ulotlarini tashkil etish shakllarini ularga oid misollar bilan moslashtiring.\n"
         "1) ekskursiya\n2) seminar\n3) loyiha ishi\n"
         "a) o‘quvchilar o‘qituvchi bilan birga Samarqanddagi Afrosiyob muzeyiga bordi;\n"
         "b) o‘quvchilar oldindan tayyorlangan ma’ruzalarni sinfda taqdimot qilib, muhokama qildi;\n"
         "c) o‘quvchilar bir oy davomida «Bizning maktab tarixi» buklet-kitobini yaratdi;\n"
         "d) o‘quvchilar darslikdagi matnni ovoz chiqarib o‘qidi.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 50
    (KS, "Kasb standartiga ko‘ra xavfsiz va qo‘llab-quvvatlovchi ta’lim muhitini yaratishga qaratilgan to‘g‘ri harakatlarni aniqlang.\n"
         "1) sinf qoidalarini o‘quvchilar bilan birgalikda ishlab chiqish;\n"
         "2) bulling (tazyiq) holatlariga darhol va adolatli munosabat bildirish;\n"
         "3) har bir o‘quvchining fikrini hurmat qilish va xato qilishdan qo‘rqmaslik muhitini yaratish;\n"
         "4) o‘quvchilarni bir-biri bilan ochiq raqobatga undab, «eng yomon» o‘quvchini e’lon qilish;\n"
         "5) faqat yuqori natija ko‘rsatgan o‘quvchilarni rag‘batlantirish.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
]
