#!/usr/bin/env python3
"""Bulutdan zoom: kadr bulut bilan boshlanadi, bulutlar tarqaladi, kamera nishonga yaqinlashadi.
python3 cloud_zoom.py RASM CHIQISH.mp4 [--x 0.67 --y 0.48] [--dur 4.5] [--zoom 2.1] [--size 1080x1920]
--x/--y – nishon (rasm eni/bo‘yiga nisbatan 0..1); berilmasa eng ko‘zga tashlanadigan joy topiladi."""
import argparse, math, subprocess, warnings
import numpy as np
from PIL import Image, ImageFilter, ImageOps
warnings.filterwarnings('ignore')
ap=argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--x',type=float); ap.add_argument('--y',type=float)
ap.add_argument('--dur',type=float,default=4.5); ap.add_argument('--zoom',type=float,default=2.1)
ap.add_argument('--size',default='1080x1920'); ap.add_argument('--fps',type=int,default=30)
a=ap.parse_args()
W,H=map(int,a.size.split('x')); FPS=a.fps; NF=int(a.dur*FPS)
src=ImageOps.exif_transpose(Image.open(a.src)).convert('RGB')
if a.x is None or a.y is None:   # avtomatik nishon: yorqin va kontrastli joy
    g=src.convert('L').resize((200,int(200*src.height/src.width)))
    L=np.asarray(g,np.float32); B=np.asarray(g.filter(ImageFilter.GaussianBlur(12)),np.float32)
    s=np.asarray(Image.fromarray(np.clip(np.abs(L-B)*4+L*0.5,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)),np.float32)
    yy,xx=np.unravel_index(np.argmax(s),s.shape); fx,fy=xx/s.shape[1],yy/s.shape[0]
else: fx,fy=a.x,a.y
TX,TY=fx*src.width,fy*src.height
# chiqish nisbatiga kesish (nishon atrofida)
if src.width/src.height>W/H: ch=src.height; cw=int(ch*W/H); x0=int(max(0,min(src.width-cw,TX-cw/2))); y0=0
else: cw=src.width; ch=int(cw*H/W); y0=int(max(0,min(src.height-ch,TY-ch/2))); x0=0
base=src.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS)
tx,ty=(TX-x0)*W/cw,(TY-y0)*H/ch
rng=np.random.default_rng(5)
def noise(w,h):
    acc=np.zeros((h,w),np.float32); amp=1; tot=0
    for o in range(6):
        gg=rng.random((max(2,h//(256>>o)),max(2,w//(256>>o)))).astype(np.float32)
        acc+=amp*np.asarray(Image.fromarray((gg*255).astype(np.uint8)).resize((w,h),Image.BICUBIC),np.float32)/255
        tot+=amp; amp*=0.55
    return acc/tot
CW,CH=int(W*1.6),int(H*1.6); layers=[]
for k in range(3):
    n=noise(CW,CH); al=np.clip((n-0.38)*3.2,0,1); sh=0.82+0.18*np.clip((n-0.4)*2,0,1)
    layers.append(Image.fromarray(np.dstack([sh*235,sh*240,sh*250,al*255]).astype(np.uint8),'RGBA'))
ease=lambda u:u*u*(3-2*u)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-c:v','libx264','-pix_fmt','yuv420p','-crf','18',a.out],stdin=subprocess.PIPE)
D=a.dur
for i in range(NF):
    t=i/FPS
    z=1.0+(a.zoom-1)*ease(min(1,max(0,(t-0.18*D)/(0.76*D))))
    w2,h2=W/z,H/z; cx=W/2+(tx-W/2)*(1-1/z)*1.15; cy=H/2+(ty-H/2)*(1-1/z)*1.15
    cx=min(max(cx,w2/2),W-w2/2); cy=min(max(cy,h2/2),H-h2/2)
    fr=base.crop((int(cx-w2/2),int(cy-h2/2),int(cx+w2/2),int(cy+h2/2))).resize((W,H),Image.BICUBIC).convert('RGBA')
    p=ease(min(1,max(0,(t-0.07*D)/(0.49*D))))
    fr=Image.alpha_composite(fr,Image.new('RGBA',(W,H),(225,232,245,int(255*max(0,1-p*1.6)))))
    for k,Lr in enumerate(layers):
        s=1.0+(2.5+k)*p; lw,lh=int(CW*s),int(CH*s)
        if lw>W*7: continue
        im=Lr.resize((lw,lh),Image.BILINEAR)
        if p>0: im.putalpha(im.getchannel('A').point(lambda v,q=1-p:int(v*q)))
        fr.alpha_composite(im,(int(W/2-lw/2+(k-1)*W*0.9*p),int(H/2-lh/2+(k%2*2-1)*H*0.25*p)))
    ff.stdin.write(fr.convert('RGB').tobytes())
ff.stdin.close(); ff.wait(); print('ok',a.out,f'nishon=({fx:.2f},{fy:.2f})')
