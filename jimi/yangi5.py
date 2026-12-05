"""Yangi darslik: 5-sinf «Tarixdan hikoyalar» (2026), 1–7-mavzular — oddiy, qiziqarli testlar.

Foydalanish (repo ildizidan): python3 jimi/yangi5.py
questions.json -> sections.yangi.grades['5'].topics ichidagi 5m1-2, 5m3-4, 5m5, 5m6-7
mavzularining savollarini qayta yozadi. Savol formati: {q, a:[to'g'ri, ...], c:0, e}.
"""
import json, os

T = {'5m1-2': [], '5m3-4': [], '5m5': [], '5m6-7': []}


def q(k, s, ok, w1, w2, w3, e):
    a = [ok, w1, w2, w3]
    assert len(set(a)) == 4, s
    T[k].append({'q': s, 'a': a, 'c': 0, 'e': e})


# 1–2-mavzular. Tarix darsiga ilk qadam. Mustaqillik. Vatan. Bilim
K = '5m1-2'
q(K, "«Tarix» so‘zi asli qaysi tildan olingan?", "arabcha", "forscha", "turkcha", "yunoncha", "Tarix – asli arabcha so‘z.")
q(K, "«Tarix» so‘zi qanday ma’nolarni anglatadi?", "vaqt, yil, oy, kun, davr va o‘tmish", "yer, suv va havo", "kitob, qalam va maktab", "shahar, qishloq va mahalla", "Tarix – vaqt, yil, oy, kun, davr va o‘tmish ma’nolarini anglatadi.")
q(K, "Darslikda tarix fani nimaga o‘xshatilgan?", "yo‘lchi yulduzga", "baland tog‘ga", "katta daryoga", "eski kitobga", "Tarixiy bilimlar yulduz kabi butun umr to‘g‘ri yo‘lni ko‘rsatadi.")
q(K, "O‘tmishga oid har qanday guvohliklar qanday ataladi?", "tarixiy ma’lumotlar", "tarixiy shaxslar", "tarixiy voqealar", "tarixiy yodgorliklar", "Tarixiy ma’lumotlar haqqoniy, taxminiy, to‘qima yoki hatto yolg‘on bo‘lishi mumkin.")
q(K, "Ishonchli manbalar asosida o‘z isbotini topgan voqea yoki hodisalar qanday ataladi?", "tarixiy dalillar", "tarixiy ma’lumotlar", "rivoyatlar", "ertaklar", "Tarixiy dalil – isbotlangan voqea yoki hodisa.")
q(K, "O‘tmishda yuz bergan aniq voqea yoki hodisa nima deb ataladi?", "tarixiy voqea", "tarixiy dalil", "tarixiy shaxs", "tarixiy xarita", "Tarixiy voqea – o‘tmishda yuz bergan aniq voqea.")
q(K, "Quyidagilardan qaysi biri tarixiy SHAXS?", "Ibn Sino", "Oqsaroy", "Mustaqillik kuni", "«Xamsa»", "Tarixiy shaxslar: Amir Temur, Muhammad Xorazmiy, Ibn Sino, Mahmudxo‘ja Behbudiy.")
q(K, "Tarix fani bizga necha yildirki «bitta xalq – bitta davlat» ekanimizni ko‘rsatadi?", "3000 yildirki", "300 yildirki", "1000 yildirki", "100 yildirki", "3000 yildirki bitta xalq – bitta davlat ekanimiz.")
q(K, "🐎 Qiziq fakt: Taxtaqoracha bog‘ida yo‘qolib qolgan ot qancha vaqtdan so‘ng topilgan?", "olti oydan so‘ng", "bir haftadan so‘ng", "bir yildan so‘ng", "ikki kundan so‘ng", "Amir Temur barpo etgan Taxtaqoracha bog‘i shunday katta bo‘lgan.")
q(K, "Amir Temur saltanatida qancha aholi yashagan?", "20 milliongacha", "2 milliongacha", "200 minggacha", "100 milliongacha", "Amir Temur saltanatida 20 milliongacha aholi yashagan.")
q(K, "O‘nlik sanoq tizimi asoschisi kim?", "Muhammad Xorazmiy", "Alisher Navoiy", "Amir Temur", "Abu Rayhon Beruniy", "Muhammad Xorazmiy – o‘nlik sanoq tizimi asoschisi.")
q(K, "O‘zbek tilida besh dostondan iborat «Xamsa»ni kim yaratgan?", "Alisher Navoiy", "Abdulla Avloniy", "Ibn Sino", "Muhammad Xorazmiy", "Alisher Navoiy – buyuk shoir.")
q(K, "Shahrisabzdagi Oqsaroy qurilishi qaysi yili boshlangan?", "1380-yili", "1991-yili", "1048-yili", "2018-yili", "Oqsaroy qurilishi 1380-yili boshlangan.")
q(K, "Islom sivilizatsiyasi markazi binosi qaysi yillarda qurilgan?", "2018–2026-yillarda", "1380–1405-yillarda", "1991–2000-yillarda", "973–1048-yillarda", "2018–2026-yillarda qurilgan.")
q(K, "O‘zbekiston Mustaqillik kuni qaysi sana?", "1991-yil 1-sentabr", "1991-yil 1-yanvar", "1992-yil 8-dekabr", "1380-yil 1-sentabr", "1991-yil 1-sentabr – buyuk sana.")
q(K, "Uy, mahalla, qishloq, shahar, viloyat, yurt – bularning barchasi bir so‘z bilan nima deyiladi?", "Vatan", "jamoa", "davlat", "oila", "Bularning barchasini bir so‘z bilan Vatan deymiz.")
q(K, "Mustaqil bo‘lish nimani anglatadi?", "boshqa davlatlar va xalqlarga qaram bo‘lmaslikni", "faqat bir o‘zi yashashni", "boshqa xalqlar bilan do‘st bo‘lmaslikni", "hech qachon ishlamaslikni", "Mustaqil – boshqa davlatlar va xalqlarga qaram bo‘lmaslik.")
q(K, "Abu Rayhon Beruniy qayerda tug‘ilgan?", "Xorazmning Kot shahrida", "Samarqandda", "Toshkentda", "G‘azna shahrida", "973-yili Kot (hozirgi Beruniy) shahrida tug‘ilgan.")
q(K, "🌎 Beruniy 1030-yili qaysi qit’a borligini bashorat qilgan?", "Amerika", "Afrika", "Avstraliya", "Antarktida", "Atlantika ortida quruqlik – Amerika borligini bashorat qilgan.")
q(K, "Beruniy qaysi shaharda vafot etgan?", "G‘aznada", "Kotda", "Bag‘dodda", "Buxoroda", "1048-yili G‘azna (hozirgi Afg‘oniston) shahrida vafot etgan.")
q(K, "Davlat madhiyasi ijro etilganda qanday tinglash kerak?", "tik turib, o‘ng qo‘lni ko‘ksiga qo‘yib", "o‘tirib, qarsak chalib", "yurib, qo‘shiq aytib", "chap qo‘lni ko‘tarib", "Barcha tik turgan holda o‘ng qo‘lini ko‘ksiga qo‘yib tinglaydi.")
q(K, "Shu yurtning egasi kimligini bildiruvchi, chegaralarga o‘rnatiladigan ramz qaysi?", "gerb", "madhiya", "pul", "xarita", "Bayroq va gerb shu yurtning egasi kimligini bildiradi.")
q(K, "Vatanni sevish nimadan boshlanadi?", "uning o‘tmishini bilishdan", "sayohat qilishdan", "ko‘p pul topishdan", "chet tilini o‘rganishdan", "Vatanni sevish uning o‘tmishini bilishdan boshlanadi.")
q(K, "«Sohibqiron» – qaysi buyuk bobomizga berilgan unvon?", "Amir Temur", "Alisher Navoiy", "Ibn Sino", "Abu Rayhon Beruniy", "Sohibqiron – Amir Temurga berilgan yuksak unvon.")

# 3–4-mavzular. O‘z o‘tmishimizni bilamizmi?
K = '5m3-4'
q(K, "Darslikka ko‘ra Vatan nimadan boshlanadi?", "oiladan", "maktabdan", "shahardan", "davlatdan", "«Vatan oiladan boshlanadi».")
q(K, "O‘zbekiston xalqi nimaning yagona birlashmasi?", "millionlab oilalarning", "bir nechta shaharning", "faqat mahallalarning", "maktablarning", "O‘zbekiston xalqi millionlab oilalarning yagona birlashmasidir.")
q(K, "Oila a’zosi haqidagi birlamchi ma’lumotlarga nima KIRMAYDI?", "sevimli multfilmi", "tug‘ilgan yili, oyi, kuni", "tug‘ilgan yeri", "kasbi, ish yoki o‘qish joyi", "Birlamchi ma’lumotlar: F.I.Sh., tug‘ilgan sana, tug‘ilgan joy, kasbi.")
q(K, "Abdulla Avloniy qaysi shaharda tug‘ilgan?", "Toshkentda", "Andijonda", "Xorazmda", "Buxoroda", "1878-yil 12-iyulda Toshkentda tug‘ilgan.")
q(K, "«Tarbiya biz uchun yo hayot – yo falokat masalasidir» shiorini kim o‘rtaga tashlagan?", "Abdulla Avloniy", "Abdulhamid Cho‘lpon", "Amir Temur", "Muhammad Xorazmiy", "Bu shior – Abdulla Avloniyniki.")
q(K, "🔔 Darslar orasida tanaffus bo‘lishini kim joriy etgan?", "Abdulla Avloniy", "Abu Nasr Forobiy", "Mirzo Ulug‘bek", "Alisher Navoiy", "Avloniy tanaffus va sinfdan sinfga o‘tish sinovlarini joriy etgan.")
q(K, "Abdulla Avloniy qaysi milliy harakatning yirik vakili?", "jadidchilik", "temuriylar", "sohibqironlar", "arxeologlar", "U jadidchilik milliy harakatining yirik va yorqin vakili.")
q(K, "Tarix ilmida nasab daraxti qanday ataladi?", "shajara yoki nasabnoma", "xarita", "kundalik", "yilnoma", "Nasab daraxti – shajara yoki nasabnoma.")
q(K, "🌳 Darslikda insonning uzoq ajdodlari daraxtning qaysi qismiga o‘xshatilgan?", "ildizlariga", "mevalariga", "barglariga", "gullariga", "Ildizlar kabi har bir insonning uzoq o‘tmishdagi ajdodlari – tomirlari bo‘ladi.")
q(K, "Amir Temurning nechta o‘g‘li va nechta qizi bo‘lgan?", "to‘rt o‘g‘il va ikki qiz", "ikki o‘g‘il va to‘rt qiz", "uch o‘g‘il va bir qiz", "besh o‘g‘il va uch qiz", "To‘rt o‘g‘il va ikki qizidan tarqagan avlodlar.")
q(K, "Mirzo Ulug‘bek temuriylardan kimning o‘g‘li?", "Shohruxning", "Mironshohning", "Umarshayxning", "Jahongirning", "Shajarada Ulug‘bek va Boysung‘ur Shohruxdan tarqaladi.")
q(K, "Oilaga tegishli bitiklar, buyum va jihozlar nima deyiladi?", "oilaviy esdaliklar", "arxeologiya yodgorliklari", "diqqatga sazovor yerlar", "tarixiy imoratlar", "Oila buyumlari va voqealar bayoni – oilaviy esdaliklar.")
q(K, "Muhammad Xorazmiy qaysi yili tug‘ilgan?", "783-yili", "973-yili", "1878-yili", "1336-yili", "783-yili Xorazmda tug‘ilgan.")
q(K, "0, 1, 2 … 9 sonlari, ya’ni o‘nlik sanoq tizimini kim kashf etgan?", "Muhammad Xorazmiy", "Abu Rayhon Beruniy", "Abdulla Avloniy", "Abu Nasr Forobiy", "O‘nlik sanoq tizimini Muhammad Xorazmiy kashf etgan.")
q(K, "Muhammad Xorazmiy qaysi shaharda vafot etgan?", "Bag‘dodda", "Xivada", "Samarqandda", "G‘aznada", "850-yili Bag‘dod (Iroq) shahrida vafot etgan.")
q(K, "Qazishmalarda topilgan qadimgi shahar va qo‘rg‘onlar qoldiqlari qanday yodgorliklar?", "arxeologiya yodgorliklari", "madaniy boyliklar", "tarixiy imoratlar", "oilaviy esdaliklar", "Arxeolog qazishmalarida topilganlar – arxeologiya yodgorliklari.")
q(K, "Muzeylarda saqlanayotgan sopol idishlar, taqinchoqlar, kitoblar qaysi turga kiradi?", "madaniy boyliklar", "arxeologiya yodgorliklari", "diqqatga sazovor yerlar", "tarixiy imoratlar", "Uy, muzey va to‘plamlardagi ashyolar – madaniy boyliklar.")
q(K, "Madrasalar, masjidlar, minoralar, ko‘priklar qaysi turdagi yodgorlik?", "tarixiy imoratlar", "madaniy boyliklar", "oilaviy esdaliklar", "arxeologiya yodgorliklari", "O‘tmishda qurilgan binolar – tarixiy imoratlar.")
q(K, "O‘tmishni suyaklar, qurollar, urug‘lar qoldiqlari orqali o‘rganuvchi mutaxassis kim?", "arxeolog", "geograf", "shoir", "me’mor", "Arxeolog – o‘tmishni qoldiqlar orqali o‘rganuvchi mutaxassis.")
q(K, "Tog‘ yonbag‘ridagi uncha chuqur bo‘lmagan g‘or qanday ataladi?", "ungur", "guvala", "paxsa", "tegra", "Ungur – tog‘ yonbag‘ridagi tik o‘yiq yer, uncha chuqur bo‘lmagan g‘or.")
q(K, "Loydan qo‘lda yasalib, quyoshda quritilgan qurilish ashyosi nima?", "guvala", "paxsa", "ungur", "tegra", "Guvala – quyoshda quritilgan cho‘zinchoq qurilish ashyosi.")
q(K, "«Birlashgan o‘zar, birlashmagan …» maqolini davom ettiring.", "to‘zar", "yutar", "o‘sar", "yashar", "Kun maqoli: Birlashgan o‘zar, birlashmagan to‘zar.")
q(K, "Bir nechta ko‘cha va uylardan iborat hudud keyinchalik qanday atala boshlagan?", "mahalla", "viloyat", "qo‘rg‘on", "ungur", "Bunday hududlar mahalla deb atala boshlagan.")
q(K, "«Kecha va kunduz» romanining muallifi kim?", "Abdulhamid Cho‘lpon", "Abdulla Avloniy", "Alisher Navoiy", "Munavvarqori Abdurashidxonov", "Cho‘lpon (1897–1938), Andijonda tug‘ilgan.")
q(K, "Yuksak fazilatli odamlar jamiyatini «Fozil jamiyat» deb kim atagan?", "Abu Nasr Forobiy", "Abu Rayhon Beruniy", "Muhammad Xorazmiy", "Amir Temur", "Abu Nasr Forobiy «Fozil jamiyat» haqida yozgan.")
q(K, "Jamiyatning eng asosiy va tayanch bo‘g‘ini nima?", "oila", "insoniyat", "millat", "viloyat", "Kichik jamoa: oila – jamiyatning tayanch bo‘g‘ini.")
q(K, "Butun Yer yuzidagi barcha odamlar va xalqlar qanday jamoa?", "umuminsoniy jamoa (insoniyat)", "kichik jamoa", "yirik jamoa", "oila", "Kishilik (insoniyat) – umuminsoniy jamoa.")

# 5-mavzu. Tarixga xaritalar orqali boqish
K = '5m5'
q(K, "«Xarita» so‘zi qaysi tildan olingan?", "arabcha", "forscha", "ruscha", "yunoncha", "«Xarita» arabcha so‘z.")
q(K, "Qadimda odamlar yo‘l topishda nimalarga qarab mo‘ljal olishgan?", "Quyosh, Oy, yulduzlar, tog‘lar va soylarga", "telefon va internetga", "yo‘l ko‘rsatkichlariga", "tayyor xaritalarga", "Atrof-muhitdagi esda qoluvchi narsalarga qarab ish tutganlar.")
q(K, "🦣 Eng qadimgi xarita namunasi nimaga o‘yib chizilgan?", "mamontning o‘siq tishiga", "loy taxtachaga", "qog‘ozga", "temir lavhaga", "27 000 yil burun mamont tishiga o‘yib chizilgan.")
q(K, "Eng qadimgi xarita namunasi qaysi mamlakatdan topilgan?", "Chexiyadan", "Misrdan", "O‘zbekistondan", "Xitoydan", "Chexiyaning Pavlov qishlog‘idan topilgan.")
q(K, "Eng qadimgi xarita necha yil burun chizilgan?", "27 000 yil burun", "2700 yil burun", "270 yil burun", "270 000 yil burun", "27 000 yil burun chizilgan.")
q(K, "Xarita tuzish ishining sayqallanishida nimaning o‘rni ulkan bo‘lgan?", "savdo-sotiqning", "sportning", "musiqaning", "ovchilikning", "Savdogarlarga shaharlar, konlar va quduqlar joyini bilish muhim edi.")
q(K, "Nima uchun savdogarlar ba’zi xaritalarni sir tutishgan?", "eng qisqa va xavfsiz yo‘llarni raqobatchilardan yashirish uchun", "xaritalar juda qimmat bo‘lgani uchun", "xaritani o‘qishni bilmagani uchun", "xaritalar man etilgani uchun", "Eng qisqa va xavfsiz yo‘llarni faqat o‘zlari uchun chizganlar.")
q(K, "Soymalitosh qoyatoshlaridagi suratlar necha yillik?", "4000–5000 yillik", "400–500 yillik", "40 000 yillik", "27 000 yillik", "Soymalitoshdagi 4000–5000 yillik suratlarda qishloq rejasini eslatuvchi chizma bor.")
q(K, "«Yerning surati» asarini kim yozgan?", "Muhammad Xorazmiy", "Abu Rayhon Beruniy", "Mahmud Koshg‘ariy", "Amir Temur", "Xorazmiy Yer yuzining chizmasini yaratish uchun yozgan.")
q(K, "Xorazmiy «Yerning surati» asarida nechta shahar joylashuvini aniqlagan?", "2402 ta", "240 ta", "24 ta", "24 000 ta", "Dunyodagi 2402 ta shahar.")
q(K, "Beruniy hisobiga ko‘ra Yer shari radiusi qancha bo‘lgan?", "6490 km", "6371 km", "119 km", "2402 km", "Beruniy hisobi – 6490 km.")
q(K, "🎯 Beruniy Yer radiusini hisoblashda atigi necha kilometrga adashgan?", "119 km", "6371 km", "1000 km", "19 km", "6490 – 6371 = 119 km. O‘sha davr uchun ulkan yutuq!")
q(K, "Beruniy Yer radiusini nimalar yordamida hisoblagan?", "o‘tkir zehni, kuzatishlar va matematik ifodalar bilan", "sun’iy yo‘ldosh bilan", "kompyuter bilan", "Yerni aylanib chiqib", "Hech qanday sun’iy yo‘ldosh va kompyutersiz hisoblagan.")
q(K, "Mahmud Koshg‘ariy xaritasini qaysi asariga kiritgan?", "«Turkiy so‘zlar lug‘ati»", "«Yerning surati»", "«Xamsa»", "«Kecha va kunduz»", "Ilk rangli xaritalardan birini «Turkiy so‘zlar lug‘ati»ga kiritgan.")
q(K, "Mahmud Koshg‘ariy xaritasida dunyoning markazida qaysi hudud joylashgan?", "Turon", "Chexiya", "Bag‘dod", "Amerika", "Dunyoning markaziga turkiy xalqlar yashagan Turonni joylashtirgan.")
q(K, "🎨 Koshg‘ariy xaritasida tog‘lar qaysi rangda tasvirlangan?", "qizil", "ko‘k", "sariq", "yashil", "Dengiz va daryolar – ko‘k, tog‘lar – qizil, cho‘llar – sariq.")
q(K, "Koshg‘ariy xaritasida cho‘llar qaysi rangda berilgan?", "sariq", "qizil", "ko‘k", "qora", "Cho‘llar sariq rangda tasvirlangan.")
q(K, "Xaritalar necha xil bo‘ladi?", "ikki xil: zamonaviy va tarixiy", "uch xil: katta, o‘rta, kichik", "bir xil", "to‘rt xil: shimol, janub, sharq, g‘arb", "Zamonaviy va tarixiy xaritalar.")
q(K, "Uzoq o‘tmishga «sayohat» qilishga qaysi xarita yordam beradi?", "tarixiy xarita", "zamonaviy xarita", "ob-havo xaritasi", "metro xaritasi", "Tarixiy xarita bobo-buvilarimiz davriga sayohat qildiradi.")
q(K, "Amir Temur davrida davlatimiz hududi shimoldan janubga qayerdan qayergacha yetgan?", "Moskvadan Dehligacha", "Toshkentdan Samarqandgacha", "Bag‘doddan G‘aznagacha", "Chexiyadan Misrgacha", "O‘rta Yer dengizidan Xitoy chegarasigacha, Moskvadan Dehligacha.")
q(K, "Hozirgi O‘zbekistonda nechta viloyat bor?", "12 ta", "14 ta", "10 ta", "15 ta", "12 ta viloyat, Qoraqalpog‘iston Respublikasi va Toshkent shahri.")
q(K, "«Yo‘l yursang, sinab yur, sinab yurmasang, …» maqolini davom ettiring.", "o‘lchab yur", "yugurib yur", "sekin yur", "kulib yur", "Kun maqoli: …sinab yurmasang, o‘lchab yur.")

# 6–7-mavzular. Eng qadimgi odamlar
K = '5m6-7'
q(K, "Yer chamasi qancha yil burun paydo bo‘lgan?", "to‘rt yarim milliard yil burun", "to‘rt yarim million yil burun", "450 ming yil burun", "4500 yil burun", "Yer chamasi to‘rt yarim milliard yil burun paydo bo‘lgan.")
q(K, "«Uquvli odam» (Homo habilis) yashagani qayerda aniqlangan?", "Tanzaniyada (Afrikaning sharqi)", "Farg‘ona vodiysida", "Chexiyada", "Surxondaryoda", "Hozirgi Tanzaniyada 1,5–2,4 million yil ilgari yashagan.")
q(K, "Qadimgi davrdan 1924-yilgacha Markaziy Osiyo qanday atalgan?", "Turon", "Mesopotamiya", "Yevropa", "Afrika", "Turon – qadimgi davrdan 1924-yilgacha Markaziy Osiyoning nomi.")
q(K, "Turon bilan bir xil ma’noda ishlatilgan yana bir atama qaysi?", "Turkiston", "Tanzaniya", "Mesopotamiya", "Xitoy", "Ajdodlarimiz Turkiston atamasini ham qo‘llaganlar.")
q(K, "«Tik yurar odam» suyaklari topilgan Selungur g‘ori qayerda?", "Farg‘ona vodiysida", "Toshkent viloyatida", "Surxondaryo viloyatida", "Samarqand viloyatida", "Selungur g‘ori – Farg‘ona vodiysida.")
q(K, "Selungur g‘orida yashagan odam kamida qancha yil oldin yashagan?", "bir million yil oldin", "ming yil oldin", "10 ming yil oldin", "bir milliard yil oldin", "Kamida bir million yil oldin.")
q(K, "Teshiktosh unguri qaysi viloyatda joylashgan?", "Surxondaryo viloyatida", "Toshkent viloyatida", "Samarqand viloyatida", "Xorazm viloyatida", "Teshiktosh – Surxondaryo viloyatida.")
q(K, "Obirahmat qo‘nalg‘asi qaysi viloyatda?", "Toshkent viloyatida", "Samarqand viloyatida", "Surxondaryo viloyatida", "Andijon viloyatida", "Obirahmat – Toshkent viloyatida.")
q(K, "Odamlarning ilk quroli nimadan yasalgan?", "toshdan", "temirdan", "bronzadan", "misdan", "Odamlarning ilk quroli tosh bo‘lgan.")
q(K, "Olimlar qurollar ashyosiga qarab nechta tarixiy bosqichni belgilaganlar?", "uchta", "ikkita", "to‘rtta", "beshta", "Tosh davri, juzin (bronza) davri va temir davri.")
q(K, "Tarixiy davrlarning to‘g‘ri ketma-ketligini toping.", "tosh → juzin (bronza) → temir", "temir → tosh → bronza", "bronza → tosh → temir", "tosh → temir → bronza", "Avval tosh, so‘ng juzin (bronza), keyin temir davri.")
q(K, "«Juzin» so‘zi bugungi qaysi metall nomiga to‘g‘ri keladi?", "bronza", "oltin", "kumush", "temir", "Juzin – bronza.")
q(K, "Juzin (bronza) qanday hosil qilingan?", "misga qalay qo‘shib", "temirga oltin qo‘shib", "toshni olovda eritib", "kumushga tuz qo‘shib", "Misga qalay qo‘shib, mustahkam juzin hosil qilingan.")
q(K, "Temir davri taxminan qachon boshlangan?", "3000 yil oldin", "30 000 yil oldin", "300 yil oldin", "3 million yil oldin", "Taxminan 3000 yil oldin temir davri boshlangan.")
q(K, "🔥 Insoniyat tarixidagi eng birinchi ulkan burilish nuqtasi nima?", "olovning kashf etilishi", "temirning ixtiro qilinishi", "xaritaning chizilishi", "maktablarning ochilishi", "Eng birinchisi – olovning kashf etilishi.")
q(K, "Odamlar olovni sun’iy tarzda olishni taxminan qachon o‘rganganlar?", "400 000 yil burun", "4000 yil burun", "40 yil burun", "4 milliard yil burun", "400 000 yil burun.")
q(K, "Olov olishning eng qadimgi yo‘sini qaysi?", "toshni toshga urib uchqun chiqarish", "gugurt chaqish", "elektr toki bilan", "quyosh panelidan", "Toshni toshga urib, uchqun bilan xas-xashakni yondirish.")
q(K, "Qadimgi odamlar olovdan qanday foyda ko‘rganlar?", "go‘sht mazali pishgan, yorug‘lik bergan, yirtqichlarni qo‘rqitgan", "olov bilan xat yozishgan", "olovni sotishgan", "olov bilan suv olib kelishgan", "Olov go‘shtni pishiradi, yorug‘lik beradi, yirtqichlarni qo‘rqitadi.")
q(K, "🏹 Zarautsoy suratlariga ko‘ra o‘q-yoy Turonda kamida qachon ixtiro qilingan?", "10 000 yil oldin", "1000 yil oldin", "100 yil oldin", "1 million yil oldin", "Zarautsoy qoyalaridagi suratlar – o‘q-yoy kamida 10 000 yil oldin ixtiro qilingan.")
q(K, "Zarautsoy qoya suratlari qaysi viloyatda?", "Surxondaryo viloyatida", "Farg‘ona vodiysida", "Toshkent viloyatida", "Xorazm viloyatida", "Zarautsoy – Surxondaryo viloyatida.")
q(K, "Yoy va o‘qning ixtiro qilinishi ovchilarga qanday imkon berdi?", "xavfli hayvonlarga yaqinlashmay, uzoqdan ovlash", "hayvonlarni uyda boqish", "baliqni to‘r bilan tutish", "ekin ekish", "Uzoqdan zarba berish va tez o‘ljalarni ovlash imkoni tug‘ildi.")
q(K, "Insonning ilk mashg‘uloti nima bo‘lgan?", "terimchilik", "temirchilik", "savdo-sotiq", "kitob yozish", "Insonning ilk mashg‘uloti – terimchilik.")
q(K, "Bugungi hisoblarga ko‘ra dunyoda qancha kasb va mutaxassislik bor?", "50 000 tagacha", "500 tagacha", "5 tagacha", "5 milliontagacha", "Barcha kasblar soni 50 000 tagacha yetadi.")
q(K, "Nima uchun insoniyat tarixining ilk bosqichi «Tosh davri» deb ataladi?", "qurollarning aksariyati toshdan yasalgani uchun", "odamlar toshdan uy qurgani uchun", "Yer toshdan iborat bo‘lgani uchun", "odamlar tosh yegani uchun", "O‘sha davr qurollarining aksariyati toshdan yasalgan edi.")
q(K, "Mahmud Chag‘miniy nimaga oid ilmiy izlanishlari bilan mashhur?", "atom («bo‘linmas zarracha»)", "xaritalar", "o‘nlik sanoq tizimi", "she’riyat", "«Bo‘linmas zarracha», ya’ni atom haqidagi izlanishlari bilan mashhur.")
q(K, "Mahmud Chag‘miniy qanday halok bo‘lgan?", "1221-yili Chingizxon qo‘shinlariga qarshi Vatanni himoya qilib", "kasallikdan", "dengizda cho‘kib", "sayohat paytida adashib", "1221-yili Ko‘hna Urganch himoyasida qahramonlarcha halok bo‘lgan.")
q(K, "O‘zbek milliy matbuoti va yangicha maktablar asoschisi kim?", "Munavvarqori Abdurashidxonov", "Mahmud Chag‘miniy", "Abu Rayhon Beruniy", "Muhammad Xorazmiy", "Munavvarqori (1878–1931), Toshkentda tug‘ilgan.")
q(K, "Yoshlarning chet elda o‘qishiga yordam beruvchi «Ko‘mak» uyushmasini kim tuzgan?", "Munavvarqori Abdurashidxonov", "Abdulla Avloniy", "Abdulhamid Cho‘lpon", "Amir Temur", "«Ko‘mak» uyushmasini Munavvarqori tuzgan.")
q(K, "«Ish quroling soz bo‘lsa, …» maqolini davom ettiring.", "mashaqqating oz bo‘lar", "pulining ko‘p bo‘lar", "do‘sting ko‘p bo‘lar", "yo‘ling uzoq bo‘lar", "Kun maqoli: Ish quroling soz bo‘lsa, mashaqqating oz bo‘lar.")

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
tops = d['sections']['yangi']['grades']['5']['topics']
for t in tops:
    if t['id'] in T:
        t['questions'] = T[t['id']]
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', {k: len(v) for k, v in T.items()}, sum(len(v) for v in T.values()))
