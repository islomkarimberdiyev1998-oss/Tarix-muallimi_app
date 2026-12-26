"""Attestatsiya namunasidagi 2 ta yangi variant (har biri 50 savol):
1–35 – Jahon va O‘zbekiston tarixi (6–11-sinflar), 36–50 – kasb standarti va pedagogik mahorat.
Qolip: sabab–oqibat, moslashtirish, xronologiya, Eyler–Venn, xarita, manba, statistik diagramma,
«nuqtalar o‘rniga», «to‘g‘ri/noto‘g‘ri» va A/B/C (umumiy) taqqoslash topshiriqlari.

Har savol: (cat, matn, [TO‘G‘RI, xato, xato, xato], rasm?) – variantlar barqaror aralashtiriladi.
Rasm: ('venn', I, II) | ('map', bbox, [(raqam, lon, lat), ...]) | ('bar', sarlavha, [(yorliq, qiymat), ...]).
Ishlatish: python3 jimi/att_y.py  → questions.json, sections.attestatsiya (att-y1, att-y2, att-y3…att-y6 ← att_y3.py…att_y6.py).
"""
import json
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
T, PM, KS = 'Tarix', 'Pedagogik mahorat', 'Kasb standarti'

V1 = [
    # 1
    (T, "Tarixiy manbalarda keltirilishicha, 1219-yilda mo‘g‘ullar bostirib kelganida Muhammad Xorazmshoh "
        "katta qo‘shinini Movarounnahr shaharlari bo‘ylab bo‘lib tashlab, mudofaaga o‘tgan. Bu qarorning "
        "oqibati haqida chiqarilgan qaysi xulosa eng asosli?",
     ["Mo‘g‘ullar shaharlarni birma-bir qamal qilib, qismlarga bo‘lingan qo‘shinni alohida-alohida yengish imkoniga ega bo‘ldi",
      "Shaharlarning mustahkam mudofaasi tufayli Chingizxon Movarounnahrni bosib olishdan voz kechib, sulh tuzdi",
      "Qo‘shinning taqsimlanishi Xorazmshohlar davlatining mo‘g‘ul bosqinidan keyin ham bir asr saqlanishini ta’minladi",
      "Mo‘g‘ullar shaharlarni qamal qila olmay, Xorazmni chetlab o‘tib, to‘g‘ridan to‘g‘ri Hindistonga yurdi"]),
    # 2
    (T, "Hukmdorlarni ular amalga oshirgan ishlar bilan moslashtiring.\n"
        "1) Muhammad Shayboniyxon\n2) Mirzo Ulug‘bek\n3) Abdullaxon II\n"
        "a) 1370-yilda Balx qurultoyida oliy hukmdor deb e’lon qilindi;\n"
        "b) 1583-yilda otasi vafotidan so‘ng rasman xon deb e’lon qilindi;\n"
        "c) 1507-yilda pul islohoti o‘tkazdi;\n"
        "d) 1428-yilda pul islohoti o‘tkazib, yengil vaznli mis chaqalarni muomaladan chiqardi.",
     ["1-c, 2-d, 3-b", "1-c, 2-a, 3-b", "1-d, 2-c, 3-b", "1-c, 2-d, 3-a"]),
    # 3
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Xiva xonligi bilan Gandimiyon shartnomasining tuzilishi\n"
        "2) Toshkentning general M. Chernyayev qo‘shinlari tomonidan egallanishi\n"
        "3) Andijon qo‘zg‘oloni\n"
        "4) Turkiston general-gubernatorligining tashkil etilishi\n"
        "5) Qo‘qon xonligining tugatilishi\n"
        "6) Samarqandning rus qo‘shinlari tomonidan egallanishi",
     ["2, 4, 6, 1, 5, 3", "2, 6, 4, 1, 5, 3", "4, 2, 6, 5, 1, 3", "2, 4, 6, 5, 1, 3"]),
    # 4
    (T, "Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.\n"
        "a) poytaxti Buxoro bo‘lgan;\n"
        "b) islomni davlat dini sifatida qabul qilgan ilk turkiy sulola;\n"
        "c) XI asr o‘rtalarida Sharqiy va G‘arbiy xoqonliklarga bo‘lingan;\n"
        "d) Movarounnahrda hukmronlik qilgan;\n"
        "e) Amudaryodan janubdagi Xurosonni ham boshqargan.",
     ["I-a, e; II-b, c; III-d", "I-a, b; II-c, e; III-d", "I-a, e; II-c; III-b, d", "I-e; II-b, c; III-a, d"],
     ('venn', 'Somoniylar', 'Qoraxoniylar')),
    # 5
    (T, "Dengizchilarni ularning kashfiyotlari bilan moslashtiring.\n"
        "1) Bartolomeu Dias\n2) Vasko da Gama\n3) Fernan Magellan\n4) Xristofor Kolumb\n"
        "a) 1500-yilda Braziliya qirg‘oqlariga yetib keldi;\n"
        "b) 1492-yilda Bagama orollariga yetib keldi;\n"
        "c) 1487–1488-yillarda Afrikaning janubiy uchiga yetib, Yaxshi Umid burnini aylanib o‘tdi;\n"
        "d) 1519-yilda boshlangan ekspeditsiyasi Yerning shar shaklida ekanini amalda isbotladi;\n"
        "e) 1498-yilda Hindistonning Kalkutta shahriga yetib keldi.",
     ["1-c, 2-e, 3-d, 4-b", "1-c, 2-e, 3-b, 4-d", "1-e, 2-c, 3-d, 4-b", "1-c, 2-a, 3-d, 4-b"]),
    # 6
    (T, "Amir Temur faoliyatiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 1370-yilda Balx qurultoyida oliy hukmdor deb e’lon qilingan;\n"
        "2) 1395-yilda Terek daryosi bo‘yida To‘xtamish qo‘shinini tor-mor etgan;\n"
        "3) 1402-yilgi Anqara jangida usmonli sulton Murod I ni asir olgan;\n"
        "4) Hindistonga yurishida 1398-yilda Dehlini egallagan;\n"
        "5) Xitoyga yurish chog‘ida 1405-yilda O‘trorda vafot etgan;\n"
        "6) davlat poytaxtini Samarqanddan Shahrisabzga ko‘chirgan.",
     ["1, 2, 4, 5", "1, 3, 4, 5", "2, 4, 6", "1, 2, 5, 6"]),
    # 7
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1917-yil noyabrda Qo‘qon shahrida bo‘lib o‘tgan IV Favqulodda o‘lkalik musulmonlar qurultoyida … A … "
        "muxtoriyati e’lon qilindi. Muxtoriyat hukumatiga dastlab … B … boshchilik qildi, keyinroq bu lavozimni "
        "… C … egalladi. 1918-yil fevralda muxtoriyat … D … qo‘shinlari tomonidan tugatildi.\n"
        "1) Mustafo Cho‘qayev\n2) Buxoro\n3) sovet\n4) Turkiston\n5) Muhammadjon Tinishboyev\n6) Ubaydullaxo‘ja Asadullaxo‘jayev",
     ["A-4, B-5, C-1, D-3", "A-4, B-1, C-5, D-3", "A-2, B-5, C-1, D-3", "A-4, B-5, C-6, D-3"]),
    # 8
    (T, "Diagrammaga tayanib, to‘g‘ri xulosalarni aniqlang.\n"
        "1) 1959–1989-yillarda respublika aholisi ikki barobardan ko‘proq oshgan;\n"
        "2) aholi soni eng ko‘p o‘sgan davr – 1979–1989-yillar;\n"
        "3) 1970-yilda aholi soni 1959-yildagiga nisbatan 50 % dan ko‘proq oshgan;\n"
        "4) 1979-yilga kelib aholi soni 15 million kishidan oshgan.",
     ["1, 2, 4", "1, 3, 4", "2, 3", "1, 2, 3, 4"],
     ('bar', 'O‘zbekiston SSR aholisi (aholi ro‘yxatlari bo‘yicha, mln kishi)',
      [('1959', 8.1), ('1970', 11.8), ('1979', 15.4), ('1989', 19.8)])),
    # 9
    (T, "Xaritada raqamlar bilan belgilangan shaharlarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) 1 raqami bilan belgilangan shahar\n2) 2 raqami bilan belgilangan shahar\n3) 3 raqami bilan belgilangan shahar\n"
        "a) 1873-yilgi Gandimiyon shartnomasidan so‘ng Rossiya protektoratiga aylangan xonlik poytaxti;\n"
        "b) Qo‘qon xonligining poytaxti;\n"
        "c) Ismoil Somoniy davrida davlat poytaxti bo‘lgan;\n"
        "d) Amir Temur davlatining poytaxti bo‘lgan.",
     ["1-d, 2-c, 3-a", "1-c, 2-d, 3-a", "1-d, 2-c, 3-b", "1-a, 2-c, 3-d"],
     ('map', [54, 36, 74, 45.5], [('1', 66.96, 39.65), ('2', 64.42, 39.77), ('3', 60.36, 41.38)])),
    # 10
    (T, "Tarixiy manbalarda keltirilishicha, 1867-yilda tuzilgan Turkiston general-gubernatorligida general-gubernatorga "
        "o‘lkadagi harbiy va fuqarolik hokimiyati to‘liq berilgan; u qo‘shni xonliklar bilan diplomatik munosabatlar "
        "olib borish, urush e’lon qilish va sulh tuzish huquqiga ham ega bo‘lgan. Bu ma’lumotdan kelib chiqadigan eng "
        "asosli xulosa qaysi?",
     ["General-gubernator o‘lkada keng vakolatli, harbiy-ma’muriy boshqaruvga asoslangan mustamlaka hokimiyatini o‘zida mujassamlashtirgan",
      "Mahalliy aholi general-gubernatorni saylash orqali o‘lka boshqaruvida bevosita ishtirok etgan",
      "General-gubernator faqat fuqarolik ishlarini boshqargan, harbiy masalalar mahalliy hokimlarga topshirilgan",
      "Xonliklar bilan munosabatlar general-gubernator ishtirokisiz, faqat xonlarning o‘zaro kelishuvi asosida olib borilgan"]),
    # 11
    (T, "Tarixiy voqealarni tahlil qilib, natijasi «to‘g‘ri» yoki «noto‘g‘ri» ekanligini aniqlang.\n"
        "1) 1789-yil 14-iyulda Bastiliya qamoqxonasi egallandi → Fransiyada inqilob boshlandi;\n"
        "2) 1815-yilda Vaterloo jangida Napoleon mag‘lub bo‘ldi → Napoleon Elba oroliga surgun qilindi;\n"
        "3) 1861-yilda Rossiyada krepostnoylik huquqi bekor qilindi → dehqonlar shaxsan ozod deb e’lon qilindi;\n"
        "4) 1868-yilda Yaponiyada Meydzi inqilobi yuz berdi → syogunat tugatilib, imperator hokimiyati tiklandi.",
     ["1-to‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri, 4-to‘g‘ri", "1-to‘g‘ri, 2-to‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri",
      "1-to‘g‘ri, 2-noto‘g‘ri, 3-noto‘g‘ri, 4-to‘g‘ri", "1-noto‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri, 4-to‘g‘ri"]),
    # 12
    (T, "To‘g‘ri moslashtirilgan javobni aniqlang. (A – Xiva xonligi; B – Qo‘qon xonligi; C – har ikkala xonlik uchun umumiy)\n"
        "1) 1876-yilda tugatilib, hududi Farg‘ona viloyatiga aylantirilgan;\n"
        "2) XIX asrda Rossiya imperiyasi bosqiniga duchor bo‘lgan;\n"
        "3) 1873-yilda Rossiya protektoratiga aylangan;\n"
        "4) Xudoyorxon bir necha marta taxtga chiqqan;\n"
        "5) Muhammad Rahimxon II (Feruz) hukmronlik qilgan;\n"
        "6) o‘zbek sulolalari (qo‘ng‘irotlar, minglar) tomonidan boshqarilgan.",
     ["A-3, 5; B-1, 4; C-2, 6", "A-1, 5; B-3, 4; C-2, 6", "A-3, 4; B-1, 5; C-2, 6", "A-3, 5; B-1, 2; C-4, 6"]),
    # 13
    (T, "Mamlakatlarni ularda qabul qilingan tarixiy hujjatlar bilan moslashtiring.\n"
        "1) AQSh\n2) Fransiya\n3) Angliya\n"
        "a) 1689-yilda «Huquqlar to‘g‘risidagi bill» qabul qilindi;\n"
        "b) 1848-yilda «Kommunistik partiya manifesti» e’lon qilindi;\n"
        "c) 1776-yil 4-iyulda Mustaqillik deklaratsiyasi qabul qilindi;\n"
        "d) 1789-yil avgustda «Inson va fuqaro huquqlari deklaratsiyasi» qabul qilindi.",
     ["1-c, 2-d, 3-a", "1-d, 2-c, 3-a", "1-c, 2-d, 3-b", "1-a, 2-d, 3-c"]),
    # 14
    (T, "Tarixiy manbalarda keltirilishicha, jadidlarning «usuli savtiya» maktablarida bolalar harflarni tovush asosida "
        "o‘rganib, bir-ikki yilda savodini chiqargan; dars dasturiga diniy bilimlar bilan birga hisob, geografiya, tarix "
        "kabi dunyoviy fanlar ham kiritilgan. Jadidlar bu maktablar orqali qanday maqsadga intilgani haqidagi xulosa eng asosli?",
     ["Millatni ilm-ma’rifat orqali taraqqiy ettirib, zamonaviy bilimli avlodni tarbiyalashga",
      "Diniy ta’limni butunlay bekor qilib, maktablarni faqat rus tilidagi ta’limga o‘tkazishga",
      "Eski maktablarni saqlab qolib, yangi fanlarni faqat madrasalarda o‘qitishga",
      "Savodxonlikni faqat boy oilalar farzandlari uchun cheklab qo‘yishga"]),
    # 15
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Germaniyada A. Gitlerning hokimiyatga kelishi\n"
        "2) Versal tinchlik shartnomasining imzolanishi\n"
        "3) Birlashgan Millatlar Tashkilotining tuzilishi\n"
        "4) Birinchi jahon urushining boshlanishi\n"
        "5) «Buyuk depressiya»ning boshlanishi\n"
        "6) Ikkinchi jahon urushining boshlanishi",
     ["4, 2, 5, 1, 6, 3", "4, 5, 2, 1, 6, 3", "4, 2, 1, 5, 6, 3", "2, 4, 5, 1, 6, 3"]),
    # 16
    (T, "Ikkinchi jahon urushiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Sobir Rahimov general unvoniga sazovor bo‘lgan birinchi o‘zbek;\n"
        "2) toshkentlik Shoahmad Shomahmudov oilasi urush yillarida 14 nafar yetim bolani asrab olgan;\n"
        "3) Germaniya 1945-yil 2-sentabrda taslim bo‘lganini e’lon qilgan;\n"
        "4) urush 1939-yil 1-sentabrda Germaniyaning Polshaga hujumi bilan boshlangan;\n"
        "5) Germaniya SSSRga 1941-yil 22-iyunda hujum qilgan;\n"
        "6) Stalingrad jangi 1941-yil dekabrda nemislarning g‘alabasi bilan yakunlangan.",
     ["1, 2, 4, 5", "1, 3, 4, 5", "2, 3, 5, 6", "1, 2, 4, 6"]),
    # 17
    (T, "Hukmdorlarni ular bilan bog‘liq voqealar bilan moslashtiring.\n"
        "1) Kir II\n2) Doro I\n3) Aleksandr Makedonskiy\n"
        "a) mil. avv. 480-yilda Salamin yaqinidagi dengiz jangida mag‘lub bo‘ldi;\n"
        "b) mil. avv. 329-yilda Sug‘diyonaga bostirib kirdi;\n"
        "c) mil. avv. 530-yilda massagetlar malikasi To‘maris bilan jangda halok bo‘ldi;\n"
        "d) davlatni satrapliklarga bo‘lib, «Shoh yo‘li»ni qurdirdi.",
     ["1-c, 2-d, 3-b", "1-d, 2-c, 3-b", "1-c, 2-a, 3-b", "1-c, 2-d, 3-a"]),
    # 18
    (T, "Sxemada O‘zbekiston mustaqilligining qo‘lga kiritilishi jarayoni tasvirlangan. X va Y o‘rniga mos keladigan "
        "voqealar juftini aniqlang.\n"
        "1991-yil 19–21-avgust: Moskvada GKChP davlat to‘ntarishiga urindi → X → 1991-yil 31-avgust: O‘zbekiston "
        "davlat mustaqilligi e’lon qilindi → Y → 1992-yil 8-dekabr: Konstitutsiya qabul qilindi",
     ["X – respublika rahbariyati GKChP hujjatlari O‘zbekistonda amal qilmasligini e’lon qildi; "
      "Y – 1991-yil 29-dekabrdagi referendumda mustaqillik ma’qullandi va birinchi prezident saylandi",
      "X – O‘zbekiston BMTga a’zo bo‘ldi; Y – milliy valyuta – so‘m muomalaga kiritildi",
      "X – 1991-yil 29-dekabrdagi referendumda mustaqillik ma’qullandi; Y – GKChP hujjatlari O‘zbekistonda amal qilmasligi e’lon qilindi",
      "X – Mustaqillik Deklaratsiyasi qabul qilindi; Y – Oliy Majlis ikki palatali parlamentga aylandi"]),
    # 19
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1453-yilda usmonli turklar sulton … A … boshchiligida … B … ni egalladi va uni … C … deb nomladi. "
        "Shu bilan … D … imperiyasi barham topdi.\n"
        "1) Vizantiya\n2) Istanbul\n3) Boyazid I\n4) Konstantinopol\n5) Mehmed II\n6) Muqaddas Rim",
     ["A-5, B-4, C-2, D-1", "A-3, B-4, C-2, D-1", "A-5, B-2, C-4, D-1", "A-5, B-4, C-2, D-6"]),
    # 20
    (T, "Tarixiy manbalarda keltirilishicha, Meydzi islohotlari davrida Yaponiya G‘arb texnologiyalari va "
        "mutaxassislarini faol jalb qilgan, umumiy majburiy harbiy xizmat va boshlang‘ich ta’lim joriy etilgan. "
        "Bu islohotlarning XX asr boshidagi natijasi haqida qaysi xulosa asosli?",
     ["Yaponiya kuchli sanoat va armiyaga ega davlatga aylanib, 1904–1905-yillarda Rossiyani urushda yengdi",
      "Yaponiya Yevropa davlatlaridan birining mustamlakasiga aylandi",
      "Feodal tarqoqlik kuchayib, mamlakatda syogunat qayta tiklandi",
      "Yaponiya Xitoyga vassal bo‘lib, tashqi siyosatda mustaqilligini yo‘qotdi"]),
    # 21
    (T, "To‘g‘ri moslashtirilgan javobni aniqlang. (A – Mirzo Ulug‘bek; B – Alisher Navoiy; C – har ikkalasi uchun umumiy)\n"
        "1) Hirotda Husayn Boyqaro saroyida xizmat qilgan;\n"
        "2) temuriylar davrida yashab ijod qilgan;\n"
        "3) «Ziji jadidi Ko‘ragoniy» asarini yaratgan;\n"
        "4) «Xamsa» asari muallifi;\n"
        "5) Samarqandda rasadxona qurdirgan;\n"
        "6) madrasa qurdirgan.",
     ["A-3, 5; B-1, 4; C-2, 6", "A-3, 5; B-1, 2; C-4, 6", "A-1, 3; B-4, 5; C-2, 6", "A-3, 6; B-1, 4; C-2, 5"]),
    # 22
    (T, "Mustaqillik yillariga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 1992-yil 2-martda O‘zbekiston BMTga a’zo bo‘ldi;\n"
        "2) milliy valyuta – so‘m 1994-yil 1-iyuldan muomalaga kiritildi;\n"
        "3) Oliy Majlis 1995-yildan ikki palatali parlament sifatida ish boshladi;\n"
        "4) 1993-yil 2-sentabrda lotin yozuviga asoslangan o‘zbek alifbosini joriy etish to‘g‘risida qonun qabul qilindi;\n"
        "5) 1992-yil 8-dekabrda qabul qilingan Konstitutsiya 158 moddadan iborat edi.",
     ["1, 2, 4", "1, 3, 4", "2, 3, 5", "1, 2, 4, 5"]),
    # 23
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Kushon podsholigining tashkil topishi\n"
        "2) Ahamoniylarning O‘rta Osiyoga bosqini\n"
        "3) Makedoniyalik Aleksandrning O‘rta Osiyoga yurishi\n"
        "4) Arablarning Movarounnahrni istilo qilishi\n"
        "5) Turk xoqonligining tashkil topishi\n"
        "6) Eftaliylar davlatining tashkil topishi",
     ["2, 3, 1, 6, 5, 4", "2, 3, 6, 1, 5, 4", "3, 2, 1, 6, 5, 4", "2, 3, 1, 5, 6, 4"]),
    # 24
    (T, "Olimlarni ularning asarlari bilan moslashtiring.\n"
        "1) Muhammad Xorazmiy\n2) Abu Rayhon Beruniy\n3) Abu Ali ibn Sino\n4) Abu Nasr Forobiy\n"
        "a) «Qutadg‘u bilig»;\nb) «Fozil odamlar shahri»;\nc) «Tib qonunlari»;\nd) «Al-jabr val-muqobala»;\ne) «Hindiston».",
     ["1-d, 2-e, 3-c, 4-b", "1-d, 2-c, 3-e, 4-b", "1-e, 2-d, 3-c, 4-b", "1-d, 2-e, 3-c, 4-a"]),
    # 25
    (T, "Tarixiy manbalarda keltirilishicha, 1962-yilda SSSR Kubaga raketalar joylashtirgach, AQSh orolni dengizdan "
        "qamal qildi; inqiroz SSSR raketalarni olib chiqishi va AQSh Kubaga hujum qilmaslik majburiyatini olishi bilan "
        "tugadi. Karib inqirozining oqibati haqidagi qaysi xulosa asosli?",
     ["Ikki davlat rahbarlari o‘rtasida bevosita aloqa liniyasi o‘rnatilib, yadro sinovlarini cheklash bo‘yicha muzokaralar boshlandi",
      "Kuba AQShning harbiy ittifoqchisiga aylanib, NATOga a’zo bo‘ldi",
      "SSSR va AQSh o‘rtasidagi diplomatik munosabatlar 1991-yilgacha butunlay uzildi",
      "Inqirozdan so‘ng NATO va Varshava Shartnomasi Tashkiloti tarqatib yuborildi"]),
    # 26
    (T, "Tarixiy voqealarni tahlil qilib, natijasi «to‘g‘ri» yoki «noto‘g‘ri» ekanligini aniqlang.\n"
        "1) 1868-yilda Rossiya bilan shartnoma imzolandi → Buxoro amirligi Rossiyaga vassal qaram bo‘lib qoldi;\n"
        "2) 1920-yil sentabrda Buxoro amirligi ag‘darildi → Buxoro Xalq Sovet Respublikasi tuzildi;\n"
        "3) 1920-yil boshida Xiva xonligi tugatildi → Xorazm Xalq Sovet Respublikasi tuzildi;\n"
        "4) 1924-yilda milliy-hududiy chegaralanish o‘tkazildi → O‘zbekiston SSR tuzilib, Toshkent uning poytaxti etib belgilandi.",
     ["1-to‘g‘ri, 2-to‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri", "1-to‘g‘ri, 2-to‘g‘ri, 3-noto‘g‘ri, 4-to‘g‘ri",
      "1-noto‘g‘ri, 2-to‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri", "1-to‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri"]),
    # 27
    (T, "Qadimgi Rimga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Rim respublikasida oliy mansabdorlar – ikki konsul har yili saylangan;\n"
        "2) Gay Yuliy Sezar mil. avv. 44-yilda fitnachilar tomonidan o‘ldirilgan;\n"
        "3) mil. avv. 146-yilda Karfagen qo‘shinlari Rimni vayron qilgan;\n"
        "4) G‘arbiy Rim imperiyasi 476-yilda qulagan;\n"
        "5) Oktavian Avgust Rimdagi birinchi konsul bo‘lgan.",
     ["1, 2, 4", "1, 3, 4", "2, 4, 5", "1, 2, 3, 5"]),
    # 28
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1924-yilgi milliy-hududiy chegaralanish natijasida … A … tuzildi, uning tarkibida … B … muxtor respublikasi ham "
        "bor edi. 1929-yilda u alohida ittifoqdosh respublikaga aylandi. 1930-yilda respublika poytaxti … C … dan … D … ga ko‘chirildi.\n"
        "1) Toshkent\n2) Qoraqalpog‘iston\n3) O‘zbekiston SSR\n4) Samarqand\n5) Tojikiston\n6) Buxoro",
     ["A-3, B-5, C-4, D-1", "A-3, B-2, C-4, D-1", "A-3, B-5, C-1, D-4", "A-3, B-5, C-6, D-1"]),
    # 29
    (T, "Tarixiy manbalarda keltirilishicha, 1916-yil 25-iyunda podsho Nikolay II farmoni bilan Turkistondan 19 yoshdan "
        "43 yoshgacha bo‘lgan erkaklarni front orti ishlariga safarbar qilish belgilandi. Bu farmonning eng bevosita "
        "oqibati qaysi?",
     ["O‘lkada mardikorlikka olishga qarshi xalq qo‘zg‘olonlari ko‘tarilib, ayniqsa Jizzaxda keskin tus oldi",
      "Turkiston aholisi frontga jangchi sifatida yuborilib, ko‘pchiligi harbiy unvonlar oldi",
      "Rossiya imperiyasi Turkistonga muxtoriyat berishga majbur bo‘ldi",
      "Farmon tufayli o‘lkada paxta yakkahokimligiga barham berildi"]),
    # 30
    (T, "Tarixiy shaxslarni ular bilan bog‘liq voqealar bilan moslashtiring.\n"
        "1) Karl Buyuk\n2) Vilgelm Bosqinchi\n3) Janna d’Ark\n"
        "a) 1066-yilda Angliyani bosib oldi;\n"
        "b) 1215-yilda «Buyuk erkinliklar xartiyasi»ni imzoladi;\n"
        "c) Yuz yillik urushda Orlean qamalini bartaraf etdi;\n"
        "d) 800-yilda Rimda imperator deb tojlandi.",
     ["1-d, 2-a, 3-c", "1-a, 2-d, 3-c", "1-d, 2-b, 3-c", "1-d, 2-a, 3-b"]),
    # 31
    (T, "Tarixiy manbalarda keltirilishicha, Mirzo Ulug‘bek 1449-yilda o‘g‘li Abdullatif bilan jangda yengilib, "
        "o‘ldirilgan; keyingi yillarda temuriy shahzodalar o‘rtasida taxt uchun kurashlar to‘xtamagan. XV asr oxiri – "
        "XVI asr boshida bu holat qanday oqibatga olib kelgani haqidagi xulosa eng asosli?",
     ["Zaiflashgan temuriylar davlati Dashti Qipchoqdan kelgan Muhammad Shayboniyxon qo‘shinlari tomonidan egallandi",
      "Temuriylar davlati kuchayib, Usmonli imperiyasini o‘ziga bo‘ysundirdi",
      "Taxt uchun kurashlar tufayli Movarounnahrni Safaviylar uzoq muddat boshqardi",
      "Temuriy shahzodalar yagona qurultoyda kelishib, davlatni XVII asrgacha saqlab qoldi"]),
    # 32
    (T, "Xaritada raqamlar bilan belgilangan joylarni ular bilan bog‘liq janglar bilan moslashtiring.\n"
        "1) 1 raqami bilan belgilangan joy\n2) 2 raqami bilan belgilangan joy\n3) 3 raqami bilan belgilangan joy\n"
        "a) 1709-yilda Pyotr I shved qiroli Karl XII qo‘shinini yengdi;\n"
        "b) 1066-yilda normannlar anglosakslar qo‘shinini yengdi;\n"
        "c) 1812-yilda rus va fransuz qo‘shinlari o‘rtasida yirik jang bo‘ldi;\n"
        "d) 1815-yilda Napoleon qo‘shini uzil-kesil mag‘lub bo‘ldi.",
     ["1-b, 2-d, 3-a", "1-d, 2-b, 3-a", "1-b, 2-d, 3-c", "1-b, 2-a, 3-d"],
     ('map', [-8, 43, 40, 59], [('1', 0.57, 50.86), ('2', 4.41, 50.68), ('3', 34.55, 49.59)])),
    # 33
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Kadrlar tayyorlash milliy dasturining qabul qilinishi\n"
        "2) O‘zbekiston Respublikasi Konstitutsiyasining qabul qilinishi\n"
        "3) Milliy valyuta – so‘mning muomalaga kiritilishi\n"
        "4) Harakatlar strategiyasining qabul qilinishi\n"
        "5) Oliy Majlisning ikki palatali parlament sifatida ish boshlashi\n"
        "6) O‘zbekistonning BMTga a’zo bo‘lishi",
     ["6, 2, 3, 1, 5, 4", "2, 6, 3, 1, 5, 4", "6, 2, 1, 3, 5, 4", "6, 3, 2, 1, 5, 4"]),
    # 34
    (T, "Xitoy tarixiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Buyuk Xitoy devorining yagona tizimga birlashtirilishi Sin Shixuandi davri bilan bog‘liq;\n"
        "2) Tan sulolasi qo‘shini 751-yilda Talas jangida arablardan mag‘lub bo‘lgan;\n"
        "3) Min sulolasi mo‘g‘ul Yuan sulolasini ag‘darib hokimiyatga kelgan;\n"
        "4) qog‘oz Xitoyga VIII asrda arablar orqali kirib kelgan;\n"
        "5) «Afyun urushlari» Xitoy va Yaponiya o‘rtasida bo‘lgan.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 5", "1, 3, 4, 5"]),
    # 35
    (T, "Tarixiy manbalarda keltirilishicha, 1948-yildan AQSh «Marshall rejasi» asosida G‘arbiy Yevropa davlatlariga "
        "keng iqtisodiy yordam ko‘rsatgan; SSSR va uning ta’siridagi Sharqiy Yevropa davlatlari bu yordamdan voz kechgan. "
        "Ushbu ma’lumotdan kelib chiqadigan eng asosli xulosa qaysi?",
     ["Yordam G‘arbiy Yevropa iqtisodiyotining tez tiklanishiga xizmat qilib, Yevropaning ikki qarama-qarshi lagerga bo‘linishini chuqurlashtirdi",
      "Marshall rejasi tufayli Germaniya 1949-yilda yagona davlat sifatida birlashdi",
      "SSSR yordamni qabul qilib, iqtisodiyotini bozor tamoyillariga o‘tkazdi",
      "Reja Osiyo va Afrika mamlakatlarini mustamlakachilikdan ozod qilishni asosiy maqsad qilgan"]),
    # ---------------- 36–50: kasb standarti va pedagogik mahorat ----------------
    # 36
    (KS, "Tarix o‘qituvchisi o‘tkazgan baholash tadbirlarini ularning turi bilan moslashtiring.\n"
         "1) O‘quv yili boshida o‘quvchilarning oldingi sinfda egallagan bilimlarini aniqlash uchun test o‘tkazdi\n"
         "2) Dars davomida o‘quvchilar ishiga izoh berib, har biriga keyingi qadamni ko‘rsatdi\n"
         "3) Chorak oxirida bob yuzasidan nazorat ishi o‘tkazib, ball qo‘ydi\n"
         "a) summativ baholash;\nb) o‘zaro baholash;\nc) diagnostik baholash;\nd) formativ baholash.",
     ["1-c, 2-d, 3-a", "1-d, 2-c, 3-a", "1-c, 2-b, 3-a", "1-a, 2-d, 3-c"]),
    # 37
    (KS, "«Amir Temur davlatining tashkil topishi» mavzusidagi qaysi dars maqsadi Kasb standarti talablariga to‘liq mos keladi?",
     ["Dars oxirida o‘quvchilar Amir Temur davlatining tashkil topishiga olib kelgan uchta sababni sanab, har birini misol bilan izohlay oladi",
      "O‘quvchilarni Amir Temur davlatining tashkil topishi tarixi bilan tanishtirish",
      "Amir Temur davri haqidagi bilimlarni chuqurlashtirish va kengaytirish",
      "O‘qituvchi Amir Temur davlatining tashkil topishi haqida batafsil ma’ruza o‘qiydi"]),
    # 38
    (KS, "Tarix o‘qituvchisi bergan savollardan qaysi biri ochiq savol hisoblanadi?",
     ["Nima deb o‘ylaysiz, Buyuk ipak yo‘li O‘rta Osiyo shaharlarining rivojiga qanday ta’sir ko‘rsatgan?",
      "Buyuk ipak yo‘li qaysi asrda shakllangan?",
      "Samarqand Buyuk ipak yo‘li ustida joylashganmi?",
      "Buyuk ipak yo‘li qaysi davlat hududidan boshlangan?"]),
    # 39
    (KS, "Maktabdagi nizoli vaziyatlarni ularni hal qilishda qo‘llangan strategiya bilan moslashtiring.\n"
         "1) O‘qituvchi ikki o‘quvchi o‘rtasidagi nizoda hakam bo‘lib, vaziyatni o‘rgandi va kim nima qilishi kerakligini aytdi\n"
         "2) O‘qituvchi va ota-ona o‘rtasidagi kelishmovchilikda maktab psixologi xolis vositachi bo‘ldi\n"
         "3) Nizolashgan ikki o‘quvchi o‘zaro gaplashib, har ikki tomonni qoniqtiradigan yechimni o‘zlari topdi\n"
         "a) muzokara;\nb) arbitraj;\nc) mediatsiya;\nd) nizodan qochish.",
     ["1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-b, 2-c, 3-d"]),
    # 40
    (KS, "Kasb standarti qo‘llanmasiga ko‘ra 8–9-sinf o‘quvchilari bilan darsda axborot-kommunikatsiya texnologiyalari "
         "(AKT) bilan uzluksiz ishlash vaqti necha daqiqadan oshmasligi kerak?",
     ["25 daqiqa", "10 daqiqa", "15 daqiqa", "35 daqiqa"]),
    # 41
    (PM, "Tarix o‘qituvchisi «Qadimgi Xorazm» mavzusida Tuproqqal’a qazishmalarida topilgan buyumlarning rasmlarini "
         "ko‘rsatib, yodgorlik o‘rnini xaritada belgiladi va o‘quvchilarga rasmlar asosida tasvir tuzdirdi. "
         "U ko‘proq qaysi didaktik tamoyilga amal qilgan?",
     ["ko‘rgazmalilik tamoyili", "mustahkamlik tamoyili", "ilmiylik tamoyili", "ta’limning tarbiyaviy xususiyati tamoyili"]),
    # 42
    (PM, "Tarix darsida qo‘llangan ish tartiblarini ular mos keladigan grafik organayzer (metod) bilan moslashtiring.\n"
         "1) «Temuriylar davri madaniyati» tushunchasi doska markaziga yozilib, unga bog‘liq tushunchalar shoxlab chizildi\n"
         "2) Somoniylar va Qoraxoniylar davlatlarining farqli va umumiy jihatlari kesishgan ikki doirada ko‘rsatildi\n"
         "3) O‘quvchilar matnni o‘qib, chetiga «V», «+», «–», «?» belgilarini qo‘yib chiqdi\n"
         "4) O‘quvchi fikrini bildirdi, unga sabab va misol keltirib, so‘ng umumlashtirdi\n"
         "a) «FSMU»;\nb) «Insert»;\nc) «Venn diagrammasi»;\nd) «Klaster»;\ne) «Bumerang».",
     ["1-d, 2-c, 3-b, 4-a", "1-c, 2-d, 3-b, 4-a", "1-d, 2-c, 3-e, 4-a", "1-d, 2-b, 3-c, 4-a"]),
    # 43
    (PM, "Topshiriqlarni ular mos keladigan Blum taksonomiyasi darajasi bilan moslashtiring.\n"
         "1) «Amir Temur tavallud topgan yil va joyni ayting»\n"
         "2) «Amir Temur va Boyazid I siyosatini taqqoslab, o‘xshash va farqli jihatlarini ajrating»\n"
         "3) «Temur tuzuklari» asosida sinf uchun «odob qoidalari» loyihasini tuzing»\n"
         "4) «Amir Temurning markazlashgan davlat barpo etish siyosatiga dalillar asosida baho bering»\n"
         "a) baholash;\nb) tahlil;\nc) yaratish (sintez);\nd) qo‘llash;\ne) bilish (eslab qolish).",
     ["1-e, 2-b, 3-c, 4-a", "1-e, 2-d, 3-c, 4-a", "1-e, 2-b, 3-a, 4-c", "1-d, 2-b, 3-c, 4-a"]),
    # 44
    (PM, "Qaysi holatda tarix o‘qituvchisi pedagogik taktga amal qilgan?",
     ["O‘quvchi xato javob berganda, uni sinf oldida kamsitmay: «Fikringning bir qismi to‘g‘ri, keling, birga aniqlik kiritamiz», – deb yo‘naltirdi",
      "Darsga tayyorlanmay kelgan o‘quvchiga: «Sendan boshqa narsa kutmagan edim», – deb kinoya qildi",
      "Bo‘sh o‘zlashtiradigan o‘quvchini a’lochi sinfdoshi bilan solishtirib, undan o‘rnak olishni talab qildi",
      "Xatoga yo‘l qo‘ygan o‘quvchiga e’tibor bermay, savolni boshqa o‘quvchiga berib, uni dars oxirigacha chetda qoldirdi"]),
    # 45
    (PM, "Sinf rahbarining harakatlarini u qo‘llagan tarbiya metodi bilan moslashtiring.\n"
         "1) Darslarni «keraksiz» deb hisoblayotgan o‘quvchi bilan dalil va isbotlarga tayangan holda suhbat o‘tkazib, uning fikrini o‘zgartirdi\n"
         "2) Har bir o‘quvchiga sinf navbatchiligini muntazam bajartirib, unda mas’uliyat odatini hosil qildi\n"
         "3) «Tarix haftaligi»da faol qatnashgan o‘quvchilarni maqtov yorlig‘i bilan taqdirladi\n"
         "4) Kitobxonlik bo‘yicha o‘quvchilarga o‘zi shaxsiy o‘rnak bo‘ldi\n"
         "a) rag‘batlantirish;\nb) ishontirish;\nc) mashq (odatlantirish);\nd) jazolash;\ne) namuna ko‘rsatish.",
     ["1-b, 2-c, 3-a, 4-e", "1-e, 2-c, 3-a, 4-b", "1-b, 2-a, 3-c, 4-e", "1-b, 2-c, 3-d, 4-e"]),
    # 46
    (KS, "O‘qituvchining kasb standartiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
         "1) standartda 2 ta umumlashtirilgan mehnat vazifasi belgilangan;\n"
         "2) standart kompetentlik yondashuvi asosida ishlab chiqilgan;\n"
         "3) standartda 68 ta mehnat harakati (faoliyat ko‘rsatkichi) bor;\n"
         "4) standartda belgilangan ijtimoiy kompetensiyalar 12 ta;\n"
         "5) o‘qituvchining kasbiy qadriyatlari 3 yo‘nalishda berilgan;\n"
         "6) o‘qituvchining yillik malaka oshirish hajmi 72 soat.",
     ["1, 2, 3, 5", "1, 2, 4, 6", "2, 3, 5, 6", "1, 3, 4, 5"]),
    # 47
    (KS, "Ta’lim muhitining tarkibiy qismlarini ularga oid misollar bilan moslashtiring.\n"
         "1) psixologik muhit\n2) predmet-fazoviy muhit\n3) psixo-didaktik muhit\n"
         "a) maktabning moliyaviy ta’minoti va byudjeti;\n"
         "b) o‘qitish metodlari, topshiriqlar mazmuni va darsning tashkil etilishi;\n"
         "c) o‘quvchilar o‘zini xavfsiz his qiladigan, o‘zaro hurmatga asoslangan munosabatlar;\n"
         "d) sinf jihozlari, partalarning joylashuvi, ko‘rgazmali qurollar.",
     ["1-c, 2-d, 3-b", "1-d, 2-c, 3-b", "1-c, 2-b, 3-d", "1-c, 2-d, 3-a"]),
    # 48
    (KS, "«Jadidchilik harakati» mavzusi bo‘yicha tuzilgan baholash mezonlaridan qaysi biri Kasb standarti talablariga mos keladi?",
     ["Jadidchilik harakatining kamida uchta yo‘nalishini nomlab, har biriga bittadan misol keltira oladi",
      "Mavzuni yaxshi tushunadi va darsda faol qatnashadi",
      "Jadidlar haqida ko‘p narsani biladi",
      "Darslikdagi mavzuni to‘liq o‘qib chiqqan"]),
    # 49
    (KS, "O‘quvchining tarix fanini o‘zlashtirishidagi qiyinchiliklar haqida ota-onaga qanday ma’lumot berish Kasb "
         "standarti tavsiyalariga mos keladi?",
     ["Individual suhbatda, o‘quvchining yutuqlari bilan birga qanday yordam berish mumkinligini ham ko‘rsatib",
      "Umumiy ota-onalar yig‘ilishida, boshqa ota-onalarga ogohlantirish sifatida",
      "Sinfning ota-onalar guruhidagi chatda, barcha ota-onalar ko‘radigan tarzda",
      "Faqat chorak oxirida kundalikka yozib qo‘yish orqali, izohsiz"]),
    # 50
    (PM, "Dars tiplarini ularning tuzilishiga xos belgilar bilan moslashtiring.\n"
         "1) yangi bilimlarni o‘zlashtirish darsi\n2) mustahkamlash darsi\n3) bilimlarni nazorat qilish darsi\n4) aralash (kombinatsiyalashgan) dars\n"
         "a) bir darsning o‘zida uy vazifasini so‘rash, yangi mavzuni bayon qilish, mustahkamlash va uyga vazifa berish bosqichlari bor;\n"
         "b) asosiy vaqt o‘tilganlarni takrorlash va mashqlar orqali ko‘nikma hosil qilishga ajratiladi;\n"
         "c) asosiy vaqt yangi mavzuni bayon qilish va uni dastlabki idrok etishga ajratiladi;\n"
         "d) asosiy vaqt bilimlarni tekshirish va baholashga ajratiladi;\n"
         "e) dars sinfdan tashqarida, tarixiy obida yoki muzeyda o‘tkaziladi.",
     ["1-c, 2-b, 3-d, 4-a", "1-c, 2-d, 3-b, 4-a", "1-a, 2-b, 3-d, 4-c", "1-c, 2-b, 3-d, 4-e"]),
]

V2 = [
    # 1
    (T, "Tarixiy manbalarda keltirilishicha, Qutayba ibn Muslim 705–715-yillarda Movarounnahrni istilo qilishda mahalliy "
        "hukmdorlar o‘rtasidagi o‘zaro nizolardan foydalangan, ba’zi hukmdorlar esa arablarga qarshi kurashda "
        "qo‘shnilariga yordam bermagan. Ushbu ma’lumotlardan chiqarilgan qaysi xulosa eng asosli?",
     ["Mahalliy hukmdorlarning tarqoqligi arablarga mulklarni birma-bir bo‘ysundirish imkonini bergan",
      "Movarounnahr hukmdorlari yagona qo‘shin tuzib, arablarni Amudaryodan o‘tkazmagan",
      "Arablar Movarounnahrni bir yil ichida jangsiz egallagan",
      "Qutayba mahalliy hukmdorlar bilan ittifoq tuzib, Xitoyni bosib olgan"]),
    # 2
    (T, "Qadimgi sivilizatsiyalarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) Qadimgi Misr\n2) Bobil podsholigi\n3) Qadimgi Hindiston\n4) Qadimgi Xitoy\n"
        "a) jamiyat varnalarga bo‘lingan;\nb) Akropol ansambli barpo etilgan;\nc) Xammurapi qonunlari yaratilgan;\n"
        "d) fir’avnlar uchun piramidalar qurilgan;\ne) Buyuk devor qurilgan.",
     ["1-d, 2-c, 3-a, 4-e", "1-c, 2-d, 3-a, 4-e", "1-d, 2-b, 3-a, 4-e", "1-d, 2-c, 3-e, 4-a"]),
    # 3
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Anqara jangi\n2) Balx qurultoyi\n3) Amir Temurning Dehlini egallashi\n"
        "4) Amir Temurning «uch yillik» yurishining boshlanishi\n5) Terek daryosi bo‘yidagi jang\n6) Amir Temurning O‘trorda vafot etishi",
     ["2, 4, 5, 3, 1, 6", "2, 5, 4, 3, 1, 6", "2, 4, 3, 5, 1, 6", "4, 2, 5, 3, 1, 6"]),
    # 4
    (T, "Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.\n"
        "a) Tuproqqal’a va Qo‘yqirilgan qal’a yodgorliklari shu hududda joylashgan;\n"
        "b) markaziy shahri Baqtra (Balx) bo‘lgan;\n"
        "c) Ahamoniylar davlati tarkibiga kirgan;\n"
        "d) Yunon-Baqtriya podsholigi shu hududda tashkil topgan;\n"
        "e) Amudaryo havzasida joylashgan.",
     ["I-a; II-b, d; III-c, e", "I-a, c; II-b, d; III-e", "I-a; II-b; III-c, d, e", "I-a, e; II-b, d; III-c"],
     ('venn', 'Qadimgi Xorazm', 'Qadimgi Baqtriya')),
    # 5
    (T, "Ma’rifatparvar mutafakkirlarni ularning g‘oyalari va asarlari bilan moslashtiring.\n"
        "1) Jon Lokk\n2) Sharl Monteskye\n3) Jan-Jak Russo\n4) Volter\n"
        "a) hokimiyatni qonun chiqaruvchi, ijro etuvchi va sud hokimiyatlariga bo‘lish g‘oyasini ilgari surgan;\n"
        "b) diniy mutaassiblikni keskin tanqid qilgan, «Kandid» asari muallifi;\n"
        "c) «Leviafan» asari muallifi;\n"
        "d) insonning tug‘ma tabiiy huquqlari – hayot, erkinlik va mulk huquqi g‘oyasini asoslagan;\n"
        "e) «Ijtimoiy shartnoma» asari muallifi.",
     ["1-d, 2-a, 3-e, 4-b", "1-a, 2-d, 3-e, 4-b", "1-d, 2-a, 3-b, 4-e", "1-c, 2-a, 3-e, 4-b"]),
    # 6
    (T, "Shayboniylar davriga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Muhammad Shayboniyxon 1500-yilda Samarqandni egallagan;\n"
        "2) Shayboniyxon 1510-yilda Marv yaqinida Bobur bilan jangda halok bo‘lgan;\n"
        "3) 1512-yilgi G‘ijduvon jangida shayboniylar Najmi Soniy qo‘shinini tor-mor etgan;\n"
        "4) shayboniylar sulolasi 1601-yilgacha hukmronlik qilgan;\n"
        "5) Shayboniyxon «Boburnoma» asarini yozgan;\n"
        "6) Shayboniyxon 1507-yilda Hirotni egallab, Xurosonda temuriylar hukmronligiga barham bergan.",
     ["1, 3, 4, 6", "1, 2, 4, 6", "1, 3, 5", "2, 3, 4, 5"]),
    # 7
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1865-yil may–iyun oylarida general … A … qo‘shinlari … B … shahrini egalladi. Shahar mudofaasiga boshchilik "
        "qilgan Qo‘qon xonligi sarkardasi … C … jangda halok bo‘ldi. 1867-yilda … D … general-gubernatorligi tashkil etildi.\n"
        "1) Alimqul amirlashkar\n2) Samarqand\n3) Turkiston\n4) M. Chernyayev\n5) K. fon Kaufman\n6) Toshkent",
     ["A-4, B-6, C-1, D-3", "A-5, B-6, C-1, D-3", "A-4, B-2, C-1, D-3", "A-4, B-6, C-3, D-1"]),
    # 8
    (T, "Diagrammaga va tarixiy bilimlaringizga tayanib, to‘g‘ri xulosalarni aniqlang.\n"
        "1) 1945–1960-yillarda BMTga a’zo davlatlar soni deyarli ikki barobar oshgan;\n"
        "2) a’zolar soni eng ko‘p ortgan davr – 1960–1980-yillar;\n"
        "3) 1980-yildan keyin BMTga 50 dan ortiq yangi davlat a’zo bo‘lgan;\n"
        "4) 1960-yillardagi o‘sish ko‘plab Afrika mamlakatlarining mustamlakachilikdan ozod bo‘lishi bilan bog‘liq.",
     ["1, 2, 4", "1, 3, 4", "2, 3", "1, 2, 3, 4"],
     ('bar', 'BMTga a’zo davlatlar soni', [('1945', 51), ('1960', 99), ('1980', 154), ('2011', 193)])),
    # 9
    (T, "Xaritada raqamlar bilan belgilangan shaharlarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) 1 raqami bilan belgilangan shahar\n2) 2 raqami bilan belgilangan shahar\n3) 3 raqami bilan belgilangan shahar\n"
        "a) Fotimiylar xalifaligining poytaxti bo‘lgan;\n"
        "b) islom dini vujudga kelgan shahar;\n"
        "c) Abbosiylar xalifaligining poytaxti bo‘lgan;\n"
        "d) Umaviylar xalifaligining poytaxti bo‘lgan.",
     ["1-c, 2-d, 3-b", "1-d, 2-c, 3-b", "1-c, 2-a, 3-b", "1-c, 2-d, 3-a"],
     ('map', [28, 16, 56, 38], [('1', 44.37, 33.31), ('2', 36.29, 33.51), ('3', 39.83, 21.42)])),
    # 10
    (T, "Abdulla Avloniyning «Turkiy guliston yoxud axloq» asaridan olingan parchani o‘qing. Muallifning asosiy fikri "
        "qaysi javobda to‘g‘ri ko‘rsatilgan?\n"
        "«Tarbiya bizlar uchun yo hayot – yo mamot, yo najot – yo halokat, yo saodat – yo falokat masalasidur».",
     ["Millatning taqdiri va kelajagi bevosita yosh avlod tarbiyasiga bog‘liq",
      "Tarbiya faqat oila ishi bo‘lib, maktab unga aralashmasligi kerak",
      "Tarbiyadan ko‘ra boylik to‘plash millat uchun muhimroq",
      "Tarbiya masalasi millat hayotida ikkinchi darajali ahamiyatga ega"]),
    # 11
    (T, "Tarixiy voqealarni tahlil qilib, natijasi «to‘g‘ri» yoki «noto‘g‘ri» ekanligini aniqlang.\n"
        "1) 1914-yil 28-iyunda Sarayevoda Avstriya-Vengriya taxt vorisi o‘ldirildi → bu voqea Birinchi jahon urushining boshlanishiga bahona bo‘ldi;\n"
        "2) 1917-yil fevralda Rossiyada inqilob yuz berdi → mamlakatda monarxiya ag‘darildi;\n"
        "3) 1919-yilda Versal tinchlik shartnomasi imzolandi → Germaniya barcha mustamlakalari va armiyasini saqlab qoldi;\n"
        "4) 1929-yilda «Buyuk depressiya» boshlandi → AQShda ishsizlik keskin kamaydi.",
     ["1-to‘g‘ri, 2-to‘g‘ri, 3-noto‘g‘ri, 4-noto‘g‘ri", "1-to‘g‘ri, 2-noto‘g‘ri, 3-noto‘g‘ri, 4-noto‘g‘ri",
      "1-to‘g‘ri, 2-to‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri", "1-noto‘g‘ri, 2-to‘g‘ri, 3-noto‘g‘ri, 4-to‘g‘ri"]),
    # 12
    (T, "To‘g‘ri moslashtirilgan javobni aniqlang. (A – Abu Rayhon Beruniy; B – Abu Ali ibn Sino; C – har ikkalasi uchun umumiy)\n"
        "1) Xorazmda Ma’mun akademiyasida faoliyat ko‘rsatgan;\n"
        "2) «Hindiston» asarini yozgan;\n"
        "3) Hamadon shahrida dafn etilgan;\n"
        "4) 1017-yildan umrining oxirigacha G‘aznada yashagan;\n"
        "5) «Tib qonunlari» asarini yozgan;\n"
        "6) bir-biri bilan ilmiy savol-javob tarzida yozishma olib borgan.",
     ["A-2, 4; B-3, 5; C-1, 6", "A-2, 3; B-4, 5; C-1, 6", "A-1, 2; B-3, 5; C-4, 6", "A-2, 4; B-1, 5; C-3, 6"]),
    # 13
    (T, "Mamlakatlarni ularning mustaqillikka erishishi bilan bog‘liq voqealar bilan moslashtiring.\n"
        "1) Hindiston\n2) Xitoy Xalq Respublikasi\n3) Indoneziya\n"
        "a) 1945-yil avgustda Sukarno mamlakat mustaqilligini e’lon qildi;\n"
        "b) 1959-yilda F. Kastro boshchiligidagi inqilob g‘alaba qozondi;\n"
        "c) 1947-yil avgustda mustaqillikka erishib, ikki davlatga bo‘lindi;\n"
        "d) 1949-yil 1-oktabrda tashkil topgani e’lon qilindi.",
     ["1-c, 2-d, 3-a", "1-d, 2-c, 3-a", "1-c, 2-d, 3-b", "1-a, 2-d, 3-c"]),
    # 14
    (T, "Tarixiy manbalarda keltirilishicha, AQSh fuqarolar urushi (1861–1865) yillarida Amerika paxtasining Rossiya "
        "to‘qimachilik sanoatiga keltirilishi keskin kamaygan; Qrim urushidagi mag‘lubiyatdan keyin Rossiya o‘z "
        "e’tiborini Sharqqa qaratgan. Ushbu ma’lumotlardan chiqarilgan qaysi xulosa eng asosli?",
     ["Rossiya imperiyasi O‘rta Osiyoni bosib olib, uni sanoati uchun paxta xomashyosi bazasi va mahsulot bozoriga aylantirishga intilgan",
      "Rossiya O‘rta Osiyo xonliklari bilan teng huquqli savdo ittifoqi tuzishga intilgan",
      "Rossiya to‘qimachilik sanoatini butunlay yopib, paxtani Yevropadan sotib olishga o‘tgan",
      "Rossiya Qrim urushidan keyin Sharq bilan barcha aloqalarni uzgan"]),
    # 15
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Gay Yuliy Sezarning o‘ldirilishi\n2) Marafon jangi\n3) Rim imperiyasining G‘arbiy va Sharqiy qismlarga bo‘linishi\n"
        "4) Rim shahriga asos solinishi\n5) G‘arbiy Rim imperiyasining qulashi\n6) Makedoniyalik Aleksandrning vafoti",
     ["4, 2, 6, 1, 3, 5", "2, 4, 6, 1, 3, 5", "4, 2, 1, 6, 3, 5", "4, 6, 2, 1, 3, 5"]),
    # 16
    (T, "Jadidchilik harakatiga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Mahmudxo‘ja Behbudiy «Padarkush» dramasini yozgan;\n"
        "2) Munavvarqori Abdurashidxonov Toshkentda usuli jadid maktablarini ochgan;\n"
        "3) Abdulla Avloniy «Turkiy guliston yoxud axloq» asari muallifi;\n"
        "4) «Oyna» jurnalini Abdulla Qodiriy nashr etgan;\n"
        "5) Ismoil Gaspirali «Tarjimon» gazetasini chiqargan;\n"
        "6) Behbudiy 1937-yilgi qatag‘onlar davrida otib tashlangan.",
     ["1, 2, 3, 5", "1, 2, 4, 6", "2, 3, 5, 6", "1, 3, 4, 5"]),
    # 17
    (T, "Hukmdorlarni ular bilan bog‘liq voqealar bilan moslashtiring.\n"
        "1) Chingizxon\n2) Xubilay\n3) Botuxon\n"
        "a) Oltin O‘rdaga asos solib, rus knyazliklarini bo‘ysundirdi;\n"
        "b) Elxoniylar davlatiga asos soldi;\n"
        "c) 1206-yilgi qurultoyda buyuk xon deb e’lon qilindi;\n"
        "d) Xitoyda Yuan sulolasiga asos soldi.",
     ["1-c, 2-d, 3-a", "1-d, 2-c, 3-a", "1-c, 2-d, 3-b", "1-c, 2-a, 3-d"]),
    # 18
    (T, "Sxemada 1917–1918-yillarda Turkistondagi voqealar tasvirlangan. X va Y o‘rniga mos keladigan voqealar juftini aniqlang.\n"
        "1917-yil fevral: Rossiyada monarxiya ag‘darildi → X → 1917-yil noyabr: Turkiston Muxtoriyati e’lon qilindi → Y → "
        "Turkistonda sovet hokimiyatiga qarshi qurolli harakatning kuchayishi",
     ["X – Turkistonda «Sho‘roi Islomiya» kabi milliy tashkilotlar tuzilib, muxtoriyat g‘oyasi kuchaydi; "
      "Y – muxtoriyat 1918-yil fevralda sovet qo‘shinlari tomonidan tugatildi",
      "X – muxtoriyat sovet qo‘shinlari tomonidan tugatildi; Y – milliy tashkilotlar tuzilib, muxtoriyat g‘oyasi kuchaydi",
      "X – O‘zbekiston SSR tuzildi; Y – Buxoro amirligi ag‘darildi",
      "X – Turkiston general-gubernatorligi tuzildi; Y – Turkiston ASSR tugatildi"]),
    # 19
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "1526-yilda Zahiriddin Muhammad Bobur … A … jangida Dehli sultoni … B … ni yengib, Hindistonda … C … davlatiga asos soldi. "
        "Bobur o‘zbek mumtoz adabiyotining nodir namunasi – … D … asarining muallifi.\n"
        "1) Ibrohim Lodiy\n2) «Xamsa»\n3) Panipat\n4) «Boburnoma»\n5) Rano Sango\n6) boburiylar",
     ["A-3, B-1, C-6, D-4", "A-3, B-5, C-6, D-4", "A-1, B-3, C-6, D-4", "A-3, B-1, C-6, D-2"]),
    # 20
    (T, "Tarixiy manbalarda keltirilishicha, XVI asrda Sulaymon Qonuniy davrida Usmonli imperiyasi qudratining cho‘qqisiga "
        "chiqqan, 1683-yilda esa usmonli qo‘shinlari Vena ostonasida qattiq mag‘lubiyatga uchragan. Bu voqeaning "
        "oqibati haqidagi qaysi xulosa eng asosli?",
     ["Usmonli imperiyasining Yevropadagi hududiy kengayishi to‘xtab, uzoq davom etgan chekinish davri boshlandi",
      "Usmonlilar Venani egallab, butun Markaziy Yevropani bo‘ysundirdi",
      "Mag‘lubiyatdan so‘ng Usmonli imperiyasi darhol tugatilib, respublika e’lon qilindi",
      "Usmonlilar Yevropadagi barcha mulklaridan voz kechib, poytaxtni Bag‘dodga ko‘chirdi"]),
    # 21
    (T, "To‘g‘ri moslashtirilgan javobni aniqlang. (A – Samarqanddagi Registon ansambli; B – Buxorodagi Poi Kalon ansambli; "
        "C – har ikkala ansambl uchun umumiy)\n"
        "1) Minorai Kalon, Masjidi Kalon va Mir Arab madrasasidan tashkil topgan;\n"
        "2) YUNESKOning Butunjahon merosi ro‘yxatiga kiritilgan shahar markazida joylashgan;\n"
        "3) Ulug‘bek, Sherdor va Tillakori madrasalaridan tashkil topgan;\n"
        "4) undagi minora 1127-yilda Arslonxon davrida qurilgan;\n"
        "5) madrasa peshtoqida sher (yo‘lbars) va quyosh tasviri tushirilgan;\n"
        "6) bir necha madrasa va masjidni o‘z ichiga olgan.",
     ["A-3, 5; B-1, 4; C-2, 6", "A-1, 5; B-3, 4; C-2, 6", "A-3, 4; B-1, 5; C-2, 6", "A-3, 5; B-1, 2; C-4, 6"]),
    # 22
    (T, "Sovet davrida O‘zbekistonda yuz bergan voqealarga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 1966-yil 26-aprelda Toshkentda kuchli zilzila yuz bergan;\n"
        "2) 1930-yilda respublika poytaxti Samarqanddan Toshkentga ko‘chirilgan;\n"
        "3) Abdulla Qodiriy, Cho‘lpon va Fitrat 1938-yilda qatag‘on qurboni bo‘lgan;\n"
        "4) «Paxta ishi» 1950-yillarda boshlangan;\n"
        "5) Orol dengizining qurishi daryolar suvining paxta dalalarini sug‘orishga haddan tashqari olinishi bilan bog‘liq;\n"
        "6) 1959-yilda Toshkent metropoliteni foydalanishga topshirilgan.",
     ["1, 2, 3, 5", "1, 2, 4, 6", "2, 3, 5, 6", "1, 3, 4, 5"]),
    # 23
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Qatvon jangi\n2) Talas jangi\n3) Chingizxonning Buxoroni egallashi\n4) Dandanakon jangi\n"
        "5) Qoraxoniylarning Buxoroni egallashi\n6) Ismoil Somoniyning safforiy Amr ibn Lays ustidan g‘alabasi",
     ["2, 6, 5, 4, 1, 3", "2, 5, 6, 4, 1, 3", "6, 2, 5, 4, 1, 3", "2, 6, 4, 5, 1, 3"]),
    # 24
    (T, "Adiblarni ularning asarlari bilan moslashtiring.\n"
        "1) Abdulla Qodiriy\n2) Cho‘lpon\n3) Abdurauf Fitrat\n4) Hamza Hakimzoda Niyoziy\n"
        "a) «Abulfayzxon»;\nb) «Sarob»;\nc) «O‘tkan kunlar»;\nd) «Boy ila xizmatchi»;\ne) «Kecha va kunduz».",
     ["1-c, 2-e, 3-a, 4-d", "1-e, 2-c, 3-a, 4-d", "1-c, 2-e, 3-d, 4-a", "1-c, 2-b, 3-a, 4-d"]),
    # 25
    (T, "Tarixiy manbalarda keltirilishicha, 1985-yildan SSSRda M. Gorbachyov «qayta qurish» va «oshkoralik» siyosatini "
        "boshlagan; biroq iqtisodiy inqiroz chuqurlashgan, ittifoqdosh respublikalarda mustaqillik uchun harakatlar "
        "kuchaygan. Ushbu jarayonlarning natijasi haqidagi qaysi xulosa asosli?",
     ["1991-yil oxirida SSSR tarqalib, uning o‘rnida mustaqil davlatlar paydo bo‘ldi",
      "Qayta qurish natijasida SSSR iqtisodiyoti dunyoda birinchi o‘ringa chiqdi",
      "Ittifoqdosh respublikalar SSSR tarkibida qolib, markaz hokimiyati kuchaydi",
      "SSSR NATO tarkibiga kirib, Varshava Shartnomasi Tashkilotini kengaytirdi"]),
    # 26
    (T, "Ikkinchi jahon urushiga oid voqealarni tahlil qilib, natijasi «to‘g‘ri» yoki «noto‘g‘ri» ekanligini aniqlang.\n"
        "1) 1941-yil 7-dekabrda Yaponiya Pyorl-Xarborga hujum qildi → AQSh urushga kirdi;\n"
        "2) 1942–1943-yillarda Stalingrad jangi bo‘ldi → nemis qo‘shinlari katta mag‘lubiyatga uchradi;\n"
        "3) 1944-yil 6-iyunda ittifoqchilar Normandiyaga desant tushirdi → Yevropada ikkinchi front ochildi;\n"
        "4) 1945-yil avgustda Xirosima va Nagasakiga atom bombasi tashlandi → Germaniya taslim bo‘ldi.",
     ["1-to‘g‘ri, 2-to‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri", "1-to‘g‘ri, 2-noto‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri",
      "1-to‘g‘ri, 2-to‘g‘ri, 3-noto‘g‘ri, 4-to‘g‘ri", "1-noto‘g‘ri, 2-to‘g‘ri, 3-to‘g‘ri, 4-noto‘g‘ri"]),
    # 27
    (T, "Qadimgi Yunonistonga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) Afinada mil. avv. V asrda Perikl davrida demokratiya gullab-yashnagan;\n"
        "2) Spartada o‘g‘il bolalar 7 yoshdan davlat tarbiyasiga olingan;\n"
        "3) Olimpiya o‘yinlari Afina shahrida o‘tkazilgan;\n"
        "4) Marafon jangida forslar mag‘lubiyatga uchragan;\n"
        "5) Peloponnes urushida Afina g‘alaba qozongan.",
     ["1, 2, 4", "1, 3, 4", "2, 4, 5", "1, 2, 3, 5"]),
    # 28
    (T, "Nuqtalar o‘rniga mos so‘zlarni qo‘yib, tarixiy matnni to‘ldiring.\n"
        "Mirzo Ulug‘bek 1409-yildan … A … hokimi bo‘lgan. U … B … da rasadxona qurdirgan va … C … asarini yaratgan. "
        "1449-yilda o‘g‘li … D … buyrug‘i bilan o‘ldirilgan.\n"
        "1) Abdullatif\n2) Hirot\n3) «Ziji jadidi Ko‘ragoniy»\n4) Movarounnahr\n5) Abdulla\n6) Samarqand",
     ["A-4, B-6, C-3, D-1", "A-4, B-2, C-3, D-1", "A-6, B-4, C-3, D-1", "A-4, B-6, C-3, D-5"]),
    # 29
    (T, "Tarixiy manbalarda keltirilishicha, 1040-yilda Marv yaqinidagi Dandanakon jangida saljuqiylar Mas’ud G‘aznaviy "
        "qo‘shinini tor-mor etgan. Ushbu g‘alabaning oqibati haqidagi qaysi xulosa eng asosli?",
     ["G‘alaba saljuqiylarga Xurosonni egallab, yirik saltanat barpo etish imkonini berdi",
      "G‘aznaviylar Movarounnahrni egallab, saljuqiylarni Kichik Osiyoga quvib chiqardi",
      "Jangdan so‘ng saljuqiylar G‘aznaviylarga tobe bo‘lib qoldi",
      "G‘alaba tufayli Somoniylar davlati qayta tiklandi"]),
    # 30
    (T, "Tarixiy shaxslarni ularning faoliyati bilan moslashtiring.\n"
        "1) Pyotr I\n2) Napoleon Bonapart\n3) Otto fon Bismark\n4) Jorj Vashington\n"
        "a) «temir va qon» siyosati bilan Germaniyani birlashtirgan;\n"
        "b) AQShning birinchi prezidenti bo‘lgan;\n"
        "c) Rossiyada islohotlar o‘tkazib, Sankt-Peterburg shahrini barpo etgan;\n"
        "d) Italiyani birlashtirish uchun kurashgan «Qizil ko‘ylaklar» rahbari;\n"
        "e) 1804-yilda Fransiya imperatori deb e’lon qilingan.",
     ["1-c, 2-e, 3-a, 4-b", "1-e, 2-c, 3-a, 4-b", "1-c, 2-e, 3-d, 4-b", "1-c, 2-a, 3-e, 4-b"]),
    # 31
    (T, "Tarixiy manbalarda keltirilishicha, Qo‘qon xonligida Xudoyorxon davrida soliqlar oshib, 1873–1876-yillarda "
        "Po‘latxon boshchiligida xalq qo‘zg‘oloni ko‘tarilgan; qo‘zg‘olon tez orada Rossiyaga qarshi kurashga ham aylangan. "
        "Ushbu voqealar haqidagi qaysi xulosa eng asosli?",
     ["Ichki ziddiyatlar va qo‘zg‘olon Rossiyaga 1876-yilda xonlikni tugatish uchun qulay vaziyat yaratdi",
      "Qo‘zg‘olon g‘alabasi tufayli Qo‘qon xonligi XX asrgacha mustaqil saqlandi",
      "Po‘latxon Rossiya bilan ittifoq tuzib, Buxoro amirligini bosib oldi",
      "Qo‘zg‘olondan so‘ng soliqlar butunlay bekor qilinib, xonlik kuchaydi"]),
    # 32
    (T, "Xaritada raqamlar bilan belgilangan shaharlarni ular bilan bog‘liq ma’lumotlar bilan moslashtiring.\n"
        "1) 1 raqami bilan belgilangan shahar\n2) 2 raqami bilan belgilangan shahar\n3) 3 raqami bilan belgilangan shahar\n"
        "a) Yaponiyaning dastlabki doimiy poytaxti Nara;\n"
        "b) Koreyadagi Choson sulolasining poytaxti;\n"
        "c) Meydzi islohotlari davrida imperator saroyi Kiotodan ko‘chirilgan shahar;\n"
        "d) 1644-yilda manchjurlar egallab, Chin sulolasining poytaxtiga aylangan shahar.",
     ["1-d, 2-c, 3-b", "1-c, 2-d, 3-b", "1-d, 2-a, 3-b", "1-d, 2-c, 3-a"],
     ('map', [108, 28, 146, 46], [('1', 116.40, 39.90), ('2', 139.69, 35.69), ('3', 126.98, 37.57)])),
    # 33
    (T, "Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
        "1) Yangi tahrirdagi Konstitutsiya bo‘yicha referendum o‘tkazilishi\n"
        "2) Toshkent metropolitenining ishga tushirilishi\n"
        "3) Shanxay hamkorlik tashkilotining tuzilishi\n"
        "4) «Taraqqiyot strategiyasi»ning qabul qilinishi\n"
        "5) Shavkat Mirziyoyevning Prezident etib saylanishi\n"
        "6) Harakatlar strategiyasining qabul qilinishi",
     ["2, 3, 5, 6, 4, 1", "3, 2, 5, 6, 4, 1", "2, 3, 6, 5, 4, 1", "2, 3, 5, 4, 6, 1"]),
    # 34
    (T, "XX asrning ikkinchi yarmidagi xalqaro munosabatlarga oid to‘g‘ri ma’lumotlarni aniqlang.\n"
        "1) 1949-yilda Shimoliy Atlantika shartnomasi tashkiloti (NATO) tuzilgan;\n"
        "2) 1955-yilda Varshava Shartnomasi Tashkiloti tuzilgan;\n"
        "3) Berlin devori 1953-yilda qurilgan;\n"
        "4) 1989-yilda Berlin devori buzib tashlangan;\n"
        "5) Germaniya 1975-yilda yagona davlat sifatida birlashgan;\n"
        "6) Maastrixt shartnomasi asosida 1993-yilda Yevropa Ittifoqi tashkil topgan.",
     ["1, 2, 4, 6", "1, 3, 4, 5", "2, 3, 5, 6", "1, 2, 5, 6"]),
    # 35
    (T, "Tarixiy manbalarda keltirilishicha, 1966-yildagi zilziladan so‘ng Toshkent ittifoq respublikalari ishtirokida "
        "qisqa muddatda qayta qurilgan: shaharda yangi turar joy massivlari va ko‘p qavatli binolar barpo etilgan. "
        "Ushbu ma’lumotdan chiqarilgan qaysi xulosa eng asosli?",
     ["Qayta qurish Toshkentning zamonaviy yirik shaharga aylanishini tezlashtirdi, ammo ko‘plab eski mahallalar o‘rnida yangi binolar paydo bo‘ldi",
      "Zilziladan so‘ng respublika poytaxti Samarqandga qaytarildi",
      "Zilzila oqibatlari tugatilmay, Toshkent aholisi boshqa shaharlarga ko‘chirildi",
      "Qayta qurish faqat Toshkentning tarixiy qismini avvalgi ko‘rinishida tiklashga qaratildi"]),
    # ---------------- 36–50: kasb standarti va pedagogik mahorat ----------------
    # 36
    (PM, "Tarix darsidagi holatlarni bilim manbasiga ko‘ra o‘qitish metodlari guruhi bilan moslashtiring.\n"
         "1) O‘qituvchi Alisher Navoiy hayoti haqida obrazli hikoya qildi\n"
         "2) Temuriylar davri me’morchiligi namunalari slaydlarda namoyish etildi\n"
         "3) O‘quvchilar kontur xaritaga Amir Temur yurishlari yo‘nalishini chizdi\n"
         "a) amaliy metodlar;\nb) og‘zaki metodlar;\nc) ko‘rgazmali metodlar;\nd) nazorat metodlari.",
     ["1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-b, 2-c, 3-d"]),
    # 37
    (KS, "Tarix o‘qituvchisi o‘quvchilarning idrok uslubi va o‘zlashtirish darajasini hisobga olib, ayrimlariga qo‘shimcha "
         "tushuntirish va namuna berdi, bilimi yuqorilariga esa murakkabroq topshiriq tayyorladi. Kasb standartining "
         "qaysi mehnat harakati amalga oshirilmoqda?",
     ["Differensial yordam berish", "Metakognitiv strategiyani o‘rgatish",
      "Jamoaviy va loyihaviy ishlarni tashkil etish", "Fanlararo integratsiya tamoyillarini inobatga olib rejalashtirish"]),
    # 38
    (KS, "Tarix o‘qituvchisining harakatlarini ular mos keladigan Kasb standarti mehnat harakati bilan moslashtiring.\n"
         "1) Suratkashlikka qiziquvchi o‘quvchiga maktab yaqinidagi tarixiy obidani suratga olib, taqdimot tayyorlashni topshirdi\n"
         "2) O‘quvchilarga Internetda shaxsiy ma’lumotlarini himoya qilish va notanish shaxslarga ma’lumot bermaslikni o‘rgatdi\n"
         "3) Bir o‘quvchining darsdagi xulqini bir necha hafta kuzatib, daftariga qayd etib bordi\n"
         "4) Dars boshida maqsad va ish tartibini e’lon qilib, turli murakkablikdagi topshiriqlar berdi\n"
         "a) qiyinchiliklarni kuzatish va qayd etish;\n"
         "b) ommaviy axborot vositalari dunyosida xavfsiz ishlashga yordam berish;\n"
         "c) erishimli vazifalarni belgilash;\n"
         "d) shaxsiy qiziqishlardan foydalanib, faol qatnashishga motivatsiya berish;\n"
         "e) fanlararo korrelyatsiya va integratsiyani rejalashtirish.",
     ["1-d, 2-b, 3-a, 4-c", "1-d, 2-a, 3-b, 4-c", "1-c, 2-b, 3-a, 4-d", "1-d, 2-b, 3-a, 4-e"]),
    # 39
    (PM, "Pedagogik texnika tarkibiga kiruvchilarni aniqlang.\n"
         "1) nutq texnikasi (nafas olish, ovoz, diksiya);\n"
         "2) mimika va pantomimika;\n"
         "3) o‘z hissiy holatini boshqara olish;\n"
         "4) maktab dars jadvalini tuzish;\n"
         "5) o‘quv rejasini tasdiqlash;\n"
         "6) o‘quvchilarga ta’sir ko‘rsatish (didaktik va tashkilotchilik) usullari.",
     ["1, 2, 3, 6", "1, 2, 4, 5", "2, 3, 5, 6", "1, 4, 5, 6"]),
    # 40
    (KS, "Kasb standarti talablariga ko‘ra qaysi ko‘rsatma aniq hisoblanadi?",
     ["«Juftlikda ishlang: matndan Qo‘qon xonligi inqirozining uchta sababini topib, jadvalga yozing. Vaqt – 7 daqiqa»",
      "«Matn ustida ishlang»",
      "«Mavzuni yaxshilab o‘rganib chiqing»",
      "«Guruhda muhokama qiling va xulosa chiqaring»"]),
    # 41
    (PM, "O‘quvchilar o‘qituvchi rahbarligida Samarqanddagi Ulug‘bek rasadxonasi qoldiqlari va muzeyini bevosita borib "
         "ko‘rdi, kuzatuv natijalarini daftarga yozdi. Bu qaysi ta’lim shakli?",
     ["ekskursiya", "seminar", "fakultativ mashg‘ulot", "konsultatsiya"]),
    # 42
    (PM, "Tarix darsida qo‘llangan ish tartiblarini ular mos keladigan interfaol metod bilan moslashtiring.\n"
         "1) O‘quvchilar «Amir Temur» so‘ziga besh qatorli she’r tuzdi: ot, ikki sifat, uch fe’l, to‘rt so‘zli jumla va sinonim\n"
         "2) Muammo «baliq boshi»ga, uning sabablari «suyaklar»ga yozib chiqildi\n"
         "3) Mustamlakachilik siyosatining oqibatlari ikki ustunga – «ijobiy» va «salbiy» qismlarga ajratib yozildi\n"
         "4) O‘quvchilar real tarixiy vaziyat bayoni asosida muammoni tahlil qilib, maqbul qarorni asosladi\n"
         "a) «Aqliy hujum»;\nb) «Sinkveyn»;\nc) «Baliq skeleti»;\nd) «Keys-stadi»;\ne) «T-jadval».",
     ["1-b, 2-c, 3-e, 4-d", "1-c, 2-b, 3-e, 4-d", "1-b, 2-c, 3-a, 4-d", "1-b, 2-e, 3-c, 4-d"]),
    # 43
    (PM, "Tajribali tarix o‘qituvchisi o‘quvchilarning yuz ifodasi va xatti-harakatidan ularning kayfiyatini va mavzuni "
         "qanchalik tushunganini darhol sezib oladi. Bu qaysi pedagogik qobiliyatning namoyon bo‘lishi?",
     ["pertseptiv qobiliyat (kuzatuvchanlik)", "tashkilotchilik qobiliyati",
      "konstruktiv qobiliyat", "ekspressiv nutq qobiliyati"]),
    # 44
    (KS, "Qaysi holat o‘quvchilarning ichki motivatsiyasini kuchaytirishga qaratilgan?",
     ["O‘quvchilarga o‘z mahallasidagi tarixiy obida haqida mini-tadqiqot o‘tkazib, natijasini sinfga taqdim etish imkoni berildi",
      "Yuqori baho olgan o‘quvchilarga sovg‘a va’da qilindi",
      "Topshiriqni bajarmaganlarning ota-onasiga xabar berilishi aytildi",
      "O‘quvchilar ballari bo‘yicha reyting jadvalida bir-biri bilan solishtirildi"]),
    # 45
    (KS, "Qaysi qayta aloqa (fikr-mulohaza) Kasb standarti talablariga mos keladi?",
     ["«Manbadan ikkita dalilni to‘g‘ri keltirding; xulosangni kuchaytirish uchun sanalarni ham qo‘shsang, javob to‘liq bo‘ladi»",
      "«Barakalla, o‘tir, to‘rt»",
      "«Yomon emas, lekin yana harakat qil»",
      "«Ali sendan yaxshiroq javob berdi»"]),
    # 46
    (KS, "Kasb standarti qo‘llanmasiga ko‘ra baholashga oid to‘g‘ri fikrlarni aniqlang.\n"
         "1) diagnostik baholash yil, bob yoki mavzu boshida o‘tkaziladi;\n"
         "2) summativ baholash uzoq sikl (bo‘lim, chorak, yil) oxirida o‘tkaziladi;\n"
         "3) formativ baholashning asosiy vazifasi – yakuniy baho qo‘yish;\n"
         "4) baholashda urg‘u ishning ijobiy tomonlariga beriladi;\n"
         "5) o‘quvchining natijasi sinfdoshlari natijalari bilan solishtirib baholanadi.",
     ["1, 2, 4", "1, 3, 4", "2, 3, 5", "1, 2, 4, 5"]),
    # 47
    (KS, "Kasb standarti tavsiyalariga ko‘ra sinf qoidalari qanday ishlab chiqilishi va qo‘llanishi kerak?",
     ["O‘quvchilar bilan birgalikda ishlab chiqiladi va barcha o‘quvchilarga birdek qo‘llanadi",
      "O‘qituvchi yolg‘iz o‘zi belgilaydi, a’lochi o‘quvchilarga yengilliklar beriladi",
      "Faqat ota-onalar yig‘ilishida tasdiqlanadi, o‘quvchilarga e’lon qilinmaydi",
      "Har bir o‘quvchi uchun alohida, boshqalardan farqli qoidalar tuziladi"]),
    # 48
    (PM, "Tarix o‘qituvchisining muloqotdagi harakatlarini pedagogik muloqot bosqichlari bilan moslashtiring.\n"
         "1) Dars arafasida sinf bilan bo‘ladigan muloqotni oldindan rejalashtirdi\n"
         "2) Dars boshida qiziqarli savol bilan o‘quvchilar diqqatini tortib, aloqa o‘rnatdi\n"
         "3) Dars davomida o‘quvchilar tashabbusini qo‘llab-quvvatlab, muloqotni maqsad sari yo‘naltirdi\n"
         "4) Darsdan keyin muloqotning yutuq va kamchiliklarini tahlil qildi\n"
         "a) kommunikativ hujum;\nb) modellashtirish;\nc) muloqotni boshqarish;\nd) muloqot natijalarini tahlil qilish;\ne) refleksiv tinglash.",
     ["1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-c, 4-d", "1-b, 2-c, 3-a, 4-d", "1-b, 2-a, 3-c, 4-e"]),
    # 49
    (KS, "O‘qituvchining kasbiy rivojlanishiga oid to‘g‘ri fikrlarni aniqlang.\n"
         "1) o‘qituvchining yillik malaka oshirish hajmi 36 soat;\n"
         "2) mustaqil kasbiy rivojlanish rejasining yakuniy natijasi hisobot yoki portfolio shaklida bo‘ladi;\n"
         "3) «Ta’lim to‘g‘risida»gi Qonunning 46-moddasida o‘qituvchi kasbiy darajasini tizimli oshirib borishi belgilangan;\n"
         "4) malaka oshirish o‘qituvchi uchun faqat ixtiyoriy hisoblanadi;\n"
         "5) hamkasblar darsini kuzatish kasbiy rivojlanish shakli hisoblanmaydi.",
     ["1, 2, 3", "1, 2, 4", "2, 3, 5", "1, 3, 4, 5"]),
    # 50
    (PM, "Tarix darsida kichik guruhlarda ishlash samaradorligini ta’minlaydigan shartlarni aniqlang.\n"
         "1) har bir guruhga aniq vazifa va ajratilgan vaqt belgilanadi;\n"
         "2) guruh a’zolari o‘rtasida rollar taqsimlanadi;\n"
         "3) har bir guruh 12–15 o‘quvchidan tuziladi;\n"
         "4) natijalarni taqdim etish tartibi va baholash mezonlari oldindan e’lon qilinadi;\n"
         "5) o‘qituvchi guruhlar ishini kuzatmaydi va unga umuman aralashmaydi.",
     ["1, 2, 4", "1, 3, 4", "2, 3, 5", "1, 2, 4, 5"]),
]

VARIANTS = [('att-y1', 'Attestatsiya namunasi · 1-variant', V1),
            ('att-y2', 'Attestatsiya namunasi · 2-variant', V2)]
from att_y3 import V3  # noqa: E402
VARIANTS.append(('att-y3', 'Attestatsiya namunasi · 3-variant', V3))
from att_y4 import V4  # noqa: E402
VARIANTS.append(('att-y4', 'Attestatsiya namunasi · 4-variant', V4))
from att_y5 import V5  # noqa: E402
VARIANTS.append(('att-y5', 'Attestatsiya namunasi · 5-variant', V5))
from att_y6 import V6  # noqa: E402
VARIANTS.append(('att-y6', 'Attestatsiya namunasi · 6-variant', V6))

VENN = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250">\n<rect width="540" height="250" fill="#fff"/>\n'
        '<text x="170" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="{fs}" fill="#111">{a}</text>\n'
        '<text x="370" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="{fs}" fill="#111">{b}</text>\n'
        '<clipPath id="c"><ellipse cx="200" cy="148" rx="150" ry="85"/></clipPath>\n'
        '<ellipse cx="340" cy="148" rx="150" ry="85" fill="#d9d9d9" clip-path="url(#c)"/>\n'
        '<g fill="none" stroke="#111" stroke-width="4"><ellipse cx="200" cy="148" rx="150" ry="85"/><ellipse cx="340" cy="148" rx="150" ry="85"/></g>\n'
        '<g font-family="Georgia,serif" font-size="34" text-anchor="middle" fill="#111"><text x="125" y="160">I</text><text x="270" y="160">III</text><text x="415" y="160">II</text></g>\n</svg>\n')


def bar(title, data):
    W, H, x0, y0, y1 = 560, 330, 60, 290, 70
    mx = max(v for _, v in data) * 1.15
    bw = (W - x0 - 30) / len(data)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<text x="{W/2}" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="17" fill="#111">{title}</text>',
         f'<line x1="{x0}" y1="{y0}" x2="{W-20}" y2="{y0}" stroke="#111" stroke-width="2"/>',
         f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1-20}" stroke="#111" stroke-width="2"/>']
    for i, (lab, v) in enumerate(data):
        h = (y0 - y1) * v / mx
        x = x0 + i * bw + bw * 0.2
        num = f'{v}'.replace('.', ',')
        s += [f'<rect x="{x:.1f}" y="{y0-h:.1f}" width="{bw*0.6:.1f}" height="{h:.1f}" fill="#9aa5b1" stroke="#111" stroke-width="1.5"/>',
              f'<text x="{x+bw*0.3:.1f}" y="{y0-h-8:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="17" fill="#111">{num}</text>',
              f'<text x="{x+bw*0.3:.1f}" y="{y0+22}" text-anchor="middle" font-family="Georgia,serif" font-size="16" fill="#111">{lab}</text>']
    return '\n'.join(s + ['</svg>']) + '\n'


def img(id, n, spec):
    path = f'img/q/{id}-{n}.svg'
    if spec[0] == 'venn':
        fs = 19 if max(len(spec[1]), len(spec[2])) <= 16 else 16
        open(path, 'w', encoding='utf-8').write(VENN.format(a=spec[1], b=spec[2], fs=fs))
    elif spec[0] == 'bar':
        open(path, 'w', encoding='utf-8').write(bar(spec[1], spec[2]))
    else:
        fn = f'{HERE}/mapgen/spec.json'
        json.dump({'out': os.path.abspath(path), 'bbox': spec[1],
                   'marks': [{'n': k, 'lon': lo, 'lat': la} for k, lo, la in spec[2]]}, open(fn, 'w'))
        subprocess.run(['node', f'{HERE}/mapgen/map.mjs', fn], check=True)
        subprocess.run(['python3', f'{HERE}/svgmin.py', path], check=True, stdout=subprocess.DEVNULL)
    return path


def build(id, title, qs):
    assert len(qs) == 50, (id, len(qs))
    out = []
    for n, x in enumerate(qs, 1):
        cat, s, a = x[0], x[1], list(x[2])
        assert len(a) == 4 and len(set(a)) == 4, (id, n)
        assert (cat == T) == (n <= 35), (id, n)
        idx = [0, 1, 2, 3]
        random.Random(f'{id}-{n}').shuffle(idx)
        q = {'q': s, 'a': [a[i] for i in idx], 'c': idx.index(0), 'cat': cat}
        if len(x) > 3:
            q['img'] = img(id, n, x[3])
        out.append(q)
    return {'id': id, 'title': title, 'exam': 1, 'min': 120, 'questions': out}


def main():
    p = 'questions.json'
    d = json.load(open(p, encoding='utf-8'))
    tops = d['sections']['attestatsiya'].setdefault('topics', [])
    for id, title, qs in VARIANTS:
        t = build(id, title, qs)
        i = next((k for k, x in enumerate(tops) if x['id'] == id), None)
        if i is None:
            tops.append(t)
        else:
            tops[i] = t
        print(id, len(t['questions']), 'savol; kalit:', ''.join('ABCD'[q['c']] for q in t['questions']))
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')


if __name__ == '__main__':
    main()
