exec(open('/home/claude/lib44.py').read())
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150);AM=Lay('/home/claude/v39/am.png',-120,42,40,200)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,AM,DAY],al=[1,lz(cam,12,18),0 if cam.z<20 else lz(cam,20,30)*AMK[0],lz(cam,16,26)*(1-AMK[0])],bg=(120,84,44),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
AMK=[0]
_O=Pg([(-93.4,28.8),(-93.85,29.8),(-93.6,31.1),(-94.04,32.0),(-94.1,33.0),(-95.8,33.25),(-98.2,33.45),(-100.5,33.5),(-103.2,34.2),(-103.6,35.1),(-104.4,36.2),(-105.2,37.0),(-105.7,38.2),(-106.3,38.9),(-105.8,39.8),(-106.4,40.6),(-107.0,41.3),(-107.9,42.3),(-109.3,42.9),(-110.1,44.0),(-111.1,44.6),(-112.8,44.4),(-113.9,45.6),(-112.4,46.2),(-112.9,47.6),(-113.7,48.6),(-113.9,49.0),(-106,49.0),(-103.6,48.9),(-101.2,48.0),(-99.4,47.2),(-98.0,46.0),(-97.0,45.6),(-96.0,46.2),(-95.3,47.2),(-94.9,47.5),(-94.0,47.3),(-93.4,47.2),(-93.7,46.6),(-94.35,46.3),(-94.2,45.6),(-93.25,45.0),(-92.8,44.75),(-88.5,42.8),(-88.4,36.6),(-89.0,34.5),(-90.6,33),(-90.8,31.0),(-91.62,31.0),(-91.2,30.45),(-90.9,30.28),(-90.4,30.24),(-89.75,30.17),(-88.7,29.9),(-88.7,28.8)])
LST=['LA','AR','MO','IA','MN','ND','SD','NE','KS','OK','TX','NM','CO','WY','MT'];PCS_={k:sg(k).intersection(_O) for k in LST};LP=uu(list(PCS_.values())).buffer(.01).buffer(-.01);rLP=rings(LP,.02);rP={k:rings(v,.01) for k,v in PCS_.items()}
_EA=['ME','NH','VT','MA','RI','CT','NY','NJ','PA','DE','MD','VA','WV','NC','SC','GA','KY','TN','OH','IN','IL','MI','WI','MS','AL'];_wf=bx(-91.7,29,-85.0,31.0);USA=uu([sg(k) for k in _EA]).buffer(.01).buffer(-.01).difference(_wf).difference(LP);_mn=sg('MN').difference(_O).difference(Pg([(-98,45.5),(-95.3,47.2),(-94.9,47.5),(-95.3,49.6),(-98,49.6)]));USA=uu([USA,_mn]).buffer(.02).buffer(-.02);rUS=rings(USA,.03)
GO,UB=(255,190,40),(70,150,255);NO=(-90.07,29.95)
def rv(n):
    o=[]
    for x in json.load(open('/home/claude/s2/ne/ne_10m_rivers_lake_centerlines.json'))['features']:
        if x['properties'].get('name')==n:g=x['geometry'];o+=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    return [[tuple(p[:2]) for p in L] for L in o if -115<L[0][0]<-78 and 28<L[0][1]<50]
RV={n:rv(n) for n in('Mississippi','Ohio','Missouri','Arkansas','Red')}
def rivers(c,cam,al,w=6):
    for n,Ls in RV.items():
        for L in Ls:
            Q=P(cam,L)
            if len(Q)>1:path(c,Q);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w*(1.5 if n=='Mississippi' else 1));rgb(c,(90,190,255),al);c.stroke()
def pin(c,x,y,q,col=RE):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.arc(0,-88,42,math.pi*.86,math.pi*2.14);c.line_to(0,0);c.close_path();rgb(c,col,1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,-88,15,0,7);rgb(c,WH,1);c.fill();c.restore()
def cs(c,cam,al=.3):states(c,cam,al)
def A(t):
    cam=zc(t,(0,-99,39.5,36,10,-3),(5.3,-98,39.5,38,8,0),(7.4,-91.5,39.0,27.5,8,1),(9.83,-92,38.5,29,6,0));f=pm(cam,.2);c=ctx(f);cs(c,cam,.35);k=S(t,5.6,6.3);area(c,cam,rUS,UB,.50*S(t,2.5,3.2),7,S(t,2.5,3.2));area(c,cam,rLP,tuple(int(mix(a,b,k)) for a,b in zip(GO,UB)),.55,10);x,y,_=cam(-101,43.6)
    year(c,'1803',430,t,.25,2.1);lay(c,'France',150,x+10,y,t,.9,5.4,-3);x,y,_=cam(-83,39.2);lay(c,'USA',120,clip(x,200,900),y,t,2.65,5.4,-3);x,y,_=cam(-98,36);tagp(c,W/2+10,1500,'3¢ an acre',1.25*pop(t,3.7,.3)*(1-S(t,5.3,5.5)));glow(c,'Doubled',200,W/2,330,t,5.65,7.4,BL);x,y,_=cam(-94,40);lay(c,'USA',210,x,y,t,6.0,99,-3);glow(c,'Why so cheap?',155,W/2,330,t,7.7,9.83,YL);return f,c
FLW=[smooth([(-104,47.9),(-100.6,46.8),(-97.3,42.8),(-95.8,41),(-94.6,39.1),(-91.5,38.7),(-90.2,38.7),(-89.2,37),(-89.6,35.8),(-90.4,34.6),(-91.1,33.2),(-91.2,31.4),(-91.2,30.4),(-90.07,29.95)],10),smooth([(-80,40.5),(-81.7,39.2),(-84.5,39.05),(-85.8,38.2),(-87.6,37.95),(-89.2,37),(-89.6,35.8),(-90.4,34.6),(-91.1,33.2),(-91.2,31.4),(-91.2,30.4),(-90.07,29.95)],10),smooth([(-93.2,45),(-91.2,43.6),(-91.0,41.4),(-91.4,39.9),(-90.2,38.7),(-89.2,37),(-89.6,35.8),(-90.4,34.6),(-91.1,33.2),(-91.2,31.4),(-91.2,30.4),(-90.07,29.95)],10)]
@SC
def raft(c,k=0):                                          # flat boat with crates and barrels
    path(c,[(-86,-10),(86,-10),(70,26),(-70,26)],True);rgb(c,(134,88,50),1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke()
    for x,cc in((-48,(196,150,86)),(-8,(214,176,110)),(34,(176,124,70))):c.rectangle(x-18,-48,36,38);rgb(c,cc,1);c.fill_preserve();c.set_line_width(4);rgb(c,(90,60,34),1);c.stroke()
    for x in(-28,14):c.save();c.translate(x,-62);c.scale(1,.8);c.new_path();c.arc(0,0,17,0,7);c.restore();rgb(c,(236,214,120),1);c.fill()
def B(t):
    cam=dive(t,9.83,11.4,(-92,38.5),NO,29,150,(6,10),(0,-2)) if t<11.7 else zc(t,(11.7,NO[0],NO[1],150,10,-2),(13.0,-90,36.8,43,12,0),(15.3,-90.2,34.6,52,14,0),(17.8,-90.07,30.6,170,20,2));f=pm(cam,.25);c=ctx(f);cs(c,cam,.35);area(c,cam,rLP,GO,.34,7,.8);area(c,cam,rUS,UB,.30,5,.7);rivers(c,cam,.55*S(t,11.4,12));x,y,_=cam(*NO)
    for i,L in enumerate(FLW[1:]):
        u=S(t,12.2+.1*i,14.6);Q=P(cam,L)
        if u>0:stream(c,Q,t,(90,190,255),13,1,u,240,0)
        for k in range(3):
            v=(t*.13+k/3+i*.17)%1
            if t>12.3 and len(Q)>5:
                a=int(np.interp(v,[0,1],[0,len(Q)-2]));p=Q[a]
                if -80<p[0]<W+80 and -80<p[1]<H+80 and not(t>16.4 and v>.93):raft(c,p[0],p[1],.72*pop(t,12.3+.08*k,.3)*math.sin(min(1,v*8)*1.57))
    pin(c,x,y,1.0*pop(t,10.4,.3));lay(c,'New Orleans',118,clip(x,350,740),y+90,t,10.9,99,-3);lock(c,x,y-190,1.25*pop(t,16.65,.3),0);glow(c,'One city',190,W/2,330,t,10.2,11.7,YL);glow(c,'All down this river',122,W/2,330,t,12.7,15.2,BL);glow(c,'Close the door',145,W/2,330,t,16.4,17.8,RE);return f,c
WAS,PAR=(-77.04,38.9),(2.35,48.86);SEA_=smooth([(-77.04,38.9),(-74,38.4),(-60,41.5),(-40,46),(-20,48.6),(-8,49.4),(-4,49.8),(-1.2,49.9),(-.4,49.7)],14)
@SC
def sail(c,t=0,fl=(40,80,170)):
    c.translate(0,5*math.sin(t*3));path(c,[(-76,-6),(82,-12),(60,30),(-58,30)],True);rgb(c,(104,66,40),1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke()
    for x,h_ in((-30,120),(24,140)):path(c,[(x,-8),(x,-8-h_)]);c.set_line_width(6);rgb(c,(90,60,40),1);c.stroke();c.new_path();c.move_to(x-34,-20);c.curve_to(x-6,-40,x-6,-h_+30,x-26,-h_+6);c.line_to(x+30,-h_+6);c.curve_to(x+52,-h_+30,x+52,-40,x+34,-20);c.close_path();rgb(c,(250,246,234),1);c.fill_preserve();c.set_line_width(3);rgb(c,(150,140,120),1);c.stroke()
    path(c,[(24,-148),(62,-138),(24,-126)],True);rgb(c,fl,1);c.fill()
def Cc(t):
    cam=zc(t,(17.8,-72,40,24,6,-2),(18.7,-60,42,16,6,0),(20.4,-18,45,13.5,6,0),(21.9,-6,45.5,17,8,1),(22.5,-88,31.4,70,10,-1),(24.3,-88.4,30.6,95,14,0)) if t<21.9 else zc(t,(21.9,-88.5,32,60,10,-2),(24.3,-89,30.8,92,14,0));f=pm(cam,.15);c=ctx(f)
    if t<21.9:
        area(c,cam,rUS,UB,.45,5);area(c,cam,rLP,GO,.45,5);Q=P(cam,SEA_);u=S(t,18.6,20.7);dash(c,part(Q,u),8,.9);p=part(Q,max(.001,u))[-1];sail(c,p[0],p[1],1.0*pop(t,18.5,.3),t);x,y,_=cam(*WAS);dot(c,(x,y),pop(t,18.0,.3));lay(c,'Washington',90,clip(x,270,800),y+80,t,18.0,19.4,-3);x,y,_=cam(*PAR);dot(c,(x,y),pop(t,19.4,.3));lay(c,'Paris',110,clip(x,200,900),y-80,t,19.45,21.9,-3);glow(c,'An offer',185,W/2,330,t,20.0,20.6,YL) if 0 else 0;glow(c,'$10 million',170,W/2,330,t,20.85,21.9,GR);return f,c
    cs(c,cam,.4);area(c,cam,rLP,GO,.20,5,.6);area(c,cam,rUS,UB,.25,4,.6);x,y,_=cam(*NO);c.new_path();c.arc(x,y,(60+8*math.sin(t*6))*pop(t,22.0,.3)+.01,0,7);c.set_line_width(14);rgb(c,GR,1);c.stroke();pin(c,x,y,.9);lay(c,'New Orleans',104,clip(x,340,740),y+100,t,21.95,99,-3);area(c,cam,FLA_,GR,.42*S(t,22.9,23.4),9,S(t,22.9,23.4));x,y,_=cam(-86.4,30.9);lay(c,'+ some land',96,clip(x,300,770),y-90,t,23.2,99,-3);glow(c,'$10 million',170,W/2,330,t,21.9,24.3,GR);return f,c
FLA_=rings(uu([sg('FL'),sg('AL').intersection(bx(-89,30,-85,31)),sg('MS').intersection(bx(-90,30,-88,31)),sg('LA').intersection(bx(-91.6,30.25,-89.5,31)).difference(LP)]).buffer(.01).buffer(-.01),.02)
CTY={}
for x in json.load(open('/home/claude/s2/ne/ne_10m_admin_0_countries_lakes.json'))['features']:
    k=x['properties'].get('ADM0_A3')
    if k in('HTI','FRA','GBR','IRL','BEL','LUX'):CTY[k]=rings(shape(x['geometry']).buffer(0).simplify(.02).intersection(bx(-80,15,12,62)),.02)
CTY['FRA']=rings(uu([Pg(r) for k in('FRA','BEL','LUX') for r in CTY[k]]).buffer(.03).buffer(-.03),.02);CTY['GBR']=rings(uu([Pg(r) for k in('GBR','IRL') for r in CTY[k]]).buffer(.03).buffer(-.03),.02)
@SC
def nap(c,t=0,arms=0):                                    # Napoleon, drawn
    gent.__wrapped__ if 0 else None
def napo(c,x,y,q,t,arms=0):
    gent(c,x,y,q,(38,52,104),(70,48,34),arms,0,t,0)
    if q>.02:
        c.save();c.translate(x,y-286*q);c.scale(q,q);c.new_path();c.move_to(-86,10);c.curve_to(-70,-56,70,-56,86,10);c.curve_to(40,-10,-40,-10,-86,10);c.close_path();rgb(c,(24,24,30),1);c.fill_preserve();c.set_line_width(5);rgb(c,(214,176,80),1);c.stroke();c.new_path();c.arc(28,-20,9,0,7);rgb(c,(230,60,60),1);c.fill();c.new_path();c.arc(28,-20,5,0,7);rgb(c,WH,1);c.fill();c.restore();c.save();c.translate(x,y);c.scale(q,q);[(path(c,[(s_*52,-196),(s_*76,-182)]),c.set_line_width(12),rgb(c,(226,188,90),1),c.stroke()) for s_ in(-1,1)];path(c,[(-30,-188),(34,-90)]);c.set_line_width(13);rgb(c,(200,40,40),1);c.stroke();c.restore()
def room(z=1.):                                           # palace room
    f=np.empty((H,W,4),np.uint8);f[:]=(74,44,34,255);c=ctx(f);c.save();c.translate(W/2,1000);c.scale(z,z);c.translate(-W/2,-1000);c.rectangle(-200,-200,W+400,1700);g=C.LinearGradient(0,0,0,1500);g.add_color_stop_rgb(0,.13,.20,.34);g.add_color_stop_rgb(1,.20,.30,.46);c.set_source(g);c.fill()
    for x in(170,910):c.rectangle(x-110,560,220,620);rgb(c,(214,176,90),1);c.fill();c.rectangle(x-92,580,184,580);rgb(c,(150,200,240),1);c.fill();path(c,[(x,580),(x,1160)]);c.set_line_width(10);rgb(c,(214,176,90),1);c.stroke();path(c,[(x-92,860),(x+92,860)]);c.stroke();[(path(c,[(x+s_*150,540),(x+s_*70,540),(x+s_*84,840),(x+s_*128,1000),(x+s_*140,1210),(x+s_*170,1210)],True),rgb(c,(150,36,44),1),c.fill()) for s_ in(-1,1)]
    c.rectangle(-200,1480,W+400,900);rgb(c,(112,74,46),1);c.fill();c.rectangle(-200,1462,W+400,26);rgb(c,(214,176,90),1);c.fill();c.restore();return f,c
@SC
def mosq(c,t=0):
    for s_ in(-1,1):c.save();c.rotate(s_*(.5+.18*math.sin(t*50)));c.scale(1,.32);c.new_path();c.arc(0,-150,92,0,7);c.restore();rgb(c,(210,226,240),.6);c.fill()
    [(path(c,[(k*14,10),(k*46,60),(k*40,130)]),c.set_line_width(5),rgb(c,(40,34,34),1),c.stroke()) for k in(-1.4,-.7,.7,1.4)];path(c,[(20,0),(110,56)]);c.set_line_width(34);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(70,54,46),1);c.stroke();[(path(c,[(44+k*22,4+k*14),(36+k*22,26+k*14)]),c.set_line_width(6),rgb(c,(230,226,214),1),c.stroke()) for k in range(3)];c.new_path();c.arc(0,-6,30,0,7);rgb(c,(56,44,40),1);c.fill();c.new_path();c.arc(-34,8,18,0,7);c.fill();path(c,[(-46,16),(-92,64)]);c.set_line_width(5);c.stroke();c.new_path();c.arc(-40,4,6,0,7);rgb(c,(220,60,50),1);c.fill()
def soldier(c,x,y,q,al=1.):
    if q<=.02 or al<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.push_group();[(path(c,[(k*9,-50),(k*10,0)]),c.set_line_width(13),rgb(c,(240,238,230),1),c.stroke()) for k in(-1,1)];path(c,[(-20,-112),(20,-112),(17,-46),(-17,-46)],True);rgb(c,(40,64,140),1);c.fill();path(c,[(-14,-110),(14,-52)]);c.set_line_width(6);rgb(c,WH,1);c.stroke();path(c,[(14,-110),(-14,-52)]);c.stroke();c.new_path();c.arc(0,-130,16,0,7);rgb(c,(226,180,146),1);c.fill();c.rectangle(-15,-172,30,34);rgb(c,(26,26,32),1);c.fill();path(c,[(26,-40),(30,-170)]);c.set_line_width(6);rgb(c,(110,74,44),1);c.stroke();c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def D(t):
    if t<26.3:f,c=room(1+.03*(t-24.3));napo(c,W/2,1620,2.1*pop(t,24.35,.3),t);lay(c,'Napoleon',112,W/2,1700,t,24.45,99,0);glow(c,'A bigger problem',132,W/2,330,t,24.9,26.3,RE);return f,c
    if t<31.4:
        AMK[0]=1;cam=zc(t,(26.3,-84,29,44,12,-2),(28.6,-78,23.5,62,14,0),(31.4,-73.6,19.8,150,18,2));f=pm(cam,.2);c=ctx(f);AMK[0]=0;cs(c,cam,.3);area(c,cam,rLP,GO,.42,7);k=S(t,28.4,29);area(c,cam,CTY['HTI'],RE,.25+.30*k,9,1);A_,B_=cam(-90.5,30.2),cam(-73.2,19.6);L=[(mix(A_[0],B_[0],s_/30),mix(A_[1],B_[1],s_/30)-120*math.sin(s_/30*math.pi)) for s_ in range(31)];u=S(t,27.0,28.4)
        if u>0:stream(c,L,t,(240,190,90),20,1,u,260)
        x,y,_=cam(-91.5,31.6);lay(c,'Louisiana',110,clip(x,350,800),y,t,26.9,28.35,-3);lay(c,'food',104,(A_[0]+B_[0])/2+60,(A_[1]+B_[1])/2-190,t,28.05,30.0,-3);x,y,_=cam(-72.6,19.0);lay(c,'Haiti today',110,clip(x,320,760),y+190,t,29.95,99,-3);glow(c,'The plan',180,W/2,330,t,26.5,28.3,YL);glow(c,'Sugar',210,W/2,330,t,28.5,30.6,WH);return f,c
    if t<34.25:
        f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([92,54,60])*(1-y)+np.float32([70,140,240])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;c=ctx(f);path(c,[(-20,1330),(180,1180),(420,1280),(700,1120),(960,1260),(W+20,1200),(W+20,H),(-20,H)],True);rgb(c,(46,60,52),1);c.fill();c.rectangle(0,1420,W,H);rgb(c,(60,92,50),1);c.fill()
        for i in range(30):
            x=20+i*37;h_=150+26*math.sin(i*2.1);path(c,[(x,1470),(x+8*math.sin(t*2+i),1470-h_)]);c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(112,148,66),1);c.stroke();[(path(c,[(x+4,1470-h_*k),(x+44*s_,1470-h_*k-44)]),c.set_line_width(9),rgb(c,(134,176,78),1),c.stroke()) for k,s_ in((.55,1),(.75,-1),(.98,1))]
        cols=((214,90,70),(240,220,190),(70,120,180),(220,170,70),(120,160,90))
        for i,(x,yy,q) in enumerate(((130,1560,1.0),(360,1540,1.0),(600,1550,1.02),(840,1540,1.0),(1010,1570,1.0),(230,1720,1.25),(520,1740,1.32),(800,1720,1.25))):per_(c,x,yy-14*abs(math.sin(t*6+i)),q*pop(t,31.4+.04*i,.3),cols[i%5],(26,20,20),1 if t>32.7 else 0,i%2)
        glow(c,'They fought back',130,W/2,330,t,31.6,33.2,YL);glow(c,'Freedom',210,W/2,330,t,33.35,34.25,GR);return f,c
    if t<36.0:
        AMK[0]=0;cam=zc(t,(34.25,-34,34,14,6,-2),(36.0,-55,27,18,8,0));f=pm(cam,.15);c=ctx(f);area(c,cam,CTY['FRA'],UB,.55,7);area(c,cam,CTY['HTI'],RE,.6,8);L=P(cam,smooth([(-4.4,48.3),(-14,44),(-34,34),(-56,24),(-70,20.6),(-72.4,19.9)],14));u=S(t,34.3,36.0);dash(c,part(L,u),7,.9)
        for k in range(4):p=part(L,max(.01,u-.07*k))[-1];sail(c,p[0]+(k%2)*46,p[1]+40*(k%2)-10*k,.72*pop(t,34.3+.06*k,.25),t+k)
        glow(c,'An army',190,W/2,330,t,34.5,36.0,RE);return f,c
    f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([70,50,52])*(1-y)+np.float32([64,96,120])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;c=ctx(f);n=0;r=np.random.default_rng(5);od=r.permutation(40)
    for i in range(40):
        a=36.7+.055*list(od).index(i);g=S(t,a,a+.35)*(1 if list(od).index(i)<33 else 0);soldier(c,128+(i%8)*118,1010+(i//8)*180,.98,1-.93*g)
    for i,(x,yy,a) in enumerate(((230,820,36.5),(820,900,36.65),(560,1300,36.8),(300,1560,36.95),(880,1480,37.1))):mosq(c,x+50*math.sin(t*3+i),yy+36*math.cos(t*4+i),.82*pop(t,a,.25),t+i)
    glow(c,'Fighting',190,W/2,330,t,36.1,36.6,RE);glow(c,'+ yellow fever',160,W/2,330,t,36.65,37.6,YL);glow(c,'Most of it gone',145,W/2,330,t,37.7,38.96,RE);return f,c
def per_(c,x,y,q,col,hair,arms,skirt):person(c,x,y,q,col,hair,arms,skirt)
def E_(t):
    if t<42.9:
        cam=zc(t,(38.96,-98,39.5,36,8,0),(42.9,-99,39.5,33,6,-2));f=pm(cam,.2,.1);c=ctx(f);cs(c,cam,.3);k=S(t,40.6,42);area(c,cam,rUS,UB,.35,5,.7);area(c,cam,rLP,tuple(int(mix(a,b,k)) for a,b in zip(GO,(150,150,156))),.55,9,1);x,y,_=cam(-99,41);napo(c,W/2+30,1700,1.35*pop(t,39.1,.3),t);tagp(c,x,y,'$$$$' if t<41.2 else ('$$$' if t<41.7 else ('$$' if t<42.1 else '$')),1.15*pop(t,40.7,.3));glow(c,'Worth less now',140,W/2,330,t,41.3,42.9,RE);return f,c
    cam=zc(t,(42.9,-1,50,52,10,-2),(46.49,-1.5,50.3,60,14,0));f=pm(cam,.2);c=ctx(f);area(c,cam,CTY['FRA'],UB,.45,9);area(c,cam,CTY['GBR'],RE,.45*S(t,43.7,44.1),9,S(t,43.7,44.1));x,y,_=cam(2.2,46.8);lay(c,'France',130,x,y,t,43.1,99,-3);x,y,_=cam(-1.4,52.8);lay(c,'Britain',124,x,y,t,43.8,99,-3)
    x,y,_=cam(-.2,50.1);q=pop(t,44.5,.3)*(1-S(t,45.2,45.4));bolt(c,x,y-130,250*max(.01,q),t,2) if q>.05 else 0
    if t>45.4:coins(c,330,1560,t,45.5)
    glow(c,'A new war',180,W/2,330,t,43.4,45.2,RE);glow(c,'He needs money',140,W/2,330,t,45.35,46.49,YL);return f,c
def F(t):
    if t<50.75:
        cam=zc(t,(46.49,-92.5,33,62,12,-2),(48.5,-94,35,50,10,0),(50.75,-98.5,39.5,36,8,0));f=pm(cam,.2);c=ctx(f);cs(c,cam,.35);area(c,cam,rUS,UB,.38,5,.8);x,y,_=cam(*NO);u=S(t,48.6,49.5);R_=80+2300*u
        if u<1:c.save();c.new_path();c.arc(x,y,R_,0,7);c.clip()
        area(c,cam,rLP,GO,.60*S(t,47.8,48.2) if u<=0 else .60,12)
        if u<1:c.restore();c.new_path();c.arc(x,y,R_,0,7);c.set_line_width(12);rgb(c,GR,1-u*.6);c.stroke()
        pin(c,x,y,.95);lay(c,'New Orleans',90,clip(x,300,770),y+80,t,46.6,48.6,-3);x,y,_=cam(-99.5,41);lay(c,'All of it?',165,x,y,t,49.0,99,-3);tagp(c,W/2+30,1530,'$15 million',1.25*pop(t,49.75,.3));glow(c,'A surprise',175,W/2,330,t,47.2,48.6,YL);return f,c
    f,c=room(1+.03*(t-50.75));gent(c,320,1620,1.75*pop(t,50.8,.3),(96,60,48),(150,140,130),1 if t>53.1 else 0,0,t,0);gent(c,760,1620,1.75*pop(t,50.95,.3),(48,84,66),(96,66,44),1 if t>53.1 else 0,0,t+1,0);lay(c,'Livingston',84,320,1700,t,51.0,99,0);lay(c,'Monroe',84,760,1700,t,51.1,99,0);glow(c,'No permission',150,W/2,330,t,51.5,53.0,RE);glow(c,'Yes!',280,W/2,350,t,53.15,54.25,GR)
    if 51.6<t<53:lay(c,'?',150,320,1010,t,51.6,53.0,-8);lay(c,'?',150,760,1010,t,51.75,53.0,8)
    return f,c
NAT=(('Lakota',-101.5,44.9),('Mandan',-101.0,47.4),('Osage',-94.4,37.6),('Pawnee',-97.6,40.6),('Crow',-108.2,45.6),('Blackfeet',-110.6,47.8),('Cheyenne',-103.8,43.0),('Arapaho',-105.0,39.4),('Comanche',-101.5,36.2),('Caddo',-93.9,33.0),('Omaha',-95.9,42.6),('Quapaw',-92.2,35.2))
def G(t):
    cam=zc(t,(54.25,-101,40.4,42,10,-2),(58.09,-101,40.6,46,8,0));f=pm(cam,.2,.05);c=ctx(f);area(c,cam,rLP,(214,120,60),.42,9);cs(c,cam,.10)
    for i,(n,lo,la) in enumerate(NAT):x,y,_=cam(lo,la);x=clip(x,190,850);tepee(c,x,y-8,.42*pop(t,55.0+.09*i,.3)) if 0 else None;c.new_path();c.arc(x,y+44,9*pop(t,55.0+.09*i,.3)+.01,0,7);rgb(c,YL,1);c.fill();lay(c,n,66,x,y,t,55.0+.09*i,99,-3)
    glow(c,'Native nations',150,W/2,330,t,55.4,56.6,WH);glow(c,'Nobody asked them',122,W/2,330,t,56.75,58.09,RE);return f,c
def I(t):
    cam=zc(t,(58.09,-100,40,40,8,-2),(61.2,-100,39.6,41,6,0),(65,-93.5,33.4,64,16,2));f=pm(cam,.22);c=ctx(f);cs(c,cam,.5);CL_=((255,120,90),(255,190,60),(110,210,110),(80,180,255),(190,130,255));n=0
    for i,k in enumerate(LST):
        q=S(t,58.7+.085*i,58.95+.085*i);n+=q>.5;area(c,cam,rP[k],CL_[(i*2)%5],.50*q,4,q)
    ln_=rLP;area(c,cam,ln_,WH,0,9,1)
    if 58.7<t<61.35:s_=f'{max(1,n)} states';su,w,h=text(s_,190,WH,XB)[:3];c.set_source_surface(su,W/2-w/2,250);c.paint_with_alpha(1-S(t,61.15,61.35))
    lay(c,'all or part of',84,W/2,220,t,58.9,61.2,0);x,y,_=cam(*NO);pin(c,x,y,1.25*pop(t,62.6,.3));lay(c,'New Orleans',118,clip(x,350,660),y+90,t,62.85,99,-3);glow(c,'It began with one city',112,W/2,330,t,62.7,99,YL);return f,c
CUT=[9.83,17.8,21.9,24.3,26.3,31.4,34.25,36.0,38.96,42.9,46.49,50.75,54.25,58.09]
SCN=[A,B,Cc,Cc,D,D,D,D,D,E_,E_,F,F,G,I]
