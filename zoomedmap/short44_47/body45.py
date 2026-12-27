exec(open('/home/claude/lib44.py').read());exec(open('/home/claude/v39/plane.py').read())
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150);NW=zlay('/home/claude/v45/nw.png',-122.0,47.6,7,120)
match(NW,DAY,uu([sg(k) for k in('WA','OR','ID','MT','CA','NV','UT','C_BC','C_AB')]),.8);D11=zlay('/home/claude/v41/dc11w.png',-77.041,38.893,11,150);D10=zlay('/home/claude/v37/dc.png',-77.03,38.9,10,150)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,DAY,NW],al=[1,lz(cam,12,18),lz(cam,16,26),lz(cam,70,100)],bg=(112,66,24),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
WAc,COc,BCc=(60,160,255),(255,150,40),(255,70,90);DC_,SE=(-77.04,38.9),(-122.33,47.6)
_div=Pg([(-125.5,42),(-109.0,42),(-109.2,42.7),(-109.8,43.5),(-110.7,44.2),(-111.1,44.5),(-112,44.5),(-113.4,44.9),(-113.6,45.6),(-112.4,46.4),(-112.8,47.5),(-113.8,48.7),(-114.07,49.0),(-125.5,49.0)])
_all=uu([sg(k).buffer(.01) for k in('WA','OR','ID','MT','WY')]);OT_=_all.intersection(_div);NT_=uu([OT_.intersection(bx(-120,46,-105,49.1)),sg('WA').buffer(.005)]);rO,rN,rW,rBC=rings(OT_,.003),rings(NT_,.003),rings(sg('WA'),.003),[]
_b58=sg('C_BC').intersection(Pg([(-133.6,54.6),(-130.3,54.8),(-130.0,55.3),(-129.1,56.0),(-128.2,56.7),(-127.0,57.5),(-125.3,56.7),(-123.8,56.0),(-122.7,55.6),(-121.2,54.6),(-119.9,53.6),(-117,52.6),(-113.5,50),(-113.5,48.9),(-123.35,48.95),(-123.6,49.3),(-124.9,50.0),(-126.2,50.55),(-128.6,51.1),(-133.6,51.5)]))   # British Columbia of 1858: mainland only, north to the Nass and Finlay rivers
rBC=rings(_b58,.01)
CO_=[M for L in river_('Columbia','ne_10m_rivers_lake_centerlines') for M in [[p for p in L if p[1]>45.4 and not(p[1]<46.9 and p[0]>-118.9)]] if len(M)>1];RV=[(-124.05,46.25),(-123.75,46.22),(-123.4,46.2),(-123.15,46.15),(-122.9,46.08),(-122.8,45.85),(-122.75,45.65),(-122.4,45.57),(-122.1,45.6),(-121.7,45.7),(-121.2,45.61),(-120.7,45.72),(-120.2,45.77),(-119.6,45.92),(-119.3,45.93),(-119.0,46.0)][::-1]
def pin(c,x,y,q,col,s_=None,z=84,dy=-150,dx=0):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.35);c.new_path();c.arc(10,8,30,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();c.new_path();c.arc(0,-78,40,math.pi*.86,math.pi*2.14);c.line_to(0,0);c.close_path();rgb(c,col,1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,-78,15,0,7);rgb(c,WH,1);c.fill();c.restore()
    if s_:su,w,h=text(s_,z,WH,XB)[:3];c.set_source_surface(su,clip(x+dx-w/2,24,W-24-w),y+dy-h/2);c.paint_with_alpha(min(1,q))
def usl(c,cam,al=.6):states(c,cam,al,2.6)
def arc_(cam,a,b,up,n=50):A_,B_=cam(*a),cam(*b);return [(mix(A_[0],B_[0],k/n),mix(A_[1],B_[1],k/n)-up*math.sin(k/n*math.pi)) for k in range(n+1)]
def A(t):
    cam=zc(t,(0,-91,40.5,24,24,-4),(2.4,-94,41.5,20,18,0),(4.4,-99.5,42.3,17.4,14,1),(6.51,-99.5,42.3,18,12,0));f=pm(cam);c=ctx(f);usl(c,cam);area(c,cam,rW,WAc,.6*S(t,3.3,3.8),7*S(t,3.3,3.8)+.01,S(t,3.3,3.8))
    if t>4.7:dash(c,part(arc_(cam,DC_,SE,330),S(t,4.75,5.7)),11)
    x,y,_=cam(*DC_);pin(c,x,y,1.25*pop(t,1.9,.3),RE,'Washington DC',80,66);x,y,_=cam(-120.6,47.4);pin(c,x,y,1.25*pop(t,3.75,.3),RE,'Washington',84,66)
    glow(c,'Two Washingtons',135,W/2,330,t,.5,3.0,YL);glow(c,'Makes no sense',140,W/2,330,t,5.0,6.51,RE);return f,c
SAL,OLY=(-123.03,44.94),(-122.9,47.04)
def B(t):
    cam=zc(t,(6.51,-117.5,45.6,50,30,-4),(9.6,-118.8,45.7,78,24,0),(12.4,-121.6,46.0,165,24,2),(14.39,-121.7,46.0,175,22,0));f=pm(cam);c=ctx(f);usl(c,cam,.35);area(c,cam,rO,COc,.42*(1-.55*S(t,11.5,12.4)),8)
    k=S(t,13.2,13.9);stream(c,P(cam,RV),t,(40,210,255),17,1,k,220,0) if k>.03 else 0
    for i,(dx,dy) in enumerate(((-.35,.15),(.0,0),(.35,.12),(.18,-.2))):x,y,_=cam(OLY[0]+dx,OLY[1]+dy);person(c,x,y+40,(.42 if t<11 else .42+.16*S(t,11,12.4))*pop(t,8.4+.1*i,.3),((230,90,70),(240,170,50),(70,160,100),(60,130,220))[i],(40,28,24),0,i%2)
    dot(c,cam(*SAL),pop(t,11.4,.3),'Salem',60,92,92,RE);year(c,'1852',430,t,6.65,8.5);x,y,_=cam(-119.5,44.2);lay(c,'Oregon Territory',108 if t<11 else 88,clip(x,460,640),y+(0 if t<11 else 60),t,9.9,14.4,-3);glow(c,'Far away',180,W/2,330,t,11.9,13.4,WH);return f,c
def env(c,x,y,q,a=0):
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate(a);c.scale(q,q);c.rectangle(-112,-72,240,160);rgb(c,(0,0,0),.35);c.fill();c.rectangle(-120,-80,240,160);rgb(c,(250,242,222),1);c.fill_preserve();c.set_line_width(8);rgb(c,(150,116,70),1);c.stroke();path(c,[(-120,-80),(0,20),(120,-80)]);c.stroke();c.new_path();c.arc(0,16,24,0,7);rgb(c,RE,1);c.fill();c.restore()
def Cc(t):
    if t<16.0:
        cam=zc(t,(14.39,-100,42.5,17.5,18,2),(16.0,-99.5,42.3,18,16,0));f=pm(cam);c=ctx(f);usl(c,cam);area(c,cam,rO,COc,.42,6);x,y,_=cam(*DC_);dome(c,x-30,y+60,.62*pop(t,14.5,.3));L=arc_(cam,SE,DC_,330);u=S(t,14.55,15.8);dash(c,part(L,u),9);p=L[min(50,int(u*50))];env(c,p[0],p[1],.72*pop(t,14.45,.25),.2*math.sin(t*6));glow(c,'Dear Congress',150,W/2,330,t,14.6,16.0,WH);return f,c
    cam=zc(t,(16.0,-118.5,46.6,92,22,-2),(18.9,-119.2,46.6,104,20,0),(22.72,-119.0,46.8,112,18,2));f=pm(cam);c=ctx(f);usl(c,cam,.3);area(c,cam,rO,COc,.26,5);u=S(t,16.2,17.0);area(c,cam,rN,WAc,.52*u,10,u);k=S(t,18.95,19.8)
    if k>.03:[gline(c,[p[:2] for p in P(cam,L)],(40,210,255),7,k) for L in CO_];stream(c,P(cam,RV),t,(40,210,255),15,1,k,220,0)
    x,y,_=cam(-120.5,45.72);lay(c,'Columbia River',78,clip(x,360,720),y+96,t,19.7,99,2);x,y,_=cam(-118.3,47.5);lay(c,'Columbia?',170,W/2,y,t,21.35,99,-4);glow(c,'Our own land',160,W/2,330,t,16.4,18.2,WAc);glow(c,'A name',190,W/2,330,t,18.3,19.7,YL);return f,c
def board(c,x,y,q,s_,col,cr=0,z=120):                    # name board
    if q<=.02:return
    su,w,h=text(s_,z,WH,XB)[:3];c.save();c.translate(x,y);c.scale(q,q);W_=w+110;rr_(c,-W_/2+10,-92+16,W_,184,30);rgb(c,(0,0,0),.35);c.fill();rr_(c,-W_/2,-92,W_,184,30);rgb(c,col,1);c.fill_preserve();c.set_line_width(12);rgb(c,WH,1);c.stroke();c.set_source_surface(su,-w/2,-h/2);c.paint()
    if cr>0:path(c,[(-W_/2-20,0),(-W_/2-20+(W_+40)*cr,0)]);c.set_line_cap(C.LINE_CAP_ROUND)
    if cr>0:
        for ww,cc in((44,WH),(28,RE)):path(c,[(-W_/2-10,26),(-W_/2-10+(W_+20)*cr,26-52*cr)]);c.set_line_width(ww);rgb(c,cc,1);c.stroke()
    c.restore()
def hall(t,z=1.):                                         # hall of Congress, drawn
    y=np.linspace(0,1,H)[:,None,None];o=np.float32([92,58,40])*(1-y)+np.float32([44,26,20])*y;f=np.ascontiguousarray(np.dstack([np.broadcast_to(o,(H,W,3)).astype(np.uint8),np.full((H,W),255,np.uint8)]));c=ctx(f);c.save();c.translate(W/2,1100);c.scale(z,z);c.translate(-W/2,-1100)
    for x in(-40,150,850,1040):
        c.rectangle(x-46,470,92,760);rgb(c,(232,224,208),1);c.fill();c.rectangle(x-62,440,124,40);c.fill();[(c.rectangle(x-30+k*22,480,7,750),rgb(c,(196,186,168),1),c.fill()) for k in range(3)]
    c.rectangle(-200,1230,W+400,900);rgb(c,(120,44,40),1);c.fill()
    for r_ in range(3):
        Y=1560+r_*130
        for i in range(8):
            x=60+i*140+(r_%2)*66;c.new_path();c.arc(x,Y-70,38,0,7);rgb(c,((56,40,32),(120,84,56),(170,170,176))[(i*3+r_)%3],1);c.fill();rr_(c,x-60,Y-36,120,170,36);rgb(c,((46,52,76),(64,46,52),(50,62,56))[(i+r_)%3],1);c.fill()
    return f,c
def D(t):
    if t<26.2:
        f,c=hall(t,1.02+.05*S(t,22.72,26.2));gent(c,W/2,1470,2.7*pop(t,23.6,.3),(48,66,110),(84,58,40),1 if t>25.3 else 0,0,t);c.restore();glow(c,'In Congress',165,W/2,300,t,22.95,24.1,WH);glow(c,'Kentucky',185,W/2,300,t,24.25,25.3,YL);lay(c,'Richard Stanton',92,W/2,1590,t,24.0,26.2,0);glow(c,'New idea',185,W/2,300,t,25.4,26.2,GR);return f,c
    cam=zc(t,(26.2,-118.5,46.9,96,18,-2),(30.71,-118.3,47.0,106,14,1));f=pm(cam,.3,.12);c=ctx(f);usl(c,cam,.3);area(c,cam,rN,WAc,.46,10);x,y,_=cam(-118,47.3);k=S(t,26.5,26.95);board(c,W/2,y-60,1*(1-S(t,27.15,27.4)),'COLUMBIA',(210,110,20),k);board(c,W/2,y-60,1.0*pop(t,27.3,.35),'WASHINGTON',(30,90,190),0,112);q=pop(t,27.0,.35);gent(c,W/2,1590,1.75*q,(40,52,96),(238,238,236),0,0,t,0);lay(c,'George Washington',96,W/2,1690,t,27.1,99,0);glow(c,'Funny reason',165,W/2,330,t,29.6,30.71,YL);return f,c
def E_(t):
    if t<33.38:
        cam=zc(t,(30.71,-81.5,38.6,40,26,4),(33.38,-79.0,38.8,62,22,0));f=pm(cam);c=ctx(f);usl(c,cam);x,y,_=cam(*DC_);dome(c,x,y+20,.85*pop(t,30.85,.3));board(c,min(x,560) if 0 else W/2,y+190,.80*pop(t,32.05,.3),'DISTRICT OF COLUMBIA',(210,110,20),0,86);glow(c,'The capital',165,W/2,330,t,30.95,32.7,WH);return f,c
    cam=zc(t,(33.38,-99.5,42.3,17.4,16,2),(35.88,-99.5,42.3,18.2,12,0));f=pm(cam);c=ctx(f);usl(c,cam);area(c,cam,rN,COc,.55,6);x,y,_=cam(*DC_);dome(c,x-20,y+40,.55);board(c,690,y+170,.62*(1+.05*math.sin(t*7)),'DISTRICT OF COLUMBIA',(210,110,20),0,86);x2,y2,_=cam(-119,47.2);board(c,330,y2-40,.62*pop(t,33.6,.3)*(1+.05*math.sin(t*7+2)),'COLUMBIA',(210,110,20));q=pop(t,34.65,.3);person(c,215,1660,1.6*q,(240,170,50),(40,28,24),1);[(lay(c,'?',130,215+dx,1150,t,34.75+.1*i,99,rr)) for i,(dx,rr) in enumerate(((-110,-14),(0,0)))];glow(c,'Confusing',175,W/2,330,t,34.6,35.88,RE);return f,c
WS_=[(-80.25,40.19),(-77.8,39.6),(-81.96,36.7),(-73.4,43.3),(-72.6,44.27),(-67.6,45),(-81.5,39.45),(-85.2,37.75),(-82.5,36.3),(-76.6,35.85),(-82.8,32.97),(-88.2,31.4),(-90.95,33.3),(-90.04,30.85),(-86.1,38.6),(-89.4,38.35),(-90.9,37.96),(-91.7,41.34),(-88.2,43.4),(-96.4,30.2),(-94.2,35.98),(-71.6,41.4),(-85.66,30.6),(-92.9,45.04),(-123.1,45.55)]
def F(t):
    if t<37.4:
        f,c=hall(t,1.02+.04*S(t,35.88,37.4));gent(c,W/2-120,1470,2.7*pop(t,35.95,.25),(104,48,58),(150,150,156),1,0,t);c.restore();c.new_path();q=pop(t,36.5,.3);path(c,[(760,820-0),(760+130*q,820+230*q),(760-130*q,820+230*q)],True);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(34*q+.1);rgb(c,YL,1);c.stroke_preserve();c.fill();lay(c,'!',190,760,970,t,36.6,99,0);glow(c,'A warning',180,W/2,300,t,36.1,37.4,RE);lay(c,'Alexander Evans',92,W/2,1590,t,36.1,37.4,0);return f,c
    cam=zc(t,(37.4,-84,38.4,28,24,-3),(40.4,-88,38.8,24.5,18,0),(43.0,-90.5,39.3,22.5,14,1),(44.42,-91,39.4,22.5,14,1));f=pm(cam);c=ctx(f);usl(c,cam)
    for i,(lo,la) in enumerate(sorted(WS_,key=lambda p:-p[1])):x,y,_=cam(lo,la);pin(c,x,y,.62*pop(t,37.7+((i*7)%25)*.11,.25),RE)
    glow(c,'All Washington',150,W/2,330,t,39.3,41.2,YL);glow(c,'More confusing',145,W/2,330,t,41.4,42.8,RE)
    if t>42.8:ballot(c,W/2,1390,1.5*pop(t,42.85,.3),t,1);glow(c,'They did it anyway',118,W/2,330,t,43.0,44.42,WH);lay(c,'1853',130,W/2,475,t,43.1,44.42,-3)
    return f,c
def G(t):
    cam=zc(t,(44.42,-99.5,42.3,17.4,18,-2),(48.9,-99.5,42.3,18.4,12,1));f=pm(cam);c=ctx(f);usl(c,cam);k=S(t,46.6,47.2);col=tuple(int(mix(a,b,k)) for a,b in zip(COc,WAc));area(c,cam,rN if t<47 else rN,col,.55,7);x,y,_=cam(*DC_);dome(c,x-20,y+40,.55);x2,y2,_=cam(-119,47.2)
    q=1+.05*math.sin(t*6)
    if t<46.55:board(c,690,y+170,.62*pop(t,44.7,.3),'DISTRICT OF COLUMBIA',(210,110,20),0,86);board(c,330,y2-40,.60*pop(t,44.9,.3),'COLUMBIA',(210,110,20),S(t,45.75,46.15));glow(c,'No two Columbias',125,W/2,330,t,45.1,46.5,COc)
    else:board(c,715,y+170,.60*pop(t,46.6,.3)*q,'WASHINGTON, D.C.',(30,90,190),0,96);board(c,345,y2-40,.58*pop(t,47.0,.3)*q,'WASHINGTON',(30,90,190));glow(c,'Two Washingtons',135,W/2,330,t,47.45,48.9,YL)
    return f,c
def I(t):
    cam=zc(t,(48.9,-119.5,47.6,60,20,0),(51.3,-121.5,49.6,46,22,-2),(54,-124.5,53.2,36,20,0),(56.93,-124.5,53.0,38.5,16,1));f=pm(cam);c=ctx(f);usl(c,cam,.3);area(c,cam,rN,WAc,.45,7);gline(c,[p[:2] for p in P(cam,[(-123.2,49.0),(-95.2,49.0)])],WH,8,S(t,50.3,50.9));u=S(t,53.6,54.6);area(c,cam,rBC,BCc,.10+.42*u if t>51.7 else .0,8,S(t,51.7,52.3))
    x,y,_=cam(-120.5,47.4);lay(c,'Washington',64 if t>51 else 90,x+(50 if t>51 else 0),y,t,49.0,99,-3);board(c,W/2,820,.9*pop(t,49.3,.3)*(1-S(t,50.4,50.7)),'COLUMBIA?',(210,110,20)) if t<50.8 else 0
    x,y,_=cam(-124.8,54.8);queen(c,270,1560,1.6*pop(t,53.1,.3));year(c,'1858',430,t,51.95,53.2);glow(c,'Queen Victoria',145,W/2,330,t,53.3,54.6,YL);lay(c,'British',120,x,y-70,t,55.65,99,-3);lay(c,'Columbia',120,x,y+50,t,55.9,99,-3);glow(c,'The land next door',118,W/2,330,t,54.75,56.93,BCc);return f,c
@SC
def queen_(c):
    sh(c,130);path(c,[(-34,-190),(34,-190),(130,0),(-130,0)],True);rgb(c,(60,60,90),1);c.fill_preserve();c.set_line_width(6);rgb(c,(255,206,80),1);c.stroke();path(c,[(-44,-206),(44,-206),(34,-120),(-34,-120)],True);rgb(c,(84,84,120),1);c.fill();path(c,[(-46,-206),(40,-110)]);c.set_line_width(16);rgb(c,(90,170,240),1);c.stroke()
    for s_ in(-1,1):path(c,[(s_*42,-190),(s_*74,-140),(s_*30,-100)]);c.set_line_width(22);rgb(c,(84,84,120),1);c.stroke()
    c.new_path();c.arc(0,-246,44,0,7);rgb(c,(74,50,36),1);c.fill();c.new_path();c.arc(0,-240,34,0,7);rgb(c,(240,206,184),1);c.fill();c.new_path();c.arc(0,-258,36,math.pi,0);c.close_path();rgb(c,(74,50,36),1);c.fill()
def queen(c,x,y,q):queen_(c,x,y,q);crown(c,x,y-304*q,.24*q)
@SC
def ticket(c):
    rr_(c,-392,-170,800,356,34);rgb(c,(0,0,0),.35);c.fill();rr_(c,-400,-180,800,356,34);rgb(c,(30,90,190),1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();rr_(c,-400,-180,800,96,34);rgb(c,(16,52,120),1);c.fill();c.rectangle(-400,-130,800,46);c.fill();c.rectangle(240,-84,155,256);rgb(c,WH,1);c.fill()
    for s_,z,x,y,cc in(('BOARDING PASS',52,-160,-134,WH),('SEA or DCA ?',54,-190,124,(255,220,110)),('TO',46,-330,-30,(255,220,110)),('WASHINGTON',76,-60,56,WH),):
        su,w,h=text(s_,z,cc,XB)[:3];c.set_source_surface(su,x-w/2 if s_!='WASHINGTON' else -370,y-h/2);c.paint()
    for i in range(18):c.rectangle(258+(i*7)+(i%3)*1.5,-60,(3,5,2)[i%3],196);rgb(c,(20,24,34),1);c.fill()
    path(c,[(236,-84),(236,176)]);c.set_dash((14,14));c.set_line_width(5);rgb(c,(150,160,176),1);c.stroke();c.set_dash([])
def J(t):
    cam=zc(t,(56.93,-99.5,42.3,17.2,18,-2),(63.3,-99.5,42.3,18.4,10,1));f=pm(cam);c=ctx(f);usl(c,cam);area(c,cam,rW,WAc,.6,7);x,y,_=cam(*DC_);x2,y2,_=cam(-120.6,47.4);L=arc_(cam,(-120.6,47.4),DC_,300)
    if t<60.05:ticket(c,W/2,1400,1.05*pop(t,57.35,.35));lay(c,'?',190,860,1180,t,59.2,60.05,10)
    pin(c,x,y,1.2,RE,'Washington DC',80,66);pin(c,x2,y2,1.2,RE,'Washington',84,66)
    if t>60.0:
        u=S(t,60.1,62.6)*.88+.04;dash(c,L,9,.55);gline(c,part(L,u),YL,9);i=min(48,int(u*50));p,q=L[i],L[i+1];plane(c,p[0],p[1],math.atan2(q[1]-p[1],q[0]-p[0]),1.25)
    glow(c,'Check your ticket',125,W/2,330,t,59.1,60.4,WH);glow(c,'2,000+ miles',170,W/2,330,t,60.55,99,YL);return f,c
CUT=[6.51,14.39,16.0,22.72,26.2,30.71,33.38,35.88,37.4,44.42,48.9,56.93]
SCN=[A,B,Cc,Cc,D,D,E_,E_,F,F,G,I,J]
