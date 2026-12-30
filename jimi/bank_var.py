#!/usr/bin/env python3
"""Savollar bankidan yangi variantlar: milliy sertifikat ms-14…17 va attestatsiya att-y7…y10.

python3 jimi/bank_var.py  (repo ildizidan). Qayta ishlatilsa, shu id lar almashtiriladi.
Tarix savollari – yangi darsliklar (6–11-sinf); mavjud milliy/attestatsiya variantlaridagi savollar olinmaydi.
Pedagogika (36–50) – sections.pedagogika to‘plamlaridan.
"""
import json, os, random, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'questions.json')
D = json.load(open(F, encoding='utf-8'))
S = D['sections']
Q2 = json.load(open(os.path.join(ROOT, 'questions2.json'), encoding='utf-8'))['sections']
MS_IDS, ATT_IDS = ['ms-14', 'ms-15', 'ms-16', 'ms-17'], ['att-y7', 'att-y8', 'att-y9', 'att-y10']
ATT_NO = [8, 9, 10, 11]  # yo‘lakdagi katak raqami bilan bir xil
BAD = re.compile(r'qiziq fakt|ushbu rasm|yuqorida|rasmdagi|to‘g‘rimi|246-yil|Falastin, Finikiya va Suriyani', re.I)
T, W = 'Test savollari', 'Yozma savollar'


def norm(s):
    return re.sub(r'\W+', '', s.lower())


def ok(q):
    return isinstance(q.get('a'), list) and len(q['a']) == 4 and q.get('c') is not None and 'w' not in q \
        and len({norm(str(x)) for x in q['a']}) == 4 and not BAD.search(q['q']) \
        and (not q.get('img') or os.path.exists(os.path.join(ROOT, q['img'])))


used = {norm(q['q']) for k in ('milliy', 'attestatsiya') for t in S[k]['topics']
        if t['id'] not in MS_IDS + ATT_IDS for q in t['questions']}
GRADES = {'6': S['yangi']['grades']['6']['topics']}
for g in ('7', '8', '9', '10', '11'):
    b = Q2['yangi']['grades'][g]['books']
    GRADES[g] = b['uz']['topics'] + b['jahon']['topics']
R = random.Random('bank-var-2026')
POOL = {g: [(ti, q) for ti, t in enumerate(ts) for q in t['questions'] if ok(q)] for g, ts in GRADES.items()}
for p in POOL.values():
    R.shuffle(p)


def one_line(q):
    return '\n' not in q['q'] and not q.get('img')


def short(q):
    """Yozma va moslashtirish uchun: aniq, qisqa javobli sodda savol."""
    a = str(q['a'][q['c']])
    return one_line(q) and q['q'].endswith('?') and 3 <= len(a) <= 28 and len(a.split()) <= 3 \
        and not re.search(r',|\bva\b|%|\d+\s*ta\b|^\d+$', a) \
        and not re.search(r'qaysi biri|qaysilar|quyidagi|emas|qanday (davr|ma’no|fikr)', q['q'], re.I)


def typed(q):
    """Yozma javob terib kiritishga qulay: yakka yil yoki raqamsiz nom / atama."""
    a = str(q['a'][q['c']])
    if re.fullmatch(r'\d{3,4}-yil(da)?', a):
        return True
    return not re.search(r'\d|qariyb|ko‘proq|\bkishi|ikkita$|uch yuz|noibi|kuyovi|yaqinida$|asar', a)


def take(g, pred):
    for ti, q in POOL[g]:
        if norm(q['q']) not in used and pred(q):
            used.add(norm(q['q']))
            return ti, q
    raise SystemExit(f'savol yetmadi: {g}-sinf')


def pair(g, seen):
    """Bitta mavzudan javobi har xil ikkita sodda savol."""
    free = {}
    for ti, q in POOL[g]:
        a = norm(str(q['a'][q['c']]))
        if norm(q['q']) not in used and short(q) and typed(q) and a not in seen:
            lst = free.setdefault(ti, [])
            if all(norm(str(x['a'][x['c']])) != a for x in lst):
                lst.append(q)
                if len(lst) == 2:
                    for x in lst:
                        used.add(norm(x['q']))
                        seen.add(norm(str(x['a'][x['c']])))
                    return ti, lst
    raise SystemExit(f'juftlik yetmadi: {g}-sinf')


def mc(q, cat, pos):
    cor = q['a'][q['c']]
    a = [x for x in q['a'] if x != cor]
    R.shuffle(a)
    a.insert(pos, cor)
    out = {'q': q['q'], 'a': a, 'c': pos, 'e': q.get('e') or f'To‘g‘ri javob: {cor}', 'cat': cat}
    if q.get('img'):
        out['img'] = q['img']
    return out


def positions(n):
    p = [i % 4 for i in range(n)]
    R.shuffle(p)
    return p


def history(n, cat):
    """n ta savol: sinflar bo‘yicha teng, bir qismi murakkab (ko‘p qatorli / rasmli). Sinf tartibida."""
    gs = list(GRADES)
    quota = {g: n // 6 + (1 if i < n % 6 else 0) for i, g in enumerate(gs)}
    out, pos = [], positions(n)
    for g in gs:
        part = []
        for j in range(quota[g]):
            if j == 0 and any(q.get('img') and norm(q['q']) not in used for _, q in POOL[g]):
                part.append(take(g, lambda q: q.get('img'))[1])
            elif j < 2 and any(0 < q['q'].count('\n') <= 8 and norm(q['q']) not in used for _, q in POOL[g]):
                part.append(take(g, lambda q: 0 < q['q'].count('\n') <= 8)[1])
            else:
                part.append(take(g, one_line)[1])
        out += part[::-1]
    return [mc(q, cat, pos[i]) for i, q in enumerate(out)]


def answers(a):
    """Yozma javobning qabul qilinadigan shakllari."""
    a = a.strip()
    v = [a, a.replace('«', '').replace('»', ''), re.sub(r'\s*\(.*?\)', '', a)]
    m = re.fullmatch(r'(?:mil\. avv\. )?(\d{3,4})[- ]yil(?:da)?', a)
    if m:
        v += [m.group(1), m.group(1) + '-yil']
    return list(dict.fromkeys(x.strip() for x in v if x.strip()))


def ms_variant(i):
    qs = history(32, T)
    seen, six = set(), []
    for g in GRADES:
        q = take(g, lambda q: short(q) and norm(str(q['a'][q['c']])) not in seen)[1]
        seen.add(norm(str(q['a'][q['c']])))
        six.append(q)
    opts = [q['a'][q['c']] for q in six]
    R.shuffle(opts)
    head = '33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.\n'
    for q in R.sample(six, 3):
        cor = q['a'][q['c']]
        qs.append({'q': head + q['q'], 'a': opts, 'c': opts.index(cor), 'e': q.get('e') or f'To‘g‘ri javob: {cor}', 'cat': T})
    for g in ['6', '7', '7', '8', '8', '9', '9', '10', '10', '11']:
        ti, (q1, q2) = pair(g, seen)
        title = re.sub(r'^\W*[\d–-]+[- ]?(?:§|mavzu\w*)?[. ]*', '', GRADES[g][ti]['title']).strip('«» ')
        qs.append({'q': f'{g}-sinf. «{title}» mavzusi bo‘yicha savollarga javob yozing.', 'cat': W,
                   'w': [{'l': 'a', 'q': q1['q'], 'ok': answers(str(q1['a'][q1['c']]))},
                         {'l': 'b', 'q': q2['q'], 'ok': answers(str(q2['a'][q2['c']]))}]})
    assert len(qs) == 45
    return {'id': MS_IDS[i], 'title': f'{14 + i}-variant', 'exam': 1, 'ms': 1, 'min': 90, 'questions': qs}


PED = [q for t in S['pedagogika']['topics'] for q in t['questions'] if ok(q)]
R.shuffle(PED)


def att_variant(i):
    qs = history(35, 'Tarix')
    part = PED[i * 15:(i + 1) * 15]
    assert len(part) == 15, len(PED)
    pos = positions(15)
    ped = [mc(q, 'Kasb standarti' if re.search(r'standart|malaka|kasbiy', q['q'], re.I) else 'Pedagogik mahorat', pos[j])
           for j, q in enumerate(part)]
    ped.sort(key=lambda q: q['cat'] != 'Kasb standarti')
    return {'id': ATT_IDS[i], 'title': f'Attestatsiya namunasi · {ATT_NO[i]}-variant', 'exam': 1, 'min': 120, 'questions': qs + ped}


for key, new in (('milliy', [ms_variant(i) for i in range(4)]), ('attestatsiya', [att_variant(i) for i in range(4)])):
    tops = S[key]['topics']
    for t in new:
        j = next((k for k, x in enumerate(tops) if x['id'] == t['id']), None)
        if j is None:
            tops.append(t)
        else:
            tops[j] = t
        print(t['id'], t['title'], len(t['questions']), 'rasmli', sum(1 for q in t['questions'] if q.get('img')))
open(F, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')) + '\n')
