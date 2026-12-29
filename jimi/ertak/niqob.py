"""W papkasida: python3 niqob.py A B → p/<kadr>_m.png (qahramonlar niqobi, isnet)."""
import onnxruntime as ort,cv2,numpy as np,sys,glob,os
s=ort.InferenceSession('m/isnet.onnx',providers=['CPUExecutionProvider'])
for F in sys.argv[1:]:
    for f in sorted(g for g in glob.glob(f'p/{F}*.png') if not g.endswith('_m.png')):
        a=cv2.imread(f)[36:1286,40:1630];x=cv2.resize(a,(1024,1024))[...,::-1].astype(np.float32);x=x/x.max()-.5
        o=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];o=(o-o.min())/(o.max()-o.min())
        m=np.zeros((1384,1696),np.float32);m[36:1286,40:1630]=cv2.resize(o,(1590,1250));cv2.imwrite(f[:-4]+'_m.png',(m*255).astype(np.uint8))
