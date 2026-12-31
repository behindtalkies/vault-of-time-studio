# Real 3D scenes from simple shapes: boxes, tubes, balls, trees, cars, houses, trains. Metres, z up. Drawn by g3.c
from engine import *
import ctypes as ct
_L=ct.CDLL(KIT+'engine/g3.so');_fp=ct.POINTER(ct.c_float);_ip=ct.POINTER(ct.c_int)
col3=lambda c:tuple(q/255 for q in c) if max(c)>1.5 else tuple(c)
class Mesh:
    def __init__(s):s.v,s.n,s.c,s.m,s.u=[],[],[],[],[]
    def add(s,T,col,mat=0,uv=None,nr=None):            # T: (k,3,3) triangles
        T=np.asarray(T,np.float32).reshape(-1,3,3);k=len(T)
        if nr is None:nr=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);nr=nr/(np.linalg.norm(nr,axis=1,keepdims=True)+1e-9)
        col=np.asarray(col,np.float32);col=np.broadcast_to(col/255 if col.max()>1.5 else col,(k,3));s.v.append(T);s.n.append(np.asarray(nr,np.float32));s.c.append(col);s.m.append(np.broadcast_to(np.int32(mat),(k,)));s.u.append(np.zeros((k,3,2),np.float32) if uv is None else np.asarray(uv,np.float32).reshape(-1,3,2));return s
    def quad(s,a,b,c,d,col,mat=0,uv=None):s.add([[a,b,c],[a,c,d]],col,mat,None if uv is None else [[uv[0],uv[1],uv[2]],[uv[0],uv[2],uv[3]]])
    def box(s,x,y,z,w,d,h,col,rot=0,mat=0,top=None,tmat=0):   # x,y centre, z bottom, w along x, d along y; rot in degrees
        a=math.radians(rot);ca,sa=math.cos(a),math.sin(a);P=[(x+px*w/2*ca-py*d/2*sa,y+px*w/2*sa+py*d/2*ca) for px,py in((-1,-1),(1,-1),(1,1),(-1,1))];top=col if top is None else top
        for i in range(4):
            p,q=P[i],P[(i+1)%4];L=(w,d)[i%2];s.quad((*p,z),(*q,z),(*q,z+h),(*p,z+h),col,mat,[(0,0),(L,0),(L,h),(0,h)])
        s.quad((*P[0],z+h),(*P[1],z+h),(*P[2],z+h),(*P[3],z+h),top,tmat);s.quad((*P[3],z),(*P[2],z),(*P[1],z),(*P[0],z),col,0);return s
    def loft(s,rings,col,mat=0,close=True,capa=False,capb=False,us=1.,vs=1.):       # rings: list of equal point lists
        R_=np.asarray(rings,np.float32);n=R_.shape[1];
        for i in range(len(R_)-1):
            A,B=R_[i],R_[i+1];j=np.arange(n if close else n-1);k=(j+1)%n;a,b,c,d=A[j],A[k],B[k],B[j];T=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)]);U=lambda p,q:np.stack([p*us,np.full(len(j),q*vs,np.float32)],-1).astype(np.float32)
            uv=np.concatenate([np.stack([U(j,i),U(j+1,i),U(j+1,i+1)],1),np.stack([U(j,i),U(j+1,i+1),U(j,i+1)],1)]);s.add(T,col,mat,uv)
        for f,R0 in((capa,R_[0]),(capb,R_[-1])):
            if f:c=R0.mean(0);k=np.arange(n);s.add(np.stack([np.broadcast_to(c,(n,3)),R0[k],R0[(k+1)%n]],1),col,mat)
        return s
    def cyl(s,x,y,z,r,h,col,n=14,r2=None,mat=0,top=None):
        r2=r if r2 is None else r2;a=np.arange(n)*2*math.pi/n;ring=lambda q,zz:np.stack([x+q*np.cos(a),y+q*np.sin(a),np.full(n,zz)],1);s.loft([ring(r,z),ring(r2,z+h)],col,mat,us=2*math.pi*r/n,vs=h)
        c=np.broadcast_to(np.float32((x,y,z+h)),(n,3));R0=ring(r2,z+h);s.add(np.stack([c,R0,np.roll(R0,-1,0)],1),top or col);return s
    def tube(s,P,r,col,n=8,mat=0):                      # round pipe along points
        P=np.asarray(P,np.float32);r=np.broadcast_to(np.asarray(r,np.float32),(len(P),));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;R_=[]
        for p,t,q in zip(P,T,r):
            a=np.cross(t,(0,0,1.));a=a/np.linalg.norm(a) if np.linalg.norm(a)>.02 else np.float32((1,0,0));b=np.cross(a,t);k=np.arange(n)*2*math.pi/n;R_.append(p+q*(np.cos(k)[:,None]*a+np.sin(k)[:,None]*b))
        return s.loft(R_,col,mat,capa=True,capb=True)
    def ball(s,x,y,z,rx,ry,rz,col,n=12,m=8,mat=0,rot=0,j=0.,seed=0):
        a=np.arange(n)*2*math.pi/n;g=np.random.default_rng(seed);R_=[];ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        for i in range(m+1):
            p=math.pi*i/m;q=1+j*(g.random(n)-.5) if j and 0<i<m else np.ones(n);X=rx*math.sin(p)*np.cos(a)*q;Y=ry*math.sin(p)*np.sin(a)*q;R_.append(np.stack([x+X*ca-Y*sa,y+X*sa+Y*ca,np.broadcast_to(z-rz*math.cos(p)*np.ones(n)*(q if j else 1),(n,))],1))
        return s.loft(R_,col,mat)
    def arr(s):
        if not s.v:return None
        return [np.ascontiguousarray(np.concatenate(q)) for q in(s.v,s.n,s.c,s.m,s.u)]
def moved(A,x=0,y=0,z=0,rot=0,sc=1.):                   # copy of finished arrays at another place
    v,n,c,m,u=A;a=math.radians(rot);R_=np.float32([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]]);return [(v*sc)@R_+np.float32((x,y,z)),n@R_,c,m,u]
def join(*A):A=[a for a in A if a is not None];return [np.ascontiguousarray(np.concatenate([a[i] for a in A])) for i in range(5)]
DAY=dict(sun=(-.45,-.62,.62),sunc=(1.02,.93,.78),amb=(.44,.50,.60),top=(.20,.46,.82),hor=(.74,.85,.94),fog=.00035)
class V3:                                                # a camera: position, look-at point, focal length, middle height
    def __init__(s,pos,at,f=1500,cy=None,roll=0):
        s.p=np.float32(pos);F=np.float32(at)-s.p;F/=np.linalg.norm(F);R_=np.cross(F,(0,0,1.));R_/=np.linalg.norm(R_);U=np.cross(R_,F)
        if roll:q=math.radians(roll);R_,U=R_*math.cos(q)+U*math.sin(q),U*math.cos(q)-R_*math.sin(q)
        s.F,s.R,s.U,s.f,s.cy=F,R_,U,f,H/2 if cy is None else cy
    def __call__(s,x,y,z):q=np.float32((x,y,z))-s.p;d=float(q@s.F);return None if d<.4 else (W/2+float(q@s.R)/d*s.f,s.cy-float(q@s.U)/d*s.f,d)
    def seen(s,x,y,z,sl=1.5):p=s(x,y,z);return p and 0<=p[0]<W and 0<=p[1]<H and s.D[int(p[1]),int(p[0])]>p[2]-sl and p
    def draw(s,A,L=DAY,t=0,smoke=None,sb=(0,0,400),night=2.,rock=1.,ss=2):   # smoke = (height, density, rgb, strength)
        v,n,c,m,u=[np.ascontiguousarray(q) for q in A];S_=np.float32(L['sun']);S_/=np.linalg.norm(S_);cam=np.float32([*s.p,*s.R,*s.U,*s.F,s.f,W/2,s.cy]);sm=np.float32([0,0,.5,.5,.5,1,0,night,rock])
        if smoke:sm[0],sm[1]=smoke[0],smoke[1];sm[2:5]=col3(smoke[2]);sm[5]=smoke[3] if len(smoke)>3 else 1
        o=np.empty((H,W,4),np.uint8);D=np.empty((H,W),np.float32);p=lambda q:np.ascontiguousarray(np.float32(q)).ctypes.data_as(_fp)
        a=[np.ascontiguousarray(q) for q in(v.astype(np.float32),n.astype(np.float32),c.astype(np.float32),m.astype(np.int32),u.astype(np.float32))];b=[cam,S_,np.float32(L['sunc']),np.float32(L['amb']),np.float32(L['top']),np.float32(L['hor']),sm,np.float32(sb)]
        q=[z.ctypes.data_as(_fp) for z in b];_L.g3(len(a[0]),a[0].ctypes.data_as(_fp),a[1].ctypes.data_as(_fp),a[2].ctypes.data_as(_fp),a[3].ctypes.data_as(_ip),a[4].ctypes.data_as(_fp),*q[:6],ct.c_float(L['fog']),q[6],q[7],W,H,ss,ct.c_float(t),o.ctypes.data_as(ct.c_void_p),D.ctypes.data_as(_fp));s.D=D;return o
def mixL(a,b,u):return {k:(mix(a[k],b[k],u) if np.isscalar(a[k]) else tuple(mix(p,q,u) for p,q in zip(a[k],b[k]))) for k in a}
# ---- ready-made things (centre at 0,0; front towards +x)
def _car(col,kind=0):
    m=Mesh()
    if kind==0:
        p=[(-2.05,.35),(-2.1,.85),(-1.75,1.0),(-1.15,1.48),(.35,1.5),(1.05,1.02),(1.95,.86),(2.1,.55),(2.05,.35)]
        def sec(y,k=1.):return [(x,y*(1 if z<1.02 else .84),z) for x,z in p]
        m.loft([sec(-.85),sec(.85)],col,capa=True,capb=True);gl=(26,34,44)
        for y in(-.80,.80):
            yy=.74*np.sign(y);m.add([[(-1.05,yy*1.05,1.03),(.9,yy*1.05,1.03),(.3,yy,1.42)],[(-1.05,yy*1.05,1.03),(.3,yy,1.42),(-1.0,yy,1.42)]],gl)
        m.quad((.98,-.72,1.06),(.98,.72,1.06),(.40,.62,1.47),(.40,-.62,1.47),gl);m.quad((-1.72,-.72,1.04),(-1.72,.72,1.04),(-1.2,.62,1.46),(-1.2,-.62,1.46),gl)
        for y in(-.58,.58):m.box(2.08,y,.62,.06,.36,.16,(255,248,215),mat=3);m.box(-2.09,y,.72,.06,.36,.14,(255,40,34),mat=3)
        W_=[(x,y) for x in(-1.3,1.3) for y in(-.80,.80)];r=.34
    elif kind==1:                                        # bus
        m.box(0,0,.45,10.5,2.5,2.65,col);m.box(0,0,1.55,10.0,2.54,.95,(26,34,44));m.box(5.2,0,1.3,.2,2.2,1.4,(26,34,44));W_=[(x,y) for x in(-3.3,3.4) for y in(-1.15,1.15)];r=.5
        for y in(-.9,.9):m.box(5.27,y,.7,.06,.4,.22,(255,248,215),mat=3)
    else:                                                # truck
        m.box(-1.1,0,.9,5.6,2.4,2.5,col);m.box(2.75,0,.6,1.7,2.3,2.2,(236,150,40));m.box(3.56,0,1.7,.12,2.0,.8,(26,34,44));W_=[(x,y) for x in(-2.8,-1.6,2.6) for y in(-1.1,1.1)];r=.5
        for y in(-.8,.8):m.box(3.62,y,.8,.06,.36,.2,(255,248,215),mat=3)
    for x,y in W_:
        a=np.arange(12)*2*math.pi/12;m.loft([np.stack([x+r*np.cos(a),np.full(12,y-.12),r+r*np.sin(a)],1),np.stack([x+r*np.cos(a),np.full(12,y+.12),r+r*np.sin(a)],1)],(24,24,28),capa=True,capb=True)
    return m.arr()
CARS=[_car(q,k) for q,k in(((226,228,232),0),((196,40,36),0),((44,86,170),0),((250,196,40),0),((70,74,82),0),((40,140,80),1),((210,60,44),1),((60,110,190),2))]
def tree(m,x,y,q=1.,seed=0,col=(74,128,52)):
    m.cyl(x,y,0,.28*q,2.6*q,(98,72,50),n=6)
    g=np.random.default_rng(seed)
    for i in range(3):m.ball(x+(g.random()-.5)*2*q,y+(g.random()-.5)*2*q,(3.6+i*1.0)*q,(2.3-.35*i)*q,(2.3-.35*i)*q,(1.8-.2*i)*q,tuple(int(k*(.85+.3*g.random())) for k in col),n=8,m=5,mat=7,j=.35,seed=seed+i)
def puffs(c,v,P,col,t,al=1.,seed=3):                     # soft smoke balls at 3D places: (x,y,z,r,a), hidden behind buildings
    Q=sorted([(v(*p[:3]),p) for p in P if v(*p[:3])],key=lambda q:-q[0][2])
    for (x,y,d),p in Q:
        r=p[3]*v.f/d
        if r<1 or not(-r<x<W+r and -r<y<H+r):continue
        X,Y=int(clip(x,0,W-1)),int(clip(y,0,H-1));k=clip((v.D[Y,X]-d+p[3])/(2*p[3]))
        if k<=0:continue
        a=p[4]*al*k;g=C.RadialGradient(x-r*.2,y-r*.25,r*.05,x,y,r);q=col3(col);g.add_color_stop_rgba(0,*[min(1,z*1.18) for z in q],a);g.add_color_stop_rgba(.55,*q,a*.62);g.add_color_stop_rgba(1,*[z*.8 for z in q],0);c.set_source(g);c.new_path();c.arc(x,y,r,0,7);c.fill()
def tag3d(c,v,s,p,t,a,b=99,col=YE,q=70,h=170,dx=0):      # name on a stick at a 3D place
    k=pop(t,a)*(1-S(t,b-.2,b));P_=v(*p)
    if k<.03 or not P_:return
    x,y=P_[:2];su,w,hh=text(s,int(q),WH,XB)[:3];Y=y-h*k;path(c,[(x,y),(x+dx*k,Y)]);c.set_line_width(6);rgb(c,WH,.95);c.stroke();c.new_path();c.arc(x,y,13*k,0,7);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();X=clip(x+dx*k,w*.5+34,W-w*.5-34);c.save();c.translate(X,Y-34);c.scale(k,k);rr_(c,-w/2-20,-46,w+40,92,24);rgb(c,(14,22,38),.84);c.fill_preserve();c.set_line_width(5);rgb(c,col,1);c.stroke();c.set_source_surface(su,-w/2,-hh/2);c.paint();c.restore()
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def grid(m,x0,x1,y0,y1,n,col,mat=2,z=0,f=None):          # ground made of n x n squares (f(x,y) = height)
    xs,ys=np.linspace(x0,x1,n+1),np.linspace(y0,y1,n+1);X,Y=np.meshgrid(xs,ys);Z=np.full_like(X,z) if f is None else f(X,Y);P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m.add(T,col,mat);return m
def town(seed=1,R0=420,tall=1.,skip=None):                # city blocks between roads every 60 m
    m=Mesh();g=np.random.default_rng(seed);grid(m,-R0*3,R0*3,-R0*3,R0*3,12,(150,142,120),2);C_=[(226,214,192),(212,196,170),(196,176,150),(232,228,220),(188,164,140),(206,206,204),(178,120,92),(222,190,150),(168,180,186)];n=int(R0//60)
    for i in range(-n,n):
        for j in range(-n,n):
            cx,cy=i*60+30,j*60+30
            if skip and skip(cx,cy):continue
            r=math.hypot(cx,cy);k=g.random()
            if k<.13:                                     # small park
                for _ in range(7):tree(m,cx+(g.random()-.5)*34,cy+(g.random()-.5)*34,.9+.6*g.random(),int(g.integers(1e6)))
                continue
            for a in(-1,1):
                for b in(-1,1):
                    h=(9.6+g.integers(0,5)*3.2+(g.random()<.16)*g.integers(6,14)*3.2)*tall;w,d=14+5*g.random(),14+5*g.random();col=C_[g.integers(len(C_))];x,y=cx+a*10.3,cy+b*10.3;m.box(x,y,0,w,d,h,col,mat=1,top=tuple(int(q*.86) for q in col));m.box(x,y,h,w*.98,d*.98,.8,tuple(int(q*.92) for q in col));m.box(x,y,h+.1,w*.9,d*.9,.72,(150,146,140))
                    if g.random()<.7:m.cyl(x+3*(g.random()-.5),y+3*(g.random()-.5),h+.8,1.0,1.8,(24,26,30) if g.random()<.6 else (230,230,230),n=8)
                    if g.random()<.4:m.box(x-3,y+2,h+.8,3.4,3.2,2.6,tuple(int(q*.9) for q in col))
            for a in(-1,1):
                if g.random()<.6:tree(m,cx+a*21.6,cy+(g.random()-.5)*36,.75+.3*g.random(),int(g.integers(1e6)))
    return m.arr()
def traffic(t,R0=300,seed=2,sp=9.,n=120):                  # cars on the city roads, left-hand driving
    g=np.random.default_rng(seed);o=[];L=2*R0
    for i in range(n):
        ax=g.integers(2);road=int(g.integers(-R0//60,R0//60+1))*60;d=1 if g.random()<.5 else -1;p=g.random()*L;ln_=2.2+3.2*g.integers(2);s=sp*(.75+.5*g.random());k=g.choice(len(CARS),p=[.27,.13,.13,.13,.13,.08,.06,.07]);q=(p+d*s*t)%L-R0
        o.append(moved(CARS[k],q,road+d*ln_,0,0 if d>0 else 180) if ax==0 else moved(CARS[k],road-d*ln_,q,0,90 if d>0 else -90))
    return join(*o)
__all__=[n for n in list(globals()) if not n.startswith("__")]
