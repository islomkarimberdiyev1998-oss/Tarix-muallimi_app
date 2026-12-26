from qlib import Topic, PLACES, REG
TOPICS = {}

# 47-48. Xorazmiy
t = Topic('y7u47-48', 7147); TOPICS['y7u47-48'] = t
t.B("Muhammad ibn Muso al-Xorazmiy qayerda tug‘ilgan?", "Xivada", "Buxoroda", "Bag‘dodda", "Gurganchda", "Xivada.")
t.B("Xorazmiy qaysi yillarda yashagan?", "783–850-yillarda", "797–865-yillarda", "873–950-yillarda", "973–1048-yillarda", "783–850.")
t.B("«Algebra» so‘zi Xorazmiyning qaysi risolasidan olingan?", "«Al-jabr val-muqobala»", "«Kitob surat al-arz»", "«Zij»", "«Hind hisobi haqida kitob»", "«Al-jabr val-muqobala».")
t.B("Xorazmiy nomi fanda qanday atama shaklida o‘rnashib qolgan?", "algoritm", "algebra", "arifmetika", "astronomiya", "Algoritm.")
t.B("Xorazmiyning arifmetikaga oid risolasi qaysi raqamlarga asoslangan?", "hind raqamlariga", "rim raqamlariga", "yunon harflariga", "xitoy ieroglif raqamlariga", "Hind raqamlariga.")
t.B("Xorazmiy qalamiga mansub asarlardan nechtasi bizgacha yetib kelgan?", "10 tasi", "20 tasi", "150 tasi", "3 tasi", "20 dan ortiq asardan 10 tasi.")
t.B("Xorazmiyning geografiyaga oid asari qaysi?", "«Kitob surat al-arz»", "«Zij»", "«Kitob ar-ruhoma»", "«Kitob at-tarix»", "«Kitob surat al-arz».")
t.B("Algebrada ildiz qanday atalgan?", "jizr (shay)", "mol", "dirham", "muqobala", "Jizr yoki shay.")
t.B("Xorazmiyga ko‘ra kvadrat qanday atalgan?", "mol", "jizr", "shay", "dirham", "Mol.")
t.B("Yevropalik olimlar hisob-kitoblar tagiga qanday ibora yozishgan?", "«diksit Algoritmi»", "«Alfraganus»", "«Avitsenna»", "«Almuallim as-Soniy»", "«Diksit Algoritmi» – «Al-Xorazmiy shunday deydi».")
t.B("Qaysi yili Oyning krateri Muso Xorazmiy nomi bilan atalgan?", "1976-yilda", "1990-yilda", "2009-yilda", "1957-yilda", "1976-yilda.")
t.B("Xorazmiy qaysi xalifa uchun jahon xaritasini yaratishga yordam bergan?", "Ma’mun", "Horun ar-Rashid", "Mu’tazid", "Marvon", "Xalifa Ma’mun (813–833).")
t.B("Xorazmiy yer meridiani darajasini qayerda o‘lchagan?", "Suriyadagi Sinjor tekisligida", "Misrdagi Nil vodiysida", "Xorazmda", "Bag‘dod yonida", "Sinjor tekisligida.")
t.B("Xorazmiy haqida «uning «ichida» musulmon o‘zbek otaxon yashirin o‘tiradi» degan Britaniya jurnalisti kim?", "Endryu Marr", "Jorj Sarton", "Hamid Rizo", "Regiomontan", "Endryu Marr.")
t.NAT("Xorazmiy hind sanoq tizimidan foydalanib, nolni son sifatida e’tirof etdi.", "avval ilojsiz bo‘lgan mavhum va murakkab masalalarni hal qilish imkoni tug‘ildi", "matematika rivojlanishi to‘xtadi", "rim raqamlari keng tarqaldi", "hisob-kitob qiyinlashdi", "Murakkab masalalar yechildi.")
t.NAT("Xorazmiyning arifmetik risolasi hind raqamlariga asoslangan edi.", "o‘nlik hisoblash sistemasi Yevropada tarqaldi", "Yevropa o‘nlik sistemani rad etdi", "hind raqamlari unutildi", "faqat Xitoyda tarqaldi", "O‘nlik sistema Yevropada.")
t.NAT("«Al-jabr val-muqobala» meros taqsimlash, savdo, yer o‘lchash uchun zarur deb yozilgan.", "u algebra asoslari va uni amalda qo‘llashga bag‘ishlangan mukammal darslik bo‘ldi", "u faqat nazariy kitob bo‘lib qoldi", "u she’riy to‘plam edi", "u tibbiyotga oid edi", "Amaliy darslik.")
t.NAT("G‘arbda ko‘pchilik yer tekis deb ishonib yurgan edi.", "Xorazmiy sayyoramiz yumaloq ekanini isbotlagan", "Xorazmiy ham yerni tekis deb bilgan", "Xorazmiy bu masala bilan shug‘ullanmagan", "Xorazmiy yerni uchburchak deb hisoblagan", "Yer yumaloq.")
t.TF("Xorazmiy birinchi va ikkinchi darajali tenglamalarni yechish usullarini bayon qilgan.", True, "To‘g‘ri.")
t.TF("Xorazmiyning tenglamalar isboti hozirgi algebraik isbotga mutlaqo mos kelmaydi.", False, "Noto‘g‘ri: geometrik tilda bo‘lsa-da, mohiyatan hozirgi algebraik isbotga mos.")
t.TF4([("Xorazmiyning «Usturlob yasash haqida kitob» asari bor.", True), ("Xorazmiy Yer atrofini topish loyihasida ishtirok etgan.", True),
       ("Xorazmiy algebra fanining asoschisi hisoblanadi.", True), ("Xorazmiy Ma’mun akademiyasini Gurganchda tashkil qilgan.", False)],
      "4-noto‘g‘ri: Ma’mun akademiyasiga 1004-yilda xorazmshoh Abul Hasan Ali ibn Ma’mun asos solgan.")
t.MUL([("Xorazmiy ko‘plab hind qo‘lyozmalarini o‘rgangan.", True),
       ("Xorazmiy «Kitob at-tarix» asarini ham yozgan.", True),
       ("Xorazmiy 1 dan 9 gacha sanoq tizimini birinchi bo‘lib o‘ylab topgan.", False)],
      "III noto‘g‘ri: 1–9 sanoq tizimini hind matematigi tuzgan; Xorazmiy nolni son sifatida e’tirof etib, arab sanoq tizimiga asos solgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Xorazmiyning tug‘ilishi", "Ma’munning xalifa bo‘lishi", "Xorazmiyning vafoti", "Oy kraterining Xorazmiy nomi bilan atalishi"],
      "783 → 813 → 850 → 1976.")
t.MATCH("Xorazmiy asarlarini sohalari bilan moslashtiring.", ["«Al-jabr val-muqobala»", "«Hind hisobi haqida kitob»", "«Kitob surat al-arz»", "«Zij»"],
        ["algebra", "arifmetika", "geografiya", "astronomik jadvallar", "tibbiyot"], 'abcd',
        "Al-jabr – algebra; Hind hisobi – arifmetika; Surat al-arz – geografiya; Zij – astronomiya.")
t.VENN("Xorazmiy", "Ahmad Farg‘oniy",
       [("algebra asoschisi", 1), ("Sinjor tekisligida meridian darajasini o‘lchagan", 1),
        ("Qohira yaqinida nilometr yasagan", 2), ("G‘arbda «Alfraganus» nomi bilan mashhur", 2),
        ("xalifa Ma’mun davrida ilmiy faoliyat olib borgan", 3)],
       "Ikkalasi Ma’mun davrida Bag‘dodda faoliyat olib borgan.")
t.MAPN('saljuq', ['Xiva', 'Bag‘dod', 'Damashq', 'Qohira'], "Muhammad ibn Muso al-Xorazmiy tug‘ilgan shahar xaritada qaysi raqamda?",
       "Xiva.")

# 49-50. Ahmad Farg'oniy
t = Topic('y7u49-50', 7149); TOPICS['y7u49-50'] = t
t.B("Ahmad Farg‘oniy qaysi yillarda yashagan?", "797–865-yillarda", "783–850-yillarda", "873–950-yillarda", "980–1037-yillarda", "797–865.")
t.B("Ahmad Farg‘oniy qayerda tug‘ilgan?", "Qubo (Quva) qishlog‘ida", "Marg‘ilonda", "Axsikentda", "O‘zgandda", "Farg‘ona vodiysidagi Qubo (Quva).")
t.B("Farg‘oniy avval qaysi shahardagi rasadxonada ishlagan?", "Bag‘dod", "Damashq", "Qohira", "Samarqand", "Bag‘dodda, keyin Damashqda.")
t.B("Farg‘oniyning «Samoviy harakatlar va umumiy ilmi nujum» asari qanday nom bilan mashhur?", "«Astronomiya asoslari haqidagi kitob»", "«Zij»", "«Kitob surat al-arz»", "«Qonuni Mas’udiy»", "«Astronomiya asoslari haqidagi kitob».")
t.B("Farg‘oniy asari XII asrda necha marta lotin tiliga tarjima qilingan?", "ikki marta", "bir marta", "o‘n marta", "qirq marta", "Ikki marta.")
t.B("Farg‘oniy Yevropada qanday nom bilan tanilgan?", "Alfraganus", "Algoritmi", "Avitsenna", "Alfarabius", "Alfraganus.")
t.B("Farg‘oniy 861-yilda qayerda nilometr yasagan?", "Qohira yaqinidagi Ravzo orolida", "Bag‘dodda", "Damashqda", "Iskandariyada", "Ravzo orolida, Qohira yaqinida.")
t.B("Farg‘oniy yasagan suv sathini o‘lchovchi uskuna qanday nomlangan?", "«Miqyosi Nil»", "«Usturlob»", "«Zij»", "«Ruhoma»", "«Miqyosi Nil» – nilometr.")
t.B("Misr hududining qancha qismida dehqonchilik qilish mumkin bo‘lgan?", "atigi olti foizida", "yarmida", "o‘ttiz foizida", "to‘qson foizida", "Atigi 6%.")
t.B("XV asrda Avstriya va Italiya universitetlarida Farg‘oniy asarlari asosida ma’ruza o‘qigan olim kim?", "Regiomontan", "Dante", "Shiller", "Karl Linney", "Regiomontan.")
t.B("Farg‘oniy nomini tilga olgan XIV asr shoiri kim?", "Dante", "Shiller", "Gyote", "Shekspir", "Dante (XVIII asrda – Shiller).")
t.B("Farg‘oniy qaysi tilda ilmiy atamashunoslikni belgilashga katta hissa qo‘shgan?", "arab tilida", "lotin tilida", "fors tilida", "yunon tilida", "Arab tilida.")
t.NAT("Nil suv sathi tizginsiz bo‘lib, davlat yer egalaridan birdek soliq talab qilardi.", "Farg‘oniy daryodan uzoq-yaqinlikka qarab hosildorlik jadvali va adolatli soliq tizimini yaratdi", "Farg‘oniy soliqlarni bekor qildi", "Misrda dehqonchilik to‘xtadi", "Nil to‘g‘on bilan to‘sildi", "Adolatli soliq tizimi.")
t.NAT("Farg‘oniyning asari XIII asrda Yevropa tillariga tarjima qilindi.", "Farg‘oniy «Alfraganus» nomi bilan dunyoga tanildi", "asar unutildi", "asar faqat arab tilida qoldi", "Farg‘oniy Yevropada noma’lum qoldi", "Alfraganus.")
t.NAT("Suv sathi ko‘tarilganda", "yeri daryoga yaqin dehqonlar kamroq, uzoqdagilar ko‘proq soliq to‘lagan", "hamma bir xil soliq to‘lagan", "soliq umuman olinmagan", "yeri yaqin dehqonlar ko‘proq to‘lagan", "Yaqinlar kamroq to‘lagan.")
t.NAT("Farg‘oniy yaratgan qurilmani arablar «haqiqiy adolat tarozisi» deb bildi.", "«Miqyosi Nil» hamon ishchi holatda saqlab kelinmoqda", "qurilma buzib tashlangan", "qurilma Yevropaga olib ketilgan", "qurilma faqat bir yil ishlagan", "Ishchi holatda saqlanmoqda.")
t.TF("Oydagi kraterlardan biriga Ahmad al-Farg‘oniy nomi berilgan.", True, "To‘g‘ri.")
t.TF("Farg‘oniy Ptolemey ma’lumotlarini tekshirmasdan qabul qilgan.", False, "Noto‘g‘ri: u Ptolemeyning «Yulduzlar jadvali» ma’lumotlarini qayta ko‘rib chiqishda ishtirok etgan.")
t.TF4([("Farg‘oniy «Usturlob yasash haqida kitob» asarini yozgan.", True), ("Farg‘oniy Damashq rasadxonasida yangi «Zij» yaratishga rahbarlik qilgan.", True),
       ("Nil daryosining uzunligi to‘rt ming kilometr.", True), ("Farg‘oniy nilometrni Dajla daryosida sinab ko‘rgan.", False)],
      "4-noto‘g‘ri: uskuna ilk bor Nil daryosida sinab ko‘rilgan.")
t.MUL([("«Al-Farg‘oniy jadvallari» qo‘lyozmasi turli mamlakatlar kutubxonalarida saqlanmoqda.", True),
       ("Farg‘oniy ayrim astronomik asboblarni ixtiro etgan.", True),
       ("Farg‘oniy hayoti haqida juda ko‘p batafsil ma’lumot saqlangan.", False)],
      "III noto‘g‘ri: uning hayoti haqida juda oz ma’lumot saqlangan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Farg‘oniyning tug‘ilishi", "nilometrning yasalishi", "Farg‘oniyning vafoti", "asarning lotin tiliga tarjimasi (XII asr)", "Regiomontanning ma’ruzalari (XV asr)"],
      "797 → 861 → 865 → XII asr → XV asr.")
t.MATCH("Moslashtiring.", ["Alfraganus", "Regiomontan", "Ravzo oroli", "Qubo"],
        ["Farg‘oniyning Yevropadagi nomi", "Farg‘oniy asarlari asosida ma’ruza o‘qigan olim", "nilometr qurilgan joy", "Farg‘oniy tug‘ilgan qishloq", "Xorazmiy tug‘ilgan shahar"], 'abcd',
        "Alfraganus – nom; Regiomontan – olim; Ravzo – nilometr; Qubo – tug‘ilgan joy.")
t.VENN("Bag‘dod rasadxonasi", "«Miqyosi Nil»",
       [("Farg‘oniy dastlab shu yerda ishlagan", 1), ("osmon jismlarini kuzatish", 1),
        ("861-yilda Ravzo orolida qurilgan", 2), ("suv sathini o‘lchash", 2),
        ("Ahmad Farg‘oniy faoliyati bilan bog‘liq", 3)],
       "Ikkalasi Farg‘oniy faoliyati bilan bog‘liq.")
t.MAPN('saljuq', ['Qohira', 'Bag‘dod', 'Damashq', 'Marv'], "Ahmad Farg‘oniy 861-yilda nilometr yasagan Ravzo oroli qaysi shahar yaqinida? Xaritadagi raqamni toping.",
       "Qohira.")

# 51-52. Forobiy
t = Topic('y7u51-52', 7151); TOPICS['y7u51-52'] = t
t.B("Abu Nasr Forobiy qaysi yillarda yashagan?", "873–950-yillarda", "783–850-yillarda", "980–1037-yillarda", "973–1048-yillarda", "873–950.")
t.B("Forobiy qayerda tug‘ilgan?", "Forob (O‘tror) shahrida", "Buxoroda", "Samarqandda", "Kat shahrida", "Sirdaryo o‘ng qirg‘og‘idagi Forob (O‘tror).")
t.B("Forobiy Sharqda qanday unvonga sazovor bo‘lgan?", "«Al-muallim as-Soniy» – «Ikkinchi muallim»", "«Shayx ar-rais»", "«Hujjatul islom»", "«Imomi A’zam»", "«Ikkinchi muallim», «Sharq Arastusi».")
t.B("Forobiy kimdan keyin «Ikkinchi muallim» deb atalgan?", "Aristoteldan", "Platondan", "Ptolemeydan", "Pifagordan", "Aristoteldan keyin.")
t.B("Ayrim ma’lumotlarga ko‘ra Forobiy nechtadan ortiq tilni bilgan?", "70", "7", "30", "150", "70 dan ortiq.")
t.B("Forobiy nechtadan ortiq asar yaratgan?", "160", "150", "400", "20", "160 dan ortiq.")
t.B("Forobiyning adolatli jamiyat haqidagi mashhur risolasi qaysi?", "«Fozil odamlar shahri»", "«Siyosatnoma»", "«Qobusnoma»", "«Hidoya»", "«Fozil odamlar shahri».")
t.B("Forobiyning musiqa nazariyasiga oid asari qaysi?", "«Musiqa haqida katta kitob»", "«Saydana»", "«Kitob ar-ruhoma»", "«Mineralogiya»", "«Musiqa haqida katta kitob».")
t.B("Forobiy qaysi yunon faylasufining asarlarini batafsil izohlagan?", "Aristotel", "Pifagor", "Arximed", "Gippokrat", "Aristotel («Metafizika», «Etika» va b.).")
t.B("Aristotelning «Metafizika»sini 40 marta o‘qib tushunolmagan, keyin Forobiy risolasi yordamida tushungan olim kim?", "Ibn Sino", "Beruniy", "Umar Xayyom", "G‘azzoliy", "Abu Ali ibn Sino.")
t.B("Forobiy asarlarini asosan qaysi tilda yozgan?", "arab tilida", "turkiy tilda", "yunon tilida", "lotin tilida", "Arab tilida.")
t.B("Forobiyga ko‘ra rahbar bo‘lishning shartlaridan biri nima?", "tabiatida rahbarlik qobiliyati bo‘lishi", "boy bo‘lishi", "harbiy bo‘lishi", "chet ellik bo‘lishi", "Rahbarlik qobiliyati va xalq hurmati.")
t.NAT("Forobiy o‘z zamonasining barcha ilmlarini mukammal egalladi.", "u «Ikkinchi muallim» va «Sharq Arastusi» unvonlariga sazovor bo‘ldi", "u faqat shoir sifatida tanildi", "u unutilib ketdi", "u faqat tibbiyot bilan shug‘ullandi", "Ikkinchi muallim.")
t.NAT("Forobiy yunon faylasuflari asarlariga sharhlar yozdi.", "o‘rta asr Yevropasi ham yunon ilmi bilan tanishdi", "yunon ilmi unutildi", "Yevropa yunon ilmini rad etdi", "sharhlar yoqib yuborildi", "Yevropaga yunon ilmi.")
t.NAT("Forobiy musiqani inson tarbiyasiga ta’sir qiluvchi omil deb bildi.", "u musiqani nafosat va axloqni tarbiyalovchi muhim vosita deb hisobladi", "u musiqani taqiqladi", "u musiqani foydasiz deb bildi", "u faqat harbiy musiqani tan oldi", "Tarbiya vositasi.")
t.NAT("Barcha xalqlar baxtga erishish uchun bir-biriga yordam bersa,", "Forobiyga ko‘ra butun yer yuzi fazilatli bo‘ladi", "urushlar ko‘payadi", "davlatlar yo‘qoladi", "ilm-fan to‘xtaydi", "Fazilatli yer yuzi.")
t.TF("Forobiy turkiy qabilalardan bo‘lgan harbiy xizmatchi oilasida tug‘ilgan.", True, "To‘g‘ri.")
t.TF("Forobiy faqat tabiiy fanlar bilan shug‘ullangan.", False, "Noto‘g‘ri: u ijtimoiy-siyosiy hayot, davlat boshqaruvi, axloq, pedagogika bo‘yicha ham asarlar yozgan.")
t.TF4([("«Baxt-saodatga erishuv yo‘llari» Forobiy asari.", True), ("Ibn Sino, Umar Xayyom, Beruniy Forobiy ta’limotini o‘rgangan.", True),
       ("Forobiy arab va fors tillarida falsafiy she’rlar ham yozgan.", True), ("Forobiy Ibn Sinodan keyin tug‘ilgan.", False)],
      "4-noto‘g‘ri: Forobiy vafoti bilan Ibn Sino tug‘ilishi orasida o‘ttiz yil farq bor.")
t.MUL([("«Urush va tinch turmush haqida kitob» Forobiy asari.", True),
       ("Forobiy Platon, Yevklid, Ptolemey asarlariga sharhlar yozgan.", True),
       ("Forobiy adolatli jamiyat nazariyasini yevropalik olimlardan keyin yaratgan.", False)],
      "III noto‘g‘ri: u yevropalik olimlardan bir necha asr ilgari bunga hissa qo‘shgan.")
t.CHR("Allomalarni tug‘ilgan yillari bo‘yicha joylashtiring.", ["Muhammad ibn Muso al-Xorazmiy", "Ahmad Farg‘oniy", "Abu Nasr Forobiy", "Abu Rayhon Beruniy", "Abu Ali ibn Sino"],
      "783 → 797 → 873 → 973 → 980.")
t.MATCH("Allomalarni unvonlari yoki nomlari bilan moslashtiring.", ["Forobiy", "Ibn Sino", "Farg‘oniy", "Xorazmiy"],
        ["«Ikkinchi muallim»", "«Shayx ar-rais»", "«Alfraganus»", "«Algoritmi»", "«Hujjatul islom»"], 'abcd',
        "Forobiy – Ikkinchi muallim; Ibn Sino – Shayx ar-rais; Farg‘oniy – Alfraganus; Xorazmiy – Algoritmi.")
t.VENN("Forobiy", "Ibn Sino",
       [("«Fozil odamlar shahri» muallifi", 1), ("«Ikkinchi muallim»", 1),
        ("«Tib qonunlari» muallifi", 2), ("«Shayx ar-rais»", 2),
        ("Sharqning buyuk hakimlaridan biri", 3)],
       "Ikkalasi Sharqning buyuk hakimlari.")
t.MAPN('ca', ['O‘tror', 'Buxoro', 'Balx', 'Xiva'], "Abu Nasr Forobiy tug‘ilgan Forob (O‘tror) shahri xaritada qaysi raqamda?",
       "Forob (O‘tror).")

# 53-54. Beruniy
t = Topic('y7u53-54', 7153); TOPICS['y7u53-54'] = t
t.B("Abu Rayhon Beruniy qaysi yillarda yashagan?", "973–1048-yillarda", "980–1037-yillarda", "873–950-yillarda", "1058–1111-yillarda", "973–1048.")
t.B("Beruniy qayerda tug‘ilgan?", "qadimgi Kot (Kat) shahrida", "G‘aznada", "Gurganchda", "Xivada", "Kot (Kat) shahri tashqarisida.")
t.B("«Beruniy» taxallusi qanday ma’noni anglatadi?", "«tashqarilik»", "«dono»", "«xorazmlik»", "«munajjim»", "«Tashqarilik» – shahar tashqarisida tug‘ilgani uchun.")
t.B("Beruniy nechtadan ortiq asar yaratgan?", "150", "160", "400", "20", "150 dan ortiq.")
t.B("Beruniy tuzgan yulduzlar jadvalida nechta yulduz koordinatalari qayd etilgan?", "1029 ta", "1000 ta", "7275 ta", "4440 ta", "1029 ta.")
t.B("Beruniyning ilk ustozi kim?", "Abu Nasr ibn Iroq", "Abu Sahl Iso al-Masihiy", "Ibn Sino", "Forobiy", "Abu Nasr ibn Iroq.")
t.B("Abu Nasr ibn Iroq Beruniyga nechta asarini bag‘ishlagan?", "12 ta", "5 ta", "20 ta", "150 ta", "12 ta.")
t.B("Beruniy ikkinchi ustozi Abu Sahl al-Masihiy bilan qayerda tanishgan?", "Jurjonda", "Rayda", "G‘aznada", "Buxoroda", "Jurjonda.")
t.B("XI asrni «Beruniy asri» deb ta’riflagan olim kim?", "Jorj Sarton", "Endryu Marr", "Hamid Rizo", "Regiomontan", "Amerikalik tarixchi Jorj Sarton.")
t.B("Beruniy «Qadimgi xalqlardan qolgan yodgorliklar» asarini qachon tugallagan?", "1000-yilda", "1017-yilda", "1030-yilda", "1048-yilda", "1000-yilda.")
t.B("Beruniy «Saydana» asarida mingdan ortiq dorivor moddalar nomini nechta tilda yozgan?", "30", "10", "70", "5", "30 tilda.")
t.B("Beruniy Mas’ud G‘aznaviyga bag‘ishlab qaysi asarni yaratgan?", "«Qonuni Mas’udiy»", "«Hindiston»", "«Mineralogiya»", "«Geodeziya»", "«Qonuni Mas’udiy».")
t.B("Mas’ud G‘aznaviy qaysi yillarda hukmronlik qilgan?", "1030–1041-yillarda", "998–1030-yillarda", "977–997-yillarda", "1041–1048-yillarda", "1030–1041.")
t.B("Beruniy birinchi astronomik tajribalarini necha yoshida boshlagan?", "16 yoshida", "10 yoshida", "22 yoshida", "30 yoshida", "16 yoshida, Kat shahrida.")
t.B("Beruniy necha yoshida ona shahrini tark etgan?", "22 yoshida", "16 yoshida", "30 yoshida", "44 yoshida", "22 yoshida.")
t.NAT("Beruniy Mahmud G‘aznaviyning Hindistonga yurishlarida munajjim sifatida qatnashdi.", "to‘plangan ma’lumotlar asosida mashhur «Hindiston» asarini yozdi", "u Hindistonda qolib ketdi", "u yurishlardan keyin ilmni tashladi", "u Mahmudga qarshi isyon ko‘tardi", "«Hindiston» asari.")
t.NAT("Xorazmda siyosiy ziddiyat va notinchlik kuchaydi.", "Beruniy 22 yoshida ona shahrini tark etib, Jurjon va Rayda faqirlikda yashadi", "Beruniy Xorazmshoh bo‘ldi", "Beruniy G‘aznaga sulton bo‘lib ketdi", "Beruniy Bag‘dodda vazir bo‘ldi", "Jurjon va Ray.")
t.NAT("Beruniy Yerning Quyosh atrofida aylanishi haqidagi fikrni ilgari surdi va g‘arbda katta quruqlik borligini taxmin qildi.", "bu fikr XV–XVI asrlarda Amerika ochilishi bilan tasdiqlandi", "bu fikr inkor etildi", "Beruniy bu fikrdan voz kechdi", "Amerika XI asrda ochildi", "XV–XVI asrlarda tasdiqlandi.")
t.NAT("1017-yilda Mahmud G‘aznaviy Xorazmni zabt etdi.", "Beruniy boshqa olimlar qatori G‘aznaga olib ketildi", "Beruniy Ibn Sino bilan qochib ketdi", "Beruniy Xorazmshoh etib tayinlandi", "Beruniy Bag‘dodga ketdi", "G‘aznaga olib ketildi.")
t.TF("Beruniy Yerning dumaloq shaklda ekanini asoslab bergan.", True, "To‘g‘ri.")
t.TF("Beruniy Mas’ud G‘aznaviy davrida G‘aznani tark etgan.", False, "Noto‘g‘ri: uning ilmiy faoliyati Mas’ud davrida yanada yuksaldi, u G‘aznada vafot etgan.")
t.TF4([("Akademik H. Abdullayev Beruniyni geologiya va mineralogiya asoschisi deb atagan.", True), ("«Kitob al-tafhim» Beruniyning astronomiya va geografiyaga oid asari.", True),
       ("2009-yilda Venadagi BMT bo‘limiga Beruniy aks etgan pavilyon taqdim etilgan.", True), ("Beruniy «Tib qonunlari» asarining muallifi.", False)],
      "4-noto‘g‘ri: «Tib qonunlari» – Ibn Sino asari.")
t.MUL([("Beruniy «Mineralogiya» asarida minerallarning narx-navosi haqida yozgan.", True),
       ("Hindistonlik olim Hamid Rizo Beruniyning «Hindiston» asariga yuksak baho bergan.", True),
       ("Mahmud G‘aznaviy Beruniyga boshidanoq yaxshi munosabatda bo‘lgan.", False)],
      "III noto‘g‘ri: dastlab Ma’munning sadoqatli odami sifatida unga yaxshi munosabatda bo‘lmagan.")
t.CHR("Beruniy hayotidagi voqealarni tartib bilan joylashtiring.", ["Kat shahrida tug‘ildi", "«Qadimgi xalqlardan qolgan yodgorliklar»ni tugalladi", "G‘aznaga olib ketildi", "G‘aznada vafot etdi"],
      "973 → 1000 → 1017 → 1048.")
t.MATCH("Beruniy asarlarini mazmuni bilan moslashtiring.", ["«Hindiston»", "«Saydana»", "«Mineralogiya»", "«Qonuni Mas’udiy»"],
        ["hind madaniyati va fani", "dorivor moddalar, 30 tilda nomlar", "minerallar, ma’danlar va ularning narxi", "Mas’ud G‘aznaviyga bag‘ishlangan asar", "algebra asoslari"], 'abcd',
        "Hindiston – hind madaniyati; Saydana – dorilar; Mineralogiya – minerallar; Qonuni Mas’udiy – Mas’udga.")
t.VENN("Abu Nasr ibn Iroq", "Abu Sahl al-Masihiy",
       [("Beruniyning ilk ustozi", 1), ("Beruniyga 12 ta asarini bag‘ishlagan", 1),
        ("Beruniy u bilan Jurjonda tanishgan", 2), ("Ibn Sino bilan Xorazmdan chiqib ketgan", 2),
        ("Beruniyning ustozi", 3)],
       "Ikkalasi Beruniyning ustozlari.")
t.MAPN('beruniy', ['Kat', 'G‘azna', 'Jurjon', 'Ray'], "Abu Rayhon Beruniy tug‘ilgan qadimgi Kot (Kat) shahri xaritada qaysi raqamda?",
       "Kat (Kot).")

# 55-56. Ibn Sino
t = Topic('y7u55-56', 7155); TOPICS['y7u55-56'] = t
t.B("Abu Ali ibn Sino qaysi yillarda yashagan?", "980–1037-yillarda", "973–1048-yillarda", "873–950-yillarda", "1058–1111-yillarda", "980–1037.")
t.B("Ibn Sino qayerda tug‘ilgan?", "Afshona qishlog‘ida", "Buxoro shahrida", "Hamadonda", "Gurganchda", "Afshona qishlog‘ida.")
t.B("Ibn Sino qayerda vafot etgan?", "Hamadon shahrida", "Buxoroda", "G‘aznada", "Bag‘dodda", "Hamadonda (Eron).")
t.B("Ibn Sino G‘arbda qanday nom bilan mashhur?", "Avitsenna", "Alfraganus", "Algoritmi", "Alfarabius", "Avitsenna.")
t.B("Ibn Sino Sharqda qanday unvon bilan atalgan?", "«Shayx ar-rais»", "«Ikkinchi muallim»", "«Hujjatul islom»", "«Jorulloh»", "«Shayx ar-rais» – donishmandlar sardori.")
t.B("«Al-qonun fit-tib» asari qachon lotinchaga tarjima qilingan?", "XII asrdayoq", "XV asrda", "XVII asrda", "X asrda", "XII asrda.")
t.B("«Tib qonunlari» Yevropa tabobatida qachongacha asosiy qo‘llanma bo‘lgan?", "XVII asrgacha", "XII asrgacha", "XX asrgacha", "XIV asrgacha", "XVII asrgacha.")
t.B("«Tib qonunlari» lotincha tarjimasi to‘liq holda necha marta nashr qilingan?", "40 marta", "10 marta", "100 marta", "2 marta", "40 marta.")
t.B("Ibn Sino necha yoshida Qur’oni Karimni to‘liq yod olgan?", "10 yoshida", "13 yoshida", "16 yoshida", "7 yoshida", "10 yoshida.")
t.B("Ibn Sino necha yoshidayoq mashhur tabib bo‘lib tanildi?", "16–17 yoshida", "10 yoshida", "25 yoshida", "30 yoshida", "16–17 yoshida.")
t.B("Ibn Sino merosini o‘rganuvchi ilmiy yo‘nalish qanday ataladi?", "sinoshunoslik", "beruniyshunoslik", "sharqshunoslik", "tibbiyotshunoslik", "Sinoshunoslik.")
t.B("Ibn Sino sharafiga tropik daraxtni «Avitsenniya» deb atagan olim kim?", "Karl Linney", "Jorj Sarton", "Regiomontan", "Dante", "Shved botanigi Karl Linney.")
t.B("Ibn Sinoga haykal qo‘yilgan Belgiya shahri qaysi?", "Kortreyk", "Bryussel", "Antverpen", "Gent", "Kortreyk (2000).")
t.B("O‘zbekistonda Ibn Sino xalqaro jamg‘armasi qachon tuzildi?", "1999-yilda", "2000-yilda", "1991-yilda", "2009-yilda", "1999-yilda.")
t.NAT("Ibn Sino yuqumli kasalliklar bilan og‘rigan bemorlarni boshqalardan ajratib saqlashni ta’kidladi.", "u tibbiyot tarixida birinchi bo‘lib vaboni boshqa ofatlardan farqlagan", "u kasallarni birga saqlashni tavsiya qilgan", "u yuqumli kasalliklarni inkor etgan", "u faqat jarrohlik bilan shug‘ullangan", "Vaboni farqlagan.")
t.NAT("«Tib qonunlari» XII asrda lotinchaga tarjima qilindi.", "Ibn Sino G‘arbda «Avitsenna» nomi bilan mashhur bo‘ldi", "asar Yevropada taqiqlandi", "asar unutildi", "Ibn Sino faqat shoir sifatida tanildi", "Avitsenna.")
t.NAT("Ibn Sino Forobiy kitoblari orqali ilm oldi.", "u Forobiyga shogird sanaladi", "u Forobiyga raqib bo‘ldi", "u Forobiyni tanqid qildi", "u Forobiy bilan birga ishlagan", "Forobiy shogirdi.")
t.NAT("Ibn Sino bemorlarni davolashda uch narsaga ahamiyat berish kerakligini aytdi.", "bular parhez, dorilar bilan davolash va tibbiy tadbirlar edi", "faqat duo o‘qish kerak edi", "faqat jarrohlik kerak edi", "bemorni davolamaslik kerak edi", "Parhez, dori, tadbirlar.")
t.TF("Ibn Sino kasallikni davolashda gigiyena, uyqu va jismoniy mashqlar ahamiyatini uqtirgan.", True, "To‘g‘ri.")
t.TF("«Shayx ar-rais» nomi faqat Ibn Sinoning tibbiy merosiga ishoradir.", False, "Noto‘g‘ri: bu nom eng avvalo uning buyuk faylasufligiga ishoradir.")
t.TF4([("Afshonada Ibn Sino muzeyi ochilgan.", True), ("Ibn Sino «Hakim al-vazir» deb ham atalgan.", True),
       ("Ibn Sino 13 yoshidan mantiq, fiqh, falsafa bilan shug‘ullangan.", True), ("Ibn Sino Mahmud G‘aznaviy saroyida bosh tabib bo‘lgan.", False)],
      "4-noto‘g‘ri: Ibn Sino Mahmud saroyida xizmat qilishni istamay Xorazmdan chiqib ketgan.")
t.MUL([("Sharqda hakimlar Forobiy va Ibn Sino deb tilga olinadi.", True),
       ("Ibn Sino o‘z davridagi fanlarning qariyb barchasiga oid asarlar yozgan.", True),
       ("Ibn Sino merosini o‘rganish faqat XX asrda boshlangan.", False)],
      "III noto‘g‘ri: bu ishlar XIII asrga kelib jadal tus olgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Ibn Sino tug‘ildi", "Ibn Sino vafot etdi", "«Tib qonunlari» lotinchaga tarjima qilindi", "Ibn Sino xalqaro jamg‘armasi tuzildi", "Kortreykda haykal o‘rnatildi"],
      "980 → 1037 → XII asr → 1999 → 2000.")
t.MATCH("Ibn Sino unvonlarini ma’nolari bilan moslashtiring.", ["«Shayx ar-rais»", "«Sharaf al-mulk»", "«Hakim al-vazir»", "Avitsenna"],
        ["donishmandlar sardori", "mamlakatning sharafi", "vazirlar donishmandi", "G‘arbdagi nomi", "Ikkinchi muallim"], 'abcd',
        "Shayx ar-rais – sardor; Sharaf al-mulk – sharaf; Hakim al-vazir – donishmand vazir; Avitsenna – G‘arbdagi nom.")
t.VENN("Beruniy", "Ibn Sino",
       [("Kat shahrida tug‘ilgan", 1), ("G‘aznada vafot etgan", 1),
        ("Afshonada tug‘ilgan", 2), ("Hamadonda vafot etgan", 2),
        ("Ma’mun akademiyasida faoliyat yuritgan", 3)],
       "Ikkalasi Ma’mun akademiyasida faoliyat yuritgan.")
t.MAPN('beruniy', ['Hamadon', 'Afshona', 'Ko‘hna Urganch', 'G‘azna'], "Abu Ali ibn Sino 1037-yilda vafot etgan shahar xaritada qaysi raqamda?",
       "Hamadon.")
