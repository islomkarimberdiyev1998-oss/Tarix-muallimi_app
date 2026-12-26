"""Milliy sertifikat: 2-variant (35 test + 10 yozma savol x 2 qism = 55 ball).

Foydalanish (repo ildizidan): python3 jimi/ms_variant2.py
questions.json -> sections.milliy.topics ga 'ms-2' qo'shadi (bor bo'lsa, xato beradi).
Savollar ilovadagi yangi darsliklar (7–11-sinf) ma'lumotlaridan olingan.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import Topic

R = random.Random(2002)
T = 'Test savollari'
Qs = []


def mc(q, ok, w, e):
    """To'g'ri javob birinchi beriladi; variantlar aralashtiriladi."""
    opts = [ok, *w]
    assert len(set(opts)) == 4, q
    R.shuffle(opts)
    Qs.append({'q': q, 'a': opts, 'c': opts.index(ok), 'e': e, 'cat': T})


mc("Quyidagilardan nomuvofiqlik saqlangan javobni aniqlang.",
   "Faraj – Usmoniylar sultoni",
   ["Tug‘luq Temur – Mo‘g‘uliston xoni", "Kebekxon – Chig‘atoy ulusi xoni", "Husayn So‘fi – Xorazm hukmdori"],
   "Faraj – Misr mamluklar sultoni (Barquqning o‘g‘li).")
mc("Quyidagi hukmdorlar va ular bosib olgan hududlar mos ravishda berilgan javobni aniqlang.\n"
   "1) Qutayba ibn Muslim; 2) Mahmud G‘aznaviy; 3) Ismoil Somoniy; 4) Alovuddin Muhammad.\n"
   "a) Xorazm (1017-y.);\nb) Movarounnahr (705–715-y.);\nc) Taroz shahri;\nd) qoraxitoylar qo‘lidagi Movarounnahr.",
   "1-b; 2-a; 3-c; 4-d", ["1-a; 2-b; 3-d; 4-c", "1-b; 2-c; 3-a; 4-d", "1-d; 2-a; 3-c; 4-b"],
   "Qutayba – Movarounnahr; Mahmud – Xorazm; Ismoil – Taroz; Alovuddin Muhammad – qoraxitoylarni haydagan.")
mc("1402-yil 20-iyulda Anqara yaqinidagi jangda Amir Temur tomonidan asirga olingan hukmdorni aniqlang.",
   "Boyazid Yildirim", ["To‘xtamishxon", "Faraj", "Sulton Mahmudxon"], "Usmoniylar sultoni Boyazid Yildirim.")
mc("Quyidagi tarixiy voqealar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) Rofe ibn Lays qo‘zg‘oloni boshlandi;\n2) Talas jangi bo‘lib o‘tdi;\n3) Tohir ibn Husayn Xuroson va Movarounnahr noibi etib tayinlandi;\n"
   "4) Muqannaning Som qal’asidagi qarorgohi qamalga olindi.",
   "2, 4, 1, 3", ["4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"], "751 → 783 → 806 → 821.")
mc("Quyida berilgan atamalar va ularning izohi to‘g‘ri moslashtirilgan javobni toping.\n"
   "I. Suyurg‘ol\nII. Tarxon\nIII. Tamg‘a\n\na) savdo boji;\nb) davlat yerini xizmat evaziga in’om qilish;\n"
   "c) barcha soliq va majburiyatlardan ozod qilingan mulkdor;\nd) favqulodda harbiy soliq.",
   "I-b; II-c; III-a", ["I-c; II-b; III-a", "I-b; II-d; III-a", "I-a; II-c; III-d"],
   "Suyurg‘ol – in’om yer; tarxon – soliqdan ozod; tamg‘a – savdo boji.")
mc("Quyida berilgan atamalar va ularning izohi to‘g‘ri moslashtirilgan javobni toping.\n"
   "I. Kadivar\nII. Chokar\nIII. Dehqon\n\na) qishloq hokimi, mulkdor tabaqa;\nb) dehqon mulkini qo‘riqlovchi harbiy posbon;\n"
   "c) dehqonlarga qaram yersiz aholi;\nd) umumiy mulkka ega erkin ziroatchi.",
   "I-c; II-b; III-a", ["I-d; II-b; III-a", "I-c; II-a; III-b", "I-b; II-c; III-d"],
   "Kadivar – qaram; chokar – posbon; dehqon – qishloq hokimi.")
mc("Tarixiy shaxsni aniqlang.\nU 1997-yilgi saylovda leyboristlar g‘alaba qozongach hukumat boshlig‘i bo‘ldi, "
   "Shotlandiya va Uels assambleyalari tuzilishiga yo‘l ochdi, 2003-yilda Iroqqa qarshi koalitsiyada qatnashdi va 2007-yilda iste’foga chiqdi.",
   "Entoni Bler", ["Gordon Braun", "Jon Meyjor", "Devid Kemeron"], "Entoni Bler.")
mc("Tarixiy shaxsni aniqlang.\nU islomni qabul qilgan mo‘g‘ul beki Nosiriddin To‘qbug‘aning iltimosiga ko‘ra 1309-yilda "
   "payg‘ambarlar qissalaridan iborat 72 qismli asar yozgan.",
   "Nosiriddin Rabg‘uziy", ["Pahlavon Mahmud", "Amir Xusrav Dehlaviy", "Sa’diy Sheroziy"], "«Qisasi Rabg‘uziy» muallifi.")
mc("Tarixiy davlatni aniqlang.\nUshbu davlat VIII asr o‘rtalarida Yettisuvda tashkil topgan, poytaxti Chu daryosidan shimoldagi Suyob shahri bo‘lgan, "
   "hukmdori «yabg‘u» yoki «jabg‘u» deb yuritilgan.",
   "Qarluqlar davlati", ["O‘g‘uzlar davlati", "Qoraxoniylar davlati", "G‘arbiy Turk xoqonligi"], "Qarluqlar davlati.")
mc("Quyida berilgan ma’lumotlar qaysi davlat haqida ekanligini aniqlang.\nUshbu davlat 1971-yil 2-dekabrda Abu Dabi amirligi shayxi "
   "tashabbusi bilan tashkil topgan, yettita amirlikdan iborat, aholisining 85% i migrantlar.",
   "Birlashgan Arab Amirliklari", ["Qatar", "Bahrayn", "Kuvayt"], "BAA.")
mc("Quyida berilgan davlatlardan qaysilari BRIKS a’zosi hisoblanadi?\n1) Braziliya; 2) Argentina; 3) Eron; 4) Hindiston; 5) Meksika",
   "1, 3, 4", ["1, 2, 4", "2, 3, 5", "1, 4, 5"],
   "Braziliya va Hindiston – BRIKS a’zolari, Eron 2024-yilda a’zo bo‘lgan; Argentina (X. Miley) a’zo bo‘lmasligini e’lon qilgan.")
mc("Amir Temur davlatida hukmdorning qo‘shin to‘plashga qaratilgan maxsus farmoni qanday atalgan?",
   "tunkal", ["yorliq", "tamg‘a", "ulufa"], "Tunkalni tavochi yetkazgan.")
mc("Quyida berilgan ma’lumotlardan qaysi biri XIV asr Chig‘atoy ulusi tarixi uchun xos?",
   "Kebekxon tomonidan «kepaki» tangalarining zarb etilishi",
   ["Muqanna qo‘zg‘olonining bostirilishi", "Ma’mun akademiyasining tashkil etilishi", "Talas jangining bo‘lib o‘tishi"],
   "Kebekxon (1318–1326) – XIV asr.")
mc("1366-yil bahorida Konigilda Amir Husayn buyrug‘i bilan qatl etilgan sarbadorlar boshliqlarini aniqlang.",
   "Abu Bakr Kalaviy va Xurdak Buxoriy",
   ["Mavlonozoda va Xurdak Buxoriy", "Hasan Hamza va Husayn Hamza", "Abu Bakr Kalaviy va Mavlonozoda"],
   "Mavlonozodani Amir Temur qutqarib qolgan.")
mc("1004-yilda Gurganchda tashkil etilgan ilm dargohini aniqlang.",
   "Ma’mun akademiyasi", ["Nizomiya madrasasi", "Mas’udiya madrasasi", "Xoniya madrasasi"],
   "Xorazmshoh Abul Hasan Ali ibn Ma’mun asos solgan.")
mc("Quyidagi janglar to‘g‘ri xronologik ketma-ketlikda ko‘rsatilgan javobni toping.\n"
   "1) Anqara jangi;\n2) Terek daryosi bo‘yidagi jang;\n3) Dehli jangi;\n4) Qunduzcha jangi.",
   "4, 2, 3, 1", ["2, 4, 3, 1", "4, 3, 2, 1", "4, 2, 1, 3"], "1391 → 1395 → 1398 → 1402.")

# 17: xarita
tm = Topic('ms2', 2002)
tm.MAPN('ca', ['O‘tror', 'Xo‘jand', 'Ko‘hna Urganch', 'Balx'],
        "1221-yilda yetti oy mudofaa qilingan, Najmiddin Kubro mardona jang qilgan Xorazmshohlar poytaxti xaritada qaysi raqamda?",
        "Urganch (Gurganch).", ask_idx=2)
m = tm.Q[-1]
m['a'] = sorted(m['a']); m['c'] = m['a'].index('3'); m['cat'] = T; m.pop('t', None)
Qs.append(m)

mc("Tarixiy voqea va uning natijasi o‘zaro mos berilgan qatorlarni aniqlang.\n"
   "1. O‘tror voqeasi – Chingizxonning Movarounnahrga yurishi uchun bahona bo‘ldi;\n"
   "2. Talas jangi – Tan imperiyasi O‘rta Osiyoni egalladi;\n"
   "3. Anqara jangi – Konstantinopol qamali ellik yilga to‘xtadi;\n"
   "4. Ma’mun akademiyasining tashkil etilishi – Beruniy G‘aznaga ko‘chirildi.",
   "1, 3", ["2, 4", "1, 2", "3, 4"],
   "Talas jangi Tan imperiyasi tajovuziga chek qo‘ydi; Beruniy 1017-yilda Mahmud G‘aznaviy Xorazmni egallagach ko‘chirilgan.")
mc("Jadvalda harflar bilan belgilangan kataklarga quyida berilgan ma’lumotlardan moslarini qo‘yib to‘g‘ri javobni aniqlang.\n"
   "Olim – Asari\nMuhammad ibn Muso al-Xorazmiy – A\nAhmad Farg‘oniy – B\nAbu Rayhon Beruniy – C\n\n"
   "1) «Hindiston»; 2) «Al-jabr val-muqobala»; 3) «Samoviy harakatlar va umumiy ilmi nujum»; 4) «Tib qonunlari».",
   "A-2; B-3; C-1", ["A-3; B-2; C-1", "A-2; B-4; C-1", "A-1; B-3; C-4"],
   "Xorazmiy – Al-jabr; Farg‘oniy – Samoviy harakatlar; Beruniy – Hindiston.")

# 20: Eyler–Venn
tm.VENN("Somoniylar davlati", "Qoraxoniylar davlati",
        [("poytaxti Buxoro bo‘lgan", 1), ("Ismoil Somoniy Tarozni zabt etgan", 1),
         ("Bolosog‘un va Qoshg‘ar siyosiy markaz bo‘lgan", 2), ("Sotuq Bug‘roxon davrida islom qabul qilingan", 2),
         ("davlat dargoh va devonlar orqali boshqarilgan", 3)],
        "I – Somoniylar (a, b); II – Qoraxoniylar (c, d); III – umumiy (e).")
v = tm.Q[-1]
ok = v['a'][0]; R.shuffle(v['a']); v['c'] = v['a'].index(ok); v['cat'] = T; v.pop('t', None)
v['q'] = v['q'].replace('Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.',
                        'Quyida berilgan ma’lumotlarni tahlil qilib Eyler–Venn diagrammasiga mos keladigan javobni aniqlang.')
Qs.append(v)

mc("Amir Temur yigirma yilga yaqin (1371–1390) qaysi hudud hukmdorlariga qarshi kurash olib borgan?",
   "Mo‘g‘uliston", ["Usmoniylar davlati", "Misr", "Dehli sultonligi"], "Mo‘g‘uliston xonlariga qarshi.")
mc("Mas’udbek 1271-yilda o‘tkazgan pul islohotiga ko‘ra Movarounnahrning nechta shahar va viloyatida bir xil vazndagi kumush tangalar zarb ettirdi?",
   "16 ta", ["6 ta", "10 ta", "27 ta"], "16 ta shahar va viloyatda.")
mc("Quyidagilardan boshqalariga nisbatan ENG AVVAL (a) va ENG KEYIN (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Shohruxiya qo‘rg‘oni qurildi; 2) Samarqanddagi Ulug‘bek madrasasi qurib bitkazildi; 3) Oqsaroy qurilishi boshlandi; "
   "4) Bog‘i Nav barpo etildi; 5) Ulug‘bek rasadxonasi bunyod etildi.",
   "a-3; b-5", ["a-1; b-5", "a-3; b-4", "a-1; b-2"], "1380 (Oqsaroy) … 1428–1429 (rasadxona).")
mc("2024-yil iyulda bo‘lib o‘tgan saylovda Eron prezidenti etib kim saylandi?",
   "Mas’ud Pazishkiyon", ["Ibrohim Raisiy", "Hasan Ruhoniy", "Mahmud Ahmadinejod"], "Mas’ud Pazishkiyon.")
mc("Amir Temur Xorazmga bir necha bor yurish qilib, qaysi sulolaning hukmronligiga 1388-yilda barham berdi?",
   "so‘fiylar (qo‘ng‘irot)", ["anushteginiylar", "afrig‘iylar", "ma’muniylar"], "Qo‘ng‘irot so‘fiylari sulolasi.")
mc("Quyidagilardan qaysilari Ko‘rfaz arab mamlakatlariga kiradi?\n1) Saudiya Arabistoni; 2) Iordaniya; 3) Qatar; 4) Omon; 5) Suriya",
   "1, 3, 4", ["1, 2, 3", "2, 4, 5", "1, 3, 5"], "Saudiya Arabistoni, BAA, Bahrayn, Qatar, Kuvayt, Omon.")
mc("Quyidagi voqealardan 1993-yilda (a) va 2012-yilda (b) sodir bo‘lganlarini aniqlang.\n"
   "1) Isroil va FOQT bir-birini tan olgani e’lon qilindi; 2) Falastin BMTda kuzatuvchi davlat maqomini oldi; "
   "3) Kemp Devid muzokaralari bo‘lib o‘tdi; 4) «Yo‘l xaritasi» qabul qilindi.",
   "a-1; b-2", ["a-3; b-4", "a-1; b-4", "a-3; b-2"], "1993 – o‘zaro tan olish; 2012 – kuzatuvchi maqom.")
mc("1992-yilgi Xitoy Kommunistik partiyasining XIV syezdida ijtimoiy-iqtisodiy islohotlarning maqsadi qanday belgilandi?",
   "bozor iqtisodiyotiga asoslangan sotsializm qurish",
   ["ko‘ppartiyaviylikni joriy etish", "kommunizm qurish", "«bir mamlakat, ikki tizim» tamoyilini bekor qilish"],
   "Bozor iqtisodiyotiga asoslangan sotsializm.")
mc("Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n"
   "I. Kebekxon chig‘atoy xonlari orasida birinchi bo‘lib qarorgohini Movarounnahrga ko‘chirgan.\n"
   "II. Tarmashirinxon islomni Chig‘atoy ulusining rasmiy diniga aylantirgan.\n"
   "III. Chig‘atoy ulusining ilk musulmon hukmdori Olg‘uxon bo‘lgan.",
   "I – to‘g‘ri; II – to‘g‘ri; III – noto‘g‘ri",
   ["I – to‘g‘ri; II – noto‘g‘ri; III – to‘g‘ri", "I – noto‘g‘ri; II – to‘g‘ri; III – to‘g‘ri", "I – to‘g‘ri; II – to‘g‘ri; III – to‘g‘ri"],
   "Ilk musulmon xon – Muborakshoh.")
mc("Asarlar va ularning mualliflari to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. «Siyosatnoma»\n2. «Qutadg‘u bilig»\n3. «Hidoya»\n4. «Kashshof»\n\n"
   "a) Nizomulmulk; b) Yusuf Xos Hojib; c) Burhoniddin Marg‘inoniy; d) Mahmud Zamaxshariy; e) Narshaxiy.",
   "1-a; 2-b; 3-c; 4-d", ["1-a; 2-e; 3-c; 4-d", "1-b; 2-a; 3-d; 4-c", "1-e; 2-b; 3-c; 4-a"],
   "Siyosatnoma – Nizomulmulk; Qutadg‘u bilig – Yusuf Xos Hojib; Hidoya – Marg‘inoniy; Kashshof – Zamaxshariy.")
mc("Chizmada nomi keltirilgan shaxslar va ularga tegishli ma’lumotlar to‘g‘ri moslashtirilgan javobni toping.\n"
   "1. Ali Qushchi\n2. Qozizoda Rumiy\n3. G‘iyosiddin Jamshid Koshiy\n\n"
   "a) «Zamonasining Aflotuni» deb nom olgan;\nb) 1473-yilda Istanbulda rasadxona qurgan;\nc) ulkan sekstantni o‘rnatishda yordam bergan;\n"
   "d) «Hidoya» asarini yozgan;\ne) Ulug‘bek madrasasining birinchi mudarrisi bo‘lgan;\nf) Ma’mun akademiyasiga rahbarlik qilgan.",
   "1-b; 2-a; 3-c", ["1-a; 2-b; 3-c", "1-b; 2-e; 3-f", "1-c; 2-a; 3-d"],
   "Ali Qushchi – Istanbul; Qozizoda – Aflotun; Koshiy – sekstant.")
mc("Darslik ma’lumotlariga ko‘ra, O‘zbekistonda Janubiy Koreya kapitali ishtirokida nechta korxona faoliyat yuritmoqda?",
   "726 ta", ["84 ta", "33 ta", "22 ta"], "726 ta korxona.")

# 33–35: umumiy A–F variantlar (aralashtirilmaydi)
AF = ["Talas jangi bo‘lib o‘tdi.", "Ma’mun akademiyasiga asos solindi.", "Dandanaqon jangi bo‘lib o‘tdi.",
      "Anqara jangi bo‘lib o‘tdi.", "Qunduzcha jangi bo‘lib o‘tdi.", "Irg‘iz jangi bo‘lib o‘tdi."]
H = "33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.\n"
for q, c, e in [("Berilgan voqealardan qaysi biri eng avval sodir bo‘lgan?", 0, "Talas jangi – 751-yil."),
                ("Qaysi voqea natijasida saljuqiylar g‘aznaviylarni mag‘lubiyatga uchratgan?", 2, "Dandanaqon jangi – 1040-yil."),
                ("Qaysi jangda Jaloliddinning xos lashkarlari Muhammad Xorazmshohni qutqarib qolgan?", 5, "Irg‘iz jangi – 1216-yil.")]:
    Qs.append({'q': H + q, 'a': AF, 'c': c, 'e': e, 'cat': T})

W = 'Yozma savollar'


def wq(q, a, b):
    Qs.append({'q': q, 'cat': W, 'w': [{'l': 'a', 'q': a[0], 'ok': a[1]}, {'l': 'b', 'q': b[0], 'ok': b[1]}]})


wq("Kidariylar V asrning 20-yillarida Xorazm va Amudaryo havzasiga kirib kelgan.",
   ("Kidariylar davlatining poytaxti bo‘lgan shaharni yozing.", ["Balx", "Bolo"]),
   ("456-yilda kidariylarni mag‘lubiyatga uchratgan sulolani yozing.", ["Sosoniylar", "Sosoniy"]))
wq("1218-yilda O‘tror hokimi Chingizxonning savdo karvonini josuslikda ayblab qirib tashladi.",
   ("O‘tror hokimining ismini yozing.", ["Inolchiq", "G‘oyirxon", "Goyirxon"]),
   ("Shundan so‘ng Chingizxon Xorazmshohga yuborgan va o‘ldirilgan elchini yozing.", ["Ibn Kafroj Bug‘ro", "Ibn Kafroj", "Kafroj Bug‘ro"]))
wq("1221-yil noyabrida Sind daryosi bo‘yida Chingizxon qo‘shini bilan Xorazmshohlar qo‘shini o‘rtasida jang bo‘ldi.",
   ("Xorazmshohlar qo‘shiniga boshchilik qilgan sultonni yozing.", ["Jaloliddin", "Manguberdi"]),
   ("Bu jangdan oldin u Parvon dashtida yenggan mo‘g‘ul sarkardasini yozing.", ["Shiki Xutuxu", "Xutuxu"]))
wq("Kebekxon (1318–1326) Chig‘atoy ulusida ma’muriy va pul islohotlarini o‘tkazdi.",
   ("Kebekxon zarb ettirgan tangalar xalq orasida qanday nom olgan?", ["Kepaki"]),
   ("Movarounnahrda 10 minglik harbiy-ma’muriy birlik qanday atalgan?", ["Tuman"]))
wq("1365-yil 22-mayda Chinoz va Toshkent oralig‘ida Amir Husayn va Amir Temur qo‘shinlari mo‘g‘ullar bilan jang qildi.",
   ("Ushbu jang tarixga qanday nom bilan kirgan?", ["Loy jangi", "Loy"]),
   ("Mo‘g‘ullar qo‘shiniga boshchilik qilgan xonni yozing.", ["Ilyosxo‘ja", "Ilyosxoja", "Ilyos"]))
wq("1370-yilda lashkarboshilar va ittifoqchilar ishtirokida qurultoy o‘tkazildi.",
   ("Qurultoy qaroriga ko‘ra xon etib ko‘tarilgan chingiziyni yozing.", ["Suyurg‘atmish", "Suyurgatmish"]),
   ("Amir Temur poytaxtga aylantirgan shaharni yozing.", ["Samarqand"]))
wq("Mirzo Ulug‘bek 1437-yilda 1018 yulduzni tartiblab chiqqan.",
   ("Ushbu ma’lumotlar jamlangan asar nomini yozing.", ["Ziji jadidi Ko‘ragoniy", "Ziji Ulug‘bek", "Zij"]),
   ("1638-yilda bu asar nusxasini Angliyaga olib ketgan Oksford professorini yozing.", ["Jon Grivs", "Grivs"]))
wq("Alisher Navoiy 1472–1476-yillarda Sulton Husayn Mirzo saroyida vazir bo‘lgan.",
   ("Navoiy 1469-yilda tayinlangan lavozimni yozing.", ["Muhrdor", "Muhrdorlik"]),
   ("Navoiyning o‘zi tuzgan birinchi devoni nomini yozing.", ["Badoye ul-bidoya", "Badoye ul bidoya", "Badoyi ul-bidoya"]))
wq("2016-yilgi referendumda Buyuk Britaniya aholisining 50 foizdan ortig‘i Yevropa Ittifoqidan chiqish uchun ovoz berdi.",
   ("Bu jarayon qanday nom bilan ataladi?", ["Breksit", "Brexit"]),
   ("Referendumdan so‘ng iste’foga chiqqan bosh vazirni yozing.", ["Kemeron", "Devid Kemeron", "Cameron"]))
wq("2017-yilda Turkiyada o‘tkazilgan referendum natijasida prezident vakolatlari kuchaytirildi.",
   ("Ushbu referendum natijasida bekor qilingan lavozimni yozing.", ["Bosh vazir", "Bosh vazirlik"]),
   ("2016-yilgi harbiy to‘ntarishga urinishni tashkil qilishda ayblangan muxolifatchini yozing.", ["Fatxulloh Gulen", "Gulen", "Gülen"]))

assert len(Qs) == 45 and sum(1 for q in Qs if 'w' in q) == 10
REPO = os.path.dirname(HERE)
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
tops = d['sections']['milliy']['topics']
assert all(t['id'] != 'ms-2' for t in tops), 'ms-2 allaqachon bor'
tops.append({'id': 'ms-2', 'title': '2-variant', 'exam': 1, 'ms': 1, 'min': 90, 'questions': Qs})
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', len(Qs))
