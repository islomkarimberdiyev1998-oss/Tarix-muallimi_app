// node render.js <papka> [t,t...] – <papka>/lab.json (lab harakati) bo'yicha kadrlar, 25 kadr/s, 4 jarayon
const {chromium}=require('playwright'),fs=require('fs'),O=process.argv[2],only=process.argv[3],J=JSON.parse(fs.readFileSync(O+'/lab.json'));
const list=only?only.split(',').map(t=>[Math.round(t*25),'t'+t]):J.map((_,i)=>[i,'f'+String(i).padStart(5,'0')]),W=only?1:4;fs.mkdirSync(O+'/f',{recursive:true});
(async()=>{await Promise.all(Array.from({length:W},async(_,w)=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(e.message));
 await p.setContent(`<style>body{margin:0;overflow:hidden}svg{display:block}</style><div id=a></div><script>${fs.readFileSync(__dirname+'/bobo.js')}</script>`);
 for(let i=w;i<list.length;i+=W){const[k,n]=list[i];await p.evaluate(([t,m])=>{a.innerHTML=frame(t,m)},[k/25,J[k]]);await p.screenshot({path:`${O}/f/${n}.jpg`,type:'jpeg',quality:93})}
 await b.close()}))})();
