# CHEMPION · Geografiya. Har daraja 30 savol: 1–10 (0,9 ball), 11–20 (1,5), 21–30 (2,6). savol|to‘g‘ri|xato|xato|xato
def T(s):
    return [x.split('|') for x in s.strip().split('\n')]


L = {}
L['68'] = T('''
Yer yuzidagi eng katta okean qaysi?|Tinch okeani|Atlantika okeani|Hind okeani|Shimoliy Muz okeani
Yerning eng katta materigi qaysi?|Yevrosiyo|Afrika|Shimoliy Amerika|Antarktida
Dunyodagi eng baland cho‘qqi qaysi?|Jomolungma (Everest)|Chogori|Elbrus|Kilimanjaro
Ekvator Yerni qaysi ikki yarimsharga ajratadi?|Shimoliy va Janubiy|G‘arbiy va Sharqiy|Materik va okean|Issiq va sovuq
Xaritada dengiz va okeanlar qaysi rangda beriladi?|ko‘k|yashil|jigarrang|sariq
O‘zbekiston poytaxti qaysi shahar?|Toshkent|Samarqand|Buxoro|Namangan
Gorizontning asosiy tomonlari nechta?|4|2|6|8
Yerning tabiiy yo‘ldoshi qaysi?|Oy|Mars|Venera|Quyosh
Qaysi asbob yordamida tomonlar aniqlanadi?|kompas|barometr|termometr|gigrometr
Dunyodagi eng katta issiq cho‘l qaysi?|Sahroi Kabir|Gobi|Qizilqum|Kalaxari
Atmosfera bosimi qaysi asbob bilan o‘lchanadi?|barometr|flyuger|gigrometr|seysmograf
Meridianlar qaysi nuqtalarni tutashtiradi?|Shimoliy va Janubiy qutblarni|ekvator nuqtalarini|sharq va g‘arbni|teng balandliklarni
Bosh meridian qaysi joydan o‘tadi?|Grinvichdan|Parijdan|Moskvadan|Toshkentdan
Yer o‘z o‘qi atrofida bir marta qancha vaqtda aylanib chiqadi?|taxminan 24 soatda|365 kunda|12 soatda|30 kunda
Zilzilani qaysi asbob qayd etadi?|seysmograf|barograf|anemometr|altimetr
O‘zbekistondagi eng uzun daryolardan biri qaysi?|Sirdaryo|Ohangaron|Chirchiq|Zarafshon
Antarktida qanday materik?|eng sovuq va muz bilan qoplangan|eng issiq|eng ko‘p aholi yashaydigan|eng kichik
Dunyodagi eng chuqur ko‘l qaysi?|Baykal|Kaspiy|Tanganika|Viktoriya
Xaritada masshtab 1:100 000 bo‘lsa, 1 sm yer yuzida qancha masofaga teng?|1 km|100 m|10 km|100 km
Amazonka daryosi qaysi materikda oqadi?|Janubiy Amerikada|Afrikada|Osiyoda|Avstraliyada
Geografik kenglik qaysi chiziqdan boshlab o‘lchanadi?|ekvatordan|bosh meridiandan|Shimoliy qutb doirasidan|180° meridiandan
Havo namligi qaysi asbob bilan o‘lchanadi?|gigrometr|barometr|flyuger|teodolit
Dunyodagi eng katta orol qaysi?|Grenlandiya|Madagaskar|Kalimantan|Yangi Gvineya
Afrikani Yevropadan qaysi bo‘g‘oz ajratib turadi?|Gibraltar|Bering|Malakka|Dreyk
Yil davomida kun va tun uzunligi deyarli teng bo‘ladigan hudud qaysi?|ekvator|qutblar|qutb doiralari|tropiklar
Okean sathidan balandlik qanday ataladi?|mutlaq balandlik|nisbiy balandlik|kenglik|uzoqlik
Tog‘larda balandlik har 1 km ortganda havo harorati o‘rtacha qanchaga pasayadi?|6 °C|1 °C|15 °C|20 °C
Qaysi qatorda faqat ichki (okeanga chiqmaydigan) suv havzalari berilgan?|Orol, Kaspiy|O‘rta dengiz, Qizil dengiz|Qora dengiz, Boltiq dengizi|Arab dengizi, Sariq dengiz
Yer po‘stining harakatsiz, barqaror qismi nima deb ataladi?|platforma|geosinklinal|rift|vulkan krateri
Mariana botig‘i qaysi okeanda joylashgan?|Tinch okeanida|Atlantika okeanida|Hind okeanida|Shimoliy Muz okeanida
''')
L['69'] = T('''
O‘zbekiston necha davlat bilan chegaradosh?|5|3|4|7
O‘zbekiston tarkibiga qaysi respublika kiradi?|Qoraqalpog‘iston Respublikasi|Tojikiston Respublikasi|Qirg‘iziston Respublikasi|Tatariston Respublikasi
O‘zbekistonning eng katta qum cho‘li qaysi?|Qizilqum|Qoraqum|Gobi|Taklamakon
Farg‘ona vodiysidagi viloyatlar qatorini toping.|Andijon, Namangan, Farg‘ona|Jizzax, Sirdaryo, Toshkent|Buxoro, Navoiy, Xorazm|Samarqand, Qashqadaryo, Surxondaryo
O‘zbekistonning eng janubiy viloyati qaysi?|Surxondaryo|Xorazm|Jizzax|Sirdaryo
«Oq oltin» deb qaysi ekin mahsuloti ataladi?|paxta|sholi|bug‘doy|kartoshka
Muruntov koni nima bilan mashhur?|oltin|ko‘mir|osh tuzi|marmar
Orol dengiziga qaysi daryolar quyiladi?|Amudaryo va Sirdaryo|Zarafshon va Chirchiq|Ili va Chu|Volga va Ural
Xorazm viloyatining markazi qaysi shahar?|Urganch|Xiva|Nukus|Termiz
O‘zbekistonning pul birligi nima?|so‘m|tenge|somoni|manat
O‘zbekistonning eng baland nuqtasi qaysi tog‘ tizmasida joylashgan?|Hisor tizmasida|Nurota tizmasida|Ugom tizmasida|Qoratepa tog‘ida
O‘zbekistonning iqlimi qanday?|keskin kontinental|dengiz iqlimi|ekvatorial|musson iqlimi
Chorvoq suv ombori qaysi viloyatda joylashgan?|Toshkent|Samarqand|Andijon|Qashqadaryo
Muborak shahri qaysi boylik bilan mashhur?|tabiiy gaz|oltin|temir rudasi|fosforit
Markaziy Osiyodagi eng katta maydonli davlat qaysi?|Qozog‘iston|O‘zbekiston|Turkmaniston|Tojikiston
Navoiy shahri qaysi sanoat tarmoqlari markazi?|kimyo va tog‘-kon|baliqchilik|kemasozlik|o‘rmonsozlik
Zomin davlat qo‘riqxonasi qaysi viloyatda?|Jizzax|Sirdaryo|Navoiy|Andijon
Asakada qaysi sanoat korxonasi joylashgan?|avtomobil zavodi|metallurgiya kombinati|neftni qayta ishlash zavodi|samolyotsozlik zavodi
Bekobod shahridagi yirik korxona qaysi?|metallurgiya kombinati|avtomobil zavodi|shakar zavodi|kemasozlik zavodi
Olmaliqda asosan qaysi metall olinadi?|mis|alyuminiy|titan|volfram
Okeanga chiqish uchun kamida ikki davlat hududidan o‘tish kerak bo‘lgan davlat qaysi?|O‘zbekiston|Qozog‘iston|Turkmaniston|Mongoliya
Sardoba (Sirdaryo viloyati) suv ombori 2020-yilda qaysi voqea bilan tanilgan?|to‘g‘oni o‘pirilishi|qurib qolishi|muzlab qolishi|ishga tushmasligi
O‘zbekistonda eng ko‘p aholi zich yashaydigan viloyat qaysi?|Andijon|Navoiy|Buxoro|Jizzax
Amudaryoning eng yirik irmoqlaridan biri qaysi?|Vaxsh|Norin|Qoradaryo|Chirchiq
Sirdaryo qaysi ikki daryoning qo‘shilishidan hosil bo‘ladi?|Norin va Qoradaryo|Panj va Vaxsh|Chirchiq va Ohangaron|Surxon va Sherobod
Sho‘rtan koni qaysi viloyatda?|Qashqadaryo|Surxondaryo|Xorazm|Toshkent
Markaziy Qizilqumdagi fosforit koni asosida nima ishlab chiqariladi?|mineral o‘g‘it|shisha|sement|qog‘oz
Qamchiq dovoni qaysi hududlarni bog‘laydi?|Toshkent viloyati va Farg‘ona vodiysini|Samarqand va Buxoroni|Surxondaryo va Qashqadaryoni|Xorazm va Qoraqalpog‘istonni
O‘zbekiston qaysi yarimsharlarda joylashgan?|Shimoliy va Sharqiy|Janubiy va Sharqiy|Shimoliy va G‘arbiy|Janubiy va G‘arbiy
Aydar-Arnasoy ko‘llar tizimi asosan qaysi daryo suvi hisobiga hosil bo‘lgan?|Sirdaryo|Amudaryo|Zarafshon|Qashqadaryo
''')
L['610'] = T('''
Maydoni bo‘yicha dunyodagi eng katta davlat qaysi?|Rossiya|Kanada|Xitoy|AQSh
Maydoni bo‘yicha dunyodagi eng kichik davlat qaysi?|Vatikan|Monako|Nauru|San-Marino
Yaponiyaning poytaxti qaysi shahar?|Tokio|Osaka|Kioto|Seul
Braziliyaning poytaxti qaysi shahar?|Brazilia|Rio-de-Janeyro|San-Paulu|Buenos-Ayres
Avstraliyaning poytaxti qaysi shahar?|Kanberra|Sidney|Melburn|Pert
Qaysi davlat bir vaqtda butun materikni egallaydi?|Avstraliya|Hindiston|Braziliya|Misr
OPEK tashkiloti qaysi mahsulot eksportchilarini birlashtiradi?|neft|paxta|g‘alla|oltin
Yevropa Ittifoqining yagona pul birligi nima?|yevro|funt sterling|frank|krona
Kanadaning poytaxti qaysi?|Ottava|Toronto|Monreal|Vankuver
Nil daryosi qaysi dengizga quyiladi?|O‘rta dengizga|Qizil dengizga|Arab dengiziga|Qora dengizga
Dengizga chiqish imkoniga ega bo‘lmagan davlatni toping.|Avstriya|Italiya|Yunoniston|Norvegiya
«Ming ko‘llar mamlakati» deb qaysi davlat ataladi?|Finlyandiya|Daniya|Niderlandiya|Belgiya
Suvaysh kanali qaysi dengizlarni bog‘laydi?|O‘rta va Qizil dengizni|Qora va Kaspiy dengizni|Boltiq va Shimoliy dengizni|Karib dengizi va Tinch okeanini
Panama kanali qaysi okeanlarni bog‘laydi?|Atlantika va Tinch|Tinch va Hind|Atlantika va Hind|Shimoliy Muz va Tinch
Urbanizatsiya nima?|shahar aholisi ulushining ortishi|qishloq xo‘jaligining rivojlanishi|aholining kamayishi|tug‘ilishning ortishi
Demografiya nimani o‘rganadi?|aholini|tog‘ jinslarini|iqlimni|daryolarni
Qaysi davlat «Katta yettilik» (G7) a’zosi?|Italiya|Hindiston|Braziliya|Xitoy
Kumush va mis qazib olishda mashhur And tog‘lari qaysi materikda?|Janubiy Amerikada|Afrikada|Yevrosiyoda|Avstraliyada
BMTning bosh qarorgohi qaysi shaharda?|Nyu-Yorkda|Jenevada|Vashingtonda|Londonda
Argentinaning poytaxti qaysi shahar?|Buenos-Ayres|Santyago|Lima|Montevideo
Yevropa bilan Osiyoni Istanbul shahrida qaysi bo‘g‘oz ajratadi?|Bosfor|Dardanell|Gibraltar|Ormuz
Fors ko‘rfazidan neft tashuvchi kemalar o‘tadigan muhim bo‘g‘oz qaysi?|Ormuz|Malakka|Bering|La-Mansh
Turkiyaning poytaxti qaysi shahar?|Anqara|Istanbul|Izmir|Antaliya
Qahva yetishtirish bo‘yicha dunyoda yetakchi davlat qaysi?|Braziliya|Misr|Kanada|Polsha
Aholisi juda zich joylashgan davlatni toping.|Bangladesh|Mongoliya|Kanada|Avstraliya
YaIM (yalpi ichki mahsulot) nima?|mamlakat ichida bir yilda yaratilgan tovar va xizmatlar qiymati|davlatning tashqi qarzi|eksport va import farqi|aholining jamg‘armasi
Skandinaviya yarimorolida joylashgan davlatlar qatorini toping.|Norvegiya, Shvetsiya|Italiya, Ispaniya|Gretsiya, Albaniya|Daniya, Niderlandiya
Janubiy Afrikaning qaysi boyligi dunyoga mashhur?|olmos va oltin|neft|osh tuzi|qo‘ng‘ir ko‘mir
ASEAN tashkiloti qaysi mintaqa davlatlarini birlashtiradi?|Janubi-Sharqiy Osiyo|Janubiy Amerika|Shimoliy Afrika|Sharqiy Yevropa
Federativ tuzilishga ega davlatni toping.|Germaniya|Fransiya|Yaponiya|O‘zbekiston
''')
L['611'] = T('''
Dunyoda aholisi 1 milliarddan ko‘p bo‘lgan ikki davlat qaysi?|Hindiston va Xitoy|Xitoy va AQSh|Hindiston va Indoneziya|AQSh va Rossiya
Global isishning asosiy sabablaridan biri nima?|issiqxona gazlarining ko‘payishi|Oyning yaqinlashishi|Yer aylanishining tezlashishi|okeanlarning sho‘rlanishi
Ozon qatlami Yerni nimadan himoya qiladi?|ultrabinafsha nurlardan|meteoritlardan|shamoldan|zilziladan
Atmosferaning eng quyi qatlami qaysi?|troposfera|stratosfera|mezosfera|termosfera
Dunyoning eng yirik yopiq suv havzasi qaysi?|Kaspiy dengizi|Orol dengizi|Baykal|Viktoriya
Demografik portlash nima?|aholi sonining juda tez ortishi|aholining ko‘chib ketishi|shaharlarning yemirilishi|o‘lim darajasining ortishi
Aholining bir davlatdan boshqasiga ko‘chishi qanday ataladi?|tashqi migratsiya|urbanizatsiya|depopulyatsiya|assimilyatsiya
Orol fojiasining asosiy sababi nima?|daryo suvlarining sug‘orishga haddan ortiq olinishi|kuchli zilzila|dengizdan neft qazish|iqlimning sovishi
Qayta tiklanadigan energiya manbaini toping.|quyosh energiyasi|ko‘mir|neft|tabiiy gaz
Sunami asosan nima natijasida hosil bo‘ladi?|suv osti zilzilasi|kuchli yomg‘ir|muz erishi|Oy tutilishi
Kioto protokoli va Parij bitimi qaysi muammoga qaratilgan?|iqlim o‘zgarishiga|yadro quroliga|terrorizmga|savdo urushlariga
Toshkent qaysi soat mintaqasida (UTC bo‘yicha)?|UTC+5|UTC+3|UTC+6|UTC+4
Grinvichda soat 12:00 bo‘lsa, 90° sharqiy uzoqlikda mahalliy vaqt necha bo‘ladi?|18:00|06:00|21:00|15:00
Bir soat mintaqasining kengligi necha gradus?|15°|10°|24°|30°
Lotin Amerikasidagi aholisi portugal tilida so‘zlashadigan yirik davlat qaysi?|Braziliya|Meksika|Argentina|Peru
Jahonda avtomobil ishlab chiqarish bo‘yicha birinchi o‘rindagi davlat qaysi?|Xitoy|Germaniya|AQSh|Yaponiya
Transmilliy korporatsiya nima?|bir necha mamlakatda faoliyat yuritadigan yirik kompaniya|davlatlararo harbiy ittifoq|xalqaro sud|faqat ichki bozor korxonasi
Xalqaro mehnat taqsimoti natijasi nima?|davlatlarning ayrim mahsulotlarga ixtisoslashuvi|savdoning to‘xtashi|barcha davlatda bir xil xo‘jalik|transportning keraksizligi
Qaysi tarmoq uchlamchi (xizmat ko‘rsatish) sektorga kiradi?|bank ishi|dehqonchilik|kon sanoati|mashinasozlik
Cho‘llanish deb nimaga aytiladi?|unumdor yerlarning cho‘lga aylanishi|cho‘llarning o‘rmonga aylanishi|daryolarning toshishi|tog‘larning yemirilishi
Izobara qanday chiziq?|bir xil atmosfera bosimli nuqtalarni tutashtiruvchi|bir xil haroratli nuqtalarni tutashtiruvchi|bir xil balandlikdagi nuqtalarni tutashtiruvchi|bir xil yog‘inli nuqtalarni tutashtiruvchi
Izoterma nimani ko‘rsatadi?|teng haroratli joylarni|teng bosimli joylarni|teng chuqurliklarni|teng yog‘inli joylarni
Passat shamollari qayerdan qayerga esadi?|tropiklardan ekvatorga|ekvatordan qutblarga|qutblardan tropiklarga|quruqlikdan qutbga
Musson shamoli yo‘nalishini qachon o‘zgartiradi?|fasllar almashganda|har kecha va kunduzda|har soatda|faqat zilzila paytida
Qaysi davlat ham Yevropada, ham Osiyoda joylashgan?|Qozog‘iston|Eron|Polsha|Misr
Yaponiya xo‘jaligining xususiyati nima?|xomashyoni chetdan olib, tayyor mahsulot eksport qilishi|boy neft konlariga tayanishi|asosan chorvachilikka tayanishi|faqat turizmga tayanishi
Shelf nima?|materikning suv ostidagi sayoz qismi|okeanning eng chuqur joyi|vulqon og‘zi|daryo o‘zani
Litosfera plitalari bir-biridan uzoqlashgan joyda nima hosil bo‘ladi?|rift va o‘rta okean tizmalari|chuqurlik tarnovi|burmali tog‘lar|delta
Aholining yosh-jins tarkibi qaysi grafik bilan ko‘rsatiladi?|yosh-jins piramidasi|klimatogramma|gidrograf|profil
Dunyo aholisi 8 milliardga qaysi yilda yetgan deb e’lon qilingan?|2022-yilda|2011-yilda|1999-yilda|2015-yilda
''')
