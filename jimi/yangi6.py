"""Yangilangan darslik: 6-sinf «Tarix. Qadimgi dunyo tarixi» (2022), Kirish va 1–50-mavzular.

Foydalanish (repo ildizidan): python3 jimi/yangi6.py
questions.json -> sections.yangi.grades['6'].topics (6p0 … 6p49-50) savollarini qayta yozadi.
Savol formati: {q, a:[to'g'ri, ...], c:0, e}. Faqat darslik matnidan.
Savollar qismlarga bo‘lingan: jimi/yangi6_*.py (q1 – 1–11, q2 – 12–26, q3 – 27–40, q4 – 41–50).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yangi6_q as Q  # noqa: E402
import yangi6_1, yangi6_2, yangi6_3, yangi6_4  # noqa: E402,F401


def main():
    p = 'questions.json'
    d = json.load(open(p, encoding='utf-8'))
    tops = d['sections']['yangi']['grades']['6']['topics']
    ids = [t['id'] for t in tops]
    miss = [k for k in ids if not Q.T.get(k)]
    extra = [k for k in Q.T if k not in ids]
    assert not extra, extra
    for t in tops:
        if Q.T.get(t['id']):
            t['questions'] = Q.T[t['id']]
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')
    n = sum(len(v) for v in Q.T.values())
    print(len(Q.T), 'mavzu,', n, 'savol; savolsiz:', miss)
    for t in tops:
        print(f"  {t['id']:8} {len(t['questions']):3}  {t['title']}")


if __name__ == '__main__':
    main()
