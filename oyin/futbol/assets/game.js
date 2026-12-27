'use strict';
const cv=document.getElementById('c'),g=cv.getContext('2d'),$=id=>document.getElementById(id);
const FW=1000,FH=600,GW=170,PR=22,BR=11,DT=1/60;
const LV=[{sp:118,react:.55,shot:520,keep:105,steal:.55},{sp:140,react:.32,shot:600,keep:135,steal:.9},{sp:158,react:.16,shot:680,keep:165,steal:1.25}];
// joylashuv: [x ulushi (o‘z darvozasidan), y ulushi]
const FORM=[[.04,.5],[.24,.28],[.24,.72],[.52,.22],[.55,.68]];
let W=0,H=0,S=1,OX=0,OY=0,DPR=1;
let opt={mode:0,lvl:1,len:120},st=null,state='menu';
function resize(){DPR=Math.min(2,window.devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*DPR;cv.height=H*DPR;
  S=Math.min((W-20)/(FW+90),(H-46)/(FH+20));OX=(W-FW*S)/2;OY=38+(H-38-FH*S)/2;layout()}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y),rnd=(a,b)=>a+Math.random()*(b-a);

/* ---------- tovush ---------- */
let AC=null;
function tone(f,d,type,v,f2){if(!AC)return;const o=AC.createOscillator(),a=AC.createGain(),t=AC.currentTime;o.type=type||'sine';o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);a.gain.setValueAtTime(v||.15,t);a.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(a).connect(AC.destination);o.start(t);o.stop(t+d)}
function noise(d,v){if(!AC)return;const n=AC.sampleRate*d|0,b=AC.createBuffer(1,n,AC.sampleRate),c=b.getChannelData(0);for(let i=0;i<n;i++)c[i]=(Math.random()*2-1)*Math.sin(Math.PI*i/n);const s=AC.createBufferSource(),f=AC.createBiquadFilter(),a=AC.createGain();s.buffer=b;f.type='bandpass';f.frequency.value=900;a.gain.value=v;s.connect(f).connect(a).connect(AC.destination);s.start()}
const whistle=()=>{tone(2100,.35,'square',.08);setTimeout(()=>tone(2100,.2,'square',.08),380)};

/* ---------- o‘yin holati ---------- */
function newGame(){
  const p=[];for(let t=0;t<2;t++)FORM.forEach((f,i)=>p.push({t,i,x:0,y:0,vx:0,vy:0,fx:t?-1:1,fy:0,cd:0,think:0,tx:0,ty:0}));
  st={p,b:{x:FW/2,y:FH/2,vx:0,vy:0},own:null,free:0,score:[0,0],time:opt.len,freeze:1.2,msg:'BOSHLANDI!',msgT:1.2,boost:[0,0],qT:25,used:{},ctl:p[4],shake:0};
  kickoff(0);state='play';whistle();
}
function kickoff(team){
  st.p.forEach(q=>{const f=FORM[q.i];let x=f[0]*FW,y=f[1]*FH;if(q.i===4&&q.t===team){x=FW/2-26;y=FH/2}else x=Math.min(x,FW*.44);q.x=q.t?FW-x:x;q.y=y;q.vx=q.vy=0;q.cd=0;q.fx=q.t?-1:1;q.fy=0});
  Object.assign(st.b,{x:FW/2,y:FH/2,vx:0,vy:0});st.own=null;st.free=0;
}
const goalX=t=>t?0:FW; // t jamoasi hujum qiladigan darvoza
function speedOf(q,sprint){let s=q.t?LV[opt.lvl].sp:146;if(q.i===0)s=q.t?LV[opt.lvl].keep:150;if(sprint)s*=1.32;if(st.boost[q.t]>0)s*=1.22;if(st.own===q)s*=.9;return s}
function move(q,dx,dy,sprint){
  const m=Math.hypot(dx,dy),s=speedOf(q,sprint);let tx=0,ty=0;
  if(m>.08){const k=Math.min(1,m)/m;tx=dx*k*s;ty=dy*k*s;q.fx=dx/m;q.fy=dy/m}
  q.vx+=(tx-q.vx)*.2;q.vy+=(ty-q.vy)*.2;q.x=clamp(q.x+q.vx*DT,PR,FW-PR);q.y=clamp(q.y+q.vy*DT,PR,FH-PR);
}
const goTo=(q,x,y,sprint)=>{const dx=x-q.x,dy=y-q.y,d=Math.hypot(dx,dy);move(q,d>6?dx/Math.min(d,40):0,d>6?dy/Math.min(d,40):0,sprint)};
function kick(q,dx,dy,pow){
  const m=Math.hypot(dx,dy)||1;st.b.x=q.x+dx/m*(PR+BR+2);st.b.y=q.y+dy/m*(PR+BR+2);st.b.vx=dx/m*pow;st.b.vy=dy/m*pow;
  st.own=null;st.free=.12;q.cd=.45;tone(170,.09,'triangle',.3,60);
}
function pass(q){
  let best=null,bs=-1e9;
  for(const m of st.p){if(m.t!==q.t||m===q||m.i===0)continue;
    const dx=m.x-q.x,dy=m.y-q.y,d=Math.hypot(dx,dy)||1,aim=(dx*q.fx+dy*q.fy)/d,adv=(q.t?-dx:dx)/FW;
    let block=0;for(const o of st.p)if(o.t!==q.t){const k=clamp(((o.x-q.x)*dx+(o.y-q.y)*dy)/(d*d),0,1);if(Math.hypot(q.x+dx*k-o.x,q.y+dy*k-o.y)<34)block++}
    const s=aim*2+adv-block*1.4-d/900;if(s>bs){bs=s;best=m}}
  if(!best)return;const d=dist(q,best),lead=d/700;
  kick(q,best.x+best.vx*lead-q.x,best.y+best.vy*lead-q.y,clamp(d*1.5+160,300,640));
  if(!q.t)st.ctl=best;
}
function shoot(q,charge){
  const gx=goalX(q.t),gy=FH/2+clamp(q.fy,-1,1)*GW*.42+rnd(-18,18);
  const pow=(q.t?LV[opt.lvl].shot:520+charge*300)*(st.boost[q.t]>0?1.22:1);
  kick(q,gx-q.x,gy-q.y,pow);st.shake=4;
}

/* ---------- sun’iy intellekt ---------- */
function ai(q){
  const b=st.b,L=LV[opt.lvl],lvReact=q.t?L.react:.3,dir=q.t?-1:1;
  if(q.i===0){ // darvozabon
    const gx=q.t?FW-30:30,near=Math.abs(b.x-gx)<140&&Math.abs(b.y-FH/2)<150;
    if(st.own===q){if(q.cd<=0){q.fx=dir;q.fy=rnd(-.5,.5);pass(q)}else move(q,0,0);return}
    if(near&&(!st.own||st.own.t!==q.t))goTo(q,b.x,b.y,true);
    else goTo(q,gx,clamp(b.y+b.vy*.12,FH/2-GW/2+14,FH/2+GW/2-14));
    return;
  }
  if(st.own===q){
    const gx=goalX(q.t),dg=Math.hypot(gx-q.x,FH/2-q.y);
    const press=st.p.filter(o=>o.t!==q.t&&dist(o,q)<62);
    q.think-=DT;
    if(q.think<=0){q.think=lvReact+rnd(0,.25);
      if(dg<300&&Math.random()<.8){q.fy=rnd(-1,1);shoot(q,.5);return}
      if(press.length&&Math.random()<.65){q.fx=dir;q.fy=0;pass(q);return}}
    let dx=gx-q.x,dy=FH/2+(q.i%2?-90:90)*(dg>340?1:0)-q.y;const m=Math.hypot(dx,dy)||1;dx/=m;dy/=m;
    for(const o of press){const d=dist(o,q)||1;dx+=(q.x-o.x)/d*.8;dy+=(q.y-o.y)/d*.8}
    move(q,dx,dy,press.length===0&&q.t===1&&opt.lvl===2);return;
  }
  // to‘pga eng yaqin maydon o‘yinchisi quvadi
  const mates=st.p.filter(m=>m.t===q.t&&m.i>0&&m!==(q.t?null:st.ctl)).sort((a,c)=>dist(a,b)-dist(c,b));
  const mine=st.own&&st.own.t===q.t;
  if(!mine&&mates[0]===q){goTo(q,b.x+b.vx*(q.t?.25-lvReact*.3:.15),b.y+b.vy*.15,dist(q,b)>120&&(q.t===0||opt.lvl>0));return}
  const f=FORM[q.i];let x=f[0]*FW;x=q.t?FW-x:x;
  x+=(b.x-FW/2)*.55+(mine?dir*150:-dir*40);
  let y=f[1]*FH+(b.y-FH/2)*.3;
  goTo(q,clamp(x,60,FW-60),clamp(y,40,FH-40));
}

/* ---------- boshqaruv ---------- */
const joy={id:null,cx:0,cy:0,x:0,y:0},btn={pas:{},zar:{},tez:{}},keys={};
let R=40,charge=0,charging=false;
function layout(){R=clamp(H*.11,30,58);
  btn.zar={x:W-R*1.35,y:H-R*1.5,r:R*1.05,t:'ZARBA',c:'#e8503a'};btn.pas={x:W-R*3.6,y:H-R*1.15,r:R*.9,t:'PAS',c:'#2f7fd0'};btn.tez={x:W-R*1.3,y:H-R*3.8,r:R*.75,t:'TEZ',c:'#d9a21b'};
  if(!joy.cx||joy.id===null){joy.cx=R*2.2;joy.cy=H-R*2.1}}
const ptr={};
function press(name){if(state!=='play')return;const q=st.ctl;
  if(name==='pas'){if(st.own===q)pass(q);else switchPlayer()}
  if(name==='zar'){charging=true;charge=0}}
function release(name){if(name==='zar'&&charging){charging=false;if(state==='play'&&st.own===st.ctl)shoot(st.ctl,charge);charge=0}}
function switchPlayer(){const l=st.p.filter(q=>!q.t&&q.i>0&&q!==st.ctl).sort((a,b)=>dist(a,st.b)-dist(b,st.b));st.ctl=l[0]}
cv.addEventListener('pointerdown',e=>{e.preventDefault();const x=e.clientX,y=e.clientY;
  if(state==='play'&&Math.hypot(x-W+24,y-18)<26){state='pause';$('pause').classList.add('on');return}
  for(const k in btn)if(Math.hypot(x-btn[k].x,y-btn[k].y)<btn[k].r*1.15){ptr[e.pointerId]=k;press(k);return}
  if(x<W*.5){joy.id=e.pointerId;joy.cx=x;joy.cy=y;joy.x=joy.y=0}});
addEventListener('pointermove',e=>{if(e.pointerId!==joy.id)return;let dx=(e.clientX-joy.cx)/R,dy=(e.clientY-joy.cy)/R;const m=Math.hypot(dx,dy);if(m>1){dx/=m;dy/=m}joy.x=dx;joy.y=dy});
function up(e){if(e.pointerId===joy.id){joy.id=null;joy.x=joy.y=0;layout()}const k=ptr[e.pointerId];if(k){delete ptr[e.pointerId];release(k)}}
addEventListener('pointerup',up);addEventListener('pointercancel',up);
const KM={' ':'zar',x:'pas',z:'tez'};
addEventListener('keydown',e=>{if(keys[e.key])return;keys[e.key]=1;if(KM[e.key])press(KM[e.key])});
addEventListener('keyup',e=>{keys[e.key]=0;if(KM[e.key])release(KM[e.key])});

/* ---------- yangilash ---------- */
function update(){
  if(st.msgT>0)st.msgT-=DT;
  if(st.shake>0)st.shake*=.85;
  if(st.freeze>0){st.freeze-=DT;return}
  st.time-=DT;if(st.time<=0){finish();return}
  st.boost=st.boost.map(v=>Math.max(0,v-DT));
  if(charging)charge=Math.min(1,charge+DT*1.6);
  if(opt.mode){st.qT-=DT;if(st.qT<=0){st.qT=35;ask();return}}
  const b=st.b;
  if(st.own&&!st.own.t&&st.own.i>0)st.ctl=st.own;
  else if(!st.own||st.own.t){const near=st.p.filter(q=>!q.t&&q.i>0).sort((a,c)=>dist(a,b)-dist(c,b))[0];if(dist(st.ctl,b)>dist(near,b)+110)st.ctl=near}
  for(const q of st.p){q.cd-=DT;
    if(q===st.ctl){let dx=joy.x+(keys.ArrowRight?1:0)-(keys.ArrowLeft?1:0),dy=joy.y+(keys.ArrowDown?1:0)-(keys.ArrowUp?1:0);
      move(q,dx,dy,Object.values(ptr).includes('tez')||keys.z)}
    else ai(q)}
  // o‘yinchilar bir-biriga kirib ketmasin
  for(let i=0;i<st.p.length;i++)for(let j=i+1;j<st.p.length;j++){const a=st.p[i],c=st.p[j],d=dist(a,c);if(d<PR*1.8&&d>0){const k=(PR*1.8-d)/d/2,dx=(c.x-a.x)*k,dy=(c.y-a.y)*k;a.x-=dx;a.y-=dy;c.x+=dx;c.y+=dy}}
  st.free-=DT;
  if(st.own){
    const o=st.own;b.x=clamp(o.x+o.fx*(PR+BR-4),BR,FW-BR);b.y=clamp(o.y+o.fy*(PR+BR-4),BR,FH-BR);b.vx=o.vx;b.vy=o.vy;
    for(const q of st.p)if(q.t!==o.t&&q.cd<=0&&dist(q,b)<PR+BR+3){
      let rate=q.t?LV[opt.lvl].steal:1.3;if(o.i===0)rate=0;
      if(Math.random()<rate*DT*2.2){st.own=q;o.cd=.6;q.cd=.2;q.think=.2;tone(120,.08,'sine',.25);break}}
  }else{
    b.x+=b.vx*DT;b.y+=b.vy*DT;const f=Math.pow(.42,DT);b.vx*=f;b.vy*=f;
    const inGoalY=Math.abs(b.y-FH/2)<GW/2-BR/2;
    if(b.y<BR){b.y=BR;b.vy=Math.abs(b.vy)*.75}if(b.y>FH-BR){b.y=FH-BR;b.vy=-Math.abs(b.vy)*.75}
    if(!inGoalY){if(b.x<BR){b.x=BR;b.vx=Math.abs(b.vx)*.75}if(b.x>FW-BR){b.x=FW-BR;b.vx=-Math.abs(b.vx)*.75}}
    if(st.free<=0){
      const v=Math.hypot(b.vx,b.vy);
      for(const q of st.p){const reach=q.i===0?PR+BR+9:PR+BR;if(q.cd>0||dist(q,b)>reach)continue;
        const hold=q.i===0?clamp(1.25-v/900,.3,1):clamp(1.2-v/650,.15,1);
        if(Math.random()<hold){st.own=q;q.think=.15;if(q.i===0){q.cd=.7;if(v>300)tone(300,.1,'square',.12)}}
        else{const d=dist(q,b)||1,nx=(b.x-q.x)/d,ny=(b.y-q.y)/d;b.vx=nx*v*.45+rnd(-60,60);b.vy=ny*v*.45+rnd(-60,60);q.cd=.25;tone(140,.07,'triangle',.2)}
        break}
    }
  }
  if(b.x<-BR||b.x>FW+BR)goal(b.x>FW?0:1);
}
function goal(t){
  st.score[t]++;st.msg=t?'Raqib gol urdi':'GOOOL!';st.msgT=2;st.freeze=2;st.shake=14;
  noise(1.6,t?.12:.4);if(!t){tone(520,.15,'square',.1);setTimeout(()=>tone(780,.3,'square',.1),150)}
  kickoff(1-t);
}
function finish(){
  state='end';whistle();const [a,c]=st.score;
  $('et').textContent=a>c?'🏆 G‘ALABA!':a<c?'😔 Mag‘lubiyat':'🤝 Durang';$('es').textContent=`Siz ${a} : ${c} Raqib`;$('end').classList.add('on');
  const r=rec();r[a>c?'g':a<c?'m':'d']++;try{localStorage.setItem('tf_rec',JSON.stringify(r))}catch(e){}
}
function rec(){try{return JSON.parse(localStorage.getItem('tf_rec'))||{g:0,d:0,m:0}}catch(e){return{g:0,d:0,m:0}}}

/* ---------- tarix savoli ---------- */
function ask(){
  state='quiz';let i;do i=Math.random()*SAVOL.length|0;while(st.used[i]&&Object.keys(st.used).length<SAVOL.length);st.used[i]=1;
  const [q,...a]=SAVOL[i],ord=[0,1,2,3].sort(()=>Math.random()-.5);
  $('qt').textContent=q;$('qa').textContent='';
  let done=false;
  for(const k of ord){const bt=document.createElement('button');bt.textContent=a[k];bt.dataset.k=k;bt.onclick=()=>{if(done)return;done=true;
    for(const x of $('qa').children)if(x.dataset.k==='0')x.className='ok';if(k)bt.className='no';
    setTimeout(()=>{$('quiz').classList.remove('on');st.boost[k?1:0]=15;st.msg=k?'Raqibga KUCH!':'💪 SIZGA KUCH!';st.msgT=1.6;st.freeze=1;state='play';joy.id=null;joy.x=joy.y=0;charging=false},1100)};$('qa').append(bt)}
  $('quiz').classList.add('on');
}

/* ---------- chizish ---------- */
const X=v=>OX+v*S,Y=v=>OY+v*S;
function circle(x,y,r,fill,stroke,w){g.beginPath();g.arc(x,y,r,0,7);if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=w||1;g.stroke()}}
function field(){
  g.fillStyle='#12331f';g.fillRect(0,0,W,H);
  for(let i=0;i<10;i++){g.fillStyle=i%2?'#2f8f45':'#2a8140';g.fillRect(X(i*100),Y(0),100*S+1,FH*S)}
  g.strokeStyle='#ffffffcc';g.lineWidth=Math.max(1.5,3*S);g.strokeRect(X(0),Y(0),FW*S,FH*S);
  g.beginPath();g.moveTo(X(FW/2),Y(0));g.lineTo(X(FW/2),Y(FH));g.stroke();
  circle(X(FW/2),Y(FH/2),80*S,null,'#ffffffcc',g.lineWidth);
  for(const s of [0,1]){g.strokeRect(X(s?FW-140:0),Y(FH/2-150),140*S,300*S);g.fillStyle='#0006';g.fillRect(X(s?FW:-38),Y(FH/2-GW/2),38*S,GW*S);g.strokeRect(X(s?FW:-38),Y(FH/2-GW/2),38*S,GW*S)}
}
function player(q){
  const x=X(q.x),y=Y(q.y),r=PR*S,sp=Math.hypot(q.vx,q.vy),step=Math.sin(performance.now()/60+q.i*2)*(sp>20?r*.45:0);
  g.fillStyle='#0005';g.beginPath();g.ellipse(x,y+r*.55,r*.95,r*.45,0,0,7);g.fill();
  if(st.boost[q.t]>0)circle(x,y,r*1.45,null,'#ffe34d',2);
  if(q===st.ctl)circle(x,y,r*1.3,null,'#fff',2.5);
  const a=Math.atan2(q.fy,q.fx);g.save();g.translate(x,y);g.rotate(a);
  g.fillStyle='#14161c';g.fillRect(-r*.35+step,-r*.6,r*.75,r*.36);g.fillRect(-r*.35-step,r*.24,r*.75,r*.36);
  g.fillStyle=q.i===0?(q.t?'#7b3fbf':'#e0a800'):(q.t?'#d93a3a':'#2d6fe0');
  g.beginPath();g.ellipse(0,0,r*.62,r*.95,0,0,7);g.fill();g.strokeStyle='#fff9';g.lineWidth=1.2;g.stroke();
  circle(r*.12,0,r*.45,'#f1c49a');circle(-r*.02,0,r*.4,q.t?'#20140d':'#5a3418');
  g.restore();
}
function ball(){const x=X(st.b.x),y=Y(st.b.y),r=BR*S,a=(st.b.x+st.b.y)/14;circle(x+2,y+3,r,'#0004');circle(x,y,r,'#fff','#222',1);circle(x+Math.cos(a)*r*.4,y+Math.sin(a)*r*.4,r*.32,'#222');circle(x-Math.cos(a)*r*.6,y-Math.sin(a)*r*.6,r*.18,'#222')}
function text(t,x,y,size,col,align){g.font=`bold ${size}px sans-serif`;g.textAlign=align||'center';g.textBaseline='middle';g.lineWidth=4;g.strokeStyle='#000a';g.strokeText(t,x,y);g.fillStyle=col||'#fff';g.fillText(t,x,y)}
function draw(){
  g.setTransform(DPR,0,0,DPR,0,0);
  if(!st){g.fillStyle='#12331f';g.fillRect(0,0,W,H);return}
  g.save();if(st.shake>.5)g.translate(rnd(-st.shake,st.shake),rnd(-st.shake,st.shake));
  field();[...st.p].sort((a,b)=>a.y-b.y).forEach(player);ball();g.restore();
  const t=Math.max(0,Math.ceil(st.time));
  g.fillStyle='#0b1630dd';g.fillRect(W/2-120,4,240,30);
  text(`SIZ  ${st.score[0]} : ${st.score[1]}  RAQIB`,W/2,19,15);text(`${t/60|0}:${String(t%60).padStart(2,'0')}`,W/2+160,19,16,'#ffc93c');
  text('⏸',W-24,19,20);
  if(st.msgT>0)text(st.msg,W/2,H*.36,clamp(H*.11,24,52),'#ffc93c');
  g.globalAlpha=.55;circle(joy.cx,joy.cy,R*1.15,'#0006','#fff',2);circle(joy.cx+joy.x*R,joy.cy+joy.y*R,R*.55,'#fff');
  for(const k in btn){const b=btn[k];g.globalAlpha=Object.values(ptr).includes(k)?.95:.65;circle(b.x,b.y,b.r,b.c,'#fff',2);g.globalAlpha=1;text(b.t,b.x,b.y,b.r*.36)}
  g.globalAlpha=1;
  if(charging){g.fillStyle='#0008';g.fillRect(btn.zar.x-R,btn.zar.y-btn.zar.r-14,R*2,8);g.fillStyle='#ffe34d';g.fillRect(btn.zar.x-R,btn.zar.y-btn.zar.r-14,R*2*charge,8)}
}
let last=0,acc=0;
function loop(ts){acc+=Math.min(.1,(ts-last)/1000||0);last=ts;while(acc>=DT){if(state==='play')update();acc-=DT}draw();requestAnimationFrame(loop)}

/* ---------- menyu ---------- */
for(const id of ['mode','lvl','len'])for(const bt of $(id).children)bt.onclick=()=>{for(const x of $(id).children)x.classList.remove('on');bt.classList.add('on');opt[id]=+bt.dataset.v};
function start(){if(!AC&&window.AudioContext)AC=new AudioContext();for(const s of ['menu','end','pause','quiz'])$(s).classList.remove('on');newGame()}
function menu(){state='menu';st=null;for(const s of ['end','pause','quiz'])$(s).classList.remove('on');$('menu').classList.add('on');const r=rec();$('rec').textContent=`G‘alaba: ${r.g} · Durang: ${r.d} · Mag‘lubiyat: ${r.m}`}
$('go').onclick=$('again').onclick=start;$('home').onclick=$('quit').onclick=menu;
$('resume').onclick=()=>{$('pause').classList.remove('on');state='play'};
document.addEventListener('visibilitychange',()=>{if(document.hidden&&state==='play'){state='pause';$('pause').classList.add('on')}});
addEventListener('resize',resize);resize();menu();requestAnimationFrame(loop);
function back(){if(state==='menu')return false;if(state==='play'){state='pause';$('pause').classList.add('on')}else if(state!=='quiz')menu();return true}
