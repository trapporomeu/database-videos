"""micro.py VID t0 dur crop(x,y,w,h em 1080p ou 'tudo') passo nome [colunas]
Extrai os quadros (30 fps) de t0 a t0+dur, recorta, monta folha com o nº do quadro e calcula a curva de mudança:
  dif_ant = diferença média para o quadro anterior; dif_fim = diferença para o último quadro (mostra quando a animação "assenta")."""
import sys, subprocess, numpy as np, cv2
U='/mnt/user-data/uploads/'
VID={'sp':U+'vidssave_com_SERRA_PELADA__a_cava_que_virou_um_lago_1080P_1.mp4','fo':U+'vidssave_com_HENRY_FORD__o_homem_que_levou_os_Estados_Unidos_para_a_Amazônia_1080P.mp4',
     'ce':U+'vidssave_com_CÉSIO-137__o_maior_acidente_radiológico_do_mundo_foi_no_Brasil_1080P.mp4','gp':U+'vidssave_com_GUERRA_DO_PARAGUAI__a_história_completa_1080P.mp4'}
v,t0,dur,crop,passo,nome=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],int(sys.argv[5]),sys.argv[6]
cols=int(sys.argv[7]) if len(sys.argv)>7 else 6
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t0),'-i',VID[v],'-t',str(dur),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
F=np.frombuffer(p.stdout,np.uint8).reshape(-1,1080,1920,3)
if crop!='tudo':
    x,y,w,h=map(int,crop.split(','));F=F[:,y:y+h,x:x+w]
G=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.int16) for f in F]
da=[0]+[float(np.abs(G[i]-G[i-1]).mean()) for i in range(1,len(G))]
df=[float(np.abs(g-G[-1]).mean()) for g in G]
idx=list(range(0,len(F),passo))
h,w=F.shape[1:3];esc=min(1.0,1900/(cols*w));tw,th=int(w*esc),int(h*esc)
rows=(len(idx)+cols-1)//cols;S=np.zeros((rows*(th+18),cols*tw,3),np.uint8)
for k,i in enumerate(idx):
    im=cv2.resize(F[i],(tw,th),interpolation=cv2.INTER_AREA);r,c=divmod(k,cols)
    S[r*(th+18)+18:r*(th+18)+18+th,c*tw:(c+1)*tw]=im
    cv2.putText(S,f'q{i} {t0+i/30:.2f}s d{da[i]:.1f}',(c*tw+3,r*(th+18)+14),cv2.FONT_HERSHEY_SIMPLEX,.45,(0,255,255),1)
cv2.imwrite(f'micro/{nome}.jpg',S,[cv2.IMWRITE_JPEG_QUALITY,85])
np.save(f'micro/{nome}_curva.npy',np.array([da,df]))
print(nome,len(F),'quadros; dif_ant:',' '.join(f'{x:.1f}' for x in da))
