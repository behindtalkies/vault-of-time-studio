import size;size.tall(59.9)
from zk import *
from people import *
M=KIT+'data/s25maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};YL=YE;RE=(255,70,60)
# ---------- real land: the stream fans below the hills near Haldwani
HZ_=(226,214,200);SK=((170,112,60),HZ_);_q=QM['glh11'];_N=256*2**11
def L(lo,la):return (lo+180)/360*_N-_q['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*_N-_q['y0']
def land():
    z=np.load(M+'glh11.npz')['z'].astype(np.float32);z=cv2.GaussianBlur(z,(0,0),1.2);h,w=z.shape;i=cv2.resize(cv2.imread(M+'gl12.png'),(w*2,h*2)).astype(np.float32);i=255*(i/255)**.62;l=i.mean(2,keepdims=True);i=(l+(i-l)*1.55).clip(0,255);i=i*np.float32((.90,1.02,1.0));Z=cv2.resize(z,(w*2,h*2),interpolation=cv2.INTER_CUBIC);gy,gx=np.gradient(Z*.045);sh=np.clip((1+gx*1.1+gy*.8)/np.sqrt(1+(gx*1.3)**2+(gy*1.3)**2),.4,1.4)[...,None];return P3(z,(i*(.36+.68*sh)).clip(0,255).astype(np.uint8),.055,haze=HZ_,sky=SK)
AL=land();GOLA=[(79.546,29.262),(79.549,29.235),(79.551,29.20),(79.552,29.16),(79.557,29.12),(79.562,29.08),(79.560,29.04),(79.553,29.00)]
def shot(cam,t):
    a,b=L(cam[0],cam[1]),L(cam[3],cam[4]);v=AL.view(a[0],a[1],cam[2],b[0],b[1],cam[5],cam[6]);return v.draw(0,hz=(700,1900)),v
# ---------- the cut block. metres. x: north (hills) on the left, south on the right. stream along y~0..; cut face y=0
DK=dict(DAY,sun=(-.5,-.5,.62),sunc=(1.06,.97,.80),amb=(.50,.55,.60),top=(.20,.48,.84),hor=(.84,.91,.95),fog=.0016)
ST=[(164,158,150),(138,134,130),(186,176,160),(120,116,114),(174,160,140)]
def gz(x):return np.interp(x,[-60,0,60,140],[3.2,0,-3.0,-5.0])
def bedy(x):return 4.2+1.1*np.sin(np.asarray(x)*.16)
def ground(x0,x1,wid=2.3,green=1.,nx=150,rocky=1.):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.concatenate([np.linspace(0,11,46),np.linspace(12,70,34)]));d=np.abs(Y-bedy(X));bd=np.exp(-(d/wid)**4);Z=gz(X)-.55*bd+.10*np.sin(X*1.3+Y)*np.sin(Y*1.1)+np.where(d>wid,.35*np.clip((d-wid)/2,0,1),0)
    def col(T):n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;dd=np.abs(p[:,1]-bedy(p[:,0]));k=np.clip((dd-wid*.95)/.7,0,1)[:,None];nz=(.9+.14*np.sin(p[:,0]*3.1+2*np.sin(p[:,1]*1.7)))[:,None];q=np.float32((.66,.62,.55))*(1-k)+(np.float32((.42,.60,.28))*green+np.float32((.66,.58,.42))*(1-green))*k;q=q*nz;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,col)
def stones(x0,x1,n,seed=1,wid=2.2,s=1.,face=False,depth=6.,big=0.):
    g=np.random.default_rng(seed);m=Mesh()
    for i in range(n):
        x=g.uniform(x0,x1)
        if face:z=float(gz(x))-.45-depth*g.random();r=(.16+.34*g.random()**1.6)*s;m.ball(x,.02,z,r*1.25,r*.55,r,ST[i%5],n=9,m=6,j=.25,seed=i)
        else:y=float(bedy(x))+g.uniform(-wid,wid);r=(.10+.34*g.random()**2.2)*s+big*(g.random()<.06);m.ball(x,y,float(gz(x))-.50+r*.35,r*1.3,r,r*.75,ST[i%5],n=8,m=5,j=.3,seed=i)
    return m.arr()
def face(x0,x1,kind,depth=7.,nx=90):
    """kind: list of (to_depth, colour) under the surface at the cut"""
    m=Mesh();xs=np.linspace(x0,x1,nx);z=gz(xs)-.55*np.exp(-(np.abs(0-bedy(xs))/2.3)**4)+.35
    z=gz(xs)+.10*np.sin(xs*1.3)*0+.35
    for i in range(nx-1):
        d0=0
        for d1,cc in kind:
            w=lambda x,d:d+(.18*math.sin(x*.5+d*2) if 0<d<30 else 0);m.quad((xs[i],0,z[i]-w(xs[i],d1)),(xs[i+1],0,z[i+1]-w(xs[i+1],d1)),(xs[i+1],0,z[i+1]-w(xs[i+1],d0)),(xs[i],0,z[i]-w(xs[i],d0)),cc,5);d0=d1
    return m.arr()
GRV=[(.5,(112,92,66)),(7.4,(120,110,98)),(40,(92,84,80))]
def stream(t,x0,x1,w0=1.5,w1=1.5,col=(.20,.58,.74),dz=-.33,fadeto=None):
    if x1-x0<.3:return None
    xs=np.linspace(x0,x1,max(8,int((x1-x0)*3)));X=np.repeat(xs[None],9,0);u=np.linspace(-1,1,9)[:,None];w=np.interp(xs,[x0,x1],[w0,w1])[None]
    if fadeto:w=w*np.clip((fadeto-xs)/6,0,1)[None]**.6
    Y=bedy(X)+u*w;Z=gz(X)+dz+.05*np.sin(X*2.6-t*7+Y*2)+.03*np.sin(X*5-t*11)-.1*np.abs(u)**3
    def cc(T):n=len(T)//2;p=T[:n].mean(1);k=np.clip(np.sin(p[:,0]*2.6-t*7+p[:,1]*2)*.5+.3*np.sin(p[:,0]*6-t*13+p[:,1]*5),0,1)[:,None];q=np.float32(col)*(1-.55*k)+np.float32((.92,.98,1))*.55*k;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,cc)
def trees(x0,x1,n,seed=2,q=1.,yr=(9,40),col=(74,128,52)):
    g=np.random.default_rng(seed);m=Mesh()
    for i in range(n):x,y=g.uniform(x0,x1),g.uniform(*yr);o=Mesh();tree(o,0,0,q*(.8+.5*g.random()),int(g.integers(1e6)),col);a=moved(o.arr(),x,y,float(gz(x))+.3);m.v.append(a[0]);m.n.append(a[1]);m.c.append(a[2]);m.m.append(a[3]);m.u.append(a[4])
    return m.arr()
def hills():
    X,Y=np.meshgrid(np.linspace(-190,190,120),np.linspace(60,230,50));g=np.random.default_rng(5);N_=cv2.GaussianBlur(g.normal(size=X.shape).astype(np.float32),(0,0),3.2);N_/=np.abs(N_).max();Z=np.clip((Y-66)/70,0,1)*(26+46*np.abs(N_)+10*np.sin(X*.05))-3
    def col(T):n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;k=np.clip((p[:,2]-34)/30,0,1)[:,None];q=np.float32((.30,.50,.26))*(1-k)+np.float32((.48,.56,.50))*k;return np.concatenate([q,q]).astype(np.float32)
    return sheet_(X,Y,Z,col)
HL=hills()
DRY=join(ground(-22,30),face(-22,30,GRV),stones(-22,30,700,1),stones(-20,28,260,3,face=True,depth=6.4),trees(-22,30,16),HL)
def drops(c,v,t,x0,x1,z0f,z1f,n=90,al=1.,seed=2,col=(120,210,255),sp=.55):     # water trickling down between the stones on the face
    if al<=0:return
    g=np.random.default_rng(seed)
    for i in range(n):
        a=g.random(4);q=(t*sp*(.7+.6*a[0])+a[1])%1;x=mix(x0,x1,a[2])+.18*math.sin(q*16+i)+q*.8;z=mix(z0f(x),z1f(x),q);p,e=v(x,-.06,z),v(x-.03,-.06,z+.34)
        if p and e:gline(c,[e[:2],p[:2]],col,5.5,al*(.35+.65*math.sin(math.pi*q)))
def flow(c,v,t,x0,x1,zf,k=1.,n=7,w=8,col=(90,200,255)):       # underground water moving along the face
    if k<=0:return
    for j in range(n):
        P_=[]
        for x in np.linspace(x0,mix(x0,x1,k),60):p=v(x,-.05,zf(x)-j*.38+.13*math.sin(x*1.1+j*1.7+t*.6));p and P_.append(p[:2])
        if len(P_)>2:dashline(c,P_,w,col,.80,46,34,-t*150-j*40);dashline(c,P_,w*.35,(226,246,255),.9,20,60,-t*150-j*40)
def wetband(c,v,x0,x1,z0f,z1f,al):                            # blue glow where the stones are full of water
    if al<=0:return
    xs=np.linspace(x0,x1,50);P=[v(x,-.03,z0f(x))[:2] for x in xs];Q=[v(x,-.03,z1f(x))[:2] for x in xs];path(c,P+Q[::-1]);c.close_path();rgb(c,(30,130,220),.34*al);c.fill();gline(c,P,(160,224,255),4,.8*al)
def HOOK(t):
    u=S(t,0,CUT[0]);xe=5.5+.4*math.sin(t*2);v=V3((mix(-4,3.5,u),mix(-13.5,-10.5,u),mix(6.4,3.6,u)),(mix(2.0,5.0,u),3.2,mix(.1,-1.5,u)),1180,mix(1120,1090,u));f=v.draw(join(DRY,stream(t,-22,xe,1.9,1.7,fadeto=xe)),DK,t,sb=(0,3,26),rock=2.);c=ctx(f);k=S(t,2.5,3.4);drops(c,v,t,.5,6.5,lambda x:gz(x)+.1,lambda x:gz(x)-4.2,110,k);wetband(c,v,-22,30,lambda x:gz(x)-3.9,lambda x:gz(x)-6.3,S(t,3.2,4.2))
    p=v(xe-.5,bedy(xe),gz(xe));
    if t<2.6:
        for j in range(2):q=(t*.8+j*.5)%1;c.new_path();c.arc(p[0],p[1],60+150*q,0,7);c.set_line_width(8);rgb(c,YE,(1-q)*S(t,.7,1.0));c.stroke()
    L2(c,'THIS RIVER...',t,.05,.82,WH,150,240);L2(c,'...DISAPPEARS!',t,.84,2.6,YE,140,240);L2(c,'WHERE DOES THE|WATER GO?',t,2.7,CUT[0],CYN);return f,c
def MAPB(t):
    a,b=CUT[0],CUT[1];m=6.5
    if t<m:cam=zc(t,(a,79.5,24.5,44,10,0),(m,79.5,28.9,250,24,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,5,.6);area(c,cam,B['UTTARAKHAND'],GR,.18*S(t,a+.5,a+1),6,S(t,a+.5,a+1));L2(c,'AT THE FOOT OF|THE HIMALAYA',t,a+.05,m,WH);return f,c
    f,v=shot(kk(t,(m,79.50,28.86,120,79.53,29.25,1150,560),(b,79.51,28.90,100,79.54,29.25,1150,600)),t);c=ctx(f);band(c,v,S(t,7.3,8.0));L2(c,'THE BHABAR|BELT',t,6.9,b,YE);return f,c
def band(c,v,k,al=.30,la=(29.235,29.05),txt=None):           # Bhabar strip on the real land
    if k<=0:return
    top=[v(*L(lo,la[0]+.03*math.sin((lo-79.2)*9))) for lo in np.linspace(79.28,79.74,40)];bot=[v(*L(lo,la[1]+.02*math.sin((lo-79.2)*8+1))) for lo in np.linspace(79.28,79.74,40)];P=[p[:2] for p in top if p];Q=[p[:2] for p in bot if p]
    if len(P)>2 and len(Q)>2:path(c,P+Q[::-1]);c.close_path();rgb(c,YE,al*k);c.fill();gline(c,P,YE,6,.9*k);gline(c,Q,YE,6,.9*k)
# ---------- stones come down and are left behind
def FAN(t):
    a,b=CUT[1],CUT[2];u=S(t,a,b);v=V3((mix(-15,2,u),mix(-12.5,-14,u),mix(8.2,6.2,u)),(mix(-6,5,u),3.6,mix(1.0,-.6,u)),1180,1080);sl=S(t,12.5,14.5);A=[WETB,stream(t,-26,34,2.0,mix(2.0,1.2,sl))];m=Mesh();g=np.random.default_rng(4)
    for i in range(70):
        h=g.random(5);st=-24+30*h[0];x=st+6.0*(t-a)*(.7+.6*h[1]);stop=-2+22*h[2];
        if x>stop:x=stop+.0
        r=.22+.42*h[3]**1.4;roll=t*4 if x<stop else 0;y=float(bedy(x))+(h[4]-.5)*3.2;m.ball(x,y,float(gz(x))-.35+r*.55+(.10*abs(math.sin(t*7+i)) if x<stop else 0),r*1.2,r,r*.85,ST[i%5],n=8,m=6,j=.3,seed=i,rot=math.degrees(roll)+i*40)
    A.append(m.arr());f=v.draw(join(*A),DK,t,sb=(0,3,30),rock=2.);c=ctx(f);L2(c,'RIVERS BRING|BIG STONES',t,a+.05,12.4,WH);L2(c,'ON FLAT LAND|WATER SLOWS',t,12.5,14.95,CYN);L2(c,'STONES ARE|LEFT HERE',t,15.0,b,YE);return f,c
WETB=join(ground(-30,36),face(-30,36,GRV),stones(-30,36,300,7),stones(-28,34,300,3,face=True,depth=6.4),trees(-30,36,20,5),HL)
def SIEVE(t):
    a,b=CUT[2],CUT[3];u=S(t,a,b);xe=mix(16,6,S(t,20.2,22.2));v=V3((mix(3.5,5.0,u),mix(-11,-8.2,u),mix(2.2,.6,u)),(mix(4.5,5.0,u),2,mix(-1.5,-2.2,u)),1180,1090);f=v.draw(join(DRY,stream(t,-22,xe,1.9,1.7,fadeto=xe)),DK,t,sb=(0,3,22),rock=2.);c=ctx(f);k=S(t,a+1.0,a+2);drops(c,v,t,0,11,lambda x:gz(x)+.1,lambda x:gz(x)-4.6,190,k);wetband(c,v,-4,14,lambda x:gz(x)-4.3,lambda x:gz(x)-6.9,S(t,19.5,21));L2(c,'THE GROUND WORKS|LIKE A SIEVE',t,a+.05,20.05,WH);L2(c,'SMALL RIVERS|SINK IN!',t,20.15,b,CYN);return f,c
def UPDN(t):
    a,b=CUT[3],CUT[4];u=S(t,a,b);zc_=S(t,24.8,25.8);v=V3((mix(8,17,u),-11.5,mix(3.4,-.6,zc_)),(mix(10,18,u),2,mix(-.4,-3.6,zc_)),1180,1100);f=v.draw(DRY2,DK,t,sb=(0,3,24),rock=2.);c=ctx(f);wetband(c,v,-2,39,lambda x:gz(x)-3.7,lambda x:gz(x)-6.7,1);flow(c,v,t,-2,39,lambda x:gz(x)-4.0);L2(c,'ON TOP:|DRY STONES',t,a+.05,24.95,HOT);L2(c,'BELOW: MOVING|WATER!',t,25.05,b,CYN);return f,c
DRY2=join(ground(-4,42),face(-4,42,GRV),stones(-4,42,760,11),stones(-4,42,300,13,face=True,depth=6.4),trees(-4,42,18,8),HL)
def WIDE(t):
    a,b=CUT[4],CUT[5];m=30.75
    if t<m:
        f,v=shot(kk(t,(a,79.50,28.86,110,79.54,29.22,1150,600),(m,79.49,28.90,135,79.54,29.17,1150,520)),t);c=ctx(f);band(c,v,1);p,q=v(*L(79.535,29.235),12),v(*L(79.515,29.05),12);k=S(t,28.7,29.5);p and q and k>0 and (gline(c,[p[:2],(mix(p[0],q[0],k),mix(p[1],q[1],k))],RE,13),[(c.new_path(),c.arc(x,y,17,0,7),rgb(c,RE,1),c.fill()) for x,y in(p[:2],(mix(p[0],q[0],k),mix(p[1],q[1],k)))]);L2(c,'THIS STONE|BELT IS...',t,a+.05,28.7,WH);L2(c,'8 TO 16 KM|WIDE',t,28.78,m,YE);return f,c
    u=S(t,m,b);v=V3((mix(38,50,u),-12.5,mix(2.6,2.0,u)),(mix(40,51,u),2.4,-4.2),1180,1060);f=v.draw(EDGE,DK,t,sb=(0,3,26),rock=2.);c=ctx(f);wetband(c,v,24,50,lambda x:gz(x)-3.4,lambda x:gz(x)-6.4,1);flow(c,v,t,24,50,lambda x:gz(x)-3.7);L2(c,'THEN THE GROUND|CHANGES',t,m+.05,33.15,WH);L2(c,'FEWER STONES,|MORE FINE SOIL',t,33.25,b,YE);side(c,v,t,m+.4,b);return f,c
def side(c,v,t,a,b):
    for s,x in(('STONES',46.2),('FINE SOIL',54.2)):
        p=v(x,0,gz(x)-5.4);p and 120<p[0]<W-190 and lay(c,s,58,p[0],p[1]+190,t,a,b,0,.95)
def clayface(x0,x1):
    m=Mesh();xs=np.linspace(x0,x1,60);z=gz(xs)+.35
    for i in range(59):
        for d0,d1,cc in((0,.8,(96,84,54)),(.8,2.0,(150,122,84)),(2.0,3.4,(130,104,76)),(3.4,5.2,(158,128,90)),(5.2,7.6,(124,98,74)),(7.6,40,(92,84,80))):w=lambda x,d:d+(.12*math.sin(x*.5+d*2) if 0<d<30 else 0);m.quad((xs[i],0,z[i]-w(xs[i],d1)),(xs[i+1],0,z[i+1]-w(xs[i+1],d1)),(xs[i+1],0,z[i+1]-w(xs[i+1],d0)),(xs[i],0,z[i]-w(xs[i],d0)),cc,5)
    # ragged tongue of stones going into the clay
    return m.arr()
def reedsm(x0,x1,n,seed=3,yr=(.3,24)):
    g=np.random.default_rng(seed);T=[];
    for i in range(n):
        x,y=g.uniform(x0,x1),g.uniform(*yr);z=float(gz(x))+.1
        for k in range(4):a=g.random()*6.3;h=.9+1.3*g.random();T.append([(x-.07*math.sin(a),y+.07*math.cos(a),z),(x+.07*math.sin(a),y-.07*math.cos(a),z),(x+.3*math.cos(a),y+.3*math.sin(a),z+h)])
    T=np.float32(T);m=Mesh();m.add(T,np.float32((.34,.62,.22))*(.75+.5*g.random((len(T),1))),0,nr=np.tile(np.float32((-.2,-.4,.9)),(len(T),1)));return m.arr()
_xs=50.
EDGE=join(ground(22,_xs,nx=90),ground(_xs,78,nx=90,wid=1.2),face(22,_xs,GRV,nx=50),clayface(_xs,78),stones(22,_xs,420,21),stones(22,_xs+.5,210,23,face=True,depth=6.4),stones(_xs,_xs+5,22,27,face=True,depth=5.,s=.6),trees(22,46,9,8),trees(52,78,26,9,1.25,(9,40),(58,122,44)),reedsm(52,78,420),HL)
def pools(t,k):
    if k<=.02:return None
    X,Y=np.meshgrid(np.linspace(_xs-1.5,78,70),np.linspace(.03,9.5,26));Z=gz(X)+.02+.28*k*0+.03*np.sin(X*3+t*3+Y)+mix(-.5,.42,k)-.06*np.abs(np.sin(X*.7+Y))
    def cc(T):n=len(T)//2;p=T[:n].mean(1);q=np.float32((.22,.58,.70))*(1+.12*np.sin(p[:,0:1]*3+t*3+p[:,1:2]*2));return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,cc)
def rise(c,v,t,k):                                           # water climbing where the clay blocks it
    for j in range(7):
        P_=[]
        for q in np.linspace(0,k,40):
            if q<.55:x=mix(40,_xs-.6-j*.28,q/.55);z=gz(x)-3.7-j*.38
            else:w=(q-.55)/.45;x=_xs-.6-j*.28+w*(1.3+j*.7);z=mix(gz(x)-3.7-j*.38,gz(x)+.45,w**.9)
            p=v(x,-.05,z);p and P_.append(p[:2])
        if len(P_)>2:dashline(c,P_,9,(90,200,255),.9,46,30,-t*170-j*30);dashline(c,P_,3.5,(226,246,255),.9,20,56,-t*170-j*30)
def springs(c,v,t,k):
    if k<=0:return
    g=np.random.default_rng(6);P_=[]
    for i in range(70):a=g.random(4);q=(t*1.1+a[0])%1;s=i%4;x=_xs+1.2+s*3.0;P_.append((x+(a[1]-.5)*1.3*q,.6+(s%2)*2.5+(a[2]-.5)*q,gz(x)+.5+3.4*q*(1-q)*k*(1.1-.2*s),.10+.16*q,.85*(1-q)*k))
    puffs(c,v,P_,(226,244,255),t)
def UP(t):
    a,b=CUT[5],CUT[6];u=S(t,a,b);k=S(t,a+.3,39.4);pk=S(t,38.9,40.3);v=V3((mix(49,52,u),mix(-12.5,-10.8,u),mix(1.0,1.6,u)),(mix(50,52,u),2,mix(-4.8,-3.6,u)),1180,1080);f=v.draw(join(EDGE,pools(t,pk)),DK,t,sb=(0,3,24),rock=2.);c=ctx(f);wetband(c,v,30,_xs,lambda x:gz(x)-3.4,lambda x:gz(x)-6.4,1);rise(c,v,t,k);springs(c,v,t,S(t,39.0,39.8));L2(c,"WATER CAN'T|PASS EASILY",t,a+.05,38.1,WH);L2(c,'IT COMES|BACK UP!',t,38.2,b,CYN);side(c,v,t,a,38.5);return f,c
def TERAI(t):
    a,b=CUT[6],CUT[7]
    if t<42.75:
        f,v=shot(kk(t,(a,79.52,28.84,105,79.53,29.10,1150,600),(42.75,79.52,28.80,95,79.53,29.05,1150,620)),t);c=ctx(f);band(c,v,.6,.16);k=S(t,a+.2,a+.9);top=[v(*L(lo,29.04+.02*math.sin((lo-79.2)*8+1))) for lo in np.linspace(79.3,79.74,30)];bot=[v(*L(lo,28.93)) for lo in np.linspace(79.3,79.74,30)];P=[p[:2] for p in top if p];Q=[p[:2] for p in bot if p];len(P)>2 and len(Q)>2 and (path(c,P+Q[::-1]),c.close_path(),rgb(c,GR,.36*k),c.fill(),gline(c,P,GR,7,k));L2(c,'THE TERAI',t,a+.05,42.75,GR,190,270);return f,c
    u=S(t,42.75,b);v=V3((mix(58,70,u),-8.5,mix(2.6,2.2,u)),(mix(61,70,u),6,-1.6),1180,1080);m=Mesh();pman(m,71.5,5.5,float(gz(71.5))+.45,(230,80,60),ph=.2,face=200,arm=.6+.2*math.sin(t*3));f=v.draw(join(EDGE,pools(t,.93),RICEF,m.arr()),DK,t,sb=(0,3,24),rock=2.);c=ctx(f);L2(c,'MARSH,',t,42.85,43.75,CYN,190,260);L2(c,'THICK FOREST,',t,43.8,44.85,GR,150,260);L2(c,'GREEN FIELDS',t,44.9,b,YE,160,260);return f,c
_r=rice(66,78,1.0,8,.42,.5,.9,3);_r[0][:,:,2]+=gz(_r[0][:,:,0].mean(1))[:,None]+.3;RICEF=_r
def SAME(t):
    a,b=CUT[7],CUT[8];u=S(t,a,b);x=mix(8,50,S(t,47.9,50.0));v=V3((x,-15,3.4),(x+1,2,float(gz(x))-2.0),1180,1060);f=v.draw(join(LONG,stream(t,-6,12,1.9,1.7,fadeto=12),pools(t,1)),DK,t,sb=(0,3,28),rock=2.);c=ctx(f);drops(c,v,t,4,12,lambda q:gz(q)+.1,lambda q:gz(q)-4,80,1);wetband(c,v,4,_xs,lambda q:gz(q)-3.4,lambda q:gz(q)-6.4,1);flow(c,v,t,8,_xs-1,lambda q:gz(q)-3.7);rise(c,v,t,1);springs(c,v,t,1);L2(c,'IT IS THE|SAME WATER!',t,a+.05,47.55,WH);L2(c,'HIDES HERE...',t,47.65,48.95,HOT,150,260);L2(c,'...COMES OUT|THERE!',t,49.0,b,CYN);return f,c
LONG=join(EDGE,ground(-6,22,nx=90),face(-6,22,GRV,nx=50),stones(-6,22,420,31),stones(-6,22,180,33,face=True,depth=6.4),trees(-6,22,9,18))
RV=json.load(open(KIT+'data/s10rivers.json'))
GG=max(([tuple(p[:2]) for p in q] for q in (v if isinstance(v[0],(list,tuple)) and not isinstance(v[0][0],(list,tuple)) else v[0] for v in RV)),key=len)
def BIG(t):
    a,b=CUT[8],CUT[9];cam=zc(t,(a,79.6,28.6,150,24,0),(b,80.0,28.3,125,22,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['UTTARAKHAND'],GR,.10,5,.7);P_=[cam(*p)[:2] for p in GG if 76<p[0]<90];gline(c,P_,(40,150,255),16,1);dashline(c,P_,6,(220,242,255),.9,30,46,-t*160);p=cam(78.2,29.2);lay(c,'GANGA',66,p[0]+110,p[1]+70,t,a+.2,b,0,1)
    k=S(t,53.2,53.8)
    for j,(x,y) in enumerate(((79.0,29.45),(79.35,29.33),(79.65,29.20),(79.95,29.08))):
        Q=[cam(x+.05*math.sin(q*9+j)+.10*q,y-.42*q)[:2] for q in np.linspace(0,1,24)];n=int(24*.55);k>0 and (gline(c,Q[:n],(90,200,255),9,k),dashline(c,Q[n-1:],7,(200,230,255),.75*k,10,16,-t*60))
    L2(c,'BIG RIVERS LIKE GANGA|DO NOT HIDE',t,a+.05,53.05,WH,112);L2(c,'MOSTLY SMALL|STREAMS DO',t,53.15,b,CYN);return f,c
def END(t):
    a=CUT[9];u=S(t,a,DUR);xe=6;v=V3((mix(2,-3,u),mix(-11,-14,u),mix(4.2,6.0,u)),(mix(4.5,2,u),3.2,mix(-1.0,-.4,u)),1180,1100);f=v.draw(join(DRY,stream(t,-22,xe,1.9,1.7,fadeto=xe)),DK,t,sb=(0,3,26),rock=2.);c=ctx(f);drops(c,v,t,.5,7,lambda x:gz(x)+.1,lambda x:gz(x)-4.2,110,1);wetband(c,v,-22,30,lambda x:gz(x)-3.9,lambda x:gz(x)-6.3,1);flow(c,v,t,-22,30,lambda x:gz(x)-4.2);L2(c,'HAVE YOU SEEN A|RIVER VANISH?',t,a+.1,99,YE);return f,c
CUT=[4.72,8.68,16.67,22.97,27.2,35.43,40.53,46.06,50.65,55.95]
SCN=[HOOK,MAPB,FAN,SIEVE,UPDN,WIDE,UP,TERAI,SAME,BIG,END]
