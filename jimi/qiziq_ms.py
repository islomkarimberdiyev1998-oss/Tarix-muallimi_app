"""«Qiziqarli tarix»: Tarixiy shaxs, Tarixiy davlat, Obidalar va Xarita sahifalari
uchun Milliy sertifikat qolipidagi 30 tadan savol.

Foydalanish (repo ildizidan): python3 jimi/qiziq_ms.py
questions.json dagi sections.qz_tshaxs / qz_davlat / qz_obida ga yangi to'plam (birinchi bo'lib)
qo'shadi, eski to'plamlarni yashiradi (hide:1 – ballari saqlanadi) va sections.qz_xarita ni yozadi.
Ma'lumotlar ilovadagi darslik savollaridan olingan.
"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from qlib import Topic

R = random.Random(4004)


class Box:
    def __init__(self):
        self.Q = []

    def one(self, head, desc, ok, w, e):
        """«... aniqlang.» + ta'rif; to'g'ri javob birinchi."""
        assert len({ok, *w}) == 4, desc
        self.Q.append({'q': head + '\n' + desc, 'a': [ok, *w], 'c': 0, 'e': e})

    def match(self, head, left, right, extra, e):
        """left[i] ↔ right[i]; right harflar bilan aralash ko'rsatiladi."""
        n = len(left); L = 'abcdef'
        rs = right + extra
        order = R.sample(range(len(rs)), len(rs))
        shown = [rs[i] for i in order]
        ans = [L[order.index(i)] for i in range(n)]
        f = lambda s: '; '.join(f'{i+1}-{c}' for i, c in enumerate(s))
        opts = [f(ans)]; seen = {tuple(ans)}
        while len(opts) < 4:
            s = R.sample(L[:len(rs)], n)
            if tuple(s) not in seen:
                seen.add(tuple(s)); opts.append(f(s))
        q = (head + '\n' + '\n'.join(f'{i+1}. {x}' for i, x in enumerate(left)) + '\n\n'
             + '\n'.join(f'{L[i]}) {x};' for i, x in enumerate(shown)))
        self.Q.append({'q': q[:-1] + '.', 'a': opts, 'c': 0, 'e': e, 't': 40})

    def odd(self, pairs_ok, bad, e):
        self.one('Quyidagilardan nomuvofiqlik saqlangan javobni aniqlang.', '', bad, pairs_ok, e)
        self.Q[-1]['q'] = 'Quyidagilardan nomuvofiqlik saqlangan javobni aniqlang.'

    def tf(self, items, e):
        """items: [(matn, bool)] – I, II, III."""
        ROM = ['I', 'II', 'III']
        f = lambda b: '; '.join(f'{ROM[i]} – {"to‘g‘ri" if x else "noto‘g‘ri"}' for i, x in enumerate(b))
        cor = tuple(v for _, v in items)
        import itertools
        others = [b for b in itertools.product([True, False], repeat=3) if b != cor]
        opts = [f(cor)] + [f(b) for b in R.sample(others, 3)]
        q = ('Quyidagi ma’lumotlarga mos yakuniy xulosalar (to‘g‘ri/noto‘g‘ri) keltirilgan javobni aniqlang.\n'
             + '\n'.join(f'{ROM[i]}. {t}' for i, (t, _) in enumerate(items)))
        self.Q.append({'q': q, 'a': opts, 'c': 0, 'e': e, 't': 40})


# ===================== TARIXIY SHAXS =====================
S = Box(); H = 'Tarixiy shaxsni aniqlang.'
S.one(H, "U 1428-yilda Sibir g‘arbidagi Tura shahrini egallab poytaxt qilgan, 1446-yilda poytaxtini Sig‘noqqa ko‘chirgan.",
      "Abulxayrxon", ["Muhammad Shayboniyxon", "Kuchumxon", "Elbarsxon"], "Abulxayrxon.")
S.one(H, "U jangda to‘lg‘ama usulini qo‘llagan, poytaxti Samarqand bo‘lgan; 1510-yilda Marv yaqinida shoh Ismoil Safaviy bilan jangda halok bo‘lgan.",
      "Muhammad Shayboniyxon", ["Abulxayrxon", "Ubaydullaxon", "Abdullaxon II"], "Muhammad Shayboniyxon.")
S.one(H, "U 1483-yil 14-fevralda Andijonda tug‘ilgan, 1504-yilda Kobulda hokimiyat o‘rnatgan, 1526-yilda Panipat jangida g‘alaba qozongan.",
      "Zahiriddin Muhammad Bobur", ["Akbarshoh", "Husayn Boyqaro", "Shohjahon"], "Bobur.")
S.one(H, "U 1533-yilda poytaxtni Samarqanddan Buxoroga ko‘chirgan shayboniy hukmdor; Mir Arab madrasasi go‘rxonasida uning yog‘och sag‘anasi bor.",
      "Ubaydullaxon", ["Abdullaxon II", "Muhammad Shayboniyxon", "Abdulazizxon"], "Shayboniy Ubaydullaxon.")
S.one(H, "U 1556-yilda amalda, 1583-yilda esa rasman xon deb e’lon qilingan; 1563-yilda Kuchumxonga Sibir xonligi taxtini egallashda yordam bergan.",
      "Abdullaxon II", ["Ubaydullaxon", "Boqi Muhammad", "Imomqulixon"], "Abdullaxon II.")
S.one(H, "U 1578-yilda Nurota hokimi oilasida tug‘ilgan, 1626-yildan Samarqandni amalda mustaqil boshqargan; Registonda Sherdor va Tillakori madrasalarini qurdirgan.",
      "Yalangto‘sh Bahodir", ["Imomqulixon", "Nadr Muhammadxon", "Abdulazizxon"], "Yalangto‘sh Bahodir.")
S.one(H, "U «Nishoniy» taxallusi bilan ijod qilgan, «Ihyo at-tibbi Subhoniy» asarini yozgan; 1682-yilda Ark devorlari tagida «Dor ush-shifo» kasalxonasini qurdirgan.",
      "Subhonqulixon", ["Abdulazizxon", "Ubaydullaxon", "Abulfayzxon"], "Ashtarxoniy Subhonqulixon.")
S.one(H, "U 1747-yilda Nodirshoh o‘ldirilgach Buxoro taxtiga yo‘l ochgan; mang‘itlar chingiziy bo‘lmagani uchun o‘zini xon emas, amir deb e’lon qilgan.",
      "Muhammad Rahimbiy", ["Amir Shohmurod", "Amir Haydar", "Doniyolbiy"], "Muhammad Rahimbiy.")
S.one(H, "U 1837-yilda harbiy islohot o‘tkazgan, 1842-yilda Qo‘qonni zabt etib, u yerga Ibrohim parvonachini boshqaruvchi qilib tayinlagan.",
      "Amir Nasrulla", ["Amir Haydar", "Amir Muzaffar", "Amir Shohmurod"], "Buxoro amiri Nasrulla.")
S.one(H, "U Berka Sultonning o‘g‘li bo‘lib, Xorazm shayxlari tomonidan taxtga taklif qilingan; janubda Atrok daryosigacha bo‘lgan yerlarni bo‘ysundirgan.",
      "Elbarsxon", ["Abulg‘ozi Bahodirxon", "Sherg‘ozixon", "Arab Muhammadxon"], "Xiva xonligining birinchi xoni Elbarsxon.")
S.one(H, "U yoshligida Buxoro xoni Imomqulixon saroyida panoh topgan, «Shajarayi turk» asarini yozgan; 1655-yilda Buxoro atroflarini talagan Xiva xoni.",
      "Abulg‘ozi Bahodirxon", ["Sherg‘ozixon", "Elbarsxon", "Muhammad Aminxon"], "Abulg‘ozi Bahodirxon.")
S.one(H, "U Pyotr I yuborgan Bekovich-Cherkasskiy qo‘shinini mayda bo‘laklarga ajratib tor-mor etgan; 1719–1726-yillarda Xivada 55 hujrali madrasa qurdirgan.",
      "Sherg‘ozixon", ["Abulg‘ozi Bahodirxon", "Muhammad Aminxon", "Eltuzarxon"], "Sherg‘ozixon.")
S.one(H, "U 1852-yilda Xivada Kaltaminor qurilishini boshlagan, 1855-yilda Saraxs yaqinida halok bo‘lgan Xiva xoni.",
      "Muhammad Aminxon", ["Eltuzarxon", "Sherg‘ozixon", "Muhammad Rahimxon II"], "Muhammad Aminxon.")
S.one(H, "U ming urug‘ining boshlig‘i bo‘lib, 1709-yilda Farg‘onada mustaqil hokimiyat o‘rnatgan.",
      "Shohruxbiy", ["Erdonaxon", "Olimxon", "Umarxon"], "Qo‘qon xonligi asoschisi Shohruxbiy.")
S.one(H, "U minglar orasida birinchi bo‘lib xon unvonini olgan, 1758-yilda Xo‘jand va O‘ratepani egallagan; Xitoyga qarshi ittifoqqa Ahmadshoh Durroniyni da’vat etgan.",
      "Erdonaxon", ["Shohruxbiy", "Olimxon", "Muhammad Alixon"], "Erdonaxon.")
S.one(H, "U «Amiriy» taxallusi bilan she’rlar yozgan, atrofida 70 dan ortiq shoir to‘plangan; davrida bosh vazir lavozimi mingboshiga o‘zgartirilgan.",
      "Umarxon", ["Olimxon", "Muhammad Alixon", "Xudoyorxon"], "Qo‘qon xoni Umarxon.")
S.one(H, "U «Komila» va «Maknuna» taxalluslari bilan ham ijod qilgan, 1807-yilda Umarxonga turmushga chiqqan; Madrasayi Chalpak va Mohlaroyim madrasasini qurdirgan.",
      "Nodira", ["Uvaysiy", "Zebunniso", "Dilshodi Barno"], "Nodira (Mohlaroyim).")
S.one(H, "Uning asl ismi Muhammad Sharif bo‘lib, hammomda go‘lax (o‘t yoquvchi) bo‘lib ishlagani uchun shunday taxallus olgan; «Zarbulmasal» asari muallifi.",
      "Gulxaniy", ["Maxmur", "Uvaysiy", "Muqimiy"], "Gulxaniy.")
S.one(H, "Uning asl ismi Berdimurod Qarg‘aboy o‘g‘li, Orolbo‘yida tug‘ilgan, 25 yoshida iste’dodli shoir sifatida tanilgan; «O‘g‘limga» she’ri muallifi.",
      "Berdaq", ["Ajiniyoz", "Kunxo‘ja Ibrohim", "Jiyen jirov"], "Qoraqalpoq shoiri Berdaq.")
S.one(H, "U «Zevar» taxallusi bilan ijod qilgan, Mo‘ynoqdagi maktabda, so‘ng Xivadagi Sherg‘ozixon madrasasida o‘qigan; «Bo‘zatov» dostoni muallifi.",
      "Ajiniyoz", ["Berdaq", "Kunxo‘ja Ibrohim", "Jiyen jirov"], "Ajiniyoz.")
S.one(H, "U davrida Mali imperiyasi qudrat cho‘qqisiga chiqqan, yigirma to‘rtta o‘lka va viloyatni bo‘ysundirgan; 1324-yilda hajga borib 300 pud oltin hadya qilgan.",
      "Mansa Muso", ["Sundiata Keyta", "Sunni Ali", "Buyuk Askiya"], "Mansa Muso.")
S.one(H, "U 1519-yilda 600 nafar askari bilan atsteklar poytaxtiga yetib kelgan, 1521-yilda atsteklar davlatini tugatgan ispan konkistadori.",
      "Ernan Kortes", ["Fransisko Pisarro", "Xristofor Kolumb", "Vasko da Gama"], "Ernan Kortes.")
S.one(H, "U 1445-yilda bosma mashina va harf quyish dastgohini ixtiro qilgan.",
      "Iogann Gutenberg", ["Filippo Brunelleski", "Yan van Eyk", "Jon Viklif"], "Iogann Gutenberg.")
S.one(H, "U Uyg‘onish davri arxitekturasining asoschisi hisoblanadi; Florensiyadagi Santa Mariya sobori gumbazini yaratgan.",
      "Filippo Brunelleski", ["Iogann Gutenberg", "Yan van Eyk", "Marko Polo"], "Filippo Brunelleski.")
S.one(H, "U Xubilay saroyida yuqori lavozimda xizmat qilgan, sayohati 25 yil davom etgan; 1298-yilda genuyaliklarga asir tushgan venetsiyalik.",
      "Marko Polo", ["Xristofor Kolumb", "Vasko da Gama", "Ernan Kortes"], "Marko Polo.")
S.one(H, "U Injilni ingliz tiliga tarjima qilgan, Angliyaning papaga soliq to‘lashiga qarshi chiqqan Oksford professori.",
      "Jon Viklif", ["Jon Boll", "Uot Tayler", "Iogann Gutenberg"], "Jon Viklif.")
S.one(H, "U 1461–1483-yillarda hukmronlik qilgan, asosiy raqibi Burgundiya gersogi Karl Jasur bo‘lgan; unga qarshi zodagonlar «Jamiyat baxt-saodati» ittifoqini tuzgan.",
      "Lyudovik XI", ["Lyudovik XIV", "Filipp IV", "Karl VII"], "Fransiya qiroli Lyudovik XI.")
S.match("Quyida berilgan shaxslar va ular haqidagi ma’lumotlar to‘g‘ri moslashtirilgan javobni toping.",
        ["Mahmud G‘aznaviy", "Ismoil Safaviy", "Shohjahon"],
        ["Hindistonning shimoliga 17 marta yurish qilgan", "Ardabil hokimi, Eronni yagona davlatga birlashtirgan", "Toj Mahalni Mumtoz Mahalga bag‘ishlab qurdirgan"],
        ["jizyani bekor qilgan islohotchi", "Ayn-Jalutda mo‘g‘ullarni yenggan"],
        "Mahmud G‘aznaviy – 17 yurish; Ismoil Safaviy – Ardabil; Shohjahon – Toj Mahal.")
S.match("Shoirlar va ularning asl ismlari to‘g‘ri moslashtirilgan javobni toping.",
        ["Maxmur", "Gulxaniy", "Uvaysiy", "Nodira"], ["Mahmud", "Muhammad Sharif", "Jahon", "Mohlaroyim"], ["Fazliy"],
        "Maxmur – Mahmud; Gulxaniy – Muhammad Sharif; Uvaysiy – Jahon; Nodira – Mohlaroyim.")
S.tf([("Yalangto‘sh Bahodir Samarqandda Sherdor va Tillakori madrasalarini qurdirgan.", True),
      ("Amir Nasrulla 1842-yilda Qo‘qonni zabt etgan.", True),
      ("Kaltaminor qurilishini Sherg‘ozixon boshlagan.", False)],
     "Kaltaminorni Muhammad Aminxon qurdira boshlagan (1852).")

# ===================== TARIXIY DAVLAT =====================
D = Box(); H = 'Tarixiy davlatni aniqlang.'
D.one(H, "Ushbu davlat VIII asrda G‘arbiy Sudanda vujudga kelgan, poytaxti Kumbi Sale bo‘lgan, hukmdori «oltinlarning egasi» deb ta’riflangan.",
      "Gana", ["Mali", "Songay", "Monomotapa"], "Gana.")
D.one(H, "Ushbu davlatning poytaxti Niara bo‘lgan; Sundiata Keyta uni yuksaltira boshlagan, Mansa Muso davrida qudrat cho‘qqisiga chiqqan.",
      "Mali", ["Gana", "Songay", "Monomotapa"], "Mali.")
D.one(H, "Ushbu davlat XV asrda Malini bosib olgan, Sunni Ali va Muhammad I davrida har tomonlama rivojlangan, XVI asr oxirida Marokash tomonidan bosib olingan.",
      "Songay", ["Gana", "Mali", "Aksum"], "Songay.")
D.one(H, "Ushbu davlatning poytaxti Buyuk Zimbabve bo‘lgan, hukmdori oliy ruhoniy ham hisoblangan; XVII asr oxirida shona qabilalari bosib olgan.",
      "Monomotapa", ["Mali", "Benin", "Songay"], "Monomotapa.")
D.one(H, "Ushbu davlat 1250-yilda Ayyubiylar sulolasini ag‘darib Misrda tuzilgan, 1260-yilda Ayn-Jalutda mo‘g‘ullarni to‘xtatgan; 10 ming kishilik tansoqchilar qismi «xaros» deb atalgan.",
      "Mamluklar davlati", ["Fotimiylar xalifaligi", "Usmonli saltanati", "Ayyubiylar davlati"], "Mamluklar davlati.")
D.one(H, "Ushbu davlatning poytaxti ko‘l o‘rtasidagi orollarda barpo etilgan Tenochtitlan bo‘lgan, «suzuvchi dalalar» – chinampalar ixtiro qilingan; 1521-yilda Ernan Kortes tugatgan.",
      "Atsteklar davlati", ["Inklar imperiyasi", "Mayyalar davlati", "Songay"], "Atsteklar.")
D.one(H, "Ushbu davlatning markazi Urubamba daryosi havzasidagi Kusko bo‘lgan, «tugunli xat» – kipu qo‘llangan, soliq o‘rniga mita – mehnat majburiyati bo‘lgan.",
      "Inklar imperiyasi", ["Atsteklar davlati", "Mayyalar davlati", "Monomotapa"], "Inklar.")
D.one(H, "Ushbu xalq Yukatan yarimorolida yashagan, poytaxti Chichen-Itsa bo‘lgan; shahar-davlatlari mustaqil bo‘lgani uchun «Yangi dunyo yunonlari» deb atalgan.",
      "Mayyalar", ["Atsteklar", "Inklar", "Ashantilar"], "Mayyalar.")
D.one(H, "Ushbu Volgabo‘yi xonligini 1552-yilda Ivan Grozniy bosib olgan.",
      "Qozon xonligi", ["Ashtarxon xonligi", "Sibir xonligi", "Qrim xonligi"], "Qozon xonligi.")
D.one(H, "Ushbu xonlikni 1556-yilda Rossiya bosib olgach, uning hukmdori Yor Muhammadxon Buxoroga ketgan.",
      "Ashtarxon xonligi", ["Qozon xonligi", "Sibir xonligi", "No‘g‘ay xonligi"], "Ashtarxon (Astraxan) xonligi.")
D.one(H, "Ushbu xonlik taxtini 1563-yilda Abdullaxon II yordamida Kuchumxon egallagan; unga qarshi rus qo‘shiniga Yermak boshchilik qilgan.",
      "Sibir xonligi", ["Qozon xonligi", "Ashtarxon xonligi", "Qozoq xonligi"], "Sibir xonligi.")
D.one(H, "Ushbu xonlikka 1465–1466-yillarda Abulxayrxondan ajralib chiqqan Girayxon va Jonibekxon asos solgan.",
      "Qozoq xonligi", ["No‘g‘ay xonligi", "Sibir xonligi", "Jung‘or xonligi"], "Qozoq xonligi.")
D.one(H, "Ushbu qalmiqlar (g‘arbiy mo‘g‘ullar) davlati 1635-yilda tashkil topgan, 1723-yilda Turkistonga hujum qilgan, 1758-yilda Chin imperiyasi tomonidan tugatilgan.",
      "Jung‘or xonligi", ["Qozoq xonligi", "No‘g‘ay xonligi", "Sibir xonligi"], "Jung‘or xonligi.")
D.one(H, "Ushbu davlatga 1511-yilda arabshohiylar sulolasi asos solgan; bosh vaziri mehtar deb atalgan, poytaxtida Ichan qal’a joylashgan.",
      "Xiva xonligi", ["Buxoro xonligi", "Qo‘qon xonligi", "Buxoro amirligi"], "Xiva xonligi.")
D.one(H, "Ushbu davlatni 1709-yilda ming urug‘idan Shohruxbiy tuzgan; 1831-yilda Toshkent hokimiga beklarbegi unvoni berilgan.",
      "Qo‘qon xonligi", ["Xiva xonligi", "Buxoro amirligi", "Qozoq xonligi"], "Qo‘qon xonligi.")
D.one(H, "Ushbu davlatni 1756-yildan mang‘itlar boshqargan, hukmdori amir deb atalgan, bosh vaziri qushbegi bo‘lgan; 1868-yilda Rossiya protektoratiga aylantirilgan.",
      "Buxoro amirligi", ["Xiva xonligi", "Qo‘qon xonligi", "Buxoro xonligi"], "Buxoro amirligi.")
D.one(H, "Ushbu davlatni Ardabil hokimi Ismoil yagona davlatga birlashtirgan, dastlabki poytaxti Tabriz bo‘lgan, Abbos I davrida qudrat cho‘qqisiga yetgan.",
      "Safaviylar davlati", ["Usmonli saltanati", "Boburiylar davlati", "Mamluklar davlati"], "Safaviylar.")
D.one(H, "Ushbu davlat 1526-yilda Panipat jangidan so‘ng Hindistonda tuzilgan; Akbarshoh jizyani bekor qilgan, Shohjahon Toj Mahalni qurdirgan.",
      "Boburiylar davlati", ["Dehli sultonligi", "Safaviylar davlati", "G‘aznaviylar davlati"], "Boburiylar.")
D.one(H, "Ushbu davlatga 1219–1221-yillarda mo‘g‘ullar bostirib kirgan; uning hukmdorlari Otsiz, El Arslon va Takash bo‘lgan.",
      "Xorazmshohlar davlati", ["Qoraxoniylar davlati", "G‘aznaviylar davlati", "Saljuqiylar davlati"], "Anushteginiy Xorazmshohlar.")
D.one(H, "Narshaxiyning yozishicha, ushbu davlat asosan o‘nta devon orqali idora etilgan, saroydagi oliy harbiy unvon «hojib ul-hujob» bo‘lgan.",
      "Somoniylar davlati", ["Qoraxoniylar davlati", "Tohiriylar davlati", "G‘aznaviylar davlati"], "Somoniylar.")
D.one(H, "Ushbu sulolaning nomi poytaxt G‘azna shahri nomidan olingan; hukmdori Hindistonning shimoliga 17 marta yurish qilgan.",
      "G‘aznaviylar davlati", ["Saljuqiylar davlati", "Somoniylar davlati", "Boburiylar davlati"], "G‘aznaviylar.")
D.one(H, "Ushbu davlatga asos solganlar o‘g‘uzlar tarkibida bo‘lgan, 1025-yilda Xuroson yerlariga ko‘chib o‘tgan, 1055-yilda Bag‘dodni egallagan.",
      "Saljuqiylar davlati", ["G‘aznaviylar davlati", "Qoraxoniylar davlati", "Xorazmshohlar davlati"], "Saljuqiylar.")
D.one(H, "Ushbu davlat siyosiy markaz sifatida Bolosog‘un va Qoshg‘arni tanlagan, «qoraxon» unvonli buyuk xon boshqargan, taxtga og‘a-inichilik udumi asosida o‘tirilgan.",
      "Qoraxoniylar davlati", ["Somoniylar davlati", "Saljuqiylar davlati", "Turk xoqonligi"], "Qoraxoniylar.")
D.one(H, "Ushbu davlat VI asr o‘rtalarida vujudga kelgan, Oltoy va Janubiy Sibirdagi turkiy qabilalarni birlashtirgan; asoschisi Bumin bo‘lgan.",
      "Turk xoqonligi", ["Qoraxoniylar davlati", "Eftaliylar davlati", "Kushon podsholigi"], "Turk xoqonligi.")
D.one(H, "Ushbu davlat Xuroson uchun kurashda shayboniylarni qo‘llab-quvvatlagan, uning sultoni xalifa deb e’tirof etilgan.",
      "Usmonli saltanati", ["Safaviylar davlati", "Mamluklar davlati", "Boburiylar davlati"], "Usmonli saltanati.")
D.one(H, "Ushbu davlatga 486-yilda Xlodvig asos solgan; uning eng uzoq va og‘ir urushlari sakslarga qarshi olib borilgan.",
      "Franklar davlati", ["Muqaddas Rim imperiyasi", "Vestgotlar qirolligi", "Angliya"], "Franklar davlati.")
D.one(H, "Ushbu davlat 962–1806-yillarda mavjud bo‘lgan; XV–XVI asrlarda «german millati» nomi bilan atalgan.",
      "Muqaddas Rim imperiyasi", ["Franklar davlati", "Prussiya qirolligi", "Avstriya-Vengriya"], "Muqaddas Rim imperiyasi.")
D.match("Davlatlar va ularning poytaxtlari to‘g‘ri moslashtirilgan javobni toping.",
        ["Qang‘", "Davan", "Qadimgi Xorazm (milodiy II–III asrlar)"], ["Qang‘dez (Bityan)", "Ershi", "Tuproqqal’a"], ["Maroqanda", "Baqtra"],
        "Qang‘ – Qang‘dez; Davan – Ershi; Xorazm – Tuproqqal’a.")
D.match("Hukmdorlar va ular boshqargan davlatlar to‘g‘ri moslashtirilgan javobni toping.",
        ["Sundiata Keyta", "Mansa Muso", "Sunni Ali", "Abu Bakr"],
        ["Malini yuksaltira boshlagan", "Mali qudrati cho‘qqisidagi hukmdor", "Songay hukmdori", "Ganani bosib olgan Marokash sultoni"],
        ["Monomotapa hukmdori"],
        "Sundiata – Mali; Mansa Muso – Mali; Sunni Ali – Songay; Abu Bakr – Gana (1076).")
D.tf([("Vizantiyaliklar o‘zlarini romeylar, ya’ni rimliklar deb atagan.", True),
      ("Vizantiyaning oltin tangasi numisma deb atalgan.", True),
      ("Vizantiyada vaqt o‘tib yunon tili o‘rnini lotin tili egallagan.", False)],
     "Aksincha, lotin tili o‘rnini yunon tili egallagan.")

# ===================== OBIDALAR =====================
O = Box(); H = 'Tarixiy obidani aniqlang.'
O.one(H, "Ushbu obida Buxoroda joylashgan, Arab xalifaligi davri me’morchiligining durdonasi; Namozgoh masjidi va Minorai kalon bilan birga IX–XII asrlar me’morchiligi namunasi hisoblanadi.",
      "Ismoil Somoniy maqbarasi", ["Mir Arab madrasasi", "Ko‘kaldosh madrasasi", "Go‘ri Amir maqbarasi"], "Ismoil Somoniy maqbarasi.")
O.one(H, "Ushbu obida Keshda qurilgan, qurilishi 1380-yil bahorida boshlangan, dastlab 70 metrdan baland bo‘lgan; peshtoqiga «Adolat davlatning asosi va hukmdorlar shioridir» deb yozilgan.",
      "Oqsaroy", ["Bibixonim jome masjidi", "Go‘ri Amir maqbarasi", "Ulug‘bek rasadxonasi"], "Oqsaroy.")
O.one(H, "Ushbu obidaning balandligi 33 metr bo‘lgan, ichida Qur’on qo‘yish uchun ulkan tosh lavh o‘rnatilgan.",
      "Bibixonim jome masjidi", ["Oqsaroy", "Ko‘kaldosh madrasasi", "Kaltaminor"], "Bibixonim jome masjidi (Samarqand).")
O.one(H, "Ushbu obida 1530–1536-yillarda Buxoroda Minorayi kalon qarshisida qurilgan, unda 114 ta xona bor.",
      "Mir Arab madrasasi", ["Ko‘kaldosh madrasasi", "Sherdor madrasasi", "Ismoil Somoniy maqbarasi"], "Mir Arab madrasasi.")
O.one(H, "Ushbu obida 1551–1575-yillarda Toshkentdagi Chorsu maydonida, Shahriston tepaligida qurilgan, dastlab 3 qavatli bo‘lib, 38 hujrasi bo‘lgan.",
      "Ko‘kaldosh madrasasi", ["Baroqxon madrasasi", "Mir Arab madrasasi", "Sherg‘ozixon madrasasi"], "Ko‘kaldosh madrasasi.")
O.one(H, "Ushbu obidaning qurilishi 1852-yilda boshlangan, to‘xtatilganda balandligi 29 m bo‘lgan; «Ko‘k minor», «Ulli minor» deb ham atalgan.",
      "Kaltaminor", ["Minorai kalon", "Qutb Minor", "Islomxo‘ja minorasi"], "Xivadagi Kaltaminor.")
O.one(H, "Ushbu obida Xivaning 26 gektarini egallagan, unga 4 ta darvoza orqali kirilgan; 1990-yilda YUNESKO jahon merosi ro‘yxatiga kiritilgan.",
      "Ichan qal’a", ["Ark", "Tuproqqal’a", "Afrosiyob"], "Ichan qal’a.")
O.one(H, "Ushbu obida Xorazmning poytaxti bo‘lgan, umumiy maydoni 25 gektar, undagi qasrning balandligi 25 metr bo‘lgan; bu yerdan zardushtiylar ibodatxonasi topilgan.",
      "Tuproqqal’a", ["Ichan qal’a", "Afrosiyob", "Varaxsha"], "Tuproqqal’a.")
O.one(H, "Ushbu shahar xarobalari XX asrning 60-yillarida Samarqandda yo‘l qurilishida topilgan; undagi devoriy rasmlar tempera bo‘yog‘i bilan ishlangan.",
      "Afrosiyob", ["Varaxsha", "Tuproqqal’a", "Dalvarzintepa"], "Afrosiyob.")
O.one(H, "Ushbu yodgorlikdan fil suyagidan yasalgan shaxmat donalari topilgan.",
      "Dalvarzintepa", ["Afrosiyob", "Tuproqqal’a", "Varaxsha"], "Dalvarzintepa.")
O.one(H, "Ushbu obida Yustinian I davrida, 532–537-yillarda Konstantinopolda qurilgan, gumbazining diametri 31,5 metr.",
      "Ayo Sofiya", ["San-Vitale", "Xori monastiri", "Avliyo Mark ibodatxonasi"], "Ayo Sofiya.")
O.one(H, "Ushbu obida Yustinian davrida Ravennada (Italiya) bunyod etilgan ibodatxona.",
      "San-Vitale", ["Ayo Sofiya", "Axen saroy kapellasi", "Santa Mariya sobori"], "San-Vitale.")
O.one(H, "Ushbu obida Ispaniyaning Granada shahridagi saroy bo‘lib, arab uslubidagi me’morchilik durdonasi hisoblanadi.",
      "Al-Hamro saroyi", ["Kordova masjidi", "Versal saroyi", "Qaroviyun"], "Al-Hamro.")
O.one(H, "Ushbu ilm dargohi «Donishmandlik uyi» ma’nosini anglatadi, Horun ar-Rashid saroyida, Bag‘dodda tashkil etilgan; kutubxonasida 400 ming jild qo‘lyozma saqlangan.",
      "Bayt ul-hikma", ["Al-Azhar", "Qaroviyun", "Ma’mun akademiyasi"], "Bayt ul-hikma.")
O.one(H, "Ushbu ilm dargohi X asrda Qohirada tashkil etilgan.",
      "Al-Azhar", ["Zaytuna", "Qaroviyun", "Bayt ul-hikma"], "Al-Azhar.")
O.one(H, "Ushbu ilm dargohi VIII asrda Tunisda tashkil etilgan.",
      "Zaytuna", ["Al-Azhar", "Qaroviyun", "Boloniya universiteti"], "Zaytuna.")
O.one(H, "Ushbu obida Dehlidagi masjidning 70 metrlik minorasi.",
      "Qutb Minor", ["Kaltaminor", "Toj Mahal", "Minorai kalon"], "Qutb Minor.")
O.one(H, "Ushbu obidani Shohjahon Mumtoz Mahalga bag‘ishlab qurdirgan.",
      "Toj Mahal", ["Qutb Minor", "Ajanta ibodatxonasi", "Oltin pavilion"], "Toj Mahal.")
O.one(H, "Ushbu obida qoyaga o‘yib ishlangan, 29 xonadan iborat buddaviylik ibodatxonasi.",
      "Ajanta ibodatxonasi", ["Oltin pavilion", "Toj Mahal", "Qutb Minor"], "Ajanta.")
O.one(H, "Ushbu obidaning tomi yupqa oltin plastinalar bilan yopilgan, Kiotodagi mashhur yapon pavilioni.",
      "Oltin pavilion", ["Kumush pavilion", "Ajanta ibodatxonasi", "Xori monastiri"], "Oltin pavilion.")
O.one(H, "Ushbu obida xitoycha «Changcheng» – «uzun devor» deb ataladi, sayyoramizdagi eng uzun devor.",
      "Buyuk Xitoy devori", ["Berlin devori", "Buyuk kanal", "Ichan qal’a"], "Buyuk Xitoy devori.")
O.one(H, "Ushbu inshoot Xitoyda Xuanxe va Yanszi daryolarini birlashtirgan.",
      "Buyuk kanal", ["Buyuk Xitoy devori", "Suvaysh kanali", "Panama kanali"], "Buyuk kanal.")
O.one(H, "Ushbu saroyning oynaband zalida 1871-yilda Vilgelm I Germaniya imperatori deb e’lon qilingan; 1919-yilgi Parij tinchlik konferensiyasi ham shu yerda o‘tgan.",
      "Versal saroyi", ["Reyxstag", "Luvr saroyi", "Al-Hamro saroyi"], "Versal saroyi.")
O.one(H, "Ushbu inshootning balandligi 3,6 m, uzunligi 106 km bo‘lgan, sovuq urush ramzi hisoblangan; 1989-yil 9-noyabrda qulagan.",
      "Berlin devori", ["Buyuk Xitoy devori", "Reyxstag", "Brandenburg darvozasi"], "Berlin devori.")
O.one(H, "Ushbu bino Germaniya parlamenti bo‘lib, 1945-yilda uning ustiga sovetlarning qizil bayrog‘i o‘rnatilgan.",
      "Reyxstag", ["Versal saroyi", "Berlin devori", "Kreml"], "Reyxstag.")
O.one(H, "Ushbu obida Perudagi baland tog‘da joylashgan inklarning «yo‘qolgan shahri».",
      "Machu-Pikchu", ["Chichen-Itsa", "Tenochtitlan", "Kusko"], "Machu-Pikchu.")
O.one(H, "Ushbu obida Qadimgi Rimdagi eng katta amfiteatr bo‘lib, unga 50 ming tomoshabin sig‘gan.",
      "Kolizey", ["Panteon", "Parfenon", "Akveduk"], "Kolizey.")
O.one(H, "Ushbu ibodatxona Afinada iloha Afinaga bag‘ishlab qurilgan; qurilishi Perikl davriga to‘g‘ri keladi.",
      "Parfenon", ["Panteon", "Kolizey", "Zevs ibodatxonasi"], "Parfenon.")
O.match("Obidalar va ular joylashgan shaharlar to‘g‘ri moslashtirilgan javobni toping.",
        ["Mir Arab madrasasi", "Ko‘kaldosh madrasasi", "Sherdor madrasasi", "Kaltaminor"],
        ["Buxoro", "Toshkent", "Samarqand", "Xiva"], ["Qo‘qon"],
        "Mir Arab – Buxoro; Ko‘kaldosh – Toshkent; Sherdor – Samarqand; Kaltaminor – Xiva.")
O.tf([("Sherdor va Tillakori madrasalarini Yalangto‘sh Bahodir qurdirgan.", True),
      ("«Panteon» – barcha xudolar ibodatxonasi degan ma’noni anglatadi.", True),
      ("Ko‘kaldosh madrasasi Buxorodagi Minorai kalon qarshisida joylashgan.", False)],
     "Minorai kalon qarshisida Mir Arab madrasasi; Ko‘kaldosh – Toshkentda.")

# ===================== XARITA =====================
X = Topic('qzx', 4004)
MAPS = [
 ('ca', ['Buxoro', 'Samarqand', 'Xiva', 'Qo‘qon'], 2, "Ichan qal’a joylashgan, Kaltaminor qurilgan shahar xaritada qaysi raqamda?", "Xiva."),
 ('ca', ['Toshkent', 'Samarqand', 'Termiz', 'Buxoro'], 1, "Registondagi Sherdor va Tillakori madrasalari joylashgan shahar xaritada qaysi raqamda?", "Samarqand."),
 ('ca', ['Buxoro', 'Toshkent', 'Andijon', 'Qarshi'], 2, "Zahiriddin Muhammad Bobur 1483-yilda tug‘ilgan shahar xaritada qaysi raqamda?", "Andijon."),
 ('ca', ['Xo‘jand', 'Toshkent', 'Shahrisabz', 'Urganch'], 1, "Chorsu maydonidagi Ko‘kaldosh madrasasi joylashgan shahar xaritada qaysi raqamda?", "Toshkent."),
 ('ca', ['Shahrisabz', 'Buxoro', 'Termiz', 'Xiva'], 0, "Peshtoqiga «Adolat davlatning asosi…» deb yozilgan Oqsaroy qurilgan shahar xaritada qaysi raqamda?", "Shahrisabz (Kesh)."),
 ('ca', ['Qo‘qon', 'Samarqand', 'Xiva', 'Termiz'], 0, "Xudoyorxon saroyi joylashgan shahar xaritada qaysi raqamda?", "Qo‘qon."),
 ('ca', ['Buxoro', 'Samarqand', 'Toshkent', 'Xiva'], 0, "1533-yilda Ubaydullaxon poytaxtni ko‘chirgan shahar xaritada qaysi raqamda?", "Buxoro."),
 ('ca', ['Dalvarzintepa', 'Afrosiyob', 'Tuproqqal’a', 'Toshkent'], 0, "Fil suyagidan yasalgan shaxmat donalari topilgan yodgorlik xaritada qaysi raqamda?", "Dalvarzintepa."),
 ('ca', ['Termiz', 'Afrosiyob', 'Xiva', 'Toshkent'], 1, "Devoriy rasmlari tempera bo‘yog‘i bilan ishlangan qadimiy shahar xarobalari xaritada qaysi raqamda?", "Afrosiyob (Samarqand)."),
 ('xorazm', ['Tuproqqal’a', 'Ko‘hna Urganch', 'Xiva', 'Hazorasp'], 0, "Qasrining balandligi 25 metr bo‘lgan qadimgi Xorazm poytaxti xaritada qaysi raqamda?", "Tuproqqal’a."),
 ('ca', ['Marv', 'Hirot', 'Balx', 'Samarqand'], 0, "1510-yilda Shayboniyxon shoh Ismoil Safaviy bilan jangda halok bo‘lgan joy xaritada qaysi raqamda?", "Marv."),
 ('ca', ['Kobul', 'Andijon', 'Samarqand', 'Hirot'], 0, "Bobur 1504-yilda hokimiyat o‘rnatgan shahar xaritada qaysi raqamda?", "Kobul."),
 ('india', ['Panipat', 'Kalikut', 'Bengaliya', 'Sind'], 0, "1526-yil 21-aprelda Bobur Ibrohim Lo‘diyni yenggan joy xaritada qaysi raqamda?", "Panipat."),
 ('india', ['Bengaliya', 'Kalikut', 'Dehli', 'Sind'], 2, "70 metrlik Qutb Minor joylashgan shahar xaritada qaysi raqamda?", "Dehli."),
 ('medit', ['Rim', 'Konstantinopol', 'Ravenna', 'Aleksandriya (Misr)'], 1, "532–537-yillarda Ayo Sofiya ibodatxonasi qurilgan shahar xaritada qaysi raqamda?", "Konstantinopol."),
 ('medit', ['Konstantinopol', 'Rim', 'Ravenna', 'Aleksandriya (Misr)'], 2, "Yustinian davrida San-Vitale ibodatxonasi bunyod etilgan shahar xaritada qaysi raqamda?", "Ravenna."),
 ('medit', ['Granada', 'Rim', 'Afina', 'Qohira'], 0, "Al-Hamro saroyi joylashgan shahar xaritada qaysi raqamda?", "Granada."),
 ('mideast', ['Damashq', 'Bag‘dod', 'Makka', 'Qohira'], 1, "«Bayt ul-hikma» – «Donishmandlik uyi» tashkil etilgan shahar xaritada qaysi raqamda?", "Bag‘dod."),
 ('mideast', ['Bag‘dod', 'Damashq', 'Makka', 'Qohira'], 3, "X asrda Al-Azhar ilm dargohi tashkil etilgan shahar xaritada qaysi raqamda?", "Qohira."),
 ('mideast', ['Qohira', 'Makka', 'Bag‘dod', 'Damashq'], 1, "Ka’ba joylashgan shahar xaritada qaysi raqamda?", "Makka."),
 ('france', ['Lion', 'Parij', 'Marsel', 'Tuluza'], 1, "1789-yil 14-iyulda qo‘zg‘olonchilar Bastiliyani egallagan shahar xaritada qaysi raqamda?", "Parij."),
 ('europe', ['London', 'Parij', 'Berlin', 'Vena'], 2, "1945-yilda Reyxstag ustiga qizil bayroq o‘rnatilgan shahar xaritada qaysi raqamda?", "Berlin."),
 ('hellas', ['Sparta', 'Afina', 'Olimpiya', 'Makedoniya'], 1, "Iloha Afinaga bag‘ishlangan Parfenon qurilgan shahar xaritada qaysi raqamda?", "Afina."),
 ('hellas', ['Makedoniya', 'Sparta', 'Xeroniya', 'Troya'], 2, "Mil. avv. 338-yilda yunonlar makedonlardan mag‘lub bo‘lgan jang joyi xaritada qaysi raqamda?", "Xeroniya."),
 ('italy', ['Ravenna', 'Rim', 'Kann', 'Sitsiliya'], 2, "Mil. avv. 216-yilda Gannibal rimliklarni tor-mor etgan joy xaritada qaysi raqamda?", "Kann."),
 ('italy', ['Kann', 'Ravenna', 'Rim', 'Sitsiliya'], 2, "50 ming tomoshabin sig‘gan Kolizey joylashgan shahar xaritada qaysi raqamda?", "Rim."),
 ('rus', ['Novgorod', 'Kiyev', 'Kulikovo', 'Qozon'], 2, "1380-yilda Moskva knyazligi Mamay qo‘shinini yenggan joy xaritada qaysi raqamda?", "Kulikovo."),
 ('rus', ['Kiyev', 'Novgorod', 'Astraxan', 'Qozon'], 3, "1552-yilda Ivan Grozniy bosib olgan xonlik poytaxti xaritada qaysi raqamda?", "Qozon."),
 ('rus', ['Qozon', 'Novgorod', 'Kiyev', 'Moskva'], 2, "Yaroslav Donishmand Avliyo Sofiya ibodatxonasini bunyod ettirgan shahar xaritada qaysi raqamda?", "Kiyev."),
 ('latam', ['Tenochtitlan', 'Kusko', 'Yukatan yarimoroli', 'Bagama orollari'], 1, "Inklar Urubamba daryosi havzasida asos solgan poytaxt xaritada qaysi raqamda?", "Kusko."),
]
for reg, pl, k, q, e in MAPS:
    X.MAPN(reg, pl, q, e, ask_idx=k)
    m = X.Q[-1]
    m['a'] = sorted(m['a']); m['c'] = m['a'].index(str(k + 1)); m['fx'] = 1
XQ = X.Q

for nm, B in (('shaxs', S.Q), ('davlat', D.Q), ('obida', O.Q)):
    assert len(B) == 30, (nm, len(B))
assert len(XQ) == 30

REPO = os.path.dirname(HERE)
f = os.path.join(REPO, 'questions.json')
d = json.load(open(f, encoding='utf-8'))
sec = d['sections']
TITLE = 'Milliy sertifikat qolipida · 30 savol'
for k, Q, tid in (('qz_tshaxs', S.Q, 'qz_tshaxs_ms'), ('qz_davlat', D.Q, 'qz_davlat_ms'), ('qz_obida', O.Q, 'qz_obida_ms')):
    tops = [t for t in sec[k]['topics'] if t['id'] != tid]
    for t in tops:
        t['hide'] = 1
    sec[k]['topics'] = [{'id': tid, 'title': TITLE, 'questions': Q}] + tops
sec['qz_xarita'] = {'topics': [{'id': 'qz_xarita_ms', 'title': TITLE, 'questions': XQ}]}
open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
print('ok', len(S.Q), len(D.Q), len(O.Q), len(XQ))
