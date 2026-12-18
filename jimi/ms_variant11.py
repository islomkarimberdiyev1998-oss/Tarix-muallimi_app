"""Milliy sertifikat: 11-variant (35 test + 10 yozma savol).

Foydalanish (repo ildizidan): python3 jimi/ms_variant11.py → sections.milliy.topics ga 'ms-11' (bor bo'lsa, almashtiradi).
Savollar yangi darsliklar (6–11-sinf) ma'lumotlaridan.
"""
from ms_q import MS

V = MS('ms-11', 11011)
mc = V.mc

# 1–16
mc("Tarixiy shaxsni aniqlang.\nU mil. avv. VI asrda massagetlar malikasi bo‘lgan, Ahamoniylar shohi Kir II qo‘shinini tor-mor etgan.",
   "To‘maris", ["Zarina", "Roksana", "Nefertiti"], "To‘maris – mil. avv. 530-yil.")
mc("Zardushtiylik dinining muqaddas kitobi qanday nomlanadi?",
   "«Avesto»", ["«Rigveda»", "«Tripitaka»", "«Bundahishn»"], "«Avesto».")
mc("Qadimgi dunyoning yetti mo‘jizasidan biri – Bobildagi «osma bog‘lar» qaysi shoh davrida barpo etilgan?",
   "Navuxodonosor II", ["Xammurapi", "Ashshurbanipal", "Doro I"], "Navuxodonosor II – mil. avv. VI asr.")
mc("Ahamoniylar shohi Doro I davrida zarb etilgan oltin tanga qanday nomlangan?",
   "darik", ["dinor", "dirham", "drahma"], "Doro I – oltin darik.")
mc("Termiz yaqinida joylashgan, Kushonlar davriga oid buddaviylik ibodatxonasi majmuasini aniqlang.",
   "Fayoztepa", ["Tuproqqal’a", "Varaxsha", "Afrosiyob"], "Fayoztepa – I–III asrlar buddaviylik majmuasi.")
mc("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
   "1) Ismoil Somoniyning Amr ibn Laysni yengishi;\n2) Talas jangi;\n3) Qatvon jangi;\n4) Dandanakan jangi.",
   "2, 1, 4, 3", ["1, 2, 4, 3", "2, 1, 3, 4", "2, 4, 1, 3"], "751 → 900 → 1040 → 1141.")
mc("Tarixiy shaxsni aniqlang.\nU O‘tror hokimi bo‘lgan, 1218-yilda Chingizxon yuborgan savdo karvonini qirdirgan.",
   "G‘oyirxon (Inolchiq)", ["Temur Malik", "Qutayba ibn Muslim", "Najmiddin Kubro"], "G‘oyirxon – O‘tror hokimi.")
mc("Amir Temur qachon va qayerda tavallud topgan?",
   "1336-yilda Kesh yaqinidagi Xo‘ja Ilg‘or qishlog‘ida",
   ["1336-yilda Samarqandda", "1370-yilda Balxda", "1320-yilda O‘trorda"], "1336-yil 9-aprel, Xo‘ja Ilg‘or.")
mc("Mirzo Ulug‘bekning mashhur astronomik asari (yulduzlar jadvali) qaysi?",
   "«Ziji jadidi Ko‘ragoniy»", ["«Zafarnoma»", "«Matla’i sa’dayn»", "«Al-qonun al-Mas’udiy»"], "Unda 1018 yulduz o‘rni ko‘rsatilgan.")
mc("Alisher Navoiy asarlarini ularning mazmuni bilan moslashtiring.\n"
   "1) «Xamsa»; 2) «Mahbub ul-qulub»; 3) «Muhokamat ul-lug‘atayn»; 4) «Majolis un-nafois».\n"
   "a) besh dostondan iborat asar;\nb) axloqiy-ta’limiy nasriy asar;\nc) turkiy va forsiy tillar qiyosi;\nd) shoirlar haqidagi tazkira.",
   "1-a; 2-b; 3-c; 4-d", ["1-a; 2-c; 3-b; 4-d", "1-b; 2-a; 3-c; 4-d", "1-a; 2-b; 3-d; 4-c"], "Navoiy asarlari.")
mc("Buxorodagi Toqi Zargaron, Toqi Telpakfurushon, Toqi Sarrofon savdo gumbazlari qaysi sulola davrida qurilgan?",
   "Shayboniylar", ["Somoniylar", "Mang‘itlar", "Temuriylar"], "XVI asr, Abdullaxon II davri.")
mc("1804-yilda xon deb e’lon qilinib, Xivada qo‘ng‘irotlar sulolasi hukmronligini rasmiylashtirgan hukmdor kim?",
   "Eltuzarxon", ["Abulg‘ozi Bahodirxon", "Asfandiyorxon", "Muhammad Rahimxon II"], "Eltuzarxon – 1804-yil.")
mc("Xiva xonligini Rossiya protektoratiga aylantirgan 1873-yilgi shartnoma qanday nomlanadi?",
   "Gandimiyon shartnomasi", ["Turkmanchoy shartnomasi", "Guliston shartnomasi", "Brest shartnomasi"], "Gandimiyon – 1873-yil 12-avgust.")
mc("Tarixiy shaxsni aniqlang.\nTo‘raqo‘rg‘onlik ma’rifatparvar, «Tarixi Farg‘ona» asari muallifi, Namanganda bosmaxona ochgan.",
   "Ishoqxon Ibrat", ["Mahmudxo‘ja Behbudiy", "Abdulla Avloniy", "Abdulhamid Cho‘lpon"], "Ishoqxon to‘ra Ibrat.")
mc("1918–1924-yillarda Turkistonda sovet hokimiyatiga qarshi olib borilgan qurolli milliy ozodlik kurashi hozirgi tarixshunoslikda qanday nomlanadi?",
   "istiqlolchilik harakati", ["jadidchilik harakati", "mardikorlik harakati", "xashar harakati"], "Sovet davrida «bosmachilik» deb atalgan.")
mc("«O‘tkan kunlar» romani muallifi, 1938-yilda qatag‘on qurboni bo‘lgan yozuvchi kim?",
   "Abdulla Qodiriy", ["Oybek", "G‘afur G‘ulom", "Hamid Olimjon"], "Abdulla Qodiriy (Julqunboy).")
# 17: xarita
V.map(['Buxoro', 'Xiva', 'Qo‘qon', 'Toshkent'],
      "1709-yilda tashkil topgan xonlikning poytaxti xaritada qaysi raqamda?", "3 – Qo‘qon.", 2)
mc("Ikkinchi jahon urushi davrida «Katta uchlik»ka kirgan rahbarlar to‘g‘ri ko‘rsatilgan javobni aniqlang.",
   "I. Stalin, F. Ruzvelt, U. Cherchill", ["A. Gitler, B. Mussolini, Xiroxito", "I. Stalin, G. Trumen, Sh. de Goll", "F. Ruzvelt, U. Cherchill, Sh. de Goll"],
   "SSSR, AQSH, Buyuk Britaniya rahbarlari.")
mc("1956-yilda Suvaysh kanalini milliylashtirgan Misr rahbari kim?",
   "Jamol Abdunnosir", ["Anvar Sadat", "Husni Muborak", "Muammar Qaddafiy"], "Abdunnosir – 1956-yil.")
# 20: Eyler–Venn
V.venn("Mirzo Ulug‘bek", "Alisher Navoiy",
       [("Samarqandda rasadxona qurdirgan", 1), ("«Ziji jadidi Ko‘ragoniy» muallifi", 1),
        ("«Xamsa» muallifi", 2), ("Husayn Boyqaro saroyida vazir bo‘lgan", 2), ("Temuriylar davrida yashagan", 3)],
       "I – Ulug‘bek (a, b); II – Navoiy (c, d); III – umumiy (e).")
# 21–32
mc("1945-yil 9-avgustda AQSH atom bombasini tashlagan yapon shahri qaysi?",
   "Nagasaki", ["Xirosima", "Tokio", "Osaka"], "6-avgust – Xirosima, 9-avgust – Nagasaki.")
mc("O‘zbekistonda mustaqillik masalasi bo‘yicha umumxalq referendumi qachon o‘tkazilgan?",
   "1991-yil 29-dekabrda", ["1991-yil 31-avgustda", "1992-yil 8-dekabrda", "1990-yil 20-iyunda"], "Referendumda 98,2 % «ha» degan.")
mc("Konstitutsiyaning yangi tahririga (2023) ko‘ra O‘zbekiston qanday davlat deb belgilangan?",
   "boshqaruvning respublika shakliga ega bo‘lgan suveren, demokratik, huquqiy, ijtimoiy va dunyoviy davlat",
   ["konstitutsiyaviy monarxiya", "federativ parlamentar respublika", "dunyoviy, ammo unitar bo‘lmagan konfederatsiya"],
   "Konstitutsiya, 1-modda.")
mc("1991-yil 8-dekabrda SSSRning tugatilishi va MDH tuzilishi to‘g‘risidagi kelishuv qayerda imzolangan?",
   "Belovej o‘rmonzorida (Belarus)", ["Olma-otada", "Moskvada", "Kiyevda"], "Rossiya, Ukraina va Belarus rahbarlari imzolagan.")
mc("Yevropa Ittifoqining yagona valyutasi – yevro naqd pul sifatida qaysi yildan muomalaga kiritilgan?",
   "2002-yildan", ["1999-yildan", "1992-yildan", "2008-yildan"], "1999 – naqdsiz, 2002 – naqd.")
mc("1453-yilda Konstantinopolni egallagan usmonli sulton kim?",
   "Mehmed II (Fotih)", ["Boyazid I", "Sulaymon Qonuniy", "Usmon I"], "Mehmed II Fotih.")
mc("Buyuk Britaniyada sanoat to‘ntarishi qachon boshlangan?",
   "XVIII asrning 60-yillarida", ["XVI asr boshida", "XIX asr oxirida", "XVII asr o‘rtasida"], "To‘qimachilikdan boshlangan.")
mc("«Amerika – amerikaliklar uchun» shiori qaysi tashqi siyosiy doktrinada ilgari surilgan?",
   "Monro doktrinasi", ["Trumen doktrinasi", "Eyzenxauer doktrinasi", "Marshall rejasi"], "1823-yil, prezident J. Monro.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Muhammad Muso al-Xorazmiy algebra faniga asos solgan.\n"
   "II. Abu Rayhon Beruniy «Hindiston» asarini yozgan.\n"
   "III. Abu Ali ibn Sino Ulug‘bek rasadxonasida ishlagan.",
   "I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri",
   ["I – to‘g‘ri; II – noto‘g‘ri; III – noto‘g‘ri", "I – noto‘g‘ri; II – to‘g‘ri; III – to‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri"],
   "Ibn Sino XI asrda yashagan; rasadxona XV asrda qurilgan.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Panipat jangi; 2) Kolumbning Amerikaga yetib kelishi; 3) Magellan ekspeditsiyasining boshlanishi; "
   "4) Lyuterning 95 tezisi; 5) Vasko da Gamaning Hindistonga yetib kelishi.",
   "a-2; b-1", ["a-5; b-1", "a-2; b-3", "a-4; b-1"], "1492 → 1498 → 1517 → 1519 → 1526.")
mc("1911-yilgi Sinxay inqilobining natijasini aniqlang.",
   "Xitoyda Sin (Manchjur) sulolasi ag‘darilib, respublika e’lon qilindi",
   ["Xitoy Xalq Respublikasi tashkil topdi", "Yaponiya Xitoyni bosib oldi", "Xitoyda «madaniy inqilob» boshlandi"],
   "1912-yil – Xitoy Respublikasi.")
mc("Germaniyada natsistlar partiyasi rahbari A. Gitler qaysi yili reyxskansler etib tayinlangan?",
   "1933-yilda", ["1929-yilda", "1939-yilda", "1923-yilda"], "1933-yil 30-yanvar.")

# 33–35
V.af(["Mo‘g‘ullar Buxoroni egalladi.", "O‘zbekiston BMTga a’zo bo‘ldi.", "Arablar Samarqandni egalladi.",
      "Aleksandr Makedonskiy Maroqandani egalladi.", "Turkiston general-gubernatorligi tuzildi.", "Shayboniylar Movarounnahrda hokimiyatni egalladi."],
     [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 3, "Mil. avv. 329-yil."),
      ("Qaysi voqea mo‘g‘ul bosqini bilan bog‘liq?", 0, "1220-yil."),
      ("Berilgan voqealardan qaysi biri eng keyin sodir bo‘lgan?", 1, "1992-yil 2-mart.")])

wq = V.wq
wq("Mil. avv. 329-yilda Aleksandr Makedonskiy O‘rta Osiyoga bostirib kirdi.",
   ("Sug‘diyonada unga qarshi qo‘zg‘olon ko‘targan sarkardani yozing.", ["Spitamen"]),
   ("Aleksandr uylangan baqtriyalik malikaning ismini yozing.", ["Roksana"]))
wq("I–III asrlarda Kushon podsholigi qudratli davlatga aylandi.",
   ("Kushon podsholigining eng qudratli hukmdorini yozing.", ["Kanishka"]),
   ("Kushonlar davrida keng tarqalgan dinni yozing.", ["buddaviylik", "buddizm", "buddaviylik dini"]))
wq("IX asrda Bag‘dodda yurtimizdan chiqqan olimlar ilmiy faoliyat yuritdi.",
   ("«Al-jabr val-muqobala» asari muallifini yozing.", ["Xorazmiy", "al-Xorazmiy", "Muhammad Muso al-Xorazmiy", "Muhammad ibn Muso al-Xorazmiy"]),
   ("Bag‘doddagi ilmiy markaz nomini yozing.", ["Bayt ul-hikma", "Bayt al-hikma", "Baytul hikma", "Donishmandlar uyi"]))
wq("1219–1221-yillarda mo‘g‘ullar Xorazmshohlar davlatini bosib oldi.",
   ("Xo‘jand mudofaasiga boshchilik qilgan sarkardani yozing.", ["Temur Malik", "Temur malik"]),
   ("Sind daryosi bo‘yida Chingizxon bilan jang qilgan sultonni yozing.", ["Jaloliddin Manguberdi", "Jaloliddin", "Jaloliddin Manguberdi"]))
wq("1370-yilda Amir Temur oliy hukmdor deb e’lon qilindi.",
   ("Amir Temur davlatining poytaxtini yozing.", ["Samarqand"]),
   ("1395-yilda Terek daryosi bo‘yida Temur yenggan Oltin O‘rda xonini yozing.", ["To‘xtamish", "To‘xtamishxon", "Toxtamish"]))
wq("1500-yildan Movarounnahrda Shayboniylar hukmronligi boshlandi.",
   ("Shayboniylar davlati asoschisini yozing.", ["Muhammad Shayboniyxon", "Shayboniyxon", "Shayboniy"]),
   ("1510-yilda Marv yaqinida Shayboniyxonni yenggan Eron shohini yozing.", ["Shoh Ismoil", "Ismoil Safaviy", "Shoh Ismoil I", "Ismoil I"]))
wq("1756-yildan Buxoroda mang‘itlar sulolasi hukmronlik qildi.",
   ("Mang‘itlar sulolasining so‘nggi amirini yozing.", ["Sayyid Olimxon", "Olimxon", "Amir Olimxon"]),
   ("Buxoro Xalq Sovet Respublikasi tuzilgan yilni yozing. (raqamda)", ["1920"]))
wq("XX asr boshida Turkistonda jadidchilik harakati keng yoyildi.",
   ("«Padarkush» dramasi muallifini yozing.", ["Behbudiy", "Mahmudxo‘ja Behbudiy"]),
   ("Behbudiy Samarqandda chiqargan jurnal nomini yozing.", ["Oyna", "«Oyna»"]))
wq("1941-yil 22-iyunda Germaniya SSSRga hujum qildi.",
   ("Germaniyaning SSSRga hujum rejasi nomini yozing.", ["Barbarossa", "«Barbarossa»"]),
   ("1945-yil 6-avgustda atom bombasi tashlangan shaharni yozing.", ["Xirosima", "Hirosima"]))
wq("1992-yil 8-dekabrda O‘zbekiston Respublikasi Konstitutsiyasi qabul qilindi.",
   ("O‘zbekiston Davlat madhiyasi so‘zlari muallifini yozing.", ["Abdulla Oripov", "Oripov"]),
   ("O‘zbekiston Davlat gerbidagi afsonaviy qush nomini yozing.", ["Humo", "Xumo", "Humo qushi"]))

V.save('11-variant')
