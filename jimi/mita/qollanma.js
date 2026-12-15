// node qollanma.js items.json outdir – jadval-kartalarni JPG qiladi (kenglik 1080, balandlik mazmunga qarab)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const items=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),out=process.argv[3];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:4000}});
await p.goto('file://'+path.join(__dirname,'qollanma.html'));await p.waitForTimeout(300);
for(const it of items){await p.evaluate(d=>fill(d),it);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const h=await p.evaluate(()=>document.getElementById('card').getBoundingClientRect().height);
 await p.screenshot({path:path.join(out,it.file),type:'jpeg',quality:92,clip:{x:0,y:0,width:1080,height:Math.ceil(h)}})}
await b.close()})();
