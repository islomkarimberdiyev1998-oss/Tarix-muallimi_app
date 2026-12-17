"""«MITA viktorinasi» (29-dekabr) – har sinf uchun 40 ta savol → vk.json.

Foydalanish (repo ildizidan):  python3 jimi/viktorina.py
Sinflar: 5, 6, 7u (O‘zbekiston tarixi), 7j (Jahon tarixi), 8, 9, 10, 11 – faqat yangi darsliklar.
Savollar bankdan tanlanadi: 4 variantli, rasmsiz, eng murakkablari (uzun, ko‘p bandli – moslash,
xronologiya, T/N jadvali) ustun; mavzular bo‘ylab teng taqsimlanadi (barqaror seed).
8–11-sinfda 20 ta O‘zbekiston tarixi + 20 ta Jahon tarixi.
"""
import json, os, random, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
DAY = '2026-12-29'; N = 40; MIN = 60
NAMES = {'5': '5-sinf', '6': '6-sinf', '7u': '7-sinf · O‘zbekiston tarixi', '7j': '7-sinf · Jahon tarixi',
         '8': '8-sinf', '9': '9-sinf', '10': '10-sinf', '11': '11-sinf'}


def hard(q):
    s = len(q['q']) + sum(len(a) for a in q['a']) * .5
    if re.search(r'\n1\)', q['q']): s += 120
    if re.search(r'moslash|xronologik|ketma-ketlik|to‘g‘ri \(T\)|ortiqcha', q['q'], re.I): s += 60
    return s


def pick(topics, n, seed, cat):
    r = random.Random(seed)
    per = []
    for t in topics:
        if t.get('exam') or t.get('hide'):
            continue
        qs = [q for q in t.get('questions', []) if not q.get('img') and not q.get('w') and isinstance(q.get('a'), list)
              and len(q['a']) == 4 and q.get('c') is not None and not q.get('fx')]
        qs.sort(key=hard, reverse=True)
        qs = qs[:max(3, len(qs) // 3)]  # mavzuning eng murakkab uchdan biri
        r.shuffle(qs)
        if qs:
            per.append(qs)
    r.shuffle(per)
    out, i = [], 0
    while len(out) < n and any(per):
        p = per[i % len(per)]
        if p:
            q = p.pop()
            ok = q['a'][q['c']]; a = list(q['a']); r.shuffle(a)
            out.append({'q': q['q'], 'a': a, 'c': a.index(ok), 'e': q.get('e', ''), 'cat': cat})
        i += 1
    assert len(out) == n, (seed, len(out))
    return out


def main():
    d1 = json.load(open(os.path.join(ROOT, 'questions.json')))['sections']['yangi']['grades']
    d2 = json.load(open(os.path.join(ROOT, 'questions2.json')))['sections']['yangi']['grades']
    bk = lambda G, b: d2[G]['books'][b]['topics']
    U, J = 'O‘zbekiston tarixi', 'Jahon tarixi'
    cls = {
        '5': pick(d1['5']['topics'], N, 'vk-5', 'Tarix'),
        '6': pick(d1['6']['topics'], N, 'vk-6', 'Qadimgi dunyo'),
        '7u': pick(bk('7', 'uz'), N, 'vk-7u', U),
        '7j': pick(bk('7', 'jahon'), N, 'vk-7j', J),
    }
    for G in ('8', '9', '10', '11'):
        a = pick(bk(G, 'uz'), N // 2, f'vk-{G}u', U) + pick(bk(G, 'jahon'), N // 2, f'vk-{G}j', J)
        random.Random(f'vk-{G}').shuffle(a)
        cls[G] = a
    out = {'day': DAY, 'min': MIN, 'cls': {k: {'title': 'MITA viktorinasi · ' + NAMES[k], 'questions': v} for k, v in cls.items()}}
    json.dump(out, open(os.path.join(ROOT, 'vk.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print('vk.json:', {k: len(v) for k, v in cls.items()})


if __name__ == '__main__':
    main()
