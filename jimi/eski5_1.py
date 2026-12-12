"""5-sinf «Tarixdan hikoyalar» (eski darslik): Kirish va 1–17-mavzular — sodda savollar."""
from eski5_q import q, tf

# Kirish. O‘zbekiston – Vatanim manim
K = 'e5p0'
q(K, "«Vatan» so‘zi qaysi tildan olingan?", "arab tilidan", "rus tilidan", "ingliz tilidan", "xitoy tilidan", "«Vatan» arabcha so‘z.")
q(K, "«Vatan» so‘zi qanday ma’noni anglatadi?", "ona yurt", "katta shahar", "baland tog‘", "keng dala", "Vatan – ona yurt degani.")
q(K, "Bizning Vatanimiz qaysi davlat?", "O‘zbekiston", "Misr", "Xitoy", "Italiya", "O‘zbekiston – bizning Vatanimiz.")
q(K, "O‘zbekiston o‘tmishda qaysi nomlar bilan atalgan?", "Turon, Movarounnahr, Turkiston", "Misr, Bobil, Rim", "Gretsiya, Afina, Sparta", "Hindiston, Xitoy, Yaponiya", "O‘tmishda Turon, Movarounnahr va Turkiston deb atalgan.")
q(K, "Davlatimiz qancha yillik tarixga ega?", "sal kam uch ming yillik", "yuz yillik", "o‘n yillik", "besh yuz yillik", "Davlatimiz sal kam uch ming yillik tarixga ega.")
q(K, "Darslikda «Muqaddas Vatan» birikmasi qaysi birikma bilan yonma-yon qo‘yilgan?", "«Mo‘tabar ona»", "«Katta shahar»", "«Baland tog‘»", "«Keng daryo»", "Vatan ham ona kabi yagonadir.")
q(K, "O‘zbekiston dunyoning rivojlangan nechta davlatidan biri bo‘lishga intilmoqda?", "50 ta", "5 ta", "10 ta", "100 ta", "Rivojlangan 50 ta davlat qatoriga kirishga intilmoqda.")
q(K, "«O‘z tarixini bilmaydigan, kechagi kunini unutgan millatning kelajagi yo‘q» degan so‘zlar kimga tegishli?", "Islom Karimov", "Alisher Navoiy", "Amir Temur", "Abdulla Qodiriy", "Birinchi prezidentimiz Islom Karimovning «Yuksak ma’naviyat – yengilmas kuch» kitobidan.")
q(K, "Vatanimiz kelajagi kimlar qo‘lida?", "yoshlar qo‘lida", "faqat chet elliklar qo‘lida", "faqat keksalar qo‘lida", "hech kim qo‘lida emas", "Davlatimiz kelajagi siz kabi yoshlar qo‘lida.")
tf(K, "Vatan ham ona kabi yagonadir.", True, "Shuning uchun «Muqaddas Vatan» va «Mo‘tabar ona» yonma-yon turadi.")
tf(K, "Zo‘ravon kuchlar xalqni bo‘ysundirish uchun avvalo uni tili, tarixi va ma’naviyatidan judo qilishga urinadi.", True, "Shuning uchun Vatan tarixini puxta bilish zarur.")

# 1-mavzu. Tarix fani nimani o‘rganadi?
K = 'e5p1'
q(K, "Tarix nima haqidagi fan?", "o‘tmish haqidagi", "yulduzlar haqidagi", "o‘simliklar haqidagi", "raqamlar haqidagi", "Tarix – o‘tmish haqidagi fan.")
q(K, "«Tarix» so‘zi qaysi tildan olingan?", "arab tilidan", "yunon tilidan", "lotin tilidan", "fors tilidan", "«Tarix» – arabcha so‘z.")
q(K, "«Tarix» so‘zi qanday ma’noni anglatadi?", "o‘tmish, o‘tgan voqealar haqida hikoya", "kelajak", "bugungi kun", "sayohat", "Tarix – «o‘tmish», «o‘tgan voqealar haqida hikoya».")
q(K, "Tarix fani nimalar asosida yaratiladi?", "tarixiy manbalar asosida", "ertaklar asosida", "tushlar asosida", "taxminlar asosida", "Tarix fani tarixiy manbalar asosida yaratiladi.")
q(K, "Tarixiy manbalar qanday turlarga bo‘linadi?", "moddiy va yozma", "katta va kichik", "eski va yangi", "oq va qora", "Moddiy (ashyoviy) va yozma manbalar.")
q(K, "Qaysi biri MODDIY manba?", "qazishda topilgan tanga", "tarixiy kitob", "qoyadagi bitik", "eski hujjat", "Tangalar, muhrlar, mehnat qurollari – moddiy manbalar.")
q(K, "Moddiy manbalarni kimlar to‘playdi?", "arxeologlar", "shoirlar", "shifokorlar", "quruvchilar", "Arxeologlar qazish ishlari orqali moddiy manbalarni to‘playdi.")
q(K, "Tarixiy manbalarning muhim va asosiy turi qaysi?", "yozma manbalar", "moddiy manbalar", "og‘zaki manbalar", "rasmlar", "Yozma manbalar – muhim va asosiy tur.")
q(K, "O‘zbekiston tarixiga oid eng qadimgi yozma manba qaysi?", "«Avesto»", "«Alifbe»", "«Xamsa»", "«Boburnoma»", "Eng qadimgi yozma manba – «Avesto» kitobi.")
q(K, "Eski hujjatlar va yozma yodgorliklar saqlanadigan joy nima deyiladi?", "arxiv", "bozor", "stadion", "dorixona", "Arxiv – eski hujjatlar saqlanadigan joy.")
q(K, "Bundan qariyb necha yil avval ayrim xalqlar alifbo yaratganlar?", "besh ming yil", "yuz yil", "ming yil", "o‘n ming yil", "Qariyb besh ming yil avval.")
tf(K, "Tarixiy manba – inson qo‘li bilan yaratilgan barcha narsalar, yozib qoldirilgan ma’lumotlar va kitoblardir.", True, "Bu – tarixiy manbaning ta’rifi.")

# 2-mavzu. Amaliy dars
K = 'e5p2'
q(K, "Viloyat, shahar, tuman va qishloq nomlarining ma’nosini qaysi fan o‘rganadi?", "toponimika", "arxeologiya", "astronomiya", "tibbiyot", "Toponimika – joy nomlarining ma’nosini o‘rganadi.")
q(K, "Amaliy darsda o‘quvchilar avvalo nimani yozadi?", "o‘z viloyati, shahri, qishlog‘i tashkil topgan sanani", "sevimli taomini", "do‘stlarining ismini", "o‘yinchoqlari ro‘yxatini", "Hududiy birliklarning tashkil topgan sanasi yoziladi.")
q(K, "Amaliy darsda mustaqillik yillariga oid qanday topshiriq bor?", "o‘z hududida nimalar bunyod etilganini aniqlash", "chet el shaharlarini sanash", "she’r yodlash", "rasm chizish", "Mustaqillik yillarida nimalar bunyod etilgani aniqlanadi.")
q(K, "Amaliy darsda qanday mashhur kishilarning nomlari yoziladi?", "O‘zbekiston qahramonlari, olimlar, yozuvchilar", "multfilm qahramonlari", "faqat sportchilar", "faqat chet elliklar", "Qahramonlar, olimlar, yozuvchilar, shoirlar, deputatlar.")
q(K, "Amaliy dars oxirida o‘quvchi nimani qayd etadi?", "Vatan ravnaqi uchun kim bo‘lmoqchiligini", "qancha uxlashini", "qaysi o‘yinni yoqtirishini", "nima yeyishini", "Vatan ravnaqiga xizmat qilish uchun kim bo‘lmoqchiligini.")
tf(K, "O‘qituvchi sharoitga qarab amaliy dars topshiriqlarini o‘zgartirishi mumkin.", True, "Darslikdagi izohda shunday deyilgan.")

# 3-mavzu. Kalendarlar tarixidan
K = 'e5p3'
q(K, "«Kalendar» so‘zi qaysi tildan olingan?", "lotin tilidan", "arab tilidan", "turk tilidan", "xitoy tilidan", "«Kalendar» – lotincha so‘z.")
q(K, "«Kalendar» so‘zi qanday ma’noni anglatadi?", "har oyning birinchi kuni", "yilning oxiri", "kechasi", "bayram", "Kalendar – «har oyning birinchi kuni».")
q(K, "Kalendar o‘zbek tilida yana nima deb ataladi?", "taqvim", "xarita", "globus", "soat", "Kalendar – taqvim.")
q(K, "Dastlabki kalendar qayerda yaratilgan?", "Qadimgi Misrda", "Qadimgi Xitoyda", "Qadimgi Rimda", "Qadimgi Hindistonda", "Dastlabki kalendar Qadimgi Misrda yaratildi.")
q(K, "Misrliklar kalendar yaratishiga qaysi daryo sabab bo‘lgan?", "Nil", "Amudaryo", "Volga", "Dunay", "Nil toshqinlarini oldindan bilish kerak edi.")
q(K, "Misrliklar yilni nechta oyga bo‘lgan?", "12 ta", "10 ta", "6 ta", "24 ta", "365 kunni 30 kundan 12 oyga bo‘lganlar.")
q(K, "Yuliy kalendarini kim joriy etgan?", "Yuliy Sezar", "Grigoriy", "Aleksandr", "Xammurapi", "Rim hukmdori Yuliy Sezar mil. avv. 46-yilda.")
q(K, "Yuliy Sezar yil boshini qaysi kunga ko‘chirgan?", "1-yanvarga", "21-martga", "1-sentabrga", "31-dekabrga", "Yil boshi 1-yanvarga ko‘chirildi.")
q(K, "Kabisa yilida fevral oyi necha kun bo‘ladi?", "29 kun", "28 kun", "30 kun", "31 kun", "4 yilda bir marta fevral 29 kun.")
q(K, "Grigoriy kalendari qaysi yili joriy etilgan?", "1582-yilda", "1991-yilda", "46-yilda", "622-yilda", "1582-yilda yangi kalendar joriy etildi.")
q(K, "Hozir O‘zbekistonda qaysi kalendardan foydalaniladi?", "Grigoriy kalendaridan", "Misr kalendaridan", "Yuliy kalendaridan", "Bobil kalendaridan", "Ko‘p davlatlarda, jumladan O‘zbekistonda – Grigoriy kalendari.")
q(K, "Kunduz ham, tun ham 12 soatga teng bo‘ladigan kun nima deyiladi?", "tengkunlik", "bayram", "kabisa", "dam olish kuni", "Tengkunlik – kun va tun teng bo‘lgan kun.")

# 4-mavzu. Xronologiya haqida
K = 'e5p4'
q(K, "«Xronologiya» so‘zi qaysi tildan olingan?", "yunon tilidan", "arab tilidan", "fors tilidan", "rus tilidan", "Yunoncha «xronos» va «logos» so‘zlaridan.")
q(K, "«Xronos» so‘zi nimani anglatadi?", "vaqt", "fan", "yer", "suv", "Xronos – vaqt.")
q(K, "«Logos» so‘zi nimani anglatadi?", "fan", "vaqt", "shahar", "kitob", "Logos – fan.")
q(K, "Xronologiya qanday fan?", "tarixiy hodisalar vaqtini aniqlovchi fan", "yulduzlarni o‘rganuvchi fan", "hayvonlarni o‘rganuvchi fan", "tillarni o‘rganuvchi fan", "Xronologiya – hodisalarning ro‘y bergan vaqtini aniqlaydi.")
q(K, "O‘tmish qanday davrlarga bo‘lib o‘rganiladi?", "Qadimgi, O‘rta asrlar, Yangi va Eng yangi tarix", "Bahor, yoz, kuz, qish", "Ertalab, tush, kech", "Kichik va katta tarix", "To‘rt davr: Qadimgi, O‘rta asrlar, Yangi, Eng yangi.")
q(K, "Voqealar vaqtini aniqlashda tarixchilar qaysi fanga murojaat qiladilar?", "xronologiyaga", "geografiyaga", "biologiyaga", "kimyoga", "Vaqtni aniqlashda xronologiyaga murojaat qilinadi.")
q(K, "Tarixiy voqealarni o‘rganishda nimaga harakat qilish kerak?", "har bir voqeadan xulosa chiqarish va ibrat olishga", "faqat sanalarni yodlashga", "voqealarni unutishga", "faqat rasmlarni ko‘rishga", "Har bir voqeadan xulosa chiqarib, ibrat olish kerak.")
tf(K, "Tarixiy sanalarni bilmay turib tarix fanini mukammal yaratib bo‘lmaydi.", True, "Vaqtni aniqlash juda muhim.")
tf(K, "Tarixiy voqealar hech qanday asossiz tarixga yozilib qoladi.", False, "Hech bir tarixiy voqea asossiz tarixga yozilmaydi.")

# 5-mavzu. Tarixda yil hisobi
K = 'e5p5'
q(K, "«Milod» so‘zi qanday ma’noni anglatadi?", "tug‘ilish", "o‘lim", "urush", "bayram", "Milod – arabcha «tug‘ilish».")
q(K, "Milodiy yil hisobiga kim tug‘ilgan yil asos qilib olingan?", "Iso payg‘ambar", "Yuliy Sezar", "Aleksandr", "Zardusht", "Iso payg‘ambar tug‘ilgan yil asos qilingan.")
q(K, "Tarix kitoblarida «milod» so‘zi o‘rnida qaysi so‘z ham ishlatiladi?", "era", "asr", "davr", "kalendar", "«Era» – yil hisobining boshi.")
q(K, "Bir asr necha yilga teng?", "100 yilga", "10 yilga", "1000 yilga", "50 yilga", "Bir asr – yuz yil.")
q(K, "Asrlar qaysi raqamlar bilan yoziladi?", "Rim raqamlari bilan", "arab raqamlari bilan", "harflar bilan", "rasmlar bilan", "Asr Rim raqamida yoziladi.")
q(K, "XXI asr qachon boshlangan?", "2001-yil 1-yanvarda", "2000-yil 1-yanvarda", "1991-yil 1-sentabrda", "2010-yil 1-yanvarda", "XXI asr 2001-yilning 1-yanvaridan boshlandi.")
q(K, "Qadimgi yunonlarda yil hisobi nimadan boshlangan?", "birinchi Olimpiya o‘yinlari o‘tkazilgan yildan", "Rim shahri qurilgan yildan", "hosil yig‘ilgan kundan", "Nil toshqinidan", "Birinchi Olimpiya o‘yinlaridan.")
q(K, "Rimliklar yil hisobini nimadan boshlaganlar?", "Rim shahriga asos solingan yildan", "Olimpiya o‘yinlaridan", "Misr kalendaridan", "Iso tug‘ilgan yildan", "Rim shahri asos solingan yildan.")
q(K, "Hijriy yil hisobi qayerda yaratilgan?", "Arabistonda", "Misrda", "Rimda", "Xitoyda", "Hijriy yil hisobi Arabistonda yaratilgan.")
q(K, "Hijriy yil hisobi qaysi yildan boshlangan?", "milodiy 622-yildan", "milodiy 1-yildan", "milodiy 1582-yildan", "mil. avv. 46-yildan", "Muhammad (s.a.v.) 622-yil Makkadan Madinaga hijrat qilgan.")
q(K, "Muchal yil hisobi necha yillik davriy hisob?", "12 yillik", "10 yillik", "100 yillik", "7 yillik", "12 ta hayvon nomi bilan atalgan 12 yillik hisob.")
q(K, "Qaysi hayvon muchal yil hisobidagi 12 hayvon qatoriga KIRADI?", "yo‘lbars", "fil", "sher", "tuya", "Sichqon, sigir, yo‘lbars, quyon, baliq, ilon, ot, qo‘y, maymun, tovuq, it, to‘ng‘iz.")
q(K, "O‘zbekistonda hijriy yil hisobidan nimada foydalaniladi?", "diniy marosim kunlarini belgilashda", "maktab darslarida", "pasport berishda", "ob-havoni aytishda", "Diniy marosimlar kunlarini belgilashda.")

# 6-mavzu. Tarixni o‘rganishda arxeologiyaning o‘rni
K = 'e5p6'
q(K, "Arxeologiya qanday fan?", "o‘tmishni moddiy manbalar asosida o‘rganuvchi fan", "yulduzlarni o‘rganuvchi fan", "hayvonlarni o‘rganuvchi fan", "o‘simliklarni o‘rganuvchi fan", "Arxeologiya – moddiy yodgorliklar asosida o‘tmishni o‘rganadi.")
q(K, "«Arxeologiya» so‘zi o‘zbek tilida qanday ma’noni anglatadi?", "qadimshunoslik", "yerni o‘lchash", "yulduzshunoslik", "tilshunoslik", "Arxeologiya – qadimshunoslik.")
q(K, "Arxeologiya bilan shug‘ullanuvchi olimlar kim deb ataladi?", "arxeologlar", "geograflar", "astronomlar", "shifokorlar", "Arxeolog – qadimshunos.")
q(K, "Arxeologlarning barcha topilmalari nima deb ataladi?", "arxeologiya yodgorliklari", "muzey biletlari", "tarixiy ertaklar", "geografik xaritalar", "Barcha topilmalar arxeologiya yodgorliklari deyiladi.")
q(K, "Olimlar Samarqand shahrining necha yoshda ekanini aniqlagan?", "2750 yosh", "2200 yosh", "500 yosh", "1000 yosh", "Samarqand – 2750 yoshda.")
q(K, "Toshkent shahri necha yoshda?", "2200 yosh", "2750 yosh", "2700 yosh", "2500 yosh", "Toshkent – 2200 yoshda.")
q(K, "Buxoro va Xiva shaharlari necha yoshda?", "2500 yosh", "2200 yosh", "2750 yosh", "1000 yosh", "Buxoro va Xiva – 2500 yoshda.")
q(K, "O‘zbekistonda arxeologiya fanini rivojlantirgan olim kim?", "Yahyo G‘ulomov", "Jak Iv Kusto", "Eratosfen", "Krates", "Muso Saidjonov va Yahyo G‘ulomovning xizmati katta.")
q(K, "Akvalangni kim yaratgan?", "Jak Iv Kusto", "Yahyo G‘ulomov", "Martin Bexaym", "Ptolemey", "Fransuz olimi Jak Iv Kusto.")
q(K, "Suv ostida nafas olib suzishga imkon beruvchi qurilma nima?", "akvalang", "globus", "kompas", "teleskop", "Akvalang – havo ballonli maxsus qurilma.")
q(K, "Suv ostida qolgan yodgorliklarni qaysi soha o‘rganadi?", "suvosti arxeologiyasi", "astronomiya", "toponimika", "xronologiya", "Suvosti arxeologiyasi.")
tf(K, "Qarshi va Shahrisabz shaharlari 2700 yoshda.", True, "Olimlar Qarshi va Shahrisabzning 2700 yoshda ekanini aniqlagan.")

# 7-mavzu. Dunyo xaritasi tarixi
K = 'e5p7'
q(K, "Yer yuzasining qog‘ozga kichraytirib tushirilgan tasviri nima deyiladi?", "xarita", "globus", "rasm", "kalendar", "Xarita – Yer yuzasining kichraytirilgan tasviri.")
q(K, "Birinchi bo‘lib Yer shari yuzasining xaritasini kim tuzgan?", "Eratosfen", "Krates", "Ptolemey", "Kolumb", "Mil. avv. III asrda yunon olimi Eratosfen.")
q(K, "«Globus» so‘zi qanday ma’noni anglatadi?", "shar", "xarita", "dunyo", "yer", "Globus – lotincha «shar».")
q(K, "Dastlabki globusni kim yaratgan?", "Krates", "Eratosfen", "Beruniy", "Martin Bexaym", "Mil. avv. II asrda yunonistonlik olim Krates.")
q(K, "XV asrda Samarqandda kimning rasadxonasida globus yaratilgan?", "Mirzo Ulug‘bekning", "Amir Temurning", "Beruniyning", "Navoiyning", "Mirzo Ulug‘bek rasadxonasida.")
q(K, "«Yer olmasi» deb atalgan globusni kim yaratgan?", "Martin Bexaym", "Krates", "Ulug‘bek", "Eratosfen", "XV asr oxirida nemis geografi Martin Bexaym.")
q(K, "Qaysi bobomiz o‘z davri uchun mukammal globus yaratgan?", "Abu Rayhon Beruniy", "Alisher Navoiy", "Bobur", "Amir Temur", "Abu Rayhon Beruniy mukammal globus yaratgan.")
q(K, "Siyosiy xaritada nimalar aks etadi?", "davlatlar nomi, chegaralari va poytaxtlari", "faqat tog‘lar", "faqat daryolar", "faqat yulduzlar", "Siyosiy xaritada davlatlar, chegaralar va poytaxtlar.")
q(K, "O‘zbekiston siyosiy-ma’muriy xaritasida nechta viloyat bor?", "12 ta", "10 ta", "14 ta", "7 ta", "Toshkent shahri, Qoraqalpog‘iston va 12 ta viloyat.")
q(K, "Osmon jismlarini kuzatuvchi ilmiy muassasa nima deyiladi?", "rasadxona", "muzey", "kutubxona", "arxiv", "Rasadxona – osmon jismlarini kuzatadi.")
tf(K, "Tarix va geografiya fanlarini xaritasiz o‘rganish juda qiyin.", True, "Bu fanlar xaritasiz qiyin kechadi.")

# 8-mavzu. Qadimgi odamlar va ularning manzilgohlari
K = 'e5p8'
q(K, "Olimlar hisobiga ko‘ra odam Yer yuzida qachon paydo bo‘lgan?", "3–2 million yil oldin", "1000 yil oldin", "100 yil oldin", "10 ming yil oldin", "Bundan 3–2 million yillar oldin.")
q(K, "Dastlabki odam suyak qoldiqlari ilk bor qaysi qit’adan topilgan?", "Afrikadan", "Yevropadan", "Amerikadan", "Avstraliyadan", "Ilk bor Afrikadan, keyin Osiyodan topilgan.")
q(K, "Afrikaning Zinji hududidan topilgan odam qanday ataladi?", "zinjantrop", "sinantrop", "pitekantrop", "neandertal", "Zinjantrop – «Zinji odami».")
q(K, "Insoniyat tarixining boshi nima deb ataladi?", "Tosh asri", "Temir asri", "Oltin asri", "Mis asri", "Ilk mehnat qurollari toshdan yasalgani uchun – Tosh asri.")
q(K, "Indoneziyadan topilgan qadimgi odam qanday ataladi?", "pitekantrop (Yava odami)", "sinantrop", "zinjantrop", "kromanyon", "Pitekantrop – Yava odami.")
q(K, "Xitoydan topilgan qadimgi odam qanday ataladi?", "sinantrop (Xitoy odami)", "pitekantrop", "neandertal", "zinjantrop", "Sinantrop – Xitoy odami.")
q(K, "Qaysi qadimgi odam tabiiy olovni saqlab qolishni o‘ylab topgan?", "sinantrop", "zinjantrop", "kromanyon", "hech biri", "Sinantroplar yong‘indan olovni saqlab qolganlar.")
q(K, "Farg‘ona vodiysidagi qaysi g‘ordan qadimgi odam suyaklari topilgan?", "Selung‘ur g‘oridan", "Lasko g‘oridan", "Altamira g‘oridan", "Kromanyon g‘oridan", "Sinantropga tengdosh suyaklar Selung‘ur g‘oridan.")
q(K, "Neandertal odam suyak qoldiqlari qaysi davlatdan topilgan?", "Germaniyadan", "Fransiyadan", "Xitoydan", "Misrdan", "Germaniyaning Neandertal vodiysidan.")
q(K, "Hozirgi qiyofadagi odam suyaklari topilgan Kromanyon g‘ori qayerda?", "Fransiyada", "Germaniyada", "Ispaniyada", "Xitoyda", "Fransiyaning Kromanyon g‘ori.")
q(K, "Kromanyon odamlari yana qanday ataladi?", "aql-idrokli (ongli) odam", "Yava odami", "Xitoy odami", "Zinji odami", "Kromanyonlar – aql-idrokli, ongli odam.")
q(K, "Qaysi ixtirodan keyin ovchilik yanada rivojlandi?", "o‘q-yoy", "g‘ildirak", "qog‘oz", "kompas", "O‘q-yoy ixtiro qilingach ovchilik rivojlandi.")
tf(K, "Neandertallar vafot etgan odamlarni birinchi bo‘lib dafn etishgan.", True, "Darslikda shunday yozilgan.")

# 9-mavzu. San’atning paydo bo‘lishi
K = 'e5p9'
q(K, "Ilk san’at namunalari qaysilar?", "qoyatoshlarga chizilgan rasmlar", "kitoblar", "haykallar", "kinofilmlar", "Qoyatosh suratlari – ilk san’at namunasi.")
q(K, "Qoyatosh suratlarida eng ko‘p nima tasvirlangan?", "hayvonlarni ovlash manzarasi", "shaharlar", "kemalar", "podsholar", "Eng qadimgi mashg‘ulot – ov manzarasi ko‘p uchraydi.")
q(K, "Altamira g‘ori qaysi davlatda joylashgan?", "Ispaniyada", "Fransiyada", "Italiyada", "Misrda", "Altamira – Ispaniyadagi g‘or.")
q(K, "Lasko g‘ori qaysi davlatda?", "Fransiyada", "Ispaniyada", "Germaniyada", "Gretsiyada", "Lasko – Fransiyadagi g‘or.")
q(K, "Kapovaya g‘ori qayerda joylashgan?", "Boshqirdistonda (Ural tog‘ida)", "Fransiyada", "Ispaniyada", "Xitoyda", "Kapovaya – Uralning Boshqirdiston hududida.")
q(K, "Qoyatosh suratlarini dastlab qaysi odamlar yaratgan?", "kromanyonlar", "zinjantroplar", "sinantroplar", "pitekantroplar", "Mil. avv. 15–8-ming yilliklarda kromanyonlar.")
q(K, "Qadimgi rassomlar bo‘yashda nimadan foydalanishgan?", "tayoqcha yoki hayvon junidan mo‘yqalam", "flomaster", "rangli qalam", "kompyuter", "Tayoqcha yoki hayvon junidan tayyorlangan mo‘yqalam.")
q(K, "O‘zbekistonda nechtadan ortiq qoyatosh suratlari aniqlangan?", "100 dan ortiq", "10 dan ortiq", "1000 dan ortiq", "5 ta", "100 dan ortiq nodir san’at namunasi.")
q(K, "Navoiy viloyatidagi mashhur qoyatosh suratlari qayerdan topilgan?", "Sarmishsoy darasidan", "Selung‘ur g‘oridan", "Siyobcha soyidan", "Ko‘lbuloqdan", "Qoratog‘ tizmasidagi Sarmishsoy darasidan.")
q(K, "Sarmishsoy suratida ovchi qaysi hayvon yordamida buqani ovlagan?", "gepard", "it", "burgut", "ot", "Ov qoploni – gepard yordamida.")
tf(K, "Qoyatosh suratlari yozuv paydo bo‘lishidan oldin yaratilgan.", True, "Bu ularning o‘ziga xos tomoni.")

# 10-mavzu. Yozuv – insoniyatning buyuk kashfiyoti
K = 'e5p10'
q(K, "Kishilar o‘rtasidagi aloqaga xizmat qiladigan yozma belgilar tizimi nima?", "yozuv", "xarita", "kalendar", "tanga", "Yozuv – yozma belgilar tizimi.")
q(K, "Ilk yozuv belgilari dastlab qayerda yaratilgan?", "Osiyo va Shimoliy Afrikada (Misrda)", "Amerikada", "Avstraliyada", "Shimoliy Yevropada", "Osiyo va qadimgi Misr xalqlari yaratgan.")
q(K, "Qo‘rg‘on rasmi va non-tuz qaysi yozuv turiga misol?", "buyumli yozuv", "alifboli yozuv", "so‘z yozuvi", "mixxat", "Non-tuz do‘stlikni anglatgan – buyumli yozuv.")
q(K, "Qadimgi Misr va Xitoy iyerogliflari qaysi yozuv turiga kiradi?", "so‘z yozuvi", "eslatuvchi belgilar", "buyumli yozuv", "alifboli yozuv", "Iyeroglif va mixxat – so‘z yozuvi namunasi.")
q(K, "Rasmli, belgili yozuv nima deyiladi?", "iyeroglif", "alifbo", "harf", "raqam", "Iyeroglif – rasmli, belgili yozuv.")
q(K, "Mixxat qayerda yaratilgan?", "Shumerda", "Finikiyada", "Xitoyda", "Xorazmda", "Shumer mixxati.")
q(K, "Dunyoda birinchi harfli yozuvni kimlar yaratgan?", "finikiyaliklar", "misrliklar", "xitoyliklar", "rimliklar", "Mil. avv. 2-ming yillik o‘rtalarida finikiyaliklar.")
q(K, "Finikiy alifbosi nechta harfdan iborat bo‘lgan?", "22 ta", "33 ta", "26 ta", "10 ta", "Finikiy alifbosi – 22 harf.")
q(K, "Finikiy yozuvi qaysi tomonga qarab yozilgan?", "o‘ngdan chapga", "chapdan o‘ngga", "yuqoridan pastga", "pastdan yuqoriga", "O‘ngdan chapga yozilgan.")
q(K, "«Alifbo» so‘zi qaysi harflarning qo‘shib aytilishidan kelib chiqqan?", "arabcha «alif» va «bo»", "lotincha «a» va «b»", "yunoncha «alfa» va «beta»", "ruscha «a» va «b»", "Arabcha «alif» va «bo» harflari.")
q(K, "Sug‘d alifbosi dastlab nechta harfdan iborat bo‘lgan?", "23 ta", "22 ta", "30 ta", "12 ta", "Sug‘d alifbosi dastlab 23 harf.")
q(K, "Hozir O‘zbekistonda qaysi yozuvga asoslangan alifbodan foydalanilmoqda?", "lotin yozuviga", "sug‘d yozuviga", "finikiy yozuviga", "iyeroglifga", "Lotin yozuviga asoslangan o‘zbek alifbosi.")
tf(K, "Lotin va kirill alifbolari finikiy yozuvidan kelib chiqqan.", True, "Ikkalasi ham finikiy yozuvidan kelib chiqqan.")

# 11-mavzu. «Avesto»
K = 'e5p11'
q(K, "Zardushtiylik dini qayerda vujudga kelgan?", "Qadimgi Xorazmda", "Qadimgi Misrda", "Qadimgi Rimda", "Qadimgi Xitoyda", "Mil. avv. IX–VIII asrlarda Qadimgi Xorazmda.")
q(K, "Zardushtiylik dinining nomi kimning ismidan olingan?", "Zardusht", "Ahuramazda", "Axriman", "Doro", "Asoschisi Zardusht ismidan.")
q(K, "Zardushtiylik dinining muqaddas kitobi qaysi?", "«Avesto»", "«Alifbe»", "«Tarixiy yilnomalar»", "«Geografiya»", "Zardushtiylik kitobi – «Avesto».")
q(K, "«Avesto» qanday ma’noni anglatadi?", "qat’iy o‘rnatilgan qonun-qoidalar", "eski ertaklar", "yulduzlar kitobi", "shohlar tarixi", "«Avesto» – qat’iy o‘rnatilgan qonun-qoidalar.")
q(K, "«Avesto» necha yil avval yaratilgan?", "2700 yil avval", "500 yil avval", "1000 yil avval", "5000 yil avval", "«Avesto» 2700 yil avval Xorazmda yaratilgan.")
q(K, "«Avesto»da dunyoni yaratgan xudo kim deb e’tirof etiladi?", "Ahuramazda", "Axriman", "Zevs", "Gelios", "Ahuramazda – «donishmand», «yuksak».")
q(K, "«Avesto»da yovuzlik homiysi kim?", "Axriman", "Ahuramazda", "Zardusht", "Poseydon", "Barcha yovuzliklarni Axriman yuboradi.")
q(K, "«Avesto» necha ming qoramol terisiga tilla bilan yozilgan?", "12 ming", "1 ming", "100 ming", "500", "12 ming qoramol terisiga yozilgan.")
q(K, "«Avesto»ning katta qismini kim yoqib yuborgan?", "makedoniyalik Aleksandr", "Yuliy Sezar", "Doro I", "Navuxodonosor II", "Aleksandrning bosqinchilik yurishlari chog‘ida.")
q(K, "Zardushtiylikda qaysi to‘rt unsur muqaddas hisoblangan?", "olov, tuproq, suv, havo", "oltin, kumush, mis, temir", "quyosh, oy, yulduz, bulut", "non, tuz, suv, sut", "Olov, tuproq, suv va havo muqaddas.")
q(K, "«Avesto»ning 2700 yilligi qaysi yili nishonlangan?", "2001-yilda", "1999-yilda", "1991-yilda", "2010-yilda", "1999-yilda YUNESKO qaror qildi, 2001-yilda nishonlandi.")
tf(K, "«Avesto»ga ko‘ra ezgulik va yovuzlik kurashida oxir-oqibat ezgulik g‘alaba qozonadi.", True, "Buning uchun kishilar yolg‘on gapirmasligi, va’dasiga vafo qilishi kerak.")

# 12-mavzu. Muzeylar
K = 'e5p12'
q(K, "Tarixiy yodgorliklarni saqlovchi va namoyish qiluvchi muassasa nima?", "muzey", "maktab", "bozor", "kasalxona", "Muzey – yodgorliklarni asrovchi muassasa.")
q(K, "Muzeylarda yig‘ilgan yodgorliklar nima deyiladi?", "kolleksiyalar", "arxivlar", "kalendarlar", "xaritalar", "Muzeydagi yodgorliklar – kolleksiyalar.")
q(K, "Muzeyda ko‘rgazmaga qo‘yilgan buyum nima deyiladi?", "eksponat", "tanga", "manba", "afsona", "Eksponat – ko‘rgazmaga qo‘yilgan buyum.")
q(K, "Muzeylar dastlab qayerda tashkil etilgan?", "ibodatxonalarda", "bozorlarda", "maktablarda", "kemalarda", "Muzeylar dastlab ibodatxonalarda tashkil etilgan.")
q(K, "Ermitaj muzeyi qaysi shaharda?", "Sankt-Peterburgda", "Parijda", "Londonda", "Rimda", "Ermitaj – Sankt-Peterburgda.")
q(K, "Dunyoning eng katta muzeyi Luvr qaysi shaharda?", "Parijda", "Londonda", "Toshkentda", "Moskvada", "Luvr – Parijda.")
q(K, "Luvr binosi dastlab nima vazifasini o‘tagan?", "qirol saroyi", "maktab", "qamoqxona", "bozor", "1546-yilda qurilgan, dastlab qirol saroyi bo‘lgan.")
q(K, "Uffitsi muzeyi qaysi davlatda?", "Italiyada", "Fransiyada", "Germaniyada", "AQShda", "Uffitsi – Italiyada.")
q(K, "Temuriylar tarixi davlat muzeyi qachon bunyod etilgan?", "1996-yilda", "1991-yilda", "2001-yilda", "1546-yilda", "1996-yilda bunyod etildi.")
q(K, "Amir Temurning «Rosti-rusti» shiori qanday ma’noni anglatadi?", "«To‘g‘rilik najotdir»", "«Kuch – adolatda»", "«Bilim – kuch»", "«Vatan – ona»", "«Rosti-rusti» – «To‘g‘rilik najotdir».")
q(K, "O‘zbekiston tarixi davlat muzeyida nechtadan ziyod eksponat bor?", "250 mingdan", "250 tadan", "2 mingdan", "25 tadan", "250 mingdan ziyod eksponat.")
tf(K, "Temuriylar tarixi davlat muzeyi binosi uch qavatli va balandligi 31 metr.", True, "Darslikda shunday berilgan.")

# 13-mavzu. Afsona va rivoyatlar
K = 'e5p13'
q(K, "Afsona nimaning bir turi?", "xalq og‘zaki ijodining", "tarixiy hujjatning", "arxeologik topilmaning", "kalendarning", "Afsona – xalq og‘zaki ijodining bir turi.")
q(K, "«Afsona» so‘zi qaysi tildan olingan?", "fors tilidan", "arab tilidan", "lotin tilidan", "yunon tilidan", "Afsona – forscha: to‘qish, uydirma.")
q(K, "Afsona rivoyatdan nimasi bilan farq qiladi?", "unda mo‘jiza, sehr, hayrat bor", "unda sanalar ko‘p", "u juda uzun bo‘ladi", "u faqat yozma bo‘ladi", "Afsona asosida mo‘jiza va sehr bor.")
q(K, "«Rivoyat» so‘zi arab tilida qanday ma’noni bildiradi?", "hikoya qilmoq", "qo‘shiq aytmoq", "rasm chizmoq", "yozmoq", "Rivoyat – «hikoya qilmoq».")
q(K, "Afsonaga ko‘ra Xudo o‘zbekka qaysi yerni berdi?", "ikki daryo oralig‘idagi yerni", "dengiz bo‘yini", "tog‘ cho‘qqisini", "cho‘lni", "O‘zi uchun olib qo‘ygan ikki daryo oralig‘idagi yerni.")
q(K, "Afsonaga ko‘ra o‘zbek yurtida kuzda dalada qolgan ketmon dastasi bahorda nima qilgan?", "novda chiqargan", "oltinga aylangan", "yo‘qolib qolgan", "chirib ketgan", "Yer shu qadar unumdor bo‘lgan ekan.")
q(K, "Birinchi rivoyatga ko‘ra quyosh haroratidan ham kuchli narsa nima?", "ona mehri", "olov", "yashin", "vulqon", "Quyosh: «Bu – ona mehri».")
q(K, "Ikkinchi rivoyatda ona farzandlarini qutqarish uchun nima qildi?", "ikkala ko‘zini berdi", "qochib ketdi", "oltin berdi", "jang qildi", "Ona ikkilanmasdan ikkala ko‘zini berdi.")
q(K, "«Ona» she’rining muallifi kim?", "Abdulla Oripov", "Hamid Olimjon", "Alisher Navoiy", "Abdulla Qodiriy", "O‘zbekiston Qahramoni, shoir A. Oripov.")
tf(K, "Afsonalar hajm jihatdan katta bo‘ladi va murakkab bayon etiladi.", False, "Afsonalar kichik va juda sodda bayon etiladi.")

# 14-mavzu. Qadimgi shaharlarning paydo bo‘lishi
K = 'e5p14'
q(K, "Shaharlarning paydo bo‘lishi nimaning rivojlanishi bilan bog‘liq?", "hunarmandchilik va savdoning", "ovchilikning", "baliqchilikning", "urushning", "Hunarmandchilik va savdo rivoji bilan.")
q(K, "Dunyoda shaharlar dastlab qayerda paydo bo‘lgan?", "Misrda", "Yevropada", "Amerikada", "Avstraliyada", "Mil. avv. 4-ming yilliklarda Misrda.")
q(K, "Qadimgi Misr poytaxti qaysi shahar edi?", "Memfis", "Bobil", "Afina", "Rim", "Memfis – Qadimgi Misr poytaxti.")
q(K, "Memfis shahrini kim qurgan?", "podsho Menes", "Xammurapi", "Yuliy Sezar", "Xufu", "Misrni birlashtirgan podsho Menes.")
q(K, "Misr hukmdorlari qanday atalgan?", "fir’avnlar", "xonlar", "imperatorlar", "shohlar", "Misr hukmdorlari – fir’avnlar.")
q(K, "Sfinks qanday nom bilan atalgan?", "«dahshat otasi»", "«quyosh o‘g‘li»", "«xudo darvozasi»", "«donolik ma’budasi»", "Sfinks qo‘rquv uyg‘otgani uchun «dahshat otasi».")
q(K, "Sfinksning gavdasi va boshi nimaga o‘xshatilgan?", "gavdasi sherga, boshi odamga", "gavdasi otga, boshi burgutga", "gavdasi filga, boshi sherga", "gavdasi odamga, boshi itga", "Gavdasi sherniki, boshi odamniki.")
q(K, "«Bobil» so‘zi qanday ma’noni anglatadi?", "«Xudoning darvozasi»", "«Katta shahar»", "«Daryo bo‘yi»", "«Oltin uy»", "Bobil – «Xudoning darvozasi».")
q(K, "Bobil hududi hozir qaysi davlat tarkibida?", "Iroq", "Misr", "Eron", "Turkiya", "Bobil hozirgi Iroq hududida.")
q(K, "Afina shahri kimning nomiga qo‘yilgan?", "bilim va donolik ma’budasi Afinaning", "Zevsning", "Geliosning", "Poseydonning", "Afina – bilim va donolik ma’budasi.")
q(K, "Rim shahriga qachon asos solingan?", "mil. avv. 753-yilda", "mil. avv. 46-yilda", "milodiy 622-yilda", "milodiy 1546-yilda", "Mil. avv. 753-yilda.")
q(K, "Rim hozir qaysi davlatning poytaxti?", "Italiyaning", "Gretsiyaning", "Misrning", "Fransiyaning", "Rim – Italiya poytaxti.")
q(K, "Afina hozir qaysi davlatning poytaxti?", "Gretsiyaning (Yunonistonning)", "Italiyaning", "Turkiyaning", "Misrning", "Afina – Gretsiya poytaxti.")

# 15-mavzu. Dunyoning qadimgi davlatlari
K = 'e5p15'
q(K, "Davlat dastlab qayerda tashkil topgan?", "Misrda", "Xitoyda", "Hindistonda", "Rimda", "Mil. avv. 4-ming yillik boshlarida Misrda.")
q(K, "Frot va Dajla daryolari oralig‘i qanday atalgan?", "Mesopotamiya", "Movarounnahr", "Baqtriya", "Lidiya", "Ikki daryo oralig‘i – Mesopotamiya.")
q(K, "Mesopotamiyada qaysi davlat tashkil topgan?", "Bobil", "Misr", "Xorazm", "Rim", "Mesopotamiyada Bobil davlati.")
q(K, "Bobil qaysi podsho davrida eng qudratli davlatga aylandi?", "Xammurapi", "Ashoka", "Menes", "Sin Shi Xuandi", "Podsho Xammurapi davrida.")
q(K, "Xitoyda dastlabki davlatlar qaysi daryo etaklarida vujudga kelgan?", "Xuanxe", "Nil", "Frot", "Amudaryo", "Xuanxe daryosi etaklarida.")
q(K, "Xitoyni yagona davlatga kim birlashtirgan?", "Sin Shi Xuandi", "Ashoka", "Xammurapi", "Menes", "Mil. avv. III asrda Sin Shi Xuandi.")
q(K, "Kompasni birinchi bo‘lib kimlar ixtiro qilgan?", "xitoyliklar", "hindlar", "misrliklar", "yunonlar", "Kompas – xitoyliklar ixtirosi.")
q(K, "Choyni birinchi bo‘lib kimlar yetishtirgan?", "xitoyliklar", "hindlar", "rimliklar", "misrliklar", "Choyni xitoyliklar yetishtirgan.")
q(K, "Hindistonni yagona davlatga kim birlashtirgan?", "podsho Ashoka", "Sin Shi Xuandi", "Xammurapi", "Doro I", "Mil. avv. III asrda Ashoka.")
q(K, "«0» bilan boshlanadigan o‘nta raqamni kimlar kashf etgan?", "hindlar", "xitoyliklar", "misrliklar", "rimliklar", "Hindlar o‘nta raqamni kashf etdi.")
q(K, "O‘zbekiston hududidagi eng qadimgi davlatlar qaysilar?", "Xorazm va Baqtriya", "Misr va Bobil", "Rim va Afina", "Xitoy va Hindiston", "Eng qadimgi davlatlar – Xorazm va Baqtriya.")
q(K, "Qadimgi Xorazm poytaxti qaysi shahar edi?", "Ko‘zaliqir", "Baqtra", "Memfis", "Bobil", "Ko‘zaliqir – Xorazm poytaxti.")
q(K, "Baqtriya davlatining poytaxti qaysi shahar?", "Baqtra", "Ko‘zaliqir", "Samarqand", "Memfis", "Baqtriya poytaxti – Baqtra.")
q(K, "Baqtriya qaysi qimmatbaho toshga boy bo‘lgan?", "la’lga", "olmosga", "marvaridga", "zumradga", "Baqtriya oltin va la’lga boy edi.")

# 16-mavzu. Qadimgi dunyoning yetti mo‘jizasi
K = 'e5p16'
q(K, "Fir’avnlar dafn etilgan piramida shaklidagi maqbaralar qanday atalgan?", "ehromlar", "zikkuratlar", "minoralar", "saroylar", "Maqbaralar – ehromlar.")
q(K, "Eng ulkan ehromni qaysi fir’avn qurdirgan?", "Xufu (Xeops)", "Menes", "Ramzes", "Tutanxamon", "Fir’avn Xufu, yunonlar Xeops deb atagan.")
q(K, "Xufu ehromi uchun qancha tosh sarflangan?", "2 million 500 ming", "500 ming", "10 ming", "100 million", "2,5 million tosh.")
q(K, "Osma bog‘larni qaysi malika barpo ettirgan?", "Semiramida", "Artemida", "Afina", "Kleopatra", "Ossuriya malikasi Semiramida (Shammuramat).")
q(K, "Olimpiya o‘yinlari qaysi xudo sharafiga o‘tkazilgan?", "Zevs", "Gelios", "Poseydon", "Axriman", "Zevs sharafiga 4 yilda bir marta.")
q(K, "Olimpiya o‘yinlari necha yilda bir marta o‘tkazilgan?", "4 yilda", "2 yilda", "10 yilda", "har yili", "4 yilda bir marta.")
q(K, "Zevs haykalining balandligi qancha bo‘lgan?", "12 metr", "120 metr", "35 metr", "2 metr", "Zevs haykali 12 metr edi.")
q(K, "Artemida ibodatxonasi qaysi shaharda qurilgan?", "Efesda", "Afinada", "Rimda", "Bobilda", "Efes shahrida (hozirgi Turkiya).")
q(K, "Rodos shahrida qaysi xudoning haykali qurilgan?", "Quyosh xudosi Geliosning", "Zevsning", "Poseydonning", "Afinaning", "Gelios haykali, balandligi 35 metr.")
q(K, "Aleksandriya mayog‘ining balandligi qancha bo‘lgan?", "120 metr", "12 metr", "35 metr", "46 metr", "Mayoq balandligi 120 metr.")
q(K, "Galikarnas maqbarasi kim xotirasiga qurilgan?", "hukmdor Mavsol", "fir’avn Xufu", "Navuxodonosor II", "Yuliy Sezar", "Mil. avv. 353-yilda vafot etgan Mavsol.")
q(K, "Yetti mo‘jizadan hozirgacha qaysi biri saqlanib qolgan?", "Misr ehromlari", "Zevs haykali", "Aleksandriya mayog‘i", "Osma bog‘lar", "Faqat Misr ehromlari qad ko‘tarib turibdi.")
q(K, "Kemalarga yo‘l ko‘rsatuvchi minora nima deyiladi?", "mayoq", "maqbara", "ehrom", "rasadxona", "Mayoq – kemalarga yo‘l ko‘rsatadi.")

# 17-mavzu. Tangalar – tarix guvohi
K = 'e5p17'
q(K, "Metalldan ishlangan dastlabki pul qanday ataladi?", "tanga", "so‘m", "chek", "kupyura", "Mis, kumush va oltindan ishlangan pul – tanga.")
q(K, "«Tanga» so‘zi qaysi so‘zdan olingan?", "turkiy «tamg‘a» so‘zidan", "arabcha «tarix» so‘zidan", "lotincha «globus» so‘zidan", "forscha «afsona» so‘zidan", "Tanga – turkiy «tamg‘a» so‘zidan.")
q(K, "Tanga dastlab qaysi davlatda paydo bo‘lgan?", "Lidiyada", "Misrda", "Rimda", "Xitoyda", "Mil. avv. VIII–VII asrlarda Lidiyada.")
q(K, "Lidiyaning oltin tangasi qanday atalgan?", "starter", "darik", "dirham", "so‘m", "Lidiya tangasi – starter.")
q(K, "Lidiya tangasiga qaysi hayvon tasviri tushirilgan?", "tulki", "sher", "burgut", "ot", "Muqaddas hisoblangan tulki tasviri.")
q(K, "«Darik» tangasi qaysi podsho davrida joriy etilgan?", "Eron podshosi Doro I", "Yuliy Sezar", "Xammurapi", "Ashoka", "Doro I davrida.")
q(K, "Darik tangasi necha gramm sof oltindan yasalgan?", "8,4 gramm", "1 gramm", "100 gramm", "50 gramm", "Har biri 8,4 gramm sof oltin.")
q(K, "O‘zbekistonning pul birligi qanday ataladi?", "so‘m", "tanga", "dollar", "rubl", "O‘zbekiston pul birligi – so‘m.")
q(K, "So‘m qachon muomalaga kiritilgan?", "1994-yil 1-iyulda", "1991-yil 1-sentabrda", "2001-yil 1-yanvarda", "1996-yil 1-iyulda", "1994-yilning 1-iyulidan.")
q(K, "2009-yilda qaysi shahar yubileyiga 100 so‘mlik tanga zarb etilgan?", "Toshkentning 2200 yilligiga", "Samarqandning 2750 yilligiga", "Buxoroning 2500 yilligiga", "Xivaning 2500 yilligiga", "Toshkent shahrining 2200 yilligiga.")
q(K, "1996-yilda kimning yubileyi munosabati bilan tanga zarb etilgan?", "Amir Temurning 660 yilligi", "Alisher Navoiyning", "Beruniyning", "Ulug‘bekning", "Amir Temur yubileyining 660 yilligi.")
tf(K, "Tangalar savdo aloqalari haqida ham ma’lumot beradi.", True, "Tanganing boshqa davlatlardan topilishi savdo aloqalarini ko‘rsatadi.")
