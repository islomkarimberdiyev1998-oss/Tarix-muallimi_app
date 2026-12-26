from qlib import Topic
TOPICS = {}

# 26-mavzu. 1991–2017-yillarda Afrika mamlakatlari
t = Topic('e11j26', 11226); TOPICS['e11j26'] = t
t.B("Shimoliy Afrika mamlakatlariga qaysilar kiradi?", "Misr, Sudan, Liviya, Jazoir, Tunis, Marokash", "Nigeriya, Gana, Liberiya, Syerra Leone", "Kongo, Angola, Namibiya, Zimbabve", "Ruanda, Burundi, Uganda, Keniya", "Misr, Sudan, Liviya, Jazoir, Tunis, Marokash, Mavritaniya, G‘arbiy Sahroyi Kabir.")
t.B("2011-yilda iste’foga chiqqan Misr prezidenti kim?", "Husni Muborak", "Muhammad Mursiy", "Abdulfattoh as-Sisi", "Muammar Qazzofiy", "Husni Muborak.")
t.B("Muborakdan keyingi saylovda «Musulmon birodarlar» tashkilotidan qaysi nomzod g‘alaba qozondi?", "Muhammad Mursiy", "Abdulfattoh as-Sisi", "Husni Muborak", "Anvar Sodat", "Muhammad Mursiy.")
t.B("2014-yilgi saylovda Misr prezidenti etib kim saylandi?", "mudofaa vaziri general Abdulfattoh as-Sisi", "Muhammad Mursiy", "Husni Muborak", "Muammar Qazzofiy", "Abdulfattoh as-Sisi.")
t.B("XX asr oxiri – XXI asr boshida mintaqaning eng qoloq mamlakati bo‘lib qolgan davlat qaysi?", "Sudan", "Misr", "Liviya", "Tunis", "Sudan; sanoatda aholining faqat 5% i band.")
t.B("Qazzofiy hokimiyat tepasiga kelgunga qadar Liviyada savodxonlik darajasi qancha edi?", "27%", "51%", "90%", "5%", "27%; 10 yildan so‘ng 51% ga yetdi.")
t.B("Qazzofiy hukmronlik qilgan 42 yil davomida Liviya aholisi qanday o‘zgardi?", "3 barobar ko‘paydi", "ikki barobar kamaydi", "o‘zgarmadi", "10 barobar ko‘paydi", "3 barobar ko‘paydi, bolalar o‘limi 9 barobar kamaydi.")
t.B("2011-yilda Liviyadagi qo‘zg‘olonchilar yordam so‘rab qaysi tashkilotga murojaat qildi?", "NATOga", "BMTga", "Afrika Ittifoqiga", "Arab ligasiga", "NATO – Qazzofiy o‘ldirildi.")
t.B("1991-yilda ag‘darib tashlangan, marksizmga sodiq qolgan Efiopiya hukumati rahbari kim?", "Mengistu Xayle Mariam", "Mobutu", "Qazzofiy", "Muborak", "Mengistu Xayle Mariam.")
t.B("1989-yilda etnik asosda fuqarolar urushi boshlanib, 1 million aholi qochishga majbur bo‘lgan mamlakat qaysi?", "Liberiya", "Ruanda", "Kongo", "Sudan", "Liberiya.")
t.B("Ruandada genotsidga olib kelgan kurash qaysi xalqlar o‘rtasida bo‘ldi?", "tutsi va xutu", "arablar va berberlar", "zulu va kosa", "amhara va tigray", "Tutsi va xutu; 1 millionga yaqin kishi halok bo‘ldi.")
t.B("1997-yilda Kongo Demokratik Respublikasida kimning diktatorlik rejimi ag‘darildi?", "Mobutuning", "Mengistuning", "Qazzofiyning", "Muborakning", "Mobutu rejimi.")
t.B("BMT qaysi mamlakatni dunyoning eng qashshoq mamlakati deb tan oldi?", "Kongo Demokratik Respublikasini", "Liberiyani", "Sudanni", "Syerra Leoneni", "Kongo Demokratik Respublikasi.")
t.B("BMT hisob-kitobiga ko‘ra 2050-yilga kelib Afrika aholisi qanchaga yetadi?", "2 milliard kishiga", "500 million kishiga", "1 milliard kishiga", "5 milliard kishiga", "2 milliard.")
t.NAT("Muhammad Mursiy olib borgan siyosat avvalo armiyada norozilik uyg‘otdi.", "2013-yilda Mursiy harbiylar tomonidan ag‘darilib, qamoqqa olindi", "Mursiy umrbod prezident bo‘ldi", "Misr Liviyaga qo‘shildi", "armiya tarqatib yuborildi", "Mursiy ag‘darildi.")
t.NAT("2011-yilda NATO kuchlari Liviyani bombardimon qildi va Qazzofiy o‘ldirildi.", "mamlakatga tinchlik kelmadi, 2016-yildan fuqarolar urushi boshlanib, iqtisod halokat yoqasiga keldi", "Liviya eng farovon davlatga aylandi", "Liviya NATOga a’zo bo‘ldi", "qochoqlar Liviyaga qaytdi", "Fuqarolar urushi va halokat.")
t.NAT("«Sovuq urush» yakunlandi.", "ikki qarama-qarshi blok o‘rtasida Afrikaga ta’sir uchun kurash yakun topdi", "Afrikada mustamlakachilik tiklandi", "Afrika SSSRga qo‘shildi", "Afrikada urushlar to‘xtadi", "Bloklar kurashi tugadi.")
t.TF("Qazzofiy davrida Liviyada bepul oliy ta’lim joriy etildi.", True, "To‘g‘ri.")
t.TF("Kongo inqirozida qo‘shni Afrika davlatlari umuman ishtirok etmadi.", False, "Noto‘g‘ri: JAR, Angola, Namibiya, Uganda, Ruanda, Zimbabve hissa qo‘shdi.")
t.TF4([("Afrika mamlakatlarida bir partiyali tizimdan ko‘p partiyali tizimga o‘tish boshlandi.", True),
       ("Syerra Leonedagi keskinlikni faqat BMT aralashuvi biroz yumshatdi.", True),
       ("Ko‘plab Afrika mamlakatlarida aholi jon boshiga daromad 1960-yildagidan ham pastga tushdi.", True),
       ("Misr sivilizatsiyaviy jihatdan Tropik Afrikaga mansub.", False)],
      "4 – noto‘g‘ri: Misr ko‘proq Sharqiy O‘rtayer dengiziga mansub.")
t.MUL([("Sudan chegarasi mustamlaka davrida sun’iy bo‘lingani etno-konfessional mojarolarga sabab bo‘lmoqda.", True),
       ("Burundida 1 millionga yaqin kishi qochoqqa aylandi.", True),
       ("Qazzofiy demografik siyosatga e’tibor bermadi.", False)],
      "III noto‘g‘ri: Qazzofiy demografik siyosatga katta e’tibor berdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Liberiyada fuqarolar urushi boshlandi", "Efiopiyada Mengistu hukumati ag‘darildi", "Kongoda Mobutu rejimi ag‘darildi", "Misrda Husni Muborak iste’foga chiqdi", "Mursiy harbiylar tomonidan ag‘darildi", "Liviyada fuqarolar urushi boshlandi"],
      "1989 → 1991 → 1997 → 2011 → 2013 → 2016.")
t.VENN("Misr", "Liviya",
       [("Husni Muborak iste’foga chiqqan", 1), ("Abdulfattoh as-Sisi prezident bo‘lgan", 1),
        ("Muammar Qazzofiy 42 yil hukmronlik qilgan", 2), ("NATO bombardimon qilgan", 2),
        ("Shimoliy Afrika mamlakati", 3)],
       "Misr – Muborak, as-Sisi; Liviya – Qazzofiy, NATO; ikkalasi Shimoliy Afrika.")
t.MAPN('africa', ['Qohira', 'Tripoli', 'Ruanda', 'Keyptaun'],
       "1994-yilda tutsi va xutu xalqlari o‘rtasidagi kurash genotsidga olib kelgan mamlakat xaritada qaysi raqamda?",
       "3 – Ruanda.", ask_idx=2)

# 27-mavzu. Globallashuv muammolari, harbiy, ekstremistik va ekologik xavf-xatarlar
t = Topic('e11j27', 11227); TOPICS['e11j27'] = t
t.B("«Globallashuv» so‘zi qaysi so‘zdan kelib chiqqan?", "globus – Yer shari", "global – umumiy", "glob – shar", "globalis – butun", "Globus – Yer shari.")
t.B("Madaniy globallashuvdagi salbiy holatlardan biri qanday ataladi?", "«ommaviy madaniyat»", "«milliy madaniyat»", "«yuksak madaniyat»", "«an’anaviy madaniyat»", "«Ommaviy madaniyat».")
t.B("Ko‘plab mamlakatlarda globallashuvga qanday jarayon sifatida ham qaralmoqda?", "g‘arblashuv jarayoni", "sharqlashuv jarayoni", "mustamlakachilik", "sanoatlashtirish", "G‘arblashuv.")
t.B("XX asrning 50-yillarida mashhur olimlar nima haqida ogohlantirdi?", "yadro qurolini ommaviy qo‘llash sivilizatsiyani to‘liq yo‘q qilishi haqida", "global isish haqida", "OITS haqida", "internetning xavfi haqida", "Yadro quroli xavfi.")
t.B("Hindistondagi qaysi kimyo zavodidagi portlash texnogen halokatga misol bo‘ladi?", "Bhopal", "Chernobil", "Fukusima", "Tri Mayl Aylend", "Bhopal.")
t.B("Yaponiyadagi texnogen halokat sodir bo‘lgan atom elektrostansiyasi qaysi?", "Fukusima-1", "Chernobil", "Tri Mayl Aylend", "Zaporojye", "Fukusima-1.")
t.B("AQSHdagi halokat sodir bo‘lgan atom elektrostansiyasi qaysi?", "Tri Mayl Aylend", "Fukusima-1", "Chernobil", "Bhopal", "Tri Mayl Aylend.")
t.B("Ijtimoiy-siyosiy, diniy, milliy maqsadlarga taqiqlangan usullar orqali erishish nazariyasi va amaliyoti nima?", "ekstremizm", "globallashuv", "modernizatsiya", "populizm", "Ekstremizm.")
t.B("Ekstremizmning eng xavfli shakli nima?", "terrorizm", "millatchilik", "populizm", "separatizm", "Terrorizm.")
t.B("Sayyoramizni quyoshning radioaktiv nurlaridan himoya qilib turgan qatlam qaysi?", "ozon qatlami", "litosfera", "gidrosfera", "troposfera", "Ozon qatlami.")
t.B("Atmosferaga is gazining ko‘p chiqarilishi qanday jarayonni boshlab berdi?", "global iqlim o‘zgarishini", "muzlik davrini", "zilzilalarni", "vulqonlar otilishini", "Global iqlim o‘zgarishi.")
t.B("Bitta tizim yoki shaklga keltirish qanday ataladi?", "unifikatsiya", "integratsiya", "modernizatsiya", "urbanizatsiya", "Unifikatsiya.")
t.B("Ishlab chiqarish sohasida globallashuv nimani anglatadi?", "transmilliy korporatsiyalar asosida xalqaro integratsiyalashgan ishlab chiqarish tizimini shakllantirishni", "faqat milliy ishlab chiqarishni", "hunarmandchilikni tiklashni", "sanoatni yopishni", "TMK asosidagi tizim.")
t.NAT("Zamonaviy axborot tizimlari paydo bo‘ldi.", "moliya kapitali juda tez harakatlanib, moliya bozorlari to‘xtovsiz ishlay boshladi", "moliya bozorlari yopildi", "pul muomalasi to‘xtadi", "banklar tugatildi", "Kapital tez harakatlana boshladi.")
t.NAT("Ozon qatlami buzilmoqda.", "odamlarning saraton dardiga yo‘liqishi, hayvon va o‘simliklarning kasallanish xavfi ortmoqda", "Yer harorati pasaymoqda", "o‘simliklar tez o‘smoqda", "radioaktiv nurlar kamaymoqda", "Kasallanish xavfi ortmoqda.")
t.NAT("Sayyoramizda o‘rtacha harorat yil sayin ko‘tarilmoqda.", "qutb muzliklari erib, okean sathi ko‘tarilib, qirg‘oq shaharlarini suv bosishi kutilmoqda", "muzliklar kattalashmoqda", "okean sathi pasaymoqda", "cho‘llar qisqarmoqda", "Okean sathi ko‘tarilishi.")
t.TF("Yadro qurolining paydo bo‘lishi tarixda ilk bor insoniyatning o‘z-o‘zini yo‘q qilish xavfini tug‘dirdi.", True, "To‘g‘ri.")
t.TF("Kimyoviy va bakteriologik qurollarni yaratish juda qimmat va ularni nazorat qilish oson.", False, "Noto‘g‘ri: nisbatan arzon, nazorat qilish murakkab.")
t.TF4([("Savdo sohasida globallashuv – savdoni liberallashtirish va cheklovlarni olib tashlash.", True),
       ("Gumanitar sohada globallashuv – axborot va bilimlarni cheksiz tarqatish.", True),
       ("Globallashuv eng yangi axborot texnologiyalariga asoslanadi.", True),
       ("Osiyo va Afrikadagi an’anaviy sivilizatsiyalar G‘arb qadriyatlarini qarshiliksiz qabul qilmoqda.", False)],
      "4 – noto‘g‘ri: jiddiy qarshiliklarga uchramoqda.")
t.MUL([("Ekstremist – o‘z g‘oyalari haqligiga ishongan «g‘oyaviy» jinoyatchi.", True),
       ("Elektromagnit nurlanishning inson salomatligiga xavfi hali olimlar tomonidan tadqiq qilinmoqda.", True),
       ("Dunyoda yadro quroliga ega davlatlar soni kamayib bormoqda.", False)],
      "III noto‘g‘ri: ularning soni muttasil ortib bormoqda.")
t.CHR("Globallashuv tarkibiy qismlarini darslikdagi tartibda joylashtiring.",
      ["moliyaviy soha – kapitalning misli ko‘rilmagan harakati", "ishlab chiqarish sohasi – TMK asosidagi tizim", "savdo sohasi – savdoni liberallashtirish", "gumanitar soha – axborot va bilimlarni tarqatish"],
      "Moliya → ishlab chiqarish → savdo → gumanitar soha.")
t.VENN("Ekstremizm", "Terrorizm",
       [("ijtimoiy-siyosiy maqsadlarga taqiqlangan usullar orqali erishish nazariyasi", 1), ("«g‘oyaviy» jinoyatchilar g‘oyalarini yoshlar ongiga singdirishga intiladi", 1),
        ("aholini qo‘rqitish orqali hokimiyat organlari qarorlariga ta’sir ko‘rsatish", 2), ("aholi to‘plangan joyda portlatish kabi usullar qo‘llaniladi", 2),
        ("jamiyatda insonning himoyalanganlik hissini poymol qiladi", 3)],
       "Ekstremizm – nazariya va g‘oya; terrorizm – zo‘ravonlik amaliyoti; ikkalasi xavfsizlikni buzadi.")
t.MAPN('globe', ['Bhopal', 'Fukusima', 'Tri Mayl Aylend', 'Zaporojye'],
       "Hindistondagi kimyo zavodida halokat sodir bo‘lgan shahar xaritada qaysi raqamda?",
       "1 – Bhopal.", ask_idx=0)

# 28-mavzu. Barqaror rivojlanish va etno-ijtimoiy muammolar
t = Topic('e11j28', 11228); TOPICS['e11j28'] = t
t.B("Atrof-muhitni himoya qilish va barqaror taraqqiyot bo‘yicha konferensiya 1992-yilda qayerda o‘tkazildi?", "Rio de Janeyroda", "Parijda", "Kiotoda", "Nyu-Yorkda", "Rio de Janeyro (Braziliya).")
t.B("Rio de Janeyro konferensiyasida dunyoning yetakchi mamlakatlari qanday majburiyat oldi?", "ozon qatlamini yemiruvchi moddalar chiqarishni kamaytirish va to‘xtatish", "yadro qurolini ko‘paytirish", "neft qazishni oshirish", "o‘rmonlarni kesish", "Ozon qatlamini himoya qilish.")
t.B("Barqaror rivojlanishdan asosiy maqsad nima?", "kishilarning sifatli yashash darajasini ta’minlash", "harbiy qudratni oshirish", "tabiiy resurslarni tugatish", "aholi sonini kamaytirish", "Sifatli yashash darajasi.")
t.B("Etnik ozchilikning teng huquqlarini mustahkamlovchi qonunlar dastlab qayerlarda joriy etildi?", "sobiq SSSR, AQSH va G‘arbiy Yevropada", "Afrikada", "Lotin Amerikasida", "Janubi-Sharqiy Osiyoda", "SSSR, AQSH, G‘arbiy Yevropa.")
t.B("1987-yilda Buyuk Britaniya jamoa palatasiga ilk bor etnik ozchilik vakillaridan necha nafari saylandi?", "to‘rt nafari", "bir nafari", "o‘n nafari", "yigirma nafari", "To‘rt nafari.")
t.B("Nyu-York shahri meri etib saylangan qora tanli siyosatchi kim?", "Devid Dinkins", "Barak Obama", "Jorj Floyd", "Sodiq Omonxon", "Devid Dinkins.")
t.B("Kelib chiqishi belujlardan bo‘lgan London shahri meri kim?", "Sodiq Omonxon", "Rishi Sunak", "Devid Dinkins", "Kir Starmer", "Sodiq Omonxon.")
t.B("2013-yilda AQSHda paydo bo‘lgan «Black Lives Matter» tashkiloti nomining ma’nosi nima?", "«Qora tanlilar hayoti ahamiyatli»", "«Qora tanlilar ozodligi»", "«Teng huquqlar uchun»", "«Irqchilikka yo‘q»", "«Qora tanlilar hayoti ahamiyatli».")
t.B("Qaysi yili Barak Obama irqchilik hamon dolzarb muammo ekanligini tan oldi?", "2015-yilda", "2009-yilda", "2013-yilda", "2020-yilda", "2015-yilda.")
t.B("Jahonda aholisi 1 milliondan oshiq bo‘lgan nechta davlat bor?", "164 ta", "64 ta", "200 ta", "100 ta", "164 ta; yarmidan kamrog‘i bir millatli.")
t.B("1980-yillar oxirida etnoslararo mojarolarning asosiy maydoni qayer bo‘ldi?", "Osiyo va Afrika mamlakatlari", "G‘arbiy Yevropa", "Shimoliy Amerika", "Avstraliya", "Osiyo va Afrika.")
t.B("BMT barqaror rivojlanish uchun nechta maqsaddan iborat global dastur qabul qilgan?", "17 ta", "7 ta", "10 ta", "25 ta", "17 maqsad.")
t.B("Irqlarning teng emasligi, «oliy» irqlarning «past» irqlar ustidan hukmronligi haqidagi qarash nima?", "irqchilik", "ekstremizm", "populizm", "multikulturalizm", "Irqchilik.")
t.NAT("1920-yillarda SSSRda milliy-hududiy chegaralanishda etnik faktor yaxshi inobatga olinmagan.", "SSSR qulagach, ayniqsa Kavkazorti va Markaziy Osiyoda etnoslararo mojarolar o‘choqlari paydo bo‘ldi", "barcha millatlar o‘z respublikasida yashadi", "chegaralar muammosi yo‘qoldi", "SSSR mustahkamlandi", "Mojaro o‘choqlari paydo bo‘ldi.")
t.NAT("2020-yilda Minneapolisda afroamerikalik Jorj Floyd politsiyachilar tomonidan o‘ldirildi.", "butun dunyoda «Black Lives Matter» norozilik namoyishlari bo‘lib o‘tdi", "irqchilik butunlay yo‘qoldi", "AQSH politsiyasi tarqatildi", "Obama qayta saylandi", "Butun dunyoda namoyishlar.")
t.NAT("So‘nggi 50 yil ichida dunyoda yonilg‘i sarfi keskin kamaydi.", "yuqori texnologiyalar asosida tabiatni ifloslamasdan mahsulot olish mumkinligi isbotlandi", "sanoat ishlab chiqarishi to‘xtadi", "atrof-muhit butunlay ifloslandi", "energiya tanqisligi boshlandi", "Yuqori texnologiyalar samarasi.")
t.TF("O‘zbekistonda turli millatlarning tinch-totuv yashash an’anasi shakllangan.", True, "To‘g‘ri.")
t.TF("Kasaba uyushmalari va siyosiy partiyalar etnik ozchilik muammolariga e’tibor qaratmadi.", False, "Noto‘g‘ri: ularda etnik ozchilik bo‘limlari ochildi.")
t.TF4([("Kelib chiqishi panjoblik Rishi Sunak Buyuk Britaniya bosh vaziri etib saylandi.", True),
       ("1980-yillar oxirida harbiy nifoqlarning yarmidan ko‘pi bir davlat ichidagi etnoslararo kelishmovchiliklar edi.", True),
       ("BMTning barqaror rivojlanish dasturida gender tenglik va toza suv masalalari ham bor.", True),
       ("Yadro texnologiyalaridan foydalanuvchi davlatlar AES xavfsizligi standartlariga rioya qilishdan bosh tortmoqda.", False)],
      "4 – noto‘g‘ri: xalqaro standartlarga rioya qilmoqda.")
t.MUL([("XXI asrda etno-ijtimoiy mojarolar o‘tgan asrdagi sinfiy kurashlardan ham jiddiyroq muammo bo‘lishi mumkin.", True),
       ("Barqaror xavfsiz rivojlanish ko‘p jihatdan xalqaro hamkorlikka bog‘liq.", True),
       ("Ko‘p millatli davlatlarda etno-ijtimoiy qarama-qarshilik albatta kelib chiqadi.", False)],
      "III noto‘g‘ri: ko‘p millatlilik qarama-qarshilikni muqarrar qilmaydi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Britaniya jamoa palatasiga etnik ozchilikdan to‘rt nafar vakil saylandi", "Rio de Janeyro konferensiyasi", "«Black Lives Matter» tashkiloti paydo bo‘ldi", "Obama irqchilik dolzarb muammo ekanligini tan oldi", "Jorj Floyd o‘ldirildi"],
      "1987 → 1992 → 2013 → 2015 → 2020.")
t.VENN("Barqaror rivojlanish", "Etno-ijtimoiy muammolar",
       [("1992-yilgi Rio de Janeyro konferensiyasi", 1), ("ozon qatlamini himoya qilish majburiyati", 1),
        ("irqiy kamsitilishga qarshi kurash", 2), ("«Black Lives Matter» harakati", 2),
        ("BMTning 17 maqsaddan iborat global dasturida aks etgan", 3)],
       "I – ekologiya; II – irqiy va etnik masalalar; III – BMT dasturi.")
t.MAPN('globe', ['Rio de Janeyro', 'London', 'Nyu-York', 'Toshkent'],
       "1992-yilda atrof-muhitni himoya qilish va barqaror taraqqiyot bo‘yicha konferensiya o‘tkazilgan shahar xaritada qaysi raqamda?",
       "1 – Rio de Janeyro.", ask_idx=0)

# 29-mavzu. Ilmiy-texnik taraqqiyot. Ilm-fan, adabiyot, san’at
t = Topic('e11j29', 11229); TOPICS['e11j29'] = t
t.B("Ilmiy-texnik inqilob (ITI) jahonning ilg‘or mamlakatlarini qaysi bosqichga olib chiqdi?", "postindustrial davrga", "industrial bosqichga", "agrar bosqichga", "feodal bosqichga", "Postindustrial davr.")
t.B("Axborot va yangi texnologiyalarning jadal rivojlanishi natijasida qanday jamiyat shakllana boshladi?", "«axborot jamiyati»", "«industrial jamiyat»", "«an’anaviy jamiyat»", "«agrar jamiyat»", "«Axborot jamiyati».")
t.B("XX asrda qora chechak, o‘lat, vabo kabi kasalliklar qancha kishining o‘limiga olib keldi?", "1 milliardga yaqin", "1 millionga yaqin", "100 millionga yaqin", "10 millionga yaqin", "1 mlrd ga yaqin.")
t.B("XX asr oxirida paydo bo‘lgan yangi yuqumli kasallik qaysi?", "OITS", "qora chechak", "o‘lat", "vabo", "OITS.")
t.B("XXI asrning birinchi choragida miqyosi jihatidan eng keng tarqalgan kasallik qaysi?", "«COVID-19»", "OITS", "ispan grippi", "sil", "«COVID-19».")
t.B("Jismoniy, aqliy, sensor yoki ruhiy nuqsonlari bo‘lgan bolalar uchun tashkil etiladigan ta’lim qanday ataladi?", "inklyuziv ta’lim", "masofaviy ta’lim", "kasbiy ta’lim", "oliy ta’lim", "Inklyuziv ta’lim.")
t.B("«Shamol ortidan yugurib» romani muallifi kim?", "Xolid Husayniy", "Paulo Koelyo", "Yuy Xua", "Orxan Pamuk", "Asli afg‘onistonlik amerikalik yozuvchi Xolid Husayniy.")
t.B("«Alkimyogar» romani muallifi kim?", "braziliyalik yozuvchi Paulo Koelyo", "Xolid Husayniy", "Yuy Xua", "Gabriel Garsia Markes", "Paulo Koelyo.")
t.B("XX asr ikkinchi yarmidagi Xitoy tarixining fojiali tomonlarini bitta oila taqdirida yoritgan «Yashamoq» romani muallifi kim?", "Yuy Xua", "Xolid Husayniy", "Paulo Koelyo", "Mo Yan", "Yuy Xua.")
t.B("Xolid Husayniyning yana qaysi asarlari darslikda tilga olinadi?", "«Tog‘lar ham sado berdi», «Ming quyosh shu’lasi»", "«Alkimyogar», «Brida»", "«Yashamoq», «Qon sotuvchi»", "«Yuz yillik tanholik»", "«Tog‘lar ham sado berdi», «Ming quyosh shu’lasi».")
t.B("G‘ayritabiiy kuchlarga moyillik qanday ataladi?", "mistitsizm", "irratsionalizm", "populizm", "realizm", "Mistitsizm.")
t.B("Yuqumli kasalliklarga qarshi emlashda qo‘llaniladigan vosita nima?", "vaksina", "antibiotik", "vitamin", "dori-darmon", "Vaksina.")
t.B("Ommaviy o‘quvchiga mo‘ljallangan, aniq andozalar asosida yozilgan, badiiy jihatdan yuksak bo‘lmagan asarlar qanday adabiyot?", "ommaviy adabiyot", "klassik adabiyot", "xalq og‘zaki ijodi", "ilmiy adabiyot", "Ommaviy adabiyot.")
t.NAT("XX asrda juda ko‘plab kasalliklarga qarshi vaksinalar yaratildi.", "tarixda birinchi bor yuqumli kasalliklar odamlar o‘limining asosiy sababi bo‘lmay qoldi", "yuqumli kasalliklar ko‘paydi", "tibbiyot rivojlanishi to‘xtadi", "aholi soni kamaydi", "Yuqumli kasalliklar asosiy o‘lim sababi bo‘lmay qoldi.")
t.NAT("XX asrning ikkinchi yarmida sun’iy yo‘ldosh orqali teleko‘rsatuvlar va global kompyuter tarmog‘i yaratildi.", "g‘oyalar va madaniy qadriyatlarning o‘ziga xos jahon bozori paydo bo‘ldi", "madaniy aloqalar uzildi", "ommaviy axborot vositalari yo‘qoldi", "kitob nashri to‘xtadi", "Madaniy qadriyatlar jahon bozori.")
t.NAT("«Shamol ortidan yugurib» romani 2001-yil sentyabr voqealaridan so‘ng nashr qilindi.", "roman o‘quvchilarda katta qiziqish uyg‘otib, bestsellerga aylandi", "roman taqiqlandi", "roman e’tiborsiz qoldi", "muallif Nobel mukofotidan voz kechdi", "Bestsellerga aylandi.")
t.TF("ITIning asosiy belgilari qatoriga zavod-avtomatlar va sanoat robotlarini yaratish kiradi.", True, "To‘g‘ri.")
t.TF("Ommaviy madaniyat mahsulotlari har doim yuqori badiiy qimmatga ega.", False, "Noto‘g‘ri: ko‘pincha katta badiiy qimmatga ega emas.")
t.TF4([("Ta’lim dasturlari ko‘pincha mehnat bozori talablaridan ortda qolmoqda.", True),
       ("Bugun malakali o‘qituvchilar yetishmasligi kuzatilmoqda.", True),
       ("Hozirgi zamonda ommaviy madaniyat vositalaridan foydalanmasdan ham e’tiborni jalb qilish oson.", False),
       ("San’at ijtimoiy reallikni shakllantiruvchi omilga aylandi.", True)],
      "3 – noto‘g‘ri: ommaviy madaniyat vositalarisiz e’tiborni jalb qilish mumkin emas.")
t.MUL([("«Alkimyogar» asari yoshlik, orzu va unga intilish haqida.", True),
       ("Kompyuter grafikasi va videokliplar san’atning yangi turlari hisoblanadi.", True),
       ("Taqlidchilik modeli kishilarda faollik va tanqidiy fikrlashni shakllantiradi.", False)],
      "III noto‘g‘ri: sustkashlik va moslashuvchanlik psixologiyasini shakllantiradi.")
t.CHR("Tibbiyot tarixidagi jarayonlarni xronologik ketma-ketlikda joylashtiring.",
      ["XX asrda qora chechak, o‘lat, vabo kabi kasalliklar keng tarqaldi", "ko‘plab kasalliklarga qarshi vaksinalar yaratildi", "XX asr oxirida OITS paydo bo‘ldi", "«COVID-19» pandemiyasi tarqaldi"],
      "Epidemiyalar → vaksinalar → OITS → COVID-19.")
t.VENN("Xolid Husayniy", "Paulo Koelyo",
       [("asli afg‘onistonlik amerikalik yozuvchi", 1), ("«Shamol ortidan yugurib» romani muallifi", 1),
        ("braziliyalik yozuvchi", 2), ("«Alkimyogar» romani muallifi", 2),
        ("XX asr oxiri – XXI asr boshining mashhur yozuvchisi", 3)],
       "Husayniy – Afg‘oniston, «Shamol ortidan yugurib»; Koelyo – Braziliya, «Alkimyogar».")
t.MAPN('globe', ['Braziliya', 'Afg‘oniston', 'Xitoy', 'Angliya'],
       "«Alkimyogar» romani muallifi Paulo Koelyoning vatani xaritada qaysi raqamda?",
       "1 – Braziliya.", ask_idx=0)
