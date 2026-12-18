"""Milliy sertifikat: 13-variant (35 test + 10 yozma savol).

Foydalanish (repo ildizidan): python3 jimi/ms_variant13.py → sections.milliy.topics ga 'ms-13' (bor bo'lsa, almashtiradi).
Savollar yangi darsliklar (6–11-sinf) ma'lumotlaridan.
"""
from ms_q import MS

V = MS('ms-13', 13013)
mc = V.mc

# 1–16
mc("«Sarazm malikasi» qabri topilgan Sarazm yodgorligi qaysi vodiyda joylashgan?",
   "Zarafshon vodiysida", ["Farg‘ona vodiysida", "Surxon vohasida", "Xorazm vohasida"], "Sarazm – mil. avv. IV–II ming yilliklar.")
mc("Xitoyni birlashtirib, Buyuk Xitoy devori qurilishini boshlagan imperator kim?",
   "Sin Shi Xuandi", ["U-di", "Kubiloy", "Lyu Ban"], "Mil. avv. 221-yil.")
mc("Mil. avv. 480-yilda Fermopil darasida 300 spartalikka boshchilik qilgan shoh kim?",
   "Leonid", ["Perikl", "Femistokl", "Miltiad"], "Fermopil jangi – mil. avv. 480-yil.")
mc("Qadimgi yunon shoiri Gomerga nisbat beriladigan dostonlar qaysilar?",
   "«Iliada» va «Odisseya»", ["«Eneida» va «Metamorfozalar»", "«Mahobharata» va «Ramayana»", "«Gilgamish» va «Avesto»"], "Gomer dostonlari.")
mc("Buxoro hukmdorlari – buxorxudotlar saroyi qoldiqlari topilgan yodgorlik qaysi?",
   "Varaxsha", ["Panjikent", "Afrosiyob", "Ayritom"], "Varaxsha – V–VIII asrlar.")
mc("IX asrda Bag‘dodda Xorazmiy va Farg‘oniy kabi olimlar ishlagan ilmiy markaz qanday nomlangan?",
   "«Bayt ul-hikma»", ["«Ma’mun akademiyasi»", "«Nizomiya madrasasi»", "«Dor ul-funun»"],
   "«Bayt ul-hikma» – xalifa Ma’mun davrida; Ma’mun akademiyasi XI asrda Xorazmda bo‘lgan.")
mc("Hindistonga ko‘p marta yurish qilgan, G‘aznaviylar davlatining eng qudratli hukmdori kim?",
   "Mahmud G‘aznaviy", ["Alp Arslon", "Sulton Sanjar", "Mas’ud G‘aznaviy"], "Mahmud G‘aznaviy – 998–1030-yillar.")
mc("Saljuqiy sulton Sanjar 1141-yilgi Qatvon jangida kimlardan yengilgan?",
   "qoraxitoylardan", ["mo‘g‘ullardan", "qoraxoniylardan", "xorazmshohlardan"], "Qatvon jangi – 1141-yil.")
mc("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
   "1) Ulug‘bekning pul islohoti;\n2) Husayn Boyqaroning Hirot taxtiga chiqishi;\n3) Amir Temurning vafoti;\n"
   "4) Ulug‘bekning halok bo‘lishi;\n5) Samarqandda Ulug‘bek madrasasining qurilishi.",
   "3, 5, 1, 4, 2", ["3, 1, 5, 4, 2", "5, 3, 1, 4, 2", "3, 5, 1, 2, 4"], "1405 → 1417–1420 → 1428 → 1449 → 1469.")
mc("Sulolalarni ularning asoschilari bilan moslashtiring.\n"
   "1) Muhammad Shayboniyxon; 2) Boqi Muhammad; 3) Muhammad Rahimbiy; 4) Shohruxbiy.\n"
   "a) Shayboniylar;\nb) Ashtarxoniylar;\nc) Mang‘itlar;\nd) Minglar (Qo‘qon xonligi).",
   "1-a; 2-b; 3-c; 4-d", ["1-a; 2-c; 3-b; 4-d", "1-b; 2-a; 3-c; 4-d", "1-a; 2-b; 3-d; 4-c"], "Sulola asoschilari.")
mc("Abdullaxon II tomonidan 1557-yilda xonlik poytaxti qilingan shahar qaysi?",
   "Buxoro", ["Samarqand", "Toshkent", "Karmana"], "1557-yildan poytaxt Buxoro.")
mc("1853-yilda rus qo‘shinlari tomonidan egallangan Qo‘qon xonligi qal’asi qaysi?",
   "Oqmachit", ["Avliyoota", "Chimkent", "Turkiston"], "Oqmachit – 1853-yil.")
mc("Turkiston general-gubernatorligi qaysi yili tashkil etilgan?",
   "1867-yilda", ["1865-yilda", "1868-yilda", "1876-yilda"], "1867-yil, markazi Toshkent.")
mc("Turkiston muxtoriyati qancha vaqt faoliyat ko‘rsatgan?",
   "72 kun", ["bir yil", "olti oy", "ikki yil"], "1917-yil noyabr – 1918-yil fevral.")
mc("1920-yillar oxiri – 1930-yillar boshida yakka dehqon xo‘jaliklarini kolxozlarga birlashtirish siyosati qanday nomlangan?",
   "jamoalashtirish (kollektivlashtirish)", ["yangi iqtisodiy siyosat", "sanoatlashtirish", "madaniy inqilob"], "Majburiy jamoalashtirish.")
mc("1921-yilda «harbiy kommunizm» siyosati o‘rniga joriy etilgan siyosat qaysi?",
   "Yangi iqtisodiy siyosat (NEP)", ["jamoalashtirish", "«qayta qurish»", "«iliqlik» siyosati"], "NEP – 1921-yil.")
# 17: xarita
V.map(['Toshkent', 'Samarqand', 'Andijon', 'Xiva'],
      "1898-yilda Dukchi eshon boshchiligida qo‘zg‘olon bo‘lgan shahar xaritada qaysi raqamda?", "3 – Andijon.", 2)
mc("Ikkinchi jahon urushida tub burilishni boshlab bergan jang qaysi?",
   "Stalingrad jangi", ["Berlin operatsiyasi", "Normandiya desanti", "Pyorl-Xarbor hujumi"], "1942–1943-yillar.")
mc("1946-yilda Fultonda «temir parda» haqida nutq so‘zlagan siyosatchi kim?",
   "Uinston Cherchill", ["Garri Trumen", "Franklin Ruzvelt", "Sharl de Goll"], "Fulton nutqi – «sovuq urush» boshlanishi ramzi.")
# 20: Eyler–Venn
V.venn("Abu Rayhon Beruniy", "Abu Ali ibn Sino",
       [("«Hindiston» asarini yozgan", 1), ("«Qadimgi xalqlardan qolgan yodgorliklar» muallifi", 1),
        ("«Tib qonunlari» muallifi", 2), ("«Kitob ush-shifo» asarini yozgan", 2),
        ("Xorazmdagi Ma’mun akademiyasida faoliyat yuritgan", 3)],
       "I – Beruniy (a, b); II – Ibn Sino (c, d); III – umumiy (e).")
# 21–32
mc("Qo‘shilmaslik harakatining birinchi konferensiyasi 1961-yilda qayerda o‘tkazilgan?",
   "Belgradda", ["Bandungda", "Qohirada", "Dehlida"], "Belgrad konferensiyasi – 1961-yil.")
mc("1959–1983-yillarda O‘zbekiston Kompartiyasi Markaziy Qo‘mitasining birinchi kotibi bo‘lgan shaxs kim?",
   "Sharof Rashidov", ["Usmon Yusupov", "Inomjon Usmonxo‘jayev", "Akmal Ikromov"], "Sharof Rashidov.")
mc("Konstitutsiyaning yangi tahririga (2023) ko‘ra O‘zbekiston Prezidenti necha yil muddatga saylanadi?",
   "7 yil", ["5 yil", "4 yil", "6 yil"], "Bir shaxs ketma-ket ikki muddatdan ortiq saylanmaydi.")
mc("O‘zbekistonda Prezident lavozimi qachon ta’sis etilgan?",
   "1990-yil 24-martda", ["1991-yil 31-avgustda", "1991-yil 29-dekabrda", "1992-yil 8-dekabrda"], "O‘zbekiston SSR Oliy Kengashi sessiyasida.")
mc("Rossiya Federatsiyasining birinchi prezidenti kim?",
   "Boris Yelsin", ["Mixail Gorbachyov", "Vladimir Putin", "Dmitriy Medvedev"], "1991-yil.")
mc("1990-yillarda parchalanib ketgan, tarkibida Serbiya, Xorvatiya, Bosniya va Gertsegovina bo‘lgan federativ davlat qaysi?",
   "Yugoslaviya", ["Chexoslovakiya", "Avstriya-Vengriya", "Ruminiya"], "Yugoslaviyaning parchalanishi.")
mc("1993-yil 1-yanvarda tinch yo‘l bilan ikki mustaqil davlatga bo‘lingan davlat qaysi?",
   "Chexoslovakiya", ["Yugoslaviya", "Sudan", "Koreya"], "Chexiya va Slovakiya.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Muqanna qo‘zg‘oloni VIII asrda bo‘lgan.\n"
   "II. Mahmud Torobiy qo‘zg‘oloni Samarqandda ko‘tarilgan.\n"
   "III. Temur Malik Xo‘jand mudofaasiga boshchilik qilgan.",
   "I – to‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri",
   ["I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri", "I – noto‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri"],
   "Mahmud Torobiy qo‘zg‘oloni 1238-yilda Buxoroda bo‘lgan.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Angliyada sanoat to‘ntarishining boshlanishi; 2) Gutenbergning kitob bosish dastgohini yaratishi; "
   "3) Kolumbning Amerikaga yetib kelishi; 4) Edisonning cho‘g‘lanma lampasi; 5) Uattning universal bug‘ mashinasi.",
   "a-2; b-4", ["a-3; b-4", "a-2; b-5", "a-1; b-4"], "XV asr o‘rtasi → 1492 → XVIII asr 60-yillari → 1784 → 1879.")
mc("XVIII asrda Avstraliyaning sharqiy qirg‘oqlarini tadqiq etgan ingliz dengizchisi kim?",
   "Jeyms Kuk", ["Fernan Magellan", "Xristofor Kolumb", "Vasko da Gama"], "1770-yil.")
mc("Sanoat to‘ntarishining ijtimoiy oqibatini aniqlang.",
   "yollanma ishchilar va sanoat burjuaziyasining shakllanishi",
   ["feodal tarqoqlikning kuchayishi", "qishloq aholisining keskin ko‘payishi", "qo‘l mehnatiga asoslangan manufakturalarning paydo bo‘lishi"],
   "Ishchilar sinfi va sanoat burjuaziyasi.")
mc("Birlashgan Millatlar Tashkilotining bosh qarorgohi qaysi shaharda joylashgan?",
   "Nyu-Yorkda", ["Jenevada", "Parijda", "Vashingtonda"], "BMT bosh qarorgohi – Nyu-York.")

# 33–35
V.af(["Usmonli imperiyasi tugatildi.", "Ismoil Somoniy Buxoroni poytaxt qildi.", "Andijon qo‘zg‘oloni bo‘ldi.",
      "Aleksandr Makedonskiy O‘rta Osiyoga yurish qildi.", "O‘zbekiston BMTga a’zo bo‘ldi.", "Mo‘g‘ullar O‘trorni qamal qildi."],
     [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 3, "Mil. avv. 329-yil."),
      ("Qaysi voqea XIX asr oxirida sodir bo‘lgan?", 2, "1898-yil."),
      ("Berilgan voqealardan qaysi biri eng keyin sodir bo‘lgan?", 4, "1992-yil 2-mart.")])

wq = V.wq
wq("O‘zbekiston hududi insoniyatning qadimgi makonlaridan biri hisoblanadi.",
   ("Teshiktosh g‘oridan topilgan bola skeleti qaysi qadimgi odam turiga mansub?", ["neandertal", "neandertal odam", "neandertallar"]),
   ("Sarazm yodgorligi joylashgan daryo vodiysini yozing.", ["Zarafshon", "Zarafshon vodiysi"]))
wq("Mil. avv. 329–327-yillarda Aleksandr Makedonskiy O‘rta Osiyoda urush olib bordi.",
   ("Aleksandr egallagan Samarqandning qadimgi nomini yozing.", ["Maroqanda", "Marakanda"]),
   ("Aleksandr vafotidan so‘ng O‘rta Osiyoni egallagan sulolani yozing.", ["Salavkiylar", "Salavkiylar sulolasi"]))
wq("750-yilda arab xalifaligida hokimiyatni yangi sulola egalladi.",
   ("Ushbu sulola nomini yozing.", ["Abbosiylar"]),
   ("Ushbu sulola 762-yilda asos solgan poytaxtni yozing.", ["Bag‘dod", "Bagdod"]))
wq("XI–XII asrlarda Saljuqiylar O‘rta Sharqda qudratli davlat tuzdi.",
   ("1040-yilda Saljuqiylar G‘aznaviylarni yenggan jang nomini yozing.", ["Dandanakan", "Dandanakan jangi"]),
   ("1141-yilda Qatvonda yengilgan saljuqiy sultonni yozing.", ["Sanjar", "Sulton Sanjar"]))
wq("XIII–XIV asrlarda Movarounnahr Chig‘atoy ulusi tarkibida bo‘ldi.",
   ("Chig‘atoy ulusida pul islohoti o‘tkazgan xonni yozing.", ["Kebekxon", "Kebek"]),
   ("1238-yilda Buxoroda mo‘g‘ullarga qarshi qo‘zg‘olon rahbarini yozing.", ["Mahmud Torobiy", "Torobiy"]))
wq("XV asr ikkinchi yarmida Hirot madaniy markazga aylandi.",
   ("1469–1506-yillarda Hirotda hukmronlik qilgan temuriyni yozing.", ["Husayn Boyqaro", "Husayn Bayqaro"]),
   ("Uning saroyida vazir bo‘lgan shoirni yozing.", ["Alisher Navoiy", "Navoiy"]))
wq("XVII asrda Xiva xonligida tarixnavislik rivojlandi.",
   ("«Shajarayi turk» asari muallifini yozing.", ["Abulg‘ozi", "Abulg‘ozi Bahodirxon", "Abulgozi"]),
   ("Xiva xonligi Rossiya protektoratiga aylangan yilni yozing. (raqamda)", ["1873"]))
wq("XIX asr oxiri – XX asr boshida jadidchilik harakati shakllandi.",
   ("«Usuli jadid» maktablari asoschisi, «Tarjimon» gazetasi muharririni yozing.", ["Ismoil Gaspirali", "Gaspirali", "Ismoil Gasprinskiy", "Gasprinskiy"]),
   ("«Munozara» asari muallifini yozing.", ["Fitrat", "Abdurauf Fitrat"]))
wq("1966-yil 26-aprelda kuchli zilzila sodir bo‘ldi.",
   ("Zilzila sodir bo‘lgan shaharni yozing.", ["Toshkent"]),
   ("O‘sha yillarda O‘zbekiston Kompartiyasi MK birinchi kotibi bo‘lgan shaxsni yozing.", ["Sharof Rashidov", "Rashidov"]))
wq("O‘zbekiston mustaqillik yo‘lida muhim qadamlar qo‘ydi.",
   ("O‘zbek tiliga davlat tili maqomi berilgan yilni yozing. (raqamda)", ["1989"]),
   ("Konstitutsiyaning yangi tahriri referendumda qabul qilingan yilni yozing. (raqamda)", ["2023"]))

V.save('13-variant')
