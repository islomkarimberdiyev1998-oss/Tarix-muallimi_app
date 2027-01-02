#!/usr/bin/env python3
"""Tarix muallim — natijalar serveri (@Tarixustoz_bot uchun).

Faqat Python 3 standart kutubxonasi ishlatiladi (qo'shimcha o'rnatish shart emas).

Vazifasi:
  * Mini App'dan ishtirokchilar natijalarini qabul qilish va SQLite bazada saqlash;
  * umumiy reytingni berish (hamma uchun);
  * admin uchun batafsil natijalar va bot orqali ishtirokchiga xabar yuborish.

Har bir so'rov Telegram initData imzosi (BOT_TOKEN bilan HMAC) orqali tekshiriladi,
shuning uchun boshqa birov o'zini ishtirokchi yoki admin qilib ko'rsata olmaydi.

Muhit o'zgaruvchilari:
  BOT_TOKEN   — @BotFather bergan token (majburiy)
  ADMIN_IDS   — admin Telegram ID lari, vergul bilan: 123456789,987654321
  PORT        — tinglanadigan port (standart 8080)
  DB_PATH     — baza fayli (standart results.db)
  ALLOW_ORIGIN— Mini App manzili, masalan https://foydalanuvchi.github.io (standart *)
  PUBLIC_URL  — serverning ochiq manzili (webhook uchun; bo'lmasa so'rovdagi Host olinadi)

Telegram Stars to'lovlari uchun server /tg/hook manzilida bot webhook'ini qabul qiladi
(admin ilovadagi «Webhook'ni ulash» tugmasi bilan yoqadi). Webhook yoqilgach bot
yangilanishlarini shu server oladi: /start, /paysupport, to'lovni tasdiqlash.
"""
import hashlib
import hmac
import json
import os
import re
import sqlite3
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

_RAW_TOKEN = os.environ.get("BOT_TOKEN", "")
# Telefonda nusxalashda paydo bo'ladigan belgilarni tozalash: bo'sh joy, ko'rinmas belgilar, uzun chiziqlar
_norm = re.sub(r"[\s\u200b-\u200f\u2060\ufeff]+", "", _RAW_TOKEN)
_norm = re.sub("[\u2010-\u2015\u2212]", "-", _norm)
_m = re.search(r"\d{5,}:[A-Za-z0-9_-]{30,}", _norm)
BOT_TOKEN = _m.group(0) if _m else _norm
TOKEN_OK = bool(_m)


def token_hint():
    """Tokenning faqat shaklini qaytaradi (tokenning o'zini emas)."""
    r = _RAW_TOKEN
    left, _, right = r.strip().partition(":")
    odd = sorted({f"U+{ord(c):04X}" for c in r if not (c.isascii() and (c.isalnum() or c in "_-:"))})
    return {"length": len(r), "colons": r.count(":"), "digits_before_colon": sum(c.isdigit() for c in left),
            "chars_after_colon": len(right), "odd_chars": odd[:8], "is_placeholder": r.strip() == "TOKEN"}
ADMIN_IDS = {int(x) for x in re.findall(r"\d+", os.environ.get("ADMIN_IDS", ""))}
PORT = int(os.environ.get("PORT", "8080"))
DB_PATH = os.environ.get("DB_PATH", "results.db")
ALLOW_ORIGIN = os.environ.get("ALLOW_ORIGIN", "*")
CHANNEL = os.environ.get("CHANNEL", "@tarix_muallimi")  # ilovadan foydalanish uchun a'zo bo'linadigan kanal
INIT_MAX_AGE = 30 * 24 * 3600  # initData 30 kungacha amal qiladi
PT_MAX = 50
TOPIC_RE = re.compile(r"^[\w\-]{1,60}$")

_lock = threading.Lock()
_db = sqlite3.connect(DB_PATH, check_same_thread=False)
_db.executescript(
    """
CREATE TABLE IF NOT EXISTS users(
  id INTEGER PRIMARY KEY, first_name TEXT, last_name TEXT, username TEXT,
  photo_url TEXT, first_seen INTEGER, last_seen INTEGER);
CREATE TABLE IF NOT EXISTS exchanges(
  rid TEXT, user_id INTEGER, pts INTEGER, coins INTEGER, at INTEGER, PRIMARY KEY(user_id, rid));
CREATE TABLE IF NOT EXISTS points(
  user_id INTEGER, topic TEXT, title TEXT, pts REAL, updated INTEGER,
  PRIMARY KEY(user_id, topic));
CREATE TABLE IF NOT EXISTS attempts(
  id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, topic TEXT, title TEXT,
  ok INTEGER, n INTEGER, pts REAL, first INTEGER, at INTEGER);
CREATE INDEX IF NOT EXISTS att_user ON attempts(user_id, at);
CREATE TABLE IF NOT EXISTS refs(
  user_id INTEGER PRIMARY KEY, ref_by INTEGER, at INTEGER);
CREATE INDEX IF NOT EXISTS refs_by ON refs(ref_by);
CREATE TABLE IF NOT EXISTS settings(k TEXT PRIMARY KEY, v TEXT);
CREATE TABLE IF NOT EXISTS purchases(
  charge_id TEXT PRIMARY KEY, user_id INTEGER, sec TEXT, amount INTEGER, at INTEGER, refunded INTEGER DEFAULT 0);
CREATE INDEX IF NOT EXISTS pur_user ON purchases(user_id);
CREATE TABLE IF NOT EXISTS kanal_log(
  day TEXT, idx INTEGER, at INTEGER, ok INTEGER, PRIMARY KEY(day, idx));
CREATE TABLE IF NOT EXISTS vk_apps(
  user_id INTEGER PRIMARY KEY, first TEXT, last TEXT, cls TEXT, at INTEGER);
CREATE TABLE IF NOT EXISTS vk_res(
  user_id INTEGER PRIMARY KEY, cls TEXT, ok INTEGER, n INTEGER, secs INTEGER, at INTEGER);
CREATE TABLE IF NOT EXISTS tq_res(
  user_id INTEGER, qid TEXT, name TEXT, ok INTEGER, n INTEGER, secs INTEGER, at INTEGER, PRIMARY KEY(user_id, qid));
CREATE INDEX IF NOT EXISTS tq_q ON tq_res(qid);
CREATE TABLE IF NOT EXISTS ch_users(
  user_id INTEGER PRIMARY KEY, elo REAL, g INTEGER, w INTEGER, d INTEGER, l INTEGER, sp INTEGER, sw INTEGER, at INTEGER);
CREATE TABLE IF NOT EXISTS ch_games(
  user_id INTEGER, sid TEXT, no INTEGER, lv INTEGER, r INTEGER, tc TEXT, n INTEGER, elo REAL, at INTEGER,
  PRIMARY KEY(user_id, sid, no));
CREATE TABLE IF NOT EXISTS sh_users(
  user_id INTEGER PRIMARY KEY, elo REAL, g INTEGER, w INTEGER, d INTEGER, l INTEGER, sp INTEGER, sw INTEGER, at INTEGER);
CREATE TABLE IF NOT EXISTS sh_games(
  user_id INTEGER, sid TEXT, no INTEGER, lv INTEGER, r INTEGER, tc TEXT, n INTEGER, elo REAL, at INTEGER,
  PRIMARY KEY(user_id, sid, no));
"""
)
_db.commit()
try:  # soxta ball uchun bloklash belgisi (eski bazalarga ustun qo'shiladi)
    _db.execute("ALTER TABLE users ADD COLUMN banned INTEGER DEFAULT 0")
    _db.commit()
except sqlite3.OperationalError:
    pass
for _sql in ("ALTER TABLE vk_apps ADD COLUMN school TEXT", "ALTER TABLE vk_res ADD COLUMN ball REAL DEFAULT 0",
             "ALTER TABLE vk_apps ADD COLUMN fan TEXT DEFAULT 'tarix'", "ALTER TABLE vk_res ADD COLUMN fan TEXT DEFAULT 'tarix'"):
    try:  # «CHEMPION» viktorinasi: maktab, olimpiada balli va fan
        _db.execute(_sql)
        _db.commit()
    except sqlite3.OperationalError:
        pass


# «CHEMPION»: eski formatdagi (sinf bo‘yicha) arizalar bir marta 6–8-sinf darajasiga (fan – tarix) o‘tkaziladi.
# Avval nusxasi vk_apps_arx ga yoziladi (o‘chirilmaydi); VK_ROUND o‘zgarsa – yana bir marta.
VK_ROUND = "2"
if (_db.execute("SELECT v FROM settings WHERE k='vk_round'").fetchone() or [None])[0] != VK_ROUND:
    _db.execute("CREATE TABLE IF NOT EXISTS vk_apps_arx(round TEXT, user_id INTEGER, first TEXT, last TEXT, cls TEXT, at INTEGER, school TEXT, fan TEXT)")
    _db.execute("INSERT INTO vk_apps_arx SELECT ?,user_id,first,last,cls,at,school,fan FROM vk_apps", ("2",))
    _db.execute("UPDATE vk_apps SET cls='68' WHERE cls IS NULL OR cls NOT IN ('68','69','610','611')")
    _db.execute("UPDATE vk_apps SET fan='tarix' WHERE fan IS NULL OR fan=''")
    _db.execute("INSERT OR REPLACE INTO settings(k,v) VALUES('vk_round',?)", (VK_ROUND,))
    _db.commit()


def is_banned(uid):
    r = _db.execute("SELECT banned FROM users WHERE id=?", (uid,)).fetchone()
    return bool(r and r[0])


def check_init_data(init_data):
    """Telegram WebApp initData imzosini tekshiradi; foydalanuvchi lug'atini qaytaradi."""
    if not BOT_TOKEN or not init_data:
        return None
    try:
        pairs = urllib.parse.parse_qsl(init_data, keep_blank_values=True, strict_parsing=True)
    except ValueError:
        return None
    data = dict(pairs)
    got = data.pop("hash", "")
    secret = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
    # Telegram 8.0+ initData'da «signature» maydoni bor; ikkala variant ham tekshiriladi
    variants = [data, {k: v for k, v in data.items() if k != "signature"}]
    if not any(hmac.compare_digest(
            hmac.new(secret, "\n".join(f"{k}={d[k]}" for k in sorted(d)).encode(), hashlib.sha256).hexdigest(), got)
            for d in variants):
        return None
    try:
        if time.time() - int(data.get("auth_date", "0")) > INIT_MAX_AGE:
            return None
        user = json.loads(data.get("user", "null"))
    except (ValueError, TypeError):
        return None
    if not isinstance(user, dict) or not isinstance(user.get("id"), int):
        return None
    return user


def _s(v, n=100):
    return v[:n] if isinstance(v, str) else None


def touch_user(u):
    now = int(time.time())
    photo = _s(u.get("photo_url"), 300)
    if photo and not photo.startswith("https://"):
        photo = None
    _db.execute(
        """INSERT INTO users(id,first_name,last_name,username,photo_url,first_seen,last_seen)
           VALUES(?,?,?,?,?,?,?)
           ON CONFLICT(id) DO UPDATE SET first_name=excluded.first_name,last_name=excluded.last_name,
           username=excluded.username,photo_url=excluded.photo_url,last_seen=excluded.last_seen""",
        (u["id"], _s(u.get("first_name")), _s(u.get("last_name")), _s(u.get("username"), 40), photo, now, now),
    )


# «CHEMPION» viktorinasi: ariza (ism, familiya, maktab, daraja) va bir martalik natija.
# Kuni – VK_DAY, 09:00–10:00 (Toshkent vaqti); darajalar: 6–8, 6–9, 6–10, 6–11-sinf (ikkinchi chorakgacha).
VK_DAY = os.environ.get("VK_DAY", "2026-12-29")
VK_CLS = ("68", "69", "610", "611")
VK_FAN = ("tarix", "ingliz", "ona", "rus", "matem", "fizika", "kimyo", "bio", "geo", "huquq")
VK_FROM, VK_TO = 9 * 60, 10 * 60 + 15  # natija qabul qilinadigan vaqt (daqiqa; 15 daqiqa zaxira)


def tash_min(t=None):
    g = time.gmtime((time.time() if t is None else t) + 5 * 3600)
    return g.tm_hour * 60 + g.tm_min


def tash_day(t=None):
    return time.strftime("%Y-%m-%d", time.gmtime((time.time() if t is None else t) + 5 * 3600))


def vk_me(uid):
    a = _db.execute("SELECT first,last,cls,at,school,fan FROM vk_apps WHERE user_id=?", (uid,)).fetchone()
    r = _db.execute("SELECT cls,ok,n,secs,at,ball,fan FROM vk_res WHERE user_id=?", (uid,)).fetchone()
    a = a if a and a[2] in VK_CLS else None  # eski (sinflar bo‘yicha) arizalar – qayta to‘ldiriladi
    return {"day": VK_DAY, "today": tash_day(), "min": tash_min(),
            "app": a and {"first": a[0], "last": a[1], "cls": a[2], "at": a[3], "school": a[4] or "", "fan": a[5] or "tarix"},
            "res": r and {"cls": r[0], "ok": r[1], "n": r[2], "secs": r[3], "at": r[4], "ball": r[5] or 0, "fan": r[6] or "tarix"}}


def vk_rank():
    """Fan va daraja bo‘yicha reyting: [{fan, cls, apps, res:[…]}] (ball ↓, to‘g‘ri ↓, vaqt ↑)."""
    out = []
    for f in VK_FAN:
        for c in VK_CLS:
            rows = _db.execute(
                """SELECT r.user_id,a.first,a.last,r.ok,r.n,r.secs,u.username,a.school,r.ball FROM vk_res r
                   JOIN vk_apps a ON a.user_id=r.user_id LEFT JOIN users u ON u.id=r.user_id
                   WHERE r.cls=? AND COALESCE(r.fan,'tarix')=? ORDER BY r.ball DESC, r.ok DESC, r.secs ASC, r.at ASC""",
                (c, f)).fetchall()
            apps = _db.execute("SELECT COUNT(*) FROM vk_apps WHERE cls=? AND COALESCE(fan,'tarix')=?", (c, f)).fetchone()[0]
            if not apps and not rows:
                continue
            out.append({"fan": f, "cls": c, "apps": apps,
                        "res": [{"id": x[0], "name": f"{x[1]} {x[2]}", "ok": x[3], "n": x[4], "secs": x[5],
                                 "username": x[6], "school": x[7] or "", "ball": x[8] or 0,
                                 # 1–3 – CHEMPION sertifikati, 4–7 – maqtov yorlig‘i
                                 "award": "chempion" if i < 3 else "maqtov" if i < 7 else ""}
                                for i, x in enumerate(rows)]})
    return out


RATE_PAGE, RATE_MAX = 100, 1_000_000  # reyting sahifalab beriladi: har safar 100 kishi, jami 1 000 000 tagacha


def page_off(v):
    try:
        return min(max(int(v), 0), RATE_MAX)
    except (TypeError, ValueError, OverflowError):
        return 0


TQ_ID = re.compile(r"^tq-[a-z0-9]{1,8}-\d{1,3}$")


def tq_top(qid, uid, off=0):
    """«Tezkor quiz» reytingi: o‘rin, ism-familiya, ball (to‘g‘ri javoblar), sarflangan vaqt; faqat birinchi urinish."""
    rows = _db.execute(
        """SELECT t.user_id,t.name,t.ok,t.n,t.secs FROM tq_res t LEFT JOIN users u ON u.id=t.user_id
           WHERE t.qid=? AND COALESCE(u.banned,0)=0 ORDER BY t.ok DESC, t.secs ASC, t.at ASC""", (qid,)).fetchall()
    top = [{"place": i + 1, "name": r[1], "ok": r[2], "n": r[3], "secs": r[4], "me": r[0] == uid} for i, r in enumerate(rows)]
    me = next((x for x in top if x["me"]), None)
    return {"qid": qid, "count": len(top), "off": off, "top": top[off:off + RATE_PAGE], "me": me}


# «Shaxmat» va «Shashka» (Qiziqarli tarix), k – jadval old qo‘shimchasi: 'ch' yoki 'sh' (faqat shu ikkisi). Har partiyadan keyin Elo reytingi. r: 2 – g‘alaba, 1 – durang, 0 – mag‘lubiyat.
CH_BOT = {1: 800, 2: 1200, 3: 1600}  # daraja -> kompyuter reytingi (index.html CH_LV bilan bir xil)
CH_GID = re.compile(r"^([a-z0-9]{6,20})-([1-7])$")
CH_COL = ("elo", "g", "w", "d", "l", "sp", "sw")


def ch_elo(elo, g, lv, r):
    e = 1 / (1 + 10 ** ((CH_BOT[lv] - elo) / 400))
    return max(100.0, round(elo + (32 if g < 20 else 16) * (r / 2 - e), 1))


def ch_me(k, uid):
    r = _db.execute(f"SELECT elo,g,w,d,l,sp,sw FROM {k}_users WHERE user_id=?", (uid,)).fetchone()
    return dict(zip(CH_COL, r or (1000.0, 0, 0, 0, 0, 0, 0)))


def ch_result(k, uid, sid, no, lv, r, tc, n):
    """Partiyani bir marta yozadi va reytingni yangilaydi; set tugaganini o‘zi aniqlaydi. Takror yuborilsa – False."""
    def score():
        a = [x[0] for x in _db.execute(f"SELECT r FROM {k}_games WHERE user_id=? AND sid=?", (uid, sid))]
        return sum(a), 2 * len(a) - sum(a), len(a)

    def over(s):
        return s[0] > n or s[1] > n or s[2] >= n
    if over(score()):
        return False
    m = ch_me(k, uid)
    elo = ch_elo(m["elo"], m["g"], lv, r)
    now = int(time.time())
    if _db.execute(f"INSERT OR IGNORE INTO {k}_games(user_id,sid,no,lv,r,tc,n,elo,at) VALUES(?,?,?,?,?,?,?,?,?)",
                   (uid, sid, no, lv, r, tc, n, elo, now)).rowcount != 1:
        return False
    s = score()
    fin = over(s)
    _db.execute(f"INSERT OR REPLACE INTO {k}_users(user_id,elo,g,w,d,l,sp,sw,at) VALUES(?,?,?,?,?,?,?,?,?)",
                (uid, elo, m["g"] + 1, m["w"] + (r == 2), m["d"] + (r == 1), m["l"] + (r == 0),
                 m["sp"] + fin, m["sw"] + (fin and s[0] > s[1]), now))
    return True


def ch_top(k, uid, off=0):
    _db.row_factory = sqlite3.Row
    rows = _db.execute(
        f"""SELECT c.*,u.first_name,u.last_name FROM {k}_users c JOIN users u ON u.id=c.user_id
           WHERE COALESCE(u.banned,0)=0 ORDER BY c.elo DESC, c.w DESC, c.at ASC""").fetchall()
    _db.row_factory = None
    top = [{"place": i + 1, "name": name_of(r), "elo": r["elo"], "w": r["w"], "d": r["d"], "l": r["l"],
            "me": r["user_id"] == uid} for i, r in enumerate(rows)]
    return {"count": len(top), "off": off, "top": top[off:off + RATE_PAGE], "mine": next((x for x in top if x["me"]), None), "me": ch_me(k, uid)}


def valid_pts(v):
    return isinstance(v, (int, float)) and 0 <= v <= PT_MAX


def in_rating(topic):
    # «Qiziqarli tarix» (qz_*, Jumanji – jm*) tanga beradi, umumiy reytingga qo'shilmaydi.
    # Xronogame (xg-*) va Krossvord (kr-*) ham endi tanga beradi, lekin avval olingan ballari reytingda qoladi.
    return not topic.startswith(("qz_", "jm"))


def save_points(uid, topic, title, pts):
    # Reytingga faqat birinchi urinish yoziladi; u test davomida faqat o'sadi -> eng kattasi saqlanadi.
    if not in_rating(topic):
        return
    _db.execute(
        """INSERT INTO points(user_id,topic,title,pts,updated) VALUES(?,?,?,?,?)
           ON CONFLICT(user_id,topic) DO UPDATE SET title=excluded.title,
           pts=MAX(points.pts,excluded.pts),updated=excluded.updated""",
        (uid, topic, _s(title, 200), round(float(pts), 1), int(time.time())),
    )


REF_NEW_SEC = 3 * 24 * 3600  # taklif faqat yangi foydalanuvchi uchun (3 kun ichida) hisoblanadi


def ref_count(uid):
    return _db.execute("SELECT COUNT(*) FROM refs WHERE ref_by=?", (uid,)).fetchone()[0]


def add_ref(uid, ref_by):
    """uid foydalanuvchini ref_by taklif qilgan deb yozadi. Natija: (ok, sabab)."""
    if not isinstance(ref_by, int) or ref_by <= 0 or ref_by == uid:
        return False, "self"
    if _db.execute("SELECT 1 FROM refs WHERE user_id=?", (uid,)).fetchone():
        return False, "done"
    if not _db.execute("SELECT 1 FROM users WHERE id=?", (ref_by,)).fetchone():
        return False, "noref"
    row = _db.execute("SELECT first_seen FROM users WHERE id=?", (uid,)).fetchone()
    now = int(time.time())
    if row and row[0] and now - row[0] > REF_NEW_SEC:
        return False, "old"
    _db.execute("INSERT INTO refs(user_id,ref_by,at) VALUES(?,?,?)", (uid, ref_by, now))
    return True, "ok"


EX_RATE, EX_COINS = 100, 10  # 100 ochko -> 10 tanga; almashtirilgan ochko reytingdan ayiriladi


def ex_of(uid):
    r = _db.execute("SELECT COALESCE(SUM(pts),0), COALESCE(SUM(coins),0) FROM exchanges WHERE user_id=?", (uid,)).fetchone()
    return {"pts": r[0], "coins": r[1]}


def exchange(uid, pts, rid):
    """Ochkoni tangaga almashtirish. rid takrorlansa, qayta ayirilmaydi."""
    if _db.execute("SELECT 1 FROM exchanges WHERE user_id=? AND rid=?", (uid, rid)).fetchone():
        return {"ok": True, "ex": ex_of(uid)}
    gross = _db.execute(
        "SELECT COALESCE(SUM(pts),0) FROM points WHERE user_id=? AND topic NOT LIKE 'qz!_%' ESCAPE '!' "
        "AND topic NOT LIKE 'jm%'", (uid,)).fetchone()[0]
    avail = round(gross - ex_of(uid)["pts"], 1)
    if pts > avail:
        return {"ok": False, "avail": max(0, avail), "ex": ex_of(uid)}
    _db.execute("INSERT INTO exchanges(rid,user_id,pts,coins,at) VALUES(?,?,?,?,?)",
                (rid, uid, pts, pts // EX_RATE * EX_COINS, int(time.time())))
    return {"ok": True, "ex": ex_of(uid)}


def name_of(r):
    return " ".join(x for x in (r["first_name"], r["last_name"]) if x) or "Ishtirokchi"


def leaderboard(limit=None, banned=False):
    """Reyting; bloklanganlar (soxta ball) faqat banned=True bo'lsa (admin ro'yxati) qo'shiladi."""
    _db.row_factory = sqlite3.Row
    rows = _db.execute(
        """SELECT u.*, COALESCE(SUM(p.pts),0)
             - COALESCE((SELECT SUM(e.pts) FROM exchanges e WHERE e.user_id=u.id),0) AS total,
           COUNT(p.topic) AS topics
           FROM users u LEFT JOIN points p ON p.user_id=u.id
             AND p.topic NOT LIKE 'qz!_%' ESCAPE '!' AND p.topic NOT LIKE 'jm%'"""
        + ("" if banned else " WHERE COALESCE(u.banned,0)=0") +
        """ GROUP BY u.id ORDER BY total DESC, u.first_seen ASC"""
    ).fetchall()
    _db.row_factory = None
    return rows[:limit] if limit else rows


def tg_call(method, params):
    body = json.dumps(params).encode()
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{BOT_TOKEN}/{method}",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return json.load(e)
        except ValueError:
            return {"ok": False, "description": f"HTTP {e.code}"}
    except OSError:
        return {"ok": False, "description": "network"}


def is_member(uid):
    """Kanalga a'zomi: True/False; aniqlab bo'lmasa (bot kanal admini emas va h.k.) None."""
    if not CHANNEL:
        return True
    r = tg_call("getChatMember", {"chat_id": CHANNEL, "user_id": uid})
    if not r.get("ok"):
        return None
    m = r.get("result") or {}
    st = m.get("status")
    if st in ("creator", "administrator", "member"):
        return True
    if st == "restricted":
        return bool(m.get("is_member"))
    return False


def channel_diag():
    """/health uchun: qaysi bot ishlayapti va u kanalda adminmi."""
    me = tg_call("getMe", {})
    if not me.get("ok"):
        return {"bot": None, "bot_error": me.get("description")}
    bot = me["result"]
    out = {"bot": "@" + str(bot.get("username")), "channel": CHANNEL}
    if CHANNEL:
        r = tg_call("getChatMember", {"chat_id": CHANNEL, "user_id": bot["id"]})
        if r.get("ok"):
            st = (r.get("result") or {}).get("status")
            out["bot_in_channel"] = st
            out["channel_check"] = "ishlaydi" if st in ("administrator", "creator") else "bot kanalda admin emas"
        else:
            out["channel_check"] = "xato: " + str(r.get("description"))
    return out


def send_message(chat_id, text):
    body = json.dumps({"chat_id": chat_id, "text": text}).encode()
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return json.load(e)
        except ValueError:
            return {"ok": False, "description": f"HTTP {e.code}"}
    except OSError:
        return {"ok": False, "description": "network"}


# ===== Har juma: faol o'quvchilarni «Faxriy yorliq» bilan taqdirlash =====
# Juma kuni (Toshkent vaqti) AWARD_HOUR dan keyin birinchi kelgan so'rovda (yoki `python3 server.py award`
# buyrug'i bilan) o'tgan 7 kunning eng faol o'quvchilari aniqlanadi va har biriga bot orqali shaxsiy xabar
# (bot/faxriy.jpg bo'lsa – rasm bilan) yuboriladi. Bir hafta uchun faqat bir marta.
TZ_SEC = 5 * 3600  # Toshkent: UTC+5
AWARD_HOUR = int(os.environ.get("AWARD_HOUR", "18"))
AWARD_TOP = int(os.environ.get("AWARD_TOP", "10"))  # nechta o'quvchi taqdirlanadi
AWARD_MIN = int(os.environ.get("AWARD_MIN", "2"))  # haftada kamida nechta test ishlagan bo'lishi kerak
AWARD_IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "faxriy.jpg")
_db.executescript(
    """CREATE TABLE IF NOT EXISTS awards(
  week TEXT, user_id INTEGER, place INTEGER, score REAL, tests INTEGER, sent INTEGER DEFAULT 0, at INTEGER,
  PRIMARY KEY(week, user_id));"""
)
_db.commit()
_award_busy = threading.Lock()


def award_boundary(now=None):
    """Eng so'nggi «juma AWARD_HOUR:00» (Toshkent) vaqti – UTC soniyalarda."""
    now = int(now if now is not None else time.time())
    loc = now + TZ_SEC
    day = loc // 86400  # 1970-01-01 – payshanba (weekday 3); juma = 4
    wd = (day + 3) % 7
    b = (day - (wd - 4) % 7) * 86400 + AWARD_HOUR * 3600
    if b > loc:
        b -= 7 * 86400
    return b - TZ_SEC


def week_key(b):
    return time.strftime("%Y-%m-%d", time.gmtime(b + TZ_SEC))


def _setting(k, v=None):
    if v is None:
        r = _db.execute("SELECT v FROM settings WHERE k=?", (k,)).fetchone()
        return r[0] if r else None
    _db.execute("INSERT INTO settings(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v", (k, v))


def award_candidates(b):
    """[(user_id, ism, testlar, ball)] – [b-7 kun, b) oralig'ida eng faol o'quvchilar."""
    rows = _db.execute(
        """SELECT a.user_id, u.first_name, u.last_name, COUNT(*) c, COALESCE(SUM(a.pts),0) s
           FROM attempts a JOIN users u ON u.id=a.user_id
           WHERE a.at>=? AND a.at<? AND COALESCE(u.banned,0)=0 GROUP BY a.user_id HAVING c>=?
           ORDER BY s DESC, c DESC LIMIT ?""",
        (b - 7 * 86400, b, AWARD_MIN, AWARD_TOP + len(ADMIN_IDS))).fetchall()
    out = []
    for uid, fn, ln, c, s in rows:
        if uid in ADMIN_IDS:
            continue
        out.append((uid, " ".join(x for x in (fn, ln) if x) or "O'quvchi", c, round(s, 1)))
    return out[:AWARD_TOP]


def award_text(name, place, tests, score, b):
    d = time.strftime("%d.%m.%Y", time.gmtime(b + TZ_SEC))
    medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(place, "🏅")
    return (f"🏅 FAXRIY YORLIQ 🏅\n\n"
            f"Hurmatli {name}!\n\n"
            f"«Tarix muallim» ilovasi sizni {d} gacha bo'lgan haftaning eng faol o'quvchilaridan biri "
            f"sifatida FAXRIY YORLIQ bilan taqdirlaydi!\n\n"
            f"{medal} Haftalik o'rin: {place}\n"
            f"📝 Ishlangan testlar: {tests} ta\n"
            f"⭐ To'plangan ball: {format(score, 'g').replace('.', ',')}\n\n"
            f"Tarixni o'rganishda davom eting – keyingi juma yana sizni kutamiz! 📚")


def send_photo_file(chat_id, path, caption):
    """Rasmni fayl sifatida yuklab yuboradi (multipart). Birinchi yuklashdagi file_id keyingi safar ishlatiladi."""
    fid = _setting("award_file_id")
    if fid:
        r = tg_call("sendPhoto", {"chat_id": chat_id, "photo": fid, "caption": caption})
        if r.get("ok"):
            return r
    bnd = "----tm" + hashlib.md5(str(time.time()).encode()).hexdigest()
    parts = []
    for k, v in (("chat_id", str(chat_id)), ("caption", caption)):
        parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    with open(path, "rb") as f:
        img = f.read()
    parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="photo"; filename="faxriy.jpg"\r\n'
                 f'Content-Type: image/jpeg\r\n\r\n'.encode() + img + b"\r\n")
    parts.append(f"--{bnd}--\r\n".encode())
    req = urllib.request.Request(f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto", data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={bnd}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            r = json.load(resp)
    except urllib.error.HTTPError as e:
        try:
            r = json.load(e)
        except ValueError:
            r = {"ok": False, "description": f"HTTP {e.code}"}
    except OSError:
        r = {"ok": False, "description": "network"}
    if r.get("ok"):
        ph = (r.get("result") or {}).get("photo") or []
        if ph:
            with _lock:
                _setting("award_file_id", ph[-1].get("file_id"))
                _db.commit()
    return r


def send_award(uid, text):
    if os.path.isfile(AWARD_IMG):
        r = send_photo_file(uid, AWARD_IMG, text)
        if r.get("ok"):
            return r
    return send_message(uid, text)


def run_award(force=False):
    """Shu hafta uchun taqdirlashni o'tkazadi. Natija: {'week', 'sent', 'failed', 'skipped'}."""
    if not BOT_TOKEN or not _award_busy.acquire(blocking=False):
        return {"skipped": "busy"}
    try:
        b = award_boundary()
        wk = week_key(b)
        with _lock:
            last = _setting("award_week")
            if last is None and not force:
                # birinchi ishga tushirish: o'tgan haftani taqdirlamaymiz, keyingi jumadan boshlanadi
                _setting("award_week", wk)
                _db.commit()
                return {"week": wk, "skipped": "init"}
            if last == wk and not force:
                return {"week": wk, "skipped": "done"}
            _setting("award_week", wk)
            done = {r[0] for r in _db.execute("SELECT user_id FROM awards WHERE week=? AND sent=1", (wk,))}
            cand = award_candidates(b)
            now = int(time.time())
            for i, (uid, _n, c, s) in enumerate(cand, 1):
                _db.execute("INSERT OR IGNORE INTO awards(week,user_id,place,score,tests,at) VALUES(?,?,?,?,?,?)",
                            (wk, uid, i, s, c, now))
            _db.commit()
        sent = failed = 0
        for i, (uid, name, c, s) in enumerate(cand, 1):
            if uid in done:
                continue
            r = send_award(uid, award_text(name, i, c, s, b))
            with _lock:
                if r.get("ok"):
                    sent += 1
                    _db.execute("UPDATE awards SET sent=1 WHERE week=? AND user_id=?", (wk, uid))
                else:
                    failed += 1
                _db.commit()
            time.sleep(0.05)
        return {"week": wk, "sent": sent, "failed": failed, "total": len(cand)}
    finally:
        _award_busy.release()


# ===== «CHEMPION» viktorinasi g'oliblariga sertifikat =====
# VK_DAY kuni 10:20 dan keyin (Toshkent) birinchi kelgan so'rovda (yoki `python3 server.py vkcert`) har fan × daraja
# bo'yicha 1–3-o'rinlarga CHEMPION sertifikati, 4–7-o'rinlarga maqtov yorlig'i bot orqali shaxsiy xabarda yuboriladi.
# Shablonlar: bot/vk_cert_<o'rin>.jpg (jimi/sertifikat/make.js); ism, maktab, fan/daraja/ball – Pillow bilan
# (bot/cert_font*.ttf) yoziladi; Pillow bo'lmasa shablonning o'zi va matn yuboriladi. Har kishiga bir marta.
VK_FAN_N = {"tarix": "Tarix", "ingliz": "Ingliz tili", "ona": "Ona tili", "rus": "Rus tili", "matem": "Matematika",
            "fizika": "Fizika", "kimyo": "Kimyo", "bio": "Biologiya", "geo": "Geografiya", "huquq": "Huquq"}
VK_CLS_N = {"68": "6–8-sinf", "69": "6–9-sinf", "610": "6–10-sinf", "611": "6–11-sinf"}
VK_CERT_TOP = 7
VK_CERT_MIN = VK_TO + 5  # 10:20
_BOT_DIR = os.path.dirname(os.path.abspath(__file__))
_db.executescript(
    """CREATE TABLE IF NOT EXISTS vk_cert(
  user_id INTEGER PRIMARY KEY, fan TEXT, cls TEXT, place INTEGER, ball REAL, sent INTEGER DEFAULT 0, at INTEGER);"""
)
_db.commit()
_vkcert_busy = threading.Lock()


def _num(v):
    return format(round(float(v or 0), 2), "g").replace(".", ",")


def vk_winners():
    """[(uid, ism, maktab, fan, daraja, o'rin, ball, to'g'ri, jami)] – bloklanganlar va adminlar chiqarib tashlanadi."""
    out = []
    for g in vk_rank():
        place = 0
        for x in g["res"]:
            if x["id"] in ADMIN_IDS or is_banned(x["id"]) or not x["ball"]:
                continue
            place += 1
            if place > VK_CERT_TOP:
                break
            out.append((x["id"], x["name"].strip(), x["school"], g["fan"], g["cls"], place, x["ball"], x["ok"], x["n"]))
    return out


def vk_cert_text(name, fan, cls, place, ball, ok, n):
    ch = place <= 3
    medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(place, "🎖")
    return (f"🏆 Tabriklaymiz, {name}!\n\n"
            f"«CHEMPION» viktorinasi ({VK_DAY[8:10]}.{VK_DAY[5:7]}.{VK_DAY[:4]}) natijalariga ko'ra "
            f"{VK_FAN_N.get(fan, fan)} fanidan, {VK_CLS_N.get(cls, cls)} darajasida {place}-o'rinni egalladingiz!\n\n"
            f"{medal} O'rin: {place}\n⭐ Ball: {_num(ball)} / 50\n✅ To'g'ri javoblar: {ok} / {n}\n\n"
            + ("Sizga «Tarix muallim» ilovasining CHEMPION SERTIFIKATI taqdim etiladi! 🎉"
               if ch else "Sizga «Tarix muallim» ilovasining MAQTOV YORLIG'I taqdim etiladi! 👏")
            + "\n\nBilim olishda davom eting! 📚")


def vk_cert_img(place, name, school, line):
    """Shablonga ism va ma'lumotlarni yozib, JPEG baytlarini qaytaradi (Pillow bo'lmasa – shablonning o'zi)."""
    tpl = os.path.join(_BOT_DIR, f"vk_cert_{place}.jpg")
    if not os.path.isfile(tpl):
        return None
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        with open(tpl, "rb") as f:
            return f.read()
    import io
    im = Image.open(tpl).convert("RGB")
    d = ImageDraw.Draw(im)
    ch = place <= 3
    c_ink, c_sub = ("#fbe7b0", "#cfd9f2") if ch else ("#1c5438", "#5a4a2a")

    def font(fn, size, var):
        try:
            f = ImageFont.truetype(os.path.join(_BOT_DIR, fn), size)
            try:
                f.set_variation_by_name(var)
            except Exception:
                pass
            return f
        except OSError:
            return ImageFont.load_default()

    def put(text, y, fn, size, var, col, maxw=900):
        if not text:
            return
        while size > 18:
            f = font(fn, size, var)
            if d.textlength(text, font=f) <= maxw:
                break
            size -= 2
        d.text((540, y), text, font=f, fill=col, anchor="mm")

    put(name, 655, "cert_font.ttf", 62, "Bold Italic", c_ink)
    put(school, 717, "cert_font2.ttf", 28, "Regular", c_sub)
    put(line, 773, "cert_font2.ttf", 30, "Bold", c_ink)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    return buf.getvalue()


def send_photo_bytes(chat_id, img, caption, fname="sertifikat.jpg"):
    bnd = "----tm" + hashlib.md5(str(time.time()).encode()).hexdigest()
    parts = [f'--{bnd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
             for k, v in (("chat_id", str(chat_id)), ("caption", caption))]
    parts.append(f'--{bnd}\r\nContent-Disposition: form-data; name="photo"; filename="{fname}"\r\n'
                 f'Content-Type: image/jpeg\r\n\r\n'.encode() + img + b"\r\n")
    parts.append(f"--{bnd}--\r\n".encode())
    req = urllib.request.Request(f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto", data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={bnd}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        try:
            return json.load(e)
        except ValueError:
            return {"ok": False, "description": f"HTTP {e.code}"}
    except OSError:
        return {"ok": False, "description": "network"}


def send_vk_cert(uid, w):
    _u, name, school, fan, cls, place, ball, ok, n = w
    text = vk_cert_text(name, fan, cls, place, ball, ok, n)
    img = vk_cert_img(place, name, school, f"{VK_FAN_N.get(fan, fan)} · {VK_CLS_N.get(cls, cls)} · {_num(ball)} ball")
    if img:
        r = send_photo_bytes(uid, img, text)
        if r.get("ok"):
            return r
    return send_message(uid, text)


def vk_cert_due(t=None):
    d = tash_day(t)
    return d > VK_DAY or (d == VK_DAY and tash_min(t) >= VK_CERT_MIN)


def run_vk_cert(force=False):
    """G'oliblarga sertifikat yuboradi (yuborilganlarga qayta yubormaydi). force – vaqtni kutmaydi."""
    if not BOT_TOKEN or not _vkcert_busy.acquire(blocking=False):
        return {"skipped": "busy"}
    try:
        with _lock:
            if not force and (not vk_cert_due() or _setting("vk_cert_done") == VK_DAY):
                return {"skipped": "not_due"}
            _setting("vk_cert_done", VK_DAY)
            win = vk_winners()
            done = {r[0] for r in _db.execute("SELECT user_id FROM vk_cert WHERE sent=1")}
            now = int(time.time())
            for w in win:
                _db.execute("""INSERT INTO vk_cert(user_id,fan,cls,place,ball,at) VALUES(?,?,?,?,?,?)
                               ON CONFLICT(user_id) DO UPDATE SET fan=excluded.fan,cls=excluded.cls,
                               place=excluded.place,ball=excluded.ball WHERE vk_cert.sent=0""",
                            (w[0], w[3], w[4], w[5], w[6], now))
            _db.commit()
        sent = failed = 0
        for w in win:
            if w[0] in done:
                continue
            r = send_vk_cert(w[0], w)
            with _lock:
                if r.get("ok"):
                    sent += 1
                    _db.execute("UPDATE vk_cert SET sent=1,at=? WHERE user_id=?", (int(time.time()), w[0]))
                else:
                    failed += 1
                _db.commit()
            time.sleep(0.1)
        return {"sent": sent, "failed": failed, "total": len(win)}
    finally:
        _vkcert_busy.release()


def maybe_vkcert():
    if _vkcert_busy.locked() or not vk_cert_due():
        return
    with _lock:
        if _setting("vk_cert_done") == VK_DAY:
            return
    threading.Thread(target=run_vk_cert, daemon=True).start()


# ===== Kanalga kunlik avtomatik joylash (kanal/SANA/kanal.json – jimi/kanal.py yaratadi) =====
# Har post o'z vaqtida (Toshkent) bir marta yuboriladi; 3 soatdan kechikkanlari tashlab ketiladi.
KANAL_SRC = [x for x in os.environ.get("KANAL_SRC", (
    "https://raw.githubusercontent.com/islomkarimberdiyev1998-oss/Tarix-muallimi_app/main/kanal,"
    "https://raw.githubusercontent.com/islomkarimberdiyev1998-oss/Tarix-muallimi_app/refs/heads/claude/salom-6nhdo4/kanal")).split(",") if x]
KANAL_CHAT = os.environ.get("KANAL_CHAT", CHANNEL)
KANAL_LATE = 3 * 3600
_kanal_busy = threading.Lock()
_kanal_cache = {"day": None, "data": None, "base": None, "t": 0}
_kanal_last = [0]


def _http_get(url, timeout=30):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Cache-Control": "no-cache"}), timeout=timeout) as r:
        return r.read()


def kanal_manifest(day):
    c = _kanal_cache
    if c["day"] == day and (c["data"] or time.time() - c["t"] < 300):
        return c["data"], c["base"]
    c.update(day=day, data=None, base=None, t=time.time())
    for base in KANAL_SRC:
        try:
            d = json.loads(_http_get(f"{base}/{day}/kanal.json?t={int(time.time())}"))
            if d.get("day") == day and isinstance(d.get("posts"), list):
                c.update(data=d, base=base)
                break
        except (OSError, ValueError):
            continue
    return c["data"], c["base"]


def tg_upload(method, fields, field, fname, data, ctype):
    """multipart/form-data bilan fayl yuborish (sendPhoto / sendDocument)."""
    bd = "----tm" + hashlib.md5(os.urandom(8)).hexdigest()
    parts = []
    for k, v in fields.items():
        parts.append(f'--{bd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{bd}\r\nContent-Disposition: form-data; name="{field}"; filename="{fname}"\r\n'
                 f"Content-Type: {ctype}\r\n\r\n".encode() + data + b"\r\n")
    parts.append(f"--{bd}--\r\n".encode())
    req = urllib.request.Request(f"https://api.telegram.org/bot{BOT_TOKEN}/{method}", data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={bd}"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return json.load(e)
        except ValueError:
            return {"ok": False, "description": f"HTTP {e.code}"}
    except OSError as e:
        return {"ok": False, "description": str(e)}


def kanal_tick():
    """Vaqti kelgan postlarni kanalga yuboradi. Natija: yuborilganlar ro'yxati."""
    if not TOKEN_OK or not KANAL_CHAT or not _kanal_busy.acquire(blocking=False):
        return {"busy": True}
    try:
        now = time.time() + 5 * 3600  # Toshkent
        day = time.strftime("%Y-%m-%d", time.gmtime(now))
        sec = now % 86400
        d, base = kanal_manifest(day)
        if not d:
            return {"day": day, "manifest": False}
        done = []
        for i, p in enumerate(d["posts"]):
            try:
                hh, mm = (int(x) for x in str(p.get("at", "")).split(":"))
            except ValueError:
                continue
            due = hh * 3600 + mm * 60
            if not (due <= sec <= due + KANAL_LATE):
                continue
            with _lock:
                cur = _db.execute("INSERT OR IGNORE INTO kanal_log(day,idx,at,ok) VALUES(?,?,?,0)", (day, i, int(time.time())))
                _db.commit()
            if cur.rowcount != 1:
                continue
            text = p.get("type") == "text"  # nusxa olinadigan test – oddiy xabar
            try:
                data = None if text else _http_get(f"{base}/{day}/{p['file']}", 60)
            except OSError:
                data = None
            r = {"ok": False, "description": "fayl yuklanmadi"}
            if text:
                r = tg_call("sendMessage", {"chat_id": KANAL_CHAT, "text": str(p.get("text", ""))[:4096]})
            elif data:
                doc = p.get("type") == "document"
                r = tg_upload("sendDocument" if doc else "sendPhoto", {"chat_id": KANAL_CHAT, "caption": str(p.get("caption", ""))[:1024]},
                              "document" if doc else "photo", p["file"], data, "application/pdf" if doc else "image/jpeg")
            with _lock:
                if r.get("ok"):
                    _db.execute("UPDATE kanal_log SET ok=1 WHERE day=? AND idx=?", (day, i))
                else:  # keyingi urinishda qayta yuboriladi
                    _db.execute("DELETE FROM kanal_log WHERE day=? AND idx=?", (day, i))
                _db.commit()
            done.append({"idx": i, "file": p["file"], "ok": bool(r.get("ok")), "error": r.get("description")})
        return {"day": day, "manifest": True, "posts": len(d["posts"]), "sent": done}
    finally:
        _kanal_busy.release()


def maybe_kanal():
    """Har so'rovda (eng ko'pi minutiga bir marta) fon oqimida kanal_tick."""
    if time.time() - _kanal_last[0] < 60 or _kanal_busy.locked():
        return
    _kanal_last[0] = time.time()
    threading.Thread(target=kanal_tick, daemon=True).start()


def maybe_award():
    """Har so'rovda tez tekshiruv: juma vaqti kelgan bo'lsa – taqdirlashni fon oqimida boshlaydi."""
    wk = week_key(award_boundary())
    with _lock:
        last = _setting("award_week")
    if last == wk or _award_busy.locked():
        return
    threading.Thread(target=run_award, daemon=True).start()


# ===== Telegram Stars to'lovlari =====
PAY_SECS = ("eski", "yangi", "attestatsiya", "olimpiada", "milliy", "metodik", "pedagogika", "qiziq", "diag")
PAY_TITLES = {"eski": "Eski darsliklar", "yangi": "Yangilangan darsliklar", "attestatsiya": "Attestatsiya", "olimpiada": "Tarix olimpiadasi",
              "milliy": "Milliy sertifikat", "metodik": "Metodik qo'llanma", "pedagogika": "Pedagogika",
              "qiziq": "Qiziqarli tarix", "diag": "Diagnostik testlar"}
STAR_MAX = 10000
PUBLIC_URL = os.environ.get("PUBLIC_URL", "").rstrip("/")
HOOK_SECRET = hashlib.sha256(b"tm-hook:" + BOT_TOKEN.encode()).hexdigest()[:48]
_me = {}


def get_prices():
    row = _db.execute("SELECT v FROM settings WHERE k='prices'").fetchone()
    try:
        d = json.loads(row[0]) if row else {}
    except ValueError:
        d = {}
    return {k: int(d.get(k, 0)) for k in PAY_SECS}


def set_prices(d):
    cur = get_prices()
    for k, v in d.items():
        if k in PAY_SECS and isinstance(v, int) and 0 <= v <= STAR_MAX:
            cur[k] = v
    _db.execute("INSERT INTO settings(k,v) VALUES('prices',?) ON CONFLICT(k) DO UPDATE SET v=excluded.v",
                (json.dumps(cur),))
    return cur


def paid_secs(uid):
    return sorted({r[0] for r in _db.execute(
        "SELECT sec FROM purchases WHERE user_id=? AND refunded=0", (uid,))})


def bot_username():
    if "u" not in _me:
        r = tg_call("getMe", {})
        if r.get("ok"):
            _me["u"] = r["result"].get("username")
    return _me.get("u")


def make_invoice(uid, sec):
    price = get_prices().get(sec, 0)
    if price <= 0:
        return None, "free"
    if sec in paid_secs(uid):
        return None, "paid"
    r = tg_call("createInvoiceLink", {
        "title": PAY_TITLES[sec][:32], "currency": "XTR", "payload": f"{sec}:{uid}",
        "description": f"«{PAY_TITLES[sec]}» bo'limini Tarix muallim ilovasida doimiy ochish",
        "prices": [{"label": PAY_TITLES[sec][:32], "amount": price}]})
    return (r["result"], "ok") if r.get("ok") else (None, r.get("description") or "tg")


def _parse_payload(p):
    sec, _, u = str(p or "").partition(":")
    return (sec, int(u)) if sec in PAY_SECS and u.isdigit() else (None, None)


def handle_update(upd):
    """Bot webhook'iga kelgan yangilanish: to'lovni tasdiqlash, qabul qilish, /start, /paysupport."""
    pq = upd.get("pre_checkout_query")
    if isinstance(pq, dict):
        sec, uid = _parse_payload(pq.get("invoice_payload"))
        frm = (pq.get("from") or {}).get("id")
        ok = (sec and uid == frm and pq.get("currency") == "XTR"
              and pq.get("total_amount") == get_prices().get(sec) and sec not in paid_secs(uid))
        p = {"pre_checkout_query_id": pq.get("id"), "ok": bool(ok)}
        if not ok:
            p["error_message"] = "Narx o'zgargan yoki bo'lim allaqachon ochilgan. Ilovani qayta oching."
        tg_call("answerPreCheckoutQuery", p)
        return
    msg = upd.get("message")
    if not isinstance(msg, dict):
        return
    chat = (msg.get("chat") or {}).get("id")
    sp = msg.get("successful_payment")
    if isinstance(sp, dict):
        sec, uid = _parse_payload(sp.get("invoice_payload"))
        cid = sp.get("telegram_payment_charge_id")
        if sec and isinstance(cid, str):
            _db.execute("INSERT OR IGNORE INTO purchases(charge_id,user_id,sec,amount,at) VALUES(?,?,?,?,?)",
                        (cid[:200], uid, sec, int(sp.get("total_amount") or 0), int(time.time())))
            frm = msg.get("from")
            if isinstance(frm, dict) and isinstance(frm.get("id"), int):
                touch_user(frm)
            send_message(chat, f"✅ To'lov qabul qilindi! «{PAY_TITLES[sec]}» bo'limi ochildi. Rahmat!")
        return
    text = msg.get("text") or ""
    if text.startswith("/paysupport"):
        send_message(chat, "To'lov bo'yicha savol yoki pulni qaytarish uchun shu yerga yozing: muammoni "
                           "batafsil yozing, admin javob beradi. To'lov ID sini ham qo'shing.")
    elif text.startswith("/start"):
        u = bot_username()
        p = {"chat_id": chat, "text": "Assalomu alaykum! «Tarix muallim» ilovasini ochish uchun tugmani bosing."}
        if u:
            p["reply_markup"] = {"inline_keyboard": [[{"text": "📚 Ilovani ochish", "url": f"https://t.me/{u}?startapp"}]]}
        tg_call("sendMessage", p)


class Core:
    """So'rovlarni qayta ishlash mantig'i; oddiy HTTP server va WSGI (PythonAnywhere) uchun umumiy."""

    def _auth(self):
        a = self.headers.get("Authorization", "")
        return check_init_data(a[4:]) if a.startswith("tma ") else None

    def _body(self):
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            return None
        if n > 200_000:
            return None
        try:
            return json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return None

    def _route(self, method):
        u = urllib.parse.urlparse(self.path)
        if u.path != "/kanal/tick":
            try:
                maybe_kanal()
            except Exception:  # kanal xatosi asosiy so'rovga ta'sir qilmasin
                pass
        if u.path == "/kanal/tick":  # PythonAnywhere «Tasks» yoki tashqi chaqiruv: vaqti kelgan postlarni yuboradi
            return self._send(200, kanal_tick())
        if u.path == "/health":
            out = {"ok": True, "token_format_ok": TOKEN_OK, "admins": len(ADMIN_IDS)}
            if not TOKEN_OK:
                out["token_hint"] = token_hint()
            else:
                out.update(channel_diag())
            return self._send(200, out)
        if method == "POST" and u.path == "/tg/hook":
            if not hmac.compare_digest(self.headers.get("X-Telegram-Bot-Api-Secret-Token") or "", HOOK_SECRET):
                return self._send(403, {"error": "secret"})
            upd = self._body()
            if isinstance(upd, dict):
                with _lock:
                    try:
                        handle_update(upd)
                    finally:
                        _db.commit()
            return self._send(200, {"ok": True})
        try:
            maybe_award()
            maybe_vkcert()
        except Exception:  # taqdirlash xatosi asosiy so'rovga ta'sir qilmasin
            pass
        user = self._auth()
        if not user:
            return self._send(401, {"error": "auth"})
        uid = user["id"]
        admin = uid in ADMIN_IDS
        body = self._body() if method == "POST" else {}
        if body is None or not isinstance(body, dict):
            return self._send(400, {"error": "body"})
        q = urllib.parse.parse_qs(u.query)
        if method == "GET" and u.path == "/api/sub":  # tarmoq so'rovi – qulfdan tashqarida
            m = True if admin else is_member(uid)
            return self._send(200, {"member": m, "channel": CHANNEL})
        with _lock:
            try:
                return self._handle(method, u.path, uid, user, admin, body, q)
            finally:
                _db.commit()

    def _handle(self, method, path, uid, user, admin, body, q):
        if method == "POST" and path == "/api/sync":
            touch_user(user)
            if is_banned(uid):
                return self._send(200, {"ok": True, "admin": admin, "refs": ref_count(uid), "banned": True})
            for it in (body.get("items") or [])[:3000]:
                if (isinstance(it, list) and len(it) == 3 and isinstance(it[0], str)
                        and TOPIC_RE.match(it[0]) and valid_pts(it[2])):
                    save_points(uid, it[0], it[1], it[2])
            return self._send(200, {"ok": True, "admin": admin, "refs": ref_count(uid), "ex": ex_of(uid)})

        if method == "POST" and path == "/api/exchange":
            touch_user(user)
            n, rid = body.get("pts"), body.get("rid")
            if not (type(n) is int and 0 < n <= 1_000_000 and n % EX_RATE == 0 and isinstance(rid, str) and 4 <= len(rid) <= 40):
                return self._send(400, {"error": "data"})
            if is_banned(uid):
                return self._send(403, {"error": "banned"})
            return self._send(200, exchange(uid, n, rid))

        if method == "POST" and path == "/api/ref":
            try:
                rb = int(str(body.get("ref", ""))[:20])
            except ValueError:
                return self._send(400, {"error": "ref"})
            ok, why = add_ref(uid, rb)
            touch_user(user)
            return self._send(200, {"ok": ok, "reason": why, "refs": ref_count(uid)})

        if method == "GET" and path == "/api/me":
            touch_user(user)
            return self._send(200, {"admin": admin, "refs": ref_count(uid), "ex": ex_of(uid)})

        if method == "POST" and path == "/api/result":
            touch_user(user)
            t, ok, n, pts = body.get("id"), body.get("ok"), body.get("n"), body.get("pts")
            if not (isinstance(t, str) and TOPIC_RE.match(t) and isinstance(ok, int) and isinstance(n, int)
                    and 0 <= ok <= n <= 1000 and valid_pts(pts)):
                return self._send(400, {"error": "data"})
            if is_banned(uid):
                return self._send(200, {"ok": True, "banned": True})
            first = 1 if body.get("first") else 0
            _db.execute(
                "INSERT INTO attempts(user_id,topic,title,ok,n,pts,first,at) VALUES(?,?,?,?,?,?,?,?)",
                (uid, t, _s(body.get("title"), 200), ok, n, round(float(pts), 1), first, int(time.time())),
            )
            if first:
                save_points(uid, t, body.get("title"), pts)
            return self._send(200, {"ok": True})

        if method == "GET" and path == "/api/pay":
            return self._send(200, {"prices": get_prices(), "paid": paid_secs(uid), "admin": admin})

        if method == "POST" and path == "/api/pay/invoice":
            sec = body.get("k")
            if sec not in PAY_SECS:
                return self._send(400, {"error": "k"})
            touch_user(user)
            link, why = make_invoice(uid, sec)
            return self._send(200, {"link": link, "reason": why})

        if method == "GET" and path == "/api/vk/me":
            touch_user(user)
            return self._send(200, vk_me(uid))

        if method == "POST" and path == "/api/vk/apply":
            fn, ln, c = (_s(body.get("first"), 40) or "").strip(), (_s(body.get("last"), 40) or "").strip(), body.get("cls")
            sch = (_s(body.get("school"), 60) or "").strip()
            fan = body.get("fan") or "tarix"
            if not fn or not ln or not sch or c not in VK_CLS or fan not in VK_FAN:
                return self._send(400, {"error": "data"})
            if tash_day() > VK_DAY:
                return self._send(200, {"ok": False, "reason": "closed"})
            if _db.execute("SELECT 1 FROM vk_res WHERE user_id=?", (uid,)).fetchone():
                return self._send(200, {"ok": False, "reason": "done"})
            touch_user(user)
            _db.execute("INSERT OR REPLACE INTO vk_apps(user_id,first,last,cls,at,school,fan) VALUES(?,?,?,?,?,?,?)",
                        (uid, fn, ln, c, int(time.time()), sch, fan))
            return self._send(200, {"ok": True, **vk_me(uid)})

        if method == "POST" and path == "/api/vk/result":
            c, ok, n, secs, ball = body.get("cls"), body.get("ok"), body.get("n"), body.get("secs"), body.get("ball")
            if not (c in VK_CLS and isinstance(ok, int) and isinstance(n, int) and isinstance(secs, int)
                    and isinstance(ball, (int, float)) and 0 <= ball <= 100
                    and 0 <= ok <= n <= 100 and 0 <= secs <= 86400):
                return self._send(400, {"error": "data"})
            fan = body.get("fan") or "tarix"
            a = _db.execute("SELECT cls,COALESCE(fan,'tarix') FROM vk_apps WHERE user_id=?", (uid,)).fetchone()
            if not a or a[0] != c or a[1] != fan:
                return self._send(200, {"ok": False, "reason": "noapp"})
            if tash_day() != VK_DAY or not VK_FROM <= tash_min() <= VK_TO:
                return self._send(200, {"ok": False, "reason": "day"})
            if _db.execute("SELECT 1 FROM vk_res WHERE user_id=?", (uid,)).fetchone():
                return self._send(200, {"ok": False, "reason": "done"})
            _db.execute("INSERT INTO vk_res(user_id,cls,ok,n,secs,at,ball,fan) VALUES(?,?,?,?,?,?,?,?)",
                        (uid, c, ok, n, secs, int(time.time()), round(float(ball), 2), fan))
            return self._send(200, {"ok": True, **vk_me(uid)})

        if method == "POST" and path == "/api/tq/result":  # «Tezkor quiz»: faqat birinchi urinish yoziladi
            qid, nm, ok, n, secs = body.get("qid"), (_s(body.get("name"), 60) or "").strip(), body.get("ok"), body.get("n"), body.get("secs")
            if not (isinstance(qid, str) and TQ_ID.match(qid) and nm and isinstance(ok, int) and isinstance(n, int)
                    and isinstance(secs, int) and 0 <= ok <= n <= 100 and 0 <= secs <= 7200):
                return self._send(400, {"error": "data"})
            if is_banned(uid):
                return self._send(200, {"ok": False, "reason": "banned"})
            touch_user(user)
            cur = _db.execute("INSERT OR IGNORE INTO tq_res(user_id,qid,name,ok,n,secs,at) VALUES(?,?,?,?,?,?,?)",
                              (uid, qid, nm, ok, n, secs, int(time.time())))
            return self._send(200, {"ok": True, "first": cur.rowcount == 1, **tq_top(qid, uid)})

        if method == "POST" and path == "/api/tq/top":
            qid = body.get("qid")
            if not (isinstance(qid, str) and TQ_ID.match(qid)):
                return self._send(400, {"error": "data"})
            return self._send(200, tq_top(qid, uid, page_off(body.get("off"))))

        if method == "GET" and path == "/api/tq/mine":
            return self._send(200, {"done": {q: [o, n, s] for q, o, n, s in _db.execute(
                "SELECT qid,ok,n,secs FROM tq_res WHERE user_id=?", (uid,))}})

        if method == "POST" and path in ("/api/ch/result", "/api/sh/result"):  # «Shaxmat» / «Shashka»: bitta partiya natijasi
            g = CH_GID.match(body.get("gid")) if isinstance(body.get("gid"), str) else None
            lv, r, n, tc = body.get("lv"), body.get("r"), body.get("n"), body.get("tc")
            if not (g and type(lv) is int and lv in CH_BOT and type(r) is int and r in (0, 1, 2)
                    and type(n) is int and n in (3, 5, 7)
                    and int(g[2]) <= n and tc in ("3+2", "5+3", "10+5", "15+10")):
                return self._send(400, {"error": "data"})
            if is_banned(uid):
                return self._send(200, {"ok": False, "reason": "banned"})
            touch_user(user)
            new = ch_result(path[5:7], uid, g[1], int(g[2]), lv, r, tc, n)
            return self._send(200, {"ok": True, "new": new, "me": ch_me(path[5:7], uid)})

        if method == "GET" and path in ("/api/ch/top", "/api/sh/top"):
            return self._send(200, ch_top(path[5:7], uid, page_off((q.get("off") or [0])[0])))

        if method == "GET" and path == "/api/top":
            rows = leaderboard()
            me = next((i for i, r in enumerate(rows) if r["id"] == uid), None)
            off = page_off((q.get("off") or [0])[0])
            top = [{"name": name_of(r), "username": r["username"], "photo": r["photo_url"],
                    "pts": round(r["total"], 1), "topics": r["topics"], "me": r["id"] == uid}
                   for r in rows[off:off + RATE_PAGE] if r["total"] > 0]
            return self._send(200, {
                "top": top, "off": off, "count": sum(1 for r in rows if r["total"] > 0),
                "me": None if me is None else {"rank": me + 1, "pts": round(rows[me]["total"], 1)},
            })

        if not admin:
            return self._send(403, {"error": "admin"})

        if method == "GET" and path == "/api/admin/users":
            _db.row_factory = sqlite3.Row
            att = {r["user_id"]: (r["c"], r["last"]) for r in _db.execute(
                "SELECT user_id, COUNT(*) c, MAX(at) last FROM attempts GROUP BY user_id")}
            _db.row_factory = None
            users = [{"id": r["id"], "name": name_of(r), "username": r["username"], "photo": r["photo_url"],
                      "pts": round(r["total"], 1), "topics": r["topics"],
                      "attempts": att.get(r["id"], (0, None))[0],
                      "last": max(r["last_seen"] or 0, att.get(r["id"], (0, 0))[1] or 0),
                      "banned": bool(r["banned"])}
                     for r in leaderboard(banned=True)]
            return self._send(200, {"users": users})

        if method == "GET" and path == "/api/admin/user":
            try:
                tid = int((q.get("id") or ["0"])[0])
            except ValueError:
                return self._send(400, {"error": "id"})
            _db.row_factory = sqlite3.Row
            u = _db.execute("SELECT * FROM users WHERE id=?", (tid,)).fetchone()
            if not u:
                _db.row_factory = None
                return self._send(404, {"error": "none"})
            pts = [dict(r) for r in _db.execute(
                "SELECT topic,title,pts,updated FROM points WHERE user_id=? ORDER BY updated DESC", (tid,))]
            att = [dict(r) for r in _db.execute(
                "SELECT topic,title,ok,n,pts,first,at FROM attempts WHERE user_id=? ORDER BY at DESC LIMIT 300",
                (tid,))]
            _db.row_factory = None
            return self._send(200, {"ex": ex_of(tid), "user": {"id": u["id"], "name": name_of(u), "username": u["username"],
                                             "photo": u["photo_url"], "first_seen": u["first_seen"],
                                             "last_seen": u["last_seen"], "banned": bool(u["banned"])},
                                    "points": pts, "attempts": att})

        if method == "POST" and path == "/api/admin/ban":
            # Soxta ball: ban=True – barcha reyting ballari o'chiriladi, keyingi sinxronlash va natijalar qabul qilinmaydi,
            # reyting va faxriy yorliqdan chiqariladi. ban=False – blokdan chiqarish (o'chirilgan ballar qaytmaydi).
            try:
                tid = int(body.get("id"))
            except (TypeError, ValueError):
                return self._send(400, {"error": "id"})
            if tid in ADMIN_IDS:
                return self._send(400, {"error": "admin"})
            ban = bool(body.get("ban"))
            if ban:
                n = _db.execute("DELETE FROM points WHERE user_id=?", (tid,)).rowcount
            else:
                n = 0
            _db.execute("UPDATE users SET banned=? WHERE id=?", (1 if ban else 0, tid))
            return self._send(200, {"ok": True, "banned": ban, "deleted": n})

        if method == "POST" and path == "/api/admin/msg":
            tid, text = body.get("id"), body.get("text")
            if not isinstance(tid, int) or not isinstance(text, str) or not text.strip() or len(text) > 3500:
                return self._send(400, {"error": "data"})
            r = send_message(tid, text.strip())
            return self._send(200, {"ok": bool(r.get("ok")), "error": r.get("description")})

        if method == "POST" and path == "/api/admin/prices":
            pr = body.get("prices")
            if not isinstance(pr, dict):
                return self._send(400, {"error": "data"})
            return self._send(200, {"prices": set_prices(pr)})

        if path == "/api/admin/hook":
            if method == "POST":
                base = PUBLIC_URL or ("https://" + (self.headers.get("Host") or "").strip())
                r = tg_call("setWebhook", {"url": base + "/tg/hook", "secret_token": HOOK_SECRET,
                                           "allowed_updates": ["message", "pre_checkout_query"]})
                if not r.get("ok"):
                    return self._send(200, {"ok": False, "error": r.get("description")})
            info = tg_call("getWebhookInfo", {}).get("result") or {}
            return self._send(200, {"ok": True, "url": info.get("url"), "pending": info.get("pending_update_count"),
                                    "error": info.get("last_error_message")})

        if path == "/api/admin/award":
            b = award_boundary()
            wk = week_key(b)
            if method == "POST":
                _lock.release()  # yuborish uzoq davom etadi – qulfni vaqtincha bo'shatamiz
                try:
                    res = run_award(force=bool(body.get("force")))
                finally:
                    _lock.acquire()
                return self._send(200, {"ok": True, "result": res})
            last = [{"user_id": r[0], "place": r[1], "score": r[2], "tests": r[3], "sent": r[4], "name": r[5]}
                    for r in _db.execute(
                        """SELECT a.user_id,a.place,a.score,a.tests,a.sent,
                           TRIM(COALESCE(u.first_name,'')||' '||COALESCE(u.last_name,''))
                           FROM awards a LEFT JOIN users u ON u.id=a.user_id WHERE a.week=? ORDER BY a.place""",
                        (_setting("award_week") or "",))]
            nxt = award_boundary(time.time() + 7 * 86400)
            return self._send(200, {"week": _setting("award_week"), "last": last, "next": week_key(nxt),
                                    "preview": [{"user_id": u, "name": n, "tests": c, "score": s}
                                                for u, n, c, s in award_candidates(nxt)],
                                    "top": AWARD_TOP, "min": AWARD_MIN, "img": os.path.isfile(AWARD_IMG)})

        if method == "GET" and path == "/api/admin/vk":
            cert = {r[0]: r[1] for r in _db.execute("SELECT user_id,sent FROM vk_cert")}
            return self._send(200, {"day": VK_DAY, "today": tash_day(), "groups": vk_rank(), "cert": cert,
                                    "cert_due": vk_cert_due(), "cert_done": _setting("vk_cert_done") == VK_DAY})

        if method == "POST" and path == "/api/admin/vk/cert":
            t = body.get("test")
            if t:  # namuna: adminning o'ziga
                try:
                    p = min(max(int(t), 1), VK_CERT_TOP)
                except (TypeError, ValueError):
                    p = 1
                w = (uid, "Aziza Karimova", "Toshkent shahar 110-maktab", "tarix", "69", p, 47.3, 37, 40)
                _lock.release()
                try:
                    r = send_vk_cert(uid, w)
                finally:
                    _lock.acquire()
                return self._send(200, {"ok": bool(r.get("ok")), "error": r.get("description")})
            if not _vkcert_busy.locked():
                threading.Thread(target=run_vk_cert, kwargs={"force": True}, daemon=True).start()
            return self._send(200, {"ok": True, "started": True})

        if method == "GET" and path == "/api/admin/purchases":
            _db.row_factory = sqlite3.Row
            rows = [dict(r) for r in _db.execute(
                """SELECT p.charge_id,p.user_id,p.sec,p.amount,p.at,p.refunded,u.first_name,u.last_name,u.username
                   FROM purchases p LEFT JOIN users u ON u.id=p.user_id ORDER BY p.at DESC LIMIT 300""")]
            _db.row_factory = None
            for r in rows:
                r["name"] = " ".join(x for x in (r.pop("first_name"), r.pop("last_name")) if x) or "Ishtirokchi"
            return self._send(200, {"purchases": rows})

        if method == "POST" and path == "/api/admin/refund":
            cid = body.get("charge_id")
            row = _db.execute("SELECT user_id,refunded FROM purchases WHERE charge_id=?", (cid,)).fetchone()
            if not row or row[1]:
                return self._send(400, {"error": "none"})
            r = tg_call("refundStarPayment", {"user_id": row[0], "telegram_payment_charge_id": cid})
            if r.get("ok"):
                _db.execute("UPDATE purchases SET refunded=1 WHERE charge_id=?", (cid,))
            return self._send(200, {"ok": bool(r.get("ok")), "error": r.get("description")})

        return self._send(404, {"error": "path"})


class H(Core, BaseHTTPRequestHandler):
    server_version = "TarixMuallim/1"

    def log_message(self, fmt, *a):  # tokenni yoki initData ni logga yozmaslik
        pass

    def _send(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Access-Control-Allow-Origin", ALLOW_ORIGIN)
        self.send_header("Vary", "Origin")
        self.end_headers()
        self.wfile.write(b)

    def do_OPTIONS(self):
        self.send_response(204)
        for k, v in CORS_PREFLIGHT:
            self.send_header(k, v)
        self.end_headers()

    def do_GET(self):
        self._route("GET")

    def do_POST(self):
        self._route("POST")


CORS_PREFLIGHT = [
    ("Access-Control-Allow-Origin", ALLOW_ORIGIN),
    ("Access-Control-Allow-Methods", "GET, POST, OPTIONS"),
    ("Access-Control-Allow-Headers", "Authorization, Content-Type"),
    ("Access-Control-Max-Age", "86400"),
]


class _WsgiReq(Core):
    def __init__(self, environ):
        qs = environ.get("QUERY_STRING", "")
        self.path = environ.get("PATH_INFO", "/") + ("?" + qs if qs else "")
        self.headers = {
            "Authorization": environ.get("HTTP_AUTHORIZATION", ""),
            "Content-Length": environ.get("CONTENT_LENGTH", "") or "0",
            "Host": environ.get("HTTP_HOST", ""),
            "X-Telegram-Bot-Api-Secret-Token": environ.get("HTTP_X_TELEGRAM_BOT_API_SECRET_TOKEN", ""),
        }
        self.rfile = environ["wsgi.input"]
        self.result = (500, {"error": "server"})

    def _send(self, code, obj):
        self.result = (code, obj)


_STATUS = {200: "200 OK", 204: "204 No Content", 400: "400 Bad Request", 401: "401 Unauthorized",
           403: "403 Forbidden", 404: "404 Not Found", 500: "500 Internal Server Error"}


def application(environ, start_response):
    """WSGI kirish nuqtasi (PythonAnywhere: WSGI fayliga `from server import application`)."""
    method = environ.get("REQUEST_METHOD", "GET")
    if method == "OPTIONS":
        start_response(_STATUS[204], CORS_PREFLIGHT)
        return [b""]
    if method not in ("GET", "POST"):
        start_response("405 Method Not Allowed", [("Access-Control-Allow-Origin", ALLOW_ORIGIN)])
        return [b""]
    r = _WsgiReq(environ)
    r._route(method)
    code, obj = r.result
    b = json.dumps(obj, ensure_ascii=False).encode()
    start_response(_STATUS.get(code, str(code)), [
        ("Content-Type", "application/json; charset=utf-8"), ("Content-Length", str(len(b))),
        ("Access-Control-Allow-Origin", ALLOW_ORIGIN), ("Vary", "Origin")])
    return [b]


def main():
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN muhit o'zgaruvchisini kiriting")
    if not ADMIN_IDS:
        print("Diqqat: ADMIN_IDS kiritilmagan — admin bo'limi hech kimga ochilmaydi.")
    print(f"Natijalar serveri: port {PORT}, baza {DB_PATH}")
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["award"]:  # PythonAnywhere «Tasks»: har kuni `python3 server.py award`
        print(run_award(force="--force" in sys.argv))
    elif sys.argv[1:2] == ["vkcert"]:  # `python3 server.py vkcert [--force]` – CHEMPION sertifikatlari
        print(run_vk_cert(force="--force" in sys.argv))
    else:
        main()
