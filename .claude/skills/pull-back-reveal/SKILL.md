---
name: pull-back-reveal
description: «pull-back-reveal» video effekti – Kamera orqaga chekinadi va kadr ko‘plab suratlar mozaikasining bittasi ekani ochiladi. Foydalanuvchi /pull-back-reveal deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /pull-back-reveal

Kamera orqaga chekinadi va kadr ko‘plab suratlar mozaikasining bittasi ekani ochiladi.

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py pull-back-reveal KIRISH mita_out/fx/pull-back-reveal-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--imgs r1 r2 …` – mozaika rasmlari; `--text` – oxirgi yozuv.

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
