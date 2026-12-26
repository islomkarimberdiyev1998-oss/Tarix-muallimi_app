from qlib import Topic, PLACES, REG
TOPICS = {}

# 4-mavzu. Jaloliddin Manguberdi
t = Topic('y8u4', 8104); TOPICS['y8u4'] = t
t.B("Jaloliddin Manguberdi mo‘g‘ullarga qarshi necha yil kurash olib bordi?", "11 yil", "17 yil", "5 yil", "3 yil", "11 yil.")
t.B("Jaloliddin mo‘g‘ullar bilan necha marta jang qilib, nechtasida g‘olib bo‘lgan?", "17 marta, 14 tasida", "14 marta, 11 tasida", "11 marta, 7 tasida", "20 marta, 17 tasida", "17 jangdan 14 tasida g‘alaba.")
t.B("Jaloliddin Urganchdan chiqib, 16 kunda qaysi qo‘rg‘on atrofiga yetib keldi?", "Niso", "Valiyon", "Parvon", "Ashuradi", "Niso qo‘rg‘oni.")
t.B("Niso yaqinida Jaloliddinning 300 askari mo‘g‘ullarning necha kishilik guruhini yengdi?", "700", "300", "45 ming", "10 ming", "700 kishilik pistirma.")
t.B("Jaloliddinning mo‘g‘ullar ustidan dastlabki yirik g‘alabasi qaysi qal’a yonida bo‘ldi?", "Valiyon", "Niso", "O‘tror", "Xo‘jand", "Valiyon qal’asi.")
t.B("Chingizxon Jaloliddinga qarshi kimni 45 minglik qo‘shin bilan yubordi?", "Shiki Xutuxu no‘yonni", "Jebeni", "Subutoyni", "Taynol no‘yonni", "Shiki Xutuxu no‘yon.")
t.B("Jaloliddin Shiki Xutuxuni qayerda yengdi?", "Parvon dashtida", "Sind daryosi bo‘yida", "Irg‘iz daryosi bo‘yida", "Arzinjon yaqinida", "G‘azna yaqinidagi Parvon dashtida.")
t.B("Parvon g‘alabasidan keyin o‘lja uchun janjallashib, Jaloliddin qo‘shinini tark etgan sarkarda kim?", "Sayfiddin Ig‘roq", "Amin Malik", "Temur Malik", "Sharofulmulk", "Turkmanlar yo‘lboshchisi Sayfiddin Ig‘roq.")
t.B("Amin Malik Jaloliddinga kim bo‘lgan?", "qaynotasi", "ukasi", "o‘g‘li", "vaziri", "Qaynotasi.")
t.B("Sind daryosi bo‘yidagi jang qachon bo‘ldi?", "1221-yil noyabrida", "1220-yil dekabrida", "1225-yil mayida", "1231-yil avgustida", "1221-yil noyabri.")
t.B("Sind jangida Jaloliddin qo‘shinini qanday shaklda safga tizdi?", "yarim oy shaklida", "doira shaklida", "to‘g‘ri chiziq shaklida", "uchburchak shaklida", "Yarim oy shaklida.")
t.B("Sind jangida mo‘g‘ullarning pistirmadagi zaxira qo‘shini necha kishi edi?", "10 ming", "45 ming", "4 ming", "700", "10 ming saralangan askar.")
t.B("Jaloliddin bilan birga Sind daryosidan necha kishilik askar suzib o‘tdi?", "to‘rt ming", "300", "10 ming", "bir ming", "To‘rt ming.")
t.B("Sind daryosining Jaloliddin o‘tgan qirg‘og‘i bugun qanday nomlanadi?", "«Cho‘li Jaloliy»", "«Parvon dashti»", "«Ot o‘ynog‘i»", "«Jaloliddin ko‘prigi»", "Bir tomoni «Ot sakrash», narigi tomoni «Cho‘li Jaloliy».")
t.B("Jaloliddin haqidagi «Siyrat as-sulton Jaloliddin Mangburni» asari muallifi kim?", "Shihobiddin Nasaviy", "Juvayniy", "Rashiduddin", "Minhojiddin", "Shihobiddin Nasaviy.")
t.NAT("Jaloliddin Niso yaqinida 300 askari bilan 700 mo‘g‘ulni yengdi.", "mo‘g‘ullarning yengilmasligi haqidagi mish-mishlarga chek qo‘yildi", "Jaloliddin asir tushdi", "mo‘g‘ullar Xorazmni tark etdi", "Chingizxon sulh so‘radi", "Mish-mishlarga chek.")
t.NAT("Parvon g‘alabasidan keyin o‘ljani taqsimlashda kelishmovchilik chiqib, uch lashkarboshi qo‘shinni tark etdi.", "Jaloliddin qo‘shini yarmiga qisqarib, harbiy salohiyati zaiflashdi", "qo‘shin ikki barobar ko‘paydi", "Chingizxon chekindi", "Jaloliddin Samarqandni qaytarib oldi", "Qo‘shin zaiflashdi.")
t.NAT("Jaloliddin taslim bo‘lishni xohlamay, otda Sind daryosiga sakrab, narigi qirg‘oqqa suzib o‘tdi.", "Chingizxon uning jasoratiga qoyil qolib, ortidan o‘q uzishni taqiqladi", "Chingizxon uni ta’qib qilib asir oldi", "Jaloliddin daryoda cho‘kdi", "mo‘g‘ullar ham daryodan o‘tdi", "O‘q uzish taqiqlandi.")
t.NAT("Jaloliddin mo‘g‘ullarning soxta chekinish hiylasini oldindan bilardi.", "u chekingan mo‘g‘ul qo‘shinini atayin ta’qib etmadi", "u darhol ta’qibga tushdi", "u jangdan voz kechdi", "u qo‘shinini tarqatib yubordi", "Ta’qib qilmadi.")
t.TF("Chingizxon Jaloliddin haqida «Otaning faqat shunday o‘g‘li bo‘lishi lozim» degan.", True, "To‘g‘ri.")
t.TF("Sind jangida Jaloliddin qo‘shini mo‘g‘ullardan ko‘p edi.", False, "Noto‘g‘ri: Jaloliddin qo‘shini Chingizxon qo‘shinidan 3 barobar kam edi.")
t.TF4([("Jaloliddin turkiyda gapirgan, forsiyda ham so‘zlasha olgan.", True), ("Jaloliddinga Ko‘niya sultoni Alovuddin Kaykubod hasad bilan qaragan.", True),
       ("Chingizxonning zaxira qo‘shini «keshik» deb nomlangan.", True), ("Sind jangida Jaloliddin qo‘shinining o‘ng qanotini daryo sohiliga joylashtirgan.", False)],
      "4-noto‘g‘ri: o‘ng qanot tog‘ etagiga, chap qanot Sind sohiliga joylashtirilgan.")
t.MUL([("Mo‘g‘ullar Amudaryo janubidagi Balx, Hirot, Marv, G‘aznaga yurish qildi.", True),
       ("Jaloliddinga ukasi G‘iyosiddin Pirshohning isyonlari ham to‘sqinlik qildi.", True),
       ("Jaloliddin Parvondagi o‘ljani adolatli taqsimlab, barcha sarkardalarni rozi qildi.", False)],
      "III noto‘g‘ri: o‘lja tufayli janjal chiqib, uch sarkarda qo‘shinni tark etdi.")
t.CHR("Voqealarni tartib bilan joylashtiring.", ["Jaloliddinning Urganchdan chiqishi", "Niso yaqinidagi g‘alaba", "Parvon dashtidagi g‘alaba", "Sind daryosi bo‘yidagi jang"],
      "1221-y. boshi → Niso → 1221-y. bahor-yoz → 1221-y. noyabr.")
t.MATCH("Moslashtiring.", ["Shiki Xutuxu", "Sayfiddin Ig‘roq", "Amin Malik", "Shihobiddin Nasaviy"],
        ["Parvonda yengilgan mo‘g‘ul sarkardasi", "qo‘shinni tark etgan turkman yo‘lboshchisi", "Jaloliddinning qaynotasi", "Jaloliddinning shaxsiy kotibi, tarixchi", "Xo‘jand hokimi"], 'abcd',
        "Xutuxu – Parvon; Ig‘roq – tark etgan; Amin Malik – qaynota; Nasaviy – kotib.")
t.VENN("Parvon jangi", "Sind jangi",
       [("Jaloliddin g‘alabasi", 1), ("Shiki Xutuxu yengilgan", 1),
        ("Jaloliddin daryodan suzib o‘tgan", 2), ("mo‘g‘ullarning 10 ming zaxira qo‘shini hal qilgan", 2),
        ("1221-yilda bo‘lgan", 3)],
       "Ikkala jang ham 1221-yilda bo‘lgan.")
t.MAPN('iranafg', ['G‘azna', 'Niso', 'Hirot', 'Isfahon'], "Jaloliddin Parvon dashtida Shiki Xutuxuni yenggan joy qaysi shahar yaqinida? Xaritadagi raqamni toping.",
       "G‘azna.")

# 5-mavzu. Davlatni tiklash yo'lida
t = Topic('y8u5', 8105); TOPICS['y8u5'] = t
t.B("Jaloliddinni yengolmay, uning tomoniga o‘tgan Hindistondagi viloyat hukmdori qaysi?", "Shatra hukmdori", "Dehli sultoni", "Kirmon hokimi", "Ko‘niya sultoni", "Shatra viloyati hukmdori.")
t.B("Jaloliddinga qarshi bo‘lishni istamasligini bildirgan Dehli sultoni kim?", "Shamsuddin Eltutmish", "Alovuddin Kaykubod", "Malik Ashraf", "Nosir", "Shamsuddin Eltutmish.")
t.B("Jaloliddin Shimoliy Hindistonda necha yil hukmronlik qildi?", "uch yil", "o‘n bir yil", "bir yil", "besh yil", "Uch yil.")
t.B("Jaloliddin qaysi yili Hindistondan Iroqqa yo‘l oldi?", "1224-yilda", "1221-yilda", "1227-yilda", "1231-yilda", "1224-yilda.")
t.B("Kirmon, Fors, Isfahon yerlari avval kimga tegishli edi?", "G‘iyosiddin Pirshohga", "Temur Malikka", "O‘zbekka", "Sharofulmulkka", "Ukasi G‘iyosiddin Pirshohga.")
t.B("Jaloliddinga qarshi qo‘shin yuborgan Bag‘dod xalifasi kim?", "Nosir", "Mu’tazid", "Ma’mun", "Horun ar-Rashid", "Xalifa Nosir.")
t.B("Xalifaning 20 minglik qo‘shini qayerda tor-mor keltirildi?", "Basra yaqinida", "Bag‘dod yonida", "Isfahon yonida", "Tabriz yonida", "Basra yaqinida.")
t.B("Ozarbayjonning maishatga berilgan otabegi kim edi?", "O‘zbek", "Malik Ashraf", "Taynol", "Eltutmish", "Otabek O‘zbek.")
t.B("1225-yil mayda Jaloliddin qaysi shaharni jangsiz qo‘lga kiritdi?", "Marog‘a", "Tabriz", "Ganja", "Tbilisi", "Marog‘a.")
t.B("Jaloliddin qaysi shaharni yangi davlatining poytaxtiga aylantirdi?", "Tabriz", "Isfahon", "Marog‘a", "Ganja", "Tabriz.")
t.B("1227-yil sentyabrda Isfahon yaqinida Jaloliddin qaysi mo‘g‘ul sarkardasini yengdi?", "Taynol no‘yon", "Shiki Xutuxu", "Jebe", "Subutoy", "Taynol no‘yon.")
t.B("Jaloliddinga fitna uyushtirib, qatl etilgan bosh vazir kim?", "Sharofulmulk", "Amin Malik", "Sayfiddin Ig‘roq", "Malik Muzaffar", "Sharofulmulk.")
t.B("1230-yil avgustda birlashgan qo‘shin Jaloliddinni qayerda yengdi?", "Arzinjon yaqinida", "Basra yaqinida", "Isfahon yaqinida", "Ganja yaqinida", "Arzinjon yaqinida.")
t.B("Jaloliddin qachon halok bo‘ldi?", "1231-yil avgustida", "1221-yil noyabrida", "1227-yil sentyabrida", "1258-yilda", "1231-yil avgust.")
t.B("Jaloliddin qayerda dafn etilgan?", "Mayaforiqinda", "Tabrizda", "Urganchda", "Bag‘dodda", "Mayaforiqinda (hozirgi Silvan).")
t.B("Jaloliddin o‘limidan keyin «u bilan mo‘g‘ullar o‘rtasida devor bo‘lgan odam yo‘q» degan Damashq hokimi kim?", "Malik Ashraf", "Alovuddin Kaykubod", "Eltutmish", "Nosir", "Malik Ashraf.")
t.B("Jaloliddin tavalludining 800 yilligi qachon nishonlandi?", "1999-yil noyabrda", "2000-yilda", "2022-yilda", "1941-yilda", "1999-yil noyabrda.")
t.B("Urganchda Jaloliddin Manguberdi yodgorlik majmuasi qachon ochildi?", "2022-yil 29-avgustda", "1999-yil noyabrda", "2000-yilda", "2003-yilda", "2022-yil 29-avgust.")
t.NAT("Hindiston hukmdorlari Jaloliddinning kuchayishidan xavfsirab, unga qarshi ittifoq tuzmoqchi bo‘ldi.", "Jaloliddin 1224-yilda noiblarini tayinlab, Iroqqa yo‘l oldi", "Jaloliddin Dehlini egalladi", "Jaloliddin mo‘g‘ullarga taslim bo‘ldi", "Jaloliddin Xorazmga qaytdi", "Iroqqa yo‘l oldi.")
t.NAT("Gurjilar Ozarbayjonni ko‘pdan beri talab kelardi.", "Ozarbayjon aholisi Jaloliddinni xaloskor sifatida kutib oldi", "aholi Jaloliddinga qarshi chiqdi", "Ozarbayjon gurjilarga qo‘shildi", "Jaloliddin Ozarbayjonni chetlab o‘tdi", "Xaloskor.")
t.NAT("G‘iyosiddin Pirshoh xiyonat qilib, Kirmon hokimi tomonidan qatl etildi.", "mo‘g‘ullar Jaloliddin davlatini kuchsiz deb, sulh fikridan qaytdi", "mo‘g‘ullar Jaloliddin bilan ittifoq tuzdi", "Jaloliddin Kirmonni tark etdi", "xalifa Jaloliddinga yordam berdi", "Sulh fikridan qaytish.")
t.NAT("Jaloliddin o‘ldirildi.", "mutaxassislar fikricha bu xalifalik tugatilishini tezlatdi, 1258-yilda Bag‘dod mo‘g‘ullar qo‘liga o‘tdi", "mo‘g‘ullar O‘rta Sharqdan chiqib ketdi", "xalifalik kuchaydi", "Xorazmshohlar davlati tiklandi", "Bag‘dod qulashi tezlashdi.")
t.TF("2000-yilda «Jaloliddin Manguberdi» ordeni ta’sis etildi.", True, "To‘g‘ri.")
t.TF("Bag‘dod xalifasi Jaloliddin bilan mo‘g‘ullarga qarshi ittifoq tuzdi.", False, "Noto‘g‘ri: xalifa Xorazmshohning kuchayishidan xavfsirab, unga qarshi qo‘shin yuborgan.")
t.TF4([("1226-yilda Ozarbayjon, Shirvon va Gurjiston Xorazmshoh qo‘liga o‘tdi.", True), ("Jaloliddin Hindistonda o‘z nomidan kumush va mis tangalar zarb ettirgan.", True),
       ("2003-yilda Xorazm viloyati «Jaloliddin Manguberdi» ordeni bilan mukofotlangan.", True), ("Jaloliddin mo‘g‘ullar bilan jangda halok bo‘lgan.", False)],
      "4-noto‘g‘ri: u kurdlar qo‘liga tushib, Ayndor qishlog‘ida o‘ldirilgan.")
t.MUL([("Ibn Vosil Jaloliddinni «mo‘g‘ullar va musulmonlar orasidagi istehkom» deb ta’riflagan.", True),
       ("Ko‘niya sultoni muxolif kuchlarni Jaloliddinga qarshi birlashtirdi.", True),
       ("Tabriz malikasi qattiq jangdan keyin taslim bo‘ldi.", False)],
      "III noto‘g‘ri: Tabriz muzokaralar natijasida topshirildi.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Jaloliddin Iroqqa yo‘l oldi", "Marog‘a jangsiz egallandi", "Taynol no‘yon yengildi", "Arzinjon yaqinidagi mag‘lubiyat", "Jaloliddin halok bo‘ldi", "Bag‘dod mo‘g‘ullar qo‘liga o‘tdi"],
      "1224 → 1225 → 1227 → 1230 → 1231 → 1258.")
t.MATCH("Shaxslarni Jaloliddinga munosabati bilan moslashtiring.", ["Shamsuddin Eltutmish", "xalifa Nosir", "G‘iyosiddin Pirshoh", "Malik Ashraf"],
        ["unga qarshi qilich ko‘tarishni istamagan Dehli sultoni", "unga qarshi qo‘shin yuborgan xalifa", "xiyonat qilgan ukasi", "o‘limiga qayg‘urgan Damashq hokimi", "Ozarbayjon otabegi"], 'abcd',
        "Eltutmish – Dehli; Nosir – xalifa; G‘iyosiddin – uka; Malik Ashraf – Damashq.")
t.VENN("Jaloliddinning Hindistondagi faoliyati", "Jaloliddinning Ozarbayjondagi faoliyati",
       [("Shatra hukmdorini yengdi", 1), ("uch yil hukmronlik", 1),
        ("poytaxti Tabriz", 2), ("Marog‘ani jangsiz egalladi", 2),
        ("o‘z nomidan davlat boshqaruvi va mo‘g‘ullarga qarshi kurash rejasi", 3)],
       "Ikkala joyda ham davlat tuzib, kurashni davom ettirdi.")
t.MAPN('saljuq', ['Tabriz', 'Isfahon', 'Bag‘dod', 'Ko‘nya'], "Jaloliddin Manguberdi yangi davlatining poytaxtiga aylantirgan shahar xaritada qaysi raqamda?",
       "Tabriz.")
