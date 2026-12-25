import cv2,numpy as np
e=cv2.resize(cv2.imread('walk_small.0.png'),(1176,1764),interpolation=cv2.INTER_AREA)
bg=np.median(np.stack([cv2.imread('kl/walk/%03d.jpg'%i) for i in range(0,121,8)]),0).astype(np.uint8)
m=np.zeros(e.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32([(782,686),(812,684),(842,714),(842,900),(782,900)])],255);cl=cv2.inpaint(e,m,7,cv2.INPAINT_TELEA)
g=cl.copy();y0,y1,x0=872,1010,690;w=1176-x0;src=bg[y0:y1,0:w].astype(np.float32);loc=cl[y0:y1,x0:].astype(np.float32);src+=np.median(loc[:, -160:].reshape(-1,3),0)*0+(np.median(cl[840:872,x0:].reshape(-1,3),0)-np.median(bg[840:872,0:w].reshape(-1,3),0))
k=np.zeros((y1-y0,w),np.float32);k[14:-14,14:]=1;k=cv2.GaussianBlur(k,(0,0),7)[...,None];g[y0:y1,x0:]=(loc*(1-k)+src.clip(0,255)*k).astype(np.uint8)
S=.46;P=[(786,718),(812,692),(836,718),(836,890),(886,898),(884,912),(1176,985),(1176,1000),(960,955),(830,922),(735,914),(735,896),(786,890)]
mm=np.zeros(e.shape[:2],np.uint8);cv2.fillPoly(mm,[np.int32(P)],255);mm=cv2.GaussianBlur(mm,(0,0),1.6);M=np.float32([[S,0,812*(1-S)],[0,S,905*(1-S)]])
sm=cv2.warpAffine(e,M,(1176,1764),flags=cv2.INTER_AREA);a=cv2.warpAffine(mm,M,(1176,1764),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255
cv2.imwrite('walk_ed.png',(g*(1-a)+sm*a).astype(np.uint8))
