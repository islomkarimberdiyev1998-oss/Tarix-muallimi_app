#!/usr/bin/env python3
"""«Mita» qo'llanma kartalari: python3 jimi/mita/qollanma.py [ID] [CHIQISH_PAPKASI]
Har mavzu uchun jadval-rasm (qollanma_ID.jpg, kengligi 1080) va stikerli, nusxa
olinadigan matn (qollanma_ID.txt: «✅ ma’lumot» / «➖ javob») yaratiladi.
ID berilmasa – oxirgi mavzu; «all» – hammasi."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qollanma_data import QOL

def text(t, rows):
    return f"📌 {t}\n\n" + "\n\n".join(f"✅ {m}\n➖ {j}" for m, j in rows) + "\n\n@tarix_muallimi"

def main():
    ids = [q[0] for q in QOL]
    assert len(ids) == len(set(ids))
    arg = sys.argv[1] if len(sys.argv) > 1 else ids[-1]
    out = sys.argv[2] if len(sys.argv) > 2 else 'mita_out/qollanma'
    sel = QOL if arg == 'all' else [q for q in QOL if q[0] == arg]
    assert sel, arg
    os.makedirs(out, exist_ok=True)
    js = [{'t': t, 'rows': rows, 'file': f'qollanma_{i}.jpg'} for i, t, rows in sel]
    jp = os.path.join(out, 'items.json')
    json.dump(js, open(jp, 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qollanma.js'), jp, out], check=True)
    os.remove(jp)
    for i, t, rows in sel:
        open(os.path.join(out, f'qollanma_{i}.txt'), 'w', encoding='utf-8').write(text(t, rows) + '\n')
    print(out)

if __name__ == '__main__':
    main()
