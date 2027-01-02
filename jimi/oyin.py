#!/usr/bin/env python3
"""Ta’limiy o‘yinlar savollari: python3 jimi/oyin.py → oyin/<sinf>.json (5–11-sinf, yangi darsliklar).

{"books":{"" (5–6) yoki "uz"/"jahon" (7–11): [{"t":mavzu,
   "q":[[savol, to‘g‘ri, xato, xato, xato]] (aralash daraja),
   "w":[[so‘z, izoh-savol yoki ""]] – «Juftini top» kartochkalari}]}}
Mavzular ilovadagi tartibda, birortasi tushirib qoldirilmaydi (raqam = tartib).
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda f: json.load(open(os.path.join(ROOT, f), encoding='utf-8'))
Q1 = load('questions.json')['sections']['yangi']['grades']
Q2 = load('questions2.json')['sections']['yangi']['grades']
BAD = re.compile(r'ushbu rasm|rasmdagi|yuqorida|xarita|diagramma|qiziq fakt', re.I)
N_W = 16


def ok(q):
    return isinstance(q.get('a'), list) and len(q['a']) == 4 and isinstance(q.get('c'), int) and 'w' not in q \
        and not q.get('img') and not BAD.search(q['q']) and len(set(map(str, q['a']))) == 4 \
        and len(q['q']) <= 300 and max(len(str(x)) for x in q['a']) <= 90


def row(q):
    return [q['q'], q['a'][q['c']]] + [x for i, x in enumerate(q['a']) if i != q['c']]


def word(a):
    """Kartochkaga sig‘adigan nom yoki atama."""
    a = str(a).strip().rstrip('.')
    return a if 2 < len(a) <= 20 and len(a.split()) <= 3 and max(map(len, a.split())) <= 14 \
        and not re.search(r'\d|[,;:(]|\bva\b|^(ha|yo‘q|hech|barcha)\b', a, re.I) \
        and not re.fullmatch(r'[IVXL]+([–-][IVXL]+)?.*(asr|ming).*', a) else None


def words(qs):
    out, seen = [], set()

    def add(w, hint):
        if w and w.lower() not in seen:
            seen.add(w.lower())
            out.append([w, hint])

    for q in qs:
        if '\n' not in q['q']:
            add(word(q['a'][q['c']]), q['q'])
    for q in qs:
        if len(out) >= N_W:
            break
        for x in q['a']:
            add(word(x), '')
    return out[:N_W]


def main():
    os.makedirs(os.path.join(ROOT, 'oyin'), exist_ok=True)
    for g in range(5, 12):
        G = str(g)
        src = {'': Q1[G]['topics']} if g < 7 else {b: Q2[G]['books'][b]['topics'] for b in ('uz', 'jahon')}
        books = {}
        for b, topics in src.items():
            out = []
            for t in topics:
                qs = [q for q in t['questions'] if ok(q)]
                out.append({'t': t['title'], 'q': [row(q) for q in qs], 'w': words(qs)})
            for i, x in enumerate(out):  # 10 juftga yetmasa – qo‘shni mavzulardan
                for j in sorted(range(len(out)), key=lambda j: abs(j - i)):
                    if len(x['w']) >= 10:
                        break
                    x['w'] += [w for w in out[j]['w'] if w[0].lower() not in {y[0].lower() for y in x['w']}][:10 - len(x['w'])]
            books[b] = out
            print(g, b or '-', 'mavzu', len(out), 'savol min', min(len(x['q']) for x in out), 'so‘z min', min(len(x['w']) for x in out))
        f = os.path.join(ROOT, 'oyin', f'{g}.json')
        open(f, 'w', encoding='utf-8').write(json.dumps({'books': books}, ensure_ascii=False, separators=(',', ':')))
        print(g, os.path.getsize(f) // 1024, 'KB')


if __name__ == '__main__':
    main()
