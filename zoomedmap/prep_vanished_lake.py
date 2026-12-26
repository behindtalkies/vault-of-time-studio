import cv2,numpy as np,json
from base22 import g
A=cv2.imread('a0.png');L=cv2.imread('lake0.png',0);h,w=L.shape
f=A.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*1.55;f=255*(f.clip(0,255)/255)**.80;f=f*np.float32([.90,1.04,1.0])
cut=int(1872);yy,xx=np.mgrid[0:h,0:w];cm=((yy>cut)&(xx<1838))|(yy>1992);can=np.where(cm,L,0).astype(np.uint8);LK=np.where(cm,0,L).astype(np.uint8)
LK=cv2.GaussianBlur(LK,(0,0),7).astype(np.float32)/255;LK=np.clip((LK-.18)/.64,0,1)
c=(cv2.GaussianBlur(can,(0,0),2)/255.)[...,None];f=f*(1-c*.86)+np.float32([150,112,52])*c*.86
f=np.where((LK>.02)[...,None],f,f);T=f.clip(0,255).astype(np.uint8);cv2.imwrite('T.png',T);np.save('LK.npy',LK.astype(np.float32))
s=cv2.GaussianBlur(A,(0,0),2).astype(np.float32);lum=s.mean(2);tr=np.clip((92-lum)/22,0,1)*(s[...,1]>s[...,2]+2)*(L==0);tr=cv2.morphologyEx(tr.astype(np.float32),cv2.MORPH_OPEN,np.ones((7,7)));rng=np.random.default_rng(3);nz=cv2.GaussianBlur(rng.random((h//2,w//2)).astype(np.float32),(0,0),1.1);nz=(nz-nz.min())/(nz.max()-nz.min())
H=cv2.resize(cv2.GaussianBlur(tr,(0,0),1.5),(w//2,h//2),interpolation=cv2.INTER_AREA)*(1.6+2.6*nz)
yy,xx=np.mgrid[0:h//2,0:w//2];H+=5.5*np.exp(-(((xx-1165)/75.)**2+((yy-745)/75.)**2))   # Jefferson Island is a real low hill, 75 ft
np.save('H.npy',H.astype(np.float32))
n=np.zeros((512,512),np.float32)
for s_ in(0,):n=rng.random((512,512)).astype(np.float32)
n=cv2.GaussianBlur(np.tile(n,(3,3)),(0,0),.8)[512:1024,512:1024];n=(n-n.mean())/n.std()*.2+.5;np.save('N.npy',n.clip(0,1).astype(np.float32))
ys,xs=np.where(LK>.004);print('box',xs.min(),ys.min(),xs.max(),ys.max())
R=cv2.imread('r0.png').astype(np.float32);l=R.mean(2,keepdims=True);R=l+(R-l)*1.6;R=255*(R.clip(0,255)/255)**.80
hol=(np.abs(cv2.imread('r0.png').astype(int)-[68,51,34]).max(2)<6).astype(np.uint8);hol=cv2.dilate(hol,np.ones((7,7)));cv2.imwrite('/tmp/r.jpg',cv2.resize(R.clip(0,255).astype(np.uint8),(1254,1254),interpolation=cv2.INTER_AREA));np.save('hol.npy',hol)
cv2.imwrite('r1.png',R.clip(0,255).astype(np.uint8));cv2.imwrite('ph_salt.png',g('bb0b72de')[4:890,4:1340])

# region map: blue water, canal line
from skimage.graph import route_through_array
Rr=cv2.imread('r0.png');b,gg,r=[cv2.GaussianBlur(Rr[...,i],(0,0),2).astype(int) for i in range(3)];wm=((gg-r<9)&(r>95)).astype(np.uint8);wm[hol>0]=1;q=wm.copy();q[:1660]=0;q[:1690,:1180]=0;q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((9,9)));n_,lb=cv2.connectedComponents(q);S=(lb==lb[2000,1400]).astype(np.uint8);sx=slice(None);d=((r<150)&(gg-r<16)).astype(np.uint8);d[:1780]=0;d[:,:1560]=0;d[1780:,2120:]=0;d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((15,15)));S=np.maximum(S,d);S[2280:,:1600]=1;S=cv2.morphologyEx(S,cv2.MORPH_CLOSE,np.ones((21,21)))
S=cv2.GaussianBlur(S*255,(0,0),2.5)/255.
LKr=np.zeros_like(wm);LKr[640:840,1120:1310]=(gg-r<5)[640:840,1120:1310]&(r<140)[640:840,1120:1310];LKr=cv2.morphologyEx(LKr,cv2.MORPH_OPEN,np.ones((5,5)));n_,lb=cv2.connectedComponents(LKr);LKr=cv2.morphologyEx((lb==lb[740,1200]).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15)))
way=[(603,412),(607,470),(612,535),(637,582),(680,625),(715,665),(735,700),(727,740),(735,785),(752,825),(800,850),(823,862)];cost=1.+np.clip((gg-r+12)/3.,0,14);C_=[]
for u,v in zip(way,way[1:]):o,_=route_through_array(cost,(u[1]*2,u[0]*2),(v[1]*2,v[0]*2),fully_connected=True,geometric=True);C_+=[(x,y) for y,x in o]
C_+=[(1690,1790),(1730,1850)];C_=np.array(C_,float);k=np.hanning(23)[1:-1];k/=k.sum();C_=np.c_[np.convolve(np.pad(C_[:,0],10,'edge'),k,'valid'),np.convolve(np.pad(C_[:,1],10,'edge'),k,'valid')][::6]
m=np.zeros(S.shape,np.uint8);cv2.polylines(m,[np.int32(C_*8)],False,255,9,cv2.LINE_AA,3);W_=np.maximum(np.maximum(S,cv2.GaussianBlur(LKr*255,(0,0),1.5)/255.),cv2.GaussianBlur(m,(0,0),1.)/255.)[...,None]
tx=cv2.GaussianBlur(Rr.astype(np.float32).mean(2),(0,0),6)[...,None];O=R*(1-W_)+(np.float32([168,120,54])+np.clip((tx-130)*.12,-12,12))*W_;cv2.imwrite('TR.png',O.clip(0,255).astype(np.uint8))
ct=max(cv2.findContours((LK>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[::9,0]/2.
json.dump(dict(CAN=np.round(C_/2,2).tolist(),SH=ct.tolist()),open('geo22.json','w'));cv2.imwrite('/tmp/r.jpg',cv2.resize(O.clip(0,255).astype(np.uint8)[500:2500,900:2300],(700,1000),interpolation=cv2.INTER_AREA))
