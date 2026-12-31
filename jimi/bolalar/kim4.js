// «Kim yashiringan?» 4-qism: maymun, zebra, boyqush, tipratikan
const mir=f=>f+G('scale(-1 1)',f);
const banan=(x,y,a,s=1)=>G(`translate(${x} ${y}) rotate(${a}) scale(${s})`,P('M-20 -110 C60 -90 90 40 -10 110 C-30 116 -44 100 -34 88 C0 30 -10 -50 -44 -90 Z','#ffd91f','stroke="#f0a800" stroke-width="8" stroke-linejoin="round"')+S('M-32 -100 L-44 -126','#7a4a24',18));
const mDum=t=>G(`rotate(${sin(t*4)*8})`,S('M0 0 C130 10 190 -120 130 -230 C90 -300 10 -270 30 -205 C40 -170 80 -175 84 -200','#8a4f2a',36));
const mQuloq=()=>mir(E(205,0,72,74,'#8a4f2a')+E(208,4,44,46,'#ffcfa0'));
function monkey(t){const w=sin(t*7)*10;return G('translate(110 -90)',mDum(t))+mir(E(85,-26,80,42,'#ffcfa0'))+E(0,-185,150,175,'#8a4f2a')+E(0,-165,98,125,'#ffcfa0')
 +G(R(34+w,-120,-280),E(-150,-215,40,92,'#7a4322')+E(-150,-135,36,32,'#ffcfa0'))+G(R(-112+w,115,-290),E(140,-205,40,110,'#7a4322')+banan(150,-60,100,1.15)+E(142,-95,40,38,'#ffcfa0'))
 +G('translate(0 -470)',mQuloq())+E(0,-480,200,175,'#96582f')+mir(E(62,-505,82,88,'#ffdcb5'))+E(0,-420,130,95,'#ffdcb5')+P('M-40 -640 Q-20 -720 10 -650 Q40 -710 50 -635 Z','#96582f','stroke="#96582f" stroke-width="16" stroke-linejoin="round"')
 +eye(-66,-510,40,t)+eye(66,-510,40,t)+cheeks(125,-425)+E(-16,-440,8,10,'#7a4322')+E(16,-440,8,10,'#7a4322')+smile(0,-405,42)}
const zYol=()=>P('M-36 60 L-44 -40 L-22 -150 L0 -60 L22 -150 L44 -40 L36 60 Z','#2f2a40','stroke="#2f2a40" stroke-width="20" stroke-linejoin="round"');
const zQul=t=>[1,-1].map(d=>G(`scale(${d} 1) rotate(${12+sin(t*5)*6} 90 0)`,E(105,-60,44,92,'#fff')+E(105,-52,24,62,'#ffb3c7')+P('M72 -122 Q105 -170 138 -122 Q105 -104 72 -122 Z','#2f2a40'))).join('');
const yl=(d,w=26)=>S(d,'#2f2a40',w);
function zebra(t){return G(`translate(150 -230) rotate(${-20+sin(t*5)*12})`,S('M0 0 Q70 20 80 110','#fff',24)+E(84,140,26,44,'#2f2a40'))
 +[-110,-42,42,110].map((x,i)=>`<rect x="${x-34}" y="-160" width="68" height="160" rx="26" fill="${i%3?'#fff':'#ece8f6'}"/><rect x="${x-35}" y="-34" width="70" height="36" rx="13" fill="#2f2a40"/>`+yl(`M${x-28} -95 H${x+28} M${x-28} -60 H${x+28}`,13)).join('')
 +E(0,-240,195,160,'#fff')+mir(yl('M186 -290 Q140 -285 112 -262 M194 -235 Q150 -232 116 -215 M180 -180 Q142 -182 112 -168'))
 +G('translate(0 -640)',zYol())+G('translate(0 -590)',zQul(t))+E(0,-520,150,150,'#fff')+E(0,-420,112,100,'#fff')
 +mir(yl('M142 -570 Q112 -580 100 -604 M150 -520 Q128 -520 114 -530 M142 -470 Q120 -468 106 -478',20))+yl('M0 -662 V-590 M-34 -650 L-26 -604 M34 -650 L26 -604',17)
 +eye(-60,-528,38,t)+eye(60,-528,38,t)+E(0,-395,112,76,'#5a5170')+E(-40,-415,13,17,'#2f2a40')+E(40,-415,13,17,'#2f2a40')+smile(0,-382,30)+cheeks(118,-455)
 +S('M-120 -318 Q0 -262 120 -318','#ff4d8d',30)+star(0,-272,34,'#ffd91f')}
const bPat=()=>mir(P('M70 0 L150 -130 L185 20 Z','#8a5a3a','stroke="#8a5a3a" stroke-width="24" stroke-linejoin="round"')+P('M110 -15 L148 -90 L164 0 Z','#ffc9a0'));
const bKoz=t=>mir(E(88,0,104,104,'#ffe9c4'))+mir(E(88,0,76,76,'#ffb02e'))+eye(-88,0,62,t)+eye(88,0,62,t);
function owl(t){const w=sin(t*8)*14;return mir(S('M50 -20 V0 M50 -4 L22 6 M50 -4 L50 10 M50 -4 L78 6','#ff9d2e',20))+E(0,-265,215,250,'#a06a45')+E(0,-220,145,185,'#ffe9c4')
 +[0,1,2].map(r=>[-1,0,1].slice(r==2?1:0,r==2?2:3).map(i=>S(`M${i*80-26} ${-270+r*66} q26 34 52 0`,'#d9a273',13)).join('')).join('')
 +G(R(24+w,-170,-370),E(-215,-250,62,150,'#8a5a3a')+S('M-245 -200 q30 26 56 0 M-240 -260 q26 24 52 0','#a87450',10))+G(R(-24-w,170,-370),E(215,-250,62,150,'#8a5a3a')+S('M189 -200 q30 26 56 0 M189 -260 q26 24 52 0','#a87450',10))
 +G('translate(0 -590)',bPat())+E(0,-470,205,160,'#a06a45')+G('translate(0 -485)',bKoz(t))+P('M-30 -432 L30 -432 L0 -375 Z','#ff9d2e','stroke="#ff9d2e" stroke-width="16" stroke-linejoin="round"')+cheeks(165,-385)}
const igna=(rx,ry,n,a0,a1,c,L=62)=>{let d='';for(let i=0;i<n;i++){const a=(a0+(a1-a0)*i/(n-1))*PI/180,h=.13,x=cos(a),y=sin(a);d+=`M${cos(a-h)*rx} ${sin(a-h)*ry} L${x*(rx+L)} ${y*(ry+L)} L${cos(a+h)*rx} ${sin(a+h)*ry} Z `}return P(d,c,`stroke="${c}" stroke-width="12" stroke-linejoin="round"`)};
const tik=t=>G(`scale(${1+sin(t*6)*.015})`,igna(262,248,19,-205,25,'#5f3d28')+E(0,0,270,255,'#5f3d28')+igna(195,185,15,-200,20,'#85583a',44)+E(0,10,205,195,'#85583a'));
const olmacha=(x,y,s)=>G(`translate(${x} ${y}) scale(${s})`,S('M0 -50 Q4 -80 20 -92','#5a3a1c',11)+E(30,-78,26,13,'#57d163','transform="rotate(-24 30 -78)"')+E(-22,0,50,54,'#f5334b')+E(22,0,50,54,'#f5334b')+E(-34,-18,11,18,'#ff9aa6'));
function hedgehog(t){return G('translate(0 -300)',tik(t))+olmacha(110,-560,1.05)+mir(E(78,-22,66,36,'#e9b98d'))+E(0,-205,165,185,'#ffe3c2')
 +G(R(16+sin(t*8)*10,-130,-190),E(-160,-150,36,60,'#f0c79c'))+G(R(-16-sin(t*8)*10,130,-190),E(160,-150,36,60,'#f0c79c'))
 +mir(E(128,-420,44,44,'#e9b98d')+E(128,-420,24,24,'#ffb3a0'))+E(0,-330,162,132,'#ffeed8')+eye(-64,-350,40,t)+eye(64,-350,40,t)+cheeks(116,-290)+E(0,-300,34,27,'#33202a')+E(-10,-309,9,7,'#fff')+smile(0,-262,30)}
const archa=(x,y,s,c)=>G(`translate(${x} ${y}) scale(${s})`,`<rect x="-24" y="-40" width="48" height="90" fill="#7a4a24"/>`+[0,1,2].map(i=>P(`M${-170+i*38} ${-30-i*150} L0 ${-290-i*150} L${170-i*38} ${-30-i*150} Z`,c,`stroke="${c}" stroke-width="26" stroke-linejoin="round"`)).join(''));
const daraxt=(x,y,s,a,b)=>G(`translate(${x} ${y}) scale(${s})`,`<rect x="-32" y="-300" width="64" height="320" rx="20" fill="#8a5a32"/>`+E(-90,-360,130,120,a)+E(90,-350,130,115,a)+E(0,-450,150,135,b));
const yer=(a,b)=>E(180,1520,640,330,a)+E(930,1540,600,320,a)+`<rect y="1480" width="1080" height="440" fill="${b}"/>`+E(540,1500,900,90,b);
BG.push(t=>sky('g4','#1b2a6b','#7a6fd0')+Array.from({length:34},(_,i)=>E(rnd(i)*1080,rnd(i+60)*1150,4+rnd(i+9)*6,undefined,'#fff',`opacity="${.4+.6*abs(sin(t*2+i))}"`)).join('')+E(230,760,125,125,'#fff3b8')+E(285,725,108,108,'#3a4391')+archa(110,1470,1.2,'#24507a')+archa(990,1470,1.3,'#24507a')+archa(330,1450,.8,'#33668f')+archa(770,1450,.85,'#33668f')+yer('#2f7a6a','#25695c'),
 t=>sky('g5','#ffc46b','#fff0d0')+sun(850,740,t)+cloud((300+t*13)%1400-160,680,.9)+daraxt(110,1490,1.1,'#f0782a','#ff9a3d')+daraxt(985,1490,1.15,'#e0532f','#f5733f')+yer('#e8b14c','#d99a38')+Array.from({length:12},(_,i)=>{const y=(rnd(i)*1500+t*110)%1500+350;return G(`translate(${rnd(i+30)*1080+sin(t*2+i)*40} ${y}) rotate(${t*90+i*40})`,P('M-22 0 Q0 -24 24 0 Q0 20 -22 0 Z',['#f0782a','#e0432f','#ffb02e'][i%3]))}).join(''));
BC.push(['#1f5a4a','#2c7561','#3d907a'],['#c2701f','#dc8a2e','#f0a84a']);
Q=[['Daraxtda sakraydi,','bananni yaxshi ko‘radi'],['Otga o‘xshaydi,','oq-qora yo‘l-yo‘l'],['Kechasi uchadi,','kunduzi uxlaydi'],['Ustida ignalari bor,','qo‘rqsa – koptok bo‘ladi']];
NM=['MAYMUN','ZEBRA','BOYQUSH','TIPRATIKAN'];NS=[225,250,210,158];BI=[2,1,4,5];
AN.splice(0,4,monkey,zebra,owl,hedgehog);AS.splice(0,4,1.12,1.08,1.14,1.12);
CL=[t=>G('translate(-40 -400)',mDum(t))+banan(-90,-440,-15,1.3),t=>G('translate(0 -440) scale(1.15)',zYol())+G('translate(0 -390) scale(1.15)',zQul(t)),t=>G('translate(0 -420)',bPat())+G('translate(0 -320)',E(0,10,200,150,'#a06a45')+bKoz(t)),t=>G('translate(0 -220) scale(.98)',tik(t))];
CY=[60,40,-95,10];IN=[zebra,monkey,hedgehog];OU=[monkey,zebra,owl,hedgehog];
