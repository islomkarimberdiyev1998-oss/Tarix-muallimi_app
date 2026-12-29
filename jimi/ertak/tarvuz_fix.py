import cv2,numpy as np
Z=1.584;pt=lambda l:np.round((np.array(l,float)*Z+[42,38])*16).astype(np.int32)
def bez(p,n=14):  # silliq egri (Catmull-Rom)
    p=np.array(p,float);q=np.vstack([p[0],p,p[-1]]);o=[]
    for i in range(1,len(q)-2):
        for u in np.linspace(0,1,n,endpoint=False):a,b,c,d=q[i-1:i+3];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(o+[p[-1]])
fil=lambda a,p,c:cv2.fillPoly(a,[pt(p)],c,cv2.LINE_AA,4);lin=lambda a,p,w=2,c=(28,24,30),cl=False:cv2.polylines(a,[pt(p)],cl,c,w,cv2.LINE_AA,4)
def toz(a,p,sm=9,m=None):  # joyni atrofdagi rang bilan to'ldirish
    if m is None:m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[pt(p)],255,8,4)
    s=cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);ms=(cv2.resize(m,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_AREA)>0).astype(np.uint8)*255;ms=cv2.dilate(ms,np.ones((3,3),np.uint8))
    f=cv2.inpaint(s,ms,6,cv2.INPAINT_TELEA);g=cv2.GaussianBlur(f,(0,0),2);f=np.where(ms[...,None]>0,g,f);f=cv2.resize(f.astype(np.uint8),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC);w=cv2.GaussianBlur(m,(0,0),1.5)[...,None]/255.;a[:]=(a*(1-w)+f*w).astype(np.uint8)
def rd(k):return cv2.imread(f'p0/{k}.png')
a=rd('T4')  # laylak: ortiqcha bosh o'rniga osmon, bitta toza bosh, bo'yin va tumshuq
SK=a[int(38+120*Z),int(42+470*Z)].tolist();SK2=a[int(38+190*Z),int(42+565*Z)].tolist()
P4=[(466,178),(455,128),(610,122),(610,206),(560,209),(530,216),(505,214)]
m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[pt(P4)],255,8,4);yy=np.arange(a.shape[0]);c=np.clip((yy-(38+120*Z))/(70*Z),0,1)[:,None,None];sk=np.array(SK)*(1-c)+np.array(SK2)*c;w=cv2.GaussianBlur(m,(0,0),5)[...,None]/255;a[:]=(a*(1-w)+sk*w).astype(np.uint8)
W=(252,253,254);SH=(214,222,232)
fil(a,bez([(462,180),(480,198),(510,212),(545,214),(575,209),(560,250),(520,280),(490,262),(462,262),(440,240),(445,215)]),W)
lin(a,bez([(462,180),(478,197),(508,211),(545,214),(580,208)]))
n=bez([(436,214),(462,208),(492,214),(530,222),(560,240),(556,262),(520,286),(498,274),(474,264),(440,262)]);fil(a,n,W);fil(a,bez([(446,262),(474,258),(505,268),(528,284),(512,282),(474,270)]),SH)
lin(a,bez([(446,207),(470,206),(496,213),(526,221)]));lin(a,bez([(448,264),(474,266),(498,275),(520,289)]))
E=lambda x,y,rx,ry:[(x+rx*np.cos(q),y+ry*np.sin(q)) for q in np.linspace(0,2*np.pi,50)]
fil(a,E(438,234,35,31),W);lin(a,[(438+35*np.cos(q),234+31*np.sin(q)) for q in np.linspace(np.pi*.62,np.pi*1.82,40)])
B=[(414,215),(404,222),(299,305),(306,306),(411,257),(424,252)];fil(a,B,(40,70,226));fil(a,[(410,243),(301,305),(411,256),(422,251)],(30,48,186));lin(a,B[:5],2);lin(a,[(412,238),(330,287)],2);fil(a,E(414,234,10,20),W)
fil(a,E(431,227,7.5,9),(20,18,20));fil(a,E(429,224,2.6,3),(255,255,255));fil(a,E(441,246,9,5),(205,205,255))
h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[pt([(728,205),(830,205),(830,285),(775,280),(728,262)])],255,8,4)
r=((h[...,0]<28)|(h[...,0]>150))&((h[...,1]>28)|(h[...,2]<170))|(h[...,2]<130);toz(a,None,m=cv2.dilate((r&(m>0)).astype(np.uint8)*255,np.ones((11,11),np.uint8))&m)
cv2.imwrite('p/T4.png',a)
px=lambda a,x,y:np.median(a[int(38+y*Z)-4:int(38+y*Z)+5,int(42+x*Z)-4:int(42+x*Z)+5].reshape(-1,3),0)
def boya(a,p,c0,c1,y0,y1,sm):
    m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[pt(p)],255,8,4);c=np.clip((np.arange(a.shape[0])-(38+y0*Z))/((y1-y0)*Z),0,1)[:,None,None];f=np.array(c0)*(1-c)+np.array(c1)*c;w=cv2.GaussianBlur(m,(0,0),sm)[...,None]/255;a[:]=(a*(1-w)+f*w).astype(np.uint8)
a=rd('T5')
boya(a,[(380,130),(470,104),(512,126),(530,160),(570,182),(615,212),(655,240),(655,272),(618,302),(590,304),(568,262),(575,228),(540,218),(500,225),(484,240),(478,225),(455,190),(424,166),(388,163)],px(a,540,125),px(a,565,300),125,300,2.5)
lin(a,bez([(383,164),(420,166),(452,189),(470,222),(478,245)]))
h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(float);m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[pt([(248,470),(480,470),(480,560),(300,565),(248,530)])],255,8,4)
w=(((h[...,0]<13)|(h[...,0]>165))&(m>0)).astype(np.float32);w=cv2.GaussianBlur(w,(0,0),1.5)[...,None];g=h.copy();g[...,0]=16;g[...,1]*=.75;g[...,2]*=.8;g=cv2.cvtColor(g.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR);a=(a*(1-w)+g*w).astype(np.uint8)
cv2.imwrite('p/T5.png',a)
a=rd('T9');c=px(a,770,285)
boya(a,[(632,306),(640,325),(640,350),(600,350),(604,322)],px(a,600,300),px(a,600,300),0,1,2)
q=a.copy();boya(a,[(751,206),(742,222),(722,262),(716,370),(650,372),(646,322),(630,311),(700,247)],c,c,0,1,5)
M=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(M,[pt([(752,205),(690,256),(628,311),(641,320),(640,400),(780,400),(780,205)])],255,8,4);a[M==0]=q[M==0]
lin(a,bez([(751,205),(725,226),(690,256),(652,290),(622,316)]));lin(a,bez([(751,206),(738,228),(722,262)]));lin(a,bez([(641,318),(639,335),(640,356)]))
cv2.imwrite('p/T9.png',a)
a=rd('T11');g=px(a,950,430)
boya(a,[(868,357),(905,349),(940,339),(962,325),(1012,318),(1012,395),(930,403),(918,426),(888,426),(864,402)],g,g,0,1,2)
lin(a,bez([(866,340),(866,370),(864,400),(858,425)]));cv2.imwrite('p/T11.png',a)
