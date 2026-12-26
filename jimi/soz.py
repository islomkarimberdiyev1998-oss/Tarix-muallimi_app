"""«Cheynvord» o‘yini (Qiziqarli tarix → sections.qz_soz.puzzles).
Har jumboq: harflar to‘ri (ROWS×COLS) ichida so‘zlar faqat o‘ngga yoki pastga yashirilgan.
ch, sh, g‘, o‘ – bitta katak. To‘r barqaror (seed = jumboq id) tuziladi.
Ishga tushirish: python3 jimi/soz.py"""
import json, random, os, re
ROWS, COLS = 12, 12
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

P = [
 ('soz-arab', '7-sinf · Arab xalifaligi', [
  ('Puatye', '732-yil Puatye jangida arablar fransklardan yengilib, Yevropaga yurishi to‘xtadi'),
  ('Xalifa', '«O‘rinbosar» – Payg‘ambardan keyin musulmonlar jamoasi rahbari'),
  ('Qurdoba', 'Ispaniyadagi Umaviylar amirligi (keyin xalifaligi) poytaxti'),
  ('Huloku', '1258-yilda Bag‘dodni egallab, Abbosiylar xalifaligiga barham bergan mo‘g‘ul hukmdori'),
  ('Shialik', 'Hokimiyat faqat Ali va uning avlodlariga tegishli deb hisoblagan oqim'),
  ('Xavorij', 'Ali tarafdorlaridan ajralib chiqqan «chiqib ketganlar» oqimi'),
  ('Abu Bakr', 'Birinchi xalifa (632–634)'),
  ('Muoviya', 'Umaviylar sulolasi asoschisi, poytaxtni Damashqqa ko‘chirgan'),
  ('Bag‘dod', 'Abbosiylar xalifaligining poytaxti (762-yilda asos solingan)'),
  ('Zakot', 'Islomning besh ruknidan biri – mol-mulkdan beriladigan majburiy sadaqa'),
  ('Iymon', 'Islomning besh ruknidan birinchisi – Allohga va Payg‘ambarga ishonch'),
  ('Choryor', 'To‘rt roshid xalifa: Abu Bakr, Umar, Usmon, Ali'),
 ]),
 ('soz-misr', '6-sinf · Qadimgi Misr', [
  ('Fir’avn', 'Qadimgi Misr hukmdori unvoni («katta uy»)'),
  ('Piramida', 'Fir’avnlar uchun qurilgan ulkan maqbara'),
  ('Nil', 'Misr hayoti bog‘liq bo‘lgan buyuk daryo'),
  ('Mumiya', 'Maxsus usulda qurib, saqlangan jasad'),
  ('Papirus', 'Nil bo‘yida o‘sadigan qamishdan tayyorlangan yozuv materiali'),
  ('Ieroglif', 'Qadimgi Misr rasm-belgili yozuvi'),
  ('Sfinks', 'Odam boshli, sher gavdali ulkan haykal'),
  ('Memfis', 'Qadimgi Misrning ilk poytaxti'),
  ('Osiris', 'O‘liklar dunyosi hukmdori bo‘lgan xudo'),
  ('Kohin', 'Ibodatxonada xizmat qiluvchi ruhoniy'),
  ('Xeops', 'Gizadagi eng katta piramida qurdirilgan fir’avn'),
 ]),
 ('soz-yunon', '6-sinf · Qadimgi Yunoniston', [
  ('Polis', 'Yunon shahar-davlati'),
  ('Afina', 'Demokratiya vatani bo‘lgan yunon polisi'),
  ('Sparta', 'Qattiq harbiy tartibli yunon polisi'),
  ('Akropol', 'Shahar tepasidagi mustahkam qism, ibodatxonalar joyi'),
  ('Olimpiya', 'Zevs sharafiga o‘yinlar o‘tkazilgan joy'),
  ('Gomer', '«Iliada» va «Odisseya» dostonlari muallifi'),
  ('Perikl', 'Afina demokratiyasining gullagan davri rahbari'),
  ('Demos', '«Xalq» – demokratiya so‘zining birinchi qismi'),
  ('Falanga', 'Zich saf tortgan og‘ir qurollangan piyodalar'),
  ('Iskandar', 'Makedoniyalik sarkarda, katta imperiya tuzgan'),
  ('Zevs', 'Yunonlarning bosh xudosi'),
 ]),
 ('soz-rim', '6-sinf · Qadimgi Rim', [
  ('Senat', 'Rimdagi oqsoqollar kengashi'),
  ('Konsul', 'Rim respublikasida har yili saylanadigan ikki oliy amaldordan biri'),
  ('Legion', 'Rim armiyasining asosiy qismi'),
  ('Sezar', 'Galliyani zabt etgan, mil. avv. 44-yilda o‘ldirilgan sarkarda'),
  ('Spartak', 'Mil. avv. 73–71-yillardagi qullar qo‘zg‘oloni rahbari'),
  ('Gladiator', 'Amfiteatrda tomoshabinlar oldida jang qilgan qul'),
  ('Patritsiy', 'Rimning zodagon tabaqasi vakili'),
  ('Plebey', 'Rimning oddiy erkin aholisi'),
  ('Kolizey', 'Rimdagi eng katta amfiteatr'),
  ('Avgust', 'Rimning birinchi imperatori'),
  ('Tribun', 'Plebeylar manfaatini himoya qilgan amaldor'),
 ]),
 ('soz-qadimuz', '6-sinf · Qadimgi O‘zbekiston', [
  ('Avesto', 'Zardushtiylikning muqaddas kitobi'),
  ('Baqtriya', 'Amudaryoning yuqori oqimidagi qadimgi davlat'),
  ('So‘g‘d', 'Zarafshon va Qashqadaryo vohasidagi qadimgi o‘lka'),
  ('Xorazm', 'Amudaryoning quyi oqimidagi qadimgi davlat'),
  ('Spitamen', 'Iskandarga qarshi kurash olib borgan so‘g‘d sarkardasi'),
  ('To‘maris', 'Kirga qarshi kurashgan massagetlar malikasi'),
  ('Shiroq', 'Doro qo‘shinini cho‘lga boshlab borgan sak cho‘poni'),
  ('Kushon', 'Kanishka davrida gullagan qadimgi saltanat'),
  ('Afrosiyob', 'Qadimgi Samarqand xarobalari'),
  ('Zardusht', 'Zardushtiylik dinining asoschisi'),
  ('Saklar', 'Qadimgi ko‘chmanchi chorvador qabilalar'),
 ]),
 ('soz-uygonish', '7-sinf · Sharq Uyg‘onish davri allomalari', [
  ('Xorazmiy', '«Al-jabr» asari muallifi, algebra asoschisi'),
  ('Beruniy', '«Hindiston» va «Qadimgi xalqlardan qolgan yodgorliklar» muallifi'),
  ('Ibn Sino', '«Tib qonunlari» muallifi'),
  ('Forobiy', '«Ikkinchi muallim» – faylasuf'),
  ('Farg‘oniy', 'Nil daryosi suv o‘lchagichini (miqyosi) qurgan astronom'),
  ('Buxoriy', '«Al-Jome’ as-sahih» hadislar to‘plami muallifi'),
  ('Termiziy', 'Hadis ilmining olti ishonchli to‘plamidan biri muallifi'),
  ('Ma’mun', 'Xorazmdagi «Ma’mun akademiyasi» homiysi'),
  ('Bayt ul-hikma', 'Bag‘doddagi «Donishmandlik uyi»'),
  ('Rasadxona', 'Osmon jismlarini kuzatadigan maskan'),
 ]),
 ('soz-temur', '7-sinf · Amir Temur va temuriylar', [
  ('Temur', 'Sohibqiron, 1370-yilda Movarounnahrda hokimiyatni qo‘lga olgan'),
  ('Kesh', 'Amir Temur tug‘ilgan shahar (Shahrisabz)'),
  ('Anqara', '1402-yilda Temur Boyazidni yenggan jang joyi'),
  ('Ulug‘bek', 'Samarqanddagi rasadxona asoschisi'),
  ('Navoiy', '«Xamsa» muallifi, buyuk shoir'),
  ('Boburnoma', 'Zahiriddin Muhammad Bobur xotiralari'),
  ('Tuzuklar', '«Temur tuzuklari» – davlatni boshqarish qoidalari'),
  ('Oqsaroy', 'Shahrisabzdagi Temurning ulkan saroyi'),
  ('Hirot', 'Shohrux va Husayn Boyqaro poytaxti'),
  ('Shohrux', 'Temurning o‘g‘li, poytaxtni Hirotga ko‘chirgan'),
  ('Qurultoy', 'Muhim masalalar hal qilinadigan kengash'),
 ]),
 ('soz-mogul', '7-sinf · Mo‘g‘ullar imperiyasi', [
  ('Chingizxon', '1206-yilda qurultoyda xon deb e’lon qilingan'),
  ('Ulus', 'Chingizxon farzandlariga bo‘lib berilgan hudud'),
  ('Keshik', 'Chingizxonning maxsus gvardiyasi'),
  ('Yasa', 'Chingizxon qonunlari to‘plami'),
  ('O‘tror', '1219–1220-yillarda mo‘g‘ullarga qarshi uzoq turgan shahar'),
  ('Jaloliddin', 'Mo‘g‘ullarga qarshi qahramonona kurashgan Xorazmshoh'),
  ('Botu', 'Oltin O‘rdaga asos solgan Chingizxon nabirasi'),
  ('Qoraqurum', 'Mo‘g‘ullar imperiyasi poytaxti'),
  ('Tarobiy', '1238-yilda Buxoroda qo‘zg‘olon ko‘targan hunarmand'),
  ('Yorliq', 'Xon tomonidan beriladigan farmon, ruxsatnoma'),
  ('Chig‘atoy', 'Movarounnahr berilgan Chingizxon o‘g‘li'),
 ]),
 ('soz-ortaasr', '7-sinf · O‘rta asrlar Yevropasi', [
  ('Konung', 'German qabilasi boshlig‘i'),
  ('Feod', 'Harbiy xizmat sharti bilan berilgan merosiy yer-mulk'),
  ('Vassal', 'Senyordan yer olib, unga xizmat qilgan feodal'),
  ('Ritsar', 'Otliq og‘ir qurollangan jangchi'),
  ('Sex', 'Hunarmandlar uyushmasi'),
  ('Ratusha', 'Shahar kengashi binosi'),
  ('Salib', '«Muqaddas yerlar» uchun Sharqqa yurishlar – salib yurishlari'),
  ('Papa', 'Katolik cherkovi boshlig‘i'),
  ('Qal’a', 'Feodalning mustahkam qo‘rg‘oni'),
  ('Drujina', 'Germanlar va slavyanlardagi harbiy bo‘linma'),
  ('Marka', 'Chegara viloyati'),
  ('Vizantiya', 'Sharqiy Rim imperiyasi'),
 ]),
 ('soz-xonlik', '8-sinf · O‘zbek xonliklari', [
  ('Buxoro', 'Shayboniylar, ashtarxoniylar, mang‘itlar poytaxti'),
  ('Xiva', 'Xorazm (Xiva) xonligi poytaxti'),
  ('Qo‘qon', 'Farg‘ona vodiysidagi xonlik poytaxti'),
  ('Shayboniy', 'Muhammad Shayboniyxon – Shayboniylar sulolasi asoschisi'),
  ('Amir', 'Mang‘itlar davrida Buxoro hukmdori unvoni'),
  ('Qushbegi', 'Buxoro amirligida eng yuqori mansabdor (bosh vazir)'),
  ('Mang‘it', 'Buxoro amirligidagi sulola'),
  ('Ark', 'Hukmdor qarorgohi bo‘lgan qal’a'),
  ('Ichan qal’a', 'Xivaning ichki shahri'),
  ('Otaliq', 'Buxoro xonligida xonning eng yaqin maslahatchisi – yuqori mansab'),
  ('Ming', 'Qo‘qon xonligini boshqargan sulola'),
 ]),
 ('soz-jahon9', '9-sinf · Jahon tarixi (XIX – XX asr boshi)', [
  ('Napoleon', '1804-yilda Fransiya imperatori deb e’lon qilingan sarkarda'),
  ('Vaterloo', '1815-yilda Napoleon uzil-kesil yengilgan jang'),
  ('Bismark', '«Temir kansler» – Germaniyani «temir va qon» bilan birlashtirgan'),
  ('Garibaldi', '«Qizil ko‘ylaklilar» yetakchisi, Italiyani birlashtirish qahramoni'),
  ('Linkoln', 'Fuqarolar urushi davrida qullikni bekor qilgan AQSh prezidenti'),
  ('Meydzi', '1868-yildan boshlangan Yaponiyadagi islohotlar davri'),
  ('Sipoy', 'Ingliz armiyasidagi hind askari – 1857–1859-yillar qo‘zg‘oloni ishtirokchisi'),
  ('Antanta', 'Angliya, Fransiya va Rossiya harbiy-siyosiy ittifoqi'),
  ('Luddit', 'Mashinalarni sindirgan ingliz ishchilari harakati qatnashchisi'),
  ('Kommuna', '1871-yilda Parijda tuzilgan ishchilar hukumati – Parij kommunasi'),
  ('Sarayevo', '1914-yilda Frans Ferdinand o‘ldirilgan shahar – Birinchi jahon urushiga bahona'),
 ]),
 ('soz-uz9', '9-sinf · O‘zbekiston tarixi (XIX – XX asr boshi)', [
  ('Jadid', '«Yangi» – usuli jadid maktablari va ma’rifatparvarlik harakati'),
  ('Behbudiy', 'Mahmudxo‘ja Behbudiy – «Padarkush» dramasi muallifi, jadidlar yetakchisi'),
  ('Avloniy', 'Abdulla Avloniy – «Turkiy guliston yoxud axloq» muallifi'),
  ('Fitrat', 'Abdurauf Fitrat – «Munozara» va «Hind sayyohi qissasi» muallifi'),
  ('Chernyayev', '1865-yilda Toshkentni bosib olgan rus generali'),
  ('Kaufman', 'Turkiston general-gubernatorligining birinchi general-gubernatori'),
  ('Turkiston', '1867-yilda tuzilgan general-gubernatorlik'),
  ('Dukchi', 'Dukchi Eshon – 1898-yilgi Andijon qo‘zg‘oloni rahbari'),
  ('Mardikor', '1916-yil farmoni bilan front orti ishlariga olinganlar – qo‘zg‘olonga sabab bo‘lgan'),
  ('Xudoyorxon', '1875-yilgi qo‘zg‘olondan keyin taxtdan ketgan Qo‘qon xoni'),
  ('Oyina', 'Behbudiy 1913–1915-yillarda chiqargan jurnal'),
 ]),
]

def tok(s):
    s = s.lower().replace('’', '‘').replace("'", '‘').replace('ʻ', '‘').replace('ʼ', '‘').replace('`', '‘')
    out, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch in 'go' and i + 1 < len(s) and s[i+1] == '‘': out.append(ch + '‘'); i += 2; continue
        if ch in 'cs' and i + 1 < len(s) and s[i+1] == 'h': out.append(ch + 'h'); i += 2; continue
        if re.match(r'[a-z]', ch): out.append(ch)
        i += 1
    return out

FILL = list('aaaabdeefghiiijkllmmnnoopqrrsssttuuvxyz') + ['ch', 'sh', 'g‘', 'o‘']

def build(pid, words):
    rnd = random.Random(pid)
    for attempt in range(500):
        g = [[None]*COLS for _ in range(ROWS)]; pos = []; ok = True
        for w, _ in sorted(words, key=lambda x: -len(tok(x[0]))):
            t = tok(w); placed = False
            for _ in range(400):
                d = rnd.choice('rd')
                r = rnd.randrange(ROWS - (len(t)-1 if d == 'd' else 0))
                c = rnd.randrange(COLS - (len(t)-1 if d == 'r' else 0))
                cells = [(r + (k if d == 'd' else 0), c + (k if d == 'r' else 0)) for k in range(len(t))]
                if all(g[y][x] in (None, t[k]) for k, (y, x) in enumerate(cells)):
                    for k, (y, x) in enumerate(cells): g[y][x] = t[k]
                    pos.append((w, r, c, d)); placed = True; break
            if not placed: ok = False; break
        if not ok: continue
        for y in range(ROWS):
            for x in range(COLS):
                if g[y][x] is None: g[y][x] = rnd.choice(FILL)
        # tasodifiy ikkinchi nusxa bo‘lmasin
        def count(t):
            n = 0
            for y in range(ROWS):
                for x in range(COLS):
                    for dy, dx in ((0, 1), (1, 0)):
                        if all(0 <= y+dy*k < ROWS and 0 <= x+dx*k < COLS and g[y+dy*k][x+dx*k] == t[k] for k in range(len(t))): n += 1
            return n
        if any(count(tok(w)) != 1 for w, _ in words): continue
        return g, {w: (r, c, d) for w, r, c, d in pos}
    raise SystemExit('joylab bo‘lmadi: ' + pid)

out = []
for pid, title, words in P:
    for w, _ in words: assert 2 <= len(tok(w)) <= min(ROWS, COLS), w
    g, pos = build(pid, words)
    out.append({'id': pid, 'title': title, 'grid': g,
                'words': [{'w': w, 't': tok(w), 'e': e, 'p': list(pos[w])} for w, e in words]})

fn = os.path.join(ROOT, 'questions.json')
D = json.load(open(fn, encoding='utf-8'))
D['sections']['qz_soz'] = {'puzzles': out}
open(fn, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')) + '\n')
print(len(out), 'ta jumboq,', sum(len(p['words']) for p in out), 'ta so‘z')
