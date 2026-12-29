"""python3 musiqa.py <W> → <W>/a.wav: sokin torli musiqa (o'zimizniki), tabiat tovushlari, ovoz."""
import sys,os,json,wave,importlib,numpy as np
TALE=os.environ.get('ERTAK','zumrad');TM=importlib.import_module(TALE);SHOTS=TM.SHOTS;ZQ=TALE=='zumrad'
W=sys.argv[1];SR=44100;T=json.load(open(W+'/v/vaqt.json'));V=np.load(W+'/v/ovoz.npy').astype(np.float64);N=int(T['total']*SR);V=np.pad(V,(0,max(0,N-len(V))))[:N]
r=np.random.default_rng(8);mu=np.zeros(N);fx=np.zeros(N);f=lambda m:440*2**((m-69)/12);tt=lambda d:np.arange(int(d*SR))/SR
def add(b,t,x,g):
    i=int(t*SR)
    if 0<=i<N:x=x[:N-i];b[i:i+len(x)]+=x*g
def pluck(m,d=1.6):  # dutorga o'xshash tor (Karplus–Strong, additiv)
    t=tt(d);return sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*t)*np.exp(-t*(1.8+k*1.1))/k**1.25 for k in range(1,9))*np.minimum(1,t*400)
def pad(m,d):t=tt(d);return (np.sin(2*np.pi*f(m)*t)+.5*np.sin(2*np.pi*f(m)*1.003*t)+.25*np.sin(4*np.pi*f(m)*t))*np.sin(np.pi*np.minimum(1,t/d))**1.2
def flute(m,d):t=tt(d);v=1+.004*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f(m)*v)/SR;return (np.sin(ph)+.18*np.sin(2*ph)+.03*r.standard_normal(len(t)))*np.minimum(1,t*9)*np.minimum(1,(d-t)*6)
CH={'q':[(50,57,62,66),(47,54,59,62),(43,50,59,62),(45,52,57,61)],'m':[(50,57,62,65),(46,53,58,62),(48,55,60,64),(45,52,57,60)],'s':[(47,54,59,62),(43,50,55,59),(45,52,57,60),(47,54,59,62)]}
MEL={'q':[74,None,76,78,None,81,78,None,76,None,74,73,74,None,None,None],'m':[74,None,None,77,None,76,None,None,74,None,72,None,69,None,None,None],'s':[None]*16}
kay=lambda i:'m' if SHOTS[i][0]in('A3',) else 's' if SHOTS[i][0]=='B5' else 'm' if SHOTS[i][0]in('B2','B3','B4') else 'q'
if not ZQ:kay=TM.KAYF
CH['t']=CH['q'];MEL['t']=[86,None,85,86,88,None,86,85,83,None,81,83,85,None,81,None]
S=T['shots'];at=lambda t:max(j for j,s in enumerate(S) if s['start']<=t+1e-6);B=60/84;t=0;bar=0;cache={}
P=lambda m:cache.setdefault(m,pluck(m))
while t<T['total']-1:
    k=kay(at(t));c=CH[k][bar%4]
    if k=='t':
        for j in range(8):x=tt(.09);add(mu,t+j*B/2,np.sin(2*np.pi*(190-600*x)*x)*np.exp(-x*45),.22 if j%2==0 else .12)
    for n in c[:3]:add(mu,t,pad(n,4*B+.6),.05)
    for j,n in enumerate([0,2,1,3,2,1,3,2]):add(mu,t+j*B/2,P(c[n]+(12 if n>1 else 0)),.10 if j%4 else .14)
    if bar%4 in(0,1):
        for j in range(8):
            m=MEL[k][(bar%2)*8+j]
            if m:add(mu,t+j*B/2,flute(m,B*.95),.05)
    t+=4*B;bar+=1
def lp(x,n):return np.convolve(x,np.ones(n)/n,'same')
def chirp():
    x=[]
    for _ in range(r.integers(2,6)):d=.05+r.random()*.07;t=tt(d);a=2600+r.random()*2200;x+=[np.sin(2*np.pi*(a*t+(r.random()-.3)*9000*t*t))*np.sin(np.pi*t/d)**2,np.zeros(int(.04*SR))]
    return np.concatenate(x)
wind=lp(r.standard_normal(N),60)*(.6+.4*np.sin(2*np.pi*.07*np.arange(N)/SR));fx+=wind*.10
for i,s in enumerate(S):
    k,a,b=SHOTS[i][0],s['start'],s['end'];d=b-a;n=int(d*SR);env=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/SR/.5)
    if k in(('A3',) if ZQ else TM.TUN):
        q=np.arange(n)/SR;add(fx,a,np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*28*q)>0)*(np.sin(2*np.pi*1.1*q)>.1)*env,.018)
        t=tt(.5);h=np.sin(2*np.pi*390*t)*np.sin(np.pi*t/.5);add(fx,a+1,h,.06);add(fx,a+1.7,h,.05)
    elif k not in(('B4',) if ZQ else ('A5',)):
        for _ in range(int(d/1.9)):add(fx,a+r.random()*d,chirp(),.012+.022*r.random())
    if ZQ and k=='A5':
        w=r.standard_normal(n);w=lp(w,5)-lp(w,40);add(fx,a,w*env,.05)
        for _ in range(int(d*9)):add(fx,a+r.random()*d,r.standard_normal(int(.004*SR+r.random()*200))*1.,.05+.06*r.random())
    if (k=='A6' or (k=='B1' and i==17)) if ZQ else i in TM.SEHR:
        for j,m in enumerate((86,90,93,98)):add(fx,a+.3+j*.09,np.sin(2*np.pi*f(m)*tt(1.2))*np.exp(-tt(1.2)*4),.05)
if ZQ:
    # ilon chiqishi: «vish-sh» va sirli zarb
    i=next(j for j,s in enumerate(SHOTS) if s[0]=='B5' and 'Ichidan' in s[3][0][1]);a=S[i]['start'];x=tt(1.3);h=r.standard_normal(len(x));h=h-lp(h,6);add(fx,a-.75,h*np.sin(np.pi*np.minimum(1,x/1.3))**.7,.22)
    x=tt(1.5);add(fx,a-.8,np.sin(2*np.pi*(70*x+6*(1-np.exp(-x*9))))*np.exp(-x*3),.5)
else:
    for i,s in enumerate(S):   # arilar g'uvillashi
        if SHOTS[i][0] in getattr(TM,'ARI',()):
            d=s['end']-s['start'];q=tt(d);b_=sum(np.sin(2*np.pi*(h*q+3*np.sin(2*np.pi*(.7+.2*n)*q+n)))*(.6+.4*np.sin(2*np.pi*(1.1+.3*n)*q+n*2)) for n,h in enumerate((205,222,238,251)));add(fx,s['start'],np.tanh(b_)*np.clip(np.minimum(q,d-q)/.4,0,1),.045)
    def yog(t0,g=.3):x=tt(.16);add(fx,t0,(np.sin(2*np.pi*620*x)+.6*np.sin(2*np.pi*930*x)+.3*r.standard_normal(len(x)))*np.exp(-x*38),g)   # yog'och «taq»
    for i,s in enumerate(S):
        k=SHOTS[i][0]
        if k=='A4' and any(v=='b' for v,_ in SHOTS[i][3]):   # tanga jarangi
            for _ in range(46):x=tt(.35);g=3000+r.random()*2600;add(fx,s['seg'][0][2]+.2+r.random()*4.5,(np.sin(2*np.pi*g*x)+.5*np.sin(2*np.pi*g*1.52*x))*np.exp(-x*16),.012+.02*r.random())
        if k=='B3':
            t1=s['start']+.2 if 'havoga' in SHOTS[i][3][0][1] else s['end']-.6
            while t1<s['end']-.2:yog(t1,.13);yog(t1+.17,.10);t1+=.72
e=np.convolve(abs(V),np.ones(12000)/12000,'same') if N<1 else np.repeat(np.convolve(abs(V[:N//441*441]).reshape(-1,441).mean(1),np.ones(30)/30,'same'),441);e=np.pad(e,(0,N-len(e)),mode='edge');duck=1-.55*np.clip(e*9,0,1)
q=np.arange(N)/SR;fd=np.clip(q/.8,0,1)*np.clip((T['total']-q)/2,0,1);y=np.tanh((mu*1.15*duck+fx*(1-.35*np.clip(e*9,0,1)))*fd+V*.85);y=y/abs(y).max()*.94
w=wave.open(W+'/a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());print(round(N/SR,1),'s; musiqa/ovoz RMS',round(float((mu*duck).std()),3),round(float(V[e>.02].std()),3))
