#!/usr/bin/env python3
"""«Tezkor quiz» – yangi va eski darsliklar mavzulari 5 tadan guruhlarga bo‘linadi (1–5, 6–10, 11–15 …).

Ishlatish: python3 jimi/tezkor.py  → tezkor.json (ilova «Tezkor quiz» sahifasini ochganda yuklaydi).
Har quizda NQ ta test (guruh mavzularidan teng, barqaror seed), variantlar aralashtirilgan,
to‘g‘ri javob o‘rni A–D bo‘yicha teng. Har bir to‘g‘ri javob – 1 ball; vaqt – MIN daqiqa.
Reyting serverda (`/api/tq/result`, `/api/tq/top`): ball ↓, sarflangan vaqt ↑; faqat birinchi urinish.
"""
import json, os, random, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NQ, MIN, STEP = 20, 15, 5
Q1 = json.load(open(os.path.join(ROOT, 'questions.json')))['sections']
Q2 = json.load(open(os.path.join(ROOT, 'questions2.json')))['sections']
BN = {'jahon': 'j', 'uz': 'u', None: ''}


def books(k):
    for g in range(5, 12):
        G = str(g)
        src = Q1 if G in ('5', '6') else Q2
        gr = (src.get(k, {}).get('grades') or {}).get(G) or {}
        if gr.get('books'):
            for b in ('jahon', 'uz'):
                if b in gr['books']:
                    yield G, b, gr['books'][b]['topics']
        elif gr.get('topics'):
            yield G, None, gr['topics']


def ok(q):
    return isinstance(q.get('a'), list) and len(q['a']) == 4 and q.get('c') is not None and 'w' not in q \
        and len(set(map(str, q['a']))) == 4 and (not q.get('img') or os.path.exists(os.path.join(ROOT, q['img'])))


def rng(t, pos):
    m = re.match(r'^(\d+)(?:[–-](\d+))?[-.\s]', t['title'])
    return (int(m.group(1)), int(m.group(2) or m.group(1))) if m else (pos, pos)


def label(group, start):
    a = rng(group[0], start)[0]
    b = rng(group[-1], start + len(group) - 1)[1]
    unit = '§' if any('§' in t['title'] for t in group) else 'mavzular'
    return f'{a}–{b}-{unit}' if a != b else f'{a}-' + ('§' if unit == '§' else 'mavzu')


def build(qid, group):
    rnd = random.Random(qid)
    pools = [[q for q in t['questions'] if ok(q)] for t in group]
    for p in pools:
        rnd.shuffle(p)
    res = []
    while len(res) < NQ and any(pools):
        for p in pools:
            if p and len(res) < NQ:
                res.append(p.pop())
    pos = [i % 4 for i in range(len(res))]
    rnd.shuffle(pos)
    out = []
    for q, p in zip(res, pos):
        cor = q['a'][q['c']]
        oth = [x for j, x in enumerate(q['a']) if j != q['c']]
        rnd.shuffle(oth)
        x = {'q': q['q'], 'a': oth[:p] + [cor] + oth[p:], 'c': p}
        if q.get('e'):
            x['e'] = q['e']
        if q.get('img'):
            x['img'] = q['img']
        out.append(x)
    return out


def year_quiz(qid, items, n):
    """Yillar quizi: barqaror tanlov, noto‘g‘ri variantlar – eng yaqin yillar (oraliq ↔ oraliq)."""
    rnd = random.Random(qid)
    pick = items[:]
    rnd.shuffle(pick)
    pick = pick[:n]
    rng_ = lambda y: '–' in y
    y0 = lambda y: int(y[:4])
    pos = [i % 4 for i in range(len(pick))]
    rnd.shuffle(pos)
    out = []
    for (t, y, e), p in zip(pick, pos):
        near = sorted({x[1] for x in items if x[1] != y and rng_(x[1]) == rng_(y)}, key=lambda z: (abs(y0(z) - y0(y)), z))
        w = near[:3]
        rnd.shuffle(w)
        out.append({'q': f'{e} — qachon?', 'a': w[:p] + [y] + w[p:], 'c': p, 'e': f'{y} – {e}.'})
    return out


def main():
    data = {'n': NQ, 'min': MIN, 'books': []}
    tot = 0
    for k in ('yangi', 'eski'):
        for G, b, ts in books(k):
            ts = [t for t in ts if not t.get('hide') and any(ok(q) for q in t['questions'])]
            if not ts:
                continue
            buckets = []  # mavzu raqami bo‘yicha: 1–5, 6–10, 11–15 …
            for pos, t in enumerate(ts, 1):
                m = re.match(r'^(\d+)', t['title'])
                key = (int(m.group(1)) - 1) // STEP if m else (buckets[-1][0] if buckets else 0)
                if buckets and buckets[-1][0] == key:
                    buckets[-1][1].append(t)
                else:
                    buckets.append([key, [t]])
            groups = []
            for _, grp in buckets:
                nq = sum(sum(ok(q) for q in t['questions']) for t in grp)
                if groups and nq < NQ:  # savoli kam guruh oldingisiga qo‘shiladi
                    groups[-1] += grp
                else:
                    groups.append(grp)
            qz = []
            for n, grp in enumerate(groups, 1):
                qid = f'tq-{k[0]}{G}{BN[b]}-{n}'
                qz.append({'id': qid, 'lab': label(grp, ts.index(grp[0]) + 1), 'tp': [t['title'] for t in grp], '_g': grp})
            for x in qz:
                x['questions'] = build(x['id'], x.pop('_g'))
                tot += 1
            data['books'].append({'k': k, 'g': G, 'b': b, 'quiz': qz})
    from tezkor_yil import YIL  # maxsus «Yillar» quizlari (guruhlar uchun)
    for qid, lab, (k, G, b), nums, items in YIL:
        B = next(x for x in data['books'] if (x['k'], x['g'], x['b']) == (k, G, b))
        ts = next(tt for gg, bb, tt in books(k) if (gg, bb) == (G, b))
        tp = [t['title'] for t in ts if (m := re.match(r'^(\d+)', t['title'])) and int(m.group(1)) in nums]
        B['quiz'].append({'id': qid, 'lab': lab, 'tp': tp, 'questions': year_quiz(qid, items, 25)})
        tot += 1
    json.dump(data, open(os.path.join(ROOT, 'tezkor.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(data['books']), 'kitob,', tot, 'ta quiz,', os.path.getsize(os.path.join(ROOT, 'tezkor.json')) // 1024, 'KB')


if __name__ == '__main__':
    main()
