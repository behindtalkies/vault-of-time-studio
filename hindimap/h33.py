import size;size.tall(60.4)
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
import os

SEG='/home/claude/w/s34/seg/'
def vid(k,t,t0):i=max(1,int(round((t-t0)*30))+1);n=len(os.listdir(SEG+k));a=cv2.imread(f'{SEG}{k}/{min(i,n):04d}.jpg');f=np.empty((H,W,4),np.uint8);f[...,:3]=a;f[...,3]=255;return f
def mul(f,k):f[...,:3]=(f[...,:3]*np.float32(k)).clip(0,255).astype(np.uint8)
def shade(f,y0,y1,a,top=1):                       # soft dark band behind a headline
    y=np.arange(H,dtype=np.float32);v=1-a*np.exp(-((y-(y0+y1)/2)/((y1-y0)*.62))**4);mul(f,v[:,None,None])
def night(f,k,c=(.40,.24,.17)):mul(f,1-k*(1-np.float32(c)))
def geo(cam,q=4):I=np.linalg.inv(cam.H);x,y=np.meshgrid(np.arange(W//q)*float(q),np.arange(H//q)*float(q));w=I[2,0]*x+I[2,1]*y+I[2,2];return (I[0,0]*x+I[0,1]*y+I[0,2])/w,-(I[1,0]*x+I[1,1]*y+I[1,2])/w   # lon, my(lat)
def fl(t,T):return sum(max(0,1-abs(t-a)/.05)+.6*math.exp(-(t-a)/.10)*(t>a)+.5*max(0,1-abs(t-a-.17)/.05) for a in T if -.1<t-a<1.2)
def flash(f,t,T):
    k=fl(t,T)
    if k>.01:f[...,:3]=(f[...,:3]*(1+.85*k)+np.float32([30,24,18])*k).clip(0,255).astype(np.uint8)
def cyc(f,cam,lo0,la0,rad,t,al):                  # storm seen from above: spiral cloud arms with an eye
    lo,m=geo(cam,2);X,Y=(lo-lo0),(m-my(la0));r=np.hypot(X,Y)/rad+1e-4;a=-2.15*np.log(r+.05)+t*.55;ca,sa=np.cos(a),np.sin(a);u=(X*ca-Y*sa)/rad;v=(X*sa+Y*ca)/rad
    n=nz(NA,u*150+300,v*150+300)*.5+.34*nz(NB_,u*330+90,v*330+40)+.20*nz(NB_,u*820,v*820);th=np.arctan2(v,u);arm=.5+.5*np.cos(2*th+.9*n)
    d=1.25*np.exp(-(r/.42)**2)+.95*arm*np.exp(-(r/.85)**2)+.26*n*np.exp(-(r/1.0)**2);d*=1-np.exp(-(r/.036)**2)*1.25;d=np.clip((d-.16)*1.35,0,1)*np.clip((1.5-r)/.4,0,1)
    gy,gx=np.gradient(cv2.GaussianBlur(d.astype(np.float32),(0,0),2.2));lit=np.clip(.86+6.5*(-gx-gy)+.10*n,.42,1.15);d=cv2.resize((d*al).astype(np.float32),(W,H))[...,None];lit=cv2.resize(lit.astype(np.float32),(W,H))[...,None]
    sh=np.roll(np.roll(d,14,0),12,1);f[...,:3]=((f[...,:3]*(1-.35*sh))*(1-d*.97)+np.float32([250,243,236])*lit*d*.97).clip(0,255).astype(np.uint8)
SX,SY=np.array([p[0] for p in SP]),np.array([my(p[1]) for p in SP])
def surge(f,cam,t,fr,al=1.):                      # the sea climbs over the strip from the south
    lo,m=geo(cam,2);ys=np.interp(lo,np.r_[79.28,SX,79.50],np.r_[my(9.285),SY,my(9.125)]);d=(m-ys)+.00045*nz(NA,lo*9000+t*16,m*9000)+.0005*nz(NB_,lo*16000+t*30,m*16000);k=np.clip((fr-d)/.0010,0,1)*np.clip((lo-79.325)/.018,0,1);land=cv2.resize(f[...,:3],(W//2,H//2)).astype(np.float32);lum=land[...,2]-land[...,0]*.55
    near=np.exp(-((m-ys)/.016)**2);g=np.clip(k*near*1.6,0,1)*al
    w1=nz(NB_,lo*7000+t*26,m*12000+t*12);w2=nz(NB_,lo*15000-t*30,m*21000+t*25);sea=np.float32([62,40,20])*(1+.16*w1+.10*w2)[...,None];fo=np.clip(w1*.5+w2*.35-.95,0,1)[...,None]*.7;sea=sea*(1-fo)+np.float32([200,190,176])*fo
    edge=np.exp(-((d-fr)/.0011)**2)*np.clip((lo-79.325)/.018,0,1)*near*al*(.75+.3*w2);o=land*(1-g[...,None])+sea*g[...,None];e=np.clip(edge,0,1)[...,None];o=o*(1-e)+np.float32([250,246,238])*e;M=cv2.resize(np.clip(g+edge,0,1).astype(np.float32),(W,H))[...,None];f[...,:3]=(f[...,:3]*(1-M)+cv2.resize(o.astype(np.float32),(W,H))*M).clip(0,255).astype(np.uint8)
OLD=(79.4185,9.1772)                              # ruins of the old town on the strip
def holo(c,cam,t,a,b):                            # ghost of the old town: glowing blocks standing on the real ground
    rn=np.random.default_rng(8);al=1-S(t,b-.3,b);B_=[]
    dx,dy=.0135,-.0110;L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
    for i in range(46):
        s=(rn.random()-.5)*.026;o=(rn.random()-.5)*.0040;h=(16+46*rn.random()**2);w=.00030+.00045*rn.random();l=.0004+.0006*rn.random()
        if i<3:s,o,h,w,l=((-.004,.0000,46,.00055,.0026),(.0062,-.0008,64,.0008,.0011),(.0008,.0011,92,.00042,.00042))[i]
        B_.append((OLD[0]+ux*s-uy*o,OLD[1]+uy*s+ux*o,h,w,l,i))
    for x,y,h,w,l,i in sorted(B_,key=lambda q:-q[1]):
        u=pop(t,a+.035*((i*7)%46),.5)
        if u<=0:continue
        P_=[(x+ux*p*l-uy*q*w,y+uy*p*l+ux*q*w) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))];z=cam.z/17500*2.1;lo=[cam(*p)[:2] for p in P_];hi=[cam(*p,h*u*z)[:2] for p in P_];col=(255,214,90) if i<3 else (120,225,255)
        for j in range(4):k=(j+1)%4;path(c,[lo[j],lo[k],hi[k],hi[j]],True);rgb(c,col,.07*al);c.fill()
        path(c,hi,True);rgb(c,col,.22*al);c.fill()
        for ww,aa in((9,.10),(2.4,.80)):
            c.set_line_width(ww);path(c,hi,True);rgb(c,tuple(int(v*.75+64) for v in col),aa*al);c.stroke();[(path(c,[lo[j],hi[j]]),c.stroke()) for j in range(4)]
def tagl(c,cam,p,s,t,a,b,dy,dx=0,col=YE):
    x,y,_=cam(*p);u=pop(t,a)*(1-S(t,b-.2,b))
    if u>.02:path(c,[(x,y),(x+dx*.9,y+dy*.86)]);c.set_line_width(5);rgb(c,WH,.9*u);c.stroke();glow(c,s,86,x+dx,y+dy,t,a,b,col,-2)
def back(p,km):                                   # point km before the tip, along the strip
    L=[TIP]+SP[-2::-1];d=0
    for a,b in zip(L,L[1:]):
        q=math.hypot((b[0]-a[0])*109.9,(b[1]-a[1])*110.6)
        if d+q>=km:k=(km-d)/q;return mix(a[0],b[0],k),mix(a[1],b[1],k)
        d+=q
def tile(f,c):c.set_source_surface(VG);return f,c
# ---------- A real drone: hook ----------
def A(t):f=vid('a',t,0);shade(f,210,620,.34);c=ctx(f);hl(c,'ONE NIGHT',176,t,-.5,3.33,WH,y=320);hl(c,'TOWN GONE',176,t,1.45,3.33,RE,y=520);return f,c
# ---------- B map dive ----------
def B2(t):
    cam=dive(t,3.33,6.1,(78.6,20.5),(79.405,9.185),44,2900,(0,24),(0,-16),1.03);f=painter(cam);c=ctx(f);india(c,cam,1-S(t,4.6,5.3));dot(c,cam(*TIP),pop(t,3.6)*(1-S(t,5.2,5.6)),None);hl(c,'DHANUSHKODI',118,t,3.5,6.5,YE,y=300);return f,c
def C2(t):f=vid('b',t,6.5);shade(f,230,420,.25);c=ctx(f);hl(c,'1 THIN ROAD',132,t,6.65,7.95,YE,y=320);label2(c,'SEA',170,215,980,t,8.05,9.5,(60,220,200));label2(c,'SEA',170,W-205,980,t,8.35,9.5,(70,170,255),3);return f,c
# ---------- D old town, rebuilt on the real sand ----------
TK=np.load('/home/claude/w/s34/trk_k.npy')
class Gr:                                         # a point of the first drone picture -> where it is now
    def __init__(s,M):s.M=M;s.k=math.sqrt(abs(np.linalg.det(M[:2,:2])))
    def __call__(s,x,y,h=0):q=s.M@np.array([x,y,1.]);return q[0],q[1]-h*s.k*(.62+.5*clip(y/1900,0,1.6))
EDG=[(430,520),(585,700),(610,900),(570,1080),(520,1230),(430,1430),(370,1700),(290,2100),(190,2570),(60,3140)]
ex=lambda y:np.interp(y,[q[1] for q in EDG],[q[0] for q in EDG])
RAIL=bez([(-160,2650),(40,2050),(150,1500),(255,820)],60)
rx=lambda y:np.interp(-y,[-q[1] for q in RAIL],[q[0] for q in RAIL])
def houses():
    rn=np.random.default_rng(5);o=[];y=560
    while y<2900:
        k=.62+.5*min(1.6,y/1900);x=-260+60*rn.random()
        while x<ex(y)-95*k:
            w=(46+34*rn.random())*k;
            if abs(x+w/2-rx(y))>95*k and not(250<x<520 and 900<y<1090) and not(-60<x<170 and 1230<y<1440) and rn.random()>.13:o.append((x,y+(rn.random()-.5)*24,w,(30+14*rn.random())*k,(26+16*rn.random()),int(rn.integers(3)),rn.random()))
            x+=w+(20+34*rn.random())*k
        y+=78*k
    return o
WIN=[(70,58,50)];HS=houses();TC=((176,98,70),(150,112,84),(196,132,92))
def poly(c,P,col,al,ed=.55):
    path(c,P,True);rgb(c,col,al);c.fill_preserve();c.set_line_width(1.6);rgb(c,tuple(int(v*.45) for v in col),al*ed);c.stroke()
def house(c,g,x,y,w,d,h,r,al,u=1,wall=(236,222,196)):   # x,y = front left corner; d = depth up the picture; u = how far it has risen
    h=h*u;sk=d*.42;A_,B_,C_,D_=(x,y),(x+w,y),(x+w+sk,y-d),(x+sk,y-d);rf=h+h*.62
    path(c,[g(*A_),g(x+w,y),g(x+w+sk+h*.9,y-d+h*.25),g(x+sk+h*.9,y-d+h*.25)],True);rgb(c,(30,20,14),.34*al);c.fill()
    poly(c,[g(*B_),g(*C_),g(*C_,h),g(*B_,h)],tuple(int(v*.66) for v in wall),al);poly(c,[g(*A_),g(*B_),g(*B_,h),g(*A_,h)],wall,al)
    m0,m1=(x+sk/2,y-d/2),(x+w+sk/2,y-d/2)
    poly(c,[g(*B_,h),g(*C_,h),g(*m1,rf)],tuple(int(v*.72) for v in wall),al);poly(c,[g(*D_,h),g(*C_,h),g(*m1,rf),g(*m0,rf)],tuple(int(v*.68) for v in r),al);poly(c,[g(*A_,h),g(*B_,h),g(*m1,rf),g(*m0,rf)],r,al)
    n=max(1,int(w//26))
    for i in range(n):
        xx=x+w*(i+.5)/n;poly(c,[g(xx-4,y,h*.28),g(xx+4,y,h*.28),g(xx+4,y,h*.72),g(xx-4,y,h*.72)],WIN[0],al,0)
def train(c,g,u,al):                              # dark engine, three coaches, smoke
    L=RAIL;n=len(L)-1
    def at(v):
        v=clip(v)*n;i=min(n-1,int(v));return mix(L[i][0],L[i+1][0],v-i),mix(L[i][1],L[i+1][1],v-i)
    for j in range(5,-1,-1)[::1]:
        v1=u-j*.072;v0=v1-.064
        if v0<0:continue
        a,b=at(v0),at(v1);h=26 if j else 22;w=13*(.62+.5*min(1.6,a[1]/1900));col=(132,44,38) if j else (40,40,46)
        P_=[(a[0]-w,a[1]),(a[0]+w,a[1]),(b[0]+w,b[1]),(b[0]-w,b[1])]
        poly(c,[g(*P_[1]),g(*P_[2]),g(*P_[2],h),g(*P_[1],h)],tuple(int(v*.6) for v in col),al);poly(c,[g(*P_[0]),g(*P_[1]),g(*P_[1],h),g(*P_[0],h)],col,al);poly(c,[g(*p,h) for p in P_],tuple(min(255,int(v*1.25+16)) for v in col),al)
    e=at(u)
    for k in range(9):x,y=g(e[0]-k*5,e[1]+k*17,44+k*9);c.new_path();c.arc(x,y,(9+k*4.2)*g.k*1.2,0,7);rgb(c,(238,232,224),.42*al*(1-k/10));c.fill()
def ship(c,g,x,y,al,t):
    X,Y=g(x,y+3*math.sin(t*2));q=g.k*1.25;c.save();c.translate(X,Y);c.scale(q,q)
    path(c,[(-118,30),(-60,46),(40,46),(112,26)]);c.set_line_width(9);rgb(c,WH,.5*al);c.stroke()
    path(c,[(-112,-4),(118,-14),(92,34),(-88,34)],True);rgb(c,(34,38,48),al);c.fill();path(c,[(-104,22),(98,18),(92,34),(-88,34)],True);rgb(c,(150,48,40),al);c.fill()
    path(c,[(-62,-6),(-62,-34),(58,-38),(58,-11)],True);rgb(c,(240,232,214),al);c.fill();path(c,[(-38,-34),(-38,-54),(34,-57),(34,-37)],True);rgb(c,(222,212,192),al);c.fill()
    for i in range(7):c.new_path();c.arc(-50+i*16,-21,3.4,0,7);rgb(c,(60,60,70),al);c.fill()
    path(c,[(-12,-54),(-9,-96),(12,-97),(14,-56)],True);rgb(c,(190,120,50),al);c.fill()
    for k in range(7):c.new_path();c.arc(-k*17,-106-k*9,10+k*5,0,7);rgb(c,(235,230,222),.4*al*(1-k/8));c.fill()
    for xx in(-84,88):path(c,[(xx,-8),(xx,-82)]);c.set_line_width(4);rgb(c,(70,54,40),al);c.stroke()
    c.restore()
def tagp(c,p,s,t,a,b,dx,dy,col=YE):
    u=pop(t,a)*(1-S(t,b-.2,b))
    if u>.02:path(c,[p,(p[0]+dx*.9,p[1]+dy+44)]);c.set_line_width(5);rgb(c,WH,.95*u);c.stroke();c.new_path();c.arc(*p,11*u,0,7);rgb(c,WH,1);c.fill();glow(c,s,92,p[0]+dx,p[1]+dy,t,a,b,col,-2)
def town(c,g,t,a,keep=lambda h:1,rail=1,jet=1.):
    u0=lambda o:S(t,a+o,a+o+.55)
    q=[g(*p) for p in part(RAIL,S(t,a-.1,a+.8))]
    if len(q)>2 and rail:
        for w_,col in((19*g.k*1.3,(96,80,66)),(9*g.k*1.3,(150,132,112)),(3,(60,52,48))):path(c,q);c.set_line_width(w_);rgb(c,col,.9);c.stroke()
    it=[('h',)+h for h in HS]+[('st',300,1040),('po',-10,1400)]
    for h in sorted(it,key=lambda h:h[2]):
        u=u0((.25+.5*((h[2]-560)/1500)%1) if h[0]=='h' else 0 if h[0]=='st' else .35)
        kp=keep(h);u*=kp
        if u<=.02:continue
        if h[0]=='h':_,x,y,w,d,hh,r,_s=h;house(c,g,x,y,w,d,hh,TC[r],.97*min(1,u*2),u)
        elif h[0]=='st':house(c,g,300,1040,205,46,38,(190,70,52),min(1,u*2),u,(250,226,170));house(c,g,372,1036,58,52,70,(190,70,52),min(1,u*2),u,(250,226,170))
        else:house(c,g,-10,1400,140,58,58,(178,46,40),min(1,u*2),u,(246,200,180))
    v=u0(.5)*jet
    if v>0:                                       # wooden jetty
        A_,B_=(590,905),(590+225*v,880);P_=[g(A_[0],A_[1]-11,8),g(B_[0],B_[1]-11,8),g(B_[0],B_[1]+11,8),g(A_[0],A_[1]+11,8)];[(path(c,[g(mix(A_[0],B_[0],i/7),mix(A_[1],B_[1],i/7)+11,8),g(mix(A_[0],B_[0],i/7),mix(A_[1],B_[1],i/7)+11,-12)]),c.set_line_width(5),rgb(c,(70,50,36),1),c.stroke()) for i in range(8)];poly(c,P_,(168,124,84),1)
def D2(t):
    f=vid('k',t,9.5);i=min(len(TK)-1,int(round((t-9.5)*30)));g=Gr(TK[i]);shade(f,190,430,.30);c=ctx(f);town(c,g,t,9.55)
    ship(c,g,905+310*S(t,14.9,17.4),872+120*S(t,14.9,17.4),S(t,10.2,10.8),t)
    if t>12.9:train(c,g,mix(.15,.80,S(t,12.9,15.4)),1)
    hl(c,'BEFORE 1964',124,t,9.6,13.5,WH,y=290);tagp(c,g(400,1000,90),'STATION',t,9.95,13.45,-60,-250);tagp(c,g(740,880,10),'PORT',t,11.6,13.45,120,-190,(120,225,255));tagp(c,g(60,1370,80),'POST OFFICE',t,12.65,13.45,250,330,WH)
    hl(c,'BY TRAIN',150,t,13.7,15.0,YE,y=290);hl(c,'THEN SHIP',150,t,15.1,16.85,(120,225,255),y=290);lay(c,'recreation',38,W/2,1560,t,9.7,16.85,0,.75);return f,c
# ---------- E storm night, real sea ----------
def E2(t):f=vid('d',t,16.85);mul(f,(1.05,.80,.66));flash(f,t,(17.5,19.1));c=ctx(f);rain(c,t,-80,W+80,.62,n=330);hl(c,'22 DEC 1964',140,t,17.1,20.2,WH,y=330);return f,c
# ---------- F cyclone ----------
def F2(t):
    cam=zc(t,(20.2,80.5,9.4,150,0,0),(24.4,79.75,9.3,255,14,-4));f=painter(cam);night(f,.62);u=R(t,20.2,24.6);cyc(f,cam,mix(82.0,79.75,u),mix(8.75,9.14,u),2.5,t,1);flash(f,t,(22.2,));c=ctx(f);dot(c,cam(*TIP),pop(t,20.4),None)
    hl(c,'240 KM/H',190,t,22.0,24.4,YE,y=330);hl(c,'CYCLONE',160,t,20.35,21.9,WH,y=330);lay(c,'about, strongest winds',44,W/2,470,t,22.1,24.4,0,.9);return f,c
# ---------- G the sea climbs over the town: real waves, moved inland ----------
TF=np.load('/home/claude/w/s34/trk.npy')
def shore(g):                                     # x of the real waterline for every picture row
    k=clip((1-g.k)/.43);P0,P1=[(-60,335),(0,350),(247,416),(484,529)],[(-60,105),(0,112),(270,169),(540,259)];Q=[(mix(a[0],b[0],k),mix(a[1],b[1],k)) for a,b in zip(P0,P1)]+[g(*p) for p in EDG if p[1]>=700];Q.sort(key=lambda p:p[1]);return np.interp(np.arange(H),[p[1] for p in Q],[p[0] for p in Q],left=-400).astype(np.float32)
def flood(f,src,g,D,t):
    sh=shore(g);y,x=np.mgrid[0:H,0:W].astype(np.float32);wob=cv2.GaussianBlur(22*nz(NA,y*.12+t*14,y*0+3)+7*nz(NB_,y*.35+t*30,y*0+9),(0,0),5);sx=x+D;y2=1120+.40*y;s2=np.interp(y2,np.arange(H),sh)+230;B=W-30-s2;z=np.mod(np.maximum(0,sx-(W-150)),2*B);x2=s2+np.where(z>B,2*B-z,z);bl=np.clip((sx-(W-150))/140,0,1)[...,None]
    w=cv2.remap(src,np.minimum(sx,W-1).astype(np.float32),y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[...,:3];w=w*(1-bl)+cv2.remap(src,x2.astype(np.float32),y2.astype(np.float32),cv2.INTER_LINEAR)[...,:3]*bl;fr=sh[:,None]-D+wob+14;m=np.clip((x-fr)/26,0,1);sd=cv2.GaussianBlur(np.clip((w[...,2]-w[...,0]-8)/16,0,1).astype(np.float32),(0,0),3)*np.clip(1-(x-fr-170)/120,0,1);m=(m*(1-sd))[...,None]*.97;fo=0
    f[...,:3]=(f[...,:3]*(1-m)+w*m).astype(np.uint8);pass
def G2(t):
    f=vid('f',t,24.4);src=f.copy();i=min(len(TF)-1,int(round((t-24.4)*30)));g=Gr(TF[i]);WIN[0]=(255,214,110);c=ctx(f);town(c,g,t,0);c._s.flush() if hasattr(c,'_s') else 0;c.get_target().flush();WIN[0]=(70,58,50)
    flood(f,src,g,760*S(t,24.5,28.5)**.9+14*math.sin(t*3),t);L=f[...,:3].astype(np.float32);warm=np.clip((L[...,2]-L[...,0]-95)/45,0,1)*(L[...,1]>150);d=L*np.float32([.58,.44,.34]);f[...,:3]=(d*(1-warm[...,None])+np.float32([70,190,255])*warm[...,None]).clip(0,255).astype(np.uint8)
    flash(f,t,(25.0,27.1));c=ctx(f);rain(c,t,-80,W+80,.5,n=300);hl(c,'THE SEA RISES',124,t,24.55,28.05,(90,190,255),y=300);lay(c,'recreation',38,W/2,1560,t,24.6,28.05,0,.75);return f,c
# ---------- H 7 metres ----------
def H2(t):
    f=vid('e',t,28.05);mul(f,(.95,.72,.58));flash(f,t,(29.3,));c=ctx(f);u=S(t,28.1,29.1);x0,y0,w,h=330,1560,420,640
    def hs(al,ww):
        c.set_line_width(ww);rgb(c,(255,255,255),al);c.rectangle(x0,y0-h,w,h);c.stroke();path(c,[(x0,y0-h/2),(x0+w,y0-h/2)]);c.stroke();path(c,[(x0-36,y0-h),(x0+w+36,y0-h)]);c.stroke()
        for j in(0,1):
            for k in(0,1):c.rectangle(x0+62+k*190,y0-h/2*j-h/2+84,106,110);c.stroke()
    hs(.18,22);hs(.95,7);yw=y0-h*u
    c.save();c.rectangle(0,yw,W,y0+40-yw);c.clip();g=C.LinearGradient(0,yw,0,y0+40);g.add_color_stop_rgba(0,.16,.55,.85,.62);g.add_color_stop_rgba(1,.04,.20,.42,.25);c.set_source(g);c.paint();c.restore()
    for k,(aa,ww) in enumerate(((.95,9),(.4,20))):path(c,[(x,yw+9*math.sin(x/70+t*6)+5*math.sin(x/31-t*9)) for x in range(-20,W+21,12)]);c.set_line_width(ww);rgb(c,WH,aa);c.stroke()
    meas2(c,(850,y0),(850,y0-h),u);rain(c,t,-80,W+80,.45,n=240);hl(c,'7 METRES',190,t,28.3,30.35,YE,y=330);lay(c,'about, as high as a 2-storey house',46,W/2,490,t,28.5,30.35,0,.95);return f,c
def meas2(c,a,b,u):
    if u<.02:return
    e=(mix(a[0],b[0],u),mix(a[1],b[1],u));gline(c,[a,e],YE,10)
    for p in(a,e):path(c,[(p[0]-34,p[1]),(p[0]+34,p[1])]);c.set_line_width(10);rgb(c,WH,1);c.stroke()
# ---------- I the morning after ----------
def I2(t):
    f=vid('f',t,30.35);i=min(len(TF)-1,int(round((t-30.35)*30)));g=Gr(TF[i]);shade(f,190,430,.3);c=ctx(f)
    def kp(h):
        z=(h[1]*.37+h[2]*.11)%1;k=.36 if h[0]=='st' else 0 if h[0]=='po' or z>.42 else .14+.5*z;return k*(1 if h[0]=='st' else 1-S(t,32.3,33.3))
    town(c,g,t,-2,kp,0,.4)
    hl(c,'NEXT MORNING',120,t,30.5,32.75,WH,y=300);hl(c,'UNFIT TO LIVE IN',110,t,33.1,35.75,RE,y=300);lay(c,'recreation',38,W/2,1560,t,30.4,33.3,0,.75);return f,c
# ---------- J twist ----------
def J2(t):f=vid('g',t,35.75);shade(f,230,420,.28);c=ctx(f);hl(c,'NOT THE END',132,t,35.95,37.7,WH,y=320);hl(c,'NEW LAND!',180,t,38.9,40.9,(90,235,150),y=330);return f,c
def K2(t):
    f=vid('h',t,40.9);shade(f,230,420,.25);c=ctx(f)
    for k in range(3):                            # sand carried along the shore to the tip
        q=((t-40.9)*.42+k/3)%1;a=math.sin(math.pi*q)*S(t,41.2,41.8);L=bez([(1000,1010-k*26),(760,930-k*26),(500,900-k*26),(190,905-k*26)]);n=len(L);i0,i1=int(max(0,q-.22)*(n-1)),int(q*(n-1))
        if i1-i0>4:gline(c,L[i0:i1+1],(255,205,110),13,a);head(c,L[i0:i1+1],30,(255,190,80)) if a>.45 else 0
    hl(c,'WAVES BRING SAND',104,t,41.1,45,YE,y=320);return f,c
# ---------- L measured growth ----------
T53=back(TIP,1.03);GR=[T53]+[p for p in SP if p[0]>T53[0]+.0005]+[TIP]
def L2_(t):
    cam=zc(t,(45,79.415,9.183,2500,10,-8),(48.9,79.4435,9.1560,17000,26,-20),(52.7,79.4448,9.1545,25000,36,-32));f=painter(cam);c=ctx(f);hl(c,'OLD MAP: 1953',112,t,45.3,47.4,WH,y=300);hl(c,'SATELLITE: 2010',108,t,47.5,49.0,(120,225,255),y=300)
    u=S(t,49.2,51.2);p0=cam(*T53)[:2]
    if t>46.2:
        q=pop(t,46.3);dot(c,p0,q,None,col=RE);glow(c,'1953',84,p0[0]-190,p0[1]+10,t,46.4,52.7,WH,-2)
    if u>0:
        L=[cam(*p)[:2] for p in GR];gline(c,part(L,u),(90,235,150),26,.95);e=part(L,u)[-1];dot(c,e,1,None,col=(40,190,110));glow(c,'2010',84,min(W-170,e[0]+10),e[1]+130,t,50.9,52.7,(90,235,150),-2)
    hl(c,'+1 KM LAND',168,t,50.1,52.7,(90,235,150),y=320);return f,c
# ---------- M ending, real drone ----------
def M2(t):f=vid('j',t,52.7);shade(f,210,620,.30*(1-S(t,59.9,60.4)));c=ctx(f);hl(c,'TOOK A TOWN',140,t,53.0,55.3,RE,y=320);hl(c,'GIVES NEW LAND',126,t,56.6,60.2,(90,235,150),y=320);return f,c
CUT=[3.33,6.5,9.5,16.85,20.2,24.4,28.05,30.35,35.75,40.9,45,52.7]
SCN=[A,B2,C2,D2,E2,F2,G2,H2,I2,J2,K2,L2_,M2]
