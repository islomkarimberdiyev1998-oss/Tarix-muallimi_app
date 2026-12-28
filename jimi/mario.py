#!/usr/bin/env python3
"""«Mario» – mavzulashgan testlar (5–11-sinf), paragraflar guruhi bo‘yicha alohida javobsiz PDF.

python3 jimi/mario.py [5 6 7j 7u 8j 8u 9j 9u 10j 10u 11j 11u] → mita_out/mario/[kitob/]Mario-NN-(a-b)-mavzu.pdf + Mario-kalit.txt
Har guruhga 40 test, mavzulardan teng; tanlov va variantlar tartibi barqaror.
"""
import json, os, random, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bobtest as B  # noqa: E402
from msguruh import split  # noqa: E402

GROUPS = [(1, 5), (6, 10), (11, 16), (17, 21), (22, 28), (29, 34), (35, 39), (40, 45), (46, 50)]
NQ = 40
BAD = re.compile(r'qiziq fakt|ushbu rasm|246-yil|Finikiya va Suriyani', re.I)
e = B.e

CSS = '''*{box-sizing:border-box}body{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.2pt;line-height:1.38}
.hdr{display:flex;align-items:center;gap:5mm;padding:5mm 6mm;border-radius:4mm;background:linear-gradient(120deg,#8f1d12,#d9452b);color:#fff;margin-bottom:4mm}
.hdr h1{margin:0;font:900 26pt Inter,sans-serif;letter-spacing:3pt;color:#ffd84a}.hdr .r{margin-left:auto;text-align:right;font:900 17pt Inter}.hdr .r div{font-size:10pt;font-weight:600}
.nm{margin:0 0 4mm;display:flex;gap:6mm}.nm span{flex:1;border-bottom:.3mm solid #9aa6c2;padding-bottom:1mm}
.cols{column-count:2;column-gap:7mm}
h3{margin:0 0 2.5mm;padding:1.8mm 3mm;border-radius:2mm;background:#1d3a7a;color:#fff;font-size:9.8pt;break-after:avoid}
.q{break-inside:avoid;margin:0 0 3.5mm}.qt{font-weight:700}.ql{font-size:9.6pt}
.qi{display:block;max-width:100%;max-height:55mm;margin:1.5mm auto}.op{margin:.6mm 0 0 3mm;font-size:9.7pt}.op b{color:#c2321a;margin-right:1mm}'''

B.BOOKS['5'] = ('5-sinf · Tarixdan hikoyalar', '5-sinf', B.Q1['yangi']['grades']['5']['topics'])
# 9–11-sinf kitoblari
for g in ('9', '10', '11'):
    for k, bk, fn, nom in (('j', 'jahon', 'Jahon', 'Jahon tarixi'), ('u', 'uz', 'Uzbek', 'O‘zbekiston tarixi')):
        B.BOOKS[g + k] = (f'{g}-sinf · {nom}', f'{g}-sinf-{fn}', B.Q2['yangi']['grades'][g]['books'][bk]['topics'])


def pnum(t):
    m = re.match(r'(\d+)', t['title'])
    return int(m.group(1)) if m else 0


def groups(key):
    """[(yorliq, mavzular)] – 6-sinfda paragraflar bo‘yicha, 7–8 da ketma-ket 5–7 mavzu (savollar soni teng)."""
    topics = B.BOOKS[key][2]
    if key == '6':
        return [(f'{a}-{b}', [t for t in topics if a <= pnum(t) <= b]) for a, b in GROUPS]
    res = []
    for i, j in split(topics):
        part = topics[i:j]
        first = re.match(r'\d+', part[0]['title']).group()
        last = re.findall(r'\d+', re.match(r'[\d–-]+', part[-1]['title']).group())[-1]
        res.append((f'{first}-{last}', part))
    return res


def main(key):
    title, fn, _ = B.BOOKS[key]
    out = os.path.join(B.ROOT, 'mita_out', 'mario', '' if key == '6' else fn); os.makedirs(out, exist_ok=True)
    name = 'Mario' if key == '6' else f'Mario-{fn}'
    jobs, keys = [], []
    for n, (lab, part) in enumerate(groups(key), 1):
        a, b = lab.split('-')
        rnd = random.Random(f'mario-{n}' if key == '6' else f'mario-{key}-{n}')
        pools = [[q for q in t['questions'] if B.ok(q) and not BAD.search(q['q'])] for t in part]
        for p in pools:
            rnd.shuffle(p)
        sel = [[] for _ in part]
        while sum(map(len, sel)) < NQ and any(pools):
            for p, s in zip(pools, sel):
                if p and sum(map(len, sel)) < NQ:
                    s.append(p.pop())
        assert sum(map(len, sel)) == NQ, (a, b)
        body, ans, i = '', [], 0
        for t, qs in zip(part, sel):
            body += f'<h3>{e(t["title"])}</h3>'
            for q in qs:
                i += 1
                opts = list(q['a'])
                if len(opts) > 2:
                    rnd.shuffle(opts)
                ans.append(f'{i}-{"ABCD"[opts.index(q["a"][q["c"]])]}')
                lines = q['q'].split('\n')
                body += f'<div class="q"><div class="qt">{i}. {e(lines[0])}</div>' + ''.join(f'<div class="ql">{e(x)}</div>' for x in lines[1:])
                if q.get('img'):
                    body += f'<img class="qi" src="file://{os.path.join(B.ROOT, q["img"])}">'
                body += ''.join(f'<div class="op"><b>{L})</b>{e(str(o))}</div>' for L, o in zip('ABCD', opts)) + '</div>'
        doc = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
               f'<div class="hdr"><div><h1>MARIO</h1><div>{e(title)} · {NQ} ta test</div></div>'
               f'<div class="r">{a}–{b}-mavzu<div>@tarix_muallimi</div></div></div>'
               f'<div class="nm"><span>F.I.Sh.:</span><span>Sinf:</span><span>Natija: ____ / {NQ}</span></div><div class="cols">{body}</div></body></html>')
        base = os.path.join(out, f'{name}-{n:02d}-({a}-{b})-mavzu')
        open(base + '.html', 'w', encoding='utf-8').write(doc)
        jobs.append(base)
        keys.append(f'Mario · {title} · {a}–{b}-mavzu\n' + '  '.join(ans) + '\n')
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const h of " + json.dumps(jobs) +
          "){await p.goto('file://'+h+'.html');await p.waitForTimeout(250);await p.pdf({path:h+'.pdf',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',"
          "footerTemplate:'<div style=\"width:100%;text-align:center;font:8px sans-serif;color:#8a96b3\">Mario · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>',margin:{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}})}await b.close()})()")
    subprocess.run(['node', '-e', js], check=True)
    for x in jobs:
        os.remove(x + '.html')
    open(os.path.join(out, f'{name}-kalit.txt'), 'w', encoding='utf-8').write('\n'.join(keys))
    print(key, len(jobs), 'ta PDF', [j.split('(')[1].split(')')[0] for j in jobs])


if __name__ == '__main__':
    for k in sys.argv[1:] or ['6']:
        main(k)
