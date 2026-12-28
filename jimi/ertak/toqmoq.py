"""«Ur, to‘qmoq!» (o'zbek xalq ertagi): sahnalar. Rasmlar – vidIQ (2 ta varaq, 12 kadr)."""
N,B,L,Y,J,K='nblyjk'  # hikoyachi, bobo, laylak, yashil yigit, jigarrang yigit, kampir (xotini)
VOX={'n':('-6%','+8Hz'),'b':('-10%','-42Hz'),'l':('-4%','+40Hz'),'y':('+8%','+14Hz'),'j':('+8%','-6Hz'),'k':('-4%','-16Hz')}
SHOTS=[
('A2',(835,620,1560),(835,540,1500),[(N,"Assalomu alaykum, aziz bolajonlar! Bugun sizga «Ur, to'qmoq» ertagini aytib beraman. Qulay o'tirib oling!"),(N,"Bor ekan-u, yo'q ekan, qadim zamonda bir mehnatkash bobo bilan momo yashagan ekan. Bobo har kuni dalada ishlar, bug'doy ekar ekan.")],.6),
('A1',(835,488,1560),(835,560,1560),[(N,"Bir kuni bobo hovuz bo'yida bir oppoq laylakni ko'ribdi. Laylakning oyog'i arqonga o'ralib qolgan ekan.")],.4),
('A1',(700,520,1000),(760,600,1100),[(B,"Voy, bechora laylak! Qo'rqma, hozir seni qutqaraman."),(N,"debdi bobo. U arqonni sekin yechib yuboribdi.")],.4),
('A1',(1150,310,900),(1130,350,1050),[(L,"Rahmat, mehribon bobo! Men oddiy laylak emasman. Ertaga tepalikdagi uyimga keling, sizga sovg'a beraman.")],.5),
('A2',(900,420,1100),(835,520,1500),[(N,"Laylak qanotlarini keng yozib, osmonga uchibdi. Bobo esa qo'l silkib qolibdi."),(B,"Xayr, laylakjon! Oq yo'l!")],.6),
('A3',(835,640,1560),(835,560,1400),[(N,"Ertasi kuni bobo tepalikka boribdi. Katta daraxtda laylakning uyasi bor ekan. Laylak unga bir ko'zacha beribdi.")],.4),
('A3',(850,420,1100),(700,560,1300),[(L,"Bobojon, bu sehrli ko'zacha. Qayna, ko'zacha, desangiz, ichidan tilla tangalar chiqadi."),(B,"Rahmat, laylakjon!")],.6),
('A4',(835,500,1560),(835,640,1560),[(N,"Yo'l uzoq ekan, kech kiribdi. Bobo bir hovlida tunab qolibdi. U yerda ikki ayyor yigit yashar ekan.")],.3),
('A4',(700,640,1200),(900,960,1000),[(B,"Qayna, ko'zacha!"),(N,"debdi bobo. Shunda ko'zachadan yaltiroq tangalar shildirab to'kilibdi!")],.5),
('A4',(1200,330,900),(1200,300,800),[(Y,"Voy-bo'! Bu ko'zacha sehrli ekan!"),(J,"Jim! Bobo uxlasin, keyin almashtirib qo'yamiz.")],.5),
('A5',(850,560,1480),(780,520,1200),[(N,"Kechasi yigitlar ko'zachani oddiy ko'zachaga almashtirib qo'yishibdi. Bobo uyiga kelib, qayna, ko'zacha, debdi. Lekin hech narsa chiqmabdi.")],.3),
('A5',(1180,400,900),(1160,420,1000),[(K,"Mayli, dadasi, xafa bo'lmang. Yaxshilik baribir qaytadi.")],.6),
('A6',(1000,340,960),(900,385,1200),[(N,"Bobo yana laylakning oldiga boribdi. Laylak unga gulli dasturxon beribdi."),(L,"Ochil, dasturxon, deng, bobojon!")],.4),
('A6',(700,880,1100),(800,760,1400),[(B,"Ochil, dasturxon!"),(N,"debdi bobo. Dasturxon ochilib, ustida issiq palov, yumshoq non, shirin uzum va qovun paydo bo'libdi!")],.6),
('B1',(835,560,1560),(760,600,1500),[(N,"Qaytishda bobo yana o'sha hovlida tunabdi. U charchab, qattiq uxlab qolibdi.")],.3),
('B1',(1250,430,900),(1290,380,800),[(N,"Yigitlar esa oyoq uchida kelib, sehrli dasturxonni ham olib ketishibdi."),(Y,"Tss! Sekin yur, uyg'onib ketmasin!")],.6),
('A5',(650,500,1000),(850,520,1300),[(N,"Ertalab bobo uyiga kelib, dasturxonni yozibdi. Ochil, dasturxon, debdi. Lekin non ushog'i ham chiqmabdi."),(B,"Eh, momosi! Nimadir joyida emas. Buni laylakdan so'rayman.")],.5),
('B2',(1050,400,1150),(835,560,1560),[(N,"Bobo hammasini tushunibdi va laylakka aytib beribdi. Laylak bu safar unga naqshli to'qmoq beribdi."),(L,"Bobojon, ayyorlarga shu to'qmoq saboq beradi. Ur, to'qmoq, desangiz, ishga tushadi. Bas, to'qmoq, desangiz, to'xtaydi.")],.5),
('B2',(480,600,900),(560,600,1050),[(B,"Rahmat, dono laylak! Endi nima qilishni bilaman.")],.6),
('B3',(800,330,1000),(835,560,1560),[(N,"Bobo hovliga kelib, yigitlardan sovg'alarini so'rabdi. Ular esa, bilmaymiz, deb yolg'on gapirishibdi."),(B,"Unday bo'lsa... ur, to'qmoq!")],.7),
('B3',(1130,760,1100),(1000,700,1400),[(N,"To'qmoq havoga uchib, yigitlarni hovli bo'ylab quvlay ketibdi! Ular qochibdi, to'qmoq quvibdi. Taq-tuq, taq-tuq!"),(Y,"Voy, bobojon! To'xtating! Hammasini qaytaramiz!")],.5),
('B4',(560,380,1000),(620,420,1150),[(B,"Bas, to'qmoq!"),(N,"debdi bobo. To'qmoq darrov uning qo'liga qaytib kelibdi.")],.4),
('B4',(1050,800,1100),(835,640,1560),[(N,"Yigitlar uyalib, bosh egishibdi. Ko'zacha bilan dasturxonni qaytarib berishibdi."),(J,"Bizni kechiring, bobojon. Endi birovning narsasini hech qachon olmaymiz."),(B,"Xatosini tushungan kishi kechiriladi, bolalarim.")],.6),
('B4',(1000,850,1000),(835,700,1400),[(N,"Yigitlar shu kundan boshlab halol yashashga so'z berishibdi. Bobo ularni erta bilan mehmonga taklif qilibdi.")],.5),
('B5',(835,620,1560),(800,420,1250),[(N,"Bobo sovg'alarni olib, uyiga qaytibdi. Momo uni quvonib kutib olibdi."),(K,"Voy, xush kelibsiz, dadasi! Yaxshilik qaytdi-ya!")],.6),
('B6',(835,780,1560),(600,780,1050),[(N,"Bobo butun qishloqni mehmonga chaqiribdi. Ochil, dasturxon, desa, hammaga yetadigan osh chiqibdi.")],.3),
('B6',(1280,480,860),(1290,470,840),[(N,"Haligi ikki yigit ham endi halol ishlab, mehmonlarga choy tashir ekan.")],.3),
('B6',(1000,700,1300),(835,660,1560),[(N,"Aziz bolajonlar, yaxshilik qilsang, yaxshilik qaytadi. Birovning narsasini esa so'ramasdan olmaymiz. Sizga qaysi sovg'a yoqdi: ko'zachami, dasturxonmi yoki to'qmoqmi? Ertagimiz tugadi, xayr, bolajonlar!")],2.5),
]

# --- harakat: koordinatalar 1000 px kenglikdagi kichraytirilgan kadrda, k() – asl o'lchamga
Z=1.696;k=lambda *a:tuple(x*Z for x in a)
R=lambda e,p,a,f,ph=0,q='sin':('R',k(*e),k(*p),a,f,ph,q)
M=lambda e,ax,ay,f,ph=0,q='sin':('M',k(*e),(ax,ay),0,f,ph,q)
NOD=lambda x,y,rx,ry,py,a=1.8,f=.28,ph=0:R((x,y,rx,ry),(x,py),a,f,ph)
ey=lambda *l:[k(*e) for e in l]
mo=lambda **d:{v:k(*m[:4])+(m[4],) for v,m in d.items()}
GR=(70,170,120)
yig=[M((800,350,220,260),6,-6,.8,0,'abs'),NOD(705,180,60,80,250,2.5,.6),NOD(845,180,60,80,250,2.5,.6,1),M((775,400,90,100),5,0,.7)]
bola=[NOD(735,560,80,85,650,3,.6),NOD(845,540,75,85,630,3,.55,1.5),R((625,680,60,60),(660,740),7,1)]
P={
'A1':dict(sun=k(480,-60)+(.55,),cloud=1,fg=[NOD(395,240,100,110,350,1.8,.3),R((590,560,110,80),(430,430),2.2,.55),R((650,120,90,120),(690,240),4,.4),M((790,360,140,150),0,4,.35),M((200,430,170,220),0,-4,.28)],bg=[],
  eyes=ey((413,273,9,6),(457,272,8,6),(642,88,10,10)),mouth=mo(b=(425,326,14,6,'c')),pool=k(520,490,60,16),birds=2,leaf=GR),
'A2':dict(sun=k(804,90)+(.8,),cloud=1,fg=[R((250,150,190,120),(450,190),8,.95),R((760,245,170,75),(620,215),-8,.95),M((500,200,420,200),16,12,.22),R((640,140,70,70),(590,200),3,.5),NOD(185,460,100,95,560,2.2,.3),R((425,470,85,110),(430,610),9,1.1)],
  bg=[M((720,700,420,90),7,0,.45),M((400,720,200,70),5,0,.6,2)],eyes=ey((637,130,8,9)),mouth={},birds=2,leaf=GR),
'A3':dict(sun=k(300,-40)+(.55,),cloud=1,fg=[NOD(170,385,110,95,480,2.2,.3),R((420,520,95,70),(330,570),3.5,.5),R((420,230,150,160),(540,250),3,.4),M((720,360,150,140),0,4,.35)],bg=[],eyes=ey((222,384,6,7),(248,376,5,7),(466,179,9,9)),mouth=mo(b=(243,431,13,8,'o')),birds=2,leaf=GR,
  tuzat=[(262,444,294,500),(74,418,110,470)]),
'A4':dict(sun=k(430,250)+(.35,),night=1,fg=[NOD(335,250,100,105,350,2,.32),R((520,400,85,65),(440,470),5,.6),R((340,590,80,60),(250,560),3,.5),NOD(625,120,75,95,215,2.6,.5),NOD(812,120,75,95,215,2.6,.45,1),R((530,250,55,60),(565,320),8,1.4),R((675,265,45,50),(665,330),8,1.3,1)],
  bg=[R((520,400,85,65),(440,470),5,.6)],eyes=ey((357,297,10,7),(407,295,9,7),(593,122,9,8),(631,120,9,8),(772,122,9,8),(812,118,9,8)),mouth=mo(b=(355,350,18,10,'o'),y=(618,170,12,10,'o'),j=(803,172,12,10,'o')),win=[k(192,192)],glow=k(560,660,150),coins=k(605,560,545,700),leaf=(60,120,150)),
'A5':dict(sun=k(90,120)+(.45,),fg=[NOD(385,230,125,150,400,1.3,.25),NOD(705,170,120,130,320,1.8,.28,1),M((740,430,85,70),0,5,.3),M((180,420,150,150),0,-4,.25)],bg=[],eyes=ey((377,260,16,10),(447,277,14,10),(650,199,14,10),(712,187,14,9)),mouth=mo(b=(378,345,20,6,'c'),k=(708,268,20,6,'c')),yashil=0,tuzat=[]),
'A6':dict(sun=k(420,-40)+(.6,),cloud=1,fg=[NOD(312,190,100,115,305,2,.32),M((230,400,170,150),0,-4,.28),R((670,120,90,110),(700,250),4.5,.42),M((800,340,130,120),0,4,.35)],bg=[],eyes=ey((318,211,10,7),(362,212,9,7),(662,98,9,9)),mouth=mo(b=(327,271,18,8,'o')),steam=k(440,480),glow=k(450,500,190),birds=2,leaf=GR),
'B1':dict(sun=k(343,138)+(.45,),night=1,tinch=1,fg=[M((390,500,230,120),0,-6,.25),R((170,480,130,120),(290,570),1.2,.25)]+yig,bg=yig,eyes=ey((694,187,9,8),(733,187,9,8),(817,190,9,8),(850,187,9,8)),mouth=mo(y=(704,229,11,9,'o'),j=(843,235,11,9,'o')),win=[k(108,195)],yashil=0),
'B2':dict(sun=k(420,-40)+(.55,),cloud=1,fg=[NOD(215,310,130,115,440,2.2,.3),R((530,460,115,70),(400,530),4,.5),R((580,190,170,150),(700,180),3.5,.42),M((800,260,130,120),0,4,.35)],bg=[],eyes=ey((280,328,7,9),(631,106,10,10)),mouth=mo(b=(305,393,14,9,'o')),birds=2,leaf=GR,
  tuzat=[(312,414,342,470),(94,366,122,410)]),
'B3':dict(sun=k(405,124)+(.8,),cloud=1,fg=[R((405,124,210,120),(405,124),16,1.5),M((405,124,210,120),30,34,1.1,1),M((600,480,230,330),12,-20,1.8,0,'abs'),NOD(660,340,80,95,430,4,1.2),R((455,325,65,80),(520,395),14,1.6),R((750,430,55,55),(690,400),12,1.6,1),R((490,620,90,80),(570,560),9,1.8),R((680,720,65,90),(640,600),8,1.8,3.1),M((820,430,110,220),10,-16,1.9,1,'abs'),R((745,350,45,50),(770,410),14,1.7,2),R((925,400,45,45),(880,430),14,1.7)],
  bg=[],eyes=ey((625,327,10,11),(668,329,10,11),(827,367,7,7),(855,370,7,7)),mouth=mo(y=(634,377,15,13,'o'),j=(830,397,8,8,'o')),tuzat=[(-540,512,605,575)],glow=k(405,124,170),birds=0,leaf=GR),
'B4':dict(sun=k(420,-60)+(.6,),cloud=1,fg=[NOD(310,185,105,115,300,2,.3),R((280,430,170,140),(200,350),2,.4),NOD(545,320,80,85,410,2,.3,1),NOD(750,310,80,85,400,2,.27),M((620,440,130,110),0,3,.3),M((830,440,130,110),0,3,.28,1)],bg=[],eyes=ey((318,173,9,7),(353,175,8,7)),mouth=mo(b=(310,222,17,9,'o'),j=(745,389,10,4,'c')),birds=2,leaf=GR),
'B5':dict(sun=k(230,-20)+(.65,),cloud=1,fg=[NOD(290,190,120,145,330,2,.33),M((230,430,200,130),0,-5,.33),NOD(745,210,110,120,325,2.2,.36,1),R((520,370,80,60),(610,430),7,.65),M((760,440,70,60),0,-6,.6)],bg=[],eyes=ey((305,198,10,11),(352,192,9,10),(689,215,11,10),(738,211,11,10)),mouth=mo(b=(320,264,20,13,'o'),k=(726,269,21,10,'o')),glow=k(260,440,150),birds=1,leaf=GR),
'B6':dict(sun=k(640,-20)+(.7,),cloud=1,fg=[NOD(225,380,85,85,465,2.4,.35),NOD(440,345,70,80,430,2.4,.33,1),NOD(698,225,75,85,305,2.4,.38),NOD(862,215,75,85,300,2.4,.36,2)]+bola,bg=bola,eyes=ey((242,385,8,8),(272,383,7,7),(423,341,7,7),(460,341,7,7),(667,237,8,8),(697,237,8,8),(820,230,8,8),(860,230,8,8)),mouth={},steam=k(360,560),birds=3,leaf=(80,190,230)),
}
KAYF=lambda i:{'A5':'m','B1':'m','B3':'t'}.get(SHOTS[i][0],'q')
TUN=('A4','B1');OLOV=();SEHR=[i for i,h in enumerate(SHOTS) if h[0] in('A4','A6','B2') and any(v=='b' for v,_ in h[3])]
