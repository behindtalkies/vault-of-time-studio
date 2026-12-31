exec(open('/home/claude/lib63.py').read())
N0=addm('nv10',160,None,None,.95,110,None,1.,1.05);NV=addm('nv12',160,None,None,.95,700,N0,1.,1.05);LM=addm('lm14',110,None,None,.95,900,NV,1.,1.05)
LV=(-115.14,36.17);SI=(-114.795,36.062)
def full_(d,w,L,t=0,pit=1,cap=1,u=1.,water=0):                       # finished works
    H_=[shaft(d),tun(d,SX,PIT[0])];lake(w,L,0);fillc(d,1);d.box(PIT[0],PIT[1],-17.95,-17.75,-5.2,.02,(196,192,184),4,2.);tower(d,TX,BOT+.1,cap=cap)
    return H_
def dr(c,a,b,t,t0,col=YL):dim(c,a,b,S(t,t0,t0+.5),col)
def A(t):
    d=M3();w=M3();L=-1.5;x=mix(3.5,16,clip(t/5.63,0,1)**1.1);H_=[shaft(d),tun(d,SX,x)];tbmS(d,x+.6,TY+0,t);lake(w,L)
    for i in range(16):k=(t*1.6+i*.137)%1;d.ball((x+1.1+.9*k,TY+1.0*math.sin(i*2.1)*(1-.3*k)-.6*k*k,.5+.5*math.cos(i)),.07+.10*((i*.37)%1),(196,146,112),4,n=5)
    cam=V3(t,(0,(5.5,-21,27),(5.5,-22.6,0),50),(1.7,(6,-19,30),(6,-21.4,0),50),(3.0,(4,-10,62),(3,-12.4,0),50),(4.2,(4,-11,62),(3.5,-13,0),50),(5.63,(5,-14,58),(5,-17,0),50));f=sec(cam,t,d,w,holes=H_);f=shk_(f,t,0,3.,5) if t<3 else f;c=ctx(f)
    glow(c,'Under a lake?',175,W/2,330,t,-.3,2.0,YL);glow(c,'Lake still full',160,W/2,330,t,2.2,3.5,BL);glow(c,'From underneath',150,W/2,330,t,4.4,99,YL)
    if t>2.3:p,q=P3(-10,L),P3(24,L);dash(c,[p,q],12,S(t,2.3,2.6)*(1-S(t,3.5,3.8)),WH) if t<3.8 else 0
    return f,c
def pipesc(t,L,d,w):
    lake(w,L);a=intake(d,0,-6.,L);b=intake(d,1,-8.8,L);a and suck(w,-3.4,-6.,t);b and suck(w,-1.2,-8.8,t+.3);return a,b
def B(t):
    if t<9.2:
        cam=zc(t,(5.63,-114.74,36.10,1700,0,0),(7.0,-114.80,36.12,1500,3,0),(9.2,-114.95,36.12,1450,6,0));f=pm(cam,.1);c=ctx(f);a=cam(*LV)[:2];b=cam(*SI)[:2];glow(c,'Lake Mead',200,W/2,330,t,5.8,6.75,BL);glow(c,'90% of the water',150,W/2,330,t,6.95,9.2,YL)
        P=[(mix(b[0],a[0],k),mix(b[1],a[1],k)-120*math.sin(3.14*k)) for k in np.linspace(0,1,40)]
        if t>7.3:gline(c,part(P,S(t,7.3,8.2)),BL,16)
        if t>8.0:flow(c,P,t,14,1.,300)
        if t>7.7:pin(c,a[0],a[1],1.*pop(t,7.8,.3));lay(c,'Las Vegas',96,max(300,a[0]),a[1]+80,t,7.85,99,0)
        lay(c,'Lake Mead',84,min(830,b[0]+60),b[1]+100,t,6.7,99,0);return f,c
    d=M3();w=M3();L=float(np.ravel(K(t,(9.2,-1.5),(11.2,-1.5),(12.9,-4.6),(13.8,-4.6),(15.0,-6.7),(16.0,-6.7),(16.6,-9.3)))[0]);a,b=pipesc(t,L,d,w)
    cam=V3(t,(9.2,(1,3,40),(-2,-3.6,0),50),(10.6,(-1,1,30),(-3,-4,0),50),(12.5,(-1,1,30),(-3,-4,0),50),(16.82,(0,-1,27),(-3,-4.6,0),50));f=sec(cam,t,d,w);c=ctx(f);glow(c,'2 big pipes',210,W/2,330,t,9.75,10.8,WH);year(c,'2000',420,t,10.95,11.95);glow(c,'Down 100+ feet',155,W/2,330,t,12.2,13.4,RE)
    if t>11.6:
        p,q=P3(3,-1.5),P3(3,L);dash(c,[P3(-9,-1.5),P3(16,-1.5)],9,.8,WH)
        if q[1]-p[1]>60:arrow(c,p,q,RE,34,1)
    if t>14.95:x,y=P3(-3.2,-6.);cross(c,x,y,74,pop(t,15.0,.25))
    if t>16.2:x,y=P3(-1.0,-8.8);cross(c,x,y,74,pop(t,16.3,.25))
    glow(c,'Pipe 1: dry',185,W/2,330,t,14.75,15.95,RE);glow(c,'Pipe 2: next',175,W/2,330,t,16.05,16.82,RE);return f,c
def Cc(t):
    d=M3();w=M3();L=-4.6
    if t<25.45:
        H_=[]
        if t>20.9:H_.append(shaft(d,S(t,21.0,22.4)))
        pipesc(t,L,d,w)
        if t>19.8:
            u=S(t,19.8,20.4);x=SX;[d.tube((x+s_*2.2,1,z),(x+s_*.5,1+9*u,z*.3),.16,.12,(230,120,40),0,n=6) for s_ in(1,-1) for z in(1.6,-1.6)];d.box(x-.8,x+.8,1+9*u,1+9.6*u+.02,-.7,.7,(230,120,40),0)
            if 21<t<22.5:y=mix(0,TY,S(t,21.0,22.4));d.tube((x,1+9*u,0),(x,y+1,0),.05,.05,(40,40,44),0,n=5);d.tube((x,y,0),(x,y+1.2,0),.5,.7,(210,150,50),0,n=10)
            for i in range(3):d.join(man3(t,i,0,col=((240,130,40),(60,120,200),(250,200,60))[i]),x-6.5+1.6*i,1.1,1.-i*.7,q=1.)
        if 17.2<t<19:u=S(t,17.3,17.9);d.tube((-8,-15.4,.4),(mix(-7.9,12,u),-15.4,.4),.7,.7,(70,220,140),2,.9,n=16)
        cam=V3(t,(16.82,(0,-2,30),(0,-7,0),50),(18.6,(2,-5,36),(2,-10,0),50),(20.0,(-12,3,40),(-14,-2,0),50),(20.8,(-14,3,36),(-15,-3,0),50),(22.4,(-10,-12,56),(-11,-14,0),50),(23.6,(1,-13,82),(1,-15.5,0),50),(25.45,(2,-14,80),(1.6,-16,0),50));f=sec(cam,t,d,w,holes=H_);c=ctx(f)
        glow(c,'A third pipe',185,W/2,330,t,17.1,18.0,GR);glow(c,'Much deeper',185,W/2,330,t,18.05,18.95,GR);year(c,'2008',420,t,19.1,20.5);glow(c,'600 feet down',165,W/2,330,t,21.8,23.3,YL)
        if t>21.8:dr(c,P3(SX-2.2,1),P3(SX-2.2,TY),t,21.8)
        if t>23.7:P=part([P3(SX,TY),P3(TX,TY)],S(t,23.8,24.6));dash(c,P,14,1,YL);t>24.5 and cross(c,*P3(TX,TY),50,pop(t,24.6,.25))
        glow(c,'3 miles',240,W/2,330,t,24.2,25.45,YL);return f,c
    x=mix(0,3,(t-25.45)/2);d=M3();cam=V3(t,(25.45,(x+9,2.6,13),(x-2,0,0),56),(26.1,(x+6,3,17),(x-6,0,0),56),(27.42,(-86,12,150),(-86,0,0),56));f=tcl(cam,t,d,None,x);c=ctx(f);glow(c,'620 feet long',165,W/2,330,t,26.0,27.42,YL)
    if t>26.7:dim(c,P3(x-186,7),P3(x,7),S(t,26.7,27.1),YL)
    return f,c
def D_(t):
    d=M3();w=M3();L=-4.6
    if t<32.1:
        H_=[shaft(d)];x1,y1=-10.4,-28.6;H_.append(tun(d,SX,x1,TY+.3,y1));lake(w,L);intake(d,0,-6.,L);intake(d,1,-8.8,L)
        q=t-28.5;n=0
        if q>0:
            ph=min(2,int((t-28.5)/.45)) if t<29.85 else 2;v=((t-28.5)%.45)/.45 if t<29.85 else 1;u=max(.15,S(v,0,.6))
            watin(d,(x1,y1),(mix(x1,SX,u),mix(y1,TY+.3,u)),.9);u>.9 and d.tube((SX,TY-1,-.2),(SX,mix(TY-1,TY+3.4,(ph+1)/3),-.2),1.0,1.0,(44,140,214),4,1.2,n=16)
        if t>30.2:d.tube((SX+1.6,TY+.75,-.1),(SX+2.3,TY+1.0,-.1),1.05*pop(t,30.2,.2)+.01,1.05*pop(t,30.2,.2)+.01,(214,208,196),4,1.,n=20)
        if t>31.1:x=mix(SX+1,-6,S(t,31.2,32.1));H_.append(tun(d,SX,x,TY-1.7));tbmS(d,x,TY-1.7,t,L=min(6.5,x-SX+1))
        else:
            if q<0:tbmS(d,x1+.2,y1,t,ry=.27,L=2.4)
        cam=V3(t,(27.42,(-12,-25,24),(-13,-27,0),50),(28.6,(-13,-26,20),(-14,-28,0),50),(30.2,(-13,-26,20),(-14,-28,0),50),(32.1,(-10,-25,27),(-11.5,-28,0),50));f=sec(cam,t,d,w,holes=H_);f=shk_(f,t,28.5,.5,18) if t>28.5 else f;c=ctx(f)
        if t<29.85 and t>28.5:glow(c,'Flooded x%d'%(min(2,int((t-28.5)/.45))+1),205,W/2,330,t,28.5,29.85,RE)
        glow(c,'Give it up',210,W/2,330,t,30.1,31.0,WH);glow(c,'New direction',170,W/2,330,t,31.3,32.1,GR);return f,c
    if t<35.4:
        x=mix(-2,2,(t-32.1)/3.3);r=np.random.default_rng(5)
        for i in range(70):k=(t*2.2+r.random())%1;a=r.random()*6.28;rr=3.4*r.random();w.ball((x+.6+(6)*(1-k),rr*math.cos(a)*(1+.6*(1-k)),1.+rr*math.sin(a)*.5),.10+.22*r.random(),(150,210,240),10,.8*k,n=5)
        cam=V3(t,(32.1,(9,2.4,14),(1.5,0,0),56),(33.6,(8,1.6,17),(2,0,0),56),(35.4,(7,2,16),(1.5,0,0),56));f=tcl(cam,t,d,w,x);f=shk_(f,t,32.4,3.,5);c=ctx(f)
        for i,(y,z) in enumerate(((3.,0),(0,0),(-3.,0))):
            k=(t*1.6+i*.3)%1;p,q=P3(x+13-3*k,y),P3(x+4.6-2*k,y*.7);arrow(c,p,q,BL,40,1)
        glow(c,'So much water',160,W/2,330,t,32.45,34.0,BL);glow(c,'World record',185,W/2,330,t,34.3,35.4,YL);return f,c
    for i in range(8):d.box(-40+i*8,-39.5+i*8,-3.4,3.4,-3.6,-3.3,(120,116,110),0)
    d.box(-60,60,-3.2,-3.,-3,2.6,(92,84,76),4,1.4);hm=M3();hm.ball((0,0,0),.42,(248,214,70),0,n=18,sy=.78);hm.tube((0,-.04,0),(0,0,0),.56,.56,(248,214,70),0,n=24);hm.ball((.40,.14,0),.10,(255,250,220),2,1.6,n=8);d.join(hm,0,-2.94,.6,q=1.3);u=S(t,35.4,37)
    cam=V3(t,(35.4,(2.,-1.6,6.4),(0,-2.5,0),44),(38.18,(1.2,-1.8,5.),(0,-2.5,0),44));f=G3.draw(['rl'],[d],cam[0],cam[1],fv=cam[2],t=t,srange=16,sun=(.2,.8,.7),sunc=(.16,.15,.15),amb=(.15,.16,.19),ambg=(.08,.08,.09),bg=((10,10,14),(16,16,20)),lights=[((0,-.4,1.8),(1.7,1.45,1.1),4.6)]);c=ctx(f);year(c,'2012',420,t,35.7,38.18);lay(c,'One worker lost his life',74,W/2,620,t,36.6,38.18,0);return f,c
def E_(t):
    d=M3();w=M3();L=-4.6;u=S(t,40.7,43.6);cu=S(t,44.4,46.9)
    lake(w,L,1);fillc(d,cu);y=mix(-1.6 if 0 else -3.2,BOT+.1,u)
    if t<44.3:hook=barge(d,TX-.6,L,t);tower(d,TX,y,cap=1);d.tube((TX,hook[1],-2.5),(TX,y+16.3,-2.5),.06,.06,(30,30,34),0,n=5) if y+16.3<hook[1] else 0
    else:
        barge(d,TX-3.2,L,t,0);tower(d,TX,BOT+.1);d.tube((TX-1.9,L+.8,-2.),(TX-1.9,mix(BOT,-17.9,cu)+.6,-2.),.18,.18,(200,204,210),0,n=8)
        for i in range(10):k=(t*2+i/10)%1;d.ball((TX-1.9+.2*math.sin(i),mix(BOT,-17.9,cu)+.6-.5*k,-1.9),.2,(176,172,164),4,n=6)
    if t<40.7:
        for i in range(4):d.join(man3(t,i,0,col=((240,130,40),(250,200,60),(60,120,200))[i%3]),TX-5.5+1.5*i,L+.5,-.9,q=1.)
    cam=V3(t,(38.18,(14,7,46),(17,4,-2),50),(40.4,(16,5,46),(18,1,-2),50),(42.4,(18,-8,46),(19,-14,-2),50),(44.2,(20,-20,34),(20,-24,-2),50),(47.4,(20,-20,38),(20,-23,-2),50));f=sec(cam,t,d,w,g='g1');c=ctx(f)
    glow(c,'Up on the lake',160,W/2,330,t,38.3,39.7,WH);lay(c,'earlier in 2012',80,W/2,450,t,38.35,39.7,-3);glow(c,'The target',215,W/2,330,t,39.85,40.75,YL);glow(c,'100 feet tall',180,W/2,330,t,42.1,43.6,YL)
    if 42.1<t<43.7:dr(c,P3(TX+3.1,y,-1),P3(TX+3.1,y+15.4,-1),t,42.1)
    glow(c,'Locked in',210,W/2,330,t,44.25,45.2,GR)
    if t>45.25:k=int(mix(100,1000,S(t,45.25,46.0))/10)*10;glow(c,('%d'%k if k<1000 else '1,000+')+' truckloads',128,W/2,330,t,45.25,47.4,OG)
    return f,c
def F(t):
    d=M3();w=M3();L=-4.6
    if t<52.0:
        x=mix(-12,PIT[0]-2.0,clip((t-47.4)/4.6,0,1));H_=[shaft(d),tun(d,SX,x)];tbmS(d,x,TY,t);lake(w,L);fillc(d,1);d.box(PIT[0],PIT[1],-17.95,-17.75,-5.2,.02,(196,192,184),4,2.);tower(d,TX,BOT+.1)
        cam=V3(t,(47.4,(6,-15,74),(6,-17,0),50),(49.4,(8,-18,60),(8,-21,0),50),(52.0,(16,-25,26),(16,-27.5,0),50));f=sec(cam,t,d,w,g='g1',holes=H_);c=ctx(f);glow(c,'Now hit it',210,W/2,330,t,47.7,48.9,YL);glow(c,'3 miles of rock',160,W/2,330,t,49.6,50.85,OG);year(c,'2014',420,t,50.95,52.0)
        if t<51.2:x_,y_=P3(TX,TY,-1);q=pop(t,48.3,.25);[(c.new_path(),c.arc(x_,y_,r_*q+.01,0,7),c.set_line_width(12),rgb(c,RE,1),c.stroke()) for r_ in(40,84)]
        return f,c
    q=t-52.8;x=mix(-5.2,.75,S(t,51.7,52.82)) if t<52.82 else mix(.75,2.1,S(t,52.82,54.0));m=M3();r=np.random.default_rng(2);XW=1.2                                  # tower wall, seen close
    d.box(XW,XW+1.6,4.2,16,-6,1.4,(222,216,204),4,2.);d.box(XW,XW+1.6,-16,-4.2,-6,1.4,(222,216,204),4,2.);d.box(XW,XW+1.6,-4.3,4.3,-6,-4.0,(222,216,204),4,2.);d.box(XW+14,XW+15.6,-16,16,-6,1.4,(222,216,204),4,2.);d.box(XW+1.6,XW+14,-16,16,-6.6,-6,(188,182,170),4,2.);d.box(XW+1.6,XW+14,-6.4,-5.4,-6,1.4,(150,144,134),4,2.)
    if q<0:d.tube((XW,0,0),(XW+1.5,0,0),4.2,4.2,(206,198,184),4,2.,n=36)
    else:
        for i in range(60):a=r.random()*6.28;v=2+9*r.random();u_=(math.cos(a)*v*q*.7,math.sin(a)*v*q*.5+1.2*q-6*q*q);d.ball((XW+2+7*q*r.random()+4*q,max(-5.2,u_[1]+2*math.sin(a)),2*math.cos(a)-.6),.18+.5*r.random(),(206,198,184),4,n=6,sy=.8)
        for i in range(14):k=min(1,q/.9);w.ball((XW+2.5+5*k*r.random(),-3+6*r.random(),1),.8+2*k,(214,206,194),10,.5*max(0,1-q/1.2),n=8)
    cam=V3(t,(52.0,(6,2,24),(3,0,0),50),(53.4,(9,2,25),(4,0,0),50),(56.19,(8,1.4,21),(4,0,0),50));f=tcl(cam,t,d,w,x,run=t<54.2,holes=[((-260,0,x-.2,0),3.8,0),((XW+7.8,0,7.9,60),.1,1)]);f=shk_(f,t,52.8,.9,34) if q>0 else f;c=ctx(f)
    glow(c,'BREAKTHROUGH',150,W/2,330,t,52.88,54.5,YL);glow(c,'Off by < 1 inch',160,W/2,330,t,54.8,56.19,GR);return f,c
def G(t):
    d=M3();w=M3();L=float(np.ravel(K(t,(56.19,-4.6),(58.9,-4.6),(60.6,-10.6)))[0]);u=S(t,56.4,57.6);v=S(t,57.75,59.2);H_=[shaft(d),tun(d,SX,PIT[0])];lake(w,L);fillc(d,1);d.box(PIT[0],PIT[1],-17.95,-17.75,-5.2,.02,(196,192,184),4,2.);tower(d,TX,BOT+.1,cap=0)
    if v<.98:cap_(d,TX+3*v,BOT+15.5+12*v)
    if u>.02:watin(d,(TX-1,TY),(mix(TX-1,SX,u),TY),.86)
    if t>57.5:h_=mix(TY-1,L,S(t,57.5,58.8)) if t<59 else L;d.tube((SX,TY-1.1,-.2),(SX,h_,-.2),1.0,1.0,(44,140,214),4,1.2,n=16)
    if v>.25:
        yy=mix(-17.,TY-1,S(t,58.1,58.7));w.tube((TX,-17.4,-2.5),(TX,yy,-2.5),1.45,1.45,(40,140,214),10,.62,n=24)
        for i in range(6):k=(t*.6+i/6)%1;y=mix(-18,TY,k);y>yy and d.tube((TX+.7*math.sin(i*2.),y,-.9),(TX+.7*math.sin(i*2.),y+1.,-.9),.02,.12,(236,248,255),2,1.,n=6)
    if v>.4:
        for i in range(26):
            k=(t*.55+i/26)%1
            if k<.3:q=k/.3;a=i*2.4;w.ball((TX+5*(1-q)*math.cos(a),-17+4*(1-q),-1),.16,(224,246,255),2,1.,n=6)
        for i in range(14):k=(t*.35+i/14)%1;d.tube((mix(PIT[0]-1,SX+1,k),TY+.25*math.sin(i*2),.72),(mix(PIT[0]-1,SX+1,k)-1.1,TY+.25*math.sin(i*2),.72),.12,.02,(236,248,255),2,1.,n=6)
        for i in range(7):k=(t*.45+i/7)%1;y=mix(TY,min(L,0),k);d.tube((SX+.2*math.sin(i),y,.86),(SX+.2*math.sin(i),y+1.1,.86),.12,.02,(236,248,255),2,1.,n=6)
    intake(d,0,-6.,L);intake(d,1,-8.8,L);d.box(SX-2.6,SX+2.6,1.,4.4,-2.6,-.9,(226,218,202),0);d.box(SX-2.8,SX+2.8,4.4,4.8,-2.8,-.7,(70,140,190),0)
    if t>61.9:                                                     # little skyline of the city
        r=np.random.default_rng(7);q=S(t,61.9,62.7);[d.box(-37+1.7*i,-35.6+1.7*i,1.,1.+q*(4+10*r.random()),-9-3*(i%2),-7-3*(i%2),((226,196,150),(150,170,196),(214,150,120))[i%3],7,1.) for i in range(9)];d.tube((SX-2.6,2.2,-1.6),(-30,2.2,-6),.5,.5,(60,150,220),0,n=12)
    cam=V3(t,(56.19,(6,-15,56),(6,-17,0),50),(57.6,(14,-14,44),(14,-17,0),50),(59.0,(12,-12,50),(12,-15.5,0),50),(61.2,(4,-11,64),(3,-14,0),50),(63.2,(-6,-6,110),(-6,-11,0),50),(66.4,(-6,-6,105),(-6,-11,0),50));f=sec(cam,t,d,w,g='g1',holes=H_);c=ctx(f)
    glow(c,'Let it fill',215,W/2,330,t,56.5,57.6,BL);glow(c,'Cap off!',235,W/2,330,t,57.75,58.65,YL);glow(c,'Lake this low?',165,W/2,330,t,59.5,60.75,RE);glow(c,'Too low for the dam',130,W/2,330,t,60.95,62.4,RE)
    if 60.6<t<62.9:
        u=S(t,60.6,61.0)*(1-S(t,62.6,62.9))
        if u>.03:p,q=P3(-3,-9.7),P3(17,-9.7);dash(c,part([p,q],max(.03,u)),11,1,RE);lay(c,"Hoover Dam's last outlet",64,min(620,P3(6,-9.7)[0]),p[1]+62,t,60.9,62.6,0)
    glow(c,'Vegas still drinks',145,W/2,330,t,62.75,99,GR);return f,c
CUT=[5.63,16.82,27.42,38.18,47.4,56.19]
SCN=[A,B,Cc,D_,E_,F,G]
