exec(open('/home/claude/lib52.py').read())
HP=addm('hp',120,40,None,.9,46);G11=addm('gc11',200,40,None,1.,150,DAY,1.05,1.15);G13=addm('gc13',220,60,None,1.05,900,DAY,1.05,1.15);G15=addm('gc15',220,120,None,1.05,4200,DAY,1.05,1.1);NB=addm('neb',220,60,None,1.05,420,DAY,1.05,1.15)
AQ=smooth([(-103.0,43.2),(-101,43.5),(-99.2,43.1),(-98.0,42.6),(-97.3,41.6),(-96.9,40.9),(-97.6,40.4),(-99,40.2),(-99.7,39.6),(-99.4,38.6),(-97.6,38.2),(-97.9,37.5),(-99.3,37.2),(-99.6,36.3),(-100.2,35.5),(-101.2,34.9),(-101.2,33.5),(-101.3,32.2),(-102.4,31.9),(-103.4,32.8),(-103.7,34.3),(-103.3,35.3),(-103.4,36.3),(-103.2,37.2),(-102.9,38.3),(-103.5,39.4),(-103.6,40.3),(-104.7,41.0),(-105.1,41.7),(-104.3,42.5),(-103.0,43.2)],6)
APg=Pg(AQ).buffer(0);BLW=(50,140,255);GRN=(70,190,80)
GC=(-100.93,37.84);CEN,RD_=(-100.9465,37.7395),.00364      # one field: centre and radius in degrees of latitude (set from the picture)
if os.path.exists('/home/claude/s52/cen.json'):CEN,RD_=json.load(open('/home/claude/s52/cen.json'))
def ring(cen,r,a0=0,a1=360,n=90):k=math.cos(math.radians(cen[1]));return [(cen[0]+r*math.cos(math.radians(a))/k,cen[1]+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
def aq(c,cam,al,w=6,col=BLW,la=.8):area(c,cam,[AQ],col,al,w,la)
def eight(c,cam,al):[edge(c,cam,rings(sg(k),.01),5,al) for k in('SD','NE','WY','CO','KS','OK','NM','TX')]
def A(t):
    cam=zc(t,(0,-99.5,39.2,46,10,-4),(1.5,-100.2,38.4,120,16,-6),(2.6,GC[0],GC[1],800,24,-9),(5.4,GC[0]-.01,GC[1]-.03,1900,28,0),(6.7,CEN[0],CEN[1],34000,10,3),(7.9,CEN[0],CEN[1],38000,8,4),(9.17,CEN[0],CEN[1],6200,22,8));f=pm(cam,.25);c=ctx(f);usl(c,cam,.55*(1-S(t,1.6,2.4)));x,y,_=cam(-98.4,38.5);area(c,cam,rings(sg('KS'),.01),OG,.34*(1-S(t,1.7,2.3)),8,1-S(t,1.7,2.3));lay(c,'Kansas',150,clip(x,300,780),y,t,.45,1.75,-3)
    glow(c,'Green circles',160,W/2,330,t,3.5,4.95,GR);glow(c,'Thousands',185,W/2,330,t,5.05,6.1,WH);q=S(t,6.5,7.1)
    if q>0 and t<8:
        a,b=cam(CEN[0]-RD_/.79,CEN[1]),cam(CEN[0]+RD_/.79,CEN[1]);dim(c,(a[0],a[1]+260),(b[0],b[1]+260),q,YL)
    glow(c,'Half a mile wide',140,W/2,330,t,6.7,7.95,YL);glow(c,'Who made them?',150,W/2,330,t,8.05,9.17,WH);return f,c
def _red():
    from shapely.geometry import Point
    from shapely.ops import unary_union
    S_=APg.intersection(bx(-105,30,-96,38.6));o=[]
    for sd,n,r0 in((3,26,.52),(8,17,.34)):
        r=np.random.default_rng(sd);L=[]
        while len(L)<n:
            x,y=-103.6+4.2*r.random(),32.2+6.2*r.random()**1.25
            if S_.contains(Point(x,y)):L.append(Point(x,y).buffer(r0*(.5+.8*r.random())))
        g=unary_union(L).buffer(.18).buffer(-.18).intersection(S_);o.append((g,.36 if sd==3 else .34))
    return o
RED=_red()
def arm(c,cam,a,r=1.,w=16,al=1.):
    e=ring(CEN,RD_*r,a,a,1)[0];p,q=cam(*CEN),cam(*e);L=[(mix(p[0],q[0],i/8),mix(p[1],q[1],i/8)) for i in range(9)];path(c,L);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w+12);rgb(c,(10,20,30),.4*al);c.stroke();path(c,L);c.set_line_width(w);rgb(c,WH,al);c.stroke();[(c.new_path(),c.arc(*k,w*.95,0,7),rgb(c,(40,120,230),al),c.fill()) for k in L[2::2]];c.new_path();c.arc(p[0],p[1],w*1.7,0,7);rgb(c,(40,120,230),al);c.fill_preserve();c.set_line_width(7);rgb(c,WH,al);c.stroke()
def sweep(c,cam,a0,a1,col,al):L=[CEN]+ring(CEN,RD_*.98,a0,a1,60);area(c,cam,[L],col,al,0)
def B(t):
    if 11.7<t<15.18:
        f=bgd((96,170,226),(206,232,244));c=ctx(f);cloud(c,220+8*t,430,.8,0,.7);c.rectangle(0,1220,W,H);rgb(c,(108,82,54),1);c.fill();r=np.random.default_rng(2)
        for i in range(9):
            yy=1235+i*(26+i*8)
            for k in range(-2,30):x=k*(40+i*6)+(i%2)*20;h=(44+i*16);path(c,[(x,yy+h*.4),(x+5*math.sin(t*2+k),yy-h*.6)]);c.set_line_width(10+i*3);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,((74,150,60),(92,172,70),(62,132,52))[(i+k)%3],1);c.stroke()
        z=1+.05*S(t,11.7,15.2);pivot(c,W/2+30-30*(t-13.4),1330,1.12*z,t);glow(c,'A pipe on wheels',140,W/2,330,t,11.95,13.75,WH);return f,c
    cam=zc(t,(9.17,CEN[0],CEN[1],30000 if MT else 1600,14,8),(11.7,CEN[0],CEN[1],66000 if MT else 2400,24,0),(15.18,CEN[0],CEN[1],72000 if MT else 2600,26,-6),(17.2,CEN[0],CEN[1],80000 if MT else 2800,12,-2),(19.17,CEN[0],CEN[1],70000 if MT else 2600,6,0));f=pm(cam,.1);c=ctx(f);an=90-70*(t-9.17) if t<11.7 else 90-150*(t-15.18)
    if t>15.18:sweep(c,cam,an,min(90,an+170),(90,200,255),.34)
    arm(c,cam,an,S(t,11.2,11.7) if t<11.7 else 1.,18);glow(c,'Farmers',220,W/2,330,t,9.3,10.35,YL)
    if t<11.7:p=cam(*CEN);u=pop(t,10.75,.3);c.new_path();c.arc(p[0],p[1],(60+22*math.sin(t*7))*u,0,7);c.set_line_width(12);rgb(c,BL,u);c.stroke() if u>.02 else c.new_path();lay(c,'Water',120,p[0],p[1]+130,t,10.95,11.7,-3)
    glow(c,'Like a clock',165,W/2,330,t,15.3,17.0,WH)
    if t>17.2:
        k=S(t,17.3,18.2);gline(c,part([p for p in P(cam,ring(CEN,RD_,90,-270))],k),YL,14,1,k>=1);r=RD_*1.07;kx=math.cos(math.radians(CEN[1]));Q=[(CEN[0]+a*r/kx,CEN[1]+b*r) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];dash(c,P(cam,Q+Q[:1]),10,S(t,17.3,17.7))
        for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):x,y,_=cam(CEN[0]+a*r*.86/kx,CEN[1]+b*r*.86);lay(c,'dry corner',84,clip(x+40,300,780),y+70,t,18.0,99,-3) if (a,b)==(1,-1) else 0
    glow(c,'Round',240,W/2,330,t,18.2,19.17,YL);return f,c
def under(t,lv,sz=1.):                                     # cut through the ground, lv = water level 0 full .. 1 empty
    f=bgd((110,176,226),(214,234,240));c=ctx(f);c.rectangle(0,700,W,H);rgb(c,(126,92,60),1);c.fill()
    for i,(y,h,col) in enumerate(((700,60,(96,150,66)),(760,170,(150,110,72)),(930,140,(174,136,92)))):path(c,[(x,y+12*math.sin(x*.006+i*2)) for x in range(-20,W+60,40)]+[(W+20,H),(-20,H)],True);rgb(c,col,1);c.fill()
    Y=1050;path(c,[(x,Y+10*math.sin(x*.008)) for x in range(-20,W+60,40)]+[(W+20,1760),(-20,1760)],True);rgb(c,(206,180,130),1);c.fill();r=np.random.default_rng(9)
    y0=mix(1100,1640,lv);water(c,y0,t,(40,130,220),.62,6,1760)
    for i in range(420):x,y=r.random()*W,1070+r.random()*680;q=5+11*r.random();c.new_path();c.arc(x,y,q,0,7);v=.75+.4*r.random();rgb(c,(196*v,168*v,120*v) if y<y0 else (128*v,160*v,186*v),.95);c.fill()
    path(c,[(x,1760+14*math.sin(x*.01)) for x in range(-20,W+60,40)]+[(W+20,H+20),(-20,H+20)],True);rgb(c,(92,84,84),1);c.fill();return f,c,y0
def Cc(t):
    if t<22.5:
        cam=zc(t,(19.17,-101,37.9,330 if MT else 150,18,-4),(22.5,-101.1,37.9,250 if MT else 130,20,3));f=pm(cam,.3);m=S(t,19.4,20.2)*.55;h=f[...,:3].astype(np.float32);g=h.mean(2,keepdims=True)*np.float32([.55,.86,1.12]);f[...,:3]=(h*(1-m)+g*m).clip(0,255).astype(np.uint8);c=ctx(f);dust(c,t,.55);glow(c,'Dry land',200,W/2,330,t,19.35,20.6,OG);glow(c,'Where from?',185,W/2,330,t,20.8,22.5,WH);return f,c
    if t<26.6 or 29.7<t:
        lt=t;f,c,y0=under(t,.0);c.push_group();well(c,250,712,1.3);path(c,[(250,700),(250,1330)]);c.set_line_width(26);rgb(c,(70,84,100),1);c.stroke();path(c,[(250,1330),(250,700)]);c.set_dash((26,40),t*160);c.set_line_width(12);rgb(c,(120,210,255),1);c.stroke();c.set_dash([]);c.pop_group_to_source();c.paint_with_alpha(1-S(t,30.7,31.2))
        if t<26.6:pivot(c,690,712,.62,t);glow(c,'Under the ground',135,W/2,330,t,22.6,24.0,BL);lay(c,'Wet sand',120,650,1330,t,24.9,99,-2);lay(c,'and gravel',120,650,1460,t,25.7,99,-2)
        else:
            k=S(t,30.9,31.6);c.push_group();g=C.LinearGradient(0,0,0,760);g.add_color_stop_rgb(0,.55,.72,.86);g.add_color_stop_rgb(1,.93,.97,1);c.set_source(g);c.rectangle(0,0,W,712);c.fill();[mount(c,x,712,q) for x,q in((180,1.2),(860,1.35),(520,.95))];c.rectangle(0,690,W,60);rgb(c,(244,250,255),1);c.fill();rn=np.random.default_rng(5);[(c.new_path(),c.arc((x*W+30*math.sin(t+y*9))%W,(y+t*.12*(1+z))%1*720,3+5*z,0,7),rgb(c,WH,.9),c.fill()) for x,y,z in rn.random((90,3))];mammoth(c,W/2+60-26*(t-31),742,.95,t);c.pop_group_to_source();c.paint_with_alpha(k)
            glow(c,'Very old water',150,W/2,330,t,29.9,31.4,BL);glow(c,'Ice age',210,W/2,300,t,31.85,33.03,WH)
        return f,c
    cam=zc(t,(26.6,-101,40.3,84,6,-3),(29.7,-100.9,40.0,92,10,2));f=pm(cam,.2);c=ctx(f);usl(c,cam,.35);u=S(t,26.5,27.0);aq(c,cam,.42*u,9,BLW,u);eight(c,cam,.9*S(t,27.3,27.9));glow(c,'8 states',210,W/2,300,t,27.3,28.2,WH);glow(c,'Ogallala Aquifer',135,W/2,300,t,28.3,29.7,BL);return f,c
def D(t):
    if t<38.55:
        cam=zc(t,(33.03,-101,40.0,90,8,0),(35.4,-101.8,35.4,150,14,-4),(38.55,-101.8,35.2,165,16,2));f=pm(cam,.25);c=ctx(f);usl(c,cam,.5);k=S(t,34.6,35.3);aq(c,cam,.40,8,BLW,.9);[area(c,cam,rings(g_,.01),RE,o_*k,0) for g_,o_ in RED];r=np.random.default_rng(6);n=0
        while n<16:
            x,y=-103.4+4*r.random(),32.3+5*r.random()
            if not APg.contains(shape({'type':'Point','coordinates':(x,y)})):continue
            n+=1;p=cam(x,y);q=pop(t,35.5+n*.05,.25)
            if q>.02:
                path(c,[(p[0],p[1]),(p[0],p[1]-90*q)]);c.set_dash((14,12),t*90);c.set_line_width(13);rgb(c,(120,210,255),1);c.stroke();c.set_dash([]);dot(c,p,.9*q,col=BL)
        glow(c,'The problem',180,W/2,330,t,33.3,34.5,RE);bar(c,W/2,1500,'Out: fast',86,(214,50,44),t,36.2,99,-3);bar(c,W/2,1630,'In: slow',86,(40,120,220),t,37.3,99,-3);return f,c
    lv=S(t,38.8,41.2);f,c,y0=under(t,lv);well(c,250,712,1.3);path(c,[(250,700),(250,1720)]);c.set_line_width(26);rgb(c,(70,84,100),1);c.stroke();path(c,[(250,y0),(250,700)]);c.set_dash((26,40),t*160);c.set_line_width(12);rgb(c,(120,210,255),1);c.stroke();c.set_dash([]);pivot(c,700,712,.6,t)
    path(c,[(420,1100),(960,1100)]);c.set_dash((22,16));c.set_line_width(7);rgb(c,WH,.95);c.stroke();c.set_dash([]);lay(c,'Before',84,790,1050,t,38.8,99,-1);dim(c,(480,1100),(480,y0),S(t,38.9,39.3),YL) if y0>1130 else 0
    if t<43.0:n=int(round(mix(120,200,S(t,39.3,40.65))/5)*5);glow(c,f'{n}+ feet' if n>=200 else f'{n} feet',200,W/2,330,t,39.5,43.0,YL)
    q=pop(t,43.1,.35)
    if q>.02:tower20(c,760,1100,.9*q);glow(c,'20 stories',190,W/2,330,t,43.5,45.01,WH)
    return f,c
def E2(t):
    if t<47.95:
        cam=zc(t,(45.01,CEN[0],CEN[1],52000 if MT else 1800,18,-6),(47.95,CEN[0],CEN[1],66000 if MT else 2100,22,2));f=pm(cam,.1);c=ctx(f);a0=90-60*(t-45) if t<47.2 else 90-60*2.2;k=S(t,45.6,47.4);area(c,cam,[ring(CEN,RD_*.985)],(168,124,72),.86*k,0);arm(c,cam,a0,1,18);glow(c,'Water runs low',150,W/2,330,t,45.2,46.9,OG);glow(c,'Stop',260,W/2,330,t,47.2,47.95,RE);return f,c
    f=bgd((120,140,160),(200,210,210));c=ctx(f);[cloud(c,x+10*math.sin(t+i),y,q,.55,1) for i,(x,y,q) in enumerate(((200,560,1.6),(560,500,1.9),(900,580,1.6)))];rain(c,t,0,W,.75,640,1300,150);c.rectangle(0,1200,W,H);rgb(c,(176,140,80),1);c.fill()
    for i in range(10):
        yy=1230+i*(24+i*7)
        for k in range(-2,34):x=k*(36+i*5)+(i%2)*18;h=50+i*15;b=6*math.sin(t*2+k*.6);path(c,[(x,yy+h*.4),(x+b,yy-h*.6)]);c.set_line_width(7+i*2);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,((222,180,84),(206,160,66),(236,198,110))[(i+k)%3],1);c.stroke()
    farm(c,700,1130,.8,.3,t) if 0 else tm_(c,760,1210,1.25,lambda c:well(c,0,0,1.));glow(c,'Only rain',210,W/2,330,t,50.2,51.55,BL);glow(c,'New crops',185,W/2,330,t,48.8,50.1,YL);return f,c
def F(t):
    if t<54.75:
        cam=zc(t,(51.55,-101,37.6,92,8,0),(53.4,-99.6,41.4,190,14,-3),(54.75,-99.2,41.9,230,16,0));f=pm(cam,.25);c=ctx(f);usl(c,cam,.5);aq(c,cam,.22,6,BLW,.6);k=S(t,52.0,52.8);area(c,cam,rings(APg.intersection(sg('NE')),.01),BLW,.44*k,10,k);edge(c,cam,rings(sg('NE'),.01),7,k);x,y,_=cam(-99.7,41.5);lay(c,'Nebraska',140,clip(x,320,760),y,t,52.0,99,-3);glow(c,'Still there',185,W/2,330,t,53.8,54.75,BL);return f,c
    f,c,y0=under(t,.02);tree_(c,900,730,1.1);[cloud(c,x+10*math.sin(t+i),y,q,.45,1) for i,(x,y,q) in enumerate(((240,200,1.4),(620,170,1.6),(960,220,1.3)))];rain(c,t,0,W,.8,300,730,170)
    for i in range(16):x=50+i*66;k=((t*.7+i*.37)%1);path(c,[(x,740+k*300),(x,790+k*300)]);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(110,200,255),.95*math.sin(math.pi*k));c.stroke()
    glow(c,'Through the sand',135,W/2,1330,t,55.7,57.2,WH);return f,c
_r=np.random.default_rng(12);CS=[]
while len(CS)<620:
    x,y=-105.2+8.4*_r.random(),31.9+11.6*_r.random()
    if APg.contains(shape({'type':'Point','coordinates':(x,y)})):CS.append((x,y,_r.random()))
def G(t):
    cam=zc(t,(57.2,-100.9,40.2,84,6,3),(61,-100.9,39.8,90,10,0),(64.9,-101.1,39.2,97,12,-3));f=pm(cam,.2,.25);c=ctx(f);usl(c,cam,.45);aq(c,cam,.30*S(t,58.2,59.2),8,BLW,S(t,58.2,59.2));eight(c,cam,.25)
    for x,y,z in CS:
        p=cam(x,y);q=pop(t,57.25+z*.9,.25);south=clip((38.2-y)/5,0,1);d=S(t,60.4+z*2.2,60.8+z*2.2) if z<.25+.65*south and south>0 else 0;r=(7+5*z)*cam.z/90
        if q>.02:c.new_path();c.arc(p[0],p[1],r*q,0,7);rgb(c,tuple(int(mix(a,b,d)) for a,b in zip((96,214,96),(214,120,50))),1-.25*d);c.fill()
    glow(c,'A hidden map',165,W/2,330,t,58.3,60.0,BL);glow(c,'Some disappear',155,W/2,330,t,62.0,99,OG);return f,c
CUT=[9.17,11.7,15.18,19.17,22.5,26.6,29.7,33.03,38.55,45.01,47.95,51.55,54.75,57.2]
SCN=[A,B,B,B,Cc,Cc,Cc,Cc,D,D,E2,E2,F,F,G]
