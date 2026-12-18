"""Attestatsiya namunasi · 6-variant (50 savol): 1–35 – tarix, 36–50 – kasb standarti va pedagogik mahorat.
Qolip att_y.py dagidek: (cat, matn, [TO‘G‘RI, xato, xato, xato], rasm?) – att_y.py VARIANTS ga ulanadi.
"""
T, PM, KS = 'Tarix', 'Pedagogik mahorat', 'Kasb standarti'

V6 = [
    # 1
    (T, "Qadimgi davlatlarni ularning poytaxtlari bilan moslashtiring.\n"
        "1) Ossuriya\n2) Qadimgi Misr (Yangi podsholik davri)\n3) Ahamoniylar davlati\n4) Bobil podsholigi\n"
        "a) Ninevia;\nb) Fiva;\nc) Persepol;\nd) Bobil;\ne) Karfagen.",
     ["1-a, 2-b, 3-c, 4-d", "1-d, 2-b, 3-c, 4-a", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-e, 4-d"]),
    # 2
    (T, "Qadimgi Olimpiya o‘yinlariga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) mil. avv. 776-yildan boshlab o‘tkazila boshlagan;\n"
        "2) Zevs sharafiga o‘tkazilgan;\n"
        "3) har to‘rt yilda bir marta o‘tkazilgan;\n"
        "4) musobaqalarda ayollar erkaklar bilan teng ishtirok etgan;\n"
        "5) o‘yinlar Sparta shahrida o‘tkazilgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 5", "1, 3, 4"]),
    # 3
    (T, "Surxondaryo viloyatidagi bronza davri yodgorliklari to‘g‘ri ko‘rsatilgan javobni aniqlang.",
     ["Sopollitepa va Jarqo‘ton", "Teshiktosh va Obirahmat", "Sarazm va Zamonbobo", "Afrosiyob va Ko‘ktepa"]),
    # 4
    (T, "Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.\n"
        "a) piramidalar qurilgan;\n"
        "b) davlat boshida fir’avn turgan;\n"
        "c) qog‘oz ixtiro qilingan;\n"
        "d) shimoldagi ko‘chmanchilardan himoyalanish uchun ulkan devor qurilgan;\n"
        "e) sivilizatsiya yirik daryo vodiysida vujudga kelgan.",
     ["I-a, b; II-c, d; III-e", "I-a; II-c, d; III-b, e", "I-a, b; II-c; III-d, e", "I-b; II-c, d; III-a, e"],
     ('venn', 'Qadimgi Misr', 'Qadimgi Xitoy')),
    # 5
    (T, "Mil. avv. 216-yilda Kanna jangida Rim qo‘shinini tor-mor etgan karfagenlik sarkardani aniqlang.",
     ["Gannibal", "Spartak", "Skipion Afrikanskiy", "Pirr"]),
    # 6
    (T, "VIII asr boshida arablarga qarshi kurashgan, Mug‘ tog‘idagi qal’adan topilgan hujjatlar bilan bog‘liq Panjikent hukmdorini aniqlang.",
     ["Devashtich", "Spitamen", "Tarxun", "Muqanna"]),
    # 7
    (T, "Allomalarni ularning faoliyati bilan moslashtiring.\n"
        "1) Imom Termiziy\n2) Abu Mansur Moturidiy\n3) Burhoniddin Marg‘inoniy\n4) Mahmud Zamaxshariy\n"
        "a) «Sunani Termiziy» hadislar to‘plami muallifi;\n"
        "b) Samarqandda kalom ilmidagi mashhur maktabga asos solgan;\n"
        "c) fiqhga oid «Hidoya» asarining muallifi;\n"
        "d) Qur’onning «Al-Kashshof» tafsiri muallifi;\n"
        "e) «Tib qonunlari» asari muallifi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 8
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) mo‘g‘ullarning O‘trorni qamal qilishi\n2) Qoraxoniylarning Buxoroni egallashi\n3) Dandanakan jangi\n"
        "4) Qatvon jangi\n5) Amir Temurning Balx qurultoyida oliy hukmdor deb e’lon qilinishi",
     ["2, 3, 4, 1, 5", "3, 2, 4, 1, 5", "2, 4, 3, 1, 5", "2, 3, 1, 4, 5"]),
    # 9
    (T, "XIV asr boshida Chig‘atoy ulusida pul va ma’muriy islohot o‘tkazgan, Nasaf yaqinida saroy (qarshi) qurdirgan xonni aniqlang.",
     ["Kebekxon", "Tarmashirinxon", "To‘xtamishxon", "Qozonxon"]),
    # 10
    (T, "1402-yilgi Anqara jangida Amir Temur qaysi hukmdorni asir olgan?",
     ["Usmonli sulton Boyazid I (Yildirim)", "Usmonli sulton Murod I", "Usmonli sulton Mehmed II", "Oltin O‘rda xoni To‘xtamish"]),
    # 11
    (T, "Temuriylar davri madaniyat namoyandalarini ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Kamoliddin Behzod\n2) Abdurazzoq Samarqandiy\n3) Ali Qushchi\n4) Lutfiy\n"
        "a) Hirot miniatura maktabining yirik namoyandasi;\n"
        "b) «Matla’i sa’dayn va majma’i bahrayn» tarixiy asarining muallifi;\n"
        "c) Ulug‘bek rasadxonasida ishlagan astronom, keyinchalik Istanbulga ketgan;\n"
        "d) «Gul va Navro‘z» dostonini yozgan shoir;\n"
        "e) «Zafarnoma» asarini yozgan tarixchi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-e, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    # 12
    (T, "Boburiylarni ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Zahiriddin Muhammad Bobur\n2) Akbar\n3) Shoh Jahon\n4) Humoyun\n"
        "a) 1526-yilda Panipat jangida Ibrohim Lodiyni yenggan;\n"
        "b) «Sulhi kull» (umumiy murosa) siyosatini olib borgan;\n"
        "c) Agrada Tojmahal maqbarasini qurdirgan;\n"
        "d) Sher Shoh Suriydan yengilib, Eronga ketgan, keyinroq taxtni qaytarib olgan;\n"
        "e) 1402-yilda Anqara jangida g‘alaba qozongan.",
     ["1-a, 2-b, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-d, 2-b, 3-c, 4-a", "1-a, 2-b, 3-c, 4-e"]),
    # 13
    (T, "XV asr oxirida yevropaliklarning Hindistonga yangi dengiz yo‘llarini izlashining asosiy sababini aniqlang.",
     ["Usmonlilar Sharqqa olib boruvchi savdo yo‘llarini nazorat qilib, Sharq mollari qimmatlashgani",
      "Yevropada qog‘oz ixtiro qilingani",
      "Amerika qit’asi allaqachon kashf etilib, mustamlakaga aylantirilgani",
      "Buyuk ipak yo‘li orqali savdo yangi boshlangani"]),
    # 14
    (T, "Ixtirochilarni ularning ixtirolari bilan moslashtiring.\n"
        "1) Jeyms Uatt\n2) Jorj Stefenson\n3) Edmund Kartrayt\n4) Robert Fulton\n"
        "a) universal bug‘ mashinasi;\nb) parovoz;\nc) mexanik to‘quv dastgohi;\nd) paroxod;\ne) telegraf apparati.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 15
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1789-yil 14-iyulda Parijda … A … qal’a-qamoqxonasi egallandi. 1792-yilda Fransiya … B … deb e’lon qilindi. "
        "1793-yilda … C … boshchiligidagi yakobinchilar diktaturasi o‘rnatildi.\n"
        "1) Bastiliya\n2) respublika\n3) Maksimilian Robespyer\n4) imperiya\n5) Napoleon Bonapart\n6) Versal",
     ["A-1, B-2, C-3", "A-6, B-2, C-3", "A-1, B-4, C-3", "A-1, B-2, C-5"]),
    # 16
    (T, "To‘g‘ri moslashtirilgan javobni aniqlang. (A – Italiyaning birlashishi; B – Germaniyaning birlashishi; C – har ikkalasi uchun umumiy)\n"
        "1) Otto fon Bismarkning «temir va qon» siyosati;\n"
        "2) Juzeppe Garibaldining «Mingtalik» yurishi;\n"
        "3) Prussiya yetakchilik qilgan;\n"
        "4) Sardiniya (Pyemont) qirolligi yetakchilik qilgan;\n"
        "5) XIX asrning ikkinchi yarmida yakunlangan;\n"
        "6) Avstriya bilan urushlar orqali amalga oshirilgan.",
     ["A-2, 4; B-1, 3; C-5, 6", "A-1, 4; B-2, 3; C-5, 6", "A-2, 3; B-1, 4; C-5, 6", "A-2, 4; B-1, 5; C-3, 6"]),
    # 17
    (T, "Qo‘qon xoni Umarxonning rafiqasi bo‘lgan, «Komila» va «Maknuna» taxalluslari bilan ham she’rlar yozgan shoirani aniqlang.",
     ["Nodira", "Uvaysiy", "Mahzuna", "Dilshodi Barno"]),
    # 18
    (T, "Xaritada raqamlar bilan belgilangan shaharlarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) 1 raqami bilan belgilangan shahar\n2) 2 raqami bilan belgilangan shahar\n3) 3 raqami bilan belgilangan shahar\n"
        "a) 1219-yilda mo‘g‘ul bosqinining ilk zarbasiga uchragan, hokimi G‘oyirxon bo‘lgan;\n"
        "b) 1220-yilda Chingizxon tomonidan egallanib, yondirib yuborilgan, Somoniylar poytaxti bo‘lgan;\n"
        "c) Xorazmshohlar poytaxti, 1221-yilda mo‘g‘ullar to‘g‘onni buzib, suv bostirgan;\n"
        "d) Qoraxoniylarning poytaxti Bolasog‘un.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"],
     ('map', [56, 37, 72, 45], [('1', 68.31, 42.85), ('2', 64.42, 39.77), ('3', 59.15, 42.33)])),
    # 19
    (T, "1892-yilda Toshkentda vabo kasalligi tarqalgan paytda mustamlaka ma’muriyatining qo‘pol choralariga qarshi ko‘tarilgan qo‘zg‘olon qanday nom bilan tarixga kirgan?",
     ["«Vabo isyoni»", "Andijon qo‘zg‘oloni", "Jizzax qo‘zg‘oloni", "«Mardikorlik qo‘zg‘oloni»"]),
    # 20
    (T, "1920–1924-yillarda Buxoro Xalq Sovet Respublikasi hukumati – Xalq Nozirlar Kengashini boshqargan shaxsni aniqlang.",
     ["Fayzulla Xo‘jayev", "Abdurauf Fitrat", "Akmal Ikromov", "Sharof Rashidov"]),
    # 21
    (T, "Birinchi jahon urushida qatnashgan davlatlarni ular tarkibiga kirgan harbiy-siyosiy bloklar bilan moslashtiring. "
        "(A – Antanta; B – To‘rtlar ittifoqi)\n"
        "1) Buyuk Britaniya\n2) Germaniya\n3) Fransiya\n4) Avstriya-Vengriya\n5) Rossiya\n6) Usmonli imperiyasi",
     ["A-1, 3, 5; B-2, 4, 6", "A-1, 2, 5; B-3, 4, 6", "A-1, 3, 6; B-2, 4, 5", "A-3, 5, 6; B-1, 2, 4"]),
    # 22
    (T, "Siyosiy arboblarni ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Benito Mussolini\n2) Adolf Gitler\n3) Fransisko Franko\n4) Iosif Stalin\n"
        "a) 1922-yilgi «Rimga yurish»dan so‘ng hukumat boshlig‘i bo‘lgan;\n"
        "b) 1933-yilda Germaniya reyxskansleri etib tayinlangan;\n"
        "c) 1936–1939-yillardagi fuqarolar urushidan so‘ng Ispaniyada diktatura o‘rnatgan;\n"
        "d) uning davrida SSSRda 1937–1938-yillarda ommaviy qatag‘onlar o‘tkazilgan;\n"
        "e) 1945-yilda AQSH prezidenti bo‘lgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 23
    (T, "Urushdan keyingi Germaniya taqdiri hal etilgan, 1945-yil iyul–avgustda bo‘lib o‘tgan ittifoqchilar konferensiyasini aniqlang.",
     ["Potsdam konferensiyasi", "Tehron konferensiyasi", "Yalta konferensiyasi", "Myunxen konferensiyasi"]),
    # 24
    (T, "1939-yilda xalq hashari yo‘li bilan 45 kunda qazilgan, uzunligi 270 km ga yaqin bo‘lgan kanalni aniqlang.",
     ["Katta Farg‘ona kanali", "Shimoliy Farg‘ona kanali", "Amu-Buxoro kanali", "Qarshi magistral kanali"]),
    # 25
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Koreya urushining boshlanishi\n2) Karib inqirozi\n3) Berlin devorining qurilishi\n"
        "4) Saygonning egallanishi va Vyetnam urushining tugashi\n5) NATOning tuzilishi",
     ["5, 1, 3, 2, 4", "1, 5, 3, 2, 4", "5, 1, 2, 3, 4", "5, 3, 1, 2, 4"]),
    # 26
    (T, "17 ta Afrika davlati mustaqillikka erishgani uchun tarixda «Afrika yili» deb atalgan yilni aniqlang.",
     ["1960-yil", "1945-yil", "1957-yil", "1975-yil"]),
    # 27
    (T, "Toshkentda kuchli zilzila sodir bo‘lgan sanani aniqlang.",
     ["1966-yil 26-aprel", "1966-yil 9-may", "1986-yil 26-aprel", "1948-yil 6-oktabr"]),
    # 28
    (T, "Sanalarni ularda sodir bo‘lgan voqealar bilan moslashtiring.\n"
        "1) 1992-yil 8-dekabr\n2) 1992-yil 2-mart\n3) 1994-yil 1-iyul\n4) 1991-yil 31-avgust\n"
        "a) O‘zbekiston Respublikasi Konstitutsiyasi qabul qilindi;\n"
        "b) O‘zbekiston BMTga a’zo bo‘ldi;\n"
        "c) so‘m yagona to‘lov vositasi sifatida muomalaga kiritildi;\n"
        "d) O‘zbekiston davlat mustaqilligi e’lon qilindi;\n"
        "e) O‘zbekiston Davlat gerbi qabul qilindi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-e, 4-d", "1-e, 2-b, 3-c, 4-d"]),
    # 29
    (T, "2001-yil 11-sentabr teraktlaridan so‘ng AQSH va uning ittifoqchilari qaysi mamlakatda harbiy amaliyot boshlagan?",
     ["Afg‘oniston", "Iroq", "Liviya", "Suriya"]),
    # 30
    (T, "Yevropa Ittifoqi tarkibidan chiqqan birinchi davlatni aniqlang.",
     ["Buyuk Britaniya", "Norvegiya", "Gretsiya", "Shveytsariya"]),
    # 31
    (T, "«Osiyo yo‘lbarslari» deb atalgan yangi industrial mamlakatlarning birinchi avlodi to‘g‘ri ko‘rsatilgan javobni aniqlang.",
     ["Janubiy Koreya, Tayvan, Singapur, Gonkong", "Yaponiya, Xitoy, Hindiston, Indoneziya",
      "Malayziya, Tailand, Filippin, Vyetnam", "Janubiy Koreya, Yaponiya, Xitoy, Mo‘g‘uliston"]),
    # 32
    (T, "1403–1406-yillarda Kastiliya qiroli Genrix III tomonidan Amir Temur saroyiga yuborilgan, Samarqand haqida qimmatli "
        "kundalik qoldirgan elchini aniqlang.",
     ["Rui Gonsales de Klavixo", "Marko Polo", "Ibn Battuta", "Afanasiy Nikitin"]),
    # 33
    (T, "1757-yilgi Plassi jangining natijasini aniqlang.",
     ["Ost-Indiya kompaniyasi Bengaliyani egallab, Hindistonni mustamlakaga aylantirish boshlandi",
      "Hindiston Buyuk Britaniyadan mustaqillikka erishdi",
      "Boburiylar davlatiga asos solindi",
      "Sipohiylar qo‘zg‘oloni boshlandi"]),
    # 34
    (T, "O‘zbekiston SSR tarixiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 1924-yilda tuzilganda poytaxti Samarqand bo‘lgan;\n"
        "2) 1930-yilda poytaxt Toshkentga ko‘chirilgan;\n"
        "3) 1929-yilda Tojikiston ittifoqdosh respublikaga aylantirilib, O‘zbekiston SSR tarkibidan chiqarilgan;\n"
        "4) 1936-yilda Qoraqalpog‘iston ASSR O‘zbekiston SSR tarkibiga kiritilgan;\n"
        "5) O‘zbekiston SSR 1945-yilda tuzilgan.",
     ["1, 2, 3, 4", "1, 2, 5", "2, 3, 5", "1, 3, 4, 5"]),
    # 35
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1939-yil 1-sentabrda Germaniya … A … ga hujum qildi. 1941-yil 22-iyunda … B … . 1945-yil 8-mayda Germaniya "
        "… C … imzoladi.\n"
        "1) Polsha\n2) Germaniya SSSRga hujum qildi\n3) so‘zsiz taslim bo‘lish aktini\n4) Fransiya\n"
        "5) Versal shartnomasini\n6) Myunxen kelishuvini",
     ["A-1, B-2, C-3", "A-4, B-2, C-3", "A-1, B-2, C-5", "A-1, B-2, C-6"]),
    # 36
    (KS, "BMT Bosh Assambleyasi Bola huquqlari to‘g‘risidagi konvensiyani qaysi yili qabul qilgan?",
     ["1989-yilda", "1948-yilda", "1959-yilda", "1992-yilda"]),
    # 37
    (PM, "«Oddiydan murakkabga, ma’lumdan noma’lumga» qoidasi qaysi didaktik tamoyilga tegishli?",
     ["Tizimlilik va izchillik", "Ko‘rgazmalilik", "Onglilik va faollik", "Bilimlarning mustahkamligi"]),
    # 38
    (PM, "Ta’lim va o‘qitish nazariyasini o‘rganadigan pedagogika bo‘limi qanday ataladi?",
     ["Didaktika", "Xususiy metodika", "Tarbiya nazariyasi", "Pedagogik psixologiya"]),
    # 39
    (KS, "Darsga kayfiyati tushib kelgan o‘quvchiga nisbatan o‘qituvchining emotsional intellektini namoyon etuvchi harakatni aniqlang.",
     ["O‘quvchining holatini sezib, tanaffusda xayrixohlik bilan suhbatlashish va yordam taklif qilish",
      "O‘quvchini darhol doskaga chaqirib so‘rash",
      "Uning holatiga e’tibor bermaslik",
      "Sinf oldida «yuzingni och» deb tanbeh berish"]),
    # 40
    (PM, "Loyiha metodi bosqichlarining to‘g‘ri ketma-ketligini aniqlang.\n"
         "1) loyiha natijasini taqdim etish\n2) maqsad va muammoni aniqlash\n3) loyihani bajarish\n"
         "4) natijani baholash va refleksiya\n5) ish rejasini tuzish",
     ["2, 5, 3, 1, 4", "5, 2, 3, 1, 4", "2, 3, 5, 1, 4", "2, 5, 1, 3, 4"]),
    # 41
    (PM, "Interfaol metodlarni ularning mazmuni bilan moslashtiring.\n"
         "1) «Debat»\n2) «Rolli o‘yin»\n3) «Aqliy hujum»\n"
         "a) qarama-qarshi pozitsiyalarni dalillar bilan himoya qilish;\n"
         "b) tarixiy shaxs nomidan so‘zlab, vaziyatni sahnalashtirish;\n"
         "c) qisqa vaqtda tanqidsiz ko‘p g‘oya to‘plash;\n"
         "d) tushunchani besh qatorda ta’riflash.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 42
    (KS, "Test topshirig‘ining validligi (yaroqliligi) deganda nima tushuniladi?",
     ["Topshiriq aynan o‘lchanishi kerak bo‘lgan bilim va ko‘nikmani o‘lchay olishi",
      "Test qayta o‘tkazilganda natijalarning barqaror chiqishi",
      "Test savollarining ko‘pligi",
      "Testning qisqa vaqtda tekshirilishi"]),
    # 43
    (PM, "L. S. Vigotskiyning «yaqin rivojlanish zonasi» tushunchasi to‘g‘ri ifodalangan javobni aniqlang.",
     ["O‘quvchi mustaqil bajara olmaydigan, ammo kattalar yoki tengdoshlar yordamida bajara oladigan vazifalar sohasi",
      "O‘quvchi allaqachon mustaqil bajara oladigan vazifalar sohasi",
      "O‘quvchi hech qachon bajara olmaydigan vazifalar",
      "Maktab binosiga yaqin joylashgan o‘quv maskanlari"]),
    # 44
    (KS, "Diagrammada 30 nafar o‘quvchi ishtirok etgan «Qaysi dars shakli sizga ko‘proq yoqadi?» so‘rovnomasi natijalari berilgan. "
         "Eng asosli xulosani aniqlang.",
     ["O‘quvchilarning ko‘pchiligi faol (interfaol) ish shakllarini afzal ko‘radi, ma’ruza eng kam tanlangan",
      "O‘quvchilarning ko‘pchiligi ma’ruzani afzal ko‘radi",
      "Barcha shakllar bir xil tanlangan",
      "Loyiha ishi eng ko‘p tanlangan"],
     ('bar', 'So‘rovnoma natijalari (o‘quvchilar soni)',
      [('Guruhda ishlash', 12), ('Ma’ruza', 3), ('Didaktik o‘yin', 9), ('Loyiha', 6)])),
    # 45
    (PM, "Lingvistik, mantiqiy-matematik, fazoviy, musiqiy va boshqa intellekt turlari mavjudligi haqidagi «ko‘p intellekt» nazariyasi muallifini aniqlang.",
     ["Govard Gardner", "Benjamin Blum", "Jan Piaje", "Lev Vigotskiy"]),
    # 46
    (KS, "Dars kuzatuvi va tahlilida e’tibor qaratiladigan ko‘rsatkichlarni aniqlang.\n"
         "1) dars maqsadiga erishilganlik darajasi;\n"
         "2) o‘quvchilarning faolligi va ishtiroki;\n"
         "3) dars vaqtining to‘g‘ri taqsimlanishi;\n"
         "4) o‘qituvchi kiyimining qaysi brendga mansubligi;\n"
         "5) sinfdagi partalarning rangi.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 47
    (KS, "Uyga vazifaning eng samarali shakli qaysi?",
     ["Turli darajadagi tanlov topshiriqlari, jumladan oila a’zolaridan og‘zaki tarix (xotiralar) yozib olish",
      "Darslikdagi mavzuni so‘zma-so‘z ko‘chirib yozish",
      "Barcha o‘quvchilarga bir xil, hajmi katta topshiriq berish",
      "Uyga vazifani umuman bermaslik va tekshirmaslik"]),
    # 48
    (KS, "O‘qituvchi taqdimotida internetdan olingan rasm va matnlardan foydalanmoqda. Mualliflik huquqiga rioya qilishning to‘g‘ri yo‘lini aniqlang.",
     ["Erkin foydalanish litsenziyasi bor materiallarni tanlab, manbasini ko‘rsatish",
      "Istalgan materialni manbasiz o‘z ishi sifatida taqdim etish",
      "Rasmdagi muallif belgisini o‘chirib foydalanish",
      "Boshqa o‘qituvchining taqdimotini o‘z nomi bilan tanlovga yuborish"]),
    # 49
    (PM, "O‘qituvchining shaxsiy o‘rnagi orqali o‘quvchilarga ta’sir ko‘rsatish qaysi tarbiya metodiga kiradi?",
     ["Ibrat (namuna) metodi", "Jazolash metodi", "Musobaqa metodi", "Mashq metodi"]),
    # 50
    (KS, "Sinfda eshitish qobiliyati zaif o‘quvchi bor. Inklyuziv yondashuvga mos harakatni aniqlang.",
     ["Uni oldingi partaga o‘tkazib, ko‘rgazmali materiallar va yozma ko‘rsatmalardan ko‘proq foydalanish",
      "Uni guruh ishlaridan ozod qilish",
      "Unga faqat yozma topshiriqlar berib, darsda e’tibor bermaslik",
      "Uni boshqa maktabga o‘tkazishni talab qilish"]),
]
