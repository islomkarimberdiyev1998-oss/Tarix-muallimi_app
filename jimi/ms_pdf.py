"""Milliy sertifikat: 7–10-variantlar (2025-yil may sinovlari asosida).

Foydalanish (repo ildizidan): python3 jimi/ms_pdf.py
jimi/ms_pdf_data.json -> questions.json sections.milliy.topics ga ms-7…ms-10 ni
qo'shadi (bor bo'lsa, almashtiradi) va Eyler–Venn rasmlarini (img/q/msN-venn1.svg) chizadi.
Xaritalar: img/q/msN-map1.jpg. Har variant: 35 test + 10 yozma (2 qismdan).
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import venn_svg

REPO = os.path.dirname(HERE)
TITLES = {
    'ms7': '7-variant (2025, 23-may)',
    'ms8': '8-variant (2025, 24-may)',
    'ms9': '9-variant',
    'ms10': '10-variant',
}
VENN = {
    'ms7': ('Portugaliya', 'Ispaniya'),
    'ms8': ('G‘aznaviylar', 'Saljuqiylar'),
    'ms9': ('Sopollitepa', 'Jarqo‘ton'),
    'ms10': ('Xitoy', 'Yaponiya'),
}
data = json.load(open(os.path.join(HERE, 'ms_pdf_data.json'), encoding='utf-8'))
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
tops = d['sections']['milliy']['topics']
for vid, Qs in data.items():
    assert len(Qs) == 45 and sum(1 for q in Qs if 'w' in q) == 10, vid
    for q in Qs:
        if 'img' in q:
            assert os.path.exists(os.path.join(REPO, q['img'])) or q['img'].endswith('.svg'), q['img']
    venn_svg(f'{vid}-venn1', *VENN[vid])
    tid = 'ms-' + vid[2:]
    t = {'id': tid, 'title': TITLES[vid], 'exam': 1, 'ms': 1, 'min': 90, 'questions': Qs}
    i = next((k for k, x in enumerate(tops) if x['id'] == tid), None)
    if i is None:
        tops.append(t)
    else:
        tops[i] = t
tops.sort(key=lambda x: int(x['id'].split('-')[1]) if x['id'].startswith('ms-') and x['id'].split('-')[1].isdigit() else 999)
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', ', '.join(TITLES.values()))
