"""«CHEMPION» viktorinasi (29-dekabr, 09:00) – 4 daraja × 40 savol → vk.json.

Foydalanish (repo ildizidan):  python3 jimi/viktorina.py
Darajalar (ikkinchi chorakgacha): 6–8, 6–9, 6–10, 6–11-sinf. Oldingi sinflar – butun darslik,
oxirgi sinf – ikkinchi chorak oxirigacha (CUT). Faqat yangi darsliklar.
Savollar bankdan: eng murakkablari (ko‘p bandli – moslash, xronologiya, T/N) va xarita / Eyler–Venn
rasmlari; olimpiada kabi baholanadi: 1–10 – 0,65 ball, 11–25 – 1,2 ball, 26–40 – 1,7 ball (jami 50).
"""
import json, os, random, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
DAY = '2026-12-29'; START = '09:00'; N = 40; MIN = 60
BALL = [(10, 0.65), (25, 1.2), (40, 1.7)]  # olimpiada nisbatida, jami 50
# ikkinchi chorak oxiri: mavzu raqami (shu mavzu ham kiradi)
CUT = {('8', 'jahon'): 12,   # O‘rta asrlarda Eron
       ('8', 'uz'): 12,      # Amir Temurning davlat chegaralarini mustahkamlashi
       ('9', 'jahon'): 14,   # Osiyo va Afrika: an’anaviy jamiyatlar
       ('9', 'uz'): 16,      # 17-§. Xiva xonligining tashkil topishi
       ('10', 'jahon'): 14,  # Ikkinchi jahon urushining kelib chiqish sabablari
       ('10', 'uz'): 11,     # Turkistonda jadidchilik harakati
       ('11', 'jahon'): 13,  # Italiya
       ('11', 'uz'): 12}     # Jismoniy tarbiya va sportning rivojlanishi
# daraja: [(sinf, kitob, savollar soni)]
LEVELS = {
    '68': ('6–8-sinf (ikkinchi chorakgacha)', [('6', None, 6), ('7', 'jahon', 7), ('7', 'uz', 7), ('8', 'jahon', 10), ('8', 'uz', 10)]),
    '69': ('6–9-sinf (ikkinchi chorakgacha)', [('6', None, 4), ('7', 'jahon', 4), ('7', 'uz', 4), ('8', 'jahon', 4), ('8', 'uz', 4),
                                              ('9', 'jahon', 10), ('9', 'uz', 10)]),
    '610': ('6–10-sinf (ikkinchi chorakgacha)', [('6', None, 2), ('7', 'jahon', 2), ('7', 'uz', 2), ('8', 'jahon', 3), ('8', 'uz', 3),
                                                ('9', 'jahon', 4), ('9', 'uz', 4), ('10', 'jahon', 10), ('10', 'uz', 10)]),
    '611': ('6–11-sinf (ikkinchi chorakgacha)', [('6', None, 2), ('7', 'jahon', 2), ('7', 'uz', 2), ('8', 'jahon', 2), ('8', 'uz', 2),
                                                ('9', 'jahon', 2), ('9', 'uz', 2), ('10', 'jahon', 3), ('10', 'uz', 3),
                                                ('11', 'jahon', 10), ('11', 'uz', 10)]),
}
NIMG = 5  # har darajada xarita / Venn savollari


def hard(q):
    s = len(q['q']) + sum(len(a) for a in q['a']) * .5
    if re.search(r'\n1\)|\na\)', q['q']): s += 120
    if re.search(r'moslash|xronologik|ketma-ketlik|to‘g‘ri \(T\)|ortiqcha|xarita|Venn', q['q'], re.I): s += 60
    if q.get('img'): s += 200
    return s


def ok(q):
    return not q.get('w') and isinstance(q.get('a'), list) and len(q['a']) == 4 and q.get('c') is not None \
        and not q.get('fx') and (not q.get('img') or os.path.exists(os.path.join(ROOT, q['img'])))


def topics(d1, d2, g, b, top):
    if b is None:
        ts = d1[g]['topics']
    else:
        ts = d2[g]['books'][b]['topics']
        if g == top:  # oxirgi sinf – ikkinchi chorakgacha
            ts = ts[:CUT[(g, b)]]
    return [t for t in ts if not t.get('exam') and not t.get('hide')]


def cat(g, b):
    return f'{g}-sinf · ' + ('Qadimgi dunyo tarixi' if b is None else 'Jahon tarixi' if b == 'jahon' else 'O‘zbekiston tarixi')


def pick(ts, n, r, img_ok):
    """Mavzular bo‘ylab teng: har mavzuning eng murakkab uchdan biridan."""
    per = []
    for t in ts:
        qs = [q for q in t['questions'] if ok(q) and (img_ok or not q.get('img'))]
        qs.sort(key=hard, reverse=True)
        qs = qs[:max(3, len(qs) // 3)]
        r.shuffle(qs)
        if qs:
            per.append(qs)
    r.shuffle(per)
    out, i = [], 0
    while len(out) < n and any(per):
        p = per[i % len(per)]
        if p:
            out.append(p.pop())
        i += 1
    assert len(out) == n, len(out)
    return out


def level(d1, d2, key):
    title, parts = LEVELS[key]
    r = random.Random(f'chempion-{key}')
    top = parts[-1][0]
    qs = []
    # xarita / Venn – oxirgi sinf kitoblaridan
    imgs = []
    for g, b, _ in parts:
        if g == top:
            imgs += [(g, b, q) for t in topics(d1, d2, g, b, top) for q in t['questions'] if ok(q) and q.get('img')]
    r.shuffle(imgs)
    imgs = imgs[:NIMG]
    used = {id(q) for _, _, q in imgs}
    need = {}
    for g, b, _ in imgs:
        need[(g, b)] = need.get((g, b), 0) + 1
    for g, b, n in parts:
        m = n - need.get((g, b), 0)
        ts = [{**t, 'questions': [q for q in t['questions'] if id(q) not in used]} for t in topics(d1, d2, g, b, top)]
        qs += [(g, b, q) for q in pick(ts, m, r, False)]
    qs += imgs
    assert len(qs) == N, (key, len(qs))
    qs.sort(key=lambda x: hard(x[2]))  # osondan qiyinga: ball pog‘onalari
    out = []
    pos = [i % 4 for i in range(N)]; r.shuffle(pos)  # to‘g‘ri javob o‘rni A–D bo‘yicha teng
    for i, (g, b, q) in enumerate(qs):
        ball = next(v for lim, v in BALL if i < lim)
        right = q['a'][q['c']]; a = [x for x in q['a'] if x != right]; r.shuffle(a); a.insert(pos[i], right)
        x = {'q': q['q'], 'a': a, 'c': a.index(right), 'e': q.get('e', ''), 'cat': cat(g, b), 'b': ball}
        if q.get('img'):
            x['img'] = q['img']
        out.append(x)
    return {'title': 'CHEMPION · ' + title, 'questions': out, 'pm': round(sum(q['b'] for q in out), 1)}


def main():
    d1 = json.load(open(os.path.join(ROOT, 'questions.json')))['sections']['yangi']['grades']
    d2 = json.load(open(os.path.join(ROOT, 'questions2.json')))['sections']['yangi']['grades']
    cls = {k: level(d1, d2, k) for k in LEVELS}
    out = {'day': DAY, 'start': START, 'min': MIN, 'cls': cls}
    try:  # boshqa fanlar (jimi/vkfan.py) saqlanadi
        old = json.load(open(os.path.join(ROOT, 'vk.json')))
        if old.get('fan'):
            out['fan'] = old['fan']
    except (OSError, ValueError):
        pass
    json.dump(out, open(os.path.join(ROOT, 'vk.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    for k, v in cls.items():
        print(k, v['title'], len(v['questions']), 'savol,', v['pm'], 'ball,', sum(1 for q in v['questions'] if q.get('img')), 'rasmli')


if __name__ == '__main__':
    main()
