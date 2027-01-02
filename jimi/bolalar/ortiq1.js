// «Qaysi biri ortiqcha?» – 4 ta kartochkadan bittasi boshqa guruhdan; boshlovchi – robotcha
T0=4.6;RD=6;OUT=34.6;const AT=3.5;
const mir=f=>f+G('scale(-1 1)',f),J=(c,w=14)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round"`;
const RC=(x,y,w,h,r,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`;
const yz=(y,t,w=38,r=24)=>eye(-w,y,r,t)+eye(w,y,r,t)+smile(0,y+30,18)+G(`translate(0 ${y+24}) scale(.5)`,cheeks((w+36)*2,0));
const gl=(x,y,r)=>E(x,y,r,r,'#33304a')+E(x,y,r*.5,r*.5,'#e9e6f5');
const I={
 olma:t=>P('M0 -80 C-60 -126 -150 -80 -142 20 C-136 100 -70 150 0 122 C70 150 136 100 142 20 C150 -80 60 -126 0 -80 Z','#f5334b')+S('M0 -84 Q4 -130 26 -146','#8a5426',14)+P('M22 -116 Q70 -170 116 -132 Q76 -86 22 -116 Z','#57c153')+E(-84,-20,18,34,'#ff8a94','transform="rotate(20 -84 -20)"')+yz(10,t),
 banan:t=>P('M-134 -96 C-120 60 0 130 138 84 C150 78 152 62 140 54 C40 40 -50 -10 -84 -116 C-94 -136 -132 -126 -134 -96 Z','#ffd91f',J('#ffd91f'))+E(-110,-120,20,16,'#8a5426')+E(144,68,14,16,'#8a5426')+S('M-112 -60 C-90 40 0 92 100 82','#f0b400',9)+G('translate(-22 24) rotate(28)',yz(-8,t,30,20)),
 uzum:t=>S('M0 -110 V-154','#8a5426',14)+P('M6 -126 Q60 -176 112 -132 Q70 -84 6 -126 Z','#57c153')+[[-90,-66],[0,-76],[90,-66],[-48,4],[48,4],[0,-10],[-4,76],[0,118]].map(([x,y],i)=>E(x,y,i==7?36:54,undefined,i%2?'#a04bea':'#8a35d6')+E(x-16,y-18,10,13,'#c995ff')).join('')+yz(-12,t,34,23),
 koptok:t=>E(0,0,138,138,'#fff')+`<g>`+P('M0 0 L-60 -124 A138 138 0 0 1 60 -124 Z','#f5334b')+P('M0 0 L137 -10 A138 138 0 0 1 84 110 Z','#2b8df0')+P('M0 0 L-84 110 A138 138 0 0 1 -137 -10 Z','#ffd91f')+`</g>`+E(0,0,138,138,'none','stroke="#33304a" stroke-width="8"')+E(0,8,84,76,'#fff')+yz(-4,t),
 mashina:t=>P('M-84 -20 L-56 -96 H56 L96 -20 Z','#ff6b7c',J('#ff6b7c',20))+RC(-58,-88,52,62,12,'#d6f6ff')+RC(6,-88,54,62,12,'#d6f6ff')+RC(-150,-30,300,112,38,'#f5334b')+E(136,14,16,20,'#ffd91f')+gl(-82,88,40)+gl(82,88,40)+yz(12,t,32,20),
 avtobus:t=>RC(-152,-112,304,196,34,'#ffb02e')+[-130,-62,6,74].map(x=>RC(x,-90,56,58,12,'#d6f6ff')).join('')+RC(-152,62,304,18,6,'#e8870a')+gl(-88,90,38)+gl(88,90,38)+yz(10,t,34,21),
 yuk:t=>RC(-152,-96,196,166,20,'#2b8df0')+P('M56 -50 H110 L146 10 V70 H56 Z','#57d163',J('#57d163'))+P('M72 -34 H104 L124 6 H72 Z','#d6f6ff',J('#d6f6ff',6))+RC(-152,62,304,20,8,'#33304a')+gl(-96,90,38)+gl(92,90,38)+G('translate(-54 0)',yz(-20,t,36,22)),
 mushuk:t=>mir(P('M44 -84 L116 -142 L126 -36 Z','#ff9d3a',J('#ff9d3a'))+P('M70 -84 L106 -112 L110 -56 Z','#ffc2d4'))+E(0,8,140,122,'#ff9d3a')+S('M0 -108 V-66 M-32 -102 L-26 -70 M32 -102 L26 -70','#d9701a',12)+E(0,58,62,42,'#fff0dc')+eye(-54,-4,32,t)+eye(54,-4,32,t)+E(0,38,13,10,'#ff6b8d')+smile(0,50,18)+mir(S('M84 44 H150 M84 62 L144 76','#a8581a',6)),
 koylak:t=>P('M-60 -120 L-146 -66 L-112 -2 L-82 -20 V124 H82 V-20 L112 -2 L146 -66 L60 -120 Q0 -70 -60 -120 Z','#38b6ff',J('#38b6ff',16))+S('M-58 -118 Q0 -68 58 -118','#fff',14)+RC(-88,88,176,18,4,'#fff')+yz(6,t,32,22),
 paypoq:t=>G('translate(-10 0)',P('M-56 -130 H50 V20 C60 50 130 40 138 84 C140 124 90 130 30 124 C-40 120 -62 80 -56 20 Z','#57d163',J('#57d163',16))+RC(-66,-140,126,42,18,'#fff')+RC(-56,-70,108,20,0,'#ffd91f')+E(104,92,40,36,'#ffd91f')+G('translate(-2 20)',yz(-8,t,24,18))),
 shapka:t=>E(0,-126,38,38,'#fff')+P('M-126 50 C-126 -150 126 -150 126 50 Z','#f5334b',J('#f5334b',10))+S('M-58 -66 V30 M58 -66 V30','#ff8a94',12)+RC(-148,38,296,76,36,'#fff')+yz(-22,t,36,23),
 qoshiq:t=>RC(-19,0,38,150,19,'#aeb4cc')+E(0,-58,88,104,'#c9cfe4')+E(0,-54,66,80,'#e9ecf8')+yz(-66,t,30,20),
 sabzi:t=>mir(P('M0 -84 Q30 -160 76 -144 Q64 -96 0 -76 Z','#57c153'))+P('M0 -70 Q-18 -130 0 -162 Q18 -130 0 -70 Z','#7bd95f')+P('M-84 -56 C-60 -100 60 -100 84 -56 C88 20 30 110 0 146 C-30 110 -88 20 -84 -56 Z','#ff8b2e',J('#ff8b2e',10))+S('M-70 20 h34 M66 48 h-30 M-36 84 h26','#e06a10',8)+yz(-34,t,32,22),
 pomidor:t=>E(0,18,146,122,'#f5402b')+E(-88,-20,18,30,'#ff8f7c','transform="rotate(28 -88 -20)"')+[-60,-30,0,30,60].map(a=>`<ellipse cx="0" cy="-122" rx="15" ry="40" fill="#3fa34f" transform="rotate(${a*1.5} 0 -92)"/>`).join('')+yz(16,t),
 baqlajon:t=>P('M-50 -70 C-130 10 -120 140 0 142 C120 140 130 10 50 -70 Z','#6b35b8',J('#6b35b8',10))+mir(P('M0 -116 Q60 -106 82 -42 Q40 -60 0 -40 Z','#3fa34f'))+S('M0 -110 Q0 -146 20 -156','#3fa34f',18)+E(-66,30,13,34,'#a87be8')+yz(40,t),
 muz:t=>P('M-74 10 L0 152 L74 10 Z','#e8a552',J('#e8a552',12))+S('M-44 40 L22 108 M44 40 L-22 108 M-10 22 L44 74 M10 22 L-44 74','#c47f2e',7)+E(0,-30,106,92,'#ff9dc4')+[-76,-26,26,76].map((x,i)=>E(x,24,30,22+i%2*8,'#ff9dc4')).join('')+E(0,-124,24,24,'#f5334b')+[[-60,-70],[52,-84],[74,-30],[-84,-20]].map(([x,y],i)=>RC(x,y,20,9,4,['#ffd91f','#2b8df0','#57d163','#fff'][i])).join('')+yz(-36,t),
 baliq:t=>P('M84 0 L152 -74 Q134 0 152 74 Z','#ff7a1f',J('#ff7a1f'))+P('M-20 -84 Q30 -140 70 -62 Z','#ff7a1f',J('#ff7a1f'))+E(-16,4,132,94,'#ffa63a')+P('M34 -76 Q66 4 34 84 L62 74 Q92 4 62 -66 Z','#fff')+G('translate(-46 0)',yz(-8,t,34,23)),
 sakkiz:t=>[-108,-66,-24,24,66,108].map((x,i)=>S(`M${x*.6} 40 Q${x} 90 ${x+sin(t*4+i)*10} 128`,i%2?'#e0559b':'#c93f85',34)).join('')+E(0,-26,122,114,'#f06bb0')+E(-58,-94,26,16,'#ffb0d8','transform="rotate(-28 -58 -94)"')+yz(-20,t),
 kit:t=>S('M-30 -92 V-128 M-30 -128 Q-56 -158 -76 -132 M-30 -128 Q-4 -158 16 -132','#4cc3ff',13)+P('M96 20 Q140 -10 126 -72 Q150 -60 158 -84 Q172 -20 120 62 Z','#2b78d0',J('#2b78d0',12))+P('M-150 20 C-150 -110 60 -120 100 0 C112 30 130 40 128 56 C90 130 -150 140 -150 20 Z','#3a8fe8')+P('M-146 44 C-60 74 40 80 112 66 C60 124 -130 126 -146 44 Z','#e6f5ff')+G('translate(-40 0)',yz(-10,t,40,23)),
 joja:t=>mir(S('M34 112 V142 M34 142 L14 152 M34 142 L56 152','#ff8b2e',10))+E(0,10,128,118,'#ffdc3a')+P('M-22 -98 Q-30 -146 -4 -140 Q4 -162 20 -136 Q40 -140 26 -98 Z','#ffc400')+mir(E(122,30,28,48,'#ffc400',`transform="rotate(${-24+sin(t*9)*12} 122 0)"`))+eye(-44,-14,28,t)+eye(44,-14,28,t)+P('M-22 18 L22 18 L0 46 Z','#ff8b2e',J('#ff8b2e',10))+cheeks(84,30)};
const C=[['KOPTOK','meva emas',['olma','koptok','banan','uzum'],1,230,['#ff9ec4','#fff0d8'],'#f5334b'],['MUSHUK','mashina emas',['mashina','avtobus','yuk','mushuk'],3,225,['#5cc8ff','#e2faff'],'#ff8b1f'],['QOSHIQ','kiyim emas',['qoshiq','koylak','shapka','paypoq'],0,225,['#a58bff','#f0eaff'],'#2b8df0'],['MUZQAYMOQ','bu – shirinlik',['sabzi','pomidor','muz','baqlajon'],2,156,['#6fd68a','#f3ffd9'],'#e83e8c'],['JO‘JA','bu – qushcha',['baliq','joja','sakkiz','kit'],1,250,['#2f9be8','#c9f2ff'],'#f09a00']];
const PX=[[285,800],[795,800],[285,1235],[795,1235]];
const robot=(t,ish)=>S('M0 -250 V-292','#8a93b8',12)+E(0,-304,20,20,sin(t*6)>0?'#ffd91f':'#ff8b1f')+G(R(sin(t*7)*14-(ish?40:0),-96,-90),S('M-96 -90 Q-150 -70 -162 -20','#8a93b8',24)+E(-164,-12,24,24,'#ffb02e'))+G(R(-sin(t*7)*14+(ish?40:0),96,-90),S('M96 -90 Q150 -70 162 -20','#8a93b8',24)+E(164,-12,24,24,'#ffb02e'))+RC(-98,-122,196,140,44,'#38c9b0')+E(0,-52,34,34,'#fff')+star(0,-52,22,'#ffd91f')+RC(-124,-252,248,146,56,'#4fe0c6')+RC(-100,-234,200,110,42,'#12343f')+eye(-44,-184,25,t)+eye(44,-184,25,t)+S(ish?'M-22 -150 Q0 -128 22 -150':'M-16 -146 H16','#4fe0c6',9);
const fon=(g,t,id)=>sky(id,...g)+Array.from({length:12},(_,i)=>E((i*97+40)%1080,(i*331+t*-26*(1+i%3)+4000)%2000-40,14+i%4*9,undefined,'#fff','opacity=".28"')).join('')+E(540,1960,900,320,'#fff','opacity=".35"');
const tray=(n,pop)=>RC(290,196,500,104,52,'#2b1d5a').replace('/>',' opacity=".5"/>')+[0,1,2,3,4].map(i=>star(350+i*95,248,i<n?34*(i==n-1?pop:1):30,i<n?'#ffd91f':'#fff',i<n?'':'opacity=".35"')).join('');
round=function(k,u,t){const c=C[k],r=u-AT,on=r>=0;let s=fon(c[5],t,'o'+k);if(on)s+=rays(t,.4*cl(r*4));
 s+=G(`translate(540 ${1800+(on?-abs(sin(r*7))*26:0)}) scale(.95)`,robot(t,on));
 const card=i=>{const b=back((u-.15-i*.14)/.45),o=i==c[3],e=on?ease(cl(r/.45)):0;let [x,y]=PX[i],z=b,q='',a=sin(t*2+i*1.7)*2;
  if(!on&&u>3.1)a+=sin(t*50+i)*2.2;
  if(o){x+=(540-x)*e;y+=(1020-y)*e;z*=1+.62*e+(on?sin(r*7)*.02:0)}else if(on){z*=1-.3*e;x+=(x<540?-60:60)*e;y+=(y<1000?-50:60)*e;q=` opacity="${1-.35*e}"`}
  const nz=!on&&u>1.1&&u<3.1&&floor((u-1.1)/.5)==i?1.07:1;
  return G(`translate(${x} ${y}) rotate(${a}) scale(${z*nz})`,RC(-208,-190,416,380,62,o&&on?c[6]:'#fff')+RC(-194,-176,388,352,50,o&&on?'#fff6d8':'#f4f1ff')+G('scale(1.05)',I[c[2][i]](t)),q)};
 s+=[0,1,2,3].filter(i=>i!=c[3]).map(card).join('')+card(c[3]);
 if(!on)s+=G(`translate(540 ${430-(1-back(u/.5))*500})`,RC(-500,-90,1000,180,72,'#7b3ff2')+RC(-488,-78,976,156,62,'#fff')+TX('Qaysi biri ortiqcha?',0,34,100,'#4a1f9e'));
 else s+=G(`translate(540 470) scale(${back(r/.4)}) rotate(${sin(t*5)*2})`,TX(c[0]+'!',0,0,c[4],c[6],'#fff',40))+G(`translate(540 600) scale(${back((r-.6)/.4)})`,TX(c[1],0,0,92,'#fff','#4a1f9e',26))+confetti(r,50);
 return s+tray(k+(on?1:0),on?back((r-.2)/.4):1)};
intro=function(t){let s=fon(['#8a7bff','#ffe3f4'],t,'oi')+rays(t,.25);['olma','mushuk','kit','shapka','sabzi','joja'].forEach((n,i)=>{const a=i*PI/3+t*.5;s+=G(`translate(${540+cos(a)*370} ${1150+sin(a)*370-abs(sin(t*5+i))*16}) scale(${.82*max(0,back((t+.3-i*.06)/.5))})`,I[n](t))});
 s+=G(`translate(540 1290) scale(1.45)`,robot(t,1));
 return s+G(`translate(540 430) scale(${back((t+.35)/.5)*(1+sin(t*5)*.015)}) rotate(${sin(t*3)*1.6})`,TX('QAYSI BIRI',0,0,178,'#fff','#4a1f9e',34))+G(`translate(540 610) scale(${back((t+.2)/.5)}) rotate(${sin(t*3+2)*1.6})`,TX('ORTIQCHA?',0,0,178,'#ffd91f','#4a1f9e',34))};
outro=function(t){const u=t-OUT;let s=fon(['#4cc3ff','#fff0d8'],t,'oo')+rays(t,.35);
 [[215,900],[865,900],[190,1330],[890,1330]].forEach(([x,y],j)=>{const n=['koptok','mushuk','muz','joja'][j];s+=G(`translate(${x} ${y-abs(sin(t*5+j))*34}) scale(${max(0,back((u-.1-j*.12)/.5))}) rotate(${sin(t*5+j)*7})`,I[n](t))});
 s+=G(`translate(540 ${1560-abs(sin(t*6))*40}) scale(1.5)`,robot(t,1));
 return s+confetti(u)+confetti(u-2)+G(`translate(540 480) scale(${back(u/.5)}) rotate(${sin(t*4)*2})`,TX('BARAKALLA!',0,0,172,'#ffd91f','#4a1f9e',38))+(u>2.6?G(`translate(540 620) scale(${back((u-2.6)/.4)})`,TX('Yana o‘ynaymizmi?',0,0,96,'#fff','#4a1f9e',26)):'')+tray(5,1)};
frame=function(t){let s;if(t<T0)s=intro(t);else if(t<OUT){const k=min(4,floor((t-T0)/RD+1e-9));s=round(k,t-T0-k*RD,t)}else s=outro(t);
 [0,1,2,3,4,5].forEach(i=>{const d=t-T0-i*RD;if(abs(d)<.22)s+=E(540,960,1150*(1-abs(d)/.22),undefined,C[i%5][6])});
 return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" font-family="Baloo" font-weight="800">${s}</svg>`};
