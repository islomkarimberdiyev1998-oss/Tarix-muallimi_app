"""python3 ovoz.py <papka> → s<shot>_<seg>.mp3 va vaqt.json (vaqtinchalik sun'iy ovoz)."""
import asyncio,ssl,edge_tts,sys,os,subprocess,json,numpy as np,edge_tts.communicate as c
import importlib;_m=importlib.import_module(os.environ.get('ERTAK','zumrad'));SHOTS,VOX=_m.SHOTS,_m.VOX
c._SSL_CTX=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt');O=sys.argv[1];os.makedirs(O,exist_ok=True);SR=44100
async def one(sem,p,v,t):
    async with sem:
        for a in range(4):
            try:
                if not os.path.exists(p):await edge_tts.Communicate(t,'uz-UZ-MadinaNeural',rate=VOX[v][0],pitch=VOX[v][1],proxy=os.environ.get('HTTPS_PROXY')).save(p+'.t');os.rename(p+'.t',p)
                return
            except Exception as e:print(p,e);await asyncio.sleep(2)
        raise SystemExit('ovoz olinmadi '+p)
async def m():
    s=asyncio.Semaphore(6);await asyncio.gather(*[one(s,f'{O}/s{i:02d}_{j}.mp3',v,t) for i,h in enumerate(SHOTS) for j,(v,t) in enumerate(h[3])])
asyncio.run(m())
def load(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32);z=np.nonzero(abs(x)>.008)[0];return x[max(0,z[0]-400):z[-1]+2500]
t=0;R=[];A=[]
for i,h in enumerate(SHOTS):
    s=t;t+=.45;g=[]
    for j,(v,_) in enumerate(h[3]):
        x=load(f'{O}/s{i:02d}_{j}.mp3');x=x/abs(x).max();A.append((t,x));g.append((v,t,t+len(x)/SR));t+=len(x)/SR+.28
    t+=h[4]-.28+.25;R.append(dict(start=s,end=t,seg=g))
V=np.zeros(int(t*SR)+1,np.float32)
for s,x in A:k=int(s*SR);V[k:k+len(x)]+=x
np.save(f'{O}/ovoz.npy',V);F=25
e=[float(np.sqrt((V[int(i*SR/F):int((i+1)*SR/F)]**2).mean()+1e-9)) for i in range(int(t*F))]
json.dump(dict(total=t,shots=R,env=e),open(f'{O}/vaqt.json','w'));print('jami',round(t,1),'s',[round(r['end']-r['start'],1) for r in R])
