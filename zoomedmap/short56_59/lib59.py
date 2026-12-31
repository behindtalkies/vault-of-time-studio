exec(open('/home/claude/lib57.py').read().split("FLD=M3()")[0])
PZ=-30.;pr_=lambda a:1+.12*math.sin(2*a+1)+.07*math.sin(3*a)+.03*math.sin(5*a+2)
pe=lambda a,k=1.,y=0.:(15*pr_(a)*k*math.cos(a),y,PZ+10.5*pr_(a)*k*math.sin(a))
CA=.80;CXp=pe(CA,.79,-2.1)                                         # where the car lies
WC=((236,222,196),(224,206,180),(240,232,216),(214,200,186));RC=((176,92,64),(150,84,62),(120,112,108),(190,120,80))
def ring(m,k0,k1,y0,y1,col,k=4,u=1.6,n=72):
    A_=np.linspace(0,2*math.pi,n+1)
    for a,b in zip(A_,A_[1:]):m.quad(pe(a,k0,y0),pe(b,k0,y0),pe(b,k1,y1),pe(a,k1,y1),col,k,u)
def pond(m,mud=0):
    G_=(120,168,84) if not mud else (182,150,108);ring(m,1.10,1.55,.0,.0,G_);ring(m,1.55,2.05,0,0,tuple(int(v*1.04) for v in G_));ring(m,2.05,2.32,.0,.0,(96,98,104) if not mud else (160,130,94),3);ring(m,2.32,12,0,0,G_,4,2.2);ring(m,.985,1.10,-.42,0,(188,170,120) if not mud else (170,140,100),4,1.)
    for k0,k1,y0,y1,c in((.86,.985,-2.0,-.42,(150,146,100)),(.55,.86,-3.0,-2.0,(96,118,92)),(.0004,.55,-3.6,-3.0,(58,88,86))):ring(m,k0,k1,y0,y1,c,4,1.)
def pwater(w,y=-.40):ring(w,.0004,1.0,y,y,(28,92,112),8,1.)
def house(m,x,z,ry,s=1.,i=0,h=1.):                                 # h = how far it has been built
    if h<=.02:return
    q=M3();a,b=3.8,3.1;H_=2.9*min(1,h*1.6);w=WC[i%4];r=RC[(i*3)%4]
    if h<.55:
        for px in np.linspace(-a,a,6):[q.box(px-.08,px+.08,0,H_,pz-.08,pz+.08,(206,164,104),0) for pz in(-b,b)]
        q.box(-a,a,0,.14,-b,b,(196,192,184),4);q.box(-a,a,H_-.12,H_,b-.08,b+.08,(206,164,104),0);q.box(-a,a,H_-.12,H_,-b-.08,-b+.08,(206,164,104),0)
    else:
        q.box(-a,a,0,2.9,-b,b,w,4,1.4);t=2.9+1.9*S(h,.55,.9);A,B=a+.55,b+.55;c1,c2=(-A*.42,t,0),(A*.42,t,0);P_=[(-A,2.85,-B),(A,2.85,-B),(A,2.85,B),(-A,2.85,B)];q.quad(P_[3],P_[2],c2,c1,r,4,.8);q.quad(P_[1],P_[0],c1,c2,r,4,.8);q.add([P_[0],P_[3],c1],np.cross(np.subtract(P_[3],P_[0]),np.subtract(c1,P_[0]))/20,tuple(int(v*.9) for v in r),4,.8);q.add([P_[2],P_[1],c2],np.cross(np.subtract(P_[1],P_[2]),np.subtract(c2,P_[2]))/20,tuple(int(v*.9) for v in r),4,.8)
        for px in(-2.4,0,2.4):q.box(px-.55,px+.55,.9,2.2,-b-.03,-b+.02,(110,150,180),0);q.box(px-.55,px+.55,.0 if px==0 else .9,2.2,b-.02,b+.03,(110,150,180) if px else (150,90,60),0)
    m.join(q,x,0,z,ry=ry,q=s)
HS=[(pe(a,1.62),-a+math.pi/2+math.pi,i) for i,a in enumerate(np.arange(14)*2*math.pi/14+.22)]+[(pe(a,2.85),-a+math.pi/2,i+20) for i,a in enumerate(np.arange(24)*2*math.pi/24+.1)]
def palm3(m,x,z,h=5.,seed=0):
    r=np.random.default_rng(seed);b=(x+.4*r.random(),h,z);m.tube((x,0,z),b,.17,.11,(150,122,92),n=7)
    for a in np.linspace(0,6.28,9)[:-1]+r.random():e=(b[0]+1.7*math.cos(a),h-.6,z+1.7*math.sin(a));p=(b[0]+.9*math.cos(a),h+.35,z+.9*math.sin(a));o=(-.28*math.sin(a),0,.28*math.cos(a));m.quad(b,np.add(p,o),e,np.subtract(p,o),(74,132,64),0)
def green(m,n=60,seed=2):
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.random()*6.28;k=(1.28 if i%3==0 else 2.45 if i%3==1 else 3.5+2.5*r.random())+.1*r.random();x,_,z=pe(a,k);palm3(m,x,z,3.6+2*r.random(),i) if i%2 else tr3(m,x,z,3.+1.6*r.random(),i)
WHT=(244,244,240)
def wcar(m,x,y,z,ry=0,rx=0,rz=0,col=WHT):m.join(car3(col),x,y,z,ry=ry,rx=rx,rz=rz,q=1.)
P0=M3();pond(P0,1);G3.keep('dirt',P0);P1=M3();pond(P1);green(P1);[house(P1,p[0],p[2],ry,1.,i) for p,ry,i in HS]
for i,a in enumerate(np.arange(10)*.628+.3):x,_,z=pe(a,2.19);P1.join(car3(((206,52,44),(50,110,200),(60,64,72),(240,190,60))[i%4]),x,.02,z,ry=-a+math.pi/2)
G3.keep('hood',P1);CR=M3();wcar(CR,CXp[0],CXp[1]-.25,CXp[2],ry=.55,rx=.06,rz=.05);G3.keep('car',CR)
SKY=dict(sun=(.45,.8,.4))
def aer(cam,car=1,hood='hood',d=None,t=0,**k):
    e,a,f=cam;w=M3();pwater(w);return G3.draw([hood]+(['car'] if car else []),[d] if d is not None else [],e,a,fv=f,water=w,srange=60,sat=(0,0,PZ),t=t,**{**SKY,**k})

bt=lambda x:-.35-3.4*max(0,1-abs(x/12.5)**3.2)                       # pond seen from the side
XS_=M3();_X=np.linspace(-12.6,12.6,60)
for a,b in zip(_X,_X[1:]):XS_.quad((a,-40,0),(b,-40,0),(b,bt(b),0),(a,bt(a),0),(156,122,80),1,1.4);XS_.quad((a,bt(a),0),(b,bt(b),0),(b,bt(b),-14),(a,bt(a),-14),(110,120,90),4,1.);XS_.quad((a,bt(a),-14),(b,bt(b),-14),(b,0,-14),(a,0,-14),(90,110,86),4,1.)
for a,b in((-60,-12.6),(12.6,60)):XS_.quad((a,-40,0),(b,-40,0),(b,-.1,0),(a,-.1,0),(156,122,80),1,1.4);XS_.box(a,b,-.1,0,-60,0,(120,168,84),4,1.6)
XS_.box(-60,60,-.1,0,-90,-14,(120,168,84),4,1.6)
for i in range(7):house(XS_,-27+i*9.,-26-3*(i%2),0,1.1,i)
for i in range(16):(palm3 if i%2 else tr3)(XS_,-34+i*4.6,-18-(i*5%4),4+(i%3),i)
G3.keep('side',XS_)
def sidew(w,t):
    for a,b in zip(_X,_X[1:]):
        if bt(a)<-.42 or bt(b)<-.42:w.quad((a,min(-.4,bt(a)),-.02),(b,min(-.4,bt(b)),-.02),(b,-.4,-.02),(a,-.4,-.02),(44,120,160),5,1.);w.quad((a,-.4,-.02),(b,-.4,-.02),(b,-.4,-14),(a,-.4,-14),(70,150,190),5,1.)
def drone(m,x,y,z,t,q=1.):
    d=M3();d.box(-.35,.35,-.09,.09,-.22,.22,(240,240,242),0);d.ball((.30,-.12,0),.09,(30,30,34),n=8)
    for a in(.785,2.356,3.927,5.498):X,Z=.62*math.cos(a),.62*math.sin(a);d.tube((0,0,0),(X,.03,Z),.035,.03,(220,220,224),n=6);d.tube((X,.03,Z),(X,.13,Z),.05,.05,(50,50,56),n=8);b=t*40+a;d.box(X-.34,X+.34,.14,.15,Z-.03,Z+.03,(70,70,76),0) if int(t*30)%2 else d.box(X-.03,X+.03,.14,.15,Z-.34,Z+.34,(70,70,76),0)
    d.ball((-.36,0,0),.04,(255,50,40),2,1.8,n=6);m.join(d,x,y,z,q=q,rz=-.08)
