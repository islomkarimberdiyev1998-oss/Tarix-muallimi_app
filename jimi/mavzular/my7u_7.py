from qlib import Topic, PLACES, REG
TOPICS = {}

# 28-29. G'aznaviylar
t = Topic('y7u28-29', 7128); TOPICS['y7u28-29'] = t
t.B("962–963-yillarda G‘azna viloyatini noib va lashkar amiri sifatida kim boshqargan?", "Alptegin", "Sabuktegin", "Mahmud G‘aznaviy", "Oltuntosh", "Alptegin.")
t.B("G‘aznaviylar sulolasining nomi nimadan olingan?", "poytaxt G‘azna shahri nomidan", "asoschisi ismidan", "daryo nomidan", "qabila nomidan", "Poytaxt G‘azna nomidan.")
t.B("Sabuktegin qaysi yillarda hukmronlik qilgan?", "977–997-yillarda", "962–963-yillarda", "998–1030-yillarda", "1017–1029-yillarda", "977–997.")
t.B("Sabuktegin asli qaysi turkiy qabilaga mansub bo‘lgan?", "barsxon", "qarluq", "o‘g‘uz", "chig‘il", "Sirdaryo bo‘ylarida yashagan barsxon qabilasiga.")
t.B("Sabuktegin qanday sharafli nomga sazovor bo‘ldi?", "«Nosiriddin ad-davla»", "«Yamin ud-davla»", "«Amin ul-milla»", "«Hojib ul-hujob»", "«Nosiriddin ad-davla» – Davlat va din himoyachisi.")
t.B("Bag‘dod xalifasi Mahmud G‘aznaviyga qanday faxriy unvon yubordi?", "«Yamin ud-davla va amin ul-milla»", "«Nosiriddin ad-davla»", "«Sulton ul-a’zam»", "«Shayx ul-islom»", "«Yamin ud-davla va amin ul-milla».")
t.B("Ray hududini o‘g‘li nomidan idora qilgan, Mahmudga dono javob bergan malika kim?", "Sayida Xotun", "Turkon Xotun", "Bibixonim", "To‘maris", "Sayida Xotun.")
t.B("Mahmud G‘aznaviy Rayni qaysi yili egalladi?", "1029-yilda", "1017-yilda", "1008-yilda", "1030-yilda", "1029-yilda.")
t.B("1017-yilda Mahmud Xorazm qo‘shinini qayerdagi jangda yengdi?", "Hazorasp yonidagi jangda", "Dandanakanda", "Talasda", "Qatvonda", "Hazorasp yonida.")
t.B("Xorazmga noib etib kim tayinlandi?", "Oltuntosh", "Ali Qarib", "Muhammad Yusuf", "Sabuktegin", "Sobiq bosh hojib Oltuntosh.")
t.B("Mahmud G‘aznaviy qachon vafot etdi?", "1030-yilda", "1048-yilda", "1017-yilda", "997-yilda", "1030-yilda.")
t.B("Abu Rayhon Beruniy G‘aznada qaysi yilgacha yashagan?", "1048-yilgacha", "1030-yilgacha", "1017-yilgacha", "1029-yilgacha", "1048-yilgacha.")
t.B("Mahmud G‘aznaviy Abul Qosim ismli shoirga qanday taxallus bergan?", "Firdavsiy", "Unsuriy", "Farruxiy", "Sanoiy", "Firdavsiy.")
t.B("Mahmuddan so‘ng hokimiyat ishlarini qo‘lga olgan ulug‘ hojib kim?", "Ali Qarib", "Oltuntosh", "Muhammad Yusuf", "Alptegin", "Ali Qarib.")
t.B("G‘aznaviylar davrida viloyat boshlig‘i qanday atalgan?", "voliy", "rais", "amid", "kutvol", "Voliy.")
t.B("Bosh qo‘mondon qanday atalgan?", "sipohsolor", "salor", "sarhang", "hojib", "Sipohsolor.")
t.B("Manbalarda G‘aznaviylar davlatida nechta devon nomi uchraydi?", "5 ta", "10 ta", "7 ta", "3 ta", "5 ta devon.")
t.B("1008-yilda Mahmud qoraxoniylarga qarshi nechta jangovar fil bilan chiqdi?", "500 ta", "50 ta", "1000 ta", "100 ta", "500 ta fil.")
t.NAT("Xorazmshoh Ma’mun ibn Ma’munga suiqasd uyushtirildi.", "1017-yilda Mahmud Xorazmga yurish qilib, uni bo‘ysundirdi", "Mahmud Xorazm bilan ittifoq tuzdi", "Xorazm qoraxoniylarga o‘tdi", "Mahmud Ma’munni xorazmshoh qilib qoldirdi", "Xorazmga yurish.")
t.NAT("Mahmud Xorazmni egalladi.", "Abu Rayhon Beruniy va boshqa olimlar G‘aznaga ko‘chirib keltirildi", "Beruniy Bag‘dodga qochdi", "olimlar ozod qo‘yib yuborildi", "Xorazmdagi kutubxonalar yoqildi", "Beruniy G‘aznaga keltirildi.")
t.NAT("Firdavsiy 60 000 kumush dirhamni aholiga tarqatib, sultonga hurmatsizlik ko‘rsatdi.", "sulton qattiq g‘azablanib, uni o‘limga hukm qildi, keyin hukmni bekor qildi", "sulton unga yana oltin berdi", "Firdavsiy vazir bo‘ldi", "«Shohnoma» yoqib yuborildi", "O‘lim hukmi, keyin bekor qilindi.")
t.NAT("Sayida Xotun Mahmudga dono va dadil javob yo‘lladi.", "Mahmud bu ayol vafotigacha Rayga hujum qilmadi", "Mahmud Rayni darhol egalladi", "Sayida Xotun G‘aznaga ko‘chdi", "Ray G‘aznaviylarga soliq to‘lay boshladi", "Rayga hujum qilinmadi.")
t.TF("Mahmud G‘aznaviy G‘aznada ilk davlat madrasasini ochgan.", True, "To‘g‘ri.")
t.TF("Abu Ali ibn Sino Mahmud G‘aznaviy saroyida xizmat qilishga rozi bo‘lgan.", False, "Noto‘g‘ri: Ibn Sino va Masihiy uning saroyida xizmat qilishni istamay Xorazmdan chiqib ketgan.")
t.TF4([("Mahmud G‘aznaviy turkiy, arab va fors tillarini mukammal bilgan.", True), ("G‘aznaviylar qo‘shinida harbiy kemalar ham bo‘lgan.", True),
       ("Sayida Xotun 29 yil shahzoda bilan birga hukmronlik qilgan.", True), ("Mahmud sipohsolor mansabiga Oltuntoshni tayinlagan.", False)],
      "4-noto‘g‘ri: sipohsolorlikka ukasi Muhammad Yusufni loyiq topgan.")
t.MUL([("Mahmud Xurosonni Somoniylar davlatidan butkul ajratib oldi.", True),
       ("Beruniy G‘aznada rasadxona ochib, shogirdlariga dars bergan.", True),
       ("Mahmud G‘aznaviy Abbosiylar xalifasini tan olmagan.", False)],
      "III noto‘g‘ri: u xalifani rasman tan olib, payg‘ambar avlodi sifatida qadrlagan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Alptegin G‘aznani boshqardi", "Sabuktegin hukmronligining boshlanishi", "Mahmudning qoraxoniylarni yengishi", "Xorazmga yurish", "Rayning egallanishi", "Mahmud vafoti"],
      "962 → 977 → 1008 → 1017 → 1029 → 1030.")
t.MATCH("Lavozimlarni vazifalari bilan moslashtiring.", ["voliy", "amid", "rais", "davotdor"],
        ["viloyat boshlig‘i", "viloyat boshqaruv ishlarini olib boruvchi", "shahar boshlig‘i", "hukmdor hujjatlarini yurituvchi", "bosh qo‘mondon"], 'abcd',
        "Voliy – viloyat boshlig‘i; amid – boshqaruv; rais – shahar; davotdor – hujjatlar.")
t.VENN("Sabuktegin", "Mahmud G‘aznaviy",
       [("«Nosiriddin ad-davla» unvoni", 1), ("barsxon qabilasidan, yoshligida qul qilib sotilgan", 1),
        ("«Yamin ud-davla va amin ul-milla» unvoni", 2), ("1017-yilda Xorazmni egallagan", 2),
        ("G‘aznaviylar hukmdori", 3)],
       "Ikkalasi G‘aznaviylar hukmdori.")
t.MAPN('iranafg', ['G‘azna', 'Ray', 'Balx', 'Nishopur'], "G‘aznaviylar davlatining poytaxti bo‘lgan shahar xaritada qaysi raqamda?",
       "G‘azna.")

# 30-31. Qoraxoniylar
t = Topic('y7u30-31', 7130); TOPICS['y7u30-31'] = t
t.B("O‘zini xoqon deb atagan Isfijob (Sayram) hokimi kim?", "Bilgakul", "Sotuq Bug‘roxon", "Ibrohim Nasr", "Tavg‘achxon", "Bilgakul.")
t.B("Tarixchilar taxminiga ko‘ra qoraxoniylar nomi kimning laqabidan kelib chiqqan?", "Bilgakulning «qora» laqabidan", "Sotuq Bug‘roxondan", "Qora daryo nomidan", "Qoraqum sahrosidan", "Bilgakulning «qora» laqabidan.")
t.B("Qaysi xon davrida qoraxoniylar sulolasi islomni qabul qilgan?", "Sotuq Bug‘roxon", "Bilgakul", "Ibrohim Nasr", "Arslonxon", "Sotuq Bug‘roxon.")
t.B("X asr oxirida Somoniylar davlati o‘rniga qaysi ikki davlat vujudga keldi?", "Qoraxoniylar va G‘aznaviylar", "Saljuqiylar va Xorazmshohlar", "Tohiriylar va Safforiylar", "Qarluqlar va O‘g‘uzlar", "Qoraxoniylar va G‘aznaviylar.")
t.B("Qoraxoniylar siyosiy markaz sifatida qaysi shaharlarni tanlagan?", "Bolosog‘un va Qoshg‘ar", "Buxoro va Samarqand", "G‘azna va Balx", "Marv va Nishopur", "Bolosog‘un va Qoshg‘ar.")
t.B("Qoraxoniylar davlatini qanday unvonli «buyuk xon» boshqargan?", "«qoraxon»", "«xorazmshoh»", "«sulton»", "«amir»", "«Qoraxon».")
t.B("Qoraxoniylarda xonlik taxtiga qanday udum asosida o‘tirilgan?", "og‘a-inichilik udumi, eng yoshi ulug‘ kishi", "otadan to‘ng‘ich o‘g‘ilga", "saylov orqali", "xalifa tayinlashi bilan", "Og‘a-inichilik udumi asosida.")
t.B("Qoraxoniylarda viloyat (mulk)larni kimlar boshqargan?", "takinlar", "voliylar", "tudunlar", "eltabarlar", "Takinlar.")
t.B("Yusuf Xos Hojib va Mahmud Qoshg‘ariyga qanday unvon berilgan?", "«xos hojib»", "«shayx ul-islom»", "«takin»", "«sipohsolor»", "«Xos hojib».")
t.B("Qoraxoniylar qachon g‘arbiy va sharqiy xoqonliklarga bo‘linib ketdi?", "XI asrning uchinchi choragida", "X asr oxirida", "XII asr boshida", "XI asr boshida", "XI asrning uchinchi choragida.")
t.B("Mehmonlarni qabul qilish xizmati boshlig‘i qanday atalgan?", "«Biruk»", "«ag‘ichi»", "«oshchi»", "«qushchi»", "«Biruk».")
t.B("Qoraxoniylar davrida xazinachi qanday atalgan?", "ag‘ichi", "biruk", "chovush", "haylboshi", "Ag‘ichi.")
t.B("Ibrohim Nasr 1066-yilda Samarqanddagi qaysi muassasaga ikki karvonsaroyni vaqf qilgan?", "shifoxonaga", "madrasaga", "masjidga", "rasadxonaga", "Shifoxonaga.")
t.B("Navoiy shahri yaqinidagi qoraxoniylar davri karvonsaroyi qaysi?", "Raboti Malik", "Raboti Sharaf", "Toqi Zargaron", "Chorsu", "Raboti Malik.")
t.B("Qoraxoniylar davrida Buxoroda qurilgan mashhur minora qaysi?", "Minorai kalon", "Jarqo‘rg‘on minorasi", "Vobkent minorasi", "Kaltaminor", "Minorai kalon.")
t.B("«Devonu lug‘otit-turk» asari muallifi kim?", "Mahmud Qoshg‘ariy", "Yusuf Xos Hojib", "Narshaxiy", "Beruniy", "Mahmud Qoshg‘ariy.")
t.B("Yusuf Xos Hojibning mashhur asari qaysi?", "«Qutadg‘u bilig»", "«Devonu lug‘otit-turk»", "«Hibat ul-haqoyiq»", "«Shohnoma»", "«Qutadg‘u bilig».")
t.NAT("Somoniylar davlati ichki ziddiyatlar va isyonlar natijasida kuchsizlandi.", "Yettisuv va Qoshg‘ardagi qarluq, chig‘il, yag‘mo qabilalari kuchli davlat tuzdi", "somoniylar butun Xitoyni egalladi", "arablar qaytib keldi", "turkiy qabilalar tarqalib ketdi", "Qoraxoniylar davlati.")
t.NAT("1008-yilda Mahmud G‘aznaviy qoraxoniylar qo‘shinini butunlay yakson qildi.", "qoraxoniylar Xurosonga boshqa yurish qilishga jur’at etmadi", "qoraxoniylar G‘aznani egalladi", "Mahmud Bolosog‘unni egalladi", "qoraxoniylar G‘aznaviylarga qo‘shildi", "Xurosonga yurishlar to‘xtadi.")
t.NAT("Qoraxoniylar boshqaruvda mulkchilik – viloyatlarni sulola vakillariga bo‘lib berish shaklini joriy qildi.", "markazlashgan davlat tizimiga zarba berildi", "davlat yanada markazlashdi", "takinlar hokimiyatdan mahrum bo‘ldi", "viloyatlar xalifaga berildi", "Markazlashuvga zarba.")
t.NAT("Sharqiy Turkistondan Xorazmgacha bo‘lgan hudud siyosiy jihatdan birlashdi.", "savdo-sotiqda mintaqaning sharqiy viloyatlari imkoniyatlari rivojlandi", "savdo to‘xtadi", "Ipak yo‘li yopildi", "bozorlar yo‘q bo‘ldi", "Savdo rivoji.")
t.TF("Mahmud Qoshg‘ariy asarida doira shaklidagi dunyo xaritasi bor.", True, "To‘g‘ri.")
t.TF("G‘arbiy qoraxoniylar xoqonligida somoniylar davri devonlari tugatilgan.", False, "Noto‘g‘ri: somoniylar davridagi boshqaruv tizimi saqlanib qolgan.")
t.TF4([("Elchilardan shaxmat va nardni ustun darajada o‘ynash talab etilgan.", True), ("Ohangaron atrofidagi Qoramozorda mis, kumush va qo‘rg‘oshin konlari bo‘lgan.", True),
       ("Hunarmandchilikda o‘ttizdan ortiq soha rivojlangan.", True), ("Yusuf Xos Hojib Samarqandda tug‘ilgan.", False)],
      "4-noto‘g‘ri: u Bolasog‘unda tug‘ilgan, asarini Qoshg‘arda tugatgan.")
t.MUL([("G‘arbiy xoqonlikka Samarqand, Buxoro, Xuttalon, Chag‘oniyon kirgan.", True),
       ("Qoraxoniylar davrida hojiblar hukmdorning eng yaqin maslahatchilari bo‘lgan.", True),
       ("Qoraxoniylar davrida qurilgan Jarqo‘rg‘on minorasi Xorazmda joylashgan.", False)],
      "III noto‘g‘ri: Jarqo‘rg‘on minorasi Surxondaryoda.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Ismoil Somoniyning Tarozni egallashi", "Mahmud G‘aznaviyning qoraxoniylarni yengishi", "Ibrohim Nasrning shifoxonaga vaqfi", "qoraxoniylarning ikki xoqonlikka bo‘linishi"],
      "IX asr oxiri → 1008 → 1066 → XI asrning 3-choragi.")
t.MATCH("Qoraxoniylar unvon va lavozimlarini moslashtiring.", ["takin", "biruk", "ag‘ichi", "chovush"],
        ["viloyat (mulk) boshqaruvchisi", "mehmonlarni qabul qilish xizmati boshlig‘i", "xazinachi", "kichik zobit", "bosh vazir"], 'abcd',
        "Takin – viloyat; biruk – mehmonlar; ag‘ichi – xazinachi; chovush – zobit.")
t.VENN("G‘arbiy qoraxoniylar xoqonligi", "Sharqiy qoraxoniylar xoqonligi",
       [("Samarqand, Buxoro, Xuttalon, Chag‘oniyon", 1), ("somoniylar devonlari saqlangan", 1),
        ("Yettisuv va Sharqiy Turkiston", 2), ("Bolosog‘un va Qoshg‘ar atrofi", 2),
        ("qoraxoniylar sulolasi hukmronligi", 3)],
       "Ikkalasida qoraxoniylar hukmron.")
t.MAPN('ca', ['Bolosog‘un', 'Qashqar', 'Buxoro', 'Termiz'], "Qoraxoniylarning siyosiy markazlaridan biri, Yusuf Xos Hojib tug‘ilgan shahar xaritada qaysi raqamda?",
       "Bolosog‘un.")
