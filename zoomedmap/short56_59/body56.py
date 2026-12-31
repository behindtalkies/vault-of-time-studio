exec(open('/home/claude/lib56.py').read())
WLB=addm('wlb',160,None,None,.9,1500,None,1.,1.05);WLA=addm('wla',220,None,None,.9,9000,WLB,1.,1.05)
B1,B2,B3=(-118.3590,34.0983),(-118.3757,34.0560),(-118.3762,34.0668)
FH=(0,0,0,0)
def D3(d,eye,at,fv,bank='bank',lights=(),holes=(),mood=SUN,sr=40,t=0,city='city',**k):k.setdefault('fh',FH);return G3.draw([city]*bool(city)+[bank]*bool(bank),[d],eye,at,fv=fv,lights=lights,holes=holes,srange=sr,t=t,**{**mood,**k})
def shade(c,k=.55,h=620):
    g=C.LinearGradient(0,0,0,h);g.add_color_stop_rgba(0,.02,.03,.05,k);g.add_color_stop_rgba(.7,.02,.03,.05,k*.8);g.add_color_stop_rgba(1,.02,.03,.05,0);c.set_source(g);c.rectangle(0,0,W,h);c.fill()
def V3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]        # camera path: (time, eye, look at, angle)
VL=[((12.2,3.1,-2.6),(1.25,1.15,1.0),7.5),((15.4,3.1,-3.6),(1.25,1.15,1.0),7.5),((8,3.2,-4),(.9,.8,.65),6)]
def A(t):
    d=M3();op=S(t,2.0,3.5);d.join(boxesm(int(36*S(t,5.6,8.2)) if t>1.95 else 30))
    if t<1.95:
        h=tset(d,XD+RD*.9,XV+.62,1);floorh(d);gang(d,XV-.05,t,walk=0,arm=1.2,y=YT-RT+.3+2.6*S(t,-.3,2.0),z=-.75);gang(d,XV-2.4-.9*t,t,1,1,-1,.35,cart=0);gang(d,XV-4.6-.9*t,t,2,1,-1,.35);gang(d,15.2,t,walk=0,arm=.8+.3*math.sin(t*7),y=.04,z=-3.4,q=1.05);cash(d,14.2,-3.2,18,seed=1)
        cam=V3(t,(0,(11.4,-2.3,13.4),(12.2,-2.7,0),50),(1.95,(12.6,-1.2,10.2),(13.2,-1.3,0),50));f_=D3(d,*cam,lights=VL[:2]+tl([XV-2,XV-7])+[((XV,-2.,1.),(2.2,1.6,.9),6)],holes=h,fh=HOLE);c=ctx(f_);shade(c,.35);glow(c,'Robbed from below',150,W/2,330,t,-.3,1.95,RE);return f_,c
    if t<8.8:
        e,a,f=V3(t,(1.95,(12.6,1.9,6.2),(13.4,1.95,-.7),46),(3.4,(13.2,2.2,3.6),(13.5,1.4,-2.2),50),(4.5,(13.5,2.75,.95),(13.5,.3,-2.3),58),(8.8,(13.35,2.7,.45),(13.5,.35,-2.4),62))
        if t<4.6:vdoor(d,op)
        floorh(d);L=VL+[((13.5,2.6,2.6),(.9,.88,.8),7),((13.5,-1.6,-1.4),(1.6,1.05,.55),3.2)];f_=D3(d,e,a,f,lights=L,sr=14,sat=(13.5,0,-2),sun=(.25,.7,.9),amb=(.34,.36,.42),fh=HOLE);c=ctx(f_);shade(c,.62*S(t,4.2,4.5))
        glow(c,'1986',300,W/2,330,t,2.0,3.3,WH);glow(c,'Hole in the floor',150,W/2,330,t,4.3,5.6,RE);glow(c,'$2.5 million',185,W/2,300,t,5.84,8.2,YL);lay(c,'gone',150,W/2,470,t,7.6,8.75,-3)
        return f_,c
    if t<10.45:
        u=S(t,8.8,10.45);e=(13.5,2.6-2.35*u**1.4,-1.30);floorh(d);f_=D3(d,e,(13.5,-3,-1.5),60,lights=VL+[((13.5,-1.6,-1.4),(1.6,1.05,.55),3.2)],sr=14,sat=(13.5,0,-2),sun=(.25,.9,.6),fh=HOLE,near=.05);f_[...,:3]=(f_[...,:3]*(1-S(t,10.1,10.45))).astype(np.uint8);c=ctx(f_);glow(c,'Who?',300,W/2,330,t,8.95,10.4,RE);return f_,c
    e,a,f=V3(t,(10.45,(14,-1,20),(12.5,-1.2,0),44),(11.85,(11,-1.4,27),(8,-2.6,0),46));f_=D3(d,e,a,f,lights=VL);c=ctx(f_);glow(c,'How?',300,W/2,1290,t,10.55,11.8,WH);return f_,c
def B(t):
    if t<17.59:
        d=M3();d.join(boxesm(36));floorh(d);u=S(t,12.7,15.1);xa=XV+.5-(XV+.5-XD-RD*.9)*u;h=tset(d,xa,XV+.62,1,t>14.4);xm=XV-(XV-XD-3)*S(t,12.9,16.2);y=mix(.05,YT-RT+.10,S(t,11.95,12.75));gang(d,xm if t>12.75 else XV,t,walk=t>12.75,face=-1,col=PO,hat=(24,32,70),y=y,arm=.8)
        L=VL[:2]+[((xm-1.6,YT+.2,-.2),(3.4,3.1,2.3),8.5),((xm+3,YT+.5,-.3),(1.2,.9,.5),8),((XD,YT-.4,-3),(1.7,1.7,1.5),9)]
        e,a,f=V3(t,(11.85,(14.5,-1.5,17),(13.2,-2.8,0),44),(13.0,(13.6,-3.9,14),(12.2,-4.9,0),44),(14.9,(6,-2.5,30),(-3,-5.2,0),44),(16.2,(-12,-4.6,15),(-17.5,-6.2,0),46),(17.59,(-17.5,-5.8,8.4),(-18.9,-6.4,-2),50))
        f_=D3(d,e,a,f,lights=L,holes=h);c=ctx(f_)
        if 14.0<t<15.7:p,q=G3.pt(XD+RD,YT+2.0,0),G3.pt(XV,YT+2.0,0);dim(c,p,q,S(t,14.1,14.6),YL)
        glow(c,'100 feet',250,W/2,330,t,14.15,15.4,YL);glow(c,'Storm drains',170,W/2,330,t,16.4,17.59,WH);return f_,c
    if t<20.35:
        cam=zc(t,(17.59,-118.36,34.075,9500,10,-4),(20.35,-118.362,34.076,13500,22,3));f=pm(cam,.2,.28);c=ctx(f);r=np.random.default_rng(5)
        def tree(x,y,an,ln,dp,t0):
            L_=[(x,y)];a_=an
            for i in range(9):a_+=r.normal(0,.10);x+=ln/9*math.cos(a_);y+=ln/9*math.sin(a_)*.83;L_.append((x,y))
            gline(c,part(P(cam,L_),S(t,t0,t0+.45)),BL,(13,8,5,3)[dp],.85)
            if dp<3:
                for i in((1,3,5,7,8) if dp<1 else (2,5,7)):tree(*L_[i],an+(1 if i%2 else -1)*(.75+.5*r.random()),ln*(.50+.16*r.random()),dp+1,t0+.05*i+.10)
        for x,y,a_ in((-118.405,34.045,1.35),(-118.385,34.050,1.7),(-118.355,34.043,1.5),(-118.335,34.052,1.75),(-118.372,34.080,1.3),(-118.345,34.085,1.9)):tree(x,y,a_,.050,0,17.6+.08*r.random())
        glow(c,'Miles and miles',160,W/2,330,t,18.85,20.35,BL);lay(c,'Los Angeles',90,W/2,1560,t,17.7,20.3,-3);return f,c
    m,L=ride(t-20.35,2,0,5.4,-22,4.8);e=(XD+.25*math.sin(t*.8),YT-.15+.02*math.sin(t*9),1.6);f_=G3.draw([],[m],e,(XD,YT-1.15,-7),fv=72,lights=L,srange=20,fog=(14,46),**DARK);c=ctx(f_);glow(c,'Big enough to ride in',122,W/2,330,t,20.5,22.5,WH);glow(c,'On ATVs',230,W/2,330,t,23.95,25.2,RE);return f_,c
def Cc(t):
    d=M3()
    if t<30.4:
        u=S(t,25.0,30.6);x1=mix(-12.5,7.5,u);h=tset(d,XD+RD*.9,x1,0);gang(d,x1-.95,t,walk=0,arm=.9+.5*math.sin(t*9));gang(d,x1-2.1,t,walk=0,arm=.4+.4*math.sin(t*8+2),z=-.75)
        s_=(t-25.2)*2.6
        for i in range(3):
            q=((s_+i*7.3)%22)/22;f_=-1 if q<.5 else 1;x=mix(x1-3.2,XD+2.4,q*2) if q<.5 else mix(XD+2.4,x1-3.2,q*2-1);gang(d,x,t,i,1,f_,.35,cart=1,load=1 if q<.5 else 0,z=-.45 if q<.5 else -.85)
        r=np.random.default_rng(int(t*15));[d.ball((x1-.2+.3*r.random(),YT-.7+1.2*r.random(),-.3*r.random()),.05+.05*r.random(),(120,84,54),0,n=5) for _ in range(9)]
        for i,cc in enumerate(((200,44,40),(40,90,190),(240,190,50))):d.join(car3(cc),((t-25)*7+i*17)%70-42,.02,-16.2);d.join(car3(((90,150,90),(230,230,230),(120,60,150))[i]),40-((t-25)*8+i*19)%76,.02,-20.6,ry=math.pi)
        L=tl([x1-1.6,x1-7,x1-13]);e,a,f=V3(t,(25.2,(-7,-4.2,9),(-13.2,-6.1,0),46),(28.6,(1.5,-3.2,14),(-3.4,-5.6,0),46),(30.4,(9,5,30),(0,-.8,0),48))
        f_=D3(d,e,a,f,'bank',L,h);c=ctx(f_);v=int(1500*S(t,26.6,28.3));glow(c,f'{v:,}',290,W/2,300,t,26.6,28.95,YL);lay(c,'wheelbarrows of dirt',94,W/2,470,t,26.9,28.95,-3);lay(c,'The street',120,W/2,300,t,29.3,30.4,-3);return f_,c
    s_=.35+.65*S(t,30.4,32.0);br=S(t,33.62,33.8);h=tset(d,XD+RD*.9,XV+.62,s_ if br<1 else 1);d.join(boxesm(0))
    gang(d,XV-.1,t,walk=0,arm=.6,up=(.80+.20*math.sin(t*12)) if t<33.62 else .75-.6*S(t,33.9,34.6),y=YT-RT+.10+max(0,(s_-.35))*5.75,kneel=0);gang(d,XV-1.5,t,walk=0,arm=.5)
    if br>0:floorh(d)
    if t>33.62:
        r=np.random.default_rng(3);k=t-33.62
        for i in range(34):a=r.random()*6.28;v=1.4+2.8*r.random();w=3.5+4*r.random();y=max(.06,.1+w*k-9*k*k);d.ball((XV+math.cos(a)*v*min(k,.7),y,-1.5+math.sin(a)*v*min(k,.7)),.05+.10*r.random(),(150,146,140),4,.5,n=6)
    e,a,f=V3(t,(30.4,(11,-2.2,16),(12.6,-3.4,0),44),(32.0,(13.2,-.9,8.4),(13.4,-1.2,0),44),(33.4,(13.3,-.3,6.6),(13.5,-.45,0),44),(34.87,(13.3,1.6,9.),(13.5,.6,-1),48))
    L=VL[:2]+[((XV-.5,YT+1.0+6.4*(s_-.35),.5),(2.2,1.6,.9),7)];f_=D3(d,e,a,f,'bank',L,h);f_=shk_(f_,t,33.62,.7,30);c=ctx(f_)
    if 32.0<t<33.6:p,q=G3.pt(XV+1.5,.02,0),G3.pt(XV+1.5,-.46,0);dim(c,p,q,S(t,32.1,32.4),YL)
    shade(c,.5*S(t,31.0,31.3)*(1-S(t,33.6,33.8)));lay(c,'Vault floor',110,W/2,300,t,31.2,32.15,-3);glow(c,'18 inches',230,W/2,330,t,32.22,33.6,YL);return f_,c
def Dd(t):
    if t<41.0:
        d=M3();k=int(36*S(t,38.4,40.6));d.join(boxesm(k));floorh(d);n=int(18*(1-S(t,36.4,38.2)));cash(d,14.9,-5.2,n,seed=1);cash(d,11.1,-5.6,max(0,n-4),seed=2)
        if t<38.3:gang(d,14.4+.2*math.sin(t*3),t,walk=0,arm=.6+.4*math.sin(t*6),y=.04,z=-5.0,q=1.);gang(d,12.3-.2*math.sin(t*2.4),t,walk=0,face=-1,arm=.6+.4*math.sin(t*5+1),y=.04,z=-5.3,q=1.)
        else:d.join(man3(t,0,0,col=GA,hat=(22,22,26),arm=1.+.3*math.sin(t*8)),15.0,.04,-6.1,ry=math.pi/2);d.join(man3(t,0,0,col=GA,hat=(22,22,26),arm=1.+.3*math.sin(t*7+2)),12.2,.04,-6.1,ry=math.pi/2)
        e,a,f=V3(t,(34.87,(13.6,2.9,1.6),(13.5,.6,-4),62),(38.2,(13.2,2.2,.5),(13.6,.9,-5),60),(41.0,(13.9,2.2,-.9),(13.9,1.7,-7),62));f_=D3(d,e,a,f,'bank',VL,sr=14,fh=HOLE,sat=(13.5,0,-2),sun=(.25,.7,.9),sunc=(.35,.33,.3),amb=(.20,.22,.28));c=ctx(f_);shade(c,.5)
        glow(c,'$172,000',250,W/2,310,t,35.95,38.2,GR);lay(c,'in cash',120,W/2,470,t,37.6,38.2,-3);glow(c,f'{k} boxes',240,W/2,310,t,38.75,40.95,YL);return f_,c
    if t<42.5:
        d=M3();d.join(boxesm(36));d.box(12.70,14.30,.30,2.30,-6.42,-6.34,(150,104,44),4,.5);d.box(12.78,14.22,.38,2.22,-6.36,-6.3,(214,166,84),4,.5);[d.ball((x_,y_,-6.32),.075,(236,192,104),0,n=8) for x_ in np.linspace(12.74,14.26,9) for y_ in(.34,2.26)];[d.ball((x_,y_,-6.32),.075,(236,192,104),0,n=8) for x_ in(12.74,14.26) for y_ in np.linspace(.55,2.05,8)];d.box(12.9,14.1,.5,2.1,-6.32,-6.28,(246,240,226),0)
        f_=D3(d,(13.7+.2*(t-41),1.5,-2.9),(13.5,1.35,-6.3),50,'bank',VL,sr=14,fh=HOLE,sat=(13.5,0,-2),sunc=(.3,.3,.3),amb=(.24,.26,.32));c=ctx(f_)
        q=lambda x,y:G3.pt(12.9+1.2*x,.5+1.6*y,-6.27)[:2];bl=lambda L_,cc,al=1:(path(c,[q(*p) for p in L_],True),rgb(c,cc,al),c.fill())
        bl([(0,0),(1,0),(1,1),(0,1)],(240,230,206))                      # our own plain line sketch of a girl
        def ln(P_,w_=13):
            Q_=[q(*p_) for p_ in P_];c.new_path();c.move_to(*Q_[0])
            for a_ in range(1,len(Q_)-1):m_=((Q_[a_][0]+Q_[a_+1][0])/2,(Q_[a_][1]+Q_[a_+1][1])/2) if a_<len(Q_)-2 else Q_[a_+1];z_=Q_[a_];y_=c.get_current_point();c.curve_to(y_[0]+(z_[0]-y_[0])*.67,y_[1]+(z_[1]-y_[1])*.67,m_[0]+(z_[0]-m_[0])*.67,m_[1]+(z_[1]-m_[1])*.67,*m_)
            c.set_line_width(w_);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(44,40,44),1);c.stroke()
        ln([(.33,.66),(.33,.50),(.40,.41),(.50,.36),(.60,.41),(.67,.50),(.67,.66)]);ln([(.27,.38),(.24,.60),(.30,.82),(.50,.90),(.70,.82),(.77,.60),(.73,.38)]);ln([(.33,.66),(.44,.74),(.60,.75),(.67,.65)]);ln([(.27,.38),(.33,.35),(.35,.42)]);ln([(.73,.38),(.67,.35),(.65,.42)])
        ln([(.39,.605),(.43,.63),(.47,.605)],10);ln([(.54,.605),(.58,.63),(.62,.605)],10);ln([(.51,.58),(.525,.51),(.49,.50)],9);ln([(.45,.445),(.505,.425),(.56,.445)],10)
        [(c.new_path(),c.arc(*q(x_,.575),11,0,7),rgb(c,(44,40,44),1),c.fill()) for x_ in(.43,.58)]
        ln([(.45,.38),(.45,.31),(.30,.25),(.16,.20),(.12,.05)]);ln([(.55,.38),(.55,.31),(.70,.25),(.84,.20),(.88,.05)]);ln([(.38,.27),(.50,.17),(.62,.27)],10)
        shade(c,.5)
        glow(c,'A Matisse',220,W/2,330,t,41.3,42.5,WH);return f_,c
    m,L=ride(t-42.5,2,1,8.,-3.8,3.6);f_=G3.draw([],[m],(XD-.2,YT-.1,1.2),(XD,YT-1.0,-9),fv=66,lights=L,srange=20,fog=(16,48),**DARK);c=ctx(f_);return f_,c
def pins(c,cam,L,t):
    for p,s_,a in L:
        x,y,_=cam(*p);q=pop(t,a,.3)
        if q>.02:pin(c,x,y,1.05*q);lay(c,s_,84,clip(x,250,830),y+66,t,a+.1,999,-3)
def alarm(t):return .5+.5*math.sin(t*13)
def E_(t):
    if t<47.6:
        cam=zc(t,(44.64,B1[0],B1[1]-.004,26000,10,-3),(45.6,B1[0]-.002,B1[1]-.009,17000,12,0),(47.6,-118.3675,34.0765,13500,12,2));f=pm(cam,.2);c=ctx(f);pins(c,cam,[(B1,'June 1986',44.7),(B2,'August 1987',46.55)],t);glow(c,'1 year later',190,W/2,330,t,44.85,46.5,WH);glow(c,'Again',260,W/2,330,t,46.55,47.6,RE);return f,c
    if t<54.7:
        d=M3();d.join(boxesm(3));floorh(d);u=S(t,47.6,48.7);h=tset(d,XD+RD*.9,XV+.62,1);cash(d,14.9,-5.2,14,seed=1);al=t>49.35;R_=alarm(t) if al else 0
        run=S(t,50.6,51.4);xs=XV-(t-51.0)*8.0
        for i in(0,1,2):
            x=xs+i*1.7
            if t<50.75:gang(d,XV-1.1+i*1.4,t,i,0,1,.8+.3*math.sin(t*6+i),y=.04,z=-3.2-i*.5,q=1.)
            elif x<XV+.2:gang(d,x,t*2.3,i,1.65,-1,.9,z=-.5-.12*i,lean=.24) if x>XD+1.5 else 0
            else:gang(d,XV,t,i,0,-1,.5,y=mix(0,YT-RT+.1,clip((t-50.75-i*.28)/.35,0,1)),z=-.6)
        L=[((12.2,3.1,-2.6),(1.2+2.6*R_,1.1*(1-.7*R_),1.*(1-.8*R_)),8.5),((15.4,3.1,-3.6),(1.2+2.6*R_,1.1*(1-.7*R_),1.*(1-.8*R_)),8.5)]+tl([-12,-4,5],.8)+[((XD,YT-.4,-3),(1.7,1.7,1.5),9)]
        d.ball((14,3.45,-.7),.22,(255,60,40) if R_>.5 else (120,30,24),2,1.8 if R_>.5 else .6)
        e,a,f=V3(t,(47.6,(3,-2.6,34),(-1,-4.0,0),46),(49.2,(12.5,.8,14),(13.2,-.2,-1),48),(50.8,(12.8,-.4,12),(12.9,-2.0,-1),50),(52.0,(8.2,-4.6,9),(6.4,-5.7,0),46),(53.6,(-4.4,-4.6,9),(-6.4,-5.8,0),46),(54.7,(-12.6,-4.6,9.5),(-14.6,-5.9,0),46));f_=D3(d,e,a,f,'bank2',L,h);c=ctx(f_)
        lay(c,'Another tunnel',130,W/2,300,t,47.75,49.2,-3);glow(c,'Interrupted!',200,W/2,330,t,50.0,52.2,RE);glow(c,'Less than $100,000',140,W/2,330,t,52.85,54.7,YL);return f_,c
    if t<56.5:
        d=M3();d.join(boxesm(3));floorh(d);cash(d,14.7,-3.6,18,seed=1);cash(d,11.6,-3.9,12,seed=2);cash(d,12.7,-5.4,18,seed=3);R_=alarm(t);f_=D3(d,(13.6+.15*(t-54.7),2.5,.9),(13.5,.4,-3.4),58,'bank2',[((13.5,3.2,-2.6),(1.1+2.4*R_,1.0-.6*R_,.9-.6*R_),9)],sr=14,fh=HOLE,sat=(13.5,0,-2),sunc=(.25,.25,.25),amb=(.18,.19,.24));c=ctx(f_);glow(c,'Left behind',200,W/2,330,t,55.1,56.5,GR);return f_,c
    m,L=ride(0,3,0,0,0,5.5,stop=-4.4,riders=0);f_=G3.draw([],[m],(XD+.5-.25*(t-56.5),YT-.05,1.5),(XD,YT-1.2,-6),fv=62,lights=L,srange=20,fog=(14,46),**DARK);c=ctx(f_);glow(c,'Even the ATVs',165,W/2,330,t,57.1,58.9,WH);return f_,c
def F(t):
    if t<63.8:
        cam=zc(t,(58.9,-118.3700,34.0790,13500,10,2),(61.2,-118.3745,34.0640,25000,14,0),(63.8,-118.3755,34.0640,30000,16,-2));f=pm(cam,.2);c=ctx(f);pins(c,cam,[(B2,'Bank 2',0)],t);x,y,_=cam(*B3);q=pop(t,60.0,.3)
        if q>.02:c.new_path();c.arc(x,y-10,(95+12*math.sin(t*6))*q,0,7);c.set_line_width(15);rgb(c,RE,.95);c.stroke()
        if t<62.5:glow(c,'One more tunnel',150,W/2,330,t,59.9,61.5,RE)
        if t>61.9:pin(c,x,y,1.05*pop(t,61.9,.3),YL);lay(c,'Beverly Hills',92,clip(x,300,790),y-190,t,62.6,99,-3)
        return f,c
    if t<66.1:
        d=M3();d.join(boxesm(0));gx=XV-4.2;h=tset(d,XD+RD*.9,gx,0);e,a,f=V3(t,(63.8,(4,-2.4,24),(4,-4,0),46),(64.8,(9,-2.0,16),(11,-2.9,0),46),(66.1,(10,-1.9,14),(11.6,-2.7,0),46));f_=D3(d,e,a,f,'bank3',tl([gx-1.5,gx-8])+VL[:2],h);c=ctx(f_)
        if t>64.8:p,q=G3.pt(gx+.2,YT+.2,0),G3.pt(XV,-.35,0);dash(c,part([p[:2],q[:2]],S(t,64.85,65.2)),12,1,YL)
        glow(c,'Just short',220,W/2,330,t,64.8,66.1,YL);return f_,c
    cam=zc(t,(66.1,-118.3757,34.0605,30000,14,-3),(68.28,-118.3757,34.0607,36000,18,2));f=pm(cam,.2);c=ctx(f);a,b=cam(*B2),cam(*B3);pin(c,a[0],a[1],1.05);pin(c,b[0],b[1],1.05,YL);glow(c,'2 banks?',240,W/2,310,t,66.6,68.28,WH);lay(c,'1 weekend',140,W/2,470,t,67.2,68.28,-3);return f,c
def G(t):
    if t<71.35:
        cam=zc(t,(68.28,-118.3672,34.0780,13800,12,3),(71.35,-118.3672,34.0785,16500,18,-2));f=pm(cam,.2,.35*S(t,70.0,70.5));c=ctx(f)
        for i,(p,a) in enumerate(((B1,68.65),(B2,68.95),(B3,69.25))):
            x,y,_=cam(*p);q=pop(t,a,.25)
            if i==2:x-=70;y-=30
            if q>.02:c.new_path();c.arc(x,y,62*q,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(x,y,52*q,0,7);rgb(c,RE,1);c.fill();su,w,h=text(str(i+1),80,WH,XB)[:3];c.set_source_surface(su,x-w/2,y-h/2);c.paint_with_alpha(min(1,q))
        glow(c,'3 tunnels',240,W/2,330,t,68.95,70.05,WH);glow(c,'Never caught',185,W/2,330,t,70.15,71.35,RE);return f,c
    m,L=ride(t-71.35,2,1,3.6,-4.2,3.6);f_=G3.draw([],[m],(XD-.25+.05*(t-71),YT-.1,1.3),(XD,YT-1.0,-9),fv=66,lights=L,srange=20,fog=(18,52),**DARK);c=ctx(f_);year(c,'1992',420,t,71.5,73.9);lay(c,'Too late to charge them',88,W/2,560,t,72.6,73.85,-3);glow(c,'They got away',175,W/2,330,t,74.95,99,YL);return f_,c
CUT=[11.85,25.2,34.87,44.64,58.9,68.28]
SCN=[A,B,Cc,Dd,E_,F,G]
