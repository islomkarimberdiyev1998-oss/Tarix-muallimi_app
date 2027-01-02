#!/usr/bin/env python3
"""Milliy sertifikat sahifasi foni: bezak sertifikatlar («NAMUNA», shaxsiy ma’lumot, gerb, imzo, QR yo‘q).
python3 jimi/fon_sert.py → img/fon/milliy.jpg"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = '/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf'
F = lambda n, b=True: ImageFont.truetype(FD % ('-Bold' if b else ''), n)
W, H, CW, CH = 780, 1688, 360, 504
INK, GOLD = (60, 46, 20), (190, 160, 90)


def star(d, x, y, r, col):
    for a in (0, 1):
        q = r * (1 if a == 0 else .72)
        p = [(x, y - q), (x + q, y), (x, y + q), (x - q, y)] if a == 0 else [(x - q, y - q), (x + q, y - q), (x + q, y + q), (x - q, y + q)]
        d.polygon(p, outline=col, width=3)


def cert(level, score):
    im = Image.new('RGB', (CW, CH), (236, 222, 180))
    d = ImageDraw.Draw(im)
    for x in range(0, CW, 40):
        d.line([x, 0, x, CH], fill=(242, 231, 196))
    for y in range(0, CH, 40):
        d.line([0, y, CW, y], fill=(242, 231, 196))
    d.rectangle([10, 10, CW - 11, CH - 11], outline=GOLD, width=3)
    d.rectangle([18, 18, CW - 19, CH - 19], outline=(255, 250, 232), width=2)
    for i in range(3):  # burchak naqshlari
        for j in range(3 - i):
            star(d, CW - 40 - j * 34, 40 + i * 34, 16, (255, 250, 232))
            star(d, 40 + j * 34, CH - 40 - i * 34, 16, (255, 250, 232))
    c = CW // 2
    d.ellipse([c - 34, 48, c + 34, 116], fill=(30, 110, 130), outline=GOLD, width=5)
    d.polygon([(c + r * math.sin(i * math.pi / 5), 82 - r * math.cos(i * math.pi / 5))
               for i, r in ((i, 22 if i % 2 == 0 else 9) for i in range(10))], fill=(255, 222, 120))
    d.text((c, 150), 'MILLIY SERTIFIKAT', font=F(25), fill=INK, anchor='mm')
    d.text((c, 182), 'TARIX FANIDAN', font=F(17), fill=INK, anchor='mm')
    d.line([30, 204, CW - 30, 204], fill=INK, width=3)
    for k, y in enumerate((240, 272, 304)):
        d.text((32, y), ('Familiyasi:', 'Ismi:', 'Fan:')[k], font=F(15, False), fill=INK, anchor='lm')
        d.line([140, y + 8, CW - 32, y + 8], fill=(170, 145, 95), width=1)
    d.text((146, 302), 'Tarix', font=F(15), fill=INK, anchor='lm')
    d.text((c, 366), level, font=F(66), fill=(150, 40, 30), anchor='mm')
    d.text((c, 420), f'Ball: {score}', font=F(19), fill=INK, anchor='mm')
    t = Image.new('RGBA', (CW, 90), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((c, 45), 'NAMUNA', font=F(58), fill=(150, 40, 30, 70), anchor='mm')
    t = t.rotate(22, expand=True, resample=Image.BICUBIC)
    im.paste(t, ((CW - t.width) // 2, 290 - t.height // 2), t)
    return im


def main():
    random.seed(7)
    levels = [('A+', 52), ('A', 45), ('B+', 41), ('B', 37), ('C+', 33), ('C', 29)]
    bg = Image.new('RGB', (W, H), (13, 27, 52))
    n = 0
    for row in range(4):
        for col in range(2):
            card = cert(*levels[n % 6]).convert('RGBA').rotate(random.uniform(-5, 5), expand=True, resample=Image.BICUBIC)
            x = 10 + col * 390 + (CW - card.width) // 2 + 5
            y = 20 + row * 430 + col * 60 - (card.height - CH) // 2
            sh = Image.new('L', (W, H), 0)
            sh.paste(card.split()[3].point(lambda a: a * 3 // 4), (x + 10, y + 12))
            bg.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
            bg.paste(card, (x, y), card)
            n += 1
    ic = Image.new('RGB', (240, 240), (13, 27, 52))
    for lv, sc, ang, x in (('B', 37, 12, 4), ('A', 45, 0, 52), ('A+', 52, -10, 88)):  # kartadagi belgi
        c = cert(lv, sc).resize((140, 196), Image.LANCZOS).convert('RGBA').rotate(ang, expand=True, resample=Image.BICUBIC)
        ic.paste(c, (x - (c.width - 140) // 2, 22 - (c.height - 196) // 2), c)
    ic.save(os.path.join(ROOT, 'img', 'fon', 'ic_milliy.jpg'), quality=86, optimize=True)
    f = os.path.join(ROOT, 'img', 'fon', 'milliy.jpg')
    bg.save(f, quality=74, optimize=True, progressive=True)
    print(os.path.getsize(f) // 1024, 'KB')


main()
