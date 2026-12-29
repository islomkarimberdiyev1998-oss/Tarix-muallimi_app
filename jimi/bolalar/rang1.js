// «Sehrli sharlar» – 5 ta rang: shar yoriladi, ichidan shu rangdagi narsa chiqadi
T0=4.6;RD=6;OUT=34.6;const AT=3.5;
const face=(y,t,w=56,r=30)=>eye(-w,y,r,t)+eye(w,y,r,t)+smile(0,y+38,24)+G(`translate(0 ${y+32})`,cheeks(w+44,0));
const olma=t=>S('M0 -150 Q6 -215 40 -245','#7a4a24',22)+G(`translate(22 -205) rotate(${sin(t*4)*8})`,E(62,-6,66,30,'#3fb757',`transform="rotate(-20)"`))+P('M0 -140 C-70 -215 -235 -170 -225 10 C-215 160 -95 235 0 190 C95 235 215 160 225 10 C235 -170 70 -215 0 -140 Z','#f5334b')+E(-130,-60,34,62,'#ff8b98','transform="rotate(24 -130 -60)"')+face(10,t);
const limon=t=>G(R(-14),P('M-265 0 C-225 -30 -215 -165 0 -170 C215 -165 225 -30 265 0 C225 30 215 165 0 170 C-215 165 -225 30 -265 0 Z','#ffd91f')+E(-95,-92,70,28,'#fff3a0','transform="rotate(-24 -95 -92)"')+E(150,-190,72,32,'#57d163','transform="rotate(-28 150 -190)"'))+face(-8,t);
const bodring=t=>G(R(10),`<rect x="-125" y="-265" width="250" height="530" rx="125" fill="#35a845"/><rect x="-92" y="-225" width="46" height="430" rx="23" fill="#63cf6c"/><rect x="62" y="-205" width="30" height="400" rx="15" fill="#2a8c39"/>`+[[-10,-170],[25,150],[-20,190],[20,-215]].map(p=>E(p[0],p[1],10,10,'#2a8c39')).join('')+S('M0 -262 Q-6 -300 22 -325','#2a8c39',22)+face(-20,t,50));
const kit=t=>{let d='';for(let i=0;i<8;i++){const u=(t*1.2+i/8)%1,x=(i-3.5)*36*u;d+=E(x,-215-150*u+210*u*u,13,16,'#8fdcff',`opacity="${1-u*u}"`)}
  return d+G(`rotate(${sin(t*5)*9} 200 20)`,P('M190 40 C270 20 285 -40 270 -110 C320 -90 335 -70 345 -40 C365 -75 390 -85 425 -85 C410 0 330 80 210 110 Z','#1f7fe0'))+P('M-250 20 C-250 -130 -120 -195 10 -190 C150 -185 235 -90 250 40 C230 150 110 185 -20 185 C-160 185 -250 140 -250 20 Z','#2b95f5')+P('M-238 75 C-200 170 -110 185 -20 185 C80 185 175 165 222 95 C80 130 -90 130 -238 75 Z','#d6efff')+E(60,120,62,30,'#1f7fe0',`transform="rotate(${24+sin(t*6)*12} 60 120)"`)+G('translate(-70 0)',face(-15,t,72,32))};
const uzum=t=>S('M0 -190 Q0 -250 30 -275','#7a4a24',20)+P('M0 -200 C-60 -290 -165 -265 -175 -215 C-120 -165 -50 -170 0 -200 Z','#57d163')+P('M0 -200 C60 -290 165 -265 175 -215 C120 -165 50 -170 0 -200 Z','#3fb757')+[[-150,-120],[-50,-135],[50,-135],[150,-120],[-105,-30],[0,-40],[105,-30],[-60,60],[60,60],[0,140]].map(([x,y],i)=>E(x,y,72,72,i%2?'#8a3fe0':'#9b52ee')+E(x-22,y-24,16,16,'#d3adff')).join('')+face(-50,t);
const C=[['QIZIL','#f5334b','#c91b34',olma,'olma',['#8fdcff','#e3f8ff']],['SARIQ','#ffd91f','#f0a800',limon,'limon',['#a98bff','#eee3ff']],['YASHIL','#35c04a','#1f8f36',bodring,'bodring',['#ffb3d1','#fff0f6']],['KO‘K','#2b95f5','#1468c2',kit,'kit',['#ffd27a','#fff6db']],['BINAFSHA','#9b52ee','#6b28c2',uzum,'uzum',['#86e8c4','#e9fff6']]];
// mushukcha: (0,0) – oyoq osti
function cat(t,up=0,lx=0){const er=d=>G(`scale(${d} 1)`,P('M-150 -390 L-138 -535 L-40 -450 Z','#ffb257','stroke="#ffb257" stroke-width="22" stroke-linejoin="round"')+P('M-124 -430 L-120 -490 L-74 -446 Z','#ffc9d2')),w=sin(t*8)*8;
 return G(`translate(120 -60) rotate(${sin(t*4)*12})`,S('M0 0 C130 20 170 -90 120 -190','#f09a38',42))+E(0,-140,130,145,'#ffb257')+E(0,-115,85,105,'#fff3df')+E(-66,-20,58,32,'#fff3df')+E(66,-20,58,32,'#fff3df')
 +G(R(-28-w-up*78,105,-215),E(130,-165,34,76,'#ffb257')+E(132,-105,32,28,'#fff3df'))+G(R(28+w*(1-up)+up*78,-105,-215),E(-130,-165,34,76,'#ffb257')+E(-132,-105,32,28,'#fff3df'))
 +er(1)+er(-1)+E(0,-355,180,140,'#ffbf6e')+S('M0 -488 V-440 M-42 -480 L-36 -440 M42 -480 L36 -440','#ea8a2a',15)+E(0,-310,86,60,'#fff3df')
 +eye(-72,-375,40,t,lx)+eye(72,-375,40,t,lx)+cheeks(128,-315)+P('M-16 -334 H16 L0 -316 Z','#ff6f8f','stroke="#ff6f8f" stroke-width="8" stroke-linejoin="round"')+smile(0,-306,24)+S('M-108 -330 L-200 -345 M-108 -308 L-198 -300 M108 -330 L200 -345 M108 -308 L198 -300','#fff',6)
 +G('translate(0 -225)',P('M0 0 L-62 -34 L-62 34 Z M0 0 L62 -34 L62 34 Z','#ff4d6d','stroke="#ff4d6d" stroke-width="14" stroke-linejoin="round"')+E(0,0,18,18,'#ffd91f'))}
const ball=(c,d,t)=>P('M-24 262 L24 262 L0 222 Z',d,`stroke="${d}" stroke-width="12" stroke-linejoin="round"`)+P('M0 240 C-120 210 -205 90 -205 -30 C-205 -160 -110 -245 0 -245 C110 -245 205 -160 205 -30 C205 90 120 210 0 240 Z',c)+E(-88,-110,36,70,'#fff','opacity=".6" transform="rotate(26 -88 -110)"')+E(-120,-10,14,22,'#fff','opacity=".5"');
function land(g,t,id){return sky(id,...g)+cloud((180+t*17)%1400-160,700,.9)+cloud((820+t*12)%1400-160,1010,.7,.9)+E(200,1610,640,300,'#8bdc6a')+E(930,1630,600,280,'#74cf5c')+`<rect y="1590" width="1080" height="340" fill="#5cbf4a"/>`+E(540,1600,900,80,'#5cbf4a')+[[90,1760,'#ff6b9a'],[230,1860,'#fff'],[970,1770,'#ffb02e'],[850,1870,'#ff6b9a']].map(f=>flower(...f,t)).join('')}
const tray=(n,pop)=>`<rect x="215" y="196" width="650" height="112" rx="56" fill="#2b1d5a" opacity=".5"/>`+C.map((c,i)=>{const x=300+i*120;return E(x,252,38,38,'#fff','opacity=".3"')+(i<n?G(`translate(${x} 252) scale(${i==n-1?pop:1})`,E(0,0,42,42,c[1],'stroke="#fff" stroke-width="7"')):'')}).join('');
round=function(k,u,t){const c=C[k],r=u-AT,on=r>=0;let s=land(c[5],t,'r'+k);if(on)s+=G('translate(0 -230)',rays(t,.45*cl(r*4)));
 const by=1000+(1-ease(u/.7))*1100+sin(t*2.2)*22,bx=540+sin(t*1.6)*26,sw=1+[2.3,2.7,3.1].reduce((a,q)=>a+(u>q?.1*back((u-q)/.25):0),0),sh=u>3.1?sin(t*55)*6:0;
 const hop=on?-abs(sin(r*6.5))*70*cl(2.4-r):0;
 if(!on)s+=S(`M${bx+sh} ${by+250*sw} Q${330+sin(t*3)*25} 1400 398 1628`,'#fff',7);
 s+=E(540,1750,170,26,'#000','opacity=".15"')+G(`translate(540 ${1750+hop}) scale(.92)`,cat(t,on?1:.0,sin(t*2)*.4));
 if(!on)s+=G(`translate(${bx+sh} ${by}) scale(${sw}) rotate(${sin(t*2)*4})`,ball(c[1],c[2],t));
 else{for(let i=0;i<16;i++){const a=i*PI/8,q=ease(r/.6);s+=G(`translate(${540+cos(a)*(150+430*q)} ${1000+sin(a)*(150+430*q)+r*r*260}) rotate(${i*50+r*300})`,P('M-26 -16 Q0 -34 26 -14 Q14 14 -20 20 Z',i%2?c[1]:c[2]),`opacity="${cl(1.2-r)}"`)}
  s+=E(540,1000,200+500*ease(r/.4),undefined,'none',`stroke="#fff" stroke-width="${40*cl(1-r/.4)}"`);
  s+=G(`translate(540 ${960+sin(t*3)*14}) scale(${1.08*back(r/.5)}) rotate(${sin(t*4)*4})`,c[3](t));
  s+=G(`translate(540 545) scale(${back(r/.4)}) rotate(${sin(t*5)*2})`,TX(c[0]+'!',0,0,k==4?195:245,c[1],'#fff',40));
  if(r>.9)s+=G(`translate(540 1420) scale(${back((r-.9)/.4)})`,'');
  s+=confetti(r,50)}
 if(!on)s+=G(`translate(540 ${430-(1-back(u/.5))*500})`,`<rect x="-440" y="-70" width="880" height="170" rx="70" fill="#fff"/><rect x="-440" y="-70" width="880" height="170" rx="70" fill="none" stroke="#7b3ff2" stroke-width="12"/>`+TX('Bu qanday rang?',0,46,104,'#4a1f9e'));
 return s+tray(k+(on?1:0),on?back((r-.2)/.4):1)};
intro=function(t){let s=land(['#4cc3ff','#d6f6ff'],t,'ri');
 C.forEach((c,i)=>{const x=150+i*195,y=1090+(i%2)*170+(1-ease((t+.25-i*.12)/.8))*1200+sin(t*2+i)*24;s+=S(`M${x} ${y+140} Q${x+sin(t*2+i)*30} ${y+260} ${x+(540-x)*.25} ${y+350}`,'#fff',6)+G(`translate(${x} ${y}) scale(.56) rotate(${sin(t*2+i)*6})`,ball(c[1],c[2],t))});
 s+=E(540,1760,170,26,'#000','opacity=".15"')+G(`translate(540 ${1760-abs(sin(t*4))*40}) scale(.86)`,cat(t,1,sin(t*3)));
 return s+G(`translate(540 470) scale(${back((t+.35)/.5)*(1+sin(t*5)*.015)}) rotate(${sin(t*3)*1.6})`,TX('SEHRLI',0,0,190,'#fff','#4a1f9e',34))+G(`translate(540 645) scale(${back((t+.2)/.5)}) rotate(${sin(t*3+2)*1.6})`,TX('SHARLAR',0,0,185,'#ffd91f','#4a1f9e',34))};
outro=function(t){const u=t-OUT;let s=land(['#4cc3ff','#d6f6ff'],t,'ro')+rays(t,.35);
 [[250,900],[830,900],[190,1290],[835,1290],[540,1010]].forEach(([x,y],i)=>{const j=max(0,back((u-.1-i*.12)/.5));s+=G(`translate(${x} ${y-abs(sin(t*5+i))*30}) scale(${.55*j}) rotate(${sin(t*5+i)*6})`,C[i][3](t+i*.4))});
 s+=E(540,1770,170,26,'#000','opacity=".15"')+G(`translate(540 ${1770-abs(sin(t*6))*50}) scale(.95)`,cat(t,1));
 s+=confetti(u)+confetti(u-2)+G(`translate(540 480) scale(${back(u/.5)}) rotate(${sin(t*4)*2})`,TX('BARAKALLA!',0,0,172,'#ffd91f','#4a1f9e',38))+(u>2.6?G(`translate(540 620) scale(${back((u-2.6)/.4)})`,TX('Yana o‘ynaymizmi?',0,0,96,'#fff','#4a1f9e',26)):'');
 return s+tray(5,1)};
frame=function(t){let s;if(t<T0)s=intro(t);else if(t<OUT){const k=min(4,floor((t-T0)/RD+1e-9));s=round(k,t-T0-k*RD,t)}else s=outro(t);
 [0,1,2,3,4,5].forEach(i=>{const d=t-T0-i*RD;if(abs(d)<.22)s+=E(540,960,1150*(1-abs(d)/.22),undefined,C[i%5][1])});
 return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" font-family="Baloo" font-weight="800">${s}</svg>`};
