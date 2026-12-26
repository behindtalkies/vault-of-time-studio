import cv2,numpy as np
i=cv2.rotate(cv2.imread('iss_earth.png'),cv2.ROTATE_180)   # Earth below, space above
h,w=i.shape[:2];T,B=1450,1450;o=np.zeros((T+h+B,w,3),np.float32);o[T:T+h]=i
for k in range(60):o[T+k]*=k/60
s=cv2.resize(cv2.GaussianBlur(i[-24:].astype(np.float32),(0,0),40),(w,1))[0] if 0 else cv2.GaussianBlur(i[-24:].mean(0)[None].astype(np.float32),(401,1),0)
base=np.repeat(s,B,0);rng=np.random.default_rng(3);n=np.zeros((B,w),np.float32)
for q,a in((9,10),(22,7),(60,4)):n+=cv2.resize(rng.normal(0,a,(max(2,B*q//w),q)).astype(np.float32),(w,B),interpolation=cv2.INTER_CUBIC)
o[T+h:]=base+n[...,None]*np.clip(np.arange(B)/200,0,1)[:,None,None]
for k in range(30):a=(k+1)/31;o[T+h-30+k]=o[T+h-30+k]*(1-a*.0)
rng=np.random.default_rng(5)
o=np.clip(o,0,255).astype(np.uint8);o=cv2.resize(o,None,fx=1870/w,fy=1870/w,interpolation=cv2.INTER_AREA);cv2.imwrite('issp.png',o);print(o.shape)
