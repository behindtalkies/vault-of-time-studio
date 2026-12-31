exec(open('/home/claude/lib58.py').read())
KCB=addm('kcb',160,None,None,.9,300,None,1.,1.05);KCM=addm('kc',160,None,None,.95,3000,KCB,1.,1.);KCZ=addm('kcz',160,None,None,.95,12000,KCM,1.,1.)
SNOW=np.random.default_rng(8).random((220,4));WOF=(-94.4870,39.1735)
G0=dict(bg=((26,30,40),(52,58,72)),sun=(.5,.7,.45),sunc=(1.5,1.4,1.2))
def V3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]
def cut(d,cam,mood={},sr=60,L=None,extra=(),t=0,**k):
    e,a,f=cam;return G3.draw(['park','und'],[d],e,a,fv=f,holes=UH,lights=(L if L is not None else lit([-19.6,0,19.6],[-7,-26]))+list(extra),srange=sr,t=t,**{**dict(sat=(0,0,-10)),**mood,**k})
def ins(d,cam,L,t=0,names=('und',),fog=(70,175),**k):e,a,f=cam;return G3.draw(list(names),[d],e,a,fv=f,lights=L,srange=40,fog=fog,t=t,**{**UM,**k})
def below(d,t,n=9):                                        # traffic in the streets seen in the cut
    C_=((206,52,44),(50,110,200),(240,190,60),(80,160,90),(240,240,240))
    for i in range(n):
        x=CX[2+i];s_=(t*8+i*31)%150
        if i%2:d.join(truck3(C_[i%5]),x+2.6,FL_+.02,-4-s_,ry=math.pi/2)
        else:d.join(truck3(C_[i%5]),((t*9+i*37)%190)-95,FL_+.02,-13.5-19.6*(i%3),ry=0)
def A(t):
    if t<4.62:
        d=M3();z=mix(7,-36,S(t,-.5,4.6)**1.1);d.join(truck3(),2.4,.02,z,ry=math.pi/2);d.join(car3((50,110,200)),-2.4,.02,-36+t*13,ry=-math.pi/2)
        cam=V3(t,(0,(-14,9.5,32),(3.6,3.4,-1),56),(2.2,(-10,6,18),(1.4,4.2,-13),54),(4.62,(-3,4.2,6),(1.0,3.4,-22),54));f=G3.draw(['hill'],[d],cam[0],cam[1],fv=cam[2],srange=60,sun=(-.4,.7,.7),sat=(0,0,0),lights=[((0,5,-20),(1.6,1.4,1.1),18),((0,5,-34),(1.6,1.4,1.1),18)],t=t);c=ctx(f);glow(c,'Into the hill?',165,W/2,330,t,-.3,2.8,WH);glow(c,'No other side?',165,W/2,330,t,3.1,4.6,RE);return f,c
    if 6.2<t<8.35:
        d=M3();grid3(d,1.,cars=1,t=t*1.3);cam=V3(t,(6.2,(20,16,-22),(6,-2,-62),58),(8.35,(26,62,16),(0,0,-84),54));f=G3.draw([],[d],cam[0],cam[1],fv=cam[2],srange=165,sat=(0,0,-110),t=t,**G0);c=ctx(f);glow(c,'10+ miles of roads',150,W/2,330,t,6.45,8.3,YL);return f,c
    z=-24-(t-4.62)*11;d=M3();d.join(truck3(),0,FL_+.02,z-14,ry=math.pi/2);d.join(truck3((50,110,200)),((t-4.6)*16)-105,FL_+.02,-13.4-19.6*3,ry=0);d.join(truck3((240,190,60)),70-(t-4.6)*19,FL_+.02,-13.4-19.6*5,ry=math.pi);[d.join(car3(c_),-3.6,FL_+.02,-40-i*31+(t-4.6)*7,ry=-math.pi/2) for i,c_ in enumerate(((210,60,60),(70,160,110),(240,240,240)))]
    sw=S(t,8.2,9.4);cam=((1.8*math.cos(t*.7),FL_+3.0,z),(mix(0,5,sw),FL_+2.3+.6*sw,z-26),64);f=ins(d,cam,lit([0],[z-6-q for q in(0,12,24,38,54)])+lit([-19.6,19.6],[z-20,z-40],.8),t,('und',));f=f if t>4.8 else shk_(f,t,4.62,.3,8);c=ctx(f);glow(c,'10+ miles of roads',150,W/2,330,t,6.45,8.3,YL);glow(c,"What's down here?",145,W/2,330,t,8.5,9.5,WH);return f,c
def B(t):
    if t<11.9:
        cam=zc(t,(9.5,-95.,38.7,27,0,0),(10.25,-94.4,39.1,900,8,-2),(11.9,WOF[0]+.004,WOF[1]-.006,17000,18,3));f=pm(cam,.15);c=ctx(f);usl(c,cam,.7*(1-S(t,9.9,10.2)));glow(c,'Kansas City',190,W/2,330,t,10.0,11.4,WH);return f,c
    if t<15.6:
        d=M3();below(d,t);wheel(d,t);cam=V3(t,(11.9,(8,10,58),(2,7,-10),50),(13.4,(7,-9,64),(1,-12,0),50),(14.4,(5,-25,40),(1,-27,0),48),(15.6,(4,-27.5,24),(1,-28.6,-4),48));f=cut(d,cam,t=t);c=ctx(f)
        if t<14.0:dim(c,G3.pt(9.8,0,0),G3.pt(9.8,CE,0),S(t,12.0,12.7),YL)
        glow(c,'100 feet down',165,W/2,330,t,12.2,13.6,YL);glow(c,'SubTropolis',185,W/2,330,t,14.0,15.6,YL);return f,c
    d=M3();r=np.random.default_rng(3);CC=((206,52,44),(50,110,200),(240,190,60),(240,240,240),(60,64,72),(80,160,90),(170,170,176))
    if t<17.1:                                             # parking
        for j in range(9):
            for s_ in(-1,1):d.join(car3(CC[int(r.integers(7))]),s_*4.4,FL_+.02,-3-j*2.55-(8 if j>4 else 0)*0,ry=0 if s_<0 else math.pi)
        cam=((0+1.4*(t-16.3),FL_+3.4,2-(t-15.6)*3),(0,FL_+1.0,-22),62);f=ins(d,cam,lit([0],[-4,-14,-26,-40]),t);c=ctx(f);glow(c,'Parking lots',185,W/2,330,t,15.9,17.1,WH);return f,c
    if t<18.75:                                            # docks along a wall of stone
        d.box(-60,60,FL_,CE,-22,-20,LS,4,1.3);d.box(-60,60,FL_-.1,FL_,-20,12,(86,88,94),3);d.box(-60,60,CE,CE+.1,-20,12,(206,200,186),4,1.6);[d.box(x-1.2,x+1.2,CE-.16,CE-.02,-9.2,-8.7,(255,250,232),2,1.5) for x in range(-24,25,8)]
        for i in range(9):
            x=-22+i*5.6;d.box(x-1.7,x+1.7,FL_+1.1,FL_+4.3,-20.05,-19.9,(70,120,180) if i%2 else (214,120,50),0);d.box(x-1.9,x+1.9,FL_+4.3,FL_+4.6,-20.1,-19.7,(240,240,236),0);d.box(x-1.8,x+1.8,FL_,FL_+1.1,-20,-19.4,(236,200,60),0)
            if i%2==0:d.join(truck3(CC[i%7]),x,FL_+.02,-12.4+(1.2*(18-t) if i==4 and t<18 else 0),ry=-math.pi/2)
        cam=V3(t,(17.1,(-13,FL_+3.6,2.5),(-6,FL_+2.4,-19),60),(18.75,(-1,FL_+3.6,2),(6,FL_+2.4,-19),60));f=ins(d,cam,lit([-14,0,14],[-3,-14]),t,());c=ctx(f);glow(c,'Hundreds of docks',150,W/2,330,t,17.3,18.75,YL);return f,c
    if t<20.1:                                             # rails
        for x in(-.75,.75):d.box(x-.07,x+.07,FL_+.12,FL_+.30,-140,4,(150,150,156),0)
        for z in range(-120,4,2):d.box(-1.4,1.4,FL_,FL_+.12,z,z+.6,(96,70,50),4,.5)
        z0=-62+(t-18.75)*14
        for k in range(4):zz=z0-k*13;d.box(-1.55,1.55,FL_+1.1,FL_+4.6,zz-11.6,zz,((170,60,44),(60,96,150),(196,140,50),(80,120,90))[k],0);[d.tube((s_*.75,FL_+.75,zz-q),(s_*.95,FL_+.75,zz-q),.45,.45,(40,40,44),n=10) for s_ in(-1,1) for q in(1.5,3.,8.6,10.1)]
        d.ball((-.9,FL_+3.6,z0+.03),.22,(255,250,220),2,1.6,n=8);d.ball((.9,FL_+3.6,z0+.03),.22,(255,250,220),2,1.6,n=8)
        cam=((3.4,FL_+2.6,1),(0,FL_+2.4,-26),60);f=ins(d,cam,lit([0],[-4,-16,-30,-46])+[((0,FL_+3.6,z0+4),(1.6,1.5,1.2),20)],t);c=ctx(f);glow(c,'Even trains',195,W/2,330,t,18.95,20.1,WH);return f,c
    for i in range(26):
        s_=((t-20)*1.9+i*1.7)%40;x=-5+(i*2.7)%10.2;d.join(man3(t,i,1,col=CC[i%7],hat=((240,190,40) if i%3==0 else 0),leg=(52,56,74)),x,FL_+.02,2-s_*1.05,ry=math.pi/2)
    cam=((0,FL_+4.2,5),(0,FL_+1.4,-14),58);f=ins(d,cam,lit([0],[-2,-12,-24,-38]),t);c=ctx(f);v=int(1000*S(t,20.3,21.0));glow(c,f'{v:,}+',300,W/2,300,t,20.3,22.85,YL);lay(c,'people work here',118,W/2,470,t,21.0,22.85,-3);return f,c
def Cc(t):
    if 28.55<=t<31.3:                                      # the roof
        d=M3();k=S(t,29.85,30.75);below(d,0,0)
        cam=V3(t,(28.55,(3,-22,44),(1,-24,0),50),(31.3,(2,-24,36),(1,-25,0),50));f=G3.draw(['park'],[d.box(-130,130,FL_-1,FL_,-60,-.05,(120,112,100),4,1.6).box(-130,130,-31,-25,-60.1,-60,(96,88,78),4,1.6)],cam[0],cam[1],fv=cam[2],holes=[((0,(CE+FL_)/2,mix(12,58,S(t,28.6,29.6)),2.6),.3,1)],lights=lit([-24,0,24],[-8],1.2,24),srange=60,sat=(0,0,-10));f=shk_(f,t,30.15,.9,26);c=ctx(f)
        if t>29.9:
            u=S(t,29.95,30.6);r=np.random.default_rng(4)
            for j in range(5):
                x,y=G3.pt(-17+j*8.6,CE,0)[:2];L_=[(x,y)]
                for q in range(6):x+=r.normal(0,34);y-=26+26*r.random();L_.append((x,y))
                Q=part(L_,u);path(c,Q);c.set_line_width(15);rgb(c,(20,14,10),.9);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
            for j in range(26):x,y=G3.pt(-20+40*r.random(),CE,0)[:2];v=(t-30.0-.4*r.random());y+=max(0,v)**2*520;s_=10+24*r.random();path(c,[(x-s_,y),(x,y-s_*.8),(x+s_,y+s_*.2),(x+s_*.2,y+s_)],True);rgb(c,(196,178,146),1 if v>0 and y<G3.pt(0,FL_,0)[1]+20 else 0);c.fill()
        glow(c,'Take it all?',185,W/2,330,t,28.75,29.85,WH);glow(c,'It falls!',240,W/2,330,t,30.1,31.3,RE);return f,c
    if t<28.55:
        u=.10+.44*S(t,22.6,28.6)**.9
    else:u=mix(.5,1.,S(t,31.2,34.6))
    d=M3();gs=M3();cr=t>36.9;grid3(d,u,cars=cr,t=t,hi=0 if not 31.9<t<35.6 else (t-31.9)*.9)
    if t<28.55:
        fr=u*1.25*(9*.6+13)
        for i in range(9):
            j=clip(fr-i*.6-.4,0,12.6);d.box(-88.2+i*PI_-2,-88.2+i*PI_+2,-5.1,-2.2,-j*PI_-2.6,-j*PI_+2.6,(240,180,40),0);d.tube((-88.2+i*PI_-2.4,-3.6,-j*PI_-3.2),(-88.2+i*PI_+2.4,-3.6,-j*PI_-3.2),1.1,1.1,(110,110,118),0,n=9)
    cam=V3(t,(22.85,(-34,26,22),(-60,-3,-20),52),(25.2,(10,66,46),(-10,0,-66),52),(28.55,(34,96,56),(0,0,-92),52),(31.3,(30,84,40),(0,0,-92),52),(34.6,(4,150,2),(0,0,-104),52),(36.9,(-26,70,18),(-6,0,-84),52),(38.4,(-44,58,22),(-4,0,-88),50),(41.6,(-62,96,40),(0,0,-104),54))
    if t>37.9:                                               # downtown lands on the grid
        r=np.random.default_rng(12)
        for i in range(9):
            for j in range(13):
                if (i*7+j*3)%4==0:continue
                dn=1-S(t,38.4+.04*(i+j),39.1+.04*(i+j));
                if dn>=1:continue
                h=(9+38*r.random()**2*math.exp(-((i-4)**2+(j-5)**2)/16)+5*r.random());X=-88.2+i*PI_+HO_+.6;Z=-j*PI_-HO_-.6;gs.box(X,X+PI_-2*HO_-1.2,.2+dn*120,h+dn*120,Z-(PI_-2*HO_-1.2),Z,((90,190,255),(130,210,255),(70,160,250))[(i+j)%3],10,.42,skip='bd')
    if 31.3<t<35.2:
        y=mix(46,.4,S(t,31.4,32.7))+60*S(t,34.2,35.2);gs.box(-106,106,y,y+2.5,-262,10,(214,196,160),10,.40*(1-S(t,34.4,35.2)))
    e,a,fv=cam;f=G3.draw([],[d],e,a,fv=fv,glass=gs,srange=165,sat=(0,0,-110),t=t,**G0);c=ctx(f)
    glow(c,'Nobody planned it',150,W/2,330,t,23.0,24.6,WH);glow(c,'Stone',280,W/2,330,t,25.3,26.4,YL);lay(c,'Limestone mine',116,W/2,330,t,27.2,28.5,-3);glow(c,'Pillars',250,W/2,330,t,32.3,33.5,YL);glow(c,'hold the roof',170,W/2,330,t,33.5,34.9,WH);glow(c,'Streets!',260,W/2,330,t,36.95,38.0,YL);glow(c,'It all fits',220,W/2,310,t,39.2,41.6,BL);lay(c,'the business district',104,W/2,450,t,39.7,41.6,-3);return f,c
def thermo(c,x,y,u,s_,col,q=1.):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q)
    for w,cc in((74,WH),(54,(40,46,60))):path(c,[(0,-210),(0,150)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w);rgb(c,cc,1);c.stroke();c.new_path();c.arc(0,170,w*.86,0,7);c.fill()
    c.new_path();c.arc(0,170,36,0,7);rgb(c,col,1);c.fill();path(c,[(0,160),(0,150-350*u)]);c.set_line_width(26);c.stroke();c.restore();lay(c,s_,110,x+(230 if x<540 else -230),y,99,0,999,-3)
def D_(t):
    d=M3();below(d,t);wheel(d,t);ctrain(d,C1_,(t*.055)%1);sn=S(t,46.4,46.9)*(1-S(t,47.9,48.3));ht=S(t,43.9,44.6)*(1-S(t,46.3,46.6));mood=dict(sunc=tuple(np.array((1.45,1.32,1.12))*(1+.35*ht-.45*sn)),amb=tuple(np.array((.40,.46,.56))*(1+.25*sn)),bg=(tuple(np.array((120,170,225))*(1-ht)+np.array((250,176,84))*ht) if ht>0 else tuple(np.array((120,170,225))*(1-sn)+np.array((150,160,176))*sn),tuple(np.array((214,232,246))*(1-ht)+np.array((255,232,170))*ht) if ht>0 else tuple(np.array((214,232,246))*(1-sn)+np.array((226,230,236))*sn)))
    if sn>.02:d.box(-130,130,0,.10+.35*sn,-150,-.05,(244,248,252),4,2.)
    cam=V3(t,(41.6,(6,-10,68),(1,-12,-4),50),(43.6,(6,-8,66),(1,-10,-4),50),(44.6,(4,5,46),(0,5.5,-12),50),(47.8,(1,5,45),(0,5.5,-12),50),(48.9,(3,-24,32),(1,-27,-4),48),(51.0,(1.5,-26.5,24),(0,-28,-6),48),(52.95,(.5,FL_+3.4,6),(0,FL_+2.4,-20),60));f=cut(d,cam,mood,t=t);c=ctx(f)
    if sn>.02:
        for x,y,z,w in SNOW:k=(t*(.18+.16*z)+y)%1;c.new_path();c.arc((x+.04*math.sin(t*2+w*9))*W,k*G3.pt(0,0,0)[1],3+7*z,0,7);rgb(c,WH,.9*sn);c.fill()
    glow(c,'1 big advantage',155,W/2,330,t,42.3,43.7,WH)
    if 44.4<t<46.45:q=pop(t,44.5,.3)*(1-S(t,46.3,46.45));glow(c,'100°F',300,W/2,330,t,44.9,46.45,OG)
    glow(c,'Freezing',240,W/2,330,t,46.75,47.95,BL);glow(c,'70°F',330,W/2,320,t,49.1,51.0,GR);lay(c,'all year',150,W/2,500,t,49.9,51.0,-3);glow(c,'So they moved in',150,W/2,330,t,51.2,52.95,WH);return f,c
def shelf(d,x0,x1,z,n=4,h=1.15,dp=1.1):
    for k in range(n+1):d.box(x0,x1,FL_+.12+k*h,FL_+.20+k*h,z-dp,z,(236,130,50),0)
    for x in np.arange(x0,x1+.1,2.6):[d.box(x-.06,x+.06,FL_,FL_+.2+n*h,z-q-.06,z-q+.06,(50,90,160),0) for q in(0,dp)]
def E_(t):
    d=M3();r=np.random.default_rng(9)
    if t<57.05:                                            # stamps
        cam=((mix(-3,2.6,(t-52.95)/4.1),FL_+2.5,-1.2),(mix(-2,1.6,(t-52.95)/4.1),FL_+2.2,-9),56);shelf(d,-8,8,-7,4)
        for k in range(4):
            for i in range(26):
                x=-7.7+i*.6;c_=((226,80,70),(70,130,210),(90,170,100),(240,190,70),(170,100,180))[int(r.integers(5))];d.box(x,x+.46,FL_+.2+k*1.15,FL_+.2+k*1.15+.55+.3*r.random(),-7.9,-7.1,(196,150,98),4,.5);d.box(x+.08,x+.38,FL_+.32+k*1.15,FL_+.62+k*1.15,-7.09,-7.07,(250,250,246),0);d.box(x+.12,x+.34,FL_+.36+k*1.15,FL_+.58+k*1.15,-7.07,-7.05,c_,0)
        f=ins(d,cam,lit([-4,4],[-2,-6],1.1,15),t);c=ctx(f)
        for i in range(5):                                 # stamps in front
            q=pop(t,53.7+.22*i,.3);x,y=(200+170*i),1230+(60 if i%2 else -30)+14*math.sin(t*2+i)
            if q>.02:
                c.save();c.translate(x,y);c.rotate(-.14+.07*i);c.scale(q,q);c.rectangle(-88,-108,176,216);rgb(c,WH,1);c.fill();[(c.new_path(),c.arc(-88+22*k,s_*108,8,0,7),rgb(c,(120,110,100),1),c.fill()) for k in range(9) for s_ in(-1,1)];c.rectangle(-70,-90,140,180);rgb(c,((70,130,210),(226,80,70),(90,170,100),(240,190,70),(150,100,190))[i],1);c.fill()
                [lambda:mount(c,0,60,.17),lambda:star(c,0,0,44,1),lambda:mount(c,0,60,.17),lambda:star(c,0,0,44,1),lambda:mount(c,0,60,.17)][i]();c.restore()
        glow(c,'Your stamps?',190,W/2,330,t,53.7,55.7,WH);glow(c,'From here',210,W/2,330,t,55.9,57.05,YL);return f,c
    if t<59.05:                                            # film reels
        cam=((mix(1.8,-1.2,(t-57)/2),FL_+2.5,-1.8),(mix(1.2,-.8,(t-57)/2),FL_+2.3,-9),54);shelf(d,-8,8,-7,4)
        for k in range(4):
            for i in range(15):
                x=-7.4+i*1.04;y=FL_+.2+k*1.15+.46;d.tube((x,y,-7.5),(x,y,-7.2),.45,.45,(176,180,188) if (i+k)%3 else (196,160,90),0,n=20);[d.tube((x+.25*math.cos(a),y+.25*math.sin(a),-7.21),(x+.25*math.cos(a),y+.25*math.sin(a),-7.19),.10,.10,(40,42,50),0,n=10) for a in np.arange(5)*1.2566+.3];d.tube((x,y,-7.21),(x,y,-7.18),.06,.06,(40,42,50),0,n=8)
        f=ins(d,cam,lit([-4,4],[-2,-6],1.05,15),t);c=ctx(f);glow(c,'Hollywood movies',160,W/2,330,t,57.35,59.05,YL);return f,c
    if t<61.6:                                             # new trucks
        for i in range(7):
            m=M3();m.box(-2.7,2.7,.55,1.15,-.98,.98,((240,240,240),(206,52,44),(50,110,200),(60,64,72))[i%4],0);m.box(-.4,1.5,1.15,1.95,-.9,.9,(60,84,110),0);m.box(-.35,1.4,1.95,2.02,-.9,.9,((240,240,240),(206,52,44),(50,110,200),(60,64,72))[i%4],0);m.box(-2.6,-.5,1.0,1.18,-.8,.8,(36,36,40),0);[m.tube((x,.42,z-.12),(x,.42,z+.12),.42,.42,(26,26,28),n=14) for x in(-1.8,1.8) for z in(-.9,.9)];m.box(2.7,2.74,.8,1.,-.9,-.5,(255,250,220),2,1.4);m.box(2.7,2.74,.8,1.,.5,.9,(255,250,220),2,1.4)
            d.join(m,-3.4 if i%2 else 3.4,FL_+.02,-6-i*4.4,ry=-.5 if i%2 else math.pi+.5)
        for i in range(3):d.join(man3(t,i,0,col=(60,110,180),hat=0,arm=.7+.4*math.sin(t*5+i)),(-.4,.6,-.2)[i],FL_+.02,-8-i*5,ry=(math.pi if i%2 else 0))
        cam=((.6*math.sin(t),FL_+3.2,3-(t-59)*1.6),(0,FL_+1.2,-14),58);f=ins(d,cam,lit([0],[-3,-12,-22,-34],1.1),t);c=ctx(f);glow(c,'Brand new trucks',160,W/2,330,t,59.3,61.4,WH);return f,c
    cam=((mix(-1.6,1.4,(t-61.6)/2.6),FL_+2.3,-3.2),(mix(-1.2,1.,(t-61.6)/2.6),FL_+2.1,-9),52);shelf(d,-8,8,-7,4)
    for k in range(4):
        for i in range(17):x=-7.5+i*.92;d.tube((x,FL_+.2+k*1.15,-7.45),(x,FL_+.62+k*1.15,-7.45),.42,.42,((246,190,60),(240,170,50),(214,70,50))[(i*3+k)%3],0,n=18)
    f=ins(d,cam,lit([-4,4],[-2,-6],1.1,15),t);c=ctx(f);glow(c,'And cheese',215,W/2,330,t,62.7,64.2,YL);return f,c
def F(t):
    if t<69.0:
        d=M3();below(d,t);wheel(d,t);ctrain(d,C1_,(t*.055)%1)
        cam=V3(t,(64.2,(2,-27,26),(0,-28,-6),50),(65.3,(5,-13,50),(0,-15,-4),50),(66.4,(8,4,58),(0,3,-12),50),(69.0,(2,8,46),(-2,8,-16),50));f=cut(d,cam,t=t);c=ctx(f);glow(c,'Look up',210,W/2,330,t,64.6,66.1,WH);glow(c,'Worlds of Fun',175,W/2,330,t,66.5,69.0,YL);return f,c
    if t<72.0:
        d=M3();wheel(d,t);u=(.02+(t-69.)*.085)%1;ctrain(d,C1_,u);p=np.array(C1_(u-.10));q=np.array(C1_(u-.02));e=p+np.array([0,3.0,0]);n_=q+np.array([0,.6,0]);f=cut(d,(tuple(e),tuple(n_),72),t=t,L=[],sr=45);c=ctx(f);glow(c,'AAAAH!',270,W/2,330,t,70.3,72.0,RE);return f,c
    if t<73.7:
        d=M3();below(d,t);wheel(d,t);ctrain(d,C1_,(t*.055)%1);cam=V3(t,(72.0,(8,5,52),(0,3,-12),50),(73.1,(5,-18,46),(0,-20,-4),50),(73.7,(1,-27.5,20),(0,-28.8,-8),52));f=cut(d,cam,t=t);c=ctx(f);glow(c,'100 feet below',165,W/2,330,t,72.2,73.7,YL);return f,c
    d=M3();r=np.random.default_rng(3);CC=((206,52,44),(50,110,200),(240,240,240),(60,64,72),(80,160,90),(170,170,176))
    for j in range(16):
        for s_ in(-1,1):d.join(car3(CC[int(r.integers(6))]),s_*4.6,FL_+.02,-3-j*2.5,ry=0 if s_<0 else math.pi)
    z=-13-(t-73.7)*2.3;d.join(car3((246,190,40)),.1*math.sin(t*2),FL_+.02,z,ry=math.pi/2);d.box(-.9,-.5,FL_+.7,FL_+.95,z+2.12,z+2.2,(255,60,40),2,1.8 if t>75.9 else .8);d.box(.5,.9,FL_+.7,FL_+.95,z+2.12,z+2.2,(255,60,40),2,1.8 if t>75.9 else .8)
    cam=((1.2*math.sin((t-73.7)*.5),FL_+3.6,z+9.5),(0,FL_+1.2,z-6),58);f=ins(d,cam,lit([0],[2,-8,-20,-34,-50]),t);c=ctx(f);glow(c,'Parking?',260,W/2,330,t,74.6,99,YL);return f,c
CUT=[9.5,22.85,41.6,52.95,64.2]
SCN=[A,B,Cc,D_,E_,F]
