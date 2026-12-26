"""Qiziqarli tarix → «Tarixiy Jumanji» o'yini uchun savollar.

Foydalanish (repo ildizidan): python3 jimi/jumanji.py
questions.json -> sections.qz_jumanji ni qayta yozadi. Savol: {q, a:[to'g'ri, ...], c:0}.
O'yinda variantlar aralashtiriladi, bir o'yinda savol takrorlanmaydi.
"""
import json, os

Q = []


def q(s, ok, *w):
    a = [ok, *w]
    assert len(a) == 4 and len(set(a)) == 4, s
    Q.append({'q': s, 'a': a, 'c': 0})


# Qadimgi dunyo
q("Qadimgi Baqtriya davlatining poytaxti qaysi shahar bo‘lgan?", "Baqtra (Balx)", "Samarqand", "Buxoro", "Termiz")
q("Zardushtiylikning muqaddas kitobi qanday nomlanadi?", "«Avesto»", "«Vedalar»", "«Tavrot»", "«Qutadg‘u bilig»")
q("Massagetlar malikasi kim bo‘lgan?", "To‘maris", "Shiroq", "Kleopatra", "Nefertiti")
q("Forslarni suvsiz cho‘lga boshlab borgan sak cho‘poni kim?", "Shiroq", "Spitamen", "To‘maris", "Kir II")
q("Aleksandr Makedonskiyga qarshi kurashgan so‘g‘d sarkardasi kim?", "Spitamen", "Shiroq", "Doro I", "Muqanna")
q("Giza piramidalari asosan kimlarning maqbarasi sifatida qurilgan?", "fir’avnlarning", "xalifalarning", "imperatorlarning", "qirollarning")
q("Qadimgi Olimpiya o‘yinlari qaysi mamlakatda o‘tkazilgan?", "Gretsiyada", "Misrda", "Rimda", "Eronda")
q("Behistun yozuvlarini qaysi fors shohi o‘ydirgan?", "Doro I", "Kir II", "Kambiz II", "Kserks")
q("Mil. avv. 44-yilda o‘ldirilgan Rim hukmdori kim?", "Yuliy Sezar", "Oktavian Avgust", "Neron", "Mark Antoniy")
q("Kushon podsholigining eng mashhur hukmdori kim?", "Kanishka", "Bumin", "Doro I", "Takash")
q("Qadimgi Rim imperiyasining poytaxti qaysi shahar bo‘lgan?", "Rim", "Afina", "Qartagen", "Iskandariya")
q("Qog‘oz dastlab qaysi mamlakatda tayyorlana boshlagan?", "Xitoyda", "Misrda", "Hindistonda", "Yunonistonda")
# O'rta asrlar: Sharq
q("Hijriy yil hisobi qaysi voqea bilan bog‘liq?", "Makkadan Madinaga hijrat", "Makkaning fath etilishi", "Bag‘dodning qurilishi", "Quddusning olinishi")
q("Qur’onda jami nechta sura bor?", "114 ta", "99 ta", "124 ta", "77 ta")
q("«Usmon mus’hafi» hozir qaysi shaharda saqlanmoqda?", "Toshkentda", "Samarqandda", "Buxoroda", "Madinada")
q("Movarounnahrda arab istilosiga rahbarlik qilgan sarkarda kim?", "Qutayba ibn Muslim", "Abu Muslim", "Muqanna", "Nasr ibn Sayyor")
q("«Oq kiyimlilar» qo‘zg‘oloni rahbari kim bo‘lgan?", "Muqanna", "Rofe ibn Lays", "Mahmud Torobiy", "Abu Muslim")
q("Somoniylar davlatining poytaxti qaysi shahar bo‘lgan?", "Buxoro", "Samarqand", "Marv", "G‘azna")
q("Algebra fanining asoschisi kim?", "Muhammad al-Xorazmiy", "Abu Ali ibn Sino", "Beruniy", "Ahmad al-Farg‘oniy")
q("Al-Xorazmiy qaysi hududda tug‘ilgan?", "Xorazmda", "Farg‘onada", "Samarqandda", "Toshkentda")
q("Abu Ali ibn Sino qayerda tug‘ilgan?", "Afshona qishlog‘ida (Buxoro yaqinida)", "Xorazmda", "Farg‘onada", "Toshkentda")
q("«Tib qonunlari» asarining muallifi kim?", "Abu Ali ibn Sino", "Beruniy", "Al-Xorazmiy", "Imom Buxoriy")
q("«Hindiston» asarining muallifi kim?", "Abu Rayhon Beruniy", "Abu Ali ibn Sino", "Mahmud Koshg‘ariy", "Bobur")
q("«Devonu lug‘otit turk» asarining muallifi kim?", "Mahmud Koshg‘ariy", "Yusuf Xos Hojib", "Ahmad Yassaviy", "Alisher Navoiy")
q("«Qutadg‘u bilig» asarining muallifi kim?", "Yusuf Xos Hojib", "Mahmud Koshg‘ariy", "Ahmad Yugnakiy", "Rabg‘uziy")
q("Mo‘g‘ullarning Movarounnahrga bosqini qaysi yilda boshlangan?", "1219-yilda", "1258-yilda", "1380-yilda", "1453-yilda")
q("Mo‘g‘ullarga qarshi so‘nggi nafasigacha kurashgan Xorazmshoh kim?", "Jaloliddin Manguberdi", "Takash", "Alovuddin Muhammad", "O‘zlog‘shoh")
q("Xo‘jand hokimi sifatida mo‘g‘ullarga qarshi kurashgan qahramon kim?", "Temur Malik", "Mahmud Torobiy", "Jaloliddin", "Spitamen")
q("Chingizxon qachon xon etib tayinlangan?", "1206-yilda", "1219-yilda", "1227-yilda", "1162-yilda")
q("1238-yilda Buxoroda qo‘zg‘olon ko‘targan g‘alvirchi hunarmand kim?", "Mahmud Torobiy", "Temur Malik", "Muqanna", "Abu Muslim")
# Temuriylar va keyingi davr
q("Amir Temur qaysi yili tug‘ilgan?", "1336-yilda", "1370-yilda", "1405-yilda", "1220-yilda")
q("Amir Temur qaysi shahar yaqinida tug‘ilgan?", "Shahrisabz (Kesh)", "Samarqand", "Buxoro", "Termiz")
q("Amir Temur davlatining poytaxti qaysi shahar bo‘lgan?", "Samarqand", "Shahrisabz", "Hirot", "Buxoro")
q("1402-yilgi Anqara jangida Amir Temur kimni asirga oldi?", "Boyazid I ni", "To‘xtamishni", "Mahmud G‘aznaviyni", "Chingizxonni")
q("Ulug‘bek qaysi sulolaga mansub bo‘lgan?", "Temuriylar", "Somoniylar", "Shayboniylar", "Xorazmshohlar")
q("Ulug‘bek rasadxonasi qaysi asrda qurilgan?", "XV asrda", "XIII asrda", "XVII asrda", "XIX asrda")
q("Ulug‘bek rasadxonasi qaysi shaharda qurilgan?", "Samarqandda", "Buxoroda", "Hirotda", "Toshkentda")
q("«Xamsa» asarining muallifi kim?", "Alisher Navoiy", "Lutfiy", "Bobur", "Jomiy")
q("«Boburnoma» asarining muallifi kim?", "Zahiriddin Muhammad Bobur", "Alisher Navoiy", "Abulg‘ozi Bahodirxon", "Sharafiddin Ali Yazdiy")
q("Bobur qaysi shaharda tug‘ilgan?", "Andijonda", "Samarqandda", "Qo‘qonda", "Hirotda")
q("Bobur 1526-yilda qaysi jangda g‘alaba qozondi?", "Panipat jangida", "Anqara jangida", "Gastings jangida", "Talas jangida")
q("«Shajarayi turk» asarining muallifi kim?", "Abulg‘ozi Bahodirxon", "Bobur", "Navoiy", "Ogahiy")
q("Qo‘qon xonligiga kim asos solgan?", "Shohruxbiy", "Olimxon", "Umarxon", "Xudoyorxon")
q("1865-yilda Toshkentni bosib olgan rus generali kim?", "M. Chernyayev", "K. Kaufman", "M. Skobelev", "D. Romanovskiy")
q("«Padarkush» pyesasining muallifi kim?", "Mahmudxo‘ja Behbudiy", "Abdulla Avloniy", "Fitrat", "Cho‘lpon")
q("Turkiston Muxtoriyati qaysi shaharda e’lon qilingan?", "Qo‘qonda", "Toshkentda", "Samarqandda", "Buxoroda")
# Jahon tarixi
q("Buyuk Karl qaysi yilda imperator deb e’lon qilingan?", "800-yilda", "843-yilda", "962-yilda", "1066-yilda")
q("1066-yilgi Gastings jangida g‘alaba qozongan Vilgelm qanday laqab olgan?", "«Istilochi»", "«Sheryurak»", "«Barbarossa»", "«Buyuk»")
q("Birinchi salib yurishi qaysi yillarda bo‘lgan?", "1096–1099-yillarda", "1147–1149-yillarda", "1189–1192-yillarda", "1202–1204-yillarda")
q("Kolumb ekspeditsiyasi qaysi yili yo‘lga chiqqan?", "1492-yilda", "1453-yilda", "1498-yilda", "1519-yilda")
q("«95 tezis» muallifi kim?", "Martin Lyuter", "Jan Kalvin", "Ignatiy Loyola", "Erazm Rotterdamskiy")
q("Fransiyada Bastiliya qal’asi qaysi yili egallangan?", "1789-yilda", "1799-yilda", "1776-yilda", "1815-yilda")
q("AQSH Mustaqillik deklaratsiyasi qaysi yili qabul qilingan?", "1776-yilda", "1789-yilda", "1812-yilda", "1861-yilda")
q("Birinchi jahon urushi qaysi yili boshlangan?", "1914-yilda", "1918-yilda", "1939-yilda", "1905-yilda")
q("Ikkinchi jahon urushi qaysi yili boshlangan?", "1939-yilda", "1914-yilda", "1941-yilda", "1945-yilda")
q("Birlashgan Millatlar Tashkiloti qaysi yili tuzilgan?", "1945-yilda", "1919-yilda", "1939-yilda", "1991-yilda")
q("Berlin devori qaysi yili qulatilgan?", "1989-yilda", "1961-yilda", "1991-yilda", "1945-yilda")
# Mustaqil O'zbekiston
q("O‘zbekiston mustaqilligi qaysi sanada nishonlanadi?", "1-sentabrda", "1-yanvarda", "9-mayda", "8-dekabrda")
q("O‘zbekiston qaysi yili BMTga qabul qilingan?", "1992-yilda", "1991-yilda", "1993-yilda", "1995-yilda")
q("O‘zbekiston Respublikasi Davlat madhiyasi so‘zlari muallifi kim?", "Abdulla Oripov", "Erkin Vohidov", "Muhammad Yusuf", "G‘afur G‘ulom")

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
d['sections']['qz_jumanji'] = {'topics': [{'id': 'jm1', 'title': 'Tarixiy Jumanji', 'questions': Q}]}
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', len(Q))
