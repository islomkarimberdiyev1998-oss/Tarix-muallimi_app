"""5-sinf «Tarixdan hikoyalar» (eski darslik): 32–42-mavzular — sodda savollar."""
from eski5_q import q, tf

# 32-mavzu. Sohibqiron Amir Temur
K = 'e5p32'
q(K, "Amir Temur qachon tug‘ilgan?", "1336-yil 9-aprelda", "1370-yil 9-aprelda", "1394-yil 9-aprelda", "1405-yil 9-aprelda", "1336-yil 9-aprelda.")
q(K, "Amir Temur qaysi qishloqda tug‘ilgan?", "Xoja Ilg‘or qishlog‘ida", "Afshona qishlog‘ida", "Xonobod qishlog‘ida", "Kat shahrida", "Yakkabog‘ tumanidagi Xoja Ilg‘or qishlog‘ida.")
q(K, "Amir Temurning otasi kim?", "Amir Tarag‘ay Bahodir", "Shohruh Mirzo", "Alouddin Muhammad", "Chig‘atoy", "Otasi – barlos urug‘idan Amir Tarag‘ay Bahodir.")
q(K, "Amir Temurning yoshligi qaysi shaharda o‘tgan?", "Shahrisabzda", "Toshkentda", "Xivada", "Hirotda", "Yoshligi Shahrisabzda o‘tdi.")
q(K, "Amir Temur necha yoshida otasining mulkini mustaqil boshqara boshladi?", "17 yoshida", "7 yoshida", "34 yoshida", "25 yoshida", "17 yoshida.")
q(K, "Amir Temurning mo‘g‘ullarga qarshi kurashi necha yil davom etgan?", "sakkiz yil", "bir yil", "yigirma yil", "uch yil", "Ozodlik kurashi sakkiz yil davom etdi.")
q(K, "Amir Temur qachon Movarounnahr hukmdori deb e’lon qilingan?", "1370-yil 9-aprelda", "1336-yil 9-aprelda", "1395-yilda", "1402-yilda", "1370-yil 9-aprelda, 34 yoshida.")
q(K, "Amir Temur davlatining poytaxti qaysi shahar edi?", "Samarqand", "Buxoro", "Shahrisabz", "Hirot", "Samarqand davlat poytaxti etib belgilandi.")
q(K, "Amir Temur 1395-yilda kimning qo‘shinini tor-mor etdi?", "To‘xtamishxonning", "Boyazidning", "Chingizxonning", "Aleksandrning", "Oltin O‘rda hukmdori To‘xtamishxonni.")
q(K, "Amir Temur Usmonli sulton Boyazidni qaysi jangda yengdi?", "Anqara jangida", "Sind jangida", "Parvon jangida", "Kresi jangida", "1402-yilda Anqara yonida.")
q(K, "G‘arbiy Yevropada Amir Temurga qanday so‘zlar yozilgan yodgorlik o‘rnatilgan?", "«Yevropa xaloskoriga»", "«Dunyo hukmdoriga»", "«Oltin shohga»", "«Buyuk olimga»", "«Yevropa xaloskoriga».")
q(K, "Amir Temur tavalludining 660 yilligi qachon nishonlangan?", "1996-yilda", "1991-yilda", "2001-yilda", "1970-yilda", "1996-yilda YUNESCO qarori bilan.")
q(K, "Anqara hozir qaysi davlatning poytaxti?", "Turkiyaning", "Eronning", "Misrning", "Gretsiyaning", "Anqara – Turkiya poytaxti.")
tf(K, "Amir Temur haykallari Toshkent, Samarqand va Shahrisabzda o‘rnatilgan.", True, "Uch shaharda haykal o‘rnatildi.")

# 33-mavzu. Qaramlikka tushish
K = 'e5p33'
q(K, "Yurtimiz boyliklari qaysi Rossiya podshosining havasini keltirgan?", "Pyotr I", "Aleksandr II", "Nikolay II", "Ivan IV", "Rossiya podshosi Pyotr I.")
q(K, "O‘rta Osiyoga hujumga buyruq bergan Rossiya imperatori kim?", "Aleksandr II", "Pyotr I", "Nikolay I", "Yekaterina II", "1864-yilda Aleksandr II buyruq berdi.")
q(K, "O‘rta Osiyo qaysi yili to‘la bo‘ysundirildi?", "1885-yilda", "1864-yilda", "1917-yilda", "1991-yilda", "1885-yilda.")
q(K, "1898-yilda Andijonda kim boshchiligida qo‘zg‘olon ko‘tarildi?", "Muhammadali Eshon", "Madaminbek", "Muqanna", "Behbudiy", "Muhammadali Eshon boshchiligida.")
q(K, "1917-yil fevralda Rossiyada qaysi sulolaning hokimiyati barham topdi?", "Romanovlar", "Temuriylar", "Ahamoniylar", "Somoniylar", "300 yildan ortiq hukmronlik qilgan Romanovlar.")
q(K, "1917-yil 7-noyabrda Rossiyada hokimiyatni kimlar egalladi?", "kommunistlar", "jadidlar", "mo‘g‘ullar", "arablar", "Hokimiyatni kommunistlar egalladi.")
q(K, "1917-yilda milliy hukumatimiz qaysi shaharda tuzilgan edi?", "Qo‘qonda", "Toshkentda", "Samarqandda", "Buxoroda", "Qo‘qon shahrida tuzilgan milliy hukumat.")
q(K, "Milliy-ozodlik kurashiga qaysi qo‘mondonlar rahbarlik qilgan?", "Madaminbek va Shermuhammadbek", "Spitamen va Shiroq", "Jaloliddin va Temur Malik", "Kir II va Doro I", "Madaminbek va Shermuhammadbek.")
q(K, "Rossiya va sovet Rossiyasiga qaramlik qancha davom etgan?", "salkam 130 yil", "10 yil", "500 yil", "50 yil", "Qaramlik salkam 130 yil davom etdi.")
q(K, "Fayzulla Xo‘jayev qayerda tug‘ilgan?", "Buxoroda", "Toshkentda", "Samarqandda", "Xivada", "1896-yilda Buxoroda.")
q(K, "Fayzulla Xo‘jayev qaysi partiyaga a’zo bo‘lgan?", "«Yosh buxoroliklar»", "«Yosh xivaliklar»", "«Turon»", "«Oyina»", "1912-yilda «Yosh buxoroliklar» partiyasiga.")
q(K, "Buxoro amiri qachon taxtdan ag‘darildi?", "1920-yil 2-sentabrda", "1917-yil 7-noyabrda", "1925-yilda", "1938-yilda", "1920-yil 2-sentabrda.")
q(K, "F. Xo‘jayev qachon oqlandi?", "1965-yilda", "1938-yilda", "1996-yilda", "1991-yilda", "1938-yilda otildi, 1965-yilda aybsiz deb topildi.")
tf(K, "1925-yildan Turkiston zamini 5 ta davlatga bo‘lindi.", True, "Har birining nomiga «Sovet Sotsialistik» iborasi qo‘shildi.")

# 34-mavzu. O‘zbek xalqining otashqalb farzandi
K = 'e5p34'
q(K, "Sharof Rashidov qachon tug‘ilgan?", "1917-yil 6-oktabrda", "1959-yil 6-oktabrda", "1896-yil 6-oktabrda", "1983-yil 6-oktabrda", "1917-yil 6-oktabrda.")
q(K, "Sharof Rashidov qaysi shaharda tug‘ilgan?", "Jizzaxda", "Toshkentda", "Samarqandda", "Buxoroda", "Jizzaxda tug‘ildi.")
q(K, "Sharof Rashidov qaysi yillarda O‘zbekistonga rahbarlik qildi?", "1959–1983-yillarda", "1917–1938-yillarda", "1991–2016-yillarda", "1941–1945-yillarda", "1959–1983-yillar.")
q(K, "Hamqishloqlari Rashidovning otasini nima deb atashgan?", "«to‘g‘ri so‘z»", "«boy ota»", "«pahlavon»", "«usta»", "Otasi haqiqatgo‘y bo‘lgani uchun «to‘g‘ri so‘z».")
q(K, "Sharof Rashidov qaysi kasbni egallagan?", "o‘qituvchilik", "shifokorlik", "uchuvchilik", "dengizchilik", "Jizzax pedagogika texnikumida o‘qituvchilik kasbini egalladi.")
q(K, "Rashidov Moskva janglaridagi jasorati uchun qaysi orden bilan mukofotlangan?", "«Qizil Yulduz»", "«Amir Temur»", "«Mustaqillik»", "«Slava»", "«Qizil Yulduz» ordeni.")
q(K, "Sharof Rashidov tavalludining 100 yilligi qachon nishonlandi?", "2017-yilda", "1992-yilda", "2007-yilda", "1983-yilda", "2017-yilda Prezident qarori bilan.")
q(K, "Rashidovning haykali va yodgorlik majmuasi qaysi shaharda barpo etilgan?", "Jizzaxda", "Toshkentda", "Samarqandda", "Qarshida", "Jizzax shahrida.")
q(K, "Paxta bo‘yicha qo‘shib yozishning fosh bo‘lishi tarixda qanday nom oldi?", "«paxta ishi»", "«oltin ish»", "«don ishi»", "«ipak ishi»", "«Paxta ishi».")
q(K, "Qaysi asar Sharof Rashidovga tegishli?", "«Qudratli to‘lqin»", "«Xamsa»", "«Padarkush»", "«Hazrati inson»", "«G‘oliblar», «Qahrim», «Bo‘rondan kuchli», «Qudratli to‘lqin».")
q(K, "Islom Karimov Rashidovning umrini nimaga qiyoslagan?", "sandon bilan bolg‘a o‘rtasiga", "tog‘ bilan daryo o‘rtasiga", "quyosh bilan oy o‘rtasiga", "kun bilan tun o‘rtasiga", "«Uning umri sandon bilan bolg‘a o‘rtasiga qo‘yilgan edi».")
tf(K, "Sharof Rashidov nafaqat davlat arbobi, balki yozuvchi ham bo‘lgan.", True, "Undan bir qancha badiiy asarlar meros qoldi.")

# 35-mavzu. O‘zbekistonning tarixiy shaharlari
K = 'e5p35'
q(K, "O‘zbekistonning eng qadimgi shahri qaysi?", "Samarqand", "Toshkent", "Navoiy", "Nukus", "Samarqand – eng qadimgi shahar.")
q(K, "Samarqandning 2750 yilligi qachon nishonlangan?", "2007-yilda", "1997-yilda", "2009-yilda", "2002-yilda", "2007-yilda.")
q(K, "Yozma manbalarda Samarqand dastlab qanday nom bilan qayd etilgan?", "Marokand", "Kesh", "Choch", "Binkat", "Dastlab Marokand nomi bilan.")
q(K, "Samarqand qanday nom bilan ulug‘langan?", "«Dunyoning husni»", "«Ming gumbaz shahri»", "«Yashil shahar»", "«Tosh shahar»", "Samarqand – «Dunyoning husni».")
q(K, "Samarqandda nechtadan ortiq yirik tarixiy yodgorlik bor?", "70 dan ortiq", "7 dan ortiq", "700 dan ortiq", "17 ta", "70 dan ortiq yirik yodgorlik.")
q(K, "Buxoro shahri nomi qanday ma’noni anglatadi?", "«Tangri jamoli»", "«Yashil shahar»", "«Qumloq joy»", "«Tosh shahar»", "Buxoro – «Tangri jamoli».")
q(K, "Ajdodlarimiz Buxoroni yana nima deb ataganlar?", "«Ezgulik shahri»", "«Ming gumbaz shahri»", "«Dunyoning husni»", "«Yashil shahar»", "Buxoro – «Ezgulik shahri».")
q(K, "Buxoro va Xivaning 2500 yilligi qachon nishonlangan?", "1997-yilda", "2007-yilda", "2002-yilda", "1991-yilda", "1997-yilda.")
q(K, "Qaysi shaharga «Ming gumbaz shahri» iborasi ishlatiladi?", "Xivaga", "Samarqandga", "Toshkentga", "Shahrisabzga", "Xiva – «Ming gumbaz shahri».")
q(K, "Shahrisabz o‘tmishda qanday nom bilan atalgan?", "Kesh", "Marokand", "Choch", "Shosh", "Shahrisabz – o‘tmishda Kesh.")
q(K, "«Shahrisabz» so‘zi qanday ma’noni anglatadi?", "yashil shahar", "tosh shahar", "oq shahar", "katta shahar", "Shahrisabz – yashil shahar.")
q(K, "Shahrisabzdagi qaysi yodgorlik mustaqillik yillarida ta’mirlandi?", "Oqsaroy", "Registon", "Minorayi Kalon", "Ichan qal’a", "Amir Temur bunyod etgan Oqsaroy.")
q(K, "Shahrisabzning 2700 yilligi qachon nishonlangan?", "2002-yilda", "1997-yilda", "2007-yilda", "2009-yilda", "2002-yilda.")

# 36-mavzu. Toshkent – 2200 yoshda
K = 'e5p36'
q(K, "Toshkent shahri necha yillik tarixga ega?", "2200 yillik", "2750 yillik", "500 yillik", "1000 yillik", "Toshkent – 2200 yoshda.")
q(K, "Toshkentning qadimgi o‘rni qanday nomlar bilan atalgan?", "«Ming o‘rik» va «Ming o‘rik tepa»", "«Oqsaroy»", "«Registon»", "«Ichan qal’a»", "Bu joyda katta o‘rikzor bo‘lgan.")
q(K, "Toshkentning qadimgi o‘rni qaysi kanal sohilida joylashgan?", "Salor kanali", "Anhor kanali", "Bo‘zsuv kanali", "Farg‘ona kanali", "Temiryo‘l vokzali yaqinida, Salor kanali sohilida.")
q(K, "Xitoy manbalarida Toshkent qanday nom bilan tilga olinadi?", "«Shi»", "«Binkat»", "«Marokand»", "«Kesh»", "«Shi» – «Tosh shahar».")
q(K, "«Toshkent» atamasini o‘z kitobida ishlatgan bobomiz kim?", "Abu Rayhon Beruniy", "Alisher Navoiy", "Ibn Sino", "Al-Xorazmiy", "Beruniy «Hindiston» kitobida.")
q(K, "Arablar Toshkentni qanday nomlar bilan atashgan?", "Shosh, Shoshkent, Binkat", "Marokand, Kesh", "Turon, Turkiston", "Afrosiyob, Varaxsha", "Shosh, Shoshkent, Madinat ash-Shosh, Binkat.")
q(K, "Mustaqillik monumenti qachon bunyod etilgan?", "1992-yilda", "1991-yilda", "2005-yilda", "2009-yilda", "1992-yilda Mustaqillik maydonida.")
q(K, "2005-yilda Mustaqillik monumenti oldiga qanday haykal o‘rnatildi?", "«Baxtiyor ona»", "«Motamsaro ona»", "Amir Temur haykali", "Navoiy haykali", "«Baxtiyor ona» siymosi.")
q(K, "Ezgulik arkasi tepasidagi oppoq laylak nimaning timsoli?", "tinchlik va farovonlikning", "urushning", "qishning", "boylikning", "Laylak – tinchlik va farovonlik timsoli.")
q(K, "Toshkentda Amir Temurga haykal qachon o‘rnatilgan?", "1993-yilda", "1991-yilda", "1996-yilda", "2009-yilda", "1993-yilda.")
q(K, "Toshkentning 2200 yilligi qachon nishonlangan?", "2009-yilda", "2007-yilda", "1997-yilda", "2002-yilda", "2009-yilda.")
q(K, "«Binkat» so‘zi qanday ma’noni anglatadi?", "uzoqdan ko‘rinib turuvchi shahar", "tosh shahar", "yashil shahar", "suv bo‘yidagi shahar", "Binkat – uzoqdan ko‘rinib turuvchi shahar.")
tf(K, "Toshkentdan turli mamlakatlarning tangalari topilgan.", True, "Bu Toshkentning savdo markazi bo‘lganini tasdiqlaydi.")

# 37-mavzu. O‘zbekistonning tarixiy-me’moriy yodgorliklari
K = 'e5p37'
q(K, "Ismoil Somoniy maqbarasi qaysi shaharda?", "Buxoroda", "Samarqandda", "Xivada", "Toshkentda", "Buxoro shahrida.")
q(K, "Ismoil Somoniy maqbarasi qaysi asrda qurilgan?", "IX asrda", "XV asrda", "XVII asrda", "XX asrda", "IX asrda.")
q(K, "Ismoil Somoniy maqbarasining devori nimani eslatadi?", "bo‘yra to‘qimasini", "baliq tangachasini", "daraxt po‘stlog‘ini", "qush patini", "Devori bo‘yra to‘qimasini eslatadi.")
q(K, "Minorayi Kalonni kim qurdirgan?", "Arslonxon", "Ismoil Somoniy", "Ulug‘bek", "Yalangto‘sh Bahodir", "1127-yilda Arslonxon.")
q(K, "Minorayi Kalon qaysi yili qurilgan?", "1127-yilda", "1417-yilda", "1653-yilda", "1899-yilda", "1127-yilda.")
q(K, "Minorayi Kalonning balandligi qancha?", "50 metr", "5 metr", "500 metr", "120 metr", "Balandligi 50 metr.")
q(K, "«Registon» so‘zi qanday ma’noni anglatadi?", "mayda tosh to‘shalgan joy", "katta saroy", "suv havzasi", "baland minora", "Registon – shaharning markaziy maydoni, mayda tosh to‘shalgan joy.")
q(K, "Registon maydonidagi madrasalar qaysilar?", "Ulug‘bek, Sherdor, Tillakori", "Mir Arab, Ko‘kaldosh, Abdulazizxon", "Barakxon, Ko‘kaldosh, Qaffol", "Muhammad Aminxon, Olloqulixon, Islomxo‘ja", "Ulug‘bek, Sherdor va Tillakori madrasalari.")
q(K, "Sherdor va Tillakori madrasalarini kim qurdirgan?", "Yalangto‘sh Bahodir", "Ulug‘bek", "Amir Temur", "Arslonxon", "XVII asrda Samarqand hokimi Yalangto‘sh Bahodir.")
q(K, "Sherdor madrasasi peshtoqida nima tasvirlangan?", "oq ohuni quvayotgan sher", "uchayotgan burgut", "suzayotgan baliq", "chopayotgan ot", "Zarhal tusli sher oq ohuni quvayotgani tasvirlangan.")
q(K, "Tillakori madrasasi nima uchun shunday nomlangan?", "bezagiga ko‘p oltin sarflangani uchun", "tilla savdosi bo‘lgani uchun", "Tilla degan kishi qurgani uchun", "sariq g‘ishtdan qurilgani uchun", "Masjid bezagiga ko‘p oltin sarflangan.")
q(K, "Registonda qanday xalqaro festival o‘tkaziladi?", "«Sharq taronalari»", "«Ipak yo‘li»", "«Navro‘z»", "«Mustaqillik»", "«Sharq taronalari» musiqiy festivali.")
q(K, "Ichan qal’a qaysi shaharda joylashgan?", "Xivada", "Buxoroda", "Samarqandda", "Qo‘qonda", "Ichan qal’a – Xiva shahrining ichki qismi.")
q(K, "Ichan qal’a qachon «Jahon madaniy merosi» ro‘yxatiga kiritildi?", "1990-yilda", "1961-yilda", "1997-yilda", "2002-yilda", "1990-yilda YUNESCO qarori bilan.")

# 38-mavzu. Jahonning mumtoz tarixiy yodgorliklari
K = 'e5p38'
q(K, "Piza minorasi qaysi davlatda joylashgan?", "Italiyada", "Fransiyada", "Angliyada", "Hindistonda", "Italiyaning Piza shahrida.")
q(K, "Piza minorasi yana qanday nom bilan ataladi?", "«Qulayotgan minora»", "«Oltin minora»", "«Katta minora»", "«Oq minora»", "Bir tomonga og‘gani uchun «Qulayotgan minora».")
q(K, "Piza minorasi nima uchun og‘gan?", "qurilgan joy cho‘kkani uchun", "zilzila bo‘lgani uchun", "shamol egib qo‘ygani uchun", "ataylab egri qurilgani uchun", "Qurilgan joyning cho‘kishi oqibatida.")
q(K, "Tauer ko‘prigi qaysi daryo ustiga qurilgan?", "Temza", "Sena", "Tibr", "Nil", "London shahridagi Temza daryosi.")
q(K, "Tauer ko‘prigi qurilishi qachon tugallangan?", "1894-yilda", "1899-yilda", "1653-yilda", "1886-yilda", "1894-yilda.")
q(K, "Tojmahal maqbarasi qaysi davlatda?", "Hindistonda", "Eronda", "Misrda", "Turkiyada", "Hindistonning Agra shahri yaqinida.")
q(K, "Tojmahalni kim qurdirgan?", "boburiy hukmdor Shoh Jahon", "Amir Temur", "Bobur", "Ulug‘bek", "Shoh Jahon xotini Mumtoz Mahalbegim xotirasiga.")
q(K, "Tojmahal qachon qurib bitkazilgan?", "1653-yilda", "1526-yilda", "1858-yilda", "1899-yilda", "1653-yilda.")
q(K, "Eyfel minorasi nimadan ishlangan?", "metalldan", "marmardan", "g‘ishtdan", "yog‘ochdan", "Eyfel minorasi metalldan ishlangan.")
q(K, "Eyfel minorasi qaysi shaharda?", "Parijda", "Londonda", "Rimda", "Nyu-Yorkda", "Parij shahrida.")
q(K, "Ozodlik haykali qaysi shaharda turibdi?", "Nyu-Yorkda", "Parijda", "Londonda", "Vashingtonda", "AQShning Nyu-York shahrida.")
q(K, "Ozodlik haykali qaysi xalqning sovg‘asi?", "fransuz xalqining", "ingliz xalqining", "italyan xalqining", "nemis xalqining", "Fransuz xalqidan Amerika xalqiga do‘stlik ramzi.")
q(K, "AQSh qachon tashkil topgan?", "1776-yilda", "1886-yilda", "1492-yilda", "1918-yilda", "AQSh 1776-yilda tashkil topgan.")
q(K, "Ozodlik ma’budasi tojidagi 7 nur nimaning ramzi?", "7 dengiz va 7 qit’aning", "7 kunning", "7 yulduzning", "7 shaharning", "7 dengiz va 7 qit’a ramzi.")

# 39-mavzu. Birinchi jahon urushi
K = 'e5p39'
q(K, "Birinchi jahon urushi qachon boshlangan?", "1914-yilda", "1939-yilda", "1918-yilda", "1905-yilda", "1914-yilda boshlandi.")
q(K, "Birinchi jahon urushi qachon tugagan?", "1918-yilda", "1914-yilda", "1945-yilda", "1920-yilda", "1918-yil kuzida tugadi.")
q(K, "Germaniya, Avstriya-Vengriya va Italiya ittifoqi qanday atalgan?", "«Uchlar ittifoqi»", "«Antanta»", "BMT", "«Oltin O‘rda»", "«Uchlar ittifoqi».")
q(K, "Buyuk Britaniya, Fransiya va Rossiya ittifoqi qanday atalgan?", "«Antanta»", "«Uchlar ittifoqi»", "NATO", "«Yosh buxoroliklar»", "«Antanta».")
q(K, "Urush qaysi davlatning Serbiyaga hujumi bilan boshlandi?", "Avstriya-Vengriyaning", "Germaniyaning", "Rossiyaning", "Italiyaning", "Avstriya-Vengriyaning Serbiyaga hujumi bilan.")
q(K, "Birinchi jahon urushi nechta davlatni o‘z domiga tortdi?", "38 ta", "8 ta", "60 ta", "100 ta", "Dunyoning 38 davlati.")
q(K, "Birinchi jahon urushida qanday yangi qurol qo‘llanilgan?", "tank", "o‘q-yoy", "qilich", "nayza", "Suvosti kemasi, xlorli gaz va tanklar.")
q(K, "Germaniya suvosti kemasi hujum qilgan yo‘lovchi kemasi qanday nomlangan?", "«Luzitaniya»", "«Titanik»", "«Mariya»", "«Avrora»", "2000 dan ortiq yo‘lovchili «Luzitaniya».")
q(K, "Urush natijasida qaysi davlat dunyoning yetakchi davlatiga aylandi?", "AQSh", "Germaniya", "Italiya", "Avstriya", "AQSh qurol sotish va qarz berish evaziga boyidi.")
q(K, "Birinchi jahon urushida qancha kishi halok bo‘ldi?", "10 million", "1 million", "60 million", "100 ming", "10 million kishi halok bo‘ldi.")
q(K, "Boshqa davlatlar hududini zo‘rlik bilan bosib olgan davlatlar nima deyiladi?", "mustamlakachi davlatlar", "mustaqil davlatlar", "ittifoqchi davlatlar", "betaraf davlatlar", "Mustamlakachi davlatlar.")
tf(K, "Birinchi jahon urushi Germaniya va uning ittifoqchilarining mag‘lubiyati bilan tugadi.", True, "1918-yil kuzida Germaniya mag‘lub bo‘ldi.")

# 40-mavzu. Ikkinchi jahon urushi
K = 'e5p40'
q(K, "1933-yilda Germaniyada hokimiyatga kim keldi?", "Adolf Gitler", "Napoleon", "Bismark", "Vilgelm II", "Adolf Gitler yakka hukmronlik o‘rnatdi.")
q(K, "Ikkinchi jahon urushi qachon boshlangan?", "1939-yil 1-sentabrda", "1914-yil 1-avgustda", "1941-yil 22-iyunda", "1945-yil 8-mayda", "1939-yil 1-sentabrda Germaniya Polshaga hujum qildi.")
q(K, "Germaniya urushni qaysi davlatga hujum qilib boshladi?", "Polshaga", "Fransiyaga", "Angliyaga", "Italiyaga", "Polshaga hujum qildi.")
q(K, "Polsha necha kunda taslim bo‘ldi?", "17 kunda", "7 kunda", "70 kunda", "1 yilda", "Polsha 17 kunda taslim bo‘ldi.")
q(K, "Germaniya Sovet Ittifoqiga qachon hujum qildi?", "1941-yil 22-iyunda", "1939-yil 1-sentabrda", "1940-yil 22-iyunda", "1944-yil 9-mayda", "1941-yil 22-iyunda.")
q(K, "Germaniya qachon so‘zsiz taslim bo‘ldi?", "1945-yil 8-mayda", "1945-yil 2-sentabrda", "1944-yil 8-mayda", "1918-yil 8-mayda", "1945-yilning 8-mayi.")
q(K, "Yaponiya taslim bo‘lgani haqidagi hujjat qachon imzolangan?", "1945-yil 2-sentabrda", "1945-yil 8-mayda", "1941-yil 7-dekabrda", "1939-yil 1-sentabrda", "2-sentabr kuni.")
q(K, "Ikkinchi jahon urushi necha yil davom etgan?", "6 yil", "4 yil", "10 yil", "2 yil", "Urush 6 yil davom etdi.")
q(K, "Ikkinchi jahon urushida nechtadan ortiq davlat qatnashgan?", "60 dan", "38 dan", "10 dan", "100 dan", "60 dan ortiq davlat.")
q(K, "Ikkinchi jahon urushida qancha kishi halok bo‘ldi?", "60 mln dan ortiq", "10 mln", "1 mln", "600 ming", "60 mln dan ortiq kishi.")
q(K, "Gitler Germaniyasi qaysi davlatlar bilan ittifoq tuzgan?", "Italiya va Yaponiya", "Angliya va Fransiya", "AQSh va Rossiya", "Polsha va Chexiya", "Italiya va Yaponiya bilan.")
q(K, "1946-yilgi xalqaro sudda nechta jinoyatchi o‘lim jazosiga hukm qilindi?", "12 nafari", "2 nafari", "100 nafari", "50 nafari", "12 nafari o‘lim jazosiga.")
tf(K, "Ikkinchi jahon urushi uni boshlagan davlatlarning mag‘lubiyati bilan tugadi.", True, "Germaniya va Yaponiya taslim bo‘ldi.")

# 41-mavzu. O‘zbekistonning buyuk g‘alabaga qo‘shgan hissasi
K = 'e5p41'
q(K, "Urushda O‘zbekistondan qancha jangchi qatnashgan?", "1 million 500 mingdan ortiq", "15 ming", "150 ming", "15 million", "1,5 milliondan ortiq jangchi.")
q(K, "O‘zbekiston urush yillarida frontga nechta samolyot yetkazib berdi?", "2100 ta", "210 ta", "21 ta", "21000 ta", "2100 ta samolyot.")
q(K, "Urush yillarida O‘zbekistonda nechta yangi korxona qurildi?", "280 ta", "28 ta", "2800 ta", "8 ta", "280 ta yangi korxona.")
q(K, "Urush yillarida qishloqda erkaklar o‘rnini kimlar egalladi?", "ayollar va bolalar", "chet elliklar", "harbiylar", "hech kim", "Ayollar va bolalar.")
q(K, "O‘zbekistonga ko‘chirib keltirilganlarning qanchasi yetim bolalar edi?", "200 ming nafari", "2 ming nafari", "20 nafari", "2 million nafari", "200 ming nafar yetim bola.")
q(K, "Toshkentlik qaysi oila 13 nafar bolani farzandlikka olgan?", "Shomahmudovlar", "Rashidovlar", "Zokirovlar", "Rahimovlar", "Shomahmudovlar oilasi.")
q(K, "Nechta o‘zbekistonlik «Sovet Ittifoqi Qahramoni» unvoniga sazovor bo‘ldi?", "280 nafari", "28 nafari", "2800 nafari", "8 nafari", "280 nafari.")
q(K, "Urushda halok bo‘lgan toshkentlik general-mayor kim?", "Sobir Rahimov", "Sharof Rashidov", "Yo‘ldosh Oxunboboyev", "Fayzulla Xo‘jayev", "General-mayor Sobir Rahimov.")
q(K, "O‘zbekistonda 9-may qanday kun deb belgilangan?", "«Xotira va qadrlash kuni»", "«Mustaqillik kuni»", "«Bilimlar kuni»", "«Navro‘z»", "9-may – Xotira va qadrlash kuni.")
q(K, "«Xotira maydoni»dagi haykal qanday nomlanadi?", "«Motamsaro ona»", "«Baxtiyor ona»", "«Ozodlik ma’budasi»", "«Matonat madhiyasi»", "«Motamsaro ona» haykali.")
q(K, "Zulfiya aya Zokirova urushda nechta o‘g‘lidan judo bo‘lgan?", "beshta", "bitta", "ikkita", "o‘nta", "Besh o‘g‘lidan judo bo‘lgan.")
q(K, "Urush harakatlari ketayotgan hudud nima deyiladi?", "front", "mustamlaka", "arxiv", "port", "Front – urush harakatlari ketayotgan hudud.")
tf(K, "Buyuk g‘alabaning 75 yilligi 2020-yilda nishonlandi va Toshkentda G‘alaba bog‘i bunyod qilindi.", True, "2020-yil 9-mayda nishonlandi.")

# 42-mavzu. Bir yodgorlik tarixi
K = 'e5p42'
q(K, "Urush yillarida O‘zbekistonga necha nafar bola olib kelingan?", "200 ming", "2 ming", "20 ming", "2 million", "Bir milliondan ortiq odam, shu jumladan 200 ming bola.")
q(K, "«Hazrati inson» kitobining muallifi kim?", "Rahmat Fayziy", "G‘afur G‘ulom", "Abdulla Oripov", "Sharof Rashidov", "Yozuvchi Rahmat Fayziy.")
q(K, "Hikoyada Mahkam aka asrab olgan bolaning ismi nima?", "Vitya", "Seryoja", "Vova", "Shuhrat", "Sepkilli bola – Vitya.")
q(K, "«Xalqlar do‘stligi yodgorligi» kimlar sharafiga o‘rnatilgan?", "Shomahmudovlar oilasi", "Samadovlar oilasi", "Rashidovlar oilasi", "Zokirovlar oilasi", "13 nafar yetimni asrab olgan Shomahmudovlar oilasi.")
q(K, "Shomahmudovlar oilasi boshlig‘ining ismi nima?", "Shoahmad Shomahmudov", "Hamid Samadov", "Mahkam aka", "Sobir Rahimov", "Shoahmad Shomahmudov (1890–1970).")
q(K, "Shoahmad Shomahmudovning turmush o‘rtog‘i kim edi?", "Bahriniso Akramova", "Sanobar aya", "Zulfiya Zokirova", "Xursand Rashidova", "Bahriniso Akramova.")
q(K, "Shomahmudovlar qayerda mehnat qilganlar?", "temirchilik birlashmasida", "maktabda", "kasalxonada", "teatrda", "Temirchilik birlashmasida.")
q(K, "Bahriniso opaga qanday unvon berilgan?", "«Qahramon ona»", "«Xalq shoiri»", "«O‘zbekiston Qahramoni»", "«Akademik»", "«Qahramon ona» unvoni.")
q(K, "Samarqandlik qaysi oila ham 13 nafar yetimni farzandlikka olgan?", "Samadovlar", "Shomahmudovlar", "Rashidovlar", "Rahimovlar", "Hamid va Sanobar Samadovlar oilasi.")
q(K, "«Sen yetim emassan» she’rini kim yozgan?", "G‘afur G‘ulom", "Abdulla Oripov", "Hamid Olimjon", "Alisher Navoiy", "Xalq shoiri G‘afur G‘ulom.")
q(K, "«Xalqlar do‘stligi yodgorligi» qaysi shaharda?", "Toshkentda", "Samarqandda", "Buxoroda", "Jizzaxda", "Toshkentdagi «Xalqlar do‘stligi» maydonida.")
tf(K, "Shomahmudovlar asrab olgan bolalar turli millatlarga mansub bo‘lgan.", True, "Rus, ukrain, tatar, moldavan, chuvash, yahudiy, qozoq va o‘zbek bolalar.")
