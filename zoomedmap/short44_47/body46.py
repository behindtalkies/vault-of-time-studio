exec(open('/home/claude/lib44.py').read())
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150);WF=zlay('/home/claude/v46/wf.png',-84.95,46.75,9,150)
LK={x['properties']['name']:shape(x['geometry']).buffer(0) for x in json.load(open('/home/claude/s2/ne/ne_10m_lakes.json'))['features'] if x['properties'].get('name') in('Lake Superior','Lake Michigan','Lake Huron','Lake Erie','Lake Ontario','Lake Nipigon')}
for l in(DAY,WF):flood(l,None if 0 else bx(-140,20,-60,60),(120,66,22),(160,120,46),uu(list(LK.values())),14. if l is DAY else 45.) if l is WF else None
def _df():                                               # brighter lakes on the wide map
    a=DAY.P[0];h,w=a.shape[:2];m=np.zeros((h,w),np.uint8);[cv2.fillPoly(m,[np.int32([[((x-DAY.L0)*DAY.S)*16,((DAY.m0-my(y))*DAY.S)*16] for x,y in q])],255,cv2.LINE_AA,4) for g in LK.values() for q in rings(g,0)];d=cv2.distanceTransform((m>128).astype(np.uint8),cv2.DIST_L2,5);t=np.exp(-d/10)[...,None];s=np.float32([124,70,22])*(1-t)+np.float32([170,126,48])*t;k=(m/255.).astype(np.float32)[...,None];DAY.P=[(a*(1-k)+s*k).clip(0,255).astype(np.uint8)]
    for _ in range(3):DAY.P.append(cv2.resize(DAY.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
_df();match(WF,DAY,None,.9)
rS=rings(LK['Lake Superior'],.001);WP,SOO,EF_=(-84.95,46.77),(-84.36,46.50),(-85.11,46.999)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,DAY,WF],al=[1,lz(cam,12,18),lz(cam,16,26),lz(cam,190,290)],bg=(90,104,84),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
_ug={}
def deepbg(kind=0):                                      # water, darker with depth; kind 0 lake, 1 ocean
    if kind not in _ug:
        hh=H+900;y=np.linspace(0,1,hh)[:,None,None];a,b,c0=((150,120,40),(92,58,18),(40,22,10)) if kind==0 else ((196,150,30),(140,90,16),(70,40,10));o=np.where(y<.5,np.float32(a)*(1-y*2)+np.float32(b)*y*2,np.float32(b)*(2-2*y)+np.float32(c0)*(2*y-1));n=cv2.resize(np.random.default_rng(5).normal(0,1,(hh//60,W//60)).astype(np.float32),(W,hh),interpolation=cv2.INTER_CUBIC)[...,None];x=np.arange(W,dtype=np.float32)[None,:,None];sh_=np.zeros((hh,W,1),np.float32)
        for cx,wd in((180,90),(430,60),(690,110),(930,70)):sh_+=np.exp(-((x-cx-(y*hh-0)*.16)/(wd+60*y))**2)*np.clip(1-y*1.25,0,1)
        _ug[kind]=(o+sh_*np.float32([60,56,34])+n*2.2+np.random.default_rng(6).normal(0,1.2,(hh,W,1))).clip(0,255).astype(np.uint8)
    return _ug[kind]
def under(o_,kind=0):f=np.empty((H,W,4),np.uint8);o_=int(clip(o_,0,900));f[...,:3]=deepbg(kind)[o_:o_+H];f[...,3]=255;return f
def specks(c,t,n=90,al=.4):
    for x,y,z,w in RD[:n]:c.new_path();c.arc(((x+.02*t*(z-.5)+.01*math.sin(t+9*w))%1)*W,((y+.008*t)%1)*H,1.5+3.5*z,0,7);rgb(c,(220,240,236),al*(.3+.7*w));c.fill()
def floor_(c,y,col=(70,84,74),t=0,rocks=1):
    L=[(x,y+16*math.sin(x*.006+1)+8*math.sin(x*.017)) for x in range(-300,W+301,20)];path(c,L+[(W+300,H+500),(-300,H+500)],True);g=C.LinearGradient(0,y,0,y+520);g.add_color_stop_rgb(0,*[v/255 for v in col]);g.add_color_stop_rgb(1,*[v*.32/255 for v in col]);c.set_source(g);c.fill();path(c,L);c.set_line_width(5);rgb(c,tuple(min(255,int(v*1.4)) for v in col),.8);c.stroke()
    if rocks:
        r=np.random.default_rng(3)
        for i in range(22):x=-200+i*70+r.random()*40;yy=y+50+r.random()*330;q=10+30*r.random();c.save();c.translate(x,yy);c.scale(1,.55);c.new_path();c.arc(0,0,q,0,7);c.restore();(lambda k:rgb(c,tuple(int(v*k) for v in col),1))(.50+.35*r.random());c.fill()
@SC
def schooner(c,t=0,eat=0,glowm=0,wd=(116,102,80)):       # wooden two-mast ship on the bottom, seen from the side; eat 0..1 = eaten away
    dk=lambda k:tuple(int(v*k) for v in wd)
    r=np.random.default_rng(4);c.push_group()
    if glowm>0:
        for x,h_ in((-120,640),(130,600)):gline(c,[(x,-150),(x+6,-150-h_)],(255,214,90),26,glowm)
    fall=eat
    for i,(x,h_) in enumerate(((-120,640),(130,600))):
        if eat>.55+.12*i:continue
        c.save();c.translate(x,-140);c.rotate(.012+(.0 if eat<.2 else (eat-.2)*(.5 if i else -.5)));path(c,[(-13,0),(-6,-h_),(6,-h_),(13,0)],True);rgb(c,dk(1.12),1);c.fill_preserve();c.set_line_width(4);rgb(c,dk(.45),1);c.stroke();c.rectangle(-46,-h_*.66,92,11);rgb(c,dk(.9),1);c.fill_preserve();rgb(c,dk(.45),1);c.stroke()
        for s_ in(-1,1):path(c,[(s_*40,-h_*.655),(s_*96,0)]);c.set_line_width(4);rgb(c,dk(.62),.9);c.stroke();path(c,[(s_*8,-h_*.655),(s_*70,0)]);c.stroke()
        for k in range(6):yy=-h_*.09*(k+.6);w_=88-k*11;path(c,[(-w_,yy),(w_,yy)]);c.set_line_width(2.5);rgb(c,dk(.6),.8);c.stroke()
        c.restore()
    path(c,[(330,-170),(520,-262),(524,-250),(336,-150)],True);rgb(c,dk(1.0),1);c.fill()
    hull=lambda:(c.new_path(),c.move_to(-380,-196),c.curve_to(-250,-150,180,-136,352,-190),c.curve_to(350,-110,318,-30,268,20),c.line_to(-316,20),c.curve_to(-360,-40,-378,-120,-380,-196),c.close_path())
    hull();g=C.LinearGradient(0,-190,0,20);g.add_color_stop_rgb(0,*[v/255 for v in dk(1.1)]);g.add_color_stop_rgb(1,*[v/255 for v in dk(.5)]);c.set_source(g);c.fill();c.save();hull();c.clip()
    for k in range(8):c.new_path();c.move_to(-400,-176+k*25);c.curve_to(-250,-132+k*24,180,-120+k*23,380,-172+k*25);c.set_line_width(4);rgb(c,dk(.42),.75);c.stroke()
    for k in range(46):x=-370+r.random()*720;y=-150+r.random()*160;path(c,[(x,y),(x+2,y+22)]);c.set_line_width(3);rgb(c,dk(.4),.6);c.stroke()
    c.restore();hull();c.set_line_width(7);rgb(c,dk(.38),1);c.stroke();rr_(c,-300,-226,130,56,6);rgb(c,dk(.92),1);c.fill_preserve();c.set_line_width(4);rgb(c,dk(.4),1);c.stroke();[(c.rectangle(-286+k*40,-212,22,20),rgb(c,(20,26,28),1),c.fill()) for k in range(3)]
    for k in range(17):x=-360+k*43;y=-196+24*math.sin((x+380)/735*math.pi)*1.5;path(c,[(x,y),(x,y-24)]);c.set_line_width(6);rgb(c,dk(.85),1);c.stroke()
    if eat>0:                                            # holes
        c.set_operator(C.OPERATOR_DEST_OUT);r=np.random.default_rng(9)
        for k in range(150):
            a=r.random();x=-390+r.random()*780;y=-230+r.random()*270;q=clip((eat-a*.75)*3.2,0,1)
            if q>0:c.new_path();c.arc(x,y,(16+52*r.random())*q*(.35+.9*eat),0,7);c.set_source_rgba(1,1,1,1);c.fill()
        c.set_operator(C.OPERATOR_OVER)
    c.pop_group_to_source();c.paint()
def worm(c,x,y,q,t,a=0):                                 # shipworm: long soft clam with a small shell head
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate(a);c.scale(q,q);L=[(-k*13,12*math.sin(k*.6-t*6)*(k/14)) for k in range(17)];c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((44,(120,70,60)),(34,(244,196,176)),(12,(255,226,212))):path(c,L);c.set_line_width(ww);rgb(c,cc,1);c.stroke()
    c.new_path();c.arc(8,0,27,0,7);rgb(c,(240,236,224),1);c.fill_preserve();c.set_line_width(6);rgb(c,(120,100,80),1);c.stroke();[(path(c,[(4,-20+k*10),(30,-14+k*7)]),c.set_line_width(4),c.stroke()) for k in range(5)];c.restore()
def A(t):
    u=S(t,-1.3,1.1);z=1+.07*S(t,1.2,7.6);f=under(900*u);c=ctx(f);c.save();c.translate(W/2,1400);c.scale(z,z);c.translate(-W/2,-1400+900*(1-u))
    floor_(c,1530);schooner(c,500,1560,1.12,t,0,S(t,4.7,5.3)*(.6+.4*math.sin(t*5)));c.restore();specks(c,t)
    if u<.6:g=C.LinearGradient(0,0,0,260);g.add_color_stop_rgba(0,.8,.95,1,.55*(1-u/.6));g.add_color_stop_rgba(1,.8,.95,1,0);c.set_source(g);c.rectangle(0,0,W,260);c.fill()
    glow(c,'1800s',220,W/2,300,t,2.55,3.8,YL);glow(c,'Masts still up',150,W/2,300,t,4.85,6.4,WH);glow(c,'How?',230,W/2,300,t,6.5,7.66,BL);return f,c
_rl=np.random.default_rng(11);WR=[]
from shapely.geometry import Point as Pt
_far=lambda p,d:all(math.hypot((p[0]-a)*.68,p[1]-b)>d for a,b in WR)
while len(WR)<46:
    p=(-92+7.6*_rl.random(),46.4+2.6*_rl.random())
    if LK['Lake Superior'].buffer(-.06).contains(Pt(p)) and _far(p,.26):WR.append(p)
N0=len(WR)
for _ in range(900):
    p=(WP[0]-1.0+1.5*_rl.random(),WP[1]-.30+.75*_rl.random())
    if LK['Lake Superior'].buffer(-.03).contains(Pt(p)) and _far(p,.115):WR.append(p)
def wr(c,x,y,q):                                         # small wreck sign
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.rotate(-.28);path(c,[(-26,0),(26,0),(17,17),(-17,17)],True);rgb(c,WH,1);c.fill();path(c,[(-6,0),(-6,-30),(12,-6)],True);c.fill();c.restore()
def B(t):
    cam=zc(t,(7.66,-87.6,46.6,64,26,-4),(10.0,-86.6,45.6,72,20,0),(12.8,-87.7,47.4,112,18,2));f=pm(cam);c=ctx(f)
    for n_ in('Lake Michigan','Lake Huron','Lake Erie','Lake Ontario'):area(c,cam,rings(LK[n_],.01),(120,190,240),.0,5,.6)
    area(c,cam,rS,(50,170,255),.32,12)
    for i,(lo,la) in enumerate(WR[:N0]):x,y,_=cam(lo,la);wr(c,x,y,1.0*pop(t,10.9+.03*i,.25))
    x,y,_=cam(-87.6,47.75);lay(c,'Lake Superior',118,W/2,y-190,t,7.9,99,-3);glow(c,'The biggest',165,W/2,330,t,9.2,10.75,YL);glow(c,'Hundreds of wrecks',120,W/2,330,t,10.95,12.8,RE);return f,c
def Cc(t):
    z=1+.05*S(t,12.8,18.1);f=under(820,1);c=ctx(f);c.save();c.translate(W/2,1400);c.scale(z,z);c.translate(-W/2,-1400);floor_(c,1530,(196,176,130));e=S(t,15.6,17.9);schooner(c,500,1560,1.12,t,e*.96)
    for i,(x,y,a,b) in enumerate(((235,1450,.5,-.1),(470,1500,-.4,.1),(690,1440,.6,.1),(385,1400,.8,.1),(805,1465,-.3,-.1),(590,1395,1.0,.1))):worm(c,x,y,.62*pop(t,14.6+.12*i,.3)*(1-S(t,16.6,17.2)),t+i,a+b*math.sin(t*1.4+i))
    for i,(x,y) in enumerate(((235,1450),(470,1500),(690,1440),(385,1400),(805,1465),(590,1395))):
        q=pop(t,14.6+.12*i,.3)*(1-S(t,16.6,17.2))
        if q>.02:c.new_path();c.arc(x+8,y,25*q,0,7);rgb(c,(34,24,16),1);c.fill_preserve();c.set_line_width(5);rgb(c,(70,54,38),1);c.stroke()
    c.restore();specks(c,t);glow(c,'In the ocean',150,W/2,300,t,12.95,14.6,BL);glow(c,'Shipworms',180,W/2,300,t,14.85,16.6,RE);glow(c,'Almost nothing left',122,W/2,300,t,16.75,18.12,RE);return f,c
def D(t):
    z=1+.05*S(t,18.12,22.64);f=under(860);c=ctx(f);c.save();c.translate(W/2,1400);c.scale(z,z);c.translate(-W/2,-1400);floor_(c,1530);schooner(c,500,1560,1.12,t);c.restore();specks(c,t);q=1-S(t,19.95,20.2)
    if q>0:worm(c,W/2+60,1010,2.6*pop(t,18.25,.3)*q,t,.1);cross(c,W/2-30,1010,190,pop(t,19.15,.26)*q)
    glow(c,'Not here',190,W/2,300,t,19.2,20.6,GR);glow(c,'Cold + fresh',165,W/2,300,t,20.85,22.64,(90,200,255));return f,c
def E_(t):
    u=S(t,22.7,24.4);f=under(900*u);c=ctx(f);specks(c,t)
    if u<.98:
        y=560-1500*u;P_=[(x,y+10*math.sin(x*.012+t*2.4)) for x in range(-20,W+21,16)];path(c,P_+[(W+20,-50),(-20,-50)],True);rgb(c,(150,206,244),1);c.fill();path(c,P_);c.set_line_width(9);rgb(c,WH,.9);c.stroke()
        if y>150:c.new_path();c.arc(800,y-220,86,0,7);rgb(c,(255,210,70),1);c.fill()
    fy=1530+1500*(1-u);floor_(c,fy);schooner(c,560,fy+30,.92,t)
    # thermometer
    q=pop(t,24.0,.35)
    if q>.02:
        c.save();c.translate(190,1000);c.scale(q,q);rr_(c,-52,-330,104,560,52);rgb(c,WH,1);c.fill();c.new_path();c.arc(0,260,92,0,7);rgb(c,WH,1);c.fill();rr_(c,-28,-306,56,560,28);rgb(c,(214,226,236),1);c.fill();c.new_path();c.arc(0,260,68,0,7);rgb(c,(40,140,255),1);c.fill();h_=mix(470,130,S(t,24.2,25.4));c.rectangle(-28,250-h_,56,h_);rgb(c,(40,140,255),1);c.fill();[(path(c,[(30,-250+k*52),(60 if k%2 else 74,-250+k*52)]),c.set_line_width(6),rgb(c,(60,70,90),1),c.stroke()) for k in range(9)];c.restore()
    glow(c,'~39°F',225,640,760,t,24.75,30.06,(90,200,255));glow(c,'All year',185,W/2,300,t,25.6,26.55,WH);q=pop(t,26.7,.3)*(1-S(t,28.0,28.2))
    if q>.02:
        c.save();c.translate(700,1080);c.scale(q,q);rr_(c,-150,-130,300,280,24);rgb(c,WH,1);c.fill();rr_(c,-150,-130,300,92,24);rgb(c,(230,60,54),1);c.fill();c.rectangle(-150,-70,300,32);c.fill();su,w,h=text('JULY',72,WH,XB)[:3];c.set_source_surface(su,-w/2,-86-h/2);c.paint();[(c.rectangle(-122+(k%5)*52,-14+(k//5)*50,34,30),rgb(c,(200,210,224) if k!=8 else (255,190,50),1),c.fill()) for k in range(15)];c.restore()
    glow(c,'Even in July',160,W/2,300,t,26.6,27.75,YL);glow(c,'Rots very slowly',135,W/2,300,t,28.2,30.06,GR);return f,c
def boat(c,x,y,q,a=0,col=(220,90,50)):                   # ship from above
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate(a);c.scale(q,q)
    for dx,dy,cc,al in((8,12,(0,0,0),.35),(0,0,WH,1)):path(c,[(-78+dx,-19+dy),(44+dx,-19+dy),(84+dx,dy),(44+dx,19+dy),(-78+dx,19+dy)],True);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(9);rgb(c,cc,al);c.fill_preserve();c.stroke()
    path(c,[(-74,-15),(42,-15),(76,0),(42,15),(-74,15)],True);rgb(c,col,1);c.fill();c.rectangle(-64,-10,26,20);rgb(c,WH,1);c.fill();[(c.rectangle(-26+k*18,-8,11,16),rgb(c,(90,40,30),1),c.fill()) for k in range(4)];c.restore()
RTS=[[(-91.6,46.85),(-90.2,47.2),(-88.2,47.75),(-86.5,47.35),(-85.3,46.98),(-84.88,46.80),(-84.72,46.6),(-84.5,46.47)],[(-88.6,48.15),(-87.6,47.9),(-86.3,47.4),(-85.3,47.02),(-84.86,46.83),(-84.7,46.62),(-84.5,46.47)],[(-87.3,46.6),(-86.5,46.72),(-85.6,46.88),(-84.98,46.84),(-84.80,46.7),(-84.68,46.55),(-84.5,46.47)]]
def smline(Q):return smooth(Q,14)
def F(t):
    cam=zc(t,(30.06,-88.0,47.3,112,20,2),(32.0,-87.6,47.3,120,20,0),(34.2,-85.3,46.85,340,26,-3),(36.96,-85.0,46.80,470,24,0));f=pm(cam,.3);c=ctx(f);area(c,cam,rS,(50,170,255),.18*(1-S(t,33,34)),8,1-.5*S(t,33,34))
    if t<33.4:
        for i,(lo,la) in enumerate(WR[:N0]):x,y,_=cam(lo,la);wr(c,x,y,.8)
    u=S(t,32.2,34.0)
    for i,r_ in enumerate(RTS):
        L=[p[:2] for p in P(cam,smline(r_))];L=[p for p in L if -2000<p[0]<3000 and -2000<p[1]<4000];dash(c,part(L,u),7,.85)
        for k in range(2):
            v=(.10+.115*(t-32.3)+k*.42+i*.14)%1
            if t>32.5 and len(L)>4:j=min(len(L)-2,int(v*(len(L)-1)));a,b=L[j],L[j+1];fr=v*(len(L)-1)-j;boat(c,mix(a[0],b[0],fr),mix(a[1],b[1],fr),.98*pop(t,32.5+.1*i,.3),math.atan2(b[1]-a[1],b[0]-a[0]),((220,90,50),(60,110,190),(70,140,90))[i])
    x,y,_=cam(*WP);q=pop(t,35.7,.3)
    if q>.02:c.new_path();c.arc(x,y,(64+10*math.sin(t*6))*q,0,7);c.set_line_width(13);rgb(c,RE,1);c.stroke()
    lay(c,'Whitefish Point',96,clip(x-260,425,740),y+190,t,35.75,99,-3);xs,ys,_=cam(-84.42,46.47);lay(c,'St. Marys River',80,clip(xs,300,740),ys+130,t,33.5,35.6,-3);glow(c,'Why here?',185,W/2,330,t,30.4,32.1,YL);glow(c,'The only way out',130,W/2,330,t,33.4,35.6,WH);return f,c
def G(t):
    cam=zc(t,(36.96,-87.4,47.4,118,22,-3),(41.0,-86.8,47.2,142,24,0),(45.64,-85.5,46.95,290,26,2));f=pm(cam,.35,.18*S(t,37,38));c=ctx(f);area(c,cam,rS,(50,170,255),.12,7,.7);k=S(t,37.8,38.8);dx,dy=.93,.37
    for i in range(18):
        a=RD[i];u=(t*(.34+.2*a[2])+a[0])%1;x0,y0=-300+u*1700,350+a[1]*900+u*260;L=[(x0+s_*(150+110*a[3])*dx,y0+s_*(150+110*a[3])*dy+10*math.sin(s_*5+t*4+i)) for s_ in np.linspace(0,1,9)];path(c,L);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(8+7*a[2]);rgb(c,(236,248,255),.75*k*math.sin(u*math.pi));c.stroke()
    A_,B_=cam(-89.6,47.62),cam(-85.15,46.98)
    if 38.5<t<43.4:dim(c,A_[:2],B_[:2],S(t,38.9,40.3),YL)
    if t>41.1:                                           # waves rolling in
        for i in range(7):
            u=((t-41.1)*.42+i/7)%1;lo,la=mix(-87.2,WP[0]-.10,u),mix(47.45,WP[1]+.10,u);x,y,w=cam(lo,la);s_=.6+.9*u;c.save();c.translate(x,y);c.rotate(.42);c.scale(s_,s_);c.new_path();c.arc(-60,0,110,-.85,.85);c.set_line_width(17);rgb(c,WH,.85*math.sin(u*math.pi)**.6);c.stroke();c.restore()
    if t>43.4:
        for i,(lo,la) in enumerate(WR[N0:]):x,y,_=cam(lo,la);wr(c,x,y,1.0*pop(t,43.6+.03*i,.25))
    x,y,_=cam(*WP);c.new_path();c.arc(x,y,17,0,7);rgb(c,RE,1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();glow(c,'Fall storms',170,W/2,330,t,37.3,39.0,WH);glow(c,'200+ miles',175,W/2,330,t,39.2,41.1,YL);glow(c,'Graveyard',185,W/2,330,t,43.6,45.64,RE);lay(c,'of the Great Lakes',84,W/2,455,t,44.5,45.64,-3);return f,c
@SC
def ore(c,al=1):                                         # long lake freighter from the side, 1000 units long
    path(c,[(-500,-96),(-484,20),(470,20),(500,-104),(452,-96)],True);rgb(c,(122,44,36),1);c.fill_preserve();c.set_line_width(5);rgb(c,(40,20,18),1);c.stroke();c.rectangle(-494,-100,960,12);rgb(c,(232,228,220),1);c.fill()
    for x,w,fl in((-486,120,3),(380,84,3)):
        for k in range(fl):c.rectangle(x+k*9,-100-(k+1)*34,w-k*18,34);rgb(c,(240,238,232),1);c.fill_preserve();c.set_line_width(3);rgb(c,(110,116,126),1);c.stroke();[(c.rectangle(x+k*9+10+j*20,-92-(k+1)*34+10,10,11),rgb(c,(60,80,104),1),c.fill()) for j in range(int((w-k*18-14)//20))]
    path(c,[(-446,-202),(-442,-262),(-404,-262),(-400,-202)],True);rgb(c,(180,120,40),1);c.fill();c.rectangle(-443,-250,40,14);rgb(c,(30,30,34),1);c.fill();[(c.rectangle(-340+k*34,-112,24,12),rgb(c,(96,34,28),1),c.fill()) for k in range(20)];path(c,[(420,-202),(420,-258)]);c.set_line_width(5);rgb(c,(230,230,230),1);c.stroke()
_sk=[None]
def stormy(t):
    if _sk[0] is None:
        y=np.linspace(0,1,H)[:,None,None];n=cv2.resize(np.random.default_rng(5).normal(0,1,(24,14)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)[...,None];_sk[0]=np.dstack([(np.float32([66,52,46])*(1-y)+np.float32([128,112,96])*y+n*8).clip(0,255).astype(np.uint8),np.full((H,W),255,np.uint8)])
    return np.ascontiguousarray(_sk[0].copy())
def wave(c,y,a,k,sp,t,col,al=1.):
    L=[(x,y+a*math.sin(x*k+t*sp)+a*.45*math.sin(x*k*2.1-t*sp*1.3+1)) for x in range(-20,W+21,14)];path(c,L+[(W+20,H+20),(-20,H+20)],True);rgb(c,col,al);c.fill();path(c,L);c.set_line_width(7);rgb(c,(220,236,244),.75*al);c.stroke()
def H1(t):
    if t<50.75:
        f=stormy(t);c=ctx(f);[cloud(c,x+30*math.sin(t*.5+i),y,q,.86) for i,(x,y,q) in enumerate(((120,190,2.2),(560,130,2.6),(960,210,2.3)))];wave(c,1010,34,.008,1.6,t,(58,84,100));c.save();r=.05*math.sin(t*1.5);c.translate(W/2,1140+24*math.sin(t*1.7));c.rotate(r);ore(c,0,0,.98);c.restore();wave(c,1170,42,.0068,-1.9,t,(42,66,84));wave(c,1370,56,.0056,2.2,t,(30,50,68));wave(c,1610,64,.0046,-2.5,t,(20,36,52));rain(c,t,-60,W+60,.5);year(c,'1975',430,t,48.2,49.45);glow(c,'Even steel ships',140,W/2,330,t,45.9,47.9,WH);lay(c,'Edmund Fitzgerald',100,W/2,770,t,49.55,99,-2);return f,c
    if t<52.4:
        f=np.empty((H,W,4),np.uint8);f[:]=(52,34,22,255);c=ctx(f);x0=64;s_=(W-128)/729.
        ore(c,W/2,900,.95);c._s.flush()
        for k in range(2):
            x=x0+k*(300*s_+44);w=300*s_;q=S(t,50.95+.35*k,51.25+.35*k);c.rectangle(x,1010,w*q,260);rgb(c,(46,132,60),1);c.fill()
            if q>.98:
                for j in range(1,10):path(c,[(x+w*j/10,1010),(x+w*j/10,1270)]);c.set_line_width(4);rgb(c,WH,.8);c.stroke()
                c.rectangle(x,1010,w,260);c.set_line_width(8);rgb(c,WH,1);c.stroke()
        dim(c,(x0,960),(W-x0,960),S(t,51.0,51.7),YL);lay(c,'729 feet',110,W/2,1370,t,51.2,99,0);glow(c,'2 football fields',135,W/2,330,t,50.85,52.4,YL);return f,c
    if t<54.95:
        cam=zc(t,(52.4,-85.0,46.92,560,26,-3),(54.95,-85.0,46.90,640,22,0));f=pm(cam,.35,.25);c=ctx(f);a,b=cam(*EF_),cam(*WP);q=S(t,52.5,53.3);boat(c,a[0],a[1],1.25*(1-q)+.01,.9);splash(c,a[0],a[1],t,52.75,.8);wr(c,a[0],a[1],2.6*pop(t,53.2,.3));dim(c,a[:2],b[:2],S(t,53.1,53.8),YL);c.new_path();c.arc(b[0],b[1],17,0,7);rgb(c,RE,1);c.fill();lay(c,'Whitefish Point',80,clip(b[0],320,760),b[1]+130,t,52.6,99,-3);glow(c,'17 miles away',150,W/2,330,t,53.1,54.95,YL);return f,c
    f=under(900);c=ctx(f);specks(c,t,60,.25);k=S(t,54.95,55.3)
    for i in range(29):
        x,y=W/2+(i%6-2.5)*140 if i<24 else W/2+(i-24-2)*140,820+(i//6)*150;al=S(t,55.0+.03*i,55.35+.03*i)*(.86+.14*math.sin(t*5+i*1.7));g=C.RadialGradient(x,y,2,x,y,62);g.add_color_stop_rgba(0,1,.86,.55,.95*al);g.add_color_stop_rgba(.25,1,.72,.30,.5*al);g.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(g);c.rectangle(x-62,y-62,124,124);c.fill()
    lay(c,'29 men',190,W/2,500,t,55.15,99,0);return f,c
def I(t):
    u=S(t,57.6,60.8);z=1+.10*S(t,60.8,65.2);f=under(880);c=ctx(f);up=S(t,61.6,64.2);c.save();c.translate(W/2,1500);c.scale(z,z);c.translate(-W/2,-1500+130*up);floor_(c,1530);px=-900*u
    c.push_group();c.save();c.translate(px+250,1585);c.rotate(.05);c.rectangle(-700,-400,820,600);c.clip();ore(c,120,-10,.95);c.restore();c.save();c.translate(px+1090,1575);c.scale(1,-1);c.rotate(.06);c.rectangle(-560,-60,520,400);c.clip();ore(c,-60,70,.95);c.restore();c.pop_group_to_source();c.paint_with_alpha(.85*(1-.5*S(t,59.2,60.6)))
    k=S(t,61.9,62.8)*(.65+.35*math.sin(t*4));schooner(c,W/2+30+900*(1-u),1562,1.12,t,0,k);c.restore();specks(c,t)
    if up>0:g=C.LinearGradient(0,0,0,760);g.add_color_stop_rgba(0,.72,.92,1,.50*up);g.add_color_stop_rgba(1,.72,.92,1,0);c.set_source(g);c.rectangle(0,0,W,760);c.fill()
    glow(c,'Much older',170,W/2,300,t,59.3,60.6,YL);glow(c,'Still standing',155,W/2,300,t,60.75,99,GR);lay(c,'The Tom Boy',120,W/2,450,t,61.3,99,-2);lay(c,'sank in 1880',88,W/2,560,t,61.7,99,-2);return f,c
CUT=[7.66,12.8,18.12,22.64,30.06,36.96,45.64,50.75,52.4,54.95,56.88]
SCN=[A,B,Cc,D,E_,F,G,H1,H1,H1,H1,I]
