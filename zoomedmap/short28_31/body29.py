RV=json.load(open('riv.json'));COL=json.load(open('col.json'));ST=json.load(open('/home/claude/states.json'))
BASE=Lay('base2.png',-132,52,70,0);WEST=zlay('west.png',-110.8,36.3,8,220);MID=zlay('mid.png',-115.12,32.25,10,120);MIDG=zlay('midg.png',-115.12,32.25,10,120);DEL=zlay('delta.png',-114.95,32.15,11,120);MOR=zlay('mor.png',-114.75,32.66,13,160);GC=zlay('gc.png',-112.11,36.10,12,160)
def LL(cam,g=0,gc=0):
    L=[BASE,WEST,MID,DEL];A_=[1,1,lz(cam,250,600),lz(cam,1300,2600)*(1-g)]
    if g>0:L.insert(3,MIDG);A_.insert(3,g)
    L+=[MOR];A_+=[lz(cam,2600,5000)]
    if gc:L,A_=[BASE,WEST,GC],[1,1,lz(cam,500,1100)]
    return L,A_
def pm(cam,g=0,gc=0,fog=.55):L,a=LL(cam,g,gc);return paint(cam,L,al=a,fog=fog)
DAM=(-114.7280,32.7051);SEA=RV['de'][-1];N_=len(RV['de']);IDAM=min(range(N_),key=lambda i:math.dist(RV['de'][i],DAM));DOWN=RV['de'][IDAM:];UP=RV['de'][:IDAM+1]
IM=min(range(len(RV['mo'])),key=lambda i:math.dist(RV['mo'][i],DAM));MUP,MDN=RV['mo'][:IM+1],RV['mo'][IM:]
P=lambda cam,L:[p for p in (cam(*p) for p in L) if 0<p[2]<12]
exec(open("/home/claude/t3d.py").read())
GC3=P3(np.load('Z3.npy'),cv2.imread('T3.png'),1/15.4*1.35);GR3=json.load(open('gr3.json'))
def canyon(t,*k):v=K(t,*k);g=GC3.view(*v);f=g.draw(hz=(520,1300));c=ctx(f);[flow(c,q,t,15,1,-170) for q in g.line(GR3,2)];return f,c
def ring(c,x,y,q,col,r=80):
    if q>.01:
        for ww,cc,al in((26,col,.3),(13,WH,1),(8,col,1)):c.new_path();c.arc(x,y,r*q,0,7);c.set_line_width(ww);rgb(c,cc,al);c.stroke()
def A(t):
    f,c=canyon(t,(0,925,650,182,640,585,1150,480),(2.5,775,570,140,500,590,1150,560));glow(c,'Grand Canyon',150,W/2,330,t,1.15,2.4,OG);return f,c
def dry(t):
    cam=zc(t,(2.4,-114.90,32.44,1000,26,3),(4.5,-114.90,32.20,960,26,-2),(5.55,-114.89,32.17,980,26,-3));f=pm(cam);c=ctx(f);u=S(t,2.5,3.3);flow(c,P(cam,UP),t,15,1,150,u);k=S(t,3.3,4.1);L=P(cam,DOWN);dash(c,part(L,k),9,.95,(255,214,150),(20,22))
    x,y,_=cam(*DAM);ring(c,x,y,pop(t,3.95,.25),RE,66);p=cam(*SEA);lay(c,'The sea',120,min(770,p[0]+30),min(1420,p[1]+95),t,4.75,9,-4);glow(c,'Almost never',160,W/2,235,t,3.35,5.5,RE);return f,c
def trip(t):
    u=S(t,5.9,10.6);u=.0+u;i=u*(len(COL)-1);D7=trip.d;L=part(COL,u);hd=L[-1];z=[330,150,150,330];cam=zc(t,(5.5,-106.3,39.9,420,44,-14),(6.9,-106.9,39.6,330,44,-16),(8.2,-109.6,38.0,190,40,-22),(9.7,-112.6,35.2,190,38,-18),(11.4,-114.5,32.7,330,36,-6));f=pm(cam);c=ctx(f)
    flow(c,P(cam,L),t,13,1,170);x,y,_=cam(*hd);c.new_path();c.arc(x,y,17,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(x,y,30+5*math.sin(t*9),0,7);c.set_line_width(5);rgb(c,BLU,.9);c.stroke()
    q=cam(-106.6,40.0);lay(c,'Rocky Mountains',118,W/2,560,t,6.45,7.7,-5);n=int(round(1450*u/10)*10);glow(c,f'{n:,} miles',165,W/2,330,t,7.9,11.4,BL)
    q=cam(-115.0,32.35);lay(c,'Mexico',130,W/2+60,1450,t,10.4,11.45,-4);return f,c
def delta(t):
    dr=S(t,14.8,16.3);g=S(t,11.5,12.7)*(1-dr);cam=zc(t,(11.36,-114.95,32.36,820,24,3),(13.4,-115.02,32.28,900,14,0),(16.9,-114.99,32.25,960,22,-3));f=pm(cam,g=max(1e-3,g));c=ctx(f);flow(c,P(cam,UP),t,13);flow(c,P(cam,DOWN),t,13,1-dr);gline(c,P(cam,RV['delta']),GR,8,R(t,12.3,12.8)*(1-dr),True)
    a=R(t,13.35,13.6)*(1-R(t,14.6,14.85))
    if a>0:
        D=max(ST['10'],key=len);cx,cy=-75.5,39.12;k=math.cos(math.radians(32.2));q=math.cos(math.radians(cy));D=[((p[0]-cx)*q/k-115.08+.03,(p[1]-cy)+32.15) for p in D];D=[(p[0],p[1]) for p in D];path(c,P(cam,D),True);rgb(c,WH,.30*a);c.fill();gline(c,P(cam,D),WH,8,a,True);lay(c,'Delaware',96,cam(-115.05,32.05)[0],cam(-115.05,32.15)[1],t,13.8,14.8,-80)
    glow(c,'Green delta',160,W/2,330,t,12.55,13.4,GR);glow(c,'Bigger than Delaware',118,W/2,265,t,13.45,14.75,GR);glow(c,'Now mostly dry',150,W/2,330,t,15.1,16.85,OG);return f,c
def cities(t):
    cam=zc(t,(16.87,-111.5,36.2,96,30,0),(18.4,-111.6,36.2,72,20,0),(23.1,-111.6,36.2,74,16,-2));f=pm(cam);c=ctx(f);flow(c,P(cam,COL),t,11);glow(c,'Who took it?',165,W/2,330,t,16.95,18.6,BL)
    for i,(s_,lo,la,(sx,sy),a,dx,dy) in enumerate((('Los Angeles',-118.24,34.05,(-114.15,34.30),19.8,190,92),('Las Vegas',-115.14,36.17,(-114.4,36.05),20.62,-30,-70),('Phoenix',-112.07,33.45,(-114.15,34.30),21.42,95,82),('Denver',-104.99,39.74,(-106.0,40.0),22.08,-40,-76))):
        u=S(t,a-.28,a+.3);x0,y0,_=cam(sx,sy);x1,y1,_=cam(lo,la)
        if u>0:
            mx,my_=(x0+x1)/2+(y1-y0)*.18,(y0+y1)/2-(x1-x0)*.18;Q=[((1-k)**2*x0+2*k*(1-k)*mx+k*k*x1,(1-k)**2*y0+2*k*(1-k)*my_+k*k*y1) for k in np.linspace(0,1,24)];flow(c,Q,t,9,1,140,u);q=pop(t,a,.28);c.new_path();c.arc(x1,y1,max(.01,46*q),0,7);rgb(c,YL,.30);c.fill();c.new_path();c.arc(x1,y1,max(.01,19*q),0,7);rgb(c,(255,226,120),1);c.fill();lay(c,s_,74,clip(x1+dx,215,870),y1+dy,t,a,99,-3)
    return f,c
def tank(c,x,yb,w,h,q,t,col,lab,tl,al=1):            # glass column of water
    d=w*.17;c.save()
    def el(y):c.save();c.translate(x,y);c.scale(w/2,d);c.new_path();c.arc(0,0,1,0,7);c.restore()
    c.save();c.translate(x+18,yb+12);c.scale(w*.62,d*1.3);c.new_path();c.arc(0,0,1,0,7);c.restore();rgb(c,(0,0,0),.45);c.fill();hh=max(2,h*q);y=yb-hh
    g=C.LinearGradient(x-w/2,0,x+w/2,0);[g.add_color_stop_rgba(p,*[clip(v*k/255,0,1) for v in col],.93) for p,k in((0,.55),(.22,1.15),(.5,.95),(1,.5))]
    c.new_path();c.move_to(x-w/2,y);c.line_to(x-w/2,yb);c.save();c.translate(x,yb);c.scale(w/2,d);c.arc_negative(0,0,1,math.pi,0);c.restore();c.line_to(x+w/2,y);c.close_path();c.set_source(g);c.fill();el(y);rgb(c,tuple(int(min(255,v*1.1+50)) for v in col),1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,.9);c.stroke();c.restore();lay(c,lab,64,x,yb+d+74,t,tl,99,0)
def farms(t):
    cam=zc(t,(23.03,-115.45,32.85,2300,50,-10),(27.25,-115.50,32.98,2700,52,4));f=pm(cam);f=cv2.convertScaleAbs(f,alpha=mix(1,.66,R(t,23.5,24.0)));f[...,3]=255;c=ctx(f);tank(c,320,1310,300,756,S(t,23.7,25.0),t,(60,190,90),'Farms',23.3);tank(c,770,1310,300,270,S(t,24.9,25.7),t,(50,150,240),'Cities + industry',25.25);glow(c,'Nearly 3x',185,W/2,350,t,24.2,27.2,GR);return f,c
def cow(c,x,y,q,t,ph=0,flip=1,col=(238,232,222),sp=(52,40,36)):
    c.save();c.translate(x,y);c.scale(q*flip,q);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.save();c.scale(1,.22);c.new_path();c.arc(10,0,150,0,7);c.restore();rgb(c,(0,0,0),.40);c.fill();n=8*math.sin(t*3.2+ph)
    def body():c.new_path();c.move_to(-120,-178);c.curve_to(-60,-196,50,-190,104,-186);c.curve_to(134,-176,136,-120,118,-96);c.curve_to(60,-66,-60,-62,-112,-84);c.curve_to(-140,-110,-142,-160,-120,-178);c.close_path()
    for x_ in(-102,-70,72,104):path(c,[(x_,-96),(x_+(-3 if x_<0 else 3),-4)]);c.set_line_width(25);rgb(c,tuple(int(v*(.70 if x_ in(-70,72) else .92)) for v in col),1);c.stroke();path(c,[(x_+(-3 if x_<0 else 3),-12),(x_+(-3 if x_<0 else 3),-2)]);rgb(c,sp,1);c.stroke()
    path(c,[(-126,-164),(-148,-120+n*.4),(-146,-74+n)]);c.set_line_width(8);rgb(c,col,1);c.stroke();c.new_path();c.arc(-146,-66+n,11,0,7);rgb(c,sp,1);c.fill();c.new_path();c.arc(-78,-74,24,0,7);rgb(c,(238,168,164),1);c.fill()
    body();rgb(c,col,1);c.fill();c.save();body();c.clip();[(c.save(),c.translate(a,b),c.scale(1,h/w),c.new_path(),c.arc(0,0,w,0,7),c.restore(),rgb(c,sp,1),c.fill()) for a,b,w,h in((-70,-166,46,34),(16,-120,40,34),(84,-172,34,26),(-122,-100,26,30))];c.new_path();c.rectangle(-150,-92,300,40);rgb(c,(0,0,0),.10);c.fill();c.restore()
    c.save();c.translate(112,-158);c.rotate(.50+.05*math.sin(t*3.2+ph));path(c,[(0,0),(58,10)]);c.set_line_width(58);rgb(c,col,1);c.stroke();c.save();c.translate(84,22);c.rotate(.35);path(c,[(0,-8),(44,6)]);c.set_line_width(48);rgb(c,sp,1);c.stroke();path(c,[(2,-10),(40,2)]);c.set_line_width(18);rgb(c,col,1);c.stroke();path(c,[(54,10),(62,12)]);c.set_line_width(38);rgb(c,(238,178,170),1);c.stroke();c.new_path();c.arc(68,4,3.5,0,7);rgb(c,sp,1);c.fill();c.new_path();c.arc(18,-14,6,0,7);rgb(c,(20,14,12),1);c.fill();path(c,[(-20,-26),(-46,-34)]);c.set_line_width(17);rgb(c,sp,1);c.stroke();path(c,[(-6,-34),(-10,-54),(2,-62)]);c.set_line_width(8);rgb(c,(232,214,176),1);c.stroke();c.restore();c.restore();c.restore()
def cows(t):
    cam=zc(t,(27.2,-115.52,33.04,3300,58,5),(31.2,-115.46,33.06,3900,58,-3));f=pm(cam);c=ctx(f);q=S(t,28.0,29.3);x,y=W/2,560;R_=205*pop(t,27.25,.35)
    if R_>4:                                            # a drop of water, almost half of it green
        def drop():c.new_path();c.move_to(x,y-R_*1.45);c.curve_to(x+R_*.35,y-R_*.75,x+R_,y-R_*.35,x+R_,y+R_*.12);c.arc(x,y+R_*.12,R_,0,math.pi);c.curve_to(x-R_,y-R_*.35,x-R_*.35,y-R_*.75,x,y-R_*1.45);c.close_path()
        c.save();c.translate(14,18);drop();c.restore();rgb(c,(0,0,0),.35);c.fill();drop();rgb(c,(40,140,245),.95);c.fill();c.save();drop();c.clip();yy=y+R_*1.12-q*R_*1.03;c.new_path();c.move_to(x-R_*1.1,yy);[c.line_to(x+R_*(k/10-1.1),yy+9*math.sin(k*.9+t*5)) for k in range(23)];c.line_to(x+R_*1.2,y+R_*1.3);c.line_to(x-R_*1.2,y+R_*1.3);c.close_path();rgb(c,(46,190,84),1);c.fill();c.restore();drop();c.set_line_width(9);rgb(c,WH,1);c.stroke();c.new_path();c.arc(x-R_*.45,y-R_*.05,R_*.13,0,7);rgb(c,WH,.75);c.fill()
    glow(c,'Almost half',165,W/2,915,t,27.4,31.2,GR);a=[pop(t,30.0+.14*i,.3) for i in range(3)]
    for i,(X,Y,k,fl) in enumerate(((250,1290,1.10,1),(815,1280,1.05,-1),(520,1430,1.35,1))):
        if a[i]>.02:cow(c,X,Y,k*a[i],t,i*2,fl,*(((238,232,222),(52,40,36)),((176,98,54),(240,226,210)),((238,232,222),(52,40,36)))[i])
    return f,c
def gate(c,cam,up,t,al=1):                             # the dam: piers, a road on top, five steel gates
    dx,dy=.0052,-.0016;ux,uy=dy*.22,-dx*.22*.84;o=lambda k,s_:(DAM[0]+dx*(k-.5)*2+ux*s_,DAM[1]+dy*(k-.5)*2*.84+uy*s_);n=5;s=cam.z/26000.
    for i in range(n):
        a,b=(i+.18)/n,(i+.82)/n;h=up*96*s
        if up>.05:Q=[o(a,-.2),o(b,-.2),o(b,-7*up),o(a,-7*up)];path(c,[cam(*p) for p in Q],True);rgb(c,(120,205,255),.85);c.fill();path(c,[cam(*o((a+b)/2,-.4)),cam(*o((a+b)/2,-7*up))]);c.set_dash((18,26),-(t*260)%44);c.set_line_width(16*s);rgb(c,WH,.9);c.stroke();c.set_dash([])
        box(c,cam,[o(a,.25),o(b,.25),o(b,-.25),o(a,-.25)],h,h+92*s,(214,88,52),al)
    for i in range(n+1):a=i/n;box(c,cam,[o(a-.036,1),o(a+.036,1),o(a+.036,-1),o(a-.036,-1)],0,170*s,(206,204,196),al)
    box(c,cam,[o(-.05,.7),o(1.05,.7),o(1.05,-.7),o(-.05,-.7)],170*s,192*s,(188,186,180),al)
def dam(t):
    cam=dive(t,31.15,32.6,(-114.74,32.60),DAM,1500,15500,(24,48),(0,12),1.05);f=pm(cam);c=ctx(f);x=S(t,33.7,34.9);flow(c,P(cam,MUP),t,mix(17,30,lz(cam,5000,14000)),1,230);dash(c,P(cam,MDN),8,.85*(1-0),(255,214,150),(18,22));flow(c,P(cam,RV['can']),t,mix(12,26,lz(cam,5000,14000)),1,230,x)
    if cam.z>6000:gate(c,cam,0,t)
    a=1-R(t,32.3,32.7);p=cam(-114.80,32.80);lay(c,'U.S.',130,790,1060,t,31.25,32.5,-4);lay(c,'Mexico',130,270,1180,t,31.35,32.5,-4);glow(c,'The last dam',160,W/2,350,t,32.62,35.8,RE);lay(c,'Canals',104,215,770,t,34.88,35.8,-5);return f,c
def both(t):
    cam=zc(t,(35.78,-114.74,32.66,2500,34,-3),(39.4,-114.72,32.68,3100,38,3));f=pm(cam);c=ctx(f)
    B=[(-116.3,32.625),(-114.7197,32.7188),(-114.7197,32.7188),(-114.745,32.70),(-114.80,32.60),(-114.8135,32.4943),(-114.0,32.24)];a=R(t,37.4,37.7);X=P(cam,B)
    path(c,X+[cam(-114.0,33.4),cam(-116.3,33.4)],True);rgb(c,BL,.30*a);c.fill();path(c,X+[cam(-114.0,31.7),cam(-116.3,31.7)],True);rgb(c,GR,.26*a);c.fill();dash(c,X,9,R(t,36.3,36.6));flow(c,P(cam,UP),t,15);x,y,_=cam(*DAM);ring(c,x,y,pop(t,38.35,.28),YL,74)
    lay(c,'U.S.',150,780,1000,t,37.55,39.5,-4);lay(c,'Mexico',116,222,1080,t,37.75,39.5,-4);year(c,'2014',430,t,36.2,39.36);return f,c
def opened(t):
    cam=zc(t,(39.36,DAM[0],DAM[1],19500,52,-10),(41.9,DAM[0]+.0006,DAM[1]-.002,16500,48,14));f=pm(cam);c=ctx(f);u=S(t,39.75,40.6);flow(c,P(cam,MUP),t,32,1,260);flow(c,P(cam,MDN),t,34,1,300,u);gate(c,cam,u,t);glow(c,'Gates open',170,W/2,350,t,39.75,40.85,BL);glow(c,'8 weeks',190,W/2,350,t,40.92,41.9,BL);return f,c
def run_(t):
    u=S(t,41.95,45.35);L=part(DOWN,u);h=L[-1];cam=zc(t,(41.9,-114.82,32.60,3000,42,6),(43.4,-114.98,32.35,1650,40,3),(45.4,-114.94,32.02,1450,34,-3),(48.3,-114.90,31.98,1650,38,-7));f=pm(cam);c=ctx(f);flow(c,P(cam,UP),t,16);dash(c,P(cam,DOWN),8,.8,(255,214,150),(18,22));flow(c,P(cam,L),t,17,1,260);x,y,_=cam(*h);c.new_path();c.arc(x,y,20,0,7);rgb(c,WH,1);c.fill()
    x,y,_=cam(*SEA)
    if t>45.2:[(c.new_path(),c.save(),c.translate(x,y),c.scale(1,.55),c.arc(0,0,40+260*k,0,7),c.restore(),c.set_line_width(10*(1-k)+1),rgb(c,WH,.9*(1-k)),c.stroke()) for k in [((t-45.2)*.7+j/3)%1 for j in range(3)] if t-45.2>.3 or k<.4]
    lay(c,'Dry riverbed',100,W/2,430,t,43.0,44.3,-4);glow(c,'It touched the sea',135,W/2,350,t,45.1,46.35,BL);glow(c,'First time in 16 years',118,W/2,350,t,46.42,48.3,BL);return f,c
def shut(t):
    cam=zc(t,(48.3,DAM[0],DAM[1]-.001,17500,50,10),(50.15,DAM[0],DAM[1]-.001,19500,50,4));f=pm(cam);c=ctx(f);u=1-S(t,48.75,49.4);flow(c,P(cam,MUP),t,32,1,260);dash(c,P(cam,MDN),9,1-u,(255,214,150),(18,22));flow(c,P(cam,MDN),t,34,u,300);gate(c,cam,u,t);glow(c,'Gates closed',165,W/2,350,t,49.3,50.15,RE);return f,c
def end(t):
    if t<52.1:return canyon(t,(50.1,1000,700,222,640,585,1150,430),(52.2,905,640,182,600,585,1150,470))
    cam=zc(t,(52.1,-114.90,32.46,1250,34,4),(54.9,-114.92,32.40,1080,30,-3));f=pm(cam);c=ctx(f);flow(c,P(cam,UP),t,16);u=1-S(t,52.35,53.9);L=P(cam,DOWN);dash(c,L,9,.9,(255,214,150),(18,22));flow(c,part(L,u),t,15,min(1,u*8),220);glow(c,'Gone',220,W/2,350,t,53.55,99,OG);return f,c
CUT=[2.42,5.5,11.4,16.87,23.03,27.18,31.15,35.78,39.36,41.92,48.26,50.12,52.1]
SCN=[A,dry,trip,delta,cities,farms,cows,dam,both,opened,run_,shut,end,end]
trip.d=0
