"""python3 ikki.py W [t,t..] – ikkiga bo'lingan 9:16 video. W: a.png (kesilgan surat), b.jpg (3D avatar), v1/v2.mp3 + .json (so'z vaqtlari).
Chap – surat (o'zgartirilmaydi), o'ng – multfilm avatar (lab, ko'z, bosh, qo'l harakati)."""
import sys,json,subprocess,wave,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W=sys.argv[1];FPS=25;SR=44100;T1,T2,END=.8,6.7,11.6
F=lambda s,b='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',s)
sm=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
# ---- ovoz
dec=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
vo=np.zeros(int(END*SR))
for p,t in(('v1',T1),('v2',T2)):
    x=dec(f'{W}/{p}.mp3');i=int(t*SR);vo[i:i+len(x)]+=x/abs(x).max()*.9
WD=[(o+t,d,w,k) for k,(p,t) in enumerate((('v1',T1),('v2',T2))) for o,d,w in json.load(open(f'{W}/{p}.json'))]
H=SR//FPS;NF=int(END*FPS);r=np.sqrt((vo[:NF*H].reshape(NF,H)**2).mean(1));am=np.convolve(np.clip(r/np.percentile(r[r>.01],88),0,1)**.8*(r>.012),[.2,.6,.2],'same')
def musiqa():
    m=np.zeros(len(vo)+3*SR);C=[(50,57,62,65),(46,53,58,62),(53,60,65,69),(48,55,60,64)]
    for b in range(5):
        t0=b*2.4
        for n in C[b%4]:
            t=np.arange(int(3*SR))/SR;q=440*2**((n-69)/12);x=sum(np.sin(2*np.pi*q*h*t)/h**2 for h in(1,2,3))*np.minimum(t/.5,1)*np.clip((3-t)/.8,0,1);i=int(t0*SR);m[i:i+len(x)]+=x*.05
        for j in range(8):
            t=np.arange(int(.9*SR))/SR;q=440*2**((C[b%4][(j*3)%4]+12-69)/12);i=int((t0+j*.3)*SR);m[i:i+len(t)]+=np.sin(2*np.pi*q*t)*np.exp(-t*6)*.07
            if j%4==0:t=np.arange(int(.3*SR))/SR;m[i:i+len(t)]+=np.sin(2*np.pi*(48*t+6*(1-np.exp(-t*30))))*np.exp(-t*11)*.22
    m=m[:len(vo)];e=np.repeat(np.convolve(am>.05,np.ones(15)/15,'same'),H);e=np.pad(e,(0,len(m)-len(e)));return m*(1-.55*e)*np.clip((END-np.arange(len(m))/SR)/1.2,0,1)
# ---- 3D avatar
S=3;b0=cv2.imread(W+'/b.jpg')
pg=np.zeros(b0.shape[:2],np.uint8);cv2.fillPoly(pg,[np.array([(10,275),(328,290),(328,400),(300,410),(283,426),(230,452),(192,488),(172,540),(148,600),(10,612)])],255)
g=b0.astype(int);br=(g.min(2)-cv2.medianBlur(b0,31).astype(int).min(2))>9
b0=cv2.inpaint(b0,cv2.dilate((br&(pg>0)).astype(np.uint8)*255,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA)
B=cv2.resize(b0,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
im=Image.new('L',(200*S,130*S),0);d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf',46*S);d.text((8*S,6*S),'Tarix',font=f,fill=215);d.line([(8*S,68*S),(128*S,72*S)],fill=190,width=2*S)
tx=np.array(im)/255*(.72+.28*cv2.resize(np.random.default_rng(3).random((130,200)),im.size));tx=cv2.GaussianBlur(tx,(0,0),1.1)[...,None]*.85
y,x=290*S,182*S;R_=B[y:y+130*S,x:x+200*S];mk=(cv2.resize(pg,None,fx=S,fy=S)[y:y+130*S,x:x+200*S]>0)[...,None];R_[:]=(R_*(1-tx*mk)+np.array([222,236,232])*tx*mk).astype(np.uint8)
hh,ww=B.shape[:2];X0,Y0,X1,Y1=335,235,540,425
gy,gx=np.mgrid[Y0*S:Y1*S,X0*S:X1*S].astype(np.float32)/S
lip=348.8+4.4*np.clip(1-((gx-440)/40)**2,0,1)+(gx-440)*.014
cu=np.sqrt(np.clip(1-((gx-438.5)/27)**2,0,1))**1.25
def yuz(o,bl):
    H_=15*o;h=H_*cu;j=H_*np.exp(-((gx-438)/52)**2)*.9;dy=gy-lip;hx=np.where(cu>0,np.maximum(h,j*(1-cu)*.6),j*.6)
    fl=1-sm(dy/68);my=np.where(dy>0,gy-hx*fl,gy);mx=gx.copy()
    E=[]
    for cx,cy,rx,up,dn in((401.5,280.5,17,8.5,6.5),(481,284,17,8.5,6.5)):
        q=np.clip(1-((gx-cx)/rx)**2,0,1);top=cy-up*np.sqrt(q)-1;bot=cy+dn*np.sqrt(q);cl=top+(bot-top)*bl;in_=(q>0)&(gy>=top)&(gy<cl)
        if bl>.02:my=np.where(in_,top-1.2-(gy-top)*.25,my);E.append((q>0)*np.exp(-((gy-cl)/1.1)**2)*min(1,bl*1.5)*np.sqrt(q))
    out=cv2.remap(B,((mx-0)*S).astype(np.float32),(my*S).astype(np.float32),cv2.INTER_CUBIC).astype(np.float32)
    for e in E:out=out*(1-.8*e[...,None])+np.array([25,32,48])*.8*e[...,None]
    if H_>.6:
        a=np.clip(np.minimum(dy,h-dy)*S*.8+.5,0,1)*(cu>0);v=np.clip(dy/np.maximum(h,.1),0,1)[...,None]
        c=np.array([34,22,62])*(1-v)+np.array([52,40,112])*v
        t=np.clip((np.clip(H_-4,0,9)*.42*cu-dy)*S*.45+.5,0,1)*np.clip((cu-.45)*3,0,1);c=c*(1-t[...,None])+np.array([172,186,200])*t[...,None]*(.7+.3*cu[...,None])
        z=np.clip((dy-h*.66)*S*.3,0,1)*np.clip((cu-.5)*3,0,1);c=c*(1-.7*z[...,None])+np.array([92,92,190])*.7*z[...,None]
        out=out*(1-a[...,None])+c*a[...,None]
    return np.clip(out,0,255).astype(np.uint8)
OW,OH=864,1152;K=1.25;ay,ax=np.mgrid[0:int(OH*K),0:int(OW*K)].astype(np.float32)/K
hd=sm(1.55-np.sqrt(((ax-432)/125)**2+((ay-285)/150)**2)) ;qh=sm(2-np.sqrt(((ax-450)/140)**2+((ay-675)/95)**2))
def avatar(t,o,act):
    bl=max([np.clip(1-abs(t-q)/.1,0,1) for q in(1.6,4.1,6.35,8.9,11.1)]);A=B.copy();A[Y0*S:Y1*S,X0*S:X1*S]=yuz(o,bl)
    a=np.radians(.9*np.sin(t*1.1)+1.3*act*np.sin(t*3.2))*hd;q=np.radians(1.5*act*np.sin(t*3.6)+.5*np.sin(t*1.3))*qh
    mx=ax+(ay-430)*a+(ay-760)*q-(1.5*np.sin(t*.8))*hd;my=ay-(ax-432)*a-(ax-270)*q+2.2*act*np.sin(t*4.9)*hd+.8*np.sin(t*1.6)*sm((900-ay)/500)
    return cv2.remap(A,(mx*S).astype(np.float32),(my*S).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# ---- surat (faqat yaqinlashadi) va mavhum fon
P0=cv2.imread(W+'/a.png',-1);al=P0[...,3:]/255.;P0=np.dstack([P0[...,:3]*al,al*255]).astype(np.float32)
AA=cv2.resize(P0,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC);m=cv2.GaussianBlur(cv2.erode(AA[...,3],np.ones((5,5))),(0,0),1.6).clip(0,255)/255;AA=np.dstack([AA[...,:3]/np.maximum(AA[...,3:]/255,.02),m]).clip(0,255).astype(np.float32)
PH,PW=1240,1080;yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32)
def chap(t):
    r=np.sqrt(((xx-540)/520)**2+((yy-420)/760)**2);v=np.clip(1-r,0,1)[...,None]**1.2;bg=np.array([58,30,16])*(1-v)+np.array([196,128,62])*v
    th=np.arctan2(yy-420,xx-540);bg+=(7*(np.sin(th*14+t*.25)>0)*np.clip(r,0,1))[...,None]
    z=(1.52+.05*sm(t/END))/2.4;M=np.float32([[z,0,540-247*z*2.4],[0,z,1240-835*2.4*z+105]]);a=cv2.warpAffine(AA,M,(PW,PH),flags=cv2.INTER_AREA);k=a[...,3:]
    sh=cv2.GaussianBlur(k,(0,0),28)[...,None]*.35;bg=bg*(1-sh);return (bg*(1-k)+a[...,:3]*k).clip(0,255).astype(np.uint8)
# ---- yig'ish
bgc=np.zeros((1920,1080,3),np.float32);bgc[:]=np.linspace(0,1,1920)[:,None,None]*np.array([20,14,8])+np.array([44,24,14])
PY=250
def pil(a):return Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
G=(247,198,90)
def kadr(n):
    t=n/FPS;o=float(am[n]);k1=sm((t-T1+.4)/.4)*(1-sm((t-T2+.5)/.45));k2=sm((t-T2+.5)/.45)*(1-sm((t-10.1)/.5));X=int(540+90*k1-90*k2)
    L_=chap(t);R=avatar(t,o*(t>T2-.1),k2);im=bgc.copy()
    def pan(src,cx,x0,x1,dim):
        w=x1-x0;s=src[0:PH,int(cx-w/2):int(cx-w/2)+w].astype(np.float32);g=s.mean(2,keepdims=True);im[PY:PY+PH,x0:x1]=s*(1-.55*dim)+g*.13*dim
    pan(L_,540,0,X,k2);pan(R,415*K,X,1080,k1)
    im[PY:PY+PH,X-4:X+4]=(90,198,247);im[PY-5:PY]=im[PY+PH:PY+PH+5]=(90,198,247)
    p=pil(im.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(p)
    d.text((540,98),'TARIX FANI O‘QITUVCHISI',font=F(66),fill=G,anchor='mm');d.text((540,180),'doim o‘z ustida ishlaydi',font=F(46,'SemiBold'),fill='white',anchor='mm')
    for k,c in((k1,X/2),(k2,(X+1080)/2)):   # ovoz to'lqini
        if k>.05:
            d.rounded_rectangle((c-120,PY+PH-118,c+120,PY+PH-34),42,fill=(24,16,12),outline=G,width=4)
            for i in range(9):h=6+30*o*abs(np.sin(t*9+i*1.7))+2;d.rounded_rectangle((c-86+i*20,PY+PH-76-h,c-76+i*20,PY+PH-76+h),5,fill=G)
    # subtitr
    lines=[[('Tarix','fani'),('o‘qituvchisi',)],[('har','doim','o‘z'),('ustida','ishlagan,')],[('kuchli','bo‘lishi'),('zarur!',)],[('Bu','mahorat,'),('sabr','va','kuch')],[('talab','qiladi!',)]]
    if t<10.15:
        i=0;cur=None
        for L in lines:
            c=sum(map(len,L));q=WD[i:i+c]
            if q[0][0]-.15<=t or i==0 and t>T1-.2:cur=(L,q)
            i+=c
        if cur:
            L,q=cur;j=0
            for li,row in enumerate(L):
                f=F(86);ws=[f.getlength(w) for w in row];sp=24;x=540-(sum(ws)+sp*(len(row)-1))/2;y=1625+li*110-(55 if len(L)==1 else 0)*-1
                for w,wl in zip(row,ws):
                    on=q[j][0]<=t;d.text((x,y),w,font=f,fill=(G if on and (j+1>=len(q) or t<q[j+1][0]) else 'white') if on else (150,140,135),anchor='lm',stroke_width=6,stroke_fill=(20,12,10));x+=wl+sp;j+=1
    else:
        for i,w in enumerate(('MAHORAT','SABR','KUCH')):
            e=sm((t-10.2-i*.15)/.25)
            if e>0:
                x=(250,595,885)[i];wd=(180,125,125)[i]*e;d.rounded_rectangle((x-wd,1610,x+wd,1730),60,fill=G)
                if e>.8:d.text((x,1670),w,font=F(60),fill=(40,22,14),anchor='mm')
        d.text((540,1815),'@tarix_muallimi',font=F(48,'SemiBold'),fill='white',anchor='mm')
    return p
if len(sys.argv)>3:   # yuz yaqindan
    fs=[cv2.resize(yuz(float(q),float(sys.argv[3])),(540,500)) for q in sys.argv[2].split(',')];cv2.imwrite(W+'/y.jpg',np.hstack(fs));sys.exit()
if len(sys.argv)>2:
    fs=[kadr(int(float(q)*FPS)).resize((540,960)) for q in sys.argv[2].split(',')];o=Image.new('RGB',(540*len(fs),960));[o.paste(f,(540*i,0)) for i,f in enumerate(fs)];o.save(W+'/s.jpg');sys.exit()
from multiprocessing import Pool
cv2.setNumThreads(1);y=np.clip(vo+musiqa(),-1,1)
with wave.open(W+'/a.wav','wb') as z:z.setnchannels(1);z.setsampwidth(2);z.setframerate(SR);z.writeframes((y*32767).astype('<i2').tobytes())
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i',W+'/a.wav','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',W+'/out.mp4'],stdin=subprocess.PIPE)
def one(n):return kadr(n).tobytes()
with Pool(4) as P:
    for b_ in P.imap(one,range(NF),4):p.stdin.write(b_)
p.stdin.close();sys.exit(p.wait())
