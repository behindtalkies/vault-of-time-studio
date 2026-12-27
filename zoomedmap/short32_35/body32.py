DAY=Lay('/home/claude/v31/day.png',-136,56,70,0);WID=zlay('wide.png',-101.4,36.75,9,160);PAN=zlay('pan.png',-101.4,36.75,10,150);ST=json.load(open('/home/claude/states.json'));CC=json.load(open('co.json'))
pl=lambda k:max(ST[k],key=len)
OK,TX,NMx,KS,COx=[pl(k) for k in('40','48','35','20','08')];OKS=[max(p,key=len) for k,p in ST.items() if k not in('02','15','72','60','66','69','78')]
P=lambda cam,L:[p for p in (cam(*p) for p in L) if 0<p[2]<12]
SP=[(-103.002,36.5),(-103.002,37.0),(-100.0,37.0),(-100.0,36.5),(-103.002,36.5)];SP=[(mix(a[0],b[0],k/20),mix(a[1],b[1],k/20)) for a,b in zip(SP,SP[1:]) for k in range(20)]+[SP[-1]]
CL=[(-105,37.0),(-105.6,37.35),(-106.4,37.7),(-107.4,37.75),(-107.4,42),(-106.4,42),(-106.4,39.25),(-105.9,38.5),(-105.1,38.35),(-103.6,38.05),(-102.1,38.05),(-100.9,37.95),(-100,37.75),(-100,36.5),(-103,36.5),(-103,32),(-106.6,32),(-107.2,33.4),(-106.7,34.8),(-106.2,35.8),(-105.7,36.6)]
def pm(cam,fog=.35):return paint(cam,[DAY,WID,PAN],al=[1,lz(cam,150,260),lz(cam,480,900)],fog=fog)
def fill(c,cam,L,col,al,w=0,close=True):
    Q=P(cam,L)
    if len(Q)>2 and al>0:
        path(c,Q,True);rgb(c,col,al);c.fill()
        if w:gline(c,Q,col,w,min(1,al*3),True)
def states(c,cam,al,w=2.4):
    for q in OKS:
        L=P(cam,q)
        if len(L)>2:path(c,L);c.set_line_width(w);rgb(c,WH,al);c.stroke()
def lift(cam,Ls,fog=.35):                             # map with raised states: [(shape, height, colour)]
    f=pm(cam,fog);f0_[0]=f.copy();c=ctx(f)
    for L,h,col in Ls:
        slab(c,cam,L,h,col,1,f)
        Q=[cam(*p,h) for p in L];path(c,Q,True);rgb(c,col,.30);c.fill();gline(c,Q,col,8,1,True)
    return f,c
def A(t):
    cam=zc(t,(0,-98.8,35.5,96,40,-9),(2.6,-98.8,35.7,106,36,-2));f,c=lift(cam,[(OK,64,OG)]);x,y,_=cam(-98.0,35.4,64);lay(c,'Oklahoma',118,x,y,t,.3,2.6,-6)
    q=pop(t,1.35,.3)
    if q>.02:
        x,y,_=cam(-101.4,36.75,64);c.save();c.translate(x,y);c.scale(1,.5);c.new_path();c.arc(0,0,250*q,0,7);c.restore()
        for ww,cc in((26,RE),(12,WH)):c.set_line_width(ww);rgb(c,cc,.95);c.stroke_preserve()
        c.new_path()
    glow(c,'A handle?',185,W/2,360,t,1.8,2.6,OG);return f,c
def dim(c,a,b,u,col=WH):                              # measuring line between two screen points
    if u<=0:return
    x,y=mix(a[0],b[0],u),mix(a[1],b[1],u);gline(c,[a[:2],(x,y)],col,8);d=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/d*26,(b[0]-a[0])/d*26
    for p in(a,(x,y)):path(c,[(p[0]-nx,p[1]-ny),(p[0]+nx,p[1]+ny)]);c.set_line_width(8);rgb(c,WH,1);c.stroke()
def B(t):
    cam=dive(t,2.6,3.5,(-98.8,35.7),(-101.5,36.72),106,305,(36,30),(-2,0),1.012);f,c=lift(cam,[(SP,34,OG)]);a,b=cam(-103.0,36.38),cam(-100.0,36.38);dim(c,a,b,S(t,3.3,4.1));glow(c,'166 miles',140,W/2,(a[1]+b[1])/2+120,t,3.55,9.3,OG,0)
    a,b=cam(-103.13,36.5),cam(-103.13,37.0);a=(max(44,a[0]),a[1]);b=(max(44,b[0]),b[1]);dim(c,a,b,S(t,5.3,5.8));lay(c,'34 miles',84,230,b[1]-85,t,5.45,9.3,0);glow(c,'40 years',165,W/2,350,t,6.95,8.25,YL);glow(c,'No state',190,W/2,350,t,8.28,9.35,RE);return f,c
def tex(t):
    cam=zc(t,(9.35,-99.6,33.6,56,34,-8),(14.4,-99.8,32.6,64,28,2));f,c=lift(cam,[(TX,58*S(t,9.9,10.4),RE)]);x,y,_=cam(-99.2,31.3,50);lay(c,'Texas',165,x,y,t,10.15,14.4,-5);year(c,'1845',470,t,11.15,13.35);glow(c,'Slave state',150,W/2,350,t,13.45,14.4,RE);return f,c
LL_=[(x,36.5) for x in np.linspace(-124,-80,60)]
def line(t):
    cam=zc(t,(14.4,-99.5,36.5,36,14,3),(16.6,-99.5,36.6,37,10,0),(19.55,-100.2,36.6,46,18,-2));f=pm(cam);c=ctx(f);states(c,cam,.35);u=S(t,15.4,16.4);v=S(t,16.9,17.4);side_=[(-128,36.5),(-128,52),(-70,52),(-70,36.5)]
    side_=[(mix(a[0],b[0],k/9),mix(a[1],b[1],k/9)) for a,b in zip(side_,side_[1:]) for k in range(10)];fill(c,cam,side_,BL,.24*v);fill(c,cam,TX,RE,.40,7);gline(c,part(P(cam,LL_),u),WH,13);glow(c,'36°30′',150,W/2,350,t,15.75,17.95,WH);glow(c,'Slavery banned',135,W/2,cam(-100,41.2)[1],t,18.0,19.55,BL,-3);return f,c
def claim(t):
    cam=zc(t,(19.55,-101.6,36.4,52,24,-2),(22.05,-102.2,37.0,62,20,1));f=pm(cam);c=ctx(f);states(c,cam,.35);k=R(t,20.6,21.0);b=.36+.16*math.sin(t*8);fill(c,cam,TX,RE,.40,7);fill(c,cam,CL,RE,b*k,8);gline(c,P(cam,LL_),WH,12);glow(c,'Too far north',155,W/2,330,t,20.95,22.05,RE);return f,c
def deal(t):
    cam=zc(t,(22.05,-102.4,36.0,56,26,3),(28.5,-101.6,34.8,64,22,-3));u=S(t,25.55,26.7);f=pm(cam);f0_[0]=f.copy();c=ctx(f);states(c,cam,.30);h=60*S(t,22.6,23.2)
    up=[(x-1.6*u,y+7.5*u*u) for x,y in CL];slab(c,cam,TX,h*.6,RE,1,f);Q=[cam(*p,h*.6) for p in TX];path(c,Q,True);rgb(c,RE,.32);c.fill();gline(c,Q,RE,8,1,True)
    if u<1:Q=[cam(*p,h) for p in up];path(c,Q,True);rgb(c,GR if t>25.2 else RE,.42*(1-u*.6));c.fill();gline(c,Q,GR if t>25.2 else RE,8,1-u,True)
    gline(c,P(cam,LL_),WH,10);x,y,_=cam(-99.2,31.4,h*.6);lay(c,'Texas',150,x,y,t,22.1,28.5,-5);year(c,'1850',430,t,22.5,24.95);glow(c,'Sold',230,W/2,330,t,25.25,27.2,GR);glow(c,'Kept slavery',150,W/2,330,t,27.3,28.5,RE);return f,c
def left(t):
    cam=zc(t,(28.5,-101.9,36.6,128,24,-4),(31.6,-101.7,36.75,150,20,0),(34.45,-101.5,36.75,262,28,0));f=pm(cam);f0_[0]=f.copy();c=ctx(f);states(c,cam,.30);fill(c,cam,TX,RE,.34,7)
    for L,col,a in((NMx,YL,28.75),(KS,BL,29.95)):fill(c,cam,L,col,.36*R(t,a,a+.3),7)
    e=P(cam,[(-103.0,y) for y in np.linspace(32,37,12)]);gline(c,part(e,S(t,28.9,29.6)),YL,15);e=P(cam,[(x,37.0) for x in np.linspace(-102.05,-94.6,14)]);gline(c,part(e,S(t,30.1,30.8)),BL,15)
    q=pop(t,31.9,.35);h=44*q
    if q>.02:slab(c,cam,SP,h,OG,1,f);Q=[cam(*p,h) for p in SP];path(c,Q,True);rgb(c,OG,.45);c.fill();gline(c,Q,OG,9,1,True)
    al=t<31.5;lay(c,'New Mexico',76,262,cam(-104,35.6)[1],t,28.75,31.7,-5);lay(c,'Kansas',110,800,cam(-99,38.4)[1],t,29.95,31.7,-4);lay(c,'Texas',120,700,cam(-101,35.2)[1],t,28.6,31.7,-4);glow(c,'Left over',185,W/2,350,t,33.0,34.45,OG);return f,c
def card(c,x,y,q,k):                                   # small paper card with a drawing: 0 flag, 1 court, 2 deed
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate((-.05,.03,-.03)[k]);c.scale(q,q);c.rectangle(-140,-165,296,350);rgb(c,(0,0,0),.35);c.fill();c.rectangle(-150,-175,300,350);rgb(c,(246,232,198),1);c.fill();d=(92,58,38)
    if k==0:path(c,[(-70,-120),(-70,130)]);c.set_line_width(14);rgb(c,d,1);c.stroke();path(c,[(-64,-116),(98,-96),(60,-50),(98,-6),(-64,-20)],True);rgb(c,(54,96,160),1);c.fill();c.new_path();[c.line_to(-4+(30 if i%2==0 else 12)*math.sin(i*math.pi/5),-62-(30 if i%2==0 else 12)*math.cos(i*math.pi/5)) for i in range(10)];c.close_path();rgb(c,WH,1);c.fill()
    if k==1:
        path(c,[(-112,-40),(0,-116),(112,-40)],True);rgb(c,d,1);c.fill();[(c.rectangle(z,-26,26,112),c.fill()) for z in(-92,-40,14,66)];c.rectangle(-116,92,232,22);c.fill();c.rectangle(-104,-38,208,12);c.fill()
    if k==2:
        c.rectangle(-86,-122,172,236);c.set_line_width(8);rgb(c,d,1);c.stroke();[(path(c,[(-60,-84+i*32),(60 if i%3 else 20,-84+i*32)]),c.set_line_width(8),c.stroke()) for i in range(5)];c.new_path();c.arc(40,84,26,0,7);rgb(c,(188,44,34),1);c.fill()
    c.restore()
def lawless(t):
    cam=zc(t,(34.45,-101.7,36.76,420,54,-6),(41.2,-101.3,36.72,520,56,5));f=pm(cam,.6);c=ctx(f);fill(c,cam,SP,OG,.20,9)
    if t<38.1:
        for k,(x,y,a) in enumerate(((235,820,34.6),(540,1000,35.5),(840,1190,36.85))):card(c,x,y,1.12*pop(t,a,.28),k);cross(c,x,y,118,pop(t,a+.34,.22))
    else:
        u=t-38.1
        for i,q,y in((0,1.0,900),(1,1.2,1130),(2,1.42,1400)):wagon(c,W+60+i*200-u*(560+60*i),y,q,t+i)
        q=pop(t,39.9,.4)
        for x,y,k in((330,960,.40),(790,1210,.5)):
            if q>.02:farm(c,x,y,k*q,.45,t)
    glow(c,'No law',200,W/2,360,t,36.3,38.05,RE);glow(c,"No Man's Land",150,W/2,360,t,39.7,41.2,OG);return f,c
def terr(t):
    cam=zc(t,(41.2,-101.5,36.74,285,34,-4),(45.8,-101.5,36.72,300,30,2));f,c=lift(cam,[(SP,40,OG)]);x,y,_=cam(-101.5,36.75,40);q=pop(t,42.6,.35);dr=S(t,44.5,45.2)
    if q>.02:
        c.save();c.translate(x-120,y);c.rotate(1.35*dr);c.scale(q,q);path(c,[(0,0),(0,-430)]);c.set_line_width(18);rgb(c,(236,228,214),1);c.stroke();c.new_path();c.move_to(6,-424);[c.line_to(6+340*k/16,-424+16*math.sin(k*.55-t*6)*k/16) for k in range(17)];[c.line_to(6+340*k/16,-224+16*math.sin(k*.55-t*6)*k/16) for k in range(16,-1,-1)];c.close_path();rgb(c,(232,120,36),1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();su,w,h=text('Cimarron',62,WH,XB)[:3];c.set_source_surface(su,176-w/2,-324-h/2);c.paint();c.restore()
    cross(c,x,y-150,150,pop(t,44.4,.25));year(c,'1887',430,t,41.35,44.2);glow(c,'Never approved',145,W/2,360,t,44.55,45.8,RE);return f,c
from shapely.geometry import Polygon as _PG
_okp=_PG([(max(p[0],-100.0),p[1]) for p in OK]).buffer(0);_west=_PG([(-101,37.5),(-96.0,37.5),(-96.0,36.45),(-96.6,36.1),(-96.65,34.95),(-97.6,35.15),(-98.0,35.2),(-98.0,33.5),(-101,33.5)])
_big=lambda g:list(max(getattr(g,'geoms',[g]),key=lambda q:q.area).exterior.coords)
OTe,ITe=_big(_okp.intersection(_west)),_big(_okp.difference(_west));GY=(150,158,170)
def join(t):
    u=S(t,47.75,48.6);cam=zc(t,(45.8,-99.6,36.0,120,34,3),(50.35,-99.3,35.9,130,30,-3));f=pm(cam);f0_[0]=f.copy();c=ctx(f);states(c,cam,.35);B_=OTe;s=SP;hb=40;h=40+150*(1-u)
    slab(c,cam,ITe,10,GY,1,f);Q=[cam(*p,10) for p in ITe];path(c,Q,True);rgb(c,GY,.45);c.fill();gline(c,Q,GY,5,1,True);slab(c,cam,B_,hb,BL,1,f);cc=tuple(int(mix(a,b,S(t,48.4,48.9))) for a,b in zip(BL,OG));Q=[cam(*p,hb) for p in B_];path(c,Q,True);rgb(c,cc,.36);c.fill();gline(c,Q,cc,8,1,True);Q=[cam(*p,h) for p in s];path(c,Q,True);rgb(c,OG,.62);c.fill();gline(c,Q,OG,9,1,True)
    k=1-R(t,48.6,49.0);x,y,_=cam(-98.6,35.75,40);lay(c,'Oklahoma',70,x,y-36,t,46.3,50.35,-4);lay(c,'Territory',70,x,y+36,t,46.3,50.35,-4);x,y,_=cam(-95.9,35.1,10);lay(c,'Indian',58,min(x,900),y-30,t,46.3,50.35,-4,.8);lay(c,'Territory',58,min(x,900),y+30,t,46.3,50.35,-4,.8);year(c,'1890',430,t,46.5,48.5);glow(c,'Joined',200,W/2,350,t,48.6,50.35,OG);return f,c
CI=CC['40025']
def rec(t):
    cam=dive(t,50.35,51.4,(-101.3,36.7),(-102.5,36.76),190,430,(30,26),(0,0),1.03);f=pm(cam);f0_[0]=f.copy();c=ctx(f);T0=53.95
    for L,col,a in((COx,YL,T0),(KS,BL,T0+.24),(TX,RE,T0+.48),(NMx,GR,T0+.72)):fill(c,cam,L,col,.40*R(t,a,a+.2),7)
    states(c,cam,.6,4);fill(c,cam,SP,OG,.22,7);h=50*pop(t,52.7,.35)
    if h>1:slab(c,cam,CI,h,OG,1,f);Q=[cam(*p,h) for p in CI];path(c,Q,True);rgb(c,OG,.40);c.fill();gline(c,Q,OG,10,1,True)
    x,y,_=cam(-102.5,36.74,h);lay(c,'Cimarron',78,x,y-28,t,52.9,99,-3);lay(c,'County',78,x,y+48,t,52.9,99,-3)
    for s_,lo,la,a,z in(('Colorado',-102.95,37.42,T0,84),('Kansas',-101.55,37.36,T0+.24,84),('Texas',-102.1,36.05,T0+.48,96),('New Mexico',-103.5,36.30,T0+.72,52)):x,y,_=cam(lo,la);lay(c,s_,z,clip(x,172 if z==52 else 215,830),y,t,a,99,-3)
    glow(c,'A record',190,W/2,350,t,51.35,52.75,YL);glow(c,'4 states',200,W/2,350,t,54.32,55.75,OG);glow(c,'The only one',165,W/2,350,t,55.8,99,OG);return f,c
CUT=[2.6,9.35,14.4,19.55,22.05,28.5,34.45,41.2,45.8,50.35]
SCN=[A,B,tex,line,claim,deal,left,lawless,terr,join,rec]
