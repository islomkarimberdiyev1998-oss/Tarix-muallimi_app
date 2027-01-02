#!/usr/bin/env python3
"""Eski/Yangi darsliklar sahifalari foni: muqovalar javonda sinf tartibida. python3 jimi/fon_kitob.py → img/fon/*.jpg"""
import base64, io, json, os, re
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
i = s.index('const COV=') + len('const COV=')
COV = json.JSONDecoder().raw_decode(s[i:])[0]
W, H, COLS, BW, BH = 780, 1688, 4, 168, 238


def book(uri):
    src = uri.split(',', 1)[1] if uri.startswith('data:') else None
    im = Image.open(io.BytesIO(base64.b64decode(src)) if src else os.path.join(ROOT, uri)).convert('RGB')
    k = max(BW / im.width, BH / im.height)  # kesib to‘ldirish (yuqoridan)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x = (im.width - BW) // 2
    return im.crop((x, 0, x + BW, BH))


def icon(k, books):
    """Bosh sahifa kartasi belgisi: 4 ta kitob ketma tizilgan."""
    im = Image.new('RGB', (240, 240), (13, 27, 52))
    d = ImageDraw.Draw(im)
    w, h = 104, 148
    for n, b in enumerate(books):
        x, y = 10 + n * 39, 30 + n * 12
        sh = Image.new('L', (240, 240), 0)
        ImageDraw.Draw(sh).rectangle([x - 7, y + 4, x + w - 7, y + h + 4], fill=200)
        im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(6)))
        im.paste(b.resize((w, h), Image.LANCZOS), (x, y))
        d.rectangle([x, y, x + w, y + h], outline=(255, 255, 255), width=2)
    im.save(os.path.join(ROOT, 'img', 'fon', f'ic_{k}.jpg'), quality=86, optimize=True)


def main():
    for k in ('yangi', 'eski'):
        keys = [f'{k}:{g}:{b}' for g in range(5, 12) for b in (['main'] if g < 7 else ['jahon', 'uz'])]
        if k == 'yangi':
            keys += [f'yangi:11:{b}' for b in ('us1', 'us2', 'lf')]
        books = [book(COV.get(x) or f'img/muqova/{x.split(":")[2]}.jpg') for x in keys
                 if x in COV or x.split(':')[2] in ('us1', 'us2', 'lf')]
        icon(k, [books[i] for i in (0, 1, 2, 3)])
        bg = Image.new('RGB', (W, H), (13, 27, 52))
        d = ImageDraw.Draw(bg)
        gap = (W - COLS * BW) // (COLS + 1)
        n, y = 0, 40
        while y + BH < H:
            sh = Image.new('L', (W, H), 0)
            sd = ImageDraw.Draw(sh)
            for c in range(COLS):
                x = gap + c * (BW + gap)
                sd.rectangle([x + 10, y + 8, x + BW + 10, y + BH], fill=190)
            bg.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(9)))
            for c in range(COLS):
                x = gap + c * (BW + gap)
                bg.paste(books[n % len(books)], (x, y))
                d.rectangle([x, y, x + 5, y + BH], fill=(25, 20, 15))  # muqova qirrasi
                n += 1
            d.rectangle([0, y + BH, W, y + BH + 18], fill=(150, 100, 54))  # javon
            d.rectangle([0, y + BH + 18, W, y + BH + 26], fill=(92, 58, 30))
            y += BH + 78
        f = os.path.join(ROOT, 'img', 'fon', f'{k}.jpg')
        bg.save(f, quality=72, optimize=True, progressive=True)
        print(k, len(books), 'kitob', os.path.getsize(f) // 1024, 'KB')


main()
