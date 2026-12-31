exec(open('/home/claude/lib57.py').read().split("FLD=M3()")[0])
# Steamboat. 1 unit = 1 m. River runs away from us (z). The earth is cut at z=ZC; ship lies in front of the cut so that we see all of it.
ZC=-14.;BY=-14.4;WL=-1.6;SOIL=(134,102,72);MUD=(150,124,92);GRS=(116,156,74);RIV=(66,112,140)
def boat(wreck=0,t=0.):                                            # bow to +x, keel at y=0, 52 long
    m=M3();wh=(240,236,226) if not wreck else (196,152,104);rd=(168,48,40) if not wreck else (150,92,62);dk=(176,136,92) if not wreck else (172,130,88);bl=(40,40,46) if not wreck else (70,58,50)
    X=np.linspace(-26,26,27);wd=lambda x:4.6*max(.04,1-abs((x+2)/28.2)**(3.2 if x>0 else 5));kl=lambda x:.0+1.3*max(0,(x-16)/10)**2
    for a,b in zip(X,X[1:]):
        for s_ in(1,-1):m.quad((a,kl(a),s_*wd(a)*.72),(b,kl(b),s_*wd(b)*.72),(b,2.2,s_*wd(b)),(a,2.2,s_*wd(a)),wh,4,1.);m.quad((a,1.75,s_*wd(a)*1.012),(b,1.75,s_*wd(b)*1.012),(b,2.05,s_*wd(b)*1.02),(a,2.05,s_*wd(a)*1.02),rd,0)
        g=lambda x:max(wd(x),6.2*(1-abs(x/25.)**6)) if abs(x)<25 else wd(x);m.quad((a,2.2,g(a)),(b,2.2,g(b)),(b,2.2,-g(b)),(a,2.2,-g(a)),dk,4,1.);[m.quad((a,1.95,s_*g(a)),(b,1.95,s_*g(b)),(b,2.24,s_*g(b)),(a,2.24,s_*g(a)),wh,0) for s_ in(1,-1)]
    if wreck:
        r=np.random.default_rng(3)
        for i in range(34):x=-21+42*r.random();z=-4.5+9*r.random();(m.tube((x,2.2,z),(x,3.2,z),.42,.42,(134,92,56),4,1.,n=10) if i%2 else m.box(x-.6,x+.6,2.2,3.1,z-.45,z+.45,(150,112,70),4,1.))
        for x in range(-18,17,4):[m.tube((x,2.2,z),(x+.3*r.random(),2.2+1.2+1.6*r.random(),z),.10,.08,(96,74,56),n=6) for z in(5.6,-5.6)]
        m.box(-17,4,2.2,4.7,-3.4,3.4,(206,178,138),4,1.)
        for x in np.arange(-16,3.4,2.1):m.box(x,x+1.1,3.0,4.2,3.4,3.46,(50,40,38),0)
        for k in range(9):x=-17+k*2.4;y=4.8+.25*math.sin(k*2.1);m.box(x,x+2.1,y,y+.16,-5.2+.4*(k%3),5.4-.5*(k%2),(214,190,154),4,1.)
        for x,h_ in((-15,2.4),(-11,1.6),(-6,2.6),(0,1.8)):m.box(x,x+2.6,4.95,4.95+h_,3.1,3.3,(196,168,130),4,1.);m.box(x+.6,x+1.4,5.4,5.2+h_*.6,3.3,3.36,(50,40,38),0)
        m.tube((6.5,4.2,1.5),(17.5,2.9,3.2),.62,.62,(58,50,48),4,1.,n=14);m.tube((17.5,2.9,3.2),(18.6,2.8,3.4),.62,1.1,(58,50,48),4,1.,n=14);m.tube((9.5,2.2,-2.3),(10.4,8.6,-2.),.62,.62,(58,50,48),4,1.,n=14)
    else:
        for y,x0,x1,w in((4.9,-22,18,6.),(7.6,-20,14.5,5.4)):m.box(x0,x1,y,y+.16,-w,w,wh,0);[m.tube((x,y-2.6 if y<5 else y-2.6,s_*(w-.2)),(x,y,s_*(w-.2)),.07,.07,wh,n=6) for x in np.arange(x0+.5,x1,2.6) for s_ in(1,-1)]
        for y,x0,x1,w in((4.95,-22,18,6.),(7.7,-20,14.5,5.4)):
            for s_ in(1,-1):m.box(x0,x1,y+.85,y+.95,s_*(w-.1)-.04,s_*(w-.1)+.04,wh,0);[m.box(x-.03,x+.03,y,y+.9,s_*(w-.1)-.03,s_*(w-.1)+.03,wh,0) for x in np.arange(x0,x1,1.0)]
        m.box(-17,5,2.2,4.9,-3.6,3.6,(214,196,168),0);m.box(-18.5,11,5.0,7.6,-3.8,3.8,(246,244,238),0)
        for x in np.arange(-17.5,10.5,1.9):
            for s_ in(1,-1):m.box(x,x+.9,5.5,7.1,s_*3.82-.03,s_*3.82+.03,(76,104,128),0)
        m.box(-8,4,7.76,9.4,-2.4,2.4,(246,244,238),0);[m.box(x,x+.8,8.1,9.1,s_*2.42-.03,s_*2.42+.03,(76,104,128),0) for x in np.arange(-7.4,3.4,1.7) for s_ in(1,-1)];m.box(-8.6,4.6,9.4,9.55,-2.9,2.9,rd,0)
        m.box(.4,3.6,9.55,11.9,-1.5,1.5,(246,244,238),0);m.box(.36,3.64,10.4,11.5,-1.54,1.54,(76,104,128),0);m.box(0,4,11.9,12.1,-1.9,1.9,rd,0)
        for s_ in(1,-1):m.tube((9.5,2.2,s_*2.3),(9.5,16.5,s_*2.3),.62,.62,bl,0,n=16);m.tube((9.5,16.3,s_*2.3),(9.5,17.6,s_*2.3),.62,1.15,bl,0,n=16);m.tube((9.5,14.6,s_*2.3),(9.5,14.9,s_*2.3),.7,.7,(214,170,70),0,n=16)
        for i in range(12):x=12.5+(i%4)*1.5;z=-3+2*(i//4);(m.tube((x,2.2,z),(x,3.3,z),.45,.45,(150,100,58),4,1.,n=10) if i%2 else m.box(x-.6,x+.6,2.2,3.2,z-.5,z+.5,(186,142,86),4,1.))
        m.tube((25,2.2,0),(25,6.5,0),.08,.05,wh,n=6)
    for s_ in(1,-1):                                               # paddle wheels
        zc_=s_*7.3;n=14
        for zz in(-1.1,1.1):
            A_=np.linspace(0,2*math.pi,25);[m.tube((-2+4.2*math.cos(a),4.0+4.2*math.sin(a),zc_+zz),(-2+4.2*math.cos(b),4.0+4.2*math.sin(b),zc_+zz),.10,.10,rd,0,n=5,cap=0) for a,b in zip(A_,A_[1:])]
        for k in range(n):a=k*2*math.pi/n-t*1.6;c_,q=math.cos(a),math.sin(a);m.tube((-2,4.,zc_),(-2+4.2*c_,4.+4.2*q,zc_),.07,.07,rd,0,n=5,cap=0);m.quad((-2+3.3*c_,4+3.3*q,zc_-1.2),(-2+4.3*c_,4+4.3*q,zc_-1.2),(-2+4.3*c_,4+4.3*q,zc_+1.2),(-2+3.3*c_,4+3.3*q,zc_+1.2),(214,190,150) if not wreck else (120,94,70),4,1.)
        m.tube((-2,4,zc_-1.4),(-2,4,zc_+1.4),.35,.35,bl,0,n=10)
        if not wreck:                                              # wheel cover with a fan pattern
            A_=np.linspace(-.05,math.pi+.05,19)
            for i,(a,b) in enumerate(zip(A_,A_[1:])):R=4.75;p=lambda q,r_:(-2+r_*math.cos(q),4.2+r_*math.sin(q));m.quad((*p(a,R),zc_-1.5),(*p(b,R),zc_-1.5),(*p(b,R),zc_+1.5),(*p(a,R),zc_+1.5),wh,0);m.add([(*p(a,.9),zc_+s_*1.52),(*p(a,R),zc_+s_*1.52),(*p(b,R),zc_+s_*1.52),(*p(a,.9),zc_+s_*1.52),(*p(b,R),zc_+s_*1.52),(*p(b,.9),zc_+s_*1.52)],(0,0,s_),wh if i%2 else (70,110,170),0)
    return m
BT=[boat(0,k*.449/8/1.6) for k in range(8)];BW=boat(1)
def putboat(d,x,y,z=-7.,t=0,rz=0,ry=0,run=1,wreck=0,q=1.):d.join(BW if wreck else BT[int(t*14)%8 if run else 0],x,y,z,rz=rz,ry=ry,q=q)
def smoke(w,x,y,z,t,n=16,s=1.,al=.5,vx=-5.):
    for i in range(n):k=((t*.35+i/n)%1);w.ball((x+vx*k*3+1.2*math.sin(i*2.1+t),y+k*11,z+1.*math.sin(i*4.7)),s*(.7+3.2*k),(126,126,132),10,.8*al*(1-k)*min(1,k*8),n=7)
def mule(m,x,y,z,t=0,col=(120,96,76)):
    q=M3();q.box(-.75,.65,.95,1.6,-.28,.28,col,0);q.tube((.6,1.45,0),(1.05,2.05,0),.20,.15,col,n=8);q.box(.95,1.5,1.85,2.15,-.13,.13,col,0);q.box(1.35,1.52,1.84,2.02,-.13,.13,(214,200,184),0);[q.tube((.98,2.12,s_*.09),(.90,2.55,s_*.14),.06,.02,col,n=6) for s_ in(1,-1)];[q.tube((a,0,s_*.18),(a,1.0,s_*.18),.075,.10,tuple(int(v*.85) for v in col),n=7) for a in(-.6,.5) for s_ in(1,-1)];q.tube((-.75,1.5,0),(-1.0,.9,0),.04,.05,(60,46,40),n=5);m.join(q,x,y,z)
ch=lambda x,xc,w=30:max(0,1-abs((x-xc)/w)**4)                      # shape of the river bed
bed0=lambda x:-.2+(BY+.2)*ch(x,0) if abs(x)<30 else 0.
_CX=np.concatenate([np.linspace(-90,-34,8),np.linspace(-32,150,62),np.linspace(156,260,8)])
def land(m,w,xc,t=0,fill=1.,grn=1.,front=1,wl=WL,dry=0,pit=0.):              # xc = where the river is now; the old bed at x=0 fills up behind it
    def now(x):
        a=-.2+(BY+.2)*ch(x,xc) if abs(x-xc)<30 else 0.
        if xc>0 and x<xc:a=max(a,0. if x<xc-30 else a)
        if pit and abs(x)<33:a=min(a,mix(0,-.2+(BY+.6)*max(0,1-abs(x/32.5)**6),pit))
        return a
    def col(x):k=S(xc-30-x,-4,40)*grn;return tuple(int(mix(p,q,k)) for p,q in zip((156,134,98),GRS)) if x<xc else GRS
    for a,b in zip(_CX,_CX[1:]):
        na,nb=now(a),now(b);oa,ob=(bed0(a),bed0(b)) if xc>=0 else (0,0);oa,ob=min(oa,na),min(ob,nb);cut_=lambda x:min(bed0(x),now(x))
        m.quad((a,-70,ZC),(b,-70,ZC),(b,ob,ZC),(a,oa,ZC),SOIL,1,3.)
        if na>oa+.05 or nb>ob+.05:m.quad((a,oa,ZC),(b,ob,ZC),(b,nb,ZC),(a,na,ZC),MUD,1,2.2)
        m.quad((a,na,ZC),(b,nb,ZC),(b,nb,-170),(a,na,-170),col((a+b)/2) if max(na,nb)>-1.2 else (120,98,72),4,2.4)
        if front and not dry:
            if min(na,nb)<wl:w.quad((a,min(na,wl),ZC+.1),(b,min(nb,wl),ZC+.1),(b,wl,ZC+.1),(a,wl,ZC+.1),RIV,5,1.6)
        if min(na,nb)<wl and not dry:w.quad((a,wl,ZC+.1),(b,wl,ZC+.1),(b,wl,-170),(a,wl,-170),(84,132,158),5,2.2)
def shelf(m,x0=-34,x1=34,u=1.):                                     # the step in front of the cut on which the ship lies
    X=np.linspace(x0,x1,40);z1=4.
    for a,b in zip(X,X[1:]):m.quad((a,bed0(a)-.4,z1),(b,bed0(b)-.4,z1),(b,bed0(b)-.4,ZC),(a,bed0(a)-.4,ZC),(150,120,86),4,1.4);m.quad((a,-70,z1),(b,-70,z1),(b,bed0(b)-.4,z1),(a,bed0(a)-.4,z1),SOIL,1,3.)
    for x0_,x1_ in((-90,x0),(x1,260)):m.box(x0_,x1_,-70,0,ZC,z1,SOIL,1,3.);m.box(x0_,x1_,-.1,.02,ZC,z1,GRS,4,2.)
def frontwater(w,wl=WL):
    X=np.linspace(-30,30,40)
    for a,b in zip(X,X[1:]):
        if min(bed0(a),bed0(b))<wl:w.quad((a,min(wl,bed0(a)-.3),3.9),(b,min(wl,bed0(b)-.3),3.9),(b,wl,3.9),(a,wl,3.9),RIV,10,.46);w.quad((a,wl,3.9),(b,wl,3.9),(b,wl,ZC),(a,wl,ZC),(84,132,158),5,2.)
def snag(m,x=9.,y=BY,z=-7.,q=1.):
    c_=(92,70,52);m.tube((x+13,y+.3,z+.6),(x,-3.6,z),.95,.45,c_,4,1.,n=10);m.tube((x+4,-6.4,z+.2),(x+1.5,-3.2,z+2.6),.35,.12,c_,4,1.,n=7);m.tube((x+7,-8.4,z+.3),(x+6,-4.6,z-2.4),.4,.14,c_,4,1.,n=7);[m.tube((x+13,y+.5,z+.6),(x+15.5,y+1.4+1.6*math.sin(a),z+.6+2.4*math.cos(a)),.4,.1,c_,4,1.,n=6) for a in np.arange(0,6.2,.9)]
def cornm(x0=-34,x1=60,z0=ZC-3.2,z1=-70,dx=1.5,dz=2.2):
    m=M3();r=np.random.default_rng(2)
    for z in np.arange(z0,z1,-dz):
        for x in np.arange(x0,x1,dx*(1 if z>-40 else 2)):
            X_=x+.25*r.random();Z_=z+.3*r.random();h=2.5+.5*r.random();g=.82+.3*r.random();c_=tuple(int(v*g) for v in (86,146,52));m.quad((X_-.05,0,Z_),(X_+.05,0,Z_),(X_+.04,h,Z_),(X_-.04,h,Z_),tuple(int(v*.9) for v in c_),0)
            for k in range(4):s_=1 if k%2 else -1;y=h*(.25+.18*k);m.add([(X_,y,Z_),(X_+s_*.75,y+.55,Z_+.1),(X_+s_*1.15,y+.1,Z_+.25)],(s_*.2,.8,.6),c_,0)
            m.add([(X_-.10,h-.1,Z_),(X_+.10,h-.1,Z_),(X_,h+.55,Z_)],(0,.3,.9),(214,184,96),0)
    return m
CORN=cornm();_ca=CORN.arr().copy()
def corn(d,u):
    if u>.02:a=_ca.copy();a[:,1]*=u;d.v.append(a)
FARM=M3();FARM.box(28,40,0,5,-88,-78,(170,52,44),4,1.);FARM.quad((27.4,4.9,-77.6),(40.6,4.9,-77.6),(40.6,9,-83),(27.4,9,-83),(210,206,198),4,1.);FARM.tube((44,0,-82),(44,10,-82),2,2,(206,206,200),4,1.,n=18);FARM.ball((44,10,-82),2,(150,160,170),0,sy=.8,n=14)
TR=M3();r_=np.random.default_rng(5)
for i in range(130):x,z=-90+330*r_.random(),-120-45*r_.random();tr3(TR,x,z,9+7*r_.random(),i)
G3.keep('trees',TR)
DAYS=dict(sun=(.4,.8,.55),sunc=(1.5,1.38,1.16),amb=(.44,.50,.58),ambg=(.20,.18,.16))
def pic(cam,t,xc=0.,d=None,w=None,fw=1,sh=1,names=('trees',),mood={},lights=(),grn=1.,dry=0,pit=0.,**k):
    e,a,f=cam;d=d or M3();w2=M3();land(d,w2,xc,t,grn=grn,dry=dry,pit=pit)
    if sh:shelf(d)
    if fw:frontwater(w2)
    if w is not None:w2.v+=w.v
    return G3.draw(list(names),[d],e,a,fv=f,water=w2,t=t,srange=95,lights=lights,**{**DAYS,**mood,**k})

# open river (runs left to right) for the trip and the crash
OP=M3();OP.quad((-170,-10.6,4),(170,-10.6,4),(170,-10.6,-60),(-170,-10.6,-60),(150,120,86),4,1.6);OP.quad((-170,-70,4),(170,-70,4),(170,-10.6,4),(-170,-10.6,4),SOIL,1,3.)
OP.quad((-170,-4,-58),(170,-4,-58),(170,.6,-62),(-170,.6,-62),(156,134,98),4,2.);OP.box(-170,170,.5,.6,-200,-62,GRS,4,2.4);r_=np.random.default_rng(8)
for i in range(150):x,z=-165+330*r_.random(),-66-60*r_.random()**1.5;tr3(OP,x,z,8+7*r_.random(),i,(86,132,62))
for i in range(6):x=-100+i*42;OP.box(x-3,x+3,.6,3.4,-74,-69,(150,112,76),4,1.);OP.quad((x-3.6,3.3,-68.6),(x+3.6,3.3,-68.6),(x+3.6,5.6,-71.5),(x-3.6,5.6,-71.5),(110,84,64),4,1.)
G3.keep('open',OP)
def openr(cam,t,d=None,w=None,mood={},lights=(),wl=WL,**k):
    e,a,f=cam;w2=M3();w2.quad((-170,-10.6,3.9),(170,-10.6,3.9),(170,wl,3.9),(-170,wl,3.9),RIV,10,.40);w2.quad((-170,wl,3.9),(170,wl,3.9),(170,wl,-60),(-170,wl,-60),(84,132,158),5,2.)
    if w is not None:w2.v+=w.v
    return G3.draw(['open'],[d] if d is not None else [],e,a,fv=f,water=w2,t=t,srange=80,lights=lights,**{**DAYS,**mood,**k})
def folk(d,x,y,n,t,z=0,dx=1.7,zs=(5.2,-5.2),q=1.0,ry=0):
    for i in range(n):
        c=((60,70,120),(150,60,60),(90,110,80),(200,170,110),(80,60,50),(110,80,130))[i%6];d.join(man3(t*.5,i,0,col=c,hat=(50,40,36) if i%3 else (226,214,180),arm=.2+.2*math.sin(t*2+i),leg=(60,54,60)),x+i*dx,y,z+zs[i%2],ry=ry+(-1.2 if i%2==0 else 1.2),q=q)
def rowb(d,x,y,z,t,n=5,ry=0):
    q=M3();[q.quad((a,0,s_*w0*.6),(b,0,s_*w1*.6),(b,.8,s_*w1),(a,.8,s_*w0),(150,104,64),4,1.) for (a,b,w0,w1) in((-3,-2,.6,1.),(-2,2,1.,1.),(2,3.4,1.,.1)) for s_ in(1,-1)];q.box(-2.9,3,.0,.1,-.6,.6,(120,84,54),4)
    for i in range(n):q.join(man3(t*.4,i,0,col=((60,70,120),(150,60,60),(90,110,80),(200,170,110),(80,60,50))[i%5],hat=(50,40,36),kneel=1,arm=.3),-2.3+i*1.05,-.1,0,ry=0,q=.95)
    for s_ in(1,-1):q.tube((0,.8,s_*1.),(math.sin(t*3)*1.2,.1,s_*2.6),.05,.05,(200,170,120),n=5)
    d.join(q,x,y+.1*math.sin(t*2+x),z,ry=ry)
def bootm(col=(120,72,44)):
    m=M3();m.tube((0,.35,0),(-.05,1.35,0),.24,.30,col,4,1.,n=14,cap=0);m.tube((-.05,1.34,0),(-.05,1.36,0),.30,.30,(60,40,30),0,n=14);m.ball((.30,.20,0),.32,col,4,n=12,sy=.62);m.ball((.02,.26,0),.27,col,4,n=12,sy=1.);m.box(-.26,.62,-.02,.06,-.22,.22,(46,34,28),0);m.box(-.26,.02,-.10,.0,-.2,.2,(46,34,28),0);return m
def plate(m,x,y,z,r=.7,ry=0,rx=1.2):
    q=M3();q.tube((0,0,0),(0,.06,0),r*.62,r,(246,246,250),0,n=30);q.tube((0,.062,0),(0,.066,0),r*.94,r*.94,(56,96,180),0,n=30);q.tube((0,.068,0),(0,.072,0),r*.82,r*.82,(246,246,250),0,n=30)
    for k in range(8):a=k*.785;q.ball((r*.62*math.cos(a),.075,r*.62*math.sin(a)),.07,(56,96,180),0,n=6,sy=.3)
    q.ball((0,.075,0),.18,(56,96,180),0,n=10,sy=.2);m.join(q,x,y,z,ry=ry,rx=rx)
MUDB=M3()
def straw(m,n,x0,x1,y,z0,z1,seed=1):
    r=np.random.default_rng(seed)
    for i in range(n):x,z,a=x0+(x1-x0)*r.random(),z0+(z1-z0)*r.random(),r.random()*6.28;m.tube((x,y+.25*r.random(),z),(x+.7*math.cos(a),y+.35*r.random(),z+.7*math.sin(a)),.022,.022,tuple(int(v*(.8+.3*r.random())) for v in (224,188,96)),0,n=4)
def crate(m,w=2.2,h=1.3,dp=1.3,col=(164,120,74)):
    for y in np.arange(0,h-.01,.33):
        for s_ in(1,-1):m.box(-w,w,y+.02,y+.31,s_*dp-.05,s_*dp+.05,col,4,.8);m.box(s_*w-.05,s_*w+.05,y+.02,y+.31,-dp,dp,col,4,.8)
    m.box(-w,w,0,.08,-dp,dp,(120,88,56),4)
def jar(m,w,x,y,z,r=.62,h=1.7,n=12,seed=2):
    q=np.random.default_rng(seed);w.tube((x,y,z),(x,y+h,z),r,r,(196,226,220),10,.30,n=26,cap=0);w.tube((x,y+h,z),(x,y+h+.22,z),r,r*.72,(196,226,220),10,.4,n=26,cap=0);m.tube((x,y+h+.2,z),(x,y+h+.42,z),r*.76,r*.76,(150,110,70),4,1.,n=22);m.tube((x,y-.02,z),(x,y+.03,z),r,r,(150,176,150),0,n=22)
    for i in range(n):a=q.random()*6.28;d=r*.55*q.random()**.5;p=(x+d*math.cos(a),y+.22+(h-.45)*(i/n),z+d*math.sin(a));e=(p[0]+.3*math.cos(a*3),p[1]+.34,p[2]+.2*math.sin(a*2));m.tube(p,e,.13,.12,(104,140,54),0,n=9);m.ball(p,.13,(104,140,54),0,n=8);m.ball(e,.12,(96,130,48),0,n=8)
DK=dict(sun=(.3,.9,.6),sunc=(1.15,1.05,.92),amb=(.34,.33,.34),ambg=(.16,.14,.13),bg=((44,34,28),(84,64,48)))
MUDF=M3();MUDF.box(-30,30,-1,0,-30,12,(116,88,62),4,1.4);[MUDF.ball((-14+28*q[0],-.1,-10+12*q[1]),.2+.8*q[2],(104,78,56),4,n=8,sy=.35) for q in np.random.default_rng(1).random((60,3))];G3.keep('mudf',MUDF)
def setp(cam,t,d,w=None,names=('mudf',),mood={},lights=(),**k):e,a,f=cam;return G3.draw(list(names),[d],e,a,fv=f,water=w,t=t,srange=14,lights=lights,**{**DK,**mood,**k})
MU=M3();MU.box(-30,30,-.2,0,-24,20,(150,116,84),4,2.);MU.box(-30,30,0,14,-24.4,-24,(70,84,110),4,2.);[MU.box(x-.15,x+.15,0,14,-24,-23.8,(96,110,138),0) for x in range(-28,30,7)];MU.box(-30,30,0,.5,-24,-23.7,(230,226,216),0)
def case_(m,x,z,w=1.5,h=1.1,dp=.9):m.box(x-w,x+w,0,h,z-dp,z+dp,(60,50,46),4,1.);m.box(x-w-.06,x+w+.06,h,h+.1,z-dp-.06,z+dp+.06,(214,180,100),0)
MU.join(BW,1,1.2,-14,ry=.35,q=.36);[MU.box(x-.3,x+.3,0,1.6,-15,-13.6,(60,50,46),4) for x in(-5,1,6)]
for i,x in enumerate((-7.2,-3.4,.6,4.6)):case_(MU,x,-3.4)
MU.join(bootm(),-7.7,1.2,-3.4,q=.62);MU.join(bootm((90,60,44)),-6.8,1.2,-3.6,q=.62);plate(MU,-4.0,1.62,-3.7,.44,rx=1.2);plate(MU,-3.0,1.62,-3.7,.44,rx=1.2);G3.keep('mus',MU)
def glass(w,x,z,wd=1.5,h=1.15,dp=.9,y=1.2):
    for a,b in(((x-wd,z+dp),(x+wd,z+dp)),((x-wd,z-dp),(x+wd,z-dp)),((x-wd,z-dp),(x-wd,z+dp)),((x+wd,z-dp),(x+wd,z+dp))):w.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1]),(190,220,240),10,.16)
    w.quad((x-wd,y+h,z+dp),(x+wd,y+h,z+dp),(x+wd,y+h,z-dp),(x-wd,y+h,z-dp),(200,226,244),10,.22)

PITW=M3()
for a,b in zip(np.linspace(-34,34,18),np.linspace(-34,34,18)[1:]):PITW.quad((a,-15,-24),(b,-15,-24),(b,.1,-36),(a,.1,-36),(142,108,76),4,2.);PITW.quad((a,.12,-36),(b,.12,-36),(b,.12,-40),(a,.12,-40),(168,134,94),4,2.)
for s_ in(1,-1):PITW.quad((s_*34,.14,4),(s_*31,.14,4),(s_*31,.14,-40),(s_*34,.14,-40),(168,134,94),4,2.)
G3.keep('pitw',PITW)
