exec(open('/home/claude/lib57.py').read().split("FLD=M3()")[0])
exec(take_60(('poly','pines','rough','roughx','boulders'))) if 0 else None
_s=open('/home/claude/lib60.py').read();exec("RK=(112,92,86)\n"+_s[_s.index("def poly("):_s.index("bk_=lambda")])
def V3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]
P3=lambda x,y,z:G3.pt(x,y,z)[:2]
DAYS=dict(sun=(.55,.8,.35),sunc=(1.5,1.34,1.10),amb=(.46,.50,.56),ambg=(.24,.19,.16))
# --- canyon, 1 unit = 10 m. River runs along z towards us (upstream is -z). The dam stands at z=0.
CX=np.concatenate([np.linspace(-46,-13,18),np.linspace(-12,12,60),np.linspace(13,46,18)]);CZ=np.linspace(-96,72,148);_r=np.random.default_rng(5)
from scipy.ndimage import gaussian_filter as _gf
_n1=_gf(_r.random((96,148)),(1.6,2.2));_n1=(_n1-_n1.mean())/_n1.std();_n2=_gf(_r.random((96,148)),(.7,.8));_n2=(_n2-_n2.mean())/_n2.std()
XX,ZZ=np.meshgrid(CX,CZ,indexing='ij');_bend=1.5*np.sin(ZZ*.06)*np.clip((np.abs(ZZ)-14)/20,0,1);_ax=np.abs(XX-_bend)
WALL=np.interp(_ax+.45*_n1*np.clip((_ax-4)/2,0,1),[0,4.6,5.2,6.4,6.9,8.2,8.6,10.6,13,46],[0,0,3.2,9,9.6,16,16.6,22.5,24.5,29])
WALL=WALL+np.clip((_ax-5)/3,0,1)*(.45*_n2+.5*_n1);BED=-.7+.12*_n2
def bend(z):return 1.5*math.sin(z*.06)*min(1,max(0,(abs(z)-14)/20))
_strata=np.array([(196,132,96),(168,104,78),(208,156,118),(150,92,72),(186,122,92),(216,170,130)],float)
def canyon(m,cut=40.,cof=0.,pit=0.,dig=0.):
    H_=np.maximum(WALL,0)+BED*(_ax<5);H_=np.where(_ax<5,BED,WALL)
    if cof>0:
        for z0 in(-9.5,9.5):
            i=np.abs(ZZ-z0)<4;H_=np.where(i&(_ax<9),np.maximum(H_,mix(-.7,2.7,cof)*np.clip(1.25-np.abs(ZZ-z0)/2.9,0,1)+(-.7)*np.clip(np.abs(ZZ-z0)/2.9,0,1)),H_)
    if dig>0:i=(np.abs(ZZ)<6)&(_ax<5);H_=np.where(i,BED-3.6*dig*np.clip((6-np.abs(ZZ))/1.6,0,1),H_)
    c_=H_>cut;H2=np.minimum(H_,cut);P=np.stack([XX,H2,ZZ],-1)
    A_,B_,D_,C_=P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:];T=np.stack([A_,C_,D_,A_,D_,B_],2)
    n1=np.cross(C_-A_,D_-A_);n2=np.cross(D_-A_,B_-A_);n1/=np.linalg.norm(n1,axis=-1,keepdims=True)+1e-9;n2/=np.linalg.norm(n2,axis=-1,keepdims=True)+1e-9;N=np.stack([n1,n1,n1,n2,n2,n2],2)
    hm=(A_[...,1]+D_[...,1])/2;k=((hm+.5*_n1[:-1,:-1])/1.9).astype(int)%6;col=_strata[k]*(.92+.10*_n2[:-1,:-1])[...,None]
    fl=(_ax[:-1,:-1]<5);col=np.where(fl[...,None],np.array([138,116,92.]),col)
    if cof>0:i=(np.abs(np.abs(ZZ[:-1,:-1])-9.5)<3)&(hm<2.9)&(hm>-.5)&(_ax[:-1,:-1]<6.5);col=np.where(i[...,None],np.array([178,150,104.]),col)
    ct=(c_[:-1,:-1]&c_[1:,1:]);col=np.where(ct[...,None],np.array([150,96,72.])*(1+.07*_n2[:-1,:-1])[...,None],col)
    a=np.empty((T.size//3,11),np.float32);a[:,:3]=T.reshape(-1,3);a[:,3:6]=N.reshape(-1,3);a[:,6:9]=(np.repeat(col.clip(0,255).reshape(-1,3),6,0)/255)**2.2;a[:,9]=4;a[:,10]=1.;m.v.append(a);return m
_full=canyon(M3());G3.keep('can',_full)
WAT_=(70,120,148)
def riv(w,z0,z1,y,x=11.,col=WAT_,u=.9):w.quad((-x,y,z1),(x,y,z1),(x,y,z0),(-x,y,z0),col,5,u)
DW=lambda y:np.interp(y,[-4.5,0,3,9,16,22.5],[4.7,5.2,5.6,7.2,9.,11.4])
def dam(m,h,t=0,blocks=0):                                          # arch dam up to height h
    ys=[y for y in np.arange(-4.5,22.4,1.5) if y<h];Zf=lambda y:6.4*(max(0,(22-y)/26.5))**1.5+.9;Zb=lambda y:-.9-1.2*max(0,(22-y)/26.5)
    arch=lambda x,y:-2.3*(x/11.4)**2*0+2.4*((x/11.4)**2)*-1+0.
    nx=16
    for y in ys:
        for i in range(nx):
            top=min(y+1.5,h+ (0 if not blocks else (.75*((i*7+3)%4)/3-.4)));
            if top<=y:continue
            f=lambda k,Y:-DW(Y)+2*DW(Y)*k/nx;a,b,a2,b2=f(i,y),f(i+1,y),f(i,top),f(i+1,top);A1=lambda x:2.6*(1-(x/11.4)**2)*-1;g=.93+.10*(((i*13+int(y*2)*7)%5)/5);c_=tuple(int(v*g) for v in(222,214,198))
            m.quad((a,y,Zf(y)+A1(a)),(b,y,Zf(y)+A1(b)),(b2,top,Zf(top)+A1(b2)),(a2,top,Zf(top)+A1(a2)),c_,4,2.);m.quad((b,y,Zb(y)+A1(b)),(a,y,Zb(y)+A1(a)),(a2,top,Zb(top)+A1(a2)),(b2,top,Zb(top)+A1(b2)),c_,4,2.)
            if top>=h-1.5 or blocks:m.quad((a2,top,Zf(top)+A1(a2)),(b2,top,Zf(top)+A1(b2)),(b2,top,Zb(top)+A1(b2)),(a2,top,Zb(top)+A1(a2)),tuple(min(255,int(v*1.05)) for v in c_),4,2.)
            if blocks:m.quad((b,y,Zf(y)+A1(b)),(b,y,Zb(y)+A1(b)),(b2,top,Zb(top)+A1(b2)),(b2,top,Zf(top)+A1(b2)),c_,4,2.);m.quad((a,y,Zb(y)+A1(a)),(a,y,Zf(y)+A1(a)),(a2,top,Zf(top)+A1(a2)),(a2,top,Zb(top)+A1(a2)),c_,4,2.)
    if h>=22:
        for x in(-5,-3,3,5):m.box(x-.35,x+.35,22,23.2,-3.2+.6*(1-abs(x)/6)*-1,-1.6,(226,218,202),0)
def house_(m):                                                    # power plant at the foot of the dam
    for s_ in(1,-1):m.box(min(s_*4.9,s_*3.2),max(s_*4.9,s_*3.2),-.4,2.0,5.4,12.5,(226,218,202),0);[m.box(s_*3.2-.04,s_*3.2+.04,.5,1.6,z,z+.5,(70,90,110),0) for z in np.arange(5.8,12,1.)]
    m.box(-4.9,4.9,-.4,2.0,4.6,5.8,(226,218,202),0)
def tpath(s_,o):                                                 # o=0 inner tunnel, 1 outer tunnel
    a=(9.4,13.4)[o];zi=(-17,-20.5)[o];zo=(18,21.5)[o]
    P=[(4.6,zi-1.6),(6.6,zi+.6),(a-1.2,zi+4.6),(a,zi+9),(a,0),(a,zo-9),(a-1.2,zo-4.6),(6.6,zo-.6),(4.6,zo+1.6)];P=np.array(P,float);P[:,0]*=s_
    k=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    from scipy.interpolate import PchipInterpolator as I_
    q=np.linspace(0,k[-1],44);X=I_(k,P[:,0])(q);Z=I_(k,P[:,1])(q);X=_gf(X,1.2);return [(x,.95,z) for x,z in zip(X,Z)]
TPS={(s_,o):tpath(s_,o) for s_ in(1,-1) for o in(0,1)}
def tunnel(m,w,s_,o,u=1.,t=0,wat=0.,col=(214,206,190),al=.42,hot=0):
    P=TPS[(s_,o)];n=max(2,int(len(P)*u))
    for a,b in zip(P[:n],P[1:n]):
        w.tube(a,b,1.15,1.15,col,10,al,n=14,cap=0)
        if wat>0:m.tube(a,b,.74,.74,(40,140,214),4,1.,n=9,cap=0)
        else:m.tube((a[0],.40,a[2]),(b[0],.40,b[2]),.62,.62,(74,50,42),4,1.,n=6,cap=0)
    if hot and n<len(P):p=P[n-1];m.ball(p,1.05,(255,170,60),2,1.5,n=8)
def flowp(w,P,t,n=10,v=.10,s=.16,al=.95,y=.3):                       # white streaks that run along a line
    P=np.array(P,float);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];L=k[-1];at=lambda q:np.array([np.interp(q,k,P[:,i]) for i in range(3)])
    for i in range(n):
        q=((t*v+i/n)%1)*L;a,b=at(q),at(min(L,q+1.7));w.tube(a+(0,y,0),b+(0,y,0),s*1.15,s*.12,(246,252,255),2 if al>=1 else 10,al,n=6)
def rflow(w,t,z0,z1,y,n=26,x=3.8,v=6.,al=.75,seed=1):
    r=np.random.default_rng(seed);L=z1-z0
    for i in range(n):q=(r.random()*L+t*v*(.8+.4*r.random()))%L;z=z0+q;X=bend(z)+x*(2*r.random()-1);l=1.2+1.4*r.random();w.quad((X-.07,y+.03,z+l),(X+.07,y+.03,z+l),(X+.05,y+.03,z),(X-.05,y+.03,z),(240,248,252),10,al)
def can(cam,t,d=None,w=None,cut=None,cof=0,dig=0,mood={},lights=(),names=(),**k):
    e,a,f=cam;d=d or M3();nm=list(names)
    if cut is None and not cof and not dig:nm.append('can')
    else:canyon(d,40. if cut is None else cut,cof,0,dig)
    return G3.draw(nm,[d],e,a,fv=f,water=w,t=t,srange=42,lights=lights,**{**DAYS,**mood,**k})
# --- close scenes, 1 unit = 1 m
def truck(m,x,z,t=0,ry=0,load=1,tip=0.,q=1.,col=(60,92,74)):          # 1930s dump truck, faces +x
    b=M3();b.box(-3.4,3.2,.75,1.0,-.5,.5,(50,48,46),0);b.box(1.7,3.4,1.0,1.95,-.62,.62,col,0);b.box(3.4,3.46,1.05,1.9,-.5,.5,(180,180,176),0);b.box(.4,1.7,1.0,2.7,-.95,.95,col,0);b.box(.5,1.72,1.95,2.5,-.97,.97,(50,60,70),0);b.box(.3,1.9,2.7,2.8,-1.,1.,col,0)
    for s_ in(1,-1):
        for X in(2.4,-1.4,-2.7):b.tube((X,.52,s_*.8),(X,.52,s_*1.12),.52,.52,(34,32,32),0,n=16);b.tube((X,.52,s_*1.12),(X,.52,s_*1.15),.24,.24,(170,166,150),0,n=10)
        b.box(1.7,3.3,1.05,1.2,s_*.95-.2,s_*.95+.2,col,0);b.ball((3.5,1.5,s_*.5),.16,(255,240,190),2,1.2,n=8)
    bd=M3();bd.box(-3.6,0,0,.12,-1.15,1.15,(120,112,100),4)
    for s_ in(1,-1):bd.box(-3.6,0,.1,1.2,s_*1.12-.05,s_*1.12+.05,(132,122,108),4)
    bd.box(-.1,0,.1,1.4,-1.15,1.15,(132,122,108),4)
    if load:r=np.random.default_rng(3);[bd.ball((-3.2+2.9*r.random(),.7+.7*r.random(),-.8+1.6*r.random()),.35+.25*r.random(),(lambda g:tuple(int(v*g) for v in(178,128,100)))(.7+.4*r.random()),4,n=7,sy=.8) for _ in range(22)]
    b.join(bd,-3.4 if 0 else .2-0*tip,1.05,0,rz=0) if not tip else b.join(bd,.2-3.6*(1-math.cos(tip)) ,1.05+3.4*math.sin(tip)*1.,0,rz=tip)
    m.join(b,x,0,z,ry=ry,q=q)
RKC=(188,126,94)
def ring(m,cx,cy,r0,r1,z,col,n=48,k=4,sq=0):                       # flat ring; sq = outside is a square of half size r1
    A_=np.linspace(0,2*math.pi,n+1)
    def o(a):
        c_,s_=math.cos(a),math.sin(a);q=r1/max(abs(c_),abs(s_)) if sq else r1;return (cx+q*c_,cy+q*s_,z)
    for a,b in zip(A_,A_[1:]):i=lambda q:(cx+r0*math.cos(q),cy+r0*math.sin(q),z);m.quad(i(a),o(a),o(b),i(b),col,k,1.4)
TR_=8.5
def portalw(door=1):                                              # cliff with the mouth of one tunnel; floor at y=0, tunnel runs to -z
    m=M3();cy=TR_-.3;rough(m,-60,-12,-14,70,0,RKC,3,3.,1.1);rough(m,12,60,-14,70,0,RKC,4,3.,1.1);rough(m,-12,12,20.5,70,0,RKC,5,3.,1.1);ring(m,0,cy,TR_+.9,12.4,.5,(178,118,90),sq=1);m.box(-12,12,-14,-4,-.5,.5,RKC,4)
    A_=np.linspace(0,2*math.pi,49)
    for a,b in zip(A_,A_[1:]):
        i=lambda q,r_,z:(r_*math.cos(q),cy+r_*math.sin(q),z);c_=(216,208,192);m.quad(i(a,TR_,2),i(a,TR_+1.2,2),i(b,TR_+1.2,2),i(b,TR_,2),c_,4);m.quad(i(a,TR_+1.2,0),i(b,TR_+1.2,0),i(b,TR_+1.2,2),i(a,TR_+1.2,2),c_,4)
        for k in range(12):z=2-k*5;g=max(.12,1-k*.10);m.quad(i(a,TR_,z),i(b,TR_,z),i(b,TR_,z-5),i(a,TR_,z-5),tuple(int(v*g) for v in(190,176,156)),4,2.)
    ring(m,0,cy,0,TR_,-58,(14,12,12),k=0);return m
G3.keep('portal',portalw());FL=M3();FL.box(-60,60,-14,0,0.4,70,(172,128,96),4,2.);G3.keep('pfloor',FL)
def bld5(m,x=0,z=6,q=1.):                                        # five storey building, 15 m high
    b=M3();b.box(-4.6,4.6,0,15,-3,3,(196,92,72),4);[b.box(X,X+1.1,1.+3*j,2.6+3*j,3.0,3.06,(80,112,140),0) for j in range(5) for X in(-3.9,-1.9,.8,2.8) if not(j==0 and X==-1.9)];b.box(-.7,.7,0,2.3,3.,3.08,(70,50,40),0);b.box(-4.9,4.9,15,15.5,-3.3,3.3,(226,218,202),0);[b.box(-4.65,4.65,3*j-.08,3*j+.08,3.,3.1,(226,218,202),0) for j in range(1,5)];m.join(b,x,0,z,q=q)
# inside of a tunnel while it is dug; rock face at z=-14
def tunin():
    m=M3();cy=TR_-.3;A_=np.linspace(-.25,math.pi+.25,40);r=np.random.default_rng(1);R=TR_+.5*r.random((40,14));Z=np.linspace(-14,30,14)
    for i in range(39):
        for j in range(13):f=lambda a,b:(R[a,b]*math.cos(A_[a]),cy+R[a,b]*math.sin(A_[a]),Z[b]);g=.8+.35*r.random();m.quad(f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1),tuple(int(v*g) for v in(158,108,84)),4,1.2)
    m.box(-9,9,-2,0,-15,30,(128,96,76),4,1.4);return m
G3.keep('tun',tunin());FA=M3();rough(FA,-9.4,9.4,-1,18,-14,(178,122,92),7,1.3,.35);G3.keep('face',FA)
HOL=[(x,y) for y in(2.2,4.6,7.,9.4,11.8,14.2) for x in(-6.4,-3.9,-1.3,1.3,3.9,6.4) if x*x+(y-8.2)**2<53][:30]
def jumbo(m,z,t,run=1):                                          # drilling truck: a frame with decks and many drills
    for s_ in(1,-1):
        for Z in(-3,3):m.box(s_*4.2-.15,s_*4.2+.15,1.2,13.2,z+Z-.15,z+Z+.15,(214,150,50),0);
        for Z in(-2.6,-1.2,2.6):m.tube((s_*2.6,.75,z+Z),(s_*3.3,.75,z+Z),.75,.75,(34,32,32),0,n=16)
    m.box(-3.4,3.4,.9,1.3,z-3.6,z+6,(70,68,66),0);m.box(-1.3,1.3,1.3,3.1,z+4.2,z+6.4,(60,92,74),0)
    for y in(3.6,6.6,9.6,12.6):m.box(-5.2,5.2,y-.12,y+.08,z-3.3,z+3.2,(178,132,84),4,1.);m.box(-5.2,5.2,y+.95,y+1.03,z+3.1,z+3.2,(214,150,50),0)
    for i,(x,y) in enumerate(HOL):
        j=.12*math.sin(t*46+i*2) if run else 0;m.tube((x*.8,y,z-1.6+j),(x*.96,y,z-3.4+j),.17,.13,(64,68,76),0,n=8);m.tube((x*.96,y,z-3.4+j),(x,y,-13.7),.055,.05,(200,204,210),0,n=6)
        if i%2==0:yy=max([q for q in(1.3,3.68,6.68,9.68,12.68) if q<=y-.3] or [0.]);m.join(man3(t*.4+i,i,0,col=((60,96,160),(150,90,50),(90,110,80))[i%3],hat=(120,120,116),arm=.9),x*.78,yy,z-1.0,ry=1.57,q=1.0)
def dyn(m,x,y,z=-13.6,u=1.):                                      # sticks of dynamite in a hole
    for a in range(3):q=a*2.1;m.tube((x+.16*math.cos(q),y+.16*math.sin(q),z),(x+.16*math.cos(q),y+.16*math.sin(q),z+.9*u),.14,.14,(214,56,44),0,n=9);
    m.tube((x,y,z+.9*u),(x+.2,y-.7,z+1.5*u),.03,.03,(250,220,120),0,n=5)
BLS=np.random.default_rng(9).random((90,5))
def blast(d,w,x,y,z,q,s=1.,n=90,sp=(1,1,1.)):                      # q seconds after the bang
    if q<0:return
    for a in BLS[:n]:
        v=np.array([(a[0]*2-1)*16*sp[0],(4+14*a[1])*sp[1],(3+18*a[2])*sp[2]])*s;p=np.array([x,y,z])+v*q+np.array([0,-9.8*q*q/2*1.4,0]);d.ball(p,(.25+.7*a[3])*s,tuple(int(k*(.7+.5*a[4])) for k in(170,116,88)),4,n=6,sy=.8)
    for i,a in enumerate(BLS[:34]):k=min(1,q/1.3);w.ball((x+(a[0]*2-1)*11*s*k**.5*sp[0],y+(a[1]*2-.7)*8*s*k**.5,z+a[2]*14*s*k**.5*sp[2]),(1.5+4.5*k)*s*(.6+a[3]*.7),(222,196,168) if q>.12 else (255,214,120),10,.62*max(0,1-q/1.7),n=9)
# bridge of posts across the river, trucks tip rock from it
BRG=M3();rough(BRG,-60,60,-12,40,-46,RKC,12,4.,2.);roughx(BRG,-46,16,-14,36,-30,RKC,13,3.4,1.2)
_q=M3();roughx(_q,-46,16,-14,36,0,RKC,14,3.4,1.2);BRG.join(_q,30,0,-30,ry=math.pi)
for x in np.arange(-28,29,5.6):
    for z in(-3,3):BRG.tube((x,-14,z*1.5),(x,-.3,z),.35,.3,(140,104,70),4,1.,n=8)
    BRG.tube((x,-9,-4.2),(x,-1,3),.2,.2,(140,104,70),4,1.,n=6);BRG.box(x-.3,x+.3,-.6,-.2,-4,4,(140,104,70),4)
BRG.box(-31,31,-.2,.0,-4,4,(172,134,92),4,1.);[BRG.box(-31,31,.6,.75,z-.08,z+.08,(172,134,92),4) for z in(-3.9,)];BRG.box(-40,40,-20,-13.5,-46,40,(120,100,80),4,2.);G3.keep('brg',BRG)
def pile(m,u,seed=4):                                            # rock heap that grows under the bridge
    r=np.random.default_rng(seed);h=mix(-13.5,-1.6,u)
    for i in range(430):x=-29+58*r.random();z=4+10*r.random()**1.3;y=mix(-13.8,h-(z-4)*.95,r.random()**.5);r0=.7+1.1*r.random();(m.ball((x,y,z),r0,(lambda g:tuple(int(v*g) for v in(176,128,100)))(.62+.45*r.random()),4,n=7,sy=.8) if y>-14 and i<430*min(1,u*1.6+.05) else 0)
def fallrock(m,x,z,q,n=14,seed=1):
    r=np.random.default_rng(seed)
    for i in range(n):
        k=q-.05*i*r.random()
        if k>0:y=1.3-6*k*k*1.4;(y>-13) and m.ball((x+1.3*(r.random()-.5)*2,y,z+1.4+3.*k+r.random()),.3+.45*r.random(),(lambda g:tuple(int(v*g) for v in(182,132,104)))(.7+.4*r.random()),4,n=6,sy=.8)
def gscene(cam,t,d,w=None,names=(),mood={},lights=(),sr=34,**k):e,a,f=cam;return G3.draw(list(names),[d],e,a,fv=f,water=w,t=t,srange=sr,lights=lights,**{**DAYS,**mood,**k})
DARK=dict(sun=(.2,.6,1),sunc=(.30,.27,.24),amb=(.26,.23,.22),ambg=(.13,.11,.10),bg=((20,16,16),(30,24,22)))

def pip(w,m,s_):                                                  # today: steel pipe inside the inner tunnel, branches to the power plant
    P=TPS[(s_,0)];[w.tube(a,b,1.15,1.15,(214,206,190),10,.34,n=14,cap=0) for a,b in zip(P,P[1:])];n=30;[m.tube(a,b,.62,.62,(206,212,220),0,n=12,cap=0) for a,b in zip(P[:n],P[1:n])]
    for z in(6.6,8.,9.4,10.8):x=np.interp(z,[p[2] for p in P],[p[0] for p in P]);m.tube((x,.95,z-.8),(s_*4.6,.8,z),.30,.30,(206,212,220),0,n=9)
def slab_(m,y,x=0,z=3.4):                                         # big steel gate with frame
    m.box(x-10,x+10,y,y+20,z-.5,z+.5,(96,108,122),0);[m.box(x-10,x+10,y+k*3.3,y+k*3.3+.5,z+.5,z+1.1,(74,84,98),0) for k in range(7)];[m.box(x+q-.25,x+q+.25,y,y+20,z+.5,z+1.0,(74,84,98),0) for q in(-9.7,-5,0,5,9.7)]
    for q in(-6,6):m.tube((x+q,y+20,z),(x+q,46,z),.14,.14,(40,40,44),0,n=6)
FR=M3();[FR.box(q-1.2,q+1.2,0,44,2.2,5.4,(206,198,182),4,2.) for q in(-11.4,11.4)];FR.box(-14,14,43,46,1.8,5.8,(206,198,182),4,2.);G3.keep('frame',FR)
def crane_(m,t,x=0,z=0):                                          # cable and bucket over the dam
    u=.5+.5*math.sin(t*1.7);y=mix(12,20,u);m.tube((-14,27,z),(14,27,z),.05,.05,(40,40,44),0,n=5);m.tube((x,27,z),(x,y,z),.04,.04,(40,40,44),0,n=5);m.tube((x,y-1.,z),(x,y,z),.35,.6,(224,150,50),0,n=10)
