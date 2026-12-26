import cv2,glob,json,math,numpy as np,sys
sys.argv=['x'];exec(open('../v11/base11.py').read().split("FA=VS(")[0])
src=open('/home/claude/vault-of-time-studio/zoomedmap/prep_reno_map.py').read();exec(src[src.index('def look(a)'):src.index('mer=lambda')])
def tomerc(a,lo0,lo1,la0,la1):
    h,w=a.shape[:2];ppd=w/(lo1-lo0);y0,y1=mer(la0),mer(la1);H=int(round((y0-y1)*ppd));ys=y0-(np.arange(H)+.5)/ppd;la=np.array([inv(v) for v in ys]);my=((la0-la)/(la0-la1)*h-.5).astype(np.float32);mx=np.arange(w,dtype=np.float32);return cv2.remap(a,np.repeat(mx[None],H,0),np.repeat(my[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
LK=[x for x in json.load(open('/home/claude/v6/ne_10m_lakes.geojson'))['features'] if (x['properties'].get('name') or '') in('Lake Erie','Lake Superior','Lake Michigan','Lake Huron','Lake Saint Clair','Lake Ontario')]
def lakes(a,b,amt=1):
    h,w=a.shape[:2];k=w/(b[1]-b[0]);m=np.zeros((h,w),np.uint8)
    for f in LK:
        g_=f['geometry'];P=[g_['coordinates']] if g_['type']=='Polygon' else g_['coordinates']
        for p in P:cv2.fillPoly(m,[np.int32([[(x-b[0])*k*16,(mer(b[2])-mer(y))*k*16] for x,y in q]) for q in p],255,cv2.LINE_AA,4)
    f=a.astype(np.float32);v=cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)[...,None]/255*amt;d=np.clip(cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)/(k*.6),0,1)[...,None]**.7;s=np.float32([186,150,70])*(1-d)+np.float32([140,92,34])*d
    return (f*(1-v)+s*v).clip(0,255).astype(np.uint8)
lift=lambda a:cv2.LUT(a,(255*(np.arange(256)/255)**.80).astype(np.uint8))
E=VS([['f2a19af9','e6b929cb'],['9f9e30b4','ac1503b0'],['8d914d0f','c4f37925'],['a7c17e72','ce4d4719']]);bE=(-94,-69,48.5,23.5);e=lakes(lift(tomerc(look(E),*bE)),bE);cv2.imwrite('L_east.png',e)
N=VS([['d3c52e40','5fe5e49b'],['bc630dd9','6034618e']]);bN=(-80,-73,44.9,41.4);n=lakes(lift(tomerc(look(N),*bN)),bN);cv2.imwrite('L_ny.png',n)
A=VS([['aaf2f5dc','e6708f8d'],['0ea0a2a2','d5ca846b']]).astype(np.float32);B=VS([['2d18e851','d7d27725']]).astype(np.float32);B=np.vstack([B,A[768:]])
mn=A.min(2);cl=(mn>150).astype(np.uint8);cl[1100:]=0;big=cv2.morphologyEx(cl,cv2.MORPH_OPEN,np.ones((5,5)));big=cv2.dilate(big,np.ones((45,45)));sh=(A.max(2)<34).astype(np.uint8);near=cv2.dilate(big,np.ones((41,41)));mk=np.maximum(big,cv2.dilate(sh*near,np.ones((9,9))));lake=np.zeros(mk.shape,np.uint8);lake[:,2100:]=1;mk[(lake==1)&(A[...,0]>A[...,2]+25)]=0;mk[768:]=0
f=cv2.GaussianBlur(mk.astype(np.float32),(0,0),5)[...,None];ok=mk==0
for c in range(3):
    x=A[:768,1000:2200,c][ok[:768,1000:2200]];y=B[:768,1000:2200,c][ok[:768,1000:2200]];B[...,c]=(B[...,c]-y.mean())*(x.std()/y.std())+x.mean()
o=A*(1-f)+B*f;bC=(-89.3,-87.0,42.15,41.0);t=tomerc(o.clip(0,255).astype(np.uint8),*bC).astype(np.float32);ref=cv2.resize(e[int((mer(48.5)-mer(42.15))*3072/25):int((mer(48.5)-mer(41))*3072/25),int((94-89.3)*3072/25):int((94-87)*3072/25)],(t.shape[1],t.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)
t=255*(t/255).clip(0,1)**.74;t=(t+(blur(ref,150)-blur(t,150))*.45).clip(0,255);cv2.imwrite('L_chi.png',lakes(t.astype(np.uint8),bC,.35));print(e.shape,n.shape,t.shape)
for q in('river','race','ever','dig','swamp','rock'):
    i=cv2.imread(q+'.0.png');cv2.imwrite(q+'.png',cv2.resize(i,(1536,round(i.shape[0]*1536/i.shape[1])),interpolation=cv2.INTER_AREA))
i=cv2.imread('yacht.0.png').astype(np.float32);b,g_,r=cv2.split(i);k=np.clip((np.minimum(b,r)-g_-40)/70,0,1);a=((1-k)*255).astype(np.uint8);a=cv2.erode(a,np.ones((3,3)));ys,xs=np.where(a>128);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();im=i[y0:y1,x0:x1].copy();lim=im[...,1:2]*1.12+6;im=np.minimum(im,np.concatenate([lim,im[...,1:2],lim],2));o=np.dstack([im,a[y0:y1,x0:x1]]).clip(0,255).astype(np.uint8);s=360/o.shape[0];cv2.imwrite('yacht.png',cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA));print('yacht',o.shape)
for nm,h,(x,y,w_,h_) in(('p1855','c0b81677',(0,0,1300,870)),('p1840','a0d622af',(0,0,1100,888)),('pim','d9768366',(0,0,710,888))):
    q=g(h)
    if h_>q.shape[0]:h_=q.shape[0]
    cv2.imwrite(nm+'.png',q[y:y+h_,x:x+w_])
H=460;cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread(q+'.png'),(290,435)) for q in('river','race','ever','dig','swamp','rock')]),cv2.resize(np.hstack([cv2.resize(cv2.imread(q+'.png'),None,fx=H/cv2.imread(q+'.png').shape[0],fy=H/cv2.imread(q+'.png').shape[0]) for q in('L_east','L_ny','L_chi','p1855','p1840','pim')]),(1740,330))]))
