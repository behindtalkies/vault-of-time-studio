exec(open('/home/claude/lib52.py').read())
M10=addm('nm10',160,40,None,.95,None,DAY);M12=addm('nm12',180,60,None,.95,None,M10);R14=addm('re14',180,60,None,.95,None,M10)
def rvv(n):
    o=[]
    for x in json.load(open('/home/claude/s2/ne/ne_10m_rivers_lake_centerlines.json'))['features']:
        if x['properties'].get('name')==n:g=x['geometry'];o+=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    return [[tuple(p[:2]) for p in L] for L in o if -100<L[0][0]<-80 and 28<L[0][1]<50 and len(L)>50]
_a=rvv('Mississippi');MSS=sorted(_a,key=lambda L:-L[0][1]);ALLM=[]
for L in MSS:ALLM+=(L if L[0][1]>L[-1][1] else L[::-1])
RIV=json.load(open('/home/claude/s52/riv55.json')) if os.path.exists('/home/claude/s52/riv55.json') else None
NMAD=(-89.53,36.59);FL=smooth([(-89.36,36.24),(-89.42,36.36),(-89.485,36.47),(-89.55,36.565),(-89.64,36.63)],8)
near=[p for p in ALLM if 35.9<p[1]<37.1]
LKE=smooth([(-89.36,36.47),(-89.33,36.44),(-89.35,36.40),(-89.38,36.37),(-89.41,36.35),(-89.43,36.38),(-89.41,36.42),(-89.39,36.46),(-89.36,36.47)],8)
LKS=RIV['lakes'] if RIV else LKS
if RIV:
    near=[tuple(p) for p in RIV['line']];n0,n1=near[0][1],near[-1][1];MR=[p for p in ALLM if not(min(n1,36.16)<p[1]<n0 )or p[0]>-89.0];i0=next(i for i,p in enumerate(ALLM) if p[1]<near[0][1] and p[0]<-89.0);i1=next(i for i,p in enumerate(ALLM) if p[1]<near[-1][1]);ALLM=ALLM[:i0]+near+ALLM[i1:]
    near=[p for p in ALLM if 35.6<p[1]<37.2]
BR,WA=(150,104,66),(60,150,255)
def rl(c,cam,t,w=14,al=1.,sp=170,L=None):
    Q=[(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in P(cam,L or ALLM)];gline(c,Q,BLU,w,al,core=(96,190,255));path(c,Q);c.set_dash((22,64),-(t*sp)%86);c.set_line_width(w*.5);rgb(c,WH,.9*al);c.stroke();c.set_dash([])
def heads(c,cam,L,t,d,al,s=34,n=7,col=WH):                 # chevrons that travel along the river; d = 1 with the flow, -1 against it
    Q=[p[:2] for p in P(cam,L)]
    if len(Q)<4 or al<=0:return
    D=[0]
    for a,b in zip(Q,Q[1:]):D.append(D[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    for i in range(n):
        k=((d*t*.16+i/n)%1);l=k*D[-1];j=min(len(Q)-2,max(0,int(np.searchsorted(D,l))-1));h=(l-D[j])/max(1e-6,D[j+1]-D[j]);x,y=mix(Q[j][0],Q[j+1][0],h),mix(Q[j][1],Q[j+1][1],h);j2=min(len(Q)-1,j+3);j0=max(0,j-3);a=math.atan2(Q[j2][1]-Q[j0][1],Q[j2][0]-Q[j0][0])+(0 if d>0 else math.pi)
        c.save();c.translate(x,y);c.rotate(a);path(c,[(-s*.7,-s),(s*.6,0),(-s*.7,s)]);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(s*.95);rgb(c,(10,20,40),.45*al*math.sin(math.pi*k)**.4);c.stroke_preserve();c.set_line_width(s*.62);rgb(c,col,al*math.sin(math.pi*k)**.4);c.stroke();c.restore()
Z1=1500 if MT else 420
def A(t):
    cam=zc(t,(0,-91.5,36.6,64,8,-4),(2.1,-90.6,35.6,84,10,-2),(4.6,-89.52,36.45,700 if MT else 300,20,2),(8.12,-89.48,36.50,Z1*1.15,28,6));f=pm(cam,.3);f=night(f,.62*S(t,2.3,3.2));f=shk_(f,t,5.5,.9,22);c=ctx(f);usl(c,cam,.4*(1-S(t,3.4,4.2)));zf=cam.z>380;rl(c,cam,t,14 if t<3.5 else 22,1,170 if t<5.6 else -260);k=S(t,5.5,5.9);heads(c,cam,near if t>3.6 else ALLM,t,1,1-k,30);heads(c,cam,near,t*1.6,-1,k,40,7,(255,120,110))
    lay(c,'Mississippi',120,390,1000,t,.3,2.0,-3);year(c,'1812',520,t,3.05,5.0);glow(c,'South',210,W/2,330,t,1.05,2.2,BL);glow(c,'Backward?',195,W/2,330,t,6.85,7.5,RE);glow(c,'How?',240,W/2,330,t,7.5,8.12,WH);return f,c
def B(t):
    cam=zc(t,(8.12,-90.1,36.6,150,10,0),(10.2,-89.8,36.4,330,16,-3),(13.6,-89.8,36.25,380,20,0),(16.13,-89.55,36.5,560 if MT else 440,24,3));f=night(pm(cam,.3),.42*S(t,12.6,13.6));Q=[((-90.0,35.75),10.65,1),((-89.75,36.25),11.0,2),((-89.5,36.48),11.35,3)]
    for (_,a,_2) in Q:f=shk_(f,t,a,.35,14)
    f=shk_(f,t,13.05,.8,20);c=ctx(f);usl(c,cam,.55);rl(c,cam,t,16,.9);x,y,_=cam(*NMAD);pin(c,x,y,1.0*pop(t,8.6,.3)*(1-S(t,10.4,10.6)));lay(c,'New Madrid',112,clip(x,320,760),y+80,t,8.75,10.4,-3)
    for (p,a,n) in Q:
        x,y,_=cam(*p)
        for j in range(3):
            k=((t-a)*.7-j*.25)
            if k>0:k%=1;c.new_path();c.arc(x,y,(20+210*k)*(1.3 if n==3 else 1.),0,7);c.set_line_width(12*(1-k)+2);rgb(c,RE if n==3 or t<12.6 else OG,.9*(1-k));c.stroke()
        q=pop(t,a,.25)
        if q>.02:c.new_path();c.arc(x,y,50*q,0,7);rgb(c,RE,1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();su,w,h=text(str(n),72,WH,XB)[:3];c.set_source_surface(su,x-w/2,y-h/2);c.paint()
    glow(c,'3 huge earthquakes',122,W/2,330,t,10.7,12.6,RE);glow(c,'Before sunrise',150,W/2,330,t,13.3,14.6,WH);year(c,'February 7, 1812',470,t,14.65,16.13);return f,c
def cut_(t,u,wv=0,y0=1010,sp=1):                            # side view of the river, u = how far the bed has stepped up
    f=bgd((26,40,74),(110,96,120));c=ctx(f);stars_(c,t,800,.7);[(path(c,[(x,900+40*math.sin(x*.007+k)) for x in range(-20,W+60,30)]+[(W+20,1100),(-20,1100)],True),rgb(c,(30+k*8,46+k*8,52),1),c.fill()) for k in range(2)]
    fx=600;h=230*u;S0=[(x,y0+(10+46*wv)*math.sin(x*.012+t*3.2*sp)+(30*wv)*math.sin(x*.021+t*4.1*sp)-(70*wv)*math.exp(-((x-(fx-(t*260)%760))/90.)**2)) for x in range(-20,W+40,12)]
    g=C.LinearGradient(0,y0,0,1500);g.add_color_stop_rgb(0,.22,.50,.74);g.add_color_stop_rgb(1,.06,.16,.34);path(c,S0+[(W+20,1700),(-20,1700)],True);c.set_source(g);c.fill();path(c,S0);c.set_line_width(9);rgb(c,(214,238,255),.95);c.stroke()
    BL_=[(-20,1420),(fx-90,1430),(fx,1430),(fx+30,1430-h),(W+20,1420-h),(W+20,H),(-20,H)];path(c,BL_,True);rgb(c,(126,92,62),1);c.fill();path(c,BL_[:5]);c.set_line_width(16);rgb(c,(176,136,92),1);c.stroke()
    for k,cc in enumerate(((104,74,52),(88,64,50))):
        for (x0,x1,d) in((-20,fx,0),(fx+30,W+20,h)):path(c,[(x0,1560+k*150-d),(x1,1560+k*150-d),(x1,1640+k*150-d),(x0,1640+k*150-d)],True);rgb(c,cc,1);c.fill()
    return f,c,S0,fx,h
def sy(S0,x):return float(np.interp(x,[p[0] for p in S0],[p[1] for p in S0]))
def C1(t):
    if t<18.3:
        cam=zc(t,(16.13,-89.50,36.45,Z1*.9,24,-3),(18.3,-89.50,36.50,Z1*1.5,30,3));f=night(pm(cam,.25),.30);c=ctx(f);rl(c,cam,t,24,1,170,near);u=S(t,16.15,17.0);Q=[p[:2] for p in P(cam,FL)];gline(c,part(Q,u),RE,15,1);lay(c,'The fault',100,790,860,t,16.9,99,-3);glow(c,'Under the river',145,W/2,330,t,16.9,18.3,RE);return f,c
    u=S(t,18.75,19.0)*.55+S(t,19.7,20.3)*.45;wv=S(t,21.0,22.0)
    if t<25.15:
        f,c,S0,fx,h=cut_(t,u,wv,1010,-1 if t>21.4 else 1);c._s.flush();f=shk_(f,t,18.7,.9,26);f=shk_(f,t,19.7,.7,18);c=ctx(f);gline(c,[(fx+15,1440),(fx-60,H+10)],RE,13,1)
        if 18.9<t<21.6:arrow(c,(860,1700),(860,1560),YL,46,S(t,19.0,19.3)*(1-S(t,21.3,21.6)))
        bx_=mix(620,780,S(t,18.3,21.5)) if t<21.7 else 780-230*(t-21.7);y=sy(S0,clip(bx_,0,W));y2=sy(S0,clip(bx_+90,0,W));c.save();c.translate(bx_,y+4);c.rotate(math.atan2(y2-y,90)*.8);boat(c,0,0,1.05,t);c.restore()
        if t>21.9:
            for i in range(3):k=((t*.9+i/3)%1);x=820-700*k;c.save();c.translate(x,1220);path(c,[(40,-46),(-30,0),(40,46)]);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(28);rgb(c,(255,130,110),math.sin(math.pi*k));c.stroke();c.restore()
        glow(c,'It slipped',190,W/2,330,t,18.6,19.65,RE);glow(c,'Pushed up',190,W/2,330,t,19.65,21.6,YL);glow(c,'Waves roll back',145,W/2,330,t,21.9,23.5,BL);glow(c,'The wrong way',155,W/2,330,t,23.6,25.15,RE);return f,c
    f=bgd((26,40,74),(110,96,120));c=ctx(f);stars_(c,t,800,.7);path(c,[(x,900+40*math.sin(x*.007)) for x in range(-20,W+60,30)]+[(W+20,1340),(-20,1340)],True);rgb(c,(30,46,52),1);c.fill();water(c,1000,t,(44,110,160),.95,8,1500,-20,560);path(c,[(560,1000),(590,1040),(600,1330),(560,1330)],True);rgb(c,(180,220,245),1);c.fill();water(c,1320,t,(36,96,150),.97,16,H);c.rectangle(-20,1005,582,330) if 0 else None
    path(c,[(-20,1160),(556,1150),(580,1340),(-20,1360)],True);rgb(c,(96,72,54),.9);c.fill()
    for i in range(46):k=((t*1.8+i*.137)%1);x=566+34*((i*.618)%1)+k*18;path(c,[(x,1010+k*320),(x,1050+k*320)]);c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,WH,.8*(1-.4*k));c.stroke()
    [splash(c,610+60*(i%3),1330,t%1.1+25,25+.0,.35) for i in range(2)];boat(c,300-40*(t-25.1),1010+6*math.sin(t*3),1.,t);glow(c,'Small waterfalls',145,W/2,330,t,25.55,27.06,WH);return f,c
def D(t):
    if t<31.9:
        cam=zc(t,(27.06,-91.5,38.0,62,6,2),(29.4,-91.2,37.8,66,8,0),(31.9,-89.7,36.6,210,16,-3));f=pm(cam,.3);c=ctx(f);usl(c,cam,.4);rl(c,cam,t,14,1);k=S(t,29.7,30.3);q=pop(t,28.9,.28)*(1-S(t,29.4,29.6));cross(c,W/2,900,220,q);glow(c,'All of it?',200,W/2,330,t,27.35,28.85,WH);glow(c,'No',300,W/2,330,t,28.9,29.6,RE)
        N=[p for p in ALLM if 36.1<p[1]<37.0];gline(c,[p[:2] for p in P(cam,N)],RE,20,k);x,y,_=cam(*NMAD);c.new_path();c.arc(x,y,(70+10*math.sin(t*7))*max(.01,k),0,7);c.set_line_width(12);rgb(c,WH,k);c.stroke();glow(c,'One part',190,W/2,330,t,29.9,30.75,YL);glow(c,'A short time',170,W/2,330,t,30.9,31.9,YL);return f,c
    f,c,S0,fx,h=cut_(t,1.,.9,1010,-1);boat(c,250,sy(S0,250)+4,1.0,t);
    for i in range(4):k=((t*.5+i/4)%1);x=820-680*k;c.save();c.translate(x,sy(S0,clip(x,0,W))-70);path(c,[(30,-34),(-22,0),(30,34)]);c.set_line_width(20);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(255,140,120),math.sin(math.pi*k));c.stroke();c.restore()
    for i in range(3):k=((t*.35+i/3)%1);x=180+640*k;path(c,[(x-26,1112),(x+18,1142),(x-26,1172)]);c.set_line_width(20);rgb(c,(130,210,255),.95*math.sin(math.pi*k)*S(t,33.6,34.2));c.stroke()
    lay(c,'waves',86,760,800,t,33.4,99,-3);lay(c,'river below',86,320,1290,t,33.9,99,-3);glow(c,'Or just the waves?',135,W/2,330,t,33.1,35.46,BL);return f,c
Z2=(1500,4000,6200) if MT else (420,520,620)
def E_(t):
    if t<39.6 or t>42.35:
        cam=zc(t,(35.46,-89.45,36.45,Z2[0],16,2),(39.6,-89.38,36.40,Z2[1],26,-3),(42.35,-89.38,36.40,Z2[1],26,-3),(44.84,-89.385,36.41,Z2[2],32,3));f=pm(cam,.25);f=shk_(f,t,38.6,.9,20);c=ctx(f);rl(c,cam,t,18,.9,170,near);k=S(t,38.5,39.5)
        if t<40:
            area(c,cam,LKS,BR,.55*S(t,37.3,37.9),8,S(t,37.3,37.9));p=cam(-89.385,36.41);[arrow(c,(p[0]+d,p[1]-170),(p[0]+d,p[1]-50+18*math.sin(t*6)),YL,34,S(t,38.6,38.9)) for d in(-110,110)];lay(c,'Tennessee',110,clip(cam(-89.30,36.30)[0],350,740),clip(cam(-89.30,36.30)[1],1150,1500),t,37.65,99,-3);glow(c,'The land changed',142,W/2,330,t,35.8,37.4,WH);glow(c,'It sank',220,W/2,330,t,38.65,39.6,RE)
        else:
            area(c,cam,LKS,(40,130,220),.72,11,1);glow(c,'A new lake',185,W/2,330,t,42.45,43.6,BL);lay(c,'Reelfoot Lake',120,W/2,1420,t,43.6,99,-3)
        return f,c
    f=bgd((120,150,170),(214,214,196));c=ctx(f);k=S(t,40.3,42.2);c.rectangle(0,1380,W,H);rgb(c,(92,84,58),1);c.fill();[cyp(c,x,y,q*.8,.95,1) for x,y,q in((90,1400,1.2),(330,1390,1.05),(560,1400,1.25),(800,1390,1.1),(1010,1400,1.2))];r=0
    for x,y,q in((200,1520,1.6),(700,1540,1.7),(980,1560,1.5)):cyp(c,x,y,q,1.,1)
    water(c,mix(1640,1180,k),t,(46,104,120),.80,9);glow(c,'Blocked creek',160,W/2,330,t,39.75,40.75,OG);glow(c,'A drowned forest',140,W/2,330,t,40.95,42.35,BL);return f,c
RFT=smooth([(-88.6,37.6),(-89.4,36.7),(-90.1,35.9),(-90.9,35.0),(-91.7,34.2)],10)
def F(t):
    cam=zc(t,(44.84,-104,38.6,24,6,0),(48.2,-103,38.0,26,8,-2),(50.6,-90.2,35.9,150,16,0),(55.54,-90.2,35.9,176,20,3));f=pm(cam,.3);c=ctx(f);usl(c,cam,.4*(1-S(t,49,50)));k=S(t,45.1,45.6)*(1-S(t,48.4,49));x,y,_=cam(*NMAD);c.new_path();c.arc(x,y,(44+12*math.sin(t*6))*max(.01,k),0,7);c.set_line_width(12);rgb(c,RE,k);c.stroke()
    E1=[(-109,23),(-114.8,31.8),(-118.7,34.8),(-122.5,37.7),(-124.4,40.3),(-126.5,44),(-127.5,48.5),(-130,51.5)];gline(c,[p[:2] for p in P(cam,E1)],OG,10,k);lay(c,'Plate edge',78,260,clip(cam(-119,41.4)[1],600,1200),t,45.6,48.2,-3);glow(c,'Why here?',200,W/2,330,t,45.1,47.0,WH);glow(c,'A clue below',165,W/2,330,t,47.3,48.9,YL)
    if t>49.4:
        w=.62*S(t,50.7,52.6)*(1-.80*S(t,53.9,54.8));Q=[]
        for s_ in(1,-1):Q.append([(p[0]+s_*w*.5*(1+.25*math.sin(i*1.3)),p[1]+s_*-.32*w) for i,p in enumerate(RFT)])
        A_=[(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in P(cam,Q[0])];B_=[(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in P(cam,Q[1])];path(c,A_+B_[::-1],True);g=C.LinearGradient(300,300,800,1500);g.add_color_stop_rgba(0,.98,.40,.12,.92);g.add_color_stop_rgba(1,.62,.10,.06,.92);c.set_source(g);c.fill();[gline(c,L,(255,170,60),7,S(t,49.6,50.4)) for L in(A_,B_)]
        q=S(t,51.0,51.5)*(1-S(t,52.8,53.1));m=cam(-90.3,35.9);[arrow(c,(m[0]+d*150,m[1]+d*110*.6),(m[0]+d*(300+24*math.sin(t*5)),m[1]+d*(200+14*math.sin(t*5))*.6),WH,40,q) for d in(-1,1)]
    glow(c,'Hundreds of millions',118,W/2,300,t,48.95,50.75,WH);lay(c,'of years ago',100,W/2,445,t,48.95,50.75,-3);glow(c,'Almost split',175,W/2,330,t,51.2,52.7,OG);glow(c,'Then it stopped',150,W/2,330,t,52.9,53.8,WH);glow(c,'A weak place',165,W/2,330,t,54.2,55.54,RE);return f,c
_r=np.random.default_rng(21);DOT=[]
for i in range(200):
    k=_r.random();a,b=((-90.35,35.45),(-89.75,36.25)) if k<.5 else ((-89.42,36.22),(-89.6,36.62)) if k<.85 else ((-89.6,36.6),(-89.2,36.95));u=_r.random();DOT.append((mix(a[0],b[0],u)+_r.normal(0,.05),mix(a[1],b[1],u)+_r.normal(0,.04),_r.random(),_r.random()))
def G(t):
    cam=zc(t,(55.54,-89.85,36.15,330,14,3),(58.5,-89.85,36.1,400,18,0),(61.69,-89.8,36.15,450,20,-3));f=night(pm(cam,.3),.30);c=ctx(f);rl(c,cam,t,14,.7)
    for x,y,z,w in DOT:
        p=cam(x,y);q=pop(t,55.7+z*3.2,.22)
        if q>.02:
            c.new_path();c.arc(p[0],p[1],(9+8*w)*q,0,7);rgb(c,(255,90,60),.95);c.fill_preserve();c.set_line_width(3);rgb(c,WH,.9);c.stroke();k=(t-55.7-z*3.2)*1.2
            if k<1:c.new_path();c.arc(p[0],p[1],20+70*k,0,7);c.set_line_width(5);rgb(c,(255,150,110),1-k);c.stroke()
    n=int(round(mix(140,200,S(t,56.2,57.4))/5)*5);glow(c,'Still moving',175,W/2,330,t,55.75,57.0,RE);glow(c,f'{n} a year',190,W/2,330,t,57.2,59.4,YL);glow(c,'Most go unnoticed',132,W/2,330,t,60.1,61.69,WH)
    rr_(c,90,1470,780,230,26);rgb(c,(250,248,240),.95);c.fill();Q=[(110+i*6.2,1585+((26*math.sin(i*.9+t*20)+34*math.sin(i*2.1+t*31))*(.18+.82*math.exp(-(((i*6.2+t*190)%520-260)/70.)**2)))) for i in range(120)];path(c,Q);c.set_line_width(6);rgb(c,(200,40,36),1);c.stroke();return f,c
def I(t):
    cam=zc(t,(61.69,-89.9,35.8,170,12,-3),(63.6,-89.44,36.43,Z2[0]*.8,20,0),(66.0,-89.395,36.415,Z2[1]*1.1,30,4));f=pm(cam,.25);c=ctx(f);rl(c,cam,t,18,1,170,ALLM if t<63 else near);heads(c,cam,ALLM if t<63 else near,t,1,1-S(t,63.4,63.9),32);k=S(t,63.3,63.8);area(c,cam,LKS,(50,150,240),.72*k,12,k);glow(c,'South again',185,W/2,330,t,62.1,63.3,BL);lay(c,'Reelfoot Lake',116,W/2,1430,t,63.8,99,-3);glow(c,'Still there',200,W/2,330,t,64.95,99,YL);return f,c
CUT=[8.12,16.13,18.3,25.15,27.06,31.9,35.46,39.6,42.35,44.84,55.54,61.69]
SCN=[A,B,C1,C1,C1,D,D,E_,E_,E_,F,G,I]
