"""Milliy sertifikat: 4-variant (35 test + 10 yozma savol x 2 qism = 55 ball).

Foydalanish (repo ildizidan): python3 jimi/ms_variant4.py
questions.json -> sections.milliy.topics ga 'ms-4' qo'shadi (bor bo'lsa, xato beradi).
Savollar ilovadagi darsliklar (eski va yangi, 6–11-sinf) ma'lumotlaridan olingan.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import Topic

R = random.Random(5005)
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
   "Temur Malik – Samarqand hokimi",
   ["Ya’qub va Amr Lays – safforiylar", "Abu Muslim – Abbosiylar targ‘ibotchisi", "Mahmud Torobiy – g‘alvir yasovchi hunarmand"],
   "Temur Malik – Xo‘jand hokimi.")
mc("Quyidagi hukmdorlar va ular boshqargan davlatlar mos ravishda berilgan javobni aniqlang.\n"
   "1) Kanishka; 2) Bumin; 3) Takash; 4) Kebekxon.\n"
   "a) Turk xoqonligi;\nb) Xorazmshohlar davlati;\nc) Chig‘atoy ulusi;\nd) Kushon podsholigi.",
   "1-d; 2-a; 3-b; 4-c", ["1-a; 2-d; 3-b; 4-c", "1-d; 2-a; 3-c; 4-b", "1-d; 2-b; 3-a; 4-c"],
   "Kanishka – Kushon; Bumin – Turk xoqonligi; Takash – Xorazmshohlar; Kebekxon – Chig‘atoy ulusi.")
mc("1238-yilda Buxoroning Torob qishlog‘ida boshlangan qo‘zg‘olonga kim boshchilik qilgan?",
   "Mahmud Torobiy", ["Temur Malik", "Muqanna", "Rofe ibn Lays"], "G‘alvir yasovchi hunarmand Mahmud Torobiy.")
mc("Quyidagi tarixiy voqealar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) Kolumb ekspeditsiyasi yo‘lga chiqdi;\n2) Konstantinopol turklar tomonidan zabt etildi;\n"
   "3) Magellan ekspeditsiyasi yo‘lga chiqdi;\n4) Vasko da Gama Hindistonga yetib bordi.",
   "2, 1, 4, 3", ["1, 2, 4, 3", "2, 4, 1, 3", "2, 1, 3, 4"], "1453 → 1492 → 1498 → 1519.")
mc("Quyida berilgan tangalar va ular zarb etilgan davlatlar to‘g‘ri moslashtirilgan javobni toping.\n"
   "I. Darik\nII. Kepaki\nIII. Numisma\n\na) Chig‘atoy ulusi;\nb) Vizantiya;\nc) Ahamoniylar davlati;\nd) Somoniylar davlati.",
   "I-c; II-a; III-b", ["I-a; II-c; III-b", "I-c; II-d; III-b", "I-b; II-a; III-c"],
   "Darik – Doro I; kepaki – Kebekxon; numisma – Vizantiya oltin tangasi.")
mc("Quyida berilgan shaxslar va ularning faoliyati to‘g‘ri moslashtirilgan javobni toping.\n"
   "I. Martin Lyuter\nII. Jan Kalvin\nIII. Ignatiy Loyola\n\na) iyezuitlar ordeni asoschisi;\nb) «95 tezis» muallifi;\n"
   "c) Jenevadagi protestantlik oqimi asoschisi;\nd) dehqonlar qo‘zg‘oloni rahbari.",
   "I-b; II-c; III-a", ["I-c; II-b; III-a", "I-b; II-d; III-a", "I-a; II-c; III-b"],
   "Lyuter – «95 tezis»; Kalvin – Jeneva; Loyola – iyezuitlar.")
mc("Tarixiy shaxsni aniqlang.\nU Vasko da Gama ekspeditsiyasiga Hindistonga yo‘l ko‘rsatgan arab dengizchisi.",
   "Ahmad ibn Majid", ["Ibn Battuta", "Ahmad al-Farg‘oniy", "Marko Polo"], "Ahmad ibn Majid.")
mc("Tarixiy shaxsni aniqlang.\nU Yuz yillik urush davrida fransuz xalqining qahramoni bo‘lgan, 1431-yil 30-mayda gulxanda yoqilgan.",
   "Janna d’Ark", ["Ioann Saxiy", "Eduard III", "Gilyom Kal"], "Janna d’Ark.")
mc("Tarixiy davlatni aniqlang.\nUshbu sulola 821–873-yillarda hukmronlik qilgan; unga qarshi miskar hunarmand aka-uka Ya’qub va Amr ibn Layslar qo‘zg‘olon ko‘targan.",
   "Tohiriylar", ["Somoniylar", "Safforiylar", "Abbosiylar"], "Tohiriylar.")
mc("Tarixiy davlatni aniqlang.\nUshbu respublika 1920-yil 6-oktabrda amirlik o‘rnida e’lon qilingan.",
   "Buxoro Xalq Sovet Respublikasi", ["Xorazm Xalq Sovet Respublikasi", "Turkiston ASSR", "Turkiston Muxtoriyati"],
   "Buxoro XSR.")
mc("Quyida berilgan hududlardan qaysilari Turkiston ASSR tarkibiga kirmagan?\n"
   "1) Buxoro amirligi; 2) Sirdaryo viloyati; 3) Xiva xonligi; 4) Farg‘ona viloyati; 5) Samarqand viloyati",
   "1, 3", ["1, 2", "3, 4", "2, 5"], "Buxoro amirligi va Xiva xonligi Turkiston ASSR tarkibiga kirmagan.")
mc("Yaponiyadagi «Meydzi» so‘zi qanday ma’noni anglatadi?",
   "ma’rifatli boshqaruv", ["yangi tartib", "quyosh chiqishi", "birlashgan mamlakat"], "«Meydzi» – ma’rifatli boshqaruv.")
mc("Kebekxon davrida (1318–1326) Chig‘atoy ulusining poytaxti qaysi shahar bo‘lgan?",
   "Qarshi", ["Samarqand", "Olmaliq", "Buxoro"], "Qarshi.")
mc("1392-yilda Binokat o‘rnida qayta qurilgan qo‘rg‘on qanday nomlangan?",
   "Shohruxiya", ["Shahrisabz", "Ko‘hna Urganch", "Aleksandriya Esxata"], "Shohruxiya.")
mc("Ulug‘bek rasadxonasi qachon bunyod etilgan?",
   "1428–1429-yillarda", ["1404–1405-yillarda", "1417–1420-yillarda", "1437–1438-yillarda"], "1428–1429-yillarda.")
mc("Quyidagi voqealar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) Stalingrad ostonalarida qurshovdagi nemis qo‘shinlari taslim bo‘ldi;\n2) Germaniya Polshaga hujum qildi;\n"
   "3) Yaponiya taslim bo‘lganligi to‘g‘risidagi hujjatni imzoladi;\n4) Germaniya SSSRga hujum qildi.",
   "2, 4, 1, 3", ["4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"], "1939 → 1941 → 1943 → 1945.")

# 17: xarita
tm = Topic('ms4', 5005)
tm.MAPN('mideast', ['Bag‘dod', 'Damashq', 'Makka', 'Qohira'],
        "Umaviylar xalifaligining poytaxti bo‘lgan shahar xaritada qaysi raqamda?",
        "Damashq – Umaviylar poytaxti.", ask_idx=1)
m = tm.Q[-1]
m['a'] = sorted(m['a']); m['c'] = m['a'].index('2'); m['cat'] = T; m.pop('t', None)
Qs.append(m)

mc("Tarixiy voqea va uning natijasi o‘zaro mos berilgan qatorlarni aniqlang.\n"
   "1. Vasko da Gama ekspeditsiyasi (1498) – Hindistonga dengiz yo‘li ochildi;\n"
   "2. Magellan ekspeditsiyasi – Magellan dunyo bo‘ylab sayohatdan omon qaytdi;\n"
   "3. Germaniyaning Polshaga hujumi (1939) – Ikkinchi jahon urushi boshlandi;\n"
   "4. Vorms sudi – Martin Lyuter papaga bo‘ysundi.",
   "1, 3", ["2, 4", "1, 2", "3, 4"],
   "Magellan Filippin orollarida halok bo‘lgan; Lyuter o‘z qarashlaridan voz kechmagan.")
mc("Jadvalda harflar bilan belgilangan kataklarga quyida berilgan ma’lumotlardan moslarini qo‘yib to‘g‘ri javobni aniqlang.\n"
   "Shaxs – Faoliyati\nDoro I – A\nMartin Lyuter – B\nOtto fon Bismark – C\n\n"
   "1) «95 tezis»ni yozgan; 2) Behistun yozuvlarini o‘ydirgan; 3) Germaniyani birlashtirgan; 4) iyezuitlar ordeniga asos solgan.",
   "A-2; B-1; C-3", ["A-1; B-2; C-3", "A-2; B-4; C-3", "A-3; B-1; C-2"],
   "Doro I – Behistun; Lyuter – «95 tezis»; Bismark – Germaniyani birlashtirgan.")

# 20: Eyler–Venn
tm.VENN("Buxoro XSR", "Xorazm XSR",
        [("1920-yil 6-oktabrda e’lon qilingan", 1), ("amirlik o‘rnida tuzilgan", 1),
         ("1920-yil aprelda e’lon qilingan", 2), ("xonlik o‘rnida tuzilgan", 2),
         ("Turkiston ASSR tarkibiga kirmagan", 3)],
        "I – Buxoro XSR (a, b); II – Xorazm XSR (c, d); III – umumiy (e).")
v = tm.Q[-1]
ok = v['a'][0]; R.shuffle(v['a']); v['c'] = v['a'].index(ok); v['cat'] = T; v.pop('t', None)
v['q'] = v['q'].replace('Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.',
                        'Quyida berilgan ma’lumotlarni tahlil qilib Eyler–Venn diagrammasiga mos keladigan javobni aniqlang.')
Qs.append(v)

# 21–32
mc("Ikkinchi jahon urushi qachon boshlangan?",
   "1939-yil 1-sentabrda", ["1938-yil 1-oktabrda", "1941-yil 22-iyunda", "1939-yil 3-sentabrda"], "1939-yil 1-sentabr.")
mc("Kolumb ekspeditsiyasi qachon yo‘lga chiqqan?",
   "1492-yil 3-avgustda", ["1498-yil 20-mayda", "1519-yil 20-sentabrda", "1488-yil 3-avgustda"], "1492-yil 3-avgust.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Kir II barcha forslarni birlashtirdi; 2) Doro I taxtga chiqdi; 3) Tohiriylar hukmronligi boshlandi; "
   "4) Mahmud Torobiy qo‘zg‘oloni ko‘tarildi; 5) Kebekxon hukmronligi boshlandi.",
   "a-1; b-5", ["a-2; b-5", "a-1; b-4", "a-2; b-4"], "Mil. avv. 558 (Kir II) … 1318 (Kebekxon).")
mc("Xorazmshoh Takash qo‘shinida nechta otliq askar bo‘lgan?",
   "170 ming", ["70 ming", "120 ming", "400 ming"], "170 ming otliq.")
mc("Magellanning 253 dengizchisidan nechtasi omon qolgan?",
   "18 kishi", ["40 kishi", "7 kishi", "120 kishi"], "18 kishi.")
mc("Quyidagi voqealardan 1920-yil aprelda (a) va oktabrda (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Xorazm Xalq Sovet Respublikasi e’lon qilindi; 2) Buxoro Xalq Sovet Respublikasi e’lon qilindi; "
   "3) Turkiston Muxtoriyati tashkil topdi; 4) Germaniya SSSRga hujum qildi.",
   "a-1; b-2", ["a-2; b-1", "a-3; b-2", "a-1; b-3"], "Aprel – Xorazm XSR; oktabr – Buxoro XSR.")
mc("Abu Muslim tarafdorlari qanday rangdagi libos kiygan?",
   "qora", ["oq", "yashil", "qizil"], "Qora libosda.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Xorazmshoh Takash 1172–1200-yillarda hukmronlik qilgan.\n"
   "II. Saljuqiylar 1025-yilda Xuroson yerlariga ko‘chib o‘tgan.\n"
   "III. Magellan Hindistonda halok bo‘lgan.",
   "I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri",
   ["I – to‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri", "I – noto‘g‘ri; II – to‘g‘ri; III – to‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri"],
   "Magellan Filippin orollarida halok bo‘lgan.")
mc("Asarlar va ularning mualliflari to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. «95 tezis»\n2. «Shajarayi turk»\n3. «Boburnoma»\n4. «Qutadg‘u bilig»\n\n"
   "a) Martin Lyuter; b) Abulg‘ozi Bahodirxon; c) Zahiriddin Muhammad Bobur; d) Yusuf Xos Hojib; e) Mahmud Koshg‘ariy.",
   "1-a; 2-b; 3-c; 4-d", ["1-a; 2-b; 3-c; 4-e", "1-b; 2-a; 3-c; 4-d", "1-a; 2-c; 3-b; 4-e"],
   "«95 tezis» – Lyuter; «Shajarayi turk» – Abulg‘ozi; «Boburnoma» – Bobur; «Qutadg‘u bilig» – Yusuf Xos Hojib.")
mc("Chizmada nomi keltirilgan shaxslar va ularga tegishli ma’lumotlar to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. To‘maris\n2. Shiroq\n3. Doro I\n\n"
   "a) massagetlar malikasi;\nb) forslarni suvsiz cho‘lga boshlab borgan sak cho‘poni;\nc) Behistun yozuvlarini o‘ydirgan;\n"
   "d) Misrni zabt etgan;\ne) Marg‘iyona qo‘zg‘oloni rahbari;\nf) barcha forslarni birlashtirgan.",
   "1-a; 2-b; 3-c", ["1-b; 2-a; 3-c", "1-a; 2-e; 3-d", "1-e; 2-b; 3-f"],
   "To‘maris – massagetlar malikasi; Shiroq – sak cho‘poni; Doro I – Behistun.")
mc("Behistun qoyasi qayerda joylashgan?",
   "Erondagi Kirmonshoh shahri yaqinida", ["Misrdagi Fiva shahri yaqinida", "Bobil shahri yaqinida", "Kichik Osiyodagi Xattusa yaqinida"],
   "Kirmonshoh yaqinida; yozuvlar Doro I buyrug‘i bilan o‘yilgan.")
mc("Shohrux Amir Temurning nechanchi o‘g‘li edi?",
   "to‘rtinchi", ["birinchi", "ikkinchi", "uchinchi"], "To‘rtinchi o‘g‘li.")

# 33–35: umumiy A–F variantlar (aralashtirilmaydi)
AF = ["Kolumb ekspeditsiyasi yo‘lga chiqdi.", "Konstantinopol turklar tomonidan zabt etildi.", "Ikkinchi jahon urushi boshlandi.",
      "Buxoro Xalq Sovet Respublikasi e’lon qilindi.", "Janna d’Ark gulxanda yoqildi.", "Mahmud Torobiy qo‘zg‘oloni ko‘tarildi."]
H = "33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.\n"
for q, c, e in [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 5, "Mahmud Torobiy qo‘zg‘oloni – 1238-yil."),
                ("Qaysi voqea natijasida Vizantiya imperiyasi barham topgan?", 1, "Konstantinopol – 1453-yil."),
                ("Berilgan voqealardan qaysi biri eng keyin sodir bo‘lgan?", 2, "Ikkinchi jahon urushi – 1939-yil.")]:
    Qs.append({'q': H + q, 'a': AF, 'c': c, 'e': e, 'cat': T})

W = 'Yozma savollar'


def wq(q, a, b):
    Qs.append({'q': q, 'cat': W, 'w': [{'l': 'a', 'q': a[0], 'ok': a[1]}, {'l': 'b', 'q': b[0], 'ok': b[1]}]})


wq("Mil. avv. 558-yilda Kir II barcha forslarni birlashtirdi va Ahamoniylar davlatini qudratli saltanatga aylantirdi.",
   ("Kir II zabt etgan Ikki daryo oralig‘idagi mashhur shaharni yozing.", ["Bobil"]),
   ("Mil. avv. 525-yilda Misrni bosib olgan fors shohini yozing.", ["Kambiz II", "Kambiz"]))
wq("1219–1221-yillarda mo‘g‘ullar Xorazmshohlar davlatiga bostirib kirdi.",
   ("12 ta qayiq yasatib, Sirdaryoda mo‘g‘ullarga qarshi kurashgan Xo‘jand hokimini yozing.", ["Temur Malik"]),
   ("Bosqin boshlanganda davlatni boshqargan Xorazmshohni yozing.", ["Alovuddin Muhammad", "Muhammad Xorazmshoh", "Muhammad"]))
wq("Xristofor Kolumb ekspeditsiyasi Atlantika okeanini kesib o‘tib, yangi yerlarga yetib bordi.",
   ("Kolumb birinchi yetib borgan orolni qanday atagan?", ["San Salvador", "San-Salvador"]),
   ("Kolumb kitobidan taassurot olgan, Xubilay saroyida xizmat qilgan venetsiyalik sayyohni yozing.", ["Marko Polo"]))
wq("Martin Lyuter «95 tezis»ni e’lon qilib, Reformatsiyani boshlab berdi.",
   ("Lyuter professor bo‘lgan universitetni yozing.", ["Vittenberg"]),
   ("Papa Lyuterni chaqirgan sud bo‘lgan shaharni yozing.", ["Vorms"]))
wq("1871-yilda Versal saroyida Germaniya imperiyasi e’lon qilindi.",
   ("Germaniya imperatori deb e’lon qilingan Prussiya qirolini yozing.", ["Vilgelm I", "Vilgelm 1", "Vilgelm"]),
   ("Germaniyani birlashtirgan «Temir kansler»ni yozing.", ["Bismark", "Otto fon Bismark"]))
wq("1941-yil 22-iyunda Germaniya SSSRga hujum qildi.",
   ("Stalingraddagi «Pavlov uyi»ni himoya qilgan o‘zbekistonlikni yozing.", ["Kamol Turg‘unov", "Turg‘unov", "Kamol Turgunov"]),
   ("«Stalingrad mudofaasi uchun» medali bilan taqdirlangan o‘zbekistonliklar sonini yozing.", ["2738", "2 738"]))
wq("1337–1453-yillarda Angliya va Fransiya o‘rtasida uzoq davom etgan urush bo‘ldi.",
   ("Ushbu urush tarixga qanday nom bilan kirgan?", ["Yuz yillik urush", "Yuz yillik"]),
   ("Janna d’Ark tug‘ilgan qishloqni yozing.", ["Domremi"]))
wq("Yaponiyada imperator hukmronligi davrida «Meydzi» islohotlari o‘tkazildi.",
   ("Meydzi davri qaysi imperator hukmronligi bilan bog‘liq?", ["Musuxito"]),
   ("Agrar islohotdan keyin yer solig‘i daromadning necha foizini tashkil etgan? (raqamda)", ["50", "50 foiz"]))
wq("Temuriylar davrida ilm-fan va madaniyat yuksak rivojlandi.",
   ("Shohrux davlatining markazi bo‘lgan shaharni yozing.", ["Hirot"]),
   ("1428–1429-yillarda Samarqandda Ulug‘bek qurdirgan ilmiy inshootni yozing.", ["Rasadxona", "Ulug‘bek rasadxonasi"]))
wq("Germaniyaning Polshaga hujumi bilan Ikkinchi jahon urushi boshlandi.",
   ("Stalingrad ostonalarida qurshovdagi nemis qo‘shinlari qaysi yili taslim bo‘lgan? (raqamda)", ["1943"]),
   ("1945-yil 2-sentabrda taslim bo‘lganligi to‘g‘risidagi hujjatni imzolagan davlatni yozing.", ["Yaponiya"]))

assert len(Qs) == 45 and sum(1 for q in Qs if 'w' in q) == 10
REPO = os.path.dirname(HERE)
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
tops = d['sections']['milliy']['topics']
assert all(t['id'] != 'ms-4' for t in tops), 'ms-4 allaqachon bor'
tops.append({'id': 'ms-4', 'title': '4-variant', 'exam': 1, 'ms': 1, 'min': 90, 'questions': Qs})
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', len(Qs))
