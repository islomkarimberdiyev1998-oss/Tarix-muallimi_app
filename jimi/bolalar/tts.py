"""QISM=kim2 python3 tts.py <papka> – qism.json dagi matnlar (edge-tts, Madina)."""
import asyncio,ssl,edge_tts,sys,os,json,edge_tts.communicate as c
L=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/qism.json'))[os.environ.get('QISM','kim1')]['matn']
try: c._SSL_CTX=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
except Exception as e: print(e)
async def one(s,k,t):
  p=f'{sys.argv[1]}/{k}.mp3'
  async with s:
    for _ in range(4):
      try:
        await edge_tts.Communicate(t,'uz-UZ-MadinaNeural',rate='+8%',pitch='+25Hz',proxy=os.environ.get('HTTPS_PROXY')).save(p+'.t');os.rename(p+'.t',p);return
      except Exception as e: print(k,str(e)[:60]);await asyncio.sleep(2)
  raise SystemExit('ovoz olinmadi '+k)
async def m():
  s=asyncio.Semaphore(5);await asyncio.gather(*[one(s,k,t) for k,t in L.items()])
asyncio.run(m())
