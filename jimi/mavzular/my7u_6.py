from qlib import Topic, PLACES, REG
TOPICS = {}

# 24-25. Somoniylar
t = Topic('y7u24-25', 7124); TOPICS['y7u24-25'] = t
t.B("Ko‘pchilik manbalarga ko‘ra Somonxudotlar shajarasi kimga borib taqaladi?", "Bahrom Chubinga", "Xurmazd IVga", "Tohir ibn Husaynga", "Abu Muslimga", "Sosoniy sarkarda Bahrom Chubinga.")
t.B("Ahmad vafotidan keyin uning o‘g‘li Nasr qaysi shaharni markazga aylantirdi?", "Samarqand", "Buxoro", "Farg‘ona", "Shosh", "Samarqand.")
t.B("Nasr va Ismoil o‘rtasidagi jang qaysi yili bo‘lib, Ismoil g‘olib chiqdi?", "888-yilda", "892-yilda", "874-yilda", "900-yilda", "888-yilda.")
t.B("Ismoil Somoniy shimoli-sharqqa yurish qilib qaysi shaharni zabt etdi?", "Taroz", "Suyob", "Yangikent", "Qashqar", "Taroz.")
t.B("Qaysi xalifa Amr ibn Laysga Movarounnahr ustidan ham hukm yuritish huquqi bergan?", "Mu’tazid", "Ma’mun", "Horun ar-Rashid", "Marvon Muhammad", "Xalifa Mu’tazid.")
t.B("Ismoil Somoniy davlatining poytaxti qaysi shahar edi?", "Buxoro", "Samarqand", "Marv", "Nishopur", "Buxoro.")
t.B("Ismoil Somoniy qayerda va qachon tug‘ilgan?", "Farg‘onada, 849-yilda", "Buxoroda, 874-yilda", "Samarqandda, 819-yilda", "Balxda, 888-yilda", "Farg‘onada, 849-yilda.")
t.B("Narshaxiyning yozishicha Somoniylar davlati asosan nechta devon orqali idora etilgan?", "o‘nta", "beshta", "yettita", "o‘n ikkita", "O‘nta.")
t.B("Devonlar orasida bosh boshqaruv mahkamasi qaysi?", "vazir devoni", "qozilik devoni", "muhtasib devoni", "vaqflar devoni", "Vazir devoni.")
t.B("Nasr II davrida devonlar uchun saroy Buxoroning qaysi maydonida qurilgan?", "Registon", "Labi hovuz", "Poyi Kalon", "Ark", "Registon maydonida.")
t.B("Somoniylar saroyidagi oliy harbiy unvon qaysi?", "«hojib ul-hujob» (hojibi buzruk)", "«visoqboshi»", "«haylboshi»", "«sipohsolar»", "«Hojib ul-hujob».")
t.B("To‘rt kishidan iborat guruh boshlig‘i qanday atalgan?", "visoqboshi", "haylboshi", "hojib", "muqto", "Visoqboshi.")
t.B("IX–X asrlarda yerni ijaraga olgan qo‘shchilar qanday atalgan?", "barzikorlar", "kadivarlar", "chokarlar", "muqtolar", "Barzikor yoki qo‘shchilar.")
t.B("Masjid, madrasa va xonaqohlarga berilgan yerlar qanday atalgan?", "vaqf yerlari", "mulki sultoniy", "mulki xos", "jamoa yerlari", "Vaqf yerlari.")
t.B("Davlat tasarrufidagi yerlar qanday atalgan?", "«mulki sultoniy»", "«vaqf»", "«mulki xos»", "«iqto»", "«Mulki sultoniy».")
t.B("Xizmat uchun in’om qilingan yer-suv mulki qanday atalgan?", "iqto", "vaqf", "mulki xos", "xiroj", "Iqto; egasi – muqto yoki iqtodor.")
t.B("Alptegin Nishopur bozoridan sotib olgan, keyinchalik yirik sarkardaga aylangan quli kim?", "Sabuktegin", "Samjuriy", "Foyiq", "Tosh", "Sabuk (Sabuktegin).")
t.NAT("Xalifa safforiylar bilan somoniylarni to‘qnashtirdi.", "urush Ismoil g‘alabasi bilan tugab, butun Xuroson somoniylar qo‘liga o‘tdi", "safforiylar Buxoroni egalladi", "xalifa Movarounnahrni qaytarib oldi", "Ismoil asir tushdi", "Ismoil g‘alabasi.")
t.NAT("Ismoil Somoniy Amr ibn Laysni yengdi.", "xalifa noilojlikdan Ismoilga hukmdorlik yorlig‘ini yubordi", "xalifa Ismoilni qatl ettirdi", "Ismoil xalifa bo‘ldi", "safforiylar Movarounnahrni oldi", "Hukmdorlik yorlig‘i.")
t.NAT("Mamlakatda iqtisodiy tanglik yuzaga kelib, sarbozlarga maosh to‘lashga mablag‘ topilmadi.", "aholidan ikki marta soliq undirildi va noroziliklar kuchaydi", "soliqlar bekor qilindi", "qo‘shin tarqatildi", "xalifa yordam berdi", "Ikki marta soliq.")
t.NAT("Ismoil Somoniy vafotidan so‘ng siyosiy boshboshdoqlik avjiga chiqdi.", "X asr oxirida hokimiyat qoraxoniylar qo‘liga o‘tdi", "somoniylar butun xalifalikni egalladi", "arablar qaytib keldi", "Tan imperiyasi Buxoroni oldi", "Qoraxoniylar hokimiyati.")
t.TF("Mahkama xizmatchilari arab, fors va turk tillarini puxta egallagan aslzodalardan tanlangan.", True, "To‘g‘ri.")
t.TF("Iqto dastlab nasldan naslga o‘tadigan abadiy mulk sifatida berilgan.", False, "Noto‘g‘ri: avval ma’lum muddatga berilib, nasldan naslga o‘tkazilmagan.")
t.TF4([("Davlat soliqlari (xiroj va ushr) yer egasidan ham, qo‘shchilardan ham alohida olingan.", True), ("Lashkar gvardiya va viloyatlardan yig‘iladigan qismlarga bo‘lingan.", True),
       ("Saralangan qismlardagi xizmat kamida sakkiz bosqichdan iborat edi.", True), ("Alptegin somoniylarning eng yirik ulamosi bo‘lgan.", False)],
      "4-noto‘g‘ri: Alptegin sobiq qul, keyin sarkarda va Xuroson hokimi bo‘lgan.")
t.MUL([("Nasr nomi bilan kumush dirham zarb etilgan.", True),
       ("Nuh va Ahmad o‘z nomlaridan misdan chaqalar zarb etgan.", True),
       ("Xuroson va G‘azna viloyatlari qoraxoniylar tobeligiga o‘tgan.", False)],
      "III noto‘g‘ri: Xuroson va G‘azna g‘aznaviylar tobeligiga o‘tgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Ismoilning Farg‘onada tug‘ilishi", "Nasr va Ismoil o‘rtasidagi jang", "Ismoilning butun Movarounnahr hukmini qo‘lga olishi", "hokimiyatning qoraxoniylarga o‘tishi"],
      "849 → 888 → 892 → X asr oxiri.")
t.MATCH("Yer egaligi turlarini ta’riflari bilan moslashtiring.", ["mulki sultoniy", "vaqf yerlari", "mulki xos", "jamoa yerlari"],
        ["davlat tasarrufidagi yerlar", "masjid, madrasa va xonaqohlarga berilgan yerlar", "oliy din peshvolari va sayyidlar yerlari", "qishloq jamoalari tasarrufidagi yerlar", "xalifa shaxsiy yerlari"], 'abcd',
        "Mulki sultoniy – davlat; vaqf – diniy muassasalar; mulki xos – sayyidlar; jamoa – qishloq.")
t.VENN("Nasr ibn Ahmad", "Ismoil Somoniy",
       [("Samarqandni markazga aylantirgan", 1), ("888-yilgi jangda yengilgan", 1),
        ("Tarozni zabt etgan", 2), ("Amr ibn Laysni yengib, Xurosonni egallagan", 2),
        ("Ahmad ibn Asadning o‘g‘li", 3)],
       "Ikkalasi Ahmadning o‘g‘illari.")
t.MAPN('ca', ['Buxoro', 'Taroz', 'Nishopur', 'Farg‘ona'], "Ismoil Somoniy Movarounnahr va Xurosonni birlashtirgan davlatning poytaxti xaritada qaysi raqamda?",
       "Buxoro.")

# 26-27. Somoniylar davrida ijtimoiy-iqtisodiy hayot
t = Topic('y7u26-27', 7126); TOPICS['y7u26-27'] = t
t.B("Somoniylar davrida qaysi poliz mahsuloti ayniqsa mashhur bo‘lgan?", "Buxoro qovunlari", "Xorazm tarvuzlari", "Farg‘ona qovoqlari", "Samarqand bodringlari", "Buxoro qovunlari.")
t.B("Dehqonchilik solig‘i qanday atalgan?", "xiroj", "jiz’ya", "zakot", "boj", "Xiroj.")
t.B("Somoniylar davrida Farg‘ona viloyatining poytaxti qaysi shahar edi?", "Axsikent", "Quva", "O‘zgan", "Koson", "Axsikent.")
t.B("Qaysi shahar ko‘nchilik va charm mollari bilan mashhur edi?", "Shosh", "Samarqand", "Iloq", "Termiz", "Shosh.")
t.B("Kumush va qo‘rg‘oshin konlari hamda kumush tanga zarbxonasi bilan mashhur bo‘lgan hudud qaysi?", "Iloq", "Shosh", "Xorazm", "Kesh", "Iloq.")
t.B("Amudaryo bo‘ylab yuk tashigan qayiqlar qayerlarda yasalgan?", "Xorazm va Termizda", "Samarqand va Buxoroda", "Shosh va Iloqda", "Farg‘ona va Axsikentda", "Xorazm va Termizda.")
t.B("Buxoroning Zandana qishlog‘ida to‘qilgan mallarang bo‘z qanday nomlangan?", "«zandanichi»", "«vadoriy»", "«kimxob»", "«movut»", "«Zandanichi».")
t.B("Samarqandning Vador qishlog‘ida tayyorlangan mato qanday nomlangan?", "«vadoriy»", "«zandanichi»", "«adras»", "«shohi»", "«Vadoriy».")
t.B("Ichki bozorlarda ishlatilgan mis chaqa qanday atalgan?", "fals", "dirham", "dinor", "tilla", "Fals.")
t.B("Somoniylarning yuqori sifatli sof kumush tangasi qanday atalgan?", "«ismoiliy»", "«muhammadiy»", "«fals»", "«nasriy»", "«Ismoiliy».")
t.B("Somoniylar maqbarasi qaysi shaharda joylashgan?", "Buxoroda", "Samarqandda", "Termizda", "Marvda", "Buxoroda.")
t.B("Somoniylar maqbarasining ichki tomonlari o‘lchami qancha?", "7,2×7,2 metr", "10×10 metr", "5×5 metr", "12×12 metr", "7,2×7,2 metr.")
t.B("Somoniylar maqbarasi qanday kompozitsiya tipiga mansub?", "«chortoq»", "«chorsu»", "«peshtoq»", "«ravoq»", "«Chortoq».")
t.B("To‘rt burchagida guldastasimon burjlari bo‘lgan qal’a qaysi?", "Qirqqiz qal’asi (Termiz yaqinida)", "Qavat qal’a", "Tuproqqal’a", "Chilpiq qal’a", "Qirqqiz qal’asi.")
t.B("VII–VIII asrlarda asosiy import mahsulotlaridan biriga aylangan, xitoycha «cha» deb atalgan mahsulot qaysi?", "choy", "ipak", "tuz", "chinni", "Choy.")
t.B("Turondagi ilk madrasa qaysi shaharda bunyod etilgan?", "Buxoroda", "Samarqandda", "Marvda", "Termizda", "Buxoroda.")
t.B("Din va ilm peshvolari «ustod» unvoni keyinchalik qanday nom bilan ulug‘landi?", "«shayx ul-islom»", "«xatib»", "«qozi»", "«muhtasib»", "«Shayx ul-islom».")
t.NAT("Xirojdan tushadigan daromad davlat kirim-chiqimining kattagina qismini qoplar edi.", "somoniylar dehqonchilikni rivojlantirishga katta e’tibor berdi", "somoniylar dehqonchilikni cheklab qo‘ydi", "xiroj bekor qilindi", "dehqonchilik faqat Xurosonda qoldi", "Dehqonchilikka e’tibor.")
t.NAT("Savdogarlar ko‘p miqdorda pul olib yurmaslik uchun pulni sarrofga topshirgan.", "ular boshqa shaharda chekni ko‘rsatib, pulni to‘liq qaytarib olgan", "pul yo‘qolib ketgan", "savdo to‘xtagan", "sarroflar pulni xalifaga yuborgan", "Sarroflik cheklari.")
t.NAT("Turon xalqlari va arab madaniyati qorishdi.", "gumbazli, toq-u ravoqli va peshtoqli imoratlar, masjid, madrasa, karvonsaroylar qad ko‘tardi", "shaharlar bo‘shab qoldi", "me’morchilik inqirozga uchradi", "faqat chodirlar qurildi", "Yangi me’moriy qiyofa.")
t.NAT("Islom dini bilimdonlarining obro‘yi oshdi.", "Buxoro Sharqda islom dinining eng nufuzli markazlaridan biriga aylandi", "Buxoro tashlab ketildi", "masjidlar yopildi", "Buxoro xristianlik markazi bo‘ldi", "Buxoro – islom markazi.")
t.TF("Kumush tangalar faqat hukumat boshlig‘i nomidan Marv, Samarqand, Buxoro va Shosh zarbxonalarida zarb etilgan.", True, "To‘g‘ri.")
t.TF("Somoniylar maqbarasi xom g‘isht va paxsadan qurilgan.", False, "Noto‘g‘ri: u pishiq g‘ishtdan qurilgan dastlabki imoratlardan.")
t.TF4([("Turar joy binolari qurilishida sinchli konstruksiya keng tarqaldi.", True), ("Parchin (mayolika) ishlatish usuli kashf etildi.", True),
       ("Bulg‘or va Xazardan qimmatbaho mo‘ynalar va shamlar keltirilgan.", True), ("Afrosiyobdagi somoniylar qasri pishiq g‘ishtdan qurilgan.", False)],
      "4-noto‘g‘ri: Qavat qal’a, Afrosiyob qasri va Qirqqiz xom g‘isht va paxsadan qurilgan.")
t.MUL([("Axsikent atrofidagi bog‘lar 2 farsang masofaga cho‘zilgan.", True),
       ("Samarqandda yuqori navli qog‘oz ishlab chiqarilgan.", True),
       ("Sibirga Movarounnahrdan mo‘yna olib borilgan.", False)],
      "III noto‘g‘ri: aksincha, Sibirdan mo‘ynalar keltirilgan.")
t.CHR("Voqealarni tartib bilan joylashtiring.", ["choyning asosiy import mahsulotiga aylanishi (VII–VIII asrlar)", "Somoniylar maqbarasining qurilishi (Ismoil davri)", "hokimiyatning qoraxoniylarga o‘tishi (X asr oxiri)"],
      "VII–VIII asrlar → IX asr oxiri – X asr boshi → X asr oxiri.")
t.MATCH("Shahar va hududlarni mashhur mahsulotlari bilan moslashtiring.", ["Samarqand", "Shosh", "Iloq", "Zandana"],
        ["yuqori navli qog‘oz", "ko‘nchilik va charm mollari", "kumush va qo‘rg‘oshin konlari", "mallarang bo‘z – zandanichi", "qayiqsozlik"], 'abcd',
        "Samarqand – qog‘oz; Shosh – charm; Iloq – kumush; Zandana – zandanichi.")
t.VENN("Somoniylar maqbarasi", "Qirqqiz qal’asi",
       [("pishiq g‘ishtdan qurilgan", 1), ("«chortoq» kompozitsiyasi", 1),
        ("xom g‘isht va paxsadan qurilgan", 2), ("to‘rt burchagida guldastasimon burjlar", 2),
        ("somoniylar davri me’morchiligi namunasi", 3)],
       "Ikkalasi somoniylar davri me’morchiligi.")
t.MAPN('ca', ['Termiz', 'Buxoro', 'Xorazm', 'Axsi'], "To‘rt burchagida guldastasimon burjlari bo‘lgan Qirqqiz qal’asi qaysi shahar yaqinida? Xaritadagi raqamni toping.",
       "Termiz.")
