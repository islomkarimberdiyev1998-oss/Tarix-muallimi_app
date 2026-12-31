// Yangi yil tabrigi: «Tarix muallimi» emblemasi + tabrik (1080×1350) → node jimi/tabrik/yangi_yil.js [YIL]
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const R=path.join(__dirname,'../..'),Y=process.argv[2]||'2027',O=path.join(R,'mita_out/tabrik');fs.mkdirSync(O,{recursive:true});
const f64=p=>fs.readFileSync(path.join(R,p)).toString('base64');
const rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const logo=fs.readFileSync(path.join(R,'img/logo.svg'),'utf8').replace(/^[\s\S]*?<\/defs>/,'').replace('</svg>','').replace(/<rect width="200"[^>]*>/,'');
const defs=fs.readFileSync(path.join(R,'img/logo.svg'),'utf8').match(/<defs>([\s\S]*?)<\/defs>/)[1];
const star8=(x,y,r,o=1,k=.38)=>{let d='';for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,q=i%2?r*k*.55:r;d+=(i?'L':'M')+(x+Math.cos(a)*q).toFixed(1)+' '+(y+Math.sin(a)*q).toFixed(1)}return `<path d="${d}Z" fill="#ffe9a8" opacity="${o}"/>`};
// archa shoxi: (0,0) dan o'ngga
function shox(x,y,a,L,s=1){let g=`<path d="M0 0 Q${L/2} ${L*.05} ${L} 0" stroke="#5b3a1e" stroke-width="7" fill="none"/>`;for(let i=0;i<L/5;i++){const u=i*5,w=(1-u/L*.62)*62;for(const d of[1,-1])g+=`<path d="M${u} ${L*.1*(u/L)*(1-u/L)} l${w*.62} ${d*w*(.75+rnd(i+d)*.3)}" stroke="${['#0f5a3a','#187a4c','#239a60','#35b574'][(i*3+(d>0?1:0))%4]}" stroke-width="4.6" stroke-linecap="round"/>`}
 return `<g transform="translate(${x} ${y}) rotate(${a}) scale(${s})">${g}</g>`}
const shar=(x,y,r,c,l)=>`<path d="M${x} ${y-r-l} V${y-r-10}" stroke="#ffd777" stroke-width="3"/><rect x="${x-r*.2}" y="${y-r-13}" width="${r*.4}" height="18" rx="4" fill="url(#goldG)"/><circle cx="${x}" cy="${y}" r="${r}" fill="url(#${c})"/><path d="M${x-r*.96} ${y-r*.2} Q${x} ${y+r*.2} ${x+r*.96} ${y-r*.2} M${x-r*.96} ${y+r*.25} Q${x} ${y+r*.65} ${x+r*.96} ${y+r*.25}" stroke="#ffe08a" stroke-width="3.5" fill="none"/>${star8(x,y+r*.24,r*.36)}<ellipse cx="${x-r*.38}" cy="${y-r*.45}" rx="${r*.15}" ry="${r*.26}" fill="#fff" opacity=".65" transform="rotate(35 ${x-r*.38} ${y-r*.45})"/>`;
// Registon siluetlari
const peshtoq=(x,b,w,h)=>{const L=x-w/2,q=w*.3;return `<rect x="${L}" y="${b-h}" width="${w}" height="${h}" fill="url(#bino)"/><rect x="${L+9}" y="${b-h+9}" width="${w-18}" height="${h}" fill="none" stroke="#5ef0d0" stroke-opacity=".5" stroke-width="4"/><path d="M${x-q} ${b} V${b-h*.48} Q${x-q} ${b-h*.72} ${x} ${b-h*.84} Q${x+q} ${b-h*.72} ${x+q} ${b-h*.48} V${b} Z" fill="url(#nur)" stroke="#ffc93c" stroke-width="4"/><path d="M${x-q*.42} ${b} V${b-h*.24} Q${x-q*.42} ${b-h*.38} ${x} ${b-h*.44} Q${x+q*.42} ${b-h*.38} ${x+q*.42} ${b-h*.24} V${b} Z" fill="#6b2f12" opacity=".75"/><path d="M${L-6} ${b-h} h${w+12} v-6 q-${w*.12} -12 -${w*.25} -6 q-${w*.12} -11 -${w*.27} -3 q-${w*.14} -11 -${w*.26} -1 q-${w*.12} -9 -${w*.22} 4 Z" fill="#f3f8ff"/>`};
const minor=(x,b,h,w=34)=>`<path d="M${x-w/2} ${b} L${x-w*.38} ${b-h} H${x+w*.38} L${x+w/2} ${b} Z" fill="url(#bino)"/>${[.25,.45,.65,.85].map(q=>`<path d="M${x-w*.42} ${b-h*q} h${w*.84}" stroke="#5ef0d0" stroke-opacity=".55" stroke-width="5"/>`).join('')}<rect x="${x-w*.58}" y="${b-h-16}" width="${w*1.16}" height="18" rx="3" fill="#2f5aa8"/><path d="M${x-w*.6} ${b-h-15} Q${x} ${b-h-38} ${x+w*.6} ${b-h-15} Z" fill="#f3f8ff"/>`;
const gumbaz=(x,b,r)=>`<rect x="${x-r*.8}" y="${b-r*.5}" width="${r*1.6}" height="${r*.6}" fill="#24498f"/><path d="M${x-r*.86} ${b-r*.5} C${x-r*1.2} ${b-r*1.25} ${x-r*.55} ${b-r*1.7} ${x} ${b-r*2} C${x+r*.55} ${b-r*1.7} ${x+r*1.2} ${b-r*1.25} ${x+r*.86} ${b-r*.5} Z" fill="url(#tealG)"/>${[-.5,-.17,.17,.5].map(k=>`<path d="M${x+k*r*1.5} ${b-r*.5} Q${x+k*r*1.9} ${b-r*1.3} ${x} ${b-r*1.98}" stroke="#0c6b62" stroke-width="3" fill="none" opacity=".6"/>`).join('')}<path d="M${x-r*.82} ${b-r*1.3} C${x-r*.6} ${b-r*1.65} ${x-r*.3} ${b-r*1.82} ${x} ${b-r*2.02} C${x+r*.3} ${b-r*1.82} ${x+r*.6} ${b-r*1.65} ${x+r*.82} ${b-r*1.3} q-${r*.16} ${r*.14} -${r*.3} -${r*.03} q-${r*.2} ${r*.2} -${r*.5} 0 q-${r*.26} ${r*.2} -${r*.5} ${r*.02} q-${r*.17} ${r*.13} -${r*.34} ${r*.01} Z" fill="#f3f8ff"/><path d="M${x} ${b-r*2} v-22" stroke="#ffc93c" stroke-width="5"/>`;
const G=1185;
const reg=gumbaz(338,G-120,48)+gumbaz(742,G-120,48)+minor(60,G,215)+minor(286,G,215)+minor(388,G,190,28)+minor(692,G,190,28)+minor(794,G,215)+minor(1020,G,215)+`<rect x="60" y="${G-105}" width="960" height="105" fill="url(#bino)"/>`+[322,358,722,758].map(x=>`<path d="M${x-11} ${G} v-50 q0 -18 11 -25 q11 7 11 25 v50 Z" fill="url(#nur)"/>`).join('')+peshtoq(173,G,176,205)+peshtoq(540,G,250,225)+peshtoq(907,G,176,205);
const qor=Array.from({length:170},(_,i)=>{const r=1.5+rnd(i+3)**3*7,x=rnd(i+40)*1080,y=rnd(i+200)*1180;if(y>575&&y<900&&x>120&&x<960)return '';return `<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" opacity="${.35+rnd(i+9)*.5}"/>`}).join('');
const CX=540,CY=330,RR=218;
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs>${defs}
<linearGradient id="osmon" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050d2b"/><stop offset=".55" stop-color="#14306e"/><stop offset="1" stop-color="#3566b8"/></linearGradient>
<radialGradient id="shula"><stop offset="0" stop-color="#6fb0ff" stop-opacity=".75"/><stop offset=".55" stop-color="#4f8cf0" stop-opacity=".35"/><stop offset="1" stop-color="#4f8cf0" stop-opacity="0"/></radialGradient>
<linearGradient id="bino" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f5aa8"/><stop offset="1" stop-color="#1a3773"/></linearGradient>
<linearGradient id="nur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a3d"/><stop offset="1" stop-color="#ffe08a"/></linearGradient>
<radialGradient id="qizil" cx=".35" cy=".3"><stop offset="0" stop-color="#ff7d7d"/><stop offset=".5" stop-color="#d9203a"/><stop offset="1" stop-color="#7d0a20"/></radialGradient>
<radialGradient id="firuza" cx=".35" cy=".3"><stop offset="0" stop-color="#a5fff0"/><stop offset=".5" stop-color="#14a58a"/><stop offset="1" stop-color="#07503f"/></radialGradient>
<radialGradient id="tilla" cx=".35" cy=".3"><stop offset="0" stop-color="#fff3c0"/><stop offset=".5" stop-color="#f5b41e"/><stop offset="1" stop-color="#9a5c05"/></radialGradient>
<filter id="soya" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="6" flood-color="#020818" flood-opacity=".75"/></filter>
<path id="yoyU" d="M${CX-RR+36} ${CY} A${RR-36} ${RR-36} 0 0 1 ${CX+RR-36} ${CY}"/><path id="yoyP" d="M${CX-RR+17} ${CY} A${RR-17} ${RR-17} 0 0 0 ${CX+RR-17} ${CY}"/></defs>
<style>@font-face{font-family:Cz;src:url(data:font/ttf;base64,${f64('jimi/mita/fonts/Cinzel.ttf')});font-weight:400 900}@font-face{font-family:Bl;src:url(data:font/woff2;base64,${f64('jimi/bolalar/font/baloo-2-latin-800-normal.woff2')})}</style>
<rect width="1080" height="1350" fill="url(#osmon)"/>${Array.from({length:26},(_,i)=>(rnd(i+77)*900>570&&rnd(i)*1080>120&&rnd(i)*1080<960)?'':star8(rnd(i)*1080,rnd(i+77)*900,5+rnd(i+5)*11,.35+rnd(i+8)*.5)).join('')}
<circle cx="${CX}" cy="${CY}" r="430" fill="url(#shula)"/>
<path d="M0 1130 Q200 1050 420 1110 T820 1090 T1080 1110 V1350 H0 Z" fill="#5d8bd6" opacity=".55"/>${reg}
<path d="M0 ${G-12} Q160 ${G-34} 330 ${G-8} T700 ${G-12} T1080 ${G-18} V1350 H0 Z" fill="#f3f8ff"/><path d="M0 1262 Q300 1212 620 1258 T1080 1238 V1350 H0 Z" fill="#dbe8fb"/>
${shox(-30,-10,38,330,1.15)+shox(-20,60,64,280,1.1)+shox(60,-20,14,330,1.1)+shox(-30,190,72,190,1)}
<g transform="translate(1080 0) scale(-1 1)">${shox(-30,-10,38,330,1.15)+shox(-20,60,64,280,1.1)+shox(60,-20,14,330,1.1)+shox(-30,190,72,190,1)}</g>
${shar(112,372,50,'qizil',250)+shar(226,268,38,'tilla',215)+shar(968,372,50,'firuza',250)+shar(854,268,38,'qizil',215)}
${qor}
<g filter="url(#soya)"><circle cx="${CX}" cy="${CY}" r="${RR}" fill="url(#bgG)" stroke="url(#goldG)" stroke-width="12"/><circle cx="${CX}" cy="${CY}" r="${RR-58}" fill="#0b1a45" stroke="url(#goldG)" stroke-width="5"/></g>
<g transform="translate(${CX-150} ${CY-151.5}) scale(1.5)">${logo}</g>
<text font-family="Cz" font-weight="800" font-size="37" fill="#ffd873" letter-spacing="7" text-anchor="middle"><textPath href="#yoyU" startOffset="50%">TARIX MUALLIMI</textPath></text>
<text font-family="Cz" font-weight="700" font-size="23" fill="#9ff5e2" letter-spacing="4" text-anchor="middle"><textPath href="#yoyP" startOffset="50%">TARIX – KELAJAK KO‘ZGUSI</textPath></text>
<g transform="translate(0 0)">${star8(CX-RR+30,CY,15)+star8(CX+RR-30,CY,15)}</g>
<g text-anchor="middle" filter="url(#soya)"><text x="540" y="655" font-family="Cz" font-weight="800" font-size="76" fill="#fff" letter-spacing="2">YANGI YILINGIZ</text><text x="540" y="757" font-family="Cz" font-weight="900" font-size="104" fill="url(#goldG)" letter-spacing="4">MUBORAK!</text>
<text x="540" y="828" font-family="Bl" font-size="36" fill="#eaf2ff">Aziz ustozlar va o‘quvchilar!</text><text x="540" y="876" font-family="Bl" font-size="34" fill="#cfe0ff">Yangi yil sizga sog‘lik, ilm va katta zafarlar keltirsin!</text></g>
<text x="540" y="1268" text-anchor="middle" font-family="Cz" font-weight="900" font-size="92" fill="#14306e" letter-spacing="14">${Y}</text><text x="540" y="1310" text-anchor="middle" font-family="Bl" font-size="31" fill="#14306e">@tarix_muallimi</text>
<rect x="16" y="16" width="1048" height="1318" rx="22" fill="none" stroke="url(#goldG)" stroke-width="5"/></svg>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});await p.setContent(`<body style="margin:0">${svg}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:path.join(O,`yangi-yil-${Y}.png`)});await b.close()})();
