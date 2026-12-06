from qlib import Topic, PLACES, REG
TOPICS = {}

# 16-17. Madaniy hayot
t = Topic('y7u16-17', 7116); TOPICS['y7u16-17'] = t
t.B("Tariximizdan darak beruvchi eng qadimgi yozma manba qaysi?", "«Avesto»", "«Shohnoma»", "To‘nyuquq bitiktoshi", "«Devonu lug‘otit-turk»", "«Avesto».")
t.B("Xorazmdagi qaysi yodgorliklardan zardushtiylar ibodatxonasi topilgan?", "Jonbosqal’a va Tuproqqal’a", "Afrosiyob va Panjikent", "Varaxsha va Poykand", "Quva va Bolaliktepa", "Jonbosqal’a va Tuproqqal’a.")
t.B("Zardushtiylik diniga oid Chilpiq qal’a qayerda joylashgan?", "Qoraqalpog‘iston, Amudaryo tumani", "Samarqand viloyati", "Farg‘ona vodiysi", "Surxon vohasi", "Amudaryo tumani, Qoraqalpog‘iston.")
t.B("Buddaviy o‘quv maskanlari qanday atalgan?", "viharalar", "madrasalar", "litseylar", "akademiyalar", "Viharalar.")
t.B("Viharalarda asosiy fan sifatida nima o‘qitilgan?", "Daxarma", "Avesto", "Qur’on", "Injil", "Daxarma – diniy qonun-qoidalar.")
t.B("Yahudiylar qaysi quvg‘inlardan Eron, Samarqand va Buxoroga ko‘chib kelgan?", "Ossuriya quvg‘inlaridan", "Rim quvg‘inlaridan", "Arab quvg‘inlaridan", "Misr quvg‘inlaridan", "Ossuriya quvg‘inlaridan.")
t.B("Samarqand va Buxoroda xristianlik qachon tarqaldi?", "V asrda", "VIII asrda", "II asrda", "X asrda", "V asrda.")
t.B("Sug‘ddagi nestoriyan jamoalarining hujjatlari qaysi tilda yozilgan?", "sug‘d tilida", "arab tilida", "yunon tilida", "turk tilida", "Sug‘d tilida.")
t.B("Turkiy run (ko‘kturk) xati nechta harfdan iborat edi?", "38–40 ta", "25 ta", "28 ta", "60 ta", "38–40 ta harf.")
t.B("To‘nyuquq bitiktoshi qaysi asrga oid?", "VIII asr", "V asr", "X asr", "VI asr", "VIII asr.")
t.B("Haykaltaroshlik rivojiga qaysi din kuchli ta’sir ko‘rsatgan?", "buddaviylik", "zardushtiylik", "islom", "xristianlik", "Buddaviylik.")
t.B("Sug‘d yozuvlari qayerlardan topilgan?", "Mug‘ tog‘i va Afrosiyobdan", "Tuproqqal’a va Katdan", "Quva va Axsikatdan", "Balx va Termizdan", "Mug‘ tog‘i va Afrosiyob.")
t.B("Turon gazmol markazlarida ishlab chiqarilgan ko‘k rangli ipak mato qanday nomlangan?", "«zandanachi»", "«adras»", "«kimxob»", "«shohi»", "«Zandanachi».")
t.B("Surxon vohasidagi devoriy suratlar topilgan yodgorlik qaysi?", "Bolaliktepa", "Varaxsha", "Quva", "Afrosiyob", "Bolaliktepa.")
t.B("Toxaristonda kimlar belbog‘ taqmagan?", "aslzoda ayollar", "xizmatchi erkaklar", "xizmatchi ayollar", "jangchilar", "Aslzoda ayollar belini bog‘lamagan.")
t.NAT("Zardushtiylar ibodatxonasi xonalaridan teriga va yog‘ochga yozilgan hujjatlar topildi.", "ibodatxonaga tutash binolarda ta’lim maskanlari va huquq idoralari bo‘lgani aniqlandi", "u yerda faqat ombor bo‘lgani aniqlandi", "u yerda hech kim yashamagani isbotlandi", "ibodatxona islom davrida qurilgani aniqlandi", "Ta’lim maskanlari.")
t.NAT("Turkiy run xati tosh va yog‘ochga o‘yib yozishga nihoyatda qulay bo‘lgan.", "ko‘kturk bitiklari qabrtoshlar, sopol, metall buyumlar va tangalarda saqlanib qolgan", "bitiklar faqat qog‘ozda saqlangan", "turkiy yozuv tez unutilgan", "bitiklar faqat Xitoyda topilgan", "Bitiklar saqlangan.")
t.NAT("Erkaklar kiyimi otga minib yurishga moslashtirilgan.", "u kalta kaftan, ko‘ylak va baland qo‘njli etiklardan iborat bo‘lgan", "u uzun shleyfli ko‘ylakdan iborat bo‘lgan", "erkaklar yalangoyoq yurgan", "faqat jun kiyim kiyilgan", "Kalta kaftan va etik.")
t.NAT("Taqinchoqlar shaxsning ijtimoiy holatini ko‘rsatgan.", "erkaklar va ayollar zirak, bilaguzuk, marjon va kamarlar taqqan", "taqinchoqlar taqiqlangan", "faqat ayollar taqinchoq taqqan", "taqinchoqlar faqat ruhoniylarga tegishli edi", "Taqinchoqlar keng tarqalgan.")
t.TF("Xorazmda o‘g‘il bolalarga astronomiya, tibbiyot va me’morchilikdan ham bilim berilgan.", True, "To‘g‘ri.")
t.TF("Turon savdo yo‘llarida eng arzon tovar yozuv materiallari va kitoblar bo‘lgan.", False, "Noto‘g‘ri: ular eng qimmatbaho tovar hisoblangan.")
t.TF4([("Tog‘li hududlarda jun, vodiylarda ipak va ip matolardan foydalanilgan.", True), ("Naqshlarda asosan qizil, sariq, yashil, oq va qora ranglar ishlatilgan.", True),
       ("Kaftan va yopinchiqlar bezagida kushonlar ko‘ylagi bezaklarining ta’siri sezilgan.", True), ("Ko‘kturk bitiklari faqat Oltoyda topilgan.", False)],
      "4-noto‘g‘ri: Sharqiy Turkiston, Yettisuv, Farg‘ona va Zarafshon vodiylaridan ham topilgan.")
t.MUL([("Yahudiy ibodatxonalari qoshida diniy maktablar tashkil qilingan.", True),
       ("Panjikent, Varaxsha va Afrosiyobdagi devoriy suratlar yuksak san’at namunalaridir.", True),
       ("Ustki kiyimlar uzunligi to‘piqqacha bo‘lgan.", False)],
      "III noto‘g‘ri: ustki kiyimlar uzunligi tizzagacha bo‘lgan.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["«Avesto»ning yaratilishi", "Samarqand va Buxoroda xristianlikning tarqalishi (V asr)", "To‘nyuquq bitiktoshining o‘rnatilishi (VIII asr)"],
      "Avesto → V asr → VIII asr.")
t.MATCH("Dinlarni ta’lim muassasalari va tamoyillari bilan moslashtiring.", ["buddaviylik", "zardushtiylik", "xristianlik", "yahudiylik"],
        ["viharalarda Daxarma o‘qitilgan", "Jonbosqal’a va Tuproqqal’adagi ibodatxonalar", "«Farzandlaringiz Masihiyning tarbiyasini olsin»", "Ossuriya quvg‘inlaridan keyin keltirilgan ibodatxona maktablari", "tangrichilik"], 'abcd',
        "Buddaviylik – vihara; zardushtiylik – Xorazm ibodatxonalari; xristianlik – Masih; yahudiylik – Ossuriya.")
t.VENN("Turkiy run yozuvi", "Sug‘d yozuvi",
       [("38–40 harfdan iborat", 1), ("Kultegin va Bilga xoqon bitiklari", 1),
        ("Mug‘ tog‘idan topilgan hujjatlar", 2), ("nestoriyan jamoalari hujjatlari", 2),
        ("Turon zaminida keng qo‘llanilgan", 3)],
       "Ikkalasi Turonda keng qo‘llanilgan.")
t.MAPN('zarafshon', ['Varaxsha', 'Samarqand', 'Panjikent', 'Navoiy'], "Buxoro yaqinidagi, devoriy suratlari bilan mashhur qadimgi qasr – Varaxsha xaritada qaysi raqamda?",
       "Varaxsha.")

# 18-19. Arab istilosi
t = Topic('y7u18-19', 7118); TOPICS['y7u18-19'] = t
t.B("Arablar qaysi saltanatni zabt etgach, Movarounnahrga yo‘l ochildi?", "Sosoniylar Eronini", "Vizantiyani", "Turk xoqonligini", "Kushon podsholigini", "Sosoniylar Eronini.")
t.B("651-yilda arablar qaysi shaharni egalladi?", "Marv", "Buxoro", "Samarqand", "Termiz", "Marv.")
t.B("Arablar Amudaryodan janubdagi bosib olingan hududni qanday atagan?", "Xuroson", "Movarounnahr", "Arodi atturk", "Turon", "Xuroson, markazi Marv.")
t.B("«Movarounnahr» so‘zining ma’nosi nima?", "«daryoning narigi tomoni»", "«turklar yerlari»", "«ikki daryo oralig‘i»", "«quyosh chiqadigan joy»", "«Daryoning narigi tomoni».")
t.B("Movarounnahrga ilk hujum 654-yilda qayerdan boshlangan?", "Maymurg‘dan", "Chag‘oniyondan", "Buxorodan", "Xorazmdan", "Maymurg‘dan (667-yilda Chag‘oniyondan).")
t.B("673-yil kuzida arab qo‘shinlari Buxoro hududidagi qaysi shaharlarni egalladi?", "Poykand va Romitan", "Samarqand va Kesh", "Termiz va Balx", "Choch va Iloq", "Poykand va Romitan.")
t.B("705–715-yillarda Movarounnahrni bosib olgan Xuroson noibi kim?", "Qutayba ibn Muslim", "Ubaydulloh ibn Ziyod", "Ashros", "Muoviya I", "Qutayba ibn Muslim.")
t.B("Ubaydulloh ibn Ziyod Buxoroga kelganda Buxoroni kim boshqarayotgan edi?", "bir xotin kishi (Tag‘shodaning onasi)", "Tag‘shoda", "Divashtich", "G‘urak", "Kichik yoshli Tag‘shodaning onasi.")
t.B("Ubaydulloh ibn Ziyodni Xurosonga qaysi xalifa yuborgan?", "Muoviya I", "Abdulmalik", "Horun ar-Rashid", "Umar", "Xalifa Muoviya I.")
t.B("Arablar bosib olinmagan turklar yerlarini qanday atagan?", "Arodi atturk", "Movarounnahr", "Xuroson", "Turon", "Arodi atturk – «Turklar yerlari».")
t.B("Islomni qabul qilmaganlardan olinadigan jon solig‘i qanday nomlangan?", "jiz’ya", "xiroj", "zakot", "ushr", "Jiz’ya.")
t.B("720-yilda arablarga qarshi kurashga kimlar boshchilik qildi?", "Sug‘d ixshidi G‘urak va Panjikent hokimi Divashtich", "Abruy va Sheri Kishvar", "Muqanna va Rofe’", "Suluxon va To‘n yabg‘u", "G‘urak va Divashtich.")
t.B("Islomni qabul qilganlardan xiroj va jiz’ya olmaslikka qaror qilgan Xuroson noibi kim?", "Ashros", "Qutayba ibn Muslim", "Ubaydulloh ibn Ziyod", "Abu Muslim", "Ashros.")
t.B("Turk-sug‘d ittifoqiga yordam bergan Turkash xoqonligi hukmdori kim?", "Suluxon", "To‘n yabg‘u", "Bumin", "Istami", "Suluxon.")
t.B("Qutayba ibn Muslim qayerda tavallud topgan?", "Shomning Boxila degan joyida", "Makkada", "Bag‘dodda", "Marvda", "Shomning Boxila degan joyida.")
t.NAT("Mahalliy hukmdorlar arablarga qarshi kurashda markazga yordam berishdan bosh tortdi.", "Sosoniylar saltanati quladi", "Sosoniylar arablarni yengdi", "arablar Eronni tark etdi", "Eron Vizantiyaga qo‘shildi", "Sosoniylar qulashi.")
t.NAT("Islomni qabul qilgan aholining ko‘pchiligi nomigagina musulmon bo‘lib qoldi.", "musulmon bo‘lganlar Qur’on suralarini yod olishi shart qilib belgilandi", "barcha soliqlar bekor qilindi", "eski dinlar rasmiy tan olindi", "arablar Movarounnahrni tark etdi", "Yangi shartlar.")
t.NAT("Ashros islomni qabul qilganlardan xiroj va jiz’ya olmaslikka qaror qildi.", "ko‘p zodagon dehqonlar islomni qayta qabul qilib, arablar tomoniga o‘tdi", "aholi barcha soliqdan ozod bo‘ldi", "arablar quvib chiqarildi", "Sug‘d mustaqil bo‘ldi", "Dehqonlar arablar tomoniga o‘tdi.")
t.NAT("Sharqiy va G‘arbiy turklar Xitoy hurujlari bilan band bo‘lib qoldi.", "ular arab istilosiga qarshi kurashda ittifoqchilariga yetarli yordam berolmadi", "ular arablarni butunlay yengdi", "ular Xitoyni egalladi", "ular arablar bilan ittifoq tuzdi", "Yordam yetarli bo‘lmadi.")
t.TF("Kesh, Nasaf va Xorazm kabi ayrim hokimliklar arab qo‘shinlarini qo‘llab-quvvatlagan.", True, "To‘g‘ri.")
t.TF("Arablar Movarounnahrni bir-ikki yilda osonlikcha egallagan.", False, "Noto‘g‘ri: deyarli yuz yil davomida katta kuch va talafotlar evaziga egallagan.")
t.TF4([("Arab xalifaligi xristianlikdan tashqari barcha dinlarni soxta deb e’lon qildi.", True), ("Buxoro malikasining bir poy etigi ikki yuz ming dirham baholangan.", True),
       ("Arab otliq qo‘shini asosini arab qabilalari vakillari tashkil etgan.", True), ("Islomni qabul qilmaganlar jiz’ya to‘lashdan ozod edi.", False)],
      "4-noto‘g‘ri: islomni qabul qilmaganlar jiz’ya to‘lagan.")
t.MUL([("Arablar bilan mahalliy zodagonlar o‘rtasida quda-andachilik aloqalari o‘rnatildi.", True),
       ("Balx, Xuttalon, Chag‘oniyon, Choch va Sug‘d aholisining katta qismini turkiylar tashkil etgan.", True),
       ("Arablar g‘alabasi faqat xalifalik qudrati natijasi edi.", False)],
      "III noto‘g‘ri: asosiy sabab Turon aholisining birlasha olmaganligi edi.")
t.CHR("Voqealarni xronologik tartibda joylashtiring.", ["arablar Marvni egalladi", "Maymurg‘ga ilk hujum", "Chag‘oniyonga hujum", "Poykand va Romitan egallandi", "Qutayba yurishlarining boshlanishi", "G‘urak va Divashtich qo‘zg‘oloni"],
      "651 → 654 → 667 → 673 → 705 → 720.")
t.MATCH("Shaxslarni faoliyati bilan moslashtiring.", ["Qutayba ibn Muslim", "Ubaydulloh ibn Ziyod", "Divashtich", "Ashros"],
        ["705–715-yillarda Movarounnahrni bosib olgan", "Poykand va Romitanni olib, 4 ming asir olgan", "arablarga qarshi kurashgan Panjikent hokimi", "musulmonlardan xiroj va jiz’ya olmaslikka qaror qilgan noib", "Turkash xoqoni"], 'abcd',
        "Qutayba – 705–715; Ubaydulloh – Poykand; Divashtich – Panjikent; Ashros – soliq qarori.")
t.VENN("Movarounnahr", "Xuroson",
       [("«daryoning narigi tomoni»", 1), ("Qutayba 705–715-yillarda bosib olgan", 1),
        ("markazi Marv", 2), ("651-yildan arablar qo‘lida", 2),
        ("arab xalifaligi tarkibiga kirgan", 3)],
       "Ikkalasi arab xalifaligi tarkibiga kirgan.")
t.MAPN('ca', ['Marv', 'Termiz', 'Samarqand', 'Toshkent'], "651-yilda arablar egallagan, Xurosonning markazi bo‘lgan shahar xaritada qaysi raqamda?",
       "Marv.")
