from engine import *
# real 3D land: height map + photo, drawn by terr.c. P3 = one place
import ctypes as ct
_f=ct.POINTER(ct.c_float);_u=ct.POINTER(ct.c_ubyte);_T=ct.CDLL(KIT+'engine/terrw.so')
class P3:
    def __init__(s,Z,tex,zs,mask=None,haze=(214,192,170),sky=((150,96,44),(226,206,184))):
        s.Z=np.ascontiguousarray(Z.astype(np.float32));s.h,s.w=Z.shape;s.zs=zs;s.T=[np.ascontiguousarray(cv2.resize(tex,(s.w*2>>i,s.h*2>>i),interpolation=cv2.INTER_AREA)) for i in range(3)];s.M=np.ascontiguousarray((np.zeros_like(s.Z) if mask is None else mask).astype(np.float32));s.haze=haze;s.sky=sky
    def H(s,x,y):
        x=clip(x,0,s.w-1.01);y=clip(y,0,s.h-1.01);i,j=int(x),int(y);a,b=x-i,y-j;p=s.Z;return (p[j,i]*(1-a)+p[j,i+1]*a)*(1-b)+(p[j+1,i]*(1-a)+p[j+1,i+1]*a)*b
    def view(s,cx,cy,cz,lx,ly,f=1500,hor=430):v=P3.__new__(P3);v.__dict__.update(s.__dict__);v.cx,v.cy,v.cz,v.f,v.hor=cx,cy,cz,f,hor;v.yaw=math.atan2(ly-cy,lx-cx);v.fx,v.fy=math.cos(v.yaw),math.sin(v.yaw);return v
    def __call__(s,x,y,up=0,h=None):  # noqa
        h=s.H(x,y) if h is None else h;a,b=x-s.cx,y-s.cy;d=a*s.fx+b*s.fy;r=-a*s.fy+b*s.fx
        return None if d<3 else (W/2+r/d*s.f,s.hor-((h+up)*s.zs-s.cz)*s.f/d,d)
    def draw(s,t=0,hz=(520,1750),lev=-1e4):
        o=np.empty((H,W,4),np.uint8);k=np.clip(np.arange(H)/max(1,s.hor+40),0,1)[:,None];o[...,:3]=(np.float32(s.sky[0])*(1-k)+np.float32(s.sky[1])*k)[:,None,:];o[...,3]=255;D=np.full((H,W),1e9,np.float32);F=ct.c_float
        _T.render(s.Z.ctypes.data_as(_f),s.w,s.h,*[q.ctypes.data_as(_u) for q in s.T],s.M.ctypes.data_as(_f),F(lev),F(s.cx),F(s.cy),F(s.cz),F(s.yaw),F(s.f),F(s.hor),F(s.zs),F(hz[0]),F(hz[1]),(F*3)(*s.haze),o.ctypes.data_as(_u),D.ctypes.data_as(_f),W,H,F(t));s.D=D;return o
    def line(s,P,up=0,slack=1.02,hh=None):              # visible pieces of a line lying on the land
        o=[];q=[]
        for i,(x,y) in enumerate(P):
            p=s(x,y,up,None if hh is None else hh[i]);ok=p is not None and -300<p[0]<W+300 and -200<p[1]<H+300
            if ok and 0<=p[0]<W and 0<=p[1]<H:ok=s.D[int(p[1]),int(p[0])]>=p[2]/slack-3
            if ok:q.append(p)
            else:
                if len(q)>1:o.append(q)
                q=[]
        if len(q)>1:o.append(q)
        return o
