---
name: green-screen
description: «green-screen» video effekti – Odam fondan ajratiladi, yashil ekran almashib yangi fon (rasm yoki gradient) chiqadi, chetlarida nur. Foydalanuvchi /green-screen deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /green-screen

Odam fondan ajratiladi, yashil ekran almashib yangi fon (rasm yoki gradient) chiqadi, chetlarida nur.

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py green-screen KIRISH mita_out/fx/green-screen-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--bg RASM` – yangi fon.

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
