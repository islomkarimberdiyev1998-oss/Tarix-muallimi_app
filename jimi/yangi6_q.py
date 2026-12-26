"""yangi6 uchun umumiy savol yig‘uvchi: q(mavzu, savol, to‘g‘ri, xato1, xato2, xato3, izoh)."""
T = {}


def q(k, s, ok, w1, w2, w3, e):
    a = [ok, w1, w2, w3]
    assert len(set(a)) == 4, s
    assert all(isinstance(x, str) and x for x in a), s
    L = T.setdefault(k, [])
    assert all(x['q'] != s for x in L), ('takror', s)
    L.append({'q': s, 'a': a, 'c': 0, 'e': e})
