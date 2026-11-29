import cv2,numpy as np,random
random.seed(1);res=[]
for v in ['sp','gp','fo','ce']:
    cap=cv2.VideoCapture(f'/home/claude/v2/{v}.mp4');n=cap.get(cv2.CAP_PROP_FRAME_COUNT);fps=cap.get(cv2.CAP_PROP_FPS)
    for k in range(25):
        f0=random.uniform(.05,.95)*n;cap.set(cv2.CAP_PROP_POS_FRAMES,f0);ok,a=cap.read();cap.set(cv2.CAP_PROP_POS_FRAMES,f0+fps);ok2,b=cap.read()
        if not(ok and ok2):continue
        a=cv2.cvtColor(cv2.resize(a,(640,360)),cv2.COLOR_BGR2GRAY);b=cv2.cvtColor(cv2.resize(b,(640,360)),cv2.COLOR_BGR2GRAY)
        if np.abs(a.astype(int)-b.astype(int)).mean()>25: continue  # corte
        o=cv2.ORB_create(800);ka,da=o.detectAndCompute(a,None);kb,db=o.detectAndCompute(b,None)
        if da is None or db is None or len(ka)<20: continue
        m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(da,db)
        if len(m)<15: continue
        A=np.float32([ka[x.queryIdx].pt for x in m]);Bp=np.float32([kb[x.trainIdx].pt for x in m])
        M,inl=cv2.estimateAffinePartial2D(A,Bp,method=cv2.RANSAC)
        if M is None: continue
        s=np.sqrt(M[0,0]**2+M[0,1]**2);res.append((v,s,M[0,2]*3,M[1,2]*3))
s=np.array([r[1] for r in res]);tx=np.abs([r[2] for r in res]);ty=np.abs([r[3] for r in res])
print('amostras',len(res))
print('zoom por segundo: mediana %.4f  p75 %.4f  p90 %.4f'%(np.median(np.abs(s-1)),np.percentile(np.abs(s-1),75),np.percentile(np.abs(s-1),90)))
print('pan px/s (1080p): mediana %.1f  p75 %.1f p90 %.1f'%(np.median(tx),np.percentile(tx,75),np.percentile(tx,90)))
print('parado (zoom<0.002 e pan<3px):',np.mean((np.abs(s-1)<.002)&(tx<3)&(ty<3)))
