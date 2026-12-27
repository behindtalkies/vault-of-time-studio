import cv2,glob,numpy as np,json,math
g=lambda h:cv2.imread(glob.glob('/home/claude/caps/*-'+h+'.png')[0])[:627,:1254]
A=np.vstack([np.hstack([g(a),g(b)]) for a,b in(('f4cc39ab','ec3216e0'),('79191b50','37e50a42'),('de0ac717','8cc55c77'))])   # lon -110.5.., lat 42.5.., 250 px a degree
N=np.vstack([np.hstack([g(a),g(b)]) for a,b in(('ef315364','aed0b016'),('30f95da2','5481d804'))]);cv2.imwrite('/home/claude/s28/night_ll.png',N)
S=355.;L0,T0=-110.45,42.45;my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));il=lambda m:np.degrees(2*np.arctan(np.exp(np.radians(m)))-np.pi/2)
W=int((9.9)*S);H=int((my(T0)-my(35.05))*S);x,y=np.meshgrid((L0+np.arange(W)/S+110.5)*250,(42.5-il(my(T0)-np.arange(H)/S))*250)
M=cv2.remap(A,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LANCZOS4)
f=M.astype(np.float32);f=(f/255)**.72*255*1.18;h=cv2.cvtColor(f.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.35,0,255);M=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR);b=cv2.GaussianBlur(M,(0,0),1.6);M=cv2.addWeighted(M,1.5,b,-.5,0)
cv2.imwrite('map.png',M);json.dump({'S':S,'L0':L0,'T0':T0,'W':W,'H':H},open('geo28.json','w'));print(M.shape)
R=json.load(open('/home/claude/s28/co.json'));P=np.array([((a-L0)*S,(my(T0)-my(b))*S) for a,b in R]);cv2.polylines(M,[np.int32(P*8)],1,(255,255,255),5,cv2.LINE_AA,3)
cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(M,None,fx=.28,fy=.28,interpolation=3)]))
