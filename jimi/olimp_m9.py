"""Olimpiada mashq variantlari – 9-sinf (viloyat bosqichi qolipida).
Har savol: (matn, [TO‘G‘RI, xato, xato, xato]) – variantlar olimp.py da aralashtiriladi.
Rasm: ('venn', 'I nomi', 'II nomi') yoki ('map', hudud, uzunlik, kenglik) – yulduzcha bilan.
"""

V = []

# ===================== 9-sinf · Mashq varianti 1 =====================
V.append(('ol9v2', 9, '9-sinf · Mashq varianti 1', [
    ("Arablar va Xitoy (Tan sulolasi) qo‘shinlari o‘rtasidagi Talas jangi qaysi yili bo‘lib o‘tgan?",
     ["751-yilda", "712-yilda", "874-yilda", "999-yilda"]),
    ("Somoniylar davlatining poytaxti qaysi shahar bo‘lgan?",
     ["Buxoro", "Samarqand", "Marv", "Urganch"]),
    ("«Al-Qonun fi-t-tibb» («Tib qonunlari») asarining muallifi kim?",
     ["Abu Ali ibn Sino", "Abu Rayhon Beruniy", "Abu Nasr Forobiy", "Muhammad Xorazmiy"]),
    ("Amir Temur qaysi yili Balx qurultoyida oliy hukmdor deb e’lon qilingan?",
     ["1370-yilda", "1336-yilda", "1360-yilda", "1405-yilda"]),
    ("1402-yilgi Anqara jangida Amir Temur kimning qo‘shinini tor-mor etgan?",
     ["Usmonli sulton Boyazid I", "Oltin O‘rda xoni To‘xtamish", "Usmonli sulton Murod I", "Misr sultoni Barquq"]),
    ("Miloddan avvalgi 329–327-yillarda Sug‘diyonada kimga qarshi Spitamen boshchiligida qo‘zg‘olon ko‘tarilgan?",
     ["Makedoniyalik Aleksandr", "Doro I", "Kir II", "Salavk I"]),
    ("1066-yilgi Gastings jangida g‘alaba qozonib, Angliya qiroli bo‘lgan shaxs kim?",
     ["Normandiya gersogi Vilgelm", "Daniya qiroli Kanut", "Garold II", "Buyuk Alfred"]),
    ("Xristofor Kolumb Amerika qit’asiga qaysi yili yetib kelgan?",
     ["1492-yilda", "1498-yilda", "1519-yilda", "1453-yilda"]),
    ("Konstantinopol usmonli turklar tomonidan qaysi yili egallangan?",
     ["1453-yilda", "1402-yilda", "1492-yilda", "1517-yilda"]),
    ("Mirzo Ulug‘bek rasadxonasi qaysi shaharda qurilgan?",
     ["Samarqand", "Buxoro", "Hirot", "Shahrisabz"]),
    # ---- 11–25: 2,4 ball ----
    ("1218-yilda mo‘g‘ul savdo karvonini qirib tashlagan O‘tror hokimi kim edi?",
     ["G‘oyirxon (Inolchiq)", "Temur Malik", "Jaloliddin Manguberdi", "Tog‘ayxon"]),
    ("Jaloliddin Manguberdi Chingizxon qo‘shinlari bilan 1221-yildagi hal qiluvchi jangni qaysi daryo bo‘yida olib borgan?",
     ["Sind (Hind) daryosi", "Amudaryo", "Sirdaryo", "Zarafshon daryosi"]),
    ("1271-yilda Chig‘atoy ulusida pul islohotini o‘tkazgan shaxs kim?",
     ["Mas’udbek", "Mahmud Yalavoch", "To‘g‘luq Temur", "Amir Qazag‘on"]),
    ("Muhammad Shayboniyxon qaysi jangda halok bo‘lgan?",
     ["1510-yilda Marv yaqinidagi jangda", "1512-yilda G‘ijduvon jangida", "1501-yilda Saripul jangida", "1512-yilda Ko‘li Malik jangida"]),
    ("Yuz yillik urush (1337–1453) qaysi davlatlar o‘rtasida bo‘lgan?",
     ["Angliya va Fransiya", "Ispaniya va Portugaliya", "Germaniya va Italiya", "Fransiya va Ispaniya"]),
    ("Asarlarni mualliflari bilan moslashtiring.\n"
     "1. Muhammad Xorazmiy; 2. Abu Rayhon Beruniy; 3. Abu Nasr Forobiy.\n"
     "a) «Fozil odamlar shahri»; b) «Al-jabr val-muqobala»; c) «Qadimgi xalqlardan qolgan yodgorliklar».",
     ["1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-c, 2-a, 3-b", "1-b, 2-a, 3-c"]),
    ("1517-yilda Vittenbergda katolik cherkovining indulgensiya savdosiga qarshi 95 tezisini e’lon qilgan shaxs kim?",
     ["Martin Lyuter", "Jan Kalvin", "Tomas Myunser", "Erazm Rotterdamskiy"]),
    ("XVII asrda Angliyada «lord-protektor» unvonini olgan shaxs kim?",
     ["Oliver Kromvel", "Karl I", "Jon Lilbern", "Vilgelm Oranskiy"]),
    ("1040-yilgi Dandanakon jangining natijasi qanday bo‘lgan?",
     ["saljuqiylar G‘aznaviylar qo‘shinini tor-mor etdi", "G‘aznaviylar saljuqiylarni Xurosondan quvib chiqardi",
      "Qoraxoniylar Buxoroni egalladi", "Xorazmshohlar mustaqillikka erishdi"]),
    ("999-yilda Buxoroni egallab, Somoniylar davlatiga barham bergan davlat qaysi?",
     ["Qoraxoniylar", "G‘aznaviylar", "Saljuqiylar", "Xorazmshohlar"]),
    ("«Qutadg‘u bilig» asarining muallifi kim?",
     ["Yusuf Xos Hojib", "Mahmud Koshg‘ariy", "Ahmad Yugnakiy", "Narshaxiy"]),
    ("Yaponiyada 1192-yilda syogun unvonini olib, harbiy hukumat (syogunat) o‘rnatgan shaxs kim?",
     ["Minamoto Yoritomo", "Tokugava Iyeyasu", "Oda Nobunaga", "Toyotomi Xideyosi"]),
    ("1526-yilgi Panipat jangida Zahiriddin Muhammad Bobur kimning qo‘shinini yenggan?",
     ["Ibrohim Lodiy", "Rano Sango", "Shershoh Suriy", "Humoyun"]),
    ("«Davlat – hukmdor – ma’lumot» mos berilgan javobni toping.",
     ["Fransiya – Lyudovik XIV – «Davlat – bu men» iborasi unga nisbat beriladi",
      "Angliya – Yelizaveta I – Gastings jangida g‘alaba qozondi",
      "Rossiya – Pyotr I – «Muz ustidagi jang»da nemis ritsarlarini yengdi",
      "Ispaniya – Filipp II – Amerikani kashf etgan ekspeditsiyaga boshchilik qildi"]),
    ("Amir Temur 1395-yilda Oltin O‘rda xoni To‘xtamish ustidan qaysi daryo bo‘yida hal qiluvchi g‘alaba qozongan?",
     ["Terek daryosi", "Volga daryosi", "Sirdaryo", "Don daryosi"]),
    # ---- 26–40: 3,4 ball ----
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Dandanakon jangi bo‘lib o‘tdi;\n2. Talas jangi bo‘lib o‘tdi;\n"
     "3. Chingizxon Buxoroni egalladi;\n4. Qoraxoniylar Buxoroni egalladi.",
     ["2, 4, 1, 3", "2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Mirzo Ulug‘bek «Ziji jadidi Ko‘ragoniy» asarini yaratgan.\n"
     "2. Mirzo Ulug‘bek 1449-yilda o‘g‘li Abdullatif buyrug‘i bilan o‘ldirilgan.\n"
     "3. Ulug‘bek rasadxonasi Hirot shahrida qurilgan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Quyidagilardan qaysilari Italiya Uyg‘onish davri rassomlari hisoblanadi?\n"
     "1. Leonardo da Vinchi; 2. Rafael Santi; 3. Mikelanjelo Buonarroti; 4. Rembrandt; 5. Diego Velaskes; 6. Piter Paul Rubens.",
     ["1, 2, 3", "1, 4, 5", "2, 5, 6", "3, 4, 6"]),
    ("Sulolalarni ularning poytaxtlari bilan moslashtiring.\n"
     "1. Somoniylar; 2. G‘aznaviylar; 3. Anushteginiylar (Xorazmshohlar).\n"
     "a) G‘azna; b) Buxoro; c) Gurganj (Urganch); d) Marv.",
     ["1-b, 2-a, 3-c", "1-a, 2-b, 3-c", "1-b, 2-d, 3-c", "1-d, 2-a, 3-b"]),
    ("«Davlat – hukmdor – ma’lumot» mos berilgan javobni toping.",
     ["Vizantiya – Yustinian I – Rim huquqi to‘plami (kodeksi) tuzildi",
      "Franklar davlati – Xlodvig – 800-yilda Rimda imperator deb e’lon qilindi",
      "Angliya – Ioann Yersiz – Gastings jangida g‘alaba qozondi",
      "Germaniya – Otton I – Konstantinopolni egalladi"]),
    ("Mo‘g‘ullar bosqini davridagi voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Buxoro egallandi;\n2. Sind daryosi bo‘yidagi jang bo‘ldi;\n"
     "3. O‘tror qamali boshlandi;\n4. Urganch suvga bostirildi.",
     ["3, 1, 4, 2", "3, 4, 1, 2", "1, 3, 4, 2", "3, 1, 2, 4"]),
    ("Temuriylar davri madaniyati namoyandalarini ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Alisher Navoiy; 2. Kamoliddin Behzod; 3. Abdurazzoq Samarqandiy; 4. Mirxond.\n"
     "a) mashhur musavvir, miniatura ustasi; b) «Ravzat us-safo» asari muallifi;\n"
     "c) «Xamsa» muallifi; d) «Matla’i sa’dayn va majma’i bahrayn» asari muallifi.",
     ["1-c, 2-a, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-a, 2-c, 3-b, 4-d", "1-c, 2-a, 3-b, 4-d"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Birinchi salib yurishi 1204-yilda boshlangan.\n"
     "2. To‘rtinchi salib yurishi qatnashchilari Konstantinopolni egallagan.\n"
     "3. Salohiddin 1187-yilda Quddusni salibchilardan qaytarib olgan.",
     ["noto‘g‘ri, to‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, noto‘g‘ri", "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri"]),
    ("Xitoy sulolalarini ularning asoschilari bilan moslashtiring.\n"
     "1. Yuan; 2. Min; 3. Tan.\n"
     "a) Chju Yuanchjan; b) Xubilay; c) Li Yuan; d) Chingizxon.",
     ["1-b, 2-a, 3-c", "1-d, 2-a, 3-c", "1-b, 2-c, 3-a", "1-a, 2-b, 3-d"]),
    ("Shayboniylar davriga oid to‘g‘ri ma’lumotni belgilang.",
     ["1512-yilgi G‘ijduvon jangida Ubaydullaxon Najmi Soniy qo‘shinini tor-mor etdi",
      "Abdullaxon II poytaxtni Buxorodan Samarqandga ko‘chirdi",
      "Ko‘chkunchixon Panipat jangida Bobur bilan jang qildi",
      "Shayboniyxon 1500-yilda Hirotni egalladi"]),
    ("Qo‘zg‘olonlarni ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Muqanna qo‘zg‘oloni; 2. Rofe ibn Lays qo‘zg‘oloni; 3. Mahmud Torobiy qo‘zg‘oloni.\n"
     "a) 1238-yilda Buxoro yaqinida mo‘g‘ullarga qarshi boshlangan;\n"
     "b) VIII asrning 70–80-yillarida bo‘lib, qatnashchilari «oq kiyimlilar» deb atalgan;\n"
     "c) 806-yilda Samarqandda boshlangan.",
     ["1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-a, 2-c, 3-b", "1-b, 2-a, 3-c"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) Buxoroda maqbarasi saqlanib qolgan;\n"
     "b) Hindistonga ko‘plab harbiy yurishlar qilgan;\n"
     "c) Firdavsiy «Shohnoma»ni unga taqdim etgan;\n"
     "d) 900-yilda Amr ibn Laysni yengib, Xurosonni egallagan;\n"
     "e) Xuroson uning davlati tarkibida bo‘lgan.",
     ["I-a,d; II-b,c; III-e", "I-a,b; II-c,d; III-e", "I-a,d; II-b,e; III-c", "I-c,d; II-a,b; III-e"],
     ('venn', 'Ismoil Somoniy', 'Mahmud G‘aznaviy')),
    ("Voqea va uning natijasi to‘g‘ri berilgan qatorlarni aniqlang.\n"
     "1. Kulikovo jangi (1380) → Dmitriy Ivanovich Mamay qo‘shinini yengdi;\n"
     "2. «Muz ustidagi jang» (1242) → Aleksandr Nevskiy nemis ritsarlarini yengdi;\n"
     "3. Kresi jangi (1346) → ingliz qo‘shini mag‘lubiyatga uchradi;\n"
     "4. Puate jangi (732) → Karl Martell arablar yurishini to‘xtatdi.",
     ["1, 2, 4", "1, 3", "2, 3, 4", "1, 2, 3"]),
    ("Amerika xalqlarini ularga oid ma’lumotlar bilan moslashtiring.\n"
     "1. Asteklar; 2. Inklar; 3. Mayyalar.\n"
     "a) poytaxti Tenochtitlan bo‘lgan; b) poytaxti Kusko bo‘lgan; c) Yukatan yarimorolida shahar-davlatlar tuzgan.",
     ["1-a, 2-b, 3-c", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a", "1-a, 2-c, 3-b"]),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1492-yilda Granada amirligi qulab, Rekonkista yakunlandi",
      "1066-yilda normanlar tomonidan bosib olingan",
      "Yuz yillik urushda Janna d’Ark uning qo‘shinlariga boshchilik qilgan",
      "1526-yilda Mohach jangida usmonlilardan mag‘lub bo‘lgan"],
     ('map', 'europe', -3.7, 40.4)),
]))

# ===================== 9-sinf · Mashq varianti 2 =====================
V.append(('ol9v3', 9, '9-sinf · Mashq varianti 2', [
    ("Muqanna boshchiligidagi «oq kiyimlilar» qo‘zg‘oloni qaysi asrda bo‘lgan?",
     ["VIII asrda", "VII asrda", "IX asrda", "X asrda"]),
    ("«Devonu lug‘otit turk» asarining muallifi kim?",
     ["Mahmud Koshg‘ariy", "Yusuf Xos Hojib", "Ahmad Yugnakiy", "Alisher Navoiy"]),
    ("Muhammad Xorazmiy Bag‘doddagi qaysi ilmiy markazda faoliyat yuritgan?",
     ["Bayt ul-hikma", "Nizomiya madrasasi", "Al-Azhar", "Ulug‘bek madrasasi"]),
    ("Amir Temur qayerda tug‘ilgan?",
     ["Kesh yaqinidagi Xo‘ja Ilg‘or qishlog‘ida", "Samarqandda", "Buxoroda", "Termizda"]),
    ("Amir Temur 1405-yilda Xitoyga yurish chog‘ida qaysi shaharda vafot etgan?",
     ["O‘tror", "Samarqand", "Toshkent", "Sayram"]),
    ("Buyuk ipak yo‘li qachon vujudga kelgan?",
     ["mil. avv. II asrda", "mil. avv. VI asrda", "milodiy III asrda", "milodiy VII asrda"]),
    ("Franklar qiroli Karl qaysi yili Rimda imperator deb e’lon qilingan?",
     ["800-yilda", "732-yilda", "843-yilda", "962-yilda"]),
    ("843-yilgi Verden shartnomasining natijasi nima bo‘lgan?",
     ["Karl imperiyasi uch qismga bo‘lindi", "Angliya va Fransiya o‘rtasida sulh tuzildi",
      "Muqaddas Rim imperiyasi tashkil topdi", "Franklar arablar bilan ittifoq tuzdi"]),
    ("Angliyada «Erkinlikning buyuk xartiyasi» qaysi yili imzolangan?",
     ["1215-yilda", "1066-yilda", "1265-yilda", "1337-yilda"]),
    ("Yevropada kitob bosishni ixtiro qilgan shaxs kim?",
     ["Iogann Gutenberg", "Nikolay Kopernik", "Galileo Galiley", "Erazm Rotterdamskiy"]),
    # ---- 11–25: 2,4 ball ----
    ("Narshaxiy ma’lumotiga ko‘ra Somoniylar davrida markaziy boshqaruvda nechta devon bo‘lgan?",
     ["10 ta", "5 ta", "7 ta", "12 ta"]),
    ("Mahmud G‘aznaviyga «Shohnoma» dostonini taqdim etgan shoir kim?",
     ["Firdavsiy", "Unsuriy", "Rudakiy", "Umar Xayyom"]),
    ("1141-yilgi Qatvon jangida Sulton Sanjar kimlardan mag‘lub bo‘lgan?",
     ["qoraxitoylardan", "o‘g‘uzlardan", "xorazmshohlardan", "g‘aznaviylardan"]),
    ("Shohrux Mirzo davrida Temuriylar davlatining poytaxti qaysi shahar bo‘lgan?",
     ["Hirot", "Samarqand", "Shahrisabz", "Balx"]),
    ("«Mehmonnomai Buxoro» asarining muallifi kim?",
     ["Fazlulloh ibn Ro‘zbehon", "Muhammad Solih", "Kamoliddin Binoiy", "Hofiz Tanish Buxoriy"]),
    ("Konstantinopoldagi Avliyo Sofiya ibodatxonasi qaysi imperator davrida qurilgan?",
     ["Yustinian I", "Konstantin I", "Feodosiy I", "Lev III"]),
    ("732-yilgi Puate jangida arablarni to‘xtatgan franklar sarkardasi kim?",
     ["Karl Martell", "Pipin Qisqa", "Buyuk Karl", "Xlodvig"]),
    ("Janna d’Ark qaysi shahar qamalini bartaraf etib, «Orlean qizi» nomini olgan?",
     ["Orlean", "Parij", "Ruan", "Kale"]),
    ("Angliyada cherkovni Rim papasidan ajratib, qirolni cherkov boshlig‘i deb e’lon qilgan hukmdor kim?",
     ["Genrix VIII", "Yelizaveta I", "Karl I", "Yakov I"]),
    ("Sayyohlarni ularning kashfiyotlari bilan moslashtiring.\n"
     "1. Vasko da Gama; 2. Fernan Magellan; 3. Bartolomeu Dias.\n"
     "a) Yaxshi Umid burnini aylanib o‘tdi; b) Yevropadan Hindistonga dengiz yo‘lini ochdi;\n"
     "c) dunyo bo‘ylab birinchi sayohatga rahbarlik qildi.",
     ["1-b, 2-c, 3-a", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"]),
    ("Chig‘atoy ulusida «kebeki» deb ataluvchi tangalar qaysi xon islohoti natijasida zarb etilgan?",
     ["Kebekxon", "Tarmashirinxon", "Qozonxon", "Duvaxon"]),
    ("Amir Temur Hindistonga yurish qilib, Dehlini qaysi yili egallagan?",
     ["1398-yilda", "1391-yilda", "1402-yilda", "1388-yilda"]),
    ("Turk xoqonligi qaysi yili tashkil topgan?",
     ["552-yilda", "603-yilda", "744-yilda", "840-yilda"]),
    ("Yaponiyada 1603-yilda syogunatga asos solgan shaxs kim?",
     ["Tokugava Iyeyasu", "Minamoto Yoritomo", "Oda Nobunaga", "Ashikaga Takauji"]),
    ("1526-yilgi Mohach jangida Usmonlilar qaysi davlat qo‘shinini tor-mor etgan?",
     ["Vengriya", "Polsha", "Avstriya", "Serbiya"]),
    # ---- 26–40: 3,4 ball ----
    ("Olimlarni ularning asarlari bilan moslashtiring.\n"
     "1. Abu Ali ibn Sino; 2. Ahmad Farg‘oniy; 3. Abu Rayhon Beruniy; 4. Mahmud Koshg‘ariy.\n"
     "a) «Samoviy harakatlar va ilmi nujum jome’i kitobi»; b) «Devonu lug‘otit turk»;\n"
     "c) «Al-Qonun fi-t-tibb»; d) «Hindiston».",
     ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-d, 3-a, 4-b", "1-c, 2-a, 3-b, 4-d"]),
    ("Voqealarni xronologik ketma-ketlikda joylashtiring.\n"
     "1. Angliyada «Erkinlikning buyuk xartiyasi» imzolandi;\n2. Konstantinopol usmonlilar tomonidan egallandi;\n"
     "3. Verden shartnomasi tuzildi;\n4. Gastings jangi bo‘ldi.",
     ["3, 4, 1, 2", "3, 1, 4, 2", "4, 3, 1, 2", "3, 4, 2, 1"]),
    ("Quyidagilardan qaysilari Amir Temur davrida bunyod etilgan?\n"
     "1. Shahrisabzdagi Oqsaroy; 2. Samarqanddagi Bibixonim masjidi; 3. Ulug‘bek rasadxonasi;\n"
     "4. Turkistondagi Ahmad Yassaviy maqbarasi; 5. Buxorodagi Mir Arab madrasasi; 6. Ismoil Somoniy maqbarasi.",
     ["1, 2, 4", "1, 3, 5", "2, 4, 6", "3, 5, 6"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Ismoil Somoniy 900-yilda Amr ibn Lays qo‘shinini yengdi.\n"
     "2. Somoniylar saroyida shoir Rudakiy ijod qilgan.\n"
     "3. Somoniylar davlatiga 1040-yilda saljuqiylar barham bergan.",
     ["to‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, noto‘g‘ri", "to‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Chingizxon o‘g‘illarini ularga ajratilgan yerlar bilan moslashtiring.\n"
     "1. Jo‘chi; 2. Chig‘atoy; 3. To‘li.\n"
     "a) Mo‘g‘ulistonning asosiy yerlari; b) Movarounnahr va Yettisuv; c) Dashti Qipchoq va Xorazmning shimoliy qismi.",
     ["1-c, 2-b, 3-a", "1-b, 2-c, 3-a", "1-a, 2-b, 3-c", "1-c, 2-a, 3-b"]),
    ("Voqea va uning natijasi to‘g‘ri berilgan qatorlarni aniqlang.\n"
     "1. Mansikert jangi (1071) → saljuqiylar Vizantiya qo‘shinini yengdi;\n"
     "2. Kosovo jangi (1389) → Serbiya usmonlilarga qaram bo‘lib qoldi;\n"
     "3. Anqara jangi (1402) → Boyazid I Amir Temurni asir oldi;\n"
     "4. Nikopol jangi (1396) → salibchilar usmonlilar ustidan g‘alaba qozondi.",
     ["1, 2", "2, 3", "1, 4", "3, 4"]),
    ("Hindiston tarixiga oid to‘g‘ri ma’lumotni belgilang.",
     ["Akbarshoh «Din-i ilohiy» ta’limotini joriy etishga harakat qilgan",
      "Humoyun Panipat jangida Ibrohim Lodiyni yengdi",
      "Shoh Jahon Dehli sultonligiga asos solgan",
      "Zahiriddin Muhammad Bobur Agrada Toj Mahalni qurdirgan"]),
    ("Asarlarni mualliflari bilan moslashtiring.\n"
     "1. Dante Aligyeri; 2. Franchesko Petrarka; 3. Jovanni Bokkachcho; 4. Migel de Servantes.\n"
     "a) «Dekameron»; b) «Ilohiy komediya»; c) «Don Kixot»; d) Laura sharafiga yozilgan sonetlar.",
     ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-a, 3-d, 4-c", "1-b, 2-d, 3-c, 4-a"]),
    ("«Davlat – hukmdor – ma’lumot» mos berilgan javobni toping.",
     ["Prussiya – Fridrix II – Avstriyadan Sileziyani tortib oldi",
      "Rossiya – Pyotr I – Poltava jangida turklarni yengdi",
      "Angliya – Oliver Kromvel – qirol unvonini qabul qildi",
      "Fransiya – Lyudovik XIV – Yuz yillik urushda g‘alaba qozondi"]),
    ("VI asrning 60-yillarida Eftaliylar davlatiga qaysi davlatlar ittifoqi barham bergan?",
     ["Turk xoqonligi va Sosoniylar", "Arab xalifaligi va Vizantiya", "Kushonlar va Xitoy", "Qoraxoniylar va G‘aznaviylar"]),
    ("Temuriylarni ularning hukmronlik davrlari bilan moslashtiring.\n"
     "1. Xalil Sulton; 2. Shohrux; 3. Ulug‘bek; 4. Abu Sa’id.\n"
     "a) 1447–1449-yillarda Temuriylar davlatining oliy hukmdori; b) 1405–1409-yillarda Samarqandda hukmronlik qildi;\n"
     "c) 1409–1447-yillarda Hirotdan turib davlatni boshqardi; d) 1451–1469-yillarda hukmronlik qilgan.",
     ["1-b, 2-c, 3-a, 4-d", "1-c, 2-b, 3-a, 4-d", "1-b, 2-a, 3-c, 4-d", "1-b, 2-c, 3-d, 4-a"]),
    ("Quyidagi ma’lumotlarni tahlil qilib, Eyler–Venn diagrammasiga mos keladigan javobni toping.\n"
     "a) 1370-yilda Balxda oliy hukmdor deb e’lon qilingan;\n"
     "b) Samarqandda rasadxona qurdirgan;\n"
     "c) «Ko‘ragoniy» unvoniga ega bo‘lgan;\n"
     "d) Anqara jangida g‘alaba qozongan;\n"
     "e) «Ziji jadidi Ko‘ragoniy» asari muallifi.",
     ["I-a,d; II-b,e; III-c", "I-a,b; II-d,e; III-c", "I-a,d; II-c,e; III-b", "I-d,e; II-a,b; III-c"],
     ('venn', 'Amir Temur', 'Mirzo Ulug‘bek')),
    ("Quyidagilardan qaysilari Buyuk Karl faoliyatiga oid?\n"
     "1. Puate jangida arablarni yengdi; 2. 800-yilda Rimda imperator toji kiydi; 3. Verden shartnomasini imzoladi;\n"
     "4. Sakslarga qarshi uzoq urushlar olib bordi; 5. Uning davridagi madaniy yuksalish «Karolinglar uyg‘onishi» deb ataladi; 6. Gastings jangida qatnashdi.",
     ["2, 4, 5", "1, 2, 3", "3, 5, 6", "1, 4, 6"]),
    ("Har bir ma’lumotning to‘g‘ri yoki noto‘g‘ri ekanligini aniqlang.\n"
     "1. Inklar davlatining poytaxti Kusko bo‘lgan.\n"
     "2. Inklar g‘ildirakdan keng foydalangan.\n"
     "3. Ispan konkistadori Fransisko Pisarro inklar davlatini bosib olgan.",
     ["to‘g‘ri, noto‘g‘ri, to‘g‘ri", "to‘g‘ri, to‘g‘ri, noto‘g‘ri", "noto‘g‘ri, noto‘g‘ri, to‘g‘ri", "noto‘g‘ri, to‘g‘ri, to‘g‘ri"]),
    ("Xaritada yulduzcha bilan belgilangan davlat tarixiga oid to‘g‘ri ma’lumotni toping.",
     ["1215-yilda qirol «Erkinlikning buyuk xartiyasi»ni imzolashga majbur bo‘lgan",
      "1492-yilda Granada amirligini egallab, Rekonkistani yakunlagan",
      "1526-yilda Mohach jangida usmonlilardan mag‘lub bo‘lgan",
      "1389-yilda Kosovo maydonida turklar bilan jang qilgan"],
     ('map', 'europe', -1.5, 52.3)),
]))
