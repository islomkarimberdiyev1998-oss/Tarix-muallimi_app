from qlib import Topic, PLACES, REG
TOPICS = {}

# 1-mavzu
t = Topic('y8u1', 8101); TOPICS['y8u1'] = t
t.B("Sulton Muhammad Xorazmshoh qaysi yili Movarounnahrda qoraxoniylar boshqaruviga chek qo‘ydi?", "1212-yilda", "1216-yilda", "1219-yilda", "1206-yilda", "1212-yilda.")
t.B("Sulton Muhammad qaysi shaharni o‘z poytaxti deb e’lon qildi?", "Samarqand", "Urganch", "Buxoro", "Marv", "Samarqand.")
t.B("1216-yilda Xorazmshoh davlatiga qaysi yerlar qo‘shildi?", "G‘azna, G‘ur, Bomiyon", "Kirmon va Mikron", "Shirvon va Arron", "Qashqar va Xo‘tan", "G‘azna, G‘ur, Bomiyon – Sind daryosigacha.")
t.B("Xorazmshohning Bag‘dod xalifaligi bilan kurashi natijasida xalifalik kim bilan yaqinlashdi?", "mo‘g‘ullar bilan", "qoraxitoylar bilan", "saljuqiylar bilan", "g‘aznaviylar bilan", "Mo‘g‘ullar bilan.")
t.B("Xorazmshoh qo‘shinining umumiy soni qancha bo‘lgan?", "400 000 nafarga yaqin", "100 000", "50 000", "1 000 000", "400 mingga yetgan.")
t.B("Xorazmshoh qo‘shinining katta qismini tashkil qilgan nomuntazam armiya qanday atalgan?", "«Lashkari berun»", "«xaros»", "«xofiya»", "«kezik»", "«Lashkari berun».")
t.B("Mamluklardan iborat 10 ming kishilik tansoqchilar qismi qanday atalgan?", "xaros", "xofiya", "avang‘or", "kezik", "Xaros.")
t.B("Qo‘shinning so‘l qanoti qanday atalgan?", "maysara", "maymana", "qalb", "muqaddam", "Maysara (o‘ng qanot – maymana).")
t.B("Raqibni tor-mor etishni yakunlovchi zaxira qism qanday atalgan?", "xofiya", "xaros", "qalb", "yozoq", "Xofiya.")
t.B("Tosh irg‘ituvchi qurol (katapulta) qanday atalgan?", "manjaniq", "dabbobat", "mataris", "jamoluqot", "Manjaniq.")
t.B("Odimlovchi minoralar qanday atalgan?", "mataris", "manjaniq", "salolim", "dabbobat", "Mataris.")
t.B("Xorazmshoh doimiy qo‘shini asosan kimlardan iborat edi?", "qang‘li-qipchoq va turkmanlardan", "arablardan", "mo‘g‘ullardan", "forslardan", "Qang‘li-qipchoq va turkmanlardan.")
t.NAT("Xorazmshoh Bag‘dod xalifaligi bilan kurashdi.", "xalifa Chingizxon saroyiga maxfiy elchi yubordi", "xalifa Xorazmshohga bo‘ysundi", "xalifalik tugatildi", "Xorazmshoh xalifa bo‘ldi", "Maxfiy elchi.")
t.NAT("Sulton Muhammad xalifa bilan munosabatini uzdi.", "u xalifa nomini xutbadan chiqarib tashlashni buyurdi", "u xalifadan yorliq oldi", "u Bag‘dodda yashadi", "u xalifaga soliq to‘ladi", "Xutbadan chiqarildi.")
t.NAT("1216-yilda G‘azna, G‘ur, Bomiyon Xorazmshohlarga o‘tdi.", "Xorazmshoh davlati bevosita Hindiston bilan chegaradosh bo‘lib qoldi", "Xorazm Hindistonga bo‘ysundi", "davlat ikkiga bo‘lindi", "Xorazmshoh Hindistonni egalladi", "Hindiston bilan chegara.")
t.NAT("Mamlakat chegaralarida mudofaaga katta e’tibor qaratildi.", "burjli tosh va xom g‘isht devorli shahar-qal’alar qurildi", "chegaralar ochiq qoldirildi", "qo‘shin tarqatildi", "barcha qal’alar buzildi", "Shahar-qal’alar.")
t.TF("Xorazmshoh qo‘shinining jangovar tartibi avang‘or, o‘ng, so‘l qanotlar va markazdan iborat bo‘lgan.", True, "To‘g‘ri.")
t.TF("Xorazmshoh qo‘shinining ko‘pchiligi piyodalar edi.", False, "Noto‘g‘ri: qo‘shinning ko‘pchiligi otliqlar edi.")
t.TF4([("1217-yilga kelib Mozandaron, Arron, Ozarbayjon Xorazmshohlar tarkibida edi.", True), ("Qal’alarga hujumda shotilar (salolim) ishlatilgan.", True),
       ("Qo‘shinda tuya mingan askarlar ham bo‘lgan.", True), ("Xorazmshoh qo‘shini mo‘g‘ullardan ikki baravar kam edi.", False)],
      "4-noto‘g‘ri: Xorazmshoh qo‘shini mo‘g‘ullarga nisbatan ikki baravar ko‘p bo‘lgan.")
t.MUL([("Xorazmshoh davlati Kaspiy dengizidan Hindistongacha cho‘zilgan.", True),
       ("Urush vaqtida xalq lashkarlari tuzilgan.", True),
       ("Xorazmshoh 1212-yilda Bag‘dodni egallagan.", False)],
      "III noto‘g‘ri: 1212-yilda qoraxoniylar boshqaruviga chek qo‘yilgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["qoraxoniylar boshqaruviga chek qo‘yildi", "G‘azna, G‘ur, Bomiyon qo‘shildi", "Mozandaron, Arron, Ozarbayjon Xorazmshohlar tarkibida"],
      "1212 → 1216 → 1217.")
t.MATCH("Harbiy atamalarni ma’nosi bilan moslashtiring.", ["maymana", "maysara", "qalb", "muqaddam"],
        ["o‘ng qanot", "so‘l qanot", "markaz", "avang‘or (oldingi qism)", "zaxira qism"], 'abcd',
        "Maymana – o‘ng; maysara – so‘l; qalb – markaz; muqaddam – avang‘or.")
t.VENN("Xaros", "Lashkari berun",
       [("mamluklardan iborat 10 ming tansoqchi", 1), ("hukmdorning xos qismi", 1),
        ("nomuntazam armiya", 2), ("qo‘shinning katta qismini tashkil etgan", 2),
        ("Xorazmshoh qo‘shini tarkibida", 3)],
       "Ikkalasi Xorazmshoh qo‘shini tarkibida.")
t.MAPN('iranafg', ['Samarqand', 'G‘azna', 'Isfahon', 'Bag‘dod'], "Sulton Muhammad Xorazmshoh poytaxt deb e’lon qilgan shahar xaritada qaysi raqamda?",
       "Samarqand.")

# 2-mavzu
t = Topic('y8u2', 8102); TOPICS['y8u2'] = t
t.B("Sulton Muhammad 1216-yilda Xitoyga kimni elchi qilib yubordi?", "Sayyid Bahouddin Roziy", "Mahmud Yalavoch", "Ibn Kafroj Bug‘ro", "Inolchiq", "Sayyid Bahouddin Roziy.")
t.B("Chingizxon Xorazmshohni maktubida qanday deb atagan?", "kunbotar tomon podshosi", "kunchiqar tomon podshosi", "xalifa", "ulug‘ xon", "«Men kunchiqar, u kunbotar tomon podshosi».")
t.B("Xorazmshoh Chingizxon haqida ma’lumot so‘rab, o‘ziga xizmat qilishni taklif etgan elchi kim?", "Mahmud Yalavoch", "Bahouddin Roziy", "Ibn Kafroj Bug‘ro", "Uxun", "Mahmud Yalavoch.")
t.B("Mahmud Yalavoch Xorazmshohga mo‘g‘ullar haqida nima dedi?", "«harbiy kuchi sizning qudratingiz oldida hech narsa emas»", "«mo‘g‘ullar yengilmas»", "«Chingizxon sizga bo‘ysunadi»", "«mo‘g‘ullar Xitoyni egallay olmadi»", "U Xorazmshohni aldagan.")
t.B("1218-yilda O‘trorga kelgan mo‘g‘ul karvonida nechta musulmon savdogari bo‘lgan?", "450 ta", "100 ta", "50 ta", "1000 ta", "100 mo‘g‘ul va 450 musulmon savdogari.")
t.B("O‘tror hokimi kim edi?", "Inolchiq (G‘oyirxon)", "Temur Malik", "Malik Ingu", "Xumortegin", "Inolchiq – G‘oyirxon.")
t.B("Abulg‘oziyning yozishicha Inolchiq Sulton Muhammadga kim bo‘lgan?", "tog‘asi", "akasi", "o‘g‘li", "kuyovi", "Tog‘asi.")
t.B("Chingizxon O‘tror voqeasidan keyin Xorazmshohga kimni elchi qilib yubordi?", "Ibn Kafroj Bug‘roni", "Mahmud Yalavochni", "Bahouddin Roziyni", "Jebeni", "Ibn Kafroj Bug‘roni.")
t.B("Temuchin qachon «Chingizxon» deb e’lon qilindi?", "1206-yilda", "1216-yilda", "1219-yilda", "1227-yilda", "1206-yilda, Onon daryosi bo‘yidagi qurultoyda.")
t.B("Chingizxon tashkil etgan davlat qanday atalgan?", "«Yeke mong‘ol ulus»", "«Oltin O‘rda»", "«Chig‘atoy ulusi»", "«Qoraxitoy»", "«Yeke mong‘ol ulus».")
t.B("Chingizxonning 10 ming kishilik xos soqchilar qismi qanday atalgan?", "kezik (keshik)", "xaros", "xofiya", "Lashkari berun", "Kezik (keshik).")
t.B("Mo‘g‘ullarning asosiy taktik hiylasi nima edi?", "soxta chekinish", "uzoq qamal", "dengiz jangi", "tunnel qazish", "Soxta chekinish.")
t.B("1216-yilda Xorazmshoh va mo‘g‘ullar qaysi daryo bo‘yida jang qildi?", "Irg‘iz", "Sirdaryo", "Irtish", "Talas", "Irg‘iz daryosi bo‘yida.")
t.B("Irg‘iz jangida Xorazmshohni kimning xos lashkarlari qutqarib qoldi?", "Jaloliddinning", "Temur Malikning", "Inolchiqning", "Qutbiddinning", "Jaloliddinning.")
t.B("Irg‘iz jangida mo‘g‘ullarga kim boshchilik qilgan?", "Jo‘chixon", "Chig‘atoy", "O‘qtoy", "Subutoy", "Jo‘chixon.")
t.B("«Tabaqoti Nosiriy» asari muallifi kim?", "Minhojiddin ibn Sirojiddin", "Rashiduddin", "Juvayniy", "Abulg‘oziy", "Abu Usmon Minhojiddin ibn Sirojiddin.")
t.NAT("Inolchiq karvon ahlini savdogar niqobidagi mo‘g‘ul josuslari deb hisobladi.", "u karvon a’zolarini qirib tashladi, omon qolgan bir kishi Chingizxonga xabar berdi", "u karvonni ozod qo‘yib yubordi", "karvon Samarqandga yetib bordi", "u Chingizxonga sovg‘a yubordi", "O‘tror voqeasi.")
t.NAT("Chingizxon Inolchiqni mo‘g‘ullarga topshirishni talab qildi.", "Xorazmshoh buni haqorat deb bilib, elchi Ibn Kafroj Bug‘roni o‘ldirtirdi", "Xorazmshoh Inolchiqni topshirdi", "Inolchiq qochib ketdi", "ikki davlat ittifoq tuzdi", "Elchi o‘ldirildi.")
t.NAT("Mahmud Yalavoch Chingizxonga qaytib, Xorazmshohlar davlatining kuchli va kuchsiz jihatlarini yetkazdi.", "Chingizxon ko‘proq ma’lumot to‘plash uchun katta savdo karvoni yubordi", "Chingizxon urushdan voz kechdi", "Chingizxon Xorazmshohga bo‘ysundi", "Chingizxon Xitoyga qaytdi", "Katta karvon yuborildi.")
t.NAT("Irg‘iz jangida birinchi kun hech bir tomon g‘alaba qozonmadi.", "mo‘g‘ullar gulxan yoqib, sezdirmasdan qarorgohini tark etdi", "mo‘g‘ullar taslim bo‘ldi", "Xorazmshoh asir tushdi", "Jo‘chixon halok bo‘ldi", "Gulxan hiylasi.")
t.TF("Mo‘g‘ullarning ba’zi o‘qlari maxsus hushtaklar bilan ta’minlangan.", True, "To‘g‘ri.")
t.TF("Chingizxon O‘tror voqeasidan oldin Xorazmshohga urush e’lon qilgan edi.", False, "Noto‘g‘ri: urush O‘tror voqeasi va elchining o‘ldirilishidan keyin e’lon qilingan.")
t.TF4([("Chingizxon 1218–1219-yillarda Gobidan Tangritog‘gacha bo‘lgan viloyatlarni birlashtirdi.", True), ("Mo‘g‘ullar uzoqdan jang qilish taktikasini afzal ko‘rgan.", True),
       ("Irg‘iz jangida Xorazmshohning 60 ming kishilik qo‘shini qatnashgan.", True), ("Ibn Kafroj Bug‘roning ikki mulozimi qatl etilgan.", False)],
      "4-noto‘g‘ri: mulozimlarning soqol-mo‘ylovlari qirib tashlangan, o‘zi o‘ldirilgan.")
t.MUL([("Turkiylarda elchi va xabarchilarga nisbatan «yalavoch» atamasi ishlatilgan.", True),
       ("Mo‘g‘ul qo‘shinida birinchi qatorda og‘ir qurollangan otliqlar turgan.", True),
       ("Irg‘iz jangida mo‘g‘ullar 60 ming, Xorazmshoh 20 ming kishi bilan qatnashgan.", False)],
      "III noto‘g‘ri: Xorazmshohda 60 ming, mo‘g‘ullarda 20 ming kishi bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Temuchin Chingizxon deb e’lon qilindi", "Bahouddin Roziy elchiligi va Irg‘iz jangi", "O‘tror voqeasi", "Chingizxonning Movarounnahrga yurishi"],
      "1206 → 1216 → 1218 → 1219.")
t.MATCH("Shaxslarni ularga oid voqealar bilan moslashtiring.", ["Bahouddin Roziy", "Mahmud Yalavoch", "Inolchiq", "Ibn Kafroj Bug‘ro"],
        ["Xorazmshohning Xitoyga elchisi", "Xorazmshohni aldagan Chingizxon elchisi", "karvonni qirib tashlagan O‘tror hokimi", "o‘ldirilgan Chingizxon elchisi", "Xo‘jand hokimi"], 'abcd',
        "Roziy – elchi; Yalavoch – aldagan; Inolchiq – O‘tror; Ibn Kafroj – o‘ldirilgan elchi.")
t.VENN("Xorazmshoh qo‘shini", "Mo‘g‘ul qo‘shini",
       [("«Lashkari berun» va xaros", 1), ("qo‘shinning asosini turkiy qismlar tashkil etgan", 1),
        ("10 ming kishilik kezik", 2), ("soxta chekinish hiylasi", 2),
        ("asosan otliqlardan iborat", 3)],
       "Ikkalasi asosan otliqlardan iborat.")
t.MAPN('ca', ['O‘tror', 'Samarqand', 'Ko‘hna Urganch', 'Balx'], "1218-yilda mo‘g‘ul savdo karvoni qirib tashlangan chegara shahri xaritada qaysi raqamda?",
       "O‘tror.")

# 3-mavzu
t = Topic('y8u3', 8103); TOPICS['y8u3'] = t
t.B("Harbiy kengashda kuchlarni bir joyga to‘plab zarba berishni taklif qilgan sarkardalar kimlar?", "Jaloliddin va Temur Malik", "Inolchiq va Xumortegin", "Tog‘ayxon va Qutlug‘xon", "O‘zloqshoh va Oqshoh", "Jaloliddin va Temur Malik.")
t.B("Sulton Muhammad qanday taktikani qo‘llashga qaror qildi?", "qo‘shinni shaharlarga bo‘lib, mudofaa taktikasini", "bir joyga to‘plab hujum", "dengizdan hujum", "Mo‘g‘ulistonga yurish", "Qo‘shinni shaharlarga bo‘lib, mudofaa taktikasi.")
t.B("Chingizxon necha ming kishilik asosiy kuchlar bilan 1219-yilda yurish boshladi?", "200 mingga yaqin", "50 ming", "400 ming", "1 million", "200 mingga yaqin.")
t.B("Chingizxon O‘tror yaqinida qo‘shinini necha qismga bo‘ldi?", "4", "2", "3", "6", "4 qismga.")
t.B("O‘trorni qamal qilish uchun kimlar qoldirildi?", "Chig‘atoy va O‘qtoy", "Jo‘chi", "Aloq no‘yon va Suketu Cherbi", "Jebe va Subutoy", "Chig‘atoy va O‘qtoy.")
t.B("O‘trorliklar shaharni necha oy mudofaa qildi?", "besh oy", "yetti oy", "bir oy", "uch kun", "Besh oy (ark yana bir oy).")
t.B("Mo‘g‘ullar Buxoroni qachon to‘liq egalladi?", "1220-yil 16-fevralda", "1220-yil martda", "1221-yil boshida", "1219-yil sentyabrda", "1220-yil 16-fevral.")
t.B("Buxoro arkining qamali necha kun davom etdi?", "12 kun", "3 kun", "5 oy", "7 oy", "12 kun.")
t.B("Buxoro oqsoqollari kim boshchiligida Chingizxon huzuriga bordi?", "qozi Badriddin", "Ko‘kxon", "Tog‘ayxon", "Najmiddin Kubro", "Buxoro qozisi Badriddin.")
t.B("Samarqand qamaliga Chingizxon qaysi qasrdan turib boshchilik qildi?", "Ko‘ksaroy", "Oqsaroy", "Bog‘i Dilkusho", "Alfir", "Ko‘ksaroy qasridan.")
t.B("Samarqand qo‘shini necha jangchidan iborat bo‘lgan?", "110 ming", "20 ming", "40 ming", "200 ming", "110 ming.")
t.B("Mo‘g‘ullar buzib tashlagan Samarqandning bosh suv inshooti qaysi?", "Jo‘yi arziz (Qo‘rg‘oshin novasi)", "Darg‘om", "Zog‘ariq", "Bo‘zsuv", "Jo‘yi arziz.")
t.B("Mo‘g‘ullar Samarqanddan nechta hunarmandni asir qilib olib ketdi?", "30 ming", "100 ming", "10 ming", "50 ming", "30 ming.")
t.B("Fanokat (Banokat) hokimi kim edi?", "Malik Ingu", "Temur Malik", "Inolchiq", "Tog‘ayxon", "Malik Ingu.")
t.B("Xo‘jand hokimi kim edi?", "Temur Malik", "Malik Ingu", "Qutlug‘xon", "Xumortegin", "Temur Malik.")
t.B("Temur Malik nechta qayiq yasatgan?", "12 ta", "300 ta", "50 ta", "3 ta", "12 ta qayiq.")
t.B("Muhammad Xorazmshoh qayerda vafot etdi?", "Kaspiy dengizidagi Ashuradi orolida", "Urganchda", "Samarqandda", "Ilol qal’asida", "Ashuradi (Ashura) orolida, 1220-yil dekabr.")
t.B("Urganch mudofaasida qatnashgan 76 yoshli alloma kim?", "Najmiddin Kubro", "Ahmad Yassaviy", "Bahouddin Naqshband", "Zamaxshariy", "Najmiddin Kubro (Ahmad ibn Umar Xivaqiy).")
t.B("Urganch mudofaasi kimning qo‘lida qoldi?", "Xumortegin", "Jaloliddin", "Temur Malik", "Qutlug‘xon", "Turkon Xotun qarindoshi Xumortegin.")
t.NAT("Sulton Muhammad bir joyga to‘plangan qo‘shin uni taxtdan ag‘darishidan qo‘rqdi.", "u qo‘shinni turli shaharlarga bo‘lib yubordi", "u barcha kuchni Samarqandga to‘pladi", "u Mo‘g‘ulistonga yurish qildi", "u qo‘shinni tarqatib yubordi", "Kuchlar tarqatildi.")
t.NAT("Samarqand amirlari mo‘g‘ullarning ozligini ko‘rib, qo‘shinni shahardan chiqardi.", "mo‘g‘ullar soxta chekinib, pistirmada ularni qirib tashladi", "Samarqandliklar g‘alaba qozondi", "mo‘g‘ullar taslim bo‘ldi", "Chingizxon asir tushdi", "Pistirma.")
t.NAT("Mo‘g‘ullar Jo‘yi arzizni buzib tashladi.", "20 mingga yaqin himoyachilar taslim bo‘lishga majbur bo‘ldi", "shahar suvga to‘ldi va qutqarildi", "mo‘g‘ullar chekindi", "Samarqand yana bir yil chidadi", "Taslim bo‘lish.")
t.NAT("Mo‘g‘ullar qal’ani suvga bostirish uchun daryoga tosh to‘kdi.", "Temur Malik qayiqlarda tunda hujum qilib, ko‘tarmani buzdirdi", "Xo‘jand darhol taslim bo‘ldi", "Temur Malik asir tushdi", "daryo qurib qoldi", "Ko‘tarma buzildi.")
t.NAT("Urganchliklar ona shahrini mo‘g‘ullarga topshirishga ko‘nmadi.", "poytaxt Urganch qamali yetti oy davom etdi", "Urganch bir kunda taslim bo‘ldi", "mo‘g‘ullar Urganchni chetlab o‘tdi", "Urganch Jaloliddin qo‘lida qoldi", "Yetti oylik qamal.")
t.TF("Najmiddin Kubro «Yo Vatan, yo sharofatli o‘lim!» deb xitob qilgan.", True, "To‘g‘ri.")
t.TF("Muhammad Xorazmshoh o‘limidan oldin Qutbiddinni taxt vorisi deb e’lon qildi.", False, "Noto‘g‘ri: Qutbiddinning vorisligini bekor qilib, Jaloliddinni valiahd etdi.")
t.TF4([("Chingizxon lashkariga uyg‘ur ediquti va qarluqlar xoni Arslonxon qo‘shildi.", True), ("Urganch egallangach, 100 ming hunarmand qo‘lga olingan.", True),
       ("Fanokat hokimi 3 kun qarshilik ko‘rsatgan.", True), ("Chingizxon Buxoroda faqat masjidlarni yoqtirdi.", False)],
      "4-noto‘g‘ri: shahar yoqilgan, faqat g‘ishtdan qurilgan katta masjid va ba’zi binolar omon qolgan.")
t.MUL([("G‘oyirxon Chingizxon huzurida qatl etilgan.", True),
       ("Samarqandda 20 ta jangovar fil bo‘lgan.", True),
       ("Temur Malik mo‘g‘ullarga taslim bo‘lib, ularga xizmat qilgan.", False)],
      "III noto‘g‘ri: u oxirigacha kurashib, keyin Jaloliddinga qo‘shilgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Chingizxon chegaradan o‘tdi", "Buxoro egallandi", "Samarqandga yurish", "Muhammad Xorazmshoh vafot etdi", "Urganchga yurish boshlandi"],
      "1219-y. sentyabr → 1220-y. fevral → 1220-y. mart → 1220-y. dekabr → 1221-y. boshi.")
t.MATCH("Shaharlarni mudofaachilari bilan moslashtiring.", ["O‘tror", "Xo‘jand", "Fanokat", "Urganch"],
        ["G‘oyirxon (Inolchiq)", "Temur Malik", "Malik Ingu", "Xumortegin va Najmiddin Kubro", "qozi Badriddin"], 'abcd',
        "O‘tror – G‘oyirxon; Xo‘jand – Temur Malik; Fanokat – Malik Ingu; Urganch – Xumortegin.")
t.VENN("O‘tror mudofaasi", "Urganch mudofaasi",
       [("G‘oyirxon boshchilik qilgan", 1), ("besh oy davom etgan", 1),
        ("yetti oy davom etgan", 2), ("Najmiddin Kubro qatnashgan", 2),
        ("mo‘g‘ullarga qahramonona qarshilik", 3)],
       "Ikkalasida qahramonona qarshilik ko‘rsatilgan.")
t.MAPN('ca', ['Xo‘jand', 'Buxoro', 'Ko‘hna Urganch', 'Termiz'], "Temur Malik qahramonona mudofaa qilgan, Sirdaryo ikkiga ajralgan joydagi shahar xaritada qaysi raqamda?",
       "Xo‘jand.")
