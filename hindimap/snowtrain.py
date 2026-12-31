# 3D train made of lofted panels, running through a made-up snowy valley (1 unit = 1 metre)
from land3d import *
def _valley(w=700,h=1500):
    r=np.random.default_rng(8);y,x=np.mgrid[0:h,0:w].astype(np.float32);d=np.abs(x-350)
    def n(s,a,k=0):
        q=cv2.GaussianBlur(r.normal(size=(h//4+1,w//4+1)).astype(np.float32),(0,0),s/4);q=cv2.resize(q/q.std(),(w,h),interpolation=cv2.INTER_CUBIC);return q*a
    base=np.clip((d-16)/330,0,1)**1.35;ridge=1-np.abs(n(46,.55))*.8;Z=base*(150+70*n(80,1.))*np.clip(ridge,.25,1.3)+base*n(16,9)+n(26,.7)*np.clip((d-7)/12,0,1)+n(6,.10)
    Z=np.maximum(Z,0);Z=np.where(d<5,0,Z);Z=cv2.GaussianBlur(Z,(0,0),1.0)
    gy,gx=np.gradient(Z);sl=np.hypot(gx,gy);nz=1/np.sqrt(1+sl*sl);lit=np.clip((-gx*.55-gy*.35+.72)*nz,.0,1.2);lit=cv2.resize(lit,(w*2,h*2));sl=cv2.resize(sl,(w*2,h*2));g=r.normal(size=(h*2,w*2)).astype(np.float32)
    rock=np.clip((sl-.95+.12*cv2.GaussianBlur(g,(0,0),3)*3)/.35,0,1)[...,None];sn=np.float32([255,248,240])*(.52+.52*lit)[...,None]+np.float32([26,8,-6])*(1-np.clip(lit,0,1))[...,None];ro=np.float32([104,96,92])*(.45+.75*lit)[...,None]
    T=sn*(1-rock)+ro*rock;T=T*(1+.012*g[...,None]);return Z,T.clip(0,255).astype(np.uint8)
VZ,VT=_valley();VAL=P3(VZ,VT,1.,haze=(236,224,212),sky=((168,122,84),(236,222,206)))
_r=np.random.default_rng(3);TREES=[]
while len(TREES)<330:
    x=350+(1 if _r.random()<.5 else -1)*(17+_r.random()**1.6*150);y=_r.random()*1480+10
    if VAL.H(x,y)<95:TREES.append((x,y,6+6*_r.random(),_r.random()))
SAF,GRYL,DKG,WINC=(240,104,30),(214,218,226),(58,64,76),(26,34,50)
PRO=[(-1.35,.55),(-1.62,1.2),(-1.66,2.15),(-1.62,3.05),(-1.3,3.75),(-.7,4.08),(0,4.14),(.7,4.08),(1.3,3.75),(1.62,3.05),(1.66,2.15),(1.62,1.2),(1.35,.55)]
PCOL=[DKG,GRYL,WINC,SAF,(196,200,208),(186,190,198),(186,190,198),(196,200,208),SAF,WINC,GRYL,DKG]
def _nose(k):                                              # k 0 tip .. 1 full body
    a=math.sqrt(max(0,1-(1-k)**2));return .30+.70*a,.34+.66*a**1.15
def vtrain(c,v,y0,n=5,x0=350.,dr=1,lit_=1.,fog=(236,224,212),L=23.,z0=.55,win=1.,front=None):
    """nose at y0, coaches behind it (dr=1: runs towards larger y)"""
    F=[]
    def P(x,y,z):return v(x0+x,y,z+z0,0.)
    def add(q,col,nrm,w=None):
        pr=[P(*a) for a in q]
        if any(p is None for p in pr):return
        cx=sum(a[0] for a in q)/len(q)+x0-v.cx;cy=sum(a[1] for a in q)/len(q)-v.cy;cz=sum(a[2] for a in q)/len(q)+z0-v.cz
        if cx*nrm[0]+cy*nrm[1]+cz*nrm[2]>0:return
        d=sum(p[2] for p in pr)/len(pr);F.append((d+(0 if w is None else -w),pr,col,.58+.46*max(0,nrm[0]*-.45+nrm[1]*-.15+nrm[2]*.88)))
    for k in range(n):
        ya=y0-dr*(k*(L+.7));NL=7.
        S_=[(0.02,ya)]+[(j/6,ya-dr*NL*j/6) for j in range(1,7)]+[(1,ya-dr*L)] if k==0 else [(1,ya),(1,ya-dr*L*.33),(1,ya-dr*L*.66),(1,ya-dr*L)]
        rings=[]
        for q,y in S_:a,b=_nose(q) if k==0 and q<1 else (1,1);rings.append([(x*a,y,.55+(z-.55)*b) for x,z in PRO])
        for ri,(A,B) in enumerate(zip(rings,rings[1:])):
            for i in range(12):
                p,q=PRO[i],PRO[i+1];nx,nz=(q[1]-p[1]),-(q[0]-p[0]);m=math.hypot(nx,nz);nx,nz=-nx/m,-nz/m;nx,nz=(nx,nz) if (nx*(p[0]+q[0])+nz*((p[1]+q[1])/2-2.2))>0 else (-nx,-nz);ny=0.
                if k==0 and ri<6:ny=dr*.55*(1-ri/6);e=math.sqrt(nx*nx+ny*ny+nz*nz);nx,ny,nz=nx/e,ny/e,nz/e
                col=PCOL[i]
                if k==0 and ri<6:col=(WINC if ri in(2,3,4) and 3<=i<=8 else SAF if i in(2,3,8,9) or (ri<2 and 3<=i<=8) else (GRYL if i not in(0,11) else DKG))
                add([A[i],A[i+1],B[i+1],B[i]],col,(nx,ny,nz))
        if k==0:
            for s in(-1,1):
                y=ya-dr*.9;add([(s*.62,y,1.15),(s*1.05,y-dr*.5,1.15),(s*1.05,y-dr*.5,1.5),(s*.62,y,1.5)],(255,250,225),(0,dr,.1),1.5)
        for s in(-1,1):                                     # lit windows
            for j in range(9):
                yy=ya-dr*(3.0+j*2.1+(6 if k==0 else 0))
                if abs(yy-ya)>L-2.4:continue
                add([(s*1.70,yy,2.30),(s*1.70,yy-dr*1.35,2.30),(s*1.665,yy-dr*1.35,2.98),(s*1.665,yy,2.98)],(255,214,130) if win else (90,110,140),(s,0,0),.8)
        for s in(-1,1):
            for yy in(3.2,5.6,L-5.6,L-3.2):
                p=P(s*1.45,ya-dr*yy,.0)
                if p:F.append((p[2]+.3,p,None,1))
    F.sort(key=lambda f:-f[0])
    for d,pr,col,sh in F:
        if col is None:c.new_path();c.arc(pr[0],pr[1]-.12/pr[2]*v.f,.42/pr[2]*v.f,0,7);rgb(c,(40,42,50),1);c.fill();continue
        g=clip((d-90)/420)*.8;cc=tuple(int(min(255,a*sh)*(1-g)+b*g) for a,b in zip(col,fog[::-1]));path(c,[p[:2] for p in pr],True);rgb(c,cc,1);c.fill_preserve();c.set_line_width(1.2);c.stroke()
def track(c,v,x0=350.,ya=0,yb=1500,z=.0):
    y=max(ya,0)
    for s in(-.84,.84):
        for a,b in zip(range(int(ya),int(yb),4),range(int(ya)+4,int(yb)+4,4)):
            q=[v(x0+s-.07,a,z+.42,0.),v(x0+s+.07,a,z+.42,0.),v(x0+s+.07,b,z+.42,0.),v(x0+s-.07,b,z+.42,0.)]
            if all(q):path(c,[p[:2] for p in q],True);rgb(c,(112,104,104),max(.15,1-q[0][2]/380));c.fill()
def trees(c,v,near=0.,far=520.):
    L=[]
    for x,y,h,k in TREES:
        p=v(x,y)
        if p and near<p[2]<far and -200<p[0]<W+200:L.append((p[2],p,h,k))
    L.sort(key=lambda a:-a[0])
    for d,p,h,k in L:
        X,Y=p[0],p[1];xi,yi=int(clip(X,0,W-1)),int(clip(Y-2,0,H-1))
        if v.D[yi,xi]<d*.93-3:continue
        s=v.f/d;g=clip((d-60)/440)*.85;mixc=lambda a:tuple(int(q*(1-g)+b*g) for q,b in zip(a,(212,224,236)))
        for j in range(4):
            w=h*.27*(1-j*.21);y0=Y-s*h*(.10+j*.21);y1=y0-s*h*.36;path(c,[(X-s*w,y0),(X+s*w,y0),(X,y1)],True);rgb(c,mixc((40+10*k,66+14*k,62)),1);c.fill();path(c,[(X-s*w*.98,y0),(X-s*w*.30,y0-s*h*.06),(X,y0-s*h*.03),(X+s*w*.4,y0-s*h*.10),(X,y1)],True);rgb(c,mixc((236,242,250)),.93);c.fill()
SN=np.random.default_rng(9).random((900,4))
def snow(c,t,n=420,wind=.35,sp=1.,al=.9):
    for a in SN[:int(n)]:
        z=.35+1.3*a[2]**2;y=(a[1]*H*1.1+t*430*z*sp)%(H*1.1)-60;x=(a[0]*W*1.3+t*430*z*wind*sp+26*math.sin(t*1.6+a[3]*9))%(W*1.3)-150;c.new_path();c.arc(x,y,2.2+5.2*z,0,7);rgb(c,WH,al*(.35+.55*a[3]));c.fill()
def spray(c,v,y,t,x0=350.,q=1.,dr=1):                      # snow thrown up by the nose
    for i in range(64):
        a=SN[i];u=(t*1.9+a[0])%1.;s=1 if i%2 else -1;p=v(x0+s*(1.2+u*7*(.4+a[1])),y-dr*(u*15*a[2]-1.0),.6+(3.4*a[3]+1.)*math.sin(math.pi*min(1,u*1.1))*q,0.)
        if not p:continue
        r=(.5+1.6*u)*v.f/p[2]*q;g=C.RadialGradient(p[0],p[1],0,p[0],p[1],r);g.add_color_stop_rgba(0,1,1,1,.55*(1-u));g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.new_path();c.arc(p[0],p[1],r,0,7);c.fill()
def shot(t,ya,cam,look,f=1300,hor=700,n=5,sn=420,sp=1.,near=7.,front=0):
    """cam=(x,y,z), look=(x,y); near trees are drawn after the train"""
    v=VAL.view(cam[0],cam[1],cam[2],look[0],look[1],f,hor);o=v.draw(hz=(140,900));c=ctx(o);d=math.hypot(350-cam[0],ya-cam[1]);trees(c,v,max(near,d*.55),620);track(c,v,ya=max(0,min(cam[1],ya)-160),yb=min(1490,max(cam[1],ya)+330));vtrain(c,v,ya,n);spray(c,v,ya,t,q=sp);trees(c,v,near,max(near,d*.55));snow(c,t,sn);return o,c,v
