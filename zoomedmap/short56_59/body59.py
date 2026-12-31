exec(open('/home/claude/lib59.py').read())
def V3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]
TOP=((3,80,-14),(3,0,PZ),46);SP=(CXp[0],-1.6,CXp[2]);FLL=addm('fl',10,None,None,1.,300,None,1.,1.05)
def ringc(c,q,r=150,col=YL,p=SP,t=0):
    x,y,_=G3.pt(*p);c.new_path();c.arc(x,y,(r+9*math.sin(t*6))*max(.01,q),0,7);c.set_line_width(26);rgb(c,(10,16,28),.35*min(1,q));c.stroke_preserve();c.set_line_width(14);rgb(c,col,min(1,q));c.stroke()
def A(t):
    cam=V3(t,(0,(2,62,-17),(3,0,PZ+1),44),(3.2,(6,46,-14),(6,0,PZ+3),44),(5.6,(9,30,-14),(9.4,0,PZ+4),42),(8.09,(9.6,25,-14),(10,0,PZ+4.4),42));f=aer(cam,t=t);c=ctx(f);glow(c,'22-year mystery',165,W/2,330,t,-.5,2.1,WH);glow(c,'Can you see it?',165,W/2,330,t,2.2,3.75,YL)
    if t>3.7:ringc(c,pop(t,3.8,.3),170 if t<5 else 210,YL,t=t)
    glow(c,'Solved',250,W/2,330,t,4.9,6.3,GR);glow(c,'22 years',250,W/2,330,t,6.4,8.09,YL);return f,c
NG=dict(sun=(-.4,.8,.3),sunc=(.20,.25,.42),amb=(.14,.18,.30),ambg=(.07,.07,.10),bg=((8,14,32),(30,42,78)))
RDm=M3();RDm.box(-200,200,-.12,0,-90,30,(84,116,66),4,1.8);RDm.box(-200,200,-.1,.02,-6,2,(70,72,80),3);[RDm.box(x,x+2.2,.02,.035,-2.1,-1.9,(240,214,90),0) for x in range(-198,198,6)]
for i in range(60):(palm3 if i%3 else tr3)(RDm,-150+i*5.2,-9-(i*7%11),5+(i%4),i)
for i in range(14):RDm.tube((-140+i*20,0,-7),(-140+i*20,6,-7),.1,.08,(120,120,126),n=6);RDm.box(-140+i*20-.1,-140+i*20+.1,5.9,6.05,-7,-4.6,(120,120,126),0);RDm.ball((-140+i*20,5.9,-4.7),.22,(255,226,160),2,1.5,n=8)
G3.keep('road',RDm)
def B(t):
    if t<9.75:
        cam=zc(t,(8.09,-84,30.5,46,0,0),(9.75,-80.6,26.9,330,12,2));f=pm(cam,.15);c=ctx(f);usl(c,cam,.7);year(c,'1997',420,t,8.2,9.75);lay(c,'Florida',130,W/2,1450,t,8.4,9.75,-3);return f,c
    if t<14.4:
        d=M3();x=-20+(t-9.75)*9;go=t<13.3;lp=[((-140+i*20,5.4,-4.6),(1.5,1.2,.75),12) for i in range(14)];lp=sorted(lp,key=lambda q:abs(q[0][0]-x))[:9]
        if go:wcar(d,x,.02,-.4);lp.append(((x+5,1.1,-.4),(2.4,2.2,1.7),11))
        cam=((x-1.5 if go else 11.9-1.5,4.2,14),(x+1.5 if go else 11.9+1.5+.6*(t-13.3),1.7,-3),54);f=G3.draw(['road'],[d] if go else [],cam[0],cam[1],fv=cam[2],lights=lp,srange=40,t=t,**NG);c=ctx(f)
        if 11.4<t<13.25:
            q=pop(t,11.45,.3)*(1-S(t,13.1,13.25))
            if q>.02:
                c.save();c.translate(W/2,560);c.scale(q,q);c.new_path();c.arc(0,0,120,0,7);rgb(c,(40,176,92),1);c.fill();c.rotate(-.75+.10*math.sin(t*26)*(t<12.1));c.new_path();c.arc(0,34,74,math.pi*1.12,math.pi*1.88);c.set_line_width(30);rgb(c,WH,1);c.stroke()
                for sx in(-1,1):rr_(c,sx*66-25,-2,50,42,12);c.fill()
                c.restore()
        glow(c,'He called home',165,W/2,330,t,11.45,13.25,WH);glow(c,'Never arrived',185,W/2,330,t,13.45,14.4,RE);return f,c
    cam=zc(t,(14.4,-80.50,26.62,1330,0,0),(18.1,-80.42,26.62,1560,0,0));f=pm(cam,.0,.22);c=ctx(f);r=np.random.default_rng(4)
    PT=[(300,720),(770,860),(380,1150),(740,1360)];TT=[14.7,15.35,16.0,16.65];n=sum(t>=a for a in TT)
    for i in range(n):
        if t>TT[i]+.5 or i<n-1:cross(c,*PT[i],52,pop(t,TT[i]+.42,.2)*.95)
    if n:
        i=n-1;p0=PT[max(0,i-1)];u=S(t,TT[i],TT[i]+.32);x,y=mix(p0[0],PT[i][0],u),mix(p0[1],PT[i][1],u);x+=14*math.cos(t*7);y+=14*math.sin(t*7);q=pop(t,14.7,.28)*(1-S(t,17.2,17.5))
        if q>.02:c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.arc(0,0,130,0,7);rgb(c,WH,.10);c.fill_preserve();c.set_line_width(28);rgb(c,WH,1);c.stroke();path(c,[(96,96),(206,206)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(46);c.stroke();c.restore()
    glow(c,'Search',220,W/2,330,t,14.6,16.9,WH);glow(c,'Nothing',250,W/2,330,t,17.1,18.1,RE);return f,c
def grow(d,t,t0=22.6,t1=26.6):
    for j,(p,ry,i) in enumerate(HS):house(d,p[0],p[2],ry,1.,i,S(t,t0+.055*j,t0+.055*j+1.9))
def Cc(t):
    if t<26.9:
        d=M3();gr=S(t,23.0,26.2);cam=V3(t,(18.18,(34,26,18),(2,0,-30),50),(22.8,(24,30,18),(1,0,-31),50),(26.9,(-20,34,16),(0,0,-32),50))
        for j,(p,ry,i) in enumerate(HS):h=S(t,22.7+.055*j,24.6+.055*j)*.8+(.2 if j%3==0 else 0);house(d,p[0],p[2],ry,1.,i,h)
        if t<23.2:[d.join(truck3_((240,170,40)),*q) for q in((-26,0,-10,.5),(22,0,-52,2.))]
        if gr>0:ring(d,1.10,2.05,.02,.02,tuple(int(mix(a,b,1)) for a,b in zip((182,150,108),(120,168,84)))) if gr>.35 else 0;ring(d,2.05,2.32,.025,.025,(96,98,104),3) if gr>.2 else 0;ring(d,2.32,12,.02,.02,(120,168,84),4,2.2) if gr>.5 else 0
        if t>25.0:
            for i in range(30):a=i*.21*3;k=(1.28,2.45,3.4)[i%3];x,_,z=pe(a,k);g=S(t,25.0+.03*i,25.7+.03*i);(palm3(d,x,z,max(.3,4.4*g),i) if g>.05 else 0)
        f=aer(cam,1,'dirt',d,t);c=ctx(f);glow(c,'1997',260,W/2,330,t,18.5,20.7,WH);lay(c,'still being built',110,W/2,480,t,20.0,20.7,-3)
        if 21.2<t<22.7:p=G3.pt(-3,-.4,PZ);arrow(c,(p[0],p[1]-420),(p[0],p[1]-70+12*math.sin(t*8)),YL,44,S(t,21.25,21.6))
        glow(c,'The pond',210,W/2,330,t,21.3,22.7,YL);y=int(1997+10*S(t,22.9,26.3));glow(c,str(y),270,W/2,330,t,22.9,26.9,WH);return f,c
    a=CA+2.75;p=pe(a,1.20);u=t-26.9;d=M3();x,_,z=pe(a-.17,1.12);d.join(man3(t,0,0,col=(70,120,190),hat=0),x,.0,z,ry=2.2)
    f=aer(((p[0]-1.5+.5*u,2.1,p[2]-1.2),(6,.6,-26),52),1,'hood',d,t,near=.2);c=ctx(f);glow(c,'From the shore',165,W/2,330,t,27.1,28.4,WH);glow(c,'Nothing strange',160,W/2,330,t,28.5,29.94,WH);return f,c
def truck3_(col):m=M3();m.box(-2.2,1.6,.9,2.2,-1.1,1.1,(200,190,180),0);m.box(1.7,3.2,.6,2.4,-1.05,1.05,col,0);[m.tube((x,.5,z-.15),(x,.5,z+.15),.5,.5,(26,26,28),n=12) for x in(-1.5,-.4,2.4) for z in(-.95,.95)];return m
def D_(t):
    d=M3();wcar(d,6.6,bt(6.6)+.0,-3.4,ry=.3,rz=.03);d.join(man3(t,0,0,col=(70,120,190),hat=0,arm=.0),-14.2,0,-2.2,q=1.55);w=M3();sidew(w,t);hi=t>35.1
    cam=V3(t,(31.72,(-3.4,6.5,49),(-3.6,4.2,-2),50),(34.9,(-3.2,6.5,47),(-3.4,4.2,-2),50),(36.3,(1.0,9,38),(1.0,6.5,-2),50),(37.8,(1.5,9,38),(1.5,6.4,-2),50),(41.88,(2,12,46),(2,9.2,-2),50))
    if hi and t<37.9:
        pass
    pl=None
    if t>37.7:
        x=-20+(t-37.8)*11.5;pl=(x,17.5);q=M3();q.tube((-2.6,0,0),(2.2,0,0),.42,.42,(240,240,244),n=12);q.tube((2.2,0,0),(3.0,0,0),.42,.1,(240,240,244),n=12);q.box(-.3,.7,.1,.2,-4.2,4.2,(210,60,50),0);q.box(-2.6,-2.0,.1,.18,-1.4,1.4,(210,60,50),0);q.box(-2.6,-2.1,.1,1.1,-.06,.06,(210,60,50),0);b=t*30;q.box(3.0,3.05,-.9*abs(math.cos(b))-.05,.9*abs(math.cos(b))+.05,-.07,.07,(60,60,66),0);d.join(q,x,17.5,-3)
    f=G3.draw(['side'],[d],cam[0],cam[1],fv=cam[2],water=w,srange=45,sat=(0,0,-8),t=t,**SKY);c=ctx(f);e=G3.pt(-13.9,2.55,-2.2)[:2]
    if 31.9<t<35.3:
        s_=G3.pt(-5.2,-.4,-2.2)[:2];k=G3.pt(3.5,9.6,-2.2)[:2];al=1-S(t,35.0,35.3);u=S(t,32.0,32.6);v=S(t,32.6,33.2);gline(c,part([e,s_],u),YL,11,al);gline(c,part([s_,k],v),YL,11,al)
        if v>.9:sun_=k;c.new_path();c.arc(k[0],k[1],62,0,7);rgb(c,(255,214,70),al);c.fill()
        if t>34.0:x,y=G3.pt(6.6,-1.6,-1)[:2];cross(c,x,y,70,pop(t,34.1,.25)*al)
        glow(c,'You see the sky',165,W/2,330,t,33.2,34.4,YL);lay(c,'like a mirror',110,W/2,330,t,34.45,35.2,-3)
    if 35.2<t<37.9:
        a_=G3.pt(6.8,16.5,-2.5)[:2];b_=G3.pt(6.7,-1.2,-2.5)[:2];al=1-S(t,37.7,37.9);gline(c,part([a_,b_],S(t,35.4,36.2)),GR,12,al);q=pop(t,35.3,.3)*al
        if q>.02:c.save();c.translate(*a_);c.scale(q,q);c.new_path();c.move_to(-120,0);c.curve_to(-60,-80,60,-80,120,0);c.curve_to(60,80,-60,80,-120,0);rgb(c,WH,1);c.fill();c.new_path();c.arc(0,0,42,0,7);rgb(c,(60,120,200),1);c.fill();c.new_path();c.arc(0,0,20,0,7);rgb(c,(20,24,34),1);c.fill();c.restore()
        if t>36.6:c.new_path();c.arc(b_[0],b_[1],(105+8*math.sin(t*6))*pop(t,36.6,.3),0,7);c.set_line_width(13);rgb(c,GR,al);c.stroke()
        glow(c,'From above',200,W/2,330,t,35.3,36.6,GR);glow(c,'You see through',165,W/2,330,t,36.8,37.85,GR)
    if pl:
        p=G3.pt(pl[0],16.9,-3)[:2];l,r_=G3.pt(pl[0]-5.5,-.2,-3)[:2],G3.pt(pl[0]+5.5,-.2,-3)[:2];path(c,[p,l,r_],True);fl=max(0,1-((t*1.7)%1)*3);rgb(c,(255,250,210),.16+.45*fl);c.fill();glow(c,'Pictures for maps',150,W/2,300,t,39.4,41.88,WH)
    return f,c
def photo(t,cam,z=1.,rot=0,car=1,hood='hood'):return aer(cam,car,hood,t=0)
def frame_(c,x0,y0,w,h):c.rectangle(x0-26,y0-26,w+52,h+130);rgb(c,WH,1);c.set_line_width(4)
def E_(t):
    if t<49.3:
        k=S(t,41.88,48.8);f0=aer(((3+4*k,mix(74,56,k),mix(-14,-13,k)),(3+4*k,0,PZ+2*k),46),t=0);f=np.full((H,W,4),(58,48,40,255),np.uint8);w_,h_=880,1180;x0,y0=100,470;im=cv2.resize(f0[180:180+1448,:],(w_,h_),interpolation=cv2.INTER_AREA);f[y0-24:y0+h_+130,x0-24:x0+w_+24]=(250,250,250,255);f[y0:y0+h_,x0:x0+w_]=im;f=np.ascontiguousarray(f);an=2.5*math.sin(t*.4);M=cv2.getRotationMatrix2D((W/2,H/2),an,1+.02*math.sin(t*.7));f=cv2.warpAffine(f,M,(W,H),borderMode=cv2.BORDER_REPLICATE);f=np.ascontiguousarray(f);f[...,3]=255;c=ctx(f)
        sx,sy,_=G3.pt(*SP);q=M@np.array([x0+sx*w_/W,y0+(sy-180)*h_/1448,1]);yr=2007+int(12*S(t,46.6,48.4))
        if t>44.6:c.new_path();c.arc(q[0],q[1],(92+8*math.sin(t*6))*pop(t,44.7,.3),0,7);c.set_line_width(13);rgb(c,YL,1);c.stroke()
        glow(c,str(yr),280,W/2,260,t,43.2,49.3,YL if yr>2007 else WH)
        glow(c,'12 years',230,W/2,1500,t,47.9,49.3,RE);return f,c
    # a screen: he looks at his old street
    k=S(t,53.9,55.6);cam=V3(t,(49.3,(-2,92,-16),(0,0,PZ-2),46),(52.2,(0,84,-16),(1,0,PZ-1),46),(53.9,(2,74,-16),(3,0,PZ),46),(55.6,(CXp[0],21,CXp[2]+6),(CXp[0],-1.5,CXp[2]-.6),42),(57.22,(CXp[0],19,CXp[2]+5.4),(CXp[0],-1.5,CXp[2]-.5),42));f0=aer(cam,t=0)
    f=np.full((H,W,4),(34,28,26,255),np.uint8);x0,y0,w_,h_=30,300,1020,1390;f[y0-70:y0+h_+34,x0-14:x0+w_+14]=(214,210,206,255);im=cv2.resize(f0[213:213+1472,:],(w_,h_),interpolation=cv2.INTER_AREA);f[y0:y0+h_,x0:x0+w_]=im;c=ctx(f)
    [(c.new_path(),c.arc(66+44*i,y0-36,13,0,7),rgb(c,((236,96,88),(246,190,70),(100,200,110))[i],1),c.fill()) for i in range(3)];rr_(c,230,y0-60,640,48,24);rgb(c,WH,1);c.fill()
    path(c,[(420,1690+34),(660,1690+34),(700,1850),(380,1850)],True);rgb(c,(150,148,150),1);c.fill();rr_(c,300,1842,480,30,12);rgb(c,(176,174,176),1);c.fill()
    bx_,by_=960,1500;[ (rr_(c,bx_-48,by_-100+104*i,96,96,18),rgb(c,WH,1),c.fill(),path(c,[(bx_-24,by_-52+104*i),(bx_+24,by_-52+104*i)]),c.set_line_width(10),rgb(c,(50,56,70),1),c.stroke(),(path(c,[(bx_,by_-76),(bx_,by_-28)]),c.stroke()) if i==0 else 0) for i in range(2)]
    mx=mix(520,bx_+6,S(t,52.8,53.7));my_=mix(900,by_-40,S(t,52.8,53.7));mx=mix(mx,700,S(t,55.7,56.3));my_=mix(my_,1120,S(t,55.7,56.3));s_=1-.12*(abs((t*3)%1-.5)<.2 and 53.8<t<55.4);c.save();c.translate(mx,my_);c.scale(2.2*s_,2.2*s_);path(c,[(0,0),(0,44),(10,34),(18,52),(26,48),(18,31),(32,31)],True);c.set_line_width(5);rgb(c,WH,1);c.stroke_preserve();rgb(c,(20,22,30),1);c.fill();c.restore()
    glow(c,'2019',270,W/2,180,t,49.9,51.4,YL);glow(c,'His old street',165,W/2,180,t,51.9,53.7,WH);glow(c,'Zoom in',220,W/2,180,t,53.9,55.5,YL);glow(c,'A car?',270,W/2,180,t,56.2,57.22,RE)
    if t>56.2:
        x,y,_=G3.pt(*SP);c.new_path();c.arc(x0+x*w_/W,y0+(y-213)*h_/1472,240*pop(t,56.2,.3),0,7);c.set_line_width(14);rgb(c,YL,1);c.stroke()
    return f,c
def F(t):
    if t<59.1:
        d=M3();f=aer(V3(t,(57.22,(34,22,6),(8,1,-24),50),(59.1,(28,17,2),(9,1,-23),50)),1,'hood',d,t);c=ctx(f);h=HS[2][0];x,y,_=G3.pt(h[0],7.2,h[2]);q=pop(t,57.5,.3)
        if q>.02:
            c.save();c.translate(clip(x,240,840),y-90);c.rotate(.12*math.sin(t*22));c.scale(q,q);rr_(c,-74,-130,148,260,30);rgb(c,(26,30,42),1);c.fill();rr_(c,-60,-108,120,204,14);rgb(c,(70,200,110),1);c.fill();c.new_path();c.arc(0,-6,34,0,7);c.set_line_width(13);rgb(c,WH,1);c.stroke();c.restore();[(c.new_path(),c.arc(clip(x,240,840),y-90,170+90*((t*1.6+k/2)%1),-.7,.7),c.set_line_width(10),rgb(c,WH,1-((t*1.6+k/2)%1)),c.stroke(),c.new_path(),c.arc(clip(x,240,840),y-90,170+90*((t*1.6+k/2)%1),2.44,3.84),c.stroke()) for k in range(2)]
        glow(c,'He calls',230,W/2,330,t,57.5,59.1,WH);return f,c
    if t<60.4:
        d=M3();u=S(t,59.1,60.4);x,y,z=mix(20,14,u),mix(1.2,7.5,u),mix(-10,-19,u);drone(d,x,y,z,t,1.5);f=aer(((x+3.4,y+.6,z+7.5),(x-1.2,y-1.2,z-3),52),1,'hood',d,t);c=ctx(f);glow(c,'A drone',230,W/2,330,t,59.3,60.4,WH);return f,c
    if t<63.35:
        k=S(t,60.4,62.6);f=aer(((mix(7,CXp[0],k)+.25*math.sin(t*1.3),mix(26,16.5,k),mix(-15,CXp[2]+4.6,k)),(mix(7.5,CXp[0],k),-1.5,mix(-26,CXp[2]-.4,k)),44),t=t);c=ctx(f)
        for sx in(-1,1):
            for sy in(-1,1):x,y=W/2+sx*440,H/2+sy*640;path(c,[(x,y-sy*130),(x,y),(x-sx*130,y)]);c.set_line_width(12);rgb(c,WH,.95);c.stroke()
        c.new_path();c.arc(150,300,16,0,7);rgb(c,(255,50,40),1 if (t*2)%1<.6 else .1);c.fill();glow(c,'A white car',200,W/2,215,t,61.45,63.35,YL);return f,c
    u=S(t,63.9,66.2);d=M3();x0,_,z0=pe(CA,1.42);ex=(CXp[0],mix(CXp[1]-.25,3.4,u),CXp[2]);wcar(d,mix(ex[0],ex[0]+1.0,u),ex[1],mix(ex[2],ex[2]+.8,u),ry=.55+.3*u,rz=.05+.10*math.sin(t*1.5)*u)
    tk=truck3_((60,110,190));d.join(tk,x0+2.4,0,z0+2.6,ry=CA*0+2.2,q=1.4);b0=np.array([x0+1.2,3.0,z0+1.5]);b1=np.array([ex[0]+1.0*u,8.6,ex[2]+.8*u]);d.tube(b0,b1,.20,.13,(240,190,50),n=8);d.tube(b1,(b1[0],ex[1]+1.6,b1[2]),.04,.04,(30,30,34),n=5)
    q=car3((240,240,244));q.box(-.35,.35,1.56,1.72,-.6,0,(40,90,255),2,1.8 if (t*3)%1<.5 else .4);q.box(-.35,.35,1.56,1.72,0,.6,(255,50,40),2,1.8 if (t*3)%1>.5 else .4);xx,_,zz=pe(CA-.45,1.45);d.join(q,xx,.02,zz,ry=.4)
    if 0<u<.9:
        w=np.random.default_rng(int(t*20));[d.ball((ex[0]+w.normal(0,1.2),min(ex[1],2)-.6*w.random(),ex[2]+w.normal(0,.8)),.05+.06*w.random(),(190,224,240),0,n=5) for _ in range(16)]
    f=aer(V3(t,(63.35,(36,17,8),(11,1.5,-23),46),(67.95,(38,21,8),(9,2.6,-24),46)),0,'hood',d,t,sun=(.8,.35,.3),sunc=(1.6,1.15,.75),amb=(.40,.42,.54),bg=((96,128,190),(252,206,150)));c=ctx(f);glow(c,'22 years later',175,W/2,330,t,64.7,66.4,WH);glow(c,'Found',260,W/2,330,t,66.9,67.95,WH);return f,c
def G(t):
    if t<71.2:f=aer(V3(t,(67.95,(20,13,4),(4,.5,-29),50),(71.2,(12,16,4),(3,.5,-30),50)),0,t=t,sun=(.8,.4,.3),sunc=(1.6,1.2,.85));c=ctx(f);glow(c,'How? Nobody knows',145,W/2,330,t,68.5,71.2,WH);return f,c
    k=S(t,73.9,75.6);f=aer(V3(t,(71.2,(3,78,-14),(3,0,PZ),46),(73.8,(3.6,72,-14),(3.6,0,PZ),46),(75.6,(CXp[0],24,CXp[2]+7),(CXp[0],-1.5,CXp[2]-.8),42),(77.6,(CXp[0],21,CXp[2]+6),(CXp[0],-1.5,CXp[2]-.6),42)),t=t);c=ctx(f);glow(c,'12 years',250,W/2,330,t,71.35,72.85,YL);glow(c,'On Google Earth',165,W/2,330,t,72.95,75.0,WH);glow(c,'Zoom in',270,W/2,330,t,75.95,99,YL)
    if t>75.4:ringc(c,pop(t,75.4,.35),300,YL,t=t)
    return f,c
CUT=[8.09,18.1,29.94,41.88,57.22,67.95]
SCN=[A,B,Cc,D_,E_,F,G]
import json
AN=json.load(open('/home/claude/v59/an.json'));CUT[2]=31.72;_fr=None
def TT_(t):return t if t<29.80 else float(np.interp(t,[a for a,_ in AN],[b for _,b in AN]))
