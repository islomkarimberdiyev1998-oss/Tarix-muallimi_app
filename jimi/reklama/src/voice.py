"""orbita2.mp4 ga o‘zbekcha ovoz (edge-tts, tts.py) qo‘shadi: python3 voice.py <papka> → <papka>/orbita2-ovoz.mp4

Har sahnaning matni o‘z vaqtiga sig‘masa, ovoz biroz tezlashtiriladi; ovoz paytida musiqa pasayadi.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.abspath(sys.argv[1])
VOICE = sys.argv[2] if len(sys.argv) > 2 else 'uz-UZ-SardorNeural'  # ayol: uz-UZ-MadinaNeural
# (sahna boshi, sahna oxiri, matn) – vaqtlar orbita2.py dagi S0…END bilan bir xil
LINES = [
    (0, 4.5, 'Tarix muallimi qanday xususiyatlarga ega?'),
    (4.5, 10.5, 'Birinchi: besh – o‘n birinchi sinf eski darsliklari bo‘yicha mukammal testlar. Bu super!'),
    (10.5, 17, 'Juda muhim! Yangi darsliklardan mavzulashgan, milliy sertifikat ko‘rinishidagi zo‘r testlar.'),
    (17, 25.5, 'Milliy sertifikat, attestatsiya va fan olimpiadasi savollari. Hamda metodika bo‘limi.'),
    (25.5, 36.5, 'Qiziqarli tarix: shaxmat, shashka, tarixiy jumanji, mantiq, krossvord, anagramma va yana ko‘plab o‘yinlar!'),
    (36.5, 45, 'Reytinglarda birinchi o‘rin uchun bellashing. Viktorinalar, diagnostik testlar va tezkor quiz.'),
    (45, 52.5, 'Xullas, aslo yutqazmaysiz! Kuchli raqobat, bilim, tayyorgarlik va fikrlash sizni kutmoqda.'),
    (52.5, 61, 'Kanalimiz: tarix muallimi. Botimiz: Tarix ustoz bot. Sizlarni kutamiz! Barchasi beepuul! Boshlang!'),
]


LOUD = 'jarangdor' in sys.argv  # ko‘tarinki, jarangdor uslub: tezroq, balandroq ohang, tiniqlik va zichlik
HARD = 'shiddatli' in sys.argv  # yanada baland va shiddatli
LOUD = LOUD or HARD
PITCH, BASE = ('+18Hz', 20) if HARD else ('+10Hz', 12) if LOUD else ('+0Hz', 6)
EQ = ',highpass=f=90,equalizer=f=220:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=5,treble=g=3,acompressor=threshold=0.1:ratio=3:attack=5:release=120' if LOUD else ''


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def say(i, text, rate):
    t, mp3 = f'{D}/v{i}.txt', f'{D}/v{i}.mp3'
    open(t, 'w', encoding='utf-8').write(text)
    subprocess.run([sys.executable, os.path.join(HERE, 'tts.py'), t, mp3, VOICE, f'+{rate}%', f'{D}/v{i}.srt', PITCH], check=True)
    # boshi va oxiridagi jimlikni kesish
    wav = f'{D}/v{i}.wav'
    cut = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-af', f'{cut},{cut}', wav], check=True)
    return wav


files = []
for i, (a, b, text) in enumerate(LINES):
    room = b - a - 0.45
    rate = BASE
    f = say(i, text, rate)
    if dur(f) > room:
        rate = int((dur(f) * (1 + rate / 100) / room - 1) * 100) + 3
        f = say(i, text, rate)
    print(i, f'{dur(f):.2f}/{room:.2f} s, +{rate}%')
    assert dur(f) <= room + 0.15 and rate <= 40, (i, 'matnni qisqartiring')
    files.append(f)

inp, flt = [], []
for i, ((a, _, _), f) in enumerate(zip(LINES, files)):
    inp += ['-i', f]
    flt.append(f'[{i + 1}:a]aresample=44100,adelay={int((a + 0.25) * 1000)}:all=1[a{i}]')
flt.append(''.join(f'[a{i}]' for i in range(len(files))) + f'amix=inputs={len(files)}:normalize=0{EQ},loudnorm=I={-13 if LOUD else -15}:TP=-1.5,aresample=44100,apad,asplit[v][key]')
flt.append(f'[0:a]volume={0.8 if HARD else 0.55}[m];[m][key]sidechaincompress=threshold=0.03:ratio=8:attack=30:release=350[d]')
FINAL = ',acompressor=threshold=0.08:ratio=4:attack=4:release=90:makeup=2,loudnorm=I=-10:TP=-1:LRA=6,aresample=44100' if HARD else ''
flt.append(f'[d][v]amix=inputs=2:duration=first:normalize=0{FINAL},alimiter=limit=0.82:level=disabled[out]')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{D}/orbita2.mp4', *inp, '-filter_complex', ';'.join(flt),
                '-map', '0:v', '-map', '[out]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart',
                '-shortest', f'{D}/orbita2-ovoz-{VOICE.split('-')[2][:-6].lower()}{'-shiddatli' if HARD else '-jarangdor' if LOUD else ''}.mp4'], check=True)
print(f'{D}/orbita2-ovoz-{VOICE.split('-')[2][:-6].lower()}{'-shiddatli' if HARD else '-jarangdor' if LOUD else ''}.mp4')
