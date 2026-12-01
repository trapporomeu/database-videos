"""fluxo.py vid t dur box(frac x0 y0 x1 y1) -> velocidade vertical/horizontal mediana dos pixels que se mexem (px/s em 1080p)"""
import sys,subprocess,numpy as np,cv2
from vids import VID
v,t,d=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);b=[float(x) for x in sys.argv[4:8]]
W,H=960,540
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',VID[v],'-t',str(d),'-vf',f'fps=30,scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True)
F=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W)[:,int(b[1]*H):int(b[3]*H),int(b[0]*W):int(b[2]*W)]
vy=[];vx=[]
for i in range(1,len(F)):
    f=cv2.calcOpticalFlowFarneback(F[i-1],F[i],None,.5,3,15,3,5,1.2,0)
    m=np.hypot(f[...,0],f[...,1])>0.3
    if m.mean()>0.002: vy.append(np.median(f[...,1][m]));vx.append(np.median(f[...,0][m]))
vy=np.array(vy)*2*30;vx=np.array(vx)*2*30
print(f"{v} {t}: quadros c/ mov {len(vy)}/{len(F)-1}  vy mediana {np.median(vy):.0f} px/s (p25 {np.percentile(vy,25):.0f} p75 {np.percentile(vy,75):.0f})  vx {np.median(vx):.0f}")
