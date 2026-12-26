from qlib import Topic
TOPICS = {}
UZ = 'uzb'

# 5-mavzu. O‘zbek modelining ishlab chiqilishi. Iqtisodiy islohotlarning boshlanishi
t = Topic('e11u5', 11305); TOPICS['e11u5'] = t
t.B("Islom Karimov ishlab chiqqan bozor munosabatlariga o‘tishning birinchi tamoyili qaysi?", "iqtisodning siyosatdan ustunligi, uni mafkuradan xoli etish", "davlat bosh islohotchi", "qonun ustuvorligi", "kuchli ijtimoiy siyosat", "Besh tamoyilning birinchisi.")
t.B("Bozor munosabatlariga o‘tish davrining birinchi bosqichi qaysi vaqtni o‘z ichiga oladi?", "mustaqillik kunidan milliy valyutani muomalaga kiritishgacha", "1991–2000-yillarni", "2000-yildan keyingi davrni", "Konstitutsiya qabul qilingunga qadar", "Mustaqillikdan so‘m joriy etilguncha.")
t.B("Islohotlarning birinchi bosqichida Oliy Kengash iqtisodiyotga oid qancha qonun qabul qildi?", "100 dan ortiq", "17 ta", "10 ga yaqin", "1000 dan ortiq", "100 dan ortiq.")
t.B("«Mulkni davlat tasarrufidan chiqarish va xususiylashtirish to‘g‘risida»gi qonun qachon qabul qilindi?", "1991-yil 18-noyabrda", "1994-yil 1-iyulda", "1992-yil 4-yanvarda", "1996-yilda", "1991-yil 18-noyabr.")
t.B("O‘zbekistonda xususiylashtirishning qaysi usulidan voz kechildi?", "chek vositasi bilan xususiylashtirishdan", "sotish yo‘li bilan xususiylashtirishdan", "aksiyalashtirishdan", "imtiyozli sotishdan", "Chek usulidan voz kechildi.")
t.B("Milliy valyuta – so‘m qachondan muomalaga chiqarildi?", "1994-yil 1-iyuldan", "1991-yil 1-sentabrdan", "1992-yil 8-dekabrdan", "1993-yil 15-noyabrdan", "1994-yil 1-iyul.")
t.B("«O‘zbekiston havo yo‘llari» milliy aviakompaniyasi qachon tashkil etildi?", "1992-yilda", "1994-yilda", "1993-yilda", "2004-yilda", "1992-yilda.")
t.B("«O‘zbekiston temir yo‘llari» aksiyadorlik kompaniyasi qachon tashkil etildi?", "1994-yilda", "1992-yilda", "1998-yilda", "2001-yilda", "1994-yilda.")
t.B("1994–2001-yillarda qurilgan, uzunligi 700 km ga yaqin temir yo‘l qaysi?", "Navoiy–Uchquduq–Nukus", "Angren–Pop", "G‘uzor–Boysun–Qumqo‘rg‘on", "Hayraton–Mozori Sharif", "Navoiy–Uchquduq–Nukus.")
t.B("2016-yil iyunda ochilgan Angren–Pop temir yo‘lidagi tunnel qaysi?", "Qamchiq tunneli", "Rezak tunneli", "Salang tunneli", "Anzob tunneli", "Qamchiq tunneli, 19,2 km.")
t.B("«Afrosiyob» tezyurar poyezdidan tijorat maqsadida qachondan foydalanila boshlandi?", "2011-yil oktabrdan", "2015-yildan", "2016-yildan", "2018-yildan", "2011-yil oktabr.")
t.B("«O‘zDAEWOO avto» qo‘shma korxonasi qayerda qurildi?", "Andijon viloyatining Asaka shahrida", "Samarqandda", "Toshkentda", "Jizzaxda", "Asaka.")
t.B("«O‘zDAEWOO avto» qo‘shma korxonasi qachon ochildi?", "1996-yil iyulda", "1992-yil avgustda", "1994-yilda", "2001-yilda", "1996-yil iyul.")
t.B("1990-yilda aholi iste’moli uchun zarur g‘allaning necha foizi chetdan keltirilar edi?", "82%", "50%", "60%", "20%", "82%.")
t.B("«Fermer xo‘jaliklari to‘g‘risida»gi qonun qachon qabul qilindi?", "1998-yilda", "1992-yilda", "1995-yilda", "2003-yilda", "1998-yilda.")
t.NAT("Muomaladagi rubl tufayli arzon mahsulotlar respublikadan tashqariga olib chiqib ketila boshlandi.", "milliy valyuta – so‘mni muomalaga kiritish zarurati tug‘ildi", "rubl mustahkamlandi", "narxlar keskin tushdi", "eksport taqiqlandi", "So‘m joriy etildi.")
t.NAT("Mamlakatda paxta yakkahokimligiga barham berildi.", "oziq-ovqat xavfsizligi va g‘alla mustaqilligi ta’minlandi", "paxta eksporti ikki barobar oshdi", "g‘alla importi ko‘paydi", "qishloq xo‘jaligi qisqardi", "G‘alla mustaqilligi.")
t.NAT("1995-yilda chorvachilikda xususiylashtirishni davom ettirish to‘g‘risida qaror qabul qilindi.", "go‘sht va sutning 75% ini xususiy sektor bera boshladi", "chorvachilik davlat qo‘lida qoldi", "go‘sht importi ko‘paydi", "fermalar yopildi", "75% xususiy sektor.")
t.TF("1998-yildan paxtachilikda Isroil texnologiyalari asosida tomchilatib sug‘orish usuli joriy etildi.", True, "To‘g‘ri.")
t.TF("«O‘zDAEWOO avto»da O‘zbekiston ulushi 80%, Koreya ulushi 20% edi.", False, "Noto‘g‘ri: har ikki tarafning ulushi teng – 50% dan.")
t.TF4([("1996-yildan Toshkent–Andijon–O‘sh magistralining tog‘li uchastkalarida qurilish boshlandi.", True),
       ("2001-yil avgustda Toshkent metrosining Yunusobod yo‘nalishi birinchi qismi ishga tushdi.", True),
       ("O‘zbekiston dengizga to‘g‘ridan to‘g‘ri chiqish imkoni cheklangan davlatlardan biri.", True),
       ("1996-yilda Asakada ishlab chiqarilgan birinchi model – Chevrolet Malibu.", False)],
      "4 – noto‘g‘ri: 1996-yilda Damas, Tico, Nexia ishlab chiqarildi.")
t.MUL([("Qishloq xo‘jaligi mol-mulki, fermalar, bog‘lar imtiyozli shartlar asosida xususiylashtirildi.", True),
       ("«Afrosiyob» poyezdi soatiga 250 km gacha tezlikka erisha oladi.", True),
       ("Davlat mulki yangi mulkdorga faqat bepul topshirildi.", False)],
      "III noto‘g‘ri: davlat mulki faqat sotish yo‘li bilan mulkchilikning boshqa shakliga aylantirildi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["xususiylashtirish to‘g‘risidagi qonun", "«O‘zDAEWOO avto» shartnomasi imzolandi", "so‘m muomalaga kiritildi", "Asakada avtomobil zavodi ochildi", "«Afrosiyob» poyezdi qatnovi boshlandi", "Angren–Pop temir yo‘li ochildi"],
      "1991 → 1992 → 1994 → 1996 → 2011 → 2016.")
t.VENN("«O‘zDAEWOO avto»", "«Afrosiyob» poyezdi",
       [("Asaka shahrida joylashgan", 1), ("Janubiy Koreya korporatsiyasi bilan qo‘shma korxona", 1),
        ("Toshkent–Samarqand yo‘nalishida qatnaydi", 2), ("qadimiy shahar sharafiga nomlangan", 2),
        ("mustaqillik yillarida yaratilgan", 3)],
       "O‘zDAEWOO – Asaka, Koreya; Afrosiyob – tezyurar poyezd; ikkalasi mustaqillik yutug‘i.")
t.MAPN(UZ, ['Toshkent', 'Samarqand', 'Andijon', 'Nukus'],
       "1996-yilda Markaziy Osiyodagi birinchi avtomobil zavodi ishga tushgan Asaka shahri joylashgan viloyat markazi xaritada qaysi raqamda?",
       "3 – Andijon.", ask_idx=2)

# 6-mavzu. Ishlab chiqarish salohiyatining oshirilishi va jahon iqtisodiy tizimiga integratsiyalashuv
t = Topic('e11u6', 11306); TOPICS['e11u6'] = t
t.B("2002-yildan qanday dastur amalga oshirila boshlandi?", "import o‘rnini bosuvchi mahsulotlar ishlab chiqarish va mahalliylashtirish dasturi", "Harakatlar strategiyasi", "chek bilan xususiylashtirish dasturi", "paxta monokulturasi dasturi", "Mahalliylashtirish dasturi.")
t.B("Eksport tarkibini diversifikatsiya qilish natijasida O‘zbekiston nimaga qaramlikdan xalos bo‘ldi?", "paxta tolasi eksportiga", "neft importiga", "g‘alla eksportiga", "oltin eksportiga", "Paxta tolasi eksportiga qaramlik.")
t.B("«Tadbirkorlik faoliyati erkinligining kafolatlari to‘g‘risida»gi qonun qachon qabul qilindi?", "2000-yilda", "1991-yilda", "1996-yilda", "2008-yilda", "2000-yilda.")
t.B("Kichik biznesni rivojlantirishning birinchi bosqichi qaysi yillarni o‘z ichiga oladi?", "1991–1996-yillar", "1996–2000-yillar", "2000–2016-yillar", "2016-yildan", "1991–1996.")
t.B("1996-yilda xalqaro iqtisodiy makonda qanday inqiroz yuz berdi?", "paxta inqirozi", "neft inqirozi", "oltin inqirozi", "g‘alla inqirozi", "Paxta inqirozi; eksport daromadi 15% qisqardi.")
t.B("2017-yil 5-sentabrdan O‘zbekistonda qanday muhim o‘zgarish boshlandi?", "xorijiy valyutani cheklovsiz almashtirish", "so‘mning yangi banknotlari chiqarildi", "soliqlar bekor qilindi", "eksport taqiqlandi", "Valyuta erkin konvertatsiyasi.")
t.B("2018-yilgi davlat dasturida tadbirkorlik subyektlarini tekshirishga necha yil muddatga moratoriy e’lon qilindi?", "ikki yil", "besh yil", "bir yil", "o‘n yil", "Ikki yil.")
t.B("«Erkin iqtisodiy zonalar to‘g‘risida»gi qonun qachon qabul qilindi?", "1996-yilda", "2008-yilda", "2013-yilda", "2016-yilda", "1996-yilda.")
t.B("2008-yilda qaysi viloyatda erkin industrial-iqtisodiy zona tashkil qilindi?", "Navoiy viloyatida", "Jizzax viloyatida", "Toshkent viloyatida", "Samarqand viloyatida", "«Navoiy».")
t.B("2013-yilda qaysi maxsus industrial zonalar barpo etildi?", "«Jizzax» va «Angren»", "«Navoiy» va «Urgut»", "«G‘ijduvon» va «Qo‘qon»", "«Hazorasp» va «Nukus-farm»", "«Jizzax» va «Angren».")
t.B("2018-yil holatiga mamlakatda nechta erkin iqtisodiy zona faoliyat yuritmoqda?", "10 hududda 14 ta", "7 hududda 7 ta", "14 hududda 20 ta", "5 hududda 10 ta", "10 hududda 14 ta.")
t.B("Iqtisodiy zonalar soliq va bojxona to‘lovlaridan qancha muddatga ozod etiladi?", "3 yildan 7 yilgacha", "1 yildan 2 yilgacha", "10 yildan 15 yilgacha", "umrbod", "3–7 yil.")
t.B("«O‘zbekiston Respublikasining soliq kodeksi» yangi tahrirda qachon qabul qilindi?", "2008-yilda", "1991-yilda", "2000-yilda", "2017-yilda", "2008-yilda.")
t.B("Mikrofirma va kichik korxonalar uchun yagona soliq to‘lovi oxir-oqibat necha foizga tushirildi?", "5 foizga", "8 foizga", "7 foizga", "10 foizga", "10 → 8 → 7 → 5 foiz.")
t.B("2018-yil 1-yanvardan qanday soliq nazorati shakli joriy etildi?", "soliq monitoringi", "soliq amnistiyasi", "soliq deklaratsiyasi", "yagona soliq", "Soliq monitoringi.")
t.NAT("1998–1999-yillardagi noqulay ob-havo paxta hosildorligiga jiddiy zarar yetkazdi.", "paxta eksporti 25% ga qisqarib, hukumat import o‘rnini bosuvchi ishlab chiqarishga e’tibor qaratdi", "paxta eksporti oshdi", "valyuta zaxirasi ko‘paydi", "hukumat paxtachilikni to‘xtatdi", "Eksport 25% qisqardi.")
t.NAT("2008-yilda jahon moliyaviy-iqtisodiy inqirozi boshlandi.", "kichik biznesning kredit imkoniyatlari kengaytirilib, yagona soliq stavkasi pasaytirildi", "kichik biznes taqiqlandi", "soliqlar oshirildi", "banklar yopildi", "Kredit kengaytirildi, soliq pasaytirildi.")
t.TF("2002-yil fevraldan sug‘urta tashkilotlari 3 yil muddatga daromad solig‘idan ozod qilindi.", True, "To‘g‘ri.")
t.TF("Kichik biznesning to‘rtinchi bosqichi 2000-yildan boshlangan.", False, "Noto‘g‘ri: to‘rtinchi bosqich 2016-yildan.")
t.TF4([("2016-yilgi farmon bilan «Navoiy», «Angren», «Jizzax» erkin iqtisodiy zonalar deb ataladigan bo‘ldi.", True),
       ("2016-yil oktabrda «Urgut», «G‘ijduvon», «Qo‘qon» va «Hazorasp» EIZlari tashkil etildi.", True),
       ("Yangi tipdagi soliq tizimi 1991-yil avgustda yuzaga keldi.", True),
       ("«Navoiy» EIZ farmatsevtika sohasiga ixtisoslashgan yetti zonadan biri.", False)],
      "4 – noto‘g‘ri: farmatsevtika zonalari – «Nukus-farm», «Zomin-farm» va boshqalar.")
t.MUL([("Ikkinchi bosqichda dastlabki xususiy tijorat banklari faoliyat boshladi.", True),
       ("Rivojlangan davlatlar tajribasi asosida yillik daromadlarni deklaratsiya qilish tartibi joriy qilindi.", True),
       ("Import o‘rnini bosuvchi siyosatda asosiy e’tibor tayyor iste’mol tovarlari importiga qaratildi.", False)],
      "III noto‘g‘ri: mashina va uskunalar importiga ko‘proq e’tibor qaratildi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["«Erkin iqtisodiy zonalar to‘g‘risida»gi qonun", "«Tadbirkorlik faoliyati erkinligining kafolatlari to‘g‘risida»gi qonun", "«Navoiy» erkin industrial-iqtisodiy zonasi", "«Jizzax» va «Angren» maxsus industrial zonalari", "valyutani erkin almashtirish boshlandi"],
      "1996 → 2000 → 2008 → 2013 → 2017.")
t.VENN("«Navoiy» EIZ", "«Jizzax» EIZ",
       [("2008-yilda tashkil qilingan", 1), ("xalqaro intermodal logistika markazi bunyod etilgan", 1),
        ("2013-yilda maxsus industrial zona sifatida tuzilgan", 2), ("«Peugeot» va «Citroen» avtomobillari ishlab chiqariladi", 2),
        ("2016-yildan erkin iqtisodiy zona deb ataladi", 3)],
       "Navoiy – 2008, logistika; Jizzax – 2013, Peugeot; ikkalasi 2016-yildan EIZ.")
t.MAPN(UZ, ['Navoiy', 'Jizzax', 'Termiz', 'Nukus'],
       "2008-yilda erkin industrial-iqtisodiy zona tashkil qilingan viloyat markazi xaritada qaysi raqamda?",
       "1 – Navoiy.", ask_idx=0)

# 7-mavzu. Ijtimoiy siyosat va uning amalga oshirilish bosqichlari
t = Topic('e11u7', 11307); TOPICS['e11u7'] = t
t.B("Mustaqillik arafasida qishloq aholisining kanalizatsiya va vodoprovod bilan ta’minlanishi qancha edi?", "atigi 5 foiz", "50 foiz", "17 foiz", "80 foiz", "5 foiz; ichimlik suvi – 50%, gaz – 17%.")
t.B("1991-yilga kelib O‘zbekiston aholisi qancha bo‘ldi?", "20,7 million kishidan ortiq", "32,65 million", "10 million", "15 million", "20,7 mln dan ortiq.")
t.B("2018-yil 1-yanvar holatiga O‘zbekiston aholisi qancha edi?", "32,65 million", "20,7 million", "40 million", "25 million", "32,65 mln.")
t.B("Aholisi 3 milliondan oshgan viloyatlar qaysilar?", "Samarqand, Farg‘ona, Qashqadaryo va Andijon", "Toshkent, Buxoro, Navoiy, Xorazm", "Sirdaryo, Jizzax, Surxondaryo, Namangan", "Qoraqalpog‘iston, Xorazm, Navoiy, Buxoro", "Samarqand, Farg‘ona, Qashqadaryo, Andijon.")
t.B("Mustaqillik arafasida maktab va kasalxonalarning qancha qismi nobop binolarda edi?", "60 foizi", "10 foizi", "90 foizi", "30 foizi", "60 foizi.")
t.B("Barcha bolali oilalar uchun yagona nafaqa qachondan joriy etildi?", "1994-yil sentabridan", "1997-yildan", "1991-yildan", "2007-yildan", "1994-yil sentabr.")
t.B("Bolali oilalarga yordamni kuchaytirish to‘g‘risidagi farmonga ko‘ra 1997-yildan nafaqalar eng kam ish haqining qancha qismi miqdorida berila boshladi?", "50 foizidan 175 foizigacha", "10 foizidan 50 foizigacha", "100 foizidan 300 foizigacha", "5 foizidan 25 foizigacha", "50–175 foiz.")
t.B("1997-yildan har yili 1-sinf o‘quvchilariga nima beriladigan bo‘ldi?", "bepul o‘quv anjomlari va darsliklar", "bepul kompyuter", "stipendiya", "bepul sayohat", "Bepul o‘quv anjomlari.")
t.B("Toshkentda faxriylarga xizmat qiluvchi shifoxona qanday ataladi?", "«Nuroniy»", "«Saxovat»", "«Muruvvat»", "«Mehribonlik»", "150 o‘rinli «Nuroniy» shifoxonasi.")
t.B("2015-yil qanday nom bilan e’lon qilindi?", "«Keksalarni e’zozlash yili»", "«Sog‘lom ona va bola yili»", "«Ijtimoiy himoya yili»", "«Sihat-salomatlik yili»", "«Keksalarni e’zozlash yili».")
t.B("2007-yil qanday nom bilan e’lon qilindi?", "«Ijtimoiy himoya yili»", "«Keksalarni e’zozlash yili»", "«Sihat-salomatlik yili»", "«Sog‘lom ona va bola yili»", "«Ijtimoiy himoya yili».")
t.B("2015-yilga kelib JSST ma’lumotiga ko‘ra O‘zbekistonda tug‘ilayotgan bolalarning necha foizi mutlaq sog‘lom?", "92 foizi", "50 foizi", "75 foizi", "99 foizi", "92 foizi.")
t.B("Respublikamizda qancha Qishloq vrachlik punkti faoliyat ko‘rsatmoqda?", "3000 ga yaqin", "300 ga yaqin", "30 mingga yaqin", "150 ga yaqin", "3000 ga yaqin.")
t.B("Aholining o‘rtacha umr ko‘rish darajasi 1990-yildagi 67 yoshdan 2015-yilda qanchaga yetdi?", "74 yoshga", "70 yoshga", "80 yoshga", "68 yoshga", "74 yosh.")
t.B("2009–2016-yillarda qishloq joylarda nechta namunaviy uy-joy bunyod etildi?", "69 557 ta", "6 955 ta", "695 ta", "700 mingta", "69 557 ta.")
t.NAT("1980-yillar oxirida aholi tez o‘sdi, lekin ish joylari va zarur sharoitlar ko‘paytirilmadi.", "ishsizlar ko‘payib, xalq farovonligi pasaydi va ijtimoiy keskinlik kuchaydi", "aholi daromadi keskin oshdi", "ishsizlik yo‘qoldi", "qishloqlar to‘liq gazlashtirildi", "Farovonlik pasaydi.")
t.NAT("Eng kam ish haqi va boshqa to‘lovlar narx-navo o‘zgarishi bilan bog‘lab, oldindan ko‘paytirib borildi.", "aholining to‘lov qobiliyati saqlanib, turmush darajasining keskin pasayishiga yo‘l qo‘yilmadi", "inflyatsiya to‘xtadi", "narxlar tushib ketdi", "pensiyalar bekor qilindi", "To‘lov qobiliyati saqlandi.")
t.TF("Eng kam pensiya miqdori ish haqining eng kam miqdoridan oshiqroq bo‘lishi ta’minlab kelindi.", True, "To‘g‘ri.")
t.TF("O‘zbekistonda aholi o‘sish sur’ati Ittifoq sur’atlaridan past edi.", False, "Noto‘g‘ri: uch barobardan ziyod yuqori edi.")
t.TF4([("2017-yil 4-apreldagi farmonga ko‘ra Ikkinchi jahon urushi qatnashchilari 2 mln so‘mdan mukofotlandi.", True),
       ("2016-yil «Sog‘lom ona va bola yili» deb e’lon qilindi.", True),
       ("Bolalarni yuqumli kasalliklarga qarshi emlash darajasi qariyb 100 foizni tashkil etdi.", True),
       ("1989–1990-yillarda 700 ming oilaga ko‘p qavatli uylar berildi.", False)],
      "4 – noto‘g‘ri: 700 ming oilaga tomorqa yerlari berildi.")
t.MUL([("Ijtimoiy yordam mahalla yig‘inlari orqali amalga oshiriladigan bo‘ldi.", True),
       ("Ayollarning o‘rtacha umr ko‘rishi 72 yoshdan 76 yoshga uzaydi.", True),
       ("2018-yilda shahar aholisi jami aholining 30 foizini tashkil qiladi.", False)],
      "III noto‘g‘ri: shahar aholisi 50,6 foiz.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["yagona nafaqa joriy etildi", "1-sinf o‘quvchilariga bepul o‘quv anjomlari berila boshladi", "«Sihat-salomatlik yili»", "«Ijtimoiy himoya yili»", "«Keksalarni e’zozlash yili»", "«Sog‘lom ona va bola yili»"],
      "1994 → 1997 → 2005 → 2007 → 2015 → 2016.")
t.VENN("Keksalar himoyasi", "Onalar va bolalar himoyasi",
       [("«Nuroniy» jamg‘armasi va shifoxonasi", 1), ("«Keksalarni e’zozlash yili» (2015)", 1),
        ("«Ona va bola skriningi» davlat tizimi", 2), ("«Sog‘lom ona va bola yili» (2016)", 2),
        ("kuchli ijtimoiy siyosatning tarkibiy qismi", 3)],
       "I – keksalar; II – onalar va bolalar; III – ijtimoiy siyosat.")
t.MAPN(UZ, ['Samarqand', 'Toshkent', 'Nukus', 'Buxoro'],
       "Aholisi 3 milliondan oshgan viloyatlardan biri – Samarqand viloyatining markazi xaritada qaysi raqamda?",
       "1 – Samarqand.", ask_idx=0)

# 8-mavzu. O‘zbekistonda millatlararo munosabatlar va bag‘rikenglik
t = Topic('e11u8', 11308); TOPICS['e11u8'] = t
t.B("Konstitutsiyaning qaysi moddasida «O‘zbekiston xalqini, millatidan qat’i nazar, O‘zbekiston Respublikasining fuqarolari tashkil etadi» deyilgan?", "8-moddasida", "4-moddasida", "93-moddasida", "105-moddasida", "8-modda.")
t.B("Bugun O‘zbekistonda nechta milliy-madaniy markaz faoliyat yuritmoqda?", "138 ta", "10 ta", "130 ta", "1000 ta", "138 ta; 1992-yilda 10 ta edi.")
t.B("O‘zbekistonda nechtadan ortiq millat va elat vakillari yashaydi?", "130 dan ortiq", "30 dan ortiq", "300 dan ortiq", "13 tadan ortiq", "130 dan ortiq.")
t.B("O‘zbekiston aholisining necha foizini o‘zbeklar tashkil etadi?", "80 %", "60 %", "95 %", "70 %", "80 %.")
t.B("Dastlabki milliy-madaniy markazlar qachon tashkil etilgan?", "1989-yilda", "1992-yilda", "1995-yilda", "2017-yilda", "1989-yilda: koreyslar, qozoqlar, yahudiylar, armanlar.")
t.B("Respublika Baynalmilal madaniyat markazi qachon tashkil etilgan?", "1992-yilda", "1989-yilda", "2017-yilda", "1995-yilda", "1992-yilda.")
t.B("YUNESKO «Bag‘rikenglik tamoyillari deklaratsiyasi»ni qachon va qayerda qabul qildi?", "1995-yilda Parijda", "1999-yilda Nyu-Yorkda", "1992-yilda Toshkentda", "2000-yilda Jenevada", "1995-yil, Parij.")
t.B("BMT har yilning qaysi kunini «Xalqaro bag‘rikenglik kuni» deb e’lon qildi?", "16-noyabr", "21-fevral", "8-dekabr", "1-sentabr", "16-noyabr.")
t.B("«Xalqaro ona tili kuni» qaysi sana?", "21-fevral", "16-noyabr", "21-oktabr", "9-may", "21-fevral (YUNESKO, 1999).")
t.B("O‘zbekistonda ta’lim nechta tilda olib boriladi?", "7 tilda", "12 tilda", "3 tilda", "10 tilda", "7 tilda.")
t.B("Teleradio ko‘rsatuv va eshittirishlar nechta tilda efirga uzatilmoqda?", "12 tilda", "7 tilda", "20 tilda", "5 tilda", "12 tilda.")
t.B("Tatar-boshqirdlarning qaysi bayrami O‘zbekistonda nishonlanadi?", "«Sabanto‘y»", "«Maslennitsa»", "«Sayil»", "«Soller»", "«Sabanto‘y».")
t.B("2017-yil 19-maydagi farmon bilan Baynalmilal madaniyat markazi negizida qaysi qo‘mita tashkil etildi?", "Millatlararo munosabatlar va xorijiy mamlakatlar bilan do‘stlik aloqalari qo‘mitasi", "Din ishlari bo‘yicha qo‘mita", "Yoshlar ishlari qo‘mitasi", "Madaniyat qo‘mitasi", "Millatlararo munosabatlar qo‘mitasi.")
t.B("«Do‘stlik» bog‘ida qaysi oila haykali o‘rnatilgan?", "Shomahmudovlar oilasi", "Karimovlar oilasi", "G‘ulomovlar oilasi", "Qodiriylar oilasi", "Shomahmudovlar oilasi.")
t.NAT("Qatag‘on yillari va Ikkinchi jahon urushi yillarida koreyslar, nemislar, qrim-tatarlar O‘zbekistonga keldi.", "ular O‘zbekistonni Vatan tutib, hozirgi avlodlari uchun u ona Vatanga aylandi", "ular O‘zbekistondan butunlay ko‘chib ketdi", "ular fuqarolik olmadi", "ular alohida respublika tuzdi", "O‘zbekiston ona Vatanga aylandi.")
t.NAT("Mustaqillikdan so‘ng milliy-madaniy markazlarning samarali faoliyati uchun keng imkoniyatlar yaratildi.", "ularning soni 1992-yildagi 10 tadan 138 taga yetdi", "markazlar yopildi", "ular bitta markazga birlashtirildi", "ularning faoliyati taqiqlandi", "138 taga yetdi.")
t.TF("Konstitutsiyaning 4-moddasi barcha millat va elatlarning tillari, urf-odatlari hurmat qilinishini ta’minlaydi.", True, "To‘g‘ri.")
t.TF("O‘zbekistonda gazeta va jurnallar faqat o‘zbek tilida chop etiladi.", False, "Noto‘g‘ri: 10 dan ortiq tillarda chop etiladi.")
t.TF4([("O‘zbekiston aholisining 4,9 % ini tojiklar tashkil etadi.", True),
       ("Koreyslarning «Soller» va «Ovol – tano» bayramlari nishonlanadi.", True),
       ("«Xalqaro ona tili kuni» 2000-yildan nishonlanib kelinmoqda.", True),
       ("Millatlararo totuvlik g‘oyasi millatchilik g‘oyasining bir ko‘rinishidir.", False)],
      "4 – noto‘g‘ri: u millatchilik va fashizmga qarshi turadigan ma’rifiy g‘oya.")
t.MUL([("Respublika Baynalmilal madaniyat markazi milliy madaniyat markazlari faoliyatini muvofiqlashtirdi.", True),
       ("Har yili «O‘zbekiston umumiy uyimiz» shiori ostida festivallar o‘tkaziladi.", True),
       ("O‘zbekistonda ta’lim faqat o‘zbek va rus tillarida olib boriladi.", False)],
      "III noto‘g‘ri: ta’lim 7 tilda olib boriladi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["dastlabki milliy-madaniy markazlar tuzildi", "Respublika Baynalmilal madaniyat markazi tashkil etildi", "YUNESKO bag‘rikenglik tamoyillari deklaratsiyasini qabul qildi", "21-fevral Xalqaro ona tili kuni deb e’lon qilindi", "Millatlararo munosabatlar qo‘mitasi tashkil etildi"],
      "1989 → 1992 → 1995 → 1999 → 2017.")
t.VENN("«Xalqaro bag‘rikenglik kuni»", "«Xalqaro ona tili kuni»",
       [("16-noyabr", 1), ("BMT tomonidan e’lon qilingan", 1),
        ("21-fevral", 2), ("YUNESKO Bosh konferensiyasining 30-sessiyasida e’lon qilingan", 2),
        ("xalqlar o‘rtasida tolerantlikni mustahkamlashga xizmat qiladi", 3)],
       "Bag‘rikenglik kuni – 16-noyabr, BMT; ona tili kuni – 21-fevral, YUNESKO.")
t.MAPN(UZ, ['Toshkent', 'Nukus', 'Buxoro', 'Farg‘ona'],
       "Qoraqalpoq tilida ham ta’lim olib boriladigan Qoraqalpog‘iston Respublikasining poytaxti xaritada qaysi raqamda?",
       "2 – Nukus.", ask_idx=1)
