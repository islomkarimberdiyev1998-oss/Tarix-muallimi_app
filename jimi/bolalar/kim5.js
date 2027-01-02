// «Kim yashiringan?» 5-qism: tuya, olmaxon, o'rdak, panda
const mir=f=>f+G('scale(-1 1)',f);
const orkach=(c='#d9a05a')=>P('M-190 60 C-185 -60 -150 -150 -100 -150 C-50 -150 -40 -50 0 -40 C40 -50 50 -150 100 -150 C150 -150 185 -60 190 60 Z',c)+mir(P('M62 -118 Q100 -170 138 -118 Q100 -96 62 -118 Z','#a8692f'));
const tQul=t=>mir(G(`rotate(${14+sin(t*5)*8} 80 0)`,E(120,-10,44,26,'#d9a05a')+E(122,-9,25,13,'#ffc9a0')));
function camel(t){return G('translate(0 -400) scale(1.32 1.25)',orkach('#cf9450'))
 +[-112,-44,44,112].map((x,i)=>`<rect x="${x-28}" y="-170" width="56" height="165" rx="24" fill="${i%3?'#e2ae6b':'#cf9450'}"/>`+E(x,-10,42,22,'#a8692f')).join('')
 +E(0,-245,185,140,'#e2ae6b')+E(0,-215,115,98,'#f4d3a0')
 +P('M-150 -300 Q0 -235 150 -300 L128 -205 Q0 -150 -128 -205 Z','#e0335a')+S('M-140 -262 Q0 -200 140 -262','#ffd91f',13)+[-90,-30,30,90].map(x=>S(`M${x} ${-186+abs(x)*.25} v32`,'#ffd91f',11)).join('')
 +`<rect x="-54" y="-600" width="108" height="330" rx="52" fill="#e2ae6b"/>`+P('M-54 -330 Q0 -270 54 -330 L40 -250 Q0 -225 -40 -250 Z','#a8692f','stroke="#a8692f" stroke-width="12" stroke-linejoin="round"')
 +G('translate(0 -735)',mir(G(`rotate(${-18+sin(t*5)*8} 80 0)`,E(112,-12,40,22,'#d9a05a')+E(114,-11,22,11,'#ffc9a0'))))+E(0,-700,104,112,'#eabb7c')+P('M-58 -780 Q-50 -850 -14 -796 Q0 -866 22 -796 Q54 -840 58 -776 Z','#a8692f','stroke="#a8692f" stroke-width="14" stroke-linejoin="round"')
 +eye(-58,-712,36,t)+eye(58,-712,36,t)+mir(P('M20 -722 Q58 -770 98 -722 Q58 -742 20 -722 Z','#d9a05a','stroke="#d9a05a" stroke-width="10" stroke-linejoin="round"')+S('M92 -728 l20 -12 M84 -740 l16 -16','#6b3f1a',7))
 +mir(E(46,-590,76,66,'#f4d3a0'))+E(0,-618,92,62,'#f4d3a0')+mir(E(30,-632,13,8,'#8a5426','transform="rotate(-24 30 -632)"'))+S('M0 -608 V-582','#a8692f',8)+S('M-58 -566 Q-28 -540 0 -580 Q28 -540 58 -566','#a8692f',9)+cheeks(118,-610)}
const oDum=t=>G(`rotate(${sin(t*4)*6})`,P('M0 30 C-130 10 -190 -150 -130 -290 C-80 -410 90 -440 130 -330 C160 -240 60 -200 50 -260 C20 -190 80 -60 60 20 Z','#c9602a')+P('M-10 0 C-90 -40 -120 -160 -80 -270 C-50 -340 40 -365 75 -325 C10 -330 -30 -270 -30 -200 C-30 -120 20 -60 20 0 Z','#ef9450'));
const yongoq=(x,y,s)=>G(`translate(${x} ${y}) scale(${s})`,P('M-58 -10 C-56 50 -20 82 0 96 C20 82 56 50 58 -10 Z','#e0a04e')+P('M-70 -6 C-72 -62 72 -62 70 -6 Q0 18 -70 -6 Z','#8a5426','stroke="#8a5426" stroke-width="8" stroke-linejoin="round"')+S('M0 -52 q2 -22 14 -30','#8a5426',13)+E(-22,26,9,20,'#ffd595','transform="rotate(12 -22 26)"'));
function squirrel(t){return G('translate(190 -70) scale(1.42)',oDum(t))+mir(E(76,-22,68,36,'#a84c1e'))+E(0,-185,145,170,'#d9702f')+E(0,-165,92,125,'#ffe6c8')
 +mir(G(`rotate(${sin(t*4)*4})`,P('M62 -560 L128 -700 L172 -540 Z','#d9702f','stroke="#d9702f" stroke-width="24" stroke-linejoin="round"')+P('M100 -580 L126 -650 L146 -570 Z','#ffc2a0')+S('M126 -706 l10 -34','#a84c1e',16)))
 +E(0,-460,188,152,'#e67f3a')+mir(E(74,-415,88,74,'#fff0dc'))+eye(-70,-485,41,t)+eye(70,-485,41,t)+cheeks(130,-410)+E(0,-436,24,18,'#4a2418')+smile(0,-408,28)+`<rect x="-16" y="-402" width="32" height="22" rx="6" fill="#fff"/>`
 +yongoq(0,-225+sin(t*6)*6,1.05)+mir(E(82,-205,54,34,'#c9602a','transform="rotate(-24 82 -205)"'))}
const patlar=()=>P('M-30 20 C-60 -40 -40 -90 -6 -100 C-20 -60 0 -50 10 -96 C40 -80 40 -20 24 20 Z','#ffc400','stroke="#ffc400" stroke-width="10" stroke-linejoin="round"');
const orBosh=t=>G('translate(0 -145)',patlar())+E(0,0,165,152,'#ffdc3a')+eye(-64,-25,40,t)+eye(64,-25,40,t)+cheeks(122,38)+P(`M-82 42 Q0 ${88+max(0,sin(t*8))*26} 82 42 Q0 30 -82 42 Z`,'#e0701a','stroke="#e0701a" stroke-width="14" stroke-linejoin="round"')+P('M-92 34 Q-50 -6 0 8 Q50 -6 92 34 Q0 66 -92 34 Z','#ff9d2e','stroke="#ff9d2e" stroke-width="12" stroke-linejoin="round"')+E(-18,20,6,5,'#c9600f')+E(18,20,6,5,'#c9600f');
function duck(t){const w=sin(t*9)*14;return mir(P('M30 -10 L120 -14 Q140 10 110 12 L84 6 L66 16 L46 6 L24 10 Z','#ff9d2e','stroke="#ff9d2e" stroke-width="16" stroke-linejoin="round"'))+E(0,-185,200,172,'#ffdc3a')+E(0,-160,125,120,'#fff2a8')
 +G(R(22+w,-150,-250),P('M-130 -290 C-240 -270 -270 -160 -230 -100 C-200 -110 -190 -100 -180 -84 C-130 -110 -110 -200 -130 -290 Z','#ffc400'))+G(R(-22-w,150,-250),P('M130 -290 C240 -270 270 -160 230 -100 C200 -110 190 -100 180 -84 C130 -110 110 -200 130 -290 Z','#ffc400'))
 +G('translate(0 -455)',orBosh(t))+S('M-112 -345 Q0 -290 112 -345','#38b6ff',34)+P('M0 -310 L-58 -342 L-58 -272 Z M0 -310 L58 -342 L58 -272 Z','#38b6ff','stroke="#38b6ff" stroke-width="14" stroke-linejoin="round"')+E(0,-308,18,18,'#fff')}
const pQul=()=>mir(E(140,0,68,68,'#2f2a40')+E(140,6,36,36,'#5a5170'));
const bambuk=(x,y,a,t)=>G(`translate(${x} ${y}) rotate(${a+sin(t*4)*4})`,[0,1,2].map(i=>`<rect x="-19" y="${-165+i*106}" width="38" height="100" rx="12" fill="${i%2?'#5cc45a':'#47ad48'}"/>`).join('')+P('M14 -120 Q70 -190 130 -160 Q90 -110 14 -120 Z M-14 -60 Q-70 -120 -118 -84 Q-80 -44 -14 -60 Z','#7bd95f'));
function panda(t){return mir(E(92,-30,86,50,'#2f2a40')+E(98,-28,42,26,'#8a80a0'))+E(0,-205,195,190,'#fff')+mir(P('M60 -350 C150 -350 210 -280 200 -210 C130 -240 90 -270 40 -290 Z','#2f2a40'))
 +G('translate(0 -610)',pQul())+E(0,-480,205,172,'#fff')+mir(E(82,-495,62,72,'#2f2a40','transform="rotate(24 82 -495)"'))+eye(-76,-500,37,t)+eye(76,-500,37,t)+cheeks(145,-420)+E(0,-440,32,22,'#2f2a40')+smile(0,-412,30)
 +bambuk(105,-215,16,t)+E(-150,-215,52,84,'#2f2a40',`transform="${R(24+sin(t*8)*12,-130,-280)}"`)+E(112,-205,62,48,'#2f2a40')}
const yer=(a,b)=>E(180,1520,640,330,a)+E(930,1540,600,320,a)+`<rect y="1480" width="1080" height="440" fill="${b}"/>`+E(540,1500,900,90,b);
const kaktus=(x,y,s)=>G(`translate(${x} ${y}) scale(${s})`,S('M0 0 V-230','#3f9a55',62)+S('M0 -90 H-72 V-160 M0 -130 H70 V-205','#3f9a55',40)+S('M-10 -30 V-220','#63bd74',8)+E(0,-264,20,16,'#ff6b9a'));
const daraxt=(x,y,s,a,b)=>G(`translate(${x} ${y}) scale(${s})`,`<rect x="-32" y="-300" width="64" height="320" rx="20" fill="#8a5a32"/>`+E(-90,-360,130,120,a)+E(90,-350,130,115,a)+E(0,-450,150,135,b));
const qamish=(x,y,t)=>G(`translate(${x} ${y}) rotate(${sin(t*2+x)*4})`,S('M0 0 V-230 M26 0 Q30 -100 60 -160','#3c9a4a',12)+`<rect x="-15" y="-300" width="30" height="86" rx="15" fill="#8a5426"/>`);
BG.push(t=>sky('g4','#ffb35c','#fff1c4')+sun(840,730,t,'#fff0a0','#fff')+P('M-40 1500 L220 1130 L480 1500 Z','#e8b668')+P('M220 1130 L480 1500 L300 1500 Z','#d39c4e')+yer('#f2cb80','#eabb66')+kaktus(985,1560,1)+kaktus(70,1540,.75),
 t=>sky('g5','#6fd0ff','#e8fbe0')+sun(240,740,t)+cloud((560+t*13)%1400-160,660,.9)+daraxt(100,1490,1.15,'#3fa34f','#5cc062')+daraxt(990,1490,1.2,'#3fa34f','#5cc062')+yer('#9bd66a','#6cbf50')+[[130,1760,'#ffb02e'],[960,1800,'#ff6b9a'],[800,1860,'#fff']].map(f=>flower(...f,t)).join(''),
 t=>sky('g6','#58c4f5','#dff6ff')+sun(850,740,t)+cloud((200+t*15)%1400-160,680,.9)+yer('#8fd873','#5fbd55')+E(540,1830,700,170,'#3fb0ea')+E(540,1845,640,140,'#74cdf7')+S(`M${260+sin(t*2)*20} 1800 h110 M${690-sin(t*2)*20} 1850 h130`,'#e6f8ff',10)+qamish(70,1720,t)+qamish(990,1740,t),
 t=>sky('g7','#8fe0b0','#f3ffd9')+[40,130,960,1050].map((x,j)=>G(`translate(${x} 1520) rotate(${sin(t*1.5+j)*1.2})`,Array.from({length:9},(_,i)=>`<rect x="-24" y="${-118-i*118}" width="48" height="112" rx="12" fill="${(i+j)%2?'#57b85c':'#74cc68'}"/>`).join('')+[2,4,6].map(i=>P(`M20 ${-i*118} q70 -70 150 -30 q-60 60 -150 30 Z`,'#3f9f4c',j>1?'transform="scale(-1 1)"':'')).join(''))).join('')+yer('#a4dc7c','#78c75c'));
BC.push(['#a8862a','#c4a23a','#d9bb55'],['#2f8f45','#46ab55','#68c870'],['#2c8f6a','#3fae82','#5fcb9c'],['#3c9a4a','#55b55c','#7ccf72']);
Q=[['Cho‘lda yuradi,','o‘rkachi bor'],['Daraxtda yashaydi,','yong‘oq yig‘adi'],['Suvda suzadi,','«g‘aq-g‘aq» deydi'],['Oq-qora ayiqcha,','bambuk yeydi']];
NM=['TUYA','OLMAXON','O‘RDAK','PANDA'];NS=[260,185,230,240];BI=[4,5,6,7];
AN.splice(0,4,camel,squirrel,duck,panda);AS.splice(0,4,.98,1.08,1.22,1.12);
CL=[t=>G('translate(0 -330) scale(1.15)',orkach()),t=>G('translate(60 -130) scale(1.1)',oDum(t))+yongoq(-150,-470,1.15),t=>G('translate(0 -280)',orBosh(t)),t=>G('translate(0 -400)',pQul())+bambuk(0,-400,10,t)+E(0,-270,200,150,'#fff')];
CY=[20,60,-50,10];IN=[duck,panda,squirrel];OU=[camel,squirrel,duck,panda];
