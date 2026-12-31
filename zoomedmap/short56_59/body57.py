exec(open('/home/claude/lib57.py').read())
PAL=addm('pa',160,None,None,.9,300,None,1.,1.05);PAB=addm('pab',200,None,None,.9,1500,PAL,1.,1.);PAZ=addm('paz',160,None,None,.95,10000,PAB,1.,1.)
SITE=(-79.0905,40.0795)
def V3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]
def D(d,cam,w=None,lights=ML,holes=(),mood={},sr=45,t=0,old=1,**k):
    e,a,f=cam;return G3.draw(['farm','mine']+['old']*old,[d],e,a,fv=f,lights=lights,holes=[HM]+([HO] if old else [])+list(holes),water=w,srange=sr,t=t,**{**mood,**k})
def wm(t,wl,old=1,x1=None):
    w=M3();fillw(w,wl,t=t,x1=x1)
    if old:fillw(w,99,OA,OB,OR,t=t)
    return w
ruler=lambda c,x,y0,y1,u,s_,q=92:(dim(c,G3.pt(x,y0,0),G3.pt(x,y1,0),u,YL),None)
def holeS(d,y=None,bit=1,p=1):
    y=top(XS)-.5 if y is None else y;h=bore(d,XS,max(y,top(XS)-.1),.16)
    if p:pipe(d,XS,y,11,.13,bit=bit)
    rig(d,XS);return h
def crowd(d,t,n=5):
    for i,x in enumerate((4.5,2.9,1.6,13,20)[:n]):d.join(man3(t,i,0,col=((226,120,40),(40,90,160),(226,120,40),(60,110,70),(40,90,160))[i],hat=(240,240,240),arm=.2+.2*math.sin(t*2+i)),x,0,-2.6-.7*(i%2),ry=0 if i<3 else math.pi)
def A(t):
    d=M3();nine(d,t);wl=(YM-.55+.62*S(t,-.6,1.5)) if t<1.7 else YM-.75+.42*S(t,4.9,6.8);h=[]
    if t>6.55:h=[holeS(d,mix(-6,top(XS)-.75,S(t,6.6,8.0)))];crowd(d,t)
    cam=V3(t,(0,(6.2,YM+1.7,6.6),(6.0,YM+.75,-1),52),(1.05,(6.6,YM+1.9,7.8),(6.2,YM+1.0,-1),52),(2.9,(4,-7.5,45),(2,-9.6,0),50),(4.2,(3,-8.5,46),(1,-10.4,0),50),(5.3,(6.6,YM+2.6,12),(5.2,YM+1.0,-1),52),(6.6,(6.8,YM+2.2,11),(5.8,YM+1.2,-1),52),(7.9,(9.4,YM+3.,8.5),(9.0,YM+2.0,-1),50),(10.32,(9.7,YM+3.,7.4),(9.2,YM+2.3,-1),50))
    f=D(d,cam,wm(t,wl),holes=h,old=t>1.2,t=t);k=1-S(t,1.0,1.9)+S(t,4.3,5.0);f[...,:3]=(f[...,:3]*(1-.22*k)).astype(np.uint8);c=ctx(f)
    if 1.3<t<4.4:dim(c,G3.pt(-3.5,0,0),G3.pt(-3.5,YM+1.2,0),S(t,1.4,2.2),YL);glow(c,'240 feet',230,W/2,1010,t,1.65,4.3,YL)
    glow(c,'9 men trapped',165,W/2,330,t,-.3,1.35,RE);glow(c,'The water is rising',135,W/2,330,t,5.3,6.6,BL);glow(c,'6 inches wide',165,W/2,330,t,8.9,10.32,YL)
    if t>8.6:p=G3.pt(XS-.16,top(XS)+.35,0);q=G3.pt(XS+.16,top(XS)+.35,0);arrow(c,(p[0]-190,p[1]),(p[0]-14,p[1]),YL,26,S(t,8.7,9.0));arrow(c,(q[0]+190,q[1]),(q[0]+14,q[1]),YL,26,S(t,8.7,9.0))
    return f,c
def cutter(d,x,t):                                          # coal cutting machine facing the wall on the left
    y=YM-1.6-1.48;d.box(x+.9,x+3.6,y+.25,y+1.05,-2.1,-.7,(214,160,40),0);d.box(x+2.6,x+3.5,y+1.05,y+1.45,-2.0,-.8,(60,60,66),0);d.box(x+.9,x+3.6,y,y+.28,-2.2,-.6,(40,40,44),0);d.tube((x+.35,y+1.0,-2.3),(x+.35,y+1.0,-.5),.5,.5,(110,110,116),0,n=14)
    for i in range(14):
        a=i*.9+t*9;z=-2.3+i*.13;d.ball((x+.35+.55*math.cos(a),y+1.0+.55*math.sin(a),z),.08,(230,200,120),0,n=6)
def B(t):
    if t<12.06:
        cam=zc(t,(10.32,-90,38.6,30,0,0),(10.85,-78.6,40.7,135,0,0),(11.45,-78.7,40.6,170,2,0),(12.06,SITE[0],SITE[1],5200,8,2));f=pm(cam,.15);c=ctx(f);usl(c,cam,.7*(1-S(t,11.2,11.6)));edge(c,cam,rings(sg('PA')),7,1-S(t,11.7,11.9),(255,214,70));x,y,_=cam(*SITE);pin(c,x,y,1.05*pop(t,10.6,.3));lay(c,'Pennsylvania',110,W/2+40,min(1500,cam(-77.6,41.2)[1]-10),t,10.75,11.7,-3);year(c,'July 2002',420,t,10.55,12.06);return f,c
    if t<19.05:
        d=M3();cutter(d,TA[0]-1.0,t);[miner(d,-11.3+i*1.35,t,i,-1,0,.3+.2*math.sin(t*4+i),q=.98) for i in range(6)];gh=0 if t<17.5 else 1
        cam=V3(t,(12.06,(-12,YM+1.,12),(-13.2,YM-1.2,-1),46),(13.4,(-13,YM+1.,13),(-14,YM-1.0,-1),46),(14.6,(-19,YM+3,33),(-20.6,YM+1,0),46),(17.4,(-19.5,YM+3,34),(-20.8,YM+1,0),46),(18.4,(-17,YM+1,13),(-17.2,YM-1.2,-1),46),(19.05,(-16.6,YM+.6,11.5),(-17.2,YM-1.3,-1),46))
        w=M3();fillw(w,99,OA,OB,OR,t=t) if gh else 0;f=D(d,cam,w if gh else None,lights=[((-13,YM+.1,.4),(2.2,1.9,1.3),9),((-8,YM+.4,.4),(1.9,1.6,1.1),8)],old=gh,t=t);c=ctx(f)
        if 13.4<t<17.6:
            al=S(t,13.7,14.1)*(1-S(t,17.3,17.5));sh=0;Q=[G3.pt(x,y,0)[:2] for x,y in((-42,YM-3.4),(-25.5,YM-3.4),(-24.2,YM-1.5),(-25.5,YM+.4),(-42,YM+.4))];path(c,Q);rgb(c,(40,120,200),.35*al);c.fill();dash(c,Q,9,al,WH)
            x,y=G3.pt(-27.4,YM-1.5,0)[:2];lay(c,'Old mine',64,max(160,x),y,t,14.1,17.45,-2);a_,b_=G3.pt(-24.2,YM+2.2,0),G3.pt(-17.,YM+2.2,0);dim(c,a_,b_,S(t,15.0,15.5),YL) if t<17.45 else 0
            glow(c,'300 feet',230,W/2,330,t,15.2,16.4,YL);lay(c,'On the map',100,W/2,1500,t,13.6,16.4,-3);cross(c,(a_[0]+b_[0])/2,a_[1],110,pop(t,16.8,.25)*(1-S(t,17.4,17.5)));glow(c,'WRONG',260,W/2,330,t,16.75,17.5,RE)
        glow(c,'Right here',220,W/2,330,t,17.75,19.0,RE);return f,c
    d=M3();cutter(d,TA[0]-1.0+1.2*S(t,20.1,21),t if t<20 else 20);u=S(t,20.0,20.35);wl=mix(YM-3.2,YM+.2,S(t,20.2,23.6)**.8);k=max(0,t-20.1)
    for i in range(9):x=-11.3+i*1.2+max(0,t-20.5-.05*i)*4.2;miner(d,min(x,XM[i]),t*1.6,i,-1 if t<20.5 else 1,0,.4,walk=1 if t>20.5 else 0,q=.98)
    h=[((OB[0]-.2,YM-1.5,TA[0]+.2,YM-1.5),1.15*u+.01,0)] if t>20 else [];w=M3();fillw(w,99,OA,OB,OR,t=t)
    if t>20:
        fillw(w,wl,t=t*2.2);d.quad((-19.4,YM-3,-2.6),(-15.4,YM-3,-2.6),(-15.4,YM+0,-2.6),(-19.4,YM+0,-2.6),(30,90,150),1,.7);r=np.random.default_rng(6)
        for i in range(90):
            q=(k*1.5+r.random())%1;v=3+7*r.random();x=-18.2+q*v*1.4;y=YM-1.5+(r.random()-.5)*1.7+q*1.2-q*q*3.4*r.random();w.ball((x,max(y,YM-3),-.2-2*r.random()),.10+.24*r.random()*(1-q*.5),(130,200,245) if i%3 else (236,248,255),5,1.,n=6)
        w.quad((-19.6,YM-2.6,-.05),(-15.2,YM-2.6,-.05),(-15.2,YM-.45,-.05),(-19.6,YM-.45,-.05),(60,140,210),5,1.)
    cam=V3(t,(19.05,(-16.6,YM+.8,11.),(-17.2,YM-1.3,-1),46),(20.2,(-16.4,YM+.8,10.5),(-16.8,YM-1.3,-1),46),(21.6,(-11,YM+2,18),(-12.4,YM-.4,-1),48),(23.7,(-3,YM+3.5,24),(-5,YM+.6,-1),48))
    f=D(d,cam,w,lights=[((-13+k*3,YM+.4,.4),(2.2,1.9,1.3),9),((-6+k*3,YM+.8,.4),(2.0,1.7,1.2),8)],holes=h,t=t);f=shk_(f,t,20.05,1.2,34);c=ctx(f);glow(c,'50 million',240,W/2,310,t,20.85,23.6,BL);lay(c,'gallons',150,W/2,480,t,21.6,23.6,-3);return f,c
def Cc(t):
    if t<26.45:                                            # plan view: two crews, one way out
        f=np.full((H,W,4),(44,38,36,255),np.uint8);c=ctx(f)
        rg=np.random.default_rng(2)
        for i in range(260):c.new_path();c.arc(rg.random()*W,rg.random()*H,2+5*rg.random(),0,7);rgb(c,(58,52,54),1);c.fill()
        def tun(L,w=120):path(c,L);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w+22);rgb(c,(150,140,130),1);c.stroke();path(c,L);c.set_line_width(w);rgb(c,(22,20,24),1);c.stroke()
        M_=[(540,1800),(540,900),(540,560)];Lf=[(540,1240),(150,1240),(150,900)];Rg=[(540,900),(930,900),(930,1300)];[tun(q) for q in(Lf,Rg,M_)];glow(c,'WAY OUT',110,540,500,t,23.7,99,GR,0)
        u=S(t,24.3,26.4);FL=[(150,900),(150,1240),(540,1240),(540,1420)];path(c,part(FL,u));c.set_line_width(112);rgb(c,(40,130,210),1);c.stroke()
        for i in range(9):s_=clip((t-24.75-.07*i)/1.4,0,1);R2=[(930,1270-46*i),(930,900),(540,900),(540,600)] if i<8 else [(930,900),(540,900),(540,600)];p=part(R2,max(.001,s_))[-1];c.new_path();c.arc(p[0]+(18 if i%2 else -18),p[1],26,0,7);rgb(c,(246,206,50),1 if s_<.98 else 0);c.fill()
        for i in range(9):s_=S(t,24.6+.05*i,26.2);x,y=mix(190+34*(i%3),330+36*(i%3),s_),mix(960+44*(i//3),1190+44*(i//3),s_);c.new_path();c.arc(x,y,24,0,7);rgb(c,(250,110,60),1);c.fill()
        a_=pop(t,24.0,.25)*(1-S(t,24.7,24.8))
        if a_>.02:
            for k in range(3):c.new_path();c.arc(230,1010,(120+90*((t*2+k/3)%1))*a_,0,7);c.set_line_width(9);rgb(c,WH,1-((t*2+k/3)%1));c.stroke()
        lay(c,'These 9',78,250,800,t,23.7,25.2,0);lay(c,'Other crew',78,860,780,t,23.7,25.4,0);lay(c,'Trapped',92,250,800,t,25.25,99,0);lay(c,'Escaped',92,860,780,t,25.5,99,0);glow(c,'9 get out',200,W/2,290,t,25.55,26.45,GR);return f,c
    d=M3();u=S(t,29.7,31.6);wl=mix(YM-.6,YM-.2,S(t,26.45,31.5))
    for i in range(9):x=mix(-1.5+i*.95,XM[i],u);miner(d,x,t*1.2,i,(1 if (i+int(t*1.5))%2 else -1) if t<29.6 else 1,1 if t>31.7 else 0,.3,walk=1 if 29.6<t<31.6 else 0)
    cam=V3(t,(26.45,(-1,YM+2.5,24),(-2.2,YM+.2,-1),48),(29.4,(1,YM+2.6,19),(1.0,YM+.6,-1),48),(31.6,(8,YM+3.0,13),(7.6,YM+1.6,-1),50),(32.82,(8.2,YM+2.8,11.5),(7.8,YM+1.6,-1),50));f=D(d,cam,wm(t,wl),lights=[((x,YM+2.,.4),(1.9,1.6,1.1),8) for x in(0,5,10)],t=t);c=ctx(f)
    if 27.6<t<29.6:
        x,y=G3.pt(-5.,YM-.2,0)[:2];cross(c,max(150,x),y,100,pop(t,28.2,.25))
    glow(c,'No way out',200,W/2,330,t,27.75,29.6,RE);glow(c,'Highest spot',185,W/2,330,t,30.35,31.9,YL)
    if 30.2<t<31.9:p=G3.pt(11.2,top(11.2)+.3,0);arrow(c,(p[0]-20,p[1]-330),(p[0],p[1]-40+14*math.sin(t*8)),YL,40,S(t,30.3,30.7))
    return f,c
def Dd(t):
    if t<36.0:
        d=M3();nine(d,t);crowd(d,t,3);cam=V3(t,(32.82,(9,3.,20),(4,1.6,-4),46),(34.6,(6,2.2,30),(2,-3.0,0),50),(36.0,(5,-6,45),(3,-10.6,0),50));f=D(d,cam,wm(t,YM-.2),t=t);c=ctx(f);glow(c,'Where are they?',150,W/2,330,t,33.7,36.0,WH)
        if t>34.4:p=G3.pt(8,YM+2,0);c.new_path();c.arc(p[0],p[1],(120+12*math.sin(t*6))*S(t,34.4,34.8),0,7);c.set_line_width(14);rgb(c,YL,1);c.stroke()
        return f,c
    if t<38.9:
        cam=zc(t,(36.0,SITE[0]+.003,SITE[1]-.001,46000,20,-6),(38.0,*SITE,90000,26,2),(38.9,*SITE,110000,28,4));f=pm(cam,.2);c=ctx(f);x,y,_=cam(*SITE);u=S(t,36.1,37.0);r=mix(420,86,u);c.save();c.translate(x,y);c.rotate(1.2*(1-u));c.new_path();c.arc(0,0,r,0,7);c.set_line_width(12);rgb(c,GR,1);c.stroke();[(path(c,[(r*.6*math.cos(a),r*.6*math.sin(a)),(r*1.35*math.cos(a),r*1.35*math.sin(a))]),c.stroke()) for a in(0,1.571,3.142,4.712)];c.restore()
        if t>37.2:pin(c,x,y,1.15*pop(t,37.2,.3))
        glow(c,'GPS',280,W/2,330,t,36.15,37.5,GR);lay(c,'One farm field',110,W/2,330,t,37.7,38.9,-3);return f,c
    y=mix(-.5,top(XS)-.75,S(t,38.9,40.3));tp=t-42.32;k=int(clip(tp/.27+1,0,9)) if tp>0 else 0;ph=(tp%.27)/.27 if 0<=tp<2.43 else 1
    d=M3();nine2=[i for i in range(9) if i!=5];[miner(d,XM[i],t,i,1 if XM[i]<XS else -1,1,.15) for i in nine2];hit=1-min(1,ph*2) if tp>0 else .5+.5*math.sin(t*9)*(t<42.2)
    if t>40.3:
        miner(d,XS-.95,t,3,1,0,.75+.35*hit,z=-.5,q=1.05);hx,hy=XS-.95+.62,bot(XS-.95)+1.42+.18*hit;d.tube((hx,hy,-.35),(hx+.12-.10*hit,hy+.42,-.35),.03,.03,(150,98,50),n=6);d.box(hx-.06,hx+.24-.1*hit,hy+.38,hy+.54,-.44,-.26,(120,124,132),0)
    h=[bore(d,XS,max(y,top(XS)-.1),.16)];pipe(d,XS,y,11,.13,rot=t*9 if t<40.3 else 0);rig(d,XS);crowd(d,t)
    cam=V3(t,(38.9,(8,-7,40),(6,-10.4,0),50),(40.2,(8.4,-10,38),(7.6,-12.5,0),50),(41.0,(9,YM+3,9.5),(8.8,YM+2.3,-1),50),(44.8,(9.1,YM+3.1,7.8),(8.9,YM+2.4,-1),50),(46.04,(9.1,YM+3.1,8.2),(8.9,YM+2.4,-1),50));f=D(d,cam,wm(t,YM-.2),holes=h,t=t);c=ctx(f)
    if t<40.3:p=G3.pt(XS,y,0);lay(c,f'{int(-y/ -YM*-1*240*1.07) if 0 else int(clip(y/(top(XS)-.75),0,1)*240)} feet',110,p[0]-260,p[1],t,39.0,40.3,-3)
    if 0<=tp<2.43:
        p=G3.pt(XS-.1,bot(XS-.95)+1.85,0);[(c.new_path(),c.arc(p[0],p[1],(40+260*ph)*(1-.25*j),0,7),c.set_line_width(12*(1-ph)+1),rgb(c,YL if j else WH,1-ph),c.stroke()) for j in range(2)]
    if t>42.32:q=1+.25*(1-ph);glow(c,str(max(1,k)),int(300*q),W/2,330,t,42.2,44.86,YL)
    glow(c,'Tap. Tap. Tap.',170,W/2,330,t,41.2,42.3,WH);glow(c,'9 taps!',290,W/2,330,t,44.86,46.04,GR);return f,c
def E_(t):
    wl=YM-.2-.25*S(t,47.8,50.5)+.60*S(t,51.2,57.8)
    d=M3();h=[holeS(d,top(XS)-.6,1)];a=S(t,53,54);rp=t>55.2
    for i,x in enumerate(XM):miner(d,x+.03*math.sin(t*1.3+i*2),t,i,-1 if i%4 else 1,1,.15+(.35+.1*math.sin(t*9+i) if i in(2,6) and 52.5<t<55.2 else 0),q=1.02)
    if 52.4<t<55.3:
        for i in(2,6):
            f_=-1 if i%4 else 1;x=XM[i]+f_*.50;z=-1.1-.55*(i%3);y=bot(XM[i])+.86;d.quad((x-.17,y,z+.17),(x+.17,y+.02,z+.17),(x+.17,y+.10,z-.15),(x-.17,y+.08,z-.15),(252,248,234),2,.95)
            for k in range(4):d.box(x-.12,x-.12+.24*clip((t-52.9)*1.3-k*.7,0,1),y+.035+k*.018,y+.04+k*.018,z+.10-k*.07,z+.115-k*.07,(50,60,110),0)
            wx=x-.10+.20*((t*1.3)%1);d.tube((wx,y+.06,z+.05),(wx+.05,y+.24,z+.10),.012,.012,(230,170,50),n=6)
    if rp:
        for i in range(8):
            u=S(t,55.4+.2*i,55.7+.2*i);a_=np.array([XM[i],bot(XM[i])+.95,-1.1-.55*(i%3)]);b_=np.array([XM[i+1],bot(XM[i+1])+.95,-1.1-.55*((i+1)%3)]);pr=a_
            for k in range(1,7):q=a_+(b_-a_)*min(k/6,u);q=q-[0,.22*math.sin(math.pi*k/6),0];d.tube(pr,q,.035,.035,(240,120,40),0,n=6);pr=q
    cam=V3(t,(46.04,(8,-7,42),(6,-10.8,0),50),(47.4,(8.2,-9,40),(6.8,-12,0),50),(48.8,(8,YM+3,13.5),(7.4,YM+1.6,-1),50),(52.3,(7.6,YM+2.8,11.5),(7.2,YM+1.7,-1),50),(53.3,(5.0,YM+1.75,2.6),(4.95,YM+.95,-2),50),(55.1,(5.05,YM+1.7,2.2),(5.0,YM+.92,-2),50),(56.6,(8,YM+3,10.5),(7.6,YM+1.7,-1),52),(58.39,(8.2,YM+3,11.5),(7.8,YM+1.7,-1),52));f=D(d,cam,wm(t,wl),holes=h,t=t);c=ctx(f)
    if t<52.0:
        al=S(t,46.2,46.6)*(1-S(t,51.6,52.0))
        for k in range(8):
            q=(t*.55+k/8)%1;y=mix(3,top(XS)-.6,q);p=G3.pt(XS,y,0);c.new_path();c.arc(p[0],p[1],15,0,7);rgb(c,OG,al*.95);c.fill()
        if t>48.0:
            for k in range(4):q=(t*.7+k/4)%1;x=XS-.5-q*7;p=G3.pt(x,(top(x)+bot(x))/2+.5,0);z=G3.pt(x-.9,(top(x-.9)+bot(x-.9))/2+.5,0);arrow(c,p[:2],z[:2],OG,24,1) if al*math.sin(math.pi*q)>.25 else 0
    glow(c,'Warm air',220,W/2,330,t,46.5,49.6,OG);glow(c,'Still rising',210,W/2,330,t,51.3,52.5,BL);glow(c,'Goodbye notes',165,W/2,330,t,53.4,55.2,WH);glow(c,'Tied together',170,W/2,330,t,55.8,58.39,YL);return f,c
def bigh(d,t,y,rot=0,brk=0):
    pipe(d,XL,y if not brk else y+1.2,12,.34,rot=rot,bit=not brk);rig(d,XL-0,big=1) if 0 else None
    for a in(-.6,.6):[d.tube((XL+a,0,z),(XL+a*.8,12,z),.09,.08,(50,90,170),n=6) for z in(-1.6,-.2)]
    for k in range(9):yy=k*1.3;d.tube((XL-.6,yy,-.2),(XL+.6,yy+1.3,-.2),.04,.04,(50,90,170),n=5);d.tube((XL+.6,yy,-.2),(XL-.6,yy+1.3,-.2),.04,.04,(50,90,170),n=5)
    d.box(XL-.8,XL+.8,12,12.4,-1.7,-.1,(60,60,66),0);d.box(XL-7.5,XL-1.2,.8,1.3,-2.2,-.2,(60,110,180),0);d.box(XL-8,XL-5.8,1.3,3.,-2.15,-.25,(230,230,226),0);[d.tube((XL-a,.55,-.25),(XL-a,.55,-.05),.55,.55,(26,26,28),n=14) for a in(2.,3.2,6.9)]
    if brk:                                               # broken bit stuck at the bottom
        d.tube((XL-.1,y+.05,-.45),(XL+.12,y+.75,-.45),.34,.34,(176,180,188),0,n=12);d.tube((XL-.1,y-.25,-.45),(XL-.1,y+.05,-.45),.34,.58,(220,170,60),0,n=12)
def F(t):
    y=mix(-.2,-10.,S(t,58.6,64.6));br=t>64.66;up=S(t,66.4,67.75);d=M3();nine(d,t);h=[holeS(d,top(XS)-.6,1,1) if 0 else bore(d,XS,top(XS)-.1,.16),bore(d,XL,min(y,-.2),.60)];pipe(d,XS,top(XS)-.6,1.2,.13);crowd(d,t)
    if not br:bigh(d,t,y,t*7)
    else:
        bigh(d,t,-10.,0,1) if t<66.3 else bigh(d,t,-10+9.6*up,0,0)
        r=np.random.default_rng(3);k=t-64.66
        for i in range(24):
            if k<1.2:a=r.random()*6.28;v=2+4*r.random();d.ball((XL+math.cos(a)*v*k*.35,-10+max(-.2,math.sin(a)*v*k*.5-3*k*k),-.2+.3*r.random()),.05+.09*r.random(),(230,200,90),2,1.2,n=5)
    cam=V3(t,(58.39,(9,1.5,26),(6,.6,-1),50),(60.6,(8,-1.5,20),(6,-2.8,0),50),(63.2,(7.4,-5,19),(6.3,-6.6,0),50),(64.7,(7,-8.6,11),(6.3,-9.4,0),50),(66.2,(6.8,-8.4,10),(6.3,-9.2,0),50),(67.8,(7.4,-4,24),(6.2,-5.5,0),50));f=D(d,cam,wm(t,YM+.10),holes=h,mood=NT,lights=ML+[((XL+3,8,5),(2.6,2.4,1.9),26),((XL-3,3,4),(1.6,1.5,1.2),16),((XL,y+1.5,1.5),(1.3,1.1,.8),8)],t=t)
    if br:f=shk_(f,t,64.66,.8,34)
    c=ctx(f);glow(c,'Big enough for a man',122,W/2,330,t,61.5,63.1,WH);glow(c,'100 feet',220,W/2,330,t,63.4,64.6,YL);glow(c,'SNAP!',300,W/2,330,t,64.66,65.6,RE)
    if 65.7<t<67.8:
        q=pop(t,65.7,.25);c.save();c.translate(W/2,520);c.scale(q,q);c.new_path();c.arc(0,0,150,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(0,0,150,0,7);c.set_line_width(16);rgb(c,(40,44,56),1);c.stroke()
        for w_,l,sp in((14,78,.9),(9,118,10.8)):a=(t-65.7)*sp-1.57;path(c,[(0,0),(l*math.cos(a),l*math.sin(a))]);c.set_line_width(w_);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(214,44,40) if w_<10 else (40,44,56),1);c.stroke()
        c.restore()
    return f,c
def G(t):
    if t<72.7:
        y=mix(-10,top(XL)-.4,S(t,67.9,69.9));d=M3();nine(d,t);b=t>70.2;h=[bore(d,XS,top(XS)-.1,.16),bore(d,XL,max(top(XL)-.1,y if not b else top(XL)-.1),.60)];pipe(d,XS,top(XS)-.6,1.2,.13);crowd(d,t);bigh(d,t,y if not b else 1.5,t*8 if not b else 0)
        if b:cy=mix(-1,bot(XL)+.12,S(t,70.3,72.5));cage(d,XL,cy);cable(d,XL,cy+2.8,12)
        cam=V3(t,(67.8,(8,-9,38),(6.4,-11.6,0),50),(69.4,(7.4,-16,20),(6.3,-18.5,0),50),(70.1,(7.2,-18.5,14),(6.4,-20.6,0),50),(71.0,(7.4,-9,24),(6.3,-10.2,0),50),(72.0,(6.6,-15,12),(6.3,-16.4,0),50),(72.7,(6.8,YM+3,11),(6.4,YM+2,0),50));f=D(d,cam,wm(t,YM-.05),holes=h,mood=NT,lights=ML+[((XL+3,8,5),(2.6,2.4,1.9),26),((XL,y+1.,1.5),(1.6,1.3,.9),9),((XL,-9,3),(.9,.85,.7),15)],t=t);f=shk_(f,t,69.92,.6,24);c=ctx(f)
        glow(c,'Breakthrough!',180,W/2,330,t,69.6,70.6,GR);glow(c,'22 inches wide',160,W/2,330,t,71.85,72.75,YL);return f,c
    if t<76.0:
        n=int(clip((t-72.85)/.235,0,9));d=M3();[miner(d,XM[i],t,i,-1 if i%4 else 1,1,.15) for i in range(n,9)];h=[bore(d,XS,top(XS)-.1,.16),bore(d,XL,top(XL)-.1,.60)];pipe(d,XS,top(XS)-.6,1.2,.13);crowd(d,t);bigh(d,t,3.5,0)
        q=((t-72.85)/.47)%1 if t<74.9 else S(t,74.7,75.75);cy=mix(bot(XL)+.1,1.,S(q,0,1));cage(d,XL,cy,1+n%3,t);cable(d,XL,cy+2.8,12);cam=V3(t,(72.7,(7.4,-9,41),(5.4,-10.4,0),50),(74.7,(7.4,-7,39),(5.6,-9.4,0),50),(76.0,(7.0,-1,26),(5.8,-1.5,0),50));f=D(d,cam,wm(t,YM-.15),holes=h,mood=NT,lights=ML+[((XL+3,8,5),(2.6,2.4,1.9),26),((XL,cy+1.5,2),(2.0,1.7,1.2),9),((XL,-9,3),(.9,.85,.7),15)],t=t);c=ctx(f);glow(c,str(max(1,n)),330,W/2,330,t,72.9,76.0,GR);return f,c
    dw=S(t,76.0,78.);d=M3();crowd(d,t,0);h=[bore(d,XS,top(XS)-.1,.16),bore(d,XL,top(XL)-.1,.60)];pipe(d,XS,top(XS)-.6,1.2,.13);cage(d,XL,.1)
    for i in range(9):
        x=.2-i*.80;d.join(man3(t,i,0,col=((40,74,130),(60,90,70),(120,70,50))[i%3],hat=(246,206,50),arm=.2,up=S(t,77.1+.13*((i*5)%9),77.4+.13*((i*5)%9))*(.82+.18*math.sin(t*(4.2+.5*(i%4))+i*2)),lamp=1,leg=(40,44,58)),x,0+(.18*abs(math.sin(t*(4.4+.4*(i%4))+i*1.7)) if t>77.1+.13*((i*5)%9) else 0),-2.2-1.3*(i%2),ry=-.9,q=1.12)
    cam=V3(t,(75.2,(-2.2,2.5,12.5),(-3,1.7,-4),50),(80.2,(-2.8,2.4,11.7),(-3.1,1.9,-4),50));m={k:tuple(mix(a,b,dw) for a,b in zip(NT[k],v)) for k,v in dict(sun=(.7,.35,.6),sunc=(1.9,1.35,.85),amb=(.42,.42,.52),ambg=(.18,.15,.14)).items()};m['bg']=tuple(tuple(mix(a,b,dw) for a,b in zip(p,q)) for p,q in zip(NT['bg'],((84,130,200),(255,196,130))))
    f=D(d,cam,None,holes=h,mood=m,lights=[((XL+3,8,5),(2.2*(1-dw),2*(1-dw),1.6*(1-dw)),26)],t=t);c=ctx(f);glow(c,'77 hours',240,W/2,330,t,76.0,76.72,YL);glow(c,'All 9',300,W/2,330,t,76.75,77.65,WH);glow(c,'ALIVE',330,W/2,330,t,77.68,99,GR);return f,c
CUT=[10.32,23.7,32.82,46.04,58.39,67.8]
SCN=[A,B,Cc,Dd,E_,F,G]
