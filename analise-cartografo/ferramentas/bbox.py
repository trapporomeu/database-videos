"""bbox.py vid t0 dur crop limiar — por quadro: caixa dos pixels claros (texto branco) e dos escuros (contorno)."""
import sys,subprocess,numpy as np
from vids import VID
v,t0,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);x,y,w,h=map(int,sys.argv[4].split(','));lim=int(sys.argv[5]) if len(sys.argv)>5 else 238
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t0),'-i',VID[v],'-t',str(dur),'-vf',f'crop={w}:{h}:{x}:{y}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True)
F=np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w)
for i,f in enumerate(F):
    m=f>lim;n=m.sum()
    if n<30:print(f'q{i:3d} {t0+i/30:7.2f}s  —');continue
    ys,xs=np.nonzero(m);print(f'q{i:3d} {t0+i/30:7.2f}s  px_claros={n:6d} caixa x[{xs.min()+x},{xs.max()+x}] y[{ys.min()+y},{ys.max()+y}] larg={xs.max()-xs.min()} alt={ys.max()-ys.min()}  brilho_med={f[m].mean():.0f}')
