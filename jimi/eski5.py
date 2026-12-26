"""Eski darslik: 5-sinf «Tarixdan hikoyalar» — Kirish va 1–52-mavzular, sodda savollar.

Foydalanish (repo ildizidan): python3 jimi/eski5.py
questions.json -> sections.eski.grades['5'].topics (e5p0 … e5p52) savollarini qayta yozadi.
Savol formati: {q, a:[to'g'ri, ...], c:0, e}; «To‘g‘ri/Noto‘g‘ri» savollarda c – javob indeksi.
Savollar: jimi/eski5_1.py (Kirish, 1–17), eski5_2.py (18–31), eski5_3.py (32–42), eski5_4.py (43–52).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eski5_q as Q  # noqa: E402
import eski5_1, eski5_2, eski5_3, eski5_4  # noqa: E402,F401


def main():
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'questions.json')
    d = json.load(open(p, encoding='utf-8'))
    tops = d['sections']['eski']['grades']['5']['topics']
    ids = [t['id'] for t in tops]
    extra = [k for k in Q.T if k not in ids]
    assert not extra, extra
    for t in tops:
        if Q.T.get(t['id']):
            t['questions'] = Q.T[t['id']]
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')
    n = sum(len(v) for v in Q.T.values())
    miss = [k for k in ids if not Q.T.get(k)]
    print(len(Q.T), 'mavzu,', n, 'savol; savolsiz:', miss)


if __name__ == '__main__':
    main()
