import sys,subprocess,numpy as np
from vids import VID
if __name__!="__main__": raise SystemExit
v,t0,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);x,y,w,h=map(int,sys.argv[4].split(","))
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t0),'-i',VID[v],'-t',str(dur),'-vf',f'crop={w}:{h}:{x}:{y},scale={w//4}:{h//4}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True)
F=np.frombuffer(p.stdout,np.uint8).reshape(-1,h//4,w//4).astype(np.float32)
# "texto": pixels muito claros (>235) e muito escuros (<60) juntos
cl=(F>235).mean((1,2))*100;es=(F<60).mean((1,2))*100
for i in range(0,len(F),int(sys.argv[5]) if len(sys.argv)>5 else 5):print(f'{t0+i/30:7.2f} claro {cl[i]:5.2f} escuro {es[i]:5.2f}')
