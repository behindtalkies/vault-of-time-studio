import cv2,numpy as np,json
from base23 import *
MPP=18.66;EX=1.35
Z=np.load('z1.npy').clip(-5,1800);A=cv2.imread('a0.png').astype(np.float32);C=cv2.imread('c0.png').astype(np.float32);n=1254
a=cv2.GaussianBlur(A,(0,0),3);b,g_,r=a[...,0],a[...,1],a[...,2];Zu=cv2.resize(Z,(2508,2508),interpolation=cv2.INTER_LINEAR)
def seed(m,P):
    k,l=cv2.connectedComponents(m);return np.isin(l,[l[y,x] for x,y in P if l[y,x]>0]).astype(np.uint8)
def poly(P,m=None):
    m=np.zeros((2508,2508),np.uint8) if m is None else m;cv2.fillPoly(m,[np.int32(P)],1);return m
o=lambda i,j,P:[(x+1254*i,y+627*j) for x,y in P]
c_=((r-b>9)&(r>g_-5)&(a.max(2)<190)).astype(np.uint8);c_[:,:1540]=0;c_=cv2.morphologyEx(c_,cv2.MORPH_OPEN,np.ones((9,9)))
F1=poly(o(1,1,[(325,522),(318,490),(306,440),(312,405),(370,358),(480,303),(560,252),(620,212),(700,152),(785,92),(830,100),(862,85),(868,25)])+o(1,0,[(900,620),(950,572),(985,556),(1100,556),(1190,585),(1254,600)])+o(1,1,[(1254,140),(1225,150),(1150,178),(1080,212),(1010,262),(900,338),(800,388),(700,442),(640,488),(600,492),(520,516),(490,496),(440,508),(400,506),(350,528)]))
F2=poly(o(1,2,[(1068,0),(1000,70),(930,140),(865,190),(820,272),(765,350),(700,430),(640,522),(580,580),(556,627)])+o(1,3,[(540,60),(530,150),(500,300),(700,420),(800,400),(860,320),(960,230),(1030,215),(1065,60)])+o(1,2,[(1060,627),(1080,540),(1100,440),(1180,340),(1254,290),(1254,0)]))
F2[1881-100:1881,2014:2114]=0
near=cv2.dilate(np.maximum(F1,F2),np.ones((41,41)));w=np.maximum(np.maximum(F1,F2),c_*near);w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((9,9)));w=cv2.morphologyEx(w,cv2.MORPH_OPEN,np.ones((9,9)))
lk=poly(o(0,1,[(840,412),(900,392),(940,388),(975,420),(982,455),(1040,505),(1110,580),(1140,627)])+o(0,2,[(1192,5),(1202,60),(1228,110),(1220,170),(1190,195),(1150,192),(1130,165),(1095,155),(1115,95),(1080,65),(1030,20),(990,0)])+o(0,1,[(975,615),(920,590),(905,540),(865,490),(840,470)]))
v=A.copy();v[w>0]=v[w>0]//2+[120,40,0];v[lk>0]=v[lk>0]//2+[0,40,120];cv2.imwrite('/tmp/w.jpg',cv2.resize(v,(900,900)))
W_=np.maximum(cv2.GaussianBlur(w*255,(0,0),2),cv2.GaussianBlur(lk*255,(0,0),2)).astype(np.float32)[...,None]/255
def gr(x,s=1.5,gm=.72):
    l=x.mean(2,keepdims=True);x=l+(x-l)*s;return 255*(x.clip(0,255)/255)**gm
wl=cv2.resize(w,(n,n),interpolation=cv2.INTER_AREA);ll=cv2.resize(lk,(n,n),interpolation=cv2.INTER_AREA);dw=cv2.dilate(wl,np.ones((9,9)));dl=cv2.dilate(ll,np.ones((9,9)))
# heights beside the water are bad in the source too: ramp up from the shore
ds=cv2.distanceTransform((1-wl).astype(np.uint8),cv2.DIST_L2,5);dk=cv2.distanceTransform((1-ll).astype(np.uint8),cv2.DIST_L2,5);Z=np.minimum(Z,3+ds*16);Z=np.minimum(Z,33+dk*20);Z=np.where(ll>0,31,Z)
Z=np.where(wl>0,0,np.maximum(Z,2.));H=cv2.GaussianBlur(Z.astype(np.float32),(0,0),.7)/MPP*EX;H[wl>0]=0;H[ll>0]=31/MPP*EX
def shade(H,s,k=1.):
    U=cv2.resize(H,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)*s;gx=cv2.Sobel(U,cv2.CV_32F,1,0,ksize=3)/8*k;gy=cv2.Sobel(U,cv2.CV_32F,0,1,ksize=3)/8*k;q=np.sqrt(1+gx*gx+gy*gy);L=np.array([.55,.35,.62]);L/=np.linalg.norm(L);return (.50+.72*np.clip((gx*L[0]+gy*L[1]+L[2])/q,0,1.2))[...,None]
S=gr(A);S=S*np.float32([.92,1.02,1.02]);wc=np.float32([170,128,60])+np.clip((a.mean(2,keepdims=True)-60)*.16,-10,14)
T=(S*(1-W_)*shade(H,2)*1.06+wc*W_).clip(0,255).astype(np.uint8)
np.save('H.npy',H.astype(np.float32));cv2.imwrite('T.png',T)
# town model: 300x300 px of the wide map, 4 times finer
x0,y0=690,440;s=4;sub=np.float32([[1/s,0,x0],[0,1/s,y0]]);fl=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP
HM=cv2.warpAffine(H,sub,(1200,1200),flags=fl)*s;wm=cv2.warpAffine(w*255,np.float32([[1/s*2*.5,0,x0*2],[0,1/s*2*.5,y0*2]]),(2400,2400),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
TM=cv2.warpAffine(gr(A)*np.float32([.92,1.02,1.02]),np.float32([[.25,0,x0*2],[0,.25,y0*2]]),(2400,2400),flags=fl)
c0=(838.6-x0)*s*2,(558.6-y0)*s*2;Cg=gr(C,1.7,.66)*np.float32([.86,1.,1.02]);bc=cv2.GaussianBlur(C,(0,0),2);cw=((bc[...,2]-bc[...,0]>1)&(bc[...,2]>bc[...,1]-12)&(bc.max(2)<92)).astype(np.uint8);cw[330:]=0;cw=cv2.morphologyEx(cw,cv2.MORPH_OPEN,np.ones((7,7)));cw=cv2.morphologyEx(cw,cv2.MORPH_CLOSE,np.ones((23,23)));k,l,st,_=cv2.connectedComponentsWithStats(cw);cw=np.isin(l,[i for i in range(1,k) if st[i,4]>9000]).astype(np.uint8)
cs=cv2.resize(Cg,(627,627),interpolation=cv2.INTER_AREA);cs=cv2.addWeighted(cs,1.5,cv2.GaussianBlur(cs,(0,0),1.5),-.5,0);cwm=cv2.resize(cw*255,(627,627),interpolation=cv2.INTER_AREA)
px,py=int(round(c0[0])),int(round(c0[1]));al=np.clip(np.minimum.outer(np.minimum(np.arange(627),np.arange(627)[::-1]),np.full(627,999))/40.,0,1);al=(np.minimum(al,al.T)).astype(np.float32)[...,None]
loT=cv2.GaussianBlur(TM[py:py+627,px:px+627],(0,0),60);loC=cv2.GaussianBlur(cs,(0,0),60);cs=(cs-loC)*1.05+loC*.6+loT*.45
TM[py:py+627,px:px+627]=TM[py:py+627,px:px+627]*(1-al)+cs*al
wm=wm.astype(np.float32);wm[py:py+627,px:px+627]=wm[py:py+627,px:px+627]*(1-al[...,0])+cwm*al[...,0];wm=cv2.GaussianBlur(wm,(0,0),1.2)[...,None]/255
rng=np.random.default_rng(1);nz=cv2.resize(cv2.GaussianBlur(rng.random((600,600)).astype(np.float32),(0,0),1.5),(2400,2400),interpolation=cv2.INTER_CUBIC);nz=(nz-.5)[...,None]*60
l_=TM.mean(2,keepdims=True);TM=(l_+(TM-l_)*.86);TM=(TM-104)*1.32+92;TM=TM*np.float32([.96,.98,1.05])
TM=TM+nz*(1-wm);TM=TM*(1-wm)*cv2.resize(shade(HM,1),(2400,2400))[...,None]*1.05+np.float32([172,130,62])*wm
wh=cv2.resize(wm,(1200,1200));HM=np.where(wh>.5,0,np.maximum(HM,.6));HM=cv2.GaussianBlur(HM.astype(np.float32),(0,0),1.0)
np.save('HM.npy',HM.astype(np.float32));cv2.imwrite('TM.png',TM.clip(0,255).astype(np.uint8))
for nme,h,c in(('ph_tower','91a9ec05',(4,890,4,1344)),('ph_low','a1eb6446',(4,890,4,1344)),('ph_snow','7c643209',(4,890,4,1344)),('ph_crew','73936b39',(8,900,20,1286)),('ph_in','aafeb36d',(4,890,4,1344)),('ph_train','f6c5162a',(6,726,4,1390)),('ph_gate','7ad06c2b',(4,890,4,1344))):cv2.imwrite(nme+'.png',g(h)[c[0]:c[1],c[2]:c[3]])
print(H.max(),HM.max(),'tower z',HM[624,729])
