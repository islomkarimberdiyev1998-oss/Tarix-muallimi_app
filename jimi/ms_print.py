#!/usr/bin/env python3
"""Ilovadagi milliy sertifikat variantini (ms-N: 35 test + 10 yozma) asl tartibda javobsiz PDF qiladi.

python3 jimi/ms_print.py [ms-7] → mita_out/msprint/<id>-milliy-sertifikat.pdf (+ -kalit.txt)
"""
import html, json, os, random, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape


def main(vid):
    tops = json.load(open(os.path.join(ROOT, 'questions.json'), encoding='utf-8'))['sections']['milliy']['topics']
    qs = next(t for t in tops if t['id'] == vid)['questions']
    assert len(qs) == 45 and all('w' in q for q in qs[35:])
    pos = [i % 4 for i in range(32)]
    random.Random(f'msprint-{vid}').shuffle(pos)
    body, key, wkey = [], [], []
    for n, q in enumerate(qs, 1):
        if n == 33:
            opts = ''.join(f'<div class="op"><b>{L})</b> {e(x)}</div>' for L, x in zip('ABCDEF', q['a']))
            items = ''.join(f'<p><b>{m}.</b> {e(x["q"].split(chr(10), 1)[1])}</p>' for m, x in enumerate(qs[32:35], 33))
            body.append(f'<div class="q"><b>33–35-test topshiriqlariga mos keluvchi javoblarni (A–F) tanlang.</b><div class="af">{opts}</div>{items}</div>')
        if 33 <= n <= 35:
            assert q['a'] == qs[32]['a']
            key.append(f'{n}-{"ABCDEF"[q["c"]]}')
            continue
        if n == 36:
            body.append('<div class="sec">36–45: yozma javobli topshiriqlar (a, b)</div>')
        lines = q['q'].split('\n')
        h = f'<b>{n}.</b> <b>{e(lines[0])}</b>' if n <= 32 else f'<b>{n}.</b> {e(lines[0])}'
        rows = []
        for x in lines[1:] + ['']:
            if x.startswith('Jadval (') and x.endswith('):'):
                rows.append([c.strip() for c in x[8:-2].split('|')])
            elif x.count(' | ') == 2:
                rows.append([c.strip() for c in x.split(' | ')])
            else:
                if rows:
                    h += '<table>' + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
                    rows = []
                h += f'<div>{e(x)}</div>'
        if q.get('img'):
            h += f'<img src="file://{os.path.join(ROOT, q["img"])}">'
        if n <= 32:
            a = list(q['a'])
            cor = a[q['c']]
            if not all(str(x).isdigit() for x in a):  # to‘g‘ri javob o‘rni A–D bo‘yicha teng
                a = [x for x in a if x != cor]
                random.Random(f'msprint-{vid}-{n}').shuffle(a)
                a.insert(pos[n - 1], cor)
            key.append(f'{n}-{"ABCD"[a.index(cor)]}')
            h += ''.join(f'<div class="op"><b>{L})</b> {e(str(x))}</div>' for L, x in zip('ABCD', a))
        else:
            h += ''.join(f'<p><b>{p["l"]})</b> {e(p["q"])}<span class="ln"></span></p>' for p in q['w'])
            wkey.append(f'{n}. ' + ' · '.join(f'{p["l"]}) {p["ok"][0]}' for p in q['w']))
        body.append(f'<div class="q">{h}</div>')
    logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
    doc = f'''<!doctype html><meta charset="utf-8"><style>
body{{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.2pt;line-height:1.4}}
.h{{display:flex;align-items:center;gap:5mm;padding:5mm 6mm;border-radius:4mm;background:linear-gradient(120deg,#0f1d44,#1d3a7a);color:#fff}}
.h svg{{width:19mm;height:19mm}}.h h1{{margin:0;font-size:18pt;color:#ffc93c}}
.nm{{display:flex;gap:6mm;margin:4mm 0}}.nm span{{flex:1;border-bottom:.3mm solid #9aa6c2;padding-bottom:1mm}}
.c{{column-count:2;column-gap:8mm;column-rule:.3mm solid #dbe2f0}}
.q{{break-inside:avoid;margin:0 0 4mm}}.q p{{margin:1.5mm 0}}
table{{border-collapse:collapse;width:100%;margin:1.5mm 0;font-size:8.8pt}}td{{border:.3mm solid #9aa6c2;padding:1mm 1.5mm}}tr:first-child td{{font-weight:800;background:#eef2fb}}
.op{{margin:.6mm 0 0 2mm}}.op b{{color:#b77f00}}
img{{display:block;max-width:100%;max-height:62mm;margin:1.5mm auto}}
.af{{margin:1.5mm 0;padding:2mm 3mm;background:#fff4d6;border-radius:2mm}}
.ln{{display:block;height:7mm;border-bottom:.3mm dashed #9aa6c2}}
.sec{{margin:2mm 0 3mm;padding:2mm 3mm;border-radius:2mm;background:#0f1d44;color:#ffc93c;font-weight:800;break-after:avoid}}
</style><div class="h">{logo}<div><h1>MILLIY SERTIFIKAT · TARIX</h1><div>6–11-sinflar · 45 ta topshiriq (35 test, 10 yozma) · @tarix_muallimi</div></div></div>
<div class="nm"><span>F.I.Sh.:</span><span>Sana:</span><span>Natija:</span></div><div class="c">{''.join(body)}</div>'''
    out = os.path.join(ROOT, 'mita_out', 'msprint')
    os.makedirs(out, exist_ok=True)
    base = os.path.join(out, f'{vid}-milliy-sertifikat')
    open(base + '.html', 'w', encoding='utf-8').write(doc)
    foot = '<div style="width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3">Milliy sertifikat · Tarix · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>'
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          f"await p.goto('file://{base}.html');await p.waitForTimeout(300);await p.pdf({{path:{json.dumps(base + '.pdf')},format:'A4',printBackground:true,"
          f"displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:{json.dumps(foot)},margin:{{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}}}});await b.close()}})()")
    subprocess.run(['node', '-e', js], check=True)
    os.remove(base + '.html')
    open(base + '-kalit.txt', 'w', encoding='utf-8').write('\n'.join(key + wkey) + '\n')
    print(base + '.pdf')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'ms-7')
