from qlib import Topic
TOPICS = {}
UZ = 'uzb'

# 9-mavzu. O‘zbekistonda konfessiyalararo munosabatlar
t = Topic('e11u9', 11309); TOPICS['e11u9'] = t
t.B("SSSR davrida O‘zbekistonda nechta masjid va madrasa bo‘lgan?", "89 masjid, 2 ta madrasa", "2033 masjid, 16 madrasa", "500 masjid, 10 madrasa", "10 masjid, 1 madrasa", "89 masjid, 2 madrasa.")
t.B("O‘zbekiston aholisining necha foizi islom diniga e’tiqod qiladi?", "88 foizi", "60 foizi", "95 foizi", "50 foizi", "88 foizi.")
t.B("2007-yilda AYSESKO tomonidan Toshkent qanday deb e’lon qilindi?", "«Islom madaniyati poytaxti»", "«Turkiy dunyo poytaxti»", "«Tinchlik shahri»", "«Ilm-fan poytaxti»", "«Toshkent – Islom madaniyati poytaxti».")
t.B("Konstitutsiyaning qaysi moddasida vijdon erkinligi kafolatlanadi?", "31-moddasida", "8-moddasida", "4-moddasida", "105-moddasida", "31-modda.")
t.B("«Vijdon erkinligi va diniy tashkilotlar to‘g‘risida»gi qonun dastlab qachon qabul qilindi?", "1991-yilda", "1998-yilda", "1992-yilda", "2007-yilda", "1991-yilda; yangi tahriri 1998-yilda.")
t.B("Vazirlar Mahkamasi huzurida Din ishlari bo‘yicha qo‘mita qachon tashkil etildi?", "1992-yilda", "1991-yilda", "1998-yilda", "2017-yilda", "1992-yilda.")
t.B("Bir diniy konfessiyadagi dindorlarni boshqasiga kiritishga qaratilgan xatti-harakat nima deyiladi?", "prozelitizm", "tolerantlik", "ekstremizm", "baynalmilallik", "Prozelitizm – qonun bilan man etiladi.")
t.B("O‘zbekistonda nechta diniy konfessiya totuvlikda faoliyat ko‘rsatmoqda?", "16 ta", "138 ta", "9 ta", "130 ta", "16 ta.")
t.B("Mutaxassislar fikricha bag‘rikenglikning qanday ikki turi mavjud?", "formal (tashqi) va ichki (pozitiv)", "milliy va xalqaro", "diniy va dunyoviy", "faol va passiv", "Formal va ichki-pozitiv.")
t.B("Toshkentdagi Minor masjidi qachon ochildi?", "2014-yil 1-oktabrda", "2013-yilda", "2007-yilda", "1999-yilda", "2014-yil 1-oktabr, Qurbon hayitida.")
t.B("Minor masjidi necha kishiga mo‘ljallangan?", "2 400 dan ortiq", "240 ta", "24 mingta", "1 000 ta", "2 400 dan ortiq.")
t.B("Markaziy Osiyoda yagona bo‘lgan Toshkent islom universitetiga qachon asos solindi?", "1999-yilda", "1991-yilda", "2007-yilda", "2017-yilda", "1999-yilda.")
t.B("Imom Buxoriy xalqaro ilmiy-tadqiqot markazi qayerda tashkil etildi?", "Samarqandda", "Toshkentda", "Buxoroda", "Termizda", "Samarqand (2017-yil 27-mart qarori).")
t.B("O‘zbekiston Islom akademiyasi qaysi farmon asosida tashkil etildi?", "2017-yil 15-dekabrdagi farmon", "2017-yil 27-martdagi qaror", "1999-yildagi farmon", "1992-yildagi farmon", "2017-yil 15-dekabr.")
t.B("«Do‘stlik» ordeni bilan mukofotlangan pravoslav ruhoniy kim?", "Mitropolit Vladimir", "Patriarx Kirill", "Ota Aleksandr", "Mitropolit Aleksiy", "Mitropolit Vladimir.")
t.NAT("Shavkat Mirziyoyev BMT BA 72-sessiyasida maxsus rezolyutsiya qabul qilishni taklif qildi.", "«Ma’rifat va diniy bag‘rikenglik» rezolyutsiyasi taklif etildi", "dinlar taqiqlandi", "BMT O‘zbekistondan chiqdi", "Islom universiteti yopildi", "«Ma’rifat va diniy bag‘rikenglik».")
t.NAT("Davlat diniy konfessiyalar o‘rtasidagi tinchlik va totuvlikni qo‘llab-quvvatlaydi.", "prozelitizm va har qanday missionerlik faoliyati man etildi", "missionerlik rag‘batlantirildi", "diniy tashkilotlar yopildi", "barcha dinlar bitta tashkilotga birlashtirildi", "Missionerlik man etildi.")
t.TF("O‘zbekistonda din davlatdan, siyosatdan ajratilgan, ammo xalqdan ajratilgan emas.", True, "To‘g‘ri.")
t.TF("Islom Karimov tashabbusi bilan 1999-yilda Islom akademiyasi tashkil etildi.", False, "Noto‘g‘ri: 1999-yilda Toshkent islom universiteti; Islom akademiyasi – 2017-yilda.")
t.TF4([("O‘zbekiston aholisining yarmidan ko‘pi hech qaysi dinga e’tiqod qilmaydi.", False),
       ("Respublikada 16 konfessiyaga mansub 2238 ta diniy tashkilot faoliyat olib bormoqda.", True),
       ("Ramazon va Qurbon hayitlari respublika miqyosida nishonlanmoqda.", True),
       ("2017-yil 23-iyundagi qaror asosida Toshkentda Islom madaniyati markazi tashkil etildi.", True)],
      "1 – noto‘g‘ri: hech qaysi dinga e’tiqod qilmaydiganlar 1,8 foiz.")
t.MUL([("O‘lkamizda qadimdan zardushtiylik, buddaviylik, yahudiylik, nasroniylik dinlari tinch-totuv faoliyat olib borgan.", True),
       ("Diniy ta’lim muassasalarida talabalar dunyoviy ilmlarni ham oladi.", True),
       ("O‘zbekistonda diniy qarashlarni majburan singdirishga ruxsat berilgan.", False)],
      "III noto‘g‘ri: majburan singdirishga yo‘l qo‘yilmaydi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["«Vijdon erkinligi va diniy tashkilotlar to‘g‘risida»gi qonun", "Din ishlari bo‘yicha qo‘mita tashkil etildi", "qonunning yangi tahriri qabul qilindi", "Toshkent islom universiteti tashkil topdi", "Toshkent – «Islom madaniyati poytaxti»", "Minor masjidi ochildi"],
      "1991 → 1992 → 1998 → 1999 → 2007 → 2014.")
t.VENN("Toshkent islom universiteti", "O‘zbekiston Islom akademiyasi",
       [("1999-yilda asos solingan", 1), ("Islom Karimov tashabbusi bilan tashkil etilgan", 1),
        ("2017-yil 15-dekabrdagi farmon asosida tuzilgan", 2), ("Shavkat Mirziyoyev davrida tashkil etilgan", 2),
        ("diniy va dunyoviy bilim beruvchi oliy ta’lim muassasasi", 3)],
       "Universitet – 1999, Karimov; akademiya – 2017, Mirziyoyev.")
t.MAPN(UZ, ['Toshkent', 'Samarqand', 'Termiz', 'Nukus'],
       "Imom Buxoriy xalqaro ilmiy-tadqiqot markazi tashkil etilgan shahar xaritada qaysi raqamda?",
       "2 – Samarqand.", ask_idx=1)

# 10-mavzu. Umumiy, o‘rta, o‘rta maxsus ta’lim tizimi
t = Topic('e11u10', 11310); TOPICS['e11u10'] = t
t.B("Birinchi «Ta’lim to‘g‘risida»gi qonun qachon qabul qilindi?", "1992-yil 2-iyulda", "1997-yil 29-avgustda", "1991-yil 18-noyabrda", "2017-yilda", "1992-yil 2-iyul.")
t.B("«Ta’lim to‘g‘risida»gi yangi tahrirdagi qonun va Kadrlar tayyorlash milliy dasturi qachon qabul qilindi?", "1997-yil 29-avgustda", "1992-yil 2-iyulda", "2004-yilda", "2009-yilda", "1997-yil 29-avgust.")
t.B("«O‘qituvchilar va murabbiylar kuni» qaysi sana?", "1-oktabr", "1-sentabr", "8-dekabr", "21-fevral", "1-oktabr.")
t.B("Maktablarning birinchi sinflarida yangi alifboda o‘qish qaysi o‘quv yilidan boshlandi?", "1996–1997-o‘quv yilidan", "1991–1992-o‘quv yilidan", "2001–2002-o‘quv yilidan", "2017–2018-o‘quv yilidan", "1996–1997.")
t.B("Kadrlar tayyorlash milliy dasturining I bosqichi qaysi yillarni o‘z ichiga oladi?", "1997–2001-yillar", "2001–2005-yillar", "2005-yildan hozirgacha", "1991–1997-yillar", "1997–2001.")
t.B("To‘liq 12 yillik majburiy ta’lim qachondan joriy etildi?", "2009-yildan", "1997-yildan", "2004-yildan", "2017-yildan", "2009-yildan.")
t.B("2004–2009-yillarda qanday davlat dasturi qabul qilindi?", "maktab ta’limini rivojlantirish davlat umummilliy dasturi", "Kadrlar tayyorlash milliy dasturi", "Harakatlar strategiyasi", "yoshlar siyosati dasturi", "Maktab ta’limini rivojlantirish dasturi.")
t.B("Respublikada nechtaga yaqin maktab ishlab turibdi?", "10 mingga yaqin", "1 mingga yaqin", "100 mingga yaqin", "4916 ta", "10 mingga yaqin.")
t.B("1998–2016-yillarda nechta kasb-hunar kolleji bunyod etildi?", "1412 ta", "143 ta", "28 ta", "46 ta", "1412 ta; 143 akademik litsey.")
t.B("2017-yilda Prezident tashabbusi bilan qanday o‘zgarish amalga oshirildi?", "12 yillik majburiy ta’limdan 11 yillik ta’limga qaytildi", "9 yillik ta’lim joriy etildi", "kollejlar soni ikki baravar oshirildi", "maktablar xususiylashtirildi", "9+3 tizimidan 11 yillik ta’limga qaytildi.")
t.B("2017-yilda 10-sinf o‘quvchilari uchun qancha nusxa darslik chop etildi?", "9 mln nusxa", "900 ming nusxa", "90 mln nusxa", "1 mln nusxa", "9 mln nusxa.")
t.B("2017-yilga kelib O‘zbekistonda nechta maktabgacha ta’lim muassasasi faoliyat yuritmoqda edi?", "4916 ta", "10 mingta", "1412 ta", "800 ta", "4916 ta.")
t.B("Maktabgacha ta’lim vazirligi qaysi farmon bilan tashkil etildi?", "2017-yil 30-sentabrdagi farmon", "1997-yil 29-avgustdagi qonun", "2004-yildagi farmon", "1992-yil 2-iyuldagi qonun", "2017-yil 30-sentabr.")
t.B("Mutaxassislar fikricha inson umri davomida oladigan ma’lumotning 70 foizini qaysi yoshgacha oladi?", "5 yoshgacha", "10 yoshgacha", "18 yoshgacha", "3 yoshgacha", "5 yoshgacha.")
t.NAT("Umumiy o‘rta ta’lim to‘qqiz yillik etib belgilandi.", "to‘qqiz yillik maktabni tugatganlar o‘qishni akademik litsey yoki kasb-hunar kollejlarida davom ettirdi", "o‘quvchilar ta’limni tugatdi", "maktablar yopildi", "oliy ta’lim bekor qilindi", "Litsey va kollejlarda davom ettirildi.")
t.NAT("Kollej bitiruvchilarini ish bilan ta’minlash bo‘yicha qoniqarli natijaga erishilmadi.", "2017-yilda 11 yillik ta’limga qaytish to‘g‘risida qaror qabul qilindi", "kollejlar soni yana oshirildi", "maktablar yopildi", "ta’lim 9 yilga qisqartirildi", "11 yillik ta’limga qaytildi.")
t.TF("Mustaqillikning dastlabki yillarida 50 mingdan ortiq pedagogga shaxsiy qurilish uchun yer ajratildi.", True, "To‘g‘ri.")
t.TF("Oxirgi 20 yil davomida bog‘chalar soni ikki baravar ko‘paygan.", False, "Noto‘g‘ri: bog‘chalar soni 45% ga kamaygan.")
t.TF4([("1992-yilgi qonunda boshlang‘ich ta’lim 1–4-sinflarni o‘z ichiga olgan.", True),
       ("Kadrlar tayyorlash milliy dasturining I bosqichida 65 mlrd so‘m qo‘shimcha mablag‘ sarflandi.", True),
       ("I bosqichda oliy o‘quv yurtlari qoshida 46 ta litsey tashkil etildi.", True),
       ("Bolalar birinchi sinfga 10 yoshdan qabul qilinadi.", False)],
      "4 – noto‘g‘ri: 6–7 yoshdan qabul qilinadi.")
t.MUL([("Qishloqdagi pedagog xodimlar kommunal to‘lovlardan ozod etilgan.", True),
       ("Bog‘chaga borayotgan bolalar umumiy bolalar sonining 30 foizini tashkil qiladi.", True),
       ("Kadrlar tayyorlash milliy dasturi bir bosqichda amalga oshirildi.", False)],
      "III noto‘g‘ri: 3 bosqichda amalga oshirildi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["«Ta’lim to‘g‘risida»gi qonun qabul qilindi", "yangi alifboda o‘qish boshlandi", "Kadrlar tayyorlash milliy dasturi qabul qilindi", "maktab ta’limini rivojlantirish dasturi", "12 yillik majburiy ta’lim joriy etildi", "11 yillik ta’limga qaytildi"],
      "1992 → 1996 → 1997 → 2004 → 2009 → 2017.")
t.VENN("Akademik litsey", "Kasb-hunar kolleji",
       [("oliy o‘quv yurtlari qoshida tashkil etilgan", 1), ("1998–2016-yillarda 143 tasi bunyod etilgan", 1),
        ("1998–2016-yillarda 1412 tasi bunyod etilgan", 2), ("fermer, soliq xodimi kabi mutaxassislar tayyorlagan", 2),
        ("o‘rta maxsus ta’lim muassasasi", 3)],
       "Litsey – OTM qoshida, 143; kollej – 1412, kasb; ikkalasi o‘rta maxsus.")
t.MAPN(UZ, ['Toshkent', 'Buxoro', 'Termiz', 'Namangan'],
       "Xalq ta’limi vazirligi joylashgan poytaxt xaritada qaysi raqamda?",
       "1 – Toshkent.", ask_idx=0)

# 11-mavzu. Oliy ta’lim va undan keyingi ta’limning takomillashtirilishi
t = Topic('e11u11', 11311); TOPICS['e11u11'] = t
t.B("1992-yil martda viloyat pedagogika institutlari negizida qaysi universitetlar tashkil qilindi?", "Andijon, Buxoro, Termiz, Urganch, Qarshi davlat universitetlari", "Toshkent va Samarqand universitetlari", "Vestminster va Inha universitetlari", "Jahon iqtisodiyoti va diplomatiya universiteti", "Andijon, Buxoro, Termiz, Urganch, Qarshi.")
t.B("1992-yilda test sinovi asosida qabul nechta oliy ta’lim muassasasida tajribadan o‘tkazildi?", "6 ta", "19 ta", "46 ta", "80 ta", "6 ta.")
t.B("Davlat test markazi qachon tashkil etildi?", "1994-yilda", "1992-yilda", "1996-yilda", "1997-yilda", "1994-yilda.")
t.B("Oliy ta’limda kontrakt-shartnoma to‘lovi qachondan joriy etildi?", "1996-yildan", "1994-yildan", "1992-yildan", "2017-yildan", "1996-yildan.")
t.B("1997-yilgi qonunga ko‘ra oliy ta’lim qanday tizimga o‘tdi?", "4 yillik bakalavriat va 2 yillik magistraturadan iborat ikki pog‘onali tizimga", "5 yillik bir pog‘onali tizimga", "3 yillik kollej tizimiga", "6 yillik doktorantura tizimiga", "Bakalavriat + magistratura.")
t.B("2017-yilga kelib mamlakatda nechta oliy o‘quv yurti bor edi?", "80 dan ortiq", "19 ta", "46 ta", "200 dan ortiq", "80 dan ortiq: 19 universitet, 37 institut va boshqalar.")
t.B("Toshkentdagi Xalqaro Vestminster universiteti qaysi davlat universitetining filiali?", "Buyuk Britaniyaning", "Italiyaning", "Janubiy Koreyaning", "Rossiyaning", "Buyuk Britaniya.")
t.B("Turin politexnika universiteti qaysi davlatga tegishli?", "Italiyaga", "Fransiyaga", "Germaniyaga", "Singapurga", "Italiya.")
t.B("Inha universiteti filiali qaysi davlatning universiteti?", "Janubiy Koreyaning", "Yaponiyaning", "Singapurning", "Xitoyning", "Janubiy Koreya.")
t.B("2017-yilda 10 yildan ortiq tanaffusdan keyin qaysi ta’lim shakli tiklandi?", "sirtqi ta’lim", "masofaviy ta’lim", "kechki ta’lim", "kontrakt ta’lim", "Sirtqi ta’lim tiklandi.")
t.B("2018/2019 o‘quv yilidan qaysi yo‘nalishlarda test sinovlari bo‘lmaydi?", "madaniyat, san’at, dizayn, musiqa, sport kabi alohida iqtidor talab etadigan yo‘nalishlarda", "tibbiyot yo‘nalishlarida", "huquqshunoslikda", "iqtisodiyotda", "Faqat ijodiy imtihonlar.")
t.B("Tibbiyot bakalavriatida o‘qish muddati qanday o‘zgartirildi?", "7 yildan 6 yilga", "5 yildan 6 yilga", "6 yildan 4 yilga", "4 yildan 5 yilga", "7 → 6 yil.")
t.B("2017-yil 1-iyuldan oliy o‘quv yurtidan keyingi ta’limning qanday tizimi joriy etildi?", "tayanch doktorantura (PhD) va doktorantura (DSc)dan iborat ikki pog‘onali tizim", "bir bosqichli doktorantura", "aspirantura", "magistratura", "PhD va DSc.")
t.B("2013–2017-yillarda nechaga yaqin tadqiqotchi doktorlik dissertatsiyasini himoya qilgan?", "360 ga yaqin", "3600 ga yaqin", "36 ga yaqin", "36 mingga yaqin", "360 ga yaqin.")
t.B("2015-yildagi farmonga asosan nechta yetakchi OTM tayanch oliy o‘quv yurti sifatida belgilandi?", "15 ta", "5 ta", "50 ta", "8 ta", "15 ta.")
t.NAT("2012–2017-yillardagi bir bosqichli doktorantura oliy malakali kadrlarga ehtiyojni qondira olmadi.", "2017-yildan PhD va DSc darajalarini beruvchi ikki pog‘onali tizim joriy etildi", "doktorantura butunlay tugatildi", "aspirantura 5 yilga uzaytirildi", "dissertatsiya himoyasi bekor qilindi", "Ikki pog‘onali tizim.")
t.NAT("Test sinovlarining shaffofligini ta’minlash va abituriyentlarga yengillik yaratish talab etildi.", "2018/2019 o‘quv yilidan test 15 kun davomida o‘tkazilib, natijasi ertasiga e’lon qilinadigan bo‘ldi", "testlar bekor qilindi", "testlar bir soatga qisqartirildi", "qabul faqat suhbat orqali bo‘ldi", "15 kunlik test.")
t.TF("Prezidentning 1992-yil fevraldagi farmoni bilan sakkizta viloyat pedagogika institutiga universitet maqomi berildi.", True, "To‘g‘ri.")
t.TF("1993-yilda 46 ta OTMning barchasida test sinovlari o‘tkazildi.", False, "Noto‘g‘ri: 46 tadan 19 tasida tajriba tariqasida.")
t.TF4([("2013-yilda yuridik institut universitet maqomida qayta tashkil etildi.", True),
       ("2014-yilda Toshkent davlat stomatologiya instituti ta’sis qilindi.", True),
       ("2017-yilga kelib 6 ta xorijiy davlat OTMlarining filiallari faoliyat ko‘rsatmoqda edi.", True),
       ("Tibbiy profilaktika yo‘nalishida o‘qish muddati 5 yildan 7 yilga uzaytirildi.", False)],
      "4 – noto‘g‘ri: 6 yildan 5 yilga qisqartirildi.")
t.MUL([("Mudofaa vazirligi qoshida Harbiy akademiya tashkil etildi.", True),
       ("2012-yilga qadar aspirantura va doktorantura 3 yildan iborat edi.", True),
       ("Kamoliddin Behzod nomidagi institutga test orqali qabul saqlab qolindi.", False)],
      "III noto‘g‘ri: unga faqat ijodiy imtihonlar orqali qabul qilinadi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["viloyatlarda yangi davlat universitetlari tashkil qilindi", "Davlat test markazi tashkil etildi", "kontrakt to‘lovi joriy etildi", "bakalavriat va magistraturaga o‘tildi", "yuridik institut universitetga aylantirildi", "PhD va DSc tizimi joriy etildi"],
      "1992 → 1994 → 1996 → 1997 → 2013 → 2017.")
t.VENN("Tayanch doktorantura", "Doktorantura",
       [("falsafa doktori (PhD) darajasi beriladi", 1), ("oliy o‘quv yurtidan keyingi ta’limning birinchi pog‘onasi", 1),
        ("fan doktori (DSc) darajasi beriladi", 2), ("ikkinchi pog‘ona", 2),
        ("2017-yil 1-iyuldan joriy etilgan", 3)],
       "Tayanch – PhD; doktorantura – DSc; ikkalasi 2017-yildan.")
t.MAPN(UZ, ['Andijon', 'Buxoro', 'Termiz', 'Urganch'],
       "1992-yil martda pedagogika instituti negizida tashkil qilingan Termiz davlat universiteti joylashgan shahar xaritada qaysi raqamda?",
       "3 – Termiz.", ask_idx=2)

# 12-mavzu. O‘zbekistonda ilm-fan
t = Topic('e11u12', 11312); TOPICS['e11u12'] = t
t.B("Ilmiy kadrlar tayyorlanishini tashkil etuvchi Oliy attestatsiya komissiyasi (OAK) qachon tashkil etildi?", "1992-yil martda", "1992-yil iyulda", "1997-yilda", "2006-yilda", "1992-yil mart.")
t.B("Xorazm Ma’mun akademiyasi qachon qayta tiklandi?", "1997-yilda", "1992-yilda", "2000-yilda", "2017-yilda", "1997-yilda.")
t.B("Sharqshunoslik instituti qo‘lyozmalar fondi qachon YUNESKO madaniy merosi ro‘yxatiga kiritildi?", "2000-yilda", "1997-yilda", "2008-yilda", "2017-yilda", "2000-yilda.")
t.B("Fan va texnologiyalarni rivojlantirishni muvofiqlashtirish qo‘mitasi qachon tashkil etildi?", "2006-yil avgustda", "1992-yil iyulda", "2017-yilda", "2012-yilda", "2006-yil avgust.")
t.B("Toshkentda innovatsion g‘oyalar, texnologiyalar va loyihalar yarmarkasi qachondan o‘tkazib kelinmoqda?", "2008-yildan", "2000-yildan", "2017-yildan", "1997-yildan", "2008-yildan.")
t.B("2008–2015-yillardagi yarmarkalarda qancha ishlanma taqdim etildi?", "4000 dan ortiq", "400 dan ortiq", "40 mingdan ortiq", "113 ta", "4000 dan ortiq.")
t.B("«O‘zbekiston Arxeologiyasi» ilmiy jurnali qachondan chop etila boshlandi?", "2010-yildan", "2002-yildan", "1997-yildan", "2017-yildan", "2010-yildan; 2002-yildan yillik to‘plamlar.")
t.B("O‘simlik moddalari kimyosi instituti tayyorlagan necha jildlik ma’lumotnoma Londonda chop etildi?", "10 jildlik", "5 jildlik", "20 jildlik", "3 jildlik", "10 jildlik «Tabiiy birikmalar».")
t.B("Mustaqillikning dastlabki yillarida Fanlar akademiyasining ilmiy mahsulot eksporti qanchaga ko‘paydi?", "8,2 martaga", "2 martaga", "82 martaga", "1,5 martaga", "8,2 marta.")
t.B("Shavkat Mirziyoyev ilk bor ilm-fan namoyandalari bilan qachon uchrashdi?", "2016-yil 30-dekabrda", "2017-yil 17-fevralda", "2017-yil 29-dekabrda", "2016-yil 4-dekabrda", "2016-yil 30-dekabr.")
t.B("2017-yil 17-fevraldagi qarorga ko‘ra nechta ilmiy-tadqiqot muassasasi Fanlar akademiyasiga qaytarildi?", "9 ta", "5 ta", "32 ta", "63 ta", "9 ta.")
t.B("Fanlar akademiyasi haqiqiy a’zoligiga oxirgi saylovlar 2017-yilgacha qachon o‘tkazilgan edi?", "1995-yilda", "1991-yilda", "2000-yilda", "2006-yilda", "1995-yilda.")
t.B("2017-yil 29-dekabrdagi farmon bilan nechta yangi akademik tasdiqlandi?", "32 nafar", "63 nafar", "9 nafar", "22 nafar", "32 nafar; 22 yillik tanaffusdan so‘ng.")
t.B("2017-yilda qanday vazirlik tashkil etildi?", "Innovatsion rivojlanish vazirligi", "Fan vazirligi", "Axborot texnologiyalari vazirligi", "Oliy ta’lim vazirligi", "Innovatsion rivojlanish vazirligi.")
t.B("Bugungi kunda fan sohasida qancha mutaxassis faoliyat olib bormoqda?", "36 ming", "3600", "360 ming", "400", "36 ming; 400 ta muassasa.")
t.NAT("2012-yildan Fanlar akademiyasining 5 ta instituti va 4 ta mintaqaviy markazi oliy ta’lim muassasalariga o‘tkazildi.", "fan va ta’lim integratsiyasi kuchaytirildi", "Fanlar akademiyasi tugatildi", "ilmiy ishlar to‘xtadi", "universitetlar yopildi", "Integratsiya kuchaydi.")
t.NAT("2017-yilga kelib Fanlar akademiyasida atigi 63 nafar haqiqiy a’zo qolgan edi.", "2017-yil 29-dekabrdagi farmon bilan 32 nafar yangi akademik tasdiqlandi", "akademiya tugatildi", "akademiklar soni yana kamaytirildi", "saylovlar bekor qilindi", "Yangi akademiklar tasdiqlandi.")
t.TF("2011-yili Fizika-texnika institutida «Qayta tiklanadigan energiya manbalari» ilmiy-o‘quv markazi ochildi.", True, "To‘g‘ri.")
t.TF("2013-yildan joriy etilgan bir bosqichli doktorantura xalqaro standartlarga to‘liq mos kelgan.", False, "Noto‘g‘ri: to‘la mos kelmagan, 2017-yildan ikki bosqichli tizimga o‘tildi.")
t.TF4([("2008-yildan 113 mlrd so‘mdan ortiq 3000 dan ziyod shartnoma tuzildi.", True),
       ("2012-yilda Immunologiya institutida «Biotibbiyot» ilmiy-ta’lim innovatsion markazi ish boshladi.", True),
       ("Fanlar akademiyasining Navoiy bo‘limi tashkil etildi.", True),
       ("Fanda 2 mingdan ortiq fan nomzodi va 9 mingdan ortiq fan doktori bor.", False)],
      "4 – noto‘g‘ri: 2 mingdan ortiq fan doktori va 9 mingdan ortiq fan nomzodi.")
t.MUL([("Ilmiy natijalarni bozorga olib chiqish uchun Respublika ilmiy ishlanmalarni innovatsiya tijorat markazi tuzildi.", True),
       ("O‘zbekistonning eng yangi tarixi bo‘yicha Jamoatchilik kengashi faoliyati yo‘lga qo‘yildi.", True),
       ("Xorazm Ma’mun akademiyasi mustaqil universitet sifatida tiklandi.", False)],
      "III noto‘g‘ri: Fanlar akademiyasining mintaqaviy bo‘linmasi sifatida.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["OAK tashkil etildi", "Xorazm Ma’mun akademiyasi tiklandi", "qo‘lyozmalar fondi YUNESKO ro‘yxatiga kiritildi", "Fan va texnologiyalar qo‘mitasi tashkil etildi", "innovatsion yarmarkalar boshlandi", "32 nafar yangi akademik tasdiqlandi"],
      "1992 → 1997 → 2000 → 2006 → 2008 → 2017.")
t.VENN("Fanlar akademiyasi", "Innovatsion rivojlanish vazirligi",
       [("1995-yildan 2017-yilgacha akademiklar saylanmagan", 1), ("Xorazm Ma’mun akademiyasi uning mintaqaviy bo‘linmasi", 1),
        ("2017-yilda tashkil etilgan", 2), ("innovatsiyalarni iqtisodiyot tarmoqlariga joriy etishni muvofiqlashtiradi", 2),
        ("ilm-fan rivojiga mas’ul davlat tuzilmasi", 3)],
       "Akademiya – 1995–2017 tanaffus, Ma’mun; vazirlik – 2017, innovatsiya.")
t.MAPN(UZ, ['Urganch', 'Toshkent', 'Samarqand', 'Navoiy'],
       "1997-yilda qayta tiklangan Ma’mun akademiyasi joylashgan Xorazm viloyatining markazi xaritada qaysi raqamda?",
       "1 – Urganch (Xorazm).", ask_idx=0)

# 13-mavzu. Jismoniy tarbiya va sportning rivojlanishi
t = Topic('e11u13', 11313); TOPICS['e11u13'] = t
t.B("«Jismoniy tarbiya va sport to‘g‘risida»gi qonun dastlab qachon qabul qilindi?", "1992-yilda", "2015-yilda", "1996-yilda", "2000-yilda", "1992-yilda; yangi tahriri 2015-yilda.")
t.B("Respublikada nechta bolalar-o‘smirlar sport maktabi faoliyat ko‘rsatmoqda?", "536 ta", "53 ta", "5 ta", "1412 ta", "536 ta.")
t.B("2017-yildagi qarorga ko‘ra O‘zbekiston davlat jismoniy tarbiya instituti qayerga ko‘chirildi?", "Chirchiq shahriga", "Samarqandga", "Jizzaxga", "Namanganga", "Toshkent viloyati, Chirchiq.")
t.B("Namangan shahridagi sport majmuasi qanday nomlangan?", "«Pahlavon»", "«Bunyodkor»", "«Jar»", "«Yunusobod»", "«Pahlavon».")
t.B("2017-yil fevralda Madaniyat va sport ishlari vazirligi negizida nima tashkil etildi?", "Jismoniy tarbiya va sport davlat qo‘mitasi", "Sport vazirligi", "Olimpiya qo‘mitasi", "Futbol federatsiyasi", "Jismoniy tarbiya va sport davlat qo‘mitasi.")
t.B("Uch bosqichli sport o‘yinlarida maktab o‘quvchilari o‘rtasidagi musobaqa qanday ataladi?", "«Umid nihollari»", "«Barkamol avlod»", "«Universiada»", "«Olimpiada»", "«Umid nihollari».")
t.B("Oliy o‘quv yurtlari talabalari o‘rtasidagi musobaqa qanday ataladi?", "«Universiada»", "«Barkamol avlod»", "«Umid nihollari»", "«Kurash»", "«Universiada».")
t.B("1996-yilda 1180 nafar xotin-qiz sport bilan shug‘ullangan bo‘lsa, 2016-yilga kelib ularning soni qanchaga yetdi?", "3 milliondan ortiq", "30 mingdan ortiq", "300 mingdan ortiq", "11 800", "3 mln dan ortiq.")
t.B("O‘zbek kurashi Osiyo o‘yinlari dasturiga qachon kiritildi?", "2003-yilda", "1998-yilda", "1992-yilda", "2016-yilda", "2003-yil, Quvaytda.")
t.B("Xalqaro kurash Assotsiatsiyasi qachon va qayerda tuzildi?", "1998-yil sentabrda Toshkentda", "2000-yilda Anqarada", "1992-yilda Termizda", "2003-yilda Quvaytda", "1998-yil, Toshkent, 28 davlat.")
t.B("1992-yilda milliy kurash bo‘yicha ilk xalqaro musobaqa qaysi shaharlarda o‘tkazildi?", "Termiz va Shahrisabzda", "Toshkent va Samarqandda", "Buxoro va Xivada", "Namangan va Andijonda", "Termiz va Shahrisabz.")
t.B("O‘zbekiston Milliy Olimpiya Qo‘mitasi XOQning qaysi sessiyasida tan olindi?", "101-sessiyasida (1993-yil sentabr)", "100-sessiyasida", "72-sessiyasida", "31-sessiyasida", "1993-yil, 101-sessiya.")
t.B("Bir necha karra Olimpiya chempioni bo‘lgan yagona o‘zbekistonlik erkin kurashchi kim?", "Artur Taymazov", "Ruslan Chagayev", "Rishod Sobirov", "Hasanboy Do‘stmatov", "Artur Taymazov.")
t.B("2016-yilgi Rio Olimpiadasida olimpiya rekordi bilan oltin medal olgan og‘ir atletikachi kim?", "Ruslan Nuriddinov", "Fazliddin G‘oyibnazarov", "Shahobiddin Zoirov", "Bektemir Meliqo‘ziyev", "Ruslan Nuriddinov.")
t.B("Xalqaro futbol uyushmalari federatsiyasi qaysi yili Ravshan Ermatovni «Dunyoning eng yaxshi hakami» deb tan oldi?", "2011-yilda", "2003-yilda", "2014-yilda", "2008-yilda", "2011-yilda.")
t.NAT("2016-yilgi Rio Olimpiadasida 7 nafar bokschi medal bilan qaytdi.", "boks bo‘yicha O‘zbekiston Kuba, Qozog‘iston va Rossiyani ortda qoldirib birinchilikka erishdi", "O‘zbekiston bokschilari medal olmadi", "boks Olimpiada dasturidan chiqarildi", "O‘zbekiston Olimpiadada qatnashmadi", "Boks bo‘yicha birinchilik.")
t.NAT("Mustaqillik milliy sport turlarining tiklanishiga imkon yaratdi.", "o‘zbek kurashi xalqaro miqyosda e’tirof etilib, 2016-yilga kelib 120 dan ortiq federatsiya tuzildi", "kurash taqiqlandi", "milliy sport turlari unutildi", "kurash faqat O‘zbekistonda qoldi", "120 dan ortiq federatsiya.")
t.TF("1996-yil yanvarda Islom Karimov Olimpiya Oltin ordeni bilan mukofotlandi.", True, "To‘g‘ri.")
t.TF("Olimpiya shon-shuhrati muzeyi Samarqandda tashkil etilgan.", False, "Noto‘g‘ri: Toshkentda, 1996-yil avgustda.")
t.TF4([("2000-yilda Anqarada kurash bo‘yicha 2-jahon chempionati bo‘ldi.", True),
       ("1994-yilgi Osiyo o‘yinlarida O‘zbekiston olimpiya terma jamoasi futbol bo‘yicha g‘olib bo‘ldi.", True),
       ("2018-yilda O‘zbekiston 23 yoshgacha bo‘lganlar o‘rtasida Osiyo chempioni bo‘ldi.", True),
       ("Ravshan Ermatov 2003-yildan UEFA hakami maqomini olgan.", False)],
      "4 – noto‘g‘ri: 2003-yildan FIFA hakami.")
t.MUL([("Ravshan Ermatov jahon chempionatlari final bosqichida eng ko‘p – 9 uchrashuvni boshqargan.", True),
       ("O‘zbekistonda 5 ta olimpiya zaxiralari kolleji faoliyat ko‘rsatmoqda.", True),
       ("Belbog‘li kurash federatsiyasi 1992-yilda tuzilgan.", False)],
      "III noto‘g‘ri: 1992-yilda kurash federatsiyasi, 2001-yilda belbog‘li kurash federatsiyasi tuzildi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Termiz va Shahrisabzda ilk xalqaro kurash musobaqasi", "Milliy Olimpiya Qo‘mitasi XOQda tan olindi", "Xalqaro kurash Assotsiatsiyasi tuzildi", "kurash Osiyo o‘yinlari dasturiga kiritildi", "Ermatov dunyoning eng yaxshi hakami deb tan olindi", "Rio Olimpiadasi"],
      "1992 → 1993 → 1998 → 2003 → 2011 → 2016.")
t.VENN("Boks", "Kurash",
       [("2016-yilda 7 nafar sportchi Olimpiada medali olgan", 1), ("Hasanboy Do‘stmatov, Shahobiddin Zoirov", 1),
        ("milliy sport turi, 1998-yilda xalqaro assotsiatsiyasi tuzilgan", 2), ("2003-yilda Osiyo o‘yinlari dasturiga kiritilgan", 2),
        ("O‘zbekiston sportchilari jahon miqyosida tanilgan sport turi", 3)],
       "Boks – Rio, Do‘stmatov; kurash – milliy, assotsiatsiya; ikkalasida jahon yutuqlari.")
t.MAPN(UZ, ['Termiz', 'Shahrisabz', 'Toshkent', 'Nukus'],
       "1992-yilda milliy kurash bo‘yicha ilk xalqaro musobaqa o‘tkazilgan, O‘zbekistonning eng janubidagi shahar xaritada qaysi raqamda?",
       "1 – Termiz (Shahrisabz bilan birga).", ask_idx=0)

# 14-mavzu. O‘zbekistonda yoshlar siyosati
t = Topic('e11u14', 11314); TOPICS['e11u14'] = t
t.B("Mustaqillikdan keyin yoshlarni birlashtirish uchun tuzilgan dastlabki tashkilot qaysi?", "«Yoshlar ittifoqi»", "«Kamolot» jamg‘armasi", "«O‘zbekiston yoshlar ittifoqi»", "«Umid» jamg‘armasi", "«Yoshlar ittifoqi».")
t.B("«Kamolot» yoshlar jamg‘armasi qachon tuzildi?", "1996-yilda", "2001-yilda", "1991-yilda", "2017-yilda", "1996-yilda.")
t.B("«Kamolot» jamg‘armasi qachon «Kamolot» yoshlar ijtimoiy harakatiga aylantirildi?", "2001-yilda", "1996-yilda", "2008-yilda", "2017-yilda", "2001-yil, yoshlar qurultoyi.")
t.B("«Kamolot» yoshlar ijtimoiy harakati necha yoshdagi fuqarolarni birlashtirgan?", "14 yoshdan 28 yoshgacha", "18 yoshdan 30 yoshgacha", "14 yoshdan 22 yoshgacha", "16 yoshdan 25 yoshgacha", "14–28 yosh.")
t.B("«O‘zbekiston yoshlar ittifoqi» qachon tashkil etildi?", "2017-yil 30-iyunda", "2001-yilda", "1996-yilda", "2016-yilda", "2017-yil 30-iyun.")
t.B("«O‘zbekiston yoshlar ittifoqi» raisi bir vaqtda qaysi lavozimni egallaydi?", "Prezidentning Davlat maslahatchisi", "Bosh vazir o‘rinbosari", "Oliy Majlis spikeri", "Ta’lim vaziri", "Prezidentning Davlat maslahatchisi.")
t.B("O‘zbekiston aholisining necha foizdan ortig‘ini 30 yoshgacha bo‘lgan yoshlar tashkil etadi?", "60 foizdan", "30 foizdan", "80 foizdan", "45 foizdan", "60 foizdan ortig‘i.")
t.B("«Yoshlarga oid davlat siyosatining asoslari to‘g‘risida»gi qonun qachon qabul qilindi?", "1991-yil noyabrda", "2016-yilda", "1997-yilda", "2014-yilda", "1991-yil noyabr.")
t.B("Iqtidorli yoshlarning chet ellarda o‘qishini qo‘llab-quvvatlovchi «Umid» jamg‘armasi qachon tashkil etildi?", "1997-yilda", "1999-yilda", "2005-yilda", "2017-yilda", "1997-yilda.")
t.B("Zulfiya nomidagi davlat mukofoti qaysi yili ta’sis etildi?", "1999-yilda", "1997-yilda", "2014-yilda", "2017-yilda", "1999-yilda.")
t.B("«Zulfiya» mukofoti necha yoshdagi qizlarga beriladi?", "14 yoshdan 22 yoshgacha", "18 yoshdan 30 yoshgacha", "10 yoshdan 16 yoshgacha", "14 yoshdan 28 yoshgacha", "14–22 yosh.")
t.B("Muddatli harbiy xizmatni o‘tab bo‘lganlarga OTMga kirishda qanday imtiyoz berildi?", "eng ko‘p ballning 25 foizi miqdorida qo‘shimcha ball", "imtihonsiz qabul", "50 foiz chegirma", "bepul yotoqxona", "2005-yildagi qaror – 25 foiz qo‘shimcha ball.")
t.B("2016-yilgi «Yoshlarga oid davlat siyosati to‘g‘risida»gi qonunga ko‘ra kimlar yoshlar hisoblanadi?", "30 yoshgacha bo‘lgan shaxslar", "25 yoshgacha bo‘lganlar", "18 yoshgacha bo‘lganlar", "35 yoshgacha bo‘lganlar", "30 yoshgacha.")
t.B("2017-yilgi farmonga ko‘ra barcha harbiy akademik litseylarga qanday nom berildi?", "«Temurbeklar maktabi»", "«Mard o‘g‘lon»", "«Al-Xorazmiy maktabi»", "«Barkamol avlod»", "«Temurbeklar maktabi».")
t.B("Axborot-kommunikatsiya texnologiyalariga ixtisoslashgan maktab kimning nomi bilan atalgan?", "Muhammad al-Xorazmiy", "Mirzo Ulug‘bek", "Abu Rayhon Beruniy", "Ibn Sino", "Al-Xorazmiy maktabi.")
t.NAT("«Kamolot» yoshlar jamg‘armasi yoshlarning haqiqiy yetakchisiga aylana olmadi deb topildi.", "2001-yilda u «Kamolot» yoshlar ijtimoiy harakatiga aylantirildi", "jamg‘arma kengaytirildi", "yoshlar tashkilotlari taqiqlandi", "«Yoshlar ittifoqi» tiklandi", "Ijtimoiy harakatga aylantirildi.")
t.NAT("2017-yil 30-iyunda «Kamolot» YoIH qurultoyi bo‘lib o‘tdi.", "«Kamolot» tugatilib, «O‘zbekiston yoshlar ittifoqi» tashkil etildi", "«Kamolot» kengaytirildi", "yoshlar siyosati bekor qilindi", "«Umid» jamg‘armasi tuzildi", "Yoshlar ittifoqi tashkil etildi.")
t.TF("Yoshlar uchun 23 ta qonun va 100 dan ortiq me’yoriy-huquqiy hujjat qabul qilindi.", True, "To‘g‘ri.")
t.TF("2008-yil «Barkamol avlod yili» deb e’lon qilingan.", False, "Noto‘g‘ri: 2008-yil «Yoshlar yili», 2010-yil «Barkamol avlod yili».")
t.TF4([("2000-yil «Sog‘lom avlod yili» deb e’lon qilindi.", True),
       ("2014-yil «Sog‘lom bola yili» deb e’lon qilindi.", True),
       ("80 nafarga yaqin xotin-qiz «Nihol» mukofoti bilan taqdirlandi.", True),
       ("Al-Xorazmiy maktabiga o‘quvchilar 1-sinfdan qabul qilinadi.", False)],
      "4 – noto‘g‘ri: 5-sinfdan tanlov asosida qabul qilinadi.")
t.MUL([("Yoshlarni rag‘batlantirish uchun «Mard o‘g‘lon» mukofoti ta’sis etildi.", True),
       ("2017-yilga kelib «Zulfiya» mukofoti sovrindorlari soni 200 dan oshdi.", True),
       ("«Yoshlar ittifoqi» 1991-yilda tugatilib, «Kamolot» tuzildi.", False)],
      "III noto‘g‘ri: «Yoshlar ittifoqi» 1996-yilda tugatilgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["yoshlarga oid davlat siyosati asoslari to‘g‘risidagi qonun", "«Kamolot» yoshlar jamg‘armasi tuzildi", "«Umid» jamg‘armasi tashkil etildi", "Zulfiya nomidagi mukofot ta’sis etildi", "«Kamolot» yoshlar ijtimoiy harakati tuzildi", "«O‘zbekiston yoshlar ittifoqi» tashkil etildi"],
      "1991 → 1996 → 1997 → 1999 → 2001 → 2017.")
t.VENN("«Kamolot» YoIH", "«O‘zbekiston yoshlar ittifoqi»",
       [("2001-yilda yoshlar qurultoyida tuzilgan", 1), ("14–28 yoshdagi fuqarolarni birlashtirgan", 1),
        ("2017-yil 30-iyunda tashkil etilgan", 2), ("raisi Prezidentning Davlat maslahatchisi", 2),
        ("yoshlarning manfaatlarini himoya qiluvchi tashkilot", 3)],
       "Kamolot – 2001, 14–28; Yoshlar ittifoqi – 2017, Davlat maslahatchisi.")
t.MAPN(UZ, ['Toshkent', 'Qarshi', 'Nukus', 'Namangan'],
       "2001-yilda «Kamolot» yoshlar ijtimoiy harakati tuzilgan yoshlar qurultoyi o‘tgan shahar xaritada qaysi raqamda?",
       "1 – Toshkent.", ask_idx=0)
