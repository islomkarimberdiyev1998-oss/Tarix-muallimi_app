from qlib import Topic, PLACES, REG
TOPICS = {}

# 22-mavzu. Ikkinchi Renessans
t = Topic('y8u22', 8122); TOPICS['y8u22'] = t
t.B("«Renessans» so‘zi qaysi tildan olingan?", "fransuzcha", "arabcha", "lotincha", "inglizcha", "Fransuzcha – «qayta tug‘ilish», «uyg‘onish».")
t.B("Temuriylar renessansi qaysi asrlarni qamrab oladi?", "XIV–XV asrlarni", "IX–XII asrlarni", "XVI–XVII asrlarni", "XII–XIII asrlarni", "XIV–XV asrlar.")
t.B("Shohrux Mirzoning ilm-fan homiysi bo‘lgan rafiqasi kim?", "Gavharshodbegim", "Saroymulkxonim", "Feruzabegim", "Tukal xonim", "Gavharshodbegim.")
t.B("Oqsaroy peshtoqiga qanday hikmatli so‘zlar yozdirilgan?", "«Adolat davlatning asosi va hukmdorlar shioridir»", "«Kuch adolatdadir»", "«Ilm olmoq farzdir»", "«Rosti rusti»", "«Adolat davlatning asosi va hukmdorlar shioridir».")
t.B("Temuriylar davrida madrasada ta’lim jami o‘rtacha necha yil davom etgan?", "8 yil", "4 yil", "12 yil", "3 yil", "8 yil (2+3+3).")
t.B("Ma’ruzalar necha nafar talabadan iborat guruhlarga o‘qilgan?", "yetmish", "o‘n besh", "yuz", "o‘ttiz", "Yetmish nafar; amaliy darslar 10–15 nafar bilan.")
t.B("Samarqanddagi «Dor ush-shifo» kasalxonasiga kim rahbarlik qilgan?", "Mir Sayyid Sharif Sheroziy", "Burhoniddin Nafis", "Tojiddin Hakim", "Fayzulloh Tabriziy", "Mir Sayyid Sharif Sheroziy.")
t.B("Amir Temur hakimlar, tabiblar, munajjimlar va muhandislarni nechanchi toifaga kiritgan?", "sakkizinchi", "birinchi", "o‘n ikkinchi", "beshinchi", "Sakkizinchi toifa.")
t.B("Go‘ri Amir maqbarasidagi daxmalar qachon ochilib ko‘rilgan?", "1941-yil 18-iyunda", "1996-yilda", "1913-yilda", "1449-yilda", "1941-yil 18-iyun.")
t.B("Ulug‘bek Samarqand shifoxonasiga qayerdan tabib Burhoniddin Nafisni taklif etgan?", "Kirmondan", "Hirotdan", "Bag‘doddan", "Tabrizdan", "Eronning Kirmon shahridan.")
t.B("Burhoniddin Nafisning tibbiy asari qaysi?", "«Dori tayyorlash san’ati»", "«Tib qonunlari»", "«Saydana»", "«Mahbub ul-qulub»", "«Dori tayyorlash san’ati».")
t.B("Ko‘z kataraktasini jarrohlik yo‘li bilan davolagan Ulug‘bek davri jarrohi kim?", "Tojiddin Hakim", "Burhoniddin Nafis", "Mir Sayyid Sharif", "Ali Qushchi", "Tojiddin Hakim.")
t.B("Navoiy Ibn Sinoni qanday atagan?", "«aql-idrok va tafakkur ramzi»", "«Shayx ar-rais»", "«Ikkinchi muallim»", "«Hadis sultoni»", "«Aql-idrok va tafakkur ramzi».")
t.B("Navoiyning tibbiyot haqidagi fikrlari asosan qaysi asarida bayon etilgan?", "«Mahbub ul-qulub»", "«Xamsa»", "«Majolis un-nafois»", "«Hiloliya»", "«Mahbub ul-qulub».")
t.B("Yerning aylanishini asoslash uchun empirik dalillar keltirgan olim kim?", "Ali Qushchi", "Qozizoda Rumiy", "G‘iyosiddin Koshiy", "Ulug‘bek", "Ali Qushchi.")
t.NAT("Amir Temur buyrug‘i bilan madrasalarda dunyoviy ilmlar ham o‘qitila boshlandi.", "madrasalar yirik ilmiy markazlar va ma’rifat o‘choqlariga aylandi", "madrasalar yopildi", "faqat diniy ilmlar qoldi", "talabalar soni kamaydi", "Ilmiy markazlar.")
t.NAT("Har bir madrasaga vaqf yer-mulklari ajratildi.", "daromadlar mudarris maoshi, kutubxona ta’minoti va ta’mirlash uchun yetarli bo‘ldi", "madrasalar soliqqa tortildi", "mudarrislar maoshsiz qoldi", "madrasalar sotib yuborildi", "Ta’minot yetarli bo‘ldi.")
t.NAT("Amir Temur kasalliklar tarqalishiga qarshi choralar ko‘rdi.", "usti yopiq suv quvurlari va yo‘llarda sardobalar qurildi", "shaharlar bo‘shatildi", "tabiblar quvildi", "suv ta’minoti to‘xtatildi", "Suv quvurlari va sardobalar.")
t.NAT("1941-yilda Go‘ri Amirdagi daxmalar ochildi.", "jasadlar mumiyolangani aniqlanib, balzamlash usuli ma’lum bo‘lgani tasdiqlandi", "daxmalar bo‘sh chiqdi", "jasadlar boshqa joyga ko‘chirildi", "hech narsa aniqlanmadi", "Mumiyolash aniqlandi.")
t.TF("Amir Temur davrida har bir shaharda shifoxona bo‘lgan.", True, "To‘g‘ri.")
t.TF("Koshiy faqat she’riyat bilan shug‘ullangan.", False, "Noto‘g‘ri: u matematika va astronomiya rivojiga katta hissa qo‘shgan.")
t.TF4([("Ta’limning quyi bosqichi ikki yil davom etgan.", True), ("Ulug‘bek madrasalarida tibbiyot, geografiya, tarix ham o‘qitilgan.", True),
       ("Ulug‘bek mudarrislarni o‘zi suhbatdan o‘tkazgan.", True), ("Navoiyning shaxsiy kutubxonasida tibbiyot kitoblari bo‘lmagan.", False)],
      "4-noto‘g‘ri: unda Ibn Sino, Abu Bakr Roziy va boshqa tabiblarning kitoblari bo‘lgan.")
t.MUL([("Hirot Sharqning yirik ilm-fan va madaniyat markazlaridan biriga aylandi.", True),
       ("Samarqand qayta qurilib, ilm-ma’rifat markaziga aylandi.", True),
       ("Chingizxon bosqini davrida ilmiy tadqiqotlar jadal rivojlangan.", False)],
      "III noto‘g‘ri: bosqin davrida ilmiy tadqiqotlar to‘xtab qolgan.")
t.CHR("Ta’lim bosqichlarini tartib bilan joylashtiring.", ["quyi bosqich (2 yil)", "o‘rta bosqich (3 yil)", "yuqori bosqich (3 yil)"],
      "Quyi → o‘rta → yuqori.")
t.MATCH("Tabiblar va olimlarni faoliyati bilan moslashtiring.", ["Mir Sayyid Sharif Sheroziy", "Burhoniddin Nafis", "Tojiddin Hakim", "Ali Qushchi"],
        ["«Dor ush-shifo» rahbari", "«Dori tayyorlash san’ati» muallifi", "kataraktani jarrohlik bilan davolagan", "Yerning aylanishiga empirik dalil keltirgan", "«Tib qonunlari» muallifi"], 'abcd',
        "Sheroziy – Dor ush-shifo; Nafis – dori; Tojiddin – katarakta; Ali Qushchi – Yer aylanishi.")
t.VENN("Diniy ilmlar", "Dunyoviy ilmlar",
       [("tafsir", 1), ("hadisshunoslik va fiqh", 1),
        ("handasa va algebra", 2), ("ilmi nujum (astronomiya)", 2),
        ("temuriylar davri madrasalarida o‘qitilgan", 3)],
       "Ikkalasi ham madrasalarda o‘qitilgan.")
t.MAPN('iranafg', ['Kirmon', 'Samarqand', 'Hirot', 'Tabriz'], "Ulug‘bek Samarqand shifoxonasi uchun tabib Burhoniddin Nafisni taklif etgan Eron shahri xaritada qaysi raqamda?",
       "Kirmon.")

# 23-mavzu. Me'morchilik
t = Topic('y8u23', 8123); TOPICS['y8u23'] = t
t.B("Temur davrida Samarqanddagi «hisor» qachon qal’a devori bilan o‘raldi?", "1371-yilda", "1380-yilda", "1404-yilda", "1420-yilda", "1371-yilda.")
t.B("Samarqand hisorining maydoni qancha bo‘lgan?", "500 gektar", "50 gektar", "25 gektar", "1000 gektar", "500 gektar.")
t.B("Hofizi Abruga ko‘ra Samarqand qanday unvon olgan?", "«Jannat ad-dunyo»", "«Qubbatul islom»", "«Madinat ar-rijol»", "«Qubbat ul-ilm val-adab»", "«Jannat ad-dunyo» – Dunyoning jannati.")
t.B("Ko‘hak tepaligidagi Cho‘pon ota maqbarasi kimning davrida qurilgan?", "Ulug‘bek", "Amir Temur", "Shohrux", "Sulton Husayn", "Ulug‘bek davrida.")
t.B("Oqsaroy qurilishi qachon boshlangan?", "1380-yil bahorida", "1371-yilda", "1404-yil avgustida", "1379-yilda", "1380-yil bahorida.")
t.B("Oqsaroy dastlab qancha balandlikda bo‘lgan?", "70 metrdan baland", "33 metr", "44 metr", "31 metr", "70 metrdan ortiq.")
t.B("Oqsaroyning hozirgacha saqlangan qismi balandligi qancha?", "38 metr", "70 metr", "22,5 metr", "50 metr", "38 metr.")
t.B("Oqsaroy gumbazli arkini bezashda qatnashgan usta kim?", "Muhammad Yusuf Tabriziy", "Tojiddin Hakim", "Iso Usturlobiy", "Mir Sayyid Sharif", "Tosh kesuvchi Muhammad Yusuf Tabriziy.")
t.B("Oqsaroy peshtoqlarida qaysi juft tasvir ramziy ma’noga ega?", "sher va quyosh", "burgut va oy", "ot va yulduz", "ajdar va qilich", "Sher va quyosh.")
t.B("Bibixonim jome masjidining balandligi qancha bo‘lgan?", "33 metr", "70 metr", "44 metr", "22 metr", "33 metr.")
t.B("Xoja Ahmad Yassaviy maqbarasi gumbazining balandligi qancha?", "44 metr", "33 metr", "70 metr", "31 metr", "44 metr, diametri 22 metr.")
t.B("G‘isht terib, imorat qaddini bino qiluvchi usta qanday atalgan?", "banno", "ustod", "naqqosh", "sangtarosh", "Banno.")
t.B("Peshtoq va toqlarga parchin qoplab pardoz beruvchi usta qanday atalgan?", "ustod", "banno", "me’mor", "kulol", "Ustod.")
t.B("Ulug‘bek davri binolari bezagiga qanday naqshlar xos edi?", "oq fondagi ko‘k naqshlar", "qizil va qora naqshlar", "faqat oltin naqshlar", "yashil naqshlar", "Xitoy chinnisiga o‘xshash oq fondagi ko‘k naqshlar.")
t.B("Klavixo Shahrisabzda qachon bo‘lib, qurilish davom etayotganini ta’kidlagan?", "1404-yil avgustida", "1380-yil bahorida", "1402-yilda", "1420-yilda", "1404-yil avgust.")
t.B("Tojmahal qurilishida ishtirok etgan ustalar qayerlik bo‘lgan?", "buxorolik va samarqandlik", "hirotlik", "tabrizlik", "isfahonlik", "Buxorolik o‘ymakorlar va samarqandlik gumbaz quruvchisi.")
t.NAT("Abdurazzoq Samarqandiyning yozishicha, 1379-yilgi Xorazm yurishidan keyin xorazmlik ustalar Keshga ko‘chirildi.", "ular Keshda yangi saroy – Oqsaroy qurilishiga jalb qilindi", "ular Samarqandda madrasa qurdi", "ular Xorazmga qaytib ketdi", "ular qo‘shinga olindi", "Oqsaroy qurilishi.")
t.NAT("Amir Temur Go‘ri Amir maqbarasi qurilishidan qoniqmadi.", "uning gumbazini qayta qurishni buyurdi", "maqbarani buzdirib tashladi", "qurilishni to‘xtatdi", "ustalarni jazoladi", "Gumbaz qayta qurildi.")
t.NAT("Temuriylar me’morchiligi saljuqiylar me’morchiligi jihatlaridan foydalandi.", "feruza va ko‘k plitalar binolar fasadlarini bezadi", "binolar bezaksiz qurildi", "faqat yog‘ochdan qurildi", "gumbazlar qurilmadi", "Feruza va ko‘k plitalar.")
t.NAT("Shahrisabzning 2700 yilligi nishonlanishi munosabati bilan", "Oqsaroy YUNESKO homiyligida qayta ta’mirlandi", "Oqsaroy buzildi", "Oqsaroy muzeyga ko‘chirildi", "Oqsaroy yopildi", "2002-yilda ta’mirlandi.")
t.TF("Temuriylar me’morchiligi XVI–XVIII asrlarda uchta me’morchilik maktabining boshlang‘ich nuqtasi bo‘lgan.", True, "To‘g‘ri: Markaziy Osiyo, Hindiston va Eronda.")
t.TF("Oqsaroy poydevori sayoz qilib qurilgan.", False, "Noto‘g‘ri: poydevor ancha chuqur qilib qurilgan, unda oltin qum ishlatilgan.")
t.TF4([("Ulug‘bek rasadxonasi ichidagi hovli 50×55 metr bo‘lgan.", True), ("Oqsaroy tomida kichik hovuz bo‘lib, suv sharshara hosil qilgan.", True),
       ("Saroy qabulxonasida Temur davlati ramzi – uchta halqa tasvirlangan.", True), ("Temur davri binolarida asosan qizil va qora ranglar ustun bo‘lgan.", False)],
      "4-noto‘g‘ri: Temur davrida ko‘k va zarhal ranglar ustun bo‘lgan.")
t.MUL([("Xattotlikda kufiy yozuvidan keng foydalanilgan.", True),
       ("Asosiy qurilish materiali ganch ohak bilan mahkamlangan g‘isht edi.", True),
       ("Me’morchilik obidalari asosan Buxoroda joylashgan.", False)],
      "III noto‘g‘ri: obidalar asosan Samarqandda joylashgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Samarqand hisorining qal’a devori bilan o‘ralishi", "Oqsaroy qurilishining boshlanishi", "Klavixoning Keshga kelishi", "Oqsaroyning YUNESKO homiyligida ta’mirlanishi"],
      "1371 → 1380 → 1404 → 2002.")
t.MATCH("Obidalarni ularga xos ma’lumotlar bilan moslashtiring.", ["Oqsaroy", "Bibixonim masjidi", "Yassaviy maqbarasi", "Ulug‘bek rasadxonasi"],
        ["70 metrdan baland, Keshda", "balandligi 33 metr", "gumbazi 44 metr, diametri 22 metr", "31 metr, uch qavatli", "Tojmahal"], 'abcd',
        "Oqsaroy – 70 m; Bibixonim – 33 m; Yassaviy – 44 m; rasadxona – 31 m.")
t.VENN("Amir Temur davri bezaklari", "Ulug‘bek davri bezaklari",
       [("ko‘k va zarhal ranglar ustun", 1), ("dabdabali naqshlar", 1),
        ("oq fondagi ko‘k naqshlar", 2), ("gumbazosti tuzilmalarning yangi xillari", 2),
        ("temuriylar me’morchiligiga xos", 3)],
       "Ikkalasi temuriylar me’morchiligiga xos.")
t.MAPN('sasia', ['Agra', 'Samarqand', 'Kobul', 'Kalkutta'], "Buxorolik va samarqandlik ustalar Tojmahal qurilishida qatnashgan Hindiston shahri xaritada qaysi raqamda?",
       "Agra.")

# 24-mavzu. Xattotlik va miniatyura
t = Topic('y8u24', 8124); TOPICS['y8u24'] = t
t.B("Amir Temur davrida mashhur bo‘lgan sangtarosh va xattot kim?", "Oltun", "Behzod", "Mirak Naqqosh", "Sultonali Mashhadiy", "Oltun (shuningdek Shamsuddin Munshiy).")
t.B("Mirzo Boysunqur saroyida necha xattotdan iborat guruh to‘plagan?", "40", "11", "50", "10", "40 xattot.")
t.B("«Qiblat ul-kuttob» va «Sulton ul-xattotin» nomlari bilan mashhur xattot kim?", "Sultonali Mashhadiy", "Kamoliddin Behzod", "Oltun", "Abduljamil Kotib", "Sultonali Mashhadiy (1432–1520).")
t.B("O‘rta asrlarda nechta asosiy xat uslubi mavjud bo‘lgan?", "10 xil", "3 xil", "25 xil", "5 xil", "10 xil (nasx, kufiy, suls, nasta’liq va b.).")
t.B("Sultonali Mashhadiy oqqa ko‘chirgan nechta asar bizgacha yetib kelgan?", "50 ta", "10 ta", "202 ta", "11 ta", "50 ta.")
t.B("Qog‘ozga sariq rang berish uchun nima ishlatilgan?", "za’faron", "xina", "kobalt", "anor po‘sti", "Za’faron.")
t.B("Sharq manbalarida ko‘k rangdagi qog‘oz nimani anglatgan?", "motamni", "bayramni", "g‘alabani", "tinchlikni", "Motamni (qizil – bayramni).")
t.B("Boysunqur Mirzo Hirotda xattotlik va naqqoshlik ustaxonasini qachondan keyin tashkil qildi?", "1420-yildan keyin", "1370-yilda", "1455-yilda", "1506-yilda", "1420-yildan keyin.")
t.B("«Miniatyura» so‘zining ma’nosi nima?", "«qizil bo‘yoq»", "«kichik rasm»", "«oltin chiziq»", "«nafis qalam»", "«Qizil bo‘yoq».")
t.B("Kamoliddin Behzod qachon va qayerda tug‘ilgan?", "1455-yilda Hirotda", "1432-yilda Mashhadda", "1394-yilda Samarqandda", "1535-yilda Tabrizda", "1455-yil, Hirot.")
t.B("Kamoliddin Behzod qayerda vafot etgan?", "Tabrizda", "Hirotda", "Samarqandda", "Mashhadda", "1535-yilda Tabrizda.")
t.B("Behzod Sulton Husayn saroyida qanday lavozimni egallagan?", "kitobdor", "muhrdor", "vazir", "devonbegi", "Kitobdor, bosh musavvir.")
t.B("Behzodning «Yusuf va Zulayxo» miniatyurasi qaysi asar uchun tayyorlangan?", "Sa’diyning «Bo‘ston»i", "Navoiyning «Xamsa»si", "Firdavsiyning «Shohnoma»si", "Yazdiyning «Zafarnoma»si", "Sa’diyning «Bo‘ston»i (1488).")
t.B("Behzod miniatyuralari Londonning qaysi kutubxonasida saqlanadi?", "Chester Beyti kutubxonasida", "Britaniya muzeyida", "Oksford kutubxonasida", "Kembrij kutubxonasida", "Chester Beyti kutubxonasida.")
t.B("«Zafarnoma»ga ishlangan miniatyurani kim boshlagan va kim yakunlagan?", "Mirak Naqqosh boshlagan, Behzod yakunlagan", "Behzod boshlagan, Mirak yakunlagan", "Oltun boshlagan, Mashhadiy yakunlagan", "Boysunqur boshlagan, Behzod yakunlagan", "Mirak Naqqosh va Behzod.")
t.NAT("Navoiy taklif qildi.", "Sultonali Mashhadiy Mashhaddan Hirotga kelib, Sulton Husayn kutubxonasida xattotlarga boshchilik qildi", "Mashhadiy Samarqandga ketdi", "Mashhadiy xattotlikni tashladi", "Mashhadiy Istanbulga ketdi", "Hirotga keldi.")
t.NAT("Sultonali Mashhadiy ko‘z charchamasligini istagan.", "u oq emas, nimtatir rang berilgan qog‘ozga yozishni maslahat bergan", "u faqat oq qog‘oz ishlatgan", "u qora qog‘ozga yozgan", "u qog‘ozdan voz kechgan", "Nimtatir rangli qog‘oz.")
t.NAT("Amir Temur qiyofasi tiriklik vaqtida aks etgan miniatyuralar topilmagan.", "uning asl holatiga yaqin suratlari «Zafarnoma»ning dastlabki nusxalarida uchraydi", "uning hech qanday surati yo‘q", "u faqat haykallarda tasvirlangan", "uning surati faqat tangalarda bor", "«Zafarnoma» nusxalarida.")
t.NAT("Miniatyura rassomchiligining taraqqiyoti adabiyot rivoji bilan bog‘liq edi.", "musavvirlar Firdavsiy, Nizomiy, Dehlaviy, Jomiy va Navoiy asarlariga rasmlar ishladi", "rassomlar faqat tabiatni chizdi", "kitoblar rasmsiz bo‘ldi", "miniatyura taqiqlandi", "Asarlarga rasmlar.")
t.TF("Temuriy shahzodalar Boysunqur va Badiuzzamon xattotlik bilan shug‘ullangan.", True, "To‘g‘ri.")
t.TF("Behzod faqat Eron an’analariga tayangan.", False, "Noto‘g‘ri: u fors va mahalliy an’analarni uyg‘unlashtirib, o‘z uslubini yaratgan.")
t.TF4([("Samarqand va Hirotda miniatyura maktablari tashkil etilgan.", True), ("Miniatyuralarda Xitoy rassomchiligining ta’siri sezilgan.", True),
       ("Navoiyning shaxsiy kutubxonasida 11 nafar yirik xattot ijod qilgan.", True), ("Behzodning «Zafarnoma»ga ishlangan 8 ta miniatyurasi Berlinda saqlanadi.", False)],
      "4-noto‘g‘ri: ular Milliy kutubxonada saqlanadi.")
t.MUL([("Miniatyuralarda Layli va Majnun, Xusrav va Shirin, Rustam tasvirlangan.", True),
       ("Bag‘dod, Sheroz, Tabriz, Hirot, Samarqand, Dehlida miniatyura maktablari vujudga kelgan.", True),
       ("XIV–XV asrlar miniatyura nusxalari faqat Samarqandda saqlanadi.", False)],
      "III noto‘g‘ri: ular Turkiya va Berlin kutubxonalarida ham saqlanmoqda.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Sultonali Mashhadiy tug‘ildi", "Behzod tug‘ildi", "«Bo‘ston» uchun «Yusuf va Zulayxo» miniatyurasi", "Behzod vafot etdi"],
      "1432 → 1455 → 1488 → 1535.")
t.MATCH("San’atkorlarni ularga xos ma’lumotlar bilan moslashtiring.", ["Sultonali Mashhadiy", "Kamoliddin Behzod", "Mirak Naqqosh", "Oltun"],
        ["«Sulton ul-xattotin»", "Hirot musavvirlar ustaxonasi bosh musavviri", "«Zafarnoma» miniatyurasini boshlagan", "Amir Temur davri sangtarosh-xattoti", "Ulug‘bek rasadxonasi me’mori"], 'abcd',
        "Mashhadiy – xattotlar sultoni; Behzod – bosh musavvir; Mirak – boshlagan; Oltun – sangtarosh.")
t.VENN("Xattotlik", "Miniatyura",
       [("10 xil asosiy xat uslubi", 1), ("Sultonali Mashhadiy", 1),
        ("«qizil bo‘yoq» ma’nosi", 2), ("Kamoliddin Behzod", 2),
        ("temuriylar davrida yuksak pog‘onaga ko‘tarilgan kitobat san’ati", 3)],
       "Ikkalasi temuriylar davrida yuksalgan.")
t.MAPN('iranafg', ['Tabriz', 'Hirot', 'Samarqand', 'Isfahon'], "Kamoliddin Behzod 1535-yilda vafot etgan shahar xaritada qaysi raqamda?",
       "Tabriz.")

# 25-mavzu. Hunarmandchilik
t = Topic('y8u25', 8125); TOPICS['y8u25'] = t
t.B("Temuriylar davrida qabrtoshlar asosan qaysi toshdan ishlangan?", "bo‘z rangli marmardan", "granitdan", "qizil qumtoshdan", "nefritdan", "Bo‘z rangli marmardan.")
t.B("Buxorodagi qaysi maqbarada XIV asr yog‘och o‘ymakorligining nafis namunalari bor?", "Shayx Sayfiddin Boxarziy maqbarasi", "Ismoil Somoniy maqbarasi", "Go‘ri Amir", "Bahouddin Naqshband majmuasi", "Sayfiddin Boxarziy maqbarasi.")
t.B("Yassaviy maqbarasidagi qozon necha tonnali?", "ikki tonnali", "bir tonnali", "besh tonnali", "o‘n tonnali", "Ikki tonnali bronza qozon.")
t.B("Yassaviy maqbarasidagi qozon qaysi metalldan yasalgan?", "bronza", "temir", "mis", "kumush", "Bronza.")
t.B("Temuriylar davrida oppoq idishlarga sir ustidan qaysi element yordamida naqsh berilgan?", "kobalt", "oltin", "simob", "qo‘rg‘oshin", "Kobalt.")
t.B("Ayniqsa yuqori sifatli bo‘lgan po‘lat qanday quyilgan?", "kumush bilan", "oltin bilan", "mis bilan", "qalay bilan", "Kumush bilan quyilgan po‘lat.")
t.B("Temur va Ulug‘bek davrida buyum va idishlar qaysi metallardan ishlangan?", "oltinsimon bronza, latun, qizil mis", "faqat oltin", "faqat temir", "faqat kumush", "Oltinsimon bronza, latun, qizil mis.")
t.B("Sopol buyumlardagi naqshlar nima bilan chizilgan?", "mo‘yqalam", "qalam", "pichoq", "barmoq", "Mo‘yqalamda.")
t.B("Temuriylar davri hunarmandlari qaysi uslubda keramika ishlab chiqargan?", "Xitoy uslubida", "Yunon uslubida", "Rim uslubida", "Misr uslubida", "Xitoy uslubida.")
t.NAT("«Temur tuzuklari»ga ko‘ra sarmoyasidan ayrilgan savdogarga", "uni qayta tiklashi uchun xazinadan yetarli oltin berilgan", "u qamoqqa olingan", "u savdodan chetlatilgan", "undan soliq ikki barobar olingan", "Xazinadan yordam.")
t.NAT("Sharq va G‘arbni bog‘laydigan muhim savdo yo‘llari Movarounnahrdan o‘tgan.", "ishlab chiqarishning jadal rivojlanishi va iqtisodiy o‘sish uchun qulay vaziyat yaratildi", "savdo to‘xtadi", "hunarmandchilik yo‘q bo‘ldi", "Movarounnahr ajralib qoldi", "Iqtisodiy o‘sish.")
t.NAT("Dehqonning dehqonchilik qilishga qurbi yetmay qolsa,", "unga zarur urug‘ va asboblar tayyorlab berilgan", "uning yeri tortib olingan", "u surgun qilingan", "u soliqdan ozod qilinmagan", "Urug‘ va asbob berilgan.")
t.TF("Temur va temuriylar davrida to‘qimachilik, gilamdo‘zlik va kashtachilik yuksak san’at darajasiga ko‘tarildi.", True, "To‘g‘ri.")
t.TF("Oldingi asrlarda sopol buyumlarga kobalt bilan rangli naqsh berilgan.", False, "Noto‘g‘ri: oldingi asrlarda chiziqli naqshlar chizilgan, kobalt naqsh temuriylar davri yangiligi.")
t.TF4([("Go‘ri Amir va Shohizinda eshiklarida yog‘och o‘ymakorligi qo‘llangan.", True), ("Yashma toshi o‘ymakorligi ham ma’lum darajada bo‘lgan.", True),
       ("Metall buyumlar uchun po‘lat, temir, jez va bronza ishlatilgan.", True), ("Temuriylar davrida badiiy hunarmandchilik faqat me’morchilik bilan bog‘liq edi.", False)],
      "4-noto‘g‘ri: u koshinkorlik, kulolchilik, yog‘och va tosh o‘ymakorligi bilan ham bog‘liq edi.")
t.MUL([("Kulollar och havorangdan lojuvardgacha ranglarni qo‘llagan.", True),
       ("Xo‘ja Zayniddin va Baland masjidlari ayvon shiftlari yog‘och o‘ymakorligi namunasidir.", True),
       ("Temur o‘z ixtiyori bilan askar bo‘lishni istaganlarni qo‘shinga olmagan.", False)],
      "III noto‘g‘ri: o‘z ixtiyori bilan istaganlarni askarlikka olishni buyurgan.")
t.CHR("Yodgorliklarni davri bo‘yicha joylashtiring.", ["Sayfiddin Boxarziy maqbarasi (XIV asr)", "Yassaviy maqbarasi (Amir Temur davri)", "Xo‘ja Zayniddin va Baland masjidlari (XVI asr)"],
      "XIV asr → XIV asr oxiri – XV asr boshi → XVI asr.")
t.MATCH("Hunarmandchilik sohalarini namunalari bilan moslashtiring.", ["metallga ishlov berish", "yog‘och o‘ymakorligi", "kulolchilik", "tosh o‘ymakorligi"],
        ["Yassaviy maqbarasidagi bronza qozon", "Boxarziy maqbarasi naqshlari", "kobaltli oq sopol idishlar", "bo‘z marmardan qabrtoshlar", "zarbxona tangalari"], 'abcd',
        "Metall – qozon; yog‘och – Boxarziy; kulolchilik – kobalt; tosh – qabrtosh.")
t.VENN("Kulolchilik", "Metallga ishlov berish",
       [("kobalt bilan sir ustidan naqsh", 1), ("mo‘yqalamda chizilgan naqshlar", 1),
        ("kumush bilan quyilgan po‘lat", 2), ("ikki tonnali bronza qozon", 2),
        ("temuriylar davri badiiy hunarmandchiligi", 3)],
       "Ikkalasi temuriylar davri hunarmandchiligi.")
t.MAPN('ca', ['Turkiston', 'Buxoro', 'Termiz', 'Ko‘hna Urganch'], "Ikki tonnali bronza qozon saqlanadigan Xoja Ahmad Yassaviy maqbarasi joylashgan shahar xaritada qaysi raqamda?",
       "Turkiston.")

# 26-mavzu. Alisher Navoiy
t = Topic('y8u26', 8126); TOPICS['y8u26'] = t
t.B("Alisher Navoiy qachon va qayerda tug‘ilgan?", "1441-yil 9-fevralda Hirotda", "1438-yilda Samarqandda", "1455-yilda Hirotda", "1441-yilda Mashhadda", "1441-yil 9-fevral, Hirot.")
t.B("Zamondoshlari Navoiyni ko‘pincha qanday atagan?", "«Nizomiddin Mir Alisher»", "«Husayniy»", "«Foniy»", "«Shayx ar-rais»", "«Nizomiddin Mir Alisher».")
t.B("Navoiyning otasi kim edi?", "G‘iyosiddin Muhammad (Kichkina)", "Shayx Abusaid Chang", "Umarshayx Mirzo", "Abulqosim Bobur", "G‘iyosiddin Muhammad – G‘iyosiddin Kichkina.")
t.B("Yosh shoir iste’dodiga yuqori baho bergan mashhur shoir kim?", "Mavlono Lutfiy", "Abdurahmon Jomiy", "Sa’diy", "Hofiz", "Mavlono Lutfiy.")
t.B("Navoiy ijodiy hamkorlikda bo‘lgan mashhur shoir kim?", "Abdurahmon Jomiy", "Mavlono Lutfiy", "Kamol Turbatiy", "Pahlavon Muhammad", "Abdurahmon Jomiy.")
t.B("Navoiy qaysi yillarda muhrdor bo‘lgan?", "1469–1472-yillarda", "1472–1476-yillarda", "1487–1488-yillarda", "1480–1500-yillarda", "1469–1472.")
t.B("Navoiy qaysi yillarda vazir lavozimida ishlagan?", "1472–1476-yillarda", "1469–1472-yillarda", "1487–1488-yillarda", "1476–1480-yillarda", "1472–1476.")
t.B("Navoiy 1487–1488-yillarda qayerga hokimlik qilgan?", "Astrobodga", "Marvga", "Mashhadga", "Balxga", "Astrobodga.")
t.B("Navoiy qanday unvonlarga musharraf bo‘lgan?", "«amiri kabir», «amirul muqarrab»", "«Sohibqiron»", "«Shayx ar-rais»", "«Sulton ul-xattotin»", "«Amiri kabir» va «amirul muqarrab».")
t.B("Navoiy 1480–1500-yillarda o‘z mablag‘i hisobidan nechta rabot qurdirgan?", "40 ta", "17 ta", "10 ta", "9 ta", "40 ta rabot.")
t.B("Navoiy Hirotda qurdirgan shifoxona qanday nomlangan?", "«Shifoiya»", "«Ixlosiya»", "«Xalosiya»", "«Dorul huffoz»", "«Shifoiya».")
t.B("Navoiy Marvda qurdirgan madrasa qaysi?", "«Xusraviya»", "«Nizomiya»", "«Ixlosiya»", "«Mas’udiya»", "«Xusraviya».")
t.B("Navoiy iqtidorli talabalarga oyiga necha oltin pul bergan?", "24 oltin", "10 oltin", "50 oltin", "100 oltin", "24 oltin va yiliga besh qop oziq-ovqat.")
t.B("Navoiyning birinchi devoni qanday nomlangan?", "«Badoye ul-bidoya»", "«Xamsa»", "«Majolis un-nafois»", "«Vaqfiya»", "«Badoye ul-bidoya» – «Badiiylik ibtidosi».")
t.B("«Tarixi muluki Ajam» asari qachon yozilgan?", "1488-yilda", "1481-yilda", "1472-yilda", "1498-yilda", "1488-yilda.")
t.B("Navoiyning vaqf yerlari va xayriya muassasalari haqidagi asari qaysi?", "«Vaqfiya»", "«Tarixi anbiyo va hukamo»", "«Mahbub ul-qulub»", "«Hiloliya»", "«Vaqfiya» (1481).")
t.B("Navoiy tarbiyalagan buyuk siymolardan biri kim?", "Kamoliddin Behzod", "Mirzo Ulug‘bek", "Jaloliddin Rumiy", "Ali Qushchi", "Behzod, Mirxond, Xondamir.")
t.NAT("1470-yilda Hirotda qo‘zg‘olon bo‘lgani xabari keldi.", "Sulton Husayn Navoiyni katta vakolatlar bilan poytaxtga qaytardi va u xalqni tinchlantirdi", "Navoiy Hirotdan qochdi", "Navoiy qo‘zg‘olonchilarga qo‘shildi", "Sulton Husayn Hirotni tashlab ketdi", "Navoiy tinchlik o‘rnatdi.")
t.NAT("Sulton Husayn Navoiyning maslahati bilan Murg‘ob bo‘ylaridan qisqa muddatda Hirotga yetib keldi.", "uxlab yotgan Yodgor Mirzo qo‘lga olindi", "Yodgor Mirzo qochib ketdi", "Hirot vayron bo‘ldi", "Navoiy asir tushdi", "Yodgor Mirzo qo‘lga olindi.")
t.NAT("Navoiyning vazirlik yillarida u o‘zi bosh bo‘lib suvsiz yerlarga suv chiqardi.", "Hirotda obodonchilik avj olib, madaniyat gullab-yashnadi", "Hirot qashshoqlashdi", "madaniyat inqirozga uchradi", "madrasalar yopildi", "Obodonchilik avj oldi.")
t.NAT("Sulton Husayn Navoiyni «pirim» deb atab, uning otini yetaklashga qaror qildi.", "tarixda shoh shoirga jilovdorlik qilgan noyob hol yuz berdi", "Navoiy otdan yiqilib jarohatlandi", "Sulton Husayn Navoiyni jazoladi", "Navoiy iste’foga chiqdi", "Noyob hurmat ko‘rsatildi.")
t.TF("Navoiy vazirlik martabasida turib ham she’r yozishni to‘xtatmagan.", True, "To‘g‘ri.")
t.TF("Navoiyning «Kichkina» laqabi otasining kichik jussasiga nisbat berilgan.", False, "Noto‘g‘ri: «kichkina» laqabi jussasiga emas, yoshiga nisbat berilgan.")
t.TF4([("Navoiyning bobosi Umarshayx Mirzoning ko‘kaldoshi bo‘lgan.", True), ("Navoiyga Tokio va Vashingtonda ham haykallar o‘rnatilgan.", True),
       ("«Tarixi anbiyo va hukamo»da antik davr allomalari haqida hikoyalar bor.", True), ("Navoiy buyruqbozlik va mansabga juda intilgan.", False)],
      "4-noto‘g‘ri: u buyruqbozlikdan yiroq bo‘lgan, mansab unga og‘ir yuk edi.")
t.MUL([("Navoiy 17 ta masjid va 9 ta ko‘prik qurdirgan.", True),
       ("Navoiy Mashhadda xayriya binosi qurdirgan.", True),
       ("Navoiy birinchi devonini Ulug‘bek buyrug‘i bilan tuzgan.", False)],
      "III noto‘g‘ri: uni Sulton Husayn Mirzoning amri va istagiga ko‘ra tuzgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Navoiyning tug‘ilishi", "muhrdor etib tayinlanishi", "vazir bo‘lishi", "«Vaqfiya»ning yozilishi", "«Tarixi muluki Ajam»ning yozilishi"],
      "1441 → 1469 → 1472 → 1481 → 1488.")
t.MATCH("Navoiy qurdirgan inshootlarni vazifasi bilan moslashtiring.", ["«Ixlosiya»", "«Xalosiya»", "«Shifoiya»", "«Dorul huffoz»"],
        ["madrasa", "xonaqoh", "shifoxona", "Qur’on tilovat qiluvchilar uchun bino", "rasadxona"], 'abcd',
        "Ixlosiya – madrasa; Xalosiya – xonaqoh; Shifoiya – shifoxona; Dorul huffoz – qorilar binosi.")
t.VENN("Alisher Navoiy", "Sulton Husayn Mirzo",
       [("«amiri kabir», muhrdor va vazir", 1), ("«Badoye ul-bidoya» devoni", 1),
        ("Xuroson hukmdori (1469–1506)", 2), ("«Husayniy» taxallusi", 2),
        ("Hirot madaniy hayotiga homiylik qilgan shoir", 3)],
       "Ikkalasi shoir va Hirot madaniyati homiysi.")
t.MAPN('iranafg', ['Astrobod', 'Hirot', 'Samarqand', 'Isfahon'], "Alisher Navoiy 1487–1488-yillarda hokimlik qilgan Astrobod xaritada qaysi raqamda?",
       "Astrobod.")
