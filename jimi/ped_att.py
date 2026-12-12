"""«Pedagogika + Kasb standarti» bo‘limi: attestatsiya namunasidagi 5 variantning 36–50-testlari (75 ta).
Manba: «Attestatsiya namunasidagi test topshiriqlari» (Z. Jumanazarov, B. Hikmatov, H. Xoldorov) –
faqat savol, variantlar va kalit (tahlillarsiz) → jimi/ped_att_data.json.
Bo‘limdagi eski testlar o‘rniga yoziladi: ped-at1 … ped-at5 (har biri 15 savol).
Ishlatish: python3 jimi/ped_att.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    data = json.load(open(f'{HERE}/ped_att_data.json', encoding='utf-8'))
    tops = []
    for v in range(1, 6):
        qs = []
        for x in (y for y in data if y['v'] == v):
            a, c = x['a'], 'ABCD'.index(x['k'])
            assert len(a) == 4 and len(set(a)) == 4, (v, x['n'])
            qs.append({'q': x['q'], 'a': [a[c]] + [o for i, o in enumerate(a) if i != c], 'c': 0})
        assert len(qs) == 15, (v, len(qs))
        tops.append({'id': f'ped-at{v}', 'title': f'Pedagogika va kasb standarti · {v}-to‘plam', 'questions': qs})
    p = 'questions.json'
    d = json.load(open(p, encoding='utf-8'))
    d['sections']['pedagogika'] = {'topics': tops}
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')
    print(len(tops), 'to‘plam,', sum(len(t['questions']) for t in tops), 'savol')


if __name__ == '__main__':
    main()
