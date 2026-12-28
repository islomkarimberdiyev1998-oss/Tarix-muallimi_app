"""«Susambil» (o'zbek xalq ertagi): sahnalar. Rasmlar – vidIQ (2 ta varaq, 12 kadr; yana 2 ta varaq C, D qo'shiladi).
A: https://ai-thumbnails.s3.amazonaws.com/editor/f14eb6b8-8239-4e4d-8113-f402bdb5347d/b1011643-0ebe-48c3-856c-19b7f16f4a30.jpeg
B: https://ai-thumbnails.s3.amazonaws.com/editor/f14eb6b8-8239-4e4d-8113-f402bdb5347d/3195324b-223d-40c6-8eb1-afaa59989ab8.jpeg"""
N,E,X,H,S,A,B='nexhsab'  # hikoyachi, eshak, xo'roz, ho'kiz, sichqon, ari, bo'ri
VOX={'n':('-6%','+8Hz'),'e':('-4%','-22Hz'),'x':('+8%','+44Hz'),'h':('-14%','-48Hz'),'s':('+10%','+75Hz'),'a':('+14%','+95Hz'),'b':('+0%','-55Hz')}
SHOTS=[
('A1',(835,520,1560),(835,640,1560),[(N,"Assalomu alaykum, aziz bolajonlar! Bugungi ertagimizning nomi – Susambil."),(N,"Bor ekan-u, yo'q ekan, bir qishloqda mehnatkash eshak yashagan ekan. U ertadan kechgacha og'ir qoplarni tashir, lekin hech kim unga rahmat ham demas ekan.")],.5),
('A1',(1080,760,900),(1080,740,1050),[(E,"Uf, belim og'rib ketdi... Uzoqda Susambil degan joy bor emish. U yerda maysalar ko'm-ko'k, suvlari shirin emish. Men o'sha yoqqa ketaman!")],.5),
('A2',(835,620,1560),(835,500,1560),[(N,"Eshak yo'lga tushibdi. Yura-yura, devor ustida o'tirgan xo'rozni uchratibdi.")],.4),
('A2',(1200,380,900),(1180,420,1000),[(X,"Qu-qu-qu-qu! Eshakvoy, qayoqqa ketyapsan?")],.3),
('A2',(700,480,950),(800,460,1300),[(E,"Susambilga! U yer juda go'zal, hamma ahil yashaydi."),(X,"Meni ham olib ket! Men sizlarni har tongda uyg'otaman."),(E,"Yur, birga boramiz!")],.6),
('A3',(835,520,1560),(900,560,1450),[(N,"Endi ular ikki kishi bo'libdi. Dala chetiga kelishsa, daraxt tagida charchagan ho'kiz yotgan ekan.")],.4),
('A3',(1160,620,950),(1140,600,1050),[(H,"Kun bo'yi yer haydadim, juda holdan toydim. Sizlar qayoqqa?"),(E,"Susambilga! Biz bilan yur, ho'kizjon!"),(H,"Mayli, do'stlar. Menda kuch ko'p, og'ir ishni o'zim qilaman.")],.6),
('A4',(835,620,1560),(700,600,1300),[(N,"Uch do'st o'rmonga yetib boribdi. To'nka ustida do'ppi kiygan sichqoncha turgan ekan. Yonidagi daraxtda esa asalarilar yashar ekan.")],.4),
('A4',(420,620,820),(440,640,900),[(S,"Meni ham olib ketinglar! Men kichkinaman, lekin juda epchilman!"),(A,"Bizni ham! Biz shirin asal beramiz!")],.4),
('A4',(1080,640,1150),(1060,620,1250),[(H,"Do'st kichik bo'lsa ham, do'st-da! Yuringlar, hammamiz birga boramiz.")],.6),
('A5',(835,500,1560),(835,620,1560),[(N,"Do'stlar kun yurishibdi, tun yurishibdi. Tog'lardan oshib, soylardan kechib o'tishibdi. Charchaganini ho'kiz ustiga mindirib olar ekan.")],.4),
('A5',(960,360,900),(1000,380,1000),[(S,"Voy, ho'kiz akaning ustidan hamma yoq ko'rinarkan!"),(X,"Qu-qu-qu-qu! Oldinga, do'stlar! Susambil yaqin!")],.6),
('A6',(1000,420,1100),(835,520,1560),[(N,"Va nihoyat, Susambil! Sharqirab oqqan sharshara, ko'm-ko'k maysa, shoxlari egilgan olma va o'rikzorlar.")],.4),
('A6',(835,820,1400),(835,760,1560),[(E,"Yashasin! Yetib keldik!"),(N,"Do'stlar quvonchdan sakrab, kulib, o'ynab ketishibdi.")],.6),
('B1',(835,520,1560),(835,700,1560),[(N,"Keyin ular birgalashib uy qurishibdi. Ho'kiz yog'och tashibdi, eshak g'isht olib kelibdi, sichqoncha somon yig'ibdi.")],.3),
('B1',(1150,300,850),(1100,420,1100),[(X,"Men tomni tekshirdim. Zo'r chiqdi!"),(N,"debdi xo'roz. Birga qilingan ish tez bitar ekan.")],.6),
('B2',(835,560,1560),(835,680,1450),[(N,"Kechqurun hamma dasturxon atrofida yig'ilibdi. Shirin olma, issiq non va asal!"),(H,"Mana shu – haqiqiy baxt, do'stlar.")],.6),
('B3',(640,460,1100),(835,560,1560),[(N,"Lekin qo'shni tepalikda och bo'rilar yashar ekan. Ular uzoqdan uychaning chirog'ini ko'rib qolishibdi.")],.4),
('B3',(620,420,950),(600,460,1050),[(B,"Hmm... U yerda kimdir bor. Yuringlar, qo'rqitib, uylarini tortib olamiz!")],.6),
('B4',(835,560,1560),(600,560,1300),[(N,"Yarim tunda bir bo'ri eshikni sekin ochibdi. G'iy-y-yq...")],.6),
('B4',(420,680,820),(440,680,760),[(B,"Hoy, bu uy endi bizniki!")],.3),
('B4',(1080,620,1100),(1060,640,1200),[(S,"Turinglar, do'stlar! Bo'ri keldi!"),(H,"Qo'rqmanglar! Biz birgamiz!"),(E,"Hammamiz baravar shovqin solamiz! Bir, ikki, uch!")],.6),
('B5',(835,560,1560),(900,620,1450),[(N,"Eshak hangrabdi, ho'kiz mo'rabdi, xo'roz tomga chiqib qichqiribdi: qu-qu-qu-qu! Asalarilar esa g'uvillab, bo'rilarni quva ketibdi!")],.3),
('B5',(1050,840,1050),(1000,780,1250),[(B,"Voy, qochdik! U yerda yuzta bahodir bor ekan!"),(N,"Bo'rilar shunchalik tez qochibdiki, orqasiga ham qarashmabdi. Shundan keyin ular Susambilga sira yo'lamabdi.")],.6),
('B2',(560,480,1000),(835,600,1500),[(N,"Do'stlar bir-biriga qarab, qah-qah urib kulishibdi."),(S,"Eng kichigimiz ham, eng kattamiz ham kerak ekan-da!"),(H,"To'g'ri, sichqonjon. Birlashgan kuchli bo'ladi.")],.6),
('B6',(835,520,1560),(835,700,1560),[(N,"Shundan beri ular Susambilda ahil va baxtli yashar ekan.")],.3),
('B6',(900,720,1200),(835,640,1560),[(N,"Aziz bolajonlar, do'stlar birga bo'lsa, hech qanday qiyinchilik qo'rqinchli emas ekan. Sizga qaysi qahramon yoqdi: eshakmi, xo'rozmi, ho'kizmi, sichqonchami yoki asalarilarmi? Ertagimiz tugadi, xayr, bolajonlar!")],2.5),
]
