import numpy as np, wave, sys
SR=44100; BPM=128; b=60/BPM; DUR=float(sys.argv[1]); DROP=float(sys.argv[2])  # DROP: "bepul" vaqti
N=int(SR*DUR); out=np.zeros((N,2))
rng=np.random.default_rng(3)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); 
    if i>=N: return
    s=sig[:N-i]*g; out[i:i+len(s),0]+=s*(1-pan); out[i:i+len(s),1]+=s*(1+pan)
def env(n,a=0.002,d=0.2):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; f=45+120*np.exp(-t*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.tanh(2.5*np.sin(ph)*np.exp(-t*7))*0.9
def snare():
    n=int(.25*SR); t=np.arange(n)/SR; no=rng.standard_normal(n)
    return (0.55*no*np.exp(-t*18)+0.35*np.sin(2*np.pi*190*t)*np.exp(-t*25))*0.6
def hat(o=False):
    n=int((.18 if o else .05)*SR); no=rng.standard_normal(n); no=np.diff(no,prepend=0)
    return no*np.exp(-np.arange(n)/SR*(12 if o else 60))*0.18
def saw(f,n):
    t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9))*0.5
def bass(f,dur):
    n=int(dur*SR); s=np.tanh(1.8*saw(f,n)); return s*env(n,0.005,dur*0.8)*0.45
def stab(fs,dur):
    n=int(dur*SR); s=sum(saw(f,n)+saw(f*1.006,n) for f in fs)/len(fs)
    return s*env(n,0.004,0.12)*0.32
# Am F C G (Am minor – shiddatli)
prog=[(55,[220,261.6,329.6]),(43.65,[174.6,220,261.6]),(65.4,[196,261.6,329.6]),(49,[196,246.9,293.7])]
bars=int(DUR/(4*b))+1
for bar in range(bars):
    t0=bar*4*b; root,ch=prog[bar%4]
    intro = t0 < 2*4*b
    near_drop = DROP-4*b <= t0 < DROP   # bepuldan oldingi takt – faqat riser
    for q in range(4):
        tq=t0+q*b
        if tq>=DUR: break
        if near_drop and tq>DROP-2*b: continue
        if not intro or q in (0,2): add(kick(),tq)
        if not intro and q in (1,3): add(snare(),tq,0)
        for e in range(2):
            add(hat(e==1 and q==3),tq+e*b/2,0.3*(1 if e else -1))
        if not intro:
            for e in range(2): add(bass(root*(2 if e else 1),b/2*0.9),tq+e*b/2)
        add(stab(ch,b*0.5),tq+b*0.5,-0.2 if q%2 else 0.2,1.0 if not intro else 0.6)
# riser + impact
n=int(4*b*SR); t=np.arange(n)/SR; no=rng.standard_normal(n)
riser=no*(t/t[-1])**2*0.25+np.sin(2*np.pi*np.cumsum(200+1800*(t/t[-1])**2)/SR)*(t/t[-1])**2*0.15
add(riser,DROP-4*b)
n=int(1.6*SR); t=np.arange(n)/SR
imp=(np.tanh(3*np.sin(2*np.pi*np.cumsum(30+90*np.exp(-t*8))/SR))*np.exp(-t*2.5)+rng.standard_normal(n)*np.exp(-t*6)*0.4)*0.9
add(imp,DROP)
# oxirida fade
fl=int(2*SR); out[-fl:]*=np.linspace(1,0,fl)[:,None]
out/=np.max(np.abs(out))*1.05
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
