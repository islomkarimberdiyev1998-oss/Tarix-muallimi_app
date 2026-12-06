from qlib import Topic, PLACES, REG
TOPICS = {}

# 15-mavzu. Boshqaruv
t = Topic('y8u15', 8115); TOPICS['y8u15'] = t
t.B("Amir Temur saltanatida markaziy boshqaruv organi vazifasini kim boshchiligidagi devonxona bajargan?", "devonbegi", "arkbegi", "qozikalon", "arzbegi", "Devonbegi.")
t.B("Devonbegiga nechta vazir bo‘ysungan?", "yettita", "to‘rtta", "uchta", "o‘nta", "Yettita vazir.")
t.B("Mamlakatdagi xo‘jalik va qurilish ishlarini, raiyat ahvolini kuzatgan vazir kim?", "mamlakat va raiyat vaziri", "sipoh vaziri", "saltanat ishlarini yurituvchi vazir", "omonat vaziri", "Mamlakat va raiyat vaziri.")
t.B("Chegaradagi va egallangan mamlakatlardagi moliyaviy ishlarni boshqargan 3 vazirdan iborat hay’at qanday atalgan?", "xolisa", "dargoh", "adolat devoni", "kengash", "Xolisa.")
t.B("Rasmiy marosimlarni uyushtirgan mansabdor kim?", "arkbegi", "devonbegi", "kutvol", "muhtasib", "Arkbegi.")
t.B("Shahar va qishloqqa tayinlangan qal’a boshlig‘i (komendant) qanday atalgan?", "kutvol", "arzbegi", "muftiy", "arbob", "Kutvol.")
t.B("Ariza va shikoyatlarni nazorat qilish uchun Temur qanday mansabni ta’sis etgan?", "arzbegi", "devonbegi", "kutvol", "arkbegi", "Arzbegi.")
t.B("Viloyatlar kimlar tomonidan boshqarilgan?", "voliylar", "beklar", "arboblar", "qozilar", "Viloyatlarda voliylar, o‘lkalarda beklar, shaharlarda hokimlar.")
t.B("Kent va qishloqlar tepasida kim turgan?", "arboblar", "voliylar", "kutvollar", "muhtasiblar", "Arboblar.")
t.B("Diniy martabadagi kishilarni kim sud qilgan?", "shayxulislom", "qozikalon", "muftiy", "arzbegi", "Shayxulislom.")
t.B("Odat huquqi asosida ish ko‘ruvchi sudya qanday atalgan?", "ahdos qozisi", "shariat qozisi", "qozikalon", "muhtasib", "Ahdos qozisi.")
t.B("Butun imperiyada odil sudlov holatiga kim javob bergan?", "qozikalon", "shayxulislom", "muftiy", "devonbegi", "Qozikalon (oliy sudya).")
t.B("Mansablarni suiiste’mol qilish bo‘yicha sud ishlarini yurituvchi maxsus organ qanday atalgan?", "adolat devoni", "xolisa", "dargoh", "Oliy devon", "Adolat devoni.")
t.B("Diniy marosimlar va shariat qonunlari bajarilishini nazorat qilgan mansabdor kim?", "muhtasib", "kutvol", "arbob", "tavochi", "Muhtasib.")
t.B("Qozilarga fuqarolik va jinoyat ishlari bo‘yicha xulosa kim bergan?", "muftiy", "muhtasib", "arzbegi", "kutvol", "Muftiy.")
t.B("Temurning maxfiy harbiy qismi tarkibida nechta tezyurar tuya mingan chopqinchi bo‘lgan?", "mingta", "yuzta", "o‘n ikki ming", "313 ta", "Mingta.")
t.NAT("Amir Temur Eron, Ozarbayjon va Iroqdagi tarqoqlikka barham berdi.", "Sharq bilan G‘arbni bog‘lovchi qadimiy karvon yo‘llari tiklandi", "karvon yo‘llari yopildi", "savdo to‘xtadi", "bu mamlakatlar mustaqil bo‘ldi", "Karvon yo‘llari tiklandi.")
t.NAT("Tomonlar qozilar hukmidan norozi bo‘lsa,", "ular faqat amirga shikoyat qilishlari mumkin edi va amirning hukmi vojib bo‘lgan", "ular qozini almashtirishi mumkin edi", "ular boshqa davlatga murojaat qilgan", "hukm avtomatik bekor bo‘lgan", "Amirga shikoyat.")
t.NAT("Taxt vorisi markaziy hokimiyatga bo‘ysunmasa,", "unga tan jazosi qo‘llanmay, tergov tugaguncha zindonda saqlangan va sudni amirning o‘zi olib borgan", "u darhol qatl etilgan", "u surgun qilingan", "u mukofotlangan", "Amir sud qilgan.")
t.NAT("Temur mehnatga layoqatli gadolarni aniqlash haqida farmon chiqardi.", "ularga vazifa yuklanib, ish berilgan", "ular shahardan quvilgan", "ularga nafaqa tayinlangan", "ular qamoqqa olingan", "Ish berilgan.")
t.TF("Har bir viloyat, tuman va shaharda moliya ishlarini 3 ta vazir yuritgan.", True, "To‘g‘ri.")
t.TF("Amir Temur davlatida barcha aholi uchun yagona sud bo‘lgan.", False, "Noto‘g‘ri: aholi, qo‘shin, dindorlar va xizmatchilar uchun alohida sudlar bo‘lgan.")
t.TF4([("Boshqaruv dargoh va vazirlik (devon)dan iborat bo‘lgan.", True), ("Har bir sarhad va viloyatda xabar yozuvchilar tayinlangan.", True),
       ("Sud jarayoni tortishuv xarakteriga ega bo‘lgan.", True), ("Temur saltanati faqat Movarounnahrni qamrab olgan.", False)],
      "4-noto‘g‘ri: saltanat Hindiston va Xitoydan Qora dengizgacha, Orol dengizidan Fors qo‘ltig‘igacha cho‘zilgan.")
t.MUL([("Amir Temur Bag‘dod, Darband va Baylakon shaharlarini qayta qurdirgan.", True),
       ("Mahalliy hokimlar soliqlarni xazinaga o‘z vaqtida yetkazishni nazorat qilgan.", True),
       ("Davlat daromadlarini omonat saqlovchi vazir armiya maoshini boshqargan.", False)],
      "III noto‘g‘ri: armiya maoshini sipoh vazirlari boshqargan.")
t.CHR("Davlat boshqaruvi zinapoyasini yuqoridan pastga joylashtiring.", ["oliy hukmdor (dargoh)", "devonbegi", "viloyat voliysi", "qishloq arbobi"],
      "Hukmdor → devonbegi → voliy → arbob.")
t.MATCH("Mansablarni vazifalari bilan moslashtiring.", ["devonbegi", "kutvol", "arzbegi", "muhtasib"],
        ["yetti vazirni boshqargan", "qal’a boshlig‘i, soqchilik", "ariza va shikoyatlarni nazorat qilgan", "shariat qonunlari bajarilishini nazorat qilgan", "qo‘shin to‘plash farmonini yetkazgan"], 'abcd',
        "Devonbegi – vazirlar; kutvol – qal’a; arzbegi – arizalar; muhtasib – shariat nazorati.")
t.VENN("Shariat qozisi", "Ahdos qozisi",
       [("shariat talablariga asoslangan", 1), ("diniy qonunlar bo‘yicha ish yuritgan", 1),
        ("odat huquqi asosida ish ko‘rgan", 2), ("an’anaviy urf-odatlarga tayangan", 2),
        ("Amir Temur davlatidagi sud hokimiyati", 3)],
       "Ikkalasi sud hokimiyati turlari.")
t.MAPN('saljuq', ['Bag‘dod', 'Tabriz', 'Isfahon', 'Damashq'], "Amir Temur qayta qurdirgan shaharlardan biri – Iroqdagi shahar xaritada qaysi raqamda?",
       "Bag‘dod.")

# 16-mavzu. Jahon tarixidagi o'rni
t = Topic('y8u16', 8116); TOPICS['y8u16'] = t
t.B("Amir Temur haqida asar yozgan birinchi yevropalik muallif kim?", "Ioann Grinlo", "Klavixo", "Perondino", "Kristofer Marlo", "Ioann Grinlo.")
t.B("Ioann Grinlo Amir Temur bilan qachon uchrashgan?", "1401-yil avgustida", "1402-yil 20-iyulda", "1404-yilda", "1395-yilda", "1401-yil avgust.")
t.B("Grinloning asari qanday nomlanadi?", "«Temur va uning saroyiga oid xotiralar»", "«Skifiyalik Tamerlanning ulug‘vorligi»", "«Buyuk Temur tarixi»", "«Zafarnoma»", "«Temur va uning saroyiga oid xotiralar» (23 bob).")
t.B("1553-yilda Florensiyada bosilgan Perondinoning asari qaysi?", "«Skifiyalik Tamerlanning ulug‘vorligi»", "«Buyuk Temur»", "«Esdaliklar»", "«Tamerlan»", "«Skifiyalik Tamerlanning ulug‘vorligi».")
t.B("Klavixoning «Esdaliklar» kitobi qachon va qayerda nashr etildi?", "1582-yilda Sevilyada", "1553-yilda Florensiyada", "1724-yilda Londonda", "1913-yilda Berlinda", "1582-yil, Sevilya.")
t.B("«Buyuk Temur» sahna asarini yozgan ingliz dramaturgi kim?", "Kristofer Marlo", "Shekspir", "Hendel", "Pero Meksika", "Xristofor Marlo.")
t.B("1724-yilda «Temur» operasini yaratgan nemis kompozitori kim?", "Georg Fridrix Hendel", "Motsart", "Betxoven", "Bax", "Georg Fridrix Hendel.")
t.B("Potsdamdagi qirol Fridrix saroyida Sohibqiron surati osilgan zal qanday nomlanadi?", "«Amir Temur zali»", "«Sharq zali»", "«Oltin zal»", "«Tamerlan zali»", "«Amir Temur zali».")
t.B("Luvr muzeyida Amir Temurning qaysi qirolga yozgan maktubi saqlanadi?", "Karl VI", "Genrix IV", "Genrix III", "Fridrix", "Karl VI ga yozgan maktubi.")
t.B("Sharafuddin Ali Yazdiyning «Zafarnoma»si qachon yozilgan?", "1425-yilda", "1405-yilda", "1553-yilda", "1913-yilda", "1425-yilda.")
t.B("Qaysi tarixchi asarida Temur salbiy inson sifatida tasvirlangan?", "Ibn Arabshoh", "Sharafuddin Ali Yazdiy", "Nizomiddin Shomiy", "Hofiz Abru", "Ibn Arabshoh.")
t.B("Amir Temur va temuriylar haqidagi asarlar bibliografiyasini 1913-yilda kim chop ettirdi?", "M. Dagen Hort", "J. P. Ru", "Keren", "Abulhay Habibiy", "Nemis olimi M. Dagen Hort.")
t.B("Toshkentda Temuriylar tarixi davlat muzeyi qachon barpo etildi?", "1996-yilda", "1995-yilda", "2000-yilda", "2014-yilda", "1996-yilda.")
t.B("Xalqaro Amir Temur jamg‘armasi qachon tashkil qilindi?", "1995-yilda", "1996-yilda", "2017-yilda", "1913-yilda", "1995-yilda.")
t.B("«Amir Temur» ordeni qachon ta’sis etildi?", "1996-yil 26-aprelda", "1995-yilda", "2014-yil 22-avgustda", "2017-yil 30-iyunda", "1996-yil 26-aprel.")
t.B("Termiz shahri «Amir Temur» ordeni bilan qachon mukofotlandi?", "2014-yil 22-avgustda", "1996-yil oktyabrda", "2017-yilda", "2000-yilda", "2014-yil 22-avgust.")
t.B("YUNESKO rahbarligida Sohibqiron tavalludining nechchi yilligi nishonlandi (1996)?", "660 yilligi", "600 yilligi", "650 yilligi", "700 yilligi", "660 yilligi.")
t.NAT("Siyosiy tarqoqlik tugatilib, markazlashgan davlat tashkil topdi.", "mo‘g‘ullar davrida tanazzulga uchragan iqtisodni tiklash uchun qulay sharoit vujudga keldi", "iqtisod yanada inqirozga uchradi", "shaharlar bo‘shab qoldi", "dehqonchilik to‘xtadi", "Iqtisod tiklandi.")
t.NAT("1402-yilda Boyazid tor-mor keltirildi.", "fransuzlar Temurning oltin haykalchasini quydirib, «Yevropa xaloskoriga» deb yozdilar", "Yevropa Temurga qarshi salib yurishi boshladi", "Fransiya Usmoniylar bilan ittifoq tuzdi", "Temur Parijni egalladi", "Oltin haykalcha.")
t.NAT("Grekov va Yakubovskiy fikricha Temurning To‘xtamish ustidan g‘alabasi", "Sharqiy Yevropa va Rus knyazliklarining birlashishi uchun ham buyuk ahamiyatga ega bo‘lgan", "Rossiyani zaiflashtirgan", "faqat Xitoyga foyda keltirgan", "hech qanday ahamiyatga ega bo‘lmagan", "Rus knyazliklari birlashishi.")
t.NAT("2017-yil 30-iyunda Prezident harbiy kursantlar maktablari haqida taklif bildirdi.", "ularga «Temurbeklar maktabi» deb nom berildi", "maktablar yopildi", "ularga «Jaloliddin maktabi» nomi berildi", "maktablar Samarqandga ko‘chirildi", "Temurbeklar maktabi.")
t.TF("Hozirgi paytda Amir Temur va temuriylar haqida 33 mamlakatda 500 dan ziyod tadqiqotchining asarlari chop etilgan.", True, "To‘g‘ri.")
t.TF("Yevropa olimlarining Amir Temurga qiziqishi XIX asrda boshlangan.", False, "Noto‘g‘ri: XVI asrdan boshlangan.")
t.TF4([("Abulhay Habibiy 1974-yilda Tehronda «Temur davri san’atlari» asarini chop ettirgan.", True), ("1996-yil oktyabrda Samarqand va Shahrisabz «Amir Temur» ordeni bilan taqdirlangan.", True),
       ("Luvr muzeyida Ahmad Yassaviy maqbarasi uchun Temur yasattirgan shamdonlardan biri saqlanadi.", True), ("Ioann Grinlo Ispaniya qirolining elchisi bo‘lgan.", False)],
      "4-noto‘g‘ri: Grinlo Rim papasi va Fransiya qiroli Karl VI ning elchisi bo‘lgan.")
t.MUL([("Luvr muzeyining Sharq kolleksiyasi 24 ta zalni egallagan.", True),
       ("Pero Meksika «Buyuk Temur tarixi» asarini yozgan.", True),
       ("2000-yilga kelib Yevropa tillarida Temur haqida atigi 50 ta asar chop etilgan.", False)],
      "III noto‘g‘ri: 700 dan ziyod asar chop etilgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Grinloning Temur bilan uchrashuvi", "Perondino asarining bosilishi", "Klavixo «Esdaliklar»ining nashri", "Hendelning «Temur» operasi", "Dagen Hort bibliografiyasi", "«Amir Temur» ordeni ta’sis etildi"],
      "1401 → 1553 → 1582 → 1724 → 1913 → 1996.")
t.MATCH("Mualliflarni asarlari bilan moslashtiring.", ["Ioann Grinlo", "Perondino", "Kristofer Marlo", "Hendel"],
        ["«Temur va uning saroyiga oid xotiralar»", "«Skifiyalik Tamerlanning ulug‘vorligi»", "«Buyuk Temur» sahna asari", "«Temur» operasi", "«Zafarnoma»"], 'abcd',
        "Grinlo – xotiralar; Perondino – Skifiyalik Tamerlan; Marlo – Buyuk Temur; Hendel – opera.")
t.VENN("Sharafuddin Ali Yazdiy", "Ibn Arabshoh",
       [("«Zafarnoma» (1425)", 1), ("Temurni ko‘klarga ko‘targan", 1),
        ("«Amir Temur tarixi»", 2), ("Temurni salbiy tasvirlagan", 2),
        ("Amir Temur tarixi bo‘yicha muhim manba muallifi", 3)],
       "Ikkalasi Amir Temur tarixi bo‘yicha manba mualliflari.")
t.MAPN('europe', ['Florensiya', 'Parij', 'Sevilya', 'Potsdam'], "1553-yilda Perondinoning Amir Temur haqidagi birinchi ilmiy tadqiqoti bosilgan shahar xaritada qaysi raqamda?",
       "Florensiya.")

# 17-mavzu. Obodonlashtirish
t = Topic('y8u17', 8117); TOPICS['y8u17'] = t
t.B("Amir Temur ko‘ra cho‘lni obod qilgan kishidan necha yildan keyin xiroj yig‘ilishi kerak edi?", "uchinchi yildan", "birinchi yildan", "beshinchi yildan", "o‘ninchi yildan", "Uchinchi yili qonun-qoidaga muvofiq.")
t.B("Qashqadaryodagi Eski Anhor kanali qaysi g‘alaba sharafiga qurilgan?", "Boyazid ustidan g‘alaba", "To‘xtamish ustidan g‘alaba", "Dehli g‘alabasi", "Hirot g‘alabasi", "Sulton Boyazid ustidan g‘alaba sharafiga.")
t.B("Amir Temur Murg‘ob vodiysida daryodan nechta kanal qazdirdi?", "20 ta", "42 ta", "12 ta", "6 ta", "20 ta kanal.")
t.B("Qorabog‘da necha kilometrlik kanal qazildi?", "42 km", "20 km", "13 km", "5 km", "42 km.")
t.B("Ozarbayjondagi Mug‘on shahrida nechta bog‘ barpo etildi?", "12 ta", "10 ta", "20 ta", "4 ta", "12 ta bog‘.")
t.B("To‘rtburchak shaklidagi, ariqlar teng to‘rt qismga ajratgan bog‘lar qanday atalgan?", "chorbog‘lar", "ov bog‘lari", "hovlilar", "rabotlar", "Chorbog‘lar.")
t.B("Bog‘i Behisht 1378-yilda kimga atab qurilgan?", "Xayrunnisoga", "Tukal xonimga", "Saroymulkxonimga", "Mironshohning qiziga", "Suyukli xotini Xayrunnisoga.")
t.B("Bog‘i Dilkusho 1397-yilda kim sharafiga qurilgan?", "Tukal xonim", "Xayrunniso", "O‘ljoy Turkon", "Bibixonim", "Tukal xonim.")
t.B("Uch qavatli saroyi va har qavatida favvorasi bo‘lgan bog‘ qaysi?", "Bog‘i Dilkusho", "Bog‘i Behisht", "Bog‘i Nav", "Bog‘i Chinor", "Bog‘i Dilkusho.")
t.B("Samarqanddan 42 km narida, Zarafshon tog‘i etagida qurilgan, yo‘qolgan ot 6 oydan keyin topilgan bog‘ qaysi?", "Bog‘i Jahonnamo", "Bog‘i Maydon", "Bog‘i Davlatobod", "Bog‘i Shamol", "Bog‘i Jahonnamo.")
t.B("Bog‘i Nav (Yangi bog‘) qachon qurilgan?", "1404-yilda", "1378-yilda", "1397-yilda", "1370-yilda", "1404-yilda.")
t.B("Keshda qurilgan mashhur saroy qaysi?", "Oqsaroy", "Ko‘ksaroy", "Bo‘ston saroy", "Dilkusho", "Oqsaroy.")
t.B("Kesh shahri qanday unvonga ega bo‘ldi?", "«Qubbat ul-ilm val-adab»", "«Qubbatul islom»", "«Madinat ar-rijol»", "«Madina at-tujjor»", "«Qubbat ul-ilm val-adab».")
t.B("Amir Temur Turkistonda kimning qabri ustiga maqbara qurdirgan?", "Ahmad Yassaviy", "Najmiddin Kubro", "Bahouddin Naqshband", "Imom Buxoriy", "Shayx Ahmad Yassaviy.")
t.B("Samarqand qal’a devorida nechta darvoza o‘rnatildi?", "6 ta", "4 ta", "12 ta", "22 ta", "6 ta darvoza.")
t.B("Amir Temur va temuriylar davrida shaharlarning asosiy qismi qanday atalgan?", "hisor", "shahriston", "rabod", "ko‘handiz", "Hisor.")
t.B("Amir Temur davrida hunarmandchilikning nechaga yaqin turi mavjud bo‘lgan?", "500 ga yaqin", "50 ga yaqin", "30 ga yaqin", "1000 ga yaqin", "500 ga yaqin.")
t.B("Oliy navli, hukmdorlar ishlatgan qog‘oz qanday nom bilan mashhur bo‘lgan?", "«Sultoniy qog‘oz»", "«Nimkanop»", "«Miri Ibrohimiy»", "«Xitoy qog‘ozi»", "«Sultoniy qog‘oz».")
t.NAT("Amir Temur «bir g‘isht olsam, o‘rniga o‘n g‘isht qo‘ydirdim» degan qoidaga amal qildi.", "u umr bo‘yi bunyodkorlik bilan shug‘ullangan jahongir sifatida boshqalardan farqlanadi", "u faqat buzish bilan shug‘ullangan", "u qurilishni taqiqlagan", "u bog‘larni kestirib yuborgan", "Bunyodkorlik.")
t.NAT("Tobe mamlakatlardan mingga yaqin hunarmand Samarqandga olib kelindi.", "ularning kasb sirlaridan mahalliy aholi bahramand bo‘lib, yangi kasblar rivojlandi", "mahalliy hunarmandlar ishsiz qoldi", "hunarmandchilik inqirozga uchradi", "ular tezda o‘z yurtiga qaytib ketdi", "Yangi kasblar rivoji.")
t.NAT("Karvon yo‘llarida rabotlar, yomlar va karvonsaroylar qurildi.", "karvonlar qatnovi jonlanib, ichki savdo barqarorlashdi", "savdo to‘xtadi", "yo‘llar xavfli bo‘lib qoldi", "karvonlar yo‘nalishi o‘zgardi", "Savdo jonlandi.")
t.NAT("Bobur Keshning shahar bo‘lish qobiliyati Samarqandchalik emasligini yozgan.", "Temur poytaxt uchun Samarqandni ixtiyor qildi", "Temur Keshni poytaxt qildi", "Temur Buxoroni poytaxt qildi", "Temur poytaxtni Hirotga ko‘chirdi", "Samarqand poytaxt.")
t.TF("Samarqand Amir Temur davrida Afrosiyobdan birmuncha janubroqda yangitdan qurildi.", True, "To‘g‘ri.")
t.TF("Bog‘i Behishtdagi saroy Isfahon qizil g‘ishtidan qurilgan.", False, "Noto‘g‘ri: Tabriz oq marmaridan qurilgan.")
t.TF4([("Bog‘i Shamol 1397-yilda qurilgan.", True), ("Bog‘i Maydonni Mirzo Ulug‘bek yanada obod qilgan.", True),
       ("Halabdan mashhur paxta yigiruvchilar keltirilgan.", True), ("Bog‘i Davlatobod Samarqanddan 13 km shimolda joylashgan.", False)],
      "4-noto‘g‘ri: Bog‘i Davlatobod Samarqanddan 13 km janubda joylashgan.")
t.MUL([("Zarafshon, Amudaryo va Sirdaryoga ko‘priklar qurildi.", True),
       ("Keshda Temur otasining va o‘g‘li Jahongirning qabri ustiga maqbara qurdirgan.", True),
       ("Bog‘i Baland Samarqandning janubida, Lolazor qishlog‘ida qurilgan.", False)],
      "III noto‘g‘ri: Bog‘i Baland shimolda, Cho‘ponota maqbarasi yaqinida; Lolazorda Bog‘i Nav.")
t.CHR("Bog‘larni qurilgan yillari bo‘yicha joylashtiring.", ["Bog‘i Behisht", "Bog‘i Dilkusho", "Bog‘i Nav"],
      "1378 → 1397 → 1404.")
t.MATCH("Bog‘larni ularga xos jihatlar bilan moslashtiring.", ["Bog‘i Behisht", "Bog‘i Dilkusho", "Bog‘i Jahonnamo", "Bog‘i Chinor"],
        ["Xayrunnisoga atalgan, hayvonot bog‘i bo‘lgan", "Tukal xonim sharafiga, uch qavatli saroy", "Zarafshon tog‘i etagida, juda katta hudud", "ajoyib chinorlar ko‘p bo‘lgan, Konigil yonida", "Lolazor qishlog‘i o‘rnida"], 'abcd',
        "Behisht – Xayrunniso; Dilkusho – Tukal xonim; Jahonnamo – tog‘ etagi; Chinor – chinorlar.")
t.VENN("Chorbog‘lar", "Tabiiy (ov) bog‘lar",
       [("to‘rtburchak shaklida", 1), ("ariqlar teng to‘rt qismga ajratgan", 1),
        ("hukmdor ov qilishi uchun", 2), ("asosiy qismi tabiiy holda saqlangan", 2),
        ("Amir Temur davrida Samarqand atrofida barpo etilgan", 3)],
       "Ikkala turdagi bog‘lar ham Samarqand atrofida barpo etilgan.")
t.MAPN('zarafshon', ['Shahrisabz', 'Buxoro', 'Kattaqo‘rg‘on', 'Navoiy'], "Oqsaroy qad ko‘targan, «Qubbat ul-ilm val-adab» unvonini olgan Kesh shahri xaritada qaysi raqamda?",
       "Kesh (Shahrisabz).")
