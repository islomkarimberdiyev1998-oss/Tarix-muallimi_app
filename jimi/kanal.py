#!/usr/bin/env python3
"""Kanalga avtomatik joylash uchun kunlik to‘plamlar: python3 jimi/kanal.py SANA [KUN_SONI]

kanal/SANA/kanal.json (Toshkent vaqti):
  07:00 – kun aforizmi (rasm, index.html APH – ilovadagi bilan bir xil)
  08:00 – Zanjir PDF (30 test)
  09:00–13:00, 15:00–19:00 – 10 ta rasmli savol (Mita)
  14:00 – Mini sertifikat PDF (10 test)
  20:00 – nusxa olinadigan matnli test (5 savol)
Qo‘lda yozilgan kunlar (mita_data.DAYS, zanjir_data.DAYS) bo‘lsa – o‘shalar, bo‘lmasa savollar bankidan
(yangi darsliklar) barqaror tanlanadi. Server (bot/server.py, kanal_tick) GitHub’dan o‘qib kanalga yuboradi.
"""
import datetime as dt, html, json, os, random, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'mita')); sys.path.insert(0, os.path.join(HERE, 'zanjir'))
from mita import caption  # noqa: E402
from mita_data import DAYS as MITA  # noqa: E402
from zanjir_data import DAYS as ZAN  # noqa: E402

KEEP = 7
BASE = dt.date(2026, 12, 15)  # Zanjir № 1
SIGN = '#mini_sertifikat_time\n@tarix_muallimi'


def bank():
    """[(sinf, mavzu, savol, to‘g‘ri, [xato×3], izoh)] – sodda (bir qatorli, rasmsiz) savollar."""
    a = json.load(open(os.path.join(ROOT, 'questions.json'), encoding='utf-8'))['sections']['yangi']['grades']
    b = json.load(open(os.path.join(ROOT, 'questions2.json'), encoding='utf-8'))['sections']['yangi']['grades']
    topics = [(g, t) for g in ('5', '6') for t in a[g]['topics']] + \
             [(g, t) for g in ('7', '8', '9', '10', '11') for k in b[g]['books'].values() for t in k['topics']]
    out, seen = [], set()
    for g, t in topics:
        name = re.sub(r'^[\d\s–-]+-(?:§|mavzu|mavzular)\.\s*', '', t['title'])
        for q in t['questions']:
            o = q.get('a')
            if not isinstance(o, list) or len(o) != 4 or q.get('c') is None or q.get('img') or 'w' in q:
                continue
            s, c = q['q'].strip(), str(o[q['c']])
            if '\n' in s or not s.endswith('?') or len(s) > 140 or s in seen or max(len(str(x)) for x in o) > 40 \
                    or len({str(x) for x in o}) != 4 or re.search(r'qaysi biri|ushbu|yuqorida|quyida', s, re.I):
                continue
            seen.add(s)
            out.append((int(g), name, s, c, [str(x) for i, x in enumerate(o) if i != q['c']], q.get('e', '')))
    random.Random('kanal-bank').shuffle(out)
    return out


def pick(pool, day_no, start, n):
    """Kun va ish turiga qarab bankning alohida bo‘lagi – kunlar orasida takrorlanmaydi."""
    per = 55  # bir kunda: 30 (zanjir) + 10 (rasm) + 10 (mini) + 5 (matn)
    return [pool[(day_no * per + start + i) % len(pool)] for i in range(n)]


def aphorisms():
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    block = s[s.index('const APH=['):]
    block = block[:block.index(']];') + 1]
    return [json.loads(x) for x in re.findall(r'^(\[".*"\])', block, re.M)]


def aphorism_html(text, who, day):
    logo = open(os.path.join(ROOT, 'img/logo.svg'), encoding='utf-8').read()
    size = 74 if len(text) < 80 else 60 if len(text) < 140 else 50
    return f'''<!doctype html><meta charset="utf-8"><style>
body{{margin:0;width:1080px;height:1350px;background:linear-gradient(160deg,#0f1d44,#24306b 60%,#5a2a5e);color:#fff;font-family:Georgia,'DejaVu Serif',serif;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center}}
.f{{position:fixed;inset:36px;border:3px solid #ffc93c;border-radius:36px}}.f2{{position:fixed;inset:52px;border:1px solid rgba(255,201,60,.5);border-radius:24px}}
.t{{margin-top:130px;font-size:40px;letter-spacing:8px;color:#ffc93c}}.d{{font-size:30px;color:#c9d2f5;margin-top:14px}}
.q{{padding:0 110px;font-size:{size}px;line-height:1.38;text-wrap:balance}}.m{{font-size:190px;line-height:.6;color:#ffc93c}}
.w{{font-size:38px;color:#ffc93c;margin-top:44px;font-style:italic}}.b{{margin-bottom:100px;display:flex;align-items:center;gap:20px;font-size:32px}}.b svg{{width:90px;height:90px}}
</style><div class="f"></div><div class="f2"></div><div><div class="t">KUN AFORIZMI</div><div class="d">{day:%d.%m.%Y}</div></div>
<div class="q"><div class="m">“</div>{html.escape(text)}<div class="w">— {html.escape(who)}</div></div><div class="b">{logo}<span>@tarix_muallimi</span></div>'''


def zanjir_run(n, auto, tmp):
    env = dict(os.environ)
    fayl = f'Zanjir-{n}'
    if auto:
        jp = os.path.join(tmp, 'z.json'); json.dump(auto, open(jp, 'w'), ensure_ascii=False)
        env['ZANJIR_JSON'], fayl = jp, auto.get('fayl', fayl)
    subprocess.run([sys.executable, os.path.join(HERE, 'zanjir', 'zanjir.py'), str(n)], check=True, env=env, stdout=subprocess.DEVNULL)
    return os.path.join(ROOT, 'mita_out', 'zanjir', fayl + '.pdf')


def as_zanjir(qs):
    return [['oddiy', g, q, [c] + w] for g, _, q, c, w, _ in sorted(qs, key=lambda x: x[0])]


def build(day, pool, aph, tmp):
    d = day.isoformat(); no = (day - BASE).days; n = no + 1
    out = os.path.join(ROOT, 'kanal', d); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    posts, shots = [], []

    # 07:00 – aforizm
    text, who = aph[(day - dt.date(1970, 1, 1)).days % len(aph)]
    hp = os.path.join(tmp, 'a.html'); open(hp, 'w', encoding='utf-8').write(aphorism_html(text, who, day))
    shots.append([hp, os.path.join(out, 'aforizm.jpg')])
    posts.append({'at': '07:00', 'type': 'photo', 'file': 'aforizm.jpg',
                  'caption': f'🌅 Xayrli tong!\n\n📜 Kun aforizmi:\n“{text}” ({who})\n\n@tarix_muallimi'})

    # 08:00 – Zanjir
    zn = next((k for k, v in ZAN.items() if v[0] == d), None)
    pdf = zanjir_run(zn, None, tmp) if zn else zanjir_run(n, {'sana': d, 'qs': as_zanjir(pick(pool, no, 0, 30))}, tmp)
    zn = zn or n
    shutil.copy(pdf, os.path.join(out, f'Zanjir-{zn}.pdf'))
    posts.append({'at': '08:00', 'type': 'document', 'file': f'Zanjir-{zn}.pdf',
                  'caption': f'🔗 ZANJIR № {zn} · {day:%d.%m.%Y}\n\n30 ta test · 5–11-sinf · yangilangan darsliklar asosida\n'
                             f'Javoblarni yozib boring va oxirgi sahifadagi kalit bilan tekshiring ✅\n\n{SIGN}'})

    # rasmli savollar
    items = dict(MITA).get(d)
    if not items:
        items = []
        for i, (g, topic, q, c, w, e) in enumerate(pick(pool, no, 30, 10)):
            o = [c] + w; random.Random(f'kanal-{d}-{i}').shuffle(o)
            items.append(('tarix', f'{g}-sinf · Tarix', q[:-1] + '❓', o, o.index(c), e))
    js = [{'tag': it[0], 't': it[1], 'q': it[2], 'a': it[3], 'no': f'№ {no * 10 + i + 1} · {day:%d.%m.%Y}', 'file': f'{i + 1:02d}.jpg'}
          for i, it in enumerate(items)]
    jp = os.path.join(tmp, 'm.json'); json.dump(js, open(jp, 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(HERE, 'mita', 'render.js'), jp, out], check=True)
    for i, (it, h) in enumerate(zip(items, (9, 10, 11, 12, 13, 15, 16, 17, 18, 19))):
        posts.append({'at': f'{h:02d}:00', 'type': 'photo', 'file': f'{i + 1:02d}.jpg', 'caption': caption(it)})

    # 14:00 – mini sertifikat
    mini = {'sana': d, 'qs': as_zanjir(pick(pool, no, 40, 10)), 'soni': 10, 'nom': 'MINI SERTIFIKAT', 'fayl': f'Mini-sertifikat-{n}'}
    shutil.copy(zanjir_run(n, mini, tmp), os.path.join(out, f'Mini-sertifikat-{n}.pdf'))
    posts.append({'at': '14:00', 'type': 'document', 'file': f'Mini-sertifikat-{n}.pdf',
                  'caption': f'🎓 MINI SERTIFIKAT № {n} · {day:%d.%m.%Y}\n\n10 ta test · kalit oxirgi sahifada\n\n{SIGN}'})

    # 20:00 – nusxa olinadigan matnli test
    lines = [f'📝 KUN TESTI · {day:%d.%m.%Y}', '(nusxa olib, guruhingizda ishlatishingiz mumkin)', '']
    for i, (g, _, q, c, w, _e) in enumerate(pick(pool, no, 50, 5), 1):
        o = [c] + w; random.Random(f'matn-{d}-{i}').shuffle(o)
        lines += [f'{i}. {q} ({g}-sinf)'] + [f'{L}) {x}' for L, x in zip('ABCD', o)] + ['']
    lines += ['Javoblaringizni izohda yozing 👇 (masalan: 1-A, 2-C …)', '', SIGN]
    body = '\n'.join(lines)
    open(os.path.join(out, 'test.txt'), 'w', encoding='utf-8').write(body + '\n')
    posts.append({'at': '20:00', 'type': 'text', 'file': 'test.txt', 'text': body})

    posts.sort(key=lambda p: p['at'])
    json.dump({'day': d, 'posts': posts}, open(os.path.join(out, 'kanal.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return shots, len(posts)


def main():
    first = dt.date.fromisoformat(sys.argv[1])
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    pool, aph = bank(), aphorisms()
    assert len(aph) > 50, len(aph)
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(count):
            shots, k = build(first + dt.timedelta(i), pool, aph, tmp)
            js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});for(const [h,o] of " + \
                 json.dumps(shots) + "){await p.goto('file://'+h);await p.screenshot({path:o,type:'jpeg',quality:90})}await b.close()})()"
            subprocess.run(['node', '-e', js], check=True)
            print(first + dt.timedelta(i), k, 'ta post')
    base = os.path.join(ROOT, 'kanal')  # faqat haqiqatan eskirganlari o‘chadi (kelasi kunlar qoladi)
    old = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5)).date() - dt.timedelta(KEEP)
    for x in os.listdir(base):
        if os.path.isdir(os.path.join(base, x)) and x < old.isoformat():
            shutil.rmtree(os.path.join(base, x))
    print('bankda', len(pool), 'savol')


if __name__ == '__main__':
    main()
