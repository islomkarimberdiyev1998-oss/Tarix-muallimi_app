from qlib import Topic, PLACES, REG
TOPICS = {}

# 20-mavzu. Eron
t = Topic('y11j20', 11120); TOPICS['y11j20'] = t
t.B("Qaysi yilgi inqilob Eronda islomiy boshqaruvni umumdemokratik institutlar bilan birlashtirdi?", "1979-yilgi", "1997-yilgi", "1953-yilgi", "1989-yilgi", "1979-yilgi inqilob.")
t.B("1999-yilda «Oskar» mukofotiga nomzod qilingan eron filmi qaysi?", "«Osmon bolalari»", "«Umid»", "«Safir»", "«Dashti Lut»", "«Osmon bolalari».")
t.B("1997-yilda prezident etib saylangan islohotchi kim?", "Muhammad Hotamiy", "Mahmud Ahmadinejod", "Hasan Ruhoniy", "Ibrohim Raisiy", "Muhammad Hotamiy.")
t.B("2002-yilda J. Bush Eronni qanday mamlakatlar qatoriga qo‘shdi?", "«yovuzlik tayanchi» mamlakatlari", "«Osiyo yo‘lbarslari»", "«yangi industrial mamlakatlar»", "«qo‘shilmaslik harakati»", "«Yovuzlik tayanchi».")
t.B("Eronga harbiy texnika yetkazib berib, atom elektrostansiyasini qurayotgan davlat qaysi?", "Rossiya", "Fransiya", "Germaniya", "Buyuk Britaniya", "Rossiya.")
t.B("2005-yilda prezident bo‘lgan ultrakonservator kim?", "Mahmud Ahmadinejod", "Muhammad Hotamiy", "Hasan Ruhoniy", "Mas’ud Pazishkiyon", "Mahmud Ahmadinejod.")
t.B("2009-yilda Eron fazoga chiqargan sun’iy yo‘ldosh nomi nima?", "«Umid»", "«Safir-2»", "«Semnon»", "«Ozodlik»", "«Umid» («Safir-2» raketasi yordamida).")
t.B("«Umid» sun’iy yo‘ldoshi qaysi kosmodromdan uchirildi?", "Semnondagi", "Tehrondagi", "Isfahondagi", "Mashhaddagi", "Semnondagi kosmodrom.")
t.B("2013-yil iyunda prezidentlik saylovida kim g‘alaba qozondi?", "Hasan Ruhoniy", "Ibrohim Raisiy", "Mahmud Ahmadinejod", "Muhammad Hotamiy", "Hasan Ruhoniy.")
t.B("Eron yadroviy dasturi bo‘yicha kelishuv qachon imzolandi?", "2015-yil iyulda", "2018-yilda", "2013-yil iyunda", "2009-yilda", "2015-yil iyul, oltita davlat bilan.")
t.B("Qaysi davlat 2018-yilda yadroviy kelishuvdan chiqdi?", "AQSH", "Rossiya", "Xitoy", "Fransiya", "AQSH.")
t.B("2024-yilda aviahalokat oqibatida halok bo‘lgan Eron prezidenti kim?", "Ibrohim Raisiy", "Hasan Ruhoniy", "Mas’ud Pazishkiyon", "Mahmud Ahmadinejod", "Ibrohim Raisiy.")
t.B("2024-yil iyulda Eron prezidenti etib kim saylandi?", "Mas’ud Pazishkiyon", "Ibrohim Raisiy", "Hasan Ruhoniy", "Muhammad Hotamiy", "Mas’ud Pazishkiyon.")
t.B("Eron qachon BRIKSga a’zo bo‘ldi?", "2024-yilda", "2015-yilda", "2021-yilda", "2009-yilda", "2024-yilda.")
t.B("2016-yilda maktabni bitirgan qizlarning necha foizi oliy o‘quv yurtiga kirdi?", "65,5%", "2,9%", "30%", "90%", "65,5% (1978-yilda 2,9%).")
t.B("Eronda dunyodagi eng issiq hududlardan biri qaysi?", "Dashti Lut cho‘li", "Qoraqum", "Sahroyi Kabir", "Gobi", "Dashti Lut (2005-yilda 70,7 daraja).")
t.B("Eron mavjud suv zaxirasining necha foizidan qishloq xo‘jaligida foydalanadi?", "90%", "50%", "28%", "75%", "90%.")
t.B("Isroil qachon Eron hududini bombardimon qila boshladi?", "2025-yil 13-iyunda", "2025-yil 22-iyunda", "2024-yil iyulda", "2006-yilda", "2025-yil 13-iyun.")
t.B("1993-yil oktyabrda O‘zbekistonga tashrif buyurgan Eron prezidenti kim?", "Ali Akbar Rafsanjoni", "Muhammad Hotamiy", "Hasan Ruhoniy", "Mahmud Ahmadinejod", "Ali Akbar Rafsanjoni.")
t.B("Davlat hokimiyati ruhoniylar qo‘lida bo‘lgan boshqaruv shakli nima deyiladi?", "teokratiya", "monarxiya", "respublika", "federatsiya", "Teokratiya (yun. theos — xudo).")
t.NAT("2001-yil 11-sentyabrdan so‘ng AQSH Eronni «xalqaro terrorizmning sherigi» deb atadi.", "Eron «Hizbulloh» rahbarlarini mamlakatdan chiqarib yubordi va diniy maslahatchilarini chaqirib oldi", "Eron AQSHga urush e’lon qildi", "Eron NATOga a’zo bo‘ldi", "Eron yadroviy dasturini e’lon qildi", "Tamg‘adan qutulish choralari.")
t.NAT("1979-yilgi inqilobdan so‘ng teokratik rejim Isroilni davlat sifatida tan olmadi.", "eronlik yahudiylarning 70% i mamlakatni tark etdi", "Eron va Isroil ittifoq tuzdi", "yahudiylar soni ko‘paydi", "Isroil Eronga yordam berdi", "70% yahudiylar ketdi.")
t.NAT("2025-yil 22-iyunda AQSH Eronning yadroviy dasturiga kirgan uchta yerosti zavodini portlatdi.", "23-iyunda Eron Qatardagi AQSH harbiy bazasiga havo hujumi uyushtirdi", "Eron taslim bo‘ldi", "Eron AQSH bilan ittifoq tuzdi", "Eron BMTdan chiqdi", "Qatardagi bazaga hujum.")
t.NAT("Suv ta’minotidagi inqiroz va elektr energiyasi taqchilligi iqtisodiyotga ta’sir qildi.", "Eron YIMi 2022-yildagi 554,8 mlrd dollardan 2024-yilda 403 mlrd dollarga tushdi", "YIM ikki barobar oshdi", "inflyatsiya yo‘qoldi", "aholining xarid qobiliyati 28% oshdi", "YIM pasaydi.")
t.TF("Eron aholisining yarmini 30 yoshdan kichiklar tashkil qiladi.", True, "To‘g‘ri.")
t.TF("Inqilobgacha Eron AQSHning asosiy dushmanlaridan biri edi.", False, "Noto‘g‘ri: inqilobgacha Eron AQSH, Isroil va G‘arbning ittifoqchisi edi.")
t.TF4([("Tehron universiteti dunyoning 400 ta eng yaxshi universiteti qatoriga kiradi.", True), ("Pazishkiyon Hotamiy hukumatida sog‘liqni saqlash vaziri bo‘lgan.", True),
       ("2018-yilda yoshlar o‘rtasida ishsizlik 30% ga yetdi.", True), ("Ibrohim Raisiy G‘arb bilan yaqinlashish tarafdori edi.", False)],
      "4-noto‘g‘ri: Raisiy ultrakonservativ bo‘lib, G‘arb bilan munosabatda qat’iy bo‘lish tarafdori edi.")
t.MUL([("Eron Livandagi «Hizbulloh» va G‘azodagi «Hamas»ni qo‘llab-quvvatladi.", True),
       ("Eron O‘zbekiston mustaqilligini 1991-yil noyabrda tan oldi.", True),
       ("AQSHning Eronni izolyatsiya qilish harakatini Fransiya va Germaniya to‘liq qo‘llab-quvvatladi.", False)],
      "III noto‘g‘ri: Fransiya, Germaniya, Buyuk Britaniya buni ma’qullamadi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Islom inqilobi", "Hotamiy prezident bo‘ldi", "Ahmadinejod prezident bo‘ldi", "«Umid» sun’iy yo‘ldoshi uchirildi", "yadroviy kelishuv imzolandi", "AQSH kelishuvdan chiqdi"],
      "1979 → 1997 → 2005 → 2009 → 2015 → 2018.")
t.MATCH("Prezidentlarni ularga xos jihatlar bilan moslashtiring.", ["Muhammad Hotamiy", "Mahmud Ahmadinejod", "Hasan Ruhoniy", "Mas’ud Pazishkiyon"],
        ["demokratik va tolerant jamiyat qurish islohotlari", "liberal islohotlarni to‘xtatgan ultrakonservator", "yadroviy kelishuv imzolangan davr", "Eron BRIKSga a’zo bo‘lgan davr", "Islom inqilobi rahbari"], 'abcd',
        "Hotamiy – islohotlar; Ahmadinejod – ultrakonservator; Ruhoniy – kelishuv; Pazishkiyon – BRIKS.")
t.VENN("Muhammad Hotamiy", "Ibrohim Raisiy",
       [("islohotchilik qarashlari tarafdori", 1), ("G‘arb bilan munosabatlarda ijobiy o‘zgarishlarni e’lon qilgan", 1),
        ("ultrakonservativ qanotga mansub", 2), ("2024-yilda aviahalokatda halok bo‘lgan", 2),
        ("Eron Islom Respublikasi prezidenti", 3)],
       "Ikkalasi Eron prezidentlari.")
t.MAPN('iranafg', ['Semnon', 'Tabriz', 'Isfahon', 'Mashhad'], "2009-yilda «Umid» sun’iy yo‘ldoshi uchirilgan kosmodrom joylashgan shahar xaritada qaysi raqamda?",
       "Semnon.")

# 21-mavzu. Pokiston va Afg'oniston
t = Topic('y11j21', 11121); TOPICS['y11j21'] = t
t.B("1990-yilgi saylovlardan keyin Pokistonda hokimiyatni kim boshqardi?", "Navoz Sharif", "Benazir Bhutto", "Parvez Musharraf", "Imron Xon", "Musulmon ligasi rahbari Navoz Sharif.")
t.B("1993-yilda Navoz Sharif hukumatini iste’foga chiqargan prezident kim?", "G‘ulom Is’hoqxon", "Sardor Faruq Ahmadxon Leg‘oriy", "Asif Ali Zardariy", "Parvez Musharraf", "G‘ulom Is’hoqxon.")
t.B("1996-yilda B. Bhutto hukumatini iste’foga jo‘natgan prezident kim?", "Sardor Faruq Ahmadxon Leg‘oriy", "G‘ulom Is’hoqxon", "Parvez Musharraf", "Navoz Sharif", "Faruq Leg‘oriy.")
t.B("1999-yil kuzidagi harbiy to‘ntarish natijasida hokimiyatga kim keldi?", "general Parvez Musharraf", "Navoz Sharif", "Imron Xon", "Benazir Bhutto", "Parvez Musharraf.")
t.B("2008-yilgi saylovlarda Pokiston prezidenti etib kim saylandi?", "Asif Ali Zardariy", "Navoz Sharif", "Parvez Musharraf", "Shahboz Sharif", "PXP hamraisi Asif Ali Zardariy.")
t.B("Pokiston qachon SHHTga a’zo bo‘ldi?", "2017-yilda", "2016-yilda", "2001-yilda", "2024-yilda", "2017-yilda.")
t.B("Pokistonni SHHTga qabul qilish tartibi haqidagi hujjat qayerda imzolandi?", "2016-yilda Toshkentda", "2017-yilda Astanada", "2001-yilda Shanxayda", "2018-yilda Pekinda", "2016-yil, Toshkent sammiti.")
t.B("2018-yilgi saylovda g‘alaba qozonib, bosh vazir bo‘lgan kim?", "Imron Xon", "Shahboz Sharif", "Navoz Sharif", "Asif Ali Zardariy", "Imron Xon.")
t.B("2024-yilgi saylovdan so‘ng yana bosh vazir bo‘lgan kim?", "Shahboz Sharif", "Imron Xon", "Navoz Sharif", "Benazir Bhutto", "Shahboz Sharif.")
t.B("1992-yil aprelda mujohidlar qaysi shaharga kirib keldi?", "Kobul", "Qandahor", "Hirot", "Mozori Sharif", "Kobul.")
t.B("1996-yilda mujohidlar tomonidan dorga osilgan Afg‘oniston prezidenti kim?", "Muhammad Najibullo", "Hamid Karzay", "Ashraf G‘ani", "mulla Umar", "Muhammad Najibullo.")
t.B("Tolibon harakati qachon mojaroga qo‘shildi?", "1994-yilda", "1992-yilda", "1996-yilda", "2001-yilda", "1994-yilda.")
t.B("Tolibon yetakchisi kim edi?", "mulla Umar", "Usoma bin Lodin", "Hamid Karzay", "Abdulla", "Mulla Umar.")
t.B("Tolibon 1996-yil sentyabrda Kobulni egallab, mamlakatni qanday nomladi?", "Afg‘oniston Islom amirligi", "Afg‘oniston Islom Respublikasi", "Afg‘oniston Demokratik Respublikasi", "Afg‘oniston qirolligi", "«Afg‘oniston Islom amirligi».")
t.B("Mulla Umar buyrug‘i bilan yo‘q qilingan V asrga oid yodgorlik qaysi?", "Buddaning qoyaga o‘yilgan ulkan haykallari", "Kobul qal’asi", "Hirot minorasi", "Balx madrasasi", "Budda haykallari.")
t.B("2002-yil iyundagi Loyya Jirg‘ada prezident vazifasini bajaruvchi etib kim saylandi?", "Hamid Karzay", "Ashraf G‘ani Ahmadzoy", "Abdulla", "Muhammad Najibullo", "Hamid Karzay.")
t.B("Afg‘onistonning yangi konstitutsiyasi qachon qabul qilindi?", "2003-yilda", "2002-yilda", "2004-yilda", "1996-yilda", "2003-yilda.")
t.B("2014-yilgi saylovda Afg‘oniston prezidenti bo‘lgan kim?", "Ashraf G‘ani Ahmadzoy", "Hamid Karzay", "Abdulla", "mulla Umar", "Ashraf G‘ani Ahmadzoy.")
t.B("Tolibon Kobulni qachon qayta egalladi?", "2021-yil 15-avgustda", "2001-yil sentyabrda", "1996-yil sentyabrda", "2014-yilda", "2021-yil 15-avgust.")
t.B("Afg‘on qabilalari tomonidan saylanadigan umumafg‘on oqsoqollar kengashi nima deyiladi?", "Loyya Jirg‘a", "Milliy Assambleya", "Majlis", "Jihod kengashi", "Loyya Jirg‘a.")
t.B("2024-yilda Markaziy Osiyoda birinchi xalqaro savdo markazi qaysi shaharda ochildi?", "Termizda", "Toshkentda", "Kobulda", "Mozori Sharifda", "Termizda.")
t.NAT("Tolibon rejimi Usoma bin Lodinni xalqaro sudga topshirishdan bosh tortdi.", "BMT Xavfsizlik Kengashi Afg‘onistonga qarshi iqtisodiy sanksiyalar e’lon qildi", "BMT tolibonni tan oldi", "AQSH tolibon bilan ittifoq tuzdi", "Bin Lodin Afg‘onistondan chiqarib yuborildi", "Sanksiyalar.")
t.NAT("2001-yil 11-sentyabrdan so‘ng Pokiston AQSH boshchiligidagi terrorizmga qarshi koalitsiyaga qo‘shildi.", "AQSH bilan yaqinlashgan Musharrafga qarshi suiqasdlar uyushtirildi", "Musharraf umrbod prezident bo‘ldi", "Pokiston Afg‘oniston bilan birlashdi", "islomiy guruhlar Musharrafni qo‘llab-quvvatladi", "Suiqasdlar.")
t.NAT("2021-yilda J. Bayden AQSH va NATO qo‘shinlarini Afg‘onistondan olib chiqishni e’lon qildi.", "tolibon hujumga o‘tib, 15-avgustda Kobulni egalladi", "Ashraf G‘ani hokimiyatni mustahkamladi", "tolibon tarqatildi", "Afg‘onistonda NATO bazalari ko‘paydi", "Tolibon hokimiyatga qaytdi.")
t.NAT("Tolibon ayollarning 12 yoshdan so‘ng ta’lim olishini taqiqladi va qat’iy cheklovlar joriy qildi.", "Afg‘onistonda gumanitar inqiroz chuqurlashib, xalqaro tashkilotlar keskin tanqid qildi", "Afg‘oniston xalqaro miqyosda to‘liq tan olindi", "gumanitar inqiroz barham topdi", "ayollar huquqlari kengaydi", "Gumanitar inqiroz.")
t.TF("2003-yilgi Afg‘oniston konstitutsiyasi ikki palatali parlament tuzishni ko‘zda tutdi.", True, "To‘g‘ri.")
t.TF("Imron Xon 2022-yilda bosh vazir sifatida qayta saylandi.", False, "Noto‘g‘ri: 2022-yilda u lavozimidan ozod qilinib, qamoq jazosiga hukm qilindi.")
t.TF4([("Pokiston rivojlanayotgan agrar-industrial mamlakat.", True), ("Afg‘onistonga 2002-yilda 5 milliard dollar xalqaro yordam ajratildi.", True),
       ("Termiz tumanida Afg‘oniston fuqarolarini o‘qitish ta’lim markazi faoliyat yuritmoqda.", True), ("2003–2005-yillarda Pokiston armiyasi Hindiston hududida harbiy operatsiyalar olib bordi.", False)],
      "4-noto‘g‘ri: AQSH yordamida qo‘shni Afg‘oniston hududida operatsiyalar olib bordi.")
t.MUL([("Pokiston eksportiga gazlamalar, charm mahsulotlar, sport buyumlari va gilamlar kiradi.", True),
       ("2013-yilgi saylovdan so‘ng Navoz Sharif bosh vazir lavozimini egalladi.", True),
       ("1996-yilgi parlament saylovlarida Pokiston xalq partiyasi g‘alaba qozondi.", False)],
      "III noto‘g‘ri: PXP qaqshatqich mag‘lubiyatga uchradi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["mujohidlar Kobulga kirdi", "tolibon mojaroga qo‘shildi", "Musharraf hokimiyatga keldi", "Afg‘oniston yangi konstitutsiyasi qabul qilindi", "Zardariy prezident bo‘ldi", "tolibon Kobulni qayta egalladi"],
      "1992 → 1994 → 1999 → 2003 → 2008 → 2021.")
t.MATCH("Siyosatchilarni davlatlari va faoliyati bilan moslashtiring.", ["Benazir Bhutto", "Parvez Musharraf", "Hamid Karzay", "mulla Umar"],
        ["1993-yilda yana Pokiston bosh vaziri bo‘lgan", "1999-yildagi harbiy to‘ntarish rahbari", "2004-yilda rasman Afg‘oniston prezidenti etib saylangan", "tolibon yetakchisi", "SHHT bosh kotibi"], 'abcd',
        "Bhutto – 1993; Musharraf – 1999; Karzay – 2004; mulla Umar – tolibon.")
t.VENN("Pokiston", "Afg‘oniston",
       [("2017-yildan SHHT a’zosi", 1), ("Musulmon ligasi va Pokiston xalq partiyasi", 1),
        ("Loyya Jirg‘a", 2), ("2021-yildan tolibon hukumati", 2),
        ("XXI asr boshida AQSH bilan bog‘liq harbiy jarayonlar", 3)],
       "Ikkalasida ham AQSH bilan bog‘liq harbiy jarayonlar bo‘lgan.")
t.MAPN('iranafg', ['Termiz', 'Kobul', 'Islomobod', 'Lohur'], "2024-yilda Markaziy Osiyoda birinchi xalqaro savdo markazi ochilgan shahar xaritada qaysi raqamda?",
       "Termiz.")
