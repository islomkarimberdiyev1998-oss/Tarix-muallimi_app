# CHEMPION · Huquq. Har daraja 30 savol: 1–10 (0,9 ball), 11–20 (1,5), 21–30 (2,6). savol|to‘g‘ri|xato|xato|xato
def T(s):
    return [x.split('|') for x in s.strip().split('\n')]


L = {}
L['68'] = T('''
O‘zbekiston Respublikasining Asosiy qonuni qaysi?|Konstitutsiya|Fuqarolik kodeksi|Mehnat kodeksi|Jinoyat kodeksi
O‘zbekiston Konstitutsiyasi dastlab qachon qabul qilingan?|1992-yil 8-dekabrda|1991-yil 31-avgustda|1993-yil 1-sentyabrda|1990-yil 20-iyunda
Mustaqillik kuni qachon nishonlanadi?|1-sentyabrda|8-dekabrda|21-martda|9-mayda
O‘zbekistonda davlat hokimiyatining birdan-bir manbai kim?|xalq|Prezident|Oliy Majlis|hukumat
O‘zbekistonning davlat tili qaysi?|o‘zbek tili|rus tili|ingliz tili|tojik tili
Davlat ramzlariga nimalar kiradi?|bayroq, gerb, madhiya|bayroq, pasport, pul|gerb, orden, medal|madhiya, xarita, muhr
Davlat bayrog‘i qachon qabul qilingan?|1991-yil 18-noyabrda|1992-yil 2-iyulda|1992-yil 10-dekabrda|1991-yil 31-avgustda
Davlat boshlig‘i kim?|Prezident|Bosh vazir|Senat raisi|Bosh prokuror
Bola deb necha yoshga to‘lmagan shaxsga aytiladi?|18 yoshga|14 yoshga|16 yoshga|21 yoshga
Qonuniy vakil sifatida bolaning manfaatini birinchi navbatda kim himoya qiladi?|ota-onasi|sinfdoshi|qo‘shnisi|sotuvchi
Davlat gerbi qachon tasdiqlangan?|1992-yil 2-iyulda|1991-yil 18-noyabrda|1992-yil 10-dekabrda|1993-yil 1-iyulda
Davlat madhiyasi qachon qabul qilingan?|1992-yil 10-dekabrda|1992-yil 2-iyulda|1991-yil 1-sentyabrda|1994-yil 1-mayda
Davlat madhiyasi matni muallifi kim?|Abdulla Oripov|Erkin Vohidov|Muhammad Yusuf|G‘afur G‘ulom
Davlat madhiyasi musiqasi muallifi kim?|Mutal Burhonov|Doni Zokirov|To‘xtasin Jalilov|Ikrom Akbarov
Huquq normasi nima?|davlat tomonidan o‘rnatilgan majburiy xulq-atvor qoidasi|do‘stlar o‘rtasidagi kelishuv|urf-odat bayrami|shaxsiy maslahat
Voyaga yetish yoshi necha?|18|16|14|20
O‘zbekistonda qonun chiqaruvchi hokimiyat organi qaysi?|Oliy Majlis|Vazirlar Mahkamasi|Oliy sud|Prokuratura
Ijro etuvchi hokimiyat organi qaysi?|Vazirlar Mahkamasi|Senat|Konstitutsiyaviy sud|Qonunchilik palatasi
Odil sudlovni kim amalga oshiradi?|faqat sud|prokuratura|ichki ishlar organi|hokimlik
Konstitutsiyaga ko‘ra ta’lim olish huquqi kimda bor?|har kimda|faqat kattalarda|faqat erkaklarda|faqat shahar aholisida
BMTning Bola huquqlari to‘g‘risidagi konvensiyasi qachon qabul qilingan?|1989-yilda|1948-yilda|1992-yilda|2000-yilda
Inson huquqlari umumjahon deklaratsiyasi qachon qabul qilingan?|1948-yil 10-dekabrda|1945-yil 24-oktyabrda|1966-yil 16-dekabrda|1989-yil 20-noyabrda
Fuqarolik pasporti yoki ID-karta necha yoshda olinishi majburiy bo‘ladi?|16 yoshda|12 yoshda|18 yoshda|21 yoshda
Huquqbuzarlik nima?|qonunga xilof, aybli qilmish|har qanday xato fikr|odobsiz so‘z|darsga kechikish
Burch bilan bog‘liq qaysi qator to‘g‘ri?|Konstitutsiya va qonunlarga rioya qilish|faqat o‘z huquqini talab qilish|soliq to‘lamaslik|atrof-muhitni ifloslash
Tarixiy va madaniy merosga nisbatan fuqaroning burchi nima?|uni asrab-avaylash|uni sotish|uni o‘zgartirish|unga befarq bo‘lish
Konstitutsiyaga ko‘ra inson sha’ni va qadr-qimmati qanday?|daxlsiz|cheklanishi mumkin|faqat kattalarga tegishli|sotilishi mumkin
Qaysi hujjat eng yuqori yuridik kuchga ega?|Konstitutsiya|Prezident farmoni|hukumat qarori|hokim qarori
Referendum nima?|muhim masalalar bo‘yicha umumxalq ovoz berishi|sud majlisi|deputatlar yig‘ini|soliq turi
Bolalar mehnatidan majburiy foydalanish qanday baholanadi?|qonun bilan taqiqlanadi|ruxsat etiladi|faqat yozda mumkin|maktab qaroriga bog‘liq
''')
L['69'] = T('''
Konstitutsiyaning yangi tahriri qachon umumxalq referendumida qabul qilingan?|2023-yil 30-aprelda|2021-yil 24-oktyabrda|2022-yil 9-iyulda|2024-yil 27-oktyabrda
Yangi tahrirdagi Konstitutsiya nechta moddadan iborat?|155|128|100|200
Oliy Majlis nechta palatadan iborat?|2|1|3|4
Qonunchilik palatasi nechta deputatdan iborat?|150|100|120|250
Senatning nechta a’zosi bor?|65|100|150|50
Saylovda qatnashish huquqi necha yoshdan boshlanadi?|18|16|21|25
Fuqaroning muomala layoqati to‘liq hajmda necha yoshda vujudga keladi?|18 yoshda|14 yoshda|16 yoshda|21 yoshda
Ishga qabul qilishning umumiy yoshi necha?|16|14|18|21
Jinoiy javobgarlik umumiy qoidaga ko‘ra necha yoshdan boshlanadi?|16|12|18|21
Nikoh yoshi necha etib belgilangan?|18|16|17|21
Ma’muriy javobgarlik necha yoshdan boshlanadi?|16|14|18|12
Konstitutsiyaga ko‘ra O‘zbekiston qanday davlat?|suveren, demokratik, huquqiy, ijtimoiy va dunyoviy|diniy monarxiya|konfederatsiya|parlamentsiz respublika
Prezident necha yil muddatga saylanadi?|7 yilga|4 yilga|5 yilga|6 yilga
Qonunchilik palatasi deputatlari necha yilga saylanadi?|5 yilga|7 yilga|4 yilga|3 yilga
Aybsizlik prezumpsiyasi nimani anglatadi?|aybi sud hukmi bilan isbotlanmaguncha shaxs aybsiz hisoblanadi|gumonlanuvchi darhol aybdor|aybni faqat ayblanuvchi isbotlaydi|sudsiz jazo beriladi
Ombudsman kim?|Oliy Majlisning Inson huquqlari bo‘yicha vakili|Bosh prokuror|Adliya vaziri|Konstitutsiyaviy sud raisi
Advokatning asosiy vazifasi nima?|malakali yuridik yordam ko‘rsatish|hukm chiqarish|qonun qabul qilish|soliq yig‘ish
Notarius nima qiladi?|hujjat va bitimlarni tasdiqlaydi|jinoyat tergov qiladi|hukm chiqaradi|qonun loyihasini imzolaydi
FHDY organi nimani qayd etadi?|tug‘ilish, nikoh, o‘lim kabi holatlarni|avtomobil tezligini|bank kreditlarini|sud xarajatlarini
Mahalla — bu nima?|fuqarolarning o‘zini o‘zi boshqarish organi|davlat vazirligi|sud organi|bank muassasasi
Konstitutsiyaga mosligi bo‘yicha qonunlarni kim tekshiradi?|Konstitutsiyaviy sud|Oliy sud|Bosh prokuratura|Senat kotibiyati
Qonunlarga aniq va bir xil rioya etilishi ustidan nazoratni qaysi organ amalga oshiradi?|prokuratura|advokatura|notariat|mahalla
Fuqarolik huquqi asosan qanday munosabatlarni tartibga soladi?|mulkiy va shaxsiy nomulkiy munosabatlarni|jinoyat va jazoni|davlat mukofotlarini|harbiy xizmatni
Oldi-sotdi shartnomasida tomonlar kimlar?|sotuvchi va xaridor|ijarachi va sud|ish beruvchi va xodim|vasiy va homiy
O‘g‘rilik qaysi huquq sohasi bo‘yicha javobgarlikka olib keladi?|jinoyat huquqi|oila huquqi|xalqaro huquq|mehnat huquqi
O‘zbekiston BMTga qachon a’zo bo‘lgan?|1992-yil 2-martda|1991-yil 1-sentyabrda|1993-yil 8-dekabrda|1995-yil 24-oktyabrda
O‘zbekistonda o‘lim jazosi qachondan bekor qilingan?|2008-yil 1-yanvardan|1995-yil 1-yanvardan|2012-yil 1-yanvardan|2017-yil 1-yanvardan
14 yoshga to‘lmagan bola mustaqil ravishda qanday bitim tuza oladi?|mayda maishiy bitim|uy sotish|kredit olish|mashina sotib olish
Soliq nima?|davlat budjetiga majburiy to‘lov|ixtiyoriy sovg‘a|bank foizi|sug‘urta mukofoti
Prezidentlikka saylanish uchun eng kam yosh necha?|35|25|30|40
''')
L['610'] = T('''
Mehnat shartnomasi kimlar o‘rtasida tuziladi?|xodim va ish beruvchi|sotuvchi va xaridor|ota-ona va maktab|sud va prokuror
Yangi Mehnat kodeksi qachondan kuchga kirgan?|2023-yil 30-apreldan|2019-yil 1-yanvardan|2021-yil 1-sentyabrdan|2025-yil 1-yanvardan
Oila huquqiga ko‘ra nikoh qayerda qayd etiladi?|FHDY organida|sudda|bankda|soliq idorasida
Voyaga yetmagan bolalarga ta’minot uchun to‘lanadigan mablag‘ nima deb ataladi?|aliment|pensiya|stipendiya|dividend
Meros qoldirishning ikki asosi qaysi?|vasiyat va qonun|sud va referendum|shartnoma va farmon|soliq va jarima
Jinoyat sodir etganlik uchun javobgarlik qaysi kodeksda belgilangan?|Jinoyat kodeksida|Fuqarolik kodeksida|Oila kodeksida|Soliq kodeksida
Jazo tayinlash vakolati kimda?|sudda|tergovchida|prokurorda|hokimda
Huquqiy davlatning asosiy belgisi qaysi?|qonun ustuvorligi|yagona hokimiyat|senzura|meros hokimiyat
Hokimiyatlar bo‘linishi prinsipi bo‘yicha tarmoqlar qaysilar?|qonun chiqaruvchi, ijro etuvchi, sud|harbiy, diniy, sud|markaziy, viloyat, tuman|saylov, soliq, bank
Deputatlar kim tomonidan saylanadi?|fuqarolar|Vazirlar Mahkamasi|sudyalar|hokimlar
Hukumat boshlig‘i kim?|Bosh vazir|Senat raisi|Qonunchilik palatasi spikeri|Bosh prokuror
Senat a’zolarining asosiy qismi qanday shakllanadi?|mahalliy Kengashlar deputatlari orasidan saylanadi|umumxalq ovozi bilan|sud tomonidan tayinlanadi|qur’a tashlanadi
Senat a’zolari orasidan Prezident tayinlaydiganlari necha kishi?|9|16|25|5
Emansipatsiya nima?|16 yoshga to‘lgan shaxsning to‘liq muomala layoqatli deb e’lon qilinishi|nikohdan ajralish|fuqarolikdan chiqish|jazodan ozod qilish
14 yoshga to‘lmagan yetim bolaga nima tayinlanadi?|vasiy|homiy|advokat|notarius
14–18 yoshdagi yetim bolaga nima tayinlanadi?|homiy|vasiy|ijrochi|kafil
Intizomiy javobgarlik qachon qo‘llanadi?|mehnat intizomi buzilganda|jinoyat sodir etilganda|shartnoma tuzilganda|saylovda qatnashilmaganda
Ish beruvchi qo‘llashi mumkin bo‘lgan intizomiy jazo turi qaysi?|hayfsan|ozodlikdan mahrum qilish|qamoq|mol-mulkni musodara qilish
Iste’molchi sifatsiz tovar olsa, qaysi huquqqa ega?|tovarni almashtirish yoki pulini qaytarib olish|sotuvchini qamash|soliqdan ozod bo‘lish|hech qanday huquqqa ega emas
Mualliflik huquqi nimani himoya qiladi?|ilm-fan, adabiyot va san’at asarlarini|yer osti boyliklarini|davlat chegarasini|bank omonatini
Korrupsiyaga qarshi kurashishga oid asosiy qonun qachon qabul qilingan?|2017-yilda|1999-yilda|2005-yilda|2023-yilda
Ma’muriy huquqbuzarlik uchun ko‘p qo‘llanadigan jazo qaysi?|jarima|ozodlikdan mahrum qilish|umrbod qamoq|sudlanganlik
Shaxsni sud qarorisiz necha soatdan ortiq ushlab turish mumkin emas (Konstitutsiya)?|48|72|24|96
Sud sanksiyasi bilan qamoqqa olish instituti (Xabeas korpus) qachondan joriy etilgan?|2008-yildan|1992-yildan|2017-yildan|2023-yildan
Konstitutsiyaga ko‘ra yer kimning mulki bo‘lishi mumkin?|umummilliy boylik bo‘lib, qonunda nazarda tutilgan tartibda xususiy mulk bo‘lishi mumkin|faqat xorijliklarning|faqat diniy tashkilotlarning|hech kimning emas
Xalqaro huquqning asosiy subyekti kim?|davlatlar|oilalar|maktablar|do‘konlar
Fuqaroligi bo‘lmagan shaxs qanday ataladi?|apatrid|bipatrid|repatriant|migrant
Ikki fuqarolikka ega shaxs qanday ataladi?|bipatrid|apatrid|deportant|rezident
Bir davlatdan boshqasiga jinoyatchini topshirish nima deyiladi?|ekstraditsiya|deportatsiya|amnistiya|denonsatsiya
Jazodan ozod etish to‘g‘risida Senat qabul qiladigan akt qaysi?|amnistiya|afv|reabilitatsiya|sanksiya
''')
L['611'] = T('''
Huquq manbai hisoblanmaydigan javobni toping.|mish-mish|normativ-huquqiy akt|huquqiy odat|xalqaro shartnoma
Huquqiy munosabat unsurlariga nimalar kiradi?|subyekt, obyekt, mazmun|sud, jazo, jarima|bayroq, gerb, madhiya|saylov, partiya, referendum
Huquqbuzarlik tarkibiga kirmaydigan unsurni toping.|taqdirlash|obyekt|subyekt|subyektiv tomon
Aybning ikki shakli qaysi?|qasd va ehtiyotsizlik|jazo va mukofot|huquq va burch|da’vo va hukm
Qonunning orqaga qaytish kuchi qachon bo‘ladi?|javobgarlikni yengillashtirsa yoki bekor qilsa|javobgarlikni og‘irlashtirsa|har doim|soliqni oshirsa
Sanksiya huquq normasining qaysi qismi?|buzilganda qo‘llanadigan ta’sir chorasi|qoida qo‘llanadigan sharoit|xulq-atvor qoidasi|normaning nomi
Gipoteza nima?|normaning qo‘llanish sharoitini ko‘rsatuvchi qismi|jazo qismi|muqaddima|ilova
Dispozitsiya nima?|xulq-atvor qoidasini belgilovchi qism|jazo turi|sud xarajati|qonun sanasi
Qonun loyihasi qonunga aylanishi uchun oxirgi bosqichlar qaysi?|Prezident imzolashi va e’lon qilinishi|hokim tasdiqlashi|prokuror ruxsati|sud qarori
Qonunchilik tashabbusi huquqiga ega subyektni toping.|Prezident|oddiy korxona|xorijiy elchi|maktab direktori
Konstitutsiyaga o‘zgartirish kimlar tomonidan kiritiladi?|Oliy Majlis yoki referendum orqali|Vazirlar Mahkamasi qarori bilan|Oliy sud hukmi bilan|hokimlar yig‘ini bilan
Da’vo muddatining umumiy muddati Fuqarolik kodeksiga ko‘ra necha yil?|3 yil|1 yil|5 yil|10 yil
Merosni qabul qilish muddati necha oy?|6 oy|1 oy|3 oy|12 oy
Qonun bo‘yicha birinchi navbatdagi vorislar kimlar?|bolalar, er (xotin), ota-ona|aka-uka va opa-singillar|amaki va tog‘alar|jiyanlar
Mehnatning normal haftalik vaqti necha soatdan oshmasligi kerak?|40 soat|36 soat|48 soat|60 soat
Sinov muddati kimga belgilanmaydi?|18 yoshga to‘lmaganlarga|30 yoshdagi mutaxassisga|tajribali haydovchiga|yangi buxgalterga
Mulk huquqining tarkibiy vakolatlari qaysilar?|egalik qilish, foydalanish, tasarruf etish|saylash, saylanish, ovoz berish|tergov, sud, ijro|nikoh, ajralish, meros
Yuridik shaxsning belgisi qaysi?|alohida mol-mulkka va o‘z nomidan javobgarlikka ega bo‘lishi|faqat bitta kishidan iboratligi|ro‘yxatdan o‘tmasligi|nomi yo‘qligi
Huquqiy layoqat qachon vujudga keladi?|shaxs tug‘ilgan paytdan|16 yoshdan|18 yoshdan|pasport olgach
Fuqaro qaysi asosda sud tomonidan muomalaga layoqatsiz deb topilishi mumkin?|ruhiy buzilishi oqibatida o‘z harakatini anglay olmasa|qarzdor bo‘lsa|ishsiz bo‘lsa|saylovga bormasa
Zaruriy mudofaa nima?|tajovuzdan himoyalanish chog‘ida tajovuzkorga zarar yetkazish (me’yorida)|qasos olish|o‘zboshimchalik bilan jazolash|sud hukmini bajarmaslik
Huquqiy tizimlardan sud pretsedenti asosiy manba bo‘lgani qaysi?|anglo-sakson|roman-german|diniy|an’anaviy
Sharl Lui Monteskyo qaysi g‘oyani asoslagan?|hokimiyatlar bo‘linishi|sinfiy kurash|mutlaq monarxiya|davlatsiz jamiyat
BMT Xavfsizlik Kengashining nechta doimiy a’zosi bor?|5|10|15|7
Xalqaro sud qaysi shaharda joylashgan?|Gaagada|Jenevada|Nyu-Yorkda|Parijda
Ratifikatsiya nima?|xalqaro shartnomani oliy davlat organi tomonidan tasdiqlash|shartnomani bekor qilish|elchini chaqirib olish|chegarani yopish
O‘zbekistonda xalqaro shartnomalarni ratifikatsiya qilish kimning vakolatida?|Oliy Majlis palatalarining|hokimlarning|Oliy sudning|mahallalarning
Sud hukmi qonuniy kuchga kirgach, shaxsni afv etish kimning vakolatida?|Prezident|Bosh prokuror|Adliya vaziri|hokim
Konstitutsiyaga ko‘ra fuqarolarning majburiy bo‘lmagan harakatini toping.|siyosiy partiyaga a’zo bo‘lish|soliq to‘lash|Vatanni himoya qilish|qonunlarga rioya qilish
«Miranda qoidasi» mazmuniga mos qoida qaysi?|ushlangan shaxsga huquqlari va ushlash asosi tushuntiriladi|shaxs o‘ziga qarshi ko‘rsatma berishga majbur|advokatga ruxsat yo‘q|sud yopiq va hukmsiz o‘tadi
''')
