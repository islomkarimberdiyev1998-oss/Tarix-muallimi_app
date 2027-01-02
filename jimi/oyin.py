#!/usr/bin/env python3
"""Ta’limiy o‘yinlar savollari: python3 jimi/oyin.py → oyin/<sinf>.json (5–11-sinf, yangi darsliklar).

{"topics":[{"t":mavzu, "e":[[savol, to‘g‘ri, xato, xato, xato]] (oson–o‘rta), "h":[...] (qiyin)}],
 "pe":[[savol, qisqa javob]], "ph":[[voqea, yil]]}  – juftini topish uchun.
"""
import json, os, random, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda f: json.load(open(os.path.join(ROOT, f), encoding='utf-8'))
Q1 = load('questions.json')['sections']['yangi']['grades']
Q2 = load('questions2.json')['sections']['yangi']['grades']
XR = load('xrono.json')['books']
N_E, N_H = 12, 8
BAD = re.compile(r'ushbu rasm|rasmdagi|yuqorida|xarita|diagramma|qiziq fakt', re.I)
YEAR = re.compile(r'\d{3,4}|asr|yil|mil\. avv')


def ok(q):
    return isinstance(q.get('a'), list) and len(q['a']) == 4 and isinstance(q.get('c'), int) and 'w' not in q \
        and not q.get('img') and not BAD.search(q['q']) and len(set(map(str, q['a']))) == 4 \
        and len(q['q']) <= 260 and max(len(str(x)) for x in q['a']) <= 90


def hard(q):
    cor = str(q['a'][q['c']])
    return '\n' in q['q'] or len(cor) > 40 or bool(YEAR.search(cor))


def row(q):
    return [q['q'], q['a'][q['c']]] + [x for i, x in enumerate(q['a']) if i != q['c']]


def main():
    os.makedirs(os.path.join(ROOT, 'oyin'), exist_ok=True)
    for g in range(5, 12):
        G, R = str(g), random.Random(f'oyin-{g}')
        if g < 7:
            topics = Q1[G]['topics']
        else:
            topics = Q2[G]['books']['uz']['topics'] + Q2[G]['books']['jahon']['topics']
        out, pe, ph = [], [], []
        for t in topics:
            qs = [q for q in t['questions'] if ok(q)]
            e, h = [q for q in qs if not hard(q)], [q for q in qs if hard(q)]
            for q in e:
                a = str(q['a'][q['c']])
                if '\n' not in q['q'] and len(q['q']) <= 90 and len(a) <= 28 and not re.search(r'qaysi biri|quyidagi|emas', q['q'], re.I):
                    pe.append([q['q'], a])
            if len(e) + len(h) >= 5:
                title = re.sub(r'^\W*[\d–-]+[- ]?(?:§|mavzu\w*)?[. ]*', '', t['title']).strip()
                out.append({'t': title, 'e': [row(q) for q in R.sample(e, min(N_E, len(e)))],
                            'h': [row(q) for q in R.sample(h, min(N_H, len(h)))]})
        for b in XR:
            if b['g'] == g:
                ph += [[v, s] for _, rows in b['secs'] for s, v in rows if len(v) <= 100 and len(s) <= 28 and re.search(r'\d', s)]
        if not ph:  # 5-sinf: xronologiya kitobi yo‘q – javobi yil / asr bo‘lgan savollar
            ph = [[q['q'], str(q['a'][q['c']])] for t in topics for q in t['questions']
                  if ok(q) and '\n' not in q['q'] and len(q['q']) <= 100 and YEAR.search(str(q['a'][q['c']])) and len(str(q['a'][q['c']])) <= 28]
        data = {'topics': out, 'pe': R.sample(pe, min(150, len(pe))), 'ph': R.sample(ph, min(150, len(ph)))}
        f = os.path.join(ROOT, 'oyin', f'{g}.json')
        open(f, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print(g, 'mavzu', len(out), 'oson', sum(len(t['e']) for t in out), 'qiyin', sum(len(t['h']) for t in out),
              'juft', len(data['pe']), len(data['ph']), os.path.getsize(f) // 1024, 'KB')


if __name__ == '__main__':
    main()
