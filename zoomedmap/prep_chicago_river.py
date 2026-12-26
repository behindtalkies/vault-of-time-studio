import cv2,json,math,numpy as np
from base14 import C,M,g
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));R_=180/20037508.342789
PXm=lambda x,y:((x*R_+145)*100,(mer(72)-y*R_)*100)
def grade(a,s=1.22,gm=.92):
    f=a.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*s;return (255*(f/255).clip(0,1)**gm).astype(np.uint8)
# detail map: remove the two seam lines on the water
w=C.max(2);m=np.zeros(C.shape[:2],np.uint8);m[1880:1960,1400:]=(w[1880:1960,1400:]<28)*255;m[0:500,1240:1270]=(C[0:500,1240:1270].astype(int).sum(2)<cv2.blur(C[0:500,1240:1270],(25,1)).astype(int).sum(2)-40)*255
C1=cv2.inpaint(C,cv2.dilate(m,np.ones((5,5))),4,cv2.INPAINT_TELEA);
for (a,b,c_,d,ax) in((1870,1970,1380,3072,0),(0,470,1225,1285,1)):
    q=C1[a:b,c_:d].astype(np.float32);bl=cv2.blur(q,(1,41) if ax==0 else (41,1));mm=((bl.sum(2)-q.sum(2))>16).astype(np.uint8)*255;C1[a:b,c_:d]=cv2.inpaint(C1[a:b,c_:d],cv2.dilate(mm,np.ones((5,5))),5,cv2.INPAINT_TELEA)
C1=cv2.convertScaleAbs(C1,alpha=.80);cv2.imwrite('L_c.png',grade(C1,1.35,.95))
# region map: one clean lake
P=np.array([(1287,-9),(1305,60),(1335,110),(1354,150),(1354,235),(1350,300),(1372,385),(1395,470),(1420,505),(1452,520),(1470,550),(1482,600),(1485,640),(1510,668),(1545,695),(1545,-9)])*2
k=np.zeros(M.shape[:2],np.uint8);cv2.fillPoly(k,[np.int32(P)],255);k[(M.min(2)>225)&(np.arange(M.shape[1])[None]>2540)&(np.arange(M.shape[0])[:,None]<140)]=255;k[:100,2560:]=255
# purple water inside the coast strip too
hs=M.astype(int);wat=((hs[...,0]>hs[...,2]+18)).astype(np.uint8);wat[:,:2700]=0;wat=cv2.morphologyEx(wat,cv2.MORPH_OPEN,np.ones((7,7)));d=np.zeros_like(wat);n,lb,st,_=cv2.connectedComponentsWithStats(wat);[d.__setitem__(lb==i,1) for i in range(1,n) if st[i,4]>60000];d[1040:]=0
col=np.float32([118,72,40]);rng=np.random.default_rng(1);nz=cv2.GaussianBlur(rng.normal(size=M.shape[:2]).astype(np.float32),(0,0),40)*160
L=np.full(M.shape,col,np.float32)+nz[...,None]*.6
kk=cv2.GaussianBlur(cv2.resize(k,None,fx=.25,fy=.25),(0,0),9);kk=cv2.resize(kk,(M.shape[1],M.shape[0])).astype(np.float32)/255;kk=np.maximum(kk,(k>0)*np.clip(cv2.distanceTransform(k,cv2.DIST_L2,5)/30,0,1))
f=M.astype(np.float32);prp=(d>0)&(np.arange(M.shape[1])[None]>2776);prp=cv2.GaussianBlur(prp.astype(np.float32),(0,0),2.5);kk=np.maximum(kk,prp*.8)[...,None]
f=f*(1-kk)+L*kk;cv2.imwrite('L_m.png',grade(f.clip(0,255).astype(np.uint8),1.35,.90))
k_=3072/1400
R=[(x*k_,y*k_) for x,y in[(1330,520),(1100,506),(985,505),(900,504),(800,503),(755,503),(690,508),(640,503),(580,497)]]+[(1130,1100),(1075,1135),(1010,1150),(880,1155),(770,1145),(705,1165),(645,1190),(618,1205),(612,1300),(613,1430),(622,1530),(635,1610),(650,1700),(668,1745),(695,1800),(715,1880)]+[(x*k_,y*k_) for x,y in[(332,900),(338,960),(342,1000),(343,1080),(343,1130),(335,1180),(318,1220),(280,1255),(250,1290),(230,1330),(205,1370)]]
c2=lambda p:(-9757700+p[0]*3,5147616-p[1]*3);m2=lambda p:(-9826000+p[0]*28,5154512-p[1]*28)
A=[(1500+x,300+y) for x,y in[(985,268),(930,290),(870,315),(700,385),(600,425),(480,490),(390,520),(340,545),(290,590),(255,630),(215,700),(180,760),(140,810),(90,860),(40,905),(0,935)]]+[(680+x,1200+y) for x,y in[(800,45),(700,105),(640,150),(600,185),(520,220),(430,265),(330,310),(270,335),(200,365),(165,405),(155,450),(148,520),(140,620),(130,720),(118,790),(90,830),(75,860),(65,950),(50,1080)]]
W=[c2(p) for p in R]+[m2(p) for p in A]
from scipy.interpolate import splprep,splev
def sm(P,s=0):
    P=np.array(P);t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];o=[];u=np.linspace(0,t[-1],int(t[-1]/90))
    a=np.c_[np.interp(u,t,P[:,0]),np.interp(u,t,P[:,1])];k=np.hanning(9);k/=k.sum()
    b=np.pad(a,((4,4),(0,0)),'edge');return np.c_[np.convolve(b[:,0],k,'valid'),np.convolve(b[:,1],k,'valid')]
S=sm(W);PP=np.array([PXm(*p) for p in S])
idx=lambda q:int(np.argmin(np.hypot(*(S-np.array(q)).T)))
mk=dict(lock=idx(c2((800*k_,503*k_))),fork=idx(c2((618,1205))),damen=idx(m2((1500+870,315+300))),lockport=idx(m2((755,2060))))
O=json.load(open('../v13/geo13.json'));RT=np.array(O['RT']);e=PP[-1];j=int(np.argmin(np.hypot(*(RT-e).T)));down=RT[j+1:O['MK']['sea']]
c=.7465;print(mk,'canal miles',np.hypot(*np.diff(S[mk['damen']:mk['lockport']],axis=0).T).sum()*c/1609.3,'pts',len(PP),len(down),np.hypot(*(down[0]-e)))
json.dump(dict(R=PP.tolist(),MK=mk,DOWN=down.tolist(),BC=[*PXm(-9757700,5147616),*PXm(-9757700+9216,5147616-9216)],BM=[*PXm(-9826000,5154512),*PXm(-9826000+86016,5154512-64512)],INT=PXm(*c2((1235*k_,640*k_)))),open('geo14.json','w'))
a=cv2.imread('L_c.png');cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(a,(1100,1100),interpolation=cv2.INTER_AREA),cv2.resize(cv2.imread('L_m.png'),(1466,1100),interpolation=cv2.INTER_AREA)]))
# photos
def crop(h,x0,y0,x1,y1):return g(h)[y0:y1,x0:x1]
def join(a,b,dy):A_=g(a);B_=g(b);return np.vstack([A_[:dy],B_])
for n,im in(('ph_elev',join('29552453','a5cadce7',400)[8:1194,20:1240]),('ph_can',join('b41d929e','8107b20b',130)[4:744,4:1250]),('ph_dig',crop('cdce3a08',8,10,533,620)),('ph_lock',join('90921aa5','2e247366',208)[:835,:1236]),('ph_bub',crop('4cfe3053',8,8,656,610)),('ph_gate',np.vstack([g('8228f2bd')[:240],g('5efa2125')])[0:790,88:1160])):
    cv2.imwrite(n+'.png',im);print(n,im.shape)
