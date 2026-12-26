// node render.js items.json outdir  – har bir savol uchun 1080x1350 JPG
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const items=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),out=process.argv[3];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'mita.html'));await p.waitForTimeout(300);
for(const it of items){await p.evaluate(d=>fill(d),it);await p.waitForTimeout(150);await p.screenshot({path:path.join(out,it.file),type:'jpeg',quality:90})}
await b.close()})();
