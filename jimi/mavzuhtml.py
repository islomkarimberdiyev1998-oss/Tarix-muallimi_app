#!/usr/bin/env python3
"""Yangi darsliklar (5–11-sinf) – har kitobga bitta interaktiv HTML: mavzular ro‘yxati va testlar.

python3 jimi/mavzuhtml.py  →  mita_out/mavzuhtml/<sinf>-sinf-<kitob>.html
python3 jimi/mavzuhtml.py --alohida [5 6 7u 7j 8u 8j]  →  mita_out/mavzuhtml-alohida/: har mavzuga alohida HTML + kitob zip.
Har testda 20–50 savol: savoli 20 dan kam mavzu yonidagisi bilan birlashtiriladi, 50 dan ortig‘i kesiladi.
"""
import base64, json, os, random, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'mita_out', 'mavzuhtml')
MIN, MAX = 20, 50


def load(f):
    return json.load(open(os.path.join(ROOT, f), encoding='utf-8'))['sections']['yangi']['grades']


def ok(q):
    return isinstance(q.get('a'), list) and len(q['a']) >= 2 and isinstance(q.get('c'), int) and 'w' not in q \
        and (not q.get('img') or os.path.exists(os.path.join(ROOT, q['img'])))


def img(p):
    mime = {'svg': 'image/svg+xml', 'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'webp': 'image/webp'}[p.rsplit('.', 1)[1]]
    return f'data:{mime};base64,' + base64.b64encode(open(os.path.join(ROOT, p), 'rb').read()).decode()


def groups(topics):
    """Ketma-ket mavzular: har guruhda kamida MIN savol (oxirgi qoldiq oldingisiga qo‘shiladi)."""
    out, cur = [], []
    for t in topics:
        qs = [q for q in t['questions'] if ok(q)]
        if not qs:
            continue
        cur.append((t['title'], qs))
        if sum(len(x) for _, x in cur) >= MIN:
            out.append(cur)
            cur = []
    if cur:
        if out:
            out[-1] += cur
        else:
            out.append(cur)
    return out


def test(group, seed, limit=MAX):
    R = random.Random(seed)
    qs = [q for _, x in group for q in x]
    if limit and len(qs) > limit:
        qs = [qs[i] for i in sorted(R.sample(range(len(qs)), limit))]
    pos = [i % 4 for i in range(len(qs))]
    R.shuffle(pos)
    items = []
    for q, p in zip(qs, pos):
        cor = q['a'][q['c']]
        a = [x for i, x in enumerate(q['a']) if i != q['c']]
        R.shuffle(a)
        p = min(p, len(a))
        a.insert(p, cor)
        item = {'q': q['q'], 'a': a, 'c': p}
        if q.get('img'):
            item['img'] = img(q['img'])
        items.append(item)
    return {'t': ' + '.join(t for t, _ in group), 'q': items}


PAGE = '''<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__</title><style>
body{max-width:820px;margin:0 auto;padding:12px 12px 90px;font-family:"Latin Modern Roman",serif;font-size:16px;line-height:1.45;background:#fafaf7;color:#000}
h1{text-align:center;font-size:21px}h2{font-size:18px}.q{background:#fff;border:1px solid #ddd;border-radius:10px;padding:12px 14px;margin:0 0 12px}.qt{white-space:pre-line;margin:2px 0 8px}
label{display:block;padding:6px 10px;border:1px solid #ccc;border-radius:8px;margin:0 0 6px;cursor:pointer}label.ok{background:#d7f5dc;border-color:#2e9e49}label.bad{background:#fde0e0;border-color:#d33}
img{display:block;width:100%;max-width:520px;margin:6px auto}
.t{display:block;width:100%;text-align:left;font:inherit;background:#fff;color:#000;border:1px solid #ccc;border-radius:10px;padding:10px 12px;margin:0 0 8px;cursor:pointer}.t small{display:block;color:#666}
#bar{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #bbb;padding:10px;text-align:center;display:none}#bar button{font:inherit;padding:8px 16px;margin:0 4px;border:0;border-radius:8px;background:#1f6feb;color:#fff}
#res{border:2px solid #999;border-radius:10px;padding:14px;margin:0 0 14px;text-align:center;font-size:20px;background:#fff6cc}
</style></head><body><h1>TARIX · @tarix_muallimi<br>__TITLE__</h1><div id="main"></div>
<p style="text-align:center"><a href="https://t.me/tarix_muallimi">t.me/tarix_muallimi</a></p>
<div id="bar"><button type="button" onclick="menu()">Mavzular</button><button type="button" id="go"></button></div>
<script>var T=__DATA__;
var L="ABCDEF",M=document.getElementById("main"),bar=document.getElementById("bar"),go=document.getElementById("go");
function h(t,c,x){var e=document.createElement(t);if(c){e.className=c}if(x!==undefined){e.textContent=x}return e}
function menu(){M.innerHTML="";bar.style.display="none";
 T.forEach(function(t,i){var b=h("button","t",(i+1)+". "+t.t);b.type="button";b.appendChild(h("small","",t.q.length+" ta test"));b.onclick=function(){open_(i)};M.appendChild(b)});window.scrollTo(0,0)}
function open_(i){var t=T[i];M.innerHTML="";M.appendChild(h("h2","",t.t));
 t.q.forEach(function(q,n){var d=h("div","q");d.appendChild(h("b","",(n+1)+"."));d.appendChild(h("div","qt",q.q));
  if(q.img){var m=h("img");m.src=q.img;m.alt="rasm";d.appendChild(m)}
  q.a.forEach(function(a,j){var l=h("label"),r=h("input");r.type="radio";r.name="q"+n;r.value=j;l.appendChild(r);l.appendChild(document.createTextNode(" "+L[j]+") "+a));d.appendChild(l)});M.appendChild(d)});
 bar.style.display="block";go.textContent="Natijani ko\\u2018rish";go.onclick=function(){finish(i)};window.scrollTo(0,0)}
function finish(i){var t=T[i],ok=0,none=0,ds=M.getElementsByClassName("q");
 t.q.forEach(function(q,n){var ls=ds[n].getElementsByTagName("label"),sel=-1,j;
  for(j=0;j<ls.length;j++){var r=ls[j].firstChild;if(r.checked){sel=j}r.disabled=true}
  ls[q.c].className="ok";if(sel===q.c){ok++}else if(sel<0){none++}else{ls[sel].className="bad"}});
 var res=h("div","","To\\u2018g\\u2018ri: "+ok+" / "+t.q.length+" ("+Math.round(ok*100/t.q.length)+"%)"+(none?" \\u00b7 javobsiz: "+none:""));res.id="res";M.insertBefore(res,M.firstChild);
 go.textContent="Qayta ishlash";go.onclick=function(){open_(i)};window.scrollTo(0,0)}
menu();</script></body></html>'''

BOOKS = [('5', None, 'tarix', 'Tarix'), ('6', None, 'tarix', 'Qadimgi dunyo tarixi')]
for g in ('7', '8', '9', '10', '11'):
    BOOKS += [(g, 'uz', 'ozbekiston', 'O‘zbekiston tarixi'), (g, 'jahon', 'jahon', 'Jahon tarixi')]


def render(title, tests):
    data = json.dumps(tests, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return PAGE.replace('__TITLE__', title).replace('__DATA__', data)


def alohida(keys):
    """Har mavzuga alohida HTML (barcha savollari bilan), har kitobga bitta zip."""
    one, two = load('questions.json'), load('questions2.json')
    for g, b, slug, name in BOOKS:
        if keys and g + (b or '')[:1] not in keys:
            continue
        topics = one[g]['topics'] if b is None else two[g]['books'][b]['topics']
        d = os.path.join(OUT + '-alohida', f'{g}-sinf-{slug}')
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        counts = []
        for i, t in enumerate(topics, 1):
            qs = [q for q in t['questions'] if ok(q)]
            if not qs:
                print('savolsiz:', g, slug, t['title'])
                continue
            x = test([(t['title'], qs)], f'alohida-{g}-{slug}-{i}', 0)
            page = render(f'{g}-sinf · {name}', [x]).replace('menu();</script>', 'open_(0);</script>') \
                .replace('<button type="button" onclick="menu()">Mavzular</button>', '')
            open(os.path.join(d, f'{i:02d}-mavzu.html'), 'w', encoding='utf-8').write(page)
            counts.append(len(x['q']))
        z = shutil.make_archive(d, 'zip', d)
        print(os.path.basename(z), len(counts), 'fayl', sum(counts), 'savol', min(counts), max(counts), os.path.getsize(z) // 1024, 'KB')


def main():
    one, two = load('questions.json'), load('questions2.json')
    os.makedirs(OUT, exist_ok=True)
    for g, b, slug, name in BOOKS:
        topics = one[g]['topics'] if b is None else two[g]['books'][b]['topics']
        tests = [test(x, f'mavzuhtml-{g}-{slug}-{i}') for i, x in enumerate(groups(topics))]
        page = render(f'{g}-sinf · {name}', tests)
        f = os.path.join(OUT, f'{g}-sinf-{slug}.html')
        open(f, 'w', encoding='utf-8').write(page)
        n = [len(t['q']) for t in tests]
        print(os.path.basename(f), len(tests), 'test', sum(n), 'savol', min(n), max(n), len(page) // 1024, 'KB')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--alohida']:
        alohida(sys.argv[2:])
    else:
        main()
