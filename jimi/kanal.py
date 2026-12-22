"""Kanalga avtomatik joylash uchun kunlik to‘plam: python3 jimi/kanal.py SANA ZANJIR_N

mita_out/SANA/*.jpg + mita_out/zanjir/Zanjir-N.pdf → kanal/SANA/ (repoga commit qilinadi) va kanal.json:
  08:00 – Zanjir PDF, so‘ng Mita savollari har soatda bittadan (08:00, 09:00, …, 17:00), Toshkent vaqti.
Server (bot/server.py, kanal_tick) shu papkani GitHub’dan o‘qib, @tarix_muallimi kanaliga joylaydi.
Javoblar va kalit matni kanal.json ga yozilmaydi. 7 kundan eski papkalar o‘chiriladi.
"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'mita'))
from mita import caption  # noqa: E402
from mita_data import DAYS  # noqa: E402

START, KEEP = 8, 7


def main():
    day, zn = sys.argv[1], int(sys.argv[2])
    out = os.path.join(ROOT, 'kanal', day); os.makedirs(out, exist_ok=True)
    posts = []
    zp = os.path.join(ROOT, 'mita_out', 'zanjir', f'Zanjir-{zn}.pdf')
    if os.path.exists(zp):
        shutil.copy(zp, os.path.join(out, f'Zanjir-{zn}.pdf'))
        posts.append({'at': f'{START:02d}:00', 'type': 'document', 'file': f'Zanjir-{zn}.pdf',
                      'caption': f"🔗 ZANJIR № {zn} · {day[8:10]}.{day[5:7]}.{day[:4]}\n\n"
                                 "30 ta test · 5–11-sinf · yangilangan darsliklar asosida\n"
                                 "Javoblarni yozib boring va oxirgi sahifadagi kalit bilan tekshiring ✅\n\n#mini_sertifikat_time\n@tarix_muallimi"})
    for i, it in enumerate(dict(DAYS)[day]):
        src = os.path.join(ROOT, 'mita_out', day, f'mita_{day}_{i + 1:02d}.jpg')
        assert os.path.exists(src), src
        shutil.copy(src, os.path.join(out, f'{i + 1:02d}.jpg'))
        posts.append({'at': f'{START + i:02d}:00', 'type': 'photo', 'file': f'{i + 1:02d}.jpg', 'caption': caption(it)})
    json.dump({'day': day, 'posts': posts}, open(os.path.join(out, 'kanal.json'), 'w'), ensure_ascii=False, indent=1)
    base = os.path.join(ROOT, 'kanal')  # eski papkalarni tozalash
    for d in sorted(x for x in os.listdir(base) if os.path.isdir(os.path.join(base, x)))[:-KEEP]:
        shutil.rmtree(os.path.join(base, d))
    print(out, len(posts), 'ta post')


if __name__ == '__main__':
    main()
