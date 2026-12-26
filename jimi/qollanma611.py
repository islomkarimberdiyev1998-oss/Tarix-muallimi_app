#!/usr/bin/env python3
"""6–11-sinf tayanch qo‘llanmasi (PDF): python3 jimi/qollanma611.py → mita_out/qollanma/tarix-6-11-qollanma.pdf"""
import html, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from qollanma611_data import G  # noqa: E402

e = html.escape
COL = {6: '#b7791f', 7: '#0f766e', 8: '#1d4ed8', 9: '#7c3aed', 10: '#b91c1c', 11: '#047857'}


def rows(x, cls=''):
    return f'<table class="{cls}">' + ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in x) + '</table>'


def main():
    logo = open(os.path.join(ROOT, 'img/logo.svg')).read()
    parts = []
    for no, title, sana, shaxs, atama, farq, eslab in G:
        s = ''.join(f'<h3>📅 Muhim sanalar · {e(n) if n != "Sanalar" else "qadimgi dunyo"}</h3>{rows(v, "d")}' for n, v in sana)
        vs = ''.join(f'<tr><td>{e(a)}</td><td class="vs">≠</td><td>{e(b)}</td></tr>' for a, b in farq)
        parts.append(f'<section style="--c:{COL[no]}"><div class="h"><div class="n">{no}<small>sinf</small></div><div><h2>{e(title)}</h2>'
                     f'<div>Eng kerakli sanalar, shaxslar va atamalar</div></div></div>{s}'
                     f'<h3>👤 Shaxslar</h3>{rows(shaxs)}<h3>📚 Atamalar</h3>{rows(atama)}'
                     f'<h3>⚠️ Adashtirmang</h3><table class="f">{vs}</table>'
                     f'<div class="m"><b>🧠 Eslab qoling</b>' + ''.join(f'<p>{e(x)}</p>' for x in eslab) + '</div></section>')
    doc = f'''<!doctype html><meta charset="utf-8"><style>
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,'Segoe UI',sans-serif;color:#13203f;font-size:10.6pt;line-height:1.35}}
section{{break-before:page}}section:first-of-type{{break-before:auto}}
.h{{display:flex;gap:5mm;align-items:center;background:var(--c);color:#fff;border-radius:4mm;padding:4mm 6mm}}.h h2{{margin:0 0 1mm;font-size:15pt}}
.n{{font:900 30pt Inter;line-height:1;text-align:center;color:#ffe08a}}.n small{{display:block;font-size:9pt}}
h3{{margin:4mm 0 2mm;font-size:11.5pt;color:var(--c);border-bottom:.6mm solid var(--c);padding-bottom:1mm;break-after:avoid}}
table{{width:100%;border-collapse:collapse}}tr{{break-inside:avoid}}th,td{{border:.25mm solid #d7deee;padding:1.4mm 2.5mm;text-align:left;vertical-align:top}}
th{{width:34%;font-weight:700;background:#f4f6fb}}.d th{{color:#b91c1c;white-space:nowrap}}.f td{{width:47%}}.f td.vs{{width:6%;text-align:center;color:var(--c);font-weight:900}}
.m{{margin-top:4mm;border:.6mm dashed var(--c);border-radius:3mm;padding:3mm 4mm;background:#fffaf0;break-inside:avoid}}.m p{{margin:1.5mm 0 0}}
</style>{''.join(parts)}'''
    out = os.path.join(ROOT, 'mita_out', 'qollanma'); os.makedirs(out, exist_ok=True)
    hp, pdf = os.path.join(out, 'q611.html'), os.path.join(out, 'tarix-6-11-qollanma.pdf')
    open(hp, 'w', encoding='utf-8').write(doc)
    foot = '<div style="width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3">Tarix qo‘llanmasi 6–11 · @tarix_muallimi · <span class=pageNumber></span>/<span class=totalPages></span></div>'
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          f"await p.goto('file://{hp}');await p.pdf({{path:{json.dumps(pdf)},format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',"
          f"footerTemplate:{json.dumps(foot)},margin:{{top:'11mm',bottom:'13mm',left:'12mm',right:'12mm'}}}});await b.close()}})()")
    subprocess.run(['node', '-e', js], check=True)
    os.remove(hp)
    print(pdf)


if __name__ == '__main__':
    main()
