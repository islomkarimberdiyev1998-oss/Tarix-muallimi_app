// Instagram uchun «Tarix testi» kartochkalari (1080×1080 PNG) + post matni.
//   node jimi/insta/cards.js            → 1-kun, 5 ta savol
//   node jimi/insta/cards.js 3 7        → 3-kun, 7 ta savol
// Savollar questions.json va questions2.json dan olinadi; tartib qat'iy (seed),
// har kun keyingi savollar olinadi — takrorlanmaydi. Natija: jimi/insta/out/kun-N/
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const REPO = path.resolve(__dirname, '..', '..');
const BOT = 't.me/Tarixustoz_bot';
const day = +(process.argv[2] || 1), N = +(process.argv[3] || 5);

// --- deterministik tasodif
function rng(seed) { let h = 1779033703 ^ seed.length; for (const ch of seed) h = Math.imul(h ^ ch.charCodeAt(0), 3432918353), h = h << 13 | h >>> 19;
  return () => { h = Math.imul(h ^ h >>> 16, 2246822507); h = Math.imul(h ^ h >>> 13, 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; }; }
const shuffle = (a, r) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

// --- savollar hovuzi
const BOOK = { jahon: 'Jahon tarixi', uz: 'O‘zbekiston tarixi' };
const pool = [];
function take(topics, label) {
  for (const t of topics || []) for (const q of t.questions || []) {
    if (q.img || !Array.isArray(q.a) || q.a.length !== 4 || typeof q.c !== 'number') continue;
    if (q.q.includes('\n') || q.q.length > 200 || q.q.length < 15) continue;
    if (q.a.some(x => String(x).length > 70)) continue;
    if (/rasm|xarita|diagramma|jadval|quyidagi/i.test(q.q)) continue;
    pool.push({ q: q.q, a: q.a.map(x => { x = String(x); return x[0].toUpperCase() + x.slice(1); }), c: q.c, e: q.e || '', topic: t.title, label });
  }
}
for (const f of ['questions.json', 'questions2.json']) {
  const S = JSON.parse(fs.readFileSync(path.join(REPO, f), 'utf8')).sections;
  for (const sec of ['eski', 'yangi']) for (const [g, G] of Object.entries(S[sec]?.grades || {})) {
    if (G.books) for (const [b, B] of Object.entries(G.books)) take(B.topics, `${g}-sinf · ${BOOK[b] || b}`);
    else take(G.topics, `${g}-sinf`);
  }
}
const seen = new Set(), uniq = pool.filter(p => !seen.has(p.q) && seen.add(p.q));
const order = shuffle(uniq, rng('tarix-insta'));
const pick = order.slice((day - 1) * N, day * N);
if (!pick.length) { console.log('Savollar tugadi'); process.exit(); }

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const L = 'ABCD';
const CSS = `*{margin:0;box-sizing:border-box}body{width:1080px;height:1080px;font-family:Inter,sans-serif;color:#f4ead2;
background:radial-gradient(circle at 80% 10%,#3a2f5c 0,#1b1730 45%,#100d1d 100%);padding:70px 76px;display:flex;flex-direction:column}
.fr{position:fixed;inset:22px;border:3px solid #c9a24a;border-radius:28px;pointer-events:none}.fr:after{content:"";position:absolute;inset:10px;border:1px solid #c9a24a66;border-radius:20px}
.top{display:flex;justify-content:space-between;align-items:center;font-size:30px;color:#e6c46a;font-weight:600;letter-spacing:.5px}
.tag{background:#c9a24a;color:#1b1730;padding:10px 24px;border-radius:40px;font-weight:800;font-size:28px}
.lab{margin-top:30px;font-size:26px;color:#b9aed6}.q{margin:24px 0 36px;font-family:Caladea,'DejaVu Serif',serif;font-weight:700;line-height:1.22}
.o{display:flex;align-items:center;gap:26px;background:#ffffff10;border:2px solid #ffffff22;border-radius:22px;padding:20px 28px;margin-bottom:20px;font-size:34px;line-height:1.2}
.o b{flex:none;width:58px;height:58px;border-radius:50%;background:#c9a24a;color:#1b1730;display:grid;place-items:center;font-size:30px}
.o.ok{background:#2f8f5b44;border-color:#5fd18e}.o.ok b{background:#5fd18e}.o.no{opacity:.45}
.e{font-size:28px;color:#e8dcc0;line-height:1.3;background:#c9a24a1f;border-left:6px solid #c9a24a;padding:16px 22px;border-radius:10px}
.ft{margin-top:auto;padding-top:18px;display:flex;justify-content:space-between;font-size:28px;color:#b9aed6}.ft span:last-child{color:#e6c46a;font-weight:700}`;
function html(p, opts, ans, showAns) {
  const fs_ = p.q.length > 140 ? 46 : p.q.length > 90 ? 52 : 58;
  const o = opts.map((x, i) => `<div class="o${showAns ? (i === ans ? ' ok' : ' no') : ''}"><b>${L[i]}</b><span>${esc(x)}</span></div>`).join('');
  const e = showAns && p.e && p.e.length < 220 ? `<div class="e">${esc(p.e)}</div>` : '';
  return `<!doctype html><meta charset="utf-8"><style>${CSS}</style><div class="fr"></div>
<div class="top"><span>🏛 Tarix muallim</span><span class="tag">${showAns ? 'JAVOB' : 'TARIX TESTI'}</span></div>
<div class="lab">${esc(p.label)} · ${esc(p.topic.replace(/^\d+[-–]?(§|mavzu)\.?\s*/, ''))}</div>
<div class="q" style="font-size:${fs_}px">${esc(p.q)}</div>${o}${e}
<div class="ft"><span>${showAns ? 'Yana testlar — botda 👉' : 'Javobingizni izohda yozing 👇'}</span><span>${BOT}</span></div>`;
}

(async () => {
  const out = path.join(__dirname, 'out', `kun-${day}`); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1080 } });
  const txt = [];
  for (const [k, p] of pick.entries()) {
    const r = rng(p.q), idx = shuffle([0, 1, 2, 3], r), opts = idx.map(i => p.a[i]), ans = idx.indexOf(p.c);
    const n = String((day - 1) * N + k + 1).padStart(3, '0');
    for (const [suf, sa] of [['savol', false], ['javob', true]]) {
      await pg.setContent(html(p, opts, ans, sa)); await pg.evaluate(() => document.fonts.ready);
      // matn sig‘masa, savol shriftini kichraytiramiz
      await pg.evaluate(() => { const q = document.querySelector('.q'); let s = parseFloat(q.style.fontSize);
        while (document.body.scrollHeight > 1080 && s > 30) { s -= 2; q.style.fontSize = s + 'px'; } });
      await pg.screenshot({ path: path.join(out, `${n}-${suf}.png`) });
    }
    txt.push(`=== ${n} ===\n🏛 Tarix testi | ${p.label}\n\n${p.q}\n\n${opts.map((x, i) => `${L[i]}) ${x}`).join('\n')}\n\n` +
      `Javobingizni izohda yozing 👇 To‘g‘ri javob — keyingi slaydda.\n20 000 dan ortiq test: ${BOT}\n\n` +
      `#tarix #tarixtest #tarixmuallim #oʻzbekistontarixi #jahontarixi #test #attestatsiya #olimpiada #maktab #dtm\n` +
      `[Kalit: ${L[ans]}]\n`);
  }
  fs.writeFileSync(path.join(out, 'matnlar.txt'), txt.join('\n'));
  await b.close();
  console.log(`${pick.length} ta kartochka → ${path.relative(REPO, out)} (hovuz: ${order.length} savol)`);
})();
