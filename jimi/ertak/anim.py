"""Rasmli ertak dvigateli: kadr (panel) → jonli video. python3 anim.py <W> <chiqish.mp4|jpg papka> [t0 t1 | t,t,...]
Qatlamlar: fon (inpaint) + qahramonlar (isnet niqobi); shamol/bulut/nur/qush/suv/olov/ko'z qisish/lab."""
import sys,os,json,subprocess,importlib,numpy as np,cv2
from functools import lru_cache
TALE=os.environ.get('ERTAK','zumrad');TM=importlib.import_module(TALE);SHOTS=TM.SHOTS;ZQ=TALE=='zumrad'
cv2.setNumThreads(1)
W=sys.argv[1];OW,OH,F=1920,1080,25;PH,PW=1384,1696
pi=np.pi;sin,cos=np.sin,np.cos
GY,GX=np.mgrid[0:PH:4,0:PW:4].astype(np.float32)
def ell(cx,cy,rx,ry,soft=.35):
    r=np.sqrt(((GX-cx)/rx)**2+((GY-cy)/ry)**2);x=np.clip((1+soft-r)/(2*soft),0,1);return x*x*(3-2*x)
# harakat birliklari: R(ellips, pivot, burchak°, chastota Hz, faza, kind) ; M(ellips, ax, ay, f, faza, kind) ; Y(ellips, k, f, faza) – vertikal siqish (qanot)
R=lambda e,p,a,f,ph=0,k='sin':('R',e,p,a,f,ph,k)
M=lambda e,ax,ay,f,ph=0,k='sin':('M',e,(ax,ay),0,f,ph,k)
Y=lambda e,p,a,f,ph=0,k='sin':('Y',e,p,a,f,ph,k)
def wv(k,f,ph,t):
    s=sin(2*pi*f*t+ph)
    return abs(s) if k=='abs' else max(0,s)**2 if k=='pls' else s
NOD=lambda x,y,rx,ry,py,a=1.3,f=.28,ph=0:R((x,y,rx,ry),(x,py),a,f,ph)
P={
'A1':dict(sun=(1050,-120,.5),cloud=1,fg=[NOD(625,540,130,140,640,1.8),R((740,1060,170,240),(560,700),4.5,.7),M((560,900,190,330),4,0,.35)],
  bg=[NOD(985,510,90,90,590,1.6,.2),M((1300,800,190,90),0,-5,.25)],eyes=[(629,566,15,9),(680,576,12,9)],mouth={'z':(640,608,18,9,'c')},water=[[(850,905),(940,1090),(860,1110),(825,930)]],birds=2,leaf=(240,190,215)),
'A2':dict(sun=(780,300,.75),fg=[NOD(780,500,130,140,590,2),R((950,740,150,130),(760,700),5,.45),M((700,850,230,330),3,3,.3)],bg=[],eyes=[(756,502,18,11),(812,518,13,11)],mouth={'z':(765,556,14,9,'c')},birds=2,leaf=(60,150,120)),
'A3':dict(sun=(1050,520,.45),night=1,fg=[NOD(570,470,170,190,650,2.2,.3),R((330,980,200,140),(480,880),4,.4),R((830,1040,210,220),(760,850),2,.4,1)],bg=[],eyes=[(562,512,23,15),(649,506,18,15)],mouth={'z':(611,587,22,14,'o')},win=[(1337,678),(1452,680)],leaf=(120,110,70)),
'A4':dict(sun=(1130,60,.6),cloud=1,fg=[NOD(610,610,120,120,720,1.6,.25),R((1200,680,260,260),(1300,900),2.2,.3),M((640,850,200,200),0,3,.3)],bg=[],eyes=[(614,602,13,9),(660,600,12,9),(1185,539,14,8),(1136,552,14,8)],mouth={'k':(640,648,14,6,'c'),'z':(1175,586,14,9,'c')},birds=3,leaf=(70,170,120)),
'A5':dict(sun=(1290,120,1),cloud=1,fg=[NOD(1100,450,130,130,540,2),R((1210,790,170,110),(1130,740),4,.65),R((1290,560,110,90),(1160,660),3,.4),M((960,900,170,300),3,0,.35)],
  bg=[M((1380,390,110,100),0,16,.5),Y((1395,345,85,60),(0,410),.55,3.4),M((1530,680,110,90),0,14,.45,2),Y((1560,690,60,60),(0,720),.18,3,1),M((930,510,90,70),0,4,.9,0,'abs'),R((430,900,160,260),(440,960),1,.3)],
  eyes=[(1100,465,16,10),(1161,472,12,9)],mouth={'z':(1121,515,20,11,'o')},water=[[(80,920),(190,950),(270,1250),(170,1250)]],pool=(220,1235,190,55),fire=(1310,1130),steam=(1370,790),birds=2,leaf=(70,170,120)),
'A6':dict(sun=(1250,90,.6),cloud=1,fg=[NOD(560,520,200,220,730,1.8,.25),NOD(1150,520,180,210,700,2,.3,1.5),M((850,850,260,190),0,5,.3),M((835,480,110,100),0,15,.5),Y((800,450,60,70),(0,500),.5,3.2)],
  bg=[M((835,480,110,100),0,15,.5),M((1430,470,110,110),0,14,.45,2),Y((1410,430,90,75),(0,480),.5,3.1,1),M((1490,810,110,90),0,13,.5,1),Y((1530,790,60,70),(0,830),.25,3.5,2)],
  eyes=[(575,506,20,11),(650,513,17,12),(1160,548,25,16),(1072,555,20,14)],mouth={'k':(602,588,20,7,'c'),'z':(1130,622,22,10,'c')},glow=(840,740,230),birds=1,leaf=(70,170,120)),
'B1':dict(sun=(1000,-60,.6),cloud=1,fg=[NOD(590,460,130,140,560,2,.35),NOD(1245,410,120,130,520,3,.6),R((1060,640,150,100),(1220,570),5,.8),R((1520,930,110,130),(1430,870),9,.9),M((1290,750,260,420),6,-9,.9,0,'abs'),M((290,1090,230,170),4,-20,1.7,0,'abs'),R((160,1010,70,80),(180,1090),16,3.2),NOD(345,1010,90,80,1080,5,1.7),M((720,690,190,130),0,-5,.6)],
  bg=[],eyes=[(590,471,14,9),(638,466,12,8),(1200,405,12,9),(1242,403,12,9)],mouth={'d':(375,1050,24,16,'o')},glow=(1000,960,330),birds=2,leaf=(70,170,120)),
'B2':dict(sun=(860,260,.75),fg=[M((820,760,330,560),4,-11,1.1,0,'abs'),R((820,760,330,560),(820,1200),1.6,.55),NOD(850,420,130,140,560,2,.55,1),R((620,960,130,160),(670,830),6,.55,1),R((700,1150,90,90),(720,1060),9,.55),R((920,1160,90,90),(880,1060),9,.55,pi)],bg=[],eyes=[(835,465,18,11),(906,462,16,11)],mouth={'q':(870,522,16,9,'c')},birds=2,leaf=(60,150,120)),
'B3':dict(sun=(300,-60,.6),cloud=1,fg=[NOD(530,500,140,150,620,2.4,.5),R((680,670,130,110),(580,720),7,1.1),M((470,850,210,330),3,0,.5),NOD(1100,520,130,140,650,2.4,.22)],bg=[],eyes=[(522,523,15,11),(585,525,14,11),(1057,523,12,9),(1114,524,14,10)],mouth={'q':(549,581,22,15,'o')},birds=3,leaf=(70,170,120)),
'B4':dict(sun=(230,150,.85),fg=[NOD(910,560,130,140,670,2.4,.6),R((800,940,190,330),(850,1190),2,.6),M((1180,730,220,170),5,-6,.6,1),NOD(1295,430,130,140,540,2,.3),M((400,790,220,120),0,-6,.25)],
  bg=[M((640,390,110,110),10,16,.7),Y((620,350,90,60),(0,400),.6,4,0),M((820,310,90,90),-8,14,.8,2),Y((830,290,80,50),(0,325),.6,4.2,1),R((1000,370,60,130),(1000,280),3,.4)],eyes=[(901,596,18,11),(954,589,12,12),(1256,428,11,9),(1306,421,12,9)],mouth={'q':(930,642,20,14,'o'),'k':(1292,470,12,6,'c')},zzz=1),
'B5':dict(sun=(850,-60,.55),cloud=1,fg=[NOD(450,480,140,140,590,2.2,.45),M((400,600,260,260),3,3,.4),NOD(1180,430,100,110,520,3.5,1.1),R((1310,510,90,90),(1230,560),7,1.3),NOD(1395,540,100,100,620,3.5,1.2,1),M((1290,740,300,260),6,-6,1.2,0,'abs'),R((860,810,140,130),(870,960),7,.55),M((850,960,130,190),9,0,.55,1),M((1040,1080,160,140),7,5,.6,2),M((1400,1080,210,160),-8,-22,1.8,0,'abs'),R((1520,1000,70,80),(1500,1070),15,3.4),NOD(1300,1040,90,90,1100,5,1.8)],
  bg=[],eyes=[(446,492,13,8),(491,499,10,9),(1162,421,10,9),(1200,427,10,10),(1370,530,11,10),(1412,537,12,11)],mouth={'o':(447,545,20,12,'o'),'d':(1275,1065,22,18,'o')},birds=2,leaf=(70,170,120)),
'B6':dict(sun=(1210,110,1),cloud=1,fg=[NOD(460,430,130,150,560,1.8,.25),NOD(730,420,130,140,530,2,.25,1),NOD(620,560,110,110,650,2,.25,2),M((600,850,360,330),4,0,.2),R((1040,1000,130,110),(1100,1110),7,.4),M((1230,1130,300,120),7,4,.5,1)],
  bg=[NOD(1185,440,90,90,520,3,.3),NOD(1265,630,80,80,700,3,.35,1),NOD(1410,500,100,100,590,3,.3,2),R((1190,640,100,110),(1180,520),3,.5)],eyes=[],mouth={'z':(717,470,14,8,'c'),'q':(632,617,14,8,'c')},birds=3,leaf=(80,190,230)),
}
if not ZQ:P=TM.P
def noise1(x,s):  # silliq 1D shovqin
    i=np.floor(x);f=x-i;f=f*f*(3-2*f);h=lambda k:np.modf(np.abs(sin(k*127.1+s*31.7)*43758.55))[0];return h(i)*(1-f)+h(i+1)*f
rnd=lambda k,s=0:float(np.modf(abs(sin(k*91.3+s*17.9)*4758.545))[0])
@lru_cache(3)
def load(k):
    im=cv2.imread(f'{W}/p/{k}.png');m=cv2.imread(f'{W}/p/{k}_m.png',0).astype(np.float32)/255;m=np.clip((m-.25)/.5,0,1)
    m0=m
    if P[k].get('yaxlit'):m*=0  # niqob sifatsiz: butun kadr bitta qatlam
    for x0,y0,x1,y1 in P[k].get('tuzat',[]):  # rasmdagi ortiqcha dog'lar (1000 px o'lchamda; x0<0 – oq dog')
        oq=x0<0;x0,y0,x1,y1=[int(abs(v)*1.696) for v in(x0,y0,x1,y1)];q=im[y0-30:y1+30,x0-30:x1+30];z=np.zeros(q.shape[:2],np.uint8);g=(q.min(2)>120) if oq else q.max(2)<105;z[30:-30,30:-30]=g[30:-30,30:-30]*255;z=cv2.dilate(z,np.ones((13,13),np.uint8));q[:]=cv2.inpaint(q,z,7,cv2.INPAINT_TELEA);m[y0-30:y1+30,x0-30:x1+30][z>0]=float(oq)
    if ZQ and k=='B1':  # rasmdagi «Vov-vov!» yozuvi olib tashlanadi
        z=np.zeros((PH,PW),np.uint8);cv2.fillPoly(z,[np.array([(195,865),(420,828),(440,925),(205,965)])],255);roi=im[800:990,170:460];im[800:990,170:460]=cv2.inpaint(roi,z[800:990,170:460],7,cv2.INPAINT_TELEA);m[z>0]=0
    # ramka chetlari tashqariga chiqmasligi uchun ichki rasm chetga cho'ziladi
    x0,x1,y0,y1=44,1624,40,1282
    pad=lambda a:cv2.copyMakeBorder(a[y0:y1,x0:x1],y0,PH-y1,x0,PW-x1,cv2.BORDER_REFLECT)
    im,m,m0=pad(im),pad(m),pad(m0)
    sm=cv2.resize(im,(PW//4,PH//4),interpolation=cv2.INTER_AREA);d=cv2.dilate(cv2.resize(m,(PW//4,PH//4)),np.ones((7,7)));fill=cv2.inpaint(sm,(d>.08).astype(np.uint8)*255,5,cv2.INPAINT_TELEA)
    a=cv2.GaussianBlur(cv2.resize(d,(PW,PH)),(0,0),3)[...,None].clip(0,1);bg=(im*(1-a)+cv2.resize(fill,(PW,PH),interpolation=cv2.INTER_CUBIC)*a).astype(np.uint8)
    hs=cv2.cvtColor(sm,cv2.COLOR_BGR2HSV);H,S,V=[hs[...,i].astype(int) for i in range(3)];ch=cv2.resize(m0,(PW//4,PH//4))  # yaxlit kadrda ham qahramonlar barg/bulutdan ajraladi
    gr=((H>=24)&(H<=95)&(S>38)&(GY<620)).astype(np.float32)+.55*((H>=26)&(H<=90)&(S>60)&(GY>=620))
    if ZQ and k in('B4',):gr*=(GX<650)&(GY<620)
    if ZQ and k in('A4','A5','A6','B3'):gr*=~((H<30)&(GY<420)&(S>60))
    if ZQ and k=='A3':gr=((GY<430)&(S>25)).astype(np.float32)*.8+.5*((GX>1150)&(GY>950))
    if P[k].get('yashil',1)==0:gr*=0
    leaf=cv2.GaussianBlur(cv2.GaussianBlur(gr.astype(np.float32),(0,0),3)*(1-cv2.dilate(ch,np.ones((9,9)))),(0,0),4)
    sky=((sm[...,0].astype(int)>sm[...,2]+3)&(V>185)&(GY<470)&(S<110)).astype(np.float32)*(1-ch);sky=cv2.resize(cv2.GaussianBlur(sky,(0,0),1.6),(PW,PH))
    prim={l:[(p,ell(*p[1])) for p in (P[k]['bg']+P[k]['fg'] if P[k].get('yaxlit') and l=='bg' else P[k][l])] for l in('fg','bg')}
    return im,m,bg,leaf,sky,prim
def disp(prim,t,leaf=None,seed=0):
    dx=np.zeros_like(GX);dy=np.zeros_like(GX)
    if leaf is not None:
        g=.75+.45*sin(.55*t)+.25*sin(1.27*t+1);dx+=leaf*g*(5.5*sin(1.8*t+GX*.011+GY*.006)+2.4*sin(4.1*t+GX*.037+GY*.02)+1.3*sin(7.3*t+GX*.09-GY*.05));dy+=leaf*g*(2.2*sin(2.3*t+GX*.02)+1.1*sin(5.2*t+GY*.06))
    for (ty,e,p,a,f,ph,kd),w in prim:
        s=wv(kd,f,ph,t)
        if ty=='R':
            th=np.deg2rad(a*s);dx-=w*(-th*(GY-p[1]));dy-=w*(th*(GX-p[0]))
        elif ty=='M':dx-=w*p[0]*s;dy-=w*p[1]*s
        else:
            q=1+a*(s-.4)*.8;dy+=w*(GY-p[1])*(1/max(.45,q)-1)
    return dx,dy
def cloudspr():
    r=np.random.default_rng(3);out=[]
    for n in range(4):
        c=np.zeros((150,380),np.float32)
        for i in range(15):cv2.ellipse(c,(int(190+r.normal()*75),int(92-r.random()*42)),(int(26+r.random()*38),int(16+r.random()*22)),0,0,360,1,-1)
        wx=np.clip(np.minimum(np.arange(380),379-np.arange(380))/70,0,1);wy=np.clip(np.minimum(np.arange(150),149-np.arange(150))/35,0,1);wn=np.outer(wy*wy*(3-2*wy),wx*wx*(3-2*wx)).astype(np.float32)
        out.append(cv2.GaussianBlur(c,(0,0),9)*.72*wn)
    return out
CL=cloudspr()
def flow(img,poly,t,k=0):  # oqayotgan suv: poligon bo'ylab yorug' chiziqlar
    a=np.array(poly,np.float32);x0,y0=a.min(0).astype(int)-4;x1,y1=a.max(0).astype(int)+4;h,w=y1-y0,x1-x0
    m=np.zeros((h,w),np.float32);cv2.fillPoly(m,[(a-[x0,y0]).astype(np.int32)],1);m=cv2.GaussianBlur(m,(0,0),5)
    roi=img[y0:y1,x0:x1].astype(np.float32);b=(roi.min(2)>150)&(roi[...,0]>roi[...,2]-6);m*=cv2.GaussianBlur(b.astype(np.float32),(0,0),2)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=(xx-yy*.42);s=noise1(yy*.045-t*7+noise1(u*.16,4)*9,2)*noise1(u*.3,5)
    img[y0:y1,x0:x1]=np.clip(roi+(m*(s*150-28))[...,None],0,255)
def blink(img,e,c):
    x,y,rx,ry=e;X0,Y0=int(x-rx*2),int(y-ry*2);w,h=int(rx*4),int(ry*4);roi=img[Y0:Y0+h,X0:X0+w].astype(np.float32)
    sk=np.median(img[int(y+ry*1.35):int(y+ry*1.35)+6,int(x-rx*.5):int(x+rx*.5)].reshape(-1,3),0);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx-=x-X0;yy-=y-Y0
    r=(xx/(rx*1.18))**2+(yy/(ry*1.22))**2;a=np.clip((1.15-r)*4,0,1);lid=ry*(2.2*c-1.15);a=a*np.clip((lid-yy)/1.5+.5,0,1);roi=roi*(1-a[...,None])+sk*a[...,None]
    ly=lid*.45+ry*.35-(xx/rx)**2*ry*.45;l=np.clip(1.9-abs(yy-ly),0,1)*np.clip((1.05-abs(xx)/rx)*5,0,1)*(c>.4);img[Y0:Y0+h,X0:X0+w]=roi*(1-l[...,None])+np.array([22,26,40])*l[...,None]
def mouth(img,mm,a):
    x,y,rx,ry,k=mm;a=min(1,a);n=2.6;X0,Y0=int(x-rx*n),int(y-ry*n);w,h=int(rx*2*n),int(ry*2*n);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=xx-(x-X0);v=yy-(y-Y0);r=np.sqrt((u/(rx*1.7))**2+(v/(ry*2.2))**2);q=np.clip((1-r)*2.2,0,1);roi=img[Y0:Y0+h,X0:X0+w].copy()
    s=(1+.45*a) if k=='c' else (.82+.45*a);roi=cv2.remap(roi,xx,(yy+v*(1/s-1)*q).astype(np.float32),cv2.INTER_LINEAR)
    if k=='c' and a>.12:
        o=np.clip((1-((u/(rx*.72))**2+((v-ry*.15)/(ry*.62*a+.5))**2))*3,0,1)[...,None];roi=(roi*(1-o)+np.array([62,58,140])*o).astype(np.uint8)
    img[Y0:Y0+h,X0:X0+w]=roi
QY,QX=np.mgrid[0:OH//4,0:OW//4].astype(np.float32);QX=QX*4+1.5;QY=QY*4+1.5
def bird(o,x,y,s,t,d,col,i):
    f=sin(t*15+i*2)*(1 if sin(t*.9+i*1.7)>-.55 else .15);c=lambda pts:[np.round(np.array([(x+d*a*s,y+b*s) for a,b in pts])*16).astype(np.int32)]
    dk=tuple(int(v*.45) for v in col);W2=lambda q:[(-6,-3),(-16-q*2,-30*f*q-4),(-34,-46*f*q-2),(-16,-14*f*q+2),(8,2)]
    cv2.fillPoly(o,c(W2(.8)),dk,cv2.LINE_AA,4);cv2.fillPoly(o,c([(-24,2),(-46,-5),(-44,3),(-48,9),(-22,8)]),dk,cv2.LINE_AA,4)
    b=[(28*cos(a)-1,11*sin(a)+2) for a in np.linspace(0,2*pi,20)];cv2.fillPoly(o,c(b),col,cv2.LINE_AA,4);cv2.fillPoly(o,c([(20*cos(a)+3,6*sin(a)+6) for a in np.linspace(0,2*pi,16)]),(205,228,240),cv2.LINE_AA,4)
    cv2.fillPoly(o,c([(10*cos(a)+25,9.5*sin(a)-5) for a in np.linspace(0,2*pi,16)]),col,cv2.LINE_AA,4);cv2.fillPoly(o,c([(34,-7),(45,-3),(34,-1)]),(40,140,235),cv2.LINE_AA,4);cv2.fillPoly(o,c([(1.9*cos(a)+28,2.1*sin(a)-7) for a in np.linspace(0,2*pi,10)]),(25,20,20),cv2.LINE_AA,4)
    cv2.fillPoly(o,c(W2(1)),tuple(int(v*.72) for v in col),cv2.LINE_AA,4)
BC=[(190,140,70),(70,110,190),(110,150,95),(95,95,120)]
def shot(i,t,T,env):
    k,c0,c1,_,_=SHOTS[i];r=T['shots'][i];p=P[k];u=np.clip((t-r['start'])/(r['end']-r['start']),0,1);u=u*u*(3-2*u);im,m,bg,leaf,sky,prim=load(k)
    w=c0[2]+(c1[2]-c0[2])*u;w=min(w,1572);h=w*9/16;cx=np.clip(c0[0]+(c1[0]-c0[0])*u+3*sin(t*.4),50+w/2,1618-w/2);cy=np.clip(c0[1]+(c1[1]-c0[1])*u+2*sin(t*.53),46+h/2,1276-h/2);sc=OW/w;X0,Y0=cx-w/2,cy-h/2
    to=lambda x,y:((x-X0)*sc,(y-Y0)*sc)
    b=bg.copy();f=b if p.get('yaxlit') else im.copy()
    if p.get('cloud'):
        for n in range(4):
            sp=CL[n];sw,sh=sp.shape[1],sp.shape[0];x=int((n*520+t*(13+n*4)+i*90)%(PW+sw)-sw);y=35+n*62%190
            xa,xb=max(0,x),min(PW,x+sw)
            if xb-xa>8:
                a=(sp[:,xa-x:xb-x]*sky[y:y+sh,xa:xb])[...,None];q=b[y:y+sh,xa:xb];q[:]=q*(1-a)+np.array([252,253,255])*a
    for po in p.get('water',[]):
        for L in((b,) if f is b else (b,f)):flow(L,po,t)
    if 'pool' in p:
        x,y,rx,ry=map(int,p['pool'])
        for n in range(3):
            q=(t*.55+n/3)%1;ov=b[y-ry-8:y+ry+8,x-rx-8:x+rx+8];z=np.zeros(ov.shape[:2],np.float32);cv2.ellipse(z,(rx+8-15,ry+8),(int(rx*q)+4,int(ry*q)+2),0,0,360,1,3,cv2.LINE_AA);ov[:]=np.clip(ov+z[...,None]*110*(1-q),0,255)
    for n,e in enumerate(p['eyes']):
        g=(t+(n//2)*1.37+i*.6)%3.4;c=g/.09 if g<.09 else 1 if g<.15 else 1-(g-.15)/.1 if g<.25 else 0
        if c>0:blink(f,e,c)
    for v,a,bb in r['seg']:
        if v in p['mouth'] and a<=t<=bb:mouth(f,p['mouth'][v],env(t)*4.6)
    BX=np.float32(X0+QX/sc);BY=np.float32(Y0+QY/sc)
    def warp(L,D,al=None):
        dx,dy=[cv2.remap(np.float32(d),BX/4,BY/4,cv2.INTER_LINEAR) for d in D];mx=cv2.resize(BX+dx,(OW,OH));my=cv2.resize(BY+dy,(OW,OH));o=cv2.remap(L,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        return o if al is None else (o,cv2.remap(al,mx,my,cv2.INTER_LINEAR))
    o=warp(b,disp(prim['bg'],t,leaf))
    for n in range(p.get('birds',0)):
        per=9+n*3.1;q=((t+n*4.3+i*2.1)%per)/per;d=1 if n%2==0 else -1;x=-80+(PW+160)*(q if d>0 else 1-q);y=130+n*75+45*sin(q*7+n);X,Yv=to(x,y);z=sc*(.62-.1*n)
        if -120<X<OW+120 and -90<Yv<OH:bird(o,X,Yv,z,t,d,BC[(n+i)%4],n)
    fo,al=warp(f,disp(prim['fg'],t),m);al=al[...,None];o=(o*(1-al)+fo*al).astype(np.uint8)
    # barglar
    if 'leaf' in p:
        for n in range(11):
            per=6+rnd(n)*5;q=((t+rnd(n,1)*per)%per)/per;X=(rnd(n,int((t+rnd(n,1)*per)//per)+2)*1.3-.25+q*.28)*OW+40*sin(t*1.7+n);Yv=-40+q*(OH+80);an=t*(1.2+rnd(n,5))+n;s=11+rnd(n,3)*9;c=np.array(p['leaf'])*(.8+.4*rnd(n,4))
            pts=np.array([(s*cos(a),s*.42*sin(a)*cos(t*2+n)) for a in np.linspace(0,2*pi,14)])@np.array([[cos(an),sin(an)],[-sin(an),cos(an)]])+[X,Yv];cv2.fillPoly(o,[np.round(pts*16).astype(np.int32)],tuple(float(min(255,v)) for v in c),cv2.LINE_AA,4)
    if 'coins' in p:  # ko'zachadan otilayotgan tangalar
        x0,y0,x1,y1=p['coins']
        for n in range(26):
            q=(t*.75+rnd(n))%1;e=int(t*.75+rnd(n));X,Yv=to(x0+(x1-x0)*q-(rnd(n,e)-.25)*420*q,y0-(170+130*rnd(n,e+5))*4*q*(1-q)*.8+(y1-y0+90*rnd(n,e+7))*q);s=sc*15;w_=abs(cos(t*7+n*2))*.8+.2
            cv2.ellipse(o,(int(X*16),int(Yv*16)),(int(s*w_*16),int(s*16)),n*31,0,360,(20,110,190),-1,cv2.LINE_AA,4);cv2.ellipse(o,(int(X*16),int(Yv*16)),(int(s*w_*12.5),int(s*12.5)),n*31,0,360,(70,215,255),-1,cv2.LINE_AA,4)
    # yorug'lik (1/4 o'lcham, qo'shiluvchi)
    L=np.zeros((OH//4,OW//4,3),np.float32);sx,sy,I=p['sun'];SX,SY=to(sx,sy);ax,ay=QX-SX,QY-SY;D=np.sqrt(ax*ax+ay*ay)/sc;th=np.arctan2(ax,ay+1e-3)
    nt=p.get('night');col=np.array([255,150,130] if nt else [120,205,255],np.float32)/255
    ry=noise1(th*7+t*.13+20,1)*.6+noise1(th*17-t*.21+40,2)*.4;ry=np.clip((ry-.38)*2.4,0,1)*np.exp(-D/750)*np.clip(D/90,0,1);gl=np.exp(-(D/230)**2)*(.8+.12*sin(t*1.3));L+=((ry*95+gl*75)*I)[...,None]*col
    def gb(x,y,r,c,a):
        X,Yv=to(x,y);L[:]+=(a*np.exp(-((QX-X)**2+(QY-Yv)**2)/(r*sc)**2))[...,None]*np.array(c,np.float32)/255
    for x,y in p.get('win',[]):gb(x,y,75,(40,150,255),150*(.8+.2*noise1(np.float64(t*5+x),3)));gb(x,y,230,(30,110,220),45)
    if nt and not p.get('tinch'):
        for n in range(16):gb(100+rnd(n)*1450+60*sin(t*.5+n)+30*sin(t*1.3+n*2),500+rnd(n,1)*700+45*sin(t*.7+n*3),8,(90,240,220),230*max(0,sin(t*1.6+n*2.1))**2)
    if 'fire' in p:
        x,y=p['fire'];fl=.75+.35*noise1(np.float64(t*8),1);gb(x,y,150,(25,110,255),130*fl);gb(x,y-10*fl,60,(60,190,255),110*fl)
        for n in range(12):q=(t*(.5+rnd(n)*.4)+rnd(n,1))%1;gb(x+(rnd(n,2)-.5)*110+18*sin(t*4+n),y-20-q*260,5,(50,170,255),255*(1-q))
    if 'steam' in p:
        x,y=p['steam']
        for n in range(9):q=(t*.22+n/9)%1;gb(x+(rnd(n)-.5)*130+35*sin(t*.9+n*2+q*4),y-q*330,26+q*42,(255,255,255),30*sin(pi*q))
    if 'glow' in p:
        x,y,rr=p['glow'];gb(x,y,rr*.7,(90,200,255),48+26*sin(t*2.2))
    o=cv2.add(o,np.clip(cv2.resize(L,(OW,OH)),0,255).astype(np.uint8))
    if 'glow' in p:
        for n in range(14):
            q=(t*.8+rnd(n))%1;e=int(t*.8+rnd(n));X,Yv=to(x+(rnd(n,e)-.5)*rr*1.9,y+(rnd(n,e+9)-.6)*rr*1.2);s=sc*17*sin(pi*q);pts=np.array([((s if j%2==0 else s*.18)*cos(j*pi/4),(s if j%2==0 else s*.18)*sin(j*pi/4)) for j in range(8)])+[X,Yv];cv2.fillPoly(o,[np.round(pts*16).astype(np.int32)],(215,250,255),cv2.LINE_AA,4)
    return o
V=cv2.resize(np.clip(1.08-.32*(((QX/OW-.5)*1.5)**2+((QY/OH-.5)*1.5)**2)**1.3,.6,1),(OW,OH))
def main():
    T=json.load(open(f'{W}/v/vaqt.json'));E=np.array(T['env']+[0]*50);env=lambda t:float(E[int(t*F)]*.6+E[int(t*F)+1]*.4);X=.6
    def frame(t):
        i=max(j for j,s in enumerate(T['shots']) if s['start']<=t+1e-6);o=shot(i,t,T,env);d=t-T['shots'][i]['start']
        if i and d<X:a=d/X;o=cv2.addWeighted(o,a,shot(i-1,T['shots'][i-1]['end']+d,T,env),1-a,0)
        g=min(1,t/.8,(T['total']-t)/1.2);return cv2.multiply(o,cv2.merge([V*max(0,g)]*3),dtype=cv2.CV_8U)
    if len(sys.argv)==4:
        for x in sys.argv[3].split(','):cv2.imwrite(f'{sys.argv[2]}/{x}.jpg',frame(float(x)))
        return
    a,b=[int(float(x)*F) for x in sys.argv[3:5]];b=min(b,int(T['total']*F))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',sys.argv[2]],stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(frame(n/F).tobytes())
    p.stdin.close();p.wait()
main()
