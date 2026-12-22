// Shashka («Qiziqarli tarix»): 64 katakli rus shashkasi qoidalari va kompyuter raqib.
// shaxmat.js kabi ikki joyda ishlaydi: sahifada (window.Shash) va Web Worker ichida.
// Kataklar 0x88 (a1=0, h8=119). Donalar: 1 oddiy, 2 damka; oq +, qora −. Yurish: {p:[kataklar], c:[urilganlar], k:damka bo‘ldimi}
(function (G) {
  'use strict';
  const D = [15, 17, -15, -17], MATE = 30000;
  const nm = s => 'abcdefgh'[s & 7] + ((s >> 4) + 1), sq = s => (s.charCodeAt(0) - 97) + ((+s[1] - 1) << 4), uci = m => m.p.map(nm).join('');
  const SQ = []; for (let s = 0; s < 120; s++) if (!(s & 136) && !((s >> 4) + s & 1)) SQ.push(s);
  let sd = 0x3A7C15F; const r32 = () => { sd ^= sd << 13; sd ^= sd >>> 17; sd ^= sd << 5; return sd | 0 };
  const Z1 = [], Z2 = []; for (let i = 0; i < 5 * 128; i++) { Z1.push(r32()); Z2.push(r32()) } const ZS = r32(), ZS2 = r32();

  class Pos {
    constructor(f) { // f: {w:'c3 Kd4', b:'…', t:1} – sinov holatlari uchun
      this.b = new Int8Array(128); this.t = 1; this.h = 0; this.k1 = 0; this.k2 = 0; this.keys = []; this.st = [];
      if (f) { for (const [l, c] of [[f.w, 1], [f.b, -1]]) for (const x of (l || '').split(' ').filter(Boolean)) this.b[sq(x.slice(-2))] = x[0] === 'K' ? 2 * c : c; this.t = f.t || 1 }
      else for (const s of SQ) { const r = s >> 4; if (r < 3) this.b[s] = 1; else if (r > 4) this.b[s] = -1 }
      for (const s of SQ) if (this.b[s]) this.x(s, this.b[s]); if (this.t < 0) { this.k1 ^= ZS; this.k2 ^= ZS2 } this.keys.push(this.key());
    }
    x(s, p) { const i = (p + 2) * 128 + s; this.k1 ^= Z1[i]; this.k2 ^= Z2[i] }
    key() { return (this.k1 >>> 0) + (this.k2 >>> 11) * 4294967296 }
    // s katagidagi donadan urish davomlari: [yo‘nalish, urilgan katak, tushish kataklari]
    jumps(s, king, cap) {
      const b = this.b, t = this.t, o = [];
      for (const d of D) {
        let e = s + d; if (king) while (!(e & 136) && !b[e]) e += d;
        if (e & 136 || b[e] * t >= 0 || cap.includes(e)) continue;
        let l = e + d; const L = []; while (!(l & 136) && !b[l]) { L.push(l); if (!king) break; l += d } if (L.length) o.push([e, L]);
      } return o;
    }
    caps(s, king, path, cap, out) {
      const J = this.jumps(s, king, cap), last = this.t > 0 ? 7 : 0;
      if (!J.length) { if (cap.length) out.push({ p: path, c: cap, k: king }); return }
      for (const [e, L] of J) {
        const c2 = cap.concat(e); // damka davom eta oladigan katakka tushishi shart
        const go = king ? L.filter(l => this.jumps(l, true, c2).length) : L;
        for (const l of go.length ? go : L) this.caps(l, king || l >> 4 === last, path.concat(l), c2, out);
      }
    }
    any(t) { const b = this.b, o = this.t; this.t = t; let r = false; for (const s of SQ) if (b[s] * t > 0 && this.jumps(s, b[s] * t === 2, []).length) { r = true; break } this.t = o; return r }
    legal() {
      const b = this.b, t = this.t, o = [];
      for (const s of SQ) { const p = b[s] * t; if (p > 0) { const v = b[s]; b[s] = 0; this.caps(s, p === 2, [s], [], o); b[s] = v } } if (o.length) return o;
      for (const s of SQ) {
        const p = b[s] * t; if (p <= 0) continue;
        if (p === 1) { for (const d of [15, 17]) { const e = s + d * t; if (!(e & 136) && !b[e]) o.push({ p: [s, e], c: [], k: e >> 4 === (t > 0 ? 7 : 0) }) } }
        else for (const d of D) { let e = s + d; while (!(e & 136) && !b[e]) { o.push({ p: [s, e], c: [], k: true }); e += d } }
      } return o;
    }
    make(m) {
      const b = this.b, f = m.p[0], e = m.p[m.p.length - 1], v = b[f], n = m.k ? 2 * this.t : v; this.st.push([m, v, m.c.map(s => b[s]), this.h, this.k1, this.k2]);
      b[f] = 0; this.x(f, v); for (const s of m.c) { this.x(s, b[s]); b[s] = 0 } b[e] = n; this.x(e, n);
      this.h = m.c.length || v === this.t ? 0 : this.h + 1; this.t = -this.t; this.k1 ^= ZS; this.k2 ^= ZS2; this.keys.push(this.key()); return true;
    }
    undo() { const [m, v, c, h, k1, k2] = this.st.pop(), b = this.b; this.keys.pop(); b[m.p[m.p.length - 1]] = 0; b[m.p[0]] = v; m.c.forEach((s, i) => { b[s] = c[i] }); this.h = h; this.k1 = k1; this.k2 = k2; this.t = -this.t }
    rep() { let n = 0; const k = this.keys, l = k.length - 1; for (let i = l - 2; i >= 0 && l - i <= this.h; i -= 2) if (k[i] === k[l]) n++; return n }
    // null – davom etadi; block – yurish yo‘q (yuradigan tomon yutqazdi); rep – uch marta takrorlandi; kings – 15 yurish faqat damkalar
    status() { if (!this.legal().length) return 'block'; if (this.rep() >= 2) return 'rep'; return this.h >= 30 ? 'kings' : null }
    can() { return true } chk() { return false }
    play(u) { const m = this.legal().find(x => uci(x) === u); return m ? this.make(m) : false }
    ev() {
      const b = this.b; let v = 0, wm = 0, bm = 0, wk = 0, bk = 0;
      for (const s of SQ) {
        const p = b[s]; if (!p) continue; const f = s & 7, r = s >> 4, c = f > 1 && f < 6 ? 4 : 0;
        if (p === 1) { wm++; v += 100 + r * r + c * (r > 2 ? 2 : 1) + (r === 0 && f > 1 ? 9 : 0); const a = s - 15, z = s - 17; if (!(a & 136) && b[a] > 0 || !(z & 136) && b[z] > 0) v += 3 }
        else if (p === -1) { const q = 7 - r; bm++; v -= 100 + q * q + c * (q > 2 ? 2 : 1) + (q === 0 && f < 6 ? 9 : 0); const a = s + 15, z = s + 17; if (!(a & 136) && b[a] < 0 || !(z & 136) && b[z] < 0) v -= 3 }
        else { const k = 310 + c * 2 + (f === r ? 14 : 0); if (p > 0) { wk++; v += k } else { bk++; v -= k } }
      }
      const W = wm + wk * 3, B = bm + bk * 3; if (W !== B) v += (W > B ? 1 : -1) * Math.max(0, 24 - W - B) * 2; // ustunlikda soddalashtirish
      return v * this.t + 3;
    }
  }

  const TN = 1 << 18, tk = new Float64Array(TN), tm = new Array(TN), ts = new Int16Array(TN), td = new Int8Array(TN), tf = new Int8Array(TN);
  let nodes = 0, stopAt = 0, STOP = false, hist = new Int32Array(1 << 14); const now = () => Date.now();
  function ab(p, d, a, z, ply) {
    if (!(++nodes & 511) && now() > stopAt) STOP = true; if (STOP) return 0;
    if (ply && (p.h >= 30 || p.rep())) return 0;
    if (d <= 0 && (ply > 50 || !p.any(p.t))) return p.ev(); // urish bor joyda baholanmaydi
    const key = p.key(), i = (p.k1 >>> 0) & TN - 1, dd = Math.max(d, 0); let hm = '';
    if (tk[i] === key) { hm = tm[i]; if (ply && td[i] >= dd) { let v = ts[i]; if (v > MATE - 300) v -= ply; else if (v < 300 - MATE) v += ply; if (tf[i] === 0 || tf[i] === 1 && v >= z || tf[i] === 2 && v <= a) return v } }
    const l = p.legal(); if (!l.length) return ply - MATE;
    if (l.length > 1) { for (const m of l) m.s = uci(m) === hm ? 1e9 : m.c.length * 1e7 + (m.k ? 1e4 : 0) + hist[m.p[0] << 7 | m.p[m.p.length - 1]]; l.sort((x, y) => y.s - x.s) } else if (ply && ply < 40) d++;
    let best = -MATE * 2, bm = '', a0 = a, n = 0;
    for (const m of l) {
      p.make(m); n++; let v; if (n === 1) v = -ab(p, d - 1, -z, -a, ply + 1); else { v = -ab(p, d - 1 - (n > 4 && d > 3 && !m.c.length ? 1 : 0), -a - 1, -a, ply + 1); if (v > a) v = -ab(p, d - 1, -z, -a, ply + 1) } p.undo(); if (STOP) return 0;
      if (v > best) { best = v; bm = m; if (v > a) a = v; if (a >= z) { if (!m.c.length) hist[m.p[0] << 7 | m.p[m.p.length - 1]] += d * d; break } }
    }
    let sv = best; if (sv > MATE - 300) sv += ply; else if (sv < 300 - MATE) sv -= ply;
    tk[i] = key; tm[i] = uci(bm); ts[i] = sv; td[i] = dd; tf[i] = best >= z ? 1 : best > a0 ? 0 : 2; return best;
  }
  const gauss = () => Math.random() + Math.random() + Math.random() - 1.5;
  function noisy(p, d, amp, rnd) {
    const l = p.legal(); if (Math.random() < rnd) return { m: l[Math.random() * l.length | 0], v: p.ev() }; let bm = l[0], bv = -1e9, rv = 0;
    for (const m of l) { p.make(m); const s = p.status(), v = s === 'block' ? MATE : s ? 0 : -ab(p, d - 1, -MATE * 2, MATE * 2, 1); p.undo(); if (STOP) break; const w = v + gauss() * amp; if (w > bv) { bv = w; bm = m; rv = v } } return { m: bm, v: rv };
  }
  // lv: 1 – oson, 2 – o‘rta, 3 – qiyin; ms – yurish uchun vaqt. Natija: {u:'c3d4', v: baho}
  function think(moves, lv, ms, f) {
    const p = new Pos(f); for (const u of moves) if (!p.play(u)) return null; const l = p.legal(); if (!l.length) return null;
    if (l.length === 1) return { u: uci(l[0]), v: p.ev() };
    nodes = 0; STOP = false; stopAt = now() + ms; hist.fill(0); let r;
    if (lv === 1) r = noisy(p, 1, 90, .15); else if (lv === 2) r = noisy(p, 4, 22, 0); else if (moves.length < 4 && !f) r = noisy(p, 5, 14, 0);
    else { r = { m: l[0], v: 0 }; const t0 = now(); for (let d = 2; d < 60; d++) { const v = ab(p, d, -MATE * 2, MATE * 2, 0); if (STOP) break; const i = (p.k1 >>> 0) & TN - 1, m = tk[i] === p.key() && l.find(x => uci(x) === tm[i]); if (m) r = { m, v, d }; if (Math.abs(v) > MATE - 300 || now() - t0 > ms * .55) break } }
    return { u: uci(r.m), v: r.v, d: r.d };
  }
  function score(moves) { const p = new Pos(); for (const u of moves) p.play(u); nodes = 0; STOP = false; stopAt = now() + 400; return ab(p, 5, -MATE * 2, MATE * 2, 0) }
  function perft(p, d) { const l = p.legal(); if (d === 1) return l.length; let n = 0; for (const m of l) { p.make(m); n += perft(p, d - 1); p.undo() } return n }

  const Shash = { Pos, think, score, perft, uci, sq, nm };
  if (typeof module !== 'undefined' && module.exports) module.exports = Shash;
  else if (typeof document === 'undefined') G.onmessage = e => { const d = e.data; let r = null; try { r = think(d.moves, d.lv, d.ms) } catch (x) {} G.postMessage({ id: d.id, r }) };
  else G.Shash = Shash;
})(typeof self !== 'undefined' ? self : this);
