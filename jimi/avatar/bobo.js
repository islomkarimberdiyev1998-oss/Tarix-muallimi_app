// «Ertakchi bobo» avatari – to'liq SVG (kreditsiz). frame(t,m): m={o:lab ochilishi 0–1, w:lab kengligi 0–1, s:gapirish faolligi 0–1}
const {sin,cos,PI,min,max,floor,pow,exp}=Math,cl=(x,a=0,b=1)=>min(b,max(a,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)};
const rnd=i=>{const s=sin(i*127.1+31.7)*43758.5453;return s-floor(s)};
const L='#4a2a1c',W=5;
const E=(x,y,rx,ry,f,a='')=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" ${a}/>`;
const P=(d,f,a='')=>`<path d="${d}" fill="${f}" ${a}/>`;
const O=(d,f,w=W,a='')=>P(d,f,`stroke="${L}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${a}`);
const S=(d,c,w,a='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
const G=(tr,s,a='')=>`<g transform="${tr}" ${a}>${s}</g>`,R=(d,x=0,y=0)=>`rotate(${d} ${x} ${y})`;
const gr=(id,s,v='x1="0" y1="0" x2="0" y2="1"',k='linear')=>`<${k}Gradient id="${id}" ${v}>${s.map(([o,c,a=1])=>`<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</${k}Gradient>`;
const DEF='<defs>'+gr('wall',[[0,'#b06a40'],[1,'#dc9a5c']])+gr('sky',[[0,'#141d4d'],[1,'#4a58a8']])+gr('skin',[[0,'#f6c79a'],[1,'#e9a672']])+gr('robe',[[0,'#2f8a63'],[1,'#1a5a46']])+gr('sleeve',[[0,'#37996d'],[1,'#1f6a50']])+gr('beard',[[0,'#ffffff'],[1,'#d9e2ee']])+gr('table',[[0,'#a8602f'],[1,'#6d3819']])
 +gr('glow',[[0,'#ffd98a',.75],[.5,'#ffb64d',.22],[1,'#ffb64d',0]],'','radial')+gr('vig',[[.62,'#3a1408',0],[1,'#2a0e08',.42]],'cx=".5" cy=".5" r=".72"','radial')+gr('ch',[[0,'#f0766a',.6],[1,'#f0766a',0]],'','radial')
 +'<clipPath id="win"><path d="M130 640V300Q130 130 300 130T470 300V640Z"/></clipPath></defs>';
function gul(x,y,r,a=0){let s='';for(let i=0;i<8;i++)s+=G(R(i*45),P(`M0 ${-r*.45}Q${r*.32} ${-r*.8} 0 ${-r}Q${-r*.32} ${-r*.8} 0 ${-r*.45}`,i%2?'#f2c14e':'#f4e3c1'));
 return G(`translate(${x} ${y}) ${R(a)}`,E(0,0,r*1.12,r*1.12,'#8f1f2b')+E(0,0,r,r,'#c2303a')+s+E(0,0,r*.4,r*.4,'#1f6b63')+E(0,0,r*.18,r*.18,'#f2c14e'))}
function fon(t){let s=P('M0 0H1920V1080H0Z','url(#wall)');
 for(let i=0;i<26;i++)s+=S(`M${rnd(i)*1900} ${rnd(i+50)*760}q20 ${6-12*rnd(i+9)} ${40+50*rnd(i+3)} 0`,'#7a4329',4,'opacity=".25"');
 // deraza
 let w=P('M130 130H470V640H130Z','url(#sky)');for(let i=0;i<30;i++)w+=E(135+rnd(i+7)*330,135+rnd(i+77)*400,2+2.5*rnd(i),2+2.5*rnd(i),'#fff6d0',`opacity="${.35+.6*pow(sin(t*(1+rnd(i))+i*2),2)}"`);
 w+=P('M372 200A48 48 0 1 0 418 268A42 42 0 1 1 372 200Z','#ffeeb0')+P('M130 560Q220 500 300 545T470 520V640H130Z','#1b2658')+P('M210 560V480Q250 420 290 480V560Z','#141c45')+E(250,436,5,12,'#141c45');
 s+=O('M106 664V300Q106 106 300 106T494 300V664Z','#6d3819',7)+`<g clip-path="url(#win)">${w}</g>`+S('M300 130V640M130 380H470','#6d3819',14)+O('M88 640H512V678H88Z','#8c4c25',6);
 // so'zana
 s+=O('M1420 90H1840V560H1420Z','#f4e3c1',6)+S('M1442 112H1818V538H1442Z','#c2303a',12);
 for(const[x,y,r]of[[1630,325,92],[1510,190,44],[1750,190,44],[1510,460,44],[1750,460,44]])s+=gul(x,y,r,t*0);
 for(const[x,y,q]of[[1630,190,0],[1630,460,180],[1500,325,-90],[1760,325,90]])s+=G(`translate(${x} ${y}) ${R(q)}`,S('M0 26Q-6 0 0 -24','#1f6b63',6)+P('M0 0Q26 -6 28 -26Q4 -26 0 0M0 4Q-26 -2 -28 -22Q-4 -22 0 4','#2f8a63'));
 // chiroq
 const f=1+.05*sin(t*7)+.04*sin(t*11.3);s+=S('M640 0V120','#4a2a1c',6)+G(R(1.4*sin(t*.9),640,0),S('M640 0V126','#4a2a1c',6)+E(640,215,300*f,300*f,'url(#glow)')+O('M600 140H680L700 250Q640 285 580 250Z','#f7c65b')+S('M625 142L616 262M655 142L664 262','#b2702a',5)+O('M592 124H688V146H592Z','#b2702a')+P(`M640 ${238}q-20 -26 0 ${-58*f}q20 ${58*f-26} 0 ${58*f}`,'#fff4c4'));
 // tokcha
 s+=O('M1110 250H1370V272H1110Z','#7a4020');let x=1126;for(const[c,h,b]of[['#b5352f',92,30],['#2b6aa0',108,26],['#e0a530',84,34],['#2f8a63',100,28]]){s+=O(`M${x} ${250-h}h${b}v${h}h${-b}Z`,c,4)+S(`M${x+6} ${266-h}h${b-12}`,'#ffe7a8',4);x+=b+3}
 s+=O('M1282 250Q1262 196 1310 190Q1358 196 1338 250Z','#f3f6fb',4)+S('M1338 206Q1368 204 1352 238','#f3f6fb',9)+O('M1296 190H1324L1310 172Z','#2b5fa8',4)+S('M1282 222Q1310 234 1338 222','#2b5fa8',7);
 return s}
const chop=(d,i)=>S(d,i%2?'#f0b93f':'#c33b3b',i%2?6:12,'opacity=".85"');
function bosh(t,m){
 const T=t%19,b=[1.4,4.3,4.62,7.9,11.2,13.6,16.4].some(q=>T>=q&&T<q+.15),kul=.35+.4*(1-m.s);let s='';
 // quloqlar
 for(const k of[-1,1])s+=G(`translate(${k*158} 6) scale(${k} 1)`,O('M-8 -40Q36 -56 34 -6Q28 44 -8 40Z','url(#skin)')+S('M6 -18Q22 -20 18 6','#c9825a',4));
 s+=O('M-156 -90Q-166 120 -60 176Q0 200 60 176Q166 120 156 -90Q150 -180 0 -184Q-150 -180 -156 -90Z','url(#skin)');
 s+=E(-94,58,52,40,'url(#ch)')+E(94,58,52,40,'url(#ch)');
 s+=S('M-60 -98Q0 -112 60 -98M-44 -76Q0 -88 44 -76','#cf8f62',4,'opacity=".8"');
 // ko'zlar
 const gx=5*sin(t*.55)+3*sin(t*1.3),gy=2*sin(t*.8);
 for(const k of[-1,1]){const x=k*62;
  s+=b?S(`M${x-26} -6Q${x} 14 ${x+26} -6`,L,7):E(x,-12,33,36,'#fff',`stroke="${L}" stroke-width="4"`)+E(x+gx,-9+gy,21,24,'#5a3520')+E(x+gx,-9+gy,12,14,'#1c0f0a')+E(x+gx-7,-15+gy,6.5,7.5,'#fff')+E(x+gx+6,3+gy,3,3,'#fff')+P(`M${x-35} -12Q${x} ${-72+8*kul} ${x+35} -12L${x+38} -54H${x-38}Z`,'#f1b98b')+S(`M${x-34} -14Q${x} ${-72+8*kul} ${x+34} -14`,L,6)+P(`M${x-34} 28Q${x} ${2-6*kul} ${x+34} 28V34H${x-34}Z`,'#efb386')+S(`M${x-30} 23Q${x} ${5-6*kul} ${x+30} 23`,L,4);
  s+=S(`M${x-24} 24Q${x} ${32-6*kul} ${x+24} 24`,'#cf8f62',4)+S(`M${k*98} -8l${k*20} -8M${k*98} 4l${k*20} 4`,'#cf8f62',4);
  const q=-10*m.s*pow(max(0,sin(t*1.7+k*.25)),3);s+=G(`translate(${k*64} ${-74+q}) scale(${k} 1) ${R(9+q*.4)}`,O('M-42 8Q-30 -20 4 -22Q36 -22 52 6Q40 0 34 8Q24 0 18 9Q6 2 -2 10Q-14 4 -20 12Q-32 6 -42 8Z','#fbfdff',4))}
 // soqol
 const sw=4*sin(t*1.1),j=16*m.o;
 s+=O(`M-160 -30Q-182 90 -150 190Q-120 ${290+j} -60 ${330+j}Q${-20+sw} ${372+j} ${sw} ${392+j}Q${24+sw} ${370+j} 62 ${330+j}Q120 ${290+j} 150 190Q182 90 160 -30Q146 60 104 84Q50 66 0 72Q-50 66 -104 84Q-146 60 -160 -30Z`,'url(#beard)');
 for(const[x,y,q,h]of[[-128,120,10,110],[-92,180,8,120],[-46,220,6,120],[0,230,2,130],[46,220,-6,120],[92,180,-8,120],[128,120,-10,110]])s+=S(`M${x} ${y+j*.6}q${q+sw*.5} ${h*.5} ${q*2.4+sw} ${h}`,'#b9c7d8',5,'opacity=".8"');
 // og'iz
 const ow=44+14*m.w,oh=9+46*m.o,my=110;
 s+=O(`M${-ow} ${my-6}Q0 ${my+4} ${ow} ${my-6}Q${ow*.8} ${my+oh*1.25} 0 ${my+oh*1.3}Q${-ow*.8} ${my+oh*1.25} ${-ow} ${my-6}Z`,'#7a2323',4);
 if(m.o>.2)s+=E(0,my+oh*.95,ow*.55,oh*.28,'#e8736b')+P(`M${-ow*.7} ${my-1}Q0 ${my+7} ${ow*.7} ${my-1}L${ow*.6} ${my+6}Q0 ${my+13} ${-ow*.6} ${my+6}Z`,'#fff');
 // mo'ylov
 const u=-3*kul-5*m.o;for(const k of[-1,1])s+=G(`translate(0 ${u}) scale(${k} 1)`,O('M0 74Q36 58 74 76Q112 92 146 60Q138 118 82 116Q32 114 0 98Z','#fff',4)+S('M24 86Q64 88 96 98M30 97Q60 102 80 106','#c3cfde',4));
 s+=O('M-20 0Q-38 44 -44 58Q-42 86 -18 82Q0 96 18 82Q42 86 44 58Q38 44 20 0','url(#skin)',4)+P('M-19 -6Q0 -14 19 -6L22 6H-22Z','#f0b685')+E(-10,48,9,13,'#ffe0bf','opacity=".8"');
 // do'ppi
 s+=O('M-158 -92Q-166 -150 -128 -206Q0 -262 128 -206Q166 -150 158 -92Q0 -148 -158 -92Z','#20242f')+S('M-154 -104Q0 -158 154 -104','#fff',5)+S('M-128 -204Q0 -164 128 -204','#3d4457',5);
 for(const[x,y,a]of[[-104,-152,-14],[-36,-172,-5],[36,-172,5],[104,-152,14]])s+=G(`translate(${x} ${y}) ${R(a)} scale(.95)`,P('M0 24Q-26 16 -20 -8Q-14 -28 8 -24Q-4 -18 2 -8Q22 -6 18 10Q12 24 0 24Z','#fff')+E(-3,6,6,8,'#20242f'));
 return s}
function qol(t,m){ // o'ng qo'l – imo-ishora
 const k=sm(m.g??m.s),e=k*(8*sin(t*2.1)+5*sin(t*3.3)),ex=1330,ey=842,a=(-62*k+e)*PI/180,x=ex-40*(1-k)+cos(a)*0-0,wx=ex+(-190)*(1-k)+(28+1.5*e)*k,wy=ey+70*(1-k)-190*k+e;
 const d=`M1070 645Q1290 690 ${ex} ${ey}Q${ex-30*(1-k)+10*k} ${ey+40*(1-k)-60*k} ${wx} ${wy}`;
 const h=`M-34 24Q-44 -8 -36 -34L-62 -58Q-72 -78 -52 -80Q-34 -72 -22 -54L-26 -112Q-20 -130 -6 -114L-2 -62L4 -122Q16 -138 24 -120L20 -60L32 -108Q46 -122 52 -104L40 -46L58 -78Q74 -86 74 -68Q58 -30 36 24Z`;
 return S(d,L,136)+S(d,'url(#sleeve)',126)+S(d,'#f0b93f',7,'stroke-dasharray="2 34" opacity=".9"')+G(`translate(${wx} ${wy}) ${R(-88*(1-k)+8+e*1.3*k)}`,O(h,'url(#skin)')+O('M-62 14Q0 -8 62 14L66 52Q0 30 -66 52Z','#c33b3b')+S('M-52 34Q0 12 52 34','#f0b93f',5))}
function frame(t,m){
 const n=1.6*sin(t*1.5),by=n,hx=5*sin(t*.7),hr=2.2*sin(t*.9)+1.6*m.s*sin(t*2.6),hy=n*1.6+4*m.s*sin(t*3.1);
 let s=fon(t);
 // ko'rpacha/yostiq
 s+=O('M420 620Q400 560 470 556H1450Q1520 560 1500 620V1000H420Z','#a62f3c',7);for(let i=0;i<8;i++)s+=gul(500+i*131,640+(i%2)*0,34);
 let g=O('M610 1080Q560 760 690 660Q800 590 960 590Q1120 590 1230 660Q1360 760 1310 1080Z','url(#robe)',6);
 ['M700 690Q640 850 660 1080','M752 650Q712 850 730 1080','M806 626Q786 850 800 1080','M1114 626Q1134 850 1120 1080','M1168 650Q1208 850 1190 1080','M1220 690Q1280 850 1260 1080'].forEach((d,i)=>g+=chop(d,i));
 g+=O('M870 600L960 1000L1050 600Z','#fbf3e2')+O('M850 596L940 1010H890L800 616Z','#c33b3b')+O('M1070 596L980 1010H1030L1120 616Z','#c33b3b')+S('M826 612L914 1004M1094 612L1006 1004','#f0b93f',6,'stroke-dasharray="4 20"');
 s+=G(`translate(0 ${by})`,g);
 // chap qo'l kitobda
 const d=`M850 ${650+by}Q610 700 600 850Q610 930 748 936`;
 s+=S(d,L,136)+S(d,'url(#sleeve)',126)+S(d,'#f0b93f',7,'stroke-dasharray="2 34" opacity=".9"');
 // stol, kitob, piyola
 s+=O('M200 968H1720L1790 1100H130Z','url(#table)',7)+S('M230 990H1690','#d18a4e',5,'opacity=".7"');
 s+=O('M690 1022L960 1046L1230 1022L1204 906Q1080 882 960 924Q840 882 716 906Z','#7b2130',6)+O('M712 1006L960 1030V930Q840 886 730 906Z','#fdf3da',4)+O('M1208 1006L960 1030V930Q1080 886 1190 906Z','#f8ebcb',4);
 for(let i=0;i<4;i++)s+=S(`M${752-i*3} ${930+i*19}Q850 ${918+i*20} 930 ${952+i*18}M${1168+i*3} ${930+i*19}Q1070 ${918+i*20} 990 ${952+i*18}`,'#b89a6c',4,'opacity=".75"');
 s+=G('translate(752 938) rotate(84) scale(.92)',O('M-34 24Q-44 -8 -36 -34L-58 -64Q-62 -84 -44 -80L-18 -58L-22 -96Q-14 -112 -2 -98L2 -62L10 -100Q22 -112 28 -96L24 -56L38 -86Q52 -94 54 -76Q50 -30 36 24Z','url(#skin)')+O('M-62 14Q0 -8 62 14L66 52Q0 30 -66 52Z','#c33b3b')+S('M-52 34Q0 12 52 34','#f0b93f',5));
 s+=qol(t,m);
 s+=G(`translate(${960+hx} ${392+hy}) ${R(hr,0,150)}`,bosh(t,m));
 for(let i=0;i<3;i++){const q=(t*.28+i/3)%1;s+=S(`M${1500+i*16-16} ${930-q*130}q${14*sin(t*2+i)} -22 0 -44`,'#fff',8,`opacity="${.38*sin(PI*q)}"`)}
 s+=E(1500,1022,88,14,'#4a2410','opacity=".4"')+O('M1424 942H1576Q1568 1014 1532 1022H1468Q1432 1014 1424 942Z','#f6f9ff')+E(1500,942,76,15,'#b5651d',`stroke="${L}" stroke-width="5"`)+S('M1434 968Q1500 992 1566 968','#2b5fa8',9)+[-36,0,36].map(x=>E(1500+x,996,7,9,'#2b5fa8')).join('');
 // nurli zarralar
 for(let i=0;i<22;i++){const q=(t*.05*(1+rnd(i))+rnd(i+20))%1,x=480+rnd(i+40)*960+30*sin(t*.6+i),y=960-q*820;s+=E(x,y,3+3*rnd(i+5),3+3*rnd(i+5),'#ffe59a',`opacity="${.7*sin(PI*q)*(.6+.4*sin(t*3+i))}"`)}
 return `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">${DEF}${s}<rect width="1920" height="1080" fill="url(#vig)"/></svg>`}
