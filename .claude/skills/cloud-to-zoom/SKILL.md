---
name: cloud-to-zoom
description: Rasmdan «bulutdan zoom» videosi yasaydi – kadr bulut bilan boshlanadi, bulutlar tarqaladi va kamera rasmning asosiy obyektiga (minora, bino, odam) yaqinlashadi. Foydalanuvchi /cloud-to-zoom deb rasm yuborsa yoki «bulutdan zoom», «bulutdan kirish» effektini so‘rasa ishlating.
---

# Bulutdan zoom (cloud-to-zoom)

1. Rasm yo‘lini aniqlang (foydalanuvchi yuklagan fayl). Bir nechta rasm bo‘lsa – har biriga alohida video.
2. Nishonni tanlang: rasmga qarab asosiy obyekt joyini nisbatda (0..1) baholang, masalan minora uchi `--x 0.67 --y 0.48`. Berilmasa skript eng yorqin/kontrastli joyni o‘zi topadi.
3. Ishga tushiring:
   ```bash
   mkdir -p mita_out/teaser
   python3 .claude/skills/cloud-to-zoom/cloud_zoom.py RASM mita_out/teaser/cloud-zoom-NOM.mp4 --x 0.67 --y 0.48
   ```
   Parametrlar: `--dur 4.5` (soniya), `--zoom 2.1` (yakuniy kattalashish), `--size 1080x1920` (vertikal; gorizontal uchun `1920x1080`), `--fps 30`. Ishlash vaqti ~2 daqiqa.
4. Tekshiring: 0.2, 1.6, 3.2, oxirgi soniyadan kadr oling (`ffmpeg -ss T -i VIDEO -frames:v 1 -vf scale=200:-1 k_T.png`, `hstack`) va ko‘ring – bulut boshida to‘liq, oxirida obyekt kadr markazida bo‘lishi kerak. Noto‘g‘ri joyga zoom bo‘lsa `--x/--y` ni tuzatib qayta yasang.
5. Videoni foydalanuvchiga yuboring (SendUserFile) va o‘zbekcha qisqa tavsif bering. `mita_out/` gitignore – videolar repoga qo‘shilmaydi.

Talablar: python3, numpy, Pillow, ffmpeg. Musiqa qo‘shilmaydi (kerak bo‘lsa `jimi/reklama/src/music.py`).
