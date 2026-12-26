import cv2,numpy as np
i=cv2.imread('/home/claude/v19/nasa.png');W,H=2160,3840;wd=1000;k=W/wd;cx,cy=1990,1205;M=cv2.getRotationMatrix2D((cx,cy),7,k);M[0,2]+=W/2-cx;M[1,2]+=2330-cy
f=cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
P=np.array([(1180,1222),(1520,1222),(1560,1206),(2480,1208),(2690,1220)],float);Q=np.int32((np.c_[P,np.ones(5)]@M.T)*8)
# push the pink half a little toward pink so it reads on a phone
m=np.zeros((H,W),np.uint8);q=np.vstack([Q//8,[[W+50,-10],[-50,-10]]]);cv2.fillPoly(m,[np.int32(q)],255);h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);v=h[...,2].astype(int);w=((m>0)&(h[...,1]>45)).astype(np.float32);w=cv2.GaussianBlur(w,(0,0),5)[...,None]*(m[...,None]>0);g=f.astype(np.float32);t=g*np.float32([1.0,.93,1.08])+np.float32([0,0,8]);f=(g*(1-w)+t*w).clip(0,255).astype(np.uint8)
gl=np.zeros((H//4,W//4,3),np.uint8);cv2.polylines(gl,[Q//4],False,(255,255,255),14,cv2.LINE_AA,3);gl=cv2.resize(cv2.GaussianBlur(gl,(0,0),16),(W,H));f=cv2.add(f,cv2.convertScaleAbs(gl,alpha=.45))
for w_,c in((52,(30,18,10)),(34,(255,255,255))):cv2.polylines(f,[Q],False,c,w_,cv2.LINE_AA,3)
cv2.imwrite('map.png',f)
