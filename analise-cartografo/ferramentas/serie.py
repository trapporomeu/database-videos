"""serie.py vid t dur campo [box] -> série compacta (1 valor/quadro) de luz|verm|azul|dif|claros"""
import sys,subprocess,numpy as np
from vids import VID
v,t,d,campo=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
box=[float(x) for x in sys.argv[5:9]] if len(sys.argv)>=9 else [0,0,1,1]
W,H=480,270
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',VID[v],'-t',str(d),'-vf',f'fps=30,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
F=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3).astype(np.float32)
x0,y0,x1,y1=int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)
C=F[:,y0:y1,x0:x1];out=[]
for i,f in enumerate(C):
    if campo=='luz':v_=f.mean()
    elif campo=='verm':v_=(f[...,0]-f[...,1:].mean(-1)).mean()
    elif campo=='azul':v_=((f[...,2]-f[...,0])>40).mean()*100
    elif campo=='claros':v_=(f.mean(-1)>200).mean()*100
    elif campo=='dif':v_=0 if i==0 else np.abs(f-C[i-1]).mean()
    out.append(v_)
print(f"{v} {t} {campo} n={len(out)}:"," ".join(f"{x:.1f}" for x in out))
