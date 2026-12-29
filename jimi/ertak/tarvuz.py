"""«Oltin tarvuz» (o'zbek xalq ertagi): sahnalar. Rasm – vidIQ, bitta 4x3 varaq (12 kadr, 12 kredit), kesimi tarvuz_T.json (→ W/in/T.json).
T: https://ai-thumbnails.s3.amazonaws.com/editor/f14eb6b8-8239-4e4d-8113-f402bdb5347d/ae7804eb-6c31-4fc8-8ad7-a050b636a425.jpeg
T4, T5, T9, T11 dagi ortiqcha chiziqlar tarvuz_fix.py bilan tuzatiladi (up.py dan keyin; p0/ – asl nusxa)."""
N,D,X,O,B='ndxob'  # hikoyachi, dehqon, xotini, bolalar, boy
VOX={'n':('-6%','+8Hz'),'d':('-4%','-28Hz'),'x':('-2%','+28Hz'),'o':('+8%','+72Hz'),'b':('-6%','-55Hz')}
# nuqtalar 1000x732 px kadrda beriladi
Z=1.584;q=lambda x,y,w:(x*Z+42,y*Z+38,w*Z)
SHOTS=[(p,q(*a),q(*b),g,d) for p,a,b,g,d in [
('T1',(500,285,985),(500,330,985),[(N,"Assalomu alaykum, aziz bolajonlar! Bugungi ertagimizning nomi – Oltin tarvuz."),(N,"Bor ekan-u, yo'q ekan, bir qishloqda kambag'al, lekin juda mehnatkash dehqon yashagan ekan.")],.3),
('T1',(430,250,680),(450,230,600),[(N,"U kichkina yerini ertadan kechgacha chopib, bolalarini boqar ekan."),(D,"Mehnat qilsam, yerim meni hech qachon och qoldirmaydi.")],.5),
('T2',(500,281,985),(540,276,900),[(N,"Bir kuni bahorda dehqon dalada bir oq laylakni ko'rib qolibdi. Bechora ucholmay, o't ustida o'tirgan ekan.")],.3),
('T2',(390,215,660),(370,205,600),[(D,"Voy, laylakjon! Oyog'ing og'rib qolibdimi? Qo'rqma, men senga yordam beraman.")],.4),
('T2',(690,320,640),(660,330,700),[(N,"Laylak unga mo'ltirab qarab, sekin tumshug'ini egibdi.")],.4),
('T3',(500,410,985),(500,320,985),[(N,"Dehqon laylakni avaylab uyiga olib kelibdi. Oyog'ini yuvib, toza latta bilan bog'lab qo'yibdi.")],.3),
('T3',(690,230,640),(720,260,600),[(X,"Bolalar, laylakka suv bilan don olib kelinglar!"),(O,"Xo'p bo'ladi, onajon! Laylakjon, tezroq tuzalib ket!")],.4),
('T3',(380,350,680),(430,390,760),[(N,"Butun oila uni kecha-yu kunduz parvarish qilibdi.")],.5),
('T4',(500,430,985),(500,285,985),[(N,"Oradan kunlar o'tib, laylak sog'ayibdi. Keng qanotlarini yozib, ko'kka ko'tarilibdi.")],.4),
('T4',(570,215,740),(540,210,660),[(D,"Oq yo'l, laylakjon! Bizni unutma!")],.4),
('T4',(560,500,800),(500,430,985),[(O,"Xayr, laylakjon! Yana kel!"),(N,"Laylak uy ustida uch marta aylanib, uzoqlarga uchib ketibdi.")],.5),
('T5',(500,300,985),(500,400,985),[(N,"Kelasi bahorda dehqon dalada ishlab tursa, o'sha laylak yana uchib kelibdi.")],.3),
('T5',(440,420,660),(470,450,600),[(N,"Tumshug'ida uchta urug' bor ekan. U urug'larni dehqonning kaftiga tashlabdi.")],.4),
('T5',(740,240,660),(730,225,600),[(D,"Rahmat senga, laylakjon! Bular tarvuz urug'i-ku! Hoziroq ekib qo'yaman.")],.5),
('T6',(500,430,985),(500,300,985),[(N,"Dehqon urug'larni ekib, suv quyib, mehr bilan parvarish qilibdi. Yozda dala to'la katta-katta, oltinrang tarvuzlar yetilibdi!")],.4),
('T6',(690,200,680),(680,190,620),[(X,"Voy, dadasi! Bunaqa tarvuzni umrimda ko'rmaganman!"),(D,"Eng kattasini uyga olib boramiz. Qarindoshlarni ham chaqiramiz!")],.4),
('T6',(420,490,760),(380,510,680),[(N,"Tarvuz shunchalik katta ekanki, uni to'rt kishi zo'rg'a ko'taribdi.")],.4),
('T7',(480,440,985),(500,290,985),[(N,"Uyda tarvuzni kesishsa... ichi to'la yaltiroq oltin tanga ekan!")],.5),
('T7',(780,290,620),(690,300,680),[(O,"Voy, dadajon! Oltin! Oltin-ku!")],.4),
('T7',(330,220,680),(330,200,600),[(D,"Bu laylakjonning sovg'asi. Oltinni hammaga bo'lib beramiz. Qo'shnilar ham xursand bo'lsin!")],.4),
('T7',(480,425,985),(500,290,985),[(N,"Dehqon qolgan ikki tarvuzni ham kesibdi. Ulardagi oltinni qarindosh va qo'shnilariga ulashibdi.")],.5),
('T8',(500,300,985),(520,281,930),[(N,"Dehqonning qo'shnisi juda boy, lekin ochko'z odam ekan. U devor ortidan mo'ralab turgan ekan.")],.3),
('T8',(520,215,700),(530,220,610),[(B,"Iya, iya! Bu dehqon bunday oltinni qayerdan oldi ekan-a?"),(N,"Dehqon hech narsani yashirmay, borini aytib beribdi.")],.4),
('T8',(530,220,620),(500,300,985),[(B,"Ha-a, hammasi laylakdan ekan-da! Unda men ham laylak topaman!")],.5),
('T9',(500,281,985),(500,340,985),[(N,"Boy sog'lom laylakni tutib olibdi. Jo'rttaga uning oyog'ini og'ritib, keyin o'zi latta bilan bog'lab qo'yibdi.")],.3),
('T9',(370,215,680),(370,210,600),[(B,"Mana, men ham seni davoladim. Endi menga oltin urug' olib kelasan, bildingmi?")],.4),
('T9',(690,220,640),(680,205,700),[(N,"Laylak juda xafa bo'libdi. Indamay uchib ketibdi.")],.6),
('T10',(500,420,985),(500,300,985),[(N,"Bahorda laylak boyga ham uchta urug' tashlab ketibdi. Yozda boyning hovlisida bahaybat tarvuz o'sibdi.")],.3),
('T10',(420,230,680),(410,215,600),[(B,"He-he-he! Mana, oltinlarim! Endi men eng boy odam bo'laman!")],.4),
('T10',(680,460,720),(700,440,640),[(N,"U tarvuzga pichoq urmoqchi bo'libdi. Shunda ichidan g'ing-g'ing degan ovoz eshitilibdi...")],.7),
('T11',(500,300,985),(500,400,985),[(N,"Tarvuz qars etib yorilibdi! Ichidan oltin emas, g'uj-g'uj arilar uchib chiqibdi!")],.4),
('T11',(730,260,680),(740,240,620),[(B,"Voy-voy-voy! Yordam beringlar! Voy, dod!")],.4),
('T11',(330,240,700),(500,330,985),[(N,"Arilar boyni butun qishloq bo'ylab quvibdi. U hovuzga sho'ng'ib, zo'rg'a qutulibdi.")],.6),
('T12',(500,300,985),(520,290,940),[(N,"Boy qilgan ishidan juda uyalibdi. Dehqonning oldiga kelib, boshini egibdi.")],.3),
('T12',(760,260,660),(770,250,600),[(B,"Kechir meni, qo'shni. Kechir, laylakjon. Men ochko'zlik qildim.")],.5),
('T12',(320,290,640),(320,280,580),[(D,"Mayli, qo'shni. Xatosini tushungan odam yaxshi odam bo'ladi. Keling, birga tarvuz yeymiz!")],.4),
('T12',(460,370,800),(500,330,940),[(N,"Shundan beri ular ahil yashar ekan. Laylak esa har bahorda uchib kelar ekan."),(O,"Laylak keldi, yoz bo'ldi! Qanoti qog'oz bo'ldi!")],.5),
('T4',(500,230,800),(500,290,985),[(N,"Aziz bolajonlar! Yaxshilikni mukofot kutmay qilsangiz, u albatta o'zingizga qaytadi.")],.5),
('T12',(500,400,985),(500,300,985),[(N,"Sizga kim ko'proq yoqdi: mehribon dehqonmi yoki oq laylakmi? Ertagimiz tugadi, xayr, bolajonlar!")],2.5),
]]
k=lambda x,y,*a:(x*Z+42,y*Z+38)+tuple(v*Z for v in a)
R=lambda e,p,a,f,ph=0,w='sin':('R',k(*e),k(*p),a,f,ph,w)
M=lambda e,ax,ay,f,ph=0,w='sin':('M',k(*e),(ax*Z,ay*Z),0,f,ph,w)
NOD=lambda x,y,rx,ry,py,a=1.8,f=.28,ph=0:R((x,y,rx,ry),(x,py),a,f,ph)
ey=lambda *l:[k(*e) for e in l]
mo=lambda **d:{v:k(*m[:4])+(m[4] if len(m)>4 else 'o',) for v,m in d.items()}
GR=(70,170,120);TILLA=(80,190,230)
ari=lambda *l:[M((x,y,r,r),4+n%4*2,7+n%3*2,1.2+.19*n%1.1,n*1.3) for n,(x,y,r) in enumerate(l)]
P={
'T1':dict(sun=k(560,-60)+(.55,),cloud=1,yaxlit=1,fg=[NOD(470,200,100,110,300,2,.35),R((520,520,150,130),(300,390),2.6,.55),M((300,300,170,150),0,4,.55)],bg=[],eyes=ey((466,210,14,14),(505,229,11,13)),mouth=mo(d=(452,258,18,9,'c')),birds=2,leaf=GR),
'T2':dict(sun=k(470,-50)+(.6,),cloud=1,fg=[NOD(370,190,130,140,320,2,.3),R((530,500,80,70),(450,480),5,.5),NOD(650,300,90,90,420,2.6,.38,1),M((760,480,150,120),0,3,.45)],bg=[],eyes=ey((371,206,17,18),(425,219,12,16),(638,292,14,15)),mouth=mo(d=(368,268,22,11,'c')),birds=2,leaf=GR),
'T3':dict(sun=k(20,60)+(.6,),yaxlit=1,yashil=0,fg=[NOD(330,300,110,120,430,2,.3),NOD(620,150,120,130,260,1.8,.26,1),NOD(765,330,60,70,400,3,.5),NOD(890,300,80,100,400,2.2,.36,2),NOD(530,350,70,70,450,2.6,.42),M((430,620,90,50),4,-3,.7)],bg=[],eyes=ey((332,317,16,17),(381,326,11,14),(570,163,13,14),(622,150,13,14),(740,334,12,13),(790,332,11,13),(832,312,12,15),(884,314,14,15),(528,352,15,13)),mouth=mo(x=(617,206,22,10,'c'),o=(768,372,16,14),d=(328,378,20,10,'c')),birds=0),
'T4':dict(sun=k(560,-30)+(.55,),cloud=1,yaxlit=1,fg=[R((310,105,165,90),(480,215),10,.75,0),R((790,110,170,130),(640,215),-9,.75,0),M((560,240,220,110),0,-9,.75),R((440,480,80,100),(400,600),7,1.1),R((525,560,45,60),(550,610),9,1.4),R((735,650,45,60),(740,710),9,1.3,1),NOD(170,490,110,110,600,1.8,.3)],bg=[],eyes=[],mouth={},birds=1,leaf=GR),
'T5':dict(sun=k(560,-50)+(.6,),cloud=1,yaxlit=1,fg=[NOD(800,200,140,150,340,2,.3),NOD(500,300,80,90,280,3.5,.45),R((230,150,150,90),(300,220),5,.5),M((620,580,150,90),0,4,.5)],bg=[],eyes=ey((733,217,14,17),(785,192,18,18)),mouth=mo(d=(800,270,30,18)),glow=k(570,540,90),birds=2,leaf=GR),
'T6':dict(sun=k(420,-60)+(.65,),cloud=1,yaxlit=1,fg=[NOD(560,150,110,130,280,2.4,.4),NOD(820,170,110,130,290,2,.34,1),R((385,300,70,70),(440,350),7,.8),M((355,560,230,170),0,3,.5),M((750,610,180,120),0,3,.5,1.5)],bg=[],eyes=ey((510,149,13,18),(562,147,14,17),(762,174,14,17),(812,171,15,17)),mouth=mo(d=(545,208,30,20),x=(800,234,14,15)),glow=k(360,520,150),birds=2,leaf=GR),
'T7':dict(sun=k(940,90)+(.55,),yaxlit=1,yashil=0,fg=[NOD(215,160,110,130,290,2.4,.45),NOD(490,170,120,130,300,2.2,.4,1),NOD(730,270,90,100,370,3.4,.7),NOD(895,280,90,100,380,3.4,.75,2),R((630,160,50,60),(610,240),9,1.3),R((820,430,70,70),(850,500),4,1.4)],bg=[],eyes=ey((215,151,17,18),(275,149,15,17),(462,161,17,18),(522,164,14,17),(680,274,13,17),(736,286,14,16),(850,288,13,16),(910,294,14,16)),mouth=mo(d=(230,226,32,24),x=(485,223,30,20),o=(698,330,25,20)),glow=k(440,480,170),birds=0),
'T8':dict(sun=k(230,-50)+(.6,),cloud=1,yaxlit=1,fg=[M((530,240,250,200),0,-9,.33),NOD(520,200,230,190,390,1.6,.25)],bg=[],eyes=ey((528,252,24,20),(607,263,17,18)),mouth=mo(b=(540,343,26,8,'c')),birds=2,leaf=GR),
'T9':dict(sun=k(560,-60)+(.4,),fg=[NOD(350,190,190,190,380,1.7,.3),NOD(770,160,90,90,280,2.6,.4,1),M((600,540,100,60),4,-3,.8)],bg=[],eyes=ey((358,217,20,18),(434,233,14,16)),mouth=mo(b=(362,297,30,11)),birds=1,leaf=GR),
'T10':dict(sun=k(660,-50)+(.6,),cloud=1,yaxlit=1,fg=[NOD(400,190,210,200,390,1.9,.38),M((430,460,100,110),6,0,1.3),M((820,540,230,220),0,4,.8)],bg=[],eyes=ey((391,223,22,19),(483,231,17,18)),mouth=mo(b=(410,317,48,20)),birds=1,leaf=GR),
'T11':dict(sun=k(620,-60)+(.55,),yaxlit=1,yashil=0,fg=[M((750,330,260,280),0,-10,1.7,0,'abs'),NOD(750,190,150,140,330,2.4,1.5),R((510,370,70,70),(600,350),9,1.7),R((530,570,70,70),(600,530),8,1.7,1)]+ari((70,75,45),(200,80,45),(335,75,40),(475,65,45),(575,95,35),(60,180,45),(140,155,30),(190,200,40),(250,155,40),(345,175,40),(415,205,35),(495,180,40),(265,240,40),(380,240,30),(335,280,40),(455,275,35),(180,290,35),(120,320,35),(405,300,30),(285,365,40),(380,370,35),(120,375,45),(230,400,35),(335,420,40),(950,165,35)),bg=[],eyes=[],mouth=mo(b=(800,268,56,42)),birds=0,leaf=TILLA),
'T12':dict(sun=k(560,150)+(.4,),fg=[NOD(160,220,90,100,320,2,.34),NOD(395,240,90,100,340,2,.3,1),NOD(300,380,65,75,450,3,.6),NOD(555,360,65,75,440,3,.55,2),NOD(800,200,140,140,330,1.7,.28),NOD(820,360,60,60,450,2.6,.45,1)],bg=[],eyes=ey((160,221,14,15),(198,224,11,14),(384,237,13,14),(425,237,12,14),(296,379,12,14),(330,379,11,13),(525,362,13,14),(570,363,13,14),(746,214,13,13),(796,212,14,14),(808,342,12,12)),mouth=mo(d=(180,272,22,15),o=(312,409,20,15),b=(780,262,22,8,'c')),birds=1,leaf=GR),
}
KAYF=lambda i:{'T8':'m','T9':'m','T11':'t'}.get(SHOTS[i][0],'q')
TUN=();OLOV=();ARI=('T11',);SEHR=[i for i,s in enumerate(SHOTS) if s[0] in('T5','T7') and ('urug' in s[3][0][1] or 'yaltiroq' in s[3][0][1])]
