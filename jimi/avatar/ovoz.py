"""python3 ovoz.py <papka> [ovoz.mp3] – matn (matn.txt) → ovoz.mp3 (edge-tts Sardor, qari ohang) yoki tayyor yozuv; lab.json, a.wav (ovoz + sokin musiqa)."""
import sys,os,json,asyncio,ssl,subprocess,wave,numpy as np
O=sys.argv[1];SR=44100;D=os.path.dirname(os.path.abspath(__file__));M=sys.argv[2] if len(sys.argv)>2 else O+'/ovoz.mp3'
if len(sys.argv)<3 and not os.path.exists(M):
    import edge_tts,edge_tts.communicate as c
    c._SSL_CTX=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
    asyncio.run(edge_tts.Communicate(open(D+'/matn.txt').read(),'uz-UZ-SardorNeural',rate='-10%',pitch='-22Hz',proxy=os.environ.get('HTTPS_PROXY')).save(M))
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
v=np.concatenate([np.zeros(int(.8*SR)),v/abs(v).max()*.9,np.zeros(int(1.2*SR))]);H=SR//25;n=len(v)//H;v=v[:n*H];X=v.reshape(n,H)
r=np.sqrt((X**2).mean(1));o=np.clip(r/np.percentile(r[r>.01],88),0,1)**.8;o[r<.012]=0
F=abs(np.fft.rfft(X*np.hanning(H),axis=1));f=np.fft.rfftfreq(H,1/SR);b=(f>250)&(f<4000);w=np.clip(((F[:,b]*f[b]).sum(1)/(F[:,b].sum(1)+1e-9)-700)/1300,0,1)
k=lambda x,q:np.convolve(x,np.array(q)/sum(q),'same');o=k(o,[1,3,1]);w=k(w,[1,2,2,1,1]);s=np.clip(k((r>.012)*1.,np.hanning(23))*1.3,0,1);g=k(np.clip(k(s,np.ones(30))*1.4,0,1),np.hanning(25))
json.dump([dict(o=round(float(a),3),w=round(float(q),3),s=round(float(c),3),g=round(float(e),3)) for a,q,c,e in zip(o,w,s,g)],open(O+'/lab.json','w'))
m=np.zeros(len(v)+3*SR);N=[57,60,64,69,64,60,55,59,62,67,62,59,53,57,60,65,60,57,52,56,59,64,59,56]
for i in range(int(len(v)/SR/.42)):  # dutorsimon sokin kuy
    t=np.arange(int(1.6*SR))/SR;q=440*2**((N[i%24]-69)/12);p=int(i*.42*SR);m[p:p+len(t)]+=sum(np.sin(2*np.pi*q*h*t)/h**1.5 for h in(1,2,3,4))*np.exp(-t*3.2)*min(1,(i+3)/8)
m=m[:len(v)]*.05;m*=np.clip((len(v)-np.arange(len(v)))/SR/1.2,0,1);y=np.clip(v+m*(1.5-.7*np.repeat(s,H)),-1,1)
with wave.open(O+'/a.wav','wb') as z:z.setnchannels(1);z.setsampwidth(2);z.setframerate(SR);z.writeframes((y*32767).astype('<i2').tobytes())
print(n/25,'s')
