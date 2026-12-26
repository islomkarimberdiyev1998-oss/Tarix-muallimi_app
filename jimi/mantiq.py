"""Qiziqarli tarix → «Tarixiy mantiq» (sections.qz_mantiq).

Foydalanish (repo ildizidan):  python3 jimi/mantiq.py
Har savol – rasm (img/qz/mantiq/mN.jpg) + savol; javob yoziladi (`w` – qabul qilinadigan javoblar,
birinchisi ko‘rsatiladigan to‘g‘ri javob). Savol matni hammasida bir xil – «Ushbu suratda nima tasvirlangan?»;
Q dagi matn – muallif uchun eslatma. Har to‘g‘ri javob 1 ball (b:1, pm = savollar soni). Bo‘lim to‘liq qayta yoziladi.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

Q = [
 (1, "Amir Temur tomonidan qurilgan ushbu bog‘ni toping.",
  ["Bog‘i Chinor", "Chinor bog‘i", "Bogi chinor", "Chinorbog"],
  "Bog‘i Chinor – Amir Temur Samarqand atrofida barpo ettirgan bog‘lardan biri; Klavixo Temur bog‘larini ta’riflab yozgan."),
 (2, "Hamma narsa vaqtdan qo‘rqadi. Vaqt esa ...?",
  ["Piramidalar", "Piramidalardan", "piramida", "vaqt va piramidalar", "ehromlardan", "ehrom", "Misr piramidalaridan"],
  "Arab maqoli: «Dunyodagi hamma narsa vaqtdan qo‘rqadi, vaqt esa piramidalardan qo‘rqadi»."),
 (3, "Tarixda XIV asrda bo‘lib o‘tgan ushbu jangni toping.",
  ["Loy jangi", "loy"],
  "1365-yil 22-mayda Chirchiq bo‘yida jala tufayli maydon botqoqqa aylangan; Amir Temur va Amir Husayn Ilyosxo‘jadan yengilgan."),
 (4, "Ushbu suratlarda qaysi urush haqida gap ketmoqda?",
  ["Yuz yillik urush", "100 yillik urush", "yuzyillik urush", "yuz yillik"],
  "Yuz yillik urush (1337–1453) – Angliya va Fransiya o‘rtasida: Kresi (1346), Puate (1356), Azenkur (1415), Truaya shartnomasi (1420)."),
 (5, "Ushbu holat Afrikada qanday ma’noni bildiradi?",
  ["So‘zsiz savdo", "sozsiz savdo", "jim savdo", "soqov savdo", "sukut savdosi", "ovozsiz savdo"],
  "So‘zsiz (jim) savdo: savdogarlar tuz va mollarini qoldirib, baraban chalib ketishgan; mahalliy aholi yoniga oltin qo‘ygan. Tomonlar yuzma-yuz ko‘rishmagan."),
 (6, "Suratda qanday voqea va kimlar tasvirlangan?",
  ["Yangicharlar", "yangicharilar", "yangichari", "yanichar", "yanicharlar", "devshirme"],
  "Devshirme: Bolqondagi xristian oilalaridan olingan bolalar islomga o‘tkazilib, harbiy ta’lim olgan va sultonning piyoda qo‘shini – yangicharlar bo‘lgan."),
 (7, "2026-yil va oq bo‘ri – bu nimaning belgisi?",
  ["O‘zbekistonning jahon chempionatiga chiqqani", "jahon chempionati", "jahon chempionatiga chiqqanligi", "jahon chempionatiga chiqdi", "chempionat", "world cup", "mundial"],
  "O‘zbekiston futbol terma jamoasi («Oq bo‘rilar») tarixda birinchi marta 2026-yilgi jahon chempionatiga yo‘llanma oldi."),
 (8, "Rivoyatga ko‘ra, bu maqbara mo‘g‘ullar bosqini paytida tuproq bilan ko‘mib yashirilgan. U qaysi viloyatda joylashgan?",
  ["Ismoil Somoniy maqbarasi", "Somoniylar maqbarasi", "Ismoil Somoniy", "Buxoro", "Buxoroda"],
  "Ismoil Somoniy maqbarasi (IX–X asrlar) Buxoro shahrida; asrlar davomida tuproq ostida qolib, XX asrda qazib ochilgan."),
 (9, "Xristian dinini qabul qilmagan, «Ispanlar boradigan jannatga bormayman» degan Kuba milliy qahramoni kim?",
  ["Atuey (Kuba milliy qahramoni)", "Atuey", "Atoy", "Xatuey", "Hatuey", "Atuei"],
  "Atuey 1512-yilda ispan konkistadorlari tomonidan gulxanda yoqilgan; Kubada milliy qahramon sifatida e’zozlanadi."),
 (10, "Quyidagi ixtirolarni qilgan shaxsning ismi nima?",
  ["Leonardo da Vinchi", "Leonardo", "da Vinchi", "Leonardo da Vinci"],
  "Leonardo da Vinchi (1452–1519) daftarlarida tank, vertolyot, parashyut, g‘avvos kiyimi kabi yuzlab ixtiro chizmalari saqlangan."),
 (11, "Varrak yordamida ixtiro qilayotgan kishining ismi nima?",
  ["Benjamin Franklin", "Franklin", "Bendjamin Franklin", "Frenklin", "Benjamin"],
  "Benjamin Franklin 1752-yilda varrak tajribasi bilan chaqmoq elektr ekanini isbotlagan va yashinqaytargichni ixtiro qilgan."),
 (12, "Hammurapi qonunlari", ["Hammurapi qonunlari", "Hammurapi", "Hammurabi", "Xammurapi"],
  "Bobil podshosi Hammurapi (mil. avv. XVIII asr) qonunlari qora tosh ustunga o‘yib yozilgan; «ko‘zga ko‘z, tishga tish» tamoyili asosida jazo belgilangan."),
 (13, "BBC: o‘zbek otaxoni – Xorazmiy", ["Al-Xorazmiy", "Xorazmiy", "Muhammad ibn Muso al-Xorazmiy", "Alxorazmiy"],
  "BBC materialiga ko‘ra, har bir smartfon ichida «o‘zbek otaxoni» – al-Xorazmiy o‘tiribdi: uning nomidan «algoritm» atamasi kelib chiqqan."),
 (14, "Tustar qal’asi va noma’lum kishi", ["Tustar qal’asining egallanishi", "Tustar", "Shushtar", "Tustar qal’asi", "noma’lum kishi"],
  "Sa’d ibn Abu Vaqqos qo‘shini Tustar qal’asini 6 oy egallay olmagan, oziq-ovqat tugay boshlagan. Shunda niqobli noma’lum kishi kelib, uni palaxmon bilan qal’a ichiga otishni so‘ragan, ichkaridan darvozani ochgan va qal’a egallangan. O‘ljaning katta qismi unga tegishi kerak bo‘lsa-da, u kelmagan; «Kim bo‘ysunmasa, amirga osiy bo‘ladi» deyilgach kelib, o‘z shartini aytgan va tarixda noma’lum shaxs bo‘lib qolgan (7-sinf Jahon tarixi)."),
 (15, "Amir Temurning O‘trorda vafoti", ["Amir Temurning O‘trorda vafoti", "Amir Temur", "Temur", "O‘tror", "Temurning vafoti"],
  "Amir Temur Xitoyga yurish paytida, 1405-yil 18-fevralda qishki O‘trorda kasallanib vafot etgan."),
 (16, "Iso jamiyati (iyezuitlar)", ["Iyezuitlar", "Iso jamiyati", "iezuitlar", "iyezuit", "Ignatiy Loyola"],
  "Iyezuitlar ordeni – «Iso jamiyati» (1540, Ignatiy Loyola). Ular: «Cherkov oq narsani qora desa, qora deb qabul qilishimiz kerak», – deb uqtirgan."),
 (17, "Marko Polo Xitoyda", ["Marko Polo", "Marco Polo", "Polo"],
  "Venetsiyalik sayyoh Marko Polo XIII asr oxirida 17 yil Xubilayxon saroyida bo‘lgan va Xitoy haqida «Kitob» yozib qoldirgan."),
 (18, "Diogen va Aleksandr Makedonskiy", ["Diogen va Aleksandr Makedonskiy suhbati", "Diogen", "Aleksandr Makedonskiy", "Iskandar", "Makedonskiy"],
  "Rivoyatga ko‘ra, Aleksandr bochkada yashagan faylasuf Diogendan nima istashini so‘raganda, u: «Quyoshni to‘sib turma», – degan."),
 (19, "Gerodot – tarixning otasi", ["Gerodot", "tarixning otasi", "Herodot"],
  "Yunon tarixchisi Gerodot (mil. avv. V asr) «Tarix» asarini yozgan; Sitseron uni «tarixning otasi» deb atagan."),
 (20, "Toshkent deklaratsiyasi", ["Toshkent deklaratsiyasi", "Toshkent deklaratsiyasining qabul qilinishi", "Toshkent uchrashuvi"],
  "1966-yil yanvarida Toshkentda Hindiston va Pokiston rahbarlari urushni to‘xtatish haqidagi «Toshkent deklaratsiyasi»ni imzolagan."),
 (21, "Yunonlarning O‘rta Osiyoga yurishi", ["Yunonlarning O‘rta Osiyoga yurishi", "yunon-makedon yurishi", "Aleksandr yurishi", "Makedoniyalik Aleksandr yurishi", "yunonlar yurishi"],
  "Mil. avv. 329–327-yillarda Aleksandr Makedonskiy qo‘shini O‘rta Osiyoga yurish qilgan; Spitamen boshchiligida mahalliy xalq qattiq qarshilik ko‘rsatgan."),
 (22, "Sahrodagi bo‘ron", ["Sahrodagi bo‘ron", "Cho‘ldagi bo‘ron", "Desert Storm", "sahro bo‘roni", "bo‘ron"],
  "«Sahrodagi bo‘ron» – 1991-yil AQSh boshchiligidagi koalitsiyaning Iroqqa qarshi Quvaytni ozod qilish operatsiyasi."),
 (23, "Arab bahori", ["Arab bahori", "Arab bahori voqealari"],
  "«Arab bahori» – 2010–2012-yillarda Tunis, Misr, Liviya, Yaman, Suriya va boshqa arab davlatlarida bo‘lgan norozilik va inqiloblar to‘lqini."),
 (24, "Angela Merkel", ["Angela Merkel", "Merkel"],
  "Angela Merkel 2005–2021-yillarda Germaniya federal kansleri bo‘lgan – bu lavozimdagi birinchi ayol."),
 (25, "Brexit", ["Brexit", "Breksit", "Britaniyaning Yevropa Ittifoqidan chiqishi"],
  "Brexit – Buyuk Britaniyaning Yevropa Ittifoqidan chiqishi: 2016-yilgi referendumdan so‘ng 2020-yil 31-yanvarda rasman chiqdi."),
 (26, "Falastinlik ayol va bolalarni davolash", ["Falastinlik ayol va bolalarni davolashga olib kelish", "Falastin", "G‘azo", "falastinlik ayol va bolalar", "falastinliklar", "gazo"],
  "O‘zbekiston 100 nafar falastinlik ayol va bolani davolash uchun Toshkentga olib keldi – insonparvarlik yordami."),
 (27, "Parij Olimpiadasi 2024", ["Parij Olimpiadasi 2024 sovrindorlari", "Parij Olimpiadasi", "Olimpiada 2024", "Parij 2024", "Olimpiada"],
  "2024-yilgi Parij Olimpiadasida O‘zbekiston sportchilari 8 ta oltin, 2 ta kumush va 3 ta bronza medal qo‘lga kiritgan."),
 (28, "Samarqanddagi hunarmandchilik bozorlari", ["Hunarmandchilik bozorlari", "hunarmandlar bozori", "rastalar", "bozorlar", "Antoni Jenkinson"],
  "Ingliz sayyohi Antoni Jenkinson ma’lumotiga ko‘ra, Samarqandda har bir hunar (kulolchilik, to‘qimachilik, zargarlik, o‘ymakorlik) bozori alohida bo‘lib, ular bir-biriga aralashmagan."),
 (29, "Arab Muhammadxon davridagi voqea", ["Arab Muhammadxon davridagi voqea", "Arab Muhammadxon", "Abulg‘ozi Bahodirxon", "Abulg‘ozi", "Xiva xonligi"],
  "Abulg‘ozi Bahodirxonning yozishicha, Arab Muhammadxon davrida 1000 ayol, 1000 qiz va 1000 aravaga ortilgan o‘ljani olib ketayotganlar tutib olinib, yo‘q qilingan."),
 (30, "Oltin beshik hikoyasi", ["Oltin beshik", "Oltin beshik hikoyasi", "oltin beshik rivoyati", "oltin beshik afsonasi"],
  "Afsonaga ko‘ra, Zahiriddin Muhammad Bobur Farg‘ona orqali ketayotganda kanizaklaridan biri o‘g‘il tug‘adi; chaqaloqni oltin beshikka solib, o‘sha yerda qoldirib ketishadi. Uni o‘zbeklarning ming urug‘i topib olgan – Qo‘qon xonlari (minglar sulolasi) o‘zlarini shu bola avlodi deb hisoblagan."),
 (31, "Abdullaxon va Modarixon madrasalari", ["Qo‘sh madrasa", "Abdullaxon madrasasi", "Modarixon madrasasi", "Abdullaxon va Modarixon madrasalari", "Kosh madrasa"],
  "Buxorodagi Qo‘sh madrasa: Abdullaxon II onasi sharafiga Modarixon madrasasini (1566–1567), ro‘parasida o‘z nomidagi madrasani (1588–1590) qurdirgan; hurmat belgisi sifatida ona madrasasi sal balandroq tasvirlangan."),
 (32, "Movlonzodani Amir Temur qutqarishi", ["Movlonzodani Amir Temur qutqarishi", "Movlonzoda", "Mavlonozoda", "Mavlonzoda", "sarbadorlar", "Movlonzodaning qutqarilishi"],
  "1366-yilda Amir Husayn Samarqand sarbadorlari boshliqlarini qatl ettirgan; Amir Temur sarbadorlar yetakchisi Movlonzodani o‘limdan qutqarib qolgan."),
 (33, "Syogun", ["Syogun", "segun", "syogunat", "syogunlik", "shogun", "sёgun"],
  "Syogun – Yaponiyadagi harbiy hukmdor: imperator nomigagina hukmdor bo‘lib, haqiqiy hokimiyat syogun qo‘lida bo‘lgan; daymyo va samuraylar unga bo‘ysungan (Tokugava syogunati, 1603–1867)."),
 (34, "Sitsiliya oqshomi", ["Sitsiliya oqshomi", "Sitsiliya qo‘zg‘oloni", "Sitsiliya oqshom", "Sitsiliya"],
  "1282-yil 30-martda Palermoda kechki ibodat qo‘ng‘irog‘i chalinganda sitsiliyaliklar fransuz (Anju sulolasi) hukmronligiga qarshi qo‘zg‘olon ko‘targan – «Sitsiliya oqshomi»."),
 (35, "Urban II nutqi", ["Urban II nutqi", "Urban II", "Papa Urban II", "Klermon sobori", "salib yurishlari", "Klermon"],
  "1095-yil Klermon soborida Rim papasi Urban II «sut va asal oqib turgan» Muqaddas yerni ozod qilishga chaqirgan – Birinchi salib yurishi boshlangan."),
 (36, "Xitoy madaniyati", ["Xitoy madaniyati", "Xitoy", "Xitoy madaniyat"],
  "Suratda qishki bayram: kurash, ot ustida chavgon o‘yini, qal’a va mash’alalar – tog‘li hududlardagi xalq madaniyati an’analari."),
]

if __name__ == "__main__":
    qs = []
    for n, q, w, e in Q:
        img = f"img/qz/mantiq/m{n}.jpg"
        assert os.path.exists(os.path.join(ROOT, img)), img
        qs.append({"q": "Ushbu suratda nima tasvirlangan?", "w": w, "e": e, "img": img, "b": 1})
    p = os.path.join(ROOT, "questions.json"); d = json.load(open(p))
    d["sections"]["qz_mantiq"] = {"topics": [{"id": "qz_mantiq1", "title": "Ushbu suratda nima tasvirlangan?", "pm": len(qs), "questions": qs}]}
    open(p, "w").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")
    print("qz_mantiq:", len(qs), "savol")
