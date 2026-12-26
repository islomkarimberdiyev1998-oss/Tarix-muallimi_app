"""Milliy sertifikat: 3-variant (35 test + 10 yozma savol x 2 qism = 55 ball).

Foydalanish (repo ildizidan): python3 jimi/ms_variant3.py
questions.json -> sections.milliy.topics ga 'ms-3' qo'shadi (bor bo'lsa, xato beradi).
Savollar ilovadagi darsliklar (eski va yangi, 6–11-sinf) ma'lumotlaridan olingan.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import Topic

R = random.Random(3003)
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
   "Abulg‘oziy Bahodirxon – Qo‘qon xoni",
   ["Muhammad Rahimxon II – Xiva xoni", "Boqi Muhammad – ashtarxoniylar sulolasi vakili", "Said Olimxon – Buxoroning so‘nggi amiri"],
   "Abulg‘oziy Bahodirxon – Xiva xoni.")
mc("Quyidagi hukmdorlar va ularga oid voqealar mos ravishda berilgan javobni aniqlang.\n"
   "1) Zahiriddin Muhammad Bobur; 2) Shayboniyxon; 3) Abdullaxon II; 4) Boqi Muhammad.\n"
   "a) 1601-yilda Buxoro taxtini egallagan;\nb) 1526-yilda Panipat jangida g‘alaba qozongan;\n"
   "c) 1510-yilda Marv yaqinidagi jangda halok bo‘lgan;\nd) 1583-yilda rasman xon deb e’lon qilingan.",
   "1-b; 2-c; 3-d; 4-a", ["1-c; 2-b; 3-d; 4-a", "1-b; 2-c; 3-a; 4-d", "1-b; 2-d; 3-c; 4-a"],
   "Bobur – Panipat (1526); Shayboniyxon – Marv (1510); Abdullaxon II – 1583; Boqi Muhammad – 1601.")
mc("1526-yil 21-aprelda Panipat jangida Bobur kimning qo‘shinini tor-mor keltirdi?",
   "Sulton Ibrohim Lodiy", ["Rano Sango", "Sherxon Sur", "Shoh Ismoil Safaviy"], "Dehli sultoni Ibrohim Lodiy.")
mc("Quyidagi tarixiy voqealar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) Mang‘itlar sulolasi Buxoroda hokimiyatga keldi;\n2) Ashtarxoniylar hokimiyatni egalladi;\n"
   "3) Gandimiyon shartnomasi imzolandi;\n4) Nodirshoh Buxoroga yurish boshladi.",
   "2, 4, 1, 3", ["4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"], "1601 → 1740 → 1756 → 1873.")
mc("Quyida berilgan atamalar va ularning izohi to‘g‘ri moslashtirilgan javobni toping.\n"
   "I. Avesto\nII. Ossuariy\nIII. Ahura Mazda\n\na) zardushtiylikdagi ezgulik xudosi;\nb) zardushtiylikning muqaddas kitobi;\n"
   "c) marhum suyaklari solinadigan sopol idish;\nd) olovxona – ibodatxona.",
   "I-b; II-c; III-a", ["I-a; II-c; III-b", "I-b; II-d; III-a", "I-c; II-b; III-a"],
   "Avesto – muqaddas kitob; ossuariy – suyakdon; Ahura Mazda – ezgulik xudosi.")
mc("Quyida berilgan shaxslar va ular haqidagi ma’lumotlar to‘g‘ri moslashtirilgan javobni toping.\n"
   "I. Diodot\nII. Kanishka\nIII. Vima Kadfiz\n\na) davrida hukmdor nomi ko‘rsatilgan tangalar zarb qilina boshlagan;\n"
   "b) o‘zini podsho deb e’lon qilgan Baqtriya hukmdori;\nc) davrida poytaxt Peshovarga ko‘chirilgan;\nd) mil. avv. 312-yilda Bobil hukmdori bo‘lgan.",
   "I-b; II-c; III-a", ["I-d; II-c; III-a", "I-b; II-a; III-c", "I-c; II-b; III-d"],
   "Diodot – Yunon-Baqtriya; Kanishka – Peshovar; Vima Kadfiz – tangalar.")
mc("Tarixiy shaxsni aniqlang.\nU o‘zini imperator deb e’lon qilgan, Vaterloo jangida mag‘lub bo‘lgan va "
   "1821-yilda Avliyo Yelena orolida vafot etgan.",
   "Napoleon Bonapart", ["Lyudovik XVI", "Maksimilian Robespyer", "Lyudovik XVIII"], "Napoleon Bonapart.")
mc("Tarixiy shaxsni aniqlang.\nU «Padarkush» pyesasining muallifi, Samarqanddagi jadidchilik harakatining yetakchisi bo‘lgan.",
   "Mahmudxo‘ja Behbudiy", ["Munavvarqori Abdurashidxonov", "Abdulla Avloniy", "Abdurauf Fitrat"], "Mahmudxo‘ja Behbudiy.")
mc("Tarixiy shaxsni aniqlang.\nU 1428-yilda Sibir g‘arbidagi Tura shahrini bosib olib poytaxtga aylantirgan, "
   "1446-yilda poytaxtini Sig‘noqqa ko‘chirgan.",
   "Abulxayrxon", ["Shayboniyxon", "To‘xtamishxon", "Abdullaxon II"], "Abulxayrxon.")
mc("Tarixiy shaxsni aniqlang.\nU 1581–1583-yillarda Sibir xoni Kuchumxonga qarshi kurashgan kazaklarga boshchilik qilgan.",
   "Yermak", ["Stepan Razin", "Yemelyan Pugachyov", "Ivan IV"], "Yermak.")
mc("Quyida berilgan davlatlardan qaysilari Birinchi jahon urushida Antanta tarkibida bo‘lgan?\n"
   "1) Angliya; 2) Germaniya; 3) Fransiya; 4) Rossiya; 5) Avstriya-Vengriya",
   "1, 3, 4", ["1, 2, 4", "2, 3, 5", "2, 4, 5"], "Antanta – Angliya, Fransiya, Rossiya; Germaniya va Avstriya-Vengriya – Uchlar ittifoqi.")
mc("Kushon podsholigi qaysi hukmdor davrida taraqqiyot cho‘qqisiga erishgan?",
   "Kanishka", ["Kudzula Kadfiz", "Vima Kadfiz", "Diodot"], "Kanishka davrida.")
mc("Quyida berilgan ma’lumotlardan qaysi biri Buxoro amirligi tarixiga oid?",
   "1868-yil 23-iyunda imzolangan shartnoma bilan Rossiya protektoratiga aylantirilgan",
   ["1873-yil 12-avgustda Gandimiyon shartnomasini imzolagan", "Abulg‘oziy Bahodirxon davrida Buxoro atroflarini talagan",
    "Muhammad Hakimxon to‘ra «Muntaxab ut-tavorix» asarida o‘z xonligi tarixini yozgan"],
   "Gandimiyon – Xiva xonligi; Abulg‘oziy – Xiva xoni; Muhammad Hakimxon to‘ra – Qo‘qon.")
mc("1916-yilgi Jizzax qo‘zg‘olonchilarining umumiy rahbari kim bo‘lgan?",
   "Nazirxo‘ja eshon", ["Madaminbek", "Abdurauf Fitrat", "Munavvarqori Abdurashidxonov"], "Nazirxo‘ja eshon (Abdurahmon jevachi bilan).")
mc("Turkiston Muxtoriyati qachon tashkil topgan?",
   "1917-yil 27-noyabrda", ["1917-yil 25-oktabrda", "1918-yil 19-fevralda", "1918-yil 30-aprelda"], "1917-yil 27-noyabr.")
mc("Quyidagi janglar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) Marafon jangi;\n2) Kann jangi;\n3) Xeroniya jangi;\n4) Salamin jangi.",
   "1, 4, 3, 2", ["1, 4, 2, 3", "4, 1, 3, 2", "1, 3, 4, 2"], "Mil. avv. 490 → 480 → 338 → 216.")

# 17: xarita
tm = Topic('ms3', 3003)
tm.MAPN('ca', ['Toshkent', 'Samarqand', 'Xiva', 'Qo‘qon'],
        "1876-yilda tugatilgan xonlikning poytaxti xaritada qaysi raqamda?",
        "Qo‘qon – Qo‘qon xonligi poytaxti; xonlik 1876-yilda tugatilgan.", ask_idx=3)
m = tm.Q[-1]
m['a'] = sorted(m['a']); m['c'] = m['a'].index('4'); m['cat'] = T; m.pop('t', None)
Qs.append(m)

mc("Tarixiy voqea va uning natijasi o‘zaro mos berilgan qatorlarni aniqlang.\n"
   "1. Panipat jangi (1526) – Hindistonda Boburiylar davlatiga asos solindi;\n"
   "2. Marv yaqinidagi jang (1510) – Shayboniyxon Xurosonni egalladi;\n"
   "3. Kulikovo jangi (1380) – knyaz Dmitriy Donskoy deb ataldi, Moskva nufuzi oshdi;\n"
   "4. Gandimiyon shartnomasi (1873) – Xiva xonligi tugatildi.",
   "1, 3", ["2, 4", "1, 2", "3, 4"],
   "Marv yaqinida Shayboniyxon halok bo‘lgan, Xurosonni shoh Ismoil egallagan; 1873-yildan Xiva xonligi Rossiyaga qaram bo‘lgan.")
mc("Jadvalda harflar bilan belgilangan kataklarga quyida berilgan ma’lumotlardan moslarini qo‘yib to‘g‘ri javobni aniqlang.\n"
   "Muallif – Asari\nMirzo Muhammad Haydar – A\nMuhammad Solih – B\nMuhammad Hakimxon to‘ra – C\n\n"
   "1) «Shayboniynoma»; 2) «Muntaxab ut-tavorix»; 3) «Tarixi Rashidiy»; 4) «Boburnoma».",
   "A-3; B-1; C-2", ["A-1; B-3; C-2", "A-3; B-4; C-2", "A-4; B-1; C-3"],
   "Tarixi Rashidiy – M. Haydar; Shayboniynoma – M. Solih; Muntaxab ut-tavorix – Muhammad Hakimxon to‘ra.")

# 20: Eyler–Venn
tm.VENN("Buxoro amirligi", "Xiva xonligi",
        [("mang‘itlar sulolasi hukmronlik qilgan", 1), ("1868-yilda Rossiya protektoratiga aylantirilgan", 1),
         ("Muhammad Rahimxon II (Feruz) hukmronlik qilgan", 2), ("1873-yilda Gandimiyon shartnomasini imzolagan", 2),
         ("Rossiya imperiyasiga qaram davlat bo‘lgan", 3)],
        "I – Buxoro amirligi (a, b); II – Xiva xonligi (c, d); III – umumiy (e).")
v = tm.Q[-1]
ok = v['a'][0]; R.shuffle(v['a']); v['c'] = v['a'].index(ok); v['cat'] = T; v.pop('t', None)
v['q'] = v['q'].replace('Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.',
                        'Quyida berilgan ma’lumotlarni tahlil qilib Eyler–Venn diagrammasiga mos keladigan javobni aniqlang.')
Qs.append(v)

# 21–32
mc("O‘zbekiston Respublikasi Konstitutsiyasi qachon qabul qilingan?",
   "1992-yil 8-dekabrda", ["1991-yil 31-avgustda", "1991-yil 29-dekabrda", "1992-yil 2-iyulda"], "1992-yil 8-dekabr.")
mc("1945-yil 2-sentabrda qaysi davlat taslim bo‘lganligi to‘g‘risidagi hujjatni imzoladi?",
   "Yaponiya", ["Germaniya", "Italiya", "Vengriya"], "Ikkinchi jahon urushi tugadi.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Bastiliya qal’asi egallandi; 2) Lyudovik XVI qatl qilindi; 3) Napoleon imperator deb e’lon qilindi; "
   "4) Napoleon Avliyo Yelena orolida vafot etdi; 5) Vaterloo jangi bo‘lib o‘tdi.",
   "a-1; b-4", ["a-2; b-4", "a-1; b-3", "a-5; b-4"], "1789 (Bastiliya) … 1821 (Napoleonning vafoti).")
mc("Yagona Yevropa fuqaroligini ta’minlagan shartnoma qaysi?",
   "Maastrixt shartnomasi", ["Shengen shartnomasi", "Rim shartnomasi", "Vestfaliya sulhi"], "Maastrixt shartnomasi (1993-yilda kuchga kirgan).")
mc("Farg‘ona muvaqqat hukumatiga kim boshchilik qilgan?",
   "Madaminbek", ["Nazirxo‘ja eshon", "Fayzulla Xo‘jayev", "Said Olimxon"], "Madaminbek.")
mc("Quyidagi voqealardan 1865-yilda (a) va 1867-yilda (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Toshkent Rossiya imperiyasi qo‘shinlari tomonidan bosib olindi; 2) Turkiston general-gubernatorligi tashkil etildi; "
   "3) Gandimiyon shartnomasi imzolandi; 4) Qo‘qon xonligi tugatildi.",
   "a-1; b-2", ["a-1; b-3", "a-4; b-2", "a-3; b-4"], "1865 – Toshkent; 1867 – general-gubernatorlik.")
mc("Kulikovo jangida rus qo‘shiniga qarshi kurashgan Oltin O‘rda tumanboshisi kim?",
   "Mamay", ["To‘xtamishxon", "Botuxon", "O‘zbekxon"], "Tumanboshi Mamay, 1380-yil.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Shayboniyxon 1510-yilda Marv yaqinidagi jangda halok bo‘lgan.\n"
   "II. Ashtarxoniylar 1601-yilda Buxoroda hokimiyatni egallagan.\n"
   "III. Abdullaxon II 1556-yilda rasman xon deb e’lon qilingan.",
   "I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri",
   ["I – to‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri", "I – noto‘g‘ri; II – to‘g‘ri; III – to‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri"],
   "Abdullaxon II 1556-yilda amalda, 1583-yilda rasman xon bo‘lgan.")
mc("Asarlar va ularning mualliflari to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. «Tarixi Rashidiy»\n2. «Shayboniynoma»\n3. «Muntaxab ut-tavorix»\n4. «Padarkush»\n\n"
   "a) Mirzo Muhammad Haydar; b) Muhammad Solih; c) Muhammad Hakimxon to‘ra; d) Mahmudxo‘ja Behbudiy; e) Abdulla Avloniy.",
   "1-a; 2-b; 3-c; 4-d", ["1-a; 2-b; 3-c; 4-e", "1-b; 2-a; 3-d; 4-c", "1-c; 2-b; 3-a; 4-d"],
   "Tarixi Rashidiy – M. Haydar; Shayboniynoma – M. Solih; Muntaxab – M. Hakimxon; Padarkush – Behbudiy.")
mc("Chizmada nomi keltirilgan shaxslar va ularga tegishli ma’lumotlar to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. Munavvarqori Abdurashidxonov\n2. Abdulla Avloniy\n3. Abdurauf Fitrat\n\n"
   "a) 1907-yilda «Shuhrat» gazetasiga asos solgan;\nb) 1906-yilda muharrirligida «Xurshid» gazetasi chop etilgan;\n"
   "c) Muxtoriyat e’lon qilingan tunni «Milliy laylatulqadrimiz» deb atagan;\nd) «Padarkush» pyesasini yozgan;\n"
   "e) Farg‘ona muvaqqat hukumatiga boshchilik qilgan;\nf) «Tarixi Rashidiy» asarini yozgan.",
   "1-b; 2-a; 3-c", ["1-a; 2-b; 3-c", "1-b; 2-d; 3-c", "1-d; 2-a; 3-e"],
   "Munavvarqori – «Xurshid»; Avloniy – «Shuhrat»; Fitrat – «Milliy laylatulqadrimiz».")
mc("Mustaqillik deklaratsiyasi asosan kimning zakovati mahsuli hisoblanadi?",
   "Tomas Jefferson", ["Jorj Vashington", "Benjamin Franklin", "Avraam Linkoln"], "Tomas Jefferson.")
mc("Rivoyatga ko‘ra, Doro I qo‘shinini suvsiz cho‘lda necha kun yo‘l yurgizgan Shiroq haqidagi ma’lumotni qaysi tarixchi keltirgan?",
   "Poliyen", ["Gerodot", "Arrian", "Strabon"], "Tarixchi Poliyen (mil. avv. II asr).")

# 33–35: umumiy A–F variantlar (aralashtirilmaydi)
AF = ["Panipat jangi bo‘lib o‘tdi.", "Toshkent Rossiya imperiyasi tomonidan bosib olindi.", "Bastiliya qal’asi egallandi.",
      "Turkiston Muxtoriyati tashkil topdi.", "Kulikovo jangi bo‘lib o‘tdi.", "Gandimiyon shartnomasi imzolandi."]
H = "33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.\n"
for q, c, e in [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 4, "Kulikovo jangi – 1380-yil."),
                ("Qaysi voqea natijasida Bobur Hindistonda yangi davlatga asos solgan?", 0, "Panipat jangi – 1526-yil."),
                ("Berilgan voqealardan qaysi biri eng keyin sodir bo‘lgan?", 3, "Turkiston Muxtoriyati – 1917-yil 27-noyabr.")]:
    Qs.append({'q': H + q, 'a': AF, 'c': c, 'e': e, 'cat': T})

W = 'Yozma savollar'


def wq(q, a, b):
    Qs.append({'q': q, 'cat': W, 'w': [{'l': 'a', 'q': a[0], 'ok': a[1]}, {'l': 'b', 'q': b[0], 'ok': b[1]}]})


wq("Mil. avv. 329-yilda Aleksandr Makedonskiy qo‘shini Baqtriya va So‘g‘diyonani egalladi.",
   ("Maroqandani qamal qilgan so‘g‘d sarkardasini yozing.", ["Spitaman", "Spitamen"]),
   ("Sirdaryo bo‘yida, Xo‘jand yaqinida qurilgan qal’a qanday nomlangan?", ["Aleksandriya Esxata", "Esxata", "Chekka Aleksandriya"]))
wq("Zahiriddin Muhammad Bobur 1504-yilda Kobulda hokimiyat o‘rnatdi.",
   ("Bobur tug‘ilgan shaharni yozing.", ["Andijon"]),
   ("Bobur 1526-yilda Panipatda yengib, egallagan shaharni yozing.", ["Dehli"]))
wq("1865-yilda Rossiya imperiyasi qo‘shinlari Toshkentni bosib oldi.",
   ("Toshkentni bosib olgan qo‘shinga boshchilik qilgan generalni yozing.", ["Chernyayev", "M. Chernyayev", "Mixail Chernyayev"]),
   ("Toshkent mudofaasiga boshchilik qilgan Qo‘qon xonligi amirlashkarini yozing.", ["Aliquli", "Alimqul", "Alimqul amirlashkar"]))
wq("1867-yilda Turkiston general-gubernatorligi tashkil etildi.",
   ("Turkistonning birinchi general-gubernatorini yozing.", ["Kaufman", "fon Kaufman"]),
   ("General-gubernatorlikning ma’muriy markazi bo‘lgan shaharni yozing.", ["Toshkent"]))
wq("1873-yil 12-avgustda Xiva xonligi bilan Rossiya o‘rtasida shartnoma imzolandi.",
   ("Ushbu shartnoma nomini yozing.", ["Gandimiyon", "Gandimiyon shartnomasi"]),
   ("Shartnomani imzolagan Xiva xonini yozing.", ["Muhammad Rahimxon II", "Muhammad Rahimxon", "Feruz"]))
wq("1916-yil iyulda Jizzax uyezdida mardikorlikka olishga qarshi qo‘zg‘olon ko‘tarildi.",
   ("Qo‘zg‘olonchilarning umumiy rahbarini yozing.", ["Nazirxo‘ja eshon", "Nazirxo‘ja", "Nazirxoja"]),
   ("Qo‘zg‘olonga rahbarlik qilgan ikkinchi shaxsni yozing.", ["Abdurahmon jevachi", "Abdurahmon"]))
wq("1789-yil 14-iyulda Parijda qo‘zg‘olonchilar qal’a-qamoqxonani egalladi.",
   ("Egallangan qal’a nomini yozing.", ["Bastiliya"]),
   ("1793-yil yanvarda qatl etilgan Fransiya qirolini yozing.", ["Lyudovik XVI", "Lyudovik 16", "Lui XVI", "Lui 16"]))
wq("1776-yil 4-iyulda Filadelfiyada Mustaqillik deklaratsiyasi qabul qilindi.",
   ("Mustaqillik uchun urushda bosh qo‘mondon bo‘lgan, keyin AQSH prezidenti etib saylangan shaxsni yozing.", ["Jorj Vashington", "Vashington"]),
   ("Deklaratsiya qaysi davlatdan mustaqillikni e’lon qilgan?", ["Angliya", "Buyuk Britaniya", "Britaniya"]))
wq("1945-yilda Birlashgan Millatlar Tashkiloti tuzildi.",
   ("BMT Ustavi tasdiqlangan shaharni yozing.", ["San-Fransisko", "San Fransisko", "Sanfransisko"]),
   ("BMTning bosh qarorgohi joylashgan shaharni yozing.", ["Nyu-York", "Nyu York", "Nyuyork"]))
wq("1961-yil 12-aprelda inson birinchi marta koinotga parvoz qildi.",
   ("Koinotga birinchi parvoz qilgan kosmonavtni yozing.", ["Gagarin", "Yuriy Gagarin"]),
   ("U parvoz qilgan kosmik kema nomini yozing.", ["Vostok"]))

assert len(Qs) == 45 and sum(1 for q in Qs if 'w' in q) == 10
REPO = os.path.dirname(HERE)
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
tops = d['sections']['milliy']['topics']
assert all(t['id'] != 'ms-3' for t in tops), 'ms-3 allaqachon bor'
tops.append({'id': 'ms-3', 'title': '3-variant', 'exam': 1, 'ms': 1, 'min': 90, 'questions': Qs})
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', len(Qs))
