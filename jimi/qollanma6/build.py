"""6-sinf qisqartirilgan qo‘llanma → HTML → PDF (orqa fonda kanal belgisi xira).
Ishlatish: python3 jimi/qollanma6/build.py chiqish.pdf [--src DIR] [b1 b2 ...]
DIR — bN.py ma'lumotlari va ixtiyoriy meta.py (TITLE, SUB, RNG) joylashgan papka."""
import sys, os, re, html, importlib, subprocess, json
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(D))
A = sys.argv[1:]
SRC = D
if '--src' in A:
    i = A.index('--src'); SRC = os.path.abspath(A[i + 1]); del A[i:i + 2]
sys.path.insert(0, SRC)
out = os.path.abspath(A[0]) if A else os.path.join(D, 'qollanma6.pdf')
mods = A[1:] or sorted(f[:-3] for f in os.listdir(SRC) if re.fullmatch(r'b\d+\.py', f))
META = importlib.import_module('meta') if os.path.exists(os.path.join(SRC, 'meta.py')) else None
TITLE = getattr(META, 'TITLE', 'Qadimgi dunyo tarixi'); SUB = getattr(META, 'SUB', '6-sinf · qisqartirilgan qo‘llanma')
mods = sorted(mods, key=lambda m: int(m[1:]))
TOP = [t for m in mods for t in importlib.import_module(m).T]
e = html.escape
import urllib.parse
WT = urllib.parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="227"><g transform="rotate(-28 180 113)" font-family="Inter Display,Inter,sans-serif" font-weight="900" fill="#0f1d44" fill-opacity="0.09"><text x="10" y="95" font-size="30">@tarix_muallimi</text><text x="120" y="190" font-size="22">Tarix muallimi</text></g></svg>')
logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
mark = re.sub(r'<rect width="200" height="200"[^>]*/>', '', logo).replace('viewBox="0 0 200 200"', 'viewBox="22 22 156 156"')

def topic(i, x):
    pts = ''.join(f'<li>{e(p)}</li>' for p in x['p'])
    ss = ''.join(f'<tr><td>{e(d)}</td><td>{e(v)}</td></tr>' for d, v in x.get('s', []))
    aa = ''.join(f'<div class="at"><b>{e(k)}</b> — {e(v)}</div>' for k, v in x.get('a', []))
    side = ''
    if ss: side += f'<div class="box dt"><h4>Sanalar</h4><table>{ss}</table></div>'
    if aa: side += f'<div class="box tm"><h4>Atamalar</h4>{aa}</div>'
    return f'''<section class="tp"><div class="hd"><span class="no">{i}</span><h2>{e(x["t"])}</h2></div>
<p class="g"><b>Asosiy g‘oya:</b> {e(x["g"])}</p><ul>{pts}</ul>{side}</section>'''

body = ''.join(topic(i + 1, x) for i, x in enumerate(TOP))
toc = ''.join(f'<div class="tc"><span>{i+1}.</span> {e(x["t"])}</div>' for i, x in enumerate(TOP))
import re as _r
_n=[int(x) for t in TOP for x in _r.findall(r'(\d+)(?=[–-]?\d*-§)|(?<=[–-])(\d+)(?=-§)', t['t']) for x in x if x]
rng = getattr(META, 'RNG', None) or ('Kirish va ' if TOP[0]['t'].startswith('Kirish') else '') + (f"{min(_n)}–{max(_n)}-§" if _n else '')
doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:A4;margin:16mm 14mm 16mm 14mm}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:'Inter',sans-serif;color:#13203f;font-size:10.6pt;line-height:1.45}}
.wm{{position:fixed;left:50%;top:50%;width:120mm;height:120mm;margin:-60mm 0 0 -60mm;opacity:.11;z-index:-1}}
.wm svg{{width:100%;height:100%}}
.wt{{position:fixed;left:0;right:0;top:0;height:265mm;z-index:-2;background-image:url("data:image/svg+xml;utf8,{WT}");background-size:95mm 60mm}}
.cover{{height:255mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;break-after:page}}
.cover svg{{width:52mm;height:52mm}}
.cover h1{{font:900 30pt 'Inter Display',sans-serif;margin:8mm 0 2mm;color:#0f1d44;letter-spacing:-.5pt}}
.cover .s1{{font:700 15pt 'Inter Display',sans-serif;color:#e09a00}}.cover .s2{{margin-top:5mm;font-size:11.5pt;color:#4a5b86}}
.cover .ch{{margin-top:14mm;padding:3mm 9mm;border-radius:20mm;background:#2fd1b0;color:#06302a;font:900 14pt 'Inter Display',sans-serif}}
.toc{{break-after:page}}.toc h3{{font:900 18pt 'Inter Display',sans-serif;color:#0f1d44;margin:0 0 5mm}}
.tc{{padding:1.4mm 0;border-bottom:.3mm dotted #c6cfe2;font-size:10.5pt}}.tc span{{display:inline-block;width:9mm;color:#e09a00;font-weight:800}}
.tp{{margin:0 0 7mm;padding:5mm 6mm;border-radius:4mm;background:rgba(255,255,255,.5);border:.35mm solid #dbe2f0}}
.hd{{break-after:avoid;display:flex;align-items:center;gap:3mm;margin-bottom:2.5mm}}
.no{{flex:none;width:9mm;height:9mm;border-radius:50%;background:#0f1d44;color:#ffc93c;font:900 10.5pt 'Inter Display';display:flex;align-items:center;justify-content:center}}
h2{{font:900 14pt 'Inter Display',sans-serif;color:#0f1d44;margin:0;letter-spacing:-.2pt}}
.g{{margin:0 0 2.5mm;padding:2.2mm 3mm;background:rgba(47,209,176,.13);border-left:1.2mm solid #2fd1b0;border-radius:1.5mm}}
ul{{margin:0 0 2mm;padding-left:5mm}}li{{margin:.8mm 0;break-inside:avoid}}.g,.box{{break-inside:avoid}}li::marker{{color:#e09a00}}
.box{{margin-top:2.5mm;padding:2.2mm 3mm;border-radius:2mm}}.box h4{{margin:0 0 1.2mm;font:800 9.5pt 'Inter Display';text-transform:uppercase;letter-spacing:.6pt}}
.dt{{background:rgba(255,201,60,.14)}}.dt h4{{color:#b07800}}.dt table{{border-collapse:collapse;width:100%}}.dt td{{padding:.6mm 2mm .6mm 0;vertical-align:top}}.dt td:first-child{{font-weight:800;white-space:nowrap;width:1%}}
.tm{{background:rgba(29,58,122,.07)}}.tm h4{{color:#1d3a7a}}.at{{margin:.6mm 0}}
</style></head><body>
<div class="wm">{mark}</div>
<div class="wt"></div>
<div class="cover">{logo}<h1>{e(TITLE)}</h1><div class="s1">{e(SUB)}</div>
<div class="s2">{e(rng)} · {len(TOP)} ta mavzu<br>Asosiy g‘oya, muhim faktlar, sanalar va atamalar</div><div class="ch">@tarix_muallimi</div></div>
<div class="toc"><h3>Mundarija</h3>{toc}</div>
{body}</body></html>'''
hp = out[:-4] + '.html'
open(hp, 'w').write(doc)
js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{hp}');await p.waitForTimeout(300);
await p.pdf({{path:{json.dumps(out)},format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3">Tarix muallimi · @tarix_muallimi · <span class=pageNumber></span></div>',margin:{{top:'16mm',bottom:'16mm',left:'14mm',right:'14mm'}}}});await b.close()}})()'''
subprocess.run(['node', '-e', js], check=True)
print(out, len(TOP), 'mavzu')
