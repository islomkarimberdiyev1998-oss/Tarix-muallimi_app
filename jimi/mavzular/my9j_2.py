from qlib import Topic, PLACES, REG
TOPICS = {}

# 5-mavzu. Angliyada absolyutizm va burjua inqilobi
t = Topic('y9j5', 9105); TOPICS['y9j5'] = t
t.B("Hokimiyat to‘liq monarx qo‘lida bo‘lgan boshqaruv shakli nima deyiladi?", "absolyutizm (mutlaq monarxiya)", "konstitutsion monarxiya", "respublika", "protektorat", "Absolyutizm.")
t.B("Angliyada absolyutizm qachon shakllangan?", "XVI asrda", "XIV asrda", "XVIII asrda", "XII asrda", "XVI asrda.")
t.B("Cherkov va parlamentni o‘ziga bo‘ysundirgan qirol kim?", "Genrix VIII Tyudor", "Yakov I", "Karl I", "Villem van Oranye", "Genrix VIII Tyudor.")
t.B("Yelizaveta I qachon hokimiyatga kelgan?", "1558-yilda", "1603-yilda", "1640-yilda", "1509-yilda", "1558-yil, 45 yil hukmronlik.")
t.B("Yelizaveta I davrida Angliya qanday nom oldi?", "«Dengizlar malikasi»", "«Dunyo ustaxonasi»", "«Qora qit’a»", "«Yengilmas armada»", "«Dengizlar malikasi».")
t.B("1603-yilda Angliya taxtiga qaysi sulola keldi?", "Styuartlar", "Tyudorlar", "Gannoverliklar", "Vindzorlar", "Styuartlar (Yakov I).")
t.B("Londonda dastlabki birja qachon faoliyat boshlagan?", "1600-yilda", "1640-yilda", "1558-yilda", "1688-yilda", "1600-yil.")
t.B("Amerikadagi birinchi ingliz mustamlakasi qaysi?", "Virjiniya", "Kanada", "Yamayka", "Bengaliya", "Virjiniya.")
t.B("Angliyada kalvinistlar qanday atalgan?", "puritanlar", "lyuteranlar", "gugenotlar", "iyezuitlar", "Puritanlar.")
t.B("Qirol tarafdorlari qanday atalgan?", "kavalerlar", "dumaloq boshlar", "vigilar", "puritanlar", "«Kavalerlar» («otliqlar»).")
t.B("1640-yilda yig‘ilgan parlament qanday nom oldi?", "Uzoq muddatli parlament", "Qisqa parlament", "Lordlar palatasi", "Reyxstag", "Uzoq muddatli parlament.")
t.B("Parlament armiyasidagi otliq askarlarga kim qo‘mondonlik qilgan?", "Oliver Kromvel", "Jon Lilbern", "Karl I", "Villem van Oranye", "Oliver Kromvel.")
t.B("Karl I qachon qatl etilgan?", "1649-yilda", "1640-yilda", "1660-yilda", "1688-yilda", "1649-yil.")
t.B("Angliya qachon respublika deb e’lon qilingan?", "1649-yil 19-mayda", "1640-yilda", "1660-yilda", "1688-yilda", "1649-yil 19-may.")
t.B("«Protektor» so‘zi qanday ma’noni anglatadi?", "homiy, himoyachi", "hukmdor", "qirol", "vazir", "«Homiy», «himoyachi».")
t.B("1660-yilda taxtni kim egalladi?", "Karl II Styuart", "Yakov II", "Villem van Oranye", "Oliver Kromvel", "Karl II Styuart.")
t.B("1688-yilda Angliya taxtiga kim taklif qilindi?", "Villem van Oranye", "Karl II", "Yakov II", "Georg I", "Gollandiya hukmdori Villem van Oranye.")
t.NAT("Ispan floti — «Yengilmas armada» mag‘lubiyatga uchradi.", "Angliya dengizda hukmron bo‘lib oldi", "Ispaniya dengizni egalladi", "ingliz savdosi to‘xtadi", "Angliya mustamlakalaridan ayrildi", "Angliya dengizda hukmron bo‘ldi.")
t.NAT("Karl I parlamentni tarqatib, shaxsiy hukmronlik o‘rnatdi; 1640-yilga kelib xazina bo‘shab qoldi.", "yangi parlament yig‘ilib, inqilob boshlandi", "qirol hokimiyati mustahkamlandi", "Shotlandiya Angliyaga qo‘shildi", "puritanlar yo‘q qilindi", "Inqilob boshlandi.")
t.NAT("Shotlandiya armiyasi va parlament tarafdorlari birlashdi.", "qirol qo‘shini tor-mor etilib, urush parlament g‘alabasi bilan tugadi", "qirol g‘alaba qozondi", "parlament tarqatildi", "Kromvel asir olindi", "Parlament g‘alabasi.")
t.NAT("1688-yilda parlament Yakov IIni taxtdan mahrum qildi.", "Angliyada konstitutsion monarxiya o‘rnatildi («Shonli inqilob»)", "absolyutizm kuchaydi", "katolik dini tiklandi", "respublika e’lon qilindi", "Konstitutsion monarxiya.")
t.TF("Angliya burjua inqilobi dehqonlarni feodal qaramlikdan ozod qilmadi.", True, "To‘g‘ri: inqilob tugallanmay qoldi.")
t.TF("Kromvel armiyasi Irlandiyani ozod qilib, mustaqil davlat tuzdi.", False, "Noto‘g‘ri: Irlandiyaga bostirib kirib, aholining katta qismini qirdi.")
t.TF4([("Parlament tarafdorlari «dumaloq boshlar» deb atalgan.", True), ("1643-yil oxirida hududning 3/4 qismi qirol qo‘lida edi.", True),
       ("Parlament norozilarining ifodachisi Jon Lilbern bo‘ldi.", True), ("Yakov I ingliz emas, fransuz edi.", False)],
      "4-noto‘g‘ri: Yakov I shotlandiyalik edi.")
t.MUL([("Inqilob davrida qirol va yepiskoplarning yerlari musodara qilindi.", True),
       ("Puritanlik inqilobiy harakatning mafkuraviy asosi bo‘ldi.", True),
       ("Kromvel protektoratida qonun chiqarish hokimiyati qirolga qaytarildi.", False)],
      "III noto‘g‘ri: ijro hokimiyati to‘liq protektor qo‘liga o‘tdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Yelizaveta I hokimiyatga keldi", "Styuartlar sulolasi taxtga keldi", "Uzoq muddatli parlament yig‘ildi", "Karl I qatl etildi", "Karl II taxtni egalladi", "«Shonli inqilob»"],
      "1558 → 1603 → 1640 → 1649 → 1660 → 1688.")
t.MATCH("Shaxslarni ular bilan bog‘liq voqealar bilan moslashtiring.", ["Genrix VIII", "Yelizaveta I", "Oliver Kromvel", "Villem van Oranye"],
        ["cherkov va parlamentni bo‘ysundirdi", "45 yil hukmronlik, «Dengizlar malikasi»", "protektorat o‘rnatdi", "1688-yilda taxtga taklif qilindi", "1649-yilda qatl etildi"], 'abcd',
        "Genrix VIII – bo‘ysundirish; Yelizaveta – dengiz qudrati; Kromvel – protektorat; Villem – Shonli inqilob.")
t.VENN("Kavalerlar", "Dumaloq boshlar",
       [("qirol tarafdorlari", 1), ("yirik yer egalari, saroy amaldorlari", 1),
        ("parlament tarafdorlari", 2), ("savdogarlar va yangi dvoryanlar", 2),
        ("1640-yillardagi fuqarolar urushi ishtirokchilari", 3)],
       "Ikkalasi fuqarolar urushining qarama-qarshi tomonlari.")
t.MAPMATCH('britain', ['London', 'Shotlandiya', 'Irlandiya', 'Uels'],
           ["1600-yilda dastlabki birja ochilgan shahar", "1640-yilda Angliyaga qarshi harbiy harakat boshlagan, Yakov I vatani", "Kromvel armiyasi bostirib kirib, aholini qirgan orol", "Genrix VIII davrida qirol hokimiyatini tan olgan hudud"],
           "1 – London; 2 – Shotlandiya; 3 – Irlandiya; 4 – Uels.")

# 6-mavzu. Buyuk Britaniya: imperiya quyoshining porlashi
t = Topic('y9j6', 9106); TOPICS['y9j6'] = t
t.B("1688-yildan keyin Angliya parlamenti qanday palatalardan iborat bo‘lgan?", "Lordlar va Jamoa palatasi", "Senat va Kongress", "Reyxstag va Bundesrat", "Lordlar va Shotlandiya palatasi", "Lordlar palatasi va Jamoa palatasi.")
t.B("Torilar kimlar edi?", "konservatorlar", "liberallar", "luddchilar", "puritanlar", "Tori – konservatorlar.")
t.B("Vigilar kimlar edi?", "liberallar", "konservatorlar", "kavalerlar", "iyezuitlar", "Vigi – liberallar.")
t.B("Angliya va Shotlandiya uniyasi qachon qonunlashtirildi?", "1707-yilda", "1688-yilda", "1716-yilda", "1763-yilda", "1707-yil, «Buyuk Britaniya».")
t.B("1716-yilda parlament vakolat muddati necha yil etib belgilandi?", "olti yil", "uch yil", "to‘rt yil", "besh yil", "Uch yil o‘rniga olti yil.")
t.B("Maxfiy Kengashdan ajralib chiqqan, keyinchalik hukumatga aylangan kollegiya nima?", "Ministrlar Kabineti", "Lordlar palatasi", "Jamoa palatasi", "Protektorat", "Ministrlar Kabineti.")
t.B("Georg I va Georg II qaysi sulolaga mansub?", "Gannoverliklar", "Styuartlar", "Tyudorlar", "Vindzorlar", "Gannoverliklar.")
t.B("Ispan taxti uchun urush qaysi sulh bilan yakunlandi?", "Utrext sulhi", "Vestfaliya sulhi", "Parij sulhi", "Versal sulhi", "Utrext sulhi (1701–1714).")
t.B("XVIII asrdagi Angliya–Fransiya kurashi qanday atalgan?", "«Ikkinchi yuz yillik urush»", "«Yetti yillik urush»", "«Ispan merosi urushi»", "«Gullar urushi»", "«Ikkinchi yuz yillik urush».")
t.B("Inglizlar fransuzlarni Kanadadan qachon butunlay siqib chiqardi?", "1763-yilda", "1707-yilda", "1714-yilda", "1769-yilda", "1763-yil.")
t.B("«Ost Indiya» kompaniyasi XVII asrda Hindistonning qaysi shahrini egallagan?", "Bombey (Mumbay)", "Kalkutta", "Dehli", "Madras", "Bombey.")
t.B("Mashinali ishlab chiqarishga o‘tish nima deyiladi?", "sanoat to‘ntarishi", "agrar inqilob", "narxlar inqilobi", "Reformatsiya", "Sanoat to‘ntarishi.")
t.B("1733-yilda to‘quv dastgohini kim ixtiro qilgan?", "Jon Key", "Jeyms Xargrivs", "Edmund Kartrayt", "Jeyms Uatt", "Jon Key.")
t.B("Jeyms Xargrivs mexanik urchug‘ini qanday atagan?", "«Jenni»", "«Lizi»", "«Meri»", "«Ludd»", "Qizining nomi bilan – «Jenni».")
t.B("To‘quvchilik unumdorligini 40 marta oshirgan dastgoh kimniki?", "Edmund Kartrayt", "Jon Key", "Xeys", "Modsli", "Edmund Kartrayt.")
t.B("Universal bug‘ mashinasini kim yaratgan?", "Jeyms Uatt", "Jeyms Xargrivs", "Kort", "Modsli", "Jeyms Uatt.")
t.B("Tokarlik dastgohini kim yaratgan?", "Modsli", "Kort", "Xeys", "Jon Key", "Modsli.")
t.B("Mashinalarni buzuvchilar harakati qanday nomlangan?", "luddchilik", "puritanlik", "chartizm", "kalvinizm", "Luddchilik (Ned Ludd nomidan).")
t.NAT("Jon Key to‘quv dastgohi to‘qish jarayonini 2 marta tezlashtirdi.", "yigirilgan ip tanqisligi paydo bo‘ldi", "ip ortiqcha bo‘lib qoldi", "to‘quvchilar boyib ketdi", "fabrikalar yopildi", "Ip tanqisligi.")
t.NAT("Jeyms Uatt universal bug‘ mashinasini yaratdi.", "fabrikalarni daryo bo‘ylaridan boshqa joylarda ham qurish imkoniyati paydo bo‘ldi", "fabrikalar faqat daryo bo‘yida qoldi", "suv dvigatellari keng tarqaldi", "mashinalar taqiqlandi", "Fabrikalar har joyda.")
t.NAT("Sanoat to‘ntarishi davrida maoshlar qisqarib, ishsizlik ko‘paydi.", "ishchilar mashinalarni buzuvchi luddchilar harakatini boshladi", "ishchilar boyidi", "mashinalar ko‘paytirildi", "parlament luddchilarni mukofotladi", "Luddchilik.")
t.NAT("Tadbirkorlar luddchilikdan qo‘rqib, parlamentdan himoya talab qildi.", "1769-yilda mashina buzganlik uchun o‘lim jazosi joriy etildi", "mashinalar yo‘q qilindi", "ishchilar maoshi oshirildi", "fabrikalar yopildi", "O‘lim jazosi qonuni.")
t.TF("XVIII asr 60-yillarida Shimoliy Amerikadagi 13 shtat Buyuk Britaniya mustamlakasi edi.", True, "To‘g‘ri.")
t.TF("Sanoat to‘ntarishi dastlab metallurgiyada boshlangan.", False, "Noto‘g‘ri: to‘qimachilikda boshlangan.")
t.TF4([("Utrext sulhi bo‘yicha Angliya Gibraltarni oldi.", True), ("Angliya Yamayka orolini Ispaniyadan protektorat davrida tortib olgan.", True),
       ("Agrar inqilob oqibatida an’anaviy dehqonlar deyarli qolmadi.", True), ("Qirol XVIII asrda parlament aktlariga muntazam «veto» qo‘ygan.", False)],
      "4-noto‘g‘ri: qirol bu huquqni qo‘llamay qo‘ygan.")
t.MUL([("Sanoat to‘ntarishiga agrar inqilob yaratgan bo‘sh ishchi kuchi zamin bo‘ldi.", True),
       ("Metallurg Kort prokatlash stanini ixtiro qildi.", True),
       ("Luddchilar fabrikalar qurilishini qo‘llab-quvvatlagan.", False)],
      "III noto‘g‘ri: ular mashina va dastgohlarni buzgan.")
t.CHR("Ixtirolarni xronologik ketma-ketlikda joylashtiring.", ["Jon Key to‘quv dastgohi", "Xargrivsning «Jenni» urchug‘i", "Xeysning suv charxli mashinasi", "mashina buzganlik uchun o‘lim jazosi qonuni"],
      "1733 → 1765 → 1767 → 1769.")
t.MATCH("Ixtirochilarni ixtirolari bilan moslashtiring.", ["Jeyms Xargrivs", "Edmund Kartrayt", "Jeyms Uatt", "Kort"],
        ["«Jenni» mexanik urchug‘i", "mexanik to‘quv dastgohi", "universal bug‘ mashinasi", "metall prokatlash stani", "tokarlik dastgohi"], 'abcd',
        "Xargrivs – Jenni; Kartrayt – to‘quv dastgohi; Uatt – bug‘ mashinasi; Kort – prokat stani.")
t.VENN("Torilar", "Vigilar",
       [("qirol huquqlarini quvvatlagan", 1), ("konservatorlar", 1),
        ("parlament huquqlarini himoya qilgan", 2), ("islohotlar tarafdori", 2),
        ("parlamentdagi asosiy partiya", 3)],
       "Ikkalasi XVIII asr parlamentidagi asosiy partiyalar.")
t.MAPMATCH('globe', ['Gibraltar', 'Kanada', 'Virjiniya', 'Bengaliya'],
           ["Utrext sulhi bo‘yicha Angliyaga o‘tgan qal’a", "1763-yilda fransuzlar butunlay siqib chiqarilgan hudud", "Shimoliy Amerikadagi 13 ta ingliz mustamlaka-shtatidan biri", "XVIII asr o‘rtalarida inglizlar tortib olgan Hindistonning shimoli-sharqi"],
           "1 – Gibraltar; 2 – Kanada; 3 – Virjiniya; 4 – Bengaliya.")

# 7-mavzu. Fransiyada mutlaq monarxiya
t = Topic('y9j7', 9107); TOPICS['y9j7'] = t
t.B("Lyudovik XIV Fransiyani amalda necha yil boshqargan?", "54 yil", "72 yil", "45 yil", "18 yil", "Amalda 54 yil (rasman 72 yil-u 110 kun).")
t.B("Lyudovik XIV necha yoshida qirol deb e’lon qilingan?", "5 yoshida", "15 yoshida", "1 yoshida", "18 yoshida", "5 yoshida.")
t.B("XVII asr boshida soliqlarni kamaytirib, iqtisodiy o‘sishga erishgan qirol kim?", "Genrix IV", "Lyudovik XIV", "Lyudovik XVI", "Karl I", "Genrix IV.")
t.B("Fransiyada mutlaq monarxiyaning uzil-kesil mustahkamlanishi kimning ministrligi davriga to‘g‘ri keladi?", "kardinal Rishelyo", "Jan Batist Kolber", "Lyudovik XV", "Mirabo", "Kardinal Rishelyo (1624–1642).")
t.B("Lyudovik XIV qachon hokimiyatga kelgan?", "1661-yilda", "1624-yilda", "1715-yilda", "1643-yilda", "1661-yil.")
t.B("Lyudovik XIV ning dastlabki qadami nima bo‘ldi?", "birinchi ministr lavozimini bekor qildi", "parlamentni kengaytirdi", "soliqlarni bekor qildi", "Rishelyoni tayinladi", "Birinchi ministr lavozimini bekor qildi.")
t.B("Lyudovik XIV ni qanday atay boshladilar?", "«Qirol-Quyosh»", "«Dengizlar hukmdori»", "«Buyuk islohotchi»", "«Temir kansler»", "«Qirol-Quyosh».")
t.B("«Davlat — bu men!» degan qirol kim?", "Lyudovik XIV", "Genrix IV", "Lyudovik XVI", "Genrix VIII", "Lyudovik XIV.")
t.B("Fransiyada protestant (kalvinizm) tarafdorlari qanday atalgan?", "gugenotlar", "puritanlar", "lyuteranlar", "yakobinchilar", "Gugenotlar.")
t.B("1650–1710-yillarda Fransiya aholisi qanchaga kamaydi?", "20 mln dan 16–17 mln ga", "30 mln dan 20 mln ga", "16 mln dan 10 mln ga", "20 mln dan 25 mln ga", "20 mln dan 16–17 mln ga.")
t.B("XVII asrda qaysi mamlakat «klassik feodalizmning vatani» bo‘lib qoldi?", "Fransiya", "Angliya", "Gollandiya", "Ispaniya", "Fransiya.")
t.B("Fransiya mustamlaka imperiyasining asoschisi kim?", "Jan Batist Kolber", "Rishelyo", "Lyudovik XIV", "Genrix IV", "Savdo, sanoat va moliya bosh nazoratchisi Kolber.")
t.B("Yetti yillik urush qaysi yillarda bo‘lgan?", "1756–1763-yillarda", "1701–1714-yillarda", "1665–1685-yillarda", "1778–1783-yillarda", "1756–1763.")
t.B("1790-yilda Fransiyada nechta «Jenni» dastgohi bo‘lgan?", "900 ta", "20 mingta", "9 mingta", "90 ta", "900 ta (Angliyada 20 mingdan ko‘p).")
t.B("Fransiya Shimoliy Amerika shtatlari bilan ittifoq shartnomasini qachon tuzdi?", "1778-yilda", "1763-yilda", "1756-yilda", "1789-yilda", "1778-yil.")
t.NAT("Lyudovik XIV birinchi ministr lavozimini bekor qilib, bu ishni o‘zi bajara boshladi.", "xalq noroziligi va nafrati endi qirolning o‘ziga qaratildi", "qirol obro‘si oshdi", "parlament kuchaydi", "burjuaziya hokimiyatga keldi", "Norozilik qirolga qaratildi.")
t.NAT("Fransiyada burjuaziya dvoryanlashdi.", "boyliklar sanoatga emas, unvon, lavozim va feodal mulk sotib olishga sarflandi", "sanoat tez rivojlandi", "feodalizm tugadi", "Fransiya Angliyadan o‘zib ketdi", "Boylik unvonlarga sarflandi.")
t.NAT("Fransiya Yetti yillik urushda muvaffaqiyatsizlikka uchradi.", "Shimoliy Amerika, Hindiston va Afrikadagi mustamlakalaridan ayrildi", "yangi mustamlakalar oldi", "Angliyani yengdi", "Kanadani egalladi", "Mustamlakalardan ayrildi.")
t.NAT("1778-yilda Fransiya Shimoliy Amerika shtatlari bilan ittifoq tuzdi.", "shu yili Fransiya va Angliya o‘rtasida urush boshlandi", "Angliya Fransiyaga yordam berdi", "Amerika Fransiyaga qo‘shildi", "Fransiya mustamlakalarini qaytardi", "Angliya bilan urush.")
t.TF("Atlantika savdosi tufayli Fransiya savdo hajmi bo‘yicha Angliyadan keyin ikkinchi o‘ringa chiqdi.", True, "To‘g‘ri.")
t.TF("Fransiyada ichki bojxona chegaralari to‘liq bekor qilingan edi.", False, "Noto‘g‘ri: ular saqlanib qolib, umumiy bozorga salbiy ta’sir ko‘rsatgan.")
t.TF4([("1780-yillarda metallurgiya korxonalarining yarmidan ko‘pi dvoryanlarga tegishli edi.", True), ("Fransuz kemalari Afrikaga rom va mato olib borib, qullar yuklagan.", True),
       ("Rishelyo hukumati gugenotlarning siyosiy avtonomiyasini yo‘q qildi.", True), ("Lyudovik XIV parlament huquqlarini kengaytirdi.", False)],
      "4-noto‘g‘ri: u parlament huquqlarini keskin qisqartirdi.")
t.MUL([("1665–1685-yillarda Fransiyada toshko‘mir qazib chiqarish boshlandi.", True),
       ("Lyudovik XIV fikricha san’at sulolani ulug‘lashga xizmat qilishi kerak edi.", True),
       ("Fransiya qishloq xo‘jaligi XVII asrda texnologik jihatdan Yevropada eng ilg‘or edi.", False)],
      "III noto‘g‘ri: qishloq xo‘jaligida turg‘unlik ko‘zga tashlanardi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Rishelyo ministr bo‘ldi", "Lyudovik XIV hokimiyatga keldi", "Lyudovik XIV vafot etdi", "Yetti yillik urush boshlandi", "Fransiya–Amerika ittifoqi tuzildi"],
      "1624 → 1661 → 1715 → 1756 → 1778.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Genrix IV", "Rishelyo", "Lyudovik XIV", "Kolber"],
        ["soliqlarni kamaytirib, manufakturalarga sharoit yaratdi", "gugenotlar avtonomiyasini yo‘q qildi", "«Davlat — bu men!»", "mustamlaka imperiyasining asoschisi", "General shtatlarni chaqirdi"], 'abcd',
        "Genrix IV – soliqlar; Rishelyo – gugenotlar; Lyudovik XIV – «Davlat bu men»; Kolber – mustamlakalar.")
t.VENN("Fransiya (XVII–XVIII asr)", "Angliya (XVII–XVIII asr)",
       [("burjuaziyaning dvoryanlashuvi", 1), ("1790-yilda 900 ta «Jenni»", 1),
        ("dvoryanlarning burjualashuvi", 2), ("20 mingdan ortiq «Jenni»", 2),
        ("koksda cho‘yan eritish va bug‘ mashinalari qo‘llanilgan", 3)],
       "Texnologik rivojlanishning yuqori darajasiga faqat Fransiya va Angliya erishgan.")
t.MAPMATCH('globe', ['Fransiya', 'Kanada', 'Hindiston', 'Senegal'],
           ["Lyudovik XIV hukmronlik qilgan mamlakat", "Yetti yillik urushda Fransiya yo‘qotgan Shimoliy Amerika mustamlakalari hududi", "Yetti yillik urushda Fransiya yo‘qotgan Osiyodagi mustamlakalar mamlakati", "Fransuz kemalari rom va mato olib borib, qul yuklagan Afrikaning g‘arbiy qirg‘og‘i"],
           "1 – Fransiya; 2 – Kanada; 3 – Hindiston; 4 – G‘arbiy Afrika (Senegal).")

# 8-mavzu. Fransiya burjua inqilobi
t = Topic('y9j8', 9108); TOPICS['y9j8'] = t
t.B("1788-yilga kelib Fransiya xarajatlari daromadidan necha foizga oshdi?", "20 foizga", "6 foizga", "50 foizga", "10 foizga", "20 foizga.")
t.B("Fransiya jamiyatida birinchi va ikkinchi tabaqa aholining necha foizini tashkil qilgan?", "6 foizini", "20 foizini", "50 foizini", "1 foizini", "6 foizini, soliq to‘lamagan.")
t.B("Birinchi tabaqani kimlar tashkil qilgan?", "ruhoniylar", "dvoryanlar", "dehqonlar", "burjuaziya", "Ruhoniylar.")
t.B("General shtatlar qachon ochilgan?", "1789-yil 5-mayda", "1789-yil 14-iyulda", "1791-yil sentyabrda", "1792-yil 22-sentyabrda", "1789-yil 5-may.")
t.B("General shtatlar necha yildan beri yig‘ilmagan edi?", "175 yildan", "100 yildan", "54 yildan", "300 yildan", "175 yildan beri.")
t.B("Uchinchi tabaqa qarashlarining ifodachisi kim bo‘lgan?", "Onore de Mirabo", "Robespyer", "Danton", "Volter", "Onore de Mirabo.")
t.B("Bastiliya qachon olingan?", "1789-yil 14-iyulda", "1789-yil 5-mayda", "1792-yil 22-sentyabrda", "1794-yil 27-iyulda", "1789-yil 14-iyul.")
t.B("«Inson va fuqaro huquqlari deklaratsiyasi»ning mohiyati qaysi so‘zlarda ifodalangan?", "«Ozodlik, Tenglik, Birodarlik»", "«Davlat — bu men»", "«Vatan xavf ostida!»", "«Duo o‘qi va ishla!»", "«Ozodlik, Tenglik, Birodarlik».")
t.B("Fransiyaning ilk konstitutsiyasi qachon qabul qilingan?", "1791-yil sentyabrda", "1789-yilda", "1795-yil avgustda", "1792-yilda", "1791-yil sentyabr.")
t.B("Qirol tarafdorlari bo‘lgan deputatlar qanday atalgan?", "royalistlar", "jirondachilar", "yakobinchilar", "gugenotlar", "«O‘nglar» yoki royalistlar.")
t.B("Yakobinchilar nima uchun shunday atalgan?", "Avliyo Yakob monastiri kutubxonasida yig‘ilgani uchun", "Jironda departamentidan saylangani uchun", "qirol tarafdori bo‘lgani uchun", "Yakob ismli rahbari bo‘lgani uchun", "Avliyo Yakob monastiri kutubxonasida yig‘ilgani uchun.")
t.B("Konvent respublikani qachon e’lon qildi?", "1792-yil 22-sentyabrda", "1793-yil yanvarda", "1789-yil 14-iyulda", "1795-yil avgustda", "1792-yil 22-sentyabr.")
t.B("Lyudovik XVI qachon qatl qilingan?", "1793-yil yanvarda", "1792-yil sentyabrda", "1794-yil iyulda", "1789-yilda", "1793-yil yanvar.")
t.B("Robespyer qachon qamoqqa olinib, qatl qilingan?", "1794-yil 27-iyulda", "1793-yil yanvarda", "1795-yil avgustda", "1799-yil noyabrda", "1794-yil 27-iyul.")
t.B("1795-yil konstitutsiyasiga ko‘ra ijro hokimiyati kimga topshirildi?", "besh kishilik Direktoriyaga", "uch konsulga", "qirolga", "Konventga", "Besh kishilik Direktoriyaga.")
t.B("Napoleon Bonapart qaysi shaharni olgani uchun yakobinchilar undan qarzdor edi?", "Tulon", "Milan", "Parij", "Valmi", "Tulon.")
t.B("1797-yilda Avstriya Fransiyaning g‘alabasini qayerda tan oldi?", "Kampo-Formioda", "Valmida", "Sen Kluda", "Milanda", "Kampo-Formio.")
t.B("Konsullik nechta kishidan iborat ijroiya hokimiyati edi?", "uch kishidan", "besh kishidan", "bir kishidan", "yetti kishidan", "Uch konsul.")
t.NAT("Oliy ruhoniylar va zodagonlar soliq to‘lashdan bosh tortdi.", "qirol 175 yildan beri yig‘ilmagan General shtatlarni chaqirishga majbur bo‘ldi", "soliqlar bekor qilindi", "qirol taxtdan voz kechdi", "inqilob bostirildi", "General shtatlar chaqirildi.")
t.NAT("1789-yil 14-iyulda olomon Bastiliyaga bostirib kirdi.", "qirol Ta’sis majlisini tan oldi, absolyut monarxiya quladi", "qirol hokimiyati mustahkamlandi", "inqilob bostirildi", "Bastiliya yangi qamoqxonaga aylandi", "Absolyutizm quladi.")
t.NAT("Lyudovik XVI 1793-yilda qatl qilindi.", "Angliya va Ispaniya Fransiyaga qarshi urushga kirdi", "Yevropa Fransiyani tan oldi", "urushlar tugadi", "Avstriya ittifoqchi bo‘ldi", "Yangi urushlar.")
t.NAT("18–19-bryumerda Oqsoqollar va Beshyuzlar kengashi qo‘shin bilan o‘rab olindi.", "Konsullik tasdiqlanib, inqilob o‘z nihoyasiga yetdi", "Direktoriya kuchaydi", "qirollik tiklandi", "yakobinchilar hokimiyatga qaytdi", "Konsullik o‘rnatildi.")
t.TF("Valmi yaqinidagi jangda fransuz qo‘shinlari pruss armiyasi hujumini qaytardi.", True, "To‘g‘ri.")
t.TF("1795-yil konstitutsiyasi umumiy saylov huquqini kengaytirdi.", False, "Noto‘g‘ri: umumiy saylov huquqini bekor qildi.")
t.TF4([("Bastiliya 1791-yilda butunlay vayron qilingan.", True), ("14-iyul Fransiya milliy bayrami sifatida nishonlanadi.", True),
       ("Gilyotina birinchi marta 1792-yilda qo‘llanilgan.", True), ("Jirondachilar o‘ta so‘l oqim bo‘lib, yakobinchilarni qatl ettirgan.", False)],
      "4-noto‘g‘ri: yakobinchilar jirondachi deputatlarni qatl ettirgan.")
t.MUL([("1798-yilda Napoleon 350 kemadagi qo‘shin bilan Misrga yurish qildi.", True),
       ("Inqilob natijasida dehqonlar yer oldi.", True),
       ("Direktoriya xalq orasida katta obro‘ga ega edi.", False)],
      "III noto‘g‘ri: Direktoriya obro‘ga ega emas edi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["General shtatlar ochildi", "Bastiliya olindi", "ilk konstitutsiya qabul qilindi", "respublika e’lon qilindi", "Robespyer qatl qilindi", "Kampo-Formio sulhi"],
      "1789 (may) → 1789 (iyul) → 1791 → 1792 → 1794 → 1797.")
t.MATCH("Siyosiy oqim va organlarni izohi bilan moslashtiring.", ["Royalistlar", "Jirondachilar", "Yakobinchilar", "Direktoriya"],
        ["qirol tarafdorlari", "Jironda departamentidan saylangan so‘llar", "Robespyer boshchiligidagi o‘ta so‘llar", "1795–1799-yillardagi besh kishilik hukumat", "uch kishilik ijroiya hokimiyati"], 'abcd',
        "Royalistlar – qirol tarafdorlari; jirondachilar – Jironda; yakobinchilar – Robespyer; Direktoriya – besh kishi.")
t.VENN("Direktoriya", "Konsullik",
       [("besh kishidan iborat", 1), ("1795–1799-yillar", 1),
        ("uch kishidan iborat", 2), ("Napoleon Bonapart a’zo bo‘lgan", 2),
        ("Fransiya Respublikasi ijroiya hokimiyati", 3)],
       "Ikkalasi respublikaning ijroiya hokimiyati.")
t.MAPMATCH('france', ['Parij', 'Belgiya', 'Valmi', 'Jironda'],
           ["Bastiliya qal’asi joylashgan shahar", "Avstriyaga urush e’lon qilingach, fransuzlar qo‘shin kiritgan hudud", "Fransuzlar pruss armiyasi hujumini qaytargan qishloq", "So‘l deputatlarning ko‘pchiligi saylangan departament"],
           "1 – Parij; 2 – Belgiya; 3 – Valmi; 4 – Jironda.")
