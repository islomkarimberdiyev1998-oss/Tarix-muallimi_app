"""Milliy sertifikat variantlari uchun umumiy yordamchi (ms_variant11..13).

V = MS('ms-11', seed): V.mc(savol, to‘g‘ri, [3 xato], izoh), V.map(...), V.venn(...),
V.af(A–F ro‘yxati, [(savol, indeks, izoh)×3]), V.wq(matn, (a, [javoblar]), (b, [javoblar])), V.save(sarlavha).
Format ms_variant6.py dagidek: 35 test + 10 yozma (a, b) savol.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import Topic

T, W = 'Test savollari', 'Yozma savollar'


class MS:
    def __init__(self, id, seed):
        self.id, self.R, self.Q = id, random.Random(seed), []
        self.tm = Topic(id.replace('-', ''), seed)

    def mc(self, q, ok, w, e):
        opts = [ok, *w]
        assert len(opts) == 4 and len(set(opts)) == 4, q
        self.R.shuffle(opts)
        self.Q.append({'q': q, 'a': opts, 'c': opts.index(ok), 'e': e, 'cat': T})

    def map(self, places, q, e, ask):
        self.tm.MAPN('uzb', places, q, e, ask_idx=ask)
        m = self.tm.Q[-1]
        m['a'] = sorted(m['a']); m['c'] = m['a'].index(str(ask + 1)); m['cat'] = T; m.pop('t', None)
        self.Q.append(m)

    def venn(self, l1, l2, items, e):
        self.tm.VENN(l1, l2, items, e)
        v = self.tm.Q[-1]
        ok = v['a'][0]; self.R.shuffle(v['a']); v['c'] = v['a'].index(ok); v['cat'] = T; v.pop('t', None)
        v['q'] = v['q'].replace('Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.',
                                'Quyida berilgan ma’lumotlarni tahlil qilib Eyler–Venn diagrammasiga mos keladigan javobni aniqlang.')
        self.Q.append(v)

    def af(self, items, qs):
        assert len(items) == 6 and len(qs) == 3
        h = "33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) javob variantlaridan tanlang.\n"
        for q, c, e in qs:
            self.Q.append({'q': h + q, 'a': items, 'c': c, 'e': e, 'cat': T})

    def wq(self, q, a, b):
        self.Q.append({'q': q, 'cat': W, 'w': [{'l': 'a', 'q': a[0], 'ok': a[1]}, {'l': 'b', 'q': b[0], 'ok': b[1]}]})

    def save(self, title):
        Qs = self.Q
        assert len(Qs) == 45 and sum(1 for q in Qs if 'w' in q) == 10, len(Qs)
        assert all('w' in q for q in Qs[35:])
        f = os.path.join(os.path.dirname(HERE), 'questions.json')
        d = json.load(open(f, encoding='utf-8'))
        tops = d['sections']['milliy']['topics']
        t = {'id': self.id, 'title': title, 'exam': 1, 'ms': 1, 'min': 90, 'questions': Qs}
        i = next((k for k, x in enumerate(tops) if x['id'] == self.id), None)
        if i is None:
            tops.append(t)
        else:
            tops[i] = t
        open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
        print(self.id, 'ok', len(Qs), 'kalit:', ''.join('ABCDEF'[q['c']] for q in Qs[:35]))
