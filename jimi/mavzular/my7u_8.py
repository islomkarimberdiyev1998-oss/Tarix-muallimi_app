from qlib import Topic, PLACES, REG
TOPICS = {}

# 32-33. Saljuqiylar
t = Topic('y7u32-33', 7132); TOPICS['y7u32-33'] = t
t.B("Saljuqiylar qaysi turkiy qavm tarkibida bo‘lgan?", "o‘g‘uz", "qarluq", "qipchoq", "chig‘il", "O‘g‘uz qavmi.")
t.B("Saljuqiylar dastlab qayerda ko‘chmanchi hayot kechirgan?", "Sirdaryoning o‘rta oqimida", "Amudaryoning quyi oqimida", "Oltoyda", "Kichik Osiyoda", "Sirdaryoning o‘rta oqimidagi yaylovlarda.")
t.B("Saljuqiylar kimning roziligi bilan Xurosonga qadam bosdi?", "Mahmud G‘aznaviy", "Ismoil Somoniy", "Sotuq Bug‘roxon", "xalifa Mu’tazid", "Mahmud G‘aznaviyning roziligi bilan.")
t.B("1040-yilda saljuqiylar va g‘aznaviylar o‘rtasidagi to‘qnashuv qayerda bo‘lgan?", "Dandanaqonda", "Hazoraspda", "Talasda", "Qatvonda", "Dandanaqonda.")
t.B("Saljuqiylar XI asrning 40-yillarida qaysi xalifalik poytaxtini egalladi?", "Bag‘dod", "Damashq", "Qohira", "Isfahon", "Bag‘dod.")
t.B("Kichik Osiyoda Vizantiya podshosi Roman IV Diogenni yenggan saljuqiy sulton kim?", "Alp Arslon", "Malikshoh", "Sanjar", "Tug‘rulbek", "Alp Arslon.")
t.B("Qaysi sulton zamonida Samarqand, Buxoro, Farg‘ona saljuqiylar qo‘l ostida birlashdi?", "Malikshoh", "Alp Arslon", "Tug‘rulbek", "Sanjar", "Malikshoh.")
t.B("Bag‘dod xalifasi Tug‘rulbekka qanday nom bergan?", "«Malik al-Mashriq» va «Rukn ad-din»", "«Yamin ud-davla»", "«Nosiriddin ad-davla»", "«Shayx ul-islom»", "«Malik al-Mashriq» va «Rukn ad-din».")
t.B("Saljuqiylarning mashhur vaziri Nizomulmulkning asl ismi nima?", "Abu Ali Xasan ibn at-Tusiy", "Abu Homid G‘azzoliy", "Umar Xayyom", "Ali Qarib", "Abu Ali Xasan ibn at-Tusiy.")
t.B("Nizomulmulk qaysi asar muallifi?", "«Siyosatnoma»", "«Qutadg‘u bilig»", "«Shohnoma»", "«Jome at-tavorix»", "«Siyosatnoma» («Siyar ul-muluk»).")
t.B("«Siyosatnoma»ning eng qadimgi nusxasi qayerda saqlanadi?", "Tebriz Milliy kutubxonasida", "Bag‘dodda", "Toshkentda", "Isfahonda", "Erondagi Tebriz Milliy kutubxonasida.")
t.B("Nizomulmulk qurdirgan madrasalar qanday nomlangan?", "«Nizomiya»", "«Sanjariya»", "«Malikiya»", "«Saljuqiya»", "«Nizomiya».")
t.B("Shamsiy taqvimni isloh qilish guruhiga rahbarlik qilgan olim kim?", "Umar Xayyom", "Abu Homid G‘azzoliy", "Beruniy", "Ibn Sino", "Umar Xayyom.")
t.B("Saljuqiylar davrida sof oltindan zarb etilgan eng yuqori pul birligi qaysi?", "dinor (qizil dinor)", "dirham", "fals", "rukniy", "Qizil dinor.")
t.B("Oltindan tashqari qo‘shimcha metall aralashgan dinor qanday atalgan?", "rukniy", "ismoiliy", "fals", "muhammadiy", "Rukniy.")
t.B("Saljuqiylar davlatining oliy hukmdori qanday unvonga ega bo‘lgan?", "Sulton (Sulton ul-a’zam)", "Qoraxon", "Xorazmshoh", "Amir", "Sulton ul-a’zam.")
t.NAT("Saljuqiylar saltanati haddan tashqari ulkan hududga yoyildi.", "Suriya, Iroq, Onado‘li (Kunya), Kirmon sultonliklari yuzaga keldi va saltanat parchalandi", "saltanat yanada mustahkamlandi", "saltanat Xitoyni egalladi", "barcha hududlar bitta hokimga topshirildi", "Parchalanish.")
t.NAT("Qoraxitoylar Movarounnahrga sharqdan bostirib kirdi.", "Sulton Sanjarning kuchi qirqilib, Xorazmning yuksalishi uchun sharoit yaratildi", "Sanjar qoraxitoylarni butunlay yengdi", "Xorazm qoraxitoylarga qarshi kurashmadi", "saljuqiylar Xitoyni egalladi", "Xorazm yuksalishi.")
t.NAT("Sulton Malikshoh sharq va g‘arb savdosini jonlantirmoqchi bo‘ldi.", "Xuroson va Iroq savdogarlarini ba’zi savdo to‘lovlaridan ozod etdi", "savdoni taqiqladi", "savdogarlardan ikki barobar soliq oldi", "karvon yo‘llarini yopdi", "Savdo to‘lovlaridan ozod qilish.")
t.NAT("Alp Arslon Roman IV Diogenni yengdi.", "saljuqiylar Kichik Osiyo va Yaqin Sharqda mustahkam o‘rnashdi", "Vizantiya Bag‘dodni egalladi", "saljuqiylar Xurosonni yo‘qotdi", "saljuqiylar islomdan voz kechdi", "Kichik Osiyoda o‘rnashish.")
t.TF("Abu Homid G‘azzoliy Bag‘doddagi Nizomiya madrasasida dars bergan.", True, "To‘g‘ri.")
t.TF("Saljuqiylar davrida naqd pulsiz muomala bo‘lmagan.", False, "Noto‘g‘ri: chek, naqd pulsiz muomala tizimidan foydalanilgan.")
t.TF4([("Umar Xayyom sonlardan butun musbat ildiz topishning umumiy qoidasini isbotlagan.", True), ("«Temur tuzuklari»da Nizomulmulk namunali vazir sifatida ko‘rsatiladi.", True),
       ("Xorazm qovunlari va Marv bug‘doyi mintaqadan tashqarida ham mashhur bo‘lgan.", True), ("Saljuqiylar davrida Kaspiy orqali Turkistondan neft olib chiqilgan.", False)],
      "4-noto‘g‘ri: g‘arbiy o‘lkalardan Kaspiy orqali Turkistonga neft keltirilgan.")
t.MUL([("Malikshoh davrida saltanat Sharqiy Turkistondan O‘rta dengizgacha cho‘zilgan.", True),
       ("Saljuqiylar g‘aznaviylarni Dandanaqonda yengdi.", True),
       ("Saljuq ismli shaxs XII asrda yashagan.", False)],
      "III noto‘g‘ri: Saljuq X asrda qabilalar sardori bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Saljuqning qabilalar sardoriga aylanishi (X asr)", "Dandanaqon jangi", "saltanatning parchalanishi boshlanishi (XI asr 2-yarmi)", "saltanatning sharqiy va g‘arbiy qismlarga bo‘linishi (XII asr boshi)"],
      "X asr → 1040 → XI asr 2-yarmi → XII asr boshi.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Tug‘rulbek", "Alp Arslon", "Malikshoh", "Nizomulmulk"],
        ["«Malik al-Mashriq» unvonini olgan", "Roman IV Diogenni yenggan", "Samarqand, Buxoro, Farg‘onani birlashtirgan", "«Siyosatnoma» muallifi", "«Qutadg‘u bilig» muallifi"], 'abcd',
        "Tug‘rulbek – Malik al-Mashriq; Alp Arslon – Diogen; Malikshoh – Movarounnahr; Nizomulmulk – Siyosatnoma.")
t.VENN("G‘aznaviylar", "Saljuqiylar",
       [("poytaxti G‘azna", 1), ("Sabuktegin asos solgan", 1),
        ("o‘g‘uz qavmidan", 2), ("Bag‘dodni egallagan", 2),
        ("1040-yilgi Dandanaqon jangida qatnashgan", 3)],
       "Ikkalasi Dandanaqon jangida to‘qnashgan.")
t.MAPN('saljuq', ['Bag‘dod', 'Isfahon', 'Marv', 'Ko‘nya'], "XI asrning 40-yillarida saljuqiylar egallagan xalifalik poytaxti xaritada qaysi raqamda?",
       "Bag‘dod.")

# 34-35. Xorazmshohlar davlatining yuksalishi
t = Topic('y7u34-35', 7134); TOPICS['y7u34-35'] = t
t.B("Xorazm doirasidan chiqib, saltanat darajasiga erishgan sulola qaysi?", "anushteginiylar", "afrig‘iylar", "ma’muniylar", "oltintoshiylar", "Anushteginiylar.")
t.B("Anushtegin taxminan qachon Xorazm hokimligiga tayinlandi?", "1077-yilda", "1097-yilda", "1040-yilda", "1172-yilda", "Taxminan 1077-yilda.")
t.B("Anushtegin qaysi saljuqiy sultonning ishonchli mansabdori edi?", "Malikshoh", "Sanjar", "Alp Arslon", "Tug‘rulbek", "Sulton Malikshoh.")
t.B("1097-yilda Xorazm hokimligi kimga tegdi?", "Qutbiddin Muhammadga", "Otsizga", "El Arslonga", "Takashga", "Anushteginning o‘g‘li Qutbiddin Muhammadga.")
t.B("Qutbiddin Muhammad soliqni qaysi poytaxtga olib borib turgan?", "Marvga", "Bag‘dodga", "Buxoroga", "Isfahonga", "Marvga.")
t.B("Xorazm saltanatining birinchi va asosiy poytaxti qaysi shahar?", "Gurganch", "Samarqand", "Marv", "Kat", "Gurganch.")
t.B("Sanjar Xorazmni egallagach, uni kimning boshqaruviga bergan?", "Otsizning jiyani Sulaymonshohga", "Takashga", "El Arslonga", "Qutbiddin Muhammadga", "Sulaymonshohga.")
t.B("O‘z ismi bitilgan oltin tangalarni zarb qilishni boshlagan xorazmshoh kim?", "Otsiz", "Qutbiddin Muhammad", "Anushtegin", "Takash", "Otsiz.")
t.B("Otsizdan keyin taxtga chiqqan o‘g‘li kim?", "El Arslon", "Takash", "Sultonshoh Mahmud", "Alovuddin Muhammad", "El Arslon.")
t.B("Takash qaysi yillarda hukmronlik qilgan?", "1172–1200-yillarda", "1200–1220-yillarda", "1097–1127-yillarda", "1077–1097-yillarda", "1172–1200.")
t.B("Alovuddin Muhammad qaysi yillarda hukmronlik qilgan?", "1200–1220-yillarda", "1172–1200-yillarda", "1220–1231-yillarda", "1156–1172-yillarda", "1200–1220.")
t.B("Alovuddin Muhammad Movarounnahrdan kimlarni haydab chiqardi?", "qoraxitoylarni", "saljuqiylarni", "mo‘g‘ullarni", "g‘aznaviylarni", "Qoraxitoylarni.")
t.B("Xorazmshoh Takash qo‘shinida nechta otliq askar bo‘lgan?", "170 ming", "100 ming", "400 ming", "50 ming", "170 ming.")
t.B("Muhammad Xorazmshoh qo‘shini Bag‘dod yurishida qaysi viloyatda qor va sovuqqa duch keldi?", "Hulvon", "Ray", "Isfahon", "Kirmon", "Hulvon viloyatida.")
t.NAT("Otsiz mavqeyi mustahkamlanib, raqobatchilari zaiflashayotganini sezdi.", "u saljuqiylarga qaramlikdan bosh torta boshladi", "u Sanjarga yanada sodiq bo‘ldi", "u taxtdan voz kechdi", "u Bag‘dodga ko‘chdi", "Qaramlikdan bosh tortish.")
t.NAT("Sulaymonshoh Xorazmda hokimiyatini mustahkamlay olmay, Marvga qaytdi.", "Otsiz mahalliy aholi yordamida hokimiyatini tikladi", "Xorazm qoraxitoylarga o‘tdi", "Sanjar Xorazmni tashlab ketdi", "Xorazm xalifalikka qo‘shildi", "Otsiz qaytdi.")
t.NAT("Bag‘dod yurishida uch kecha-yu kunduz qor yog‘ib, qo‘shin sovuqdan aziyat chekdi.", "Sulton qo‘shinni orqaga qaytarib, xalifa nomini xutbadan chiqarib tashladi", "Sulton Bag‘dodni egalladi", "xalifa Sultonga yorliq berdi", "qo‘shin Misrga yo‘l oldi", "Orqaga qaytish.")
t.NAT("Alovuddin Muhammad qoraxitoylarni Movarounnahrdan haydab chiqardi.", "uning obro‘-e’tibori nihoyatda oshdi", "u taxtdan ag‘darildi", "qoraxitoylar Xorazmni egalladi", "u Sanjarga bo‘ysundi", "Obro‘ oshdi.")
t.TF("Xorazmshoh o‘z davlatida majburiy umumxalq harbiy ta’lim tizimini joriy qilgan.", True, "To‘g‘ri.")
t.TF("Otsiz sulh shartiga ko‘ra Sanjar oyog‘i ostidagi yerni o‘pib ta’zim qildi.", False, "Noto‘g‘ri: u otdan tushmay salom berib, uchrashuv joyini birinchi bo‘lib tark etdi.")
t.TF4([("El Arslon Movarounnahrda qoraxitoylar bilan to‘qnashib, qo‘li baland kelgan.", True), ("Takash G‘arbiy Eronning bir qismi va Kirmonni bo‘ysundirgan.", True),
       ("Otsiz Bag‘dod xalifasidan hukmdorlik yorlig‘ini olgan.", True), ("Takash Bag‘dodni egallab, xalifa bo‘lgan.", False)],
      "4-noto‘g‘ri: Takash Bag‘dodga yurish chog‘ida vafot etgan.")
t.MUL([("Afrig‘iylar, ma’muniylar, oltintoshiylar ham xorazmshoh unvoni bilan hukmronlik qilgan.", True),
       ("Qoraxitoylarga qarshi yurishlarda Muhammadning otliq askarlari 400 ming nafar bo‘lgan.", True),
       ("Sultonshoh Mahmud Takashni yengib, yakka hukmdor bo‘lgan.", False)],
      "III noto‘g‘ri: Sultonshoh vafotidan keyin Takash yakka hukmdor bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Anushtegin Xorazm hokimi bo‘ldi", "Qutbiddin Muhammad hokim bo‘ldi", "Takash hukmronligi boshlandi", "Alovuddin Muhammad taxtga chiqdi"],
      "1077 → 1097 → 1172 → 1200.")
t.MATCH("Xorazmshohlarni faoliyati bilan moslashtiring.", ["Otsiz", "El Arslon", "Takash", "Alovuddin Muhammad"],
        ["o‘z nomidan oltin tangalar zarb etgan", "Nishopurni egallab, Ozarbayjonga yurish qilgan", "Kirmonni bo‘ysundirib, Bag‘dod yurishida vafot etgan", "qoraxitoylarni Movarounnahrdan haydagan", "saljuqiylar sultoni"], 'abcd',
        "Otsiz – oltin tangalar; El Arslon – Nishopur; Takash – Kirmon; Muhammad – qoraxitoylar.")
t.VENN("Qutbiddin Muhammad", "Otsiz",
       [("1097-yilda Xorazm hokimi bo‘lgan", 1), ("Anushteginning o‘g‘li", 1),
        ("saljuqiylarga qaramlikdan bosh tortgan", 2), ("Buxoroni egallagan", 2),
        ("soliqni Marvga olib borgan", 3)],
       "Ikkalasi soliqni Marvga olib borgan (Otsiz otasi davrida).")
t.MAPN('xorsar', ['Ko‘hna Urganch', 'Buxoro', 'Marv', 'Nishopur'], "Xorazm saltanatining birinchi va asosiy poytaxti Gurganch xaritada qaysi raqamda?",
       "Gurganch (Ko‘hna Urganch).")

# 36-37. Xorazmshohlar boshqaruvi
t = Topic('y7u36-37', 7136); TOPICS['y7u36-37'] = t
t.B("Sulton Muhammad Xorazmshoh qaysi shaharni poytaxt deb e’lon qildi?", "Samarqand", "Gurganch", "Buxoro", "Marv", "Samarqand.")
t.B("Sulton Muhammadning onasi kim?", "Turkon xotun", "Sayida Xotun", "Bibixonim", "Nora al-Fayz", "Turkon xotun.")
t.B("Turkon xotun qaysi urug‘dan bo‘lgan?", "qang‘li", "barsxon", "chig‘il", "yag‘mo", "Qang‘li urug‘idan.")
t.B("Turkon xotun qanday laqabga ega bo‘lgan?", "«Jahon hokimi»", "«Jahon malikasi»", "«Din suyanchig‘i»", "«Sharq hukmdori»", "«Jahon hokimi».")
t.B("Turkon xotun qayerda vafot etgan?", "Qoraqurumda", "Gurganchda", "Samarqandda", "Bag‘dodda", "Mo‘g‘ul poytaxti Qoraqurumda.")
t.B("Ilol qal’asini qamal qilgan mo‘g‘ul sarkardasi kim?", "Subutoy", "Jo‘chi", "Chig‘atoy", "Jebe", "Subutoy.")
t.B("Hukumat boshqaruvi qanday nomlangan va kimning qo‘lida bo‘lgan?", "«Oliy toj faxriy majlisi», vazir qo‘lida", "«Devon», hojib qo‘lida", "«Qurultoy», xon qo‘lida", "«Oqsoqollar Kengashi»", "«Oliy toj faxriy majlisi» – vazir.")
t.B("Harbiylarga maosh berish bilan shug‘ullanuvchi devon qanday atalgan?", "devon ravotib", "devon jaysh", "vazir devoni", "devon insho", "Devon ravotib.")
t.B("Vazirlar turkiy tildan tashqari qaysi tillarni mukammal bilishi shart edi?", "arab va fors", "xitoy va mo‘g‘ul", "yunon va lotin", "hind va arab", "Arab va fors.")
t.B("Mo‘g‘ul bosqini arafasida vazirlik lavozimini kim bekor qildi?", "Alovuddin Muhammad", "Takash", "Otsiz", "Jaloliddin", "Alovuddin Muhammad.")
t.B("Saroy ishlari boshqaruvchisi qanday atalgan?", "ustozdor", "choshnigir", "davatdor", "farrosh", "Ustozdor.")
t.B("Oliy hukmdorga beriladigan ovqatni ta’tib ko‘ruvchi qanday atalgan?", "choshnigir", "ustozdor", "farrosh", "davatdor", "Choshnigir.")
t.B("Bozordagi tartibni kim nazorat qilgan?", "muhtasib", "hojib", "vazir", "qozi", "Muhtasib.")
t.B("Urganchda qurilishda zilzilaga chidamli bo‘lgani uchun qaysi yog‘ochdan keng foydalanilgan?", "majnuntol", "obnus", "tut", "archa", "Majnuntol yog‘ochidan.")
t.B("Urganchlik o‘ymakorlar qaysi materiallardan buyumlar yasagan?", "fil suyagi va obnus yog‘ochi", "oltin va kumush", "marmar va granit", "shisha va chinni", "Fil suyagi va obnus.")
t.B("Turkon xotun va Sulton Muhammad haqidagi fikrlarni qaysi tarixchi izohlagan?", "An-Nasaviy", "Narshaxiy", "Beruniy", "Gardiziy", "An-Nasaviy.")
t.NAT("Mamlakatning barcha amirlari Turkon xotunning urug‘idan edi.", "Sulton Muhammad farmonlari ko‘p hollarda onasi tomonidan bekor qilingan", "Turkon xotun hokimiyatdan chetlatildi", "amirlar Sultonga to‘liq bo‘ysungan", "Turkon xotun Bag‘dodga ko‘chdi", "Farmonlar bekor qilingan.")
t.NAT("Ilol qal’asi qamalida o‘n besh kundan so‘ng suv tugadi.", "Turkon xotun va yaqinlari qal’adan tushib, asir olindi", "mo‘g‘ullar chekindi", "qal’a himoyachilari g‘alaba qozondi", "Turkon xotun Hindistonga qochdi", "Asir olindi.")
t.NAT("Vazirlik bekor qilinib, olti vakildan iborat kengash joriy etildi.", "bu kengash davlat ahamiyatiga molik birorta jiddiy qaror qabul qila olmadi", "davlat boshqaruvi kuchaydi", "mo‘g‘ullar bosqini to‘xtatildi", "barcha qarorlar tez qabul qilindi", "Qaror qabul qilinmadi.")
t.NAT("Yo‘llar va karvonlarni qo‘riqlash yaxshi tashkil etilgan edi.", "Urganch savdogarlari Bag‘dod va hatto Andalusga mahsulot olib borgan", "savdo faqat Xorazm ichida bo‘lgan", "karvonlar talon-taroj qilingan", "savdogarlar Urganchni tark etgan", "Savdo rivoji.")
t.TF("Harbiy devon boshlig‘i albatta musulmon bo‘lishi shart edi.", True, "To‘g‘ri.")
t.TF("Hojiblikka istalgan millat vakili tayinlanishi mumkin bo‘lgan.", False, "Noto‘g‘ri: qoidaga ko‘ra faqat turkiy aslzodalar hojib bo‘lgan.")
t.TF4([("Rasmiy qabullarda vazirlar xorazmshohning o‘ng tomonida o‘rin egallagan.", True), ("Anushteginiylar nomli tangalar Samarqand, Buxoro, O‘tror, Termiz, Balxda zarb qilingan.", True),
       ("Hazorasp va Kot Xorazmning kichikroq shaharlari bo‘lgan.", True), ("Vazirlik mansabining takomillashuvi Alovuddin Muhammad davri bilan bog‘liq.", False)],
      "4-noto‘g‘ri: vazirlikning takomillashgan ko‘rinishi Otsiz davri bilan bog‘liq.")
t.MUL([("«Nizom ul-mulk» unvonli vazirlar taxt vorisi kirganda ham o‘rnidan turmagan.", True),
       ("Davatdor – oliy hukmdor kotibi.", True),
       ("Turkon xotunning xos poytaxti Samarqand edi.", False)],
      "III noto‘g‘ri: uning xos poytaxti Gurganch (Urganch) edi.")
t.CHR("Voqealarni tartib bilan joylashtiring.", ["Sulton Muhammad Samarqandni poytaxt deb e’lon qildi", "Ilol qal’asi qamal qilindi", "Turkon xotun Chingizxon huzuriga keltirildi", "Turkon xotun Qoraqurumda vafot etdi"],
      "Samarqand poytaxt → Ilol qamali → Toliqon → Qoraqurum.")
t.MATCH("Lavozimlarni vazifalari bilan moslashtiring.", ["ustozdor", "choshnigir", "davatdor", "farrosh"],
        ["saroy ishlari boshqaruvchisi", "hukmdor ovqatini ta’tib ko‘ruvchi", "hukmdor kotibi", "o‘rin-ko‘rpa, gilam, chodir uchun mas’ul", "bozor nazoratchisi"], 'abcd',
        "Ustozdor – saroy; choshnigir – ovqat; davatdor – kotib; farrosh – jihozlar.")
t.VENN("Vazir", "Hojib",
       [("«Oliy toj faxriy majlisi»ni boshqargan", 1), ("arab va fors tillarini bilishi shart", 1),
        ("faqat turkiy aslzodalardan tayinlangan", 2), ("rasmiy marosimlar nazoratchisi", 2),
        ("hukmdorning yaqin amaldori", 3)],
       "Ikkalasi hukmdorning yaqin amaldorlari.")
t.MAPN('ca', ['Samarqand', 'Ko‘hna Urganch', 'Nishopur', 'Balx'], "Sulton Muhammad Xorazmshoh poytaxt deb e’lon qilgan shahar xaritada qaysi raqamda?",
       "Samarqand.")
