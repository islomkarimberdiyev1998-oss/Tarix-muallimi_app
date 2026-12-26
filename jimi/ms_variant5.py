"""Milliy sertifikat: 5-variant (35 test + 10 yozma savol x 2 qism = 55 ball).

Foydalanish (repo ildizidan): python3 jimi/ms_variant4.py
questions.json -> sections.milliy.topics ga 'ms-5' qo'shadi (bor bo'lsa, xato beradi).
Savollar ilovadagi darsliklar (eski va yangi, 6–11-sinf) ma'lumotlaridan olingan.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import Topic

R = random.Random(5006)
T = 'Test savollari'
Qs = []


def mc(q, ok, w, e):
    """To'g'ri javob birinchi beriladi; variantlar aralashtiriladi."""
    opts = [ok, *w]
    assert len(set(opts)) == 4, q
    R.shuffle(opts)
    Qs.append({'q': q, 'a': opts, 'c': opts.index(ok), 'e': e, 'cat': T})


# 1–16
mc("Quyidagilardan nomuvofiqlik saqlangan javobni aniqlang.",
   "Qoraxoniylar – Hirot",
   ["Somoniylar – Buxoro", "G‘aznaviylar – G‘azna", "Boburiylar – Agra"],
   "Hirot – Temuriylar (Shohrux, Husayn Boyqaro) poytaxti; Qoraxoniylar Hirotda hukmronlik qilmagan.")
mc("Quyidagi hukmdorlar va ular boshqargan davlatlar mos ravishda berilgan javobni aniqlang.\n"
   "1) Ismoil Somoniy; 2) Mahmud G‘aznaviy; 3) Shohruxbiy; 4) Muhammad Shayboniyxon.\n"
   "a) Qo‘qon xonligi;\nb) Shayboniylar davlati;\nc) Somoniylar davlati;\nd) G‘aznaviylar davlati.",
   "1-c; 2-d; 3-a; 4-b", ["1-d; 2-c; 3-a; 4-b", "1-c; 2-d; 3-b; 4-a", "1-c; 2-a; 3-d; 4-b"],
   "Ismoil – Somoniylar; Mahmud – G‘aznaviylar; Shohruxbiy – Qo‘qon (1709); Shayboniyxon – Shayboniylar.")
mc("Quyidagi voqealar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) milliy valyuta – so‘m muomalaga kiritildi;\n2) O‘zbekiston mustaqilligi e’lon qilindi;\n"
   "3) «Amir Temur yili» e’lon qilindi;\n4) O‘zbekiston Respublikasi Konstitutsiyasi qabul qilindi.",
   "2, 4, 1, 3", ["2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"], "1991 → 1992 → 1994 → 1996.")
mc("Tarixiy shaxsni aniqlang.\nU BMT Bosh kotibi sifatida 2017-yil iyunda O‘zbekistonga tashrif buyurgan, Samarqandda Prezident bilan uchrashgan va Orolbo‘yi hududidagi vaziyat bilan tanishgan.",
   "Antoniu Guterrish", ["Pan Gi Mun", "Kofi Annan", "Butros Butros Gali"], "Antoniu Guterrish (11-sinf, eski darslik).")
mc("Tarixiy tashkilotni aniqlang.\nU 1996-yilda Shanxayda besh davlat rahbarlari sammitida «beshlik» sifatida vujudga kelgan; 2001-yilda O‘zbekiston qo‘shilgach, yangi nom olgan. Shtab-kvartirasi Pekinda.",
   "Shanxay Hamkorlik Tashkiloti", ["Mustaqil Davlatlar Hamdo‘stligi", "Markaziy Osiyo Hamdo‘stligi", "Yevropa Ittifoqi"], "ShHT.")
mc("Quyidagi xalqaro tashkilotlar va ular tuzilgan yillar to‘g‘ri moslashtirilgan javobni toping.\n"
   "I. NATO\nII. Mustaqil Davlatlar Hamdo‘stligi\nIII. Shanxay Hamkorlik Tashkiloti\n\na) 1949;\nb) 1991;\nc) 2001;\nd) 1955.",
   "I-a; II-b; III-c", ["I-d; II-b; III-c", "I-a; II-c; III-b", "I-b; II-a; III-c"],
   "NATO – 1949; MDH – 1991; ShHT – 2001.")
mc("Qadimgi zardushtiylik dinining muqaddas kitobi qanday nomlanadi?",
   "«Avesto»", ["«Vedalar»", "«Tavrot»", "«Qutadg‘u bilig»"], "«Avesto».")
mc("Tarixiy shaxsni aniqlang.\nU Xorazmshoh Muhammadning o‘g‘li bo‘lib, mo‘g‘ul bosqinchilariga qarshi so‘nggi nafasigacha kurashgan, xalqimizning milliy qahramoni.",
   "Jaloliddin Manguberdi", ["Temur Malik", "O‘zlog‘shoh", "Takash"], "Jaloliddin Manguberdi.")
mc("Tarixiy davlatni aniqlang.\nUshbu davlatni 1709-yilda ming urug‘idan Shohruxbiy Farg‘onada tuzgan.",
   "Qo‘qon xonligi", ["Buxoro amirligi", "Xiva xonligi", "Ashtarxoniylar davlati"], "Qo‘qon xonligi.")
mc("1865-yilda Toshkentni bosib olgan rus qo‘shinlariga kim qo‘mondonlik qilgan?",
   "M. Chernyayev", ["K. Kaufman", "M. Skobelev", "D. Romanovskiy"], "General M. Chernyayev.")
mc("«Padarkush» pyesasining muallifi kim?",
   "Mahmudxo‘ja Behbudiy", ["Abdulla Avloniy", "Abdurauf Fitrat", "Munavvar qori Abdurashidxonov"], "Behbudiy – Samarqand jadidlarining yetakchisi.")
mc("1873-yilda Xiva xonligi Rossiya bilan qanday shartnoma imzolab, uning vassaliga aylandi?",
   "Gandimiyon shartnomasi", ["Portsmut shartnomasi", "Brest shartnomasi", "Versal shartnomasi"], "Gandimiyon shartnomasi.")
mc("Afg‘oniston tarixidagi eng birinchi zamonaviy temir yo‘lni qurgan O‘zbekiston uni qaysi yo‘nalishda barpo etdi?",
   "Termiz – Hayraton – Mozori Sharif", ["Termiz – Qobul", "Qarshi – Hirot", "Kushka – Hirot"], "2010-yilda ishga tushirilgan.")
mc("O‘zbekiston–Qozog‘iston davlat chegarasining uzunligi qancha?",
   "2440 km", ["1440 km", "3440 km", "940 km"], "2440 km; 2001-yilda 96 foizi belgilangan.")
mc("1916-yilgi Turkiston xalq qo‘zg‘olonining bevosita sababi nima bo‘lgan?",
   "mardikorlikka safarbar qilish to‘g‘risidagi podsho farmoni",
   ["Turkiston Muxtoriyatining tugatilishi", "Gandimiyon shartnomasining imzolanishi", "Toshkentning bosib olinishi"],
   "Front ortidagi ishlarga mardikor olish farmoni.")
mc("Movarounnahrda arab istilosiga rahbarlik qilgan va 712-yilda Buxoroda birinchi jome masjidini qurdirgan arab sarkardasi kim?",
   "Qutayba ibn Muslim", ["Abu Muslim", "Ziyod ibn Solih", "Nasr ibn Sayyor"], "Qutayba ibn Muslim.")

# 17: xarita
tm = Topic('ms5', 5006)
tm.MAPN('uzb', ['Toshkent', 'Samarqand', 'Qo‘qon', 'Xiva'],
        "1917-yil noyabrda Turkiston Muxtoriyati e’lon qilingan shahar xaritada qaysi raqamda?",
        "3 – Qo‘qon.", ask_idx=2)
m = tm.Q[-1]
m['a'] = sorted(m['a']); m['c'] = m['a'].index('3'); m['cat'] = T; m.pop('t', None)
Qs.append(m)

mc("Tarixiy sana va voqea o‘zaro to‘g‘ri berilgan qatorlarni aniqlang.\n"
   "1. 1992-yil 2-mart – O‘zbekiston BMTga qabul qilindi;\n"
   "2. 1993-yil 29-oktabr – O‘zbekiston YUNESKOga qabul qilindi;\n"
   "3. 1991-yil 8-dekabr – Almatida MDHga asos solindi;\n"
   "4. 2001-yil – O‘zbekiston «Shanxay forumi»ga to‘la huquqli a’zo bo‘ldi.",
   "1, 2, 4", ["1, 3", "2, 3, 4", "1, 2, 3"],
   "1991-yil 8-dekabrda MDHga Minskda asos solingan; Almatida 21-dekabrda 11 davlat qo‘shilgan.")
mc("Jadvalda harflar bilan belgilangan kataklarga quyida berilgan ma’lumotlardan moslarini qo‘yib to‘g‘ri javobni aniqlang.\n"
   "Shaxs – Faoliyati\nAbu Ali ibn Sino – A\nMirzo Ulug‘bek – B\nZahiriddin Muhammad Bobur – C\n\n"
   "1) «Tib qonunlari» asarini yozgan; 2) Samarqandda rasadxona qurdirgan; 3) Panipat jangida g‘alaba qozongan; 4) «Hindiston» asarini yozgan.",
   "A-1; B-2; C-3", ["A-4; B-2; C-3", "A-1; B-3; C-2", "A-2; B-1; C-3"],
   "Ibn Sino – «Tib qonunlari»; Ulug‘bek – rasadxona; Bobur – Panipat (1526). «Hindiston» – Beruniy.")

# 20: Eyler–Venn
tm.VENN("Al-Xorazmiy", "Beruniy",
        [("«Al-jabr val-muqobala» asari muallifi", 1), ("algebra fanining asoschisi", 1),
         ("«Hindiston» asari muallifi", 2), ("«Qadimgi xalqlardan qolgan yodgorliklar» asari muallifi", 2),
         ("Xorazmda tug‘ilgan qomusiy olim", 3)],
        "I – Al-Xorazmiy (a, b); II – Beruniy (c, d); III – umumiy (e).")
v = tm.Q[-1]
ok = v['a'][0]; R.shuffle(v['a']); v['c'] = v['a'].index(ok); v['cat'] = T; v.pop('t', None)
v['q'] = v['q'].replace('Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.',
                        'Quyida berilgan ma’lumotlarni tahlil qilib Eyler–Venn diagrammasiga mos keladigan javobni aniqlang.')
Qs.append(v)

# 21–32
mc("Fransiyada Bastiliya qal’asi qachon egallangan?",
   "1789-yil 14-iyulda", ["1793-yil 21-yanvarda", "1799-yil 9-noyabrda", "1776-yil 4-iyulda"], "1789-yil 14-iyul – Fransuz inqilobi boshlandi.")
mc("AQSH Mustaqillik deklaratsiyasining muallifi kim?",
   "Tomas Jefferson", ["Jorj Vashington", "Benjamin Franklin", "Avraam Linkoln"], "Tomas Jefferson.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Qutayba ibn Muslim Buxoroda jome masjidini qurdirdi; 2) mo‘g‘ullar Xorazmshohlar davlatiga bostirib kirdi; "
   "3) Amir Temur hokimiyatni qo‘lga oldi; 4) Qo‘qon xonligi tashkil topdi; 5) Toshkent rus qo‘shinlari tomonidan bosib olindi.",
   "a-1; b-5", ["a-2; b-5", "a-1; b-4", "a-2; b-4"], "712 → 1219 → 1370 → 1709 → 1865.")
mc("Rim papasi tomonidan 800-yilda imperator deb e’lon qilingan franklar qiroli kim?",
   "Karl Buyuk", ["Xlodvig", "Karl Martell", "Oton I"], "Karl Buyuk.")
mc("Mil. avv. 44-yilda fitnachilar tomonidan o‘ldirilgan Rim hukmdori kim?",
   "Yuliy Sezar", ["Oktavian Avgust", "Mark Antoniy", "Neron"], "Yuliy Sezar.")
mc("Quyidagi voqealardan 1914-yilda (a) va 1989-yilda (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Birinchi jahon urushi boshlandi; 2) Berlin devori qulatildi; 3) NATO tuzildi; 4) Ikkinchi jahon urushi tugadi.",
   "a-1; b-2", ["a-1; b-3", "a-4; b-2", "a-3; b-2"], "1914 – Birinchi jahon urushi; 1989 – Berlin devori.")
mc("Birinchi jahon urushining boshlanishiga bahona bo‘lgan suiqasd qaysi shaharda sodir bo‘lgan?",
   "Sarayevoda", ["Venada", "Berlinda", "Belgradda"], "Sarayevoda Frans Ferdinand o‘ldirildi.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Amir Temur 1402-yilda Anqara jangida Usmonli sultonini asirga oldi.\n"
   "II. Mirzo Ulug‘bek rasadxonasi Buxoroda qurilgan.\n"
   "III. Bobur 1526-yilda Panipat jangida g‘alaba qozondi.",
   "I – to‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri",
   ["I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri", "I – noto‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri"],
   "Ulug‘bek rasadxonasi Samarqandda qurilgan.")
mc("Asarlar va ularning mualliflari to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. «Zafarnoma»\n2. «Xamsa»\n3. «Boburnoma»\n4. «Shajarayi turk»\n\n"
   "a) Sharafiddin Ali Yazdiy; b) Alisher Navoiy; c) Zahiriddin Muhammad Bobur; d) Abulg‘ozi Bahodirxon; e) Mirzo Ulug‘bek.",
   "1-a; 2-b; 3-c; 4-d", ["1-e; 2-b; 3-c; 4-d", "1-a; 2-c; 3-b; 4-d", "1-a; 2-b; 3-c; 4-e"],
   "«Zafarnoma» – Yazdiy; «Xamsa» – Navoiy; «Boburnoma» – Bobur; «Shajarayi turk» – Abulg‘ozi.")
mc("Chizmada nomi keltirilgan shaxslar va ularga tegishli ma’lumotlar to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. Spitamen\n2. Muqanna\n3. Mahmud Torobiy\n\n"
   "a) Aleksandr Makedonskiyga qarshi kurashgan so‘g‘d sarkardasi;\nb) «oq kiyimlilar» qo‘zg‘oloni rahbari;\nc) 1238-yilda Buxoroda qo‘zg‘olon ko‘targan g‘alvirchi;\n"
   "d) Xo‘jand hokimi;\ne) Abbosiylar targ‘ibotchisi;\nf) Xorazmshoh.",
   "1-a; 2-b; 3-c", ["1-d; 2-b; 3-c", "1-a; 2-e; 3-c", "1-a; 2-b; 3-f"],
   "Spitamen – so‘g‘d sarkardasi; Muqanna – «oq kiyimlilar»; Mahmud Torobiy – 1238-yil.")
mc("Shayboniylar davlatining poytaxti 1533-yilda qaysi shahardan Buxoroga ko‘chirilgan?",
   "Samarqanddan", ["Toshkentdan", "Hirotdan", "Qarshidan"], "1533-yilda poytaxt Samarqanddan Buxoroga ko‘chirildi.")
mc("Berlin devori qachon qulatilgan?",
   "1989-yil noyabrda", ["1961-yil avgustda", "1990-yil oktabrda", "1991-yil dekabrda"], "1989-yil noyabr.")

# 33–35: umumiy A–F variantlar (aralashtirilmaydi)
AF = ["Bastiliya qal’asi egallandi.", "Karl Buyuk imperator deb e’lon qilindi.", "Toshkent rus qo‘shinlari tomonidan bosib olindi.",
      "O‘zbekiston BMTga qabul qilindi.", "Amir Temur hokimiyatni qo‘lga oldi.", "Birinchi jahon urushi boshlandi."]
H = "33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.\n"
for q, c, e in [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 1, "Karl Buyuk – 800-yil."),
                ("Qaysi voqea Fransuz inqilobining boshlanishi bo‘lgan?", 0, "Bastiliya – 1789-yil 14-iyul."),
                ("Berilgan voqealardan qaysi biri eng keyin sodir bo‘lgan?", 3, "O‘zbekiston BMTga – 1992-yil 2-mart.")]:
    Qs.append({'q': H + q, 'a': AF, 'c': c, 'e': e, 'cat': T})

W = 'Yozma savollar'


def wq(q, a, b):
    Qs.append({'q': q, 'cat': W, 'w': [{'l': 'a', 'q': a[0], 'ok': a[1]}, {'l': 'b', 'q': b[0], 'ok': b[1]}]})


wq("Mil. avv. 329-yilda Aleksandr Makedonskiy qo‘shinlari O‘rta Osiyoga bostirib kirdi.",
   ("Makedonskiy Sirdaryo bo‘yida barpo ettirgan «Chekka Aleksandriya» shahrini yozing.", ["Aleksandriya Esxata", "Aleksandriya Esxata (Xo‘jand)", "Esxata"]),
   ("Makedonskiy qaysi davlat qiroli edi?", ["Makedoniya"]))
wq("Somoniylar davlati IX–X asrlarda Movarounnahr va Xurosonda hukmronlik qildi.",
   ("Buxoroni poytaxt qilib, davlatni yagona markazga birlashtirgan somoniy amirni yozing.", ["Ismoil Somoniy", "Ismoil"]),
   ("999-yilda Buxoroni egallab, Somoniylar davlatiga barham bergan sulolani yozing.", ["Qoraxoniylar"]))
wq("1402-yil 20-iyulda Anqara yaqinida yirik jang bo‘lib o‘tdi.",
   ("Ushbu jangda Amir Temur asirga olgan Usmonli sultonini yozing.", ["Boyazid I", "Boyazid", "Yildirim Boyazid", "Boyazid Yildirim"]),
   ("Amir Temur 1405-yilda Xitoyga yurish chog‘ida vafot etgan shaharni yozing.", ["O‘tror", "Otror"]))
wq("Mirzo Ulug‘bek Samarqandda ilm-fan markazini yaratdi.",
   ("Ulug‘bekning yulduzlar jadvali yozilgan astronomik asarini yozing.", ["Ziji jadidi Ko‘ragoniy", "Ziji Ko‘ragoniy", "Ziji Ulug‘bek", "Zij"]),
   ("Samarqanddagi Ulug‘bek madrasasi joylashgan mashhur maydonni yozing.", ["Registon"]))
wq("Zahiriddin Muhammad Bobur 1526-yilda Hindistonda yangi davlatga asos soldi.",
   ("Bobur tug‘ilgan shaharni yozing.", ["Andijon"]),
   ("Bobur asos solgan davlat tarixda qanday nom bilan mashhur?", ["Boburiylar", "Boburiylar davlati", "Boburiylar imperiyasi"]))
wq("XX asr boshida Turkistonda jadidchilik harakati keng yoyildi.",
   ("Mahmudxo‘ja Behbudiy chiqargan «Oyina» jurnali nashr etilgan shaharni yozing.", ["Samarqand"]),
   ("Turkiston Muxtoriyati e’lon qilingan yilni yozing. (raqamda)", ["1917"]))
wq("1789-yilda Fransiyada inqilob boshlandi.",
   ("1799-yilda davlat to‘ntarishi orqali hokimiyatni egallagan generalni yozing.", ["Napoleon Bonapart", "Napoleon", "Napoleon Bonaparte"]),
   ("Inqilob davrida qatl etilgan Fransiya qirolini yozing.", ["Lyudovik XVI", "Lyudovik 16", "Lyudovik"]))
wq("1914-yilda Birinchi jahon urushi boshlandi.",
   ("Sarayevoda o‘ldirilgan Avstriya-Vengriya taxt vorisini yozing.", ["Frans Ferdinand", "Frans Ferdinant"]),
   ("1919-yilda Germaniya bilan imzolangan tinchlik shartnomasi qaysi saroy nomi bilan atalgan?", ["Versal"]))
wq("1945-yil 24-oktabrda Birlashgan Millatlar Tashkiloti tuzildi.",
   ("BMT Nizomi imzolangan AQSH shahrini yozing.", ["San-Fransisko", "San Fransisko"]),
   ("BMT shtab-kvartirasi joylashgan shaharni yozing.", ["Nyu-York", "Nyu York"]))
wq("1991-yil 31-avgustda O‘zbekiston mustaqilligi e’lon qilindi.",
   ("O‘zbekiston Respublikasi Davlat bayrog‘i qabul qilingan yilni yozing. (raqamda)", ["1991"]),
   ("O‘zbekiston Respublikasi Davlat madhiyasi so‘zlari muallifini yozing.", ["Abdulla Oripov", "Oripov"]))

assert len(Qs) == 45 and sum(1 for q in Qs if 'w' in q) == 10
REPO = os.path.dirname(HERE)
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
tops = d['sections']['milliy']['topics']
assert all(t['id'] != 'ms-5' for t in tops), 'ms-5 allaqachon bor'
tops.append({'id': 'ms-5', 'title': '5-variant', 'exam': 1, 'ms': 1, 'min': 90, 'questions': Qs})
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', len(Qs))
