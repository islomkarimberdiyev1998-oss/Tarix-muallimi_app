#!/usr/bin/env python3
"""17 ta video effekt (rasm yoki video → vertikal MP4).
python3 fx.py EFFEKT KIRISH CHIQISH.mp4 [--text ..] [--text2 ..] [--items "a|b|c"] [--imgs r1 r2 ..]
          [--bg RASM] [--next RASM|VIDEO] [--x 0.5 --y 0.4] [--dur 5] [--size 1080x1920] [--fps 30]
          [--model u2net_human_seg|u2net|isnet-general-use] [--music WAV]
Effektlar: orbit couch-wall ui-world frame-break digital-zoom phone-mockup checklist headline-wall
           zoom-through-cut chart-grow pull-back-reveal green-screen paper-cut doodle-boil vertigo
           cover-story glass-type
"""
import argparse, math, os, random, subprocess, sys, warnings
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageChops
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

# ---------------- shriftlar ----------------
def _first(*ps):
    for p in ps:
        if os.path.exists(p): return p
    return None
F_OSW = _first(os.path.join(ROOT, 'jimi/mita/fonts/Oswald.ttf'), '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
F_BLK = _first('/usr/share/fonts/opentype/inter/Inter-Black.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
F_BLD = _first('/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
F_SEM = _first('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
F_SER = _first('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')
F_CIN = _first(os.path.join(ROOT, 'jimi/mita/fonts/Cinzel.ttf'), F_SER)
_FC = {}
def font(path, size, var=None):
    k = (path, int(size), var)
    if k not in _FC:
        f = ImageFont.truetype(path, max(6, int(size)))
        if var:
            try: f.set_variation_by_name(var)
            except Exception: pass
        _FC[k] = f
    return _FC[k]
def osw(s): return font(F_OSW, s, 'Bold')

# ---------------- yordamchilar ----------------
ease = lambda u: 1 - (1 - u) ** 3
smooth = lambda u: u * u * (3 - 2 * u)
def cl(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def seg(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def back(u, s=1.7):  # biroz oshib qaytadigan
    u -= 1; return u * u * ((s + 1) * u + s) + 1
def cover(im, W, H, fx=0.5, fy=0.5):
    s = max(W / im.width, H / im.height)
    im = im.resize((max(W, round(im.width * s)), max(H, round(im.height * s))), Image.LANCZOS)
    x = int((im.width - W) * fx); y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))
def contain(im, W, H):
    s = min(W / im.width, H / im.height)
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
def zoom(im, z, cx=None, cy=None):
    W, H = im.size; cx = W / 2 if cx is None else cx; cy = H / 2 if cy is None else cy
    w, h = W / z, H / z
    x0 = cl(cx - w / 2, 0, W - w) if z >= 1 else cx - w / 2; y0 = cl(cy - h / 2, 0, H - h) if z >= 1 else cy - h / 2
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BICUBIC)
def rrect_mask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m
def shadow(base, box, r=30, blur=30, op=150, off=(0, 20)):
    W, H = base.size; m = Image.new('L', (W, H), 0)
    x0, y0, x1, y1 = box
    ImageDraw.Draw(m).rounded_rectangle((x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), r, fill=op)
    base.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(blur)))
def paste_rgba(base, im, x, y):
    if im.mode != 'RGBA': im = im.convert('RGBA')
    base.paste(im, (int(x), int(y)), im)
def scale_img(im, s):
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BICUBIC)
def grad(W, H, c1, c2, vertical=True):
    a = np.linspace(0, 1, H if vertical else W)[:, None] if vertical else np.linspace(0, 1, W)[None, :]
    c1 = np.array(c1, np.float32); c2 = np.array(c2, np.float32)
    g = (c1 + (c2 - c1) * a[..., None]) if vertical else (c1 + (c2 - c1) * a[..., None])
    g = np.broadcast_to(g, (H, W, 3))
    return Image.fromarray(g.astype(np.uint8))
def darken(im, k): return Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), k)
def tsize(d, txt, f):
    b = d.textbbox((0, 0), txt, font=f); return b[2] - b[0], b[3] - b[1]
def fit_font(path, txt, maxw, start, var=None, minsize=20):
    s = start; d = ImageDraw.Draw(Image.new('L', (1, 1)))
    while s > minsize and tsize(d, txt, font(path, s, var))[0] > maxw: s -= 4
    return font(path, s, var)
def card(txt, f, fg=(20, 20, 30), bg=(255, 255, 255), pad=(34, 22), r=26, outline=None):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); b = d.textbbox((0, 0), txt, font=f)
    w = b[2] - b[0] + pad[0] * 2; h = b[3] - b[1] + pad[1] * 2
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=bg + (255,) if len(bg) == 3 else bg, outline=outline, width=4 if outline else 0)
    dd.text((pad[0] - b[0], pad[1] - b[1]), txt, font=f, fill=fg)
    return im

# ---------------- manba (rasm yoki video) ----------------
VEXT = ('.mp4', '.mov', '.webm', '.mkv', '.avi', '.m4v')
class Source:
    def __init__(self, path, W, H, fps, dur, fx=0.5, fy=0.5):
        self.W, self.H, self.path = W, H, path
        self.video = path.lower().endswith(VEXT)
        if self.video:
            vw, vh = W, H
            self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-t', str(dur), '-vf',
                f'scale={vw}:{vh}:force_original_aspect_ratio=increase,crop={vw}:{vh},fps={fps}', '-f', 'rawvideo',
                '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            self.i = -1; self.cur = None
        else:
            self.img = cover(ImageOps.exif_transpose(Image.open(path)).convert('RGB'), W, H, fx, fy)
    def get(self, i):
        if not self.video: return self.img
        while self.i < i:
            b = self.p.stdout.read(self.W * self.H * 3)
            if len(b) < self.W * self.H * 3: break
            self.cur = Image.frombytes('RGB', (self.W, self.H), b); self.i += 1
        return self.cur
def video_len(path):
    try:
        return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode().strip())
    except Exception: return None

_SESS = {}
def mask_of(im, model):
    from rembg import new_session, remove
    if model not in _SESS: _SESS[model] = new_session(model)
    sm = im.copy(); sm.thumbnail((640, 640))
    m = remove(sm, session=_SESS[model], only_mask=True, post_process_mask=True)
    return m.resize(im.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2))
def bbox_of(m):
    a = np.asarray(m) > 128; ys, xs = np.where(a)
    if len(xs) == 0: W, H = m.size; return (W * .3, H * .2, W * .7, H * .9)
    return (xs.min(), ys.min(), xs.max(), ys.max())
def clean_plate(im, m):
    import cv2
    s = 0.35; w, h = int(im.width * s), int(im.height * s)
    a = cv2.cvtColor(np.asarray(im.resize((w, h))), cv2.COLOR_RGB2BGR)
    mm = (np.asarray(m.resize((w, h))) > 40).astype(np.uint8) * 255
    mm = cv2.dilate(mm, np.ones((15, 15), np.uint8))
    r = cv2.inpaint(a, mm, 9, cv2.INPAINT_TELEA)
    out = Image.fromarray(cv2.cvtColor(r, cv2.COLOR_BGR2RGB)).resize(im.size, Image.BICUBIC)
    return Image.composite(out.filter(ImageFilter.GaussianBlur(6)), im, m.point(lambda v: 255 if v > 20 else 0).filter(ImageFilter.MaxFilter(9)))

# ---------------- kontekst ----------------
class C: pass

def subject(c):
    """Odam qatlami (RGBA)."""
    s = c.frame.convert('RGBA'); s.putalpha(c.mask); return s

# =============== EFFEKTLAR ===============
GOLD = (255, 196, 60); RED = (230, 40, 40)

def fx_orbit(c):
    W, H = c.W, c.H; f = darken(c.frame, 0.15)
    items = c.items or ['TARIX', '2026', 'BILIM', 'TEST', 'OLIMPIADA', 'REYTING', 'SERTIFIKAT', 'XRONOLOGIYA']
    pics = c.pics
    n = len(pics) if pics else len(items)
    x0, y0, x1, y1 = c.bbox; cx = (x0 + x1) / 2; cy = y0 + (y1 - y0) * 0.42
    rx = W * 0.46; ry = H * 0.07
    appear = ease(seg(c.t, 0, 0.8))
    els = []
    for k in range(n):
        th = 2 * math.pi * k / n + c.t * 1.2
        z = math.sin(th); x = cx + rx * math.cos(th) * appear; y = cy + ry * z + 20 * math.sin(c.t * 2 + k)
        sc = (0.62 + 0.38 * (z + 1) / 2) * appear
        if pics: im = c.thumbs[k % len(c.thumbs)]
        else: im = c.cards[k % len(c.cards)]
        im = scale_img(im, max(0.05, sc))
        if z < 0:  # orqada – xiraroq
            a = im.getchannel('A').point(lambda v: int(v * 0.8)); im = im.copy(); im.putalpha(a)
        els.append((z, x, y, im))
    els.sort(key=lambda e: e[0])
    for z, x, y, im in els:
        if z < 0: paste_rgba(f, im, x - im.width / 2, y - im.height / 2)
    f.paste(c.frame, (0, 0), c.mask)
    for z, x, y, im in els:
        if z >= 0: paste_rgba(f, im, x - im.width / 2, y - im.height / 2)
    return f

def fx_couch_wall(c):
    W, H = c.W, c.H
    srcs = c.pics_full or [c.frame]
    cols, rows = 3, 6; tw, th = W // cols + 2, H // rows + 2
    wall = Image.new('RGB', (W, H), (15, 15, 20))
    k = 0
    for r in range(rows):
        for q in range(cols):
            im = srcs[(k * 7 + 3) % len(srcs)] if len(srcs) > 1 else srcs[0]
            tile = c.tiles.get((r, q))
            if tile is None:
                tile = cover(im, tw - 12, th - 12, 0.5, 0.4)
                if len(srcs) == 1:
                    tile = ImageOps.colorize(ImageOps.grayscale(tile), (10, 10, 40), [(255, 200, 80), (120, 200, 255), (255, 120, 160)][k % 3])
                c.tiles[(r, q)] = tile
            u = back(seg(c.t, 0.08 * (r + q), 0.08 * (r + q) + 0.45))
            dy = int((1 - u) * (H if q % 2 else -H) * 0.6)
            wall.paste(tile, (q * tw + 6, r * th + 6 + dy + int(30 * math.sin(c.t * 0.8 + q))))
            k += 1
    wall = darken(wall, 0.25)
    pop = ease(seg(c.t, 0.3, 0.9))
    f = Image.blend(c.frame, wall, pop) if pop < 1 else wall
    sh = c.mask.filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * 0.6))
    f.paste((0, 0, 0), (18, 24), sh)
    f.paste(c.frame, (0, 0), c.mask)
    return f

def fx_ui_world(c):
    W, H = c.W, c.H; f = c.frame.copy()
    x0, y0, x1, y1 = c.bbox
    items = c.items or ['Yangi test qo‘shildi', '+120 ball', 'Reyting: 1-o‘rin', 'Obuna bo‘lish', '12.4K', 'Javob to‘g‘ri!']
    for k, el in enumerate(c.ui):
        t0 = 0.25 + k * 0.35; u = seg(c.t, t0, t0 + 0.45)
        if u <= 0: continue
        s = back(u) if u < 1 else 1
        im = scale_img(el['im'], max(0.05, s))
        fx_, fy_ = el['pos']; x = fx_ * W + 16 * math.sin(c.t * 1.6 + k); y = fy_ * H + 22 * math.cos(c.t * 1.3 + k)
        el['draw'] = (x - im.width / 2, y - im.height / 2, im)
    for el in c.ui:
        if el.get('draw') and el['behind']: paste_rgba(f, el['draw'][2], el['draw'][0], el['draw'][1])
    f.paste(c.frame, (0, 0), c.mask)
    for el in c.ui:
        if el.get('draw') and not el['behind']:
            x, y, im = el['draw']; shadow(f, (x, y, x + im.width, y + im.height), r=26, blur=18, op=90, off=(0, 10)); paste_rgba(f, im, x, y)
    return f

def fx_frame_break(c):
    W, H = c.W, c.H; u = ease(seg(c.t, 0.15, 0.9))
    s = 1 - 0.2 * u
    bg = c.blurbg
    f = bg.copy()
    sw, sh = int(W * s), int(H * s); ox, oy = (W - sw) // 2, int((H - sh) / 2 + H * 0.05 * u)
    fr = c.frame.resize((sw, sh), Image.BICUBIC); m = c.mask.resize((sw, sh), Image.BILINEAR)
    x0, y0, x1, y1 = c.bbox
    cut = int(min(sh * 0.4, y0 * s + (y1 - y0) * s * 0.1) * u)  # kartaning yuqori cheti boshdan pastda
    border = int(18 * u)
    box = (ox - border, oy + cut - border, ox + sw + border, oy + sh + border)
    if u > 0:
        shadow(f, box, r=10, blur=35, op=170, off=(0, 25))
        ImageDraw.Draw(f).rectangle(box, fill=(250, 248, 240))
    f.paste(fr.crop((0, cut, sw, sh)), (ox, oy + cut))
    if u > 0:  # odam ramkadan chiqadi
        f.paste(fr, (ox, oy), m.point(lambda v: int(v * min(1, u * 1.5))))
    if c.text and u > 0.6:
        a = ease(seg(c.t, 0.9, 1.2)); ft = fit_font(F_BLK, c.text, W * 0.86, 120)
        ImageDraw.Draw(f).text((W / 2, oy + sh + border + 70 + 40 * (1 - a)), c.text, font=ft, fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    return f

def fx_digital_zoom(c):
    W, H = c.W, c.H
    x0, y0, x1, y1 = c.bbox; fx_ = c.x * W if c.x is not None else (x0 + x1) / 2; fy_ = c.y * H if c.y is not None else y0 + (y1 - y0) * 0.22
    seq = [1.0, 1.35, 1.0, 1.7, 1.2, 2.1, 1.0, 1.5]; beat = 0.62
    k = int(c.t / beat); tl = c.t - k * beat
    za = seq[(k - 1) % len(seq)] if k else 1.0; zb = seq[k % len(seq)]
    u = ease(seg(tl, 0, 0.09)); z = za + (zb - za) * u
    sh = (1 - seg(tl, 0, 0.25)) * 14 if k else 0
    rng = random.Random(c.i)
    f = zoom(c.frame, z, fx_ + rng.uniform(-sh, sh), fy_ + rng.uniform(-sh, sh))
    if k and tl < 0.07: f = Image.blend(f, Image.new('RGB', (W, H), (255, 255, 255)), 0.25 * (1 - tl / 0.07))
    # kamera ramkasi
    d = ImageDraw.Draw(f); L = 70; m = 50; col = (255, 255, 255)
    for (ax, ay, sx, sy) in [(m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)]:
        d.line((ax, ay, ax + sx * L, ay), fill=col, width=6); d.line((ax, ay, ax, ay + sy * L), fill=col, width=6)
    d.ellipse((m + 10, m + 100, m + 40, m + 130), fill=RED if int(c.t * 2) % 2 == 0 else (120, 0, 0))
    d.text((m + 55, m + 115), 'REC', font=font(F_BLD, 40), fill=col, anchor='lm')
    d.text((W - m - 10, m + 115), f'{z:.1f}x', font=font(F_BLD, 44), fill=col, anchor='rm')
    return f

def fx_phone_mockup(c):
    W, H = c.W, c.H
    f = c.gbg.copy()
    pw = int(W * 0.66); ph = int(pw * 2.05); bez = int(pw * 0.035)
    if c.phone is None:
        ph_im = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(ph_im)
        d.rounded_rectangle((0, 0, pw - 1, ph - 1), int(pw * 0.14), fill=(18, 18, 22, 255), outline=(90, 90, 100, 255), width=5)
        c.phone = ph_im
        c.scrmask = rrect_mask(pw - 2 * bez, ph - 2 * bez, int(pw * 0.11))
    u = ease(seg(c.t, 0, 1.0))
    ph_im = c.phone.copy()
    scr = cover(c.frame, pw - 2 * bez, ph - 2 * bez)
    ph_im.paste(scr, (bez, bez), c.scrmask)
    d = ImageDraw.Draw(ph_im)
    d.rounded_rectangle((pw / 2 - pw * 0.13, bez + 18, pw / 2 + pw * 0.13, bez + 18 + pw * 0.07), 40, fill=(0, 0, 0, 255))
    gl = Image.new('L', ph_im.size, 0); ImageDraw.Draw(gl).polygon([(0, 0), (pw * 0.55, 0), (0, ph * 0.45)], fill=38)
    ph_im.paste((255, 255, 255), (0, 0), ImageChops.multiply(gl, ph_im.getchannel('A')))
    ang = (1 - u) * -28 + 4 * math.sin(c.t * 1.3) * u; sc = 0.6 + 0.4 * u
    im = scale_img(ph_im, sc).rotate(ang, expand=True, resample=Image.BICUBIC)
    x = W / 2 - im.width / 2 + (1 - u) * W * 0.3; y = H * 0.54 - im.height / 2 + (1 - u) * H * 0.5 + 14 * math.sin(c.t * 1.7)
    sh = im.getchannel('A').filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.6))
    f.paste((0, 0, 0), (int(x + 30), int(y + 50)), sh)
    paste_rgba(f, im, x, y)
    if c.text:
        a = ease(seg(c.t, 0.6, 1.2)); ft = fit_font(F_BLK, c.text, W * 0.88, 110)
        ImageDraw.Draw(f).text((W / 2, H * 0.1 + 40 * (1 - a)), c.text, font=ft, fill=(255, 255, 255), anchor='mm')
    return f

def fx_checklist(c):
    W, H = c.W, c.H; f = c.frame.copy()
    items = c.items or ['Mavzu tanlandi', 'Savollar tuzildi', 'Rasmlar qo‘shildi', 'Test tekshirildi', 'Kanalga joylandi']
    title = c.text or 'ISHLANMOQDA'
    u = back(seg(c.t, 0.1, 0.6))
    pw = int(W * 0.62); rowh = int(W * 0.075); phh = int(rowh * (len(items) + 1.6))
    panel = Image.new('RGBA', (pw, phh), (0, 0, 0, 0)); d = ImageDraw.Draw(panel)
    d.rounded_rectangle((0, 0, pw - 1, phh - 1), 34, fill=(255, 255, 255, 245))
    ft = font(F_BLD, rowh * 0.42); fs = font(F_SEM, rowh * 0.46)
    d.text((34, rowh * 0.75), title, font=ft, fill=(120, 120, 130), anchor='lm')
    tw = tsize(d, title, ft)[0]
    d.rounded_rectangle((34 + tw + 18, rowh * 0.45, 34 + tw + 18 + rowh * 1.6, rowh * 1.05), 20, fill=(40, 110, 240))
    d.text((34 + tw + 18 + rowh * 0.8, rowh * 0.75), 'AI', font=ft, fill=(255, 255, 255), anchor='mm')
    per = (c.D - 1.0) / len(items)
    for k, it in enumerate(items):
        y = rowh * (1.55 + k); done = c.t > 0.8 + per * (k + 1); act = 0.8 + per * k < c.t <= 0.8 + per * (k + 1)
        r = rowh * 0.3; cx = 34 + r
        if done:
            pu = back(seg(c.t, 0.8 + per * (k + 1), 0.8 + per * (k + 1) + 0.25)); rr = r * pu
            d.ellipse((cx - rr, y - rr, cx + rr, y + rr), fill=(30, 170, 80))
            d.line((cx - r * .45, y, cx - r * .1, y + r * .38, cx + r * .5, y - r * .38), fill=(255, 255, 255), width=max(3, int(r * .28)))
            col = (25, 25, 35)
        elif act:
            a0 = (c.t * 400) % 360; d.arc((cx - r, y - r, cx + r, y + r), a0, a0 + 270, fill=(40, 110, 240), width=max(3, int(r * .3))); col = (25, 25, 35)
        else:
            d.ellipse((cx - r, y - r, cx + r, y + r), outline=(200, 200, 210), width=max(2, int(r * .2))); col = (170, 170, 180)
        d.text((cx + r + 22, y), it, font=fs, fill=col, anchor='lm')
    pr = cl((c.t - 0.8) / (c.D - 1.0))
    d.rounded_rectangle((34, phh - rowh * 0.45, pw - 34, phh - rowh * 0.3), 8, fill=(225, 228, 235))
    d.rounded_rectangle((34, phh - rowh * 0.45, 34 + (pw - 68) * pr, phh - rowh * 0.3), 8, fill=(40, 110, 240))
    im = scale_img(panel, max(0.05, u))
    x = W * 0.06 + (pw - im.width) / 2; y = H * 0.6 + (phh - im.height) / 2
    shadow(f, (x, y, x + im.width, y + im.height), r=34, blur=30, op=110)
    paste_rgba(f, im, x, y)
    return f

def fx_headline_wall(c):
    W, H = c.W, c.H
    items = c.items or ['TARIX', 'BILIM — KUCH', '2026', 'OLIMPIADA', 'MILLIY SERTIFIKAT', 'TEST', 'G‘ALABA']
    f = Image.new('RGB', (W, H), (12, 12, 16)); d = ImageDraw.Draw(f)
    rows = 9; rh = H / rows
    cols = [(255, 255, 255), GOLD, (255, 70, 70), (120, 200, 255)]
    for r in range(rows):
        txt = ('  •  '.join(items[(r + j) % len(items)] for j in range(4)) + '  •  ')
        ft = osw(rh * 0.82); tw = d.textlength(txt, font=ft) or 1
        sp = (140 + 60 * (r % 3)) * (1 if r % 2 else -1)
        off = (c.t * sp) % tw
        u = ease(seg(c.t, r * 0.05, r * 0.05 + 0.5))
        for rep in range(-1, 3):
            x = -off + rep * tw + (1 - u) * W * (1 if r % 2 else -1)
            d.text((x, r * rh + rh / 2), txt, font=ft, fill=cols[r % 4] if r % 2 == 0 else (70, 70, 80), anchor='lm')
    sh = c.mask.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .7))
    f.paste((0, 0, 0), (0, 0), sh)
    f.paste(c.frame, (0, 0), c.mask)
    return f

def fx_zoom_through_cut(c):
    W, H = c.W, c.H
    x0, y0, x1, y1 = c.bbox
    tx = c.x * W if c.x is not None else (x0 + x1) / 2; ty = c.y * H if c.y is not None else y0 + (y1 - y0) * 0.25
    cut = c.D * 0.45
    if c.t < cut:
        u = seg(c.t, cut - 1.0, cut); z = 1 + 9 * u ** 3
        base = c.frame; f = zoom(base, z, tx, ty)
        if u > 0.3:
            f2 = zoom(base, z * 1.08, tx, ty); f3 = zoom(base, z * 1.16, tx, ty)
            f = Image.blend(Image.blend(f, f2, 0.4), f3, 0.25)
    else:
        nx = c.next_frame
        u = seg(c.t, cut, cut + 0.8); z = 1 + 5 * (1 - ease(u))
        f = zoom(nx, z)
        if u < 0.6:
            f = Image.blend(f, zoom(nx, z * 1.1), 0.4 * (1 - u))
    tt = abs(c.t - cut)
    if tt < 0.12: f = Image.blend(f, Image.new('RGB', (W, H), (255, 255, 255)), 0.85 * (1 - tt / 0.12))
    return f

def fx_chart_grow(c):
    W, H = c.W, c.H; f = c.frame.copy()
    items = c.items or ['2022:25', '2023:40', '2024:58', '2025:77', '2026:100']
    data = []
    for it in items:
        a, _, b = it.rpartition(':'); data.append((a or it, float(b) if b.replace('.', '', 1).isdigit() else 50))
    mx = max(v for _, v in data) or 1
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    base_y = H * 0.9; top = H * 0.38; n = len(data); bw = W * 0.82 / n
    d.rectangle((0, top - 80, W, H), fill=(0, 0, 0, int(120 * ease(seg(c.t, 0, 0.5)))))
    for k, (lab, v) in enumerate(data):
        u = ease(seg(c.t, 0.4 + k * 0.25, 1.2 + k * 0.25)); h = (base_y - top) * v / mx * u
        x = W * 0.09 + k * bw + bw * 0.12; w = bw * 0.76
        col = GOLD if k == n - 1 else (90, 170, 255)
        if h > 1:
            d.rounded_rectangle((x, base_y - h, x + w, base_y), 14, fill=col + (235,))
            d.text((x + w / 2, base_y - h - 34), f'{round(v * u)}', font=font(F_BLK, bw * 0.3), fill=(255, 255, 255, 255), anchor='mm')
        d.text((x + w / 2, base_y + 40), lab, font=font(F_BLD, bw * 0.24), fill=(255, 255, 255, 255), anchor='mm')
    d.line((W * 0.07, base_y, W * 0.93, base_y), fill=(255, 255, 255, 200), width=4)
    if c.text: d.text((W / 2, top - 40), c.text, font=fit_font(F_BLK, c.text, W * 0.86, 84), fill=(255, 255, 255, 255), anchor='mm')
    f.paste(ov, (0, 0), ov)
    # odam ustunlar ustida, lekin yuqori qismi
    m = c.mask.point(lambda v: v)
    f.paste(c.frame, (0, 0), ImageChops.multiply(m, c.topmask))
    return f

def fx_pull_back_reveal(c):
    W, H = c.W, c.H
    u = smooth(seg(c.t, 0.5, c.D - 0.8)); s = 1 - 0.74 * u
    canvas = c.mosaic  # katta mozaika, o‘rtada asosiy kadr
    CW, CH = canvas.size; cw, ch = W / s, H / s
    cx, cy = CW / 2, CH / 2; ang = 6 * u
    big = canvas.copy()
    tw, th = c.tile_wh; big.paste(cover(c.frame, tw, th), (int(cx - tw / 2), int(cy - th / 2)))
    vis = big.crop((int(cx - cw * 0.75), int(cy - ch * 0.75), int(cx + cw * 0.75), int(cy + ch * 0.75)))
    vis = vis.rotate(ang, resample=Image.BICUBIC)
    vw, vh = vis.size
    vis = vis.crop((int(vw / 2 - cw / 2), int(vh / 2 - ch / 2), int(vw / 2 + cw / 2), int(vh / 2 + ch / 2))).resize((W, H), Image.BICUBIC)
    if c.text and u > 0.85:
        a = ease(seg(c.t, c.D - 0.9, c.D - 0.4)); d = ImageDraw.Draw(vis)
        d.text((W / 2, H * 0.88 + 50 * (1 - a)), c.text, font=fit_font(F_BLK, c.text, W * 0.9, 120), fill=(255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0))
    return vis

def fx_green_screen(c):
    W, H = c.W, c.H
    bg = c.bgimg
    z = 1.08 + 0.06 * math.sin(c.t * 0.7); b = zoom(bg, z, W / 2 + 30 * math.sin(c.t * 0.5), H / 2)
    sw = ease(seg(c.t, 0.2, 0.9))
    if sw < 1:  # yashil ekrandan almashish (chapdan o‘ngga)
        gs = Image.new('RGB', (W, H), (40, 200, 70)); m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).rectangle((0, 0, int(W * sw), H), fill=255)
        b = Image.composite(b, gs, m.filter(ImageFilter.GaussianBlur(20)))
    f = b.copy()
    sh = c.mask.filter(ImageFilter.GaussianBlur(35)).point(lambda v: int(v * .55))
    f.paste((0, 0, 0), (25, 30), sh)
    # nur bilan o‘rash (light wrap)
    edge = ImageChops.subtract(c.mask, c.mask.filter(ImageFilter.MinFilter(9))).filter(ImageFilter.GaussianBlur(6))
    f.paste(c.frame, (0, 0), c.mask)
    f.paste(b.filter(ImageFilter.GaussianBlur(10)), (0, 0), edge.point(lambda v: int(v * .6)))
    return f

def fx_paper_cut(c):
    W, H = c.W, c.H
    step = int(c.t * 8)  # stop-motion – 8 kadr/s
    rng = random.Random(step * 13 + 1)
    f = c.paper.copy()
    if c.outline is None:
        o = c.mask.point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(2))
        c.outline = o
    u = back(seg(c.t, 0, 0.5)); dx = rng.uniform(-8, 8); dy = rng.uniform(-8, 8) + (1 - u) * H
    ang = rng.uniform(-1.6, 1.6)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    lay.paste((255, 255, 255, 255), (0, 0), c.outline)
    s = c.frame.convert('RGBA'); s.putalpha(c.mask.point(lambda v: 255 if v > 110 else 0)); lay.alpha_composite(s)
    lay = lay.rotate(ang, resample=Image.BICUBIC, center=(W / 2, H * 0.8))
    sh = lay.getchannel('A').filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .5))
    f.paste((40, 30, 20), (int(dx + 14), int(dy + 22)), sh)
    f.paste(lay, (int(dx), int(dy)), lay)
    # yirtilgan qog‘oz tasma
    txt = c.text or 'TARIX 2026'
    yb = H * 0.74; tu = ease(seg(c.t, 0.5, 0.9))
    band = Image.new('RGBA', (W, int(H * 0.2)), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    g = random.Random(7 + step // 2); top = [(x, 20 + g.uniform(-14, 14)) for x in range(0, W + 30, 30)]
    bot = [(x, band.height - 20 + g.uniform(-14, 14)) for x in range(W + 30, -30, -30)]
    bd.polygon(top + bot, fill=(250, 246, 235, 255))
    bd.text((W / 2, band.height / 2), txt, font=fit_font(F_BLK, txt, W * 0.85, 120), fill=(20, 20, 20), anchor='mm')
    band = band.rotate(-2 + rng.uniform(-0.6, 0.6), resample=Image.BICUBIC)
    sh = band.getchannel('A').filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * .45))
    bx = (1 - tu) * -W
    f.paste((0, 0, 0), (int(bx + 8), int(yb + 14)), sh); f.paste(band, (int(bx), int(yb)), band)
    return f

def fx_doodle_boil(c):
    import cv2
    W, H = c.W, c.H; f = c.frame.copy()
    st = int(c.t * 10)  # «qaynash» – har 0.1 s qayta chiziladi
    rng = random.Random(st)
    d = ImageDraw.Draw(f)
    jit = lambda: rng.uniform(-4, 4)
    if c.contour is None:
        m = (np.asarray(c.mask.resize((W // 4, H // 4))) > 120).astype(np.uint8)
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cs = sorted(cs, key=cv2.contourArea, reverse=True)[:1]
        c.contour = [[(p[0][0] * 4, p[0][1] * 4) for p in cc[::2]] for cc in cs]
    u = seg(c.t, 0.2, 1.4)
    for cc in c.contour:
        n = int(len(cc) * u)
        pts = [(x + jit() - 14, y + jit() - 10) for x, y in cc[:n]]
        if len(pts) > 2: d.line(pts, fill=(255, 255, 255), width=9, joint='curve')
    x0, y0, x1, y1 = c.bbox
    WH = (255, 240, 60)
    def star(cx, cy, r):
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(a) + jit(), cy + rr * math.sin(a) + jit()))
        d.line(pts + pts[:1], fill=WH, width=8, joint='curve')
    if c.t > 0.8: star(x0 - 20, y0 + 120, 60)
    if c.t > 1.0: star(x1 + 10, y0 + 40, 45)
    if c.t > 1.2:  # o‘q
        ax, ay = W * 0.12, H * 0.78; bx, by = x0 + 40, (y0 + y1) / 2
        d.line([(ax + jit(), ay + jit()), ((ax + bx) / 2 + jit(), ay - 80 + jit()), (bx + jit(), by + jit())], fill=WH, width=9, joint='curve')
        d.line([(bx - 50 + jit(), by + 10 + jit()), (bx + jit(), by + jit()), (bx - 20 + jit(), by + 55 + jit())], fill=WH, width=9)
    if c.t > 1.4:  # boshi atrofida aylana
        r = (x1 - x0) * 0.32; cx = (x0 + x1) / 2; cy = y0 + r * 0.9
        d.arc((cx - r * 1.25 + jit(), cy - r + jit(), cx + r * 1.25 + jit(), cy + r * 1.05 + jit()), 200, 520, fill=(255, 90, 90), width=9)
    if c.text and c.t > 1.0:
        ft = fit_font(F_OSW, c.text, W * 0.8, 130, 'Bold'); txt = c.text
        tx, ty = W / 2 + jit(), H * 0.12 + jit()
        d.text((tx, ty), txt, font=ft, fill=(255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0))
        tw = tsize(d, txt, ft)[0]
        pts = [(W / 2 - tw / 2 + k * tw / 12, ty + 80 + 12 * math.sin(k * 1.7) + jit()) for k in range(13)]
        d.line(pts, fill=WH, width=8, joint='curve')
    return f

def fx_vertigo(c):
    W, H = c.W, c.H
    if c.plate is None or c.src.video: c.plate = clean_plate(c.frame, c.mask)
    u = smooth(seg(c.t, 0.2, c.D - 0.3))
    x0, y0, x1, y1 = c.bbox; cx = (x0 + x1) / 2; cy = (y0 + y1) / 2
    zb = 1.0 + 0.9 * u   # fon kattalashadi
    zs = 1.0 + 0.12 * u  # odam deyarli o‘zgarmaydi
    b = zoom(c.plate, zb, cx, cy)
    f = b.copy()
    s = scale_img(c.frame, zs); m = scale_img(c.mask, zs)
    ox = cx - cx * zs; oy = cy - cy * zs
    f.paste(s, (int(ox), int(oy)), m)
    vig = c.vig; f = Image.composite(f, Image.new('RGB', (W, H), (0, 0, 0)), vig)
    return f

def fx_cover_story(c):
    W, H = c.W, c.H
    u = ease(seg(c.t, 0, 0.8)); z = 1.12 - 0.12 * smooth(seg(c.t, 0, c.D))
    fr = zoom(c.frame, z); m = zoom(c.mask.convert('RGB'), z).convert('L')
    f = fr.copy(); d = ImageDraw.Draw(f)
    title = (c.text or 'TARIX').upper()
    ft = fit_font(F_SER, title, W * 0.94, 400)
    ty = H * 0.1 - (1 - u) * 300
    d.text((W / 2, ty), title, font=ft, fill=(225, 25, 35), anchor='mm')
    d.text((W * 0.05, H * 0.2), (c.text2 or 'MAXSUS SON · 2026').upper(), font=font(F_BLD, 34), fill=(255, 255, 255), anchor='lm', stroke_width=2, stroke_fill=(0, 0, 0))
    f.paste(fr, (0, 0), m)  # odam sarlavha ustida
    d = ImageDraw.Draw(f)
    heads = c.items or ['Yilning eng yaxshi ustozi', '100 000 savol bazasi', 'Olimpiada sirlari', 'Milliy sertifikat: 5 maslahat']
    for k, h in enumerate(heads):
        a = ease(seg(c.t, 0.6 + k * 0.25, 1.0 + k * 0.25))
        if a <= 0: continue
        y = H * 0.42 + k * H * 0.085; x = W * 0.05 - (1 - a) * W * 0.6
        d.rectangle((x, y - 6, x + 10, y + 60), fill=GOLD)
        d.text((x + 26, y + 26), h, font=fit_font(F_BLK, h, W * 0.5, 50), fill=(255, 255, 255), anchor='lm', stroke_width=3, stroke_fill=(0, 0, 0))
    if c.t > 1.4:
        bx, by = W * 0.76, H * 0.88
        d.rectangle((bx, by, bx + W * 0.18, by + H * 0.06), fill=(255, 255, 255))
        g = random.Random(3)
        x = bx + 10
        while x < bx + W * 0.18 - 10:
            w = g.choice([2, 3, 5]); d.rectangle((x, by + 8, x + w, by + H * 0.045), fill=(0, 0, 0)); x += w + g.choice([2, 3, 4])
        d.text((W * 0.05, H * 0.93), '№ 1 · 2026', font=font(F_BLD, 44), fill=(255, 255, 255), anchor='lm', stroke_width=3, stroke_fill=(0, 0, 0))
    return f

def fx_glass_type(c):
    W, H = c.W, c.H
    txt = (c.text or '2026').upper()
    f = c.frame.copy()
    lines = txt.split('\\n') if '\\n' in txt else [txt]
    ft = fit_font(F_BLK, max(lines, key=len), W * 0.94, 520)
    tm = Image.new('L', (W, H), 0); d = ImageDraw.Draw(tm)
    n = len(lines); lh = ft.size * 1.0
    y0 = H * 0.36 - lh * (n - 1) / 2
    # harflar birin-ketin ko‘tariladi
    for li, ln in enumerate(lines):
        tw = tsize(d, ln, ft)[0]; x = W / 2 - tw / 2
        for k, ch in enumerate(ln):
            a = ease(seg(c.t, 0.15 + 0.12 * k, 0.65 + 0.12 * k))
            if a > 0:
                d.text((x, y0 + li * lh + (1 - a) * 180), ch, font=ft, fill=int(255 * a), anchor='lm')
            x += d.textlength(ch, font=ft)
    frost = Image.blend(c.frame.filter(ImageFilter.GaussianBlur(22)), Image.new('RGB', (W, H), (255, 255, 255)), 0.32)
    sh = tm.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .45))
    f.paste((0, 0, 0), (12, 26), sh)
    f.paste(frost, (0, 0), tm)
    edge = ImageChops.subtract(tm, tm.filter(ImageFilter.MinFilter(5)))
    hi = ImageChops.subtract(tm, ImageChops.offset(tm, 4, 6)).filter(ImageFilter.GaussianBlur(1))
    f.paste((255, 255, 255), (0, 0), edge.point(lambda v: int(v * .8)))
    f.paste((255, 255, 255), (0, 0), hi.point(lambda v: int(v * .6)))
    f.paste(c.frame, (0, 0), c.mask)
    return f

FX = {'orbit': fx_orbit, 'couch-wall': fx_couch_wall, 'ui-world': fx_ui_world, 'frame-break': fx_frame_break,
      'digital-zoom': fx_digital_zoom, 'phone-mockup': fx_phone_mockup, 'checklist': fx_checklist,
      'headline-wall': fx_headline_wall, 'zoom-through-cut': fx_zoom_through_cut, 'chart-grow': fx_chart_grow,
      'pull-back-reveal': fx_pull_back_reveal, 'green-screen': fx_green_screen, 'paper-cut': fx_paper_cut,
      'doodle-boil': fx_doodle_boil, 'vertigo': fx_vertigo, 'cover-story': fx_cover_story, 'glass-type': fx_glass_type}
NEED_MASK = {'orbit', 'couch-wall', 'ui-world', 'frame-break', 'digital-zoom', 'headline-wall', 'zoom-through-cut',
             'chart-grow', 'green-screen', 'paper-cut', 'doodle-boil', 'vertigo', 'cover-story', 'glass-type'}
BBOX_ONLY = {'digital-zoom', 'zoom-through-cut'}
DEF_DUR = {'checklist': 6, 'chart-grow': 5.5, 'pull-back-reveal': 5, 'zoom-through-cut': 4, 'digital-zoom': 5}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('fx', choices=sorted(FX)); ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--text'); ap.add_argument('--text2'); ap.add_argument('--items')
    ap.add_argument('--imgs', nargs='*', default=[]); ap.add_argument('--bg'); ap.add_argument('--next')
    ap.add_argument('--x', type=float); ap.add_argument('--y', type=float)
    ap.add_argument('--dur', type=float); ap.add_argument('--size', default='1080x1920'); ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--model', default='u2net_human_seg'); ap.add_argument('--music')
    ap.add_argument('--mask-every', type=int, default=2, help='videoda niqob har N kadrda (bbox uchun – 15)')
    ap.add_argument('--fy', type=float, default=0.5, help='rasmni vertikal kesish nuqtasi 0..1')
    a = ap.parse_args()
    W, H = map(int, a.size.split('x')); FPS = a.fps
    D = a.dur or DEF_DUR.get(a.fx, 4.5)
    if a.src.lower().endswith(VEXT):
        L = video_len(a.src)
        if L and not a.dur: D = min(L, 15)
        elif L: D = min(D, L)
    NF = int(D * FPS)
    src = Source(a.src, W, H, FPS, D, 0.5, a.fy)
    c = C(); c.W, c.H, c.D, c.src = W, H, D, src
    c.text = a.text; c.text2 = a.text2; c.items = [s.strip() for s in a.items.split('|')] if a.items else None
    c.x, c.y = a.x, a.y
    c.pics_full = [cover(ImageOps.exif_transpose(Image.open(p)).convert('RGB'), W, H) for p in a.imgs]
    c.pics = c.pics_full
    c.tiles = {}; c.phone = None; c.outline = None; c.contour = None; c.plate = None
    first = src.get(0)
    need = a.fx in NEED_MASK
    mask0 = mask_of(first, a.model) if need else Image.new('L', (W, H), 0)
    c.bbox = bbox_of(mask0) if need else (W * .3, H * .2, W * .7, H * .9)
    # effektga xos tayyorgarlik
    if a.fx == 'orbit':
        f0 = osw(W * 0.06)
        cols = [(255, 255, 255), GOLD, (255, 90, 90), (110, 190, 255)]
        items = c.items or ['TARIX', '2026', 'BILIM', 'TEST', 'OLIMPIADA', 'REYTING', 'SERTIFIKAT', 'XRONOLOGIYA']
        c.cards = [card(t, f0, fg=(15, 15, 25), bg=cols[k % 4], r=24) for k, t in enumerate(items)]
        if c.pics:
            c.thumbs = []
            for p in c.pics:
                th = cover(p, int(W * .26), int(W * .34)); fr = Image.new('RGBA', (th.width + 16, th.height + 16), (255, 255, 255, 255))
                fr.paste(th, (8, 8)); c.thumbs.append(fr)
    if a.fx == 'ui-world':
        items = c.items or ['🔔 Yangi test qo‘shildi', '+120 ball', 'Reyting: 1-o‘rin', 'Obuna bo‘lish', '12.4K ♥', 'Javob to‘g‘ri!']
        items = [s.replace('🔔 ', '').replace(' ♥', '') for s in items]
        pos = [(0.27, 0.16, False), (0.78, 0.27, True), (0.22, 0.47, True), (0.78, 0.58, False), (0.25, 0.74, False), (0.75, 0.86, False)]
        styles = [((25, 25, 35), (255, 255, 255)), ((255, 255, 255), (40, 110, 240)), ((20, 20, 20), GOLD),
                  ((255, 255, 255), (230, 40, 70)), ((255, 255, 255), (30, 30, 40)), ((255, 255, 255), (30, 170, 80))]
        c.ui = []
        for k, t in enumerate(items):
            fg, bg = styles[k % len(styles)]; p = pos[k % len(pos)]
            c.ui.append({'im': card(t, font(F_BLD, W * 0.045), fg=fg, bg=bg, pad=(36, 26), r=40), 'pos': p[:2], 'behind': p[2]})
    if a.fx == 'frame-break':
        c.blurbg = darken(first.filter(ImageFilter.GaussianBlur(40)), 0.35)
    if a.fx == 'phone-mockup':
        c.gbg = grad(W, H, (30, 20, 70), (230, 90, 120))
    if a.fx == 'chart-grow':
        tm = Image.new('L', (W, H), 0); ImageDraw.Draw(tm).rectangle((0, 0, W, int(H * 0.38) - 80), fill=255)
        c.topmask = tm.filter(ImageFilter.GaussianBlur(40))
    if a.fx == 'pull-back-reveal':
        pool = c.pics_full or []
        tw, th = W, H; gap = 60; n = 5
        CW, CH = n * (tw + gap), n * (th + gap)
        sc = 0.25
        mos = Image.new('RGB', (int(CW * sc), int(CH * sc)), (20, 18, 24))
        sw, shh = int(tw * sc), int(th * sc)
        k = 0
        for r in range(n):
            for q in range(n):
                if r == n // 2 and q == n // 2: continue
                im = pool[k % len(pool)] if pool else ImageOps.colorize(ImageOps.grayscale(first), (10, 10, 30), [(255, 200, 90), (130, 200, 255), (250, 130, 170)][k % 3])
                mos.paste(cover(im, sw, shh), (int(q * (tw + gap) * sc + gap * sc / 2), int(r * (th + gap) * sc + gap * sc / 2)))
                k += 1
        c.mosaic = mos.resize((CW, CH), Image.BILINEAR); c.tile_wh = (tw, th)
    if a.fx == 'green-screen':
        c.bgimg = cover(ImageOps.exif_transpose(Image.open(a.bg)).convert('RGB'), W, H) if a.bg else grad(W, H, (10, 30, 80), (250, 150, 60))
    if a.fx == 'paper-cut':
        rng = np.random.default_rng(1); n = rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32)
        n = np.asarray(Image.fromarray(((n * 20) + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)
        base = np.array([240, 190, 90], np.float32)
        c.paper = Image.fromarray((base[None, None, :] * (0.88 + (n[..., None] - 128) / 900)).clip(0, 255).astype(np.uint8))
    if a.fx == 'vertigo':
        v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse((-W * .25, -H * .15, W * 1.25, H * 1.15), fill=255)
        c.vig = v.filter(ImageFilter.GaussianBlur(160))
    nxt = None
    if a.fx == 'zoom-through-cut':
        nxt = Source(a.next, W, H, FPS, D) if a.next else (Source(a.imgs[0], W, H, FPS, D) if a.imgs else None)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    aud = a.music or (a.src if src.video else None)
    if aud: cmd += ['-i', aud, '-map', '0:v', '-map', '1:a?', '-c:a', 'aac', '-b:a', '192k', '-shortest']
    cmd += ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'medium', a.out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last = first
    for i in range(NF):
        c.i = i; c.t = i / FPS
        fr = src.get(i) or last; last = fr
        c.frame = fr
        if need:
            every = 15 if a.fx in BBOX_ONLY else max(1, a.mask_every)
            if not src.video or i == 0: c.mask = mask0
            elif i % every == 0: c.mask = mask_of(fr, a.model)
            if src.video and i % 15 == 0: c.bbox = bbox_of(c.mask)
        if nxt is not None: c.next_frame = nxt.get(max(0, i - int(D * 0.45 * FPS))) or nxt.get(0)
        elif a.fx == 'zoom-through-cut': c.next_frame = ImageOps.mirror(fr)
        out = FX[a.fx](c)
        ff.stdin.write(out.convert('RGB').tobytes())
    ff.stdin.close(); ff.wait()
    print('ok', a.out, f'{D:.1f}s')

if __name__ == '__main__':
    main()
