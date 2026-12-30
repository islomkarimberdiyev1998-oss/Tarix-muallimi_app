---
name: digital-zoom
description: «digital-zoom» video effekti – Ritmga mos keskin raqamli yaqinlashishlar (1x→1.35x→1.7x…), silkinish, chaqnash va kamera ramkasi (REC, 1.7x). Foydalanuvchi /digital-zoom deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /digital-zoom

Ritmga mos keskin raqamli yaqinlashishlar (1x→1.35x→1.7x…), silkinish, chaqnash va kamera ramkasi (REC, 1.7x).

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py digital-zoom KIRISH mita_out/fx/digital-zoom-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--x --y` – zoom nuqtasi (berilmasa yuz).

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
