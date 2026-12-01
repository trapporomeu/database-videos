import json,subprocess,sys,os
from PIL import Image,ImageDraw
U='/mnt/user-data/uploads/'
VID={'sp':U+'vidssave_com_SERRA_PELADA__a_cava_que_virou_um_lago_1080P_1.mp4','fo':U+'vidssave_com_HENRY_FORD__o_homem_que_levou_os_Estados_Unidos_para_a_Amazônia_1080P.mp4',
     'ce':U+'vidssave_com_CÉSIO-137__o_maior_acidente_radiológico_do_mundo_foi_no_Brasil_1080P.mp4','gp':U+'vidssave_com_GUERRA_DO_PARAGUAI__a_história_completa_1080P.mp4'}
v=sys.argv[1];P=[x for x in json.load(open('/home/claude/cam/planos.json')) if x['v']==v]
os.makedirs(f'vis/{v}',exist_ok=True)
ims=[]
for i,p in enumerate(P):
    f=f'vis/{v}/m{i:03d}.jpg'
    if not os.path.exists(f):subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(p['t0']+p['dur']/2),'-i',VID[v],'-frames:v','1','-vf','scale=240:135','-q:v','4',f])
    im=Image.open(f);d=ImageDraw.Draw(im);t=p['t0'];d.rectangle([0,0,70,14],fill=(0,0,0));d.text((2,1),f'{i} {int(t//60)}:{t%60:04.1f}',fill=(255,255,0));ims.append(im)
cols=8
for k in range(0,len(ims),64):
    sub=ims[k:k+64];S=Image.new('RGB',(240*cols,135*((len(sub)+cols-1)//cols)))
    for j,im in enumerate(sub):S.paste(im,((j%cols)*240,(j//cols)*135))
    S.save(f'vis/geral_{v}_{k//64}.jpg',quality=82)
print(v,len(P))
