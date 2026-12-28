# Metodik qo‘llanma: 10-sinf Jahon tarixi (2022) – darslikda yo‘q qo‘shimcha ma’lumotlar, 1–4-qismlar.
# Darslik testlari (questions.json / questions2.json, 10-sinf) bilan ustma-ust tushgan savollar olib tashlangan.
# Ishga tushirish: python3 jimi/metod10j.py  → sections.metodik.grades['10'].books.jahon.topics (m10j1–m10j4)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from metod10j_lib import Topic, save_metodik

# ---------------- 1-qism ----------------
t = Topic('m10j1', '1-qism. XIX asr oxiri – XX asr boshlarida jahon mamlakatlari (1–8-mavzular)')
t.P('Metodik qo‘llanmaga ko‘ra, elektrodvigatel, elektr lampa va telefondan sal keyinroq qaysi vosita kashf etildi?',
    ['Radio', 'Telegraf', 'Bug‘ mashinasi', 'Fonograf'],
    '1870-yillari elektrodvigatel, elektr lampa, telefon, sal keyinroq esa radio kashf etildi.')
t.P('1905-yil 9-yanvar kuni Qishki saroyga qarab necha ming kishidan iborat xalq yo‘l oldi?',
    ['200 ming', '20 ming', '100 ming', '500 ming'],
    '1905-yil 9-yanvar kuni 200 ming kishidan iborat xalq Qishki saroyga qarab yo‘l oldi.')
t.P('1905-yil 9-yanvar voqealari tarixda qanday nom bilan qoldi?',
    ['“Qonli yakshanba”', '“Qonli juma”', '“Bostirilgan bahor”', '“Oktyabr to‘ntarishi”'],
    '“Qonli yakshanba” butun Rossiyani g‘azabga keltirdi, podshoga bo‘lgan ishonchga putur yetdi.')
t.P('“Qonli yakshanba” voqealari kutilmaganda nimaning boshlanishi bo‘lib qoldi?',
    ['Birinchi rus inqilobining', 'Birinchi jahon urushining', 'Rus-yapon urushining', 'Fevral inqilobining'],
    'Qo‘llanmaga ko‘ra, 9-yanvar voqealari kutilmaganda birinchi rus inqilobining boshlanishi bo‘lib qoldi.')
t.P('1905-yil 9-yanvarda Qishki saroy tomon yo‘l olgan xalq qayerga yurish qilgan?',
    ['Qishki saroyga', 'Kreml saroyiga', 'Davlat dumasiga', 'Admiraltiyaga'],
    '200 ming kishidan iborat xalq Qishki saroyga qarab yo‘l oldi.')
t.P('1871-yilda Yaponiyada qanday jarayon yakunlandi?',
    ['Mamlakatning yagona davlatga birlashish jarayoni', 'Yaponiyaning Koreyani bosib olishi', 'Yaponiya konstitutsiyasining qabul qilinishi', 'Xitoy bilan urushning tugashi'],
    'Metodik qo‘llanmaga ko‘ra, 1871-yilda Yaponiyaning yagona davlatga birlashish jarayoni yakunlandi.')
t.P('Yaponiyaning yagona davlatga birlashish jarayoni qaysi yilda yakunlandi?',
    ['1871-yilda', '1853-yilda', '1889-yilda', '1905-yilda'],
    '1871-yilda Yaponiyaning yagona davlatga birlashish jarayoni yakunlandi.')
t.P('Rasizm (irqchilik) mafkurasi haqidagi qo‘shimcha ma’lumot qaysi mintaqa tarixiga oid mavzuda berilgan?',
    ['Afrika mamlakatlari', 'Lotin Amerikasi', 'Yaponiya va Xitoy', 'Sharqiy Yevropa'],
    'Bu ma’lumot “Afrika mamlakatlarida mustamlakachilik va taraqqiyot muammolari” mavzusiga oid.')
t.TF('Liberal kayfiyatdagi ziyolilarning qon to‘kilishining oldini olishga qaratilgan harakatlari 1905-yil 9-yanvarda e’tiborga olinmadi.', True,
     'Qo‘llanmada ziyolilarning qon to‘kilishining oldini olishga qaratilgan harakatlari e’tiborga olinmagani aytilgan.')
t.TF('“Qonli yakshanba” voqealaridan keyin podshoga bo‘lgan ishonch yanada mustahkamlandi.', False,
     'Aksincha, “Qonli yakshanba” butun Rossiyani g‘azabga keltirdi, podshoga bo‘lgan ishonchga putur yetdi.')
t.M3('1905-yil 9-yanvar voqealari ish tashlashlarning mislsiz oshishiga olib keldi.',
     '1871-yilda Yaponiyaning yagona davlatga birlashish jarayoni boshlandi.',
     'Radio elektr lampadan sal keyinroq kashf etilgan.',
     (1, 0, 1),
     'I va III to‘g‘ri. II noto‘g‘ri: 1871-yilda birlashish jarayoni boshlangan emas, yakunlangan.')
t.VN('1905-yil 9-yanvarda Qishki saroy tomon yurgan xalqqa qarshi qon to‘kilishi (“Qonli yakshanba”).',
     'Birinchi rus inqilobi boshlanib, ish tashlashlar mislsiz oshdi',
     ['Rossiyada krepostnoylik huquqi bekor qilindi', 'Podsho hokimiyatiga ishonch mustahkamlandi', 'Rossiya Birinchi jahon urushidan chiqdi'],
     '“Qonli yakshanba” birinchi rus inqilobining boshlanishi bo‘lib qoldi va ish tashlashlarning mislsiz oshishiga olib keldi.')
t.MS('Ma’lumotlarni mavzular bilan moslashtiring.',
     [('1905-yil 9-yanvar voqealari', 'Sharqiy Yevropa va Rossiya'),
      ('1871-yilda yagona davlatga birlashish yakunlandi', 'Yaponiya, Xitoy va Hindiston'),
      ('Rasizm mafkurasining shakllanishi', 'Afrika mamlakatlari'),
      ('Elektr lampa va telefonning kashf etilishi', 'Industrial sivilizatsiyaning qaror topishi')],
     'Lotin Amerikasi mamlakatlari',
     'Har bir qo‘shimcha ma’lumot qo‘llanmada tegishli mavzu ostida berilgan.')

# ---------------- 2-qism ----------------
t = Topic('m10j2', '2-qism. Jahon urushlari oralig‘ida (9–14-mavzular)')
t.P('Bolqon urushlariga yakun yasagan Buxarest tinchlik shartnomasi qaysi yilda tuzilgan?',
    ['1913-yilda', '1912-yilda', '1914-yilda', '1918-yilda'],
    'Buxarest tinchlik shartnomasi 1913-yilda tuzilib, Bolqon urushlariga yakun yasagan.')
t.P('Buxarest tinchlik shartnomasiga ko‘ra, Bolgariya Ruminiyaga qaysi hududni berdi?',
    ['Janubiy Dobrujani', 'G‘arbiy Frakiyani', 'Makedoniyaning shimoliy qismini', 'Adrianopolni'],
    'Shartnomaga ko‘ra, Bolgariya Ruminiyaga Janubiy Dobrujani berdi.')
t.P('Buxarest shartnomasiga ko‘ra, Turkiyaga qaysi shahar qaytarildi?',
    ['Adrianopol (Edirne)', 'Salonika', 'Sofiya', 'Belgrad'],
    'Bolgariya Turkiyaga Adrianopol (Edirne)ni qaytarishga majbur bo‘ldi.')
t.P('Buxarest shartnomasiga ko‘ra, Makedoniya shimoliy qismining deyarli hammasi qaysi davlatga berildi?',
    ['Serbiyaga', 'Gretsiyaga', 'Ruminiyaga', 'Turkiyaga'],
    'Bolgariya Serbiyaga Makedoniya shimoliy qismining deyarli hammasini berishga majbur bo‘ldi.')
t.P('XIX asrning 80–90-yillarida xalqaro vaziyatning yomonlashuvi nimaga olib keldi?',
    ['Ikkita ittifoqning paydo bo‘lishiga', 'Millatlar Ligasining tuzilishiga', 'Bolqon urushlarining tugashiga', 'Mustamlakalarning ozod etilishiga'],
    'XIX asrning 80–90-yillarida xalqaro vaziyatning yomonlashuvi ikkita ittifoqning paydo bo‘lishiga olib keldi.')
t.P('1916-yilda dengizda qaysi davlatlar o‘rtasida harbiy to‘qnashuv sodir bo‘ldi?',
    ['Germaniya va Buyuk Britaniya', 'Rossiya va Turkiya', 'Fransiya va Italiya', 'AQSH va Yaponiya'],
    '1916-yil dengizda Germaniya va Buyuk Britaniyaning harbiy to‘qnashuvi sodir bo‘ldi.')
t.P('Ittifoqchilaridan ayrilgan Germaniya Antanta bilan shartnomani qayerda imzoladi?',
    ['Kompyen o‘rmonida', 'Versal saroyida', 'Brest-Litovskda', 'Buxarestda'],
    'Germaniya Kompyen o‘rmonida Antanta bilan shartnoma imzolashga majbur bo‘ldi va Birinchi jahon urushi yakunlandi.')
t.P('Qaysi voqea “yangi tarix” bilan “eng yangi tarix” o‘rtasidagi chegara sifatida qaraladi?',
    ['Birinchi jahon urushi', 'Fransuz inqilobi', 'Ikkinchi jahon urushi', 'Vena kongressi'],
    'G‘arb jamiyatini chuqur inqirozga olib kelgan Birinchi jahon urushiga “yangi tarix” bilan “eng yangi tarix” o‘rtasidagi chegara sifatida qaraladi.')
t.P('1930-yillardan hokimiyatga kelgan fashistik va natsistik partiyalar o‘z oldiga qanday maqsad qo‘ydi?',
    ['O‘ch olish va dunyoni qayta bo‘lish', 'Xalqaro muammolarni tinch yo‘l bilan hal qilish', 'Mustamlakalarga mustaqillik berish', 'Qurollanishni cheklash'],
    'Fashistik va natsistik partiyalar o‘ch olish va dunyoni qayta bo‘lishni maqsad qilib qo‘ydilar. Bu yangi jahon urushiga olib keldi.')
t.P('O‘zbekistonga evakuatsiya qilinganlarning qanchasi bolalar edi?',
    ['200 mingdan oshig‘i', '50 mingga yaqini', '1 mln dan oshig‘i', '20 mingga yaqini'],
    'Evakuatsiya qilingan 1 mln dan oshiq kishidan 200 mingdan oshig‘i bolalar edi; ular o‘zbek oilalarida boshpana va mehr topdi.')
t.P('Fashistik rejimlar tomonidan necha million yahudiy o‘ldirildi?',
    ['6 mln', '3 mln', '1 mln', '10 mln'],
    'Fashistik rejimlar tomonidan 6 mln yahudiy o‘ldirildi, bu Yevropadagi yahudiylarning 60% dan oshig‘i edi.')
t.P('Yahudiylarni tahqirlash va yo‘q qilish jarayoni qanday nom oldi?',
    ['Xolokost', 'Apartheid', 'Deportatsiya', 'Anshlyus'],
    'Yahudiylarni tahqirlash va yo‘q qilish jarayoni xolokost degan nom oldi.')
t.P('Germaniya hududida majburiy ishlatish uchun qancha sovet kishisi olib ketildi?',
    ['3 mln', '6 mln', '1 mln', '500 ming'],
    'Germaniya hududida majburiy ishlatish uchun 3 mln sovet kishilari olib ketildi.')
t.P('BMT Ustavi qabul qilingan San Fransisko konferensiyasida nechta davlat vakillari ishtirok etdi?',
    ['50 ta', '26 ta', '100 ta', '15 ta'],
    'BMT Ustavi 50 ta davlat vakillari ishtirokidagi San Fransisko konferensiyasida (1945-yil aprel – iyun) qabul qilingan.')
t.P('BMT Ustavi qaysi hujjatning asosiy g‘oyalarini o‘zida aks ettirgan?',
    ['Atlantik xartiyaning', 'Versal shartnomasining', 'Myunxen kelishuvining', 'Vena kongressi yakuniy aktining'],
    'BMT Ustavi Atlantik xartiyaning asosiy g‘oyalarini o‘zida aks ettirgan hujjatdir.')
t.TF('Ikkinchi jahon urushida havodan qilingan bombardimonlar va qirg‘inlar natijasida halok bo‘lgan tinch aholi soni harbiy xizmatchilarnikidan kam emasdi.', True,
     'Qo‘llanmada Birinchi jahon urushidan farqli ravishda tinch aholi qurbonlari harbiylarnikidan kam emasligi ta’kidlangan.')
t.TF('Fashistlar tomonidan o‘ldirilgan 6 mln yahudiy Yevropadagi yahudiylarning 30% ini tashkil etgan.', False,
     'Noto‘g‘ri: bu Yevropadagi yahudiylarning 60% dan oshig‘i edi.')
t.TF('1920-yillarda xalqaro muammolarni tinch yo‘l bilan hal qilish istagi yetakchi davlatlar hukumatlari faoliyatida ustuvor yo‘nalish bo‘ldi.', True,
     '1920-yillari Birinchi jahon urushining kishilar ongiga ta’siri tufayli tinch yo‘l bilan hal qilish istagi ustuvor edi.')
t.M3('Buxarest shartnomasiga ko‘ra, Gretsiyaga Makedoniyaning janubiy qismi va G‘arbiy Frakiyaning bir qismi berildi.',
     'Urush yillari SSSRning frontga yaqin hududlaridan ko‘plab sanoat korxonalari O‘zbekistonga ko‘chirib keltirildi.',
     'San Fransisko konferensiyasi 1945-yil sentyabr – dekabr oylarida bo‘lib o‘tdi.',
     (1, 1, 0),
     'I va II to‘g‘ri. III noto‘g‘ri: konferensiya 1945-yil aprel – iyun oylarida bo‘lgan.')
t.VN('Ittifoqchilaridan ayrilgan Germaniya Kompyen o‘rmonida Antanta bilan shartnoma imzoladi.',
     'Birinchi jahon urushi yakunlandi',
     ['Bolqon urushlari tugadi', 'Uchlar ittifoqi tuzildi', 'Ikkinchi jahon urushi boshlandi'],
     'Ana shu tariqa Birinchi jahon urushi yakunlandi.')
t.VN('1930-yillardan hokimiyatga kelgan fashistik va natsistik partiyalar o‘ch olish va dunyoni qayta bo‘lishni maqsad qilib qo‘ydi.',
     'Yangi jahon urushi kelib chiqdi',
     ['Xalqaro muammolar tinch yo‘l bilan hal qilindi', 'Bolqon urushlariga yakun yasaldi', 'Antanta tuzildi'],
     'Qo‘llanmaga ko‘ra, bu yangi jahon urushiga olib keldi.')
t.VN('Uzoq davom etgan Birinchi jahon urushi.',
     'Antantaning harbiy-iqtisodiy kuchsizlanishi',
     ['Antantaning harbiy-iqtisodiy qudrati keskin oshdi', 'Uchlar ittifoqining kengayishi', 'Germaniyaning hududiy kengayishi'],
     'Qo‘llanmada uzoq davom etgan urush Antantaning harbiy-iqtisodiy kuchsizlanishiga olib kelgani aytilgan.')
t.XR(['Uchlar ittifoqining tuzilishi',
      'Buxarest tinchlik shartnomasining tuzilishi',
      'Germaniya va Buyuk Britaniyaning dengizdagi harbiy to‘qnashuvi',
      'Germaniya va Antanta o‘rtasida sulh tuzilishi',
      'San Fransisko konferensiyasi'],
     'To‘g‘ri tartib: 1882-yil – Uchlar ittifoqi; 1913-yil – Buxarest shartnomasi; 1916-yil – dengizdagi to‘qnashuv; 1918-yil 11-noyabr – sulh; 1945-yil aprel – iyun – San Fransisko konferensiyasi.')
t.MS('Buxarest tinchlik shartnomasiga ko‘ra davlatlarni ularga berilgan (qaytarilgan) hududlar bilan moslashtiring.',
     [('Ruminiya', 'Janubiy Dobruja'),
      ('Gretsiya', 'Makedoniyaning janubiy qismi va G‘arbiy Frakiyaning bir qismi'),
      ('Serbiya', 'Makedoniya shimoliy qismining deyarli hammasi'),
      ('Turkiya', 'Adrianopol (Edirne)')],
     'Bosniya va Gersegovina',
     '1913-yilgi Buxarest shartnomasiga ko‘ra, Bolgariya bu hududlarni qo‘shnilariga berishga majbur bo‘ldi.')
t.VENN('Birinchi jahon urushi', 'Ikkinchi jahon urushi',
       ['Kompyen o‘rmonida sulh bilan yakunlandi (1918)', 'Germaniya va Buyuk Britaniyaning dengizdagi to‘qnashuvi (1916)'],
       ['Xolokost – 6 mln yahudiyning o‘ldirilishi', '280 nafar o‘zbekistonlik Sovet Ittifoqi Qahramoni bo‘ldi'],
       ['Germaniya mag‘lubiyatga uchradi', 'Jahon miqyosidagi urush bo‘ldi'],
       'Kompyen sulhi va 1916-yilgi dengiz to‘qnashuvi – Birinchi jahon urushiga; xolokost va 280 qahramon – Ikkinchi jahon urushiga; Germaniyaning mag‘lubiyati va jahon miqyosi – ikkalasiga xos.')

# ---------------- 3-qism ----------------
t = Topic('m10j3', '3-qism. 1945–1991-yillarda Yevropa va Shimoliy Amerika (15–24-mavzular)')
t.P('“Temir parda” haqidagi tarixiy hujjatda u qaysi chiziq bo‘ylab tushirilgani aytiladi?',
    ['Boltiq dengizidagi Shtettindan Adriatikadagi Triestgacha', 'Shimoliy dengizdan Qora dengizgacha', 'Berlindan Vladivostokkacha', 'Varshavadan Afinagacha'],
    'Hujjatda: “Boltiq dengizidagi Shtettendan Adriatikadagi Triestgacha qit’ada temir parda tushirildi”, deyiladi.')
t.P('“Temir parda” hujjatiga ko‘ra, qaysi shaharlar sovetlar doirasida qolgan?',
    ['Varshava, Praga, Budapesht, Sofiya', 'London, Parij, Rim, Madrid', 'Afina, Lissabon, Oslo, Kopengagen', 'Stokgolm, Xelsinki, Bern, Dublin'],
    'Hujjatda Varshava, Berlin, Praga, Vena, Budapesht, Belgrad, Buxarest, Sofiya sovetlar doirasida qolgani aytilgan.')
t.P('1991-yil yanvarda O‘zaro iqtisodiy yordam kengashi (O‘IYK) qanday tashkilotga aylantirildi?',
    ['Xalqaro iqtisodiy hamkorlik tashkilotiga', 'Yevropa iqtisodiy hamjamiyatiga', 'Mustaqil Davlatlar Hamdo‘stligiga', 'Varshava shartnomasi tashkilotiga'],
    '1991-yil yanvarda O‘IYK Xalqaro iqtisodiy hamkorlik tashkilotiga aylantirildi.')
t.P('O‘IYK (Xalqaro iqtisodiy hamkorlik tashkiloti) rasman qachon o‘z faoliyatini yakunladi?',
    ['1991-yil iyunda', '1991-yil yanvarda', '1989-yil noyabrda', '1992-yil dekabrda'],
    '1991-yil iyunda bu tashkilot rasman o‘z faoliyatini yakunladi.')
t.P('Sotsialistik hamkorlikning qaysi tashkiloti 1991-yil iyul oyida tarqalib ketdi?',
    ['Varshava shartnomasi tashkiloti', 'NATO', 'Yevropa Kengashi', 'YEVROATOM'],
    '1991-yil iyul oyida sotsialistik hamkorlikning yana bir tashkiloti – Varshava shartnomasi ham tarqalib ketdi.')
t.P('Qaysi davlatlar uchun Yevropa Ittifoqiga integratsiya nisbatan oson va muvaffaqiyatli kechdi?',
    ['Polsha, Chexiya, Vengriya', 'Bolgariya, Ruminiya, Albaniya', 'Serbiya, Chernogoriya, Makedoniya', 'Ukraina, Belorussiya, Moldova'],
    'Integratsiya Polsha, Chexiya, Vengriya uchun nisbatan oson kechgan; Bolgariya, sobiq Yugoslaviya, Ruminiya, Albaniyada ancha og‘ir kechmoqda.')
t.P('1956–1966-yillarda Fransiyada sanoat ishlab chiqarishi hajmi qanchaga o‘sdi?',
    ['60% ga', '20% ga', '100% ga', '35% ga'],
    'O‘n yil ichida (1956–1966) Fransiyada sanoat ishlab chiqarishi hajmi 60% ga o‘sdi.')
t.P('1980-yillar oxirida Fransiyada xususiylashtirishning yo‘llaridan biri nima bo‘ldi?',
    ['Korxonani uning ishchilari tomonidan sotib olinishi', 'Korxonalarni davlat tomonidan milliylashtirish', 'Korxonalarni chet el davlatlariga tekin berish', 'Banklarni yopib yuborish'],
    'Xususiylashtirishning yo‘llaridan biri korxonani uning ishchilari tomonidan sotib olinishi bo‘ldi.')
t.P('1989–1992-yillari Fransiyada ishchilar soni 500 dan 1 minggacha bo‘lgan korxonalarning qancha qismi ishchilar tomonidan sotib olindi?',
    ['Chorak qismi', 'Yarmi', 'Uchdan ikki qismi', 'Deyarli hammasi'],
    '1989–1992-yillari ishchilar soni 500 dan 1 minggacha bo‘lgan korxonalarning chorak qismi sotib olindi.')
t.P('Italiyada urushdan keyin 1993-yilgacha o‘tgan 48 yil ichida nechta hukumat almashdi?',
    ['52 ta', '12 ta', '25 ta', '48 ta'],
    'Urushdan keyingi 1993-yilgacha o‘tgan 48 yil ichida 52 ta hukumat almashdi.')
t.P('1980-yillarga kelib Italiyada nechta partiyadan iborat hukumat shakllandi?',
    ['Besh partiyadan', 'Ikki partiyadan', 'Uch partiyadan', 'Yetti partiyadan'],
    '1980-yillarga kelib Italiyada besh partiyadan iborat hukumat shakllandi.')
t.P('1957-yili YIH bilan birga qaysi hamjamiyatni tuzish bo‘yicha shartnoma imzolandi?',
    ['Atom energiyasi bo‘yicha Yevropa hamjamiyati (YEVROATOM)', 'Yevropa ko‘mir va po‘lat birlashmasi', 'Yevropa erkin savdo assotsiatsiyasi', 'Yevropa Ittifoqi'],
    '1957-yili Rim shartnomasi bilan birga YEVROATOMni tuzish bo‘yicha shartnoma ham imzolandi.')
t.P('Yevropa integratsiyasida qaysi organ ijro organiga aylandi?',
    ['Yevropa hamjamiyati komissiyasi (Yevrokomissiya)', 'Yevropa Kengashi', 'Yevropa sudi', 'Yevropa markaziy banki'],
    'Yevropa Kengashi qonunchilik organiga, Yevrokomissiya esa ijro organiga aylandi.')
t.P('1991-yil avgustda SSSRda tuzilgan GKCHP qanday tashkilot edi?',
    ['Favqulodda holat davlat qo‘mitasi', 'Davlat xavfsizlik qo‘mitasi', 'Kommunistik partiya Markaziy qo‘mitasi', 'Xalq deputatlari s’yezdi'],
    'Yazov va boshqalardan iborat GKCHP (Favqulodda holat davlat qo‘mitasi) tuzildi.')
t.P('1991-yil avgust oxirida imzolanishi kutilgan Yangi ittifoq shartnomasiga qaysi respublikalar rozilik bildirmadi?',
    ['Boltiqbo‘yi respublikalari', 'Markaziy Osiyo respublikalari', 'Kavkazorti respublikalari', 'Rossiya va Ukraina'],
    'Yangi ittifoq shartnomasiga Boltiqbo‘yidan tashqari barcha respublikalar rozilik bildirdi.')
t.P('SSSR faoliyatini tugatgani va MDH tuzilgani qayerda e’lon qilindi?',
    ['Beloveje o‘rmonzoridagi (Belorussiya) ovchilar uyida', 'Kompyen o‘rmonida', 'Ashxobodda', 'Moskva Kremlida'],
    'Rahbarlar Beloveje o‘rmonzoridagi (Belorussiya) ovchilar uyida to‘planib, SSSR o‘z faoliyatini tugatganligini va MDH tuzilganligini e’lon qildi.')
t.P('1991-yil 13-dekabrda Ashxobodda qanday uchrashuv bo‘lib o‘tdi?',
    ['Beshta Markaziy Osiyo respublikasi rahbarlarining uchrashuvi', 'SSSR va AQSH prezidentlarining uchrashuvi', 'Varshava shartnomasi a’zolarining sammiti', 'Boltiqbo‘yi respublikalari rahbarlarining uchrashuvi'],
    '1991-yil 13-dekabrda Ashxobodda beshta Markaziy Osiyo respublikasi rahbarlarining uchrashuvi bo‘ldi.')
t.P('Ashxobod uchrashuvida Markaziy Osiyo respublikalari MDHga qanday shart bilan qo‘shilishini ma’lum qildi?',
    ['A’zo davlatlarning tengligi va barchasining ta’sischi maqomi tan olinishi sharti bilan', 'Rossiyaning yetakchiligi tan olinishi sharti bilan', 'Yagona valyuta saqlanishi sharti bilan', 'Boltiqbo‘yi davlatlari ham qo‘shilishi sharti bilan'],
    'A’zo davlatlarning tengligi va barchasining MDH ta’sischisi maqomi tan olinishi sharti bilan ittifoqqa qo‘shilishi ma’lum qilindi.')
t.P('1991-yil dekabrda qaysi shaharda qabul qilingan deklaratsiyada SSSR xalqaro huquq subyekti sifatida faoliyatini tugatgani ta’kidlandi?',
    ['Olmaotada', 'Toshkentda', 'Minskda', 'Kiyevda'],
    '1991-yil dekabrda Olmaotada bo‘lib o‘tgan uchrashuvda deklaratsiya qabul qilindi.')
t.P('1991-yil oxirigacha qaysi sobiq sovet respublikalari MDH tarkibiga kirmadi?',
    ['Latviya, Litva, Estoniya', 'Ukraina, Belorussiya, Moldova', 'Gruziya, Armaniston, Ozarbayjon', 'Qozog‘iston, Qirg‘iziston, Tojikiston'],
    'Boltiqbo‘yi respublikalari – Latviya, Litva, Estoniyadan tashqari barcha sobiq sovet respublikalari MDH tarkibiga kirdilar.')
t.P('Metodik qo‘llanmada MDHdan tashqari qaysi mintaqaviy xalqaro tashkilotlar tilga olingan?',
    ['Shanxay Hamkorlik tashkiloti, Bojxona Ittifoqi', 'NATO, Yevropa Ittifoqi', 'OPEK, ASEAN', 'Arab Ligasi, Afrika Ittifoqi'],
    'MDHdan tashqari Shanxay Hamkorlik tashkiloti (SHHT), Bojxona Ittifoqi kabi mintaqaviy tashkilotlar paydo bo‘ldi.')
t.P('Yugoslaviya tarkibida ilgarigi oltita respublikadan qaysi ikkitasi qoldi?',
    ['Serbiya va Chernogoriya', 'Sloveniya va Xorvatiya', 'Bosniya va Gersegovina hamda Makedoniya', 'Serbiya va Xorvatiya'],
    'Yugoslaviya tarkibida faqat Serbiya va Chernogoriya qoldi; Sloveniya, Xorvatiya, Bosniya va Gersegovina, Makedoniya mustaqil bo‘ldi.')
t.P('Kosovo avtonom o‘lkasi aholisining necha foizini albanlar tashkil qilgan?',
    ['90%', '50%', '30%', '70%'],
    'Serbiyadagi Kosovo avtonom o‘lkasi aholisining 90% ini albanlar tashkil qilgan.')
t.P('1991-yili qaysi davlatlardan sovet qo‘shinlari olib chiqib ketildi?',
    ['Vengriya, Sharqiy Germaniya, Polsha, Chexoslovakiya', 'Finlyandiya, Avstriya, Shvetsiya, Norvegiya', 'Afg‘oniston, Mongoliya, Kuba, Vyetnam', 'Yugoslaviya, Albaniya, Gretsiya, Turkiya'],
    '1991-yili Vengriya, Sharqiy Germaniya, Polsha, Chexoslovakiyadan sovet qo‘shinlari olib chiqib ketildi.')
t.TF('1991-yil yanvaridan keyin rubl sotsialistik mamlakatlarning o‘zaro savdo aloqalarida to‘lov vositasi bo‘lmay qoldi.', True,
     'O‘IYK qayta tuzilgach, rubl o‘zaro savdo aloqalarida to‘lov vositasi bo‘lmay qoldi.')
t.TF('Yugoslaviyadagi siyosiy rejim SSSRning yordamiga tayangan edi.', False,
     'Noto‘g‘ri: Yugoslaviyadagi siyosiy rejim mamlakatning o‘z taraqqiyoti mahsuli bo‘lib, SSSRning yordamiga tayanmagan edi.')
t.TF('Yevropa integratsiyasida milliy organlardan yuqori turuvchi tashkilotlar milliy hukumatlar tasdig‘isiz joriy etiluvchi qarorlar qabul qilish huquqiga ega bo‘ldi.', True,
     'Integratsiya masalalarida ular milliy hukumatlar va parlamentlar tasdig‘isiz qarorlar qabul qilish huquqiga ega bo‘ldi.')
t.TF('XX asrning so‘nggi o‘n yilida Rossiyaning jahon xo‘jalik aloqalaridagi ishtiroki keskin oshdi.', False,
     'Noto‘g‘ri: Rossiyaning jahon xo‘jalik aloqalaridagi ishtiroki keskin qisqardi.')
t.M3('1970-yillarning oxiridan boshlab Italiyada xristian demokratlarning obro‘yi tushib ketdi.',
     'Fransiyaning 1989–1992-yillarga mo‘ljallangan iqtisodiy rejasi inflyatsiyaning pasayishini ko‘zda tutardi.',
     'Yevropa Kengashi Yevropa integratsiyasining ijro organiga aylandi.',
     (1, 1, 0),
     'I va II to‘g‘ri. III noto‘g‘ri: Yevropa Kengashi qonunchilik organiga, Yevrokomissiya ijro organiga aylandi.')
t.M3('Tito sovetlarning ittifoqlar tizimiga kirmadi.',
     'Yugoslaviyadagi islohotlar ishlab chiqarishda o‘zini o‘zi boshqarish modelini joriy qilishni nazarda tutgan.',
     'Tito vafotidan so‘ng sovetlardagi qayta qurish Yugoslaviyaga boshqa Sharqiy Yevropa mamlakatlariga nisbatan kuchliroq ta’sir qildi.',
     (1, 1, 0),
     'I va II to‘g‘ri. III noto‘g‘ri: qayta qurish Yugoslaviyaga boshqa mamlakatlarga nisbatan kamroq ta’sir qildi.')
t.VN('1957-yili Rim shartnomasi imzolanib, Yevropa iqtisodiy hamjamiyati tuzildi.',
     'Tovarlar, kapital, xizmatlar va ishchi kuchining erkin harakatlanish prinsipi joriy qilindi',
     ['Varshava shartnomasi tarqalib ketdi', 'Yevropada “temir parda” tushirildi', 'O‘IYK tashkil topdi'],
     'Barcha mahsulot turlarining umumiy bozori yaratildi, tovarlar, kapital, xizmatlar va ishchi kuchining erkin harakatlanish prinsipi joriy qilindi.')
t.VN('Serbiyada Kosovo avtonom o‘lkasining avtonomiyasi cheklandi.',
     'Kosovo Respublikasi e’lon qilindi',
     ['Kosovo Albaniyaga qo‘shib olindi', 'Yugoslaviya Varshava shartnomasiga kirdi', 'Serbiya NATOga a’zo bo‘ldi'],
     'O‘lkaning avtonomiyasini cheklash Kosovo Respublikasining e’lon qilinishiga olib keldi.')
t.VN('Sharqiy Yevropa mamlakatlarida asosan tinch yo‘l bilan amalga oshirilgan demokratik inqiloblar.',
     'Varshava Shartnomasi tashkiloti tarqalib ketdi va O‘IYK faoliyatini tugatdi',
     ['Sharqiy Yevropa davlatlari O‘IYKni kengaytirdi', 'Sovet qo‘shinlari Sharqiy Yevropaga qo‘shimcha kiritildi', 'Yugoslaviya oltita respublika bilan birlashdi'],
     'Inqiloblar natijasida Sharqiy Yevropa mamlakatlari VShT faoliyatida qatnashishdan bosh tortdi va u tarqalib ketdi; O‘IYK ham faoliyatini tugatdi.')
t.XR(['Rim shartnomasining imzolanishi',
      'O‘IYKning Xalqaro iqtisodiy hamkorlik tashkilotiga aylantirilishi',
      'Varshava shartnomasining tarqalib ketishi',
      'Ashxobodda Markaziy Osiyo respublikalari rahbarlarining uchrashuvi'],
     'To‘g‘ri tartib: 1957-yil – Rim shartnomasi; 1991-yil yanvar – O‘IYKning qayta tuzilishi; 1991-yil iyul – Varshava shartnomasining tarqalishi; 1991-yil 13-dekabr – Ashxobod uchrashuvi.')
t.XR(['1991-yil yanvar – O‘IYKning qayta tashkil etilishi',
      '1991-yil iyun – O‘IYKning faoliyatini rasman yakunlashi',
      '1991-yil 13-dekabr – Ashxobod uchrashuvi',
      '1991-yil dekabr – Olmaota deklaratsiyasi'],
     'To‘g‘ri tartib: yanvar – iyun – 13-dekabr (Ashxobod) – Olmaota deklaratsiyasi (dekabr oxiri).')
t.MS('Ma’lumotlarni davlatlar bilan moslashtiring.',
     [('1956–1966-yillarda sanoat ishlab chiqarishi 60% ga o‘sdi', 'Fransiya'),
      ('1993-yilgacha 48 yil ichida 52 ta hukumat almashdi', 'Italiya'),
      ('Kosovo avtonom o‘lkasi bilan bog‘liq inqiroz', 'Serbiya'),
      ('Beloveje o‘rmonzorida MDH tuzilgani e’lon qilindi', 'Belorussiya')],
     'Polsha',
     'Fransiya – sanoat o‘sishi; Italiya – tez-tez hukumat almashinuvi; Serbiya – Kosovo inqirozi; Belorussiya – Beloveje o‘rmonzori.')
t.VENN('O‘IYK', 'Varshava shartnomasi',
       ['1991-yil yanvarda Xalqaro iqtisodiy hamkorlik tashkilotiga aylantirildi', 'Rubl o‘zaro savdoda to‘lov vositasi bo‘lmay qoldi'],
       ['1991-yil iyulda tarqalib ketdi', 'Sharqiy Yevropa mamlakatlari unda qatnashishdan bosh tortdi'],
       ['Sotsialistik hamkorlik tashkiloti edi', '1991-yilda faoliyatini tugatdi'],
       'O‘IYK – iqtisodiy tashkilot (yanvarda qayta tuzildi, rubl to‘lov vositasi bo‘lmay qoldi); Varshava shartnomasi – iyulda tarqaldi; ikkalasi ham sotsialistik hamkorlik tashkiloti bo‘lib, 1991-yilda tugatildi.')

# ---------------- 4-qism ----------------
t = Topic('m10j4', '4-qism. 1945–1991-yillarda Osiyo, Afrika va Lotin Amerikasi (25–32-mavzular)')
t.P('1946-yil avgustda Hindistonda kim boshchiligida muvaqqat hukumat tuzildi?',
    ['Neru', 'Gandi', 'Liakat Ali xon', 'Indira Gandi'],
    'Hindiston va Pokistonda 1946-yil avgustda Neru boshchiligida muvaqqat hukumat tuzildi.')
t.P('1946-yilda Musulmonlar Ligasi muvaqqat hukumatga kirishdan bosh tortib, nimani e’lon qildi?',
    ['Pokiston uchun to‘g‘ridan to‘g‘ri kurash boshlanganini', 'Britaniya bilan ittifoq tuzilganini', 'Hindiston Ittifoqiga qo‘shilishini', 'Kashmirdan voz kechishini'],
    'Musulmonlar Ligasi hukumatga kirishdan bosh tortdi va Pokiston uchun to‘g‘ridan to‘g‘ri kurash boshlanganini e’lon qildi.')
t.P('1947-yil fevralda Britaniya hukumati Hindistonga hukmronlik huquqini qanday shart bilan berish niyatini e’lon qildi?',
    ['Diniy yo‘nalish bo‘yicha Hindiston Ittifoqi va Pokistonga bo‘linish sharti bilan', 'Britaniya qo‘shinlari qolishi sharti bilan', 'Kashmirni Britaniyaga berish sharti bilan', 'Yagona davlat bo‘lib qolish sharti bilan'],
    '1947-yil fevralda Britaniya hukumati diniy yo‘nalish bo‘yicha Hindiston Ittifoqi va Pokistonga bo‘linish sharti bilan hukmronlik huquqini berish niyatini e’lon qildi.')
t.P('Pokiston Dominioni qachon tashkil topganligi e’lon qilindi?',
    ['1947-yil 14-avgustda', '1947-yil 15-avgustda', '1946-yil avgustda', '1950-yil 26-yanvarda'],
    '1947-yil 14-avgustda Pokiston Dominioni tashkil topganligi e’lon qilindi; ertasi kuni Hindiston Ittifoqi mustaqilligini e’lon qildi.')
t.P('Pokistonning birinchi bosh vaziri kim bo‘ldi?',
    ['Liakat Ali xon', 'Neru', 'Muhammad Ali Jinna', 'Rajiv Gandi'],
    'Musulmonlar Ligasi rahbari Liakat Ali xon Pokiston bosh vaziri bo‘ldi.')
t.P('Mustaqillik davrida nechta knyazlikning katta qismi Hindistonga qo‘shildi?',
    ['601 knyazlik', '160 knyazlik', '300 knyazlik', '1000 knyazlik'],
    '601 knyazlikning katta qismi Hindistonga qo‘shildi.')
t.P('Mustaqillik davrida eng keskin vaziyat qaysi knyazlikda yuzaga keldi?',
    ['Kashmir', 'Bengaliya', 'Panjob', 'Haydarobod'],
    'Eng keskin vaziyat Kashmir knyazligida yuzaga kelgan.')
t.P('1971-yilgi Hind-Pokiston urushi natijasida Sharqiy Pokiston o‘rnida qaysi davlat tashkil topdi?',
    ['Bangladesh', 'Shri Lanka', 'Nepal', 'Butan'],
    '1971-yilgi urush natijasida Sharqiy Pokiston o‘rnida Bangladesh davlati tashkil topdi.')
t.P('Mustaqil Hindistonning tashqi siyosati qanday kursni oldi?',
    ['Bloklarda qatnashmaslik, tinchlik uchun kurashish', 'AQSH bilan harbiy ittifoq tuzish', 'Varshava shartnomasiga a’zo bo‘lish', 'Britaniyaga to‘liq bo‘ysunish'],
    'Hindistonning tashqi siyosati bloklarda qatnashmaslik, tinchlik uchun kurashish kursini oldi; SSSR bilan do‘stona munosabatlar saqlanib qoldi.')
t.P('Neru vafotidan keyin Hindistonda bosh vazirlik lavozimi kimga o‘tdi?',
    ['Uning qizi Indira Gandiga', 'Uning o‘g‘li Rajiv Gandiga', 'Mahatma Gandiga', 'Liakat Ali xonga'],
    'Neru vafotidan keyin bosh vazirlik lavozimi uning qizi Indira Gandiga o‘tdi; undan keyin o‘g‘li Rajiv Gandi bosh vazir bo‘ldi.')
t.P('Tashqi siyosatda Pokiston qanday yo‘l tutdi?',
    ['Amerikaparast yo‘l', 'Sovetparast yo‘l', 'To‘liq yakkalanish yo‘li', 'Bloklarda qatnashmaslik yo‘li'],
    'Tashqi siyosatda Pokiston amerikaparast yo‘l tutdi.')
t.P('1949-yilda gomindan qoldiqlari qayerga qochib ketdi?',
    ['Tayvan oroliga', 'Gonkongga', 'Koreyaga', 'Yaponiyaga'],
    '1949-yilda gomindanning qoldiqlari AQSH havo kuchlari va dengiz floti niqobi ostida Tayvan oroliga qochib ketdi.')
t.P('“Madaniy inqilob” davridagi yoshlar otryadlari qanday nomlangan?',
    ['Xunveybinlar (qizil gvardiyachilar)', 'Samuraylar', 'Gomindanchilar', 'Tayping'],
    '“Madaniy inqilob”ning yoshlar otryadlari – xunveybinlar (qizil gvardiyachilar) amaldorlarga hujum boshladi.')
t.P('Xitoy va SSSR o‘rtasida qurolli to‘qnashuvlar qaysi yilda sodir bo‘ldi?',
    ['1969-yilda', '1959-yilda', '1972-yilda', '1978-yilda'],
    '“Madaniy inqilob” davrida Xitoy va SSSR o‘rtasidagi munosabatlar keskinlashdi, 1969-yilda qurolli to‘qnashuvlar sodir bo‘ldi.')
t.P('Mao siyosatining hibsga olingan aqidaparast tarafdorlari qanday nom bilan atalgan?',
    ['“To‘rt kishilik to‘da”', '“Qizil gvardiya”', '“Katta uchlik”', '“Yuz gul”'],
    'Mao siyosatining aqidaparast tarafdorlari (“to‘rt kishilik to‘da”) hibsga olindi.')
t.P('1978-yilda Xitoyda e’lon qilingan “To‘rt modernizatsiya” siyosati qaysi sohalarni qamrab olgan?',
    ['Sanoat, qishloq xo‘jaligi, madaniyat, armiya', 'Savdo, bank, transport, sog‘liqni saqlash', 'Ta’lim, sport, din, san’at', 'Diplomatiya, razvedka, politsiya, sud'],
    '“To‘rt modernizatsiya” siyosati sanoat, qishloq xo‘jaligi, madaniyat va armiyani qayta qurollantirish sohalaridagi o‘zgarishlarni nazarda tutgan.')
t.P('XX asr oxiriga kelib Xitoyda sanoat ishlab chiqarish hajmi necha baravar oshdi?',
    ['5 baravar', '2 baravar', '10 baravar', '3 baravar'],
    'XX asr oxiriga kelib Xitoyda sanoat ishlab chiqarish hajmi 5 baravar oshdi.')
t.P('Urush oxiridagi bombardimonlarda Yaponiyaning 200 ta yirik aholi punktidan nechtasi vayron qilindi?',
    ['80 tasi', '20 tasi', '150 tasi', '50 tasi'],
    '200 ta yirik aholi punktidan 80 tasi vayron qilindi.')
t.P('1948-yili Koreya yarim orolida qaysi davlatlar tashkil qilindi?',
    ['Shimolda KXDR, janubda Koreya Respublikasi', 'Shimolda Koreya Respublikasi, janubda KXDR', 'Yagona Koreya Respublikasi', 'Koreya Qo‘shma Shtatlari'],
    '1948-yili shimolda Koreya Xalq Demokratik Respublikasi, janubda Koreya Respublikasi tashkil qilindi.')
t.P('Koreyadagi 1950–1953-yillardagi urush qanday yakunlandi?',
    ['Yarash sulhi bilan', 'Koreyaning birlashuvi bilan', 'KXDRning to‘liq g‘alabasi bilan', 'Tinchlik shartnomasi va birlashish bilan'],
    'Bu ikki davlat o‘rtasida sodir bo‘lgan 1950–1953-yillardagi urush yarash sulhi bilan yakunlandi.')
t.P('Janubiy Koreyada qachonga kelib har bir koreys o‘qish va yozishni bilar edi?',
    ['1960-yillarning boshiga kelib', '1950-yillarning boshiga kelib', '1980-yillarning oxiriga kelib', '1990-yillarga kelib'],
    '1960-yillarning boshiga kelib Janubiy Koreyada har bir koreys o‘qish va yozishni bilar edi.')
t.P('Qaysi Janubiy Koreya kompaniyasi 1999-yili po‘lat eritish bo‘yicha dunyoda birinchi o‘ringa chiqdi?',
    ['POSCO', 'Samsung', 'Hyundai', 'LG'],
    '1999-yili po‘lat eritish bo‘yicha dunyoda birinchi o‘ringa chiqib olgan kompaniya – “POSCO”.')
t.P('Janubiy Koreya hozirda dunyoning iqtisodiy rivojlangan mamlakatlari ichida nechanchi o‘rinni egallaydi (qo‘llanma ma’lumoti)?',
    ['12-o‘rinni', '3-o‘rinni', '25-o‘rinni', '7-o‘rinni'],
    'Qo‘llanmaga ko‘ra, Janubiy Koreya dunyoning iqtisodiy rivojlangan mamlakatlari ichida 12-o‘rinni egallab turibdi.')
t.P('Tailandda qishloq xo‘jaligidagi asosiy eksport mahsulotlari qaysilar?',
    ['Sholi va kauchuk', 'Paxta va bug‘doy', 'Kofe va kakao', 'Choy va shakarqamish'],
    'Tailandda qishloq xo‘jaligida sholi va kauchuk asosiy eksport mahsuloti hisoblanadi.')
t.P('Malayziyadagi 13 shtatdan nechtasi sultonlik hisoblanadi?',
    ['9 tasi', '13 tasi', '5 tasi', '3 tasi'],
    'Malayziya konstitutsion monarxiya; 13 shtatdan 9 tasi sultonlik.')
t.P('Indoneziya qachon mustaqil respublika deb e’lon qilindi?',
    ['1945-yil 17-avgustda', '1949-yil noyabrda', '1950-yilda', '1946-yil 4-iyulda'],
    '1945-yil 17-avgust kuni mamlakat mustaqil Indoneziya Respublikasi deb e’lon qilindi.')
t.P('Gollandiya Indoneziya mustaqilligini qachon tan olishga majbur bo‘ldi?',
    ['1949-yil noyabrda', '1945-yil sentyabrda', '1950-yilda', '1947-yil avgustda'],
    '1949-yil noyabrda Gollandiya Indoneziyaning mustaqilligini tan olishga majbur bo‘ldi.')
t.P('1949-yilda 16 ta hududga bo‘lingan Indoneziya qanday nomlana boshladi?',
    ['“Indoneziya Qo‘shma Shtatlari”', '“Indoneziya Ittifoqi”', '“Gollandiya Indiyasi”', '“Malayya Federatsiyasi”'],
    'Indoneziya 16 ta hududga bo‘lib tashlandi va “Indoneziya Qo‘shma Shtatlari” deb yuritila boshladi; 1950-yili unitar davlat deb e’lon qilindi.')
t.P('1986-yili Filippinda saylovlarda g‘olib chiqib, Markos diktaturasiga barham bergan siyosatchi kim?',
    ['Korason Akino', 'Indira Gandi', 'Liakat Ali xon', 'Den Syaopin'],
    '1986-yili saylovlarda Korason Akino g‘olib chiqib, Markosning ko‘p yillik diktatorlik tuzumiga barham berdi.')
t.P('Toshkent uchrashuvi (Hindiston va Pokiston) kimning ishtirokida o‘tgan?',
    ['SSSR Ministrlar Soveti raisi Aleksey Kosigin', 'AQSH prezidenti', 'BMT Bosh kotibi', 'Britaniya bosh vaziri'],
    'Uchrashuv SSSR Ministrlar Soveti raisi Aleksey Kosigin ishtirokida o‘tgan; “Toshkent deklaratsiyasi” imzolangan.')
t.P('“Toshkent deklaratsiyasi”da Hindiston va Pokiston nimaga kelishdi?',
    ['Janjalli masalalarni tinch yo‘l bilan hal qilishga', 'Kashmirni ikkiga bo‘lishga', 'Harbiy ittifoq tuzishga', 'Yagona davlatga birlashishga'],
    '“Toshkent deklaratsiyasi”da ikki mamlakat o‘rtasidagi janjalli masalalarni tinch yo‘l bilan hal qilishga kelishilgan.')
t.TF('Gandi Hindistonda qolgan musulmonlar uchun maqbul sharoitlar yaratilishini talab qildi.', True,
     'Gandi diniy adovatni qo‘zg‘atishga qarshi chiqdi va musulmonlar uchun maqbul sharoitlar yaratilishini talab qildi.')
t.TF('Kashmir aholisining ko‘pchiligi hindular bo‘lgan.', False,
     'Noto‘g‘ri: Kashmir aholisining ko‘pchiligi musulmonlar bo‘lgan.')
t.TF('Filippinda 1968–1972-yillari xristian va musulmonlar o‘rtasida fuqarolar urushi bo‘lib o‘tdi.', True,
     'Qo‘llanmaga ko‘ra, 1968–1972-yillari Filippinda xristian va musulmonlar o‘rtasida fuqarolar urushi bo‘lib o‘tdi.')
t.TF('1950-yillarning birinchi yarmida Xitoy AQSH bilan yaqin hamkorlik qildi.', False,
     'Noto‘g‘ri: 50-yillarning birinchi yarmida Xitoy SSSR bilan yaqin hamkorlik qildi; AQSH bilan shartnoma 1972-yilda tuzildi.')
t.M3('“Buyuk sakrash” siyosati natijasida Xitoyni dahshatli ocharchilik qamrab oldi.',
     'Janubiy Koreyada 1950-yillar oxirigacha rivojlanish modeli import o‘rnini bosuvchi mahsulotlarni ishlab chiqarishga qaratildi.',
     'Filippinda YIMning 70% ini qishloq xo‘jalik mahsulotlari tashkil qiladi.',
     (1, 1, 0),
     'I va II to‘g‘ri. III noto‘g‘ri: Filippinda YIMning 30% ini qishloq xo‘jalik mahsulotlari tashkil qiladi.')
t.M3('Indira Gandi Nerudan keyin bosh vazir bo‘ldi.',
     'Pokiston siyosiy rivojlanishi barqarorlik bilan tavsiflanadi.',
     'Pokiston ham atom qurolini ishlab chiqdi.',
     (1, 0, 1),
     'I va III to‘g‘ri. II noto‘g‘ri: Pokiston siyosiy rivojlanishi beqarorlik bilan tavsiflanadi, ko‘pincha harbiy to‘ntarishlar bo‘lgan.')
t.VN('1947-yilning kuzida Pokiston qo‘shinlari g‘arbiy Kashmirga bostirib kirdi.',
     'Maharoja Hindistonga qo‘shilganligini e’lon qildi va hind qo‘shinlari Kashmirga kirdi',
     ['Kashmir Pokistonga to‘liq qo‘shib olindi', 'Kashmir mustaqil davlat deb e’lon qilindi', 'Britaniya qo‘shinlari Kashmirni egalladi'],
     'Maharoja Hindistonga qo‘shilganligini e’lon qildi va hind qo‘shinlari Kashmirga kirdi; Kashmir muammosi 1965- va 1971-yillardagi urushlar sababiga aylandi.')
t.VN('1950-yillarning oxirida Mao Szedun “Buyuk sakrash” – o‘ta tez rivojlanish yo‘lini belgiladi.',
     'Iqtisodiyotda tartibsizlik hukm surdi, mamlakatni ocharchilik qamrab oldi',
     ['Sanoat ishlab chiqarishi 5 baravar oshdi', 'Xitoy AQSH bilan shartnoma tuzdi', 'Qishloqda kooperativlar tarqatib yuborildi'],
     'Natijada iqtisodiyotda tartibsizlik hukm surdi, mamlakatni dahshatli ocharchilik qamrab oldi.')
t.VN('1980–90-yillarda Xitoyda kooperativlar tarqatildi, dehqonlarga uzoq muddatli ijara yer berildi, korxonalarga mustaqillik berildi.',
     'Sanoat ishlab chiqarishi 5 baravar oshdi, aholi turmush darajasi oshdi',
     ['Mamlakatni ocharchilik qamrab oldi', '“Madaniy inqilob” boshlandi', 'Xitoy SSSR bilan qurolli to‘qnashuvga kirdi'],
     'Islohotlar natijasida XX asr oxiriga kelib sanoat ishlab chiqarish hajmi 5 baravar oshdi, aholi salmoqli qismining turmush darajasi oshdi.')
t.XR(['Gomindan qoldiqlarining Tayvanga qochishi',
      'Xitoy va SSSR o‘rtasidagi qurolli to‘qnashuvlar',
      'Xitoyning AQSH bilan shartnoma tuzishi',
      'Mao Szedunning vafoti',
      '“To‘rt modernizatsiya” siyosatining e’lon qilinishi'],
     'To‘g‘ri tartib: 1949 – Tayvan; 1969 – SSSR bilan to‘qnashuv; 1972 – AQSH bilan shartnoma; 1976 – Mao vafoti; 1978 – “To‘rt modernizatsiya”.')
t.XR(['Neru boshchiligida muvaqqat hukumat tuzilishi',
      'Britaniyaning Hindistonni bo‘lish rejasini e’lon qilishi',
      'Pokiston Dominionining tashkil topishi',
      'Bangladesh davlatining tashkil topishi'],
     'To‘g‘ri tartib: 1946-yil avgust – muvaqqat hukumat; 1947-yil fevral – Britaniya bayonoti; 1947-yil 14-avgust – Pokiston Dominioni; 1971-yil – Bangladesh.')
t.MS('Davlatlarni ularning rahbarlari bilan moslashtiring.',
     [('Pokiston', 'Liakat Ali xon'),
      ('Filippin', 'Korason Akino'),
      ('Xitoy', 'Den Syaopin'),
      ('Hindiston', 'Indira Gandi')],
     'Aleksey Kosigin',
     'Liakat Ali xon – Pokiston bosh vaziri; Korason Akino – Filippin; Den Syaopin – Xitoy; Indira Gandi – Hindiston. Kosigin – SSSR Ministrlar Soveti raisi.')
t.MS('Davlatlarni ularga oid ma’lumotlar bilan moslashtiring.',
     [('Tailand', 'Sholi va kauchuk asosiy eksport mahsuloti'),
      ('Malayziya', '13 shtatdan 9 tasi sultonlik'),
      ('Filippin', 'Kokos yong‘og‘ini eksport qiluvchi eng yirik davlat'),
      ('Indoneziya', '1945-yil 17-avgustda mustaqillik e’lon qilindi')],
     '1948-yili shimolda KXDR tashkil qilindi',
     'Tailand – sholi va kauchuk; Malayziya – 9 sultonlik; Filippin – kokos yong‘og‘i; Indoneziya – 1945-yil 17-avgust. KXDR Koreyaga oid.')
t.VENN('Hindiston', 'Pokiston',
       ['Tashqi siyosatda bloklarda qatnashmaslik kursi', 'Neru, Indira Gandi, Rajiv Gandi bosh vazir bo‘lgan'],
       ['Tashqi siyosatda amerikaparast yo‘l', 'Liakat Ali xon birinchi bosh vazir bo‘lgan'],
       ['1947-yil avgustda mustaqil bo‘ldi', 'Kashmir muammosi tufayli urushlar olib borgan', 'Atom qurolini ishlab chiqqan'],
       'Hindiston – bloklarda qatnashmaslik, Neru sulolasi; Pokiston – amerikaparast yo‘l, Liakat Ali xon; umumiy – 1947-yil mustaqillik, Kashmir mojarosi, atom quroli (“Pokiston ham atom qurolini ishlab chiqdi”).')

save_metodik('10', 'jahon')
