import size;size.tall(60.6)
from land3d import *
from g3d import *
M=KIT+'data/s22maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));MB,PU,MU=(73.658,17.924),(73.857,18.520),(72.85,18.97)
HZ_=(222,210,198);SK=((170,112,60),HZ_);RV={k:[tuple(p[:2]) for p in v] for k,v in json.load(open(KIT+'data/b3maps/rivers.json')).items()}
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def kk(t,*K):
    for (a,*p),(b,*q) in zip(K,K[1:]):
        if t<=b:u=S(t,a,b);return [mix(x,y,u) for x,y in zip(p,q)]
    return list(K[-1][1:])
_q=QM['gh10'];_N=256*2**10
def L(lo,la):return (lo+180)/360*_N-_q['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*_N-_q['y0']
Zr=np.load(M+'gh10.npz')['z'].astype(np.float32);Zr=np.maximum(Zr,-60);Zs=cv2.GaussianBlur(Zr,(0,0),2.0)
def crest():                                                     # column where the wall tops out, per row
    w=cv2.GaussianBlur(np.maximum(Zr,0),(0,0),5);o=[]
    for y in range(w.shape[0]):r=w[y];i=np.where(r>560)[0];o.append(i[0] if len(i) else 760)
    o=np.float32(o);return cv2.GaussianBlur(o[:,None],(1,0),sigmaX=.1,sigmaY=40)[:,0] if 0 else np.convolve(np.pad(o,60,'edge'),np.ones(121)/121,'valid')
CR=crest()
def tex():
    i=cv2.imread(M+'ge10.png').astype(np.float32);h,w=i.shape[:2];i=255*(i/255)**.58;l=i.mean(2,keepdims=True);i=(l+(i-l)*1.45).clip(0,255);x=np.arange(w,dtype=np.float32)[None]-CR[:,None];wet=np.clip((34-x)/70,0,1)[...,None];land=np.clip((Zr-1)/6,0,1)[...,None];g=np.float32((70,150,78));gr=i*.45+(l/150)*g*.72;dr=i*.72+(l/150)*np.float32((92,148,190))*.34;f=(gr*wet+dr*(1-wet))*land+np.float32((168,104,34))*(1-land)
    k=2;Z=cv2.resize(Zs,(w*k,h*k),interpolation=cv2.INTER_CUBIC);f=cv2.resize(f,(w*k,h*k),interpolation=cv2.INTER_CUBIC);gy,gx=np.gradient(Z*.055/k);sh=np.clip((1+gx*1.1+gy*.7)/np.sqrt(1+(gx*1.3)**2+(gy*1.3)**2),.36,1.45)[...,None];return (f*(.36+.68*sh)).clip(0,255).astype(np.uint8)
AG=P3(Zs,tex(),.036,haze=HZ_,sky=SK)
class PV:
    def __init__(s,v):s.v,s.f,s.D=v,v.f,v.D
    def __call__(s,x,y,z):return s.v(x,y,z/s.v.zs,0)
def clouds(c,v,t,k=1.,y0=300,y1=1500,seed=4,n=170,zt=118,w=150,col=(196,202,214)):
    if k<=.01:return
    g=np.random.default_rng(seed);A=[]
    for i in range(n):
        a=g.random(5);y=mix(y0,y1,a[0]);x0=float(np.interp(y,np.arange(len(CR)),CR));q=(a[1]+t*.045)%1;x=x0-w*1.9+q*w*2.15;e=math.sin(math.pi*min(1,q*1.02))**.7*(1 if q<.86 else (1-q)/.14);A.append((x,y,zt+22*(a[2]-.3)+18*q,(15+17*a[3])*(.8+.4*e),.62*k*e))
    puffs(c,PV(v),A,(112,120,136),t)
    puffs(c,PV(v),[(x-5,y,z+10,r*.72,a*.72) for x,y,z,r,a in A],col,t)
def rainw(c,v,t,k=1.,y0=300,y1=1500,n=620,seed=6,zt=112,w=130):
    g=np.random.default_rng(seed);p=PV(v)
    for i in range(n):
        a=g.random(4);y=mix(y0,y1,a[0]);x0=float(np.interp(y,np.arange(len(CR)),CR));x=x0-w*a[1]**.8+8;q=(t*(1.5+.6*a[2])+a[3])%1;z=zt*(1-q);s=p(x,y,z);e=p(x+1.0,y,z-9)
        if s and e and -20<s[0]<W+20 and -20<s[1]<H+20:path(c,[s[:2],e[:2]]);c.set_line_width(clip(.55*v.f/s[2],1.2,5));rgb(c,(190,226,255),.62*k);c.stroke()
def shot(cam,t):
    a,b=L(cam[0],cam[1]),L(cam[3],cam[4]);v=AG.view(a[0],a[1],cam[2],b[0],b[1],cam[5],cam[6]);f=v.draw(0,hz=(1000,2600));return f,v
def tg(c,v,p,up,s,t,a,b,col=YE,q=60,h=130,dx=0):
    x,y=L(*p);P_=v(x,y,up)
    if P_:tag3d(c,lambda *_:P_,s,(0,0,0),t,a,b,col,q,h,dx)
def bar3(c,v,p,hh,w,col,t,a,s,b=99,sc=.030,q=86):                  # glowing column of rain standing on a place
    x,y=L(*p);u=S(t,a,a+1.0)
    if u<=.01:return
    z0=v.H(x,y);P0=v(x,y,0);P1=v(x,y,hh*sc*u/v.zs)
    if not(P0 and P1):return
    r=w*v.f/P0[2];X0,Y0,Y1=P0[0],P0[1],P1[1];g=C.LinearGradient(X0-r,0,X0+r,0);g.add_color_stop_rgba(0,*[z/255*.55 for z in col],.93);g.add_color_stop_rgba(.4,*[min(1,z/255*1.1) for z in col],.95);g.add_color_stop_rgba(1,*[z/255*.45 for z in col],.93);c.set_source(g);c.new_path();c.move_to(X0-r,Y0);c.line_to(X0-r,Y1);c.line_to(X0+r,Y1);c.line_to(X0+r,Y0);c.save();c.translate(X0,Y0);c.scale(1,.32);c.arc(0,0,r,0,math.pi);c.restore();c.close_path();c.fill();c.save();c.translate(X0,Y1);c.scale(1,.32);c.new_path();c.arc(0,0,r,0,7);c.restore();rgb(c,tuple(min(255,int(z*1.15+30)) for z in col),1);c.fill();c.save();c.translate(X0,Y1);c.scale(1,.32);c.new_path();c.arc(0,0,r,0,7);c.restore();c.set_line_width(4);rgb(c,WH,.9);c.stroke()
    return X0,Y0,Y1
def TWOP(t):
    f,v=shot(kk(t,(7.7,73.22,17.58,150,73.68,18.0,1200,640),(13.9,73.30,17.56,165,73.69,18.02,1150,720),(16.2,73.30,17.52,230,73.80,18.3,1150,640),(23.65,73.34,17.54,225,73.80,18.3,1150,660)),t);c=ctx(f);k=1-S(t,13.9,15);rainw(c,v,t,.25+.75*k,500,1200);clouds(c,v,t,.25+.6*k,500,1300)
    b1=bar3(c,v,MB,5500,13,(30,130,255),t,11.4,'');b2=bar3(c,v,PU,720,13,(255,150,40),t,18.3,'')
    tg(c,v,MB,80,'MAHABALESHWAR',t,8.1,11.4,YE,58,150);tg(c,v,PU,80,'PUNE',t,14.1,18.2,HOT,64,120,-110);hl(c,'MAHABALESHWAR',120,t,8.0,11.3,YE,y=230);label2(c,'5,500 MM OF|RAIN A YEAR',140,W/2,280,t,11.45,13.9,CYN)
    if b1 and t>12.3:lay(c,'5,500 mm',58,b1[0],b1[2]-62,t,12.4,23.7,0,1)
    if b2 and t>19:lay(c,'700 mm',58,b2[0],b2[2]-62,t,19.2,23.7,0,1)
    hl(c,'PUNE',230,t,14.1,15.3,HOT,y=280)
    if 15.4<t<18.3:
        a,b=L(*MB),L(*PU);P_=[v(mix(a[0],b[0],q),mix(a[1],b[1],q),30) for q in np.linspace(0,S(t,15.5,16.6),20)];P_=[p[:2] for p in P_ if p];len(P_)>1 and dash(c,P_,11,1-S(t,18,18.3),YE)
    label2(c,'LESS THAN|100 KM AWAY',150,W/2,290,t,15.45,18.05,YE);label2(c,'ONLY ABOUT|700 MM',160,W/2,290,t,18.2,20.75,HOT);label2(c,'7 TIMES|LESS!',190,W/2,300,t,20.9,23.65,RE);return f,c
# ---------- the wall cut open along 17.92 N (real heights)
ZK=.0165;X0K,LATC=73.66,17.924;KX=106.0
def cutb():
    xs=np.concatenate([np.linspace(-130,-34,40),np.linspace(-33,30,150),np.linspace(31,86,40)]);ys=np.linspace(0,46,50);X,Y=np.meshgrid(xs,ys);px,py=(X0K+X/KX+180)/360*_N-_q['x0'],(1-np.arcsinh(np.tan(np.radians(LATC+Y/110.6)))/math.pi)/2*_N-_q['y0'];Z=cv2.remap(cv2.GaussianBlur(Zr,(0,0),1.0),px.astype(np.float32),py.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);Z=np.where(Z<1,-30,Z)
    def col(T):
        n=len(T)//2;c0=T[:n].mean(1);z=(c0[:,2]+T[n:].mean(1)[:,2])/2/ZK;w=np.clip((7-c0[:,0])/10,0,1)[:,None];g=np.float32((.26,.54,.24));d=np.float32((.74,.60,.38));q=g*w+d*(1-w);q=q*(.86+.20*np.sin(c0[:,0:1]*1.7+c0[:,1:2]*1.3));q=np.where((z<2)[:,None],np.float32((.16,.46,.74)),q);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    P_=np.stack([X,Y,Z*ZK],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m=Mesh();m.add(T,col(T),0);zs=Z[0]
    for i in range(len(xs)-1):
        if zs[i]<0 and zs[i+1]<0:zz=(-30,-30);CC=((0,260,(30,104,190)),(260,700,(120,98,84)),(700,9000,(84,70,70)))
        else:zz=(zs[i],zs[i+1]);CC=((0,90,(112,84,62)),(90,330,(92,72,64)),(330,640,(108,86,76)),(640,980,(84,68,66)),(980,9000,(70,58,62)))
        for d0,d1,cc in CC:m.quad((xs[i],0,(zz[0]-d1)*ZK),(xs[i+1],0,(zz[1]-d1)*ZK),(xs[i+1],0,(zz[1]-d0)*ZK),(xs[i],0,(zz[0]-d0)*ZK),cc,5)
    return m.arr(),lambda x:float(np.interp(x,xs,np.maximum(zs,0)))*ZK
CB,HG=cutb();LV=dict(DAY,sun=(.35,-.5,.66),sunc=(1.0,.94,.82),amb=(.50,.55,.64),top=(.22,.48,.80),hor=(.84,.89,.94),fog=.0013)
PATH=[(-62,5),(-48,5.5),(-34,7),(-24,10),(-15,17),(-7,25),(2,30),(12,28),(22,21),(33,17),(46,16),(62,16)]
def pathp(q):x=np.interp(q,np.linspace(0,1,12),[p[0] for p in PATH]);return float(x),float(np.interp(x,[p[0] for p in PATH],[p[1] for p in PATH]))
def arrows(c,v,t,a,b,lo,hi):                                      # moist wind: blue before the wall, orange after
    k=S(t,a,a+.6)*(1-S(t,b-.3,b))
    if k<=0:return
    for lane in range(2):
        P_=[]
        for q in np.linspace(lo,hi,60):x,z=pathp(q);p=v(x,1+lane*9,z+lane*2.3);p and P_.append((p[0],p[1],q))
        for j in range(7):
            d=((t*.16+j/7+lane*.07)%1);i=int(d*(len(P_)-2));x,y,q=P_[i];x2,y2,_=P_[i+1];an=math.atan2(y2-y,x2-x);col=CYN if q<.62 else (255,170,60);al=k*math.sin(math.pi*d)**.5;c.save();c.translate(x,y);c.rotate(an);path(c,[(-58,0),(20,0)]);c.set_line_width(11);rgb(c,col,al*.75);c.stroke();path(c,[(-6,-24),(24,0),(-6,24)]);c.set_line_width(14);rgb(c,col,al);c.stroke();c.restore()
def cloudc(c,v,t,k,dx=0.,th=1.,x0=-26,x1=9,seed=3,n=150,dark=0.):
    if k<=.01:return
    g=np.random.default_rng(seed);A=[]
    for i in range(n):a=g.random(5);x=mix(x0,x1,a[0])+dx+1.2*math.sin(t*.7+i);e=math.sin(math.pi*clip(.06+.90*a[0]))**.6;A.append((x,2+26*a[1],27+13*(a[2]**1.2)*e+4*a[0],(2.6+3.2*a[3])*(.6+.5*e)*th,.66*k))
    puffs(c,v,A,tuple(int(mix(q,w,dark)) for q,w in zip((172,182,200),(96,106,126))),t);puffs(c,v,[(x-.6,y-1,z+1.8,r*.72,a*.8) for x,y,z,r,a in A],tuple(int(mix(q,w,dark)) for q,w in zip((250,252,255),(168,178,196))),t)
def rainc(c,v,t,k,x0=-24,x1=4,n=420,seed=7):
    if k<=0:return
    g=np.random.default_rng(seed)
    for i in range(n):
        a=g.random(4);x=mix(x0,x1,a[0]);y=a[1]*26;zt=29+2*a[2];zg=HG(x);q=(t*(1.3+.5*a[2])+a[3])%1;z=zt+(zg-zt)*q;p,e=v(x,y,z),v(x+.25,y,max(zg,z-2.0));path(c,[p[:2],e[:2]]);c.set_line_width(3.4);rgb(c,(160,214,255),.72*k);c.stroke()
def cutshot(t,cam):v=V3((cam[0],cam[1],cam[2]),(cam[3],0,cam[4]),1180,1300);return v.draw(CB,LV,t,sb=(0,10,60),rock=2.),v
def WALL(t):
    f,v=cutshot(t,kk(t,(23.65,-26,-96,30,-22,10),(30.6,-12,-84,26,-9,13)));c=ctx(f);arrows(c,v,t,26.0,31.2,0,.62);cloudc(c,v,t,S(t,28.6,30.6)*.8,-3);label2(c,'THE WALL:|WESTERN GHATS',132,W/2,280,t,23.85,26.0,YE);label2(c,'WET WIND FROM|ARABIAN SEA',124,W/2,280,t,26.2,28.0,CYN);label2(c,'HITS THE WALL,|CLIMBS UP',132,W/2,280,t,28.15,30.7,WH)
    p=v(-62,0,-5);lay(c,'ARABIAN SEA',52,clip(p[0],210,W-200),p[1]+6,t,24.3,30.7,0,.95);p=v(1,0,HG(0)+2);tag3d(c,lambda *_:p,'MAHABALESHWAR',(0,0,0),t,24.6,28.6,YE,44,120);return f,c
def RAIN(t):
    f,v=cutshot(t,kk(t,(30.65,-12,-84,26,-9,13),(36.55,-10,-70,26,-9,15)));c=ctx(f);k=S(t,32.4,33.6);rainc(c,v,t,S(t,33.4,34.4));cloudc(c,v,t,1,-2,1+.25*k,dark=k);arrows(c,v,t,30.6,36.5,0,.6);label2(c,'UP HERE,|IT IS COLD',150,W/2,280,t,30.85,32.35,CYN);label2(c,'VAPOUR BECOMES|WATER',130,W/2,280,t,32.45,33.9,WH);label2(c,'MOST RAIN FALLS|ON THIS SIDE',124,W/2,280,t,34.05,36.6,CYN);return f,c
def sunc(c,x,y,r,t,al):
    g=C.RadialGradient(x,y,r*.2,x,y,r*3);g.add_color_stop_rgba(0,1,.95,.6,al);g.add_color_stop_rgba(.3,1,.86,.4,.5*al);g.add_color_stop_rgba(1,1,.8,.3,0);c.set_source(g);c.new_path();c.arc(x,y,r*3,0,7);c.fill();c.new_path();c.arc(x,y,r,0,7);rgb(c,(255,244,190),al);c.fill()
def SHAD(t):
    f,v=cutshot(t,kk(t,(36.55,-10,-70,26,-9,15),(40.2,18,-74,26,17,13),(46.25,24,-84,28,21,12)));c=ctx(f);sunc(c,W-170,620,62,t,S(t,39.6,41));rainc(c,v,t,1);cloudc(c,v,t,1,-2,1.2,dark=1);cloudc(c,v,t,S(t,36.8,38.2)*.55,0,.55,8,30,9,46);arrows(c,v,t,36.9,46.2,.5,1);label2(c,'PAST THE WALL,|CLOUDS ARE LIGHT',118,W/2,275,t,36.9,39.9,WH);label2(c,'AIR SINKS|AND WARMS',150,W/2,285,t,40.1,41.95,HOT);label2(c,'MUCH LESS|RAIN',170,W/2,290,t,42.1,43.7,RE);label2(c,'THE RAIN|SHADOW',180,W/2,300,t,43.95,46.3,YE);return f,c
KR=[(73.66,17.95),(73.86,17.96),(74.01,17.70),(74.18,17.29),(74.42,16.98),(74.60,16.80),(74.80,16.66),(75.15,16.57),(75.60,16.32),(75.90,16.33),(76.35,16.43),(76.75,16.30),(77.25,16.38),(77.75,16.33),(78.25,15.98),(78.90,16.09),(79.32,16.57),(79.75,16.72),(80.25,16.60),(80.62,16.50),(80.85,16.12),(80.92,15.80)]
RK=RV.get('krishna') or KR
def KRI(t):
    cam=zc(t,(46.3,73.9,17.7,330,18,0),(49.4,74.6,17.2,190,16,0),(54.0,77.3,16.9,88,12,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,6,.8);R_=[cam(*p)[:2] for p in smooth(RK,8)] if len(RK)<60 else [cam(*p)[:2] for p in RK];u=S(t,47.6,53.0)
    if u>0:P_=part(R_,u);gline(c,P_,(60,170,255),15,1.);x,y=P_[-1];c.new_path();c.arc(x,y,20,0,7);rgb(c,WH,1);c.fill()
    def tm(s,p,a,b,col,q=58,h=130,dx=0):tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
    tm('MAHABALESHWAR',MB,46.6,54.1,YE,54,150,40);label2(c,'NOW THE|SURPRISE',160,W/2,290,t,46.4,47.55,WH);label2(c,'THIS WATER BECOMES|RIVER KRISHNA',112,W/2,275,t,47.7,51.0,CYN);label2(c,'AND FEEDS THE|DRY SIDE!',140,W/2,285,t,51.1,54.1,GR);return f,c
def both(t,cam):
    f,v=cutshot(t,cam);c=ctx(f);sunc(c,W-165,640,66,t,1);rainc(c,v,t,1,-27,2,620);cloudc(c,v,t,1,-3,1.25,dark=.9);g=np.random.default_rng(2)
    if (t*1.3)%3.1<.16:c.set_source_rgba(.8,.9,1,.22);c.paint()
    for i in range(7):                                            # dry ground: dust drifting
        a=g.random(3);x=12+34*((a[0]+t*.03)%1);p=v(x,3+10*a[1],HG(x)+.6);q=C.RadialGradient(p[0],p[1],2,p[0],p[1],90);q.add_color_stop_rgba(0,.94,.80,.56,.30);q.add_color_stop_rgba(1,.94,.80,.56,0);c.set_source(q);c.new_path();c.arc(p[0],p[1],90,0,7);c.fill()
    return f,c,v
def HOOK(t):
    f,c,v=both(t,kk(t,(0,3,-62,24,3,13),(3.2,3,-70,25,3,13),(7.7,1,-82,30,1,12)));label2(c,'RAIN, RAIN...',150,W/2,230,t,.05,1.45,CYN);label2(c,'AND DRY LAND!',150,W/2,230,t,1.5,3.1,HOT);label2(c,'ONE WALL|IN BETWEEN',150,W/2,275,t,3.25,4.7,YE);label2(c,'BUILT BY|THE EARTH',160,W/2,285,t,4.85,7.7,WH)
    for s_,x,a,col in(('WET',W*.20,.3,CYN),('DRY',W*.80,1.5,HOT)):glow(c,s_,120,x,1560,t,a,4.6,col,-3)
    return f,c
def END(t):
    f,c,v=both(t,kk(t,(54.1,1,-84,30,1,12),(60.6,3,-66,25,3,13)));label2(c,'WHICH SIDE IS|YOUR CITY ON?',140,W/2,280,t,54.3,99,YE);glow(c,'RAINY?',104,W*.24,1560,t,57.45,99,CYN,-3);glow(c,'SHADOW?',104,W*.72,1560,t,58.4,99,HOT,-3);return f,c
CUT=[7.7,23.65,30.65,36.55,46.3,54.1]
SCN=[HOOK,TWOP,WALL,RAIN,SHAD,KRI,END]
