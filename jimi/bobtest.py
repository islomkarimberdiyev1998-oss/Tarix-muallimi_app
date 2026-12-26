#!/usr/bin/env python3
"""Boblar bo‘yicha PDF testlar (yangi darsliklar savollar bankidan).

Ishlatish: python3 jimi/bobtest.py 6 7j 7u 8j 8u   → mita_out/bobtest/<kitob>/<Nom>-N-test.pdf (+ kalit .txt)
Har kitob mavzulari ketma-ket 10 ta bobga (savollar soni bo‘yicha teng) bo‘linadi; har bobga 30 ta test,
mavzulardan teng tanlanadi; variantlar va tanlov barqaror (seed). Uslub – «Zanjir» PDF.
"""
import html, json, os, random, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NQ, NT = 30, 10
e = html.escape
Q1 = json.load(open(os.path.join(ROOT, 'questions.json')))['sections']
Q2 = json.load(open(os.path.join(ROOT, 'questions2.json')))['sections']
BOOKS = {
    '6': ('6-sinf · Tarix (Qadimgi dunyo)', '6-sinf-Tarix', Q1['yangi']['grades']['6']['topics']),
    '7j': ('7-sinf · Jahon tarixi', '7-sinf-Jahon', Q2['yangi']['grades']['7']['books']['jahon']['topics']),
    '7u': ('7-sinf · O‘zbekiston tarixi', '7-sinf-Uzbek', Q2['yangi']['grades']['7']['books']['uz']['topics']),
    '8j': ('8-sinf · Jahon tarixi', '8-sinf-Jahon', Q2['yangi']['grades']['8']['books']['jahon']['topics']),
    '8u': ('8-sinf · O‘zbekiston tarixi', '8-sinf-Uzbek', Q2['yangi']['grades']['8']['books']['uz']['topics']),
}


def ok(q):
    return isinstance(q.get('a'), list) and len(q['a']) >= 2 and q.get('c') is not None and 'w' not in q \
        and (not q.get('img') or os.path.exists(os.path.join(ROOT, q['img'])))


def split(ts, n):
    tot = sum(len(t['questions']) for t in ts)
    out, cur, acc = [], [], 0
    for i, t in enumerate(ts):
        cur.append(t); acc += len(t['questions'])
        left_t, left_g = len(ts) - i - 1, n - len(out) - 1
        if left_g and (acc >= tot * (len(out) + 1) / n or left_t == left_g):
            out.append(cur); cur = []
    out.append(cur)
    assert len(out) == n and all(out), [len(x) for x in out]
    return out


def short(t):
    return re.sub(r'^([\d–-]+-(?:§|mavzu|mavzular))\.\s*', r'\1 ', t['title'])


def pick(group, seed):
    pools = [[q for q in t['questions'] if ok(q)] for t in group]
    rnd = random.Random(seed)
    for p in pools:
        rnd.shuffle(p)
    res = []
    while len(res) < NQ and any(pools):
        for p in pools:
            if p and len(res) < NQ:
                res.append(p.pop())
    rnd.shuffle(res)
    return res


def render(key0, n, group):
    title, fn, _ = BOOKS[key0]
    qs = pick(group, f'bob-{key0}-{n}')
    key, items = [], []
    for i, q in enumerate(qs, 1):
        a = list(q['a']); cor = a[q['c']]
        others = [x for j, x in enumerate(a) if j != q['c']]
        rnd = random.Random(f'bobv-{key0}-{n}-{i}')
        if len(q['a']) == 2:  # to‘g‘ri / noto‘g‘ri – tartib saqlanadi
            opts = a
        else:
            opts = [cor] + rnd.sample(others, min(3, len(others)))
            rnd.shuffle(opts)
        key.append('ABCD'[opts.index(cor)])
        lines = q['q'].split('\n')
        body = f'<div class="qt">{e(lines[0])}</div>' + ''.join(f'<div class="ql">{e(x)}</div>' for x in lines[1:])
        if q.get('img'):
            body += f'<img class="qi" src="file://{os.path.join(ROOT, q["img"])}">'
        ops = ''.join(f'<div class="op"><b>{L})</b> {e(str(o))}</div>' for L, o in zip('ABCD', opts))
        items.append(f'<section class="q"><div class="qh"><span class="no">{i}</span></div>{body}<div class="ops">{ops}</div></section>')
    mav = ' · '.join(e(short(t)) for t in group)
    logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
    mark = re.sub(r'<rect width="200" height="200"[^>]*/>', '', logo).replace('viewBox="0 0 200 200"', 'viewBox="22 22 156 156"')
    WT = __import__('urllib.parse').parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="227"><g transform="rotate(-28 180 113)" font-family="Inter,sans-serif" font-weight="900" fill="#0f1d44" fill-opacity="0.07"><text x="10" y="95" font-size="30">@tarix_muallimi</text><text x="120" y="190" font-size="22">Tarix muallimi</text></g></svg>')
    kt = ''.join(f'<div class="k"><span>{i}</span><b>{k}</b></div>' for i, k in enumerate(key, 1))
    doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.4pt;line-height:1.4}}
.wm{{position:fixed;left:50%;top:50%;width:110mm;height:110mm;margin:-55mm 0 0 -55mm;opacity:.08;z-index:-1}}.wm svg{{width:100%;height:100%}}
.wt{{position:fixed;left:0;right:0;top:0;height:265mm;z-index:-2;background-image:url("data:image/svg+xml;utf8,{WT}");background-size:95mm 60mm}}
.hdr{{display:flex;align-items:center;gap:5mm;padding:5mm 6mm;border-radius:4mm;background:linear-gradient(120deg,#0f1d44,#1d3a7a);color:#fff;margin-bottom:4mm}}
.hdr svg{{width:20mm;height:20mm;flex:none}}
.hdr h1{{margin:0;font:900 22pt Inter,sans-serif;letter-spacing:1pt;color:#ffc93c}}
.hdr .s{{font-size:10.5pt;opacity:.92}}.hdr .r{{margin-left:auto;text-align:right;font-weight:800}}
.hdr .r .n{{font-size:22pt;color:#ffc93c;line-height:1}}
.ins{{margin:0 0 4mm;padding:2.5mm 4mm;border-left:1.2mm solid #2fd1b0;background:rgba(47,209,176,.12);border-radius:1.5mm;font-size:9.4pt}}
.nm{{margin:0 0 4mm;font-size:10pt;display:flex;gap:6mm}}.nm span{{flex:1;border-bottom:.3mm solid #9aa6c2;padding-bottom:1mm}}
.cols{{column-count:2;column-gap:7mm}}
.q{{break-inside:avoid;margin:0 0 4mm;padding:3mm 3.5mm;border:.35mm solid #dbe2f0;border-radius:3mm;background:rgba(255,255,255,.75)}}
.qh{{float:left;margin:0 2mm .5mm 0}}
.no{{width:7mm;height:7mm;border-radius:50%;background:#0f1d44;color:#ffc93c;font:900 9pt Inter;display:flex;align-items:center;justify-content:center}}
.qt{{font-weight:700;margin-bottom:1mm}}.ql{{font-size:9.6pt;margin:.3mm 0;clear:left}}
.qi{{display:block;max-width:100%;max-height:55mm;margin:1.5mm auto;clear:left}}
.ops{{margin-top:1.5mm;clear:left}}.op{{margin:.7mm 0;font-size:9.8pt}}.op b{{color:#e09a00;margin-right:1mm}}
.key{{break-before:page}}.key h2{{font:900 18pt Inter;color:#0f1d44;margin:0 0 4mm}}
.kg{{display:grid;grid-template-columns:repeat(10,1fr);gap:2mm}}
.k{{border:.35mm solid #dbe2f0;border-radius:2mm;text-align:center;padding:1.5mm 0;background:#fff}}.k span{{display:block;font-size:8pt;color:#6b7a99}}.k b{{font-size:13pt;color:#0f1d44}}
.res{{margin-top:6mm;padding:4mm;border-radius:3mm;background:rgba(255,201,60,.15);font-size:10pt}}
</style></head><body><div class="wm">{mark}</div><div class="wt"></div>
<div class="hdr">{logo}<div><h1>BOB TESTI</h1><div class="s">{e(title)} · yangi darslik · {NQ} ta test</div></div>
<div class="r"><div class="n">{n}-test</div><div>{n}-bob</div></div></div>
<div class="nm"><span>F.I.Sh.:</span><span>Sinf:</span><span>Natija: ____ / {NQ}</span></div>
<div class="ins"><b>Mavzular:</b> {mav}</div>
<div class="cols">{''.join(items)}</div>
<div class="key"><h2>Javoblar kaliti · {e(title)} · {n}-test</h2><div class="kg">{kt}</div>
<div class="res"><b>Natijangizni baholang:</b> 27–30 – a’lo · 21–26 – yaxshi · 15–20 – o‘rtacha · 15 dan kam – mavzularni takrorlang.<br>
@tarix_muallimi</div></div></body></html>'''
    out = os.path.join(ROOT, 'mita_out', 'bobtest', fn)
    os.makedirs(out, exist_ok=True)
    base = os.path.join(out, f'{fn}-{n:02d}-test')
    open(base + '.html', 'w', encoding='utf-8').write(doc)
    open(base + '-kalit.txt', 'w', encoding='utf-8').write(f'{title} · {n}-test\n' + '\n'.join(f'{i}-{k}' for i, k in enumerate(key, 1)) + '\n')
    return base, len(qs), title


def main(keys):
    jobs = []
    for k in keys:
        for n, g in enumerate(split(BOOKS[k][2], NT), 1):
            base, cnt, title = render(k, n, g)
            assert cnt == NQ, (k, n, cnt)
            jobs.append((base, f'{title} · {n}-test'))
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const [h,t] of " + json.dumps(jobs) + \
         "){await p.goto('file://'+h+'.html');await p.waitForTimeout(250);await p.pdf({path:h+'.pdf',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style=\"width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3\">'+t+' · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>',margin:{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}})}await b.close()})()"
    subprocess.run(['node', '-e', js], check=True)
    for b, _ in jobs:
        os.remove(b + '.html')
    print(len(jobs), 'ta PDF')


if __name__ == '__main__':
    main(sys.argv[1:] or ['6', '7j', '7u'])
