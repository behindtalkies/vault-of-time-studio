exec(open('/home/claude/lib36.py').read());exec(open('/home/claude/v40/geo.py').read())
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120)
M8=zlay('/home/claude/v40/m8.png',-110.2,36,8,120);M10=zlay('/home/claude/v40/m10.png',-110.55,35.95,10,120);TC=zlay('/home/claude/v40/tc.png',-111.235,36.125,14,90)
AZT,DLT=(40,140,255),(255,140,30)                      # Arizona time blue, daylight time orange
def pm(cam,fog=.35):return paint(cam,[WO,WD_,DAY,M8,M10,TC],al=[1,lz(cam,12,18),lz(cam,16,26),lz(cam,60,95),lz(cam,190,300),lz(cam,2600,4200)],bg=(70,96,140),fog=fog)
def mfill(c,cam,Ls,col,al,w=0,la=1.):                   # area with holes
    c.new_path()
    for L in Ls:
        Q=P(cam,L)
        if len(Q)<3:continue
        c.move_to(clip(Q[0][0],-9000,9000),clip(Q[0][1],-9000,9000));[c.line_to(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in Q[1:]];c.close_path()
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD);rgb(c,col,al);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING)
    if w:
        for L in Ls:
            Q=[(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in P(cam,L)]
            if len(Q)>2:gline(c,Q,col,w,la,True)
def zones(c,cam,n=1.,h=1.,j=1.,m=1.,w=7,al=.42):
    if n>0:mfill(c,cam,[NAV,HOP,MOE],DLT,al*n,w,n)
    if h>0:mfill(c,cam,[HOP,JED],AZT,(al+.06)*h,w,h)
    if m>0:mfill(c,cam,[MOE],AZT,(al+.06)*m,w,m)
    if j>0:mfill(c,cam,[JED],DLT,(al+.08)*j,w,j)
def clk(c,x,y,r,h,col,q=1.,sp=0):                       # clock; h = hour, sp = spin of the minute hand (0..1)
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.arc(6,14,r*1.10,0,7);rgb(c,(0,0,0),.35);c.fill();c.new_path();c.arc(0,0,r*1.10,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(0,0,r*1.04,0,7);rgb(c,col,1);c.fill();c.new_path();c.arc(0,0,r*.86,0,7);rgb(c,(250,250,246),1);c.fill()
    for i in range(12):a=i*math.pi/6;k=.70 if i%3==0 else .76;path(c,[(r*k*math.sin(a),-r*k*math.cos(a)),(r*.82*math.sin(a),-r*.82*math.cos(a))]);c.set_line_width(r*(.055 if i%3==0 else .03));rgb(c,(40,46,60),1);c.stroke()
    c.set_line_cap(C.LINE_CAP_ROUND)
    for a,l,w in((h*math.pi/6,.46,.105),(2*math.pi*sp,.66,.07)):path(c,[(0,0),(r*l*math.sin(a),-r*l*math.cos(a))]);c.set_line_width(r*w);rgb(c,(26,30,42),1);c.stroke()
    c.new_path();c.arc(0,0,r*.08,0,7);rgb(c,col,1);c.fill();c.restore()
def flip(t,X,a=12.,b=11.):                              # clock hour that jumps at the times in X: 12, 11, 12, ...
    n=sum(t>=x for x in X);v0,v1=(a,b) if n%2 else (b,a)
    if n==0:return a,0,0
    u=S(t,X[n-1],X[n-1]+.34);return mix(v0,v1,u),u*(-1 if n%2 else 1),n
RT=[(-111.2385,36.1335)]+RTE;DR=[0]
for _a,_b in zip(RT,RT[1:]):DR.append(DR[-1]+math.hypot((_b[0]-_a[0])*.81,_b[1]-_a[1])*69)
_o=DR[1];CR=[_o+m for m in(0,9.49,17.66,81.14,87.14,92.53)];END_=_o+100
def at(d):
    d=clip(d,0,DR[-1]);i=min(max(0,int(np.searchsorted(DR,d,'right'))-1),len(RT)-2);u=(d-DR[i])/max(1e-9,DR[i+1]-DR[i]);return mix(RT[i][0],RT[i+1][0],u),mix(RT[i][1],RT[i+1][1],u)
def mile(t,T,D):return float(np.mean([np.interp(t+e,T,D) for e in np.linspace(-.22,.22,9)]))
def car(c,cam,d,q=1.,col=(225,40,36)):
    a,b=cam(*at(d-.35)),cam(*at(d+.35));x,y=(a[0]+b[0])/2,(a[1]+b[1])/2;an=math.atan2(b[1]-a[1],b[0]-a[0]);c.save();c.translate(x,y);c.rotate(an);c.scale(q,q*.86)
    def rr(X,Y,w,h,r):c.new_path();c.arc(X+r,Y+r,r,math.pi,1.5*math.pi);c.arc(X+w-r,Y+r,r,1.5*math.pi,0);c.arc(X+w-r,Y+h-r,r,0,.5*math.pi);c.arc(X+r,Y+h-r,r,.5*math.pi,math.pi);c.close_path()
    rr(-60,-24,128,64,24);rgb(c,(0,0,0),.4);c.fill();rr(-66,-35,132,70,26);rgb(c,WH,1);c.fill();rr(-61,-30,122,60,22);rgb(c,col,1);c.fill();rr(-34,-25,66,50,14);rgb(c,(30,40,56),1);c.fill();rr(-22,-23,36,46,9);rgb(c,tuple(int(v*.86) for v in col),1);c.fill()
    for s_ in(-1,1):c.new_path();c.arc(56,s_*19,7,0,7);rgb(c,(255,244,190),1);c.fill()
    c.restore();return x,y
def road(c,cam,w=9,al=1.):
    Q=[p for p in P(cam,RT) if -3000<p[0]<4000 and -3000<p[1]<5000]
    if len(Q)>2:path(c,Q);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w*2.1);rgb(c,(20,22,30),.8*al);c.stroke();path(c,Q);c.set_line_width(w*1.3);rgb(c,(246,240,224),al);c.stroke()
XA=[.45,1.05,1.75,2.55,3.15,3.75]
def A(t):
    d=mile(t,[-.5,*XA,4.6,6.5],[_o-3,*CR,END_-6,END_]);x,y=at(d);cam=zc(t,(-.3,-111.12,36.02,900,40,-12),(1.75,-110.95,35.93,660,34,-6),(2.6,-110.25,35.80,760,32,3),(4.4,-109.98,35.73,980,30,6)) if t<4.45 else zc(t,(4.45,-110.6,35.93,560,18,3),(6.25,-110.6,35.93,600,10,0))
    f=pm(cam,.3);c=ctx(f);zones(c,cam,w=6);road(c,cam)
    if t<4.45:
        car(c,cam,d,1.25);h,sp,n=flip(t,XA);clk(c,W/2,430,190,h,DLT if n%2==0 else AZT,1+.10*max(0,1-(t-(XA[n-1] if n else -9))/.25),sp)
        for i,q in enumerate(XA):
            if t>q:c.new_path();c.arc(W/2+(i-2.5)*92,712,30*pop(t,q,.25),0,7);rgb(c,AZT if i%2==0 else DLT,1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke()
    else:
        for i,m in enumerate(CR):
            X,Y,_=cam(*at(m));k=pop(t,4.5+.05*i,.25);c.new_path();c.arc(X,Y,30*k+.01,0,7);rgb(c,RE,1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke()
        glow(c,'Under 100 miles',145,W/2,330,t,4.6,6.24,YL)
    return f,c
SK=[k for k in ST if k not in('02','15','72','60','66','69','78','04')]
def usa(c,cam,k,col,az=1.,azc=AZT,al=.40):
    for i,s_ in enumerate(SK):
        q=clip(k*1.5-.5*((i*7)%len(SK))/len(SK),0,1)
        if q>0:
            for L in ST[s_]:
                if len(L)>40 or len(ST[s_])<3:fill(c,cam,L,col,al*q)
    states(c,cam,.75)
    if az>0:fill(c,cam,pl('04'),azc,.62*az,9*az+.01)
def B(t):
    if t<11.8:
        cam=zc(t,(6.24,-97,39,16.5,22,-3),(10.3,-98,38.5,17.5,16,0),(11.8,-104,37,24,16,1));f=pm(cam);c=ctx(f);usa(c,cam,S(t,8.4,9.7),DLT,S(t,10.7,11.1));u=S(t,8.75,9.9);clk(c,W/2,430,190,mix(2,3,u),DLT,pop(t,7.0,.35),u);glow(c,'+1 hour',150,W/2,735,t,9.6,10.6,DLT)
        x,y,_=cam(-111.8,34.4);lay(c,'Arizona',96,clip(x,230,800),y+230,t,10.75,99,-3);return f,c
    cam=zc(t,(11.8,-112.0,33.9,150,36,-4),(15.5,-111.8,34.1,172,30,3));f=pm(cam,.2);k=.10+.05*math.sin(t*5);f[...,:3]=cv2.addWeighted(f[...,:3],1-k,np.full((H,W,3),(40,130,255),np.uint8),k,0);c=ctx(f);gline(c,P(cam,pl('04')),AZT,10,1,True)
    q=pop(t,12.0,.4);y=mix(520,760,S(t,14.1,15.5));sun(c,790,y,1.9*q,t);glow(c,'So hot',200,W/2,330,t,12.1,13.7,(255,90,30));glow(c,'No thanks',165,W/2,330,t,13.75,15.5,AZT);return f,c
def sun(c,x,y,q,t):
    if q<=.02:return
    for i in range(12):a=i*math.pi/6+t*.3;path(c,[(x+q*96*math.cos(a),y+q*96*math.sin(a)),(x+q*142*math.cos(a),y+q*142*math.sin(a))]);c.set_line_width(17*q);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(255,214,70),1);c.stroke()
    c.new_path();c.arc(x,y,76*q,0,7);rgb(c,(255,204,50),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke()
def nav(t):
    cam=zc(t,(15.5,-111.2,34.9,150,30,3),(17.6,-110.4,36.1,250,22,0),(22,-109.9,36.4,235,16,-1),(27.3,-110.1,36.0,275,12,0));f=pm(cam,.3);c=ctx(f)
    for k,s_ in(('49','Utah'),('35','New Mexico')):fill(c,cam,pl(k),DLT,.26*S(t,21.6,22.3))
    for k in('04','49','35','08'):
        L=P(cam,pl(k));path(c,L,True);c.set_line_width(6);rgb(c,WH,.85);c.stroke()
    fill(c,cam,pl('04'),AZT,.24);n=S(t,16.1,17.0);d=S(t,25.6,26.6);col=tuple(int(mix(a,b,d)) for a,b in zip((60,235,190),DLT));mfill(c,cam,[NAV],col,.42*n,9,n)
    x,y,_=cam(-109.9,36.35);lay(c,'Navajo Nation',92,clip(x,350,730),y-10,t,17.35,99,-3);x,y,_=cam(-110.9,37.45);lay(c,'Utah',110,clip(x,200,800),y,t,19.75,24.3,-3);x,y,_=cam(-108.1,35.6);lay(c,'New Mexico',82,min(x,790),y+130,t,20.5,24.3,-3);x,y,_=cam(-111.6,34.5);lay(c,'Arizona',100,clip(x,230,800),y,t,18.8,24.3,-3);glow(c,'One time for all',145,W/2,330,t,24.2,27.36,YL);return f,c
def hopi(t):
    if t<34.91:
        cam=zc(t,(27.36,-110.2,36.0,300,14,0),(30.0,-110.45,35.85,520,22,-3),(34.91,-110.45,35.85,470,16,2));f=pm(cam,.3);c=ctx(f);h=S(t,28.7,29.4);zones(c,cam,1,h,0,h,8);x,y,_=cam(-110.6,36.0);lay(c,'Hopi',150,x,y,t,29.0,99,-3)
        q,u=pop(t,32.3,.4),pop(t,33.55,.35);donut(c,W/2,1460,q);glow(c,'Different time',150,W/2,330,t,33.4,34.91,AZT);clk(c,W/2,1460,82,11,AZT,u)
        return f,c
    cam=zc(t,(34.91,-110.45,35.85,500,18,2),(37.4,-110.17,35.80,1050,30,-4),(39.44,-110.17,35.80,1150,24,0));f=pm(cam,.3);c=ctx(f);j=S(t,36.3,36.9);zones(c,cam,1,1,j,1,8);x,y,_=cam(-110.16,35.785);lay(c,'Navajo',105,x,y+8,t,36.8,99,-3);x,y,_=cam(-110.30,35.97);lay(c,'Hopi',120,clip(x,200,800),y,t,35.1,99,-3);return f,c
def donut(c,x,y,q):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.set_line_cap(C.LINE_CAP_ROUND);R0=150
    for r,w,col,al,o in((R0,118,(0,0,0),.35,16),(R0,118,WH,1,0),(R0,104,(214,150,82),1,0),(R0,84,(255,140,60),1,-3)):c.new_path();c.arc(0,o,r,0,7);c.set_line_width(w);rgb(c,col,al);c.stroke()
    r=np.random.default_rng(3)
    for i in range(34):
        a=r.random()*6.28;d=R0+(r.random()-.5)*62;b=r.random()*3.14;X,Y=d*math.cos(a),d*math.sin(a)-3;path(c,[(X-9*math.cos(b),Y-9*math.sin(b)),(X+9*math.cos(b),Y+9*math.sin(b))]);c.set_line_width(7);rgb(c,((255,255,255),(255,236,90),(90,200,255),(255,90,140))[i%4],1);c.stroke()
    c.restore()
XF=[42.05,44.2,45.45,46.45,47.5,48.7]
def drive(t):
    d=mile(t,[39.0,41.2,*XF,50.4],[0,_o*.55,*CR,_o+97.5]);x,y=at(d);z=math.exp(np.interp(t,[39.4,41.0,42.6,44.2,45.3,46.0,46.9,49.97],[math.log(v) for v in(5200,5600,3300,1250,820,900,1350,1300)]));z=z if t<39.4 else math.exp(np.mean([np.interp(t+e,[39.4,41.0,42.6,44.2,45.3,46.0,46.9,49.97],[math.log(v) for v in(5200,5600,3300,1250,820,900,1350,1300)]) for e in np.linspace(-.4,.4,9)]))
    cam=Cam(x,y+190/z,z,34,mix(-6,5,(t-39.4)/10.5));f=pm(cam,.3);c=ctx(f);zones(c,cam,w=8,al=.36);road(c,cam,10);car(c,cam,d if t>40 else max(d,.02),1.6);h,sp,n=flip(t,XF);n_=n;clk(c,W/2,400,200,h,DLT if n%2==0 else AZT,1+.10*max(0,1-(t-(XF[n-1] if n else -9))/.25),sp);T=[40.2]+XF
    for i in range(7):glow(c,('12:00','11:00')[i%2],165,W/2,735,t,T[i]+(.05 if i else 0),(T+[49.97])[i+1],DLT if i%2==0 else AZT)
    if t<42.2:X,Y,_=cam(-111.236,36.137);lay(c,'Tuba City',100,clip(X,270,800),Y-140,t,39.9,42.0,-3)
    return f,c
_ng=[None]
def game(t):
    if _ng[0] is None:
        y=np.linspace(0,1,H)[:,None,None];o=np.float32([70,40,26])*(1-y)+np.float32([110,90,150])*y;_ng[0]=np.dstack([np.broadcast_to(o,(H,W,3)).astype(np.uint8),np.full((H,W),255,np.uint8)])
    z=1+.05*S(t,49.97,56.5);f=np.ascontiguousarray(_ng[0].copy());c=ctx(f);c.save();c.translate(W/2,1000);c.scale(z,z);c.translate(-W/2,-1000)
    path(c,[(-200,1010),(W+200,1010),(W+200,H+200),(-200,H+200)],True);rgb(c,(70,58,50),1);c.fill();q=lambda u,v:(W/2+(u-.5)*(620+1180*v),1050+560*v**1.25);path(c,[q(0,0),q(1,0),q(1,1),q(0,1)],True);rgb(c,(44,128,56),1);c.fill()
    for i in range(0,10,2):path(c,[q(i/10,0),q((i+1)/10,0),q((i+1)/10,1),q(i/10,1)],True);rgb(c,(60,150,68),1);c.fill()
    for i in range(11):path(c,[q(i/10,0),q(i/10,1)]);c.set_line_width(5);rgb(c,WH,.85);c.stroke()
    path(c,[q(0,0),q(1,0),q(1,1),q(0,1)],True);c.set_line_width(9);rgb(c,WH,1);c.stroke()
    for x in(150,930):                                  # floodlights
        path(c,[(x,1050),(x,560)]);c.set_line_width(16);rgb(c,(150,154,164),1);c.stroke();c.rectangle(x-80,500,160,76);rgb(c,(60,64,76),1);c.fill();on=1-S(t,55.0,55.5)
        for i in range(8):X,Y=x-58+38*(i%4),522+34*(i//4);c.new_path();c.arc(X,Y,13,0,7);rgb(c,(255,250,214) if on>.5 else (120,120,120),1);c.fill()
        if on>0:g=C.RadialGradient(x,540,10,x,540,420);g.add_color_stop_rgba(0,1,.96,.8,.5*on);g.add_color_stop_rgba(1,1,.96,.8,0);c.set_source(g);c.rectangle(x-420,120,840,840);c.fill()
    c.rectangle(300,640,480,250);rgb(c,(20,24,34),1);c.fill_preserve();c.set_line_width(12);rgb(c,(220,224,232),1);c.stroke()
    for x in(380,700):path(c,[(x,896),(x,1050)]);c.set_line_width(18);rgb(c,(150,154,164),1);c.stroke()
    over=t>55.2
    if over and (t-55.2)%.5<.38:
        su,w,h=text('GAME OVER',72,(255,70,50),XB)[:3];c.set_source_surface(su,540-w/2,765-h/2);c.paint()
    if not over:
        su,w,h=text('HOME 21  AWAY 14',44,(255,206,70),XB)[:3];c.set_source_surface(su,540-w/2,765-h/2);c.paint()
    if not over:
        for i,(a,b) in enumerate(((.34,.3),(.42,.55),(.40,.8),(.58,.25),(.56,.5),(.60,.78))):
            u=a+.03*math.sin(t*2.4+i);X,Y=q(u,b);s_=.6+.6*b;c.new_path();c.arc(X,Y-58*s_,13*s_,0,7);rgb(c,(240,200,60) if i<3 else (240,240,250),1);c.fill();path(c,[(X,Y-44*s_),(X,Y-16*s_)]);c.set_line_width(24*s_);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(190,40,40) if i<3 else (40,80,190),1);c.stroke()
            for k in(-1,1):path(c,[(X,Y-14*s_),(X+k*(8+6*math.sin(t*9+i))*s_,Y)]);c.set_line_width(8*s_);c.stroke()
    c.rectangle(-300,1668,W+600,170);rgb(c,(52,54,62),1);c.fill();[(c.rectangle(-200+i*190,1748,100,10),rgb(c,(255,214,70),1),c.fill()) for i in range(9)];u=S(t,52.6,55.3);x=mix(-240,470,u);c.save();path(c,[(-900,1700),(900,1700),(900,1860),(-900,1860)],True) if 0 else None;c.translate(x,1790);c.scale(1.9,1.9);side(c,t,u);c.restore();c.restore()
    clk(c,190,330,120,mix(6,7,S(t,53.6,54.7)),DLT,pop(t,52.4,.3),S(t,53.6,54.7));glow(c,'Real life',175,W/2,300,t,50.9,52.3,YL);glow(c,'Missed it',140,670,330,t,54.95,56.5,RE);return f,c
def side(c,t,u):                                        # car from the side
    c.save();c.scale(1,.15);c.new_path();c.arc(0,30,120,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();c.new_path();c.move_to(-116,-14);c.line_to(-112,-52);c.curve_to(-90,-60,-76,-60,-66,-62);c.curve_to(-48,-98,-34,-100,4,-100);c.curve_to(36,-100,48,-84,64,-60);c.curve_to(96,-58,116,-50,118,-14);c.close_path();rgb(c,(225,40,36),1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke()
    path(c,[(-54,-62),(-36,-90),(-6,-90),(-6,-62)],True);rgb(c,(40,54,74),1);c.fill();path(c,[(4,-62),(4,-90),(32,-86),(50,-62)],True);c.fill();c.rectangle(106,-44,12,12);rgb(c,(255,244,180),1);c.fill()
    for x in(-68,70):
        c.new_path();c.arc(x,-12,24,0,7);rgb(c,(24,24,30),1);c.fill();c.new_path();c.arc(x,-12,11,0,7);rgb(c,(200,204,212),1);c.fill();a=u*40;path(c,[(x-10*math.cos(a),-12-10*math.sin(a)),(x+10*math.cos(a),-12+10*math.sin(a))]);c.set_line_width(4);rgb(c,(90,94,104),1);c.stroke()
def nov(t):
    if t<61.2:
        cam=zc(t,(56.5,-97,39,16.5,20,2),(59.5,-98,38.6,17.2,14,0),(61.2,-104,37,26,14,-1));f=pm(cam);c=ctx(f);u=S(t,58.8,59.9);k=1-u
        for s_ in SK:
            for L in ST[s_]:
                if len(L)>40 or len(ST[s_])<3:fill(c,cam,L,DLT,.40*k)
        states(c,cam,.75);fill(c,cam,pl('04'),AZT,.62,9);clk(c,W/2,430,190,mix(2,1,S(t,58.75,59.85)),DLT if u<.5 else (90,110,140),pop(t,56.75,.35),-S(t,58.75,59.85));glow(c,'Back 1 hour',145,W/2,735,t,59.0,60.4,WH);return f,c
    cam=zc(t,(61.2,-111.2,34.6,140,24,-3),(63.4,-111.3,34.7,166,14,0),(65.7,-111.0,35.0,196,8,2));f=pm(cam,.25);c=ctx(f);k=S(t,62.2,63.1);fill(c,cam,pl('04'),AZT,.36);col=tuple(int(mix(a,b,k)) for a,b in zip(DLT,AZT));mfill(c,cam,[NAV,HOP,MOE],col,.44,8,1-.55*k);mfill(c,cam,[JED],col,.44,5,1-.8*k);mfill(c,cam,[HOP,JED],AZT,.36,6,1-.6*k);gline(c,P(cam,pl('04')),AZT,12,1,True);clk(c,W/2,430,190,12,AZT,pop(t,62.7,.35),0);glow(c,'One time',185,W/2,745,t,63.1,99,GR);x,y,_=cam(-111.7,33.7);lay(c,'Arizona',130,x,y,t,61.35,99,-3);return f,c
CUT=[4.45,6.24,11.8,15.5,27.36,34.91,39.42,49.97,56.5,61.2]
SCN=[A,A,B,B,nav,hopi,hopi,drive,game,nov,nov]
