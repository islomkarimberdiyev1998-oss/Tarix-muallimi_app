// Shaxmat («Qiziqarli tarix»): qoidalar va kompyuter raqib.
// Bitta fayl ikki joyda ishlaydi: ilova sahifasida (window.Shax) va Web Worker ichida (raqib yurishini hisoblash).
// Kataklar 0x88: a1=0, h1=7, a8=112. Donalar: 1 piyoda, 2 ot, 3 fil, 4 rux, 5 farzin, 6 shoh; oq +, qora −.
(function (G) {
  'use strict';
  const P = 1, N = 2, B = 3, R = 4, Q = 5, K = 6;
  const DN = [31, 33, 14, 18, -31, -33, -14, -18], DB = [15, 17, -15, -17], DR = [1, -1, 16, -16], DK = DB.concat(DR);
  const VAL = [0, 100, 320, 330, 500, 900, 0], PROMO = { q: Q, r: R, b: B, n: N }, PCH = ' pnbrqk';
  // Joylashuv jadvallari (oq tomondan, 8-gorizontal birinchi)
  const T = [null,
    [0,0,0,0,0,0,0,0,50,50,50,50,50,50,50,50,10,10,20,30,30,20,10,10,5,5,10,25,25,10,5,5,0,0,0,20,20,0,0,0,5,-5,-10,0,0,-10,-5,5,5,10,10,-20,-20,10,10,5,0,0,0,0,0,0,0,0],
    [-50,-40,-30,-30,-30,-30,-40,-50,-40,-20,0,0,0,0,-20,-40,-30,0,10,15,15,10,0,-30,-30,5,15,20,20,15,5,-30,-30,0,15,20,20,15,0,-30,-30,5,10,15,15,10,5,-30,-40,-20,0,5,5,0,-20,-40,-50,-40,-30,-30,-30,-30,-40,-50],
    [-20,-10,-10,-10,-10,-10,-10,-20,-10,0,0,0,0,0,0,-10,-10,0,5,10,10,5,0,-10,-10,5,5,10,10,5,5,-10,-10,0,10,10,10,10,0,-10,-10,10,10,10,10,10,10,-10,-10,5,0,0,0,0,5,-10,-20,-10,-10,-10,-10,-10,-10,-20],
    [0,0,0,0,0,0,0,0,5,10,10,10,10,10,10,5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,-5,0,0,0,0,0,0,-5,0,0,0,5,5,0,0,0],
    [-20,-10,-10,-5,-5,-10,-10,-20,-10,0,0,0,0,0,0,-10,-10,0,5,5,5,5,0,-10,-5,0,5,5,5,5,0,-5,0,0,5,5,5,5,0,-5,-10,5,5,5,5,5,0,-10,-10,0,5,0,0,0,0,-10,-20,-10,-10,-5,-5,-10,-10,-20],
    [-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-30,-40,-40,-50,-50,-40,-40,-30,-20,-30,-30,-40,-40,-30,-30,-20,-10,-20,-20,-20,-20,-20,-20,-10,20,20,0,0,0,0,20,20,20,30,10,0,0,10,30,20]];
  const KE = [-50,-40,-30,-20,-20,-30,-40,-50,-30,-20,-10,0,0,-10,-20,-30,-30,-10,20,30,30,20,-10,-30,-30,-10,30,40,40,30,-10,-30,-30,-10,30,40,40,30,-10,-30,-30,-10,20,30,30,20,-10,-30,-30,-30,0,0,0,0,-30,-30,-50,-30,-30,-30,-30,-30,-30,-50];
  const PASS = [0, 5, 10, 20, 35, 60, 100, 0];
  const wi = s => (7 - (s >> 4)) * 8 + (s & 7), bi = s => (s >> 4) * 8 + (s & 7);
  // Zobrist (takrorlanishni aniqlash va xotira jadvali)
  let sd = 0x2F6E2B1; const r32 = () => { sd ^= sd << 13; sd ^= sd >>> 17; sd ^= sd << 5; return sd | 0 };
  const Z1 = [], Z2 = []; for (let i = 0; i < 13 * 128; i++) { Z1.push(r32()); Z2.push(r32()) }
  const ZC = [], ZC2 = [], ZE = [], ZE2 = []; for (let i = 0; i < 16; i++) { ZC.push(r32()); ZC2.push(r32()) } for (let i = 0; i < 128; i++) { ZE.push(r32()); ZE2.push(r32()) }
  const ZS = r32(), ZS2 = r32();
  const CM = new Int8Array(128).fill(15); CM[0] = 13; CM[7] = 14; CM[4] = 12; CM[112] = 7; CM[119] = 11; CM[116] = 3; // rokirovka: 1 OO, 2 OOO, 4 qoo, 8 qooo
  const sq = s => (s.charCodeAt(0) - 97) + ((+s[1] - 1) << 4), nm = s => 'abcdefgh'[s & 7] + ((s >> 4) + 1);
  // Yurish: from | to<<7 | promo<<14 | flag<<17 (1 – en passant, 2 – rokirovka, 4 – ikki katak)
  const mk = (f, t, p, x) => f | t << 7 | p << 14 | x << 17;
  const F = m => m & 127, TO = m => m >> 7 & 127, PR = m => m >> 14 & 7, FL = m => m >> 17;
  const uci = m => nm(F(m)) + nm(TO(m)) + (PR(m) ? PCH[PR(m)] : '');

  class Pos {
    constructor(fen) {
      this.b = new Int8Array(128); this.kg = [0, 0]; this.st = []; this.keys = [];
      const a = (fen || 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1').split(' ');
      a[0].split('/').forEach((row, i) => { let f = 0; for (const c of row) { if (c > '0' && c < '9') { f += +c; continue } const p = PCH.indexOf(c.toLowerCase()), s = (7 - i) * 16 + f++; this.b[s] = c === c.toLowerCase() ? -p : p; if (p === K) this.kg[c === 'k' ? 1 : 0] = s } });
      this.t = a[1] === 'b' ? -1 : 1;
      this.c = 0; for (const [x, v] of [['K', 1], ['Q', 2], ['k', 4], ['q', 8]]) if (a[2].includes(x)) this.c |= v;
      this.ep = a[3] === '-' ? -1 : sq(a[3]); this.h = +a[4] || 0;
      this.k1 = ZC[this.c]; this.k2 = ZC2[this.c]; for (let s = 0; s < 128; s++) if (!(s & 136) && this.b[s]) this.x(s, this.b[s]);
      if (this.ep >= 0) { this.k1 ^= ZE[this.ep]; this.k2 ^= ZE2[this.ep] } if (this.t < 0) { this.k1 ^= ZS; this.k2 ^= ZS2 }
      this.keys.push(this.key());
    }
    x(s, p) { const i = (p + 6) * 128 + s; this.k1 ^= Z1[i]; this.k2 ^= Z2[i] }
    key() { return (this.k1 >>> 0) + (this.k2 >>> 11) * 4294967296 }
    att(s, by) { // s katagi «by» tomoni hujumidami
      const b = this.b; let t = s - 15 * by; if (!(t & 136) && b[t] === by) return true; t = s - 17 * by; if (!(t & 136) && b[t] === by) return true;
      for (let i = 0; i < 8; i++) { t = s + DN[i]; if (!(t & 136) && b[t] === N * by) return true }
      for (let i = 0; i < 8; i++) {
        const d = DK[i], sl = i < 4 ? B * by : R * by; t = s + d; if (!(t & 136) && b[t] === K * by) return true;
        while (!(t & 136)) { const p = b[t]; if (p) { if (p === sl || p === Q * by) return true; break } t += d }
      } return false;
    }
    chk() { return this.att(this.kg[this.t > 0 ? 0 : 1], -this.t) }
    gen(cap) { // yarim qonuniy yurishlar
      const o = [], b = this.b, t = this.t;
      for (let s = 0; s < 120; s++) {
        if (s & 136) { s += 7; continue } const p = b[s] * t; if (p <= 0) continue;
        if (p === P) {
          const d = 16 * t, rk = s >> 4, last = t > 0 ? 6 : 1, st = t > 0 ? 1 : 6;
          const push = (e, x) => { if (rk === last) { o.push(mk(s, e, Q, 0)); if (!cap) o.push(mk(s, e, N, 0), mk(s, e, R, 0), mk(s, e, B, 0)) } else o.push(mk(s, e, 0, x)) };
          for (const e of [s + d - 1, s + d + 1]) if (!(e & 136)) { if (b[e] * t < 0) push(e, 0); else if (e === this.ep) o.push(mk(s, e, 0, 1)) }
          if (!b[s + d] && (!cap || rk === last)) { push(s + d, 0); if (!cap && rk === st && !b[s + 2 * d]) o.push(mk(s, s + 2 * d, 0, 4)) }
          continue;
        }
        const D = p === N ? DN : p === B ? DB : p === R ? DR : DK, sl = p >= B && p <= Q;
        for (let i = 0; i < D.length; i++) { let e = s + D[i]; while (!(e & 136)) { const q = b[e]; if (!q) { if (!cap) o.push(mk(s, e, 0, 0)) } else { if (q * t < 0) o.push(mk(s, e, 0, 0)); break } if (!sl) break; e += D[i] } }
        if (p === K && !cap) {
          const z = t > 0 ? 0 : 112, c = t > 0 ? this.c : this.c >> 2;
          if (c & 3 && s === z + 4 && !this.att(s, -t)) {
            if (c & 1 && !b[z + 5] && !b[z + 6] && !this.att(z + 5, -t)) o.push(mk(s, z + 6, 0, 2));
            if (c & 2 && !b[z + 3] && !b[z + 2] && !b[z + 1] && !this.att(z + 3, -t)) o.push(mk(s, z + 2, 0, 2));
          }
        }
      } return o;
    }
    make(m) { // false – shoh hujum ostida qoldi (yurish qaytarilgan)
      const b = this.b, f = F(m), e = TO(m), t = this.t, p = b[f], fl = FL(m), cs = fl === 1 ? e - 16 * t : e, c = b[cs];
      this.st.push(m, c, this.c, this.ep, this.h, this.k1, this.k2);
      if (c) { b[cs] = 0; this.x(cs, c) } b[f] = 0; this.x(f, p); const np = PR(m) ? PR(m) * t : p; b[e] = np; this.x(e, np);
      if (fl === 2) { const r = e & 4 ? e + 1 : e - 2, q = e & 4 ? e - 1 : e + 1, w = b[r]; b[r] = 0; b[q] = w; this.x(r, w); this.x(q, w) }
      if (p === K * t) this.kg[t > 0 ? 0 : 1] = e;
      if (this.ep >= 0) { this.k1 ^= ZE[this.ep]; this.k2 ^= ZE2[this.ep] } this.ep = -1;
      if (fl === 4 && ((!(e + 1 & 136) && b[e + 1] === -t) || (!(e - 1 & 136) && b[e - 1] === -t))) { this.ep = f + 16 * t; this.k1 ^= ZE[this.ep]; this.k2 ^= ZE2[this.ep] }
      const nc = this.c & CM[f] & CM[e]; if (nc !== this.c) { this.k1 ^= ZC[this.c] ^ ZC[nc]; this.k2 ^= ZC2[this.c] ^ ZC2[nc]; this.c = nc }
      this.h = c || p === P * t ? 0 : this.h + 1; this.t = -t; this.k1 ^= ZS; this.k2 ^= ZS2; this.keys.push(this.key());
      if (this.att(this.kg[t > 0 ? 0 : 1], -t)) { this.undo(); return false } return true;
    }
    undo() {
      const S = this.st, b = this.b; this.keys.pop(); this.k2 = S.pop(); this.k1 = S.pop(); this.h = S.pop(); this.ep = S.pop(); this.c = S.pop(); const c = S.pop(), m = S.pop(), t = this.t = -this.t, f = F(m), e = TO(m), fl = FL(m);
      b[f] = PR(m) ? P * t : b[e]; b[e] = 0; if (c) b[fl === 1 ? e - 16 * t : e] = c;
      if (fl === 2) { const r = e & 4 ? e + 1 : e - 2, q = e & 4 ? e - 1 : e + 1; b[r] = b[q]; b[q] = 0 }
      if (b[f] === K * t) this.kg[t > 0 ? 0 : 1] = f;
    }
    legal() { return this.gen().filter(m => this.make(m) ? (this.undo(), true) : false) }
    rep() { let n = 0; const k = this.keys, l = k.length - 1; for (let i = l - 2; i >= 0 && l - i <= this.h; i -= 2) if (k[i] === k[l]) n++; return n }
    // Mot qilish uchun kuch yetarlimi (t tomoni): yolg‘iz shoh yoki shoh + bitta yengil dona – yo‘q
    can(t) { let n = 0; for (let s = 0; s < 128; s++) if (!(s & 136)) { const p = this.b[s] * t; if (p === P || p === R || p === Q) return true; if (p === N || p === B) n++ } return n > 1 }
    dead() { // hech bir tomon mot qila olmaydigan holat
      const l = []; for (let s = 0; s < 128; s++) if (!(s & 136)) { const p = Math.abs(this.b[s]); if (p === K || !p) continue; if (p !== N && p !== B) return false; l.push([p, (s >> 4) + s & 1]) }
      return l.length < 2 || l.every(x => x[0] === B && x[1] === l[0][1]);
    }
    status() { // null – davom etadi; mate | stale | dead | rep | fifty
      if (!this.legal().length) return this.chk() ? 'mate' : 'stale'; if (this.dead()) return 'dead'; if (this.rep() >= 2) return 'rep'; return this.h >= 100 ? 'fifty' : null;
    }
    play(u) { const m = this.legal().find(x => uci(x) === u); return m === undefined ? false : this.make(m) }
    ev() { // baho (yuradigan tomon uchun)
      const b = this.b; let v = 0, mw = 0, mb = 0, bw = 0, bb = 0; const pw = [], pb = [], fw = [0, 0, 0, 0, 0, 0, 0, 0], fb = [0, 0, 0, 0, 0, 0, 0, 0];
      for (let s = 0; s < 120; s++) {
        if (s & 136) { s += 7; continue } const p = b[s]; if (!p) continue;
        if (p > 0) { if (p !== K) { v += VAL[p] + T[p][wi(s)]; if (p === P) { pw.push(s); fw[s & 7]++ } else mw += VAL[p]; if (p === B) bw++ } }
        else { const q = -p; if (q !== K) { v -= VAL[q] + T[q][bi(s)]; if (q === P) { pb.push(s); fb[s & 7]++ } else mb += VAL[q]; if (q === B) bb++ } }
      }
      if (bw > 1) v += 30; if (bb > 1) v -= 30;
      const eg = Math.max(0, Math.min(1, 1 - (mw + mb - 1300) / 4200));
      for (const s of pw) { const f = s & 7, r = s >> 4; if (!pb.some(q => Math.abs((q & 7) - f) < 2 && q >> 4 > r)) v += PASS[r] * (0.5 + eg); if (fw[f] > 1) v -= 8; if (!(fw[f - 1] || fw[f + 1])) v -= 10 }
      for (const s of pb) { const f = s & 7, r = 7 - (s >> 4); if (!pw.some(q => Math.abs((q & 7) - f) < 2 && q >> 4 < s >> 4)) v -= PASS[r] * (0.5 + eg); if (fb[f] > 1) v += 8; if (!(fb[f - 1] || fb[f + 1])) v += 10 }
      for (let s = 0; s < 120; s++) { if (s & 136) { s += 7; continue } if (b[s] === R) { const f = s & 7; if (!fw[f]) v += fb[f] ? 10 : 20 } else if (b[s] === -R) { const f = s & 7; if (!fb[f]) v -= fw[f] ? 10 : 20 } }
      const [a, z] = this.kg; v += T[K][wi(a)] * (1 - eg) + KE[wi(a)] * eg - T[K][bi(z)] * (1 - eg) - KE[bi(z)] * eg;
      // Yolg‘iz shohni chetga siqish
      const mop = (l, w) => { const cd = Math.max(3 - (l & 7), (l & 7) - 4) + Math.max(3 - (l >> 4), (l >> 4) - 4), kd = Math.abs((l & 7) - (w & 7)) + Math.abs((l >> 4) - (w >> 4)); return cd * 12 + (14 - kd) * 5 };
      if (!mb && !pb.length && mw >= 500) v += mop(z, a); if (!mw && !pw.length && mb >= 500) v -= mop(a, z);
      return (v * this.t | 0) + 8;
    }
  }

  // ===== Qidiruv: alfa-beta, tinch qidiruv, xotira jadvali =====
  const TN = 1 << 18, tk = new Float64Array(TN), tm = new Int32Array(TN), ts = new Int16Array(TN), td = new Int8Array(TN), tf = new Int8Array(TN), MATE = 30000;
  let nodes = 0, stopAt = 0, STOP = false, hist = new Int32Array(128 * 128), kil = [];
  const now = () => Date.now();
  function order(p, l, h, ply) {
    const b = p.b, k = kil[ply] || 0, s = l.map(m => { if (m === h) return 1e9; const c = b[TO(m)]; if (c || FL(m) === 1 || PR(m)) return 1e8 + Math.abs(c) * 100 - Math.abs(b[F(m)]) + PR(m) * 1000; return m === k ? 9e7 : hist[F(m) << 7 | TO(m)] });
    return l.map((m, i) => i).sort((x, y) => s[y] - s[x]).map(i => l[i]);
  }
  function qs(p, a, z, ply) {
    if (!(++nodes & 1023) && now() > stopAt) STOP = true; if (STOP) return 0;
    const c = p.chk(); if (!c || ply > 40) { const v = p.ev(); if (v >= z) return v; if (v > a) a = v; if (ply > 40) return a }
    let n = 0; for (const m of order(p, p.gen(!c), 0, 63)) { if (!p.make(m)) continue; n++; const v = -qs(p, -z, -a, ply + 1); p.undo(); if (STOP) return 0; if (v >= z) return v; if (v > a) a = v }
    return c && !n ? ply - MATE : a;
  }
  function ab(p, d, a, z, ply, nul) {
    if (STOP) return 0; if (ply && (p.h >= 100 || p.rep() || p.dead())) return 0;
    const c = p.chk(); if (c) d++; if (d <= 0) return qs(p, a, z, ply);
    if (!(++nodes & 1023) && now() > stopAt) STOP = true;
    const key = p.key(), i = (p.k1 >>> 0) & TN - 1; let hm = 0;
    if (tk[i] === key) { hm = tm[i]; if (ply && td[i] >= d) { let v = ts[i]; if (v > MATE - 200) v -= ply; else if (v < 200 - MATE) v += ply; if (tf[i] === 0 || tf[i] === 1 && v >= z || tf[i] === 2 && v <= a) return v } }
    if (nul && !c && d >= 3 && p.can(p.t) && z < MATE - 200 && p.ev() >= z) { // bo‘sh yurish
      const e = p.ep, k1 = p.k1, k2 = p.k2, h = p.h; if (e >= 0) { p.k1 ^= ZE[e]; p.k2 ^= ZE2[e] } p.ep = -1; p.t = -p.t; p.k1 ^= ZS; p.k2 ^= ZS2; p.h = 0; p.keys.push(p.key());
      const v = -ab(p, d - 3, -z, 1 - z, ply + 1, false); p.keys.pop(); p.t = -p.t; p.ep = e; p.k1 = k1; p.k2 = k2; p.h = h; if (STOP) return 0; if (v >= z) return z;
    }
    let best = -MATE * 2, bm = 0, a0 = a, n = 0;
    for (const m of order(p, p.gen(), hm, ply)) {
      const q = !p.b[TO(m)] && !PR(m) && FL(m) !== 1; if (!p.make(m)) continue; n++; let v;
      if (n === 1) v = -ab(p, d - 1, -z, -a, ply + 1, true);
      else { const r = q && n > 4 && d >= 3 && !c ? 1 + (n > 12 ? 1 : 0) : 0; v = -ab(p, d - 1 - r, -a - 1, -a, ply + 1, true); if (v > a && (r || v < z)) v = -ab(p, d - 1, -z, -a, ply + 1, true) }
      p.undo(); if (STOP) return 0;
      if (v > best) { best = v; bm = m; if (v > a) a = v; if (a >= z) { if (q) { kil[ply] = m; hist[F(m) << 7 | TO(m)] += d * d } break } }
    }
    if (!n) return c ? ply - MATE : 0;
    let sv = best; if (sv > MATE - 200) sv += ply; else if (sv < 200 - MATE) sv -= ply;
    tk[i] = key; tm[i] = bm; ts[i] = sv; td[i] = d; tf[i] = best >= z ? 1 : best > a0 ? 0 : 2; return best;
  }
  const gauss = () => Math.random() + Math.random() + Math.random() - 1.5;
  // Har yurishni alohida baholab, darajaga mos «xato» (shovqin) qo‘shib tanlash
  function noisy(p, d, amp, rnd) {
    const l = p.legal(); if (Math.random() < rnd) return { m: l[Math.random() * l.length | 0], v: p.ev() }; let bm = l[0], bv = -1e9, rv = 0;
    for (const m of l) { p.make(m); const s = p.status(); let v = s === 'mate' ? MATE : s ? 0 : -ab(p, d - 1, -MATE * 2, MATE * 2, 1, true); p.undo(); if (STOP) break; const w = v + gauss() * amp; if (w > bv) { bv = w; bm = m; rv = v } }
    return { m: bm, v: rv };
  }
  // lv: 1 – oson, 2 – o‘rta, 3 – qiyin; ms – yurish uchun vaqt. Natija: {u: 'e2e4', v: baho (santipiyoda)}
  function think(moves, lv, ms, fen) {
    const p = new Pos(fen); for (const u of moves) if (!p.play(u)) return null; if (!p.legal().length) return null;
    nodes = 0; STOP = false; stopAt = now() + ms; hist.fill(0); kil = []; let r;
    if (lv === 1) r = noisy(p, 1, 170, .18);
    else if (lv === 2) r = noisy(p, 2, 45, 0);
    else if (moves.length < 6 && !fen) r = noisy(p, 3, 24, 0);
    else {
      r = { m: p.legal()[0], v: 0 }; const t0 = now();
      for (let d = 1; d < 40; d++) { const v = ab(p, d, -MATE * 2, MATE * 2, 0, false); if (STOP) break; const i = (p.k1 >>> 0) & TN - 1; if (tk[i] === p.key() && tm[i]) r = { m: tm[i], v, d }; if (Math.abs(v) > MATE - 200 || now() - t0 > ms * .55) break }
    }
    return { u: uci(r.m), v: r.v, d: r.d };
  }
  // Durang taklifiga javob uchun holat bahosi (yuradigan tomon uchun)
  function score(moves) { const p = new Pos(); for (const u of moves) p.play(u); nodes = 0; STOP = false; stopAt = now() + 400; return ab(p, 3, -MATE * 2, MATE * 2, 0, false) }
  function perft(p, d) { if (!d) return 1; let n = 0; for (const m of p.gen()) if (p.make(m)) { n += perft(p, d - 1); p.undo() } return n }

  const Shax = { Pos, think, score, perft, uci, sq, nm, F, TO, PR, FL };
  if (typeof module !== 'undefined' && module.exports) module.exports = Shax;
  else if (typeof document === 'undefined') G.onmessage = e => { const d = e.data; let r = null; try { r = think(d.moves, d.lv, d.ms) } catch (x) {} G.postMessage({ id: d.id, r }) };
  else G.Shax = Shax;
})(typeof self !== 'undefined' ? self : this);
