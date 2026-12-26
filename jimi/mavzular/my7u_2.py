from qlib import Topic, PLACES, REG
TOPICS = {}

# 6-7. Eftaliylar
t = Topic('y7u6-7', 7106); TOPICS['y7u6-7'] = t
t.B("Eftaliylar nomi qaysi shoh ismidan olingan?", "Eftalon (Vaxshunvar)", "Kidar", "Bumin", "Pero‘z", "Eftalon, uni Vaxshunvar deb ham atashgan.")
t.B("Eftaliylar davlatining dastlabki poytaxtlari qaysi shaharlar bo‘lgan?", "Poykent va Varaxsha", "Balx va Termiz", "Samarqand va Panjikent", "Kat va Tuproqqal’a", "Buxoro yaqinidagi Poykent va Varaxsha.")
t.B("Eftaliylarga qarshi urushda 484-yilda halok bo‘lgan sosoniy shoh kim?", "Pero‘z", "Xusrav I Anushervon", "Kurush", "Doro", "Pero‘z.")
t.B("Eftaliylar alifbosi qaysi yozuv asosida shakllangan?", "Baqtriya yozuvi", "sug‘d yozuvi", "braxmiy yozuvi", "arab yozuvi", "Baqtriya yozuvi.")
t.B("Eftaliylar alifbosi nechta harfdan iborat bo‘lgan?", "25", "33", "28", "18", "25 harf.")
t.B("Bu davrda xalqaro savdo tili sifatida qaysi til muomalada bo‘lgan?", "sug‘d tili", "fors tili", "arab tili", "yunon tili", "Sug‘d tili.")
t.B("Ipak yo‘li savdosida sosoniy savdogarlari bilan raqobatda kimlar vositachi rolini o‘ynagan?", "sug‘diylar", "xitoyliklar", "arablar", "vizantiyaliklar", "Sug‘diylar.")
t.B("Eftaliylar asosan qaysi dinga e’tiqod qilishgan?", "zardushtiylik", "buddaviylik", "islom", "xristianlik", "Zardushtiylik.")
t.B("V asrda Panjikentda barpo etilgan yangi shaharning maydoni qancha bo‘lgan?", "18 gektar", "25 gektar", "21 gektar", "17 gektar", "18 gektar.")
t.B("Arab manbalarida «Madina at-tujjor» – «Savdogarlar shahri» deb ta’riflangan shahar qaysi?", "Poykand", "Buxoro", "Samarqand", "Termiz", "Poykand.")
t.B("IV–V asrlarda Buxoro shahrining asosi necha gektar bo‘lgan?", "21 gektar", "18 gektar", "25 gektar", "17 gektar", "21 gektar.")
t.B("Bu davrda Buxoroning nechta darvozasi bo‘lgan?", "yettita", "to‘rtta", "o‘nta", "ikkita", "Yettita.")
t.B("Termiz atrofidagi IV–V asrlarda 17 gektarlik shaharga aylangan manzilgoh qaysi?", "Zartepa", "Zahoki Maron", "Shahri Vayron", "Fir qal’asi", "Zartepa.")
t.B("V asrda barpo etilgan, Samarqand viloyati janubiy tumanlarining asosiy suv manbayi qaysi kanal?", "Darg‘om", "Zog‘ariq", "Bo‘zsuv", "Shohrud", "Darg‘om kanali.")
t.B("Firdavsiyning qaysi asarida Vaxshunvor va Pero‘z davri voqealari aks etgan?", "«Shohnoma»", "«Devonu lug‘otit-turk»", "«Buxoro tarixi»", "«Qutadg‘u bilig»", "«Shohnoma».")
t.NAT("Eftaliylarning tobora kuchayib borishidan Erondagi sosoniylar xavfsiradi.", "sosoniylar shohi Pero‘z yurish qilib, 484-yilda halok bo‘ldi", "sosoniylar eftaliylar bilan ittifoq tuzdi", "eftaliylar Eronni egalladi", "Pero‘z eftaliylar shohi bo‘ldi", "Pero‘zning halokati.")
t.NAT("Eftaliylar tashqi savdo bojidan manfaatdor edi.", "ular Ipak yo‘lini o‘z nazorati ostida tutib turishga harakat qildi", "ular savdoni taqiqladi", "ular Ipak yo‘lini yopdi", "ular faqat dehqonchilik bilan shug‘ullandi", "Ipak yo‘li nazorati.")
t.NAT("Turon shishalari rangdorligi va tiniqligi bilan Vizantiya shishasidan ustun turgan.", "Xitoy imperatorlari saroylarini bezashda Turon shishasidan foydalangan", "Turonda shisha ishlab chiqarish taqiqlangan", "shisha faqat Vizantiyadan keltirilgan", "shisha Xitoydan sotib olingan", "Xitoy saroylarida foydalanilgan.")
t.NAT("Buxoroning yettita darvozasi bo‘lgan.", "bu shaharning muhim savdo-tranzit yo‘li ustida joylashganini ko‘rsatadi", "bu shaharning kichikligini ko‘rsatadi", "shahar devorsiz bo‘lgan", "shahar faqat harbiy qal’a bo‘lgan", "Savdo-tranzit yo‘li.")
t.TF("Eftaliylar davrida taxt avloddan avlodga o‘tmay, sulolaning loyiq vakiliga berilgan.", True, "To‘g‘ri.")
t.TF("Eftaliylar davrida qizlar jismoniy mashqlarga jalb qilinmagan.", False, "Noto‘g‘ri: qizlar ham otda yurish, kamondan o‘q otishga jalb qilingan.")
t.TF4([("Samarqand Sug‘dida orqa tomonida kamonchi tasvirlangan kumush tangalar chiqarilgan.", True), ("Zog‘ariq va Bo‘zsuv V asrda barpo etilgan sug‘orish tarmoqlaridir.", True),
       ("Turk elchisi eftaliylarni «shaharlik sulolalar» deb ta’riflagan.", True), ("Eftaliylar davlati faqat Zarafshon vohasidan iborat bo‘lgan.", False)],
      "4-noto‘g‘ri: unga Sharqiy Turkiston, Afg‘oniston, Shimoliy Hindiston va Pokiston hududlari ham kirgan.")
t.MUL([("Viloyatlarda boshqaruv mahalliy sulolalar tomonidan olib borilgan.", True),
       ("Mahalliy sulolalar o‘z kumush yoki mis tangalarini zarb etgan.", True),
       ("Eftaliylar davrida nomzodni taqdim etadigan kengash bo‘lmagan.", False)],
      "III noto‘g‘ri: sulolaning mo‘tabar kishilari va a’yonlardan iborat kengash bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["eftaliylarning Sharqdan kirib kelishi (V asr boshi)", "Pero‘zning eftaliylarga qarshi urushda halok bo‘lishi", "turk elchisining Vizantiya imperatori huzurida bo‘lishi"],
      "V asr boshi → 484 → 568–569.")
t.MATCH("Shaharlarni ularga xos ma’lumotlar bilan moslashtiring.", ["Panjikent", "Poykand", "Buxoro", "Zartepa"],
        ["V asrda 18 gektarlik yangi shahar barpo etilgan", "«Madina at-tujjor» – «Savdogarlar shahri»", "21 gektarlik, yettita darvozali shahar", "Termiz atrofidagi 17 gektarlik shahar", "Xorazm poytaxti"], 'abcd',
        "Panjikent – 18 ga; Poykand – Savdogarlar shahri; Buxoro – 7 darvoza; Zartepa – 17 ga.")
t.VENN("Kidariylar", "Eftaliylar",
       [("poytaxti Balx", 1), ("tangalari braxmiy yozuvida", 1),
        ("alifbosi 25 harfli, Baqtriya yozuvi asosida", 2), ("484-yilda sosoniy Pero‘zni yengdi", 2),
        ("sosoniylar bilan urushgan", 3)],
       "Ikkalasi sosoniylar bilan to‘qnashgan.")
t.MAPN('zarafshon', ['Buxoro', 'Samarqand', 'Panjikent', 'Kattaqo‘rg‘on'], "Eftaliylarning dastlabki poytaxtlari Poykent va Varaxsha yaqinida joylashgan shahar xaritada qaysi raqamda?",
       "Buxoro.")

# 8-9. Turk xoqonligi
t = Topic('y7u8-9', 7108); TOPICS['y7u8-9'] = t
t.B("Turk xoqonligi qachon vujudga keldi?", "VI asr o‘rtalarida", "IV asr oxirida", "V asr boshida", "VIII asr boshida", "VI asr o‘rtalarida.")
t.B("Turk xoqonligi dastlab qaysi hududlarda yashagan turkiy qabilalarni birlashtirgan?", "Oltoy va Janubiy Sibir", "Xorazm va Sug‘d", "Eron va Afg‘oniston", "Hindiston va Pokiston", "Oltoy va Janubiy Sibir.")
t.B("Turk xoqonligining asoschisi kim?", "Bumin", "Istami", "To‘n yabg‘u", "Abruy", "Bumin.")
t.B("Xoqonlikning markazi qilib qayer belgilangan?", "Oltoy", "Samarqand", "Suyab", "Balx", "Oltoy.")
t.B("Turklarning g‘arbga tomon yurishlariga kim boshchilik qildi?", "Istami", "Bumin", "Pero‘z", "Kidar", "Istami.")
t.B("Turk xoqonligi eftaliylarga qarshi qaysi sosoniy hukmdor bilan ittifoq tuzdi?", "Xusrav I Anushervon", "Pero‘z", "Shopur", "Yazdagird", "Xusrav I Anushervon.")
t.B("Eftaliylar shimolda band bo‘lgan paytda sosoniylar qaysi o‘lkalarni tortib oldi?", "Toxariston va Chag‘oniyon", "Xorazm va Sug‘d", "Choch va Farg‘ona", "Buxoro va Samarqand", "Toxariston va Chag‘oniyon.")
t.B("Turk xoqonligi qachon ikkiga bo‘linib ketdi?", "VI asrning 80-yillari oxirida", "VII asr boshida", "VI asr o‘rtalarida", "VIII asr boshida", "VI asrning 80-yillari oxirida.")
t.B("Turkiylar orasida siyosiy hokimiyat Tangri tomonidan qaysi xonadonga in’om etilgan deb hisoblangan?", "Ashina", "Eftalon", "Afrig‘", "Somon", "Ashina xonadoniga.")
t.B("Samarqandda ibodatxonada saqlangan, jazo berishda foydalanilgan hujjat qaysi?", "«Turk qonunnomasi»", "«Avesto»", "«Shohnoma»", "«Qutadg‘u bilig»", "«Turk qonunnomasi».")
t.B("Ajinatepa buddasi haykalining bo‘yi qancha?", "12 metr", "25 metr", "5 metr", "50 metr", "12 metr.")
t.B("Ajinatepa buddasi hozir qayerda saqlanadi?", "Dushanbedagi Milliy arxeologiya muzeyida", "Toshkentdagi tarix muzeyida", "Samarqand muzeyida", "Ermitajda", "Dushanbedagi Milliy arxeologiya muzeyida.")
t.B("Turk xoqonligining mafkuraviy asosi nima bo‘lgan?", "shomonlik – ajdodlar, Osmon (Tangri) va yer-suvga sig‘inish", "islom", "buddaviylik", "xristianlik", "Shomonlik.")
t.B("Qadimgi turklar o‘z dinini qanday nom bilan yuritgan?", "«qam»", "«shomon»", "«mobad»", "«el»", "«Qam».")
t.B("Tangrichilikda qaysi rang ilohiy buyuklik ramzi hisoblangan?", "ko‘k", "qizil", "oq", "qora", "Ko‘k rang.")
t.NAT("Eftaliylar janubdan sosoniylar, shimoldan Turk xoqonligi zarbasiga uchradi.", "Eftaliylar davlati parchalanib, yerlari Eron va Turk xoqonligi o‘rtasida bo‘lindi", "eftaliylar ikkalasini yengdi", "eftaliylar Xitoyni egalladi", "Turk xoqonligi parchalandi", "Eftaliylar davlati parchalandi.")
t.NAT("Bo‘ysundirilgan hududlarni mahalliy hokimlar orqali boshqarish va Vizantiya, Xitoy, Eron bilan raqobat xoqonlikni zaiflashtirdi.", "Turk xoqonligi Sharqiy va G‘arbiy xoqonliklarga bo‘linib ketdi", "xoqonlik markazlashgan davlatga aylandi", "xoqonlik Vizantiyaga qo‘shildi", "xoqonlik Eronni egalladi", "Ikkiga bo‘linish.")
t.NAT("Turkiylar mutlaq o‘limga ishonmagan, o‘limni bir hayotdan ikkinchisiga o‘tish deb bilgan.", "jasad kiyim-kechak va kundalik ashyolari bilan birga dafn etilgan", "jasadlar kuydirilgan", "dafn marosimi o‘tkazilmagan", "jasadlar suvga tashlangan", "Ashyolar bilan dafn.")
t.NAT("Tangri bergan siyosiy hokimiyat ishonchni oqlamasa,", "bunday hukmdor hokimiyatdan uzoqlashtirilgan", "hukmdor umrbod qolaverdi", "hokimiyat Eronga berildi", "hokimiyat bekor qilindi", "Hukmdor uzoqlashtirilgan.")
t.TF("Eron shohi Xusrav I Anushervon Turk xoqoni Istamiga kuyov bo‘lgan.", True, "To‘g‘ri.")
t.TF("Turk xoqonligida davlat faqat urf-odatlar bilan boshqarilgan.", False, "Noto‘g‘ri: yozma qonunchilik hujjatlari bilan ham boshqarilgan.")
t.TF4([("Qadimgi Sug‘dda nikohga oid shartnomalar yozma tuzilib, muhr bilan tasdiqlangan.", True), ("Quva va Ajinatepadan budda haykallari topilgan.", True),
       ("Urxun-Yenisey bitiklarida Tangri yagona va abadiy deb maqtalgan.", True), ("Yettisuv va Sirdaryo havzasi Sharqiy xoqonlik tarkibida bo‘lgan.", False)],
      "4-noto‘g‘ri: ular G‘arbiy xoqonlik tasarrufida bo‘lgan.")
t.MUL([("Xoqonlik o‘z mafkurasiga ko‘ra «el» deb atalgan.", True),
       ("Janubiy Sibir, Urxun havzasi va Shimoliy Xitoy Sharqiy xoqonlikka qarashli bo‘lgan.", True),
       ("Moniylikda olam yagona yaratuvchidan iborat deb hisoblangan.", False)],
      "III noto‘g‘ri: moniylikda olam ikki qarama-qarshi yaratuvchi – yorug‘lik va zulmatdan iborat deb hisoblangan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Turk xoqonligining vujudga kelishi", "Eftaliylar davlatining parchalanishi", "xoqonlikning Sharqiy va G‘arbiy qismlarga bo‘linishi"],
      "VI asr o‘rtasi → VI asrning 60-yillari → VI asrning 80-yillari oxiri.")
t.MATCH("Moslashtiring.", ["Bumin", "Istami", "Xusrav I Anushervon", "Ashina"],
        ["Turk xoqonligi asoschisi", "turklarning g‘arbga yurishlariga boshchilik qilgan", "turklar bilan ittifoq tuzgan sosoniy hukmdor", "hokimiyati ilohiylashtirilgan xonadon", "eftaliylar shohi"], 'abcd',
        "Bumin – asoschi; Istami – g‘arbga yurish; Xusrav – ittifoqchi; Ashina – xonadon.")
t.VENN("Sharqiy turk xoqonligi", "G‘arbiy turk xoqonligi",
       [("Janubiy Sibir va Urxun havzasi", 1), ("Shimoliy Xitoy", 1),
        ("Yettisuv va Sharqiy Turkiston", 2), ("Sirdaryo va Amudaryo havzalari", 2),
        ("VI asrning 80-yillarida Turk xoqonligining bo‘linishidan paydo bo‘lgan", 3)],
       "Ikkalasi Turk xoqonligi bo‘linishidan paydo bo‘lgan.")
t.MAPN('ca', ['Samarqand', 'Xorazm', 'Termiz', 'Farg‘ona'], "«Turk qonunnomasi» ibodatxonada saqlangan shahar xaritada qaysi raqamda?",
       "Samarqand.")

# 10-11. G'arbiy Turk xoqonligi
t = Topic('y7u10-11', 7110); TOPICS['y7u10-11'] = t
t.B("G‘arbiy xoqonlik qachon taraqqiy etdi?", "VII asrning birinchi choragida", "VI asr o‘rtalarida", "VIII asr boshida", "V asrda", "VII asrning birinchi choragida.")
t.B("Qaysi xoqon davrida boshqaruv tartiblari isloh qilindi?", "To‘n yabg‘u", "Bumin", "Istami", "Biyog‘u", "To‘n yabg‘u.")
t.B("Mahalliy hukmdorlarga xoqonlikning qanday unvoni berilgan?", "«yabg‘u»", "«ixshid»", "«xudot»", "«afshin»", "«Yabg‘u».")
t.B("Xoqon mustaqil hokimliklar ustidan nazoratni kimlar yordamida kuchaytirgan?", "tudunlar", "mobadlar", "chokarlar", "kadivarlar", "Noiblar – tudunlar.")
t.B("G‘arbiy Turk xoqonligining qarorgoh shaharlaridan biri qaysi?", "Suyab (Oq Bishim)", "Balx", "Kat", "Poykand", "Suyab, Beshbaliq, Ek-tog‘.")
t.B("Sug‘d va Farg‘onada oliy hukmdor qanday atalgan?", "ixshid", "xudot", "afshin", "malikshoh", "Ixshid.")
t.B("Buxoro hukmdori qanday atalgan?", "xudot", "ixshid", "ixrid", "tudun", "Xudot.")
t.B("Ustrushona hukmdori qanday unvonga ega bo‘lgan?", "afshin", "xudot", "ixshid", "xorazmshoh", "Afshin.")
t.B("Kesh hukmdori qanday atalgan?", "ixrid", "ixshid", "afshin", "malikshoh", "Ixrid.")
t.B("Toxariston hukmdori qanday atalgan?", "malikshoh", "xorazmshoh", "ixshid", "tudun", "Malikshoh.")
t.B("Turk xoqonligi davrida Sug‘d hududiga qaysi yerlar kirgan?", "Panjikentdan Karmanagacha", "Xorazmdan Orolgacha", "Termizdan Balxgacha", "Chochdan Farg‘onagacha", "Panjikentdan Karmanagacha.")
t.B("VII asrning birinchi yarmida Xitoyga necha marta savdo elchiligi yuborildi?", "to‘qqiz marta", "uch marta", "o‘n ikki marta", "bir marta", "To‘qqiz marta.")
t.B("Sug‘d yozuvi qaysi yo‘nalishda yozilgan?", "chapdan o‘ngga", "o‘ngdan chapga", "yuqoridan pastga", "pastdan yuqoriga", "Chapdan o‘ngga.")
t.B("Shaharlarda so‘g‘d-turk ikki tilliligi haqida qaysi asarda qayd etilgan?", "«Devonu lug‘otit-turk»", "«Shohnoma»", "«Buxoro tarixi»", "«Avesto»", "Mahmud Qoshg‘ariyning «Devonu lug‘otit-turk» asarida.")
t.B("Buxorodagi xalq qo‘zg‘oloniga kim boshchilik qildi?", "Abruy", "Sheri Kishvar", "Hamuk", "Biyog‘u", "Abruy.")
t.B("Abruy qo‘zg‘olonini bostirish uchun turk xoqoni kimni yubordi?", "o‘g‘li Sheri Kishvar (El Arslon)ni", "Istamini", "To‘n yabg‘uni", "Hamukni", "Sheri Kishvar.")
t.B("Abruy qo‘zg‘oloni haqidagi ma’lumot qaysi asardan olingan?", "Narshaxiyning «Buxoro tarixi»", "Firdavsiyning «Shohnoma»", "Qoshg‘ariyning «Devonu lug‘otit-turk»", "Beruniyning «Hindiston»", "Abu Bakr Narshaxiyning «Buxoro tarixi».")
t.B("XX asr 60-yillarida Samarqandda yo‘l qurilishida qaysi shahar xarobalari topildi?", "Afrosiyob", "Panjikent", "Varaxsha", "Poykand", "Afrosiyob (qadimgi Samarqand).")
t.B("Afrosiyob devoriy rasmlari qanday bo‘yoq bilan ishlangan?", "tempera", "moy bo‘yoq", "akvarel", "ganch", "Tempera (tuxum sarig‘i va mineral upa).")
t.NAT("Abruy qo‘zg‘olonidan vahimaga tushgan dehqonlar va boy savdogarlar Buxoroni tark etdi.", "ular Turkiston va Taroz atrofiga borib, turk xoqonidan yordam so‘radi", "ular Abruyga qo‘shildi", "ular Eronga qochdi", "ular kadivarga aylandi", "Turk xoqonidan yordam.")
t.NAT("Sheri Kishvar Buxoroga kelib Abruyni o‘ldirdi.", "kadivar va xizmatkorlar o‘z xo‘jayinlari – dehqonlarga qaytarildi", "kadivarlar ozod bo‘ldi", "dehqonlar yerdan mahrum bo‘ldi", "Buxoro tashlab ketildi", "Kadivarlar qaytarildi.")
t.NAT("Markaziy hokimiyat zabt etilgan hududlardagi boshqaruvga erkinlik bergan.", "Farg‘ona, Sug‘d, Choch, Xorazmda boshqaruv mahalliy sulolalar qo‘lida qoldi", "barcha hokimliklar tugatildi", "barcha viloyatlarni xoqon o‘zi boshqardi", "mahalliy tangalar taqiqlandi", "Mahalliy sulolalar boshqaruvi.")
t.NAT("Samarqandda yo‘l qurilishida buldozer rangli devor bo‘laklarini chiqardi.", "qurilish to‘xtatilib, arxeologik qazishmalar boshlandi", "devorlar buzib tashlandi", "yo‘l qurilishi tezlashtirildi", "topilmalar chet elga sotildi", "Arxeologik qazishmalar.")
t.TF("G‘arbiy xoqonlikda barcha lavozim egalari harbiy unvonga ega bo‘lishi shart edi.", True, "To‘g‘ri.")
t.TF("Farg‘ona Sug‘d siyosiy ittifoqi tarkibiga kirgan.", False, "Noto‘g‘ri: Farg‘ona alohida mustaqil davlat edi.")
t.TF4([("Turk xoqonligida bola 5 yoshga to‘lgach xat-savod va hisob-kitobni o‘rganishga jalb etilgan.", True), ("O‘g‘rilik qilgan shaxsning qo‘li yoki oyog‘i kesilgan.", True),
       ("Shahrisabzda tosh va tuz qazib olingan.", True), ("Afrosiyob rasmlarida faqat ov sahnasi tasvirlangan.", False)],
      "4-noto‘g‘ri: unda shoh a’yonlari, turli mamlakatlar elchilari, sovg‘alar va ov sahnasi tasvirlangan.")
t.MUL([("Iloqda qo‘rg‘oshin, kumush va oltin qazib olingan.", True),
       ("Savdogarlar orasida Sug‘d savdogarlarining mavqeyi baland bo‘lgan.", True),
       ("G‘arbiy xoqonlik aholisi faqat ko‘chmanchi chorvadorlardan iborat edi.", False)],
      "III noto‘g‘ri: aholining kattagina qismi o‘troq dehqonchilik, hunarmandchilik va savdo bilan shug‘ullangan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["Turk xoqonligining ikkiga bo‘linishi", "To‘n yabg‘u islohotlari", "Mahmud Qoshg‘ariy «Devonu lug‘otit-turk»ni yozdi", "Afrosiyob devoriy rasmlarining topilishi"],
      "VI asr oxiri → VII asr 1-choragi → XI asr → XX asr 60-yillari.")
t.MATCH("Hududlarni hukmdor unvonlari bilan moslashtiring.", ["Buxoro", "Ustrushona", "Kesh", "Choch"],
        ["xudot", "afshin", "ixrid", "tudun", "xorazmshoh"], 'abcd',
        "Buxoro – xudot; Ustrushona – afshin; Kesh – ixrid; Choch – tudun.")
t.VENN("Sug‘d", "Xorazm",
       [("oliy hukmdori ixshid", 1), ("hududi Panjikentdan Karmanagacha", 1),
        ("oliy hukmdori xorazmshoh", 2), ("Amudaryo quyi oqimida joylashgan", 2),
        ("o‘z yozuviga ega bo‘lgan", 3)],
       "Sug‘d va Xorazm yozuvlari keng qo‘llanilgan.")
t.MAPN('ca', ['Samarqand', 'Buxoro', 'Taroz', 'Suyob'], "XX asr 60-yillarida Afrosiyob xarobalari va devoriy rasmlari topilgan shahar xaritada qaysi raqamda?",
       "Samarqand.")
