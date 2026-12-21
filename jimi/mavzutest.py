#!/usr/bin/env python3
"""Tanlangan mavzular bo‘yicha PDF test – javob har savolning ostida (izoh bilan).

Ishlatish: python3 jimi/mavzutest.py 5 25 26 27   → mita_out/mavzutest/5-sinf-25-26-27-mavzu.pdf (javobli),
   …-mavzu-oquvchi.pdf (javobsiz, kalit oxirgi sahifada) va …-kalit.txt
Birinchi argument – sinf (yangi darslik, questions.json: 5, 6), qolganlari – mavzu raqamlari.
Mavzu nomidagi raqamlar oralig‘i (masalan «26–27-mavzu») so‘ralgan raqamlardan biri bilan kesishsa, olinadi.
To‘g‘ri javob o‘rni A–D bo‘yicha teng taqsimlanadi (barqaror seed). Uslub – «Bob testi».
"""
import html, json, os, random, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
Q1 = json.load(open(os.path.join(ROOT, 'questions.json')))['sections']
NAMES = {'5': '5-sinf · Tarixdan hikoyalar (2026)', '6': '6-sinf · Qadimgi dunyo tarixi (2022)'}


def nums(title):
    m = re.match(r'^(\d+)(?:[–-](\d+))?-', title)
    if not m:
        return set()
    a = int(m.group(1)); b = int(m.group(2) or a)
    return set(range(a, b + 1))


def main(g, want):
    topics = [t for t in Q1['yangi']['grades'][g]['topics'] if nums(t['title']) & want]
    qs = [q for t in topics for q in t['questions'] if len(q.get('a', [])) == 4 and 'w' not in q]
    rnd = random.Random(f'mavzu-{g}-{sorted(want)}')
    pos = [i % 4 for i in range(len(qs))]
    rnd.shuffle(pos)
    items, plain, key = [], [], []
    for i, (q, p) in enumerate(zip(qs, pos), 1):
        cor = q['a'][q['c']]
        oth = [x for j, x in enumerate(q['a']) if j != q['c']]
        rnd.shuffle(oth)
        opts = oth[:p] + [cor] + oth[p:]
        L = 'ABCD'[p]
        ops = ''.join(f'<div class="op{" ok" if o == cor else ""}"><b>{x})</b> {e(str(o))}</div>' for x, o in zip('ABCD', opts))
        ex = f'<div class="ex">💡 {e(q["e"])}</div>' if q.get('e') else ''
        items.append(f'<section class="q"><div class="qh"><span class="no">{i}</span></div><div class="qt">{e(q["q"])}</div>'
                     f'<div class="ops">{ops}</div><div class="an">✅ Javob: <b>{L}) {e(str(cor))}</b></div>{ex}</section>')
        plain.append(f'<section class="q"><div class="qh"><span class="no">{i}</span></div><div class="qt">{e(q["q"])}</div>'
                     f'<div class="ops">{ops}</div></section>')
        key.append(L)
    mav = ' · '.join(e(t['title']) for t in topics)
    title = NAMES.get(g, f'{g}-sinf')
    logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
    WT = __import__('urllib.parse').parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="227"><g transform="rotate(-28 180 113)" font-family="Inter,sans-serif" font-weight="900" fill="#0f1d44" fill-opacity="0.07"><text x="10" y="95" font-size="30">@tarix_muallimi</text><text x="120" y="190" font-size="22">Tarix muallimi</text></g></svg>')
    nr = '-'.join(str(x) for x in sorted(want))
    w = sorted(want)
    lab = f'{w[0]}–{w[-1]}' if w == list(range(w[0], w[-1] + 1)) and len(w) > 2 else nr
    nr = lab.replace('–', '-')
    def page(body, sub, top, tail):
        return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.4pt;line-height:1.4}}
.wt{{position:fixed;left:0;right:0;top:0;height:265mm;z-index:-2;background-image:url("data:image/svg+xml;utf8,{WT}");background-size:95mm 60mm}}
.hdr{{display:flex;align-items:center;gap:5mm;padding:5mm 6mm;border-radius:4mm;background:linear-gradient(120deg,#0f1d44,#1d3a7a);color:#fff;margin-bottom:4mm}}
.hdr svg{{width:20mm;height:20mm;flex:none}}
.hdr h1{{margin:0;font:900 20pt Inter,sans-serif;letter-spacing:1pt;color:#ffc93c}}
.hdr .s{{font-size:10.5pt;opacity:.92}}.hdr .r{{margin-left:auto;text-align:right;font-weight:800}}
.hdr .r .n{{white-space:nowrap;font-size:20pt;color:#ffc93c;line-height:1}}
.ins{{margin:0 0 4mm;padding:2.5mm 4mm;border-left:1.2mm solid #2fd1b0;background:rgba(47,209,176,.12);border-radius:1.5mm;font-size:9.4pt}}
.cols{{column-count:2;column-gap:7mm}}
.q{{break-inside:avoid;margin:0 0 4mm;padding:3mm 3.5mm;border:.35mm solid #dbe2f0;border-radius:3mm;background:rgba(255,255,255,.8)}}
.qh{{float:left;margin:0 2mm .5mm 0}}
.no{{width:7mm;height:7mm;border-radius:50%;background:#0f1d44;color:#ffc93c;font:900 9pt Inter;display:flex;align-items:center;justify-content:center}}
.qt{{font-weight:700;margin-bottom:1mm}}
.ops{{margin-top:1.5mm;clear:left}}.op{{margin:.7mm 0;font-size:9.8pt}}.op b{{color:#e09a00;margin-right:1mm}}
.an{{margin-top:1.8mm;padding:1.4mm 2.5mm;border-radius:2mm;background:rgba(47,209,176,.16);color:#0b5e4c;font-size:9.6pt}}
.ex{{margin-top:1mm;font-size:8.8pt;color:#55627f}}
.nm{{margin:0 0 4mm;font-size:10pt;display:flex;gap:6mm}}.nm span{{flex:1;border-bottom:.3mm solid #9aa6c2;padding-bottom:1mm}}
.key{{break-before:page}}.key h2{{font:900 18pt Inter;color:#0f1d44;margin:0 0 4mm}}
.kg{{display:grid;grid-template-columns:repeat(10,1fr);gap:2mm}}
.k{{border:.35mm solid #dbe2f0;border-radius:2mm;text-align:center;padding:1.5mm 0;background:#fff}}.k span{{display:block;font-size:8pt;color:#6b7a99}}.k b{{font-size:13pt;color:#0f1d44}}
.res{{margin-top:6mm;padding:4mm;border-radius:3mm;background:rgba(255,201,60,.15);font-size:10pt}}
</style></head><body><div class="wt"></div>
<div class="hdr">{logo}<div><h1>MAVZU TESTI</h1><div class="s">{e(title)} · yangi darslik · {len(qs)} ta test{sub}</div></div>
<div class="r"><div class="n">{lab}</div><div>{'paragraflar' if g == '6' else 'mavzular'}</div></div></div>
{top}<div class="ins"><b>Mavzular:</b> {mav}</div>
<div class="cols">{''.join(body)}</div>{tail}</body></html>'''
    n = len(qs)
    kt = ''.join(f'<div class="k"><span>{i}</span><b>{k}</b></div>' for i, k in enumerate(key, 1))
    a5, a4, a3 = round(n * .9), round(n * .7), round(n * .5)
    tail = (f'<div class="key"><h2>Javoblar kaliti · {lab}-mavzular</h2><div class="kg">{kt}</div>'
            f'<div class="res"><b>Natijangizni baholang:</b> {a5}–{n} – a’lo · {a4}–{a5 - 1} – yaxshi · {a3}–{a4 - 1} – o‘rtacha · '
            f'{a3} dan kam – mavzularni takrorlang.<br>@tarix_muallimi</div></div>')
    top = f'<div class="nm"><span>F.I.Sh.:</span><span>Sinf:</span><span>Natija: ____ / {n}</span></div>'
    docs = [('', page(items, ' · javoblari bilan', '', '')), ('-oquvchi', page(plain, '', top, tail))]
    out = os.path.join(ROOT, 'mita_out', 'mavzutest')
    os.makedirs(out, exist_ok=True)
    foot = f'{title} · {lab}-mavzular'
    for suf, doc in docs:
        render(os.path.join(out, f'{g}-sinf-{nr}-mavzu{suf}'), doc, foot)
    open(os.path.join(out, f'{g}-sinf-{nr}-mavzu-kalit.txt'), 'w', encoding='utf-8').write(
        f'{title} · {lab}-mavzular\n' + '\n'.join(f'{i}-{k}' for i, k in enumerate(key, 1)) + '\n')
    print(n, 'ta test')


def render(base, doc, foot):
    open(base + '.html', 'w', encoding='utf-8').write(doc)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://" + base + \
         ".html');await p.waitForTimeout(250);await p.pdf({path:'" + base + ".pdf',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style=\"width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3\">" + \
         foot + " · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>',margin:{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}});await b.close()})()"
    subprocess.run(['node', '-e', js], check=True)
    os.remove(base + '.html')
    print(base + '.pdf')


if __name__ == '__main__':
    main(sys.argv[1], {int(x) for x in sys.argv[2:]})
