"""«Anagramma» (Qiziqarli tarix): yangi darsliklar 5–11-sinf, har mavzuga 5 ta anagramma → anagram.json.
So‘zlar mavzu savollaridan olinadi (to‘g‘ri javob – so‘z, savol – shart); yetmaganlari anagram_qo.py dagi QO dan.
Harflar aralashtiriladi: «Ona» → A N O. o‘, g‘ – bitta harf (tutuq belgisi ’ olinmaydi).
Ishga tushirish: python3 jimi/anagram.py"""
import json, os, re, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from anagram_qo import QO
N = 5
AP = "ʻʼ‘’'`"

def norm(s):
    for c in "ʻʼ’'`": s = s.replace(c, '‘')
    return s

def tok(w):
    s, out, i = norm(w).lower(), [], 0
    while i < len(s):
        c = s[i]
        if c in 'go' and s[i+1:i+2] == '‘': out.append(c + '‘'); i += 2; continue
        if c.isalpha(): out.append(c)
        i += 1
    return out

def letters(w): return len(tok(w))

NUM = {'bir','ikki','uch','to‘rt','besh','olti','yetti','sakkiz','to‘qqiz','o‘n','yigirma','o‘ttiz','qirq','ellik','oltmish','yetmish','sakson','to‘qson','yuz','ming','qariyb','million','beshta','ikkita','uchta','to‘rtta','oltita','yettita','sakkizta','o‘nta'}
BAD = {'va', 'bilan', 'ham', 'yoki', 'esa', 'uchun', 'kabi'}

def good(w):
    ws = norm(w).split(); lw = [x.lower() for x in ws]
    if any(x in BAD or x in NUM for x in lw): return False
    if any(re.fullmatch('[IVXLC]+', x) for x in ws): return False
    if any(x.endswith(('inchi', 'nchi')) for x in lw): return False
    if any(x.endswith(('ta', 'tasi')) and x[:-2] in NUM for x in lw): return False
    last = lw[-1]
    if last.endswith('dan') or last.endswith('ning') or last.endswith('lari') and len(ws) == 1: return False
    if len(last) >= 6 and (last.endswith('ga') or last.endswith('ka') or last.endswith('qa') or re.search('[^aeiou‘]ni$', last) or last.endswith('ini')): return False
    if len(last) >= 6 and re.search('[^aeiounr‘]da$', last): return False
    if len(ws) > 1 and not any(x[0].isupper() for x in ws): return False
    return True

def auto(t):
    out, seen = [], set()
    def add(w, q):
        k = ''.join(tok(w))
        if k in seen or not good(w): return
        seen.add(k); out.append((w, q))
    for q in t['questions']:
        a = q['a'][q.get('c', 0)].strip().rstrip('.').replace('«', '').replace('»', '')
        qq = q['q']; ql = qq.lower()
        if 'emas' in ql or 'noto‘g‘ri' in ql: continue
        ws = a.split()
        ok = not any(ch.isdigit() for ch in a) and re.fullmatch(f"[A-Za-z{AP} ]+", a) and 1 <= len(ws) <= 3
        if ok:
            if re.search(r'\b(qayerda|qaysi (shahar|joy|hudud|mamlakat|oy|davlat|yer)[a-z‘]*da)\b', ql) and ws[-1].endswith('da') and not ws[-1].endswith('ada'):
                ws[-1] = ws[-1][:-2]
            w = ' '.join(ws)
            if 4 <= letters(w) <= 14 and all(letters(x) >= 2 for x in ws) \
               and not any(x.lower()[:5] in ql for x in ws if len(x) >= 5) and w.lower() not in ql:
                add(w, qq); continue
        if len(ws) >= 4 and re.search(r'\bkim\b', ql) and re.fullmatch(f"[A-Z][a-z{AP}]+", ws[-1]) \
           and 4 <= letters(ws[-1]) <= 12 and not any(c.isdigit() for c in a) and ws[-1].lower()[:5] not in ql:
            add(ws[-1], qq); continue
        for m in re.finditer(r"«([^»]+)»", qq):
            x = m.group(1)
            if any(c.isdigit() for c in x) or not re.fullmatch(f"[A-Za-z{AP} ]+", x) or len(x.split()) > 2: continue
            if not 4 <= letters(x) <= 12 or len(a) > 70 or x.lower() in a.lower(): continue
            add(x, qq.replace(m.group(0), '«……»') + ' → ' + a); break
    return out

def shuffle(w, seed):
    t = tok(w); r = random.Random(seed)
    for _ in range(50):
        s = t[:]; r.shuffle(s)
        if s != t and (len(t) < 4 or s[0] != t[0]): return s
    return s

def topics():
    A = json.load(open(os.path.join(ROOT, 'questions.json'), encoding='utf-8'))['sections']['yangi']['grades']
    B = json.load(open(os.path.join(ROOT, 'questions2.json'), encoding='utf-8'))['sections']['yangi']['grades']
    for g in ['5', '6']:
        for t in A[g]['topics']: yield g, None, t
    for g in ['7', '8', '9', '10', '11']:
        for b in ['jahon', 'uz']:
            for t in B[g]['books'][b]['topics']: yield g, b, t

if __name__ == '__main__':
    out = {}; short = []; total = 0
    for g, b, t in topics():
        its = [(norm(w), q) for w, q in QO.get(t['id'], [])] + auto(t)
        seen, items = set(), []
        for w, q in its:
            k = ''.join(tok(w))
            if k in seen: continue
            seen.add(k)
            items.append({'w': w, 'l': [len(tok(x)) for x in w.split()], 's': shuffle(w, t['id'] + w), 'q': q})
            if len(items) == N: break
        if len(items) < N: short.append((t['id'], g, b, t['title'], len(items)))
        total += len(items)
        G = out.setdefault(g, {})
        dst = G.setdefault('books', {}).setdefault(b, {'topics': []})['topics'] if b else G.setdefault('topics', [])
        dst.append({'id': 'an-' + t['id'], 'title': t['title'], 'items': items})
    json.dump({'grades': out}, open(os.path.join(ROOT, 'anagram.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(total, 'ta anagramma;', 'yetmagan mavzular:', len(short))
    if '-v' in sys.argv:
        for s in short: print(s)
