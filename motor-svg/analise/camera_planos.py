import subprocess, numpy as np, cv2, json, sys
W,H,FPS=480,270,6
def frames(v):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'/home/claude/v2/{v}.mp4','-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    n=W*H*3
    while True:
        b=p.stdout.read(n)
        if len(b)<n:break
        yield np.frombuffer(b,np.uint8).reshape(H,W,3)
orb=cv2.ORB_create(700)
v=sys.argv[1];rows=[];prev=None;pk=None
for i,f in enumerate(frames(v)):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    lum=float(g.mean());sat=float(hsv[...,1].mean())
    fire=float(((hsv[...,0]<22)&(hsv[...,1]>150)&(hsv[...,2]>200)).mean())
    k,d=orb.detectAndCompute(g,None)
    r=dict(i=i,t=i/FPS,lum=lum,sat=sat,fire=fire,diff=None,s=None,tx=None,ty=None,rot=None,inl=None)
    if prev is not None:
        r['diff']=float(np.abs(g.astype(np.int16)-prev.astype(np.int16)).mean())
        hp=cv2.calcHist([prev],[0],None,[32],[0,256]);hg=cv2.calcHist([g],[0],None,[32],[0,256])
        r['hist']=float(cv2.compareHist(hp,hg,cv2.HISTCMP_CORREL))
        if pk[1] is not None and d is not None and len(pk[0])>15 and len(k)>15:
            m=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(pk[1],d)
            if len(m)>=12:
                A=np.float32([pk[0][x.queryIdx].pt for x in m]);B=np.float32([k[x.trainIdx].pt for x in m])
                M,inl=cv2.estimateAffinePartial2D(A,B,method=cv2.RANSAC,ransacReprojThreshold=2)
                if M is not None:
                    s=float(np.hypot(M[0,0],M[1,0]));r.update(s=s,rot=float(np.degrees(np.arctan2(M[1,0],M[0,0]))),tx=float(M[0,2]),ty=float(M[1,2]),inl=float(inl.mean()),nm=len(m))
                    # translation of the center (independent of zoom origin)
                    c=np.array([W/2,H/2,1.0]);cc=M@c;r['cx']=float(cc[0]-W/2);r['cy']=float(cc[1]-H/2)
    rows.append(r);prev=g;pk=(k,d)
json.dump(rows,open(f'/home/claude/cam/{v}.json','w'))
print(v,len(rows))
