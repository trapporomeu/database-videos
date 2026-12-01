"""ciclo.py vid t0 dur crop — frequência dominante (Hz) da variação de brilho no recorte (ciclo de passo, chama, etc.)"""
import sys,subprocess,numpy as np
U='/mnt/user-data/uploads/'
VID={'sp':U+'vidssave_com_SERRA_PELADA__a_cava_que_virou_um_lago_1080P_1.mp4','fo':U+'vidssave_com_HENRY_FORD__o_homem_que_levou_os_Estados_Unidos_para_a_Amazônia_1080P.mp4',
     'ce':U+'vidssave_com_CÉSIO-137__o_maior_acidente_radiológico_do_mundo_foi_no_Brasil_1080P.mp4','gp':U+'vidssave_com_GUERRA_DO_PARAGUAI__a_história_completa_1080P.mp4'}
v,t0,dur=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);x,y,w,h=map(int,sys.argv[4].split(','))
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t0),'-i',VID[v],'-t',str(dur),'-vf',f'crop={w}:{h}:{x}:{y},scale={max(8,w//4)}:{max(8,h//4)}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True)
F=np.frombuffer(p.stdout,np.uint8).reshape(-1,max(8,h//4),max(8,w//4)).astype(np.float32)
# sinal = diferença para o 1º quadro (padrão que se repete)
s=np.array([np.abs(f-F[0]).mean() for f in F]);s-=s.mean()
sp=np.abs(np.fft.rfft(s*np.hanning(len(s))));f=np.fft.rfftfreq(len(s),1/30);sel=(f>.3)&(f<12)
top=np.argsort(-sp[sel])[:3]
print(sys.argv[5] if len(sys.argv)>5 else '', 'quadros',len(F),'freq dominantes (Hz):',[round(float(f[sel][i]),2) for i in top],'periodo(q):',[round(30/float(f[sel][i]),1) for i in top])
# autocorrelação: período em quadros
a=np.correlate(s,s,'full')[len(s)-1:];a/=a[0];lag=[i for i in range(3,len(a)-1) if a[i]>a[i-1] and a[i]>a[i+1] and a[i]>.2]
print('   1º pico de autocorrelação em',lag[:3],'quadros')
