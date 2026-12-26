import cv2,numpy as np,math,json
R=3958.8;LA0,LO0=-48.88,-123.39
w=cv2.imread('/mnt/user-data/uploads/Downloads/bluemarble-21600-zoomedmap.jpg');print(w.shape)
def look2(a):
    f=a.astype(np.float32)/255;b,gg,r=cv2.split(f);sea=np.clip((b-r-.05)/.10,0,1)*np.clip((b-gg-.01)/.05,0,1);sea=cv2.GaussianBlur(sea,(0,0),.8)
    l=np.clip(f*1.12,0,1)**.62;h=cv2.cvtColor(l,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.10,0,1);l=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    d=np.clip((b-.10)/.40,0,1)[...,None]**.8;s=np.float32([.46,.27,.07])*(1-d)+np.float32([.86,.68,.30])*d;k=sea[...,None];return ((l*(1-k)+s*k)*255).clip(0,255).astype(np.uint8),(sea*255).astype(np.uint8)
def ae(lat0,lon0,rad,mpp):
    """azimuthal equidistant: straight miles from the center point, north up"""
    n=int(2*rad/mpp);y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x+.5-n/2)*mpp;y=(n/2-y-.5)*mpp;rho=np.hypot(x,y)+1e-6;c=rho/R;p=math.radians(lat0)
    la=np.arcsin(np.clip(np.cos(c)*math.sin(p)+y*np.sin(c)*math.cos(p)/rho,-1,1));lo=math.radians(lon0)+np.arctan2(x*np.sin(c),rho*math.cos(p)*np.cos(c)-y*math.sin(p)*np.sin(c))
    mx=((np.degrees(lo)+540)%360)/360*w.shape[1]-.5;my=(90-np.degrees(la))/180*w.shape[0]-.5
    return cv2.remap(w,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
def xy(la,lo,lat0=LA0,lon0=LO0):
    a,b,p,q=map(math.radians,(la,lo,lat0,lon0));c=math.acos(math.sin(p)*math.sin(a)+math.cos(p)*math.cos(a)*math.cos(b-q));k=c/math.sin(c);return R*k*math.cos(a)*math.sin(b-q),-R*k*(math.cos(p)*math.sin(a)-math.sin(p)*math.cos(a)*math.cos(b-q))
a=ae(LA0,LO0,6200,2.2);m,_=look2(a);m=cv2.addWeighted(m,1.2,cv2.GaussianBlur(m,(0,0),1.6),-.2,0);cv2.imwrite('L_nemo.png',m);print(m.shape)
u=ae(40.71,-74.01,2900,1.5);ul,sea=look2(u);cv2.imwrite('us_sea.png',sea);cv2.imwrite('us_col.png',ul)
P={k:xy(*v) for k,v in dict(ducie=(-24.68,-124.79),motu=(-27.2,-109.45),maher=(-72.97,-126.33),nz=(-41.3,174.8),chile=(-45,-74)).items()};D=xy(39.74,-104.99,40.71,-74.01);P['denver']=D
json.dump(P,open('geo10.json','w'))
for k,v in P.items():print(k,[round(q) for q in v],round(math.hypot(*v)))
cv2.imwrite('/tmp/n.jpg',cv2.resize(m,(1000,1000),interpolation=cv2.INTER_AREA));cv2.imwrite('/tmp/u.jpg',cv2.resize(ul,(1000,1000),interpolation=cv2.INTER_AREA))
