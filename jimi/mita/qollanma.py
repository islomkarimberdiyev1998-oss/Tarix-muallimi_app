#!/usr/bin/env python3
"""«Mita» qo'llanma kartalari: python3 jimi/mita/qollanma.py [ID] [CHIQISH_PAPKASI]
Har mavzu uchun jadval-rasm (qollanma_ID.jpg, kengligi 1080) va stikerli, nusxa
olinadigan matn (qollanma_ID.txt: «✅ ma’lumot» / «➖ javob») yaratiladi.
ID berilmasa – oxirgi mavzu; «all» – hammasi."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qollanma_data import QOL

BOLD = {**{chr(65 + i): chr(0x1D400 + i) for i in range(26)}, **{chr(97 + i): chr(0x1D41A + i) for i in range(26)}}

def fancy(s, style):
    """Telegramda «boshqa yozuv turi»: lotin harflari Unicode qalin (serif) shaklida."""
    return ''.join(BOLD.get(c, c) for c in s) if style == 'bold' else s

def text(t, rows, o=None):
    o = o or {}
    return f"📌 {t}\n\n" + "\n\n".join(
        f"{r[2] if len(r) > 2 else '✅'} {r[0]}\n➖ {fancy(r[1], o.get('txt'))}" for r in rows) + "\n\n@tarix_muallimi"

def main():
    ids = [q[0] for q in QOL]
    assert len(ids) == len(set(ids))
    arg = sys.argv[1] if len(sys.argv) > 1 else ids[-1]
    out = sys.argv[2] if len(sys.argv) > 2 else 'mita_out/qollanma'
    sel = QOL if arg == 'all' else [q for q in QOL if q[0] == arg]
    assert sel, arg
    os.makedirs(out, exist_ok=True)
    js = [{'t': q[1], 'rows': q[2], 'jf': (q[3] if len(q) > 3 else {}).get('font'), 'jw': (q[3] if len(q) > 3 else {}).get('jw'), 'flag': (q[3] if len(q) > 3 else {}).get('flag'), 'file': f'qollanma_{q[0]}.jpg'} for q in sel]
    jp = os.path.join(out, 'items.json')
    json.dump(js, open(jp, 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qollanma.js'), jp, out], check=True)
    os.remove(jp)
    for q in sel:
        open(os.path.join(out, f'qollanma_{q[0]}.txt'), 'w', encoding='utf-8').write(text(*q[1:]) + '\n')
    print(out)

if __name__ == '__main__':
    main()
