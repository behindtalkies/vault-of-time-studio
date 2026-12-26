from base25 import *
from unwrap import solve
import json
E=VS([['ce8112dd','c088f308'],['d04d7b6d','6259bbb7'],['3cf490df','5741fddf']]).astype(np.float32)
Z=E[...,2]*256+E[...,1]+E[...,0]/256-32768;n=1881
for _ in range(4):Z,k=solve(Z);print('patches',k)
md=cv2.medianBlur(Z,5);Z=np.where(np.abs(Z-md)>120,md,Z)[:n,:n];print('range',Z.min(),Z.max(),'lake',Z[1254//2+400,(1254+100)//2],Z[700,700])
A=VS([['bf07a58e','273e098f','993d40c4'],['cd7be6b1','77c0b9d5','ab201978'],['7877efc9','85fee061','f616c0a5'],['de1c840e','d89e417f','c294cd83'],['604d1980','ed1926ca','40aaf681'],['df6ab5a3','78107f56','1aadb4b8']]).astype(np.float32);h,w=A.shape[:2];print(A.shape)
np.save('zraw.npy',Z)
# the lake outline from the photo: dark and blue
s=cv2.GaussianBlur(A,(0,0),2);m=((s.max(2)<75)&(s[...,0]>s[...,2]-2)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((21,21)));k,l,st,_=cv2.connectedComponentsWithStats(m[:, :2400]);sub=l[700:1600,1000:1800];i=np.bincount(sub[sub>0]).argmax();L=np.zeros((h,w),np.uint8);L[:,:2400]=(l==i);L=cv2.morphologyEx(L,cv2.MORPH_CLOSE,np.ones((31,31)));print('lake sq mi',L.sum()*(63.96**2)/2.59e6);np.save('lake.npy',L)
v=A.copy();cv2.polylines(v,[np.int32(RIV)],False,(255,120,0),9);cv2.polylines(v,[np.int32(CAN)],False,(0,0,255),9);cv2.polylines(v,[np.int32(NEW)],False,(255,0,255),7);v[L>0]=v[L>0]*.4+np.float32([140,60,0]);z=cv2.convertScaleAbs(cv2.resize(Z,(940,940)),alpha=.25,beta=30);v=cv2.resize(v.clip(0,255).astype(np.uint8),(940,940),interpolation=cv2.INTER_AREA)
P=[cv2.resize(g(q)[:a,:b],(470,int(470*a/b))) for q,a,b in(('3a8d19f5',896,1348),('3cfa98fa',928,999))];q=np.zeros((940,470,3),np.uint8);y=0
for p in P:q[y:y+p.shape[0]]=p;y+=p.shape[0]+6
cv2.imwrite('/tmp/a.jpg',np.hstack([v,cv2.cvtColor(z,cv2.COLOR_GRAY2BGR),q]))
