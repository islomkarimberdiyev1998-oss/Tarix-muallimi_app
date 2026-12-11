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
