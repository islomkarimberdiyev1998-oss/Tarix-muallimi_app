"""W ichida: python3 ikki_ovoz.py → v1/v2.mp3 va .json (so'z vaqtlari), ikki.py uchun."""
import asyncio,ssl,os,json,edge_tts,edge_tts.communicate as c
c._SSL_CTX=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
async def one(k,t,r,p):
    w=[];f=open(k+'.mp3','wb')
    async for x in edge_tts.Communicate(t,'uz-UZ-SardorNeural',rate=r,pitch=p,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY')).stream():
        if x['type']=='audio':f.write(x['data'])
        else:w.append([x['offset']/1e7,x['duration']/1e7,x['text']])
    json.dump(w,open(k+'.json','w'),ensure_ascii=False);print(k,w)
async def m():await asyncio.gather(one('v1',"Tarix fani o‘qituvchisi har doim o‘z ustida ishlagan, kuchli bo‘lishi zarur!",'-6%','-6Hz'),one('v2',"Bu mahorat, sabr va kuch talab qiladi!",'-6%','+14Hz'))
asyncio.run(m())
