"""«Atamalar» (Qiziqarli tarix → sections.qz_atama): tarix atamalari lug‘ati (6–11-sinf, 4 qism) asosida test.
Manba: jimi/atama_data.json (docx lug‘atlardan: sinf, kitob, [atama, izoh]).
Savol – izoh (atamaning o‘zi «……» bilan yashiriladi), javob – atama; 3 ta noto‘g‘ri variant shu kitob atamalaridan.
Har kitob 25 talik testlarga bo‘linadi; bo‘lim to‘liq qayta yoziladi (eski kartalar va to‘plamlar o‘chadi).
Ishga tushirish: python3 jimi/atama.py"""
import json, os, re, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PER = 25
CODE = {'Qadimgi dunyo tarixi': 'q', 'Jahon tarixi': 'j', 'O‘zbekiston tarixi': 'u'}

def first_meaning(d):
    m = re.match(r'^1\)\s*(.*?)\s+2\)', d)
    return m.group(1).rstrip(' ;,') if m else d

def mask(term, d):
    words = [w for w in re.findall(r"[A-Za-zА-Яа-яʻʼ‘’'‘]+", term) if len(w) >= 4]
    for w in words:
        stem = w[:max(4, min(len(w) - 2, 5))]
        d = re.sub(r"(?i)(?<![A-Za-z‘])" + re.escape(stem) + r"[A-Za-z‘’ʻʼ']*", '……', d)
    return d

def key(t): return re.sub(r'[^a-z]', '', t.lower())[:5]

def build():
    books = json.load(open(os.path.join(HERE, 'atama_data.json'), encoding='utf-8'))
    topics = []
    for b in books:
        terms = b['terms']; code = CODE[b['title']]; grp = f"{b['g']}-sinf · {b['title']}"
        R = random.Random(f"atama-{b['g']}{code}")
        qs = []
        for i, (t, d) in enumerate(terms):
            q = mask(t, first_meaning(d))
            pool = [j for j in range(len(terms)) if j != i and key(terms[j][0]) != key(t)
                    and terms[j][1] != d and terms[j][0].lower() not in d.lower()]
            w = R.sample(pool, 3)
            qs.append({'q': q, 'a': [t] + [terms[j][0] for j in w], 'c': 0, 'e': f'{t} – {d}'})
        n = -(-len(qs) // PER); per = -(-len(qs) // n)
        for k in range(n):
            ch = qs[k*per:(k+1)*per]
            topics.append({'id': f"atm{b['g']}{code}{k+1}", 'grp': grp,
                           'title': f"{k+1}-test · {ch[0]['a'][0]} – {ch[-1]['a'][0]}", 'questions': ch})
    return topics

if __name__ == '__main__':
    fn = os.path.join(ROOT, 'questions.json')
    D = json.load(open(fn, encoding='utf-8'))
    T = build()
    D['sections']['qz_atama'] = {'topics': T}
    open(fn, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')) + '\n')
    print(len(T), 'ta test,', sum(len(t['questions']) for t in T), 'ta savol')
