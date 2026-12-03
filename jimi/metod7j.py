"""Tarix fani metodik qo'llanmasi: 7-sinf Jahon tarixi (3 bob, oddiy testlar).

Foydalanish (repo ildizidan): python3 jimi/metod7j.py
questions.json -> sections.metodik.grades['7'].books.jahon.topics ni qayta yozadi.
Savol formati: {q, a:[to'g'ri, ...], c:0, e}.
"""
import json, os

B1, B2, B3 = [], [], []


def q(L, s, ok, w1, w2, w3, e):
    a = [ok, w1, w2, w3]
    assert len(set(a)) == 4, s
    L.append({'q': s, 'a': a, 'c': 0, 'e': e})


# I bob. Ilk o‘rta asrlarda Yevropa
q(B1, "Yevropada xalqlarning buyuk ko‘chishi qaysi asrlarda bo‘lib o‘tgan?", "IV–VI asrlarda", "I–III asrlarda", "VII–IX asrlarda", "X–XII asrlarda", "IV–VI asrlar – buyuk ko‘chishlar davri.")
q(B1, "Yevropada xalqlarning buyuk ko‘chishini qaysi qabilalar boshlab bergan?", "hunlar", "franklar", "normanlar", "anglosakslar", "Hunlar IV asrdan Sharqdan ko‘chib kelgan.")
q(B1, "Yevropada qaysi asrdan iqlim soviy boshlagan?", "II asrdan", "V asrdan", "VIII asrdan", "X asrdan", "II asrdan iqlim soviy boshlagan.")
q(B1, "O‘rta asrlar Angliyasidagi qirollik moliya boshqarmasi qanday atalgan?", "«Shaxmat taxtasi palatasi»", "«Lordlar palatasi»", "«Umumlar palatasi»", "«Yulduzli palata»", "«Shaxmat taxtasi palatasi».")
q(B1, "Nima uchun Angliya moliya boshqarmasi «Shaxmat taxtasi palatasi» deb atalgan?", "pul tushumlari shaxmat taxtasini eslatuvchi kataklik matoda hisoblangani uchun", "amaldorlar shaxmat o‘ynagani uchun", "bino shaxmat taxtasi shaklida qurilgani uchun", "qirol shaxmat ixlosmandi bo‘lgani uchun", "Kataklar yordamida xazinaga tushgan pullar hisoblangan.")
q(B1, "Franklarda kimlargina uzun soch bilan yurishi mumkin bo‘lgan?", "faqat qirol oilasiga mansub kishilar", "faqat jangchilar", "faqat ruhoniylar", "barcha erkaklar", "Faqat qirol oilasi a’zolari.")
q(B1, "Buyuk Karl 772–774-yillarda qaysi qirollikni bo‘ysundirgan?", "Langobardlar qirolligini", "Vestgotlar qirolligini", "Anglosakslar qirolligini", "Vizantiyani", "Italiyaga ikki marta yurish qilib, Langobardlar qirolligini bo‘ysundirgan.")
q(B1, "773-yilda taxtdan ag‘darilgan langobardlar qiroli kim?", "Dezideriy", "Teodorix", "Xlodvig", "Alarix", "Dezideriyning sochi olinib, Korvey monastiriga jo‘natilgan.")
q(B1, "Taxtdan ag‘darilgan qirol Dezideriy qayerga jo‘natilgan?", "Korvey monastiriga", "Rimga", "Konstantinopolga", "Londonga", "Korvey monastiriga.")
q(B1, "Xalq og‘zaki ijodida qirol Artur (Artorus) obraziga aylangan brittlar yo‘lboshchisi kim?", "Amvrosiy Avrelian", "Harold", "Vilgelm", "Lanselot", "Amvrosiy Avrelian.")
q(B1, "Qirol Artur haqidagi afsonalarda uning yurti qanday nomlanadi?", "Kamelot", "Uesseks", "Kent", "Mersiya", "Kamelot.")
q(B1, "Qirol Artur afsonalaridagi sehrgarning nomi nima?", "Merlin", "Lanselot", "Ginevra", "Amvrosiy", "Sehrgar Merlin.")
q(B1, "Anglosaks qabilalari Britaniyada ilk feodal qirolliklarni qachon tuzgan?", "V–VI asrlarda", "III–IV asrlarda", "VIII–IX asrlarda", "XI asrda", "V–VI asrlarda.")
q(B1, "Sakslar Britaniyaning janubida qaysi qirolliklarga asos solgan?", "Uesseks, Sasseks, Esseks", "Kent, Mersiya, Nortumbriya", "Sharqiy Angliya, Kent, Uesseks", "Mersiya, Esseks, Kent", "Uesseks, Sasseks va Esseks.")
q(B1, "Yutlar Britaniyaning janubi-sharqida qaysi qirollikni tuzgan?", "Kent", "Uesseks", "Mersiya", "Nortumbriya", "Kent qirolligi.")
q(B1, "Angllar asos solgan qirolliklar qaysi javobda to‘g‘ri berilgan?", "Sharqiy Angliya, Nortumbriya, Mersiya", "Uesseks, Sasseks, Esseks", "Kent, Esseks, Mersiya", "Uesseks, Kent, Nortumbriya", "Angllar mamlakatning sharqida joylashgan.")
q(B1, "Normand gersogi Vilgelm 1066-yilda qayerdagi jangda Harold qo‘shinini yengdi?", "Gastings yaqinida", "Londonda", "Kentda", "Normandiyada", "Gastings jangi, 1066-yil.")
q(B1, "Gastings jangidan so‘ng Angliya qiroli bo‘lgan Vilgelm qanday laqab oldi?", "«Istilochi»", "«Sheryurak»", "«Buyuk»", "«Barbarossa»", "Vilgelm Istilochi.")
q(B1, "Vilgelm Istilochiga qayerda toj kiydirilgan?", "Londondagi Vestminster abbatligi ibodatxonasida", "Rimdagi Avliyo Pyotr soborida", "Parijdagi Notr-Dam soborida", "Kenterberi soborida", "Vestminster abbatligi.")
q(B1, "«Bonn do‘stlik shartnomasi» qachon imzolangan?", "921-yil 7-noyabrda", "843-yilda", "800-yilda", "1066-yilda", "921-yil 7-noyabr, Reyn daryosi yaqinida.")
q(B1, "«Bonn do‘stlik shartnomasi»ni qaysi qirollar imzolagan?", "Fransiya qiroli Karl III va Germaniya qiroli Genrix I", "Buyuk Karl va Dezideriy", "Vilgelm va Harold", "Fridrix I va Richard I", "Karl III va Genrix I.")
q(B1, "Bonn shartnomasiga ko‘ra sobiq Franklar imperiyasining qismlari qanday nomlangan?", "Sharqiy Frank qirolligi va G‘arbiy Frank qirolligi", "Shimoliy va Janubiy Frank qirolligi", "Germaniya va Italiya imperiyasi", "Lotaringiya va Burgundiya", "Sharqiy va G‘arbiy Frank qirolligi.")
q(B1, "Ikkinchi jahon urushida Germaniyaning SSSRga qarshi urush rejasi kimning sharafiga «Barbarossa» deb nomlangan?", "Fridrix I", "Buyuk Karl", "Genrix I", "Oton I", "Muqaddas Rim imperiyasi imperatori Fridrix I Barbarossa.")
q(B1, "«Barbarossa» so‘zi italyan tilida qanday ma’noni anglatadi?", "«qizil soqol»", "«temir qo‘l»", "«sher yurak»", "«buyuk hukmdor»", "Barba – soqol, rossa – qizil.")
q(B1, "Fridrix I Barbarossa qaysi salib yurishi paytida vafot etgan?", "uchinchi salib yurishida", "birinchi salib yurishida", "ikkinchi salib yurishida", "to‘rtinchi salib yurishida", "Selif daryosidan o‘tayotganda yiqilib vafot etgan.")

# II bob. Arab xalifaligi, Sharq va Amerika xalqlari
q(B2, "Hijriy yil hisobi qaysi voqea bilan bog‘liq?", "Muhammad (s.a.v.)ning Makkadan Madinaga hijrati", "Makkaning fath etilishi", "Qur’onning nozil bo‘la boshlashi", "Quddusning olinishi", "Hijrat – ko‘chish.")
q(B2, "Makkadan Madinaga hijrat milodiy hisobda qaysi sanaga to‘g‘ri keladi?", "622-yil 23-sentyabr", "610-yil 23-sentyabr", "632-yil 8-iyun", "637-yil aprel", "622-yil 23-sentyabr.")
q(B2, "Hijriy taqvim qaysi xalifa davrida joriy etilgan?", "Umar (r.a.)", "Abu Bakr (r.a.)", "Usmon (r.a.)", "Ali (r.a.)", "Ikkinchi xalifa Umar davrida, 637-yil aprelda.")
q(B2, "Hijriy sanani hijratdan boshlashni kim taklif etgan?", "Ali ibn Abu Tolib (r.a.)", "Abu Bakr (r.a.)", "Usmon (r.a.)", "Zayd ibn Sobit", "Ali ibn Abu Tolib.")
q(B2, "Hijriy taqvim qanday taqvimga asoslangan?", "oy (qamariy) taqvimiga", "quyosh taqvimiga", "yulduz taqvimiga", "Rim taqvimiga", "Sahobalar oy hisobini ma’qul topgan.")
q(B2, "Hijriy yilni milodiy yilga aylantirish formulasida qaysi son ayiriladi?", "622", "632", "570", "637", "HY = (MY − 622) × 33 ÷ 32.")
q(B2, "Qur’on Muhammad (s.a.v.)ga qaysi g‘orda nozil bo‘la boshlagan?", "Hiro g‘orida", "Savr g‘orida", "Uhud g‘orida", "Arafot g‘orida", "Hiro g‘ori, Makka atrofida.")
q(B2, "Qur’onda jami nechta sura bor?", "114 ta", "99 ta", "124 ta", "77 ta", "114 ta sura.")
q(B2, "Abu Bakr davrida Qur’onni jamlash kimga topshirilgan?", "Zayd ibn Sobitga", "Ali ibn Abu Tolibga", "Usmonga", "Muoviyaga", "Zayd ibn Sobit.")
q(B2, "Abu Bakr davrida jamlangan Qur’on sahifalari Umardan keyin kimda saqlangan?", "Hafsa binti Umarda", "Oisha binti Abu Bakrda", "Fotimada", "Zayd ibn Sobitda", "Hafsa binti Umar.")
q(B2, "Xalifa Usmon Qur’ondan nechta nusxa ko‘chirishga buyruq bergan?", "olti", "to‘rt", "o‘n", "ikki", "Olti nusxa.")
q(B2, "«Usmon mus’hafi» islom dunyosida yana qanday nom bilan tanilgan?", "«Toshkent Qur’oni»", "«Samarqand Qur’oni»", "«Madina Qur’oni»", "«Qohira Qur’oni»", "«Toshkent Qur’oni».")
q(B2, "Oltin O‘rda hukmdorlaridan birinchilardan bo‘lib islomni qabul qilgan xon kim?", "Berkaxon", "Botuxon", "To‘xtamish", "O‘zbekxon", "Berkaxon (1257–1266).")
q(B2, "Hamid Ziyoyev ma’lumotiga ko‘ra, Qur’on nusxasini Berkaxonga kim sovg‘a qilib yuborgan?", "Misr podshohi Baybars", "Xalifa Usmon", "Amir Temur", "To‘xtamish", "Baybars.")
q(B2, "Amir Temur «Usmon mus’hafi»ni qayerdan qo‘lga kiritib, Samarqandga olib kelgan?", "Oltin O‘rdadan", "Misrdan", "Turkiyadan", "Madinadan", "To‘xtamishni yengib, Oltin O‘rda poytaxtidan.")
q(B2, "«Usmon mus’hafi» qachon YUNESKOning «Dunyo xotirasi» ro‘yxatiga kiritilgan?", "1997-yilda", "1991-yilda", "2007-yilda", "2017-yilda", "1997-yilda.")
q(B2, "«Usmon mus’hafi» hozir qayerda saqlanmoqda?", "Toshkentdagi «Mo‘yi Muborak» madrasasi muzeyida", "Samarqanddagi Registonda", "Buxorodagi Ark qal’asida", "Madinadagi masjidda", "«Hazrati Imom» majmuasidagi «Mo‘yi Muborak» madrasasi.")
q(B2, "«Xalifa» so‘zi arabchadan tarjima qilinganda qanday ma’noni anglatadi?", "«o‘rinbosar», «noib»", "«hukmdor», «shoh»", "«sarkarda»", "«olim»", "Xalifa – o‘rinbosar, noib.")
q(B2, "Abu Bakrning xalifaligi qaysi yo‘l bilan yuzaga kelgan?", "ulamolar, boshliqlar va lashkarboshilarning bay’ati natijasida", "oldingi xalifaning vasiyati bilan", "maslahat kengashi orqali", "meros orqali", "Bay’at natijasida.")
q(B2, "Umar (r.a.)ning xalifaligi qaysi yo‘l bilan yuzaga kelgan?", "Abu Bakrning vasiyati bilan", "maslahat kengashi orqali", "bay’at natijasida", "kuch bilan", "Abu Bakr vasiyat qilgan.")
q(B2, "Umaviylar xalifalikni qaysi yillarda boshqargan?", "661–750-yillarda", "750–1258-yillarda", "632–661-yillarda", "622–632-yillarda", "661–750 – umaviylar; 750–1258 – abbosiylar.")
q(B2, "Ali o‘ldirilgandan keyin olti oydan so‘ng xalifalikni Muoviyaga kim topshirgan?", "Hasan", "Husayn", "Umar", "Usmon", "Alining o‘g‘li Hasan.")
q(B2, "Xalifa Umar Quddus darvozasiga yaqinlashganda uni kimlar kutib olgan?", "shahar hokimi Xudaydod va yepiskop Safroniy", "Vizantiya imperatori", "Misr podshohi", "Rim papasi", "Xudaydod va Safroniy.")
q(B2, "Chingizxon qurultoyda qachon xon etib tayinlangan?", "1206-yil bahorda", "1219-yilda", "1227-yilda", "1162-yilda", "1206-yil bahor.")
q(B2, "Chingizxon tuzgan davlat dastlab qanday atalgan?", "«Yakka mo‘g‘ul ulusi»", "«Oltin O‘rda»", "«Chig‘atoy ulusi»", "«Elxoniylar davlati»", "«Yakka mo‘g‘ul ulusi».")
q(B2, "Chingizxonga tobe bo‘lganlar nechta «ming oila» birligiga bo‘lingan?", "95 ta", "50 ta", "100 ta", "40 ta", "95 ta «ming oila».")
q(B2, "Mo‘g‘ullarda necha yoshdan necha yoshgacha bo‘lgan erkaklar harbiy xizmatga yaroqli deb topilgan?", "15 yoshdan 70 yoshgacha", "18 yoshdan 50 yoshgacha", "20 yoshdan 60 yoshgacha", "12 yoshdan 40 yoshgacha", "15–70 yosh.")
q(B2, "Xan imperiyasida qog‘oz tayyorlash jarayonini imperatorga hisobot qilib tasvirlagan olim kim?", "Say Lun", "Xan Fey-zi", "Bodhidharma", "Konfutsiy", "Say Lun.")
q(B2, "Kompasning tuzilishini mil. avv. III asrda tasvirlagan xitoylik faylasuf kim?", "Xan Fey-zi", "Say Lun", "Konfutsiy", "Laozi", "Xan Fey-zi; kompas o‘qi doimo janubga ishora qilgan.")
q(B2, "Hozirgi xitoy tilida taxminan nechta iyeroglif qo‘llanadi?", "8–10 ming", "60 ming", "1–2 ming", "30 ming", "Umumiy soni 60 mingdan ortiq, qo‘llanadigani 8–10 ming.")
q(B2, "Xitoy kulolchiligining gullab-yashnashi qaysi sulola davrida boshlangan?", "Tan sulolasi (618–907)", "Xan sulolasi", "Min sulolasi", "Sun sulolasi", "Tan sulolasi.")
q(B2, "VI asrda Shaolin monastiriga kelib, ushu jang san’atiga asos solgan budda rohibi kim?", "Bodhidharma", "Say Lun", "Xan Fey-zi", "Konfutsiy", "Hindistonlik rohib Bodhidharma.")
q(B2, "Koreya xalqi o‘z davlatini qanday ataydi?", "«Hanguk»", "«Nippon»", "«Chosan»", "«Kogure»", "«Hanguk» – «Birinchi davlat».")
q(B2, "Yapon yozuvidagi iyeroglif yozuvi qanday nomlanadi?", "kandji", "xiragana", "katakana", "kipu", "Kandji.")
q(B2, "Mayya xalqlari qaysi yarimorolda yashagan?", "Yukatan yarimorolida", "Arabiston yarimorolida", "Pireney yarimorolida", "Bolqon yarimorolida", "Yukatan (hozirgi Meksika).")
q(B2, "Sanoq sistemasiga birinchi bo‘lib 0 ni kiritgan Amerika xalqi qaysi?", "mayyalar", "atsteklar", "inklar", "olmeklar", "Mayyalar.")
q(B2, "Atsteklarda pul vazifasini nimalar bajargan?", "mis bo‘laklari va kakao donlari", "oltin tangalar", "kumush tangalar", "chig‘anoqlar", "Mis bo‘laklari va kakao donlari.")
q(B2, "Inklarning tugunli arqonlardan iborat xati qanday nomlangan?", "kipu", "kandji", "tortilyas", "balche", "Kipu.")
q(B2, "Inklar terisi va juni uchun qaysi uy hayvonini boqishgan?", "lamani", "otni", "qo‘yni", "tuyani", "Lamalar.")

# III bob. Cherkov, salib yurishlari, shaharlar va madaniyat
q(B3, "Cherkov va uning ta’limotiga qarshi chiqib, o‘zlarini «sof xristianlar» deb atagan kishilar kimlar?", "yeretiklar", "salibchilar", "ritsarlar", "rohiblar", "Yeretiklar.")
q(B3, "Gunohlarni kechish uchun pulga sotilgan yoki xizmat evaziga berilgan papa yorlig‘i nima deb atalgan?", "indulgensiya", "inkvizitsiya", "autodafe", "yarmarka", "Indulgensiya.")
q(B3, "Rim papasi yeretiklarga qarshi kurashish uchun tuzgan cherkov sudi qanday nomlangan?", "inkvizitsiya", "indulgensiya", "parlament", "senat", "Inkvizitsiya (lotincha «qidiruv»).")
q(B3, "Yeretiklarni gulxanda yondirish jazosi qanday atalgan?", "autodafe", "indulgensiya", "inkvizitsiya", "vassallik", "Autodafe (portugalcha «e’tiqod»).")
q(B3, "Italiyada Rim papalari davlati – Papa viloyati qachon tashkil topgan?", "756-yilda", "800-yilda", "476-yilda", "1054-yilda", "Frank qiroli ko‘magida 756-yilda.")
q(B3, "Rim papasi Urban II 1095-yilda qaysi shaharda salib yurishiga chaqirib nutq so‘zlagan?", "Fransiyaning Klermon shahrida", "Rimda", "Parijda", "Venetsiyada", "Klermon cherkov yig‘inida.")
q(B3, "Yurish qatnashchilari nima uchun «salibchilar» deb atalgan?", "kiyimlariga matodan qirqilgan xoch – salib shaklini tikkani uchun", "Salib shahridan chiqqani uchun", "salib degan qirolga xizmat qilgani uchun", "dengiz orqali yurgani uchun", "Xoch – salib.")
q(B3, "Birinchi salib yurishi qaysi yillarda bo‘lgan?", "1096–1099-yillarda", "1147–1149-yillarda", "1189–1192-yillarda", "1202–1204-yillarda", "1096–1099.")
q(B3, "Birinchi salib yurishi natijasida qanday davlat tuzilgan?", "Quddus qirolligi", "Lotin imperiyasi", "Papa viloyati", "Tunis qirolligi", "Quddus ishg‘ol etilib, Quddus qirolligi tuzildi.")
q(B3, "Uchinchi salib yurishida qatnashgan Angliya qiroli kim?", "Richard I Sheryurak", "Vilgelm Istilochi", "Genrix I", "Eduard III", "Richard I Sheryurak.")
q(B3, "Uchinchi salib yurishi qaysi yillarda bo‘lgan?", "1189–1192-yillarda", "1096–1099-yillarda", "1217–1221-yillarda", "1248–1254-yillarda", "1189–1192.")
q(B3, "To‘rtinchi salib yurishining tashkilotchisi kim?", "Innokentiy III", "Urban II", "Lyudovik IX", "Fridrix II", "Papa Innokentiy III.")
q(B3, "Qaysi salib yurishi natijasida katolik va pravoslav cherkovlarining bo‘linishi yakunlangan?", "to‘rtinchi", "birinchi", "uchinchi", "sakkizinchi", "To‘rtinchi salib yurishi (1202–1204).")
q(B3, "Beshinchi salib yurishi qaysi shahar yonidagi mag‘lubiyat bilan yakun topgan?", "Damyetta", "Damashq", "Tunis", "Askalon", "Damyetta.")
q(B3, "Oltinchi salib yurishida muzokara orqali xristianlarga muqaddas joylarga 10 yil kirish huquqini olgan hukmdor kim?", "Fridrix II", "Fridrix I", "Richard I", "Lyudovik IX", "Fridrix II.")
q(B3, "Salibchilarning Shimoliy Afrikadagi qaysi shaharni qamal qilishi sakkizinchi salib yurishi bilan bog‘liq?", "Tunis", "Qohira", "Damyetta", "Askalon", "Lyudovik IX boshchiligida Tunis qamal qilingan.")
q(B3, "Fransiyaning qator shaharlarida senyorlarga qarshi kurashlar qaysi asrlarda bo‘lgan?", "XII–XIII asrlarda", "IX–X asrlarda", "XV–XVI asrlarda", "VII–VIII asrlarda", "XII–XIII asrlar.")
q(B3, "«Shahar havosini olgan odam ozod kishi bo‘ladi» iborasi nimani anglatgan?", "shaharda yashagan odam erkin bo‘lgan", "shahar havosi toza bo‘lgan", "shaharliklar soliq to‘lamagan", "shaharga kirish taqiqlangan", "Shaharda yashagan kishi erkinlik olgan.")
q(B3, "«Abadiy xalfalar» iborasi nimani anglatgan?", "xalfalarning ustalikka ko‘tarila olmasligini", "xalfalarning umrbod ozodligini", "ustalarning qo‘shimcha dam olish kunini", "shaharning tor ko‘chalarini", "Xalfalar ustalikka ko‘tarila olmagan.")
q(B3, "Piza minorasining balandligi qancha?", "56,7 metr", "70 metr", "294 metr", "15 metr", "56,7 metr; 8 qavatli.")
q(B3, "Piza minorasining yuqorisiga nechta pillapoyali zinapoya orqali chiqiladi?", "294 ta", "56 ta", "365 ta", "100 ta", "294 ta pillapoya.")
q(B3, "Algebraga asos solgan, hind raqamlari asosida arab raqamlarini soddalashtirgan olim kim?", "Muhammad al-Xorazmiy", "Ahmad al-Farg‘oniy", "Abu Rayhon Beruniy", "Abu Ali ibn Sino", "Al-Xorazmiy (783–850).")
q(B3, "Yevropada Avitsenna deb atalgan, «Al-qonun fit-tib» asarini yaratgan olim kim?", "Abu Ali ibn Sino", "Abu Rayhon Beruniy", "Muhammad al-Xorazmiy", "Ahmad al-Farg‘oniy", "Ibn Sino (980–1037).")
q(B3, "Bir gradus meridian yoyining uzunligini hisoblab, Yer meridian aylanasi uzunligini aniqlagan olim kim?", "Abu Rayhon Beruniy", "Ahmad al-Farg‘oniy", "Abu Ali ibn Sino", "Muhammad al-Xorazmiy", "Beruniy (973–1048).")
q(B3, "Xalifa al-Ma’mun davrida Bag‘dodning ash-Shammosiya mahallasida rasadxona qachon qurilgan?", "828-yilda", "831-yilda", "750-yilda", "1258-yilda", "828-yil; ikkinchisi Qasiyun tog‘ida 831-yilda.")
q(B3, "Ash-Shammosiya rasadxonasining asoschisi va rahbari kim bo‘lgan?", "Yahyo ibn Abu Mansur", "Xolid ibn Abdumalik al-Marvarrudiy", "Ahmad al-Farg‘oniy", "al-Abbos al-Javhariy", "Marvlik Yahyo ibn Abu Mansur.")
q(B3, "Yahyo ibn Abu Mansur vafotidan keyin ash-Shammosiya rasadxonasini kim boshqargan?", "Muhammad al-Xorazmiy", "Ahmad al-Farg‘oniy", "Abu Rayhon Beruniy", "Xolid al-Marvarrudiy", "«Bayt ul-hikma» mudiri al-Xorazmiy.")
q(B3, "Shimoliy Hindiston poytaxtida qurilgan 70 metrli minora qanday nomlangan?", "«Qutb Minor»", "«Toj Mahal»", "«Minori Kalon»", "«Chor Minor»", "«Qutb Minor».")
q(B3, "1266-yildagi pul islohoti natijasida Fransiyada qanday tanga paydo bo‘lgan?", "grosh", "frank", "florin", "penni", "Grosh – 12 dinorga teng.")
q(B3, "Angliyada 1 shilling necha penniga teng bo‘lgan?", "12", "10", "20", "100", "12 penni = 1 shilling.")

T = [('m7j1', 'I bob. Ilk o‘rta asrlarda Yevropa', B1),
     ('m7j2', 'II bob. Arab xalifaligi, Sharq va Amerika xalqlari', B2),
     ('m7j3', 'III bob. Cherkov, salib yurishlari, shaharlar va madaniyat', B3)]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
d['sections']['metodik']['grades']['7']['books']['jahon']['topics'] = [{'id': i, 'title': t, 'questions': L} for i, t, L in T]
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', [len(L) for _, _, L in T], sum(len(L) for _, _, L in T))
