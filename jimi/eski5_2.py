"""5-sinf «Tarixdan hikoyalar» (eski darslik): 18–31-mavzular — sodda savollar."""
from eski5_q import q, tf

# 18-mavzu. Savdo yo‘llari
K = 'e5p18'
q(K, "Qadimgi karvon yo‘llaridan biri qanday atalgan?", "«La’l yo‘li»", "«Oltin yo‘l»", "«Temir yo‘l»", "«Dengiz yo‘li»", "Qadimgi karvon yo‘llaridan biri – «La’l yo‘li».")
q(K, "«La’l yo‘li» nima uchun shunday atalgan?", "bu yo‘ldan la’l toshi tashilgani uchun", "yo‘l qizil rangda bo‘lgani uchun", "yo‘lda la’l degan shahar bo‘lgani uchun", "yo‘lni La’l degan podsho qurgani uchun", "Qimmatbaho la’l (lojuvard) tashilgan.")
q(K, "«La’l yo‘li» qaysi tog‘dan boshlangan?", "Pomir tog‘idan", "Ural tog‘idan", "Olimp tog‘idan", "Qoratog‘dan", "Pomirdan boshlanib, Eron, Mesopotamiya va Misr orqali o‘tgan.")
q(K, "«Shoh yo‘li»ga kim asos solgan?", "Eron shohi Doro I", "Aleksandr", "Yuliy Sezar", "Chingizxon", "«Shoh yo‘li»ga Doro I asos solgan.")
q(K, "Buyuk Ipak yo‘lining uzunligi qancha bo‘lgan?", "12000 km", "1200 km", "120 km", "500 km", "Uzunligi 12000 km.")
q(K, "Buyuk Ipak yo‘li qachon ochilgan?", "mil. avv. II asrda", "milodiy XV asrda", "milodiy XX asrda", "mil. avv. 4-ming yillikda", "Mil. avv. II asrda ochilgan.")
q(K, "Buyuk Ipak yo‘li qaysi shahardan boshlangan?", "Xitoyning Sian shahridan", "Samarqanddan", "Rimdan", "Bag‘doddan", "Xuanxe bo‘yidagi Sian shahridan.")
q(K, "Buyuk Ipak yo‘lining birinchi yo‘nalishi Xitoydan qaysi shahargacha bo‘lgan?", "Samarqandgacha", "Rimgacha", "Toshkentgacha", "Afinagacha", "Xitoydan Samarqandgacha, so‘ng ikkiga bo‘lingan.")
q(K, "Yo‘l nomidagi «ipak» so‘zi nimani bildiradi?", "yo‘l asosan ipak savdosiga xizmat qilganini", "yo‘l ipakdek silliq bo‘lganini", "yo‘lni Ipak degan kishi ochganini", "yo‘l bo‘yida ipak qurti ko‘p bo‘lganini", "Yo‘l asosan ipak savdosiga xizmat qilgan.")
q(K, "Yo‘l yoqasida savdogarlar uchun nimalar qurilgan?", "bekat va karvonsaroylar", "zavodlar", "aeroportlar", "stadionlar", "Hukmdorlar bekat va karvonsaroylar qurdirgan.")
q(K, "Buyuk Ipak yo‘li necha asr xizmat qilgan?", "o‘n yetti asr", "ikki asr", "besh asr", "o‘ttiz asr", "17 asr davomida xizmat qildi.")
tf(K, "Buyuk Ipak yo‘li faqat savdo yo‘li bo‘lgan.", False, "U madaniy va davlatlararo aloqalar yo‘li ham bo‘lgan.")

# 19-mavzu. Yangi dengiz savdo yo‘llarining ochilishi
K = 'e5p19'
q(K, "Yangi dengiz yo‘llarini ochishga qaysi davlatlar dengizchilari tashabbuskor bo‘lgan?", "Portugaliya va Ispaniya", "Angliya va Fransiya", "Xitoy va Hindiston", "Misr va Eron", "Portugaliya va Ispaniya dengizchilari.")
q(K, "Eski savdo yo‘llari nazorati kimning qo‘lida edi?", "Usmonlilar davlati (Turkiya)", "Ispaniya", "Xitoy", "Angliya", "Yo‘llar Usmonlilar davlati qo‘lida edi.")
q(K, "Kolumb qaysi qirollikka xizmat qilgan?", "Ispaniya", "Portugaliya", "Angliya", "Fransiya", "Kolumb Ispaniya qirolligiga xizmat qilgan.")
q(K, "Kolumb qaysi yili sayohatga chiqqan?", "1492-yilda", "1498-yilda", "1582-yilda", "1807-yilda", "1492-yil yozida 3 ta kema bilan.")
q(K, "Kolumb boshchiligida nechta kema yo‘lga chiqqan?", "3 ta", "10 ta", "1 ta", "100 ta", "Kolumb boshchiligidagi 3 ta kema.")
q(K, "Kolumb aslida qaysi qit’ani kashf etdi?", "Amerikani", "Hindistonni", "Avstraliyani", "Afrikani", "U Hindistonga emas, Amerikaga kelib qolgan edi.")
q(K, "Amerika kashf etilgan sana qaysi?", "1492-yil 12-oktabr", "1498-yil 12-oktabr", "1492-yil 1-yanvar", "1500-yil 12-oktabr", "1492-yilning 12-oktabri.")
q(K, "Hindistonga dengiz yo‘lini kim ochgan?", "Vasko da Gama", "Kolumb", "Magellan", "Kusto", "1498-yilda portugaliyalik Vasko da Gama.")
q(K, "Mili doimo Shimolni ko‘rsatadigan asbob nima?", "kompas", "astrolyabiya", "teleskop", "globus", "Kompas – dunyo tomonlarini aniqlaydi.")
q(K, "Geografik kashfiyotlardan so‘ng qaysi davlat jahon savdosida yetakchiga aylandi?", "Angliya", "Ispaniya", "Xitoy", "Italiya", "Angliya muhim dengiz yo‘llari ustidagi davlatga aylandi.")
q(K, "Harbiy dengiz floti qo‘mondonlariga beriladigan oliy unvon nima?", "admiral", "general", "sulton", "fir’avn", "Admiral – «dengiz hukmdori».")
q(K, "Noma’lum yangi yerlarning izlab topilishi nima deyiladi?", "geografik kashfiyotlar", "arxeologik qazishmalar", "harbiy yurishlar", "ilmiy ixtirolar", "Geografik kashfiyotlar.")

# 20-mavzu. Ishlab chiqarish texnikasining paydo bo‘lishi
K = 'e5p20'
q(K, "«Ishlab chiqarish texnikasi» o‘rnida qaysi so‘z ham ishlatiladi?", "mashina", "kitob", "tanga", "xarita", "Ishlab chiqarish texnikasi – mashina.")
q(K, "Qaysi biri dastlabki ixtirolardan biri?", "omoch", "kompyuter", "samolyot", "telefon", "Motiga, omoch, charxpalak, urchuq – dastlabki ixtirolar.")
q(K, "Sanoatda texnika qo‘llanishi XVIII asrda dastlab qaysi davlatda boshlandi?", "Angliyada", "Fransiyada", "Xitoyda", "Ispaniyada", "Dastlab Angliyada.")
q(K, "Dastlabki ixtirolar qaysi sohada boshlandi?", "to‘qimachilikda", "aviatsiyada", "kemasozlikda", "tibbiyotda", "XVIII asrda to‘qimachilik sohasida.")
q(K, "1733-yilda to‘quv dastgohini kim ixtiro qilgan?", "Jon Key", "Jeyms Uatt", "Jorj Stefenson", "Robert Fulton", "Mexanik va to‘quvchi Jon Key.")
q(K, "Jeyms Xargrivs o‘z mexanik urchug‘ini nima deb atagan?", "«Jenni»", "«Rokket»", "«Mariya»", "«Angliya»", "Qizining nomi bilan «Jenni».")
q(K, "Mexanik to‘quv texnikasini kim ixtiro qilgan?", "Edmund Kartrayt", "Jon Key", "Jeyms Uatt", "Semyuel Morze", "Edmund Kartrayt – unumdorlikni 40 baravar oshirdi.")
q(K, "Birinchi dvigatel – bug‘ mashinasini kim ixtiro qilgan?", "Jeyms Uatt", "Jorj Stefenson", "Robert Fulton", "Aleksandr Bell", "Angliyalik Jeyms Uatt.")
q(K, "Dastlabki dvigatel nima bilan harakatga keltirilgan?", "bug‘ bilan", "benzin bilan", "gaz bilan", "elektr bilan", "Benzin hali kashf etilmagan, shuning uchun bug‘ bilan.")
q(K, "Texnika yordamida xomashyodan tayyor mahsulot ishlab chiqaradigan korxona nima?", "fabrika", "muzey", "arxiv", "rasadxona", "Fabrika – sanoat korxonasi.")
tf(K, "Bug‘ – suvning gazsimon holati.", True, "Bug‘ suvni qaynatish yo‘li bilan hosil qilinadi.")

# 21-mavzu. Transport vositalarining ixtiro etilishi
K = 'e5p21'
q(K, "Birinchi paroxodni kim qurgan?", "Robert Fulton", "Jorj Stefenson", "Jeyms Uatt", "Mojayskiy", "1807-yilda amerikalik mexanik Robert Fulton.")
q(K, "Birinchi paroxod qachon qurilgan?", "1807-yilda", "1903-yilda", "1492-yilda", "1733-yilda", "1807-yilda.")
q(K, "Bug‘ bilan ishlaydigan dvigatel o‘rnatilgan kema nima deyiladi?", "paroxod", "parovoz", "samolyot", "vagon", "Paroxod – bug‘ dvigatelli kema.")
q(K, "Paroxod Atlantika okeanini necha kunda suzib o‘tgan?", "26 kunda", "70 kunda", "2 kunda", "200 kunda", "Paroxod 26 kunda, Kolumb esa 70 kunda.")
q(K, "Birinchi parovozni kim yaratgan?", "Jorj Stefenson", "Robert Fulton", "Raytlar", "Sikorskiy", "1814-yilda angliyalik Jorj Stefenson.")
q(K, "Vagonlarni tortuvchi bug‘ mashinasi nima deyiladi?", "parovoz", "paroxod", "samolyot", "avtomobil", "Parovoz – vagonlarni tortadi.")
q(K, "Birinchi parovoz nechta vagonni tortgan?", "8 ta", "80 ta", "2 ta", "20 ta", "Soatiga 10 km yurib, 8 ta vagonni tortgan.")
q(K, "Birinchi xalqaro temiryo‘l London shahrini qaysi shahar bilan bog‘lagan?", "Istanbul", "Parij", "Rim", "Moskva", "London – Istanbul temiryo‘li.")
q(K, "Ikkita bug‘ dvigatelli birinchi samolyotni kim yaratgan?", "Mojayskiy", "Raytlar", "Sikorskiy", "Fulton", "1885-yilda rus olimi A. F. Mojayskiy.")
q(K, "Benzin dvigatelli birinchi samolyotni kimlar yaratgan?", "aka-uka Raytlar", "aka-uka Stefensonlar", "Fulton va Uatt", "Morze va Bell", "1902-yilda amerikalik aka-uka Uilber va Orvill Raytlar.")
q(K, "Raytlarning 1903-yilgi birinchi parvozi necha soniya davom etgan?", "12 soniya", "12 daqiqa", "1 soat", "2 soniya", "Parvoz atigi 12 sekund davom etdi.")
q(K, "4 dvigatelli «Rus pahlavoni» samolyotini kim yaratgan?", "Igor Sikorskiy", "Mojayskiy", "Orvill Rayt", "Jorj Stefenson", "1913-yilda Igor Sikorskiy.")
tf(K, "Yelkanli kemalar faqat shamol bo‘lsagina suza olgan.", True, "Paroxod esa shamolga qarshi ham suza olardi.")

# 22-mavzu. Aloqa vositalarining ixtiro etilishi
K = 'e5p22'
q(K, "Xabarlarni uzoqqa yozuv orqali tez uzatuvchi qurilma nima?", "telegraf", "radio", "televizor", "kompas", "Telegraf – yozuv orqali xabar uzatadi.")
q(K, "Telegraf alifbosini kim yaratgan?", "Semyuel Morze", "Aleksandr Bell", "Aleksandr Popov", "Jeyms Uatt", "1837-yilda amerikalik Semyuel Morze.")
q(K, "Morze alifbosida harflar o‘rniga nima ishlatiladi?", "nuqta va tire", "raqamlar", "rasmlar", "ranglar", "Nuqta va tire (chiziq)lar.")
q(K, "Dengiz halokatini anglatuvchi belgi qaysi?", "SOS", "OK", "STOP", "HELP", "Halokat belgisi – SOS.")
q(K, "SOS belgisi Morze alifbosida qanday beriladi?", "3 nuqta, 3 tire, 3 nuqta", "1 nuqta, 1 tire", "5 tire", "10 nuqta", "Uchta nuqta, uchta tire va yana uchta nuqta.")
q(K, "Dastlabki telefon apparatini kim yaratgan?", "Aleksandr Bell", "Semyuel Morze", "Aleksandr Popov", "Raytlar", "1876-yilda Aleksandr Bell.")
q(K, "Telefon qaysi yili yaratilgan?", "1876-yilda", "1837-yilda", "1895-yilda", "1903-yilda", "1876-yilda.")
q(K, "Dunyoda birinchi radioni kim ixtiro qilgan?", "Aleksandr Popov", "Aleksandr Bell", "Semyuel Morze", "Mojayskiy", "1895-yilda rus olimi A. S. Popov.")
q(K, "Radio birinchi marta qaysi shaharda namoyish qilingan?", "Peterburgda", "Londonda", "Parijda", "Toshkentda", "1895-yil 7-mayda Peterburgda.")
q(K, "Radio to‘lqinlar soniyasiga qanday tezlikda tarqaladi?", "300 ming km", "300 km", "3 ming km", "30 km", "Soniyasiga 300 ming km.")
q(K, "Matn, jadval va rasmni telefon tarmog‘i orqali uzatuvchi qurilma nima?", "faks", "radio", "telegraf", "kompas", "Faks – tasvirlarni telefon orqali uzatadi.")
tf(K, "Radio uchun simlar kerak emas.", True, "Radio xabarni simsiz, radioto‘lqinlar orqali uzatadi.")

# 23-mavzu. Yurtimizda ilm-fan taraqqiyoti
K = 'e5p23'
q(K, "Al-Xorazmiy qaysi shaharda tug‘ilgan?", "Xivada", "Buxoroda", "Quvada", "Kat shahrida", "Al-Xorazmiy Xorazmning Xiva shahrida tug‘ildi.")
q(K, "Al-Xorazmiy qaysi fanga asos solgan?", "algebraga", "tibbiyotga", "geografiyaga", "tarixga", "«Aljabr val muqobala» – algebra fanining asosi.")
q(K, "Al-Xorazmiyning mashhur asari qaysi?", "«Aljabr val muqobala»", "«Tib qonunlari»", "«Hindiston»", "«Xamsa»", "«Aljabr val muqobala».")
q(K, "Ahmad al-Farg‘oniy qaysi shaharda tug‘ilgan?", "Quvada", "Xivada", "Samarqandda", "Toshkentda", "Farg‘onaning Quva shahrida.")
q(K, "Al-Farg‘oniy Yevropada qanday nom bilan mashhur?", "Alfraganus", "Avitsenna", "Algoritmus", "Albiruni", "Al-Farg‘oniy – «Alfraganus».")
q(K, "Al-Farg‘oniy Misrda qaysi daryo sathini o‘lchovchi qurilma ixtiro qilgan?", "Nil", "Frot", "Amudaryo", "Sind", "Nil daryosi sathini o‘lchovchi qurilma.")
q(K, "Abu Rayhon Beruniy qaysi shaharda tug‘ilgan?", "Xorazmning Kat shahrida", "Buxoroda", "Quvada", "Hirotda", "Beruniy – Kat shahrida.")
q(K, "Beruniy qaysi asarida Atlantika ortida quruqlik borligini taxmin qilgan?", "«Hindiston»", "«Tib qonunlari»", "«Aljabr»", "«Zafarnoma»", "«Hindiston» asarida.")
q(K, "Ibn Sino qayerda tug‘ilgan?", "Buxoroning Afshona qishlog‘ida", "Xivada", "Samarqandda", "Kat shahrida", "Ibn Sino – Afshona qishlog‘ida.")
q(K, "Ibn Sinoning mashhur asari qaysi?", "«Tib qonunlari»", "«Hindiston»", "«Aljabr val muqobala»", "«Xamsa»", "«Tib qonunlari» – tibbiyotning poydevori.")
q(K, "Ibn Sino Yevropada qanday nom bilan mashhur?", "Avitsenna", "Alfraganus", "Algoritmus", "Behbudiy", "Ibn Sino – «Avitsenna».")
q(K, "Ibn Sinoga qaysi shaharda haykal o‘rnatilgan?", "Brusselda", "Parijda", "Rimda", "Londonda", "Belgiya poytaxti Brusselda.")
q(K, "1004-yilda Xorazm poytaxtida qanday ilm markazi tashkil etilgan?", "Ma’mun akademiyasi", "Ulug‘bek akademiyasi", "Behzod akademiyasi", "Oksford universiteti", "«Dorul hikma va maorif» – Ma’mun akademiyasi.")
q(K, "Ibn Sino qanday nom bilan ulug‘langan?", "shayx ur-rais (olimlar olimi)", "Sohibqiron", "Alfraganus", "Sharqning yorqin yulduzi", "Shayx ur-rais – olimlar olimi.")

# 24-mavzu. Mirzo Ulug‘bek va uning akademiyasi
K = 'e5p24'
q(K, "Vatanimiz ilm-fanida qaysi asrlar oltin asr sanaladi?", "XIV–XV asrlar", "I–II asrlar", "XIX–XX asrlar", "VII–VIII asrlar", "XIV–XV asrlar – oltin asr.")
q(K, "Mirzo Ulug‘bek qachon tug‘ilgan?", "1394-yilda", "1441-yilda", "1336-yilda", "1500-yilda", "Ulug‘bek 1394-yilda tug‘ildi.")
q(K, "Ulug‘bekning otasi kim?", "Shohruh Mirzo", "Amir Temur", "Husayn Boyqaro", "Bobur", "Otasi – Amir Temurning to‘rtinchi o‘g‘li Shohruh Mirzo.")
q(K, "Ulug‘bekning asl ismi nima?", "Muhammad Tarag‘ay", "Shohruh", "Alisher", "Jaloliddin", "Amir Temur unga otasining ismini – Muhammad Tarag‘ay deb qo‘ygan.")
q(K, "Ulug‘bek Movarounnahrda necha yil hukmdorlik qilgan?", "40 yil", "4 yil", "10 yil", "100 yil", "Ulug‘bek 40 yil hukmdorlik qildi.")
q(K, "Ulug‘bek osmon jismlarini kuzatish uchun nima qurdirgan?", "rasadxona", "mayoq", "piramida", "saroy", "Ulug‘bek rasadxona qurdirdi.")
q(K, "«Ulug‘bek ziji»da nechta yulduzning o‘rni sharhlangan?", "1018 ta", "100 ta", "10 ta", "10 000 ta", "1018 ta yulduz.")
q(K, "Ulug‘bekning tarixga oid asari qaysi?", "«To‘rt ulus tarixi»", "«Zafarnoma»", "«Hindiston»", "«Xamsa»", "«To‘rt ulus tarixi».")
q(K, "Ulug‘bek qaysi shaharlarda madrasa qurdirgan?", "Buxoro, Samarqand, G‘ijduvon", "Xiva, Urganch, Kat", "Hirot, Balx, Marv", "Toshkent, Qo‘qon, Andijon", "3 ta madrasa – Buxoro, Samarqand va G‘ijduvonda.")
q(K, "Ulug‘bek tavalludining 600 yilligi qachon nishonlangan?", "1994-yilda", "2009-yilda", "1991-yilda", "2001-yilda", "1994-yilda xalqaro miqyosda.")
q(K, "BMT 2009-yilni Ulug‘bek sharafiga qanday yil deb e’lon qildi?", "Xalqaro astronomiya yili", "Kitob yili", "Sport yili", "Ona tili yili", "Xalqaro astronomiya yili.")
q(K, "Ulug‘bekka ustozlik qilgan mashhur alloma kim?", "Qozizoda Rumiy", "Ibn Sino", "Beruniy", "Al-Xorazmiy", "Mavlono Ahmad va Qozizoda Rumiy.")
q(K, "Samarqanddagi madrasa va rasadxona birgalikda qanday nom bilan tarixga kirgan?", "«Ulug‘bek akademiyasi»", "«Ma’mun akademiyasi»", "«Behzod akademiyasi»", "«Navoiy kutubxonasi»", "Ulug‘bek akademiyasi.")

# 25-mavzu. Adabiyot va san’at ravnaqi
K = 'e5p25'
q(K, "Alisher Navoiy qachon tug‘ilgan?", "1441-yil 9-fevralda", "1394-yil 9-fevralda", "1455-yil 9-fevralda", "1501-yil 9-fevralda", "1441-yilning 9-fevralida.")
q(K, "Alisher Navoiy qaysi shaharda tug‘ilgan?", "Hirotda", "Samarqandda", "Buxoroda", "Toshkentda", "Xuroson poytaxti Hirot shahrida.")
q(K, "Navoiy kim bilan birga tarbiyalangan?", "Husayn Boyqaro bilan", "Ulug‘bek bilan", "Bobur bilan", "Amir Temur bilan", "Navoiy Husayn Boyqaro bilan birga tarbiyalandi.")
q(K, "Navoiy turkiy she’rlarini qaysi taxallus bilan yozgan?", "Navoiy", "Foniy", "Behzod", "Avloniy", "Turkiy – «Navoiy», forsiy – «Foniy».")
q(K, "Navoiy forsiy she’rlarini qaysi taxallus bilan yozgan?", "Foniy", "Navoiy", "Mashrab", "Bobur", "Forsiy she’rlar – «Foniy» taxallusi bilan.")
q(K, "Navoiyning beshta dostondan iborat shoh asari qaysi?", "«Xamsa»", "«Zafarnoma»", "«Bo‘ston»", "«Tib qonunlari»", "«Xamsa» – besh doston.")
q(K, "Alisher Navoiy nimaning asoschisi hisoblanadi?", "o‘zbek adabiy tilining", "algebra fanining", "miniatura san’atining", "jadidchilikning", "Navoiy – o‘zbek adabiy tilining asoschisi.")
q(K, "Navoiy 4 yoshidan qayerda ilm o‘rgandi?", "maktabda", "saroyda", "bozorda", "kemada", "4 yoshidan maktabda ilm o‘rgandi.")
q(K, "Kamoliddin Behzod kim bo‘lgan?", "buyuk miniaturachi rassom", "astronom", "sarkarda", "shifokor", "Behzod – buyuk miniaturachi rassom.")
q(K, "Nafis qilib ishlangan kichik hajmli tasviriy asar nima deyiladi?", "miniatura", "haykal", "mozaika", "freska", "Miniatura – kichik nafis tasviriy asar.")
q(K, "Toshkentdagi qaysi institutga Behzod nomi berilgan?", "Milliy rassomlik va dizayn institutiga", "Tibbiyot institutiga", "Texnika universitetiga", "Konservatoriyaga", "Milliy rassomlik va dizayn instituti.")
q(K, "Behzod qaysi kutubxonaga rahbar etib tayinlangan?", "Husayn Boyqaroning davlat kutubxonasiga", "Ulug‘bek kutubxonasiga", "Ma’mun kutubxonasiga", "Luvr kutubxonasiga", "Husayn Boyqaroning davlat kutubxonasiga.")
tf(K, "Navoiy 15 yoshidanoq she’rlari bilan elga tanilgan.", True, "15 yoshida turkiy va forsiy she’rlari bilan tanildi.")

# 26-mavzu. Yevropada ilm-fan kashfiyotlari
K = 'e5p26'
q(K, "Olamning markazi Quyosh ekanligini kim isbotlagan?", "Nikolay Kopernik", "Ptolemey", "Galiley", "Kolumb", "Polshalik astronom Nikolay Kopernik.")
q(K, "Nikolay Kopernik qaysi davlatdan bo‘lgan?", "Polshadan", "Italiyadan", "Gretsiyadan", "Angliyadan", "Kopernik – polshalik olim.")
q(K, "«Yer olam markazidir» degan qoidani kim fanga kiritgan?", "Ptolemey", "Kopernik", "Bruno", "Galiley", "II asrda yunon olimi Ptolemey.")
q(K, "Kopernikka ko‘ra nima nima atrofida aylanadi?", "Yer Quyosh atrofida", "Quyosh Yer atrofida", "Oy Quyosh atrofida", "Yer harakatsiz", "Yer Quyosh atrofida aylanadi.")
q(K, "Kopernikning kitobi qanday nomlangan?", "«Osmon jismlarining aylanishi haqida»", "«Tib qonunlari»", "«Ulug‘bek ziji»", "«Geografiya»", "«Osmon jismlarining aylanishi haqida».")
q(K, "«Olam cheksiz» degan fikrni kim aytgan?", "Jordano Bruno", "Ptolemey", "Kolumb", "Kopernik", "Italiyalik olim Jordano Bruno.")
q(K, "Jordano Bruno qaysi yili gulxanda yoqib yuborilgan?", "1600-yilda", "1633-yilda", "1492-yilda", "1543-yilda", "1600-yilda.")
q(K, "Kopernik fikrini teleskop orqali kim isbotlagan?", "Galileo Galiley", "Jordano Bruno", "Ptolemey", "Kolumb", "Galiley o‘zi yaratgan teleskop bilan.")
q(K, "Osmon jismlarini kuzatish uchun asbob nima deyiladi?", "teleskop", "mikroskop", "kompas", "barometr", "Teleskop – osmon jismlarini kuzatadi.")
q(K, "Bruno va Galiley qaysi davlat olimlari?", "Italiya", "Polsha", "Fransiya", "Ispaniya", "Ikkalasi ham Italiya olimlari.")
tf(K, "Kopernikning kitobi cherkov tomonidan taqiqlab qo‘yilgan.", True, "Kitob cherkovning qahriga uchradi.")

# 27-mavzu. Turkiston ma’rifatparvarlari
K = 'e5p27'
q(K, "Yurtimizda ma’rifatparvarlar qanday atalgan?", "jadidlar", "arxeologlar", "sarkardalar", "savdogarlar", "Ma’rifatparvarlar – jadidlar.")
q(K, "«Jadid» so‘zi qanday ma’noni anglatadi?", "yangi", "eski", "katta", "kichik", "Jadid (arabcha) – yangi.")
q(K, "Jadidlar dastlab qanday maktablar ochdilar?", "yangi usul (usuli jadid) maktablari", "harbiy maktablar", "sport maktablari", "musiqa maktablari", "Yangi usul maktablari.")
q(K, "Turkiston jadidchilik harakatining asoschisi kim?", "Mahmudxo‘ja Behbudiy", "Abdulla Avloniy", "Alisher Navoiy", "Islom Karimov", "Asoschisi – Mahmudxo‘ja Behbudiy.")
q(K, "Behbudiy qaysi shaharda tug‘ilgan?", "Samarqandda", "Toshkentda", "Buxoroda", "Xivada", "1875-yilda Samarqandda.")
q(K, "Behbudiyning mashhur sahna asari qaysi?", "«Padarkush»", "«Xamsa»", "«Birinchi muallim»", "«Zafarnoma»", "«Padarkush» katta shuhrat qozondi.")
q(K, "Behbudiy qaysi jurnalni nashr ettirgan?", "«Oyina»", "«Turon»", "«Samarqand»", "«Yer yuzi»", "«Samarqand» gazetasi va «Oyina» jurnali.")
q(K, "Abdulla Avloniy qaysi shaharda tug‘ilgan?", "Toshkentda", "Samarqandda", "Buxoroda", "Qo‘qonda", "1878-yilda Toshkentda.")
q(K, "Avloniy tuzgan teatr jamoasi qanday atalgan?", "«Turon»", "«Oyina»", "«Padarkush»", "«Samarqand»", "«Turon» teatr jamoasi.")
q(K, "Qaysi darslik Abdulla Avloniyga tegishli?", "«Birinchi muallim»", "«Savod chiqarish kitobi»", "«Yer yuzi»", "«Tib qonunlari»", "«Birinchi muallim», «Ikkinchi muallim», «Turkiy guliston».")
q(K, "Munavvar qori Toshkentda yangi usul maktabini qachon ochgan?", "1901-yilda", "1991-yilda", "1875-yilda", "1931-yilda", "1901-yilda.")
q(K, "«Shahidlar xotirasi» yodgorlik majmuyi qachon bunyod etilgan?", "2000-yilda", "1991-yilda", "1931-yilda", "2020-yilda", "2000-yilda Toshkentda.")
q(K, "O‘zidan kuchli davlat tomonidan bosib olingan mamlakat nima deyiladi?", "mustamlaka", "respublika", "akademiya", "imperiya", "Mustamlaka – bosib olingan mamlakat.")

# 28-mavzu. To‘maris va Shiroq jasorati
K = 'e5p28'
q(K, "Massagetlar yurtida kim hukmronlik qilgan?", "malika To‘maris", "Shiroq", "Spitamen", "Muqanna", "Massagetlar malikasi – To‘maris.")
q(K, "Massagetlar yurtiga qaysi fors shohi hujum qilgan?", "Kir II", "Doro I", "Aleksandr", "Chingizxon", "Ahamoniylar shohi Kir II.")
q(K, "Kir II Amudaryoni qaysi yili kechib o‘tgan?", "mil. avv. 530-yilda", "mil. avv. 519-yilda", "mil. avv. 329-yilda", "milodiy 715-yilda", "Mil. avv. 530-yilda.")
q(K, "To‘marisning o‘g‘li kim edi?", "Sparganis", "Shiroq", "Spitamen", "Jaloliddin", "To‘marisning o‘g‘li – Sparganis.")
q(K, "Kir II Sparganisni qanday yo‘l bilan asirga oldi?", "hiyla yo‘li bilan", "ochiq jangda", "savdo yo‘li bilan", "do‘stlik bilan", "Kir II hiyla yo‘li bilan asirga oldi.")
q(K, "Hal qiluvchi jangda Kir II bilan nima bo‘ldi?", "o‘ldirildi", "qochib ketdi", "g‘alaba qildi", "asirga tushdi", "Jangda Kir II o‘ldirildi.")
q(K, "Saklar yurtiga qaysi fors shohi hujum qilgan?", "Doro I", "Kir II", "Aleksandr", "Kserks", "Mil. avv. 519-yilda Doro I.")
q(K, "Shiroq dushmanni qanday aldadi?", "ularni cho‘l ichkarisiga boshlab bordi", "ularga oltin berdi", "ularni daryoga cho‘ktirdi", "ular bilan do‘st bo‘ldi", "Shiroq forslarni cho‘lga boshlab, halokatga uchratdi.")
q(K, "Shiroq Doro I ni ishontirish uchun nima qildi?", "quloq va burnini kesdirdi", "qilichini sindirdi", "otini sotdi", "uyini yoqdi", "Shiroq quloq-burnini kesishlarini talab qildi.")
q(K, "Ahamoniylar sulolasi qayerda hukmronlik qilgan?", "qadimgi Eronda", "Misrda", "Xitoyda", "Makedoniyada", "Mil. avv. 558–330-yillarda qadimgi Eronda.")
q(K, "«O‘lpon» so‘zi qanday ma’noni anglatadi?", "soliq", "qo‘shin", "qal’a", "sovg‘a", "O‘lpon – soliq.")
tf(K, "Shiroq o‘z xalqini bosqinchilardan saqlab qoldi.", True, "Shiroq halok bo‘ldi, lekin xalqini saqlab qoldi.")

# 29-mavzu. Spitamenning qahramonligi
K = 'e5p29'
q(K, "Makedoniyalik Aleksandr qaysi davlat hukmdori edi?", "Makedoniya", "Eron", "Misr", "Rim", "Yevropadagi Makedoniya davlati hukmdori.")
q(K, "Aleksandr mil. avv. 329-yilda dastlab qaysi hududni bosib oldi?", "Baqtriyani", "Xorazmni", "Misrni", "Xitoyni", "Dastlab Baqtriyani bosib oldi.")
q(K, "Marokanda hozirgi qaysi shahar?", "Samarqand", "Buxoro", "Toshkent", "Termiz", "Marokanda – hozirgi Samarqand.")
q(K, "Aleksandrga qarshi kurashga kim rahbarlik qilgan?", "Spitamen", "Shiroq", "Muqanna", "To‘maris", "Sug‘diyonalik lashkarboshi Spitamen.")
q(K, "Spitamen boshchiligidagi ozodlik kurashi necha yil davom etgan?", "uch yil", "bir yil", "o‘n yil", "o‘ttiz yil", "Kurash uch yil davom etdi.")
q(K, "Yurtdoshlari Spitamenni nima deb atashgan?", "Qoplon", "Sher", "Burgut", "Bo‘ri", "Spitamen – «Qoplon».")
q(K, "Aleksandr Spitamenga nimani in’om etmoqchi bo‘ldi?", "Sug‘diyona hokimligini", "oltin tojni", "kemani", "saroyni", "Sug‘diyona hokimligini taklif qildi, Spitamen rad etdi.")
q(K, "Aleksandr Spitamenni qanday yengdi?", "xoinlar yordamida hiyla bilan", "ochiq jangda", "duelda", "dengizda", "Vatan xoinlari yordamida hiyla bilan.")
q(K, "Spitamen qachon halok bo‘ldi?", "mil. avv. 328-yilda", "mil. avv. 530-yilda", "milodiy 769-yilda", "milodiy 1221-yilda", "Mil. avv. 328-yilda.")
q(K, "Aleksandr necha yoshida vafot etgan?", "33 yoshida", "63 yoshida", "20 yoshida", "50 yoshida", "Bezgak kasaliga chalinib, 33 yoshida.")
tf(K, "Aleksandr vafotidan so‘ng uning davlati parchalanib ketdi.", True, "U asos solgan davlat parchalanib ketdi.")

# 30-mavzu. Arablarga qarshi xalq ozodlik kurashi
K = 'e5p30'
q(K, "VIII asrda Vatanimizni qaysi davlat bosib olishga kirishdi?", "Arab xalifaligi", "Fors podsholigi", "Makedoniya", "Mo‘g‘ullar davlati", "VIII asrda Arab xalifaligi.")
q(K, "Arab bosqinchilik yurishiga qaysi sarkarda rahbarlik qilgan?", "Qutayba ibn Muslim", "Chingizxon", "Kir II", "Aleksandr", "Tajribali arab sarkardasi Qutayba ibn Muslim.")
q(K, "Arablar yurtimizda qaysi yili hukmronlik o‘rnatgan?", "715-yilda", "769-yilda", "1219-yilda", "622-yilda", "715-yilda.")
q(K, "Arablar yurtimizni qanday atashgan?", "Movarounnahr", "Turkiston", "Turon", "Sug‘diyona", "Movarounnahr – «daryoning narigi tomoni».")
q(K, "Muqanna qo‘zg‘oloni qaysi yili boshlangan?", "769-yilda", "715-yilda", "783-yilda", "1221-yilda", "769-yilda.")
q(K, "Muqannaning asl ismi nima?", "Hoshim ibn Hakim", "Qutayba ibn Muslim", "Najmiddin Kubro", "Alouddin Muhammad", "Asl ismi – Hoshim ibn Hakim.")
q(K, "Muqanna yuzini nima bilan bekitib yurgan?", "niqob bilan", "ro‘mol bilan", "qalqon bilan", "qo‘l bilan", "U doim yuzini niqob bilan bekitgan.")
q(K, "Muqanna qo‘zg‘oloni tarixga qanday nom bilan kirgan?", "«Oq kiyimlilar qo‘zg‘oloni»", "«Qora kiyimlilar qo‘zg‘oloni»", "«Qizil bayroq qo‘zg‘oloni»", "«Oltin qo‘zg‘olon»", "Qo‘zg‘olonchilar oq kiyim kiygan.")
q(K, "Qo‘zg‘olon qaysi yilgacha davom etgan?", "783-yilgacha", "769-yilgacha", "800-yilgacha", "715-yilgacha", "783-yilgacha davom etdi.")
q(K, "Qo‘zg‘olonchilarning asosiy tayanchi bo‘lgan qal’a qaysi?", "Som qal’asi", "Valiyon qal’asi", "Urganch qal’asi", "Marokanda qal’asi", "Qashqadaryo vohasidagi Som qal’asi.")
tf(K, "Muqanna qo‘zg‘oloni yengilgan bo‘lsa ham, arab bosqinchiligiga zarba berdi.", True, "Qo‘zg‘olon xalq kuchi birlikda ekanini ko‘rsatdi.")

# 31-mavzu. Jaloliddin Manguberdi
K = 'e5p31'
q(K, "«Yakka mo‘g‘ul ulusi» davlati qachon vujudga keldi?", "1206-yilda", "1219-yilda", "1221-yilda", "1231-yilda", "1206-yilda Mo‘g‘ulistonda.")
q(K, "Temuchin qanday unvon bilan atala boshlandi?", "Chingizxon", "Xorazmshoh", "Sohibqiron", "Sulton", "Temuchin – Chingizxon.")
q(K, "Xorazmshohlar davlati hukmdori kim edi?", "Alouddin Muhammad", "Jaloliddin", "Chingizxon", "Ma’mun II", "Hukmdor – Alouddin Muhammad.")
q(K, "Chingizxon Xorazmshohlarga qarshi urushni qachon boshladi?", "1219-yilda", "1206-yilda", "1231-yilda", "1198-yilda", "1219-yilda.")
q(K, "Urganch mudofaasiga kim boshchilik qildi?", "Najmiddin Kubro", "Jaloliddin", "Muqanna", "Temur Malik", "Buyuk alloma Najmiddin Kubro.")
q(K, "Najmiddin Kubroning chaqirig‘i qanday edi?", "«Yo Vatan, yo sharafli o‘lim»", "«To‘g‘rilik najotdir»", "«Ilm – kuch»", "«Oldinga!»", "«Yo Vatan, yo sharafli o‘lim».")
q(K, "Urganchda ko‘cha janglari necha oy davom etdi?", "yetti oy", "bir oy", "bir yil", "uch kun", "Yetti oy davom etdi.")
q(K, "Jaloliddin Manguberdi qaysi yillarda yashagan?", "1198–1231-yillarda", "1336–1405-yillarda", "1441–1501-yillarda", "1394–1449-yillarda", "1198–1231-yillar.")
q(K, "Jaloliddin mo‘g‘ullar ustidan birinchi yirik g‘alabani qayerda qozondi?", "Valiyon qal’asi yonida", "Sind daryosida", "Urganchda", "Samarqandda", "1221-yilda Valiyon qal’asi yonida.")
q(K, "Jaloliddin 45 ming kishilik mo‘g‘ul qo‘shinini qaysi jangda yengdi?", "Parvon jangida", "Sind jangida", "Valiyon jangida", "Urganch jangida", "G‘azna yonidagi Parvon jangida.")
q(K, "Sind jangi qachon bo‘lgan?", "1221-yil noyabrda", "1219-yil yanvarda", "1231-yil avgustda", "1206-yil iyulda", "1221-yilning 24–26-noyabr kunlari.")
q(K, "Jaloliddin tavalludining 800 yilligi qachon nishonlangan?", "1999-yilda", "2000-yilda", "1991-yilda", "2009-yilda", "1999-yilda.")
q(K, "2000-yilda qanday orden ta’sis etildi?", "«Jaloliddin Manguberdi» ordeni", "«Amir Temur» ordeni", "«Do‘stlik» ordeni", "«Mehnat shuhrati» ordeni", "Oliy harbiy mukofot – «Jaloliddin Manguberdi» ordeni.")
tf(K, "Sind jangidan so‘ng Jaloliddin daryoning narigi sohiliga suzib o‘tib ketdi.", True, "Chingizxon uning jasoratiga qoyil qolgan.")
