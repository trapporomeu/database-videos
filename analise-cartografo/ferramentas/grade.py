"""grade.py saida.jpg vid t dur fps crop(x,y,w,h 1080p|tudo) cols larg_celula"""
import sys,subprocess,numpy as np,cv2
from vids import VID
out,v,t,d,fps,crop,cols,cw=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6],int(sys.argv[7]),int(sys.argv[8])
if crop=='tudo':x,y,w,h=0,0,1920,1080
else:x,y,w,h=map(int,crop.split(','))
ch=int(cw*h/w)//2*2
vf=f'fps={fps},crop={w}:{h}:{x}:{y},scale={cw}:{ch}'
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',VID[v],'-t',str(d),'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
F=np.frombuffer(p.stdout,np.uint8).reshape(-1,ch,cw,3)
rows=(len(F)+cols-1)//cols;S=np.zeros((rows*(ch+14),cols*cw,3),np.uint8)
for i,f in enumerate(F):
    r,c=divmod(i,cols);S[r*(ch+14)+14:r*(ch+14)+14+ch,c*cw:(c+1)*cw]=f
    cv2.putText(S,f'{t+i/fps:.2f}',(c*cw+2,r*(ch+14)+11),cv2.FONT_HERSHEY_SIMPLEX,.35,(0,255,255),1)
cv2.imwrite(out,S,[cv2.IMWRITE_JPEG_QUALITY,82]);print(out,len(F))
