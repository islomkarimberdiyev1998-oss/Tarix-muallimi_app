from qlib import Topic, PLACES, REG
TOPICS = {}

# 26-mavzu. Afrika mamlakatlari
t = Topic('y11j26', 11126); TOPICS['y11j26'] = t
t.B("2011-yilda iste’foga chiqqan Misr prezidenti kim?", "Husni Muborak", "Muhammad Mursiy", "Abdulfattoh as-Sisi", "Anvar Sadat", "Husni Muborak.")
t.B("Muborakdan keyin prezidentlik saylovida «Musulmon birodarlar» tashkilotidan kim g‘alaba qozondi?", "Muhammad Mursiy", "Abdulfattoh as-Sisi", "Muammar Qazzofiy", "Husni Muborak", "Muhammad Mursiy.")
t.B("M. Mursiy qachon harbiylar tomonidan ag‘darildi?", "2013-yilda", "2011-yilda", "2014-yilda", "2016-yilda", "2013-yilda.")
t.B("2014-yilda Misr prezidenti etib kim saylandi?", "Abdulfattoh as-Sisi", "Muhammad Mursiy", "Husni Muborak", "Mahmud Abbos", "Mudofaa vaziri general Abdulfattoh as-Sisi.")
t.B("As-Sisi qachon uchinchi marta prezident bo‘ldi?", "2023-yil dekabrda", "2018-yilda", "2014-yilda", "2030-yilda", "2023-yil dekabr.")
t.B("2022-yilda Misrda ilmiy tadqiqotlarga ajratilgan mablag‘ YIMning necha foizi edi?", "1,2%", "12%", "0,12%", "5%", "1,2%.")
t.B("Sudanda sanoatda aholining necha foizi band?", "5%", "50%", "25%", "1%", "5%.")
t.B("Qazzofiy davrida Liviyada majburiy maktab ta’limi muddati qanchaga oshirildi?", "6 yildan 9 yilgacha", "4 yildan 6 yilgacha", "9 yildan 11 yilgacha", "8 yildan 12 yilgacha", "6 yildan 9 yilgacha.")
t.B("Qazzofiy hokimiyatga kelguncha Liviyada savodxonlik qancha edi?", "27%", "51%", "90%", "5%", "27% (10 yildan keyin 51%).")
t.B("Qazzofiy necha yil hukmronlik qildi?", "42 yil", "32 yil", "30 yil", "20 yil", "42 yil.")
t.B("2011-yilda Liviya qo‘zg‘olonchilari yordam so‘rab qaysi tashkilotga murojaat qildi?", "NATOga", "Arab ligasiga", "Afrika ittifoqiga", "SHHTga", "NATOga.")
t.B("Liviyada fuqarolar urushi qachon boshlandi?", "2016-yilda", "2011-yilda", "1989-yilda", "2001-yilda", "2016-yilda.")
t.B("1991-yilda ag‘darib tashlangan Efiopiya rahbari kim?", "Mengistu Xayle Mariam", "Mobutu", "Muammar Qazzofiy", "Husni Muborak", "Mengistu Xayle Mariam.")
t.B("1989-yilda etnik asosda fuqarolar urushi boshlangan mamlakat qaysi?", "Liberiya", "Ruanda", "Syerra Leone", "Kongo", "Liberiya.")
t.B("Ruandada qaysi xalqlar o‘rtasidagi kurash genotsidga olib keldi?", "tutsi va xutu", "tamil va sikh", "kurd va arab", "ibo va yoruba", "Tutsi va xutu.")
t.B("Ruandadagi genotsidda nechaga yaqin kishi halok bo‘ldi?", "1 millionga yaqin", "100 mingga yaqin", "10 millionga yaqin", "10 mingga yaqin", "1 millionga yaqin.")
t.B("1997-yilda Kongo Demokratik Respublikasida qaysi diktatorlik rejimi ag‘darildi?", "Mobutu rejimi", "Mengistu rejimi", "Qazzofiy rejimi", "Muborak rejimi", "Mobutu.")
t.B("BMT qaysi mamlakatni dunyoning eng qashshoq mamlakati deb tan oldi?", "Kongo Demokratik Respublikasi", "Liviya", "Misr", "Janubiy Afrika Respublikasi", "Kongo DR.")
t.B("BMT hisobiga ko‘ra 2050-yilga kelib Afrika aholisi qanchaga yetadi?", "2 milliard", "1 milliard", "5 milliard", "800 million", "2 milliard kishiga.")
t.B("Erkaklar va ayollarning jamiyatdagi imkoniyatlari farq qilishi nima deyiladi?", "gender tengsizlik", "etno-konfessional mojaro", "globallashuv", "populizm", "Gender tengsizlik.")
t.NAT("Mursiy siyosati mamlakatda, avvalo armiyada norozilik uyg‘otdi.", "2013-yilda Mursiy harbiylar tomonidan ag‘darildi va qamoqqa olindi", "Mursiy ikkinchi muddatga saylandi", "armiya tarqatildi", "Misr monarxiyaga aylandi", "Mursiy ag‘darildi.")
t.NAT("Qazzofiy davrida neftdan olingan daromad yirik ijtimoiy islohotlarga yo‘naltirildi.", "liviyaliklar Shimoliy Afrikadagi eng ta’minlangan aholiga aylandi", "Liviya eng qashshoq davlatga aylandi", "savodxonlik pasaydi", "aholi kamaydi", "Eng ta’minlangan aholi.")
t.NAT("Sudan chegarasi mustamlaka davrida sun’iy bo‘lingan.", "bu ko‘plab etno-konfessional mojarolarga sabab bo‘lmoqda", "Sudanda hech qanday mojaro yo‘q", "Sudan eng rivojlangan davlatga aylandi", "chegaralar tabiiy bo‘ldi", "Etno-konfessional mojarolar.")
t.NAT("«Sovuq urush» yakunlanib, ikki blok o‘rtasidagi Afrikaga ta’sir uchun kurash tugadi.", "Afrikada bir partiyali tizimdan ko‘p partiyali tizimga o‘tish boshlandi", "barcha Afrika davlatlari marksizmni qabul qildi", "Afrika mustamlakaga qaytdi", "demokratizatsiya to‘xtadi", "Ko‘ppartiyaviylik.")
t.TF("2001–2005-yillarda Liviya inflyatsiyaning pastligi bo‘yicha Ginnes rekordlar kitobiga kiritilgan.", True, "To‘g‘ri.")
t.TF("NATO aralashuvidan keyin Liviyaga tinchlik va farovonlik keldi.", False, "Noto‘g‘ri: tinchlik kelmadi, 2016-yildan fuqarolar urushi boshlandi.")
t.TF4([("Qazzofiy davrida Liviya aholisi 3 barobar ko‘paydi.", True), ("Qazzofiy davrida bolalar o‘limi 9 barobar kamaydi.", True),
       ("Burundida 1 millionga yaqin kishi qochoqqa aylandi.", True), ("Kongo inqirozida Afrikaning boshqa davlatlari hech qanday rol o‘ynamadi.", False)],
      "4-noto‘g‘ri: JAR, Angola, Namibiya, Uganda, Ruanda, Zimbabve hissa qo‘shdi.")
t.MUL([("Misrda 2030-yilgacha barqaror rivojlanish strategiyasi qabul qilingan.", True),
       ("Liberiyadagi urush 1 million aholining qo‘shni davlatlarga qochishiga olib keldi.", True),
       ("Syerra Leonedagi mojaro BMT aralashuvisiz to‘liq hal bo‘ldi.", False)],
      "III noto‘g‘ri: faqat BMT aralashuvi keskinlikni biroz yumshatdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Liberiyada fuqarolar urushi boshlandi", "Mengistu hukumati ag‘darildi", "Kongoda Mobutu rejimi ag‘darildi", "Husni Muborak iste’foga chiqdi", "Mursiy ag‘darildi", "Liviyada fuqarolar urushi boshlandi"],
      "1989 → 1991 → 1997 → 2011 → 2013 → 2016.")
t.MATCH("Rahbarlarni mamlakatlari bilan moslashtiring.", ["Husni Muborak", "Muammar Qazzofiy", "Mengistu Xayle Mariam", "Mobutu"],
        ["Misr", "Liviya", "Efiopiya", "Kongo Demokratik Respublikasi", "Sudan"], 'abcd',
        "Muborak – Misr; Qazzofiy – Liviya; Mengistu – Efiopiya; Mobutu – Kongo.")
t.VENN("Shimoliy Afrika", "Tropik va Janubiy Afrika",
       [("Misr, Liviya, Jazoir, Marokash", 1), ("2011-yildagi Misr va Liviya voqealari", 1),
        ("Ruanda genotsidi", 2), ("Liberiya va Syerra Leonedagi fuqarolar urushlari", 2),
        ("demografik muammo va siyosiy beqarorlik", 3)],
       "Ikkala mintaqada ham beqarorlik va demografik muammolar bor.")
t.MAPN('africa', ['Ruanda', 'Liviya', 'Liberiya', 'Efiopiya'], "1990-yillarda tutsi va xutu xalqlari o‘rtasidagi kurash genotsidga olib kelgan mamlakat xaritada qaysi raqamda?",
       "Ruanda.")

# 27-mavzu. Globallashuv muammolari
t = Topic('y11j27', 11127); TOPICS['y11j27'] = t
t.B("Umumjahon iqtisodiy, siyosiy, diniy va madaniy integratsiyalashuv jarayoni nima deyiladi?", "globallashuv", "modernizatsiya", "urbanizatsiya", "diversifikatsiya", "Globallashuv (globus — Yer shari).")
t.B("Bitta tizim yoki shaklga keltirish nima deyiladi?", "unifikatsiya", "diversifikatsiya", "integratsiya", "izolyatsiya", "Unifikatsiya.")
t.B("Madaniy globallashuvdagi salbiy holatlardan biri sifatida nima ko‘rsatiladi?", "«ommaviy madaniyat»", "xalqaro turizm", "kitoblar", "internet", "«Ommaviy madaniyat».")
t.B("Ko‘plab mamlakatlarda globallashuvga qanday jarayon sifatida qaralmoqda?", "g‘arblashuv", "sharqlashuv", "urbanizatsiya", "industrlashtirish", "G‘arblashuv.")
t.B("Olimlar qachon yadro qurolini ommaviy qo‘llash sivilizatsiyani yo‘q qiladi, degan ogohlantirish bilan chiqdi?", "XX asrning 50-yillarida", "XIX asr oxirida", "XXI asr boshida", "Birinchi jahon urushida", "XX asrning 50-yillarida.")
t.B("2025-yil mayda qaysi ikki yadroviy davlat o‘rtasida mojaro bo‘ldi?", "Hindiston va Pokiston", "AQSH va Xitoy", "Rossiya va Ukraina", "Isroil va Eron", "Hindiston va Pokiston.")
t.B("Hindistondagi texnogen halokat qaysi korxonada yuz bergan?", "Bhopal kimyo zavodida", "Fukusima-1 AESda", "Chernobil AESda", "Tri Mayl Aylend AESda", "Bhopal kimyo zavodi.")
t.B("AQSHdagi qaysi atom elektrostansiyasida halokat bo‘lgan?", "Tri Mayl Aylend", "Chernobil", "Fukusima-1", "Zaporojye", "Tri Mayl Aylend.")
t.B("Yaponiyadagi qaysi AESda halokat yuz bergan?", "Fukusima-1", "Chernobil", "Tri Mayl Aylend", "Bhopal", "Fukusima-1.")
t.B("Yevropadagi eng katta atom elektrostansiyasi qaysi?", "Zaporojye AES", "Chernobil AES", "Fukusima-1 AES", "Tri Mayl Aylend AES", "Zaporojye AES (Ukraina).")
t.B("Ijtimoiy-siyosiy, diniy, milliy maqsadlarga taqiqlangan usullar bilan erishish nazariyasi va amaliyoti nima?", "ekstremizm", "populizm", "liberalizm", "globallashuv", "Ekstremizm.")
t.B("Ekstremizmning eng xavfli shakli nima?", "terrorizm", "populizm", "separatizm", "neokonservatizm", "Terrorizm.")
t.B("Sayyoramizni quyoshning radioaktiv nurlaridan himoya qiluvchi qatlam qaysi?", "ozon qatlami", "litosfera", "gidrosfera", "troposfera", "Ozon qatlami.")
t.B("Atmosferaga ko‘p miqdorda chiqarilishi global iqlim o‘zgarishini boshlab bergan gaz qaysi?", "is gazi", "kislorod", "azot", "geliy", "Is gazi.")
t.B("Parij iqlim kelishuvi qachon qabul qilingan?", "2015-yil 12-dekabrda", "2005-yilda", "2020-yilda", "1997-yilda", "2015-yil 12-dekabr.")
t.B("Uyali telefon antennalari va stansiyalardan taralayotgan to‘lqinlar natijasida nima oshmoqda?", "elektromagnit nurlanish darajasi", "ozon qatlami qalinligi", "okean sathi pasayishi", "muzliklar hajmi", "Elektromagnit nurlanish.")
t.NAT("Zamonaviy axborot tizimlari moliya kapitaliga juda tez harakatlanish imkonini berdi.", "moliyaviy yuksalish va inqirozlar global xarakterga ega bo‘lib bormoqda", "moliyaviy inqirozlar yo‘qoldi", "moliya bozorlari yopildi", "kapital harakati to‘xtadi", "Global inqirozlar.")
t.NAT("Yadro qurolining butun sayyora bo‘ylab tarqalishi kuchaymoqda.", "ko‘p sonli mojarolarda uni qo‘llash xavfi oshmoqda", "urushlar butunlay to‘xtadi", "yadro qurolidan butunlay voz kechildi", "texnogen xavf yo‘qoldi", "Qo‘llash xavfi.")
t.NAT("Ukraina, Yaqin Sharq kabi hududlardan millionlab qochoqlar Yevropaga intildi.", "butun dunyoda terrorizm xavfi keskin oshdi", "terrorizm butunlay yo‘qoldi", "Yevropa chegaralarini ochib, xavf kamaydi", "qochoqlar ortga qaytdi", "Terrorizm xavfi oshdi.")
t.NAT("Sayyoramizda o‘rtacha harorat yil sayin ko‘tarilmoqda.", "qutb muzliklari erib, okean sathi ko‘tarilishi va qirg‘oqbo‘yi shaharlarni suv bosishi kutilmoqda", "muzliklar o‘smoqda", "okean sathi pasaymoqda", "iqlim soviydi", "Okean sathi ko‘tarilishi.")
t.TF("Kimyoviy va bakteriologik qurollarni yaratish nisbatan arzon va nazorat qilish murakkab.", True, "To‘g‘ri.")
t.TF("Globallashuv faqat ijobiy natijalar beradigan, bir xil baholanadigan jarayon.", False, "Noto‘g‘ri: u bir xil baholanishi mumkin bo‘lmagan o‘ta murakkab jarayon.")
t.TF4([("Ishlab chiqarishda globallashuv transmilliy korporatsiyalar asosidagi integratsiyalashgan ishlab chiqarishdir.", True), ("Savdoda globallashuv savdoni liberallashtirishni anglatadi.", True),
       ("Ozon qatlamining buzilishi saraton kasalligi xavfini oshiradi.", True), ("Terroristik tashkilotlar zamonaviy axborot vositalaridan foydalanmaydi.", False)],
      "4-noto‘g‘ri: ekstremistik g‘oyalar ijtimoiy tarmoqlar va saytlar orqali ham yoyilmoqda.")
t.MUL([("Xitoy va Hindiston rolining ortishi ularning ma’naviy qadriyatlarining jahon maydoniga chiqishiga olib kelmoqda.", True),
       ("Shaharlarda katta axborot ta’siri asab-psixologik va yurak-qon tomir kasalliklarini ko‘paytirmoqda.", True),
       ("XXI asr birinchi choragida harbiy xavf-xatarlar to‘liq bartaraf etildi.", False)],
      "III noto‘g‘ri: harbiy xavf-xatarlar to‘liq bartaraf etilmadi, urushlar davom etmoqda.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["olimlarning yadro quroli haqidagi ogohlantirishi (XX asr 50-yillari)", "Parij iqlim kelishuvi", "Hindiston va Pokiston o‘rtasidagi mojaro"],
      "50-yillar → 2015 → 2025.")
t.MATCH("Texnogen halokatlarni mamlakatlari bilan moslashtiring.", ["Bhopal kimyo zavodi", "Tri Mayl Aylend AES", "Chernobil AES", "Fukusima-1 AES"],
        ["Hindiston", "AQSH", "SSSR", "Yaponiya", "Fransiya"], 'abcd',
        "Bhopal – Hindiston; Tri Mayl Aylend – AQSH; Chernobil – SSSR; Fukusima-1 – Yaponiya.")
t.VENN("Ekstremizm", "Terrorizm",
       [("maqsadlarga taqiqlangan usullar bilan erishish nazariyasi va amaliyoti", 1), ("«g‘oyaviy» jinoyatchilar g‘oyalarini yoshlar ongiga singdiradi", 1),
        ("aholini qo‘rqitish orqali qarorlar qabul qilishga ta’sir", 2), ("aholi to‘plangan joyda portlatish, ommaviy qatl", 2),
        ("insoniyatning ijtimoiy qadriyatlariga katta zarar yetkazadi", 3)],
       "Ikkalasi bir-biri bilan uzviy bog‘langan, jamiyatga zarar yetkazadi.")
t.MAPN('globe', ['Zaporojye', 'Fukusima', 'Bhopal', 'Tri Mayl Aylend'], "Urush ketayotgan Ukrainada joylashgan, raketa hujumlari dunyoni tashvishga solgan Yevropadagi eng katta AES xaritada qaysi raqamda?",
       "Zaporojye AES.")
