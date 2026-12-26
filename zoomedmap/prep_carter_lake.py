import cv2,json,math,numpy as np
from base17 import g
def grade(a,s=1.35,gm=.92):
    f=a.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*s;return (255*(f/255).clip(0,1)**gm).astype(np.uint8)
def up(a,k):o=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(o,(0,0),1.6);return cv2.addWeighted(o,1.45,b,-.45,0)
A=cv2.imread('a0.png');B=cv2.imread('b0.png')
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));R_=180/20037508.342789
PXm=lambda x,y:((x*R_+145)*100,(mer(72)-y*R_)*100)
xc,yc=-10676652,5055211
BA=[*PXm(xc-6270,yc+6270),*PXm(xc+6270,yc-6270)];BB=[*PXm(xc-31350,yc+23512),*PXm(xc+31350,yc-23512)]
cr=lambda P:[(500+1.25*x,500+1.25*y) for x,y in P]                 # crop -> city px
cm=lambda P:[(xc-6270+x*5,yc+6270-y*5) for x,y in cr(P)];bm=lambda P:[(xc-31350+x*25,yc+23512-y*25) for x,y in P]
def sm(P,step=25,n=13):
    P=np.array(P,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,t[-1],int(t[-1]/step));q=np.c_[np.interp(u,t,P[:,0]),np.interp(u,t,P[:,1])];k=np.hanning(n+2)[1:-1];k/=k.sum();h=n//2;q=np.pad(q,((h,h),(0,0)),'reflect',reflect_type='odd');return np.c_[np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')]
m=lambda P:[PXm(*p) for p in P]
N=bm([(1212,0),(1195,40),(1160,90),(1155,130),(1165,190),(1160,250),(1135,310),(1135,360),(1160,410),(1168,460),(1150,510),(1090,545),(1050,580),(1040,627),(1060,667),(1110,712),(1160,745),(1210,760),(1254,759),(1314,755),(1352,764)])
E_=cm([(1120,0),(1190,90),(1245,200),(1272,330),(1280,450),(1262,580),(1205,675),(1110,790),(960,890),(850,950)])
OPEN=cm([(735,975),(688,955),(620,902),(560,852),(600,785),(673,662),(690,540),(705,500),(708,390),(680,342),(590,334),(498,334),(418,340),(289,403),(274,480),(254,545),(254,718),(272,810),(350,880),(453,972),(497,1018),(470,1062)])
CUT=cm([(850,950),(735,985),(640,1002),(560,1022),(500,1050),(470,1062)])
SO=cm([(428,1092),(398,1150),(386,1220),(390,1280)])+bm([(1220,1187),(1245,1254),(1245,1284),(1210,1334),(1180,1394),(1175,1454),(1190,1514),(1230,1559),(1254,1566),(1314,1554),(1404,1544),(1484,1546),(1539,1574),(1559,1619),(1544,1654),(1504,1674),(1444,1662),(1404,1684),(1379,1734),(1379,1794),(1404,1854),(1414,1881)])
OLD=sm(N+E_+OPEN+SO);NOW=sm(N+E_+CUT[1:]+SO);LOOP=sm(E_[-1:]+OPEN)
CUTP=sm(CUT,15,9)
TOWN=sm(cm([(676,950),(620,902),(560,852),(600,785),(673,662),(690,540),(705,500),(708,390),(680,342),(590,334),(498,334),(418,340),(289,403),(274,480),(254,545),(254,718),(272,810),(350,880),(453,972),(492,1008)]),25,7)
ROAD=sm(cm([(195,1128),(245,1100),(300,1047),(355,997),(453,970),(520,885),(590,798),(655,722),(707,660),(742,590),(764,490),(764,425),(750,362),(742,335)]),12,9)
json.dump(dict(BA=BA,BB=BB,OLD=m(OLD),NOW=m(NOW),LOOP=m(LOOP),CUT=m(CUTP),TOWN=m(TOWN),ROAD=m(ROAD),XC=xc,YC=yc),open('geo17.json','w'))
cv2.imwrite('L_b.png',grade(cv2.convertScaleAbs(up(B,1.25),alpha=.86)))
# city picture: one colour of water in the lake and the river (the source photos change exactly at the state line)
hsv=cv2.cvtColor(A,cv2.COLOR_BGR2HSV);k=np.zeros(A.shape[:2],np.uint8)
P=lambda Q:np.int32((np.array(Q)-[xc-6270,yc+6270])/[5,-5])
band=np.zeros_like(k);cv2.polylines(band,[P(LOOP)],False,255,150);cv2.polylines(band,[P(NOW)],False,0,230)
lap=cv2.blur(cv2.convertScaleAbs(cv2.Laplacian(cv2.cvtColor(A,cv2.COLOR_BGR2GRAY),cv2.CV_16S)),(17,17));w=((lap<7)&(band>0)).astype(np.uint8);w=cv2.morphologyEx(w,cv2.MORPH_OPEN,np.ones((13,13)));n,lb,st,_=cv2.connectedComponentsWithStats(w);keep=np.isin(lb,[i for i in range(1,n) if st[i,4]>9000]);w=cv2.GaussianBlur(cv2.dilate(keep.astype(np.uint8),np.ones((9,9)))*255,(0,0),3)[...,None]/255.
A2=(A*(1-w*.72)+np.float32([96,84,52])*w*.72).astype(np.uint8);cv2.imwrite('L_a.png',grade(cv2.convertScaleAbs(up(A2,1.5),alpha=.84)))
# 1870s look: same land, faded to old paper, no water at the neck
gr=cv2.cvtColor(cv2.bilateralFilter(A,9,40,9),cv2.COLOR_BGR2GRAY).astype(np.float32);gr=cv2.GaussianBlur(gr,(0,0),24);base=np.float32([126,170,190])[None,None]*(.90+.34*(gr[...,None]-gr.mean())/128)
rng=np.random.default_rng(3);nz=sum(cv2.GaussianBlur(rng.normal(size=A.shape[:2]).astype(np.float32),(0,0),s)*s*q for s,q in((2,1.),(9,.9),(40,.9)));base+=nz[...,None]*5
rm=np.zeros_like(k);cv2.polylines(rm,[P(NOW)],False,255,190);rm=cv2.GaussianBlur(rm,(0,0),25)[...,None]/255.;flat=np.float32([118,162,180])[None,None]+nz[...,None]*6;o=base*(1-rm)+flat*rm;cv2.imwrite('L_o.png',cv2.resize(o.clip(0,255).astype(np.uint8),None,fx=1.2,fy=1.2))
v=A.copy()
for n_,c in((OLD,(0,255,255)),(NOW,(255,120,0)),(TOWN,(255,255,255)),(ROAD,(0,0,255))):cv2.polylines(v,[P(n_)],False,c,5)
cv2.imwrite('/tmp/v.jpg',np.hstack([cv2.resize(i,(700,700),interpolation=cv2.INTER_AREA) for i in(v,cv2.imread('L_a.png'),cv2.imread('L_o.png'))]))
q=g('6ee574fe')[60:640,4:928];cv2.imwrite('ph_lake.png',q)
cv2.imwrite('ph_ice.png',g('b7e767b4')[34:655,24:955])
