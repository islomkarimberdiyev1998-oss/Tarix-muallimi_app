#!/usr/bin/env python3
"""«Savol-javob» bo‘limi: eski va yangi darsliklar mavzulari bo‘yicha oddiy savol–javoblar.

Manbalar:
  1) mavzuning test savollari (questions.json, questions2.json) – faqat oddiy, bitta qatorli savollar;
     «Voqea natijasi» turidagilar «… Natijasi qanday bo‘ldi?» ko‘rinishiga keltiriladi;
  2) atamalar lug‘ati (jimi/atama_data.json) – «X» deganda nima tushuniladi?;
  3) xronologiya (xrono.json) – «voqea – qachon?».
  2–3 mavzuga so‘z mosligi (TF-IDF) bo‘yicha biriktiriladi.
Har mavzu uchun soni test savollari soniga qarab: kichik ~20, o‘rtacha 40–45, katta 60+.
Natija: savjav.json  {"<mavzu id>": [[savol, javob, izoh], ...]}  (ilova bo‘limni ochganda yuklaydi).
"""
import json, re, math, os, collections, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

d1 = json.load(open(P('questions.json')))['sections']
d2 = json.load(open(P('questions2.json')))['sections']

# ---------- mavzular ----------
TOP = []  # (ed, g, b, topic)
for ed in ('yangi', 'eski'):
    for d in (d1, d2):
        for g, v in d.get(ed, {}).get('grades', {}).items():
            for t in v.get('topics', []):
                TOP.append((ed, g, None, t))
            for b, bk in v.get('books', {}).items():
                for t in bk['topics']:
                    TOP.append((ed, g, b, t))

BAD = re.compile(r'noto‘g‘ri|noto\'g\'ri|xato|to‘g‘ri (ko‘rsatilgan|berilgan|keltirilgan|javob)|qaysi (javob|qator|variant)|'
                 r'berilganlardan|quyida|ma’lumotlardan|quyidagilar|ortiqcha|mos ?kel|moslash|moslang|mosligi|ketma-ket|xronologik|'
                 r'tegishli emas|emas\?|keltirilmagan|rasm|xarita|jadval|matn|parcha|diagramma|Venn|'
                 r'belgilang|aniqlang|ko‘rsating|toping|tanlang|juftlik|guruhlang|I\)|1\)', re.I)
NATIJA = 'Voqea natijasi mos keladigan variantni belgilang.'
ANS_BAD = re.compile(r'^\d+(\s*[,–-]\s*\d+)+$|^[a-d]\)|\d-[a-d]|^(barchasi|hech biri|A va B|To‘g‘ri|Noto‘g‘ri)$', re.I)


def clean(s):
    return re.sub(r'\s+', ' ', s or '').strip()


def from_test(q):
    if q.get('img') or not q.get('a') or not isinstance(q.get('q'), str):
        return None
    a = clean(q['a'][q.get('c', 0)])
    e = clean(q.get('e', ''))
    t = q['q']
    if t.startswith(NATIJA):
        v = clean(t[len(NATIJA):]).replace('Voqea:', '').strip().rstrip('.')
        return [v + '. Buning natijasi qanday bo‘ldi?', a[:1].upper() + a[1:], '']
    if '\n' in t or BAD.search(t) or ANS_BAD.search(a) or len(a) > 160:
        return None
    t = clean(t)
    if not t.endswith('?'):
        return None
    if e.lower().rstrip('.') == a.lower().rstrip('.') or len(e) > 300:
        e = ''
    return [t, a[:1].upper() + a[1:], e]


# ---------- matn bo‘yicha moslash ----------
SUF = ('larining', 'laridan', 'larida', 'larini', 'lariga', 'lari', 'larning', 'lardan', 'larda', 'larni', 'larga',
       'lar', 'ning', 'dagi', 'dan', 'da', 'ni', 'ga', 'ka', 'qa', 'ning', 'si', 'i')
STOP = set('va bilan uchun bu u ular bir yil yilda yillarda asr asrda qilingan bo‘lgan bo‘ldi edi esa ham yoki '
           'qaysi qanday kim nima qachon qayerda nechta davlat davlati tomonidan keyin oldin orqali hamda '
           'mil avv milodiy yilgi kabi o‘z boshqa katta yangi ilk birinchi'.split())


def toks(s):
    out = []
    for w in re.findall(r"[a-zA-Zʻʼʻ‘’'ʼo‘g‘O‘G‘ĞğÇçŞşÖöÜü]+", s.lower()):
        w = w.replace('ʻ', '‘').replace("'", '‘').replace('’', '‘').replace('ʼ', '‘')
        if len(w) < 4 or w in STOP:
            continue
        for sf in SUF:
            if w.endswith(sf) and len(w) - len(sf) >= 4:
                w = w[:-len(sf)]
                break
        if w not in STOP:
            out.append(w[:9])
    return out


def ttext(t):
    s = [t['title']] * 3
    for q in t['questions']:
        s += [q['q'], q['a'][q.get('c', 0)], q.get('e', '')]
    return ' '.join(s)


TV = [collections.Counter(toks(ttext(t))) for _, _, _, t in TOP]
DF = collections.Counter()
for c in TV:
    DF.update(c.keys())
N = len(TV)
idf = lambda w: math.log((N + 1) / (DF.get(w, 0) + 1))
TN = [math.sqrt(sum((1 + math.log(v)) ** 2 * idf(w) ** 2 for w, v in c.items())) or 1 for c in TV]


def best(text, cand):
    ws = collections.Counter(toks(text))
    if not ws:
        return None, 0
    res = None, 0
    for i in cand:
        c = TV[i]
        s = sum(idf(w) ** 2 * (1 + math.log(c[w])) for w in ws if w in c) / TN[i]
        if s > res[1]:
            res = i, s
    return res


def cands(ed, g, subj):
    """Atama/xrono kitobi uchun nomzod mavzular: shu nashr, shu fan; yangi – shu sinf, eski – istalgan sinf."""
    out = []
    for i, (e, G, b, t) in enumerate(TOP):
        if e != ed:
            continue
        bs = b or 'main'
        if ed == 'yangi':
            if G != g:
                continue
            if g in ('5', '6') or bs == subj:
                out.append(i)
        else:
            if g == '6':
                ok = G in ('5', '6')
            else:
                ok = G not in ('5', '6') and bs == subj
            if ok:
                out.append(i)
    return out


EXTRA = collections.defaultdict(list)  # topic idx -> [(score, [q,a,e])]
SUBJ = lambda g, b: 'main' if g in ('5', '6') else (b or 'main')


def cands_x(ed, g, subj):
    """Boshqa nashr / boshqa bo‘lim savollari uchun nomzodlar: 5–6 → 5–6-sinf, 7–11 → shu fan (istalgan sinf)."""
    out = []
    for i, (e, G, b, t) in enumerate(TOP):
        if e != ed:
            continue
        if subj == 'main':
            ok = G in ('5', '6')
        elif subj is None:
            ok = True
        else:
            ok = G not in ('5', '6') and b == subj
        if ok:
            out.append(i)
    return out


_CC = {}


def cc_x(ed, g, subj):
    k = (ed, g, subj)
    if k not in _CC:
        _CC[k] = cands_x(ed, g, subj)
    return _CC[k]


def add_pool(text, item, g, subj, skip_ed=None, w=1.0, thr=0.12):
    for ed in ('yangi', 'eski'):
        if ed == skip_ed:
            continue
        i, s = best(text, cc_x(ed, g, subj))
        if i is not None and s >= thr:
            EXTRA[i].append((s * w, item))


# 1) boshqa nashrdagi shu mavzu savollari (eski ↔ yangi)
for i, (ed, g, b, t) in enumerate(TOP):
    for q in t['questions']:
        r = from_test(q)
        if r:
            add_pool(r[0] + ' ' + r[1] + ' ' + r[2], r, g, SUBJ(g, b), skip_ed=ed, w=1.2, thr=0.14)

# 2) boshqa bo‘limlar (metodik, olimpiada, milliy, qiziqarli tarix)
for sec in ('metodik', 'olimpiada', 'milliy', 'qz_shaxs', 'qz_yil', 'qz_obida', 'qz_davlat', 'qz_tshaxs',
            'qz_hayoq', 'qz_jumanji'):
    v = d1.get(sec, {})
    grp = [(None, None, v.get('topics', []))]
    for g, x in v.get('grades', {}).items():
        grp.append((g, None, x.get('topics', [])))
        for b, bk in x.get('books', {}).items():
            grp.append((g, b, bk['topics']))
    for g, b, ts in grp:
        subj = SUBJ(g, b) if g else None
        for t in ts:
            for q in t.get('questions', []):
                r = from_test(q)
                if r:
                    add_pool(r[0] + ' ' + r[1] + ' ' + r[2], r, g, subj, w=1.0, thr=0.16)


def first_sense(s):
    s = clean(s)
    m = re.split(r'\s\d\)\s', ' ' + s)
    s = m[1] if len(m) > 1 else s
    s = re.sub(r'^1\)\s*', '', s).lstrip(') ')
    s = s.split('; ')[0] if len(s) > 220 else s
    return s[:1].upper() + s[1:]


ATM = json.load(open(P('jimi', 'atama_data.json')))
for bk in ATM:
    g = bk['g']
    subj = 'main' if g == '6' else ('jahon' if 'Jahon' in bk['title'] else 'uz')
    for ed in ('yangi', 'eski'):
        cc = cands(ed, g, subj)
        for term, dfn in bk['terms']:
            term = clean(term)
            i, s = best(term + ' ' + term + ' ' + dfn, cc)
            if i is None or s < 0.08:
                continue
            EXTRA[i].append((s, [f'«{term}» deganda nima tushuniladi?', first_sense(dfn), '']))

XR = json.load(open(P('xrono.json')))
for bk in XR['books']:
    g = str(bk['g'])
    subj = 'main' if g == '6' else ('jahon' if bk['k'].endswith('j') else 'uz')
    for ed in ('yangi', 'eski'):
        cc = cands(ed, g, subj)
        for _, rows in bk['secs']:
            for sana, voq in rows:
                voq = clean(voq).rstrip('.')
                if len(voq) < 15 or len(voq) > 230:
                    continue
                i, s = best(voq, cc)
                if i is None or s < 0.1:
                    continue
                EXTRA[i].append((s * 0.9, [voq + ' – qachon?', clean(sana), '']))


MIN_SC = 1.0  # bundan past moslikdagilar mavzuga begona bo‘lishi mumkin


def target(n):
    """Test savollari soniga qarab: kichik mavzu ~20, o‘rtacha 40–45, katta 60+."""
    if n <= 10:
        return 20
    return int(min(65, max(20, round(n * 1.75))))


def key(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())[:60]


OUT = {}
stat = collections.defaultdict(list)
for i, (ed, g, b, t) in enumerate(TOP):
    n = len(t['questions'])
    if not n or t.get('hide'):
        continue
    tg = target(n)
    seen, items = set(), []
    for q in t['questions']:
        r = from_test(q)
        if r and key(r[0]) not in seen:
            seen.add(key(r[0]))
            items.append(r)
    have = ' '.join(x[0] + ' ' + x[1] for x in items).lower()
    ex = sorted(EXTRA.get(i, []), key=lambda x: -x[0])
    for sc, r in ex:
        if len(items) >= tg or sc < MIN_SC:
            break
        k = key(r[0])
        if k in seen:
            continue
        # xronologiyadagi sana shu mavzuda allaqachon so‘ralgan bo‘lsa – tashlaymiz
        if r[0].endswith('qachon?'):
            y = re.findall(r'\d{3,4}', r[1])
            ws = [w for w in toks(r[0])][:3]
            if y and y[0] in have and all(w in have for w in ws[:2]):
                continue
        seen.add(k)
        items.append(r)
    items = items[:max(tg, 0)] if len(items) > tg + 15 else items
    OUT[t['id']] = [x if x[2] else x[:2] for x in items]
    stat[(ed, g, b)].append(len(items))

tot = 0
for k, v in stat.items():
    tot += sum(v)
    print(k, len(v), 'mavzu', sum(v), 'savol, o‘rtacha', round(sum(v) / len(v), 1), 'min', min(v), 'max', max(v))
print('Jami:', tot, 'savol-javob,', len(OUT), 'mavzu')
with open(P('savjav.json'), 'w') as f:
    json.dump(OUT, f, ensure_ascii=False, separators=(',', ':'))
    f.write('\n')
