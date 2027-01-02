#!/usr/bin/env python3
"""Xronologiya kitoblari (PDF) → xrono.json (faqat sana va voqea).

Ishlatish: python3 jimi/xrono.py PDF1 PDF2 ...   (fayl nomida: 6-sinf_Tarix_2022, 7-sinf_Jahon_2022 ...)
Natija: xrono.json – {books:[{k,g,t,y,n,secs:[[nom,[[sana,voqea],...]],...]}]}
Ilovada: Kurslar → Qo‘llanma → «tarix_muallimi Xronologiya Kitob» va Qiziqarli tarix → «Xronogame».
Mualliflar ismi va havolalar yozilmaydi.
"""
import json, logging, os, re, sys
import pdfplumber

logging.disable(logging.WARNING)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# PDF shriftidagi xususiy belgilar
PUA = {'': '(', '': ')', '': '–', '': '–', '': '-', '': '+', '': ':'}
NAMES = {'Tarix': 'Tarix', 'Jahon': 'Jahon tarixi', 'O_zbek': 'O‘zbekiston tarixi'}


JUNK = r'Kurs afzalliklari|Ustozlar jamoasi|Darslar onlayn formatda|Murojaat uchun|Tuzuvchi:\s*Bahrom Hikmatov'


def clean(s):
    for a, b in PUA.items():
        s = s.replace(a, b)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(JUNK, ' ', s); s = re.sub(r'\s+', ' ', s).strip()   # sahifa pastidagi reklama va muallif
    s = re.sub(r'(\d)- (?=[a-zA-Zo‘g‘ʻ])', r'\1-', s)      # «3- mingyillik» → «3-mingyillik»
    s = re.sub(r'(\w)- (?=[a-z])', r'\1-', s)               # qator ko‘chishidagi chiziqcha
    s = s.replace(' - ', ' – ').replace('( ', '(').replace(' )', ')')
    return s


def parse(f):
    pdf = pdfplumber.open(f)
    total = int(re.search(r'Jami\s+(\d+)\s+ta', pdf.pages[0].extract_text().replace('\n', ' ')).group(1))
    rows, sec = [], None
    for pg in pdf.pages[2:]:
        H = pg.height
        ws = [w for w in pg.extract_words(extra_attrs=['size']) if 35 < w['top'] < H - 45]
        big = sorted([w for w in ws if w['size'] > 11.5], key=lambda w: (w['top'], w['x0']))
        skip = set()
        for b in big + [w for w in ws if w['text'] == '№']:
            for w in ws:
                if abs(w['top'] - b['top']) < (8 if b in big else 6):
                    skip.add(id(w))
        heads = []   # (top, nom)
        for b in big:
            if re.fullmatch(r'[A-ZO‘G‘ʻ’\'-]{3,}', b['text']):
                heads.append((b['top'], b['text'].capitalize().replace('O‘', 'O‘')))
        ws = [w for w in ws if id(w) not in skip]
        nums = sorted([w for w in ws if w['x0'] < 68 and re.fullmatch(r'\d+', w['text'])], key=lambda w: w['top'])
        rs = []
        for n in nums:
            for t, nm in heads:
                if t < n['top']:
                    sec = nm
            rs.append({'n': int(n['text']), 't': n['top'], 'S': [], 'V': [], 'sec': sec})
        for t, nm in heads:   # sahifa oxiridagi sarlavha – keyingi sahifa uchun
            sec = nm
        if rs:
            sec = rs[-1]['sec'] if not any(t > rs[-1]['t'] for t, _ in heads) else sec
        cont = rows[-1] if rows else None
        for w in ws:
            if w['x0'] < 68:
                continue
            tgt = None
            for r in rs:
                if r['t'] - 6 <= w['top']:
                    tgt = r
            tgt = tgt or cont
            if tgt is not None:
                (tgt['S'] if w['x0'] < 198 else tgt['V']).append(w)
        rows += rs
    J = lambda L: clean(' '.join(w['text'] for w in sorted(L, key=lambda w: (round(w['top'] / 3), w['x0']))))
    out = [(r['n'], r['sec'], J(r['S']), J(r['V'])) for r in rows]
    assert [r[0] for r in out] == list(range(1, total + 1)), (f, len(out), total)
    return out


def main(paths):
    books = []
    for f in paths:
        m = re.search(r'(\d+)-sinf_(Tarix|Jahon|O_zbek)_(\d{4})', os.path.basename(f))
        g, b, y = m.groups()
        rows = parse(f)
        secs = []
        for _, s, sana, voq in rows:
            if not secs or secs[-1][0] != s:
                secs.append([s, []])
            secs[-1][1].append([sana, voq])
        k = g + {'Tarix': 't', 'Jahon': 'j', 'O_zbek': 'u'}[b]
        books.append({'k': k, 'g': int(g), 't': f'{g}-sinf · {NAMES[b]}', 'y': int(y), 'n': len(rows), 'secs': secs})
        print(k, len(rows), [(s, len(x)) for s, x in secs])
    books.sort(key=lambda x: (x['g'], x['k'][-1] != 't', x['k'][-1] != 'u'))
    json.dump({'books': books}, open(os.path.join(ROOT, 'xrono.json'), 'w'), ensure_ascii=False, separators=(',', ':'))


if __name__ == '__main__':
    main(sys.argv[1:])
