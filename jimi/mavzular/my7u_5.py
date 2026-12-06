from qlib import Topic, PLACES, REG
TOPICS = {}

# 20-21. VIII asrda Xuroson va Movarounnahr
t = Topic('y7u20-21', 7120); TOPICS['y7u20-21'] = t
t.B("Umaviylarga qarshi norozilik qaysi xalifa davrida nihoyatda kuchaydi?", "Marvon Muhammad", "Horun ar-Rashid", "Ma’mun", "Muoviya I", "Xalifa Marvon Muhammad.")
t.B("Abbosiylar Xurosonga yuborgan kufalik targ‘ibotchi kim?", "Abu Muslim", "Ziyod ibn Solih", "Qutayba ibn Muslim", "Ashros", "Abu Muslim.")
t.B("Abu Muslim tarafdorlari qanday rangdagi libos kiygan?", "qora", "oq", "ko‘k", "qizil", "Qora libos.")
t.B("Abu Muslim qo‘shinlari qaysi xalifalik poytaxtini egalladi?", "Damashq", "Bag‘dod", "Makka", "Kufa", "Damashq.")
t.B("Taxtga abbosiylar xonadonidan kim ko‘tarildi?", "Abul Abbos Saffoh", "Horun ar-Rashid", "Ma’mun", "Abu Ja’far Davonaqiy", "Abul Abbos Saffoh.")
t.B("750-yilda Tan qo‘shiniga kim qo‘mondonlik qilgan?", "Gao Syanchji", "Li Siye", "Duan Shoushi", "Ziyod ibn Solih", "Millati koreys Gao Syanchji.")
t.B("751-yil iyulida Talas daryosi bo‘yida arab qo‘shiniga kim qo‘mondonlik qilgan?", "Ziyod ibn Solih", "Abu Muslim", "Qutayba ibn Muslim", "Ashros", "Ziyod ibn Solih.")
t.B("Talas jangi necha kun davom etgan?", "5 kun", "1 kun", "10 kun", "1 oy", "5 kun.")
t.B("Talas jangida Tan armiyasi tarkibidagi qaysi qabila arablarga qarshi kurashdan bosh tortdi?", "qarluqlar", "o‘g‘uzlar", "qipchoqlar", "uyg‘urlar", "Qarluqlar.")
t.B("Sharqiy Turk xoqonligi kim tomonidan tugatilgan?", "Uyg‘ur xoqonligi", "Tan imperiyasi", "arablar", "qarluqlar", "Uyg‘ur xoqonligi.")
t.B("Qog‘oz asosan nimadan tayyorlangan?", "tut daraxtining po‘stlog‘idan", "papirus qamishidan", "terida", "bambukdan", "Tut daraxti po‘stlog‘idan.")
t.B("Oq rangli, yupqa va silliq qog‘oz turi qanday nomlangan?", "«Samarqand sulton qog‘ozi»", "«Nimkanop»", "«Miri Ibrohimiy»", "«Samarqand shoyi qog‘ozi»", "«Samarqand sulton qog‘ozi».")
t.B("Dolchin rangli, ipak qoldiqlari qo‘shilgan qog‘oz turi qaysi?", "«Nimkanop»", "«Miri Ibrohimiy»", "«Samarqand sulton qog‘ozi»", "«Samarqand shoyi qog‘ozi»", "«Nimkanop».")
t.B("«Oq kiyimlilar» qo‘zg‘oloniga kim rahbarlik qildi?", "Hoshim ibn Hakim (Muqanna)", "Rofe ibn Lays", "Abu Muslim", "Divashtich", "Hoshim ibn Hakim – Muqanna.")
t.B("«Muqanna» laqabining ma’nosi nima?", "«Niqobdor»", "«Oq kiyimli»", "«Payg‘ambar»", "«Bahodir»", "«Niqobdor».")
t.B("Muqanna qaysi g‘oyalarga asoslangan ta’limotni targ‘ib etgan?", "Mazdak g‘oyalariga", "buddaviylik g‘oyalariga", "xristianlik g‘oyalariga", "moniylik g‘oyalariga", "Mazdak g‘oyalariga.")
t.B("Muqanna qarorgohi bo‘lgan Som qal’asi qaysi vohada joylashgan?", "Kesh vohasida", "Farg‘ona vodiysida", "Xorazmda", "Choch vohasida", "Kesh vohasida.")
t.B("Muqanna qo‘zg‘oloni qachongacha davom etdi?", "783-yilgacha", "751-yilgacha", "806-yilgacha", "720-yilgacha", "783-yilgacha.")
t.B("806-yilda xalifalikka qarshi qo‘zg‘olonga kim boshchilik qildi?", "Rofe ibn Lays", "Muqanna", "Abu Muslim", "Tohir ibn Husayn", "Rofe ibn Lays.")
t.NAT("Abbosiylar Abu Muslimning xalq orasidagi obro‘yi ortib borishiga xayrixoh emas edi.", "u poytaxtdan uzoqlashtirilib, Xuroson va Movarounnahrga noib qilib yuborildi", "u xalifa etib saylandi", "u Xitoyga elchi qilib yuborildi", "u Damashqqa hokim qilindi", "Noib sifatida uzoqlashtirildi.")
t.NAT("Talas jangida asir tushgan xitoylik hunarmandlar Samarqandga keltirildi.", "Samarqandda qog‘oz ishlab chiqarish rivojlanib, Samarqand qog‘ozi Sharq va G‘arb bozorlarini egalladi", "Samarqandda ipak ishlab chiqarish to‘xtadi", "xitoyliklar darhol ozod qilindi", "qog‘oz ishlab chiqarish taqiqlandi", "Samarqand qog‘ozi.")
t.NAT("Xalifa Abu Muslimni saroyga chaqirtirib, qatl ettirdi.", "Xuroson va Movarounnahrda abbosiylarga qarshi xalq harakatlari avj oldi", "aholi xalifani qo‘llab-quvvatladi", "arablar Movarounnahrni tark etdi", "Tan imperiyasi Movarounnahrni egalladi", "Xalq harakatlari avj oldi.")
t.NAT("Rofe ibn Lays qo‘zg‘oloni Samarqanddan boshlanib, ko‘plab viloyatlar xalifalik qo‘lidan ketdi.", "Ma’mun Somonxudot nabiralaridan yordam so‘radi", "xalifa taxtdan voz kechdi", "Rofe xalifa bo‘ldi", "qo‘zg‘olon Bag‘dodga yetib bordi", "Somonxudot nabiralaridan yordam.")
t.TF("Talas jangi Tan imperiyasining O‘rta Osiyoni egallash siyosatiga chek qo‘ydi.", True, "To‘g‘ri.")
t.TF("Muqanna qo‘zg‘olonchilarga taslim bo‘lib, xalifaga bo‘ysundi.", False, "Noto‘g‘ri: taslim bo‘lishni istamay o‘z joniga qasd qildi.")
t.TF4([("VIII asrdan mahkama ishlarida mahalliy tillar o‘rnini arab tili egallay boshladi.", True), ("«Oq kiyimlilar» harakati Iloq vodiysi va Shoshga ham ta’sir o‘tkazgan.", True),
       ("Muqanna Marv atrofidagi Koza qishlog‘idan bo‘lgan.", True), ("Abu Muslim tarafdorlarining qora kiyimi faqat to‘y ramzi edi.", False)],
      "4-noto‘g‘ri: qora kiyim motam ramzi va qo‘zg‘olonchilarni ajratib turadigan belgi edi.")
t.MUL([("Xiroj solig‘ining oshirilishi umaviylarga qarshi noroziliklarga sabab bo‘lgan.", True),
       ("Abu Muslim Bag‘dodda davlat va harbiy kuchlarning yuqori lavozimiga tayinlangan.", True),
       ("Talas jangida Xitoy qo‘shini g‘alaba qozongan.", False)],
      "III noto‘g‘ri: Xitoy qo‘shini butunlay yakson qilingan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Gao Syanchji qo‘shini Chochni vayron qildi", "Talas jangi", "Muqanna qo‘zg‘olonining bostirilishi", "Rofe ibn Lays qo‘zg‘oloni"],
      "750 → 751 → 783 → 806.")
t.MATCH("Shaxslarni ularga oid voqealar bilan moslashtiring.", ["Abu Muslim", "Gao Syanchji", "Muqanna", "Rofe ibn Lays"],
        ["Marvni egallab, abbosiylarni taxtga chiqargan", "Talas jangida yengilgan Tan qo‘mondoni", "«Oq kiyimlilar» rahbari", "806-yilgi qo‘zg‘olon rahbari", "Turkash xoqoni"], 'abcd',
        "Abu Muslim – abbosiylar; Gao Syanchji – Talas; Muqanna – Oq kiyimlilar; Rofe – 806.")
t.VENN("Abu Muslim harakati", "Muqanna qo‘zg‘oloni",
       [("qora liboslar", 1), ("umaviylarga qarshi kurash", 1),
        ("oq kiyimlilar", 2), ("Som qal’asidagi qarorgoh", 2),
        ("Xuroson va Movarounnahrda keng tarqalgan", 3)],
       "Ikkalasi Xuroson va Movarounnahrda keng tarqalgan.")
t.MAPN('ca', ['Talas', 'Samarqand', 'Marv', 'Xorazm'], "751-yilda arablar va Tan imperiyasi qo‘shinlari to‘qnashgan daryo bo‘yi xaritada qaysi raqamda?",
       "Talas.")

# 22-23. Qarluqlar. O'g'uzlar. Tohiriylar
t = Topic('y7u22-23', 7122); TOPICS['y7u22-23'] = t
t.B("Qarluqlar qadimda qayerda yashagan?", "Oltoyning g‘arbida, so‘ngra Irtishning o‘rta oqimida", "Orol bo‘yida", "Xorazmda", "Farg‘onada", "Oltoyning g‘arbida, Irtish o‘rta oqimida.")
t.B("Qarluqlar davlati qachon tashkil topdi?", "VIII asr o‘rtalarida", "VI asrda", "X asr boshida", "IX asr oxirida", "VIII asr o‘rtalarida, Yettisuvda.")
t.B("Qarluqlar davlatining poytaxti qaysi shahar?", "Suyob", "Yangikent", "Nishopur", "Taroz", "Suyob.")
t.B("Qarluqlar davlati hukmdori qanday atalgan?", "«yabg‘u» yoki «jabg‘u»", "«ixshid»", "«xudot»", "«xorazmshoh»", "«Yabg‘u» yoki «jabg‘u».")
t.B("Qarluqlar chetga asosan nima olib chiqqan?", "jun va junli mahsulotlar", "qog‘oz", "shisha", "ipak", "Jun, gilam, sholcha, namat.")
t.B("O‘g‘uzlar davlati qachon tashkil topdi?", "IX asr oxiri – X asr boshida", "VIII asr o‘rtalarida", "VI asrda", "XI asrda", "IX asr oxiri – X asr boshi.")
t.B("O‘g‘uzlar davlatining poytaxti qaysi shahar?", "Yangikent", "Suyob", "Jand", "Urganch", "Sirdaryo quyi oqimidagi Yangikent.")
t.B("O‘g‘uzlar davlatiga kim qaqshatqich zarba berdi?", "qipchoqlar", "qarluqlar", "arablar", "somoniylar", "Qipchoqlar.")
t.B("O‘g‘uzlarning Movarounnahrga kelgan qismi qaysi sulola boshchiligida Old Osiyoni istilo qildi?", "saljuqiylar", "somoniylar", "g‘aznaviylar", "qoraxoniylar", "Saljuqiylar.")
t.B("Qarluqlar qaysi xalqlarning etnogenezida muhim rol o‘ynagan?", "o‘zbek va tojiklarning", "turkman va ozarbayjonlarning", "qozoq va qirg‘izlarning", "arab va forslarning", "O‘zbek va tojiklarning.")
t.B("Xalifa Horun ar-Rashid qaysi yillarda hukmronlik qilgan?", "786–809-yillarda", "809–813-yillarda", "821–873-yillarda", "750–775-yillarda", "786–809.")
t.B("Tohir ibn Husayn qaysi viloyat zodagonlaridan edi?", "Hirot", "Samarqand", "Buxoro", "Marv", "Hirot.")
t.B("Tohiriylar sulolasi qaysi yillarda hukmronlik qilgan?", "821–873-yillarda", "786–809-yillarda", "874–999-yillarda", "751–783-yillarda", "821–873.")
t.B("Ma’mun Somonxudot nabiralaridan Nuhga qaysi shaharni berdi?", "Samarqand", "Farg‘ona", "Shosh", "Hirot", "Samarqand.")
t.B("Ahmad ibn Asadga qaysi viloyat tegdi?", "Farg‘ona", "Samarqand", "Shosh va Ustrushona", "Hirot", "Farg‘ona.")
t.B("Tohiriylarga qarshi qo‘zg‘olonga kimlar boshchilik qildi?", "safforiylar – aka-uka Ya’qub va Amr Lays", "Muqanna va Rofe", "Nuh va Ahmad", "Abu Muslim va Ziyod", "Safforiylar.")
t.B("Qo‘zg‘olonchilar 873-yilda qaysi shaharni egalladi?", "Nishopur", "Marv", "Bag‘dod", "Hirot", "Xuroson poytaxti Nishopur.")
t.NAT("Xalifalik qo‘zg‘olonlar va ichki ziddiyatlar natijasida zaiflashdi.", "mustaqil davlatlar paydo bo‘ldi", "xalifalik yanada kuchaydi", "Tan imperiyasi Movarounnahrni egalladi", "barcha qo‘zg‘olonlar to‘xtadi", "Mustaqil davlatlar.")
t.NAT("Ma’mun Tohir ibn Husayn yordamida 813-yilda Bag‘dodni egalladi.", "Tohir 821-yilda Xuroson va Movarounnahr noibi etib tayinlandi", "Tohir xalifa bo‘ldi", "Tohir qatl etildi", "Tohir Xitoyga qochdi", "Tohir noib bo‘ldi.")
t.NAT("Tohiriylar zamonida mehnat ahlining ahvoli og‘ir bo‘lib, soliqlar og‘irlashdi.", "safforiylar qo‘zg‘oloni natijasida tohiriylar hukmronligi tugatildi", "tohiriylar kuchaydi", "soliqlar bekor qilindi", "Samarqand xalifalik poytaxti bo‘ldi", "Tohiriylar tugatildi.")
t.NAT("X asrda qarluqlar Shosh, Farg‘ona va Zarafshon vodiylariga kelib o‘rnashdi.", "ular o‘troq mahalliy aholiga singib ketdi", "ular mahalliy aholini quvib chiqardi", "ular yana Oltoyga qaytdi", "ular ko‘chmanchi bo‘lib qoldi", "Singib ketdi.")
t.TF("X asr o‘rtalariga borib qarluqlarning kattagina qismi musulmon bo‘lgan.", True, "To‘g‘ri.")
t.TF("O‘g‘uzlar qozoq va qirg‘izlarning etnogenezida asosiy rol o‘ynagan.", False, "Noto‘g‘ri: turkman, ozarbayjon, qoraqalpoqlar etnogenezida.")
t.TF4([("Horun ar-Rashid vafotidan so‘ng Ma’mun va Amin o‘rtasida taxt uchun kurash bo‘ldi.", True), ("Yahyoga Shosh va Ustrushona tegdi.", True),
       ("Tohiriylar rasman abbosiylarga qaram hisoblangan.", True), ("O‘g‘uzlar islomni VI asrda qabul qilgan.", False)],
      "4-noto‘g‘ri: o‘g‘uzlar X asrdan islomni qabul qilgan.")
t.MUL([("Qarluqlar Sharqiy Turkiston va Movarounnahr bilan savdo-sotiq olib borgan.", True),
       ("O‘g‘uzlarning bir qismi Shimoliy Kavkaz dashtlariga ko‘chgan.", True),
       ("Ya’qub va Amr Lays dehqon zodagonlari edi.", False)],
      "III noto‘g‘ri: ular misgar hunarmand aka-ukalar edi.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Qarluqlar davlati tashkil topdi", "Horun ar-Rashid xalifa bo‘ldi", "Ma’mun Bag‘dodni egalladi", "Tohir Xuroson noibi etib tayinlandi", "safforiylar Nishopurni egalladi"],
      "VIII asr o‘rtasi → 786 → 813 → 821 → 873.")
t.MATCH("Somonxudot nabiralarini ularga berilgan hududlar bilan moslashtiring.", ["Nuh", "Ahmad", "Yahyo", "Ilyos"],
        ["Samarqand", "Farg‘ona", "Shosh va Ustrushona", "Hirot", "Buxoro"], 'abcd',
        "Nuh – Samarqand; Ahmad – Farg‘ona; Yahyo – Shosh va Ustrushona; Ilyos – Hirot.")
t.VENN("Qarluqlar davlati", "O‘g‘uzlar davlati",
       [("poytaxti Suyob", 1), ("o‘zbek va tojiklar etnogeneziga ta’sir", 1),
        ("poytaxti Yangikent", 2), ("qipchoqlar zarbasidan bo‘lingan", 2),
        ("turkiy davlat, aholisi islomni qabul qilgan", 3)],
       "Ikkalasi turkiy davlat, islomni qabul qilgan.")
t.MAPN('ca', ['Yangikent', 'Suyob', 'Samarqand', 'Nishopur'], "Sirdaryo quyi oqimidagi, O‘g‘uzlar davlatining poytaxti bo‘lgan shahar xaritada qaysi raqamda?",
       "Yangikent.")
