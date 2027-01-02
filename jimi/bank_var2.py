#!/usr/bin/env python3
"""Savollar bankidan yana 2 tadan variant: ms-18, ms-19; att-y11, att-y12; olimpiada ol{9,10,11}v4, v5.

python3 jimi/bank_var2.py  (repo ildizidan). Qayta ishlatilsa, faqat shu id lar almashtiriladi.
Milliy sertifikat va attestatsiya qolipi – bank_var.py funksiyalari; olimpiada – 40 savol, 1,3 / 2,4 / 3,4 = 100 ball,
shu sinfning yangi darsliklaridan. Mavjud imtihon variantlaridagi savollar olinmaydi.
"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bank_var.py'), encoding='utf-8').read()


def sub(a, b):
    global src
    assert src.count(a) == 1, a
    src = src.replace(a, b)


sub("MS_IDS, ATT_IDS = ['ms-14', 'ms-15', 'ms-16', 'ms-17'], ['att-y7', 'att-y8', 'att-y9', 'att-y10']",
    "MS_IDS, ATT_IDS = ['ms-18', 'ms-19'], ['att-y11', 'att-y12']\nOL_IDS = [f'ol{g}v{v}' for g in (9, 10, 11) for v in (4, 5)]")
sub("ATT_NO = [8, 9, 10, 11]", "ATT_NO = [12, 13]")
sub("for k in ('milliy', 'attestatsiya') for t in S[k]['topics']\n        if t['id'] not in MS_IDS + ATT_IDS",
    "for k in ('milliy', 'attestatsiya', 'olimpiada') for t in S[k]['topics']\n        if t['id'] not in MS_IDS + ATT_IDS + OL_IDS")
sub("random.Random('bank-var-2026')", "random.Random('bank-var2-2027')")
sub("f'{14 + i}-variant'", "f'{18 + i}-variant'")
# pedagogika: avval hali variantlarga kirmagan savollar
sub("R.shuffle(PED)\n", "R.shuffle(PED)\n_in = {norm(q['q']) for t in S['attestatsiya']['topics'] if t['id'] not in ATT_IDS for q in t['questions']}\nPED.sort(key=lambda q: norm(q['q']) in _in)\n")
exec(compile(src.split('\nfor key, new in')[0], 'bank_var', 'exec'))


def olimp(g, v):
    pos = positions(40)
    picked = []
    for n in range(40):
        multi = lambda q: 0 < q['q'].count('\n') <= 8 or q.get('img')
        pred = multi if n >= 25 else one_line
        if not any(norm(q['q']) not in used and pred(q) for _, q in POOL[g]):
            pred = one_line
        picked.append(take(g, pred)[1])
    out = []
    for n, q in enumerate(picked):
        x = mc(q, None, pos[n])
        del x['cat']
        b = 1.3 if n < 10 else 2.4 if n < 25 else 3.4
        x.update(fx=1, b=b, e=f"To‘g‘ri javob: {'ABCD'[pos[n]]}) {x['a'][pos[n]]} · {str(b).replace('.', ',')} ball")
        out.append(x)
    pm = round(sum(q['b'] for q in out), 1)
    assert pm == 100, pm
    return {'id': f'ol{g}v{v}', 'g': int(g), 'title': f'{g}-sinf · Mashq varianti {v - 1} (yangi darslik)', 'pm': pm, 'ord': 1, 'questions': out}


def put(key, new):
    tops = S[key]['topics']
    for t in new:
        j = next((k for k, x in enumerate(tops) if x['id'] == t['id']), None)
        if j is None:
            tops.append(t)
        else:
            tops[j] = t
        print(t['id'], t['title'], len(t['questions']), 'rasmli', sum(1 for q in t['questions'] if q.get('img')))


put('milliy', [ms_variant(i) for i in range(2)])
put('attestatsiya', [att_variant(i) for i in range(2)])
put('olimpiada', [olimp(g, v) for g in ('9', '10', '11') for v in (4, 5)])
S['olimpiada']['topics'].sort(key=lambda t: (t.get('g', 0), int(t['id'].split('v')[-1]) if 'v' in t['id'] else 0))
open(F, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')) + '\n')
