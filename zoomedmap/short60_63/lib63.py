exec(open('/home/claude/lib57.py').read().split("FLD=M3()")[0])
def V3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]
P3=lambda x,y,z=0:G3.pt(x,y,z)[:2]
# Section through shore and lake (not to scale). Cut face z=0. Shore on the left, lake on the right, target tower at x=TX.
TX=20.;TY=-31.;SX=-19.;PIT=(TX-2.6,TX+2.6);BOT=-33.4
PR=[(-80,1.),(-30,1.2),(-14,.8),(-11,-.6),(-8,-4.2),(-5,-9),(0,-13.6),(8,-16.6),(16,-17.6),(17.4,-17.8),(22.6,-17.9),(34,-18.2),(90,-17)]
bedy=lambda x:float(np.interp(x,[p[0] for p in PR],[p[1] for p in PR]))
RC=(172,122,90);SAND=(206,170,122);HOY=[(SX,2.,SX,TY),(SX,TY,PIT[0]+.3,TY)]
def ground(m,pit=0.):
    X=sorted(set([p[0] for p in PR]+list(np.arange(-28,40,2.))+[PIT[0],PIT[1]]))
    for a,b in zip(X,X[1:]):
        inp=a>=PIT[0]-1e-6 and b<=PIT[1]+1e-6;ya,yb=bedy(a),bedy(b);y=mix(min(ya,yb),BOT,pit) if inp else None
        m.quad((a,-90,0),(b,-90,0),(b,y if inp else yb,0),(a,y if inp else ya,0),RC,1,2.6)
        z0=-5.2 if inp and pit>.01 else 0;f=lambda x,z:bedy(x)+(0 if z>-20 else (-z-20)*(.30 if x<-6 else .02));Z=[z0,-20,-60]
        for p,q in zip(Z,Z[1:]):m.quad((a,f(a,p),p),(b,f(b,p),p),(b,f(b,q),q),(a,f(a,q),q),SAND if bedy(a)>-4 else (164,146,112),4,2.2)
        if inp and pit>.01:m.quad((a,y,0),(b,y,0),(b,y,z0),(a,y,z0),(120,96,76),4,1.5);m.quad((a,y,z0),(b,y,z0),(b,yb,z0),(a,ya,z0),(132,100,78),4,1.5)
    if pit>.01:
        for s_,x in((1,PIT[0]),(-1,PIT[1])):y=mix(bedy(x),BOT,pit);m.quad((x,y,0),(x,y,-5.2),(x,bedy(x),-5.2),(x,bedy(x),0),(146,108,84),4,1.5)
G0=M3();ground(G0);G1=M3();ground(G1,1.);_r=np.random.default_rng(4)
for q in(G0,G1):
    for i in range(26):x,z=-60+48*_r.random(),-22-36*_r.random();q.ball((x,1+(-z-20)*.3-.4,z),1.5+3.4*_r.random(),(186,138,102),4,n=8,sy=.6)
    for i in range(18):x,z=-34+20*_r.random(),-3-14*_r.random();q.ball((x,1.1,z),.2+.25*_r.random(),(112,122,72),4,n=6,sy=.7)
G3.keep('g0',G0);G3.keep('g1',G1)
def lake(w,L,pit=0.,al=.42):
    X=[x for x in np.arange(-14,41,1.)]+[60,90];X=sorted(X+[PIT[0],PIT[1]])
    for a,b in zip(X,X[1:]):
        inp=pit>.01 and a>=PIT[0]-1e-6 and b<=PIT[1]+1e-6;ya,yb=(mix(-17.8,BOT,pit),)*2 if inp else (bedy(a),bedy(b))
        if min(ya,yb)<L:w.quad((a,min(L,ya),.02),(b,min(L,yb),.02),(b,L,.02),(a,L,.02),(34,110,178),10,al)
    w.L=L
def shaft(m,u=1.,x=SX,y0=1.,y1=TY,r=1.15):
    y=mix(y0,y1-r,u);m.tube((x,y0,0),(x,y,0),r,r,(150,140,128),4,1.6,n=24,cap=0,inside=1,a0=math.pi/2,a1=1.5*math.pi);m.quad((x-r,y,0),(x+r,y,0),(x+r,y,-r),(x-r,y,-r),(90,76,66),4)
    return ((x,y0+3,x,y+r*.9),r*.98,0)
def tun(m,x0,x1,y0=TY,y1=None,r=1.0,dark=1):                          # tunnel seen in the cut: returns its hole
    y1=y0 if y1 is None else y1;n=max(1,int(abs(x1-x0)/1.6))
    for i in range(n):
        a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;ya,yb=y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n;g=.86+.14*(i%2);m.tube((a,ya,0),(b,yb,0),r,r,tuple(int(v*g) for v in(190,186,178)),4,1.6,n=22,cap=0,inside=1,a0=math.pi/2,a1=1.5*math.pi)
    e=1 if x1>x0 else -1;m.tube((x1,y1,-.02),(x1+.04*e,y1,-.02),r,r,(92,72,60),4,1.,n=22);k_=max(0,1-r/max(.01,math.hypot(x1-x0,y1-y0)));return ((x0,y0,x0+(x1-x0)*k_,y0+(y1-y0)*k_),r*.98,0)
def watin(m,a,b,r=.8,col=(44,140,214)):m.tube((*a,-.2),(*b,-.2),r,r,col,4,1.2,n=14)
def tbmS(m,x,y,t=0,ry=0.,L=6.5):                                     # machine in the section view, cutting head at x
    q=M3();a=t*3;q.tube((-.32,0,0),(0,0,0),1.,1.,(196,200,208),0,n=22);[q.tube((.0,0,0),(.02,.92*math.cos(a+k*1.047),.92*math.sin(a+k*1.047)),.10,.10,(240,150,40),0,n=6) for k in range(6)];q.tube((-2.4,0,0),(-.32,0,0),.92,.92,(238,238,234),0,n=22);q.tube((-1.5,0,0),(-1.2,0,0),.94,.94,(230,120,40),0,n=22)
    for k in range(int((L-2.4)/1.0)):x0=-3.3-k*1.0;q.box(x0,x0+.86,-.62,.45,-.5,.5,((60,110,170),(210,150,50),(90,100,112))[k%3],0)
    m.join(q,x,y,0,rz=ry)
def intake(m,k,y,L):                                                 # the two old pipes, k=0 or 1
    x=[-3.4,-1.2][k];on=L>y+.75;c_=(60,150,220) if on else (120,112,104)
    m.tube((-13.6-k*1.6,y,.0),(x,y,.0),.55,.55,c_,0 if on else 4,1.,n=16);m.tube((-13.6-k*1.6,y,0),(-13.6-k*1.6,1.6,0),.55,.55,c_,0 if on else 4,1.,n=16);m.tube((x-.1,y,0),(x+.5,y,0),.85,.85,(214,206,190),4,n=16)
    for q in(-.4,0,.4):m.box(x+.5,x+.56,y-.7,y+.7,q-.05,q+.05,(70,74,80),0)
    m.box(-15-k*1.8,-12.8-k*1.8,1.,3.,-1.2,1.2,(226,218,202),0);m.box(-15.1-k*1.8,-12.7-k*1.8,3.,3.25,-1.3,1.3,(180,92,70),0);return on
def suck(w,x,y,t,n=12):
    for i in range(n):k=(t*.9+i/n)%1;a=i*2.4;d=3.4*(1-k);w.ball((x+.6+d*abs(math.cos(a)),y+d*math.sin(a)*.8,.4),.10,(220,244,255),10,.85*k,n=5)
def tower(m,x,y,z=-2.5,cap=1,hit=0,q=1.):                             # the target: concrete tower, y = foot
    b=M3();b.box(-1.35,1.35,0,3.6,-1.35,1.35,(214,208,196),4,1.4);b.tube((0,3.6,0),(0,14.6,0),1.15,1.15,(222,216,204),4,1.6,n=24);[b.tube((0,h_,0),(0,h_+.25,0),1.2,1.2,(196,188,174),0,n=24) for h_ in(5.4,8.2,11.)];b.tube((0,14.6,0),(0,15.4,0),1.15,1.9,(214,208,196),4,1.4,n=24)
    b.tube((-1.42,2.3,0),(-1.36,2.3,0),1.02,1.02,(236,150,50),0,n=24)
    if cap:b.ball((0,15.4,0),1.75,(206,70,52),0,n=16,sy=.62)
    m.join(b,x,y,z,q=q)
def cap_(m,x,y,z=-2.5):m.ball((x,y,z),1.75,(206,70,52),0,n=16,sy=.62)
def fillc(m,u,z=-2.5):                                              # concrete round the tower
    if u>.01:y=mix(BOT,-17.9,u);m.box(PIT[0],PIT[1],BOT,y,-5.2,z,(196,192,184),4,2.2)
def barge(m,x,y,t=0,boom=1):
    y+=.08*math.sin(t*2);m.box(x-7,x+4.5,y-.7,y+.5,-6,-.4,(70,84,104),0);m.box(x-7.1,x+4.6,y+.3,y+.5,-6.1,-.3,(224,170,60),0);m.box(x-6.4,x-3.4,y+.5,y+3.,-4.6,-2,(238,236,230),0);m.box(x-6.3,x-3.35,y+1.6,y+2.4,-4.65,-1.95,(70,100,126),0)
    if boom:m.box(x-2.6,x-.4,y+.5,y+2.2,-4,-1.4,(230,120,40),0);[m.tube((x-1.6,y+2,-2.6+s_*.5),(x+.6,y+9.6,-2.5+s_*.12),.14,.09,(230,120,40),0,n=6) for s_ in(1,-1)];return (x+.6,y+9.6)
DAYS=dict(sun=(.35,.85,.6),sunc=(1.5,1.36,1.14),amb=(.46,.50,.56),ambg=(.24,.20,.17))
def sec(cam,t,d,w=None,g='g0',holes=(),mood={},lights=(),**k):
    e,a,f=cam;L=getattr(w,'L',None)
    if L is not None and e[1]>L+.4:w.quad((-14,L,.02),(95,L,.02),(95,L,-60),(-14,L,-60),(70,140,176),5,2.4)
    return G3.draw([g],[d],e,a,fv=f,water=w,t=t,srange=48,holes=holes,lights=lights,**{**DAYS,**mood,**k})
# close view, 1 unit = 1 m: the machine in its tunnel
def tbm(t=0,L=188):
    m=M3();a=t*1.6;R=3.55;m.tube((-.9,0,0),(0,0,0),R,R,(150,156,166),0,n=40)
    for k in range(8):
        q=a+k*math.pi/4;c_,s_=math.cos(q),math.sin(q);m.tube((.12,.2*c_,.2*s_),(.12,3.4*c_,3.4*s_),.30,.30,(236,140,36),0,n=8)
        for r_ in(1.1,1.9,2.7,3.25):m.tube((.05,r_*math.cos(q+.2),r_*math.sin(q+.2)),(.5,r_*math.cos(q+.2),r_*math.sin(q+.2)),.24,.24,(70,74,84),0,n=10)
    m.ball((.2,0,0),.8,(236,140,36),0,n=12,sy=1);m.tube((-12.5,0,0),(-.9,0,0),3.45,3.45,(240,240,236),0,n=40);[m.tube((x,0,0),(x+.5,0,0),3.5,3.5,(224,110,40),0,n=40) for x in(-12.6,-7,-2)]
    for k in range(int((L-14)/8)):
        x=-21-k*8.;c_=((60,110,170),(214,156,56),(96,106,118),(180,72,56))[k%4];m.box(x,x+7,-2.4,-1.9,-2,2,(70,74,82),0);m.box(x+.5,x+6.5,-1.9,-.2,-1.7,1.7,c_,0);m.box(x,x+7,.9,1.1,-1.9,1.9,(70,74,82),0);[m.box(x+q-.1,x+q+.1,-1.9,1,s_*1.85-.1,s_*1.85+.1,(214,160,60),0) for q in(.2,6.8) for s_ in(1,-1)];m.tube((x,1.9,0),(x+8,1.9,0),.45,.45,(200,204,210),0,n=10)
    return m
TBS=[tbm(k*.4909/6/1.6*0+k*(math.pi/4)/6/1.6) for k in range(6)]
RB=M3();RB.quad((-260,-80,0),(80,-80,0),(80,80,0),(-260,80,0),(150,108,84),1,7.);G3.keep('rb',RB)
RL=M3()
for i,x in enumerate(np.arange(-250,-12,3.)):RL.tube((x,0,0),(x+3,0,0),3.75,3.75,(196,192,184) if i%2 else (180,176,168),4,2.,n=30,cap=0,inside=1,a0=math.pi/2,a1=1.5*math.pi)
G3.keep('rl',RL)
def tcl(cam,t,d,w=None,x=0.,run=1,names=('rb','rl'),holes=None,mood={},lights=(),**k):
    e,a,f=cam;d.join(TBS[int(t*14)%6 if run else 0],x,0,0);return G3.draw(list(names),[d],e,a,fv=f,water=w,t=t,srange=40,holes=holes or [((-260,0,x-.2,0),3.8,0)],lights=lights,**{**dict(sun=(.3,.7,.8),sunc=(1.2,1.1,.96),amb=(.42,.41,.42),ambg=(.26,.23,.2),bg=((24,20,18),(40,32,28))),**mood,**k})
