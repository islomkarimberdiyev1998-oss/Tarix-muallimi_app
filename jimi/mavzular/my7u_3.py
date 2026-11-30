from qlib import Topic, PLACES, REG
TOPICS = {}

# 12-13. Mahalliy hokimliklar
t = Topic('y7u12-13', 7112); TOPICS['y7u12-13'] = t
t.B("Toxaristonda nechta tog‘ va tog‘oldi viloyatlaridan iborat mustaqil hokimliklar bo‘lgan?", "27 ta", "11 ta", "15 ta", "7 ta", "27 ta.")
t.B("Toxaristonning poytaxti qaysi shahar edi?", "Balx", "Termiz", "Samarqand", "Kesh", "Balx.")
t.B("Toxariston shimolda qaysi tog‘lar bilan chegaralangan?", "Hisor tog‘lari", "Hindikush", "Pomir", "Tyanshan", "Hisor tog‘lari (janubda Hindikush, sharqda Pomir).")
t.B("Mustaqil hokimliklar orasida eng yirigi kimlar edi?", "Sug‘d ixshidlari", "Toxariston malikshohlari", "Xorazmshohlar", "Choch tudunlari", "Sug‘d ixshidlari.")
t.B("Sug‘d ittifoqida nechta yirik mulk birlashgan?", "o‘n bitta", "yigirma yettita", "beshta", "o‘n beshta", "O‘n bitta.")
t.B("Sug‘dda chorvachilikda qaysi qo‘ylar mashhur bo‘lgan?", "hisori qo‘ylar", "qorako‘l qo‘ylar", "merinos", "edilboy", "Hisori qo‘ylari.")
t.B("Sug‘d qaysi davlat tanazzulidan keyin mustaqil davlatga aylangan?", "Qang‘", "Kushon", "Eftaliylar", "Turk xoqonligi", "Qang‘ davlati.")
t.B("Sug‘dda ixshidlik hokimiyatini cheklab qo‘ygan oliy organ qaysi?", "Oqsoqollar Kengashi", "Qurultoy", "Devon", "Senat", "Oqsoqollar Kengashi.")
t.B("Xoqon To‘n yabg‘u qaysi yillarda hukmronlik qilgan?", "618–630-yillarda", "552–576-yillarda", "484–509-yillarda", "651–670-yillarda", "618–630.")
t.B("Farg‘onaning yirik markaziy shaharlaridan biri qaysi?", "Axsikat (Xushkat)", "Poykand", "Kat", "Varaxsha", "Koson, Axsikat va Quva.")
t.B("Farg‘onada qaysi tog‘lar yonbag‘irlarida qadimdan yilqichilik bilan shug‘ullanilgan?", "Qurama va Qoramozor", "Hisor va Zarafshon", "Nurota va Oqtog‘", "Pomir va Oloy", "Qurama va Qoramozor.")
t.B("Arablar Chochni qanday nomlagan?", "Shosh", "Binkat", "Ilоq", "Ustrushona", "Shosh (arab alifbosida «ch» yo‘q).")
t.B("Xoqon Chochga hokim etib kimni tayinladi?", "Tegin Tyanchjini", "To‘n yabg‘uni", "Varxumanni", "Abruyni", "Tegin Tyanchji.")
t.B("To‘n yabg‘u o‘z qarorgohini Choch yaqinidagi qaysi mavzega ko‘chirgan?", "Mingbuloq", "Suyab", "Beshbaliq", "Ek-tog‘", "Mingbuloq.")
t.B("To‘n yabg‘u qaram o‘lkalarga yuborgan vakillar qanday atalgan?", "eltabar", "tudun", "tegin", "chokar", "Eltabar.")
t.B("Ibn Xavqal va Istaxriy ma’lumotiga ko‘ra Binkat (Toshkent)ning nechta darvozasi bo‘lgan?", "yigirma ikkita", "yettita", "o‘n ikkita", "to‘rtta", "Yigirma ikkita.")
t.B("O‘rta asr shaharlari qaysi uch qismdan iborat bo‘lgan?", "ko‘handiz, shahriston, rabod", "qal’a, bozor, masjid", "ark, madrasa, rasta", "qasr, ko‘shk, qo‘rg‘on", "Ko‘handiz, shahriston, rabod.")
t.NAT("Turk xoqonligi mahalliy sulolalar boshqaruvini saqlab qoldi.", "o‘troq o‘lkalarda siyosiy barqarorlik va iqtisodiy taraqqiyot ta’minlandi", "mahalliy sulolalar yo‘q qilindi", "barcha shaharlar vayron bo‘ldi", "savdo to‘xtadi", "Barqarorlik.")
t.NAT("Choch turkiy hukmdorlari davlat ishlarida sug‘diy til va yozuvdan foydalangan.", "fanda turk-sug‘d namunasidagi tangalar deb yuritiladigan tangalar paydo bo‘ldi", "sug‘d tili taqiqlandi", "faqat arab yozuvi qo‘llandi", "tangalar zarb etilmadi", "Turk-sug‘d tangalari.")
t.NAT("Savdo aloqalari xoqonlik xazinasiga daromad keltirgan.", "xoqonlik o‘z hududida barcha savdogarlarni himoya qilgan", "savdogarlar quvib chiqarilgan", "savdo taqiqlangan", "savdogarlardan ikki barobar soliq olingan", "Savdogarlar himoyasi.")
t.NAT("Ziroatkor yerlar kengayib, tog‘oldi maydonlariga suv chiqarildi.", "yangi yerlar o‘zlashtirilib, shaharlar gavjumlashdi", "aholi ko‘chmanchilikka o‘tdi", "shaharlar bo‘shab qoldi", "dehqonchilik to‘xtadi", "Yangi yerlar va gavjum shaharlar.")
t.TF("Farg‘ona aholisi paxta va sholi ekkan.", True, "To‘g‘ri.")
t.TF("Toxariston faqat ko‘chmanchi chorvadorlar o‘lkasi bo‘lgan.", False, "Noto‘g‘ri: aholining asosiy qismi o‘troq dehqonchilik bilan shug‘ullangan.")
t.TF4([("Choch Ipak yo‘lining shimoli-sharqiy yo‘nalishida strategik ahamiyatga ega bo‘lgan.", True), ("Qanha shahri xarobasidan topilgan sopol idishdagi bitiklar turkiy va sug‘diy yozuvlar qo‘llanganini ko‘rsatadi.", True),
       ("Shahar devorlari bo‘ylab oqib o‘tgan anhor xandaq vazifasini bajargan.", True), ("Sug‘dda ixshidlar hech kimga hisob bermagan.", False)],
      "4-noto‘g‘ri: ixshidlar Oqsoqollar Kengashi oldida hisob berib turgan.")
t.MUL([("Qishloqlarda ko‘shk, qasr, qo‘rg‘on nomli istehkomli turar joylar qurilgan.", True),
       ("Farg‘onadan qo‘shni mamlakatlarga bo‘yoq, rangli shisha va dori-darmon chiqarilgan.", True),
       ("Choch G‘arbiy Turk xoqonligi tarkibiga kirmagan.", False)],
      "III noto‘g‘ri: xoqonlik ikkiga bo‘lingach, Choch G‘arbiy Turk xoqonligi tarkibida bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Sug‘dning Qang‘ tanazzulidan keyin mustaqil bo‘lishi", "Chochda Turk xoqonligi hukmronligi o‘rnatilishi (VI asr 2-yarmi)", "To‘n yabg‘u hukmronligi", "Ibn Xavqal va Istaxriyning Binkat haqidagi ma’lumoti (X asr)"],
      "Qang‘dan keyin → VI asr 2-yarmi → 618–630 → X asr.")
t.MATCH("Atamalarni ma’nosi bilan moslashtiring.", ["tegin", "tudun", "eltabar", "ko‘handiz"],
        ["shahzoda, taxt vorisi", "soliq yig‘imlari noziri", "el (davlat) boshqaruvchi vakil", "shaharning ichki qal’asi", "hunarmandlar mahallasi"], 'abcd',
        "Tegin – shahzoda; tudun – soliq noziri; eltabar – vakil; ko‘handiz – qal’a.")
t.VENN("Sug‘d", "Choch",
       [("Oqsoqollar Kengashi", 1), ("o‘n bitta yirik mulk ittifoqi", 1),
        ("Teginlar sulolasi boshqargan", 2), ("arablar «Shosh» deb atagan", 2),
        ("sug‘diy yozuvdan foydalanilgan", 3)],
       "Ikkalasida ham sug‘diy yozuv ishlatilgan.")
t.MAPN('ca', ['Toshkent', 'Samarqand', 'Balx', 'Xorazm'], "Arablar «Shosh» deb atagan, Teginlar sulolasi boshqargan Choch vohasining markazi xaritada qaysi raqamda?",
       "Toshkent (Choch).")

# 14-15. Harbiy san'at
t = Topic('y7u14-15', 7114); TOPICS['y7u14-15'] = t
t.B("«Turon» atamasi dastlab qaysi manbada tilga olingan?", "«Avesto»", "«Shohnoma»", "«Manoqib al-atrok»", "«Devonu lug‘otit-turk»", "«Avesto».")
t.B("Afsonaga ko‘ra Turon kimga tekkan?", "Afrosiyobga", "Kaykovusga", "Kaykabodga", "Kurushga", "Afrosiyobga (Eron – Kaykovusga).")
t.B("«Manoqib al-atrok» asarining muallifi kim?", "Johiz", "Narshaxiy", "Beruniy", "Firdavsiy", "Arab adibi Johiz.")
t.B("Johizga ko‘ra turklar qaysi sohada barcha xalqlardan ustun?", "harbiy ishda", "ilm-fanda", "hunarmandchilikda", "davlat boshqaruvida", "Harbiy ishda.")
t.B("Johizga ko‘ra ilm-fanda qaysi xalq ustun?", "yunonlar", "xitoyliklar", "forslar", "turklar", "Yunonlar.")
t.B("«Turkiy xalqlar mafkurasi» kitobi muallifi kim?", "Usmon Turon", "Johiz", "Ahmadali Asqarov", "Narshaxiy", "Turkiyalik olim Usmon Turon.")
t.B("Eftaliylar jangda asosan qaysi quroldan foydalangan?", "gurzi", "palaxmon", "zambarak", "arbalet", "Gurzi.")
t.B("Bu davrda paydo bo‘lgan uzun va og‘ir qilich qanday nomlangan?", "palash", "dudama", "gurzi", "nayza", "Palash.")
t.B("Har bir otliq jangchi o‘zi bilan kamida nechta ot olib yurgan?", "ikki yoki uchta", "bitta", "beshta", "o‘nta", "Ikki yoki uchta.")
t.B("Turk xoqonligi armiyasining eng katta bo‘linmasi qanday atalgan?", "tuman (o‘n minglik)", "minglik", "yuzlik", "o‘nlik", "Tuman – o‘n minglik.")
t.B("Tuman tug‘ida nayzaga qaysi hayvonning tilla suvi yuritilgan boshi o‘rnatilgan?", "bo‘ri", "sher", "burgut", "ayiq", "Bo‘ri yoki boshqa hayvon boshi.")
t.B("Turk jangchilari keng foydalangan harbiy taktika qaysi?", "yolg‘ondan chekinish", "uzoq qamal", "dengiz jangi", "tunnel qazish", "Yolg‘ondan chekinish.")
t.B("Turkiy suvoriylarning qaysi kashfiyoti ot ustida mustahkam o‘tirish imkonini bergan?", "uzangi", "egar", "tizgin", "taqa", "Uzangi.")
t.B("Dubulg‘a qaysi materialdan yasalgan?", "temirdan", "bronzadan", "charmdan", "yog‘ochdan", "Temirdan.")
t.NAT("Turkiylar uzangini kashf etdi.", "otliq askarlar og‘ir aslahalar bilan qurollanish imkoniga ega bo‘ldi", "otliqlar yo‘qolib ketdi", "piyodalar asosiy kuchga aylandi", "otlar jangda ishlatilmadi", "Og‘ir qurollangan suvoriylar.")
t.NAT("Har bir otliq jangchi ikki-uchta ot olib yurgan.", "horigan otlarni charchamagan otlarga almashtirish imkoniyati bo‘lgan", "otlar savdo uchun olib yurilgan", "jangchilar tez charchagan", "piyodalar otlarga mingan", "Otlarni almashtirish.")
t.NAT("Tahlikali xabar kelganda", "jangchilar devor va burjlardagi o‘z o‘rinlariga shoshilganlar", "jangchilar qasrni tashlab ketgan", "darvozalar ochib qo‘yilgan", "xandaq ko‘milgan", "Burjlarga shoshilish.")
t.NAT("VI asrda O‘rta Osiyo Turk xoqonligiga o‘tdi.", "Turon nomi turklarga nisbatan beriladigan bo‘ldi", "Turon nomi unutildi", "Turon Eron deb atala boshladi", "Turon nomi arablarga berildi", "Turon – turklar yurti.")
t.TF("Turk xoqonligi davrida qizlarda ham chavandozlik va kamonbozlik ko‘nikmalari shakllantirilgan.", True, "To‘g‘ri.")
t.TF("Turk xoqonligi qo‘shinining asosiy qismi piyoda askarlardan iborat bo‘lgan.", False, "Noto‘g‘ri: asosiy qismi otliq jangchilardan, qisman piyodalardan iborat.")
t.TF4([("Ibodatxonalar qoshidagi ta’lim dargohlarida qilichbozlik va kurash o‘rgatilgan.", True), ("Turk jangchilari himoyalanish chog‘ida aylana usulini qo‘llagan.", True),
       ("Qo‘rg‘onga kirish joyi ro‘parasida qo‘riqlov minorasi qurilgan.", True), ("Turk jangchilari intizomga rioya qilmagan.", False)],
      "4-noto‘g‘ri: ular qat’iy intizomga rioya qilgan.")
t.MUL([("Sug‘diyona, Toxariston, Farg‘ona, Xorazm va Choch o‘z harbiy qo‘shiniga ega edi.", True),
       ("Shaharlarda ixtisoslashgan qurol-yarog‘ ustaxonalari bo‘lgan.", True),
       ("Ot jangda himoyalanmagan.", False)],
      "III noto‘g‘ri: ot ham zirhli abzal bilan himoyalangan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["«Turon» atamasining «Avesto»da tilga olinishi", "Turon hududining eftaliylar tarkibiga kirishi (V asr)", "O‘rta Osiyoning Turk xoqonligiga o‘tishi (VI asr)"],
      "Avesto → V asr → VI asr.")
t.MATCH("Qurol va jihozlarni ta’riflari bilan moslashtiring.", ["palash", "gurzi", "dubulg‘a", "uzangi"],
        ["uzun va og‘ir qilich", "eftaliylarning asosiy jang quroli", "temirdan yasalgan bosh himoyasi", "otda mustahkam o‘tirish uchun turkiylar kashfiyoti", "qal’a devori"], 'abcd',
        "Palash – og‘ir qilich; gurzi – eftaliylar; dubulg‘a – bosh himoyasi; uzangi – kashfiyot.")
t.VENN("Eftaliylar qo‘shini", "Turk xoqonligi qo‘shini",
       [("jangda asosan gurzidan foydalangan", 1), ("kushonlar siyosatini davom ettirgan davlat qo‘shini", 1),
        ("o‘nlik, yuzlik, minglik, tumanlardan tashkil topgan", 2), ("har bir tuman o‘z tug‘iga ega", 2),
        ("asosan otliqlardan iborat", 3)],
       "Ikkalasi asosan otliqlardan iborat bo‘lgan.")
t.MAPN('ca', ['Samarqand', 'Xorazm', 'Termiz', 'Toshkent'], "Xitoylik sayyoh hokimining qabilasidan bo‘lgan jangchilarni «jasur va g‘ayratli» deb ta’riflagan shahar xaritada qaysi raqamda?",
       "Samarqand.")
