from base25 import *
import json
Z=np.load('zraw.npy').astype(np.float32);L=np.load('lake.npy');n=1881
A=VS([['bf07a58e','273e098f','993d40c4'],['cd7be6b1','77c0b9d5','ab201978'],['7877efc9','85fee061','f616c0a5'],['de1c840e','d89e417f','c294cd83'],['604d1980','ed1926ca','40aaf681'],['df6ab5a3','78107f56','1aadb4b8']]).astype(np.float32);h,w=A.shape[:2]
Z[1500:,1100:]=np.maximum(Z[1500:,1100:],1);Ls=cv2.resize(L,(n,n),interpolation=cv2.INTER_AREA);ds=cv2.distanceTransform((Ls>0).astype(np.uint8),cv2.DIST_L2,5)
Z=np.where(Ls>0,-70-14*np.clip(ds/70,0,1)**.7,np.maximum(Z,-70));Z=cv2.GaussianBlur(Z,(0,0),.8)
px=lambda z:np.where(z>0,z/128*1.7,z/128*15.);H=px(Z).astype(np.float32);np.save('H.npy',H);print('H',H.min(),H.max())
val=(Z<-50).astype(np.uint8);k,l=cv2.connectedComponents(val);M=(l==l[600,660]).astype(np.float32);np.save('MK.npy',cv2.dilate(M,np.ones((5,5))))
ct=max(cv2.findContours(cv2.GaussianBlur((Z<-61).astype(np.float32)*M,(0,0),4).__gt__(.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[::10,0]
cs=max(cv2.findContours((Ls>0).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[::8,0]
B=255*(A/255)**1.45*np.float32([1.16,.98,.93]);B=B*.90+8
Zu=cv2.resize(Z,(w,h),interpolation=cv2.INTER_LINEAR);U=cv2.resize(px(Z).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*2
gx=cv2.Sobel(U,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(U,cv2.CV_32F,0,1,ksize=3)/8;q=np.sqrt(1+gx*gx+gy*gy);v=np.array([.6,.45,.66]);v/=np.linalg.norm(v);sh=(.50+.74*np.clip((gx*v[0]+gy*v[1]+v[2])/q,0,1.2))[...,None]
rng=np.random.default_rng(4);nz=lambda s,a:(cv2.resize(cv2.GaussianBlur(rng.random((h//s,w//s)).astype(np.float32),(0,0),1.6),(w,h),interpolation=cv2.INTER_CUBIC)-.5)*a
N=(nz(2,60)+nz(12,60)+nz(50,70))[...,None];sand=np.float32([124,172,206])+N*np.float32([.8,.9,1.])
lm=cv2.GaussianBlur(L.astype(np.float32),(0,0),5)[...,None];pl=np.float32([176,204,220])+N*.7;B=B*(1-lm)+pl*lm
s=cv2.GaussianBlur(A,(0,0),1.5);fi=((s[...,1]>s[...,2]-14)&(s.max(2)<165)&(L==0)).astype(np.float32);fi=cv2.GaussianBlur(fi,(0,0),26);fm=((fi>.10)&(Zu<70)).astype(np.float32);fm=cv2.morphologyEx(fm,cv2.MORPH_CLOSE,np.ones((61,61)));fm=cv2.GaussianBlur(fm,(0,0),14)[...,None]
D_=B*(1-fm)+sand*fm
for nme,t in(('TD',D_),('TN',B)):cv2.imwrite(nme+'.png',(t*sh).clip(0,255).astype(np.uint8))
def sm(P,k=9):
    P=np.array(P,float)/2;d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,d[-1],int(d[-1]/4));q=np.c_[np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])];w_=np.hanning(k+2)[1:-1];w_/=w_.sum();e=k//2;q=np.pad(q,((e,e),(0,0)),'edge');return np.c_[np.convolve(q[:,0],w_,'valid'),np.convolve(q[:,1],w_,'valid')]
json.dump(dict(RIV=sm(RIV).tolist(),CAN=sm(CAN).tolist(),NEW=sm(NEW).tolist(),CT=ct.tolist(),CS=cs.tolist()),open('geo25.json','w'))
for nme,hh,c in(('ph_rail','3a8d19f5',(0,640,0,1348)),('ph_club','3cfa98fa',(2,926,2,997)),('ph_fish','d22506fd',(2,926,2,997)),('ph_geo','55de1616',(20,740,4,1392))):cv2.imwrite(nme+'.png',g(hh)[c[0]:c[1],c[2]:c[3]])
