"""«Majburiy fan» – Ona tili: 3 variant × 15. (savol, [to‘g‘ri, xato×3], izoh); to‘g‘ri javob birinchi."""
S1 = 'Qaysi javobdagi so‘zlar imloviy jihatdan to‘g‘ri yozilgan?'
S2 = 'Qaysi gapda qo‘shimcha qo‘shilishi bilan bog‘liq imlo xatosi bor?'
S3 = 'Qaysi gapda chiziqcha bilan bog‘liq imlo xatosi yo‘q?'
S4 = 'Qaysi gapda vergul bilan bog‘liq xato yo‘q?'
S5 = 'Qaysi birikmadagi so‘z ko‘chma ma’noda qo‘llangan?'
S6 = 'Qaysi so‘z ot turkumi doirasida shakldoshlik hosil qiladi?'
S7 = 'Qaysi javobda zid ma’noli so‘zlar juftligi berilgan?'
S8 = 'Qaysi javobda tasviriy ifodaning izohi to‘g‘ri berilgan?'
S11 = 'Qaysi javobda ot va sifat turkumiga oid juftlik berilgan?'
S12 = 'Qaysi gapda undov so‘z mavjud emas?'
S13 = 'Otli so‘z birikmasi berilgan javobni aniqlang.'
S14 = 'Hol qatnashgan gapni toping.'
TINISH = 'Kirish so‘z va undalma vergul bilan ajratiladi; «va» oldidan hamda zidlov bog‘lovchisidan keyin vergul qo‘yilmaydi.'

V = [
    [
        (S1, ['tabassum, muruvvat', 'taassurot, muloxaza', 'tassavur, zamon', 'manfaat, iqdisodiyot'], 'To‘g‘ri yozilishi: mulohaza, tasavvur, iqtisodiyot.'),
        (S2, ['U terakga suyanib turdi.', 'Biz qishloqqa yetib keldik.', 'Ukam maktabga ketdi.', 'Otam eshikka mix qoqdi.'], 'k bilan tugagan so‘zga jo‘nalish kelishigi -ka shaklida qo‘shiladi: terakka.'),
        (S3, ['Sen-chi, qachon kelasan?', 'Bugun-oq yo‘lga chiqamiz.', 'Ertaga kelasan-mi?', 'U yaxshi-gina o‘qiydi.'], '-chi yuklamasi chiziqcha bilan, -oq, -mi, -gina yuklamalari qo‘shib yoziladi.'),
        (S4, ['Afsuski, biz kech qoldik.', 'U kitob o‘qidi, va uxladi.', 'Havo sovuq, lekin, quyoshli edi.', 'Bizga qalam, daftar, va kitob kerak.'], TINISH),
        (S5, ['oltin kuz', 'oltin uzuk', 'temir darvoza', 'tosh devor'], '«Oltin kuz»da «oltin» rang va go‘zallikni bildirib, ko‘chma ma’noda qo‘llangan.'),
        (S6, ['tok', 'daftar', 'deraza', 'gilos'], 'Tok – uzum o‘simligi va tok – elektr toki: shakldosh otlar.'),
        (S7, ['issiq – sovuq', 'katta – ulkan', 'chiroyli – go‘zal', 'asr – asir'], '«Issiq» va «sovuq» – antonimlar; «asr – asir» paronim.'),
        (S8, ['oq oltin – paxta', 'qora oltin – g‘alla', 'zangori olov – ko‘mir', 'sahro kemasi – ot'], '«Oq oltin» – paxtaning tasviriy ifodasi.'),
        ('Qaysi gapda «bosh» so‘zi «boshlanish qismi» ma’nosida qo‘llangan?', ['Ko‘chaning boshida chinor bor.', 'Ertalabdan boshim og‘riyapti.', 'Akam guruhga bosh bo‘ldi.', 'Karamning boshi katta ekan.'], '«Ko‘chaning boshi» – ko‘chaning boshlanish joyi.'),
        ('Fe’lning birgalik nisbati qatnashgan gapni toping.', ['Bolalar qiyg‘os kulishdi.', 'U sovuq suvda yuvindi.', 'Xat kecha yozildi.', 'Onam ukamni uxlatdi.'], '«Kulishdi» – harakat bir necha shaxs tomonidan bajarilgan: birgalik nisbati (-ish).'),
        (S11, ['bahor – salqin', 'muloyim – yumshoq', 'g‘ayrat – shijoat', 'yugurdi – o‘qidi'], '«Bahor» – ot, «salqin» – sifat.'),
        (S12, ['«Shubhasiz, u g‘olib bo‘ladi», – dedi ustoz.', '«Eh, qanday go‘zal manzara!» – dedi Nodira.', '«Voy, barmog‘im!» – dedi ukam.', '«Hoy bola, bu yoqqa kel!» – dedi chol.'], '«Shubhasiz» – modal so‘z; eh, voy, hoy – undov so‘zlar.'),
        (S13, ['o‘qilgan kitob', 'kitobni o‘qimoq', 'tez yugurgan', 'daftarga yozmoq'], 'Hokim so‘z «kitob» ot bilan ifodalangan.'),
        (S14, ['Biz ertalab yo‘lga chiqdik.', 'Ahmad – a’lochi o‘quvchi.', 'Men bu kitobni o‘qidim.', 'Gulning hidi yoqimli.'], '«Ertalab» – payt holi.'),
        ('Bog‘langan qo‘shma gapni toping.', ['Quyosh chiqdi va qorlar eriy boshladi.', 'Bilasanki, mehnat baxt keltiradi.', 'Kim ko‘p o‘qisa, u ko‘p biladi.', 'Men qiziqarli kitob o‘qidim.'], 'Sodda gaplar «va» teng bog‘lovchisi bilan bog‘langan.'),
    ],
    [
        (S1, ['mutolaa, samimiy', 'tafsilot, saxovot', 'halovat, forosat', 'sabzovot, daromad'], 'To‘g‘ri yozilishi: saxovat, farosat, sabzavot.'),
        (S2, ['Mening singilim a’lochi.', 'Uning burni qizarib ketdi.', 'Bizning shahrimiz chiroyli.', 'Ko‘nglimdagini aytdim.'], '«Singil» so‘ziga egalik qo‘shimchasi qo‘shilganda unli tushadi: singlim.'),
        (S3, ['Keldim-u, uni topmadim.', 'Sen ham-mi borasan?', 'Bu xat sizga-dir.', 'Bola yotgan-oq uxladi.'], '-u yuklamasi chiziqcha bilan, -mi, -dir, -oq qo‘shib yoziladi.'),
        (S4, ['Do‘stlarim, ertaga ko‘rishamiz.', 'Men, bugun maktabga bordim.', 'Kitob bilim, manbayidir.', 'Yomg‘ir yog‘di ammo, yer to‘ymadi.'], TINISH),
        (S5, ['shirin so‘z', 'shirin qovun', 'shirin asal', 'shirin choy'], '«Shirin so‘z» – yoqimli so‘z: ko‘chma ma’no.'),
        (S6, ['chang', 'qalam', 'eshik', 'bulut'], 'Chang – to‘zon va chang – musiqa asbobi: shakldosh otlar.'),
        (S7, ['saxiy – xasis', 'botir – jasur', 'dono – aqlli', 'amr – amir'], '«Saxiy» va «xasis» – antonimlar.'),
        (S8, ['zangori olov – tabiiy gaz', 'oq oltin – guruch', 'sahro kemasi – eshak', 'qora oltin – temir'], '«Zangori olov» – tabiiy gazning tasviriy ifodasi.'),
        ('Qaysi gapda «til» so‘zi «nutq vositasi (lison)» ma’nosida qo‘llangan?', ['U uch tilni biladi.', 'Tilimni tishlab oldim.', 'Qo‘ng‘iroqning tili uzildi.', 'Issiq choy tilimni kuydirdi.'], '«Uch tilni biladi» – til aloqa vositasi ma’nosida.'),
        ('Fe’lning orttirma nisbati qatnashgan gapni toping.', ['Ustoz bizga she’r yodlatdi.', 'Biz she’r yodladik.', 'She’r tez yodlandi.', 'Do‘stlar bog‘da uchrashdi.'], '«Yodlatdi» – harakatni boshqa shaxsga bajartirish (-t).'),
        (S11, ['jasorat – mard', 'qizil – yashil', 'kitob – daftar', 'beshta – o‘ninchi'], '«Jasorat» – ot, «mard» – sifat.'),
        (S12, ['«Darhaqiqat, kitob – bilim manbayi», – dedi u.', '«Ura, g‘alaba qozondik!» – dedi bolalar.', '«Obbo, yana yomg‘ir!» – dedi dehqon.', '«Pisht, ket bu yerdan!» – dedi buvim.'], '«Darhaqiqat» – modal so‘z; ura, obbo, pisht – undov so‘zlar.'),
        (S13, ['maktabning hovlisi', 'hovlini supurmoq', 'ertalab turmoq', 'kitob o‘qigan'], 'Hokim so‘z «hovlisi» ot bilan ifodalangan.'),
        (S14, ['U sekin gapirdi.', 'Vatan – muqaddas.', 'Onam non yopdi.', 'Akamning daftari yangi.'], '«Sekin» – ravish holi.'),
        ('Ergashgan qo‘shma gapni toping.', ['Agar yomg‘ir yog‘sa, hosil mo‘l bo‘ladi.', 'Havo ochildi, ammo shamol tinmadi.', 'Kun botdi, yulduzlar ko‘rindi.', 'Salim va Karim birga keldi.'], '«Agar …-sa» ergash gapni bosh gapga bog‘laydi.'),
    ],
    [
        (S1, ['tasavvur, mas’uliyat', 'taasurot, muvaffaqiyat', 'manzara, iltimoz', 'zokovat, hurmat'], 'To‘g‘ri yozilishi: taassurot, iltimos, zakovat.'),
        (S2, ['O‘g‘ilim harbiy xizmatga ketdi.', 'Qizim universitetda o‘qiydi.', 'Buvimning bog‘i keng.', 'Ukamning ismi Anvar.'], '«O‘g‘il» so‘ziga egalik qo‘shimchasi qo‘shilganda unli tushadi: o‘g‘lim.'),
        (S3, ['Ozgina-yu, lekin foydali.', 'Baxtli bo‘ling-gina.', 'Ota onamni hurmat qilaman.', 'Singlim och-qizil ko‘ylak kiydi.'], '-yu yuklamasi chiziqcha bilan yoziladi; ota-ona juft so‘zi chiziqcha bilan, «och qizil» ajratib yoziladi.'),
        (S4, ['Albatta, va’damda turaman.', 'Ahmad, va Salim keldi.', 'U, juda tez yuguradi.', 'Bahor keldi va, gullar ochildi.'], TINISH),
        (S5, ['shahar uyg‘ondi', 'bola uyg‘ondi', 'bobom uyg‘ondi', 'ukam uyg‘ondi'], 'Shaharning «uyg‘onishi» – ko‘chma ma’no (jonlantirish).'),
        (S6, ['atlas', 'qoshiq', 'gilam', 'yostiq'], 'Atlas – mato va atlas – xaritalar to‘plami: shakldosh otlar.'),
        (S7, ['kengaymoq – toraymoq', 'gapirmoq – so‘zlamoq', 'yugurmoq – chopmoq', 'adib – adip'], '«Kengaymoq» va «toraymoq» – antonimlar.'),
        (S8, ['sahro kemasi – tuya', 'o‘rmon qiroli – bo‘ri', 'po‘lat qush – lochin', 'dala malikasi – paxta'], '«Sahro kemasi» – tuyaning tasviriy ifodasi.'),
        ('Qaysi gapda «ko‘z» so‘zi «teshik» ma’nosida qo‘llangan?', ['Ignaning ko‘zidan ip o‘tkazdi.', 'Kechga borib ko‘zim charchadi.', 'Uzukka yoqut ko‘z qo‘ydirdi.', 'Bolani yomon ko‘zdan asrasin.'], '«Ignaning ko‘zi» – ip o‘tadigan teshik.'),
        ('Fe’lning majhul nisbati qatnashgan gapni toping.', ['Qishlog‘imizda yangi maktab qurildi.', 'Ishchilar maktab qurishdi.', 'Otam yangi uy qurdirdi.', 'Singlim tez kiyindi.'], '«Qurildi» – bajaruvchi noma’lum: majhul nisbat (-il).'),
        (S11, ['daryo – chuqur', 'baland – past', 'tog‘ – adir', 'tez – sekin'], '«Daryo» – ot, «chuqur» – sifat.'),
        (S12, ['«Ehtimol, ertaga havo ochiq bo‘lar», – dedi u.', '«Balli, o‘g‘lim!» – dedi otasi.', '«Uf, juda charchadim», – dedi sayyoh.', '«Bah-bah, qanday xushbo‘y!» – dedi mehmon.'], '«Ehtimol» – modal so‘z; balli, uf, bah-bah – undov so‘zlar.'),
        (S13, ['yashil dala', 'daladan qaytmoq', 'sekin gapirdi', 'do‘stiga ishonmoq'], 'Hokim so‘z «dala» ot bilan ifodalangan.'),
        (S14, ['Bolalar bog‘da o‘ynashyapti.', 'Samarqand – qadimiy shahar.', 'Otam gazeta o‘qiydi.', 'Qizil olma shirin.'], '«Bog‘da» – o‘rin holi.'),
        ('Bog‘lovchisiz qo‘shma gapni toping.', ['Bahor keldi, dalalar yashardi.', 'Yomg‘ir tindi, lekin havo sovidi.', 'Shuni unutmaki, vaqt qaytmaydi.', 'U goh kuladi, goh jim qoladi.'], 'Ikki sodda gap faqat ohang yordamida bog‘langan.'),
    ],
]
