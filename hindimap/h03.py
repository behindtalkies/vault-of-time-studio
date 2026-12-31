import size;size.tall(64.4)
from searoad import *
GN_,BU=(120,225,150),(60,160,255)
BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
M=KIT+'data/s4maps/';Q={q['n']:q for q in json.load(open(M+'meta.json'))}
def gr(a,g=.60,s=1.75,k=(1.05,1.03,.98)):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);return ((l+(f-l)*s)*np.float32(k)).clip(0,255).astype(np.uint8)
LINE=[(77,8.2),(78.2,8.8),(78.7,9.15),(79.0,9.27),(79.2,9.285),(79.33,9.245),(79.374,9.206),(79.421,9.168),(79.4475,9.151),(79.485,9.126),(79.52,9.106),(79.56,9.092),(79.60,9.082),(79.668,9.081),(79.9,9.0),(81.2,8.5)]
def tl(n,fe,**kw):
    m=Q[n];N=256*2**m['z'];la=math.degrees(math.atan(math.sinh(math.pi*(1-2*m['y0']/N))));raw=cv2.imread(M+n+'.png');a=gr(raw,**kw).astype(np.float32);l=Lay(raw,m['x0']/N*360-180,la,N/360,fe);h,w=raw.shape[:2]
    X=l.L0+np.arange(w)/l.S;y=np.interp(X,*zip(*LINE));yb=(l.m0-np.array([my(v) for v in y]))*l.S;Y=np.arange(h)[:,None];k=np.clip((Y-yb[None])/(l.S*.03),-1,1).astype(np.float32);wt=np.clip((raw[...,0]/np.maximum(1,raw[...,2].astype(np.float32))-1.15)/.35,0,1);wt=cv2.GaussianBlur(wt,(0,0),2)
    no=np.float32([.80,1.10,1.12]);so=np.float32([1.22,.97,.72]);g=np.where(k[...,None]<0,1+(no-1)*-k[...,None],1+(so-1)*k[...,None]);a=a*(1-wt[...,None])+a*g*wt[...,None];a=a.clip(0,255).astype(np.uint8);l.P=[a];[l.P.append(cv2.resize(l.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)) for _ in range(3)]
    fl=raw.astype(np.int32);u=cv2.blur(raw,(9,9)).astype(np.int32);emp=((fl[...,0]>fl[...,2]*2.2)&(fl[...,0]<100)&(fl[...,1]<62)&(np.abs(fl-u).sum(2)<7)&((Y>yb[None])|(X[None]>80.15))).astype(np.float32)
    if n=='r9':e=cv2.resize(cv2.GaussianBlur(cv2.dilate(emp,np.ones((25,25))),(0,0),22),(l.M.shape[1],l.M.shape[0]));l.M=l.M*(1-np.clip(e*1.3,0,1))
    return l
R9,R11,R14=tl('r9',240),tl('r11',150),tl('r14',150)
RM,TIP=(79.312,9.285),(79.4485,9.1515)
SP=[(79.330,9.262),(79.352,9.236),(79.374,9.214),(79.398,9.193),(79.421,9.175),(79.438,9.1605),(79.4475,9.1525)]    # the road on the strip
SHO=[(79.452,9.148),(79.485,9.126),(79.52,9.106),(79.56,9.092),(79.60,9.082),(79.64,9.080),(79.668,9.081)]                # row of shoals
def painter(cam):return paint(cam,[BA,R9,R11,R14],al=[1,lz(cam,55,120),lz(cam,380,700),lz(cam,1700,3000)],fog=.12)
def india(c,cam,a,fi=.05,w=5):area(c,cam,B['INDIA'],YL,fi*a,w,a) if a>0 else None
def pl2(cam,P):return [cam(*p)[:2] for p in P]
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
# ---------- A: the road ----------
def A(t):
    h=math.exp(K(t,(0,math.log(13)),(2.0,math.log(20)),(4.3,math.log(58)),(7.05,math.log(92)))[0]);r=Road(t,h);f=r.draw(.10,.72,0);c=ctx(f);car(c,r,1.8,62+t*9);car(c,r,-1.8,(330-t*62)) if 330-t*62>20 else 0
    if t>3.4:x,y,s=r(-75,190);fboat(c,x,y,.075*s,t,(226,60,48))
    hl(c,'1 ROAD, 2 SEAS',122,t,-.5,2.45,YE,y=300);label2(c,'GREEN',150,265,900,t,2.6,5.7,(60,200,110));label2(c,'BLUE',150,W-240,900,t,4.45,5.7,BU,3);hl(c,'WHY?',210,t,5.8,7.05,YE,y=330);return f,c
# ---------- B: where ----------
def B_(t):
    cam=dive(t,7.05,9.6,(78.6,20.5),(79.395,9.198),44,3700,(0,20),(0,-22),1.03) if t<10.5 else zc(t,(10.4,79.395,9.198,3800,20,-22),(11.6,79.43,9.15,2300,16,-10),(13.4,79.44,9.17,1250,6,-2),(15.6,79.40,9.16,1150,3,0))
    f=painter(cam);c=ctx(f);india(c,cam,1-S(t,8.3,9.0))
    if t<9:dot(c,cam(*TIP),pop(t,7.3)*(1-S(t,8.6,9)),None)
    u=S(t,9.0,10.3);gline(c,part(pl2(cam,SP),u),WH,8,(1-S(t,12.2,13.0))) if u>0 else 0;x,y,_=cam(*TIP);hl(c,'DHANUSHKODI',112,t,7.35,9.9,YE,y=300)
    if t>10.4:
        for k in range(3):v=((t-10.4)*.7+k/3)%1;c.new_path();c.arc(x,y,20+110*v,0,7);c.set_line_width(8*(1-v)+1);rgb(c,YE,.9*(1-v)*(1-S(t,12.3,12.8)));c.stroke()
    a=S(t,12.3,13.2)
    if a>0:
        X,Y,_=cam(79.62,9.47);label2(c,'BAY OF|BENGAL',104,clip(X,300,W-300),430,t,12.45,15.6,(70,215,120));label2(c,'INDIAN|OCEAN',104,W*.40,1370,t,13.9,15.6,BU)
    dot(c,cam(*RM),pop(t,12.6),'Rameswaram',-60,-66,54,RE) if t>12.6 else 0;return f,c
# ---------- C: rivers bring mud ----------
CAU=[(76.45,12.5),(77.1,12.25),(77.75,11.9),(77.72,11.4),(78.1,10.97),(78.7,10.86),(79.15,10.85),(79.5,10.95),(79.84,11.13)]
VEN=[(78.78,10.84),(79.1,10.78),(79.35,10.6),(79.5,10.42),(79.55,10.30)];VAI=[(77.45,9.75),(77.8,9.98),(78.12,9.92),(78.4,9.72),(78.62,9.52),(78.98,9.36)]
RNG=np.random.default_rng(4);PT=RNG.random((520,5))
def spl(P,n=60):P=np.array(P);T=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return [tuple(K(v,*[(a,*p) for a,p in zip(T,P)])) for v in np.linspace(0,T[-1],n)]
CAU,VEN,VAI=spl(CAU),spl(VEN),spl(VAI)
BAY=np.array([(79.05,9.45),(79.0,9.75),(79.25,10.15),(79.55,10.2),(79.85,10.2),(80.1,9.95),(79.75,9.75),(79.7,9.4),(79.6,9.2),(79.45,9.22),(79.25,9.34)])
def mud(f,cam,t,al,q=1.):                              # muddy water spreads and drifts in the northern sea, never past the shoals
    if al<=0:return
    P_=np.int32([[p[0]/4,p[1]/4] for p in pl2(cam,BAY)]).clip(-9000,9000);m=np.zeros((H//4,W//4),np.float32);cv2.fillPoly(m,[P_],1.);m=cv2.GaussianBlur(m,(0,0),max(3,cam.z*.035/4));I=np.linalg.inv(cam.H);x,y=np.meshgrid(np.arange(W//4)*4.,np.arange(H//4)*4.);w=I[2,0]*x+I[2,1]*y+I[2,2];lo=(I[0,0]*x+I[0,1]*y+I[0,2])/w;la=(I[1,0]*x+I[1,1]*y+I[1,2])/w
    n=nz(NA,(lo-78)*420-t*7,(la+12)*420-t*10);k=cv2.resize((m*np.clip(.36+.20*n,0,.66)*al).astype(np.float32),(W,H))[...,None];f[...,:3]=(f[...,:3]*(1-k)+np.float32([82,150,176])*k).astype(np.uint8)
def riv(c,P,u,t,al=1):
    L=part(P,u);n=len(L)
    if n<2:return
    c.set_line_cap(1);c.set_line_join(1)
    for w,cc,a in((24,(20,30,40),.28),(17,(226,206,168),.9),(12,(158,104,50),1)):path(c,L);c.set_line_width(w);rgb(c,cc,a*al);c.stroke()
    for k in range(9):q=(t*.35+k/9)%1*(n-1);m=int(q);p=(mix(L[m][0],L[min(m+1,n-1)][0],q-m),mix(L[m][1],L[min(m+1,n-1)][1],q-m));c.new_path();c.arc(p[0],p[1],5.5,0,7);rgb(c,(240,206,150),.95*al);c.fill()
def C_(t):
    cam=zc(t,(15.6,78.75,10.55,235,0,0),(19.2,78.9,10.25,290,8,-3),(21.6,79.3,9.85,420,10,-4),(24.8,79.42,9.55,640,8,-2));f=painter(cam);mud(f,cam,t,S(t,18.8,20.8));c=ctx(f);u=S(t,15.7,18.6)
    for P,d in((CAU,0),(VEN,.5),(VAI,.8)):riv(c,pl2(cam,P),S(t,15.7+d,18.3+d),t)
    nm(c,cam,'Kaveri',84,78.15,11.25,t,16.3,19.6,12);nm(c,cam,'Vaigai',72,78.05,9.68,t,17.3,20.0,-8);hl(c,'RIVERS',150,t,15.8,17.3,OG,y=300);hl(c,'BRING MUD',130,t,17.5,20.6,OG,y=300)
    hl(c,'GREEN + MUDDY',112,t,21.4,24.7,(60,200,110),y=300);nm(c,cam,'Palk Bay',88,79.45,9.72,t,19.6,24.8,-6);return f,c
# ---------- D: the hidden shoals ----------
def Da(t):
    cam=zc(t,(24.8,79.42,9.30,900,8,-2),(27.0,79.52,9.13,1500,12,-5),(29.0,79.56,9.10,1900,14,-6),(30.6,79.56,9.10,2050,14,-7));f=painter(cam);mud(f,cam,t,1);c=ctx(f)
    if t<27.1:
        for k in range(9):                               # mud tries to go south and stops
            q=((t-24.9)*.55+k*.11)%1;p=SHO[1+k%5];X,Y,_=cam(p[0]+.012*(k%3),p[1]+.012+.10*(1-min(1,q*1.25)));al=1-R(q,.8,1);c.new_path();c.arc(X,Y,17,0,7);rgb(c,(206,160,84),al);c.fill();c.set_line_width(4);rgb(c,WH,.9*al);c.stroke()
        hl(c,'WHY NOT HERE?',112,t,25.0,26.8,BU,y=1420)
    u=S(t,26.9,29.0)
    if u>0:
        L=part(pl2(cam,SHO),u);gline(c,L,YE,13,.95);[(c.new_path(),c.save(),c.translate(*cam(*p)[:2]),c.scale(1,.5),c.arc(0,0,34*pop(t,27.0+.28*i),0,7),c.restore(),rgb(c,(240,214,150),.9),c.fill()) for i,p in enumerate(SHO) if t>27.0+.28*i]
    hl(c,'HIDDEN SHOALS',118,t,27.2,29.2,YE,y=300);hl(c,'30 KM LONG',140,t,29.35,30.6,YE,y=300);return f,c
def Db(t):                                              # cut through the sea: muddy side, shoal, clear side
    sf=560;yy=np.arange(H,dtype=np.float32)[:,None];xx=np.arange(W,dtype=np.float32)[None];cxs=W/2-30*S(t,30.6,35.9);ridge=1500-770*np.exp(-((xx-cxs)/210)**2)-40*np.sin(xx/70)-25*np.sin(xx/31+1);ridge=np.minimum(ridge,1560-80*(xx<cxs)*np.clip((cxs-xx)/500,0,1));dp=np.clip((yy-sf)/1000,0,1)
    m=1/(1+np.exp((xx-cxs+18*np.sin(yy/60+t*1.6))/26));nn=nz(NA,xx*.8+t*22,yy*.7)*.06;gC=np.float32([128,190,150])*(1-dp[...,None])+np.float32([56,104,72])*dp[...,None];bC=np.float32([232,190,70])*(1-dp[...,None])+np.float32([120,50,8])*dp[...,None];m=m[...,None];wat=(gC*m+bC*(1-m))*(1+nn)[...,None]
    ray=np.clip(np.sin((xx+yy*.42)/95+t*.5)*np.sin((xx+yy*.42)/41-t*.3),0,1)*np.clip(1-dp*1.5,0,1);wat=wat+40*ray[...,None]*(1-.55*m)
    gd=np.float32([128,176,206])*(1+.09*nz(NB_,xx*2.2,yy*2.2)+.08*nz(NA,xx*1.1,yy*1.6))[...,None]*np.clip(1.05-(yy-ridge)/1500,.70,1.05)[...,None];gd=gd*(.72+.28*np.clip(1-dp*.9,0,1))[...,None];k=np.clip((yy-ridge)/2+.5,0,1)[...,None];a=wat*(1-k)+gd*k
    ws=1/(1+np.exp(-(xx-cxs)/60));sfl=sf+7*np.sin(xx/80+t*2.2)*(1-ws)+15*np.sin(xx/95-t*2.8)*ws;sk=np.float32([222,172,92])*(1-yy[...,None]/sf)+np.float32([242,226,200])*(yy[...,None]/sf);s=np.clip((yy-sfl)/2+.5,0,1)[...,None];a=sk*(1-s)+a*s;ln=np.exp(-((yy-sfl)/6)**2)[...,None];a=a*(1-.8*ln)+255*.8*ln
    f=np.empty((H,W,4),np.uint8);f[...,:3]=a.clip(0,255);f[...,3]=255;c=ctx(f);rx=lambda x:1500-770*math.exp(-((x-cxs)/210)**2)
    for x,y,z,w,v in PT[:330]:                           # mud grains: drift, meet the shoal, sink
        q=(x+t*(.05+.05*z))%1;X=-60+(cxs+10)*q;Y=mix(sf+40,1480,y**1.2)
        if Y>rx(X)-10:Y=rx(X)-6-10*w
        if q>.86:Y=min(rx(X)-6,Y+260*(q-.86)/.14)
        c.new_path();c.arc(X,Y+5*math.sin(t*2+x*40),4+7*z,0,7);rgb(c,((206,166,96),(176,132,70),(226,196,130))[int(w*3)],.85*(1-R(q,.94,1)));c.fill()
    for i,(x,y,z,w,v) in enumerate(PT[400:409]):          # small fish in the clear water
        X=cxs+230+((x*700+t*46*(.6+z))%(W-cxs-150));Y=mix(700,1330,y)+10*math.sin(t*3+i);q=.7+.5*w;c.save();c.translate(X,Y);c.scale(q,q);c.new_path();c.save();c.scale(1,.5);c.arc(0,0,26,0,7);c.restore();rgb(c,(255,196,60) if i%2 else (255,120,70),1);c.fill();path(c,[(-20,0),(-44,-14),(-44,14)],True);c.fill();c.new_path();c.arc(14,-3,3,0,7);rgb(c,(20,20,30),1);c.fill();c.restore()
    hl(c,'MUD STOPS HERE',118,t,30.85,33.4,OG,y=290);hl(c,'STAYS BLUE',138,t,33.65,35.9,BU,y=290);label2(c,'NORTH',84,230,1690,t,30.9,99,(70,215,120));label2(c,'SOUTH',84,W-230,1690,t,31.1,99,BU,3);return f,c
# ---------- E: two names ----------
def E_(t):
    cx=K(t,(35.95,-10),(37.6,-34),(41.2,-34),(42.6,34),(45.6,30))[0];h=K(t,(35.95,60),(40,46),(45.6,52))[0];r=Road(t,h,cx,speed=9);f=r.draw(.08,.95,0);c=ctx(f);car(c,r,1.8,150)
    x,y,s=r(-62,118);fboat(c,x,y,.11*s,t,(226,60,48),.5);x,y,s=r(-105,185);fboat(c,x,y,.11*s,t+2,(40,130,220),.5,-1);x,y,s=r(-54,250);fboat(c,x,y,.11*s,t+4,(250,170,40),.5)
    hl(c,'FISHERMEN SAY',104,t,36.1,37.5,WH if 0 else YE,y=300);label2(c,'PENN|KADAL',150,W/2,330,t,38.7,41.45,(60,200,110));label2(c,'CALM SEA',84,W/2,565,t,39.95,41.45,(60,200,110));label2(c,'AAN|KADAL',150,W/2,330,t,42.9,45.6,BU);label2(c,'ROUGH SEA',84,W/2,565,t,43.85,45.6,BU);return f,c
# ---------- F: the monsoon flips it ----------
def wind(c,P,t,al,col=WH):
    for k in range(7):
        q=(t*.55+k/7)%1;dx,dy=P[1][0]-P[0][0],P[1][1]-P[0][1];n=math.hypot(dx,dy);nx,ny=-dy/n,dx/n;o=(k-3)*105;a=(P[0][0]+dx*q+nx*o,P[0][1]+dy*q+ny*o);b=(a[0]+dx/n*150,a[1]+dy/n*150);e=al*math.sin(math.pi*q);path(c,[a,b]);c.set_line_cap(1);c.set_line_width(17);rgb(c,(10,20,34),.35*e);c.stroke();path(c,[a,b]);c.set_line_width(10);rgb(c,col,e);c.stroke()
        if e>.3:head(c,[(mix(a[0],b[0],j/6),mix(a[1],b[1],j/6)) for j in range(7)],24,col)
def wv(c,cam,cs,t,al,col):                              # wave marks on a sea
    for i,(lo,la) in enumerate(cs):
        X,Y,_=cam(lo,la);q=.5+.5*math.sin(t*3+i*1.3);P_=[(X-58+k*5.8,Y-13*abs(math.sin(k*.52))*(1+.6*q)-10*q) for k in range(21)];path(c,P_);c.set_line_cap(1);c.set_line_width(15);rgb(c,(8,24,50),.4*al);c.stroke();path(c,P_);c.set_line_width(9);rgb(c,col,al);c.stroke()
NS=[(79.2,9.52),(79.45,9.42),(79.68,9.55),(79.32,9.72),(79.58,9.76),(79.05,9.7)];SS=[(79.05,9.02),(79.3,8.93),(79.55,8.9),(79.15,8.78),(79.42,8.72),(79.68,8.75)]
def Fa(t):
    cam=zc(t,(45.7,79.40,9.24,760,0,0),(49.25,79.40,9.24,860,5,2));f=painter(cam);k=S(t,47.4,48.1);c=ctx(f)
    a1=1-S(t,47.2,47.6);wind(c,((260,1500),(760,560)),t,a1);wv(c,cam,SS,t,a1,WH);wind(c,((860,330),(330,1250)),t,k,YE);wv(c,cam,NS,t,k,WH)
    hl(c,'SUMMER MONSOON',104,t,45.8,47.3,BU,y=1560);hl(c,'WINTER MONSOON',104,t,47.55,49.25,(60,200,110),y=1560);return f,c
def Fb(t):
    k=S(t,49.3,51.4);cx=K(t,(49.25,-20),(53.0,-30),(55.2,-6),(57.7,18))[0];h=K(t,(49.25,42),(53.0,50),(57.7,72))[0];r=Road(t,h,cx,speed=9);f=r.draw(.10+.85*k,.72-.62*k,.75*k);c=ctx(f);x,y,s=r(-62,128)
    if t<53.3:fboat(c,x,y,.11*s,t,(226,60,48),.5+2.6*k)
    for i,(Z,col) in enumerate(((120,(226,60,48)),(175,(40,130,220)),(240,(250,170,40)))):    # boats sail on the other side
        X=mix(175+40*i,48+14*i,S(t,52.9+.25*i,56.0+.2*i))
        if t>52.9:x,y,s=r(X,Z);fboat(c,x,y,.11*s,t+i,col,.5,-1)
    rain(c,t,-60,W+60,.55*k,n=170);hl(c,'CALM SEA TURNS ROUGH',104,t,50.9,53.2,(8,70,46),y=300);hl(c,'BOATS SWITCH SIDES',108,t,54.0,57.65,YE,y=300);return f,c
# ---------- G: end = first picture ----------
def G(t):
    k=1-S(t,57.8,59.6);h=math.exp(K(t,(57.7,math.log(100)),(61,math.log(46)),(64.4,math.log(13)))[0]);r=Road(t,h,0,z0=0);f=r.draw(.95*k+.10*(1-k),.10*k+.72*(1-k),.7*k);c=ctx(f);car(c,r,1.8,120-(t-57.7)*8.6);hl(c,'SAME ROAD',140,t,57.95,59.4,YE,y=310);hl(c,'SEAS SWAP MOODS',112,t,60.8,63.6,(60,200,110),y=310);return f,c
CUT=[7.05,15.6,24.8,30.6,35.95,45.65,49.25,57.7]
SCN=[A,B_,C_,Da,Db,E_,Fa,Fb,G]
