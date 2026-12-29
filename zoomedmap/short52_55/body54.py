exec(open('/home/claude/lib52.py').read())
_L=LAND() if MT else None
GAm=addm('ga',160,40,None,.95,None,DAY);N12=addm('ni12',180,60,None,.95,None,GAm);N14=addm('ni14',180,60,None,.95,None,GAm);LN=addm('lan',160,60,None,.95,None,GAm)
OGA,BTN,RVC=(255,150,40),(80,150,255),(40,150,255)
rGA,rTN,rAL,rNC=[rings(sg(k),.002) for k in('GA','TN','AL','NC')]
def rvv(n):
    o=[]
    for x in json.load(open('/home/claude/s2/ne/ne_10m_rivers_lake_centerlines.json'))['features']:
        if x['properties'].get('name')==n:g=x['geometry'];o+=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    return [[tuple(p[:2]) for p in L] for L in o if -90<L[0][0]<-80 and 33<L[0][1]<38]
TNR=rvv('Tennessee')
RIV=json.load(open('/home/claude/s52/riv54.json')) if os.path.exists('/home/claude/s52/riv54.json') else None
COR=(-85.6052,34.9847);LAT=34.986
def riv(c,cam,t,w=16,al=1.,close=False):
    if RIV and cam.z>420:area(c,cam,RIV['poly'],RVC,.55*al,5,.8*al)
    if not RIV or cam.z<1500:
        al*=1-S(cam.z,1000,1500)
        for L in TNR:Q=P(cam,L);flow(c,[(clip(x,-9000,9000),clip(y,-9000,9000)) for x,y,_ in Q],t,w,al,150)
def lat_(c,cam,la,col,w,al,u=1.,d=1,a=-90.4,b=-81.6):
    Q=[(clip(x,-9000,9000),clip(y,-9000,9000)) for x,y,_ in P(cam,[(a+(b-a)*i/80,la) for i in range(81)])]
    if d:dash(c,part(Q,u),w,al,col)
    else:gline(c,part(Q,u),col,w,al)
ZC=(2600,3600,5600,9000) if MT else (520,560,640,720)
def A(t):
    cam=zc(t,(0,-85.4,34.75,300 if MT else 220,10,-4),(2.2,-85.59,34.985,ZC[1],24,-4),(5.2,-85.598,34.992,ZC[2],30,2),(8.91,-85.600,34.996,ZC[3],34,6));f=pm(cam,.25);c=ctx(f);area(c,cam,rGA,OGA,.34,10,1);riv(c,cam,t,26,S(t,1.4,1.9));lay(c,'Georgia',140,700,1420,t,.7,99,-3)
    glow(c,'A huge river',160,W/2,330,t,1.75,2.85,BL);q=pop(t,3.3,.3)*(1-S(t,4.7,4.9))
    if q>.02:x,y,_=cam(*COR);c.new_path();c.arc(x,y,(66+12*math.sin(t*7))*q,0,7);c.set_line_width(14);rgb(c,RE,1);c.stroke()
    glow(c,'So close',190,W/2,330,t,3.3,4.7,YL);glow(c,'200 year mistake?',130,W/2,330,t,5.65,7.2,RE);glow(c,'How?',240,W/2,330,t,7.5,8.91,WH);return f,c
def B(t):
    cam=zc(t,(8.91,-86.3,35.5,126,8,0),(13.4,-86.2,35.3,134,10,-2),(15.6,-85.75,35.1,270,16,0),(17.42,-85.68,35.05,430,20,2));f=pm(cam,.3);c=ctx(f);usl(c,cam,.45);area(c,cam,rTN,BTN,.36*S(t,8.95,9.4),9,S(t,8.95,9.4)*.9);area(c,cam,rGA,OGA,.26,6,.7);x,y,_=cam(-86.4,35.85);lay(c,'Tennessee',124,clip(x,340,740),y,t,9.1,14.0,-3);x,y,_=cam(-84.0,34.0);lay(c,'Georgia',110,clip(x,330,800),clip(y,900,1500),t,9.9,13.6,-3)
    riv(c,cam,t,14,.4+.6*S(t,15.6,16.2));u=S(t,12.7,13.8);lat_(c,cam,35.,YL,12,1,u) if u>0 else 0
    year(c,'1796',470,t,10.55,12.6);glow(c,'35th parallel',150,W/2,330,t,14.2,15.6,YL);q=pop(t,16.3,.3)
    if q>.02:
        x,y,_=cam(-85.62,35.0);c.new_path();c.arc(x,y,(90+16*math.sin(t*7))*q,0,7);c.set_line_width(14);rgb(c,WH,1);c.stroke()
    glow(c,'Crosses the river',135,W/2,330,t,16.3,17.42,BL);return f,c
def hills(c,t,y0=1250):
    for k,(y,a,col) in enumerate(((y0-150,90,(26,44,72)),(y0-60,70,(22,38,56)),(y0+40,34,(24,46,40)))):path(c,[(x,y+a*math.sin(x*.0052+k*2.1)+a*.4*math.sin(x*.013+k)) for x in range(-20,W+60,20)]+[(W+20,H),(-20,H)],True);rgb(c,col,1);c.fill()
def crew(c,x,y,q,col,t,ph=0):
    if q>.02:man(c,x,y,q*1.5,t,ph,1,col)
def Cc(t):
    if t<19.75:
        cam=zc(t,(17.42,-85.3,35.05,520 if MT else 400,40,-6),(19.75,-84.9,35.0,640 if MT else 460,44,4));f=pm(cam,.4);c=ctx(f);area(c,cam,rGA,OGA,.20,0);area(c,cam,rTN,BTN,.20,0);lat_(c,cam,35.,YL,12,.5+.5*math.sin(t*9)*(t<18.9)-.5*S(t,18.9,19.3));glow(c,'But where is it?',150,W/2,330,t,18.0,19.75,WH);return f,c
    if t<30.05:
        f=bgd((8,14,40),(38,58,104));c=ctx(f);stars_(c,t);k=S(t,24.2,24.5);hills(c,t);g=C.RadialGradient(W/2,1500,0,W/2,1500,520);g.add_color_stop_rgba(0,1,.72,.34,.34);g.add_color_stop_rgba(1,1,.7,.3,0);c.set_source(g);c.paint();year(c,'1818',470,t,19.95,21.3)
        if t<23.05:
            for i in range(3):crew(c,mix(-120,330-90*i,S(t,19.9+.1*i,22.2)),1560+30*i,pop(t,19.8+.1*i,.2),OGA,t,i);crew(c,mix(W+120,760+90*i,S(t,20.1+.1*i,22.3)),1560+30*i,pop(t,19.9+.1*i,.2),BTN,t,i)
            bar(c,250,1700,'Georgia',66,OGA,t,21.5,23.05);bar(c,820,1700,'Tennessee',66,BTN,t,21.8,23.05);glow(c,'Two teams',180,W/2,330,t,21.4,23.05,WH);return f,c
        x=430;gent(c,x,1650,1.65*pop(t,23.1,.3),(64,74,108),(120,96,70),1 if 27<t<28.1 else 0,0,t,0);scope(c,730,1650,1.55*pop(t,23.6,.3)*(1 if t<28 else 1),0);lay(c,'Math professor',92,W/2,1750,t,23.5,26.5,0)
        q=pop(t,24.7,.35)*(1-S(t,26.5,26.7))
        if q>.02:rr_(c,W/2-300*q,540,600*q,500*q,40);rgb(c,(28,40,72),.9);c.fill_preserve();c.set_line_width(10);rgb(c,WH,1);c.stroke();sector(c,W/2,1012,.80*q);cross(c,W/2,790,170,pop(t,25.85,.28)*q)
        glow(c,'A better one?',160,W/2,330,t,24.75,26.6,WH)
        if 26.9<t<28.15:
            L=[(300,620),(470,760),(640,650),(800,820),(700,980)];Q=part(L,S(t,27.2,28.0));dash(c,Q,6,1);[star(c,*p,13+3*math.sin(t*6),1) for p in L];glow(c,'The stars',190,W/2,330,t,27.2,28.1,YL)
        q=pop(t,28.15,.3)
        if q>.02:tables(c,W/2,800,1.25*q,S(t,28.8,29.3));glow(c,'Mistakes',190,W/2,330,t,28.75,30.05,RE)
        return f,c
    cam=zc(t,(30.05,-85.60,34.995,ZC[1],20,-4),(32.6,-85.60,34.995,ZC[2],26,0),(34.77,-85.60,34.995,ZC[2]*1.15,30,3));f=pm(cam,.2);c=ctx(f);la=mix(35.0,LAT,S(t,31.2,32.2));GG=[[(p[0],p[1]) for p in L] for L in rGA];area(c,cam,rGA,OGA,.34,0);riv(c,cam,t,26);lat_(c,cam,35.,YL,9,.9,1,1,-86.2,-85.0);lat_(c,cam,la,OGA,14,S(t,30.3,30.7),1,0,COR[0],-85.0)
    bar(c,300,1640,'River today',64,(40,110,190),t,30.4,33.6)
    if t>31.6:a,b=cam(-85.592,35.0),cam(-85.592,LAT);dim(c,a,b,S(t,31.7,32.2),WH);lay(c,'1 mile',120,clip(a[0]+60,300,800),b[1]+130,t,31.95,99,-3)
    glow(c,'Too far south',160,W/2,330,t,32.2,33.6,RE);glow(c,'Missed it',210,W/2,330,t,33.75,34.77,BL);return f,c
def lake_(t,lv):
    f=bgd((236,178,110),(250,226,180));c=ctx(f);c.new_path();c.arc(860,640,100,0,7);rgb(c,(255,244,200),1);c.fill();[(path(c,[(x,900+50*math.sin(x*.006+k*2)) for x in range(-20,W+60,30)]+[(W+20,1300),(-20,1300)],True),rgb(c,col,1),c.fill()) for k,col in enumerate(((128,144,104),(104,126,84)))]
    path(c,[(-20,1000),(360,1040),(620,1420),(760,1700),(W+20,1760),(W+20,H),(-20,H)],True);rgb(c,(196,140,92),1);c.fill();y=mix(1060,1600,lv);c.save();path(c,[(360,1040),(620,1420),(760,1700),(W+20,1760),(W+20,900),(360,900)],True);c.clip();water(c,y,t,(40,120,180),.95,7,1900);c.restore();r=np.random.default_rng(7)
    for i in range(8):
        yy=1080+i*66
        if yy<y-20:x0=390+(yy-1040)*.66;path(c,[(x0,yy),(x0+150,yy+6)]);c.set_line_width(9);rgb(c,(150,100,62),.7);c.stroke()
    return f,c,y
def D(t):
    if t<36.45:
        cam=zc(t,(34.77,-84.9,34.3,250,14,0),(36.45,-84.7,34.1,280,18,-2));f=pm(cam,.3);c=ctx(f);area(c,cam,rGA,OGA,.34,9,1);lat_(c,cam,35.,YL,9,.8);q=pop(t,34.95,.3)
        for i,x in enumerate((230,540,850)):person(c,x,1540,1.35*pop(t,34.95+.1*i,.3),((210,90,60),(70,110,190),(230,170,60))[i],(70,50,36),1)
        board(c,W/2,1080,1.0*q,'Move it back!',(214,70,44),0,84) if q>.02 else 0;glow(c,'For years',190,W/2,330,t,35.95,36.45,WH);return f,c
    if t<40.0:
        cam=zc(t,(36.45,-84.39,33.80,420 if MT else 260,20,-4),(40.0,-84.39,33.80,620 if MT else 340,28,3));f=night(pm(cam,.3),.45);c=ctx(f);p=cam(-84.39,33.75);r=np.random.default_rng(3);k=S(t,36.5,39.0)
        for i in range(420):
            a,d=r.random()*6.283,abs(r.normal(0,1));R0=.05+.36*k;q=S(k,min(.9,d*.35),min(1,d*.35+.15));x,y,_=cam(-84.39+math.cos(a)*d*R0,33.75+math.sin(a)*d*R0*.8)
            if q>0:g=(12+16*r.random())*cam.z/400;h=C.RadialGradient(x,y,0,x,y,g);h.add_color_stop_rgba(0,1,.86,.5,.9*q);h.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(h);c.rectangle(x-g,y-g,2*g,2*g);c.fill()
        city(c,p[0],p[1]+40,1.5*pop(t,36.55,.3),.3+.7*k,(60,84,140));lay(c,'Atlanta',140,W/2,p[1]+130,t,36.7,99,-3);glow(c,'Millions need water',125,W/2,330,t,38.35,40.0,BL);return f,c
    lv=S(t,42.6,44.7);f,c,y=lake_(t,lv);year(c,'2007',470,t,40.25,42.0);path(c,[(120,1010),(620,1010)]);c.set_line_width(26);rgb(c,(134,96,62),1);c.stroke();[(path(c,[(x,1010),(x,1090+(x-120)*.5)]),c.set_line_width(16),c.stroke()) for x in(300,430,560)]
    yb=min(y,1510);tm_(c,770,yb+6,1.,lambda c:(path(c,[(-130,-60),(140,-60),(100,0),(-100,0)],True),rgb(c,WH,1),c.fill_preserve(),c.set_line_width(6),rgb(c,(60,90,140),1),c.stroke(),path(c,[(-60,-62),(-30,-120),(50,-120),(60,-62)],True),rgb(c,(90,150,200),1),c.fill()))
    glow(c,'Drought',220,W/2,300,t,41.9,43.0,OG);glow(c,'The lake shrinks',145,W/2,330,t,43.1,44.78,RE);return f,c
def E_(t):
    if t<47.75:
        cam=zc(t,(44.78,-84.9,34.4,210,10,2),(47.75,-85.45,34.95,460 if MT else 340,22,-3));f=pm(cam,.3);c=ctx(f);area(c,cam,rGA,OGA,.30,9,1);riv(c,cam,t,24);x,y,_=cam(-84.39,33.75);dot(c,(x,y),1,'Atlanta') if y<1700 else 0;glow(c,'A giant river',160,W/2,330,t,45.2,46.5,BL);glow(c,'Just across',185,W/2,330,t,46.5,47.75,YL);return f,c
    if t<51.65:
        f=bgd((34,44,74),(74,86,124));c=ctx(f);tm_(c,W/2,1700,1.3,lambda c:court(c,0,0,1.)) if 0 else dome(c,W/2,1760,2.6,1.);year(c,'2013',330,t,48.05,49.9);c.save(),c.translate(0,-90),votes(c,pop(t,49.0,.35),t,49.6),c.restore();glow(c,'171 to 2',200,W/2,330,t,51.0,51.65,GR);return f,c
    cam=zc(t,(51.65,-85.600,34.990,ZC[2],24,-3),(54.6,-85.598,34.993,ZC[3],32,1),(56.9,-85.598,34.993,ZC[3]*1.08,34,3));f=pm(cam,.2);c=ctx(f);area(c,cam,rGA,OGA,.32,10,1);riv(c,cam,t,26);k=S(t,52.0,52.6);PCE=[(-85.6052,LAT),(-85.590,LAT),(-85.590,35.0),(-85.6052,35.0)];area(c,cam,[PCE],YL,.5*k,12,k)
    a,b=cam(-85.592,34.972),cam(-85.6,34.9985);L=[a,cam(-85.597,34.985),b];u=S(t,53.4,54.2)
    if u>0:Q=part([p[:2] for p in L],u);[(path(c,Q),c.set_line_width(w),c.set_line_join(C.LINE_JOIN_ROUND),rgb(c,col,1),c.stroke()) for w,col in((44,WH),(30,(90,104,122)))];path(c,Q);c.set_dash((24,34),t*150);c.set_line_width(12);rgb(c,(110,200,255),1);c.stroke();c.set_dash([])
    glow(c,'One small piece',150,W/2,330,t,51.85,53.2,YL);glow(c,'Just for a pipe',150,W/2,330,t,53.35,54.6,BL);glow(c,'Keep the rest',160,W/2,330,t,54.6,55.55,WH);q=pop(t,56.05,.28)
    bar(c,W/2,600,'Tennessee',84,BTN,t,55.6,99);cross(c,W/2,960,200,q);glow(c,'NO',330,W/2,330,t,56.05,56.9,RE);return f,c
def F(t):
    if t<61.4:
        cam=zc(t,(56.9,-85.4,35.0,430 if MT else 300,16,3),(61.4,-85.2,35.02,560 if MT else 360,24,-3));f=pm(cam,.3);c=ctx(f);area(c,cam,rGA,OGA,.26,0);area(c,cam,rTN,BTN,.26,0);u=S(t,57.1,58);lat_(c,cam,LAT,WH,15,1,u,0,COR[0],-84.32);r=np.random.default_rng(5)
        for i in range(26):
            x,la=-85.75+1.2*r.random(),(35.04 if i%2 else 34.90)+.10*(r.random()-.3);p=cam(x,la);q=pop(t,58.9+i*.055,.25)
            if q>.02:hut(c,p[0],p[1],.42*q)
        x,y,_=cam(-85.25,35.17);lay(c,'Tennessee',100,W/2,clip(y,560,680),t,57.3,99,-3);x,y,_=cam(-85.2,34.83);lay(c,'Georgia',100,W/2,clip(y,1250,1560),t,57.5,99,-3);n=int(round(mix(150,200,S(t,59.9,60.5))/10)*10);glow(c,'A strong point',150,W/2,330,t,57.95,59.4,WH);glow(c,f'{n} years',190,W/2,330,t,59.95,61.4,YL);return f,c
    f=bgd((74,142,206),(196,222,244));c=ctx(f);[cloud(c,x+14*(t-61),yy,q,0,.9) for x,yy,q in((160,640,1.0),(800,560,1.2))];c.rectangle(0,1500,W,H);rgb(c,(96,150,80),1);c.fill();path(c,[(330,1500),(750,1500),(1000,H),(80,H)],True);rgb(c,(206,200,188),1);c.fill();court(c,W/2,1490,1.12*(1+.04*S(t,61.4,63.9)));glow(c,'Old borders stay',145,W/2,330,t,61.75,63.87,YL);return f,c
def G(t):
    cam=zc(t,(63.87,-85.45,35.05,560 if MT else 380,16,3),(66.2,-85.598,34.993,ZC[1],26,-2),(69.0,-85.600,34.995,ZC[2],32,3));f=pm(cam,.25);c=ctx(f);area(c,cam,rGA,OGA,.36,10,1);riv(c,cam,t,28);lat_(c,cam,35.,YL,8,.7,1,1,-86.4,-84.6);glow(c,'The survey was wrong',122,W/2,330,t,64.0,65.25,RE);lay(c,'Georgia',140,700,1420,t,66.6,99,-3)
    q=pop(t,67.6,.3)
    if q>.02:x,y,_=cam(*COR);c.new_path();c.arc(x,y,(66+12*math.sin(t*7))*q,0,7);c.set_line_width(14);rgb(c,RE,1);c.stroke()
    glow(c,'Just short',200,W/2,330,t,67.55,99,YL);return f,c
CUT=[8.91,17.42,19.75,30.05,34.77,36.45,40.0,44.78,47.75,51.65,56.9,61.4,63.87]
SCN=[A,B,Cc,Cc,Cc,D,D,D,E_,E_,E_,F,F,G]
