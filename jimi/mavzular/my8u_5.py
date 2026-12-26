from qlib import Topic, PLACES, REG
TOPICS = {}

# 12-mavzu
t = Topic('y8u12', 8112); TOPICS['y8u12'] = t
t.B("XIV asr 70-yillarida Jo‘chi ulusini birlashtirishga harakat qilgan Oq O‘rda hokimi kim?", "O‘rusxon", "To‘xtamishxon", "Boyazid", "Faraj", "O‘rusxon.")
t.B("1376-yilda O‘rusxondan qochib Amir Temur huzuriga kelgan shahzoda kim?", "To‘xtamishxon", "Xizirxo‘ja", "Sham’i Jahon", "Qora Yusuf", "To‘xtamishxon.")
t.B("To‘xtamishxon qachon Ozarbayjonni egallashga harakat qildi?", "1385-yilda", "1376-yilda", "1391-yilda", "1395-yilda", "1385-yilda.")
t.B("Amir Temurning Dashti Qipchoq yurishi haqidagi bitiktosh qaysi tog‘da o‘rnatilgan?", "Ulug‘tog‘", "Hisor tog‘i", "Qoratog‘", "Nurota tog‘i", "Ulug‘tog‘ (Oltin cho‘qu).")
t.B("Ulug‘tog‘ bitiktoshi hozir qayerda saqlanadi?", "Sankt-Peterburgdagi Ermitajda", "Samarqand muzeyida", "Toshkentda", "Istanbulda", "Ermitaj muzeyida.")
t.B("Bitiktoshga ko‘ra Temurbek necha ming cherik bilan To‘xtamishga qarshi yurgan?", "uch yuz ming", "yuz ming", "to‘qson ikki ming", "ikki yuz ming", "300 ming cherik.")
t.B("1391-yilda Amir Temur To‘xtamishxonni qaysi jangda mag‘lub etdi?", "Qunduzcha jangida", "Terek jangida", "Anqara jangida", "Loy jangida", "Qunduzcha jangida.")
t.B("1395-yil aprelda To‘xtamishxon qaysi daryo bo‘yida yengildi?", "Terek", "Volga", "Dnepr", "Sirdaryo", "Terek daryosi bo‘yida.")
t.B("Oltin O‘rdaning poytaxti qaysi shahar edi?", "Saroy Berka", "Ashtarxon", "Azoq", "Bulg‘or", "Saroy Berka.")
t.B("Amir Temurning Hindistonga yurishi qaysi yillarga to‘g‘ri keladi?", "1398–1399", "1392–1396", "1386–1388", "1402–1404", "1398–1399.")
t.B("Amir Temur Hindistonga necha ming askar bilan yurish qildi?", "92 ming", "200 ming", "300 ming", "400 ming", "92 ming.")
t.B("Dehli jangida filni haydab kelib qahramonlik ko‘rsatgan 16 yashar shahzoda kim?", "Xalil Sulton", "Muhammad Sulton", "Ulug‘bek", "Shohrux", "Xalil Sulton.")
t.B("Hindiston yurishidan keyin Samarqandda qanday inshoot qurildi?", "jome masjidi (Masjidi jum’a)", "rasadxona", "madrasa", "maqbara", "Jome masjidi – 480 ustunli.")
t.B("Boyazidga qanday laqab berilgan?", "«Yildirim» – chaqmoq", "«Sohibqiron»", "«Qonuniy»", "«Fotih»", "«Yildirim».")
t.B("1396-yilda Boyazid qayerda Yevropa qo‘shinini tor-mor etdi?", "Nikopol yaqinida", "Kosovoda", "Anqarada", "Konstantinopolda", "Nikopol yaqinida.")
t.B("Misr mamluklar sultoni Barquqdan keyin taxtga kim o‘tirdi?", "o‘g‘li Faraj", "Boyazid", "Qora Yusuf", "Sulton Ahmad jaloyir", "O‘g‘li Faraj.")
t.B("Anqara jangi qachon bo‘ldi?", "1402-yil 20-iyulda", "1400-yil dekabrida", "1395-yil aprelda", "1404-yil 27-noyabrda", "1402-yil 20-iyul.")
t.B("Boyazid vafotidan keyin Amir Temur Usmoniylar taxtini kimga topshirdi?", "Boyazidning o‘g‘li Musoga", "Farajga", "Qora Yusufga", "Muhammad Sultonga", "O‘g‘li Musoga.")
t.B("Amir Temur Xitoyga yurishni qachon boshladi?", "1404-yil 27-noyabrda", "1402-yil 20-iyulda", "1398-yil mayda", "1405-yil 18-fevralda", "1404-yil 27-noyabr, 200 ming qo‘shin bilan.")
t.B("Amir Temurni davolagan mohir tabib kim?", "Mavlono Fayzulloh Tabriziy", "Ibn Sino", "Ulug‘bek", "Klavixo", "Mavlono Fayzulloh Tabriziy.")
t.NAT("To‘xtamishxon Amir Temur yordami bilan hokimiyatni egallab, keyin uni unutdi.", "1385-yilda Ozarbayjonga hujum qilib, Temur bilan urushlar boshlandi", "u Temurga sodiq vassal bo‘ldi", "u Misrga qochdi", "u Samarqandni egalladi", "Urushlar boshlandi.")
t.NAT("To‘xtamishxon qo‘shini Terekda tor-mor etilib, Saroy Berka egallandi.", "xalqaro savdo yo‘llari yana janubga, an’anaviy o‘zanlariga qaytarildi", "savdo yo‘llari shimolga ko‘chdi", "Oltin O‘rda kuchaydi", "Temur davlati zaiflashdi", "Savdo yo‘llari janubga qaytdi.")
t.NAT("Terek bo‘yida Amir Temur ayollarga dubulg‘a kiydirib, erkaklarni olib, lashkargohni tark etdi.", "Temur qo‘shini tunda daryodan kechib o‘tib, dushman ortidan chiqdi", "Temur qo‘shini qurshovda qoldi", "To‘xtamish hiylani payqab qoldi", "jang bo‘lmadi", "Harbiy hiyla muvaffaqiyati.")
t.NAT("Misr sultoni Temur elchilarini hibsga oldi va xiyonatkorona hujum qildi.", "1400-yil kuzida Temur Suriyaning ko‘plab shaharlarini, jumladan Halabni egalladi", "Temur Misrga bo‘ysundi", "Temur Samarqandga qaytdi", "Faraj Samarqandni egalladi", "Suriya egallandi.")
t.NAT("Anqara jangida Boyazid asirga olindi.", "Amir Temur unga yaxshi muomala qilib, Usmoniylar davlatini Yevropa oldida himoya devori sifatida saqlab qoldi", "Usmoniylar davlati tugatildi", "Boyazid qatl etildi", "Temur Konstantinopolni egalladi", "Himoya devori sifatida saqlandi.")
t.TF("Ulug‘tog‘ bitiktoshi turkiy yozuvda bitilgan.", True, "To‘g‘ri.")
t.TF("Amir Temur Anqara jangidan keyin Usmoniylar davlatini butunlay tugatgan.", False, "Noto‘g‘ri: uni o‘z davlatidan kuchsiz, ammo Yevropa davlatlaridan qudratliroq holatda qoldirgan.")
t.TF4([("1389-yilda Murod I Kosovoda serblarga qarshi jangda halok bo‘lgan.", True), ("Dehli sultoni jangga 120 fil bilan kirgan.", True),
       ("1403-yil mart oyida valiahd Muhammad Sulton Qorabog‘da vafot etgan.", True), ("Klavixo ma’lumotiga ko‘ra Xitoy elchilari Samarqandda eng yuqori o‘ringa o‘tqazilgan.", False)],
      "4-noto‘g‘ri: Temur buyrug‘i bilan ular quyiroqqa o‘tqazilgan.")
t.MUL([("Amir Temurga qarshi Misr–Usmoniy–Oltin O‘rda ittifoqi tuzilgan.", True),
       ("Masjid qurilishida Hindistondan keltirilgan 95 ta fildan foydalanilgan.", True),
       ("Amir Temur Xitoy imperatoriga doimiy boj to‘lashga rozi bo‘lgan.", False)],
      "III noto‘g‘ri: bu talab Xitoyga yurishga sabab bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Qunduzcha jangi", "Terek jangi", "Dehli jangi", "Anqara jangi", "Xitoyga yurishning boshlanishi", "Amir Temurning vafoti"],
      "1391 → 1395 → 1398 → 1402 → 1404 → 1405.")
t.MATCH("Hukmdorlarni Amir Temur bilan munosabati bilan moslashtiring.", ["To‘xtamishxon", "Boyazid Yildirim", "Faraj", "Sulton Mahmudxon (Dehli)"],
        ["Terek bo‘yida yengilgan Oltin O‘rda xoni", "Anqara jangida asir olingan Usmoniylar sultoni", "Temur elchilarini hibsga olgan Misr sultoni", "1398-yil dekabrda yengilgan Dehli sultoni", "Xitoy imperatori"], 'abcd',
        "To‘xtamish – Terek; Boyazid – Anqara; Faraj – Misr; Mahmudxon – Dehli.")
t.VENN("Terek jangi", "Anqara jangi",
       [("To‘xtamishxonga qarshi", 1), ("ayollarni jangchi qiyofasida qoldirish hiylasi", 1),
        ("Boyazid asirga olingan", 2), ("1402-yil 20-iyul", 2),
        ("Amir Temur g‘alabasi", 3)],
       "Ikkalasida Amir Temur g‘alaba qozongan.")
t.MAPN('saljuq', ['Anqara', 'Damashq', 'Bag‘dod', 'Tabriz'], "1402-yil 20-iyulda Amir Temur Boyazid Yildirimni yenggan jang bo‘lgan joy xaritada qaysi raqamda?",
       "Anqara.")

# 13-mavzu. Tashqi siyosat
t = Topic('y8u13', 8113); TOPICS['y8u13'] = t
t.B("Amir Temur qaysi Yevropa davlatlariga elchilar yuborib, savdo aloqalarini yo‘lga qo‘ydi?", "Fransiya va Ispaniya", "Rossiya va Polsha", "Germaniya va Italiya", "Gollandiya va Daniya", "Fransiya va Ispaniya (Angliya bilan ham yozishgan).")
t.B("Anqara g‘alabasidan keyin Konstantinopol qamali necha yilga to‘xtadi?", "ellik yilga", "o‘n yilga", "yuz yilga", "besh yilga", "Ellik yilga.")
t.B("Ba’zi yevropaliklar Amir Temurni qanday deb ulug‘lagan?", "«Yevropaning xaloskori»", "«Sharq hukmdori»", "«Yildirim»", "«Ikkinchi muallim»", "«Yevropaning xaloskori».")
t.B("Amir Temur 1402-yil yozida qaysi Fransiya qiroliga maktub yo‘lladi?", "Karl VI", "Lyudovik XI", "Filipp IV", "Genrix IV", "Karl VI.")
t.B("Amir Temur elchilari Parijga qachon yetib bordi?", "1403-yil mayda", "1402-yil yozida", "1404-yilda", "1405-yilda", "1403-yil may.")
t.B("Karl VI Amir Temurga javob maktubini qachon yo‘lladi?", "1403-yil 15-iyunda", "1402-yil 20-iyulda", "1404-yil 27-noyabrda", "1403-yil 9-martda", "1403-yil 15-iyun.")
t.B("Amir Temur qaysi Angliya qiroliga maktub yo‘llagan?", "Genrix IV", "Karl VI", "Genrix III", "Richard II", "Genrix IV.")
t.B("G‘arbda «katolik oqimining homiysi» sifatida shuhrat qozongan temuriy shahzoda kim?", "Mironshoh", "Shohrux", "Umarshayx", "Muhammad Sulton", "Mironshoh.")
t.B("Kastiliya (Ispaniya) qiroli kim edi?", "Genrix III", "Karl VI", "Genrix IV", "Ferdinand", "Genrix III.")
t.B("Amir Temur Ispaniyaga kimni elchi qilib yubordi?", "Muhammadqozini", "Klavixoni", "Mironshohni", "Hoji Sayfiddinni", "Muhammadqozini.")
t.B("Ispaniya elchilari Samarqandda qachon qabul qilindi?", "1404-yilda", "1402-yilda", "1403-yilda", "1405-yilda", "1404-yilda.")
t.B("Klavixoning kundaligi qaysi nomlarda nashr qilingan?", "«Buyuk Temur tarixi», «Samarqandga sayohat kundaligi»", "«Zafarnoma»", "«Temur tuzuklari»", "«Tarixi jahongusho»", "«Buyuk Temur tarixi», «Temur qarorgohi», «Samarqandga sayohat kundaligi».")
t.B("Samarqand atrofidagi qishloqlarga qaysi shaharlar nomi berilgan?", "Dimishq, Misr, Bag‘dod, Sultoniya, Sheroz", "Parij, London, Rim", "Pekin, Dehli, Kobul", "Moskva, Kiyev, Novgorod", "Dimishq, Misr, Bag‘dod, Sultoniya, Sheroz.")
t.B("Klavixo ma’lumotiga ko‘ra Xitoy poytaxti Xonbaliqdan necha tuyalik karvon kelgan?", "800", "100", "95", "1000", "800 tuyalik karvon.")
t.NAT("Amir Temur Boyazidni yengdi, ammo Turkiyani mustamlakaga aylantirmadi.", "Usmoniylar Yevropaga qarshi g‘azotni to‘xtatib, Nikopol asirlari ozod qilindi", "Turkiya Temur noiblari qo‘liga o‘tdi", "Usmoniylar Samarqandni egalladi", "Yevropa Turkiyani bosib oldi", "Sharq va G‘arb o‘rtasida tinchlik.")
t.NAT("Anqara g‘alabasi butun dunyoni qoyil qoldirdi.", "Angliya, Fransiya, Ispaniya qirollari Temurni tabrikladi", "Yevropa Temurga urush e’lon qildi", "savdo yo‘llari yopildi", "Ipak yo‘li butunlay unutildi", "Qirollar tabrikladi.")
t.NAT("Amir Temur Ipak yo‘lida savdo karvonlari xavfsizligini ta’minladi.", "Sharq bilan G‘arb o‘rtasida savdo va elchilik aloqalari kengaydi", "savdo to‘xtadi", "karvonlar talana boshladi", "Samarqand savdodan chetda qoldi", "Aloqalar kengaydi.")
t.NAT("Amir Temur Xitoy yurishiga otlandi.", "Ispaniya elchilari ham Samarqanddan jo‘natib yuborildi", "Ispaniya elchilari Xitoyga borishdi", "elchilar Samarqandda yashab qolishdi", "elchilar qamoqqa olindi", "Elchilar jo‘natildi.")
t.TF("Fransiya qiroli Amir Temurning erkin savdo takliflarini mamnuniyat bilan qabul qilgan.", True, "To‘g‘ri.")
t.TF("XV asrda Amerika va Avstraliya allaqachon kashf etilgan edi.", False, "Noto‘g‘ri: ular hali kashf etilmagan edi.")
t.TF4([("Samarqandga Hind va Sinddan yoqut, olmos keltirilgan.", True), ("Xitoydan atlas, choy, mushk keltirilgan.", True),
       ("Jerar Valter va Marsel Brion Temurni «XV asr taqdirini hal qilgan inson» deb atagan.", True), ("Amir Temur Turkiyaga o‘z o‘g‘lini podsho qilib qo‘ygan.", False)],
      "4-noto‘g‘ri: Turkiya boshqaruvi Usmoniylar sulolasida qoldirilgan.")
t.MUL([("Mironshoh G‘arbiy Eron, Iroq, Ozarbayjon, Armaniston mulklari hokimi edi.", True),
       ("1402-yil bahorida Ispaniya elchilari Temurning Kichik Osiyodagi qarorgohiga keldi.", True),
       ("Ispaniya elchilariga Klavixo birinchi safardayoq boshchilik qilgan.", False)],
      "III noto‘g‘ri: Klavixo ikkinchi elchilik guruhiga tayinlangan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Ispaniya elchilari Kichik Osiyoga keldi", "Temur Karl VI va Genrix IVga maktub yo‘lladi", "Temur elchilari Parijga yetib bordi", "Klavixo Samarqandda qabul qilindi"],
      "1402-y. bahor → 1402-y. yoz → 1403-y. may → 1404.")
t.MATCH("Hukmdorlarni davlatlari bilan moslashtiring.", ["Karl VI", "Genrix IV", "Genrix III", "Boyazid Yildirim"],
        ["Fransiya", "Angliya", "Kastiliya (Ispaniya)", "Usmoniylar", "Misr"], 'abcd',
        "Karl VI – Fransiya; Genrix IV – Angliya; Genrix III – Kastiliya; Boyazid – Usmoniylar.")
t.VENN("Fransiya bilan aloqalar", "Ispaniya bilan aloqalar",
       [("Karl VI ning 1403-yil 15-iyundagi javob maktubi", 1), ("elchilar Parijga 1403-yil mayda yetgan", 1),
        ("Klavixo elchiligi", 2), ("Muhammadqozi elchi qilib yuborilgan", 2),
        ("savdo va diplomatik aloqalar o‘rnatilgan", 3)],
       "Ikkalasi bilan savdo-diplomatik aloqalar o‘rnatilgan.")
t.MAPN('europe', ['Parij', 'London', 'Istanbul', 'Ispaniya'], "Amir Temur elchilari 1403-yil mayda yetib borgan Fransiya poytaxti xaritada qaysi raqamda?",
       "Parij.")

# 14-mavzu. Qo'shin tuzilishi
t = Topic('y8u14', 8114); TOPICS['y8u14'] = t
t.B("Amir Temur qo‘shinining yuragi va qo‘mondonlik o‘zagini qaysi urug‘ vakillari tashkil etgan?", "barlos", "qipchoq", "qang‘li", "jaloyir", "Barlos urug‘i.")
t.B("Saroy va devonni urush-tinchlikdan qat’i nazar necha ming askar qo‘riqlagan?", "o‘n ikki ming", "ming", "to‘rt ming", "yigirma ming", "12 ming askar.")
t.B("Qo‘shinning o‘ng qanoti qanday atalgan?", "barong‘or", "javong‘or", "hirovul", "qalb", "Barong‘or.")
t.B("Qo‘shinning chap qanoti qanday atalgan?", "javong‘or", "barong‘or", "qanbul", "izofa", "Javong‘or.")
t.B("Avangard (oldingi qism) qanday atalgan?", "hirovul", "izofa", "qanbul", "qalb", "Hirovul.")
t.B("Zaxira qism qanday atalgan?", "izofa", "hirovul", "manglay", "ug‘ruq", "Izofa.")
t.B("Amir Temur qo‘shinni jang maydonida nechta qo‘l (korpus)ga bo‘lib joylashtirgan?", "yettita", "to‘rtta", "beshta", "o‘nta", "Yettita.")
t.B("Qo‘shinga necha nafar amir rahbar etib tayinlangan?", "313", "100", "1000", "40", "313 nafar.")
t.B("Hukmdorning qo‘shin to‘plash haqidagi maxsus farmoni qanday atalgan?", "tunkal", "yorliq", "ulufa", "o‘ron", "Tunkal.")
t.B("Tunkalni tegishli joylarga yetkazgan bosh qo‘mondon yordamchisi kim?", "tavochi", "dorug‘a", "mirshab", "kutvol", "Tavochi.")
t.B("Davlat maoshi qanday atalgan?", "ulufa", "tunkal", "ug‘ruq", "o‘ron", "Ulufa.")
t.B("Oddiy sipohiyning maoshi nimaning bahosida bo‘lgan?", "u mingan otning", "bir chodirning", "qilichning", "bir qop bug‘doyning", "U mingan otning bahosida.")
t.B("O‘nboshilar maoshi oddiy sipohiydan necha barobar ortiq bo‘lgan?", "o‘n barobar", "ikki barobar", "uch barobar", "besh barobar", "O‘n barobar.")
t.B("Amir Temur qo‘shinida to‘plar qanday atalgan?", "ra’d", "manjaniq", "naftandoz", "arrada", "Ra’d (arabcha «momaqaldiroq»).")
t.B("Amir Temur to‘plarni ilk marta qachon jangga solgan?", "1379-yilda Urganch qamalida", "1402-yilda Anqarada", "1395-yilda Terekda", "1381-yilda Hirotda", "1379-yil, Urganch qamali.")
t.B("1392-yilda Binokat o‘rnida qayta qurilgan qo‘rg‘on qanday nomlangan?", "Shohruxiya", "Sultoniya", "Dilkusho", "Ko‘ksaroy", "Shohruxiya.")
t.B("Boburning ma’lumotiga ko‘ra Samarqand istehkom devorining uzunligi qancha edi?", "10 600 qadam", "4,5 metr", "1000 qadam", "313 qadam", "10 600 qadam.")
t.B("Yurish vaqtida har bir bo‘linmaning paroli qanday atalgan?", "o‘ron", "tunkal", "savqul jaysh", "ulufa", "O‘ron.")
t.B("Qo‘shin ortidan boruvchi og‘ir karvon qanday atalgan?", "ug‘ruq", "izofa", "manglay", "hirovul", "Ug‘ruq.")
t.NAT("Oddiy askar qilich chopib bahodirlik ko‘rsatsa,", "unga qimmatbaho kamar, qilich va ot berilib, o‘nboshilikka ko‘tarilgan", "u jazolangan", "u qo‘shindan chiqarilgan", "u soliqdan ozod qilingan", "O‘nboshilikka ko‘tarilgan.")
t.NAT("Sipohiy urush vaqtida xatoga yo‘l qo‘ysa,", "uning maoshi o‘ndan birga kamaytirilgan", "u qatl etilgan", "u mukofotlangan", "uning maoshi oshirilgan", "Maoshi kamaytirilgan.")
t.NAT("Amir Temur dushmanni jangga chaqirish uchun o‘zini zaif qilib ko‘rsatardi.", "bu strategik hiyla – savqul jaysh ko‘p hollarda samara bergan", "dushman doim chekingan", "Temur doim yengilgan", "jang bo‘lmagan", "Savqul jaysh.")
t.NAT("Amir Temur o‘tochar qurol – to‘pni qo‘shinga olib kirdi.", "naftandoz va manjaniqlarning o‘rnini to‘plar egalladi", "to‘plar taqiqlandi", "qamal san’ati yo‘qoldi", "otliqlar yo‘q bo‘ldi", "To‘plar.")
t.TF("Amir Temur qo‘shinida ayollardan tuzilgan bo‘linmalar ham bo‘lgan.", True, "To‘g‘ri.")
t.TF("Amir Temur qo‘shiniga shahar va qishloqlarni talon-toroj qilishga ruxsat bergan.", False, "Noto‘g‘ri: u bunga izn bermagan.")
t.TF4([("Oddiy askarlardan har 18 kishi bitta chodir olishi shart edi.", True), ("Har bir oddiy askarda 2 ta ot bo‘lishi kerak edi.", True),
       ("Samarqanddagi yangi devor qalinligi 4,5 metr bo‘lgan.", True), ("Amir Temur qo‘shinida faqat bir xil tilda so‘zlashuvchilar xizmat qilgan.", False)],
      "4-noto‘g‘ri: turli tillarda so‘zlashuvchi qavmlar xizmat qilgan.")
t.MUL([("Amir Temur qo‘shinni o‘nlik, yuzlik, minglik va tumanlarga bo‘lgan.", True),
       ("Tog‘larda jang qilish uchun maxsus piyoda bo‘linmalar tuzilgan.", True),
       ("Jangda olingan o‘lja to‘liq hukmdor xazinasiga topshirilgan.", False)],
      "III noto‘g‘ri: o‘lja hukmdor xazinasi va lashkar orasida ikkiga bo‘lingan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["to‘plarning Urganch qamalida ilk qo‘llanishi", "Shohruxiya qo‘rg‘onining qurilishi", "Anqara jangi"],
      "1379 → 1392 → 1402.")
t.MATCH("Qo‘shin qismlarini nomlari bilan moslashtiring.", ["hirovul", "barong‘or", "javong‘or", "izofa"],
        ["avangard", "o‘ng qanot", "chap qanot", "zaxira", "qo‘shin ortidagi karvon"], 'abcd',
        "Hirovul – avangard; barong‘or – o‘ng; javong‘or – chap; izofa – zaxira.")
t.VENN("O‘nboshi", "Yuzboshi",
       [("maoshi sipohiydan 10 barobar ko‘p", 1), ("beshta ot olib yurgan", 1),
        ("maoshi o‘nboshidan 2 barobar ko‘p", 2), ("o‘nta ot, gurzi, zirh olib yurgan", 2),
        ("Amir Temur qo‘shinidagi harbiy mansab", 3)],
       "Ikkalasi qo‘shindagi harbiy mansablar.")
t.MAPN('ca', ['Ko‘hna Urganch', 'Samarqand', 'Toshkent', 'Balx'], "1379-yilda Amir Temur to‘plarni ilk bor qo‘llagan qamal qilingan shahar xaritada qaysi raqamda?",
       "Urganch.")
