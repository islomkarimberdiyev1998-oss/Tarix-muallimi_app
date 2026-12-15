"""Mita qo'llanma kartalari: (id, sarlavha, [(ma’lumot, javob[, stiker]), ...][, {font, txt}]).
stiker – qator boshidagi emoji (yo‘q bo‘lsa ✅); font='cinzel' – rasmda javob shrifti;
txt='bold' – matnda javob Unicode qalin harflarda."""
QOL = [
    ('oqmachit', 'OQMACHIT!', [
        ('1817-yilda Oqmachit qal’asini qurdirgan Qo‘qon xoni', 'Umarxon'),
        ('Oqmachit qal’asi hokimi', 'To‘raqul (Abdu Vali)'),
        ('Oqmachit qal’asi qo‘mondoni va 1852-yilgi mudofaa rahbari', 'Yoqubbek'),
        ('1852-yilda Oqmachitga hujum qilib, muvaffaqiyatsizlikka uchragan rus qo‘mondoni', 'Blaramberg'),
        ('1853-yilda Oqmachit qal’asini egallagan rus qo‘mondoni', 'Perovskiy'),
        ('Oqmachit qal’asi egallangach, qanday nomlangan?', 'Perovskiy forti'),
        ('Hozirgi Oqmachit qaysi shahar?', 'Qizilo‘rda (Qozog‘iston)'),
    ]),
    ('turk_xoqonligi', 'TURK XOQONLIGI!', [
        ('552-yilda jujanlarni yengib, Turk xoqonligiga asos solgan hukmdor', 'Bumin xoqon'),
        ('Xoqonlikning g‘arbiy qismini boshqargan Buminning ukasi', 'Istami yabg‘u'),
        ('Eftaliylarga qarshi Turk xoqonligi bilan ittifoq tuzgan Sosoniylar shohi', 'Xusrav I Anushervon'),
        ('563–567-yillarda turklar va sosoniylar tomonidan tor-mor etilgan davlat', 'Eftaliylar davlati'),
        ('568-yilda sug‘dlik Maniax boshchiligida elchilar yuborilgan davlat', 'Vizantiya'),
        ('603-yilda xoqonlik qanday qismlarga bo‘lindi?', 'G‘arbiy va Sharqiy turk xoqonliklari'),
        ('618–630-yillarda G‘arbiy turk xoqonligini boshqargan qudratli hukmdor', 'Tun yabg‘u xoqon'),
        ('G‘arbiy turk xoqonligining poytaxti', 'Suyob (Yettisuv)'),
        ('Turk xoqonligi davrida qo‘llangan yozuv', 'Runik yozuv (O‘rxun-Enasoy)'),
    ]),
    ('yunon_xudolari', 'QADIMGI YUNON XUDOLARI!', [
        ('Olimpdagi xudolar boshlig‘i, momaqaldiroq va chaqmoq xudosi', 'Zevs', '⚡'),
        ('Zevsning rafiqasi, oila va nikoh homiysi', 'Gera', '👑'),
        ('Dengizlar va zilzilalar xudosi', 'Poseydon', '🔱'),
        ('Yer osti – o‘liklar saltanati xudosi', 'Aid', '💀'),
        ('Donolik va adolatli urush ilohasi, Afina shahri homiysi', 'Afina', '🦉'),
        ('Quyosh nuri, san’at va muzalar homiysi', 'Apollon', '☀️'),
        ('Ov va yovvoyi tabiat ilohasi, Apollonning egizagi', 'Artemida', '🏹'),
        ('Shafqatsiz urush xudosi', 'Ares', '⚔️'),
        ('Muhabbat va go‘zallik ilohasi', 'Afrodita', '🌹'),
        ('Xudolar xabarchisi, savdogarlar va sayohatchilar homiysi', 'Germes', '💰'),
        ('Olov va temirchilik xudosi', 'Gefest', '🔨'),
        ('Dehqonchilik va hosildorlik ilohasi', 'Demetra', '🌾'),
        ('Uzumchilik va vinochilik xudosi', 'Dionis', '🍇'),
        ('Xonadon o‘chog‘i ilohasi', 'Gestiya', '🔥'),
    ], {'font': 'cinzel', 'txt': 'bold'}),
]
