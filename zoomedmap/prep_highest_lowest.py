import cv2,numpy as np
from base21 import g
Z=np.load('z0.npy').astype(np.float32)
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,maximum_flow,minimum_spanning_tree,breadth_first_order
def solve(Z):                                       # patches between 256 m jumps are shifted until they fit their neighbours
    h,w=Z.shape;id_=np.arange(h*w).reshape(h,w);a=np.r_[id_[:,:-1].ravel(),id_[:-1].ravel()];b=np.r_[id_[:,1:].ravel(),id_[1:].ravel()];z=Z.ravel();d=z[a]-z[b];ok=np.abs(d)<128
    n,l=connected_components(coo_matrix((np.ones(ok.sum()),(a[ok],b[ok])),shape=(h*w,h*w)),directed=False);la,lb,k=l[a[~ok]],l[b[~ok]],np.round(d[~ok]/256).astype(int);m=la!=lb;la,lb,k=la[m],lb[m],k[m];sw=la>lb;la,lb,k=np.where(sw,lb,la),np.where(sw,la,lb),np.where(sw,-k,k)
    key=np.stack([la,lb,k],1);u,c=np.unique(key,axis=0,return_counts=True);o=np.argsort(c);best={}
    for q in o:best[(u[q,0],u[q,1])]=(c[q],u[q,2])
    if not best:return Z,n
    P=np.array(list(best.keys()));C=np.array([v[0] for v in best.values()]);K=np.array([v[1] for v in best.values()]);T=minimum_spanning_tree(coo_matrix((1/(C+0.),(P[:,0],P[:,1])),shape=(n,n)).tocsr());T=T+T.T
    r=np.bincount(l).argmax();od,pr=breadth_first_order(T,r,directed=False);off=np.zeros(n)
    kk={(p[0],p[1]):x for p,x in zip(map(tuple,P),K)}
    for q in od[1:]:
        p=pr[q];x=kk[(p,q)] if (p,q) in kk else -kk[(q,p)];off[q]=off[p]+x          # z[p]-z[q] = x*256
    return Z+(off[l]*256).reshape(h,w).astype(np.float32),n
for _ in range(4):Z,n=solve(Z);print('patches',n)
md=cv2.medianBlur(Z,3);Z=np.where(np.abs(Z-md)>110,md,Z)
print('range',Z.min(),Z.max(),'whitney',Z[470:480,545:556].max(),'badwater',Z[775,1620],'lone pine',Z[446,714])
Z=Z.clip(-86,4421);A=cv2.imread('a0.png').astype(np.float32);h,w=Z.shape
Z=Z.astype(np.float32);Zs=cv2.GaussianBlur(Z,(0,0),.55);iy,ix=474,552
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);r=np.hypot(xx-550.5,yy-475);Zs+=np.maximum(0,4421-Zs[470:480,545:556].max())*np.exp(-(r/3.2)**2);print('peak',Zs.max(),'low',Zs.min())
np.save('Z.npy',Zs.astype(np.float32))
U=cv2.resize(Zs,(w*2,h*2),interpolation=cv2.INTER_CUBIC);k=2.2/123*2;gx=cv2.Sobel(U,cv2.CV_32F,1,0,ksize=3)/8*k;gy=cv2.Sobel(U,cv2.CV_32F,0,1,ksize=3)/8*k;n=np.sqrt(1+gx*gx+gy*gy);L=np.array([.62,.52,.58]);L/=np.linalg.norm(L);sh=((gx*L[0]+gy*L[1])+L[2])/n;sh=.42+.85*np.clip(sh,0,1.2)   # morning sun from the east and south
el=[-86,0,600,1400,2300,3200,3900,4421];C=np.float32([(228,234,236),(150,186,206),(104,150,190),(86,128,168),(74,108,120),(104,122,128),(176,182,184),(238,240,242)])
hy=np.dstack([np.interp(U,el,C[:,i]) for i in range(3)]).astype(np.float32)
bad=((A.max(2)<4)|(np.abs(A-[68,51,34]).max(2)<3)).astype(np.uint8);bad=cv2.dilate(cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((9,9))),np.ones((9,9)));m=cv2.GaussianBlur(bad.astype(np.float32),(0,0),6)[...,None]
l=A.mean(2,keepdims=True);S=l+(A-l)*1.55;S=255*(S.clip(0,255)/255)**.72;lo=cv2.resize(cv2.GaussianBlur(cv2.resize(S,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),22),(w*2,h*2))
S=(S-lo)*1.05+lo*.55+hy*.45;S=S*(1-m)+hy*m
snow=np.clip((U-3350)/500,0,1)[...,None]*np.clip((S.mean(2,keepdims=True)-95)/60,0,1);S=S*(1-.35*snow)+np.float32([246,244,240])*.35*snow
T=(S*sh[...,None]*1.06).clip(0,255).astype(np.uint8);np.save('T0.npy',T);np.save('T1.npy',cv2.resize(T,(w,h),interpolation=cv2.INTER_AREA));np.save('T2.npy',cv2.resize(T,(w//2,h//2),interpolation=cv2.INTER_AREA))
q=((Zs<250)&(xx>1250)).astype(np.uint8);nn,lb=cv2.connectedComponents(q);np.save('M.npy',(lb==lb[775,1620]).astype(np.float32));cv2.imwrite('/tmp/t.jpg',cv2.resize(T,(1254,627),interpolation=cv2.INTER_AREA))
p=g('ec73eb13');cv2.imwrite('ph_whit.png',p[20:752,130:1130]);cv2.imwrite('ph_bad.png',g('6b8fa729')[4:864,4:1396]);cv2.imwrite('ph_lake.png',g('5b23b256')[130:864,4:1396])
