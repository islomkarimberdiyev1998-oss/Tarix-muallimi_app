"""Qiziqarli tarix → «Tarixiy mantiq» (sections.qz_mantiq).

Foydalanish (repo ildizidan):  python3 jimi/mantiq.py
Har savol – rasm (img/qz/mantiq/mN.jpg) + savol; javob yoziladi (`w` – qabul qilinadigan javoblar,
birinchisi ko‘rsatiladigan to‘g‘ri javob). Bo‘lim to‘liq qayta yoziladi.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

Q = [
 (1, "Rasmga diqqat bilan qarang: chinorlar, favvoralar, ko‘shklar va hovuzlar... Samarqand atrofida Bog‘i Dilkusho, Bog‘i Chinor, Bog‘i Shamol kabi bog‘larni kim bunyod ettirgan?",
  ["Amir Temur", "Temur", "Sohibqiron", "Temurbek"],
  "Amir Temur Samarqand atrofida 12 dan ortiq bog‘ barpo ettirgan; Klavixo ularni ta’riflab yozgan."),
 (2, "Arab maqolini davom ettiring: «Dunyodagi hamma narsa vaqtdan qo‘rqadi, vaqt esa ... dan qo‘rqadi». Nuqtalar o‘rniga nima yoziladi?",
  ["Piramidalar", "piramida", "ehromlar", "ehrom", "Misr ehromlari"],
  "Misr piramidalari 4500 yildan ortiq vaqtdan beri turibdi – vaqt ham ularni yemira olmagan."),
 (3, "Kuchli jala, botqoqqa aylangan maydon, loyga botgan otlar va ho‘l bo‘lib qolgan kamon ipi... 1365-yilda Chirchiq bo‘yida bo‘lib o‘tgan bu jang tarixda qanday nom bilan qolgan?",
  ["Loy jangi", "loy"],
  "1365-yil 22-mayda Amir Temur va Amir Husayn Ilyosxo‘ja qo‘shinidan yengildi; jang maydoni yomg‘irdan botqoqqa aylangan."),
 (4, "1337, 1340, 1346, 1356, 1369, 1415, 1420, 1453... Angliya va Fransiya o‘rtasidagi bu urush aslida 116 yil davom etgan bo‘lsa-da, qanday nom bilan ataladi?",
  ["Yuz yillik urush", "yuzyillik urush", "100 yillik urush", "yuz yillik"],
  "Yuz yillik urush 1337–1453-yillarda bo‘ldi: Kresi (1346), Puate (1356), Azenkur (1415), Truaya shartnomasi (1420)."),
 (5, "G‘arbiy Afrikadagi Gana davlati savdogarlari Sahroi Kabirdan keltirilgan qaysi mahsulotni oltinga teng og‘irlikda ayirboshlashgan?",
  ["Tuz", "osh tuzi", "tuz bo‘laklari"],
  "Tropik iqlimda tuz juda qadrli edi; Gana «oltin va tuz savdosi» orqali boyigan."),
 (6, "Bolqondagi xristian oilalaridan bolalar olinib, islomga o‘tkazilgan va harbiy ta’lim berilgan («devshirme»). Keyinchalik ular sultonning sodiq piyoda qo‘shiniga aylangan. Bu qo‘shin qanday nomlangan?",
  ["Yangicharilar", "yangichari", "yanichar", "yanicharlar", "yeni cheri"],
  "Yangicharilar qo‘shini XIV asrda Orxan va Murod I davrida tuzilgan, 1826-yilda tugatilgan."),
 (7, "Qorli cho‘qqidan sakrab, to‘pga intilayotgan oq bo‘ri va «2026»... 2026-yilgi jahon chempionatiga ilk bor yo‘llanma olgan O‘zbekiston futbol terma jamoasi muxlislar orasida qanday nom bilan ataladi?",
  ["Oq bo‘rilar", "oq bori", "oq bo‘ri", "oqborilar"],
  "2025-yilda O‘zbekiston terma jamoasi tarixda birinchi marta jahon chempionatiga yo‘llanma oldi."),
 (8, "Rivoyatga ko‘ra, mo‘g‘ullar bosqini paytida buxoroliklar bu maqbarani tuproq bilan ko‘mib yashirgan va u shu tufayli saqlanib qolgan. Bu qaysi obida?",
  ["Ismoil Somoniy maqbarasi", "Somoniylar maqbarasi", "Ismoil Somoniy"],
  "IX–X asrlarda qurilgan maqbara asrlar davomida qum va tuproq ostida qolib, XX asrda qazib ochilgan."),
 (9, "Kuba hindulari sardori o‘limidan oldin rohibdan: «Ispanlar ham jannatga boradimi?» deb so‘ragan va «ha» javobini eshitib: «Unda men jannatga bormayman», – degan. Bu qahramonning ismi nima?",
  ["Atuey", "Xatuey", "Hatuey", "Atuei"],
  "Atuey 1512-yilda ispan konkistadorlari tomonidan gulxanda yoqilgan; Kubada milliy qahramon sifatida e’zozlanadi."),
 (10, "Tank, vertolyot, parashyut, g‘avvos kiyimi, uchuvchi apparat, robot-ritsar... Bularning chizmalarini Uyg‘onish davrida kim yaratgan?",
  ["Leonardo da Vinchi", "Leonardo", "da Vinchi", "Leonardo da Vinci"],
  "Leonardo da Vinchi (1452–1519) daftarlarida yuzlab ixtiro chizmalari saqlangan."),
 (11, "Momaqaldiroqli kunda varrak va kalit bilan tajriba o‘tkazib, chaqmoq elektr ekanini isbotlagan va yashinqaytargichni ixtiro qilgan amerikalik olim kim?",
  ["Benjamin Franklin", "Franklin", "Bendjamin Franklin", "Frenklin"],
  "Benjamin Franklin 1752-yilda varrak tajribasini o‘tkazgan; u AQSH Mustaqillik deklaratsiyasi mualliflaridan biri."),
]

if __name__ == "__main__":
    qs = []
    for n, q, w, e in Q:
        img = f"img/qz/mantiq/m{n}.jpg"
        assert os.path.exists(os.path.join(ROOT, img)), img
        qs.append({"q": q, "w": w, "e": e, "img": img})
    p = os.path.join(ROOT, "questions.json"); d = json.load(open(p))
    d["sections"]["qz_mantiq"] = {"topics": [{"id": "qz_mantiq1", "title": "Rasmga qarab toping · yozma javob", "questions": qs}]}
    open(p, "w").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")
    print("qz_mantiq:", len(qs), "savol")
