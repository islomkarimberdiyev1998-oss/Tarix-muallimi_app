#!/usr/bin/env python3
"""«Shaxslar yo'lagi» uchun 3D stiker-portretlar (karikatura uslubida, SVG).

python3 jimi/stickers.py  ->  img/qz/st_<nom>.svg
Har bir stiker: oq qalin hoshiya (stiker qirqimi), hajmli soyalar (radial gradiyent), nom lentasi.
"""
import os

OUT = "img/qz"

DEFS = """<defs>
<radialGradient id="sk" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="{s1}"/><stop offset=".65" stop-color="{s2}"/><stop offset="1" stop-color="{s3}"/></radialGradient>
<radialGradient id="gl" cx="35%" cy="25%" r="60%"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="rb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{r1}"/><stop offset="1" stop-color="{r2}"/></linearGradient>
{extra}
</defs>"""

SKIN = {"l": ("#ffe2c6", "#f2b98d", "#c98a5f"), "m": ("#f6cfa6", "#dba077", "#a96f48"),
        "d": ("#b98663", "#8a5a3c", "#5e3b25")}


def face(skin="l", ears=True, ear_big=False):
    e = ""
    if ears:
        r = 13 if ear_big else 10
        e = (f'<ellipse cx="52" cy="118" rx="{r}" ry="{r + 5}" fill="url(#sk)"/>'
             f'<ellipse cx="148" cy="118" rx="{r}" ry="{r + 5}" fill="url(#sk)"/>')
    return e + '<ellipse cx="100" cy="112" rx="47" ry="55" fill="url(#sk)"/>' + gloss()


def eyes(y=110, narrow=False, brow="#3b2a20", bw=5, brow_up=0):
    ry = 3.2 if narrow else 6
    s = ""
    for x in (82, 118):
        s += (f'<ellipse cx="{x}" cy="{y}" rx="7.5" ry="{ry}" fill="#fff"/>'
              f'<circle cx="{x + 1}" cy="{y + .5}" r="{min(4.2, ry)}" fill="#2a1a10"/>'
              f'<circle cx="{x + 2.6}" cy="{y - 1.4}" r="1.4" fill="#fff"/>')
    s += (f'<path d="M71 {y - 12 - brow_up}q11 -7 21 -1" stroke="{brow}" stroke-width="{bw}" fill="none" stroke-linecap="round"/>'
          f'<path d="M108 {y - 13 - brow_up}q10 -6 21 1" stroke="{brow}" stroke-width="{bw}" fill="none" stroke-linecap="round"/>')
    return s


def nose(c="#b9774f"):
    return f'<path d="M100 114q-7 14 -2 19q5 3 10 -1" stroke="{c}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'


def smile(y=142, w=14, c="#7a2e1f"):
    return f'<path d="M{100 - w} {y}q{w} {w * .75} {2 * w} 0" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round"/>'


def body(c1, c2, collar=""):
    return (f'<path d="M30 230q4 -48 70 -54q66 6 70 54z" fill="{c1}"/>'
            f'<path d="M58 196q42 22 84 0" stroke="{c2}" stroke-width="6" fill="none"/>' + collar)


def gloss():
    return '<ellipse cx="86" cy="96" rx="26" ry="20" fill="url(#gl)" opacity=".8"/>'


C = {}

# 1. Amir Temur — oq salla, javohir, qora soqol
C["temur"] = dict(name="Amir Temur", skin="m", r=("#1f8a5b", "#11573a"), art=lambda: (
    body("#1e6b8f", "#e6b445", '<path d="M100 178v50" stroke="#e6b445" stroke-width="5"/>') + face("m")
    + eyes(112, brow="#1a120c", bw=6) + nose()
    + '<path d="M62 128q-2 52 38 66q40 -14 38 -66q-10 22 -38 24q-28 -2 -38 -24z" fill="#2a1b12"/>'
    + '<path d="M80 138q20 -10 40 0q-6 6 -20 6q-14 0 -20 -6z" fill="#1a110b"/>'
    + smile(146, 9, "#5a1f12")
    + '<path d="M44 86q-4 -54 56 -60q60 6 56 60q-8 10 -56 10q-48 0 -56 -10z" fill="#f7f3ea"/>'
    + '<path d="M48 80q52 -26 104 0M50 66q50 -24 100 0M58 52q42 -20 84 0" stroke="#d9d0bf" stroke-width="4" fill="none"/>'
    + '<path d="M100 40l9 14l-9 14l-9 -14z" fill="#d1263b" stroke="#e6b445" stroke-width="3"/>'
    + '<path d="M100 40q-6 -22 6 -30" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'))

# 2. Chingizxon — mo'ynali qalpoq, ingichka mo'ylov
C["chingiz"] = dict(name="Chingizxon", skin="m", r=("#b4532a", "#7a3216"), art=lambda: (
    body("#8b2c1c", "#e6b445") + face("m") + eyes(112, narrow=True, brow="#1a120c", bw=5) + nose()
    + '<path d="M84 136q-14 4 -18 26M116 136q14 4 18 26" stroke="#1a110b" stroke-width="4" fill="none" stroke-linecap="round"/>'
    + '<path d="M86 134q14 -6 28 0" stroke="#1a110b" stroke-width="5" fill="none" stroke-linecap="round"/>'
    + '<path d="M92 158q8 22 16 0z" fill="#1a110b"/>' + smile(146, 7, "#5a1f12")
    + '<path d="M56 74q4 -58 44 -62q40 4 44 62z" fill="#c0392b"/>'
    + '<path d="M80 20q20 -8 40 0" stroke="#e6b445" stroke-width="4" fill="none"/>'
    + '<circle cx="100" cy="14" r="7" fill="#e6b445"/>'
    + '<path d="M44 84q0 -22 56 -22q56 0 56 22q0 12 -56 12q-56 0 -56 -12z" fill="#7a5230"/>'
    + '<path d="M50 78q50 -12 100 0M52 88q48 6 96 0" stroke="#a87b4f" stroke-width="3" fill="none" stroke-dasharray="4 5"/>'))

# 3. Alisher Navoiy — yashil salla, oq soqol, qalam
C["navoiy"] = dict(name="Alisher Navoiy", skin="l", r=("#2a7d6b", "#175246"), art=lambda: (
    body("#3c7a52", "#e6b445") + face("l") + eyes(112, brow="#cfcfcf", bw=5) + nose("#c98a5f")
    + '<path d="M60 126q-4 58 40 74q44 -16 40 -74q-10 24 -40 26q-30 -2 -40 -26z" fill="#f4f4f0"/>'
    + '<path d="M80 138q20 -10 40 0q-8 7 -20 7q-12 0 -20 -7z" fill="#e2e2dc"/>'
    + '<path d="M44 84q-2 -50 56 -58q58 8 56 58q-10 10 -56 10q-46 0 -56 -10z" fill="#2f8f5b"/>'
    + '<path d="M50 74q50 -30 100 6M54 58q46 -26 92 4" stroke="#f1efe6" stroke-width="7" fill="none" stroke-linecap="round"/>'
    + '<path d="M150 230l18 -92l6 2l-14 92z" fill="#f6e7b0"/><path d="M168 138q14 -26 4 -48q-12 22 -10 46z" fill="#fff" stroke="#cfc6a6" stroke-width="2"/>'))

# 4. Gannibal — bronza dubulg'a, ko'z bog'ichi
C["gannibal"] = dict(name="Gannibal", skin="m", r=("#8a5a1c", "#5c3a10"), art=lambda: (
    body("#7a1f1f", "#d9a441", '<path d="M40 220q60 -20 120 0" stroke="#b88a2e" stroke-width="8" fill="none"/>') + face("m")
    + '<circle cx="84" cy="112" r="0"/>'
    + '<ellipse cx="118" cy="112" rx="7.5" ry="6" fill="#fff"/><circle cx="119" cy="112.5" r="4.2" fill="#2a1a10"/><circle cx="120.6" cy="110.6" r="1.4" fill="#fff"/>'
    + '<path d="M108 99q10 -6 21 1" stroke="#1a120c" stroke-width="6" fill="none" stroke-linecap="round"/>'
    + '<ellipse cx="82" cy="112" rx="13" ry="11" fill="#1b1b1b"/><path d="M56 96l54 30M146 98l-56 -6" stroke="#1b1b1b" stroke-width="3"/>'
    + nose() + '<path d="M66 134q34 44 68 0q-4 30 -34 36q-30 -6 -34 -36z" fill="#2a1b12"/>' + smile(144, 9, "#5a1f12")
    + '<path d="M46 98q-6 -66 54 -70q60 4 54 70l-10 -2q-2 -18 -12 -22h-64q-10 4 -12 22z" fill="#c8963a"/>'
    + '<path d="M54 90q46 -26 92 0" stroke="#e9c06a" stroke-width="4" fill="none"/>'
    + '<path d="M70 32q30 -40 60 0q-30 -14 -60 0z" fill="#b52525"/><path d="M68 34q32 -30 64 0" stroke="#7a1313" stroke-width="3" fill="none"/>'))

# 5. Napoleon — ikki shoxli shlyapa, kokarda, peshonadagi soch
C["napoleon"] = dict(name="Napoleon", skin="l", r=("#2b4c9b", "#1a2f66"), art=lambda: (
    body("#20357a", "#e6b445", '<path d="M70 186q30 16 60 0v40h-60z" fill="#f4f1ea"/><circle cx="100" cy="206" r="4" fill="#e6b445"/>'
         '<path d="M36 196q12 -10 26 -6M164 196q-12 -10 -26 -6" stroke="#e6b445" stroke-width="7" fill="none" stroke-linecap="round"/>')
    + face("l") + eyes(112, brow="#3b2a20") + nose() + smile(146, 10)
    + '<path d="M84 64q-6 18 10 28q-2 -14 8 -18q-8 -6 -18 -10z" fill="#3b2a20"/>'
    + '<path d="M8 74q92 -64 184 0q-10 14 -92 16q-82 -2 -92 -16z" fill="#16161c"/>'
    + '<path d="M18 74q82 -44 164 0" stroke="#e6b445" stroke-width="4" fill="none"/>'
    + '<circle cx="100" cy="50" r="11" fill="#fff"/><circle cx="100" cy="50" r="7" fill="#d1263b"/><circle cx="100" cy="50" r="3.5" fill="#2b4c9b"/>'))

# 6. Albert Eynshteyn — paxmoq oq soch, mo'ylov
C["eynshteyn"] = dict(name="Albert Eynshteyn", skin="l", r=("#6b4fa3", "#463270"), art=lambda: (
    body("#7b6a58", "#5c4d3f")
    + '<path d="M40 128l-22 -4l14 -12l-26 -14l24 -6l-18 -22l26 2l-8 -26l24 12l4 -28l18 20l14 -26l10 26l20 -22l2 28l24 -14l-6 28'
      'l28 -4l-16 22l26 8l-22 12l18 14l-24 4q-4 -40 -12 -48q-30 -26 -66 -10q-26 14 -26 60z" fill="#f2f2f2"/>'
    + face("l") + eyes(110, brow="#e5e5e5", bw=7, brow_up=2)
    + '<path d="M62 70q20 -18 38 -6q22 -14 40 8q-8 -22 -40 -24q-30 2 -38 22z" fill="#f2f2f2"/>'
    + '<path d="M70 120q8 2 14 0M116 120q8 2 14 0" stroke="#c98a5f" stroke-width="2" fill="none"/>' + nose()
    + '<path d="M74 140q26 -18 52 0q-8 10 -26 8q-18 2 -26 -8z" fill="#ededed"/>' + smile(152, 9)))

# 7. Uinston Cherchill — kal bosh, kamon bog'ich, sigara
C["cherchill"] = dict(name="Uinston Cherchill", skin="l", r=("#3b3f4a", "#22252c"), art=lambda: (
    body("#2a2d35", "#3d414b", '<path d="M80 188l20 10l20 -10l-4 22l-16 -8l-16 8z" fill="#2b4c9b"/><circle cx="100" cy="200" r="5" fill="#1c3570"/>')
    + '<ellipse cx="100" cy="116" rx="54" ry="56" fill="url(#sk)"/>' + gloss()
    + '<ellipse cx="46" cy="122" rx="10" ry="14" fill="url(#sk)"/><ellipse cx="154" cy="122" rx="10" ry="14" fill="url(#sk)"/>'
    + '<path d="M50 104q-4 -20 10 -26M150 104q4 -20 -10 -26" stroke="#e9dccb" stroke-width="7" fill="none" stroke-linecap="round"/>'
    + eyes(116, brow="#d8c8b4", bw=4) + nose() + '<path d="M82 146q18 8 36 0" stroke="#7a2e1f" stroke-width="4" fill="none" stroke-linecap="round"/>'
    + '<ellipse cx="70" cy="140" rx="10" ry="7" fill="#f2a58a" opacity=".55"/><ellipse cx="130" cy="140" rx="10" ry="7" fill="#f2a58a" opacity=".55"/>'
    + '<path d="M112 146l44 -10l2 8l-44 10z" fill="#7a4a24"/><path d="M156 136l6 -2l2 8l-6 2z" fill="#e06a2a"/>'
    + '<path d="M162 128q8 -12 2 -24q10 6 6 -14" stroke="#cfcfcf" stroke-width="3" fill="none" stroke-linecap="round" opacity=".8"/>'
    + '<path d="M56 74q-2 -44 44 -46q46 2 44 46z" fill="#16161c"/><path d="M38 76q62 -14 124 0q-4 10 -62 10q-58 0 -62 -10z" fill="#16161c"/>'
    + '<path d="M57 66q43 -10 86 0" stroke="#3b3f4a" stroke-width="7"/>'))

# 8. Barak Obama — qisqa soch, katta quloqlar, kostyum, galstuk
C["obama"] = dict(name="Barak Obama", skin="d", r=("#2b4c9b", "#1a2f66"), art=lambda: (
    body("#1f2633", "#2c3545", '<path d="M76 184l24 16l24 -16v46h-48z" fill="#f4f6fa"/><path d="M100 198l-8 6l8 26l8 -26z" fill="#2b5fc4"/>'
         '<rect x="124" y="204" width="10" height="7" rx="1" fill="#d1263b"/><rect x="124" y="204" width="4" height="4" fill="#2b4c9b"/>')
    + face("d", ear_big=True) + '<path d="M54 92q-2 -42 46 -44q48 2 46 44q-6 -18 -46 -20q-40 2 -46 20z" fill="#1b1512"/>'
    + '<path d="M58 84q42 -18 84 0" stroke="#3a2e28" stroke-width="2" fill="none" stroke-dasharray="2 4"/>'
    + eyes(112, brow="#1b1512", bw=5) + nose("#4a2e1d")
    + '<path d="M78 138q22 22 44 0z" fill="#fff" stroke="#4a1f14" stroke-width="3" stroke-linejoin="round"/>'
    + '<path d="M70 132q-4 12 4 22M130 132q4 12 -4 22" stroke="#5e3b25" stroke-width="2.5" fill="none"/>'))


def svg(key):
    c = C[key]
    s1, s2, s3 = SKIN[c["skin"]]
    defs = DEFS.format(s1=s1, s2=s2, s3=s3, r1=c["r"][0], r2=c["r"][1], extra="")
    art = c["art"]()
    name = c["name"]
    fs = 17 if len(name) < 13 else 14.5
    ribbon = (f'<path d="M14 214h172l-10 12l10 12h-172l10 -12z" fill="url(#rb)"/>'
              f'<text x="100" y="232" text-anchor="middle" font-family="Georgia,serif" font-weight="bold" font-size="{fs}" fill="#fff">{name}</text>')
    # stiker hoshiyasi: rasmni oq qalin chiziq bilan ikki marta chizamiz
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 220 262">{defs}'
            f'<g stroke="#fff" stroke-width="18" stroke-linejoin="round" fill="#fff">{art.replace("url(#", "url(#")}{ribbon}</g>'
            f'<g>{art}{ribbon}</g></svg>')


def main():
    for k in C:
        p = os.path.join(OUT, f"st_{k}.svg")
        open(p, "w", encoding="utf-8").write(svg(k))
        print(p)


if __name__ == "__main__":
    main()
