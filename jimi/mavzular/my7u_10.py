from qlib import Topic, PLACES, REG
TOPICS = {}

# 43-44. Boy ma'naviyat
t = Topic('y7u43-44', 7143); TOPICS['y7u43-44'] = t
t.B("Musulmon olamidagi dastlabki madrasalar qachon faoliyat ko‘rsata boshlagan?", "VIII asrning oxirlarida", "X asr o‘rtalarida", "VI asrda", "XII asrda", "VIII asrning oxirlarida.")
t.B("Qur’onni tafsir qiluvchi olimlar qanday atalgan?", "mufassirlar", "muhaddislar", "faqihlar", "mutakallimlar", "Mufassirlar.")
t.B("Hadis to‘plovchi olimlar qanday atalgan?", "muhaddislar", "mufassirlar", "muftilar", "qozilar", "Muhaddislar.")
t.B("«Hadis ilmining sultoni» unvoniga sazovor bo‘lgan alloma kim?", "Imom Buxoriy", "Imom Termiziy", "Hakim Termiziy", "Zamaxshariy", "Imom Buxoriy.")
t.B("Imom Buxoriy nechta hadisni yodida saqlagan?", "olti yuz mingga yaqin", "yetti ming", "to‘rt ming", "bir million", "600 mingga yaqin.")
t.B("«Al-Jome as-sahih» necha yil davomida yozib tugatilgan?", "16 yil", "5 yil", "10 yil", "25 yil", "16 yil.")
t.B("Imom Buxoriyni hadis to‘plamini tuzishga undagan olim kim?", "Is’hoq Rohuvaih", "Imom Termiziy", "Abu Hanifa", "Molik ibn Anas", "Is’hoq Rohuvaih.")
t.B("Imom Buxoriy sahih to‘plamidagi takrorlanmaydigan hadislar soni qancha?", "4 000", "7 275", "600 000", "100", "4 000 (takrorlanadiganlari bilan 7 275).")
t.B("Musulmonlar dunyodagi birinchi shifoxonani qachon tashkil qilgan?", "707-yilda", "1004-yilda", "868-yilda", "751-yilda", "707-yilda.")
t.B("Imom Termiziy qayerda tug‘ilgan?", "Bug‘ qishlog‘ida (Sherobod tumani)", "Buxoroda", "Samarqandda", "Nishopurda", "Bug‘ qishlog‘i, hozirgi Sherobod tumani.")
t.B("Imom Termiziy va Imom Buxoriy qaysi shaharda uchrashgan?", "Nishopurda", "Bag‘dodda", "Makkada", "Termizda", "Nishopurda.")
t.B("Imom Termiziyning eng mashhur asari qaysi?", "«Al-Jome’ as-sahih»", "«Kashshof»", "«Hidoya»", "«Navodir al-usul»", "«Al-Jome’ as-sahih».")
t.B("«Jorulloh» – «Allohning qo‘shnisi» deb ulug‘langan olim kim?", "Mahmud Zamaxshariy", "Burhoniddin Marg‘inoniy", "Hakim Termiziy", "Narshaxiy", "Mahmud Zamaxshariy.")
t.B("Zamaxshariyning Makkada yozilgan Qur’on tafsiri qanday nomlanadi?", "«Kashshof»", "«Al-Mufassal»", "«Hidoya»", "«Xatm ul-avliyo»", "«Kashshof».")
t.B("Burhoniddin Marg‘inoniyning shoh asari qaysi?", "«Hidoya»", "«Kashshof»", "«Buxoro tarixi»", "«Al-Jome as-sahih»", "«Hidoya».")
t.B("«Hidoya» asari qaysi shaharda, qachon yozilgan?", "Samarqandda, 1178-yilda", "Marg‘ilonda, 1123-yilda", "Buxoroda, 1197-yilda", "Makkada, 1118-yilda", "Samarqandda, 1178-yilda.")
t.B("«Hidoya» necha bobdan iborat?", "57", "16", "100", "40", "57 bob.")
t.B("Hakim Termiziyga berilgan «al-Hakim» nomining ma’nosi nima?", "«(borliqdagi) hikmatni anglagan zot»", "«Allohning qo‘shnisi»", "«Hadis sultoni»", "«Islom dalili»", "«Hikmatni anglagan zot».")
t.B("Narshaxiyning «Buxoro tarixi» asari qaysi amirga bag‘ishlangan?", "Nuh ibn Nasr", "Ismoil Somoniy", "Nasr ibn Ahmad", "Ahmad ibn Asad", "Nuh ibn Nasr.")
t.NAT("Imom Buxoriy hadis qabul qilishda roviyning musulmonligi, aqli rasoligi, rostgo‘yligi va xotirasini talab qilgan.", "to‘plamga faqat sahih – ishonchli hadislar kiritildi", "barcha hadislar tekshirmasdan kiritildi", "kitob yozilmay qoldi", "hadislar soni 600 mingga yetdi", "Faqat sahih hadislar.")
t.NAT("Bag‘dod muhaddislari yuzta hadisning matn va isnodlarini almashtirib, Imom Buxoriyni sinadi.", "u barcha hadislarning isnod va matnlarini joy-joyiga qo‘yib, olimlarni qoyil qoldirdi", "u sinovdan o‘ta olmadi", "u Bag‘doddan haydaldi", "u hadis to‘plashni to‘xtatdi", "Sinovdan o‘tdi.")
t.NAT("Narshaxiy «Buxoro tarixi»ni arab tilida yozgan, ammo asl nusxa saqlanmagan.", "asarning fors tiliga tarjima qilingan, tahrir qilingan nusxasi saqlangan", "asar butunlay yo‘qolgan", "asar faqat rus tilida mavjud", "asar faqat og‘zaki saqlangan", "Fors tarjimasi saqlangan.")
t.NAT("Madrasalarda ta’lim natijasini ko‘rsatdi.", "yurtimizdan buyuk mufassir va muhaddislar yetishib chiqdi", "madrasalar yopildi", "ilm-fan to‘xtadi", "olimlar yurtni tark etdi", "Mufassir va muhaddislar.")
t.TF("Imom Termiziyning «Al-Jome’ as-sahih» asari 6 ta ishonchli hadislar to‘plamidan biri.", True, "To‘g‘ri.")
t.TF("Zamaxshariy Buxoroda vafot etgan.", False, "Noto‘g‘ri: u Ko‘hna Urganchda vafot etgan.")
t.TF4([("Burhoniddin Marg‘inoniy «Shayx ul-islom» martabasiga sazovor bo‘lgan.", True), ("Hakim Termiziyning «Navodir al-usul» qo‘lyozmasi O‘zbekiston musulmonlar idorasi kutubxonasida saqlanadi.", True),
       ("Narshaxiy somoniylar saroyida kotiblik qilgan.", True), ("Zamaxshariy «Al-Mufassal»ni Gurganchda yozgan.", False)],
      "4-noto‘g‘ri: «Al-Mufassal»ni Makkada yashagan paytida yozgan.")
t.MUL([("Ibn Sino, Zamaxshariy, Forobiy, Beruniy diniy bilimlar bo‘yicha ham asarlar yozgan.", True),
       ("«Al-Jome as-sahih» Qur’ondan keyingi ikkinchi muhim manba sifatida baholanadi.", True),
       ("Marg‘inoniy shofe’iy mazhabi bo‘yicha buyuk faqih bo‘lgan.", False)],
      "III noto‘g‘ri: u hanafiy mazhabi bo‘yicha buyuk faqih va mujtahid.")
t.CHR("Allomalarni tug‘ilgan yillari bo‘yicha joylashtiring.", ["Imom Termiziy", "Narshaxiy", "Mahmud Zamaxshariy", "Burhoniddin Marg‘inoniy"],
      "824 → 899 → 1075 → 1123.")
t.MATCH("Allomalarni asarlari bilan moslashtiring.", ["Imom Buxoriy", "Zamaxshariy", "Marg‘inoniy", "Narshaxiy"],
        ["«Al-Jome as-sahih»", "«Kashshof»", "«Hidoya»", "«Buxoro tarixi»", "«Siyosatnoma»"], 'abcd',
        "Buxoriy – Sahih; Zamaxshariy – Kashshof; Marg‘inoniy – Hidoya; Narshaxiy – Buxoro tarixi.")
t.VENN("Imom Buxoriy", "Imom Termiziy",
       [("«Hadis ilmining sultoni»", 1), ("600 mingga yaqin hadisni yod bilgan", 1),
        ("Bug‘ qishlog‘ida tug‘ilgan", 2), ("«Ash-Shamoil an-nabaviya» muallifi", 2),
        ("«Al-Jome as-sahih» nomli hadis to‘plami muallifi", 3)],
       "Ikkalasining ham «Al-Jome as-sahih» nomli to‘plami bor.")
t.MAPN('uzb', ['Termiz', 'Marg‘ilon', 'Ko‘hna Urganch', 'Buxoro'], "Imom Termiziy tug‘ilgan Bug‘ qishlog‘i (Sherobod tumani) joylashgan viloyat markazi – nisbasi olingan shahar xaritada qaysi raqamda?",
       "Termiz.")

# 45-46. IX–XII asrlarda ilm-fan va madaniyat
t = Topic('y7u45-46', 7145); TOPICS['y7u45-46'] = t
t.B("Moddalarning solishtirma og‘irligini aniqlash usulini ilk bor kim kashf etgan?", "Beruniy", "Ibn Sino", "Xorazmiy", "Farg‘oniy", "Beruniy, Ma’mun akademiyasida.")
t.B("IX asrga qadar binolar asosan nimadan qurilgan?", "loy va xom g‘ishtdan", "pishiq g‘ishtdan", "toshdan", "yog‘ochdan", "Loy va xom g‘ishtdan.")
t.B("Sariq loydan tayyorlanib, xumdonlarda pishirilgan qurilish ashyosi xalq orasida qanday atalgan?", "«musulmon g‘isht»", "«parchin»", "«koshin»", "«paxsa»", "«Musulmon g‘isht».")
t.B("Bag‘doddagi «Nizomiya» madrasalaridan birida nechta talaba ta’lim olgan?", "olti ming", "olti yuz", "oltmish ming", "oltmish", "Olti ming.")
t.B("Qaysi shahardagi madrasaga shifoxona ham biriktirilgan?", "Nishopur", "Buxoro", "Gurganch", "Samarqand", "Nishopur.")
t.B("Ma’mun 813-yilda qayerdan Bag‘dod xalifaligi taxtiga o‘tirdi?", "Marv noibi sifatida", "Buxoro amiri sifatida", "Xorazmshoh sifatida", "Samarqand hokimi sifatida", "Marv noibi edi.")
t.B("Ma’mun akademiyasiga qaysi xorazmshoh asos solgan?", "Abul Hasan Ali ibn Ma’mun", "Otsiz", "Takash", "Afrig‘", "Abul Hasan Ali ibn Ma’mun.")
t.B("Ma’mun akademiyasi qachon asos solingan?", "1004-yilda", "813-yilda", "1017-yilda", "1077-yilda", "1004-yilda, Gurganchda.")
t.B("Ma’mun akademiyasida ilm ahliga kim boshchilik qilgan?", "Abu Rayhon Beruniy", "Abu Ali ibn Sino", "Abul Xayr Hammor", "Abu Nasr", "Abu Rayhon Beruniy.")
t.B("Ma’mun akademiyasida kimyo maktabiga kim rahbarlik qilgan?", "Abul Xayr Hammor", "Beruniy", "Abu Nasr", "Ibn Sino", "Abul Xayr Hammor.")
t.B("Ma’mun akademiyasida matematika maktabi kimga tegishli edi?", "Abu Nasr", "Beruniy", "Abul Xayr Hammor", "Xorazmiy", "Abu Nasr.")
t.B("Ma’mun akademiyasi olimlari kimning asarlari sharhlovchilari yoki davomchilari bo‘lgan?", "Muhammad Muso Xorazmiy", "Aristotel", "Ptolemey", "Galen", "Muhammad Muso Xorazmiy.")
t.B("XI–XII asrlarda imoratlarning peshtoqlari qanday shaklda qurilgan?", "sakkiz burchakli", "doira shaklida", "uchburchak", "to‘rtburchak", "Sakkiz burchakli peshtoqlar.")
t.NAT("Mintaqaga islom dini kirib keldi.", "mahalliy an’analar islom madaniyati bilan uyg‘unlashib, yuksalish pallasiga kirdi", "mahalliy madaniyat yo‘q bo‘lib ketdi", "me’morchilik to‘xtadi", "hunarmandchilik taqiqlandi", "Uyg‘unlashish va yuksalish.")
t.NAT("Iqtisodiy ahvol yaxshilanib, shaharlar ahamiyati ortdi.", "binolarda xom g‘isht o‘rniga pishiq g‘isht ishlatila boshlandi", "shaharlar bo‘shab qoldi", "qurilish to‘xtadi", "faqat chodirlar tikildi", "Pishiq g‘isht.")
t.NAT("Ziyoratchilar soni ko‘p edi.", "masjid va maqbaralar yonida maxsus hujralar qurila boshlandi", "ziyoratgohlar yopildi", "masjidlar buzildi", "ziyorat taqiqlandi", "Maxsus hujralar.")
t.NAT("Ma’mun Bag‘dod taxtiga o‘tirdi.", "u Xuroson, Movarounnahr va Xorazm ilm ahlini, jumladan Xorazmiyni Bag‘dodga olib ketdi", "u olimlarni quvib chiqardi", "u madrasalarni yopdi", "u Xorazmni vayron qildi", "Xorazmiy Bag‘dodga ketdi.")
t.TF("Ma’mun akademiyasida Abu Ali ibn Sino ham faoliyat yuritgan.", True, "To‘g‘ri.")
t.TF("Ma’mun akademiyasida faqat diniy bilimlar o‘rganilgan.", False, "Noto‘g‘ri: astronomiya, matematika, kimyo, tibbiyot va boshqa dunyoviy fanlar ham o‘rganilgan.")
t.TF4([("Saljuqiylar davrida madrasa talabalariga oylik nafaqa berilgan.", True), ("Har bir madrasa qoshida kutubxona bo‘lgan.", True),
       ("Akademiya olimlari Platon, Aristotel, Ptolemey asarlariga sharhlar bitgan.", True), ("Ma’mun akademiyasi Bag‘dodda joylashgan.", False)],
      "4-noto‘g‘ri: Ma’mun akademiyasi Gurganchda (Xorazm) joylashgan.")
t.MUL([("Naqshinkor g‘isht terish san’ati rivojlangan.", True),
       ("Me’moriy uslublar algebra va geometriya rivojlanganidan dalolat beradi.", True),
       ("Ma’mun akademiyasi olimlari faqat arab tilini bilgan.", False)],
      "III noto‘g‘ri: ular arab, fors, hind, lotin, yunon va turkiy tillarni bilgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Ma’mun Bag‘dod taxtiga o‘tirdi", "Ma’mun akademiyasiga asos solindi", "Mahmud G‘aznaviy Xorazmni egalladi"],
      "813 → 1004 → 1017.")
t.MATCH("Ma’mun akademiyasi olimlarini sohalari bilan moslashtiring.", ["Beruniy", "Abu Nasr", "Abul Xayr Hammor", "Ibn Sino"],
        ["astronomiya maktabi, akademiya rahbari", "matematika maktabi", "kimyo maktabi", "tibbiyot", "algebra asoschisi"], 'abcd',
        "Beruniy – astronomiya; Abu Nasr – matematika; Hammor – kimyo; Ibn Sino – tibbiyot.")
t.VENN("Ma’mun akademiyasi (Gurganch)", "«Nizomiya» madrasalari",
       [("1004-yilda asos solingan", 1), ("Beruniy boshchilik qilgan", 1),
        ("Nizomulmulk asos solgan", 2), ("Bag‘dodda olti ming talaba", 2),
        ("ilm-fan va ta’lim markazi", 3)],
       "Ikkalasi ilm-fan va ta’lim markazi.")
t.MAPN('ca', ['Ko‘hna Urganch', 'Buxoro', 'Nishopur', 'Marv'], "1004-yilda Ma’mun akademiyasi asos solingan Gurganch shahri xaritada qaysi raqamda?",
       "Gurganch (Ko‘hna Urganch).")
