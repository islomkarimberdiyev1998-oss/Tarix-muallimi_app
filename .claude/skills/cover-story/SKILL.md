---
name: cover-story
description: «cover-story» video effekti – Kadr jurnal muqovasiga aylanadi: katta sarlavha odam boshi ortida, maqola sarlavhalari, sana, shtrix-kod. Foydalanuvchi /cover-story deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /cover-story

Kadr jurnal muqovasiga aylanadi: katta sarlavha odam boshi ortida, maqola sarlavhalari, sana, shtrix-kod.

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py cover-story KIRISH mita_out/fx/cover-story-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--text` – jurnal nomi; `--text2` – kichik satr; `--items` – maqola sarlavhalari.

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
