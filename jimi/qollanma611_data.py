# 6–11-sinf tayanch qo‘llanmasi. Har bo‘lim: 'sana|voqea', 'shaxs|nima qilgan', 'atama|izoh', adashtirmang, eslab qoling.
def T(s):
    return [x.split('|') for x in s.strip().split('\n')]


G = []


def g(no, title, sana, shaxs, atama, farq, eslab):
    G.append((no, title, sana, T(shaxs), T(atama), T(farq), eslab.strip().split('\n')))


g(6, 'Qadimgi dunyo tarixi', [('Sanalar', T('''
Mil. avv. 12–7-mingyillik|Mezolit davri
Mil. avv. 4-mingyillik|Qadimgi Sharqda ilk shahar-davlatlar
Mil. avv. XVIII asr|Xammurapi Mesopotamiyani birlashtirdi
Mil. avv. 776|Birinchi Olimpiya o‘yinlari
Mil. avv. 753|Rim shahriga asos solindi (rivoyat)
Mil. avv. 539|Kir II Bobilni egalladi
Mil. avv. 530|To‘maris Kir II ni yengdi
Mil. avv. 509|Rimda respublika o‘rnatildi
Mil. avv. 490|Marafon jangi
Mil. avv. 329–327|Spitamen qo‘zg‘oloni
Mil. avv. 221|Sin Shixuandi Xitoyni birlashtirdi
Mil. avv. 44|Yuliy Sezar o‘ldirildi
395|Rim imperiyasi ikkiga bo‘lindi
476|G‘arbiy Rim imperiyasi quladi
'''))], '''
Xammurapi|Bobil podshosi, mashhur qonunlar to‘plami
Kir II|Ahamoniylar davlatining asoschisi
Doro I|davlatni satrapliklarga bo‘lib boshqargan
To‘maris|massagetlar malikasi
Shiroq|sak cho‘poni, fors qo‘shinini cho‘lga adashtirgan
Aleksandr Makedonskiy|Sharqqa yurish qilgan sarkarda
Spitamen|So‘g‘diyonada Aleksandrga qarshi kurash boshlig‘i
Sin Shixuandi|Xitoyning birinchi imperatori
Oktavian Avgust|Rimning birinchi imperatori
Zardusht|zardushtiylik dini asoschisi
''', '''
Neolit inqilobi|terib-termachlikdan dehqonchilik va chorvachilikka o‘tish
Avesto|zardushtiylikning muqaddas kitobi
Satraplik|Ahamoniylar davlatidagi viloyat
Polis|yunon shahar-davlati
Demokratiya|xalq hokimiyati
Respublika|boshqaruv organlari saylanadigan tuzum
''', '''
Iyeroglif – Misr va Xitoy|mixxat – Mesopotamiya
Afina – demokratiya, ilm-fan|Sparta – harbiy tartib
Kir II – Bobil, massagetlar yurishi|Doro I – satrapliklar, pul islohoti
''', '''
Daryo – sivilizatsiya: Nil – Misr; Dajla va Frot – Mesopotamiya; Hind va Gang – Hindiston; Xuanxe va Yanszi – Xitoy.
Mil. avv. sanalarda son qancha katta bo‘lsa, voqea shuncha qadimiy.
Ixtirolar: Xitoy – qog‘oz, kompas; Finikiya – alifbo; Hindiston – shaxmat, raqamlar.
''')
g(7, 'O‘rta asrlar: O‘zbekiston va jahon tarixi', [('O‘zbekiston', T('''
IV–V asrlar|Xioniylar va kidariylar
V–VI asrlar|Eftaliylar davlati
VI asr o‘rtalari|Turk xoqonligi tashkil topdi
705–715|Qutaybaning Movarounnahrga yurishlari
VIII asr 70–80-yillari|Muqanna qo‘zg‘oloni
875–999|Somoniylar davlati
999|Qoraxoniylar Buxoroni egalladi
1004–1017|Xorazm Ma’mun akademiyasi (Ma’mun II davri)
1040|Dandanakon jangi: saljuqiylar g‘aznaviylarni yengdi
''')), ('Jahon', T('''
476|O‘rta asrlarning boshlanishi
622|Hijrat – musulmon yil hisobi boshi
751|Talas jangi
800|Buyuk Karl imperator deb e’lon qilindi
843|Verden shartnomasi
1096|Birinchi salib yurishi boshlandi
1206|Chingizxon mo‘g‘ul davlatining xoni deb e’lon qilindi
1215|Buyuk erkinlik xartiyasi (Angliya)
'''))], '''
Ismoil Somoniy|Somoniylar davlatini mustahkamlagan, poytaxt – Buxoro
Narshaxiy|«Buxoro tarixi» asari
Al-Xorazmiy|algebra asoschisi
Beruniy|«Hindiston», «Qadimgi xalqlardan qolgan yodgorliklar»
Ibn Sino|«Tib qonunlari»
Mahmud Koshg‘ariy|«Devonu lug‘otit-turk»
Yusuf Xos Hojib|«Qutadg‘u bilig»
Chingizxon|mo‘g‘ul davlati asoschisi
''', '''
Feod|harbiy xizmat evaziga beriladigan meros yer
Iqto|Sharqda xizmat uchun berilgan yer (daromadi)
Xalifalik|xalifa boshqargan musulmon davlati
Renessans|uyg‘onish davri
''', '''
Somoniylar – Buxoro|Qoraxoniylar – Bolasog‘un, Koshg‘ar
G‘aznaviylar – G‘azna|Xorazmshohlar – Urganch
«Qutadg‘u bilig» – Yusuf Xos Hojib|«Devonu lug‘otit-turk» – Mahmud Koshg‘ariy
''', '''
Sulolalar ketma-ketligi: Somoniylar → Qoraxoniylar va G‘aznaviylar → Saljuqiylar → Xorazmshohlar → mo‘g‘ullar.
622-yil – Hijrat, 762-yil – Bag‘dodga asos solinishi.
O‘rta asrlar chegarasi: 476-yildan XV asr oxirigacha.
''')
g(8, 'XIII–XV asrlar: mo‘g‘ullar va Temuriylar davri', [('O‘zbekiston', T('''
1218|O‘tror voqeasi
1220|Chingizxon Buxoro va Samarqandni egalladi
1221|Jaloliddinning Sind daryosi bo‘yidagi jangi
1238|Mahmud Torobiy qo‘zg‘oloni
1336|Amir Temur tug‘ildi (9-aprel)
1370|Amir Temur hokimiyatga keldi
1391, 1395|To‘xtamish ustidan g‘alabalar
1398–1399|Hindiston yurishi
1402|Anqara jangi
1405|Amir Temur O‘trorda vafot etdi
1409–1449|Ulug‘bek hukmronligi
1441–1501|Alisher Navoiy hayoti
1469–1506|Husayn Boyqaro hukmronligi
1526|Bobur Panipatda g‘alaba qozondi
''')), ('Jahon', T('''
1337–1453|Yuz yillik urush
1368|Xitoyda Min sulolasi hokimiyatga keldi
1380|Kulikovo jangi
1453|Konstantinopolning olinishi
1492|Granada olinishi – Rekonkista tugadi
'''))], '''
Jaloliddin Manguberdi|mo‘g‘ullarga qarshi kurashgan so‘nggi xorazmshoh
Amir Temur|buyuk davlat asoschisi, poytaxt – Samarqand
Ulug‘bek|rasadxona, «Ziji jadidi Ko‘ragoniy»
Navoiy|«Xamsa», o‘zbek adabiy tili asoschisi
Bobur|«Boburnoma», Boburiylar sulolasi asoschisi
Sharafiddin Ali Yazdiy|«Zafarnoma»
Kamoliddin Behzod|mashhur musavvir
''', '''
Suyurg‘ol|temuriylar davrida in’om etilgan yer-mulk
Tarxon|soliqdan ozod etilgan shaxs
Ulus|mo‘g‘ul xonlarining o‘g‘illariga bo‘lib berilgan yer va aholi
Gumanizm|insonni oliy qadriyat deb bilish
''', '''
«Zafarnoma» – Sharafiddin Ali Yazdiy|«Temur tuzuklari» – Amir Temur nomidan
Jaloliddin – Xorazmshohlar|Temur Malik – Xo‘jand mudofaasi
Anqara jangi – Boyazid I|Kundurcha va Terek – To‘xtamish
''', '''
Temur shiori: «Kuch – adolatdadir».
Ulug‘bek madrasalari: Buxoro, Samarqand, G‘ijduvon.
1370–1405 – Temur davlati: 35 yil.
''')
g(9, 'XVI–XIX asrlar: o‘zbek xonliklari va Yangi davr', [('O‘zbekiston', T('''
1500–1501|Shayboniyxon Samarqandni egalladi
1510|Shayboniyxon Marv yonida halok bo‘ldi
1557|Abdullaxon II Buxoroni egalladi
1583|Abdullaxon II xon deb e’lon qilindi
1601|Ashtarxoniylar hukmronligi boshlandi
1709|Qo‘qonda Minglar sulolasi hokimiyati
1740|Nodirshoh Buxoro va Xivaga yurish qildi
1756|Mang‘itlar hukmronligi rasman o‘rnatildi
XIX asr boshi|Xivada Qo‘ng‘irotlar sulolasi rasman hukmronligi
''')), ('Jahon', T('''
1492|Kolumb Amerikaga yetib bordi
1498|Vasko da Gama Hindistonga dengiz yo‘lini ochdi
1517|Lyuterning 95 tezisi – Reformatsiya boshi
1519–1522|Magellan ekspeditsiyasining dunyo aylanishi
1556–1605|Akbarshoh hukmronligi
1588|Ispaniyaning «Yengilmas Armada»si mag‘lub bo‘ldi
1618–1648|O‘ttiz yillik urush
1640|Angliya inqilobining boshlanishi
1688|«Shonli inqilob»
1776|AQSH Mustaqillik deklaratsiyasi
1789|Fransuz inqilobi, Bastiliyaning olinishi
1804|Napoleon imperator bo‘ldi
1815|Vaterloo jangi, Vena kongressi
1861–1865|AQSH fuqarolar urushi
1868|Yaponiyada Meydzi islohotlari
1871|Germaniya imperiyasi tashkil topdi
'''))], '''
Shayboniyxon|Shayboniylar davlati asoschisi
Abdullaxon II|mamlakatni birlashtirgan, ko‘p inshootlar qurdirgan
Imomqulixon|Ashtarxoniylar davrida tinchlik va obodonlik
Abulg‘oziy Bahodirxon|«Shajarayi turk»
Olimxon (Qo‘qon)|qo‘shinni isloh qilgan hukmdor
Nodira|shoira, Umarxon rafiqasi
Kolumb|Amerikani kashf etgan dengizchi
Martin Lyuter|Reformatsiya boshlovchisi
Napoleon Bonapart|Fransiya imperatori, «Napoleon kodeksi»
Bismark|Germaniyani birlashtirgan
''', '''
Reformatsiya|cherkovni isloh qilish harakati
Absolyutizm|cheklanmagan monarxiya
Manufaktura|qo‘l mehnatiga asoslangan, mehnat taqsimoti bor korxona
Inoq, otaliq|xonliklardagi yuqori mansablar
Mustamlaka|mustaqilligidan mahrum etilgan hudud
''', '''
Shayboniylar va Ashtarxoniylar – Buxoro|Qo‘ng‘irotlar – Xiva
Mang‘itlar – Buxoro amirligi|Minglar – Qo‘qon xonligi
Ingliz inqilobi – 1640|Fransuz inqilobi – 1789
Kolumb – Amerika|Vasko da Gama – Hindiston
''', '''
Uch xonlik va sulolalar: Buxoro – mang‘it, Xiva – qo‘ng‘irot, Qo‘qon – ming.
Buxoro hukmdorlari: Shayboniylar → Ashtarxoniylar → Mang‘itlar (S-A-M).
Sanoat to‘ntarishi Angliyada boshlangan.
''')
g(10, 'XIX asr oxiri – 1991: mustamlaka davri va XX asr', [('O‘zbekiston', T('''
1865|Toshkent bosib olindi
1867|Turkiston general-gubernatorligi tuzildi
1868|Buxoro amirligi vassalga aylandi
1873|Xiva xonligi vassalga aylandi
1876|Qo‘qon xonligi tugatildi
1898|Andijon qo‘zg‘oloni
1916|Mardikorlikka qarshi qo‘zg‘olon
1917-yil noyabr|Turkiston muxtoriyati tuzildi
1920|Xiva xonligi va Buxoro amirligi tugatildi
1924|Milliy-hududiy chegaralanish, O‘zSSR tuzildi
1937–1938|Ommaviy qatag‘on
1991-yil 31-avgust|Mustaqillik e’lon qilindi
''')), ('Jahon', T('''
1914–1918|Birinchi jahon urushi
1919|Versal tinchlik shartnomasi
1929–1933|Jahon iqtisodiy inqirozi
1939–1945|Ikkinchi jahon urushi
1945|BMT tashkil etildi
1949|NATO tuzildi; XXR e’lon qilindi
1962|Karib inqirozi
1989|Berlin devori quladi
1991|SSSR tugatildi
'''))], '''
Mahmudxo‘ja Behbudiy|jadidlar yetakchisi, «Padarkush»
Abdulla Avloniy|«Turkiy guliston yoxud axloq»
Fitrat|jadid olim va yozuvchi
Dukchi Eshon|1898-yil Andijon qo‘zg‘oloni rahbari
Fayzulla Xo‘jayev|yosh buxoroliklar yetakchisi, BXSR rahbari
Sobir Rahimov|o‘zbekistonlik general
Sharof Rashidov|O‘zbekiston rahbari (1959–1983)
Franklin Ruzvelt|«Yangi yo‘l» siyosati
''', '''
Jadidchilik|ta’lim va jamiyatni yangilash harakati
Muxtoriyat|o‘zini o‘zi boshqarish huquqi (avtonomiya)
Kollektivlashtirish|dehqon xo‘jaliklarini majburan jamoalashtirish
Sovuq urush|AQSH va SSSR o‘rtasidagi qarama-qarshilik
Totalitarizm|davlatning hamma sohani to‘liq nazorat qilishi
''', '''
Buxoro amirligi – 1868 vassal, 1920 tugatildi|Xiva xonligi – 1873 vassal, 1920 tugatildi
Qo‘qon xonligi – 1876 tugatildi|Turkiston muxtoriyati – 1918-yil fevralda tor-mor etildi
Antanta – Angliya, Fransiya, Rossiya|Uchlar ittifoqi – Germaniya, Avstriya-Vengriya, Italiya
''', '''
Bosqin tartibi: 1865 Toshkent → 1868 Buxoro → 1873 Xiva → 1876 Qo‘qon.
1917 – muxtoriyat, 1924 – O‘zSSR, 1991 – mustaqillik.
Birinchi jahon urushi 4 yil, Ikkinchi jahon urushi 6 yil davom etgan.
''')
g(11, '1991-yildan hozirgacha: Mustaqil O‘zbekiston va jahon', [('O‘zbekiston', T('''
1991-yil 1-sentyabr|Mustaqillik kuni
1991-yil 18-noyabr|Davlat bayrog‘i qabul qilindi
1992-yil 2-mart|BMTga a’zo bo‘ldi
1992-yil 2-iyul|Davlat gerbi tasdiqlandi
1992-yil 8-dekabr|Konstitutsiya qabul qilindi
1992-yil 10-dekabr|Davlat madhiyasi qabul qilindi
1994-yil 1-iyul|Milliy valyuta – so‘m muomalaga kiritildi
2017|2017–2021-yillar Harakatlar strategiyasi
2023-yil 30-aprel|Yangi tahrirdagi Konstitutsiya
''')), ('Jahon', T('''
1991-yil dekabr|MDH tuzildi
1993|Yevropa Ittifoqi (Maastrixt shartnomasi kuchga kirdi)
1995|Jahon savdo tashkiloti ish boshladi
2001-yil|Shanxay hamkorlik tashkiloti tuzildi; 11-sentyabr xuruji
2002|Yevro naqd muomalaga kirdi
2016|Buyuk Britaniyada Brexit referendumi
2020|COVID-19 pandemiyasi
'''))], '''
Islom Karimov|O‘zbekistonning Birinchi Prezidenti
Shavkat Mirziyoyev|2016-yildan O‘zbekiston Prezidenti
Abdulla Oripov|Davlat madhiyasi matni muallifi
Mutal Burhonov|Davlat madhiyasi musiqasi muallifi
Nelson Mandela|Janubiy Afrikaning birinchi qora tanli prezidenti
Margaret Tetcher|Buyuk Britaniyaning birinchi ayol bosh vaziri
''', '''
Suverenitet|davlatning mustaqil oliy hokimiyati
Globallashuv|dunyo mamlakatlarining o‘zaro bog‘liqligi kuchayishi
Integratsiya|davlatlarning iqtisodiy-siyosiy birlashuvi
Fuqarolik jamiyati|davlatdan mustaqil jamoat institutlari tizimi
''', '''
31-avgust – mustaqillik e’lon qilingan|1-sentyabr – Mustaqillik bayrami
Bayroq – 18-noyabr 1991|Gerb – 2-iyul 1992; madhiya – 10-dekabr 1992
MDH – 1991|ShHT – 2001
''', '''
Ramzlar tartibi: bayroq → gerb → Konstitutsiya → madhiya.
8-dekabr – Konstitutsiya kuni.
BMT Xavfsizlik Kengashining 5 doimiy a’zosi: AQSH, Rossiya, Xitoy, Buyuk Britaniya, Fransiya.
''')
