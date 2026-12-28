#!/usr/bin/env python3
"""Kanalga avtomatik joylash uchun kunlik to‘plamlar: python3 jimi/kanal.py SANA [KUN_SONI]

kanal/SANA/kanal.json (Toshkent vaqti):
  06:00 – kun aforizmi (motivatsion rasm, index.html APH – ilovadagi bilan bir xil)
  08:00 – Zanjir PDF (30 test)
  09:00–13:00, 15:00–19:00 – 10 ta savol: 5 tasi rasmli (09 «Tarixiy shaxsni toping?», 11 va 16 – Mita savoli,
          13 «Tarixiy davlatni toping?», 18 – yana shaxs), 5 tasi (10, 12, 15, 17, 19) nusxa olinadigan matn
  14:00 – Mini sertifikat – nusxa olinadigan matn (10 test + kalit)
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
TIMER = '⏱ Rasmga qarang, o‘zingizga 5 soniya vaqt belgilang, keyin javobingizni izohda yozing 👇'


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
    per = 55  # bir kunda: 30 (zanjir) + 7 (savollar) + 10 (mini) + 5 (matn)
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


FONTS = os.path.join(HERE, 'sertifikat', 'fonts')


def guess_pool(kind):
    """«Tarixiy shaxsni / davlatni aniqlang» savollari (questions.json qz_tshaxs / qz_davlat): [(ta’rif, [to‘g‘ri, xato×3])]."""
    t = json.load(open(os.path.join(ROOT, 'questions.json'), encoding='utf-8'))['sections'][kind]['topics']
    out = []
    for x in t:
        for q in x['questions']:
            o = q.get('a')
            if not isinstance(o, list) or len(o) != 4 or q.get('c') is None:
                continue
            clue = q['q'].split('\n', 1)[-1].strip()
            out.append((clue, [str(o[q['c']])] + [str(v) for i, v in enumerate(o) if i != q['c']]))
    random.Random('kanal-' + kind).shuffle(out)
    return out


def guess_html(kind, clue, opts, no):
    """«Tarixiy shaxsni toping?» / «Tarixiy davlatni toping?» rasmi: qora siluet (yoki toj va qal’a) va «?» belgisi."""
    sh = kind == 'shaxs'
    title = 'TARIXIY SHAXSNI TOPING?' if sh else 'TARIXIY DAVLATNI TOPING?'
    fig = ('<svg viewBox="0 0 400 400" width="400" height="400"><defs><radialGradient id="g" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#ffd76a" stop-opacity=".35"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient></defs>'
           '<circle cx="200" cy="190" r="190" fill="url(#g)"/>'
           + ('<path d="M200 46c-62 0-96 46-96 104 0 40 16 74 40 92l-4 30c-54 12-96 30-112 62-8 18-10 50-10 66h364c0-16-2-48-10-66-16-32-58-50-112-62l-4-30c24-18 40-52 40-92 0-58-34-104-96-104z" fill="#0b0b0f"/>'
              '<ellipse cx="102" cy="168" rx="12" ry="26" fill="#0b0b0f"/><ellipse cx="298" cy="168" rx="12" ry="26" fill="#0b0b0f"/>'
              '<text x="200" y="232" text-anchor="middle" font-family="CZ" font-weight="900" font-size="170" fill="#fff">?</text>' if sh else
              '<g fill="#0b0b0f"><rect x="40" y="240" width="320" height="140"/><path d="M40 240v-22h24v22h24v-22h24v22h24v-22h24v22M240 240v-22h24v22h24v-22h24v22h24v-22h24v22"/><rect x="30" y="150" width="70" height="230"/><path d="M24 150L65 92L106 150Z"/><rect x="300" y="150" width="70" height="230"/><path d="M294 150L335 92L376 150Z"/><rect x="140" y="110" width="120" height="270"/><path d="M140 110v-26h20v26h20v-26h20v26h20v-26h20v26h20v-26h20v26z"/></g>'
              '<path d="M152 72l14-34 20 20 14-30 14 30 20-20 14 34z" fill="#ffd76a" stroke="#0b0b0f" stroke-width="4"/>'
              '<text x="200" y="300" text-anchor="middle" font-family="CZ" font-weight="900" font-size="150" fill="#fff">?</text>')
           + '</svg>')
    size = 46 if len(clue) < 140 else 40 if len(clue) < 220 else 34
    li = ''.join(f'<div class="o"><b>{L}</b>{html.escape(x)}</div>' for L, x in zip('ABCD', opts))
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:CZ;src:url('file://{FONTS}/Cinzel.ttf');font-weight:100 900}}@font-face{{font-family:PF;src:url('file://{FONTS}/PlayfairDisplay.ttf');font-weight:100 900}}
body{{margin:0;width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 30%,{'#f7e2a8,#e7b44c 55%,#a8661a' if sh else '#cfe6ff,#5b8fd6 55%,#1d3b78'});font-family:PF,Georgia,serif;color:#16110a;text-align:center;overflow:hidden}}
.f{{position:fixed;inset:30px;border:6px solid #16110a;border-radius:40px}}
.t{{margin-top:84px;font-family:CZ;font-weight:900;font-size:54px;letter-spacing:2px;color:{'#3a1d05' if sh else '#0b1d40'}}}
.n{{font-size:28px;margin-top:6px;opacity:.75}}.fig{{margin:14px 0 0}}
.c{{margin:8px 90px 0;padding:26px 34px;background:#fffdf5ee;border:4px solid #16110a;border-radius:28px;font-size:{size}px;line-height:1.35;box-shadow:0 8px 0 #16110a}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:34px 90px 0}}.o{{background:#16110a;color:#fff;border-radius:22px;padding:22px 18px;font-size:38px;font-weight:700;display:flex;align-items:center;gap:14px;text-align:left}}
.o b{{flex:none;width:52px;height:52px;border-radius:50%;background:#ffd76a;color:#16110a;display:grid;place-items:center;font-family:CZ;font-size:30px}}
.tm{{position:fixed;top:250px;right:110px;width:120px;height:120px;border-radius:50%;background:#c0262d;color:#fff;border:6px solid #16110a;display:grid;place-items:center;font-family:CZ;font-weight:900;line-height:1;box-shadow:0 6px 0 #16110a}}.tm i{{font-style:normal;font-size:58px}}.tm small{{font-size:20px;font-family:PF;margin-top:-26px}}
.b{{position:fixed;bottom:58px;left:0;right:0;font-size:32px;font-weight:700}}
</style><div class="f"></div><div class="tm"><i>5</i><small>soniya</small></div><div class="t">{title}</div><div class="n">{no}</div><div class="fig">{fig}</div>
<div class="c">{html.escape(clue)}</div><div class="g">{li}</div><div class="b">⏱ 5 soniyada toping · javobni izohda yozing 👇 · @tarix_muallimi</div>'''


def text_q(no, g, q, opts, head='❓ SAVOL'):
    return '\n'.join([f'{head} {no}', f'#tarix #{g.replace("-", "_")}', '', q, ''] + [f'{L}) {x}' for L, x in zip('ABCD', opts)]
                     + ['', 'Javobingizni izohda yozing 👇', '', SIGN])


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

    # 06:00 – aforizm
    text, who = aph[(day - dt.date(1970, 1, 1)).days % len(aph)]
    hp = os.path.join(tmp, 'a.html'); open(hp, 'w', encoding='utf-8').write(aphorism_html(text, who, day))
    shots.append([hp, os.path.join(out, 'aforizm.jpg')])
    posts.append({'at': '06:00', 'type': 'photo', 'file': 'aforizm.jpg',
                  'caption': f'🌅 Xayrli tong!\n\n📜 Kun aforizmi:\n“{text}” ({who})\n\n'
                             f'💪 Bugun ham bilim sari yana bir qadam tashlaymiz!\n\n@tarix_muallimi'})

    # 08:00 – Zanjir
    zn = next((k for k, v in ZAN.items() if v[0] == d), None)
    pdf = zanjir_run(zn, None, tmp) if zn else zanjir_run(n, {'sana': d, 'qs': as_zanjir(pick(pool, no, 0, 30))}, tmp)
    zn = zn or n
    shutil.copy(pdf, os.path.join(out, f'Zanjir-{zn}.pdf'))
    posts.append({'at': '08:00', 'type': 'document', 'file': f'Zanjir-{zn}.pdf',
                  'caption': f'🔗 ZANJIR № {zn} · {day:%d.%m.%Y}\n\n30 ta test · 5–11-sinf · yangilangan darsliklar asosida\n'
                             f'Javoblarni yozib boring va oxirgi sahifadagi kalit bilan tekshiring ✅\n\n{SIGN}'})

    # 10 ta savol: 5 tasi rasmli, 5 tasi nusxa olinadigan matn
    items = dict(MITA).get(d) or []
    auto = []
    for i, (g, topic, q, c, w, e) in enumerate(pick(pool, no, 30, 7)):
        o = [c] + w; random.Random(f'kanal-{d}-{i}').shuffle(o)
        auto.append(('tarix', f'{g}-sinf · Tarix', q[:-1] + '❓', o, o.index(c), e))
    items = (list(items) + auto)[:7]
    qno = lambda k: f'№ {no * 10 + k} · {day:%d.%m.%Y}'
    js = [{'tag': it[0], 't': it[1], 'q': it[2], 'a': it[3], 'no': qno(k), 'file': f'{k:02d}.jpg'} for k, it in ((3, items[0]), (7, items[1]))]
    jp = os.path.join(tmp, 'm.json'); json.dump(js, open(jp, 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(HERE, 'mita', 'render.js'), jp, out], check=True)
    cap5 = lambda it: caption(it).replace('Javobingizni izohda qoldiring 👇', TIMER)
    posts.append({'at': '11:00', 'type': 'photo', 'file': '03.jpg', 'caption': cap5(items[0])})
    posts.append({'at': '16:00', 'type': 'photo', 'file': '07.jpg', 'caption': cap5(items[1])})
    SH, DV = guess_pool('qz_tshaxs'), guess_pool('qz_davlat')
    for k, at, kind, (clue, ans) in ((1, '09:00', 'shaxs', SH[(no * 2) % len(SH)]), (5, '13:00', 'davlat', DV[no % len(DV)]),
                                     (9, '18:00', 'shaxs', SH[(no * 2 + 1) % len(SH)])):
        o = list(ans); random.Random(f'guess-{d}-{k}').shuffle(o)
        hp = os.path.join(tmp, f'g{k}.html'); open(hp, 'w', encoding='utf-8').write(guess_html(kind, clue, o, qno(k)))
        shots.append([hp, os.path.join(out, f'{k:02d}.jpg')])
        head = '🕵️ TARIXIY SHAXSNI TOPING?' if kind == 'shaxs' else '🏰 TARIXIY DAVLATNI TOPING?'
        emo = ('🔥', '❤️‍🔥', '❤️', '⚡️')
        posts.append({'at': at, 'type': 'photo', 'file': f'{k:02d}.jpg',
                      'caption': f'{head}\n\n{clue}\n\n' + '\n'.join(f'{emo[j]} {x}' for j, x in enumerate(o))
                                 + f'\n\n{TIMER}\n\n{SIGN}'})
    tx = []
    for k, at, it in zip((2, 4, 6, 8, 10), ('10:00', '12:00', '15:00', '17:00', '19:00'), items[2:7]):
        body = text_q(qno(k), it[1].split(' ·')[0] if '·' in it[1] else it[1], it[2], it[3])
        tx.append(body); posts.append({'at': at, 'type': 'text', 'file': f'{k:02d}.txt', 'text': body})
        open(os.path.join(out, f'{k:02d}.txt'), 'w', encoding='utf-8').write(body + '\n')

    # 14:00 – mini sertifikat (nusxa olinadigan matn)
    lines = [f'🎓 MINI SERTIFIKAT № {n} · {day:%d.%m.%Y}', '10 ta test · 5–11-sinf · nusxa olib ishlating', '']
    key = []
    for i, (g, _, q, c, w, _e) in enumerate(sorted(pick(pool, no, 40, 10), key=lambda x: x[0]), 1):
        o = [c] + w; random.Random(f'mini-{d}-{i}').shuffle(o)
        lines += [f'{i}. {q} ({g}-sinf)'] + [f'{L}) {x}' for L, x in zip('ABCD', o)] + ['']
        key.append(f'{i}-{"ABCD"[o.index(c)]}')
    lines += ['🔑 Kalit: ' + ', '.join(key), '', SIGN]
    body = '\n'.join(lines)
    assert len(body) <= 4096, len(body)
    open(os.path.join(out, 'mini.txt'), 'w', encoding='utf-8').write(body + '\n')
    posts.append({'at': '14:00', 'type': 'text', 'file': 'mini.txt', 'text': body})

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
