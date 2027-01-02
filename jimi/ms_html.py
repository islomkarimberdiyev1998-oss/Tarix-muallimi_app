#!/usr/bin/env python3
"""Interaktiv HTML milliy sertifikat (1–32 A–D, 33–35 moslashtirish, 36–45 yozma) – kanal uchun.

python3 jimi/ms_html.py [N]  →  mita_out/mshtml/Tarix_milliy_sertifikat_N-variant_interaktiv.html
Savollar bankidan (bank_var.py qolipi), ilovadagi imtihon variantlarida yo‘q savollar. N – variant raqami.
"""
import base64, html, json, os, sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'bank_var.py'), encoding='utf-8').read()


def sub(a, b):
    global src
    assert src.count(a) == 1, a
    src = src.replace(a, b)


sub("MS_IDS, ATT_IDS = ['ms-14', 'ms-15', 'ms-16', 'ms-17'], ['att-y7', 'att-y8', 'att-y9', 'att-y10']",
    "MS_IDS, ATT_IDS = ['ms-html'], []")
sub("for k in ('milliy', 'attestatsiya') for t", "for k in ('milliy', 'attestatsiya', 'olimpiada') for t")
sub("random.Random('bank-var-2026')", f"random.Random('ms-html-{N}')")
sub("f'{14 + i}-variant'", "''")
exec(compile(src.split('\nfor key, new in')[0], 'bank_var', 'exec'))
qs = ms_variant(0)['questions']

E = lambda s: html.escape(str(s), quote=False)
L = 'ABCDEF'


def img(p):
    mime = {'svg': 'image/svg+xml', 'png': 'image/png', 'jpg': 'image/jpeg'}[p.rsplit('.', 1)[1]]
    data = base64.b64encode(open(os.path.join(ROOT, p), 'rb').read()).decode()
    return f'<img class="map" alt="rasm" src="data:{mime};base64,{data}">'


def text(s):
    return ''.join(f'<p>{E(x)}</p>' for x in s.split('\n') if x.strip())


body, key, full, opened = [], {}, {}, {}
for n, q in enumerate(qs[:32], 1):
    ops = ''.join(f'<label class="op" id="o{n}_{L[i]}"><input type="radio" name="q{n}" value="{L[i]}"> {L[i]}) {E(a)}</label>'
                  for i, a in enumerate(q['a']))
    body.append(f'<div class="q"><div class="qn">{n}.</div><div class="qt">{text(q["q"])}</div>'
                f'{img(q["img"]) if q.get("img") else ""}{ops}<div class="fb" id="f{n}"></div></div>')
    key[n], full[n] = L[q['c']], E(f'{L[q["c"]]}) {q["a"][q["c"]]}')

opts = qs[32]['a']
m = ['<div class="q"><p><b>33–35-topshiriqlarga mos javoblarni A–F variantlardan tanlang.</b></p>']
m += [f'<p>{L[i]}) {E(a)}</p>' for i, a in enumerate(opts)]
for n, q in enumerate(qs[32:35], 33):
    sel = ''.join(f'<option>{x}</option>' for x in L)
    m.append(f'<p class="oq">{n}. {E(q["q"].split(chr(10), 1)[1])} <select id="q{n}"><option value="">—</option>{sel}</select></p>'
             f'<div class="fb" id="f{n}"></div>')
    key[n], full[n] = L[q['c']], E(f'{L[q["c"]]}) {q["a"][q["c"]]}')
body.append(''.join(m) + '</div>')

for n, q in enumerate(qs[35:], 36):
    parts = ''.join(f'<p class="oq">{w["l"]}) {E(w["q"])}</p><input class="txt" type="text" id="q{n}{w["l"]}" autocomplete="off">'
                    for w in q['w'])
    body.append(f'<div class="q"><div class="qn">{n}.</div>{text(q["q"])}{parts}<div class="fb" id="f{n}"></div></div>')
    opened[n] = {w['l']: w['ok'] for w in q['w']}
assert len(qs) == 45 and len(opened) == 10

CSS = '''body{max-width:820px;margin:0 auto;padding:12px 12px 90px;font-family:"Latin Modern Roman",serif;font-size:16px;line-height:1.45;background:#fafaf7;color:#000}
h1{text-align:center;font-size:22px}p{margin:0 0 4px}.q{background:#fff;border:1px solid #ddd;border-radius:10px;padding:12px 14px;margin:0 0 12px}.qn,.oq{font-weight:bold}.oq{margin-top:8px}
label.op{display:block;padding:6px 10px;border:1px solid #ccc;border-radius:8px;margin:0 0 6px;cursor:pointer}label.ok{background:#d7f5dc;border-color:#2e9e49}label.bad{background:#fde0e0;border-color:#d33}
.map{display:block;width:100%;max-width:520px;margin:6px auto}.txt{width:90%;max-width:420px;padding:6px 8px;font:inherit;border:1px solid #999;border-radius:6px}.fb{margin-top:6px;font-size:15px}
#bar{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #bbb;padding:10px;text-align:center}#bar button{font:inherit;padding:8px 18px;border:0;border-radius:8px;background:#1f6feb;color:#fff}
#res{display:none;border:2px solid #999;border-radius:10px;padding:14px;margin:0 0 14px;text-align:center}.lvl{font-size:32px;font-weight:bold}'''

JS = '''var done=false;
function el(i){return document.getElementById(i)}
function norm(s){return (s||"").toLowerCase().replace(/[\\u02bb\\u02bc\\u2018\\u2019'`\\u00b4\\u00ab\\u00bb"]/g,"").replace(/[.,;\\-\\u2013]/g," ").replace(/\\s+/g," ").replace(/^ | $/g,"")}
function chosen(n){var r=document.getElementsByName("q"+n),i;for(i=0;i<r.length;i++){if(r[i].checked){return r[i].value}}return ""}
function finish(){
 if(done){location.reload();return}
 done=true;var ok=0,n,i,j,c,k,v,hit,parts,wrong=[];
 for(n=1;n<=35;n++){c=n<=32?chosen(n):el("q"+n).value;k=KEY[n];
  if(c===k){ok++}else{wrong.push(n)}
  if(n<=32){el("o"+n+"_"+k).className="op ok";if(c&&c!==k){el("o"+n+"_"+c).className="op bad"}}
  el("f"+n).innerHTML=(c===k?"\\u2713 To\\u2018g\\u2018ri. ":"\\u2717 ")+"To\\u2018g\\u2018ri javob: "+FULL[n];}
 for(n=36;n<=45;n++){parts=[];
  for(j=0;j<2;j++){k=j?"b":"a";v=norm(el("q"+n+k).value);hit=false;
   for(i=0;i<OPEN[n][k].length;i++){if(v===norm(OPEN[n][k][i])){hit=true}}
   if(hit){ok++}else{wrong.push(n+"-"+k)}
   parts.push(k+") "+(hit?"\\u2713 ":"\\u2717 ")+"to\\u2018g\\u2018ri javob: "+OPEN[n][k][0]);}
  el("f"+n).textContent=parts.join(" \\u00b7 ");}
 var B=[[0,19,0,46,"Natija chiqmadi","#fde0e0"],[20,24,46,50,"C","#fff6cc"],[25,29,50,55,"C+","#fff6cc"],[30,34,55,60,"B","#dff1ff"],[35,39,60,65,"B+","#dff1ff"],[40,44,65,70,"A","#dcf5e0"],[45,55,70,90,"A+","#dcf5e0"]],x,s;
 for(i=0;i<B.length;i++){if(ok>=B[i][0]&&ok<=B[i][1]){x=B[i]}}
 s=x[2]+(x[3]-x[2])*(ok-x[0])/(x[1]-x[0]+1);if(ok===55){s=90}
 var r=el("res");r.style.display="block";r.style.background=x[5];
 r.innerHTML="<div class='lvl'>"+x[4]+(ok>=20?" daraja":"")+"</div><div>Rash bo\\u2018yicha ball: <b>"+s.toFixed(1)+"</b></div><div>To\\u2018g\\u2018ri: <b>"+ok+"</b> / 55</div>"+(wrong.length?"<div>Xato yoki javobsiz: "+wrong.join(", ")+"</div>":"");
 el("bar").getElementsByTagName("button")[0].innerHTML="Qayta boshlash";window.scrollTo(0,0);
}'''

J = lambda x: json.dumps(x, ensure_ascii=False).replace('</', '<\\/')
page = ('<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>Tarix · @tarix_muallimi · {N}-variant</title><style>{CSS}</style></head><body>'
        f'<h1>TARIX · @tarix_muallimi · Milliy sertifikat {N}-variant</h1><div id="res"></div>' + ''.join(body)
        + '<p style="text-align:center"><a href="https://t.me/tarix_muallimi">t.me/tarix_muallimi</a></p>'
        '<div id="bar"><button type="button" onclick="finish()">Natijani ko‘rish</button></div>'
        f'<script>var KEY={J(key)},FULL={J(full)},OPEN={J(opened)};\n{JS}</script></body></html>')
out = os.path.join(ROOT, 'mita_out', 'mshtml')
os.makedirs(out, exist_ok=True)
f = os.path.join(out, f'Tarix_milliy_sertifikat_{N}-variant_interaktiv.html')
open(f, 'w', encoding='utf-8').write(page)
print(f, len(page) // 1024, 'KB')
