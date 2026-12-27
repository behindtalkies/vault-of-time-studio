exec(open('/home/claude/lib36.py').read())
from shapely.geometry import Polygon as _Pg
from shapely.ops import unary_union as _uu
_u=_uu([_Pg(L).buffer(.03) for k in('51','54') for L in ST[k] if len(L)>3]).buffer(-.03);ST['VW']=[list(g.exterior.coords) for g in (_u.geoms if hasattr(_u,'geoms') else [_u]) if g.area>.002]   # Virginia before West Virginia split off (1863)
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150)
D10=zlay('/home/claude/v37/dc.png',-77.03,38.9,10,150);D11=zlay('/home/claude/v41/dc11w.png',-77.041,38.893,11,150);D13=zlay('/home/claude/v41/dc13w.png',-77.041,38.893,13,220);PEN=zlay('/home/claude/v41/penw.png',-77.060,38.8755,15,160);ALX=zlay('/home/claude/v41/alxw.png',-77.046,38.803,15,160)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,DAY,D10,D11,D13,PEN,ALX],al=[1,lz(cam,12,18),lz(cam,16,26),lz(cam,380,560),lz(cam,500,800),lz(cam,1300,2100),lz(cam,6000,9500),lz(cam,6000,9500)],bg=(90,104,84),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
_d="8803 9344,8840 9282,8873 9247,8932 9200,8959 9159,8966 9133,8980 9119,9065 9059,9134 9030,9174 9023,9218 9024,9266 9011,9293 9012,9314 9003,9324 8992,9328 8972,9360 8909,9357 8890,9409 8809,9459 8797,9485 8766,9483 8739,9498 8717,9509 8713,9535 8721,9536 8740,9528 8750,9541 8756,9567 8741,9605 8697,9620 8667,9621 8643,9592 8637,9575 8640,9572 8634,9596 8624,9603 8632,9619 8633,9624 8613,9646 8597,9658 8577,9672 8550,9678 8517,9669 8445,9654 8401,9632 8394,9582 8395,9569 8398,9566 8406,9553 8402,9539 8412,9520 8413,9541 8402,9535 8399,9547 8385,9548 8359,9568 8314,9580 8315,9574 8333,9581 8337,9609 8321,9622 8301,9612 8245,9589 8229,9592 8221,9605 8217,9600 8203,9611 8195,9616 8161,9627 8146,9627 8105,9608 8005,9610 7916,10906 8929,9591 9958,8803 9344"
DC=[(-78+int(a)/10000,38+int(b)/10000) for a,b in (p.split() for p in _d.split(','))]
S_,E_,N_,W_=DC[-4],DC[-3],DC[-2],(-77.1721,38.8933)
RIV=DC[:-3]                                             # river line from the north-west down to the south corner
VA=RIV+[W_,DC[0]];SQ=[S_,W_,N_,E_,S_]
MD_,VA_,DCc=(255,190,40),(60,160,255),(255,70,60)
def fillc(c,cam,L,col,al,w=8,la=1.,dx=0,dy=0):
    Q=[(p[0]+dx,p[1]+dy) for p in P(cam,L)]
    if len(Q)>2 and al>0:
        path(c,Q,True);rgb(c,col,al);c.fill()
        if w:gline(c,Q,col,w,la,True)
STN=[]
for a,b in((S_,W_),(W_,N_),(N_,E_),(E_,S_)):STN+=[(mix(a[0],b[0],k/10),mix(a[1],b[1],k/10)) for k in range(10)]
def stone(c,x,y,q):                                    # boundary stone
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.3);c.new_path();c.arc(8,10,74,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill()
    path(c,[(-46,6),(-46,-126),(10,-112),(10,24)],True);rgb(c,(206,190,160),1);c.fill_preserve();c.set_line_width(5);rgb(c,(70,58,44),1);c.stroke();path(c,[(10,24),(10,-112),(50,-128),(50,4)],True);rgb(c,(150,134,108),1);c.fill_preserve();rgb(c,(70,58,44),1);c.stroke()
    path(c,[(-46,-126),(10,-112),(2,-172)],True);rgb(c,(228,214,186),1);c.fill_preserve();rgb(c,(70,58,44),1);c.stroke();path(c,[(10,-112),(50,-128),(2,-172)],True);rgb(c,(176,160,132),1);c.fill_preserve();rgb(c,(70,58,44),1);c.stroke()
    for k in range(4):path(c,[(-34+3*(k%2),-96+k*24+k),(-4-5*(k%3),-89+k*24+k)]);c.set_line_width(6);rgb(c,(120,102,78),.9);c.stroke()
    c.restore()
def pins(c,cam,q,s=.42,n=40):
    for (lo,la) in sorted(STN[:n],key=lambda p:-p[1]):
        x,y,w=cam(lo,la);stone(c,x,y,s*q((lo,la)) if callable(q) else s*q)
def dome(c,x,y,q,al=1.):                                # building with a dome
    if q<=.02:return
    c.push_group();c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.2);c.new_path();c.arc(0,20,190,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill()
    def b(X,Y,w,h,cc):c.rectangle(X,Y,w,h);rgb(c,cc,1);c.fill_preserve();c.set_line_width(5);rgb(c,(96,104,120),1);c.stroke()
    b(-180,-70,360,74,(238,240,244));b(-78,-104,156,108,(250,250,252));b(-52,-150,104,48,(240,242,246));c.new_path();c.arc(0,-150,54,math.pi,0);c.close_path();rgb(c,(250,250,252),1);c.fill_preserve();rgb(c,(96,104,120),1);c.stroke();b(-13,-228,26,30,(240,242,246));path(c,[(0,-228),(0,-256)]);c.set_line_width(7);c.stroke()
    for k in range(-5,6):
        if abs(k)>2:c.rectangle(k*32-8,-52,14,34);rgb(c,(120,134,156),1);c.fill()
    for k in range(-2,3):c.rectangle(k*28-5,-88,10,82);rgb(c,(196,204,216),1);c.fill()
    c.restore();c.pop_group_to_source();c.paint_with_alpha(al)
def manor(c,x,y,q,al=1.):                               # white house with columns and a flag
    if q<=.02:return
    c.push_group();c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.2);c.new_path();c.arc(0,20,190,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();c.set_line_width(5)
    c.rectangle(-176,-110,352,114);rgb(c,(248,248,250),1);c.fill_preserve();rgb(c,(96,104,120),1);c.stroke();c.rectangle(-184,-124,368,16);rgb(c,(232,234,240),1);c.fill_preserve();rgb(c,(96,104,120),1);c.stroke()
    for k in(-4,-3,3,4):
        for yy in(-94,-46):c.rectangle(k*38-10,yy,20,30);rgb(c,(110,126,150),1);c.fill()
    path(c,[(-86,-112),(0,-166),(86,-112)],True);rgb(c,(252,252,254),1);c.fill_preserve();rgb(c,(96,104,120),1);c.stroke();c.rectangle(-78,-112,156,116);rgb(c,(214,220,230),1);c.fill()
    for k in range(4):c.rectangle(-72+k*44,-110,16,114);rgb(c,(255,255,255),1);c.fill_preserve();c.set_line_width(3);rgb(c,(120,130,146),1);c.stroke()
    path(c,[(0,-166),(0,-236)]);c.set_line_width(6);rgb(c,(110,118,134),1);c.stroke();path(c,[(2,-234),(56,-222),(2,-206)],True);rgb(c,(214,50,48),1);c.fill();c.restore();c.pop_group_to_source();c.paint_with_alpha(al)
def cross(c,x,y,r,q):
    if q<=.02:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((r*.36,WH),(r*.24,RE)):
        for s_ in(1,-1):path(c,[(x-r*q,y-s_*r*q),(x+r*q,y+s_*r*q)]);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke()
def ballot(c,x,y,q,t,drop=0):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q)
    if drop>0:
        k=(t*1.6)%1;path(c,[(-52,-250+130*k),(52,-262+130*k),(56,-160+130*k),(-48,-148+130*k)],True);rgb(c,WH,1);c.fill_preserve();c.set_line_width(4);rgb(c,(110,120,136),1);c.stroke();path(c,[(-22,-206+130*k),(-6,-190+130*k),(26,-232+130*k)]);c.set_line_width(12);rgb(c,(40,170,90),1);c.stroke()
    path(c,[(-120,-110),(120,-110),(104,90),(-104,90)],True);rgb(c,(40,84,150),1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();path(c,[(-136,-122),(136,-122),(136,-88),(-136,-88)],True);rgb(c,(62,112,186),1);c.fill_preserve();rgb(c,WH,1);c.stroke();path(c,[(-66,-105),(66,-105)]);c.set_line_width(11);rgb(c,(16,26,44),1);c.stroke();su,w,h=text('VOTE',64,WH,XB)[:3];c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
CX,CY=-77.041,38.893
def A(t):
    cam=zc(t,(0,CX,CY-.008,3000,34,-6),(2.6,CX,CY-.004,3350,20,2),(4.86,CX-.02,CY-.012,3900,16,4));f=pm(cam);c=ctx(f);fillc(c,cam,DC,DCc,.46,10)
    u=S(t,1.35,2.4);L=P(cam,[S_,W_,DC[0]]);dash(c,part(L,u),9,1)
    if t>3.2:
        k=.30+.14*math.sin((t-3.3)*7);fillc(c,cam,VA,YL,k*S(t,3.2,3.5),0);x,y,_=cam(-77.112,38.868);q=pop(t,3.4,.35)*(1+.05*math.sin(t*6));su,w,h=text('?',300,WH,XB)[:3];c.save();c.translate(x,y);c.scale(q+.01,q+.01);c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
    x,y,_=cam(-77.0,38.92);lay(c,'Washington DC',84,min(x,660),y-40,t,.1,3.2,-3);glow(c,'Missing piece',150,W/2,330,t,3.3,4.86,YL);return f,c
def B(t):
    if t<9.75:
        cam=zc(t,(4.86,-77.6,38.9,150,30,3),(9.75,-77.2,38.92,330,20,-2));f=pm(cam,.3);c=ctx(f)
        for k in('24','VW','42','10','34'):
            for L in ST.get(k,[]):
                Q=P(cam,L)
                if len(Q)>3:path(c,Q,True);c.set_line_width(6);rgb(c,WH,.8);c.stroke()
        fill(c,cam,pl('24'),MD_,.34*S(t,8.1,8.7));fill(c,cam,pl('VW'),VA_,.34*S(t,8.3,8.9));x,y,_=cam(-77.041,38.893);q=pop(t,7.1,.4)*(1+.06*math.sin(t*5))
        if q>.02:dome(c,x,y+20,.72*q)
        x,y,_=cam(-77.0,39.5);lay(c,'Maryland',104,clip(x,250,800),y,t,7.95,99,-3);x,y,_=cam(-77.75,38.3);lay(c,'Virginia',118,clip(x,250,800),y,t,8.1,99,-3);year(c,'1790',430,t,4.98,6.9);glow(c,'No state owns it',135,W/2,330,t,8.1,9.75,YL);return f,c
    cam=zc(t,(9.75,CX,CY-.004,2700,24,-3),(13.4,CX,CY-.004,3050,18,0),(15.95,CX,CY-.004,3150,12,2));f=pm(cam);c=ctx(f);a,b=S(t,9.85,10.3),S(t,10.6,11.05);g=1-S(t,12.55,13.35);o=S(t,13.3,13.9);d1=(110*g+700*(1-a)**2,-60*g);d2=(-110*g-700*(1-b)**2,70*g)
    m=lambda q,k:tuple(int(mix(u,v,k)) for u,v in zip(q,DCc))
    fillc(c,cam,DC,m(MD_,o),.50*min(1,a*2),9,min(1,a*2)*(1-.8*o),*d1);fillc(c,cam,VA,m(VA_,o),.50*min(1,b*2),9,min(1,b*2)*(1-.8*o),*d2)
    if o>0:gline(c,P(cam,SQ),WH,10,o,True)
    x,y,_=cam(-76.99,38.915);lay(c,'Maryland',92,x+d1[0],y+d1[1],t,10.0,13.3,-3);x,y,_=cam(-77.108,38.868);lay(c,'Virginia',78,max(170,x+d2[0]),y+d2[1],t,10.75,13.3,-3)
    if t>14.2:
        for (p,q_,s_,sg),t0 in zip(((W_,N_,'10 miles',1),(N_,E_,'10 miles',-1)),(14.3,14.8)):
            A_,B_=cam(*p),cam(*q_);dx,dy=B_[0]-A_[0],B_[1]-A_[1];d=math.hypot(dx,dy);nx,ny=dy/d*46,-dx/d*46;u=S(t,t0,t0+.5);dim(c,(A_[0]+nx,A_[1]+ny),(B_[0]+nx,B_[1]+ny),u,YL)
            lay(c,s_,72,(A_[0]+B_[0])/2+nx*2.0,(A_[1]+B_[1])/2+ny*2.0,t,t0+.2,99,math.degrees(math.atan2(dy,dx)))
    glow(c,'A new square',155,W/2,330,t,13.0,14.2,WH);return f,c
def walk(t):
    if t<18.6:
        s0=mix(.45,1.35,S(t,15.95,18.6)*.6+.4*(t-15.95)/2.65);a,b=S_,W_;k=s0/10*1.0;x0,y0=mix(a[0],b[0],k),mix(a[1],b[1],k);cam=zc(t,(15.95,x0+.004,y0+.002,25500,48,-20),(18.6,x0+.004,y0+.002,24500,50,-14));f=pm(cam,.45);c=ctx(f);gline(c,[p for p in P(cam,[(mix(a[0],b[0],j/200),mix(a[1],b[1],j/200)) for j in range(0,60)]) if -900<p[0]<2000 and -900<p[1]<3000],YL,12)
        for j in(0,1,2,3):
            p=cam(mix(a[0],b[0],j/10),mix(a[1],b[1],j/10));tt=15.95+j*1.0 if j else 0
            if -300<p[0]<1400 and p[2]>0:stone(c,p[0],p[1],2.0*(1 if j<1 else S(s0,j-.12,j+.02)))
        for j,(o,kit,co) in enumerate(((.0,1,(196,84,40)),(-.30,2,(60,110,170)),(-.56,0,(90,130,70)))):p=cam(mix(a[0],b[0],(s0+o)/10),mix(a[1],b[1],(s0+o)/10));c.save();c.translate(p[0],p[1]);c.scale(-1,1);man(c,0,0,2.1,t,j*1.7,kit,co);c.restore()
        glow(c,'On foot',165,W/2,330,t,16.3,17.75,YL);return f,c
    cam=zc(t,(18.6,CX,CY-.004,3300,30,6),(21.1,CX,CY-.004,3080,22,0));f=pm(cam,.3,.12);c=ctx(f);n=40*S(t,18.65,20.0);gline(c,part(P(cam,SQ),n/40),YL,8);pins(c,cam,lambda p:S(n,STN.index(p),STN.index(p)+1.2),.40);lay(c,str(int(round(n))),250,W/2,cam(CX,CY)[1],t,18.6,99,0);lay(c,'stones',120,W/2,cam(CX,CY)[1]+175,t,19.9,99,0);return f,c
def deal(t):
    cam=zc(t,(21.1,CX-.02,CY-.004,3500,26,4),(24.5,CX-.03,CY-.002,3700,24,0),(32.9,CX-.03,CY-.004,3560,20,-3));f=pm(cam);c=ctx(f);b=S(t,21.3,22.0);fillc(c,cam,DC,DCc,.20+.12*S(t,25.8,26.6),7);fillc(c,cam,VA,(120,132,150),.45*b,9,b);dash(c,P(cam,RIV),7,.9)
    x,y,_=cam(-76.978,38.886);dome(c,x,y+40,.92*pop(t,24.5,.35));x,y,_=cam(-77.047,38.946);manor(c,x+10,y+30,.72*pop(t,25.2,.35))
    a,bq=cam(-77.112,38.898),cam(-77.095,38.858);g=.62
    if t<30.3:
        q=pop(t,28.15,.3);dome(c,a[0],a[1]+60,.62*q,g);cross(c,a[0],a[1]+20,78,pop(t,28.55,.25));q=pop(t,29.1,.3);manor(c,bq[0]+10,bq[1]+80,.62*q,g);cross(c,bq[0]+10,bq[1]+44,78,pop(t,29.6,.25))
    else:ballot(c,a[0]+14,a[1]+150,1.25*pop(t,30.55,.35),t);cross(c,a[0]+14,a[1]+150,130,pop(t,31.5,.28))
    glow(c,'Bad deal',185,W/2,330,t,22.4,23.9,RE);glow(c,'Only on this side',130,W/2,330,t,25.3,27.2,YL);glow(c,'No vote',190,W/2,330,t,31.3,32.9,RE);x,y,_=cam(-77.12,38.853);lay(c,'Virginia side',66,max(x,230),y+110,t,21.5,28.0,-3);return f,c
AX=(-77.042,38.8045)
def alex(t):
    if t<37.7:
        cam=dive(t,32.9,35.0,(CX,CY),AX,3300,17500,(20,40),(-3,5),1.012);f=pm(cam,.4,.18*S(t,33.0,34.5));c=ctx(f);fillc(c,cam,VA,(120,132,150),.36*(1-S(t,33.6,34.6)),8,1-S(t,33.6,34.6));dot(c,cam(*AX),pop(t,34.9,.3),'Alexandria',-40,-100,118,WH);glow(c,'The slave trade',140,W/2,330,t,36.6,37.7,WH);return f,c
    if t<39.0:
        cam=zc(t,(37.7,-84.5,33.5,44,28,-4),(39.0,-84.0,33.0,48,24,0));f=pm(cam,.35,.18);c=ctx(f);L=[(-77.04,38.8),(-76.3,37.9),(-75.4,36.8),(-75.0,35.0),(-77.5,32.6),(-79.6,30.5),(-79.8,27.5),(-80.0,25.2),(-82,24.0),(-85.5,25.6),(-88.5,28.0),(-89.6,29.2),(-90.07,29.95)];Q=[]
        for a,b in zip(L,L[1:]):Q+=[(mix(a[0],b[0],k/12),mix(a[1],b[1],k/12)) for k in range(12)]
        gline(c,part([p[:2] for p in P(cam,Q+[L[-1]])],S(t,37.8,38.7)),WH,11);dot(c,cam(*L[0]),1,'Alexandria',-230,-60,84,WH);dot(c,cam(*L[-1]),pop(t,38.55,.25),'New Orleans',60,-86,84,WH);return f,c
    cam=zc(t,(39.0,CX,CY,3500,24,3),(41.3,CX,CY,3750,22,0));f=pm(cam,.3,.18);c=ctx(f);fillc(c,cam,DC,DCc,.28,7);fillc(c,cam,VA,(120,132,150),.36,8);x,y,_=cam(-77.0,38.90);dome(c,x,y+60,1.35);dot(c,cam(*AX),1,'Alexandria',-20,96,84,WH);glow(c,'A ban?',200,W/2,330,t,39.75,41.3,RE);return f,c
def vote(t):
    cam=zc(t,(41.3,CX-.01,CY-.004,3300,26,-3),(45,CX-.03,CY-.006,3150,22,0),(48.88,CX-.03,CY-.006,3000,18,2));f=pm(cam);c=ctx(f);u=S(t,44.9,45.95);dx,dy=-150*u,96*u;k=S(t,44.6,45.2);col=tuple(int(mix(a,b,k)) for a,b in zip((120,132,150),VA_));x,y,_=cam(-77.108,38.865)
    fillc(c,cam,DC,DCc,.40,9)
    if u>0:Q=[(p[0]+8+dx,p[1]+22+dy) for p in P(cam,VA)];path(c,Q,True);rgb(c,(4,8,16),.38*u);c.fill()
    fillc(c,cam,VA,col,.55,9,1,dx,dy);ballot(c,x+14,y+90,1.15*pop(t,43.0,.35)*(1-S(t,44.45,44.75)),t,1 if t>43.4 else 0);year(c,'1846',430,t,41.7,43.35);lay(c,'Virginia',80,x+dx+10,y+dy,t,45.1,99,-3);x,y,_=cam(-76.99,38.905);lay(c,'DC',150,x,y,t,45.0,99,-3);glow(c,'Back to Virginia',138,W/2,330,t,44.9,46.35,VA_);glow(c,'Almost 1/3 gone',142,W/2,330,t,46.9,48.88,RE);return f,c
PG,CEM=(-77.0559,38.8716),(-77.0712,38.8795)
def tod(t):
    cam=dive(t,48.88,50.5,(-77.07,38.878),(-77.0600,38.8740),3300,15800,(16,34),(2,-4),1.01) if t<51.45 else zc(t,(51.45,-77.0600,38.8740,15950,34,-4),(52.3,-77.0690,38.8800,15000,32,1),(53.45,-77.0692,38.8804,15600,30,3))
    f=pm(cam,.35);c=ctx(f);fillc(c,cam,VA,VA_,.40*(1-S(t,49.5,50.3)),8,1-S(t,49.5,50.3));dot(c,cam(*PG),pop(t,50.6,.3),'The Pentagon',0,150,104,VA_);dot(c,cam(*CEM),pop(t,51.75,.3),'Arlington National Cemetery',40,-104,66,GR);glow(c,'Today',190,W/2,330,t,49.0,50.45,WH);return f,c
_bg=[None]
def yard(t,m):                                          # a stone in the open, m: 0 field, 1 park, 2 front yard
    if _bg[0] is None:
        y=np.linspace(0,1,H)[:,None,None];n=np.random.default_rng(4).normal(0,3,(H,W,1));s_=np.float32([226,170,104])*(1-y*1.7).clip(0,1)+np.float32([236,222,206])*(y*1.7).clip(0,1);gy=np.clip((np.arange(H)-1000)/920,0,1)[:,None,None];g_=np.float32([84,166,120])*(1-gy)+np.float32([44,112,70])*gy;_bg[0]=np.dstack([np.where(np.arange(H)[:,None,None]<1000,s_+0*n,g_+n).clip(0,255).astype(np.uint8)*np.ones((1,W,1),np.uint8),np.full((H,W),255,np.uint8)])
    a={0:53.45,1:58.85,2:59.95}[m];z=1.02+.03*(t-a);f=np.ascontiguousarray(_bg[0].copy());c=ctx(f);c.save();c.translate(W/2,1250);c.scale(z,z);c.translate(-W/2,-1250)
    def tree(x,y,q,aut=0):
        c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.2);c.new_path();c.arc(0,0,130,0,7);c.restore();rgb(c,(0,0,0),.25);c.fill();path(c,[(-16,0),(-12,-200),(12,-200),(16,0)],True);rgb(c,(104,72,48),1);c.fill()
        for dx,dy,r,k in((-70,-230,90,.8),(70,-240,92,.86),(0,-300,110,1.0),(-20,-220,80,.92)):c.new_path();c.arc(dx+4*math.sin(t*1.3+dx),dy,r,0,7);rgb(c,tuple(int(v*k) for v in ((70,146,72) if not aut else (214,140,50))),1);c.fill()
        c.restore()
    if m==0:
        yr=int(mix(1791,2026,S(t,55.1,56.3)))
        path(c,[(-100,1010),(200,930),(520,985),(820,915),(1200,1000),(1200,1030),(-100,1030)],True);rgb(c,(96,150,96),1);c.fill();[tree(x,y,q) for x,y,q in((110,1090,1.0),(930,1080,1.1))]
        k=S(t,55.4,56.3)
        for i,(x,h) in enumerate(((250,220),(345,330),(440,260),(600,390),(705,290),(800,340))):
            hh=h*clip(k*1.6-.1*i,0,1)
            if hh>2:c.rectangle(x,1000-hh,84,hh);rgb(c,((170,184,204),(150,166,190))[i%2],1);c.fill();[(c.rectangle(x+12+c_*24,1000-hh+14+r*34,13,18),rgb(c,(90,110,140),1),c.fill()) for r in range(int((hh-20)//34)) for c_ in range(3)]
    elif m==1:
        [tree(x,y,q) for x,y,q in((60,1070,.95),(250,1040,.75),(860,1050,.9),(1010,1110,1.2))];path(c,[(620,1000),(700,1000),(1100,1930),(640,1930)],True);rgb(c,(206,190,160),1);c.fill();c.rectangle(130,1230,230,20);rgb(c,(140,92,54),1);c.fill();c.rectangle(130,1180,230,18);c.fill();[(c.rectangle(x,1180,14,120),rgb(c,(60,64,72),1),c.fill()) for x in(150,326)]
    else:
        c.rectangle(230,700,620,360);rgb(c,(196,88,70),1);c.fill()
        for r in range(12):path(c,[(230,715+r*30),(850,715+r*30)]);c.set_line_width(2);rgb(c,(150,60,48),.6);c.stroke()
        path(c,[(180,705),(540,470),(900,705)],True);rgb(c,(78,84,98),1);c.fill();c.rectangle(486,840,108,220);rgb(c,(240,240,236),1);c.fill();c.rectangle(498,852,84,208);rgb(c,(30,70,110),1);c.fill();[(c.rectangle(x,820,120,120),rgb(c,WH,1),c.fill(),c.rectangle(x+10,830,45,100),rgb(c,(120,170,204),1),c.fill(),c.rectangle(x+65,830,45,100),c.fill()) for x in(290,670)];path(c,[(486,1060),(594,1060),(700,1930),(380,1930)],True);rgb(c,(202,198,190),1);c.fill();tree(80,1100,1.1);tree(1010,1090,1.0)
        for k in range(9):x=70+k*46;c.rectangle(x,1090,16,90);rgb(c,WH,1);c.fill()
        c.rectangle(60,1110,410,12);c.fill();c.rectangle(60,1146,410,12);c.fill()
    X=560 if m!=2 else 765;Y=1560;stone(c,X,Y,3.0 if m!=2 else 2.5)
    F=2.5 if m!=2 else 2.1
    if m>0 or t>55.1:                                    # small iron fence
        al=1 if m else S(t,55.4,55.9)
        for x0 in np.linspace(-115,115,8):path(c,[(X+x0*F,Y+26*F),(X+x0*F,Y-46*F)]);c.set_line_width(4.2*F);rgb(c,(26,28,34),al);c.stroke();path(c,[(X+(x0-4)*F,Y-46*F),(X+x0*F,Y-60*F),(X+(x0+4)*F,Y-46*F)],True);rgb(c,(26,28,34),al);c.fill()
        for yy in(-34,12):path(c,[(X-122*F,Y+yy*F),(X+122*F,Y+yy*F)]);c.set_line_width(4.5*F);rgb(c,(26,28,34),al);c.stroke()
    c.restore()
    if m==0:glow(c,"Didn't move",165,W/2,330,t,54.3,55.45,YL);year(c,str(yr),430,t,55.5,57.1) if t>55.5 else 0
    else:glow(c,('','In parks','Front yards')[m],180,W/2,330,t,a+.05,(0,59.95,61.15)[m],(0,GR,YL)[m])
    return f,c
def y0(t):return yard(t,0)
def y1(t):return yard(t,1)
def y2(t):return yard(t,2)
LOST=(4,17,29,33)
def last(t):
    if t<58.85:
        cam=zc(t,(57.1,CX,CY-.004,3000,30,-4),(58.85,CX,CY-.004,3120,24,0));f=pm(cam,.3,.10);c=ctx(f);fillc(c,cam,DC,DCc,.30,7);pins(c,cam,lambda p:0 if STN.index(p) in LOST else pop(t,57.2+.012*STN.index(p),.25),.44);glow(c,'Still there',175,W/2,330,t,57.75,58.85,GR);return f,c
    cam=zc(t,(61.15,CX,CY-.004,2900,26,-5),(63.6,CX,CY-.004,3120,14,0),(65.6,CX,CY-.004,3420,6,4));f=pm(cam,.25,.10);c=ctx(f);u=S(t,61.35,62.6);q=S(t,62.55,63.2);fillc(c,cam,SQ,YL,.34*q,0);L=P(cam,SQ);gline(c,part([p[:2] for p in L],u),YL,14+5*q);pins(c,cam,lambda p:0 if STN.index(p) in LOST else 1,.40)
    k=(t-63.0)/.9
    if 0<k<1:M=[(cam(CX,CY)[0]+(p[0]-cam(CX,CY)[0])*(1+.28*k),cam(CX,CY)[1]+(p[1]-cam(CX,CY)[1])*(1+.28*k)) for p in L];path(c,M,True);c.set_line_width(10);rgb(c,WH,.8*(1-k));c.stroke()
    x,y,_=cam(-77.04,38.895);lay(c,'Washington DC',86,x,y-60,t,63.1,99,-2);lay(c,'1791',150,x,y+50,t,63.3,99,-2);glow(c,'The square is back',125,W/2,330,t,63.0,99,YL);return f,c
CUT=[4.86,9.75,15.95,18.6,21.1,32.9,37.7,39.0,41.3,48.88,53.45,57.1,58.85,59.95,61.15]
SCN=[A,B,B,walk,walk,deal,alex,alex,alex,vote,tod,y0,last,y1,y2,last]
