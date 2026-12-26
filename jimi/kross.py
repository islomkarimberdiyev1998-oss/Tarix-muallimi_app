#!/usr/bin/env python3
"""«Krossvord» (Qiziqarli tarix) → questions.json sections.qz_kross.puzzles.

Yangi darsliklar (6–8-sinf): atama, joy nomi, shaxs. So‘zlar gorizontal (→) va vertikal (↓) kesishadi.
o‘ va g‘ – bitta katak. To‘r barqaror (seed) quriladi, eng ixcham varianti olinadi (≤ 15×15).
Ishlatish: python3 jimi/kross.py
"""
import json, os, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, J, S = 'atama', 'joy', 'shaxs'
P = [
    ('kr6', '6-sinf · Qadimgi dunyo tarixi', [
        ('PIRAMIDA', 'Qadimgi Misr fir’avnlari uchun qurilgan ulkan daxma', A),
        ('PAPIRUS', 'Qadimgi Misrda qamishsimon o‘simlikdan tayyorlangan yozuv materiali', A),
        ('MUMIYO', 'Qadimgi Misrda maxsus usulda saqlangan (balzamlangan) jasad', A),
        ('XAMMURAPI', 'Mesopotamiyani birlashtirgan va qonunlar to‘plamini yaratgan Bobil hukmdori', S),
        ('AVESTO', 'Zardushtiylik dinining muqaddas kitobi', A),
        ('SOPOLLITEPA', 'Surxondaryo vohasidagi (Muzrabot tumani) bronza davri manzilgohi', J),
        ('AFINA', 'Demokratiya tuzumi shakllangan yunon shahar-davlati', J),
        ('SPARTAK', 'Rimda qullar qo‘zg‘olonining yo‘lboshchisi', S),
        ('GLADIATOR', 'Rimda arenada tomoshabinlar oldida jang qilgan qul', A),
        ('KONSUL', 'Rim respublikasida har yili saylanadigan ikki oliy mansabdor', A),
        ('ALEKSANDR', 'O‘rta Osiyoga bostirib kirgan makedoniyalik sarkarda', S),
        ('SPITAMEN', 'Yunon-makedon istilochilariga qarshi kurashga boshchilik qilgan so‘g‘diyonalik', S),
        ('KANISHKA', 'Kushon davlati eng qudratli bo‘lgan davrdagi hukmdor', S),
    ]),
    ('kr7j', '7-sinf · Jahon tarixi', [
        ('XLODVIG', 'Franklar davlatiga asos solgan qirol', S),
        ('VIZANTIYA', 'Sharqiy Rim imperiyasining keyingi nomi', J),
        ('MAKKA', 'Muhammad (s.a.v.) tug‘ilgan Arabiston shahri', J),
        ('XALIFA', 'Arab xalifaligida diniy va dunyoviy hokimiyat boshlig‘i', A),
        ('CHINGIZXON', 'Mo‘g‘ullar davlatining asoschisi', S),
        ('SAMURAY', 'Yaponiyada o‘rta asrlardagi harbiy tabaqa vakili', A),
        ('SYOGUN', 'Yaponiyada mamlakatni amalda boshqargan harbiy hukmdor unvoni', A),
        ('RITSAR', 'O‘rta asrlar Yevropasida og‘ir qurollangan otliq jangchi', A),
        ('FEODAL', 'O‘rta asrlarda yer-mulk egasi bo‘lgan zodagon', A),
        ('QUDDUS', 'Salib yurishlari ishtirokchilari egallamoqchi bo‘lgan muqaddas shahar', J),
        ('KIYEV', 'Qadimgi Rus davlatining poytaxti', J),
        ('MAYYA', 'Markaziy Amerikadagi o‘rta asrlar sivilizatsiyasi', J),
        ('SALIBCHILAR', 'Sharqqa yurishlarga chiqqan, kiyimiga xoch tikilgan jangchilar', A),
    ]),
    ('kr7u', '7-sinf · O‘zbekiston tarixi', [
        ('BUMIN', 'Turk xoqonligiga asos solgan hukmdor', S),
        ('XOQON', 'Turk xoqonligida oliy hukmdor unvoni', A),
        ('MUQANNA', '«Oq kiyimlilar» qo‘zg‘olonining rahbari', S),
        ('AFROSIYOB', 'Qadimgi Samarqand shahrining xarobalari', J),
        ('VARAXSHA', 'Buxoro hukmdorlari saroyi qoldiqlari topilgan qadimiy shahar', J),
        ('IQTO', 'Xizmat evaziga beriladigan yer-mulk', A),
        ('DEHQON', 'IV–VIII asrlarda yer egasi bo‘lgan zodagonlar shunday atalgan', A),
        ('ISMOIL', 'Buxorodagi mashhur maqbara qaysi Somoniy amir nomi bilan bog‘liq?', S),
        ('MAHMUD', 'G‘aznaviylar davlatining eng qudratli hukmdori', S),
        ('BERUNIY', '«Hindiston» asarining muallifi', S),
        ('FOROBIY', '«Ikkinchi muallim» nomini olgan mutafakkir', S),
        ('XORAZMIY', 'Algebra fanining asoschisi', S),
        ('AVITSENNA', 'Ibn Sino Yevropada shu nom bilan mashhur', S),
        ('FARG‘ONIY', 'Nil daryosi suvini o‘lchaydigan asbob (Miqyos an-Nil) yaratgan alloma', S),
    ]),
    ('kr8j', '8-sinf · Jahon tarixi', [
        ('RENESSANS', 'Uyg‘onish davri boshqacha shunday ataladi', A),
        ('GUMANIZM', 'Insonparvarlik g‘oyasi – Uyg‘onish davrining yangi fikrlash uslubi', A),
        ('FLORENSIYA', 'Uyg‘onish davrining beshigi bo‘lgan Italiya shahri', J),
        ('GUTENBERG', 'Yevropada kitob bosishni ixtiro qilgan nemis', S),
        ('KOLUMB', 'Amerikani kashf etgan genuyalik dengizchi', S),
        ('MAGELLAN', 'Dunyo bo‘ylab birinchi suzib chiqish ekspeditsiyasi rahbari', S),
        ('INKVIZITSIYA', 'Katolik cherkovining «bid’atchilar»ni ta’qib qiluvchi sudi', A),
        ('PARLAMENT', 'Angliyada vakillik organi – qonun chiqaruvchi majlis', A),
        ('MOSKVA', 'Rus yerlarini birlashtirgan knyazlik markazi', J),
        ('INKLAR', 'Janubiy Amerikadagi qudratli imperiya xalqi', J),
        ('FIR’AVN', '', A),
    ]),
    ('kr8u', '8-sinf · O‘zbekiston tarixi', [
        ('JALOLIDDIN', 'Mo‘g‘ul bosqinchilariga qarshi qahramonona kurashgan Xorazmshoh (Manguberdi)', S),
        ('TOROBIY', '1238-yilda Buxoroda mo‘g‘ullarga qarshi qo‘zg‘olon ko‘targan hunarmand (Mahmud …)', S),
        ('QURULTOY', 'Mo‘g‘ullarda xon saylanadigan va muhim masalalar hal qilinadigan kengash', A),
        ('SOHIBQIRON', 'Amir Temurga berilgan, «baxtli yulduzlar egasi» ma’nosidagi unvon', A),
        ('SHAHRISABZ', 'Amir Temur tug‘ilgan va Oqsaroy qurilgan shahar', J),
        ('ANQARA', '1402-yilda Amir Temur Boyazid I ni yenggan jang joyi', J),
        ('ULUG‘BEK', 'Samarqandda rasadxona qurdirgan olim hukmdor', S),
        ('NAVOIY', '«Xamsa» asarining muallifi', S),
        ('BEHZOD', 'Temuriylar davrining mashhur miniatyurachi rassomi', S),
        ('HIROT', 'Sulton Husayn Boyqaro davlatining poytaxti', J),
        ('BOBUR', '«Boburnoma» asarining muallifi', S),
        ('YASO', 'Chingizxon tuzgan qonunlar to‘plami', A),
    ]),
]
P[3][2].pop()   # zaxira qator


def tok(w):
    w = w.replace("'", '‘').replace('ʻ', '‘')
    o, i = [], 0
    while i < len(w):
        if w[i] in 'OG' and i + 1 < len(w) and w[i + 1] == '‘':
            o.append(w[i] + '‘'); i += 2
        else:
            o.append(w[i]); i += 1
    return o


def build(words, seed, MX=15):
    rnd = random.Random(seed)
    ws = sorted(words, key=lambda x: -len(x[0]))
    first, rest = ws[0], ws[1:]
    rnd.shuffle(rest)
    rest.sort(key=lambda x: -len(x[0]) + rnd.random() * 4)
    G, placed = {}, []

    def can(t, r, c, d):
        dr, dc = (0, 1) if d == 'a' else (1, 0)
        if G.get((r - dr, c - dc)) or G.get((r + dr * len(t), c + dc * len(t))):
            return -1
        x = 0
        for i, ch in enumerate(t):
            p = (r + dr * i, c + dc * i)
            g = G.get(p)
            if g:
                if g[0] != ch or d in g[1]:
                    return -1
                x += 1
            else:
                for s in (1, -1):
                    if G.get((p[0] + dc * s, p[1] + dr * s)):
                        return -1
        return x

    def put(t, r, c, d, item):
        dr, dc = (0, 1) if d == 'a' else (1, 0)
        for i, ch in enumerate(t):
            p = (r + dr * i, c + dc * i)
            if p in G:
                G[p] = (ch, G[p][1] + d)
            else:
                G[p] = (ch, d)
        placed.append((item, t, r, c, d))

    def bbox(extra=()):
        ps = list(G) + list(extra)
        rs = [p[0] for p in ps]; cs = [p[1] for p in ps]
        return min(rs), max(rs), min(cs), max(cs)

    put(tok(first[0]), 0, 0, 'a', first)
    for it in rest:
        t = tok(it[0]); best = None
        for (item, pt, pr, pc, pd) in placed:
            for i, ch in enumerate(pt):
                for j, ch2 in enumerate(t):
                    if ch != ch2:
                        continue
                    d = 'd' if pd == 'a' else 'a'
                    r, c = (pr - j, pc + i) if d == 'd' else (pr + i, pc - j)
                    x = can(t, r, c, d)
                    if x < 1:
                        continue
                    dr, dc = (0, 1) if d == 'a' else (1, 0)
                    r0, r1, c0, c1 = bbox([(r + dr * k, c + dc * k) for k in range(len(t))])
                    if r1 - r0 + 1 > MX or c1 - c0 + 1 > MX:
                        continue
                    sc = x * 10 - (r1 - r0 + 1) * (c1 - c0 + 1) / 10 - abs((r1 - r0) - (c1 - c0)) + rnd.random()
                    if not best or sc > best[0]:
                        best = (sc, r, c, d)
        if not best:
            return None
        put(t, best[1], best[2], best[3], it)
    r0, r1, c0, c1 = bbox()
    return placed, r1 - r0 + 1, c1 - c0 + 1, r0, c0


def make(pid, title, words):
    best = None
    for s in range(400):
        b = build(words, f'{pid}-{s}')
        if b and (not best or b[1] * b[2] + abs(b[1] - b[2]) * 3 < best[1] * best[2] + abs(best[1] - best[2]) * 3):
            best = b
    assert best, pid
    placed, h, w, r0, c0 = best
    starts = sorted({(r - r0, c - c0) for _, _, r, c, _ in placed})
    num = {p: i + 1 for i, p in enumerate(starts)}
    out = []
    for (wd, q, k), t, r, c, d in placed:
        out.append({'n': num[(r - r0, c - c0)], 'd': d, 'r': r - r0, 'c': c - c0, 't': t, 'w': wd, 'q': q, 'k': k})
    out.sort(key=lambda x: (x['d'], x['n']))
    print(pid, f'{h}x{w}', len(out))
    return {'id': pid, 't': title, 'h': h, 'w': w, 'words': out}


if __name__ == '__main__':
    pz = [make(*p) for p in P]
    p = os.path.join(ROOT, 'questions.json')
    D = json.load(open(p))
    D['sections']['qz_kross'] = {'puzzles': pz}
    open(p, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')) + '\n')
