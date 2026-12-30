#!/usr/bin/env python3
"""Javobsiz PDF to‘plamlar: python3 jimi/toplam.py → mita_out/toplam/

6-sinf §1–21: 100 yopiq (A–D) va 100 ochiq (yozma) savol; 8-sinf jahon + O‘zbekiston aralash: 20 talik 2 variant
(milliy sertifikat uslubida, A–D, moslashtirish/xronologiya ham). Kalitlar alohida -kalit.txt.
"""
import html, json, os, random, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from mstest import T6, T8, ok, simple  # noqa: E402

OUT = os.path.join(ROOT, 'mita_out', 'toplam')
BAD = re.compile(r'qiziq fakt|ushbu rasm|yuqorida|246-yil|Falastin, Finikiya va Suriyani', re.I)  # oxirgi ikkisi – bankdagi shubhali savollar
NEEDS_OPT = re.compile(r'qaysi biri|qaysilar|quyidagi|qaysi qator|qaysi javob|to‘g‘ri|noto‘g‘ri|emas|tanlang|belgilang|mos ', re.I)


def take(topics, n, pred, seen, seed):
    """Mavzulardan navbatma-navbat n ta savol; natija mavzular tartibida."""
    R = random.Random(seed); pools = []
    for t in topics:
        p = [q for q in t['questions'] if ok(q) and not q.get('img') and not BAD.search(q['q']) and pred(q)]
        R.shuffle(p); pools.append(p)
    order = list(range(len(pools))); R.shuffle(order); got = []
    while len(got) < n:
        before = len(got)
        for j in order:
            q = next((q for q in pools[j] if q['q'] not in seen), None)
            if q and len(got) < n:
                seen.add(q['q']); got.append((j, q))
        assert len(got) > before, ('savol yetmadi', n, len(got))
    return [q for _, q in sorted(got, key=lambda x: x[0])]


def closed(grade, q):
    c = str(q['a'][q['c']])
    return ['oddiy', grade, q['q'], [c] + [str(x) for i, x in enumerate(q['a']) if i != q['c']]]


def zanjir(seed, qs, name, title, sub):
    auto = {'sana': '2026-12-25', 'qs': qs, 'soni': len(qs), 'nom': title, 'fayl': name, 'javobsiz': True, 'sub': sub}
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'z.json'); json.dump(auto, open(p, 'w'), ensure_ascii=False)
        subprocess.run([sys.executable, os.path.join(HERE, 'zanjir', 'zanjir.py'), str(seed)], check=True,
                       env=dict(os.environ, ZANJIR_JSON=p), stdout=subprocess.DEVNULL)
    base = os.path.join(ROOT, 'mita_out', 'zanjir', name)
    for ext in ('.pdf', '-kalit.txt'):
        shutil.move(base + ext, os.path.join(OUT, name + ext))



def opened(qs, name, sub):
    e = html.escape
    logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
    items = ''.join(f'<div class="q"><b>{i}.</b> {e(q["q"])}<div class="ln"></div></div>' for i, q in enumerate(qs, 1))
    doc = f'''<!doctype html><meta charset="utf-8"><style>
body{{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.4pt;line-height:1.4}}
.h{{display:flex;align-items:center;gap:5mm;padding:5mm 6mm;border-radius:4mm;background:linear-gradient(120deg,#0f1d44,#1d3a7a);color:#fff}}
.h svg{{width:18mm;height:18mm}}.h h1{{margin:0;font-size:19pt;color:#ffc93c}}.h .r{{margin-left:auto;font:900 22pt Inter;color:#ffc93c;text-align:right}}.h .r small{{display:block;font-size:9pt;color:#fff}}
.nm{{display:flex;gap:6mm;margin:4mm 0}}.nm span{{flex:1;border-bottom:.3mm solid #9aa6c2;padding-bottom:1mm}}
.ins{{padding:2.5mm 4mm;border-left:1.2mm solid #2fd1b0;background:#e8faf5;margin-bottom:4mm;font-size:9.6pt}}
.c{{column-count:2;column-gap:8mm}}.q{{break-inside:avoid;margin:0 0 3mm}}.q b{{color:#1d3a7a}}.ln{{height:7.5mm;border-bottom:.3mm dashed #9aa6c2}}
</style><div class="h">{logo}<div><h1>OCHIQ TEST</h1><div>{e(sub)}</div></div><div class="r">{len(qs)}<small>savol</small></div></div>
<div class="nm"><span>F.I.Sh.:</span><span>Sinf:</span><span>Natija: ____ / {len(qs)}</span></div>
<div class="ins">Har bir savolga qisqa va aniq javob yozing.</div><div class="c">{items}</div>'''
    hp, pdf = os.path.join(OUT, name + '.html'), os.path.join(OUT, name + '.pdf')
    open(hp, 'w', encoding='utf-8').write(doc)
    foot = '<div style="width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3">Ochiq test · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>'
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          f"await p.goto('file://{hp}');await p.pdf({{path:{json.dumps(pdf)},format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',"
          f"footerTemplate:{json.dumps(foot)},margin:{{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}}}});await b.close()}})()")
    subprocess.run(['node', '-e', js], check=True); os.remove(hp)
    open(os.path.join(OUT, name + '-kalit.txt'), 'w', encoding='utf-8').write(
        sub + '\n' + '\n'.join(f'{i}. {q["a"][q["c"]]}' for i, q in enumerate(qs, 1)) + '\n')


def main():
    os.makedirs(OUT, exist_ok=True)
    six = T6[1:21]; seen = set()
    sub6 = '6-sinf · Qadimgi dunyo tarixi (2022) · 1–21-§'
    qs = take(six, 100, lambda q: q['q'].count('\n') <= 6 and len({str(x) for x in q['a']}) == 4, seen, 'y100')
    zanjir(61, [closed(6, q) for q in qs], '6-sinf-yopiq-test-100', 'YOPIQ TEST', sub6)
    # ochiq savollar yopiqlaridan boshqa
    qs = take(six, 100, lambda q: simple(q) and not NEEDS_OPT.search(q['q']), seen, 'o100')
    opened(qs, '6-sinf-ochiq-test-100', sub6)

    j, u = T8['jahon']['topics'], T8['uz']['topics']; seen = set()
    plain = lambda q: '\n' not in q['q'] and len({str(x) for x in q['a']}) == 4
    multi = lambda q: 0 < q['q'].count('\n') <= 8 and len({str(x) for x in q['a']}) == 4
    for v in (1, 2):
        qs = []
        for topics, tag in ((u, 'u'), (j, 'j')):
            part = take(topics, 7, plain, seen, f'8{tag}{v}p') + take(topics, 3, multi, seen, f'8{tag}{v}m')
            qs += [closed(8, q) for q in part]
        zanjir(80 + v, qs, f'8-sinf-aralash-MS-{v}-variant', 'MILLIY SERTIFIKAT',
               f'8-sinf · O‘zbekiston (1–10) va jahon tarixi (11–20) · {v}-variant')


if __name__ == '__main__':
    main()
