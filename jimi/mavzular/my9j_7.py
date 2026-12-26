from qlib import Topic, PLACES, REG
TOPICS = {}

# 25-mavzu. AQSH 1800–1870-yillarda
t = Topic('y9j25', 9125); TOPICS['y9j25'] = t
t.B("AQSH Luizianani Fransiyadan qachon sotib oldi?", "1803-yilda", "1836-yilda", "1846-yilda", "1867-yilda", "1803-yil.")
t.B("Napoleon Luizianani necha dollarga sotgan?", "15 million", "7,2 million", "1 million", "40 million", "15 million dollarga.")
t.B("Texas qachon AQSH tarkibiga qo‘shib olingan?", "1836-yilda", "1803-yilda", "1846-yilda", "1867-yilda", "1836-yil.")
t.B("AQSH–Meksika urushi qaysi yillarda bo‘lgan?", "1846–1848-yillarda", "1861–1865-yillarda", "1818–1820-yillarda", "1803–1805-yillarda", "1846–1848.")
t.B("1850-yilda AQSH aholisi qanchaga yetdi?", "23,1 mln", "31 mln", "300 mln", "7,2 mln", "23,1 mln kishi.")
t.B("AQSH Alyaskani Rossiyadan necha dollarga sotib olgan?", "7,2 mln", "15 mln", "23,1 mln", "1,5 mln", "1867-yil, 7,2 mln dollar.")
t.B("1818-yilda Ohayo daryosigacha yetkazilgan, g‘arbga boradigan asosiy yo‘l qaysi?", "Kamberlend yo‘li", "Eri kanali", "transkontinental temir yo‘l", "Missisipi yo‘li", "Kamberlend yo‘li.")
t.B("1807-yilda Gudzon daryosida dunyodagi birinchi paroxodni namoyish qilgan muhandis kim?", "Robert Fulton", "Jon Fitch", "Morze", "Jorj Stefenson", "Robert Fulton.")
t.B("Buyuk ko‘llarni Nyu-York porti bilan bog‘lagan kanal qaysi?", "Eri kanali", "Suvaysh kanali", "Panama kanali", "Kamberlend kanali", "Eri kanali (1825, 580 km).")
t.B("1850-yilda AQSH temir yo‘llarining uzunligi qanchaga yetdi?", "14 ming km", "1500 km", "580 km", "40 ming km", "14 ming km.")
t.B("XIX asr 40-yillarida keng tarqalgan elektromagnit telegraf kimniki?", "Morze", "Fulton", "Fitch", "Garrison", "Morzening telegrafi.")
t.B("AQSH yalpi eksportining yarmidan ko‘pini nima tashkil qilgan?", "paxta xomashyosi", "g‘alla", "mashinalar", "temir", "Paxta xomashyosi.")
t.B("1831-yilda Bostonda chiqa boshlagan «Xaloskor» gazetasining noshiri kim?", "Uilyam Garrison", "Jon Braun", "Uolt Uitmen", "Avraam Linkoln", "Uilyam Garrison.")
t.B("Qullikni bekor qilish tarafdorlari qanday atalgan?", "abolitsionistlar", "konfederatlar", "plantatorlar", "segregatsionistlar", "Abolitsionistlar (lot. abolitio – bekor qilish).")
t.B("1859-yilda abolitsionistlar qo‘zg‘oloniga kim boshchilik qilgan?", "Jon Braun", "Uilyam Garrison", "Linkoln", "J. V. But", "Jon Braun.")
t.B("Avraam Linkoln AQSHning nechanchi prezidenti?", "16-prezidenti", "1-prezidenti", "13-prezidenti", "20-prezidenti", "16-prezidenti (1861–1865).")
t.B("Janubliklar 1861-yil aprelda qaysi fortni egallab, urushni boshladi?", "Samter", "Alamo", "Boston", "Vashington", "Samter fortini.")
t.B("Fuqarolar urushida Shimolning nechta shtati Janubning 11 shtatiga qarshi kurashdi?", "24 ta", "11 ta", "31 ta", "13 ta", "24 ta.")
t.B("Konstitutsiyaga qullikni bekor qiluvchi nechanchi tuzatish kiritildi?", "13-tuzatish", "14-tuzatish", "1-tuzatish", "16-tuzatish", "13-tuzatish (1865-yil 1-fevral).")
t.B("Qora tanlilarga fuqarolik huquqini bergan tuzatish qaysi?", "14-tuzatish", "13-tuzatish", "15-tuzatish", "12-tuzatish", "14-tuzatish (1866-yil 9-iyul).")
t.NAT("1846–1848-yillarda AQSH Meksika bilan urushdi.", "Meksika shimoliy hududlaridan ayrilib, AQSH uning qariyb yarim hududini anneksiya qildi", "Meksika Texasni qaytarib oldi", "AQSH Meksikaga qaram bo‘ldi", "urush durang tugadi", "Meksika yarim hududidan ayrildi.")
t.NAT("Missuri shtatini AQSHga qabul qilish masalasi ko‘tarildi.", "qullik birinchi marta milliy muammoga aylandi", "qullik bekor qilindi", "Missuri mustaqil bo‘ldi", "shimol va janub birlashdi", "Qullik milliy muammo bo‘ldi.")
t.NAT("1860-yilda qullikka qarshi Avraam Linkoln prezident etib saylandi.", "1861-yil fevralda janubiy shtatlar ajralib chiqib, Konfederatsiya tuzdi", "janub Linkolnni qo‘llab-quvvatladi", "qullik darhol yo‘qoldi", "shimol ajralib chiqdi", "Konfederatsiya tuzildi.")
t.NAT("Fuqarolar urushi Shimolning g‘alabasi bilan tugadi.", "qullik bekor qilinib, qishloq xo‘jaligida kapitalizmning «amerikacha» yo‘li qaror topdi", "janubda qullik saqlandi", "AQSH ikki davlatga bo‘lindi", "sanoat tanazzulga uchradi", "«Amerikacha» yo‘l.")
t.TF("Fuqarolar urushida 750 ming kishi halok bo‘lgan.", True, "To‘g‘ri.")
t.TF("Sanoat to‘ntarishi AQSHda dastlab janubiy shtatlarda boshlangan.", False, "Noto‘g‘ri: shimoliy shtatlarda boshlangan.")
t.TF4([("Linkolnning 75 ming ko‘ngilli so‘rab qilgan murojaatiga 300 ming kishi javob berdi.", True), ("1863-yilda «Qullarni ozod qilish to‘g‘risida proklamatsiya» e’lon qilindi.", True),
       ("1857-yilda Oliy sud qora tanli teng huquqli fuqaro bo‘la olmaydi degan qaror chiqardi.", True), ("Linkoln Nyu-Yorkdagi saroyda vafot etgan.", False)],
      "4-noto‘g‘ri: 1865-yilda Vashingtondagi teatrda otib o‘ldirilgan.")
t.MUL([("Qora tanlilar «40 akr yer va bitta xachir» talab qilgan.", True),
       ("Urushdan keyin transkontinental temir yo‘l qurib bitkazildi.", True),
       ("1821-yilda AQSHda qulchilik mavjud shtatlar ko‘pchilikni tashkil etgan.", False)],
      "III noto‘g‘ri: 11 ta qulchilik va 11 ta erkin shtat bor edi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Luiziana sotib olindi", "Fultonning paroxodi", "Eri kanali qurildi", "Texas qo‘shib olindi", "fuqarolar urushi boshlandi", "Alyaska sotib olindi"],
      "1803 → 1807 → 1825 → 1836 → 1861 → 1867.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Robert Fulton", "Uilyam Garrison", "Jon Braun", "Avraam Linkoln"],
        ["Gudzonda birinchi paroxod", "«Xaloskor» gazetasi noshiri", "1859-yilgi abolitsionistlar qo‘zg‘oloni rahbari", "qullikni bekor qilgan 16-prezident", "elektromagnit telegraf ixtirochisi"], 'abcd',
        "Fulton – paroxod; Garrison – Xaloskor; Braun – qo‘zg‘olon; Linkoln – qullik bekor qilindi.")
t.VENN("Shimoliy shtatlar", "Janubiy shtatlar",
       [("sanoat to‘ntarishi boshlangan", 1), ("erkin yollanma mehnat", 1),
        ("plantatsiya qulchiligi", 2), ("1861-yilda Konfederatsiya tuzgan", 2),
        ("fuqarolar urushi ishtirokchisi", 3)],
       "Ikkalasi 1861–1865-yillardagi fuqarolar urushi tomonlari.")
t.MAPMATCH('globe', ['Texas', 'Kaliforniya', 'Alyaska', 'Boston'],
           ["1836-yilda AQSHga qo‘shib olingan Meksika provinsiyasi", "Meksika bilan urushdan keyin AQSHga o‘tgan hududda tashkil topgan shtat", "1867-yilda Rossiyadan 7,2 mln dollarga sotib olingan hudud", "1831-yilda «Xaloskor» gazetasi chiqa boshlagan shahar"],
           "1 – Texas; 2 – Kaliforniya; 3 – Alyaska; 4 – Boston.")

# 26-mavzu. Yaponiya va Koreya: ma’rifatli boshqaruv
t = Topic('y9j26', 9126); TOPICS['y9j26'] = t
t.B("Qaysi davlat floti 1854-yilda Yaponiyani ochilishga majbur qildi?", "AQSH", "Angliya", "Fransiya", "Rossiya", "AQSH harbiy-dengiz floti.")
t.B("1854-yilgi AQSH–Yaponiya shartnomasi qanday nomlangan?", "«Tinchlik va do‘stlik to‘g‘risida»", "«Savdo va dengizchilik to‘g‘risida»", "«Ittifoqchilik to‘g‘risida»", "«Qit’a qamali to‘g‘risida»", "«Tinchlik va do‘stlik to‘g‘risida».")
t.B("1854-yilgi shartnomaga ko‘ra Yaponiya AQSHga nechta portini ochdi?", "ikkita", "bitta", "beshta", "o‘nta", "Ikkita portini.")
t.B("1868-yilda syogun qayerdagi jangda mag‘lub bo‘ldi?", "Fusima va Toba yaqinida", "Xokkaydoda", "Kiotoda", "Nagasakida", "Fusima va Toba yaqinida.")
t.B("1869-yilda syogun tarafdorlari qayerda tor-mor etildi?", "Xokkaydo orolida", "Edoda", "Kiotoda", "Osakada", "Xokkaydo orolida.")
t.B("«Meydzi» so‘zi qanday ma’noni anglatadi?", "ma’rifatli boshqaruv", "jangchining yo‘li", "xudolar yo‘li", "tirik xudo", "«Ma’rifatli boshqaruv».")
t.B("Meydzi davri qaysi imperator hukmronligi bilan bog‘liq?", "Musuxito", "Yosimune", "Ienari", "Tokugava Ieyasu", "Imperator Musuxito.")
t.B("Meydzi agrar islohotidan keyin yer solig‘i daromadning necha foizini tashkil etgan?", "50 foizini", "10 foizini", "30 foizini", "80 foizini", "50 foizini.")
t.B("Islohotdan 10 yil o‘tib, yer olgan dehqonlarning qancha qismi yerini saqlab qoldi?", "1/3 qismi", "1/2 qismi", "2/3 qismi", "barchasi", "Atigi 1/3 qismi.")
t.B("Ma’muriy islohotdan keyin joylarda hokimiyat kimga o‘tdi?", "imperator tayinlaydigan gubernatorlarga", "knyazlarga", "samuraylarga", "syogunga", "Gubernatorlarga.")
t.B("Yangi yapon qo‘shini uchun qaysi davlatdan harbiy mutaxassislar taklif etildi?", "Fransiyadan", "AQSHdan", "Rossiyadan", "Xitoydan", "Fransiyadan.")
t.B("Samuraylar kodeksi qanday ataladi?", "busido", "sinto", "meydzi", "tevongun", "Busido – «jangchining yo‘li».")
t.B("Yaponiyada joriy etilgan yagona pul birligi qaysi?", "iyena", "von", "yuan", "rupiya", "Iyena.")
t.B("Koreyada Li sulolasiga qarshi eng yirik qo‘zg‘olonga kim boshchilik qilgan?", "Xon Gyon Ne", "Li Xa In", "Li Sun Sin", "Yeongjo", "Boy zamindor Xon Gyon Ne.")
t.B("1813-yilda qaysi orolda dehqonlar va baliqchilar qo‘zg‘oloni bo‘lgan?", "Chjechjyu", "Xokkaydo", "Tayvan", "Okinava", "Chjechjyu oroli.")
t.B("Rim papasi Koreya yepiskopligi tuzilganini qachon e’lon qildi?", "1831-yilda", "1832-yilda", "1854-yilda", "1868-yilda", "1831-yil.")
t.B("Koreyada «tevongun» (hokim) nomi bilan mashhur hukmdor kim?", "Li Xa In", "Xon Gyon Ne", "Musuxito", "Yeongjo", "Li Xa In.")
t.B("Tevongun qaysi saroyni qayta tikladi?", "Kyonbokkun", "To‘pqopi", "Versal", "Edo qal’asi", "Kyonbokkun saroyi.")
t.NAT("1854-yildan keyin Yevropa davlatlari syogunni teng bo‘lmagan shartnomalar imzolashga majbur qildi.", "Yaponiyaning siyosiy va iqtisodiy yopiqlik davri tugadi", "Yaponiya yanada yopildi", "syogunat mustahkamlandi", "Yaponiya mustamlakaga aylandi", "Yopiqlik davri tugadi.")
t.NAT("1868–1869-yillarda syogun qo‘shinlari tor-mor etildi.", "syogunat tugab, imperator hukmronligi tiklandi («Meydzi inqilobi»)", "syogun imperator bo‘ldi", "Yaponiya AQSHga qo‘shildi", "knyazlar hokimiyati kuchaydi", "Meydzi inqilobi.")
t.NAT("Yaponiyada umumiy harbiy majburiyat joriy etildi.", "samuraylar avvalgi mavqeyi va doimiy harbiy xizmat imtiyozidan mahrum bo‘ldi", "samuraylar kuchaydi", "armiya tarqatildi", "faqat samuraylar xizmat qildi", "Samuraylar mavqeyini yo‘qotdi.")
t.NAT("Koreya hukmron tabaqalari islohot o‘tkazmay, mamlakatni tashqi dunyodan ajratib qo‘ydi.", "iqtisodiyot nochor qolib, Koreya oxir-oqibat Yaponiya mustamlakasiga aylandi", "Koreya Yaponiyani bosib oldi", "Koreya sanoati gullab-yashnadi", "Koreya AQSHga qo‘shildi", "Yaponiya mustamlakasi.")
t.TF("Meydzi islohotlari yagona yapon ichki bozorini vujudga keltirdi.", True, "To‘g‘ri.")
t.TF("Fransuzlarning Koreyaga harbiy tashrifi muvaffaqiyatli bo‘lib, portlar ochildi.", False, "Noto‘g‘ri: tashrif muvaffaqiyatsiz bo‘ldi, ikki kema sayozlikka o‘tirib qoldi.")
t.TF4([("Asosiy sanoat korxonalari davlat mablag‘i hisobiga qurilgan.", True), ("1832-yilda Britaniya kemasining savdo taklifi Koreyada rad etildi.", True),
       ("Tevongun oddiy xalq uchun qora oyoq kiyimni taqiqladi.", True), ("Amerikaliklar Koreya portlarini osonlikcha ochdi.", False)],
      "4-noto‘g‘ri: ularning urinishlari koreyslarning qattiq qarshiligiga uchradi.")
t.MUL([("Yapon askarlariga imperatorga sodiqlik va o‘limni nazar-pisand qilmaslik singdirildi.", True),
       ("Tevongun harbiy soliqni barcha uchun uy boshi solig‘i bilan almashtirdi.", True),
       ("Meydzi islohotlari knyazlar hokimiyatini kuchaytirdi.", False)],
      "III noto‘g‘ri: ma’muriy islohot mahalliy knyazlar hokimiyatini tugatdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Chjechjyu orolidagi qo‘zg‘olon", "Koreya yepiskopligi e’lon qilindi", "Britaniya kemasining taklifi rad etildi", "AQSH Yaponiyani ochilishga majbur qildi", "Fusima va Toba jangi", "Xokkaydoda syogun tarafdorlari tor-mor etildi"],
      "1813 → 1831 → 1832 → 1854 → 1868 → 1869.")
t.MATCH("Islohotlarni mazmuni bilan moslashtiring.", ["Agrar islohot", "Ma’muriy islohot", "Harbiy islohot", "Moliyaviy o‘zgarish"],
        ["yerni xususiy mulkka aylantirishga ruxsat", "knyazlar hokimiyatini tugatib, gubernatorlar tayinlash", "umumiy harbiy majburiyat", "yagona pul birligi – iyena", "syogunatni tiklash"], 'abcd',
        "Agrar – yer xususiy mulk; ma’muriy – gubernatorlar; harbiy – umumiy majburiyat; moliyaviy – iyena.")
t.VENN("Yaponiya (XIX asr)", "Koreya (XIX asr)",
       [("Meydzi islohotlari", 1), ("1854-yilda AQSH tomonidan ochildi", 1),
        ("tevongun Li Xa In hukmronligi", 2), ("oxir-oqibat Yaponiya mustamlakasiga aylandi", 2),
        ("G‘arb davlatlari bosimiga duch keldi", 3)],
       "Ikkalasi ham G‘arb davlatlari bosimiga duch kelgan.")
t.MAPMATCH('fareast', ['Edo (Tokio)', 'Xokkaydo', 'Seul', 'Jejudo oroli'],
           ["1868-yilda mag‘lub syogun qochib borgan shahar", "1869-yilda syogun tarafdorlari tor-mor etilgan orol", "Tevongun Kyonbokkun saroyini tiklagan Koreya poytaxti", "1813-yilda dehqonlar va baliqchilar qo‘zg‘olon ko‘targan orol (Chjechjyu)"],
           "1 – Edo; 2 – Xokkaydo; 3 – Seul; 4 – Chjechjyu.")

# 27-mavzu. Xitoy qo‘zg‘olon va urushlar davrida
t = Topic('y9j27', 9127); TOPICS['y9j27'] = t
t.B("XIX asr boshida chin imperiyasidagi inqiroz belgisi qaysi edi?", "amaldorlarning poraxo‘rlik botqog‘iga botishi", "sanoatning tez o‘sishi", "armiyaning Yevropadan kuchliligi", "dehqonlarning boyishi", "Amaldorlar poraxo‘rligi, markaziy hokimiyat obro‘sining pasayishi.")
t.B("Xitoyni tashqi dunyodan ajratib qo‘yish siyosati qanday nom olgan?", "«yopiq eshiklar» siyosati", "«ochiq eshiklar» siyosati", "«qit’a qamali»", "«Meydzi»", "«Yopiq eshiklar» siyosati.")
t.B("Tashqi savdo faqat qaysi port orqali olib borilgan?", "Guanchjou", "Shanxay", "Nankin", "Pekin", "Guanchjou.")
t.B("Ingliz «Ost Indiya» kompaniyasi qachongacha Xitoy bilan savdoda monopol huquqqa ega edi?", "1834-yilgacha", "1842-yilgacha", "1757-yilgacha", "1858-yilgacha", "1834-yilgacha.")
t.B("Angliya portugallardan tortib olishga uringan orol qaysi?", "Makao (Aomin)", "Gonkong", "Tayvan", "Xaynan", "Makao (Aomin).")
t.B("XIX asr o‘rtalarida Xitoyda qancha aholi yashagan?", "400 mln ga yaqin", "300 mln", "100 mln", "1 mlrd", "400 mln ga yaqin – Yer aholisining 1/3 qismi.")
t.B("«Afyun» so‘zi yunon tilida nimani anglatadi?", "mudratuvchi, uxlatuvchi", "qora dori", "zahar", "o‘simlik", "«Abijun» – mudratuvchi, uxlatuvchi.")
t.B("1839-yilda Kanton hokimi etib tayinlangan vatanparvar amaldor kim?", "Lin Szesyuy", "Xun Syusyuan", "Un Szishan", "Li Shi Chjen", "Lin Szesyuy.")
t.B("Birinchi afyun urushi yakunida Buyuk Britaniya qaysi orolni bosib oldi?", "Gonkong", "Makao", "Tayvan", "Seylon", "Gonkong.")
t.B("Taypinlar qo‘zg‘oloni qaysi yillarda bo‘lgan?", "1850–1864-yillarda", "1839–1842-yillarda", "1857–1858-yillarda", "1813–1820-yillarda", "1850–1864.")
t.B("Taypinlar qo‘zg‘oloniga kim boshchilik qilgan?", "Xun Syusyuan", "Lin Szesyuy", "Un Szishan", "Li Xa In", "Guandunlik qishloq o‘qituvchisi Xun Syusyuan.")
t.B("«Taypin tyango» qanday ma’noni anglatadi?", "«Buyuk huzurhalovat samo davlati»", "«Uzun sochlilar»", "«Yopiq eshiklar»", "«Adolatli savdo»", "«Buyuk huzurhalovat samo davlati».")
t.B("Taypinlar yana qanday atalgan?", "«uzun sochlilar»", "«ko‘mirchilar»", "«gadoylar»", "«kavalerlar»", "«Uzun sochlilar».")
t.B("1864-yilda hukumat qo‘shini qaysi shaharni ishg‘ol qildi?", "Nankin", "Pekin", "Guanchjou", "Shanxay", "Taypinlar markazi Nankin.")
t.B("Asarlari xitoy xalq an’analarini aks ettirgan XIX asr rassomi kim?", "Un Szishan", "Lin Szesyuy", "Xun Syusyuan", "Van Yanmin", "Un Szishan.")
t.NAT("Inglizlar Hindistondan Xitoyga qoradori kiritishni ko‘paytirdi.", "qoradori Xitoyga kiritilayotgan ingliz tovarlari narxining yarmidan ko‘pini tashkil qildi", "afyun savdosi to‘xtadi", "Xitoy boyidi", "inglizlar Xitoydan chiqib ketdi", "Afyun savdosi ko‘paydi.")
t.NAT("Lin Szesyuy inglizlar olib kelgan qoradorilarni portda «hibs»ga oldi.", "ingliz kemalari Xitoy qirg‘oqlarini to‘pdan o‘qqa tutdi va urush boshlandi", "inglizlar afyun savdosini to‘xtatdi", "Xitoy Angliyaga tovon to‘ladi", "Lin Szesyuy lavozimidan bo‘shatildi va urush bo‘lmadi", "Afyun urushi boshlandi.")
t.NAT("Birinchi afyun urushida Xitoy mag‘lub bo‘ldi.", "Gonkong bosib olinib, Xitoy chet el savdogarlariga bir nechta portni ochdi", "Xitoy Angliyani bosib oldi", "afyun taqiqlandi", "Xitoy portlari butunlay yopildi", "Portlar ochildi.")
t.NAT("Taypinlarning yerni teng bo‘lish rejalari mulkdorlarni qo‘zg‘olondan uzoqlashtirdi, rahbarlar orasida nizo chiqdi.", "chin hukumati G‘arb davlatlari yordamida qo‘zg‘olonni bostirdi", "taypinlar butun Xitoyni egalladi", "chin sulolasi ag‘darildi", "G‘arb taypinlarni qo‘llab-quvvatladi", "Qo‘zg‘olon bostirildi.")
t.TF("Taypinlar davlatida ayol va erkaklarga teng huquq berilgan.", True, "To‘g‘ri.")
t.TF("Xitoy Birinchi afyun urushidan keyin afyun olib kirilishini qonuniy deb tan oldi.", False, "Noto‘g‘ri: Xitoy buni qonuniy deb tan olmadi.")
t.TF4([("Taypinlar afyun, tamaki va qimorni taqiqlagan.", True), ("Taypinlarni bostirishga Buyuk Britaniya, Fransiya va AQSH yordam berdi.", True),
       ("XIX asrda Xitoyda soyalar teatri kabi yangi yo‘nalishlar paydo bo‘ldi.", True), ("Xun Syusyuan imperator tomonidan qatl etilgan.", False)],
      "4-noto‘g‘ri: Xun Syusyuan o‘z joniga qasd qilgan.")
t.MUL([("Xitoy armiyasi qurollanishda Yevropa armiyalariga teng kela olmasdi.", True),
       ("Taypinlarda har bir oila qo‘shinga bitta askar berishi kerak edi.", True),
       ("Taypinlar chin hukumati joriy qilgan soch qirish tartibiga amal qilgan.", False)],
      "III noto‘g‘ri: ular bu tartibni tan olmagan, shuning uchun «uzun sochlilar» deyilgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["«Ost Indiya» monopoliyasi tugadi", "Lin Szesyuy Kanton hokimi bo‘ldi", "Birinchi afyun urushi tugadi", "Taypinlar qo‘zg‘oloni boshlandi", "Nankin ishg‘ol qilindi"],
      "1834 → 1839 → 1842 → 1850 → 1864.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Lin Szesyuy", "Xun Syusyuan", "Un Szishan", "«Ost Indiya» kompaniyasi"],
        ["afyunga qarshi kurashgan Kanton hokimi", "taypinlar rahbari", "xalq an’analarini aks ettirgan rassom", "1834-yilgacha savdo monopoliyasi egasi", "Gonkong gubernatori"], 'abcd',
        "Lin – afyunga qarshi; Xun – taypinlar; Un – rassom; Ost Indiya – monopoliya.")
t.VENN("Birinchi afyun urushi", "Taypinlar qo‘zg‘oloni",
       [("1839–1842-yillar", 1), ("Gonkong bosib olindi", 1),
        ("1850–1864-yillar", 2), ("Nankin markaz bo‘lgan", 2),
        ("chin sulolasi davrida bo‘lgan", 3)],
       "Ikkalasi chin sulolasi davrida bo‘lgan.")
t.MAPN('eastasia', ['Nankin', 'Pekin', 'Gonkong', 'Tayvan'], "1864-yilda hukumat qo‘shini ishg‘ol qilgan taypinlar qo‘zg‘oloni rahbarlari joylashgan shahar xaritada qaysi raqamda?",
       "Nankin.")

# 28-mavzu. Hindiston Buyuk Britaniya mustamlakasi
t = Topic('y9j28', 9128); TOPICS['y9j28'] = t
t.B("Hindistonda mustaqilligini yo‘qotgan so‘nggi knyazlik qaysi?", "Panjob", "Bengaliya", "Maysur", "Dehli", "Panjob (1849).")
t.B("Panjob «Ost Indiya» kompaniyasi hududiga qachon qo‘shib olindi?", "1849-yilda", "1857-yilda", "1757-yilda", "1858-yilda", "1849-yil.")
t.B("Inglizlarga Hindistonni to‘liq nazoratga olish uchun qancha vaqt kerak bo‘ldi?", "qariyb yuz yil", "o‘n yil", "ikki yuz yil", "ellik yil", "Qariyb yuz yil.")
t.B("Ingliz mustamlakachilik siyosati yo‘nalishlarini belgilagan organ qaysi?", "«Hindiston ishlari bo‘yicha nazorat kengashi»", "Lordlar palatasi", "Maxfiy kengash", "Ministrlar Kabineti", "«Hindiston ishlari bo‘yicha nazorat kengashi».")
t.B("Hindistondagi barcha mustamlakalar general-gubernatori etib qaysi shahardagi gubernator tayinlandi?", "Kalkutta", "Dehli", "Bombey", "Madras", "Kalkutta.")
t.B("Inglizlar nazoratidagi mustaqil knyazliklar taxminan nechta edi?", "600 ta", "60 ta", "6000 ta", "100 ta", "Taxminan 600 ta.")
t.B("Hindiston Britaniya tojining nimasi deb hisoblangan?", "eng katta gavhari", "dengiz qal’asi", "ustaxonasi", "bankiri", "Eng katta gavhari.")
t.B("Sipohiylar qo‘zg‘oloni qachon boshlangan?", "1857-yilda", "1849-yilda", "1858-yilda", "1839-yilda", "1857-yil.")
t.B("Sipohiylar qo‘zg‘oloni Hindiston tarixida qanday nom olgan?", "«Mustaqillik uchun birinchi urush»", "«Hind uyg‘onishi»", "«Afyun urushi»", "«Xalq Reformatsiyasi»", "«Mustaqillik uchun birinchi urush».")
t.B("Qo‘zg‘olonga bevosita turtki bo‘lgan narsa nima?", "yog‘ surtilgan patronli miltiqning joriy etilishi", "soliqlarning oshirilishi", "Panjobning bosib olinishi", "universitetlar ochilishi", "Yangi patronli miltiq.")
t.B("Sipohiylar qaysi shaharni egallab, boburiy hukmdorni chaqiriqqa imzo chekishga majbur qildi?", "Dehli", "Kalkutta", "Bombey", "Agra", "Dehli.")
t.B("Sipohiylar chaqiriqqa imzo chekishga majbur qilgan boburiy hukmdor kim?", "Bahodirshoh II", "Avrangzeb", "Shohjahon", "Akbarshoh", "Bahodirshoh II.")
t.B("Inglizlarga qarshi isyonchilarga rahbarlik qilgan malika (rani) kim?", "Lakshmi Bay", "Mumtoz Mahal", "Nur Jahon", "Indira", "Lakshmi Bay.")
t.B("Hindiston qachon Buyuk Britaniya mulki deb e’lon qilindi?", "1858-yilda", "1857-yilda", "1849-yilda", "1947-yilda", "1858-yil.")
t.B("Hindistonda Yevropa tipidagi dastlabki uchta universitet qachon ochilgan?", "1857-yilda", "1830-yilda", "1858-yilda", "1947-yilda", "1857-yil.")
t.B("1947-yilda inglizlar ketganda Hindiston aholisining necha foizi savodsiz edi?", "89 foizi", "50 foizi", "30 foizi", "10 foizi", "89 foizi.")
t.NAT("Ingliz tovarlari Hindistonga to‘siqsiz kiritildi, hind tovarlari uchun Yevropa bozorlari yopildi.", "Hindiston to‘qimachiligi inqirozga uchrab, hunarmandlar orasida ishsizlik avj oldi", "hind to‘qimachiligi gullab-yashnadi", "Hindiston eksporti oshdi", "inglizlar Hindistondan chiqdi", "To‘qimachilik inqirozi.")
t.NAT("Hind va musulmon sipohiylar sigir va cho‘chqa yog‘i surtilgan patronni tishlash dinni tahqirlash deb bildi.", "ular patronni olishdan bosh tortib, qo‘zg‘olon ko‘tardi", "ular patronni qabul qildi", "inglizlar patronni darhol bekor qildi va tinchlik saqlandi", "sipohiylar xristianlikni qabul qildi", "Qo‘zg‘olon boshlandi.")
t.NAT("Mustamlakachilar to‘plarni fillarga ortib Dehliga olib kirdi.", "bu tadbir jang taqdirini hal qildi va qo‘zg‘olon bostirildi", "sipohiylar g‘alaba qozondi", "Dehli mustaqil bo‘ldi", "inglizlar chekindi", "Qo‘zg‘olon bostirildi.")
t.NAT("Sipohiylar qo‘zg‘olonidan keyin inglizlar islohotlar o‘tkazishga majbur bo‘ldi.", "«Ost Indiya» kompaniyasi tugatilib, Hindistonni Britaniya ma’murlari boshqara boshladi", "kompaniya kuchaytirildi", "Hindiston mustaqil bo‘ldi", "boburiylar hokimiyati tiklandi", "Kompaniya tugatildi.")
t.TF("Hindiston ilk bor o‘z tarixida mustaqil davlatchiligidan mahrum qilindi.", True, "To‘g‘ri.")
t.TF("Inglizlar ham avvalgi bosqinchilar kabi hindlarning hayot tarziga moslashdi.", False, "Noto‘g‘ri: inglizlar mahalliy aholiga nafrat bilan qarab, alohida yashadi.")
t.TF4([("Hindistondan Angliyaga bug‘doy, sholi, choy keltirilgan.", True), ("Qo‘zg‘olondan keyin yer egalarining soliqlarni oshirishi taqiqlandi.", True),
       ("XIX asr 30-yillarida Yevropa tipidagi o‘rta maktablar ochildi.", True), ("Sipohiylar qo‘zg‘oloni 1849-yilda boshlangan.", False)],
      "4-noto‘g‘ri: 1857-yilda boshlangan.")
t.MUL([("Hindiston boyliklari Angliyadagi sanoat inqilobiga ulkan ko‘mak bo‘ldi.", True),
       ("Hind milliy madaniyatining G‘arb bilan yaqinlashuvi «Hind uyg‘onishi»ga asos bo‘ldi.", True),
       ("Inglizlar Hindistonning barcha hududini bevosita o‘z ma’muriyati orqali boshqargan.", False)],
      "III noto‘g‘ri: bir qismini feodal knyazlar qo‘lida qoldirgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Yevropa tipidagi o‘rta maktablar ochila boshladi", "Panjob qo‘shib olindi", "Sipohiylar qo‘zg‘oloni boshlandi", "Hindiston Britaniya mulki deb e’lon qilindi", "inglizlar Hindistonni tark etdi"],
      "1830-yillar → 1849 → 1857 → 1858 → 1947.")
t.MATCH("Shaxs va atamalarni izohi bilan moslashtiring.", ["Sipohiylar", "Lakshmi Bay", "Bahodirshoh II", "Rojalar"],
        ["inglizlar yollagan mahalliy askarlar", "isyonchilarga rahbarlik qilgan malika", "qo‘zg‘olonchilar chaqirig‘iga imzo chekkan boburiy", "hind knyazlari", "general-gubernator"], 'abcd',
        "Sipohiylar – askarlar; Lakshmi Bay – malika; Bahodirshoh II – boburiy; rojalar – knyazlar.")
t.VENN("«Ost Indiya» kompaniyasi davri", "Britaniya mulki davri (1858-yildan)",
       [("Panjobni qo‘shib oldi", 1), ("Kalkutta gubernatori general-gubernator bo‘ldi", 1),
        ("kompaniya tugatildi", 2), ("knyazlar yerlariga egaligi daxlsiz deb e’lon qilindi", 2),
        ("Hindiston ingliz mustamlakasi bo‘lgan", 3)],
       "Ikkala davrda ham Hindiston ingliz mustamlakasi edi.")
t.MAPMATCH('india', ['Panjob', 'Dehli', 'Kalkutta', 'Bombey'],
           ["1849-yilda mustaqilligini yo‘qotgan so‘nggi knyazlik", "1857-yilda sipohiylar egallagan boburiylar poytaxti", "«Ost Indiya» gubernatori general-gubernator etib tayinlangan shahar", "Hindistonning g‘arbiy qirg‘og‘idagi yirik ingliz porti"],
           "1 – Panjob; 2 – Dehli; 3 – Kalkutta; 4 – Bombey.")
