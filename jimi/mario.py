#!/usr/bin/env python3
"""«Mario» – 6-sinf mavzulashgan testlari, paragraflar guruhi bo‘yicha alohida javobsiz PDF.

python3 jimi/mario.py → mita_out/mario/Mario-NN-(a-b)-mavzu.pdf + Mario-kalit.txt
Har guruhga 40 test, mavzulardan teng; tanlov va variantlar tartibi barqaror.
"""
import json, os, random, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bobtest as B  # noqa: E402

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


def pnum(t):
    m = re.match(r'(\d+)', t['title'])
    return int(m.group(1)) if m else 0


def main():
    topics = B.BOOKS['6'][2]
    out = os.path.join(B.ROOT, 'mita_out', 'mario'); os.makedirs(out, exist_ok=True)
    jobs, keys = [], []
    for n, (a, b) in enumerate(GROUPS, 1):
        part = [t for t in topics if a <= pnum(t) <= b]
        rnd = random.Random(f'mario-{n}')
        pools = [[q for q in t['questions'] if B.ok(q) and not BAD.search(q['q'])] for t in part]
        for p in pools:
            rnd.shuffle(p)
        sel = [[] for _ in part]
        while sum(map(len, sel)) < NQ and any(pools):
            for p, s in zip(pools, sel):
                if p and sum(map(len, sel)) < NQ:
                    s.append(p.pop())
        assert sum(map(len, sel)) == NQ, (a, b)
        body, key, i = '', [], 0
        for t, qs in zip(part, sel):
            body += f'<h3>{e(t["title"])}</h3>'
            for q in qs:
                i += 1
                opts = list(q['a'])
                if len(opts) > 2:
                    rnd.shuffle(opts)
                key.append(f'{i}-{"ABCD"[opts.index(q["a"][q["c"]])]}')
                lines = q['q'].split('\n')
                body += f'<div class="q"><div class="qt">{i}. {e(lines[0])}</div>' + ''.join(f'<div class="ql">{e(x)}</div>' for x in lines[1:])
                if q.get('img'):
                    body += f'<img class="qi" src="file://{os.path.join(B.ROOT, q["img"])}">'
                body += ''.join(f'<div class="op"><b>{L})</b>{e(str(o))}</div>' for L, o in zip('ABCD', opts)) + '</div>'
        doc = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
               f'<div class="hdr"><div><h1>MARIO</h1><div>6-sinf · Qadimgi dunyo tarixi · {NQ} ta test</div></div>'
               f'<div class="r">{a}–{b}-mavzu<div>@tarix_muallimi</div></div></div>'
               f'<div class="nm"><span>F.I.Sh.:</span><span>Sinf:</span><span>Natija: ____ / {NQ}</span></div><div class="cols">{body}</div></body></html>')
        base = os.path.join(out, f'Mario-{n:02d}-({a}-{b})-mavzu')
        open(base + '.html', 'w', encoding='utf-8').write(doc)
        jobs.append(base)
        keys.append(f'Mario · {a}–{b}-mavzu\n' + '  '.join(key) + '\n')
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const h of " + json.dumps(jobs) +
          "){await p.goto('file://'+h+'.html');await p.waitForTimeout(250);await p.pdf({path:h+'.pdf',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',"
          "footerTemplate:'<div style=\"width:100%;text-align:center;font:8px sans-serif;color:#8a96b3\">Mario · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>',margin:{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}})}await b.close()})()")
    subprocess.run(['node', '-e', js], check=True)
    for x in jobs:
        os.remove(x + '.html')
    open(os.path.join(out, 'Mario-kalit.txt'), 'w', encoding='utf-8').write('\n'.join(keys))
    print(len(jobs), 'ta PDF')


if __name__ == '__main__':
    main()
