import json, random, os, itertools

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TF_ = ['To‘g‘ri', 'Noto‘g‘ri']
TOPICS = []


class Topic:
    def __init__(self, tid, title):
        self.id = tid
        self.title = title
        self.qs = []
        self.venn_no = 0
        self.rnd = random.Random(tid)
        TOPICS.append(self)

    def P(self, q, a, e):
        assert len(a) >= 3 and len(set(a)) == len(a), q
        self.qs.append({'q': q, 'a': a, 'c': 0, 'e': e})

    def TF(self, s, ok, e):
        self.qs.append({'q': 'Mulohaza to‘g‘rimi yoki noto‘g‘rimi?\n' + s, 'a': TF_, 'c': 0 if ok else 1, 'e': e})

    def M3(self, s1, s2, s3, truth, e):
        def f(t):
            return '; '.join(f'{r}-{TF_[0] if v else TF_[1]}' for r, v in zip(['I', 'II', 'III'], t))
        truth = tuple(truth)
        others = [t for t in itertools.product([1, 0], repeat=3) if t != truth]
        self.rnd.shuffle(others)
        a = [f(truth)] + [f(t) for t in others[:3]]
        self.qs.append({'q': f'Mulohazalarni tahlil qiling.\nI. {s1}\nII. {s2}\nIII. {s3}', 'a': a, 'c': 0, 'e': e, 't': 40})

    def VN(self, ev, res, wrong, e):
        assert len(wrong) == 3
        self.qs.append({'q': 'Voqea natijasi mos keladigan variantni belgilang.\nVoqea: ' + ev, 'a': [res] + wrong, 'c': 0, 'e': e})

    def XR(self, items, e):
        n = len(items)
        order = list(range(n))
        while order == list(range(n)):
            self.rnd.shuffle(order)
        shown = [items[i] for i in order]
        correct = [order.index(i) + 1 for i in range(n)]
        out = {tuple(correct)}
        while len(out) < 4:
            p = list(range(1, n + 1)); self.rnd.shuffle(p); out.add(tuple(p))
        out.discard(tuple(correct))
        opts = [correct] + [list(p) for p in sorted(out)][:3]
        q = 'Voqealarni xronologik ketma-ketlikda joylashtiring.\n' + '\n'.join(f'{k+1}) {s}' for k, s in enumerate(shown))
        self.qs.append({'q': q, 'a': [', '.join(map(str, p)) for p in opts], 'c': 0, 'e': e, 't': 40})

    def MS(self, head, pairs, extra, e):
        L = [p[0] for p in pairs]
        R = [p[1] for p in pairs] + ([extra] if extra else [])
        idx = list(range(len(R))); self.rnd.shuffle(idx)
        Rs = [R[i] for i in idx]
        letters = 'abcde'
        corr = [letters[idx.index(i)] for i in range(len(L))]
        opts = {tuple(corr)}
        while len(opts) < 4:
            c = list(letters[:len(R)]); self.rnd.shuffle(c); opts.add(tuple(c[:len(L)]))
        opts.discard(tuple(corr))
        allo = [corr] + sorted(opts)[:3]
        fmt = lambda c: ', '.join(f'{i+1}-{x}' for i, x in enumerate(c))
        q = head + '\n' + '\n'.join(f'{i+1}. {s}' for i, s in enumerate(L)) + '\n\n' + '\n'.join(f'{letters[i]}) {s}' for i, s in enumerate(Rs))
        self.qs.append({'q': q, 'a': [fmt(c) for c in allo], 'c': 0, 'e': e, 't': 40})

    def VENN(self, left, right, I, II, III, e):
        self.venn_no += 1
        items = [(s, 'I') for s in I] + [(s, 'II') for s in II] + [(s, 'III') for s in III]
        self.rnd.shuffle(items)
        letters = 'abcdefg'
        grp = {'I': [], 'II': [], 'III': []}
        for i, (s, g) in enumerate(items):
            grp[g].append(letters[i])
        fmt = lambda G: '; '.join(f'{k}-{", ".join(G[k])}' for k in ['I', 'II', 'III'])
        corr = fmt(grp)
        opts = {corr}
        while len(opts) < 4:
            G = {'I': [], 'II': [], 'III': []}
            for i in range(len(items)):
                G[self.rnd.choice(['I', 'II', 'III'])].append(letters[i])
            if all(G.values()):
                opts.add(fmt(G))
        opts.discard(corr)
        a = [corr] + sorted(opts)[:3]
        q = 'Eyler–Venn diagrammasiga ko‘ra ma’lumotlar to‘g‘ri guruhlangan javobni aniqlang.\n' + '\n'.join(f'{letters[i]}) {s}' for i, (s, g) in enumerate(items))
        name = f'{self.id}-venn{self.venn_no}.svg'
        with open(os.path.join(REPO, 'img/q', name), 'w') as f:
            f.write(venn_svg(left, right))
        self.qs.append({'q': q, 'a': a, 'c': 0, 'e': e, 't': 45, 'img': 'img/q/' + name})

    def check(self):
        for q in self.qs:
            assert q['q'] and q['e'] and len(q['a']) >= 2, q
            assert len(set(q['a'])) == len(q['a']), q


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def venn_svg(l, r):
    def fs(s):
        n = len(s)
        return 24 if n <= 15 else 21 if n <= 18 else 18 if n <= 22 else 15
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250">
<rect width="540" height="250" fill="#fff"/>
<text x="160" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="{fs(l)}" fill="#111">{esc(l)}</text>
<text x="380" y="30" text-anchor="middle" font-family="Georgia,serif" font-size="{fs(r)}" fill="#111">{esc(r)}</text>
<clipPath id="c"><ellipse cx="200" cy="148" rx="150" ry="85"/></clipPath>
<ellipse cx="340" cy="148" rx="150" ry="85" fill="#d9d9d9" clip-path="url(#c)"/>
<g fill="none" stroke="#111" stroke-width="4"><ellipse cx="200" cy="148" rx="150" ry="85"/><ellipse cx="340" cy="148" rx="150" ry="85"/></g>
<g font-family="Georgia,serif" font-size="34" text-anchor="middle" fill="#111"><text x="125" y="160">I</text><text x="270" y="160">III</text><text x="415" y="160">II</text></g>
</svg>
'''


def save_metodik(grade, book):
    p = os.path.join(REPO, 'questions.json')
    raw = open(p, encoding='utf-8').read()
    d = json.loads(raw)
    tl = []
    for t in TOPICS:
        t.check()
        tl.append({'id': t.id, 'title': t.title, 'questions': t.qs})
    d['sections']['metodik']['grades'][grade]['books'][book]['topics'] = tl
    compact = '\n' not in raw[:2000]
    with open(p, 'w', encoding='utf-8') as f:
        if compact:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(d, f, ensure_ascii=False, indent=1)
    for t in TOPICS:
        print(t.id, len(t.qs))
    print('total', sum(len(t.qs) for t in TOPICS))
