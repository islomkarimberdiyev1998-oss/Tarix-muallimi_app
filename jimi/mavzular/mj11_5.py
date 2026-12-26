from qlib import Topic
TOPICS = {}

# 18-mavzu. 1991–2017-yillarda Janubi-Sharqiy Osiyo mamlakatlari
t = Topic('e11j18', 11218); TOPICS['e11j18'] = t
t.B("Janubi-Sharqiy Osiyo mamlakatlaridan qaysilari taraqqiyotning sotsialistik yo‘lini tanlab, 1990-yillarda og‘ir ahvolda qoldi?", "Vyetnam, Kambodja, Laos", "Malayziya, Singapur, Bruney", "Indoneziya, Filippin, Tailand", "Myanma, Sharqiy Timor, Bruney", "Vyetnam, Kambodja, Laos.")
t.B("1991-yilda islohotlar kursini e’lon qilgan Vyetnam Kommunistik partiyasining syezdi qaysi?", "VII syezd", "XIV syezd", "V syezd", "X syezd", "VII syezd.")
t.B("XX asrning so‘nggi yillarida Vyetnamning yillik iqtisodiy o‘sishi qancha bo‘ldi?", "9%", "2%", "20%", "50%", "Yiliga 9%.")
t.B("Vyetnam sholi eksporti bo‘yicha dunyoda nechanchi o‘rinda?", "ikkinchi", "birinchi", "beshinchi", "o‘ninchi", "Ikkinchi; oziq-ovqat eksporti bo‘yicha Osiyoda birinchi.")
t.B("Kambodjada hokimiyatni Oliy Milliy Kengashga berish to‘g‘risida qaror qaysi konferensiyada qabul qilindi?", "1991-yil oktyabrdagi Parij konferensiyasida", "Jeneva konferensiyasida", "Bandung konferensiyasida", "Kopengagen uchrashuvida", "1991-yil oktyabr, Parij.")
t.B("Kambodja qachon ASEANning teng huquqli a’zosi bo‘ldi?", "1999-yilda", "1991-yilda", "1995-yilda", "2002-yilda", "1999-yilda.")
t.B("Laosning milliy valyutasi qanday ataladi?", "kipa", "rupiya", "dong", "bat", "Kipa.")
t.B("Laosdagi yagona siyosiy partiya qaysi?", "Laos Xalq demokratik partiyasi", "Laos Kommunistik partiyasi", "Milliy Assambleya", "Xalq adolati partiyasi", "Laos Xalq demokratik partiyasi.")
t.B("1995-yil aprelda Malayziyada saylovlarda kim boshchiligidagi partiya ishonchli g‘alaba qozondi?", "doktor Mahathir bin Muhammad", "Anvar Ibrohim", "Suxarto", "Joko Vidodo", "Mahathir bin Muhammad, MBMP.")
t.B("Indoneziyani 32 yil muttasil boshqargan va «Osiyo inqirozi» davrida iste’foga chiqqan prezident kim?", "Suxarto", "Joko Vidodo", "Susilo Bambang Yudoyono", "Prabovo Subianto", "Suxarto.")
t.B("1999-yilda referendumda qaysi orol aholisi mustaqillik uchun ovoz berdi?", "Sharqiy Timor", "Yava", "Sumatra", "Kalimantan", "Sharqiy Timor; 2002-yilda suveren davlat bo‘ldi.")
t.B("Indoneziyada to‘g‘ridan to‘g‘ri prezidentlik saylovi qachondan o‘tkazila boshlandi?", "2004-yildan", "1999-yildan", "2014-yildan", "1991-yildan", "2004-yildan; prezident – Susilo Bambang Yudoyono.")
t.B("2014-yilda Indoneziya prezidenti etib kim saylandi?", "Joko Vidodo", "Suxarto", "Susilo Bambang Yudoyono", "Prabovo Subianto", "Joko Vidodo.")
t.B("2016-yil mayda Filippin prezidenti etib kim saylandi?", "Rodrigo Roa Duterte", "Ferdinand Markos", "Joko Vidodo", "Mahathir Muhammad", "Rodrigo Duterte.")
t.B("Filippin qancha yil Ispaniya mustamlakasi bo‘lgan?", "350 yildan ortiq", "50 yilga yaqin", "100 yil", "20 yil", "350 yildan ortiq; 50 yilga yaqin AQSH mustamlakasi.")
t.B("Maydoni 735,7 kv.km bo‘lgan, Nyu-York va Londondan keyin uchinchi moliya markaziga aylangan davlat qaysi?", "Singapur", "Gonkong", "Bruney", "Tayvan", "Singapur.")
t.NAT("Vyetnamda VII syezd erkin tadbirkorlikka ruxsat berdi, dehqonlar yerga uzoq muddat egalik huquqini oldi.", "barqaror iqtisodiy o‘sish ta’minlanib, aholining yashash darajasi oshdi", "Vyetnam iqtisodi qulab tushdi", "sotsialistik partiya hokimiyatdan ketdi", "chet el kapitali chiqib ketdi", "Barqaror o‘sish.")
t.NAT("1990-yillardagi «Osiyo inqirozi» davrida Indoneziyada iqtisodiy o‘sish pasaydi.", "aholining ommaviy noroziligi bo‘lib, prezident Suxarto iste’foga chiqdi", "Suxarto umrbod prezident bo‘ldi", "Indoneziya YIga a’zo bo‘ldi", "inqiroz darhol tugadi", "Suxarto iste’fosi.")
t.NAT("Singapur davlati ta’lim sohasiga katta mablag‘ sarfladi, asosiy o‘qish tili deb ingliz tili tanlandi.", "qisqa muddatda yuqori malakali mutaxassislar yetishtirildi", "ishsizlik keskin oshdi", "Singapur Malayziyaga qo‘shildi", "iqtisodiy o‘sish to‘xtadi", "Malakali kadrlar yetishtirildi.")
t.TF("1990-yillar oxirida Singapurda ishsizlik 3% gacha kamaydi.", True, "To‘g‘ri.")
t.TF("Indoneziya – 1000 ga yaqin oroldan iborat sanoat mamlakati.", False, "Noto‘g‘ri: 17 mingdan ko‘proq oroldan iborat agrar-industrial mamlakat.")
t.TF4([("Janubiy Koreya, Tayvan, Singapur, Gonkong «Osiyo yo‘lbarslari» deb atala boshladi.", True),
       ("Filippin poytaxti – Manila, eng yirik shahri – Keson Siti.", True),
       ("Kambodjada XXI asr boshlarida «tirik tovar» savdosi umuman bo‘lmagan.", False),
       ("Laosda 1991-yilda konstitutsiya qabul qilindi.", True)],
      "3 – noto‘g‘ri: «tirik tovar» savdosi keng avj olgan edi.")
t.MUL([("Singapur neftni qayta ishlash bo‘yicha dunyoning uchinchi markaziga aylandi.", True),
       ("Filippin madaniyatida Sharq va G‘arb madaniy unsurlari aralashib ketgan.", True),
       ("Sharqiy Timorning suveren davlatga aylanishi BMT nazoratisiz amalga oshdi.", False)],
      "III noto‘g‘ri: jarayon BMT nazorati ostida 2002-yilda yakunlandi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Vyetnam Kommunistik partiyasining VII syezdi", "Malayziyada Mahathir partiyasi g‘alabasi", "Kambodja ASEANga a’zo bo‘ldi", "Sharqiy Timor suveren davlatga aylandi", "Indoneziyada Joko Vidodo prezident etib saylandi", "Filippinda Duterte prezident etib saylandi"],
      "1991 → 1995 → 1999 → 2002 → 2014 → 2016.")
t.VENN("Vyetnam", "Singapur",
       [("sotsialistik yo‘lni tanlagan", 1), ("sholi eksporti bo‘yicha dunyoda ikkinchi", 1),
        ("maydoni 735,7 kv.km", 2), ("asosiy o‘qish tili – ingliz tili", 2),
        ("Janubi-Sharqiy Osiyo davlati", 3)],
       "Vyetnam – sotsializm, sholi; Singapur – kichik maydon, ingliz tili; ikkalasi JSHO.")
t.MAPN('seasia', ['Xanoy', 'Singapur', 'Jakarta', 'Manila'],
       "Nyu-York va Londondan keyin dunyoning uchinchi moliya markaziga aylangan davlat xaritada qaysi raqamda?",
       "2 – Singapur.", ask_idx=1)

# 19-mavzu. 1991–2017-yillarda Hindiston Respublikasi
t = Topic('e11j19', 11219); TOPICS['e11j19'] = t
t.B("1991-yilda tamil terrorchisi tomonidan o‘ldirilgan Hindiston bosh vaziri kim?", "Radjiv Gandi", "Indira Gandi", "Narasimha Rao", "Manmohan Singh", "Radjiv Gandi.")
t.B("1991-yildan bozor islohotlarining yangi bosqichini boshlagan hukumat rahbari kim?", "Narasimha Rao", "Atal Bihari Vajpayi", "Manmohan Singh", "Radjiv Gandi", "Narasimha Rao.")
t.B("Narasimha Rao hukumati qaysi valyutani devalvatsiya qildi?", "rupiyani", "dollarni", "kipani", "rialni", "Rupiya devalvatsiya qilindi.")
t.B("Hindiston qachondan g‘alla eksport qila boshladi?", "1992-yildan", "1998-yildan", "2004-yildan", "1985-yildan", "1992-yildan.")
t.B("1998-yil martdagi parlament saylovidan so‘ng bosh vazir lavozimini kim egalladi?", "Atal Bihari Vajpayi", "Manmohan Singh", "Narasimha Rao", "Radjiv Gandi", "Atal Bihari Vajpayi.")
t.B("Vajpayi hukumati qaysi hududdagi musulmon separatizmini kuchsizlantirish choralarini ko‘rdi?", "Kashmirdagi", "Panjobdagi", "Assamdagi", "Bengaliyadagi", "Kashmir.")
t.B("2000-yilda Hindistonning shimoli-g‘arbida nechta yangi shtat tashkil qilindi?", "uchta", "bitta", "beshta", "o‘nta", "Uchta.")
t.B("2004-yil maydagi saylovlarda so‘llar bilan hamkorlikda qaysi partiya g‘olib chiqdi?", "Hindiston milliy kongressi (HMK)", "Xalq partiyasi", "Kommunistik partiya", "Musulmon ligasi", "HMK; hukumatni Manmohan Singh boshqardi.")
t.B("2004-yildan Hindiston hukumatini kim boshqardi?", "Manmohan Singh", "Atal Bihari Vajpayi", "Narasimha Rao", "Sonia Gandi", "Manmohan Singh.")
t.B("Hindiston kompyuter dasturlarini yaratish sohasidagi yuqori malakali kadrlar soni bo‘yicha dunyoda nechanchi o‘rinda?", "ikkinchi (AQSHdan keyin)", "birinchi", "uchinchi", "beshinchi", "AQSHdan keyin ikkinchi.")
t.B("Hindistonning qaysi shaharlari dunyoning eng yirik yuzta ilmiy-texnologik klasterlari qatoridan o‘rin oldi?", "Bangalor, Dehli, Chennay, Mumbay", "Kalkutta, Agra, Panipat, Kalikut", "Lohur, Karachi, Islomobod, Peshovar", "Kobul, Qandahor, Hirot, Mazori Sharif", "Bangalor, Dehli, Chennay, Mumbay.")
t.B("Hindistonda qaysi etnik muammolar doimiy saqlanib qolmoqda?", "Panjobda sikhlar, Assamda bengallar, Janubda tamillar, Kashmir muammosi", "Kurdlar muammosi", "Uyg‘urlar muammosi", "Chechenlar muammosi", "Sikhlar, bengallar, tamillar, Kashmir.")
t.B("Hindistonning tashqi siyosatdagi bosh maqsadi nima?", "dunyoning yetakchi davlatlaridan biriga aylanish", "SSSRni tiklash", "neytral davlat bo‘lish", "YIga a’zo bo‘lish", "Yetakchi davlatlardan biriga aylanish.")
t.B("Hindiston qaysi tashkilotning doimiy a’zosi bo‘lish uchun harakat qilmoqda?", "BMT Xavfsizlik Kengashining", "NATOning", "Yevropa Ittifoqining", "OPECning", "BMT Xavfsizlik Kengashi.")
t.NAT("Jahon iqtisodiyotidagi tushkunlik sababli Hindistonda iqtisodiy o‘sish to‘xtadi, inflyatsiya va ishsizlik ortdi.", "etnik va diniy guruhlar o‘rtasida ziddiyat va umumiy tanglik kuchaydi", "Hindiston boyib ketdi", "etnik muammolar yo‘qoldi", "Hindiston SSSRga qo‘shildi", "Tanglik kuchaydi.")
t.NAT("Narasimha Rao hukumati davlat sektorini qisqartirib, yirik korxonalarni xususiylashtirdi.", "YIM hajmi bir necha barobar oshdi, qishloq xo‘jaligi muvaffaqiyatli rivojlandi", "iqtisodiyot qulab tushdi", "eksport to‘xtadi", "inflyatsiya keskin oshdi", "Iqtisodiy yutuqlar.")
t.NAT("Vajpayi davrida iqtisodiyot yanada liberallashdi.", "yoshlar orasida ishsizlik o‘sib, 2004-yilgi saylovlarda HMK g‘olib chiqdi", "ishsizlik butunlay yo‘qoldi", "Vajpayi umrbod bosh vazir bo‘ldi", "davlat monopoliyasi kuchaydi", "HMK g‘alabasi.")
t.TF("Hindiston yadro quroliga ega bo‘lgan kosmik davlat hisoblanadi.", True, "To‘g‘ri.")
t.TF("Vajpayi hukumati ko‘plab sohalarda davlat monopoliyasini kuchaytirdi.", False, "Noto‘g‘ri: davlat monopoliyasi bekor qilindi.")
t.TF4([("Vajpayi hukumati saylov islohotlarini amalga oshirdi.", True),
       ("Manmohan Singh hukumati mayda ishlab chiqaruvchilarni qo‘llab-quvvatlashga va’da berdi.", True),
       ("Hindiston BRIKS va SHHT a’zosi.", True),
       ("Hindistonda savodsizlar aholining 1% dan kamini tashkil qiladi.", False)],
      "4 – noto‘g‘ri: aholining 22% dan ortig‘i savodsiz.")
t.MUL([("Hindiston iqtisodiy yuksalishiga ta’sir qilgan hal qiluvchi omil – demokratik yo‘ldan rivojlanish.", True),
       ("Hindiston tashqi siyosatida Markaziy Osiyo muhim o‘rin egallaydi.", True),
       ("Hindiston aholisi eng sekin ko‘payayotgan mamlakatlardan biri.", False)],
      "III noto‘g‘ri: aholisi eng tez ko‘payayotgan mamlakat.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Radjiv Gandi o‘ldirildi", "g‘alla eksporti boshlandi", "Vajpayi bosh vazir bo‘ldi", "shimoli-g‘arbda uchta yangi shtat tashkil qilindi", "HMK saylovda g‘olib chiqdi"],
      "1991 → 1992 → 1998 → 2000 → 2004.")
t.VENN("Atal Bihari Vajpayi", "Manmohan Singh",
       [("1998-yilda bosh vazir bo‘lgan", 1), ("Kashmirdagi separatizmni kuchsizlantirishga harakat qilgan", 1),
        ("2004-yildan hukumatni boshqargan", 2), ("Hindiston milliy kongressi hukumati boshlig‘i", 2),
        ("Hindiston bosh vaziri bo‘lgan", 3)],
       "Vajpayi – 1998, Kashmir; Singh – 2004, HMK; ikkalasi bosh vazir.")
t.MAPN('india', ['Dehli', 'Mumbay', 'Bangalor', 'Kashmir'],
       "Vajpayi hukumati musulmon separatizmini kuchsizlantirishga harakat qilgan hudud xaritada qaysi raqamda?",
       "4 – Kashmir.", ask_idx=3)

# 20-mavzu. 1991–2017-yillarda Turkiya Respublikasi
t = Topic('e11j20', 11220); TOPICS['e11j20'] = t
t.B("Istanbul o‘z tarixida qaysi imperiyalarning poytaxti bo‘lgan?", "Rim, Vizantiya va Usmoniylar", "Fors, Rim va Arab xalifaligi", "Saljuqiylar va Usmoniylar", "Vizantiya va Safaviylar", "Rim, Vizantiya, Usmoniylar.")
t.B("Turkiya qaysi dengizlar bilan chegaralangan?", "Qora, Marmar, Egey va O‘rtayer", "Qora, Kaspiy, Qizil va Arab", "Egey, Adriatik, Ion va Boltiq", "Marmar, Qizil, Arab va Kaspiy", "To‘rt dengiz: Qora, Marmar, Egey, O‘rtayer.")
t.B("1991-yilgi saylovda parlamentga qaysi partiyalar vakillari kirdi?", "«Ona vatan», Sotsial-demokratik va «To‘g‘ri yo‘l» partiyalari", "«Adolat va taraqqiyot» va «Hizbulloh»", "Demokratik so‘l partiya va «Nurchilar»", "Kommunistlar va liberallar", "OVP, SDP va TYP.")
t.B("1993-yilda to‘satdan vafot etgan Turkiya prezidenti kim?", "Turgut O‘zal", "Sulaymon Demirel", "Ahmed Nejdet Sezar", "Byulent Ejevit", "Turgut O‘zal.")
t.B("1993-yilda Turkiya hukumatini kim boshqardi?", "«To‘g‘ri yo‘l» partiyasi yetakchisi Tansu Chiller", "Najmiddin Erbakan", "Mesut Yilmaz", "Rejep Tayyip Erdo‘g‘an", "Tansu Chiller.")
t.B("«Siyosiy islom»ning asoschisi, Erdo‘g‘anning ustozi kim hisoblanadi?", "Najmiddin Erbakan", "Sulaymon Demirel", "Turgut O‘zal", "Mesut Yilmaz", "Najmiddin Erbakan.")
t.B("2000-yilda Turkiyaning yangi prezidenti etib kim saylandi?", "Ahmed Nejdet Sezar", "Sulaymon Demirel", "Byulent Ejevit", "Abdulla Gul", "Ahmed Nejdet Sezar.")
t.B("1999-yilgi parlament saylovida g‘alaba qozongan Demokratik so‘l partiya yetakchisi kim?", "Byulent Ejevit", "Mesut Yilmaz", "Tansu Chiller", "Najmiddin Erbakan", "Byulent Ejevit.")
t.B("2002-yilgi parlament saylovida Erdo‘g‘an asos solgan qaysi partiya g‘alaba qozondi?", "«Adolat va taraqqiyot» partiyasi", "«Ona vatan» partiyasi", "«To‘g‘ri yo‘l» partiyasi", "Demokratik so‘l partiya", "ATP.")
t.B("2007-yilda qaysi yashirin tashkilot faoliyati bilan bog‘liq tergovlar boshlandi?", "«Ergenekon»", "«Nurchilar»", "«Hizbulloh»", "«Kulrang bo‘rilar»", "O‘ta millatchi «Ergenekon».")
t.B("Turkiyada prezident bevosita xalq tomonidan saylangan birinchi saylov qachon bo‘ldi?", "2014-yilda", "2002-yilda", "2007-yilda", "2018-yilda", "2014-yilda Erdo‘g‘an saylandi.")
t.B("2014-yilgi saylovdan so‘ng bosh vazir lavozimini kim egalladi?", "Ahmet Dovuto‘g‘li", "Byulent Ejevit", "Mesut Yilmaz", "Tansu Chiller", "Ahmet Dovuto‘g‘li.")
t.B("Turkiya hukumati 2016-yilgi isyonni tashkil qilishda kimni aybladi?", "AQSHda yashayotgan Fatxulloh Gulenni", "Najmiddin Erbakanni", "«Ergenekon» a’zolarini", "Abdulla O‘jalanni", "Fatxulloh Gulen.")
t.B("2017-yilgi referendum natijasida qaysi lavozim bekor qilindi?", "bosh vazir", "prezident", "parlament spikeri", "harbiy vazir", "Bosh vazir lavozimi bekor qilindi.")
t.B("Turkiya XVF oldidagi barcha qarzlarini qachon uzdi?", "2013-yilda", "2008-yilda", "2002-yilda", "2017-yilda", "2013-yilda.")
t.NAT("1995-yil oxiridagi saylov jamiyatda islom ta’siri o‘sganini ko‘rsatdi, islomiy guruhlar pozitsiyasi kuchaydi.", "armiya rahbariyati ogohlantirishidan so‘ng Erbakan bosh vazir lavozimidan ozod etildi", "Erbakan prezident bo‘ldi", "armiya islomiylarni qo‘llab-quvvatladi", "Turkiya YIga a’zo bo‘ldi", "Erbakan ozod etildi, o‘rniga Mesut Yilmaz.")
t.NAT("2016-yilda harbiylar davlat to‘ntarishiga urindi, Erdo‘g‘an telekanal orqali xalqqa murojaat qildi.", "aholi prezidentni qo‘llab namoyishga chiqdi, isyon bostirildi", "to‘ntarish muvaffaqiyatli bo‘ldi", "Erdo‘g‘an iste’foga chiqdi", "Turkiya NATOdan chiqdi", "Isyon bostirildi, favqulodda holat e’lon qilindi.")
t.NAT("Erdo‘g‘an moliya vazirining makroiqtisodiy siyosatini qo‘llab-quvvatladi.", "2002–2012-yillarda YIMning real o‘sishi 64% ni tashkil qildi", "YIM keskin kamaydi", "Turkiya XVFdan yangi qarz oldi", "eksport to‘xtadi", "YIM 64% ga o‘sdi.")
t.TF("Dunyoning yetti mo‘jizasidan ikkitasi Turkiya hududida joylashgan.", True, "To‘g‘ri: Efesdagi Artemida ibodatxonasi va Galikarnasdagi mavzoley.")
t.TF("2008-yilda Turkiya XVF bilan yangi qarz shartnomasini imzoladi.", False, "Noto‘g‘ri: shartnomani rad etdi.")
t.TF4([("Turkiya prokuraturasi «Nurchilar» tashkilotini konstitutsiyaga xilof deb topdi.", True),
       ("2016-yilgi isyonchilar Istanbul va Anqaradagi xalqaro aeroportlarni nazoratga olgan.", True),
       ("2016-yildan keyingi favqulodda holat 2030-yilgacha davom etadi.", False),
       ("1990-yillar oxirida Turkiya eksportining asosiy qismini sanoat tovarlari tashkil qildi.", True)],
      "3 – noto‘g‘ri: favqulodda holat 2018-yilgacha davom etdi.")
t.MUL([("Turkiyaga har yili 40 milliondan ortiq sayyoh keladi.", True),
       ("2003-yil martda parlament Erdo‘g‘anni bosh vazir lavozimiga tasdiqladi.", True),
       ("2015-yilgi parlament saylovida ATP hukmron partiya maqomini mustahkamladi.", False)],
      "III noto‘g‘ri: ATP hukmron partiya maqomidan mahrum bo‘ldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Turgut O‘zal vafot etdi", "Demokratik so‘l partiya saylovda g‘alaba qozondi", "«Adolat va taraqqiyot» partiyasi g‘alaba qozondi", "«Ergenekon» tergovi boshlandi", "Erdo‘g‘an xalq tomonidan prezident etib saylandi", "harbiy to‘ntarishga urinish"],
      "1993 → 1999 → 2002 → 2007 → 2014 → 2016.")
t.VENN("Najmiddin Erbakan", "Rejep Tayyip Erdo‘g‘an",
       [("«siyosiy islom» asoschisi", 1), ("armiya bosimidan so‘ng bosh vazirlikdan ozod etilgan", 1),
        ("«Adolat va taraqqiyot» partiyasi asoschisi", 2), ("2014-yilda xalq tomonidan prezident etib saylangan", 2),
        ("Turkiya hukumatini boshqargan", 3)],
       "Erbakan – siyosiy islom, ozod etilgan; Erdo‘g‘an – ATP, 2014; ikkalasi hukumat boshlig‘i bo‘lgan.")
t.MAPN('turkiya', ['Istanbul', 'Anqara', 'Ko‘nya', 'Marmaris'],
       "Turkiya poytaxti xaritada qaysi raqamda?",
       "2 – Anqara.", ask_idx=1)

# 21-mavzu. 1991–2017-yillarda Eron Islom Respublikasi
t = Topic('e11j21', 11221); TOPICS['e11j21'] = t
t.B("Eronda islomiy boshqaruvni umumdemokratik institutlar bilan tarixda birinchi marta birlashtirgan inqilob qachon bo‘ldi?", "1979-yilda", "1991-yilda", "1997-yilda", "1953-yilda", "1979-yilda.")
t.B("Inqilobgacha Eron kimlarning ittifoqchisi edi?", "AQSH, Isroil va umuman G‘arbning", "SSSRning", "Iroqning", "Xitoyning", "AQSH, Isroil va G‘arbning.")
t.B("1999-yilda Eronning qaysi filmi «Oskar» mukofotiga nomzod etib ko‘rsatildi?", "«Osmon bolalari»", "«Tehron tunlari»", "«Ajralish»", "«Ta’m»", "«Osmon bolalari».")
t.B("1997-yilda islohotchilik qarashlarini qo‘llab-quvvatlovchi qaysi prezident saylandi?", "Muhammad Hotamiy", "Mahmud Ahmadinejod", "Hasan Ruhoniy", "Ali Akbar Rafsanjoni", "Muhammad Hotamiy.")
t.B("2002-yilda J. Bush Eronni qanday mamlakatlar qatoriga qo‘shdi?", "«yovuzlik tayanchi» mamlakatlari", "«uchinchi dunyo» mamlakatlari", "«yangi industrial» mamlakatlar", "«ittifoqchi» mamlakatlar", "«Yovuzlik tayanchi».")
t.B("2001-yil 11-sentyabrdan so‘ng AQSH Eronni qanday atadi?", "«xalqaro terrorizmning sherigi»", "«demokratiya mayog‘i»", "«strategik hamkor»", "«neytral davlat»", "«Xalqaro terrorizmning sherigi».")
t.B("Eronga harbiy texnika yetkazib berayotgan va atom elektrostansiyasini qurayotgan davlat qaysi?", "Rossiya", "Fransiya", "Germaniya", "Buyuk Britaniya", "Rossiya.")
t.B("2005-yilda Eron prezidentligiga saylangan ultrakonservator kim?", "Mahmud Ahmadinejod", "Muhammad Hotamiy", "Hasan Ruhoniy", "Ibrohim Raisiy", "Mahmud Ahmadinejod.")
t.B("Eron 2009-yilda qaysi kosmodromdan «Umid» sun’iy yo‘ldoshini fazoga chiqardi?", "Semnondagi kosmodromdan", "Tehrondagi", "Isfahondagi", "Boyqo‘ng‘irdan", "Semnon, «Safir-2» raketasi.")
t.B("2013-yil iyunda Eron prezidentlik saylovida kim g‘alaba qozondi?", "Hasan Ruhoniy", "Mahmud Ahmadinejod", "Ibrohim Raisiy", "Muhammad Hotamiy", "Hasan Ruhoniy.")
t.B("2015-yil iyulda Eron yadroviy dasturi bo‘yicha kelishuvni nechta davlat vakillari imzoladi?", "oltita", "uchta", "beshta", "o‘nta", "Oltita: AQSH, Rossiya, Xitoy, Buyuk Britaniya, Fransiya, Germaniya.")
t.B("Eron yadroviy kelishuvi qaysi davlat undan chiqqach amalda o‘z kuchini yo‘qotdi?", "AQSH (2018)", "Rossiya", "Xitoy", "Germaniya", "AQSH 2018-yilda chiqdi.")
t.B("1978-yilda maktabni bitiruvchi qizlarning necha foizi oliy o‘quv yurtiga kirgan?", "2,9%", "29%", "65,5%", "50%", "2,9%; 2016-yilda 65,5%.")
t.B("Davlat boshqaruvi diniy hokimiyatga asoslangan shakl qanday ataladi?", "teokratiya", "demokratiya", "monarxiya", "oligarxiya", "Teokratiya (yun. theos – xudo).")
t.NAT("Eronda 1979-yilgi inqilob bo‘ldi.", "G‘arbning ittifoqchisi bo‘lgan Eron uning asosiy dushmanlaridan biriga aylandi", "Eron NATOga a’zo bo‘ldi", "Eron AQSHning asosiy ittifoqchisiga aylandi", "Eronda monarxiya mustahkamlandi", "G‘arbning dushmaniga aylandi.")
t.NAT("AQSH Eronni «xalqaro terrorizmning sherigi» deb atadi.", "Eron «Hizbulloh» rahbarlarini chiqarib yubordi, chet eldagi diniy maslahatchilarini chaqirib oldi", "Eron AQSHga urush e’lon qildi", "Eron BMTdan chiqdi", "Eron yadro dasturini darhol to‘xtatdi", "Tamg‘adan qutulish choralari.")
t.NAT("2005-yilda ultrakonservator Ahmadinejod prezident bo‘ldi.", "islohotlar va mamlakatning jahon hamjamiyatiga qaytishi susaydi", "liberal islohotlar kuchaydi", "Eron AQSH bilan ittifoq tuzdi", "sanksiyalar bekor qilindi", "Islohotlar susaydi.")
t.TF("AQSHning Eronni xalqaro izolyatsiya qilish harakatini Fransiya, Germaniya, Buyuk Britaniya ma’qullamadi.", True, "To‘g‘ri.")
t.TF("Eron aholisining asosiy qismini keksalar tashkil qiladi.", False, "Noto‘g‘ri: Eron yoshlar mamlakati, aholining yarmi 30 yoshdan kichik.")
t.TF4([("1990-yillar boshlarida Eron iqtisodi barqarorlashib, YIM jadal o‘sdi.", True),
       ("Eronda urbanizatsiya darajasi 75% ga yaqinlashmoqda.", True),
       ("Eron O‘zbekiston mustaqilligini 1991-yil noyabrda tan oldi.", True),
       ("Ahmadinejod G‘arb bilan yaqinlashish va liberal islohotlar tarafdori edi.", False)],
      "4 – noto‘g‘ri: u liberal islohotlarni to‘xtatgan ultrakonservator edi.")
t.MUL([("Eron Isroilga qarshi kurashayotgan «Hizbulloh» va «Hamas»ni qo‘llab-quvvatladi.", True),
       ("Hotamiy demokratik va tolerant jamiyat qurishga qaratilgan islohotlarni e’lon qildi.", True),
       ("Erondagi inqilob islomiy partiyalarga hech qanday ta’sir ko‘rsatmadi.", False)],
      "III noto‘g‘ri: inqilob Misr, Tunis, Livan va boshqa mamlakatlardagi islomiy partiyalarni ruhlantirdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Eron inqilobi", "Rafsanjoni O‘zbekistonga tashrif buyurdi", "Hotamiy prezident etib saylandi", "Bush Eronni «yovuzlik tayanchi» deb atadi", "Ahmadinejod prezident etib saylandi", "Eron yadroviy dasturi bo‘yicha kelishuv imzolandi"],
      "1979 → 1993 → 1997 → 2002 → 2005 → 2015.")
t.VENN("Muhammad Hotamiy", "Mahmud Ahmadinejod",
       [("1997-yilda saylangan islohotchi", 1), ("G‘arb bilan munosabatlarda ijobiy o‘zgarishlarni e’lon qilgan", 1),
        ("2005-yilda saylangan ultrakonservator", 2), ("J. Bush ma’muriyatini keskin tanqid qilgan", 2),
        ("Eron prezidenti bo‘lgan", 3)],
       "Hotamiy – islohotchi; Ahmadinejod – ultrakonservator; ikkalasi prezident.")
t.MAPN('iranafg', ['Tehron', 'Semnon', 'Isfahon', 'Mashhad'],
       "2009-yilda «Umid» sun’iy yo‘ldoshi uchirilgan kosmodrom joylashgan shahar xaritada qaysi raqamda?",
       "2 – Semnon.", ask_idx=1)
