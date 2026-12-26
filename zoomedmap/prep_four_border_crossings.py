from base24 import *
import json
A=VS([['e7772abe','3dd2baed','d5a11f77'],['246386ea','45840d4d','4d36bc08'],['3953595e','35dd3e2d','1a909030'],['a787e240','50a526d4','6ea9f372']]).astype(np.float32)
l=A.mean(2,keepdims=True);A=l+(A-l)*1.45;A=255*(A.clip(0,255)/255)**.62*np.float32([.84,1.,1.02])
hi=np.clip((A.min(2)-205)/30,0,1);hi=cv2.dilate(hi,np.ones((9,9)));hi[:,:2700]=0;hi=cv2.GaussianBlur(hi.astype(np.float32),(0,0),8)[...,None];A=A*(1-hi)+np.float32([70,112,92])*hi
A=cv2.copyMakeBorder(A,PT,PB,PL,PR_,cv2.BORDER_REFLECT);h,w=A.shape[:2];y49=Y13(49.)+PT
sea=np.zeros((h,w),np.uint8);cv2.fillPoly(sea,[np.int32(SEA)],255)
for a,b,k in(((690,125),(505,325),26),((812,333),(640,505),18),((655,478),(618,528),40)):cv2.line(sea,*[tuple(int(v) for v in o(0,1,[q])[0]) for q in(a,b)],0,k)
cv2.fillPoly(sea,[np.int32(o(0,1,[(425,352),(470,366),(505,340),(542,355),(488,452),(398,415)]))],0)
sw=(cv2.GaussianBlur(sea,(0,0),1.6)/255.).astype(np.float32)[...,None];dep=cv2.distanceTransform((sea>0).astype(np.uint8),cv2.DIST_L2,5);dp=np.clip(dep/260,0,1)[...,None]
rng=np.random.default_rng(2);nz=cv2.resize(cv2.GaussianBlur(rng.random((h//4,w//4)).astype(np.float32),(0,0),2),(w,h));nz=((nz-.5)*70)[...,None]
S=np.float32([188,150,78])*(1-dp)+np.float32([150,100,36])*dp+nz
T=A*(1-sw)+S*sw;sh=np.exp(-((dep-4)/4.)**2)[...,None]*sw*.35;T=T*(1-sh)+np.float32([230,226,205])*sh
T0=T.clip(0,255).astype(np.uint8);yy=np.arange(h)[:,None];ca=((yy<y49)*(sea==0)).astype(np.float32);us=((yy>=y49)*(sea==0)).astype(np.float32)
g3=T.mean(2,keepdims=True);TC=T.copy()
for m,cl in((ca,(52,52,214)),(us,(214,120,40))):m=cv2.GaussianBlur(m,(0,0),1.)[...,None]*.46;TC=TC*(1-m)+(np.float32(cl)*.72+g3*.42)*m
n,lb=cv2.connectedComponents(us.astype(np.uint8));pr=(lb==lb[int(PT+627*2+60),PL+1080]);print('PR area sq mi',pr.sum()*(12.545**2)/2.59e6,'y49',y49-PT,h,w)
P=cv2.GaussianBlur(pr.astype(np.float32),(0,0),1.2);gold=P[...,None]*.42;TG=T*(1-gold)+(np.float32([40,190,255])*.8+g3*.35)*gold
for nme,t in(('T',T0),('TC',TC.clip(0,255).astype(np.uint8)),('TG',TG.clip(0,255).astype(np.uint8))):cv2.imwrite(nme+'.png',t)
np.save('PRM.npy',cv2.resize(P,(w//2,h//2),interpolation=cv2.INTER_AREA))
ct=max(cv2.findContours(pr.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[::8,0]/2.
q=np.array(RT)/2.;L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];u=np.linspace(0,L[-1],500);q=np.c_[np.interp(u,L,q[:,0]),np.interp(u,L,q[:,1])];k=np.hanning(13)[1:-1];k/=k.sum();q=np.pad(q,((5,5),(0,0)),'edge');q=np.c_[np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')]
json.dump(dict(Y49=y49/2,CT=ct.tolist(),RT=q.tolist()),open('geo24.json','w'));print('route miles',L[-1]*2*12.6/1609)
v=TC.clip(0,255).astype(np.uint8).copy();cv2.polylines(v,[np.int32(q*2)],False,(0,230,255),9);cv2.line(v,(0,int(y49)),(w,int(y49)),(255,255,255),4);cv2.imwrite('/tmp/m.jpg',cv2.resize(v,(w//4,h//4),interpolation=cv2.INTER_AREA))
for nme,hh,c in(('ph_can','dea6e485',(4,862,4,1390)),('ph_sign','67c40c33',(4,862,4,1390)),('ph_mark','84d85c0a',(0,720,26,732))):cv2.imwrite(nme+'.png',g(hh)[c[0]:c[1],c[2]:c[3]])
