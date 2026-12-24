#!/usr/bin/env python3
"""Ikki (yoki bir necha) kitobdan yopiq (A–D) test, javobsiz PDF: python3 jimi/yopiq.py

Hozirgi to‘plam: 6-sinf §1–21 va 10-sinf O‘zbekiston tarixi 1–26-mavzu, 25 tadan.
Dizayn – «Zanjir» (ZANJIR_JSON, javobsiz); kalit alohida -kalit.txt faylida.
"""
import json, os, random, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mstest import T6, T10, ok  # noqa: E402

PARTS = [(6, T6[1:21], 25), (10, T10['uz']['topics'][:26], 25)]
NAME = '6-va-10-sinf-yopiq-test-50'


def main():
    R = random.Random('yopiq-6-10'); qs, seen = [], set()
    for grade, topics, n in PARTS:
        pools = []
        for t in topics:
            p = [q for q in t['questions'] if ok(q) and not q.get('img') and q['q'].count('\n') <= 6
                 and not re.search(r'qiziq fakt|ushbu rasm|yuqorida', q['q'], re.I) and len({str(x) for x in q['a']}) == 4]
            R.shuffle(p); pools.append(p)
        order = list(range(len(pools))); R.shuffle(order); got = []
        while len(got) < n:
            for j in order:
                q = next((q for q in pools[j] if q['q'] not in seen), None)
                if q and len(got) < n:
                    seen.add(q['q']); got.append((j, q))
        for _, q in sorted(got, key=lambda x: x[0]):  # mavzular tartibida
            c = str(q['a'][q['c']])
            qs.append(['oddiy', grade, q['q'], [c] + [str(x) for i, x in enumerate(q['a']) if i != q['c']]])
    auto = {'sana': '2026-12-24', 'qs': qs, 'soni': len(qs), 'nom': 'YOPIQ TEST', 'fayl': NAME, 'javobsiz': True,
            'sub': '6-sinf (1–21-§) · 10-sinf O‘zbekiston tarixi (1–26-mavzu)'}
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'z.json'); json.dump(auto, open(p, 'w'), ensure_ascii=False)
        subprocess.run([sys.executable, os.path.join(HERE, 'zanjir', 'zanjir.py'), '1'], check=True, env=dict(os.environ, ZANJIR_JSON=p))


if __name__ == '__main__':
    main()
