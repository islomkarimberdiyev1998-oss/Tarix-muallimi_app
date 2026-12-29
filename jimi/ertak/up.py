import zipfile,pickle,numpy as np,onnx,onnxruntime as ort,cv2,sys,time
from onnx import helper as H,numpy_helper as NH,TensorProto as TP
class St:
    def __init__(s,k):s.k=k
class U(pickle.Unpickler):
    def persistent_load(s,p):return p[2]
    def find_class(s,m,n):
        if n=='_rebuild_tensor_v2':return lambda k,off,size,stride,*a:(k,off,tuple(size))
        if n=='OrderedDict':
            from collections import OrderedDict;return OrderedDict
        if n.endswith('Storage'):return St
        raise Exception(m+n)
z=zipfile.ZipFile('m/anime6b.pth');r=z.namelist()[0].split('/')[0]
sd=U(z.open(r+'/data.pkl')).load();sd=sd.get('params_ema',sd.get('params',sd))
def T(v):k,o,s=v;a=np.frombuffer(z.read(f'{r}/data/{k}'),np.float32);return a[o:o+int(np.prod(s))].reshape(s).copy()
N=[];I=[];c=[0]
def n(op,i,**k):c[0]+=1;o=f't{c[0]}';N.append(H.make_node(op,i,[o],**k));return o
def cv(x,name):
    for s in('weight','bias'):I.append(NH.from_array(T(sd[f'{name}.{s}']),f'{name}.{s}'))
    return n('Conv',[x,name+'.weight',name+'.bias'],pads=[1]*4,kernel_shape=[3,3])
lr=lambda x:n('LeakyRelu',[x],alpha=.2)
I+=[NH.from_array(np.array(.2,np.float32),'k'),NH.from_array(np.array([1,1,2,2],np.float32),'sc')]
f=cv('x','conv_first');b=f
for i in range(6):
    b0=b
    for d in(1,2,3):
        p=[b]
        for j in range(1,5):p.append(lr(cv(p[0] if j==1 else n('Concat',p,axis=1),f'body.{i}.rdb{d}.conv{j}')))
        b=n('Add',[b,n('Mul',[cv(n('Concat',p,axis=1),f'body.{i}.rdb{d}.conv5'),'k'])])
    b=n('Add',[b0,n('Mul',[b,'k'])])
f=n('Add',[f,cv(b,'conv_body')])
for u in('conv_up1','conv_up2'):f=lr(cv(n('Resize',[f,'','sc'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),u))
o=cv(lr(cv(f,'conv_hr')),'conv_last')
g=H.make_graph(N,'g',[H.make_tensor_value_info('x',TP.FLOAT,[1,3,None,None])],[H.make_tensor_value_info(o,TP.FLOAT,None)],I)
m=H.make_model(g,opset_imports=[H.make_opsetid('',17)]);m.ir_version=9
s=ort.InferenceSession(m.SerializeToString(),providers=['CPUExecutionProvider'])
# 2048x1152 varaq (vidIQ, 3x2, ramkasiz) – 'katta'; eski 1351x756 rasm – 'kichik'
XS=[(20,444),(463,887),(907,1331)];YS=[(20,366),(392,738)]
# D: 2x3 keng kadrlar – (kalit, x0, y0, eni, bo'yi); W/in/D.json bo'lsa o'sha ishlatiladi
import os,json
def yoz(k,a,katta,keng=0):
    t=time.time();r_=s.run(None,{'x':(a[...,::-1].transpose(2,0,1)[None]/255).astype(np.float32)})[0][0].clip(0,1).transpose(1,2,0)[...,::-1]*255
    if katta:
        h=round(r_.shape[0]*1584/r_.shape[1]);r_=cv2.resize(r_,(1584,h),interpolation=cv2.INTER_AREA)
        if keng:r_=cv2.copyMakeBorder(r_,38,max(0,1346-h),42,70,cv2.BORDER_REFLECT)   # pasti ko'rsatilmaydi (P: ymax)
        else:d=(h-1246)//2;r_=cv2.copyMakeBorder(r_[d:d+1246],38,100,42,70,cv2.BORDER_REFLECT)
    cv2.imwrite(f'p/{k}.png',r_.round().astype(np.uint8));print(k,r_.shape,round(time.time()-t,1),flush=True)
SEL=[int(a) for a in sys.argv[1:] if a.isdigit()] or range(1,7)
for F in [a for a in sys.argv[1:] if not a.isdigit()]:
    im=cv2.imread(f'in/{F}.jpg');big=im.shape[1]>1900
    if os.path.exists(f'in/{F}.json'):
        for k,x,y,w,h in json.load(open(f'in/{F}.json')):yoz(k,im[y:y+h,x:x+w],1,1)
        continue
    for q in range(6):
        if q+1 not in SEL:continue
        x,y=([(4,672),(692,1358),(1380,2044)][q%3],[(6,564),(588,1146)][q//3]) if big else (XS[q%3],YS[q//3]);yoz(f'{F}{q+1}',im[y[0]:y[1],x[0]:x[1]],big)
