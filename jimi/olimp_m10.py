"""Olimpiada mashq variantlari – 10-sinf, faqat YANGI darsliklar asosida:
Jahon tarixi (XIX asrning 70-yillari – XX asr oxiri) va O‘zbekiston tarixi (XIX asr o‘rtalari – 1991-yil).
Har savol: (matn, [TO‘G‘RI, xato, xato, xato]) – variantlar olimp.py da aralashtiriladi.
Ball: 1–10 – 1,3; 11–25 – 2,4; 26–40 – 3,4 (jami 100).
"""

V = []

# ===================== 10-sinf · Mashq varianti 1 =====================
V.append(('ol10v2', 10, '10-sinf · Mashq varianti 1 (yangi darslik)', [
    ("Rossiya imperiyasi qo‘shinlari Toshkentni qaysi yili egallagan?",
     ["1865-yilda", "1867-yilda", "1868-yilda", "1873-yilda"]),
    ("Turkiston general-gubernatorligining birinchi general-gubernatori kim bo‘lgan?",
     ["K. P. fon Kaufman", "M. G. Chernyayev", "M. D. Skobelev", "A. N. Kuropatkin"]),
    ("Birinchi jahon urushi qaysi yili boshlangan?",
     ["1914-yilda", "1912-yilda", "1917-yilda", "1918-yilda"]),
    ("1917-yil noyabrda Turkiston muxtoriyati qaysi shaharda e’lon qilingan?",
     ["Qo‘qonda", "Toshkentda", "Samarqandda", "Buxoroda"]),
    ("O‘zbekiston SSR qaysi yili tashkil topgan?",
     ["1924-yilda", "1920-yilda", "1922-yilda", "1936-yilda"]),
    ("Ikkinchi jahon urushi qaysi davlatning Polshaga hujumi bilan boshlangan?",
     ["Germaniya", "SSSR", "Italiya", "Yaponiya"]),
    ("«Padarkush» dramasi muallifi, Turkiston jadidlarining yetakchisi kim?",
     ["Mahmudxo‘ja Behbudiy", "Abdulla Qodiriy", "Abdulla Avloniy", "Ishoqxon Ibrat"]),
    ("Ikkinchi jahon urushida qatnashgan, o‘zbek xalqidan chiqqan birinchi general kim?",
     ["Sobir Rahimov", "Ivan Panfilov", "Mamadali Topivoldiyev", "Qo‘chqor Turdiyev"]),
    ("Birlashgan Millatlar Tashkiloti qaysi yili tuzilgan?",
     ["1945-yilda", "1919-yilda", "1949-yilda", "1955-yilda"]),
    ("1959–1983-yillarda O‘zbekiston Kompartiyasi Markaziy Qo‘mitasining birinchi kotibi bo‘lgan shaxs kim?",
     ["Sharof Rashidov", "Usmon Yusupov", "Inomjon Usmonxo‘jayev", "Rafiq Nishonov"]),
    # ---- 11–25: 2,4 ball ----
    ("1873-yilda Xiva xonligi Rossiya bilan qanday shartnoma imzolab, uning vassaliga aylangan?",
     ["Gandimiyon shartnomasi", "Portsmut shartnomasi", "Brest shartnomasi", "Ayg‘un shartnomasi"]),
    ("1868-yilda Rossiya bilan tinchlik shartnomasini imzolab, uning protektoratini tan olgan Buxoro amiri kim?",
     ["Amir Muzaffar", "Amir Abdulahad", "Amir Olimxon", "Amir Nasrulloxon"]),
    ("Qo‘qon xonligi qaysi yili tugatilib, o‘rnida Farg‘ona viloyati tashkil etilgan?",
     ["1876-yilda", "1868-yilda", "1873-yilda", "1886-yilda"]),
    ("1898-yilgi Andijon qo‘zg‘oloniga kim boshchilik qilgan?",
     ["Dukchi eshon (Muhammadali xalfa)", "Polvonniyoz hoji", "Jizzaxlik Nazirxo‘ja", "Abdurahmon oftobachi"]),
    ("1916-yilgi qo‘zg‘olonga qaysi voqea sabab bo‘lgan?",
     ["Podshoning mahalliy aholini front orti ishlariga safarbar qilish haqidagi 25-iyun farmoni",
      "Turkistonda paxta yakkahokimligining joriy etilishi",
      "Turkiston muxtoriyatining tugatilishi",
      "Buxoro amirligining Rossiya protektoratiga aylanishi"]),
    ("Turkiston muxtoriyati hukumatining raisi (keyinroq) bo‘lgan shaxs kim?",
     ["Mustafo Cho‘qay", "Fayzulla Xo‘jayev", "Munavvar qori Abdurashidxonov", "Ubaydulla Xo‘jayev"]),
    ("Buxoro Xalq Sovet Respublikasi Xalq Nozirlar Sho‘rosining raisi kim bo‘lgan?",
     ["Fayzulla Xo‘jayev", "Akmal Ikromov", "Abdurauf Fitrat", "Usmon Xo‘jayev"]),
    ("Xiva xonligi tugatilib, Xorazm Xalq Sovet Respublikasi qaysi yili tuzilgan?",
     ["1920-yilda", "1918-yilda", "1924-yilda", "1917-yilda"]),
    ("Birinchi jahon urushini yakunlagan, 1919-yilda Germaniya bilan imzolangan tinchlik shartnomasi qaysi?",
     ["Versal shartnomasi", "Brest shartnomasi", "Rapallo shartnomasi", "Lokarno shartnomasi"]),
    ("AQSHda «Buyuk depressiya»dan chiqish uchun «Yangi yo‘l» siyosatini olib borgan prezident kim?",
     ["Franklin Ruzvelt", "Vudro Vilson", "Garri Trumen", "Gerbert Guver"]),
    ("Adolf Gitler Germaniyada qaysi yili hokimiyatga kelgan?",
     ["1933-yilda", "1923-yilda", "1929-yilda", "1939-yilda"]),
    ("Shimoliy Atlantika shartnomasi tashkiloti (NATO) qaysi yili tuzilgan?",
     ["1949-yilda", "1945-yilda", "1955-yilda", "1957-yilda"]),
    ("Xitoy Xalq Respublikasi tashkil topganini e’lon qilgan rahbar kim?",
     ["Mao Szedun", "Chan Kayshi", "Sun Yatsen", "Den Syaoping"]),
    ("Hindiston qaysi yili mustaqillikka erishgan?",
     ["1947-yilda", "1945-yilda", "1950-yilda", "1956-yilda"]),
    ("1966-yilgi Toshkent uchrashuvida qaysi davlatlar rahbarlari Toshkent deklaratsiyasini imzolagan?",
     ["Hindiston va Pokiston", "Hindiston va Xitoy", "Afg‘oniston va Pokiston", "Eron va Iroq"]),
    # ---- 26–40: 3,4 ball ----
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Samarqandning rus qo‘shinlari tomonidan egallanishi;\n2. Toshkentning egallanishi;\n"
     "3. Gandimiyon shartnomasi;\n4. Qo‘qon xonligining tugatilishi.",
     ["2, 1, 3, 4", "1, 2, 3, 4", "2, 1, 4, 3", "2, 3, 1, 4"]),
    ("Jadidlarni ular nashr ettirgan gazeta va jurnallar bilan moslashtiring.\n"
     "1. Mahmudxo‘ja Behbudiy; 2. Munavvar qori Abdurashidxonov; 3. Ismoil Obidov.\n"
     "a) «Oyina» jurnali; b) «Sadoi Turkiston» gazetasi; c) «Taraqqiy» gazetasi.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a"]),
    ("Turkiston muxtoriyatiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. IV Favqulodda o‘lka musulmonlari qurultoyida e’lon qilingan;\n"
     "2. Hukumatga dastlab Muhammadjon Tinishboyev boshchilik qilgan;\n"
     "3. Poytaxti Toshkent shahri bo‘lgan;\n"
     "4. 1918-yil fevralda sovet qo‘shinlari tomonidan tugatilgan;\n"
     "5. Uni Buxoro amiri Olimxon qo‘llab-quvvatlab, qo‘shin yuborgan.",
     ["1, 2, 4", "1, 3, 4", "2, 3, 5", "1, 4, 5"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) «Padarkush» dramasini yozgan;\n"
     "b) Samarqandda «Oyina» jurnalini chiqargan;\n"
     "c) «Turkiy guliston yoxud axloq» asarini yozgan;\n"
     "d) Toshkentda «Turon» teatr truppasini tashkil etgan;\n"
     "e) jadidchilik harakatining namoyandasi bo‘lgan.",
     ["I-a,b; II-c,d; III-e", "I-a,c; II-b,d; III-e", "I-a,b; II-d,e; III-c", "I-b,e; II-c,d; III-a"],
     ('venn', 'Behbudiy', 'Avloniy')),
    ("Ikkinchi jahon urushidagi janglarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Kursk jangi;\n2. Moskva ostonasidagi jang;\n3. Normandiyaga desant tushirilishi;\n4. Stalingrad jangi.",
     ["2, 4, 1, 3", "2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"]),
    ("Davlat rahbarlarini ular boshqargan mamlakatlar bilan moslashtiring.\n"
     "1. Benito Mussolini; 2. Fransisko Franko; 3. Kemal Otaturk; 4. Javaharlal Neru.\n"
     "a) Italiya; b) Ispaniya; c) Turkiya; d) Hindiston.",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-a, 2-c, 3-b, 4-d"]),
    ("O‘zbekiston Ikkinchi jahon urushi yillarida: to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. Respublikaga front yaqinidagi hududlardan yuzlab korxonalar ko‘chirib keltirilgan;\n"
     "2. Toshkentlik temirchi Shoahmad Shomahmudov oilasi 14 nafar yetim bolani asrab olgan;\n"
     "3. Sobir Rahimov general-mayor unvoniga ega bo‘lgan;\n"
     "4. O‘zbekistonda urush yillarida birorta ham yangi korxona qurilmagan;\n"
     "5. Farhod GESi qurilishi 1960-yillarda boshlangan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 5", "1, 2, 4"]),
    ("«Sovuq urush» davri voqealarini xronologik ketma-ketlikda joylashtiring.\n"
     "1. Berlin devorining qulashi;\n2. Kuba raketa inqirozi;\n3. Cherchillning Fultondagi nutqi;\n4. Berlin devorining qurilishi.",
     ["3, 4, 2, 1", "3, 2, 4, 1", "4, 3, 2, 1", "3, 4, 1, 2"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. 1924-yilgi milliy-hududiy chegaralanish natijasida O‘zbekiston SSR tuzilgan.\n"
     "2. O‘zbekiston SSRning dastlabki poytaxti Toshkent bo‘lgan.\n"
     "3. 1929-yilda Tojikiston ASSR O‘zbekiston SSR tarkibidan chiqib, ittifoqdosh respublikaga aylangan.",
     ["to‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, noto‘g‘ri", "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("1937–1938-yillardagi qatag‘on qurboni bo‘lgan o‘zbek ziyolilarini aniqlang.\n"
     "1. Abdulla Qodiriy; 2. Abdurauf Fitrat; 3. Abdulhamid Cho‘lpon; 4. Mahmudxo‘ja Behbudiy; 5. Fayzulla Xo‘jayev.",
     ["1, 2, 3, 5", "1, 2, 4", "2, 3, 4, 5", "1, 3, 4"]),
    ("«Davlat – rahbar – voqea» mos berilgan javobni toping.",
     ["SSSR – Mixail Gorbachyov – «qayta qurish» siyosati e’lon qilindi",
      "AQSH – Garri Trumen – «Yangi yo‘l» siyosati amalga oshirildi",
      "Germaniya – Otto fon Bismark – Veymar respublikasi e’lon qilindi",
      "Buyuk Britaniya – Uinston Cherchill – Hindistonga mustaqillik berildi"]),
    ("Sovet hokimiyatining 1920–1930-yillardagi siyosatiga oid tushunchalarni ularning mazmuni bilan moslashtiring.\n"
     "1. «Hujum»; 2. kollektivlashtirish; 3. quloqlashtirish.\n"
     "a) xotin-qizlarni paranjidan voz kechishga majburlash harakati;\n"
     "b) yakka dehqon xo‘jaliklarini jamoa xo‘jaliklariga (kolxozlarga) birlashtirish;\n"
     "c) badavlat dehqonlarning mol-mulkini tortib olib, ularni surgun qilish.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a"]),
    ("Birinchi jahon urushiga oid to‘g‘ri ma’lumotni toping.",
     ["Urushga Sarayevoda Avstriya-Vengriya taxt vorisi Frans Ferdinandning o‘ldirilishi bahona bo‘lgan",
      "Urushda Germaniya Antanta tarkibida jang qilgan",
      "Urush 1918-yil Versal shartnomasi bilan boshlangan",
      "AQSH urushga 1914-yilning boshidayoq qo‘shilgan"]),
    ("1989-yil 21-oktabrda O‘zbekiston SSRda qabul qilingan muhim qonun qaysi?",
     ["Davlat tili haqidagi qonun", "Mustaqillik to‘g‘risidagi qonun", "Konstitutsiya", "Mulkchilik to‘g‘risidagi qonun"]),
    ("Xaritada yulduzcha bilan belgilangan shahar tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1917-yil noyabrda bu shaharda Turkiston muxtoriyati e’lon qilingan",
      "1868-yilda bu shahar rus qo‘shinlari tomonidan Buxoro amirligidan tortib olingan",
      "1920-yilda bu yerda Xorazm Xalq Sovet Respublikasi e’lon qilingan",
      "1966-yil aprelda bu shaharda kuchli zilzila bo‘lgan"],
     ('map', 'casia', 70.94, 40.53)),
]))

# ===================== 10-sinf · Mashq varianti 2 =====================
V.append(('ol10v3', 10, '10-sinf · Mashq varianti 2 (yangi darslik)', [
    ("Rossiya imperiyasi qo‘shinlari Samarqandni qaysi yili egallagan?",
     ["1868-yilda", "1865-yilda", "1873-yilda", "1876-yilda"]),
    ("Turkiston general-gubernatorligi qaysi yili tashkil etilgan?",
     ["1867-yilda", "1865-yilda", "1876-yilda", "1886-yilda"]),
    ("Jadidlar maktablarida qo‘llangan yangi o‘qitish usuli qanday nomlangan?",
     ["usuli savtiya (tovush usuli)", "usuli qadim", "usuli harfiya", "usuli hijo"]),
    ("Oktabr to‘ntarishi (bolsheviklarning hokimiyatni egallashi) Petrogradda qaysi yili bo‘lgan?",
     ["1917-yilda", "1905-yilda", "1918-yilda", "1922-yilda"]),
    ("Ikkinchi jahon urushi yillarida fashistlar Germaniyasi SSSRga qachon hujum qilgan?",
     ["1941-yil 22-iyunda", "1939-yil 1-sentabrda", "1942-yil 17-iyulda", "1940-yil 22-iyunda"]),
    ("1945-yil avgustda AQSH atom bombasini tashlagan birinchi shahar qaysi?",
     ["Xirosima", "Nagasaki", "Tokio", "Osaka"]),
    ("1961-yilda kosmosga birinchi bo‘lib uchgan inson kim?",
     ["Yuriy Gagarin", "Nil Armstrong", "German Titov", "Aleksey Leonov"]),
    ("1966-yil 26-aprelda kuchli zilzila sodir bo‘lgan shahar qaysi?",
     ["Toshkent", "Samarqand", "Andijon", "Namangan"]),
    ("SSSR qaysi yili parchalanib ketgan?",
     ["1991-yilda", "1989-yilda", "1990-yilda", "1993-yilda"]),
    ("«O‘tkan kunlar» romanining muallifi kim?",
     ["Abdulla Qodiriy", "Abdulhamid Cho‘lpon", "Abdurauf Fitrat", "Oybek"]),
    # ---- 11–25: 2,4 ball ----
    ("1865-yilda Toshkent mudofaasida qahramonlarcha halok bo‘lgan qo‘qonlik sarkarda kim?",
     ["Alimqul amirlashkar", "Abdurahmon oftobachi", "Polvonniyoz hoji", "Xudoyorxon"]),
    ("1866-yilda Buxoro qo‘shini rus qo‘shinlaridan mag‘lub bo‘lgan jang qaysi?",
     ["Irjar jangi", "Zirabuloq jangi", "Mahram jangi", "Oqmachit jangi"]),
    ("1870-yildan Toshkentda chiqa boshlagan o‘zbek tilidagi birinchi gazeta qaysi?",
     ["«Turkiston viloyatining gazeti»", "«Taraqqiy»", "«Sadoi Turkiston»", "«Oyina»"]),
    ("«Turkiy guliston yoxud axloq» asarining muallifi kim?",
     ["Abdulla Avloniy", "Mahmudxo‘ja Behbudiy", "Munavvar qori", "Hamza Hakimzoda"]),
    ("1920-yil sentabrda Buxoro amirligi ag‘darilgach, qochib ketgan oxirgi Buxoro amiri kim?",
     ["Sayid Olimxon", "Abdulahadxon", "Muzaffarxon", "Asfandiyorxon"]),
    ("1924-yilgi milliy-hududiy chegaralanishdan keyin O‘zbekiston SSRning poytaxti qaysi shahar bo‘lgan?",
     ["Samarqand", "Toshkent", "Buxoro", "Qo‘qon"]),
    ("Turkistonda sovet hokimiyatiga qarshi qurolli harakatning yetakchilaridan biri kim?",
     ["Madaminbek", "Fayzulla Xo‘jayev", "Yo‘ldosh Oxunboboyev", "Akmal Ikromov"]),
    ("Rus-yapon urushi qaysi yillarda bo‘lib o‘tgan?",
     ["1904–1905-yillarda", "1894–1895-yillarda", "1914–1918-yillarda", "1877–1878-yillarda"]),
    ("Italiyada 1922-yilda «Rimga yurish» natijasida hokimiyatni egallagan fashistlar yetakchisi kim?",
     ["Benito Mussolini", "Fransisko Franko", "Adolf Gitler", "Viktor Emmanuil III"]),
    ("1936–1939-yillarda fuqarolar urushi bo‘lgan mamlakat qaysi?",
     ["Ispaniya", "Italiya", "Portugaliya", "Gretsiya"]),
    ("Ikkinchi jahon urushidan keyin Yevropani tiklashga qaratilgan Amerika rejasi qanday nomlangan?",
     ["Marshall rejasi", "Dauez rejasi", "Yang rejasi", "Shuman rejasi"]),
    ("1956-yilda Suvaysh kanalini milliylashtirgan Misr rahbari kim?",
     ["Jamol Abdunnosir", "Anvar Sadot", "Husni Muborak", "Faruq I"]),
    ("Yevropa iqtisodiy hamjamiyatini tuzish haqidagi shartnoma 1957-yilda qaysi shaharda imzolangan?",
     ["Rimda", "Parijda", "Bryusselda", "Maastrixtda"]),
    ("Hindiston milliy ozodlik harakatining «zo‘ravonliksiz qarshilik» g‘oyasi bilan tanilgan yetakchisi kim?",
     ["Maxatma Gandi", "Javaharlal Neru", "Indira Gandi", "Muhammad Ali Jinna"]),
    ("O‘zbekiston SSRda 1980-yillarda markaz tomonidan uyushtirilgan va ko‘plab begunoh kishilar jabrlangan ish qanday nom olgan?",
     ["«Paxta ishi» («O‘zbeklar ishi»)", "«Sanoatlashtirish»", "«Hujum»", "«Qayta qurish»"]),
    # ---- 26–40: 3,4 ball ----
    ("Rossiya imperiyasining O‘rta Osiyoga yurishlariga oid voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Irjar jangi;\n2. Oqmachitning egallanishi;\n3. Xivaning egallanishi;\n4. Toshkentning egallanishi.",
     ["2, 4, 1, 3", "2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"]),
    ("Jadidlarni ularning asarlari bilan moslashtiring.\n"
     "1. Abdurauf Fitrat; 2. Abdulla Avloniy; 3. Hamza Hakimzoda Niyoziy; 4. Mahmudxo‘ja Behbudiy.\n"
     "a) «Munozara»; b) «Turkiy guliston yoxud axloq»; c) «Yangi saodat»; d) «Padarkush».",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-c, 2-b, 3-a, 4-d"]),
    ("Turkiston general-gubernatorligiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. Markazi Toshkent shahri bo‘lgan;\n"
     "2. General-gubernator harbiy va fuqarolik hokimiyatini o‘z qo‘lida jamlagan;\n"
     "3. Uning birinchi rahbari M. G. Chernyayev bo‘lgan;\n"
     "4. Tarkibiga Sirdaryo va Yettisuv viloyatlari kirgan;\n"
     "5. Buxoro amirligi uning tarkibiga to‘liq kiritilgan.",
     ["1, 2, 4", "1, 3, 5", "2, 3, 4", "1, 4, 5"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) poytaxti Xiva shahri bo‘lgan;\n"
     "b) poytaxti Buxoro bo‘lgan;\n"
     "c) 1920-yilda Xiva xonligi o‘rnida tashkil topgan;\n"
     "d) uning hukumatiga Fayzulla Xo‘jayev boshchilik qilgan;\n"
     "e) 1924-yilgi milliy-hududiy chegaralanish natijasida tugatilgan.",
     ["I-b,d; II-a,c; III-e", "I-a,c; II-b,d; III-e", "I-b,e; II-a,c; III-d", "I-b,d; II-c,e; III-a"],
     ('venn', 'BXSR', 'XXSR')),
    ("XX asrdagi voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. BMTning tuzilishi;\n2. Millatlar Ligasining tuzilishi;\n3. Varshava Shartnomasi Tashkilotining tuzilishi;\n4. NATOning tuzilishi.",
     ["2, 1, 4, 3", "2, 4, 1, 3", "1, 2, 4, 3", "2, 1, 3, 4"]),
    ("Mamlakatlarni ulardagi islohot yoki siyosat nomi bilan moslashtiring.\n"
     "1. AQSH; 2. SSSR (1920-yillar); 3. Xitoy (1978-yildan); 4. SSSR (1985-yildan).\n"
     "a) «Yangi yo‘l»; b) Yangi iqtisodiy siyosat (NEP); c) Den Syaoping islohotlari; d) «Qayta qurish».",
     ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-d, 3-c, 4-b", "1-a, 2-b, 3-d, 4-c"]),
    ("Ikkinchi jahon urushiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
     "1. 1941-yil 7-dekabrda Yaponiya Pyorl-Xarborga hujum qilgan;\n"
     "2. 1944-yil 6-iyunda ittifoqchilar Normandiyaga desant tushirgan;\n"
     "3. Germaniya 1945-yil 8–9-mayda taslim bo‘lgan;\n"
     "4. Urush 1945-yil may oyida Yaponiyaning taslim bo‘lishi bilan tugagan;\n"
     "5. Stalingrad jangi 1944-yilda bo‘lib o‘tgan.",
     ["1, 2, 3", "1, 4, 5", "2, 3, 5", "1, 3, 4"]),
    ("O‘zbek ziyolilarini ular haqidagi ma’lumotlar bilan moslashtiring.\n"
     "1. Munavvar qori Abdurashidxonov; 2. Ishoqxon Ibrat; 3. Abdulla Qodiriy.\n"
     "a) Toshkent jadidlarining yetakchisi, «Sadoi Turkiston» gazetasi muharriri;\n"
     "b) To‘raqo‘rg‘onda bosmaxona ochgan, «Lug‘ati sitta alsina» asarini yozgan;\n"
     "c) o‘zbek adabiyotidagi birinchi roman muallifi.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. 1930-yilda O‘zbekiston SSRning poytaxti Samarqanddan Toshkentga ko‘chirilgan.\n"
     "2. Qoraqalpog‘iston ASSR 1936-yilda O‘zbekiston SSR tarkibiga kiritilgan.\n"
     "3. O‘zbekiston SSRning birinchi Konstitutsiyasi 1945-yilda qabul qilingan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("«Davlat – yil – voqea» mos berilgan javobni toping.",
     ["Germaniya – 1990 – GFR va GDR birlashdi",
      "Hindiston – 1950 – Pokiston bilan Toshkent deklaratsiyasi imzolandi",
      "Xitoy – 1911 – Xitoy Xalq Respublikasi e’lon qilindi",
      "Yaponiya – 1945 – Meydzi islohotlari boshlandi"]),
    ("Sovet davrida O‘zbekistonda amalga oshirilgan tadbirlarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. «Hujum» harakatining boshlanishi;\n2. Toshkent zilzilasi va shaharning qayta qurilishi;\n"
     "3. O‘zbekiston SSRning tashkil topishi;\n4. Davlat tili haqidagi qonunning qabul qilinishi.",
     ["3, 1, 2, 4", "1, 3, 2, 4", "3, 2, 1, 4", "3, 1, 4, 2"]),
    ("Islom Karimov qachon O‘zbekiston SSR Prezidenti etib saylangan?",
     ["1990-yil 24-martda", "1991-yil 31-avgustda", "1989-yil 23-iyunda", "1991-yil 29-dekabrda"]),
    ("Afrika va Osiyodagi mustamlakachilikka qarshi kurash: to‘g‘ri juftlikni toping.",
     ["Kongo – Patris Lumumba", "Indoneziya – Javaharlal Neru", "Gana – Jamol Abdunnosir", "Hindiston – Ahmad Sukarno"]),
    ("Kuba raketa (Karib) inqirozi qaysi yili sodir bo‘lgan?",
     ["1962-yilda", "1959-yilda", "1961-yilda", "1968-yilda"]),
    ("Xaritada yulduzcha bilan belgilangan shahar tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1924–1930-yillarda O‘zbekiston SSRning poytaxti bo‘lgan",
      "1873-yilda bu yerda Gandimiyon shartnomasi imzolangan",
      "1898-yilda bu shaharda Dukchi eshon qo‘zg‘oloni bo‘lgan",
      "1917-yilda bu yerda Turkiston muxtoriyati e’lon qilingan"],
     ('map', 'casia', 66.96, 39.65)),
]))
