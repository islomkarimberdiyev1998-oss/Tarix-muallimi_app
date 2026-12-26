"""Attestatsiya namunasi · 4-variant (50 savol): 1–35 – tarix, 36–50 – kasb standarti va pedagogik mahorat.
Qolip att_y.py dagidek: (cat, matn, [TO‘G‘RI, xato, xato, xato], rasm?) – att_y.py VARIANTS ga ulanadi.
"""
T, PM, KS = 'Tarix', 'Pedagogik mahorat', 'Kasb standarti'

V4 = [
    # 1
    (T, "Qadimgi xalqlarni ular yaratgan yozuv bilan moslashtiring.\n"
        "1) shumerlar\n2) finikiyaliklar\n3) qadimgi misrliklar\n4) qadimgi yunonlar\n"
        "a) loy taxtachalarga bitilgan mixxat;\n"
        "b) 22 ta undosh harfdan iborat alifbo;\n"
        "c) papirusga bitilgan iyeroglif yozuv;\n"
        "d) unli harflar qo‘shilgan alifbo;\n"
        "e) tugunli yozuv – kipu.",
     ["1-a, 2-b, 3-c, 4-d", "1-c, 2-b, 3-a, 4-d", "1-a, 2-d, 3-c, 4-b", "1-a, 2-b, 3-c, 4-e"]),
    # 2
    (T, "Xammurapi qonunlariga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) mil. avv. XVIII asrda Bobil podsholigida tuzilgan;\n"
        "2) qonunlar tosh ustunga mixxatda o‘yib yozilgan;\n"
        "3) jazo jabrlanuvchi va aybdorning ijtimoiy mavqeiga qarab belgilangan;\n"
        "4) qonunlar Qadimgi Misr fir’avni tomonidan joriy etilgan;\n"
        "5) qonunlar to‘plamida qullik butunlay taqiqlangan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 5", "1, 3, 4"]),
    # 3
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Gavgamela jangi\n2) Rimda respublika o‘rnatilishi\n3) Karfagenning vayron etilishi\n"
        "4) Marafon jangi\n5) Salamin dengiz jangi",
     ["2, 4, 5, 1, 3", "4, 2, 5, 1, 3", "2, 5, 4, 1, 3", "2, 4, 5, 3, 1"]),
    # 4
    (T, "Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.\n"
        "a) Perikl davrida demokratiya gullab-yashnagan;\n"
        "b) davlatni bir vaqtda ikki shoh boshqargan;\n"
        "c) ilotlar mehnatidan foydalanilgan;\n"
        "d) qadimgi yunon polisi bo‘lgan;\n"
        "e) Peloponnes urushida g‘olib chiqqan;\n"
        "f) mil. avv. 490-yilda Marafon jangida forslarni yenggan.",
     ["I-a, f; II-b, c, e; III-d", "I-a, c; II-b, e; III-d, f", "I-a, f; II-b, e; III-c, d", "I-f; II-b, c, e; III-a, d"],
     ('venn', 'Afina', 'Sparta')),
    # 5
    (T, "Xitoy manbalarida «Davan» deb atalgan, 70 dan ortiq katta-kichik shaharlari bo‘lgan, «samoviy otlari» bilan "
        "mashhur bo‘lgan qadimgi davlatni aniqlang.",
     ["Qadimgi Farg‘ona", "Qang‘ davlati", "Baqtriya", "Qadimgi Xorazm"]),
    # 6
    (T, "Kushon podsholigiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) eng yuksak taraqqiyoti Kanishka hukmronligi davriga to‘g‘ri keladi;\n"
        "2) poytaxtlaridan biri Purushapura (hozirgi Peshovar) bo‘lgan;\n"
        "3) buddaviylik keng tarqalgan;\n"
        "4) Aleksandr Makedonskiy tomonidan tugatilgan;\n"
        "5) mil. avv. VI asrda tashkil topgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 5", "1, 3, 4"]),
    # 7
    (T, "Shaxslarni ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Spartak\n2) Gay Yuliy Sezar\n3) Oktavian\n4) Odoakr\n"
        "a) mil. avv. 74-yilda Kapuyadagi gladiatorlar qo‘zg‘olonini boshlagan;\n"
        "b) Galliyani bosib olgan, mil. avv. 44-yilda fitnachilar tomonidan o‘ldirilgan;\n"
        "c) mil. avv. 27-yilda senatdan «Avgust» unvonini olgan;\n"
        "d) 476-yilda so‘nggi G‘arbiy Rim imperatorini taxtdan tushirgan;\n"
        "e) imperiya poytaxtini Konstantinopolga ko‘chirgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-c, 4-e"]),
    # 8
    (T, "552-yilda Oltoy va Mo‘g‘uliston hududida tashkil topgan, asoschisi Bumin bo‘lgan, 603-yilda Sharqiy va G‘arbiy "
        "qismlarga bo‘lingan davlatni aniqlang.",
     ["Turk xoqonligi", "Eftaliylar davlati", "Xunnu davlati", "Qoraxoniylar davlati"]),
    # 9
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Bag‘dod shahriga asos solinishi\n2) Muhammad payg‘ambarning Makkadan Madinaga hijrati\n"
        "3) Talas jangi\n4) Abbosiylarning hokimiyatga kelishi\n5) Qutayba ibn Muslimning Buxoroni egallashi",
     ["2, 5, 4, 3, 1", "2, 5, 3, 4, 1", "5, 2, 4, 3, 1", "2, 4, 5, 3, 1"]),
    # 10
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "892-yilda … A … butun Movarounnahrning amiri bo‘ldi. 900-yilda u Balx yaqinida … B … sulolasi vakili "
        "Amr ibn Laysni yengdi. 999-yilda Buxoro … C … tomonidan egallanib, Somoniylar davlati qulab tushdi.\n"
        "1) Ismoil Somoniy\n2) Safforiylar\n3) Qoraxoniylar\n4) G‘aznaviylar\n5) Tohiriylar\n6) Nasr ibn Ahmad",
     ["A-1, B-2, C-3", "A-6, B-2, C-3", "A-1, B-5, C-3", "A-1, B-2, C-4"]),
    # 11
    (T, "Allomalarni ularning asarlari bilan moslashtiring.\n"
        "1) Abu Ali ibn Sino\n2) Muhammad Muso al-Xorazmiy\n3) Abu Rayhon Beruniy\n4) Imom Buxoriy\n"
        "a) «Tib qonunlari»;\nb) «Al-jabr val-muqobala»;\nc) «Qadimgi xalqlardan qolgan yodgorliklar»;\n"
        "d) «Al-Jome’ as-sahih»;\ne) «Qutadg‘u bilig».",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-b, 3-c, 4-e"]),
    # 12
    (T, "Jaloliddin Manguberdi faoliyatiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 1221-yilda Parvon jangida mo‘g‘ul qo‘shinini yenggan;\n"
        "2) 1221-yilda Sind daryosi bo‘yidagi jangda Chingizxondan yengilgan;\n"
        "3) 1231-yilda halok bo‘lgan;\n"
        "4) mo‘g‘ul bosqini arafasida O‘tror hokimi bo‘lgan;\n"
        "5) Chingizxon bilan sulh tuzib, unga o‘lpon to‘lagan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 13
    (T, "Temuriylarni ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Shohrux\n2) Mirzo Ulug‘bek\n3) Husayn Boyqaro\n4) Zahiriddin Muhammad Bobur\n"
        "a) davlat poytaxtini Hirotga ko‘chirgan;\n"
        "b) Samarqandda rasadxona qurdirgan;\n"
        "c) uning davrida Alisher Navoiy vazir bo‘lgan;\n"
        "d) 1526-yilda Panipat jangida g‘alaba qozongan;\n"
        "e) 1402-yilda Anqara jangida g‘alaba qozongan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-e, 2-b, 3-c, 4-d"]),
    # 14
    (T, "1519–1521-yillarda Asteklar davlatini bosib olgan ispan konkistadorini aniqlang.",
     ["Ernan Kortes", "Fransisko Pissaro", "Amerigo Vespuchchi", "Vasko da Gama"]),
    # 15
    (T, "Shaxslarni ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Martin Lyuter\n2) Jan Kalvin\n3) Genrix VIII\n4) Ignatiy Loyola\n"
        "a) 1517-yilda Vittenbergda 95 tezisni e’lon qilgan;\n"
        "b) Jenevada cherkov islohotini o‘tkazgan, «taqdiri azal» ta’limotini ilgari surgan;\n"
        "c) 1534-yilda Angliya cherkovining oliy boshlig‘i deb e’lon qilingan;\n"
        "d) iyezuitlar ordeniga asos solgan;\n"
        "e) «Utopiya» asarini yozgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-e, 4-d", "1-a, 2-d, 3-c, 4-b"]),
    # 16
    (T, "Buxoro tarixiga oid voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Nodirshohning Buxoroga yurishi\n2) Abdullaxon II ning vafoti\n"
        "3) mang‘it Muhammad Rahimbiyning taxtga chiqishi\n4) Ashtarxoniylar sulolasining hokimiyatga kelishi",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    # 17
    (T, "XVII asrda Xiva xoni bo‘lgan, «Shajarayi turk» va «Shajarayi tarokima» asarlarini yozgan hukmdorni aniqlang.",
     ["Abulg‘ozi Bahodirxon", "Muhammad Rahimxon II (Feruz)", "Asfandiyorxon", "Ilbarsxon"]),
    # 18
    (T, "Qo‘qon xonlarini ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Shohruxbiy\n2) Olimxon\n3) Umarxon\n4) Xudoyorxon\n"
        "a) 1709-yilda xonlikka asos solgan;\n"
        "b) Toshkentni xonlikka qo‘shib olgan, sulolada birinchi bo‘lib «xon» unvonini olgan;\n"
        "c) «Amiriy» taxallusi bilan she’rlar yozgan, saroyida adabiy muhit shakllangan;\n"
        "d) bir necha marta taxtga chiqqan, 1875-yilgi qo‘zg‘olon natijasida taxtdan ag‘darilgan;\n"
        "e) 1598-yilda vafot etgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-c, 3-b, 4-d", "1-a, 2-b, 3-c, 4-e"]),
    # 19
    (T, "1916-yilgi xalq qo‘zg‘olonining bevosita sababini aniqlang.",
     ["Mahalliy erkak aholini front orti ishlariga safarbar qilish to‘g‘risidagi podsho farmoni (1916-yil 25-iyun)",
      "Turkiston muxtoriyatining sovet qo‘shinlari tomonidan tugatilishi",
      "Qo‘qon xonligining tugatilib, Farg‘ona viloyati tuzilishi",
      "Turkistonda yer-suv islohotining o‘tkazilishi"]),
    # 20
    (T, "Jadid ma’rifatparvarlarini ularga oid ma’lumotlar bilan moslashtiring.\n"
        "1) Ismoil Gaspirali\n2) Mahmudxo‘ja Behbudiy\n3) Abdurauf Fitrat\n4) Abdulla Qodiriy\n"
        "a) Bog‘chasaroyda «Tarjimon» gazetasini chiqargan, «usuli jadid» maktabi asoschisi;\n"
        "b) «Padarkush» dramasini yozgan;\n"
        "c) «Munozara» va «Hind sayyohining bayoni» asarlarini yozgan;\n"
        "d) «O‘tkan kunlar» romanini yozgan;\n"
        "e) «Turkiy guliston yoxud axloq» asarini yozgan.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-e, 4-d", "1-a, 2-c, 3-b, 4-d"]),
    # 21
    (T, "Birinchi jahon urushi boshlanishiga bahona bo‘lgan voqeani aniqlang.",
     ["1914-yil 28-iyunda Sarayevoda Avstriya-Vengriya taxt vorisi Frans Ferdinandning o‘ldirilishi",
      "Germaniyaning Polshaga hujumi",
      "Nemis suv osti kemasi tomonidan «Luzitaniya» layneri cho‘ktirilishi",
      "Yaponiyaning Pyorl-Xarborga hujumi"]),
    # 22
    (T, "1919-yilgi Versal tinchlik shartnomasiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Elzas va Lotaringiya Fransiyaga qaytarildi;\n"
        "2) Germaniya armiyasi 100 ming kishi bilan cheklandi;\n"
        "3) Germaniya barcha mustamlakalaridan mahrum bo‘ldi;\n"
        "4) Germaniya Antanta tarkibiga qabul qilindi;\n"
        "5) Germaniyaga Avstriya bilan birlashishga ruxsat berildi.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 23
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) O‘zbekiston SSRning tuzilishi\n2) Turkiston ASSRning tuzilishi\n3) Xorazm Xalq Sovet Respublikasining tuzilishi\n"
        "4) Buxoro Xalq Sovet Respublikasining tuzilishi\n5) Tojikiston SSRning O‘zbekiston SSR tarkibidan ajralib chiqishi",
     ["2, 3, 4, 1, 5", "2, 4, 3, 1, 5", "3, 2, 4, 1, 5", "2, 3, 4, 5, 1"]),
    # 24
    (T, "Ikkinchi jahon urushi voqealarini xronologik ketma-ketlikda joylashtiring.\n"
        "1) Kursk jangi\n2) Yaponiyaning Pyorl-Xarborga hujumi\n3) ittifoqchilarning Normandiyaga desant tushirishi\n"
        "4) Stalingrad jangi\n5) Midvey atrofidagi dengiz jangi",
     ["2, 5, 4, 1, 3", "2, 4, 5, 1, 3", "5, 2, 4, 1, 3", "2, 5, 1, 4, 3"]),
    # 25
    (T, "Xaritada raqamlar bilan belgilangan shaharlarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) 1 raqami bilan belgilangan shahar\n2) 2 raqami bilan belgilangan shahar\n3) 3 raqami bilan belgilangan shahar\n"
        "a) 1865-yilda general M. Chernyayev qo‘shinlari tomonidan egallangan;\n"
        "b) Qo‘qon xonligining poytaxti bo‘lgan;\n"
        "c) 1898-yilda Dukchi eshon boshchiligidagi qo‘zg‘olon bo‘lgan;\n"
        "d) Xiva xonligining poytaxti bo‘lgan.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"],
     ('map', [65, 38.5, 74.5, 43.5], [('1', 69.24, 41.31), ('2', 70.94, 40.53), ('3', 72.34, 40.78)])),
    # 26
    (T, "Yillarni ularda sodir bo‘lgan voqealar bilan moslashtiring.\n"
        "1) 1949-yil\n2) 1955-yil\n3) 1962-yil\n4) 1989-yil\n"
        "a) NATO tuzildi;\nb) Varshava Shartnomasi Tashkiloti tuzildi;\nc) Karib (Kuba) inqirozi yuz berdi;\n"
        "d) Berlin devori qulatildi;\ne) Birlashgan Millatlar Tashkiloti tuzildi.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-e, 2-b, 3-c, 4-d"]),
    # 27
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1990-yil 20-iyunda O‘zbekiston SSR Oliy Kengashi … A … qabul qildi. 1991-yil 31-avgustda … B … . "
        "1991-yil 29-dekabrda … C … o‘tkazildi.\n"
        "1) Mustaqillik deklaratsiyasini\n2) O‘zbekiston Respublikasining davlat mustaqilligi e’lon qilindi\n"
        "3) umumxalq referendumi va Prezident saylovi\n4) Konstitutsiyani\n5) O‘zbekiston BMTga a’zo bo‘ldi",
     ["A-1, B-2, C-3", "A-4, B-2, C-3", "A-1, B-5, C-3", "A-1, B-2, C-5"]),
    # 28
    (T, "O‘zbekiston Respublikasi davlat ramzlarini ular qabul qilingan sana bilan moslashtiring.\n"
        "1) Davlat bayrog‘i\n2) Davlat gerbi\n3) Davlat madhiyasi\n"
        "a) 1991-yil 18-noyabr;\nb) 1992-yil 2-iyul;\nc) 1992-yil 10-dekabr;\nd) 1992-yil 8-dekabr.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-a, 2-b, 3-d"]),
    # 29
    (T, "Yevropa Ittifoqini tashkil etish to‘g‘risidagi shartnoma 1992-yilda qaysi shaharda imzolangan?",
     ["Maastrixtda", "Rimda", "Lissabonda", "Parijda"]),
    # 30
    (T, "O‘zbekiston Mustaqil Davlatlar Hamdo‘stligiga qaysi hujjat asosida qo‘shilgan?",
     ["1991-yil 21-dekabrda imzolangan Olma-ota deklaratsiyasi",
      "1991-yil 8-dekabrda imzolangan Belovej kelishuvi",
      "1992-yil 15-mayda Toshkentda imzolangan Kollektiv xavfsizlik to‘g‘risidagi shartnoma",
      "1993-yilda Minskda qabul qilingan MDH Nizomi"]),
    # 31
    (T, "Xitoy Xalq Respublikasida 1978-yildan boshlab «islohotlar va tashqi dunyoga ochiqlik» siyosatini boshlab bergan rahbarni aniqlang.",
     ["Den Syaoping", "Mao Szedun", "Sun Yatsen", "Chan Kayshi"]),
    # 32
    (T, "Hindistonning mustaqillikka erishishiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 1947-yilda mustaqillikka erishgan;\n"
        "2) birinchi bosh vaziri Javoharlal Neru bo‘lgan;\n"
        "3) Mahatma Gandi zo‘ravonliksiz kurash g‘oyasini ilgari surgan;\n"
        "4) mustaqillik bilan bir vaqtda Pokiston alohida davlat sifatida ajralib chiqqan;\n"
        "5) mustaqillikni Fransiyadan qo‘lga kiritgan.",
     ["1, 2, 3, 4", "1, 2, 5", "2, 3, 5", "1, 3, 4, 5"]),
    # 33
    (T, "Alisher Navoiy 1499-yilda yozgan «Muhokamat ul-lug‘atayn» asarida turkiy va forsiy tillarni qiyoslab, turkiy tilda "
        "forsiyda bo‘lmagan ko‘plab ma’no nozikliklarini ifodalovchi so‘zlar borligini misollar bilan ko‘rsatgan. "
        "Muallif qanday maqsadni ko‘zlagani haqidagi xulosa eng asosli?",
     ["Turkiy tilning badiiy imkoniyatlari forsiydan kam emasligini isbotlab, ijodkorlarni turkiyda yozishga chorlash",
      "Forsiy tilni davlat tili sifatida butunlay taqiqlashni talab qilish",
      "Turkiy tilni faqat so‘zlashuv tili sifatida saqlab qolishni taklif etish",
      "Arab yozuvidan voz kechib, lotin yozuviga o‘tishni asoslash"]),
    # 34
    (T, "To‘g‘ri moslashtirilgan javobni aniqlang. (A – Shayboniylar; B – Ashtarxoniylar; C – har ikkala sulola uchun umumiy)\n"
        "1) Muhammad Shayboniyxon asos solgan;\n"
        "2) 1601-yildan hukmronlik qilgan;\n"
        "3) Abdullaxon II davrida davlat eng kuchaygan;\n"
        "4) Imomqulixon davrida nisbiy barqarorlik bo‘lgan;\n"
        "5) Buxoro xonligida hukmronlik qilgan;\n"
        "6) Chingiziylar avlodidan bo‘lgan.",
     ["A-1, 3; B-2, 4; C-5, 6", "A-1, 4; B-2, 3; C-5, 6", "A-1, 3; B-2, 5; C-4, 6", "A-2, 3; B-1, 4; C-5, 6"]),
    # 35
    (T, "AQSHda 1933-yildan F. Ruzvelt «Yangi kurs» siyosatini o‘tkazishiga asosiy sabab bo‘lgan voqeani aniqlang.",
     ["1929-yilda boshlangan jahon iqtisodiy inqirozi (Buyuk depressiya)",
      "Yaponiyaning Pyorl-Xarborga hujumi",
      "Ikkinchi jahon urushidagi g‘alaba",
      "«Sovuq urush»ning boshlanishi"]),
    # 36
    (KS, "Formativ (shakllantiruvchi) baholashning asosiy maqsadi nima?",
     ["O‘quv jarayonida o‘quvchining yutuq va kamchiliklarini aniqlab, ta’limni o‘z vaqtida to‘g‘rilash",
      "Chorak yakunida o‘quvchiga yakuniy baho qo‘yish",
      "O‘quvchilarni natijalariga ko‘ra reytingda saralash",
      "O‘qituvchini attestatsiyadan o‘tkazish"]),
    # 37
    (PM, "B. Blum taksonomiyasining yangilangan shaklida bilish faoliyatining eng yuqori darajasi qaysi?",
     ["Yaratish", "Tahlil qilish", "Qo‘llash", "Tushunish"]),
    # 38
    (PM, "Savollarni ular mos keladigan fikrlash darajasi bilan moslashtiring.\n"
         "1) «Amir Temur qaysi yili tug‘ilgan?»\n"
         "2) «Amir Temur va Bobur davlat boshqaruvini taqqoslang, o‘xshash va farqli jihatlarni ko‘rsating»\n"
         "3) «Temur tuzuklari asosida sinfingiz uchun o‘z «tuzuklar»ingizni tuzing»\n"
         "a) eslab qolish;\nb) tahlil qilish;\nc) yaratish;\nd) qo‘llash.",
     ["1-a, 2-b, 3-c", "1-a, 2-d, 3-c", "1-d, 2-b, 3-c", "1-a, 2-c, 3-b"]),
    # 39
    (KS, "Inklyuziv ta’lim deganda nima tushuniladi?",
     ["Alohida ta’lim ehtiyojlari bo‘lgan bolalarni umumiy sinfda tengdoshlari bilan birga, individual yondashuv asosida o‘qitish",
      "Iqtidorli o‘quvchilarni alohida sinflarga ajratib o‘qitish",
      "Barcha o‘quvchilarni faqat masofaviy shaklda o‘qitish",
      "Nogironligi bo‘lgan bolalarni faqat uyda o‘qitish"]),
    # 40
    (PM, "Markaziy tushuncha atrofida unga bog‘liq fikr va tushunchalarni tarmoqlab yozishga asoslangan grafik organayzer qaysi?",
     ["Klaster", "Sinkveyn", "Insert", "T-jadval"]),
    # 41
    (PM, "«Sinkveyn» metodi to‘g‘ri tavsiflangan javobni aniqlang.",
     ["Mavzuga oid besh qatorli matn: ot, ikkita sifat, uchta fe’l, to‘rt so‘zli jumla va sinonim so‘z",
      "Matnni o‘qib, belgilar yordamida ma’lumotlarni ajratish",
      "Ikki tushunchani doiralar yordamida taqqoslash",
      "Mavzu bo‘yicha savollarni guruhlarga tarqatib, javoblarni yig‘ish"]),
    # 42
    (KS, "Qaysi dars maqsadi SMART talablariga (aniq, o‘lchanadigan, erishiladigan, dolzarb, vaqt bilan chegaralangan) ko‘proq mos keladi?",
     ["Dars oxirida o‘quvchilar Amir Temur davlati boshqaruvidagi uchta asosiy lavozimni aytib, vazifasini izohlay oladi",
      "O‘quvchilar Temuriylar davri haqida bilib oladi",
      "O‘quvchilarda tarixga qiziqish uyg‘otiladi",
      "Dars qiziqarli va mazmunli o‘tadi"]),
    # 43
    (PM, "Quyidagi savollardan qaysi biri muammoli ta’limga xos?",
     ["«Nega Amir Temur vafotidan so‘ng uning ulkan davlati tez orada parchalanib ketdi?»",
      "«Amir Temur qaysi yili vafot etgan?»",
      "«Amir Temurning o‘g‘illarini sanab bering»",
      "«Darslikdagi xaritani daftaringizga chizing»"]),
    # 44
    (KS, "Diagrammada 8-«A» sinfning chorak testi natijalari (to‘g‘ri javoblar ulushi, %) topshiriq turlari bo‘yicha berilgan. "
         "Eng asosli pedagogik xulosani aniqlang.",
     ["Xarita bilan ishlash ko‘nikmasi eng zaif – keyingi darslarda kontur xarita bilan ishlash mashqlarini ko‘paytirish kerak",
      "Sinf barcha topshiriq turlarini bir xil darajada o‘zlashtirgan",
      "Xronologiyaga oid topshiriqlar eng past natija bergan",
      "Atamalarga oid topshiriqlarni dasturdan chiqarib tashlash kerak"],
     ('bar', '8-«A» sinf: chorak testi natijalari (%)',
      [('Xronologiya', 82), ('Xarita', 45), ('Shaxslar', 78), ('Atamalar', 74)])),
    # 45
    (PM, "«Insert» texnikasida matn chetiga qo‘yilgan «?» belgisi nimani bildiradi?",
     ["Tushunarsiz yoki qo‘shimcha savol tug‘dirgan ma’lumotni",
      "O‘quvchiga avvaldan ma’lum bo‘lgan ma’lumotni",
      "O‘quvchi uchun yangi ma’lumotni",
      "O‘quvchining avvalgi tasavvuriga zid ma’lumotni"]),
    # 46
    (KS, "Dars yakunidagi refleksiyaga misol bo‘la oladigan topshiriqni aniqlang.",
     ["«Bugun nimani o‘rgandim? Nima qiyin bo‘ldi? Yana nimani bilishni xohlayman?» savollariga javob yozish",
      "Yangi mavzu matnini ovoz chiqarib o‘qish",
      "Uyga vazifani daftarga ko‘chirib olish",
      "Darslikdagi sanalarni yod olish"]),
    # 47
    (KS, "O‘qituvchining uzluksiz kasbiy rivojlanishiga xizmat qiladigan harakatlarni aniqlang.\n"
         "1) hamkasblar darslarini kuzatib, tahlil qilish;\n"
         "2) malaka oshirish kurslari va treninglarda qatnashish;\n"
         "3) o‘z darsini videoga yozib olib, tahlil qilish;\n"
         "4) yillar davomida bir xil dars ishlanmasidan o‘zgarishsiz foydalanish;\n"
         "5) metodik birlashma ishida qatnashmaslik.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 4", "1, 3, 5"]),
    # 48
    (PM, "Tabaqalashtirilgan (differensial) yondashuvga mos harakatni aniqlang.",
     ["O‘quvchilarga bir mavzu bo‘yicha turli murakkablik darajasidagi topshiriqlarni berish",
      "Barcha o‘quvchilarga bir xil topshiriqni bir xil vaqtda berish",
      "Faqat a’lochi o‘quvchilar bilan ishlash",
      "Past o‘zlashtirgan o‘quvchilarni topshiriqlardan ozod qilish"]),
    # 49
    (KS, "O‘quvchi internetdagi maqoladan to‘liq ko‘chirilgan referat topshirdi. O‘qituvchining eng to‘g‘ri munosabatini aniqlang.",
     ["Akademik halollik va manbaga havola berish qoidalarini tushuntirib, ishni qayta bajarish imkonini berish",
      "Hech narsa demasdan eng yuqori baho qo‘yish",
      "Referatni sinf oldida o‘qib, o‘quvchini uyaltirish",
      "O‘quvchini boshqa referat topshirish huquqidan butunlay mahrum qilish"]),
    # 50
    (PM, "Real hayotiy yoki tarixiy vaziyatni tahlil qilib, muammoga yechim izlashga asoslangan metod qaysi?",
     ["Keys-stadi (keys metodi)", "Aqliy hujum", "Sinkveyn", "Klaster"]),
]
