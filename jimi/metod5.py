"""Tarix fani metodik qo'llanmasi: 5-sinf «Tarixdan hikoyalar» (metodik tavsiya, 2025; 1–11-mavzular).

QOIDA: savollar faqat metodik tavsiya matnidan (BU QIZIQ, qo‘shimcha ma’lumotlar) tuziladi;
darslik testlari (questions.json, 5-sinf) bilan ustma-ust tushganlari olib tashlangan.
Foydalanish (repo ildizidan): python3 jimi/metod5.py
questions.json -> sections.metodik.grades['5'].topics ni qayta yozadi.
Savol formati: {q, a:[to'g'ri, ...], c:0, e}.
"""
import json
import os

B = {1: [], 2: [], 3: [], 4: []}
TITLES = {
    1: "1-qism. O‘zbek davlati tarixi, Samarqand, Davlat bayrog‘i (1–3-mavzular)",
    2: "2-qism. Buxoro, Xorazm va Quyi Amudaryo, Navoiy (4–6-mavzular)",
    3: "3-qism. Konstitutsiya, Davlat madhiyasi, Qashqadaryo (7–9-mavzular)",
    4: "4-qism. Surxondaryo, Jizzax va Sirdaryo (10–11-mavzular)",
}


def q(n, s, ok, w1, w2, w3, e):
    a = [ok, w1, w2, w3]
    assert len(set(a)) == 4, s
    B[n].append({'q': s, 'a': a, 'c': 0, 'e': e})


# ===== 1-qism =====
q(1, "Ilk davlatlar qachon va qayerda paydo bo‘lgan?", "5 ming yil avval Mesopotamiyada", "3 ming yil avval Misrda", "2 ming yil avval Xitoyda", "10 ming yil avval Hindistonda", "Mesopotamiya (hozirgi Iroq) – Shumer davlati.")
q(1, "Mesopotamiyada vujudga kelgan ilk qadimiy davlat qanday atalgan?", "Shumer", "Bobil", "Ossuriya", "Urartu", "Shumer davlati.")
q(1, "Metodik tavsiyaga ko‘ra dunyoda nechta xalqning mustaqil davlati bor?", "193 ta", "7000 ta", "50 ta", "300 ta", "7000 ga yaqin xalqdan faqat 193 tasining davlati bor.")
q(1, "Dunyoda taxminan nechta xalq yashaydi?", "7000 ga yaqin", "193", "700", "70 000", "7000 ga yaqin xalq.")
q(1, "O‘zbekistonning yer maydoni qancha?", "448 978 kv. km", "193 000 kv. km", "1 000 000 kv. km", "38 000 kv. km", "448 978 kvadrat kilometr.")
q(1, "Konstitutsiyaning qaysi moddasida «Xalq davlat hokimiyatining birdan-bir manbaidir» deyilgan?", "7-moddasida", "1-moddasida", "26-moddasida", "50-moddasida", "7-modda.")
q(1, "Hokimiyat uch tarmoqqa bo‘linsa jamiyatda adolat qaror topadi degan fransuz faylasufi kim?", "Sharl Monteske", "Volter", "Russo", "Dekart", "Sharl Monteske.")
q(1, "O‘zbekistonda davlat hokimiyati qaysi tarmoqlarga bo‘linadi?", "qonun chiqaruvchi, ijro etuvchi va sud", "harbiy, diniy va fuqarolik", "markaziy, viloyat va tuman", "xalq, Prezident va hukumat", "Ularning uyg‘un ishlashini Prezident ta’minlaydi.")
q(1, "O‘zbekiston hududida ilk davlatlar qachon paydo bo‘lgan?", "bundan 3–4 ming yil avval", "bundan 500 yil avval", "bundan 10 ming yil avval", "bundan 1000 yil avval", "3–4 ming yil avval.")
q(1, "Narshaxiyning yozishicha, Buxoro shahrini kim qurgan?", "Alp Er To‘nga (Afrosiyob)", "Amir Temur", "Ismoil Somoniy", "Kir II", "Alp Er To‘nga – fors manbalarida Afrosiyob.")
q(1, "«Alp Er To‘nga» nomi qanday ma’noni bildiradi?", "«yo‘lbarsday kuchli»", "«oq bo‘ri»", "«dono hukmdor»", "«temir qo‘l»", "«Yo‘lbarsday kuchli».")
q(1, "Tarixda o‘z nomini qoldirgan ilk o‘zbek malikasi sifatida kim e’tirof etiladi?", "Tomir xotun (To‘maris)", "Bibixonim", "Nodirabegim", "Gavharshodbegim", "Mil. avv. VI asrda yashagan.")
q(1, "Samarqand viloyati qachon tashkil etilgan?", "1938-yil 15-yanvarda", "1941-yil 6-martda", "1943-yil 20-yanvarda", "1982-yil 20-aprelda", "1938-yil 15-yanvar.")
q(1, "Shohi Zinda nomi qanday tarjima qilinadi?", "«Tirik shoh»", "«Ko‘k gumbaz»", "«Oq saroy»", "«Qumli joy»", "Shohi Zinda – «Tirik shoh».")
q(1, "Samarqand tarixi necha yildan ortiq deb hisoblanadi?", "2700", "2500", "1200", "5000", "2700 yildan ortiq.")
q(1, "Antik davr manbalarida Samarqand qanday atalgan?", "Marakanda", "Numijkat", "Faxira", "Dizak", "Marakanda – «Samarakanda»ning yunoncha shakli bo‘lishi mumkin.")
q(1, "Ayrim yevropalik olimlar «Samar» so‘zini sanskritdagi qaysi so‘zga yaqin deydi?", "«Samaria» – «yig‘ilish, yig‘in»", "«vixara» – «ibodat maskani»", "«dizak» – «qal’a»", "«surx» – «qizil»", "«Samaria» – yig‘ilish.")
q(1, "Sharqdagi mashhur maqolni davom ettiring: «G‘arbda Rim, Sharqda ...»", "Samarqand", "Buxoro", "Bag‘dod", "Xiva", "«G‘arbda Rim, Sharqda Samarqand».")
q(1, "Samarqand qachon YUNESKOning Butunjahon merosi ro‘yxatiga kiritilgan?", "2001-yilda", "1991-yilda", "1997-yilda", "2010-yilda", "«Madaniyatlar chorrahasi» nomi bilan.")
q(1, "Samarqand YUNESKO ro‘yxatiga qaysi nom ostida kiritilgan?", "«Madaniyatlar chorrahasi»", "«Ochiq osmon ostidagi muzey»", "«Islom dinining gumbazi»", "«Sharq gavhari»", "«Madaniyatlar chorrahasi».")
q(1, "Amir Temur qachon Movarounnahr hukmdori deb e’lon qilingan?", "1370-yilda", "1336-yilda", "1405-yilda", "1424-yilda", "1370-yil.")
q(1, "Ulug‘bek rasadxonasi qachon qurilgan?", "1424–1428-yillarda", "1370–1375-yillarda", "1417–1420-yillarda", "1501–1505-yillarda", "1424–1428.")
q(1, "Ulug‘bek rasadxonasining ilmiy dasturi necha yilga mo‘ljallangan edi?", "kamida 30 yilga", "5 yilga", "100 yilga", "12 yilga", "Saturnning Quyosh atrofida aylanish davriga teng.")
q(1, "Ulug‘bek rasadxonasining bosh olimi etib kim tayinlangan?", "Ali Qushchi", "Qozizoda Rumiy", "Jamshid Koshiy", "Abu Rayhon Beruniy", "Ali Qushchi (1403-yilda tug‘ilgan).")
q(1, "Sherdor va Tillakori madrasalari nomi bilan bog‘liq hukmdor kim?", "Yalangto‘sh Bahodir", "Mirzo Ulug‘bek", "Abdullaxon II", "Amir Temur", "Yalangto‘sh Bahodir (1576–1656).")
q(1, "Imom al-Buxoriy qayerda dafn etilgan?", "Chelakdagi Xartang qishlog‘ida", "Buxoroda", "Shahrisabzda", "Termizda", "Xartang qishlog‘i.")
q(1, "Imom al-Buxoriy maqbarasi qaysi yildan obodonlashtirila boshlangan?", "1974-yildan", "1991-yildan", "1938-yildan", "2001-yildan", "Tavalludining 1200 yilligi munosabati bilan.")
q(1, "Ilk bayroqlar nimadan yasalgan?", "hayvon terisi yoki qush patidan", "ipak matodan", "metalldan", "qog‘ozdan", "Qadimgi ovchilar va jangchilar yasagan.")
q(1, "Matodan tayyorlangan birinchi bayroqlar kimlarda paydo bo‘lgan?", "xitoyliklar va hindlarda", "rimliklar va yunonlarda", "misrliklar va forslarda", "arablar va turklarda", "Xitoyda mil. avv. 1100-yillarda.")
q(1, "«Temur tuzuklari»ga ko‘ra jangda mardlik ko‘rsatgan amirlarga nimalar in’om qilingan?", "tug‘ va nog‘ora", "oltin va kumush", "yer va suv", "ot va qilich", "Davlat timsollari – tug‘ va nog‘ora.")
q(1, "Davlat bayrog‘imizdagi moviy rang nimaning ramzi?", "mangu osmon va obihayot", "muqaddas tinchlik", "tabiatning yangilanishi", "hayotiy qudrat", "Oq – tinchlik, yashil – tabiat, qizil chiziqlar – hayotiy qudrat.")
q(1, "Davlat bayrog‘imizdagi yashil rang nimaning ramzi?", "tabiatning yangilanishi", "mangu osmon", "muqaddas tinchlik", "mustaqillik", "Yashil – navqironlik, umid va shodmonlik timsoli.")
q(1, "Bayrog‘imizdagi yarim oy tasviri nimaning ramzi?", "tarixiy an’analar va mustaqillik", "Quyosh va yorug‘lik", "12 oylik yil", "tabiat boyligi", "Navqiron yarim oy – mustaqillik ramzi.")
q(1, "Davlat bayrog‘imizda nechta yulduz tasvirlangan?", "12 ta", "7 ta", "14 ta", "9 ta", "12 yulduz – qadimgi yilnomamizga aloqador.")
# ===== 2-qism =====
q(2, "Buxoro viloyati qachon tashkil etilgan?", "1938-yil 15-yanvarda", "1982-yil 20-aprelda", "1941-yil 6-martda", "1943-yil 20-yanvarda", "1938-yil 15-yanvar.")
q(2, "Buxoroning yoshi necha yil deb belgilangan?", "2500", "2700", "3000", "1100", "2500 yil.")
q(2, "Aleksandr kelganda Buxoroda nechtadan ortiq karvonsaroy bo‘lgan?", "oltmishdan ortiq", "o‘ndan ortiq", "yuzdan ortiq", "beshdan ortiq", "Ark qal’asi va 60 dan ortiq karvonsaroy.")
q(2, "Buxoro qaysi sulola davrida davlat poytaxtiga aylangan?", "Somoniylar (IX asr)", "Temuriylar", "Shayboniylar", "Qoraxoniylar", "IX asrda Somoniylar.")
q(2, "Narshaxiyga ko‘ra «Buxoro» so‘zi qaysi so‘zdan kelib chiqqan?", "sanskritdagi «vixara» – «qal’a, ibodat maskani»", "so‘g‘dcha «dizak» – «qal’a»", "turkiy «buqa»", "forscha «bahor»", "«Vixara».")
q(2, "Qadimda Buxoro yana qanday nomlar bilan yuritilgan?", "Numijkat va Faxira", "Marakanda va Afrosiyob", "Kat va Urganch", "Nautaka va Kesh", "Numijkat va Faxira.")
q(2, "G‘ijduvondagi Ulug‘bek madrasasi qachon qurib bitkazilgan?", "1417-yilda", "1424-yilda", "1370-yilda", "1501-yilda", "1417-yil.")
q(2, "Buxoro ko‘pincha qanday ataladi?", "«ochiq osmon ostidagi muzey»", "«Madaniyatlar chorrahasi»", "«Yerosti oltin xazinasi»", "«qal’ali joy»", "«Ochiq osmon ostidagi muzey».")
q(2, "Quyidagilardan qaysi biri Buxorodagi «yetti pir»dan biri?", "Bahouddin Naqshband", "Najmiddin Kubro", "Hakim Termiziy", "Qosim Shayx Azizon", "Yetti pirning oxirgisi – Bahouddin Naqshband.")
q(2, "Imom Buxoriyning mashhur asari qaysi?", "«Al-jome’ as-sahih»", "«Tib qonunlari»", "«Hindiston»", "«Al-jabr va al-muqobala»", "Imom Buxoriy (810–870) – hadis ilmining sultoni.")
q(2, "Ibn Sino qayerda tug‘ilgan?", "Buxoro yaqinidagi Afshona qishlog‘ida", "Kat shahrida", "Xartang qishlog‘ida", "Ko‘hna Urganchda", "Afshona qishlog‘i.")
q(2, "XX asr boshidagi jadidchilik harakati yetakchilaridan bo‘lgan buxorolik kim?", "Abdurauf Fitrat", "Narshaxiy", "Abdulla Oripov", "Hamid Olimjon", "Abdurauf Fitrat (1886–1938).")
q(2, "XV asrda buxorolik sarroflar nechtadan ortiq davlat pullarini almashtirgan?", "20 dan ortiq", "5 dan ortiq", "100 dan ortiq", "2 dan ortiq", "Sarrof – pul almashtiruvchi.")
q(2, "Xorazm davlati qachon tashkil etilgan?", "mil. avv. VIII asrda", "mil. avv. II asrda", "XII asrda", "IX asrda", "Markaziy Osiyodagi eng qadimiy davlatlardan biri.")
q(2, "«Xorazm» so‘zi ilk bor qaysi manbada tilga olingan?", "«Avesto»da", "«Temur tuzuklari»da", "«Hindiston»da", "«Tarixi Buxoro»da", "«Avesto».")
q(2, "Qadimgi xorazm tilidan «Xorazm» so‘zi qanday tarjima qilinadi?", "«pastlikdagi yer» yoki «oziq-ovqatli yer»", "«qal’ali joy»", "«yo‘lbarsday kuchli»", "«qizil daryo»", "Serhosil o‘lka ekanini bildiradi.")
q(2, "Olimlar «Avesto»ning vatani deb qaysi hududni hisoblaydi?", "Xorazmni", "Samarqandni", "Farg‘onani", "Termizni", "Joy nomlariga asoslanib – Xorazm.")
q(2, "Xiva shahrida nechta madrasa mavjud?", "64 ta", "12 ta", "100 ta", "7 ta", "Eng yirigi – Muhammad Aminxon madrasasi.")
q(2, "Xivadagi eng yirik va chiroyli madrasani kim qurdirgan?", "Muhammad Aminxon", "Abdullaxon II", "Yalangto‘sh Bahodir", "Mirzo Ulug‘bek", "Muhammad Aminxon madrasasi.")
q(2, "Muhammad Aminxon madrasasi devorlarining qalinligi qancha?", "1,5 metr", "0,5 metr", "5 metr", "15 metr", "1,5 metrga yetadi.")
q(2, "Xiva shahri nomi nima bilan bog‘liq?", "Xivaq (Xeyvaq) qudug‘i nomi bilan", "Xiva xoni nomi bilan", "Xiva daryosi nomi bilan", "«Avesto» xudosi nomi bilan", "Xivaq qudug‘i.")
q(2, "Arxeologik topilmalarga ko‘ra Xiva qachon bunyod etilgan?", "mil. avv. V asrda", "IX asrda", "mil. avv. II asrda", "XV asrda", "Mil. avv. V asr.")
q(2, "Xorazmshohlar davlati qaysi hukmdor davrida gullab-yashnagan?", "Alauddin Muhammad II", "Jaloliddin Manguberdi", "Muhammad Aminxon", "Ismoil Somoniy", "XIII asr boshlarida.")
q(2, "Jaloliddin Manguberdining eng mashhur janglaridan biri qaysi daryo bo‘yida bo‘lgan?", "Sind daryosi", "Sirdaryo", "Zarafshon", "Murg‘ob", "Sind daryosi bo‘yidagi jang.")
q(2, "«Algoritm» so‘zi qaysi olim nomidan olingan?", "Muhammad al-Xorazmiy", "Abu Rayhon Beruniy", "Ali Qushchi", "Ibn Sino", "Xorazmiy.")
q(2, "Kubroviya tariqatining asoschisi kim?", "Najmiddin Kubro", "Bahouddin Naqshband", "Hakim Termiziy", "Abduxoliq G‘ijduvoniy", "Najmiddin Kubro (1145–1221).")
q(2, "Navoiy viloyati qachon tashkil etilgan?", "1982-yil 20-aprelda", "1938-yil 15-yanvarda", "1941-yil 6-martda", "1958-yilda", "1982-yil 20-aprel.")
q(2, "Qaysi viloyat «O‘zbekistonning yerosti oltin xazinasi» deb ataladi?", "Navoiy viloyati", "Buxoro viloyati", "Jizzax viloyati", "Xorazm viloyati", "Muruntov, Zarafshon, Uchquduq konlari.")
q(2, "Navoiy viloyatidagi eng yirik konlar qaysilar?", "Muruntov, Zarafshon, Uchquduq", "Olmaliq, Angren, Ohangaron", "Sho‘rtan, Muborak, G‘azli", "Chorvoq, Xonbandi, Nurota", "Oltin, uran va boshqa metallar qazib olinadi.")
q(2, "Nurotadagi qal’a kim davrida qurilgan deb hisoblanadi?", "Aleksandr Makedonskiy davrida", "Amir Temur davrida", "Somoniylar davrida", "Shayboniylar davrida", "Mil. avv. IV asr.")
q(2, "Raboti Malik nima?", "IX–XII asrlarda Ipak yo‘lida qurilgan karvonsaroy", "madrasa", "maqbara", "qal’a", "Yonida Malik sardobasi bor.")
q(2, "Sardoba nima?", "suvni to‘plab saqlash uchun qurilgan bino", "karvonsaroy", "minora", "bozor", "Sardoba – suv saqlash inshooti.")
q(2, "Karmanada dafn etilgan mashhur avliyo kim?", "Qosim Shayx Azizon", "Bahouddin Naqshband", "Najmiddin Kubro", "Hakim Termiziy", "Qosimshayx maqbarasi.")
q(2, "Navoiy kon-metallurgiya kombinati qachon tashkil etilgan?", "1958-yilda", "1982-yilda", "1991-yilda", "1938-yilda", "1958-yil.")
# ===== 3-qism =====
q(3, "«Kanon» so‘zi qadimgi yunon tilida nimani bildirgan?", "«o‘lchov tayoqchasi», «me’yor», «qoida»", "«tuzilish», «asos»", "«millat qo‘shig‘i»", "«qal’a»", "Keyinchalik «qonun» ma’nosini olgan.")
q(3, "«Konstitutsiya» so‘zi qaysi tildan olingan?", "lotincha «constitutio»", "yunoncha «kanon»", "arabcha «qonun»", "forscha «dastur»", "Ma’nosi – «tuzilish», «asos», «bunyod».")
q(3, "Amir Temur ishlab chiqqan davlat boshqaruvi va adolat qonunlari majmuasi qaysi asar?", "«Temur tuzuklari»", "«Qutadg‘u bilig»", "«Avesto»", "«Boburnoma»", "«Temur tuzuklari».")
q(3, "Konstitutsiya loyihasi ustida komissiya qaysi yillarda ishlagan?", "1990–1992-yillarda", "1991–1993-yillarda", "1989–1990-yillarda", "2020–2023-yillarda", "1990–1992.")
q(3, "O‘zbekiston Konstitutsiyasi yangi tahrirda qachon qabul qilingan?", "2023-yil 30-aprelda referendum orqali", "2017-yil 8-dekabrda", "2021-yil 24-oktyabrda", "2016-yil 4-dekabrda", "2023-yil 30-aprel.")
q(3, "Konstitutsiyaning qaysi moddasida «Insonning sha’ni va qadr-qimmati daxlsizdir» deyilgan?", "26-moddasida", "50-moddasida", "61-moddasida", "7-moddasida", "26-modda.")
q(3, "Konstitutsiyaning qaysi moddasida «Har kim ta’lim olish huquqiga ega» deyilgan?", "50-moddasida", "26-moddasida", "64-moddasida", "80-moddasida", "50-modda.")
q(3, "Vatanni himoya qilish har bir fuqaroning burchi ekani Konstitutsiyaning qaysi moddasida?", "64-moddasida", "61-moddasida", "50-moddasida", "7-moddasida", "64-modda.")
q(3, "Voyaga yetgan farzandlarning ota-onaga g‘amxo‘rlik qilish majburiyati qaysi moddada?", "80-moddasida", "64-moddasida", "26-moddasida", "61-moddasida", "80-modda.")
q(3, "Tarixiy, madaniy va tabiiy merosni asrash fuqarolar burchi ekani qaysi moddada?", "61-moddasida", "80-moddasida", "50-moddasida", "26-moddasida", "61-modda.")
q(3, "Dunyodagi eng qisqa madhiyalardan biri qaysi davlatniki?", "Yaponiya (4 satr)", "Gretsiya", "Ispaniya", "Fransiya", "Yaponiya madhiyasi – atigi 4 satr.")
q(3, "Qaysi davlat madhiyasi eng uzuni – 158 banddan iborat?", "Gretsiya", "Yaponiya", "Ispaniya", "Angliya", "Odatda faqat 2 bandi kuylanadi.")
q(3, "Qaysi davlatning madhiyasi so‘zsiz – faqat musiqadan iborat?", "Ispaniya", "Yaponiya", "Gretsiya", "Italiya", "Ispaniya madhiyasi so‘zsiz.")
q(3, "Qashqadaryo viloyati qachon tashkil etilgan?", "1943-yil 20-yanvarda", "1938-yil 15-yanvarda", "1941-yil 6-martda", "1982-yil 20-aprelda", "1943-yil 20-yanvar.")
q(3, "«Qashqadaryo» nomi qanday ma’nolarni anglatadi?", "«qumda yo‘qolayotgan daryo», «shaffof va toza daryo»", "«qizil daryo»", "«katta daryo», «suv daryosi»", "«qal’ali daryo»", "Bir necha mazmun bor.")
q(3, "Qarshi va Shahrisabz shaharlarining yoshi taxminan qancha?", "2700 yil", "2500 yil", "1000 yil", "5000 yil", "Taxminan 2700 yil.")
q(3, "Sangirtepa yodgorligi qaysi daryo bo‘yida joylashgan?", "Sho‘rob daryosi", "Zarafshon", "Surxondaryo", "Sirdaryo", "Qashqadaryo o‘rta oqimida.")
q(3, "Sangirtepada necha metrlik madaniy qatlam ochilgan?", "6,85 metr", "3 metr", "70 metr", "1,5 metr", "4 ta qurilish davri aniqlangan.")
q(3, "Sangirtepaning ilk shakllangan davri qachon?", "mil. avv. IX–VIII asrlar", "mil. avv. II asr", "VII–IX asrlar", "X–XI asrlar", "Mil. avv. IX–VIII asrlar.")
q(3, "Uzunqir yodgorligi qaysi tumanda joylashgan?", "Kitob tumanida", "Koson tumanida", "Zomin tumanida", "Forish tumanida", "Mil. avv. VII–VI asrlarda 70 gektar maydonni egallagan.")
q(3, "Zahhoki Moron qayerda joylashgan?", "Qarshi shahri temir yo‘l stansiyasi yaqinida", "Shahrisabzda", "Kitobda", "Termizda", "Qadimiy qal’a-shahar xarobasi.")
q(3, "Zahhoki Moron shahri qachon butunlay vayron bo‘lgan?", "562–564-yillarda", "1220-yilda", "mil. avv. 329-yilda", "1370-yilda", "Turk–sosoniy ittifoqi va eftaliylar urushida.")
q(3, "Shahrisabzdagi Oqsaroyni kim qurdirgan?", "Amir Temur", "Husayn Boyqaro", "Abdullaxon", "Ulug‘bek", "Oqsaroy – Amir Temur saroyi.")
q(3, "Amir Temur qayerda tug‘ilgan?", "Shahrisabz (Xo‘jailg‘or qishlog‘i)", "Samarqand", "Qarshi", "Buxoro", "1336-yil, hozirgi Yakkabog‘ tumani.")
q(3, "Amir Temurning mashhur so‘zi qaysi?", "«Kuch – adolatdadir»", "«Davlati bor elning savlati bor»", "«Ilm – najot»", "«Hamma narsa oqadi»", "«Kuch – adolatdadir».")
q(3, "Abdulla Oripov qaysi tumanda tug‘ilgan?", "Koson tumanida", "Kitob tumanida", "Zomin tumanida", "Xovos tumanida", "Koson tumani.")
q(3, "«Men nechun sevaman O‘zbekistonni?» she’ri muallifi kim?", "Abdulla Oripov", "Hamid Olimjon", "To‘ra Sulaymon", "Halima Xudoyberdiyeva", "Abdulla Oripov.")
# ===== 4-qism =====
q(4, "Surxondaryo viloyati qachon tashkil etilgan?", "1941-yil 6-martda", "1943-yil 20-yanvarda", "1938-yil 15-yanvarda", "1982-yil 20-aprelda", "1941-yil 6-mart.")
q(4, "Surxondaryo nomi nimaga bog‘liq?", "qizg‘ish (surx) tuproq qo‘shilib suv rangi qizarishiga", "daryo bo‘yidagi Surxon qishlog‘iga", "Surxon ismli hukmdorga", "qum ostida yo‘qolishiga", "Surx – qizil rang.")
q(4, "«Al-Jome as-sahih» (Sunan) asari bilan mashhur termizlik muhaddis kim?", "Abu Iso Termiziy", "Hakim Termiziy", "Xoja Samandar Termiziy", "Imom Buxoriy", "Abu Iso Termiziy.")
q(4, "Inson ruhiyati, axloq va tasavvuf haqida fikr bildirgan, Surxondaryoning ma’naviy timsoli kim?", "Hakim Termiziy", "Abu Iso Termiziy", "Najmiddin Kubro", "Qosim Shayx", "Hakim Termiziy.")
q(4, "Surxondaryodagi obida qaysi?", "Sulton Saodat majmuasi", "Oqsaroy", "Raboti Malik", "Xonbandi", "Sulton Saodat, Jarqo‘rg‘on minorasi va boshqalar.")
q(4, "«Jizzax» so‘zi qaysi so‘zdan olingan?", "so‘g‘dcha «Dizak» – «qal’a, mustahkam joy»", "sanskritcha «vixara»", "forscha «jiz» – «issiq»", "turkiy «jiy» – «yig‘in»", "«Dizak» – qal’ali joy.")
q(4, "Qadimda Jizzax qaysi tarixiy voha tarkibiga kirgan?", "Ustrushona", "Baqtriya", "Xorazm", "Marg‘iyona", "Ustrushona.")
q(4, "Qaliyatepa qaysi asrlarda yirik madaniy markaz bo‘lgan?", "IX–XII asrlarda", "mil. avv. II asrda", "XVII–XVIII asrlarda", "VII–IX asrlarda", "Jizzax shahrining janubida.")
q(4, "Jizzaxdagi Amir Temur darvozasi qachon bunyod etilgan?", "XIX asr oxirida", "XIV asrda", "XVI asrda", "XX asr o‘rtasida", "XIX asr oxiri.")
q(4, "Xonbandi qanday inshoot?", "X–XI asrlarda qurilgan to‘g‘on (suv ombori)", "karvonsaroy", "madrasa", "qal’a", "Forish tumanida; YUNESKO himoyasida.")
q(4, "1916-yilgi Jizzax qo‘zg‘olonini kim boshqargan?", "Abdurahmon Jevachi", "Sharof Rashidov", "Hamid Olimjon", "Abdurauf Fitrat", "Abdurahmon Jevachi.")
q(4, "1916-yilgi Jizzax qo‘zg‘oloniga nima sabab bo‘lgan?", "o‘zbek yigitlarini majburiy harbiy xizmatga olish farmoni", "soliqlarning oshirilishi", "suv taqsimoti", "madrasalarning yopilishi", "Rossiya imperiyasi farmoni.")
q(4, "Hamid Olimjon qayerda tug‘ilgan?", "Zomin tumanida", "Koson tumanida", "Xovos tumanida", "Jomboy qishlog‘ida", "Hamid Olimjon (1909–1944).")
q(4, "«Zangiota», «Oltin vodiydan shovqinlar» asarlari muallifi kim?", "Hamid Olimjon", "Sharof Rashidov", "Abdulla Oripov", "To‘ra Sulaymon", "O‘zbek romantik she’riyati asoschisi.")
q(4, "«Bo‘rondan kuchli» romani muallifi kim?", "Sharof Rashidov", "Hamid Olimjon", "Abdulla Qodiriy", "Abdulla Oripov", "Sharof Rashidov (1917–1983).")
q(4, "Jizzax davlat pedagogika universiteti kimning nomi bilan ataladi?", "Sharof Rashidov", "Hamid Olimjon", "Abdurahmon Jevachi", "Halima Xudoyberdiyeva", "Sharof Rashidov.")
q(4, "Tarixiy manbalarda Sirdaryo qanday nom bilan ham tilga olingan?", "Yaksart", "Oks", "Politimet", "Margus", "Yaksart – yunon va fors tarixchilari nomi.")
q(4, "«Sirdaryo» nomi qanday ma’noga ega?", "«suv daryosi» yoki «katta daryo»", "«qizil daryo»", "«sirli daryo»", "«qumda yo‘qolgan daryo»", "«Sir» – oqim, suv yo‘li.")
q(4, "Xovostepa qadimgi qaysi madaniyatga mansub?", "So‘g‘d madaniyatiga", "Xorazm madaniyatiga", "Baqtriya madaniyatiga", "Kushon madaniyatiga", "So‘g‘d madaniyati.")
q(4, "Qiziltepa arxeologik yodgorligi qaysi asrlarga oid?", "VII–IX asrlarga", "mil. avv. IX–VIII asrlarga", "XVII–XVIII asrlarga", "X–XI asrlarga", "Qal’a va qabriston qoldiqlari.")
q(4, "Nurtepa yodgorligi qaysi shahar yaqinida joylashgan?", "Guliston", "Jizzax", "Yangiyer", "Shirin", "Guliston yaqinida.")
q(4, "Yog‘ochli sardoba qachon bunyod etilgan?", "XVII–XVIII asrlarda", "X–XI asrlarda", "IX–XII asrlarda", "XIX asr oxirida", "XVII–XVIII asrlar.")
q(4, "1950–1960-yillarda Sirdaryo viloyatida qaysi yangi shaharlar barpo etilgan?", "Guliston, Shirin, Yangiyer", "Navoiy, Zarafshon, Uchquduq", "Qarshi, Shahrisabz, Kitob", "Termiz, Denov, Sherobod", "Cho‘l yerlari o‘zlashtirilgan.")
q(4, "To‘ra Sulaymon qayerda tug‘ilgan?", "Sirdaryo viloyatining Xovos tumanida", "Zomin tumanida", "Boyovut tumanida", "Koson tumanida", "To‘ra Sulaymon (1934–2005).")
q(4, "«To‘marisning aytgani» she’riy to‘plami muallifi kim?", "Halima Xudoyberdiyeva", "To‘ra Sulaymon", "Zulfiya", "Abdulla Oripov", "Halima Xudoyberdiyeva (1947–2018), Boyovut tumani.")


def main():
    T = [('m5q%d' % n, TITLES[n], B[n]) for n in sorted(B)]
    allq = [x['q'] for _, _, L in T for x in L]
    dup = {x for x in allq if allq.count(x) > 1}
    assert not dup, dup
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    f = os.path.join(repo, 'questions.json')
    d = json.load(open(f, encoding='utf-8'))
    d['sections']['metodik']['grades']['5']['topics'] = [{'id': i, 'title': t, 'questions': L} for i, t, L in T]
    open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
    print('ok', [len(L) for _, _, L in T], sum(len(L) for _, _, L in T))


if __name__ == '__main__':
    main()
