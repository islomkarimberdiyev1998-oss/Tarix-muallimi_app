// «Kim yashiringan?» – 40 s vertikal multfilm. frame(t) → SVG (vaqtga bog'liq, tasodifsiz).
let T0=4.8,RD=7.6,OUT=35.2;const END=40;
const {sin,cos,PI,min,max,abs,floor,pow}=Math,cl=(x,a=0,b=1)=>min(b,max(a,x));
const ease=x=>1-pow(1-cl(x),3),back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*pow(x-1,3)+c*pow(x-1,2)};
const rnd=i=>{const s=sin(i*127.1+31.7)*43758.5453;return s-floor(s)};
const E=(x,y,rx,ry,f,a='')=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry??rx}" fill="${f}" ${a}/>`;
const P=(d,f,a='')=>`<path d="${d}" fill="${f}" ${a}/>`;
const S=(d,c,w,a='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
const G=(tr,s,a='')=>`<g transform="${tr}" ${a}>${s}</g>`;
const R=(d,x=0,y=0)=>`rotate(${d} ${x} ${y})`;
const TX=(s,x,y,sz,f,st='#fff',w=0,a='')=>`<text x="${x}" y="${y}" font-size="${sz}" text-anchor="middle" fill="${f}" stroke="${st}" stroke-width="${w}" paint-order="stroke" stroke-linejoin="round" ${a}>${s}</text>`;
function eye(x,y,r,t,lx=0){const b=(t%2.7)<.13?.1:1;
  return G(`translate(${x} ${y}) scale(1 ${b})`,E(0,0,r,r*1.15,'#fff')+E(lx*r*.3,r*.1,r*.68,r*.8,'#2b1d3a')+E(lx*r*.3-r*.22,-r*.25,r*.25,r*.27,'#fff')+E(lx*r*.3+r*.22,r*.38,r*.12,r*.12,'#fff'))}
const smile=(x,y,w,c='#5a2a3a')=>P(`M${x-w} ${y} Q${x} ${y+w*1.7} ${x+w} ${y} Z`,c)+E(x,y+w*.55,w*.42,w*.24,'#ff7d8f');
const cheeks=(x,y,c='#ff9db0')=>E(-x,y,34,22,c,'opacity=".7"')+E(x,y,34,22,c,'opacity=".7"');

// ---- hayvonlar: (0,0) – oyoq osti, yuqoriga manfiy
function ear(x,a,t){return G(`translate(${x} -590) rotate(${a+sin(t*5+x)*5})`,E(0,-165,54,185,'#efe9ff')+E(0,-155,27,135,'#ffb3c7'))}
function rabbit(t){const w=sin(t*9)*10;return ear(-78,-9,t)+ear(78,9,t)
 +E(150,-120,50,50,'#fff')+E(0,-190,175,195,'#efe9ff')+E(0,-165,110,140,'#fff')
 +E(-85,-22,82,38,'#e2d9fb')+E(85,-22,82,38,'#e2d9fb')
 +E(0,-460,205,175,'#f6f2ff')+eye(-78,-480,42,t)+eye(78,-480,42,t)+cheeks(135,-410)
 +E(0,-425,24,17,'#ff7fa0')+smile(0,-398,34)+`<rect x="-15" y="-399" width="30" height="15" rx="5" fill="#fff"/>`
 +G('translate(0 45) '+R(w,60,-250),P('M-35 -290 L85 -300 L20 -70 Z','#ff8b2e','stroke="#ff8b2e" stroke-width="26" stroke-linejoin="round"')+S('M-5 -235 L35 -238 M10 -180 L38 -183','#e06f14',9)+S('M25 -312 L2 -350 M28 -312 L30 -360 M32 -312 L58 -350','#46b749',22))
 +E(-85,-225,42,34,'#e2d9fb')+E(105,-235,42,34,'#e2d9fb')}
function lionTail(t){const a=sin(t*6)*13;return G(`rotate(${a})`,S('M0 0 C30 -110 -40 -200 20 -300','#f3a935',38)+E(22,-335,58,78,'#a9501a',`transform="${R(12,22,-335)}"`)+E(12,-350,25,42,'#c96a28'))}
function lion(t){let m='';for(let i=0;i<14;i++){const a=i/14*2*PI+sin(t*2)*.05;m+=E(cos(a)*188,-450+sin(a)*178,72,72,i%2?'#b85a1c':'#d2742a')}
 return G('translate(130 -110) rotate(38)',lionTail(t))+E(0,-185,170,190,'#f7b742')+E(0,-160,105,140,'#ffe0a0')
 +E(-90,-24,80,40,'#eda22c')+E(90,-24,80,40,'#eda22c')+E(-150,-225,44,90,'#f7b742',`transform="${R(28+sin(t*9)*14,-120,-290)}"`)+E(150,-225,44,90,'#f7b742',`transform="${R(-28,120,-290)}"`)
 +m+E(-125,-600,48,48,'#f7b742')+E(125,-600,48,48,'#f7b742')+E(-125,-600,24,24,'#ffb3a0')+E(125,-600,24,24,'#ffb3a0')
 +E(0,-450,175,165,'#ffc552')+eye(-68,-480,38,t)+eye(68,-480,38,t)+cheeks(118,-410,'#ff9a6a')
 +E(-34,-390,48,38,'#fff0cf')+E(34,-390,48,38,'#fff0cf')+P('M-28 -432 L28 -432 L0 -402 Z','#7a3a22','stroke="#7a3a22" stroke-width="12" stroke-linejoin="round"')+smile(0,-368,32)
 +G(`translate(0 ${-655+sin(t*8)*5})`,P('M-95 30 L-110 -75 L-52 -22 L0 -105 L52 -22 L110 -75 L95 30 Z','#ffd91f','stroke="#ff9f0f" stroke-width="10" stroke-linejoin="round"')+E(0,-10,14,14,'#ff4d6d')+E(-58,2,11,11,'#38b6ff')+E(58,2,11,11,'#38b6ff'))}
function drops(x,y,t){let s='';for(let i=0;i<9;i++){const u=(t*1.1+i/9)%1,dx=(i-4)*42*u,yy=y-190*u+330*u*u;s+=P(`M${x+dx} ${yy-22} q17 24 0 34 q-17 -10 0 -34`,'#39b5ff',`opacity="${1-u*u}"`)}return s}
function trunkUp(t){const a=sin(t*5)*6;return drops(20,-430,t)+G(`rotate(${a})`,S('M0 20 C-30 -140 -60 -250 20 -400','#84a9e0',96)+S('M-52 -120 l62 -14 M-62 -200 l66 -4 M-50 -280 l64 10','#6b91cc',10)+E(22,-420,50,24,'#6b91cc')+E(22,-424,28,12,'#4e6fa6'))}
function elephant(t){const f=sin(t*6)*7;
 return G(R(-f,-130,-480),E(-245,-470,150,185,'#7da3dc')+E(-245,-460,100,135,'#ffb9c9'))+G(R(f,130,-480),E(245,-470,150,185,'#7da3dc')+E(245,-460,100,135,'#ffb9c9'))
 +E(0,-210,215,205,'#93b7ea')+E(0,-170,135,140,'#b6d1f6')+`<rect x="-190" y="-130" width="130" height="130" rx="50" fill="#84a9e0"/><rect x="60" y="-130" width="130" height="130" rx="50" fill="#84a9e0"/>`
 +[-155,-125,-95,95,125,155].map(x=>E(x,-14,13,11,'#f3f7ff')).join('')
 +E(0,-500,200,185,'#9dc0f0')+eye(-88,-530,40,t)+eye(88,-530,40,t)+cheeks(140,-455)
 +P('M-75 -400 q-25 60 -62 66 q0 -50 22 -84 Z','#fffdf2')+P('M75 -400 q25 60 62 66 q0 -50 -22 -84 Z','#fffdf2')
 +S(`M0 -460 C0 -330 20 -260 ${110+sin(t*5)*18} -270 S${215+sin(t*5)*25} -370 ${190+sin(t*5)*25} -410`,'#84a9e0',74)+S('M-28 -400 q28 14 56 0 M-22 -345 q30 14 56 -4','#6b91cc',9)
 +drops(195+sin(t*5)*25,-430,t)}
const fish=(x,y,a)=>G(`translate(${x} ${y}) rotate(${a})`,P('M60 0 L115 -42 L105 0 L115 42 Z','#ff8a3d')+E(0,0,75,42,'#ffab4a')+E(-38,-10,9,9,'#2b1d3a')+S('M-5 -22 q14 22 0 44 M25 -18 q12 18 0 36','#f07a25',7));
function flipUp(t){const a=sin(t*7)*12;return G(`rotate(${a})`,E(0,-120,58,190,'#34456f')+E(8,-120,28,150,'#44578a')+fish(-5,-320,-12))}
function penguin(t){const w=sin(t*9)*16;
 return E(-80,-16,80,30,'#ff9d2e')+E(80,-16,80,30,'#ff9d2e')
 +G(R(-35-w,150,-420),E(195,-300,46,150,'#2c3b61'))+G(R(150+w*.6,-150,-400),E(-165,-280,46,150,'#2c3b61')+fish(-150,-130,200))
 +E(0,-330,215,320,'#34456f')+E(0,-265,155,240,'#fff')+E(-72,-470,92,98,'#fff')+E(72,-470,92,98,'#fff')
 +eye(-72,-485,40,t)+eye(72,-485,40,t)+cheeks(125,-405)+P('M-48 -425 Q0 -465 48 -425 Q0 -350 -48 -425 Z','#ff9d2e')+S('M-40 -421 Q0 -405 40 -421','#d97410',7)
 +S('M-175 -335 Q0 -260 175 -335','#ff4d5e',56)+G(R(sin(t*6)*8,95,-300),`<rect x="72" y="-310" width="58" height="150" rx="16" fill="#e63a4d"/>`)
 +G('translate(0 -630)',P('M-150 35 Q-140 -105 0 -112 Q140 -105 150 35 Z','#ff4d5e')+`<rect x="-172" y="10" width="344" height="58" rx="29" fill="#fff"/>`+E(0,-125,44,44,'#fff'))}

// ---- fonlar
const cloud=(x,y,s,o=1)=>G(`translate(${x} ${y}) scale(${s})`,E(0,0,95,52,'#fff')+E(-75,18,62,38,'#fff')+E(80,16,70,40,'#fff')+E(-25,-32,56,48,'#fff'),`opacity="${o}"`);
function sky(id,a,b){return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`}
function sun(x,y,t,c='#ffe14d',c2='#fff3a0'){let r='';for(let i=0;i<12;i++)r+=`<rect x="-13" y="-205" width="26" height="62" rx="13" fill="${c}" transform="rotate(${i*30+t*14})"/>`;return G(`translate(${x} ${y})`,r+E(0,0,122,122,c)+E(-18,-18,86,86,c2,'opacity=".55"'))}
const flower=(x,y,c,t)=>G(`translate(${x} ${y}) rotate(${sin(t*2+x)*7})`,S('M0 0 V-62','#2f9e44',9)+[0,72,144,216,288].map(a=>E(0,-26,16,22,c,`transform="translate(0 -72) rotate(${a})"`)).join('')+E(0,-72,14,14,'#ffe14d'));
const BG=[
 t=>sky('g0','#4cc3ff','#d6f6ff')+sun(890,610,t)+cloud((160+t*16)%1400-160,600,1)+cloud((800+t*11)%1400-160,760,.7,.9)
   +E(180,1500,640,420,'#8bdc6a')+E(930,1530,600,400,'#74cf5c')+`<rect y="1480" width="1080" height="440" fill="#5cbf4a"/>`+E(540,1500,900,90,'#5cbf4a')
   +[[80,1650,'#ff6b9a'],[210,1770,'#fff'],[960,1680,'#ffb02e'],[840,1800,'#ff6b9a'],[560,1840,'#c78bff'],[370,1850,'#ffb02e']].map(f=>flower(...f,t)).join(''),
 t=>sky('g1','#ff9a4d','#ffe9a8')+sun(230,640,t,'#fff0a0','#fff')+E(200,1500,700,330,'#eeb04c')+E(950,1520,620,300,'#e4a23e')
   +[[860,1330,1],[90,1390,.65]].map(([x,y,s])=>G(`translate(${x} ${y}) scale(${s})`,S('M0 0 C10 -120 -10 -170 10 -260 M8 -180 L95 -285 M4 -170 L-85 -280','#7a4a24',30)+E(0,-310,215,58,'#7fa63a')+E(-90,-345,110,45,'#93ba48')+E(95,-350,120,48,'#93ba48'))).join('')
   +`<rect y="1480" width="1080" height="440" fill="#d9943a"/>`+E(540,1490,900,80,'#d9943a')
   +Array.from({length:16},(_,i)=>G(`translate(${i*72+10} ${1640+rnd(i)*250}) rotate(${sin(t*2+i)*6})`,S('M0 0 Q-8 -40 -24 -62 M0 0 V-76 M0 0 Q8 -40 24 -62','#b87523',9))).join(''),
 t=>sky('g2','#2fbf9a','#c9f7c0')+E(120,1050,420,520,'#4fc77a','opacity=".7"')+E(980,1030,420,560,'#43bb70','opacity=".7"')
   +[[70,1500,1],[1010,1500,-1]].map(([x,y,d])=>G(`translate(${x} ${y}) scale(${d} 1)`,S('M0 0 C-20 -300 50 -500 30 -800','#8a5a32',58)+[-150,-105,-60,-15,25].map((a,i)=>P('M0 0 Q170 -95 340 25 Q170 10 0 0 Z',i%2?'#1f9d55':'#2bb566',`transform="translate(30 -800) rotate(${a+35+sin(t*1.7+i)*4})"`)).join(''))).join('')
   +`<rect y="1470" width="1080" height="450" fill="#3aa655"/>`+E(540,1490,900,80,'#3aa655')+E(540,1800,520,110,'#49b9f0')+E(540,1790,440,80,'#7fd4ff')
   +S(`M${330+sin(t*2)*20} 1790 h90 M${640-sin(t*2)*20} 1815 h110`,'#e6f8ff',9),
 t=>sky('g3','#3b6fe0','#c9f1ff')+S(`M-50 ${640+sin(t)*20} Q270 ${470+sin(t)*30} 540 620 T1130 540`,'#7dffcf',70,'opacity=".28"')+S(`M-50 ${730+cos(t)*20} Q300 600 560 710 T1130 640`,'#c59bff',56,'opacity=".28"')
   +P('M-40 1500 L120 1050 L230 1190 L330 1010 L520 1500 Z','#e3f6ff')+P('M330 1010 L520 1500 L350 1500 Z','#b5dcf5')+P('M620 1500 L800 1090 L890 1200 L990 1040 L1160 1500 Z','#e3f6ff')+P('M990 1040 L1160 1500 L1010 1500 Z','#b5dcf5')
   +`<rect y="1470" width="1080" height="450" fill="#eefaff"/>`+E(540,1485,900,70,'#eefaff')+E(300,1780,250,42,'#c8eaff')+E(840,1700,190,30,'#c8eaff')
   +Array.from({length:46},(_,i)=>{const y=(rnd(i)*1920+t*(90+rnd(i+9)*120))%1920;return E(rnd(i+50)*1080+sin(t+i)*26,y,5+rnd(i+3)*9,undefined,'#fff','opacity=".9"')}).join('')];
const BC=[['#2f9e44','#3fb757','#56cc6c'],['#a8862a','#c4a23a','#d9bb55'],['#14794a','#1f9d5f','#35b877'],['#b9ddf5','#dcf1fd','#fff']];
function bush(k,t,open,shake){const [a,b,c]=BC[k];const half=d=>{const x=d*open*760,s=sin(t*38)*shake*9;
  let o=E(d*330,-90,215,205,a)+E(d*150,-225,215,205,a)+E(d*400,-20,190,140,a)+E(d*120,-90,230,190,b)+E(d*290,-150,150,130,b)+E(d*150,-260,125,105,c)+E(d*330,-150,82,66,c);
  if(k==0)o+=[[90,-120],[250,-230],[350,-60]].map(p=>E(d*p[0],p[1],20,20,'#ff4d6d')+E(d*p[0]-6,p[1]-6,6,6,'#fff')).join('');
  return G(`translate(${x+s} ${open*60}) rotate(${d*open*18})`,o)};return G('translate(540 1600)',half(-1)+half(1)+(open<.02?E(0,-250,130,150,b)+E(0,-60,210,130,a):''))}
const rays=(t,o)=>G('translate(540 1180)',Array.from({length:14},(_,i)=>P('M0 0 L-120 -1500 L120 -1500 Z','#fff',`transform="rotate(${i*360/14+t*22})"`)).join(''),`opacity="${o}"`);
const CO=['#ff4d6d','#ffd91f','#38b6ff','#57d163','#b06bff','#ff8b2e'];
function confetti(u,n=70){if(u<0||u>2.6)return'';let s='';for(let i=0;i<n;i++){const a=rnd(i)*2*PI,v=500+rnd(i+7)*900,x=540+cos(a)*v*(1-pow(.12,u)),y=1100+sin(a)*v*(1-pow(.12,u))+520*u*u;
  s+=`<rect x="-14" y="-9" width="28" height="18" rx="4" fill="${CO[i%6]}" opacity="${cl(2.6-u)}" transform="translate(${x} ${y}) rotate(${u*400*(rnd(i+2)-.5)*3+i*40})"/>`}return s}
const star=(x,y,r,f,a='')=>{let d='';for(let i=0;i<10;i++){const q=i*PI/5-PI/2,z=i%2?r*.5:r;d+=(i?'L':'M')+(x+cos(q)*z)+' '+(y+sin(q)*z)}return P(d+'Z',f,`stroke="${f}" stroke-width="${r*.22}" stroke-linejoin="round" ${a}`)};
function stars(n,pop){let s=`<rect x="300" y="196" width="480" height="104" rx="52" fill="#2b1d5a" opacity=".55"/>`;for(let i=0;i<4;i++){const k=i===n-1?pop:1;s+=star(375+i*110,250,34,'#fff',i<n?'opacity="0"':'opacity=".35"');if(i<n)s+=G(`translate(${375+i*110} 250) scale(${k})`,star(0,0,36,'#ffd91f'))}return s}
let Q=[['Quloqlari uzun-uzun,','sabzini yaxshi ko‘radi'],['Yoli qalin, ovozi baland,','hayvonlar shohi'],['Xartumi uzun,','o‘zi juda katta'],['Muz ustida yuradi,','baliqni yaxshi ko‘radi']];
let NM=['QUYON','SHER','FIL','PINGVIN'],AN=[rabbit,lion,elephant,penguin],AS=[1.12,1.1,1.08,1.08];
let CL=[t=>ear(-78,-9,t)+ear(78,9,t),t=>G('translate(40 -520) scale(1.25)',lionTail(t)),t=>G('translate(0 -470)',trunkUp(t)),t=>G('translate(60 -590)',flipUp(t))];
let CY=[300,250,230,310];
let IN=[rabbit,penguin,lion],OU=[elephant,lion,rabbit,penguin],NS=[250,250,250,205],BI=[0,1,2,3]; // intro, yakun, javob shrifti, fonlar
function title(t,o=0){const w=['KIM','YASHIRINGAN?'];return G(`translate(0 ${o})`,w.map((s,i)=>G(`translate(540 ${480+i*165}) scale(${back((t+.35-i*.12)/.5)*(1+sin(t*5+i)*.015)}) rotate(${sin(t*3+i*2)*1.6})`,TX(s,0,0,i?142:190,i?'#ffd91f':'#fff','#4a1f9e',34))).join(''))}
function round(k,u,t){const c=u>=5.5?1:0,r=u-5.5,op=c?ease(r/.45):0,inn=ease(u/.45),cs=k?0:0;
  let s=BG[BI[k]](t);if(c)s+=rays(t,.3*cl(r*4));
  if(!c){const up=back((u-.5)/.6);s+=G(`translate(540 ${1560+CY[k]+(1-up)*(k?300:200)})`,CL[k](t))}
  else{const j=back(r/.5),hop=-abs(sin(max(0,r-.45)*7))*46*cl(2.6-r);s+=E(540,1610,240*j,34,'#000','opacity=".16"')
    +G(`translate(540 ${1610+hop+(1-j)*260}) scale(${AS[k]*(.55+.45*j)} ${AS[k]*(.55+.45*j)*(1+sin(r*14)*.02)})`,AN[k](t))}
  s+=bush(BI[k],t,op,c?0:(u>4.2?1:(u%1.6<.35?.6:0)));
  if(!c){s+=G(`translate(540 ${430-(1-back(u/.5))*500})`,`<rect x="-475" y="-90" width="950" height="250" rx="60" fill="#fff"/><rect x="-475" y="-90" width="950" height="250" rx="60" fill="none" stroke="#7b3ff2" stroke-width="12"/>`+TX(Q[k][0],0,12,74,'#4a1f9e')+TX(Q[k][1],0,108,74,'#ff3f74'));
    if(u>4.3){const q=(u-4.3)/.4,n=3-floor(q),f=q%1;s+=G(`translate(540 1430) scale(${1.45-.45*ease(f*2)})`,E(0,0,150,150,CO[n-1])+E(0,0,150,150,'none','stroke="#fff" stroke-width="16"')+TX(n,0,72,210,'#fff'))}}
  else s+=G(`translate(540 520) scale(${back(r/.45)}) rotate(${sin(t*5)*2.5})`,TX(NM[k]+'!',0,0,NS[k],'#ffd91f','#4a1f9e',42));
  if(c)s+=confetti(r);
  s+=stars(k+c,c?back((r-.25)/.4):1);
  return s}
function intro(t){let s=BG[0](t);const eyes=[[330,1390,30],[540,1480,38],[745,1385,30]];
  IN.forEach((A,i)=>{const pk=sin(t*2.4+i*2);s+=G(`translate(${[300,560,820][i]} ${1640+(pk>0?-pk*250:0)}) scale(.62)`,A(t))});
  s+=bush(0,t,0,t%1.1<.4?.8:0)+eyes.map(([x,y,r],i)=>E(x,y,r*3.1,r*1.9,'#0f4d27')+eye(x-r*1.15,y,r,t+i*.8,sin(t*3))+eye(x+r*1.15,y,r,t+i*.8,sin(t*3))).join('');
  return s+title(t)}
function outro(t){const u=t-OUT;let s=BG[0](t)+rays(t,.35);
  [[OU[0],310,1310,.66],[OU[1],790,1310,.66],[OU[2],290,1790,.68],[OU[3],790,1790,.66]].forEach(([A,x,y,z],i)=>{const j=back((u-.1-i*.12)/.5);s+=E(x,y,150*j,22,'#000','opacity=".15"')+G(`translate(${x} ${y-abs(sin(t*6+i*.8))*42}) scale(${z*max(0,j)}) rotate(${sin(t*6+i)*4})`,A(t+i*.4))});
  s+=confetti(u)+confetti(u-2);
  s+=G(`translate(540 480) scale(${back(u/.5)}) rotate(${sin(t*4)*2})`,TX('BARAKALLA!',0,0,172,'#ffd91f','#4a1f9e',38))+(u>2.4?G(`translate(540 620) scale(${back((u-2.4)/.4)})`,TX('Yana o‘ynaymizmi?',0,0,96,'#fff','#4a1f9e',26)):'');
  return s+stars(4,1)}
function frame(t){let s,w=0;if(t<T0)s=intro(t);else if(t<OUT){const k=floor((t-T0)/RD+1e-9);s=round(k,t-T0-k*RD,t)}else s=outro(t);
  // sahnalar orasida rangli doira o'tishi
  [T0,T0+RD,T0+2*RD,T0+3*RD,OUT].forEach((c,i)=>{const d=t-c;if(abs(d)<.22)s+=E(540,960,1150*(1-abs(d)/.22),undefined,CO[i])});
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" font-family="Baloo" font-weight="800">${s}</svg>`}
