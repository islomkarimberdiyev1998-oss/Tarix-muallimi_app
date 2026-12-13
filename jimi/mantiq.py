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
