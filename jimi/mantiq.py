"""Qiziqarli tarix → «Tarixiy mantiq» (sections.qz_mantiq).

Foydalanish (repo ildizidan):  python3 jimi/mantiq.py
5 ta to‘plam: xronologik tartib, ortiqchasini toping, sabab – oqibat, tarixiy o‘xshashlik (analogiya),
«uchrashishi mumkinmidi?» (anaxronizm). Savol formati: {q, a:[to‘g‘ri, ...], c:0, e}.
"""
import json, os, random, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
R = random.Random(2026)

# 1) Xronologik tartib: 4 ta voqea (yil, voqea) – to‘g‘ri tartib yil bo‘yicha
XR = [
 [(552,"Turk xoqonligining tashkil topishi"),(622,"Hijrat"),(751,"Talos jangi"),(875,"Nasr ibn Ahmadning Movarounnahr hukmdori bo‘lishi")],
 [(1206,"Temuchinning Chingizxon deb e’lon qilinishi"),(1220,"Buxoroning mo‘g‘ullar tomonidan egallanishi"),(1238,"Mahmud Torobiy qo‘zg‘oloni"),(1271,"Ma’sudbekning pul islohoti")],
 [(1365,"«Loy jangi»"),(1370,"Amir Temurning Movarounnahr amiri deb e’lon qilinishi"),(1395,"Terek bo‘yidagi jang"),(1402,"Anqara jangi")],
 [(1409,"Ulug‘bekning Movarounnahr hokimi etib tayinlanishi"),(1428,"Abulxayrxonning xon deb e’lon qilinishi"),(1469,"Husayn Boyqaroning Hirot taxtiga o‘tirishi"),(1507,"Shayboniyxonning Hirotni egallashi")],
 [(1483,"Boburning tug‘ilishi"),(1501,"Saripul jangi"),(1512,"G‘ijduvon jangi"),(1526,"Panipat jangi")],
 [(476,"G‘arbiy Rim imperiyasining qulashi"),(496,"Xlodvigning xristianlikni qabul qilishi"),(732,"Puate jangi"),(800,"Karl Buyukning imperator bo‘lishi")],
 [(843,"Verden shartnomasi"),(962,"Muqaddas Rim imperiyasining tashkil topishi"),(1054,"Cherkovning bo‘linishi"),(1066,"Gastings jangi")],
 [(1095,"Klermon sobori"),(1099,"Salibchilarning Quddusni egallashi"),(1187,"Salohiddinning Quddusni qaytarib olishi"),(1204,"Konstantinopolning salibchilar tomonidan talanishi")],
 [(1215,"Buyuk erkinliklar xartiyasi"),(1302,"Fransiyada ilk General shtatlar"),(1337,"Yuz yillik urushning boshlanishi"),(1429,"Janna d’Arkning Orleanni ozod qilishi")],
 [(1453,"Konstantinopolning Usmonlilar tomonidan fath etilishi"),(1492,"Kolumbning Amerikaga yetib kelishi"),(1498,"Vasko da Gamaning Hindistonga yetishi"),(1517,"Lyuterning 95 tezisi")],
 [(1519,"Magellan sayohatining boshlanishi"),(1543,"Kopernik ta’limotining e’lon qilinishi"),(1640,"Angliya inqilobining boshlanishi"),(1776,"AQSH Mustaqillik deklaratsiyasi")],
 [(1789,"Bastiliyaning olinishi"),(1815,"Vaterloo jangi"),(1861,"Rossiyada krepostnoylikning bekor qilinishi"),(1871,"Germaniya imperiyasining e’lon qilinishi")],
 [(1914,"Birinchi jahon urushining boshlanishi"),(1922,"SSSRning tashkil topishi"),(1939,"Ikkinchi jahon urushining boshlanishi"),(1945,"BMTning tashkil topishi")],
 [(1709,"Qo‘qon xonligining tashkil topishi"),(1756,"Buxoroda mang‘itlar sulolasining hokimiyatga kelishi"),(1804,"Xiva xonligida Eltuzarning xon deb e’lon qilinishi"),(1868,"Buxoro amirligining Rossiyaga qaram bo‘lishi")],
 [(1991,"O‘zbekiston mustaqilligining e’lon qilinishi"),(1992,"O‘zbekiston Konstitutsiyasining qabul qilinishi"),(1996,"«Amir Temur yili»"),(2017,"Harakatlar strategiyasining qabul qilinishi")],
]

# 2) Ortiqchasini toping: (savol mavzusi, 3 ta mos, ortiqcha, izoh)
ORT = [
 ("Somoniylar hukmdorlari", ["Ismoil Somoniy","Nasr II","Nuh ibn Mansur"], "Mahmud G‘aznaviy", "Mahmud G‘aznaviy – G‘aznaviylar hukmdori."),
 ("Temuriylar", ["Shohrux","Mirzo Ulug‘bek","Husayn Boyqaro"], "Abulxayrxon", "Abulxayrxon – shayboniy, ko‘chmanchi o‘zbeklar xoni."),
 ("Beruniy asarlari", ["«Qadimgi xalqlardan qolgan yodgorliklar»","«Hindiston»","«Qonuni Ma’sudiy»"], "«Tib qonunlari»", "«Tib qonunlari» – Ibn Sino asari."),
 ("Alisher Navoiy asarlari", ["«Xamsa»","«Mahbub ul-qulub»","«Lison ut-tayr»"], "«Boburnoma»", "«Boburnoma» – Bobur asari."),
 ("Amir Temur qurdirgan obidalar", ["Oqsaroy","Bibixonim masjidi","Go‘ri Amir"], "Ismoil Somoniy maqbarasi", "Ismoil Somoniy maqbarasi IX–X asrlarda qurilgan."),
 ("Uyg‘onish davri rassomlari", ["Leonardo da Vinchi","Mikelanjelo","Rafael"], "Martin Lyuter", "Lyuter – Reformatsiya yetakchisi."),
 ("Buyuk geografik kashfiyotchilar", ["Xristofor Kolumb","Vasko da Gama","Fernan Magellan"], "Nikolay Kopernik", "Kopernik – astronom, geliotsentrik ta’limot muallifi."),
 ("Salib yurishlari bilan bog‘liq shaxslar", ["Urban II","Richard Sherdil","Salohiddin"], "Karl Buyuk", "Karl Buyuk salib yurishlaridan ancha oldin (VIII–IX asr) yashagan."),
 ("Turonlik muhaddislar va ulamolar", ["Imom al-Buxoriy","Abu Iso at-Termiziy","Abu Mansur al-Moturidiy"], "Firdavsiy", "Firdavsiy – «Shohnoma» muallifi, shoir."),
 ("Xorazmshohlar", ["Otsiz","Takash","Alovuddin Muhammad"], "Sobuqtegin", "Sobuqtegin – G‘aznaviylar hukmdori."),
 ("Mo‘g‘ul bosqiniga qarshi kurashganlar", ["Temur Malik","Najmiddin Kubro","Jaloliddin Manguberdi"], "Mahmud Yalavoch", "Mahmud Yalavoch mo‘g‘ullar xizmatida bo‘lgan noib."),
 ("Arab xalifaligi sulolalari", ["Roshid xalifalar","Umaviylar","Abbosiylar"], "Karolinglar", "Karolinglar – franklar sulolasi."),
 ("Ulug‘bek rasadxonasi olimlari", ["Qozizoda Rumiy","G‘iyosiddin Jamshid Koshiy","Ali Qushchi"], "Kamoliddin Behzod", "Behzod – Hirotlik musavvir."),
 ("Xonliklar poytaxtlari (XVIII–XIX asr)", ["Buxoro","Xiva","Qo‘qon"], "Samarqand", "Samarqand bu davrda xonlik poytaxti bo‘lmagan."),
 ("Ixtirolar – Xitoy", ["Qog‘oz","Porox","Kompas"], "Kitob bosish dastgohi (Gutenberg)", "Gutenberg dastgohi – Germaniyada XV asrda."),
]

# 3) Sabab – oqibat: (savol, to‘g‘ri, [noto‘g‘rilar], izoh)
SO = [
 ("O‘tror fojiasi (1218) qanday oqibatga olib keldi?","Chingizxonning Xorazmshohlar davlatiga yurishiga",["Abbosiylar xalifaligining tugashiga","Somoniylar davlatining qulashiga","Talos jangiga"],"Karvonning talanishi mo‘g‘ullar bosqiniga bahona bo‘ldi."),
 ("Muhammad Xorazmshohning qo‘shinni shaharlarga bo‘lib yuborishi qanday natija berdi?","Mo‘g‘ullar shaharlarni birma-bir egalladi",["Mo‘g‘ullar chekinishga majbur bo‘ldi","Xorazmshoh Chingizxon bilan ittifoq tuzdi","Qoraxitoylar yengildi"],"Tarqoq kuchlar bilan mudofaa samara bermadi."),
 ("Anqara jangi (1402) Yevropa uchun qanday ahamiyatga ega bo‘ldi?","Yevropa turk xavfidan vaqtincha qutuldi",["Yevropa mo‘g‘ullar tomonidan bosib olindi","Salib yurishlari boshlandi","Vizantiya darhol qulab tushdi"],"Boyazid I yengilgach, Usmonlilar hujumi to‘xtab qoldi."),
 ("Usmonlilarning Sharq savdo yo‘llarini to‘sib qo‘yishi nimaga turtki berdi?","Yangi dengiz yo‘llarini izlashga – geografik kashfiyotlarga",["Salib yurishlariga","Yuz yillik urushga","Reformatsiyaga"],"Yevropaliklar Hindistonga dengiz yo‘lini izladi."),
 ("Amerikadan oltin va kumushning ko‘plab keltirilishi Yevropada nimaga sabab bo‘ldi?","«Narxlar inqilobi»ga",["Feodalizmning kuchayishiga","Salib yurishlariga","Kitob bosishning ixtiro qilinishiga"],"Qimmatbaho metall ko‘payib, narxlar keskin oshdi."),
 ("Indulgensiya savdosi qanday harakatni keltirib chiqardi?","Reformatsiyani",["Rekonkistani","Uyg‘onishni","Jakeriyani"],"1517-yilda Lyuter indulgensiyaga qarshi chiqdi."),
 ("Ulug‘bekning o‘ldirilishi qanday natija berdi?","Temuriylar saltanatida taxt uchun kurash kuchaydi",["Rasadxona kengaytirildi","Temuriylar Hindistonni egalladi","Mo‘g‘ullar bosqini boshlandi"],"Abdullatif davridan keyin saltanat parchalana boshladi."),
 ("Arab xalifaligida og‘ir soliqlar va zulm qanday oqibatga olib keldi?","Muqanna va boshqa qo‘zg‘olonlarga",["Turk xoqonligining tashkil topishiga","Salib yurishlariga","Eftaliylarning kelishiga"],"VIII asrda qator xalq qo‘zg‘olonlari ko‘tarildi."),
 ("Dandanakan jangi (1040) natijasida nima sodir bo‘ldi?","Saljuqiylar davlati tashkil topdi",["Qoraxoniylar davlati tugadi","Somoniylar Xurosonni egalladi","Bag‘dod mo‘g‘ullarga o‘tdi"],"Saljuqiylar G‘aznaviylarni yengdi."),
 ("Gutenberg kitob bosish dastgohini ixtiro qilishi nimaga olib keldi?","Kitoblar arzonlashib, bilim tez tarqaldi",["Kitoblar faqat monastirlarda ko‘chirila boshlandi","Lotin tili taqiqlandi","Universitetlar yopildi"],"Bosma kitob Uyg‘onish va Reformatsiya g‘oyalarini yoydi."),
 ("Xalqlarning buyuk ko‘chishi qanday natija berdi?","G‘arbiy Rim imperiyasi qulab, german qirolliklari paydo bo‘ldi",["Vizantiya qulab tushdi","Arab xalifaligi tashkil topdi","Salib yurishlari boshlandi"],"476-yilda G‘arbiy Rim quladi."),
 ("Verden shartnomasi (843) qanday oqibatga olib keldi?","Fransiya, Germaniya va Italiyaning shakllanishiga asos bo‘ldi",["Angliyaning birlashuviga","Ispaniyaning tashkil topishiga","Kiyev Rusining paydo bo‘lishiga"],"Karl imperiyasi uchga bo‘lindi."),
 ("Shayboniyxonning Marv yaqinida halok bo‘lishi (1510) nimaga yo‘l ochdi?","Boburning Samarqandni vaqtincha qaytarib olishiga",["Amir Temur davlatining tashkil topishiga","Mo‘g‘ullar bosqiniga","Qo‘qon xonligining tashkil topishiga"],"1511-yilda Bobur Eron yordamida Samarqandni oldi."),
 ("Mo‘g‘ullar bosqinining iqtisodiy oqibati qaysi?","Shaharlar vayron bo‘lib, sug‘orish tizimi buzildi",["Ipak yo‘li savdosi keskin kuchaydi","Yangi shaharlar ko‘plab qurildi","Soliqlar bekor qilindi"],"Urganch to‘g‘oni buzilib, shahar suv ostida qoldi."),
 ("Sotuq Bug‘roxonning islomni qabul qilishi qanday natija berdi?","Islom turkiy xalqlar orasida keng tarqaldi",["Buddaviylik davlat dini bo‘ldi","Qoraxoniylar arablarga bo‘ysundi","Turk xoqonligi tashkil topdi"],"Qoraxoniylar islomni davlat dini deb e’lon qildi."),
]

# 4) Tarixiy o‘xshashlik: A : B = C : ?  (A, B, C, to‘g‘ri, [noto‘g‘rilar], izoh)
AN = [
 ("Xorazmiy","algebra","Ibn Sino","tibbiyot",["astronomiya","geodeziya","musiqa"],"Ibn Sino – «Tib qonunlari» muallifi."),
 ("Amir Temur","Samarqand","Husayn Boyqaro","Hirot",["Buxoro","Tabriz","G‘azna"],"Poytaxtlar."),
 ("Navoiy","«Xamsa»","Bobur","«Boburnoma»",["«Shohnoma»","«Qutadg‘u bilig»","«Zafarnoma»"],"Muallif va asar."),
 ("Kolumb","Amerika","Vasko da Gama","Hindistonga dengiz yo‘li",["Yaxshi Umid burni","Avstraliya","dunyo bo‘ylab sayohat"],"Kashfiyotchi va kashfiyot."),
 ("Usmonlilar","Istanbul","Abbosiylar","Bag‘dod",["Damashq","Qohira","Makka"],"Davlat va poytaxt."),
 ("Yaponiya","syogun","Rus","knyaz",["xoqon","bazilevs","ixshid"],"Hukmdor unvonlari."),
 ("Vizantiya","bazilevs","Sug‘d","ixshid",["afshin","yabg‘u","xutba"],"Hukmdor unvonlari."),
 ("1370","Amir Temur davlati","1526","Boburiylar saltanati",["Usmonli davlati","Shayboniylar davlati","Safaviylar davlati"],"Yil va tashkil topgan davlat."),
 ("Lyuter","Reformatsiya","Leonardo da Vinchi","Uyg‘onish",["Rekonkista","Salib yurishlari","Ma’rifatparvarlik"],"Shaxs va harakat."),
 ("Ulug‘bek","rasadxona","Ma’mun","«Bayt al-hikma»",["Oqsaroy","Minorai Kalon","Raboti Malik"],"Hukmdor va ilm markazi."),
 ("Jizya","jon solig‘i","Xiroj","yer solig‘i",["savdo boji","chorva solig‘i","harbiy majburiyat"],"Soliq va mazmuni."),
 ("Al-Farg‘oniy","Alfraganus","Ibn Sino","Avitsenna",["Alfarabius","Algoritmi","Alberuni"],"Allomalarning Yevropadagi nomi."),
 ("Kulikovo jangi","1380","Gastings jangi","1066",["1215","1453","1099"],"Jang va yili."),
 ("Ispaniya","konkistador","Yaponiya","samuray",["rajput","ritsar","yangichari"],"Jangchi nomlari (mamlakatga ko‘ra)."),
 ("Zardushtiylik","«Avesto»","Islom","Qur’on",["Injil","Tavrot","Veda"],"Din va muqaddas kitob."),
]

# 5) Uchrashishi mumkinmidi? (shaxs, tug‘ilgan, vafot)
P = [("Amir Temur",1336,1405),("Mirzo Ulug‘bek",1394,1449),("Alisher Navoiy",1441,1501),("Bobur",1483,1530),("Ibn Sino",980,1037),
     ("Beruniy",973,1048),("Xorazmiy",783,850),("Forobiy",873,950),("Chingizxon",1155,1227),("Jaloliddin Manguberdi",1198,1231),
     ("Kolumb",1451,1506),("Leonardo da Vinchi",1452,1519),("Martin Lyuter",1483,1546),("Janna d’Ark",1412,1431),("Mahmud G‘aznaviy",971,1030),
     ("Husayn Boyqaro",1438,1506),("Shayboniyxon",1451,1510),("Imom al-Buxoriy",810,870),("Najmiddin Kubro",1145,1221),("Kamoliddin Behzod",1455,1536),
     ("Jomiy",1414,1492),("Boyazid I",1360,1403),("Klavixo",1350,1412),("Marko Polo",1254,1324)]

def tl(x): return [{"id": None, "title": None, "questions": x}]

def xronologik():
    out = []
    for ev in XR:
        sh = ev[:]; R.shuffle(sh)
        lab = {e: i + 1 for i, e in enumerate(sh)}
        right = ", ".join(str(lab[e]) for e in sorted(ev))
        perms = [", ".join(map(str, p)) for p in itertools.permutations([1, 2, 3, 4])]
        perms.remove(right); wr = R.sample(perms, 3)
        q = "Voqealarni xronologik tartibda joylashtiring:\n" + "\n".join(f"{lab[e]}) {e[1]}" for e in sh)
        out.append({"q": q, "a": [right] + wr, "c": 0, "e": "; ".join(f"{y} – {t}" for y, t in sorted(ev)) + "."})
    return out

def ortiqcha():
    out = []
    for t, ok, odd, e in ORT:
        q = f"Mantiqiy qatorda ortiqchasini toping ({t}):"
        out.append({"q": q, "a": [odd] + ok, "c": 0, "e": e})
    return out

def sabab():
    return [{"q": q, "a": [r] + w, "c": 0, "e": e} for q, r, w, e in SO]

def analog():
    return [{"q": f"Tarixiy o‘xshashlikni toping:\n{a} → {b}\n{c} → ?", "a": [d] + w, "c": 0, "e": f"{a} – {b}, {c} – {d}. {e}"} for a, b, c, d, w, e in AN]

def meet(x, y): return x[1] + 10 <= y[2] and y[1] + 10 <= x[2]   # ikkalasi ham ≥10 yoshda bo‘lgan vaqt bor

def uchrash():
    out, used = [], set()
    pairs = [(x, y) for x, y in itertools.combinations(P, 2)]
    yes = [p for p in pairs if meet(*p)]; no = [p for p in pairs if not meet(*p)]
    R.shuffle(yes); R.shuffle(no)
    yi = ni = 0
    for i in range(15):
        if i % 2 == 0:   # qaysi juftlik uchrasha OLMASdi?
            r = no[ni]; ni += 1; w = yes[yi:yi + 3]; yi += 3; ask = "Qaysi tarixiy shaxslar bir davrda yashamagan, ya’ni hayotda uchrasha olmas edi?"
        else:            # qaysi juftlik uchrashishi MUMKIN edi?
            r = yes[yi]; yi += 1; w = no[ni:ni + 3]; ni += 3; ask = "Qaysi tarixiy shaxslar bir davrda yashagan, ya’ni o‘zaro uchrashishi mumkin edi?"
        f = lambda p: f"{p[0][0]} va {p[1][0]}"
        e = "; ".join(f"{a} ({b}–{c})" for a, b, c in r) + "."
        out.append({"q": ask, "a": [f(r)] + [f(p) for p in w], "c": 0, "e": e})
    return out

TOP = [("qz_mantiq1", "Xronologik tartib", xronologik()),
       ("qz_mantiq2", "Ortiqchasini toping", ortiqcha()),
       ("qz_mantiq3", "Sabab – oqibat", sabab()),
       ("qz_mantiq4", "Tarixiy o‘xshashlik", analog()),
       ("qz_mantiq5", "Uchrashishi mumkinmidi?", uchrash())]

if __name__ == "__main__":
    p = os.path.join(ROOT, "questions.json"); d = json.load(open(p))
    for _, _, qs in TOP:
        for q in qs: assert len(q["a"]) == 4 and len(set(q["a"])) == 4, q
    d["sections"]["qz_mantiq"] = {"topics": [{"id": i, "title": t, "questions": qs} for i, t, qs in TOP]}
    open(p, "w").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")
    print("qz_mantiq:", sum(len(x[2]) for x in TOP), "savol")
