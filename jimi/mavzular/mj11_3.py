from qlib import Topic
TOPICS = {}

# 10-mavzu. 1991–2017-yillarda AQSH
t = Topic('e11j10', 11210); TOPICS['e11j10'] = t
t.B("1990-yillar boshida AQSH iqtisodiyotida qanday holat kuzatildi?", "qisqa muddatli retsessiya", "Buyuk depressiya", "giperinflyatsiya", "uzoq muddatli tanazzul", "Qisqa muddatli retsessiya; 1992-yil bahoridan o‘sish tiklandi.")
t.B("1992-yilgi prezidentlik saylovida respublikachi Jorj Bush kimga yutqazdi?", "yosh demokrat Bill Klintonga", "Barak Obamaga", "Donald Trampga", "Hillari Klintonga", "Bill Klintonga.")
t.B("1994-yilgi oraliq saylovlarda qaysi partiya qaqshatqich mag‘lubiyatga uchradi?", "Demokratik partiya", "Respublikachilar partiyasi", "Leyboristlar partiyasi", "«Yashillar»", "Demokratlar; ikkala palatada respublikachilar ko‘pchilikni oldi.")
t.B("B. Klinton ikkinchi marta qaysi saylovda g‘alaba qozondi?", "1996-yilgi", "1994-yilgi", "2000-yilgi", "1992-yilgi", "1996-yilda.")
t.B("B. Klinton davrida AQSHni ijtimoiy davlatga aylantirish siyosati qanday nom oldi?", "«yangi iqtisodiy falsafa»", "«yangi kurs»", "«reyganomika»", "«tetcherizm»", "«Yangi iqtisodiy falsafa».")
t.B("1990-yillarning boshlari AQSHda qaysi g‘oyaning tantanasi davri bo‘ldi?", "neokonservatizm", "multikulturalizm", "sotsializm", "proteksionizm", "Neokonservatizm.")
t.B("2008-yilgi saylovda AQSHning 44-prezidenti etib kim saylandi?", "Barak Obama", "Jorj Bush", "Donald Tramp", "Bill Klinton", "Barak Obama.")
t.B("Barak Obamaga qaysi yili tinchlik yo‘nalishida Nobel mukofoti berildi?", "2009-yilda", "2008-yilda", "2012-yilda", "2016-yilda", "2009-yilda.")
t.B("2016-yilgi prezidentlik saylovida demokratlar partiyasidan qaysi nomzod yutqazdi?", "Hillari Klinton", "Barak Obama", "Jozef Bayden", "Bill Klinton", "Hillari Klinton; Donald Tramp saylandi.")
t.B("2001-yil 11-sentyabrda samolyotlar Nyu-Yorkdagi qaysi binolarga borib urildi?", "Jahon savdo markaziga", "Ozodlik haykaliga", "BMT binosiga", "Oq uyga", "Nyu-Yorkdagi Jahon savdo markazi; Vashingtonda – Mudofaa vazirligi.")
t.B("2001-yil 11-sentyabrdagi terroristik hujumlarda necha kishi halok bo‘ldi?", "3000 dan ortiq", "300 ga yaqin", "30 mingdan ortiq", "100 ga yaqin", "3000 dan ortiq.")
t.B("2007–2008-yillarda AQSHning qaysi sektorida inqiroz boshlanib, 2009-yilga kelib global retsessiyaga aylandi?", "moliya sektorida", "qishloq xo‘jaligida", "harbiy sanoatda", "avtomobilsozlikda", "Moliya sektori.")
t.B("2009-yilda dunyoda ishsizlar soni qanchaga yetdi?", "200 millionga yaqin", "20 millionga yaqin", "2 milliardga yaqin", "50 millionga yaqin", "200 millionga yaqin.")
t.B("Iroqda Saddam Husayn rejimi ag‘darilgach, Suriyadagi kurashda qaysi terroristik guruh vujudga keldi?", "«ISHID»", "«Al-Qoida»", "«Tolibon»", "«Hamas»", "«ISHID».")
t.NAT("Kichik Jorj Bushning ikkinchi muddatida AQSH moliyaviy inqirozni boshdan kechirdi.", "2008-yilgi saylovda demokrat Barak Obama prezident etib saylandi", "respublikachilar g‘alabasi mustahkamlandi", "Bush uchinchi muddatga saylandi", "Klinton qaytib keldi", "Obama saylandi.")
t.NAT("Obamaning ikkinchi muddatida Iroq va Suriyadagi vaziyat og‘irlashib, terroristik xavf kuchaydi.", "ma’muriyat obro‘si tushib, 2016-yilda demokratlar nomzodi yutqazdi", "Obama uchinchi muddatga saylandi", "AQSH NATOdan chiqdi", "terrorizm butunlay yo‘qoldi", "2016-yilda Tramp saylandi.")
t.NAT("2001-yil 11-sentyabr fojiasi sodir bo‘ldi.", "AQSH hukmron doiralari siyosati ko‘p jihatdan o‘zgardi", "AQSH tashqi siyosatdan butunlay voz kechdi", "AQSH BMTdan chiqdi", "AQSH qurolsizlandi", "Siyosat o‘zgardi.")
t.TF("Barak Obama 2009–2017-yillarda prezident bo‘lgan yagona qora tanli prezidentdir.", True, "To‘g‘ri.")
t.TF("1994-yilgi oraliq saylovlarda demokratlar har ikkala palatada ko‘pchilik o‘rinni egalladi.", False, "Noto‘g‘ri: ko‘pchilikni respublikachilar egalladi.")
t.TF4([("B. Klinton ma’muriyati ijtimoiy sohani siyosatining ustuvor yo‘nalishi deb e’lon qildi.", True),
       ("Obama prezidentligining birinchi davrida ekstremizm va terrorizmga qarshi kurash ustuvor yo‘nalish bo‘ldi.", True),
       ("2017-yil noyabrda Tramp Xitoyga tashrifi davomida yirik savdo va investitsiya kelishuvlariga erishdi.", True),
       ("2007–2008-yillardagi moliyaviy inqirozni miqyosi bo‘yicha hech bir inqiroz bilan tenglashtirib bo‘lmaydi.", False)],
      "4 – noto‘g‘ri: uni faqat 1930-yillardagi Buyuk depressiya bilan tenglashtirish mumkin.")
t.MUL([("1789-yildan buyon AQSHda 47 nafar siyosatchi prezident bo‘lgan.", True),
       ("Pauell doktrinasini «sovuq urush» tugashi munosabati bilan general Pauell taklif qilgan.", True),
       ("Retsessiya – iqtisodiyotda ishlab chiqarishning keskin va halokatli qulashidir.", False)],
      "III noto‘g‘ri: retsessiya – nisbatan mo‘tadil, unchalik xavfli bo‘lmagan pasayish.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Bill Klinton birinchi marta prezident etib saylandi", "demokratlar oraliq saylovlarda mag‘lub bo‘ldi", "Klinton ikkinchi marta saylandi", "Nyu-York va Vashingtonda terroristik aktlar", "Barak Obama prezident etib saylandi", "Donald Tramp prezident etib saylandi"],
      "1992 → 1994 → 1996 → 2001 → 2008 → 2016.")
t.VENN("Bill Klinton", "Barak Obama",
       [("«yangi iqtisodiy falsafa» siyosati", 1), ("1992-yilda Jorj Bushni yengan", 1),
        ("2009-yilda Nobel tinchlik mukofotini olgan", 2), ("AQSHning 44-prezidenti", 2),
        ("Demokratik partiya vakili", 3)],
       "Klinton – yangi iqtisodiy falsafa, 1992; Obama – Nobel, 44-prezident; ikkalasi demokrat.")
t.MAPN('usa_e', ['Nyu-York', 'Vashington', 'Boston', 'Filadelfiya'],
       "2001-yil 11-sentyabrda Mudofaa vazirligi binosiga samolyot urilgan shahar xaritada qaysi raqamda?",
       "2 – Vashington; 1 – Nyu-York (Jahon savdo markazi).", ask_idx=1)

# 11-mavzu. 1991–2017-yillarda Germaniya
t = Topic('e11j11', 11211); TOPICS['e11j11'] = t
t.B("Yagona Germaniya davlati tashkil topganligi qachon e’lon qilindi?", "1990-yil 3-oktyabrda", "1989-yil 9-noyabrda", "1991-yil 8-dekabrda", "1994-yilda", "1990-yil 3-oktyabr.")
t.B("Birlashgandan keyin GDRda bozor mexanizmlarini joriy qilish asosan kim tomonidan moliyalashtirildi?", "GFR tomonidan", "AQSH tomonidan", "SSSR tomonidan", "YI byudjetidan", "GFR tomonidan.")
t.B("1994-yilgi saylovda qaysi koalitsiyaning pozitsiyasi mustahkamlandi?", "xristian-demokratlar va liberallar", "sotsial-demokratlar va «Yashillar»", "kommunistlar va sotsialistlar", "faqat «Yashillar»", "XDI va liberallar.")
t.B("1990-yillarda Germaniyada qaysi partiya yetakchi muxolifatchi partiya bo‘lib qolaverdi?", "Germaniya sotsial-demokratik partiyasi (GSDP)", "Xristian-demokratik ittifoqi", "«Yashillar»", "Liberallar", "GSDP.")
t.B("1998-yilgi parlament saylovida g‘alaba qozongan partiyadan qaysi kansler hukumatni boshqardi?", "Gerxard Shryoder", "Angela Merkel", "Gelmut Kol", "Olaf Shols", "GSDP – Gerxard Shryoder.")
t.B("Atrof-muhitni muhofaza qilish tarafdorlari va patsifistlardan tuzilgan partiya qanday ataladi?", "«Yashillar»", "Liberallar", "Xristian-sotsial ittifoqi", "Milliy front", "«Yashillar».")
t.B("Germaniya va Avstriyada hukumat rahbari qanday ataladi?", "kansler", "bosh vazir", "prezident", "kantsler-imperator", "Kansler.")
t.B("XXI asr boshida Germaniya YIM hajmi bo‘yicha dunyoda nechanchi o‘rinni egalladi?", "uchinchi", "birinchi", "beshinchi", "o‘ninchi", "Uchinchi o‘rin.")
t.B("2005-yil noyabrda Germaniya kansleri etib kim saylandi?", "Angela Merkel", "Gerxard Shryoder", "Olaf Shols", "Fridrix Mers", "Angela Merkel – birinchi ayol va eng yosh kansler.")
t.B("2007–2009-yillardagi inqirozdan keyin Germaniyaning iqtisodiy o‘sish sur’ati qachon oldingi ko‘rsatkichga yetdi?", "2014-yilga kelib", "2009-yildayoq", "2010-yilda", "2017-yilda", "2014-yilga kelib.")
t.B("2015-yil oxirida Merkel obro‘sining pasayishiga nima sabab bo‘ldi?", "Suriya va boshqa mamlakatlardan kelayotgan qochoqlar muammosi", "moliyaviy inqiroz", "Ikki Germaniyaning birlashishi", "Breksit", "Qochoqlar muammosi.")
t.B("2017-yil sentyabrdagi parlament saylovida Merkel boshchiligidagi koalitsiya necha foiz ovoz oldi?", "33%", "50%", "25%", "45%", "33% – Merkel kansler lavozimini saqlab qoldi.")
t.B("XDI qisqartmasi nimani bildiradi?", "Xristian-demokratik ittifoqi", "Xalq demokratik ittifoqi", "Xristian-sotsial ittifoqi", "Xalqaro demokratik institut", "Xristian-demokratik ittifoqi.")
t.NAT("Ikki Germaniya birlashdi.", "GDRdagi iqtisodiy qoloqlikni bartaraf qilish vazifasi keskin qo‘yildi", "GFR iqtisodiyoti qulab tushdi", "Germaniya NATOdan chiqdi", "ishsizlik butunlay yo‘qoldi", "GDR qoloqligini bartaraf etish vazifasi.")
t.NAT("2005-yilda bir qator hududiy saylovlarda hukmron partiya mag‘lubiyatga uchradi.", "kansler Shryoder navbatdan tashqari parlament saylovini e’lon qildi", "Shryoder umrbod kansler bo‘ldi", "parlament tarqatib yuborilmadi", "Germaniya YIdan chiqdi", "Navbatdan tashqari saylov e’lon qilindi.")
t.NAT("2014-yilda Rossiya Qrimni qo‘shib oldi.", "Germaniya qat’iy pozitsiyani egallab, Rossiyaga qarshi sanksiyalar e’lon qildi", "Germaniya Qrimni tan oldi", "Germaniya Rossiya bilan ittifoq tuzdi", "Germaniya NATOdan chiqdi", "Sanksiyalar e’lon qilindi.")
t.TF("1990-yillar birinchi yarmida Germaniyada ishsizlik darajasi tarixda misli ko‘rilmagan ko‘rsatkichga yetdi.", True, "To‘g‘ri.")
t.TF("Angela Merkel Germaniya sotsial-demokratik partiyasi yetakchisi edi.", False, "Noto‘g‘ri: u XDI yetakchisi edi.")
t.TF4([("Shryoder hukumati islohotlarining maqsadi ishsizlikni kamaytirish edi.", True),
       ("Merkel federativ tizimni isloh qilish va byurokratiyaga qarshi kurash dasturini e’lon qildi.", True),
       ("2005-yil sentyabrdagi saylovda bir partiya mutlaq ustunlikka erishdi.", False),
       ("Germaniya Yevropada eng kuchli iqtisodiy imkoniyatlarga ega.", True)],
      "3 – noto‘g‘ri: birorta partiya mutlaq ustunlikka erisha olmadi.")
t.MUL([("Germaniyada kuchli ijtimoiy siyosat olib borildi.", True),
       ("2007–2009-yillardagi inqiroz Germaniya iqtisodiga katta zarar yetkazdi.", True),
       ("«Yashillar» partiyasi atom energiyasidan foydalanishni kengaytirish tarafdori.", False)],
      "III noto‘g‘ri: «Yashillar» atom energiyasidan foydalanishga qarshi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["yagona Germaniya davlati e’lon qilindi", "xristian-demokratlar va liberallar koalitsiyasi mustahkamlandi", "GSDP parlament saylovida g‘olib chiqdi", "Angela Merkel kansler etib saylandi", "Rossiyaga qarshi sanksiyalar e’lon qilindi", "Merkel koalitsiyasi 33% ovoz oldi"],
      "1990 → 1994 → 1998 → 2005 → 2014 → 2017.")
t.VENN("Gerxard Shryoder", "Angela Merkel",
       [("GSDP vakili", 1), ("navbatdan tashqari saylov e’lon qilgan", 1),
        ("birinchi ayol kansler", 2), ("XDI yetakchisi", 2),
        ("Germaniya Federativ Respublikasi kansleri", 3)],
       "Shryoder – GSDP, 2005-yil saylovi; Merkel – birinchi ayol, XDI; ikkalasi kansler.")
t.MAPN('europe', ['Bonn', 'Berlin', 'Parij', 'Vena'],
       "Dunyodagi eng katta hayvonot bog‘i joylashgan Germaniya poytaxti xaritada qaysi raqamda?",
       "2 – Berlin.", ask_idx=1)

# 12-mavzu. 1991–2017-yillarda Buyuk Britaniya
t = Topic('e11j12', 11212); TOPICS['e11j12'] = t
t.B("1990-yillarning birinchi yarmida Buyuk Britaniya iqtisodiyoti qanday davrni boshdan kechirdi?", "uzoq muddatli retsessiya", "jadal o‘sish", "Buyuk depressiya", "industrializatsiya", "Uzoq muddatli retsessiya, yuqori inflyatsiya.")
t.B("M. Tetcher davridagi neokonservatizm kursini davom ettirgan bosh vazir kim?", "Jon Meyjor", "Entoni Bler", "Gordon Braun", "Devid Kemeron", "Jon Meyjor.")
t.B("1997-yilgi parlament saylovlarida qaysi partiya g‘olib chiqdi?", "Leyboristlar partiyasi", "Konservatorlar partiyasi", "Liberal-demokratlar", "Shotlandiya milliy partiyasi", "Leyboristlar; hukumat boshlig‘i – Entoni Bler.")
t.B("E. Bler kabineti faoliyatining asosiy yo‘nalishi nima edi?", "konstitutsion islohot", "harbiy islohot", "mustamlakalarni kengaytirish", "monarxiyani bekor qilish", "Konstitutsion islohot: Shotlandiya va Uelsga avtonomiya.")
t.B("Shotlandiya va Uels milliy assambleyalariga saylovlar qachon o‘tkazildi?", "1999-yilda", "1997-yilda", "2001-yilda", "2014-yilda", "1999-yilda.")
t.B("Buyuk Britaniya qaysi yili Iroqqa qarshi koalitsiyada AQSHning asosiy ittifoqchisiga aylandi?", "2003-yilda", "2001-yilda", "2005-yilda", "1999-yilda", "2003-yilda.")
t.B("Blerning Iroq siyosatidan norozi bo‘lib iste’foga chiqqan tashqi ishlar vaziri kim?", "Robin Kuk", "Gordon Braun", "Devid Kemeron", "Boris Jonson", "Robin Kuk.")
t.B("2005-yilda Londonda sodir etilgan terroristik aktlar uchun javobgarlikni qaysi tashkilot o‘z zimmasiga oldi?", "«Al-Qoida»", "«ISHID»", "«Hamas»", "«Tolibon»", "«Al-Qoida».")
t.B("2007-yilda Bler iste’foga chiqqach bosh vazir lavozimini kim egalladi?", "Gordon Braun", "Devid Kemeron", "Tereza Mey", "Jon Meyjor", "Gordon Braun.")
t.B("2010-yilgi saylovdan keyin bosh vazir bo‘lgan konservatorlar yetakchisi kim?", "Devid Kemeron", "Tereza Mey", "Gordon Braun", "Boris Jonson", "Devid Kemeron.")
t.B("2014-yil sentyabrda qaysi hududda Buyuk Britaniyadan ajralib chiqish bo‘yicha referendum o‘tkazildi?", "Shotlandiyada", "Uelsda", "Shimoliy Irlandiyada", "Londonda", "Shotlandiyada; 45% mustaqillik uchun ovoz berdi.")
t.B("2016-yilgi referendumdan keyin iste’foga chiqqan Kemeron o‘rniga bosh vazir bo‘lgan kim?", "Tereza Mey", "Boris Jonson", "Gordon Braun", "Rishi Sunak", "Tereza Mey.")
t.B("«Breksit» atamasi nimani anglatadi?", "Buyuk Britaniyaning Yevropa Ittifoqidan chiqishi", "Britaniya imperiyasining tugatilishi", "Shotlandiyaning mustaqilligi", "Britaniya va Fransiya tunneli", "Britain + exit.")
t.B("Ichki bozorni chet el raqobatidan himoya qilishga qaratilgan siyosat qanday ataladi?", "proteksionizm", "multikulturalizm", "neokonservatizm", "globallashuv", "Proteksionizm.")
t.NAT("Jon Meyjor «tetcherizm»dan uzoqlashib, mustaqil kursini ishlab chiqa olmadi.", "Leyboristlar partiyasi 1997-yilgi saylovlarda g‘olib chiqdi", "konservatorlar obro‘si oshdi", "Meyjor umrbod bosh vazir bo‘ldi", "Breksit amalga oshdi", "1997-yil – leyboristlar g‘alabasi.")
t.NAT("2008-yilda jahon moliyaviy inqirozi boshlandi, Braun bank tizimini saqlab qolishga harakat qildi.", "Gordon Braunning reytingi oshdi", "Braun darhol iste’foga chiqdi", "Buyuk Britaniya YIdan chiqdi", "bank tizimi butunlay qulab tushdi", "Braun reytingi oshdi.")
t.NAT("2016-yilgi referendumda aholining 50% dan ko‘pi YIdan chiqish uchun ovoz berdi.", "bosh vazir D. Kemeron iste’foga chiqdi", "Kemeron uchinchi muddatga saylandi", "Shotlandiya mustaqil bo‘ldi", "referendum bekor qilindi", "Kemeron iste’foga chiqdi.")
t.TF("Bler hukumati tashqi siyosatdagi barcha masalalarda AQSHning eng yaqin hamkori bo‘ldi.", True, "To‘g‘ri.")
t.TF("Gordon Braun tashqi savdoda proteksionizm siyosati tarafdori edi.", False, "Noto‘g‘ri: u proteksionizmga qarshi, globallashuv tarafdori edi.")
t.TF4([("XXI asr boshida Buyuk Britaniyada ishsizlik va inflyatsiya so‘nggi o‘n yillikdagi eng past darajada bo‘ldi.", True),
       ("2005-yilgi saylovda E. Bler uchinchi muddatga bosh vazir etib saylandi.", True),
       ("Bler hukumati sog‘liqni saqlashga davlat xarajatlarini keskin oshirdi.", False),
       ("XX asrning ikkinchi yarmida Britaniya mustamlaka imperiyasi to‘liq tugatildi.", True)],
      "3 – noto‘g‘ri: sog‘liqni saqlash, pensiya, ta’limga davlat xarajatlari qisqartirildi.")
t.MUL([("Kemeron hukumati davrida YIMga nisbatan byudjet tanqisligi qisqardi.", True),
       ("Ko‘pchilik inglizlar Iroqdagi urushga qarshi edi.", True),
       ("2010-yilgi parlament saylovida leyboristlar g‘alaba qozondi.", False)],
      "III noto‘g‘ri: 2010-yilda konservatorlar g‘alaba qozondi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["Leyboristlar parlament saylovida g‘alaba qozondi", "Shotlandiya va Uels assambleyalariga saylovlar o‘tkazildi", "Buyuk Britaniya Iroqqa qarshi koalitsiyaga qo‘shildi", "Gordon Braun bosh vazir bo‘ldi", "Shotlandiyada mustaqillik referendumi o‘tkazildi", "YIdan chiqish bo‘yicha referendum o‘tkazildi"],
      "1997 → 1999 → 2003 → 2007 → 2014 → 2016.")
t.VENN("Entoni Bler", "Devid Kemeron",
       [("Leyboristlar partiyasi yetakchisi", 1), ("2003-yilda Iroqqa qarshi koalitsiyada qatnashgan", 1),
        ("Konservatorlar partiyasi yetakchisi", 2), ("2016-yilgi referendumdan keyin iste’foga chiqqan", 2),
        ("Buyuk Britaniya bosh vaziri bo‘lgan", 3)],
       "Bler – leyborist, Iroq; Kemeron – konservator, 2016; ikkalasi bosh vazir.")
t.MAPN('britain', ['London', 'Shotlandiya', 'Uels', 'Irlandiya'],
       "2014-yil sentyabrda Buyuk Britaniyadan ajralib chiqish bo‘yicha referendum o‘tkazilgan hudud xaritada qaysi raqamda?",
       "2 – Shotlandiya.", ask_idx=1)

# 13-mavzu. 1991–2017-yillarda Fransiya
t = Topic('e11j13', 11213); TOPICS['e11j13'] = t
t.B("Fransuz sotsialistik partiyasi (FSP) yetakchisi Fransua Mitteran davrida iqtisodiy o‘sish qanday bo‘ldi?", "juda past", "juda yuqori", "o‘rtacha va barqaror", "rekord darajada", "Juda past; 1993-yilda ishlab chiqarish qisqardi.")
t.B("1993-yilgi Milliy majlis saylovida qaysi kuchlar mutlaq ko‘pchilikka ega bo‘ldi?", "o‘ng kuchlar", "so‘l kuchlar", "kommunistlar", "«Yashillar»", "O‘ng kuchlar.")
t.B("1995-yilgi prezidentlik saylovida kim g‘olib chiqdi?", "Jak Shirak", "Fransua Mitteran", "Nikola Sarkozi", "Fransua Olland", "Jak Shirak.")
t.B("Jak Shirak tashqi siyosatda Fransiyaga qanday rolni qaytarishni maqsad qildi?", "YI «yetakchisi» va dunyo uchun «erk mayog‘i» rolini", "mustamlaka imperiyasi rolini", "NATO yetakchisi rolini", "neytral davlat rolini", "YI yetakchisi va «erk mayog‘i».")
t.B("La-Mansh bo‘g‘ozi ostidan o‘tgan temiryo‘l tunneli (Yevrotunnel) qachon ochildi?", "1994-yil mayda", "1987-yilda", "1802-yilda", "2002-yilda", "1994-yil may.")
t.B("Yevrotunnel qaysi davlat bilan hamkorlikda qurilgan?", "Angliya", "Germaniya", "Belgiya", "Ispaniya", "Angliya bilan.")
t.B("Yevrotunnel orqali Parijdan Londongacha qancha vaqtda yetib borish mumkin?", "2 soat-u 15 daqiqada", "45 daqiqada", "5 soatda", "8 soatda", "2 soat 15 daqiqa.")
t.B("2007-yilda Fransiya prezidenti etib kim saylandi?", "Nikola Sarkozi", "Jak Shirak", "Fransua Olland", "Emmanuel Makron", "Nikola Sarkozi.")
t.B("Nikola Sarkozi qaysi partiya yetakchisi edi?", "«Xalq harakati uchun ittifoq»", "Fransuz sotsialistik partiyasi", "Milliy front", "«Olg‘a!» harakati", "O‘ng konservativ «Xalq harakati uchun ittifoq».")
t.B("2012-yilgi saylovda Fransiya prezidenti etib saylangan FSP lideri kim?", "Fransua Olland", "Nikola Sarkozi", "Jak Shirak", "Marin Le Pen", "Fransua Olland.")
t.B("2015-yil noyabrda Parijda sodir etilgan terroristik akt oqibatida qancha kishi halok bo‘ldi?", "yuzdan ortiq", "o‘ndan ortiq", "mingdan ortiq", "uch mingdan ortiq", "Yuzdan ortiq; uch yuzdan ko‘p yaralangan.")
t.B("2017-yilgi prezidentlik saylovida qaysi harakat vakili g‘alaba qozondi?", "«Olg‘a!» harakati vakili Emmanuel Makron", "Milliy front vakili Marin Le Pen", "FSP vakili Fransua Olland", "Nikola Sarkozi", "Emmanuel Makron.")
t.B("2017-yilgi saylovda ilk bor ikkinchi turga chiqqan Milliy front vakili kim?", "Marin Le Pen", "Nikola Sarkozi", "Jak Shirak", "Fransua Olland", "Marin Le Pen, qariyb 34% ovoz.")
t.B("Madaniyatlar xilma-xilligini saqlab qolishga yo‘naltirilgan siyosat qanday ataladi?", "multikulturalizm", "proteksionizm", "neokonservatizm", "postindustrializm", "Multikulturalizm.")
t.NAT("Sharqiy Yevropada kommunistik rejimlar quladi, SSSR va Yugoslaviya tarqaldi.", "sotsialistik qadriyatlar tizimi obro‘sizlanib, Fransiyada sotsialistlar obro‘si tushdi", "Fransiyada kommunistlar hokimiyatga keldi", "Mitteran obro‘si oshdi", "Fransiya NATOdan chiqdi", "Sotsialistlar obro‘si tushdi.")
t.NAT("Ilmiy-texnik inqilob shiddat bilan rivojlandi.", "Fransiya qiyofasi o‘zgarib, metallurgiya va ko‘mir qazib chiqarish asta-sekin inqirozga yuz tutdi", "ko‘mir sanoati keskin o‘sdi", "temiryo‘llar qurilishi to‘xtadi", "Fransiya agrar mamlakatga aylandi", "Postindustrial jamiyat shakllandi.")
t.NAT("Migrantlar soni ko‘payib, terrorizm xavfi kuchaydi.", "o‘ng Milliy front partiyasining obro‘si ortib bordi", "Milliy front tarqatib yuborildi", "Fransiya YIdan chiqdi", "multikulturalizm siyosati kuchaydi", "Milliy front obro‘si oshdi.")
t.TF("F. Olland 2017-yilgi prezidentlik sayloviga o‘z nomzodini qo‘ymadi.", True, "To‘g‘ri.")
t.TF("1993-yilgi mag‘lubiyatdan keyin so‘l kuchlar tezda tanazzuldan chiqib oldi.", False, "Noto‘g‘ri: so‘l kuchlar uzoq vaqt tanazzuldan chiqa olmadi.")
t.TF4([("1996-yildan Fransiyada YIMning o‘sish sur’ati va shaxsiy iste’mol hajmi oshdi.", True),
       ("Fransiyada soatiga 250–300 km tezlik bilan yuradigan temiryo‘llar tarmog‘i qurildi.", True),
       ("2007–2009-yillardagi jahon moliyaviy inqirozi Fransiyaga deyarli ta’sir qilmadi.", False),
       ("Fransiyada 2200 dan ortiq masjid faoliyat yuritadi.", True)],
      "3 – noto‘g‘ri: inqiroz Fransiya iqtisodiga katta salbiy ta’sir ko‘rsatdi.")
t.MUL([("Yevrotunnel qurish g‘oyasi 1802-yilda taklif etilgan.", True),
       ("Nyu-Yorkdagi Ozodlik haykalini fransuz haykaltaroshi Ogyust Bartoldi yaratgan.", True),
       ("Emmanuel Makron Buyuk Britaniya bilan birgalikda YIni tark etish tarafdori.", False)],
      "III noto‘g‘ri: Makron Germaniya bilan hamkorlikda YIni mustahkamlash tarafdori.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.",
      ["o‘ng kuchlar Milliy majlis saylovida g‘alaba qozondi", "Yevrotunnel ochildi", "Jak Shirak prezident etib saylandi", "Nikola Sarkozi prezident etib saylandi", "Fransua Olland prezident etib saylandi", "Emmanuel Makron prezident etib saylandi"],
      "1993 → 1994 → 1995 → 2007 → 2012 → 2017.")
t.VENN("Fransua Mitteran", "Fransua Olland",
       [("davrida 1993-yilda ishlab chiqarish qisqargan", 1), ("o‘ng kuchlarning 1993-yilgi g‘alabasidan oldin prezident bo‘lgan", 1),
        ("2012-yilda prezident etib saylangan", 2), ("2017-yilgi saylovga nomzodini qo‘ymagan", 2),
        ("Fransuz sotsialistik partiyasi vakili", 3)],
       "Mitteran – 1993-yil; Olland – 2012, 2017; ikkalasi FSP.")
t.MAPN('france', ['Parij', 'Lion', 'Marsel', 'Tuluza'],
       "2015-yil noyabrda terroristik akt sodir etilgan, Yevrotunnel orqali Londonga bog‘langan shahar xaritada qaysi raqamda?",
       "1 – Parij.", ask_idx=0)
