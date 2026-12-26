from qlib import Topic
TOPICS = {}

# 22-mavzu. 1991–2017-yillarda Pokiston va Afg‘oniston
t = Topic('e11j22', 11222); TOPICS['e11j22'] = t
t.B("1990-yilgi saylovlarda g‘olib chiqqan Musulmon ligasi partiyasining rahbari kim?", "Navoz Sharif", "Benazir Bhutto", "Parvez Musharraf", "Asif Ali Zardariy", "Navoz Sharif.")
t.B("1993-yilda Navoz Sharif hukumatini korrupsiyada ayblab iste’foga chiqargan prezident kim?", "G‘ulom Is’hoqxon", "Sardor Faruq Ahmadxon Leg‘oriy", "Parvez Musharraf", "Asif Ali Zardariy", "G‘ulom Is’hoqxon.")
t.B("1996-yilda Milliy Assambleyani tarqatib yuborib, Bhutto hukumatini yana iste’foga jo‘natgan prezident kim?", "Sardor Faruq Ahmadxon Leg‘oriy", "G‘ulom Is’hoqxon", "Navoz Sharif", "Parvez Musharraf", "Faruq Leg‘oriy.")
t.B("1999-yil kuzda Pokistonda harbiy to‘ntarish natijasida hokimiyatga kim keldi?", "general Parvez Musharraf", "Navoz Sharif", "Imron Xon", "Benazir Bhutto", "Parvez Musharraf.")
t.B("2008-yilgi saylovlarda Pokiston prezidenti etib kim saylandi?", "Asif Ali Zardariy", "Navoz Sharif", "Parvez Musharraf", "Shahboz Sharif", "PXP hamraisi Asif Ali Zardariy.")
t.B("Pokiston qachon SHHTga a’zo bo‘ldi?", "2017-yilda", "2001-yilda", "2016-yilda", "2009-yilda", "2017-yilda; qabul hujjati 2016-yilda Toshkentda imzolangan.")
t.B("1992-yil aprelda Kobulga mujohidlar kirib kelganda qochishga ulgurmagan Afg‘oniston prezidenti kim?", "Muhammad Najibullo", "Hamid Karzay", "Ashraf G‘ani", "mulla Umar", "Muhammad Najibullo.")
t.B("Mujohidlar g‘alabasidan so‘ng Afg‘onistonda hokimiyatni qaysi guruh qo‘lga oldi?", "«Jihod kengashi»", "tolibon", "«Al-Qoida»", "Loyya Jirg‘a", "«Jihod kengashi».")
t.B("1994-yilda mojaroga qo‘shilgan yangi siyosiy kuch qaysi?", "tolibon harakati", "«Hizbulloh»", "«Hamas»", "«ISHID»", "Tolibon harakati.")
t.B("Tolibon 1996-yil sentyabrda Kobulni egallab, mamlakatni qanday deb e’lon qildi?", "«Afg‘oniston Islom amirligi»", "«Afg‘oniston Islom Respublikasi»", "«Afg‘oniston Demokratik Respublikasi»", "«Afg‘oniston qirolligi»", "«Afg‘oniston Islom amirligi».")
t.B("Tolibon rejimi bilan hamkorlik qilgan xalqaro terrorchi kim?", "Usoma bin Lodin", "Abu Bakr al-Bag‘dodiy", "Abu Muhammad al-Jo‘loniy", "mulla Umar", "Usoma bin Lodin.")
t.B("2002-yil iyundagi Umumafg‘on Loyya Jirg‘asida prezident vazifasini bajaruvchi etib kim saylandi?", "Hamid Karzay", "Ashraf G‘ani", "Muhammad Najibullo", "Abdulla", "Hamid Karzay.")
t.B("Afg‘onistonning yangi konstitutsiyasi qachon qabul qilindi?", "2003-yilda", "2001-yilda", "2004-yilda", "1996-yilda", "2003-yilda.")
t.B("2014-yilgi prezidentlik saylovining ikkinchi turida Afg‘oniston prezidenti kim bo‘ldi?", "Ashraf G‘ani Ahmadzoy", "Hamid Karzay", "Abdulla", "Muhammad Najibullo", "Ashraf G‘ani; Abdulla – hukumat raisi.")
t.B("Afg‘on qabilalari tomonidan saylanadigan umumafg‘on oqsoqollar kengashi qanday ataladi?", "Loyya Jirg‘a", "Majlis", "Qurultoy", "Jihod kengashi", "Loyya Jirg‘a.")
t.NAT("2001-yil 11-sentyabrdagi terroristik aktlardan so‘ng AQSH javobgarlikni «Al-Qoida»ga yukladi.", "terrorchilar bazalari bombardimon qilinib, tolibon hukumati ag‘darildi", "AQSH tolibonni tan oldi", "Bin Lodin xalqaro sudga topshirildi", "Afg‘oniston NATOga a’zo bo‘ldi", "Tolibon hukumati ag‘darildi.")
t.NAT("Tolibon rejimi Bin Lodinni xalqaro sudga topshirishdan bosh tortdi.", "BMT Xavfsizlik Kengashi Afg‘onistonga qarshi iqtisodiy sanksiyalar e’lon qildi", "BMT tolibonni tan oldi", "AQSH Afg‘onistonga yordam ajratdi", "Pokiston Afg‘onistonga qo‘shildi", "Sanksiyalar e’lon qilindi.")
t.NAT("Pokiston terrorizmga qarshi AQSH boshchiligidagi koalitsiyaga qo‘shildi.", "AQSH bilan yaqinlashgan Musharrafga qarshi suiqasdlar uyushtirildi", "Musharraf umrbod prezident bo‘ldi", "Pokiston SHHTdan chiqdi", "islomiy guruhlar Musharrafni qo‘llab-quvvatladi", "Suiqasdlar uyushtirildi.")
t.TF("Mulla Umar buyrug‘i bilan V asrga oid Buddaning qoyaga o‘yib ishlangan ulkan haykallari yo‘q qilindi.", True, "To‘g‘ri.")
t.TF("2003-yilgi Afg‘oniston konstitutsiyasi parlamentar boshqaruvni o‘rnatdi va siyosiy partiyalarni taqiqladi.", False, "Noto‘g‘ri: prezidentlik boshqaruvi, ikki palatali parlament; partiyalar tuzishga yo‘l ochildi.")
t.TF4([("Pokiston rivojlanayotgan agrar-industrial mamlakat.", True),
       ("2003–2005-yillarda Pokiston armiyasi AQSH yordamida Afg‘oniston hududida operatsiyalar o‘tkazdi.", True),
       ("Afg‘onistonga 2002-yilda 5 milliard dollar xalqaro yordam ajratildi.", True),
       ("Hamid Karzay 2004-yilgi saylovda yutqazdi.", False)],
      "4 – noto‘g‘ri: Karzay 2004-yilda rasman prezident etib saylandi.")
t.MUL([("Pokiston eksportiga gazlamalar, charm mahsulotlar, sport buyumlari va gilamlar kiradi.", True),
       ("2013-yilgi parlament saylovlaridan so‘ng Navoz Sharif bosh vazir lavozimini egalladi.", True),
       ("Mujohidlar o‘rtasida kelishmovchilik bo‘lmay, mamlakatda tinchlik o‘rnatildi.", False)],
      "III noto‘g‘ri: kelishmovchilik yangi urushga olib keldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["mujohidlar Kobulga kirdi", "tolibon harakati mojaroga qo‘shildi", "tolibon Kobulni egalladi", "Pokistonda Musharraf hokimiyatga keldi", "Hamid Karzay rasman prezident etib saylandi", "Pokiston SHHTga a’zo bo‘ldi"],
      "1992 → 1994 → 1996 → 1999 → 2004 → 2017.")
t.VENN("Navoz Sharif", "Benazir Bhutto",
       [("Musulmon ligasi rahbari", 1), ("1993-yilda G‘ulom Is’hoqxon tomonidan iste’foga chiqarilgan", 1),
        ("1996-yilda Leg‘oriy tomonidan iste’foga jo‘natilgan", 2), ("1993-yilgi saylovda g‘olib chiqqan", 2),
        ("Pokiston hukumatini boshqargan", 3)],
       "Sharif – Musulmon ligasi, 1993; Bhutto – 1993-yil g‘alabasi, 1996; ikkalasi hukumat boshlig‘i.")
t.MAPN('iranafg', ['Kobul', 'Tehron', 'Islomobod', 'Mashhad'],
       "1996-yil sentyabrda tolibon egallagan shahar xaritada qaysi raqamda?",
       "1 – Kobul.", ask_idx=0)

# 23-mavzu. 1991–2017-yillarda Suriya va Iroq
t = Topic('e11j23', 11223); TOPICS['e11j23'] = t
t.B("Suriyani harbiy to‘ntarish orqali hokimiyatga kelib, 2000-yilgacha boshqargan rahbar kim?", "Hofiz Asad", "Bashar Asad", "Saddam Husayn", "Abu Muhammad al-Jo‘loniy", "Hofiz Asad.")
t.B("1990-yillarda Suriyadagi iqtisodiy turg‘unlik sabablaridan biri nima edi?", "Suriya tarixidagi eng dahshatli qurg‘oqchilik", "neftning tugashi", "Isroil bilan tinchlik", "YIga a’zolik", "Sotsialistik rejim inqirozi va qurg‘oqchilik.")
t.B("2000-yilda Hofiz Asad vafot etgach, hokimiyatga kim keldi?", "o‘g‘li Bashar Asad", "Saddam Husayn", "Abu Bakr al-Bag‘dodiy", "Hofizning ukasi", "Bashar Asad.")
t.B("Bashar Asad Isroil bilan qaysi masalada muzokaralarni tikladi?", "Jo‘lon tepaliklari masalasida", "Quddus masalasida", "G‘azo masalasida", "Livan masalasida", "Jo‘lon tepaliklari.")
t.B("Bashar Asad 30 yildan beri qaysi davlatda turgan Suriya qo‘shinlarini olib chiqdi?", "Livanda", "Iroqda", "Iordaniyada", "Turkiyada", "Livan.")
t.B("XXI asr boshida arab mamlakatlarida boshlangan inqilobiy jarayonlar qanday nom oldi?", "«Arab bahori»", "«Juma inqilobi»", "«Atirgullar inqilobi»", "«Yovuzlik tayanchi»", "«Arab bahori».")
t.B("2011-yilda Darayya shahrida juma namozidan so‘ng boshlangan g‘alayonlar qanday nom oldi?", "«Juma inqilobi»", "«Arab bahori»", "«Baxmal inqilob»", "«Lolalar inqilobi»", "«Juma inqilobi».")
t.B("2014-yilda «Umumjahon xalifaligi» deb e’lon qilingan terroristik tuzilma qaysi?", "«Iroq va Shom islom davlati» («ISHID»)", "«Jibhat an-Nusra»", "«Hizbulloh»", "«Hamas»", "«ISHID».")
t.B("Rossiya harbiy-kosmik kuchlari Suriyadagi operatsiyada qachondan ishtirok etdi?", "2015-yildan", "2011-yildan", "2013-yildan", "2017-yildan", "2015-yildan.")
t.B("2017-yilning asosiy yakuni nima bo‘ldi?", "«ISHID» guruhining tor-mor qilinishi", "Bashar Asadning qochishi", "Suriyaning birlashishi", "Saddam Husaynning ag‘darilishi", "«ISHID» tor-mor qilindi.")
t.B("Saddam Husayn BMT inspektorlarini nimada aybladi?", "AQSH foydasiga josuslik qilishda", "korrupsiyada", "terrorizmda", "Eronga yordam berishda", "AQSH foydasiga josuslik.")
t.B("2003-yilda Bag‘dodga qaysi davlatlar qo‘shinlari bostirib kirdi?", "AQSH va Buyuk Britaniya", "Rossiya va Eron", "Turkiya va Suriya", "Fransiya va Germaniya", "AQSH va Buyuk Britaniya.")
t.B("2005-yilgi konstitutsiyaga ko‘ra Iroq qanday respublika deb e’lon qilindi?", "parlamentar federativ respublika", "prezidentlik unitar respublikasi", "islom amirligi", "monarxiya", "Uch etnos kelishuviga asoslangan parlamentar federativ respublika.")
t.B("2005-yilgi konstitutsiya Iroq xalqini tashkil qiluvchi qaysi uch etnosni ko‘rsatdi?", "sunniy arablar, shia arablar va kurdlar", "arablar, forslar va turklar", "kurdlar, ossurlar va turkmanlar", "sunniylar, xristianlar va yahudiylar", "Sunniy arablar, shia arablar, kurdlar.")
t.NAT("Bashar Asad savdo va moliya sohasini liberallashtirdi.", "faqat Damashq va Halab kabi yirik shaharlarda iqtisod jonlanib, qishloqlarda ishsizlik ortdi", "butun mamlakatda farovonlik oshdi", "qurg‘oqchilik tugadi", "qochoqlar muammosi yo‘qoldi", "Notekis natija.")
t.NAT("2013–2014-yillarda «ISHID» davlati tuzilib, «Umumjahon xalifaligi» e’lon qilindi.", "AQSH va ittifoqchilari harbiy intervensiyaga o‘tib, islomiy guruhlar pozitsiyalarini bombardimon qildi", "AQSH «ISHID»ni tan oldi", "Suriya urushi tugadi", "Iroq «ISHID»ga qo‘shildi", "Harbiy intervensiya.")
t.NAT("Saddam Husayn BMT inspektorlarini mamlakatdan quvib chiqardi.", "1999–2000-yillarda AQSH boshchiligidagi kuchlar Iroq harbiy obyektlarini bombardimon qildi", "BMT Iroqni qo‘llab-quvvatladi", "Iroq BMTdan chiqdi", "sanksiyalar bekor qilindi", "Bombardimonlar.")
t.TF("2010-yilgi parlament saylovida kutilmaganda muxolifatdagi sunniylar g‘olib chiqdi.", True, "To‘g‘ri.")
t.TF("Saddam Husayn hukumati qulagach Iroqda tezda demokratiya va tinchlik o‘rnatildi.", False, "Noto‘g‘ri: terroristik harakatlar avj oldi.")
t.TF4([("Bashar Asad ichki siyosatda siyosiy partiyalar faoliyatiga ruxsat berdi.", True),
       ("Suriyada tibbiyot va ta’lim bepul.", True),
       ("Barak Obama AQSHning Iroqqa nisbatan siyosatini xato deb tan oldi.", True),
       ("Bashar Asad tashqi siyosatda otasidan ham qattiqroq kurs olib bordi.", False)],
      "4 – noto‘g‘ri: u «yumshoq» kurs olib bordi.")
t.MUL([("Suriya mojarosida Turkiya, Eron, Saudiya Arabistoni va boshqa davlatlarning manfaatlari namoyon bo‘ldi.", True),
       ("«Mehr» operatsiyalari orqali 500 dan ortiq ayol va bolalar O‘zbekistonga olib kelindi.", True),
       ("Bashar Asad Saddam Husayn bilan munosabatlarni butunlay uzdi.", False)],
      "III noto‘g‘ri: Asad Saddam Husayn bilan yarashdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Bashar Asad hokimiyatga keldi", "AQSH va Britaniya qo‘shinlari Bag‘dodga kirdi", "Iroq konstitutsiyasi qabul qilindi", "«Juma inqilobi» boshlandi", "«ISHID» «Umumjahon xalifaligi» deb e’lon qilindi", "«ISHID» tor-mor qilindi"],
      "2000 → 2003 → 2005 → 2011 → 2014 → 2017.")
t.VENN("Hofiz Asad", "Bashar Asad",
       [("harbiy to‘ntarish orqali hokimiyatga kelgan", 1), ("2000-yilda vafot etgan", 1),
        ("Livandan Suriya qo‘shinlarini olib chiqqan", 2), ("Saddam Husayn bilan yarashgan", 2),
        ("Suriyani boshqargan", 3)],
       "Hofiz – to‘ntarish, 2000; Bashar – Livan, Saddam bilan yarash; ikkalasi Suriya rahbari.")
t.MAPN('mideast', ['Bag‘dod', 'Damashq', 'Halab', 'Mosul'],
       "2003-yilda AQSH va Buyuk Britaniya qo‘shinlari bostirib kirgan Iroq poytaxti xaritada qaysi raqamda?",
       "1 – Bag‘dod.", ask_idx=0)

# 24-mavzu. 1991–2017-yillarda Isroil davlati va Falastin muammosi
t = Topic('e11j24', 11224); TOPICS['e11j24'] = t
t.B("Falastinliklarning kurashiga boshchilik qilish uchun qaysi tashkilot tuzildi?", "Falastinni ozod qilish tashkiloti (FOQT)", "«Hamas»", "«Hizbulloh»", "«Islom jihodi»", "FOQT; rahbari Yosir Arofat.")
t.B("1991-yilda Yaqin Sharq bo‘yicha xalqaro konferensiya qaysi shaharda o‘tdi?", "Madridda", "Osloda", "Vashingtonda", "Kemp Devidda", "Madridda.")
t.B("Isroil va FOQT bir-birini tan olganligi qachon e’lon qilindi?", "1993-yilda", "1991-yilda", "1995-yilda", "2000-yilda", "1993-yilda.")
t.B("1993-yilda Falastin avtonomiyasini besh yil ichida tuzish to‘g‘risidagi kelishuv qayerda imzolandi?", "Vashingtonda", "Madridda", "Quddusda", "Qohirada", "Vashingtonda.")
t.B("1994-yilda tashkil qilingan Falastin milliy ma’muriyatining siyosiy markazi qaysi shahar?", "Romalloh", "G‘azo", "Hevron", "Quddus", "Romalloh.")
t.B("1994-yilda Nobel tinchlik mukofotiga sazovor bo‘lganlar kimlar?", "Yosir Arofat va Is’hoq Rabin", "Mahmud Abbos va Ariel Sharon", "Bill Klinton va Ehud Barak", "Binyamin Netanyaxu va Arofat", "Arofat va Rabin.")
t.B("1995-yilda mutaassib yahudiy tomonidan o‘ldirilgan Isroil bosh vaziri kim?", "Is’hoq Rabin", "Ehud Barak", "Ariel Sharon", "Binyamin Netanyaxu", "Is’hoq Rabin.")
t.B("1990-yillarda sobiq SSSRdan Isroilga qancha kishi ko‘chib keldi?", "600 ming", "60 ming", "6 million", "100 ming", "600 ming kishi.")
t.B("2000-yilda Kemp Devid muzokaralari qaysi AQSH prezidenti vositachiligida o‘tdi?", "Bill Klinton", "Jorj Bush", "Barak Obama", "Donald Tramp", "Bill Klinton.")
t.B("Kemp Devid muzokaralaridagi asosiy muammo nima edi?", "Quddus shahrini bo‘lib olish", "G‘azo sektori", "suv taqsimoti", "Jo‘lon tepaliklari", "Quddus masalasi.")
t.B("2001-yilda Isroil bosh vaziri etib kim saylandi?", "Ariel Sharon", "Ehud Barak", "Is’hoq Rabin", "Binyamin Netanyaxu", "Ariel Sharon.")
t.B("2003-yilda BMT, AQSH, Rossiya va YI vositachiligida qabul qilingan reja qanday ataladi?", "«Yo‘l xaritasi»", "Oslo kelishuvi", "Kemp Devid kelishuvi", "Madrid rejasi", "«Yo‘l xaritasi».")
t.B("2006-yilda G‘azo sektoridagi saylovda qaysi harakat g‘alaba qozondi?", "«Hamas»", "FOQT", "«Hizbulloh»", "«Likud»", "«Hamas».")
t.B("2012-yilda Falastin BMTda qanday maqomga ega bo‘ldi?", "kuzatuvchi davlat maqomiga", "to‘liq a’zolik maqomiga", "Xavfsizlik Kengashi a’zoligiga", "mustamlaka maqomiga", "Kuzatuvchi davlat maqomi.")
t.B("2017-yilga kelib Falastin davlatini nechtaga yaqin davlat tan oldi?", "140 ga yaqin", "40 ga yaqin", "190 ga yaqin", "14 ta", "140 ga yaqin.")
t.NAT("2000-yilgi Kemp Devid muzokaralarida tomonlar Quddus masalasida kelisha olmadi.", "Isroil bosh vaziri Ehud Barak iste’foga chiqdi", "Falastin davlati e’lon qilindi", "Quddus Falastinga berildi", "Arofat iste’foga chiqdi", "Barak iste’fosi.")
t.NAT("Isroil va FOQT o‘rtasida Falastin avtonomiyasini tuzish to‘g‘risida bitim imzolandi.", "Falastin tashkilotlarida norozilik kuchayib, FOQTda bo‘linish yuz berdi", "barcha Falastin tashkilotlari birlashdi", "«Hamas» tarqatib yuborildi", "mojaro butunlay tugadi", "FOQTda bo‘linish.")
t.NAT("2006-yil yozida Isroil va «Hamas» o‘rtasida janglar boshlandi.", "«Hizbulloh» Isroilga qarshi ikkinchi frontni ochdi", "«Yo‘l xaritasi» to‘liq amalga oshdi", "Isroil G‘azoni Misrga berdi", "Falastin BMTga to‘liq a’zo bo‘ldi", "Ikkinchi front ochildi.")
t.TF("1990-yillardan Isroil iqtisodi jadal rivojlanayotgan mamlakatlar qatoriga kirdi.", True, "To‘g‘ri.")
t.TF("«Hamas» Isroilni va u bilan imzolangan shartnomalarni tan oldi.", False, "Noto‘g‘ri: tan olmadi.")
t.TF4([("Isroil harbiy sanoat kompleksi nihoyatda rivojlangan mamlakatga aylandi.", True),
       ("AQSH Isroilga har yili 3 milliard dollar beminnat yordam ko‘rsatadi.", True),
       ("2005-yilda isroilliklar G‘azo sektoridan chiqib ketdi.", True),
       ("Falastin davlati e’lon qilingan kun – 1-sentabr.", False)],
      "4 – noto‘g‘ri: 15-noyabr.")
t.MUL([("1996-yil yanvarda Arofat boshchiligida Falastin qonunchilik kengashi saylandi.", True),
       ("G‘arbiy sohildagi Hevron shahri Falastin ma’muriyati ixtiyoriga o‘tdi.", True),
       ("Falastinda ta’lim darajasi arab davlatlari orasida eng past.", False)],
      "III noto‘g‘ri: eng yuqori, aholining 90% dan ortig‘i savodli.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Madrid konferensiyasi", "Isroil va FOQT bir-birini tan oldi", "Falastin milliy ma’muriyati tashkil qilindi", "Is’hoq Rabin o‘ldirildi", "Kemp Devid muzokaralari", "«Yo‘l xaritasi» qabul qilindi"],
      "1991 → 1993 → 1994 → 1995 → 2000 → 2003.")
t.VENN("Yosir Arofat", "Is’hoq Rabin",
       [("FOQT rahbari", 1), ("Falastin milliy ma’muriyatiga boshchilik qilgan", 1),
        ("Isroil bosh vaziri", 2), ("1995-yilda mutaassib yahudiy tomonidan o‘ldirilgan", 2),
        ("1994-yilda Nobel tinchlik mukofotini olgan", 3)],
       "Arofat – FOQT; Rabin – Isroil bosh vaziri, 1995; ikkalasi 1994-yil Nobel.")
t.MAPN('levant', ['Quddus', 'G‘azo', 'Damashq', 'Amman'],
       "2006-yilgi saylovda «Hamas» g‘alaba qozongan sektor xaritada qaysi raqamda?",
       "2 – G‘azo.", ask_idx=1)

# 25-mavzu. 1991–2017-yillarda Lotin Amerikasi mamlakatlari
t = Topic('e11j25', 11225); TOPICS['e11j25'] = t
t.B("Lotin Amerikasi nomi nima sababdan kelib chiqqan?", "aholining o‘zagi lotin tili bo‘lgan ispan, portugal va fransuz tillarida so‘zlashishi sababli", "lotin qabilasi nomidan", "Rim imperiyasi mustamlakasi bo‘lgani uchun", "lotin alifbosi joriy etilgani uchun", "Roman tillari sababli.")
t.B("Lotin Amerikasi mintaqasida nechta mustaqil davlat bor?", "33 ta", "20 ta", "50 ta", "12 ta", "33 ta.")
t.B("Neoliberal rivojlanish modeli qaysi mamlakatda Augusto Pinochet davrida muvaffaqiyatli amalga oshirilgan?", "Chilida", "Argentinada", "Meksikada", "Braziliyada", "Chili.")
t.B("Mintaqada birinchi bo‘lib neoliberal islohotlar yo‘liga kirgan va 1994-yil dekabrda inqirozga uchragan mamlakat qaysi?", "Meksika", "Argentina", "Chili", "Braziliya", "Meksika.")
t.B("Meksikaning milliy valyutasi qanday ataladi?", "peso", "real", "dollar", "bolivar", "Peso.")
t.B("2001-yilda jahon tarixidagi eng yirik bankrotlik – defoltni qaysi mamlakat e’lon qildi?", "Argentina", "Meksika", "Braziliya", "Venesuela", "Argentina.")
t.B("1994-yilda qaysi mamlakatda hindularning ommaviy qo‘zg‘oloni boshlandi?", "Meksikada", "Peruda", "Boliviyada", "Chilida", "Meksika.")
t.B("AQSH bilan munosabatlarda «jangovar», lotin amerikacha sotsializmga intiluvchi model qaysi davlat nomi bilan atalgan?", "venesuelacha", "kolumbiyacha", "braziliyacha", "meksikacha", "Venesuelacha variant.")
t.B("AQSH bilan pragmatik hamkorlik tarafdori bo‘lgan model qanday ataladi?", "braziliyacha variant", "venesuelacha variant", "kolumbiyacha variant", "kubacha variant", "Braziliyacha variant.")
t.B("2008-yildan G20 ga a’zo bo‘lgan Lotin Amerikasi davlatlari qaysilar?", "Braziliya, Meksika va Argentina", "Chili, Peru va Kolumbiya", "Kuba, Venesuela va Boliviya", "Braziliya, Chili va Urugvay", "Braziliya, Meksika, Argentina.")
t.B("Meksika qachon Shimoliy Amerika erkin savdo zonasiga kirdi?", "1994-yilda", "2001-yilda", "2008-yilda", "1991-yilda", "1994-yilda.")
t.B("2002 va 2006-yillarda Braziliya prezidenti etib kim saylandi?", "Luis Inasiu Lula da Silva", "Nestor Kirshner", "Augusto Pinochet", "Xaver Miley", "Lula da Silva.")
t.B("2003-yilda Argentina prezidenti etib saylangan kim?", "Nestor Kirshner", "Kristina de Kirshner", "Xaver Miley", "Lula da Silva", "Nestor Kirshner; 2007-yildan rafiqasi Kristina.")
t.B("Kredit shartnomasi bo‘yicha qarzni o‘z vaqtida to‘lamaslik nima deyiladi?", "defolt", "devalvatsiya", "retsessiya", "populizm", "Defolt.")
t.NAT("Meksikada 1994-yil dekabrda moliyaviy-iqtisodiy inqiroz boshlandi.", "peso keskin tushib, 20 ming korxona xonavayron bo‘ldi, kapital AQSHga ko‘cha boshladi", "Meksika iqtisodi tez o‘sdi", "peso mustahkamlandi", "Meksika NAFTAdan chiqdi", "Inqiroz oqibatlari.")
t.NAT("2001-yilda Argentina defolt e’lon qildi.", "Lotin Amerikasidagi neoliberal eksperimentlarga nuqta qo‘yildi", "neoliberalizm kuchaydi", "Argentina AQSH shtatiga aylandi", "Argentina G20 dan chiqarildi", "Neoliberal eksperimentlar tugadi.")
t.NAT("Sotsialistik rejim barbod bo‘lgach Kuba tashqi yordamdan mahrum bo‘ldi.", "bu birinchi navbatda aholining ahvoliga salbiy ta’sir ko‘rsatdi", "Kuba boyib ketdi", "Kuba AQSHga qo‘shildi", "Kuba ijtimoiy davlatlikdan voz kechdi", "Aholi ahvoli yomonlashdi.")
t.TF("Yangi asr boshiga kelib Lotin Amerikasi mamlakatlari o‘z tarixida birinchi marta diktaturalarsiz rivojlanish yo‘liga kirdi.", True, "To‘g‘ri.")
t.TF("XX asr oxiri – XXI asr boshida Lotin Amerikasida kommunistik partiyalar mavqeyi kuchaydi.", False, "Noto‘g‘ri: ular o‘z mavqeyini yo‘qotdi.")
t.TF4([("2003–2012-yillarda Argentina YIMining o‘rtacha o‘sish sur’ati 7,1% ni tashkil qildi.", True),
       ("Braziliya BRIKS tashkilotining a’zosi.", True),
       ("Lotin Amerikasidagi partiyaviy-siyosiy tizim Yevropa standartlariga to‘liq mos keladi.", False),
       ("Hozir Meksika eksportining 80% i sanoat mahsulotlaridan iborat.", True)],
      "3 – noto‘g‘ri: mos tushmaydi, dohiyparastlik va populizm xos.")
t.MUL([("Boliviya, Gvatemala, Peru kabi mamlakatlarda hindular aholining 25–50% ini tashkil qilgan.", True),
       ("1994–2010-yillarda Meksikaga kiritilgan chet el investitsiyalari to‘rt barobar o‘sdi.", True),
       ("Argentina defolti 8 milliard dollarlik qarzni to‘lay olmaslikni anglatardi.", False)],
      "III noto‘g‘ri: 80 milliard dollarlik qarz.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Meksika Shimoliy Amerika erkin savdo zonasiga kirdi", "Argentina defolt e’lon qildi", "Lula da Silva Braziliya prezidenti etib saylandi", "Nestor Kirshner Argentina prezidenti etib saylandi", "Kristina de Kirshner islohotlarni davom ettirdi", "Braziliya, Meksika va Argentina G20 ga a’zo bo‘ldi"],
      "1994 → 2001 → 2002 → 2003 → 2007 → 2008.")
t.VENN("Meksika", "Argentina",
       [("1994-yilda Shimoliy Amerika erkin savdo zonasiga kirgan", 1), ("1994-yilda hindularning ommaviy qo‘zg‘oloni bo‘lgan", 1),
        ("2001-yilda defolt e’lon qilgan", 2), ("Kirshnerlar islohotlari o‘tkazilgan", 2),
        ("G20 a’zosi", 3)],
       "Meksika – NAFTA, hindular; Argentina – defolt, Kirshnerlar; ikkalasi G20.")
t.MAPN('latam', ['Mexiko', 'Braziliya', 'Buenos-Ayres', 'Karakas'],
       "2001-yilda jahon tarixidagi eng yirik defoltni e’lon qilgan davlatning poytaxti xaritada qaysi raqamda?",
       "3 – Buenos-Ayres.", ask_idx=2)
