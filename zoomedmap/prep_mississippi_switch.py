import cv2,json,math,numpy as np
from base20 import g
from skimage.graph import route_through_array
A=cv2.imread('a0.png');Cc=cv2.imread('c0.png');Wd=np.vstack([g('9e6f499d'),g('2bb581b6')]);h,w=A.shape[:2]
R=156543.033928/2048;X=lambda lo:lo*20037508.342789/180;Y=lambda la:6378137*math.log(math.tan(math.pi/4+la*math.pi/360));x0,y0=X(-92.12),Y(31.27);P=lambda lo,la:((X(lo)-x0)/R,(y0-Y(la))/R)
def gr(a,s,gm,sc=1.):
    f=a.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*s;return 255*(f.clip(0,255)/255)**gm*sc
wx,wy=P(-94.6,34.6);G=gr(Wd,1.05,.62,.95)
blue=((Wd[...,0].astype(int)-Wd[...,2])>28).astype(np.uint8);blue=cv2.morphologyEx(blue,cv2.MORPH_OPEN,np.ones((3,3)))
G=G.clip(0,255).astype(np.uint8);cv2.imwrite('L_w.png',cv2.copyMakeBorder(G,0,256,0,0,cv2.BORDER_REPLICATE))
M=np.float32([[8,0,wx],[0,8,wy]]);big=cv2.warpAffine(G,M,(w,h),flags=cv2.INTER_CUBIC).astype(np.float32);bm=cv2.warpAffine(cv2.GaussianBlur(blue*255,(0,0),.8),M,(w,h),flags=cv2.INTER_CUBIC).astype(np.float32)/255
F=json.load(open('/home/claude/v12/st500.json'));F=F.get('features',F);land=np.zeros((h,w),np.uint8)
for f in F:
    if f['properties']['NAME'] in('Louisiana','Mississippi'):
        for p in (f['geometry']['coordinates'] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates']]):cv2.fillPoly(land,[np.int32([P(*q[:2]) for q in p[0]])],255)
hole=cv2.dilate((np.abs(A.astype(int)-[68,51,34]).max(2)<3).astype(np.uint8),np.ones((5,5)))
sea=np.maximum(1-cv2.GaussianBlur(land,(0,0),4)/255.,np.clip(bm*2-.5,0,1));sea=np.maximum(sea,cv2.GaussianBlur(hole*255,(0,0),3)/255.).astype(np.float32)[...,None]
lk=np.zeros((h,w),np.uint8)
for q in([(612,455),(640,420),(665,385),(700,369),(745,382),(782,417),(838,432),(862,458),(842,480),(818,482),(800,506),(770,521),(735,528),(695,523),(655,509),(622,485)],[(556,428),(575,405),(600,392),(627,400),(628,420),(618,440),(605,464),(575,466),(555,455)],[(822,480),(845,482),(866,470),(868,495),(845,500),(822,496)]):cv2.fillPoly(lk,[np.int32(np.array(q)*4)],255)
sea=np.maximum(sea,(cv2.GaussianBlur(lk,(0,0),9)/255.)[...,None]).astype(np.float32)
sm8=lambda a,s:cv2.resize(cv2.GaussianBlur(cv2.resize(a,(w//8,h//8),interpolation=cv2.INTER_AREA),(0,0),s),(w,h),interpolation=cv2.INTER_LINEAR)
B=gr(A,1.12,.84);ln_=1-sea;wt=sm8(ln_[...,0],16)[...,None]+1e-3;lo=sm8(B*ln_,16)/wt;ref=sm8(big*ln_,16)/wt;ref=ref*np.float32([.95,1.10,.98])
L=(B-lo)*1.05+lo*.35+ref*.65;isb=np.clip((big[...,0]-big[...,2]-20)/50,0,1)[...,None];big=big*isb+np.float32([172,132,66])*(1-isb);blu=big*np.float32([1.0,1.0,.8]);O=L*ln_+blu*sea;cv2.imwrite('L_a.png',O.clip(0,255).astype(np.uint8))
c=gr(Cc,1.2,.86);lo=cv2.GaussianBlur(cv2.resize(c,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),26);lo=cv2.resize(lo,(c.shape[1],c.shape[0]));cv2.imwrite('L_c.png',((c-lo)*.9+lo*.45+np.float32([62,104,84])*.55).clip(0,255).astype(np.uint8))
# USGS river lines
K=np.zeros((1920,2304,3),np.uint8)
for j,r in enumerate((('1cd6f705','e9679f2b'),('40a727bb','14a37927'),('e04223d8','7131491f'))):
    for i,q in enumerate(r):t=g(q)[:640,:1152];K[j*640:j*640+640,i*1152:i*1152+1152]=t
def route(m,pts):
    cst=np.where(m,1.,60.);o=[]
    for a,b in zip(pts,pts[1:]):t,_=route_through_array(cst,(int(a[1]),int(a[0])),(int(b[1]),int(b[0])),fully_connected=True,geometric=True);o+=[(x*2.,y*2.) for y,x in t]
    return o
def sm(P_,st=8,n=9):
    P_=np.array(P_,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))];P_=P_[np.r_[True,np.diff(t)>0]];t=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))];u=np.linspace(0,t[-1],int(t[-1]/st));q=np.c_[np.interp(u,t,P_[:,0]),np.interp(u,t,P_[:,1])];k=np.hanning(n+2)[1:-1];k/=k.sum();e=n//2;q=np.pad(q,((e,e),(0,0)),'reflect',reflect_type='odd');return np.c_[np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')]
b_,g_,r_=[K[...,i].astype(int) for i in range(3)];red=(r_>110)&(b_<90);grn=(g_>110)&(r_<90)&(b_<90);cy=(g_>110)&(b_>110)&(r_<90)
MS=route(red,[(430,1),(672,690),(1152+462,1175),(1152+933,1280+495)]);MS+=[P(-89.35,29.02),P(-89.42,28.94)]
AT=route(grn,[(270,212),(351,766),(491,1164)])+route(grn,[(542,1236),(655,1318),(619,1511)])+[P(-91.29,29.50),P(-91.36,29.40),P(-91.42,29.30)]
TE=route(cy,[(73,548),(222,1062),(653,1308)])
cx,cy0=P(-91.72,31.16);cc=lambda x,y:(cx+x/8.,cy0+y/8.);OR=[cc(*p) for p in((1430,900),(1290,820),(1190,960),(1110,1170),(990,1262),(600,1300),(250,1296),(120,1300),(45,1380),(5,1510))]
ne=[f for f in json.load(open('ne_10m_rivers_lake_centerlines.geojson'))['features'] if f['properties'].get('name')=='Bayou Lafourche'][0]['geometry'];LF=[P(*p[:2]) for p in (ne['coordinates'] if ne['type']=='LineString' else ne['coordinates'][0])]
S=dict(MS=sm(MS),AT=sm(OR+AT),TE=sm(TE),LF=sm(LF),OR=sm(OR,2,9),C0=[cx,cy0],W0=[wx,wy],GATE=cc(1168,975),NO=P(-90.065,29.95),BR=P(-91.19,30.45),MC=P(-91.21,29.69))
json.dump({k:np.round(np.array(v,float),2).tolist() for k,v in S.items()},open('geo20.json','w'))
v=cv2.resize(O.clip(0,255).astype(np.uint8),(w//4,h//4),interpolation=cv2.INTER_AREA)
for k,q in(('MS',(255,140,0)),('AT',(0,200,255)),('TE',(255,255,255)),('LF',(200,200,255))):cv2.polylines(v,[np.int32(np.array(S[k])/4)],False,q,2)
z=cv2.resize(cv2.imread('L_c.png'),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);cv2.polylines(z,[np.int32((np.array(S['OR'])-[cx,cy0])*2)],False,(0,200,255),2);cv2.polylines(z,[np.int32((np.array(S['MS'])-[cx,cy0])*2)],False,(255,140,0),2);y=np.zeros((v.shape[0],v.shape[1]+z.shape[1],3),np.uint8);y[:,:v.shape[1]]=v;y[:z.shape[0],v.shape[1]:]=z;cv2.imwrite('/tmp/v.jpg',y)
for n,q in(('ph_gate','7b60bfde'),('ph_gate2','b7f4fa16'),('ph_flood','99cb9b48'),('ph_no','d48f246f'),('ph_fisk','23f676df')):cv2.imwrite(n+'.png',g(q)[4:830,4:1204 if n=='ph_flood' else 1380])
print({k:len(v) for k,v in S.items()},S['GATE'],S['NO'],S['MS'][0],S['MS'][-1])
