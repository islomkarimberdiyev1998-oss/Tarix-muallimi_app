"""«Susambil» (o'zbek xalq ertagi): sahnalar. Rasmlar – vidIQ (4 ta varaq, 24 kadr; in/D.json – keng kadrlar kesimi, nusxasi susambil_D.json).
A: https://ai-thumbnails.s3.amazonaws.com/editor/f14eb6b8-8239-4e4d-8113-f402bdb5347d/b1011643-0ebe-48c3-856c-19b7f16f4a30.jpeg
B: https://ai-thumbnails.s3.amazonaws.com/editor/f14eb6b8-8239-4e4d-8113-f402bdb5347d/3195324b-223d-40c6-8eb1-afaa59989ab8.jpeg
C: https://ai-thumbnails.s3.amazonaws.com/editor/f14eb6b8-8239-4e4d-8113-f402bdb5347d/e83e2e95-da1e-477b-957f-d24cb1564a62.jpeg
D: https://ai-thumbnails.s3.amazonaws.com/editor/f14eb6b8-8239-4e4d-8113-f402bdb5347d/8d6d5dda-1eb2-45c3-a2f6-4d864939523c.jpeg"""
N,E,X,H,S,A,B='nexhsab'  # hikoyachi, eshak, xo'roz, ho'kiz, sichqon, ari, bo'ri
VOX={'n':('-6%','+8Hz'),'e':('-4%','-22Hz'),'x':('+8%','+44Hz'),'h':('-14%','-48Hz'),'s':('+10%','+75Hz'),'a':('+14%','+95Hz'),'b':('+0%','-55Hz')}
# kamera va nuqtalar 1000x787 px kadrda beriladi (keng D kadrlar – 1000x563)
Z=1.584;q=lambda x,y,w:(x*Z+42,y*Z+38,w*Z)
SHOTS=[(p,q(*a),q(*b),g,d) for p,a,b,g,d in [
('A1',(500,290,985),(500,420,985),[(N,"Assalomu alaykum, aziz bolajonlar! Bugungi ertagimizning nomi – Susambil."),(N,"Bor ekan-u, yo'q ekan, bir qishloqda mehnatkash eshak yashagan ekan.")],.3),
('A1',(640,440,640),(660,470,560),[(N,"U ertadan kechgacha og'ir qoplarni tashir, lekin hech kim unga rahmat ham demas ekan."),(E,"Uf, belim og'rib ketdi...")],.5),
('C2',(500,300,985),(560,300,800),[(E,"Uzoqda Susambil degan joy bor emish. Maysalari ko'm-ko'k, suvlari shirin emish. Men o'sha yoqqa ketaman!")],.5),
('C1',(500,420,985),(520,340,850),[(N,"Shunday qilib, eshak erta tongda qishloqdan chiqib, yo'lga tushibdi. Yuklar yo'q, yelkasi yengil, ko'ngli quvnoq ekan.")],.5),
('A2',(500,300,985),(520,281,960),[(N,"Yura-yura, devor ustida o'tirgan xo'rozni uchratibdi.")],.3),
('A2',(720,190,560),(700,190,620),[(X,"Qu-qu-qu-qu! Eshakvoy, qayoqqa ketyapsan?")],.3),
('A2',(400,300,620),(530,262,900),[(E,"Susambilga! U yer juda go'zal, hamma ahil yashaydi."),(X,"Meni ham olib ket! Men sizlarni har tongda uyg'otaman.")],.4),
('C3',(500,440,985),(500,310,985),[(E,"Yur, birga boramiz!"),(N,"Ikki do'st bug'doyzor oralab, qo'shiq aytib ketaveribdi.")],.5),
('A3',(500,350,985),(560,400,860),[(N,"Dala chetiga kelishsa, daraxt tagida charchagan ho'kiz yotgan ekan.")],.3),
('A3',(690,400,600),(680,390,680),[(H,"Kun bo'yi yer haydadim, juda holdan toydim. Sizlar qayoqqa?"),(E,"Susambilga! Biz bilan yur, ho'kizjon!")],.4),
('C4',(500,282,985),(490,255,890),[(H,"Mayli, do'stlar! Menda kuch ko'p, og'ir ishni o'zim qilaman."),(N,"Eshak bilan xo'roz quvonganidan sakrab yuborishibdi.")],.5),
('A4',(500,400,985),(420,370,860),[(N,"Uch do'st o'rmonga yetib boribdi. To'nka ustida do'ppi kiygan sichqoncha turgan ekan. Yonidagi daraxtda esa asalarilar yashar ekan.")],.3),
('A4',(270,330,520),(290,300,580),[(S,"Meni ham olib ketinglar! Men kichkinaman, lekin juda epchilman!"),(A,"Bizni ham! Biz shirin asal beramiz!")],.3),
('A4',(720,260,560),(700,330,700),[(H,"Do'st kichik bo'lsa ham, do'st-da! Yuringlar, hammamiz birga boramiz.")],.5),
('A5',(500,281,985),(500,330,985),[(N,"Do'stlar tog'lardan oshib, uzoq yo'l yurishibdi. Charchaganini ho'kiz ustiga mindirib olar ekan.")],.3),
('A5',(620,165,540),(640,190,640),[(S,"Voy, ho'kiz akaning ustidan hamma yoq ko'rinarkan!")],.4),
('C5',(664,188,650),(664,245,650),[(N,"Yo'lda sharqiroq soy chiqibdi. Ho'kiz xo'roz bilan sichqonchani yelkasida olib o'tibdi."),(X,"Qu-qu-qu-qu! Oldinga, do'stlar!")],.5),
('C6',(325,340,520),(325,545,520),[(N,"Kech kirgach, do'stlar gulxan yoqib, dam olishibdi.")],.2),
('C6',(500,262,930),(500,262,870),[(N,"Osmonda yulduzlar charaqlar, oy ularga jilmayib turar ekan."),(E,"Do'stlar bilan yo'l ham qisqa bo'larkan...")],.6),
('D1',(500,282,975),(520,282,900),[(N,"Ertasi kuni tog' tepasiga chiqishsa, pastda ajoyib vodiy ko'rinibdi."),(E,"Qaranglar! Bu Susambil-ku!")],.4),
('D1r',(560,282,900),(500,282,975),[(N,"Sharqirab oqqan sharshara, ko'm-ko'k maysa, tip-tiniq ko'l...")],.4),
('A6',(500,260,985),(500,480,985),[(N,"Shoxlari egilgan olma va o'rikzorlar! Do'stlar quvonchdan sakrab, kulib, o'ynab ketishibdi.")],.4),
('D2',(500,282,975),(460,282,880),[(N,"Ko'l bo'yida o'tirib, shirin olmalardan to'yib yeyishibdi.")],.3),
('D2r',(500,282,975),(560,282,860),[(S,"Voy, bu olma o'zimdan ham katta-ku!"),(X,"Shoshilma, hammaga yetadi!")],.5),
('B1',(500,281,985),(500,400,985),[(N,"Keyin ular birgalashib uy qurishibdi. Ho'kiz yog'och tashibdi, eshak g'isht olib kelibdi, sichqoncha somon yig'ibdi.")],.3),
('B1',(700,180,620),(690,230,720),[(X,"Men tomni tekshirdim. Zo'r chiqdi!"),(N,"Birga qilingan ish tez bitar ekan.")],.5),
('B2',(500,360,985),(500,450,900),[(N,"Kechqurun hamma dasturxon atrofida yig'ilibdi. Shirin olma, issiq non va asal!"),(H,"Mana shu – haqiqiy baxt, do'stlar.")],.5),
('B3',(500,300,985),(500,430,985),[(N,"Lekin qo'shni tepalikda och bo'rilar yashar ekan. Ular uzoqdan uychaning chirog'ini ko'rib qolishibdi.")],.3),
('B3',(330,300,680),(330,290,620),[(B,"Hmm... U yerda kimdir bor. Yuringlar, qo'rqitib, uylarini tortib olamiz!")],.5),
('D3',(500,282,975),(520,282,920),[(N,"Bo'rilar oyoq uchida, sekin-sekin uyga yaqinlashibdi.")],.4),
('D3r',(440,282,860),(500,282,975),[(B,"Tss! Jim yuringlar, uyg'onib ketishmasin...")],.5),
('B4',(500,300,985),(330,300,640),[(N,"Bir bo'ri eshikni sekin ochibdi. G'iy-y-yq..."),(B,"Hoy, bu uy endi bizniki!")],.4),
('B4',(780,620,480),(780,610,440),[(S,"Turinglar, do'stlar! Bo'ri keldi!")],.2),
('B4',(690,300,700),(660,320,780),[(H,"Qo'rqmanglar! Biz birgamiz!"),(E,"Hammamiz baravar shovqin solamiz! Bir, ikki, uch!")],.4),
('D4',(500,282,975),(500,282,900),[(E,"I-a! I-a! I-a!"),(H,"Mu-u-u!"),(N,"Eshak hangrabdi, ho'kiz mo'rabdi.")],.3),
('D4r',(500,282,975),(560,282,860),[(S,"Taq-tuq! Taq-tuq! Taq-tuq!"),(N,"Sichqoncha mis qozonni qoshiq bilan uribdi.")],.3),
('B5',(330,190,640),(500,300,985),[(X,"Qu-qu-qu-qu!"),(N,"Xo'roz tomga chiqib qichqiribdi. Asalarilar esa g'uvillab, bo'rilarni quva ketibdi!")],.3),
('B5',(650,440,680),(600,440,780),[(B,"Voy, qochdik! U yerda yuzta bahodir bor ekan!")],.5),
('D5',(500,282,975),(500,282,900),[(N,"Bo'rilar katta tosh orqasiga yashirinib, dir-dir titrabdi."),(B,"Endi u yoqqa hech qachon bormaymiz!")],.4),
('D5r',(440,282,850),(500,282,975),[(N,"Shundan keyin ular Susambilga sira yo'lamabdi.")],.5),
('D6',(500,282,975),(560,282,860),[(N,"Tong otibdi. Do'stlar quchoqlashib, qah-qah urib kulishibdi."),(S,"Eng kichigimiz ham, eng kattamiz ham kerak ekan-da!"),(H,"To'g'ri, sichqonjon. Birlashgan kuchli bo'ladi.")],.5),
('B6',(500,280,985),(500,430,985),[(N,"Shundan beri ular Susambilda ahil va baxtli yashar ekan. Aziz bolajonlar, do'stlar birga bo'lsa, hech qanday qiyinchilik qo'rqinchli emas ekan.")],.3),
('B6',(640,420,700),(500,400,985),[(N,"Sizga qaysi qahramon yoqdi: eshakmi, xo'rozmi, ho'kizmi, sichqonchami yoki asalarilarmi? Ertagimiz tugadi, xayr, bolajonlar!")],2.5),
]]
k=lambda x,y,*a:(x*Z+42,y*Z+38)+tuple(v*Z for v in a)
R=lambda e,p,a,f,ph=0,w='sin':('R',k(*e),k(*p),a,f,ph,w)
M=lambda e,ax,ay,f,ph=0,w='sin':('M',k(*e),(ax*Z,ay*Z),0,f,ph,w)
NOD=lambda x,y,rx,ry,py,a=1.8,f=.28,ph=0:R((x,y,rx,ry),(x,py),a,f,ph)
ey=lambda *l:[k(*e) for e in l]
mo=lambda **d:{v:k(*m[:4])+(m[4] if len(m)>4 else 'o',) for v,m in d.items()}
po=lambda *l:[k(*a) for a in l]
GR=(70,170,120);TILLA=(80,190,230)
ari=lambda *l:[M((x,y,r,r),5+n%3,9,1.1+.17*n,n*1.3) for n,(x,y,r) in enumerate(l)]
P={
'A1':dict(sun=k(520,-60)+(.55,),cloud=1,fg=[NOD(690,470,130,150,330,2,.3),R((800,370,90,60),(750,350),5,.5),M((330,230,300,220),0,3,.6),R((50,520,40,130),(70,370),7,.5)],bg=[],eyes=ey((675,470,21,18),(751,478,12,17)),mouth={},birds=2,leaf=GR),
'A2':dict(sun=k(430,-60)+(.6,),cloud=1,fg=[NOD(400,280,130,130,400,2.2,.32),R((345,140,40,70),(350,200),6,.6),R((20,560,40,110),(30,430),7,.5),NOD(670,100,80,100,210,3,.45),R((880,150,110,130),(800,230),4,.55)],bg=[],eyes=ey((378,277,20,18),(655,88,12,12)),mouth=mo(e=(455,364,24,18),x=(632,120,16,17)),birds=2,leaf=GR),
'A3':dict(sun=k(150,-40)+(.55,),cloud=1,fg=[NOD(250,330,110,120,440,2.2,.32),NOD(425,450,60,70,540,3,.5),R((280,550,70,90),(330,560),5,.6),NOD(640,380,140,160,540,1.6,.24),M((760,560,230,160),0,-3,.22)],bg=[],eyes=ey((243,330,16,17),(297,318,10,14),(425,443,9,9),(586,370,12,17),(663,382,19,19)),mouth=mo(e=(280,427,19,20),h=(580,512,34,9,'c')),birds=2,leaf=GR),
'A4':dict(sun=k(560,-40)+(.5,),yaxlit=1,fg=[NOD(215,330,80,80,410,3,.4),R((310,385,40,40),(270,395),10,.8),R((120,390,35,35),(155,390),9,.8,1),NOD(590,350,100,130,480,2.2,.3),NOD(820,260,120,160,420,1.6,.26,1),NOD(740,460,70,80,560,3,.5),R((920,500,70,90),(870,560),5,.6)]+ari((345,180,45),(385,250,40),(395,310,25)),bg=[],eyes=ey((533,297,12,15),(604,312,18,18),(765,190,14,18),(850,195,18,20),(738,463,12,12),(222,322,13,14)),mouth=mo(s=(258,362,15,13),e=(545,420,36,22),h=(790,325,32,9,'c')),glow=k(120,130,90),birds=0,leaf=GR),
'A5':dict(sun=k(205,95)+(.8,),fg=[NOD(275,340,100,110,450,2.2,.4),NOD(790,330,140,150,480,1.6,.32),M((600,350,300,300),0,5,.6),NOD(580,80,60,70,170,3,.5),R((420,130,70,90),(480,190),5,.6),R((735,155,25,25),(700,170),12,.9),R((20,540,40,110),(30,430),7,.5)],bg=ari((830,55,45),(910,80,35)),eyes=ey((268,344,14,16),(315,327,11,14),(582,61,11,11),(674,112,10,12),(764,303,19,20),(844,300,14,18)),mouth=mo(e=(308,421,24,19),x=(605,82,14,13),s=(690,140,11,10),h=(825,436,34,9,'c')),birds=2,leaf=TILLA),
'A6':dict(sun=k(480,-50)+(.6,),yaxlit=1,cloud=1,fg=[NOD(220,390,130,130,520,2.4,.45),NOD(850,440,150,160,620,2,.4,1),NOD(440,510,80,80,590,3,.6),R((290,560,80,110),(390,600),7,1.1),R((570,520,50,110),(520,600),7,1.1,2),NOD(690,610,90,80,690,3,.6,1.5),M((440,650,120,150),0,-6,1.1,0,'abs')],bg=[],water=[po((575,88),(650,88),(615,295),(545,295))],pool=k(540,340,130,28),eyes=ey((440,490,12,13),(680,603,13,14)),mouth=mo(e=(270,440,42,28),h=(765,505,36,38),s=(652,645,16,12),x=(478,510,18,18)),birds=0,leaf=GR),
'B1':dict(sun=k(350,-60)+(.6,),yaxlit=1,cloud=1,fg=[NOD(310,300,120,120,400,1.8,.35),NOD(665,400,110,110,500,2.2,.4),M((680,590,80,70),0,5,.5),NOD(650,50,50,60,110,4,.6),R((790,60,60,80),(740,100),5,.6),NOD(885,620,90,80,700,3,.5),R((790,650,50,90),(830,690),5,.7)],bg=[],eyes=ey((293,277,16,17),(356,267,11,14),(662,388,15,16),(711,376,10,14),(888,613,14,14)),mouth=mo(h=(350,383,28,13),e=(695,480,22,17),x=(630,62,13,14),s=(862,647,15,12)),birds=0,leaf=GR),
'B2':dict(sun=k(495,110)+(.5,),yaxlit=1,yashil=0,fg=[NOD(250,360,120,130,480,2.2,.36),NOD(440,310,70,100,420,3,.5),NOD(680,330,140,150,500,1.8,.32,1),NOD(860,590,90,90,690,3,.5),R((785,650,40,40),(820,670),10,.8)],bg=[],eyes=ey((237,352,17,18),(292,333,12,16),(434,285,13,14),(636,283,12,17),(714,295,16,19),(860,573,16,17)),mouth=mo(e=(285,452,24,20),h=(662,427,32,19),x=(465,315,15,15),s=(820,625,16,14)),fire=k(950,380),steam=k(200,560),glow=k(530,560,90),birds=0),
'B3':dict(sun=k(822,92)+(.6,),night=1,fg=[NOD(140,280,90,90,370,2.2,.4),NOD(375,210,90,100,310,2.2,.36,1),NOD(540,240,85,95,340,2.2,.42,2),NOD(300,410,100,110,510,2.4,.45)],bg=[],eyes=ey((358,193,15,12),(521,237,13,13),(116,272,14,13),(276,404,16,13),(330,398,10,14)),mouth=mo(b=(300,486,26,20)),win=[k(726,610),k(868,615)],steam=k(890,430),birds=0,leaf=(90,120,60)),
'B4':dict(sun=k(173,115)+(.55,),night=1,tinch=1,yaxlit=1,yashil=0,fg=[NOD(185,320,85,120,430,2.6,.35),NOD(500,340,120,130,470,2,.5),NOD(790,290,140,170,470,1.6,.4,1),NOD(820,610,110,100,700,2.6,.6),R((685,690,35,40),(720,710),12,1.1)],bg=[],eyes=ey((162,300,17,16),(217,300,10,14),(476,305,12,15),(548,332,18,20),(744,238,14,18),(838,252,20,22),(756,583,14,14),(812,605,20,20)),mouth=mo(b=(195,397,20,22),s=(767,668,19,17),h=(778,405,42,17),e=(472,448,34,18)),win=[k(912,105)],birds=0),
'B5':dict(sun=k(560,-60)+(.4,),night=1,tinch=1,yaxlit=1,fg=[M((390,470,170,170),7,-8,1.9,0,'abs'),M((570,450,110,130),7,-8,2.1,1,'abs'),M((780,500,230,220),9,-10,1.8,2,'abs'),NOD(230,60,60,60,120,4,.8),R((125,80,75,90),(190,110),9,1.5),R((315,80,60,90),(265,110),9,1.5,3.1)]+ari((490,310,40),(565,265,35),(680,290,55),(725,170,45),(835,225,60),(910,290,45),(935,390,35),(465,395,30)),bg=[],eyes=ey((236,34,10,10)),mouth=mo(x=(250,55,14,14),b=(840,545,42,48)),win=[k(100,397),k(212,395)],steam=k(300,690),birds=0),
'B6':dict(sun=k(400,-40)+(.65,),cloud=1,fg=[NOD(300,370,120,140,490,2,.3),R((165,230,50,90),(200,310),5,.5),NOD(670,360,150,150,500,1.6,.26,1),NOD(515,510,70,80,590,3,.45),NOD(850,580,90,80,660,3,.5),R((755,615,35,35),(790,640),11,.9),R((930,660,40,35),(890,660),11,.9,1),R((340,620,80,90),(390,650),5,.6)],bg=ari((520,45,40),(420,110,30),(635,45,30)),water=[po((830,75),(912,75),(885,280),(815,280))],eyes=ey((276,344,19,19),(340,327,12,17),(602,322,13,17),(688,332,18,20),(513,493,13,13),(860,582,14,15)),mouth=mo(e=(330,460,28,22),h=(642,447,36,27),x=(540,520,17,18),s=(825,626,16,15)),birds=1,leaf=TILLA),
'C1':dict(sun=k(560,-50)+(.6,),cloud=1,fg=[NOD(590,280,120,140,410,2.4,.5),R((510,590,60,90),(500,520),7,.9),R((200,520,40,90),(220,410),9,.8),M((400,420,220,180),0,-5,.9,0,'abs')],bg=[],eyes=ey((563,266,18,18),(624,248,11,14)),mouth=mo(e=(617,372,27,22)),birds=2,leaf=GR),
'C2':dict(sun=k(860,-20)+(.7,),cloud=1,fg=[NOD(530,190,140,140,330,2.2,.28),R((350,110,60,80),(390,170),5,.5),R((465,50,30,60),(465,110),6,.6),R((105,520,40,110),(125,390),8,.5)],bg=[],eyes=ey((480,177,20,20),(531,138,10,13)),mouth=mo(e=(575,250,27,16)),birds=3,leaf=GR),
'C3':dict(sun=k(560,-40)+(.65,),cloud=1,fg=[NOD(400,240,120,130,360,2.4,.45),R((70,500,40,90),(85,390),8,.6),NOD(750,360,75,90,450,3,.6),R((550,430,90,130),(610,500),5,.7),M((700,500,130,180),0,-5,.9,0,'abs'),M((250,430,200,170),0,-4,.8,1,'abs')],bg=[],eyes=ey((371,217,18,17),(431,204,11,14),(752,363,12,13)),mouth=mo(e=(418,325,25,20),x=(785,388,17,16)),birds=2,leaf=TILLA),
'C4':dict(sun=k(420,-60)+(.65,),cloud=1,fg=[NOD(300,240,110,110,350,2.6,.6),M((230,430,190,230),0,-10,.9,0,'abs'),NOD(580,150,150,170,320,1.8,.4),NOD(830,360,70,80,440,3,.7),M((860,470,130,200),0,-12,1.1,1,'abs'),R((730,410,45,90),(780,460),9,1.6),R((950,420,60,100),(890,460),9,1.6,3.1),R((40,370,40,80),(50,430),9,.9)],bg=ari((365,40,30),(820,170,30)),eyes=ey((510,103,11,15),(602,115,17,19),(820,338,10,11)),mouth=mo(h=(530,235,38,26),x=(790,360,16,15),e=(355,275,32,20)),birds=2,leaf=GR),
'C5':dict(sun=k(620,-40)+(.55,),cloud=1,fg=[NOD(820,350,130,140,490,2.2,.5),NOD(540,320,130,130,440,1.6,.4),M((640,560,230,180),0,-6,1,0,'abs'),NOD(470,60,60,70,130,3,.6),NOD(565,110,50,60,170,3,.6,1),R((625,140,20,25),(600,155),12,1),R((835,640,50,80),(790,610),6,1)],bg=[],water=[po((755,170),(810,170),(780,235),(735,235)),po((950,230),(998,230),(960,345),(905,345))],eyes=ey((473,55,11,11),(565,103,10,11),(517,292,15,17),(585,292,13,17),(804,357,19,19),(871,342,11,16)),mouth=mo(x=(492,75,15,14),h=(558,403,32,9),e=(860,465,30,20)),pool=k(700,700,200,26),birds=1,leaf=GR),
'C6':dict(sun=k(617,102)+(.35,),night=1,yaxlit=1,yashil=0,fg=[NOD(330,330,150,170,520,1.4,.2),NOD(730,390,130,140,530,1.6,.22,1),M((470,560,110,140),4,-6,1.3)],bg=[],eyes=[],mouth=mo(e=(680,490,30,18),h=(410,445,34,14)),fire=k(495,560),birds=0),
'D1':dict(sun=k(620,-40)+(.6,),cloud=1,fg=[NOD(300,240,90,100,340,2,.32),NOD(450,180,110,120,310,1.6,.26,1),NOD(665,330,60,70,410,3,.5),R((735,395,40,50),(710,430),8,.7),NOD(805,430,55,45,470,3,.6),R((520,410,80,90),(570,430),5,.6)],bg=[],eyes=ey((283,234,14,15),(451,176,15,16),(669,325,10,11)),mouth=mo(e=(326,300,22,17),h=(500,258,30,20),x=(692,337,14,13)),birds=3,leaf=GR),
'D1r':dict(sun=k(480,-40)+(.6,),cloud=1,fg=[NOD(230,330,60,70,410,3,.5),R((300,395,40,50),(275,430),8,.7),NOD(370,430,55,45,470,3,.6),R((85,410,80,90),(135,430),5,.6)],bg=[],water=[po((670,103),(745,103),(715,310),(630,310))],pool=k(640,360,150,30),eyes=ey((234,325,10,11)),mouth={},birds=3,leaf=GR),
'D2':dict(sun=k(420,-60)+(.55,),yaxlit=1,fg=[NOD(270,240,140,140,380,1.8,.32),NOD(670,220,130,140,370,2.2,.55),NOD(890,200,70,80,290,3,.5)],bg=[],pool=k(440,240,60,14),eyes=ey((246,236,18,19),(311,212,12,16),(886,206,12,13)),mouth=mo(h=(323,330,36,20)),birds=0,leaf=GR),
'D2r':dict(sun=k(620,-60)+(.55,),yaxlit=1,fg=[NOD(230,220,120,130,370,2.2,.55),NOD(455,200,70,80,290,3,.5),R((660,330,70,110),(600,350),5,.6),NOD(860,420,90,75,490,3,.5),M((752,495,60,60),0,4,.5)],bg=[],pool=k(800,235,110,22),eyes=ey((451,206,12,13),(845,405,14,15)),mouth=mo(x=(428,240,15,14),s=(812,436,17,13)),birds=0,leaf=GR),
'D3':dict(sun=k(560,-40)+(.45,),night=1,yaxlit=1,fg=[NOD(350,220,90,90,310,2.4,.5),NOD(610,200,90,95,300,2.4,.5,1),NOD(900,230,85,90,320,2.4,.5,2),M((180,350,130,120),3,-6,.9,0,'abs'),M((470,350,130,120),3,-6,.9,1,'abs'),M((740,350,120,120),3,-6,.9,2,'abs'),R((70,240,45,60),(85,290),8,.6)],bg=[],eyes=ey((330,213,14,13),(597,194,13,12),(884,223,14,13)),mouth=mo(b=(915,287,24,16)),birds=0),
'D3r':dict(sun=k(480,-40)+(.4,),night=1,yaxlit=1,fg=[NOD(270,230,90,90,320,2.4,.5),M((110,350,120,120),3,-6,.9,2,'abs'),R((290,365,45,30),(230,360),6,.8)],bg=[],eyes=ey((270,223,14,13)),mouth=mo(b=(301,287,24,16)),win=[k(688,285),k(855,280),k(965,270)],birds=0),
'D4':dict(sun=k(1010,120)+(.5,),yaxlit=1,yashil=0,fg=[R((420,170,150,170),(330,330),3.5,1.1),R((190,205,70,50),(255,190),9,1.6),R((830,170,170,180),(790,330),2.6,.9,1),R((630,205,60,50),(690,190),9,1.5,1),M((800,460,190,90),0,-4,.9)],bg=[],eyes=[],mouth=mo(e=(468,205,42,56),h=(865,205,52,58)),birds=0),
'D4r':dict(sun=k(530,120)+(.6,),yaxlit=1,yashil=0,fg=[R((260,170,170,180),(220,330),2.6,.9,1),R((390,170,45,45),(350,170),9,1.5),NOD(670,330,100,85,410,3.5,1.2),R((515,300,50,80),(560,390),16,2.2),M((780,470,90,80),0,5,2.2,0,'abs')],bg=[],eyes=[],mouth=mo(h=(297,205,52,58),s=(612,365,26,24)),win=[k(530,120)],birds=0),
'D5':dict(sun=k(900,-20)+(.45,),night=1,yaxlit=1,fg=[M((270,170,100,110),3,1,6),M((440,150,90,80),3,1,6.5,1),M((610,190,90,80),3,1,6.2,2),M((760,230,110,120),3,1,6.8,3),R((930,390,50,60),(900,440),8,1.2)],bg=[],eyes=ey((268,154,15,16),(421,143,13,14),(473,136,9,13),(585,177,10,14),(632,181,13,14),(727,201,10,14),(773,213,13,14)),mouth=mo(b=(740,274,24,17)),birds=0),
'D5r':dict(sun=k(800,88)+(.65,),night=1,yaxlit=1,fg=[M((180,190,80,80),3,1,6.2,2),M((330,230,110,120),3,1,6.8,3),R((495,390,50,60),(465,440),8,1.2)],bg=[],eyes=ey((135,177,10,14),(182,181,13,14),(278,201,10,14),(323,213,13,14)),mouth={},birds=0),
'D6':dict(sun=k(480,-60)+(.65,),yaxlit=1,fg=[NOD(380,190,150,170,350,1.8,.5),NOD(700,170,180,180,350,1.6,.45,1),NOD(550,300,60,80,380,3,.7),R((420,430,80,70),(500,440),6,1),R((680,410,60,60),(620,440),6,1,2),NOD(810,390,100,80,470,3,.7,1),R((900,475,35,30),(860,485),10,1)],bg=[],eyes=[],mouth=mo(e=(447,285,32,32),h=(665,250,48,44),s=(752,430,20,18),x=(580,325,18,15)),win=[],birds=0,leaf=GR),
}
KAYF=lambda i:{'C6':'m','B3':'m','D3':'m','D3r':'m','D4':'t','D4r':'t','B5':'t'}.get(SHOTS[i][0],'q')
TUN=('C6','B3','D3','D3r','B4','D5','D5r');OLOV=();SEHR=[]
