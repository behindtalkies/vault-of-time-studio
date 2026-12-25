import cv2,glob,numpy as np,math
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/'
g=lambda s:cv2.imread(glob.glob(D+'*'+s+'*')[0])
A=np.zeros((1500,1536,3),np.uint8);A[732:1500]=g('74lt7s');A[:768]=g('9dw22b');print(A.shape)
# islands: sea recoloured blue like Short 01, pixel holes filled, softly enlarged
f=A.astype(np.float32);m=np.zeros(A.shape[:2],np.uint8);br=f.min(2);land=((f[...,2]>f[...,1]*.98)&(f[...,2]>70))|(br>85)
land=cv2.morphologyEx(land.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25)));n,l,st,_=cv2.connectedComponentsWithStats(land);k=np.zeros_like(land)
for i in range(1,n):
    if st[i,4]>20000:k[l==i]=1;print(st[i])
c,_h=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k[:]=0;cv2.drawContours(k,c,-1,1,-1)
hole=((A.max(2)<28)&(k>0)).astype(np.uint8);B=cv2.inpaint(A,cv2.dilate(hole,np.ones((7,7))),7,cv2.INPAINT_TELEA)
S=2;B=cv2.resize(B,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4).astype(np.float32);K=cv2.GaussianBlur(cv2.resize(k.astype(np.float32),None,fx=S,fy=S,interpolation=cv2.INTER_LINEAR),(0,0),2.2);K=np.clip((K-.35)/.3,0,1)
sh=cv2.GaussianBlur(cv2.resize(k.astype(np.float32),None,fx=S,fy=S),(0,0),60);rng=np.random.default_rng(3);nz=sum(cv2.resize(rng.normal(0,1,(3000//q,3072//q)).astype(np.float32),(3072,3000),interpolation=cv2.INTER_CUBIC)*w for q,w in((8,1.2),(26,1.8),(90,2.4),(300,3.2)))
sea=np.dstack([218.0+nz*1.2+(sh-.25)*20,172.0+nz*1.2+(sh-.25)*30,76.0+nz+(sh-.25)*34]).clip(0,255)
x=np.clip(B/255,0,1)**.86*255;x[...,0]*=1.02;x[...,2]*=.97;im=cv2.GaussianBlur(x,(0,0),1.0);x=cv2.addWeighted(x,1.7,cv2.GaussianBlur(x,(0,0),4),-.7,0)
o=(x*K[...,None]+sea*(1-K[...,None])).clip(0,255).astype(np.uint8);cv2.imwrite('L_dio.png',o)
c2=[max(((q[:,0,:]).tolist() for q in c if cv2.contourArea(q)>8000 and (q[:,0,0].mean()<800)==s),key=len) for s in(True,False)]
import json;json.dump([[[-169.2+.4*x/1536,65.86-.16*y/1500] for x,y in q[::4]] for q in c2],open('dio.json','w'))
hv=lambda a,b:math.hypot((a[0]-b[0])*69.17*math.cos(math.radians(65.78)),(a[1]-b[1])*69.2)
P=json.load(open('dio.json'));d,p,q=min((hv(a,b),a,b) for a in P[0] for b in P[1]);print('gap miles',round(d,2),p,q)
# wide map: Short 01 look, Mercator
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
def look(a):
    f=a.astype(np.float32)/255;b,gg,r=cv2.split(f);sea=np.clip((b-r-.05)/.10,0,1)*np.clip((b-gg-.01)/.05,0,1);sea=cv2.GaussianBlur(sea,(0,0),.8)
    l=np.clip(f*1.12,0,1)**.62;h=cv2.cvtColor(l,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.10,0,1);l=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    d=np.clip((b-.10)/.40,0,1)[...,None]**.8;s=np.float32([.46,.27,.07])*(1-d)+np.float32([.86,.68,.30])*d;k=sea[...,None];return ((l*(1-k)+s*k)*255).clip(0,255).astype(np.uint8)
w=cv2.imread('/mnt/user-data/uploads/Downloads/bluemarble-21600-zoomedmap.jpg');X=lambda l:int((l+180)*60);Y=lambda l:int((90-l)*60)
w=np.hstack([w[Y(80):Y(14),X(110):],w[Y(80):Y(14),:X(-110)]]);print(w.shape);w=look(w)
h,W_=w.shape[:2];y0,y1=mer(80),mer(14);H=int((y0-y1)*60);ys=y0-(np.arange(H)+.5)/60;la=np.degrees(2*np.arctan(np.exp(np.radians(ys)))-math.pi/2);my=((80-la)/66*h-.5).astype(np.float32);mx=np.arange(W_,dtype=np.float32)
w=cv2.remap(w,np.repeat(mx[None],H,0),np.repeat(my[:,None],W_,1),cv2.INTER_CUBIC);cv2.imwrite('L_wide.png',w);print('wide',w.shape)
cv2.imwrite('/tmp/c.jpg',np.hstack([cv2.resize(o,(922,900)),cv2.resize(w,(int(w.shape[1]*900/w.shape[0]),900))]))
