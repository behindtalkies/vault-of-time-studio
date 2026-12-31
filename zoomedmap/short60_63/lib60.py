exec(open('/home/claude/lib57.py').read().split("FLD=M3()")[0])
# Devil's Kettle. 1 unit = 1 m. River runs left to right. Upper river y=6, ledge with the hole y=0, lower river y=-9. The cut goes through the hole at z=0.
RK=(112,92,86);RKD=(88,72,70);MOS=(92,128,62);WAT=(66,112,140);FOAM=(236,246,252);HX=0.;HR=2.5;UP,LED,LOW=6.,0.,-9.
def poly(m,P,z0,z1,col,k=1,u=1.,front=1,top=None):                       # prism from an outline in x,y (outline goes left to right along the top)
    for a,b in zip(P,P[1:]):m.quad((a[0],a[1],z1),(b[0],b[1],z1),(b[0],b[1],z0),(a[0],a[1],z0),top or tuple(min(255,int(v*1.12)) for v in col),4 if k==1 else k,u)
    if front:
        for a,b in zip(P,P[1:]):
            if b[0]-a[0]>1e-6:m.quad((a[0],-220,z1),(b[0],-220,z1),(b[0],b[1],z1),(a[0],a[1],z1),col,k,u)
def pines(m,n,xr,zr,yf,seed=1,h=(4,8)):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,z=xr[0]+(xr[1]-xr[0])*r.random(),zr[0]+(zr[1]-zr[0])*r.random();y=yf(x,z);H_=h[0]+(h[1]-h[0])*r.random()
        if i%4==0:
            q=M3();tr3(q,0,0,H_*.8,i,(96,146,62));m.join(q,x,y,z);continue
        m.tube((x,y,z),(x,y+H_*.25,z),.14,.12,(84,62,46),n=6)
        for k in range(4):a=.18+.2*k;m.tube((x,y+H_*a,z),(x,y+H_*(a+.34),z),H_*(.21-.042*k),.02,tuple(int(v*(.85+.1*k+.2*r.random())) for v in (44,92,52)),0,n=8,cap=0)
def rough(m,x0,x1,y0,y1,z,col,seed=0,s=1.4,d=.7,skip=None):      # craggy cliff facing the viewer
    r=np.random.default_rng(seed);nx,ny=max(1,int((x1-x0)/s)),max(1,int((y1-y0)/s));X=np.linspace(x0,x1,nx+1);Y=np.linspace(y0,y1,ny+1);Z=z+d*(r.random((nx+1,ny+1))-.5)*2
    for i in range(nx):
        for j in range(ny):
            g_=.80+.34*r.random();c_=tuple(int(v*g_) for v in col);a,b,c2,e=(X[i],Y[j],Z[i,j]),(X[i+1],Y[j],Z[i+1,j]),(X[i+1],Y[j+1],Z[i+1,j+1]),(X[i],Y[j+1],Z[i,j+1])
            for T in((a,b,c2),(a,c2,e)):n=np.cross(np.subtract(T[1],T[0]),np.subtract(T[2],T[0]));m.add(T,n/np.linalg.norm(n),c_,4,1.2)
def roughx(m,z0,z1,y0,y1,x,col,seed=0,s=1.4,d=.6):               # craggy cliff facing right
    q=M3();rough(q,z0,z1,y0,y1,0,col,seed,s,d);a=q.arr().copy();p=a[:,:3].copy();n=a[:,3:6].copy();a[:,0]=x+p[:,2];a[:,2]=-(p[:,0]);a[:,2]=z0+z1+a[:,2];a[:,3]=n[:,2];a[:,5]=-n[:,0];m.v.append(a)
def boulders(m,n,xr,zr,y,seed=3,r_=(.4,1.3)):
    r=np.random.default_rng(seed)
    for i in range(n):x,z=xr[0]+(xr[1]-xr[0])*r.random(),zr[0]+(zr[1]-zr[0])*r.random();q=r_[0]+(r_[1]-r_[0])*r.random()**2;g_=.75+.4*r.random();m.ball((x,y+q*.15,z),q,tuple(int(v*g_) for v in RK),4,n=7,sy=.7)
bk_=lambda x:UP+3.5 if x<3 else UP+3.5-7.*S(x,3,26)               # height of the far bank
def world(cut):
    m=M3();zf=0. if cut else 3.2
    prof=[(-60,UP-1.1),(-4.2,UP-.9),(-3.0,LED),(5.0,LED),(5.6,LOW-1.6),(47,LOW-2.2),(50,-19),(170,-20)]
    if cut:                                                        # rock seen in the cut, in three parts so that the hole can be cut out
        poly(m,prof,-3.4,0.,RK,1,1.5)
    else:
        poly(m,prof,-3.4,3.2,RK,1,1.5)
        P2=[(-60,UP+1.2),(-9,UP+1.),(-5,UP+.5),(-3.4,1.8),(4.6,1.2),(6.2,LOW+3),(9,LOW+1.),(60,LOW+.8)];poly(m,P2,3.2,9.,RK,1,1.5,top=(104,128,72));boulders(m,16,(-3.2,4.4),(3.0,3.9),1.2,21,(.3,.8));pines(m,5,(-3,4.4),(5.5,8.5),lambda x,z:1.2,31,(1.2,2.2));pines(m,16,(-46,-12),(4.5,8.5),lambda x,z:UP+.9,8,(3,5));pines(m,16,(14,58),(4.5,8.5),lambda x,z:LOW+.7,9,(3,5.5));boulders(m,14,(8,40),(2.4,4.4),LOW-.2,5)
    K_=[(-60,UP+.2),(-9,UP+.4),(-5.5,UP+2.3),(-1.5,UP+3.4),(3.4,UP+2.7),(6.2,UP+.6),(7.0,LOW-1.6)];poly(m,K_,-5.4,-3.4,RK,4,1.2);m.box(-60,-9,UP-1,UP+.2,-5.4,-3.4,RK,4)     # the big rock that splits the river
    rough(m,-9,6.6,LED,UP+.4,-3.35,RK,2,1.2,.25);boulders(m,10,(-8,4),(-5,-3.8),UP+2.4,7,(.5,1.));roughx(m,-5.3,-3.5,LOW-1,UP+.4,6.8,RK,4)
    poly(m,[(-60,UP-1.1),(4.4,UP-.9),(5.4,LOW-1.8),(60,LOW-2.2)],-13,-5.4,RKD,4,1.2);roughx(m,-13,-5.4,LOW-2,UP-.9,5.2,RKD,5,1.2,.35)
    X=np.linspace(-60,60,41)
    for a,b in zip(X,X[1:]):m.quad((a,bk_(a),-13.5),(b,bk_(b),-13.5),(b,bk_(b)+3,-60),(a,bk_(a)+3,-60),MOS,4,1.6)
    rough(m,-60,60,LOW-2,UP+3.4,-13.3,RK,11,2.2,.9)
    for a,b in zip(X,X[1:]):
        if bk_(a)<UP+3.2:m.quad((a,bk_(a),-12.2),(b,bk_(b),-12.2),(b,UP+4,-13.2),(a,UP+4,-13.2),MOS,4,1.4)
    pines(m,150,(-58,58),(-50,-14.5),lambda x,z:bk_(x)+3*(-13.5-z)/46.5,1,(5,11));pines(m,26,(-52,-10),(-13.2,-13),lambda x,z:UP+3.4,6,(4,6))
    boulders(m,26,(8,56),(-12.6,-.6 if cut else 2.8),LOW-.3,3)
    return m
def pot(m,y0=-7.6,y1=0.):                                         # the inside of the hole, back half
    t=np.linspace(0,math.pi,17);Y=np.linspace(y0,y1,9);R=lambda y,a:HR*(1.+.10*math.sin(y*.9)+.06*math.sin(3*a+y))*(.35+.65*S(y,y0-.2,y0+2.6))
    for i in range(16):
        for j in range(8):
            q=lambda a,y:(HX+R(y,a)*math.cos(a),y,-R(y,a)*math.sin(a)*1.1-.02);c_=tuple(int(v*(.62+.16*((i*7+j*3)%5)/5)) for v in RK);m.quad(q(t[i],Y[j]),q(t[i+1],Y[j]),q(t[i+1],Y[j+1]),q(t[i],Y[j+1]),c_,4,.8)
HK=[((HX,-4.9,HX,1.2),HR*.98,0)]                                    # opening of the hole in the cut face
CW=world(1);pot(CW);G3.keep('cut',CW);FW=world(0);FW.tube((HX,-.12,0),(HX,-7,0),2.95,2.2,(58,44,42),4,.8,n=30,cap=0,inside=1);FW.tube((HX,-6.9,0),(HX,-7,0),2.4,2.4,(20,16,18),0,n=24);[FW.ball((HX+3.1*math.cos(a)*(1+.1*math.sin(5*a)),.0,3.0*math.sin(a)*.98),.35+.25*abs(math.sin(a*7)),tuple(int(v*(.8+.2*math.sin(a*11))) for v in RK),4,n=7,sy=.5) for a in np.arange(0,6.28,.42) if abs(math.sin(a))<.93];G3.keep('full',FW)
def flat(w,x0,x1,z0,z1,y0,y1=None,col=WAT,k=5,u=.8):y1=y0 if y1 is None else y1;w.quad((x0,y0,z1),(x1,y1,z1),(x1,y1,z0),(x0,y0,z0),col,k,u)
def fall(w,d,x0,y0,x1,y1,z0,z1,t,n=26,seed=0,v=1.):                 # sheet of falling water with running white streaks
    r=np.random.default_rng(seed);N=9;Q=[(x0+(x1-x0)*k/N,y0+(y1-y0)*(k/N)**1.9) for k in range(N+1)]
    for a,b in zip(Q,Q[1:]):w.quad((a[0],a[1],z1),(b[0],b[1],z1),(b[0],b[1],z0),(a[0],a[1],z0),(196,222,236),10,.80)
    for i in range(n):
        z=z0+(z1-z0)*(i+.2+.6*r.random())/n;ph=r.random()
        for j in range(3):
            q=((t*v*(.9+.3*r.random())+ph+j/3)%1);p0,p1=q,min(1,q+.16);f=lambda p:(x0+(x1-x0)*p,y0+(y1-y0)*p**1.9);a,b=f(p0),f(p1);h=.05+.09*r.random();w.quad((a[0]+.05,a[1]+.03,z+h),(b[0]+.05,b[1]+.03,z+h),(b[0]+.05,b[1]+.03,z-h),(a[0]+.05,a[1]+.03,z-h),FOAM,2,.92)
def foam(w,x,y,z,sx,sz,t,n=22,seed=0,q=1.):
    r=np.random.default_rng(seed)
    for i in range(n):
        k=(t*1.6+r.random())%1;a=r.random()*6.28;d=.2+.8*r.random();w.ball((x+sx*d*math.cos(a),y+q*1.1*math.sin(3.14*k)*r.random(),z+sz*d*math.sin(a)),q*(.16+.34*r.random())*(1-.4*k),FOAM,0,n=6)
def ripples(w,x0,x1,z0,z1,y,t,n=26,seed=0,v=2.4):                   # white dashes that show the way the water runs
    r=np.random.default_rng(seed);L=x1-x0
    for i in range(n):x=x0+(r.random()*L+t*v*(.7+.6*r.random()))%L;z=z0+(z1-z0)*r.random();l=.5+1.3*r.random();w.quad((x,y+.04,z+.05),(min(x+l,x1),y+.04,z+.05),(min(x+l,x1),y+.04,z-.03),(x,y+.04,z-.03),(214,234,244),2,.85)
def river(t,cut,rush=1.,hole=1):                                   # all moving water
    w=M3();zf=-.02 if cut else 3.1;y=UP-.25
    flat(w,-60,-4.2,-3.4,zf,y);flat(w,-60,4.6,-13,-5.4,y);ripples(w,-50,-4.4,-3.2,zf-.2,y,t,30,1);ripples(w,-50,4.2,-12.6,-5.8,y,t,46,2)
    flat(w,6.0,48 if cut else 60,-13,zf,LOW);
    if cut:flat(w,48,170,-160,-.03,-10.2,col=(44,92,140));w.quad((49.5,-19.5,-.03),(170,-19.5,-.03),(170,-10.2,-.03),(48,-10.2,-.03),(40,90,146),5,2.)
    ripples(w,8,46,-12.4,zf-.3,LOW,t,60,3)
    fall(w,None,4.5,y,7.0,LOW,-12.6,-5.8,t,44,1);foam(w,7.4,LOW,-9.2,1.3,3.6,t,60,2,1.15)
    if hole:
        fall(w,None,-4.2,y,-.6,-2.6 if not cut else -3.0,-1.9,-.12 if cut else 1.9,t,20 if cut else 34,3,1.15);cut and [fall(w,None,-4.2+q*.3,y-.02,-.6+q,-3.0,-1.9,-.2,t+q,12,6+int(q*9),1.1) for q in(.3,.6,.9)]
        if cut:
            flat(w,-2.4,2.4,-2.4,-.03,-3.);w.quad((-2.35,-7.0,-.03),(2.35,-7.0,-.03),(2.45,-3.,-.03),(-2.45,-3.,-.03),(58,112,146),5,.8);foam(w,-.5,-3.,-1.,1.6,.8,t,26,5,.9)
        else:foam(w,-.5,-2.9,0,1.6,1.6,t,30,5,.9);w.tube((HX,-3.2,0),(HX,-3.0,0),2.7,2.7,(40,70,92),5,.8,n=24)
    return w
def swirl(w,t,n=34,seed=4,y0=-6.4,y1=-3.2):                      # curved white streaks that go round in the hole
    r=np.random.default_rng(seed)
    for i in range(n):
        v=3.4+1.8*r.random();a0=t*v+r.random()*6.28;d=.5+1.7*r.random();y=y0+(y1-y0)*((r.random()-t*.16)%1);k=.35+.65*S(y,-7.8,-5);L=.5+.7*r.random();pr=None;q=.04+.035*r.random()
        for j in range(7):
            a=a0+L*j/6;x,yy=d*k*math.cos(a),y+.30*math.sin(a);u=q*math.sin(math.pi*(j+.4)/7)
            if pr and math.sin(a)>-.75:w.quad((pr[0],pr[1]-pr[2],.03),(x,yy-u,.03),(x,yy+u,.03),(pr[0],pr[1]+pr[2],.03),(206,234,248),10,.75 if math.sin(a)>0 else .4)
            pr=(x,yy,u)
def stick(m,x,y,z,a,l=1.3,b=0.):m.tube((x-l/2*math.cos(a),y-l/2*math.sin(a),z-b),(x+l/2*math.cos(a),y+l/2*math.sin(a),z+b),.075,.055,(150,100,56),n=7)
DAYL=dict(sun=(.35,.8,.6),sunc=(1.5,1.38,1.16),amb=(.46,.52,.60),ambg=(.20,.18,.17))
def scene_(cam,t,cut=1,d=None,extra=None,lights=(),mood={},**k):
    e,a,f=cam;w=river(t,cut)
    if extra:extra(w)
    ho=HK if cut else ();return G3.draw(['cut' if cut else 'full'],[d] if d is not None else [],e,a,fv=f,water=w,holes=ho,lights=list(lights)+([((-.3,-1.6,1.6),(1.0,1.1,1.3),6)] if cut else []),t=t,srange=42,fh=(0,0,2.5,1) if not cut else (0,0,0,0),**{**DAYL,**mood,**k})
