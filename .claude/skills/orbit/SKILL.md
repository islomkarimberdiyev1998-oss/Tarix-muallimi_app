---
name: orbit
description: «orbit» video effekti – Odam atrofida yozuvli kartochkalar yoki rasmlar 3D aylana bo‘ylab aylanadi (orqadagilari odam ortidan o‘tadi). Foydalanuvchi /orbit deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /orbit

Odam atrofida yozuvli kartochkalar yoki rasmlar 3D aylana bo‘ylab aylanadi (orqadagilari odam ortidan o‘tadi).

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py orbit KIRISH mita_out/fx/orbit-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--items "TARIX|2026|TEST"` – kartochka matnlari; `--imgs r1 r2 …` – kartochka o‘rniga rasmlar.

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
