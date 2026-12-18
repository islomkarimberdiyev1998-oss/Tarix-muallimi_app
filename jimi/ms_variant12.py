"""Milliy sertifikat: 12-variant (35 test + 10 yozma savol).

Foydalanish (repo ildizidan): python3 jimi/ms_variant12.py → sections.milliy.topics ga 'ms-12' (bor bo'lsa, almashtiradi).
Savollar yangi darsliklar (6–11-sinf) ma'lumotlaridan.
"""
from ms_q import MS

V = MS('ms-12', 12012)
mc = V.mc

# 1–16
mc("Teshiktosh g‘oridan topilgan eng mashhur topilma qaysi?",
   "neandertal bola skeleti", ["«Sarazm malikasi» qabri", "«Elchilar devoriy surati»", "Kushon hukmdorining oltin toji"],
   "Teshiktosh – Boysun tog‘larida, 1938-yil.")
mc("Fir’avn Xufu (Xeops) piramidasi qayerda joylashgan?",
   "Giza", ["Fiva", "Aleksandriya", "Abu-Simbel"], "Giza – Nil bo‘yida, Qohira yaqinida.")
mc("Buddaviylikni davlat diniga aylantirgan Mauryalar sulolasi hukmdori kim?",
   "Ashoka", ["Chandragupta", "Kanishka", "Kalidasa"], "Ashoka – mil. avv. III asr.")
mc("Kleopatra VII hukmronlik qilgan va mil. avv. 30-yilda Rim tomonidan bosib olingan davlat qaysi?",
   "Ptolemeylar Misri", ["Karfagen", "Makedoniya", "Salavkiylar davlati"], "Mil. avv. 30-yil – Misr Rim provinsiyasi.")
mc("Yunon-Baqtriya podsholigi qaysi davlatdan ajralib chiqqan?",
   "Salavkiylar davlati", ["Ahamoniylar davlati", "Kushon podsholigi", "Parfiya"], "Mil. avv. III asr o‘rtalari.")
mc("313-yilda Milan farmoni bilan xristianlikka erkinlik bergan Rim imperatori kim?",
   "Konstantin I", ["Neron", "Yustinian I", "Oktavian Avgust"], "Milan edikti – 313-yil.")
mc("Islomni qabul qilgan ilk turkiy hukmdor – Qoraxoniylar xoni kim?",
   "Satuq Bug‘roxon", ["Bumin xoqon", "Ismoil Somoniy", "Alp Arslon"], "X asr.")
mc("Yusuf Xos Hojibning 1069–1070-yillarda yozgan asari qaysi?",
   "«Qutadg‘u bilig»", ["«Hibat ul-haqoyiq»", "«Devonu lug‘otit turk»", "«Shohnoma»"], "«Qutadg‘u bilig» – «Baxt keltiruvchi bilim».")
mc("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
   "1) Chingizxonning Buxoroni egallashi;\n2) Temujinning Chingizxon deb e’lon qilinishi;\n"
   "3) Kebekxonning pul islohoti;\n4) Amir Temurning Balx qurultoyida oliy hukmdor deb e’lon qilinishi.",
   "2, 1, 3, 4", ["1, 2, 3, 4", "2, 3, 1, 4", "2, 1, 4, 3"], "1206 → 1220 → XIV asr boshi → 1370.")
mc("Samarqanddagi Bibixonim masjidi xalq orasida qaysi malika nomi bilan bog‘lanadi?",
   "Saroymulkxonim", ["Gavharshodbegim", "Tumanog‘a", "Nodirabegim"], "Amir Temurning bosh xotini.")
mc("Malikalarni ularga oid ma’lumotlar bilan moslashtiring.\n"
   "1) Gavharshodbegim; 2) Saroymulkxonim; 3) Nodirabegim; 4) Gulbadanbegim.\n"
   "a) Shohruxning rafiqasi, Hirotda madrasa va masjid qurdirgan;\nb) Amir Temurning bosh xotini;\n"
   "c) Qo‘qon xoni Umarxonning rafiqasi, shoira;\nd) Boburning qizi, «Humoyunnoma» muallifi.",
   "1-a; 2-b; 3-c; 4-d", ["1-b; 2-a; 3-c; 4-d", "1-a; 2-b; 3-d; 4-c", "1-c; 2-b; 3-a; 4-d"], "Temuriy va Qo‘qon malikalari.")
mc("1507-yilda Hirotdagi temuriylar hokimiyatiga barham bergan hukmdor kim?",
   "Muhammad Shayboniyxon", ["Shoh Ismoil Safaviy", "Zahiriddin Bobur", "Ubaydullaxon"], "1507-yil – Hirot egallandi.")
mc("Orenburg–Toshkent temir yo‘li qaysi yili qurib bitkazilgan?",
   "1906-yilda", ["1888-yilda", "1899-yilda", "1917-yilda"], "Kaspiyorti temir yo‘li 1888-yilda Samarqandga yetgan.")
mc("Turkiston Avtonom Sovet Sotsialistik Respublikasi qaysi yili e’lon qilingan?",
   "1918-yilda", ["1917-yilda", "1920-yilda", "1924-yilda"], "1918-yil aprel.")
mc("1924-yilgi milliy-hududiy chegaralanish natijasida qaysi ittifoqdosh respublikalar tuzilgan?",
   "O‘zbekiston SSR va Turkmaniston SSR", ["Qozog‘iston SSR va Qirg‘iziston SSR", "Tojikiston SSR va Qozog‘iston SSR", "Buxoro XSR va Xorazm XSR"],
   "1924-yil oktabr.")
mc("Adiblarni ularning asarlari bilan moslashtiring.\n"
   "1) Cho‘lpon; 2) Oybek; 3) G‘afur G‘ulom; 4) Abdulla Qahhor.\n"
   "a) «Kecha va kunduz»;\nb) «Navoiy»;\nc) «Sen yetim emassan»;\nd) «Sarob».",
   "1-a; 2-b; 3-c; 4-d", ["1-b; 2-a; 3-c; 4-d", "1-a; 2-b; 3-d; 4-c", "1-a; 2-c; 3-b; 4-d"], "O‘zbek adabiyoti namoyandalari.")
# 17: xarita
V.map(['Samarqand', 'Buxoro', 'Termiz', 'Xiva'],
      "1220-yilda Chingizxon egallagan, IX–X asrlarda Somoniylar poytaxti bo‘lgan shahar xaritada qaysi raqamda?", "2 – Buxoro.", 1)
mc("1941-yil dekabrda Moskva ostonasidagi jangda nemis qo‘shinlarining mag‘lub bo‘lishi qanday natija berdi?",
   "Germaniyaning «yashin tezligidagi urush» (blitskrig) rejasi barbod bo‘ldi",
   ["Ikkinchi jahon urushi tugadi", "AQSH urushdan chiqdi", "Yaponiya SSSRga urush e’lon qildi"], "Blitskrig rejasi barbod bo‘ldi.")
mc("Fashistlar Germaniyasining bosh harbiy jinoyatchilari ustidan 1945–1946-yillarda xalqaro sud jarayoni qaysi shaharda o‘tkazilgan?",
   "Nyurnberg", ["Berlin", "Potsdam", "Gaaga"], "Nyurnberg jarayoni.")
# 20: Eyler–Venn
V.venn("Buxoro amirligi", "Xiva xonligi",
       [("mang‘itlar sulolasi boshqargan", 1), ("1868-yildan Rossiyaga qaram bo‘lgan", 1),
        ("qo‘ng‘irotlar sulolasi boshqargan", 2), ("1873-yilda Gandimiyon shartnomasini imzolagan", 2),
        ("1920-yilda Xalq Sovet Respublikasiga aylantirilgan", 3)],
       "I – Buxoro (a, b); II – Xiva (c, d); III – umumiy (e).")
# 21–32
mc("Isroil davlati qaysi yili tashkil topgan?",
   "1948-yilda", ["1945-yilda", "1956-yilda", "1967-yilda"], "1948-yil 14-may.")
mc("1959-yilda Kubada g‘alaba qozongan inqilob rahbari kim?",
   "Fidel Kastro", ["Fulxensio Batista", "Salvador Alyende", "Ugo Chaves"], "Batista rejimi ag‘darildi.")
mc("Orol dengizining qurib borishiga asosiy sabab nima?",
   "Amudaryo va Sirdaryo suvlarining paxta yakkahokimligi tufayli sug‘orishga haddan ziyod sarflanishi",
   ["Dengizga tushgan meteorit", "Kaspiy dengizi bilan qo‘shilib ketishi", "Kuchli zilzilalar"], "Orol fojiasi – XX asrning ekologik halokati.")
mc("O‘zbek tiliga davlat tili maqomi berilgan sana qaysi?",
   "1989-yil 21-oktabr", ["1991-yil 31-avgust", "1992-yil 8-dekabr", "1995-yil 21-dekabr"], "«Davlat tili haqida»gi qonun – 1989-yil 21-oktabr.")
mc("O‘zbekiston Respublikasi Oliy Majlisining palatalari to‘g‘ri ko‘rsatilgan javobni aniqlang.",
   "Qonunchilik palatasi va Senat", ["Davlat Dumasi va Federatsiya Kengashi", "Vakillar palatasi va Lordlar palatasi", "Milliy Majlis va Xalq Kengashi"],
   "Ikki palatali parlament – 2005-yildan.")
mc("O‘zbekiston Yevroosiyo iqtisodiy ittifoqida kuzatuvchi maqomini qaysi yili oldi?",
   "2020-yilda", ["2015-yilda", "2017-yilda", "2023-yilda"], "2020-yil dekabr.")
mc("SSSRda «qayta qurish» siyosatini boshlagan rahbar kim?",
   "Mixail Gorbachyov", ["Leonid Brejnev", "Nikita Xrushchyov", "Yuriy Andropov"], "1985-yildan.")
mc("1956-yilda KPSS XX s’yezdida Stalinning shaxsga sig‘inishini fosh etgan rahbar kim?",
   "Nikita Xrushchyov", ["Leonid Brejnev", "Georgiy Malenkov", "Mixail Gorbachyov"], "XX s’yezd – 1956-yil.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Amir Temur 1336-yilda tug‘ilgan.\n"
   "II. Bobur 1494-yilda Farg‘ona taxtiga o‘tirgan.\n"
   "III. Mirzo Ulug‘bek 1405-yilda O‘trorda vafot etgan.",
   "I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri",
   ["I – to‘g‘ri; II – noto‘g‘ri; III – noto‘g‘ri", "I – noto‘g‘ri; II – to‘g‘ri; III – to‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri"],
   "1405-yilda O‘trorda Amir Temur vafot etgan; Ulug‘bek 1449-yilda halok bo‘lgan.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Fransiya inqilobining boshlanishi; 2) AQSH Mustaqillik deklaratsiyasi; 3) Vena kongressi; "
   "4) Rossiyada krepostnoylikning bekor qilinishi; 5) Angliyada «Shonli inqilob».",
   "a-5; b-4", ["a-2; b-4", "a-5; b-3", "a-1; b-4"], "1688 → 1776 → 1789 → 1814–1815 → 1861.")
mc("Yer atrofini aylanib chiqqan birinchi dengiz ekspeditsiyasiga boshchilik qilgan dengizchi kim?",
   "Fernan Magellan", ["Xristofor Kolumb", "Vasko da Gama", "Bartolomeu Dias"], "1519–1522-yillar.")
mc("Fransiyada «Inson va fuqaro huquqlari deklaratsiyasi» qaysi yili qabul qilingan?",
   "1789-yilda", ["1776-yilda", "1792-yilda", "1804-yilda"], "1789-yil 26-avgust.")

# 33–35
V.af(["Usmonlilar Konstantinopolni egalladi.", "Ulug‘bek madrasasi qurildi.", "Qo‘qon xonligi tugatildi.",
      "Kir II massagetlar bilan jangda halok bo‘ldi.", "O‘zbekiston Davlat bayrog‘i qabul qilindi.", "Arablar Movarounnahrni bosib oldi."],
     [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 3, "Mil. avv. 530-yil."),
      ("Qaysi voqea Temuriylar davrida sodir bo‘lgan?", 1, "1417–1420-yillar."),
      ("Berilgan voqealardan qaysi biri eng keyin sodir bo‘lgan?", 4, "1991-yil 18-noyabr.")])

wq = V.wq
wq("Mil. avv. VI asrda O‘rta Osiyo xalqlari Ahamoniylarga qarshi kurashdi.",
   ("Kir II ni yenggan massagetlar malikasini yozing.", ["To‘maris", "Tomiris"]),
   ("Zardushtiylik dinining muqaddas kitobini yozing.", ["Avesto", "«Avesto»"]))
wq("VIII asrda Movarounnahrda arablarga qarshi qo‘zg‘olonlar bo‘ldi.",
   ("«Oq kiyimlilar» qo‘zg‘oloni rahbarini yozing.", ["Muqanna", "Hoshim ibn Hakim"]),
   ("Imom Buxoriyning mashhur hadislar to‘plamini yozing.", ["Al-Jome’ as-sahih", "Al-Jome as-sahih", "Sahihi Buxoriy", "Sahih al-Buxoriy", "Al-Jomi as-sahih"]))
wq("IX–X asrlarda Somoniylar davlati gullab-yashnadi.",
   ("Somoniylar davlati poytaxtini yozing.", ["Buxoro"]),
   ("Buxorodagi mashhur maqbara qaysi Somoniy hukmdor nomi bilan ataladi?", ["Ismoil Somoniy", "Ismoil"]))
wq("XI asrda Qoraxoniylar davrida turkiy adabiyot rivojlandi.",
   ("«Devonu lug‘otit turk» muallifini yozing.", ["Mahmud Koshg‘ariy", "Koshg‘ariy", "Mahmud Qoshg‘ariy"]),
   ("«Qutadg‘u bilig» muallifini yozing.", ["Yusuf Xos Hojib", "Yusuf Xos Xojib"]))
wq("1404-yil oxirida Amir Temur Xitoyga yurish boshladi.",
   ("Amir Temur vafot etgan shaharni yozing.", ["O‘tror", "Otror"]),
   ("Amir Temur vafot etgan yilni yozing. (raqamda)", ["1405"]))
wq("Zahiriddin Muhammad Bobur Hindistonda yangi davlatga asos soldi.",
   ("Bobur Ibrohim Lodiyni yenggan jang nomini yozing.", ["Panipat", "Panipat jangi"]),
   ("Ushbu jang bo‘lgan yilni yozing. (raqamda)", ["1526"]))
wq("1865-yil may–iyun oylarida rus qo‘shinlari Toshkentni egalladi.",
   ("Toshkentni egallagan rus generalini yozing.", ["Chernyayev", "M. Chernyayev", "Mixail Chernyayev"]),
   ("Toshkent mudofaasida halok bo‘lgan Qo‘qon lashkarboshisini yozing.", ["Alimqul", "Alimqul amirlashkar", "Amirlashkar Alimqul"]))
wq("1917-yil noyabrda Turkiston muxtoriyati e’lon qilindi.",
   ("Muxtoriyat e’lon qilingan shaharni yozing.", ["Qo‘qon"]),
   ("Muxtoriyat hukumatiga keyinchalik raislik qilgan shaxsni yozing.", ["Mustafo Cho‘qay", "Mustafo Cho‘qayev", "Cho‘qay"]))
wq("1924-yilda O‘zbekiston SSR tashkil topdi.",
   ("1924–1930-yillarda O‘zbekiston SSR poytaxti bo‘lgan shaharni yozing.", ["Samarqand"]),
   ("1930-yildan poytaxt bo‘lgan shaharni yozing.", ["Toshkent"]))
wq("1991-yil 21-dekabrda O‘zbekiston Mustaqil Davlatlar Hamdo‘stligiga qo‘shildi.",
   ("MDHga qo‘shilish to‘g‘risidagi deklaratsiya imzolangan shaharni yozing.", ["Olma-ota", "Olmaota", "Almati", "Almaty"]),
   ("O‘zbekiston BMTga a’zo bo‘lgan yilni yozing. (raqamda)", ["1992"]))

V.save('12-variant')
