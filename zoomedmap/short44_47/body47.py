exec(open('/home/claude/t3dw.py').read());exec(open('/home/claude/lib44.py').read());exec(open('/home/claude/v39/plane.py').read());exec(take(38,'snowf','sun'))
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150);WT=zlay('/home/claude/v47/T.png',-107.55,43.0,8,130)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,DAY,WT],al=[1,lz(cam,12,18),lz(cam,16,26),lz(cam,70,110)],bg=(90,120,140),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
_z=np.load('/home/claude/v47/Z.npy');_z=np.ascontiguousarray((.55*_z+.45*cv2.GaussianBlur(_z,(0,0),1.6)).astype(np.float32));_tx=cv2.imread('/home/claude/v47/T.png').astype(np.float32);_tx=np.clip(_tx*1.12,0,255).astype(np.uint8);W3=P3(_z,_tx,1/85.,np.zeros_like(_z),haze=(226,204,180),sky=((190,124,58),(232,212,190)))
_mf=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2
w3=lambda lo,la:((lo+180)/360*65536-11935,_mf(la)*65536-23454)
WY=sg('WY');rWY=rings(WY);WYc,UKc=(255,190,40),(80,150,255)
_bd=[(-111.05,45),(-104.05,45),(-104.05,41),(-111.05,41),(-111.05,45)];BD3=[w3(mix(a[0],b[0],k/60),mix(a[1],b[1],k/60)) for a,b in zip(_bd,_bd[1:]) for k in range(60)]
def d3(t,k,sc=1.,hz=(900,2100),bord=1):
    q=W3.view(*K(t,*k));q.zs=W3.zs*sc;f=q.draw(t,hz=hz);c=ctx(f)
    if bord>0:
        for L in q.line(BD3,up=60,slack=1.10):gline(c,[p[:2] for p in L],WYc,8,.9*bord)
    return q,f,c
UK=[]
for x in json.load(open('/home/claude/s2/ne/ne_10m_admin_0_countries_lakes.json'))['features']:
    if x['properties'].get('ADM0_A3')=='GBR':UK=rings(shape(x['geometry']).buffer(0).simplify(.01),.02)
def moved(R_,la0,lo0,lat,lon):                          # same real size at another place
    k=math.cos(math.radians(la0))/math.cos(math.radians(lat));m0,m1=my(la0),my(lat);inv=lambda m:math.degrees(2*math.atan(math.exp(math.radians(m)))-math.pi/2);return [[(lon+(x-lo0)*k,inv(m1+(my(y)-m0)*k)) for x,y in L] for L in R_]
UKm=moved(UK,54.6,-3.0,43.0,-97.6)
def A(t):
    if t<2.92:
        cam=zc(t,(0,-103.0,43.0,51,10,-2),(2.92,-102.6,43.0,54,6,0));f=pm(cam,.1);c=ctx(f);states(c,cam,.3);area(c,cam,rWY,WYc,.55,10);u=S(t,1.0,1.7);area(c,cam,UKm,UKc,.65*u,7,u);x,y,_=cam(-107.55,43);lay(c,'Wyoming',84,x,y,t,-.2,99,-3);x,y,_=cam(-97.9,42.0);lay(c,'UK',104,x,y,t,1.3,99,-3);x,y,_=cam(-107.55,40.45);lay(c,'98,000 sq mi',74,clip(x,250,900),y+20,t,.5,99,-3);x,y,_=cam(-97.6,38.7);lay(c,'94,000 sq mi',74,clip(x,250,815),y+10,t,1.6,99,-3);glow(c,'Bigger than the UK',125,W/2,330,t,.55,2.92,YL);return f,c
    if t<5.6:
        cam=zc(t,(2.92,-107.5,43,95,12,0),(5.6,-107.5,43,102,8,0));f=pm(cam,.1,.45);c=ctx(f);area(c,cam,rWY,WYc,.18,6);k=S(t,3.2,4.6)
        for x,n,hh,cc,s_ in((310,588,700,WYc,'Wyoming'),(770,673,801,RE,'Boston')):
            h_=hh*k*(1 if x<500 else 1);c.rectangle(x-150,1500-h_,300,h_+.01);rgb(c,cc,.92);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke()
            for i in range(int(h_//118)):
                for j in range(3):person(c,x-92+j*92,1492-i*118,.36,((230,90,70),(60,130,220),(70,160,100))[(i+j)%3],(40,28,24),0,(i*2+j)%2)
            lay(c,f'{int(n*k)},000',88,x,1500-h_-62,t,3.2,99,0);lay(c,s_,92,x,1572,t,2.95,99,0)
        glow(c,'Fewer than Boston',128,W/2,330,t,4.4,5.6,RE);lay(c,'(2024)',64,W/2,1660,t,4.4,99,0);return f,c
    q,f,c=d3(t,((5.6,1250,1960,1560,1250,600,800,110),(7.11,1250,1900,1450,1250,600,820,110)),2.4,(2600,4200));glow(c,'So empty?',185,W/2,330,t,5.85,7.11,WH);return f,c
TR=[(-103.0,41.75),(-104.05,42.0),(-104.55,42.2),(-105.4,42.75),(-106.3,42.85),(-107.1,42.5),(-108.0,42.45),(-108.9,42.35),(-109.6,41.9),(-110.3,41.75),(-111.05,42.1),(-111.7,42.6)]
TRs=smooth(TR,16)
def B(t):
    cam=zc(t,(7.11,-106.0,42.6,130,34,5),(11.0,-107.3,42.7,122,32,0),(14.8,-107.9,42.6,132,32,-3),(16.73,-109.5,42.4,150,32,-5));f=pm(cam,.4);c=ctx(f);area(c,cam,rWY,WYc,.10,8);L=[p[:2] for p in P(cam,TRs)];dash(c,part(L,S(t,8.6,10.6)),12)
    n=len(L)
    for i in range(9):
        v=(t-8.8-.62*i)*.17
        if 0<v<1:j=min(n-2,int(v*(n-1)));fr=v*(n-1)-j;x,y=mix(L[j][0],L[j+1][0],fr),mix(L[j][1],L[j+1][1],fr);wagon(c,x,y+8,.42*min(1,v*12),t+i)
    x,y,_=cam(-107.5,44.1);lay(c,'Wyoming',120,x,y,t,7.2,99,-3);glow(c,'Hundreds of thousands',112,W/2,330,t,9.9,12.6,YL);glow(c,'To Oregon + California',108,W/2,330,t,12.7,14.8,WH);glow(c,'Kept going',185,W/2,330,t,15.1,16.73,RE);return f,c
def Cc(t):
    s_=mix(.12,1.,S(t,17.2,18.6));k=S(t,21.4,22.4);q,f,c=d3(t,((16.73,1250,1940,1520,1250,600,800,110),(20.9,1200,1660,1050,1200,600,900,150),(24.3,1040,1400,640,1000,560,1050,240)),s_*mix(3.2,1.8,S(t,20,24)),(2300,3900))
    if k>0:a=f[...,:3].astype(np.float32);g=a.mean(2,keepdims=True);c._s.flush();f[...,:3]=(a*(1-.62*k)+np.clip(g*.72*np.float32([1.10,1.0,.93])+np.float32([88,76,66]),0,255)*.62*k).astype(np.uint8);c=ctx(f)
    glow(c,'1. High',210,W/2,300,t,16.9,18.9,YL);glow(c,'6,000+ feet',180,W/2,300,t,19.0,21.35,WH);glow(c,'Short summers',145,W/2,300,t,21.5,22.7,(255,190,60));glow(c,'Early frost',170,W/2,300,t,22.9,24.3,(90,180,255));return f,c
_ck=[None]
def _crk():                                              # dried mud cells, flattened by perspective
    if _ck[0] is None:
        r=np.random.default_rng(12);S_=cv2.Subdiv2D((-600,-100,2400,1300))
        for i in range(13):
            for j in range(9):S_.insert((float(-300+i*140+r.random()*100),float(j*120+r.random()*90)))
        F_,_=S_.getVoronoiFacetList([]);o=[]
        for f_ in F_:
            q_=[]
            for x,y in f_:v=clip(y/1100,0,1.2);q_.append((W/2+(x-W/2)*(.62+.62*v),1470+470*v**1.35))
            o.append(q_)
        _ck[0]=o
    return _ck[0]
def D(t):
    if t<28.05:
        q,f,c=d3(t,((24.3,980,1330,300,1000,300,1250,470),(28.05,1060,1280,285,1080,300,1250,480)),1.05,(800,1900));hx=[(x,q(*w3(*p),900)) for x,p in((0,(-110.3,43.9)),(1,(-109.6,43.6)),(2,(-109.4,44.4)))]
        for i in range(5):
            u=(t*.17+i*.2)%1;x=mix(-160,560,u);y=520+70*math.sin(i*2.3);al=min(1,(1-u)*4,u*6)
            if x>210:c.save();c.push_group();[(path(c,[(x-90+j*22,y+60+((t*420+j*71+i*37)%330)),(x-96+j*22,y+60+((t*420+j*71+i*37)%330)+34)]),c.set_line_width(6),rgb(c,(210,232,255),.9),c.stroke()) for j in range(9)];c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
            c.push_group();cloud(c,x,y,mix(1.25,.45,max(0,u-.4)/.6),.25+.4*u,1);c.pop_group_to_source();c.paint_with_alpha(al)
        sun(c,880,560,pop(t,26.9,.3)*.95,t);glow(c,'2. Dry',220,W/2,300,t,24.5,26.2,(255,150,40));glow(c,'Mountains catch it',122,W/2,300,t,26.35,28.05,BL);return f,c
    q,f,c=d3(t,((28.05,1130,930,150,1170,420,1250,520),(33.82,1190,860,135,1200,420,1250,520)),1.0,(700,1700),0);tk_=.22+.04*math.sin(t*3);f[...,:3]=cv2.addWeighted(f[...,:3],1-tk_,np.full((H,W,3),(110,176,226),np.uint8),tk_,0);c=ctx(f);dust(c,t,.6);sun(c,840,620,1.35,t)
    y0=1470;path(c,[(-20,y0),(W+20,y0),(W+20,H+20),(-20,H+20)],True);g=C.LinearGradient(0,y0,0,H);g.add_color_stop_rgb(0,.80,.64,.42);g.add_color_stop_rgb(1,.66,.48,.28);c.set_source(g);c.fill()
    for F_ in _crk():path(c,F_,True);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(7);rgb(c,(104,70,40),.9);c.stroke()
    k=pop(t,29.6,.35)
    if k>.02:                                            # rain gauge
        c.save();c.translate(540,1330);c.scale(k*1.15,k*1.15);h_=122*S(t,29.9,30.8);rr_(c,-92,-420,184,470,22);rgb(c,(235,246,252),.55);c.fill();c.rectangle(-84,42-h_,168,h_+.01);rgb(c,(40,140,255),.95);c.fill();rr_(c,-92,-420,184,470,22);c.set_line_width(11);rgb(c,WH,1);c.stroke()
        for i in range(1,9):path(c,[(92,42-i*50),(60 if i%2 else 36,42-i*50)]);c.set_line_width(7);rgb(c,WH,1);c.stroke()
        c.restore();lay(c,'10 in',74,790,1330+48-150*1.15,t,30.0,99,0)
    glow(c,'Under 10 inches',140,W/2,300,t,29.7,31.3,BL);glow(c,'Dry as a desert',145,W/2,300,t,31.45,33.82,(255,150,40));return f,c
_sk=[None]
def wsky():
    if _sk[0] is None:
        y=np.linspace(0,1,H)[:,None,None];n=cv2.resize(np.random.default_rng(5).normal(0,1,(24,14)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)[...,None];_sk[0]=np.dstack([(np.float32([176,150,132])*(1-y)+np.float32([232,224,216])*y+n*5).clip(0,255).astype(np.uint8),np.full((H,W),255,np.uint8)])
    return np.ascontiguousarray(_sk[0].copy())
@SC
def truck(c,t=0,col=(200,46,40)):
    c.rectangle(-330,-268,430,206);rgb(c,(246,247,250),1);c.fill_preserve();c.set_line_width(8);rgb(c,(90,100,118),1);c.stroke();[(path(c,[(-330+k*48,-262),(-330+k*48,-68)]),c.set_line_width(3),rgb(c,(196,204,216),1),c.stroke()) for k in range(1,9)];c.rectangle(-336,-62,560,18);rgb(c,(54,58,68),1);c.fill()
    path(c,[(112,-60),(112,-232),(178,-232),(222,-150),(300,-136),(304,-60)],True);rgb(c,col,1);c.fill_preserve();c.set_line_width(8);rgb(c,(90,20,18),1);c.stroke();path(c,[(150,-214),(174,-214),(204,-152),(150,-152)],True);rgb(c,(150,206,232),1);c.fill();path(c,[(118,-236),(118,-290)]);c.set_line_width(12);rgb(c,(180,186,196),1);c.stroke()
    for x in(-280,-214,130,254):c.new_path();c.arc(x,-34,36,0,7);rgb(c,(30,32,38),1);c.fill();c.new_path();c.arc(x,-34,16,0,7);rgb(c,(190,196,206),1);c.fill()
def back(c,t,u):                                        # truck from behind, blown onto its side
    sw=.05*math.sin(t*7)*(1-u)*S(t,39.6,40.4)+.10*S(t,40.2,40.6)*(1-u);a=sw+1.50*u*u;hw=190;c.save();c.save();c.translate(560-40*u,1640);c.scale(1,.16);c.new_path();c.arc(0,0,300+80*u,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();c.translate(560+hw-300*u,1640);c.rotate(a);c.translate(-hw,0)
    for x in(-150,-96,96,150):rr_(c,x-28,-92,56,96,12);rgb(c,(28,30,36),1);c.fill()
    c.rectangle(-hw,-110,2*hw,26);rgb(c,(60,64,74),1);c.fill();rr_(c,-hw,-560,2*hw,456,14);rgb(c,(244,246,250),1);c.fill_preserve();c.set_line_width(10);rgb(c,(96,106,124),1);c.stroke();path(c,[(0,-556),(0,-108)]);c.set_line_width(7);c.stroke()
    for x in(-120,-60,60,120):path(c,[(x,-540),(x,-122)]);c.set_line_width(6);rgb(c,(160,168,182),1);c.stroke();c.rectangle(x-16,-320,32,14);rgb(c,(110,118,132),1);c.fill()
    for x in(-164,164):c.rectangle(x-18,-104,36,16);rgb(c,(240,50,40),1);c.fill();c.rectangle(x-14,-552,28,12);c.fill()
    c.restore()
def E_(t):
    if t<39.45:
        q,f,c=d3(t,((33.82,600,985,300,1250,825,1250,440),(36.6,690,955,240,1250,815,1250,440),(39.45,780,920,195,1300,825,1250,450)),1.7,(900,2000),0);k=S(t,37.4,38.2)
        G_=q(*w3(-108.2,42.15),300);gx,gy=(clip(G_[0],380,700),clip(G_[1],640,900)) if G_ else (540,760)
        for i in range(44):
            a=RD[i];u=(t*(.42+.25*a[2])+a[0])%1;L=[]
            for s_ in np.linspace(0,.20,10):
                v=min(1,u+s_);w_=(1-v)**1.5;x0=-250+a[1]*1580;L.append((gx+(x0-gx)*w_+(a[1]-.5)*120+10*math.sin(v*9+t*3+i),mix(1980,gy,v**.62)))
            path(c,L);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width((5+15*(1-u))*(.6+.6*a[2]));rgb(c,(240,250,255),.95*k*math.sin(u*3.1)**.7);c.stroke()
        for lo,la,s_,a_,b_,up in((-109.2,42.85,'Wind River Range',35.0,36.5,600),(-106.5,41.35,'Medicine Bow Mts.',35.0,36.5,600),(-108.2,42.15,'The gap',35.6,38.1,0)):
            p=q(*w3(lo,la),up)
            if p:lay(c,s_,72 if up else 110,clip(p[0],350,700),clip(p[1]+(-30 if up else 190),520,1500),t,a_,b_,-3)
        glow(c,'3. Wind',215,W/2,300,t,34.0,35.7,(120,210,255));glow(c,'Like a tunnel',160,W/2,300,t,38.0,39.45,WH);return f,c
    f=wsky();c=ctx(f);[mount(c,x,1150,q,.75) for x,q in((120,1.1),(520,1.5),(940,1.2))];path(c,[(-20,1140),(W+20,1140),(W+20,H+20),(-20,H+20)],True);rgb(c,(226,232,238),1);c.fill();path(c,[(500,1140),(580,1140),(1120,H+20),(-40,H+20)],True);rgb(c,(74,78,88),1);c.fill();[(path(c,[(540-3-14*v,1140+780*v),(540+3+14*v,1140+780*v),(540+3+14*v*1.25,1140+780*v+90*v),(540-3-14*v*1.25,1140+780*v+90*v)],True),rgb(c,(255,214,70),1),c.fill()) for v in [(((j/7+t*.9*(1-S(t,40.5,41.2))-0)%1)**2) for j in range(7)] if v>.01]
    u=S(t,40.55,41.3);x=mix(330,560,S(t,39.45,41.2));back(c,t,u)
    if u>.9:[(c.new_path(),c.arc(500+j*90,1640,60+70*S(t,41.2,41.9)*(.6+.4*RD[j][0]),0,7),rgb(c,WH,.45*(1-S(t,41.5,42.4))),c.fill()) for j in range(6)]
    for i in range(34):
        a=RD[i];v=(t*(1.3+.9*a[2])+a[0])%1;X=-300+v*1700;Y=420+a[1]*1300;path(c,[(X,Y),(X+130+170*a[3],Y+16*math.sin(t*3+i))]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(5+7*a[2]);rgb(c,WH,.75);c.stroke()
    snowf(c,t*2.2,.8,120);k=pop(t,41.75,.3)
    if k>.02:c.save();c.translate(W/2,860);c.scale(k,k);rr_(c,-330,-120,660,240,26);rgb(c,(230,60,40),1);c.fill_preserve();c.set_line_width(14);rgb(c,WH,1);c.stroke();[(lambda s_,yy,z:(lambda r_:(c.set_source_surface(r_[0],-r_[1]/2,yy-r_[2]/2),c.paint()))(text(s_,z,WH,XB)[:3]))(s_,yy,z) for s_,yy,z in(('ROAD',-46,92),('CLOSED',52,104))];c.restore()
    glow(c,'Tips trucks over',135,W/2,300,t,40.0,42.86,RE);return f,c
FG="999999989565366898401001143123154101 999999998452468899950000111123311020 999799998448988778896100224114211240 987389995249846698899301444101111125 998889986534799777789601551000001114 989999998415788868766301462001212310 977999999956788689742400230001321221 888999898656466888824521210001352122 869999642011013445535535410013542112 869999972100001666537656631105743321 999898992211153787667686342201334211 699634992001122875333453243210122111 499443486222254888554431021110000000 399477568996578898867642110100000000 799447887998678878886655432101000100 799888999888888867777656764331134000 598879998999999999886776744453113110 467889996999999998876555401432211000 676988989877787766666664421223200000 885656566555665675655543313222300000 765665555466666666565422412111000000 446666665656666777766548951010000000 243278867888779999558427951125010000 014777979889999986378976983101000000".split()   # share of federal land in each cell (0-9), measured on the BLM surface management map
_rq=np.random.default_rng(16);CELL=[]
for j in range(24):
    for i in range(36):
        for k in _rq.permutation(9)[:int(FG[j][i])]:CELL.append((i*3+k%3,j*3+k//3))
def F(t):
    cam=zc(t,(42.86,-107.55,43.0,118,18,-2),(48.18,-107.55,43.0,130,8,0));f=pm(cam,.2,.15);c=ctx(f);area(c,cam,rWY,WYc,.10,10);u=S(t,43.5,45.2)*1.25;c.new_path()
    for i,j in CELL:
        if i/108.+.15*math.sin(j*.35)*.5+.12<u*1.05:
            a,b=-111.05+7*i/108,45-4*j/72;Q=[cam(a,b),cam(a+7/108,b),cam(a+7/108,b-4/72),cam(a,b-4/72)];c.move_to(*Q[0][:2]);[c.line_to(*p[:2]) for p in Q[1:]];c.close_path()
    c.set_fill_rule(C.FILL_RULE_WINDING);rgb(c,(40,205,95),.74);c.fill();area(c,cam,rWY,WYc,.0,10)
    lay(c,'48%',250,W/2,1500,t,44.7,99,-3);glow(c,'4. Federal land',140,W/2,330,t,43.05,45.3,GR);glow(c,'Stays open',175,W/2,330,t,46.5,48.18,WH);return f,c
RR=[(-103.6,41.13),(-104.82,41.14),(-105.59,41.31),(-105.97,41.74),(-106.2,41.9),(-106.8,41.85),(-107.24,41.79),(-107.98,41.67),(-108.7,41.65),(-109.2,41.59),(-109.46,41.53),(-110.1,41.55),(-110.55,41.4),(-110.96,41.27),(-111.4,41.1)]
RRs=smooth(RR,12)
@SC
def loco(c,t=0):                                          # steam engine, faces left
    c.save();c.scale(-1,1);c.rectangle(-150,-120,110,96);rgb(c,(36,42,54),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke();c.rectangle(-160,-134,132,18);rgb(c,(200,46,40),1);c.fill();c.rectangle(-126,-104,56,40);rgb(c,(160,210,232),1);c.fill();c.rectangle(-42,-92,176,62);rgb(c,(46,54,70),1);c.fill_preserve();rgb(c,WH,1);c.stroke();c.rectangle(86,-138,26,48);rgb(c,(36,42,54),1);c.fill_preserve();c.stroke() if 0 else None;c.new_path();path(c,[(74,-156),(124,-156),(112,-134),(86,-134)],True);rgb(c,(200,46,40),1);c.fill();path(c,[(134,-34),(180,4),(134,4)],True);rgb(c,(200,46,40),1);c.fill()
    for x,r in((-110,28),(-44,28),(30,22),(86,22)):
        c.new_path();c.arc(x,-4-r+22,r,0,7);rgb(c,(200,46,40),1);c.fill_preserve();c.set_line_width(7);rgb(c,(24,28,36),1);c.stroke();[(path(c,[(x,-4-r+22),(x+r*math.cos(a+t*8),-4-r+22+r*math.sin(a+t*8))]),c.set_line_width(4),c.stroke()) for a in np.arange(5)*1.256]
    c.restore()
def G(t):
    cam=zc(t,(48.18,-107.5,42.3,122,24,-3),(51.6,-106.6,41.9,140,24,0),(54.2,-107.9,41.9,140,24,2),(57.87,-107.6,42.2,126,20,0));f=pm(cam,.3);c=ctx(f);area(c,cam,rWY,WYc,.10,9);L=[p[:2] for p in P(cam,RRs)];u=S(t,49.7,51.0)
    if u>0:Q=part(L,u);gline(c,Q,(255,90,60),13);path(c,Q);c.set_dash((5,17));c.set_line_width(30);c.set_line_cap(C.LINE_CAP_BUTT);rgb(c,WH,.85);c.stroke();c.set_dash([])
    k=S(t,55.0,55.6)
    for n_,lo,la,a,dy in(('Cheyenne',-104.82,41.14,51.83,96),('Laramie',-105.59,41.31,52.44,-150),('Rawlins',-107.24,41.79,53.05,-176),('Rock Springs',-109.2,41.59,53.74,100)):
        x,y,_=cam(lo,la);q=pop(t,a,.3);c.new_path();c.arc(x,y,(30+(6*math.sin(t*7-lo*2) if k else 0))*q+.01,0,7);rgb(c,YL,1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();lay(c,n_,74 if len(n_)<10 else 66,clip(x,210,870),y+dy,t,a,99,-3)
    for lo,la in():x,y,_=cam(lo,la);q=0;c.new_path();c.arc(x,y,20*q+.01,0,7);rgb(c,YL,1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke()
    if t>50.6:
        v=float(np.interp(t,[50.6,51.75,52.4,53.0,53.7,55.6],[.02,.105,.195,.50,.77,.985]));j=min(len(L)-2,int(v*(len(L)-1)));fr=v*(len(L)-1)-j;x,y=mix(L[j][0],L[j+1][0],fr),mix(L[j][1],L[j+1][1],fr);smoke(c,x-60,y-95,t,.8*(1-S(t,55.0,55.4)),.5);loco(c,x,y-6,.72*(1-S(t,55.2,55.6)),t)
    glow(c,'One line',190,W/2,330,t,49.8,51.0,WH);glow(c,'The railroad',165,W/2,330,t,51.1,53.0,(255,90,60));glow(c,'Beads on a string',130,W/2,330,t,56.1,57.87,YL);return f,c
_ev=[None]
def antel(c,x,y,q,t,ph=0,fl=1):                          # pronghorn
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q*fl,q);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.save();c.scale(1,.18);c.new_path();c.arc(0,0,90,0,7);c.restore();rgb(c,(0,0,0),.3);c.fill()
    for lx in(-52,-38,38,52):path(c,[(lx,-80),(lx+3,-4)]);c.set_line_width(10);rgb(c,(150,98,54),1);c.stroke()
    c.save();c.translate(0,-104);c.scale(1,.5);c.new_path();c.arc(0,0,72,0,7);c.restore();rgb(c,(196,132,74),1);c.fill();c.save();c.translate(-4,-88);c.scale(1,.36);c.new_path();c.arc(0,0,58,0,7);c.restore();rgb(c,(250,244,232),1);c.fill();c.new_path();c.arc(-66,-112,20,0,7);c.fill()
    n=5*math.sin(t*1.6+ph);path(c,[(52,-116),(84,-176+n)]);c.set_line_width(30);rgb(c,(196,132,74),1);c.stroke();path(c,[(62,-138),(78,-158+n)]);c.set_line_width(9);rgb(c,WH,1);c.stroke();path(c,[(86,-182+n),(118,-170+n)]);c.set_line_width(24);rgb(c,(180,116,62),1);c.stroke();[(path(c,[(84,-190+n),(80+d,-224+n),(90+d,-236+n)]),c.set_line_width(7),rgb(c,(40,30,26),1),c.stroke()) for d in(0,12)];c.new_path();c.arc(98,-184+n,4,0,7);rgb(c,(20,14,10),1);c.fill();c.restore()
def I(t):
    if t<60.94:
        q,f,c=d3(t,((57.87,1420,1130,260,1330,400,1250,430),(60.94,1360,930,190,1270,300,1250,440)),1.1,(900,2000),0);glow(c,'Miles and miles',145,W/2,300,t,58.8,60.94,WH);return f,c
    if _ev[0] is None:
        y=np.linspace(0,1,H)[:,None,None];s_=np.where(y<.35,np.float32([130,82,70])*(1-y/.35)+np.float32([120,130,232])*(y/.35),np.float32([120,130,232])*(1-(y-.35)/.3)+np.float32([120,206,255])*((y-.35)/.3));_ev[0]=np.dstack([(s_+np.random.default_rng(6).normal(0,1.5,(H,W,1))).clip(0,255).astype(np.uint8),np.full((H,W),255,np.uint8)])
    f=np.ascontiguousarray(_ev[0].copy());c=ctx(f);z=1.02+.05*S(t,60.94,65.3);c.save();c.translate(W/2,1200);c.scale(z,z);c.translate(-W/2,-1200);g=C.RadialGradient(720,1060,20,720,1060,520);g.add_color_stop_rgba(0,1,.95,.7,.95);g.add_color_stop_rgba(.2,1,.86,.5,.6);g.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(g);c.rectangle(-200,400,W+400,1000);c.fill();c.new_path();c.arc(720,1060,88,0,7);rgb(c,(255,240,190),1);c.fill()
    r=np.random.default_rng(5);X=np.linspace(-100,W+100,26);path(c,[(x,1110-90*r.random()-120*math.exp(-((x-300)/240)**2)*(1+.4*r.random())) for x in X]+[(W+100,1300),(-100,1300)],True);rgb(c,(112,92,132),1);c.fill()
    for k,(yy,cc) in enumerate(((1130,(150,122,92)),(1230,(176,136,72)),(1370,(156,122,56)))):path(c,[(x,yy+18*math.sin(x*.004+k*2)) for x in range(-100,W+101,40)]+[(W+100,H+200),(-100,H+200)],True);rgb(c,cc,1);c.fill()
    r=np.random.default_rng(3)
    for i in range(260):x,y=r.random()*(W+100)-50,1400+r.random()*560;h_=(14+(y-1400)*.07)*(1+r.random());path(c,[(x,y),(x+8*math.sin(t*2+x*.01),y-h_)]);c.set_line_width(4);rgb(c,((214,178,92),(130,104,48),(236,202,120))[i%3],.8);c.stroke()
    farm(c,250,1330,.34,.5,t);[antel(c,x,y,q,t,x,fl) for x,y,q,fl in((620,1500,.85,1),(820,1560,1.0,-1),(930,1450,.7,1))]
    a=pop(t,61.4,.3);person(c,330,1800,1.75*a,(60,110,180),(70,48,34));person(c,520,1810,1.65*pop(t,61.55,.3),(210,90,70),(110,70,40),0,1)
    for x,y,q,hc in((330,1800,1.75*a,(70,48,34)),(520,1810,1.65*pop(t,61.55,.3),(110,70,40))):
        if q>.02:c.new_path();c.arc(x,y-246*q,39*q,0,7);rgb(c,hc,1);c.fill()
    for x,q in((330,1.75*a),(520,1.65*pop(t,61.55,.3))):                       # hats
        if q>.02:yy=(1800 if x<400 else 1810)-268*q;c.save();c.translate(x,yy);c.scale(q,q);c.save();c.scale(1,.26);c.new_path();c.arc(0,0,66,0,7);c.restore();rgb(c,(120,80,48),1);c.fill();rr_(c,-32,-40,64,44,18);c.fill();c.rectangle(-32,-10,64,10);rgb(c,(70,44,26),1);c.fill();c.restore()
    c.restore();glow(c,"That's why they stay",118,W/2,330,t,62.3,99,YL);return f,c
CUT=[2.92,5.6,7.11,16.73,24.3,28.05,33.82,39.45,42.86,48.18,57.87,60.94]
SCN=[A,A,A,B,Cc,D,D,E_,E_,F,G,I,I]
