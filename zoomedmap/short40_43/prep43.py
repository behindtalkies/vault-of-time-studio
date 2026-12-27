import cv2,numpy as np
a0=cv2.imread('v43/T0.png');Z=np.load('v43/Z0.npy');a=a0.astype(np.float32);b,g,r=a[...,0],a[...,1],a[...,2]
yel=(r>235)&(g>235)&(b<235)&(b>180);land=((~yel)&(~(b>r+14))&(a.max(2)>26)).astype(np.uint8)
land=cv2.morphologyEx(land,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));land|=((Z>40)&~yel).astype(np.uint8);land=cv2.morphologyEx(land,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
n,l,st,_=cv2.connectedComponentsWithStats(land);land=np.isin(l,[i for i in range(1,n) if st[i,4]>4000]).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(1-land);land=(l!=l[900,20]).astype(np.uint8) if land[900,20]==0 else land
in_=cv2.erode(land,np.ones((25,25),np.uint8));cl=((a.min(2)>120)&(r-b<16)&(in_>0)).astype(np.uint8);h_,w_=land.shape;yy,xx=np.mgrid[0:h_,0:w_];cl|=((a.min(2)>105)&(xx>990)&(yy>225)&(yy<425)&(land>0)).astype(np.uint8);cl|=((a.min(2)>105)&(xx>900)&(xx<1090)&(yy>560)&(yy<720)&(land>0)).astype(np.uint8);cl[yy>1300]=0;cl=cv2.dilate(cl,np.ones((19,19),np.uint8))&land
sm=cv2.inpaint(cv2.resize(a0,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.resize(cl,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST),6,cv2.INPAINT_TELEA);sm=cv2.resize(sm,(w_,h_),interpolation=cv2.INTER_CUBIC).astype(np.float32);nn=cv2.GaussianBlur(np.random.default_rng(8).normal(0,1,(h_,w_,1)).astype(np.float32),(0,0),1.3)[...,None]*28;cm=cv2.GaussianBlur(cl.astype(np.float32),(0,0),3)[...,None];a=a*(1-cm)+(sm+nn)*cm
h,w=land.shape;P,Q=1250,900;HH,WW=h+2*Q,w+2*P
L=np.zeros((HH,WW),np.uint8);L[Q:Q+h,P:P+w]=land;d=cv2.distanceTransform(1-L,cv2.DIST_L2,5)
n=cv2.resize(np.random.default_rng(2).normal(0,1,(HH//12,WW//12)).astype(np.float32),(WW,HH),interpolation=cv2.INTER_CUBIC);d2=np.clip(d+n*4,0,None)
sea=np.float32([112,62,14])*np.ones((HH,WW,1),np.float32);t=np.exp(-d2/26)[...,None];sea=sea*(1-t)+np.float32([196,168,70])*t;t=np.exp(-(d2/5)**2)[...,None]*.9;sea=sea*(1-t)+np.float32([250,250,244])*t;sea+=n[...,None]*2
A=np.zeros((HH,WW,3),np.float32);A[Q:Q+h,P:P+w]=a;m=cv2.GaussianBlur(L.astype(np.float32),(0,0),1.6)[...,None]
gr=A.mean(2,keepdims=True);A=np.clip((gr+(A-gr)*1.25)*1.12+np.float32([-4,10,4]),0,255);o=np.clip(sea*(1-m)+A*m,0,255).astype(np.uint8);cv2.imwrite('v43/T.png',o)
z=np.full((HH,WW),-20,np.float32);zz=np.where(land>0,np.maximum(Z,3.5),-20);zz=np.where(land>0,cv2.GaussianBlur(np.maximum(Z,3.5),(0,0),1.2),-20);z[Q:Q+h,P:P+w]=zz;np.save('v43/Z.npy',z.astype(np.float32))
k=cv2.imread('v43/kau.png').astype(np.float32);kl=((k[...,0]<np.maximum(k[...,1],k[...,2]))&(k.max(2)>40)).astype(np.uint8);kl=cv2.morphologyEx(cv2.morphologyEx(kl,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));n_,l,st,_=cv2.connectedComponentsWithStats(kl);kl=np.isin(l,[i for i in range(1,n_) if st[i,4]>1200]).astype(np.uint8)
S=2;P2=900;hh,ww=627+2*P2,1254+2*P2;L=np.zeros((hh,ww),np.uint8);L[P2:P2+627,P2:P2+1254]=kl;L=cv2.resize(L,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);A=np.zeros((hh,ww,3),np.float32);A[P2:P2+627,P2:P2+1254]=k;A=cv2.resize(A,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);m=cv2.GaussianBlur((L>0).astype(np.float32),(0,0),1.6)[...,None];d=cv2.distanceTransform(1-(L>0).astype(np.uint8),cv2.DIST_L2,5)[...,None]
n=cv2.resize(np.random.default_rng(3).normal(0,1,(60,75)).astype(np.float32),(L.shape[1],L.shape[0]),interpolation=cv2.INTER_CUBIC)[...,None];t=np.exp(-d/16);sea=np.float32([122,66,20])*(1-t)+np.float32([206,176,80])*t+n*3
cv2.imwrite('v43/kw.png',np.clip(sea*(1-m)+A*1.1*m,0,255).astype(np.uint8));cv2.imwrite('/tmp/c.jpg',np.hstack([cv2.resize(o,(int(700*WW/HH),700)),cv2.resize(cv2.imread('v43/kw.png'),(880,700))]));print(o.shape,ww*S,hh*S)
