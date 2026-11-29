import cv2,numpy as np,glob,json,sys
def frac(p):
    im=cv2.imread(p).astype(np.float32);B,G,Rr=im[...,0],im[...,1],im[...,2]
    rows=((B>Rr+6)&(B+G+Rr>360)).mean(1)   # linha "é céu" se maioria azul-clara
    i=0
    while i<len(rows) and rows[i]>.6: i+=1
    return i/len(rows)
for nome,pat in [('ref','/home/claude/v2/f10/*.jpg'),('meu',sys.argv[1]+'/*.jpg')]:
    v=[frac(p) for p in sorted(glob.glob(pat))];v=[x for x in v if x>.15]
    print(nome,'quadros com céu',len(v),'fração de céu: mediana %.2f p25 %.2f p75 %.2f'%(np.median(v),np.percentile(v,25),np.percentile(v,75)))
