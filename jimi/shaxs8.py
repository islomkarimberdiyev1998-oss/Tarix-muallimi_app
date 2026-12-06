#!/usr/bin/env python3
"""8-sinf jahon tarixi: muhim shaxslar (foydalanuvchi PDF'i) -> «Tarixiy shaxslar – qilgan ishlari» (qz_shaxs).

Kartalar qo'shiladi, savollar 3- va 4-to'plamga aralashtirib joylanadi.
To'g'ri javob doim birinchi (c: 0) — ilova variantlarni o'zi aralashtiradi.
"""
import json
import random

# (shaxs, qilgan ishi) — faqat PDF matnidagi faktlar
P = [
    ("Simon de Monfor", "Uning davrida 1265-yilda Angliyada «Namunali parlament» chaqirilgan"),
    ("Jon Viklif", "Oksford professori, Injilni ingliz tiliga tarjima qilgan, papaga soliq to‘lashga qarshi chiqqan"),
    ("Jon Boll", "Viklif tarafdori bo‘lgan notiq, «Odam Ato yer haydab, Momo Havo charx yigirgan paytda kim zodagon bo‘lgan?» degan"),
    ("Yan Gus", "Praga universiteti professori, chex tili grammatikasini ishlab chiqqan, 1415-yilda Konstansada yoqib yuborilgan"),
    ("Dante Aligyeri", "Ilk Uyg‘onish vakili, asarlarini lotin tilida emas, italyan tilida yozgan"),
    ("Franchesko Petrarka", "Insonparvarlik dunyoqarashini shakllantirgan, Bokkachcho bilan birga fikrlarni umumiy tilda ifodalagan"),
    ("Koluchcho Salutati", "Insonparvarlik dunyoqarashida alohida o‘rin tutgan shoir, faylasuf, olim va siyosat arbobi"),
    ("Filippo Brunelleski", "Uyg‘onish davri arxitekturasining asoschisi, Santa Mariya soborining ulkan gumbazini yaratgan"),
    ("Tommazo Mazachcho", "Ilk Uyg‘onish davrining birinchi rassomi, «Statir mo‘jizasi» asarini yaratgan"),
    ("Jovanni Santi", "Rafael Santining otasi, Urbino shahrida mashhur bo‘lgan rassom"),
    ("Franchesko del Kossa", "Ferrara shahrida mashhur bo‘lgan rassom"),
    ("Andrea Mantenya", "Mantua shahrida mashhur bo‘lgan rassom"),
    ("Pyetro Perujino", "Peruja shahrida mashhur bo‘lgan, Verrokkio ustaxonasida o‘qigan rassom"),
    ("Jovanni Bellini", "Venetsiya shahrida mashhur bo‘lgan rassom"),
    ("Andrea del Verrokkio", "«David», «Qo‘mondon Bartolomeo Kolleoni» haykallarini yaratgan, ustaxonasida Leonardo da Vinchi o‘qigan"),
    ("Yan van Eyk", "Shimoliy Uyg‘onish vakili, moybo‘yoqning yangi turlarini ishlab chiqqan, «Jovanni Arnolfini» portretini yaratgan"),
    ("Xuan de Urrede", "Musiqa rivojiga katta hissa qo‘shgan ispaniyalik san’at namoyandasi"),
    ("Nosiriddin at-Tusiy", "XIII asrda Marog‘a astronomiya maktabiga boshchilik qilgan"),
    ("Ibn Battuta", "XIV asrning birinchi yarmida Afrika, O‘rta Osiyo, Hindiston, Xitoy va Ispaniyagacha sayohat qilgan arab sayyohi"),
    ("Buyuk Sejong", "Hukmronligida Koreya qirollik akademiyasi tashkil etilib, koreys fonetik alifbosi yaratilgan"),
    ("Asikaga Yoshimitsu", "1397-yilda Yaponiyadagi Oltin pavilyonni qurdirgan"),
    ("Mansa Muso", "Malida ta’limni rivojlantirib, islom dinini keng yoygan hukmdor"),
    ("Buyuk Askiya", "Islom dinini mustahkamlagan, arab tilining o‘qitilishini qo‘llab-quvvatlagan Songay hukmdori"),
]

# qo'shimcha savollar (to'g'ri javob, chalg'ituvchilar)
X = [
    ("Angliyada parlament qachondan doimiy chaqirila boshlangan?", ["1295-yildan", "1265-yildan", "1297-yildan", "1343-yildan"]),
    ("Angliya parlamenti qaysi yildan soliqlarni tasdiqlash huquqini olgan?", ["1297-yildan", "1295-yildan", "1265-yildan", "1343-yildan"]),
    ("Angliya parlamenti qaysi yilda ikki palataga – lordlar va umumpalataga bo‘lingan?", ["1343-yilda", "1265-yilda", "1295-yilda", "1415-yilda"]),
    ("«Qirol davlatni papa nomidan emas, balki Xudoning nomi bilan boshqaradi» degan fikrni kim ilgari surgan?",
     ["Jon Viklif", "Jon Boll", "Yan Gus", "Simon de Monfor"]),
    ("Jon Boll kimning buyrug‘i bilan qamoqqa olingan?",
     ["Kenterberi arxiyepiskopining", "Rim papasining", "Angliya qirolining", "Praga cherkovining"]),
    ("Yan Gus qayerda tiriklayin yoqib yuborilgan?", ["Konstansa shahridagi yig‘inda", "Praga shahrida", "Rim shahrida", "Oksford shahrida"]),
    ("Guschilar harakati qaysi yillarda bo‘lgan?", ["1419–1434-yillarda", "1265–1295-yillarda", "1401–1428-yillarda", "1377–1446-yillarda"]),
    ("Sandro Bottichelli va Leonardo da Vinchi kimning ustaxonasida san’at sirlarini o‘rgangan?",
     ["Andrea del Verrokkio", "Filippo Brunelleski", "Tommazo Mazachcho", "Jovanni Bellini"]),
    ("Nosiriddin at-Tusiy maktabi vakillarini toping.",
     ["Qutb Sheroziy, Muayyad al-Urdiy, Muhammad ash-Shotir", "Petrarka, Bokkachcho, Salutati",
      "Perujino, Bottichelli, Leonardo", "Mantenya, Bellini, del Kossa"]),
    ("Filippo Brunelleski qaysi yillarda yashagan?", ["1377–1446-yillarda", "1401–1428-yillarda", "1435–1488-yillarda", "1320–1384-yillarda"]),
    ("Jon Viklif qaysi yillarda yashagan?", ["1320–1384-yillarda", "1377–1446-yillarda", "1401–1428-yillarda", "1435–1488-yillarda"]),
    ("Domeniko da Ferrara qaysi sohada mashhur bo‘lgan?", ["musiqa", "me’morchilik", "haykaltaroshlik", "astronomiya"]),
    ("Jovanni Ambrozio Uyg‘onish davrida qaysi soha rivojiga hissa qo‘shgan?", ["musiqa", "astronomiya", "me’morchilik", "tilshunoslik"]),
]


def main():
    rnd = random.Random(8)
    names = [p[0] for p in P]
    deeds = {n: d for n, d in P}
    qs = []
    for n, d in P:
        others = [x for x in names if x != n]
        # 1) shaxs -> ishi
        w = rnd.sample(others, 3)
        qs.append({"q": f"{n} qanday ish qilgan?", "a": [d] + [deeds[x] for x in w], "c": 0})
        # 2) ishi -> shaxs
        w = rnd.sample(others, 3)
        qs.append({"q": f"Kim haqida gap ketmoqda?\n{d}.", "a": [n] + w, "c": 0})
    for q, a in X:
        qs.append({"q": q, "a": a, "c": 0})
    for q in qs:
        assert len(set(q["a"])) == len(q["a"]) == 4, q
    rnd.shuffle(qs)
    half = len(qs) // 2
    d = json.load(open("questions.json", encoding="utf-8"))
    S = d["sections"]["qz_shaxs"]
    tops = S["topics"]
    for tid, title, part in (("qz_shaxs3", "3-to‘plam", qs[:half]), ("qz_shaxs4", "4-to‘plam", qs[half:])):
        t = next((x for x in tops if x["id"] == tid), None)
        if not t:
            t = {"id": tid, "title": title}
            tops.append(t)
        t["questions"] = part
    cards = [c for c in S.get("cards", []) if c[0] not in deeds]
    cards += [[n, d] for n, d in P]
    S["cards"] = cards
    json.dump(d, open("questions.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("savollar", len(qs), "kartalar", len(cards))


if __name__ == "__main__":
    main()
