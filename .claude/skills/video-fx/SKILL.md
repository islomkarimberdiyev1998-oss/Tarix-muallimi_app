---
name: video-fx
description: 17 ta video effekt dvigateli (orbit, couch-wall, ui-world, frame-break, digital-zoom, phone-mockup, checklist, headline-wall, zoom-through-cut, chart-grow, pull-back-reveal, green-screen, paper-cut, doodle-boil, vertigo, cover-story, glass-type) – rasm yoki videodan vertikal MP4. Foydalanuvchi shu effektlardan birini nomi bilan yoki ro‘yxatini so‘rasa ishlating.
---

# Video effektlar (`fx.py`)

```bash
python3 .claude/skills/video-fx/fx.py EFFEKT KIRISH CHIQISH.mp4 [parametrlar]
```

- **KIRISH** – rasm (jpg/png) yoki video (mp4/mov…). Video bo‘lsa uzunligi (≤15 s) va ovozi saqlanadi, odam niqobi har kadrda hisoblanadi (sekinroq).
- Effektlarning ko‘pi **bitta odam** turgan kadr uchun (odam fondan rembg bilan ajratiladi). Olomonli rasmda niqob chala chiqadi – bunday rasmga `digital-zoom`, `phone-mockup`, `checklist`, `pull-back-reveal`, `zoom-through-cut` mos.
- Odam bo‘lmasa (bino, minora) `--model u2net` (umumiy obyekt).
- Parametrlar: `--text`, `--text2`, `--items "a|b|c"`, `--imgs r1 r2 …`, `--bg RASM`, `--next FAYL`, `--x --y` (0..1), `--dur` (soniya), `--size 1080x1920` (gorizontal `1920x1080`), `--fps 30`, `--fy 0.5` (rasmni vertikal kesish nuqtasi), `--music WAV` (masalan `jimi/reklama/src/music.py DUR DROP` natijasi).
- Talab: python3, numpy, Pillow, ffmpeg, `pip install rembg onnxruntime opencv-python-headless` (birinchi ishga tushishda ~170 MB model yuklanadi).

Tartib:
1. Kerakli effektni va matnlarni tanlang (o‘zbekcha; foydalanuvchi aytmagan yozuvlarni qo‘shmang, «tarix muallimi» yozuvini faqat so‘ralsa).
2. Avval tez sinov: `--size 540x960 --dur 3`, 1–2 kadrni ko‘ring (`ffmpeg -ss T -i VIDEO -frames:v 1 k.png`); keyin to‘liq o‘lchamda yasang.
3. Natija `mita_out/fx/` (gitignore) – repoga qo‘shilmaydi; SendUserFile bilan yuboring va o‘zbekcha qisqa tavsif bering.
4. Bir nechta effektni ketma-ket ulash: har birini alohida yasab, `ffmpeg -f concat` bilan birlashtiring.

Bulutdan zoom – alohida skill: `/cloud-to-zoom`.
