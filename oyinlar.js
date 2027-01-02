// «Ustozlar uchun»: ta’limiy o‘yinlar (arqon tortish, baraban, juftini top, ballik savollar) va interfaol metodlar.
// index.html funksiyalaridan foydalanadi: h, screen, app, shuffle, toast. Savollar: oyin/<sinf>.json (jimi/oyin.py).
const OY={g:5,b:'uz',n:0,data:{},t:[]};
const OY_NUM=['#ff6b2c','#6c86ff','#a86a00','#7fffb8','#d8ff3b','#0090a8','#ff8f7e','#ffcb80','#bf7cff','#ff3b73'];
const OY_BOOK={uz:'O‘zbekiston tarixi',jahon:'Jahon tarixi'};
const OY_GAMES=[
{k:'arqon',ic:'🪢',t:'Arqon tortish',s:'2 jamoa bir vaqtda javob beradi',fn:()=>oyArqon()},
{k:'baraban',ic:'🎡',t:'Baraban',s:'Barabanni aylantiring, ball yutib oling',fn:()=>oyBaraban()},
{k:'juft',ic:'🧩',t:'Juftini top',s:'Bir xil so‘zli ikki katakni toping',fn:()=>oyJuft()},
{k:'ball',ic:'💎',t:'Ballik savollar',s:'100–500 ball · jamoalar',fn:()=>oyBall()}];
const OY_COL=['#16a34a','#b45309','#2563eb','#9333ea'],OY_NAME=['Yashil jamoa','Jigarrang jamoa','Ko‘k jamoa','Binafsha jamoa'];
const oyLater=(ms,fn)=>{const s=SCRN,id=setTimeout(()=>{if(s===SCRN)fn()},ms);OY.t.push(id)};
function oyScreen(back){OY.t.forEach(clearTimeout);OY.t=[];screen(back)}
function oyLoad(g){
  if(OY.data[g])return Promise.resolve(OY.data[g]);
  return fetch(`oyin/${g}.json`).then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>OY.data[g]=d);
}
// Savollar navbati: tugasa qaytadan aralashtiriladi
function oyDeck(list){let q=[];return()=>{if(!q.length)q=shuffle(list);return q.pop()}}
function oyList(){
  oyScreen(ustozScreen);
  app.append(h('h2',null,'🎮 Ta’limiy o‘yinlar'),h('div','sub','5–11-sinf · yangilangan darsliklar asosida. Sinfda ekran yoki telefonda o‘ynang.'));
  const l=h('div','oy-list');
  OY_GAMES.forEach(x=>{const b=h('button','oy-tile oy-'+x.k,null,x.fn);b.append(h('span','oy-ic',x.ic),h('b',null,x.t),h('small',null,x.s));l.append(b)});
  app.append(l);
}
// Sinf → (7–11: kitob) → mavzu raqami
function oySetup(title,cls,extra,start){
  oyScreen(oyList);
  app.append(h('h2',null,title));
  const c=h('div','card oy-set '+cls),seg=(items,cur,set)=>{const r=h('div','oy-seg');items.forEach(([v,t])=>{const b=h('button',cur===v?'on':'',t,()=>{set(v);[...r.children].forEach(x=>x.classList.remove('on'));b.classList.add('on')});r.append(b)});return r};
  const bk=h('div'),nums=h('div'),name=h('div','oy-name'),go=h('button','btn','▶️ Boshlash',()=>start(topic));
  let topic=null;
  const topics=()=>{
    nums.innerHTML='';name.textContent='';topic=null;go.disabled=true;
    const g=OY.g,b=g<7?'':OY.b;
    nums.append(h('div','mute sm','Yuklanmoqda…'));
    oyLoad(g).then(d=>{
      if(!c.isConnected||g!==OY.g||b!==(g<7?'':OY.b))return;
      const list=d.books[b],grid=h('div','oy-nums');nums.innerHTML='';
      const pick=i=>{OY.n=i;topic=list[i];[...grid.children].forEach((x,k)=>x.classList.toggle('on',k===i));name.textContent=topic.t;go.disabled=false};
      list.forEach((t,i)=>{const x=h('button',null,String(i+1),()=>pick(i));x.style.background=OY_NUM[i%10];x.title=t.t;grid.append(x)});
      nums.append(h('b',null,`Mavzuni tanlang (${list.length} ta)`),grid);
      if(OY.n<list.length)pick(OY.n);
    }).catch(()=>{nums.innerHTML='';nums.append(h('button','btn alt','Savollar yuklanmadi – qayta urinish',topics))});
  };
  const books=()=>{bk.innerHTML='';if(OY.g>=7)bk.append(h('b',null,'Kitob'),seg(Object.entries(OY_BOOK),OY.b,v=>{OY.b=v;OY.n=0;topics()}))};
  c.append(h('b',null,'Sinf'),seg([5,6,7,8,9,10,11].map(n=>[n,String(n)]),OY.g,v=>{OY.g=v;OY.n=0;books();topics()}),bk,nums,name);
  if(extra)extra(c,seg);
  c.append(go);app.append(c);books();topics();
}
const oyTitle=t=>h('div','oy-name',`${OY.g}-sinf${OY.g<7?'':' · '+OY_BOOK[OY.b]} · ${t.t}`);
function oyOpts(q,onPick){
  const box=h('div','oy-opts'),cor=q[1];
  shuffle(q.slice(1)).forEach(a=>{const b=h('button',null,a,()=>onPick(a===cor,b,box,cor));b.dataset.a=a;box.append(b)});
  return box;
}
function oyShow(box,cor){[...box.children].forEach(b=>{b.disabled=true;if(b.dataset.a===String(cor))b.classList.add('ok')})}
function oyWin(title,sub,again){
  const o=h('div','oy-win');o.append(h('div','oy-cup','🏆'),h('b',null,title),h('div',null,sub),h('button','btn','🔄 Qayta o‘ynash',again),h('button','btn alt','O‘yinlar',oyList));
  app.append(o);o.scrollIntoView({behavior:'smooth',block:'center'});
}

// ===== 1. Arqon tortish =====
function oyArqon(){
  oySetup('🪢 Arqon tortish','oy-arqon',null,t=>{
    oyScreen(oyArqon);
    const WIN=5,next=oyDeck(t.q);let pos=0,over=false;
    const field=h('div','oy-field'),img=document.createElement('img');img.src='img/oyin/arqon.webp';img.alt='Arqon tortayotgan ikki jamoa';
    const mid=h('i','oy-mid'),sc=h('div','oy-score','Markazda');field.append(mid,img,sc);
    const side=i=>{
      const p=h('div','oy-team');p.style.setProperty('--t',OY_COL[i]);
      const head=h('b',null,OY_NAME[i]),body=h('div');p.append(head,body);
      const ask=()=>{if(over)return;const q=next();body.innerHTML='';body.append(h('div','oy-q',q[0]),oyOpts(q,(good,b,box,cor)=>{
        if(over)return;
        if(good){oyShow(box,cor);pos+=i?1:-1;move();if(!over)oyLater(600,ask)}
        else{b.classList.add('no');[...box.children].forEach(x=>x.disabled=true);oyLater(2000,ask)}}))};
      return{p,ask};
    };
    const move=()=>{img.style.transform=`translateX(${pos*7}%)`;sc.textContent=pos?`${OY_NAME[pos<0?0:1]}: ${Math.abs(pos)} / ${WIN}`:'Markazda';
      if(Math.abs(pos)>=WIN){over=true;oyWin(OY_NAME[pos<0?0:1]+' g‘alaba qozondi!','Arqonni o‘z tomoniga tortib oldi.',oyArqon)}};
    const a=side(0),b=side(1),g=h('div','oy-teams');g.append(a.p,b.p);
    app.append(oyTitle(t),field,h('div','mute sm','To‘g‘ri javob arqonni 1 qadam tortadi, xato javob – 2 soniya kutish. 5 qadam – g‘alaba.'),g);
    a.ask();b.ask();
  });
}

// ===== 2. Baraban =====
const OY_SEC=[100,200,300,500,100,'×2',200,400,100,300,0,500];
const OY_ORANGE=['#ff9f1c','#f98e12','#f07f0e','#e5700d','#d9630d','#cc580e','#bf4f0f','#b04710','#a04012','#8f3a12','#7d3411','#6b2e10'];
function oyWheelSvg(){
  const n=OY_SEC.length,P=(r,a)=>{const x=(a-90)*Math.PI/180;return[(100+r*Math.cos(x)).toFixed(2),(100+r*Math.sin(x)).toFixed(2)]};
  let s='';OY_SEC.forEach((v,i)=>{const a=i*360/n,b=a+360/n,m=a+180/n,[x1,y1]=P(94,a),[x2,y2]=P(94,b),[tx,ty]=P(70,m);
    s+=`<path d="M100 100L${x1} ${y1}A94 94 0 0 1 ${x2} ${y2}Z" fill="${OY_ORANGE[i]}" stroke="#fff3d6" stroke-width="1"/>`+
      `<text x="${tx}" y="${ty}" transform="rotate(${m} ${tx} ${ty})" text-anchor="middle" dominant-baseline="middle" font-size="12" font-weight="800" fill="#fff">${v===0?'💥':v}</text>`});
  let d='';for(let i=0;i<24;i++){const[x,y]=P(97,i*15);d+=`<circle cx="${x}" cy="${y}" r="1.4" fill="#ffe8a3"/>`}
  return `<svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="100" fill="#5a2a0c"/><g class="oy-rot">${s}</g>${d}<circle cx="100" cy="100" r="17" fill="#5a2a0c" stroke="#ffd67a" stroke-width="3"/><path d="M92 1h16l-8 20z" fill="#fff" stroke="#5a2a0c" stroke-width="2"/></svg>`;
}
function oyBaraban(){
  let teams=2;
  oySetup('🎡 Baraban','oy-baraban',(c,seg)=>c.append(h('b',null,'Jamoalar'),seg([[2,'2'],[3,'3'],[4,'4']],teams,v=>teams=v)),t=>{
    oyScreen(oyBaraban);
    const next=oyDeck(t.q),score=Array(teams).fill(0),ROUNDS=teams*6;let turn=0,done=0,rot=0,busy=false;
    const bar=h('div','oy-bar'),info=h('div','oy-turn'),qbox=h('div');
    const img=n=>{const e=document.createElement('img');e.alt='';e.src=`img/oyin/${n}.jpg`;return e};
    const stage=h('div','oy-stage'),row=h('div','oy-wrow'),wh=h('button','oy-wheel',null,()=>spin());wh.setAttribute('aria-label','Barabanni aylantirish');wh.innerHTML=oyWheelSvg();
    row.append(img('h_l'),wh,img('h_r'));stage.append(img('h_top'),row,img('h_bot'));
    const btn=h('button','btn oy-spin','🎡 Aylantirish',()=>spin());
    const draw=()=>{bar.innerHTML='';score.forEach((v,i)=>{const x=h('div','oy-pl'+(i===turn?' on':''));x.style.setProperty('--t',OY_COL[i]);x.append(h('small',null,OY_NAME[i]),h('b',null,String(v)));bar.append(x)});
      info.textContent=`Navbat: ${OY_NAME[turn]} · ${done+1}/${ROUNDS}-aylanish`};
    const pass=()=>{done++;if(done>=ROUNDS){const top=Math.max(...score),w=score.map((v,i)=>v===top?OY_NAME[i]:null).filter(Boolean);draw();info.textContent='O‘yin tugadi';btn.disabled=true;oyWin(w.join(', ')+(w.length>1?' – durang!':' g‘olib!'),top+' ball',oyBaraban);return}
      turn=(turn+1)%teams;busy=false;btn.disabled=false;draw()};
    function spin(){
      if(busy||done>=ROUNDS)return;busy=true;btn.disabled=true;qbox.innerHTML='';
      const n=OY_SEC.length,i=Math.random()*n|0,want=(360-(i*360/n+180/n))%360;rot+=1440+((want-rot%360)+360)%360;
      wh.querySelector('.oy-rot').style.transform=`rotate(${rot}deg)`;
      oyLater(3700,()=>{
        const v=OY_SEC[i];
        if(v===0){score[turn]=0;toast('💥 Ball kuydi!');draw();oyLater(1200,pass);return}
        const pts=v==='×2'?Math.max(200,score[turn]):v,q=next(),card=h('div','card oy-card');
        card.append(h('span','oy-pts',v==='×2'?`×2 · +${pts}`:`${pts} ball`),h('div','oy-q',q[0]),oyOpts(q,(good,b,box,cor)=>{
          oyShow(box,cor);if(good)score[turn]+=pts;else b.classList.add('no');draw();
          card.append(h('button','btn','Davom etish ›',()=>{qbox.innerHTML='';pass();stage.scrollIntoView({behavior:'smooth'})}));}));
        qbox.append(card);card.scrollIntoView({behavior:'smooth',block:'nearest'});
      });
    }
    app.append(oyTitle(t),bar,info,stage,btn,qbox);draw();
  });
}

// ===== 3. Juftini top: 5×4 yopiq katak, bir xil so‘zlarni topish =====
function oyJuft(){
  oySetup('🧩 Juftini top','oy-juft',c=>c.append(h('div','mute sm','20 ta yopiq katak. Birinchi katakda «Xiva» chiqsa, ikkinchisida ham «Xiva» chiqishi kerak – shunda juft ochiq qoladi.')),t=>{
    oyScreen(oyJuft);
    const set=shuffle(t.w).slice(0,10),cards=shuffle(set.concat(set));
    let open=[],found=0,moves=0,sec=0;
    const st=h('div','oy-turn'),draw=()=>st.textContent=`✅ ${found}/${set.length} · 👆 ${moves} urinish · ⏱ ${sec} s`;
    const grid=h('div','oy-mem'),note=h('div','oy-note');
    cards.forEach(([w,hint],i)=>{
      const b=h('button',null,'?',()=>{
        if(open.length===2||b.classList.contains('up'))return;
        b.classList.add('up');b.textContent=w;b.classList.toggle('long',w.split(' ').some(x=>x.length>9));open.push({b,w,hint});
        if(open.length<2)return;
        moves++;const[x,y]=open;
        if(x.w===y.w){found++;[x.b,y.b].forEach(e=>e.classList.add('ok'));open=[];note.textContent=hint?`✅ ${w} – ${hint}`:`✅ ${w}`;
          if(found===set.length){clearInterval(timer);oyWin('Barcha juftlar topildi!',`${moves} urinish · ${sec} soniya`,oyJuft)}}
        else oyLater(900,()=>{[x.b,y.b].forEach(e=>{e.classList.remove('up');e.textContent='?'});open=[]});
        draw()});
      b.dataset.i=i;grid.append(b)});
    app.append(oyTitle(t),st,grid,note);draw();timer=setInterval(()=>{sec++;draw()},1000);
  });
}

// ===== 4. Ballik savollar =====
function oyBall(){
  let teams=2;
  oySetup('💎 Ballik savollar','oy-ball',(c,seg)=>c.append(h('b',null,'Jamoalar'),seg([[2,'2'],[3,'3'],[4,'4']],teams,v=>teams=v)),t=>{
    oyScreen(oyBall);
    const qs=shuffle(t.q),rows=[];
    for(let i=0;i<5&&i*5<qs.length;i++){const r=qs.slice(i*5,i*5+5);if(i&&r.length<5)break;rows.push(r.sort((a,b)=>a[0].length+a[1].length-b[0].length-b[1].length))}
    const score=Array(teams).fill(0);let turn=0,left=rows.reduce((a,r)=>a+r.length,0);
    const bar=h('div','oy-bar'),board=h('div','oy-board'),modal=h('div');
    const draw=()=>{bar.innerHTML='';score.forEach((v,i)=>{const x=h('div','oy-pl'+(i===turn?' on':''));x.style.setProperty('--t',OY_COL[i]);x.append(h('small',null,OY_NAME[i]),h('b',null,String(v)));bar.append(x)})};
    rows.forEach(r=>{
      const row=h('div','oy-cells');
      r.forEach((q,k)=>{const pts=(k+1)*100,b=h('button','oy-cell',String(pts),()=>{
        if(modal.childElementCount)return;b.disabled=true;
        const card=h('div','card oy-card');card.append(h('span','oy-pts',`${OY_NAME[turn]} · ${pts} ball`),h('div','oy-q',q[0]),oyOpts(q,(good,x,box,cor)=>{
          oyShow(box,cor);if(good)score[turn]+=pts;else x.classList.add('no');
          card.append(h('button','btn','Davom etish ›',()=>{modal.innerHTML='';modal.className='';turn=(turn+1)%teams;draw();
            if(!--left){const top=Math.max(...score),w=score.map((v,i)=>v===top?OY_NAME[i]:null).filter(Boolean);oyWin(w.join(', ')+(w.length>1?' – durang!':' g‘olib!'),top+' ball',oyBall)}}));}));
        modal.className='oy-modal';modal.append(card);
      });row.append(b)});
      board.append(row);
    });
    const pic=document.createElement('img');pic.className='oy-pic';pic.alt='Tarix davrlari';pic.src='img/oyin/tarix.jpg';
    app.append(oyTitle(t),bar,board,pic,modal);draw();
  });
}

// ===== Interfaol metodlar =====
const METODLAR=[
['🌳','Klaster','Yangi mavzuni boshlash yoki takrorlash',['Doska markaziga asosiy tushuncha yoziladi.','O‘quvchilar unga bog‘liq so‘zlarni aytadi, tarmoqlar chiziladi.','Tarmoqlar guruhlanib, xulosa qilinadi.'],'Markazda «Buyuk ipak yo‘li»: shaharlar, tovarlar, davlatlar, kashfiyotlar.'],
['⭕','Venn diagrammasi','Ikki voqea, davlat yoki shaxsni taqqoslash',['Kesishgan ikkita aylana chiziladi.','Har aylanaga o‘ziga xos jihatlar yoziladi.','Umumiy jihatlar kesishgan qismga yoziladi.'],'Buxoro amirligi va Xiva xonligi boshqaruvini taqqoslash.'],
['💡','Aqliy hujum','Muammoli savolga ko‘p yechim topish',['Savol beriladi, 3–5 daqiqa vaqt belgilanadi.','Barcha fikrlar tanqid qilinmasdan yoziladi.','Oxirida fikrlar saralanib, eng asoslisi tanlanadi.'],'«Nega qadimgi sivilizatsiyalar daryo bo‘ylarida paydo bo‘lgan?»'],
['📋','B/B/B jadvali','Bilaman – bilishni xohlayman – bilib oldim',['Darsdan oldin birinchi ikki ustun to‘ldiriladi.','Mavzu o‘rganiladi.','Uchinchi ustun to‘ldirilib, savollarga javob tekshiriladi.'],'«Amir Temur davlati» mavzusida.'],
['✏️','Insert','Matnni belgilar bilan o‘qish',['V – bilardim, + – yangi, − – boshqacha bilardim, ? – tushunarsiz.','O‘quvchi paragrafni belgilab o‘qiydi.','Belgilar bo‘yicha jadval tuziladi va «?» lar muhokama qilinadi.'],'Darslik paragrafini mustaqil o‘rganishda.'],
['🖐','Sinkveyn','Mavzuni 5 qatorda xulosalash',['1-qator: ot (mavzu).','2-qator: ikkita sifat; 3-qator: uchta fe’l.','4-qator: to‘rt so‘zli fikr; 5-qator: sinonim.'],'Sohibqiron / adolatli, jasur / birlashtirdi, qurdirdi, himoya qildi / Kuch – adolatdadir degan hukmdor / Sarkarda.'],
['🗣','FSMU','Fikrni asoslab aytish',['F – fikringizni bayon eting.','S – sababini ko‘rsating; M – misol keltiring.','U – fikringizni umumlashtiring.'],'«Buyuk geografik kashfiyotlar dunyo uchun foydali bo‘lganmi?»'],
['🧩','Zig-zag (arra)','Katta mavzuni guruhlarda o‘rgatish',['Sinf guruhlarga, mavzu qismlarga bo‘linadi.','Bir xil qismni olganlar «ekspert guruh»da o‘rganadi.','Har kim o‘z guruhiga qaytib, qismini o‘rgatadi.'],'Ikkinchi jahon urushi: sabablar, frontlar, O‘zbekiston hissasi, yakunlar.'],
['🎭','Rolli o‘yin','Tarixiy vaziyatni «yashab» ko‘rish',['Vaziyat va rollar taqsimlanadi.','O‘quvchilar manbalar asosida nutq tayyorlaydi.','Sahnadan so‘ng tarixiy haqiqat bilan solishtiriladi.'],'Elchilar qabuli: Ispaniya elchisi Klavixo Samarqandda.'],
['🐟','Baliq skeleti','Voqeaning sabab va oqibatlarini tahlil qilish',['«Bosh»ga muammo yoziladi.','Yuqori suyaklarga sabablar, pastkilariga dalillar yoziladi.','«Dum»ga xulosa chiqariladi.'],'«Nima uchun Xorazmshohlar davlati mo‘g‘ullarga qarshi tura olmadi?»'],
['⏳','Vaqt lentasi','Xronologik tasavvurni mustahkamlash',['Voqealar kartochkalarga yoziladi.','Guruhlar ularni lentaga tartib bilan joylaydi.','Har bir sana orasidagi bog‘liqlik tushuntiriladi.'],'XIV–XVI asrlar: Temuriylar davri voqealari.'],
['❓','Aqliy savollar (6 × W)','Manba bilan ishlash',['Kim? Nima? Qachon? Qayerda? Nega? Qanday? savollari beriladi.','Guruhlar manbadan javob topadi.','Manbaning ishonchliligi muhokama qilinadi.'],'«Temur tuzuklari»dan parcha.']];
function oyMetod(){
  oyScreen(ustozScreen);
  app.append(h('h2',null,'🧠 Interfaol metodlar'),h('div','sub','Tarix darslari uchun: qo‘llanish tartibi va namuna'));
  METODLAR.forEach(([ic,t,s,steps,ex])=>{
    const d=document.createElement('details');d.className='card oy-met';
    const sm=document.createElement('summary');sm.append(h('span','oy-ic',ic),h('b',null,t),h('small',null,s));
    const ol=document.createElement('ol');steps.forEach(x=>ol.append(h('li',null,x)));
    d.append(sm,ol,h('div','oy-ex','📌 Namuna: '+ex));app.append(d);
  });
}
