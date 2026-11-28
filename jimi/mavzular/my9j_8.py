from qlib import Topic, PLACES, REG
TOPICS = {}

# 29-mavzu. Usmoniylar imperiyasi inqiroz va islohotlar davrida
t = Topic('y9j29', 9129); TOPICS['y9j29'] = t
t.B("Fransiya Jazoirni qachon bosib oldi?", "1830-yilda", "1801-yilda", "1805-yilda", "1856-yilda", "1830-yil.")
t.B("1805-yilda Misrda qo‘zg‘olondan so‘ng kim hukmdor deb e’lon qilindi?", "Muhammad Ali", "Mahmud II", "Mustafo Rashid", "Namiq Kemal", "Muhammad Ali (keyin posho unvoni berildi).")
t.B("1826-yilda yangi qo‘shin tashkil qilish to‘g‘risida farmon imzolagan sulton kim?", "Mahmud II", "Salim III", "Abdul Aziz", "Sulaymon I", "Mahmud II.")
t.B("1826-yilda isyon ko‘targan va qirib tashlangan qo‘shin qaysi?", "yanicharlar", "sipohiylar", "mamluklar", "korsarlar", "Yanicharlar.")
t.B("Turk tilidagi birinchi gazeta qanday nomlangan?", "«Voqealar kundaligi»", "«Tasviri efkar»", "«Teatr»", "«Xaloskor»", "1832-yildan «Voqealar kundaligi».")
t.B("1838-yilgi konvensiyaga ko‘ra ingliz tovarlariga qancha boj belgilandi?", "5 foiz", "3 foiz", "10 foiz", "50 foiz", "5 foiz.")
t.B("«Tanzimat» so‘zi qanday ma’noni anglatadi?", "tartib o‘rnatish", "yangi tuzum", "uyg‘onish", "islohot", "Arab. «tanzim» – «tartib o‘rnatish».")
t.B("Tanzimat islohotlari qaysi yillarda amalga oshirilgan?", "1839–1876-yillarda", "1826–1838-yillarda", "1853–1856-yillarda", "1789–1807-yillarda", "1839–1876.")
t.B("Tanzimatni boshlab bergan memorandum muallifi kim?", "Mustafo Rashid posho", "Namiq Kemal", "Ibrohim Shinasi", "Muhammad Ali", "Mustafo Rashid posho.")
t.B("Qrim urushida Turkiya, Angliya va Fransiyaga qarshi kim urushgan?", "Rossiya", "Avstriya", "Prussiya", "Eron", "Rossiya.")
t.B("Qrim urushi yakunida qaysi shartnoma imzolandi?", "1856-yilgi Parij shartnomasi", "Turkmanchoy shartnomasi", "Guliston shartnomasi", "Vena shartnomasi", "1856-yil 30-mart, Parij tinchlik shartnomasi.")
t.B("Sevastopol necha kun himoya qilingan?", "350 kun", "100 kun", "72 kun", "30 kun", "350 kun.")
t.B("Turkiyaning chet davlatlardan qarzi qanchaga yetdi?", "2,4 mlrd frank", "5 mlrd livr", "15 mln dollar", "160 ming tuman", "2,4 mlrd frank.")
t.B("1865-yilda Istanbulda tuzilgan maxfiy tashkilot a’zolari o‘zlarini qanday atagan?", "«Yangi usmoniylar»", "«Yosh Italiya»", "«Kamolot»", "«Tanzimatchilar»", "«Yangi usmoniylar» (Yevropada – «Yosh turklar»).")
t.B("«Yosh turklar» qaysi sultonni konstitutsiya qabul qilishga majbur qilmoqchi edi?", "Abdul Aziz", "Mahmud II", "Salim III", "Abdul Hamid II", "Abdul Aziz.")
t.B("«Tasviri efkar» gazetasini kim tashkil qilgan?", "Ibrohim Shinasi", "Namiq Kemal", "Ziyobey", "No‘mon posho", "Ibrohim Shinasi.")
t.B("Asl turk pyesalari qachon «Gedik posho» teatrida paydo bo‘ldi?", "1869-yilda", "1850-yilda", "1832-yilda", "1876-yilda", "1869-yil.")
t.NAT("Mahmud II yanicharlarni qirib tashladi, yangi qo‘shin esa hali tuzilmagan edi.", "1829-yilgi rus–turk urushida Turkiya mag‘lub bo‘ldi", "Turkiya Rossiyani yengdi", "Turkiya harbiy qudrati oshdi", "yanicharlar qayta tiklandi", "1829-yilda mag‘lubiyat.")
t.NAT("1838-yilda Angliya Turkiyani savdo konvensiyasini imzolashga majbur qildi.", "turk kosibchilik sanoati arzon chet el tovarlari bilan raqobat imkonidan mahrum bo‘ldi", "turk sanoati gullab-yashnadi", "ingliz tovarlari taqiqlandi", "Turkiya eksporti oshdi", "Kosibchilik zarba yedi.")
t.NAT("Nikolay I Turkiyadagi barcha pravoslavlarga homiylik huquqini talab qilib ultimatum berdi.", "Rossiya va Turkiya o‘rtasida Qrim urushi boshlandi", "Turkiya talabni qabul qildi", "Angliya Rossiyaga qo‘shildi", "Rossiya pravoslavlardan voz kechdi", "Qrim urushi.")
t.NAT("1856-yilgi Parij shartnomasi chet elliklarga Turkiyada yer va ko‘chmas mulk olishga ruxsat berdi.", "Turkiyaning yarimmustamlakaga aylanishi uchun yo‘l ochildi", "Turkiya qudratli davlatga aylandi", "chet el kapitali chiqib ketdi", "Turkiya Yevropani bosib oldi", "Yarimmustamlakaga aylanish.")
t.TF("Tanzimat davrida Usmoniylar imperiyasidan talabalar ilk bor xorijga o‘qishga ketdi.", True, "To‘g‘ri.")
t.TF("Mahmud II chet el kapitalining kirib kelishiga qattiq qarshilik qildi.", False, "Noto‘g‘ri: u buni rag‘batlantirdi.")
t.TF4([("Sevastopol himoyasida L. N. Tolstoy qatnashgan.", True), ("«Yangi usmoniylar» tashkilotida 250 ga yaqin a’zo bo‘lgan.", True),
       ("Husnu Yusuf, Ahmad Shekib posho kabi rassomlar Parijda ta’lim olgan.", True), ("1865-yilgi «Yosh turklar» fitnasi muvaffaqiyatli bo‘lib, konstitutsiya qabul qilindi.", False)],
      "4-noto‘g‘ri: fitna tez orada fosh qilindi.")
t.MUL([("Tanzimat davrida dunyoviy maktablar va Fanlar akademiyasi tashkil etildi.", True),
       ("Turk tilida «vatan», «millat», «inqilob» kabi yangi so‘zlar paydo bo‘ldi.", True),
       ("Qrim urushida asosiy janglar Bolqonda bo‘lgani uchun urush shunday nomlangan.", False)],
      "III noto‘g‘ri: asosiy qonli janglar Qrimda bo‘lgan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Muhammad Ali Misr hukmdori bo‘ldi", "yanicharlar tugatildi", "Fransiya Jazoirni bosib oldi", "Angliya bilan savdo konvensiyasi", "Tanzimat boshlandi", "Parij tinchlik shartnomasi"],
      "1805 → 1826 → 1830 → 1838 → 1839 → 1856.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Mahmud II", "Mustafo Rashid posho", "Namiq Kemal", "Ibrohim Shinasi"],
        ["yanicharlarni tugatgan sulton", "Tanzimat memorandumi muallifi", "«Yangi usmoniylar»dan dramaturg", "«Tasviri efkar» gazetasi asoschisi", "Misr hukmdori"], 'abcd',
        "Mahmud II – yanicharlar; Mustafo Rashid – Tanzimat; Namiq Kemal – dramaturg; Shinasi – Tasviri efkar.")
t.VENN("Mahmud II islohotlari", "Tanzimat",
       [("yanicharlar tugatildi", 1), ("«Voqealar kundaligi» gazetasi", 1),
        ("1839-yilda boshlangan", 2), ("Mustafo Rashid posho memorandumi", 2),
        ("imperiyani yevropacha modernizatsiya qilishga urinish", 3)],
       "Ikkalasi ham imperiyani isloh qilishga qaratilgan.")
t.MAPMATCH('mideast', ['Jazoir', 'Qohira', 'Istanbul', 'Qrim'],
           ["1830-yilda Fransiya bosib olgan hudud", "Muhammad Ali hukmdor bo‘lgan Misr poytaxti", "Yanicharlar jasadlari Bosforga uloqtirilgan usmoniylar poytaxti", "1853–1856-yillardagi asosiy qonli janglar bo‘lgan yarimorol"],
           "1 – Jazoir; 2 – Qohira; 3 – Istanbul; 4 – Qrim.")

# 30-mavzu. G‘arb mamlakatlarining Eron va Afg‘onistonni egallash uchun urinishlari
t = Topic('y9j30', 9130); TOPICS['y9j30'] = t
t.B("1935-yilgacha Eron Yevropada qanday atalgan?", "Fors davlati", "Safaviylar davlati", "Qojar imperiyasi", "Turon", "«Fors davlati».")
t.B("Angliya va Eron o‘rtasida siyosiy va savdo shartnomasi qachon imzolangan?", "1801-yilda", "1809-yilda", "1814-yilda", "1828-yilda", "1801-yil.")
t.B("«Dastlabki kelishuv»ga ko‘ra Britaniya Eronga har yili qancha yordam puli berishi kerak edi?", "160 ming tuman", "15 million dollar", "2,4 mlrd frank", "1 million funt", "160 ming tuman.")
t.B("Birinchi rus–eron urushi qaysi yillarda bo‘lgan?", "1804–1813-yillarda", "1826–1828-yillarda", "1838–1842-yillarda", "1853–1856-yillarda", "1804–1813.")
t.B("Birinchi rus–eron urushi qaysi shartnoma bilan tugagan?", "Guliston shartnomasi", "Turkmanchoy shartnomasi", "Tilzit sulhi", "Parij shartnomasi", "1813-yil, Guliston shartnomasi.")
t.B("Ikkinchi rus–eron urushidan keyin qaysi shartnoma imzolangan?", "Turkmanchoy shartnomasi", "Guliston shartnomasi", "Parij shartnomasi", "Gandamak shartnomasi", "1828-yil, Turkmanchoy.")
t.B("Turkmanchoy shartnomasiga ko‘ra chegara asosan qaysi daryo bo‘ylab belgilandi?", "Araks", "Kura", "Amudaryo", "Dajla", "Araks daryosi.")
t.B("Birinchi rus–eron urushi qanday raqobatni boshlab bergan?", "«Katta o‘yin»", "«Qit’a qamali»", "«Yopiq eshiklar»", "«Sharqiy masala»", "«Katta o‘yin».")
t.B("1837-yilda Muhammad shoh qaysi shaharga yurish boshladi?", "Hirotga", "Kobulga", "Qandahorga", "Tabrizga", "Hirotga.")
t.B("AQSH Eron bilan «do‘stlik va savdo» shartnomasini qachon imzoladi?", "1856-yilda", "1841-yilda", "1828-yilda", "1801-yilda", "1856-yil.")
t.B("1844-yilda o‘zini Bob deb e’lon qilgan kim?", "Said Ali Muhammad", "Amir Nizom", "Fotih Ali shoh", "Do‘st Muhammad", "Said Ali Muhammad.")
t.B("«Bob» so‘zi qanday ma’noni bildiradi?", "darvoza", "imom", "adolat", "yo‘l", "«Darvoza».")
t.B("1850-yilda qaysi shahar bobiylari qo‘zg‘olon ko‘tardi?", "Zenjon", "Tabriz", "Isfahon", "Mashhad", "Zenjon.")
t.B("Shohning islohotchi birinchi vaziri kim edi?", "Amir Nizom", "Fathxon", "Mustafo Rashid", "Muhammad Ali", "Amir Nizom.")
t.B("Amir Nizom qachon o‘ldirilgan?", "1852-yilda", "1848-yilda", "1863-yilda", "1828-yilda", "1852-yil, Koshonda.")
t.B("1801-yilda taxtdan tushirilib, ko‘zlari ko‘r qilingan Afg‘oniston shohi kim?", "Zamonshoh", "Mahmudshoh", "Shuja al-Mulk", "Sherali xon", "Zamonshoh.")
t.B("Birinchi ingliz–afg‘on urushi qaysi yillarda bo‘lgan?", "1838–1842-yillarda", "1804–1813-yillarda", "1878–1880-yillarda", "1826–1828-yillarda", "1838–1842.")
t.B("Inglizlar Afg‘onistonga bostirib kirishda qaysi taxtdan ag‘darilgan shohdan foydalandi?", "Shuja al-Mulk", "Do‘st Muhammad", "Zamonshoh", "Sherali xon", "Sadozoiylardan Shuja al-Mulk.")
t.B("Do‘st Muhammad qachon vafot etgan?", "1863-yilda", "1842-yilda", "1852-yilda", "1839-yilda", "1863-yil.")
t.NAT("1807-yilda Fransiya va Rossiya o‘rtasida Tilzit sulhi imzolandi.", "Eron bilan Angliya yaqinlashib, 1809-yilda fransuz vakolatxonasi Erondan chiqarildi", "Eron Fransiya bilan ittifoq tuzdi", "Angliya Erondan chiqib ketdi", "Eron Rossiyaga qo‘shildi", "Eron–Angliya yaqinlashuvi.")
t.NAT("Ikkinchi rus–eron urushida ruslar Araksdan o‘tib, Tabrizni egalladi.", "Turkmanchoy shartnomasiga ko‘ra Yerevan va Naxichevan xonliklari Rossiyaga o‘tdi", "Eron Gruziyani qaytarib oldi", "Rossiya Kaspiydan voz kechdi", "Eron Rossiyani bosib oldi", "Yerevan va Naxichevan Rossiyaga o‘tdi.")
t.NAT("Muhammad shoh Hirotga yurish qilganda Angliya diplomatik munosabatlarni to‘xtatdi.", "shoh Afg‘onistondan qo‘shinlarini olib chiqishga majbur bo‘ldi", "Eron Hirotni egalladi", "Angliya Eronga yordam berdi", "Hirot Eronga qo‘shildi", "Qo‘shin olib chiqildi.")
t.NAT("Amir Nizom islohotlari feodallar qarshiligiga uchrab, muvaffaqiyatsiz tugadi.", "Eronda feodal tartiblar saqlanib, chet elliklarga bo‘ysundirish yengillashdi", "Eron to‘liq mustaqil bo‘ldi", "feodallar tugatildi", "Eron sanoati rivojlandi", "Feodal tartiblar saqlandi.")
t.TF("Guliston shartnomasiga ko‘ra Kaspiyda harbiy flot saqlash faqat Rossiyaning huquqi bo‘ldi.", True, "To‘g‘ri.")
t.TF("Birinchi ingliz–afg‘on urushi inglizlarning Afg‘onistonni to‘liq bosib olishi bilan tugadi.", False, "Noto‘g‘ri: qo‘zg‘olonlardan so‘ng inglizlar Afg‘onistonni tark etdi.")
t.TF4([("Bobiylar Mahdiyning yaqinda tashrif buyurishini targ‘ib qilgan.", True), ("Mozandaron qo‘zg‘olonchilari sakkiz oy qarshilik ko‘rsatdi.", True),
       ("Do‘st Muhammad Qunduz xonligidagi o‘zbeklar yordamida urushni davom ettirdi.", True), ("Inglizlar 1839-yilda Kobulga og‘ir janglar bilan kirdi.", False)],
      "4-noto‘g‘ri: deyarli jangsiz kirib keldi.")
t.MUL([("Eron chet el kapitaliga konsessiyalar berib, qarz oldi.", True),
       ("Fathxon Mahmudshoh davrida buyuk vazir bo‘lgan.", True),
       ("Afg‘onistonga yurish uchun Hindistonda 60 ming kishilik qo‘shin to‘plandi.", False)],
      "III noto‘g‘ri: 6 ming kishilik sipohiylar qo‘shini to‘plandi.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Zamonshoh taxtdan tushirildi", "Guliston shartnomasi", "Turkmanchoy shartnomasi", "Muhammad shohning Hirotga yurishi", "Bob o‘zini e’lon qildi", "Amir Nizom o‘ldirildi"],
      "1801 → 1813 → 1828 → 1837 → 1844 → 1852.")
t.MATCH("Shartnoma va kelishuvlarni mazmuni bilan moslashtiring.", ["Guliston shartnomasi", "Turkmanchoy shartnomasi", "«Dastlabki kelishuv» (1809)", "1856-yilgi AQSH–Eron shartnomasi"],
        ["Kaspiyda harbiy flot faqat Rossiyaga", "chegara Araks bo‘ylab, Yerevan va Naxichevan Rossiyaga", "Britaniya har yili 160 ming tuman to‘laydi", "do‘stlik va savdo", "Hirot Eronga o‘tdi"], 'abcd',
        "Guliston – Kaspiy floti; Turkmanchoy – Araks; Dastlabki kelishuv – 160 ming tuman; 1856 – do‘stlik va savdo.")
t.VENN("Eron (XIX asr)", "Afg‘oniston (XIX asr)",
       [("rus–eron urushlari", 1), ("bobiylar qo‘zg‘oloni", 1),
        ("Zamonshohning ag‘darilishi", 2), ("Do‘st Muhammad hukmronligi", 2),
        ("Angliyaning bosqinchilik intilishlari obyekti", 3)],
       "Ikkalasi ham Angliya va boshqa G‘arb davlatlari intilishlari obyekti bo‘lgan.")
t.MAPMATCH('iranafg', ['Tabriz', 'Hirot', 'Kobul', 'Qandahor'],
           ["Ikkinchi rus–eron urushida ruslar egallagan shahar", "1837-yilda Muhammad shoh yurish qilgan shahar", "1839-yilda inglizlar deyarli jangsiz kirgan poytaxt", "1801-yilda Fathxon va Mahmud birinchi egallagan shahar"],
           "1 – Tabriz; 2 – Hirot; 3 – Kobul; 4 – Qandahor.")

# 31-mavzu. Afrika: qul savdosi va mustamlakachilikning kuchayishi
t = Topic('y9j31', 9131); TOPICS['y9j31'] = t
t.B("Muhammad Ali dastlab qaysi korpus boshlig‘i bo‘lgan?", "alban korpusi", "yanicharlar", "mamluklar", "sipohiylar", "Turk armiyasidagi alban korpusi boshlig‘i.")
t.B("1805-yilgi qo‘zg‘olonda ag‘darilgan Misr poshosi kim?", "Xurshid", "Muhammad Ali", "Ismoil I", "Mustafo Najib", "Xurshid posho.")
t.B("Muhammad Ali nashr ettirgan birinchi arab gazetasi qaysi?", "«Al-Vakayi al-Misr»", "«Tasviri efkar»", "«Voqealar kundaligi»", "«Xaloskor»", "«Al-Vakayi al-Misr» («Misr voqealari»).")
t.B("Suvaysh kanalini qazish ishlari qachon boshlangan?", "1859-yilda", "1869-yilda", "1820-yilda", "1875-yilda", "1859-yil, o‘n yilda tugallandi.")
t.B("Sudan Muhammad Ali qo‘shinlari tomonidan qachon zabt etilgan?", "1820–1822-yillarda", "1805-yilda", "1839-yilda", "1859-yilda", "1820–1822.")
t.B("1839-yilda Muhammad Ali ixtiyoriga qancha qul jo‘natilgan?", "qariyb 200 ming", "40 ming", "9–10 ming", "1 million", "Qariyb 200 ming.")
t.B("Yusuf Qaramoniy Liviyada qaysi yillarda hukmronlik qilgan?", "1795–1832-yillarda", "1832–1835-yillarda", "1805–1849-yillarda", "1757–1790-yillarda", "1795–1832.")
t.B("Qoramoniylar sulolasini hokimiyatdan ag‘dargan usmoniy vakil kim?", "Mustafo Najib posho", "Muhammad Ali", "Abdulqodir", "Muhammad as-Senusiy", "Mustafo Najib posho.")
t.B("Senusiyya birodarligiga kim asos solgan?", "Muhammad ben Ali as-Senusiy", "Abdulqodir", "Yusuf Qaramoniy", "Muhammad Ali", "Jazoirlik Muhammad ben Ali as-Senusiy.")
t.B("Fransiya Jazoirga ochiq harbiy intervensiyani qachon boshladi?", "1830-yilda", "1832-yilda", "1844-yilda", "1848-yilda", "1830-yil yozi.")
t.B("1832-yildan Jazoirda chet elliklarga qarshi kurashga kim boshchilik qildi?", "Abdulqodir", "Muhammad Ali", "Xayriddin Barbarossa", "Mulay Ismoil", "Abdulqodir.")
t.B("Fransuzlar Jazoir shahrini qachon egalladi?", "1844-yilda", "1830-yilda", "1834-yilda", "1851-yilda", "1844-yil.")
t.B("Buyuk Britaniyada qul savdosi yuridik jihatdan qachon taqiqlangan?", "1807-yilda", "1808-yilda", "1848-yilda", "1865-yilda", "1807-yil.")
t.B("Fransiyada qul savdosi qachon taqiqlangan?", "1848-yilda", "1807-yilda", "1808-yilda", "1830-yilda", "1848-yil.")
t.B("Yevropaliklar to‘rt asr ichida Amerikaga qancha qul olib kelgan?", "15–16 million", "60–70 million", "100 million", "1 million", "15–16 million.")
t.B("1650–1850-yillarda Afrika aholisi qancha bo‘lib, o‘zgarmay turgan?", "100 mln", "300 mln", "15 mln", "1 mlrd", "100 mln kishi.")
t.B("Liberiya ozod davlati qachon tuzilgan?", "1847-yilda", "1787-yilda", "1807-yilda", "1870-yilda", "1847-yil.")
t.B("Odamlarning irqlarga bo‘linishi va bir irqning ustunligini tasdiqlovchi mafkura nima?", "rasizm", "abolitsionizm", "individualizm", "intervensiya", "Rasizm (irqchilik).")
t.NAT("Muhammad Ali flot va armiyani Yevropa andozasida isloh qilib, zavodlar qurdirdi.", "Misr Sharqning rivojlangan va kuchli davlatlari qatoriga chiqdi", "Misr Usmoniylarga to‘liq bo‘ysundi", "Misr mustamlakaga aylandi", "islohotlar bekor qilindi", "Misr kuchli davlat bo‘ldi.")
t.NAT("Suvaysh kanali ochildi va uning qurilishi uchun Yevropadan qarz olindi.", "Angliya va Fransiya Misr uchun kurashib, Misrning ularga qaramligi kuchaydi", "Misr qarzlardan xalos bo‘ldi", "kanal yopildi", "Misr Yevropani nazorat qildi", "Qaramlik kuchaydi.")
t.NAT("Turk-Misr qo‘shinlari Sudanni zabt etdi.", "Sudanda qul savdosi keskin rivojlanib, eng «foydali» hunarga aylandi", "Sudanda qullik bekor qilindi", "Sudan sanoati rivojlandi", "Sudan Misrni bosib oldi", "Qul savdosi rivojlandi.")
t.NAT("Qul savdosi to‘rt asr davomida davom etdi.", "Afrika aholisi o‘smadi, hunarmandchilik va davlatchilik rivoji buzildi", "Afrika boyidi", "Afrika aholisi ikki barobar ko‘paydi", "Afrika davlatlari kuchaydi", "Afrika rivoji to‘xtadi.")
t.TF("Qohira hukumati faqat XIX asr 70-yillarida qul savdosini taqiqlashga majbur bo‘ldi.", True, "To‘g‘ri.")
t.TF("Qul savdosi Liverpul, Nant, Amsterdam kabi shaharlarning rivojiga hech qanday ta’sir qilmagan.", False, "Noto‘g‘ri: ularning gullab-yashnashi qul savdosi bilan bog‘liq edi.")
t.TF4([("Liberiya va Efiopiya o‘z mustaqilligini saqlab qolgan.", True), ("1834-yilda fransuzlar Abdulqodir bilan yarashish bitimini imzoladi.", True),
       ("Inglizlar Viktoriya ko‘lini kashf qildi.", True), ("AQSHda qulchilik 1808-yilda amalda butunlay yo‘qoldi.", False)],
      "4-noto‘g‘ri: amalda qulchilik fuqarolar urushigacha saqlanib qoldi.")
t.MUL([("Abolitsionistlar qulchilikni oqlayotgan cherkovni ham tanqid qildi.", True),
       ("Benin va Kongo davlatlari qul savdosi oqibatida tarqalib ketdi.", True),
       ("Abdulqodir mag‘lubiyatidan keyin ham Jazoir mustaqil davlat bo‘lib qoldi.", False)],
      "III noto‘g‘ri: Ikkinchi respublika yillarida (1848–1851) Jazoir Fransiya milliy hududining tarkibiy qismi deb e’lon qilingan.")
t.CHR("Voqealarni xronologik ketma-ketlikda joylashtiring.", ["Muhammad Ali Misr poshosi bo‘ldi", "Britaniyada qul savdosi taqiqlandi", "Sudan zabt etildi", "Fransiya Jazoirga bostirib kirdi", "Jazoir shahri egallandi", "Suvaysh kanali qazila boshladi"],
      "1805 → 1807 → 1820 → 1830 → 1844 → 1859.")
t.MATCH("Qul savdosi taqiqlangan yillarni davlatlar bilan moslashtiring.", ["Buyuk Britaniya", "AQSH", "Fransiya", "Misr (Qohira hukumati)"],
        ["1807-yil", "1808-yil", "1848-yil", "XIX asr 70-yillari", "1650-yil"], 'abcd',
        "Britaniya – 1807; AQSH – 1808; Fransiya – 1848; Misr – 1870-yillar.")
t.VENN("Muhammad Ali (Misr)", "Abdulqodir (Jazoir)",
       [("alban korpusi boshlig‘i", 1), ("Sudanni zabt etdi", 1),
        ("fransuzlarga qarshi kurash rahbari", 2), ("1844-yilda mag‘lub bo‘ldi", 2),
        ("davlatida markaziy hokimiyatni mustahkamlashga intildi", 3)],
       "Abdulqodir Muhammad Ali islohotlaridan ilhomlanib, markaziy hokimiyatni mustahkamlagan.")
t.MAPMATCH('world', ['Liverpul', 'Suvaysh kanali', 'Sudan', 'Liberiya'],
           ["Qul savdosi bilan gullab-yashnagan ingliz port shahri", "1859–1869-yillarda qazilgan, O‘rtayer va Qizil dengizni bog‘lovchi kanal", "1820–1822-yillarda Muhammad Ali zabt etgan, qul savdosi avj olgan hudud", "1847-yilda tuzilgan, mustaqilligini saqlab qolgan ozod davlat"],
           "1 – Liverpul; 2 – Suvaysh kanali; 3 – Sudan; 4 – Liberiya.")
