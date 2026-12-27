exec(open('/home/claude/lib44.py').read());exec(take(38,'sun'))
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150)
def sst():                                               # sea coloured by its usual summer heat; cold tongue along the West Coast
    if os.path.exists('/home/claude/v48/sst.png'):return
    a=DAY.P[1];h,w=a.shape[:2];f=lambda L:np.int32([[((x-DAY.L0)*DAY.S/2)*16,((DAY.m0-my(y))*DAY.S/2)*16] for x,y in L]);b=bx(-137,2,-59,57);land=uu([shape(x['geometry']).buffer(0).intersection(b) for x in json.load(open('/home/claude/s2/ne/ne_10m_land.json'))['features']]);m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[f(q) for q in rings(land,0)],255,cv2.LINE_AA,4)
    la=np.array([lp(DAY,0,2*y)[1] for y in range(h)],np.float32);lo=DAY.L0+np.arange(w,dtype=np.float32)*2/DAY.S;LO,LA=np.meshgrid(lo,la);cs=np.interp(la,[15,20,23,28,32.5,34.5,37,40.4,46,50],[-95,-105.6,-110,-114.5,-117.2,-120.5,-122.5,-124.3,-124,-128])[:,None];d=np.clip(cs-LO,0,40)*np.cos(np.radians(LA))
    T=np.interp(la,[5,18,24,28,33,38,44,55],[84,84,81,76,72,67,62,55])[:,None].astype(np.float32)*np.ones((1,w),np.float32)-11*np.exp(-d/4.5)*np.interp(la,[21,27,34,42,50],[0,.55,1,1,.6])[:,None];E_a=np.interp(la,[5,24,30,35,40,45,56],[84,85,84,80,72,60,50])[:,None]*np.ones((1,w));T=np.where(LO>np.interp(la,[7,9.5,15,18,22,33],[-77,-80,-88,-95,-102,-110])[:,None],E_a,T)
    X=[50,57,64,70,76,80,84];R_=[(196,96,26),(214,130,30),(206,170,70),(120,196,150),(70,196,236),(30,130,246),(24,60,232)];col=np.dstack([np.interp(T,X,[c[i] for c in R_]) for i in range(3)]).astype(np.float32);g=a.astype(np.float32);k=(m/255.)[...,None];o=g*k+(col*.80+g*.20)*(1-k);cv2.imwrite('/home/claude/v48/sst.png',o.clip(0,255).astype(np.uint8))
sst();SST=Lay('/home/claude/v48/sst.png',-136,56,35,40)
def pm(cam,fog=.3,dk=0,heat=0):
    f=paint(cam,[WO,WD_,DAY,SST],al=[1,lz(cam,12,18),lz(cam,16,26),heat],bg=(150,90,40),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
rFL,rCA=rings(sg('FL'),.02),rings(sg('CA'),.02);HO,CO_=(255,120,30),(60,170,255)
def _hur(n=720):                                         # storm seen from space, turns left like in the north
    y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-n/2)/(n/2);y=(y-n/2)/(n/2);r=np.hypot(x,y)+1e-5;th=np.arctan2(y,x);rn=np.random.default_rng(4);nz=sum(cv2.resize(rn.random((s,s)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*w for s,w in((10,.35),(28,.3),(70,.2),(160,.15)))
    arm=.5+.5*np.cos(2*(th-2.6*np.log(r+.05)));arm2=.5+.5*np.cos(5*(th-2.3*np.log(r+.05))+1);d=(.55*arm+.25*arm2+.75*(nz-.35))*np.clip(1.25-r*1.12,0,1)+1.0*np.exp(-(r/.34)**2);a=np.clip((d-.22)*2.1,0,1)*np.clip((1-r)*5,0,1)*np.clip((r-.045)*30,0,1);sh=np.clip(.72+.34*nz+.18*np.cos(th+2.3)+.12*arm,0,1)
    o=np.zeros((n,n,4),np.uint8);[o.__setitem__((...,i),(np.clip(sh*v,0,1)*a*255).astype(np.uint8)) for i,v in enumerate((1.0,.98,.96))];o[...,3]=(a*255).astype(np.uint8);return np.ascontiguousarray(o)
_ha=_hur();_hs=C.ImageSurface.create_for_data(memoryview(_ha.reshape(-1)),C.FORMAT_ARGB32,720,720)
_hb=_ha.astype(np.float32);_y,_x=np.mgrid[0:720,0:720];_k=np.clip(1-np.hypot(_x-360,_y-360)/60.,0,1)[...,None];_hb=(_hb*(1-_k)+np.float32([214,212,208,255])*_k);_hb=np.ascontiguousarray(cv2.GaussianBlur(_hb,(0,0),5).clip(0,255).astype(np.uint8));_ht=C.ImageSurface.create_for_data(memoryview(_hb.reshape(-1)),C.FORMAT_ARGB32,720,720);EYE=[1]
def hur(c,x,y,q,t,al=1.):
    if q<=.02 or al<=.01:return
    c.save();c.translate(x+16*q,y+26*q);c.scale(q,q*.9);g=C.RadialGradient(0,0,20,0,0,330);g.add_color_stop_rgba(0,0,0,0,.40*al);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.rectangle(-340,-340,680,680);c.fill();c.restore();c.save();c.translate(x,y);c.scale(q,q*.94);c.rotate(-t*1.5);c.set_source_surface(_hs if EYE[0] else _ht,-360,-360);c.paint_with_alpha(al);c.restore()
def trk(c,cam,L,u,t,q,al=1.,col=WH):                     # storm moving along a track
    Q=[p[:2] for p in P(cam,smooth(L,12))];u=clip(u,0,1)
    if u>0:dash(c,part(Q,u),7,.8*al,col);x,y=part(Q,u)[-1];hur(c,x,y,q,t,al);return x,y
    hur(c,*Q[0],q,t,al);return Q[0]
def pin(c,x,y,q,col=RE):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.arc(0,-88,42,math.pi*.86,math.pi*2.14);c.line_to(0,0);c.close_path();rgb(c,col,1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,-88,15,0,7);rgb(c,WH,1);c.fill();c.restore()
def A(t):
    cam=zc(t,(0,-79.5,26.6,74,12,-3),(2.75,-79.8,27.0,82,8,-1),(3.7,-120.0,35.2,86,8,1),(5.61,-120.4,35.6,96,14,2));f=pm(cam,.2);c=ctx(f);states(c,cam,.45);area(c,cam,rFL,HO,.40*(1-S(t,3,3.5)),9,1);area(c,cam,rCA,YL,.42*S(t,3.2,3.8),10,S(t,3.2,3.8))
    if t<3.5:
        for i,(L,a) in enumerate((([(-66,21.5),(-73,23.8),(-78,25.4),(-81.2,26.8)],-.9),([(-84.5,18.5),(-85.6,22.5),(-84.8,26.2),(-83.6,29.6)],.35),([(-68,28.6),(-74,28.8),(-78.6,28.6),(-81.6,28.9)],1.15))):
            u=S(t,a,a+1.5);x,y=trk(c,cam,L,u,t+i,.50*pop(t,a,.3) if a>0 else .50)
        x,y,_=cam(-81.6,28.2);lay(c,'Florida',120,clip(x-60,250,800),y+330,t,-.2,3.1,-3);glow(c,'Again and again',145,W/2,330,t,1.8,3.0,RE)
    x,y,_=cam(-119.6,37.2);lay(c,'California',120,clip(x,300,780),y-240,t,3.3,99,-3);sun(c,270,560,.9*pop(t,4.35,.3),t);return f,c
def B(t):
    cam=zc(t,(5.61,-101,34,16,8,-2),(7.56,-101.5,33.5,17,4,0));f=pm(cam,.2,.05);c=ctx(f);states(c,cam,.4);area(c,cam,rFL,HO,.5,6);area(c,cam,rCA,YL,.5,6)
    for i,L in enumerate(([(-66,21.5),(-73,23.8),(-78,25.4),(-81.2,26.8)],[(-84.5,18.5),(-86.6,22.5),(-88.8,26.2),(-90.6,29.6)],[(-62,26),(-70,29),(-75.6,32),(-78.6,34.2)])):trk(c,cam,L,S(t,5.2+.2*i,6.7+.2*i),t+i,.24)
    x,y,_=cam(-123,35);hur(c,x+20,y+140,.24*pop(t,5.9,.3),t);cross(c,x+20,y+140,74,pop(t,6.8,.25));glow(c,'Almost never',165,W/2,330,t,6.5,7.56,YL);return f,c
EP=[(-106,17.2),(-112.5,19.6),(-117.5,15.6),(-101.5,13.6),(-122,20),(-110,13.2),(-126,15.4),(-116.5,23.2)];AT_=[(-60,17),(-76,20.5),(-88,24.5),(-57,24.5),(-70,28),(-66,13.8),(-78,33)]
def Cc(t):
    cam=zc(t,(7.56,-112,22,36,12,2),(13.0,-113.2,20.5,29,12,0),(14.4,-89.5,23,14.6,4,0),(16.37,-89.5,23,14.8,2,0));f=pm(cam,.2);c=ctx(f);states(c,cam,.4);area(c,cam,rCA,YL,.45,6);n=0;s_=mix(.42,.21,S(t,13.2,14.3))
    for i,(lo,la) in enumerate(EP):q=pop(t,8.3+.0*i if i==0 else 10.35+.17*i,.3);x,y,_=cam(lo+.12*(7.6-t)*.6,la);hur(c,x,y,s_*q,t+i*2);n+=q>.5
    for i,(lo,la) in enumerate(AT_):q=pop(t,14.75+.12*i,.3);x,y,_=cam(lo,la);hur(c,x,y,s_*q,t+i*3)
    x,y,_=cam(-102.8,22.4);lay(c,'Mexico',110,clip(x,220,860),y-40,t,13.0-.0,14.0,-3) if 0 else lay(c,'Mexico',110,clip(x,220,840),y-60,t,8.0,13.4,-3)
    glow(c,'The Pacific has them',118,W/2,330,t,8.2,9.3,WH)
    if t>10.35:
        su,w,h=text('about 8 a year',118,WH,XB)[:3];al=R(t,10.35,10.55)*(1-R(t,13.0,13.3));c.set_source_surface(su,W/2-w/2,300);c.paint_with_alpha(al)
    x,y,_=cam(-114,9);lay(c,'about 8',110,clip(x,250,800),y,t,14.2,99,-3);x,y,_=cam(-60,35.5);lay(c,'about 7',110,clip(x,250,820),y,t,15.5,99,-3);glow(c,'About the same',140,W/2,330,t,15.1,16.37,YL);return f,c
_rw=np.random.default_rng(3);WN=[(_rw.random(),9+17*_rw.random(),_rw.random()) for _ in range(26)]
def D(t):
    cam=zc(t,(16.37,-96,22,17.5,6,0),(20.6,-96,22,18.2,8,0),(21.4,-76,25,30,12,-2),(23.4,-78,26,33,12,0),(24.3,-119,20,30,12,2),(25.65,-122,20,29,10,0));f=pm(cam,.2,.05);c=ctx(f);states(c,cam,.35);area(c,cam,rCA,YL,.45,6);k=S(t,16.8,17.5)
    for a,la,b in WN:
        u=(a+t*(.11+.05*b))%1;lo=mix(-28,-158,u);L=[cam(lo+s_*7,la+.8*math.sin(s_*3+t+a*9))[:2] for s_ in np.linspace(0,1,8)];path(c,L);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(5+6*b);rgb(c,WH,.62*k*math.sin(u*math.pi));c.stroke()
    if t<21.5:
        L=[cam(lo,21.5)[:2] for lo in np.linspace(-66,-126,20)];u=S(t,19.6,20.9)
        if u>.05:stream(c,L,t,(120,210,255),22,1,u,300)
        glow(c,'1. The wind',180,W/2,330,t,17.0,18.9,(120,210,255));lay(c,'West',110,200,cam(-120,21.5)[1]-90,t,20.9,21.5,-3)
    for i,L in enumerate(([(-46,15),(-58,17.5),(-70,21.5),(-79,26.4)],[(-58,12.5),(-70,16),(-80,20),(-88,26),(-90.5,29.6)])):
        if t>20.4:trk(c,cam,L,S(t,21.0+.2*i,23.3+.2*i),t+i,.40,1)
    for i,L in enumerate(([(-103,15),(-112,17.5),(-122,19),(-134,19.5)],[(-101,11),(-109,12.2),(-119,13.2),(-132,13.6)])):
        if t>23.3:trk(c,cam,L,S(t,23.7+.2*i,26.0+.2*i),t+i,.38,1)
    glow(c,'Toward America',140,W/2,330,t,21.8,23.3,RE);glow(c,'Out to sea',175,W/2,330,t,24.4,25.65,BL);return f,c
def E_(t):
    h_=S(t,27.6,28.6);cam=zc(t,(25.65,-115.5,22.5,52,18,2),(28.6,-117,26,46,14,0),(31.8,-118,28,50,12,-2),(37.9,-119.5,30.5,56,12,0));f=pm(cam,.2,0,.92*h_);c=ctx(f);states(c,cam,.4);area(c,cam,rCA,YL,.34,8)
    for i,la in enumerate((20,18)):0
    L=[(-108,16.5),(-111.5,18.6),(-114.8,21.4),(-117.2,25.2),(-118.8,28.6),(-119.6,31.2)];u=np.interp(t,[25.65,27.3,31.8,34.8,37.4,37.9],[0,.30,.40,.52,.90,.93]);w_=S(t,35.0,37.7)
    CU=smooth([(-126.5,46.5),(-125.8,42),(-124.2,38),(-121.9,34.4),(-120.4,32.4)],14);trk(c,cam,L,float(u),t*(1-.0),mix(.56,.27,w_),1-.45*w_)
    if t>31.7:stream(c,[p for p in P(cam,CU) if -1500<p[1]<3600],t,CO_,24,1,S(t,31.9,33.6),260);x,y,_=cam(-123.4,37.0);lay(c,'Cold current',100,clip(x-110,320,700),y,t,32.2,34.9,-3)
    x,y,_=cam(-113,19.4);lay(c,'80°F',150,clip(x-190,220,800),y+215,t,30.4,34.6,-3);x,y,_=cam(-122.6,35.6);lay(c,'60s °F',110,clip(x-120,230,800),y+150,t,34.95,99,-3)
    glow(c,'If one turns north',130,W/2,330,t,26.3,27.6,WH);glow(c,'2. Cold water',165,W/2,330,t,28.0,29.6,CO_);glow(c,'Needs warm water',130,W/2,330,t,29.7,31.7,HO);glow(c,'Loses its power',145,W/2,330,t,35.7,37.9,GR);return f,c
SD,LA_=(-117.16,32.72),(-118.24,33.95)
def paper(c,q,x,y,rot,k=0):                              # old newspaper
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(q,q);c.rectangle(-300+14,-400+20,600,800);rgb(c,(0,0,0),.4);c.fill();c.rectangle(-300,-400,600,800);rgb(c,(236,222,188),1);c.fill_preserve();c.set_line_width(5);rgb(c,(120,100,70),1);c.stroke();su,w,h=text('NEWS',104,(56,46,36),XB)[:3];c.set_source_surface(su,-w/2,-366);c.paint();c.set_line_width(5);rgb(c,(70,58,44),1);[(path(c,[(-270,yy),(270,yy)]),c.stroke()) for yy in(-240,-226)];su,w,h=text('1858',70,(56,46,36),XB)[:3];c.set_source_surface(su,-w/2,-214);c.paint()
    for co in range(3):
        for r in range(17):
            yy=-104+r*28
            if co==1 and r<7:continue
            path(c,[(-270+co*188,yy),(-270+co*188+(164 if (r*3+co)%5 else 104),yy)]);c.set_line_width(9);rgb(c,(140,122,94),1);c.stroke()
    c.rectangle(-82,-92,164,180);rgb(c,(186,170,136),1);c.fill();c.restore();c.save();c.translate(x,y);c.rotate(rot);c.scale(q,q);path(c,[(-70,40),(-30,30),(10,44),(70,32)]);c.set_line_width(5);rgb(c,(90,76,54),1);c.stroke();path(c,[(-70,62),(-20,52),(30,66),(70,56)]);c.stroke();c.save();c.rotate(-.3);path(c,[(-44,14),(40,14),(26,36),(-30,36)],True);c.fill();path(c,[(-6,14),(-6,-62)]);c.stroke();path(c,[(0,-56),(38,4),(0,4)],True);c.fill();path(c,[(-12,-44),(-38,4),(-12,4)],True);c.fill();c.restore()
    if k>.01:c.rectangle(-96,-106,192,208);c.set_line_width(14*k);rgb(c,RE,1);c.stroke()
    c.restore()
def F(t):
    if t<45.2:
        cam=zc(t,(37.9,-118.6,31.4,120,18,-3),(41.5,-118.0,32.2,170,22,0),(45.2,-117.9,32.7,205,20,2));f=pm(cam,.3,.14);c=ctx(f);states(c,cam,.5);edge(c,cam,rCA,4,.8);x,y,_=cam(*SD);pin(c,x,y,1.0*pop(t,42.3,.3));0
        trk(c,cam,[(-116.6,28.6),(-117.1,30.6),(-117.5,32.0),(-118.0,33.2)],S(t,39.8,44.6)*.88,t,.72);k=S(t,43.3,43.8);x,y,_=cam(*SD);lay(c,'San Diego',92,clip(x+190,320,790),y+175,t,42.35,99,-3)
        for i in range(16):
            a=RD[i];u=(t*(.6+.3*a[2])+a[0])%1;X,Y=-200+u*1500,300+a[1]*1350-u*160;path(c,[(X,Y),(X+110+60*a[3],Y-20)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(7);rgb(c,WH,.6*k*math.sin(u*math.pi));c.stroke()
        year(c,'1858',470,t,39.85,41.9);glow(c,'It has happened',135,W/2,330,t,38.4,39.75,YL);glow(c,'Damage',185,W/2,330,t,44.4,45.2,RE);return f,c
    f=np.empty((H,W,4),np.uint8);f[:]=(46,32,24,255);c=ctx(f);g=C.RadialGradient(W/2,900,100,W/2,900,1100);g.add_color_stop_rgba(0,.42,.31,.20,1);g.add_color_stop_rgba(1,.10,.08,.07,1);c.set_source(g);c.paint();z=1+.03*(t-45.2)/6
    lit=S(t,47.4,48.3);[paper(c,.62*z*pop(t,45.0+.08*i,.3),x,y,r) for i,(x,y,r) in enumerate(((250,900,-.24),(840,860,.20),(300,1450,.16),(820,1480,-.14)))];c.rectangle(0,0,W,H);rgb(c,(14,10,8),.62*S(t,45.8,46.6)*(1-.35*lit));c.fill();paper(c,1.02*z*pop(t,47.9,.35),W/2,1130,-.03+.02*math.sin(t),S(t,48.7,49.1))
    glow(c,'Forgotten',185,W/2,330,t,45.9,47.4,(170,180,200));glow(c,'Found again',170,W/2,330,t,48.0,49.8,GR);glow(c,'Almost 150 years',140,W/2,330,t,49.95,51.82,YL);return f,c
def G(t):
    cam=zc(t,(51.82,-118.8,31.9,130,18,3),(57.48,-118.4,33.1,190,22,0));f=pm(cam,.3,.22);c=ctx(f);states(c,cam,.5);edge(c,cam,rCA,4,.8);x,y,_=cam(-118.19,33.77);EYE[0]=0;X,Y=trk(c,cam,[(-117.6,29.0),(-118.3,31),(-118.4,32.6),(-118.19,33.77)],S(t,51.6,54.6),t,.72*(1-.25*S(t,55.4,57.4)));EYE[0]=1;rain(c,t,-40,W+40,.42*S(t,53.6,54.8));x,y,_=cam(*LA_);pin(c,x,y,.95*pop(t,54.9,.3));lay(c,'Los Angeles',100,clip(x,320,740),y-170,t,54.95,99,-3);year(c,'1939',470,t,52.0,53.7);glow(c,'Tropical storm',145,W/2,330,t,53.75,55.7,WH);lay(c,'45 people killed on land',72,W/2,400,t,56.2,99,0);return f,c
@SC
def jumper(c,t=0,u=0):                                    # swimmer in the waves, arms up when cold
    y=-60*abs(math.sin(u*9))*(1 if u>0 else 0);sk=(196,142,104);c.translate(0,y);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(24);rgb(c,sk,1);[(path(c,[(x,-90),(x*1.4,-8)]),c.stroke()) for x in(-18,18)];rr_(c,-40,-200,80,74,24);rgb(c,sk,1);c.fill();rr_(c,-42,-140,84,64,18);rgb(c,(230,70,60),1);c.fill();up=1 if u>0 else 0
    for s_ in(-1,1):path(c,[(s_*36,-184),(s_*(74 if up else 62),-206 if up else -140),(s_*(64+(8*math.sin(t*22) if up else 0)),-270 if up else -96)]);c.set_line_width(20);rgb(c,sk,1);c.stroke()
    c.new_path();c.arc(0,-242,37,0,7);rgb(c,sk,1);c.fill();c.new_path();c.arc(0,-251,39,math.pi*.98,math.pi*2.02);c.close_path();rgb(c,(70,44,28),1);c.fill()
    for s_ in(-1,1):c.new_path();c.arc(s_*13,-240,5+2*up,0,7);rgb(c,(30,24,24),1);c.fill()
    c.save();c.translate(0,-220);c.scale(1,1.1 if up else .4);c.new_path();c.arc(0,0,9,0,7);c.restore();rgb(c,(120,40,40),1);c.fill()
def wv(c,y,a,k,sp,t,col,al=1.):
    L=[(x,y+a*math.sin(x*k+t*sp)+a*.45*math.sin(x*k*2.1-t*sp*1.3+1)) for x in range(-20,W+21,14)];path(c,L+[(W+20,H+20),(-20,H+20)],True);rgb(c,col,al);c.fill();path(c,L);c.set_line_width(9);rgb(c,WH,.8*al);c.stroke()
def I(t):
    if t<61.55:
        f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([232,170,90])*(1-y)+np.float32([244,226,196])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;c=ctx(f);sun(c,840,560,.95,t);[cloud(c,x+16*(t-57.5),yy,q,.0,.95) for x,yy,q in((200,700,1.1),(600,820,.8))];wv(c,1050,12,.010,1.2,t,(44,120,190));wv(c,1230,18,.008,-1.5,t,(38,132,204));u=max(0,t-60.0);jumper(c,540,1560,1.75,t,u);wv(c,1470,20,.0085,1.8,t,(52,160,222),.80);splash(c,540,1480,t,60.75,.9)
        path(c,[(-20,1760),(300,1715),(700,1700),(W+20,1660),(W+20,H+20),(-20,H+20)],True);rgb(c,(240,214,160),1);c.fill();k=pop(t,59.6,.3);glow(c,'Nothing comes',150,W/2,330,t,58.0,59.4,WH);glow(c,'So cold!',200,W/2,330,t,60.1,61.55,CO_);return f,c
    cam=zc(t,(61.55,-118.5,30.5,46,14,2),(65.2,-119.2,31.6,54,16,-1));f=pm(cam,.2,0,.92);c=ctx(f);states(c,cam,.45);area(c,cam,rCA,YL,.45,10);k=S(t,61.75,62.5);SH=smooth([(-128.5,41.5),(-127.3,37),(-124.2,33),(-120.4,30.2),(-116.8,29.0)],14);Q=P(cam,SH)
    if k>0:
        q=part(Q,k);L=[p[:2] for p in q]
        for w_,al in((150,.12),(100,.18),(54,.30)):path(c,L);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w_*(1+.06*math.sin(t*4)));rgb(c,CO_,al);c.stroke()
        gline(c,L,(120,220,255),16,1)
    for i,(Lh,a) in enumerate((([(-113,18.5),(-116.4,21.5),(-119,25),(-121.4,28.4),(-122.6,30.6)],61.5),([(-107,16),(-111.4,19.4),(-114.6,23),(-117.2,26.6),(-118.4,28.4)],62.2))):u=S(t,a,a+2.7);w_=S(u,.45,.97);trk(c,cam,Lh,u,t+i,.46*(1-.6*w_),1-.96*w_)
    x,y,_=cam(-119.4,37.2);lay(c,'California',104,clip(x+60,320,760),y,t,61.6,99,-3);glow(c,'A cold shield',165,W/2,330,t,61.95,99,CO_);return f,c
CUT=[5.61,7.56,16.37,25.65,37.9,51.82,57.48]
SCN=[A,B,Cc,D,E_,F,G,I]
