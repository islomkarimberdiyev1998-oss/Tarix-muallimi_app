"""«Orbita» reklama videosi: qahramon atrofida darslik muqovalari va bo‘lim kartalari aylanadi.

python3 orbita.py <papka>  — papkada boy0..3.png, old0..3.png (1080×1080 reaksiyalar), *_m.png (qahramon niqobi,
rembg «isnet-anime»). Natija: <papka>/orbita.mp4 (musiqa – music.py).
"""
import base64, io, json, math, os, re, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '../../..'))
D = os.path.abspath(sys.argv[1])
W, H, FPS, TOP = 1080, 1920, 30, 500
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font = lambda n: ImageFont.truetype(FB, n)

s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
COV = json.loads(re.search(r'const COV=(\{.*?\});?\n', s, re.S).group(1).rstrip(';'))


def emoji(ch, size):
    im = Image.new('RGBA', (160, 160))
    ImageDraw.Draw(im).text((8, 8), ch, font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), embedded_color=True)
    return im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)


def rounded(im, r, border, col):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    im = im.convert('RGBA')
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, outline=col, width=border)
    im.putalpha(m)
    return im


def book(key, col):
    im = Image.open(io.BytesIO(base64.b64decode(COV[key].split(',', 1)[1]))).convert('RGB')
    im = im.resize((200, 280), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    g = key.split(':')[1] + '-sinf'
    d.rounded_rectangle((45, 236, 155, 272), 14, fill=(10, 18, 48))
    d.text((100, 254), g, font=font(22), fill=col, anchor='mm')
    return rounded(im, 16, 6, col)


def section(ic, title, c1, c2):
    im = Image.new('RGB', (340, 250))
    d = ImageDraw.Draw(im)
    for y in range(250):
        d.line((0, y, 340, y), fill=tuple(int(a + (b - a) * y / 249) for a, b in zip(c1, c2)))
    im = im.convert('RGBA')
    im.alpha_composite(emoji(ic, 110), (115, 30))
    d = ImageDraw.Draw(im)
    n = 36
    while d.textlength(title, font=font(n)) > 310:
        n -= 1
    d.text((170, 192), title, font=font(n), fill='white', anchor='mm')
    return rounded(im, 30, 7, (255, 255, 255))


KEYS = [k.split(':', 1)[1] for k in COV if k.startswith('eski:')]
ESKI = [book('eski:' + k, (255, 201, 60)) for k in KEYS]
YANGI = [book('yangi:' + k, (84, 232, 205)) for k in KEYS]
SECS = [section('🏆', 'Milliy sertifikat', (245, 166, 35), (190, 90, 10)),
        section('🎓', 'Attestatsiya', (72, 126, 235), (32, 60, 150)),
        section('🧩', 'Qiziqarli tarix', (170, 90, 225), (90, 35, 140)),
        section('📚', 'Metodika', (38, 176, 130), (12, 100, 80))]

fade = Image.new('L', (W, W), 255)
fd = ImageDraw.Draw(fade)
for y in range(130):
    fd.line((0, y, W, y), fill=int(255 * y / 130))
    fd.line((0, W - 1 - y, W, W - 1 - y), fill=int(255 * y / 130))
SCENES = {}
for who in ('boy', 'old'):
    for i in range(4):
        q = Image.open(f'{D}/{who}{i}.png').convert('RGB')
        m = Image.open(f'{D}/{who}{i}_m.png').convert('L')
        bg = q.resize((1, 24)).resize((W, H), Image.BICUBIC)  # xona rangidagi silliq fon
        bg = ImageEnhance.Brightness(bg).enhance(0.75)
        bg.paste(q, (0, TOP), fade)
        cut = q.convert('RGBA')
        cut.putalpha(m)
        SCENES[who, i] = (bg.convert('RGBA'), cut)

# ===== jonlantirish: soch tebranishi, qahramon atrofida nur, fonda uchqunlar =====
NOW = 0.0
LIVE = {}


def prepare(key):
    who, i = key
    bg, cut = SCENES[key]
    q = np.array(Image.open(f'{D}/{who}{i}.png').convert('RGB'))
    a = np.array(cut.getchannel('A'))
    # soch siljiganda ostidan asl nusxa ko‘rinmasligi uchun fonda qahramon o‘rni to‘ldiriladi
    hole = cv2.dilate((a > 40).astype(np.uint8) * 255, np.ones((17, 17), np.uint8))
    clean = Image.fromarray(cv2.inpaint(q, hole, 7, cv2.INPAINT_TELEA))
    bg = bg.copy()
    bg.paste(clean, (0, TOP), ImageChops.multiply(fade, Image.fromarray(hole).filter(ImageFilter.GaussianBlur(3))))
    top = int(np.argmax((a > 128).any(axis=1)))  # boshning eng yuqori nuqtasi
    xs = np.where((a[top:top + 90] > 128).any(axis=0))[0]
    cx = (xs.min() + xs.max()) / 2
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    w = np.clip((top + 165 - yy) / 140, 0, 1) * np.clip((230 - np.abs(xx - cx)) / 90, 0, 1)
    halo = Image.fromarray(a).resize((270, 270)).filter(ImageFilter.GaussianBlur(9))
    halo = np.array(halo.resize((W, W), Image.BILINEAR), np.float32) * (1 - a / 255.0)
    halo = Image.fromarray(np.clip(halo * 1.5, 0, 255).astype(np.uint8))
    LIVE[key] = (bg, np.array(cut), xx, yy, w.astype(np.float32), halo)


_R = np.random.default_rng(5)
DUST = [(_R.uniform(0, W), _R.uniform(0, H), _R.uniform(18, 55), _R.uniform(1.6, 4.5), _R.uniform(0, 6.28)) for _ in range(90)]


def sparks(fr, t):
    lay = Image.new('RGBA', (W, H))
    d = ImageDraw.Draw(lay)
    for x, y, v, r, ph in DUST:
        px = (x + 34 * math.sin(t * 0.7 + ph)) % W
        py = (y - v * t) % H
        al = int(70 + 165 * (0.5 + 0.5 * math.sin(t * 3 + ph * 4)))
        d.ellipse((px - r * 3, py - r * 3, px + r * 3, py + r * 3), fill=(255, 205, 110, al // 7))
        d.ellipse((px - r, py - r, px + r, py + r), fill=(255, 236, 180, al))
    # qorong‘i devor bo‘ylab sekin suzuvchi yog‘du
    for j, (col, sp) in enumerate((((90, 140, 255), 0.45), ((255, 180, 90), 0.33))):
        gx = 540 + 420 * math.sin(t * sp + j * 2.4)
        gy = 420 + 160 * math.cos(t * sp * 1.3 + j) + j * 520
        for k in range(6, 0, -1):
            d.ellipse((gx - 55 * k, gy - 55 * k, gx + 55 * k, gy + 55 * k), fill=col + (6,))
    fr.alpha_composite(lay)


def live(who, i, t):
    """Jonlantirilgan (fon, qahramon) juftligi."""
    if (who, i) not in LIVE:
        prepare((who, i))
    bg, cut, xx, yy, w, halo = LIVE[who, i]
    dx = w * (6.0 * math.sin(t * 2.6) + 3.0 * np.sin(t * 5.1 + yy / 22))
    dy = w * (2.5 * np.sin(t * 3.4 + xx / 30))
    moved = Image.fromarray(cv2.remap(cut, xx - dx.astype(np.float32), yy - dy.astype(np.float32), cv2.INTER_LINEAR))
    fr = bg.copy()
    sparks(fr, t)
    glow = Image.new('RGBA', (W, W), (255, 196, 110, 0))
    glow.putalpha(halo.point(lambda p: int(p * (0.62 + 0.28 * math.sin(t * 2.2)))))
    fr.alpha_composite(glow, (0, TOP))
    return fr, moved

# (boshlanishi, davomi)
P1, P2, P3, P4, END = 0.0, 7.5, 15.0, 25.4, 29.5


def back(t):
    t = min(1, max(0, t)) - 1
    return 1 + 2.7 * t ** 3 + 1.7 * t ** 2


def title(fr, text, sub, col, age):
    d = ImageDraw.Draw(fr)
    y = int(250 - 60 * (1 - min(1, age / 0.35)))
    n = 76
    while d.textlength(text, font=font(n)) > 1000:
        n -= 2
    d.text((540, y), text, font=font(n), fill=col, anchor='mm', stroke_width=6, stroke_fill=(8, 14, 38))
    d.text((540, y + 90), sub, font=font(38), fill='white', anchor='mm', stroke_width=4, stroke_fill=(8, 14, 38))


def orbit(who, react, cards, ages, t, rx, ry, cy, speed):
    fr, cut = live(who, react, NOW)
    items = []
    for i, (c, age) in enumerate(zip(cards, ages)):
        if age < 0:
            continue
        a = 2 * math.pi * i / len(cards) + speed * t + math.pi / 2
        k = back(age / 0.5)
        x = 540 + rx * math.cos(a) * k
        y = cy + ry * math.sin(a) * k + 40 * math.cos(a)
        depth = math.sin(a)
        sc = (0.8 + 0.22 * depth) * max(0.05, k)
        items.append((depth, x, y, sc, c))
    items.sort(key=lambda v: v[0])

    def put(v):
        depth, x, y, sc, c = v
        im = c.resize((max(2, int(c.width * sc)), max(2, int(c.height * sc))), Image.BILINEAR)
        if depth < 0:
            al = im.getchannel('A')
            im = ImageEnhance.Brightness(im).enhance(1 + 0.45 * depth)
            im.putalpha(al)
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        sh.putalpha(im.getchannel('A').point(lambda p: p // 3))
        pos = (int(x - im.width / 2), int(y - im.height / 2))
        fr.alpha_composite(sh, (max(0, pos[0] + 10), max(0, pos[1] + 14)))
        fr.alpha_composite(im, (max(0, pos[0]), max(0, pos[1])))

    for v in items:
        if v[0] < 0:
            put(v)
    fr.alpha_composite(cut, (0, TOP))
    for v in items:
        if v[0] >= 0:
            put(v)
    return fr


def footer(fr):
    d = ImageDraw.Draw(fr)
    d.text((540, 1800), '@Tarixustoz_bot', font=font(46), fill=(255, 201, 60), anchor='mm', stroke_width=4, stroke_fill=(8, 14, 38))


def frame(t):
    global NOW
    NOW = t
    if t < P2:
        u = t - P1
        fr = orbit('boy', 0 if u < 3.7 else 1, ESKI, [u - 0.3 - i * 0.3 for i in range(12)], u, 450, 250, 1270, 0.75)
        title(fr, 'ESKI DARSLIKLAR', '5–11-sinf testlari', (255, 201, 60), u)
    elif t < P3:
        u = t - P2
        fr = orbit('boy', 2 if u < 3.7 else 3, YANGI, [u - 0.1 - i * 0.3 for i in range(12)], u, 450, 250, 1270, -0.75)
        title(fr, 'YANGI DARSLIKLAR', '5–11-sinf testlari', (84, 232, 205), u)
    elif t < P4:
        u = t - P3
        k = min(3, int(u / 2.6))
        # yangi karta old tomondan kiradi
        big = [c.resize((408, 300), Image.LANCZOS) for c in SECS]
        sp = 1.5 * math.pi / 2.6  # har bir yangi karta segment o‘rtasida oldinga chiqadi
        fr = orbit('old', k, big, [u - i * 2.6 for i in range(4)], u - 1.3, 390, 270, 1290, sp)
        name, sub = [('MILLIY SERTIFIKAT', 'sinov variantlari'), ('ATTESTATSIYA', 'o‘qituvchilar uchun'),
                     ('QIZIQARLI TARIX', 'o‘yin va jumboqlar'), ('METODIKA', 'tarix fani metodikasi')][k]
        title(fr, name, sub, (255, 255, 255), u - k * 2.6)
    else:
        u = t - P4
        cards = ESKI[::3] + SECS[:2] + YANGI[::3] + SECS[2:]
        cards = [c if c.width < 300 else c.resize((200, 148), Image.LANCZOS) for c in cards]
        fr = orbit('boy', 1, cards, [u - i * 0.06 for i in range(len(cards))], u, 450, 260, 1270, 1.0)
        title(fr, 'TARIX MUALLIMI', 'Hammasi bitta ilovada!', (255, 201, 60), u)
    footer(fr)
    # sahna almashganda oq chaqnash
    for p in (P2, P3, P4):
        if 0 <= t - p < 0.2:
            fr = Image.blend(fr, Image.new('RGBA', fr.size, 'white'), 0.75 * (1 - (t - p) / 0.2))
    return fr.convert('RGB')


if __name__ == '__main__':
    if len(sys.argv) > 2:  # tekshirish uchun alohida kadrlar
        for x in sys.argv[2:]:
            frame(float(x)).save(f'{D}/k{x}.jpg')
        sys.exit()
    subprocess.run([sys.executable, os.path.join(HERE, 'music.py'), str(END), str(P4)], cwd=D, check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-i', f'{D}/music.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{D}/orbita.mp4'],
                         stdin=subprocess.PIPE)
    for n in range(int(END * FPS)):
        p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    print(f'{D}/orbita.mp4')
