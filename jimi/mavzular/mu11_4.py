from qlib import Topic
TOPICS = {}
UZ = 'uzb'
CA = 'ca'

# 15-mavzu. Ma’naviy va tarixiy merosning tiklanishi
t = Topic('e11u15', 11315); TOPICS['e11u15'] = t
t.B("1991-yilda qaysi allomaning tavalludining 550 yilligi keng nishonlandi?", "Alisher Navoiy", "Amir Temur", "Mirzo Ulug‘bek", "Ahmad al-Farg‘oniy", "Alisher Navoiy.")
t.B("Navoiy haykali o‘rnatilgan Komsomol ko‘li bog‘i qanday nomlandi?", "Alisher Navoiy nomidagi milliy bog‘", "Mustaqillik bog‘i", "Do‘stlik bog‘i", "Amir Temur xiyoboni", "Alisher Navoiy nomidagi milliy bog‘.")
t.B("1994-yil hukumat qarori bilan qanday yil deb e’lon qilindi?", "Ulug‘bek yili", "Amir Temur yili", "Navoiy yili", "Imom Buxoriy yili", "Ulug‘bek yili (600 yilligi).")
t.B("Toshkentda Amir Temur haykali qachon ochildi?", "1993-yilda", "1996-yilda", "1991-yilda", "1999-yilda", "1993-yilda; Samarqand va Shahrisabzda – 1996-yilda.")
t.B("1996-yil qanday yil deb e’lon qilindi?", "«Amir Temur yili»", "«Ulug‘bek yili»", "«Navoiy yili»", "«Ajdodlar yili»", "Amir Temur tavalludining 660 yilligi.")
t.B("1998-yil oktabrda Farg‘onada qaysi allomaning 1200 yilligi nishonlandi?", "Ahmad al-Farg‘oniy", "Burhoniddin al-Marg‘inoniy", "Imom Buxoriy", "Abu Rayhon Beruniy", "Ahmad al-Farg‘oniy.")
t.B("Sharof Rashidov tavalludining 100 yilligi munosabati bilan tantanali tadbirlar qayerda bo‘lib o‘tdi?", "Jizzaxda", "Toshkentda", "Samarqandda", "Qarshida", "Jizzax, 2017-yil 6-noyabr.")
t.B("Islom Karimov haykallari qaysi shaharlarga o‘rnatildi?", "Toshkent, Samarqand va Qarshi", "Buxoro, Xiva va Nukus", "Andijon, Namangan, Farg‘ona", "Termiz, Jizzax, Guliston", "Toshkent, Samarqand, Qarshi.")
t.B("«Xotira va qadrlash kuni» qaysi sana?", "9-may", "31-avgust", "2-sentabr", "21-mart", "1999-yildan 9-may.")
t.B("«Qatag‘on qurbonlarini yod etish kuni» qaysi sana?", "31-avgust", "9-may", "2-sentabr", "1-sentabr", "2001-yildan 31-avgust.")
t.B("1991-yildan Prezident farmoniga ko‘ra Navro‘z qaysi kuni nishonlanadigan bo‘ldi?", "21-mart", "1-yanvar", "8-mart", "22-dekabr", "21-mart.")
t.B("«Musulmonlarning Saudiya Arabistoniga haj qilishi to‘g‘risida»gi farmon qachon e’lon qilindi?", "1990-yil 2-iyunda", "1992-yil 27-martda", "1991-yil 1-sentabrda", "2017-yilda", "1990-yil 2-iyun.")
t.B("Qur’oni Karim ilk bor 1992-yilda kim tomonidan o‘zbek tiliga tarjima qilindi?", "Alouddin Mansur", "Abdulaziz Mansur", "Imom Termiziy", "Muhammad Yusuf", "Alouddin Mansur.")
t.B("O‘zbek palovi qachon YUNESKOning nomoddiy madaniy meros ro‘yxatiga kiritildi?", "2016-yilda", "2008-yilda", "2009-yilda", "2014-yilda", "2016-yilda.")
t.B("2017-yildan o‘zbekistonliklar uchun haj kvotasi qanchaga ko‘paytirildi?", "5200 dan 7200 nafarga", "3–4 kishidan 5000 ga", "1000 dan 2000 ga", "7200 dan 10000 ga", "5200 → 7200.")
t.B("1997-yilda qaysi shaharlarning 2500 yillik yubileyi nishonlandi?", "Xiva va Buxoro", "Samarqand va Toshkent", "Termiz va Shahrisabz", "Qarshi va Marg‘ilon", "Xiva va Buxoro.")
t.NAT("Islom Karimov respublika rahbarligiga keldi.", "Sharof Rashidov shaxsiga tuhmat va ta’qiblar to‘xtab, uning pok nomi oqlandi", "Rashidov nomi taqiqlandi", "Jizzax viloyati tugatildi", "Rashidov haykali olib tashlandi", "Rashidov oqlandi.")
t.NAT("1992-yil 27-martdagi farmon qabul qilindi.", "Qurbon va Ramazon hayitlari dam olish kunlari deb e’lon qilindi", "Navro‘z bekor qilindi", "haj taqiqlandi", "masjidlar yopildi", "Hayitlar dam olish kuni.")
t.TF("1996-yilda Samarqand va Shahrisabz shaharlari «Amir Temur» ordeni bilan mukofotlandi.", True, "To‘g‘ri.")
t.TF("Sovet davrida har yili 5000 dan ortiq fuqaro haj safarini ado etgan.", False, "Noto‘g‘ri: sovet davrida 3–4 kishigina hajga borgan.")
t.TF4([("2002-yilda Termiz shahrining 2500 yillik yubileyi nishonlandi.", True),
       ("2007-yilda Samarqand shahrining 2750 yillik yubileyi o‘tkazildi.", True),
       ("2009-yilda Toshkent shahrining 2200 yilligi nishonlandi.", True),
       ("2003-yilda Nukus shahrining 2700 yilligi nishonlandi.", False)],
      "4 – noto‘g‘ri: 2003-yilda Nukusning 70 yilligi nishonlandi.")
t.MUL([("2016-yilda Jizzax tumaniga Sharof Rashidov nomi berildi.", True),
       ("2003-yilda Abduxoliq G‘ijduvoniy tavalludining 900 yilligi nishonlandi.", True),
       ("«Islom nuri» va «Hidoyat» nashrlari sovet davrida chiqqan.", False)],
      "III noto‘g‘ri: ular mustaqillik sharofati bilan dunyoga keldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["haj to‘g‘risidagi farmon", "Navoiy tavalludining 550 yilligi", "Toshkentda Amir Temur haykali ochildi", "Ulug‘bek yili", "Amir Temur yili", "Ahmad al-Farg‘oniyning 1200 yilligi"],
      "1990 → 1991 → 1993 → 1994 → 1996 → 1998.")
t.VENN("Qadrlash kuni", "Qatag‘on xotirasi kuni",
       [("9-may", 1), ("1999-yildan nishonlanadi", 1),
        ("31-avgust", 2), ("2001-yildan nishonlanadi", 2),
        ("O‘zbekistondagi rasmiy xotira kunlaridan biri", 3)],
       "9-may – 1999; 31-avgust – 2001; ikkalasi rasmiy xotira kuni.")
t.MAPN(UZ, ['Toshkent', 'Samarqand', 'Shahrisabz', 'Jizzax'],
       "1996-yilda Amir Temur haykali ochilib, «Amir Temur» ordeni bilan mukofotlangan, Amir Temur tug‘ilgan shahar xaritada qaysi raqamda?",
       "3 – Shahrisabz.", ask_idx=2)

# 16-mavzu. O‘zbekistonda madaniyat va san’at
t = Topic('e11u16', 11316); TOPICS['e11u16'] = t
t.B("Rekonstruksiya qilingan Alisher Navoiy nomidagi katta teatr qachon ochildi?", "2015-yil oktabrda", "2001-yilda", "1993-yilda", "2009-yilda", "2015-yil oktabr.")
t.B("«Turkiston» saroyi qachon ish boshladi?", "1993-yil sentabrda", "2009-yilda", "2011-yilda", "1991-yilda", "1993-yil sentabr.")
t.B("2001-yilda qaysi teatrga «Milliy teatr» maqomi berildi?", "O‘zbek davlat akademik drama teatriga", "Alisher Navoiy nomidagi katta teatrga", "Ilhom teatriga", "Yoshlar teatriga", "O‘zbek davlat akademik drama teatri.")
t.B("1998-yilgi farmonga muvofiq qanday birlashma tashkil etildi va 2017-yilda tugatildi?", "«O‘zbekteatr»", "«O‘zbeknavo»", "«O‘zbekraqs»", "«O‘zbekkino»", "«O‘zbekteatr».")
t.B("«Teatr: Sharq va G‘arb» xalqaro festivali qachon o‘tkazildi?", "1993-yil 23–30-oktabrda", "1997-yilda", "2015-yilda", "1991-yilda", "1993-yil oktabr, Toshkent.")
t.B("«O‘zbeknavo» gastrol-konsert birlashmasi qachon tashkil etildi?", "1996-yilda", "1997-yilda", "2001-yilda", "1992-yilda", "1996-yilda.")
t.B("1997-yilda kimning nomidagi «O‘zbekraqs» milliy raqs birlashmasi tuzildi?", "Mukarrama Turg‘unboyeva", "Tamaraxonim", "Yulduz Usmonova", "Halima Nosirova", "Mukarrama Turg‘unboyeva.")
t.B("«O‘zbekiston – Vatanim manim» qo‘shiq bayrami kuni qachon?", "har yili avgust oyining uchinchi yakshanbasi", "1-sentabr", "21-mart", "31-avgust", "Avgustning uchinchi yakshanbasi.")
t.B("«Sharq taronalari» xalqaro musiqa festivali qaysi shaharda o‘tkaziladi?", "Samarqandda", "Toshkentda", "Buxoroda", "Shahrisabzda", "Samarqand, har ikki yilda.")
t.B("Shashmaqom qachon YUNESKO nomoddiy madaniy meros ro‘yxatiga kiritildi?", "2008-yilda", "2009-yilda", "2014-yilda", "2016-yilda", "2008-yilda; Boysun madaniy muhiti ham.")
t.B("Askiya qachon YUNESKO nomoddiy madaniy meros ro‘yxatiga kiritildi?", "2014-yilda", "2008-yilda", "2009-yilda", "2016-yilda", "2014-yilda.")
t.B("2018-yildan qaysi shaharda Xalqaro maqom san’ati festivali o‘tkazish belgilandi?", "Shahrisabzda", "Samarqandda", "Buxoroda", "Xivada", "Shahrisabz.")
t.B("O‘zbekistonda birinchi bor Badiiy akademiya qachon tashkil etildi?", "1997-yilda", "2002-yilda", "2004-yilda", "1991-yilda", "1997-yilda.")
t.B("«O‘zbekkino» milliy agentligi qachon tashkil etildi?", "2004-yilda", "1997-yilda", "1991-yilda", "2010-yilda", "2004-yilda.")
t.B("1991–1994-yillarda 73 ta muzey bo‘lgan bo‘lsa, 2017-yilda qancha muzey faoliyat yuritmoqda?", "450 ga yaqin", "100 ga yaqin", "1000 ga yaqin", "200 ga yaqin", "450 ga yaqin.")
t.NAT("Vazirlar Mahkamasining 1997-yildagi qarori bilan Samarqandda xalqaro festival o‘tkazila boshlandi.", "«Sharq taronalari» festivalining 2015-yildagi X marosimida 66 mamlakat qatnashdi", "festival bekor qilindi", "festival faqat milliy bo‘lib qoldi", "festival Toshkentga ko‘chirildi", "X festivalda 66 mamlakat.")
t.NAT("1997-yilgi farmon bilan xalq hunarmandchiligini qo‘llab-quvvatlash choralari belgilandi.", "«O‘zbekiston Respublikasi xalq ustasi» unvoni ta’sis etilib, hunarmandlar daromad solig‘idan ozod etildi", "hunarmandchilik taqiqlandi", "hunarmandlarga soliq oshirildi", "«Hunarmand» uyushmasi tugatildi", "Xalq ustasi unvoni va soliq imtiyozi.")
t.TF("2002-yilda Toshkent davlat konservatoriyasi O‘zbekiston davlat konservatoriyasiga aylantirildi.", True, "To‘g‘ri.")
t.TF("«To‘maris», «Bulbul», «Kulol» – mustaqillik yillarida ishlangan to‘la metrajli badiiy filmlar.", False, "Noto‘g‘ri: ular multfilmlar.")
t.TF4([("1998-yilda «O‘zbekmuzey» Respublika jamg‘armasi tuzildi.", True),
       ("«Moziydan sado» jurnali 1999-yildan uch tilda nashr etilmoqda.", True),
       ("2010-yilda Yozuvchilar uyushmasi huzurida «Ijod» fondi tashkil etildi.", True),
       ("Muzeylar haftaligi har yili 2–8 may kunlari o‘tkaziladi.", False)],
      "4 – noto‘g‘ri: 2–8 sentabr kunlari.")
t.MUL([("2009–2014-yillarda 278 ta musiqa va san’at maktabi foydalanishga topshirildi.", True),
       ("1998-yilda mamlakatda birinchi marta simfonik musiqa festivali o‘tkazildi.", True),
       ("Toshkentdagi Temuriylar tarixi muzeyi 2002-yilda ochilgan.", False)],
      "III noto‘g‘ri: Temuriylar tarixi muzeyi 1996-yilda; 2002-yilda Qatag‘on qurbonlari xotirasi muzeyi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["«Turkiston» saroyi ish boshladi", "«O‘zbeknavo» tashkil etildi", "Badiiy akademiya tashkil etildi", "«O‘zbekkino» agentligi tashkil etildi", "Shashmaqom YUNESKO ro‘yxatiga kiritildi", "Navoiy teatri rekonstruksiyadan so‘ng ochildi"],
      "1993 → 1996 → 1997 → 2004 → 2008 → 2015.")
t.VENN("Shashmaqom", "Askiya",
       [("2008-yilda YUNESKO ro‘yxatiga kiritilgan", 1), ("2017-yilda uning milliy markazi tashkil etilgan", 1),
        ("2014-yilda YUNESKO ro‘yxatiga kiritilgan", 2), ("1992-yilda Qo‘qonda ko‘rik-tanlovi o‘tkazilgan", 2),
        ("insoniyatning nomoddiy madaniy merosi", 3)],
       "Shashmaqom – 2008, markaz; askiya – 2014, Qo‘qon; ikkalasi nomoddiy meros.")
t.MAPN(UZ, ['Toshkent', 'Samarqand', 'Termiz', 'Urganch'],
       "«Sharq taronalari» xalqaro musiqa festivali o‘tkaziladigan shahar xaritada qaysi raqamda?",
       "2 – Samarqand.", ask_idx=1)

# 17-mavzu. Tashqi siyosiy faoliyatning shakllanishi va ustuvor yo‘nalishlari
t = Topic('e11u17', 11317); TOPICS['e11u17'] = t
t.B("Istiqlol yillarida O‘zbekiston nechta davlat bilan rasmiy diplomatik munosabatlar o‘rnatgan?", "133 ta", "45 ta", "193 ta", "50 ta", "133 davlat.")
t.B("Toshkentda nechta xorijiy davlatning elchixonasi faoliyat olib bormoqda?", "45 ta", "133 ta", "11 ta", "9 ta", "45 ta.")
t.B("«O‘zbekiston Respublikasi tashqi siyosiy faoliyatining asosiy prinsiplari to‘g‘risida»gi qonun qachon qabul qilindi?", "1996-yilda", "1992-yilda", "1994-yilda", "2012-yilda", "1996-yilda.")
t.B("O‘zbekiston Respublikasining «Tashqi siyosiy faoliyati konsepsiyasi» qachon e’lon qilindi?", "2012-yil sentabrda", "1996-yilda", "2017-yilda", "1992-yil mayda", "2012-yil sentabr.")
t.B("Konstitutsiyaning qaysi moddasida O‘zbekiston xalqaro munosabatlarning to‘la huquqli subyekti ekanligi aytilgan?", "17-moddasida", "8-moddasida", "31-moddasida", "93-moddasida", "17-modda.")
t.B("Konsepsiyaga ko‘ra O‘zbekiston qaysi harakatlardan o‘zini tiyadi?", "harbiy-siyosiy bloklarda ishtirok etishdan", "BMTga a’zolikdan", "savdo aloqalaridan", "madaniy hamkorlikdan", "Harbiy-siyosiy bloklarda ishtirok etmaslik.")
t.B("Konsepsiyaga ko‘ra Markaziy Osiyo muammolari kim tomonidan yechilishi kerak?", "tashqi kuchlar aralashuvisiz, mintaqa davlatlarining o‘zlari tomonidan", "BMT tomonidan", "yirik davlatlar tomonidan", "NATO tomonidan", "Mintaqa davlatlarining o‘zlari.")
t.B("Konsepsiyaga ko‘ra O‘zbekiston o‘z hududida nimaga yo‘l qo‘ymaydi?", "xorijiy davlatlarning harbiy bazalari joylashtirilishiga", "xorijiy investitsiyalarga", "xorijiy turistlarga", "xorijiy elchixonalarga", "Xorijiy harbiy bazalarga.")
t.B("O‘zbekiston yerostida qaysi elementlar mavjud?", "Mendeleyev davriy tizimining barcha elementlari", "faqat neft va gaz", "faqat oltin", "faqat rangli metallar", "Davriy tizimning barcha elementlari.")
t.B("O‘zbekistondan dengizlarga olib chiquvchi eng qisqa temir yo‘l qancha?", "qariyb 3 ming km", "qariyb 300 km", "qariyb 10 ming km", "qariyb 1 ming km", "Qariyb 3 ming km.")
t.B("Qadimda Sharq va G‘arb o‘rtasidagi qaysi savdo yo‘li O‘zbekiston hududidan o‘tgan?", "Buyuk Ipak yo‘li", "Ziravorlar yo‘li", "Qahrabo yo‘li", "Choy yo‘li", "Buyuk Ipak yo‘li.")
t.B("O‘zbekiston qaysi qo‘shni davlatlar o‘rtasida bog‘lovchi halqa vazifasini o‘tamoqda?", "Qozog‘iston, Qirg‘iziston, Tojikiston, Turkmaniston va Afg‘oniston", "Rossiya va Xitoy", "Eron va Turkiya", "Hindiston va Pokiston", "Besh qo‘shni davlat.")
t.B("Tashqi ishlar vazirligi faoliyatini tashkil etish to‘g‘risidagi Vazirlar Mahkamasi qarori qachon qabul qilindi?", "1992-yil mayda", "1994-yil martda", "1996-yilda", "2012-yilda", "1992-yil may.")
t.NAT("O‘zbekiston Fors ko‘rfazi, Kaspiy va Tarim havzalarining neft-gazga boy konlari yarim halqasi markazida joylashgan.", "bu hududda ko‘plab davlatlarning bir-biriga mos kelmaydigan manfaatlari to‘qnashmoqda", "mintaqa e’tibordan chetda qoldi", "neft-gaz zaxiralari tugadi", "O‘zbekiston dengizga chiqdi", "Manfaatlar to‘qnashuvi.")
t.NAT("Markaziy Osiyo geosiyosiy joylashuvi va mineral resurslari tufayli yirik davlatlar e’tibor obyektiga aylandi.", "Konsepsiyada mintaqa muammolarini tashqi kuchlarsiz hal etish zarurligi ta’kidlandi", "O‘zbekiston harbiy blokka kirdi", "chegaralar yopildi", "O‘zbekiston xorijiy bazalarga ruxsat berdi", "Tashqi kuchlarsiz hal etish.")
t.TF("Konsepsiyaga ko‘ra O‘zbekiston Qurolli Kuchlari xorijdagi tinchlikparvarlik operatsiyalarida ishtirok etmaydi.", True, "To‘g‘ri.")
t.TF("O‘zbekiston dengiz portlariga eng yaqin joylashgan Markaziy Osiyo davlatidir.", False, "Noto‘g‘ri: dengiz portlaridan eng uzoqda joylashgan mamlakat.")
t.TF4([("Tashqi siyosat tamoyillaridan biri – boshqa davlatlarning ichki ishlariga aralashmaslik.", True),
       ("Tamoyillardan biri – bir davlat bilan yaqinlashish hisobiga boshqasidan uzoqlashmaslik.", True),
       ("Toshkentda 11 ta xalqaro tashkilot vakolatxonasi faoliyat olib bormoqda.", True),
       ("Tashqi siyosatda milliy qonunlar xalqaro huquq normalaridan ustun qo‘yiladi.", False)],
      "4 – noto‘g‘ri: xalqaro huquqning umume’tirof etilgan normalari ustuvor.")
t.MUL([("O‘zbekiston Markaziy Osiyoning transport, energetika va suv tizimi markazida joylashgan.", True),
       ("O‘zbekiston Afg‘oniston bilan chegaradosh.", True),
       ("O‘zbekiston tajovuzkor harbiy bloklarga a’zo bo‘lishni tashqi siyosat tamoyili qilib belgilagan.", False)],
      "III noto‘g‘ri: tajovuzkor harbiy bloklarga kirmaslik tamoyili belgilangan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Tashqi ishlar vazirligi faoliyatini tashkil etish to‘g‘risidagi qaror", "vazirlik faoliyatini takomillashtirish to‘g‘risidagi qaror", "tashqi siyosiy faoliyat prinsiplari to‘g‘risidagi qonun", "Tashqi siyosiy faoliyat konsepsiyasi e’lon qilindi"],
      "1992 → 1994 → 1996 → 2012.")
t.VENN("Qulay omillar", "Noqulay omillar",
       [("Buyuk Ipak yo‘li hududidan o‘tgan", 1), ("ulkan mineral-xomashyo zaxiralari", 1),
        ("dengizga bevosita chiqa olmaydi", 2), ("ichki mojarolar tugamagan Afg‘oniston bilan chegaradosh", 2),
        ("Markaziy Osiyoning markazida joylashuvi bilan bog‘liq", 3)],
       "I – qulayliklar; II – noqulayliklar; III – markaziy joylashuv.")
t.MAPN(CA, ['Toshkent', 'Olmaota', 'Dushanbe', 'Ashxobod'],
       "Markaziy Osiyoning markazida joylashgan O‘zbekistonning poytaxti xaritada qaysi raqamda?",
       "1 – Toshkent.", ask_idx=0)

# 18-mavzu. Markaziy Osiyo mamlakatlari bilan hamkorlik
t = Topic('e11u18', 11318); TOPICS['e11u18'] = t
t.B("Markaziy Osiyo Hamdo‘stligiga qachon va qayerda asos solindi?", "1993-yil yanvarda Toshkentda", "1991-yil dekabrda Ashxobodda", "1994-yilda Nukusda", "2017-yilda Samarqandda", "1993-yil yanvar, Toshkent.")
t.B("1994-yilda Orol dengizi muammosiga bag‘ishlangan Markaziy Osiyo rahbarlari uchrashuvi qayerda bo‘ldi?", "Nukusda", "Qizil O‘rdada", "Toshhovuzda", "Toshkentda", "Nukus.")
t.B("2017-yilda Samarqandda BMT homiyligidagi anjumanda nechta xorijiy ishtirokchi qatnashdi?", "500 nafar", "50 nafar", "5000 nafar", "100 nafar", "500 nafar.")
t.B("O‘zbekiston va Qozog‘iston o‘rtasidagi do‘stlik va hamkorlik shartnomasi qayerda imzolandi?", "1992-yil iyunda Turkiston shahrida", "1994-yilda Toshkentda", "1998-yilda Ostonada", "2001-yilda Olmaotada", "Turkiston, 1992-yil iyun.")
t.B("O‘zbekiston va Qozog‘iston o‘rtasida abadiy do‘stlik shartnomasi qachon imzolandi?", "1998-yil oktabrda", "1992-yil iyunda", "2001-yilda", "2013-yilda", "1998-yil oktabr.")
t.B("O‘zbekiston–Qozog‘iston chegarasining uzunligi qancha?", "2440 km", "1440 km", "3440 km", "940 km", "2440 km.")
t.B("O‘zbekiston va Qozog‘iston o‘rtasida strategik sheriklik to‘g‘risidagi shartnoma qachon imzolandi?", "2013-yilda", "2001-yilda", "1998-yilda", "2017-yilda", "2013-yilda.")
t.B("Qozog‘istonda qancha o‘zbek istiqomat qiladi?", "550 mingga yaqin", "1 millionga yaqin", "170 mingga yaqin", "100 mingga yaqin", "550 mingga yaqin; O‘zbekistonda 1 millionga yaqin qozoq.")
t.B("O‘zbekiston va Qirg‘iziston o‘rtasidagi do‘stlik shartnomasi qachon imzolandi?", "1992-yilda Toshkentda", "1993-yilda O‘shda", "2017-yilda Bishkekda", "1994-yilda Bishkekda", "1992-yil, Askar Akayev tashrifi.")
t.B("2010-yildagi voqealar sharoitida O‘zbekiston qancha qochqinni qabul qildi?", "100 mingdan ortiq", "10 mingdan ortiq", "1 milliondan ortiq", "5 mingdan ortiq", "100 mingdan ortiq.")
t.B("2017-yil sentabrda imzolangan O‘zbekiston–Qirg‘iziston chegara bitimi chegaraning qancha qismini qamrab oldi?", "85 foizini", "96 foizini", "50 foizini", "100 foizini", "85 foizini.")
t.B("2017-yil aprelda Dushanbe va Toshkent o‘rtasidagi aviaqatnov necha yillik tanaffusdan so‘ng tiklandi?", "25 yillik", "7 yillik", "10 yillik", "5 yillik", "25 yillik tanaffus.")
t.B("Shavkat Mirziyoyevning Prezident sifatidagi ilk rasmiy xorijiy tashrifi qaysi davlatga bo‘ldi?", "Turkmanistonga", "Qozog‘istonga", "Rossiyaga", "Tojikistonga", "2017-yil 6–7-mart, Turkmaniston.")
t.B("O‘zbekistonda turkman millatiga mansub qancha aholi yashaydi?", "qariyb 170 ming", "qariyb 550 ming", "qariyb 1 million", "qariyb 17 ming", "170 ming; 70 maktabda turkman tili.")
t.B("1996-yil yanvarda Karimov va Niyozov muzokaralari qaysi shaharda bo‘ldi?", "Chorjo‘yda", "Ashxobodda", "Toshhovuzda", "Turkmanboshida", "Chorjo‘y.")
t.NAT("1997-yilda Moskvada Tojikiston hokimiyati va muxolifat o‘rtasida milliy murosa shartnomasi tuzildi.", "Tojikistonning qo‘shni mamlakatlar bilan aloqalari yana tiklandi", "Tojikiston MDHdan chiqdi", "chegaralar yopildi", "urush yana boshlandi", "Aloqalar tiklandi.")
t.NAT("2017-yil sentabrda O‘zbekiston va Qirg‘iziston chegara bitimini imzoladi.", "7 yil davomida yopiq bo‘lgan chegara postlari ochildi", "chegaralar butunlay yopildi", "Qirg‘iziston O‘zbekistonga qo‘shildi", "aviaqatnov to‘xtadi", "Chegara postlari ochildi.")
t.TF("2001-yilda O‘zbekiston–Qozog‘iston chegarasining 96 foizi belgilab olindi.", True, "To‘g‘ri.")
t.TF("Shavkat Mirziyoyev 2017-yil may oyida Imomali Rahmon bilan ilk bor Dushanbeda uchrashdi.", False, "Noto‘g‘ri: ilk uchrashuv Ar-Riyodda, AQSH va arab-musulmon davlatlari sammiti doirasida bo‘ldi.")
t.TF4([("2018-yil Qozog‘istonda O‘zbekiston yili, 2019-yil O‘zbekistonda Qozog‘iston yili o‘tkazilishi belgilandi.", True),
       ("Shavkat Mirziyoyev Nursulton Nazarboyevni «El-yurt hurmati» ordeni bilan taqdirladi.", True),
       ("2017-yil aprelda Dushanbeda O‘zbekiston mahsulotlarining keng ko‘lamli ko‘rgazmasi bo‘ldi.", True),
       ("Respublika turkman madaniyat markazi 1991-yilda tashkil etilgan.", False)],
      "4 – noto‘g‘ri: 2001-yilda tashkil etilgan.")
t.MUL([("1991–2016-yillarda O‘zbekiston va Turkmaniston rahbarlarining 11 marta oliy darajadagi tashriflari bo‘ldi.", True),
       ("1993-yilda O‘shda 1994–2000-yillarga mo‘ljallangan iqtisodiy integratsiya to‘g‘risida Bayonot imzolandi.", True),
       ("1999-yilda Orolni qutqarish xalqaro jamg‘armasi majlisi Toshkentda bo‘ldi.", False)],
      "III noto‘g‘ri: majlis Turkmaniston Prezidenti saroyida bo‘lib o‘tdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Turkiston shahrida do‘stlik shartnomasi imzolandi", "Markaziy Osiyo Hamdo‘stligiga asos solindi", "O‘zbekiston–Qozog‘iston abadiy do‘stlik shartnomasi", "chegaraning 96 foizi belgilangan shartnoma", "strategik sheriklik to‘g‘risidagi shartnoma", "Mirziyoyevning Turkmanistonga ilk tashrifi"],
      "1992 → 1993 → 1998 → 2001 → 2013 → 2017.")
t.VENN("Qozog‘iston", "Qirg‘iziston",
       [("chegara uzunligi 2440 km", 1), ("2013-yilda strategik sheriklik shartnomasi", 1),
        ("2017-yilda chegaraning 85 foizi bo‘yicha bitim", 2), ("2010-yilda 100 mingdan ortiq qochqin qabul qilingan", 2),
        ("1992-yilda do‘stlik shartnomasi imzolangan", 3)],
       "Qozog‘iston – 2440 km, 2013; Qirg‘iziston – 85%, qochqinlar; ikkalasi bilan 1992-yilda shartnoma.")
t.MAPN(CA, ['Toshkent', 'Bishkek', 'Dushanbe', 'Ashxobod'],
       "2017-yil sentabrda Shavkat Mirziyoyev tashrif buyurib, chegara bitimi imzolangan shahar xaritada qaysi raqamda?",
       "2 – Bishkek.", ask_idx=1)
