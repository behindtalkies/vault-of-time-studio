WO=Lay('world.png',95,83.5,14,0);NO=Lay('north.png',125,79,32,120);RU=json.load(open('rus.json'));AIR=(210.01,61.175)
def lay4(img,lo,la,res):
    a=cv2.imread(img);h,w=a.shape[:2];S=6378137.*math.pi/180/res;return Lay(a,lo-w/2/S,math.degrees(2*math.atan(math.exp(math.radians(my(la)+h/2/S)))-math.pi/2),S,60)
AN=lay4('anc.png',*AIR,8);NY,TK,AK_=(286.22,40.64),(139.78,35.55),(210.0,61.17)
def gc(a,b,n=90):
    p=math.pi/180;v=lambda q:np.array([math.cos(q[1]*p)*math.cos(q[0]*p),math.cos(q[1]*p)*math.sin(q[0]*p),math.sin(q[1]*p)]);A_,B_=v(a),v(b);w=math.acos(A_@B_);o=[]
    for f in np.linspace(0,1,n):c=(math.sin((1-f)*w)*A_+math.sin(f*w)*B_)/math.sin(w);o.append((math.degrees(math.atan2(c[1],c[0]))%360,math.degrees(math.asin(c[2]))))
    return o
GC=gc(NY,TK);im=lambda y:math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2);RH=[(mix(NY[0],TK[0],u),im(mix(my(NY[1]),my(TK[1]),u))) for u in np.linspace(0,1,90)]
NEW=gc(NY,(212,59.5),40)+gc((212,59.5),(188,52.5),14)[1:]+gc((188,52.5),(165,47.0),14)[1:]+gc((165,47.0),(150,41.0),10)[1:]+gc((150,41.0),TK,8)[1:]
for _ in range(14):NEW=[NEW[0]]+[((a[0]+2*b[0]+c[0])/4,(a[1]+2*b[1]+c[1])/4) for a,b,c in zip(NEW,NEW[1:],NEW[2:])]+[NEW[-1]]
P=lambda cam,L:[p for p in (cam(*p) for p in L) if 0<p[2]<12]
gp=lambda g,L:[p for p in (g(*p) for p in L) if p[2]>.02]
def pm(cam,fog=0):return paint(cam,[WO,NO],al=[1,lz(cam,9,14)],bg=(90,56,24),fog=fog)
def plane(c,x,y,a,q,col=(250,250,250)):                # airliner from above, nose toward angle a
    if q<=.02:return
    def body():
        c.new_path();c.move_to(74,0);c.curve_to(70,-8,54,-9,40,-9);c.line_to(16,-9);c.line_to(-22,-78);c.line_to(-38,-78);c.line_to(-14,-9);c.line_to(-52,-7);c.line_to(-68,-29);c.line_to(-79,-29);c.line_to(-70,0);c.line_to(-79,29);c.line_to(-68,29);c.line_to(-52,7);c.line_to(-14,9);c.line_to(-38,78);c.line_to(-22,78);c.line_to(16,9);c.line_to(40,9);c.curve_to(54,9,70,8,74,0);c.close_path()
    c.save();c.translate(x+16*q,y+24*q);c.rotate(a);c.scale(q,q);body();rgb(c,(0,0,0),.35);c.fill();c.restore();c.save();c.translate(x,y);c.rotate(a);c.scale(q,q);body();rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,(36,52,84),1);c.stroke();[(c.rectangle(14+k*0,s_*30-5,18,10),rgb(c,(36,52,84),1),c.fill()) for k in(0,) for s_ in(-1,1)];c.restore()
def fly(c,L,q,col=(250,250,250)):
    if len(L)>1:(x0,y0),(x1,y1)=L[-2][:2],L[-1][:2];plane(c,x1,y1,math.atan2(y1-y0,x1-x0),q,col)
def dot(c,p,q,s_,dx=0,dy=-70,z=84):
    if q>.02 and (len(p)<3 or p[2]>.02) and -30<p[0]<W+30:
        x,y=p[:2];c.new_path();c.arc(x,y,20*q,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(x,y,12*q,0,7);rgb(c,RE,1);c.fill();su,w,h=text(s_,z,WH,XB)[:3];c.set_source_surface(su,clip(x+dx-w/2,30,W-30-w),y+dy-h/2);c.paint_with_alpha(min(1,q))
def A(t):
    cam=zc(t,(0,274,49,17,26,-4),(2.3,262,56,15,24,0),(5.1,224,60,15.5,26,4));f=pm(cam);c=ctx(f);u=.015+S(t,-.6,4.7)*.505;L=part(P(cam,GC),u);gline(c,L,OG,12);dot(c,cam(*NY),1,'New York',-40,80);fly(c,L,1.5);glow(c,'New York to Tokyo',118,W/2,340,t,.75,2.55,OG);glow(c,'Alaska?',190,W/2,340,t,4.1,5.1,OG);return f,c
def flat(t):
    cam=zc(t,(5.1,213,31,6.75,0,0),(11.75,213,31.5,6.95,0,0));f=pm(cam);c=ctx(f);gline(c,part(P(cam,GC),S(t,5.3,6.6)),OG,12);u=S(t,8.05,9.6);gline(c,part(P(cam,RH),u),BL,12);dot(c,cam(*NY),1,'New York',-30,76,66);dot(c,cam(*TK),1,'Tokyo',30,76,66);fly(c,part(P(cam,GC),.55),1.0)
    glow(c,'Huge detour?',150,W/2,330,t,6.7,8.0,OG);fly(c,part(P(cam,RH),clip((t-9.0)/3.4,.02,.98)),1.0) if t>9.0 else 0;glow(c,'Straight line',135,W/2,cam(213,37.8)[1]+235,t,8.35,11.75,BL,-2);return f,c
def G_(t,*k):v=K(t,*[(q[0],q[1],q[2],math.log(q[3])) for q in k]);return Globe(v[0],v[1],math.exp(v[2]))
def grid(c,g,al=.22,w=2.2):
    for lo in range(0,360,15):
        Q=gp(g,[(lo,la) for la in range(-75,91,5)])
        if len(Q)>1:path(c,Q);c.set_line_width(w);rgb(c,WH,al);c.stroke()
    for la in range(-60,90,15):
        Q=[g(lo,la) for lo in range(int(math.degrees(g.lo))-90,int(math.degrees(g.lo))+91,5)];Q=[p for p in Q if p[2]>.02]
        if len(Q)>1:path(c,Q);c.set_line_width(w);rgb(c,WH,al);c.stroke()
def ball(t):
    if t<14.7:g=G_(t,(11.75,200,18,470),(13.2,215,28,560),(14.7,232,34,570));f=g.draw(1.14);c=ctx(f);grid(c,g,.35);glow(c,'The map lies',165,W/2,330,t,12.35,14.7,RE);return f,c
    cam=zc(t,(14.7,214,28,6.7,0,0),(17.05,214,31,6.9,0,0));f=pm(cam);f=np.ascontiguousarray(cv2.convertScaleAbs(f,alpha=.80));f[...,3]=255;c=ctx(f)
    for i,la in enumerate((0,25,45,60,70)):
        for lo in(160,190,220,250,272):
            x,y,_=cam(lo,la);k=mix(1,1/math.cos(math.radians(la)),S(t,15.35,16.3));q=pop(t,14.75+.05*i,.25);c.new_path();c.arc(x,y,max(.01,28*k*q),0,7);rgb(c,OG,.45);c.fill_preserve();c.set_line_width(6);rgb(c,WH,.95);c.stroke()
    glow(c,'Stretched',175,W/2,1330,t,15.68,17.05,OG);return f,c
def both(t):
    g=G_(t,(17.05,232,12,560),(18.6,214,34,610),(20.2,212,54,690),(25.0,208,57,720));f=g.draw(1.14);c=ctx(f);grid(c,g,.16);m=S(t,21.6,22.1);gline(c,part(gp(g,GC),S(t,17.6,18.7)),OG,14-5*m,1-.62*m);gline(c,part(gp(g,RH),S(t,17.5,18.6)),BL,12+(6+3*math.sin(t*9))*m);dot(c,g(*NY),1,'New York',-30,84,72);dot(c,g(*TK),1,'Tokyo',40,84,72)
    if 19.6<t<21.65:fly(c,part(gp(g,GC),S(t,19.4,21.9)*.94+.03),1.25)
    if t>21.75:fly(c,part(gp(g,RH),clip((t-21.75)/4.0,0,1)*.9+.03),1.25)
    glow(c,'The short way',165,W/2,330,t,20.6,22.2,OG);glow(c,'1,200 miles longer',118,W/2,max(q[1] for q in gp(g,RH))+150,t,23.05,25.0,BL,-2);return f,c
def gauge(c,x,y,u,q=1):                                # fuel gauge
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.arc(0,0,150,math.pi,0);c.line_to(150,36);c.line_to(-150,36);c.close_path();rgb(c,(18,26,42),.94);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke()
    for a,b,col in((0,.25,RE),(.25,.6,YL),(.6,1,GR)):c.new_path();c.arc(0,0,112,math.pi*(1+a)+.03,math.pi*(1+b)-.03);c.set_line_width(24);rgb(c,col,1);c.stroke()
    a=math.pi*(1+u);path(c,[(0,0),(92*math.cos(a),92*math.sin(a))]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(12);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,0,17,0,7);c.fill()
    for s_,z in(('E',-118),('F',118)):su,w,h=text(s_,44,WH,XB)[:3];c.set_source_surface(su,z-w/2,6-h/2);c.paint()
    c.restore()
def old(t):
    if t<28.75:
        g=G_(t,(25.0,240,54,700),(28.75,222,60,820));f=g.draw(1.12);f=np.ascontiguousarray(f);c=ctx(f);L=gp(g,GC);dash(c,L,7,.8);u=S(t,25.2,28.5)*.50+.04;gline(c,part(L,u),OG,13);dot(c,g(*NY),1,'New York',-30,84,72);dot(c,g(*TK),1,'Tokyo',60,84,72);fly(c,part(L,u),1.35);gauge(c,W/2,1400,1-.88*S(t,25.4,28.4),pop(t,25.3,.3));glow(c,'Not enough fuel',145,W/2,330,t,26.95,28.75,RE);return f,c
    z=K(t,(28.75,0,0),(32.5,1,0))[0];cam=zc(t,(28.75,AIR[0]+.012,AIR[1]-.0045,15500,22,4),(32.5,AIR[0]-.002,AIR[1]-.0035,17000,20,-3));f=paint(cam,[NO,AN]);c=ctx(f)
    rl=61.1745-.0  # east-west runway
    a,b=cam(AIR[0]+.048,61.1706),cam(AIR[0]-.012,61.1706);u=S(t,28.8,30.5);x,y=mix(a[0],b[0],u),mix(a[1],b[1],u);e=S(t,31.65,32.6)**1.5;d=cam(AIR[0]-.055,61.1706);x,y=mix(x,d[0],e),mix(y,d[1],e)-120*e;plane(c,x,y,math.pi+math.atan2(b[1]-a[1],-(b[0]-a[0]))*-1,1.55+.35*(1-u)+.7*e)
    lay(c,'Anchorage',118,W/2,520,t,29.7,32.5,-4);gauge(c,W/2,1370,.12+.86*S(t,30.7,31.6),pop(t,30.4,.3));glow(c,'Fill up',185,W/2,330,t,30.9,32.5,OG);return f,c
HUB=[((139.8,35.6),0),((126.4,37.5),.12),((121.8,31.1),.24),((113.9,22.3),.36),((272.1,42.0),.06),((274.3,38.2),.18),((270,35.0),.30),((241.6,34.0),.42),((279.7,25.8),.5)]
def cargo(t):
    g=G_(t,(32.5,205,50,640),(34.8,206,54,680),(37.0,208,57,740));f=g.draw(1.12);c=ctx(f)
    if t<34.85:gline(c,part(gp(g,GC),S(t,32.7,34.0)),OG,14);dot(c,g(*NY),1,'New York',-30,84,72);dot(c,g(*TK),1,'Tokyo',40,84,72);fly(c,part(gp(g,GC),.02+.96*S(t,32.7,34.8)),1.3);glow(c,'Nonstop',185,W/2,330,t,33.85,34.85,OG);return f,c
    for p,a in HUB:
        L=gp(g,gc(p,AK_,40));u=S(t,34.9+a,35.9+a)
        if len(L)>2:gline(c,part(L,u),YL,7,.9);fly(c,part(L,min(.93,u)),.72) if u>.03 else 0
    dot(c,g(*AK_),pop(t,34.95,.3),'Anchorage',0,-92,92);glow(c,'Cargo planes',155,W/2,330,t,35.05,37.0,YL);return f,c
def room(t):                                           # side view: less fuel, more boxes
    f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([214,140,62])*(1-y)+np.float32([246,214,176])*y)[:,None,:].reshape(H,1,3);f[...,3]=255;c=ctx(f);r=np.random.default_rng(5)
    for i in range(9):
        x=(r.random()*1500-(t-37)*(90+20*i))%1500-200;yy=560+i*130;c.push_group();[(c.new_path(),c.arc(x+dx,yy+dy,rr,0,7),rgb(c,(250,252,255),1),c.fill()) for dx,dy,rr in((-62,14,34),(0,0,50),(60,-24,66),(130,-4,54),(188,16,34))];c.rectangle(x-62,yy+14,250,36);c.fill();c.pop_group_to_source();c.paint_with_alpha(.78)
    b=8*math.sin(t*2.1);c.save();c.translate(W/2-10,930+b)
    c.new_path();c.move_to(-420,-60);c.line_to(-505,-300);c.line_to(-410,-300);c.line_to(-290,-110);c.close_path();rgb(c,(44,92,170),1);c.fill_preserve();c.set_line_width(8);rgb(c,(24,40,70),1);c.stroke()
    def hull():c.new_path();c.move_to(-470,-70);c.curve_to(-420,-122,-360,-130,-300,-130);c.line_to(330,-130);c.curve_to(420,-128,490,-60,500,0);c.curve_to(496,60,420,112,330,116);c.line_to(-180,116);c.curve_to(-300,110,-410,40,-470,-70);c.close_path()
    hull();rgb(c,(246,248,252),1);c.fill_preserve();c.set_line_width(9);rgb(c,(24,40,70),1);c.stroke();c.save();hull();c.clip();c.rectangle(-300,-96,620,150);rgb(c,(52,64,86),1);c.fill();n=int(round(3+11*S(t,38.0,39.2)))
    for k in range(n):
        col,row=k%7,k//7;x=-290+col*88;yy=54-(row+1)*72;q=1 if k<3 else pop(t,38.0+(k-3)*.10,.2)
        if q>.02:c.rectangle(x+40-40*q,yy+36-34*q,78*q,66*q);rgb(c,((214,160,92),(196,138,74))[k%2],1);c.fill_preserve();c.set_line_width(5);rgb(c,(110,70,34),1);c.stroke();path(c,[(x+38,yy+4),(x+38,yy+66)]);c.set_line_width(9);rgb(c,(238,206,150),1);c.stroke()
    c.restore();path(c,[(392,-52),(438,-52),(464,-14),(392,-14)],True);rgb(c,(40,70,120),1);c.fill();fu=1-.62*S(t,37.15,37.9)
    path(c,[(40,84),(170,84),(-70,250),(-150,250)],True);rgb(c,(206,214,226),1);c.fill_preserve();c.set_line_width(8);rgb(c,(24,40,70),1);c.stroke();c.rectangle(-40,150,150,66);rgb(c,(44,92,170),1);c.fill();c.restore()
    c.rectangle(190,1330,700,96);rgb(c,(18,26,42),.92);c.fill();c.rectangle(202,1342,676*fu,72);rgb(c,GR if fu>.6 else OG,1);c.fill();su,w,h=text('Fuel',64,WH,XB)[:3];c.set_source_surface(su,W/2-w/2,1378-h/2);c.paint()
    glow(c,'Less fuel',175,W/2,360,t,37.1,38.25,OG);glow(c,'More boxes',175,W/2,360,t,38.3,39.65,OG);return f,c
def city(t):
    cam=zc(t,(39.65,AIR[0]-.004,AIR[1]+.002,27000,14,17),(42,AIR[0]+.002,AIR[1]-.002,21500,16,9),(44.45,AIR[0]+.004,AIR[1]-.003,17500,20,-2));f=paint(cam,[NO,AN]);c=ctx(f)
    for i in range(3):
        a,b=cam(AIR[0]+.030+.026*i,61.1706),cam(AIR[0]-.05,61.1706);u=(t-39.65)/4.75*.85;x,y=mix(a[0],b[0],u),mix(a[1],b[1],u);plane(c,x,y,math.atan2(b[1]-a[1],b[0]-a[0]),1.15,((250,250,250),(255,214,96),(170,214,255))[i])
    lay(c,'Anchorage',112,W/2,520,t,39.8,44.4,-4);glow(c,'300,000 people',140,W/2,340,t,40.7,42.2,YL);glow(c,'Cargo giant',165,W/2,340,t,42.3,44.4,OG);return f,c
RP=[i for i,p in enumerate(GC) if p[0]<190.5][0]
def russia(c,g,al):
    c.new_path();n=0
    for q in RU:
        L=gp(g,q[::2])
        if len(L)>3:c.move_to(*L[0][:2]);[c.line_to(*p[:2]) for p in L[1:]];c.close_path();n=1
    if n:c.save();rgb(c,RE,.42*al);c.fill();c.restore()
def rus(t):
    g=G_(t,(44.4,212,57,720),(46.8,196,60,800),(49.4,176,59,960),(53.3,172,57,1000));f=g.draw(1.12);c=ctx(f);russia(c,g,S(t,48.3,48.8));u=S(t,46.0,48.7);gline(c,part(gp(g,GC),.42+.58*u),OG,14)
    if t<49.5:fly(c,part(gp(g,GC),.42+.50*u),1.4)
    x,y,_=g(140,70);lay(c,'Russia',150,clip(x,290,760),y-95,t,48.6,53.3,-4);p=g(*TK);dot(c,p,1,'Tokyo',60,84,72) if p[2]>0 else 0
    if t>52.0:p=g(*GC[RP+9]);cross(c,p[0],p[1],110,pop(t,52.05,.25))
    glow(c,'Keeps going',165,W/2,330,t,47.3,48.55,OG);year(c,'2022',430,t,49.7,51.45);glow(c,'No U.S. airlines',140,W/2,330,t,51.5,53.3,RE);return f,c
def scr(t,k):                                          # the seat screen: the same flat map with the real route
    cam=Cam(213,31,6.85,0,0,yc=.47);f=pm(cam);c=ctx(f);L=P(cam,NEW);gline(c,L,OG,15);dot(c,cam(*NY),1,'New York',-60,78,66);dot(c,cam(*TK),1,'Tokyo',50,78,66);fly(c,part(L,.10+.7*k),1.5);c._s.flush();return f
class cam_wrap:
    def __init__(s,c):s.c=c
    def __call__(s,lo,la):return s.c(lo%360,la)
def seat(t):
    if t<55.55:
        g=G_(t,(53.3,186,57,860),(55.55,196,56,760));f=g.draw(1.12);c=ctx(f);russia(c,g,1);dash(c,gp(g,GC),7,.55);gline(c,part(gp(g,NEW),S(t,53.4,54.7)),GR,14);fly(c,part(gp(g,NEW),.03+.9*S(t,53.4,55.5)),1.3);x,y,_=g(158,65);lay(c,'Russia',140,clip(x,280,760),y,t,53.3,55.55,-4);p=g(*TK);dot(c,p,1,'Tokyo',60,84,72) if p[2]>0 else 0;glow(c,'Around it',175,W/2,330,t,53.75,55.55,GR);return f,c
    k=S(t,55.55,60.2);m=scr(t,k);z=S(t,57.9,58.9);f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None,None];f[...,:3]=(np.float32([92,70,52])*(1-y)+np.float32([48,36,28])*y);f[...,3]=255;c=ctx(f)
    a=mix(.62,1.0,z);w,h=W*mix(.80,1,z),H*mix(.50,1,z);x0,y0=W/2-w/2,mix(520,0,z)
    if z<1:
        def rr(x,y,w,h,r):c.new_path();c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.arc(x+w-r,y+r,r,1.5*math.pi,0);c.arc(x+w-r,y+h-r,r,0,.5*math.pi);c.arc(x+r,y+h-r,r,.5*math.pi,math.pi);c.close_path()
        e=1-z;rr(-20,150-400*z,W+40,1900+600*z,150);rgb(c,(58,78,120),1);c.fill();rr(60,240-400*z,W-120,1500+800*z,90);rgb(c,(74,98,146),1);c.fill();rr(110,1580+500*z,W-220,240,40);rgb(c,(48,66,104),1);c.fill();rr(x0-34,y0-34,w+68,h+68,44);rgb(c,(16,18,24),1);c.fill()
    c._s.flush();sc=max(w/W,h/H);M=np.float32([[sc,0,x0+w/2-sc*W/2],[0,sc,y0+h/2-sc*H*.42*(1-z)-sc*H/2*z]]);q=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_AREA if sc<.9 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);X0,X1,Y0,Y1=int(max(0,x0)),int(min(W,x0+w)),int(max(0,y0)),int(min(H,y0+h));f[Y0:Y1,X0:X1]=q[Y0:Y1,X0:X1];f[...,3]=255;c=ctx(f)
    glow(c,'Not a detour',160,W/2,330,t,57.4,58.65,OG);glow(c,'The shortcut',165,W/2,330,t,58.72,99,GR);return f,c
CUT=[5.05,11.7,17.02,24.98,28.75,32.55,37.0,39.7,44.42,53.3,55.55]
SCN=[A,flat,ball,both,old,old,cargo,room,city,rus,seat,seat]
