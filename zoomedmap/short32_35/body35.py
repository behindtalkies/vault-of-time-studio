exec(open('/home/claude/t3dw.py').read())
SK=dict(haze=(196,170,140),sky=((120,74,34),(200,172,140)));cZ=np.load('cZ.npy');hZ=np.load('hZ.npy');hT=cv2.imread('hT.png')
CH=P3(cZ,cv2.imread('cT.png'),1/2100.*14,np.ones_like(cZ),**SK);HA=P3(hZ,hT,1/360.*3.2,np.ones_like(hZ),**SK);RU=json.load(open('/home/claude/v33/rus.json'))
CP=[(1896,2257),(1851,2188),(1716,2130),(1595,2085),(1412,2051),(1333,1998),(1163,1947),(1060,1932),(907,1820),(861,1810),(598,1673),(461,1607),(403,1444),(385,1306),(367,1092),(341,891),(212,481),(89,282)]
CL_=[(-155.6,19.5),(-157,21),(-159.5,22),(-161.9,23.06),(-166.3,23.9),(-168,25),(-171.7,25.8),(-174,26),(-177.4,28.2),(-178.3,28.4),(176,31),(172.3,32.1),(171.6,35),(170.6,38),(170.6,41),(170,44.5),(168,51),(164.5,53)]
def dens(P,n=14):return [(mix(a[0],b[0],k/n),mix(a[1],b[1],k/n)) for a,b in zip(P,P[1:]) for k in range(n)]+[P[-1]]
CPd=dens(CP);CLd=dens([(lo%360,la) for lo,la in CL_])
def ring(c,x,y,r,q,col=RE):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(1,.42);c.new_path();c.arc(0,0,r*q,0,7);c.restore()
    for ww,cc in((20,col),(9,WH)):c.set_line_width(ww);rgb(c,cc,1);c.stroke_preserve()
    c.new_path()
def vw(g,t,k,hz,lev,zoff=0):q=g.view(*K(t,*k));f=q.draw(t,hz=hz,lev=lev);return q,f,ctx(f)
def tag(c,g,x,y,s,z,t,a,b,up=0,dy=-70,col=None):
    p=g(x,y,up)
    if p:lay(c,s,z,clip(p[0],200,870),p[1]+dy,t,a,b,-3)
    return p
def A(t):
    lev=1-6200*S(t,.45,2.5)**1.6;q,f,c=vw(HA,t,((0,1010,2010,360,1130,1100,1000,440),(3.7,1130,1960,300,1150,1080,1060,430)),(1700,2700),lev);u=S(t,.45,2.5)
    glow(c,'Drain the ocean',150,W/2,300,t,-.3,1.95,BL);return f,c
def B(t):
    q,f,c=vw(CH,t,((2.75,2050,2440,150,1600,2000,1150,440),(5.8,1960,2330,300,1380,1960,1100,420),(8.0,1500,2330,520,1000,1760,1050,360)),(1700,3000),-8000)
    u=S(t,5.05,6.2)
    if u>0:
        for L in q.line(part(CPd,u),up=700,slack=1.12):gline(c,L,OG,9,.95)
    p=q(1896,2257,900)
    if p and t<6:
        k=pop(t,4.2,.3)*(1-R(t,5.7,6));x,y=clip(p[0],160,900),p[1]-40
        if k>.02:path(c,[(x,y-10),(x-52*k,y-86*k),(x-20*k,y-86*k),(x-20*k,y-200*k),(x+20*k,y-200*k),(x+20*k,y-86*k),(x+52*k,y-86*k)],True);rgb(c,YL,1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke()
    glow(c,'Just the tip',165,W/2,300,t,4.65,5.9,YL);glow(c,'125+ volcanoes',150,W/2,300,t,6.05,8.0,OG);return f,c
def gl(t):
    v=K(t,(8.0,196,30,math.log(900)),(11.5,184,40,math.log(820)));g=Globe(v[0],v[1],math.exp(v[2]));f=g.draw(1.16);c=ctx(f);r=S(t,10.5,10.95)
    for L in RU:
        Q=[p for p in (g(*p) for p in L) if p[2]>.02]
        if len(Q)>3 and r>0:path(c,Q,True);rgb(c,RE,.45*r);c.fill()
    G=[p[:2] for p in (g(*p) for p in CLd)];gline(c,part(G,S(t,8.05,9.9)),OG,13);m=int(round(3900*S(t,8.1,9.5)/50)*50)
    glow(c,'Almost 4,000 miles',130,W/2,300,t,8.3,10.35,YL);x,y,_=g(204,19.9);lay(c,'Hawaii',92,clip(x,190,850),y+70,t,8.1,99,-3);x,y,_=g(157,60);lay(c,'Russia',140,clip(x,250,800),y-40,t,10.55,99,-4);return f,c
def once(t):
    q,f,c=vw(CH,t,((11.5,1700,2330,170,1200,1960,1150,470),(14.5,1520,2240,120,1080,1900,1200,500)),(1200,2300),-8000);
    for i,(x,y) in enumerate(((1595,2085),(1412,2051),(1333,1998),(1163,1947),(1060,1932),(907,1820))):
        p=q(x,y,150);k=pop(t,11.8+.13*i,.3)
        if p and 0<p[0]<W:ring(c,p[0],p[1],min(120,26000/p[2]),k,GR)
    glow(c,'Once islands',165,W/2,300,t,12.0,13.4,GR);glow(c,'What happened?',150,W/2,300,t,13.55,14.5,RE);return f,c
# ---- cut through the sea floor -------------------------------------------------
SEA,FL,HX=830,1090,700                                 # sea level, sea floor, hot spot x
rn_=np.random.default_rng(5);_nz=cv2.resize(rn_.normal(0,1,(60,34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);_nz+=.6*cv2.resize(rn_.normal(0,1,(240,135)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);_nz+=.6*rn_.normal(0,1,(H,W)).astype(np.float32)
def _bg():
    y=np.arange(H,dtype=np.float32);o=np.zeros((H,W,3),np.float32)
    def band(a,b,c0,c1):k=((y[a:b]-a)/(b-a))[:,None,None];o[a:b]=np.float32(c0)*(1-k)+np.float32(c1)*k
    band(0,SEA,(196,128,62),(238,206,166));band(SEA,FL,(198,132,40),(118,62,14));band(FL,FL+130,(70,82,96),(52,62,80));band(FL+130,H,(34,56,150),(20,30,92))
    a=np.where(y<SEA,1.2,np.where(y<FL,2.,9.))[:,None,None]
    return np.clip(o+a*_nz[...,None],0,255).astype(np.uint8)
BG=_bg();BGF=np.dstack([BG,np.full((H,W),255,np.uint8)])
_e=np.array([0]+list(np.cumsum(rn_.normal(0,1,90))));_e-=np.linspace(_e[0],_e[-1],91);_e/=abs(_e).max()
def volc(c,x,top,wear,al=1.,hot=0,green=0):            # one volcano; top = y of the summit, wear 0..1 flattens and cuts it
    base=FL+6;h=base-top
    if h<4:return
    w=250+h*.62;n=46;L=[];R0=[]
    for k in range(n+1):
        u=k/n;pr=(1-u)**1.35;cap=1-.0*wear;yy=base-h*min(pr,1-.10*wear)/(1-.10*wear if wear else 1);L.append((u*w,yy))
    J=lambda i,s_:7*_e[(i*2+(0 if s_<0 else 45))%91]*(1+2.0*wear)
    P_=[(x-a-J(i,-1)*.6,b+J(i,-1)*.5*(1 if 0<i<n else 0)) for i,(a,b) in enumerate(L)][::-1]+[(x+a+J(i,1)*.6,b+J(i,1)*.5*(1 if 0<i<n else 0)) for i,(a,b) in enumerate(L)]
    path(c,P_,True);g=C.LinearGradient(x-w*.6,0,x+w*.6,0);a_,b_=((112,84,70),(56,42,40)) if not wear else ((118,104,92),(70,62,60));g.add_color_stop_rgba(0,*[v/255 for v in a_],al);g.add_color_stop_rgba(1,*[v/255 for v in b_],al);c.set_source(g);c.fill()
    c.save();path(c,P_,True);c.clip()
    for k in range(1,7):path(c,[(p[0]*1.0+(x-p[0])*0,p[1]+k*h*.12) for p in P_]);c.set_line_width(5);rgb(c,(30,22,22),.16);c.stroke()
    if green>0 and top<SEA:c.rectangle(x-w,top-20,2*w,SEA-top+14);rgb(c,(70,150,62),.85*green);c.fill()
    if hot>0:
        path(c,[(x-20,base+40),(x-9,top-6),(x+9,top-6),(x+20,base+40)],True);rgb(c,(255,110,30),hot);c.fill();path(c,[(x-9,base+40),(x-3,top-6),(x+3,top-6),(x+9,base+40)],True);rgb(c,(255,226,120),hot);c.fill()
    c.restore();path(c,P_);c.set_line_width(4);rgb(c,(24,18,18),.55*al);c.stroke()
def puff(c,x,y,t,al,q=1.,col=(250,250,252)):
    if al<=0:return
    r=np.random.default_rng(9)
    for i in range(16):
        u=(t*.32+r.random())%1;d=(r.random()-.5)*(60+190*u)*q;c.new_path();c.arc(x+d+60*u*q,y-330*u*q,(24+78*u)*q,0,7);rgb(c,col,.34*al*(1-u)*min(1,u*8));c.fill()
def fount(c,x,y,t,al):
    r=np.random.default_rng(4)
    if al<=0:return
    for i in range(44):
        u=(t*1.1+r.random())%1;a=(r.random()-.5)*2;c.new_path();c.arc(x+a*130*u,y-(190+130*r.random())*4*u*(1-u)*al-6,3+7*r.random(),0,7);rgb(c,((255,120,30),(255,190,60),(255,236,150))[i%3],al*(1-u**3));c.fill()
def sea_(c,t,storm=0):
    P_=[(x,SEA+6*math.sin(x*.012+t*2.2)*(1+2.2*storm)+4*math.sin(x*.031-t*3)*(1+2*storm)) for x in range(-460,W+461,12)];path(c,P_+[(W+460,FL+4),(-460,FL+4)],True);g=C.LinearGradient(0,SEA,0,FL);g.add_color_stop_rgba(0,.16,.55,.80,.46);g.add_color_stop_rgba(1,.04,.20,.42,.40);c.set_source(g);c.fill();path(c,P_);c.set_line_width(7);rgb(c,(214,242,255),.9);c.stroke()
def arrows(c,t,ox,al):
    if al<=0:return
    for i in range(-1,5):
        x=(i*300-ox*1.0)%1500-200;path(c,[(x+150,FL+66),(x+44,FL+66)]);c.set_line_width(20);rgb(c,WH,.92*al);c.set_line_cap(C.LINE_CAP_BUTT);c.stroke();path(c,[(x+56,FL+30),(x,FL+66),(x+56,FL+102)],True);rgb(c,WH,.92*al);c.fill()
def sec(t):
    ox=430*S(t,22.1,27.4)+70*S(t,27.4,33)+(340*0+110*S(t,36.2,39.2));z=mix(1.0,1.10,S(t,14.5,19))if t<21.9 else mix(1.10,1.24,S(t,21.9,27.6))*mix(1,1/1.24,S(t,27.7,28.9)) if t<28.9 else 1.0+.08*S(t,28.9,31.5) if t<33 else 1.0+.05*S(t,36.1,39)
    fx,fy=(mix(HX,480,S(t,22,26)),1000) if t<28.9 else (330,860) if t<33 else (600,980);pn=(250*S(t,28.0,29.4) if t<33 else 0);M_=np.float32([[z,0,fx-z*fx+pn],[0,z,fy-z*fy]]);f=np.ascontiguousarray(cv2.warpAffine(BGF,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT));c=ctx(f);c.save();c.translate(pn,0);c.translate(fx,fy);c.scale(z,z);c.translate(-fx,-fy)
    pu=S(t,15.2,16.6);X=HX;pa=pu
    g=C.RadialGradient(X,1830,30,X,1830,560);g.add_color_stop_rgba(0,1,.80,.35,.95*pa);g.add_color_stop_rgba(.35,1,.42,.10,.75*pa);g.add_color_stop_rgba(1,.8,.1,.02,0);c.new_path();c.rectangle(-460,FL+128,W+920,H);c.set_source(g);c.fill()
    top=mix(1960,FL+120,pu)
    for w_,col,a in((150,(255,96,24),.45),(96,(255,140,40),.7),(44,(255,226,130),.9)):
        L=[(X+math.sin(y*.012-t*2.4)*16,y) for y in range(1960,int(top)-1,-16)]
        if len(L)>1:path(c,L);c.set_line_width(w_);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,col,a);c.stroke()
    for i in range(16):
        y=1900-((t*210+i*73)%760);
        if y>top:c.new_path();c.arc(X+math.sin(y*.012-t*2.4)*16+((i*37)%50-25),y,8+(i%4)*3,0,7);rgb(c,(255,236,160),.7);c.fill()
    # sea-floor plate with texture that moves
    c.save();c.rectangle(-460,FL,W+920,130);c.clip()
    for i in range(-3,14):x=(i*137-ox)%2329-500;path(c,[(x,FL),(x-34,FL+130)]);c.set_line_width(4);rgb(c,(24,28,38),.5);c.stroke();path(c,[(x+60,FL+40),(x+128,FL+52)]);c.set_line_width(4);rgb(c,(132,146,166),.35);c.stroke()
    c.restore();path(c,[(-460,FL),(W+460,FL)]);c.set_line_width(7);rgb(c,(150,166,188),.9);c.stroke()
    gr=S(t,17.0,19.6)**.8;up=.25*S(t,19.6,21.6);H0=FL-SEA;wear=S(t,28.9,31.9);sk=S(t,30.9,32.6);dead=S(t,27.5,28.3);x1=HX-ox;top1=FL-H0*1.0*gr-H0*up*2.0+wear*H0*.40+sk*H0*.24+H0*.10*S(t,36.1,39)
    if gr>0:volc(c,x1,top1,wear,1,(1-S(t,25.4,26.6))*min(1,gr*3),S(t,22.6,25)*(1-.4*wear))
    g2=S(t,37.6,39.4)
    if g2>0:volc(c,HX,FL-H0*.86*g2,0,1,1,0)
    storm=S(t,28.8,29.3)*(1-S(t,31.4,32));sea_(c,t,storm)
    h_=(1-S(t,25.4,26.4))
    if 16.9<t<22 and top1>SEA:puff(c,x1,top1+6,t,S(t,17.3,17.8)*(1-S(t,19.4,19.8)),.55)
    fount(c,x1,top1,t,S(t,19.5,19.9)*(1-S(t,24.6,25.6)));puff(c,x1,top1-10,t,S(t,19.5,20)*(1-S(t,26,27.4)),1.0,(214,214,220))
    if storm>0:
        c.push_group()
        for i,(dx,dy,r) in enumerate(((-190,0,86),(-90,-46,110),(30,-34,120),(140,0,92),(-30,26,100))):c.new_path();c.arc(x1+dx+10*math.sin(t+i),470+dy,r,0,7);rgb(c,((92,100,116),(84,92,108),(98,106,122))[i%3],1);c.fill()
        c.pop_group_to_source();c.paint_with_alpha(.96*storm)
        r=np.random.default_rng(2)
        for i in range(60):u=(r.random()+t*1.9)%1;x=x1-250+500*r.random();y=mix(540,SEA-10,u);path(c,[(x,y),(x-9,y+44)]);c.set_line_width(5);rgb(c,(200,228,255),.85*storm);c.stroke()
        for s_ in(-1,1):
            for k in range(3):u=(t*1.1+k/3)%1;x=x1+s_*mix(430,140,u);c.new_path();c.arc(x,SEA+4,34*math.sin(u*3.14),3.14,6.283);c.set_line_width(11);rgb(c,WH,.9*storm);c.stroke()
    arrows(c,t,ox,S(t,22.7,23.2)*(1-S(t,27.2,27.6))+S(t,36.2,36.6)*(1-S(t,37.6,38)));c.restore()
    T=300;glow(c,'Hot spot',185,W/2,T,t,15.9,17.2,OG);glow(c,'New island',175,W/2,T,t,20.75,21.9,GR);lay(c,'Sea floor',70,215,FL+66,t,14.7,17.0,0);lay(c,'Ocean',70,190,960,t,14.7,17.0,0);glow(c,'A few inches a year',125,W/2,T,t,23.55,25.25,YL);glow(c,'Cut off',185,W/2,T,t,26.3,27.5,BL);glow(c,'Dead volcano',160,W/2,T,t,27.95,28.9,RE);glow(c,'Sinking',185,W/2,T,t,31.1,32.1,BL);glow(c,'Next one',185,W/2,T,t,38.2,39.18,OG);return f,c
# ---- coral ring -----------------------------------------------------------------
def _at():
    n=900;y,x=np.mgrid[0:n,0:n].astype(np.float32);dx,dy=(x-450)/1.18,(y-450);th=np.arctan2(dy,dx);r=np.hypot(dx,dy)*(1+.05*np.sin(th*3+1)+.04*np.sin(th*5)+.02*np.sin(th*11+2));q=np.random.default_rng(8);n1=cv2.resize(q.normal(0,1,(60,60)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)
    Rg=np.exp(-((r-235)/20)**2);Z=np.where(r<235,-22+0*r,-22-np.clip((r-250)/60,0,4)**1.5*60);gap=np.clip(np.sin(th*4+.6)*1.6+1.1+.5*n1,-.6,1);Z=Z+Rg*(24+10*gap)+n1*1.2;isl=np.clip((Z-2.5)/2,0,1)
    d=np.clip(-Z/140,0,1)[...,None];c0=np.float32([206,214,120])*(1-d)**2.2+np.float32([128,74,16])*(1-(1-d)**2.2);sand=np.float32([196,226,242]);gr=np.float32([62,128,70])*(1+.25*n1[...,None]);b=np.clip((Z+8)/9,0,1)[...,None];c0=c0*(1-b)+np.float32([214,226,176])*b;c0=c0*(1-isl[...,None])+sand*isl[...,None];g=np.clip((Z-6)/2.5,0,1)[...,None];c0=c0*(1-g)+gr*g
    return Z,np.clip(cv2.resize(c0,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),0,255).astype(np.uint8)
aZ,aT=_at();AT=P3(aZ,aT,1.0,np.ones_like(aZ),haze=(230,196,150),sky=((196,120,52),(236,206,166)))
def coral(t):
    k=S(t,34.75,35.9);v=K(t,(32.6,450,960,330,450,440,1050,420),(36.15,470,900,300,452,450,1080,400));g=AT.view(*v);g.Z=np.ascontiguousarray(aZ-34*k);f=g.draw(t,hz=(900,1900),lev=-9999.);f2=g.draw(t,hz=(900,1900),lev=0.);D=.62*k;w=f2;b=.18+.55*k
    m=np.zeros(1);o=cv2.addWeighted(f[...,:3],1-b,f2[...,:3],b,0);f=np.dstack([o,np.full((H,W),255,np.uint8)]);f=np.ascontiguousarray(f);c=ctx(f);glow(c,'Coral ring',175,W/2,300,t,33.2,34.55,GR);glow(c,'Gone',210,W/2,300,t,35.4,36.15,BL);return f,c
def ages(t):
    q,f,c=vw(HA,t,((39.18,1640,1960,900,960,930,820,190),(43.85,1760,1900,800,1040,970,800,215)),(2300,3300),1.);
    for x,y,s_,a in((362,511,'Kauai',39.55),(1497,1318,'Big Island',42.0)):
        p=q(x,y,200)
        if p:
            ring(c,*q(x,y,0)[:2],70 if s_=='Kauai' else 250,pop(t,a+.05,.3)*(1-R(t,41.8,42)) if s_=='Kauai' else 0,YL);lay(c,s_,120,clip(p[0],320,660),p[1]-190,t,a,99,-3)
            lay(c,'5 million years' if s_=='Kauai' else '1 million years',84,clip(p[0],360,640),p[1]-88,t,40.4 if s_=='Kauai' else 42.95,99,-3)
    return f,c
LX,LY=1598,1489
def loi(t):
    lev=1-3300*S(t,47.6,48.8);q,f,c=vw(HA,t,((43.85,1860,1840,330,1500,1330,1100,430),(47.6,1760,1760,215,1560,1420,1150,420),(50.1,1740,1720,185,1570,1430,1150,420)),(1500,2600),lev)
    a,b=(1560,1405),(LX,LY);A_,B_=q(*a,0,0),q(*b,0,0);u=S(t,46.0,46.7)
    if u>0 and t<48:gline(c,part([A_[:2],B_[:2]],u),WH,9)
    x,y=B_[:2];ring(c,x,y,110,pop(t,46.7,.3)*(1-R(t,47.7,48)),RE);glow(c,'Right now',175,W/2,300,t,44.65,45.7,RE);glow(c,'20 miles away',155,W/2,300,t,46.05,47.75,YL);ring(c,*q(LX,LY)[:2],120,pop(t,48.3,.3),RE);glow(c,'New volcano',165,W/2,300,t,48.2,49.95,OG)
    return f,c
def gap(t):
    z=1.42+.12*S(t,50.1,52.6);fx,fy=540,900;M_=np.float32([[z,0,fx-z*fx],[0,z,fy-z*fy]]);f=np.ascontiguousarray(cv2.warpAffine(BGF,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT));c=ctx(f);c.save();c.translate(fx,fy);c.scale(z,z);c.translate(-fx,-fy)
    volc(c,40,560,0,1,0,1);top=SEA+118;volc(c,640,top,0,1,1,0);sea_(c,t);puff(c,640,top,t,.8,.35);k=S(t,50.4,51.1);x=640;path(c,[(x,top-12),(x,mix(top-12,SEA+6,k))]);c.set_line_width(12);rgb(c,YL,1);c.set_line_cap(C.LINE_CAP_BUTT);c.stroke()
    for y in(top-12,mix(top-12,SEA+4,k)):path(c,[(x-46,y),(x+46,y)]);c.set_line_width(9);rgb(c,WH,1);c.stroke()
    c.restore();glow(c,'3,000 feet to go',140,W/2,300,t,50.6,52.6,YL);lay(c,'Big Island',84,250,620,t,50.15,52.6,-3);return f,c
_y,_x=np.mgrid[0:hZ.shape[0],0:hZ.shape[1]].astype(np.float32);_r=np.hypot(_x-LX,_y-LY)*(1+.10*np.sin(np.arctan2(_y-LY,_x-LX)*3+1)+.07*np.sin(np.arctan2(_y-LY,_x-LX)*7));CONE=2150*np.exp(-(_r/34)**1.5);_w=np.clip(1-(_r-22)/16,0,1);_w=cv2.resize(_w,None,fx=2,fy=2)[...,None];_n=cv2.resize(np.random.default_rng(1).normal(0,1,(1003,1003)).astype(np.float32),(4012,4012),interpolation=cv2.INTER_CUBIC)[...,None]
hT2=np.clip(hT*(1-_w)+np.float32([58,60,70])*(1+.22*_n[:hT.shape[0],:hT.shape[1]])*_w,0,255).astype(np.uint8);HN=P3(hZ,hT2,1/360.*3.2,np.ones_like(hZ),**SK)
def nxt(t):
    u=S(t,53.4,56.4);HN.Z=np.ascontiguousarray(hZ+CONE*u);q,f,c=vw(HN,t,((52.6,1672,1606,82,1580,1450,1100,440),(57.9,1650,1588,60,1578,1445,1120,460)),(1500,2600),1.);s_=q(LX,LY);x,y=s_[:2];top=hZ[LY,LX]+CONE[LY,LX]*u;B_=q(LX,LY,0,0)
    if top<0:puff(c,B_[0],B_[1],t,S(t,53.6,54.4),.6)
    else:puff(c,x,y+4,t,1,.8,(226,226,232));fount(c,x,y+4,t,.55)
    glow(c,'Thousands of years',130,W/2,300,t,53.0,54.65,YL);glow(c,'Next island',175,W/2,300,t,55.4,99,GR);return f,c
CUT=[2.75,8.0,11.5,14.5,32.6,36.15,39.18,43.85,50.1,52.6]
SCN=[A,B,gl,once,sec,coral,sec,ages,loi,gap,nxt]
