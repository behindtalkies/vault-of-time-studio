import size;size.tall(53.3)
from sea3d import *
from g3d import *
M=KIT+'data/s19maps/';M2=KIT+'data/s22maps/';QM={q['n']:q for d in(M,M2) for q in json.load(open(d+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));KL=(93.835,24.485)
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def kk(t,*K):
    for (a,*p),(b,*q) in zip(K,K[1:]):
        if t<=b:u=S(t,a,b);return [mix(x,y,u) for x,y in zip(p,q)]
    return list(K[-1][1:])
def zl_(d,n,fe=60,g=.60,sa=1.55):
    q=QM[n];N=256*2**q['z'];i=cv2.imread(d+n+'.png').astype(np.float32);i=255*(i/255)**g;l=i.mean(2,keepdims=True);return Lay((l+(i-l)*sa).clip(0,255).astype(np.uint8),q['x0']/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*q['y0']/N)))),N/360,fe)
L10,L13=zl_(M,'l10'),zl_(M,'l13');match(L10,BA,None,1.30,60);match(L13,L10,None,1.12,60)
DAYK=dict(DAY,sun=(-.42,-.55,.60),sunc=(1.06,.96,.80),amb=(.48,.54,.60),top=(.20,.50,.84),hor=(.82,.90,.96),fog=.0045)
BED,TOP_,BOT=-4.3,.42,-1.72                                      # lake bed, mat top, mat bottom (water surface = 0 in the wet season)
def sheet_(X,Y,Z,col):
    P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m=Mesh();m.add(T,col(T) if callable(col) else col,0);return m.arr()
def grass(x0,x1,y0,y1,dx,dy,h,sd,w=.05,k=4):
    g=np.random.default_rng(sd);X,Y=np.meshgrid(np.arange(x0,x1,dx),np.arange(y0,y1,dy));X=(X+.25*dx*g.normal(size=X.shape)).ravel();Y=(Y+.25*dy*g.normal(size=Y.shape)).ravel();n=len(X);T=[];C_=[];hv=h*(.55+.45*(.5+.5*np.sin(X*.5+1.3*np.sin(Y*.4))))
    for i in range(k):
        a=g.random(n)*6.3;l=hv*(.6+.6*g.random(n));r=.30*l;z=np.full(n,TOP_-.05);b1=np.stack([X-np.sin(a)*w,Y+np.cos(a)*w,z],1);b2=np.stack([X+np.sin(a)*w,Y-np.cos(a)*w,z],1);tp=np.stack([X+r*np.cos(a),Y+r*np.sin(a),z+l],1);T.append(np.stack([b1,b2,tp],1));q=g.random((n,1));C_.append(np.float32((.36,.62,.22))*(1-q*.55)+np.float32((.78,.74,.36))*q*.55)
    T=np.concatenate(T).astype(np.float32);nr=np.tile(np.float32((-.2,-.4,.9)),(len(T),1));nr/=np.linalg.norm(nr[0]);m=Mesh();m.add(T,np.concatenate(C_).clip(0,1).astype(np.float32)*(.85+.3*g.random((len(T),1))).astype(np.float32),0,nr=nr);return m.arr()
EX=-5.2                                                          # left edge of the floating mat
def matm():
    xs=np.concatenate([np.linspace(EX,24,110),np.linspace(25,90,20)]);ys=np.concatenate([np.linspace(0,30,60),np.linspace(32,120,24)]);X,Y=np.meshgrid(xs,ys);X=np.where(X==EX,EX+.5*np.sin(Y*.9)+.3*np.sin(Y*2.3),X);Z=TOP_+.09*np.sin(X*1.1+Y*.7)+.06*np.sin(X*2.3-Y*1.3)
    def col(T):n=len(T)//2;p=T[:n].mean(1);k=(.5+.5*np.sin(p[:,0]*.9+np.sin(p[:,1]*.7)))[:,None];q=np.float32((.34,.44,.18))*(1-k)+np.float32((.50,.54,.24))*k;return np.concatenate([q,q])
    A=sheet_(X,Y,Z,col);m=Mesh();x=xs;zt=TOP_+.09*np.sin(x*1.1)+.06*np.sin(x*2.3);zb=BOT+.16*np.sin(x*1.7)+.10*np.sin(x*4.1)
    for i in range(len(x)-1):
        for a,b,cc in((0,.16,(96,80,44)),(.16,.45,(78,56,34)),(.45,.75,(62,44,30)),(.75,1,(50,36,26))):f=lambda j,u:zt[j]+(zb[j]-zt[j])*u;m.quad((x[i],0,f(i,b)),(x[i+1],0,f(i+1,b)),(x[i+1],0,f(i+1,a)),(x[i],0,f(i,a)),cc,5)
    yy=ys[:40]
    for a,b in zip(yy,yy[1:]):xa,xb=EX+.5*math.sin(a*.9)+.3*math.sin(a*2.3),EX+.5*math.sin(b*.9)+.3*math.sin(b*2.3);m.quad((xb,b,BOT),(xa,a,BOT),(xa,a,TOP_),(xb,b,TOP_),(72,54,34))
    return join(A,m.arr())
MAT=matm();GR_=join(grass(EX+.5,15,.15,16,.34,.36,1.15,1),grass(-4.5,40,16,60,.9,1.0,1.5,2,.10,3),grass(15,40,.2,16,.6,.6,1.3,3,.07,3))
def bedm():
    m=Mesh();X,Y=np.meshgrid(np.linspace(-90,90,60),np.linspace(0,140,30));A=sheet_(X,Y,BED+.18*np.sin(X*.7+Y*.5),(.40,.33,.24));xs=np.linspace(-60,60,121);z=BED+.18*np.sin(xs*.7)
    for i in range(120):
        for a,b,cc in((0,.5,(104,82,58)),(.5,1.6,(86,68,54)),(1.6,60,(68,56,52))):m.quad((xs[i],0,z[i]-b),(xs[i+1],0,z[i+1]-b),(xs[i+1],0,z[i+1]-a),(xs[i],0,z[i]-a),cc,5)
    g=np.random.default_rng(3);X,Y=np.meshgrid(np.linspace(-420,420,90),np.linspace(150,420,14));Z=np.clip((Y-150)/120,0,1)*(26+16*np.sin(X*.017+1)+9*np.sin(X*.041+Y*.02)+4*np.sin(X*.11));H2=sheet_(X,Y,Z-4,lambda T:np.tile(np.float32((.30,.48,.36)),(len(T),1)));return join(A,m.arr(),H2)
BD=bedm()
def waterm(t,z):
    X,Y=np.meshgrid(np.linspace(-95,EX+.9,40),np.concatenate([np.linspace(0,30,36),np.linspace(32,148,20)]));Z=z+.035*np.sin(X*1.7+t*2.1+Y*.7)+.035*np.sin(Y*2.1-t*2.6+X*.4);return sheet_(X,Y,Z,lambda T:np.tile(np.float32((.24,.52,.68)),(len(T),1)))
def deer(t=0,walk=0.,graze=0.,stag=True,q=1.):
    m=Mesh();C0=(150,96,52);C1=(122,76,42);w=lambda k:math.sin(t*5+k)*.22*walk
    m.ball(0,0,1.02,.62,.25,.29,C0,n=12,m=8);m.ball(.42,0,1.08,.30,.24,.28,C0,n=10,m=7);m.ball(-.42,0,1.06,.30,.25,.28,C0,n=10,m=7)
    for x,y,k in((.45,.13,0),(.45,-.13,math.pi),(-.46,.14,math.pi),(-.46,-.14,0)):s=w(k);m.tube([(x,y,.92),(x+s*.5+(.04 if x>0 else -.07),y,.50),(x+s,y,.03)],[.085,.05,.04],C1,n=6)
    a=mix(.95,-.55,graze);nx,nz=.62+.52*math.cos(a),1.20+.62*math.sin(a);m.tube([(.52,0,1.14),(.62+.26*math.cos(a),0,1.20+.34*math.sin(a)),(nx,0,nz)],[.17,.12,.10],C0,n=8);hx,hz=nx+.13,nz+mix(.03,-.10,graze);m.ball(hx,0,hz,.19,.10,.11,C0,n=9,m=6,rot=0);m.ball(hx+.17,0,hz-.05,.10,.062,.065,(70,48,36),n=8,m=5)
    for s in(-1,1):m.tube([(nx-.02,.07*s,nz+.08),(nx-.10,.20*s,nz+.15)],[.05,.02],C1,n=5)
    if stag:
        for s in(-1,1):
            m.tube([(nx,.05*s,nz+.10),(nx-.22,.20*s,nz+.34),(nx-.26,.34*s,nz+.62),(nx-.08,.38*s,nz+.84),(nx+.10,.32*s,nz+.92)],[.034,.030,.026,.02,.012],(206,176,128),n=5);m.tube([(nx,.05*s,nz+.10),(nx+.24,.10*s,nz+.12),(nx+.42,.12*s,nz+.30)],[.032,.024,.010],(206,176,128),n=5)
    m.tube([(-.68,0,1.12),(-.78,0,.94)],[.05,.02],(230,214,190),n=5);return moved(m.arr(),0,0,0,0,q)
def herd(t,L_,dz=0.):return [moved(deer(t+i,w,g_,st,q),x,y,TOP_+dz,r) for i,(x,y,r,w,g_,st,q) in enumerate(L_)]
def up(A,dz):return [A[0]+np.float32((0,0,dz)),*A[1:]] if dz else A
def front(c,v,t,z,dz=0.,al=.50):                                 # water on the cut face, below and beside the mat
    xs=np.linspace(-40,40,321);zl=z+.04*np.sin(xs*1.6+t*2.4);zb=BOT+.16*np.sin(xs*1.7)+.10*np.sin(xs*4.1)+dz;bd=BED+.18*np.sin(xs*.7);zt=np.where(xs<EX+.1,zl,np.minimum(zl,zb));P=[v(x,0,max(a,b)) for x,a,b in zip(xs,zt,bd)];Q=[v(x,0,b) for x,b in zip(xs,bd)];P,Q=[p[:2] for p in P if p],[p[:2] for p in Q if p];path(c,P+Q[::-1]);c.close_path();p0,p1=v(0,0,z),v(0,0,BED);g=C.LinearGradient(0,p0[1],0,p1[1]);g.add_color_stop_rgba(0,.16,.58,.84,al);g.add_color_stop_rgba(1,.04,.26,.52,al+.18);c.set_source(g);c.fill();W_=[v(x,0,a)[:2] for x,a in zip(xs,zl) if x<EX+.1];gline(c,W_,(214,242,255),6,.95)
def roots(c,v,t,dz,al=1.,glow_=0.):
    g=np.random.default_rng(5)
    for i in range(110):
        x=EX+.4+g.random()*24;z0=BOT+.16*math.sin(x*1.7)+.10*math.sin(x*4.1)+dz+.05;l=.35+.75*g.random();zz=max(BED-.25,z0-l);k=.12*math.sin(t*1.3+i);P_=[v(x+k*u*(1 if zz>BED else .2)+.05*math.sin(u*6+i),-.02,mix(z0,zz,u)) for u in np.linspace(0,1,6)];path(c,[p[:2] for p in P_]);c.set_line_width(max(1.5,.035*v.f/P_[0][2]));rgb(c,(120,84,46),al);c.stroke()
        if glow_>0 and zz<BED+.25:q=(t*.8+i*.37)%1;p=v(x,-.03,mix(zz,TOP_+dz-.3,q));r=C.RadialGradient(p[0],p[1],1,p[0],p[1],17);r.add_color_stop_rgba(0,1,.95,.4,glow_*math.sin(q*3.14));r.add_color_stop_rgba(1,.6,1,.2,0);c.set_source(r);c.new_path();c.arc(p[0],p[1],17,0,7);c.fill()
def fish(c,v,t,zlo,zhi,n=9):
    if zhi-zlo<.5:return
    g=np.random.default_rng(8)
    for i in range(n):
        a=g.random(5);d=1 if a[0]<.5 else -1;x=((a[1]*34+d*t*(.5+.6*a[2]))%34)-17;z=mix(zlo+.25,zhi-.3,a[3]);p=v(x,-.02,z);q=(.16+.13*a[4])*v.f/p[2];c.save();c.translate(p[0],p[1]);c.scale(d*q,q);c.new_path();c.move_to(1,0);c.curve_to(.5,-.5,-.4,-.45,-.8,0);c.curve_to(-.4,.45,.5,.5,1,0);rgb(c,((236,160,70),(190,206,214),(240,210,120))[i%3],.92);c.fill();w=.12*math.sin(t*9+i);path(c,[(-.7,0),(-1.25,-.38+w),(-1.25,.38+w)]);c.close_path();c.fill();c.new_path();c.arc(.55,-.08,.07,0,7);rgb(c,(10,20,30),1);c.fill();c.restore()
def scene(t,cam,z=0.,dz=None,deers=(),extra=(),L_=DAYK,fi=True,gl=0.):
    dz=z if dz is None else dz;dz=max(dz,BED-BOT+.12);b=.035*math.sin(t*1.5) if z>BED-BOT+.3 else 0;dz+=b;v=V3(cam[:3],cam[3:6],cam[6] if len(cam)>6 else 1180,cam[7] if len(cam)>7 else 1230);f=v.draw(join(BD,up(MAT,dz),up(GR_,dz),waterm(t,z),*herd(t,deers,dz),*[up(e,dz) for e in extra]),L_,t,sb=(2,5,20),rock=2.);c=ctx(f);front(c,v,t,z,dz);roots(c,v,t,dz,1,gl);fi and fish(c,v,t,BED,min(z,BOT+dz)-.1);return f,c,v,dz
DE=((2.2,3.6,20,0,0.,True,1.),(5.4,6.5,200,0,1.,False,.88),(-1.6,9,160,0,1.,False,.85),(8.5,12,30,0,0,True,1.))
def HOOK(t):
    u=S(t,1.2,2.9);f,c,v,_=scene(t,(mix(3.0,-1.9,u),mix(-3.2,-12.5,u),mix(2.1,1.0,u),mix(2.6,-1.9,u),4,mix(1.5,-.5,u),1180,mix(1230,1230,u)),deers=DE);label2(c,'NO LAND UNDER|THIS GRASS!',130,W/2,265,t,.05,2.5,YE);label2(c,'IT IS|FLOATING!',180,W/2,300,t,2.6,4.95,CYN);return f,c
def tgm(c,cam,s,p,t,a,b,col=YE,q=62,h=130,dx=0):tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
def MAPM(t):
    cam=zc(t,(4.95,84,23,34,8,0),(6.5,93.8,24.6,210,16,0),(7.9,93.83,24.50,2300,24,0),(10.2,93.835,24.487,2900,26,3));f=paint(cam,[BA,L10,L13],al=[1,1,1],fog=.3);c=ctx(f);k=1-S(t,6.9,7.5)
    if k>0:area(c,cam,B['INDIA'],YL,.06*k,6,.9*k);u=S(t,5.3,5.9)*k;area(c,cam,B['MANIPUR'],GR,.40*u,7,u)
    label2(c,'MANIPUR',190,W/2,290,t,5.25,7.0,GR);tgm(c,cam,'KEIBUL LAMJAO',KL,t,6.6,10.2,YE,66,230);label2(c,"WORLD'S ONLY|FLOATING NATIONAL PARK",100,W/2,275,t,7.45,10.2,CYN);return f,c
def side(c,v,z,s,t,a,b,col,y=None):                              # label with a line to the layer
    k=pop(t,a)*(1-S(t,b-.2,b))
    if k<.03:return
    p=v(6.2,-.05,z);su,w,h=text(s,66,WH,XB)[:3];X,Y=W*.60,p[1]+(y or 0);c.save();c.translate(X,Y);c.scale(k,k);rr_(c,-w/2-24,-48,w+48,96,26);rgb(c,(14,22,38),.86);c.fill_preserve();c.set_line_width(5);rgb(c,col,1);c.stroke();c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
def CUTS(t):
    f,c,v,_=scene(t,kk(t,(10.15,1.0,-12.5,1.0,1.0,4,-.5),(12.3,1.6,-9.8,.3,1.6,4,-.95),(17.85,2.2,-9.2,.2,2.2,4,-1.0)),deers=DE);label2(c,"LET'S CUT|IT OPEN",160,W/2,290,t,10.35,12.35,WH);label2(c,'3 LAYERS',190,W/2,270,t,12.5,17.85,YE);side(c,v,TOP_+.62,'GRASS',t,12.55,17.85,GR);side(c,v,-.70,'ROOT MAT',t,13.6,17.85,HOT);side(c,v,-3.2,'LAKE WATER',t,16.5,17.85,CYN);return f,c
def FIFTH(t):
    f,c,v,d=scene(t,kk(t,(17.85,2.2,-9.2,.2,2.2,4,-1.0),(25.45,.6,-9.0,.2,.6,4,-1.0)),deers=DE);label2(c,'THIS IS|PHUMDI',180,W/2,300,t,18.0,19.85,YE);label2(c,'ONLY 1/5|ABOVE WATER',150,W/2,290,t,20.0,23.1,GR);label2(c,'4/5 HIDDEN|BELOW',160,W/2,290,t,23.3,25.45,CYN)
    x=-2.3;a,m_,b=v(x,-.05,TOP_+d),v(x,-.05,0),v(x,-.05,BOT+d)
    for p,q,t0,col,s in((m_,a,20.3,GR,'1/5'),(m_,b,23.35,CYN,'4/5')):
        k=S(t,t0,t0+.6)
        if k>0:y=mix(p[1],q[1],k);gline(c,[(a[0],p[1]),(a[0],y)],col,22);[path(c,[(a[0]-30,w),(a[0]+30,w)]) or (c.set_line_width(10),rgb(c,col,1),c.stroke()) for w in(p[1],y)];glow(c,s,92,a[0]+122,(p[1]+q[1])/2,t,t0+.2,25.4,col,0)
    k=S(t,20.1,20.7);P_=[v(q,-.05,0)[:2] for q in(-9,11)];c.save();c.set_dash([26,16],0);path(c,[P_[0],(mix(P_[0][0],P_[1][0],k),P_[1][1])]);c.set_line_width(7);rgb(c,WH,.9);c.stroke();c.restore();return f,c
def DEER(t):
    u=S(t,25.45,32.2);x=-.6+(t-25.45)*.42;D_=((x,2.6,0,1.,0.,True,1.),(x-2.2,4.2,8,1,0,False,.86),(5.2,6.5,200,0,1.,False,.88),(7.5,10,30,0,0,True,1.));f,c,v,_=scene(t,(mix(.4,2.4,u),mix(-5.0,-4.0,u),mix(1.9,1.75,u),mix(.5,2.3,u),2.6,mix(1.15,1.45,u),1180,1180),deers=D_,fi=False);label2(c,'STRONG ENOUGH|FOR DEER',140,W/2,280,t,25.65,28.35,WH);label2(c,'THE SANGAI',170,W/2,270,t,28.5,29.65,YE);label2(c,'WILD ONLY|HERE!',180,W/2,300,t,29.75,32.2,RE);return f,c
def rainv(c,v,t,k):
    g=np.random.default_rng(4)
    for i in range(420):
        a=g.random(4);q=(t*(1.5+.7*a[2])+a[3])%1;p=(a[0]*(W+300)-150-60*q,q*(H*.66)+(-40));path(c,[p,(p[0]-9,p[1]+46+30*a[2])]);c.set_line_width(2.4+1.6*a[2]);rgb(c,(206,232,255),.50*k);c.stroke()
DRYK=dict(DAYK,sunc=(1.16,1.0,.72),hor=(.95,.90,.78),top=(.36,.58,.82));WETK=dict(DAYK,sunc=(.72,.74,.80),hor=(.70,.76,.82),top=(.36,.46,.58))
def SEAS(t):
    dr=S(t,32.5,35.3);wt=S(t,39.5,41.6);z=-2.9*dr*(1-wt);L_=mixL(mixL(DAYK,DRYK,dr),WETK,S(t,39.1,39.8));f,c,v,d=scene(t,kk(t,(32.2,1.2,-10.2,.3,1.2,4,-1.1),(36.4,1.6,-9.6,-.6,1.6,4,-1.9),(41.95,-1.2,-11.4,.2,-1.2,4,-1.1)),z=z,deers=DE[:3],L_=L_,gl=S(t,36.6,37.3)*(1-S(t,39,39.4)));rk=S(t,39.2,39.8)
    if rk>0:rainv(c,v,t,rk)
    label2(c,'DRY SEASON:|WATER DROPS',140,W/2,280,t,32.5,34.6,HOT);label2(c,'THE MAT SITS|ON THE BED',140,W/2,280,t,34.75,36.55,YE);label2(c,'ROOTS FEED|FROM THE SOIL',136,W/2,280,t,36.7,39.1,GR);label2(c,'RAIN COMES...|IT FLOATS!',146,W/2,285,t,39.35,41.95,CYN);return f,c
def BREA(t):
    w=.5-.5*math.cos((t-41.95)/2.95*2*math.pi);z=-2.9*w;f,c,v,d=scene(t,kk(t,(41.95,-1.2,-11.4,.2,-1.2,4,-1.1),(47.95,-1.6,-12.6,.6,-1.6,4,-1.1)),z=z,deers=DE[:3]);label2(c,'DOWN...|AND UP',180,W/2,300,t,42.1,46.35,WH);label2(c,'LIKE|BREATHING!',180,W/2,300,t,46.45,47.95,YE);dn=math.sin((t-41.95)/2.95*2*math.pi)>0
    for x in(8.2,):
        p=v(0,-.05,TOP_+2.9);
        for j in range(3):q=(t*1.4+j/3)%1;s=1 if dn else -1;c.save();c.translate(W-130,p[1]+s*(q*150-75));c.scale(1,s);path(c,[(-34,-16),(0,16),(34,-16)]);c.set_line_width(17);rgb(c,HOT if dn else CYN,math.sin(q*math.pi));c.stroke();c.restore()
    return f,c
def pman(t):
    m=Mesh();s=math.sin(t*4.6)*.26;SK=(176,122,88)
    for k in(-1,1):m.tube([(0,.09*k,.86),(s*k*.5,.09*k,.45),(s*k,.10*k,.03)],.085,(50,60,90),n=6);m.tube([(0,.22*k,1.36),(-s*k*.5,.30*k,1.06),(-s*k*.9+.06,.28*k,.84)],.055,SK,n=6)
    m.cyl(0,0,.80,.17,.62,(236,92,50),n=10,r2=.21);m.box(-.20,0,.95,.18,.30,.42,(40,110,120));m.cyl(0,0,1.40,.065,.12,SK,n=6);m.ball(0,0,1.62,.135,.135,.165,(182,128,92),n=10,m=7);m.ball(-.02,0,1.69,.15,.15,.13,(30,24,22),n=10,m=6);return m.arr()
def END(t):
    x=-2.4+(t-47.95)*.62;f,c,v,d=scene(t,kk(t,(47.95,.2,-8.2,1.6,.4,2,-.1),(53.3,1.6,-10.6,1.4,1.4,2,-.6)),deers=(DE[1],DE[3]),extra=(moved(pman(t),x,1.7,TOP_),));label2(c,'WOULD YOU|WALK HERE?',160,W/2,295,t,48.15,99,YE);return f,c
CUT=[4.95,10.15,17.85,25.45,32.2,47.95]
SCN=[HOOK,MAPM,CUTS,FIFTH,DEER,lambda t:SEAS(t) if t<41.95 else BREA(t),END]
