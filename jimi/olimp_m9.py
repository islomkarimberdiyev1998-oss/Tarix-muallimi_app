"""Olimpiada mashq variantlari – 9-sinf, faqat YANGI darsliklar asosida:
Jahon tarixi (XVI – XIX asrning 70-yillari) va O‘zbekiston tarixi (XVI – XIX asrning birinchi yarmi).
Har savol: (matn, [TO‘G‘RI, xato, xato, xato]) – variantlar olimp.py da aralashtiriladi.
Rasm: ('venn', 'I nomi', 'II nomi') yoki ('map', hudud, uzunlik, kenglik) – yulduzcha bilan.
Ball: 1–10 – 1,3; 11–25 – 2,4; 26–40 – 3,4 (jami 100).
"""

V = []

# ===================== 9-sinf · Mashq varianti 1 =====================
V.append(('ol9v2', 9, '9-sinf · Mashq varianti 1 (yangi darslik)', [
    ("Movarounnahrda Shayboniylar davlatiga asos solgan hukmdor kim?",
     ["Muhammad Shayboniyxon", "Abulxayrxon", "Ubaydullaxon", "Abdullaxon II"]),
    ("Buxoroda mang‘itlar sulolasi hukmronligi qaysi yildan boshlangan?",
     ["1756-yildan", "1740-yildan", "1709-yildan", "1785-yildan"]),
    ("Qo‘qon xonligiga asos solgan shaxs kim?",
     ["Shohruxbiy", "Olimxon", "Norbo‘tabiy", "Umarxon"]),
    ("1598-yildan Xiva xonligining poytaxti bo‘lgan shahar qaysi?",
     ["Xiva", "Urganch", "Vazir", "Kat"]),
    ("Yevropadan Hindistonga dengiz yo‘lini ochgan sayyoh kim?",
     ["Vasko da Gama", "Xristofor Kolumb", "Fernan Magellan", "Bartolomeu Dias"]),
    ("Fransiyada Bastiliya qal’asi qachon egallangan?",
     ["1789-yil 14-iyulda", "1793-yil 21-yanvarda", "1799-yil 9-noyabrda", "1804-yil 2-dekabrda"]),
    ("AQSH Mustaqillik deklaratsiyasi qachon qabul qilingan?",
     ["1776-yil 4-iyulda", "1783-yil 3-sentabrda", "1787-yil 17-sentabrda", "1789-yil 30-aprelda"]),
    ("«Davlat – bu men!» iborasi qaysi Fransiya qiroliga nisbat beriladi?",
     ["Lyudovik XIV", "Lyudovik XVI", "Genrix IV", "Lyudovik XIII"]),
    ("Hindistonda Boburiylar imperiyasiga qaysi yili asos solingan?",
     ["1526-yilda", "1504-yilda", "1556-yilda", "1498-yilda"]),
    ("«Abdullanoma» («Sharafnomayi shohiy») asarining muallifi kim?",
     ["Hofiz Tanish Buxoriy", "Abulg‘ozi Bahodirxon", "Muhammad Yusuf Munshiy", "Mirzo Olim Mushrif"]),
    # ---- 11–25: 2,4 ball ----
    ("1512-yilgi G‘ijduvon jangida Ubaydullaxon qaysi sarkarda qo‘shinini tor-mor etgan?",
     ["Najmi Soniy", "Shoh Ismoil I", "Humoyun", "Shoh Abbos I"]),
    ("Samarqanddagi Registon maydonida Sherdor va Tillakori madrasalarini qurdirgan shaxs kim?",
     ["Yalangto‘shbiy Bahodir", "Nodir devonbegi", "Qulbobo Ko‘kaldosh", "Imomqulixon"]),
    ("Eron hukmdori Nodirshoh Buxoro va Xivani qaysi yili o‘ziga bo‘ysundirgan?",
     ["1740-yilda", "1747-yilda", "1736-yilda", "1756-yilda"]),
    ("Qo‘ng‘irotlar sulolasidan birinchi bo‘lib rasman xon unvonini olgan hukmdor kim?",
     ["Eltuzarxon", "Muhammad Aminbiy", "Muhammad Rahimxon I", "Olloqulixon"]),
    ("Toshkentni Qo‘qon xonligiga qo‘shib olgan hukmdor kim?",
     ["Olimxon", "Norbo‘tabiy", "Umarxon", "Madalixon"]),
    ("Xiva xoni Abulg‘ozi Bahodirxon qalamiga mansub asarni toping.",
     ["«Shajarayi turk»", "«Firdavs ul-iqbol»", "«Abdullanoma»", "«Muntaxab ut-tavorix»"]),
    ("«Amiriy» taxallusi bilan she’rlar yozgan, Qo‘qonda adabiy muhitni rivojlantirgan xon kim?",
     ["Umarxon", "Olimxon", "Xudoyorxon", "Madalixon"]),
    ("Germaniyani «temir va qon» bilan birlashtirgan, «temir kansler» deb nom olgan davlat arbobi kim?",
     ["Otto fon Bismark", "Kamillo Kavur", "Klemens Metternix", "Vilgelm I"]),
    ("Italiyani birlashtirishda «Mingta qizil ko‘ylakli» yurishiga boshchilik qilgan shaxs kim?",
     ["Juzeppe Garibaldi", "Kamillo Kavur", "Juzeppe Madzini", "Viktor Emmanuil II"]),
    ("AQSHda fuqarolar urushi yillarida (1861–1865) prezident bo‘lgan va qullikni bekor qilgan shaxs kim?",
     ["Avraam Linkoln", "Jorj Vashington", "Tomas Jefferson", "Uliss Grant"]),
    ("Yaponiyada Meydzi islohotlari qaysi yili boshlangan?",
     ["1868-yilda", "1853-yilda", "1889-yilda", "1905-yilda"]),
    ("Birinchi «afyun urushi» (1840–1842) natijasida Xitoy Buyuk Britaniyaga qaysi hududni berishga majbur bo‘lgan?",
     ["Gonkong orolini", "Makao yarimorolini", "Tayvan orolini", "Koreya yarimorolini"]),
    ("Rossiya qaysi yili imperiya deb e’lon qilingan?",
     ["1721-yilda", "1703-yilda", "1709-yilda", "1762-yilda"]),
    ("Agradagi Toj Mahal maqbarasini qurdirgan boburiy hukmdor kim?",
     ["Shoh Jahon", "Akbarshoh", "Jahongir", "Avrangzeb"]),
    ("Lotin Amerikasida birinchi bo‘lib mustaqillikka erishgan davlat qaysi?",
     ["Gaiti", "Meksika", "Braziliya", "Argentina"]),
    # ---- 26–40: 3,4 ball ----
    ("Shayboniy hukmdorlarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Muhammad Shayboniyxon; 2. Ubaydullaxon; 3. Abdullaxon II.\n"
     "a) 1512-yilda G‘ijduvon jangida g‘alaba qozongan;\n"
     "b) 1510-yilda Marv yaqinidagi jangda halok bo‘lgan;\n"
     "c) faoliyati «Abdullanoma» asarida yoritilgan.",
     ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-c, 2-a, 3-b"]),
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Nodirshohning Buxoroga yurishi;\n2. mang‘itlar hukmronligining boshlanishi;\n"
     "3. Qo‘qon xonligining tashkil topishi;\n4. Ashtarxoniylarning hokimiyatga kelishi.",
     ["4, 3, 1, 2", "3, 4, 1, 2", "4, 1, 3, 2", "4, 3, 2, 1"]),
    ("Qo‘qon xonligiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. Xonlikka ming urug‘idan bo‘lgan Shohruxbiy asos solgan;\n"
     "2. Umarxon davrida Nodira, Uvaysiy kabi shoiralar ijod qilgan;\n"
     "3. Xonlikning poytaxti Namangan shahri bo‘lgan;\n"
     "4. Xudoyorxon Qo‘qonda O‘rda (xon saroyi) qurdirgan;\n"
     "5. 1842-yilda Buxoro amiri Nasrulloxon Qo‘qonni egallab, Madalixonni qatl ettirgan.",
     ["1, 2, 4, 5", "1, 3, 4", "2, 3, 5", "1, 2, 3"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) 1500-yilda Samarqandni egallagan;\n"
     "b) 1510-yilda Marv yaqinidagi jangda halok bo‘lgan;\n"
     "c) Shayboniylar sulolasi vakili;\n"
     "d) faoliyati «Abdullanoma» asarida tasvirlangan;\n"
     "e) Xorazmni bo‘ysundirib, davlat hududini eng keng chegaralarga yetkazgan.",
     ["I-a,b; II-d,e; III-c", "I-a,d; II-b,e; III-c", "I-a,b; II-c,e; III-d", "I-b,c; II-d,e; III-a"],
     ('venn', 'Shayboniyxon', 'Abdullaxon II')),
    ("Napoleon Bonapart faoliyatiga oid voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Vaterloo jangi;\n2. Napoleonning imperator deb e’lon qilinishi;\n3. Austerlits jangi;\n4. Rossiyaga yurish.",
     ["2, 3, 4, 1", "3, 2, 4, 1", "2, 4, 3, 1", "2, 3, 1, 4"]),
    ("Ma’rifatparvarlarni ularning asarlari bilan moslashtiring.\n"
     "1. Sharl Monteskye; 2. Jan-Jak Russo; 3. Volter; 4. Jon Lokk.\n"
     "a) «Qonunlar ruhi haqida»; b) «Ijtimoiy shartnoma haqida»; c) «Kandid»; d) «Davlat boshqaruvi haqida ikki risola».",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-c, 3-b, 4-d"]),
    ("Xivadagi Toshhovli saroyi qaysi xon davrida qurilgan?",
     ["Olloqulixon", "Muhammad Rahimxon I", "Eltuzarxon", "Abulg‘ozixon"]),
    ("«Amiri ma’sum» laqabi bilan tanilgan, «amir» unvonini olgan mang‘it hukmdori kim?",
     ["Amir Shohmurod", "Amir Haydar", "Amir Nasrulloxon", "Muhammad Rahimbiy"]),
    ("Usmoniylar imperiyasiga oid ma’lumotlarning to‘g‘ri yoki noto‘g‘riligini aniqlang.\n"
     "1. Sulaymon Qonuniy 1529-yilda Venani qamal qilgan.\n"
     "2. 1683-yilda Vena ostonasidagi jangda usmoniylar g‘alaba qozongan.\n"
     "3. 1839-yilda Tanzimot islohotlari boshlangan.",
     ["to‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, noto‘g‘ri", "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("«Davlat – hukmdor – voqea» mos berilgan javobni toping.",
     ["Rossiya – Aleksandr II – 1861-yilda krepostnoylik huquqi bekor qilindi",
      "Angliya – Yelizaveta I – «Shonli inqilob» amalga oshirildi",
      "Fransiya – Lyudovik XVI – Nant edikti chiqarildi",
      "Prussiya – Fridrix II – Versalda Germaniya imperiyasi e’lon qilindi"]),
    ("Ixtirochilarni ularning ixtirolari bilan moslashtiring.\n"
     "1. Jeyms Xargrivs; 2. Jeyms Uatt; 3. Jorj Stefenson; 4. Edmund Kartrayt.\n"
     "a) «Jenni» yigiruv mashinasi; b) universal bug‘ mashinasi; c) parovoz; d) mexanik to‘quv dastgohi.",
     ["1-a, 2-b, 3-c, 4-d", "1-d, 2-b, 3-c, 4-a", "1-a, 2-c, 3-b, 4-d", "1-b, 2-a, 3-c, 4-d"]),
    ("Hindiston tarixiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. 1757-yilda Plassi jangidan so‘ng inglizlar Bengaliyani egallagan;\n"
     "2. 1857–1859-yillarda sipohiylar qo‘zg‘oloni bo‘lgan;\n"
     "3. 1858-yilda Ost-Indiya kompaniyasi tugatilgan;\n"
     "4. 1526-yilda Akbarshoh Panipat jangida g‘alaba qozongan;\n"
     "5. Shoh Jahon «Din-i ilohiy» ta’limotini joriy etgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 5", "1, 2, 4"]),
    ("Buxoro xonligidagi mansablarni ularning vazifalari bilan moslashtiring.\n"
     "1. qo‘shbegi; 2. qozikalon; 3. devonbegi; 4. mirob.\n"
     "a) bosh vazir; b) oliy qozi; c) moliya va soliq ishlari; d) suv taqsimoti nazorati.",
     ["1-a, 2-b, 3-c, 4-d", "1-c, 2-b, 3-a, 4-d", "1-a, 2-d, 3-c, 4-b", "1-b, 2-a, 3-c, 4-d"]),
    ("Lotin Amerikasi mustaqillik kurashi rahbarlarini ular faoliyat yuritgan hududlar bilan moslashtiring.\n"
     "1. Simon Bolivar; 2. Xose de San-Martin; 3. Migel Idalgo; 4. Tussen-Luvertyur.\n"
     "a) Venesuela va Kolumbiya; b) Argentina va Chili; c) Meksika; d) Gaiti.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-c, 2-b, 3-a, 4-d"]),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1871-yilda Versal saroyida imperiya deb e’lon qilingan",
      "1861-yilda krepostnoylik huquqini bekor qilgan",
      "1868-yilda Meydzi islohotlarini boshlagan",
      "1688-yilda «Shonli inqilob»ni boshidan kechirgan"],
     ('map', 'europe', 13.4, 52.5)),
]))

# ===================== 9-sinf · Mashq varianti 2 =====================
V.append(('ol9v3', 9, '9-sinf · Mashq varianti 2 (yangi darslik)', [
    ("Birinchi dunyo bo‘ylab suzib chiqish (1519–1522) qaysi dengizchi ekspeditsiyasi tomonidan amalga oshirilgan?",
     ["Fernan Magellan", "Vasko da Gama", "Xristofor Kolumb", "Jeyms Kuk"]),
    ("Amerika qit’asi qaysi sayyohning nomi bilan atalgan?",
     ["Amerigo Vespuchchi", "Xristofor Kolumb", "Fernan Kortes", "Fransisko Pisarro"]),
    ("Buxorodagi Labi hovuz ansamblini barpo ettirgan shaxs kim?",
     ["Nodir devonbegi", "Yalangto‘shbiy Bahodir", "Qulbobo Ko‘kaldosh", "Abdulazizxon"]),
    ("Qo‘qon xonligi qaysi hududda tashkil topgan?",
     ["Farg‘ona vodiysida", "Zarafshon vodiysida", "Xorazm vohasida", "Surxon vohasida"]),
    ("AQSHning birinchi prezidenti kim bo‘lgan?",
     ["Jorj Vashington", "Tomas Jefferson", "Benjamin Franklin", "Jon Adams"]),
    ("Yaponiyada 1603-yilda syogunatga asos solgan shaxs kim?",
     ["Tokugava Iyeyasu", "Oda Nobunaga", "Toyotomi Xideyosi", "Minamoto Yoritomo"]),
    ("1649-yilda qiroli (Karl I) qatl etilgan mamlakat qaysi?",
     ["Angliya", "Fransiya", "Ispaniya", "Gollandiya"]),
    ("1644-yilda Xitoyda hokimiyatni egallagan manjur sulolasi qaysi?",
     ["Sin sulolasi", "Min sulolasi", "Yuan sulolasi", "Xan sulolasi"]),
    ("Napoleon Bonapart qaysi yili Fransiya imperatori deb e’lon qilingan?",
     ["1804-yilda", "1799-yilda", "1812-yilda", "1815-yilda"]),
    ("1511-yilda Xorazmda yangi xonlikka asos solgan hukmdor kim?",
     ["Elbarsxon", "Abulg‘ozixon", "Muhammad Aminbiy", "Ubaydullaxon"]),
    # ---- 11–25: 2,4 ball ----
    ("Davlat hokimiyatini qonun chiqaruvchi, ijro etuvchi va sud hokimiyatiga bo‘lish g‘oyasini ilgari surgan ma’rifatparvar kim?",
     ["Sharl Monteskye", "Volter", "Deni Didro", "Jan-Jak Russo"]),
    ("Napoleon urushlaridan keyin Yevropadagi yangi tartibni belgilagan anjuman qaysi?",
     ["Vena kongressi (1814–1815)", "Vestfaliya kongressi", "Berlin kongressi", "Parij tinchlik konferensiyasi"]),
    ("O‘ttiz yillik urushni (1618–1648) yakunlagan tinchlik shartnomasi qaysi?",
     ["Vestfaliya sulhi", "Utrext sulhi", "Nishtadt sulhi", "Augsburg diniy sulhi"]),
    ("1842-yilda Qo‘qonni egallab, Madalixonni qatl ettirgan Buxoro amiri kim?",
     ["Amir Nasrulloxon", "Amir Haydar", "Amir Shohmurod", "Amir Muzaffar"]),
    ("Xiva xonligi tarixiga oid «Firdavs ul-iqbol» asarini kimlar yozgan?",
     ["Shermuhammad Munis va Muhammad Rizo Ogahiy", "Abulg‘ozi Bahodirxon va Munis",
      "Hofiz Tanish Buxoriy va Ogahiy", "Mirzo Olim Mushrif va Hakimxon to‘ra"]),
    ("Qo‘qon xonligi tarixiga oid «Muntaxab ut-tavorix» asarining muallifi kim?",
     ["Muhammad Hakimxon to‘ra", "Mushrif Isfarag‘iy", "Avaz Muhammad Attor", "Shermuhammad Munis"]),
    ("1850–1864-yillarda Xitoyda bo‘lib o‘tgan yirik dehqonlar urushi qanday nom bilan ataladi?",
     ["Taypinlar qo‘zg‘oloni", "Ixetuan (boksyorlar) qo‘zg‘oloni", "Sariq sallalilar qo‘zg‘oloni", "Qizil sallalilar qo‘zg‘oloni"]),
    ("Usmoniylar imperiyasida 1839-yilda boshlangan islohotlar qanday nomlanadi?",
     ["Tanzimot", "Meydzi", "Qayta qurish", "Yangi yo‘l"]),
    ("Safaviylar davlatining poytaxtini Isfahonga ko‘chirgan shoh kim?",
     ["Shoh Abbos I", "Shoh Ismoil I", "Shoh Taxmasp I", "Nodirshoh"]),
    ("Rossiyada 1773–1775-yillardagi dehqonlar urushiga kim boshchilik qilgan?",
     ["Yemelyan Pugachyov", "Stepan Razin", "Ivan Bolotnikov", "Kondratiy Bulavin"]),
    ("Hozirgacha amalda bo‘lgan AQSH Konstitutsiyasi qaysi yili qabul qilingan?",
     ["1787-yilda", "1776-yilda", "1783-yilda", "1791-yilda"]),
    ("Sanoat (industrial) to‘ntarishi birinchi bo‘lib qaysi mamlakatda boshlangan?",
     ["Angliyada", "Fransiyada", "Germaniyada", "AQSHda"]),
    ("1757-yilgi Plassi jangidan so‘ng inglizlar Hindistonning qaysi hududini egallagan?",
     ["Bengaliyani", "Panjobni", "Dehlini", "Dekanni"]),
    ("Afrikada Viktoriya sharsharasini ochgan ingliz sayyohi kim?",
     ["Devid Livingston", "Genri Stenli", "Bartolomeu Dias", "Jeyms Kuk"]),
    ("1853-yilda «qora kemalar» bilan Yaponiya qirg‘oqlariga kelib, uni «ochishga» majbur qilgan amerikalik kim?",
     ["Metyu Perri", "Avraam Linkoln", "Jorj Vashington", "Uliss Grant"]),
    # ---- 26–40: 3,4 ball ----
    ("Me’moriy obidalarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Mir Arab madrasasi; 2. Sherdor madrasasi; 3. Ko‘kaldosh madrasasi (Buxoro); 4. Tillakori masjid-madrasasi.\n"
     "a) 1619–1636-yillarda Samarqandda qurilgan, peshtoqida sher tasviri bor;\n"
     "b) Shayx Abdulloh Yamaniy (Mir Arab) mablag‘i hisobiga qurilgan;\n"
     "c) Qulbobo Ko‘kaldosh qurdirgan;\n"
     "d) ichki bezaklaridagi oltin hali bilan mashhur.",
     ["1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-c, 4-d", "1-b, 2-d, 3-c, 4-a", "1-c, 2-a, 3-b, 4-d"]),
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Bastiliyaning egallanishi;\n2. Vestfaliya sulhi;\n3. AQSH Mustaqillik deklaratsiyasining qabul qilinishi;\n4. Angliyadagi «Shonli inqilob».",
     ["2, 4, 3, 1", "4, 2, 3, 1", "2, 3, 4, 1", "2, 4, 1, 3"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) Sankt-Peterburg shahriga asos solgan;\n"
     "b) Poltava jangida shvedlarni yenggan;\n"
     "c) Qrim xonligini Rossiyaga qo‘shib olgan;\n"
     "d) Pugachyov qo‘zg‘olonini bostirgan;\n"
     "e) Rossiya imperiyasi hukmdori bo‘lgan.",
     ["I-a,b; II-c,d; III-e", "I-a,c; II-b,d; III-e", "I-a,b; II-d,e; III-c", "I-b,e; II-c,d; III-a"],
     ('venn', 'Pyotr I', 'Yekaterina II')),
    ("Mang‘itlar sulolasiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. Muhammad Rahimbiy 1756-yilda hokimiyatni rasman egallagan;\n"
     "2. Shohmurod «amiri ma’sum» laqabi bilan tanilgan;\n"
     "3. Amir Haydar 1842-yilda Qo‘qonni egallagan;\n"
     "4. Mang‘itlar davrida davlat «amirlik» deb atala boshlagan;\n"
     "5. Davlat poytaxti Samarqand bo‘lgan.",
     ["1, 2, 4", "1, 3, 5", "2, 3, 4", "1, 2, 5"]),
    ("Olimlarni ularning kashfiyotlari bilan moslashtiring.\n"
     "1. Isaak Nyuton; 2. Karl Linney; 3. Antuan Lavuaze; 4. Benjamin Franklin.\n"
     "a) butun olam tortishish qonuni; b) o‘simliklar va hayvonlar tasnifi; c) moddaning saqlanish qonuni; d) chaqmoqqaytargich.",
     ["1-a, 2-b, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-c, 2-b, 3-a, 4-d", "1-a, 2-b, 3-d, 4-c"]),
    ("Qo‘qon xonlarini hukmronlik qilgan davrlariga ko‘ra xronologik ketma-ketlikda joylashtiring.\n"
     "1. Olimxon; 2. Shohruxbiy; 3. Umarxon; 4. Norbo‘tabiy.",
     ["2, 4, 1, 3", "2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"]),
    ("Fransiya inqilobiga oid to‘g‘ri ma’lumotni toping.",
     ["1792-yilda Fransiya respublika deb e’lon qilingan",
      "1789-yilda Napoleon «Inson va fuqaro huquqlari deklaratsiyasi»ni qabul qildirgan",
      "Yakobinchilar diktaturasi 1799-yilgi to‘ntarish bilan o‘rnatilgan",
      "Lyudovik XVI 1815-yilda qatl etilgan"]),
    ("Prussiya olib borgan urushlarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Fransiyaga qarshi urush;\n2. Daniyaga qarshi urush;\n3. Avstriyaga qarshi urush.",
     ["2, 3, 1", "3, 2, 1", "2, 1, 3", "1, 2, 3"]),
    ("Boburiy hukmdorlarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Akbarshoh; 2. Jahongir; 3. Shoh Jahon; 4. Avrangzeb.\n"
     "a) «Din-i ilohiy» ta’limotini joriy etishga uringan; b) «Jahongirnoma» xotiralarini yozgan;\n"
     "c) Toj Mahalni qurdirgan; d) uning davrida imperiya hududi eng keng chegaraga yetgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-d, 2-b, 3-c, 4-a", "1-a, 2-c, 3-b, 4-d", "1-b, 2-a, 3-c, 4-d"]),
    ("Xivadagi Kalta minor qurilishini boshlatgan xon kim?",
     ["Muhammad Aminxon", "Olloqulixon", "Eltuzarxon", "Muhammad Rahimxon I"]),
    ("Nodirshoh vafotidan so‘ng 1747-yilda Afg‘on davlatiga asos solgan shaxs kim?",
     ["Ahmadshoh Durroniy", "Do‘st Muhammadxon", "Karimxon Zand", "Shoh Abbos II"]),
    ("Sanoat to‘ntarishi davri ixtirolariga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. Jeyms Xargrivs «Jenni» yigiruv mashinasini yaratgan;\n"
     "2. Jorj Stefenson parovoz yaratgan;\n"
     "3. Edmund Kartrayt bug‘ mashinasini ixtiro qilgan;\n"
     "4. Robert Fulton paroxod yaratgan;\n"
     "5. Tomas Edison telegraf apparatini ixtiro qilgan.",
     ["1, 2, 4", "1, 3, 5", "2, 3, 4", "1, 2, 5"]),
    ("«Davlat – hukmdor – ma’lumot» mos berilgan javobni toping.",
     ["Buxoro xonligi – Imomqulixon – ashtarxoniylarning eng qudratli hukmdorlaridan biri bo‘lgan",
      "Xiva xonligi – Abulg‘ozixon – «Boburnoma» asarini yozgan",
      "Qo‘qon xonligi – Olimxon – 1842-yilda Buxoro amiri tomonidan qatl etilgan",
      "Buxoro amirligi – Amir Haydar – 1740-yilda Nodirshohga bo‘ysungan"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Abdullaxon II davrida Buxoro davlat poytaxti bo‘lgan.\n"
     "2. Ashtarxoniylar sulolasi vakillari Astraxan (Hojitarxon) xonlari avlodidan bo‘lgan.\n"
     "3. Qo‘qon xonligi 1709-yilda Xiva xonligidan ajralib chiqqan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Xaritada yulduzcha bilan belgilangan shahar tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["XVI asr o‘rtalaridan Shayboniylar davlati, so‘ng Buxoro amirligining poytaxti bo‘lgan",
      "1709-yilda bu yerda ming urug‘i vakillari yangi xonlikka asos solgan",
      "1598-yildan Xiva xonligining poytaxti bo‘lgan",
      "Yalangto‘shbiy bu shaharda Sherdor madrasasini qurdirgan"],
     ('map', 'casia', 64.42, 39.77)),
]))
