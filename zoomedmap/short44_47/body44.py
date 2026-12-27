exec(open('/home/claude/lib44.py').read())
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150);M8=zlay('/home/claude/v44/m8.png',-86.6,30.7,8,150)
_us=uu([sg(k) for k in('AL','FL','GA','MS','LA','TN','SC','NC','AR','TX')]);match(M8,DAY,_us,.5)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,DAY,M8],al=[1,lz(cam,12,18),lz(cam,16,26),lz(cam,95,140)],bg=(112,66,24),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
AB,FO,SP=(60,150,255),(255,130,40),(255,205,50)
AP=[(-84.863,30.709),(-84.93,30.55),(-85.01,30.40),(-85.05,30.2),(-85.13,30.0),(-85.06,29.85),(-85.0,29.70)]
_w=Pg([(-88.5,32),(-84.863,32)]+AP+[(-85.0,28.5),(-88.5,28.5)]);AL,FL=sg('AL'),sg('FL');PH=FL.intersection(_w);EF=FL.difference(_w)
MID=uu([sg('MS'),AL]).intersection(bx(-89.9,29,-87,31));WES=sg('LA').intersection(Pg([(-91.62,31),(-91.35,30.7),(-91.2,30.45),(-90.7,30.33),(-90.4,30.28),(-90.1,30.35),(-89.5,30.15),(-89.5,31)]))
rAL,rFL,rPH,rMID,rWES,rEF=map(rings,(AL,FL,PH,MID,WES,EF));SPN=rings(uu([FL.buffer(.02),MID.buffer(.02),WES.buffer(.02)]))
OT=[r for k in('GA','MS','LA','TN','SC') for r in rings(sg(k))]
PD=[p for L in sorted(river_('Perdido',b=(-88.5,30,-87,31.5)),key=lambda L:-L[0][1]) for p in L]+[(-87.45,30.40),(-87.52,30.28)]
BOR=[(-87.60,31.0),(-85.0,31.0)]
def base(c,cam):edge(c,cam,OT,3,.55);edge(c,cam,rAL,4,.8);edge(c,cam,rFL,4,.8)
def A(t):
    cam=zc(t,(0,-86.9,32.2,150,36,-6),(2.6,-86.8,30.9,235,26,2),(6.7,-86.4,30.6,270,20,0));f=pm(cam);c=ctx(f);base(c,cam);area(c,cam,rAL,AB,.40,8);u=S(t,1.6,2.4);area(c,cam,rPH,FO,.50*u,9*u+.01,u)
    if t>1.7:gline(c,part([p[:2] for p in P(cam,BOR)],S(t,1.8,2.6)),RE,18)
    x,y,_=cam(-86.8,32.4 if t<2 else 31.55);lay(c,'Alabama',150,clip(x,350,730),max(y,560),t,.1,99,-4);x,y,_=cam(-86.0,30.62);lay(c,'Florida',104,clip(x,250,800),y,t,1.9,99,-3);tagp(c,W/2,1330,'FOR SALE?',1.05*pop(t,4.75,.35));glow(c,'Cut off',200,W/2,330,t,2.05,3.75,RE);glow(c,'A deal',200,W/2,330,t,4.7,6.7,YL);return f,c
def B(t):
    cam=zc(t,(6.7,-86.3,30.6,250,24,2),(9.2,-85.6,30.2,175,20,0),(13.4,-86.3,29.6,96,18,-2),(16.6,-86.4,29.7,102,14,1));f=pm(cam);c=ctx(f);base(c,cam);k=S(t,9.4,10.4);area(c,cam,rFL,FO,.45*(1-k),7*(1-k)+.01,1-k)
    if t<9.6:area(c,cam,rPH,YL,(.30+.18*math.sin(t*7))*(1-k),0)
    if k>0:
        area(c,cam,SPN if t>13.6 else rFL,SP,.50*k,9,k)
        if t>13.6:g_=1-S(t,13.6,14.8);[area(c,cam,r,(90,110,120),.55*g_) for r in(rMID,rWES)]
    glow(c,'The handle',170,W/2,330,t,7.9,9.25,YL);glow(c,'Spain',220,W/2,330,t,9.75,11.0,SP);glow(c,'Almost 300 years',135,W/2,330,t,11.05,13.3,WH);x,y,_=cam(-81.9,28.6);crown(c,min(x,900),y-40,.62*pop(t,9.8,.35))
    if t>13.7:a,b=cam(-84.6,30.55),cam(-91.3,30.72);arrow(c,a[:2],(mix(a[0],b[0],S(t,13.8,15.2)),mix(a[1],b[1],S(t,13.8,15.2))-90*0),WH,16)
    glow(c,'Spanish Florida',140,W/2,330,t,13.9,16.6,SP);lay(c,'about 1790',84,W/2,455,t,14.3,16.6,-3);return f,c
def Cc(t):
    cam=zc(t,(16.6,-87.4,30.3,128,20,-3),(21.5,-88.7,30.6,200,20,2),(23.3,-87.6,30.7,420,26,0),(24.9,-87.6,30.7,440,24,1),(28.0,-88.0,30.9,330,20,0),(29.4,-86.3,30.1,170,16,0),(32.45,-84.9,29.3,122,12,0));f=pm(cam);c=ctx(f);base(c,cam);a,b,d=S(t,20.1,20.8),S(t,21.4,22.1),S(t,29.7,30.6);m=lambda k,q=SP:tuple(int(mix(u,v,k)) for u,v in zip(q,AB))
    area(c,cam,rWES,m(a),.50*(1-S(t,26,27)*.6),7,1);area(c,cam,rMID,m(b),.50,7,1);o=tuple(int(mix(u,v,d)) for u,v in zip(SP,FO));area(c,cam,rFL,o,.50,8,1);area(c,cam,rAL,AB,.36*S(t,25.0,25.6),6*S(t,25,25.6)+.01,S(t,25,25.6))
    if 23.0<t<28.8:stream(c,P(cam,PD),t,(40,210,255),16,1,S(t,23.1,23.9),200,0)
    x,y,_=cam(-90.4,30.75);lay(c,'1810',96,clip(x,180,880),y,t,20.3,23.0,-3);x,y,_=cam(-88.3,30.72);lay(c,'1813',96,clip(x,180,880),y,t,21.7,23.0,-3)
    glow(c,'Piece by piece',150,W/2,330,t,17.9,19.95,AB);glow(c,'Perdido River',145,W/2,330,t,23.7,24.95,(40,210,255));q=pop(t,26.9,.3)
    if q>.02 and t<28.75:
        x,y,_=cam(-87.95,30.45);c.new_path();c.arc(x,y,210*q,0,7);c.set_line_width(13);rgb(c,YL,1);c.stroke();lay(c,'Mobile',96,x,y-262,t,27.6,28.75,-3)
    glow(c,'Small coast',160,W/2,330,t,26.2,28.7,YL);year(c,'1821',430,t,29.2,30.7);glow(c,'One Florida',165,W/2,330,t,30.95,32.45,FO);lay(c,'1822',110,W/2,465,t,31.1,32.45,-3);return f,c
def D(t):
    cam=zc(t,(32.45,-86.4,31.2,205,30,-4),(38.4,-85.9,30.9,190,24,2));f=pm(cam);c=ctx(f);base(c,cam);area(c,cam,rAL,AB,.36,7);area(c,cam,rPH,FO,.42,7);area(c,cam,rEF,FO,.26,0)
    for i,(lo,a) in enumerate(((-87.1,32.7),(-86.35,32.95),(-85.55,33.2))):
        u=S(t,a,a+1.9);p=cam(lo,mix(32.3,30.72,u));person(c,p[0],p[1]+40,.62*pop(t,a,.3)*(1-S(t,34.8,35.1)),((230,90,70),(240,170,50),(70,160,100))[i],(40,28,24),0,i%2)
    if t>34.9:
        a_,b_=cam(-86.75,30.75),cam(-86.75,32.2);k=S(t,35.2,36.2);arrow(c,a_[:2],(mix(a_[0],b_[0],k),mix(a_[1],b_[1],k)),GR,20) if k>.05 else 0
        L=P(cam,[(-86.0,30.6),(-85.2,30.52),(-84.6,30.42),(-83.9,30.4),(-83.2,30.3)]);dash(c,part([p[:2] for p in L],S(t,36.9,37.9)),12);cross(c,min(880,L[2][0]),L[2][1],80,pop(t,37.75,.25))
    x,y,_=cam(-86.9,32.55);lay(c,'Alabama',110,clip(x,300,780),y-120,t,32.6,99,-3);glow(c,'Families',185,W/2,330,t,32.9,34.6,YL);glow(c,'Easier trade',160,W/2,330,t,35.1,38.42,GR);return f,c
@SC
def deed(c,s1=0,s2=0,tear=0):                           # contract with two stamps
    for sd in(-1,1) if tear else (0,):
        c.save();c.translate(sd*tear*150,abs(sd)*tear*60);c.rotate(sd*tear*.16)
        if sd:
            Z_=[(0 if i%2 else 34*sd*.6,-330+i*66) for i in range(11)];path(c,Z_+[(sd*420,330),(sd*420,-330)],True);c.clip()
        rr_(c,-292,-318,600,660,16);rgb(c,(0,0,0),.35);c.fill();rr_(c,-300,-330,600,660,14);rgb(c,(248,238,212),1);c.fill_preserve();c.set_line_width(6);rgb(c,(150,120,76),1);c.stroke()
        c.rectangle(-300,-322,600,96);rgb(c,(96,64,36),1);c.fill();su,w,h=text('AGREEMENT',70,WH,XB)[:3];c.set_source_surface(su,-w/2,-270-h/2);c.paint()
        for i in range(6):path(c,[(-230,-190+i*42),(230 if i%3!=2 else 90,-190+i*42)]);c.set_line_width(9);rgb(c,(176,156,122),1);c.stroke()
        for (x,s_,k,cc) in((-145,'ALABAMA',s1,AB),(145,'FLORIDA',s2,FO)):
            if k>.02:c.save();c.translate(x,185);c.rotate(-.12);c.scale(k,k);c.new_path();c.arc(0,0,104,0,7);rgb(c,cc,1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();su,w,h=text(s_,36,WH,XB)[:3];c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
        c.restore()
def E_(t):
    if t<41.46:
        cam=zc(t,(38.42,-86.3,30.9,190,20,0),(41.46,-86.2,30.7,215,18,1));f=pm(cam,.3,.22);c=ctx(f);base(c,cam);area(c,cam,rAL,AB,.30,6);area(c,cam,rPH,FO,.40,6);year(c,'1869',430,t,38.7,40.3);deed(c,W/2,1060,1.15*pop(t,39.6,.35),pop(t,40.3,.22),pop(t,40.75,.22));glow(c,'Signed',200,W/2,330,t,40.35,41.46,GR);return f,c
    if t<45.6:
        cam=zc(t,(41.46,-86.0,30.6,215,18,1),(45.6,-85.9,30.4,250,18,-1));f=pm(cam);c=ctx(f);base(c,cam);area(c,cam,rAL,AB,.38,7);u=S(t,43.9,44.7);area(c,cam,rPH,tuple(int(mix(a,b,u)) for a,b in zip(FO,AB)),.50,8);coins(c,W/2+40,1530,t,41.9) if t<43.95 else 0
        stream(c,P(cam,AP),t,(40,210,255),17,1,S(t,44.1,44.8),200,0) if t>44.1 else 0;glow(c,'$1 million',190,W/2,330,t,42.3,43.9,YL);x,y,_=cam(-85.0,29.7);lay(c,'Apalachicola River',84,min(x,600),y+95,t,44.3,99,-2);glow(c,'The proposal',150,W/2,330,t,44.0,45.6,AB);return f,c
    if t<48.24:
        cam=zc(t,(45.6,-86.2,30.55,300,16,1),(48.24,-86.2,30.55,325,14,0));f=pm(cam,.3,.2);c=ctx(f);area(c,cam,rAL,AB,.34,6);area(c,cam,rPH,FO,.46,8);ballot(c,W/2,930,1.7*pop(t,45.75,.3)*(1-S(t,47.0,47.25)),t,1);k=S(t,47.2,47.8)
        if t>47.1:
            for x,n,mx,cc in((330,1162,560,GR),(750,681,328,RE)):
                h_=mx*k;c.rectangle(x-120,1480-h_,240,h_+.01);rgb(c,cc,1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();lay(c,f'{int(n*k):,}',92,x,1480-h_-62,t,47.15,99,0);lay(c,'Yes' if x<500 else 'No',92,x,1548,t,47.15,99,0)
        glow(c,'They voted',170,W/2,330,t,46.2,47.35,WH);glow(c,'63% yes',200,W/2,330,t,47.3,48.24,GR);return f,c
    cam=zc(t,(48.24,-85.6,30.6,205,18,0),(53.95,-85.3,30.4,225,16,-1));f=pm(cam,.3,.22);c=ctx(f);base(c,cam);area(c,cam,rFL,FO,.36,7);area(c,cam,rAL,AB,.30,6)
    if t<51.1:gent(c,340,1560,2.6*pop(t,48.35,.3),(52,62,96),(150,140,130),1 if t>50 else 0,0,t);lay(c,'Governor',92,340,1650,t,48.6,99,0);tagp(c,770,1240,'$1M',1.15*pop(t,49.3,.3));cross(c,770,1400,100,pop(t,50.25,.25));glow(c,'Too low',200,W/2,330,t,50.1,51.12,RE)
    else:deed(c,W/2,1060,1.15*pop(t,51.15,.3),1,1,S(t,52.85,53.4));glow(c,'Florida never agreed',114,W/2,330,t,51.6,52.8,RE);glow(c,'Deal dead',180,W/2,330,t,52.85,53.95,RE)
    return f,c
def G(t):
    cam=zc(t,(53.95,-86.2,31.3,185,22,-2),(57.64,-86.1,31.1,200,18,1));f=pm(cam);c=ctx(f);base(c,cam);area(c,cam,rAL,AB,.36,7);area(c,cam,rFL,FO,.42,8)
    for i,(lo,a) in enumerate(((-87.0,54.5),(-86.3,54.85),(-85.6,55.2))):
        u=S(t,a,a+.55)*(1-.55*S(t,a+.6,a+1.0));p,q=cam(lo,32.6),cam(lo,31.05);arrow(c,p[:2],(mix(p[0],q[0],u),mix(p[1],q[1],u)),AB,20) if u>.05 else 0
    gline(c,[p[:2] for p in P(cam,BOR)],RE,mix(8,20,pop(t,55.0,.3)));lock(c,cam(-86.2,30.6)[0],cam(-86.2,30.6)[1]+110,1.0*pop(t,56.4,.3));glow(c,'Tried again',165,W/2,330,t,54.5,55.8,AB);glow(c,'Not for sale',165,W/2,330,t,56.4,57.64,RE);return f,c
_bc=[None]
def beach(t):                                            # beach from above, drawn
    if _bc[0] is None:
        hh=H+400;y=np.arange(hh,dtype=np.float32)[:,None];x=np.arange(W,dtype=np.float32)[None];r=np.random.default_rng(3);n=cv2.resize(r.normal(0,1,(hh//40,W//40)).astype(np.float32),(W,hh),interpolation=cv2.INTER_CUBIC);fi=r.normal(0,1,(hh,W)).astype(np.float32);sh=1180+22*np.sin(x*.008)+12*np.sin(x*.021)
        d=y-sh+n*6;w=np.clip(d/420,0,1)[...,None];sea=np.float32([212,214,120])*(1-w)+np.float32([176,130,30])*w;sand=np.float32([214,234,246])+(n*3+fi*3.5)[...,None];k=np.clip(d/10+.5,0,1)[...,None];wet=np.exp(-(np.clip(-d,0,None)/34)**2)[...,None]*(1-k);o=sand*(1-k)*(1-.20*wet)+sea*k;g=np.clip((520+20*np.sin(x*.013)-y+n*20)/40,0,1)[...,None];o=o*(1-g)+(np.float32([92,150,104])+(n*10+fi*8)[...,None])*g;_bc[0]=o.clip(0,255).astype(np.uint8)
    f=np.empty((H,W,4),np.uint8);o_=int(mix(150,20,S(t,57.64,65.2)));f[...,:3]=_bc[0][o_:o_+H];f[...,3]=255;c=ctx(f);c.save();c.translate(0,-o_)
    for j,(a,sp) in enumerate(((0,.9),(70,.7),(150,.55))):
        L=[(x,1200+a+22*math.sin(x*.008)+12*math.sin(x*.021)+14*math.sin(t*sp+j)+6*math.sin(x*.03+t*2+j)) for x in range(-20,W+41,20)];path(c,L);c.set_line_width((16,9,6)[j]);rgb(c,WH,(.9,.6,.4)[j]);c.stroke()
    r=np.random.default_rng(8)
    for i in range(26):
        x,y,R_=70+(i%7)*156+r.random()*50,800+(i//7)*88+r.random()*30,38;cc=((240,70,60),(255,200,50),(50,140,230),(250,120,170))[i%4];k=pop(t,57.75+.03*i,.3)
        if k<=.02:continue
        c.new_path();c.arc(x+13,y+17,R_*k,0,7);rgb(c,(90,80,60),.35);c.fill()
        for s_ in range(8):c.new_path();c.move_to(x,y);c.arc(x,y,R_*k,s_*math.pi/4,(s_+1)*math.pi/4);c.close_path();rgb(c,cc if s_%2 else WH,1);c.fill()
        c.rectangle(x+R_+12,y-14,22,46);rgb(c,((60,170,200),(240,120,90),(120,190,90))[i%3],k);c.fill()
    for i in range(16):x,y=60+r.random()*960,1260+r.random()*330;c.new_path();c.arc(x+5*math.sin(t+i),y+4*math.cos(t*1.3+i),10,0,7);rgb(c,(110,72,50),1);c.fill();c.new_path();c.arc(x+5*math.sin(t+i),y+4*math.cos(t*1.3+i),20+4*math.sin(t*2+i),0,7);c.set_line_width(3);rgb(c,WH,.5);c.stroke()
    c.restore();q=pop(t,63.0,.35)
    if q>.02:
        c.save();c.translate(W/2,900);c.scale(q*1.5,q*1.5);sh_=lambda P_,cc:(path(c,P_,True),rgb(c,cc,1),c.fill_preserve(),c.set_line_width(7),rgb(c,WH,1),c.stroke());c.rectangle(-150,-2,320,26);rgb(c,(0,0,0),.3);c.fill();sh_([(-150,0),(-150,-190),(150,-190),(150,0)],(120,200,214));sh_([(-190,-180),(0,-320),(190,-180)],(236,110,90));c.rectangle(-34,-104,68,104);rgb(c,(250,250,246),1);c.fill();[(c.rectangle(x,-150,64,70),rgb(c,(40,70,110),1),c.fill()) for x in(-124,60)];c.restore()
    tagp(c,W/2,1230 if t>63 else 1010,'$1,000,000',1.15*pop(t,61.35,.35));glow(c,'Today',200,W/2,330,t,57.7,59.2,WH);glow(c,'Famous beaches',145,W/2,330,t,59.4,61.1,YL);glow(c,'One house',185,W/2,330,t,63.05,99,YL);return f,c
CUT=[6.7,16.6,32.45,38.42,41.46,45.6,48.24,51.12,53.95,57.64]
SCN=[A,B,Cc,D,E_,E_,E_,E_,E_,G,beach]
