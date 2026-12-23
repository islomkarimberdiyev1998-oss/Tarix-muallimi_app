import subprocess, json, numpy as np, wave, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AD='../ad/'; W,H=1080,1920; FPS=30; SR=44100
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def pcm(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(r,'<i2').astype(float)/32768
lines=open('lines.txt').read().strip().split('\n')
D=[dur(f'l{i+1}.mp3') for i in range(len(lines))]
# vaqt jadvali
gap=[0.4]+[0.22]*len(lines); gap[11]=0.75; gap[12]=0.6
T=[];t=0
for i,d in enumerate(D): t+=gap[i]; T.append(t); t+=d
END=t+1.6; DROP=T[11]
# sahnalar: (boshlanish, rasm/None, sarlavha, rang)
G='#12b39a'; O='#ff8a3d'; R='#ff4d5e'; Y='#ffc93c'
SC=[(0,'01-home','Test qidirib charchadingizmi?',R),
 (T[1]-0.1,'02-home2','Hammasi bir joyda!',G),
 (T[2]-0.1,'11-ask','5–11-sinf · minglab test',G),
 (T[3]-0.1,'12-ans','Har bir javobga izoh',G),
 (T[4]-0.1,'20-metodik','Tarix fani metodikasi',O),
 (T[5]-0.1,'21-pedagogika','Pedagogika + kasb standarti',O),
 (T[6]-0.1,'22-diag','Kunlik diagnostik testlar',O),
 (T[7]-0.1,'23-savjav','Savol-javoblar',O),
 (T[8]-0.1,'24-majburiy','Majburiy fanga tayyorlanyapsizmi?',R)]
q=D[9]/4
for k,(im,tt) in enumerate([('08-tezkor','Tezkor quiz'),('05-xrono','Xronogame'),('06-kross','Krossvord'),('07-shaxmat','Shaxmat')]):
    SC.append((T[9]-0.1+k*q,im,tt,G))
SC+=[(T[10]-0.1,'25-home3','Eng muhimi…',Y),(DROP-0.05,None,'BEPUL',Y),(T[12]-0.1,'01-home','Hoziroq oching!',G),(END,None,'',G)]
IM={n:Image.open(AD+n+'.png').convert('RGB') for _,n,_,_ in SC if n}
FB=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',s)
FS=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s)
BG=Image.new('RGB',(W,H),'#0b2f2b'); d=ImageDraw.Draw(BG)
for y in range(H):  # gradient
    c=int(18+30*y/H); d.line([(0,y),(W,y)],fill=(8,c+20,c+10))
random.seed(1)
for _ in range(60):
    x,y,r=random.randrange(W),random.randrange(H),random.randrange(2,6); d.ellipse([x-r,y-r,x+r,y+r],fill=(40,110,95))
CW,CH=int(W*0.74),int(H*0.74); CX,CY=(W-CW)//2,235
mask=Image.new('L',(CW,CH),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,CW-1,CH-1],46,fill=255)
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([CX+10,CY+24,CX+CW+10,CY+CH+24],50,fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(24))
BG=Image.alpha_composite(BG.convert('RGBA'),sh).convert('RGB')
def wrap(dr,txt,f,maxw):
    ws=txt.split();L=[];cur=''
    for w_ in ws:
        tt=(cur+' '+w_).strip()
        if dr.textlength(tt,font=f)<=maxw: cur=tt
        else: L.append(cur);cur=w_
    L.append(cur);return L
def banner(fr,txt,col,p):
    if not txt:return
    dr=ImageDraw.Draw(fr); s=min(1,p/0.18); sc=0.6+0.4*(1-(1-s)**3)+0.06*math.sin(min(p,0.4)*math.pi/0.4)
    f=FB(int(64*sc)); L=wrap(dr,txt,f,W-140)
    hh=len(L)*int(76*sc)+40; y0=int(125-hh/2)
    tw=max(dr.textlength(l,font=f) for l in L)+70
    dr.rounded_rectangle([(W-tw)/2,y0,(W+tw)/2,y0+hh],30,fill=col)
    for i,l in enumerate(L):
        dr.text((W/2,y0+20+i*int(76*sc)+int(76*sc)/2),l,font=f,fill='#0b1f1c' if col==Y else 'white',anchor='mm')
def caption(fr,txt):
    dr=ImageDraw.Draw(fr); f=FS(46); L=wrap(dr,txt,f,W-120)
    y0=H-40-len(L)*60
    for i,l in enumerate(L):
        y=y0+i*60; tw=dr.textlength(l,font=f)
        dr.text((W/2,y),l,font=f,fill='white',anchor='mt',stroke_width=6,stroke_fill='#0b1f1c')
def card(fr,name,p,dt,zoom):
    im=IM[name]; z=1+zoom*(p/max(dt,0.01)); cw,ch=int(1080/z),int(1920/z)
    fy=0.35 if name not in('05-xrono',) else 0.55
    x0=(1080-cw)//2; y0=int((1920-ch)*fy)
    c=im.crop((x0,y0,x0+cw,y0+ch)).resize((CW,CH),Image.BILINEAR)
    # kirish: pastdan sirpanish
    s=min(1,p/0.25); off=int((1-(1-s)**3)*0)+int((1-s)**3*120)
    fr.paste(c,(CX,CY+off),mask)
def bepul(fr,p):
    dr=ImageDraw.Draw(fr)
    dr.rectangle([0,0,W,H],fill='#ffc93c')
    random.seed(int(p*12))
    for _ in range(70):
        x,y=random.randrange(W),random.randrange(H); col=random.choice(['#ff4d5e','#12b39a','#ffffff','#6aa7ff','#0b2f2b'])
        dr.rectangle([x,y,x+random.randrange(10,26),y+random.randrange(10,26)],fill=col)
    s=min(1,p/0.25); sc=0.3+0.7*(1-(1-s)**3)+0.08*math.sin(p*14)*max(0,1-p)
    f=FB(int(230*sc)); jx=int(8*math.sin(p*60)*max(0,0.6-p)); 
    dr.text((W/2+jx,H/2-60),'BEPUL!',font=f,fill='#0b1f1c',anchor='mm',stroke_width=14,stroke_fill='white')
    dr.text((W/2,H/2+140),'0 so‘m · hammasi bepul',font=FS(58),fill='#0b1f1c',anchor='mm')
def cta(fr,p):
    dr=ImageDraw.Draw(fr); s=min(1,p/0.3); sc=0.7+0.3*(1-(1-s)**3)+0.04*math.sin(p*8)
    f=FB(int(86*sc)); txt='@Tarixustoz_bot'; tw=dr.textlength(txt,font=f)+90
    y=H*0.55; dr.rounded_rectangle([(W-tw)/2,y-80,(W+tw)/2,y+80],40,fill='#ffc93c',outline='white',width=6)
    dr.text((W/2,y),txt,font=f,fill='#0b1f1c',anchor='mm')
NF=int(END*FPS)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium','video.mp4'],stdin=subprocess.PIPE)
for n in range(NF):
    t=n/FPS; k=max(i for i in range(len(SC)-1) if SC[i][0]<=t); st,name,tt,col=SC[k]; dt=SC[k+1][0]-st; p=t-st
    fr=BG.copy()
    if name is None: bepul(fr,p)
    else:
        card(fr,name,p,dt,0.22 if name=='24-majburiy' else 0.08); banner(fr,tt,col,p)
        if k==len(SC)-2: cta(fr,p)
        li=max([i for i in range(len(T)) if T[i]-0.05<=t]+[0])
        if t<=T[li]+D[li]+0.15 and li!=11: caption(fr,lines[li])
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()
# audio
v=np.zeros(int(END*SR))
for i in range(len(lines)):
    a=pcm(f'l{i+1}.mp3'); g=1.15 if i==11 else 1.0; s=int(T[i]*SR); v[s:s+len(a)]+=a[:len(v)-s]*g
subprocess.run(['python3','music.py',str(END),str(DROP)],check=True)
w=wave.open('music.wav'); m=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,2)/32768; m=m[:len(v)]
envv=np.convolve(np.abs(v),np.ones(4410)/4410,'same'); duck=np.where(envv>0.01,0.28,0.6)
duck=np.convolve(duck,np.ones(6615)/6615,'same')
mix=m*duck[:len(m),None]+v[:len(m),None]*1.0
mix/=np.max(np.abs(mix))*1.02
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','video.mp4','-i','mix.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','reklama.mp4'],check=True)
print('END',END,'DROP',DROP)
