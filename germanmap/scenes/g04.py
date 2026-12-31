import size;size.tall(70.0)
from gx import *
T=lambda s,n=0,e=0:at(4,s,n,e)
CON=(206,204,196);CD=(170,168,162);BLUE=(36,112,150);SAND=(190,164,118);SOIL=(156,132,100);EW,EH,EL_=7.0,4.6,44.
CC=((206,52,44),(50,110,200),(240,190,60),(240,240,240),(60,64,72),(80,160,90),(170,170,176))
def elem(m,x,y,z,L=EL_,bulk=0,lights=1,col=CON,cutr=0,bc=(196,74,56)):   # z = front end, y = underside; three tubes, two lanes each
    X=[-7,-6.45,-2.35,-1.85,1.85,2.35,6.45,7];z1=z-L;m.box(x-EW,x+EW,y,y+.55,z1,z,col,4,1.2)
    if not cutr:m.box(x-EW,x+EW,y+EH-.55,y+EH,z1,z,col,4,1.2)
    for a,b in((X[0],X[1]),(X[2],X[3]),(X[4],X[5]),(X[6],X[7])):m.box(x+a,x+b,y+.55,y+EH-.55,z1,z,col,4,1.2)
    for a,b in((X[1],X[2]),(X[3],X[4]),(X[5],X[6])):
        m.box(x+a,x+b,y+.55,y+.60,z1,z,(74,76,82),3);c_=(a+b)/2
        for k in range(int(L//6)):m.box(x+c_-.05,x+c_+.05,y+.61,y+.63,z-1-k*6-2.4,z-1-k*6,(240,240,236),0)
        if lights:
            for k in range(int(L//4)):m.box(x+c_-.5,x+c_+.5,y+EH-.62,y+EH-.56,z-.8-k*4-1.6,z-.8-k*4,(255,246,214),2,1.5)
        if bulk>0:
            h=(EH-1.1)*bulk
            for zz in(z-.35,z1+.1):m.box(x+a,x+b,y+.55,y+.55+h,zz,zz+.25,bc,4,1.)
LN=(-5.4,-3.4,-1.0,1.0,3.4,5.4)
def cars(m,t,x=0,y=-15.6,z0=6,L=170,sp=13,jam=0,n=9,q=.78):
    for k,lx in enumerate(LN):
        dr=1 if k<4 else -1
        for i in range(n):
            s_=((i*L/n+k*7.3+(t*sp if not jam else .35*math.sin(t*.8+k)))%L);z=z0-s_ if dr>0 else z0-L+s_
            if z<z0-.5:m.join((truck3 if (i*3+k)%7==0 else car3)(CC[(i*2+k*3)%7]),x+lx,y+.62,z,ry=math.pi/2 if dr>0 else -math.pi/2,q=q*(.62 if (i*3+k)%7==0 else 1))
def ship(m,x,y,z,ry=0,q=1.,col=(38,60,104)):
    s=M3();L=26;s.box(-L,L-5,-2.6,2.6,-5,5,col,0);s.quad((L-5,2.6,5),(L+3,3.2,0),(L-1,-2.6,0),(L-5,-2.6,5),col,0);s.quad((L-5,2.6,-5),(L-5,-2.6,-5),(L-1,-2.6,0),(L+3,3.2,0),tuple(int(v*.85) for v in col),0);s.add([(L-5,2.6,5),(L-5,2.6,-5),(L+3,3.2,0)],(0,1,0),(150,70,60),0);s.box(-L,L-5,-2.7,-1.5,-5.05,5.05,(170,60,50),0)
    r=np.random.default_rng(6);K_=((214,70,52),(40,110,180),(236,170,50),(70,150,110),(230,230,226),(150,84,60))
    for i in range(11):
        for j in range(4):
            for h in range(2+int(r.integers(1,4))):s.box(-19+i*3.7,-15.5+i*3.7,2.65+h*1.5,4.1+h*1.5,-4.8+j*2.45,-2.5+j*2.45,K_[int(r.integers(6))],0)
    s.box(-L+.6,-L+4.8,2.6,13,-4.4,4.4,(240,240,236),0);s.box(-L+3.6,-L+4.85,10.6,12,-4.2,4.2,(60,84,110),0);s.tube((-L+2,13,0),(-L+2,16,0),.9,.8,(236,120,40),0);m.join(s,x,y,z,ry=ry,q=q)
def tug(m,x,y,z,ry=0,q=1.):
    s=M3();s.box(-4,3,-.8,1.0,-1.7,1.7,(196,50,44),0);s.quad((3,1.0,1.7),(5.2,1.5,0),(4.4,-.8,0),(3,-.8,1.7),(196,50,44),0);s.quad((3,1.0,-1.7),(3,-.8,-1.7),(4.4,-.8,0),(5.2,1.5,0),(160,40,36),0);s.add([(3,1.,1.7),(3,1.,-1.7),(5.2,1.5,0)],(0,1,0),(120,84,60),0);s.box(-1.6,1.8,1,3.0,-1.2,1.2,(244,244,240),0);s.box(-.2,1.84,3.,4.3,-1,1,(70,100,130),0);s.box(-.3,1.9,4.3,4.5,-1.1,1.1,(244,244,240),0);s.tube((-1.,3,0),(-1.,5.4,0),.38,.34,(30,30,34),0);m.join(s,x,y,z,ry=ry,q=q)
# ---- the river, cut open. z goes along the tunnel, x along the river
BY=-9.;TB=-16.2;PR=[(-120,BY),(-13.4,BY),(-9.2,TB),(9.2,TB),(13.4,BY),(120,BY)];ZF=-420.
ST=M3();_r=np.random.default_rng(12)
for k in range(150):x=-150+300*_r.random();z=-262-60*_r.random();h=5+10*_r.random();ST.box(x-4,x+4,-1,h,z-4,z+4,((206,120,92),(222,206,178),(180,150,126),(236,232,222))[k%4],7,1.5);ST.box(x-4.2,x+4.2,h,h+1.2,z-4.2,z+4.2,(120,76,62),4,1.)
ST.box(-300,300,-30,-.6,-440,-250,(120,150,86),4,3.)
for x,hh in((-34,46),(26,52)):ST.box(x-3,x+3,0,hh*.55,-285,-279,(168,92,70),4,1.);ST.tube((x,hh*.55,-282),(x,hh,-282),3.6,.1,(84,150,128),0,n=8)
for k in range(5):
    x=52+k*15;[ST.box(x+a-.6,x+a+.6,0,20,-252,-250.8,(60,96,160),0) for a in(-4,4)];ST.box(x-5,x+5,20,21.4,-253,-249.8,(60,96,160),0);ST.box(x-1,x+1,21,22.5,-262,-226,(60,96,160),0);ST.tube((x,22,-250),(x,32,-250),.5,.4,(60,96,160),0,n=6)
G3.keep('hafen',ST)
def bed(m,trench=1.,cover=0.,bore=None):
    P=[(a,b if b>TB else mix(BY,TB,trench)) for a,b in PR]
    for (a,ya),(b,yb) in zip(P,P[1:]):m.quad((a,-90,0),(b,-90,0),(b,yb,0),(a,ya,0),SOIL,1,1.6);m.quad((a,ya,0),(b,yb,0),(b,yb,-250),(a,ya,-250),SAND,4,1.6)
    if cover>0:
        t_=mix(TB+.4,BY+.02,cover);xs=mix(9.2,13.4,cover)
        for s_ in(1,-1):m.quad((s_*7,TB,.03),(s_*9.2,TB,.03),(s_*xs,t_,.03),(s_*7,t_,.03),(204,180,130),4,1.)
        if t_>TB+EH+.5:m.quad((-7,TB+.5+EH,.03),(7,TB+.5+EH,.03),(7,t_,.03),(-7,t_,.03),(204,180,130),4,1.)
        m.quad((-xs,t_,0),(xs,t_,0),(xs,t_,-250),(-xs,t_,-250),(200,176,126),4,1.4)
def elbe(t,cam,extra=None,trench=1.,cover=0.,al=.42,holes=(),wave=1,surf=.62,**k):
    d=M3();g=M3();bed(d,trench,cover)
    if extra:extra(d)
    n=14;X=np.linspace(-120,120,n+1);g.quad((-120,BY-0.,.06),(120,BY-0.,.06),(120,0,.06),(-120,0,.06),(40,130,170),10,al)
    if trench>0 and cover<.5:g.quad((-9.2,TB,.06),(9.2,TB,.06),(13.4,BY,.06),(-13.4,BY,.06),(40,130,170),10,al)
    for a,b in zip(X,X[1:]):g.quad((a,0,.06),(b,0,.06),(b,0,-252),(a,0,-252),(34,104,140),10,surf)
    for i in range(30 if wave else 0):x=((i*17.3+t*5)%150)-75;z=-3-(i*29.7)%190;d.box(x,x+2.6,.03,.06,z,z+.16,(226,244,250),2,.95)
    e,a,f=cam;return G3.draw(['hafen'],[d],e,a,fv=f,glass=g,srange=95,sat=(0,-4,-30),t=t,holes=holes,**{**dict(fog=(190,520),sun=(.5,.75,.55)),**k})
EY=TB+.4
def laid(m,n,**k):
    for i in range(n):elem(m,0,EY,-.02-i*(EL_+.25),**k)
def tl(p=1.):return [((lx,EY+3.2,-3-9*j),(1.3*p,1.2*p,.95*p),11) for lx in(-4.4,0,4.4) for j in range(3)]
# ---- the dry dock
def dock(t,cam,h=1.,wl=None,n=8.,bulk=0.,extra=None,lift=0.,openr=0,tint=None,**k):
    d=M3();w=M3();d.box(-160,-24,-60,0,-260,40,(170,160,130),4,2.4);d.box(24,160,-60,0,-260,40,(170,160,130),4,2.4);d.box(-24,24,-60,-7,-260,40,(196,184,160),4,2.);d.box(-24,24,-60,0,-260,-206,(170,160,130),4,2.4)
    for s_ in(-1,1):d.quad((s_*24,-7,8),(s_*24,-7,-206),(s_*24,0,-206),(s_*24,0,8),(150,146,138),4,1.4)
    d.box(-24,24,-7,.6,6,8,(150,150,150),4,1.) if k.pop('wall',0) else 0
    fl=(wl if wl is not None else -9)
    for i in range(8):
        a=clip(n-i)
        if a<=0:continue
        x=-10.6 if i%2==0 else 10.6;z=-3-(i//2)*50;y=max(-7,fl-EH*.70)+.10*math.sin(t*1.6+i)*(fl-EH*.70>-7);q=M3();elem(q,0,0,0,bulk=bulk,lights=0,cutr=openr and i==openr-1);A_=q.arr().copy();A_[:,1]*=max(.02,a*h);q.v=[A_];d.join(q,x,y,z)
    for i in range(26):x=(-22.5,0.,22.5)[i%3]+.6*math.sin(i);z=-4-i*6.5;(wl is None or wl<-6) and d.join(man3(t,i,.6,col=((240,140,30),(50,110,190),(230,200,60))[i%3]),x,-7,z+2*math.sin(t*.7+i),ry=i,q=1.25)
    for x,z,s_ in((-31,-30,1),(31,-80,-1),(-31,-135,1)):
        d.box(x-1.2,x+1.2,0,30,z-1.2,z+1.2,(238,178,40),0);j=M3();j.box(-9,34,29,30.4,-.8,.8,(238,178,40),0);j.box(-9,-5.5,26,29,-1.4,1.4,(120,120,122),0);j.tube((21,29,0),(21,9+3*math.sin(t+x),0),.10,.10,(50,50,54),n=5);j.box(19.5,22.5,7.6+3*math.sin(t+x),9+3*math.sin(t+x),-1.,1.,(160,110,70),0);d.join(j,x,0,z,ry=(0 if s_>0 else math.pi)+.35*math.sin(t*.35+z))
    for i in range(40):x=(-1 if i%2 else 1)*(38+(i*7.7)%60);tr3(d,x,-(i*13.3)%230-4,6,i)
    if wl is not None and wl>-6.95:w.quad((-24,wl,6),(24,wl,6),(24,wl,-206),(-24,wl,-206),(44,128,168),5,2.)
    if extra:extra(d,w)
    e,a,f=cam;return G3.draw([],[d],e,a,fv=f,water=w,srange=95,sat=(0,-4,-50),t=t,**{**dict(fog=(180,420),sun=(.45,.8,.4)),**k})
def eiffel(m,x,y,z,h=10.):
    c_=(150,104,70);f=lambda u:.30*h*(1-u)**2.2*.55+.012*h
    for s_ in(1,-1):
        for r_ in(1,-1):
            U=np.linspace(0,.72,7)
            for a,b in zip(U,U[1:]):m.tube((x+s_*f(a),y+a*h,z+r_*f(a)),(x+s_*f(b),y+b*h,z+r_*f(b)),.028*h*(1-a*.7),.028*h*(1-b*.7),c_,0,n=6)
    for u,e in((.17,1.18),(.35,1.2),(.74,1.6)):q=f(u)*e;m.box(x-q,x+q,y+u*h,y+u*h+.03*h,z-q,z+q,c_,0)
    m.tube((x,y+.70*h,z),(x,y+h,z),.022*h,.006*h,c_,0,n=6)
t1=T('Das ist der');t2=T('Oben fahren');t3=T('Aber wie');t4=T('Unter der Elbe');t5=T('Arbeiter');t6=T('So viel');t7=T('Dann lassen');t8=T('Innen ist');t9=T('Schlepper');t10=T('Unten im');t11=T('Dort sinken');t12=T('Im Januar');t13=T('Aber bald');t14=T('Für die');t15=T('An der flachsten');t16=T('Wenn du')
def floatel(d,t,x,z=-34,ry=math.pi/2,rope=1,lights=0):   # one element afloat, pulled along the river
    y=-EH*.62+.12*math.sin(t*1.7);q=M3();elem(q,0,0,EL_/2,bulk=1,lights=0);d.join(q,x,y,z,ry=ry,rz=0);
    if rope:
        for s_ in(-1,1):
            tug(d,x+40,.3+.12*math.sin(t*2+s_),z+s_*7,ry=-s_*.12,q=1.7);a=(x+22,1.4,z+s_*4.5);b=(x+33.6,1.9,z+s_*6.6);d.tube(a,b,.10,.10,(60,50,40),0,n=5)
            for k in range(7):d.box(x+31-k*3.2,x+32.6-k*3.2,.04,.09,z+s_*(8.6+k*.55),z+s_*(9.0+k*.55),(240,250,252),2,1.)
def hole(w,x0,x1,z0,z1,y=0.,col=(38,116,158)):           # water with a dry gap where the box floats
    for a,b,c_,e in((-260,x0,140,-252),(x1,260,140,-252),(x0,x1,140,z1),(x0,x1,z0,-252)):
        if b>a and c_>e:w.quad((a,y,c_),(b,y,c_),(b,y,e),(a,y,e),col,5,2.2)
def sea(t,cam,z1=6.,bulk=.72,extra=None,speed=0.,tugs=1,inside=1,**k):   # one box afloat, its front towards us
    d=M3();w=M3();y=-EH*.62+.12*math.sin(t*1.7);q=M3();elem(q,0,0,0,bulk=bulk,lights=1,bc=(222,78,54));d.join(q,0,y,z1);hole(w,-6.98,6.98,z1-EL_+.02,z1-.02)
    if tugs:
        for s_ in(-1,1):
            tug(d,s_*9.4,.25+.12*math.sin(t*2+s_),z1+13,ry=-math.pi/2+s_*.22,q=.95);d.tube((s_*4.5,y+EH,z1),(s_*8.8,1.6,z1+9.6),.09,.09,(60,50,40),0,n=5)
            for j in range(8):zz=z1+12-j*3.1-((t*4)%3.1);d.box(s_*(7.6+j*.5)-.1,s_*(7.6+j*.5)+.25,.04,.09,zz,zz+1.5,(244,252,254),2,1.)
    for i in range(34 if speed else 0):x=((i*23.7)%110)-55;z=60-((i*17.9+t*speed)%200)*-1-100;abs(x)>9 and d.box(x,x+.16,.03,.06,z,z+2.4,(226,244,250),2,.95)
    if extra:extra(d,w)
    e,a,f=cam;return G3.draw(['hafen'],[d],e,a,fv=f,water=w,srange=70,sat=(0,0,-6),t=t,**{**dict(fog=(190,520),sun=(.5,.75,.55),lights=[((lx,y+3.4,z1-3-9*j),(1.,.95,.8),10) for lx in(-4.4,0,4.4) for j in range(3)]),**k})
def A(t):
    f=sea(t,cam3(t,(-.8,(-7,14,45),(0,0,1),50),(1.4,(-5,12,41),(0,0,1),50),(t1+.1,(-13,16,40),(0,-.4,-4),52)),z1=mix(1,7,t/2.7),speed=9);c=ctx(f)
    glow(c,'Ein Tunnel schwimmt?',140,W/2,262,t,-.3,T('Kein Witz')-.05,YL);glow(c,'Kein Witz!',190,W/2,262,t,T('Kein Witz'),t1,WAT);return f,c
C0=(9.913,53.541)
def road(c,cam,al=1.,u=1.,tu=0.):
    for L in G_['a7']:
        Q=clipl(PP(cam,L))
        if len(Q)>1:gline(c,Q,YL,8,al)
    for L in G_['a7t']:
        Q=clipl(PP(cam,L))
        if len(Q)>1 and tu>0:gline(c,Q,RE,17,tu)
def Bq(t):
    h=T('Hamburg');cam=dive(t,t1,h+.25,(10.0,52.6),C0,125,13500,(0,16),(0,-10),1.03);f=pm(cam,['ham']);c=ctx(f);area(c,cam,B['HAMBURG'],RE,.3*(1-lz(cam,900,4000)),6,1-lz(cam,900,4000));k=lz(cam,3000,9000);road(c,cam,k,1,k*S(t,h-.1,h+.3))
    if cam.z>6000:lay(c,'Elbe',84,*cam(9.888,53.5425)[:2],t,h+.05,t2,-10);label(c,'Elbtunnel',cam(9.916,53.5445)[0]+225,cam(9.916,53.5445)[1],t,h-.05,t2,76)
    glow(c,'Hamburg',215,W/2,300,t,h,t2,WH);return f,c
def drive(t,cam,sx,jam=0,lab=1,cov=1.):
    return elbe(t,cam,lambda d:(laid(d,4),cars(d,t,y=EY,jam=jam,n=9 if not jam else 24),ship(d,sx,.8,-52,0,1.35)),cover=cov,lights=tl())
def Cq(t):
    u=T('unten rollen');z=T('hundertzwanzigtausend');f=drive(t,cam3(t,(t2,(-17,12,34),(-2,1,-40),54),(u-.1,(-12,5,31),(-2,-2.5,-30),52),(u+.6,(-3,-9.5,23),(0,-12.4,-8),50),(t3+.1,(3,-10.5,17),(0,-13.2,-10),52)),-44+(t-t2)*13);c=ctx(f)
    glow(c,'oben Schiffe',170,W/2,262,t,t2+.15,u-.05,WAT);glow(c,'unten Autos',180,W/2,262,t,u,z-.1,YL);v=mix(100000,120000,S(t,z-.05,z+.7));glow(c,num(round(v,-3))+' am Tag',150,W/2,262,t,z,t3,YL);return f,c
def Dq(t):
    f=elbe(t,cam3(t,(t3,(-14,11,33),(0,-2,-30),52),(t4+.1,(-5,3,30),(0,-6,-18),52)),lambda d:ship(d,30-(t-t3)*9,.8,-70,math.pi,1.35),trench=0.);c=ctx(f);glow(c,'Aber wie?',205,W/2,262,t,t3+.05,t4,YL);x,y=G3.pt(0,-14,0)[:2];q=pop(t,T('eine Autobahn'))
    if q>.02:label(c,'?',x,y,t,T('eine Autobahn'),t4,260,rot=0);dash(c,[(60,y-140),(W-60,y-140)],8,.9*q,YL,(30,22));dash(c,[(60,y+150),(W-60,y+150)],8,.9*q,YL,(30,22))
    return f,c
def tbm(m,x,y,z,t,r=3.6,L=16,col=(214,60,48)):
    m.tube((x,y,z-L),(x,y,z-.8),r*.97,r*.97,(210,212,216),0,n=30);m.tube((x,y,z-.8),(x,y,z),r,r,col,0,n=30)
    for k in range(8):a=t*1.6+k*math.pi/4;m.tube((x+.4*math.cos(a),y+.4*math.sin(a),z+.10),(x+r*.94*math.cos(a),y+r*.94*math.sin(a),z+.10),.24,.24,(246,226,190),0,n=6);[m.ball((x+r*q*math.cos(a),y+r*q*math.sin(a),z+.35),.17,(80,84,92),0,n=6) for q in(.35,.6,.85)]
    m.ball((x,y,z+.1),.75,(246,226,190),0,n=12)
def D2(t):
    k=T('nicht gebohrt')-.1;f=elbe(t,cam3(t,(t4,(-5,2,30),(0,-9,-12),50),(t5+.1,(5,-2,25),(0,-12,-6),50)),lambda d:tbm(d,0,-15,.3+.9*S(t,t4,k),t if t<k else k),trench=0.,holes=[((0,-15,0,-15),3.75,0)]);c=ctx(f)
    x,y=G3.pt(0,-15,1)[:2];cross(c,x,y,250,pop(t,k));glow(c,'nicht gebohrt!',175,W/2,262,t,k,t5,RE);return f,c
def Eq(t):
    a=T('acht riesige');b=T('Jeder');l_=T('hundertzweiunddreißig');g=T('sechsundvierzigtausend');n=mix(0,8,R(t,t5+.1,T('Beton')+.3))
    cam=cam3(t,(t5,(-46,44,46),(0,-6,-70),50),(a,(-34,38,42),(0,-6,-62),50),(b,(-22,30,38),(0,-7,-48),50),(l_,(-36,21,14),(-9,-5,-26),50),(g,(-33,17,17),(-9,-5,-22),48),(t6+.1,(-30,13,20),(-9,-4,-18),48));f=dock(t,cam,n=n);c=ctx(f)
    glow(c,'8 Kästen',200,W/2,262,t,a-.3,T('in einem trockenen')-.05,YL);glow(c,'trockenes Becken',150,W/2,262,t,T('trockenen'),b,WH)
    if t>l_-.1:dim(c,G3.pt(-18.4,-2.0,-3)[:2],G3.pt(-18.4,-2.0,-47)[:2],S(t,l_-.05,l_+.7),YL)
    glow(c,'132 Meter',205,W/2,262,t,l_,g-.35,YL);v=mix(40000,46000,S(t,g-.3,g+.7));glow(c,'46.000 Tonnen',165,W/2,262,t,g-.3,t6,RE);return f,c
def Fq(t):                                               # four Eiffel towers on the scale
    e=T('vier');d=M3();d.box(-300,300,-1,0,-400,200,(128,164,92),4,2.4);n=sum(t>e-.35+.2*i for i in range(4));w_=.34*(1-S(t,e+.35,e+1.0))-.015*math.sin(t*3)*(t>e+.6)
    s=M3();s.tube((-19,0,0),(19,0,0),.55,.55,(236,180,50),0);s.box(-30,-8.2,1.0,1.8,-6,6,(110,114,124),0);s.box(8.2,30,1.0,1.8,-6,6,(110,114,124),0)
    q=M3();elem(q,0,0,22,bulk=1,lights=0);s.join(q,-19,1.8,0,ry=math.pi/2,q=.47)
    for i in range(4):
        u=pop(t,e-.35+.2*i)
        if u>.03:eiffel(s,11.2+5.2*i,1.8+7*(1-min(1,u)),0,14.5)
    d.join(s,0,11,0,rz=w_);d.tube((0,0,0),(0,11,0),1.7,.7,(80,84,96),0);d.box(-6,6,0,1.2,-4,4,(80,84,96),0)
    for i in range(30):tr3(d,-70+i*4.9,-34-(i*7)%40,7+(i%3),i)
    cam=cam3(t,(t6,(-12,28,146),(0,9,0),46),(t7+.1,(5,26,142),(0,9.5,0),46));f=G3.draw([],[d],cam[0],cam[1],fv=cam[2],srange=70,sat=(0,5,0),t=t);c=ctx(f);glow(c,'= 4 Eiffeltürme!',160,W/2,262,t,e+.35,t7,YL);return f,c
def Gq(t):                                               # water comes, they float
    s_=T('schwimmen');wl=mix(-7,-1.0,S(t,T('Wasser')-.1,s_+.2));L=T('nur Luft');v=T('vorne');h=T('hinten');bk=S(t,v-.05,v+.35)
    if t<t8:f=dock(t,cam3(t,(t7,(-30,22,28),(-3,-6,-34),50),(T('Und die Kästen'),(-24,15,24),(-4,-4,-30),50),(t8+.1,(-19,9,18),(-6,-2.5,-22),50)),wl=wl,bulk=1.,wall=1);c=ctx(f);glow(c,'Wasser marsch!',165,W/2,262,t,T('Wasser'),T('Und die Kästen')-.02,WAT);glow(c,'Sie schwimmen!',170,W/2,262,t,s_-.15,t8,GR);return f,c
    def ex(d,w):
        y=-EH*.62+.12*math.sin(t*1.7)
        for a,b in((-6.45,-2.35),(-1.85,1.85),(2.35,6.45)):
            for zz,k in((5.7,S(t,v-.05,v+.35)),(-37.9,S(t,h-.05,h+.35))):
                if k>0:d.box(a,b,y+.55+(1-k)*6,y+EH-.55+(1-k)*6,zz,zz+.3,(226,84,60),4,1.)
    cam=cam3(t,(t8,(-13,5.4,27),(0,-.3,-4),46),(L,(-5,3.4,22),(0,-.2,-4),46),(h,(-10,6.5,27),(0,0,-4),46)) if t<h-.05 else cam3(t,(h-.05,(16,7.5,-60),(0,0,-34),46),(t9+.1,(9,6.4,-57),(0,0,-34),46))
    f=sea(t,cam,z1=6.,bulk=0,extra=ex,tugs=0);c=ctx(f)
    glow(c,'nur Luft!',215,W/2,262,t,L-.05,v-.1,WAT);glow(c,'vorne dicht',175,W/2,262,t,v,h-.05,RE);glow(c,'hinten dicht',175,W/2,262,t,h,t9,RE);return f,c
def Hq(t):                                               # tugs, then the trench
    if t<t10-.02:
        f=sea(t,cam3(t,(t9,(-17,11,44),(0,0,3),52),(t10+.1,(11,15,50),(0,0,4),52)),z1=mix(0,8,R(t,t9,t10)),speed=11);c=ctx(f);glow(c,'raus auf die Elbe',155,W/2,262,t,T('raus'),t10,WAT);return f,c
    g=T('ein tiefer');f=elbe(t,cam3(t,(t10,(-14,6,26),(0,-5,-22),52),(g,(-7,-1,24),(0,-11.5,-14),52),(t11+.1,(-9,2,28),(0,-10,-18),52)),None,trench=mix(.25,1.,S(t,t10,g+.3)),al=.30,surf=.45);c=ctx(f);glow(c,'tiefer Graben',175,W/2,262,t,g,t11,YL);return f,c
def Iq(t):                                               # one after the other
    e=T('einer nach');def_=[t11+.05,e-.1,e+.3,e+.7]
    def ex(d):
        for i in range(4):
            u=S(t,def_[i],def_[i]+(1.7 if i==0 else 1.1));y=mix(-EH*.62,EY,u)
            if t>def_[i]-.4 or i==0:
                elem(d,0,y,-.02-i*(EL_+.25)+(1-S(t,def_[i]-.4,def_[i]))*0,bulk=1 if u<.999 else 0,lights=1 if u>.99 else 0)
                if .02<u<.98:[d.tube((s_*5.5,y+EH,-6-i*44-q),(s_*5.5,1.,-6-i*44-q),.12,.12,(40,40,44),n=5) for s_ in(-1,1) for q in(0,30)]
    q=T('quer');f=elbe(t,cam3(t,(t11,(-20,9,30),(0,-6,-22),52),(e,(-15,8,31),(0,-8,-26),52),(q,(-10,10,36),(0,-9,-34),54),(t12+.1,(-8,3,31),(0,-11,-24),52)),ex,al=.28,surf=.36,cover=S(t,T('bis der'),t12)*.98,lights=tl(S(t,q,t12)));c=ctx(f)
    n=1+sum(t>a for a in(e+.1,e+.35,e+.6,e+.85,e+1.1,e+1.35,e+1.6));glow(c,'langsam runter',165,W/2,262,t,T('langsam'),e-.05,WAT);glow(c,f'Nr. {n}',230,W/2,262,t,e,T('quer')-.1,YL);glow(c,'fertig!',220,W/2,262,t,T('quer'),t12,GR);return f,c
def Jq(t):
    a=T('die ersten');f=elbe(t,cam3(t,(t12,(-7,-3,26),(0,-12,-12),52),(a,(-3,-10.8,19),(0,-13.2,-10),52),(t13+.1,(2.5,-11.2,14),(0,-13.4,-12),54)),lambda d:(laid(d,4),cars(d,max(0,t-a+.6),y=EY,z0=6,n=5,sp=17) if t>a-.2 else 0,ship(d,-20+(t-t12)*8,.8,-56,0,1.35)),cover=1.,lights=tl());c=ctx(f);year(c,'Januar 1975',400,t,t12+.1,a);glow(c,'freie Fahrt!',180,W/2,262,t,a+.1,t13,GR);return f,c
def Kq(t):
    n=T('nicht mehr');f=elbe(t,cam3(t,(t13,(3,-9,23),(0,-13.4,-8),52),(t14+.1,(-3,-7,28),(-.6,-13,-8),52)),lambda d:(laid(d,4),cars(d,t,y=EY,jam=1,n=30,q=.78)),cover=1.,lights=tl());c=ctx(f);glow(c,'Nur Stau!' if 0 else 'zu wenig Platz!',160,W/2,262,t,n-.15,t14,RE)
    for i,lx in enumerate((-4.4,0,4.4)):label(c,str(i+1),*G3.pt(lx,-9.6,.2)[:2],t,T('drei Röhren')+.12*i,t14,110,rot=0)
    return f,c
TX,TY=-16.5,-15.1
def Lq(t):                                               # Trude
    b=T('Bohrmaschine');m_=T('vierzehn');n=T('Trude');z=mix(-26,4.2,S(t,b-.3,m_+.2))
    def ex(d):
        laid(d,3);cars(d,t,y=EY,jam=1,n=16);d.tube((TX,TY,-60),(TX,TY,-.4),3.7,3.7,(120,104,84),4,1.,n=30,cap=0)
        tbm(d,TX,TY,z,t,3.6)
        if t>m_-.1:d.join(man3(t,0,0,col=(240,140,30)),TX+4.5,-19.3,5.2,ry=-math.pi/2,q=.9);d.box(TX+3.6,TX+6.6,-19.6,-19.3,4.2,6.2,(110,112,118),0)
    f=elbe(t,cam3(t,(t14,(-10,-6,25),(-8,-13.5,-4),52),(b,(-19,-9,24),(-13,-14.4,0),50),(m_,(-21,-13,24),(-16.4,-15.2,2),46),(t15+.1,(-18.5,-12.4,25),(-16,-14.8,2),47)),ex,cover=1.,holes=[((TX,TY,TX,TY),3.75,0)],lights=tl(.8));c=ctx(f)
    if t>m_-.1:dim(c,G3.pt(TX-4.4,TY-3.6,4.4)[:2],G3.pt(TX-4.4,TY+3.6,4.4)[:2],S(t,m_-.05,m_+.35),YL)
    glow(c,'Nr. 4: gebohrt!',165,W/2,262,t,b-.2,m_-.05,YL);glow(c,'14 m hoch',195,W/2,262,t,m_,T('Ihr Name')-.02,YL);glow(c,'„Trude“',235,W/2,262,t,n-.05,t15,RE);return f,c
def Mq(t):                                               # seven metres
    s_=T('sieben');v=T('darüber');top=TY+3.7
    def ex(d):
        laid(d,3);cars(d,t,y=EY,jam=1,n=16);d.tube((TX,TY,-120),(TX,TY,-.2),3.6,3.6,(214,212,206),4,1.,n=30,cap=0);d.box(TX-3.0,TX+3.0,TY-2.2,TY-2.1,-120,-.2,(70,72,78),3)
        for j in range(12):d.box(TX-.6,TX+.6,TY+3.1,TY+3.2,-2-j*8,-.6-j*8,(255,246,214),2,1.5)
        for i in range(9):zz=-((i*15+t*13)%120);d.join((truck3 if i%3==0 else car3)(CC[i%7]),TX+(-1.4 if i%2 else 1.4),TY-2.05,zz+1,ry=-math.pi/2,q=.80 if i%3 else .52)
        if t>v-1.2:ship(d,-62+(t-v+1.2)*17,.8,-30,0,1.35)
    f=elbe(t,cam3(t,(t15,(-20,-11,20),(-15.5,-13.5,0),48),(s_,(-19,-8.6,20.5),(-15.5,-11.6,0),48),(v,(-19,-3,30),(-13,-7.5,-6),52),(t16+.1,(-17,4,38),(-11,-5.5,-12),54)),ex,cover=1.,holes=[((TX,TY,TX,TY),3.75,0)],lights=tl(.8)+[((TX,TY+2,-4-9*j),(1.,.95,.8),10) for j in range(3)]);c=ctx(f)
    dim(c,G3.pt(TX,top,.2)[:2],G3.pt(TX,BY,.2)[:2],S(t,s_-.15,s_+.25),RE) if t>s_-.15 else 0;glow(c,'nur 7 Meter!',190,W/2,262,t,s_-.05,v-.05,RE);glow(c,'und dann die Elbe',150,W/2,262,t,v+.05,t16,WAT);return f,c
def Nq(t):                                               # you are in it
    d_=T('denk dran');k=T('der mal')
    if t<d_+.25:
        d=M3();elem(d,0,EY,4,L=170)
        for i in range(17):
            for lx in(-1.0,1.0):d.join((truck3 if (i+int(lx))%6==5 else car3)(CC[(i*2+(lx>0))%7]),lx,EY+.62,-3-i*6.4+.4*math.sin(t+i)+(3 if lx>0 else 0),ry=math.pi/2,q=.72 if (i+int(lx))%6!=5 else .45)
        cam=((.0+.25*math.sin(t*.7),EY+2.35,3.2-(t-t16)*.5),(0,EY+1.7,-20),60);f=G3.draw([],[d],cam[0],cam[1],fv=cam[2],srange=40,sat=(0,EY,-10),t=t,sunc=(.1,.1,.1),amb=(.36,.36,.34),bg=((30,30,34),(60,60,64)),fog=(70,170),lights=[((0,EY+3.4,1-9*j),(1.15,1.05,.85),13) for j in range(9)]);c=ctx(f);glow(c,'Stau im Elbtunnel?',150,W/2,430,t,T('nächste'),T('denk dran')+.2,YL);return f,c
    f=sea(t,cam3(t,(d_+.2,(-3,8,34),(0,0,0),50),(k,(-7,12,42),(0,0,1),50),(size.DUR,(-12,17,52),(0,0,0),50)),z1=mix(0,6,R(t,d_,size.DUR)),speed=9);c=ctx(f);glow(c,'Röhre 1 bis 3 schwamm!',180,W/2,262,t,T('geschwommen',1),99,WAT);return f,c
def cars_top(d,t):0
CUT=[t1,t2,t3,t4,t5,t6,t7,t8,T('hinten')-.05,t9,t10,t11,t12,t13,t14,t15,t16,T('denk dran')+.25];SCN=[A,Bq,Cq,Dq,D2,Eq,Fq,Gq,Gq,Gq,Hq,Hq,Iq,Jq,Kq,Lq,Mq,Nq,Nq]
BIG=['Kein Witz!','nicht gebohrt!','46.000 Tonnen','= 4 Eiffeltürme!','Sie schwimmen!','„Trude“','nur 7 Meter!','Röhre 1 bis 3 schwamm!','Hamburg'];WATER=[(0,t1),(T('Wasser')-.1,t8),(t9,t10),(t11,t12),(T('denk dran')+.2,70.)];SWELL=[(t1,T('Hamburg')+.2)];STOP_=T('vorne')-.5;DARK=[];HOT=[(t9,t12)];FX_=[['rumble',t4,2.2,.3],['rumble',t11,3.4,.2],['rumble',T('Bohrmaschine')-.4,3.2,.3]]
