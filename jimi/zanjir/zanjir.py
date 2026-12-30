"""«Zanjir» – kunlik 30 talik test PDF (yangi darsliklar, 5–11-sinf).
Foydalanish: python3 jimi/zanjir/zanjir.py N  →  mita_out/zanjir/Zanjir-N.pdf (+ kalit .txt)
Savollar: zanjir_data.py (DAYS[N]); to‘g‘ri javob birinchi yoziladi, variantlar barqaror aralashtiriladi.
"""
import html, json, os, random, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from zanjir_data import DAYS

N = int(sys.argv[1]) if len(sys.argv) > 1 else max(DAYS)
# jimi/kanal.py qo‘lda yozilmagan kun va «Mini sertifikat» uchun savollarni ZANJIR_JSON orqali beradi
AUTO = json.load(open(os.environ['ZANJIR_JSON'], encoding='utf-8')) if os.environ.get('ZANJIR_JSON') else {}
sana, QS = (AUTO['sana'], AUTO['qs']) if AUTO else DAYS[N]
NOM, FAYL = AUTO.get('nom', 'ZANJIR'), AUTO.get('fayl', f'Zanjir-{N}')
assert len(QS) == AUTO.get('soni', 30), len(QS)
e = html.escape
TUR = {'oddiy': 'Oddiy test', 'moslash': 'Moslashtirish', 'xron': 'Xronologiya', 'tn': 'To‘g‘ri / noto‘g‘ri',
       'ortiqcha': 'Ortiqchasini toping', 'nuqta': 'Nuqtalar o‘rniga', 'sabab': 'Sabab – oqibat',
       'hisob': 'Hisoblash', 'tanlash': 'Bir nechta to‘g‘ri'}
y, m, d = sana.split('-')
sana_t = f'{d}.{m}.{y}'
key, items = [], []
for n, (tur, g, q, a) in enumerate(QS, 1):
    assert tur in TUR and len(a) == 4 and len(set(a)) == 4, n
    idx = [0, 1, 2, 3]
    random.Random(f'zanjir-{N}-{n}').shuffle(idx)
    opts = [a[i] for i in idx]
    key.append('ABCD'[idx.index(0)])
    lines = q.split('\n')
    head, rest = lines[0], lines[1:]
    body = f'<div class="qt">{e(head)}</div>' + ''.join(f'<div class="ql">{e(x)}</div>' for x in rest)
    ops = ''.join(f'<div class="op"><b>{L})</b> {e(o)}</div>' for L, o in zip('ABCD', opts))
    items.append(f'<section class="q"><div class="qh"><span class="no">{n}</span><span class="tg">{TUR[tur]}</span>'
                 f'<span class="gr">{g}-sinf</span></div>{body}<div class="ops">{ops}</div></section>')

logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
mark = re.sub(r'<rect width="200" height="200"[^>]*/>', '', logo).replace('viewBox="0 0 200 200"', 'viewBox="22 22 156 156"')
WT = __import__('urllib.parse').parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="360" height="227"><g transform="rotate(-28 180 113)" font-family="Inter,sans-serif" font-weight="900" fill="#0f1d44" fill-opacity="0.07"><text x="10" y="95" font-size="30">@tarix_muallimi</text><text x="120" y="190" font-size="22">Tarix muallimi</text></g></svg>')
kt = ''.join(f'<div class="k"><span>{i}</span><b>{k}</b></div>' for i, k in enumerate(key, 1))
NAME_LINE = '<div style="display:flex;gap:6mm;margin:0 0 4mm">' + ''.join(f'<span style="flex:1;border-bottom:.3mm solid #9aa6c2;padding-bottom:1mm">{x}</span>' for x in ('F.I.Sh.:', 'Sinf:', 'Natija:')) + '</div>'
keyd = f'''<div class="key"><h2>Javoblar kaliti · {NOM.capitalize()} № {N}</h2><div class="kg">{kt}</div>
<div class="res"><b>Natijangizni baholang:</b> 90% va yuqori – a’lo · 70% – yaxshi · 50% – o‘rtacha · undan kam – mavzularni takrorlang.<br>
Javobingizni izohda qoldiring · #mini_sertifikat_time · @tarix_muallimi</div></div>'''
doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.4pt;line-height:1.4}}
.wm{{position:fixed;left:50%;top:50%;width:110mm;height:110mm;margin:-55mm 0 0 -55mm;opacity:.08;z-index:-1}}.wm svg{{width:100%;height:100%}}
.wt{{position:fixed;left:0;right:0;top:0;height:265mm;z-index:-2;background-image:url("data:image/svg+xml;utf8,{WT}");background-size:95mm 60mm}}
.hdr{{display:flex;align-items:center;gap:5mm;padding:5mm 6mm;border-radius:4mm;background:linear-gradient(120deg,#0f1d44,#1d3a7a);color:#fff;margin-bottom:5mm}}
.hdr svg{{width:20mm;height:20mm;flex:none}}
.hdr h1{{margin:0;font:900 26pt Inter,sans-serif;letter-spacing:1pt;color:#ffc93c}}
.hdr .s{{font-size:10.5pt;opacity:.92}}.hdr .r{{margin-left:auto;text-align:right;font-weight:800}}
.hdr .r .n{{font-size:22pt;color:#ffc93c;line-height:1}}
.ins{{margin:0 0 4mm;padding:2.5mm 4mm;border-left:1.2mm solid #2fd1b0;background:rgba(47,209,176,.12);border-radius:1.5mm;font-size:9.8pt}}
.cols{{column-count:2;column-gap:7mm}}
.q{{break-inside:avoid;margin:0 0 4mm;padding:3mm 3.5mm;border:.35mm solid #dbe2f0;border-radius:3mm;background:rgba(255,255,255,.75)}}
.qh{{display:flex;align-items:center;gap:2mm;margin-bottom:1.5mm}}
.no{{width:7mm;height:7mm;border-radius:50%;background:#0f1d44;color:#ffc93c;font:900 9pt Inter;display:flex;align-items:center;justify-content:center;flex:none}}
.tg{{font:800 7.5pt Inter;text-transform:uppercase;letter-spacing:.4pt;color:#1d3a7a;background:#e6ecf8;padding:.6mm 2mm;border-radius:2mm}}
.gr{{margin-left:auto;font:700 7.5pt Inter;color:#b07800}}
.qt{{font-weight:700;margin-bottom:1mm}}.ql{{font-size:9.6pt;margin:.3mm 0}}
.ops{{margin-top:1.5mm}}.op{{margin:.7mm 0;font-size:9.8pt}}.op b{{color:#e09a00;margin-right:1mm}}
.key{{break-before:page}}.key h2{{font:900 18pt Inter;color:#0f1d44;margin:0 0 4mm}}
.kg{{display:grid;grid-template-columns:repeat(10,1fr);gap:2mm}}
.k{{border:.35mm solid #dbe2f0;border-radius:2mm;text-align:center;padding:1.5mm 0;background:#fff}}.k span{{display:block;font-size:8pt;color:#6b7a99}}.k b{{font-size:13pt;color:#0f1d44}}
.res{{margin-top:6mm;padding:4mm;border-radius:3mm;background:rgba(255,201,60,.15);font-size:10pt}}
</style></head><body><div class="wm">{mark}</div><div class="wt"></div>
<div class="hdr">{logo}<div><h1>{NOM}</h1><div class="s">{AUTO.get("sub", "Yangilangan darsliklar asosida · 5–11-sinf")} · {len(QS)} ta test</div><div class="s" style="color:#ffc93c;font-weight:700">#mini_sertifikat_time</div></div>
<div class="r"><div class="n">{len(QS) if AUTO.get("javobsiz") else f"№ {N}"}</div><div>{"savol" if AUTO.get("javobsiz") else sana_t}</div></div></div>
{NAME_LINE if AUTO.get("javobsiz") else ""}<div class="ins">Har bir testda bitta to‘g‘ri javob bor. {"To‘g‘ri javob harfini belgilang." if AUTO.get("javobsiz") else "Javoblaringizni yozib boring va oxirgi sahifadagi kalit bilan tekshiring."}</div>
<div class="cols">{''.join(items)}</div>
{'' if AUTO.get('javobsiz') else keyd}</body></html>'''
out_dir = os.path.join(ROOT, 'mita_out', 'zanjir')
os.makedirs(out_dir, exist_ok=True)
hp = os.path.join(out_dir, f'{FAYL}.html')
pdf = os.path.join(out_dir, f'{FAYL}.pdf')
open(hp, 'w', encoding='utf-8').write(doc)
open(os.path.join(out_dir, f'{FAYL}-kalit.txt'), 'w', encoding='utf-8').write(
    f'{NOM.capitalize()} № {N} · {sana_t}\n' + '\n'.join(f'{i}-{k}' for i, k in enumerate(key, 1)) + '\n')
js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{hp}');await p.waitForTimeout(300);
await p.pdf({{path:{json.dumps(pdf)},format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3">{NOM.capitalize() if AUTO.get("javobsiz") else f"{NOM.capitalize()} № {N}"} · #mini_sertifikat_time · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>',margin:{{top:'12mm',bottom:'14mm',left:'12mm',right:'12mm'}}}});await b.close()}})()'''
subprocess.run(['node', '-e', js], check=True)
print(pdf, ''.join(key))
