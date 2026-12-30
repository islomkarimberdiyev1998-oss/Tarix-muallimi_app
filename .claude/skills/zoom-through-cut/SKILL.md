---
name: zoom-through-cut
description: «zoom-through-cut» video effekti – Kamera nuqtaga (yuzga) shiddat bilan kirib boradi va ichidan keyingi rasm/videoga o‘tadi. Foydalanuvchi /zoom-through-cut deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /zoom-through-cut

Kamera nuqtaga (yuzga) shiddat bilan kirib boradi va ichidan keyingi rasm/videoga o‘tadi.

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py zoom-through-cut KIRISH mita_out/fx/zoom-through-cut-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--next FAYL` (yoki `--imgs` birinchisi) – keyingi kadr; `--x --y` – kirish nuqtasi.

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
