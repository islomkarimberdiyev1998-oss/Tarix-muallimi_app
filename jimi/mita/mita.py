#!/usr/bin/env python3
"""«Mita» kunlik to'plami: python3 jimi/mita/mita.py [SANA] [CHIQISH_PAPKASI]
Rasmlar (mita_SANA_NN.jpg), nusxa olinadigan matnlar (matn.txt) va javoblar (javoblar.txt) yaratiladi."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mita_data import DAYS
E = ['🔥', '❤️‍🔥', '❤️', '⚡️']

def caption(it):
    tag, t, q, a, c, e = it
    return f"#{tag} {t}\n\n{q}\n\n" + "\n".join(f"{E[i]} {x}" for i, x in enumerate(a)) + "\n\nJavobingizni izohda qoldiring 👇\n\n#mini_sertifikat_time\n@tarix_muallimi"

def main():
    day = sys.argv[1] if len(sys.argv) > 1 else DAYS[-1][0]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join('mita_out', day)
    items = dict(DAYS)[day]
    seen = set()
    for d, its in DAYS:  # takrorlanmasin
        for it in its:
            assert (it[0], it[2], it[1]) not in seen, it[2]
            seen.add((it[0], it[2], it[1]))
            assert len(it[3]) == 4 and 0 <= it[4] < 4
    os.makedirs(out, exist_ok=True)
    n0 = sum(len(x) for d, x in DAYS if d < day)
    js = [{'tag': it[0], 't': it[1], 'q': it[2], 'a': it[3], 'no': f"№ {n0 + i + 1} · {day[8:10]}.{day[5:7]}.{day[:4]}",
           'file': f"mita_{day}_{i + 1:02d}.jpg"} for i, it in enumerate(items)]
    jp = os.path.join(out, 'items.json')
    json.dump(js, open(jp, 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'render.js'), jp, out], check=True)
    os.remove(jp)
    with open(os.path.join(out, 'matn.txt'), 'w', encoding='utf-8') as f:
        f.write("\n\n━━━━━━━━━━\n\n".join(f"[{i + 1}]\n" + caption(it) for i, it in enumerate(items)) + "\n")
    with open(os.path.join(out, 'javoblar.txt'), 'w', encoding='utf-8') as f:
        f.write("\n".join(f"{i + 1}. {E[it[4]]} {it[3][it[4]]} — {it[5]}" for i, it in enumerate(items)) + "\n")
    print(out)

if __name__ == '__main__':
    main()
