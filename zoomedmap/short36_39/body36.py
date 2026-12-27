exec(open('/home/claude/t3dw.py').read());exec(open('/home/claude/lib36.py').read())
DAY=Lay('/home/claude/v31/day.png',-136,56,70,0);CL=zlay('close.png',-99.4617,35.040,15,80);MI=zlay('mid.png',-99.4617,35.040,12,80)
Zt,Ms,Lb=np.load('Z.npy'),np.load('M.npy'),np.load('L.npy');TX={k:cv2.imread(f'T{k}.png') for k in('','0','g','w','d')};g0=P3(Zt*0,TX['0'],1.,np.zeros_like(Zt),haze=(214,196,176),sky=((190,130,66),(226,206,184)));_yy,_xx=np.mgrid[0:Zt.shape[0],0:Zt.shape[1]].astype(np.float32);_ck=[None]
def land(F,bt,key=None,dust=0):                        # F = how much of each tree row stands (0..1), bt = bare ground picture
    if key is None or _ck[0]!=key:
        if F is None:g0.Z=np.zeros_like(Zt);t=bt
        else:g0.Z=np.ascontiguousarray((Zt*F).astype(np.float32));A=cv2.resize((Ms*np.minimum(1,F*2)).astype(np.float32),(bt.shape[1],bt.shape[0]));t=cv2.blendLinear(TX[''],bt,A,1-A)
        g0.T=[np.ascontiguousarray(t),cv2.resize(t,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.resize(t,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)];_ck[0]=key
    g0.haze=tuple(mix(a,b,dust) for a,b in zip((214,196,176),(120,168,204)));g0.sky=tuple(tuple(mix(a,b,dust) for a,b in zip(p,q)) for p,q in zip(((190,130,66),(226,206,184)),((92,134,170),(130,176,208))));return g0
def vw(t,k,hz=(700,1900)):q=g0.view(*K(t,*k));f=q.draw(t,hz=hz);return q,f,ctx(f)
def streaks(c,t,al,n=60,y0=300,y1=1700,col=(255,246,226),sp=1.5):
    for x,y,z,w in RD[:n]:X=((x+t*sp*(.5+.6*z))%1.4-.2)*W;Y=y0+(y1-y0)*y;L_=130+190*w;path(c,[(X-L_,Y+8),(X,Y)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(3+4*z);rgb(c,col,al*(.25+.4*z));c.stroke()
ROW=[(750,608,1155,608),(750,200,1155,200),(1160,97,1555,97),(1160,615,1355,615),(1160,710,1355,710),(950,687,1155,687)]
AX=[(-99.3,49.0),(-98.9,47),(-98.7,45),(-98.6,43),(-98.8,41),(-99.0,39),(-99.3,37),(-99.6,35),(-99.9,33.2)]
def axis(la):return float(np.interp(-la,[-p[1] for p in AX],[p[0] for p in AX]))
hw=lambda la:.72/math.cos(math.radians(la))
def zone(a=49.,b=33.2,n=40):l=np.linspace(a,b,n);return [(axis(y)-hw(y),y) for y in l]+[(axis(y)+hw(y),y) for y in l[::-1]]
_r=np.random.default_rng(2);TP=sorted([(axis(la)+(2*u-1)*.88*hw(la),la,k) for la,u,k in zip(33.4+15.4*_r.random(520),_r.random(520),_r.random(520))],key=lambda p:-p[1])
def tree(c,x,y,s_,al=1.,g=0):
    c.new_path();c.arc(x+s_*.12,y+s_*.05,s_*.55,0,7);rgb(c,(10,20,12),.35*al);c.fill();c.rectangle(x-s_*.07,y-s_*.35,s_*.14,s_*.38);rgb(c,(92,62,40),al);c.fill()
    for dx,dy,r,cc in((0,-.62,.46,(30,92,44)),(-.18,-.72,.30,(48,126,58)),(.12,-.86,.27,(74,158,74))):c.new_path();c.arc(x+dx*s_,y+dy*s_,r*s_,0,7);rgb(c,tuple(int(v*(.9+.2*g)) for v in cc),al);c.fill()
def trees(c,cam,u,s_=.62):
    for i,(lo,la,k) in enumerate(TP):
        a=clip((u*1.15-k)*7,0,1)
        if a<=0:continue
        x,y,w=cam(lo,la)
        if -60<x<W+60 and -60<y<H+80:tree(c,x,y,cam.z*s_*w*(.8+.4*((i*7)%5)/4)*a,1,(i%3)/2)
def zmap(t,*k):cam=zc(t,*k);f=paint(cam,[DAY],fog=.35);c=ctx(f);states(c,cam,.38);return cam,f,c
def A(t):
    if t<2.36:
        z0=CL.S;k=t/2.36;x,y=lp(CL,mix(1010,960,k),mix(735,640,k));cam=Cam(x,y,z0*(1.42+.45*k),0,mix(-8,-2,k));f=paint(cam,[CL],fog=0);c=ctx(f);u=S(t,.12,.75)
        for i,(a,b,d,e) in enumerate(ROW):gline(c,part([cam(*lp(CL,a,b))[:2],cam(*lp(CL,d,e))[:2]],clip(u*1.3-.06*i,0,1)),OG,16,.75*(1-.45*R(t,1.7,2.3)))
        glow(c,'Roads?',215,W/2,340,t,1.05,1.84,YL);glow(c,'No.',215,W/2,340,t,1.86,2.36,RE);return f,c
    if t<4.34:
        e=2.40;p=clip((t-e)/.55,0,1);u=1+2.2*(p-1)**3+1.2*(p-1)**2 if p<1 else 1.;land(np.full_like(Zt,max(.03,u)) if p<1 else np.ones_like(Zt),TX['0'],('a',round(u,3)));q,f,c=vw(t,((2.36,950,1080,330,950,560,1150,250),(4.4,900,1010,190,960,540,1150,400)));glow(c,'Trees',240,W/2,330,t,2.66,4.34,GR);return f,c
    cam,f,c=zmap(t,(4.34,-99,38.0,40,30,-5),(6.95,-99,40.6,46,24,2));u=S(t,4.9,6.4);b=mix(49,33.2,u);fill(c,cam,zone(49,b),GR,.30,9)
    for i,(lo,la,k) in enumerate(TP):
        if la>b:x,y,w=cam(lo,la);tree(c,x,y,cam.z*.66*w*clip((la-b)*1.6,0,1),1,(i%3)/2)
    x,y,_=cam(-99.2,50.6);lay(c,'Canada',130,W/2+30,y,t,5.3,6.95,-3);x,y,_=cam(-99.2,31.2);lay(c,'Texas',150,W/2+20,y,t,6.0,6.95,-3);return f,c
def mixt(a,b,k):return cv2.addWeighted(TX[a],1-k,TX[b],k,0)
def soil(t):
    k1=S(t,8.9,10.6);k2=S(t,12.2,14.4);k3=S(t,13.4,15.4)
    if k2>0:bt,key=mixt('w','d',k2),('d',round(k2,3))
    elif 0<k1<1:
        m=np.clip((k1*1.35*(2508+900)-(_xx*.8+_yy*.35))/160,0,1);m=cv2.resize(m,(5016,3762));bt,key=cv2.blendLinear(TX['w'],TX['g'],m,1-m),('g',round(k1,3))
    else:bt,key=TX['w' if k1>=1 else 'g'],('s',k1)
    land(None,bt,key,k3);q,f,c=vw(t,((6.95,760,1500,150,980,900,1050,480),(10.9,980,1420,210,1000,800,1050,430),(16.96,1240,1330,130,1080,700,1050,500)))
    streaks(c,t,.75*k3,70);dust(c,t,k3);dust(c,t*1.7+3,k3*.8)
    glow(c,'Grass',215,W/2,330,t,7.85,8.95,GR);glow(c,'Wheat',215,W/2,330,t,10.45,11.3,YL);year(c,'1930s',400,t,11.4,13.1);glow(c,'Dust',240,W/2,330,t,14.55,16.96,OG);return f,c
def ship(c,x,y,q,t):
    if q<=.02:return
    y+=5*math.sin(t*2.2);c.save();c.translate(x,y);c.scale(q,q);path(c,[(-150,0),(150,0),(118,52),(-128,52)],True);rgb(c,(38,44,60),1);c.fill();c.rectangle(-128,40,248,12);rgb(c,(176,54,44),1);c.fill();c.rectangle(-62,-40,120,40);rgb(c,(240,236,226),1);c.fill();c.rectangle(-40,-66,76,26);c.fill()
    for i in(-26,14):c.rectangle(i,-112,24,48);rgb(c,(196,70,44),1);c.fill();c.rectangle(i,-112,24,12);rgb(c,(30,32,40),1);c.fill()
    for i in range(5):c.new_path();c.arc(-44+i*22,-20,6,0,7);rgb(c,(70,110,150),1);c.fill()
    path(c,[(-190,56),(-120,48),(0,58),(120,48),(200,58)]);c.set_line_width(9);rgb(c,WH,.85);c.stroke();c.restore()
PU=np.random.default_rng(6).random((150,4))
def storm(t):
    cam=zc(t,(16.96,-98.5,39.0,50,28,-4),(19.2,-91,40.2,44,26,0),(21.0,-77,40.4,58,22,3),(23.42,-70.6,39.6,72,20,2));f=paint(cam,[DAY],fog=.3);c=ctx(f);states(c,cam,.38);u=S(t,17.3,21.6)
    for a,b,r,k in PU:
        s_=a*u*1.04;lo=mix(-101,-67.5,s_)+(k-.5)*3;la=38.6+2.4*math.sin(s_*2.6)+(b-.5)*(6.5-2.2*s_)+.5*math.sin(t*1.3+k*9);x,y,w=cam(lo,la);q=(1.3+1.5*r)*cam.z*w*min(1,u*5+.2);g=C.RadialGradient(x,y,0,x,y,q);al=.20*R(t,17,17.6);g.add_color_stop_rgba(0,.62,.42,.24,al);g.add_color_stop_rgba(.6,.66,.47,.28,al*.6);g.add_color_stop_rgba(1,.70,.52,.32,0);c.set_source(g);c.rectangle(x-q,y-q,2*q,2*q);c.fill()
    dot(c,cam(-74,40.71),pop(t,20.3,.25)*(t<99),'New York',-70,-84,104,RE);year(c,'1934',400,t,17.1,18.9)
    for lo,la,q,a in((-69.6,37.7,.95,21.9),(-68.6,40.6,.62,22.15)):x,y,w=cam(lo,la);ship(c,x,y,q*pop(t,a,.3),t+q)
    glow(c,'Dust on ships',150,W/2,340,t,21.75,23.42,OG);return f,c
def idea(t):
    u=S(t,26.2,27.2);e=0 if u<=0 else u
    if u>0:land(np.full_like(Zt,max(.02,e)),TX['d'],('i',round(e,3)),1-.5*e)
    else:land(None,TX['d'],'dd',1)
    q,f,c=vw(t,((23.42,1500,1480,210,1250,800,1050,420),(25.6,1180,1180,120,1060,700,1050,480),(27.8,900,985,95,960,600,1100,500)));al=1-.8*u;streaks(c,t,.8*al,70);dust(c,t,.85*al)
    glow(c,'Strange idea',165,W/2,330,t,25.0,26.05,YL);glow(c,'Stop the wind',150,W/2,330,t,26.1,26.95,WH);glow(c,'With trees',185,W/2,330,t,27.0,27.8,GR);return f,c
def wall(t):
    cam,f,c=zmap(t,(27.8,-99.2,37.0,68,50,-14),(33.72,-99.2,39.6,74,48,10));h=150*pop(t,28.0,.5)
    for i,la in enumerate(np.linspace(48.8,33.4,62)):
        lo=axis(la);w_=.60/math.cos(math.radians(la));box(c,cam,[(lo-w_,la+.125),(lo+w_,la+.125),(lo+w_,la-.125),(lo-w_,la-.125)],0,h*cam(lo,la)[2]*(.86+.14*((i*37)%7)/6),((46,120,58),(36,104,50),(58,134,66))[i%3])
    x,y,_=cam(-99.1,39.4);glow(c,'Never work?',160,W/2,330,t,29.0,30.25,RE);glow(c,'Too dry',200,W/2,330,t,30.3,31.7,OG);cross(c,W/2,900,190,pop(t,32.3,.28));glow(c,'One solid wall',145,W/2,330,t,32.6,33.72,RE);return f,c
def cross(c,x,y,r,q):
    if q<=.02:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((58,WH),(38,RE)):
        for s_ in(1,-1):path(c,[(x-r*q,y-s_*r*q),(x+r*q,y+s_*r*q)]);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke()
def rows(t):
    if t<36.05:
        u=S(t,33.8,35.5);F=np.clip((u*3600-_xx*.9-(1881-_yy)*.6)/220,0,1);land(F,TX['0'],('r',round(u,3)));q,f,c=vw(t,((33.72,900,1300,330,980,700,1050,300),(36.05,1010,1200,280,1020,640,1050,330)));glow(c,'Thin rows',190,W/2,330,t,34.2,36.05,GR);return f,c
    cam,f,c=zmap(t,(36.05,-99.2,40.6,46,14,-2),(39.38,-99.2,41.0,49,10,1));fill(c,cam,zone(),GR,.32,8);trees(c,cam,1.,.52);a,b=cam(axis(41)-hw(41),37.2),cam(axis(41)+hw(41),37.2);u=S(t,36.4,36.9);a=cam(axis(36.6)-hw(36.6),36.6);b=cam(axis(36.6)+hw(36.6),36.6)
    a,b=(a[0]-26,a[1]+66),(b[0]+26,b[1]+66);gline(c,[(a[0]+26,a[1]-70),(a[0]+26,a[1])],YL,5,u);gline(c,[(b[0]-26,b[1]-70),(b[0]-26,b[1])],YL,5,u);[(gline(c,[(x_,a[1]),(x_-s_*52,a[1])],YL,8,u),path(c,[(x_-s_*20,a[1]-17),(x_+s_*8,a[1]),(x_-s_*20,a[1]+17)],True),rgb(c,YL,u),c.fill()) for x_,s_ in((a[0]+22,1),(b[0]-22,-1))];glow(c,'100 miles',108,(a[0]+b[0])/2+115,a[1]+95,t,36.55,39.38,YL,0);p=cam(-103.6,48.9),cam(-103.9,33.3);dim(c,p[0],p[1],S(t,37.6,38.4));glow(c,'1,000 miles',104,325,(p[0][1]+p[1][1])/2,t,37.75,39.38,OG,-4);return f,c
def lift_(t):                                           # wind over one real row, seen along the row
    land(np.ones_like(Zt),TX['0'],'full');q,f,c=vw(t,((39.38,705,672,92,980,600,1500,470),(45.42,760,664,80,985,598,1500,500)),(560,1500))
    for k,x in enumerate(np.linspace(1060,890,5)):
        for j,h0 in enumerate((4,14,26)):
            L=[]
            for y in np.linspace(760,440,70):
                d=(608-y);b=1/(1+math.exp(-(d+16)/5.));e=1/(1+math.exp(-(d-44)/16.));up=h0+(25-h0*.35)*b*(1-e);p=q(x,y,up,0)
                if p:L.append(p[:2])
            u=S(t,39.5+.05*k,41.3+.05*k)
            if u<=0 or len(L)<8:continue
            n=int(len(L)*u);i0=int(len(L)*.54);c.set_line_cap(C.LINE_CAP_ROUND);w_=(5+2.4*j)*(1.35-.10*k)
            for A_,cc,sp in((L[:min(n,i0)],(250,252,255),760),(L[i0-1:n],(96,214,255),190)):
                if len(A_)<2:continue
                path(c,A_);c.set_line_width(w_*2.2);rgb(c,cc,.16);c.stroke();path(c,A_);c.set_dash((74,46),-(t*sp)%120);c.set_line_width(w_);rgb(c,cc,.92);c.stroke();c.set_dash([])
    glow(c,'Up and over',165,W/2,330,t,40.35,41.9,WH);glow(c,'Slower wind',165,W/2,330,t,42.2,43.75,BL);glow(c,'Soil stays',185,W/2,330,t,44.2,45.42,GR);return f,c
def count(t):
    cam,f,c=zmap(t,(45.42,-99.2,38.6,58,34,4),(49.2,-99.2,41.6,48,22,-3));u=S(t,45.6,48.6);fill(c,cam,zone(),GR,.10+.22*u,7);trees(c,cam,u);year(c,'1942',400,t,45.5,47.1);n=int(round(220*S(t,46.9,48.2)));glow(c,f'{n} million trees',140,W/2,330,t,47.0,49.2,GR);return f,c
def wrap(t):
    s_=S(t,49.7,52.5);lo0=-99.5;lo=lo0+270*s_;c_=lo0+270*S(t,49.9,52.7)*.93+(-14 if t<49.9 else -14);g=Globe(c_,20,mix(470,520,S(t,49.2,53.3)));f=g.draw(1.16);c=ctx(f);L=[g(lo0+270*k/180,30,.012) for k in range(181) if lo0+270*k/180<=lo];L=[p for p in L if p[2]>.02]
    A_=[];pr=None
    for p in L:
        if pr is None or abs(p[0]-pr[0])<60:A_.append(p)
        pr=p
    if len(A_)>1:gline(c,A_,GR,18);x,y=A_[-1][:2];tree(c,x,y+14,96)
    glow(c,'18,600 miles',150,W/2,330,t,49.4,51.3,GR);glow(c,'3/4 around Earth',135,W/2,330,t,51.4,53.36,YL);return f,c
_rk=np.random.default_rng(12).random(Lb.max()+1);_rk[0]=1
_n,_l2,_st,_=cv2.connectedComponentsWithStats((Lb>0).astype(np.uint8));CUTR=[]
for _i in range(1,_n):
    x_,y_,w_,h_,a_=_st[_i];ids=Lb[y_:y_+h_,x_:x_+w_][_l2[y_:y_+h_,x_:x_+w_]==_i]
    if a_>500 and max(w_,h_)>70 and ids.size and _rk[int(np.median(ids[ids>0]))]<.62:CUTR.append((x_,y_+h_/2,x_+w_,y_+h_/2) if w_>h_ else (x_+w_/2,y_,x_+w_/2,y_+h_))
def cutd(t):
    if t<55.0:bt=mixt('d','0',S(t,53.4,54.7));land(np.ones_like(Zt),bt,('c',round(t,2)))
    else:u=S(t,55.7,57.4);lut=np.clip((_rk-.66*u*1.1)/.10+.0,0,1).astype(np.float32);lut[_rk>.66]=1;land(lut[Lb],TX['0'],('x',round(u,3)))
    q,f,c=vw(t,((53.36,1400,1240,330,1080,640,1050,280),(57.8,1240,1180,350,1050,620,1050,260)));rain(c,t,0,W,1-S(t,54.5,55.1),n=260) if t<55.1 else 0;al_=R(t,55.6,55.8)*(1-R(t,57.0,57.5))
    if al_>0:
        for x0,y0,x1,y1 in CUTR:
            for L in q.line([(mix(x0,x1,k/12),mix(y0,y1,k/12)) for k in range(13)],up=6,slack=1.3,hh=[0]*13):gline(c,L,RE,8,.9*al_)
    glow(c,'Rain',230,W/2,330,t,53.6,54.95,BL);glow(c,'Cut down',195,W/2,330,t,56.55,57.8,RE);return f,c
def fin(t):
    lut=(_rk>.28).astype(np.float32);land(lut[Lb],TX['0'],'fin');q,f,c=vw(t,((57.8,640,1420,230,960,760,1050,380),(62.4,1010,960,150,1080,500,1050,470)));glow(c,'Still here',195,W/2,330,t,60.55,99,GR);return f,c
CUT=[2.36,4.34,6.95,16.96,23.42,27.8,33.72,36.05,39.38,45.42,49.2,53.36,57.8]
SCN=[A,A,A,soil,storm,idea,wall,rows,rows,lift_,count,wrap,cutd,fin]
