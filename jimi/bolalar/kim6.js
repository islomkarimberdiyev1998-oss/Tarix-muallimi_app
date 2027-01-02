// «Kim yashiringan?» 6-qism: delfin, tovus, qo'zichoq, kenguru
const mir=f=>f+G('scale(-1 1)',f);
const J=(c,w=14)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round"`;
const suz=()=>P('M-62 40 C-40 -40 -10 -120 66 -160 C50 -90 66 -20 74 40 Z','#3a86d8',J('#3a86d8'));
function dolphin(t){const w=sin(t*7)*10;return mir(P('M0 -20 C40 -70 120 -80 170 -40 C120 -30 60 0 0 8 Z','#3a86d8',J('#3a86d8')))
 +G(R(w,-150,-300),P('M-130 -320 C-230 -300 -270 -220 -270 -160 C-210 -180 -150 -200 -120 -240 Z','#3a86d8',J('#3a86d8')))+G(R(-w,150,-300),P('M130 -320 C230 -300 270 -220 270 -160 C210 -180 150 -200 120 -240 Z','#3a86d8',J('#3a86d8')))
 +G('translate(0 -620)',suz())+P('M0 -660 C130 -660 195 -560 190 -430 C186 -260 110 -90 0 -20 C-110 -90 -186 -260 -190 -430 C-195 -560 -130 -660 0 -660 Z','#57a8f2')
 +P('M0 -400 C90 -400 130 -350 122 -280 C110 -170 60 -90 0 -44 C-60 -90 -110 -170 -122 -280 C-130 -350 -90 -400 0 -400 Z','#e6f5ff')
 +eye(-92,-500,38,t)+eye(92,-500,38,t)+E(0,-425,92,54,'#8cc8fb')+S('M-74 -420 Q0 -360 74 -420','#22508f',10)+cheeks(140,-430)+E(-50,-600,44,20,'#a9d8ff','transform="rotate(-24 -50 -600)"')}
const pat=(a,t,i)=>G(`rotate(${a+sin(t*2+i)*1.2})`,P('M-16 0 C-30 -200 -74 -330 0 -470 C74 -330 30 -200 16 0 Z',i%2?'#1fae7a':'#2fc98f')+E(0,-372,44,58,'#ffd91f')+E(0,-366,31,42,'#2b8df0')+E(0,-358,17,23,'#3a1f8a'));
const dum=t=>[-78,-52,-26,0,26,52,78].map((a,i)=>pat(a,t,i)).join('')+[-65,-39,-13,13,39,65].map((a,i)=>G(`rotate(${a}) scale(.74)`,pat(0,t,i))).join('');
function peacock(t){return G('translate(0 -190)',dum(t))+mir(S('M34 -60 V-14 M34 -14 L8 2 M34 -14 L62 2 M34 -14 V6','#ff9d2e',14))+E(0,-170,128,138,'#2468d8')+E(0,-140,78,88,'#58a6ff')
 +G(R(14+sin(t*5)*6,-100,-220),E(-116,-160,36,84,'#1b4fb0'))+G(R(-14-sin(t*5)*6,100,-220),E(116,-160,36,84,'#1b4fb0'))+`<rect x="-50" y="-350" width="100" height="170" rx="48" fill="#2468d8"/>`
 +[-26,0,26].map(a=>G(`translate(0 -470) rotate(${a})`,S('M0 0 V-84','#1b4fb0',8)+E(0,-94,15,15,'#ffd91f'))).join('')+E(0,-400,104,96,'#2f7bea')+mir(E(42,-408,40,42,'#e6f5ff'))+eye(-42,-408,29,t)+eye(42,-408,29,t)+P('M-26 -372 Q0 -388 26 -372 L0 -330 Z','#ffb02e',J('#ffb02e',10))+cheeks(78,-362)}
const jun=(r,n,rr,c='#fff')=>Array.from({length:n},(_,i)=>{const a=i*2*PI/n;return E(cos(a)*r,sin(a)*r*.86,rr,undefined,c)}).join('')+E(0,0,r,r*.86,c);
function lamb(t){return mir(`<rect x="40" y="-130" width="58" height="126" rx="22" fill="#5b4a63"/>`+E(69,-10,38,18,'#3d3145'))+G('translate(0 -240)',jun(165,12,62,'#e7e9fa')+jun(150,12,54))
 +S('M-34 -250 q34 -36 50 0 q-4 32 -30 20 M60 -200 q30 -30 44 0 q-4 28 -26 16 M-110 -190 q30 -30 44 0 q-4 28 -26 16','#d5d9f2',9)
 +mir(G(`rotate(${14+sin(t*5)*7} 100 -470)`,E(168,-462,72,34,'#5b4a63')+E(170,-460,44,18,'#ff9db5')))+E(0,-450,128,142,'#6b5873')+G('translate(0 -572)',jun(78,10,36))+eye(-52,-468,37,t)+eye(52,-468,37,t)+E(0,-392,24,16,'#ff9db5')+smile(0,-370,26)+cheeks(92,-400)
 +S('M-88 -318 Q0 -270 88 -318','#f5334b',22)+E(0,-274,30,30,'#ffd91f')+E(0,-264,8,8,'#a8692f')}
const kq=t=>mir(G(`rotate(${10+sin(t*5)*5})`,E(52,-96,38,112,'#c97a3a')+E(52,-90,20,82,'#ffc9a0')));
const bola=t=>E(0,0,62,58,'#d98a45')+mir(G('rotate(14)',E(30,-62,17,46,'#d98a45')+E(30,-58,8,32,'#ffc9a0')))+eye(-24,-8,18,t)+eye(24,-8,18,t)+E(0,16,11,8,'#4a2418')+smile(0,22,13);
function kanga(t){return P('M90 -60 C210 -20 290 -90 262 -210 C240 -160 190 -130 110 -170 Z','#c97a3a',J('#c97a3a',20))+mir(E(112,-26,104,34,'#c97a3a')+E(110,-110,88,98,'#c97a3a'))+P('M0 -450 C110 -440 150 -260 150 -170 C150 -60 80 -30 0 -30 C-80 -30 -150 -60 -150 -170 C-150 -260 -110 -440 0 -450 Z','#d98a45')+E(0,-190,104,140,'#ffe2bd')
 +G(`translate(0 ${-262+sin(t*6)*9})`,bola(t))+P('M-98 -218 Q0 -176 98 -218 C106 -110 70 -62 0 -62 C-70 -62 -106 -110 -98 -218 Z','#f2bd85')+S('M-96 -218 Q0 -176 96 -218','#c97a3a',13)
 +G(R(16+sin(t*8)*10,-112,-360),E(-148,-320,62,26,'#c97a3a','transform="rotate(-28 -148 -320)"'))+G(R(-16-sin(t*8)*10,112,-360),E(148,-320,62,26,'#c97a3a','transform="rotate(28 148 -320)"'))
 +G('translate(0 -600)',kq(t))+E(0,-525,134,118,'#d98a45')+E(0,-475,88,62,'#ffe2bd')+eye(-58,-548,37,t)+eye(58,-548,37,t)+E(0,-498,25,17,'#4a2418')+smile(0,-476,27)+cheeks(106,-490)}
const yer=(a,b)=>E(180,1520,640,330,a)+E(930,1540,600,320,a)+`<rect y="1480" width="1080" height="440" fill="${b}"/>`+E(540,1500,900,90,b);
const tol=(y,c,t,v)=>P(`M-120 1920 V${y} `+Array.from({length:12},(_,i)=>`q${30+sin(t*2+v)*8} -46 60 0 t60 0`).join(' ')+` V1920 Z`,c);
const daraxt=(x,y,s,a,b)=>G(`translate(${x} ${y}) scale(${s})`,`<rect x="-32" y="-300" width="64" height="320" rx="20" fill="#8a5a32"/>`+E(-90,-360,130,120,a)+E(90,-350,130,115,a)+E(0,-450,150,135,b));
const akas=(x,y,s)=>G(`translate(${x} ${y}) scale(${s})`,S('M0 0 Q10 -160 -10 -300 M0 -170 Q60 -230 90 -300','#9a5f35',34)+E(-20,-330,190,58,'#6fa544')+E(70,-380,140,48,'#8cc058'));
const devor=()=>Array.from({length:10},(_,i)=>`<rect x="${i*120-10}" y="1330" width="44" height="210" rx="14" fill="#fff"/>`).join('')+`<rect y="1375" width="1080" height="32" fill="#f1ecff"/><rect y="1460" width="1080" height="32" fill="#f1ecff"/>`;
BG.push(t=>sky('h4','#4cc3ff','#e2faff')+sun(850,740,t)+cloud((180+t*15)%1400-160,670,.9)+cloud((800+t*11)%1400-160,900,.7)+tol(1390,'#3fb4ee',t,0)+tol(1500,'#2a9be0',t,2)+tol(1640,'#1f86cf',t,4)+[[120,1740],[900,1790],[420,1860]].map(([x,y],i)=>S(`M${x+sin(t*2+i)*16} ${y} h110`,'#9be1ff',10)).join(''),
 t=>sky('h5','#ff9ec4','#fff3d6')+sun(230,740,t,'#ffe14d','#fff6b8')+cloud((560+t*13)%1400-160,690,.9)+daraxt(70,1490,1.05,'#3fa36a','#5cc088')+daraxt(1010,1490,1.1,'#3fa36a','#5cc088')+yer('#a8df7a','#78c75c')+[[110,1760,'#b06bff'],[960,1800,'#fff'],[820,1870,'#ffb02e'],[280,1860,'#ff5b8d']].map(f=>flower(...f,t)).join(''),
 t=>sky('h6','#8fb8ff','#f1f6ff')+sun(850,740,t)+cloud((220+t*14)%1400-160,680,1)+cloud((840+t*10)%1400-160,960,.8)+yer('#a4e27f','#74cc5c')+devor()+[[130,1770,'#ffb02e'],[960,1820,'#ff6b9a'],[300,1870,'#fff']].map(f=>flower(...f,t)).join(''),
 t=>sky('h7','#ffa060','#ffe9b8')+sun(230,750,t,'#ffe680','#fff8d0')+E(820,1480,340,150,'#d9643a')+E(820,1470,300,110,'#e67a4a')+yer('#f0b070','#e09a58')+akas(960,1560,1)+akas(70,1530,.8)+[[180,1800],[880,1850]].map(([x,y])=>S(`M${x} ${y} q-10 -40 -26 -56 M${x+14} ${y} v-66 M${x+28} ${y} q10 -40 26 -56`,'#a8a03c',9)).join(''));
BC.push(['#1f8f9a','#2fb0b4','#59d0cc'],['#2f8f5a','#46ab72','#68c892'],['#2f8f45','#46ab55','#68c870'],['#8f8a2c','#aea63e','#cac35a']);
Q=[['Dengizda yashaydi,','sakrab o‘ynaydi'],['Dumi yelpig‘ichdek,','rang-barang'],['Juni oppoq,','jingalak-jingalak'],['Sakrab yuradi,','qornida xaltasi bor']];
NM=['DELFIN','TOVUS','QO‘ZICHOQ','KENGURU'];NS=[240,250,168,205];BI=[4,5,6,7];
AN.splice(0,4,dolphin,peacock,lamb,kanga);AS.splice(0,4,1.08,1.15,1.16,1.05);
CL=[t=>G('translate(0 -310) scale(1.1)',suz()),t=>G('translate(0 -140)',dum(t)),t=>G('translate(0 -365)',jun(150,12,54)),t=>G('translate(0 -360)',kq(t))+E(0,-270,134,118,'#d98a45')];
CY=[20,60,20,20];IN=[lamb,dolphin,kanga];OU=[dolphin,peacock,lamb,kanga];
