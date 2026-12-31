# Real 3D valley of the Tehri dam (heights are from before the lake was filled) + a cut-open model of the dam
from land3d import *
import heapq,os
_M=KIT+'data/s11maps/';PX=16.486                                 # metres per height pixel
_z=np.load(_M+'th13.npz')['z'].astype(np.float32);HH,WW=_z.shape;HH=HH//2*2;WW=WW//2*2;_z=_z[:HH,:WW]
YA=405.                                                          # dam axis
def _carve(z):                                                   # take out the half-built dam that is in the height data
    P=np.array([(335,360),(335,372),(342,380),(351,390),(352,405),(352,420),(351,432),(346,440),(341,450),(336,458),(334,466)],float);y,x=np.mgrid[0:HH,0:WW].astype(np.float32);px=np.interp(y,P[:,1],P[:,0]);bed=np.interp(y,[360,466],[626,612]);d=np.abs(x-px);f=bed+np.maximum(0,d-3.2)*PX*.60;m=np.clip(np.minimum(y-368,462-y)/6,0,1);return z*(1-m)+np.minimum(z,f)*m
ZV=_carve(cv2.GaussianBlur(cv2.medianBlur(_z,3),(0,0),.7))
def _route(a,b):
    Q=[(0.,a)];C_={a:0.};F={}
    cost=np.maximum(ZV-585,1)**2.2/3000+.2
    while Q:
        d,p=heapq.heappop(Q)
        if p==b:break
        if d>C_[p]:continue
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)):
            q=(p[0]+dx,p[1]+dy)
            if 0<=q[0]<WW and 0<=q[1]<HH:
                n=d+cost[q[1],q[0]]*math.hypot(dx,dy)
                if n<C_.get(q,1e18):C_[q]=n;F[q]=p;heapq.heappush(Q,(n,q))
    o=[b]
    while o[-1]!=a:o.append(F[o[-1]])
    o=np.array(o[::-1],float);k=9;p=np.pad(o,((k,k),(0,0)),'edge');return np.stack([np.convolve(p[:,i],np.ones(2*k+1)/(2*k+1),'valid') for i in(0,1)],1)
_f=KIT+'data/s11maps/rivers.npz'
if not os.path.exists(_f):
    a=(int(ZV[0,:260].argmin()),0);b=(int(ZV[-1].argmin()),HH-1);R1=_route(a,b);e=(WW-1,int(ZV[380:560,-1].argmin())+380);q=R1[np.abs(R1[:,1]-372).argmin()];R2=_route(e,(int(q[0]),int(q[1])));np.savez(_f,a=R1,b=R2)
_q=np.load(_f);BHA,BHI=_q['a'],_q['b']
def rib(P,w,sz=2):                                               # soft river mask on the texture grid
    m=np.zeros((HH*sz,WW*sz),np.uint8);cv2.polylines(m,[(P*sz*8).astype(np.int32)],False,255,max(1,int(w*sz)),cv2.LINE_AA,3);return cv2.GaussianBlur(m,(0,0),.8).astype(np.float32)/255
_r=np.random.default_rng(4)
def _ns(s,h,w):q=cv2.GaussianBlur(_r.normal(size=(int(h//max(1,s/3))+2,int(w//max(1,s/3))+2)).astype(np.float32),(0,0),min(s,3));return cv2.resize(q/q.std(),(w,h),interpolation=cv2.INTER_CUBIC)
SZ=4                                                             # texture is 4x the height grid (about 4 m)
Z2=cv2.resize(ZV,(WW*2,HH*2),interpolation=cv2.INTER_CUBIC)      # mesh is 2x
TH_,TW_=HH*4,WW*4
def _tex():
    a=cv2.imread(_M+'t14.png')[:HH*2,:WW*2].astype(np.float32);b,g,r=[cv2.GaussianBlur(a,(0,0),2)[...,i] for i in range(3)]
    lake=((ZV<845)).astype(np.uint8);n_,lb=cv2.connectedComponents(lake);lake=(lb==lb[350,335]).astype(np.uint8);lake[425:]=0;lake=cv2.dilate(cv2.resize(lake,(WW*2,HH*2),interpolation=cv2.INTER_NEAREST),np.ones((9,9)));lake=np.maximum(lake,0);yy=np.arange(HH*2)[:,None]
    dm=np.zeros_like(lake);dm[720:950,620:790]=1;m=np.maximum(lake,dm)
    fill=None
    for fl,dy in((1,520),(1,-520),(1,820),(0,700),(0,-700),(-1,0)):
        s=a[:,::-1] if fl==1 else a[::-1] if fl==0 else a[::-1,::-1];ms=m[:,::-1] if fl==1 else m[::-1] if fl==0 else m[::-1,::-1];s=np.roll(s,dy,0);ms=np.roll(ms,dy,0)
        if fill is None:fill=s.copy();bad=ms.astype(bool)
        else:u=bad&(ms==0);fill[u]=s[u];bad&=ms.astype(bool)
    k=cv2.GaussianBlur(m.astype(np.float32),(0,0),5)[...,None];a=a*(1-k)+fill*k
    a=255*(a/255)**.74;l=a.mean(2,keepdims=True);a=l+(a-l)*1.45;a=a*np.float32([.92,1.05,1.0]);a=cv2.resize(a,(TW_,TH_),interpolation=cv2.INTER_CUBIC)
    z=cv2.resize(ZV,(TW_,TH_),interpolation=cv2.INTER_CUBIC);gy,gx=np.gradient(cv2.GaussianBlur(z,(0,0),2)/PX*4);sl=np.hypot(gx,gy);sh=np.clip((1-gx*.75-gy*.65)/np.sqrt(1+sl*sl),.40,1.45)
    flat=np.clip((.32-sl)/.2,0,1)*np.clip((800-z)/60,0,1);n1,n2,n3=_ns(14,TH_,TW_),_ns(4,TH_,TW_),_ns(1.2,TH_,TW_)
    fld=np.where((n1>0)[...,None],np.float32([70,150,120]),np.float32([92,168,190]));a=a*(1-flat[...,None]*.55)+fld*flat[...,None]*.55
    tr=np.clip((_ns(2.2,TH_,TW_)-.75+.35*n2)*1.5,0,1)*(1-flat*.6);a=a*(1+.07*n2+.05*n3)[...,None];a=a*(1-tr[...,None]*.55)+np.float32([34,70,48])*tr[...,None]*.55
    rk=np.clip((sl-.85)/.4,0,1)[...,None]*.45;a=a*(1-rk)+np.float32([128,140,150])*(1+.12*n2+.1*n3)[...,None]*rk
    return (a*(.36+.68*sh[...,None])).clip(0,255),z
_c=KIT+'data/s11maps/tex.npz'
if not os.path.exists(_c):_a,_zz=_tex();np.savez(_c,a=_a.astype(np.uint8))
TXB=np.load(_c)['a'];ZT=cv2.resize(ZV,(TW_,TH_),interpolation=cv2.INTER_CUBIC)
RV=np.maximum(cv2.resize(rib(BHA,2.6),(TW_,TH_)),cv2.resize(rib(BHI,1.9),(TW_,TH_)));_yt,_xt=np.mgrid[0:TH_,0:TW_].astype(np.float32);_yt/=4;_xt/=4
_bed=np.maximum(cv2.resize(rib(BHA,4.6),(TW_,TH_)),cv2.resize(rib(BHI,3.6),(TW_,TH_)));NF=_ns(2,TH_,TW_)
GRV=np.float32([150,176,190])*(1+.08*NF)[...,None];RWC=np.float32([188,140,52])
DRYM=np.clip((_yt-374)/3,0,1)*np.clip((452-_yt)/4,0,1)           # part of the river that dries up
_l=(ZV<831).astype(np.uint8);_n,_lb=cv2.connectedComponents(_l);_ok=(np.arange(HH)[:,None]<YA+2)|(np.arange(WW)[None]>420);_l=(_l&_ok).astype(np.uint8);_n,_lb=cv2.connectedComponents(_l);BAS=(_lb==_lb[350,335]).astype(np.uint8);OK2=cv2.resize(_ok.astype(np.uint8),(WW*2,HH*2),interpolation=cv2.INTER_NEAREST)>0;OK4=cv2.resize(_ok.astype(np.uint8),(WW*4,HH*4),interpolation=cv2.INTER_NEAREST)>0
BA2=cv2.dilate(cv2.resize(BAS,(WW*2,HH*2),interpolation=cv2.INTER_NEAREST),np.ones((5,5)));BA4=cv2.dilate(cv2.resize(BAS,(TW_,TH_),interpolation=cv2.INTER_NEAREST),np.ones((9,9)))
def prof(y,top=839.5):                                           # height of the dam at map row y
    d=(y-YA)*PX;return top-np.where(d<0,np.maximum(0,-d-12.5)/2.35,np.maximum(0,d-12.5)/2.0)
def damz(x,y,h):p=np.minimum(prof(y),h);return np.where((x>312)&(x<402)&(y>362)&(y<440),p,-1e4)
def cofz(x,y,h):d=np.abs(y-371)*PX;return np.where((x>318)&(x<360)&(y>360)&(y<384),h-np.maximum(0,d-8)/1.7,-1e4)
y2,x2=np.mgrid[0:HH*2,0:WW*2].astype(np.float32);y2/=2;x2/=2
ROI4=(slice(355*4,445*4),slice(308*4,406*4))
_mc={}
def state(dam=0,cof=0,dry=0.,lake=0):                            # heights of the tops in metres above sea level; 0 = not there
    k=(round(dam),round(cof),round(dry,2),round(lake))
    if k in _mc:return _mc[k]
    if len(_mc)>2:_mc.clear()
    Z=Z2.copy();T=TXB.astype(np.float32) if 0 else TXB.copy()
    # river and gravel bed
    s=(slice(None),slice(None));w=RV*(1-dry*DRYM);b=np.clip(_bed*.8-w,0,1);idx=_bed>.01
    t=T[idx].astype(np.float32);t=t*(1-b[idx][:,None])+GRV[idx]*b[idx][:,None];ww=w[idx][:,None]*.95;t=t*(1-ww)+RWC*(1+.04*NF[idx])[:,None]*ww;T[idx]=t.clip(0,255)
    for h,fn,col in((cof,cofz,(120,150,172)),(dam,damz,(150,168,182))):
        if h>0:
            Z=np.maximum(Z,fn(x2,y2,h));R=ROI4;zd=fn(_xt[R],_yt[R],h);z0=ZT[R];m=np.clip((zd-z0)/2.+.2,0,1)[...,None]
            up=_yt[R]<YA;lit=np.where(up,.80,1.10);top=(prof(_yt[R])>h) if fn is damz else (zd>h-1);lit=np.where(top,1.28,lit);ln=.5+.5*np.sin(zd*2*math.pi/13.);lit=lit*(1-.16*(ln>.86)*(~top));c_=np.float32(col)*(lit*(1+.09*NF[R]))[...,None]
            if fn is damz:
                d=(_yt[R]-YA)*PX
                if h<838:q=((np.abs(d+4)<13+(839-h)*.16)&top)[...,None];c_=np.where(q,np.float32([62,98,150])*(1+.06*NF[R])[...,None],c_)
                else:q=(np.abs(d)<9)[...,None];c_=np.where(q,np.float32([84,84,88]),c_)
            T[R]=(T[R]*(1-m)+c_*m).clip(0,255)
    if lake>0:
        m=(BA2>0)&(Z<lake)&OK2;Z[m]=lake;dp=lake-ZT
        if dam>0:dp[ROI4]=np.minimum(dp[ROI4],lake-damz(_xt[ROI4],_yt[ROI4],dam))
        a=np.clip(dp/3.,0,1)*(BA4>0)*OK4;i=a>.01;sh=np.clip(dp[i]/70,0,1)[:,None];wc=(np.float32([172,150,60])*(1-sh)+np.float32([150,98,22])*sh)*(1+.035*NF[i])[:,None];q=a[i][:,None]*.96;T[i]=(T[i]*(1-q)+wc*q).clip(0,255)
    M=[T]+[np.ascontiguousarray(cv2.resize(T,(TW_>>i,TH_>>i),interpolation=cv2.INTER_AREA)) for i in(1,2)];_mc[k]=(np.ascontiguousarray(Z.astype(np.float32)),M);return _mc[k]
ZSC=1/PX*2*1.12;_P=P3(Z2,TXB,ZSC,haze=(232,214,194),sky=((176,120,60),(240,220,196)))
def tv(t,st,*k):                                                  # k: time, x, y (height-map pixels), angle, distance, height, focal, horizon
    x,y,a,d,h,f,ho=K(t,*k);x*=2;y*=2;d*=2;h*=2;a=math.radians(a);_P.Z,_P.T=state(**st);cx,cy=x+d*math.cos(a),y+d*math.sin(a);base=620*ZSC;return _P.view(cx,cy,max(base+h,_P.H(clip(cx,0,WW*2-2),clip(cy,0,HH*2-2))*ZSC+10),x,y,f,ho)
def tp(v,x,y,up=0,h=None):return v(x*2,y*2,up,h)
