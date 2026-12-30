---
name: couch-wall
description: «couch-wall» video effekti – Odam orqasidagi fon rasmlar devoriga (plitkalar ustunlab sirg‘alib kiradi) almashadi, odam old planda qoladi. Foydalanuvchi /couch-wall deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /couch-wall

Odam orqasidagi fon rasmlar devoriga (plitkalar ustunlab sirg‘alib kiradi) almashadi, odam old planda qoladi.

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py couch-wall KIRISH mita_out/fx/couch-wall-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--imgs r1 r2 …` – devordagi rasmlar (berilmasa kadrning rangli nusxalari).

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
