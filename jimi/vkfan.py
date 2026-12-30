"""CHEMPION viktorinasi – boshqa fanlar savollari.

python3 jimi/vkfan.py  →  vk.json["fan"][<fan>]["cls"][<daraja>] = {title, questions, pm}
Savollar: jimi/vkfan/<fan>.py, L[daraja] = 30 ta (savol, to‘g‘ri, xato1, xato2, xato3).
Olimpiada namunasidagi ballar: 1–10 – 0,9; 11–20 – 1,5; 21–30 – 2,6 (jami 50).
To‘g‘ri javob o‘rni A–D bo‘yicha teng, aralashtirish barqaror (seed).
"""
import json, os, random, runpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAN = {'fizika': 'Fizika', 'kimyo': 'Kimyo', 'bio': 'Biologiya', 'ona': 'Ona tili va adabiyot', 'rus': 'Rus tili',
       'ingliz': 'Ingliz tili', 'geo': 'Geografiya', 'huquq': 'Huquq'}
LV = {'68': '6–8-sinf', '69': '6–9-sinf', '610': '6–10-sinf', '611': '6–11-sinf'}
BALL = [(10, 0.9), (20, 1.5), (30, 2.6)]


def level(fan, key, items):
    r = random.Random(f'vkfan-{fan}-{key}')
    n = len(items)
    pos = [i % 4 for i in range(n)]; r.shuffle(pos)
    out = []
    for i, (q, right, *wrong) in enumerate(items):
        a = list(wrong); r.shuffle(a); a.insert(pos[i], right)
        out.append({'q': q, 'a': a, 'c': pos[i], 'cat': FAN[fan], 'b': next(v for lim, v in BALL if i < lim)})
    return {'title': f'CHEMPION · {FAN[fan]} · {LV[key]} (ikkinchi chorakgacha)', 'questions': out,
            'pm': round(sum(x['b'] for x in out), 1)}


def main():
    p = os.path.join(ROOT, 'vk.json')
    d = json.load(open(p))
    d.setdefault('fan', {})
    for fan in FAN:
        L = runpy.run_path(os.path.join(ROOT, 'jimi', 'vkfan', fan + '.py'))['L']
        d['fan'][fan] = {'cls': {k: level(fan, k, L[k]) for k in LV if k in L}}
        for k, v in d['fan'][fan]['cls'].items():
            assert len(v['questions']) == 30 and v['pm'] == 50, (fan, k)
            print(fan, k, len(v['questions']), 'savol,', v['pm'], 'ball')
    json.dump(d, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))


if __name__ == '__main__':
    main()
