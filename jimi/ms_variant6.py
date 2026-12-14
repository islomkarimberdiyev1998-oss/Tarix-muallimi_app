"""Milliy sertifikat: 6-variant (35 test + 10 yozma savol x 2 qism = 55 ball).

Foydalanish (repo ildizidan): python3 jimi/ms_variant6.py
questions.json -> sections.milliy.topics ga 'ms-6' qo'shadi (bor bo'lsa, almashtiradi).
Savollar darsliklar (6–11-sinf) ma'lumotlaridan olingan.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import Topic

R = random.Random(6006)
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
   "Kushonlar – Buxoro",
   ["Ahamoniylar – Persepol", "Somoniylar – Buxoro", "Temuriylar – Samarqand"],
   "Kushon podsholigining markazlari Baqtriya va Shimoliy Hindistonda bo‘lgan; Buxoro ularning poytaxti bo‘lmagan.")
mc("Quyidagi hukmdorlar va ular boshqargan davlatlar mos ravishda berilgan javobni aniqlang.\n"
   "1) Kanishka; 2) Ismoil Somoniy; 3) Abdullaxon II; 4) Muhammad Rahimbiy.\n"
   "a) Shayboniylar davlati;\nb) Kushon podsholigi;\nc) Buxoro amirligi (mang‘itlar);\nd) Somoniylar davlati.",
   "1-b; 2-d; 3-a; 4-c", ["1-d; 2-b; 3-a; 4-c", "1-b; 2-d; 3-c; 4-a", "1-b; 2-a; 3-d; 4-c"],
   "Kanishka – Kushonlar; Ismoil – Somoniylar; Abdullaxon II – Shayboniylar; Muhammad Rahimbiy – mang‘itlar.")
mc("Quyidagi voqealar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) Talas jangi;\n2) Qutayba ibn Muslimning Movarounnahrga yurishlarining boshlanishi;\n"
   "3) Muqanna qo‘zg‘oloni;\n4) Somoniylar davlatining tashkil topishi.",
   "2, 1, 3, 4", ["1, 2, 3, 4", "2, 3, 1, 4", "2, 1, 4, 3"], "705 → 751 → 776 → IX asr (875).")
mc("Tarixiy shaxsni aniqlang.\nU 1220-yilda Xo‘jand mudofaasiga boshchilik qilgan, Sirdaryodagi orolda mo‘g‘ullarga uzoq vaqt qarshilik ko‘rsatgan.",
   "Temur Malik", ["Jaloliddin Manguberdi", "G‘oyirxon", "Mahmud Torobiy"], "Temur Malik – Xo‘jand himoyachisi.")
mc("Tarixiy davlatni aniqlang.\nUnga 1501-yilda Ardabillik shayxlar avlodi Ismoil asos solgan; poytaxti keyinchalik Isfahonga ko‘chirilgan.",
   "Safaviylar davlati", ["Usmoniylar imperiyasi", "Boburiylar davlati", "Shayboniylar davlati"], "Safaviylar – Eron (1501–1736).")
mc("«Boburnoma» asarining muallifi kim?",
   "Zahiriddin Muhammad Bobur", ["Gulbadanbegim", "Mirzo Haydar", "Hofiz Tanish Buxoriy"], "Bobur – «Boburnoma».")
mc("Qadimgi Yunonistonda miloddan avvalgi 490-yilda bo‘lgan, yunonlar forslarni yenggan jang qaysi?",
   "Marafon jangi", ["Fermopil jangi", "Salamin jangi", "Gavgamela jangi"], "Marafon – mil. avv. 490-yil.")
mc("«Qonunlar ruhi haqida» asarida hokimiyatlar bo‘linishi g‘oyasini ilgari surgan ma’rifatparvar kim?",
   "Sharl Monteskye", ["Volter", "Jan-Jak Russo", "Jon Lokk"], "Monteskye.")
mc("Qo‘qon xonligi qaysi yili Rossiya imperiyasi tomonidan tugatilgan?",
   "1876-yilda", ["1865-yilda", "1868-yilda", "1873-yilda"], "1876-yil – Farg‘ona viloyati tuzildi.")
mc("Turkiston muxtoriyati hukumatiga dastlab kim boshchilik qilgan?",
   "Muhammadjon Tinishboyev", ["Mustafo Cho‘qay", "Fayzulla Xo‘jayev", "Munavvar qori"], "Dastlab Tinishboyev, keyin Mustafo Cho‘qay.")
mc("1924-yilda O‘zbekiston SSR tashkil topganda uning poytaxti qaysi shahar bo‘lgan?",
   "Samarqand", ["Toshkent", "Buxoro", "Qo‘qon"], "1924–1930-yillarda poytaxt Samarqand bo‘lgan.")
mc("Ikkinchi jahon urushi yillarida 14 nafar yetim bolani asrab olgan toshkentlik oila boshlig‘i kim?",
   "Shoahmad Shomahmudov", ["Sobir Rahimov", "Usmon Yusupov", "Hamid Olimjon"], "Shomahmudovlar oilasi.")
mc("O‘zbekiston Respublikasi Qurolli Kuchlari qachon tashkil etilgan?",
   "1992-yil 14-yanvarda", ["1991-yil 31-avgustda", "1992-yil 2-martda", "1993-yil 9-mayda"], "14-yanvar – Vatan himoyachilari kuni.")
mc("Yangi tahrirdagi O‘zbekiston Respublikasi Konstitutsiyasi qachon referendumda qabul qilingan?",
   "2023-yil 30-aprelda", ["2022-yil 8-dekabrda", "2021-yil 24-oktabrda", "2023-yil 1-sentabrda"], "2023-yil 30-aprel.")
mc("Tarixiy tashkilotni aniqlang.\nU 1949-yilda AQSH va G‘arbiy Yevropa davlatlari tomonidan harbiy-siyosiy ittifoq sifatida tuzilgan, shtab-kvartirasi Bryusselda.",
   "NATO", ["Varshava Shartnomasi Tashkiloti", "Yevropa Ittifoqi", "Millatlar Ligasi"], "NATO – 1949-yil.")
mc("Germaniya imperiyasi 1871-yilda qayerda e’lon qilingan?",
   "Versal saroyida", ["Berlin shahar hokimiyatida", "Vena saroyida", "Potsdamda"], "Fransiyaning Versal saroyida.")

# 17: xarita
tm = Topic('ms6', 6006)
tm.MAPN('uzb', ['Toshkent', 'Samarqand', 'Qo‘qon', 'Xiva'],
        "1598-yildan Xiva xonligining poytaxti bo‘lgan shahar xaritada qaysi raqamda?",
        "4 – Xiva.", ask_idx=3)
m = tm.Q[-1]
m['a'] = sorted(m['a']); m['c'] = m['a'].index('4'); m['cat'] = T; m.pop('t', None)
Qs.append(m)

mc("Tarixiy sana va voqea o‘zaro to‘g‘ri berilgan qatorlarni aniqlang.\n"
   "1. 1865-yil – Toshkent rus qo‘shinlari tomonidan egallandi;\n"
   "2. 1873-yil – Gandimiyon shartnomasi imzolandi;\n"
   "3. 1868-yil – Qo‘qon xonligi tugatildi;\n"
   "4. 1898-yil – Andijon qo‘zg‘oloni bo‘ldi.",
   "1, 2, 4", ["1, 3", "2, 3, 4", "1, 2, 3"],
   "Qo‘qon xonligi 1876-yilda tugatilgan; 1868-yilda Samarqand egallangan.")
mc("Jadvalda harflar bilan belgilangan kataklarga quyida berilgan ma’lumotlardan moslarini qo‘yib to‘g‘ri javobni aniqlang.\n"
   "Shaxs – Faoliyati\nAbu Rayhon Beruniy – A\nAhmad al-Farg‘oniy – B\nAbu Nasr Forobiy – C\n\n"
   "1) «Hindiston» asarini yozgan; 2) Nil daryosidagi suv o‘lchagich (miqyos) qurilishiga rahbarlik qilgan; "
   "3) «Fozil odamlar shahri» asarini yozgan; 4) «Tib qonunlari» asarini yozgan.",
   "A-1; B-2; C-3", ["A-4; B-2; C-3", "A-1; B-3; C-2", "A-2; B-1; C-3"],
   "Beruniy – «Hindiston»; Farg‘oniy – Nilometr (861); Forobiy – «Fozil odamlar shahri».")

# 20: Eyler–Venn
tm.VENN("Amir Temur", "Bobur",
        [("1370-yilda Balx qurultoyida oliy hukmdor deb e’lon qilingan", 1), ("1402-yilda Anqara jangida g‘alaba qozongan", 1),
         ("1526-yilda Panipat jangida g‘alaba qozongan", 2), ("«Boburnoma» asari muallifi", 2),
         ("Temuriylar sulolasiga mansub hukmdor", 3)],
        "I – Amir Temur (a, b); II – Bobur (c, d); III – umumiy (e).")
v = tm.Q[-1]
ok = v['a'][0]; R.shuffle(v['a']); v['c'] = v['a'].index(ok); v['cat'] = T; v.pop('t', None)
v['q'] = v['q'].replace('Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.',
                        'Quyida berilgan ma’lumotlarni tahlil qilib Eyler–Venn diagrammasiga mos keladigan javobni aniqlang.')
Qs.append(v)

# 21–32
mc("Rossiyada krepostnoylik huquqi qaysi yili bekor qilingan?",
   "1861-yilda", ["1812-yilda", "1825-yilda", "1905-yilda"], "1861-yil – Aleksandr II islohoti.")
mc("AQSHda qullikni bekor qilgan va fuqarolar urushi yillarida prezident bo‘lgan shaxs kim?",
   "Avraam Linkoln", ["Jorj Vashington", "Tomas Jefferson", "Franklin Ruzvelt"], "Avraam Linkoln.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Ismoil Somoniy Buxoroni poytaxt qildi; 2) Amir Temur Anqara jangida g‘alaba qozondi; "
   "3) Shayboniyxon Samarqandni egalladi; 4) Mang‘itlar hokimiyatni egalladi; 5) Turkiston general-gubernatorligi tuzildi.",
   "a-1; b-5", ["a-2; b-5", "a-1; b-4", "a-3; b-5"], "IX–X asr → 1402 → 1500 → 1756 → 1867.")
mc("Meydzi islohotlari qaysi mamlakatda o‘tkazilgan?",
   "Yaponiyada", ["Xitoyda", "Koreyada", "Turkiyada"], "1868-yildan Yaponiyada.")
mc("Milodiy 476-yilda qaysi davlat qulagan?",
   "G‘arbiy Rim imperiyasi", ["Vizantiya imperiyasi", "Franklar davlati", "Sosoniylar davlati"], "476-yil – G‘arbiy Rim imperiyasining qulashi.")
mc("Quyidagi voqealardan 1939-yilda (a) va 1991-yilda (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Ikkinchi jahon urushi boshlandi; 2) SSSR parchalandi; 3) BMT tuzildi; 4) Berlin devori qurildi.",
   "a-1; b-2", ["a-1; b-3", "a-4; b-2", "a-3; b-2"], "1939 – Ikkinchi jahon urushi; 1991 – SSSR parchalandi.")
mc("Ikkinchi jahon urushi davrida ittifoqchi davlatlar rahbarlarining 1945-yil fevraldagi konferensiyasi qayerda o‘tgan?",
   "Yaltada", ["Tehronda", "Potsdamda", "Myunxenda"], "Qrimdagi Yalta shahrida.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Mirzo Ulug‘bek 1428-yilda pul islohoti o‘tkazgan.\n"
   "II. Muhammad Shayboniyxon 1510-yilda Marv yaqinidagi jangda halok bo‘lgan.\n"
   "III. Qo‘qon xonligiga Abulxayrxon asos solgan.",
   "I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri",
   ["I – to‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri", "I – noto‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri"],
   "Qo‘qon xonligiga 1709-yilda Shohruxbiy asos solgan.")
mc("Asarlar va ularning mualliflari to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. «Qutadg‘u bilig»\n2. «Devonu lug‘otit turk»\n3. «Tarixi Narshaxiy»\n4. «Shajarayi turk»\n\n"
   "a) Yusuf Xos Hojib; b) Mahmud Koshg‘ariy; c) Abu Bakr Narshaxiy; d) Abulg‘ozi Bahodirxon; e) Ahmad Yugnakiy.",
   "1-a; 2-b; 3-c; 4-d", ["1-e; 2-b; 3-c; 4-d", "1-b; 2-a; 3-c; 4-d", "1-a; 2-b; 3-c; 4-e"],
   "«Qutadg‘u bilig» – Yusuf Xos Hojib; «Devonu lug‘otit turk» – Koshg‘ariy; «Buxoro tarixi» – Narshaxiy; «Shajarayi turk» – Abulg‘ozi.")
mc("Chizmada nomi keltirilgan shaxslar va ularga tegishli ma’lumotlar to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. Mahmudxo‘ja Behbudiy\n2. Abdulla Avloniy\n3. Munavvar qori Abdurashidxonov\n\n"
   "a) «Padarkush» dramasini yozgan;\nb) «Turkiy guliston yoxud axloq» asarini yozgan;\nc) «Sadoi Turkiston» gazetasi muharriri;\n"
   "d) «O‘tkan kunlar» romanini yozgan;\ne) Buxoro amiri;\nf) Turkiston general-gubernatori.",
   "1-a; 2-b; 3-c", ["1-d; 2-b; 3-c", "1-a; 2-d; 3-c", "1-a; 2-b; 3-f"],
   "Behbudiy – «Padarkush»; Avloniy – «Turkiy guliston»; Munavvar qori – «Sadoi Turkiston».")
mc("1219-yilda mo‘g‘ullar qamal qilgan, hokimi G‘oyirxon bo‘lgan shahar qaysi?",
   "O‘tror", ["Buxoro", "Samarqand", "Xo‘jand"], "O‘tror – mo‘g‘ul bosqinining ilk qurboni.")
mc("Berlin devori qachon qurilgan?",
   "1961-yil avgustda", ["1949-yil mayda", "1989-yil noyabrda", "1953-yil iyunda"], "1961-yil 13-avgust.")

# 33–35: umumiy A–F variantlar (aralashtirilmaydi)
AF = ["Talas jangi bo‘ldi.", "O‘zbekiston Konstitutsiyasi qabul qilindi.", "Samarqand rus qo‘shinlari tomonidan egallandi.",
      "Spitamen qo‘zg‘oloni boshlandi.", "Germaniya imperiyasi e’lon qilindi.", "Amir Temur Anqara jangida g‘alaba qozondi."]
H = "33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.\n"
for q, c, e in [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 3, "Spitamen qo‘zg‘oloni – mil. avv. 329-yil."),
                ("Qaysi voqea arablar va Xitoy qo‘shinlari o‘rtasida bo‘lgan?", 0, "Talas jangi – 751-yil."),
                ("Berilgan voqealardan qaysi biri eng keyin sodir bo‘lgan?", 1, "Konstitutsiya – 1992-yil 8-dekabr.")]:
    Qs.append({'q': H + q, 'a': AF, 'c': c, 'e': e, 'cat': T})

W = 'Yozma savollar'


def wq(q, a, b):
    Qs.append({'q': q, 'cat': W, 'w': [{'l': 'a', 'q': a[0], 'ok': a[1]}, {'l': 'b', 'q': b[0], 'ok': b[1]}]})


wq("Mil. avv. VI asrda Ahamoniylar davlati O‘rta Osiyo hududlarini bosib olishga harakat qildi.",
   ("Massagetlar bilan jangda halok bo‘lgan Ahamoniylar shohini yozing.", ["Kir II", "Kir", "Kir 2"]),
   ("Massagetlar malikasining ismini yozing.", ["To‘maris", "Tomiris"]))
wq("VIII asr boshida arablar Movarounnahrni bosib ola boshladi.",
   ("Movarounnahrni bosib olgan arab sarkardasini yozing.", ["Qutayba ibn Muslim", "Qutayba"]),
   ("751-yilda arablar va Xitoy qo‘shinlari o‘rtasida bo‘lgan jang nomini yozing.", ["Talas", "Talas jangi"]))
wq("XV asrda Samarqand ilm-fan markaziga aylandi.",
   ("Samarqandda rasadxona qurdirgan temuriy hukmdorni yozing.", ["Mirzo Ulug‘bek", "Ulug‘bek", "Ulugbek"]),
   ("Navoiyning besh dostondan iborat mashhur asarini yozing.", ["Xamsa"]))
wq("1709-yilda Farg‘ona vodiysida yangi xonlik tashkil topdi.",
   ("Ushbu xonlikka asos solgan shaxsni yozing.", ["Shohruxbiy", "Shohrux"]),
   ("Ushbu xonlik qaysi yili Rossiya imperiyasi tomonidan tugatilgan? (raqamda)", ["1876"]))
wq("1867-yilda Turkiston general-gubernatorligi tashkil etildi.",
   ("Turkistonning birinchi general-gubernatorini yozing.", ["Kaufman", "fon Kaufman", "K. P. fon Kaufman"]),
   ("General-gubernatorlik markazi bo‘lgan shaharni yozing.", ["Toshkent"]))
wq("1898-yilda Farg‘ona vodiysida chor hukumatiga qarshi qo‘zg‘olon ko‘tarildi.",
   ("Qo‘zg‘olon rahbarining laqabini yozing.", ["Dukchi eshon", "Dukchi ishon", "Dukchi"]),
   ("Qo‘zg‘olon bo‘lib o‘tgan shaharni yozing.", ["Andijon"]))
wq("1914-yilda Birinchi jahon urushi boshlandi.",
   ("Urushda Germaniya va Avstriya-Vengriyaga qarshi kurashgan harbiy-siyosiy blokni yozing.", ["Antanta"]),
   ("Rossiyada 1917-yil oktabrda hokimiyatni egallagan partiyani yozing.", ["bolsheviklar", "bolshevik", "bolsheviklar partiyasi"]))
wq("1941–1945-yillarda Ikkinchi jahon urushida o‘zbekistonliklar jasorat ko‘rsatdi.",
   ("O‘zbek xalqidan chiqqan birinchi generalni yozing.", ["Sobir Rahimov", "Rahimov"]),
   ("Fashistlar Germaniyasi taslim bo‘lgan yilni yozing. (raqamda)", ["1945"]))
wq("1991-yil 31-avgustda O‘zbekiston mustaqilligi e’lon qilindi.",
   ("O‘zbekiston BMTga a’zo bo‘lgan yilni yozing. (raqamda)", ["1992"]),
   ("Milliy valyuta so‘m muomalaga kiritilgan yilni yozing. (raqamda)", ["1994"]))
wq("2001-yilda Shanxay hamkorlik tashkiloti tuzildi.",
   ("ShHT Mintaqaviy aksilterror tuzilmasi joylashgan shaharni yozing.", ["Toshkent"]),
   ("2022-yil sentabrda ShHT sammiti o‘tkazilgan O‘zbekiston shahrini yozing.", ["Samarqand"]))

assert len(Qs) == 45 and sum(1 for q in Qs if 'w' in q) == 10
REPO = os.path.dirname(HERE)
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
tops = d['sections']['milliy']['topics']
t = {'id': 'ms-6', 'title': '6-variant', 'exam': 1, 'ms': 1, 'min': 90, 'questions': Qs}
i = next((k for k, x in enumerate(tops) if x['id'] == 'ms-6'), None)
if i is None:
    tops.append(t)
else:
    tops[i] = t
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', len(Qs))
