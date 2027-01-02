"""«Tarix fani Olimpiadasi testlari» bo‘limi (questions.json -> sections.olimpiada.topics).

ANDOZA (keyingi olimpiadalar uchun asos):
  * Har bir olimpiada testi – TESTS ro‘yxatidagi bitta yozuv: id, title, BALL (savollar
    oralig‘i -> ball), KEY (javoblar kaliti, A–D) va savollar ro‘yxati.
  * Savol: (matn, [A, B, C, D]) yoki (matn, [A, B, C, D], 'img/q/...').
    Variantlar asl tartibda saqlanadi (fx:1), to‘g‘risi – kalitdagi harf (c).
  * Har bir savolga «b» (ball) yoziladi; testning umumiy bali (pm) = savollar ballari
    yig‘indisi. Ilova to‘g‘ri javoblar ballarini qo‘shib boradi.
  * Savollar asl tartibda beriladi (ord:1) – oson savollardan qiyinlariga.
Foydalanish (repo ildizidan): python3 jimi/olimp.py
"""
import json
import os

TESTS = []


def test(id, g, title, ball, key, qs):
    key = key.split()  # «1A 2C ...» – savol raqami + to‘g‘ri harf
    assert [int(k[:-1]) for k in key] == list(range(1, len(qs) + 1)), id
    key = [k[-1] for k in key]
    out = []
    for n, (x, k) in enumerate(zip(qs, key), 1):
        s, a = x[0], x[1]
        assert len(a) == 4 and len(set(a)) == 4, (id, n)
        b = next(v for (lo, hi), v in ball.items() if lo <= n <= hi)
        q = {'q': s, 'a': a, 'c': 'ABCD'.index(k), 'fx': 1, 'b': b,
             'e': f'To‘g‘ri javob: {k}) {a["ABCD".index(k)]} · {str(b).replace(".", ",")} ball'}
        if len(x) > 2:
            assert os.path.exists(x[2]), x[2]
            q['img'] = x[2]
        out.append(q)
    pm = round(sum(q['b'] for q in out), 1)
    TESTS.append({'id': id, 'g': g, 'title': title, 'pm': pm, 'ord': 1, 'questions': out})


# ===== 9-sinf, viloyat (hududiy) bosqichi =====
test('ol9v1', 9, '9-sinf · Viloyat bosqichi', {(1, 10): 1.3, (11, 25): 2.4, (26, 40): 3.4},
     '1D 2D 3A 4A 5B 6B 7D 8C 9C 10C 11C 12B 13A 14D 15A 16B 17D 18A 19B 20B '
     '21D 22C 23D 24A 25B 26B 27A 28B 29D 30A 31A 32D 33B 34B 35B 36B 37D 38B 39C 40C', [
    ("Qarluqlarning arablarga qarshi kurashdan bosh tortishi quyidagi qaysi jangda sodir bo‘lgan?",
     ["Sind yaqinidagi jang", "Isfahon yaqinidagi jang", "Sheroz yaqinidagi jang", "Talas yaqinidagi jang"]),
    ("Amir Temur tomonidan Husayn So‘fi huzuriga elchi sifatida kim yuborilgan?",
     ["Hoji Sayfiddin", "Malik G‘iyosiddin", "Xizirxo‘ja", "Alafa tavochi"]),
    ("Quyidagi qaysi jangda yunon qo‘shinlariga Sparta podshosi Leonid boshchilik qilgan?",
     ["Fermopil jangi", "Marafon jangi", "Xeroniya jangi", "Plateya jangi"]),
    ("Quyidagi qaysi shaxs 1524-yilda boshlangan «Xalq Reformatsiyasi» deb atalgan qo‘zg‘olonga boshchilik qilgan?",
     ["Tomas Myunser", "Oliver Kromvel", "Jon Lilbern", "Onore de Mirabo"]),
    ("Shayboniylar davrida qo‘shin ta’minoti uchun undirilgan soliq qanday atalgan?",
     ["alaf puli", "tog‘ar", "tanobona", "xiroj"]),
    ("Yapon alifbosi qachon kashf qilingan?",
     ["VIII asr boshi", "IX asr o‘rtalari", "X asr oxiri", "XI asr o‘rtalari"]),
    ("Quyidagi qaysi xalqlar «mojorlar» deb ham atalgan?",
     ["mo‘g‘ullar", "franklar", "tatarlar", "vengerlar"]),
    ("«Kitob al-tafhim» asarining muallifi kim?",
     ["Abu Ali ibn Sino", "Muhammad Xorazmiy", "Abu Rayhon Beruniy", "Abu Nasr Forobiy"]),
    ("Qaysi tarixiy voqea (jarayon) davrida yahudiylarning o‘z sinagogasida yoqib yuborilishi hodisasi sodir bo‘lgan?",
     ["Mansikert jangida", "Yuz yillik urush davrida", "Birinchi salib yurishlarida", "Buyuk Karlning sakslarga hujumida"]),
    ("Somoniylar maqbarasining qumga ko‘milishi qaysi voqea bilan bog‘liq?",
     ["Urganch shahrining suvga bostirilishi", "Irg‘iz jangida mo‘g‘ullarning g‘alabasi",
      "Chingizxonning Buxoroga hujumi", "Sulton Muhammadning Ashura oroliga borishi"]),
    # ---- 11–25: 2,4 ball ----
    ("Quyidagi qaysi voqea miloddan avvalgi IV asrda sodir bo‘lgan?",
     ["Perikl 15 marotaba strateg lavozimiga saylandi", "Imperator Konstantin xristianlik diniga oid farmon chiqardi",
      "saklar ahamoniylar zulmidan ozod bo‘ldi", "Baqtriyada buddaviylik dini yoyildi"]),
    ("Ilk o‘rta asrlarda Turon hayotiga oid NOTO‘G‘RI ma’lumotni belgilang.",
     ["Eftaliylar davlatida shaharlar juda ko‘p bo‘lgan",
      "Zartepa IV–V asrlarga kelib maydoni 21 gektar bo‘lgan yirik shaharga aylangan",
      "V asrda Panjikentda umumiy maydoni 18 gektar bo‘lgan yangi shahar barpo etilgan",
      "Buxoro Sug‘dida o‘ng tomonida hukmdor tasviri tushirilgan kumush va mis tangalar zarb etilgan"]),
    ("Chig‘atoy ulusi xonligining haqiqiy asoschisi Olg‘uxonning Xorazmning bir qismi, Turkiston va Afg‘onistonni qo‘lga kiritishi qaysi voqea natijasida yuz bergan?",
     ["Xubilayxon va Oriqbuqa o‘rtasidagi o‘zaro urushlar", "Guyukxonning «ulug‘ xon» deb e’lon qilinishi",
      "Muborakshoh va Baroqxonlarning Movarounnahrga kelishi", "Chig‘atoy ulusida Qayduxonning hokimiyatga kelishi"]),
    ("Quyidagi qaysi javobda shaxs va ma’lumot juftligi mos berilgan?",
     ["Abulxayrxon – 1446-yilda poytaxtni Sig‘noqdan Turaga ko‘chirgan",
      "Shayboniyxon – Ko‘li Malik jangida Bobur qo‘shinlarini mag‘lub etgan",
      "Ubaydullaxon – 1513-yili poytaxtni Samarqanddan Buxoroga ko‘chirgan",
      "Abdulmo‘min – shayboniylar davlatida olti oy hukmronlik qilgan"]),
    ("O‘rta asrlarda qaysi davlatda amaldorlarni saralash uchun o‘tkazilgan imtihonda quyidagi talablar mavjud bo‘lgan?\n"
     "– Davlat boshqaruvi san’ati bo‘yicha insho yozish;\n"
     "– donishmandlar asarlaridan parchalarni yoddan aytib berish;\n"
     "– insoniylik burchini ko‘rsata olish.",
     ["Xitoy", "Inklar davlati", "Franklar davlati", "Hindiston"]),
    ("Berilgan ma’lumotlar xos bo‘lgan javobni aniqlang.\n"
     "– Nemanya sulolasi vakillarining hukmronligi;\n"
     "– Stefan Dushan davrida maxsus qonunlar to‘plamining qabul qilinishi;\n"
     "– Kosovo maydonida turklar bilan bo‘lgan jang.",
     ["o‘rta asrlarda Polsha tarixiga oid", "o‘rta asrlarda Serbiya davlati tarixiga oid",
      "o‘rta asrlarda Bolgariya davlati tarixiga oid", "o‘rta asrlarda Vengriya tarixiga oid"]),
    ("Quyidagi qaysi javobda asar va uning muallifi XATO berilgan?",
     ["Rafael Santi – «Sikstin madonnasi»", "Rembrandt – «Adashgan o‘g‘ilning qaytishi»",
      "Mikelanjelo Buonarroti – «David»", "Jon Lokk – «Utopiya»"]),
    ("Saljuqiylar hukmdori Sulton Sanjar hokimiyatini zaiflashtirgan voqeani belgilang.",
     ["qoraxitoylarning Movarounnahrga hujumi", "Eronning sharqiy saljuqiylar siyosiy ta’siriga o‘tishi",
      "G‘aznaviylar davlatida Mas’ud G‘aznaviyning hokimiyatga kelishi", "Somoniylar davlatining inqirozi"]),
    ("Amir Qazag‘on joriy etgan Chig‘atoy xonlarini nomigagina taxtga ko‘tarish an’anasi natijasida davlatchiligimiz tarixiga qanday yangi tushuncha kirib kelgan?",
     ["«kichik xon»", "«qo‘g‘irchoq xon»", "«valiahd»", "«amiri mas’um»"]),
    ("«Ushbu me’moriy yodgorlik Minorayi kalonning qarshisida joylashgan. Madrasa ikki ulkan gumbazi bilan boshqa tarixiy binolardan ajralib turadi. Uning kirish qismi kunbotar tomonda joylashgan. Madrasa binosi qurilishi 1530-yillarda boshlangan. U O‘zbekiston musulmonlari idorasi tasarrufida bo‘lib, sho‘rolar davrida diniy o‘quv yurti faoliyati vaqtincha to‘xtatilgan».\n"
     "Yuqorida berilgan ma’lumotlar qaysi me’moriy obidaga xos?",
     ["Baroqxon madrasasi (Toshkent)", "Mir Arab madrasasi (Buxoro)",
      "Ko‘kaldosh madrasasi (Toshkent)", "Modarixon madrasasi (Buxoro)"]),
    ("Quyidagilarning qaysi biri bronza davrida O‘rta Osiyo janubida dehqonchilik va hunarmandchilik rivojlanishi natijasi hisoblanadi?",
     ["O‘rta Osiyoda ilk diniy tasavvurlar vujudga kelishi", "Teshiktosh manzilgohining paydo bo‘lishi",
      "sopol buyumlardan foydalanishga o‘tilishi", "ilk shaharlar va davlatlarning vujudga kelishi"]),
    ("Quyidagi asarlarni ularning mualliflari asosida muvofiqlashtiring.\n"
     "1. Hofiz Tanish Buxoriy; 2. Amin Ahmad Roziy; 3. Zahiriddin Muhammad Bobur.\n"
     "a) «Boburnoma»; b) «Haft iqlim»; c) «Abdullanoma».",
     ["1-a, 2-b, 3-c", "1-c, 2-a, 3-b", "1-c, 2-b, 3-a", "1-b, 2-c, 3-a"]),
    ("Daniya qiroli Kanut quyidagi qaysi hududlarni o‘z ichiga olgan yirik davlat barpo etgan?\n"
     "1. Angliya; 2. Normandiya; 3. Bolgariya; 4. Norvegiya; 5. Shvetsiya; 6. Vengriya.",
     ["1, 3, 5", "2, 4, 6", "2, 3, 6", "1, 4, 5"]),
    ("Quyidagilardan qaysilari G‘ozonxon islohoti bilan bog‘liq?\n"
     "1. Mamlakat ahvolini yaxshilash maqsadida o‘tkazilgan;\n"
     "2. Pul islohoti Chig‘atoy ulusida mavjud pul tizimini takomillashtirish maqsadida o‘tkazilgan;\n"
     "3. Asosiy e’tibor davlatni markazlashtirishga, soliq tizimini tartibga solishga qaratilgan;\n"
     "4. 12,9 grammli kumush dirham, 2,15 grammli oltin dinor tangalar zarb qildirgan;\n"
     "5. Islohotlar natijasida mamlakat xo‘jaligi birmuncha yaxshilanadi.",
     ["1, 3, 5", "1, 2, 5", "2, 3, 4", "3, 4, 5"]),
    ("«Davlat – hukmdor – ma’lumot» mos berilgan javobni toping.",
     ["Midiya – Kambiz II – davlat o‘z qudratining cho‘qqisiga chiqdi",
      "Prussiya – Fridrix Vilgelm I – uni «qirol–askar» deb atashgan",
      "Franklar davlati – Xlodvig – Puate jangida arablar qo‘shinini tor-mor etdi",
      "Vengriya – Layosh – «Oltin bulla» nomli huquqiy hujjat muallifi hisoblanadi"]),
    # ---- 26–40: 3,4 ball ----
    ("Quyidagi yodgorliklarni ularga xos ma’lumotlar asosida moslashtiring.\n"
     "1. Oqchaxon qal’a; 2. Tuproqqal’a; 3. Oybo‘yirqal’a; 4. Kampirtepa.\n"
     "a) aksariyati qush shaklidagi toj kiydirilgan 30 ta qahramon portreti mavjud;\n"
     "b) yunon alifbosidagi kushon bitiklari topilgan;\n"
     "c) mil. avv. V–IV asrlarga xos yodgorlik hisoblanadi;\n"
     "d) 115 ta bo‘lgan bo‘yalgan loy haykallar topilgan.",
     ["1-c, 2-b, 3-a, 4-d", "1-a, 2-d, 3-c, 4-b", "1-b, 2-d, 3-a, 4-c", "1-a, 2-c, 3-d, 4-b"]),
    ("Quyidagilardan «Utopiya» (a) va «Don Kixot» (b) asarlari haqidagi berilgan ma’lumotlarni toping.\n"
     "1. Burjuaziya jamiyatida beva qolgan ayol qismati haqidagi asar;\n"
     "2. Mavjud bo‘lmagan, xayoliy jamiyat tasvirlangan asar;\n"
     "3. Adolatsizlik olamidagi so‘nggi oliyjanob ritsar haqidagi asar;\n"
     "4. Feodal davridagi saroy hayoti hamda oddiy xalq turmushi taqqoslangan asar.",
     ["a-2, b-3", "a-2, b-4", "a-1, b-2", "a-1, b-3"]),
    ("Shaxslarni ularga oid ma’lumotlar asosida moslashtiring.\n"
     "1. Foma Akvinskiy; 2. Buyuk Albert; 3. Luka Pacholi; 4. Dante Aligyeri.\n"
     "a) Ilk Uyg‘onish davrining birinchi rassomi bo‘ldi;\n"
     "b) Arastu falsafasi va xristianlik ta’limotini tadqiq qilib, ilohiyot asoslarini mustahkamladi;\n"
     "c) o‘z asarlarini cherkov tili bo‘lmish lotin tilida emas, balki italyan tilida yozdi;\n"
     "d) uning «Ilohiy nisbat to‘g‘risida» asari rassom va me’morlar uchun amaliy qo‘llanma bo‘lib xizmat qildi;\n"
     "e) Yevropada kimyo sohasiga oid dastlabki asarlardan birini yozdi.",
     ["1-b, 2-a, 3-e, 4-c", "1-b, 2-e, 3-d, 4-c", "1-c, 2-e, 3-d, 4-a", "1-e, 2-b, 3-d, 4-c"]),
    ("Jang va uning natijasi to‘g‘ri berilgan javobni toping.",
     ["Puate jangi (732-yil) – Buyuk Karlga «Bolg‘a» laqabi berildi",
      "Gastings jangi (1066-yil) – Kanut Angliya qiroli deb e’lon qilindi",
      "Antioxiya jangi (1097-yil) – Nuriddin Zangiy qo‘shini Damashqni egalladi",
      "Lenyano jangi (1176-yil) – Fridrix I qo‘shini italiyaliklardan mag‘lub bo‘ldi"]),
    ("Quyidagi voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Sirdaryo bo‘yida Shayboniyxon tomonidan Mahmudxon, Bobur va qalmoqlar qo‘shini tor-mor etildi.\n"
     "2. Sulton Ali Mirzo kaltabinlik bilan Samarqandni Shayboniyxonga jangsiz topshirdi.\n"
     "3. Zahiriddin Muhammad Bobur Ko‘li Malik jangida mag‘lubiyatga uchradi.\n"
     "4. Dashti Qipchoqlik Abulxayrxon Xorazmni egalladi.",
     ["4, 2, 1, 3", "4, 2, 3, 1", "4, 3, 2, 1", "2, 3, 4, 1"]),
    ("Quyidagi qaysi qatorda asar va uning muallifi XATO berilgan?",
     ["Rashiduddin Fazlulloh – «Tarixi jahongusho»", "Xusrav Dehlaviy – «Xizrxon va Duvalra»",
      "Zayniddin Vosifiy – «Badoye ul-vaqoye»", "Ahmad Fasih Havofiy – «Mujmali Fasihiy»"]),
    ("«Xorazm qovunlari, Jurjon xurmolari, shakarqamishi, limonlari, Niso uzumlari, behisi, baqlajoni, Marv bug‘doyi nafaqat mintaqada, balki undan tashqarida ham shuhrat qozongan».\n"
     "Ushbu ma’lumotga xos eng to‘g‘ri javobni belgilang.",
     ["Xiva xonligida sun’iy sug‘orish va dehqonchilik sohasi rivoj topgan",
      "Amir Temurning Xorazmni bosib olishi natijasida dehqonchilik rivojlangan",
      "Ilk o‘rta asrlarda Xorazm davlati tarkibiga Niso, Jurjon kabi hududlar ham kirgan",
      "Saljuqiylar davrida dehqonchilik rivojlanib, sug‘orish tizimi mukammallashgan"]),
    ("Qaysi variantda tarixiy ma’lumotga berilgan baho to‘g‘ri qo‘yilgan?",
     ["Alfonso X tomonidan yaratilgan «Huquqning yetti bo‘limi» Angliyadagi «Erkinlikning buyuk xartiyasi»ga qiyoslangan – to‘g‘ri",
      "Avislar sulolasidan Sancho I hukmronligi davridan boshlab, Portugaliyaning mustamlaka siyosati boshlanadi – noto‘g‘ri",
      "1380-yildagi g‘alabadan so‘ng Genuya floti va savdo kemalari Qora dengizga ham kirish huquqiga ega bo‘ldi – to‘g‘ri",
      "O‘rta asrlarda Kastiliyada ham qirol markazlashgan hokimiyat uchun boshqa Yevropa mamlakatlaridagi kabi zodagonlarga qarshi kurash olib bordi – noto‘g‘ri"]),
    ("Quyidagi qaysi shaharlarning jadal rivojlanishi va gullab-yashnashiga XV–XIX asrlardagi qul savdosi sabab bo‘lgan?\n"
     "1. Bristol; 2. Rim; 3. Tula; 4. Nant; 5. Ruan; 6. Vena.",
     ["1, 3, 5", "1, 4, 5", "2, 4, 6", "2, 3, 6"]),
    ("Quyidagi qaysi ma’lumotlar kidariylar tarixiga oid?\n"
     "1. Dastlab Sosoniylar davlatining janubiy qismida hukmronlik qilishgan;\n"
     "2. Balx davlat poytaxtiga aylantirilgan;\n"
     "3. Eftaliylar bilan to‘qnashishi natijasida Shimoliy Xitoyga chekingan;\n"
     "4. 456-yilda sodir bo‘lgan jangda g‘alaba qozonishgan;\n"
     "5. Xitoyga elchilar yuborishgan;\n"
     "6. Ularning dastlabki vatani Orol dengizi bo‘yi hisoblanadi;\n"
     "7. Hindistondagi Gupta davlatini egallashgan.",
     ["1, 2, 6, 7", "2, 5, 7", "2, 3, 4, 7", "1, 3, 5"]),
    ("Amir Temur bog‘lariga oid ma’lumotlarni moslashtiring.\n"
     "1. Bog‘i Baland; 2. Bog‘i Behisht; 3. Bog‘i Davlatobod; 4. Bog‘i Dilkusho.\n"
     "a) Amir Temurning xotinlaridan biri Tukal xonim sharafiga qurilgan;\n"
     "b) bog‘ning bir tarafida hayvonot bog‘i bo‘lib, turli xil hayvonlar saqlangan;\n"
     "c) bog‘ning hududi juda ham katta bo‘lib, yo‘qolib qolgan ot 6 oydan so‘ng topilgan ekan;\n"
     "d) Amir Temur bu bog‘da zafarli yurishlardan qaytgach, dam olgan, xorijiy elchilarni qabul qilgan;\n"
     "e) Samarqand shimolidagi Cho‘ponota maqbarasi yaqinida (hozirgi aeroport atrofi) Mironshohning qiziga atab qurilgan.",
     ["1-e, 2-d, 3-b, 4-c", "1-e, 2-b, 3-d, 4-a", "1-a, 2-b, 3-d, 4-c", "1-e, 2-d, 3-c, 4-a"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) 1512-yilning kuzida sodir bo‘lgan;\n"
     "b) jangdan so‘ng Zahiriddin Muhammad Bobur Kobulga qaytgan;\n"
     "c) 1512-yilning bahorida sodir bo‘lgan;\n"
     "d) jangdan so‘ng Zahiriddin Muhammad Bobur Hisor tomonga ketgan;\n"
     "e) jangda Shayboniyxon mag‘lub bo‘lishi natijasida o‘zi ham halok bo‘lgan;\n"
     "f) shayboniylar va Bobur o‘rtasida sodir bo‘lib, unda Bobur mag‘lubiyatga uchragan.",
     ["I-b,e; II-c,d; III-f", "I-a,d; II-b,f; III-c", "I-b,f; II-d,e; III-c", "I-a,b; II-c,d; III-f"],
     'img/q/ol9v1-37.svg'),
    ("O‘rta asrlarda Amerika xalqlari hayotiga oid to‘g‘ri ma’lumotni belgilang.",
     ["ot, sigir, qo‘y xonakilashtirilib, Yevropaga olib kelib sotilgan",
      "mehnat va ov qurollari tosh, jez va yog‘ochdan yasalgan",
      "shimolda, asosan, tuyasimon lamani, janubda itni boqishgan",
      "g‘ildirak, o‘tochar qurollarni amerikalik hindular bilishgan"]),
    ("Quyidagilardan voqea va uning natijasi to‘g‘ri berilgan javoblarni aniqlang.\n"
     "1. Kresi jangi sodir bo‘ldi (1346) → Fransuz qo‘shinlari mag‘lubiyatga uchradi;\n"
     "2. «Muz ustidagi jang» sodir bo‘ldi (1242) → Knyaz Dmitriy Ivanovich boshchiligidagi rus qo‘shinlari g‘alaba qozondi;\n"
     "3. Azenkur yaqinida jang bo‘lib o‘tdi (1415) → Ingliz qo‘shini qaqshatqich mag‘lubiyatga uchradi;\n"
     "4. Anbuk qal’asida hal qiluvchi jang bo‘ldi (1231) → Koryo qo‘shinlari yengilib, sulh tuzishga majbur bo‘ldi.",
     ["1, 2", "2, 4", "1, 4", "1, 3"]),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1701-yilda qirollik deb e’lon qilingan",
      "1731-yilda «Hunarmandchilik ustavi» qabul qilinib, ayollar mehnatiga ruxsat bergan",
      "Yetti yillik urush oqibatida Shimoliy Amerika va Hindistondagi mustamlakalaridan ayrilgan",
      "parlament faoliyatidan norozilarning Jon Lilbern boshchiligidagi qo‘zg‘oloni sodir bo‘lgan"],
     'img/q/ol9v1-40.jpg'),
])
assert TESTS[-1]['pm'] == 100, TESTS[-1]['pm']


# ===== 10-sinf, viloyat (hududiy) bosqichi =====
test('ol10v1', 10, '10-sinf · Viloyat bosqichi', {(1, 10): 1.3, (11, 25): 2.4, (26, 40): 3.4},
     '1A 2C 3A 4B 5B 6D 7B 8B 9D 10D 11C 12B 13B 14C 15C 16C 17A 18C 19C 20A '
     '21B 22D 23C 24D 25C 26C 27A 28B 29D 30A 31B 32C 33B 34C 35D 36A 37C 38C 39D 40D', [
    ("Quyidagi qaysi qal’a Makedoniyalik Aleksandrning Sug‘diyonaga yurishlari davrida Oksdan o‘tish joyida qurilib, unda g‘alla ombori mavjud bo‘lgan?",
     ["Kampirtepa qal’asi", "Aleksandriya Esxata", "Oqchaxon qal’a", "Uzundara qal’asi"]),
    ("Qaysi hudud Qoraxoniylar davlati g‘arbiy va sharqiy qismlarga bo‘lingach, uning sharqiy qismi tarkibiga kirgan?",
     ["Xuttalon", "Samarqand", "Yettisuv", "Choch-Iloq"]),
    ("Chingizxonning Xorazmshohlar davlatiga yurishi vaqtida Tog‘ayxon qaysi shahar mudofaasiga mas’ul bo‘lgan?",
     ["Samarqand", "Buxoro", "Urganch", "Xo‘jand"]),
    ("Quyidagi qaysi elchi «Ost-Indiya» kompaniyasining maxfiy topshiriqlarini bajarish maqsadida Buxoroga kelgan?",
     ["A. Vamberi", "D. Trebek", "F. Beneveni", "Pazuxin"]),
    ("XIX asr o‘rtalarida Buxoro amirligidagi qaysi lavozim egasiga tashqi aloqalarni yuritish vazifasi ham yuklatilgan?",
     ["mirzaboshi", "devonbegi", "dodxoh", "shig‘ovul"]),
    ("Franklar hukmdori Karlga «Buyuk» nomi berilishi sababi NOTO‘G‘RI izohlangan javobni toping.",
     ["harbiy yurishlarga boshchilik qilganligi uchun", "yirik saltanat tuzganligi uchun",
      "maorif va madaniyatga homiylik qilgani uchun", "sulolaning eng yoshi katta vakili bo‘lganligi uchun"]),
    ("IX asrda quyidagi qaysi hududda shifokorlar tayyorlaydigan Salerno tibbiyot maktabi ochilgan?",
     ["Ispaniya", "Italiya", "Germaniya", "Fransiya"]),
    ("«Nal va Daman» poemasi muallifi kim?",
     ["Nilakanta", "Abul Fayziy", "Ramakrishna Paramahamsa", "Svami Vivekananda"]),
    ("Quyidagilardan qaysi biri 1913-yili Turkiyada hokimiyatga kelgan uchlik tarkibiga kirmagan?",
     ["Tal’at posho", "Anvar posho", "Jamol posho", "Nadim posho"]),
    ("Qaysi tarixchi o‘z asarida Chig‘atoy ulusida Amir Qazag‘onning hukmronlik davrini «oddiy odamlar … dilida ro‘zg‘or tashvishidan shikoyat qolmadi va Anushervon adolati haqidagi hikoyalar xalq xotirasidan unutildi» deya izohlagan?",
     ["Ibn Battuta", "Shihobiddin Nasaviy", "Abulg‘oziy Bahodirxon", "Muiniddin Natanziy"]),
    # ---- 11–25: 2,4 ball ----
    ("Quyidagilardan qaysilari O‘rta Osiyoga bostirib kelgan yunon-makedon sarkardalari hisoblanadi?\n"
     "1. Krater; 2. Ranosbat; 3. Enkidu; 4. Karan; 5. Farasman; 6. Krez.",
     ["1, 2, 4, 6", "2, 4, 5", "1, 4", "3, 5, 6"]),
    ("Mirzo Ulug‘bek tashqi savdodan davlat xazinasiga tushadigan daromadni ko‘paytirish maqsadida qanday tadbir qo‘llagan?",
     ["Termiz, Andijon va Toshkentdagi zarbxonalar faoliyatini cheklagan", "tamg‘a solig‘i miqdorini oshirgan",
      "chet el savdogarlaridan olinadigan soliqni bekor qilgan", "Xuroson va Iroq savdogarlarini ayrim to‘lovlaridan ozod qilgan"]),
    ("Ko‘kxon jasorati quyidagi qaysi voqea bilan bog‘liq?",
     ["Chingizxonning Samarqandni egallashi", "Chingizxonning Buxoroga hujumi",
      "Irg‘iz jangida mo‘g‘ullarning g‘alabasi", "Urganch shahrining suvga bostirilishi"]),
    ("Qoraqalpoqlarning to‘g‘ridan to‘g‘ri Rossiyaga o‘lpon to‘lay boshlashi qaysi voqea bilan bog‘liq?",
     ["Eron shohi Nodirshohning vafot etishi", "Abulxayrxon tomonidan qoraqalpoqlarning bo‘ysundirilishi",
      "Mamanbiy boshchiligidagi elchilarning Peterburgga borishi", "Qoraqalpoqlarning Xiva xonligidan mustaqil bo‘lishi"]),
    ("Quyidagi qaysi omil Xiva xonligi xo‘jaligining paxta yetishtirishga ixtisoslashuvi jadallashishiga sabab bo‘lgan?",
     ["Birinchi jahon urushining boshlanishi", "Anushaxonning hokimiyatni egallashi",
      "Rossiya bilan savdo-sotiqning rivojlanishi", "Buyuk ipak yo‘li ahamiyatining pasayishi"]),
    ("Berilgan ma’lumotlar qaysi javobga aloqador ekanligini aniqlang.\n"
     "– Yevropaning yengilmasligi haqidagi afsonaning yo‘qqa chiqishi;\n"
     "– saljuqiylar tomonidan nemis salibchilarining tor-mor etilishi;\n"
     "– fransiyalik salibchilarning Damashqni egallay olmay, Yevropaga qaytishi.",
     ["Sakkizinchi salib yurishlari", "To‘rtinchi salib yurishlari", "Ikkinchi salib yurishlari", "Birinchi salib yurishlari"]),
    ("O‘rta asrlarda mavsumiy bayramlar davomida tomosha qo‘yuvchi kishilar turli mamlakatlarda turlicha nomlangan. Quyida ularni o‘z davlati bilan moslashtiring.\n"
     "1. Menestrel; 2. Shpilman; 3. Jonglyor.\n"
     "a) Germaniya; b) Angliya; c) Fransiya.",
     ["1-b, 2-a, 3-c", "1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-a, 2-c, 3-b"]),
    ("Angliya hukmdori Karl I davriga xos bo‘lgan ma’lumotlarni belgilang.\n"
     "1. Parlament tarqatib yuborildi;\n"
     "2. Mamlakatda reformatsiya o‘z nihoyasiga yetdi;\n"
     "3. Uning shaxsiy hukmronligi o‘rnatildi;\n"
     "4. Shimoliy grafliklar va Uels ilk bor qirol hokimiyatini tan oldi;\n"
     "5. Savdogarlar, yangi dvoryanlar, hurfikr dindorlar davlat ishlaridan chetlatildi;\n"
     "6. Angliya «dunyo ustaxonasi» deb atala boshlandi.",
     ["1, 3, 4", "2, 5, 6", "1, 3, 5", "2, 3, 6"]),
    ("«1905–1907-yillarda Rossiyada inqilob sodir bo‘ldi. Inqilobdan so‘ng podsho hokimiyatda qoldi, hukmron qatlam o‘zgarmadi, byurokratiya yo‘q bo‘lmadi, korrupsiya yanada kuchaydi, odamlarning yashash darajasi tushib ketdi. Lekin inqilobgacha ishchilarni ekspluatatsiya qilish yuqori darajada bo‘lgan bo‘lsa, inqilobdan so‘ng ish haqi oshirilib, ish vaqti 9–10 soatgacha qisqartirildi».\n"
     "Berilgan ma’lumotlarni o‘qing va to‘g‘ri xulosani toping.",
     ["inqilob natijasida Davlat Dumasi faoliyati tugatildi",
      "inqilob ish vaqtini qisqartirdi, lekin siyosiy erkinliklar va shaxs daxlsizligini bekor qildi",
      "inqilob o‘z oldiga qo‘ygan jiddiy muammolarni hal qilmadi",
      "u Rossiyada 1917-yili yana bir bor inqilob sodir bo‘lishining oldini oldi"]),
    ("Haylboshi lavozimi egasi Somoniylar davlatida (a) va Qoraxoniylar davlatida (b) qanday vazifalarni bajargan?",
     ["a – kichik qo‘shin boshlig‘i, b – otliqlar sardori", "a – to‘rt kishidan iborat guruh boshlig‘i, b – xazinachi",
      "a – mehmonlarni qabul qilish xizmati boshlig‘i, b – kichik qo‘shin boshlig‘i", "a – kichik zobit, b – oliy hukmdor hujjatlari yurituvchisi"]),
    ("Chig‘atoy ulusi hukmdori Ali Sulton tomonidan buddaviylik va nasroniy dinidagi ruhoniylarning quvg‘in qilinishi qaysi voqea sababli yuz bergan?",
     ["Xulakiylar davlatining tashkil topishi", "Chig‘atoy ulusining sharqiy qismida vabo tarqalishi",
      "Muborakshoh va Baroqxonlarning Movarounnahrga kelishi", "Guyukxonning «ulug‘ xon» deb e’lon qilinishi"]),
    ("She’r va uning muallifi to‘g‘ri berilgan javobni toping.",
     ["Berdaq – «O‘roqchilar»", "Oybek – «Qo‘lingga qurol ol!»", "Hamid Olimjon – «Yovga o‘lim!»", "Kunxo‘ja Ibrohim – «Cho‘ponlar»"]),
    ("Quyidagilarni moslashtiring.\n"
     "1. German qabilalari tomonidan rimliklarga yetkazib berilgan mahsulotlar;\n"
     "2. Rimliklar tomonidan german qabilalariga yetkazib berilgan mahsulotlar.\n"
     "a) qullar; b) qurollar; c) oltin idishlar; d) porox.",
     ["1-b; 2-a", "1-c; 2-d", "1-a; 2-b", "1-d; 2-c"]),
    ("Quyidagilardan aleutlar haqidagi ma’lumotni belgilang.",
     ["bu xalqlarni ba’zan «Yangi dunyo yunonlari» degan nom bilan ham atashadi",
      "bu xalqlar bosib olgan qabilalarini kechua tilini o‘rganishga majbur qilishgan",
      "Chukotkaning sharqiy chekkasigacha bo‘lgan hududda yashovchi tub yerli aholi hisoblanadi",
      "suv o‘tmaydigan yopinchig‘i va bosh kiyimlari bilan boshqa qabilalardan ajralib turadi"]),
    ("Berilgan ma’lumotlar xos bo‘lgan shaxsni belgilang.\n"
     "«U «Amerika otalari»dan biri hisoblanib, XVIII asrning 50-yillaridan boshlab siyosat bilan jiddiy shug‘ullana boshladi. Uning faol ishtiroki natijasida Amerika mustamlakalari Angliyadan ajralib chiqdi. Keyinchalik Fransiyaga Qo‘shma shtatlarning birinchi diplomatik vakili sifatida keldi. Fan bilan shug‘ullanib, yashinqaytargichni ixtiro qildi va elektr sohasida kashfiyotlar amalga oshirdi. Qullikning bekor qilinishi haqidagi petitsiyaga qo‘l qo‘yishi uning eng so‘nggi siyosiy harakati bo‘ldi».",
     ["Jorj Vashington", "Jon Jey", "Benjamin Franklin", "Avraam Linkoln"]),
    # ---- 26–40: 3,4 ball ----
    ("Misr tarixiga oid quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) asoschisi Yaxmos;\n"
     "b) Sinay yarim oroli bosib olindi;\n"
     "c) davlat hukmdorlari fir’avnlar bo‘lib, ular yurishlarga boshchilik qilgan;\n"
     "d) giksoslar Misrni bosib oldi;\n"
     "e) Tutmos II davrida Falastin, Finikiya va Suriyani istilo qilish boshlandi;\n"
     "f) Sinay yarim orolidagi mahalliy qabilalar Misrga soliq to‘lay boshladi.",
     ["I-a,f; II-b,e; III-d", "I-a,e; II-b,f; III-c", "I-b,f; II-a,e; III-c", "I-e,f; II-a,b; III-d"],
     'img/q/ol10v1-26.svg'),
    ("Asar va uning muallifi o‘zaro mos berilgan javobni toping.\n"
     "1. «At-Ta’rix» («Tarix»); 2. «Kitob masolik va-l-mamolik»; 3. «Mo ba’da at-tabia»; 4. «Risolatun fi taqsim al-mavjudot».\n"
     "a) Abu Ali ibn Sino; b) Aristotel; c) Imom Termiziy; d) Istaxriy; e) Narshaxiy.",
     ["1-c, 2-d, 3-b, 4-a", "1-a, 2-d, 3-b, 4-e", "1-e, 2-b, 3-d, 4-a", "1-c, 2-d, 3-a, 4-e"]),
    ("Quyidagi shaxslardan qaysilari Amir Temur faoliyatiga oid tarixiy, badiiy yoki musiqiy asarlar yozgan?\n"
     "1. Grinlo; 2. Nizomiddin Shomiy; 3. Alouddin Juvayniy; 4. G‘iyosiddin Ali; 5. Xristofor Kolumb; 6. Perondino; 7. Pero Meksika; 8. Frensis Berton; 9. Georg Hendel; 10. Jan-Pol Ru.",
     ["1, 2, 3, 6, 7, 10", "1, 2, 4, 6, 7, 9, 10", "2, 3, 5, 6, 8, 9, 10", "2, 3, 4, 7, 8, 9"]),
    ("Voqea va uning natijasi to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Abdullaxon II pul islohoti o‘tkazdi → Tarkibining to‘rtdan bir qismini kumush tashkil qilgan va bozorda muomalada bo‘lgan asosiy tanga zarb etildi;\n"
     "2. 1576-yilda Eronda siyosiy inqiroz yuzaga keldi → Usmonli sultoni Murod III siyosiy inqirozni bartaraf etishda safaviylarga yordam berdi;\n"
     "3. Anushaxon turkmanlar, Ashtarxon ruslari bilan aloqalarni tikladi → Turkmaniston hududi orqali Kaspiy dengizi va Xiva o‘rtasidagi savdo yo‘li qayta ochildi.",
     ["1-to‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri", "1-noto‘g‘ri, 2-to‘g‘ri, 3-noto‘g‘ri",
      "1-to‘g‘ri, 2-to‘g‘ri, 3-noto‘g‘ri", "1-noto‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri"]),
    ("Nuqtalar o‘rniga mos keluvchi javoblarni toping.\n"
     "«1886-yil …1… tomonidan «Turkiston o‘lkasini boshqarish haqidagi Nizom» tasdiqlandi. Unga muvofiq Qurama uyezdining nomi …2… deb o‘zgartirildi va Turkiston general-gubernatorligining ma’muriy boshqaruvi yangi idora – …3… bilan to‘ldirildi».",
     ["1 – Aleksandr III; 2 – Toshkent uyezdi; 3 – Turkiston general-gubernatori Kengashi",
      "1 – Aleksandr III; 2 – Toshkent uyezdi; 3 – Viloyat boshqaruvining sud bo‘limlari",
      "1 – Aleksandr III; 2 – Samarqand uyezdi; 3 – Turkiston general-gubernatori Kengashi",
      "1 – Aleksandr II; 2 – Samarqand uyezdi; 3 – Viloyat boshqaruvining sud bo‘limlari"]),
    ("Mayya davlatiga xos bo‘lgan ma’lumotlarni belgilang.\n"
     "1) Yer taqchil bo‘lganidan sollarda «suzuvchi dalalar» yaratganlar;\n"
     "2) Hukmron qabila vakillaridan tlatoani saylangan: lashkarboshi, oliy hukmdor va bosh kohin bo‘lgan;\n"
     "3) Shahar-davlatlarni «buyuk kishi» – hukmdor boshqargan, hokimiyati merosiy bo‘lgan;\n"
     "4) Hunarmandlari qush patlaridan tovus kabi tovlanadigan kashtalar tikishda mohir bo‘lgan;\n"
     "5) Kohinlar sayyoralarning quyosh tevaragida aylanish vaqtini hisoblab chiqqan;\n"
     "6) Saroy va ibodatxonalarning derazalari bo‘lmagan: eshiklar orqali yoritilgan;\n"
     "7) Har yili madhiya, qissalar yozadigan shoir-qo‘shiqchilar musobaqalari o‘tkazilgan;\n"
     "8) Iqtisodiy-madaniy taraqqiyoti yozuvni yaratishga imkon bergan.",
     ["1, 2, 5, 8", "3, 5, 6, 8", "1, 3, 5, 7", "2, 4, 6, 7"]),
    ("«Davlat – hukmdor – ma’lumot» mos berilgan javobni toping.\n"
     "1. Fransiya – Filipp II – Inglizlarga qarshi urushib, Men, Tyuren kabi hududlarni qo‘shib oldi;\n"
     "2. Angliya – Ioann – «Erkinlikning buyuk xartiyasi»ni imzolamadi, lekin uning shartlarini bajarishga majbur bo‘ldi;\n"
     "3. Granada – Sancho Garsiya – Uning birinchi qiroli hisoblanadi;\n"
     "4. Portugaliya – Dinish – Koimbra universitetiga asos soldi;\n"
     "5. Novgorod knyazligi – Ivan III – Veche siyosiy muassasa sifatida yo‘q qilindi.",
     ["2, 3", "2, 4, 5", "1, 4", "1, 4, 5"]),
    ("Shartnomalar va ularning natijasi mos berilgan javobni belgilang.\n"
     "1. Fransiya va Shimoliy Amerika shtatlari o‘rtasida tuzilgan ittifoqchilik shartnomasi (1778);\n"
     "2. Rossiya–Shvetsiya tinchlik shartnomasi (1721);\n"
     "3. Koreya va manchjurlar o‘rtasida imzolangan shartnoma (1637);\n"
     "4. Buxarestda imzolangan Rossiya–Usmonli turklar tinchlik shartnomasi (1812).\n"
     "a) Vengriya hududlari Turkiya va Avstriya o‘rtasida bo‘lib olindi;\n"
     "b) Fransiya va Angliya o‘rtasida urush boshlandi;\n"
     "c) Moldaviyaning sharqiy qismi Rossiyaga qo‘shib olindi;\n"
     "d) Koreya minlar bilan munosabatlarni to‘xtatish va Xitoyga qarshi urushda manchjurlarga yordam berish majburiyatini oldi;\n"
     "e) Rossiya Boltiq dengiziga chiqish huquqiga ega bo‘ldi.",
     ["1-c, 2-e, 3-d, 4-a", "1-b, 2-e, 3-d, 4-c", "1-b, 2-e, 3-d, 4-a", "1-d, 2-b, 3-a, 4-c"]),
    ("Tarixiy ma’lumotga berilgan baho to‘g‘ri ko‘rsatilgan variantni toping.",
     ["Sidney Tomas kashf etgan suyuq cho‘yanni tozalash usuli fosfatlarga boy temir rudalaridan foydalanish imkonini yaratdi – noto‘g‘ri",
      "Angliya dunyoning birinchi sanoat mamlakati maqomini yo‘qotishi natijasida «Pax Britanica» («Britaniya dunyosi») davri boshlandi – to‘g‘ri",
      "1871-yil bahorida qabul qilingan konstitutsiya Prussiyaning Germaniya imperiyasidagi yetakchilik roliga barham berdi – noto‘g‘ri",
      "XIX asr boshiga kelib Angliyada barqaror fuqarolik jamiyati to‘liq shakllandi – to‘g‘ri"]),
    ("Quyidagi davlatlarni ularga xos ma’lumotlar asosida moslashtiring.\n"
     "1. G‘arbiy Turk xoqonligi; 2. Somoniylar davlati; 3. G‘aznaviylar davlati; 4. Qoraxoniylar davlati.\n"
     "a) Elchilar oldiga shaxmat va nardni raqiblaridan ustun darajada o‘ynash talabi ham qo‘yilgan;\n"
     "b) Samjuriy, Alptegin, Tosh, Foyiq kabi turkiy qullardan viloyat hokimlari, harbiylar, hatto davlat boshliqlari yetishib chiqqan;\n"
     "c) Davlatda tarkibida oltindan tashqari qo‘shimcha metall aralashmasi bo‘lgan dinor rukniy deyilgan;\n"
     "d) Ulug‘ hojib nafaqat hojiblar orasida, balki butun mamlakat hayotida katta mavqega ega bo‘lgan;\n"
     "e) Farg‘ona, Sug‘d, Choch, Toxariston, Xorazm va boshqa mulklardagi boshqaruv tartibi asosan mahalliy sulolalar qo‘lida bo‘lgan.",
     ["1-e, 2-d, 3-c, 4-b", "1-c, 2-b, 3-e, 4-a", "1-a, 2-b, 3-d, 4-e", "1-e, 2-b, 3-d, 4-a"]),
    ("Berilgan har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. O‘rta asrlar savdogarlari va hunarmandlari o‘zlarining umumiy manfaatlarini himoya qilishda gildiyalardan foydalanishgan.\n"
     "2. Yevropada X–XII asrlarga kelib ulgurji hamda chakana savdoni amalga oshirish uchun yarmarkalar vujudga keldi.\n"
     "3. Dunyodagi ilk birja Bryuggeda (hozirgi Fransiyada joylashgan) Van der Burse oilasining uyi yonidagi maydonda bo‘lib o‘tgan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri"]),
    ("Quyidagilardan «Chaqaloq ko‘targan Madonna» (a) va «Mona Liza» (b) asarlari haqida berilgan ma’lumotlarni toping.\n"
     "1. Yorug‘lik va soyaning yumshoq oqimlarida ona o‘z go‘dagini bag‘riga bosib turibdi;\n"
     "2. Tomoshabinga tik boqib turibdi, lablarida sezilar-sezilmas tabassum mavjud;\n"
     "3. Oyoqyalang Bibi Maryam go‘yo bulutlarni bosmayotganday, o‘z qismatiga peshvoz chiqmoqda;\n"
     "4. Yirtiq kiyim va sochsiz bosh o‘tgan umr kulfatlaridan dalolat beradi.",
     ["a-3, b-1", "a-1, b-4", "a-1, b-2", "a-3, b-2"]),
    ("Buxoro xoni Abdullaxon II davrida quyidagi qaysi shaharlarda tanga zarb etiluvchi zarbxonalar mavjud bo‘lgan?\n"
     "1. Andijon; 2. Buxoro; 3. G‘azna; 4. Hisor; 5. Balx; 6. Samarqand; 7. Tabriz; 8. Toshkent.",
     ["1, 3, 5, 8", "1, 3, 5, 7", "2, 5, 6, 8", "2, 4, 6, 7"]),
    ("Quyidagi voqealarni sodir bo‘lgan yillariga ko‘ra xronologik ketma-ketlikda joylashtiring.\n"
     "1. Aleksandr II «Turkiston viloyatini idora qilish to‘g‘risidagi Muvaqqat Nizom»ni tasdiqladi.\n"
     "2. Nasriddinbek Qo‘qon xonligi taslim bo‘lganligi haqidagi shartnomani imzoladi.\n"
     "3. Buxoro amirligi va Eron o‘rtasidagi chegara masalasida Eron shohi va Rossiya elchisi maxfiy shartnoma imzolashdi.\n"
     "4. Toshkentda «Shahar nizomi» joriy etilib, shahar boshqaruvi Dumaga o‘tdi.\n"
     "5. Turkistonda mustamlakachilar ma’murlarga qarshilik ko‘rsatgan oddiy fuqarolarni bevosita harbiy dala sudiga bera boshladi.",
     ["1, 2, 3, 4, 5", "1, 4, 3, 2, 5", "2, 5, 4, 1, 3", "1, 2, 4, 3, 5"]),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga xos bo‘lgan to‘g‘ri ma’lumotni toping.",
     ["XIX asrda «o‘z-o‘zini kuchaytirish» nomli taraqqiyotning yangicha yo‘li ishlab chiqildi",
      "1889-yili qabul qilingan konstitutsiyasiga binoan mamlakat konstitutsion monarxiyaga aylandi",
      "1879-yili rus ofitserlari boshchiligida tuzilgan kazaklar polki keyinchalik brigadaga aylantirildi",
      "XIX asrning ikkinchi yarmidan mamlakatga ingliz kapitali kirib kela boshladi"],
     'img/q/ol10v1-40.jpg'),
])
assert TESTS[-1]['pm'] == 100, TESTS[-1]['pm']


# ===== 11-sinf, viloyat bosqichi =====
test('ol11v1', 11, '11-sinf · Viloyat bosqichi', {(1, 10): 1.3, (11, 25): 2.4, (26, 40): 3.4},
     '1A 2C 3A 4D 5D 6B 7C 8C 9D 10A 11B 12B 13C 14B 15B 16D 17D 18B 19A 20D '
     '21C 22D 23A 24C 25A 26B 27A 28B 29D 30D 31C 32B 33A 34B 35A 36A 37D 38A 39B 40A', [
    ("Quyidagi qaysi organ 1990-yilgacha yurtimizda ijro hokimiyati vazifasini bajargan?",
     ["Ministrlar Soveti", "Bosh vazir", "Vitse-prezident", "Oliy Kengash"]),
    ("Sayid Olimxon «Buxoro xalqining hasrati tarixi» asarida favqulodda elchi sifatida Toshkentdan Buxoroga kelgan Baranovni qaysi lavozim egasi sifatida tilga olgan?",
     ["ichki ishlar vaziri", "moliya ishlari vaziri", "tashqi ishlar vaziri", "qishloq xo‘jaligi vaziri"]),
    ("1792–1793-yillarda Norbo‘tabiy tomonidan Pekinga yuborilgan elchilarga kim boshchilik qilgan?",
     ["Mirza Muhammad Rahim", "Abdulqosim", "Bobojon", "Xoja Mir Qurbon"]),
    ("Chingizxonning Xorazmshohlar davlatiga yurishida quyidagi qaysi shaharni bosib olish uchun Jo‘chi boshchiligidagi qo‘shin yuborilgan?",
     ["Samarqand", "Banokat", "O‘tror", "Jand"]),
    ("Qaysi buyuk vatandoshimiz o‘zining tibbiyotga bag‘ishlangan «Saydana» asarida dorivor moddalar nomini 30 ta tilda yozib chiqqan?",
     ["Abu Ali ibn Sino", "Mahmud Qoshg‘ariy", "Tojiddin Hakim", "Abu Rayhon Beruniy"]),
    ("Machu-Pikchu hozirgi qaysi davlat hududida joylashgan?",
     ["Turkiya", "Peru", "Kuba", "Meksika"]),
    ("1307-yilda Xitoydan Fors ko‘rfaziga yuborilgan savdo kemalariga kim boshchilik qilgan?",
     ["Van Dayuan", "Chjan Xe", "Suy Yangchyuy", "Marko Polo"]),
    ("Dori tayyorlash va saqlashdagi talablar bo‘yicha yirik asar yaratib, unda 1900 ga yaqin o‘simlik, hayvonot va minerallarga oid dorilar haqida yozib qoldirgan xitoylik shifokorni belgilang.",
     ["Syuy Guansi", "Su Insin", "Li Shi Chjen", "Van Yanmin"]),
    ("Quyidagi qaysi davlat XX asrda Fransiya mustamlakasi bo‘lgan?",
     ["Oltin Qirg‘oq", "Angola", "Filippin", "Gvineya"]),
    ("Fransiyaning qaysi prezidenti «Xalq harakati uchun ittifoq» partiyasining yetakchisi hisoblangan?",
     ["Nikola Sarkozi", "Fransua Olland", "Emmanuel Makron", "Marin Le Pen"]),
    # ---- 11–25: 2,4 ball ----
    ("Xorazmshohlar davlati hukmdori Takash faoliyati bilan bog‘liq to‘g‘ri ma’lumotlarni toping.\n"
     "1. Kirmonni bo‘ysundirish uchun qilgan yurishi chog‘ida vafot etdi;\n"
     "2. Nishopurni egallab, Ozarbayjonga harbiy yurish uyushtirdi;\n"
     "3. Sultonshoh Mahmud vafotidan so‘ng yakka hukmdor bo‘ldi;\n"
     "4. G‘arbiy Eronning ayrim qismlarini bo‘ysundirdi;\n"
     "5. Majburiy umumxalq harbiy ta’lim tizimini joriy qildi;\n"
     "6. Bag‘dodni zabt etish uchun tayyorgarlik ko‘rdi.",
     ["1, 3, 5", "3, 4, 6", "2, 4, 5", "1, 2, 6"]),
    ("Shayboniylar davlatida qarovsiz qolgan mulk yerlaridan foydalanish haqida qaror qabul qilinishi qaysi voqea bilan bog‘liq?",
     ["Shayboniyxonning halok bo‘lishi", "Konigilda yirik olimlar ishtirokida majlis o‘tkazilishi",
      "davlat poytaxtining Buxoroga ko‘chirilishi", "Abdullaxon tomonidan Oqchobda band qurilishi"]),
    ("Meydzi davrida Yaponiyada o‘tkazilgan harbiy islohotlar to‘g‘ri berilgan javobni toping.\n"
     "1. Umumiy harbiy majburiyat joriy etildi;\n"
     "2. Samuraylar avvalgi mavqeyini yo‘qotdi;\n"
     "3. Qo‘shin mafkurasi «yevropachalashtirildi»;\n"
     "4. Qo‘shin samuraylik asosida chaqiriladigan bo‘ldi;\n"
     "5. Yevropacha nusxadagi yangi qo‘shinning shakllanishi belgilandi;\n"
     "6. Angliyadan harbiy mutaxassislar taklif etildi.",
     ["1, 2, 6", "2, 4, 6", "1, 2, 5", "1, 3, 5"]),
    ("«Baynalmilal yordam ko‘rsatish bahonasi bilan boshlangan ushbu urush SSSRga juda qimmatga tushdi. Yuz ming nafar harbiyni oziq-ovqat, kiyim-kechak, qurol-yarog‘ va boshqa zaruratlar bilan ta’minlash uchun o‘n yilda 100 000 000 000 rubldan ortiq mablag‘ sarflangandi. Eng fojialisi, mazkur g‘ayriinsoniy urushda 1 515 nafar o‘zbekistonlik halok bo‘ldi».\n"
     "Matn voqealari quyidagi qaysi urushga xos?",
     ["Ikkinchi jahon urushi", "«Sovet–afg‘on» urushi", "«Rus–chechen» urushi", "Eron–Iroq urushi"]),
    ("Nima sababdan yurtimizdagi Prezident maktablari dastlab cheklangan miqdorda tashkil etilgan?",
     ["chunki yurtimizda tarix fani bo‘yicha oliy toifali ustozlar soni kam edi",
      "chunki ularni boshqarish uchun yangi modelni sinab ko‘rish zarur edi",
      "sababi Prezident maktabiga kirish imtihonlari bo‘lmas edi",
      "sababi dastlabki vaqtlarda bunday maktablar faoliyati o‘zini oqlamadi"]),
    ("Quyidagilardan qaysi biri Angliyada «daniyaliklar puli» solig‘ining joriy etilishi bilan bog‘liq?",
     ["Lex daryosi bo‘yidagi jang", "Kanutning Angliyaga hujumi",
      "Gastings jangida inglizlar mag‘lubiyati", "Buyuk Alfred hukmronligi"]),
    ("Quyidagi ma’lumotlar xos bo‘lgan asarni belgilang.\n"
     "– Renarning Boduenni masxara qilishi;\n"
     "– ayiq obrazidagi Brenning kuchli, lekin befarosat qilib tasvirlanishi;\n"
     "– zodagon, ruhoniylarning oddiy kishilarga munosabati kinoya qilinishi.",
     ["«Atirgul haqida roman»", "«Sid haqida qo‘shiq»", "«Robin Gud afsonasi»", "«Tulki haqida roman»"]),
    ("O‘rta asrlarda Italiyaning shimolida (a) va janubida (b) joylashgan hududlarni belgilang.",
     ["a – Sitsiliya qirolligi; b – Toskaniya shaharlari", "a – Lombardiya viloyati; b – Sitsiliya qirolligi",
      "a – Papa davlati; b – Toskaniya shaharlari", "a – Papa viloyati; b – Lombardiya viloyati"]),
    ("Quyidagi qaysi qatorda davlat va uning XX asr tarixiga oid ma’lumot XATO berilgan?",
     ["Portugaliya – Marselu Kaetanu davrida armiyada rejimga qarshi «Yosh ofitserlar» tashkiloti tuzildi",
      "Misr – Jamol Abdul Nosir boshchiligidagi «Yosh ofitserlar» ma’lum muddat hukumatni boshqardi",
      "Yaponiya – «Yosh ofitserlar» ta’siri ostida bosqinchilik yo‘lidan jadal ketdi",
      "Liviya – «Yosh ofitserlar» tashkiloti tomonidan monarxiya ag‘darib tashlandi"]),
    ("Rossiya–Ukraina urushining boshlanishi Germaniya iqtisodiyotiga qanday ta’sir etdi?",
     ["qurol sotish natijasida Germaniya iqtisodiyoti gullab-yashnadi",
      "«Volkswagen» kompaniyasi tomonidan 360 ta yangi zavod ochildi",
      "uglevodorod tanqisligiga butunlay chek qo‘yildi",
      "Germaniya iqtisodida bir qator muammolar paydo bo‘ldi"]),
    ("Qadimgi davlatlar va ularga xos ma’lumotlarni o‘zaro moslashtiring.\n"
     "1. Qadimgi Xitoy; 2. Qadimgi Hindiston; 3. Qadimgi Mesopotamiya.\n"
     "a) savdo-sotiqda kumush quymasi ko‘rinishidagi metall tangalar ishlatilgan;\n"
     "b) bolalar hamisha ota-onalari tabaqasiga mansub deb topilgan;\n"
     "c) asosiy dehqonchilik ekinlari javdar va bug‘doy bo‘lgan.",
     ["1-c, 2-a, 3-b", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a", "1-b, 2-c, 3-a"]),
    ("Miloddan avvalgi IV–III asrlarda Qadimgi Xorazmda joylashgan qaysi shaharlarda binokorlik ishlari amalga oshirilgan?\n"
     "1. Shoshtepa; 2. Xiva; 3. Jonbosqal’a; 4. Bozorqal’a; 5. Oqchaxon qal’a.",
     ["1, 2, 5", "1, 3, 5", "3, 4, 5", "2, 3, 4"]),
    ("Yuz yillik urushga olib kelgan sabablardan birini belgilang.",
     ["Angliya va Fransiyaning Flandriya masalasida kelisha olmaganligi",
      "Jakeriya qo‘zg‘olonida inglizlarning isyonchilarga yordam berishi",
      "Janna D’Arkning burgundlar tomonidan asir olinganligi",
      "Kapetinglar sulolasining dunyoni egallash da’vosi bilan chiqishi"]),
    ("Temuriylar davlati mahalliy boshqaruvida viloyat, tuman va shaharlarda moliya ishlarini 3 ta vazir boshqargan: birinchisi xiroj miqdorini belgilash va uni yig‘ish bilan, ikkinchisi soliqlardan tushgan mablag‘larni navkarlar o‘rtasida taqsimlash bilan shug‘ullangan. Uchinchi vazirning vazifasi nimadan iborat bo‘lgan?",
     ["bozordagi narx-navoni nazorat qilish", "sud jarayonini tashkil etish",
      "egasiz mulklarni boshqarish", "elchilarga yer taqsimlab berish"]),
    ("Berilgan ma’lumotlar xos bo‘lgan shaxsni belgilang.\n"
     "«U saroy fitnasi natijasida otasini taxtdan ag‘darib, qonli jangda uch aka-ukasini yengib, taxtga keldi. Tajribali qo‘mondon va siyosiy nayranglarning ustasi bo‘lgan. Hukmronligi davrida Dekan vodiysiga bir necha yurishlar uyushtirib, eng chekka janubdan tashqari butun Hindiston hududini birlashtirdi. Jizya solig‘ini qaytadan tikladi va qolgan soliqlar miqdorini oshirdi. 1675-yilda sikxlarning yo‘lboshchisi guru Teg Baxadurni Dehlida qatl qildirdi».",
     ["Shoh Avrangzeb", "Shohjahon", "Jahongir", "Akbarshoh"]),
    # ---- 26–40: 3,4 ball ----
    ("O‘zaro muvofiqlik saqlangan javobni toping.\n"
     "I. Qadimgi Rim; II. Qadimgi Yunoniston; III. Mesopotamiya; IV. Qadimgi Misr.\n"
     "a) palestra; b) liktor; c) zikkurat; d) sarkofag.\n"
     "1) faxriy qorovul; 2) toshdan yasalgan tobut; 3) ko‘p zinali ibodatxona; 4) xususiy gimnastika maktabi.",
     ["I-b-1; II-c-3; III-d-2; IV-a-4", "I-b-1; II-a-4; III-c-3; IV-d-2",
      "I-d-1; II-b-4; III-c-3; IV-a-2", "I-c-4; II-b-2; III-d-3; IV-a-1"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Milodiy I ming yillik o‘rtalaridan Xitoyning yuqori tabaqa vakillari orasida buddaviylik dini tarqala boshlaydi.\n"
     "2. Koreyada buddizmning tarqalishi IV asrning oxirlariga to‘g‘ri keladi.\n"
     "3. Hindistonda XIII asrdan so‘ng qurilgan buddaviylik ibodatxonalari borish mushkul bo‘lgan joylarda bunyod etilgan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri",
      "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri"]),
    ("«Davlat – hukmdor – ma’lumot» XATO moslashtirilgan qatorlarni toping.\n"
     "1. Chex davlati – Pshemisl II – davlat hududi Adriatika dengizining janubigacha yetib bordi;\n"
     "2. Usmoniy turklar davlati – Sulton Murod I – uning qo‘shinlari vizantiyaliklarni Adrianopol ostonalarida tor-mor etdi;\n"
     "3. Jaloyiriylar davlati – Ahmad – qo‘shni mamlakatlar tahdidlariga butunlay chek qo‘yildi;\n"
     "4. Polsha davlati – Vladislav I – Polshada qirollik eng qudratli hokimiyatga aylandi;\n"
     "5. Dehli sultonligi – Alouddin Xiljiy – Dekan, Gujarot va Rajastonni egalladi;\n"
     "6. Oltin O‘rda xonligi – Berkaxon – Qoraqurumdagi saroy fitnalariga aralashib, jiyani Munkeni ulug‘ xon etib saylanishiga yordam berdi.",
     ["1, 3, 5", "3, 4, 6", "1, 2, 4", "2, 5, 6"]),
    ("Shartnomalar va ularning natijasi mos berilgan javobni belgilang.\n"
     "1. Angliya va Eron o‘rtasidagi siyosiy va savdo shartnomasi (1801);\n"
     "2. Guliston shartnomasi (1813-yil oktyabr);\n"
     "3. Ingliz–eron shartnomasi (1814-yil noyabr);\n"
     "4. Turkmanchoy shartnomasi (1828).\n"
     "a) ayrim Angliya tovarlari boj solig‘idan ozod qilinib, ingliz fuqarolari Eron portlarida erkin joylashish huquqini oldi;\n"
     "b) Eron Gruziya, Dog‘iston va Ozarbayjonning katta qismiga bo‘lgan da’vosidan voz kechdi;\n"
     "c) shoh Buyuk Britaniyaga dushman bo‘lgan barcha Yevropa davlatlari bilan imzolangan kelishuv va shartnomalarni bekor qilishni o‘z zimmasiga oldi;\n"
     "d) Yerevan, Naxichevan, Ordubad Eron tarkibida qoldi;\n"
     "e) Rossiya va Eron o‘rtasidagi chegara, asosan, Araks daryosi bo‘ylab belgilandi.",
     ["1-c, 2-b, 3-a, 4-e", "1-e, 2-b, 3-c, 4-d", "1-a, 2-c, 3-d, 4-e", "1-a, 2-b, 3-c, 4-e"]),
    ("XX asr boshlarida Lotin Amerikasida faoliyat yuritgan tasviriy san’at vakillarini aniqlang.\n"
     "1. Diyego Rivera; 2. Sezar Valyexo; 3. Gabriela Mistral; 4. Xose Orosko; 5. Uolt Uitmen; 6. David Sikeyros.",
     ["2, 3, 5", "1, 3, 5", "2, 4, 6", "1, 4, 6"]),
    ("Qaysi javobda tarixiy ma’lumotga berilgan baho to‘g‘ri ko‘rsatilgan?",
     ["2020-yil boshida butun dunyoga tarqalgan «COVID-19» pandemiyasi jahondagi mavjud muammolarni yanada keskinlashtirdi – noto‘g‘ri",
      "«COVID-19» pandemiyasi davrida masofaviy ish va onlayn ta’limning keskin oshishi raqamli texnologiyalar ahamiyatini pasaytirdi – to‘g‘ri",
      "XXI asr birinchi choragida jahon iqtisodi integratsiyalashuvi tezlashib, G‘arb davlatlarining rivojlanayotgan mamlakatlar bilan yaqinlashuvi yuz berdi – to‘g‘ri",
      "1990-yillar boshida «ikki qutbli dunyo» modeli barham topishi ko‘p qutbli dunyoning tashkil topishiga sabab bo‘ldi – noto‘g‘ri"]),
    ("Hakim Termiziy asarlarini unga xos ma’lumotlar asosida moslashtiring.\n"
     "1. «Bad’u sha’ni Abu Abdulloh» («Abu Abdulloh ishining boshlanishi»);\n"
     "2. «Navodir al-usul fi ma’rifat axbor Rasul» («Rasululloh xabarlarini bilishga oid usullar»);\n"
     "3. «Xatm ul-avliyo»;\n"
     "4. «Kitob haqiqat al-odamiya» («Insoniyat haqiqati to‘g‘risida kitob»).\n"
     "a) tasavvufga oid; b) Muhammad (s.a.v.)ning hadislariga bag‘ishlangan; c) avtobiografik risola; d) valiylik haqidagi qarashlar bayon etilgan; e) Islomdagi turli mazhablar haqida.",
     ["1-a, 2-d, 3-b, 4-e", "1-c, 2-b, 3-d, 4-a", "1-e, 2-b, 3-d, 4-c", "1-c, 2-d, 3-b, 4-a"]),
    ("Quyidagilardan voqea va uning natijasi to‘g‘ri berilgan qatorlarni aniqlang.\n"
     "1. Zinda Chashmga qarshi Amir Temur Joku Barlos boshchiligida qo‘shin jo‘natdi → Zinda Chashm mag‘lub etilib, Samarqandga jo‘natildi;\n"
     "2. Mo‘g‘ullar davrida Xorazm ikki qismga bo‘linib ketdi → markazi Urganch shahri bo‘lgan Shimoliy Xorazm Oltin O‘rda tarkibiga kiritildi;\n"
     "3. Amir Temur Mo‘g‘uliston yurishida g‘alaba qozonib, Samarqandga qaytayotgan paytda unga qarshi suiqasd rejasi tuzildi → Amir Temur O‘tror yaqinidagi Qarosomon mavzeyida ov bilan mashg‘ul bo‘lgan chog‘da qo‘lga olindi;\n"
     "4. Amir Temurning Mo‘g‘ulistonga qarshi kurashi yigirma yilga yaqin davom etdi → Xizirxo‘jani taxtdan ag‘darib, uning o‘g‘li Sham’i Jahonni Mo‘g‘uliston hokimi etib tayinladi.",
     ["1, 2", "3, 4", "2, 3", "1, 4"]),
    ("Davlatlarni ularning ijtimoiy hayotiga oid ma’lumotlar asosida moslashtiring.\n"
     "1. Buxoro xonligi; 2. Buxoro amirligi; 3. Xiva xonligi; 4. Qo‘qon xonligi.\n"
     "a) Balxda meva va sabzavotlarning navini yaxshilash maqsadida bu davlatda yetishtirilgan qovunlarning ko‘ktarnay navidan foydalanilgan;\n"
     "b) Zarafshon vohasida egallanmagan ko‘plab yerlar tekinga tarqatib berilgan;\n"
     "c) Puli Karmina, Puli Mehtar, Puli Jondor kabi inshootlar qurilgan;\n"
     "d) So‘x, Isfara, Asht kabi hududlarda ipakchilikni yanada rivojlantirish maqsadida tut daraxtlari soni nihoyatda ko‘paytirilgan.",
     ["1-b, 2-d, 3-a, 4-c", "1-c, 2-b, 3-a, 4-d", "1-a, 2-c, 3-b, 4-d", "1-c, 2-b, 3-d, 4-a"]),
    ("Ikkinchi jahon urushi qatnashchilari va ularga oid ma’lumotlar to‘g‘ri berilgan javobni toping.\n"
     "1. Avazmat Niyozmatov; 2. Qo‘chqor Turdiyev; 3. Sobir Rahimov; 4. Ahmadjon Mamajonov; 5. Tojiali Boboyev.\n"
     "a) Berlindagi Silez vokzaliga birinchi bo‘lib kirishga va bayroq o‘rnatishga muvaffaq bo‘ldi;\n"
     "b) Brest qal’asi mudofaasida halok bo‘ldi;\n"
     "c) Kavkaz uchun janglarda u komandirligidagi 395-o‘qchi diviziya o‘zini ko‘rsatdi;\n"
     "d) O‘zbeklardan birinchi bo‘lib Sovet Ittifoqi Qahramoni unvonini oldi;\n"
     "e) Qahramon maqomidagi «Vatanparvar» guvohnomasiga sazovor bo‘ldi.",
     ["1-b, 2-d, 3-c, 4-e, 5-a", "1-b, 2-c, 3-a, 4-d, 5-e", "1-a, 2-d, 3-c, 4-b, 5-e", "1-d, 2-c, 3-b, 4-e, 5-a"]),
    ("Matn ma’lumotlariga xos tushirib qoldirilgan so‘zlarni toping.\n"
     "«1991-yil 18-noyabrda O‘zbekiston Oliy Kengashi …1… qonunni qabul qildi. Dastlabki bosqichda xususiylashtirish jarayoni ko‘proq aholiga yaqin sohalarni qamrab oldi. Jarayonni to‘g‘ri tashkil qilish uchun …2… Davlat mulkini boshqarish va xususiylashtirish davlat qo‘mitasi tuzildi».",
     ["1 – «Mulkni davlat tasarrufidan chiqarish va xususiylashtirish to‘g‘risida»gi; 2 – 1992-yil fevralda",
      "1 – «O‘zbekiston Respublikasi davlat bayrog‘i to‘g‘risida»gi; 2 – 1994-yil yanvar oyi oxirida",
      "1 – «Erkin iqtisodiy zonalar to‘g‘risida»gi; 2 – 1995-yil martda",
      "1 – «Mulkni davlat tasarrufidan chiqarish va xususiylashtirish to‘g‘risida»gi; 2 – 1995-yil yanvarda"]),
    ("Qutayba ibn Muslim tomonidan egallangan hududlar bosib olinishiga ko‘ra ketma-ket berilgan javobni toping.",
     ["Xorazm, Samarqand, Choch, Chag‘oniyon", "Samarqand, Choch, Poykand, Buxoro",
      "Poykand, Buxoro, Chag‘oniyon, Choch", "Chag‘oniyon, Poykand, Xorazm, Samarqand"]),
    ("Xronologik tartibda berilgan voqealar qatorini toping.\n"
     "1. Kuvaytni ozod qilish bo‘yicha «Sahrodagi bo‘ron» operatsiyasi boshlandi.\n"
     "2. Chilida davlat to‘ntarishi amalga oshirilib, hokimiyatga general Avgusto Pinochet keldi.\n"
     "3. Londonda Transiordaniyaning mustaqilligi e’lon qilindi.\n"
     "4. Iroqda Abdul Karim Qosim va Abdul Salim Aref boshchiligida davlat to‘ntarishi uyushtirildi.\n"
     "5. Afg‘onistonda Savr inqilobi sodir bo‘ldi.\n"
     "6. Turkiyada general Kenan Evren navbatdagi harbiy to‘ntarish o‘tkazdi.\n"
     "7. Hindiston va Pokiston o‘rtasidagi muzokaralardan so‘ng «Toshkent deklaratsiyasi» imzolandi.\n"
     "8. Koreya urushi davrida Xitoy KXDRga yordam bera boshladi.\n"
     "9. Ispaniya NATOga a’zo bo‘ldi.\n"
     "10. Portugaliyada «Chinnigullar inqilobi» sodir bo‘ldi.",
     ["3, 4, 7, 10", "5, 6, 2, 1", "1, 6, 9, 7", "8, 10, 1, 9"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) o‘z hukmronligi davrida ma’muriy va pul islohotlarini amalga oshirgan;\n"
     "b) taxtga o‘tirishidan oldin G‘azna noibi edi;\n"
     "c) Chig‘atoy ulusi hukmdori hisoblangan;\n"
     "d) Toshkent vohasidagi Ohangaronda islom diniga o‘tganligini e’lon qiladi;\n"
     "e) davlatni 10 minglik harbiy birlik yig‘iladigan maxsus hududlarga ajratdi;\n"
     "f) islom dinini qabul qilib, o‘ziga Alouddin ismini oladi.",
     ["I-b,e; II-c,d; III-a", "I-a,e; II-b,f; III-c", "I-b,f; II-d,e; III-a", "I-f,e; II-b,d; III-c"],
     'img/q/ol11v1-39.svg'),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["davlat mustaqilligi davrida oltin va simob qazib olish keskin oshirildi",
      "fuqarolar urushi davrida 150 ming kishi halok bo‘ldi",
      "1998-yilda YIM hajmi 1991-yilga nisbatan ikki barobar kamayib ketdi",
      "Sadir Japarov prezidentligi davrida Qumtor oltin koni to‘liq xususiylashtirildi"],
     'img/q/ol11v1-40.png'),
])
assert TESTS[-1]['pm'] == 100, TESTS[-1]['pm']


# ===== Mashq variantlari (olimp_m9/m10/m11.py) – viloyat bosqichi qolipida =====
# Savolda to‘g‘ri javob birinchi yoziladi; variantlar barqaror (seed) aralashtirilib, kalit avtomatik tuziladi.
import random
import subprocess

_HERE = os.path.dirname(os.path.abspath(__file__))
_VENN = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250">\n<rect width="540" height="250" fill="#fff"/>\n'
         '<text x="170" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="{fs}" fill="#111">{a}</text>\n'
         '<text x="370" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="{fs}" fill="#111">{b}</text>\n'
         '<clipPath id="c"><ellipse cx="200" cy="148" rx="150" ry="85"/></clipPath>\n'
         '<ellipse cx="340" cy="148" rx="150" ry="85" fill="#d9d9d9" clip-path="url(#c)"/>\n'
         '<g fill="none" stroke="#111" stroke-width="4"><ellipse cx="200" cy="148" rx="150" ry="85"/><ellipse cx="340" cy="148" rx="150" ry="85"/></g>\n'
         '<g font-family="Georgia,serif" font-size="34" text-anchor="middle" fill="#111"><text x="125" y="160">I</text><text x="270" y="160">III</text><text x="415" y="160">II</text></g>\n</svg>\n')
_REG = {'europe': [-11, 32.5, 42, 61], 'mideast': [-10, 8, 81, 48], 'eastasia': [95, 8, 145, 46], 'casia': [55, 36, 75, 46.5]}


def _img(id, n, spec):
    if spec[0] == 'venn':
        path = f'img/q/{id}-{n}.svg'
        fs = 19 if max(len(spec[1]), len(spec[2])) <= 16 else 16
        open(path, 'w', encoding='utf-8').write(_VENN.format(a=spec[1], b=spec[2], fs=fs))
        return path
    _, reg, lon, lat = spec
    path = f'img/q/{id}-{n}.svg'
    fn = f'{_HERE}/mapgen/spec.json'
    json.dump({'out': os.path.abspath(path), 'bbox': _REG[reg], 'marks': [{'n': '*', 'lon': lon, 'lat': lat}]}, open(fn, 'w'))
    subprocess.run(['node', f'{_HERE}/mapgen/map.mjs', fn], check=True)
    subprocess.run(['python3', f'{_HERE}/svgmin.py', path], check=True, stdout=subprocess.DEVNULL)
    return path


def testc(id, g, title, qs, ball={(1, 10): 1.3, (11, 25): 2.4, (26, 40): 3.4}):
    key, out = [], []
    for n, x in enumerate(qs, 1):
        a = list(x[1])
        idx = [0, 1, 2, 3]
        random.Random(f'{id}-{n}').shuffle(idx)
        key.append(f'{n}' + 'ABCD'[idx.index(0)])
        y = (x[0], [a[i] for i in idx])
        if len(x) > 2:
            y += (_img(id, n, x[2]),)
        out.append(y)
    test(id, g, title, ball, ' '.join(key), out)
    assert TESTS[-1]['pm'] == 100, (id, TESTS[-1]['pm'])


if __name__ == '__main__':
    import sys
    sys.path.insert(0, _HERE)
    import olimp_m9, olimp_m10, olimp_m11
    for _v in olimp_m9.V + olimp_m10.V + olimp_m11.V:
        testc(*_v)


def main():
    p = 'questions.json'
    d = json.load(open(p, encoding='utf-8'))
    # «ol-<sinf>» – bo‘sh joy (tez kunda); shu sinfga test qo‘shilsa, bo‘sh joy olib tashlanadi
    old = d['sections'].get('olimpiada', {}).get('topics', [])
    ph = {f"ol-{g}": {'id': f"ol-{g}", 'title': f"{g}-sinf testlari", 'questions': []} for g in (9, 10, 11)}
    for t in old:
        if t['id'] in ph:
            ph[t['id']] = t
    gs = {t['g'] for t in TESTS}
    top = []
    for g in (9, 10, 11):
        top += [t for t in TESTS if t['g'] == g]
        ids = {t['id'] for t in TESTS}  # bankdan tuzilgan variantlar (bank_var2.py) saqlanadi
        top += [t for t in old if t.get('g') == g and t['id'] not in ids and t['questions']]
        if g not in gs:
            top.append(ph[f"ol-{g}"])
    d['sections'].pop('olimp', None)
    d['sections']['olimpiada'] = {'topics': top}
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')
    for t in TESTS:
        print(t['id'], len(t['questions']), 'savol ·', t['pm'], 'ball')


if __name__ == '__main__':
    main()
