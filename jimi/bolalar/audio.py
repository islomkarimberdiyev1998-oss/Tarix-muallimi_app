"""python3 audio.py <ovoz_papka> <chiqish.wav> – o'zimiz yozgan quvnoq musiqa + effektlar + ovoz (40 s)."""
import sys,os,json,subprocess,wave,numpy as np
C=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/qism.json'))[os.environ.get('QISM','kim1')]
A,O=sys.argv[1:3];SR=44100;N=40*SR;T0,RD,OUT,NR,AT,TK,TR=[C[k] for k in('T0','RD','OUT','n','javob','sanoq','ton')]
rng=np.random.default_rng(5+TR);mus=np.zeros(N);fx=np.zeros(N);vo=np.zeros(N)
def add(b,t,x,g=1):
    i=int(t*SR);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
tt=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def mar(m,d=.45):t=tt(d);q=f(m);return (np.sin(2*np.pi*q*t)+.35*np.sin(2*np.pi*4*q*t)*np.exp(-t*25))*np.exp(-t*9)
def plk(m,d=.35):t=tt(d);return sum(np.sin(2*np.pi*f(m)*k*t)/k**1.6 for k in range(1,6))*np.exp(-t*11)
def bas(m,d=.3):t=tt(d);return np.sin(2*np.pi*f(m)*t)*np.exp(-t*6)*np.minimum(1,t*200)
def kick():t=tt(.2);return np.sin(2*np.pi*(50*t+8*(1-np.exp(-t*30))))*np.exp(-t*16)
def shk():t=tt(.06);return np.diff(rng.standard_normal(len(t)+1))*np.exp(-t*60)
def clap():t=tt(.14);return rng.standard_normal(len(t))*np.exp(-t*32)
B=60/C['temp'];CH=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)]
ME=[[76,None,79,76,72,None,74,76],[72,None,76,72,69,None,72,None],[77,None,81,77,72,None,74,77],[79,79,77,74,71,None,74,None],
    [84,None,79,76,79,None,76,72],[76,72,None,69,72,None,76,None],[77,81,None,84,81,None,77,None],[79,None,83,86,84,None,None,None]]
ME=ME[C['kuy']:]+ME[:C['kuy']]
for bar in range(int(40/(4*B))+1):
    t=bar*4*B;c=[n+TR for n in CH[bar%4]]
    for b in range(4):
        add(mus,t+b*B,bas(c[0]-24 if b%2==0 else c[2]-24),.5)
        for n in c:add(mus,t+(b+.5)*B,plk(n),.09)
        add(mus,t+b*B,kick(),.4 if b%2==0 else .15)
        if b%2:add(mus,t+b*B,clap(),.07)
        for h in(0,.5):add(mus,t+(b+h)*B,shk(),.035)
    for i,m in enumerate(ME[bar%8]):
        if m:add(mus,t+i*B/2,mar(m+TR),.24)
def pop():t=tt(.16);return np.sin(2*np.pi*np.cumsum(300+900*t/.16)/SR)*np.exp(-t*14)
def tick(m):return mar(m,.3)
def whoosh():t=tt(.4);x=np.convolve(rng.standard_normal(len(t)),np.ones(14)/14,'same');return x*np.sin(np.pi*t/.4)**2
def boing():t=tt(.45);return np.sin(2*np.pi*np.cumsum(260+160*np.sin(2*np.pi*9*t)*np.exp(-t*5)+300*t)/SR)*np.exp(-t*6)
def rust():t=tt(.35);return np.diff(rng.standard_normal(len(t)+1))*np.sin(np.pi*t/.35)*(.5+.5*np.sin(2*np.pi*22*t))
def tada(d):
    for i,m in enumerate((72,76,79,84,88)):add(fx,d+i*.06,mar(m,.8),.28)
for c in[T0+i*RD for i in range(NR)]+[OUT]:add(fx,c-.2,whoosh(),.9)
for x in(.3,1.4,2.5,3.6):add(fx,x,rust(),.1)
def say(k,t):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'{A}/{k}.mp3','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(r,np.float32).astype(float);z=np.nonzero(abs(x)>.01)[0];x=x[z[0]:z[-1]+800];e=t+len(x)/SR
    print(k,round(t,2),'->',round(e,2));add(vo,t,x/abs(x).max(),.9);return e
assert say('intro',.15)<T0+.25
for k in range(NR):
    t=T0+k*RD;add(fx,t+.55,pop(),.4)
    e=say(f'q{k+1}',t+.25);assert e<t+AT,(k,e-t)
    for i,m in enumerate((72,74,76)):add(fx,t+TK[i],tick(m),.5)
    add(fx,t+AT,boing(),.35);tada(t+AT+.05);assert say(f'a{k+1}',t+AT+.1)<t+RD
tada(OUT+.1);assert say('outro',OUT+.2)<40
env=np.convolve(abs(vo),np.ones(8000)/8000,'same');duck=1-.62*np.clip(env*9,0,1)
fade=np.clip((40-np.arange(N)/SR)/.6,0,1)
x=np.tanh((mus*.55*duck+fx*.7*(1-.35*np.clip(env*9,0,1))+vo)*1.05)*fade;x=x/abs(x).max()*.93
w=wave.open(O,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
