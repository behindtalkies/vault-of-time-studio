from land3d import *
_sn=None
def _noise():
    global _sn
    if _sn is None:
        g=np.random.default_rng(4).normal(size=(512,512)).astype(np.float32);_sn=sum(cv2.GaussianBlur(np.tile(g,(3,3)),(0,0),s)[512:1024,512:1024]*s*1.5 for s in(2,5,11));_sn/=np.abs(_sn).max()
    return _sn
def sea(f,v,lev,t,deep=(118,58,10),shal=(196,170,70),k=520.,ripple=.10,rs=.35,foam=1.):
    """water surface at height lev (metres) over a P3 view already drawn; k = metres of water that hide the ground"""
    zl=lev*v.zs;dz=v.cz-zl
    if dz<=0:return f
    yy=np.arange(H,dtype=np.float32)[:,None]-v.hor;xx=(np.arange(W,dtype=np.float32)[None]-W/2)/v.f
    dw=np.where(yy>.5,dz*v.f/np.maximum(yy,.5),1e9);dw=np.broadcast_to(dw,(H,W))
    wx=v.cx+dw*v.fx-dw*xx*v.fy;wy=v.cy+dw*v.fy+dw*xx*v.fx;zz=cv2.remap(v.Z,wx.astype(np.float32),wy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);dep=np.maximum(0,lev-zz);u=(v.D>dw*.985-2)&(dw<9000)&(dep>.5);dep=np.where(u,dep,0);a=(1-np.exp(-dep/k))[...,None];n=_noise();s=rs*4
    mp=lambda o,q:cv2.remap(n,((wx*s*q+o*t*9)%512).astype(np.float32),((wy*s*q-o*t*6)%512).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    r=(mp(1,1)+mp(-1.3,1.9))*.5;far=np.clip(1-dw/2600,0,1);r=r*far
    c=np.float32(shal)*(1-a**.6)+np.float32(deep)*a**.6;c=c*(1+ripple*3*r[...,None])+255*np.clip(r-.33,0,1)[...,None]*.9
    hz=np.clip((dw-1700)/3000,0,1)[...,None]*.85;c=c*(1-hz)+np.float32(v.haze)*hz
    b=np.clip(.30+.70*a,0,1);g=f[...,:3].astype(np.float32);g=np.where(u[...,None],g*(1-b)+c*b,g)
    if foam:e=(np.exp(-np.abs(dep-10)/26)*u*far)[...,None]*foam*.75;g=g*(1-e)+255*e
    f[...,:3]=g.clip(0,255);return f
def far(f,v,a=2300,b=3300,top=(190,112,44)):
    """clean sky and mist where the map ends"""
    y=np.clip(np.arange(H,dtype=np.float32)/max(200,v.hor+230),0,1)[:,None];g=(np.float32(top)*(1-y)+np.float32(v.haze)*y)[:,None,:];m=np.clip((v.D-a)/(b-a),0,1);m=np.maximum(m,(np.arange(H)[:,None]<v.hor))[...,None];m=m*m*(3-2*m);f[...,:3]=(f[...,:3]*(1-m)+g*m).clip(0,255);return f
