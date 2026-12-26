#!/usr/bin/env python3
"""Xarita SVG larini yengillashtirish (mapgen chiqargan M/L/Z yo'llari uchun).

Har bir yo'l Ramer–Douglas–Peucker usuli bilan soddalashtiriladi (ko'zga sezilmaydigan
EPS piksel aniqlikda) va nisbiy koordinatalar bilan yoziladi. Rasm ko'rinishi o'zgarmaydi,
hajmi esa 5–10 baravar kichrayadi.

Ishlatish:  python3 jimi/svgmin.py img/q/*.svg   (faqat M/L/Z yo'llari bor fayllarga ta'sir qiladi)
"""
import re
import sys

EPS = 0.35  # piksel (viewBox birligida); xaritalar 600x470


def rdp(pts, eps):
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    st = [(0, len(pts) - 1)]
    while st:
        a, b = st.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        n = (dx * dx + dy * dy) ** .5
        best, bi = -1, -1
        for i in range(a + 1, b):
            x, y = pts[i]
            d = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / n if n else ((x - x1) ** 2 + (y - y1) ** 2) ** .5
            if d > best:
                best, bi = d, i
        if best > eps:
            keep[bi] = True
            st += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


def fmt(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def num(a, b):
    """Ikki son orasidagi ajratgich: manfiy son oldidan bo'sh joy shart emas."""
    return a + ("" if b.startswith("-") else ",") + b


TOK = re.compile(r"([MLZ])|(-?\d*\.?\d+)")


def simplify_d(d):
    subs, cur, cmd, nums = [], None, None, []
    for c, v in TOK.findall(d):
        if c:
            cmd = c
            if c == "Z" and cur is not None:
                cur["z"] = True
        else:
            nums.append(float(v))
            if len(nums) == 2:
                if cmd == "M":
                    cur = {"p": [], "z": False}
                    subs.append(cur)
                    cmd = "L"
                cur["p"].append(tuple(nums))
                nums = []
    out, px, py = [], 0.0, 0.0
    for s in subs:
        pts = s["p"]
        if s["z"] and len(pts) > 3:
            # yopiq halqa: ikki yarmini alohida soddalashtiramiz, aks holda RDP bitta nuqtaga qisqaradi
            m = len(pts) // 2
            pts = rdp(pts[:m + 1], EPS)[:-1] + rdp(pts[m:] + [pts[0]], EPS)[:-1]
        else:
            pts = rdp(pts, EPS)
        if len(pts) < 2 and not s["z"]:
            continue
        # 0.1 ga yaxlitlash xatosi to'planmasligi uchun nisbiy qadamni yaxlitlangan nuqtadan hisoblaymiz
        x0, y0 = round(pts[0][0], 1), round(pts[0][1], 1)
        seg = ["M" + num(fmt(x0), fmt(y0))]
        cx, cy, rel = x0, y0, []
        for x, y in pts[1:]:
            x, y = round(x, 1), round(y, 1)
            if x == cx and y == cy:
                continue
            rel.append(num(fmt(x - cx), fmt(y - cy)))
            cx, cy = x, y
        if rel:
            seg.append("l" + "".join((r if i == 0 or r.startswith("-") else "," + r) for i, r in enumerate(rel)))
        if s["z"]:
            seg.append("z")
        out.append("".join(seg))
        px, py = cx, cy
    return "".join(out)


def main(files):
    tot0 = tot1 = 0
    for f in files:
        s = open(f, encoding="utf-8").read()
        ds = re.findall(r' d="([^"]*)"', s)
        if not ds or any(re.search(r"[^MLZ0-9.,\s-]", d) for d in ds):
            continue
        n = re.sub(r' d="([^"]*)"', lambda m: ' d="' + simplify_d(m.group(1)) + '"', s)
        if len(n) < len(s):
            open(f, "w", encoding="utf-8").write(n)
            tot0 += len(s)
            tot1 += len(n)
            print(f"{f}: {len(s) // 1024} KB -> {len(n) // 1024} KB")
    print(f"jami: {tot0 / 1e6:.1f} MB -> {tot1 / 1e6:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1:])
