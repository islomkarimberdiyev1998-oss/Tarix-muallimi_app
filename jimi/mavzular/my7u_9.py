from qlib import Topic, PLACES, REG
TOPICS = {}

# 38. Etnik jarayonlar
t = Topic('y7u38', 7138); TOPICS['y7u38'] = t
t.B("O‘zbeklar alohida etnik birlik sifatida qaysi hududlarda shakllangan?", "Movarounnahr, Xorazm, Yettisuv, qisman Sharqiy Turkistonning g‘arbi", "faqat Xorazmda", "Volga va Ural bo‘ylarida", "Oltoy va Janubiy Sibirda", "Movarounnahr, Xorazm, Yettisuv va Sharqiy Turkistonning g‘arbi.")
t.B("O‘zbek xalqi etnogenezida ishtirok etgan etnoslar asosan qaysi tillarda so‘zlashgan?", "turkiy va sharqiy eroniy", "arab va fors", "mo‘g‘ul va xitoy", "yunon va lotin", "Turkiy va sharqiy eroniy tillarda.")
t.B("Qang‘ davlati davridagi uyg‘unlashgan madaniyat arxeologiyada qanday nomlangan?", "«Qovunchi madaniyati»", "«Afrosiyob madaniyati»", "«Tuproqqal’a madaniyati»", "«Kushon madaniyati»", "«Qovunchi madaniyati».")
t.B("O‘lkamiz qaysi asrdan «Turkiston» nomi bilan atala boshlagan?", "VII asrdan", "V asrdan", "IX asrdan", "XI asrdan", "VII asrdan.")
t.B("«Etnos» so‘zi yunonchada nimani anglatadi?", "xalq", "til", "yer", "davlat", "«Xalq».")
t.B("Qaysi asrda Movarounnahrda yaxlit turkiy etnik qatlam va turkiy til muhiti vujudga kela boshladi?", "IX asrda", "VII asrda", "XI asrda", "V asrda", "IX asrda.")
t.B("O‘zbek xalqining shakllanishida yakuniy bosqich qaysi sulola davriga to‘g‘ri keladi?", "qoraxoniylar", "somoniylar", "eftaliylar", "saljuqiylar", "Qoraxoniylar davri.")
t.B("Quyidagilardan qaysi biri o‘zbek etnogenezida ishtirok etgan yarim chorvador etnos?", "qang‘lar", "baqtriylar", "sug‘diylar", "xorazmiylar", "Qang‘lar.")
t.B("Ko‘chmanchi etnik guruhlardan qaysi biri o‘zbek etnogenezida qatnashgan?", "sak-massagetlar", "arablar", "yunonlar", "forslar", "Sak-massagetlar.")
t.NAT("Amudaryo va Sirdaryo oralig‘idagi qabila va elatlar etnik jihatdan aralashdi.", "o‘troq hayotga moslashgan turkiy hududiy maydon va o‘zbeklarga xos antropologik qiyofa shakllandi", "aholi ko‘chmanchilikka qaytdi", "barcha xalqlar arablashdi", "mahalliy tillar yo‘qoldi", "Antropologik qiyofa shakllandi.")
t.NAT("VIII asrdan arab va boshqa xalqlar O‘rta Osiyoga kirib keldi.", "bu mintaqadagi etnik jarayonlarga katta ta’sir etmadi", "aholi butunlay arablashdi", "turkiy til yo‘qoldi", "o‘zbek xalqi shakllanishi to‘xtadi", "Katta ta’sir etmadi.")
t.NAT("Qoraxoniylar davrida siyosiy hokimiyat turkiy sulolalarga o‘tdi.", "bu o‘zbek xalqi shakllanishining yakuniy bosqichi bo‘ldi", "turkiy til taqiqlandi", "Movarounnahr arablarga o‘tdi", "aholi Xitoyga ko‘chdi", "Yakuniy bosqich.")
t.NAT("IX asrda Movarounnahrda yaxlit turkiy etnik qatlam vujudga keldi.", "sug‘diylar va boshqa mahalliy etnoslarda turkiylashish jadallashdi", "sug‘d tili hukmron bo‘ldi", "turkiylar mintaqani tark etdi", "arab tili ona tiliga aylandi", "Turkiylashish jadallashdi.")
t.TF("Qang‘ davlati davrida turkiyzabon etnoslar ustuvorlik qilgan.", True, "To‘g‘ri.")
t.TF("O‘zbeklar azaldan faqat ko‘chmanchi chorvachilik bilan shug‘ullangan.", False, "Noto‘g‘ri: qadimdan o‘troq yashab, sug‘orma dehqonchilik va hunarmandchilik bilan shug‘ullangan.")
t.TF4([("Kushonlar, xioniylar, kidariylar va eftallar ham o‘zbek etnogenezida qatnashgan.", True), ("Shoshliklar va farg‘onaliklar o‘zbek etnogenezida ishtirok etgan.", True),
       ("Volga va Ural bo‘ylaridan kelgan guruhlar ham bu jarayonda ishtirok etgan.", True), ("O‘zbek xalqi faqat arablar kelganidan keyin shakllana boshlagan.", False)],
      "4-noto‘g‘ri: o‘zbek xalqi shakllanishi qadimdan boshlangan, arablar kelishi katta ta’sir etmagan.")
t.MUL([("Fanda «etnos» va «etnik birlik» iboralari qo‘llaniladi.", True),
       ("Vodiy va vohalar aholisida hozirgi o‘zbek va voha tojiklariga xos qiyofa shakllangan.", True),
       ("Baqtriylar o‘zbek etnogenezida ishtirok etmagan.", False)],
      "III noto‘g‘ri: baqtriylar ham o‘zbek etnogenezida ishtirok etgan.")
t.CHR("Jarayonlarni xronologik tartibda joylashtiring.", ["Qang‘ davlati davridagi «Qovunchi madaniyati»", "o‘lkaning «Turkiston» deb atala boshlashi (VII asr)", "yaxlit turkiy etnik qatlamning vujudga kelishi (IX asr)", "qoraxoniylar davri – yakuniy bosqich"],
      "Qang‘ → VII asr → IX asr → qoraxoniylar.")
t.MATCH("Etnik guruhlarni turmush tarzi bilan moslashtiring.", ["sug‘diylar", "qang‘lar", "sak-massagetlar", "turkiy qabilalar"],
        ["o‘troq dehqonlar", "yarim chorvadorlar", "ko‘chmanchilar", "Janubiy Sibir, Oltoy, Yettisuvdan kelgan guruhlar", "dengizchilar"], 'abcd',
        "Sug‘diylar – o‘troq; qang‘lar – yarim chorvador; sak-massagetlar – ko‘chmanchi; turkiylar – kelgan guruhlar.")
t.VENN("O‘troq etnoslar", "Ko‘chmanchi va yarim ko‘chmanchi etnoslar",
       [("sug‘diylar, baqtriylar, xorazmiylar", 1), ("sug‘orma dehqonchilik", 1),
        ("sak-massagetlar, qang‘lar", 2), ("chorvachilik", 2),
        ("o‘zbek xalqi etnogenezida ishtirok etgan", 3)],
       "Ikkala guruh ham o‘zbek etnogenezida ishtirok etgan.")
t.MAPN('ca', ['Xorazm', 'Samarqand', 'Suyob', 'Qashqar'], "O‘zbek xalqi etnogenezida qatnashgan xorazmiylar yashagan Amudaryo quyi oqimidagi voha xaritada qaysi raqamda?",
       "Xorazm.")

# 39-40. Islom dinining yoyilishi
t = Topic('y7u39-40', 7139); TOPICS['y7u39-40'] = t
t.B("Hanafiylik mazhabi asoschisi kim?", "Abu Hanifa (Nu’mon ibn Sobit)", "Molik ibn Anas", "Muhammad ibn Idris Shofe’iy", "Ahmad ibn Hanbal", "Abu Hanifa – Imomi A’zam.")
t.B("Abu Hanifa qaysi yillarda yashagan?", "699–767-yillarda", "767–804-yillarda", "780–855-yillarda", "870–944-yillarda", "699–767.")
t.B("Abu Hanifa qanday unvon bilan hurmat qilinadi?", "«Imomi A’zam»", "«Hujjatul islom»", "«Shayx ul-islom»", "«Imom ul-muhaddisin»", "«Imomi A’zam» – Ulug‘ imom.")
t.B("Molikiylik mazhabi asoschisi kim?", "Molik ibn Anas", "Abu Hanifa", "Shofe’iy", "Ahmad ibn Hanbal", "Abu Abdulloh Molik ibn Anas.")
t.B("Shofe’iylik mazhabi asoschisi qaysi yillarda yashagan?", "767–804-yillarda", "699–767-yillarda", "780–855-yillarda", "873–936-yillarda", "767–804.")
t.B("Hanbaliylik mazhabi asoschisi qaysi shaharda yashagan?", "Bag‘dodda", "Madinada", "Kufada", "Damashqda", "Bag‘dodda.")
t.B("Bugungi kunda Markaziy Osiyo musulmonlarining aksariyati qaysi mazhabga ergashadi?", "hanafiylik", "molikiylik", "shofe’iylik", "hanbaliylik", "Hanafiylik.")
t.B("Moturidiya ta’limotiga kim asos solgan?", "Abu Mansur Moturidiy", "Abul Hasan Ash’ariy", "Abul Mu’in Nasafiy", "Imom Buxoriy", "Abu Mansur Moturidiy (870–944).")
t.B("Ash’ariya ta’limoti asoschisi kim?", "Abul Hasan Ash’ariy", "Abu Mansur Moturidiy", "Abu Hanifa", "G‘azzoliy", "Abul Hasan Ash’ariy (873–936).")
t.B("Buxoro qanday nom bilan shuhrat topgan?", "«Qubbatul islom»", "«Madina at-tujjor»", "«Hujjatul islom»", "«Imomi A’zam»", "«Qubbatul islom» – Islom dinining gumbazi.")
t.B("«Tariqat» so‘zi qanday ma’noni anglatadi?", "«yo‘l»", "«ilm»", "«ibodat»", "«masjid»", "«Yo‘l».")
t.B("Ona yurtimizda yuzaga kelgan eng yirik tariqatlardan biri qaysi?", "Naqshbandiya", "Qodiriya", "Mavlaviya", "Shoziliya", "Yassaviya, Kubraviya va Naqshbandiya.")
t.B("Qonunshunoslar uchun qurilgan ixtisoslashgan madrasa qanday nomlangan?", "«Faqihlar madrasasi»", "«Nizomiya»", "«Farjak»", "«Kalom maktabi»", "«Faqihlar madrasasi».")
t.B("2017-yildan Imom Moturidiy majmuasida qanday maktab tashkil etildi?", "«Kalom ilmi maktabi»", "«Aqoid maktabi»", "«Hadis ilmi maktabi»", "«Fiqh maktabi»", "«Kalom ilmi maktabi».")
t.B("Hadislarni yig‘ishda xizmati katta bo‘lgan vatandoshimiz kim?", "Imom Termiziy", "Abu Hanifa", "Molik ibn Anas", "Ash’ariy", "Imom Buxoriy, Termiziy, Hakim Termiziy, Dorimiy.")
t.NAT("Abu Hanifaning arab bo‘lmagan musulmonlarning teng huquqliligi haqidagi g‘oyasi Turonda joriy etildi.", "mintaqada islomning keng tarqalishi uchun imkon yaratildi", "islom tarqalishi to‘xtadi", "mahalliy aholi kamsitildi", "arab tili taqiqlandi", "Islomning keng tarqalishi.")
t.NAT("VIII–IX asrlarda Qur’on va hadislarni noto‘g‘ri tushungan toifalar paydo bo‘ldi.", "sunniylik olimlari raddiyalar berdi va Moturidiy moturidiya ta’limotiga asos soldi", "barcha mazhablar bekor qilindi", "islom tarqalishi to‘xtadi", "barcha olimlar Bag‘dodga ko‘chdi", "Moturidiya ta’limoti.")
t.NAT("Buxoroda madrasa va maktablar ko‘p edi.", "bu yerda ilohiyot fani bo‘yicha yirik olimlar yetishib chiqdi", "Buxoro tashlab ketildi", "ilm-fan to‘xtadi", "Buxoro savdo markaziga aylanib, madrasalar yopildi", "Yirik olimlar.")
t.NAT("Moturidiy aql-idrokni ulug‘lab, inson o‘z xatti-harakatlarini tanlashda ixtiyorli deb hisobladi.", "u hanafiylik ta’limotining Turon an’analari bilan chambarchas bog‘liqligini ko‘rsatdi", "u hanafiylikni rad etdi", "u tariqatlarni taqiqladi", "u Ash’ariyga shogird bo‘ldi", "Hanafiylik va mahalliy an’analar.")
t.TF("Sunniylikdagi to‘rtala mazhab bir-biri bilan teng hisoblanadi.", True, "To‘g‘ri.")
t.TF("Shofe’iylar hanafiy va molikiylardagi istehsonni qabul qiladi.", False, "Noto‘g‘ri: ular istehsonni rad qiladi.")
t.TF4([("Molikiylik Marokash, Jazoir, Tunisda asosiy mazhab hisoblanadi.", True), ("Hanbaliylik asosan Saudiya Arabistoni, Yaman, Qatarda tarqalgan.", True),
       ("Moturidiylik ko‘plab mamlakatlarda mustaqil fan sifatida o‘qitiladi.", True), ("«Hizbut tahrir» fiqhiy mazhablardan biri hisoblanadi.", False)],
      "4-noto‘g‘ri: uni fiqhiy mazhablarga tenglashtirib bo‘lmaydi, u noqonuniy diniy-siyosiy harakat.")
t.MUL([("Abul Mu’in Nasafiy ziyoratgohida «Aqoid maktabi» tashkil etildi.", True),
       ("Tasavvufning mohiyati nafsni poklash va ma’naviy kamolotga erishishdir.", True),
       ("Ash’ariya ta’limoti asosan Xorazmda vujudga kelgan.", False)],
      "III noto‘g‘ri: Ash’ariya asosan Iroqda, keyin saljuqiylar davrida Xurosonda rivojlangan.")
t.CHR("Mazhab va ta’limot asoschilarini tug‘ilgan yillari bo‘yicha joylashtiring.", ["Abu Hanifa", "Molik ibn Anas", "Shofe’iy", "Ahmad ibn Hanbal", "Abu Mansur Moturidiy"],
      "699 → 711 → 767 → 780 → 870.")
t.MATCH("Mazhablarni ular keng tarqalgan mamlakatlar bilan moslashtiring.", ["hanafiylik", "molikiylik", "shofe’iylik", "hanbaliylik"],
        ["Markaziy Osiyo, Turkiya, Pokiston", "Marokash, Jazoir, Tunis", "Indoneziya, Malayziya, Misr", "Saudiya Arabistoni, Yaman, Qatar", "Yaponiya, Koreya"], 'abcd',
        "Hanafiylik – Markaziy Osiyo; molikiylik – Marokash; shofe’iylik – Indoneziya; hanbaliylik – Saudiya.")
t.VENN("Moturidiya", "Ash’ariya",
       [("asoschisi Abu Mansur Moturidiy", 1), ("hanafiylik va Turon an’analari bog‘liqligini ko‘rsatgan", 1),
        ("asoschisi Abul Hasan Ash’ariy", 2), ("asosan Iroqda rivojlangan", 2),
        ("sunniylik aqidasiga muvofiq, adashgan oqimlarga qarshi", 3)],
       "Ikkalasi sunniylik aqidasiga muvofiq ta’limotlar.")
t.MAPN('ca', ['Buxoro', 'Termiz', 'Xorazm', 'Toshkent'], "«Qubbatul islom» – «Islom dinining gumbazi» nomi bilan shuhrat topgan shahar xaritada qaysi raqamda?",
       "Buxoro.")

# 41-42. Ta'lim
t = Topic('y7u41-42', 7141); TOPICS['y7u41-42'] = t
t.B("«Hujjatul islom» nomi bilan mashhur olim kim?", "Abu Homid G‘azzoliy", "Abu Hanifa", "Imom Buxoriy", "Moturidiy", "Abu Homid G‘azzoliy (1058–1111).")
t.B("G‘azzoliyning ta’lim odobi haqidagi fikrlari qaysi asarida bayon qilingan?", "«Ihyou ulumid-din»", "«Siyosatnoma»", "«Qobusnoma»", "«Qutadg‘u bilig»", "«Ihyou ulumid-din», «Ilm kitobi».")
t.B("«Qadimiy Xorazm sivilizatsiyasini izlab» asari muallifi kim?", "S. P. Tolstov", "A. Sagdullayev", "Istaxriy", "Kaykovus", "S. P. Tolstov.")
t.B("Tolstov ma’lumotiga ko‘ra Xorazm ibodatxonalari xonalaridan nechta hujjat topilgan?", "140 ta", "138 ta", "400 ta", "17 ta", "140 ta hujjat va 138 ta haykalcha.")
t.B("Sagdullayevga ko‘ra sug‘d yozuvi qaysi yozuvlar paydo bo‘lishiga asos bo‘lgan?", "qadimgi uyg‘ur, mo‘g‘ul va manjur", "arab va fors", "yunon va lotin", "xitoy va koreys", "Qadimgi uyg‘ur, mo‘g‘ul va manjur yozuvlari.")
t.B("Buxorodagi eng mashhur ilk madrasa qaysi?", "Farjak madrasasi", "Nizomiya", "Faqihlar madrasasi", "Ulug‘bek madrasasi", "Farjak madrasasi.")
t.B("Farjak madrasasi qachon yonib ketgan?", "937-yilda", "1066-yilda", "751-yilda", "892-yilda", "937-yilda.")
t.B("X asrda Samarqandda nechta madrasa tashkil etilgan?", "17 ta", "400 ta", "700 ta", "4440 ta", "17 ta.")
t.B("«Madrasa» nomi qat’iylashguncha yuqori bosqich ta’lim dargohlari qanday atalgan?", "«majlis»", "«vihara»", "«xonaqoh»", "«rabod»", "«Majlis».")
t.B("Mug‘ tog‘idan topilgan VIII asr hujjati kim tomonidan yozilgan?", "Divashtichning quli", "Divashtichning o‘zi", "Qutayba ibn Muslim", "sug‘d ixshidi", "Divashtichning quli.")
t.B("Istaxriyning qaysi asarida «Bag‘dodda xorazmlik shogirdi bo‘lmagan olim yo‘q» deyilgan?", "«Kitob masolik va-l-mamolik»", "«Buxoro tarixi»", "«Qobusnoma»", "«Siyosatnoma»", "«Kitob masolik va-l-mamolik».")
t.B("Turk xoqoni Istami Vizantiya imperatoriga yuborgan noma qaysi tilda bitilgan?", "sug‘d tilida", "turk tilida", "yunon tilida", "fors tilida", "Sug‘d tilida.")
t.B("Qutayba ibn Muslim davrida madrasa talabalariga qaysi qishloq yerlari vaqf qilingan?", "Afshona", "Romitan", "Zandana", "Vador", "Afshona qishlog‘i.")
t.B("Boshlang‘ich ta’limda necha yoshdagi bolalar o‘qitilgan?", "6 yoshdan 12 yoshgacha", "3 yoshdan 6 yoshgacha", "12 yoshdan 18 yoshgacha", "10 yoshdan 15 yoshgacha", "6–12 yosh.")
t.B("IX asr boshlarida Balxda nechta madrasa bo‘lgan?", "400 ta", "17 ta", "700 ta", "900 ta", "400 ta madrasa va 900 ta maktab.")
t.B("Xorazmshoh Anushtegin davrida jami nechta madrasa bo‘lgan?", "4440 ta", "700 ta", "400 ta", "17 ta", "4440 ta (Gurganchda 700 ta).")
t.B("«Qobusnoma» asari muallifi kim?", "Kaykovus", "G‘azzoliy", "Nizomulmulk", "Istaxriy", "Kaykovus.")
t.NAT("Mintaqada islom mafkurasi o‘rnatildi.", "mahalliy ta’lim tizimida «madrasa» deb atalgan oliy ta’lim muassasalari paydo bo‘ldi", "barcha maktablar yopildi", "ta’lim faqat ibodatxonalarda qoldi", "sug‘d maktablari kengaydi", "Madrasalar paydo bo‘ldi.")
t.NAT("Mug‘ tog‘idagi hujjatni Divashtichning quli yozgan.", "Turonda qullarning ham savodli bo‘lishiga e’tibor qaratilgani ma’lum bo‘ladi", "faqat hukmdorlar savodli bo‘lgan", "hujjat arab tilida yozilgan", "qullar o‘qishdan mahrum bo‘lgan", "Qullar ham savodli.")
t.NAT("G‘azzoliy ilm faqat ezgulikka xizmat qilishi kerak deb hisoblagan.", "u ilmni faqat qalbi ezgulikka to‘la insonlarga o‘rgatish lozimligini ta’kidlagan", "u ilmni hamma uchun taqiqlagan", "u faqat diniy ilmni tan olgan", "u ilmni sotishni taklif qilgan", "Ezgulikka xizmat.")
t.NAT("Madrasa huzurida boshlang‘ich maktablar bo‘lgan.", "bolalar avval maktabda, so‘ng 12–14 yoshdan madrasada o‘qigan", "madrasaga 6 yoshdan qabul qilingan", "maktab va madrasa bir xil edi", "madrasada faqat kattalar o‘qigan", "Maktab, keyin madrasa.")
t.TF("Nizomiya madrasalarida talabalarga stipendiya berilgan.", True, "To‘g‘ri.")
t.TF("Madrasalarda ta’lim yuqori to‘lov evaziga berilgan.", False, "Noto‘g‘ri: ta’lim aslida bepul bo‘lgan.")
t.TF4([("Eftaliylar davrida sug‘dcha, xorazmcha, buxorocha, karoshti yozuvlari bo‘lgan.", True), ("Mug‘ tog‘i hujjati ipak tolalari aralash «Xitoy» qog‘oziga bitilgan.", True),
       ("Madrasalarning ta’minoti pul va g‘alla bilan amalga oshirilgan.", True), ("G‘azzoliyga ko‘ra ilmning avvali uni boshqalarga o‘rgatishdir.", False)],
      "4-noto‘g‘ri: G‘azzoliyga ko‘ra ilmning avvali sukut qilish, keyin tinglash.")
t.MUL([("Qutayba davrida Buxoro hisori ichida jome masjidi va madrasa qurilgan.", True),
       ("Ilk oliy o‘quv yurti VIII–IX asrlarda Buxoroda paydo bo‘lgan.", True),
       ("Islomgacha Turonda ta’lim tizimi bo‘lmagan.", False)],
      "III noto‘g‘ri: islomga qadar ham ko‘p asrlik ta’lim tizimi mavjud edi.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Mug‘ tog‘i hujjatining yozilishi (VIII asr)", "Balxda 400 madrasa (IX asr boshi)", "Istaxriy asarining yozilishi", "Farjak madrasasining yonishi"],
      "VIII asr → IX asr boshi → 930–933 → 937.")
t.MATCH("Olimlarni asarlari bilan moslashtiring.", ["G‘azzoliy", "Istaxriy", "Kaykovus", "S. P. Tolstov"],
        ["«Ihyou ulumid-din»", "«Kitob masolik va-l-mamolik»", "«Qobusnoma»", "«Qadimiy Xorazm sivilizatsiyasini izlab»", "«Siyosatnoma»"], 'abcd',
        "G‘azzoliy – Ihyo; Istaxriy – Masolik; Kaykovus – Qobusnoma; Tolstov – Qadimiy Xorazm.")
t.VENN("Boshlang‘ich maktab", "Madrasa",
       [("6 yoshdan 12 yoshgacha bolalar", 1), ("madrasa huzurida joylashgan", 1),
        ("12–14 yoshdan ta’lim", 2), ("oliy ta’lim muassasasi", 2),
        ("ta’lim aslida bepul bo‘lgan", 3)],
       "Ikkalasida ta’lim bepul bo‘lgan.")
t.MAPN('ca', ['Balx', 'Buxoro', 'Ko‘hna Urganch', 'Samarqand'], "IX asr boshlarida 400 ta madrasa va 900 ta maktab bo‘lgan shahar xaritada qaysi raqamda?",
       "Balx.")
