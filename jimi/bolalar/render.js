// node render.js <papka> [t1,t2,...] – kadrlar (parallel) yoki tanlangan vaqtlar
const {chromium}=require('playwright'),fs=require('fs'),D=__dirname,out=process.argv[2],only=process.argv[3],FPS=30,N=1200,W=+process.env.W||4;
fs.mkdirSync(out,{recursive:true});
const font=fs.readFileSync(D+'/font/baloo-2-latin-800-normal.woff2').toString('base64');
const html=`<style>@font-face{font-family:Baloo;src:url(data:font/woff2;base64,${font})}body{margin:0;overflow:hidden}svg{display:block}</style><div id=a></div><script>${fs.readFileSync(D+'/scene.js')}
${process.env.QISM&&process.env.QISM!='kim1'?fs.readFileSync(D+'/'+process.env.QISM+'.js'):''}</script>`;
(async()=>{const list=only?only.split(',').map(t=>[+t,'t'+t]):Array.from({length:N},(_,i)=>[i/FPS,'f'+String(i).padStart(4,'0')]);
 await Promise.all(Array.from({length:only?1:W},async(_,w)=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));
  await p.setContent(html);await p.evaluate(()=>document.fonts.load('800 40px Baloo'));
  for(let i=w;i<list.length;i+=only?1:W){await p.evaluate(t=>{a.innerHTML=frame(t)},list[i][0]);await p.screenshot({path:`${out}/${list[i][1]}.jpg`,type:'jpeg',quality:93})}
  await b.close()}))})();
