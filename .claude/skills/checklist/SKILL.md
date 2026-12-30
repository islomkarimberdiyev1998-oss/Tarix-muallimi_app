---
name: checklist
description: «checklist» video effekti – Kadr ustida «ishlanmoqda» ro‘yxati: bandlar birin-ketin yashil belgi bilan bajariladi, pastda progress. Foydalanuvchi /checklist deb rasm yoki video yuborsa yoki shu effektni so‘rasa ishlating.
---

# /checklist

Kadr ustida «ishlanmoqda» ro‘yxati: bandlar birin-ketin yashil belgi bilan bajariladi, pastda progress.

```bash
mkdir -p mita_out/fx
python3 .claude/skills/video-fx/fx.py checklist KIRISH mita_out/fx/checklist-NOM.mp4 [--text 2026]
```
Maxsus parametrlar: `--text` – sarlavha; `--items "1-band|2-band|…"`.

Umumiy parametrlar, tekshirish va yuborish tartibi: `.claude/skills/video-fx/SKILL.md`.
