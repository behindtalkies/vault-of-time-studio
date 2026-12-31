exec(open('/home/claude/lib62.py').read())
N0=addm('nv10',160,None,None,.95,110,None,1.,1.05);NV=addm('nv12',160,None,None,.95,700,N0,1.,1.05);HD=addm('hd16',90,None,None,.95,3500,NV,1.,1.05);DAM=(-114.7377,36.0161)
DK=[((0,14,-6),(1.6,1.3,1.),22),((0,8,8),(1.2,1.,.8),24)]
def river(w,t,y=.3,z0=-96,z1=72,n=60):riv(w,z0,z1,y);rflow(w,t,max(z0,-70),min(z1,46),y,n)
def A(t):
    d=M3();w=M3();h=22 if t<.5 else mix(22,-5,S(t,.5,1.05))
    if h>-4.4:dam(d,h);house_(d) if t<.6 else 0
    L=mix(19,.3,S(t,.55,1.35));riv(w,-96,-1 if L>1 else 72,L,40 if L>9.5 else 11);L>1 and riv(w,5,72,.3)
    if t>1.1:rflow(w,t,-70,46,.3,60)
    if 2.4<t<4.0:u=S(t,2.5,2.9)-S(t,3.7,3.95);dam(d,mix(-4.5,22,u)) if u>.03 else 0
    cut=None if t<4.0 else mix(30,.2,S(t,4.0,4.7))
    if t>4.3:[tunnel(d,w,s_,o,1,t,1) for s_ in(1,-1) for o in(0,1)];[flowp(w,TPS[(s_,o)],t,8,.35,.22,1.,.75) for s_ in(1,-1) for o in(0,1)]
    cam=V3(t,(0,(10,34,62),(0,8,-6),50),(1.8,(7,28,58),(0,6,-6),50),(3.9,(3,30,56),(0,6,-6),50),(4.8,(0,58,38),(0,0,0),50),(5.73,(0,54,34),(0,0,0),50));f=can(cam,t,d,w,cut=cut);c=ctx(f)
    glow(c,'Hoover Dam',190,W/2,330,t,-.3,.95,WH);glow(c,'How?',300,W/2,330,t,2.6,3.9,YL);glow(c,'Move the river',165,W/2,330,t,4.25,5.73,BL)
    return f,c
def B(t):
    if t<7.05:
        w=M3();river(w,t);cam=V3(t,(5.73,(8,32,64),(0,7,-8),50),(7.05,(4,24,54),(0,6,-8),50));f=can(cam,t,None,w);c=ctx(f);year(c,'1931',420,t,5.85,7.05);return f,c
    if t<9.75:
        cam=zc(t,(7.05,-114.72,36.05,3000,-2,0),(8.6,-114.7377,36.012,24000,10,0),(9.75,-114.7377,36.010,30000,14,0));f=pm(cam,.1);c=ctx(f);x,y,_=cam(*DAM);lay(c,'Map: today',72,W/2,1560,t,7.3,99,0);glow(c,'Black Canyon',170,W/2,330,t,7.2,99,OG)
        if t<8.7:pin(c,x,y,1.1*pop(t,7.15,.3))
        lay(c,'Nevada',110,250,1000,t,8.62,99,-4);lay(c,'Arizona',110,850,1160,t,9.15,99,-4);return f,c
    w=M3();d=M3()
    if t<14.0:
        river(w,t);cam=V3(t,(9.75,(4,34,60),(0,6,-8),50),(11.4,(1.5,5,42),(0,5,-10),54),(12.7,(1,4,34),(0,6,-12),58),(14.0,(5,24,48),(0,4,-6),50));f=can(cam,t,d,w);c=ctx(f);glow(c,'Colorado River',160,W/2,330,t,10.0,11.4,BL);glow(c,'No room',235,W/2,330,t,11.85,13.1,RE)
        if 11.9<t<13.1:
            for s_ in(1,-1):p,q=P3(s_*2.,3,8),P3(s_*7.4,6,2);arrow(c,p,q,RE,34,S(t,11.95,12.25))
        return f,c
    cut=mix(30,.2,S(t,14.0,14.8));river(w,t);cam=V3(t,(14.0,(5,24,48),(0,4,-6),50),(14.9,(0,50,38),(0,0,0),50),(15.24,(0,50,36),(0,0,0),50));f=can(cam,t,d,w,cut=cut);c=ctx(f);glow(c,'Through the walls',140,W/2,330,t,14.1,15.24,YL)
    if t>14.4:
        for s_ in(1,-1):dash(c,part([P3(*p) for p in TPS[(s_,0)]],S(t,14.4,15.1)),13,1,YL)
    return f,c
def Cc(t):
    d=M3();w=M3()
    if t<17.35 or t>20.85:
        river(w,t)
        for s_ in(1,-1):
            for o in(0,1):a=15.5+(.45 if s_>0 else 0)+(.2*o);u=S(t,a,a+1.3);u>.02 and tunnel(d,w,s_,o,u,t,0,hot=u<.98)
        cam=V3(t,(15.24,(0,50,36),(0,0,0),50),(17.35,(0,56,30),(0,0,0),50)) if t<18 else V3(t,(20.85,(26,30,34),(3,0,0),50),(22.8,(14,46,32),(0,0,0),50));f=can(cam,t,d,w,cut=.2);c=ctx(f);glow(c,'4 tunnels',220,W/2,330,t,15.8,17.35,YL);glow(c,'3 miles long',180,W/2,330,t,21.7,22.8,YL)
        if 16.4<t<17.35:
            for s_ in(1,-1):p=P3(s_*11.5,2,0);q=pop(t,16.45 if s_<0 else 16.8,.25);lay(c,'2',190,p[0],p[1],t,16.45 if s_<0 else 16.8,17.35,0)
        return f,c
    u=S(t,19.35,20.2);cam=V3(t,(17.35,(7,5,58),(0,10,0),50),(18.6,(5,6,46),(0,10,0),50),(19.4,(6,7,48),(0,10.4,0),50),(20.85,(7,8,52),(0,10.8,0),50))
    if u>.01:bld5(d,0,mix(-46,-1.5,u))
    d.join(man3(t,0,1 if t<18.2 else 0),mix(-14,-10.6,S(t,17.35,18.2)),0,6);d.join(man3(t,2,0,col=(60,96,160)),10.6,0,6,ry=3.14);truck(d,-14.5,3.5,t,ry=-.7)
    f=gscene(cam,t,d,names=('portal','pfloor'));c=ctx(f);glow(c,'56 feet',250,W/2,330,t,17.85,19.1,YL);glow(c,'5 floors!',240,W/2,330,t,19.65,20.85,WH)
    if t<19.3:dim(c,P3(-9.65,8.2,2.1),P3(9.65,8.2,2.1),S(t,17.6,18.2),YL)
    return f,c
def D_(t):
    d=M3();w=M3();q=t-28.2
    if t<26.25:
        z=mix(6,-9,S(t,22.8,23.9));run=t>24.1;jumbo(d,z,t,run)
        if run:
            for i,(x,y) in enumerate(HOL):
                k=(t*2.2+i*.37)%1;w.ball((x,y-.5*k,-13.2+1.6*k),.18+.5*k,(214,176,146),10,.6*(1-k),n=6)
        cam=V3(t,(22.8,(5,8.6,24),(0,7,-8),62),(24.0,(5.6,9,9),(0,7.6,-12),62),(25.2,(-4.6,10.4,.5),(1,7.6,-13.6),62),(26.25,(-6.4,8.8,-6),(2.6,7.6,-13.4),62));f=gscene(cam,t,d,w,names=('tun','face'),mood=DARK,lights=DK+[((-4,4,2),(1.,.8,.6),16)],sr=20);f=shk_(f,t,24.1,2.,5) if run else f;c=ctx(f);glow(c,'30 drills',235,W/2,330,t,23.95,25.1,YL);glow(c,'All at once',190,W/2,330,t,25.2,26.25,OG);return f,c
    if t<29.0:
        for i,(x,y) in enumerate(HOL):
            u=S(t,26.45+i*.03,26.75+i*.03)
            if u>.02 and q<0:dyn(d,x,y,-13.5+2.4*(1-u))
        if q<0:[d.join(man3(t,i,0,col=((60,96,160),(150,90,50),(90,110,80))[i],hat=(120,120,116),arm=.9),x,0,-11.4,ry=1.57) for i,x in enumerate((-3.4,.2,3.6))] if t<27.6 else 0
        blast(d,w,0,8,-13,q,1.,90,(1,1,1.3));cam=V3(t,(26.25,(-3.4,6.6,-7.6),(0,6.4,-14),62),(27.6,(1.5,7.6,-2.8),(0,7.4,-14),62),(28.2,(1.5,8,2),(0,7.6,-14),62),(29.0,(2,8.4,6),(0,7.6,-14),62));f=gscene(cam,t,d,w,names=('tun','face'),mood=DARK,lights=DK+([((0,8,-10),(6*math.exp(-q*4),4*math.exp(-q*4),2*math.exp(-q*4)),40)] if q>0 else []),sr=20)
        if q>0:f=shk_(f,t,28.2,.8,40)
        c=ctx(f)
        if 0<=q<.12:c.rectangle(0,0,W,H);rgb(c,(255,240,200),.8);c.fill()
        glow(c,'Dynamite',215,W/2,330,t,27.0,28.15,RE);glow(c,'BOOM',330,W/2,330,t,28.22,29.0,YL);return f,c
    river(w,t);k=min(4,int((t-29.0)/.16));u=.30+.05*k
    for s_ in(1,-1):
        for o in(0,1):tunnel(d,w,s_,o,min(1,.35+.12*k+.05*o),t,0,hot=1)
    cam=V3(t,(29.0,(0,52,34),(0,0,0),50),(29.93,(0,48,32),(0,0,0),50));f=can(cam,t,d,w,cut=.2);c=ctx(f);glow(c,'14 feet a blast',155,W/2,330,t,29.02,29.93,YL);return f,c
def E_(t):
    d=M3();w=M3()
    if t<32.8:
        river(w,t)
        for s_ in(1,-1):
            for o in(0,1):tunnel(d,w,s_,o,1. if s_>0 else .8+.05*o,t,0)
        cam=V3(t,(29.93,(0,54,34),(0,0,0),50),(32.8,(18,40,34),(5,0,0),50));f=can(cam,t,d,w,cut=.2);c=ctx(f);year(c,'1932',420,t,30.1,31.45);glow(c,'2 ready',250,W/2,330,t,31.6,32.8,GR)
        if t>31.6:
            for o in(0,1):gline(c,[P3(*p) for p in TPS[(1,o)]],GR,16,S(t,31.6,31.9))
        return f,c
    if t<34.05:
        q=t-33.05;r=np.random.default_rng(3)
        if q<.05:[d.ball((-10+20*r.random(),-.5+9*r.random()**1.5,4+7*r.random()),1.4+1.8*r.random(),(lambda g:tuple(int(v*g) for v in(178,128,100)))(.7+.4*r.random()),4,n=8,sy=.8) for _ in range(90)]
        else:blast(d,w,0,5,6,q,1.3,90,(1.2,1.2,.8))
        if q>.1:u=S(t,33.1,33.9);w.box(-11,11,-.5,mix(.2,5.5,u),mix(20,-56,u),44,(84,130,150),10,.86)
        cam=V3(t,(32.8,(8,7,54),(0,9,0),50),(34.05,(4,8,48),(0,9,0),50));f=gscene(cam,t,d,w,names=('portal','pfloor'))
        if q>0:f=shk_(f,t,33.05,.8,36)
        c=ctx(f);glow(c,'BLAST IT OPEN',160,W/2,330,t,33.1,34.05,YL);return f,c
    if t<38.0:
        u=S(t,34.3,37.6);pile(d,u);wl=mix(-10.5,-3.2,S(t,34.9,37.8))
        for i in range(5):
            x=-26+i*11+0*t;ph=(t*1.0+i*.37)%1.6;tip=.75*S(ph,.1,.45)*(1-S(ph,1.2,1.5));truck(d,x,-.6,t,ry=1.57,tip=tip,load=ph<.5);fallrock(d,x,3,ph-.3,16,i) if ph>.3 else 0
        w.quad((-46,wl,44),(46,wl,44),(46,wl,-46),(-46,wl,-46),(108,124,116),5,2.)
        for i in range(5):
            ph=(t*1.0+i*.37)%1.6
            if .95<ph<1.5:k=(ph-.95)/.55;[w.ball((-26+i*11+2.2*math.cos(a)*k*1.5,wl+3.5*k-5*k*k,8+2.*math.sin(a)*k),.5*(1-k)+.12,(236,244,248),10,.8*(1-k),n=6) for a in np.arange(0,6.2,.7)]
        cam=V3(t,(34.05,(16,6,34),(-1,-2,0),52),(36.4,(4,4,38),(-3,-4,0),52),(38.0,(-4,6,42),(-3,-4,0),52));f=gscene(cam,t,d,w,names=('brg',));c=ctx(f);glow(c,'Rock. More rock.',150,W/2,330,t,34.5,36.4,OG);glow(c,'It rises',235,W/2,330,t,36.75,38.0,BL);return f,c
    v=S(t,38.6,39.6);L=mix(.7,1.4,S(t,38,39));riv(w,-96,-11.5,L);rflow(w,t,-70,-20,L,60);riv(w,11,72,.3);v>.6 and rflow(w,t,20,46,.3,34)
    riv(w,-11.5,11,mix(.3,-.15,v),6)
    for o in(0,1):
        P=TPS[(1,o)];tunnel(d,w,1,o,1,t,0);gline(None,None,None) if 0 else None;n=int(len(P)*v);[d.tube(a,b,.80,.80,(40,140,214),4,1.,n=9,cap=0) for a,b in zip(P[:n],P[1:n])];v>.2 and flowp(w,P[:max(3,n)],t,12,.5,.34,1.,1.1);tunnel(d,w,-1,o,1.,t,0)
    d2=.5;[d.ball((x,.4+.9*math.sin(i),-11.4+1.3*math.cos(i*3)),.9,(lambda g:tuple(int(v_*g) for v_ in(170,122,96)))(.8+.2*math.sin(i*5)),4,n=7) for i,x in enumerate(np.arange(-4.6,5,.7))]
    cam=V3(t,(38.0,(6,30,16),(3,0,-13),50),(39.3,(8,34,18),(4,0,-11),50),(40.86,(7,52,34),(3,0,0),50));f=can(cam,t,d,w,cut=.2);c=ctx(f);glow(c,'It turns!',240,W/2,330,t,38.95,99,BL)
    if t<39.7:
        for o in(0,1):gline(c,part([P3(*p) for p in TPS[(1,o)]],1),GR,10,.8*(1-S(t,39.2,39.7)))
    return f,c
def rfl(d,w,t,L=1.4):                                            # river goes round through the right hand tunnels
    riv(w,-96,-9.6,L);rflow(w,t,-70,-22,L,40);riv(w,9.6,72,.3);rflow(w,t,20,46,.3,30)
def F(t):
    d=M3();w=M3();cof=S(t,41.0,42.0);u=S(t,42.3,43.7);dig=S(t,45.9,47.0);rfl(d,w,t);u<.98 and riv(w,-9,9,mix(-.15,-.95,u),6)
    if t<43.8:
        for s_ in(1,-1):
            q=S(t,42.2,42.4)
            if q>.1 and u<.98:
                for k in(-2.5,0,2.5):d.tube((k,.2,s_*7),(k,2.9,s_*9.4),.16,.16,(60,64,70),0,n=8);d.tube((k,2.9,s_*9.4),(k,2.6,s_*11),.16,.16,(60,64,70),0,n=8);[w.ball((k,2.6-1.6*j**2,s_*(11+1.6*j)),.22,(160,206,230),10,.85,n=6) for j in((t*2+m*.2)%1 for m in range(5))]
        cam=V3(t,(40.86,(5,30,38),(0,0,0),50),(42.3,(3,27,32),(0,0,0),50),(43.8,(2,24,28),(0,0,0),50));f=can(cam,t,d,w,cof=cof);c=ctx(f);glow(c,'2 dirt dams',200,W/2,330,t,41.3,42.25,OG);glow(c,'Pump it dry',190,W/2,330,t,42.35,43.8,BL);return f,c
    if t<47.35:
        r=np.random.default_rng(3);y0=-.55-3.4*dig
        for i in range(26):
            x=-3.6+7.2*r.random();z=-4+8.4*r.random();d.join(man3(t*.7+i,i,1 if i%3==0 else 0,col=((214,90,60),(60,96,160),(240,190,60),(90,130,90))[i%4],hat=(240,236,220),arm=.4),x+.2*math.sin(t+i),y0,z,ry=r.random()*6,q=.34)
        for i in range(5):truck(d,-3.+1.6*i,-3.5+1.9*((i*3)%5),t,ry=.6*i,q=.22);d.v[-1][:,1]+=y0
        for i in range(2):
            x=-2.4+4.8*i;z=1.6-3*i;a=.8*math.sin(t*1.6+i*2);d.box(x-.5,x+.5,y0,y0+.7,z-.35,z+.35,(224,150,50),0);e=(x+1.3*math.cos(a),y0+1.5,z+1.3*math.sin(a));d.tube((x,y0+.6,z),e,.10,.08,(224,150,50),0,n=6);d.tube(e,(x+2.*math.cos(a),y0+.3,z+2.*math.sin(a)),.08,.16,(224,150,50),0,n=6)
        cam=V3(t,(43.8,(1.5,4.6,9.5),(0,-.2,-2),56),(45.8,(-1,3.8,8.2),(0,-.3,-3),56),(47.35,(0,12,16),(0,-2.2,-1),52));f=can(cam,t,d,w,cof=1,dig=dig);c=ctx(f);glow(c,'River bottom',180,W/2,330,t,44.3,45.8,YL);glow(c,'Solid rock',205,W/2,330,t,46.3,47.35,WH);return f,c
    u=clip((t-47.6)/2.8,0,1);h=mix(-4.4,21.5,u);dam(d,h,t,1 if u<.99 else 0);[crane_(d,t+i*2,x,z) for i,(x,z) in enumerate(((-4,1),(3,0)))]
    cam=V3(t,(47.35,(8,17,32),(0,-1,0),50),(48.8,(8,26,42),(0,4,0),50),(50.79,(9,36,54),(0,8,-4),50));f=can(cam,t,d,w,cof=1,dig=1);c=ctx(f);glow(c,'2 years',250,W/2,330,t,47.7,48.6,WH);glow(c,'of concrete',185,W/2,330,t,48.65,99,YL);return f,c
def G(t):
    d=M3();w=M3()
    if t<54.2:
        y=mix(22,-.3,S(t,51.7,53.5));slab_(d,y);w.box(-60,60,-6,mix(3.2,4.4,S(t,53.5,54.2)),mix(-56,4,S(t,52.8,53.4)),62,(80,126,148),10,.90)
        for i in range(24):
            if t<53.3:k=(t*1.1+i*.137)%1;x=-8+16*((i*.37)%1);w.box(x-.1,x+.1,3.25,3.33,34-30*k,36.4-30*k,(240,248,252),10,.8)
        for i in range(14):
            q=(t-53.45-.02*i)
            if 0<q<.7:w.ball((-9+1.4*i,4+7*q-12*q*q,6),.7*(1-q),(236,244,250),10,.8,n=6)
        cam=V3(t,(50.79,(12,16,62),(0,18,0),50),(52.4,(8,15,58),(0,16,0),50),(54.2,(5,12,52),(0,12,0),50));f=gscene(cam,t,d,w,names=('portal','pfloor','frame'));f=shk_(f,t,53.5,.5,18) if t>53.5 else f;c=ctx(f);year(c,'1935',420,t,50.95,51.7);glow(c,'1,000-ton gate',160,W/2,330,t,52.1,53.4,YL);glow(c,'SHUT',300,W/2,330,t,53.55,54.2,RE);return f,c
    u=S(t,54.4,57.2);L=mix(1.4,19,u);dam(d,22);house_(d);riv(w,-96,-1.4,L,46);riv(w,5,72,.3);rflow(w,t,14,46,.3,16)
    cam=V3(t,(54.2,(8,36,-36),(0,11,0),52),(56.2,(7,42,-46),(0,14,2),52),(57.6,(8,48,-56),(0,14,0),52));f=can(cam,t,d,w);c=ctx(f);glow(c,'It backs up',190,W/2,330,t,54.7,56.2,BL);glow(c,'Lake Mead',220,W/2,330,t,56.55,57.6,YL);return f,c
def Hh(t):
    d=M3();w=M3();cut=mix(30,.2,S(t,57.9,58.8));dam(d,22);house_(d);L=mix(19,1.4,S(t,57.8,58.7)) if t<62.4 else 1.4
    riv(w,-96,-1.4,L,46 if L>9 else 11);riv(w,5,72,.3);rflow(w,t,14,46,.3,24)
    for s_ in(1,-1):
        pip(w,d,s_);tunnel(d,w,s_,1,1,t,0)
        if t>60.3:flowp(w,[(p[0],p[1],p[2]) for p in TPS[(s_,0)][:30]],t,9,.5,.24,1.,.75)
        if t>61.2:
            P=TPS[(s_,0)]
            for z in(6.6,8.,9.4,10.8):x=np.interp(z,[p[2] for p in P],[p[0] for p in P]);flowp(w,[(x,.95,z-.8),(s_*4.6,.8,z)],t+z,2,.9,.16,1.,.4)
    if t>62.2:
        for s_ in(1,-1):tunnel(d,w,s_,1,1,t,1);flowp(w,TPS[(s_,1)],t,12,.35,.24,1.,.85)
    cam=V3(t,(57.6,(10,52,52),(0,4,0),50),(58.9,(4,54,42),(0,1,2),50),(60.4,(24,26,38),(4,1,3),50),(62.2,(13,20,32),(4,1,6),50),(63.6,(6,52,42),(0,1,1),50),(66.4,(3,56,44),(0,1,1),50));f=can(cam,t,d,w,cut=cut);c=ctx(f)
    glow(c,'Still there!',210,W/2,330,t,58.55,59.95,YL);glow(c,'Giant pipes',200,W/2,330,t,60.35,61.3,WH);glow(c,'Power plant',195,W/2,330,t,61.55,62.4,OG);glow(c,'Through the walls',140,W/2,330,t,63.05,99,BL);return f,c
CUT=[5.73,15.24,22.8,29.93,40.86,50.79,57.6]
SCN=[A,B,Cc,D_,E_,F,G,Hh]
