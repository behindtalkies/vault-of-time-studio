import cv2,json,numpy as np
from base19 import g
X0,Y0,Z=900,300,2.0                              # map picture = b0 crop at 2x
B=cv2.imread('b0.png')[Y0:3135,X0:3135];S=cv2.imread('s0.png')
def grade(a,s=1.18,gm=.90):
    f=a.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*s;return (255*(f.clip(0,255)/255)**gm).astype(np.uint8)
U=cv2.resize(B,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC);h,w=U.shape[:2]
sx,sy=1229.8,1247.9;k=.3*Z;s=cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);x,y=int(round((sx-X0)*Z)),int(round((sy-Y0)*Z));hh,ww=s.shape[:2]
e=np.minimum(np.minimum(np.arange(ww),np.arange(ww)[::-1])[None],np.minimum(np.arange(hh),np.arange(hh)[::-1])[:,None])/60.;e=np.clip(e,0,1)[...,None];U[y:y+hh,x:x+ww]=(U[y:y+hh,x:x+ww]*(1-e)+s*e).astype(np.uint8)
NP=[(1310,740),(1400,700),(1500,715),(1475,900),(1530,990),(1610,1095),(1690,1165),(1790,1150),(1840,1285),(1895,1290),(1890,1370),(1830,1430),(1832,1500),(1850,1527),(1640,1524),(1540,1520),(1522,1526),(1430,1525),(1395,1400),(1360,1290),(1240,1190),(1225,980),(1290,850)]
SP=[(1440,1528),(1522,1528),(1540,1522),(1640,1526),(1850,1530),(1870,1550),(1990,1575),(2030,1530),(2110,1525),(2190,1590),(2200,1680),(2215,1770),(2240,1800),(2180,1840),(2205,1950),(2225,2100),(2275,2200),(2375,2270),(2345,2380),(2180,2470),(2090,2545),(2040,2500),(2055,2350),(1960,2310),(1930,2230),(1880,2080),(1835,2045),(1825,1900),(1825,1800),(1745,1755),(1690,1805),(1650,1900),(1612,2015),(1530,1920),(1510,1750),(1475,1640)]
q=lambda P:np.int32([((a-X0)*Z,(b-Y0)*Z) for a,b in P])
def pm(P):m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[q(P)],255);return m
f=cv2.GaussianBlur(U,(0,0),2.2);lum=f.mean(2);b,gn,r=[f[...,i].astype(int) for i in range(3)]
def clean(m,a=4000):
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)));n,l,st,_=cv2.connectedComponentsWithStats(m);o=np.isin(l,[i for i in range(1,n) if st[i,4]>a]).astype(np.uint8);inv=1-o;n,l,st,_=cv2.connectedComponentsWithStats(inv);return (o|np.isin(l,[i for i in range(1,n) if st[i,4]<2500])).astype(np.uint8)
mn=clean((pm(NP)>0)&(lum<150));ms=clean((pm(SP)>0)&(((gn+b)/2-r>4)&(lum<175)|(lum<78)))
np.save('mn.npy',mn);np.save('ms.npy',ms)
rng=np.random.default_rng(4);nz=sum(cv2.resize(rng.normal(size=(h//d+2,w//d+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*a for d,a in((260,5),(90,3),(30,1.5)))
hp=(lum-cv2.GaussianBlur(lum.astype(np.float32),(0,0),9)).clip(-9,9)*.55
def paint(o,m,col,rim):
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)[...,None];d=cv2.distanceTransform(m,cv2.DIST_L2,5);t=np.clip(1-d/34,0,1)[...,None]**1.6;c=np.float32(col)*(1-t)+np.float32(rim)*t+(nz+hp)[...,None];return o*(1-a)+c*a
G=grade(cv2.convertScaleAbs(U,alpha=.90)).astype(np.float32)
TE,TR=(158,118,8),(176,156,70);PK,PR=(158,94,166),(140,118,222)
base=paint(G,ms,TE,TR);cv2.imwrite('L_pink.png',paint(base,mn,PK,PR).clip(0,255).astype(np.uint8));cv2.imwrite('L_blue.png',paint(base,mn,TE,TR).clip(0,255).astype(np.uint8))
al=((mn|ms)>0).astype(np.uint8);near=cv2.dilate(cv2.resize(al,(w//8,h//8)),np.ones((27,27)));near=cv2.resize(near,(w,h))
hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);old=clean((near>0)&(hsv[...,1]<52)&(lum>140)&(pm([(1050,600),(1600,560),(1900,1150),(2420,1500),(2620,2000),(2400,2500),(2000,2620),(1500,2000),(1380,1540),(1050,1500)])>0),6000);o=np.zeros((h,w,4),np.uint8);a=cv2.GaussianBlur(((old|al)>0).astype(np.float32),(0,0),14);bl=base.copy();o3=np.zeros_like(base)+np.float32(TE)+nz[...,None];ex=(a[...,None]*(1-al[...,None]));cv2.imwrite('L_old.png',(cv2.imread('L_pink.png')*(1-ex)+o3*ex).clip(0,255).astype(np.uint8))
json.dump(dict(X0=X0,Y0=Y0,Z=Z,w=w,h=h),open('geo19.json','w'))
v=[cv2.resize(cv2.imread(n),(560,int(560*h/w)),interpolation=cv2.INTER_AREA) for n in('L_pink.png','L_blue.png','L_old.png')];cv2.imwrite('/tmp/v.jpg',np.hstack(v))
N=cv2.imread('nasa0.png');M=cv2.getRotationMatrix2D((1500,1150),180-33.2,1.0);R=cv2.warpAffine(N,M,(2800,2604),flags=cv2.INTER_CUBIC);cv2.imwrite('nasa.png',grade(cv2.addWeighted(R,1.3,cv2.GaussianBlur(R,(0,0),2),-.3,0),1.62,.78))
c=lambda n:g(n)
t=c('efbd8af5');print(t.shape);cv2.imwrite('/tmp/p.jpg',np.hstack([cv2.resize(c(n),(690,434)) for n in('efbd8af5','1679eccc')]))
cv2.imwrite('ph_train.png',c('efbd8af5')[4:818,0:1302]);cv2.imwrite('ph_shrimp.png',c('1679eccc')[0:832,0:1118])

m8=cv2.resize(((old|al)>0).astype(np.uint8)*255,(w//4,h//4));m8=(cv2.GaussianBlur(m8,(0,0),7)>127).astype(np.uint8);C_=[k[:,0] for k in cv2.findContours(m8,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if len(k)>500]
json.dump([[(float(a)*4/Z+X0,float(b)*4/Z+Y0) for a,b in np.vstack([k[::6],k[:1]])] for k in C_],open('old19.json','w'));print('old',[len(k) for k in C_])
