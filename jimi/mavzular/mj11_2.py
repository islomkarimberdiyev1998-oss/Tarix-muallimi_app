from qlib import Topic
TOPICS = {}

# 5-mavzu. 1991–2017-yillarda Ukraina, Belarus va Moldova
t = Topic('e11j5', 11205); TOPICS['e11j5'] = t
t.B("Ukraina o‘z mustaqilligini qachon e’lon qildi?", "1991-yil 24-avgustda", "1991-yil 25-avgustda", "1991-yil 27-avgustda", "1991-yil 8-dekabrda", "1991-yil 24-avgust.")
t.B("Ukrainaning birinchi prezidenti kim?", "Leonid Kravchuk", "Viktor Yushchenko", "Pyotr Poroshenko", "Viktor Yanukovich", "Leonid Kravchuk.")
t.B("Ukrainada milliy valyuta – grivna qachon muomalaga kiritildi?", "1996-yilda", "1991-yilda", "1993-yilda", "2004-yilda", "1996-yilda; shu yili Konstitutsiya ham qabul qilindi.")
t.B("2004-yilgi saylovdagi norozilikdan so‘ng o‘tkazilgan uchinchi turda Ukraina prezidenti etib kim saylandi?", "«Bizning Ukraina» bloki yetakchisi Viktor Yushchenko", "Viktor Yanukovich", "Leonid Kravchuk", "Pyotr Poroshenko", "Viktor Yushchenko.")
t.B("2013-yilda Yevroittifoq bilan hamkorlik kelishuvini imzolashdan bosh tortgan Ukraina prezidenti kim?", "Viktor Yanukovich", "Viktor Yushchenko", "Pyotr Poroshenko", "Leonid Kravchuk", "Viktor Yanukovich.")
t.B("Kiyevdagi ommaviy norozilik chiqishlari ijtimoiy tarmoqlarda qanday nom oldi?", "«Yevromaydon»", "«Atirgullar inqilobi»", "«Baxmal inqilob»", "«Lolalar inqilobi»", "«Yevromaydon».")
t.B("2014-yilgi saylovda Ukraina prezidenti etib kim saylandi?", "Pyotr Poroshenko", "Vladimir Zelenskiy", "Viktor Yanukovich", "Aleksandr Lukashenko", "Pyotr Poroshenko.")
t.B("2015-yil fevralda Ukraina sharqidagi mojaroni hal etish bo‘yicha qaysi kelishuv imzolandi?", "«Minsk-2»", "«Minsk-1»", "Belovej kelishuvi", "Maastrixt shartnomasi", "«Minsk-2»: Germaniya, Fransiya, Rossiya, Ukraina.")
t.B("Belarusda Mustaqillik kuni sifatida qaysi sana nishonlanadi?", "3-iyul – Minskning 1944-yilda fashistlardan ozod qilingan kuni", "25-avgust", "8-dekabr", "27-avgust", "3-iyul.")
t.B("1994-yilgi saylovda Belarus prezidenti etib kim saylandi?", "Aleksandr Lukashenko", "Mircha Snegur", "Leonid Kravchuk", "Igor Dodon", "Aleksandr Lukashenko.")
t.B("Lukashenko tashabbusi bilan o‘tkazilgan referendumda qaysi tilga ham davlat tili maqomi berildi?", "rus tiliga", "polyak tiliga", "ukrain tiliga", "ingliz tiliga", "Belarus tili qatorida rus tiliga.")
t.B("Moldova o‘z mustaqilligini qachon e’lon qildi?", "1991-yil 27-avgustda", "1991-yil 24-avgustda", "1991-yil 25-avgustda", "1991-yil 16-dekabrda", "1991-yil 27-avgust.")
t.B("Moldova Respublikasining birinchi prezidenti kim?", "Mircha Snegur", "Igor Dodon", "Mayya Sandu", "Ion Iliesku", "Mircha Snegur.")
t.B("Moldovaning janubi-sharqidagi rusiyzabon aholi o‘z hududini qanday deb e’lon qildi?", "Dnestrbo‘yi Moldaviya Respublikasi", "Gagauz Respublikasi", "Bessarabiya", "Donetsk Xalq Respublikasi", "Dnestrbo‘yi Moldaviya Respublikasi.")
t.B("2017-yil mayda Moldova prezidentlik saylovida Rossiya bilan yaxshi munosabatlar tarafdori bo‘lgan kim g‘olib chiqdi?", "Igor Dodon", "Mircha Snegur", "Mayya Sandu", "Viktor Yanukovich", "Igor Dodon.")
t.NAT("2004-yilgi saylovda Viktor Yanukovich g‘olib deb e’lon qilindi.", "ommaviy norozilik namoyishlari bo‘lib, uchinchi turda Yushchenko saylandi", "Yanukovich darhol tan olindi", "Ukraina MDHdan chiqdi", "Minsk kelishuvi imzolandi", "Uchinchi tur – Yushchenko g‘alabasi.")
t.NAT("Moldovaning Ruminiya bilan integratsiyalashuvi jarayonida rusiyzabon aholida ayirmachilik kuchaydi.", "qonli to‘qnashuv bo‘lib, urush Rossiya armiyasi aralashgach to‘xtatildi", "Moldova Ruminiyaga qo‘shildi", "Dnestrbo‘yi Ukrainaga qo‘shildi", "mojaro BMT qarori bilan hal bo‘ldi", "Urush Rossiya armiyasi aralashgach to‘xtadi.")
t.NAT("1996-yilda birinchi Umumbelarus xalq yig‘ini rivojlanishning asosiy yo‘nalishlarini tasdiqladi.", "asta-sekin iqtisodiy yuksalish boshlanib, 2000-yilga kelib ko‘rsatkichlar inqirozdan oldingi darajadan oshdi", "iqtisodiyot butunlay izdan chiqdi", "Belarus Rossiya tarkibiga kirdi", "Belarus YIga a’zo bo‘ldi", "Iqtisodiy yuksalish kuzatildi.")
t.TF("XXI asr boshlariga kelib Ukrainada kapitalistik iqtisodiyot yaratildi.", True, "To‘g‘ri.")
t.TF("Moldova mineral resurslarga boy industrial mamlakatdir.", False, "Noto‘g‘ri: mineral resurslar yo‘q, iqtisodiyot qishloq xo‘jaligiga asoslangan, agrar-industrial mamlakat.")
t.TF4([("1994-yilgi Konstitutsiyaga ko‘ra Belarus unitar, demokratik, ijtimoiy-huquqiy davlat deb e’lon qilindi.", True),
       ("Rossiya va Belarus o‘rtasida «Ittifoq davlatni tuzish to‘g‘risida» shartnoma imzolandi.", True),
       ("2014-yil sentyabrdagi Minsk kelishuvidan keyin Ukraina sharqida janglar butunlay to‘xtadi.", False),
       ("Moldova Yevropaning eng kambag‘al mamlakatlaridan biri hisoblanadi.", True)],
      "3 – noto‘g‘ri: 2015-yil yanvarda janglar yana boshlandi.")
t.MUL([("1996-yilda qabul qilingan Ukraina Konstitutsiyasi davlat qurilishining huquqiy asosi bo‘ldi.", True),
       ("Belarusning asosiy savdo hamkorlari Rossiya va boshqa MDH davlatlaridir.", True),
       ("Grivna muomalaga kiritilgach, Ukrainaga chet el investitsiyalari oqib keldi va grivna mustahkamlandi.", False)],
      "III noto‘g‘ri: investitsiya kelmadi, grivna tez qadrsizlandi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Ukraina mustaqilligini e’lon qildi", "Lukashenko Belarus prezidenti etib saylandi", "grivna muomalaga kiritildi", "Yushchenko Ukraina prezidenti etib saylandi", "Poroshenko Ukraina prezidenti etib saylandi", "«Minsk-2» kelishuvi imzolandi"],
      "1991 → 1994 → 1996 → 2004 → 2014 → 2015.")
t.VENN("Ukraina", "Belarus",
       [("milliy valyutasi – grivna", 1), ("«Yevromaydon» namoyishlari bo‘lgan", 1),
        ("Mustaqillik kuni – 3-iyul", 2), ("rus tiliga ham davlat tili maqomi berilgan", 2),
        ("1991-yilda SSSRni tugatish haqidagi qarorni qabul qilgan davlatlardan biri", 3)],
       "Ukraina – grivna, Yevromaydon; Belarus – 3-iyul, rus tili; ikkalasi 1991-yil 8-dekabr kelishuvi qatnashchisi.")
t.MAPN('europe', ['Minsk', 'Kiyev', 'Kishinyov', 'Varshava'],
       "2014–2015-yillarda Ukraina sharqidagi mojaroni to‘xtatish bo‘yicha kelishuvlar imzolangan shahar xaritada qaysi raqamda?",
       "1 – Minsk.", ask_idx=0)

# 6-mavzu. 1991–2017-yillarda Boltiqbo‘yi davlatlari
t = Topic('e11j6', 11206); TOPICS['e11j6'] = t
t.B("Boltiqbo‘yi respublikalariga qaysi davlatlar kiradi?", "Latviya, Litva va Estoniya", "Polsha, Litva va Belarus", "Finlandiya, Shvetsiya va Daniya", "Latviya, Belarus va Ukraina", "Latviya, Litva, Estoniya.")
t.B("Boltiqbo‘yi respublikalarida boshlangan ommaviy namoyishlar qanday tashkilotlarning tuzilishiga olib keldi?", "xalq frontlarining", "kommunistik partiyalarning", "Sovetlarning", "GKCHPning", "Xalq frontlari.")
t.B("Latviya, Litva va Estoniya amalda SSSR tarkibidan qachon chiqdi?", "1990-yilda", "1986-yilda", "1993-yilda", "2004-yilda", "1990-yilda.")
t.B("Boltiqbo‘yi davlatlari XXI asr boshiga kelib qaysi tashkilotlarga a’zo bo‘ldi?", "YI va NATOga", "MDH va SHHTga", "BRIKS va SHHTga", "MDH va KXShTga", "YI va NATO.")
t.B("Yevroittifoqqa Latviya, Litva va Estoniya qaysi shahardagi uchrashuvda taklif qilindi?", "Kopengagenda (2002)", "Maastrixtda (1993)", "Bryusselda (1996)", "Strasburgda (1999)", "2002-yil, Kopengagen.")
t.B("2002-yilgi Kopengagen uchrashuvida Yevroittifoqqa nechta yangi a’zo taklif qilindi?", "o‘nta", "beshta", "o‘n beshta", "uchta", "O‘nta.")
t.B("Rossiya bilan Boltiqbo‘yi davlatlari o‘rtasida qaysi masalalarda tortishuvlar bo‘ldi?", "u yerda yashovchi rusiyzabon aholi huquqlari va hududiy masalalar", "Qora dengiz floti", "Kuril orollari", "gaz quvurlari narxi", "Rusiyzabon aholi huquqlari va hududiy masalalar.")
t.B("Yevroittifoqqa taklif qilingan yangi davlatlarga ichki muammolarini hal qilish uchun qancha subsidiya ajratildi?", "1 milliard yevro", "10 milliard yevro", "100 million yevro", "1 trillion yevro", "1 mlrd yevro.")
t.NAT("Boltiqbo‘yi respublikalarida xalq frontlari tashkil qilindi.", "1990-yilda bu respublikalar amalda SSSR tarkibidan chiqdi", "respublikalar MDH ta’sischisi bo‘ldi", "SSSR mustahkamlandi", "GKCHP tuzildi", "1990-yilda SSSRdan chiqdi.")
t.NAT("Yevroittifoqqa taklif qilingan davlatlar uchun o‘tish davri belgilandi.", "ular qonunchiligini, moliyaviy va iqtisodiy tizimini yagona Yevropa talablariga moslashtirishi lozim edi", "ular darhol yevroga o‘tdi", "ular MDHga a’zo bo‘ldi", "ularga a’zolik rad etildi", "Qonunchilikni moslashtirish talab qilindi.")
t.TF("1991-yil oxirigacha Latviya, Litva va Estoniyadan tashqari barcha sobiq sovet respublikalari MDH tarkibiga kirdi.", True, "To‘g‘ri.")
t.TF("Boltiqbo‘yi davlatlari MDHning ta’sischilari hisoblanadi.", False, "Noto‘g‘ri: ular MDHga kirmagan.")
t.TF4([("Xalq frontlari Latviya, Litva va Estoniyada tuzilgan.", True),
       ("2002-yil Kopengagen uchrashuvida Turkiyaning YIga qabul qilinishi masalasi hal qilindi.", False),
       ("Kopengagenda taklif qilinganlar qatorida Polsha va Chexiya ham bor edi.", True),
       ("Boltiqbo‘yi davlatlari XXI asr boshida NATOga a’zo bo‘ldi.", True)],
      "2 – noto‘g‘ri: Turkiya masalasi hal qilinmadi.")
t.MUL([("Boltiqbo‘yi davlatlarida ko‘p sonli rusiyzabon aholi yashaydi.", True),
       ("Boltiqbo‘yi respublikalari 1990-yilda amalda SSSR tarkibidan chiqdi.", True),
       ("Latviya, Litva va Estoniya 2009-yilda MDHdan chiqdi.", False)],
      "III noto‘g‘ri: 2009-yilda MDHdan Gruziya chiqqan; Boltiqbo‘yi davlatlari unga a’zo bo‘lmagan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Boltiqbo‘yi respublikalari amalda SSSR tarkibidan chiqdi", "SSSR tugatilganligi e’lon qilindi", "Maastrixt shartnomasi kuchga kirdi", "Kopengagenda o‘nta davlat YIga taklif qilindi"],
      "1990 → 1991 → 1993 → 2002.")
t.VENN("Boltiqbo‘yi davlatlari", "Gruziya",
       [("MDHga umuman a’zo bo‘lmagan", 1), ("2002-yilda YIga taklif qilingan", 1),
        ("2009-yilda MDH tarkibidan chiqqan", 2), ("«Atirgullar inqilobi» bo‘lgan", 2),
        ("sobiq sovet respublikasi", 3)],
       "Boltiqbo‘yi – MDHda bo‘lmagan, YI; Gruziya – 2009, Atirgullar inqilobi; ikkalasi sobiq sovet respublikasi.")
t.MAPN('europe', ['Varshava', 'Riga', 'Vilnyus', 'Minsk'],
       "Boltiqbo‘yi davlatlaridan biri – Latviyaning poytaxti xaritada qaysi raqamda?",
       "2 – Riga; 3 – Vilnyus (Litva).", ask_idx=1)

# 7-mavzu. 1991–2017-yillarda Kavkazorti davlatlari
t = Topic('e11j7', 11207); TOPICS['e11j7'] = t
t.B("Ozarbayjonda mustaqillikning tiklangan kuni sifatida qaysi sana nishonlanadi?", "18-oktyabr", "9-aprel", "21-sentyabr", "28-may", "18-oktyabr.")
t.B("Mustaqil Ozarbayjon Respublikasi qaysi davlatning huquqiy vorisi hisoblanadi?", "1918-yilda tashkil etilgan Ozarbayjon Demokratik Respublikasining", "Ozarbayjon SSRning", "Usmonli saltanatining", "Safaviylar davlatining", "1918-yilgi Ozarbayjon Demokratik Respublikasi.")
t.B("1992-yil mayda Bokudagi davlat to‘ntarishi natijasida qaysi prezident ag‘darildi?", "Ayaz Mutalibov", "Abulfayz Elchibey", "Haydar Aliyev", "Ilhom Aliyev", "Ayaz Mutalibov.")
t.B("1993-yilgi saylovda Ozarbayjon prezidenti etib kim saylandi?", "Haydar Aliyev", "Abulfayz Elchibey", "Ilhom Aliyev", "Ayaz Mutalibov", "Haydar Aliyev.")
t.B("Tog‘li Qorabog‘ uchun Armaniston va Ozarbayjon o‘rtasidagi urushda o‘t ochishni to‘xtatish kelishuviga qachon erishildi?", "1994-yilda", "1991-yilda", "2003-yilda", "2008-yilda", "1994-yilda.")
t.B("Gruziya Oliy Kengashi «Gruziya mustaqilligini tiklash to‘g‘risida akt»ni qachon qabul qildi?", "1991-yil 9-aprelda", "1991-yil 21-sentyabrda", "1991-yil 18-oktyabrda", "1992-yil iyunda", "1991-yil 9-aprel.")
t.B("Gruziyaning birinchi prezidenti etib saylangan muxolifat yetakchisi kim?", "Zviad Gamsaxurdiya", "Eduard Shevardnadze", "Mixail Saakashvili", "Georgiy Margvelashvili", "Zviad Gamsaxurdiya.")
t.B("Gamsaxurdiya ag‘darilgach hokimiyat kim boshchiligidagi Davlat Kengashiga o‘tdi?", "Eduard Shevardnadze", "Mixail Saakashvili", "Levon Ter-Petrosyan", "Haydar Aliyev", "Eduard Shevardnadze.")
t.B("2003-yilda Shevardnadzening iste’fosi va Saakashvili g‘alabasi bilan yakunlangan jarayonlar qanday nom oldi?", "«Atirgullar inqilobi»", "«Baxmal inqilob»", "«Lolalar inqilobi»", "«Yevromaydon»", "«Atirgullar inqilobi».")
t.B("2012-yilgi parlament saylovida Gruziyada qaysi partiya g‘olib chiqdi?", "«Gruziya orzusi»", "«Birlashgan milliy harakat»", "Gruziya xalq demokratik partiyasi", "«Bizning Ukraina»", "«Gruziya orzusi».")
t.B("1991-yil oktyabrda Armanistonning birinchi prezidenti etib kim saylandi?", "Levon Ter-Petrosyan", "Serj Sargsyan", "Nikol Pashinyan", "Robert Kocharyan", "Levon Ter-Petrosyan.")
t.B("Armanistonda «Armanistonning davlat mustaqilligi to‘g‘risida» deklaratsiya qaysi referendum natijalariga asosan qabul qilindi?", "1991-yil 21-sentyabrdagi", "1991-yil 9-apreldagi", "1991-yil 18-oktyabrdagi", "1990-yil martdagi", "1991-yil 21-sentyabr.")
t.NAT("Ozarbayjon Xalq frontining millatchilik ruhidagi mitinglari bo‘lib o‘tdi.", "Bokudagi armanlar qirg‘iniga bevosita turtki bo‘ldi", "Tog‘li Qorabog‘ muammosi hal bo‘ldi", "Haydar Aliyev hokimiyatga keldi", "Ozarbayjon MDHdan chiqdi", "Armanlar qirg‘iniga turtki bo‘ldi.")
t.NAT("2008-yil avgustda Gruziya, Rossiya, Janubiy Osetiya va Abxaziya ishtirokida harbiy to‘qnashuv bo‘ldi.", "Rossiya Abxaziya va Janubiy Osetiya mustaqilligini tan olib, ular bilan munosabat o‘rnatdi", "Gruziya Abxaziyani qaytarib oldi", "Gruziya MDHga qaytdi", "Janubiy Osetiya Gruziyaga qo‘shildi", "Rossiya ularning mustaqilligini tan oldi.")
t.NAT("Armanistonning Ozarbayjon va Turkiya bilan chegaralari amalda yopiq bo‘ldi.", "Rossiya Armanistonning mintaqadagi yagona ittifoqchisi bo‘lib qoldi", "Armaniston NATOga a’zo bo‘ldi", "Armaniston Eron bilan ittifoq tuzdi", "Tog‘li Qorabog‘ muammosi hal bo‘ldi", "Rossiyaga tayanish kuchaydi.")
t.TF("Saakashvili hukumati Gruziyada korrupsiyaga chek qo‘ydi.", True, "To‘g‘ri.")
t.TF("Tog‘li Qorabog‘ Armaniston hududida joylashgan, aholisi asosan ozarbayjonlar bo‘lgan avtonom viloyat edi.", False, "Noto‘g‘ri: Ozarbayjon hududida, aholisi asosan armanlar.")
t.TF4([("Haydar Aliyev 2003-yil dekabrda vafot etgach, prezident etib o‘g‘li Ilhom Aliyev saylandi.", True),
       ("1992-yil iyunda Shevardnadze gruzin-osetin urushini to‘xtatishga erishdi.", True),
       ("Gamsaxurdiya o‘n yil davomida Gruziyani boshqardi.", False),
       ("Ozarbayjon neft va gaz zaxirasiga boy.", True)],
      "3 – noto‘g‘ri: Gamsaxurdiya sakkiz oy prezident bo‘ldi.")
t.MUL([("Milliy Majlis Elchibeyni lavozimidan mahrum qilib, vakolatlarini Haydar Aliyevga topshirdi.", True),
       ("Gamsaxurdiya gruzin-abxaz mojarosini keltirib chiqardi.", True),
       ("Armanistonda mustaqillik uchun kurash faqat 1991-yildan keyin boshlangan.", False)],
      "III noto‘g‘ri: kurash 1980-yillardayoq Tog‘li Qorabog‘ muammosi bilan boshlangan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Gruziya mustaqilligini tiklash to‘g‘risida akt qabul qilindi", "Bokudagi to‘ntarishda Mutalibov ag‘darildi", "Haydar Aliyev Ozarbayjon prezidenti etib saylandi", "Tog‘li Qorabog‘da o‘t ochishni to‘xtatish kelishuvi", "«Atirgullar inqilobi»", "Rossiya–Gruziya harbiy to‘qnashuvi"],
      "1991 → 1992 → 1993 → 1994 → 2003 → 2008.")
t.VENN("Ozarbayjon", "Gruziya",
       [("Haydar Aliyev prezident bo‘lgan", 1), ("mustaqillik tiklangan kuni – 18-oktyabr", 1),
        ("«Atirgullar inqilobi» bo‘lgan", 2), ("Eduard Shevardnadze boshqargan", 2),
        ("Kavkazortidagi sobiq sovet respublikasi", 3)],
       "Ozarbayjon – Aliyev, 18-oktyabr; Gruziya – Atirgullar inqilobi, Shevardnadze; ikkalasi Kavkazorti.")
t.MAPN('kavkazorti', ['Boku', 'Yerevan', 'Tbilisi', 'Tog‘li Qorabog‘'],
       "1990-yilda Ozarbayjon Xalq fronti namoyish boshlagan va 1992-yil mayda davlat to‘ntarishi bo‘lgan shahar xaritada qaysi raqamda?",
       "1 – Boku.", ask_idx=0)

# 8-mavzu. 1991–2017-yillarda Markaziy Osiyo davlatlari
t = Topic('e11j8', 11208); TOPICS['e11j8'] = t
t.B("Qozog‘iston o‘z mustaqilligini qachon e’lon qildi?", "1991-yil 16-dekabrda", "1991-yil 31-avgustda", "1991-yil 9-sentyabrda", "1991-yil 27-oktyabrda", "1991-yil 16-dekabr.")
t.B("Qozog‘istonning milliy valyutasi tenge qachon muomalaga kiritildi?", "1993-yil noyabrda", "1991-yil dekabrda", "1994-yilda", "1998-yilda", "1993-yil noyabr.")
t.B("1994-yilda Qozog‘iston parlamenti poytaxtni qaysi shaharga ko‘chirishga qaror qildi?", "Oqmolaga", "Olmaotaga", "Chimkentga", "Qarag‘andaga", "Oqmola; 1998-yildan «Ostona».")
t.B("Qozog‘istonda 820 ga yaqin etno-madaniy birlashmalar qayerda joylashgan?", "tinchlik va totuvlik saroyi – Do‘stlik uyida", "Oq O‘rdada", "Parlament binosida", "Olmaota teatrida", "Do‘stlik uyida.")
t.B("1999-yildan Xalq Majlisi qaroriga ko‘ra kim umrbod davlat boshlig‘i bo‘ldi?", "Saparmurod Niyozov", "Gurbanguli Berdimuhamedov", "Nursulton Nazarboyev", "Emomali Rahmonov", "Saparmurod Niyozov (Turkmaniston).")
t.B("1998-yilda Turkmaniston YIM hajmi 1991-yilga nisbatan qanday o‘zgardi?", "ikki barobar kamaydi", "ikki barobar oshdi", "o‘zgarmadi", "uch barobar oshdi", "Ikki barobar kamaydi.")
t.B("Tojikiston o‘z mustaqilligini qachon e’lon qildi?", "1991-yil 9-sentyabrda", "1991-yil 31-avgustda", "1991-yil 16-dekabrda", "1991-yil 1-sentabrda", "1991-yil 9-sentyabr.")
t.B("Tojikistondagi fuqarolar urushi qaysi yillarda davom etdi?", "1992–1997-yillarda", "1991–1994-yillarda", "1994–2000-yillarda", "1990–1992-yillarda", "1992–1997; 150 mingga yaqin kishi halok bo‘ldi.")
t.B("1994-yilda Tojikiston prezidenti etib kim saylandi?", "Emomali Rahmonov", "Asqar Akayev", "Saparmurod Niyozov", "Kurmanbek Bakiyev", "Emomali Rahmonov.")
t.B("Qirg‘iziston o‘z mustaqilligini qachon e’lon qildi?", "1991-yil 31-avgustda", "1991-yil 9-sentyabrda", "1991-yil 16-dekabrda", "1991-yil 24-avgustda", "1991-yil 31-avgust.")
t.B("2005-yilda Qirg‘izistonda hokimiyatga Kurmanbek Bakiyevni olib kelgan voqea qanday nom oldi?", "«Lolalar inqilobi»", "«Atirgullar inqilobi»", "«Baxmal inqilob»", "«Yevromaydon»", "«Lolalar inqilobi».")
t.B("2010-yilda Bakiyev ag‘darilgach Qirg‘izistonda tartibni saqlash uchun kim boshchiligida muvaqqat hukumat tuzildi?", "Roza Otunbayeva", "Almazbek Atambayev", "Asqar Akayev", "Sooronboy Jeenbekov", "Roza Otunbayeva.")
t.B("Qirg‘iziston oltin qazib chiqarishda MDHda nechanchi o‘ringa chiqdi?", "uchinchi (Rossiya va O‘zbekistondan keyin)", "birinchi", "ikkinchi", "beshinchi", "Uchinchi o‘rin.")
t.NAT("Tojikistonda mustaqillikdan keyin mahalliy elitalar o‘rtasida hokimiyat uchun kurash boshlandi.", "1992–1997-yillarda fuqarolar urushi bo‘lib, 150 mingga yaqin kishi halok bo‘ldi", "Tojikiston MDHdan chiqdi", "Tojikiston Qozog‘istonga qo‘shildi", "iqtisodiyot darhol o‘sdi", "Fuqarolar urushi.")
t.NAT("Turkmanistonda tabiiy gazning juda katta zaxirasi mavjud.", "ko‘plab mamlakatlar va transmilliy korporatsiyalar o‘ziga jalb qilindi", "Turkmaniston qashshoqlashdi", "gaz eksporti taqiqlandi", "Turkmaniston OPECga a’zo bo‘ldi", "Investorlar jalb qilindi.")
t.NAT("Qirg‘izistonda 2000-yillardan sanoat korxonalari xususiylashtirildi, yerga xususiy mulkchilik joriy qilindi.", "iqtisodiy o‘sish jamiyatning barqarorlashuviga olib keldi", "fuqarolar urushi boshlandi", "oltin qazib olish to‘xtadi", "qashshoqlar soni oshdi", "Jamiyat barqarorlashdi.")
t.TF("Qozog‘istonda MDHda yagona uyg‘ur, koreys va nemis teatrlari ishlab turibdi.", True, "To‘g‘ri.")
t.TF("Asqar Akayev hokimiyatda turgan 15 yil ichida Qirg‘izistondagi ahvol tubdan yaxshilandi.", False, "Noto‘g‘ri: ahvol yetarli darajada yaxshilanmadi.")
t.TF4([("1993-yilgi Qozog‘iston konstitutsiyasida eng katta vakolatlar prezidentga berildi.", True),
       ("Saparmurod Niyozov 2006-yilda vafot etgach, Gurbanguli Berdimuhamedov prezident bo‘ldi.", True),
       ("Tojikiston SHHT va Kollektiv xavfsizlik shartnomasi tashkilotiga qo‘shildi.", True),
       ("1990-yillarda Qirg‘izistonda qashshoqlar soni aholining o‘ndan biridan oshmadi.", False)],
      "4 – noto‘g‘ri: qashshoqlar jami aholining yarmidan oshib ketdi.")
t.MUL([("Qozog‘iston iqtisodiyotining asosiy sohalari neft, gaz va metallurgiyadir.", True),
       ("Tojikiston tog‘li o‘lka bo‘lgani uchun gidroenergetika imkoniyatlari katta.", True),
       ("2011-yilda Qirg‘iziston prezidenti etib Sooronboy Jeenbekov saylandi.", False)],
      "III noto‘g‘ri: 2011-yilda Almazbek Atambayev, 2017-yilda Jeenbekov saylangan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["tenge muomalaga kiritildi", "Tojikiston Konstitutsiyasi qabul qilindi", "Oqmola «Ostona» deb atala boshladi", "Niyozov umrbod davlat boshlig‘i bo‘ldi", "«Lolalar inqilobi»", "Atambayev Qirg‘iziston prezidenti etib saylandi"],
      "1993 → 1994 → 1998 → 1999 → 2005 → 2011.")
t.VENN("Qozog‘iston", "Tojikiston",
       [("milliy valyutasi – tenge", 1), ("poytaxti Oqmolaga ko‘chirilgan", 1),
        ("1992–1997-yillarda fuqarolar urushi bo‘lgan", 2), ("gidroenergetika imkoniyatlari katta", 2),
        ("1991-yilda mustaqilligini e’lon qilgan Markaziy Osiyo davlati", 3)],
       "Qozog‘iston – tenge, Oqmola; Tojikiston – fuqarolar urushi, gidroenergetika; ikkalasi 1991-yilda mustaqil.")
t.MAPN('ca', ['Olmaota', 'Toshkent', 'Dushanbe', 'Ashxobod'],
       "1992–1997-yillarda fuqarolar urushi bo‘lgan davlatning poytaxti xaritada qaysi raqamda?",
       "3 – Dushanbe.", ask_idx=2)

# 9-mavzu. G‘arb mamlakatlarida integratsiya. Yevropa Ittifoqi
t = Topic('e11j9', 11209); TOPICS['e11j9'] = t
t.B("Yevropa Ittifoqining shiori qanday?", "«Xilma-xillik birligi»", "«Erkinlik, tenglik, birodarlik»", "«Birlikda kuch»", "«Tinchlik va taraqqiyot»", "«Xilma-xillik birligi».")
t.B("Yevropa Ittifoqining shtab-kvartirasi qayerda joylashgan?", "Bryusselda (Belgiya)", "Strasburgda", "Maastrixtda", "Lyuksemburgda", "Bryussel.")
t.B("Yevropa Ittifoqi a’zolari soni qachon 15 taga yetdi?", "1996-yilda", "1993-yilda", "2002-yilda", "2004-yilda", "1996-yilda.")
t.B("Yagona Yevropa fuqaroligini ta’minlagan shartnoma qaysi?", "Maastrixt shartnomasi", "Shengen shartnomasi", "Parij shartnomasi", "Rim shartnomasi", "Maastrixt shartnomasi, 1993-yilda kuchga kirgan.")
t.B("Yevropada yagona valyuta – yevro qachon joriy qilindi?", "2002-yilda", "1993-yilda", "1999-yilda", "1996-yilda", "2002-yilda (Buyuk Britaniyadan tashqari).")
t.B("Yevro joriy qilinganda qaysi davlat unga o‘tmadi?", "Buyuk Britaniya", "Germaniya", "Fransiya", "Italiya", "Buyuk Britaniya.")
t.B("1979–1998-yillarda Yevropa valyuta tizimida qo‘llanilgan Yevropa valyuta birligi qanday atalgan?", "ECU (ekyu)", "yevro", "marka", "frank", "ECU – European Currency Unit.")
t.B("Shengen shartnomasi qachon imzolangan?", "1985-yilda", "1951-yilda", "1957-yilda", "1992-yilda", "1985-yilda.")
t.B("Yevropa ko‘mir va po‘lat birlashmasini tuzish to‘g‘risidagi Parij shartnomasi qachon imzolangan?", "1951-yilda", "1957-yilda", "1978-yilda", "1985-yilda", "1951-yilda.")
t.B("Yevropa iqtisodiy hamjamiyati (YIH) qachon tuzilgan?", "1957-yilda", "1951-yilda", "1992-yilda", "1978-yilda", "1957-yilda.")
t.B("Buyuk Britaniyada Yevropa Ittifoqidan chiqish bo‘yicha referendum qachon o‘tkazildi?", "2016-yil iyunda", "2020-yil 31-yanvarda", "2002-yilda", "2012-yilda", "2016-yil iyun.")
t.B("Yevropa Ittifoqi qachon tinchlik bo‘yicha Nobel mukofotiga sazovor bo‘ldi?", "2012-yilda", "2002-yilda", "1993-yilda", "2016-yilda", "2012-yilda.")
t.B("Yevropa integratsiyasi 1990-yillardan qaysi ikki yo‘nalishda rivojlandi?", "yangi a’zolarni qabul qilish va siyosiy munosabatlarni chuqurlashtirish", "harbiy blok tuzish va qurollanish", "mustamlakalar olish va savdo", "SSSR bilan birlashish va rejali iqtisod", "Kengayish va chuqurlashish.")
t.NAT("1993-yilda Maastrixt shartnomasi kuchga kirdi.", "YI fuqarolari vizasiz istalgan a’zo mamlakatda yashab, mahalliy saylovlarda qatnasha oladigan bo‘ldi", "YI tarqalib ketdi", "yevro bekor qilindi", "Buyuk Britaniya YIdan chiqdi", "Yagona Yevropa fuqaroligi.")
t.NAT("2002-yilda yagona valyuta – yevro joriy qilindi.", "YI davlatlari yanada yaqinlashdi", "YI tarqaldi", "Shengen zonasi bekor qilindi", "Germaniya YIdan chiqdi", "Davlatlar yanada yaqinlashdi.")
t.NAT("YIda Germaniya va Fransiyaning siyosiy bosimidan norozilik kuchaydi.", "2016-yilda Buyuk Britaniyada YIdan chiqish bo‘yicha referendum o‘tkazildi", "Fransiya YIdan chiqdi", "yevro bekor qilindi", "Turkiya YIga qabul qilindi", "Breksit referendumi.")
t.TF("Yevroparlamentga to‘g‘ridan to‘g‘ri saylovlar o‘tkaziladigan bo‘ldi.", True, "To‘g‘ri.")
t.TF("2002-yilgi Kopengagen uchrashuvida Turkiya Yevropa Ittifoqiga qabul qilindi.", False, "Noto‘g‘ri: bu masala hal qilinmadi.")
t.TF4([("Yevropa Ittifoqiga amalda konfederatsiya tipidagi yagona davlat tuzilmasi sifatida qarash mumkin bo‘ldi.", True),
       ("Yevroatlantika integratsiyasi G‘arbiy Yevropa bilan Shimoliy Amerikaning yaqinlashuvi yo‘lidan bordi.", True),
       ("YI faqat iqtisodiy birikma bo‘lib qolgan, umumiy boshqaruv institutlariga ega emas.", False),
       ("1992-yilda Yevropa Iqtisodiy Hamjamiyatiga asoslangan Yevropa Ittifoqi tashkil etildi.", True)],
      "3 – noto‘g‘ri: YI umumiy valyuta va boshqaruv institutlariga ega siyosiy tashkilotga aylandi.")
t.MUL([("Qonunchilikni birxillashtirish huquqiy normalarning yagona Yevropa tizimi shakllanishiga olib keldi.", True),
       ("YIda kelishilgan yagona tashqi va mudofaa siyosati olib borildi.", True),
       ("Maastrixt shartnomasi 1985-yilda kuchga kirgan.", False)],
      "III noto‘g‘ri: 1993-yilda kuchga kirgan; 1985-yil – Shengen shartnomasi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Yevropa ko‘mir va po‘lat birlashmasi to‘g‘risidagi Parij shartnomasi", "Yevropa iqtisodiy hamjamiyatining tuzilishi", "Yevropa valyuta tizimining yaratilishi", "Shengen shartnomasining imzolanishi", "Maastrixt shartnomasining kuchga kirishi", "yevroning joriy qilinishi"],
      "1951 → 1957 → 1978 → 1985 → 1993 → 2002.")
t.VENN("Maastrixt shartnomasi", "Shengen shartnomasi",
       [("1993-yilda kuchga kirgan", 1), ("yagona Yevropa fuqaroligini ta’minlagan", 1),
        ("1985-yilda imzolangan", 2), ("ichki chegaralarda pasport nazoratini bekor qilgan", 2),
        ("Yevropa integratsiyasining muhim bosqichi", 3)],
       "Maastrixt – 1993, fuqarolik; Shengen – 1985, chegaralar; ikkalasi integratsiya bosqichi.")
t.MAPN('europe', ['London', 'Parij', 'Berlin', 'Rim'],
       "Yevro joriy qilinganda unga o‘tmagan va 2016-yilda YIdan chiqish bo‘yicha referendum o‘tkazgan davlatning poytaxti xaritada qaysi raqamda?",
       "1 – London.", ask_idx=0)
