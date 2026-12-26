from qlib import Topic, PLACES, REG
TOPICS = {}

# 22-mavzu. Suriya va Iroq
t = Topic('y11j22', 11122); TOPICS['y11j22'] = t
t.B("Harbiy to‘ntarish orqali hokimiyatga kelib, Suriyani 2000-yilgacha boshqargan rahbar kim?", "Hofiz Asad", "Bashar Asad", "Saddam Husayn", "Abu Muhammad al-Jo‘loniy", "Hofiz Asad.")
t.B("2000-yilda Suriyada hokimiyatga kim keldi?", "Bashar Asad", "Hofiz Asad", "Abu Bakr al-Bag‘dodiy", "Saddam Husayn", "Bashar Asad.")
t.B("Bashar Asad Isroil bilan qaysi masalada muzokaralarni tikladi?", "Jo‘lon tepaliklari", "G‘azo sektori", "Sinay yarimoroli", "Iordan daryosining g‘arbiy sohili", "Jo‘lon tepaliklari.")
t.B("B. Asad necha yildan beri Livanda turgan Suriya qo‘shinlarini olib chiqdi?", "30 yildan", "10 yildan", "5 yildan", "50 yildan", "30 yildan beri turgan.")
t.B("XXI asr boshida arab mamlakatlarida boshlangan inqilobiy jarayonlar qanday nomlanadi?", "«Arab bahori»", "«Juma inqilobi»", "«Mehr»", "«Cho‘l bo‘roni»", "«Arab bahori».")
t.B("2011-yilda Darayya shahrida boshlangan g‘alayonlar qanday nom oldi?", "«Juma inqilobi»", "«Arab bahori»", "«Atirgullar inqilobi»", "«Yasmin inqilobi»", "«Juma inqilobi».")
t.B("2014-yilda «ISHID» o‘zini qanday deb e’lon qildi?", "«Umumjahon xalifaligi»", "«Afg‘oniston Islom amirligi»", "«Suriya ozodlik armiyasi»", "«Jibhat an-Nusra»", "«Umumjahon xalifaligi».")
t.B("Rossiya harbiy-kosmik kuchlari Suriyadagi operatsiyada qachondan ishtirok etdi?", "2015-yildan", "2011-yildan", "2013-yildan", "2017-yildan", "2015-yildan.")
t.B("«ISHID» guruhi qaysi yili tor-mor qilindi?", "2017-yilda", "2015-yilda", "2014-yilda", "2024-yilda", "2017-yilda.")
t.B("AQSH qo‘shinlari Idlib provinsiyasida qaysi terroristik harakat yetakchisini o‘ldirgani e’lon qilindi?", "Abu Bakr al-Bag‘dodiy", "Usoma bin Lodin", "Abu Muhammad al-Jo‘loniy", "mulla Umar", "Abu Bakr al-Bag‘dodiy.")
t.B("2024-yil noyabrda 11 kun ichida Damashqni egallagan guruh qaysi?", "«Hayyat Tahrir ash-Shom»", "«ISHID»", "«Hizbulloh»", "«Suriya ozodlik armiyasi»", "«Hayyat Tahrir ash-Shom».")
t.B("B. Asad oilasi bilan qaysi davlatga qochib ketdi?", "Rossiyaga", "Eronga", "Turkiyaga", "Iroqqa", "Rossiyaga.")
t.B("Suriyada hokimiyatni egallagan kim?", "Abu Muhammad al-Jo‘loniy", "Abu Bakr al-Bag‘dodiy", "Bashar Asad", "Saddam Husayn", "Abu Muhammad al-Jo‘loniy.")
t.B("2003-yilda Bag‘dodga qaysi davlatlar qo‘shinlari bostirib kirdi?", "AQSH va Buyuk Britaniya", "Rossiya va Eron", "Turkiya va Fransiya", "Isroil va AQSH", "AQSH va Buyuk Britaniya.")
t.B("2005-yilgi konstitutsiyaga ko‘ra Iroq qanday davlat deb e’lon qilindi?", "parlamentar federativ respublika", "mutlaq monarxiya", "islom amirligi", "unitar prezidentlik respublikasi", "Parlamentar federativ respublika.")
t.B("2010-yilgi Iroq parlament saylovida kutilmaganda kim g‘olib chiqdi?", "muxolifatdagi sunniylar", "shialar", "kurdlar", "kommunistlar", "Muxolifatdagi sunniylar.")
t.B("AQSHning Iroqqa nisbatan siyosati xato ekanligini tan olgan prezident kim?", "B. Obama", "J. Bush", "D. Tramp", "B. Klinton", "Barak Obama.")
t.B("Urush hududlaridagi o‘zbekistonlik ayollar va bolalarni qaytarish operatsiyasi qanday nomlangan?", "«Mehr»", "«Umid»", "«Saxovat»", "«Vatan»", "«Mehr».")
t.B("«Mehr» operatsiyalari orqali nechadan ortiq ayol va bola O‘zbekistonga qaytarildi?", "500 nafardan", "50 nafardan", "5000 nafardan", "100 nafardan", "500 nafardan ortiq.")
t.NAT("Bashar Asad savdo va moliya sohasini liberallashtirdi.", "faqat Damashq va Halab kabi yirik shaharlarda iqtisod jonlandi, qishloqlarda ishsizlik ortdi", "butun mamlakatda ishsizlik yo‘qoldi", "qishloqlar boyib ketdi", "Suriya sotsializmni tikladi", "Notekis rivojlanish.")
t.NAT("2013–2014-yillarda «ISHID» Iroq va Suriya hududida davlat tuzib, xalifalik e’lon qildi.", "AQSH va ittifoqchilari harbiy intervensiya boshlab, islomiy guruhlar pozitsiyalarini bombardimon qildi", "AQSH ISHIDni tan oldi", "Suriya urushi tugadi", "Rossiya Suriyadan chiqib ketdi", "Harbiy intervensiya.")
t.NAT("Saddam Husayn BMT inspektorlarini josuslikda ayblab, mamlakatdan quvib chiqardi.", "1999–2000-yillarda AQSH boshchiligidagi kuchlar Iroq harbiy obyektlarini bombardimon qildi", "BMT Iroqni qo‘llab-quvvatladi", "Iroq BMTga a’zo bo‘ldi", "AQSH Iroq bilan ittifoq tuzdi", "Bombardimon.")
t.NAT("2017-yilda «ISHID» guruhi tor-mor qilindi.", "Rossiya o‘z harbiy operatsiyalarini to‘xtatish imkoniga ega bo‘ldi", "Rossiya qo‘shinlarini ko‘paytirdi", "Suriyada to‘liq tinchlik o‘rnatildi", "Asad iste’foga chiqdi", "Rossiya operatsiyalarini to‘xtatdi.")
t.TF("Suriyada tibbiyot va ta’lim bepul.", True, "To‘g‘ri.")
t.TF("2005-yilgi Iroq konstitutsiyasi faqat sunniy arablar manfaatlariga asoslangan.", False, "Noto‘g‘ri: sunniy arablar, shia arablar va kurdlar kelishuviga asoslangan.")
t.TF4([("2023-yilgi Gallup so‘rovida ishtirokchilarning 60% i Iroqda yashash darajasi yomonlashganini bildirdi.", True), ("Suriyada erkaklar 60 yoshida pensiyaga chiqadi.", True),
       ("2011-yildan keyingi 13 yilda Suriya amalda uch qismga bo‘linib ketdi.", True), ("Bashar Asad Saddam Husayn bilan murosasiz dushmanlikni davom ettirdi.", False)],
      "4-noto‘g‘ri: B. Asad Saddam Husayn bilan yarashdi.")
t.MUL([("1990-yillarda Suriyadagi turg‘unlik eng dahshatli qurg‘oqchilik bilan ham bog‘liq edi.", True),
       ("Suriya mojarosida Turkiya, Eron, Saudiya Arabistoni, Isroil manfaatlari namoyon bo‘ldi.", True),
       ("2003-yilgi bosqindan keyin Iroqda darhol demokratiya va tinchlik o‘rnatildi.", False)],
      "III noto‘g‘ri: demokratiya va tinchlik o‘rnatilmadi, terroristik harakatlar avj oldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Bashar Asad hokimiyatga keldi", "AQSH va Britaniya Bag‘dodga kirdi", "Iroq konstitutsiyasi qabul qilindi", "«Juma inqilobi» boshlandi", "«ISHID» xalifalik e’lon qildi", "Damashq «Hayyat Tahrir ash-Shom» qo‘liga o‘tdi"],
      "2000 → 2003 → 2005 → 2011 → 2014 → 2024.")
t.MATCH("Shaxslarni ularga oid voqealar bilan moslashtiring.", ["Hofiz Asad", "Bashar Asad", "Saddam Husayn", "Abu Bakr al-Bag‘dodiy"],
        ["2000-yilgacha Suriyani boshqargan", "2024-yilda Rossiyaga qochib ketgan", "BMT inspektorlarini mamlakatdan quvib chiqargan", "Idlibda o‘ldirilgan terroristik harakat yetakchisi", "Afg‘oniston tolibon yetakchisi"], 'abcd',
        "H. Asad – 2000-yilgacha; B. Asad – Rossiyaga qochgan; Saddam – inspektorlar; al-Bag‘dodiy – Idlib.")
t.VENN("Suriya", "Iroq",
       [("«Juma inqilobi»", 1), ("Jo‘lon tepaliklari masalasi", 1),
        ("2003-yilda AQSH va Britaniya bosqini", 2), ("parlamentar federativ respublika (2005)", 2),
        ("«ISHID» faoliyat yuritgan hudud", 3)],
       "«ISHID» Iroq va qisman Suriya hududida davlat tuzgan.")
t.MAPN('suriq', ['Damashq', 'Halab', 'Bag‘dod', 'Mosul'], "2003-yilda AQSH va Buyuk Britaniya qo‘shinlari bostirib kirib, S. Husayn hukumati qulagan shahar xaritada qaysi raqamda?",
       "Bag‘dod.")

# 23-mavzu. Ko'rfaz arab mamlakatlari
t = Topic('y11j23', 11123); TOPICS['y11j23'] = t
t.B("Saudiya Arabistoni Arabiston yarimorolining qancha hududini egallagan?", "80%", "50%", "95%", "30%", "80%.")
t.B("2025-yilda Saudiya Arabistoni aholisining qancha qismi chet elliklar?", "38% dan ortig‘i", "85%", "5%", "99%", "38% dan ortig‘i (aholi 38,8 mln).")
t.B("Saudiya Arabistoni qaysi Amerika kompaniyasi bilan neft qazish bo‘yicha kelishgan?", "«Aramco»", "«Kuwait oil company»", "«ACWA Power»", "«SABIC»", "«Aramco».")
t.B("Saudiya Arabistonida birinchi konstitutsiya qachon qabul qilindi?", "1990-yillarda", "1971-yilda", "2005-yilda", "1961-yilda", "1990-yillarda.")
t.B("Podshoh Abdulloh qaysi yillarda hukmronlik qilgan?", "2005–2015-yillarda", "1990–2000-yillarda", "2015–2025-yillarda", "1971–1981-yillarda", "2005–2015.")
t.B("Ayollar ishlari bo‘yicha vazir o‘rinbosari etib tayinlangan malika kim?", "Nora al-Fayz", "Salmon bin Abdulaziz", "Zoid bin Sulton", "Qobus", "Malika Nora al-Fayz.")
t.B("2015-yilda Saudiya taxtiga kim keldi?", "Salmon bin Abdulaziz Ol Saud", "Muhammad bin Salmon", "Abdulloh bin Abdulaziz", "Zoid bin Sulton Ol-Nahayon", "80 yoshli Salmon bin Abdulaziz.")
t.B("Hozir Saudiya Arabistonini podshoh nomidan kim boshqarmoqda?", "valiahd Muhammad bin Salmon", "podshoh Abdulloh", "malika Nora al-Fayz", "sulton Qobus", "Valiahd shahzoda Muhammad bin Salmon.")
t.B("BAA qachon tashkil topgan?", "1971-yil 2-dekabrda", "1971-yil 3-sentyabrda", "1961-yilda", "1990-yil 2-avgustda", "1971-yil 2-dekabr.")
t.B("BAA nechta amirlikdan iborat?", "yettita", "beshta", "o‘nta", "uchta", "Yettita.")
t.B("BAA neft boyliklarining 95% i qaysi amirlikka tegishli?", "Abu Dabi", "Dubay", "Sharja", "Ajman", "Abu Dabi (5% i Dubayga).")
t.B("BAA aholisining qancha qismi migrantlardan iborat?", "85%", "38%", "33%", "50%", "85%.")
t.B("BAAning turistik poytaxti qaysi shahar?", "Dubay", "Abu Dabi", "Sharja", "Al-Fujayra", "Dubay.")
t.B("Dunyodagi eng baland bo‘lishi kutilayotgan 122 qavatli bino qanday nomlanadi?", "«Pentominium»", "«Burj al-Mamlaka»", "«Dubay Xalqaro savdo markazi»", "«Masdar»", "«Pentominium» (516 m).")
t.B("Iroq armiyasi Kuvaytga qachon bostirib kirdi?", "1990-yil 2-avgustda", "1991-yil 28-fevralda", "2003-yilda", "1961-yilda", "1990-yil 2-avgust.")
t.B("Kuvayt qachon ozod qilindi?", "1991-yil 28-fevralda", "1990-yil 2-avgustda", "1992-yilda", "1993-yilda", "1991-yil 28-fevral.")
t.B("Kuvayt qachon to‘liq mustaqillikka erishdi?", "1961-yilda", "1971-yilda", "1991-yilda", "1946-yilda", "1961-yilda.")
t.B("2023-yilda Qatarda YIM aholi jon boshiga qancha bo‘ldi?", "121 124 dollar", "48 600 dollar", "12 112 dollar", "1 211 240 dollar", "121 124 AQSH dollari (dunyoda 5-o‘rin).")
t.B("Qatar tabiiy gaz zaxirasi bo‘yicha dunyoda nechanchi o‘rinda?", "uchinchi", "birinchi", "oltinchi", "o‘ninchi", "Uchinchi.")
t.B("Bahrayn nechta oroldan iborat arxipelagda joylashgan?", "30 ta", "17 mingdan ortiq", "7 ta", "300 ta", "30 ta.")
t.B("Omonning birinchi konstitutsiyasini 1996-yilda kim imzoladi?", "sulton Qobus", "podshoh Abdulloh", "shayx Zoid", "podshoh Salmon", "Sulton Qobus.")
t.B("Korxona faoliyati va mahsulot turlarining kengayishi nima deyiladi?", "diversifikatsiya", "arxipelag", "ekstraditsiya", "izolyatsiya", "Diversifikatsiya.")
t.NAT("Kuvayt amiri «Kuwait oil company» bilan neft daromadini teng bo‘lish to‘g‘risida kelishuv imzoladi.", "mamlakat keskin boyib ketdi", "Kuvayt qashshoqlashdi", "Kuvayt Iroqqa qo‘shildi", "neft qazish to‘xtadi", "Keskin boyish.")
t.NAT("Iroq agressiyasi Kuvaytni xavfsizlik konsepsiyasini qayta ko‘rib chiqishga majbur qildi.", "1991-yil sentyabrda AQSH bilan 10 yillik harbiy hamkorlik shartnomasi tuzildi", "Kuvayt armiyasini tarqatdi", "Kuvayt Iroq bilan ittifoq tuzdi", "Kuvayt BMTdan chiqdi", "AQSH bilan shartnoma.")
t.NAT("Neft zaxiralari kamaya boshladi.", "Omon hukumati 2016-yilda iqtisodni diversifikatsiya qilish rejasini qabul qildi", "Omon neft qazishni ko‘paytirdi", "Omon BAAga qo‘shildi", "turizm taqiqlandi", "Diversifikatsiya.")
t.NAT("Qatarda ichimlik suvi dengiz suvini chuchuklashtirish orqali olinadi.", "suv narxi gazlangan ichimliklar va benzindan qimmatroq", "suv bepul tarqatiladi", "Qatar suv eksport qiladi", "Qatarda daryolar ko‘p", "Suv qimmat.")
t.TF("BAAda ta’lim, jumladan oliy ta’lim ham bepul.", True, "To‘g‘ri.")
t.TF("Qatarda ishlayotganlarning asosiy qismi Qatar fuqarolari.", False, "Noto‘g‘ri: faqat 20% i Qatar fuqarolari.")
t.TF4([("Bahraynda qishloq xo‘jaligi uchun hududning 5% idan foydalaniladi.", True), ("Faqat Abu Dabi va Dubay muhim masalalarda veto huquqiga ega.", True),
       ("Sh. Mirziyoyevning 2025-yil yanvardagi BAAga tashrifida strategik sheriklik deklaratsiyasi imzolandi.", True), ("Saudiya Arabistonida 2007-yilgi korrupsiyaga qarshi qonunlar to‘liq samara berdi.", False)],
      "4-noto‘g‘ri: ular samara bermadi.")
t.MUL([("1993-yilga kelib Kuvaytning neft eksportidan daromadi urushdan oldingi darajadan oshdi.", True),
       ("Bahraynda «ALBA» alyumin erituvchi zavodi faoliyat yuritadi.", True),
       ("Qatar 1961-yilda mustaqillikka erishgan.", False)],
      "III noto‘g‘ri: Qatar 1971-yil 3-sentyabrda mustaqillikka erishgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Kuvayt to‘liq mustaqillikka erishdi", "BAA tashkil topdi", "Iroq Kuvaytga bostirib kirdi", "Omonning birinchi konstitutsiyasi", "Abdulloh podshoh bo‘ldi", "Salmon bin Abdulaziz taxtga keldi"],
      "1961 → 1971 → 1990 → 1996 → 2005 → 2015.")
t.MATCH("Mamlakatlarni ularga xos jihatlar bilan moslashtiring.", ["Saudiya Arabistoni", "BAA", "Qatar", "Bahrayn"],
        ["«Aramco» bilan neft kelishuvi, Makka va Madina", "yettita amirlik, turistik poytaxti Dubay", "aholi jon boshiga YIM bo‘yicha dunyoda 5-o‘rin", "30 ta oroldan iborat arxipelag", "sulton Qobus konstitutsiyasi"], 'abcd',
        "Saudiya – Aramco; BAA – 7 amirlik; Qatar – 5-o‘rin; Bahrayn – arxipelag.")
t.VENN("Saudiya Arabistoni", "BAA",
       [("Arabiston yarimorolining 80% hududi", 1), ("podshohlik, Ol Saud sulolasi", 1),
        ("1971-yilda tashkil topgan federatsiya", 2), ("aholining 85% i migrantlar", 2),
        ("Ko‘rfaz arab mamlakati, neftga boy", 3)],
       "Ikkalasi neftga boy Ko‘rfaz arab mamlakatlari.")
t.MAPN('arabia', ['Abu Dabi', 'Ar-Riyod', 'Kuvayt', 'Maskat'], "BAA neft boyliklarining 95% i tegishli bo‘lgan amirlik markazi xaritada qaysi raqamda?",
       "Abu Dabi.")
