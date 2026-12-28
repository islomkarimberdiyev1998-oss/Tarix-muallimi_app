// «CHEMPION» viktorinasi sertifikat shablonlari → bot/vk_cert_<o'rin>.jpg (1–3 – CHEMPION sertifikati, 4–7 – maqtov yorlig'i).
// Ism, maktab, fan/daraja va ball maydonlari bo'sh: ularni server (bot/server.py, vk_cert_img) yozadi.
// Ishga tushirish: node jimi/sertifikat/make.js   (namuna: node jimi/sertifikat/make.js --namuna → bot/ emas, mita_out/sertifikat/)
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const F=path.join(__dirname,'fonts'),ROOT=path.join(__dirname,'..','..');
const NAM=process.argv.includes('--namuna');
const MED={1:['#fff3b0','#f2c14e','#b07d12','OLTIN'],2:['#ffffff','#c9d1da','#7d8a99','KUMUSH'],3:['#ffd9b3','#d98b4a','#8a4d1c','BRONZA'],
  4:['#e6fff2','#3fbf86','#1d6b48',''],5:['#e6fff2','#3fbf86','#1d6b48',''],6:['#e6fff2','#3fbf86','#1d6b48',''],7:['#e6fff2','#3fbf86','#1d6b48','']};
const ff=(n,f,st,w)=>`@font-face{font-family:'${n}';src:url('file://${F}/${f}');font-style:${st||'normal'};font-weight:${w||'100 900'}}`;
function html(p,sample){const ch=p<=3,[m0,m1,m2]=MED[p];
  const T=ch?{bg1:'#13244a',bg2:'#070f24',fr:'#e8b93c',fr2:'#8a6416',ink:'#fbe7b0',sub:'#cfd9f2',rib1:'#c0392b',rib2:'#7d1d14',title:'CHEMPION',rib:'SERTIFIKATI'}
    :{bg1:'#fbf6e8',bg2:'#efe2bf',fr:'#2f8a5b',fr2:'#1c5438',ink:'#1c5438',sub:'#5a4a2a',rib1:'#2f8a5b',rib2:'#174a31',title:'MAQTOV',rib:'YORLIG‘I'};
  const laurel=(flip)=>{let s='';for(let k=0;k<9;k++){const a=-80+k*19,r=112,x=Math.cos(a*Math.PI/180)*r,y=Math.sin(a*Math.PI/180)*r;
    s+=`<ellipse cx="${x}" cy="${y}" rx="17" ry="7" transform="rotate(${a+60} ${x} ${y})" fill="${ch?'#e8b93c':'#3f9a62'}" opacity="${.75+k*.025}"/>`}
    return `<g transform="translate(540 1015) scale(${flip?-1:1} 1) rotate(10)">${s}</g>`};
  const S=sample||{};
  return `<!doctype html><html><head><meta charset="utf-8"><style>${ff('PF','PlayfairDisplay.ttf')}${ff('PF','PlayfairDisplay-Italic.ttf','italic')}${ff('CD','CinzelDecorative-Bold.ttf',null,'700')}${ff('CZ','Cinzel.ttf')}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden}
.c{position:relative;width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 38%,${T.bg1} 0%,${T.bg2} 100%);font-family:PF;color:${T.ink};text-align:center}
.f1{position:absolute;inset:26px;border:6px solid ${T.fr};border-radius:10px}.f2{position:absolute;inset:44px;border:2px solid ${T.fr};opacity:.8}.f3{position:absolute;inset:54px;border:1px dashed ${T.fr};opacity:.5}
.cor{position:absolute;width:120px;height:120px;border:5px solid ${T.fr};}.cor.a{left:62px;top:62px;border-right:0;border-bottom:0;border-radius:40px 0 0 0}.cor.b{right:62px;top:62px;border-left:0;border-bottom:0;border-radius:0 40px 0 0}
.cor.c1{left:62px;bottom:62px;border-right:0;border-top:0;border-radius:0 0 0 40px}.cor.d{right:62px;bottom:62px;border-left:0;border-top:0;border-radius:0 0 40px 0}
.top{position:absolute;top:104px;left:0;right:0;font-family:CZ;font-weight:700;letter-spacing:8px;font-size:30px;color:${T.fr}}
.title{position:absolute;top:310px;left:0;right:0;font-family:CD;font-size:128px;line-height:1;background:linear-gradient(180deg,${ch?'#fff3b0,#f2c14e 50%,#b07d12':'#3fbf86,#2f8a5b 55%,#174a31'});-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 4px 0 ${ch?'#00000070':'#0002'})}
.rib{position:absolute;top:470px;left:110px;right:110px;height:76px;background:linear-gradient(${T.rib1},${T.rib2});color:#fff;font-family:CZ;font-weight:800;font-size:40px;letter-spacing:10px;line-height:76px;box-shadow:0 6px 14px #0006}
.rib:before,.rib:after{content:'';position:absolute;top:14px;border:38px solid ${T.rib2};width:0}.rib:before{left:-56px;border-left-color:transparent}.rib:after{right:-56px;border-right-color:transparent}
.ev{position:absolute;top:562px;left:0;right:0;font-style:italic;font-size:30px;color:${T.sub}}
.ln{position:absolute;left:200px;right:200px;height:2px;background:linear-gradient(90deg,transparent,${T.fr},transparent)}
.ttl{position:absolute;top:832px;left:0;right:0;font-size:24px;color:${T.sub};font-style:italic}
.med{position:absolute;top:940px;left:465px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 35% 30%,${m0},${m1} 55%,${m2});border:5px solid ${m2};box-shadow:0 6px 16px #0007,inset 0 0 0 8px #ffffff40;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:CD;color:${p<=3?'#4a3208':'#fff'}}
.med b{font-size:66px;line-height:.9;text-shadow:0 2px 0 #fff6}.med i{font-style:normal;font-family:CZ;font-weight:800;font-size:22px;letter-spacing:3px}
.strap{position:absolute;top:872px;width:46px;height:84px;background:linear-gradient(${T.rib1},${T.rib2})}
.ft{position:absolute;bottom:110px;width:300px;font-family:CZ;font-weight:800;font-size:25px;color:${T.ink};letter-spacing:1px}.ft small{display:block;border-top:2px solid ${T.fr};margin-top:10px;padding-top:8px;font-family:PF;font-style:italic;font-weight:400;font-size:21px;letter-spacing:0;color:${T.sub}}
.seal{position:absolute;bottom:84px;left:470px;width:140px;height:140px;border-radius:50%;background:radial-gradient(#c0392b,#8a1f14);border:4px dashed #f6d27a;color:#fff3d0;font-family:CZ;font-weight:800;font-size:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 4px 12px #0006;transform:rotate(-8deg)}
.smp{position:absolute;left:0;right:0;font-family:PF}
</style></head><body><div class="c"><div class="f1"></div><div class="f2"></div><div class="f3"></div><div class="cor a"></div><div class="cor b"></div><div class="cor c1"></div><div class="cor d"></div>
<div class="top">«TARIX MUALLIM» ILOVASI</div>
<svg style="position:absolute;left:440px;top:150px" width="200" height="150" viewBox="-100 -75 200 150"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${ch?m0:'#7fe0b0'}"/><stop offset=".5" stop-color="${ch?m1:'#3fbf86'}"/><stop offset="1" stop-color="${ch?m2:'#1d6b48'}"/></linearGradient></defs>
${ch?`<path d="M-44 -60H44V-20Q44 18 0 26Q-44 18 -44 -20Z" fill="url(#g)" stroke="${m2}" stroke-width="3"/><path d="M-44 -50Q-76 -50 -70 -22Q-64 2 -36 4M44 -50Q76 -50 70 -22Q64 2 36 4" fill="none" stroke="url(#g)" stroke-width="9"/><rect x="-9" y="24" width="18" height="22" fill="url(#g)"/><rect x="-34" y="44" width="68" height="18" rx="4" fill="url(#g)" stroke="${m2}" stroke-width="2"/><path d="M0 -46l7 14 15 2-11 10 3 15-14-7-14 7 3-15-11-10 15-2z" fill="#fff8d6" opacity=".9"/>`
 :`<path d="M0 -66L18 -20L66 -18L28 12L42 60L0 32L-42 60L-28 12L-66 -18L-18 -20Z" fill="url(#g)" stroke="#174a31" stroke-width="3"/><circle r="16" fill="#fff8e1" opacity=".85"/>`}</svg>
<div class="title">${T.title}</div><div class="rib">${T.rib}</div>
<div class="ev">«CHEMPION» viktorinasi · 29-dekabr 2026-yil</div>
<div class="ln" style="top:818px"></div>
<div class="ttl">${ch?'g‘olib deb e’tirof etiladi':'yuqori natijasi uchun taqdirlanadi'}</div>
<svg style="position:absolute;left:0;top:0" width="1080" height="1350">${laurel(0)}${laurel(1)}</svg>
<div class="strap" style="left:500px;transform:skewX(14deg)"></div><div class="strap" style="left:534px;transform:skewX(-14deg)"></div>
<div class="med"><b>${p}</b><i>O‘RIN</i></div>
<div class="ft" style="left:110px">TARIX MUALLIM<small>ilova ma’muriyati</small></div>
<div class="seal">TARIX<br>MUALLIM<span style="font-size:15px;margin-top:4px">★ 2026 ★</span></div>
<div class="ft" style="right:110px">@TARIX_MUALLIMI<small>Telegram kanal</small></div>
${sample?`<div class="smp" style="top:612px;font-size:62px;font-weight:700;font-style:italic">${S.n}</div><div class="smp" style="top:698px;font-size:28px;color:${T.sub}">${S.s}</div><div class="smp" style="top:752px;font-size:30px;font-weight:700">${S.f}</div>`:''}
</div></body></html>`}
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1080,height:1350}});
  const out=NAM?path.join(ROOT,'mita_out','sertifikat'):path.join(ROOT,'bot');fs.mkdirSync(out,{recursive:true});
  for(let p=1;p<=7;p++){const f=path.join(out,'_c.html');
    fs.writeFileSync(f,html(p,NAM?{n:'Aziza Karimova',s:'Toshkent shahar 110-maktab',f:'Tarix · 6–9-sinf · 47,3 ball'}:null));
    await pg.goto('file://'+f);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);
    await pg.screenshot({path:path.join(out,`vk_cert_${p}.jpg`),type:'jpeg',quality:88});fs.unlinkSync(f)}
  await b.close();console.log('ok',out)})();
