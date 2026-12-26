from qlib import Topic, PLACES, REG
TOPICS = {}

# 13-mavzu. Ma’rifat asri
t = Topic('y9j13', 9113); TOPICS['y9j13'] = t
t.B("XVIII asr Yevropa tarixiga qanday nom bilan kirgan?", "Ma’rifat asri", "Uyg‘onish davri", "Reformatsiya davri", "Sanoat asri", "Ma’rifat asri.")
t.B("Quyidagilardan qaysi biri ingliz ma’rifatparvari?", "Adam Smit", "Volter", "Monteskyo", "Didro", "Adam Smit (qolganlari fransuz).")
t.B("Ma’rifatparvarlar odamlar ongida qanday tushunchani shakllantirdi?", "tabiiy huquq", "ilohiy huquq", "absolyutizm", "kasta tizimi", "«Tabiiy huquq».")
t.B("35 tomlik «Ensiklopediya» Fransiyada qaysi yillarda nashr qilingan?", "1751–1780-yillarda", "1701–1730-yillarda", "1789–1799-yillarda", "1657–1687-yillarda", "1751–1780.")
t.B("«Ensiklopediya»ga necha kishi obuna bo‘lgan?", "4000", "400", "40000", "35", "4000 kishi.")
t.B("Ma’rifat asrida qaysi fan mustaqil fan sifatida paydo bo‘ldi?", "kimyo", "astronomiya", "geometriya", "falsafa", "Kimyo.")
t.B("0 va 1 raqamlari bilan ikkilik sanoq sistemasini tasvirlagan olim kim?", "Gotfrid Vilgelm Leybnis", "Isaak Nyuton", "Leonard Eyler", "X. Gyuygens", "Leybnis.")
t.B("Sonlar nazariyasi va variatsion hisoblashni yaratgan olim kim?", "Leonard Eyler", "Leybnis", "Nyuton", "Gyuygens", "Leonard Eyler.")
t.B("1657-yilda mayatnikli soatni kim kashf qilgan?", "X. Gyuygens", "Nyuton", "Leybnis", "Eyler", "X. Gyuygens.")
t.B("«Robinzon Kruzo»ning muallifi kim?", "Daniel Defo", "Jonatan Svift", "Gyote", "Volter", "Daniel Defo.")
t.B("«Gulliverning sayohati» romanining muallifi kim?", "Jonatan Svift", "Daniel Defo", "Gyote", "Shekspir", "Jonatan Svift.")
t.B("Gyote «Faust» dramasini yaratishga necha yil sarflagan?", "60 yil", "30 yil", "10 yil", "40 yil", "60 yil.")
t.B("«Qirolning birinchi rassomi» deb atalgan, afsonaviy sahnalar ustasi kim?", "Fransua Bushe", "Antuan Vatto", "Rembrandt", "Rafael", "Fransua Bushe.")
t.B("«Qiyin taklif», «Beparvo» asarlari muallifi kim?", "Antuan Vatto", "Fransua Bushe", "Gyote", "Bax", "Antuan Vatto.")
t.B("«Matto bayon etgan buyuk musibat» asarining muallifi kim?", "Iogann Sebastyan Bax", "Motsart", "Betxoven", "Gyote", "I. S. Bax.")
t.B("Motsart qayerda tug‘ilgan?", "Zalsburgda", "Venada", "Milanda", "Berlinda", "Avstriyaning Zalsburg shahrida.")
t.B("Motsartni juda mashhur qilgan opera qaysi?", "«Figaroning uylanishi»", "«Rekviyem»", "«Faust»", "«Qahramonona»", "«Figaroning uylanishi».")
t.B("Betxovenning dastlab Bonapartga bag‘ishlangan simfoniyasi qanday nom oldi?", "«Qahramonona»", "«Oydin»", "«Rekviyem»", "«Buyuk musibat»", "«Qahramonona».")
t.NAT("Ma’rifat asrida ilmiy bilishning universalligiga ishonch kuchaydi.", "sanoat inqilobi boshlanib, texnik kashfiyotlar ko‘paydi", "fan cherkovga bo‘ysundirildi", "kashfiyotlar kamaydi", "diniy dunyoqarash kuchaydi", "Sanoat inqilobi boshlandi.")
t.NAT("Gyuygens mayatnikli soatni kashf qildi.", "avtomatik hisoblash asboblarini yaratish uchun asos yaratildi", "soatlar taqiqlandi", "astronomiya to‘xtadi", "mexanika fani yo‘qoldi", "Avtomatik hisoblash asboblari uchun asos.")
t.NAT("Bonapart o‘zini imperator deb e’lon qildi.", "Betxoven simfoniyani uning nomi bilan bog‘lamay, «Qahramonona» deb atadi", "Betxoven simfoniyani yo‘q qildi", "Betxoven Napoleon saroyiga ko‘chdi", "simfoniya taqiqlandi", "«Qahramonona» nomi berildi.")
t.NAT("Cherkov Baxning musiqasida xudodan qo‘rqish ohanglari yetarli emas deb hisobladi.", "Bax hayotligida mashhur bo‘lmadi", "Bax cherkov rahbari bo‘ldi", "Bax operalari Milanda qo‘yildi", "Bax asarlari darhol mashhur bo‘ldi", "Bax hayotligida mashhur emasdi.")
t.TF("Motsart 14 yoshida Italiyadagi eng obro‘li musiqa akademiyasining akademigi bo‘lgan.", True, "To‘g‘ri.")
t.TF("Ma’rifatparvarlar feodal tartiblarga qarshi inqilobiy kurash usullarini qo‘llab-quvvatlagan.", False, "Noto‘g‘ri: ular inqilobiy usullarga salbiy munosabatda bo‘lgan.")
t.TF4([("Ma’rifat g‘oyalari Rossiya va Shimoliy Amerikaga ham tarqaldi.", True), ("Motsartning so‘nggi asari «Rekviyem».", True),
       ("Betxoven 22 yoshidan Venada yashagan.", True), ("Leybnis butun olam tortishish qonunini kashf etgan.", False)],
      "4-noto‘g‘ri: buni Isaak Nyuton kashf etgan.")
t.MUL([("Jonatan Svift Dublin ibodatxonasi rahbari bo‘lgan.", True),
       ("Ma’rifat davrida cherkov odamlar ongi ustidan nazoratni yo‘qotdi.", True),
       ("Motsart operasi premyerasi 12 yoshida Parijda qo‘yilgan.", False)],
      "III noto‘g‘ri: 12 yoshida yozgan operasining premyerasi Milan teatrida qo‘yilgan.")
t.CHR("Olimlarni tug‘ilgan yili bo‘yicha joylashtiring.", ["Isaak Nyuton", "Gotfrid Leybnis", "Leonard Eyler"],
      "1643 → 1646 → 1707.")
t.MATCH("Asarlarni mualliflari bilan moslashtiring.", ["«Robinzon Kruzo»", "«Gulliverning sayohati»", "«Faust»", "«Figaroning uylanishi»"],
        ["Daniel Defo", "Jonatan Svift", "Gyote", "Motsart", "Betxoven"], 'abcd',
        "Robinzon – Defo; Gulliver – Svift; Faust – Gyote; Figaro – Motsart.")
t.VENN("Motsart", "Betxoven",
       [("Zalsburgda tug‘ilgan", 1), ("«Rekviyem» – so‘nggi asari", 1),
        ("butunlay eshitmay qolgan", 2), ("«Qahramonona» simfoniyasi", 2),
        ("Venada yashab ijod qilgan", 3)],
       "Ikkalasi ham Venada yashagan.")
t.MAPMATCH('europe', ['Zalsburg', 'Vena', 'Dublin', 'Milan'],
           ["Motsart tug‘ilgan Avstriya shahri", "Motsart umrining so‘nggi o‘n yilini, Betxoven 22 yoshidan yashagan shahar", "Jonatan Svift ibodatxona rahbari bo‘lgan Irlandiya shahri", "12 yoshli Motsart operasining premyerasi bo‘lgan teatr shahri"],
           "1 – Zalsburg; 2 – Vena; 3 – Dublin; 4 – Milan.")

# 14-mavzu. Osiyo va Afrika: an’anaviy jamiyatlar
t = Topic('y9j14', 9114); TOPICS['y9j14'] = t
t.B("Yevropa tarix fanida sharqona taraqqiyot shakli qanday ataladi?", "an’anaviy jamiyat", "industrial jamiyat", "axborot jamiyati", "sinfiy jamiyat", "«An’anaviy sivilizatsiya», «an’anaviy jamiyat».")
t.B("G‘arbiy Yevropa va Osiyo sivilizatsiyalari o‘rtasidagi asosiy farq nima edi?", "Osiyoda yerga davlat mulkchiligi saqlanib qolgan", "Osiyoda din yo‘q edi", "Osiyoda shaharlar ko‘p edi", "Osiyoda xususiy mulk ustun edi", "Osiyoda yerning bosh mulkdori davlat edi.")
t.B("Sharq mamlakatlarining G‘arb bilan savdosi umumiy savdoning qancha qismidan oshmagan?", "10–20 foizdan", "50 foizdan", "70 foizdan", "1–2 foizdan", "10–20 foizdan.")
t.B("Sharqdagi ko‘plab innovatsiyalar Yevropada necha yildan keyin paydo bo‘lgan?", "300–500 va hatto 1000 yildan", "10–20 yildan", "50 yildan", "2000 yildan", "300–500, hatto 1000 yil o‘tib.")
t.B("XVI asrda dunyoning eng aholisi ko‘p va boy qismi qaysi sivilizatsiya edi?", "Xitoy-konfutsiylik", "hind", "islom", "yapon", "Xitoy-konfutsiylik sivilizatsiyasi.")
t.B("Sharqda Yevropa dvoryanlariga o‘xshash ritsarlar (samuraylar) bo‘lgan yagona mamlakat qaysi?", "Yaponiya", "Xitoy", "Hindiston", "Koreya", "Yaponiya.")
t.B("Yapon jamiyati rivojlanishini to‘xtatgan rejim qaysi?", "Tokugava rejimi", "Min rejimi", "Boburiylar rejimi", "Safaviylar rejimi", "Tokugava rejimi.")
t.B("Hind sivilizatsiyasida insonning o‘rni nima bilan belgilangan?", "kastaga mansubligi bilan", "boyligi bilan", "bilimi bilan", "diniy e’tiqodi bilan", "Kasta (tabaqa)ga mansubligi bilan.")
t.B("Islom dini nimaga asoslangani uchun keng tarqaldi?", "barcha musulmonlarning tengligiga", "kasta tizimiga", "davlat mulkiga", "konfutsiylikka", "Musulmonlar tengligiga.")
t.B("Afrikadagi eng katta cho‘l qaysi?", "Sahroyi Kabir", "Kalahari", "Gobi", "Namib", "Sahroyi Kabir.")
t.B("Markaziy va Janubiy Afrika jamiyatida bosh rolni kimlar o‘ynagan?", "qabila boshlig‘i, harbiy sarkarda va shaman", "qirol va ruhoniylar", "savdogarlar", "yevropalik gubernatorlar", "Qabila boshlig‘i, sarkarda va shaman.")
t.B("XV asrda qora tanli qullar arab dunyosi va Yevropaga qaysi hudud orqali keltirilgan?", "Sudan", "Misr", "Marokash", "Efiopiya", "Sudan orqali.")
t.B("Insoniyat tarixining uchinchi bosqichi qaysi?", "postindustrial (axborot) jamiyat", "an’anaviy jamiyat", "industrial jamiyat", "agrar jamiyat", "Postindustrial yoki axborot jamiyati.")
t.B("Industrial jamiyatning asosi nima?", "sanoat", "qishloq xo‘jaligi", "axborot", "urf-odatlar", "Sanoat.")
t.B("XVI–XVIII asr o‘rtalarida mavjud bo‘lgan kuchli Sharq imperiyalaridan biri qaysi?", "Safaviylar (Eron)", "Muqaddas Rim imperiyasi", "Ispaniya imperiyasi", "Britaniya imperiyasi", "Xitoy, Usmoniylar, Safaviylar.")
t.NAT("O‘rta asrlarning oxiridan Sharq mamlakatlari «yopiq eshiklar» prinsipiga amal qildi.", "faol tashqi siyosat olib bormay, taraqqiyotda Yevropadan orqada qola boshladi", "Yevropadan o‘zib ketdi", "mustamlakalar egalladi", "savdo kengaydi", "Orqada qolish.")
t.NAT("Yevropaliklar yangi dengiz savdo yo‘llarini ochdi.", "Sharq savdogarlari o‘zlashtirgan eski savdo yo‘llari inqirozga uchradi", "eski yo‘llar gullab-yashnadi", "Sharq boyidi", "Buyuk Ipak yo‘li kengaydi", "Eski yo‘llar inqirozi.")
t.NAT("XV asrda Afrikada urushlar tez-tez yuz berdi.", "Sudan orqali arab dunyosi va Yevropaga qullar sotish boshlandi", "Afrika birlashdi", "Afrika Yevropani bosib oldi", "qullik bekor qilindi", "Qul savdosi boshlandi.")
t.NAT("Osiyo xalqlari imperiyalar zulmidan ozod bo‘lganda harakat qildi.", "an’analarni tiklab, bosqingacha bo‘lgan tartiblarni qaytadan o‘rnatishga intildi", "Yevropa tartiblarini joriy qildi", "kapitalizmga o‘tdi", "mustamlaka bo‘lishni so‘radi", "Eski tartiblarga qaytish.")
t.TF("XVII asr o‘rtalarigacha Sharq harbiy ishda va ishlab chiqarishda Yevropadan oldinda edi.", True, "To‘g‘ri.")
t.TF("Afrika xalqlarida yagona din mavjud bo‘lgan.", False, "Noto‘g‘ri: yagona din bo‘lmagan, xristianlik va islom ham tarqalgan.")
t.TF4([("Yaponiya yozuv tizimini Xitoydan qabul qilgan.", True), ("Sharq davlatlarida harbiy xarajatlar G‘arbnikidan ancha yuqori edi.", True),
       ("Afrikaning shimolida O‘rtayer va Qizil dengiz bo‘yida aholi zich joylashgan.", True), ("Hind sivilizatsiyasida inson o‘z kastasini erkin tanlagan.", False)],
      "4-noto‘g‘ri: holati tug‘ilishi, ota-onasining o‘rni bilan belgilangan.")
t.MUL([("An’anaviy jamiyatlarda din kuchli ta’sirga ega edi.", True),
       ("Nil vodiysida eng qadimgi jahon sivilizatsiyalaridan biri shakllangan.", True),
       ("Sharq an’anaviy jamiyatida shaharlarning iqtisodiy roli juda yuqori edi.", False)],
      "III noto‘g‘ri: jamiyat iqtisodiy hayotida shaharlar roli past edi.")
t.CHR("Jamiyat bosqichlarini ketma-ketlikda joylashtiring.", ["an’anaviy (agrar) jamiyat", "industrial jamiyat", "postindustrial (axborot) jamiyat"],
      "An’anaviy → industrial → postindustrial.")
t.MATCH("Sivilizatsiyalarni xususiyati bilan moslashtiring.", ["Xitoy-konfutsiylik", "Yaponiya", "Hind", "Islom"],
        ["XVI asrda eng aholisi ko‘p va boy", "samuraylar mavjud bo‘lgan yagona Sharq mamlakati", "kastalarga bo‘linish", "musulmonlar tengligiga asoslangan", "qabila boshlig‘i va shaman hukmronligi"], 'abcd',
        "Xitoy – eng boy; Yaponiya – samuraylar; hind – kastalar; islom – tenglik.")
t.VENN("Sharq (an’anaviy jamiyat)", "G‘arb (Yangi davr)",
       [("yerga davlat mulkchiligi", 1), ("asosi – oila", 1),
        ("kapitalistik munosabatlar qaror topdi", 2), ("asosi – alohida shaxs", 2),
        ("XVII–XVIII asrlarda o‘zaro ta’sir kuchaydi", 3)],
       "Bu davrda ikki dunyo tizimi o‘rtasida muloqot va o‘zaro ta’sir kuchaydi.")
t.MAPMATCH('globe', ['Xitoy', 'Yaponiya', 'Hindiston', 'Sudan'],
           ["XVI asrda dunyoning eng aholisi ko‘p va boy mamlakati (konfutsiylik)", "Samuraylar mavjud bo‘lgan, Tokugava rejimi o‘rnatilgan mamlakat", "Jamiyati kastalarga bo‘lingan mamlakat", "XV asrda qullar arab dunyosi va Yevropaga olib o‘tilgan hudud"],
           "1 – Xitoy; 2 – Yaponiya; 3 – Hindiston; 4 – Sudan.")

# 15-mavzu. Xitoy: yuksalish va inqiroz orasida
t = Topic('y9j15', 9115); TOPICS['y9j15'] = t
t.B("Minlar sulolasi qaysi yillarda hukmronlik qilgan?", "1368–1644-yillarda", "1644–1911-yillarda", "1526–1857-yillarda", "1603–1868-yillarda", "1368–1644.")
t.B("XVI asr oxirida Amur daryosidan janubda qaysi qabilalar ittifoqi paydo bo‘ldi?", "manchjurlar", "mo‘g‘ullar", "koreyslar", "uyg‘urlar", "Manchjurlar.")
t.B("1636-yilda o‘zini xon deb atagan manchjurlar sardori kim?", "Abaxay", "Shunchji", "Van Yanmin", "Li Shi Chjen", "Abaxay.")
t.B("«Chin» («Sin») so‘zi qanday ma’noni anglatadi?", "sof, toza", "buyuk", "osmon", "shimol", "«Sof», «toza».")
t.B("1644-yilda Pekinga kirib, Xitoy imperatori deb e’lon qilingan chin hukmdori kim?", "Shunchji", "Abaxay", "Kansi", "Van Yanmin", "Shunchji.")
t.B("Chin sulolasi Xitoyda qachongacha hukmronlik qilgan?", "1911-yilgacha", "1644-yilgacha", "1800-yilgacha", "1949-yilgacha", "1911-yilgacha.")
t.B("Xitoyda dehqonlar ijara haqi sifatida hosilning qancha qismini berardi?", "50 foizini", "10 foizini", "30 foizini", "80 foizini", "50 foizini.")
t.B("XVI asrdan Xitoyda soliqlar nima bilan to‘lana boshladi?", "kumush tanga bilan", "sholi bilan", "ipak bilan", "oltin bilan", "Kumush tanga bilan.")
t.B("Xitoyda provinsiyalarni boshqargan oliy tabaqa zodagonlari qanday atalgan?", "mandarinlar", "samuraylar", "kasiklar", "rojalar", "Mandarinlar (port. mandar – boshqarmoq).")
t.B("XVIII asr oxirida Xitoyda qancha aholi yashagan?", "300 mln", "100 mln", "36 mln", "1 mlrd", "300 mln.")
t.B("XVIII asr o‘rtalarida yevropaliklar bilan savdoga ruxsat berilgan yagona shahar qaysi?", "Guanchjou", "Pekin", "Nankin", "Shanxay", "Guanchjou.")
t.B("1900 ga yaqin dori haqida farmakopeya asarini yozgan shifokor kim?", "Li Shi Chjen", "Su Insin", "Syuy Guansi", "Van Yanmin", "Li Shi Chjen.")
t.B("1637-yilda paydo bo‘lgan texnik ensiklopediyaning muallifi kim?", "Su Insin", "Li Shi Chjen", "Syuy Guansi", "Abaxay", "Su Insin.")
t.B("«Qishloq xo‘jaligi ensiklopediyasi»ni yaratgan amaldor kim?", "Syuy Guansi", "Su Insin", "Van Yanmin", "Li Shi Chjen", "Syuy Guansi.")
t.B("Konfutsiylikni yangicha sharhlay boshlagan minlar davri olimi kim?", "Van Yanmin", "Syuy Guansi", "Su Insin", "Shunchji", "Van Yanmin.")
t.B("Xitoylik ruhoniyning Hindistonga safari tasvirlangan roman qaysi?", "«G‘arbga sayohat»", "«Nal va Daman»", "«Faust»", "«Pekin operasi»", "«G‘arbga sayohat».")
t.B("Pekin operasi qaysi teatr turi asosida shakllangan?", "kunsyuy", "kabuki", "no", "kathakali", "Kunsyuy.")
t.NAT("XVII asr boshida islohotchilar Pekinda hokimiyatni egalladi, ammo saroy asilzodalari qarshilik qildi.", "islohotchilar hokimiyatdan chetlatilib, ko‘pchiligi qatag‘on qilindi", "islohotlar to‘liq amalga oshdi", "minlar sulolasi mustahkamlandi", "dehqonlar yer oldi", "Islohotchilar qatag‘on qilindi.")
t.NAT("1639–1644-yillarda Xitoyda dehqonlar qo‘zg‘oloni avj oldi, qo‘zg‘olonchilar Pekinni egalladi.", "bu chinlarga yordam berib, 1644-yilda ular Pekinga kirdi", "minlar kuchaydi", "manchjurlar orqaga chekindi", "Xitoy respublikaga aylandi", "Chinlar Pekinni egalladi.")
t.NAT("Yevropaliklar Xitoyga afyun olib kelib, missionerlar xristianlikni yoya boshladi.", "Xitoy hukumati Guanchjoudan boshqa shaharlarda savdoni taqiqlab, izolatsiya siyosatini yuritdi", "Xitoy savdoni to‘liq ochdi", "Xitoy xristianlikni qabul qildi", "afyun savdosi qonuniylashdi", "Izolatsiya siyosati.")
t.NAT("Manchjurlar Xitoyni bosib olib, chin hokimiyati o‘rnatildi.", "kapitalistik munosabatlar va texnik taraqqiyot sur’atlari susaydi", "Xitoy texnikada Yevropadan o‘zib ketdi", "sanoat inqilobi boshlandi", "Xitoy mustamlakalarga ega bo‘ldi", "Taraqqiyot susaydi.")
t.TF("Manchjurlar va xitoyliklar o‘rtasida nikoh taqiqlangan edi.", True, "To‘g‘ri.")
t.TF("XVII asrda golland kemalari Tayvan orollarining bir qismini egallab oldi.", True, "To‘g‘ri.")
t.TF4([("Chinlar Koreya, Vyetnam va Koshg‘arni bo‘ysundirdi.", True), ("Minlar davrida Tasviriy san’at akademiyasi qayta tiklandi.", True),
       ("Yevropaliklar Xitoydan ipak va chinni olib ketgan.", True), ("XVIII asrda Rossiya va Xitoy o‘rtasida raqobat bo‘lmagan.", False)],
      "4-noto‘g‘ri: raqobat aloqalar o‘rnatishga yo‘l qo‘ymay, qurolli to‘qnashuvlarga olib keldi.")
t.MUL([("Xitoy dehqonlari sholi ekishning uyali usulidan foydalangan.", True),
       ("Xitoy XVIII asr oxirigacha iqtisodiy jihatdan eng qudratli davlatlardan biri bo‘lib qoldi.", True),
       ("Xitoyda yer egaligining faqat bitta – xususiy turi mavjud edi.", False)],
      "III noto‘g‘ri: davlat va xususiy yer egaligi mavjud edi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["minlar sulolasi hokimiyatga keldi", "Abaxay o‘zini xon deb e’lon qildi", "Su Insinning texnik ensiklopediyasi", "chinlar Pekinga kirdi", "chin sulolasi hukmronligi tugadi"],
      "1368 → 1636 → 1637 → 1644 → 1911.")
t.MATCH("Xitoylik olim va ijodkorlarni asarlari bilan moslashtiring.", ["Li Shi Chjen", "Su Insin", "Syuy Guansi", "Van Yanmin"],
        ["1900 ga yaqin dori haqida farmakopeya", "«Osmon yaratgan va mehnat bilan olinadigan oziq-ovqat...» texnik ensiklopediyasi", "«Qishloq xo‘jaligi ensiklopediyasi»", "konfutsiylikni yangicha sharhlash", "«G‘arbga sayohat» romani"], 'abcd',
        "Li Shi Chjen – farmakopeya; Su Insin – texnik ensiklopediya; Syuy Guansi – qishloq xo‘jaligi; Van Yanmin – konfutsiylik.")
t.VENN("Minlar sulolasi", "Chinlar sulolasi",
       [("1368-yilda hokimiyatga kelgan", 1), ("Tasviriy san’at akademiyasini tikladi", 1),
        ("manchjurlar sulolasi", 2), ("Tayvanni egallab, 1911-yilgacha hukmronlik qildi", 2),
        ("Xitoyni boshqargan sulola", 3)],
       "Ikkalasi Xitoyni boshqargan sulolalar.")
t.MAPMATCH('fareast', ['Manchjuriya', 'Pekin', 'Tayvan', 'Guanchjou'],
           ["Amur daryosidan janubda manchjur qabilalari ittifoqi paydo bo‘lgan hudud", "1644-yilda chinlar kirib kelgan poytaxt", "Golland kemalari bir qismini egallagan, keyin chinlar bo‘ysundirgan orol", "XVIII asr o‘rtalarida yevropaliklar bilan savdo qilishga ruxsat berilgan yagona shahar"],
           "1 – Manchjuriya; 2 – Pekin; 3 – Tayvan; 4 – Guanchjou.")

# 16-mavzu. Hindiston Boburiylar imperiyasi davrida
t = Topic('y9j16', 9116); TOPICS['y9j16'] = t
t.B("XVI asr 20-yillarida Dehlida hokimiyatda kim bo‘lgan?", "sulton Ibrohim", "Akbarshoh", "Humoyunshoh", "Nodirshoh", "Sulton Ibrohim.")
t.B("Hindistonga yurishdan oldin Bobur qayerda hukmdor edi?", "Kobulda", "Samarqandda", "Hirotda", "Qandahorda", "Kobulda.")
t.B("Panipat jangi qachon bo‘lgan?", "1526-yil 21-aprelda", "1527-yil 13-martda", "1530-yilda", "1556-yilda", "1526-yil 21-aprel.")
t.B("1526-yilda Bobur qo‘shini necha kishidan iborat edi?", "20 ming", "100 ming", "5 ming", "50 ming", "20 ming.")
t.B("G‘arb tarixchilari Bobur asos solgan davlatni qanday atashadi?", "«Buyuk Mo‘g‘ullar imperiyasi»", "«Dehli sultonligi»", "«Temuriylar imperiyasi»", "«Hind imperiyasi»", "«Buyuk Mo‘g‘ullar imperiyasi».")
t.B("Bobur qachon vafot etgan?", "1530-yilda", "1526-yilda", "1556-yilda", "1540-yilda", "1530-yil.")
t.B("1540–1555-yillarda hokimiyat qaysi urug‘ afg‘on feodallari qo‘lida bo‘lgan?", "Sur", "Lodi", "Bahmaniy", "Rajput", "Sur urug‘i.")
t.B("Akbarshoh necha yoshida taxtga kelgan?", "13 yoshida", "18 yoshida", "5 yoshida", "21 yoshida", "13 yoshida, 1556-yil.")
t.B("Akbarshoh musulmon bo‘lmaganlardan olinadigan qaysi soliqni bekor qildi?", "jizya", "xiroj", "zakot", "ushr", "Jizya.")
t.B("Akbarshohning islohotlarini yo‘qqa chiqargan o‘g‘li kim?", "Jahongirshoh", "Shohjahon", "Avrangzeb", "Humoyunshoh", "Jahongirshoh.")
t.B("Imperiya qudratining eng cho‘qqisiga kimning davrida yetdi?", "Shohjahon", "Akbarshoh", "Avrangzeb", "Jahongirshoh", "Shohjahon (1628–1657).")
t.B("Jizyani qaytadan tiklagan mutaassib hukmdor kim?", "Avrangzeb", "Akbarshoh", "Shohjahon", "Humoyunshoh", "Shoh Avrangzeb.")
t.B("1739-yilda Dehlini talagan Eron shohi kim?", "Nodirshoh", "Abbos I", "Ismoil I", "Karimxon", "Nodirshoh.")
t.B("Angliyaning «Ost Indiya» kompaniyasi qaysi yillarda faoliyat yuritgan?", "1600–1858-yillarda", "1526–1857-yillarda", "1757–1947-yillarda", "1498–1600-yillarda", "1600–1858.")
t.B("Inglizlar Bengaliyani qachon bosib oldi?", "1757-yilda", "1739-yilda", "1600-yilda", "1858-yilda", "1757-yil.")
t.B("Inglizlar mahalliy aholidan yollagan askarlar qanday atalgan?", "sipohiylar", "samuraylar", "rojalar", "kreollar", "Sipohiylar.")
t.B("Gregori va Leybnisdan oldin kashfiyot qilgan hind matematigi kim?", "Nilakanta", "Abul Fazl", "Bedil", "Abul Fayziy", "Nilakanta.")
t.B("«Nal va Daman» poemasining muallifi kim?", "Abul Fayziy", "Abul Fazl", "Bedil", "Bobur", "Abul Fayziy.")
t.B("Toj Mahalni kim, kimga bag‘ishlab qurdirgan?", "Shohjahon – Mumtoz Mahalga", "Akbarshoh – onasiga", "Avrangzeb – otasiga", "Bobur – Humoyunga", "Shohjahon – Mumtoz Mahalga.")
t.NAT("Sulton Ibrohim siyosatidan norozi saroy a’yonlari Boburni taxtga taklif qildi.", "Bobur 1526-yilda Panipatda Ibrohimni yengib, Dehlini egalladi", "Bobur taklifni rad etdi", "Ibrohim Kobulni egalladi", "Hindiston birlashib Boburga qarshi turdi", "Panipat g‘alabasi.")
t.NAT("Akbarshoh diniy murosasozlik siyosati yuritib, jizyani bekor qildi.", "musulmon feodallar va diniy mutaassiblar uni dinsizlikda aybladi", "barcha feodallar uni qo‘llab-quvvatladi", "imperiya parchalanib ketdi", "inglizlar Dehlini egalladi", "Mutaassiblar noroziligi.")
t.NAT("Avrangzeb jizyani tiklab, hindlar soliqlarini ikki hissaga oshirdi va ibodatxonalarni buzdirdi.", "imperiyaning turli chekkalarida boburiylarga qarshi harakatlar boshlandi", "imperiya mustahkamlandi", "hindlar islomni qabul qildi", "savdo gullab-yashnadi", "Qarshi harakatlar boshlandi.")
t.NAT("Inglizlar sanoatda ilg‘or edi va ulkan sipohiy qo‘shinlariga ega bo‘ldi.", "Hindiston asosan hindlarning o‘z qo‘llari bilan zabt etildi", "inglizlar Hindistondan chiqib ketdi", "boburiylar inglizlarni yengdi", "Hindiston mustaqil bo‘ldi", "Hindlar qo‘li bilan zabt etildi.")
t.TF("Akbarshoh butun imperiya uchun bir xil o‘lchov birliklari tizimi va taqvim joriy qildi.", True, "To‘g‘ri.")
t.TF("Humoyunshoh Boburdan keyin taxtni muvaffaqiyatli saqlab, 1556-yilgacha uzluksiz hukmronlik qildi.", False, "Noto‘g‘ri: u Eronga qochib, 15 yil hokimiyat afg‘onlar qo‘lida bo‘lgan.")
t.TF4([("XVII asrda hind shaharlarida aholining 15–20 foizi yashagan.", True), ("Suratda yevropaliklarnikiga o‘xshash kemalar qurilgan.", True),
       ("Toj Mahalning balandligi 74 metr.", True), ("Mirzo Abdulqodir Bedil XV asrda yashagan.", False)],
      "4-noto‘g‘ri: Bedil 1644–1721-yillarda yashagan.")
t.MUL([("Bengaliyaning nozik paxta matolari juda mashhur edi.", True),
       ("Hind plastik xirurgiyasi Yevropaga nisbatan ancha ilg‘or edi.", True),
       ("Portugallar XVI asrda butun Hindiston ichkarisini egallab oldi.", False)],
      "III noto‘g‘ri: ular faqat Malabar qirg‘oqlaridagi bazalarni egalladi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Panipat jangi", "Bobur vafot etdi", "Akbarshoh taxtga keldi", "Jahongirshoh taxtga keldi", "Nodirshoh Dehlini taladi", "inglizlar Bengaliyani bosib oldi"],
      "1526 → 1530 → 1556 → 1605 → 1739 → 1757.")
t.MATCH("Boburiylarni hukmronligidagi voqealar bilan moslashtiring.", ["Bobur", "Akbarshoh", "Shohjahon", "Avrangzeb"],
        ["Panipat jangida g‘alaba", "jizyani bekor qilgan islohotchi", "Toj Mahalni qurdirgan", "jizyani qayta tiklagan", "Eronga qochib ketgan"], 'abcd',
        "Bobur – Panipat; Akbarshoh – jizyani bekor qildi; Shohjahon – Toj Mahal; Avrangzeb – jizyani tikladi.")
t.VENN("Akbarshoh", "Avrangzeb",
       [("diniy murosasozlik siyosati", 1), ("jizyani bekor qildi", 1),
        ("mutaassib dindor", 2), ("hind ibodatxonalarini buzdirdi", 2),
        ("Boburiylar sulolasi hukmdori", 3)],
       "Ikkalasi Boburiylar sulolasi vakillari.")
t.MAPMATCH('india', ['Kobul', 'Panipat', 'Agra', 'Surat'],
           ["Bobur Hindistonga yurishdan oldin hukmdor bo‘lgan shahar", "1526-yilda sulton Ibrohim tor-mor qilingan jang joyi", "Oq marmardan Toj Mahal qurilgan shahar", "Yevropaliklarnikiga o‘xshash kemalar qurilgan port shahar"],
           "1 – Kobul; 2 – Panipat; 3 – Agra; 4 – Surat.")
