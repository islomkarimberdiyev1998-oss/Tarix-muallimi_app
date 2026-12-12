"""Olimpiada mashq variantlari – 11-sinf (viloyat bosqichi qolipida). Tuzilishi: olimp_m9.py."""

V = []

# ===================== 11-sinf · Mashq varianti 1 =====================
V.append(('ol11v2', 11, '11-sinf · Mashq varianti 1', [
    ("O‘zbekiston Respublikasi Oliy Kengashi «O‘zbekiston Respublikasining davlat mustaqilligi asoslari to‘g‘risida»gi qonunni qachon qabul qilgan?",
     ["1991-yil 31-avgustda", "1990-yil 20-iyunda", "1991-yil 1-sentabrda", "1992-yil 8-dekabrda"]),
    ("O‘zbekiston Respublikasi Konstitutsiyasi qachon qabul qilingan?",
     ["1992-yil 8-dekabrda", "1991-yil 31-avgustda", "1991-yil 29-dekabrda", "1993-yil 2-martda"]),
    ("Turkiston muxtoriyati qaysi shaharda e’lon qilingan?",
     ["Qo‘qon", "Toshkent", "Samarqand", "Buxoro"]),
    ("«Padarkush» dramasining muallifi kim?",
     ["Mahmudxo‘ja Behbudiy", "Abdulla Avloniy", "Abdurauf Fitrat", "Hamza Hakimzoda"]),
    ("Birinchi jahon urushi boshlanishiga bahona bo‘lgan voqea qaysi shaharda sodir bo‘lgan?",
     ["Sarayevo", "Vena", "Belgrad", "Berlin"]),
    ("Birlashgan Millatlar Tashkiloti qaysi yili tuzilgan?",
     ["1945-yilda", "1919-yilda", "1949-yilda", "1955-yilda"]),
    ("Berlin devori qaysi yili qulagan?",
     ["1989-yilda", "1961-yilda", "1990-yilda", "1991-yilda"]),
    ("O‘zbekiston BMTga qachon a’zo bo‘lgan?",
     ["1992-yil 2-martda", "1991-yil 31-avgustda", "1992-yil 8-dekabrda", "1993-yil 1-iyulda"]),
    ("Ikkinchi jahon urushi qachon boshlangan?",
     ["1939-yil 1-sentabrda", "1941-yil 22-iyunda", "1938-yil 30-sentabrda", "1941-yil 7-dekabrda"]),
    ("«O‘tkan kunlar» romanining muallifi kim?",
     ["Abdulla Qodiriy", "Cho‘lpon", "Oybek", "Abdulla Qahhor"]),
    # ---- 11–25: 2,4 ball ----
    ("1916-yilgi Turkiston qo‘zg‘oloniga nima sabab bo‘lgan?",
     ["mahalliy aholini mardikorlikka olish to‘g‘risidagi podsho farmoni", "Turkiston muxtoriyatining tugatilishi",
      "Buxoro amirligining Rossiyaga qo‘shib olinishi", "yer-suv islohotining o‘tkazilishi"]),
    ("1920-yil sentabrda Buxoro amirligi o‘rnida qanday davlat tuzilgan?",
     ["Buxoro Xalq Sovet Respublikasi", "Turkiston ASSR", "O‘zbekiston SSR", "Xorazm Xalq Sovet Respublikasi"]),
    ("Turkistonda milliy-hududiy chegaralanish qaysi yili o‘tkazilgan?",
     ["1924-yilda", "1918-yilda", "1920-yilda", "1936-yilda"]),
    ("1925–1930-yillarda O‘zbekiston SSRning poytaxti qaysi shahar bo‘lgan?",
     ["Samarqand", "Toshkent", "Buxoro", "Qo‘qon"]),
    ("1927-yilda boshlangan, xotin-qizlarni paranjidan voz kechishga undagan kampaniya qanday nomlangan?",
     ["«Hujum»", "«Qizil karvon»", "«Ilm-ma’rifat»", "«Yangi hayot»"]),
    ("Ikkinchi jahon urushida tub burilishni boshlab bergan jang qaysi?",
     ["Stalingrad jangi", "Moskva ostidagi jang", "Berlin operatsiyasi", "Normandiya desanti"]),
    ("Jadidlarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Mahmudxo‘ja Behbudiy; 2. Abdurauf Fitrat; 3. Munavvarqori Abdurashidxonov; 4. Abdulla Avloniy.\n"
     "a) «Turkiy guliston yoxud axloq» asari muallifi; b) «Padarkush» dramasi muallifi;\n"
     "c) «Munozara» asari muallifi; d) Toshkentda jadid maktablarining tashkilotchisi.",
     ["1-b, 2-c, 3-d, 4-a", "1-c, 2-b, 3-d, 4-a", "1-b, 2-d, 3-c, 4-a", "1-b, 2-c, 3-a, 4-d"]),
    ("Shimoliy Atlantika shartnomasi tashkiloti (NATO) qaysi yili tuzilgan?",
     ["1949-yilda", "1945-yilda", "1955-yilda", "1991-yilda"]),
    ("1962-yilgi «Karib inqirozi» qaysi davlat bilan bog‘liq?",
     ["Kuba", "Vyetnam", "Koreya", "Chili"]),
    ("Hindiston va Pokiston mustaqillikka erishgan yil qaysi?",
     ["1947-yil", "1945-yil", "1950-yil", "1962-yil"]),
    ("Xitoy Xalq Respublikasi qachon e’lon qilingan?",
     ["1949-yil 1-oktabrda", "1911-yil 10-oktabrda", "1945-yil 2-sentabrda", "1966-yil 16-mayda"]),
    ("Mustaqil Davlatlar Hamdo‘stligi qaysi yili tashkil topgan?",
     ["1991-yilda", "1990-yilda", "1992-yilda", "1993-yilda"]),
    ("Shanxay hamkorlik tashkiloti qaysi yili tuzilgan?",
     ["2001-yilda", "1996-yilda", "2005-yilda", "1999-yilda"]),
    ("Germaniya qaysi yili qayta birlashgan?",
     ["1990-yilda", "1989-yilda", "1991-yilda", "1949-yilda"]),
    ("AQShning Ikkinchi jahon urushiga kirishiga sabab bo‘lgan voqea qaysi?",
     ["Yaponiyaning Pyorl-Xarborga hujumi", "Germaniyaning Polshaga hujumi", "Stalingrad jangi", "Ittifoqchilarning Normandiyaga tushishi"]),
    # ---- 26–40: 3,4 ball ----
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. «Hujum» harakati boshlandi;\n2. Turkiston muxtoriyati e’lon qilindi;\n"
     "3. Ikkinchi jahon urushi boshlandi;\n4. Milliy-hududiy chegaralanish o‘tkazildi.",
     ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"]),
    ("Xalqaro tashkilotlarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. BMT; 2. NATO; 3. Yevropa Ittifoqi; 4. Shanxay hamkorlik tashkiloti.\n"
     "a) Maastrixt shartnomasi asosida tuzilgan; b) 1945-yilda San-Fransisko konferensiyasida tuzilgan;\n"
     "c) 2001-yilda Shanxayda tuzilgan; d) 1949-yilda Vashingtonda tuzilgan.",
     ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-a, 3-d, 4-c", "1-b, 2-d, 3-c, 4-a"]),
    ("Quyidagilardan qaysilari 1992-yilda qabul qilingan?\n"
     "1. O‘zbekiston Respublikasi Konstitutsiyasi; 2. O‘zbekiston Respublikasi Davlat gerbi; 3. O‘zbekiston Respublikasi Davlat bayrog‘i;\n"
     "4. O‘zbekiston Respublikasi Davlat madhiyasi; 5. «Davlat mustaqilligi asoslari to‘g‘risida»gi qonun; 6. Mustaqillik deklaratsiyasi.",
     ["1, 2, 4", "1, 3, 5", "2, 4, 6", "3, 5, 6"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Turkiston muxtoriyati 1918-yil fevralda bolsheviklar tomonidan tugatildi.\n"
     "2. Turkiston ASSR 1918-yil aprelda tuzildi.\n"
     "3. Buxoro amirligi 1918-yilda tugatildi.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Davlat arboblarini ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Fayzulla Xo‘jayev; 2. Akmal Ikromov; 3. Sharof Rashidov; 4. Islom Karimov.\n"
     "a) 1959–1983-yillarda O‘zbekiston KP MK birinchi kotibi; b) O‘zbekiston SSR Xalq Komissarlari Soveti raisi, 1938-yilda qatag‘on qilingan;\n"
     "c) 1990-yil 24-martda Prezident etib saylangan; d) O‘zbekiston KP MK birinchi kotibi bo‘lgan, 1938-yilda otib tashlangan.",
     ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-a, 3-d, 4-c", "1-b, 2-d, 3-c, 4-a"]),
    ("Voqea va uning natijasi to‘g‘ri berilgan qatorlarni aniqlang.\n"
     "1. Versal tinchlik shartnomasi (1919) → Germaniya Elzas va Lotaringiyani Fransiyaga qaytardi;\n"
     "2. Myunxen kelishuvi (1938) → Chexoslovakiyaning Sudet viloyati Germaniyaga berildi;\n"
     "3. Yalta konferensiyasi (1945) → Millatlar Ligasi tuzildi;\n"
     "4. Brest tinchligi (1918) → Rossiya Birinchi jahon urushidan chiqdi.",
     ["1, 2, 4", "1, 3", "2, 3, 4", "1, 2, 3"]),
    ("Mustaqil O‘zbekiston tarixiga oid to‘g‘ri ma’lumotni belgilang.",
     ["1994-yil iyulda milliy valyuta – so‘m muomalaga kiritildi",
      "O‘zbekiston 1995-yilda NATOga a’zo bo‘ldi",
      "Prezidentlikka birinchi umumxalq saylovi 1995-yilda o‘tkazildi",
      "O‘zbekiston Respublikasi Konstitutsiyasi 1991-yilda qabul qilingan"]),
    ("Urushlarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Koreya urushi; 2. Vyetnam urushi; 3. Afg‘oniston urushi (1979–1989); 4. Fors ko‘rfazi urushi (1991).\n"
     "a) «Sahrodagi bo‘ron» operatsiyasi; b) yarimorol 38-parallel bo‘ylab bo‘lingan holda qoldi;\n"
     "c) sovet qo‘shinlari 1989-yilda olib chiqildi; d) AQSh 1973-yilgi Parij kelishuvidan so‘ng qo‘shinlarini olib chiqdi.",
     ["1-b, 2-d, 3-c, 4-a", "1-d, 2-b, 3-c, 4-a", "1-b, 2-c, 3-d, 4-a", "1-b, 2-d, 3-a, 4-c"]),
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Karib inqirozi;\n2. Xelsinki Yakuniy akti imzolandi;\n"
     "3. Kubada inqilob g‘alaba qozondi;\n4. Berlin devori qurildi.",
     ["3, 4, 1, 2", "4, 3, 1, 2", "3, 1, 4, 2", "3, 4, 2, 1"]),
    ("Qaysi variantda tarixiy ma’lumotga berilgan baho to‘g‘ri qo‘yilgan?",
     ["Marshall rejasi Yevropa davlatlarini urushdan keyin tiklashga qaratilgan Amerika yordami dasturi edi – to‘g‘ri",
      "Varshava shartnomasi tashkiloti 1955-yilda tuzilgan – noto‘g‘ri",
      "SSSR 1989-yilda tarqatib yuborilgan – to‘g‘ri",
      "Yagona Yevropa valyutasi – yevro 1975-yilda naqd muomalaga kiritilgan – to‘g‘ri"]),
    ("Voqealarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. 1916-yilgi Jizzax qo‘zg‘oloni; 2. Turkiston muxtoriyati; 3. 1918–1920-yillarda Xivadagi hokimiyat uchun kurash.\n"
     "a) Mustafo Cho‘qay hukumat raisi bo‘lgan; b) mardikorlikka olish farmoniga qarshi ko‘tarilgan; c) Junaidxon faol ishtirok etgan.",
     ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-c, 2-a, 3-b", "1-b, 2-c, 3-a"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) atom bombasi qo‘llanilgan;\n"
     "b) natijasida Millatlar Ligasi tuzilgan;\n"
     "c) natijasida BMT tuzilgan;\n"
     "d) 1914-yilda boshlangan;\n"
     "e) Germaniya mag‘lubiyatga uchragan.",
     ["I-b,d; II-a,c; III-e", "I-a,c; II-b,d; III-e", "I-b,d; II-a,e; III-c", "I-b,c; II-a,d; III-e"],
     ('venn', 'Birinchi jahon urushi', 'Ikkinchi jahon urushi')),
    ("Quyidagilardan qaysilari jadidchilik harakati namoyandalari hisoblanadi?\n"
     "1. Sharof Rashidov; 2. Mahmudxo‘ja Behbudiy; 3. Muqimiy; 4. Abdulla Avloniy; 5. G‘afur G‘ulom; 6. Ishoqxon Ibrat.",
     ["2, 4, 6", "1, 3, 5", "2, 3, 4", "1, 5, 6"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Vyetnam 1976-yilda yagona davlatga birlashdi.\n"
     "2. Koreya urushi Koreyaning birlashuvi bilan yakunlandi.\n"
     "3. Xitoyda «Madaniy inqilob» 1966-yilda boshlangan.",
     ["to‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, noto‘g‘ri", "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1979–1989-yillarda hududida sovet qo‘shinlari bo‘lgan",
      "1991-yil 31-avgustda mustaqilligini e’lon qilgan",
      "1979-yilda islom inqilobi natijasida shoh hokimiyati ag‘darilgan",
      "1980–1988-yillarda Eron bilan urush olib borgan"],
     ('map', 'mideast', 66.5, 33.8)),
]))

# ===================== 11-sinf · Mashq varianti 2 =====================
V.append(('ol11v3', 11, '11-sinf · Mashq varianti 2', [
    ("Toshkentda kuchli zilzila qaysi yili sodir bo‘lgan?",
     ["1966-yilda", "1956-yilda", "1976-yilda", "1986-yilda"]),
    ("«Kecha va kunduz» romanining muallifi kim?",
     ["Cho‘lpon", "Abdulla Qodiriy", "Oybek", "Fitrat"]),
    ("Namanganda bosmaxona tashkil etgan va «Lug‘ati sitta alsina» asarini yozgan ma’rifatparvar kim?",
     ["Ishoqxon Ibrat", "Mahmudxo‘ja Behbudiy", "Abdulla Avloniy", "Munavvarqori Abdurashidxonov"]),
    ("Rossiyada bolsheviklar hokimiyatni qaysi yili egallagan?",
     ["1917-yilda", "1905-yilda", "1918-yilda", "1922-yilda"]),
    ("Ikkinchi jahon urushi qaysi davlatning taslim bo‘lishi bilan yakunlangan?",
     ["Yaponiya", "Germaniya", "Italiya", "Ruminiya"]),
    ("1945-yil 6-avgustda atom bombasi tashlangan shahar qaysi?",
     ["Xirosima", "Nagasaki", "Tokio", "Osaka"]),
    ("SSSR qaysi yili tarqalib ketgan?",
     ["1991-yilda", "1989-yilda", "1990-yilda", "1993-yilda"]),
    ("Millatlar Ligasi qaysi urushdan so‘ng tuzilgan?",
     ["Birinchi jahon urushidan", "Ikkinchi jahon urushidan", "Qrim urushidan", "Rus-yapon urushidan"]),
    ("O‘zbekiston Respublikasi Konstitutsiyasining yangi tahriri bo‘yicha referendum qaysi yili o‘tkazilgan?",
     ["2023-yilda", "2021-yilda", "2017-yilda", "2019-yilda"]),
    ("Janubiy Afrika Respublikasining aparteidga qarshi kurashgan birinchi qora tanli prezidenti kim?",
     ["Nelson Mandela", "Kofi Annan", "Patris Lumumba", "Kvame Nkruma"]),
    # ---- 11–25: 2,4 ball ----
    ("Turkiston ASSR qachon tuzilgan?",
     ["1918-yil aprelda", "1917-yil noyabrda", "1920-yil sentabrda", "1924-yil oktabrda"]),
    ("Farg‘ona vodiysidagi istiqlolchilik harakatining qo‘rboshilaridan biri kim bo‘lgan?",
     ["Madaminbek", "Fayzulla Xo‘jayev", "Mustafo Cho‘qay", "Akmal Ikromov"]),
    ("Cho‘lpon, Fitrat va Abdulla Qodiriy qaysi yili qatag‘on qilinib, otib tashlangan?",
     ["1938-yilda", "1929-yilda", "1941-yilda", "1953-yilda"]),
    ("Ikkinchi jahon urushida ittifoqchilar Normandiyaga qachon desant tushirgan?",
     ["1944-yil 6-iyunda", "1943-yil 5-iyulda", "1945-yil 8-mayda", "1942-yil 19-noyabrda"]),
    ("1945-yil fevralda bo‘lib o‘tgan Yalta konferensiyasida qaysi rahbar ishtirok etmagan?",
     ["Sharl de Goll", "Iosif Stalin", "Franklin Ruzvelt", "Uinston Cherchill"]),
    ("«Temir parda» iborasi ishlatilgan Fulton nutqini so‘zlagan siyosatchi kim?",
     ["Uinston Cherchill", "Garri Trumen", "Jorj Marshall", "Franklin Ruzvelt"]),
    ("Sovet rahbarlarini ular davriga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Mixail Gorbachyov; 2. Nikita Xrushchyov; 3. Leonid Brejnev; 4. Iosif Stalin.\n"
     "a) «turg‘unlik» davri; b) «qayta qurish» siyosati;\n"
     "c) XX s’yezdda shaxsga sig‘inishning fosh etilishi; d) majburiy kollektivlashtirish.",
     ["1-b, 2-c, 3-a, 4-d", "1-c, 2-b, 3-a, 4-d", "1-b, 2-a, 3-c, 4-d", "1-b, 2-c, 3-d, 4-a"]),
    ("O‘zbekistonda Prezident lavozimi qachon ta’sis etilgan?",
     ["1990-yil 24-martda", "1991-yil 31-avgustda", "1991-yil 29-dekabrda", "1992-yil 8-dekabrda"]),
    ("1991-yil 29-dekabrda O‘zbekistonda qanday voqea bo‘lib o‘tgan?",
     ["mustaqillik bo‘yicha referendum va Prezident saylovi", "Konstitutsiya qabul qilindi",
      "O‘zbekiston BMTga a’zo bo‘ldi", "milliy valyuta muomalaga kiritildi"]),
    ("17 ta mustamlaka mustaqillikka erishgani uchun «Afrika yili» deb atalgan yil qaysi?",
     ["1960-yil", "1945-yil", "1957-yil", "1975-yil"]),
    ("Eronda islom inqilobi qaysi yili sodir bo‘lgan?",
     ["1979-yilda", "1953-yilda", "1989-yilda", "1967-yilda"]),
    ("Isroil davlati qaysi yili tashkil topgan?",
     ["1948-yilda", "1945-yilda", "1956-yilda", "1967-yilda"]),
    ("Yagona Yevropa valyutasi – yevro qaysi yili naqd pul sifatida muomalaga kiritilgan?",
     ["2002-yilda", "1992-yilda", "1999-yilda", "2007-yilda"]),
    ("2001-yil 11-sentabr voqealaridan keyin AQSh boshlagan harbiy operatsiya qaysi davlat hududida bo‘lgan?",
     ["Afg‘oniston", "Iroq", "Liviya", "Suriya"]),
    ("Xitoyda 1978-yildan iqtisodiy islohotlarni boshlagan rahbar kim?",
     ["Den Syaopin", "Mao Szedun", "Szyan Szemin", "Si Szinpin"]),
    # ---- 26–40: 3,4 ball ----
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. O‘zbekiston mustaqilligi e’lon qilindi;\n2. O‘zbekiston Konstitutsiyasi qabul qilindi;\n"
     "3. O‘zbekistonda Prezident lavozimi ta’sis etildi;\n4. Mustaqillik deklaratsiyasi qabul qilindi.",
     ["3, 4, 1, 2", "4, 3, 1, 2", "3, 1, 4, 2", "3, 4, 2, 1"]),
    ("Konferensiyalarni ularda qabul qilingan qarorlar bilan moslashtiring.\n"
     "1. Tehron konferensiyasi (1943); 2. Yalta konferensiyasi (1945-yil fevral); 3. Potsdam konferensiyasi (1945-yil iyul–avgust); 4. Myunxen kelishuvi (1938).\n"
     "a) Sudet viloyati Germaniyaga berildi; b) ikkinchi frontni ochish to‘g‘risida kelishildi;\n"
     "c) Germaniyani demilitarizatsiya va denatsifikatsiya qilish tamoyillari belgilandi; d) BMTni tuzish va Germaniyani okkupatsiya zonalariga bo‘lish kelishildi.",
     ["1-b, 2-d, 3-c, 4-a", "1-d, 2-b, 3-c, 4-a", "1-b, 2-c, 3-d, 4-a", "1-b, 2-d, 3-a, 4-c"]),
    ("Quyidagilardan qaysilari 1949-yilda NATOga asos solgan davlatlar hisoblanadi?\n"
     "1. Turkiya; 2. AQSh; 3. Germaniya Federativ Respublikasi; 4. Buyuk Britaniya; 5. Ispaniya; 6. Fransiya.",
     ["2, 4, 6", "1, 3, 5", "1, 2, 4", "3, 5, 6"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. O‘zbekiston 1992-yil 2-martda BMT a’zosi bo‘ldi.\n"
     "2. 2022-yilda ShHT davlat rahbarlari sammiti Toshkentda o‘tkazildi.\n"
     "3. O‘zbekistonning birinchi Prezidenti Islom Karimov bo‘lgan.",
     ["to‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, noto‘g‘ri", "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Yozuvchilarni ularning asarlari bilan moslashtiring.\n"
     "1. G‘afur G‘ulom; 2. Oybek; 3. Abdulla Qahhor; 4. Hamid Olimjon.\n"
     "a) «Navoiy»; b) «Shum bola»; c) «Oygul bilan Baxtiyor»; d) «Sarob».",
     ["1-b, 2-a, 3-d, 4-c", "1-a, 2-b, 3-d, 4-c", "1-b, 2-d, 3-a, 4-c", "1-b, 2-a, 3-c, 4-d"]),
    ("Voqea va uning natijasi to‘g‘ri berilgan qatorlarni aniqlang.\n"
     "1. Kursk jangi (1943) → nemis qo‘shinlari Leningradni egalladi;\n"
     "2. Normandiyaga desant (1944) → Ikkinchi front ochildi;\n"
     "3. Berlin operatsiyasi (1945) → Yaponiya taslim bo‘ldi;\n"
     "4. Moskva ostidagi jang (1941–1942) → «blitskrig» rejasi barbod bo‘ldi.",
     ["2, 4", "1, 3", "1, 2", "3, 4"]),
    ("Sovuq urush davriga oid to‘g‘ri ma’lumotni belgilang.",
     ["SSSR 1979-yil dekabrda Afg‘onistonga qo‘shin kiritdi",
      "Varshava shartnomasi tashkiloti 1949-yilda tuzilgan",
      "Berlin devori 1961-yilda buzib tashlangan",
      "«Karib inqirozi» 1956-yilda Vengriyadagi voqealar bilan bog‘liq"]),
    ("Milliy ozodlik harakati yetakchilarini ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Mahatma Gandi; 2. Jamol Abdul Nosir; 3. Ahmad Sukarno; 4. Xo Shi Min.\n"
     "a) Suvaysh kanalini milliylashtirgan; b) Vyetnam Demokratik Respublikasini e’lon qilgan;\n"
     "c) zo‘ravonliksiz qarshilik g‘oyasini ilgari surgan; d) Indoneziya mustaqilligini e’lon qilgan.",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Germaniya qayta birlashdi;\n2. Yevro naqd muomalaga kiritildi;\n"
     "3. SSSR tarqaldi;\n4. Berlin devori quladi.",
     ["4, 1, 3, 2", "1, 4, 3, 2", "4, 3, 1, 2", "4, 1, 2, 3"]),
    ("Qaysi variantda tarixiy ma’lumotga berilgan baho to‘g‘ri qo‘yilgan?",
     ["Yangi iqtisodiy siyosat (NEP) 1921-yilda «harbiy kommunizm» o‘rniga joriy etilgan – to‘g‘ri",
      "SSSR 1922-yil dekabrda tuzilgan – noto‘g‘ri",
      "O‘zbekiston SSR 1936-yilda tuzilgan – to‘g‘ri",
      "SSSRda industrlashtirish siyosati 1985-yilda boshlangan – to‘g‘ri"]),
    ("Yangi O‘zbekiston tarixiga oid voqealarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Harakatlar strategiyasi; 2. Yangi O‘zbekistonning taraqqiyot strategiyasi; 3. Konstitutsiyaviy referendum; 4. ShHT sammiti.\n"
     "a) 2023-yil 30-aprelda o‘tkazilgan; b) 2022-yil sentabrda Samarqandda bo‘lib o‘tgan;\n"
     "c) 2017–2021-yillarga mo‘ljallangan beshta ustuvor yo‘nalish; d) 2022–2026-yillarga mo‘ljallangan yettita ustuvor yo‘nalish.",
     ["1-c, 2-d, 3-a, 4-b", "1-d, 2-c, 3-a, 4-b", "1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-b, 4-a"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) 1955-yilda tuzilgan;\n"
     "b) harbiy-siyosiy blok hisoblanadi;\n"
     "c) AQSh yetakchilik qiladi;\n"
     "d) 1991-yilda tarqatib yuborilgan;\n"
     "e) 1949-yilda Vashingtonda tuzilgan.",
     ["I-c,e; II-a,d; III-b", "I-a,d; II-c,e; III-b", "I-c,e; II-b,d; III-a", "I-b,c; II-a,d; III-e"],
     ('venn', 'NATO', 'Varshava shartnomasi')),
    ("Quyidagilardan qaysilari «qayta qurish» davri (1985–1991) voqealari hisoblanadi?\n"
     "1. Karib inqirozi; 2. Chernobil AESidagi halokat; 3. Majburiy kollektivlashtirish;\n"
     "4. «Oshkoralik» siyosati; 5. Sovet qo‘shinlarining Afg‘onistondan olib chiqilishi; 6. «Hujum» harakati.",
     ["2, 4, 5", "1, 3, 6", "2, 3, 5", "1, 4, 6"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Xitoy Xalq Respublikasi 1949-yilda e’lon qilingan.\n"
     "2. Gonkong 1997-yilda Xitoyga qaytarilgan.\n"
     "3. Koreya urushi 1960–1963-yillarda bo‘lgan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1956-yilda Suvaysh kanali milliylashtirildi",
      "1948-yilda mustaqil davlat sifatida tashkil topgan",
      "1979-yilda islom inqilobi sodir bo‘lgan",
      "1947-yilda ikki davlatga bo‘linib mustaqillikka erishgan"],
     ('map', 'mideast', 30.5, 26.5)),
]))
