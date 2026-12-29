// «Kim yashiringan?» 2-qism: jirafa, toshbaqa, qurbaqa, tulki
const spot=(x,y,r,a=0)=>P('M-30 -22 L8 -34 L34 -8 L26 26 L-12 32 L-36 8 Z','#c97b2c',`transform="translate(${x} ${y}) rotate(${a}) scale(${r})" stroke="#c97b2c" stroke-width="10" stroke-linejoin="round"`);
const horn=(x,a,t)=>G(`translate(${x} 0) rotate(${a+sin(t*4+x)*3})`,S('M0 10 V-70','#f0b84a',26)+E(0,-84,25,25,'#8a4b22'));
const gEar=(d,t)=>G(`scale(${d} 1) rotate(${-14+sin(t*5)*8} 100 0)`,E(150,0,66,31,'#f6c65b')+E(152,3,42,16,'#ffb9a0'));
function giraffe(t){const n=sin(t*3)*3;
 return [-105,-45,45,105].map((x,i)=>`<rect x="${x-25}" y="-160" width="50" height="160" rx="22" fill="${i%3?'#eab043':'#f6c65b'}"/><rect x="${x-26}" y="-30" width="52" height="32" rx="12" fill="#8a4b22"/>`).join('')
 +E(0,-215,165,118,'#f6c65b')+spot(-105,-235,1.1,20)+spot(100,-215,1.2,70)+spot(-55,-165,.9)+spot(45,-160,.85,40)
 +G(R(n,0,-240),`<rect x="-58" y="-590" width="116" height="380" rx="55" fill="#f9cf6d"/>`+spot(-18,-300,.9,30)+spot(26,-370,.8,80)+spot(-22,-440,.75,10)
  +G('translate(0 -690)',horn(-42,-8,t)+horn(42,8,t))+G('translate(0 -640)',gEar(1,t)+gEar(-1,t))
  +E(0,-615,128,112,'#f9cf6d')+spot(0,-690,.55)+E(0,-545,108,72,'#fff0cf')+E(-34,-566,9,12,'#a8622e')+E(34,-566,9,12,'#a8622e')+eye(-60,-638,36,t)+eye(60,-638,36,t)+smile(0,-532,30)+cheeks(100,-588)
  +G(`translate(62 -510) rotate(${sin(t*8)*8})`,S('M0 0 Q50 10 95 -20','#2f9e44',9)+E(70,-26,34,17,'#57d163')+E(100,-10,30,15,'#3fb757')))}
const shell=()=>E(0,-245,262,225,'#2f8f5b')+E(0,-262,235,196,'#46b574')+[[0,-275],[-118,-300],[118,-300],[-62,-400],[62,-400],[-160,-205],[160,-205]].map(([x,y])=>P('M-46 0 L-23 -42 L23 -42 L46 0 L23 42 L-23 42 Z','#2f8f5b',`transform="translate(${x} ${y})" stroke="#2f8f5b" stroke-width="14" stroke-linejoin="round"`)+E(x,y,26,24,'#7bd99b')).join('');
function turtle(t){const w=sin(t*8)*14;
 return shell()+E(-120,-28,74,44,'#8ccf5a')+E(120,-28,74,44,'#8ccf5a')
 +G(R(24-w,-150,-230),E(-215,-250,84,44,'#9adb66'))+G(R(-24+w*.4,150,-230),E(215,-250,84,44,'#9adb66'))
 +E(0,-195,165,170,'#ffe9a8')+S('M-150 -230 H150 M-150 -160 H150 M0 -355 V-35','#e8c66a',9)
 +E(0,-440,158,138,'#a6e36f')+eye(-60,-465,42,t)+eye(60,-465,42,t)+cheeks(108,-405)+smile(0,-405,34,'#3f7a35')
 +G(`translate(95 -560) rotate(${sin(t*4)*10})`,[0,72,144,216,288].map(a=>E(0,-34,22,30,'#ff6b9a',`transform="rotate(${a})"`)).join('')+E(0,0,20,20,'#ffe14d'))}
const fEye=(x,y,t)=>E(x,y,86,84,'#52c152')+eye(x,y-4,54,t);
function frog(t){const p=1+sin(t*7)*.06;
 return E(-205,-75,95,78,'#3fae46')+E(205,-75,95,78,'#3fae46')+E(0,-170,190,165,'#52c152')+E(0,-140,130,125,'#d8f5a2')
 +[-150,150].map(x=>[-44,0,44].map(d=>E(x+d,-14,30,18,'#52c152')).join('')).join('')
 +S('M-120 -200 Q-150 -90 -95 -20 M120 -200 Q150 -90 95 -20','#46b04a',46)
 +G(`translate(0 -335) scale(${p} 1)`,E(0,0,238,138,'#5fd05f'))+fEye(-118,-440,t)+fEye(118,-440,t)
 +E(-16,-372,6,8,'#2f7d35')+E(16,-372,6,8,'#2f7d35')+S('M-120 -325 Q0 -235 120 -325','#2f7d35',14)+P('M-52 -289 Q0 -272 52 -289 Q40 -228 0 -226 Q-40 -228 -52 -289 Z','#ff7d8f')+cheeks(175,-325)
 +G(`translate(0 -485) rotate(${sin(t*4)*6})`,P('M-60 0 L-74 -70 L-34 -34 L0 -92 L34 -34 L74 -70 L60 0 Z','#ffd91f','stroke="#ff9f0f" stroke-width="9" stroke-linejoin="round"')+E(0,-14,10,10,'#ff4d6d'))}
function fTail(t){return G(R(sin(t*5)*9),P('M0 30 C-120 -60 -130 -240 -10 -400 C120 -270 130 -60 0 30 Z','#f0782a')+P('M-82 -262 Q-55 -335 -10 -400 Q50 -338 74 -262 Q44 -292 20 -256 Q-6 -296 -32 -254 Q-54 -290 -82 -262 Z','#fff6ea'))}
function fox(t){const w=sin(t*9)*12,er=(d)=>G(`scale(${d} 1) rotate(${sin(t*4)*3})`,P('M-168 -540 L-150 -710 L-40 -590 Z','#f0782a','stroke="#f0782a" stroke-width="24" stroke-linejoin="round"')+P('M-153 -680 L-150 -712 L-118 -676 Z','#4a2a2a','stroke="#4a2a2a" stroke-width="22" stroke-linejoin="round"')+P('M-138 -575 L-130 -645 L-82 -592 Z','#ffc9b0'));
 return G('translate(120 -70) rotate(42) scale(1.02)',fTail(t))+E(0,-185,155,185,'#f0782a')+P('M-85 -330 Q0 -20 85 -330 Z','#fff6ea')+E(0,-215,84,125,'#fff6ea')
 +E(-80,-24,72,38,'#4a2a2a')+E(80,-24,72,38,'#4a2a2a')+G(R(26+w,-120,-280),E(-150,-215,40,88,'#e06a20')+E(-150,-150,36,32,'#4a2a2a'))+G(R(-26,120,-280),E(150,-215,40,88,'#e06a20')+E(150,-150,36,32,'#4a2a2a'))
 +er(1)+er(-1)+E(0,-465,205,152,'#f58436')+E(-102,-415,98,84,'#fff6ea')+E(102,-415,98,84,'#fff6ea')+E(0,-398,78,68,'#fff6ea')
 +eye(-78,-488,38,t)+eye(78,-488,38,t)+cheeks(140,-415)+E(0,-436,30,22,'#33202a')+smile(0,-400,32)
 +S('M-140 -318 Q0 -250 140 -318','#38b6ff',50)+G(R(sin(t*6)*8,-80,-290),`<rect x="-112" y="-300" width="54" height="135" rx="16" fill="#1f95dd"/>`)}
Q=[['Bo‘yni juda uzun,','daraxt barglarini yeydi'],['Uyini orqasida','olib yuradi'],['Ko‘lda yashaydi,','«vaq-vaq» deydi'],['Dumi momiq,','mo‘ynasi malla-qizil']];
NM=['JIRAFA','TOSHBAQA','QURBAQA','TULKI'];NS=[235,185,205,250];BI=[1,0,2,3];
AN.splice(0,4,giraffe,turtle,frog,fox);AS.splice(0,4,.98,1.16,1.18,1.05);
CL=[t=>G('translate(0 -640) scale(1.7)',gEar(1,t)+gEar(-1,t)+horn(-42,-8,t)+horn(42,8,t)+E(0,60,118,80,'#f9cf6d')),t=>G('translate(0 -250) scale(1.05)',shell()),t=>G('translate(0 -300)',fEye(-118,-440,t)+fEye(118,-440,t)),t=>G('translate(30 -490) scale(1.05)',fTail(t))];
CY=[330,180,300,250];IN=[turtle,frog,fox];OU=[giraffe,fox,turtle,frog];
