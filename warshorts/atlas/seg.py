import cv2,numpy as np,json,glob,datetime as D
from geo import basis
from shapely.geometry import shape
from scipy import ndimage as nd
G=np.load('geo.npz');S=20;L0,L1,T,Bm=-11.,46.,67.,34.
my=lambda a:np.degrees(np.log(np.tan(np.pi/4+np.radians(a)/2)))
w=int((L1-L0)*S);h=int((my(T)-my(Bm))*S);lon=L0+(np.arange(w)+.5)/S;lat=np.degrees(2*np.arctan(np.exp(np.radians(my(T)-(np.arange(h)+.5)/S)))-np.pi/2);LO,LA=np.meshgrid(lon,lat)
W=json.load(open('../kit/data/world_today.json'))
def rast(pred):
    m=np.zeros((h,w),np.uint8)
    for n,rs in W.items():
        if not pred(n):continue
        for r in rs:
            q=np.array(r,float)[:,:2];x=(q[:,0]-L0)*S;y=(my(T)-my(np.clip(q[:,1],-80,84)))*S;cv2.fillPoly(m,[np.int32(np.clip(np.stack([x,y],1),-9999,9999).round())],1)
    return m>0
land=rast(lambda f:True)
NEU=['Sweden','Switzerland','Spain','Portugal','Turkey','Ireland','Liechtenstein','Andorra'];neu=rast(lambda n:n in NEU);print([n for n in NEU if n not in W])
def align(img,ref):
    g=cv2.cvtColor(img,6);r=cv2.cvtColor(ref,6);o=cv2.ORB_create(6000);k1,d1=o.detectAndCompute(r,None);k2,d2=o.detectAndCompute(g,None)
    m=cv2.BFMatcher(cv2.NORM_HAMMING,True).match(d1,d2);m=[q for q in m if np.hypot(*(np.array(k1[q.queryIdx].pt)-k2[q.trainIdx].pt))<60]
    a=np.float32([k1[q.queryIdx].pt for q in m]);b=np.float32([k2[q.trainIdx].pt for q in m]);M,i=cv2.estimateAffine2D(a,b,ransacReprojThreshold=2.5);print('  align inliers',int(i.sum()),M.round(3).tolist());return M
R={};refs={'A':cv2.imread('440715.jpg'),'B':cv2.imread('441215.jpg')}
for f in sorted(glob.glob('4*.jpg')):
    d=f[:6];s='A' if d<'441000' else 'B';im=cv2.imread(f);print(d);M=align(im,refs[s])
    P=basis(LO,LA)@G[s];X=(P[...,0]*M[0,0]+P[...,1]*M[0,1]+M[0,2]).astype(np.float32);Y=(P[...,0]*M[1,0]+P[...,1]*M[1,1]+M[1,2]).astype(np.float32)
    x0=int(np.argmax((im.max(2)>60).mean(0)>.5));x1=im.shape[1]-int(np.argmax((im.max(2)>60).mean(0)[::-1]>.5));H=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h_,s_,v_=cv2.split(H)
    red=((h_<14)|(h_>168))&(s_>38)&(v_>90);red=cv2.morphologyEx(red.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
    white=(s_<14)&(v_>238);black_big=cv2.morphologyEx((v_<70).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)))>0;white|=black_big
    white&=~red;white=nd.binary_opening(white,np.ones((3,3)))
    lab=np.zeros(red.shape,np.uint8);lab[white]=1;lab[red]=2
    # small white specks inside red = arrows
    n,c,st,_=cv2.connectedComponentsWithStats((lab==1).astype(np.uint8));
    for i in range(1,n):
        if st[i,4]<45:lab[c==i]=0
    idx=nd.distance_transform_edt(lab==0,return_distances=False,return_indices=True);full=lab[idx[0],idx[1]]
    ok=(X>x0+2)&(X<x1-3)&(Y>1)&(Y<im.shape[0]-2);q=cv2.remap(full,X,Y,cv2.INTER_NEAREST,borderValue=0);held=(q==1)&ok&land&~neu
    R[d]=(held,ok)
np.savez_compressed('held.npz',land=land,neu=neu,**{k:v[0] for k,v in R.items()},**{'ok'+k:v[1] for k,v in R.items()})
tiles=[]
for d,(a,o) in R.items():
    t=np.full((h,w,3),(150,110,60),np.uint8);t[land]=(90,140,90);t[neu]=(150,150,150);t[a]=(50,50,220);t[~o&land]=(40,60,40);cv2.putText(t,d,(20,60),0,2,(255,255,255),4);tiles.append(cv2.resize(t,(w//2,h//2)))
cv2.imwrite('chk.jpg',np.vstack([np.hstack(tiles[i:i+4]) for i in range(0,12,4)]));print(w,h)
