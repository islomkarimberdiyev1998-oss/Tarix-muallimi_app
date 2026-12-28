#!/usr/bin/env python3
"""«Majburiy fan» bo‘limi: Tarix, Ona tili, Matematika – Tarix va Matematika 7 tadan, Ona tili 4 variant × 10 test.

python3 jimi/majburiy.py → questions.json sections.majburiy.topics (mj-t*, mj-o*, mj-m*), to‘liq qayta yoziladi.
Tarix – yangi darsliklar: 6-sinf 1–5, 19–20, 21, 33–42-§ va 7–11-sinf O‘zbekiston tarixi (bankdan tanlangan).
Ona tili – majburiy_ona.py. Matematika – shu faylda, javoblar hisoblab chiqariladi.
"""
import json, os, sys
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from majburiy_ona import V as ONA  # noqa: E402
from majburiy_pdf import MAT as MAT_PDF, ONA as ONA_PDF  # noqa: E402

# mavzu:savol raqami (bankdagi), har variantda davrlar bo‘yicha: qadimgi – o‘rta asr – XVI–XIX – XX – mustaqillik
TARIX = [
    '6p19-20:13 6p33-34:12 y7u1:8 y7u24-25:0 y8u3:17 y9u9:13 y9u4:7 y10u2:16 y11u2:11 y11u14:12',
    '6p1:6 6p38-39:13 y7u14-15:0 y7u30-31:14 y8u19:2 y9u17:8 y10u17:0 y10u29:1 y11u4:10 y11u6:12',
    '6p1:9 6p19-20:9 y7u6-7:5 y7u28-29:16 y8u14:10 y9u16:20 y9u22:6 y10u11:11 y10u23:14 y11u22:14',
    # 4–7: namunaviy qolip – atama, shaxs, sana, poytaxt, partiya/tashkilot, davr, muassasa, egallash, yillar, nashr
    '6p4:1 6p33-34:10 y8u11:9 y7u24-25:5 y11u3:7 6p1:16 y7u45-46:7 y10u2:13 y8u26:6 y10u12:3',
    'y8u15:5 y7u32-33:5 y11u1:13 y9u1-2:4 y11u3:6 6p1:17 y10u28:9 y8u3:6 y9u18:6 y11u16:14',
    '6p1:13 y7u24-25:16 6p37:0 y8u6:1 y10u21:8 6p1:19 y10u11:3 y8u20:13 y9u10:11 y10u12:11',
    'y7u24-25:13 y10u13:5 6p33-34:19 6p40:13 y10u12:10 6p4:6 y8u16:12 6p35-36:8 y7u28-29:0 y10u13:6',
]
# har variantga 10 tadan: ona tili va matematika savollarining tartib raqamlari
ONA_N = [0, 1, 2, 3, 4, 6, 7, 9, 13, 14]
MAT_N = [1, 3, 4, 5, 6, 8, 9, 11, 12, 14]


def bank():
    q1 = json.load(open(os.path.join(ROOT, 'questions.json')))['sections']['yangi']['grades']
    q2 = json.load(open(os.path.join(ROOT, 'questions2.json')))['sections']['yangi']['grades']
    res = {t['id']: ('6-sinf · Tarix', t) for t in q1['6']['topics']}
    for g in ('7', '8', '9', '10', '11'):
        res.update({t['id']: (f'{g}-sinf · O‘zbekiston tarixi', t) for t in q2[g]['books']['uz']['topics']})
    return res


def tarix(v):
    b = bank()
    out = []
    for ref in TARIX[v].split():
        tid, i = ref.split(':')
        book, t = b[tid]
        q = t['questions'][int(i)]
        a = q['a'][q['c']]
        izoh = (q.get('e') or f'To‘g‘ri javob: {a}.').strip()
        out.append((q['q'], [a] + [x for j, x in enumerate(q['a']) if j != q['c']], f'{izoh}\n📖 {book}: {t["title"]}'))
    return out


def num(x):
    """Sonni o‘zbekcha yozuvda (o‘nli kasr – vergul bilan)."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator).replace('-', '−')
    s = f'{float(x):.6f}'.rstrip('0')
    assert F(s) == x, x
    return s.replace('.', ',').replace('-', '−')


def nq(savol, ans, wrong, izoh, unit=''):
    opts = [num(ans) + unit] + [num(w) + unit for w in wrong]
    return savol, opts, izoh


def mat(v):
    p = lambda *x: x[v]
    r = []
    a, b, c = 'a', 'b', 'c'
    r.append(('Sonlar o‘qida −1 < a < 0 va 1 < b < c. Quyidagilardan qaysi biri NOTO‘G‘RI?',
              p(['a · b · c > 0', 'b − a > 0', 'b + c > 0', 'a + b > 0'],
                ['b · c < 0', 'a · b < 0', 'c − b > 0', 'a + c > 0'],
                ['c − a < 0', 'a · c < 0', 'b − a > 0', 'a + b + c > 0']),
              'a manfiy, b va c musbat, b va c ning har biri |a| dan katta. Shu shartlardan har bir ifodaning ishorasi aniqlanadi.'))
    k, m, n, d = p((38, 54, 42, 24), (25, 63, 37, 50), (17, 86, 34, 30))
    val = F(k * m + k * n, d); assert k * (m + n) == k * m + k * n
    r.append(nq(f'Hisoblang: ({k} · {m} + {k} · {n}) : {d}', val, [val + 2, val - 2, val + 10],
                f'Taqsimot qonuni: {k} · ({m} + {n}) : {d} = {k * (m + n)} : {d} = {num(val)}.'))
    x1, x2, x3, y1, y2 = p(('6.3', '3.5', '1.4', '7.2', '3.6'), ('9.8', '5.6', '0.7', '4.5', '1.5'), ('8.4', '2.4', '1.2', '6.4', '1.6'))
    val = (F(x1) - F(x2)) / F(x3) + F(y1) / F(y2)
    u = lambda s: s.replace('.', ',')
    r.append(nq(f'Hisoblang: ({u(x1)} − {u(x2)}) : {u(x3)} + {u(y1)} : {u(y2)}', val, [val + 1, val * 2, val - 1],
                f'Qavs ichi: {num(F(x1) - F(x2))}; bo‘lish: {num((F(x1) - F(x2)) / F(x3))} va {num(F(y1) / F(y2))}; yig‘indi {num(val)}.'))
    add, tot, item = p((345, 423, 'shokolad'), (268, 415, 'daftar'), (187, 362, 'olma'))
    r.append(nq(f'Qutiga {add} dona {item} solingach, undagi {item}lar soni {tot} taga yetdi. Dastlab qutida nechta {item} bo‘lgan?',
                tot - add, [tot - add + 1, tot - add - 1, tot - add + 10], f'x + {add} = {tot}, x = {tot} − {add} = {tot - add}.'))
    s, t, q, sol = p((7, 1, 5, 2), (1, 3, 39, 4), (4, 5, 47, 5))
    assert F(sol - s, 3) + F(2 * sol + t, 2) == F(q, 6)
    r.append(nq(f'Tenglamani yeching: (x − {s})/3 + (2x + {t})/2 = {q}/6', sol, [sol + 1, sol - 1, sol + 3],
                f'Ikkala tomonni 6 ga ko‘paytiramiz: 2(x − {s}) + 3(2x + {t}) = {q}, bundan 8x = {q + 2 * s - 3 * t}, x = {sol}.'))
    all_, part = p((300, 225), (250, 90), (480, 312))
    pr = F(part * 100, all_)
    r.append(nq(f'{all_} gektar dalaning {part} gektari haydaldi. Dalaning necha foizi haydalgan?', pr, [pr + 1, pr + 5, pr - 4],
                f'{part} : {all_} · 100% = {num(pr)}%.', '%'))
    seats, people = p((2, 3), (2, 4), (3, 4))
    ways = 1
    for i in range(seats):
        ways *= people - i
    r.append(nq(f'{people} kishidan {seats} nafarini {seats} ta bo‘sh o‘rindiqqa necha xil usulda o‘tqazish mumkin?', ways, [ways // 2, ways + 2, ways * 2],
                'O‘rinlar tartibi muhim: ' + ' · '.join(str(people - i) for i in range(seats)) + f' = {ways}.'))
    km = p((3, 2, 4, 1), (2, 5, 3, 4), (4, 3, 2, 6))
    names = ['dushanba', 'seshanba', 'chorshanba', 'payshanba']
    best = km.index(max(km))
    r.append(('Ishchilar yo‘l qurishdi: ' + ', '.join(f'{n_} – {k_} km' for n_, k_ in zip(names, km)) + '. Qaysi kuni eng uzun yo‘l qurilgan?',
              [names[best]] + [n_ for i, n_ in enumerate(names) if i != best], f'Eng katta qiymat – {max(km)} km ({names[best]}).'))
    wid, l1, l2 = p((40, 20, 60), (30, 25, 45), (50, 35, 55))
    area = wid * (l1 + l2)
    r.append(nq(f'Tomonlari {wid} m va {l1 + l2} m bo‘lgan to‘g‘ri to‘rtburchak shaklidagi yerning {l1} m li qismiga sabzi, qolganiga piyoz ekildi. Butun yerning yuzini toping.',
                area, [wid * l1, wid * l2, 2 * (wid + l1 + l2)], f'S = {wid} · ({l1} + {l2}) = {area} m².', ' m²'))
    z, ok_, w = p(('36.8364', '36.84', ('36.83', '36.8', '36.836')), ('15.2749', '15.27', ('15.28', '15.3', '15.275')), ('7.0963', '7.1', ('7.09', '7.096', '7.11')))
    assert abs(F(z) - F(ok_)) <= F(1, 200)
    okt = f'{float(ok_):.2f}'.replace('.', ',')
    r.append((f'{u(z)} sonini yuzdan birgacha aniqlikda yaxlitlang.', [okt] + [u(x) for x in w],
              'Yuzdan birlar xonasidan keyingi raqam 5 yoki undan katta bo‘lsa, shu xonaga 1 qo‘shiladi.'))
    seq, nxt = p(((3, 7, 11, 15), 19), ((2, 6, 18, 54), 162), ((1, 4, 9, 16), 25))
    r.append(nq('Qonuniyatni toping: ' + ', '.join(map(str, seq)) + ', … Keyingi son qaysi?', nxt, [nxt + 1, nxt - 2, nxt + 4],
                p('Har safar 4 qo‘shiladi.', 'Har safar 3 ga ko‘paytiriladi.', 'Ketma-ket sonlarning kvadratlari: 1², 2², 3², 4², 5².')))
    big, small, f_, bu, su = p((5, 8, 100, 'dm²', 'cm²'), (3, 45, 1000, 'kg', 'g'), (7, 9, 100, 'm', 'cm'))
    val = big * f_ + small
    r.append(nq(f'{big} {bu} {small} {su} = ? {su}', val, [big * 10 + small, int(f'{big}{small}') * 10, val + f_], f'1 {bu} = {f_} {su}, demak {big} · {f_} + {small} = {val}.', f' {su}'))
    full, half = p((40, 20), (24, 16), (32, 12))
    val = full + half // 2
    r.append(nq(f'Katakli qog‘ozdagi shakl {full} ta butun va {half} ta yarim katakdan iborat. Har bir katak 1 cm × 1 cm bo‘lsa, shaklning yuzi necha cm²?',
                val, [full + half, full, val + 5], f'{half} ta yarim katak = {half // 2} ta butun katak. S = {full} + {half // 2} = {val} cm².'))
    edge, cnt = p((1, 6), (2, 5), (3, 4))
    val = cnt * edge ** 3
    r.append(nq(f'Qirrasi {edge} cm bo‘lgan {cnt} ta kubdan jism yasaldi. Jismning hajmini toping.', val, [val + 1, val - 1, val * 2],
                f'V = {cnt} · {edge}³ = {val} cm³.', ' cm³'))
    ma, ta, mb, tb = p(('1 soni eng kichik tub son', False, '385 soni 12 ga qoldiqsiz bo‘linadi', False),
                       ('2 soni yagona juft tub son', True, '144 soni 12 ga qoldiqsiz bo‘linadi', True),
                       ('51 soni tub son', False, '126 soni 9 ga qoldiqsiz bo‘linadi', True))
    assert [385 % 12 == 0, 144 % 12 == 0, 126 % 9 == 0, 51 % 3 == 0] == [False, True, True, True]
    opts = {(True, True): 'A va B rost', (False, False): 'A va B yolg‘on', (True, False): 'A rost, B yolg‘on', (False, True): 'A yolg‘on, B rost'}
    r.append((f'A mulohaza: «{ma}». B mulohaza: «{mb}». Qaysi javob to‘g‘ri?',
              [opts[ta, tb]] + [o for k_, o in opts.items() if k_ != (ta, tb)], f'A – {"rost" if ta else "yolg‘on"}, B – {"rost" if tb else "yolg‘on"}.'))
    return r


def main():
    path = os.path.join(ROOT, 'questions.json')
    data = json.load(open(path))
    topics = []
    for key, grp, fn in (('t', '📜 Tarix', tarix), ('o', '✍️ Ona tili', lambda v: [ONA[v][i] for i in ONA_N]), ('m', '➗ Matematika', lambda v: [mat(v)[i] for i in MAT_N])):
        for v in range(len(TARIX) if key == 't' else 3):
            rows = fn(v)
            assert len(rows) == 10, (key, v, len(rows))
            qs = []
            for s, opts, izoh in rows:
                assert len(opts) == 4 and len({str(o) for o in opts}) == 4, (s, opts)
                qs.append({'q': s, 'a': opts, 'c': 0, 'e': izoh})
            assert len({q['q'] + q['a'][0] for q in qs}) == 10
            topics.append({'id': f'mj-{key}{v + 1}', 'title': f'{grp.split(" ", 1)[1]} · {v + 1}-variant', 'grp': grp, 'ord': 1, 'questions': qs})
        # Foydalanuvchi bergan namunaviy testlar – shu fanning davomida (A–D tartibida)
        for n, rows in enumerate({'o': ONA_PDF, 'm': MAT_PDF}.get(key, []), 4):
            qs = []
            for s, opts, harf, izoh in rows:
                assert len(set(opts)) == 4 and harf in 'ABCD', (s, opts)
                qs.append({'q': s, 'a': opts, 'c': 'ABCD'.index(harf), 'fx': 1, 'e': izoh})
            assert len(qs) == 10
            topics.append({'id': f'mj-{key}{n}', 'title': f'{grp.split(" ", 1)[1]} · {n}-variant', 'grp': grp, 'ord': 1, 'questions': qs})
    data['sections']['majburiy'] = {'topics': topics}
    json.dump(data, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(topics), 'ta variant')


if __name__ == '__main__':
    main()
