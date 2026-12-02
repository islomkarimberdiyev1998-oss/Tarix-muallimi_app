from qlib import Topic
TOPICS = {}

# 14-mavzu. 1991–2017-yillarda Italiya
t = Topic('e11j14', 11214); TOPICS['e11j14'] = t
t.B("XX asr 90-yillariga kelib Italiyada qanday jamiyatning asoslari shakllandi?", "postindustrial jamiyatning", "agrar jamiyatning", "industrial jamiyatning", "feodal jamiyatning", "Postindustrial jamiyat.")
t.B("Italiyada sanoatni texnik yangilash jarayonining oldingi safida kimlar bordi?", "kichik xususiy korxonalar", "yirik davlat konsernlari", "chet el kompaniyalari", "harbiy zavodlar", "Kichik xususiy korxonalar.")
t.B("1993-yilgi referendumda Italiya aholisi qaysi saylov tizimidan voz kechish uchun ovoz berdi?", "proporsional tizimdan", "majoritar tizimdan", "monarxiyadan", "federativ tizimdan", "Proporsional tizimdan.")
t.B("Italiya kommunistik partiyasi qachon tarqalib ketdi?", "1991-yilda", "1993-yilda", "1989-yilda", "1996-yilda", "1991-yilda.")
t.B("1992-yil fevralda boshlangan, ommaviy korrupsiyani fosh qilgan kampaniya qanday atalgan?", "«Halol qo‘llar»", "«Toza Italiya»", "«Olg‘a, Italiya!»", "«Qarshilik»", "«Halol qo‘llar».")
t.B("«Halol qo‘llar» kampaniyasi davrida qaysi Italiya prezidenti iste’foga chiqdi?", "Franchesko Kossiga", "Silvio Berluskoni", "Romano Prodi", "Serjo Mattarella", "Franchesko Kossiga.")
t.B("«Halol qo‘llar» kampaniyasida jami necha kishi tergov ro‘yxatiga kiritildi?", "20 ming", "2 ming", "200 ming", "500", "20 ming kishi; uch mingga yaqini qamaldi.")
t.B("1994-yilda «Shimol ligasi» va «Milliy alyans» koalitsiyasi asosida hukumatni kim shakllantirdi?", "Silvio Berluskoni", "Romano Prodi", "Massimo D’Alema", "Matteo Rensi", "Silvio Berluskoni.")
t.B("Korrupsiyaga qarshi kurash e’lon qilgan Berluskoni nima sababdan iste’foga chiqdi?", "soliq qoidalarini buzganlikda ayblandi", "saylovda yutqazdi", "sog‘lig‘i yomonlashdi", "mafiya bilan aloqada ayblandi", "Soliq qoidalarini buzganlikda ayblandi.")
t.B("1996-yildan hokimiyatda kim boshchiligidagi so‘l markazchilar koalitsiyasi turdi?", "Romano Prodi", "Silvio Berluskoni", "Massimo D’Alema", "Franchesko Kossiga", "Romano Prodi.")
t.B("1998-yilda bosh vazir lavozimini egallagan so‘l demokrat kim?", "Massimo D’Alema", "Romano Prodi", "Matteo Rensi", "Silvio Berluskoni", "Massimo D’Alema.")
t.B("Urushdan keyingi ellik yil ichida Italiyada nechta hukumat almashdi?", "60 ta", "6 ta", "20 ta", "100 ta", "60 ta.")
t.B("2014-yil fevraldan Italiya hukumatini kim boshqardi?", "Matteo Rensi", "Romano Prodi", "Jorja Meloni", "Massimo D’Alema", "Matteo Rensi; 2015-yildan ta’lim islohoti.")
t.B("«Milliy alyans» qanday kuchlar birlashmasi edi?", "neofashistlar va o‘ng natsionalistlar", "kommunistlar va sotsialistlar", "«Yashillar» va liberallar", "xristian-demokratlar", "Neofashistlar va o‘ng natsionalistlar.")
t.NAT("1992-yil fevralda «Halol qo‘llar» kampaniyasi boshlandi.", "ikki yil ichida uch mingga yaqin kishi, jumladan sobiq bosh vazirlar va vazirlar qamoqqa olindi", "korrupsiya butunlay yo‘qoldi", "mafiya hokimiyatga keldi", "kommunistlar hokimiyatga keldi", "Ommaviy qamoqlar.")
t.NAT("1994-yil martdagi parlament saylovlari bo‘lib o‘tdi.", "Qarshilik harakati to‘lqinida shakllangan tizimning qulaganligi namoyon bo‘ldi", "XDP va ISP mutlaq g‘alaba qozondi", "kommunistlar hokimiyatni oldi", "saylovlar bekor qilindi", "Eski tizim quladi, yangi guruhlar chiqdi.")
t.NAT("2000-yilgi mahalliy saylovlarda barcha shimoliy viloyatlarda o‘ng kuchlar g‘olib chiqdi.", "M. D’Alema iste’foga chiqdi", "D’Alema mustahkamlandi", "Italiya YIdan chiqdi", "Prodi qaytdi", "D’Alema iste’fosi.")
t.TF("Siyosiy beqarorlik va hukumatning tez-tez almashishi Italiyaning o‘ziga xos an’anasiga aylandi.", True, "To‘g‘ri.")
t.TF("Mafiya guruhlari boshliqlarining qamalishi jamiyat tomonidan qoralandi.", False, "Noto‘g‘ri: jamiyat buni qo‘llab-quvvatladi.")
t.TF4([("Italiyada davlat institutlarining inqirozi mafiya faoliyati bilan ham bog‘liq edi.", True),
       ("«Halol qo‘llar» kampaniyasida XDP va ISP yetakchilari tergovga tortildi.", True),
       ("Berluskoni hukumati 1999-yilgacha hokimiyatda turdi.", False),
       ("Berluskonidan keyingi hukumat partiyasizlardan tashkil qilindi.", True)],
      "3 – noto‘g‘ri: hukumat 1994-yil oxirigacha tura oldi.")
t.MUL([("Italiyada xizmat ko‘rsatish sohasida band bo‘lganlar soni tez o‘sdi.", True),
       ("Katolik cherkov 2000-yilda o‘ng kuchlarni qo‘llab-quvvatladi.", True),
       ("Romano Prodi koalitsiyasida hech qanday kelishmovchilik bo‘lmagan.", False)],
      "III noto‘g‘ri: ijtimoiy ta’minotni o‘zgartirish masalasida kelishmovchiliklar bo‘ldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Italiya kommunistik partiyasi tarqaldi", "«Halol qo‘llar» kampaniyasi boshlandi", "proporsional saylov tizimidan voz kechish bo‘yicha referendum", "Berluskoni hukumat tuzdi", "Prodi koalitsiyasi hokimiyatga keldi", "D’Alema bosh vazir bo‘ldi"],
      "1991 → 1992 → 1993 → 1994 → 1996 → 1998.")
t.VENN("Silvio Berluskoni", "Romano Prodi",
       [("«Shimol ligasi» va «Milliy alyans» koalitsiyasiga tayangan", 1), ("soliq qoidalarini buzganlikda ayblangan", 1),
        ("so‘l markazchilar koalitsiyasi rahbari", 2), ("1998-yilda iste’foga chiqqan", 2),
        ("Italiya hukumatini boshqargan", 3)],
       "Berluskoni – o‘ng koalitsiya, soliq; Prodi – so‘l markazchilar, 1998; ikkalasi hukumat boshlig‘i.")
t.MAPN('italy', ['Rim', 'Milan', 'Neapol', 'Palermo'],
       "Italiya poytaxti xaritada qaysi raqamda?",
       "1 – Rim.", ask_idx=0)

# 15-mavzu. Osiyo, Afrika va Lotin Amerikasi mamlakatlari rivojlanishining asosiy yo‘nalishlari
t = Topic('e11j15', 11215); TOPICS['e11j15'] = t
t.B("Yer yuzi aholisining necha foizi Osiyo, Afrika va Lotin Amerikasi mamlakatlarida yashaydi?", "75%", "50%", "25%", "90%", "75% i.")
t.B("Xarid qilish qobiliyati pariteti bo‘yicha jahon YIMning taxminan qancha qismi Osiyo, Afrika va Lotin Amerikasiga to‘g‘ri keladi?", "40%", "75%", "10%", "60%", "Taxminan 40%.")
t.B("XX asr oxirida Sahroyi Kabirdan janubdagi 43 ta Afrika mamlakatining nechtasida aholi jon boshiga daromad o‘sdi?", "8 tasida", "2 tasida", "20 tasida", "40 tasida", "Faqat 8 tasida.")
t.B("XX asr oxirida 16 ta arab mamlakatining nechtasida aholi jon boshiga daromad o‘sishi kuzatildi?", "2 tasida", "8 tasida", "10 tasida", "16 tasida", "Faqat 2 tasida.")
t.B("Turkiy tilli davlatlarning birinchi sammiti kimning tashabbusi bilan qayerda o‘tdi?", "Turgut O‘zal tashabbusi bilan Anqarada", "Nursulton Nazarboyev tashabbusi bilan Ostonada", "Haydar Aliyev tashabbusi bilan Bokuda", "Islom Karimov tashabbusi bilan Toshkentda", "Turgut O‘zal, Anqara (1992).")
t.B("Rivojlanayotgan mamlakatlar qoloqligining birinchi o‘rindagi sababi sifatida XX asr oxiridagi qaysi hodisa ko‘rsatiladi?", "«demografik portlash»", "«sovuq urush»", "mustamlakachilik", "globallashuv", "«Demografik portlash».")
t.B("Afrika aholisi 1955-yilda qancha bo‘lgan?", "252 million", "1,54 milliard", "52 million", "800 million", "252 mln; 2025-yilga kelib 1,54 mlrd.")
t.B("Nisbatan past rivojlangan mamlakatlar guruhida YIMning qancha qismini agrar soha tashkil qiladi?", "2/3 qismini", "1/10 qismini", "1/3 qismini", "deyarli hammasini", "2/3 qismi.")
t.B("Iqtisodiy o‘sish darajasi o‘rtacha bo‘lgan ikkinchi guruhga qaysi mamlakatlar kiradi?", "Misr, Jazoir, Tunis, Filippin, Kolumbiya, Peru", "Gaiti, Gonduras, Nikaragua, Boliviya", "Janubiy Koreya, Singapur, Tayvan", "Kambodja, Laos, Myanma, Nepal", "Misr, Jazoir, Tunis va boshqalar.")
t.B("Yangi industrial mamlakatlar qatoriga qaysilar kiradi?", "Janubiy Koreya, Singapur, Tayvan, Gonkong", "Gaiti, Gonduras, Laos", "Misr, Jazoir, Tunis", "Kuvayt, Bahrayn, BAA", "Janubiy Koreya, Singapur, Tayvan, Gonkong, Malayziya va boshqalar.")
t.B("Yangi industrial mamlakatlarda jadal iqtisodiy o‘sishning asosini qaysi sivilizatsiya an’analari tashkil qildi?", "xitoy-konfutsiy sivilizatsiyasi", "islom sivilizatsiyasi", "antik sivilizatsiya", "hind-buddaviylik sivilizatsiyasi", "Mehnatsevarlik, tartib – xitoy-konfutsiy an’analari.")
t.B("Tropik Afrikada deyarli barcha yirik konlar (oltin, olmos, platina) qaysi davlat hududida joylashgan?", "Janubiy Afrika Respublikasi", "Nigeriya", "Kongo", "Misr", "JAR hududida.")
t.B("Lotin Amerikasining qaysi davlati hamon xalqaro yordamga muhtojligicha qolmoqda?", "Gaiti", "Braziliya", "Meksika", "Chili", "Gaiti.")
t.B("Turli mamlakatlarda bir xil sonli valyutaga bir turdagi tovar va xizmatlarni sotib olish nisbati nima deyiladi?", "xarid qilish qobiliyati pariteti", "inflyatsiya", "retsessiya", "konyunktura", "Paritet (lot. paritas – tenglik).")
t.NAT("SSSR tarqalib ketdi.", "undan yordam olib turgan Osiyo, Afrika va Lotin Amerikasi mamlakatlari og‘ir sharoitga tushib qoldi", "bu mamlakatlarga yordam ko‘paydi", "«uchinchi dunyo» kengaydi", "Afrikada urushlar to‘xtadi", "Og‘ir sharoitga tushdi.")
t.NAT("Janubi-g‘arbiy Osiyo mamlakatlarida yirik neft va gaz zaxiralari topildi.", "1980-yillarga kelib ular iqtisodiyotni modernizatsiya qilib, daromad darajasi bo‘yicha ilg‘or mamlakatlarga aylandi", "ular eng kambag‘al mamlakatlarga aylandi", "neft eksporti taqiqlandi", "ular SSSRga qo‘shildi", "Modernizatsiya va yuqori daromad.")
t.NAT("Tibbiyot yutuqlari tufayli o‘rtacha umr ko‘rish ikki barobar o‘sib, bolalar o‘limi kamaydi.", "resurslar cheklangan holda aholi shiddat bilan o‘sib, ko‘plab muammolar manbayiga aylandi", "aholi kamaydi", "barcha muammolar hal bo‘ldi", "ishsizlik yo‘qoldi", "Demografik portlash muammolari.")
t.TF("Yangi industrial mamlakatlar avvalboshdan kapitalistik rivojlanish yo‘lini tanlagan.", True, "To‘g‘ri.")
t.TF("Tropik Afrika mamlakatlarida modernizatsiya uchun sharoit juda qulay edi.", False, "Noto‘g‘ri: sharoit o‘ta noqulay edi.")
t.TF4([("1990-yildan beri Afrikada 27 ta davlat to‘ntarishi amalga oshirilgan.", True),
       ("Chili, Argentina, Urugvay modernizatsiya orqali jadal o‘sish sur’atlarini namoyish qilmoqda.", True),
       ("Past rivojlangan mamlakatlarda sanoat va transport yaxshi rivojlangan.", False),
       ("Rivojlanayotgan mamlakatlar iqtisodiyoti jahon bozoridagi konyunkturaga bog‘liq.", True)],
      "3 – noto‘g‘ri: sanoat va transport yaxshi rivojlanmagan.")
t.MUL([("Yangi industrial mamlakatlarda industrlashtirish qishloq xo‘jaligi hisobiga amalga oshirildi.", True),
       ("Ikkinchi guruh mamlakatlarida milliy burjuaziya mustahkam pozitsiyani egallagan.", True),
       ("Past rivojlangan mamlakatlarda kambag‘allar aholining 10% dan oshmaydi.", False)],
      "III noto‘g‘ri: aholining 60–90% ini yersiz kambag‘allar tashkil qiladi.")
t.CHR("Rivojlanish darajasi bo‘yicha guruhlarni pastdan yuqoriga qarab joylashtiring.",
      ["nisbatan past rivojlangan mamlakatlar (Gaiti, Nepal)", "o‘rtacha rivojlangan mamlakatlar (Misr, Peru)", "yangi industrial mamlakatlar (Janubiy Koreya, Singapur)"],
      "Birinchi guruh → ikkinchi guruh → uchinchi guruh.")
t.VENN("Birinchi guruh (past rivojlangan)", "Uchinchi guruh (yangi industrial)",
       [("YIMning 2/3 qismi agrar soha", 1), ("Gaiti, Gonduras, Nikaragua", 1),
        ("chet el kapitalini jalb qilish yo‘li tanlangan", 2), ("Janubiy Koreya, Singapur, Tayvan", 2),
        ("Osiyo, Afrika va Lotin Amerikasi mamlakatlari", 3)],
       "I – agrar, Gaiti; II – chet el kapitali, Koreya; III – umumiy mintaqa.")
t.MAPN('globe', ['Braziliya', 'Seul', 'Keyptaun', 'Qohira'],
       "Yangi industrial mamlakatlar qatoriga kiruvchi Janubiy Koreyaning poytaxti xaritada qaysi raqamda?",
       "2 – Seul.", ask_idx=1)

# 16-mavzu. 1991–2017-yillarda Xitoy Xalq Respublikasi
t = Topic('e11j16', 11216); TOPICS['e11j16'] = t
t.B("Jahon sotsialistik tizimi tarqalgach qaysi davlat eng yirik sotsialistik davlat sifatida saqlanib qoldi?", "Xitoy Xalq Respublikasi", "Kuba", "Vyetnam", "KXDR", "XXR.")
t.B("1989-yilda talabalar namoyishi bo‘lib o‘tgan Pekindagi markaziy maydon qanday ataladi?", "Tyananmen", "Qizil maydon", "Mustaqillik maydoni", "Xalq maydoni", "Tyananmen maydoni.")
t.B("1989-yilgi Tyananmen voqealarida qancha odam halok bo‘ldi?", "5 mingga yaqin", "50 ga yaqin", "500 ga yaqin", "50 mingga yaqin", "5 mingga yaqin.")
t.B("1992-yilgi XKP XIV syezdida islohotlarning maqsadi qanday belgilandi?", "bozor iqtisodiyotiga asoslangan sotsializm qurish", "kommunizm qurish", "ko‘ppartiyaviylikni joriy etish", "jamoa xo‘jaliklarini tiklash", "Bozor iqtisodiyotiga asoslangan sotsializm.")
t.B("Xitoy islohotlarining «otasi» kim va qachon vafot etdi?", "Den Syaopin, 1997-yilda", "Mao Szedun, 1976-yilda", "Szyan Szemin, 2003-yilda", "Xu Szintao, 2012-yilda", "Den Syaopin, 1997.")
t.B("Den Syaopindan keyin XKPning yangi yetakchisi kim bo‘ldi?", "Szyan Szemin", "Xu Szintao", "Si Szinpin", "Mao Szedun", "Szyan Szemin – kelishuvchanlik siyosati.")
t.B("2003-yildan XKPni kim boshqardi?", "Xu Szintao", "Szyan Szemin", "Si Szinpin", "Den Syaopin", "Xu Szintao.")
t.B("2012-yilda XKP bosh kotibi etib kim saylandi?", "Si Szinpin", "Xu Szintao", "Szyan Szemin", "Li Pen", "Si Szinpin; 2013-yildan XXR Raisi.")
t.B("«Boy bo‘lish – bu juda yaxshi» degan so‘zlar kimga tegishli?", "Den Syaopin", "Mao Szedun", "Si Szinpin", "Xu Szintao", "Den Syaopin.")
t.B("Den Syaopin Xitoyning qirg‘oq bo‘yidagi nechta viloyatini maxsus iqtisodiy zona deb e’lon qildi?", "to‘rtta", "o‘nta", "ikkita", "yigirmata", "To‘rtta.")
t.B("1997-yilda XKP qanday dastur qabul qildi?", "«Davlat sektorini modernizatsiya qilish dasturi»", "«Xitoy orzusi»", "«Made in China – 2025»", "«Bir makon, bir yo‘l»", "Davlat sektorini modernizatsiya qilish dasturi.")
t.B("XX asrning oxirgi yigirma yilida XXR YIMi qanchaga o‘sdi?", "olti barobardan ko‘proq", "ikki barobar", "o‘n barobar", "uch barobar", "Olti barobardan ko‘proq.")
t.B("Xitoy qaysi yili YIM hajmi bo‘yicha Yaponiyani quvib o‘tdi?", "2010-yilda", "2000-yilda", "2008-yilda", "1997-yilda", "2010-yilda.")
t.B("Gonkong 1997-yilgacha qaysi davlat hududi bo‘lgan?", "Britaniya", "Portugaliya", "Yaponiya", "Fransiya", "Britaniya; Makao 1999-yilgacha Portugaliya hududi.")
t.B("Gonkong va Makaoda qanday tamoyil amal qiladi?", "«bir mamlakat, ikki tizim»", "«bir oila – bir farzand»", "«bir makon, bir yo‘l»", "«ikki mamlakat, bir tizim»", "«Bir mamlakat, ikki tizim».")
t.B("2013-yilda Si Szinpin qanday tashabbuslar bilan chiqdi?", "Ipak yo‘li va Dengiz Ipak yo‘li iqtisodiy kamarini yaratish", "Tayvanni qo‘shib olish", "jamoa xo‘jaliklarini tiklash", "«madaniy inqilob»", "Ipak yo‘li va Dengiz Ipak yo‘li – XXI asr iqtisodiy kamari.")
t.NAT("1980-yillardagi islohotlar natijasida iqtisodiy o‘sish yiliga 19–20% ni tashkil qildi.", "inflyatsiya kuchayib, o‘sish sur’ati 9–10% ga tushirildi va optimal deb qabul qilindi", "o‘sish 50% ga yetdi", "islohotlar bekor qilindi", "Xitoy kapitalistik davlatga aylandi", "Inflyatsiya; 9–10% optimal sur’at.")
t.NAT("Xitoyda uzoq yillar «bitta oila – bitta farzand» siyosati olib borildi.", "yoshlar soni keksa avlodga nisbatan kamayib, aholi tez keksaya boshladi", "aholi keskin yosharib ketdi", "tug‘ilish keskin oshdi", "urbanizatsiya to‘xtadi", "Aholi keksaymoqda.")
t.NAT("Energiya sarfi yuqori og‘ir sanoat jadal rivojlandi.", "zaharli gazlar shaharlarda og‘ir ekologik sharoit vujudga keltirdi", "ekologiya yaxshilandi", "og‘ir sanoat yopildi", "qishloqlarda suv tozalandi", "Ekologik muammolar.")
t.TF("Tyananmen voqealaridan keyin Xitoyga sanksiyalar e’lon qilinishiga qaramay islohotlar davom ettirildi.", True, "To‘g‘ri.")
t.TF("Den Syaopinning o‘limi islohotlar kursini butunlay o‘zgartirib yubordi.", False, "Noto‘g‘ri: islohotlar kursida o‘zgarish bo‘lmadi.")
t.TF4([("Xu Szintao davrida konstitutsiyaga bozor iqtisodiyotiga o‘tish kursi kiritildi.", True),
       ("Islohotlar uchun jamoa xo‘jaliklari tugatildi.", True),
       ("2008-yilgi moliyaviy inqirozda Xitoy iqtisodi keskin qulab tushdi.", False),
       ("YIM aholi jon boshiga taqsimoti bo‘yicha Xitoy hali rivojlangan mamlakatlardan ortda.", True)],
      "3 – noto‘g‘ri: o‘sish sur’ati yuqoriligicha qoldi.")
t.MUL([("Xitoyda hokimiyatni yagona Xitoy kommunistik partiyasi egallab turibdi.", True),
       ("Dehqonlar hosilning bir qismini erkin bozorda sotish imkoniyatiga ega bo‘ldi.", True),
       ("Shinjonda aholining asosiy qismini xanlar tashkil qiladi.", False)],
      "III noto‘g‘ri: aholi asosan uyg‘urlardan iborat.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Tyananmen maydonidagi namoyish bostirildi", "XKP XIV syezdi", "Den Syaopin vafot etdi", "Xu Szintao XKPni boshqara boshladi", "Xitoy YIM bo‘yicha Yaponiyani quvib o‘tdi"],
      "1989 → 1992 → 1997 → 2003 → 2010.")
t.VENN("Gonkong", "Makao",
       [("1997-yilgacha Britaniya hududi", 1), ("xitoycha nomi – Syangan", 1),
        ("1999-yilgacha Portugaliya hududi", 2), ("xitoycha nomi – Aomen", 2),
        ("«bir mamlakat, ikki tizim» tamoyili amal qiladi", 3)],
       "Gonkong – Britaniya, Syangan; Makao – Portugaliya, Aomen; ikkalasida bir mamlakat, ikki tizim.")
t.MAPN('eastasia', ['Pekin', 'Shanxay', 'Gonkong', 'Seul'],
       "1997-yilgacha Britaniya hududi bo‘lgan, hozir «bir mamlakat, ikki tizim» tamoyili amal qiluvchi hudud xaritada qaysi raqamda?",
       "3 – Gonkong.", ask_idx=2)

# 17-mavzu. 1991–2017-yillarda Yaponiya
t = Topic('e11j17', 11217); TOPICS['e11j17'] = t
t.B("Yaponiya iqtisodiyotining eng rivojlangan davri qaysi yillar bo‘ldi?", "XX asrning 80-yillari", "XX asrning 50-yillari", "XX asrning 90-yillari", "XXI asr boshlari", "80-yillar.")
t.B("1990-yillardagi iqtisodiy inqirozga nima sabab bo‘ldi?", "ko‘chmas mulk va aksiyalar bozoridagi chayqovchilik", "neft narxining oshishi", "urush", "zilzila", "Moliyaviy vasvasa va chayqovchilik.")
t.B("Yaponiyada iqtisodiy o‘sish pasaygan 1990-yillar qanday nom oldi?", "«yo‘qotilgan o‘n yillik»", "«iqtisodiy mo‘jiza»", "«oltin davr»", "«abenomika»", "«Yo‘qotilgan o‘n yillik».")
t.B("1996-yilda hokimiyatga kelib «olti islohot» dasturini e’lon qilgan LDP yetakchisi kim?", "Ryutaro Xasimoto", "Sindzo Abe", "Dzyunitiro Koidzumi", "Keydzo Obuti", "Ryutaro Xasimoto.")
t.B("Xasimoto tashqi siyosatda qaysi konsepsiyani tatbiq etishga urindi?", "«yevroosiyochilik»", "«atlantizm»", "«panosiyochilik»", "«izolyatsionizm»", "«Yevroosiyochilik».")
t.B("Yaponiyada terroristik aktlarni amalga oshirgan qaysi sekta faoliyatiga Xasimoto chek qo‘ydi?", "«Aum Sinrikyo»", "«Al-Qoida»", "«Qizil armiya»", "«Yakudza»", "«Aum Sinrikyo».")
t.B("1990-yillarda dunyoda ishlab chiqarilgan videoapparaturalarning qancha qismi Yaponiyaga to‘g‘ri kelardi?", "90% i", "50% i", "25% i", "10% i", "90% i; sanoat robotlarining 2/3 qismi.")
t.B("Yaponiyaning chet davlatlardagi investitsiyalari miqdori qancha bo‘ldi?", "1 trillion dollardan ortiq", "100 milliard dollar", "10 milliard dollar", "1 milliard dollar", "1 trln dollardan ortiq.")
t.B("1997–1998-yillarda Yaponiya uchun katta qiyinchiliklar tug‘dirgan inqiroz qanday atalgan?", "«Osiyo inqirozi»", "«Buyuk depressiya»", "«neft inqirozi»", "«yo‘qotilgan o‘n yillik»", "«Osiyo inqirozi».")
t.B("2000-yilda bosh vazir Keydzo Obuti vafot etgach, bu lavozimni kim egalladi?", "Yosiro Mori", "Sindzo Abe", "Dzyunitiro Koidzumi", "Ryutaro Xasimoto", "Yosiro Mori.")
t.B("2001-yildan bosh vazir bo‘lib, 2003-yildan iqtisodning muttasil o‘sishini ta’minlagan kim?", "Dzyunitiro Koidzumi", "Sindzo Abe", "Yosiro Mori", "Ryutaro Xasimoto", "Dzyunitiro Koidzumi.")
t.B("Sindzo Abe 2012-yildan boshlagan islohotlar qanday nom oldi?", "«Abenomika»", "«Womenomics»", "«olti islohot»", "«yevroosiyochilik»", "«Abenomika».")
t.B("«Abenomika» natijasida Yaponiya davlat qarzi YIMga nisbatan qanchaga yetdi?", "250% ga", "50% ga", "100% ga", "25% ga", "250% ga.")
t.B("Yaponiyada rahbarlik lavozimlarida ayollar hissasi qancha?", "5% ga yaqin", "50%", "25%", "75%", "5% ni tashkil qiladi.")
t.NAT("Yaponiyada «muammoli qarzlar» ko‘payib ketdi.", "bank sohasida inqiroz yuz berdi", "banklar boyib ketdi", "qarzlar avtomatik kechib yuborildi", "Yaponiya YIga a’zo bo‘ldi", "Bank sohasi inqirozi.")
t.NAT("Sindzo Abe «Abenomika» islohotlarini o‘tkazdi.", "ishsizlik pasayib, eksport ko‘paydi, ammo iqtisodiy o‘sish sur’ati pastligicha qoldi", "iqtisodiy o‘sish 20% ga yetdi", "davlat qarzi to‘liq to‘landi", "eksport keskin kamaydi", "Aralash natijalar.")
t.NAT("Yaponiyada tug‘ilish darajasi past.", "aholi kamayib, keksa yoshdagilar soni ortib bormoqda", "aholi tez o‘smoqda", "yoshlar soni ortmoqda", "ishchi kuchi ko‘paymoqda", "Demografik muammo.")
t.TF("Inqirozga qaramasdan Yaponiya mehnat unumdorligi bo‘yicha G‘arbiy Yevropadan o‘tib, AQSHga tenglashib bordi.", True, "To‘g‘ri.")
t.TF("XX asr oxirida Yaponiya ichki siyosatida LDP o‘z yetakchiligini yo‘qotdi.", False, "Noto‘g‘ri: LDP yetakchilikni saqlab qoldi.")
t.TF4([("1990-yillarda Yaponiyaning asosiy eksporti chetga kapital chiqarish bo‘lib qoldi.", True),
       ("Sindzo Abe 2006–2007 va 2012–2020-yillarda hukumatni boshqargan.", True),
       ("«Toyota», «Sony», «Panasonic» kompaniyalari jahonda yetakchilik qildi.", True),
       ("Xasimotoning «olti islohot» dasturida harbiy islohot asosiy o‘rinda edi.", False)],
      "4 – noto‘g‘ri: dasturda soliq, ta’lim, ijtimoiy ta’minot va boshqalar bor edi.")
t.MUL([("Koidzumi davrida bank-moliya sohasi tiklandi va davlat qarzlari kamaydi.", True),
       ("Yaponiyada «Womenomics» – «Ayollar uchun ish o‘rinlari» dasturi ishlab chiqilgan.", True),
       ("Yaponiya ekologik muammolarga e’tiborsizligi bilan mashhur.", False)],
      "III noto‘g‘ri: Yaponiya ekologiyaga e’tibori va tozaligi bilan shuhrat qozongan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Xasimoto «olti islohot» dasturini e’lon qildi", "«Osiyo inqirozi»", "Yosiro Mori bosh vazir bo‘ldi", "Koidzumi bosh vazir bo‘ldi", "«Abenomika» islohotlari boshlandi"],
      "1996 → 1997–1998 → 2000 → 2001 → 2012.")
t.VENN("Dzyunitiro Koidzumi", "Sindzo Abe",
       [("2001-yilda bosh vazir bo‘lgan", 1), ("2003-yildan iqtisodning muttasil o‘sishini ta’minlagan", 1),
        ("«Abenomika» islohotlari muallifi", 2), ("2012–2020-yillarda hukumatni boshqargan", 2),
        ("Liberal-demokratik partiya vakili", 3)],
       "Koidzumi – 2001, 2003-yildan o‘sish; Abe – Abenomika, 2012–2020; ikkalasi LDP.")
t.MAPN('eastasia', ['Tokio', 'Seul', 'Pekin', 'Shanxay'],
       "Yaponiya poytaxti xaritada qaysi raqamda?",
       "1 – Tokio.", ask_idx=0)
