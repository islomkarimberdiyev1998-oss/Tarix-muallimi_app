from qlib import Topic, PLACES, REG
TOPICS = {}

# 28-mavzu. Barqaror rivojlanish va etno-ijtimoiy muammolar
t = Topic('y11j28', 11128); TOPICS['y11j28'] = t
t.B("Atrof-muhitni himoya qilish va barqaror taraqqiyot bo‘yicha konferensiya 1992-yilda qayerda o‘tkazildi?", "Rio de Janeyroda", "Parijda", "Nyu-Yorkda", "Jenevada", "Rio de Janeyro (Braziliya).")
t.B("Rio de Janeyro konferensiyasida dunyoning yetakchi mamlakatlari qanday majburiyat oldi?", "ozon qatlamini yemiruvchi moddalar chiqarishni kamaytirish va to‘xtatish", "yadro qurolini ko‘paytirish", "neft qazishni oshirish", "AES qurishni taqiqlash", "Ozon qatlamini yemiruvchi moddalarni kamaytirish.")
t.B("Buyuk Britaniyada jamoa palatasiga ilk bor to‘rt nafar etnik ozchilik vakili qachon saylandi?", "1987-yilda", "1992-yilda", "2008-yilda", "1965-yilda", "1987-yilda.")
t.B("Nyu-York shahri meri bo‘lgan qora tanli siyosatchi kim?", "Devid Dinkins", "Barak Obama", "Jorj Floyd", "Sodiq Omonxon", "Devid Dinkins.")
t.B("Kelib chiqishi belujlardan bo‘lgan London meri kim?", "Sodiq Omonxon", "Rishi Sunak", "Devid Dinkins", "Kir Starmer", "Sodiq Omonxon.")
t.B("Kelib chiqishi panjoblik Buyuk Britaniya bosh vaziri kim?", "Rishi Sunak", "Sodiq Omonxon", "Boris Jonson", "Kir Starmer", "Rishi Sunak.")
t.B("«Black Lives Matter» tashkiloti qachon paydo bo‘ldi?", "2013-yilda", "2014-yilda", "2020-yilda", "2015-yilda", "2013-yilda, AQSHda.")
t.B("«Black Lives Matter» qanday ma’noni anglatadi?", "«Qora tanlilar hayoti ahamiyatli»", "«Hamma teng»", "«Ozodlik uchun»", "«Adolat va taraqqiyot»", "«Qora tanlilar hayoti ahamiyatli».")
t.B("2020-yilda qaysi shaharda Jorj Floyd politsiyachilar tomonidan o‘ldirildi?", "Minneapolisda", "Nyu-Yorkda", "Baltimorda", "Richmondda", "Minneapolisda.")
t.B("Ommaviy noroziliklar paytida Richmond va Baltimorda kimning haykallari ag‘darildi?", "Xristofor Kolumb", "Avraam Linkoln", "Jorj Vashington", "Martin Lyuter King", "Xristofor Kolumb.")
t.B("2015-yilda irqchilik hamon dolzarb muammo ekanligini tan olgan AQSH prezidenti kim?", "B. Obama", "J. Bush", "D. Tramp", "B. Klinton", "Barak Obama.")
t.B("Jahonda aholisi 1 milliondan oshiq nechta davlat bor?", "164 ta", "193 ta", "64 ta", "17 ta", "164 ta (yarmidan kamrog‘i bir millatli).")
t.B("SSSRda milliy-hududiy chegaralanish qachon o‘tkazilgan?", "1920-yillarda", "1940-yillarda", "1991-yilda", "1950-yillarda", "1920-yillarda.")
t.B("BMTning barqaror rivojlanish global dasturi nechta maqsaddan iborat?", "17 ta", "10 ta", "8 ta", "25 ta", "17 maqsad.")
t.B("Irqlarning teng emasligi, «oliy» irqlarning «past» irqlar ustidan hukmronligi haqidagi qarash nima?", "irqchilik", "populizm", "ekstremizm", "globallashuv", "Irqchilik.")
t.B("Qaysi sohada mavjud barcha imkoniyatlar va vositalar yig‘indisi nima deyiladi?", "potensial", "institutsional o‘zgarish", "paritet", "unifikatsiya", "Potensial.")
t.NAT("SSSRda 1920-yillarda respublikalar chegarasi etnik omilni yaxshi inobatga olmagan holda belgilangan.", "SSSR qulagandan so‘ng Kavkazorti va Markaziy Osiyoda etnoslararo mojaro o‘choqlari paydo bo‘ldi", "barcha xalqlar o‘z respublikasida yashadi", "etnik muammolar butunlay yo‘qoldi", "SSSR yanada mustahkamlandi", "Etnoslararo mojarolar.")
t.NAT("2014-yilda AQSHda ikki nafar afroamerikalik o‘ldirildi.", "«Black Lives Matter» tashkiloti juda faollashib ketdi", "tashkilot tarqatildi", "irqchilik butunlay yo‘qoldi", "AQSHda qullik tiklandi", "Tashkilot faollashdi.")
t.NAT("2020-yilda Minneapolisda Jorj Floyd politsiyachilar tomonidan o‘ldirildi.", "butun dunyoda «Black Lives Matter» norozilik namoyishlari bo‘lib o‘tdi", "AQSHda politsiya tarqatildi", "hech qanday norozilik bo‘lmadi", "Obama iste’foga chiqdi", "Butun dunyoda namoyishlar.")
t.NAT("Sanoat energiya va resurslar sarfini kamaytiruvchi yuqori texnologiyalarga asoslangan tizimga o‘tkazilmoqda.", "sivilizatsiya zimmasiga tushayotgan yuk ancha kamayishi mumkin", "tabiat yanada ko‘proq ifloslanadi", "yonilg‘i sarfi keskin oshadi", "resurslar tezroq tugaydi", "Yuk kamayadi.")
t.TF("1980-yillar oxirida harbiy nifoqlarning yarmidan ko‘pi davlat ichkarisidagi etnoslararo kelishmovchiliklar edi.", True, "To‘g‘ri.")
t.TF("Jahondagi davlatlarning aksariyati bir millatli davlatlardir.", False, "Noto‘g‘ri: aholisi 1 mln dan oshiq 164 davlatning yarmidan kamrog‘i bir millatli.")
t.TF4([("Barak Husayn Obama afroamerikalik AQSH prezidenti bo‘lgan.", True), ("Kasaba uyushmalarida etnik ozchilik manfaatlarini ifoda etuvchi bo‘limlar paydo bo‘ldi.", True),
       ("O‘zbekistonda turli millatlarning tinch-totuv yashash an’anasi shakllangan.", True), ("Irqiy kamsitishga qarshi qonunlar faqat Osiyo mamlakatlarida qabul qilingan.", False)],
      "4-noto‘g‘ri: dastlab sobiq SSSR, AQSH va G‘arbiy Yevropada joriy etilgan.")
t.MUL([("BMT dasturida qashshoqlik va ochlikka barham berish ustuvor masala.", True),
       ("BMT dasturida gender tenglik va toza suv bilan ta’minlash ham bor.", True),
       ("XX asr oxirida etno-ijtimoiy muammolar faqat boy davlatlarda uchraydi.", False)],
      "III noto‘g‘ri: katta moddiy resurslarga ega bo‘lmagan davlatlar ham ular bilan to‘qnashdi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["SSSRda milliy-hududiy chegaralanish", "Britaniya jamoa palatasiga 4 etnik ozchilik vakili saylandi", "Rio de Janeyro konferensiyasi", "«Black Lives Matter» paydo bo‘ldi", "Jorj Floyd voqeasi"],
      "1920-yillar → 1987 → 1992 → 2013 → 2020.")
t.MATCH("Shaxslarni lavozimlari bilan moslashtiring.", ["Devid Dinkins", "Barak Husayn Obama", "Sodiq Omonxon", "Rishi Sunak"],
        ["Nyu-York shahri meri", "AQSH prezidenti", "London shahri meri", "Buyuk Britaniya bosh vaziri", "Fransiya prezidenti"], 'abcd',
        "Dinkins – Nyu-York meri; Obama – AQSH prezidenti; Omonxon – London meri; Sunak – bosh vazir.")
t.VENN("Barqaror rivojlanish", "Irqchilikka qarshi kurash",
       [("ozon qatlamini yemiruvchi moddalarni kamaytirish", 1), ("Rio de Janeyro konferensiyasi (1992)", 1),
        ("«Black Lives Matter» harakati", 2), ("etnik ozchilik teng huquqlarini ta’minlovchi qonunlar", 2),
        ("BMTning 17 maqsadli global dasturida aks etgan", 3)],
       "Ikkala muammo ham BMT dasturida aks etgan (tengsizlikni qisqartirish, ekologiya).")
t.MAPN('globe', ['Rio-de-Janeyro', 'London', 'Nyu-York', 'Minneapolis'], "1992-yilda atrof-muhitni himoya qilish va barqaror taraqqiyot bo‘yicha konferensiya o‘tkazilgan shahar xaritada qaysi raqamda?",
       "Rio de Janeyro.")

# 29-mavzu. Ilmiy-texnik taraqqiyot: ilm-fan, adabiyot, san'at
t = Topic('y11j29', 11129); TOPICS['y11j29'] = t
t.B("Ilmiy-texnik inqilob jahonning ilg‘or mamlakatlarini qaysi bosqichga olib chiqdi?", "postindustrial davrga", "industrial davrga", "agrar davrga", "feodal davrga", "Postindustrial davrga.")
t.B("Axborot va yangi texnologiyalar rivoji natijasida shakllanayotgan jamiyat olimlar tomonidan qanday ataladi?", "«axborot jamiyati»", "«iste’mol jamiyati»", "«agrar jamiyat»", "«fuqarolik jamiyati»", "«Axborot jamiyati».")
t.B("XX asrda qora chechak, ispan grippi, o‘lat, vabo kabi kasalliklar nechaga yaqin kishining o‘limiga sabab bo‘ldi?", "1 milliardga yaqin", "100 millionga yaqin", "10 millionga yaqin", "5 milliardga yaqin", "1 milliardga yaqin.")
t.B("XX asr oxirida qanday yangi yuqumli kasallik paydo bo‘ldi?", "OITS", "o‘lat", "vabo", "qora chechak", "OITS.")
t.B("XXI asrning birinchi choragida eng keng tarqalgan pandemiya qaysi?", "«COVID-19»", "ispan grippi", "o‘lat", "bezgak", "«COVID-19» (2019-yilda boshlangan).")
t.B("Yuqumli kasalliklarga qarshi emlashda qo‘llaniladigan vosita nima?", "vaksina", "antibiotik", "vitamin", "sintetik material", "Vaksina.")
t.B("Alohida ta’lim ehtiyojlarini hisobga olib, barcha o‘quvchilar uchun teng sharoit yaratadigan ta’lim nima?", "inklyuziv ta’lim", "masofaviy ta’lim", "oliy ta’lim", "kasbiy ta’lim", "Inklyuziv ta’lim.")
t.B("«Shamol ortidan yugurib» romani muallifi kim?", "Xolid Husayniy", "Paulo Koelyo", "Yuy Xua", "Orxan Pamuk", "Asli afg‘onistonlik amerikalik yozuvchi Xolid Husayniy.")
t.B("«Alkimyogar» romanini yozgan braziliyalik yozuvchi kim?", "Paulo Koelyo", "Xolid Husayniy", "Yuy Xua", "Gabriel Garsia Markes", "Paulo Koelyo.")
t.B("«Yashamoq» romanini yozgan xitoylik yozuvchi kim?", "Yuy Xua", "Paulo Koelyo", "Xolid Husayniy", "Lu Sin", "Yuy Xua.")
t.B("Quyidagilardan qaysi biri Xolid Husayniy asari?", "«Ming quyosh shu’lasi»", "«Alkimyogar»", "«Yashamoq»", "«Yuz yillik yolg‘izlik»", "«Ming quyosh shu’lasi» (shuningdek «Tog‘lar ham sado berdi»).")
t.B("Ommaviy o‘quvchiga mo‘ljallangan, aniq andozalar asosida yozilgan asarlar qanday ataladi?", "ommaviy adabiyot", "klassik adabiyot", "folklor", "realizm", "Ommaviy adabiyot.")
t.B("G‘ayritabiiy kuchlarga moyillik, mistikaga asoslangan qarash nima?", "mistitsizm", "irratsionalizm", "realizm", "ratsionalizm", "Mistitsizm.")
t.B("Voqelikni bilishda ongning imkoniyatini rad etuvchi yoki cheklovchi qarash nima?", "irratsionalizm", "mistitsizm", "ratsionalizm", "pragmatizm", "Irratsionalizm.")
t.NAT("Juda ko‘plab kasalliklarga qarshi vaksinalar yaratildi.", "XX asrda tarixda birinchi bor yuqumli kasalliklar o‘limning asosiy sababi bo‘lmay qoldi", "yuqumli kasalliklar ko‘paydi", "tibbiyot rivojlanmadi", "OITS butunlay yo‘qoldi", "Yuqumli kasalliklar asosiy sabab bo‘lmay qoldi.")
t.NAT("Ta’lim dasturlari jadal o‘zgarayotgan mehnat bozori talablaridan ortda qolmoqda.", "bitiruvchilarga amaliy ko‘nikmalar va kompetensiyalar yetishmaydi", "bitiruvchilar barcha talablarga to‘liq javob beradi", "ishsizlik yo‘qoldi", "o‘qituvchilar ortiqcha bo‘lib qoldi", "Ko‘nikmalar yetishmaydi.")
t.NAT("Xolid Husayniyning romani 2001-yil sentyabr voqealaridan so‘ng nashr qilindi.", "«Shamol ortidan yugurib» katta qiziqish uyg‘otib, bestsellerga aylandi", "roman taqiqlandi", "roman hech kimni qiziqtirmadi", "muallif Nobel mukofotidan voz kechdi", "Bestseller.")
t.NAT("Telekommunikatsiyalarning global tarmog‘i va ommaviy madaniyat paydo bo‘ldi.", "badiiy san’atning ijtimoiy-siyosiy roli oshdi", "san’at butunlay yo‘qoldi", "televideniye yopildi", "kino san’ati to‘xtadi", "San’at roli oshdi.")
t.TF("XX asrning ikkinchi yarmida sun’iy yo‘ldosh orqali teleko‘rsatuvlar namoyish qilina boshlandi.", True, "To‘g‘ri.")
t.TF("Yuy Xuaning «Yashamoq» romanida XIX asr Yaponiya tarixi yoritilgan.", False, "Noto‘g‘ri: XX asr ikkinchi yarmidagi Xitoy tarixining fojiali tomonlari bitta oila taqdirida yoritilgan.")
t.TF4([("Inklyuziv ta’lim jismoniy, aqliy, sensor yoki ruhiy nuqsonli bolalar uchun ham tashkil etiladi.", True), ("Hozir malakali o‘qituvchilar yetishmasligi kuzatilmoqda.", True),
       ("«Alkimyogar» yoshlik, orzu va unga intilish haqidagi asar.", True), ("Ommaviy madaniyat mahsulotlari har doim yuksak badiiy qimmatga ega.", False)],
      "4-noto‘g‘ri: ko‘pchilik madaniyat arboblari fikricha, ular ko‘pincha katta badiiy qimmatga ega emas.")
t.MUL([("ITI belgilaridan biri konveyerli liniyalar va sanoat robotlarini yaratish bo‘ldi.", True),
       ("Ommaviy madaniyat ma’lum mafkuraviy maqsadni ham ko‘zlaydi.", True),
       ("Hamma maktablar raqamli texnologiyalardan foydalanish uchun yetarli resursga ega.", False)],
      "III noto‘g‘ri: hamma maktab va OTMlar ham bunday resurs va kompetensiyaga ega emas.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["ilmiy-texnik inqilob (XX asrning ikkinchi yarmi)", "OITS paydo bo‘ldi (XX asr oxiri)", "2001-yil sentyabr voqealari", "«COVID-19» pandemiyasi boshlandi"],
      "XX asr 2-yarmi → XX asr oxiri → 2001 → 2019.")
t.MATCH("Yozuvchilarni asarlari bilan moslashtiring.", ["Xolid Husayniy", "Paulo Koelyo", "Yuy Xua", "Xolid Husayniy (yana bir asari)"],
        ["«Shamol ortidan yugurib»", "«Alkimyogar»", "«Yashamoq»", "«Tog‘lar ham sado berdi»", "«Ming bir kecha»"], 'abcd',
        "Husayniy – «Shamol ortidan yugurib», «Tog‘lar ham sado berdi»; Koelyo – «Alkimyogar»; Yuy Xua – «Yashamoq».")
t.VENN("Ommaviy madaniyat", "Ommaviy adabiyot",
       [("teleseriallar, melodramalar, trillerlar", 1), ("audio va video mahsulotlar sanoati", 1),
        ("aniq andozalar asosida yozilgan asarlar", 2), ("bozor qonunlariga rioya qiladigan adabiy tovar", 2),
        ("keng ommaga mo‘ljallangan, ko‘pincha badiiy qimmati past", 3)],
       "Ikkalasi ommaga mo‘ljallangan.")
t.MAPN('globe', ['Braziliya', 'Xitoy', 'Afg‘oniston', 'Nyu-York'], "«Alkimyogar» romani muallifi Paulo Koelyoning vatani xaritada qaysi raqamda?",
       "Braziliya.")
