#!/usr/bin/env python3
"""Milliy sertifikat qolipidagi 40 talik javobsiz testlar, mavzular guruhlari bo‘yicha: python3 jimi/msguruh.py

Har kitob (yangi darsliklar 6–11-sinf) mavzulari ketma-ket 5–7 tadan guruhlanadi (savollar soni tenglashtiriladi);
har guruhga 37 ta A–D + 3 ta moslashtirish (A–F), yozma yo‘q. Natija: mita_out/msguruh/NN-<kitob>.pdf
(kitobning barcha testlari, har biri yangi betdan) va NN-<kitob>-kalit.txt.
"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mstest as M  # noqa: E402

B = M.Q2['yangi']['grades']
BOOKS = [('6-sinf', '6-sinf · Tarix (Qadimgi dunyo tarixi)', [t for t in M.T6 if t['title'] != 'Kirish'])] + \
    [(f'{g}-sinf-{fn}', f'{g}-sinf · {nom}', B[g]['books'][k]['topics'])
     for g in ('7', '8', '9', '10', '11') for k, fn, nom in (('uz', 'Uzbek', 'O‘zbekiston tarixi'), ('jahon', 'Jahon', 'Jahon tarixi'))]


def split(ts):
    """Ketma-ket 5–7 mavzulik guruhlar; guruhlar soni ≈ n/6, savollar soni imkon qadar teng."""
    n = len(ts); g = max(1, round(n / 6)); w = [sum(map(M.ok, t['questions'])) for t in ts]; avg = sum(w) / g
    best = {(0, 0): (0, [])}
    for k in range(1, g + 1):
        for i in range(n + 1):
            c = [(best[k - 1, i - s][0] + (sum(w[i - s:i]) - avg) ** 2, best[k - 1, i - s][1] + [(i - s, i)])
                 for s in (5, 6, 7) if (k - 1, i - s) in best]
            if c:
                best[k, i] = min(c)
    return best[g, n][1]


def num(t):
    return re.match(r'[\d–-]*\d', t['title']).group()


def main():
    M.NW, M.JAVOBSIZ = 0, True
    for t in [t for _, _, ts in BOOKS for t in ts]:  # «Qiziq fakt» va rasmga ishora qiluvchi savollarsiz
        t['questions'] = [q for q in t['questions'] if not re.search(r'qiziq fakt|ushbu rasm', q['q'], re.I)]
    out = os.path.join(M.ROOT, 'mita_out', 'msguruh'); os.makedirs(out, exist_ok=True)
    for no, (fn, title, ts) in enumerate(BOOKS, 1):
        keys = []
        for i, (a, b) in enumerate(split(ts), 1):
            part = ts[a:b]; first, last = num(part[0]).split('–')[0], num(part[-1]).split('–')[-1]
            rng = f'{first.split("-")[0]}–{last.split("-")[-1]}-' + ('§' if '§' in part[-1]['title'] else 'mavzu')
            k = f'g-{fn}-{i}'; M.RANGES[k] = (title, f'{fn}-{i}', part, rng); keys.append(k)
        M.main(keys)
        base = os.path.join(M.ROOT, 'mita_out', 'mstest')
        files = [os.path.join(base, f'{fn}-{i}-javobsiz') for i in range(1, len(keys) + 1)]
        name = os.path.join(out, f'{no:02d}-{fn}')
        subprocess.run(['pdfunite'] + [f + '.pdf' for f in files] + [name + '.pdf'], check=True)
        with open(name + '-kalit.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(open(x + '-kalit.txt', encoding='utf-8').read() for x in files))
        for x in files:
            os.remove(x + '.pdf'); os.remove(x + '-kalit.txt')
        print(f'{no:02d}-{fn}', [M.RANGES[k][3] for k in keys])


if __name__ == '__main__':
    main()
