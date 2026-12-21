"""«CHEMPION» – Matematika (olimpiada III bosqichi qolipida, 9 / 10 / 11-sinf) → vk.json fan.matem + PDF.

Foydalanish (repo ildizidan):  python3 jimi/chempion_matem.py
- Har sinfga 30 savol: 1–10 – 0,9 ball, 11–20 – 1,5 ball, 21–30 – 2,6 ball (jami 50).
- To‘g‘ri javob birinchi yoziladi; variantlar barqaror aralashtiriladi (o‘rinlar A–D bo‘yicha teng).
- Javoblar skript ichida hisoblab tekshiriladi (assert).
- Darajalar: 69 ← 9-sinf, 610 ← 10-sinf, 611 ← 11-sinf, 68 ← 9-sinf testi.
- PDF (javobsiz): mita_out/chempion/Matematika-<sinf>.pdf, kalit – Matematika-kalit.txt.
"""
import json, os, random, subprocess
from itertools import permutations, combinations
from math import isqrt, gcd, comb, factorial, sqrt, tan, sin, cos, radians, pi, log2
from functools import reduce

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BALL = [(10, 0.9), (20, 1.5), (30, 2.6)]


def isp(n): return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
def issq(n): return isqrt(n) ** 2 == n


# ───────────── tekshiruvlar (javoblar hisoblanadi) ─────────────
def _checks():
    # 9-sinf
    n = 2023; assert ((n + 3) ** 3 - n ** 3 - 27) // (n * (n + 3)) == 9
    assert sum([n for n in range(1, 200) if n % 3 == 2 and n % 4 == 2 and n % 5 == 2][:3]) == 186
    best = min(a + b for a in range(30) for b in range(30) if 7 * a - 3 * b == 23); assert best == 9
    assert [(x, y) for x in range(1, 30) for y in range(1, 30) if 103 * x + 97 * y == 2006] == [(11, 9)]
    assert sum(1 for n in range(10, 100) if isp(n // 10 + n % 10)) == 33
    a = sum(1 for n in range(1, 301) if n % 6 == 0 and n % 4); b = sum(1 for n in range(1, 301) if n % 4 == 0 and n % 6)
    assert a - b == -25
    assert sum(1 for i in range(13) for j in range(13) if (i % 2 == 0 and j % 2 == 0) or (i % 3 == 0 and j % 3 == 0)) == 65
    assert min(x for x in range(-100, 100) if x * x * (x - 6) * (x + 2) * (x + 9) > 0) == -8
    assert sum(1 for n in range(1, 121) if issq(n ** n)) == 65
    assert min(''.join(p) for p in permutations(['271', '38', '5', '9', '52', '3'])) == '2713385259'
    assert sum(1 for p in permutations(range(2021, 2027)) if p[0] > p[1] < p[2] > p[3] < p[4] > p[5]) == 61
    Q = lambda x: 2 * x ** 3 + x ** 2 + 3; assert Q(1) == 6 and Q(4) == 147
    assert (7 - 3) * (7 + 3 + 6) == (7 + 1) ** 2 and 4 * 7 * 10 == 280
    def cons(n, k): t = n - k * (k - 1) // 2; return t > 0 and t % k == 0
    c = [n for n in range(1, 5000) if cons(n, 4) and cons(n, 9) and cons(n, 5)]
    assert min(c, key=lambda n: abs(n - 2026)) == 2070
    def p(n): return reduce(lambda u, ch: u * (int(ch) if ch != '0' else 1), str(n), 1)
    assert sum(p(n) for n in range(1, 10000)) == 46 ** 4 - 1 == 3 * 3 * 5 * 29 * 47 * 73
    # 10-sinf
    assert sum(x for x in range(-10, 11) if 25 - x * x >= 0 and x * x > 4 and abs(x - 2) != 1) == -3
    assert sum(1 for d in range(1, 2701) if 1350 ** 2 % d == 0 and 2700 % d == 0) == 36
    assert max(4 * (a + b) + 3 * (c + d) + e - 2 * f for a, b, c, d, e, f in permutations(range(1, 7))) == 65
    assert sum(1 for n in range(9, 71, 2) if not isp(n)) == 16
    assert [(p, q) for p in range(2, 2000) for q in range(2, 2000) if isp(p) and isp(q) and p * p - 2 * q * q == 1] == [(3, 2)]
    nd = lambda n: sum(1 for d in range(1, n + 1) if n % d == 0)
    assert min(k for k in range(1, 100) if nd(243 * k) == 24) == 8
    pr = 1
    for k in range(1, 45): pr *= 1 + tan(radians(k))
    assert abs(log2(pr) - 22) < 1e-9
    assert sum(1 for p in permutations(range(1, 6)) if all(abs(p[i] - p[i + 1]) != 2 for i in range(4))) == 28
    x = 2
    for y in range(3, 11): x = x * y - x - y + 2
    assert x == 362881
    f = lambda n: n // 2 if n % 2 == 0 else n + 7
    assert sum(n for n in range(1, 10000) if f(f(f(n))) == 13) == 187
    v = [2 + 3 * a + b + 2 * a * b - 5 * c for a in (1, -1) for b in (1, -1) for c in (1, -1)]; assert max(v) - min(v) == 20
    assert max(a + b for b in range(16, 300) for a in range(1, 600) if a % (b - 15) == 0 and (b + 18) % a == 0) == 114
    m3 = [x for x in range(1, 26) if x % 3 == 0]
    assert sum(1 for r in range(1, 9) for s in combinations(m3, r) if reduce(gcd, s) == 3) == 236
    pts = {(0, 0)}
    for _ in range(9): pts = {(x + dx, y + dy) for x, y in pts for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))}
    assert len(pts) == 100
    assert int((sqrt(3) + sqrt(2)) ** 6) == 969
    z = lambda n: 0 if n == 0 else n // 5 + z(n // 5); assert z(2026) == 505
    assert sum(1 for n in range(10 ** 4, 10 ** 5) if sum(map(int, str(n))) % 5 == 0) * 1000 == 18_000_000
    # 11-sinf
    assert max(a * b * c * d * (32 - a - b - c - d) for a in range(1, 29) for b in range(1, 29) for c in range(1, 29)
               for d in range(1, 29) if a + b + c + d < 32) == 10584
    assert sum(1 for n in range(10000, 100000) if (int(str(n)[0]) + n % 10) % 2 == 0) == 45000
    assert [10 * A + B for A in range(1, 10) for B in range(1, 10) if (1000 * A + B) % (10 * A + B) == 0] == \
        [11, 15, 18, 22, 33, 44, 45, 55, 66, 77, 88, 99]
    w = lambda e: sum(1 for i in range(e + 1) for j in range(e + 1) if 2 * i + 3 * j == e); assert w(10) * w(9) * w(6) == 8
    assert sum(1 for s in combinations(range(12), 4) if all(s[i + 1] - s[i] > 1 for i in range(3))) * 24 == 3024
    assert sum(1 for n in range(1, 1001) if n % 2 and n % 3 and n % 5) == 266
    assert [p for p in range(2, 300) if isp(p) and isp(2 ** p + p * p)] == [3]
    T = [(1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)]; S = {(0, 0, 0)}
    for _ in range(6): S = {(a + x, b + y, c + z) for a, b, c in S for x, y, z in T}
    assert len(S) == 231
    r = lambda d: radians(d)
    assert abs((sin(r(385)) * cos(r(395)) + cos(r(25)) * sin(r(35))) / (cos(r(377)) * cos(r(43)) - sin(r(163)) * sin(r(43))) - sqrt(3)) < 1e-9
    assert abs(1 / sin(r(370)) - sqrt(3) / sin(r(100)) - 4) < 1e-9
    x = __import__('math').asin(0.6) / 2
    assert abs(tan(3 * pi / 4 - x) ** 2 - 4) < 1e-9
    assert all((t - 2) * (t - 3) * (t - 7) - (t - 1) * (t - 5) * (t - 6) == -12 for t in range(10))
    sol = []
    for n in range(-60, 60):
        vv = 6 * n - 8
        if vv < 0: continue
        for y in (sqrt(vv), -sqrt(vv)):
            if n <= y < n + 1 and all(abs(y - s) > 1e-12 for s in sol): sol.append(y)
    pr = 1
    for s in sol: pr *= s
    assert abs(pr - 8 * sqrt(10)) < 1e-9


# ───────────── savollar: (matn, [to‘g‘ri, xato, xato, xato]) ─────────────
G9 = [
    ("Ifodaning qiymatini toping:\n(2026³ − 2023³ − 27) / (2023 · 2026)", ["9", "3", "27", "6"]),
    ("Uchlari (2; 1), (2; 6), (8; 4) va (8; 1) nuqtalarda bo‘lgan to‘rtburchakning yuzini toping.", ["24", "30", "18", "21"]),
    ("3, 4 va 5 ga bo‘lganda 2 qoldiq qoladigan dastlabki 3 ta natural sonning yig‘indisini toping.", ["186", "366", "246", "126"]),
    ("Qopda 23 ta tanga bor. Sardor har bir qadamda qopdan aynan 7 ta tanga olib tashlaydi yoki qopga aynan 3 ta tanga solib qo‘yadi. "
     "Eng kamida nechta qadamda Sardor qopni bo‘shata oladi?", ["9", "7", "11", "5"]),
    ("ABC o‘tkir burchakli uchburchakda BE – balandlik (E nuqta AC tomonda), CF – mediana (F nuqta AB tomonda). "
     "Agar BC = 13, CE = 5 va EF = 6,5 bo‘lsa, ABC uchburchakning yuzini toping.", ["60", "30", "65", "78"]),
    ("Quyidagi ma’lumotlarga ko‘ra a + b + c yig‘indining qiymatini toping ([x] – x ning butun qismi):\n"
     "a + [b] = 4,27;   b + [c] = 6,18;   c + [a] = 4,35", ["7,8", "7,4", "8,8", "7,3"]),
    ("x, y natural sonlar uchun 103x + 97y = 2006 shart bajarilsa, 4x − 3y ifodaning qiymatini toping.", ["17", "23", "11", "aniqlab bo‘lmaydi"]),
    ("Raqamlari yig‘indisi tub son bo‘lgan nechta ikki xonali son mavjud?", ["33", "30", "36", "29"]),
    ("1 dan 300 gacha bo‘lgan sonlar orasida (300 ham kiradi) 6 ga bo‘linadigan va 4 ga bo‘linmaydigan sonlar a ta, "
     "4 ga bo‘linadigan va 6 ga bo‘linmaydigan sonlar b ta bo‘lsa, a − b ning qiymatini toping.", ["−25", "25", "−50", "0"]),
    ("21¹² sonining to‘la kvadrat yoki to‘la kub bo‘lgan barcha natural bo‘luvchilari sonini toping.", ["65", "74", "49", "58"]),
    # 2-qism
    ("y = −x + 8 va y = 3x − 12 to‘g‘ri chiziqlar hamda absissa o‘qi bilan chegaralangan uchburchak yuzini toping.", ["6", "12", "4,5", "8"]),
    ("Ifodani soddalashtiring:\n((a + b)² · a² − 4b²) / (a⁴ − b²(a − 2)²)",
     ["(a² + ab + 2b) / (a² − ab + 2b)", "(a² − ab + 2b) / (a² + ab + 2b)", "(a² + ab − 2b) / (a² − ab + 2b)", "(a² + ab + 2b) / (a² + ab − 2b)"]),
    ("ABC uchburchakda ∠A = 70°. BC tomonda Q nuqta, AB tomonda P nuqta va AC tomonda S nuqta shunday olinganki, "
     "BP = BQ va CS = CQ. ∠PQS ni toping.", ["55°", "70°", "35°", "60°"]),
    ("x²(x − 6)(x + 2)(x + 9) > 0 tengsizlikni qanoatlantiradigan eng kichik butun x ni toping.", ["−8", "−10", "7", "−9"]),
    ("Sinfda a ta o‘g‘il bola va b ta qiz bola o‘qiydi. Har bir qiz bola 4 ta o‘g‘il bola va 3 ta qiz bola bilan do‘st. "
     "Har bir o‘g‘il bola 6 ta qiz bola va 5 ta o‘g‘il bola bilan do‘st. a + b ning eng kichik qiymatini toping.", ["20", "10", "15", "30"]),
    ("a, b, c haqiqiy sonlar uchun |a − b| = 2, |b − c| = 1, |a − c| = 3 va abc = 18 bo‘lsa,\n"
     "a/(bc) + b/(ac) + c/(ab) − 1/a − 1/b − 1/c ifodaning qiymatini toping.", ["7/18", "1/3", "7/36", "1/2"]),
    ("nⁿ soni natural sonning kvadrati bo‘ladigan nechta n ≤ 120 natural son mavjud?", ["65", "60", "70", "64"]),
    ("f(x) = ax² + bx + c parabola uchining koordinatalari (−2; 9) bo‘lib, bu parabola Ox o‘qini ikki nuqtada kesadi. "
     "f(1) quyidagilardan qaysi biriga teng bo‘lishi mumkin?", ["5", "12", "10", "9,5"]),
    ("Muntazam ko‘pburchakning ichki burchagi tashqi burchagidan 140° ga katta. Bu ko‘pburchakning nechta diagonali bor?", ["135", "153", "120", "170"]),
    ("5 × 5 jadvalga shashka donalarini necha xil usulda joylashtirish mumkin, bunda donasi bor har bir katakka jadval markaziga nisbatan "
     "simmetrik katakda ham dona bo‘lsin? (Bo‘sh jadval ham bitta holat hisoblanadi.)", ["8192", "4096", "1024", "8191"]),
    # 3-qism
    ("271, 38, 5, 9, 52, 3 sonlarini ketma-ket yozib (birini boshqasining davomidan) hosil qilish mumkin bo‘lgan eng kichik o‘n xonali sonni toping.",
     ["2713385259", "2713352589", "2713385529", "2385271359"]),
    ("ABCD kvadratning AC diagonalida M nuqta olingan, bunda AM : MC = 2 : 1. AB tomonda N nuqta olingan, bunda AN : NB = 1 : 2. ∠DNM ni toping.",
     ["45°", "60°", "90°", "30°"]),
    ("a musbat haqiqiy son bo‘lsa, √((2 + 1/a)(a + 8)) ifodaning eng kichik qiymatini toping.", ["5", "4", "3√3", "6"]),
    ("∗ > ∗ < ∗ > ∗ < ∗ > ∗ yozuvidagi yulduzchalar o‘rniga 2021 dan 2026 gacha bo‘lgan natural sonlarni (har birini bir martadan) "
     "necha xil usulda joylashtirish mumkin?", ["61", "48", "72", "90"]),
    ("ABCD teng yonli trapetsiyada AB ∥ CD va AD = BC. M – BC tomonning o‘rtasi, ∠AMB = 36° va ∠CMD = 54°. ∠ABC ni toping.",
     ["96°", "108°", "102°", "90°"]),
    ("Q(x) ko‘phadning barcha koeffitsiyentlari nomanfiy butun sonlar. Agar Q(1) = 6 va Q(7) = 738 bo‘lsa, Q(4) ni toping.", ["147", "135", "159", "171"]),
    ("O‘suvchi arifmetik progressiyani tashkil qiluvchi uchta musbat sonning yig‘indisi 21 ga teng. Agar birinchi son o‘zgarishsiz qoldirilib, "
     "ikkinchisiga 1, uchinchisiga 6 qo‘shilsa, geometrik progressiya hosil bo‘ladi. Berilgan uchta sonning ko‘paytmasini toping.", ["280", "315", "231", "240"]),
    ("ABC uchburchakda AB = 13, BC = 14, CA = 15. O – tashqi chizilgan aylana markazi, I – ichki chizilgan aylana markazi. OI² ni toping.",
     ["65/64", "65/8", "1", "33/32"]),
    ("2026 ga eng yaqin shunday natural sonni topingki, uni 4 ta, 5 ta va 9 ta ketma-ket natural sonlar yig‘indisi ko‘rinishida tasvirlash mumkin bo‘lsin.",
     ["2070", "2034", "1890", "2025"]),
    ("p(n) – n ning noldan farqli raqamlari ko‘paytmasi (masalan, p(205) = 2 · 5 = 10). S = p(1) + p(2) + … + p(9999) bo‘lsa, "
     "S ning eng katta tub bo‘luvchisini toping.", ["73", "47", "103", "29"]),
]

G10 = [
    ("√(25 − x²)/(|x − 2| − 1) − 1/√(x² − 4) ifodaning aniqlanish sohasiga tegishli barcha butun x sonlar yig‘indisini toping.", ["−3", "0", "−8", "1"]),
    ("1350² sonining nechta natural bo‘luvchisi 2700 sonining ham bo‘luvchisi bo‘ladi?", ["36", "24", "48", "18"]),
    ("{a, b, c, d, e, f} – {1, 2, 3, 4, 5, 6} to‘plam elementlarining qaysidir tartibi bo‘lsa, 4(a + b) + 3(c + d) + e − 2f ifodaning eng katta qiymatini toping.",
     ["65", "63", "67", "62"]),
    ("ABCD teng yonli trapetsiyaga ham ichki, ham tashqi aylana chizish mumkin. Trapetsiyaning o‘rta chizig‘i 40 ga, balandligi 9 ga teng. "
     "Trapetsiya diagonallari yig‘indisini toping.", ["82", "41", "98", "80"]),
    ("70 dan katta bo‘lmagan barcha toq murakkab sonlar sonini toping.", ["16", "15", "17", "18"]),
    ("x burchak uchun sin(x − 90°) = 4/5 va 180° < x < 270° ekani ma’lum. tg2x ning qiymatini toping.", ["24/7", "−24/7", "7/24", "−7/24"]),
    ("p va q tub sonlar uchun p² − 2q² = 1 tenglik bajarilsa, p + q ni toping.", ["5", "7", "8", "12"]),
    ("To‘g‘ri burchakli uchburchakning katetlari 20 va 21 ga teng. Unga ichki chizilgan aylana radiusini toping.", ["6", "7", "5", "14,5"]),
    ("15 kg 6 % li tuzli eritmaga necha kg toza suv qo‘shilsa, 2,5 % li eritma hosil bo‘ladi?", ["21", "36", "15", "18"]),
    ("Bir qatorda yozilgan 19 ta sonning yig‘indisi 41 ga teng. Bu qatordagi ixtiyoriy 4 ta ketma-ket sonning yig‘indisi 9 ga teng bo‘lsa, "
     "12-o‘rinda turgan sonni toping.", ["4", "3", "5", "2"]),
    # 2-qism
    ("Ifodani soddalashtiring:\n((a + 3b)² · b² − a²) / (9b⁴ − a²(b + 1)²)",
     ["(3b² + ab − a) / (3b² − ab − a)", "(3b² − ab − a) / (3b² + ab − a)", "(3b² + ab + a) / (3b² − ab + a)", "(3b² + ab − a) / (3b² + ab + a)"]),
    ("243 · k soni aynan 24 ta natural bo‘luvchiga ega (k – natural son). k ning eng kichik qiymatini toping.", ["8", "9", "10", "36"]),
    ("(1 + tg1°)(1 + tg2°)(1 + tg3°) … (1 + tg44°) = 2ⁿ bo‘lsa, n ni toping.", ["22", "44", "23", "11"]),
    ("1, 2, 3, 4, 5 raqamlaridan raqamlari turlicha bo‘lgan nechta besh xonali son tuzish mumkin, bunda yonma-yon turgan hech qaysi ikki raqamning "
     "ayirmasi 2 ga teng bo‘lmasin?", ["28", "14", "32", "24"]),
    ("Ixtiyoriy x va y haqiqiy sonlar uchun x ∗ y = xy − x − y + 2 amali aniqlangan. (…((2 ∗ 3) ∗ 4) ∗ … ∗ 9) ∗ 10 ni toping.",
     ["362881", "362880", "40321", "3628801"]),
    ("ABC o‘tkir burchakli uchburchak balandliklarining kesishish nuqtasi H. Agar BH = AC = 6√2 va ∠HBC = 15° bo‘lsa, AH kesma uzunligini toping.",
     ["6", "6√2", "3√6", "3"]),
    ("f: N → N funksiya quyidagicha aniqlangan: n juft bo‘lsa, f(n) = n/2; n toq bo‘lsa, f(n) = n + 7. "
     "f(f(f(n))) = 13 bo‘ladigan barcha n natural sonlar yig‘indisini toping.", ["187", "149", "142", "83"]),
    ("Radiusi 17 ga teng aylanaga asosidagi burchagi π/6 va balandligi 8 ga teng teng yonli trapetsiya ichki chizilgan. Trapetsiya yuzini toping.",
     ["120", "136", "60", "128"]),
    ("a, b, c noldan farqli haqiqiy sonlar bo‘lsa, S = 2 + 3|a|/a + |b|/b + 2|ab|/(ab) − 5|c|/c ifodaning eng katta va eng kichik qiymatlari ayirmasini toping.",
     ["20", "22", "18", "16"]),
    ("X va Y shaharlar orasidagi masofa 600 m. X dan A, B va C velosipedchilar bir vaqtda o‘zgarmas tezlik bilan yo‘lga chiqdi. A Y ga yetib borganda, "
     "B bilan Y orasidagi masofa 120 m, C bilan Y orasidagi masofa 150 m edi. C Y ga B dan 6 sekund keyin yetib keldi. B 120 m masofani necha sekundda bosib o‘tadi?",
     ["18", "12", "24", "15"]),
    # 3-qism
    ("f(x) = (2x + 3)/(x − 2) bo‘lsa, f(f(x + 5)) − f(f(x − 3)) ni toping.", ["8", "2", "0", "16"]),
    ("ABCD qavariq to‘rtburchakda AB = 8, CD = 9 va ∠BAD + ∠CDA = 90°. E va F nuqtalar mos ravishda AC va BD diagonallarda olingan, bunda "
     "AE : EC = BF : FD = 2 : 3. EF kesma uzunligini toping.", ["6", "5", "7,5", "3√5"]),
    ("Raqamlari yig‘indisi 5 ga bo‘linadigan sakkiz xonali natural sonlar sonini toping.", ["18 000 000", "20 000 000", "9 000 000", "18 000 001"]),
    ("ABC to‘g‘ri burchakli uchburchakda ∠C = 90°, AD – bissektrisa (D nuqta BC katetda). CD = 3, DB = 5 bo‘lsa, AC ni toping.", ["6", "8", "4√3", "7"]),
    ("a va b musbat butun sonlar bo‘lib, a/(b − 15) va (b + 18)/a ham musbat butun sonlar bo‘lsa, a + b ning eng katta qiymatini toping.",
     ["114", "96", "81", "132"]),
    ("{1, 2, 3, …, 25} to‘plamning nechta bo‘sh bo‘lmagan qism to‘plamida barcha elementlarning eng katta umumiy bo‘luvchisi 3 ga teng?",
     ["236", "255", "224", "240"]),
    ("a, b, c haqiqiy sonlar uchun a³ + b³ + c³ = 70, 1/(ab) + 1/(bc) + 1/(ca) = 1 va 1/a + 1/b + 1/c = 2 bo‘lsa, a + b + c ni toping.",
     ["7", "5", "6", "8"]),
    ("Chigirtka koordinatalar tekisligining (0; 0) nuqtasida turibdi. U har qadamda o‘ngga, chapga, tepaga yoki pastga 1 birlik sakraydi. "
     "Aynan 9 ta qadamdan keyin chigirtka nechta turli nuqtada bo‘lishi mumkin?", ["100", "81", "121", "90"]),
    ("(√3 + √2)⁶ sonidan kichik bo‘lgan eng katta butun sonni toping.", ["969", "970", "968", "971"]),
    ("2026! sonining oxirida nechta nol bor?", ["505", "405", "506", "500"]),
]

G11 = [
    ("A(−1; 3) va B(2; 9) nuqtalardan o‘tuvchi to‘g‘ri chiziq tenglamasini tuzing.", ["y = 2x + 5", "y = 2x + 1", "y = −2x + 1", "y = 3x + 6"]),
    ("Agar (5ab + 8bc − 2ac)/(ab + bc + ca) = 3 bo‘lsa, (c/a) · (1 − a/b) ifodaning qiymatini toping.", ["−0,4", "0,4", "2,5", "−2,5"]),
    ("a, b, c, d, e natural sonlar uchun a + b + c + d + e = 32 bo‘lsa, abcde ko‘paytmaning eng katta qiymatini toping.", ["10584", "10368", "10976", "9604"]),
    ("ABCD to‘rtburchakka tashqi aylana chizilgan. ∠BAC = 35°, ∠CAD = 25° va ∠ABD = 50° bo‘lsa, ∠ACB ni toping.", ["70°", "60°", "85°", "75°"]),
    ("Birinchi va oxirgi raqamlari yig‘indisi juft son bo‘ladigan barcha besh xonali sonlar sonini toping.", ["45000", "50000", "40000", "44500"]),
    ("y = x − 1 to‘g‘ri chiziqdagi M(x₁; y₁) nuqta uchun 0 < y₁ < 2 bo‘lsa, √(y₁² − 6x₁ + 15) + √(y₁² + 6x₁ + 3) ifodaning qiymatini toping.",
     ["6", "2", "4", "3"]),
    ("Uchi (2; −5) nuqtada bo‘lgan parabola absissa o‘qini kesib o‘tadigan nuqtalaridan biri (−13/3; 0). Ikkinchi kesishish nuqtasining absissasini toping.",
     ["25/3", "13/3", "−25/3", "7/3"]),
    ("Uchburchak burchaklari 1 : 2 : 3 nisbatda, eng kichik tomoni 7 ga teng. Uchburchakka tashqi chizilgan aylana radiusini toping.", ["7", "14", "7√3", "3,5"]),
    ("4 ta aylana va 2 ta to‘g‘ri chiziq eng ko‘pi bilan nechta nuqtada kesishadi?", ["29", "24", "31", "28"]),
    ("f(x) = √(9 − x²) va fⁿ(k) = f(f(…f(k)…)) (f funksiya n marta) bo‘lsin. f²⁰²⁵(−2) − f²⁰²⁵(√5) ni toping.", ["√5 − 2", "2 − √5", "0", "1"]),
    # 2-qism
    ("Agar sin2x = 3/5 bo‘lsa, tg(3π/4 − x) / ctg(3π/4 − x) ifodaning qiymatini toping.", ["4", "1/4", "2", "3/5"]),
    ("f(x) = x³ + αx² + βx + γ ko‘phad uchun f(1) = f(5) = f(6) = a va f(2) = f(3) = f(7) = b. a − b ni toping.", ["−12", "12", "6", "−6"]),
    ("Uchburchakning tomonlari 5, 7 va 8 ga teng. Uning eng katta va eng kichik burchaklari yig‘indisini toping.", ["120°", "90°", "135°", "105°"]),
    ("Hisoblang:\n(sin385° · cos395° + cos25° · sin35°) / (cos377° · cos43° − sin163° · sin43°)", ["√3", "−√3", "1", "√3/3"]),
    ("Qavariq to‘rtburchakning diagonallari yig‘indisi 12 ga teng. To‘rtburchak yuzining eng katta qiymatini toping.", ["18", "36", "9√2", "9√3"]),
    ("Tenglamalar sistemasi berilgan:\n2ˣ + 3ʸ = 17;   2ˣ⁺² − 3ʸ⁺¹ = 5.\nx² + y² ni toping.", ["13", "10", "25", "17"]),
    ("Hisoblang: 1/sin370° − √3/sin100°", ["4", "2", "−4", "2√3"]),
    ("{1, 2, 3, …, 2027} to‘plamning shunday qism to‘plamlari qaraladiki, ularda hech qaysi ikki elementning yig‘indisi 2027 ga ham, 2028 ga ham teng emas. "
     "Bunday qism to‘plam eng ko‘pi bilan nechta elementdan iborat bo‘lishi mumkin?", ["1014", "1013", "1352", "1015"]),
    ("ABC teng yonli uchburchakda AB = BC. Uning AD va CE medianalari o‘zaro perpendikulyar bo‘lsa, cos∠ADC ni toping.", ["√5/5", "√10/10", "2√5/5", "√2/4"]),
    ("A00B (to‘rt xonali son) AB (ikki xonali son) ga bo‘linadigan barcha AB ikki xonali sonlar sonini toping (A va B – noldan farqli raqamlar).",
     ["12", "9", "11", "21"]),
    # 3-qism
    ("f(x) = (3x + 2)/(x − 3) bo‘lsa,\nf(f(x + 60)) − f(f(x + 59)) + f(f(x + 58)) − … + f(f(x + 2)) − f(f(x + 1)) ning qiymatini toping.", ["30", "60", "0", "1"]),
    ("N = 2¹⁰ · 3⁹ · 7⁶ natural sonni necha xil usulda a² · b³ ko‘rinishida tasvirlash mumkin (a, b – natural sonlar)?", ["8", "6", "12", "9"]),
    ("A₁A₂…A₁₂ – muntazam o‘n ikki burchak. A₁A₅ va A₂A₉ diagonallar orasidagi o‘tkir burchakni toping.", ["75°", "60°", "45°", "67,5°"]),
    ("4 ta bola kinoteatrga bordi. Ular hammasi birinchi qatorda o‘tirmoqchi, lekin hech qaysi ikkitasi yonma-yon o‘tirmasin. "
     "Qatorda 12 ta o‘rindiq bo‘lsa, bolalar necha xil usulda o‘tira oladi?", ["3024", "126", "11880", "2520"]),
    ("2ᵖ + p² soni ham tub bo‘ladigan barcha p tub sonlar yig‘indisini toping.", ["3", "5", "2", "10"]),
    ("ABC teng yonli uchburchakda AB = AC va ∠BAC = 20°. AC tomonda D nuqta shunday olinganki, AD = BC. ∠ABD ni toping.", ["10°", "20°", "15°", "30°"]),
    ("1 dan 1000 gacha bo‘lgan natural sonlardan nechtasi 2 ga ham, 3 ga ham, 5 ga ham bo‘linmaydi?", ["266", "267", "334", "234"]),
    ("ABCD kvadratda M nuqta – CD tomonning o‘rtasi. AD tomonda E nuqta ∠BEM = ∠MED bo‘ladigan qilib olingan. AE : ED nisbatni toping.",
     ["3", "2", "5/3", "4"]),
    ("x² − 6[x] + 8 = 0 tenglamaning barcha haqiqiy ildizlari ko‘paytmasini toping ([x] – x ning butun qismi).", ["8√10", "8", "6√10", "4√10"]),
    ("(xy + yz + zx + x + y + z)⁶ ifodada qavslar ochilib, o‘xshash hadlar ixchamlangandan keyin nechta had hosil bo‘ladi?", ["231", "210", "252", "196"]),
]

GRADES = {'9': G9, '10': G10, '11': G11}
LEVEL = {'68': '9', '69': '9', '610': '10', '611': '11'}


def ball(i):
    return next(b for n, b in BALL if i < n)


def build(g):
    qs, r = GRADES[g], random.Random(f'chempion-matem-{g}')
    assert len(qs) == 30, (g, len(qs))
    pos = [i % 4 for i in range(30)]; r.shuffle(pos)
    out = []
    for i, (q, a) in enumerate(qs):
        assert len(a) == 4 and len(set(a)) == 4, (g, i + 1)
        w = a[1:]; r.shuffle(w); w.insert(pos[i], a[0])
        part = 1 if i < 10 else 2 if i < 20 else 3
        out.append({'q': q, 'a': w, 'c': pos[i], 'e': f'To‘g‘ri javob: {a[0]}', 'cat': f'Matematika · {g}-sinf · {part}-qism', 'b': ball(i)})
    return out


def pdf(g, qs):
    import html
    items = []
    for i, q in enumerate(qs):
        if i in (0, 10, 20):
            items.append(f'<h2>{(i // 10) + 1}-qism: har bir topshiriq {str(q["b"]).replace(".", ",")} balldan baholanadi</h2>')
        ops = ''.join(f'<span><b>{"ABCD"[j]})</b> {html.escape(o)}</span>' for j, o in enumerate(q['a']))
        items.append(f'<div class="q"><div class="t"><b>{i + 1}.</b> {html.escape(q["q"]).replace(chr(10), "<br>")}</div><div class="o">{ops}</div></div>')
    doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
body{{font:10.5pt/1.45 Inter,sans-serif;color:#141b2d;margin:0}}
.hdr{{display:flex;justify-content:space-between;align-items:center;background:linear-gradient(135deg,#0f2557,#2b5bd7);color:#fff;border-radius:4mm;padding:4mm 6mm;margin-bottom:4mm}}
.hdr h1{{margin:0;font-size:19pt;letter-spacing:1px}} .hdr .s{{font-size:9pt;opacity:.85}} .hdr .r{{text-align:right;font-weight:800;font-size:14pt}}
.ins{{font-size:9pt;color:#44506b;border-left:3px solid #2b5bd7;padding:1mm 3mm;margin-bottom:3mm}}
h2{{font-size:11pt;color:#2b5bd7;margin:4mm 0 2mm;border-bottom:1px solid #d6def0;padding-bottom:1mm}}
.q{{break-inside:avoid;margin:0 0 2.6mm}} .o{{display:grid;grid-template-columns:repeat(4,1fr);gap:1mm 4mm;margin-top:1mm}}
.o span{{white-space:nowrap}} .o b{{color:#2b5bd7}}
</style></head><body>
<div class="hdr"><div><h1>CHEMPION · MATEMATIKA {g}</h1><div class="s">Olimpiada topshiriqlari qolipida · 30 ta topshiriq · 50 ball</div></div>
<div class="r">{g}-sinf<br><span style="font-size:9pt;font-weight:400">@tarix_muallimi</span></div></div>
<div class="ins">Har bir topshiriqda bitta to‘g‘ri javob bor. 1–10 – 0,9 ball, 11–20 – 1,5 ball, 21–30 – 2,6 ball (jami 50 ball).</div>
{''.join(items)}</body></html>'''
    od = os.path.join(ROOT, 'mita_out', 'chempion'); os.makedirs(od, exist_ok=True)
    hp, pp = os.path.join(od, f'Matematika-{g}.html'), os.path.join(od, f'Matematika-{g}.pdf')
    open(hp, 'w', encoding='utf-8').write(doc)
    js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{hp}');await p.waitForTimeout(500);
await p.pdf({{path:{json.dumps(pp)},format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;text-align:center;font:8px Inter,sans-serif;color:#8a96b3">CHEMPION · Matematika {g} · <span class=pageNumber></span>/<span class=totalPages></span></div>',margin:{{top:'11mm',bottom:'13mm',left:'12mm',right:'12mm'}}}});await b.close()}})()'''
    subprocess.run(['node', '-e', js], check=True)
    return pp


def main():
    _checks()
    tests = {g: build(g) for g in GRADES}
    for g, qs in tests.items():
        assert abs(sum(q['b'] for q in qs) - 50) < 1e-9
    p = os.path.join(ROOT, 'vk.json'); d = json.load(open(p))
    cls = {k: {'title': f'Matematika · {g}-sinf olimpiada qolipida', 'questions': tests[g], 'pm': 50} for k, g in LEVEL.items()}
    d.setdefault('fan', {})['matem'] = {'cls': cls}
    json.dump(d, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
    key = []
    for g, qs in tests.items():
        print(pdf(g, qs))
        k = ''.join('ABCD'[q['c']] for q in qs)
        key.append(f'Matematika {g}-sinf: ' + ' '.join(f'{i}-{c}' for i, c in enumerate(k, 1)))
    open(os.path.join(ROOT, 'mita_out', 'chempion', 'Matematika-kalit.txt'), 'w').write('\n'.join(key) + '\n')
    print('\n'.join(key))


if __name__ == '__main__':
    main()
