"""Métricas de estilo por quadro (480x270). Uso: python metricas.py pasta saida.json"""
import cv2, numpy as np, json, sys, glob, os
def met(path):
    im=cv2.imread(path); h,w=im.shape[:2]
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32); L=lab[...,0]*100/255; a=lab[...,1]-128; b=lab[...,2]-128
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); S=hsv[...,1]/255
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    if g.mean()<18 or g.std()<4: return None              # quadro preto / transição
    chroma=np.sqrt(a*a+b*b)
    e=cv2.Canny(g,60,140)
    c=np.concatenate([L[:h//6,:w//6].ravel(),L[:h//6,-w//6:].ravel(),L[-h//6:,:w//6].ravel(),L[-h//6:,-w//6:].ravel()]).mean()
    ctr=L[h//3:2*h//3,w//3:2*w//3].mean()
    # ruído/grão: resíduo de alta frequência em áreas lisas
    blur=cv2.GaussianBlur(g.astype(np.float32),(5,5),0); res=np.abs(g-blur); flat=cv2.Sobel(blur,cv2.CV_32F,1,0)**2+cv2.Sobel(blur,cv2.CV_32F,0,1)**2<20
    q=(im//32).reshape(-1,3); _,cnt=np.unique(q,axis=0,return_counts=True)
    top=L[:h//3]; bot=L[2*h//3:]
    return dict(L=float(L.mean()),Lstd=float(L.std()),chroma=float(chroma.mean()),sat=float(S.mean()),a=float(a.mean()),b=float(b.mean()),
        bordas=float((e>0).mean()),vinheta=float(c/ max(ctr,1)),grao=float(res[flat].mean()) if flat.any() else 0,
        cores=int((cnt>w*h*0.002).sum()),Ltopo=float(top.mean()),Lbase=float(bot.mean()),
        topo_rgb=[float(x) for x in im[:h//4].reshape(-1,3).mean(0)[::-1]],base_rgb=[float(x) for x in im[3*h//4:].reshape(-1,3).mean(0)[::-1]])
out={}
for p in sorted(glob.glob(os.path.join(sys.argv[1],'*.jpg'))):
    m=met(p)
    if m: out[os.path.basename(p)]=m
json.dump(out,open(sys.argv[2],'w'))
print(len(out),'quadros')
