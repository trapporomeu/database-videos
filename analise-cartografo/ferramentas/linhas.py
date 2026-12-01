"""linhas.py saida.jpg "vid t_ini dur rotulo" ... — uma linha de 8 quadros por evento."""
import sys,subprocess,numpy as np,cv2
from vids import VID
W,H=240,135;rows=[]
for arg in sys.argv[2:]:
    v,t,d,rot=arg.split(' ',3);t,d=float(t),float(d)
    fps=8/d
    p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',VID[v],'-t',str(d),'-vf',f'fps={fps},scale={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
    F=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3)[:8]
    row=np.zeros((H+16,W*8,3),np.uint8)
    for i,f in enumerate(F):
        row[16:,i*W:(i+1)*W]=f
        cv2.putText(row,f'{t+i/fps:.2f}',(i*W+3,12),cv2.FONT_HERSHEY_SIMPLEX,.38,(0,255,255),1)
    cv2.putText(row,f'{v.upper()} {rot}',(W*6,12),cv2.FONT_HERSHEY_SIMPLEX,.38,(120,255,120),1)
    rows.append(row)
cv2.imwrite(sys.argv[1],np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,80]);print('ok',len(rows))
