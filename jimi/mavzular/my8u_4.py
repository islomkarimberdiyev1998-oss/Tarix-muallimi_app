from qlib import Topic, PLACES, REG
TOPICS = {}

# 9-mavzu
t = Topic('y8u9', 8109); TOPICS['y8u9'] = t
t.B("Qarshi yaqinidagi jangda amir Qazag‘on Qozonxonni qachon yengdi?", "1346-yil bahorida", "1345-yil kuzida", "1358-yil qishida", "1360-yil fevralida", "1346-yil bahorida.")
t.B("Amir Qazag‘on Donishmandchaxondan keyin taxtga kimni o‘tqazdi?", "Bayonqulixonni", "Temurshohni", "Qobilshohni", "Ilyosxo‘jani", "Bayonqulixonni (1348–1358).")
t.B("Amir Qazag‘on qachon o‘ldirildi?", "1358-yil qishida", "1346-yil bahorida", "1365-yilda", "1360-yilda", "1358-yil qishida.")
t.B("Hisor hokimi Bayon suldus va Kesh hokimi Hoji Barlos taxtga kimni o‘tqazdi?", "Temurshohni", "Bayonqulini", "Qobilshohni", "Tug‘luq Temurni", "Temurshohni.")
t.B("Tug‘luq Temurxon Movarounnahrga qachon birinchi bor yurish qildi?", "1360-yil fevral–mart oylarida", "1365-yil bahorida", "1358-yil qishida", "1348-yilda", "1360-yil fevral–mart.")
t.B("Amir Temur qachon tug‘ilgan?", "1336-yil 9-aprelda", "1405-yil 18-fevralda", "1360-yil martda", "1370-yilda", "1336-yil 9-aprel.")
t.B("Amir Temur qayerda tug‘ilgan?", "Yakkabog‘ tumani, Xo‘ja Ilg‘or qishlog‘ida", "Samarqandda", "Buxoroda", "O‘trorda", "Kesh viloyati, Xo‘ja Ilg‘or qishlog‘i.")
t.B("Amir Temurning otasi kim?", "Amir Tarag‘oy", "Hoji Barlos", "Qoracha hojib", "Amir Barqul", "Amir Tarag‘oy (onasi – Takina Xotun).")
t.B("Amir Temur Kesh viloyatiga dorug‘a etib tayinlanganda necha yoshda edi?", "24 yoshda", "18 yoshda", "34 yoshda", "30 yoshda", "24 yoshda.")
t.B("Temurni Tug‘luq Temurxon qabuliga olib borgan nufuzli amir kim?", "Hoji Sayfiddin", "Hoji Barlos", "Bekchik", "Amir Husayn", "Hoji Sayfiddin.")
t.B("Tug‘luq Temurxon Movarounnahrga kimni noib qilib qoldirdi?", "o‘g‘li Ilyosxo‘jani", "Bekchikni", "Amir Husaynni", "Temurshohni", "O‘g‘li Ilyosxo‘jani.")
t.B("Amir Temur kimning singlisi O‘ljoy Turkonga uylandi?", "Amir Husaynning", "Hoji Barlosning", "Bayon suldusning", "Qazag‘onning", "Amir Husaynning.")
t.B("Amir Temur qayerda o‘ng qo‘li va oyog‘idan og‘ir yarador bo‘ldi?", "Seyistonda, 1362-yilda", "Loy jangida", "Xivada", "Marvda", "Seyistonda, 1362-yil.")
t.B("«Loy jangi» qachon bo‘lib o‘tdi?", "1365-yil 22-mayda", "1362-yilda", "1366-yil bahorida", "1360-yil martda", "1365-yil 22-may.")
t.B("«Loy jangi» qayerda bo‘lib o‘tdi?", "Chinoz va Toshkent oralig‘ida", "Qarshi yaqinida", "Samarqand ostonasida", "Seyistonda", "Chinoz va Toshkent oralig‘i, Bodom suvi arig‘i yaqinida.")
t.B("Loy jangi oldidan mo‘g‘ullar o‘tkazgan yomg‘ir chaqirish marosimi qanday atalgan?", "«Yada»", "«Qurultoy»", "«To‘y»", "«Yasoq»", "«Yada».")
t.B("Samarqand mudofaasiga kimlar boshchilik qildi?", "sarbadorlar", "mo‘g‘ullar", "Amir Husayn", "Ilyosxo‘ja", "Sarbadorlar.")
t.B("«Sarbador» so‘zi forschada nimani anglatadi?", "«boshi dorda»", "«qahramon»", "«ozod»", "«askar»", "«Boshi dorda».")
t.B("Samarqand sarbadorlarining rahbarlaridan biri bo‘lgan madrasa mudarrisi kim?", "Mavlonozoda", "Xurdak Buxoriy", "Abu Bakr Kalaviy", "Amir Kulol", "Mavlonozoda.")
t.B("Sarbadorlar boshliqlari qayerda qatl etildi?", "Konigilda", "Samarqand jome masjidida", "Keshda", "Qarshida", "Konigilda, 1366-yil bahor.")
t.NAT("Amir Temur «ikkovimiz vatanni tark etsak, merosiy yurtimiz begonalar qo‘liga o‘tadi» dedi.", "u Tug‘luq Temurxon xizmatiga borib, Kesh hokimligini oldi", "u Xurosonga ketdi", "u mo‘g‘ullarga qarshi jang qilib halok bo‘ldi", "u Hoji Barlosni qatl ettirdi", "Kesh hokimligi.")
t.NAT("Loy jangi oldidan kuchli jala quydi.", "movarounnahrlik otliqlar loy maydonda harakatlana olmay, kamon iplari bo‘shab qoldi", "mo‘g‘ullar suvda cho‘kdi", "jang bekor qilindi", "Amir Husayn g‘alaba qozondi", "Otliqlar va kamonchilar qiynaldi.")
t.NAT("Loy jangidan keyin ot vabosi tarqalib, Ilyosxo‘ja qo‘shinining otlari qirildi.", "Ilyosxo‘ja Samarqandni, keyin Movarounnahrni tashlab ketdi", "mo‘g‘ullar Samarqandni egalladi", "sarbadorlar taslim bo‘ldi", "Amir Temur asir tushdi", "Mo‘g‘ullar chekindi.")
t.NAT("Amir Husayn sarbadorlarni qatl qildirganida Amir Temur aralashdi.", "Mavlonozoda qutqarib qolindi va samarqandliklarning Temurga ixlosi oshdi", "Temur ham qatl etildi", "Temur sarbadorlarni o‘zi qatl qildi", "Husayn Temurni Samarqand hokimi qildi", "Mavlonozoda qutqarildi.")
t.TF("Keshda barlos urug‘idan bo‘lgan amirlarning hokim bo‘lishi odat bo‘lib qolgan edi.", True, "To‘g‘ri: Chig‘atoyxon Qoracha hojibga Kesh hokimligini bergan.")
t.TF("Loy jangida Amir Temur Amir Husayn qo‘shinining o‘ng qanotiga boshchilik qilgan.", False, "Noto‘g‘ri: Temur chap qanotga boshchilik qilgan.")
t.TF4([("Ibn Arabshoh Amir Temurni davrining birinchi raqamli shaxmatchisi deb ulug‘lagan.", True), ("«Temur shaxmati» Amir Temur tomonidan kashf etilgan.", True),
       ("Sarbadorlar harakati XIV asrning 30-yillarida Xuroson va Eronda paydo bo‘lgan.", True), ("Amir Temur 1405-yilda Samarqandda vafot etgan.", False)],
      "4-noto‘g‘ri: Amir Temur 1405-yil 18-fevralda O‘trorda vafot etgan.")
t.MUL([("1360–1370-yillarda Balx Amir Husayn tasarrufida bo‘lgan.", True),
       ("Samarqand mudofaasiga mergan Xurdak Buxoriy ham qo‘shilgan.", True),
       ("Amir Temur Loy jangidan keyin Amir Husaynni tashlab, mo‘g‘ullar tomoniga o‘tgan.", False)],
      "III noto‘g‘ri: u Samarqand orqali Keshga chekingan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Amir Temurning tug‘ilishi", "Qazag‘onning Qozonxonni yengishi", "Tug‘luq Temurning birinchi yurishi", "Seyistondagi jarohat", "Loy jangi", "Konigil voqeasi"],
      "1336 → 1346 → 1360 → 1362 → 1365 → 1366.")
t.MATCH("Shaxslarni ularga oid voqealar bilan moslashtiring.", ["amir Qazag‘on", "Tug‘luq Temurxon", "Amir Husayn", "Mavlonozoda"],
        ["Qozonxonni yengib, soxta xonlarni taxtga o‘tqazgan", "1360-yilda Movarounnahrga bostirib kirgan Mo‘g‘uliston xoni", "Konigilda sarbadorlarni qatl qildirgan", "Samarqand sarbadorlari rahbari, mudarris", "Kesh hokimi"], 'abcd',
        "Qazag‘on – soxta xon; Tug‘luq Temur – yurish; Husayn – Konigil; Mavlonozoda – sarbador.")
t.VENN("Amir Temur", "Amir Husayn",
       [("barlos urug‘idan, Kesh dorug‘asi", 1), ("Mavlonozodani qutqargan", 1),
        ("Amir Qazag‘onning nabirasi", 2), ("Loy jangida o‘ng qanotda turgan", 2),
        ("mo‘g‘ullarga qarshi birga kurashgan", 3)],
       "Ikkalasi 1360-yillarda mo‘g‘ullarga qarshi birga kurashgan.")
t.MAPN('ca', ['Shahrisabz', 'Toshkent', 'Balx', 'Ko‘hna Urganch'], "1360-yilda Amir Temur dorug‘a etib tayinlangan Kesh viloyati markazi xaritada qaysi raqamda?",
       "Kesh (Shahrisabz).")

# 10-mavzu
t = Topic('y8u10', 8110); TOPICS['y8u10'] = t
t.B("Amir Temurning xotini, Amir Husaynning singlisi O‘ljoy Turkon og‘o qachon vafot etdi?", "1366-yilda", "1370-yilda", "1360-yilda", "1372-yilda", "1366-yilda.")
t.B("Amir Husayn hal qiluvchi jangga qayerda tayyorgarlik ko‘rdi?", "Balxda", "Keshda", "Qarshida", "Samarqandda", "Balxda.")
t.B("Amir Temur Termiz yaqinidagi qaysi joyda qarorgoh qurdi?", "Biyo", "Konigil", "Qarosomon", "Soli Saroy", "Biyo degan joyda.")
t.B("Amir Temurga nog‘ora va bayroq topshirib, buyuk kelajagini bashorat qilgan diniy arbob kim?", "Mir Sayyid Baraka", "Shayx Zayniddin Toyobodiy", "Amir Kulol", "Mavlonozoda", "Mir Sayyid Baraka.")
t.B("Amir Husayn qachon taslim bo‘ldi?", "1370-yil aprelda", "1366-yilda", "1365-yil mayda", "1372-yilda", "1370-yil aprel.")
t.B("Amir Husaynni xun olish maqsadida kim o‘ldirdi?", "amir Kayxusrav", "Amir Temur", "Zinda Chashm", "Joku Barlos", "Amir Kayxusrav.")
t.B("Qurultoy qaroriga ko‘ra Movarounnahrga kim xon bo‘ldi?", "Suyurg‘atmish", "Sulton Mahmudxon", "Qobilshoh", "Temurshoh", "Chingiziy Suyurg‘atmish (1370–1388).")
t.B("Amir Temur qaysi shaharni davlatining poytaxtiga aylantirdi?", "Samarqand", "Kesh", "Qarshi", "Balx", "Samarqand.")
t.B("1370-yilda Amir Temur necha yoshda edi?", "34 yoshda", "24 yoshda", "30 yoshda", "40 yoshda", "O‘ttiz to‘rt yoshda.")
t.B("Qurultoyda Amir Temur hokimiyatini tan olmagan Shiburg‘on hokimi kim?", "Zinda Chashm", "Kayxusrav", "Amir Muso", "Husayn So‘fi", "Zinda Chashm.")
t.B("Zinda Chashmga qarshi kim boshchiligidagi qo‘shin yuborildi?", "Joku Barlos", "Hoji Sayfiddin", "Mironshoh", "Umarshayx", "Joku Barlos.")
t.B("Suyurg‘atmishxondan keyin «xon» unvonida qolgan uning o‘g‘li kim?", "Sulton Mahmudxon", "Xizirxo‘ja", "Sham’i Jahon", "To‘xtamish", "Sulton Mahmudxon (1388–1402).")
t.B("1372-yilda Amir Temurga qarshi suiqasd qayerda rejalashtirilgan edi?", "O‘tror yaqinidagi Qarosomon mavzeyida", "Biyo yaqinida", "Konigilda", "Balxda", "Qarosomon mavzeyida.")
t.B("Saroymulkxonim aralashuvi bilan jazodan ozod etilgan isyonkor kim?", "Amir Muso", "Zinda Chashm", "Kayxusrav", "Yusuf So‘fi", "Amir Muso.")
t.B("Mo‘g‘ullar davrida markazi Urganch bo‘lgan shimoliy Xorazm qaysi ulusga kirgan?", "Jo‘chi ulusi (Oltin O‘rda)", "Chig‘atoy ulusi", "Hulokular davlati", "Buyuk xon ulusi", "Jo‘chi ulusi.")
t.NAT("Amir Husayn harbiylar va amaldorlarga katta soliq solib, ularni siquvga oldi.", "unga norozi amirlar Amir Temur tomoniga o‘ta boshladi", "amirlar Husaynga yanada sodiq bo‘ldi", "Temur Husaynga bo‘ysundi", "Samarqand Husayn qo‘lida qoldi", "Amirlar Temurga o‘tdi.")
t.NAT("Balxda ikki kunlik qamaldan so‘ng Amir Husayn taslim bo‘ldi.", "Movarounnahr taxti uchun kurash Temur foydasiga hal bo‘ldi", "Husayn xon etib saylandi", "Temur Balxni tark etdi", "mo‘g‘ullar Balxni egalladi", "Temur g‘alabasi.")
t.NAT("Zinda Chashm mag‘lub etilib, Samarqandga keltirildi.", "Amir Temur unga oliyhimmat munosabatda bo‘lib, afv etdi", "u qatl etildi", "u surgun qilindi", "u xon qilib tayinlandi", "Afv etildi.")
t.NAT("1372-yildagi suiqasd fitnasi fosh bo‘ldi.", "fitnachilar jazolandi, ammo sayyidlar jazodan omon qolib, hajga jo‘natildi", "barcha fitnachilar afv etildi", "Temur taxtdan voz kechdi", "fitnachilar hokimiyatni egalladi", "Sayyidlar omon qoldi.")
t.TF("Suyurg‘atmishxon va Sulton Mahmudxon amalda «qo‘g‘irchoq» xonlar bo‘lgan.", True, "To‘g‘ri.")
t.TF("Amir Temur Amir Husaynning asirga tushgan navkarlarini qatl ettirgan.", False, "Noto‘g‘ri: «ular askarlar-ku» deb afv etib, yana askarlik ishiga tayinlagan.")
t.TF4([("Amir Temur dastlabki farmonlarida yo‘llar xavfsizligi va rabotlar qurishni buyurgan.", True), ("Amir Temur sayyid va din peshvolariga yuqori hurmat bilan qaragan.", True),
       ("«Temur tuzuklari»da ishlarni kengash bilan yuritish haqida aytilgan.", True), ("Amir Temur o‘zini Chingizxon avlodi sifatida xon deb e’lon qilgan.", False)],
      "4-noto‘g‘ri: xon qilib chingiziy Suyurg‘atmish ko‘tarilgan, Temur Movarounnahr amiri bo‘lgan.")
t.MUL([("Markazi Kat qal’asi bo‘lgan janubiy Xorazm Chig‘atoy ulusiga kirgan.", True),
       ("Amir Temur Badaxshon bosh amirini maqtab, o‘z panohiga kelishga undagan.", True),
       ("Qurultoyda barcha amirlar istisnosiz Temurni tan olgan.", False)],
      "III noto‘g‘ri: Shiburg‘on hokimi Zinda Chashm tan olmagan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["O‘ljoy Turkon og‘o vafoti", "Amir Husaynning Balxda taslim bo‘lishi", "Qarosomondagi suiqasd fitnasi", "Suyurg‘atmishxon vafoti"],
      "1366 → 1370 → 1372 → 1388.")
t.MATCH("Shaxslarni ularga oid voqealar bilan moslashtiring.", ["Mir Sayyid Baraka", "Kayxusrav", "Zinda Chashm", "Suyurg‘atmish"],
        ["Temurga nog‘ora va bayroq topshirgan", "Amir Husaynni xun uchun o‘ldirgan", "Temurni tan olmagan Shiburg‘on hokimi", "1370-yilda xon etib ko‘tarilgan chingiziy", "Xorazm hokimi"], 'abcd',
        "Baraka – nog‘ora; Kayxusrav – Husayn; Zinda Chashm – Shiburg‘on; Suyurg‘atmish – xon.")
t.VENN("Amir Temur", "Suyurg‘atmishxon",
       [("Movarounnahr amiri, amalda butun hokimiyat egasi", 1), ("barlos urug‘idan", 1),
        ("chingiziylar avlodi", 2), ("nomigagina xon", 2),
        ("1370-yilgi qurultoy qarori bilan mavqega ega bo‘lgan", 3)],
       "Ikkalasi 1370-yilgi qurultoy qarori bilan.")
t.MAPN('ca', ['Balx', 'Samarqand', 'Ko‘hna Urganch', 'Toshkent'], "1370-yil aprelda ikki kunlik qamaldan so‘ng Amir Husayn taslim bo‘lgan shahar xaritada qaysi raqamda?",
       "Balx.")

# 11-mavzu
t = Topic('y8u11', 8111); TOPICS['y8u11'] = t
t.B("Amir Temur 1376-yilda Farg‘ona hokimi etib kimni tayinladi?", "Mirzo Umarshayxni", "Mironshohni", "Jahongirni", "Shohruxni", "O‘g‘li Mirzo Umarshayx Bahodirni.")
t.B("Jo‘chi ulusining o‘ng qanoti qanday atalgan?", "Oltin O‘rda", "Oq O‘rda", "Mo‘g‘uliston", "Chig‘atoy ulusi", "Oltin O‘rda (chap qanot – Oq O‘rda).")
t.B("Amir Temurning Mo‘g‘ulistonga qarshi kurashi qaysi yillarda davom etdi?", "1371–1390-yillarda", "1386–1388-yillarda", "1392–1396-yillarda", "1399–1405-yillarda", "1371–1390.")
t.B("Amir Temur Mo‘g‘ulistonga xon qilib kimni tayinladi?", "Xizirxo‘jani", "Sham’i Jahonni", "Ilyosxo‘jani", "To‘xtamishni", "Tug‘luq Temurxonning o‘g‘li Xizirxo‘jani.")
t.B("Shimoliy Xorazmda mustaqil bo‘lib olgan qo‘ng‘irot so‘fiylari sulolasidan kim edi?", "Husayn So‘fi", "Yusuf So‘fi", "Sulaymon So‘fi", "Malik Muhammad", "Husayn So‘fi.")
t.B("«Men mamlakatni qilich bilan olganman» deb javob bergan Xorazm hukmdori kim?", "Husayn So‘fi", "Yusuf So‘fi", "Malik G‘iyosiddin", "Sulton Iso", "Husayn So‘fi.")
t.B("Amir Temur Xorazmga birinchi yurishni qachon qildi?", "1371-yilda", "1388-yilda", "1381-yilda", "1376-yilda", "1371-yilda.")
t.B("Jahongir Mirzoga uzatilgan Yusuf So‘fining qizi kim?", "Sevinchbeka (Xonzoda begim)", "Saroymulkxonim", "O‘ljoy Turkon", "Takina Xotun", "Sevinchbeka – Xonzoda begim.")
t.B("Amir Temurning valiahd nabirasi Muhammad Sulton qachon tug‘ilgan?", "1375-yilda", "1394-yilda", "1371-yilda", "1388-yilda", "1375-yilda.")
t.B("Amir Temur Xorazmga beshinchi yurishni qachon qildi va so‘fiylar sulolasiga barham berdi?", "1388-yilda", "1371-yilda", "1381-yilda", "1394-yilda", "1388-yilda.")
t.B("Hirot hukmdori kim edi?", "Malik G‘iyosiddin Pir Ali", "Husayn So‘fi", "Shoh Mansur", "Sulton Iso", "Kurdlar sulolasidan Malik G‘iyosiddin Pir Ali.")
t.B("Amir Temur qachon Shayx Zayniddin Toyobodiy bilan uchrashdi?", "1381-yilda", "1370-yilda", "1394-yilda", "1388-yilda", "1381-yilda.")
t.B("Amir Temurning «uch yillik» yurishi qaysi yillarda bo‘lgan?", "1386–1388", "1392–1396", "1399–1405", "1371–1390", "1386–1388.")
t.B("«Besh yillik» yurish qaysi yillarda bo‘lgan?", "1392–1396", "1386–1388", "1399–1405", "1381–1386", "1392–1396.")
t.B("Muzaffariylar sulolasining so‘nggi hukmdori kim?", "Shoh Mansur", "Sulton Iso", "Malik G‘iyosiddin", "To‘xtamish", "Shoh Mansur, jangda halok bo‘lgan.")
t.B("Mordin qal’asi qamali qachon bo‘lgan?", "1394-yil fevralida", "1388-yilda", "1381-yilda", "1399-yilda", "1394-yil fevral.")
t.B("Mordin qamali chog‘ida qaysi nabirasining tug‘ilgani haqida xabar keldi?", "Ulug‘bek (Muhammad Tarag‘ay)", "Muhammad Sulton", "Boysunqur", "Xalil Sulton", "Shohrux Mirzoning o‘g‘li Ulug‘bek.")
t.NAT("Amir Temurning ikkinchi elchisi Jaloliddin Keshiy zindonga tashlandi.", "1371-yilda Amir Temur Xorazmga qo‘shin tortdi", "Temur Xorazmni tinch qoldirdi", "Temur Husayn So‘figa bo‘ysundi", "Xorazm Oltin O‘rdaga qo‘shildi", "Xorazmga yurish.")
t.NAT("Sulaymon So‘fi To‘xtamishxon bilan birlashib, chegara yerlarga hujum uyushtirdi.", "1388-yilda Temur beshinchi yurish qilib, so‘fiylar sulolasiga barham berdi", "Temur Xorazmdan voz kechdi", "Sulaymon So‘fi Temurni yengdi", "Xorazm mustaqil qoldi", "So‘fiylar sulolasi tugatildi.")
t.NAT("Isfahon aholisi ig‘vogar gapiga uchib, Temurning uch ming askarini qirib tashladi.", "Amir Temur aybdorlarni qattiq jazoladi", "Temur Isfahonni tark etdi", "Temur aholini mukofotladi", "Isfahon mustaqil bo‘ldi", "Qattiq jazo.")
t.NAT("Mordin qamali chog‘ida nabirasi tug‘ilgani haqida xushxabar keldi.", "Sohibqiron qamalni to‘xtatib, qal’a aholisiga yuklangan to‘lovni bekor qildi", "Temur qal’ani vayron qildi", "Temur Samarqandga qaytib ketdi", "qal’a aholisi asir olindi", "To‘lov bekor qilindi.")
t.TF("Amir Temur o‘z ixtiyori bilan taslim bo‘lgan shahar va qal’alarga ziyon yetkazmagan.", True, "To‘g‘ri.")
t.TF("Mironshoh Mirzoga Farg‘ona mulk sifatida berilgan.", False, "Noto‘g‘ri: unga Balx, Shiburg‘on va Bodhiz berilgan.")
t.TF4([("Oq O‘rdaga Sirdaryoning quyi oqimi kirgan.", True), ("Uch yillik yurishda Ozarbayjon, Mozandaron, G‘ilon bo‘ysundirildi.", True),
       ("Amir Temur Hirotda asirga olingan 2000 kishini ozod etishni buyurgan.", True), ("Amir Temur Shayx Zayniddin nasihatini rad etgan.", False)],
      "4-noto‘g‘ri: shayx uning pirlaridan biriga aylangan.")
t.MUL([("Amir Temur garov sifatida Xizirxo‘janing o‘g‘li Sham’i Jahonni olib ketgan.", True),
       ("Oltin O‘rda tarkibiga Shimoliy Kavkaz, Bulg‘or yerlari, Qrim kirgan.", True),
       ("Yusuf So‘fi tuzgan sulh shartlariga doim sodiq qolgan.", False)],
      "III noto‘g‘ri: u sulh shartlarini bir necha bor xiyonatkorona buzgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Xorazmga birinchi yurish", "Muhammad Sulton tug‘ildi", "Umarshayx Farg‘ona hokimi bo‘ldi", "Hirotning egallanishi", "so‘fiylar sulolasiga barham berildi", "Mordin qamali"],
      "1371 → 1375 → 1376 → 1381 → 1388 → 1394.")
t.MATCH("Yurishlarni yillari bilan moslashtiring.", ["«uch yillik» yurish", "«besh yillik» yurish", "«yetti yillik» yurish", "Mo‘g‘ulistonga qarshi kurash"],
        ["1386–1388", "1392–1396", "1399–1405", "1371–1390", "1360–1365"], 'abcd',
        "Uch yillik – 1386–1388; besh yillik – 1392–1396; yetti yillik – 1399–1405; Mo‘g‘uliston – 1371–1390.")
t.VENN("Oltin O‘rda", "Oq O‘rda",
       [("Jo‘chi ulusining o‘ng qanoti", 1), ("Shimoliy Kavkaz, Qrim, Bulg‘or yerlari", 1),
        ("Jo‘chi ulusining chap qanoti", 2), ("Sirdaryo quyi oqimi", 2),
        ("Jo‘chi ulusi tarkibidagi davlat", 3)],
       "Ikkalasi Jo‘chi ulusi tarkibida.")
t.MAPN('iranafg', ['Hirot', 'Isfahon', 'Tabriz', 'Samarqand'], "1381-yilda hukmdori Malik G‘iyosiddin kalitlarini Amir Temurga topshirgan shahar xaritada qaysi raqamda?",
       "Hirot.")
