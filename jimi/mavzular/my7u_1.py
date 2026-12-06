from qlib import Topic, PLACES, REG
TOPICS = {}

# 1-mavzu
t = Topic('y7u1', 7101); TOPICS['y7u1'] = t
t.B("Qadimgi Turon hududlarida azaldan qaysi xalqlarning ajdodlari yashab kelgan?", "o‘zbek, tojik, qirg‘iz, qozoq, qoraqalpoq va turkmanlar", "arablar va forslar", "yunonlar va rimliklar", "mo‘g‘ullar va xitoyliklar", "O‘zbek, tojik, qirg‘iz, qozoq, qoraqalpoq va turkmanlar.")
t.B("Darslikda Vatanimizning qaysi davr tarixi o‘rganiladi?", "IV asrdan XIII asr boshlarigacha", "mil. avv. VI asrdan IV asrgacha", "XIV–XVI asrlar", "XVIII–XIX asrlar", "IV asrdan XIII asr boshlarigacha.")
t.B("«O‘rta asrlar» tushunchasi tarix faniga kimlar tomonidan olib kirilgan?", "italyan tarixchilari", "arab tarixchilari", "yunon faylasuflari", "xitoy solnomachilari", "Italyan tarixchilari.")
t.B("Yevropada o‘rta asrlarning boshlanishi qaysi voqea bilan bog‘lanadi?", "Rim imperiyasining qulashi (476-y.)", "Arab xalifaligining tuzilishi", "Turk xoqonligining tashkil topishi", "Amir Temur davlatining tuzilishi", "Rim imperiyasining qulashi, 476-yil.")
t.B("Arablar davridan yurtimiz qanday nomlar bilan atalgan?", "«Movarounnahr» va «Xuroson»", "«O‘rta Osiyo»", "«Markaziy Osiyo»", "«Turkiston o‘lkasi»", "«Movarounnahr» va «Xuroson».")
t.B("XVIII–XIX asr g‘arb olimlari yurtimizni qanday nomlagan?", "«O‘rta Osiyo» yoki «Markaziy Osiyo»", "«Movarounnahr»", "«Turon»", "«Xuroson»", "«O‘rta Osiyo» yoki «Markaziy Osiyo».")
t.B("Ilk o‘rta asrlarda «qishloq hokimlari» deb atalgan katta yer egalari kimlar?", "dehqonlar", "kadivarlar", "chokarlar", "kashovarzlar", "Dehqonlar.")
t.B("Dehqonlarning ekinzorlarida ishlovchi yersiz aholi qanday atalgan?", "kadivarlar", "chokarlar", "mobadlar", "kashovarzlar", "Kadivarlar.")
t.B("Mamlakatimiz hududida arab xalifaligi hukmronligi qachon o‘rnatildi?", "VIII asr boshlariga kelib", "IV asr oxirida", "VI asr o‘rtalarida", "X asrda", "VIII asr boshlariga kelib.")
t.B("Bizning tariximizda o‘rta asrlar qaysi qabila uyushmalarining siyosiy maydonga chiqishi bilan boshlangan?", "kidariylar, xioniylar, eftaliylar", "qoraxoniylar va saljuqiylar", "somoniylar va g‘aznaviylar", "mo‘g‘ullar va temuriylar", "Kidariylar, xioniylar, eftaliylar.")
t.B("Quyidagilardan qaysi biri IX–XII asrlarda yashagan mashhur ulamo?", "Imom Buxoriy", "Mirzo Ulug‘bek", "Alisher Navoiy", "Zahiriddin Bobur", "Imom Buxoriy.")
t.NAT("Sharq mamlakatlarida yer-mulk munosabatlari azaldan jamoaviy asoslarda rivojlangan.", "«o‘rta asrlar» tushunchasi tariximizda shartli ravishda ishlatiladi", "o‘rta asrlar tushunchasi Sharqda umuman ishlatilmaydi", "Sharqda o‘rta asrlar 476-yildan boshlangan", "Sharqda xususiy mulk bo‘lmagan", "Tushuncha shartli ishlatiladi.")
t.NAT("Yerda ishlash tartiblari tubdan o‘zgardi.", "aholi o‘rtasida tabaqalanish yanada keskinlashdi", "barcha aholi teng bo‘lib qoldi", "dehqonlar yo‘qolib ketdi", "shaharlar bo‘shab qoldi", "Tabaqalanish keskinlashdi.")
t.NAT("Xalifalik hukmronligidan keyingi asrlarda ilm-ma’rifat rivoji uchun sharoit yuzaga keldi.", "Xorazmiy, Farg‘oniy, Beruniy, Ibn Sino kabi buyuk mutafakkirlar yetishib chiqdi", "ilm-fan to‘xtab qoldi", "barcha kutubxonalar yopildi", "olimlar yurtni tark etdi", "Buyuk mutafakkirlar.")
t.NAT("O‘zbek xalqining o‘tmishi etnik jihatdan yaqin xalqlar tarixi bilan chambarchas bog‘langan.", "o‘zbek xalqi tarixi qardosh xalqlar tarixi bilan uyg‘unlashib ketgan", "o‘zbek tarixi alohida, boshqalardan ajralgan", "qardosh xalqlar tarixi o‘rganilmaydi", "Turon hududida faqat bitta xalq yashagan", "Uyg‘unlashgan tarix.")
t.TF("O‘rta asrlar ilk, rivojlangan va so‘nggi o‘rta asrlarga bo‘linadi.", True, "To‘g‘ri.")
t.TF("Bizning tariximizda o‘rta asrlar Rim imperiyasining qulashi bilan boshlangan.", False, "Noto‘g‘ri: IV asr oxiri – V asr o‘rtalarida kidariylar, xioniylar, eftaliylar paydo bo‘lgan davrdan.")
t.TF4([("Ahmad Yassaviy va Najmiddin Kubro IX–XII asrlarda yashagan ulamolar qatorida tilga olinadi.", True), ("Darslikda «o‘zbiy» va «o‘zbek» atamalari haqida ma’lumot berilgan.", True),
       ("Imom Termiziy va Mahmud Zamahshariy mashhur ulamolar qatoriga kiradi.", True), ("Yurtimiz arablar davridan «O‘rta Osiyo» deb atala boshlagan.", False)],
      "4-noto‘g‘ri: arablar davridan «Movarounnahr» va «Xuroson» deb atalgan.")
t.MUL([("Yurtimiz qadimdan «Turon» deb atalib kelingan.", True),
       ("Ilk o‘rta asrlarda yersiz kadivarlar shakllandi.", True),
       ("O‘rta asrlarda Xorazm, eftaliylar, Turk xoqonligi kabi davlatlar bo‘lmagan.", False)],
      "III noto‘g‘ri: bu davrda Xorazm, xioniylar, kidariylar, eftaliylar, Turk xoqonligi kabi davlatlar bo‘lgan.")
t.CHR("Davrlarni xronologik tartibda joylashtiring.", ["kidariylar, xioniylar, eftaliylar paydo bo‘lgan davr", "Rim imperiyasining qulashi", "arab xalifaligi hukmronligining o‘rnatilishi", "Xorazmiy, Beruniy, Ibn Sino yashagan davr"],
      "IV asr oxiri–V asr → 476 → VIII asr boshi → IX–XI asrlar.")
t.MATCH("Atamalarni ma’nosi bilan moslashtiring.", ["dehqon", "kadivar", "Movarounnahr", "Turon"],
        ["qishloq hokimi, katta yer egasi", "dehqon yerida ishlovchi yersiz aholi", "arablar davridan qo‘llangan nom", "yurtimizning qadimgi nomi", "XIX asr g‘arb olimlari bergan nom"], 'abcd',
        "Dehqon – yer egasi; kadivar – yersiz; Movarounnahr – arablar davri; Turon – qadimgi nom.")
t.VENN("Yevropa tarixida o‘rta asrlar", "Turon tarixida o‘rta asrlar",
       [("476-yilda Rim imperiyasi qulashi bilan boshlanadi", 1), ("tushunchani italyan tarixchilari kiritgan", 1),
        ("kidariylar, xioniylar, eftaliylar davridan boshlanadi", 2), ("tushuncha shartli ravishda ishlatiladi", 2),
        ("ilk, rivojlangan va so‘nggi o‘rta asrlarga bo‘linadi", 3)],
       "Ikkalasida ham o‘rta asrlar uch bosqichga bo‘linadi.")
t.MAPN('ca', ['Xorazm', 'Samarqand', 'Termiz', 'Farg‘ona'], "Algebra asoschisi Muhammad ibn Muso nisbasi olingan hudud xaritada qaysi raqamda?",
       "Xorazm (al-Xorazmiy).")

# 2-mavzu
t = Topic('y7u2', 7102); TOPICS['y7u2'] = t
t.B("Qaysi suv inshootlarining kashf etilishi qishloq xo‘jaligi rivojiga ta’sir ko‘rsatdi?", "suv tegirmoni, chig‘ir va charxpalak", "to‘g‘on va GES", "nasos stansiyalari", "kanal va metro", "Suv tegirmoni, chig‘ir va charxpalak.")
t.B("Ilk o‘rta asrlarda mulkdor tabaqa – qishloq hokimi kim?", "dehqon", "kashovarz", "kadivar", "chokar", "Dehqon.")
t.B("Ziroatchi oddiy qo‘shchilar qanday atalgan?", "kashovarzlar", "kadivarlar", "chokarlar", "mobadlar", "Kashovarzlar.")
t.B("Dehqon mulkini qo‘riqlovchi harbiy posbon kim?", "chokar", "kadivar", "kashovarz", "mobad", "Chokar.")
t.B("Qishloqning dehqonlarga qaram aholisi qanday atalgan?", "kadivarlar", "kashovarzlar", "chokarlar", "dehqonlar", "Kadivarlar.")
t.B("Qaysi asrda unumdor yerlar va suv taqsimoti qabila boshliqlari nazoratiga o‘tdi?", "VI asrda", "IV asrda", "VIII asrda", "II asrda", "VI asrda.")
t.B("So‘nggi antik davr qaysi asrlarni o‘z ichiga oladi?", "milodiy II–IV asrlar", "milodiy VI–VIII asrlar", "mil. avv. VI–IV asrlar", "milodiy IX–XII asrlar", "Milodiy II–IV asrlar.")
t.B("Ilk o‘rta asrlarda shaharlar nimaning markaziga aylandi?", "hunarmandchilik, savdo-sotiq va madaniy hayotning", "faqat harbiy ishlarning", "faqat chorvachilikning", "faqat dehqonchilikning", "Hunarmandchilik, savdo va madaniy hayot markazi.")
t.B("«O‘zbek xalqining etnogenezi va etnik tarixi» asari muallifi kim?", "Ahmadali Asqarov", "Abu Rayhon Beruniy", "Narshaxiy", "Mahmud Koshg‘ariy", "Ahmadali Asqarov.")
t.NAT("Erkin ziroatchilar o‘z yerlaridan va erklaridan ayrilib qoldi.", "dehqonlar yerlarida ishlovchi kadivarlar paydo bo‘ldi", "ular shahar hokimiga aylandi", "ular chokar bo‘ldi", "ular yer egasiga aylandi", "Kadivarlar paydo bo‘ldi.")
t.NAT("Unumdor yerlar va suv taqsimoti qabila boshliqlari nazoratiga o‘tdi.", "ular ziroatchi aholiga hukmronlik qilish imkoniyatini oldi", "ziroatchilar boyib ketdi", "yer va suv hammaga teng bo‘lindi", "qabila boshliqlari yerdan mahrum bo‘ldi", "Hukmronlik imkoniyati.")
t.NAT("So‘nggi antik davrdan boshlangan tub o‘zgarishlar tez kechdi.", "dehqonchilik viloyatlarida o‘nlab mahalliy hokimliklar tashkil topdi", "barcha hokimliklar yo‘qoldi", "aholi ko‘chmanchilikka o‘tdi", "shaharlar bo‘shab qoldi", "Mahalliy hokimliklar.")
t.NAT("Dehqonlar xo‘jaligini tashqi hujumlardan himoya qilish zarur edi.", "dehqonlarning maxsus askariy guruhi – chokarlari bo‘lgan", "dehqonlar qal’alarni tashlab ketgan", "kadivarlar qurollangan", "himoyani xalifa bergan", "Chokarlar.")
t.TF("Dehqonlarning shaharda hunarmandchilik rastalari va uylari bo‘lgan.", True, "To‘g‘ri.")
t.TF("Kashovarzlar dehqonlarga qaram yersiz aholi edi.", False, "Noto‘g‘ri: kashovarzlar umumiy mulkka ega erkin ziroatchilar; qaram aholi – kadivarlar.")
t.TF4([("Sug‘diyona, Marg‘iyona, Toxariston dehqonchilik viloyatlari edi.", True), ("Choch va Farg‘ona ham dehqonchilik viloyatlari qatorida tilga olinadi.", True),
       ("Turon hududida katta yer egaligi vujudga keldi.", True), ("Chokar – dehqon yerida ishlovchi ziroatchi.", False)],
      "4-noto‘g‘ri: chokar – dehqon mulkini qo‘riqlovchi harbiy posbon.")
t.MUL([("Mahalliy hokimliklarning yiriklashish jarayoni jadal kechdi.", True),
       ("Dehqonlarning xo‘jaligida ko‘plab odamlar mehnat qilgan.", True),
       ("Kadivarlar qishloq hokimlari hisoblangan.", False)],
      "III noto‘g‘ri: qishloq hokimlari – dehqonlar.")
t.CHR("Jarayonlarni tartib bilan joylashtiring.", ["so‘nggi antik davrdagi tub o‘zgarishlar (II–IV asrlar)", "yer va suvning qabila boshliqlari nazoratiga o‘tishi (VI asr)", "arab xalifaligi hukmronligi (VIII asr boshi)"],
      "II–IV asrlar → VI asr → VIII asr.")
t.MATCH("Ijtimoiy tabaqalarni ta’riflari bilan moslashtiring.", ["dehqon", "kashovarz", "kadivar", "chokar"],
        ["qishloq hokimi, mulkdor", "erkin ziroatchi qo‘shchi", "dehqonlarga qaram yersiz aholi", "harbiy posbon", "diniy marosim bajaruvchi"], 'abcd',
        "Dehqon – mulkdor; kashovarz – erkin ziroatchi; kadivar – qaram; chokar – posbon.")
t.VENN("Kashovarzlar", "Kadivarlar",
       [("yer va suvdan iborat umumiy mulkka ega", 1), ("erkin ziroatchilar", 1),
        ("o‘z yeri va erkidan ayrilgan", 2), ("dehqonlar yerida ishlaydi", 2),
        ("dehqonchilik bilan shug‘ullanadi", 3)],
       "Ikkalasi ham ziroatchilar.")
t.MAPN('ca', ['Xorazm', 'Farg‘ona', 'Marg‘iyona', 'So‘g‘d'], "Matnda dehqonchilik viloyatlari qatorida tilga olingan Sug‘diyona xaritada qaysi raqamda?",
       "Sug‘diyona (So‘g‘d).")

# 3-4-mavzular. Xorazm
t = Topic('y7u3-4', 7103); TOPICS['y7u3-4'] = t
t.B("Amudaryo qayerdan boshlanadi?", "Hindiqushning shimoliy yonbag‘irlaridagi muzliklardan", "Tyanshan tog‘laridan", "Pomirning janubidan", "Orol dengizidan", "Hindiqushning shimoliy yonbag‘irlaridan.")
t.B("Xorazm vohasiga qaysi sahro tutashib ketgan?", "Qoraqum", "Qizilqum", "Gobi", "Sahroyi Kabir", "Qoraqum.")
t.B("IV–VII asrlarda xorazmliklar qaysi mamlakatlar bilan madaniy-savdo aloqalarini yo‘lga qo‘ygan?", "Xuroson va Eron", "Xitoy va Hindiston", "Vizantiya va Rim", "Arabiston va Misr", "Xuroson va Eron.")
t.B("Xorazm poytaxti Tuproqqal’adagi qasrning balandligi qancha bo‘lgan?", "25 metr", "12 metr", "50 metr", "100 metr", "25 metr.")
t.B("Tuproqqal’aning umumiy maydoni qancha bo‘lgan?", "25 gektar", "18 gektar", "21 gektar", "17 gektar", "25 gektar.")
t.B("Milodiy 305-yilda xorazmshoh Afrig‘ qarorgohini qaysi shaharga ko‘chirdi?", "Kat", "Tuproqqal’a", "Xiva", "Urganch", "Kat.")
t.B("Afrig‘ Kat yonidagi qaysi qasr ichida yangi saroy qurdirdi?", "Alfir qasri", "Fir qal’asi", "Zahoki Maron", "Shahri Vayron", "Alfir qasri.")
t.B("Afrig‘iy podshohlar tangalarining orqa tomoniga nima tasvirlangan?", "suvoriy", "kamonchi", "ho‘kiz", "baliq", "Old tomoni – shoh, orqa tomoni – suvoriy.")
t.B("Xorazmda VIII asrgacha qaysi dinning ta’siri kuchli bo‘lgan?", "zardushtiylik", "buddaviylik", "xristianlik", "islom", "Zardushtiylik.")
t.B("Zardushtiylik ibodatxonalarida diniy marosimlarni bajaruvchi ruhoniylar kim?", "mobadlar", "chokarlar", "rohiblar", "qamlar", "Mobadlar.")
t.B("Xorazm afsonalaridagi suv ilohi kim?", "Xubbi", "Jamshid", "Anahita", "Tangri", "Xubbi.")
t.B("Afsonaga ko‘ra Xubbini kim o‘g‘irlab ketgan?", "dengiz malikasi", "Jamshid", "dev", "ajdar", "Dengiz malikasi.")
t.NAT("Amudaryo baland qoyali tog‘lar orasidan oqib, har kilometrda bir necha metrga pasayadi.", "u tez oqib, juda ko‘p minerallarni loyqa holda oqizib keladi", "u sekin va tiniq oqadi", "u muzlab qoladi", "u Kaspiyga quyiladi", "Loyqa oqim.")
t.NAT("Afrig‘ Kat shahrini qayta tikladi.", "Afrig‘iylar kumush tangalar zarb etib, savdoda mustaqil bo‘lib oldi", "Xorazm sosoniylarga bo‘ysundi", "Kat butunlay tashlab ketildi", "savdo to‘xtadi", "Mustaqil tangalar.")
t.NAT("Zardushtiylikda yolg‘on gapirish katta jinoyat hisoblangan.", "ta’lim maskanlarida bolalarga faqat rost so‘zlash zarurligi uqtirilgan", "bolalarga yolg‘on gapirish o‘rgatilgan", "ta’lim maskanlari yopilgan", "ta’limda faqat jang san’ati o‘rgatilgan", "Rostgo‘ylik tarbiyasi.")
t.NAT("Xubbining onasi o‘z xalqini daryoda urishishga o‘rgatgan.", "Xorazmda qayiqlar burniga shu ayolning haykali o‘rnatilgan", "qayiqlar taqiqlangan", "daryo qurib qolgan", "Jamshid taxtdan tushgan", "Qayiq burnidagi haykal.")
t.TF("Xorazm diniy qarashlarida suv muqaddas hisoblangan.", True, "To‘g‘ri.")
t.TF("Xorazmda islom kirib kelgandan keyin Xubbiga e’tiqod kuchaygan.", False, "Noto‘g‘ri: bu an’ana islom kirib kelgunga qadar amalda bo‘lgan.")
t.TF4([("Xorazm aholisi xo‘jaligida baliq, qovun, qovoq, jiyda va tut alohida o‘rin tutgan.", True), ("Xorazmda haykaltaroshlik yuqori darajada rivojlangan.", True),
       ("Ta’lim maskanlarida o‘qish, yozish va jang san’atidan saboq berilgan.", True), ("Tuproqqal’a mudofaa jihatidan zaif qilib qurilgan.", False)],
      "4-noto‘g‘ri: poytaxt mudofaa jihatidan nihoyatda mustahkam qurilgan.")
t.MUL([("Tuproqqal’a qasri ikki qavatli shoh saroyidan iborat bo‘lgan.", True),
       ("Saroy devorlari rangdor tasvirlar, ganchkor naqshlar va haykallar bilan bezatilgan.", True),
       ("Amudaryo Surxon qo‘shilgan joydan quyida ko‘plab irmoqlar oladi.", False)],
      "III noto‘g‘ri: u yerdan quyida u hech qanday irmoqlarsiz sahrolar orasidan oqadi.")
t.CHR("Voqealarni tartib bilan joylashtiring.", ["Afrig‘ qarorgohini Katga ko‘chirdi (305-y.)", "Xorazmda zardushtiylik ta’siri kuchli bo‘lgan davr tugadi (VIII asr)", "Xorazmda islom dini kirib keldi"],
      "305 → VIII asrgacha → islom.")
t.MATCH("Atamalarni ma’nosi bilan moslashtiring.", ["Xubbi", "mobad", "Tuproqqal’a", "Kat"],
        ["suv ilohi", "zardushtiy ruhoniy", "25 gektarlik poytaxt, 25 m qasr", "Afrig‘ 305-yilda qarorgohni ko‘chirgan shahar", "Sug‘d xalqaro savdo tili"], 'abcd',
        "Xubbi – suv ilohi; mobad – ruhoniy; Tuproqqal’a – poytaxt; Kat – 305-yil.")
t.VENN("Tuproqqal’a", "Kat",
       [("25 metrli ko‘p minorali qasr", 1), ("shahar markazidan kesib o‘tgan ko‘cha", 1),
        ("yonida Alfir qasri joylashgan", 2), ("Afrig‘ 305-yilda qarorgohini ko‘chirgan", 2),
        ("Xorazm poytaxti bo‘lgan", 3)],
       "Ikkalasi Xorazm poytaxti bo‘lgan.")
t.MAPN('xorsar', ['Tuproqqal’a', 'Buxoro', 'Marv', 'Nishopur'], "Balandligi 25 metrli ko‘p minorali xorazmshohlar qasri joylashgan poytaxt xaritada qaysi raqamda?",
       "Tuproqqal’a.")

# 5-mavzu. Xioniylar va kidariylar
t = Topic('y7u5', 7105); TOPICS['y7u5'] = t
t.B("IV asrda xioniylar dastlab qaysi vohani egallagan?", "Zarafshon vohasini", "Farg‘ona vodiysini", "Xorazm vohasini", "Toshkent vohasini", "Zarafshon vohasini.")
t.B("Xioniylar davlatining markazi qayer bo‘lgan?", "Toxariston", "Xorazm", "Sug‘d", "Choch", "Toxariston.")
t.B("G‘arb tarixchilari xioniylarni qanday ataydilar?", "«oq xunnlar»", "«qora xitoylar»", "«ko‘k turklar»", "«qizil xunnlar»", "«Oq xunnlar».")
t.B("Xioniylar Turon hududida necha yildan ortiq hukmronlik qilgan?", "120 yildan", "50 yildan", "200 yildan", "300 yildan", "120 yildan ortiq.")
t.B("Ayrim tadqiqotchilar xioniylarning asl vatanini qayer deb hisoblaydi?", "Orol dengizi bo‘yi", "Oltoy", "Shimoliy Hindiston", "Eron", "Orol dengizi bo‘yi.")
t.B("V asrning 20-yillarida Xorazm va Amudaryo havzasiga kirib kelgan ko‘chmanchilar kimlar?", "toxarlar (kidariylar)", "eftaliylar", "turklar", "arablar", "Toxarlar.")
t.B("Toxariylar kimlarning avlodlari bo‘lgan?", "kushonlarning", "sosoniylarning", "xunnlarning", "arablarning", "Kushonlarning.")
t.B("Kidariylar davlatining poytaxti qaysi shahar edi?", "Balx", "Buxoro", "Samarqand", "Marv", "Balx.")
t.B("Kidariylar dastlab qayerda yashagan?", "Sharqiy Turkistonda", "Xorazmda", "Eronda", "Hindistonda", "Sharqiy Turkistonda.")
t.B("456-yilda kidariylar kim bilan to‘qnashib, yengildi?", "Eron sosoniylari", "eftaliylar", "Turk xoqonligi", "arablar", "Sosoniylar.")
t.B("Kidariylarning tangalari qaysi yozuvda zarb etilgan?", "braxmiy", "sug‘d", "arab", "turk-runiy", "Braxmiy yozuvida.")
t.B("Tarixchi K. Treverning fikricha, xioniylar qachon kuchaygan pallaga kirgan?", "IV asrning 70-yillarida", "V asrning 20-yillarida", "VI asr o‘rtalarida", "III asr oxirida", "IV asrning 70-yillarida.")
t.NAT("Kushon hukmdori Sidolo jujanlar hujumiga uchradi.", "u qarorgohini Bolo (Balx)ga ko‘chirdi", "u Xitoyga qochdi", "u jujanlarga bo‘ysundi", "u Xorazmni egalladi", "Balxga ko‘chdi.")
t.NAT("Kidariylar eftaliylar bilan to‘qnashdi.", "kidariylar Shimoliy Hindistonga chekindi", "kidariylar Eronni egalladi", "eftaliylar yo‘q bo‘ldi", "kidariylar Xorazmga ko‘chdi", "Shimoliy Hindistonga chekinish.")
t.NAT("Turonda kidariylar va eftaliylar hukmronligi o‘rnatildi.", "xioniylarning siyosiy ahvoli o‘zgarib, ular eftaliylarga tobe bo‘ldi", "xioniylar butun Eronni egalladi", "xioniylar kidariylarni yengdi", "xioniylar Xitoyga ko‘chdi", "Eftaliylarga tobelik.")
t.NAT("Kidariylarning Eron sosoniylari bilan munosabati yomonlashdi.", "456-yilda to‘qnashuvda kidariylar yengildi", "ular ittifoq tuzdi", "sosoniylar kidariylarga bo‘ysundi", "Balx sosoniylar poytaxti bo‘ldi", "456-yilgi mag‘lubiyat.")
t.TF("Kidar Shimoliy Hindistonga yurish qilib, Gandhardan shimoldagi 5 ta davlatni bo‘ysundirgan.", True, "To‘g‘ri.")
t.TF("Xioniylar va kidariylarning ijtimoiy-iqtisodiy tizimi haqida batafsil ma’lumotlar saqlangan.", False, "Noto‘g‘ri: bunday ma’lumotlar bizgacha yetib kelmagan.")
t.TF4([("Xioniylar turkiy qabilalardan bo‘lgan.", True), ("Xioniylar davlati Shimoliy Hindiston, Afg‘oniston, Xurosonning bir qismini o‘z ichiga olgan.", True),
       ("«Kidara Kushon sha» yozuvli tangalar topilgan.", True), ("Kidariylar nomi Kidar ismli ayol hukmdordan olingan.", False)],
      "4-noto‘g‘ri: Kidar ismli hukmdor (erkak) boshchilik qilgan.")
t.MUL([("Kidariylar xioniylar davlatining janubiy qismida hukmronlik o‘rnatgan.", True),
       ("Ikki hokim bir vaqtda tanga zarb etgan.", True),
       ("Xioniylar kushonlarning to‘g‘ridan to‘g‘ri avlodlari.", False)],
      "III noto‘g‘ri: kushonlarning avlodlari – toxariylar (kidariylar).")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["xioniylar kuchaygan pallaga kirdi", "toxarlar Xorazm va Amudaryo havzasiga kirib keldi", "kidariylar va sosoniylar to‘qnashuvi"],
      "IV asr 70-yillari → V asr 20-yillari → 456-yil.")
t.MATCH("Moslashtiring.", ["xioniylar", "kidariylar", "Sidolo", "K. Trever"],
        ["«oq xunnlar», markazi Toxariston", "poytaxti Balx, tangalari braxmiy yozuvida", "qarorgohini Bolo (Balx)ga ko‘chirgan kushon hukmdori", "xioniylar kuchayishi haqida fikr bildirgan tarixchi", "eftaliylar asoschisi"], 'abcd',
        "Xioniylar – oq xunnlar; kidariylar – Balx; Sidolo – kushon hukmdori; Trever – tarixchi.")
t.VENN("Xioniylar", "Kidariylar",
       [("«oq xunnlar» deb atalgan", 1), ("Zarafshon vohasini egallagan", 1),
        ("poytaxti Balx", 2), ("456-yilda sosoniylardan yengilgan", 2),
        ("IV–V asrlarda Turonda hukmronlik qilgan", 3)],
       "Ikkalasi IV–V asrlarda Turonda hukmronlik qilgan.")
t.MAPN('ca', ['Balx', 'Samarqand', 'Marv', 'Xorazm'], "Kidariylar davlatining poytaxti bo‘lgan shahar xaritada qaysi raqamda?",
       "Balx.")
