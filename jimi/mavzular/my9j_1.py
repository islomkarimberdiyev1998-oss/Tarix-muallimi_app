from qlib import Topic, PLACES, REG
TOPICS = {}

# 1-mavzu. Buyuk geografik kashfiyotlar
t = Topic('y9j1', 9101); TOPICS['y9j1'] = t
t.B("XV asrda inqirozga yuz tutgan Adan savdogarlari uyushmasi qanday nomlangan?", "karimiylar", "gujoratliklar", "venetsiyaliklar", "jonkalar", "Adan savdogarlarining karimiylar uyushmasi.")
t.B("Karimiylar o‘rnini qaysi savdogarlar egalladi?", "Hindistonning Gujorat shahri savdogarlari", "venetsiyaliklar", "arab savdogarlari", "xitoy savdogarlari", "Gujorat savdogarlari.")
t.B("XV asr o‘rtalarida xitoy savdogarlari «savdo uchburchagi»ni qaysi orolda shakllantirdi?", "Okinava", "Seylon", "Sumatra", "Yava", "Okinava oroli.")
t.B("Okinavadagi savdo operatsiyalaridan keladigan foyda necha foizgacha yetardi?", "1000 foizgacha", "800 foizgacha", "100 foizgacha", "300 foizgacha", "1000 foizgacha.")
t.B("Madeyra orollari qachon kashf etilgan?", "1419-yilda", "1492-yilda", "1498-yilda", "1453-yilda", "1419-yil, portugaliyaliklar.")
t.B("Konstantinopol turklar tomonidan qachon zabt etilgan?", "1453-yilda", "1492-yilda", "1419-yilda", "1519-yilda", "1453-yilda.")
t.B("Kolumb ekspeditsiyasi qachon yo‘lga chiqqan?", "1492-yil 3-avgustda", "1492-yil 12-oktyabrda", "1498-yilda", "1519-yil 20-sentyabrda", "1492-yil 3-avgust.")
t.B("Kolumb birinchi yetib borgan orolni qanday atadi?", "San Salvador", "Gaiti", "Kuba", "Yamayka", "«San Salvador» — «Muqaddas Xaloskor».")
t.B("Kolumb karavellalaridan biri qaysi?", "«Pinta»", "«Viktoriya»", "«San Gabriel»", "«Jonka»", "«Santa-Mariya», «Pinta», «Ninya».")
t.B("Vasko da Gama ekspeditsiyasiga Hindistonga yo‘l ko‘rsatgan arab dengizchisi kim?", "Ahmad ibn Majid", "Ibn Battuta", "Ibn Sino", "Ahmad Farg‘oniy", "Ahmad ibn Majid.")
t.B("Vasko da Gama Hindistonning qaysi portiga yetib kelgan?", "Kalikutta", "Surat", "Kambey", "Bombey", "1498-yil, Kalikutta.")
t.B("Kolumb ochgan yerlar yangi materik ekanligini aniqlagan dengizchi kim?", "Amerigo Vespuchchi", "Fernando Magellan", "Vasko da Gama", "Abel Tasman", "Amerigo Vespuchchi.")
t.B("Magellan ekspeditsiyasi qachon yo‘lga chiqqan?", "1519-yil 20-sentyabrda", "1522-yil 6-sentyabrda", "1521-yil 6-martda", "1492-yil 3-avgustda", "1519-yil 20-sentyabr.")
t.B("Magellanning 253 dengizchisidan nechtasi omon qolgan?", "18 kishi", "53 kishi", "2/3 qismi", "100 kishi", "Faqat 18 kishi.")
t.B("Magellan qayerda halok bo‘lgan?", "Filippin orollarida", "Mariana orollarida", "Olovli Yerda", "Ispaniyada", "Filippin orollarida, mahalliy aholi bilan jangda.")
t.B("Amerikada yevropaliklar qurgan birinchi shahar qaysi?", "Panama", "Mexiko", "Gavana", "Lima", "1519-yil, Panama.")
t.B("Amerikaning ichki hududlarini bosib olish jarayoni qanday nomlanadi?", "konkista", "rekonkista", "reformatsiya", "manufaktura", "«Konkista» – «bosib olish».")
t.B("1605-yilda Avstraliyani kashf etgan dengizchi kim?", "Luis Torres", "Abel Tasman", "Villem Yanszon", "Amerigo Vespuchchi", "Luis Torres.")
t.B("Avstraliyaning alohida qit’a ekanligini isbotlab, Yangi Zelandiyani kashf etgan kim?", "Abel Tasman", "Luis Torres", "Villem Yanszon", "Magellan", "1642-yil, Abel Tasman.")
t.B("Yevropalik va hindularning nikohidan tug‘ilgan farzandlar qanday ataladi?", "metis", "mulat", "kreol", "konkistador", "Metis.")
t.NAT("1453-yilda turklar Konstantinopolni zabt etib, Sharqqa boradigan savdo yo‘llarini yopdi.", "yevropaliklar boy Sharq mamlakatlariga yangi yo‘llar izlashga majbur bo‘ldi", "Yevropada ziravorlar arzonladi", "Buyuk Ipak yo‘li gullab-yashnadi", "Yevropa Sharq bilan savdoni kuchaytirdi", "Yangi yo‘llar izlash boshlandi.")
t.NAT("Vasko da Gama ekspeditsiyasi 1499-yilda Portugaliyaga muvaffaqiyatli qaytdi.", "Yevropa savdogarlari Sharqqa otlanib, portugaliyaliklar arablarni savdodan siqib chiqardi", "Hindiston bilan savdo to‘xtadi", "arablar savdoni monopoliya qildi", "Portugaliya Hindistondan voz kechdi", "Sharqqa yo‘l ochildi.")
t.NAT("Magellan ekspeditsiyasining qolgan a’zolari 1522-yilda Ispaniyaga qaytib keldi.", "Yer dumaloq ekanligi amalda isbotlandi", "Avstraliya kashf etildi", "Tinch okeani yo‘li darhol keng qo‘llanildi", "Hindistonga yo‘l yopildi", "Yer dumaloqligi isbotlandi.")
t.NAT("XVI asr o‘rtalariga kelib Peru, Boliviya va Chili konlari ekspluatatsiya qilindi.", "ular dunyoda qazib olinayotgan qimmatbaho metallning yarmini bera boshladi", "konlar tezda yopildi", "Amerikada oltin topilmadi", "Ispaniya qashshoqlashdi", "Dunyo metallining yarmi.")
t.TF("Magellan okeanni suzish davomida bo‘ron bo‘lmagani uchun uni «Tinch» deb atagan.", True, "To‘g‘ri.")
t.TF("Kolumb o‘zi kashf etgan yerlar yangi materik ekanligini bilgan.", False, "Noto‘g‘ri: u Hindistonga yetib keldim deb ishongan va aholini «hindular» degan.")
t.TF4([("Vasko da Gama ekspeditsiyasida ekipajning 2/3 qismi halok bo‘ldi.", True), ("Lissabonga ziravor keltirgan savdogarlar 800 foizgacha foyda olardi.", True),
       ("1606-yilda Villem Yanszon Avstraliya qirg‘oqlariga suzib keldi.", True), ("Jahon savdosi Atlantikadan O‘rtayer dengiziga ko‘chdi.", False)],
      "4-noto‘g‘ri: O‘rtayer dengizidan Atlantika okeaniga ko‘chdi.")
t.MUL([("Kompas va usturlob kemalarni boshqarish san’atini rivojlantirdi.", True),
       ("Geografik kashfiyotlar kapitalning dastlabki jamg‘arilishini tezlashtirdi.", True),
       ("Konkista jarayoni XV asr boshida tugagan.", False)],
      "III noto‘g‘ri: konkista 1510-yildan XVII asr o‘rtalarigacha davom etgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Madeyra orollari kashf etildi", "Konstantinopol zabt etildi", "Kolumb San Salvadorga yetdi", "Vasko da Gama Kalikuttaga yetdi", "Panama shahriga asos solindi", "Abel Tasman Yangi Zelandiyani kashf etdi"],
      "1419 → 1453 → 1492 → 1498 → 1519 → 1642.")
t.MATCH("Dengizchilarni kashfiyotlari bilan moslashtiring.", ["Kolumb", "Vasko da Gama", "Magellan", "Luis Torres"],
        ["San Salvador, Gaiti, Kuba", "Hindistonga dengiz yo‘li", "Tinch okeani orqali dunyo aylanishi", "Avstraliya (1605)", "Yangi Zelandiya"], 'abcd',
        "Kolumb – Antil orollari; Vasko da Gama – Hindiston; Magellan – Tinch okeani; Torres – Avstraliya.")
t.VENN("Kolumb", "Magellan",
       [("«San Salvador» orolini kashf etdi", 1), ("1492-yilda yo‘lga chiqdi", 1),
        ("Tinch okeaniga nom berdi", 2), ("Filippinda halok bo‘ldi", 2),
        ("Ispaniya qiroli bayrog‘i ostida suzdi", 3)],
       "Ikkalasi ham Ispaniya qiroli xizmatida suzgan.")
t.MAPMATCH('globe', ['Madeyra', 'Yaxshi Umid burni', 'Kalikut', 'Filippin'],
           ["1419-yilda portugaliyaliklar kashf etgan Atlantikadagi orollar", "Vasko da Gama aylanib o‘tgan Ezgu umid burni", "1498-yilda Vasko da Gama yetib kelgan Hindiston porti", "Magellan halok bo‘lgan orollar"],
           "1 – Madeyra; 2 – Ezgu umid burni; 3 – Kalikutta; 4 – Filippin.")

# 2-mavzu. Industrial jamiyat asoslarining yaratilishi
t = Topic('y9j2', 9102); TOPICS['y9j2'] = t
t.B("Qimmatbaho metallar qiymatining pasayishi tufayli tovar narxlarining keskin oshishi nima deb ataladi?", "narxlar inqilobi", "sanoat inqilobi", "konkista", "manufaktura", "Narxlar (narx-navo) inqilobi.")
t.B("Savdogarlar mahsulotlarini e’lon qiladigan maxsus joylar qanday atalgan?", "birja", "yarmarka", "gildiya", "sex", "Birja.")
t.B("XV asrda zamonaviy ko‘rinishdagi ilk bank qayerda paydo bo‘lgan?", "Genuyada", "Venetsiyada", "Londonda", "Antverpenda", "Genuyadagi Avliyo Georgiy banki.")
t.B("«Bank» so‘zi italyan tilida nimani anglatadi?", "kursi", "pul", "hukmron", "qo‘l", "«Banco» – «kursi».")
t.B("Kompaniya foydasidan ulush olish huquqini beruvchi qimmatbaho qog‘oz nima?", "aksiya", "veksel", "kapital", "birja", "Aksiya.")
t.B("Kapitalizm rivojlanishining ikkinchi muhim sharti nima?", "erkin ishchi kuchining mavjudligi", "feodal munosabatlarning kuchayishi", "natural xo‘jalik", "uch dalali ekish", "Kapital to‘plash imkoniyati va erkin ishchi kuchi.")
t.B("Dehqonlar uch dalali ekishdan qanday ekishga o‘tdi?", "ko‘p dalali ekishga", "ikki dalali ekishga", "bir dalali ekishga", "lalmikorlikka", "Ko‘p dalali ekishga.")
t.B("Mehnat taqsimoti va qo‘l hunari texnikasiga asoslangan korxona nima?", "manufaktura", "fabrika", "sex", "birja", "Manufaktura (lot. manus – qo‘l).")
t.B("«Kapital» so‘zi lotin tilida nimani anglatadi?", "hukmron", "kambag‘al", "qo‘l", "kursi", "«Capitalis» – «hukmron».")
t.B("«Proletariat» so‘zi lotin tilida nimani anglatadi?", "kambag‘al", "hukmron", "ishchi", "dehqon", "«Proletarius» – «kambag‘al».")
t.B("Boyib ketib, zodagonlar bilan quda bo‘lgan tadbirkorlar qatlami qanday nomlandi?", "yangi zodagonlar", "eski zodagonlar", "ritsarlar", "proletariat", "«Yangi zodagonlar».")
t.B("Kishilar kapital va daromadiga qarab farqlanadigan jamiyat qanday ataladi?", "sinfiy jamiyat", "tabaqaviy jamiyat", "feodal jamiyat", "an’anaviy jamiyat", "Sinfiy jamiyat.")
t.B("XVI asrning ikkinchi yarmida Shimoliy dengiz bo‘yidagi asosiy savdo markazi qaysi shahar bo‘ldi?", "Antverpen", "London", "Lissabon", "Genuya", "Antverpen.")
t.B("Keyinchalik Yevropaning asosiy savdo markaziga aylangan shahar qaysi?", "London", "Antverpen", "Sevilya", "Parij", "London (Temza bo‘yida).")
t.B("Geografik kashfiyotlardan so‘ng dastlab qaysi shaharlar jadal rivojlandi?", "Lissabon va Sevilya", "Venetsiya va Genuya", "London va Parij", "Antverpen va Bryugge", "Lissabon va Sevilya.")
t.NAT("Amerikadan Yevropaga ko‘plab oltin va kumush keltirildi.", "narx-navo shiddat bilan o‘sib, «narxlar inqilobi» yuz berdi", "narxlar pasaydi", "pul kamaydi", "natural xo‘jalik kuchaydi", "Narxlar inqilobi.")
t.NAT("Bozorlarda mahsulot ko‘payib, ishlab chiqaruvchilar o‘rtasida raqobat paydo bo‘ldi.", "texnika va texnologiya jadal rivojlanib, mahsulot arzonlashdi", "ishlab chiqarish to‘xtadi", "narxlar ko‘tarildi", "ixtirolar kamaydi", "Texnika rivojlandi.")
t.NAT("Hunarmandlar bitta katta bino ostida, har biri bitta ish bilan shug‘ullana boshladi.", "mehnat unumdorligi keskin oshib, mahsulot sifati yaxshilandi", "mahsulot sifati pasaydi", "hunarmandlar boyib ketdi", "sexlar kuchaydi", "Unumdorlik oshdi.")
t.NAT("Yangi savdo yo‘llari ochilib, Italiya shaharlari ulardan chetda qoldi.", "Italiya shaharlari o‘zining avvalgi ahamiyatini yo‘qotdi", "Italiya shaharlari yanada boyidi", "Venetsiya jahon markazi bo‘ldi", "Genuya Londonni ortda qoldirdi", "Ahamiyatini yo‘qotdi.")
t.TF("Manufakturada ishlab chiqarilgan mahsulot uning egasiga tegishli bo‘lgan.", True, "To‘g‘ri.")
t.TF("Yangi jamiyatda kishilar avvalgidek huquq va majburiyatlari bilan farqlangan.", False, "Noto‘g‘ri: kapitali va daromadi bilan farqlana boshlagan.")
t.TF4([("O‘rta asrlarda banklar rolini sarroflik do‘konlari bajargan.", True), ("XVI asrdagi diniy urushlar va vabodan o‘n minglab parijliklar vafot etdi.", True),
       ("Tadbirkorlar yollanma mehnatdan foydalanib, kapital yig‘ardi.", True), ("Kapitalistik munosabatlar feodal munosabatlarni kuchaytirdi.", False)],
      "4-noto‘g‘ri: ular feodal munosabatlarni siqib chiqardi.")
t.MUL([("Yerni feodaldan ijaraga olgan dehqon fermerga aylanishi mumkin edi.", True),
       ("Aksionerlik kompaniyalari xavfli uzoq savdo uchun tuzilgan.", True),
       ("Shamol tegirmonlari O‘rta asrlarda butunlay taqiqlangan.", False)],
      "III noto‘g‘ri: suv charxpalagi va shamol tegirmonidan keng foydalanish boshlandi.")
t.CHR("Jarayonlarni mantiqiy ketma-ketlikda joylashtiring.", ["Amerikadan oltin-kumush keltirildi", "narxlar inqilobi yuz berdi", "tovar ishlab chiqaruvchi xo‘jaliklar ko‘paydi", "manufakturalar vujudga keldi", "proletariat sinfi shakllandi"],
      "Oltin-kumush → narxlar inqilobi → tovar xo‘jaliklari → manufaktura → proletariat.")
t.MATCH("Atamalarni izohi bilan moslashtiring.", ["Birja", "Manufaktura", "Kapitalist", "Proletariat"],
        ["aktivlar sotiladigan savdo maydonchasi", "mehnat taqsimotiga asoslangan qo‘l korxonasi", "kapital egasi", "faqat mehnatini sotib yashaydigan sinf", "pul maydalaydigan do‘kon"], 'abcd',
        "Birja – savdo maydoni; manufaktura – korxona; kapitalist – kapital egasi; proletariat – yollanma ishchilar.")
t.VENN("Kapitalistlar (burjua)", "Proletariat",
       [("kapital egasi", 1), ("yangi zodagonlarga aylangan", 1),
        ("mehnati uchun ish haqi oladi", 2), ("yer mulki va mehnat qurollaridan mahrum", 2),
        ("yangi sinfiy jamiyatning asosiy sinfi", 3)],
       "Ikkalasi yangi jamiyatning asosiy sinflari.")
t.MAPMATCH('europe', ['Genuya', 'Antverpen', 'London', 'Sevilya'],
           ["Avliyo Georgiy banki – ilk zamonaviy bank paydo bo‘lgan shahar", "XVI asr ikkinchi yarmida Shimoliy dengiz bo‘yidagi asosiy savdo markazi", "Temza bo‘yidagi, Yevropaning asosiy savdo markaziga aylangan shahar", "Amerikadan qimmatbaho metallar keltirilgan Ispaniya shahri"],
           "1 – Genuya; 2 – Antverpen; 3 – London; 4 – Sevilya.")

# 3-mavzu. Gumanizm: Yangi davr madaniyati va fani
t = Topic('y9j3', 9103); TOPICS['y9j3'] = t
t.B("O‘rab turgan olamga dunyoviy, insoniy qarash tarafdorlari qanday atalgan?", "gumanistlar", "protestantlar", "iyezuitlar", "lyuteranlar", "Gumanist (humanus – insoniy).")
t.B("Gumanizm dastlab qayerda paydo bo‘lgan?", "Italiyada", "Angliyada", "Germaniyada", "Fransiyada", "XIV–XV asrlarda Italiyada.")
t.B("«Utopiya» asarining muallifi kim?", "Tomas Mor", "Uilyam Shekspir", "Jon Lokk", "Migel de Servantes", "Tomas Mor.")
t.B("«Utopiya» so‘zi qanday ma’noni anglatadi?", "mavjud bo‘lmagan yer", "ideal shahar", "baxtli orol", "insoniy jamiyat", "«Mavjud bo‘lmagan yer».")
t.B("Shekspir asarlari qaysi teatrda sahnalashtirilgan?", "«Globus»", "«Utopiya»", "«Ilhom»", "«Olimp»", "«Globus» teatri, London.")
t.B("«Inson — tabiatning ajoyib mo‘jizasi» degan kim?", "Uilyam Shekspir", "Leonardo da Vinchi", "Tomas Mor", "Mikelanjelo", "Shekspir.")
t.B("«Don Kixot» asarining muallifi kim?", "Migel de Servantes", "Shekspir", "Tomas Mor", "Rafael Santi", "Migel de Servantes.")
t.B("Rasm chizishni «san’atlar malikasi» deb atagan kim?", "Leonardo da Vinchi", "Rafael Santi", "Rembrandt", "Mikelanjelo", "Leonardo da Vinchi.")
t.B("«Mona Liza» («Jokonda») asarining muallifi kim?", "Leonardo da Vinchi", "Rafael Santi", "Rembrandt", "Mikelanjelo", "Leonardo da Vinchi.")
t.B("«Sikstin madonnasi» asarini kim yaratgan?", "Rafael Santi", "Leonardo da Vinchi", "Rembrandt", "Mikelanjelo", "Rafael Santi.")
t.B("«Adashgan o‘g‘ilning qaytishi» rasmining muallifi kim?", "Rembrandt", "Rafael Santi", "Leonardo da Vinchi", "Mikelanjelo", "Gollandiyalik Rembrandt.")
t.B("«David» haykalini kim yaratgan?", "Mikelanjelo Buonarroti", "Leonardo da Vinchi", "Rafael Santi", "Rembrandt", "Mikelanjelo.")
t.B("«David» haykalining balandligi qancha?", "5,2 metr", "5,7 metr", "2,6 metr", "10 metr", "5,2 metr, og‘irligi 5,7 tonna.")
t.B("Yer Quyosh atrofida aylanadi degan xulosaga kelgan polyak astronomi kim?", "Nikolay Kopernik", "Galileo Galiley", "Jordano Bruno", "Isaak Nyuton", "Nikolay Kopernik.")
t.B("Olamning cheksizligi nazariyasi uchun gulxanda yoqilgan olim kim?", "Jordano Bruno", "Galileo Galiley", "Nikolay Kopernik", "Jon Lokk", "Jordano Bruno (1600).")
t.B("Yevropalik olimlardan birinchi bo‘lib osmon jismlarini teleskopda kuzatgan kim?", "Galileo Galiley", "Kopernik", "Nyuton", "Bruno", "Galileo Galiley.")
t.B("Butun olam tortishish qonunini kim ishlab chiqqan?", "Isaak Nyuton", "Galiley", "Kopernik", "Jon Lokk", "Isaak Nyuton.")
t.B("Insonning tabiiy huquqlari va hokimiyatni bo‘lish ta’limotini kim yaratgan?", "Jon Lokk", "Tomas Mor", "Isaak Nyuton", "Martin Lyuter", "Jon Lokk.")
t.NAT("Uyg‘onish davrida lotin tili o‘rniga xalqlarning o‘z tillari rivojlana boshladi.", "italyan, ispan, fransuz tillari fan va adabiyot tiliga aylandi", "lotin tili yagona til bo‘lib qoldi", "kitoblar nashri to‘xtadi", "adabiyot taqiqlandi", "Milliy tillar rivojlandi.")
t.NAT("XVI asrga kelib ruhoniylar va Rim papalari ham gumanizm g‘oyalariga qiziqdi.", "gumanistlar o‘z fikrlarini erkin bayon qilish imkoniga ega bo‘ldi", "gumanistlar asarlari yondirildi", "gumanizm taqiqlandi", "papalar gumanistlarni qatl etdi", "Erkin fikr imkoniyati.")
t.NAT("Jordano Bruno olam abadiy va cheksiz degan nazariyani ilgari surdi.", "cherkov buni shakkoklik deb, olimni gulxanda yoqishga hukm qildi", "cherkov uni mukofotladi", "nazariya darhol qabul qilindi", "Bruno papa bo‘ldi", "Bruno yoqildi.")
t.NAT("1644-yilda ingliz parlamenti qaror qabul qildi.", "«Globus» teatri binosi buzib tashlandi", "teatr g‘ishtdan qayta qurildi", "Shekspir teatrga rahbar bo‘ldi", "teatr kengaytirildi", "Globus buzildi.")
t.TF("Galileo Galiley Kopernik ta’limotini davom ettirib, geliotsentrik nazariyaga asos solgan.", True, "To‘g‘ri.")
t.TF("Leonardo asarlarining qahramonlari faqat xudolar va avliyolar bo‘lgan.", False, "Noto‘g‘ri: oddiy odamlar bo‘lgan.")
t.TF4([("Mikelanjelo «David»ni 26 yoshida yaxlit marmardan yasagan.", True), ("Nyuton ko‘zguli teleskopni kashf qilgan.", True),
       ("Rafael Santi atigi 37 yil umr ko‘rgan.", True), ("Tomas Mor Fransiya qirolining birinchi vaziri bo‘lgan.", False)],
      "4-noto‘g‘ri: Angliya qirolining birinchi vaziri bo‘lgan.")
t.MUL([("Shekspir ham aktyor, ham dramaturg bo‘lgan.", True),
       ("Kopernik 30 yil davomida osmon jismlarini kuzatgan.", True),
       ("Haykaltaroshlar haykaltaroshlikni san’atlarning eng oxirgisi deb hisoblagan.", False)],
      "III noto‘g‘ri: uni san’atlar ichida birinchisi deb hisoblaganlar.")
t.CHR("Olimlarni tug‘ilgan yili bo‘yicha joylashtiring.", ["Leonardo da Vinchi", "Nikolay Kopernik", "Jordano Bruno", "Jon Lokk", "Isaak Nyuton"],
      "1452 → 1473 → 1548 → 1632 → 1642.")
t.MATCH("Asarlarni mualliflari bilan moslashtiring.", ["«Hamlet»", "«Don Kixot»", "«Sikstin madonnasi»", "«Utopiya»"],
        ["Shekspir", "Servantes", "Rafael Santi", "Tomas Mor", "Rembrandt"], 'abcd',
        "Hamlet – Shekspir; Don Kixot – Servantes; Sikstin madonnasi – Rafael; Utopiya – Tomas Mor.")
t.VENN("Kopernik", "Galiley",
       [("polyak astronomi", 1), ("Yer Quyosh atrofida aylanadi degan xulosaga kelgan", 1),
        ("birinchi bo‘lib teleskopdan foydalangan", 2), ("italiyalik olim", 2),
        ("geliotsentrik qarashlar tarafdori", 3)],
       "Ikkalasi Quyosh markazdaligi (geliotsentrizm) tarafdori.")
t.MAPMATCH('europe', ['Italiya', 'London', 'Polsha', 'Ispaniya'],
           ["XIV–XV asrlarda gumanizm paydo bo‘lgan mamlakat", "Shekspir asarlari qo‘yilgan «Globus» teatri shahri", "Nikolay Kopernikning vatani", "Migel de Servantesning vatani"],
           "1 – Italiya; 2 – London; 3 – Polsha; 4 – Ispaniya.")

# 4-mavzu. Reformatsiya
t = Topic('y9j4', 9104); TOPICS['y9j4'] = t
t.B("«Reforma» so‘zi qanday ma’noni anglatadi?", "islohot", "norozilik", "bosib olish", "uyg‘onish", "«Islohot».")
t.B("Reformatsiya qachon boshlangan?", "1517-yilda", "1524-yilda", "1540-yilda", "1572-yilda", "1517-yil.")
t.B("«95 tezis»ning muallifi kim?", "Martin Lyuter", "Jan Kalvin", "Tomas Myunser", "Ignatiy Loyola", "Vittenberg universiteti professori Martin Lyuter.")
t.B("Martin Lyuter qaysi universitet professori bo‘lgan?", "Vittenberg", "Jeneva", "Oksford", "Sorbonna", "Vittenberg universiteti.")
t.B("Papa Lyuterni qaysi shahar sudiga chaqirdi?", "Vorms", "Vittenberg", "Rim", "Jeneva", "Vorms.")
t.B("1524-yilgi dehqonlar qo‘zg‘oloniga kim boshchilik qilgan?", "Tomas Myunser", "Martin Lyuter", "Jan Kalvin", "Villem van Oranye", "Ruhoniy Tomas Myunser.")
t.B("Germaniyadagi 1524-yilgi qo‘zg‘olon qanday nom olgan?", "«Buyuk dehqonlar» urushi", "«Gyozlar» urushi", "«Yuz yillik» urush", "«Utrext» urushi", "«Buyuk dehqonlar» urushi («Xalq Reformatsiyasi»).")
t.B("Reyxstagdagi qarorga norozilik bildirgan Lyuter tarafdorlari qanday atala boshlandi?", "protestantlar", "katoliklar", "iyezuitlar", "kalvinchilar", "Protestantlar.")
t.B("Jan Kalvin o‘z ta’limotiga qaysi shaharda asos solgan?", "Jenevada", "Vittenbergda", "Parijda", "Amsterdamda", "Jeneva.")
t.B("Kalvin ta’limotining asosiy shiori qaysi?", "«Duo o‘qi va ishla!»", "«Hamma narsa cherkov uchun»", "«Davlat – bu men!»", "«Erkinlik, tenglik, birodarlik»", "«Duo o‘qi va ishla!»")
t.B("Iyezuitlar ordeni qachon ta’sis etilgan?", "1540-yilda", "1517-yilda", "1524-yilda", "1579-yilda", "1540-yil.")
t.B("Iyezuitlar ordenining asoschisi kim?", "Ignatiy Loyola", "Filipp II", "Jan Kalvin", "Tomas Myunser", "Ispan zodagoni Ignatiy Loyola.")
t.B("XVI asr o‘rtalarida Niderland qaysi davlatga qaram edi?", "Ispaniyaga", "Fransiyaga", "Angliyaga", "Germaniyaga", "Ispaniyaga.")
t.B("1572-yilda gollandiya va zelandiya dengizchilari qaysi shaharni egalladi?", "Bril", "Antverpen", "Utrext", "Amsterdam", "Bril shahrini.")
t.B("Ispaniyaga qarshi kurashgan niderland dvoryanlari qanday atalgan?", "gyozlar", "gugenotlar", "iyezuitlar", "puritanlar", "«Gyozlar» – «gadoylar».")
t.B("Shimoliy viloyatlar 1579-yilda qanday hujjat imzolagan?", "«Utrext uniyasi»", "«Vorms edikti»", "«95 tezis»", "«Nant edikti»", "«Utrext uniyasi».")
t.B("Yevropadagi birinchi burjua davlati qaysi?", "Niderland (Gollandiya) Respublikasi", "Angliya", "Fransiya", "Venetsiya", "1609-yil, Niderland Respublikasi.")
t.NAT("Lyuterning 95 tezisi lotinchadan nemis tiliga tarjima qilindi.", "butun Germaniya hayajonga tushdi", "tezislar unutildi", "papa Lyuterni mukofotladi", "Reformatsiya to‘xtadi", "Germaniya hayajonga tushdi.")
t.NAT("1524–1526-yillardagi dehqonlar qo‘zg‘oloni mag‘lubiyatga uchradi.", "ishtirokchilar qattiq jazolanib, Tomas Myunser qatl qilindi", "dehqonlar yer oldi", "katoliklar yengildi", "Myunser imperator bo‘ldi", "Myunser qatl etildi.")
t.NAT("Protestantlar Injilni mustaqil o‘qishga intildi.", "protestant mamlakatlarida savodxonlik oshdi", "savodxonlik kamaydi", "Injil taqiqlandi", "lotin tili kuchaydi", "Savodxonlik oshdi.")
t.NAT("Shimoliy viloyatlar «Utrext uniyasi»ni imzolab, Filipp IIni taxtdan tushirilgan deb e’lon qildi.", "«Birlashgan provinsiyalar» (Gollandiya Respublikasi) davlati paydo bo‘ldi", "Niderland Ispaniyaga to‘liq qo‘shildi", "Filipp II Niderlandga ko‘chdi", "inkvizitsiya kuchaydi", "Gollandiya Respublikasi.")
t.TF("Reformatsiya Yevropada katolik cherkovining yakka hukmronligiga chek qo‘ydi.", True, "To‘g‘ri.")
t.TF("Ispaniya Gollandiya mustaqilligini 1579-yilda tan oldi.", False, "Noto‘g‘ri: 1609-yilda tan oldi.")
t.TF4([("Cherkov marosimlari oddiy odamlarga tushunarsiz lotin tilida o‘tkazilgan.", True), ("Katolik cherkovi taqiqlangan kitoblar ro‘yxatini e’lon qildi.", True),
       ("1565–1566-yillardagi ocharchilik Niderlanddagi harakatni kuchaytirdi.", True), ("Villem van Oranye Ispaniya qirolining vaziri bo‘lgan.", False)],
      "4-noto‘g‘ri: u shimoliy hududlar hukmdori deb e’lon qilingan niderland zodagoni.")
t.MUL([("Protestantlik individualizm rivojlanishiga ko‘maklashdi.", True),
       ("Kontrreformatsiya – katolik cherkovining protestantlarga qarshi choralari.", True),
       ("Reformatsiya natijasida katolik cherkovi kuchayib ketdi.", False)],
      "III noto‘g‘ri: Reformatsiya katolik cherkovining inqirozi davri bo‘ldi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Lyuterning «95 tezisi»", "«Buyuk dehqonlar» urushi boshlandi", "iyezuitlar ordeni ta’sis etildi", "Bril shahri egallandi", "«Utrext uniyasi»", "Ispaniya Gollandiyani tan oldi"],
      "1517 → 1524 → 1540 → 1572 → 1579 → 1609.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Martin Lyuter", "Jan Kalvin", "Ignatiy Loyola", "Tomas Myunser"],
        ["«95 tezis» muallifi", "Jenevada protestantlik oqimi asoschisi", "iyezuitlar ordeni asoschisi", "dehqonlar qo‘zg‘oloni rahbari", "Niderland hukmdori"], 'abcd',
        "Lyuter – 95 tezis; Kalvin – Jeneva; Loyola – iyezuitlar; Myunser – qo‘zg‘olon.")
t.VENN("Reformatsiya", "Kontrreformatsiya",
       [("Lyuterning 95 tezisi", 1), ("milliy cherkovlar tashkil topdi", 1),
        ("iyezuitlar ordeni", 2), ("inkvizitsiya sudlari", 2),
        ("XVI asrdagi diniy kurash", 3)],
       "Ikkalasi XVI asrdagi diniy kurash jarayonlari.")
t.MAPMATCH('europe', ['Vittenberg', 'Vorms', 'Jeneva', 'Gollandiya'],
           ["Martin Lyuter professor bo‘lgan universitet shahri", "Papa Lyuterni sudga chaqirgan shahar", "Jan Kalvin ta’limotiga asos solgan shahar", "1609-yilda tan olingan birinchi burjua respublikasi"],
           "1 – Vittenberg; 2 – Vorms; 3 – Jeneva; 4 – Gollandiya.")
