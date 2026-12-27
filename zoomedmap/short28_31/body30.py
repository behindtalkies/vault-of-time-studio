exec(open('/home/claude/t3d.py').read())
AK=Lay('ak.png',140,74,60,60);CL=Lay('close.png',177,52.75,420,150);SE=P3(np.load('sZ.npy'),cv2.imread('sT.png'),1/19.5*1.9,np.load('sM.npy'),haze=(206,184,160),sky=((150,96,44),(206,184,160)));AM=P3(np.load('aZ.npy'),cv2.imread('aT.png'),1/9.7*1.6,np.load('aM.npy'),haze=(206,184,160),sky=((150,96,44),(206,184,160)))
ST=json.load(open('/home/claude/states.json'));ALA=[[(a+360 if a<0 else a,b) for a,b in q] for q in ST['02']];ME=max(ST['23'],key=len);BIG=[max(p,key=len) for k,p in ST.items() if k not in('15','72','60','66','69','78')]
P=lambda cam,L:[p for p in (cam(*p) for p in L) if 0<p[2]<12]
gp=lambda g,L:[p for p in (g(*p) for p in L) if p[2]>.02]
EA,WE=(255,130,40),(50,150,255)                        # orange = east, blue = west
W_,E_=(180.89,51.26),(179.62,51.95)
def gl(t,*k):v=K(t,*[(q[0],q[1],q[2],math.log(q[3])) for q in k]);return Globe(v[0],v[1],math.exp(v[2]))
def gfill(c,g,L,col,al,w=7,la=1.):
    Q=gp(g,L)
    if len(Q)>2 and al>0:path(c,Q,True);rgb(c,col,.45*al);c.fill();gline(c,Q,col,w,la*al,True)
def alaska(c,g,col,al,w=7):
    for q in ALA:
        if len(q)>4:gfill(c,g,q[::2] if len(q)>60 else q,col,al,w if len(q)>60 else w*.55)
def cross(c,x,y,r,q):
    if q<=.02:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((58,WH),(38,RE)):
        for s_ in(1,-1):path(c,[(x-r*q,y-s_*r*q),(x+r*q,y+s_*r*q)]);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke()
def A(t):
    g=gl(t,(0,-80,43,2000),(1.9,-73,44.5,2700),(3.0,-71,45,2900));f=g.draw(1.05);c=ctx(f)
    for q in BIG:
        L=gp(g,q[::2]+[q[-1]])
        if len(L)>2:path(c,L);c.set_line_width(2.4);rgb(c,WH,.4);c.stroke()
    gfill(c,g,ME,YL,S(t,.05,.5),9);x,y,_=g(-69.2,45.3);lay(c,'Maine',120,x,y+20,t,.9,3.0,-4);glow(c,'Easternmost?',160,W/2,360,t,.24,2.95,EA);cross(c,x,y,150,pop(t,2.05,.28));return f,c
def B(t):
    g=gl(t,(2.95,-80,48,1500),(3.75,-152,60,1250),(4.5,-155,60,1500));f=g.draw(1.1);c=ctx(f);alaska(c,g,YL,S(t,3.35,3.75),9);glow(c,'Alaska',190,W/2-90,360,t,3.42,4.45,YL);return f,c
def pm(cam,fog=.3):return paint(cam,[AK,CL],al=[1,lz(cam,230,480)],bg=(90,56,24),fog=fog)
def akout(c,cam,col,al,w=8):
    for q in ALA:
        L=P(cam,q)
        if len(L)>3 and al>0:
            path(c,L,True);rgb(c,col,.35*al);c.fill();gline(c,L,col,w if len(q)>60 else w*.6,al,True)
def arrow(c,x0,x1,y,col,u):
    if u<=.02:return
    x=mix(x0,x1,u);s_=1 if x1>x0 else -1;gline(c,[(x0,y),(x,y)],col,18);path(c,[(x-52*s_,y-52),(x+6*s_,y),(x-52*s_,y+52)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(34);rgb(c,col,1);c.stroke();c.set_line_width(16);rgb(c,WH,1);c.stroke()
def two(t):
    cam=zc(t,(4.45,204,61,27,30,-3),(9.15,203,61,31,22,3));f=pm(cam);c=ctx(f);akout(c,cam,YL,1);q=1-R(t,7.1,7.3)*0
    arrow(c,560,960,1290,EA,S(t,4.9,5.4));glow(c,'Farthest east',150,W/2,300,t,4.95,9.15,EA);arrow(c,520,120,1290,WE,S(t,6.2,6.7));glow(c,'Farthest west',150,W/2,460,t,6.24,9.15,WE);glow(c,'?',430,W/2,1130 if 0 else 1100,t,7.4,9.15,YL);return f,c
CH=[(205.5,57.6),(201.5,55.3),(196.2,54.6),(193.4,53.9),(191.7,53.2),(188.5,52.6),(185.8,52.2),(183.4,51.85),(182.0,51.8),(179.1,51.5),(177.5,51.95),(175.9,52.35),(173.6,52.45),(172.7,52.9)]
def chain(t):
    cam=zc(t,(9.1,207,57.5,48,42,-10),(10.5,199,55.0,62,46,-8),(12.7,184,52.6,56,44,4),(14.1,174.5,54.0,44,42,8));f=pm(cam,.5);c=ctx(f);akout(c,cam,YL,1-.35*R(t,9.6,10.4),7);u=S(t,9.5,12.9);L=part(P(cam,CH),u);gline(c,L,YL,12)
    if L:x,y=L[-1][:2];c.new_path();c.arc(x,y,20,0,7);rgb(c,WH,1);c.fill()
    glow(c,'1,000+ miles',170,W/2,350,t,11.3,14.05,YL);x,y,_=cam(161.5,56.5);lay(c,'Russia',130,clip(x+60,240,800),clip(y,620,1200),t,13.15,14.05,-4);return f,c
def merid(c,g,lo,col,w,al=1,u=1,a=-84,b=84):gline(c,part(gp(g,[(lo,la) for la in np.linspace(b,a,60)]),u),col,w,al)
def london(t):
    g=gl(t,(14.05,176,35,520),(15.4,120,25,430),(17.0,8,28,440),(18.3,1,36,560),(19.5,0,44,640));f=g.draw(1.12);c=ctx(f);merid(c,g,0,YL,10,1,S(t,16.9,17.6));glow(c,'0°',260,W/2,380,t,17.42,19.5,YL,0);x,y,_=g(0,51.5);q=pop(t,18.5,.3)
    if q>.02 and _>0:c.new_path();c.arc(x,y,44*q,0,7);c.set_line_width(9);rgb(c,RE,1);c.stroke();c.new_path();c.arc(x,y,15*q,0,7);rgb(c,WH,1);c.fill();lay(c,'London',112,x+262,y+10,t,18.55,19.5,-4)
    return f,c
def half(t):
    g=gl(t,(19.45,0,48,600),(20.5,0,86,480),(23.0,0,87,500),(23.85,0,87,520));f=g.draw(1.12);c=ctx(f);u=S(t,20.0,22.3)
    for s_,col in((1,EA),(-1,WE)):
        n=max(2,int(90*u));lon=np.linspace(0,180*u,n);top=[(s_*l,84) for l in lon[::-1]];bot=[(s_*l,8) for l in lon];Q=[p[:2] for p in (g(*q) for q in bot+top)]
        path(c,Q,True);rgb(c,col,.42);c.fill();A_=[g(s_*l,30) for l in lon];gline(c,A_,col,13);x,y=A_[-1][:2];c.new_path();c.arc(x,y,24,0,7);rgb(c,WH,1);c.fill()
    merid(c,g,0,YL,9,1,1,5,88);merid(c,g,180,RE,14,1,S(t,22.1,22.7),5,88);lay(c,'East',120,W/2+280,H*.47+30,t,20.7,23.85,0);lay(c,'West',120,W/2-280,H*.47+30,t,20.85,23.85,0);glow(c,'They meet',180,W/2,330,t,22.16,23.8,RE);lay(c,'0°',96,W/2+90,H*.47+585,t,19.6,23.85,0);return f,c
def sides(t):
    g=gl(t,(23.8,-150,30,620),(25.4,-172,34,600),(28.35,-181,38,640));f=g.draw(1.1);c=ctx(f)
    for a,b,col,al in((180,270,WE,.40*S(t,24.0,24.6)),(90,180,EA,.42*S(t,26.1,26.8))):
        Q=[p for p in (g(lo,la) for lo,la in [(a,l) for l in np.linspace(-80,88,40)]+[(b,l) for l in np.linspace(88,-80,40)])]
        # clip to the visible half: walk the edge line, then the rim of the globe
        E=[p for p in (g(180,l) for l in np.linspace(-88,89,80)) if p[2]>0];c.save();c.new_path();c.arc(W/2,g.Y,g.R,0,7);c.clip();s_=1 if col==WE else -1;path(c,E+[(E[-1][0]+s_*1400,E[-1][1]-300),(E[-1][0]+s_*1400,1900),(E[0][0]+s_*100,1900)],True);rgb(c,col,al);c.fill();c.restore()
    merid(c,g,180,RE,14);lay(c,'West',150,W/2+290,g.Y+40,t,24.9,28.35,-4);lay(c,'East',150,W/2-290,g.Y+40,t,27.3,28.35,-4);return f,c
def cut(t):
    cam=zc(t,(28.3,190,56,30,34,0),(29.8,180.4,52.3,92,34,0),(31.3,180.2,51.9,150,38,-3));f=pm(cam,.4);c=ctx(f);akout(c,cam,YL,1,7);gline(c,part(P(cam,[(180,y) for y in np.linspace(66,46,30)]),S(t,28.5,29.4)),RE,14);glow(c,'Right through Alaska',118,W/2,350,t,29.44,31.3,RE);return f,c
def isle(g,t,*k):v=K(t,*k);q=g.view(*v);f=q.draw(t,hz=(750,1500));return q,f,ctx(f)
def amat(t):
    q,f,c=isle(AM,t,(31.25,560,1660,330,760,900,1150,470),(34.25,980,1560,300,790,900,1200,470));glow(c,'Farthest west',160,W/2,330,t,32.45,34.2,WE);lay(c,'Amatignak',96,W/2,480,t,31.7,34.2,-4);return f,c
def semi(t):
    q,f,c=isle(SE,t,(34.2,560,1690,330,950,810,1150,470),(36.6,960,1640,300,950,810,1250,450),(39.35,1420,1420,280,950,800,1350,430));glow(c,'Farthest east',160,W/2,330,t,35.1,36.7,EA);lay(c,'Semisopochnoi',96,W/2,480,t,34.7,36.7,-4)
    pk=max(((x,y) for x in range(850,1100,6) for y in range(500,800,6)),key=lambda p:SE.H(*p)) if not PK else PK[0];PK[:]=[pk];p=q(*pk)
    if t>36.7 and p:
        for k in range(14):
            a=((t-36.7)*.35+k/14)%1;r=20+110*a;x=p[0]+150*a*a+14*math.sin(k*2+t);y=p[1]-20-330*a;s_=R(t,36.7,37.2)*(1-a)**1.1*min(1,a*8);gr=C.RadialGradient(x,y,0,x,y,r);gr.add_color_stop_rgba(0,.93,.93,.94,.55*s_);gr.add_color_stop_rgba(1,.93,.93,.94,0);c.set_source(gr);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
    glow(c,'Volcano',190,W/2,330,t,36.88,37.9,OG);glow(c,'0 people',190,W/2,330,t,38.0,39.35,YL);return f,c
PK=[]
SL=[(180,75),(180,65.5),(180,60),(180,53.5),(180,51),(180,48),(180,30)];BL_=[(180,75),(191,66.2),(191,65.0),(170.2,53.3),(170.0,51.5),(180,47.6),(180,30)]
def dense(L,n=14):return [(mix(a[0],b[0],k/n),mix(a[1],b[1],k/n)) for a,b in zip(L,L[1:]) for k in range(n)]+[L[-1]]
def day(t):
    cam=zc(t,(39.3,182,54,34,18,0),(41.6,182,54,37,16,0),(44.6,182,55,33,14,0),(48.5,183,56,31,14,0));f=pm(cam,.15);c=ctx(f);u=S(t,45.3,46.9);DL=dense([(mix(a[0],b[0],u),mix(a[1],b[1],u)) for a,b in zip(SL,BL_)]);akout(c,cam,YL,1,6);D=P(cam,DL)
    for col,s_ in((EA,-1),(WE,1)):path(c,D+[(W/2+s_*1500,D[-1][1]),(W/2+s_*1500,D[0][1])],True);rgb(c,col,.30*S(t,40.6,41.4));c.fill()
    gline(c,D,RE,15);al=1-R(t,44.9,45.3)
    glow(c,'If the date changed here',104,W/2,330,t,39.5,41.7,RE);glow(c,'Split in two',165,W/2,330,t,42.0,44.6,RE);lay(c,'Tuesday',100,255,1330,t,42.9,48.45,-4);lay(c,'Monday',100,820,1330,t,43.1,48.45,-4);glow(c,'It bends',185,W/2,330,t,45.2,46.7,YL);glow(c,'One state, one day',125,W/2,330,t,46.85,48.45,YL);return f,c
def fin(t):
    if t<53.2:
        cam=zc(t,(48.45,181,52.2,170,34,-4),(50.0,180.26,51.62,560,30,0),(53.3,180.26,51.62,610,20,3));f=pm(cam,.2);c=ctx(f);gline(c,P(cam,[(180,y) for y in np.linspace(56,48,20)]),RE,8,.8);a,b=cam(*E_),cam(*W_)
        for (x,y,_),col,a_ in((a,EA,49.7),(b,WE,50.7)):
            q=pop(t,a_,.3)
            if q>.02:c.new_path();c.arc(x,y,(112 if col==EA else 62)*q,0,7);c.set_line_width(10);rgb(c,col,1);c.stroke()
        lay(c,'Farthest east',86,max(330,a[0]),a[1]-150,t,49.7,99,-4);lay(c,'Farthest west',86,min(745,b[0]),b[1]+145,t,50.7,99,-4)
        d=math.hypot(b[0]-a[0],b[1]-a[1]);ux,uy=(b[0]-a[0])/d,(b[1]-a[1])/d;gline(c,part([(a[0]+ux*125,a[1]+uy*125),(b[0]-ux*76,b[1]-uy*76)],S(t,51.4,52.0)),WH,10);glow(c,'Under 70 miles',150,W/2,250,t,51.6,53.2,YL);return f,c
    cam=zc(t,(53.2,201,52.5,21,14,0),(55.4,202.0,53.5,22.5,10,0));f=pm(cam);c=ctx(f);akout(c,cam,YL,1,9);x,y,_=cam(*W_);q=pop(t,53.25,.3)
    for lo,col in((E_,EA),(W_,WE)):x,y,_=cam(*lo);c.new_path();c.arc(x+(-14 if col==EA else 14),y,17*max(.01,q),0,7);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke()
    glow(c,'Both in Alaska',160,W/2,1330,t,53.5,99,YL);return f,c
CUT=[2.95,4.42,9.1,14.02,19.45,23.78,28.32,31.27,34.2,39.35,48.45,53.2]
SCN=[A,B,two,chain,london,half,sides,cut,amat,semi,day,fin,fin]
