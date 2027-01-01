import size;size.tall(53.2)
from sea3d import *
from g3d import *
M=KIT+'data/s19maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));KU=(76.43,9.43)
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def zl_(n,fe=60):
    q=QM[n];N=256*2**q['z'];i=cv2.imread(M+n+'.png').astype(np.float32);i=255*(i/255)**.60;l=i.mean(2,keepdims=True);return Lay((l+(i-l)*1.55).clip(0,255).astype(np.uint8),q['x0']/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*q['y0']/N)))),N/360,fe)
K10,K13=zl_('k10'),zl_('k13');match(K10,BA,None,1.30,60);match(K13,K10,None,1.12,60)
def tgm(c,cam,s,p,t,a,b,col=YE,q=62,h=130,dx=0):tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
# ---------- the cut-open bank. metres; canal water = 0 = sea level; field = -2.6
FL=-2.6;SKN=(176,122,88);DAYK=dict(DAY,sun=(-.42,-.55,.60),sunc=(1.06,.96,.78),amb=(.48,.54,.58),top=(.18,.48,.84),hor=(.80,.90,.96),fog=.0035)
def gz(x,u=1.):                                                  # ground line: canal bed, bank, field
    x=np.asarray(x,np.float32);z=np.interp(x,[-60,-7,-2.6,-1.3,1.3,2.4,5.2,60],[-3.6,-3.4,.55,.95,.95,.55,FL,FL]);return np.where(z>FL,FL+(z-FL)*u,z)
def sheet_(X,Y,Z,col):
    P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m=Mesh();m.add(T,col(T) if callable(col) else col,0);return m.arr()
def palmt(m,x,y,z,h=7.,sd=0):
    g=np.random.default_rng(sd);a=g.random()*6.3;k=.5+g.random()*.9;P=[(x+k*math.cos(a)*(i/8)**2,y+k*math.sin(a)*(i/8)**2,z+h*i/8) for i in range(9)];m.tube(P,np.linspace(.17,.10,9),(132,108,82),n=6);tx,ty,tz=P[-1]
    for j in range(13):
        b=j*6.283/13+g.random()*.3;L=2.5+.6*g.random();dz=.9*g.random();pr=None
        for i in range(7):
            q=i/6;r=L*q;zz=tz+(.5+dz)*math.sin(q*2.1)-1.9*q*q;w=.34*math.sin(math.pi*min(1,q*.92+.08));c_=(tx+r*math.cos(b),ty+r*math.sin(b),zz);l,r_=(c_[0]-w*math.sin(b),c_[1]+w*math.cos(b),zz-.10),(c_[0]+w*math.sin(b),c_[1]-w*math.cos(b),zz-.10)
            if pr:cc=(70+j%3*10,138+j%4*9,48);m.quad(pr[0],l,c_,pr[1],cc);m.quad(pr[1],c_,r_,pr[2],cc);m.quad(pr[1],c_,l,pr[0],cc);m.quad(pr[2],r_,c_,pr[1],cc)
            pr=(l,c_,r_)
    for j in range(4):m.ball(tx+.2*math.cos(j*1.6),ty+.2*math.sin(j*1.6),tz-.16,.15,.15,.17,(120,150,60),n=7,m=5)
def rice(x0,x1,y0,y1,dx=.42,dy=.5,h=.62,sd=1,gold=0.,z=FL):
    g=np.random.default_rng(sd);X,Y=np.meshgrid(np.arange(x0,x1,dx),np.arange(y0,y1,dy));X=(X+.10*g.normal(size=X.shape)).ravel();Y=(Y+.10*g.normal(size=Y.shape)).ravel();n=len(X);T=[];C_=[];c0=np.float32((.36,.68,.20))*(1-gold)+np.float32((.90,.74,.24))*gold
    for k in range(4):
        a=g.random(n)*6.3;l=h*(.75+.5*g.random(n));r=.17;b1=np.stack([X-np.sin(a)*.05,Y+np.cos(a)*.05,np.full(n,z)],1);b2=np.stack([X+np.sin(a)*.05,Y-np.cos(a)*.05,np.full(n,z)],1);tp=np.stack([X+r*np.cos(a),Y+r*np.sin(a),z+l],1);T.append(np.stack([b1,b2,tp],1));C_.append(c0*(.8+.45*g.random((n,1))))
    T=np.concatenate(T).astype(np.float32);nr=np.tile(np.float32((-.2,-.4,.9)),(len(T),1));nr/=np.linalg.norm(nr[0]);m=Mesh();m.add(T,np.concatenate(C_).clip(0,1).astype(np.float32),0,nr=nr);return m.arr()
def world(u=1.,gap=0.,bare=False,ymax=70):
    xs=np.concatenate([np.linspace(-60,-9,12),np.linspace(-8,7,46),np.linspace(8,60,14)]);ys=np.linspace(0,ymax,60);X,Y=np.meshgrid(xs,ys);Z=gz(X,u)
    if gap>0:k=np.exp(-((Y-9)/2.6)**4)*gap;Z=np.where((X>-5)&(X<5.2),np.minimum(Z,mix(0,1,1)*(Z*(1-k)+(-2.5)*k)),Z)
    Z=Z+.05*np.sin(X*1.9+Y*.8)*(Z>-2.5)
    def col(T):
        n=len(T)//2;z=(T[:n].mean(1)[:,2]+T[n:].mean(1)[:,2])/2;x=T[:n].mean(1)[:,0];g=np.clip((z+.5)/.9,0,1)[:,None]*(.25 if bare else 1);q=np.float32((.52,.38,.25))*(1-g)+np.float32((.40,.62,.26))*g;w=((z<FL+.1)&(x>0))[:,None];q=np.where(w,np.float32((.42,.50,.30)),q);return np.concatenate([q,q]).astype(np.float32)
    A=sheet_(X,Y,Z,col);m=Mesh();zs=Z[0]
    for i in range(len(xs)-1):
        for d0,d1,cc in((0,.35,(146,104,66)),(.35,1.3,(122,86,58)),(1.3,3.2,(98,74,58)),(3.2,40,(78,62,54))):m.quad((xs[i],0,zs[i]-d1),(xs[i+1],0,zs[i+1]-d1),(xs[i+1],0,zs[i+1]-d0),(xs[i],0,zs[i]-d0),cc,5)
    return join(A,m.arr())
def watert(t,x0,x1,z,y0=0,y1=70,col=(.22,.56,.66),amp=.035):
    X,Y=np.meshgrid(np.linspace(x0,x1,26),np.concatenate([np.linspace(y0,18,40),np.linspace(19,y1,22)]));Z=z+amp*np.sin(X*1.7+t*2.1+Y*.7)+amp*np.sin(Y*2.1-t*2.6+X*.4)
    def cc(T):n=len(T)//2;k=(.5+.5*np.sin(T[:n].mean(1)[:,0]*1.9+T[:n].mean(1)[:,1]*1.3+t*2.3))[:,None]*.14;q=np.float32(col)*(1+k);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,cc)
def houseb():
    m=Mesh();X=np.linspace(-6.4,6.4,21);R_=[]
    for x in X:k=max(0,1-(abs(x)/6.5)**3);w=1.75*k**.6+.05;z0=-.35+1.15*(abs(x)/6.4)**4;e=.55+.9*(abs(x)/6.4)**4;R_.append([(x,-w,e),(x,-w*.8,z0+.3),(x,0,z0),(x,w*.8,z0+.3),(x,w,e)])
    m.loft(R_,(74,48,34),close=False);m.quad((-5,-1.5,.56),(5,-1.5,.56),(5,1.5,.56),(-5,1.5,.56),(150,110,70))
    a=np.linspace(0,math.pi,13)
    for x0,x1,hh in((-3.9,1.2,1.75),(1.5,3.9,1.5)):m.loft([[(x,1.62*math.cos(q),.75+hh*math.sin(q)) for q in a] for x in np.linspace(x0,x1,7)],(206,164,98),close=False);m.add([[(x0,1.62*math.cos(p),.75+hh*math.sin(p)),(x0,1.62*math.cos(q),.75+hh*math.sin(q)),(x0,0,.75)] for p,q in zip(a,a[1:])],(150,108,64));m.add([[(x1,1.62*math.cos(p),.75+hh*math.sin(p)),(x1,1.62*math.cos(q),.75+hh*math.sin(q)),(x1,0,.75)] for p,q in zip(a,a[1:])],(150,108,64))
    for x in(-2.8,-1.3,.2,2.6):m.box(x,-1.55,.95,.75,.14,.62,(60,40,30))
    return m.arr()
HB=houseb()
def canoe():
    m=Mesh();X=np.linspace(-2.9,2.9,15);R_=[]
    for x in X:k=max(0,1-(abs(x)/2.95)**2.6);w=.48*k**.6+.03;z0=-.15+.55*(abs(x)/2.9)**3;R_.append([(x,-w,.30+.42*(abs(x)/2.9)**2),(x,-w*.7,z0+.12),(x,0,z0),(x,w*.7,z0+.12),(x,w,.30+.42*(abs(x)/2.9)**2)])
    m.loft(R_,(92,58,38),close=False);return m.arr()
CN=canoe()
def pman(m,x,y,z,col,leg=(236,232,220),ph=0.,face=0,arm=0.,hat=True,q=1.):
    s=math.sin(ph)*.26;a=math.radians(face);fx,fy=math.cos(a),math.sin(a);V=lambda px,py,pz:(x+(px*fx-py*fy)*q,y+(px*fy+py*fx)*q,z+pz*q)
    for k in(-1,1):m.tube([V(0,.09*k,.86),V(s*k*.5,.09*k,.45),V(s*k,.10*k,.03)],.075*q,SKN,n=6)
    m.cyl(x,y,z+.50*q,.20*q,.42*q,leg,n=9,r2=.18*q);m.cyl(x,y,z+.88*q,.17*q,.55*q,col,n=9,r2=.21*q)
    for k in(-1,1):m.tube([V(0,.22*k,1.36),V(.16*arm+.04,.28*k,1.10+.10*arm),V(.42*arm+.06,.24*k,.84+.36*arm)],.052*q,SKN,n=6)
    m.cyl(x,y,z+1.40*q,.065*q,.12*q,SKN,n=6);m.ball(x,y,z+1.60*q,.13*q,.13*q,.16*q,(182,128,92),n=10,m=7);m.ball(x-fx*.02,y-fy*.02,z+1.66*q,.145*q,.145*q,.13*q,(30,24,22),n=10,m=6)
    if hat:m.cyl(x,y,z+1.68*q,.36*q,.05,(226,196,120),n=14,r2=.34*q);m.cyl(x,y,z+1.72*q,.20*q,.14*q,(216,184,106),n=12,r2=.08*q)
def palms(seed=3,n=9,x=(-.9,.9),y0=3.5,dy=6.4,u=1.):
    m=Mesh();g=np.random.default_rng(seed)
    for i in range(n):palmt(m,x[0]+(x[1]-x[0])*g.random(),y0+i*dy+g.random()*2,.85*1.-(1-u)*3.4,6.2+2.2*g.random(),seed*10+i)
    return m.arr()
WO=world();PL=palms();RC=rice(5.4,24,.3,30);RG=rice(5.4,24,.3,30,gold=.85,h=.72);_r2=[rice(24,58,.6,62,1.0,1.1,.75,2),rice(5.6,24,30,64,.9,1.0,.75,3)];RCF=join(RC,*_r2);_g2=[rice(24,58,.6,62,1.0,1.1,.8,2,.85),rice(5.6,24,30,64,.9,1.0,.8,3,.85)];RGF=join(RG,*_g2)
def front(c,v,t,x0,x1,z,al=.55,u=1.,bed=None):                  # see-through water on the cut face
    xs=np.linspace(x0,x1,60);b=gz(xs,u) if bed is None else np.full(60,bed);zz=z+.04*np.sin(xs*1.6+t*2.4);P=[v(x,0,q) for x,q in zip(xs,zz)];Q=[v(x,0,min(q,r)) for x,q,r in zip(xs,zz,b)];P,Q=[p[:2] for p in P if p],[p[:2] for p in Q if p];path(c,P+Q[::-1]);c.close_path();rgb(c,(20,118,196),al);c.fill();gline(c,P,(214,242,255),6,.95)
def level(c,v,a,x0=-14,x1=24,s='SEA LEVEL',q=46,sx=None):
    if a<=.01:return
    p,r=v(x0,-.05,0),v(x1,-.05,0);p=p or (0,v(0,0,0)[1]);r=r or (W,p[1]);c.save();c.set_dash([30,18],0);path(c,[p[:2],(mix(p[0],r[0],a),mix(p[1],r[1],a))]);c.set_line_width(8);rgb(c,RE,.95);c.stroke();c.restore();y=v(0,0,0)[1]
    if a>.6:lay(c,s,q,sx or W-190,y-44,9,0,99,0,clip((a-.6)*3))
LOWW=dict(x0=-60,x1=-2.2)
def base(t,rc=RCF,boat=None,can=None,extra=(),wo=None,pal=None):
    A=[wo or WO,pal or PL,watert(t,-60,-2.3,0)]
    if rc is not None:A.append(rc)
    if boat is not None:A.append(moved(HB,boat[0],boat[1],.02+.04*math.sin(t*1.7),boat[2]))
    if can is not None:
        m=Mesh();x,y,f_=can;pman(m,x-.9,y,.16,(220,90,60),ph=0,face=f_,arm=.8+.3*math.sin(t*2));A+=[moved(CN,x,y,.05+.03*math.sin(t*2.1),f_),m.arr()]
    return join(*A,*[e for e in extra if e is not None])
def farmers(t,P_):
    m=Mesh()
    for i,(x,y,f_,a) in enumerate(P_):pman(m,x,y,FL,((60,120,200),(230,80,60),(250,190,50),(90,170,110))[i%4],ph=.3,face=f_,arm=a+.25*math.sin(t*3+i))
    return m.arr()
def HOOK(t):
    u=S(t,0,6.4);v=V3((mix(3.6,1.6,u),mix(-15.5,-19.5,u),mix(1.2,2.0,u)),(mix(2.4,.4,u),4,mix(-.9,-.9,u)),1230,1345);f=v.draw(base(t,boat=(-5.0,9.5-.15*t,80),can=(-3.9,1.6+t*.18,84),extra=(farmers(t,((5.9,.9,150,.5),(8.0,3.4,20,.7),(10.5,8,60,.5))),)),DAYK,t,sb=(2,8,26),rock=2.);c=ctx(f);front(c,v,t,-16,-2.1,0);level(c,v,S(t,3.2,4.0),sx=W-180)
    label2(c,'FIELDS BELOW...',124,W/2,250,t,.05,1.3,GR);label2(c,'WATER ABOVE!',150,W/2,260,t,1.38,2.85,CYN);label2(c,'FARMING BELOW|SEA LEVEL',140,W/2,290,t,3.0,6.4,YE);return f,c
def MAPK(t):
    cam=zc(t,(6.42,77.5,13.5,70,10,0),(8.3,76.45,9.9,300,18,0),(10.0,76.43,9.50,1700,26,0),(12.4,76.44,9.47,2100,28,3));f=paint(cam,[BA,K10,K13],al=[1,1,1],fog=.3);c=ctx(f);k=1-S(t,8.6,9.3);area(c,cam,B['INDIA'],YL,.05*k,6,.8*k) if k>0 else 0;u=S(t,6.6,7.2)*k;area(c,cam,B['KERALA'],GR,.34*u,7,u) if u>0 else 0
    label2(c,'KERALA',190,W/2,290,t,6.6,8.25,GR);tgm(c,cam,'KUTTANAD',(76.44,9.47),t,7.5,12.4,YE,72,210);label2(c,'1 TO 3 M BELOW|SEA LEVEL',132,W/2,290,t,9.75,12.4,CYN);return f,c
def CLOSE(t):
    u=S(t,12.4,18.2);v=V3((mix(4.6,1.5,S(t,13.6,16.0)),mix(-9.5,-12.6,S(t,13.6,16.0)),-.5),(mix(4.2,1.1,S(t,13.6,16.0)),3.0,-.75),1180,1260);by=mix(-7.,7.5,R(t,13.8,18.6));f=v.draw(base(t,boat=(-5.6,17,86),can=(-3.35,.9+(t-14)*.16,82),extra=(farmers(t,((5.6,.9,165,.1),(8.6,4.6,20,.6))),)),DAYK,t,sb=(4,5,18),rock=2.);c=ctx(f);front(c,v,t,-16,-2.1,0);level(c,v,S(t,14.4,15.0),q=44,sx=W-176)
    hx,hz=5.6,FL+1.84;a,b=v(hx,.9,hz),v(hx,.9,0);k=S(t,16.2,16.9)
    if k>0:x=a[0]+74;gline(c,[(x,a[1]),(x,mix(a[1],b[1],k))],YE,12);[path(c,[(x-22,y),(x+22,y)]) or (c.set_line_width(9),rgb(c,YE,1),c.stroke()) for y in(a[1],mix(a[1],b[1],k))]
    label2(c,'STAND IN THE|LOWEST FIELD...',126,W/2,280,t,12.55,14.45,WH);label2(c,'THE BOAT IS|ABOVE YOUR HEAD!',122,W/2,280,t,15.0,18.2,YE);return f,c
# ---------- how: a ring of earth in the marsh, then empty it
def ringm(u,zi,t,gr=0.):
    X,Y=np.meshgrid(np.concatenate([[-400,-200],np.linspace(-75,75,151),[200,400]]),np.concatenate([[-200],np.linspace(-60,90,151),[200,420]]));dx,dy=np.maximum(np.abs(X)-26,0),np.maximum(np.abs(Y-10)-20,0);e=np.where((np.abs(X)<26)&(np.abs(Y-10)<20),-np.minimum(26-np.abs(X),20-np.abs(Y-10)),np.hypot(dx,dy));bk=np.clip(1.35-np.abs(e)/3.4,0,1);Z=-2.6+.25*np.sin(X*.3)*np.sin(Y*.27)*(e>4)+bk*3.7*u
    def col(T):n=len(T)//2;z=(T[:n].mean(1)[:,2]+T[n:].mean(1)[:,2])/2;p=T[:n].mean(1);ins=((np.abs(p[:,0])<23)&(np.abs(p[:,1]-10)<17))[:,None];k=np.clip((z+.2)/.8,0,1)[:,None];q=np.float32((.44,.34,.24))*(1-k)+np.float32((.60,.46,.28))*k;q=np.where(ins,np.float32((.46,.38,.26))*(1-gr)+np.float32((.42,.66,.24))*gr*(1+.10*np.sin(p[:,0:1]*3.)),q);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    A=[sheet_(X,Y,Z,col)]
    def wat(x0,x1,y0,y1,z,cc=(.24,.54,.60)):
        XX,YY=np.meshgrid(np.linspace(x0,x1,30),np.linspace(y0,y1,30));return sheet_(XX,YY,z+.05*np.sin(XX*.7+t*2)+.05*np.sin(YY*.8-t*2.2),cc)
    if u<.72:A.append(wat(-400,400,-200,420,0))
    else:
        for q in((-400,-26,-200,420),(26,400,-200,420),(-26,26,-200,-10),(-26,26,30,420)):A.append(wat(*q,0))
        if zi>-2.55:A.append(wat(-25.5,25.5,-9.5,29.5,zi,(.26,.52,.54)))
    return A
_g=np.random.default_rng(7);REEDS=[]
def reeds():
    m=Mesh();T=[]
    for i in range(9000):
        x,y=(_g.random()-.5)*190,-60+200*_g.random()
        if math.sin(x*.11+1.)*math.sin(y*.13)+.3*math.sin(x*.31)<.15:continue
        if abs(abs(x)-26)<4 and -14<y<34 or abs(abs(y-10)-20)<4 and abs(x)<30:continue
        for k in range(3):a=_g.random()*6.3;h=1.9+1.5*_g.random();T.append([(x-.34*math.sin(a),y+.34*math.cos(a),-.2),(x+.34*math.sin(a),y-.34*math.cos(a),-.2),(x+.7*math.cos(a),y+.7*math.sin(a),h)])
    T=np.float32(T);ins=(np.abs(T[:,:,0].mean(1))<26)&(np.abs(T[:,:,1].mean(1)-10)<20);o=[]
    for s_ in(ins,~ins):q=Mesh();n=int(s_.sum());q.add(T[s_],np.float32((.40,.56,.24))*(.8+.4*_g.random((n,1))),0,nr=np.tile(np.float32((0,-.5,.86)),(n,1)));o.append(q.arr())
    return o
RI,RO=reeds();RB=[rice(-22,22,-6,26,1.0,1.0,1.1,5)]
def HOW(t):
    u=S(t,20.4,23.4);zi=-2.75*S(t,24.3,26.6);gr=S(t,26.2,27.1);a=mix(-104,-74,S(t,18.2,27.3));d=mix(80,62,S(t,18.2,26));v=V3((d*math.cos(math.radians(a)),10+d*math.sin(math.radians(a)),mix(40,33,S(t,18.2,26))),(0,8,-3),1120,1120);A=ringm(u,zi,t,gr)+[RO]
    if u<.5:A.append(RI)
    f=v.draw(join(*A),dict(DAYK,fog=.0062),t,sb=(0,10,80),rock=2.);c=ctx(f)
    if 24.3<t<26.9:                                              # water leaving over the bank
        for k,(x,y) in enumerate(((-26,2),(26,18),(-26,20),(26,0))):
            s_=-1 if x<0 else 1;P_=[v(x+s_*q*5.5-s_*1.5,y,1.5+1.5*math.sin(q*math.pi*.6)-3.0*q*q) for q in np.linspace(0,1,12)];al=S(t,24.3,24.7)*(1-S(t,26.5,26.9));gline(c,[p[:2] for p in P_ if p],(150,220,255),11,al)
    label2(c,"WHY DON'T THEY|FLOOD?",140,W/2,290,t,18.35,19.8,WH);label2(c,'FIRST: STRONG|EARTH BANKS',132,W/2,290,t,20.5,23.95,YE);label2(c,'THEN: WATER|OUT!',156,W/2,300,t,24.3,27.2,CYN);return f,c
# ---------- wheel and pump
def wheel(t,x=4.0,y=1.6,z=-1.05,r=2.25):
    m=Mesh();n=14;a0=-t*1.25
    for s in(-.34,.34):
        ring=[(x+r*.82*math.cos(q),y+s,z+r*.82*math.sin(q)) for q in np.linspace(0,2*math.pi,41)];m.tube(ring,.055,(168,112,66),n=6)
    for i in range(n):a=a0+i*2*math.pi/n;ca,sa=math.cos(a),math.sin(a);m.tube([(x,y,z),(x+r*ca,y,z+r*sa)],.05,(186,130,80),n=5);p=[(x+q*ca,y+w,z+q*sa) for q,w in((r*.62,-.42),(r,-.42),(r,.42),(r*.62,.42))];m.quad(*p,(214,160,100));m.quad(*p[::-1],(200,146,92))
    m.cyl(x,y-.6,z-.07,.01,.01,(0,0,0),n=3);m.tube([(x,y-.75,z),(x,y+.75,z)],.10,(90,60,40),n=8)
    for s in(-.72,.72):m.tube([(x-.5,y+s,FL),(x,y+s,z+.05),(x+.5,y+s,FL)],.07,(110,74,46),n=6)
    return m.arr()
def pumpm(t):
    m=Mesh();m.box(4.9,1.8,FL,1.5,1.3,.25,(120,120,124));m.cyl(4.9,1.8,FL+.25,.42,.75,(40,110,210),n=18);m.cyl(4.9,1.8,FL+1.0,.30,.32,(30,80,160),n=16);m.tube([(4.9,1.35,FL+.45),(5.4,.9,FL+.25),(5.9,.7,FL-.1)],.16,(70,74,82),n=8);m.tube([(4.6,2.0,FL+.7),(3.4,2.1,-.9),(2.0,2.1,1.25),(.0,2.1,1.55),(-1.9,2.1,1.35),(-2.5,2.1,1.05)],.19,(210,214,220),n=10);return m.arr()
def TOOLS(t):
    pu=t>=30.5;u=S(t,27.2,30.4) if not pu else S(t,30.5,32.7);v=V3((mix(5.4,3.9,u),mix(-9.6,-10.6,u),mix(.9,1.3,u)),(1.5,3,-.7),1180,1290) if not pu else V3((mix(4.6,3.2,u),-9.9,mix(1.3,1.1,u)),(1.2,3,-.6),1180,1290);m=Mesh();m0=Mesh()
    wf=watert(t,4.6,60,FL+.42,col=(.34,.56,.50),amp=.02);X=[wf]
    if not pu:pman(m,4.0,1.6,1.24,(230,80,60),ph=t*3.2,face=180,arm=.5);X+=[wheel(t),m.arr()]
    else:pman(m,7.4,2.6,FL,(60,120,200),ph=.2,face=160,arm=.2);X+=[pumpm(t),m.arr()]
    f=v.draw(join(WO,PL,watert(t,-60,-2.3,0),*X),DAYK,t,sb=(2,5,16),rock=2.);c=ctx(f);front(c,v,t,-16,-2.1,0);front(c,v,t,4.6,24,FL+.42,.5);g=np.random.default_rng(3);P_=[]
    if not pu:
        q=[v(3.4-k*5.8,1.6,1.15+.25*math.sin(k*3)-.9*k*k) for k in np.linspace(0,1,12)];gline(c,[p[:2] for p in q if p],(160,224,255),20,.9);tg_=(-2.4,1.6,.1)
    else:
        q=[v(-2.5-1.7*k,2.1,1.0-1.05*k*k) for k in np.linspace(0,1,10)];gline(c,[p[:2] for p in q if p],(170,228,255),40,.95);tg_=(-4.1,2.1,.05)
    for i in range(34):a=g.random(4);k=(t*1.9+a[0])%1;P_.append((tg_[0]+(a[1]-.5)*1.6*k,tg_[1]+(a[2]-.5)*1.4*k,.1+1.2*k*(1-k)*2*a[3],.10+.16*k,.75*(1-k)))
    puffs(c,v,P_,(236,248,255),t);label2(c,'FIRST: BIG|WATER WHEELS',140,W/2,290,t,27.5,30.4,YE);label2(c,'TODAY:|PUMPS',180,W/2,310,t,30.7,32.7,CYN);return f,c
# ---------- the bank breaks
def BREAK(t):
    gp_=S(t,33.0,34.4);zw=mix(FL-.1,-.25,S(t,33.6,37.4));v=V3((mix(12,9.5,S(t,32.7,36)),mix(-9,-13,S(t,32.7,37.5)),mix(4.4,6.2,S(t,32.7,37.5))),(1.5,8.5,-1.2),1150,1210);A=[world(1.,gp_),watert(t,-60,-2.3,0),RCF]
    m=Mesh();g=np.random.default_rng(3)
    for i in range(9):
        y=3.5+i*6.4
        if not 5<y<13.5:palmt(m,0,y,.85,7,30+i)
    A.append(m.arr())
    if gp_>.3:
        X,Y=np.meshgrid(np.linspace(-3.2,9,26),np.linspace(6.9,11.1,12));Z=np.interp(X,[-3.2,0,3,5.5,9],[0,-.25,-1.0,min(-1.7,zw+.4),max(FL+.1,zw)])+.10*np.sin(X*3-t*9+Y*2);A.append(sheet_(X,Y,Z,(.62,.80,.88)))
    if zw>FL:A.append(watert(t,2.2,60,zw,col=(.36,.56,.56),amp=.05))
    f=v.draw(join(*A),DAYK,t,sb=(3,9,22),rock=2.);c=ctx(f);front(c,v,t,-16,-2.1,0)
    if zw>FL:front(c,v,t,2.2,40,zw,.6)
    if t>33.3:
        k=S(t,33.3,33.9)*(1-.55*S(t,36.6,38.4));P_=[]
        for i in range(90):a=g.random(4);q=(t*1.3+a[0])%1;P_.append((1.5+q*9,9+(a[1]-.5)*(3.2+5*q),max(zw,FL)+.3+1.5*(1-q)*a[3],.35+.9*q*a[2],.62*(1-q)*k))
        puffs(c,v,P_,(240,248,255),t)
    label2(c,'IF THE BANK|BREAKS?',150,W/2,290,t,32.9,34.3,WH);label2(c,'THE FIELD|DROWNS!',170,W/2,300,t,34.5,36.7,RE);label2(c,'A FIGHT WITH|WATER, EVERY YEAR',116,W/2,280,t,36.9,39.55,CYN);return f,c
def FAME(t):
    cam=zc(t,(39.55,76.44,9.46,2300,28,-4),(45.3,76.44,9.49,1500,24,3));f=paint(cam,[BA,K10,K13],al=[1,1,1],fog=.3);c=ctx(f);k=S(t,40.2,41.2);x,y,_=cam(76.44,9.47)
    for j in range(3):r=(t*.35+j/3)%1;c.new_path();c.arc(x,y,80+520*r,0,7);c.set_line_width(9);rgb(c,YE,k*(1-r)*.9);c.stroke()
    tgm(c,cam,'KUTTANAD',(76.44,9.47),t,39.7,45.3,YE,72,190);label2(c,'A RARE WAY|OF FARMING',140,W/2,290,t,39.75,41.4,GR);label2(c,'UN FOOD AGENCY (FAO):|WORLD FARM HERITAGE',96,W/2,275,t,41.6,45.3,YE);return f,c
def END(t):
    k=S(t,46.9,47.9);u=S(t,45.3,53);v=V3((mix(14,8.5,u),mix(-13,-17,u),mix(3.0,2.6,u)),(mix(4.5,2.6,u),5,mix(-1.4,-.8,u)),1200,1320)
    if t<46.85:f=v.draw(join(WO,watert(t,-60,60,-.02,col=(.28,.50,.50)),),DAYK,t,sb=(4,8,26),rock=2.);c=ctx(f);front(c,v,t,-16,40,-.02,.55,bed=None)
    else:
        rc=RGF[:];
        if k<1:z=rc[0].copy();z[:,:,2]=FL+(z[:,:,2]-FL)*max(.05,k);rc=[z,*rc[1:]]
        f=v.draw(base(t,rc=rc,boat=(-5.8,9+(t-47)*.3,86),can=(-4.4,2.4+(t-47)*.25,86),extra=(farmers(t,((6.6,1.6,150,.5),(9.5,4.5,20,.7),(12.5,8,60,.5))),)),dict(DAYK,sunc=(1.16,.96,.66),hor=(.96,.90,.76)),t,sb=(4,8,26),rock=2.);c=ctx(f);front(c,v,t,-16,-2.1,0)
    label2(c,'ONCE A|MARSH...',160,W/2,300,t,45.5,46.8,WH);label2(c,'TODAY: RICE!',160,W/2,280,t,47.0,48.8,YE);label2(c,'SEEN A FIELD|LIKE THIS?',146,W/2,290,t,48.95,99,CYN);return f,c
CUT=[6.42,12.35,18.2,27.15,30.5,32.68,39.55,45.3]
SCN=[HOOK,MAPK,CLOSE,HOW,TOOLS,TOOLS,BREAK,FAME,END]
