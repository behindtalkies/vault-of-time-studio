exec(open('/home/claude/lib61.py').read())
KCB=addm('kcb',160,None,None,.95,150,None,1.,1.05);KS=addm('ks14',110,None,None,.95,1800,KCB,1.,1.1)
def ll(x,y):N=2**14*256;return (993270+400+x)/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*(1599554+600+y)/N))))
RN=[(-60,285),(0,265),(60,235),(115,200),(160,150),(230,85),(300,55),(370,45),(440,55),(510,85),(570,130),(605,190),(618,250),(607,320),(595,400),(620,460),(680,500),(740,515),(820,520),(900,505),(960,480)]
RO=[(-60,285),(0,265),(60,235),(115,200),(160,168),(225,140),(290,130),(350,134),(405,150),(442,176),(464,207),(474,245),(480,290),(492,335),(515,385),(570,445),(650,490),(740,515),(820,520),(900,505),(960,480)]
RN=[ll(*p) for p in RN];RO=[ll(*p) for p in RO];SITE=(-94.67278,39.17417);PXD=2**14*256/360
def sm(P,n=90):
    P=np.array(P);k=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];from scipy.interpolate import PchipInterpolator as I_;q=np.linspace(0,k[-1],n);return [tuple(p) for p in np.c_[I_(k,P[:,0])(q),I_(k,P[:,1])(q)]]
RN_,RO_=sm(RN),sm(RO)
def band(c,cam,P,wd,col,al=1.,tex=0):
    q=[cam(*p)[:2] for p in P];path(c,q);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(wd*cam.z/PXD);rgb(c,col,al);c.stroke()
def rmap(c,cam,u,al=1.):                                             # the river: u=0 old bed, u=1 today
    if u<.99:band(c,cam,RN_,86,(84,104,66),al);band(c,cam,RN_,60,(98,112,72),al)
    P=[(mix(a[0],b[0],u),mix(a[1],b[1],u)) for a,b in zip(RO_,RN_)];band(c,cam,P,86,(150,134,100),al);band(c,cam,P,70,(56,116,160),al);band(c,cam,P,44,(70,136,184),al)
def V3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]
P3=lambda x,y,z:G3.pt(x,y,z)[:2]
def wr(d):putboat(d,0,BY-.3,wreck=1,rz=-.035)
GL=[((-14,-7,4),(1.5,1.1,.7),22),((10,-7,4),(1.5,1.1,.7),22)]
def A(t):
    if t<5.25:
        d=M3();wr(d);corn(d,1.9);cam=V3(t,(0,(4,1,72),(0,-4.4,-7),50),(1.6,(2,0,64),(0,-5,-7),50),(2.9,(9,-5.4,25),(7,-8.4,-7),50),(3.6,(6,-5,29),(5,-7.6,-7),50),(5.25,(6,3,108),(3,2,-7),50));f=pic(cam,t,140,d,fw=0,lights=GL);c=ctx(f)
        glow(c,'A steamboat?',170,W/2,330,t,-.3,1.9,WH);glow(c,'Still loaded',180,W/2,330,t,2.3,3.5,YL);glow(c,'Under a farm?',165,W/2,330,t,3.95,5.25,WH)
        if t<2.0:lay(c,'Kansas',84,W/2,475,t,-.3,1.9,-3)
        return f,c
    cam=zc(t,(5.25,-94.671,39.172,42000,20,-4),(6.4,-94.668,39.1735,52000,24,-2));f=pm(cam,.15);c=ctx(f);x,y,_=cam(*SITE);x2,y2,_=cam(-94.6618,39.1741);pin(c,x,y,1.1);dim(c,(x,y),(x2,y2),S(t,5.35,5.7),YL);glow(c,'Half a mile',185,W/2,330,t,5.35,6.4,YL);lay(c,'River',84,min(960,x2+90),y2+150,t,5.4,6.4,-60);return f,c
def B(t):
    d=M3();w=M3();x=mix(-62,-14.6,clip((t-6.4)/10.5,0,1)) if t<16.92 else -14.4;y=WL-2.05+.06*math.sin(t*2);hit=t>16.92
    putboat(d,x,y,-9,t,rz=0 if not hit else .02*math.sin((t-16.92)*9)*math.exp(-(t-16.92)*3));snag(d,8,-10.6,-9);folk(d,x-15,y+7.8,14,t,z=-9,zs=(4.6,-4.6));folk(d,x+10,y+5.06,4,t,z=-9,zs=(4.8,-4.8));mule(d,x+21,y+2.24,-9,t);smoke(w,x+9.5,y+17.5,-9+2.3,t,14,.9,.8,-4);smoke(w,x+9.5,y+17.5,-9-2.3,t+1,14,.9,.8,-4)
    r=np.random.default_rng(4)
    for i in range(26):k=(t*.8+r.random())%1;w.ball((x-6-14*k,WL+.1,-1.5-1.2*r.random()+2*k),.25+.3*r.random(),(236,244,248),10,.7*(1-k),n=5)
    if hit:
        q=t-16.92
        for i in range(24):
            if q<1.:v=4+9*r.random();a=.4+2.2*r.random();d.box(*(lambda px,py,s:(px-s,px+s,py-s*.3,py+s*.3,-6.2,-6.0))(8+math.cos(a)*v*q*.7,-3.6+math.sin(a)*v*q*.8-4*q*q,.2+.35*r.random()),(214,176,120),0)
        for i in range(40):k=(t*1.2+r.random())%1;w.ball((x+24+3*r.random()-3*k,-4.4+3*k,-4.8),.12+.3*r.random(),(220,240,250),10,.7,n=5)
    cam=V3(t,(6.4,(x+16,9,62),(x+4,4,-9),50),(8.8,(x+20,10,58),(x+4,4.4,-9),50),(10.0,(x+8,11,26),(x-4,6.6,-9),50),(11.5,(x+1,11,23),(x-5,7,-9),50),(12.3,(x+26,8.5,15),(x+12,1.8,-9),50),(13.4,(x+27,8,17),(x+12,1.6,-9),50),(14.6,(x+30,5,52),(x+16,0,-9),50),(15.6,(12,-5,46),(5,-5,-9),50),(17.0,(10,-5,34),(5,-5.4,-9),50),(17.91,(9,-5,30),(4,-5.6,-9),50))
    f=openr(cam,t,d,w)
    if hit:f=shk_(f,t,16.92,.9,34)
    c=ctx(f);year(c,'1856',420,t,6.55,7.7);glow(c,'The Arabia',190,W/2,330,t,7.85,9.4,YL);glow(c,'130 passengers',160,W/2,330,t,10.25,11.55,WH);glow(c,'200 tons',215,W/2,330,t,11.75,13.0,YL);lay(c,'Near Kansas City',100,W/2,330,t,13.95,14.95,-3);glow(c,'Hidden tree',180,W/2,330,t,15.4,16.88,RE);glow(c,'RIPPED OPEN',165,W/2,330,t,16.98,17.91,RE)
    if 15.4<t<16.9:p=P3(11,-6.5,-9);arrow(c,(p[0]+230,p[1]-250),(p[0]+50,p[1]-40),RE,30,S(t,15.5,15.8))
    return f,c
def Cc(t):
    d=M3();w=M3();X=-14.4;s_=S(t,17.95,19.5);r=np.random.default_rng(4)
    if t<21.3:
        y=mix(WL-2.05,-10.5,s_);putboat(d,X+9,y,-9,t if t<18.3 else 0,rz=-.10*math.sin(3.14*s_)-.03*s_)
        for i in range(70):k=(t*.7+r.random())%1;xx=X-10+46*r.random();w.ball((xx,y+3+(WL-y-3)*k,-5-6*r.random()),.12+.34*r.random(),(214,236,248),10,.65*(1-S(t,20.4,21.2)),n=5)
        for i in range(5):u=S(t,19.0,21.4);rowb(d,-22+i*11,WL-.25,mix(-14,-44,u)-3*(i%2),t+i,ry=1.45)
        cam=V3(t,(17.91,(6,1,70),(-2,-5,-9),50),(19.4,(4,0,62),(-3,-7,-9),50),(20.2,(0,6,40),(-2,-2,-24),50),(21.3,(0,7,30),(-2,-1.6,-30),50));f=openr(cam,t,d,w);c=ctx(f);glow(c,'10 minutes',195,W/2,330,t,18.3,19.5,RE);glow(c,'Everyone lives',155,W/2,330,t,20.1,21.3,GR);return f,c
    u=S(t,21.6,23.9);y=mix(WL-2.05,WL-3.3,u);putboat(d,0,y,-9,0,rz=-.02);mule(d,20.6,y+2.5,-9,t);d.tube((21.5,y+4.3,-9),(24.2,y+4.2,-9),.045,.045,(230,206,150),n=5);d.tube((24.2,y+2.2,-9),(24.2,y+4.6,-9),.12,.12,(150,112,74),n=8)
    cam=V3(t,(21.3,(27.5,5.0,.5),(21.6,1.6,-9),50),(24.16,(26.6,4.2,-2.6),(21.4,1.0,-9),50));f=openr(cam,t,d,w);c=ctx(f);glow(c,'1 mule',220,W/2,330,t,21.45,22.9,WH);glow(c,'Did not make it',145,W/2,330,t,23.3,24.16,WH);return f,c
def Dd(t):
    d=M3();w=M3()
    if 27.95<t<29.44:
        cam=zc(t,(27.95,-94.674,39.174,30000,16,0),(29.44,-94.670,39.174,36000,20,0));f=pm(cam,.1);c=ctx(f);u=S(t,28.15,29.25);rmap(c,cam,u);x,y,_=cam(*SITE);c.save();c.translate(x,y);c.scale(1.5,1.5);c.move_to(-34,-6);c.curve_to(-30,14,26,14,36,-8);c.close_path();rgb(c,WH,1);c.fill();c.rectangle(-18,-22,32,14);rgb(c,(226,60,50),1);c.fill();c.rectangle(-2,-40,8,18);rgb(c,(30,30,36),1);c.fill();c.restore();lay(c,'Ship',76,x-10,y+90,t,28.0,99,0);glow(c,'It shifted east',165,W/2,330,t,28.3,29.44,BL)
        if t>28.4:arrow(c,(x+60,y-150),(x+330,y-150),WH,34,S(t,28.4,28.9))
        return f,c
    xc=mix(0,30,S(t,26.85,27.95)) if t<28 else mix(46,140,S(t,29.44,32.2));wr(d)
    if t>33.2:corn(d,S(t,33.25,34.2))
    cam=V3(t,(24.16,(3,9,70),(0,-3,-7),50),(25.6,(4,8,78),(0,-3,-7),50),(27.0,(6,11,100),(4,-2,-7),50),(27.95,(9,12,108),(8,-1,-7),50),(29.44,(9,12,108),(8,-1,-7),50),(32.0,(5,9,94),(2,-1.6,-7),50),(34.32,(3,5,80),(0,-1.6,-7),50))
    f=pic(cam,t,xc,d,w,fw=1 if xc<1 else 0,grn=S(t,31.3,32.6) if t>28 else .2);c=ctx(f)
    if t<25.7:
        pass
    glow(c,'Gone',290,W/2,330,t,24.7,25.75,WH);glow(c,"Didn't move",185,W/2,330,t,25.95,26.85,YL);glow(c,'The river did',180,W/2,330,t,26.9,27.95,BL);glow(c,'Mud',300,W/2,330,t,30.4,31.55,OG);glow(c,'Land',300,W/2,330,t,31.75,33.2,GR);glow(c,'A farm',270,W/2,330,t,33.4,34.32,YL)
    if 25.9<t<26.85:p=P3(0,-6,0);arrow(c,(p[0],p[1]-330),(p[0],p[1]-30),YL,40,S(t,25.95,26.2))
    return f,c
def E_(t):
    if t<38.45:
        cam=zc(t,(34.32,-94.672,39.176,24000,8,0),(36.4,-94.672,39.175,29000,14,0),(38.45,-94.6715,39.1745,52000,22,3));f=pm(cam,.1);k=S(t,36.4,36.9)
        if k>0:
            q=f[...,:3].astype(np.float32);g=q.mean(2,keepdims=True);pc=np.float32([150,196,226])*(.35+g/255*.75);X_=int(W*k);m=np.zeros((1,W,1),np.float32);m[:,:X_]=1;f[...,:3]=(q*(1-m*.86)+pc.clip(0,255)*m*.86).astype(np.uint8)
        c=ctx(f);year(c,'1987',420,t,34.45,36.3);glow(c,'Old maps',220,W/2,330,t,36.6,37.55,OG);glow(c,'Old river',210,W/2,330,t,37.6,38.45,BL)
        if t>36.7:
            P=part(RO_,S(t,36.8,37.9));band(c,cam,P,74,(70,60,40),.35) if len(P)>1 else 0;dash(c,[cam(*p)[:2] for p in P],14,1,(40,110,190),(34,22)) if len(P)>1 else 0
        x,y,_=cam(*SITE)
        if t>38.0:cross(c,x,y,64,pop(t,38.0,.2))
        return f,c
    d=M3();w=M3();corn(d,1);x=mix(-13,0,S(t,38.5,41.9));wk=1 if t<41.7 else 0;z=ZC-1.7;d.join(man3(t,0,wk,col=(50,100,190),hat=(230,60,50),arm=.55,leg=(70,84,120)),x,0,z,q=1.35);d.tube((x+.8,1.9,z+.2),(x+1.9,.5,z+.2),.05,.05,(230,230,234),0,n=8);d.tube((x+1.9,.32,z+.2),(x+1.9,.52,z+.2),.38,.38,(246,190,50),0,n=16)
    if t>41.5:wr(d)
    cam=V3(t,(38.45,(x+3,4.4,1.5),(x+1.2,1.7,ZC-3),50),(41.4,(x+2.6,3.8,-1),(x+1.2,1.5,ZC-3),50),(42.5,(1.8,2,24),(.6,-1.6,-9),50),(43.6,(3,1,70),(0,-4,-7),50),(44.95,(2,.6,64),(0,-4.4,-7),50));f=pic(cam,t,140,d,w,fw=0,lights=GL if t>41.5 else ());c=ctx(f)
    p=P3(x+1.9,.4,z);B_=[39.9+.55*i for i in range(3)]+[41.3,41.55,41.75]+[41.9+.13*i for i in range(9)]
    for b in B_:
        q=(t-b)/.5
        if 0<q<1:c.new_path();c.arc(p[0],p[1],30+230*q*(1 if t<41.9 else .7),0,7);c.set_line_width(16*(1-q)+2);rgb(c,YL if t<41.7 else RE,1-q);c.stroke()
    glow(c,'Finds iron',190,W/2,330,t,40.0,41.5,YL);glow(c,'RIGHT HERE',185,W/2,330,t,41.65,43.2,RE);glow(c,'45 feet down',175,W/2,330,t,43.55,44.95,YL)
    if t>43.4:dim(c,P3(9,0,ZC),P3(9,BY+3,-7),S(t,43.5,44.0),YL)
    return f,c
def pumps(d,w,t,on):
    for i in range(10):
        for s_ in(1,-1):
            x=s_*35.5;z=ZC-2-i*6.;d.box(x-1.2,x+1.2,.1,1.5,z-.9,z+.9,(230,120,40) if i%2 else (60,120,200),0);d.tube((x-s_*1.2,.8,z),(x-s_*5,-.4,z),.28,.28,(70,70,76),0,n=8);d.tube((x-s_*5,-.4,z),(x-s_*6.4,-9,z),.28,.28,(70,70,76),0,n=8);d.tube((x+s_*1.2,.9,z),(x+s_*3.4,1.5,z),.3,.3,(90,90,96),0,n=8)
            if on>.05:
                for k in range(9):q=((t*1.6+k/9)%1);w.ball((x+s_*(3.6+7*q*on),1.5+.9*q-3*q*q,z),.34+.3*q,(150,206,236),10,.85,n=5)
def F(t):
    if t<51.5:
        d=M3();w=M3();on=S(t,46.3,46.8);wl=mix(-2.6,-12.8,S(t,46.6,49.3));wr(d);pumps(d,w,t,on)
        X=np.linspace(-32,32,30);bb=lambda x:-.2+(BY+.6)*max(0,1-abs(x/32.5)**6)
        if t<49.8:
            for a,b in zip(X,X[1:]):
                if min(bb(a),bb(b))<wl:w.quad((a,wl,3.8),(b,wl,3.8),(b,wl,-30),(a,wl,-30),(118,120,100),5,2.);w.quad((a,min(wl,bb(a)),3.8),(b,min(wl,bb(b)),3.8),(b,wl,3.8),(a,wl,3.8),(104,110,92),10,.5)
        if t>49.2:
            for i in range(9):x=-22+i*5.6;d.join(man3(t*1.0,i,1 if i%3 else 0,col=((240,130,40),(250,200,50),(60,120,200))[i%3],hat=(250,250,246),arm=.4,leg=(60,70,96)),x+1.5*math.sin(t*.8+i),BY+2.1 if i%2 else BY+.2,-1.2 if not i%2 else -8,ry=0 if math.cos(t*.8+i)>0 else 3.14,q=1.15)
        cam=V3(t,(44.95,(2,16,84),(0,-3,-9),50),(46.6,(5,20,96),(0,-1,-14),50),(48.8,(4,18,90),(0,-2,-12),50),(50.2,(3,2,48),(0,-9,-7),50),(51.5,(6,-3,26),(3,-10.4,-7),50));f=pic(cam,t,140,d,w,fw=0,pit=1.,lights=GL,names=('trees','pitw'),dry=1);c=ctx(f);glow(c,'Full of water',165,W/2,330,t,45.5,46.55,BL);glow(c,'20 pumps',215,W/2,330,t,46.75,47.75,WH);glow(c,'20,000 gallons',150,W/2,320,t,47.85,49.5,BL);lay(c,'every minute',104,W/2,455,t,48.4,49.5,-3);glow(c,'1856',320,W/2,330,t,50.05,51.45,YL);return f,c
    d=M3();w=M3();L=[((0,5,5),(1.3,1.1,.8),14)]
    if t<52.05:d.join(bootm(),-.75,.12,0,ry=-.5,q=1.5);d.join(bootm((98,60,40)),.9,.12,-.7,ry=-.3,q=1.5);cam=V3(t,(51.5,(1.2,3.2,7),(0,1.0,-.4),46),(52.05,(.9,2.9,6.2),(0,1.0,-.4),46));s_=('Boots',250)
    elif t<52.78:
        r=np.random.default_rng(6);[d.join((lambda q,cc:(q.tube((0,0,0),(0,.09,0),.30,.30,cc,0,n=22),q.tube((0,.09,0),(0,.12,0),.30,.24,cc,0,n=22),[q.tube((.09*a,.10,.09*b),(.09*a,.125,.09*b),.035,.035,(30,26,24),0,n=7) for a in(1,-1) for b in(1,-1)],q)[-1])(M3(),((236,230,214),(196,60,54),(60,96,170),(214,176,90),(40,44,54),(96,150,96))[i%6]),-2.4+4.8*r.random(),.05+.10*(i%3),-2+3.4*r.random(),rx=.3*(r.random()-.5),rz=.3*(r.random()-.5)) for i in range(54)];cam=V3(t,(52.05,(.6,3.4,3.8),(0,.1,-.3),46),(52.78,(.3,2.9,3.2),(0,.1,-.3),46));s_=('Buttons',220)
    elif t<54.85:
        crate(d);straw(d,520,-2.1,1.7,.75,-1.2,1.1);straw(d,260,-2.1,1.7,1.0,-1.1,.9,2);[plate(d,-1.5+.55*i,1.35+.02*i,-.1,.72,ry=1.57,rx=1.35) for i in range(6)];u=S(t,53.3,54.2);plate(d,.4,mix(1.5,2.35,u),.6,.8,ry=.2*math.sin(t),rx=mix(1.5,1.25,u));cam=V3(t,(52.78,(1.6,4.6,8.2),(0,1.6,0),46),(54.85,(.9,4.1,7.4),(.1,2.0,0),46));s_=('Fancy dishes',165)
    elif t<56.2:[jar(d,w,-1.6+1.6*i,.05,-.4*(i%2),seed=i+2) for i in range(3)];cam=V3(t,(54.85,(1,2.2,6.6),(0,1.1,0),46),(56.2,(.4,1.9,5.4),(0,1.1,0),46));s_=('Pickles!',240)
    else:
        jar(d,w,0,.05,0,.95,2.3,15,5);u=S(t,56.9,57.6);y=mix(1.7,2.95,u);a=.25+.35*math.sin(t*1.4);p=(-.42*math.cos(a),y-.42*math.sin(a),.05);e=(.42*math.cos(a),y+.42*math.sin(a),.05);d.tube(p,e,.24,.22,(112,156,58),0,n=14);d.ball(p,.24,(112,156,58),0,n=12);d.ball(e,.22,(104,146,52),0,n=12);[d.ball((p[0]+(e[0]-p[0])*k,p[1]+(e[1]-p[1])*k+.05,.27),.045,(84,120,40),0,n=6) for k in(.1,.35,.6,.85)]
        for i in range(6):k=(t*1.3+i/6)%1;u>.3 and w.ball((.5*math.sin(i*2.),y-.3-1.2*k,.2),.05,(200,226,170),10,.8*(1-k),n=6)
        cam=V3(t,(56.2,(1.0,2.6,7.2),(0,1.5,0),46),(58.06,(.5,2.9,5.9),(0,2.1,0),46));s_=('Still good!',200)
    f=setp(cam,t,d,w,lights=L);c=ctx(f);T0=[51.5,52.05,52.78,54.85,57.0][[t<52.05,t<52.78,t<54.85,t<56.2,True].index(True)];T1=[52.05,52.78,54.85,56.2,58.06][[t<52.05,t<52.78,t<54.85,t<56.2,True].index(True)];glow(c,s_[0],s_[1],W/2,330,t,T0+.03,T1-.02,WH if T0<54 else GR)
    glow(c,'132 years later',150,W/2,330,t,56.25,56.98,YL)
    if 53.7<t<54.8:lay(c,'packed in straw',92,W/2,1480,t,53.75,54.8,-3)
    return f,c
def tag(c,x,y,q,s_):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.rotate(-.12);c.move_to(-120,0);c.line_to(-70,-58);c.line_to(130,-58);c.line_to(130,58);c.line_to(-70,58);c.close_path();rgb(c,(250,206,60),1);c.fill();c.new_path();c.arc(-78,0,13,0,7);rgb(c,(60,50,40),1);c.fill();c.restore()
    c.save();c.translate(x+34*q,y-4*q);c.scale(q,q);c.rotate(-.12);c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(74);e=c.text_extents(s_);c.move_to(-e[2]/2,26);rgb(c,(40,34,30),1);c.show_text(s_);c.restore()
def G(t):
    d=M3();w=M3();[glass(w,x,-3.4) for x in(-7.2,-3.4,.6,4.6)];jar(d,w,.1,1.2,-3.4,.26,.72,6);jar(d,w,1.0,1.2,-3.5,.26,.72,6,3);r=np.random.default_rng(6);[d.tube((3.4+2.4*r.random(),1.2,-4+1.2*r.random()),(3.4+2.4*r.random(),1.24,-4+1.2*r.random()),.09,.09,((236,230,214),(196,60,54),(60,96,170),(214,176,90))[i%4],0,n=10) if 0 else d.ball((3.4+2.4*r.random(),1.24,-4+1.2*r.random()),.10,((236,230,214),(196,60,54),(60,96,170),(214,176,90))[i%4],0,n=8,sy=.35) for i in range(30)]
    if t>60.6:
        for i,(x,z,ry,q) in enumerate(((-6.6,-.9,1.4,1.0),(-5.2,-.6,1.7,.68),(-1.4,-.9,1.5,1.05),(1.7,-.7,1.6,.7),(3.1,-1.,1.3,1.0),(-3.2,-8.6,1.5,1.),(3.6,-8.4,1.7,1.),(5.,-8.2,1.6,.7))):u=S(t,60.7+.12*i,61.9+.12*i);d.join(man3(t*.8,i,1-u,col=((214,60,50),(250,200,60),(60,120,200),(240,130,170),(90,160,100),(150,90,190))[i%6],hat=0,arm=.1+.35*max(0,math.sin(t*1.5+i*2))),x+(1-u)*(9 if i%2 else -9),0,z,ry=ry if u>.98 else (3.14 if i%2 else 0),q=q)
    cam=V3(t,(58.06,(-3,3.0,5.4),(-4.6,1.5,-4),52),(60.4,(1.6,3.0,6.0),(.4,1.5,-4),52),(62.0,(0,4.4,13.0),(-.6,2.0,-6),52),(63.6,(-.6,4.0,11.0),(-.8,2.1,-6),52),(65.4,(-2.2,3.1,6.4),(-1.6,1.7,-5),52));f=setp(cam,t,d,w,names=('mus',),mood=dict(sun=(.2,1,.5),sunc=(.8,.76,.68),amb=(.48,.47,.48),ambg=(.24,.22,.2),bg=((60,70,96),(60,70,96))),lights=[((x,4.2,-2.6),(1.2,1.05,.8),5.5) for x in(-7.2,-3.4,.6,4.6)]+[((1,6,-9),(1.5,1.25,.9),13)],srange=20) if 0 else G3.draw(['mus'],[d],cam[0],cam[1],fv=cam[2],water=w,t=t,srange=22,lights=[((x,4.2,-2.6),(1.2,1.05,.8),5.5) for x in(-7.2,-3.4,.6,4.6)]+[((1,6,-9),(1.5,1.25,.9),13)],sun=(.2,1,.5),sunc=(.8,.76,.68),amb=(.48,.47,.48),ambg=(.24,.22,.2),bg=((60,70,96),(60,70,96)));c=ctx(f)
    k=S(t,60.4,60.65)
    if t<60.8:
        for i,x in enumerate((-7.2,-3.4,.6,4.6)):
            p=P3(x,2.9,-3.2);q=pop(t,59.15+.12*i,.25)*(1-k);tag(c,p[0],p[1],q*.9,'SALE')
    glow(c,'Sell it all?',190,W/2,330,t,59.15,60.4,RE);glow(c,'Kept together',165,W/2,330,t,62.35,63.55,GR);glow(c,'A whole store',165,W/2,330,t,63.75,65.4,YL);return f,c
def I_(t):
    d=M3();wr(d);corn(d,1.9);cam=V3(t,(65.4,(0,-3,44),(0,-7.6,-7),50),(68.1,(3,1.4,70),(0,-3.4,-7),50));f=pic(cam,t,140,d,fw=0,lights=GL);c=ctx(f);glow(c,'Under a cornfield',145,W/2,330,t,65.55,99,GR);return f,c
CUT=[6.4,17.91,24.16,34.32,44.95,58.06,65.4]
SCN=[A,B,Cc,Dd,E_,F,G,I_]
