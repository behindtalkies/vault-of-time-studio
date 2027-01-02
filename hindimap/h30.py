import size;size.tall(58.7)
from zk import *
from people import *
from beasts import _body
RE=(255,70,60);YL=YE;DH=(74.80,22.36)
CR=dict(DAY,sun=(-.55,-.50,.55),sunc=(1.12,.98,.76),amb=(.46,.50,.54),top=(.26,.56,.82),hor=(.96,.90,.76),fog=.0052)
EG=(238,222,190);SOIL=[(0,.5,(150,112,76)),(.5,1.7,(168,126,86)),(1.7,3.0,(146,108,78)),(3.0,4.8,(172,138,100)),(4.8,60,(124,96,76))]
def _nz(n,s,seed):g=np.random.default_rng(seed).normal(size=(n,n)).astype(np.float32);a=cv2.GaussianBlur(np.tile(g,(3,3)),(0,0),s)[n:2*n,n:2*n];return a/np.abs(a).max()
N1,N2=_nz(256,11,3),_nz(256,3.,5)
def smp(N,x,y,s):
    x,y=np.asarray(x,np.float32)*s+128,np.asarray(y,np.float32)*s+60;i,j=np.floor(x),np.floor(y);u,v=x-i,y-j;i,j=i.astype(int)%256,j.astype(int)%256;k,l=(i+1)%256,(j+1)%256;return (N[j,i]*(1-u)+N[j,k]*u)*(1-v)+(N[l,i]*(1-u)+N[l,k]*u)*v
def gz(x,y):return .25*smp(N1,x,y,2.)+np.clip((np.asarray(y,np.float32)-60)/80,0,1)**1.4*14*(1+smp(N1,x,y,.9))
GX=np.concatenate([np.linspace(-130,-26,26),np.linspace(-25,25,110),np.linspace(26,130,26)]);GY=np.concatenate([np.linspace(0,26,66),np.linspace(27,80,46),np.linspace(84,190,26)]);XX,YY=np.meshgrid(GX,GY);ZZ=gz(XX,YY)
def gcol(a=(.50,.58,.28),b=(.72,.60,.38),th=0.):
    def col(T):n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;k=np.clip(smp(N1,p[:,0],p[:,1],3.)*2+.5+th,0,1)[:,None];q=(np.float32(a)*(1-k)+np.float32(b)*k)*(.94+.10*smp(N2,p[:,0],p[:,1],4.))[:,None];return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return col
def front(top,lay_=SOIL,off=0.):                            # cut face at y=0
    m=Mesh()
    for i in range(len(GX)-1):
        x,q=GX[i],GX[i+1];z,w=float(top[i]),float(top[i+1])
        for d0,d1,cc in lay_:g=lambda X,d:off+d+(.10*math.sin(X*.7+d*3) if 0<d<20 else 0);m.quad((x,0,z-g(x,d1)),(q,0,w-g(q,d1)),(q,0,w-g(q,d0)),(x,0,z-g(x,d0)),cc,5)
    return m
def egg(m,x,y,z,r,col=EG,sd=0,spots=True,n=14):
    m.ball(x,y,z,r*1.04,r*1.04,r,col,n=n,m=10)
def clutch(m,x,y,z,n=8,r=.34,sd=0,col=EG):                  # a heap of round eggs
    g=np.random.default_rng(sd);P=[(0,0,0)]+[(1.02*math.cos(a),1.02*math.sin(a),0) for a in np.arange(6)*1.047+g.random()]+[(.58*math.cos(a),.58*math.sin(a),.80) for a in np.arange(3)*2.094+.5]
    for i,(a,b,c_) in enumerate(P[:n]):k=.94+.10*g.random();egg(m,x+a*2*r*.98,y+b*2*r*.98,z+c_*2*r*.98,r*k,tuple(int(q*(.93+.09*g.random())) for q in col))
GR_=sheet_(XX,YY,ZZ,gcol())
_g=np.random.default_rng(2);NS=[]
for _ in range(9000):
    p=(_g.uniform(-25,25),_g.uniform(1.5,58))
    if all((p[0]-q[0])**2+(p[1]-q[1])**2>3.7**2 for q in NS):NS.append(p)
    if len(NS)==92:break
NS.sort(key=lambda p:p[1]+.3*abs(p[0]))
def nestm(x,y,sd=0,eggs=True,r=.34,q=1.):                     # shallow pit with a low rim
    m=Mesh();z=float(gz(x,y))+.03;a=np.arange(18)*2*math.pi/18;g=np.random.default_rng(sd);R_=[[(x+k*q*(1+.05*math.sin(5*w+sd))*math.cos(w),y+k*q*math.sin(w),z+h) for w in a] for k,h in((1.75,-.02),(1.35,.24),(1.05,.16),(.0,.04))];m.loft(R_,(176,136,94))
    eggs and clutch(m,x,y,z+.28,int(3+g.integers(5)),r,sd);return m.arr()
def trees(n=16,sd=4,y0=62,y1=120):
    m=Mesh();g=np.random.default_rng(sd)
    for i in range(n):x,y=g.uniform(-75,75),g.uniform(y0,y1);o=Mesh();tree(o,0,0,1.0+.9*g.random(),i,(70,118,50));a=moved(o.arr(),x,y,float(gz(x,y))-.2);m.v.append(a[0]);m.n.append(a[1]);m.c.append(a[2]);m.m.append(a[3]);m.u.append(a[4])
    for i in range(70):
        x,y=g.uniform(-40,40),g.uniform(20,70);z=float(gz(x,y))
        for k in range(5):a=g.random()*6.3;m.tube([(x,y,z),(x+.35*math.cos(a),y+.35*math.sin(a),z+.7),(x+1.0*math.cos(a),y+1.0*math.sin(a),z+.8)],[.07,.05,.015],(76,136,56),n=4)
    return m.arr()
TR=trees()
_X,_Y=np.meshgrid(GX,np.linspace(-46,0,60));EX1=sheet_(_X,_Y,gz(_X,_Y),gcol());EX2=sheet_(_X,_Y,gz(_X,_Y),gcol((.42,.60,.26),(.66,.64,.34),-.15))
# ---------- long-necked dinosaur, about 14 units long; head towards +x
def dino(t,sp=1.6,col=(126,122,98),belly=(182,172,138),hd=0.,walk=1.):
    nk=[(2.6,1.0,1.15,4.1),(3.5,.72,.85,4.9),(4.5,.50,.58,6.0),(5.4,.38,.44,7.2),(6.2,.32,.36,8.3-hd*1.5),(6.9,.30,.30,8.9-hd*3)]
    P=[(-8.6,.05,.05,2.0),(-7.4,.13,.14,2.1),(-6.0,.25,.27,2.5),(-4.6,.45,.50,3.0),(-3.4,.85,.95,3.45),(-2.2,1.30,1.45,3.7),(-.6,1.55,1.72,3.75),(1.0,1.45,1.62,3.85)]+nk
    yf=lambda x:.45*math.sin(t*1.1+x*.35)*clip((-x-3)/5,0,1)+.35*math.sin(t*.7)*clip((x-3.5)/3.5,0,1);m=_body(P,yf,col,belly,16);hx,hz_=6.9,8.9-hd*3;y=yf(6.9);m.ball(hx+.35,y,hz_+.05,.62,.34,.34,col,n=12,m=8);m.ball(hx+.85,y,hz_-.07,.36,.27,.20,tuple(int(k*1.08) for k in col),n=10,m=6)
    for s in(-1,1):m.ball(hx+.50,y+.28*s,hz_+.18,.075,.05,.075,(20,18,16),n=7,m=5)
    for i,(x,s) in enumerate(((1.5,1),(1.5,-1),(-2.0,1),(-2.0,-1))):
        ph=t*sp+(0,math.pi,.6,math.pi+.6)[i];w=math.sin(ph)*.75*walk;k=max(0,math.cos(ph))*.45*walk;m.tube([(x,.95*s,3.1),(x+w*.35,1.05*s,1.7),(x+w,1.05*s,.25+k)],[.72,.50,.44],tuple(int(q*.94) for q in col),n=9);m.cyl(x+w,1.05*s,k,.50,.28,(98,94,78),n=10,r2=.46)
    return m.arr()
def baby(t,ph=0,col=(146,138,96)):return moved(dino(t*3+ph,2.2,col,(206,196,150),.5),sc=.085)
def tagp_(c,v,s,x,y,z,t,a,b,col=YE,q=60,h=120,dx=0):tgv(c,v,s,(x,y,z),t,a,b,col,q,h,dx)
# ---------- ground with eggs in the cut face
def faceeggs(al=1.):
    m=Mesh();g=np.random.default_rng(12)
    for cx,cz,n in((-4.4,-2.3,5),(-.4,-1.75,8),(3.9,-2.5,6),(8.6,-1.9,5),(-9.2,-1.8,6)):
        for i in range(n):a=g.random()*6.3;k=.75*g.random()**.5;r=.33+.05*g.random();x,z=cx+1.15*((i%4)-1.5)*.62+.1*g.normal(),cz+(i//4)*.66+.05*g.normal();m.ball(x,-.02,z,r,r*.9,r,tuple(int(q*(.86+.14*g.random())) for q in (232,206,160)),n=16,m=11)
    return m.arr()
FE=faceeggs();TOP=ZZ[0];FR=front(TOP).arr();GREEN=sheet_(XX,YY,ZZ,gcol((.42,.60,.26),(.66,.64,.34),-.15))
CP=[(-4.4,-2.0),(-.4,-1.45),(3.9,-2.2)]
def HOOK(t):
    b=CUT[0];u=S(t,0,b);v=V3((mix(-4.2,1.4,u),mix(-13.5,-8.6,S(t,.5,3.4)),mix(4.6,1.0,S(t,.2,2.4))),(mix(-1,0,u),0,mix(.6,-1.5,S(t,.2,2.0))),1180,1100);f=v.draw(join(GREEN,FR,FE,TR),CR,t,sb=(0,4,26),rock=2.);c=ctx(f);n=int(round(256*R(t,1.5,2.7)))
    for i,(x,z) in enumerate(CP):
        p=v(x,-.3,z+.1);k=S(t,1.2+.25*i,1.6+.25*i);p and k>0 and (c.new_path(),c.save(),c.translate(*p[:2]),c.scale(1,.72),c.arc(0,0,v.f/p[2]*1.75*(1+.04*math.sin(t*7+i)),0,7),c.restore(),c.set_line_width(9),rgb(c,YE,k),c.stroke())
    L2(c,'UNDER|MADHYA PRADESH...',t,.05,1.45,WH)
    if t>1.5:hl(c,f'{n}',290,t,1.5,b,YE,y=230);glow(c,'DINOSAUR EGGS!',132,W/2,470,t,1.75,b,WH,-3)
    return f,c
def MAPD(t):
    a,b=CUT[0],CUT[1];cam=zc(t,(a,80,22.3,34,6,0),(a+1.8,76.6,22.9,120,12,0),(b,75.8,22.5,165,14,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,5,.6);u=S(t,a+.4,a+1.1);area(c,cam,B['MADHYA PRADESH'],GR,.17*u,7,u);NM=[(81.75,22.67),(80.9,23.0),(80.0,23.1),(79.0,22.95),(78.0,22.75),(77.0,22.35),(76.0,22.2),(75.0,22.05),(74.2,21.95),(73.6,21.85),(73.0,21.65),(72.6,21.65)]
    P=[cam(*p)[:2] for p in smooth(NM)];k=S(t,a+.9,a+2.3);Q=part(P,k) if k>0 else [];len(Q)>2 and gline(c,Q,CYN,9,.9);lay(c,'NARMADA',50,cam(78.2,22.75)[0]-10,cam(78.2,22.4)[1]+30,t,a+1.9,b,-4,.95);tgm(c,cam,'DHAR DISTRICT',DH,t,a+1.4,b,YE,62,170,60);L2(c,'DHAR, IN THE|NARMADA VALLEY',t,a+.1,7.3,WH);L2(c,'HERE...',t,7.35,b,YE,170,250);return f,c
NM_=[nestm(x,y,i) for i,(x,y) in enumerate(NS)]
def NEST(t):
    a,b=CUT[1],CUT[2];u=S(t,a,b);n=int(round(92*R(t,a,9.9)));v=V3((mix(-3,2,u),mix(-9,-13,u),mix(8,13.5,u)),(0,mix(13,19,u),0),1180,1180);f=v.draw(join(GR_,EX1,TR,*NM_[:max(1,n)]),CR,t,sb=(0,16,46),rock=1.5);c=ctx(f);hl(c,f'{n}',290,t,a+.05,b,YE,y=230);glow(c,'NESTS!',150,W/2,470,t,a+.2,b,WH,-3);return f,c
def DINO(t):
    a,b=CUT[2],CUT[3];u=S(t,a,b);x=mix(-9,3.5,R(t,a,b));v=V3((mix(7,10,u),mix(-22,-24,u),mix(2.4,3.2,u)),(mix(-3,2.5,u),10,mix(5.4,5.6,u)),1180,1130);f=v.draw(join(GREEN,EX2,TR,moved(dino(t),x,9,0,0,1.35),moved(dino(t+1.3,1.5,(140,116,88)),x-14,26,0,8,1.15)),CR,t,sb=(0,12,40),rock=1.5);c=ctx(f);L2(c,'TITANOSAUR',t,a+.1,12.45,YE,150,250);L2(c,'LONG NECK...',t,12.5,13.7,WH,150,250);L2(c,'ONE OF THE BIGGEST|ANIMALS EVER!',t,13.76,b,CYN);lay(c,'Drawing',38,W/2,H-150,t,a+.1,b,0,.85);return f,c
LT=dict(DAY,sun=(-.5,-.6,.62),sunc=(1.05,.98,.86),amb=(.50,.52,.56),top=(.10,.24,.34),hor=(.22,.40,.50),fog=.002)
def table():
    X,Y=np.meshgrid(np.linspace(-40,40,60),np.linspace(-8,70,60));return sheet_(X,Y,0*X,lambda T:np.tile(np.float32((.30,.42,.48)),(len(T),1)))
TB=table()
def bigegg(m,x,y,z,r,col=EG,sd=1):                          # egg with fine bumps
    R_=[];n=40;g=np.random.default_rng(sd)
    for i in range(27):p=math.pi*i/26;a=np.arange(n)*2*math.pi/n;k=1+.012*g.normal(size=n)*math.sin(p);R_.append(np.stack([x+r*1.04*math.sin(p)*np.cos(a)*k,y+r*1.04*math.sin(p)*np.sin(a)*k,z-r*np.cos(p)*np.ones(n)*k],1))
    m.loft(R_,col)
def melon(m,x,y,z,r):
    n=48
    for i in range(n):
        a0,a1=i*2*math.pi/n,(i+1)*2*math.pi/n;ps=np.linspace(0,math.pi,20);q=lambda a,p:(x+r*(1+.03*abs(math.sin(a*5)))*math.sin(p)*math.cos(a),y+r*(1+.03*abs(math.sin(a*5)))*math.sin(p)*math.sin(a),z-r*.94*math.cos(p));cc=(120,150,70) if i%5==0 else (226,196,120);m.add([x_ for p0,p1 in zip(ps,ps[1:]) for x_ in([q(a0,p0),q(a1,p0),q(a1,p1)],[q(a0,p0),q(a1,p1),q(a0,p1)])],cc)
    m.tube([(x,y,z+r*.92),(x+.05*r,y,z+r*1.12),(x+.2*r,y,z+r*1.2)],r*.06,(110,130,60),n=6)
_m=Mesh();bigegg(_m,0,0,1.,1.);EGA=_m.arr();_m=Mesh();melon(_m,0,0,.95,1.);MLA=_m.arr()
def EGGS(t):
    a,b=CUT[3],CUT[4];u=S(t,a,b);k=S(t,20.75,21.4);x=mix(0,-1.35,k);A=[TB,moved(EGA,x,0)]
    if k>0:A.append(moved(MLA,mix(6,1.35,k),0,0,40))
    v=V3((mix(-1.4,.9,u),mix(-7.4,-8.4,u),mix(2.6,2.2,u)),(0,0,1.05),1180,1130);f=v.draw(join(*A),LT,t,sb=(0,0,8),rock=1.5);c=ctx(f);q=S(t,18.3,19.0);p0,p1=v(x-1.04,-.2,-.05),v(x+1.04,-.2,-.05)
    if q>0:y=p0[1]+110;gline(c,[(p0[0],y),(mix(p0[0],p1[0],q),y)],CYN,12);[gline(c,[(X,y-30),(X,y+30)],CYN,9) for X in(p0[0],mix(p0[0],p1[0],q))];lay(c,'15-17 CM',80,(p0[0]+p1[0])/2,y+80,t,18.8,b,0,1)
    L2(c,'HOW BIG WAS|THE EGG?',t,a+.1,18.2,WH);L2(c,'ONLY 15 TO|17 CM!',t,18.3,20.85,YE);L2(c,'LIKE A SMALL|MELON!',t,20.92,b,GR);return f,c
# ---------- a pit in the cut ground
def pitblock(d,cover):
    """ground with a bowl at x=0 cut through its middle; d = depth 0..1, cover = soil back on top 0..1"""
    bowl=lambda x,y:1.55*np.clip(1-(x*x+y*y)/5.3,0,1)**.8;rim=lambda x,y:.42*np.exp(-((np.hypot(x,y)-2.75)/.42)**2);Z=ZZ*.4-d*(1-cover)*bowl(XX,YY)+d*(1-cover*.8)*rim(XX,YY)+cover*.30*np.exp(-(XX**2+YY**2)/3.6);G_=sheet_(XX,YY,Z,gcol((.66,.60,.34),(.72,.58,.38)));z0=Z[0];m=Mesh()
    for i in range(len(GX)-1):
        x,q=GX[i],GX[i+1];zb=[ZZ[0][j]*.4-d*float(bowl(X,0.)) for j,X in((i,x),(i+1,q))]
        for d0,d1,cc in SOIL:
            lo=[min(ZZ[0][j]*.4-d0-.0,zb[n]) for n,j in((0,i),(1,i+1))];hi=[ZZ[0][j]*.4-d1 for j in(i,i+1)]
            if lo[0]>hi[0] or lo[1]>hi[1]:m.quad((x,0,hi[0]),(q,0,hi[1]),(q,0,max(lo[1],hi[1])),(x,0,max(lo[0],hi[0])),cc,5)
        if z0[i]>zb[0]+.01 or z0[i+1]>zb[1]+.01:m.quad((x,0,zb[0]),(q,0,zb[1]),(q,0,z0[i+1]),(x,0,z0[i]),(196,152,102),5)
    return join(G_,m.arr())
PE=[(-1.18,.36,-1.02),(-.42,.30,-1.20),(.36,.34,-1.18),(1.12,.36,-1.0),(-.80,.34,-.46),(0,.28,-.58),(.78,.36,-.44),(-.38,.9,-1.15),(.4,.95,-1.1)]
PB={}
def pb(d,cv):
    k=(round(d,2),round(cv,2))
    if k not in PB:len(PB)>6 and PB.clear();PB[k]=pitblock(*k)
    return PB[k]
def PIT(t):
    a,b=CUT[4],CUT[5];d=S(t,a+.2,24.1);cv=S(t,25.3,26.5);u=S(t,a,b);v=V3((mix(-2.2,1.2,u),mix(-9.8,-8.4,u),mix(2.9,1.7,u)),(0,1,mix(.5,-.2,u)),1180,1090);m=Mesh()
    for i,(x,y,z) in enumerate(PE):
        q=clip((t-24.15-.10*i)/.35)
        if q>0:egg(m,x,y-.3,mix(1.6,z,q*q),.385,tuple(int(k*(.94+.02*(i%4))) for k in EG))
    A=[pb(d,cv),TR,m.arr()]
    if t<25.6:A.append(moved(dino(t,1.6,walk=.25,hd=1.5),mix(-9.5,-10.5,u),12,0,-12,1.0))
    if t>26.55:x=mix(9,4.6,S(t,26.5,28.0));A.append(moved(croc_(t),x,3.2,.42,180,.95))
    f=v.draw(join(*A),CR,t,sb=(0,3,24),rock=2.);c=ctx(f);g=np.random.default_rng(5);P_=[]
    for t0,t1 in((a+.2,24.2),(25.3,26.5)):
        if t0<t<t1+.3:
            for i in range(26):w=g.random(4);q=((t-t0)*1.3+w[0])%1;P_.append((-2.8+5.6*w[1],.5+1.5*w[2],.1+1.6*q,.35+.5*w[3],.5*math.sin(math.pi*q)*clip((t1+.3-t)/.4)))
    puffs(c,v,P_,(206,164,112),t);L2(c,'THEY DUG|A PIT...',t,a+.1,24.5,WH);L2(c,'...AND BURIED|THE EGGS',t,24.6,26.6,YE);L2(c,'JUST LIKE|CROCODILES!',t,26.7,b,GR);return f,c
def croc_(t):
    from beasts import croc
    return croc(t*.7,(96,112,72),(196,190,146))
def CLOSE(t):
    a,b=CUT[5],CUT[6]
    if t<33.3:
        u=S(t,a,33.3);v=V3((mix(-3,1.5,u),mix(-12,-11,u),mix(9.5,7.5,u)),(.5,mix(10,12,u),mix(.5,2.6,u)),1180,1150);A=[GR_,EX1,TR,*NM_]
        if t>30.1:A.append(moved(dino(t,1.5,walk=.2,hd=1.0),mix(-13,-6.5,S(t,30.1,31.8)),24,0,0,1.25))
        f=v.draw(join(*A),CR,t,sb=(0,12,44),rock=1.5);c=ctx(f);k=S(t,a+.5,a+1.1)
        I=sorted(range(92),key=lambda i:math.hypot(NS[i][0]-.5,NS[i][1]-8))[:5]
        for i,j in((0,1),(0,2),(0,3)):
            p,q=[v(*NS[I[e]],.5) for e in(i,j)]
            if p and q:dashline(c,[p[:2],(mix(p[0],q[0],k),mix(p[1],q[1],k))],9,CYN)
        L2(c,'NESTS SO CLOSE|TOGETHER...',t,a+.1,30.1,WH);L2(c,'...NO ROOM FOR|SUCH A GIANT!',t,30.2,33.2,YE);return f,c
    u=S(t,33.3,b);v=V3((mix(1.6,-.6,u),mix(-4.6,-4.1,u),mix(1.7,1.4,u)),(0,1.6,.55),1180,1130);m=Mesh();z=float(gz(0,1.5))+.02;clutch(m,.9,2.6,z+.2,5,.34,7)
    for s in range(14):a_=s*.449;m.add([[(-.9+.36*math.cos(a_),2.0+.36*math.sin(a_),z),(-.9+.36*math.cos(a_+.449),2.0+.36*math.sin(a_+.449),z),(-.9+.40*math.cos(a_+.22),2.0+.40*math.sin(a_+.22),z+.30+.10*(s%3))]]*2,EG)
    A=[GR_,EX1,TR,m.arr(),moved(baby(t),mix(-1.2,.5,R(t,33.3,b)),.5,float(gz(0,.5)),-10,1.25),moved(baby(t,2),mix(.9,2.0,R(t,33.3,b)),1.1,float(gz(1.4,1.1)),20,1.1),moved(baby(t,4,(160,128,92)),-1.0+.1*math.sin(t),2.0,z,-60,1.0)];f=v.draw(join(*A),CR,t,sb=(0,2,10),rock=1.5);c=ctx(f);L2(c,'BABIES PROBABLY|GREW UP ALONE',t,33.45,b,CYN);return f,c
def LAVA(t):
    a,b=CUT[6],CUT[7];mud=1.5*S(t,38.2,39.3);lv=2.6*S(t,39.55,41.3);u=S(t,a,b);v=V3((mix(-2,1,u),mix(-12.5,-12,u),mix(2.6,4.0,u)),(0,2,mix(-.8,1.0,u)),1180,1100);hot=1-S(t,41.6,43.0);tot=mud+lv;L=[]
    for h0,h1,cc in((2.3,2.6,(70,62,66)),(1.5,2.3,(56,50,54)),(.75,1.5,(74,66,68)),(0,.75,(58,52,56))):
        if lv>h0:L.append((tot-mud-min(lv,h1),tot-mud-h0,cc))
    if mud>.01:L.append((lv,lv+mud*.5,(150,126,88)));L.append((lv+mud*.5,lv+mud,(166,140,98)))
    m=Mesh();Z=ZZ+tot+(.10*np.sin(XX*1.7+t*.6)*np.sin(YY*1.3) if lv>0 else 0)
    for i in range(len(GX)-1):
        x,q=GX[i],GX[i+1];z,w=float(TOP[i])+tot,float(TOP[i+1])+tot
        for d0,d1,cc in L:
            if d1-d0>.01:m.quad((x,0,z-d1),(q,0,w-d1),(q,0,w-d0),(x,0,z-d0),cc,5)
    if lv>0:
        def col(T):n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;k=np.clip(.55+1.1*smp(N2,p[:,0]+t*.5,p[:,1]-t*.8,3.),0,1)[:,None]*hot;q=np.float32((1.0,.40,.08))*k+np.float32((.20,.17,.18))*(1-k);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
        G_=sheet_(XX,YY,Z,col)
    else:G_=sheet_(XX,YY,Z,gcol((.58,.50,.34),(.68,.56,.38))) if mud>0 else GREEN
    A=[G_,FR,m.arr(),FE]
    if lv<=0:A.append(moved(TR,0,0,mud*.6))
    f=v.draw(join(*A),CR if lv<=0 else dict(CR,top=(.20,.14,.16),hor=(.72,.40,.24),sunc=(1.05,.74,.52),fog=.004),t,sb=(0,4,26),rock=2.);c=ctx(f)
    if lv>.05 and hot>.05:
        xs=np.linspace(-9,9,80);P=[v(x,0,float(np.interp(x,GX,TOP))+tot+.05) for x in xs];gline(c,[p[:2] for p in P if p],(255,140,40),10,.95*hot);g=np.random.default_rng(6);P_=[]
        for i in range(30):w=g.random(4);q=(t*.3+w[0])%1;P_.append((-14+28*w[1],2+20*w[2],tot+6*q,.8+2.*q,.34*math.sin(math.pi*q)*hot))
        puffs(c,v,P_,(120,100,96),t)
    k=S(t,42.2,42.8)
    for i,(x,z) in enumerate(CP):p=v(x,-.3,z+.1);k>0 and p and (c.new_path(),c.save(),c.translate(*p[:2]),c.scale(1,.72),c.arc(0,0,v.f/p[2]*1.75,0,7),c.restore(),c.set_line_width(9),rgb(c,YE,k),c.stroke())
    L2(c,'HOW DID THE|EGGS SURVIVE?',t,a+.05,38.1,WH);L2(c,'FIRST, MUD|COVERED THEM',t,38.2,39.5,YE);L2(c,'THEN LAYERS|OF LAVA!',t,39.58,41.6,HOT);L2(c,'SLOWLY THEY|TURNED TO STONE',t,41.7,b,CYN);note(c,t,38.3,b,'Simple drawing, sizes not to scale');return f,c
def halfegg(m,r,col,inn,w=.10,x=0,y=0,z=1.):               # shell cut open towards the camera
    n=30;ps=np.linspace(0,math.pi,17)
    for R0,cc,s in((r,col,1),(r*(1-w),inn,-1)):
        R_=[[(x+R0*math.sin(p)*math.cos(a),y+R0*math.sin(p)*math.sin(a),z-R0*math.cos(p)) for a in np.linspace(0,math.pi,n)] for p in ps];m.loft(R_,cc,close=False)
    for i in range(48):
        p,q=i*2*math.pi/48,(i+1)*2*math.pi/48;f=lambda k,a:(x+k*math.sin(a),y-.01,z-k*math.cos(a));m.quad(f(r*(1-w),p),f(r*(1-w),q),f(r,q),f(r,p),(250,240,214))
_m=Mesh();halfegg(_m,1.55,EG,(150,112,78),.09,z=1.6);HE=_m.arr();_m=Mesh();halfegg(_m,.92,(240,206,150),(206,120,70),.13,z=1.5);HI_=_m.arr();_m=Mesh();bigegg(_m,0,0,1.6,1.55);EGB=_m.arr()
def TWIN(t):
    a,b=CUT[7],CUT[8];k=S(t,45.35,46.1);u=S(t,a,b);v=V3((mix(1.6,-.5,u),mix(-9.2,-7.6,u),mix(2.9,2.3,u)),(0,0,1.65),1180,1120);A=[TB]
    if k<.02:A.append(moved(EGB,.05*math.sin(t*22)*S(t,45.0,45.3),0))
    else:
        A+=[HE]
        h=EGB[0].reshape(-1,3,3);sel=h.mean(1)[:,1]<0;A.append(moved([q[sel] for q in EGB],-4.6*k,-.6*k,0,-25*k))
        q=S(t,45.9,46.7);q>0 and A.append(moved(HI_,0,-.02,1.5*(1-q),0,q))
    f=v.draw(join(*A),LT,t,sb=(0,0,10),rock=1.5);c=ctx(f);p=v(0,-.1,1.5)
    q=S(t,46.5,46.9);q>0 and (c.new_path(),c.arc(p[0],p[1],v.f/p[2]*1.06*(1+.03*math.sin(t*7)),0,7),c.set_line_width(12),rgb(c,YE,q),c.stroke())
    L2(c,'THE STRANGEST|THING?',t,a+.05,45.25,WH);L2(c,'AN EGG INSIDE|AN EGG!',t,45.4,47.5,YE);L2(c,'BEFORE THIS: SEEN|ONLY IN BIRDS',t,47.6,b,CYN);note(c,t,a+.1,b,'Simple drawing of one rare egg')
    al=pop(t,48.5,.4)
    if al>.03:bird(c,W/2,1480,al*1.5,t)
    return f,c
def bird(c,x,y,q,t):                                         # a hen
    c.save();c.translate(x,y+6*math.sin(t*6));c.scale(q,q);c.new_path();c.move_to(-120,-40);c.curve_to(-150,-130,-90,-120,-70,-60);c.curve_to(-30,-50,20,-60,50,-130);c.curve_to(70,-170,120,-160,118,-115);c.curve_to(112,-30,90,70,-10,72);c.curve_to(-90,72,-120,20,-120,-40);c.close_path();rgb(c,(250,246,236),1);c.fill_preserve();c.set_line_width(7);rgb(c,(60,44,36),1);c.stroke()
    path(c,[(116,-128),(156,-112),(114,-100)]);c.close_path();rgb(c,(250,170,40),1);c.fill();c.new_path();c.arc(88,-128,7,0,7);rgb(c,(20,16,14),1);c.fill();c.new_path()
    for i in range(3):c.arc(66+18*i,-164+4*abs(i-1),13,0,7);c.close_path()
    rgb(c,RE,1);c.fill();c.new_path();c.move_to(-60,-10);c.curve_to(-20,40,30,30,40,-20);c.set_line_width(7);rgb(c,(200,180,150),1);c.stroke()
    for s in(-14,26):path(c,[(s,72),(s,112),(s+20,116)]);c.set_line_width(8);rgb(c,(250,170,40),1);c.stroke()
    c.restore()
def NURS(t):
    a,b=CUT[8],CUT[9];u=S(t,a,b);v=V3((mix(-6,4,u),mix(-13,-15,u),mix(4.5,6.5,u)),(0,16,mix(3.6,3.2,u)),1180,1130);A=[GREEN,EX2,TR,*NM_[:60]]+[moved(dino(t+i,1.5,cc,hd=h),x+.5*(t-a)*d,y,0,r,s) for i,(x,y,r,s,d,h,cc) in enumerate(((-9,30,0,1.25,1,0.,(126,122,98)),(12,40,180,1.2,-1,.8,(140,116,88)),(-2,54,10,1.1,1,.3,(118,126,100))))];f=v.draw(join(*A),CR,t,sb=(0,16,50),rock=1.5);c=ctx(f);L2(c,'THIS VALLEY|WAS ONCE...',t,a+.05,52.65,WH);L2(c,'A DINOSAUR|NURSERY!',t,52.74,b,YE);lay(c,'Drawing',38,W/2,H-150,t,a+.1,b,0,.85);return f,c
def END(t):
    a=CUT[9];u=S(t,a,58.3);v=V3((mix(2.5,-.5,u),mix(-12,-9.5,u),mix(4.0,1.6,u)),(0,0,mix(.6,-1.0,u)),1180,1100);m=Mesh();pman(m,2.6,1.2,float(gz(2.6,1.2)),(226,110,50),face=-100,arm=.3);f=v.draw(join(GREEN,FR,TR,m.arr()),CR,t,sb=(0,4,26),rock=2.);c=ctx(f);L2(c,'WHAT IS HIDDEN|UNDER YOUR PLACE?',t,a+.1,99,YE)
    for i,(x,z) in enumerate(((-3.2,-2.4),(0,-2.9),(3.0,-2.3))):p=v(x,-.2,z);k=pop(t,a+.8+.25*i);p and k>.03 and glow(c,'?',int(230*k),p[0],p[1],9,0,99,(255,255,255),0)
    return f,c
CUT=[4.25,8.65,10.15,16.15,22.63,28.35,36.18,43.78,50.6,54.68]
SCN=[HOOK,MAPD,NEST,DINO,EGGS,PIT,CLOSE,LAVA,TWIN,NURS,END]
