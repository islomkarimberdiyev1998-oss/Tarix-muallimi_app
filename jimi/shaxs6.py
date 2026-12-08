"""Qiziqarli tarix → Tarixiy shaxslar: 6-sinf testlari.

Foydalanish (repo ildizidan):  python3 jimi/shaxs6.py
questions.json dagi sections.qz_shaxs.topics ga «6-sinf · N-to‘plam» testlarini
qo'shadi (avvalgi qz_shaxs6_* to'plamlari almashtiriladi, boshqalari tegilmaydi).
Manba: jimi/shaxs6_data.py (6-sinf «Qadimgi dunyo tarixi», 2017).
Har bir shaxsga: surati bo'lsa – «Suratdagi tarixiy shaxs kim?» (img/q/sh6/<slug>.jpg)
va bitta matnli savol (ta'rif → shaxs yoki shaxs → ta'rif, navbatma-navbat).
Chalg'ituvchi javoblar avvalo shu bo'limdagi shaxslardan olinadi.
"""
import json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from shaxs6_data import P

# Surat shaxsning o'zini ko'rsatmaydigan (sahna, buyum, yozuv) hollar – surat savoli tuzilmaydi
NO_PHOTO_Q = {
    'menes', 'navuxodonosor-ii', 'kiaksar', 'kir-ii', 'kambiz-ii', 'tutmos-ii', 'ashoka', 'chjan-syan',
    'bess', 'oksiart', 'ravshanak', 'romul', 'miron',  # yozuv, relyef, sahna, asari
    'antiox-i', 'diodot', 'yevtidem', 'demetriy', 'mitridat-i', 'kudzula-kadfiz', 'vima-kadfiz', 'kanishka',  # tangalar
}

def uz(s):
    s = re.sub(r"([OoGg])'", r"\1‘", s)
    return s.replace("'", "’")

def slug(n):
    n = uz(n).lower()
    for a, b in [('o‘', 'o'), ('g‘', 'g'), ('’', ''), ('sh', 'sh')]:
        n = n.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', n).strip('-')

def people():
    out = []
    for sec, L in P:
        for n, w, d in L:
            out.append({'sec': sec, 'n': uz(n), 'd': uz(d), 'slug': slug(n)})
    return out

def build():
    R = random.Random('qz_shaxs6')
    ps = people()
    names = {p['n'] for p in ps}; descs = {p['d'] for p in ps}
    assert len(names) == len(ps) and len(descs) == len(ps)
    def distract(p, k=3):
        same = [x for x in ps if x['sec'] == p['sec'] and x is not p]
        rest = [x for x in ps if x['sec'] != p['sec']]
        R.shuffle(same); R.shuffle(rest)
        return (same + rest)[:k]
    qs = []
    for i, p in enumerate(ps):
        e = f"{p['n']} — {p['d']}."
        img = f"img/q/sh6/{p['slug']}.jpg"
        if os.path.exists(os.path.join(ROOT, img)) and p['slug'] not in NO_PHOTO_Q:
            qs.append({'q': 'Suratdagi tarixiy shaxs kim?', 'a': [p['n']] + [x['n'] for x in distract(p)], 'c': 0, 'e': e, 'img': img})
        if i % 2 == 0:
            qs.append({'q': f"Ta’rifga mos tarixiy shaxsni toping:\n{p['d']}", 'a': [p['n']] + [x['n'] for x in distract(p)], 'c': 0, 'e': e})
        else:
            qs.append({'q': f"{p['n']} kim bo‘lgan?", 'a': [p['d']] + [x['d'] for x in distract(p)], 'c': 0, 'e': e})
    R.shuffle(qs)
    nt = -(-len(qs) // 20); per = -(-len(qs) // nt)
    return [{'id': f'qz_shaxs6_{k // per + 1}', 'title': f'6-sinf · {k // per + 1}-to‘plam', 'questions': qs[k:k + per]}
            for k in range(0, len(qs), per)]

if __name__ == '__main__':
    f = os.path.join(ROOT, 'questions.json')
    d = json.load(open(f, encoding='utf-8'))
    sec = d['sections']['qz_shaxs']
    new = build()
    sec['topics'] = [t for t in sec['topics'] if not t['id'].startswith('qz_shaxs6_')] + new
    open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
    print(len(new), 'to‘plam:', [len(t['questions']) for t in new], '| suratli:', sum(1 for t in new for q in t['questions'] if q.get('img')))
