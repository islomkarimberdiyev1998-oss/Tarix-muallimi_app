"""«Orbita» – to‘liq tanishtiruv videosi (7 sahna). python3 orbita2.py <papka> [t …]  → <papka>/orbita2.mp4

Papka tarkibi orbita.py dagidek. SVG ikonkalar (img/qz, img/met) playwright bilan PNG qilinadi.
"""
import json, math, os, random, subprocess, sys
from PIL import Image, ImageDraw
import orbita as O
from orbita import D, W, H, FPS, ROOT, HERE, TOP, font, emoji, rounded, orbit, back

GOLD, TEAL, PINK, WHITE, INK = (255, 201, 60), (84, 232, 205), (255, 92, 138), (255, 255, 255), (10, 18, 48)
QZ = [('qz_shaxmat', 'Shaxmat', 'shaxmat'), ('qz_shashka', 'Shashka', 'shashka'), ('qz_jumanji', 'Tarixiy Jumanji', 'jumanji'),
      ('qz_mantiq', 'Tarixiy mantiq', 'mantiq'), ('qz_davlat', 'Tarixiy davlat', 'davlat'), ('qz_tshaxs', 'Tarixiy shaxs', 'shaxs'),
      ('qz_hayoq', 'Ha / Yo‘q', 'hayoq'), ('qz_yozma', 'Yozma savollar', 'yozma'), ('qz_flesh', 'Fleshkard', 'flesh'),
      ('qz_yil', 'Yillar – voqealar', 'yil'), ('qz_obida', 'Tarixiy obidalar', 'obida'), ('qz_xarita', 'Tarixiy xarita', 'xarita'),
      ('qz_shaxs', 'Shaxslar ishlari', 'shaxs'), ('qz_yolak', 'Shaxslar yo‘lagi', 'yolak'), ('qz_xrono', 'Xronogame', 'xrono'),
      ('qz_kross', 'Krossvord', 'kross'), ('qz_atama', 'Atamalar', 'atama'), ('qz_anag', 'Anagramma', 'anagram'), ('qz_soz', 'Cheynvord', 'soz')]
MET = ['5', '6', '7j', '7u', '8j', '8u', '9j', '9u', '10j', '10u', '11j', '11u']


def rasterize():
    jobs = [(os.path.join(ROOT, f'img/qz/{i}.svg'), f'{D}/i_{i}.png', 200, 200) for _, _, i in QZ]
    jobs += [(os.path.join(ROOT, f'img/met/{m}.svg'), f'{D}/m_{m}.png', 200, 280) for m in MET]
    js = ("const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          f"for(const [s,o,w,h] of {json.dumps(jobs)}){{await p.setViewportSize({{width:w,height:h}});"
          "const u='data:image/svg+xml;base64,'+fs.readFileSync(s).toString('base64');"
          "await p.setContent(`<body style=\"margin:0\"><img src=\"${u}\" style=\"width:100vw;height:100vh;object-fit:contain\">`);"
          "await p.screenshot({path:o,omitBackground:true})}await b.close()})()")
    subprocess.run(['node', '-e', js], check=True)


rasterize()


def qzcard(title, icon):
    im = Image.new('RGBA', (260, 250), (38, 22, 82, 255))
    ic = Image.open(f'{D}/i_{icon}.png').convert('RGBA').resize((150, 150))
    im.alpha_composite(ic, (55, 20))
    d = ImageDraw.Draw(im)
    n = 30
    while d.textlength(title, font=font(n)) > 236:
        n -= 1
    d.text((130, 212), title, font=font(n), fill=WHITE, anchor='mm')
    return rounded(im, 30, 7, GOLD)


QCARDS = [qzcard(t, i) for _, t, i in QZ]
METC = [rounded(Image.open(f'{D}/m_{m}.png').convert('RGB'), 16, 6, (255, 143, 107)) for m in MET]
BIG = [c.resize((370, 272), Image.LANCZOS) for c in (O.section('🏅', 'Milliy sertifikat', (80, 150, 255), (35, 70, 170)),
                                                      O.section('🎓', 'Attestatsiya', (167, 139, 250), (90, 60, 180)),
                                                      O.section('🏆', 'Fan olimpiadasi', (245, 180, 30), (180, 100, 0)),
                                                      O.section('👩‍🏫', 'Metodika', (255, 143, 107), (190, 80, 50)))]


def wrap(d, text, f, maxw):
    out = ['']
    for w in text.split():
        t = (out[-1] + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw or not out[-1]:
            out[-1] = t
        else:
            out.append(w)
    return out


def text(fr, y, s, size, col, maxw=990, stroke=6):
    """Markazlangan, kerak bo‘lsa bir necha qatorli matn; keyingi y ni qaytaradi."""
    d = ImageDraw.Draw(fr)
    f = font(size)
    for line in wrap(d, s, f, maxw):
        d.text((540, y), line, font=f, fill=col, anchor='mm', stroke_width=stroke, stroke_fill=INK)
        y += int(size * 1.22)
    return y


def pill(fr, cy, s, size, bg, fg, age, ic=None):
    if age < 0:
        return
    k = max(0.05, back(age / 0.35))
    f = font(size)
    tw = ImageDraw.Draw(fr).textlength(s, font=f)
    iw = size + 22 if ic else 0
    im = Image.new('RGBA', (int(tw + iw + 70), int(size * 1.9)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.height // 2, fill=bg, outline=WHITE, width=4)
    if ic:
        im.alpha_composite(emoji(ic, size + 6), (30, (im.height - size - 6) // 2))
    d.text((35 + iw + tw / 2, im.height / 2), s, font=f, fill=fg, anchor='mm')
    im = im.resize((max(2, int(im.width * k)), max(2, int(im.height * k))), Image.BILINEAR)
    fr.alpha_composite(im, (max(0, 540 - im.width // 2), int(cy - im.height / 2)))


def sticker(fr, ch, x, y, size, age):
    if age >= 0:
        k = max(0.05, back(age / 0.4))
        s = int(size * k)
        fr.alpha_composite(emoji(ch, max(2, s)), (int(x - s / 2), int(y - s / 2)))


def scene(who, i):
    fr, cut = O.live(who, i, O.NOW)
    fr.alpha_composite(cut, (0, TOP))
    return fr


# sahna boshlanishlari
S0, S1, S2, S3, S4, S5, S6, S7, END = 0, 4.5, 10.5, 17.0, 25.5, 36.5, 45.0, 52.5, 61.0
QSTEP = 0.55


def frame(t):
    O.NOW = t
    foot = True
    if t < S1:
        u = t
        fr = scene('boy', 2)
        d = ImageDraw.Draw(fr)
        for x, y, r, a in ((420, 640, 16, .15), (380, 585, 26, .3)):
            if u > a:
                d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE, outline=INK, width=4)
        if u > 0.45:
            k = max(0.05, back((u - 0.45) / 0.45))
            b = Image.new('RGBA', (980, 460))
            bd = ImageDraw.Draw(b)
            for cx, cy, r in ((150, 250, 140), (300, 140, 135), (500, 120, 120), (690, 140, 135), (830, 250, 140), (680, 340, 110), (480, 345, 115), (280, 340, 110)):
                bd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE)
            bd.rectangle((150, 140, 830, 340), fill=WHITE)
            for j, (s, c) in enumerate((('Birinchi savol:', PINK), ('«Tarix muallimi»ning', INK), ('o‘zi qanday', INK), ('xususiyatlari bor????', (210, 40, 60)))):
                bd.text((490, 105 + j * 78), s, font=font(52 if j else 40), fill=c, anchor='mm')
            b = b.resize((int(980 * k), int(460 * k)), Image.BILINEAR)
            fr.alpha_composite(b, (540 - b.width // 2, 320 - b.height // 2))
    elif t < S2:
        u = t - S1
        fr = orbit('boy', 1, O.ESKI, [u - 0.2 - i * 0.22 for i in range(12)], u, 450, 250, 1270, 0.75)
        y = text(fr, 190, 'I. Mukammal ESKI darslik testlari', 66, GOLD)
        text(fr, y + 10, '5–11-sinflar', 52, WHITE)
        pill(fr, 520, 'BU SUPER!', 66, (230, 60, 40), WHITE, u - 1.8, '🔥')
    elif t < S3:
        u = t - S2
        fr = orbit('boy', 3, O.YANGI, [u - 0.2 - i * 0.22 for i in range(12)], u, 450, 250, 1270, -0.75)
        pill(fr, 150, 'JUDA MUHIM!', 62, (230, 30, 100), WHITE, u, '❗')
        y = text(fr, 260, 'II. Yangi darsliklardan mavzulashgan', 54, TEAL)
        y = text(fr, y, 'milliy sertifikat ko‘rinishida', 54, GOLD)
        text(fr, y, 'ZO‘R TESTLAR', 70, PINK)
    elif t < S4:
        u = t - S3
        k = min(4, int(u / 1.5))
        if k < 4:
            sp = 1.5 * math.pi / 1.5
            fr = orbit('old', k, BIG, [u - i * 1.5 for i in range(4)], u - 0.75, 380, 270, 1290, sp)
            name = ['Milliy sertifikat savollari', 'Attestatsiya savollari', 'Fan olimpiadasi savollari', 'Metodika bo‘limi'][k]
        else:
            v = u - 6
            fr = orbit('old', 3, METC, [v - i * 0.08 for i in range(12)], v, 450, 250, 1270, 1.0)
            name = 'Metodika: 5–11-sinflar'
        y = text(fr, 220, 'III.', 54, WHITE)
        text(fr, y + 20, name, 62, GOLD if k < 3 else (255, 143, 107))
    elif t < S5:
        u = t - S4
        n = len(QCARDS)
        k = min(n - 1, max(0, int(u / QSTEP)))
        # oxirgi qo‘shilgan karta har doim oldinda
        ang = 2 * math.pi / n
        sp = -ang / QSTEP
        fr = orbit('boy', (int(u / 2.75)) % 4, QCARDS, [u - i * QSTEP for i in range(n)], max(0, u - 0.3), 440, 300, 1230, sp)
        y = text(fr, 190, 'IV. QIZIQARLI TARIX', 72, (244, 114, 182))
        pill(fr, y + 40, QZ[k][1], 58, (80, 40, 160), WHITE, u - k * QSTEP)
    elif t < S6:
        u = t - S5
        fr = scene('old', 1 if u < 4 else 3)
        if u < 5.2:
            y = text(fr, 200, 'V. REYTINGLAR', 76, GOLD)
            text(fr, y, 'kim birinchi?', 46, WHITE)
            panel = Image.new('RGBA', (860, 620), (10, 18, 48, 235))
            pd = ImageDraw.Draw(panel)
            R = random.Random(7)
            off = max(0, u - 1.0) * 190
            for i in range(20):
                ry = 20 + i * 100 - off
                if -100 < ry < 620 and u > 0.12 * i:
                    pd.rounded_rectangle((20, ry, 840, ry + 86), 22, fill=[(122, 90, 0), (90, 100, 120), (120, 70, 35)][i] if i < 3 else (32, 46, 96))
                    pd.text((80, ry + 43), f'{i + 1}', font=font(44), fill=WHITE, anchor='mm')
                    if i < 3 and ry + 13 >= 0:
                        panel.alpha_composite(emoji(['🥇', '🥈', '🥉'][i], 60), (130, int(ry + 13)))
                    pd.rounded_rectangle((215, ry + 30, 215 + R.randint(220, 380), ry + 56), 12, fill=(150, 165, 210))
                    pd.text((820, ry + 43), f'{5000 - i * 180 - R.randint(0, 90)} ball', font=font(36), fill=GOLD, anchor='rm')
                else:
                    R.randint(0, 1)
            fr.alpha_composite(rounded(panel, 36, 6, GOLD), (110, 1090))
        else:
            v = u - 5.2
            text(fr, 220, 'VA YANA!', 80, GOLD)
            pill(fr, 1200, 'Viktorinalar', 68, (180, 120, 0), WHITE, v, '🏆')
            pill(fr, 1360, 'Diagnostik testlar', 62, (220, 90, 20), WHITE, v - 0.5, '🎯')
            pill(fr, 1520, 'Tezkor quiz', 66, (200, 40, 80), WHITE, v - 1.0, '⚡')
    elif t < S7:
        u = t - S6
        fr = scene('boy', 1 if u < 3.5 else 3)
        sticker(fr, '👍', 890, 1000 + 14 * math.sin(u * 6), 250, u)
        text(fr, 180, 'VI. Xullas, aslo', 58, WHITE)
        text(fr, 270, 'YUTQAZMAYSIZ!', 96, GOLD)
        text(fr, 385, 'Sizni eng kuchli…', 48, TEAL)
        for j, (ic, s, bg) in enumerate((('💪', 'raqobat', (210, 50, 70)), ('📚', 'bilim', (40, 100, 220)), ('🎯', 'tayyorgarlik', (20, 140, 100)), ('🧠', 'fikrlash', (140, 60, 190)))):
            pill(fr, 1230 + j * 118, s, 54, bg, WHITE, u - 1.0 - j * 0.6, ic)
        pill(fr, 1710, 'sizni kutmoqda!', 58, (240, 150, 0), WHITE, u - 3.8, '🚀')
        foot = False
    else:
        u = t - S7
        foot = False
        fr = scene('old', 3 if u > 4 else 1)
        rnd = random.Random(3)
        d = ImageDraw.Draw(fr)
        if u > 3.8:  # konfetti
            for i in range(110):
                x, v0, sp = rnd.randint(0, W), rnd.random(), rnd.randint(350, 800)
                y = (u - 3.8) * sp - v0 * 900
                if 0 < y < H:
                    d.rectangle((x, y, x + 12, y + 20), fill=rnd.choice([GOLD, TEAL, PINK, WHITE]))
        text(fr, 140, 'VII. MANZILIMIZ', 76, GOLD)
        pill(fr, 280, 'Kanal: @tarix_muallimi', 54, (30, 110, 220), WHITE, u - 0.4, '📢')
        pill(fr, 400, 'Bot: @Tarixustoz_bot', 54, (110, 60, 200), WHITE, u - 1.0, '🤖')
        if u > 1.4:
            sticker(fr, '👇', 870, 560 + 30 * abs(math.sin(u * 4)), 180, u - 1.4)
        if u > 2.2:
            cols = [(255, 92, 92), (255, 160, 40), (255, 220, 60), (90, 220, 110), (80, 200, 255), (150, 130, 255), (255, 110, 200)]
            d = ImageDraw.Draw(fr)
            s, f = 'Sizlarni kutamiz!', font(80)
            x = 540 - d.textlength(s, font=f) / 2
            for i, c in enumerate(s):
                d.text((x, 1300 + 12 * math.sin(u * 5 + i * 0.5)), c, font=f, fill=cols[(i + int(u * 6)) % 7], anchor='lm', stroke_width=6, stroke_fill=INK)
                x += d.textlength(c, font=f)
        if u > 3.2:
            text(fr, 1420, 'Barcha-barchasi', 56, WHITE)
        pill(fr, 1540, 'BEEPUUUL!', 96, (230, 30, 100), WHITE, u - 3.8, '🎉')
        if u > 4.8:
            pill(fr, 1740, 'BOSHLANG', 80 + int(5 * math.sin(u * 7)), (20, 160, 90), WHITE, u - 4.8, '🚀')
    if foot:
        O.footer(fr)
    for p in (S1, S2, S3, S4, S5, S6, S7):
        if 0 <= t - p < 0.2:
            fr = Image.blend(fr, Image.new('RGBA', fr.size, 'white'), 0.7 * (1 - (t - p) / 0.2))
    return fr.convert('RGB')


if __name__ == '__main__':
    if len(sys.argv) > 2:
        ims = [frame(float(x)).resize((270, 480)) for x in sys.argv[2:]]
        sheet = Image.new('RGB', (270 * 6, 480 * ((len(ims) + 5) // 6)))
        for i, im in enumerate(ims):
            sheet.paste(im, (i % 6 * 270, i // 6 * 480))
        sheet.save(f'{D}/k2.jpg')
        sys.exit()
    subprocess.run([sys.executable, os.path.join(HERE, 'music.py'), str(END), str(S6)], cwd=D, check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-i', f'{D}/music.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{D}/orbita2.mp4'],
                         stdin=subprocess.PIPE)
    for n in range(int(END * FPS)):
        p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    print(f'{D}/orbita2.mp4')
