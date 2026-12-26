#!/usr/bin/env python3
"""Milliy sertifikat ko‘rinishidagi 50 talik PDF test (yangi darsliklar savollar bankidan).

Ishlatish: python3 jimi/mstest.py 6 8j 8u [--javobsiz]  → mita_out/mstest/<Nom>.pdf (+ -kalit.txt)
Tuzilishi: 1–37 – bir to‘g‘ri javobli (A–D; Venn/xarita ham), 38–40 – moslashtirish (A–F),
41–50 – yozma (a, b). Mavzu oralig‘i RANGES da; tanlov barqaror (seed).
"""
import html, json, os, random, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
Q1 = json.load(open(os.path.join(ROOT, 'questions.json')))['sections']
Q2 = json.load(open(os.path.join(ROOT, 'questions2.json')))['sections']
T6 = Q1['yangi']['grades']['6']['topics']
T7, T8, T9, T10 = (Q2['yangi']['grades'][g]['books'] for g in ('7', '8', '9', '10'))
# kalit: (sarlavha, fayl nomi, mavzular, oraliq matni)
RANGES = {
    '6': ('6-sinf · Tarix (Qadimgi dunyo tarixi, 2022)', '6-sinf-Tarix-MS-test', T6[1:21], '1–21-mavzular'),
    '8j': ('8-sinf · Jahon tarixi', '8-sinf-Jahon-MS-test', T8['jahon']['topics'][:15], '1–15-mavzular'),
    # 1–99-betlar ≈ 1–13-mavzular (darslik sahifalari bankda yo‘q – taxminiy)
    '8u': ('8-sinf · O‘zbekiston tarixi', '8-sinf-Uzbek-MS-test', T8['uz']['topics'][:13], '1–99-betlar (1–13-mavzular)'),
    '6-22-26': ('6-sinf · Tarix (Qadimgi dunyo tarixi, 2022)', '6-sinf-22-26-mavzu-MS-test', T6[21:25], '22–26-§'),
    '8j-15-18': ('8-sinf · Jahon tarixi (2024)', '8-sinf-Jahon-15-18-mavzu-MS-test', T8['jahon']['topics'][14:18], '15–18-mavzular'),
    # to‘liq kitoblar
    '6t': ('6-sinf · Tarix (Qadimgi dunyo tarixi, 2022)', '6-sinf-Tarix-toliq-MS-test', [t for t in T6 if t['title'] != 'Kirish'], 'butun darslik'),
    '7j': ('7-sinf · Jahon tarixi', '7-sinf-Jahon-MS-test', T7['jahon']['topics'], 'butun darslik'),
    '7u': ('7-sinf · O‘zbekiston tarixi', '7-sinf-Uzbek-MS-test', T7['uz']['topics'], 'butun darslik'),
    '8jt': ('8-sinf · Jahon tarixi', '8-sinf-Jahon-toliq-MS-test', T8['jahon']['topics'], 'butun darslik'),
    '8ut': ('8-sinf · O‘zbekiston tarixi', '8-sinf-Uzbek-toliq-MS-test', T8['uz']['topics'], 'butun darslik'),
    '9j': ('9-sinf · Jahon tarixi', '9-sinf-Jahon-MS-test', T9['jahon']['topics'], 'butun darslik'),
    '9u': ('9-sinf · O‘zbekiston tarixi', '9-sinf-Uzbek-MS-test', T9['uz']['topics'], 'butun darslik'),
    # 1–100-betlar ≈ 1–16-mavzular (taxminiy)
    '10u': ('10-sinf · O‘zbekiston tarixi', '10-sinf-Uzbek-MS-test', T10['uz']['topics'][:16], '1–100-betlar (1–16-mavzular)'),
    '10m': ('10-sinf · O‘zbekiston tarixi (2022)', '10-sinf-Uzbek-1-17-mavzu-MS-test', T10['uz']['topics'][:17], '1–17-mavzular (Turkiston muxtoriyatigacha)'),
}
# har sinfga bitta variant: O‘zbekiston + jahon tarixi birga (python3 jimi/mstest.py s6 … s11)
RANGES['s6'] = ('6-sinf · Tarix', '6-sinf-milliy-sertifikat', RANGES['6t'][2], 'butun darslik')
for _g in ('7', '8', '9', '10', '11'):
    _b = Q2['yangi']['grades'][_g]['books']
    RANGES['s' + _g] = (f'{_g}-sinf · O‘zbekiston va jahon tarixi', f'{_g}-sinf-milliy-sertifikat',
                        _b['uz']['topics'] + _b['jahon']['topics'], 'ikkala darslik to‘liq')
N1, NAF, NW = 37, 3, 10
BAD = re.compile(r'to‘g‘rimi|noto‘g‘rimi', re.I)


def ok(q):
    return isinstance(q.get('a'), list) and len(q['a']) == 4 and q.get('c') is not None and 'w' not in q \
        and not BAD.search(q['q']) and (not q.get('img') or os.path.exists(os.path.join(ROOT, q['img'])))


def simple(q):
    a = q['a'][q['c']]
    return ok(q) and not q.get('img') and '\n' not in q['q'] and len(a) <= 34 and q['q'].endswith('?') \
        and not re.search(r'\d+[-–]\w|,|\bva\b', a) and not re.search(r'qaysi biri|qaysilar', q['q'])


def short(t):
    return re.sub(r'^([\d–-]+-(?:§|mavzu|mavzular))\.\s*', '', t['title'])


def build(k):
    title, fn, ts, rng = RANGES[k]
    R = random.Random(f'mstest-{k}')
    used = set()
    pools = []
    for t in ts:
        p = [q for q in t['questions'] if ok(q)]
        R.shuffle(p)
        pools.append(p)

    def take(pred, n, spread=True):
        res, i = [], 0
        order = list(range(len(pools)))
        R.shuffle(order)
        while len(res) < n:
            got = False
            for j in order:
                for q in pools[j]:
                    if id(q) not in used and pred(q):
                        used.add(id(q)); res.append((j, q)); got = True
                        break
                if len(res) >= n:
                    break
            if not got:
                break
        return res

    # 41–50 yozma: 10 ta mavzu, har biridan 2 ta sodda savol
    wt = sorted(R.sample(range(len(ts)), NW)) if len(ts) >= NW else sorted(R.choices(range(len(ts)), k=NW))
    W = []
    for j in wt:
        c = [q for q in pools[j] if id(q) not in used and simple(q)][:2]
        for q in c:
            used.add(id(q))
        W.append((j, c))
    # 38–40 A–F: 6 ta sodda savol javobi (turli mavzulardan), 3 tasi so‘raladi
    got_ans = set()

    def uniq(q):
        if not simple(q) or q['a'][q['c']].lower() in got_ans:
            return False
        got_ans.add(q['a'][q['c']].lower())
        return True
    af = take(uniq, 6)
    ans = [q['a'][q['c']] for _, q in af]
    assert len(set(a.lower() for a in ans)) == 6, ans
    opts = ans[:]; R.shuffle(opts)
    AF = [(q, opts.index(q['a'][q['c']])) for _, q in af[:NAF]]
    # 1–37: avval sodda (B), keyin murakkab (ko‘p qatorli / rasmli)
    hard = take(lambda q: q.get('img'), 3) + take(lambda q: '\n' in q['q'] and not q.get('img'), 7)
    easy = take(lambda q: '\n' not in q['q'] and not q.get('img'), N1 - len(hard))
    R.shuffle(easy)
    MC = [q for _, q in easy] + [q for _, q in sorted(hard, key=lambda x: x[0])]
    assert len(MC) == N1, (k, len(MC))
    return title, fn, rng, ts, MC, opts, AF, W


def render(k):
    title, fn, rng, ts, MC, opts, AF, W = build(k)
    key, items = [], []
    POS = [j % 4 for j in range(N1)]
    random.Random(f'mspos-{k}').shuffle(POS)
    for i, q in enumerate(MC, 1):
        a = list(q['a']); cor = a[q['c']]
        rnd = random.Random(f'msv-{k}-{i}')
        o = [x for x in a if x != cor]
        rnd.shuffle(o)
        o.insert(POS[i - 1], cor)  # to‘g‘ri javob o‘rni A–D bo‘yicha teng taqsimlanadi
        key.append('ABCD'[o.index(cor)])
        lines = q['q'].split('\n')
        body = f'<div class="qt">{e(lines[0])}</div>' + ''.join(f'<div class="ql">{e(x)}</div>' for x in lines[1:])
        if q.get('img'):
            body += f'<img class="qi" src="file://{os.path.join(ROOT, q["img"])}">'
        ops = ''.join(f'<div class="op"><b>{L})</b> {e(str(x))}</div>' for L, x in zip('ABCD', o))
        items.append(f'<section class="q"><div class="qh"><span class="no">{i}</span></div>{body}<div class="ops">{ops}</div></section>')
    afo = ''.join(f'<div class="op"><b>{L})</b> {e(x)}</div>' for L, x in zip('ABCDEF', opts))
    afq = ''
    for n, (q, c) in enumerate(AF, N1 + 1):
        key.append('ABCDEF'[c])
        afq += f'<div class="afq"><span class="no">{n}</span> {e(q["q"])}</div>'
    afb = f'<section class="q af"><div class="qt">{N1+1}–{N1+NAF}-topshiriqlarga mos javoblarni (A–F) tanlang.</div><div class="afo">{afo}</div>{afq}</section>'
    wq, wkey = '', []
    for n, (j, qs) in enumerate(W, N1 + NAF + 1):
        parts = ''.join(f'<div class="wp"><b>{L})</b> {e(q["q"])}<div class="ln"></div></div>' for L, q in zip('ab', qs))
        wq += f'<section class="q w"><div class="qh"><span class="no">{n}</span></div><div class="qt">«{e(short(ts[j]))}» mavzusi bo‘yicha savollarga javob yozing.</div>{parts}</section>'
        wkey.append((n, [(L, q['a'][q['c']]) for L, q in zip('ab', qs)]))
    logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
    mark = re.sub(r'<rect width="200" height="200"[^>]*/>', '', logo).replace('viewBox="0 0 200 200"', 'viewBox="22 22 156 156"')
    WT = __import__('urllib.parse').parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="227"><g transform="rotate(-28 180 113)" font-family="Inter,sans-serif" font-weight="900" fill="#0f1d44" fill-opacity="0.07"><text x="10" y="95" font-size="30">@tarix_muallimi</text><text x="120" y="190" font-size="22">Tarix muallimi</text></g></svg>')
    kt = ''.join(f'<div class="k"><span>{i}</span><b>{x}</b></div>' for i, x in enumerate(key, 1))
    wk = ''.join(f'<div class="wk"><b>{n}.</b> ' + ' · '.join(f'{L}) {e(a)}' for L, a in p) + '</div>' for n, p in wkey)
    mav = ' · '.join(e(re.sub(r'\.\s.*', '', t['title'])) for t in ts)
    if rng == 'butun darslik':
        mav = f'{mav.split(" · ")[0]} … {mav.split(" · ")[-1]} – barcha {len(ts)} ta mavzu'
    elif rng == 'ikkala darslik to‘liq':
        mav = f'O‘zbekiston va jahon tarixi darsliklarining barcha {len(ts)} ta mavzusi'
    keyd = f'''<div class="key"><h2>Javoblar kaliti · {e(title)}</h2><h3>1–{N1+NAF}-topshiriqlar</h3><div class="kg">{kt}</div>
<h3>{N1+NAF+1}–50-topshiriqlar (yozma)</h3>{wk}
<div class="res"><b>Baholash:</b> har bir test – 1 ball, har bir yozma qism (a, b) – 1 ball (jami 60 ball).<br>@tarix_muallimi</div></div>'''
    doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.4pt;line-height:1.4}}
.wm{{position:fixed;left:50%;top:50%;width:110mm;height:110mm;margin:-55mm 0 0 -55mm;opacity:.08;z-index:-1}}.wm svg{{width:100%;height:100%}}
.wt{{position:fixed;left:0;right:0;top:0;height:265mm;z-index:-2;background-image:url("data:image/svg+xml;utf8,{WT}");background-size:95mm 60mm}}
.hdr{{display:flex;align-items:center;gap:5mm;padding:5mm 6mm;border-radius:4mm;background:linear-gradient(120deg,#0f1d44,#1d3a7a);color:#fff;margin-bottom:4mm}}
.hdr svg{{width:20mm;height:20mm;flex:none}}
.hdr h1{{margin:0;font:900 19pt Inter,sans-serif;letter-spacing:.5pt;color:#ffc93c}}
.hdr .s{{font-size:10.5pt;opacity:.92}}.hdr .r{{margin-left:auto;text-align:right;font-weight:800}}
.hdr .r .n{{font-size:22pt;color:#ffc93c;line-height:1}}
.ins{{margin:0 0 4mm;padding:2.5mm 4mm;border-left:1.2mm solid #2fd1b0;background:rgba(47,209,176,.12);border-radius:1.5mm;font-size:9.4pt}}
.nm{{margin:0 0 4mm;font-size:10pt;display:flex;gap:6mm}}.nm span{{flex:1;border-bottom:.3mm solid #9aa6c2;padding-bottom:1mm}}
.sec{{margin:4mm 0 3mm;padding:2mm 4mm;border-radius:2mm;background:#0f1d44;color:#ffc93c;font-weight:800;font-size:10.5pt;column-span:all}}
.cols{{column-count:2;column-gap:7mm}}
.q{{break-inside:avoid;margin:0 0 4mm;padding:3mm 3.5mm;border:.35mm solid #dbe2f0;border-radius:3mm;background:rgba(255,255,255,.75)}}
.qh{{float:left;margin:0 2mm .5mm 0}}
.no{{display:inline-flex;width:7mm;height:7mm;border-radius:50%;background:#0f1d44;color:#ffc93c;font:900 9pt Inter;align-items:center;justify-content:center;vertical-align:middle;flex:none}}
.qt{{font-weight:700;margin-bottom:1mm}}.ql{{font-size:9.6pt;margin:.3mm 0;clear:left}}
.qi{{display:block;max-width:100%;max-height:55mm;margin:1.5mm auto;clear:left}}
.ops{{margin-top:1.5mm;clear:left}}.op{{margin:.7mm 0;font-size:9.8pt}}.op b{{color:#e09a00;margin-right:1mm}}
.af .afo{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:1mm 4mm;margin:2mm 0 3mm;padding:2mm 3mm;background:rgba(255,201,60,.13);border-radius:2mm}}
.afq{{break-inside:avoid;display:flex;gap:2.5mm;align-items:flex-start;margin:2mm 0;font-weight:600}}
.w .wp{{clear:left;margin:2mm 0 0}}.w .wp b{{color:#e09a00}}.ln{{height:7mm;border-bottom:.3mm dashed #9aa6c2}}
.key{{break-before:page}}.key h2{{font:900 17pt Inter;color:#0f1d44;margin:0 0 4mm}}.key h3{{font:800 12pt Inter;color:#0f1d44;margin:6mm 0 3mm}}
.kg{{display:grid;grid-template-columns:repeat(10,1fr);gap:2mm}}
.k{{border:.35mm solid #dbe2f0;border-radius:2mm;text-align:center;padding:1.5mm 0;background:#fff}}.k span{{display:block;font-size:8pt;color:#6b7a99}}.k b{{font-size:13pt;color:#0f1d44}}
.wk{{padding:1.6mm 3mm;border-bottom:.3mm solid #dbe2f0;font-size:10pt;background:#fff}}.wk b{{color:#e09a00}}
.res{{margin-top:6mm;padding:4mm;border-radius:3mm;background:rgba(255,201,60,.15);font-size:10pt}}
</style></head><body><div class="wm">{mark}</div><div class="wt"></div>
<div class="hdr">{logo}<div><h1>MILLIY SERTIFIKAT USLUBIDA</h1><div class="s">{e(title)} · {e(rng)} · yangi darslik</div></div>
<div class="r"><div class="n">{N1+NAF+NW}</div><div>savol</div></div></div>
<div class="nm"><span>F.I.Sh.:</span><span>Sinf:</span><span>Natija: ____ / {N1+NAF+2*NW} ball</span></div>
<div class="ins"><b>Mavzular:</b> {mav}</div>
<div class="cols"><div class="sec">1–{N1}: bir to‘g‘ri javobli test topshiriqlari (A–D)</div>{''.join(items)}
<div class="sec">{N1+1}–{N1+NAF}: moslashtirish (A–F)</div>{afb}
{f'<div class="sec">{N1+NAF+1}–50: yozma topshiriqlar (a, b)</div>{wq}' if NW else ''}</div>
{'' if JAVOBSIZ else keyd}</body></html>'''
    out = os.path.join(ROOT, 'mita_out', 'mstest')
    os.makedirs(out, exist_ok=True)
    base = os.path.join(out, fn + ('-javobsiz' if JAVOBSIZ else ''))
    open(base + '.html', 'w', encoding='utf-8').write(doc)
    kl = [f'{title} · {rng}'] + [f'{i}-{x}' for i, x in enumerate(key, 1)] + \
         [f'{n}. ' + ' · '.join(f'{L}) {a}' for L, a in p) for n, p in wkey]
    open(base + '-kalit.txt', 'w', encoding='utf-8').write('\n'.join(kl) + '\n')
    return base, title


JAVOBSIZ = '--javobsiz' in sys.argv  # o‘quvchilar uchun: PDF da kalit sahifasi bo‘lmaydi


def main(keys):
    jobs = [render(k) for k in keys]
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const [h,t] of " + json.dumps(jobs) + \
         "){await p.goto('file://'+h+'.html');await p.waitForTimeout(300);await p.pdf({path:h+'.pdf',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style=\"width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3\">'+t+' · Milliy sertifikat uslubida · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>',margin:{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}})}await b.close()})()"
    subprocess.run(['node', '-e', js], check=True)
    for b, _ in jobs:
        os.remove(b + '.html')
    print(len(jobs), 'ta PDF')


if __name__ == '__main__':
    main([x for x in sys.argv[1:] if x != '--javobsiz'] or ['6', '8j', '8u'])
