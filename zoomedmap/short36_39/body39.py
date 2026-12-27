exec(open('/home/claude/lib36.py').read());exec(open('plane.py').read())
WD=Lay('wide.png',-150,72,16,0);AM=Lay('am.png',-120,42,40,200);PN=zlay('pan.png',-78.7,8.4,8,150);DR=zlay('dar.png',-77.5,8.1,11,130);GE=json.load(open('geo.json'))
SOU=['48','40','05','22','28','01','13','12','45','37','47','04','35'];CA=['Mexico','Guatemala','Belize','Honduras','El Salvador','Nicaragua','Costa Rica','Panama'];SA=['Colombia','Venezuela','Ecuador','Peru','Brazil']
def pm(cam,fog=.3):return paint(cam,[WD,AM,PN,DR],al=[1,lz(cam,16,26),lz(cam,70,130),lz(cam,420,900)],bg=(80,40,16),fog=fog)
def red(c,cam,lat,al=.40,states_=True,col=RE,skip=(),top=None):   # flies live south of this latitude
    a,b=[cam(x,lat)[:2] for x in(-130,-30)];c.save();path(c,[a,b,(W+3000,H+6000),(-3000,H+6000)],True);c.clip()
    if states_:
        for k in SOU:
            if k in skip:continue
            for q in ST[k]:
                L=P(cam,q)
                if len(L)>5:path(c,L,True);rgb(c,col,al);c.fill()
    for n in CA+SA:
        for q in GE[n]:
            L=P(cam,q[::2] if len(q)>300 else q)
            if len(L)>3:path(c,L,True);rgb(c,col,al);c.fill_preserve();c.set_line_width(2);rgb(c,WH,.25);c.stroke()
    c.restore()
def bline(cam,k):return max(([p[:2] for p in P(cam,q)] for q in GE[k]),key=len)
def flyb(c,x,y,q,t,ang=0,col=(40,130,140),eye=(210,50,40),ph=0):  # a fly seen from above, nose up at ang=0
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate(ang);c.scale(q,q);f=.12*math.sin(t*46+ph)
    for s_ in(1,-1):
        for k,(a,b) in enumerate(((-38,-66),(0,-84),(34,-62))):path(c,[(s_*18,-8+k*16),(s_*(56+k*2),-24+k*30),(s_*78,-6+k*44)]);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);rgb(c,(24,26,30),1);c.stroke()
    c.save();c.scale(1,1.45);c.new_path();c.arc(0,36,34,0,7);c.restore();rgb(c,col,1);c.fill()
    for k in range(3):path(c,[(-30+k*4,40+k*17),(30-k*4,40+k*17)]);c.set_line_width(6);rgb(c,tuple(int(v*.55) for v in col),1);c.stroke()
    c.new_path();c.arc(0,-2,34,0,7);rgb(c,tuple(int(v*.8) for v in col),1);c.fill()
    for k in(-12,0,12):path(c,[(k,-26),(k,22)]);c.set_line_width(4);rgb(c,(20,24,28),.7);c.stroke()
    for s_ in(1,-1):
        c.save();c.rotate(s_*(-.42+f));c.save();c.translate(s_*16,46);c.scale(1,2.7);c.new_path();c.arc(0,0,27,0,7);c.restore();rgb(c,(232,244,255),.62);c.fill_preserve();c.set_line_width(3);rgb(c,WH,.9);c.stroke();c.restore()
    c.new_path();c.arc(0,-46,22,0,7);rgb(c,(40,42,46),1);c.fill()
    for s_ in(1,-1):c.save();c.translate(s_*17,-50);c.scale(1,1.3);c.new_path();c.arc(0,0,15,0,7);c.restore();rgb(c,eye,1);c.fill();c.new_path();c.arc(s_*13,-58,4,0,7);rgb(c,WH,.9);c.fill()
    c.restore()
GOOD,BAD=(236,176,40),(36,120,150)
def drop(c,x,y,t,a,n=70,hh=520,q=1.,sd=1):               # flies spreading down out of a plane
    r=np.random.default_rng(sd)
    for i in range(n):
        u=((t-a)*.55+r.random())%1;b=t-u/.55
        if b<a:continue
        X=x+(r.random()-.5)*(60+420*u)*q+18*math.sin(t*7+i);Y=y+hh*u*q;s_=(3.5+5*r.random())*q*(1+.5*u)
        c.new_path();c.arc(X,Y,s_,0,7);rgb(c,(255,214,70),(1-u**3)*.95);c.fill();path(c,[(X-s_*1.7,Y-s_*.8+math.sin(t*50+i)*s_*.5),(X,Y),(X+s_*1.7,Y-s_*.8+math.sin(t*50+i)*s_*.5)]);c.set_line_width(s_*.6);rgb(c,WH,.75*(1-u**3));c.stroke()
def A(t):
    if t<5.4:
        cam=zc(t,(0,-77.35,8.45,760,46,-8),(2.6,-77.45,8.25,700,44,-3),(5.4,-77.6,8.0,560,38,4));f=pm(cam,.5);c=ctx(f)
        for i,(x0,y0,v,q,d) in enumerate(((-120,900,250,1.55,0),(-420,1190,225,1.9,.5),(-760,700,200,1.15,.3))):x=x0+v*(t+.9)*1.0;y=y0-46*(t);drop(c,x-60*q,y+30*q,t,-3+d,64,430,q,i+1);c.save();c.new_path();c.restore();plane(c,x,y,-.17,1.35*q)
        glow(c,'Millions of flies',138,W/2,330,t,1.65,3.4,YL);glow(c,'Every week',175,W/2,330,t,4.05,5.4,OG);return f,c
    cam=zc(t,(5.4,-86,24,21,24,3),(7.05,-86,23.5,23,20,0));f=pm(cam);c=ctx(f);a,b=cam(-97,37),cam(-78,8.6);u=S(t,5.6,6.3);L=[(mix(a[0],b[0],k/30)+170*math.sin(k/30*math.pi),mix(a[1],b[1],k/30)) for k in range(31)];gline(c,part(L,u),GR,14)
    for k in range(4):
        v=((t-5.8)*.8+k*.25)%1
        if t>5.8 and v<u:x,y=L[int(v*30)];c.new_path();c.arc(x,y,40,0,7);rgb(c,(40,150,80),1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();su,w,h=text('$',56,WH,XB)[:3];c.set_source_surface(su,x-w/2,y-h/2);c.paint()
    x,y,_=cam(-98,39.2);lay(c,'USA',130,x,y+20,t,5.45,7.05,-3);dot(c,b,pop(t,6.2,.25),'Panama',0,84,92);glow(c,'US helps pay',165,W/2,330,t,5.75,7.05,GR);return f,c
def bgp(t,k=0):                                          # soft dark-to-colour background for drawings
    a,b=(((66,44,24),(120,84,40)),((40,56,30),(96,130,70)),((30,30,60),(70,70,130)))[k];y=np.linspace(0,1,H)[:,None,None];f=np.empty((H,W,4),np.uint8);f[...,:3]=np.float32(a)*(1-y)+np.float32(b)*y;f[...,3]=255;return np.ascontiguousarray(f)
def jung(t,lo=-77.5,la=8.0,z=900):cam=zc(t,(0,lo,la,z,30,-3),(64,lo-.5,la-.3,z*1.1,30,3));f=pm(cam,.4);f=np.ascontiguousarray(cv2.convertScaleAbs(f,alpha=.62));f[...,3]=255;return f,ctx(f)
def war(t):
    if t<9.95:
        f,c=jung(t);k=S(t,7.1,7.9);b=26*math.sin(t*9)*R(t,8.6,8.8);flyb(c,285+b,1000,2.1*max(.03,pop(t,7.12,.35)),t,math.pi/2,GOOD);
        if t>8.5:flyb(c,W-285-b,1000,2.1*max(.03,pop(t,8.55,.35)),t,-math.pi/2,BAD,ph=2)
        glow(c,'Weapons',200,W/2,330,t,7.65,8.8,YL);glow(c,'Fly vs. fly',185,W/2,330,t,9.05,9.95,RE);return f,c
    f,c=jung(t);flyb(c,W/2+6*math.sin(t*20),1000,mix(4.4,5.0,S(t,9.95,11.1)),t,.12*math.sin(t*3),BAD);glow(c,'Screwworm',185,W/2,330,t,10.2,11.12,RE);return f,c
def field(t,x0=0):                                      # prairie with a sky for cattle scenes
    cam=zc(t,(0,-99,33.5,190,58,-3),(64,-98,33.5,200,58,3));f=paint(cam,[WD],fog=.9);c=ctx(f);g=C.LinearGradient(0,0,0,760);g.add_color_stop_rgb(0,.24,.52,.82);g.add_color_stop_rgb(1,.80,.90,.97);c.rectangle(0,0,W,760);c.set_source(g);c.fill();g=C.LinearGradient(0,756,0,H);g.add_color_stop_rgb(0,.56,.72,.34);g.add_color_stop_rgb(1,.28,.47,.17);c.rectangle(0,756,W,H);c.set_source(g);c.fill()
    for x,y,z,w in RD[:230]:X=x*W;Y=790+y*1150;s_=8+26*y;path(c,[(X-s_*.4,Y),(X-s_*.5+3*math.sin(t*2+w*9),Y-s_),(X,Y),(X+s_*.4+3*math.sin(t*2+w*9),Y-s_*1.1),(X+s_*.3,Y)]);c.set_line_width(2.5+2*y);rgb(c,(60,104,38),.55);c.stroke()
    for i,(x,y,q) in enumerate(((180,210,.9),(820,560,1.0),(560,640,.7))):cloud(c,x+t*9,y,q,0,.9)
    return f,c
def wound(t):
    f,c=field(t);z=mix(1,1.22,S(t,11.6,13.4));c.save();c.translate(W/2,1010);c.scale(z,z);c.translate(-W/2,-1010);cow(c,W/2-20,1290,2.45,t)
    x,y=W/2+53,984;q=S(t,11.15,11.4);c.new_path();c.arc(x,y,32*q+.01,0,7);rgb(c,(196,52,46),.95);c.fill()
    for i in range(7):
        a=pop(t,11.75+.07*i,.2)
        if a>.02:c.save();c.translate(x-18+13*(i%4),y-10+18*(i//4));c.rotate(.5*i);c.scale(1,2);c.new_path();c.arc(0,0,4.6*a,0,7);c.restore();rgb(c,(255,250,226),1);c.fill()
    u=S(t,11.15,11.75);flyb(c,mix(W+80,x+66,u),mix(700,y-44,u)+4*math.sin(t*20),.62,t,-2.3,BAD);c.restore();glow(c,'Eggs in a wound',145,W/2,330,t,11.65,12.9,YL);glow(c,'Eaten alive',185,W/2,330,t,13.2,14.5,RE);return f,c
def south(t):
    cam=zc(t,(14.5,-92,32.5,26,28,-3),(16.95,-90,32.5,31,24,2));f=pm(cam);c=ctx(f);red(c,cam,mix(24,40,S(t,14.6,15.9)),.42);states(c,cam,.4)
    for i,(lo,la) in enumerate(((-99.5,31.3),(-97,35.6),(-92.4,34.6),(-92.3,31),(-89.6,32.7),(-86.7,32.8),(-83.4,32.7),(-81.7,28.4),(-105.8,34))):
        x,y,w=cam(lo,la);cow(c,x,y+30,.34*w*max(.01,pop(t,14.6+.07*i,.25)),t,i,1);cross(c,x,y+8,38,pop(t,15.0+.11*i,.2))
    glow(c,'Killed cattle',165,W/2,330,t,14.95,16.95,RE);return f,c
def cross(c,x,y,r,q):
    if q<=.02:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((r*.36,WH),(r*.23,RE)):
        for s_ in(1,-1):path(c,[(x-r*q,y-s_*r*q),(x+r*q,y+s_*r*q)]);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke()
def heart(c,x,y,q,col=(236,60,84)):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.move_to(0,60);c.curve_to(-110,-20,-60,-90,0,-36);c.curve_to(60,-90,110,-20,0,60);c.close_path();rgb(c,col,1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();c.restore()
def weak(t):
    f,c=jung(t);flyb(c,W/2-(170*S(t,18.4,18.9)),1010,2.5,t,.1*math.sin(t*3)+.5*S(t,18.4,18.9),BAD)
    if t>18.4:flyb(c,mix(W+200,W/2+175,S(t,18.4,18.95)),1010,2.3,t,-.55,(120,90,60),ph=3)
    heart(c,W/2,730,1.7*pop(t,18.95,.3)*(1+.05*math.sin(t*9)));glow(c,'1 weakness',175,W/2,330,t,17.25,18.4,YL);glow(c,'Mates only once',145,W/2,330,t,18.65,19.7,(255,80,110));return f,c
def fac(c,x,y,q,t,lab=None):                           # fly factory
    c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.12);c.new_path();c.arc(0,0,440,0,7);c.restore();rgb(c,(0,0,0),.35);c.fill()
    for i,X in enumerate((-250,-170)):c.rectangle(X,-520,52,330);rgb(c,(196,92,70),1);c.fill();c.rectangle(X,-520,52,30);rgb(c,(240,236,228),1);c.fill();[(c.new_path(),c.arc(X+26+30*math.sin(u*5+i),-540-190*u,18+44*u,0,7),rgb(c,(240,244,248),.6*(1-u)),c.fill()) for u in [((t*.4+k/4+i*.13)%1) for k in range(4)]]
    path(c,[(-340,0),(-340,-230),(-226,-310),(-226,-230),(-112,-310),(-112,-230),(2,-310),(2,-230),(340,-230),(340,0)],True);rgb(c,(222,226,232),1);c.fill_preserve();c.set_line_width(8);rgb(c,(70,80,96),1);c.stroke();c.rectangle(-340,-60,680,60);rgb(c,(56,110,170),1);c.fill()
    for i in range(5):c.rectangle(-306+i*100,-180,62,66);rgb(c,(255,222,120),.75+.25*math.sin(t*3+i));c.fill_preserve();c.set_line_width(6);rgb(c,(70,80,96),1);c.stroke()
    c.rectangle(212,-150,96,150);rgb(c,(70,80,96),1);c.fill();c.restore()
def swarm(c,x,y,t,a,n,dx,dy,q=1.,col=GOOD,sd=2):         # flies streaming out of a door
    r=np.random.default_rng(sd)
    for i in range(n):
        u=(t*.62+r.random())%1
        if t-u/.62<a:continue
        j=r.random();X=x+dx*u+(j-.5)*300*u*q;Y=y+dy*u-90*math.sin(u*3.1)*(r.random())+14*math.sin(t*9+i);flyb(c,X,Y,(.20+.34*u)*q,t,math.atan2(dy,dx)+math.pi/2+.4*math.sin(t*5+i),col,ph=i)
def make(t):
    if t<23.55:
        f,c=jung(t,-79.2,9.1);fac(c,W/2-40,1180,1.12,t);swarm(c,W/2+250,1110,t,20.3,40,120,470,1.0)
        if t>22.5:
            k=pop(t,22.62,.3);c.save();c.translate(W/2-60,1420);c.scale(k+.001,k+.001);c.new_path();c.arc(0,0,130,0,7);rgb(c,(255,204,40),1);c.fill_preserve();c.set_line_width(10);rgb(c,(30,30,30),1);c.stroke()
            for i in range(3):c.new_path();a=i*2.0944+t*1.2;c.move_to(0,0);c.arc(0,0,100,a,a+1.047);c.close_path();rgb(c,(30,30,30),1);c.fill()
            c.new_path();c.arc(0,0,30,0,7);rgb(c,(255,204,40),1);c.fill();c.new_path();c.arc(0,0,18,0,7);rgb(c,(30,30,30),1);c.fill();c.restore()
        glow(c,'Fly factory',180,W/2,330,t,21.3,22.6,YL);glow(c,'Sterile',215,W/2,330,t,22.75,23.55,OG);return f,c
    cam=zc(t,(23.55,-81.5,28.0,150,44,-5),(24.98,-81.5,28.0,165,42,2));f=pm(cam,.5);c=ctx(f)
    for i,(x0,y0,q) in enumerate(((-60,800,1.9),(-380,1120,2.3))):x=x0+430*(t-23.3);y=y0-60*(t-23.5);drop(c,x-60*q,y+30*q,t,22+i*.2,80,420,q*.9,i+5);plane(c,x,y,-.14,1.3*q)
    glow(c,'Dropped',200,W/2,330,t,23.75,24.98,YL);return f,c
def eggs(t):
    f,c=jung(t,-81.2,26.3,330);u=S(t,25.0,25.8);flyb(c,W/2-mix(420,160,u),880,2.2,t,.5,BAD);flyb(c,W/2+mix(420,160,u),880,2.1,t,-.5,GOOD,ph=2);heart(c,W/2,650,1.3*pop(t,25.95,.3))
    for i in range(9):
        q=pop(t,26.85+.05*i,.2);x,y=W/2-200+100*(i%5)+(50 if i>4 else 0),1240+110*(i//5)
        if q>.02:c.save();c.translate(x,y);c.rotate(.25*math.sin(i*2));c.scale(1,1.55);c.new_path();c.arc(0,0,30*q,0,7);c.restore();g_=R(t,27.1,27.4);rgb(c,tuple(int(mix(a,b,g_)) for a,b in zip((255,250,228),(150,150,156))),1);c.fill_preserve();c.set_line_width(4);rgb(c,(120,116,110),1);c.stroke();cross(c,x,y,46,pop(t,27.12+.03*i,.18))
    glow(c,'Sterile',150,W/2+215,480,t,25.4,26.8,YL,4);glow(c,'Never hatch',175,W/2,330,t,27.3,28.35,GR);return f,c
CAMS=((28.35,-90,32,27,26,-3),(32.4,-91,29.5,27,22,1),(36.2,-89,17.5,30,22,3))
def front(c,cam,la,t,al=1.):                            # the line held by planes
    A_=[cam(lo,la)[:2] for lo in np.linspace(-120,-68,20)];gline(c,A_,YL,11,al)
def push(t):
    cam=zc(t,*CAMS);f=pm(cam);c=ctx(f)
    if t<32.45:
        fl=t>30.15;us=S(t,31.0,32.0);la=mix(40,31.4,us);red(c,cam,la if t>31 else 40,.42,True,RE,('12',) if fl else ());states(c,cam,.4)
        if fl:L=[q for q in ST['12'] if len(q)>40];[ (path(c,P(cam,q),True),rgb(c,GR,.40*R(t,30.15,30.4)),c.fill()) for q in L]
        if t>31.0:
            c.save();a,b=cam(-130,la)[:2],cam(-60,la)[:2];path(c,[a,b,(W+3000,-4000),(-3000,-4000)],True);c.clip();[(path(c,P(cam,q),True),rgb(c,GR,.34),c.fill()) for k in SOU for q in ST[k] if len(P(cam,q))>5 and k!='12'];c.restore();front(c,cam,la,t)
        glow(c,'It worked',185,W/2,330,t,28.5,29.9,GR);glow(c,'Florida: gone',150,W/2,330,t,30.1,31.2,GR);glow(c,'US: gone',185,W/2,330,t,31.5,32.45,GR);return f,c
    la=mix(31.4,14.6,S(t,32.8,34.6));la=mix(la,8.0,S(t,34.9,36.0));red(c,cam,la,.44,False);front(c,cam,la,t);states(c,cam,.3)
    for i in range(4):x,y,_=cam(-106+9*i,la+1.2);plane(c,x+20*math.sin(t*2+i),y,math.pi/2,.85);drop(c,x,y+20,t,30,14,130,.55,i)
    x,y,_=cam(-101,23.5);lay(c,'Mexico',104,max(230,x),y,t,34.1,35.2,-4);glow(c,'Pushed south',165,W/2,330,t,33.2,34.9,YL);glow(c,'Central America',140,W/2,330,t,35.1,36.2,YL);return f,c
def why(t):
    if t<38.35:cam=zc(t,(36.2,-86,14.5,36,24,3),(38.35,-88,17,30,18,0));f=pm(cam);c=ctx(f);red(c,cam,8.0,.44,False);x,y,_=cam(-80,8.6);dot(c,(x,y),pop(t,36.95,.25),'Panama',-60,-88,104);glow(c,'Why here?',185,W/2,330,t,36.5,38.35,YL);return f,c
    if t<41.75:
        cam=zc(t,(38.35,-104,28.5,33,22,-2),(41.75,-105.5,29,37,16,1));f=pm(cam);c=ctx(f);states(c,cam,.4);L=bline(cam,'_usmx');gline(c,part(L if L[0][0]<L[-1][0] else L[::-1],S(t,38.6,40.4)),YL,17);x,y,_=cam(-101,35.5);lay(c,'America',120,x,y,t,38.8,41.75,-3);x,y,_=cam(-103,24);lay(c,'Mexico',120,x,y,t,39.5,41.75,-3);glow(c,'Almost 2,000 miles',128,W/2,330,t,40.25,41.75,YL);return f,c
    cam=dive(t,41.75,43.4,(-84,14),(-77.6,8.25),32,270,(20,30),(0,-4),1.03);f=pm(cam,.35);c=ctx(f);L=bline(cam,'_pc')
    for n,col in(('Panama',GR),('Colombia',RE)):
        for q in GE[n]:
            Q=P(cam,q)
            if len(Q)>3:path(c,Q,True);rgb(c,col,.20*R(t,42.6,43.2));c.fill()
    gline(c,part(L,S(t,43.1,43.9)),YL,18)
    if t>45.8:
        for i in range(9):
            j=min(len(L)-1,int(i/8*(len(L)-1)));q=pop(t,45.85+.05*i,.25);flyb(c,L[j][0]+8*math.sin(t*8+i),L[j][1],.52*q,t,2.2,GOOD,ph=i)
    x,y,_=cam(-78.6,8.75);lay(c,'Panama',92,clip(x,220,860),y-40,t,43.0,46.75,-4);x,y,_=cam(-76.4,7.3);lay(c,'Colombia',92,clip(x,220,800),y+90,t,43.2,46.75,-4);glow(c,'Thin strip',185,W/2,330,t,43.75,45.8,YL);glow(c,'Hold the line',160,W/2,330,t,45.85,46.75,GR);return f,c
PT=smooth if 0 else None
RT=[(-77.2,7.9),(-79.6,9.0),(-81.5,8.6),(-83.6,9.6),(-84.6,10.6),(-85.6,12.3),(-86.6,13.6),(-88.6,14.3),(-90.6,15.2),(-92.6,16.3),(-94.8,17.0),(-96.6,18.6),(-98.4,20.6),(-99.6,22.6),(-100.2,25.2),(-99.6,27.2),(-99.7,28.7)]
def brok(t):
    if t<48.05:
        cam=zc(t,(46.75,-77.7,8.3,300,32,-4),(48.05,-77.7,8.3,320,30,-3));f=pm(cam,.35);c=ctx(f);L=bline(cam,'_pc');gline(c,L,YL,18);[flyb(c,L[int(i/8*(len(L)-1))][0]+8*math.sin(t*8+i),L[int(i/8*(len(L)-1))][1],.55,t,2.2,GOOD,ph=i) for i in range(9)]
        for i in range(8):a=(t*1.4+i*.37)%1;x=W*.98-120*math.sin(a*3.14)-20*(i%3);flyb(c,x,900+i*75,.55,t,-1.4+2.8*(a>.5),BAD,ph=i)
        glow(c,'It held',200,W/2,330,t,46.95,48.05,GR);return f,c
    if t<50.7:
        cam=zc(t,(48.05,-77.9,8.4,250,32,-3),(50.7,-79.2,8.8,130,28,0));f=pm(cam,.35);c=ctx(f);L=bline(cam,'_pc');k=S(t,49.8,50.1);n=len(L)
        gline(c,L[:int(n*(.5-.22*k))+1],YL,16,1-.5*k);gline(c,L[int(n*(.5+.22*k)):],YL,16,1-.5*k);x,y=L[n//2]
        for i in range(34):
            u=clip((t-49.75-.018*i)*1.05,0,1.3)
            if u>0:flyb(c,x+260-760*u+80*math.sin(i*2.3),y+120-200*u+170*math.sin(i*1.7)*min(1,u*1.6),.50+.2*(i%3)/2,t,-1.4,BAD,ph=i)
        year(c,'2023',430,t,48.25,49.75);glow(c,'It broke through',138,W/2,330,t,49.85,50.7,RE);return f,c
    cam=zc(t,(50.7,-82,11.5,52,26,2),(53.0,-94,18.5,36,22,-1),(54.6,-99,25.5,44,24,-2),(56.0,-99.5,28.0,66,28,0));f=pm(cam,.35);c=ctx(f);states(c,cam,.4);u=S(t,50.7,55.0);la=mix(8,28.9,u);red(c,cam,la,.42,False);L=[p[:2] for p in (cam(*q) for q in RT)];Q=part(L,u);gline(c,Q,RE,17);hx,hy=Q[-1];[flyb(c,hx+70*math.sin(i*2.1+t*2),hy+60*math.cos(i*1.7+t*2.4),.42,t,.2*i,BAD,ph=i) for i in range(6)]
    if t>54.8:
        TXs=pl('48');L=P(cam,TXs);path(c,L,True);rgb(c,RE,.34*R(t,54.9,55.2));c.fill();gline(c,L,RE,9,R(t,54.9,55.2),True)
    glow(c,'Moving north',165,W/2,330,t,50.95,52.4,RE);glow(c,'Mexico',190,W/2,330,t,52.5,53.45,RE);year(c,'June 2026',430,t,53.6,54.95);glow(c,'Texas',230,W/2,330,t,55.1,56.0,RE);return f,c
def new(t):
    cam=zc(t,(56.0,-100.6,28.6,120,44,-3),(60.7,-100.5,28.3,138,42,2));f=pm(cam,.5);f=np.ascontiguousarray(cv2.convertScaleAbs(f,alpha=.9));f[...,3]=255;c=ctx(f);k=pop(t,57.1,.4);fac(c,W/2-50,1150,1.15*k,t) if k>.02 else 0;swarm(c,W/2+215,1090,t,58.4,54,-120,480,1.0,GOOD,4) if t>58.4 else 0
    glow(c,'New factory',175,W/2,330,t,57.1,58.75,YL);n=int(round(300*S(t,58.8,59.6)));glow(c,f'{n} million',185,W/2,330,t,58.8,60.7,GR);lay(c,'a week',110,W/2,480,t,59.9,60.7,-3);return f,c
def fin(t):
    cam=zc(t,(60.7,-94,23,30,24,-3),(63.0,-90,18.5,29.5,20,0),(65.4,-89,17.5,31,18,1));f=pm(cam);c=ctx(f);u=S(t,62.2,63.9);la=mix(29.2,8.0,u);red(c,cam,la,.44,True);states(c,cam,.35);front(c,cam,la,t)
    c.save();a,b=cam(-130,la)[:2],cam(-60,la)[:2];path(c,[a,b,(W+3000,-4000),(-3000,-4000)],True);c.clip();[(path(c,P(cam,q[::2] if len(q)>300 else q),True),rgb(c,GR,.30),c.fill()) for n in CA for q in GE[n] if len(P(cam,q))>7];c.restore()
    for i in range(5):x,y,_=cam(-104.5+6.3*i,la+1.3);plane(c,x+20*math.sin(t*2+i),y,math.pi/2,.85);drop(c,x,y+20,t,55,14,130,.55,i)
    glow(c,'Same plan',185,W/2,330,t,61.1,62.4,YL);x,y,_=cam(-80,8.6);dot(c,(x,y),pop(t,63.15,.25),None);glow(c,'Back to Panama',148,W/2,330,t,63.25,99,GR);return f,c
CUT=[5.4,7.08,9.95,11.1,14.5,16.95,19.72,23.55,24.98,28.35,32.45,36.2,38.35,41.75,46.75,48.05,50.7,56.0,60.7]
SCN=[A,A,war,war,wound,south,weak,make,make,eggs,push,push,why,why,why,brok,brok,brok,new,fin]
