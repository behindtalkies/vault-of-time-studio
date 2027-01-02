import size;size.tall(57.9)
from zk import *
from beasts import *
YL=YE;RE=(255,70,60);KP=(91.45,25.30);DL=dict(DAY,sun=(-.5,-.5,.62),sunc=(1.05,.97,.82),amb=(.50,.56,.60),top=(.26,.50,.80),hor=(.86,.92,.94),fog=.0024)
# ---------- the hill. metres-ish; cut off at y=0 so the inside can show
def hz(x,y):x,y=np.asarray(x,np.float32),np.asarray(y,np.float32);return 15*np.exp(-(x/30)**2-((y-14)/26)**2)+5*np.exp(-((x+34)/16)**2-((y-22)/18)**2)+7*np.exp(-((x-36)/20)**2-((y-30)/20)**2)+.5*np.sin(x*.5+y*.3)+.35*np.sin(y*.7-x*.2)
def hill():
    X,Y=np.meshgrid(np.linspace(-110,110,240),np.concatenate([np.linspace(-85,-27,30),np.linspace(-26,60,130),np.linspace(62,190,40)]));Z=hz(X,Y)+np.clip((Y-70)/70,0,1)*(14+10*np.sin(X*.05+1)+6*np.sin(X*.12))
    def col(T):n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;k=(.9+.14*np.sin(p[:,0]*1.9+2*np.sin(p[:,1]*.8)))[:,None];q=np.float32((.32,.54,.24))*k;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    m=Mesh();g=np.random.default_rng(3)
    for i in range(120):
        x,y=g.uniform(-58,58),g.uniform(-14,48)
        if abs(x-2)<5 and y<2:continue
        o=Mesh();tree(o,0,0,.62+.45*g.random(),i,(int(50+30*g.random()),int(108+36*g.random()),44));a=moved(o.arr(),x,y,float(hz(x,y))-.2);m.v.append(a[0]);m.n.append(a[1]);m.c.append(a[2]);m.m.append(a[3]);m.u.append(a[4])
    return join(sheet_(X,Y,Z,col),m.arr())
HI=hill()
def mouth(m,x=2.,y=-7.5,q=1.):                              # small dark opening with rocks around it
    z=float(hz(x,y));a=np.linspace(0,math.pi,15);m.add([[(x,y-1.0*q,z+.7*q),(x+1.25*q*math.cos(p),y-1.0*q,z+1.5*q*math.sin(p)-.1),(x+1.25*q*math.cos(r),y-1.0*q,z+1.5*q*math.sin(r)-.1)] for p,r in zip(a,a[1:])],(8,8,12));m.add([[(x,y-1.0*q,z+.7*q),(x-1.25*q,y-1.0*q,z-.1),(x+1.25*q,y-1.0*q,z-.1)]],(8,8,12))
    g=np.random.default_rng(4)
    for p in np.linspace(-.1,math.pi+.1,13):r=(.42+.25*g.random())*q;m.ball(x+1.55*q*math.cos(p),y-.75*q,z+1.75*q*math.sin(p),r*1.2,r,r,((168,140,104),(150,124,94),(184,156,118))[int(g.integers(3))],n=8,m=6,j=.35,seed=int(p*50)+20)
    return m
MO=mouth(Mesh()).arr()
# ---------- the maze: paths along two sets of cracks
def maze(seed=6):
    g=np.random.default_rng(seed);nx,ny=13,9;P={(i,j):((i-6)*4.6+.9*g.normal()+j*.35,(j-1.2)*4.6+.8*g.normal()) for i in range(nx) for j in range(ny)};E=[];seen={(6,0)};st=[(6,0)]
    while st:
        u=st[-1];N=[(u[0]+a,u[1]+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if (u[0]+a,u[1]+b) in P and (u[0]+a,u[1]+b) not in seen]
        if not N:st.pop();continue
        w=N[int(g.integers(len(N)))];seen.add(w);E.append((u,w));st.append(w)
    for k in P:
        for d in((1,0),(0,1)):
            w=(k[0]+d[0],k[1]+d[1])
            if w in P and g.random()<.38 and (k,w) not in E and (w,k) not in E:E.append((k,w))
    o=[]
    for a,b in E:
        p,q=P[a],P[b];n=9;L_=[]
        for i in range(n):u=i/(n-1);s=math.sin(u*math.pi);L_.append((mix(p[0],q[0],u)+.35*s*math.sin(u*9+a[0]),mix(p[1],q[1],u)+.35*s*math.cos(u*8+b[1])))
        o.append(L_)
    return o
MZ_=maze();MD=[min(abs(p[0])+abs(p[1]+6) for p in L_) for L_ in MZ_];ORD=np.argsort(MD)
def mzz(x,y):return 2.6+.9*math.sin(x*.17)+.6*math.sin(y*.3)
def tubes(k=1.,r=.62,col=(255,196,70)):
    m=Mesh();n=int(len(MZ_)*k)
    for i in ORD[:n]:m.tube([(x*.78-1.5,y*.80-.5,mzz(x,y)) for x,y in MZ_[i]],r,col,n=7,mat=3)
    return m.arr() if n else None
TB=tubes()
def xray(v,t,base_,extra,al,tint=(30,22,16)):               # see the maze through the hill
    f=v.draw(base_,DL,t,sb=(0,10,60),rock=1.)
    if al<=.01 or extra is None:return f
    g=v.draw(extra,dict(DL,top=(.05,.06,.09),hor=(.05,.06,.09),fog=0,amb=(.75,.75,.75)),t,sb=(0,0,40),rock=1.);d=(v.D<1e8)[...,None] if False else (g[...,:3].astype(np.float32).max(2)>70)[...,None].astype(np.float32);d=cv2.GaussianBlur(d,(0,0),1.)[...,None];gl=cv2.GaussianBlur((g[...,:3].astype(np.float32)*d),(0,0),22)
    a=f[...,:3].astype(np.float32);yy=np.clip((np.arange(H)[:,None,None]-620)/160,0,1);a=a*(1-.52*al*yy)+np.float32(tint)*.30*al*yy;f[...,:3]=(a*(1-d*al*.95)+g[...,:3]*d*al*.95+gl*.75*al).clip(0,255);return f
def HOOK(t):
    u=S(t,0,CUT[0]);a=mix(-98,-74,u);d=mix(66,56,u);v=V3((d*math.cos(math.radians(a)),8+d*math.sin(math.radians(a)),mix(17,34,u)),(0,9,4),1180,1120);k=S(t,1.1,1.9);f=xray(v,t,join(HI,MO),tubes(S(t,1.1,3.6)),k);c=ctx(f);L2(c,'INSIDE THIS|HILL...',t,.05,1.3,WH);L2(c,'A 24 KM|MAZE!',t,1.38,CUT[0],YE);lay(c,'Simple drawing, not the real plan',38,W/2,H-150,t,1.5,CUT[0],0,.85);return f,c
def MAPK(t):
    a,b=CUT[0],CUT[1];cam=zc(t,(a,82,21.5,34,8,0),(6.7,91.0,25.0,190,16,0),(b,91.3,25.3,230,18,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,5,.55);u=S(t,a+.5,a+1.2);area(c,cam,B['MEGHALAYA'],GR,.26*u,7,u);tgm(c,cam,'KREM PURI',KP,t,6.2,b,YE,64,150);hl(c,'MEGHALAYA',170,t,a+.1,7.1,GR,y=250);L2(c,"WORLD'S LONGEST|SANDSTONE CAVE!",t,7.2,b,YE);return f,c
# ---------- inside: a tunnel seen from a walking camera
CAVE=dict(DAY,sun=(.1,-1,.35),sunc=(.55,.44,.30),amb=(.62,.52,.42),top=(.01,.01,.02),hor=(.012,.010,.014),fog=.068)
def cpath(y):return 1.5*math.sin(y*.16)+.9*math.sin(y*.07+1)
def tunnel(y0=-4,y1=64,seed=3,w=1.55,h=2.5,side_=True):
    g=np.random.default_rng(seed);n=22;ys=np.arange(y0,y1,.55);N_=cv2.GaussianBlur(g.normal(size=(len(ys)+20,n+8)).astype(np.float32),(0,0),1.3);N_/=np.abs(N_).max();R_=[]
    for i,y in enumerate(ys):
        cx=cpath(y);r=[]
        for j in range(n):
            a=j/n*2*math.pi;X=math.cos(a);Z=math.sin(a);q=1+.34*N_[i,j%n]+.07*math.sin(Z*9);px=w*np.sign(X)*abs(X)**.7*q;pz=h/2*np.sign(Z)*abs(Z)**.75*q;r.append((cx+px,y,h/2+max(pz,-h/2+.02*q)))
        R_.append(r)
    R_=np.float32(R_);m=Mesh()
    for i in range(len(R_)-1):
        j=np.arange(n);k=(j+1)%n;A_,B_=R_[i],R_[i+1];T=np.concatenate([np.stack([A_[j],B_[j],B_[k]],1),np.stack([A_[j],B_[k],A_[k]],1)]);z=T.mean(1)[:,2];b_=.5+.5*np.sin(z*8+T.mean(1)[:,1]*.25);q=np.float32((.80,.56,.34))[None]*(1-b_[:,None]*.34)+np.float32((.44,.26,.14))[None]*b_[:,None]*.34;m.add(T,q.astype(np.float32),0)
    for i in range(70):y=g.uniform(y0,y1);s=g.choice((-1,1));r=.07+.2*g.random()**2;m.ball(cpath(y)+s*(w*.55+.5*g.random()),y,.05,r*1.3,r,r*.8,(176,134,92),n=7,m=5,j=.35,seed=i)
    return m.arr()
TU=tunnel()
def caver(m,x,y,z,col,face=90,ph=0.,q=1.):pman(m,x,y,z,col,leg=(54,58,70),ph=ph,face=face,arm=.3,hat=False,q=q);m.ball(x,y,z+1.68*q,.17*q,.17*q,.13*q,(240,200,40),n=10,m=6);a=math.radians(face);m.ball(x+.17*q*math.cos(a),y+.17*q*math.sin(a),z+1.70*q,.045,.045,.045,(255,255,230),n=6,m=4,mat=3)
def torch(c,v,x,y,z,r,al):
    p=v(x,y,z)
    if p:R_=r*v.f/p[2];g=C.RadialGradient(p[0],p[1],1,p[0],p[1],R_);g.add_color_stop_rgba(0,1,.96,.78,al);g.add_color_stop_rgba(.3,1,.82,.45,al*.35);g.add_color_stop_rgba(1,1,.7,.3,0);c.set_source(g);c.new_path();c.arc(p[0],p[1],R_,0,7);c.fill()
def walkcam(t,t0,y0,sp=1.5,h=1.35):y=y0+(t-t0)*sp;return V3((cpath(y)+.08*math.sin(t*4),y,h+.05*abs(math.sin(t*4))),(cpath(y+3.2),y+3.2,1.15),1000,1080),y
def DOOR(t):
    a,b=CUT[1],CUT[2]
    if t<12.6:
        u=S(t,a,12.6);z=float(hz(2,-7.5));v=V3((mix(5.5,2.4,u),mix(-22,-12.8,u),z+mix(3.4,1.5,u)),(2,-7.5,z+.75),1180,1130);m=Mesh();caver(m,4.1,-9.6,float(hz(4.1,-9.6)),(220,80,50),150,.2);f=v.draw(join(HI,MO,m.arr()),DL,t,sb=(0,3,26),rock=1.5);c=ctx(f);L2(c,'THE WAY IN IS|VERY SMALL',t,a+.05,12.6,WH);return f,c
    if t<14.3:v,y=walkcam(t,12.6,2,2.6);f=v.draw(TU,CAVE,t,sb=(0,0,8),rock=2.);c=ctx(f);torch(c,v,cpath(y+6),y+6,1.3,2.2,.35);L2(c,'BUT INSIDE...',t,12.7,14.3,YE,160,270);return f,c
    return plan(t,14.3,b,'PATHS CROSS|PATHS!')
def planxy(x,y,z=1.,ox=0,oy=0):return W/2+x*17.2*z+ox,1060-(y-13)*17.2*z*1.55+oy
def rockbg(t):
    f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];n=10*np.sin(np.linspace(0,60,H))[:,None]*np.sin(np.linspace(0,7,W))[None];f[...,:3]=np.stack([34+n*.5+14*y,42+n*.7+18*y,60+n+26*y],-1).clip(0,255);f[...,3]=255;return f
def mzline(c,P,w,al=1.):path(c,P);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w*1.9);rgb(c,(12,10,12),.9*al);c.stroke();path(c,P);c.set_line_width(w);rgb(c,(244,186,84),al);c.stroke();path(c,P);c.set_line_width(w*.35);rgb(c,(255,232,170),al);c.stroke();c.set_line_cap(C.LINE_CAP_BUTT)
WK=[(6,0),(6,1),(5,1),(5,2),(5,3),(4,3),(4,4),(5,4),(6,4),(6,5),(7,5),(7,4),(8,4),(8,3)]
def plan(t,a,b,s):
    f=rockbg(t);c=ctx(f);u=S(t,a,a+1.6);z=mix(1.5,1.0,u);n=int(len(MZ_)*S(t,a-.3,a+1.6))
    for i in ORD[:max(8,n)]:mzline(c,[planxy(x,y,z) for x,y in MZ_[i]],15*z)
    L_=MZ_[ORD[0]];P=[p for i in ORD[:26] for p in MZ_[i]];q=(t-a)*6;k=min(len(P)-1,int(q));x,y=planxy(*P[k],z);torch2(c,x,y,130);c.new_path();c.arc(x,y,15,0,7);rgb(c,RE,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();L2(c,s,t,a+.1,b,YE);lay(c,'Simple drawing, not the real plan',38,W/2,H-150,t,a,b,0,.85);return f,c
def torch2(c,x,y,r):g=C.RadialGradient(x,y,2,x,y,r);g.add_color_stop_rgba(0,1,.9,.6,.6);g.add_color_stop_rgba(1,1,.8,.4,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,7);c.fill()
def LONG(t):
    a,b=CUT[2],CUT[3];f=rockbg(t);c=ctx(f);N_=len(MZ_);rows=9;per=-(-N_//rows);LW=980/per
    for r_,i in enumerate(ORD):
        u=S(t,a+.5+.9*r_/N_,a+1.9+.9*r_/N_);row,col=divmod(r_,per);col=col if row%2==0 else per-1-col;P=[]
        for j,(x,y) in enumerate(MZ_[i]):
            p=planxy(x,y);jj=j/8 if row%2==0 else 1-j/8;q=(50+(col+jj)*LW,700+row*105);P.append((mix(p[0],q[0],u),mix(p[1],q[1],u)))
        mzline(c,P,15)
    k=S(t,a+2.3,a+2.9)
    for r_ in range(rows-1):x=1030 if r_%2==0 else 50;y=700+r_*105;c.new_path();c.arc(x,y+52.5,52.5,-math.pi/2 if r_%2==0 else math.pi/2,math.pi/2 if r_%2==0 else 3*math.pi/2);c.set_line_width(15);rgb(c,(244,186,84),k);c.stroke()
    L2(c,'PUT THEM ALL|IN ONE LINE...',t,a+.05,18.6,WH);hl(c,'24+ KM!',230,t,18.7,b,YE,y=300);return f,c
def rainh(c,t,k,n=420):
    g=np.random.default_rng(4)
    for i in range(n):a=g.random(4);q=(t*(1.5+.7*a[2])+a[3])%1;p=(a[0]*(W+300)-100-60*q,q*H*.80-40);path(c,[p,(p[0]-9,p[1]+46+30*a[2])]);c.set_line_width(2.2+1.6*a[2]);rgb(c,(206,232,255),.5*k);c.stroke()
RN=dict(DL,sunc=(.70,.74,.80),amb=(.46,.52,.58),hor=(.66,.72,.78),top=(.34,.42,.52))
def WHO(t):
    a,b=CUT[3],CUT[4];u=S(t,a,b);r=S(t,22.9,23.6);v=V3((mix(-20,14,u),mix(-52,-46,u),mix(20,13,u)),(0,9,5),1180,1100);f=v.draw(join(HI,MO),mixL(DL,RN,r),t,sb=(0,10,60),rock=1.5);c=ctx(f)
    if r>0:
        g=np.random.default_rng(8);puffs(c,v,[(-46+92*q[0]+1.5*math.sin(t*.4+i),10+30*q[1],29+6*q[2],5+4*q[3],.6*r) for i,q in enumerate(g.random((70,4)))],(120,130,148),t);rainh(c,t,r)
    L2(c,'WHO MADE IT?',t,a+.05,22.9,WH,170,270);hl(c,'WATER!',250,t,23.0,24.0,CYN,y=285);L2(c,'MAWSYNRAM:|FAMOUS FOR...',t,24.05,26.1,WH);L2(c,"THE WORLD'S|MOST RAIN",t,26.2,b,CYN);return f,c
# ---------- cracks become tunnels on a cut rock face
_g=np.random.default_rng(12)
CRK=[[(x+.25*math.sin(z*1.7+x)+.12*_g.normal(),z) for z in np.linspace(3.2,-4.6,15)] for x in(-4.6,-1.7,1.5,4.4)];CRH=[[(x,z+.16*math.sin(x*1.3+z)) for x in np.linspace(-9,9,24)] for z in(.9,-1.7,-3.7)]
def rockface():
    m=Mesh();xs=np.linspace(-16,16,90);z0=3.4+.25*np.sin(xs*.7)
    LA_=[(0,.5,(92,120,60)),(.5,1.3,(206,160,104)),(1.3,2.4,(184,138,88)),(2.4,3.3,(216,172,116)),(3.3,4.6,(176,128,82)),(4.6,5.6,(208,162,108)),(5.6,7.,(188,142,92)),(7.,8.2,(212,168,114)),(8.2,30,(170,126,84))]
    for i in range(89):
        for d0,d1,cc in LA_:w=lambda x,d:d+(.12*math.sin(x*.6+d*2) if 0<d<20 else 0);m.quad((xs[i],0,z0[i]-w(xs[i],d1)),(xs[i+1],0,z0[i+1]-w(xs[i+1],d1)),(xs[i+1],0,z0[i+1]-w(xs[i+1],d0)),(xs[i],0,z0[i]-w(xs[i],d0)),cc,5)
    X,Y=np.meshgrid(np.linspace(-40,40,90),np.linspace(0,70,50));A=sheet_(X,Y,3.4+.25*np.sin(X*.7)+.1*np.sin(Y*.9)+np.clip((Y-30)/30,0,1)*(4+2*np.sin(X*.2)),lambda T:np.tile(np.float32((.34,.55,.25)),(len(T),1)));g=np.random.default_rng(2)
    for i in range(14):x,y=g.uniform(-14,14),g.uniform(4,26);o=Mesh();tree(o,0,0,.6+.3*g.random(),i,(64,124,50));a=moved(o.arr(),x,y,3.4);m.v.append(a[0]);m.n.append(a[1]);m.c.append(a[2]);m.m.append(a[3]);m.u.append(a[4])
    return join(A,m.arr())
RF=rockface()
def blob(c,P,w,col,al=1.,seed=1):                            # crack of changing width
    g=np.random.default_rng(seed);ws=[w*(.55+.9*abs(math.sin(i*1.3+seed))+.25*g.random()) for i in range(len(P))];L_,R_=[],[]
    for i,p in enumerate(P):
        q0,q1=P[max(0,i-1)],P[min(len(P)-1,i+1)];a=math.atan2(q1[1]-q0[1],q1[0]-q0[0]);L_.append((p[0]-ws[i]*math.sin(a),p[1]+ws[i]*math.cos(a)));R_.append((p[0]+ws[i]*math.sin(a),p[1]-ws[i]*math.cos(a)))
    path(c,smooth(L_,4)+smooth(R_[::-1],4));c.close_path();rgb(c,col,al);c.fill()
def ERO(t):
    a,b=CUT[4],CUT[5];u=S(t,a,b);w=mix(.045,.10,S(t,a,32.3));w=mix(w,.62,S(t,33.0,37.6));v=V3((mix(-1.5,.6,u),mix(-14,-11,u),mix(2.2,.0,u)),(0,0,mix(.6,-.9,u)),1180,1060);f=v.draw(RF,mixL(DL,RN,1-S(t,36.3,37.4)*.8),t,sb=(0,2,26),rock=2.);c=ctx(f);k=S(t,a+.3,a+2.2);s=v.f/14
    for i,Lk in enumerate(CRK+CRH):
        vert=i<4;kk_=k if vert else S(t,a+1.4,a+3.4);n=max(2,int(len(Lk)*kk_));P=[v(x,-.03,z)[:2] for x,z in Lk[:n]]
        if kk_<=0:continue
        blob(c,P,w*s*1.25*(1 if vert else .9),(96,64,40),1,i);blob(c,P,w*s,(26,20,20),1,i);blob(c,P,w*s*.50,(50,150,230),.95,i);dashline(c,P,max(3,w*s*.18),(214,240,255),.9,16,34,-t*130-i*20)
        if t>32.5:
            g=np.random.default_rng(i)
            for j in range(16):q=(t*.35*(.7+.6*g.random())+g.random())%1;m_=q*(len(P)-1);e=int(m_);p=(mix(P[e][0],P[min(e+1,len(P)-1)][0],m_-e)+(g.random()-.5)*w*s,mix(P[e][1],P[min(e+1,len(P)-1)][1],m_-e)+(g.random()-.5)*w*s);c.new_path();c.arc(p[0],p[1],5+4*g.random(),0,7);rgb(c,(250,214,140),S(t,32.5,33)*.95);c.fill()
    rainh(c,t,1-S(t,36.3,37.3),160) if t<37.3 else 0;L2(c,'RAIN ENTERS|THE CRACKS',t,a+.05,32.35,CYN);L2(c,'IT DISSOLVES AND|CUTS THE ROCK',t,32.5,35.4,YE);L2(c,'CRACKS BECOME|TUNNELS!',t,35.5,b,WH);return f,c
def SURV(t):
    a,b=CUT[5],CUT[6];v,y=walkcam(t,a,4,1.5);m=Mesh();Q=[]
    for i,(d,cc) in enumerate(((5.2,(220,70,50)),(7.4,(50,120,210)),(9.8,(240,180,50)))):yy=y+d+.2*math.sin(t+i);x=cpath(yy)+(-.35,.35,0)[i];caver(m,x,yy,.12,cc,88,t*5+i*2,.92);Q.append((x,yy,1.68))
    f=v.draw(join(TU,m.arr()),CAVE,t,sb=(0,1,14),rock=2.);c=ctx(f)
    for x,yy,z in Q:torch(c,v,x,yy+.3,z,1.7,.5)
    p,q=v(cpath(y+2.2)+.25,y+2.2,1.0),v(cpath(y+14),y+14,1.2);k=S(t,a+.4,a+1.);p and q and gline(c,[p[:2],(mix(p[0],q[0],k),mix(p[1],q[1],k))],(255,60,60),5,.9);n=int(24583*S(t,a+.6,b-.9));L2(c,'2018: A TEAM|MEASURES IT',t,a+.05,40.3,WH);L2(c,'25 DAYS...',t,40.4,41.6,CYN,180,270);hl(c,f'{n:,} M'.replace('24,583','24,583'),170,t,41.65,b,YE,y=270);return f,c
# ---------- bones in the wall, then the animal
def mosa(t,col=(70,104,120),belly=(206,214,206)):
    yf=lambda x:.42*math.sin(x*.9+t*3)*clip((1.2-x)/3.,0,1.3);P=[(4.2,.05,.05,0),(3.9,.20,.13,0),(3.2,.30,.22,.02),(2.5,.42,.34,.05),(2.0,.36,.32,.03),(1.2,.52,.50,0),(0,.58,.56,0),(-1.2,.44,.46,0),(-2.4,.27,.34,.03),(-3.6,.16,.28,.06),(-4.8,.08,.24,.05),(-5.4,.03,.10,.1)];m=_bd(P,yf,col,belly)
    f=lambda *q:(m.add([[(x,yf(x)+y,z) for x,y,z in q]],col),m.add([[(x,yf(x)+y,z) for x,y,z in q[::-1]]],col))
    for s in(-1,1):
        w=.25*math.sin(t*2.4);f((1.3,.45*s,-.2),(.5,1.5*s,-.7+w),(.55,.45*s,-.25));f((-1.3,.35*s,-.18),(-2.0,1.05*s,-.55-w),(-1.9,.3*s,-.2));m.ball(2.72,yf(2.72)+.36*s,.22,.07,.05,.07,(250,210,80),n=8,m=5);m.ball(2.76,yf(2.76)+.40*s,.22,.03,.02,.04,(10,10,10),n=6,m=4)
    f((-4.1,0,.28),(-5.6,0,.95),(-5.3,0,.1));f((-4.1,0,-.2),(-5.5,0,-.55),(-5.3,0,.1));return m.arr()
from beasts import _body as _bd
def bones(k=1.):                                            # skull and back bones showing on a rock wall at y=0
    m=Mesh();B_=(238,226,200)
    for i in range(int(19*k)):x=2.1-i*.42;z=1.35+.22*math.sin(i*.35);r=.17*(1-i*.028);m.ball(x,-.05,z,r*.95,r*.7,r,B_,n=10,m=7);m.tube([(x,-.07,z+r*.6),(x-.08,-.07,z+r*2.1)],[.05,.02],B_,n=5)
    if k>.3:
        for i in range(8):x=1.5-i*.40;z=1.38+.2*math.sin((i+1.4)*.35);m.tube([(x,-.08,z-.1),(x-.10,-.14,z-.42),(x-.30,-.08,z-.72+.03*i)],[.05,.042,.02],B_,n=6)
    if k>.5:
        m.loft([[(2.35,-.03,1.56),(2.35,-.2,1.5),(2.35,-.2,1.36),(2.35,-.03,1.32)],[(3.0,-.03,1.62),(3.0,-.24,1.52),(3.0,-.22,1.38),(3.0,-.03,1.34)],[(4.3,-.03,1.42),(4.3,-.10,1.40),(4.3,-.10,1.36),(4.3,-.03,1.34)]],B_,close=False);m.loft([[(2.4,-.03,1.28),(2.4,-.16,1.24),(2.4,-.03,1.14)],[(4.2,-.03,1.14),(4.2,-.10,1.10),(4.2,-.03,1.04)]],B_,close=False);m.ball(2.85,-.20,1.50,.10,.05,.08,(40,30,26),n=9,m=6)
        for i in range(9):x=3.05+i*.14;m.add([[(x,-.16,1.37),(x+.09,-.16,1.37),(x+.04,-.17,1.24)]],(250,244,226));m.add([[(x,-.14,1.16),(x+.09,-.14,1.16),(x+.04,-.15,1.28)]],(250,244,226))
    return m.arr()
def wall():
    g=np.random.default_rng(6);X,Z=np.meshgrid(np.linspace(-12,12,170),np.linspace(-8,11,150));N_=cv2.GaussianBlur(g.normal(size=X.shape).astype(np.float32),(0,0),3);N_/=np.abs(N_).max();Y=.16*N_+.05*np.sin(Z*6)+.10
    P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);z=T.mean(1)[:,2];b_=(.5+.5*np.sin(z*5+.6*np.sin(T.mean(1)[:,0]*.7)))[:,None];q=np.float32((.66,.46,.29))*(1-.3*b_)+np.float32((.40,.24,.14))*.3*b_;m=Mesh();m.add(T,q.astype(np.float32),0);return m.arr()
WL=wall();BN=bones();WLL=dict(CAVE,sun=(-.45,-.8,.45),sunc=(1.1,.90,.62),amb=(.24,.20,.18),fog=.02)
SEA=dict(DAY,sun=(-.2,-.3,.9),sunc=(.62,.92,.98),amb=(.26,.48,.58),top=(.16,.58,.74),hor=(.05,.34,.48),fog=.045)
def floorq():X,Y=np.meshgrid(np.linspace(-40,40,200),np.linspace(-12,80,200));return sheet_(X,Y,.25*np.sin(X*.5+Y*.2)+.10*np.sin(Y*.9),lambda T:np.repeat((np.float32((.72,.68,.50))*(.95+.07*np.sin(T[:len(T)//2].mean(1)[:,1]*5))[:,None])[None],2,0).reshape(-1,3).astype(np.float32))
FQ=floorq()
def FOSS(t):
    a,b=CUT[6],CUT[7]
    u=S(t,a,46.4);v=V3((mix(-3.5,1.6,u),mix(-5.2,-6.6,u),mix(1.7,1.5,u)),(mix(-2.2,1.5,u),0,1.15),1040,1080);f=v.draw(join(WL,BN),WLL,t,sb=(0,0,10),rock=2.);lx=mix(-4,2.5,S(t,a,45.8));p=v(lx,0,1.3);yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);d=np.exp(-((xx-p[0])**2+(yy-p[1])**2)/(2*mix(300,620,S(t,45.4,46.6))**2));d=cv2.resize(d,(W,H))[...,None];g=f[...,:3].astype(np.float32);f[...,:3]=(g*(.16+1.15*d)).clip(0,255)
    k=S(t,46.5,47.2)
    if k>0:w=V3((mix(-1,1.2,S(t,46.5,b)),-10.5,3.4),(0,2,3.4),1120,1000);h=w.draw(join(FQ,moved(mosa(t,(120,164,176),(236,238,220)),mix(6.5,.6,S(t,46.4,b)),0,3.9+.25*math.sin(t*1.5),180+12*math.sin(t),1.12)),dict(SEA,fog=.022,sunc=(.95,1.05,1.0)),t,sb=(0,4,24),rock=2.);f[...,:3]=(f[...,:3].astype(np.float32)*(1-k)+h[...,:3].astype(np.float32)*k).clip(0,255)
    c=ctx(f);L2(c,'AND WHAT WAS|INSIDE?',t,a+.05,44.2,WH);L2(c,'FOSSILS OF|SEA ANIMALS!',t,44.3,47.4,YE);L2(c,'ABOUT 7 CRORE|YEARS OLD!',t,47.5,b,CYN);lay(c,'Drawing. Reported as a mosasaur',40,W/2,H-150,t,44.4,b,0,.85);return f,c
def THEN(t):
    a,b=CUT[7],CUT[8];u=S(t,a,b);lv=mix(-3,8.5,S(t,51.45,52.9));v=V3((mix(-16,10,u),-50,mix(15,18,u)),(0,9,4.5),1180,1100);X,Y=np.meshgrid(np.linspace(-90,90,90),np.linspace(-45,150,90));Z=lv+.16*np.sin(X*.4+t*2+Y*.2)+.14*np.sin(Y*.5-t*2.2);A=[HI]
    if lv>-2:A.append(sheet_(X,Y,Z,lambda T:np.repeat((np.float32((.16,.50,.66))*(1+.12*np.sin(T[:len(T)//2].mean(1)[:,0]*.6+T[:len(T)//2].mean(1)[:,1]*.5+t*2))[:,None])[None],2,0).reshape(-1,3).clip(0,1).astype(np.float32)))
    f=v.draw(join(*A),DL,t,sb=(0,10,60),rock=1.5);c=ctx(f);L2(c,'TODAY:|A HILL',t,a+.05,51.5,WH);L2(c,'LONG AGO:|THE SEA!',t,51.6,b,CYN);return f,c
def END(t):
    a=CUT[8]
    if t<55.6:
        u=S(t,a,55.6);z=float(hz(2,-7.5));v=V3((mix(4.2,2.0,u),mix(-17,-9.6,u),z+mix(2.4,.9,u)),(2,-7.5,z+.72),1180,1130);f=v.draw(join(HI,MO),DL,t,sb=(0,3,26),rock=1.5);c=ctx(f)
    else:v,y=walkcam(t,55.6,20,1.9);f=v.draw(TU,CAVE,t,sb=(0,0,8),rock=2.);c=ctx(f);torch(c,v,cpath(y+6),y+6,1.3,2.0,.30+.06*math.sin(t*19))
    L2(c,'WOULD YOU GO|INTO THIS MAZE?',t,a+.1,99,YE);return f,c
CUT=[4.4,10.35,16.62,21.3,29.25,38.05,42.85,49.67,53.8]
SCN=[HOOK,MAPK,DOOR,LONG,WHO,ERO,SURV,FOSS,THEN,END]
