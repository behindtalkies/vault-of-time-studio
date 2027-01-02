import size;size.tall(62.3)
from zk import *
from beasts import *
M=KIT+'data/s25maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};YL=YE;RE=(255,70,60);JS=(70.91,26.915)
def zl_(n,fe=60,g=.72,sa=1.2):
    q=QM[n];N=256*2**q['z'];i=cv2.imread(M+n+'.png').astype(np.float32);i=255*(i/255)**g;l=i.mean(2,keepdims=True);return Lay((l+(i-l)*sa).clip(0,255).astype(np.uint8),q['x0']/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*q['y0']/N)))),N/360,fe)
J9=zl_('js9');match(J9,BA,None,1.,60)
# ---------- desert block. metres; rock top = 0, sand lies on it, cut face at y=0
DES=dict(DAY,sun=(-.62,-.45,.50),sunc=(1.14,1.0,.76),amb=(.50,.50,.56),top=(.24,.50,.82),hor=(.97,.90,.78),fog=.0032)
_g=np.random.default_rng(2);_n1=cv2.GaussianBlur(_g.normal(size=(200,200)).astype(np.float32),(0,0),9);_n1/=np.abs(_n1).max()
XS_=np.concatenate([np.linspace(-90,-18,26),np.linspace(-17,17,110),np.linspace(18,90,26)]);YS_=np.concatenate([np.linspace(0,22,60),np.linspace(23,70,40),np.linspace(75,240,30)]);GX,GY=np.meshgrid(XS_,YS_)
def dune(x,y):
    u=(x*.11+y*.050+.5*np.sin(y*.05))%(2*math.pi);a=np.where(u<4.4,u/4.4,1-(u-4.4)/1.883);return .35+a**1.5*(.9+np.clip(y,0,90)*.085)
def rockz(x,y):return .16*np.sin(x*.9+y*.4)*np.sin(y*.7)+.10*np.sin(x*2.3)
DN,RK_=dune(GX,GY),rockz(GX,GY)
LAYK=[(0,1.1,(196,160,108)),(1.1,2.0,(176,134,90)),(2.0,3.3,(206,176,126)),(3.3,4.3,(160,126,92)),(4.3,6.2,(190,156,112)),(6.2,30,(146,112,86))]
def sandblock(s=1.,mud=None,wet=0.,add=0.):
    """s = sand on the rock; mud = list of (height,colour) layers on top instead; wet = sea floor colours"""
    Z=RK_+DN*s+add
    def col(T):
        n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;k=np.clip(s*2.2,0,1);rp=(.5+.5*np.sin(p[:,0]*7+p[:,1]*3+2*np.sin(p[:,1]*.8)))[:,None];sa=np.float32((.93,.73,.45))*(.93+.09*rp);ro=np.float32((.70,.56,.40))*(.9+.16*rp);q=sa*k+ro*(1-k);wf=np.float32((.62,.62,.46))*(.88+.2*rp);q=q*(1-wet)+wf*wet;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    A=sheet_(GX,GY,Z,col);m=Mesh();x=XS_;z0=Z[0];r0=RK_[0]
    for i in range(len(x)-1):
        if s>.01:m.quad((x[i],0,r0[i]),(x[i+1],0,r0[i+1]),(x[i+1],0,z0[i+1]),(x[i],0,z0[i]),(226,178,110),5)
        if add>.01:
            for h0,h1,cc in((0,.33,(128,118,92)),(.33,.66,(150,136,104)),(.66,1,(116,106,86))):m.quad((x[i],0,r0[i]+add*h0),(x[i+1],0,r0[i+1]+add*h0),(x[i+1],0,r0[i+1]+add*h1),(x[i],0,r0[i]+add*h1),cc,5)
        for d0,d1,cc in LAYK:
            w=lambda q,d:d+(.13*math.sin(q*.5+d*2) if 0<d<20 else 0);m.quad((x[i],0,r0[i]-w(x[i],d1)),(x[i+1],0,r0[i+1]-w(x[i+1],d1)),(x[i+1],0,r0[i+1]-w(x[i+1],d0)),(x[i],0,r0[i]-w(x[i],d0)),cc,5)
    return join(A,m.arr())
_g=np.random.default_rng(9)
TP=[(_g.uniform(-4.4,4.4),-1.55-.5*_g.random(),.20+.10*_g.random(),_g.uniform(-25,25)) for _ in range(13)]
def teethm(q=1.,y=-.02):                                    # teeth showing on the cut face
    m=Mesh()
    for x,z,s,r in TP:
        n=Mesh();flat_tooth(n,0,0,0,s*q);v,nn,cc,mm,uu=n.arr();a=math.radians(90);R_=np.float32([[1,0,0],[0,math.cos(a),math.sin(a)],[0,-math.sin(a),math.cos(a)]]);b=math.radians(r);R2=np.float32([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);v=(v@R_)@R2;nn=(nn@R_)@R2;v=v+np.float32((x,y,z));m.v.append(v);m.n.append(nn);m.c.append(cc);m.m.append(mm);m.u.append(uu)
    return m.arr()
TH=teethm();D1=sandblock(1.)
def cam_(t,x,y,q=1.2,ph=0.,**k):zz=float(np.mean([dune(x+d,y)+rockz(x+d,y) for d in(-.8,0,.8)]));return moved(camel(t+ph,**k),x,y,zz-.06,0,q)
def ghost(f0,f1,al,tint=(255,190,90),D0=None,D1_=None):
    a,b=f0[...,:3].astype(np.float32),f1[...,:3].astype(np.float32);d=cv2.GaussianBlur((D1_<D0-.05).astype(np.float32),(0,0),1.)[...,None];g=b*.62+np.float32(tint)*.38;f0[...,:3]=(a*(1-d*al)+g*d*al).clip(0,255);return f0
def dust(c,v,t,n=26,al=.20):
    g=np.random.default_rng(4);P_=[]
    for i in range(n):a=g.random(4);q=(a[0]+t*.06)%1;P_.append((-24+48*q,3+30*a[1],1.5+1.8*a[2],1.3+2.2*a[3],al*math.sin(math.pi*q)))
    puffs(c,v,P_,(244,212,160),t)
def HOOK(t):
    u=S(t,1.5,2.6);v=V3((mix(-1.0,.6,u),mix(-10.5,-7.4,u),mix(3.5,-.2,u)),(mix(.2,0,u),mix(6,0,u),mix(2.7,-1.25,u)),1180,mix(1080,1060,u));cm=cam_(t,-3.6+1.0*t,4.2,1.5);b=[D1,TH,cm];f=v.draw(join(*b),DES,t,sb=(0,4,24),rock=2.)
    if t<2.7:x=mix(4.6,-4.2,R(t,-.2,2.5));D0=v.D;g=v.draw(join(*b,moved(shark(t),x,2.4,5.3+.25*math.sin(t*3),180,2.1)),DES,t,sb=(0,4,24),rock=2.);f=ghost(f,g,.86*(1-S(t,1.9,2.6)),D0=D0,D1_=v.D);v.D=D0
    c=ctx(f);dust(c,v,t);L2(c,'SHARK TEETH...',t,.05,.95,WH,150,240);L2(c,'...IN A|DESERT!',t,1.0,1.9,YE);L2(c,'HOW DID THEY|GET HERE?',t,1.95,CUT[0],CYN);return f,c
def MAPJ(t):
    a,b=CUT[0],CUT[1];cam=zc(t,(a,79,22.5,34,10,0),(a+1.9,71.6,26.2,190,18,0),(6.1,71.2,26.4,210,20,0),(7.6,70.9,25.0,118,14,0),(b,70.9,24.9,122,14,0));f=paint(cam,[BA,J9],al=[1,1],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,5,.6);u=S(t,a+.9,a+1.5);area(c,cam,B['RAJASTHAN'],OR,.16*u,6,.9*u);p,q=cam(*JS)[:2],cam(70.35,22.93)[:2];k=S(t,7.0,8.2);k>0 and dash(c,[p,(mix(p[0],q[0],k),mix(p[1],q[1],k))],12,1,CYN)
    tgm(c,cam,'JAISALMER',JS,t,a+1.0,b,YE,66,130);k>.9 and lay(c,'SEA',70,q[0]-60,q[1]+70,t,8.0,b,0,1);L2(c,'RAJASTHAN',t,a+.3,a+2.5,OR,150,240);L2(c,'THE SEA TODAY:',t,6.25,7.6,WH,128,240);L2(c,'400+ KM AWAY!',t,7.62,b,CYN,140,240);return f,c
# ---------- teeth on the rock, close
def slab(n=190,w=17.,amp=.10,cc=(.74,.60,.42),seed=5):
    X,Y=np.meshgrid(np.linspace(-w,w,n),np.linspace(-3,w*2,n));g=np.random.default_rng(seed);N_=cv2.GaussianBlur(g.normal(size=(n,n)).astype(np.float32),(0,0),4.);N_=N_/np.abs(N_).max();Z=amp*N_*2.5+.05*np.sin(X*2+Y)
    def col(T):n_=len(T)//2;p=T[:n_].mean(1);k=(.95+.06*np.sin(p[:,0]*1.3+2*np.sin(p[:,1]*.7))+.05*np.sin(p[:,0]*7+p[:,1]*5))[:,None];q=np.float32(cc)*k;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,col)
def _fossil():
    m=Mesh();g=np.random.default_rng(11)
    for x,y,s,r in((-.1,.6,1.05,12),(-2.1,2.6,.75,-30),(2.0,2.4,.80,40),(.5,4.6,.7,-12),(-3.2,5.2,.6,60),(3.2,5.4,.6,-50)):flat_tooth(m,x,y,.12,s,r)
    for i in range(60):x,y=g.uniform(-6,6),g.uniform(-2,11);r=.05+.13*g.random();m.ball(x,y,.05,r*1.3,r,r*.7,(170,138,100),n=7,m=4,j=.3,seed=i)
    return join(slab(),m.arr())
FS=_fossil();LC=dict(DES,sun=(-.55,-.30,.45),fog=.004)
def FIND(t):
    a,b=CUT[1],CUT[2];u=S(t,a,b);v=V3((mix(-2.6,1.4,u),mix(-6.4,-4.6,u),mix(4.6,3.0,u)),(0,mix(2.2,1.2,u),0),1180,1120);f=v.draw(FS,LC,t,sb=(0,0,16),rock=2.);c=ctx(f);k=S(t,a+.2,a+1.1)
    sw=(t*.33)%1;p=v(0,.6,.45);r=v.f/p[2]*.9
    for j in range(2):q=(t*.5+j*.5)%1;c.new_path();c.arc(p[0],p[1],r*(1.2+1.1*q),0,7);c.set_line_width(7);rgb(c,YE,.8*(1-q)*k);c.stroke()
    hl(c,'2021',300,t,a+.1,11.5,YE,y=290);L2(c,'INDIAN SCIENTISTS|ANNOUNCED:',t,11.55,13.55,WH);L2(c,'SHARK TEETH IN|THIS ROCK!',t,13.6,16.4,CYN);L2(c,'ABOUT 16 CRORE|YEARS OLD!',t,16.47,b,YE);lay(c,'Species: Strophodus jaisalmerensis (drawing)',36,W/2,H-150,t,13.6,b,0,.85);return f,c
# ---------- going back: sand leaves, sea comes
def waters(t,z,x0=-90,x1=90,y0=.02,y1=240,col=(.16,.52,.66),amp=.10):
    X,Y=np.meshgrid(np.concatenate([np.linspace(x0,-20,10),np.linspace(-19,19,44),np.linspace(20,x1,10)]),np.concatenate([np.linspace(y0,26,44),np.linspace(28,y1,24)]));Z=z+amp*np.sin(X*.9+t*2.1+Y*.5)+amp*np.sin(Y*1.1-t*2.4+X*.3)
    def cc(T):n=len(T)//2;p=T[:n].mean(1);k=(.5+.5*np.sin(p[:,0]*1.3+p[:,1]*.9+t*2.3))[:,None]*.18;q=np.float32(col)*(1+k);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,cc)
def front(c,v,t,z,zb,al=.45):                                # water seen through the cut face
    xs=np.linspace(-16,16,90);zz=z+.10*np.sin(xs*.9+t*2.1)+.10*np.sin(-t*2.4+xs*.3);b=zb(xs);P=[v(x,0,q) for x,q in zip(xs,zz)];Q=[v(x,0,min(q,r)) for x,q,r in zip(xs,zz,b)]
    if z<-1.2:return
    path(c,[p[:2] for p in P]+[p[:2] for p in Q][::-1]);c.close_path();rgb(c,(16,110,170),al);c.fill();gline(c,[p[:2] for p in P],(214,242,255),6,.95)
def crore(c,t,a,b,n0,n1,y=300):
    n=mix(n0,n1,S(t,a,b));return f'{int(round(n))}'
def seaw(t,lv,add=0.,beasts_=1.,x=None):
    """cut-open old sea: floor, water, animals"""
    A=[SEAB if add<.01 else sandblock(0.,wet=1.,add=add),TH]
    if beasts_>0:A+=[moved(shark(t,4.),(2.6*math.sin(t*.55) if x is None else x),2.6,lv*.52+.25*math.sin(t*1.3),180 if math.cos(t*.55)<0 and x is None else 0,1.25)]+[moved(fish(t,i,((244,176,60),(240,110,80),(90,200,220))[i%3]),-6+12*((t*.05*(1+.3*(i%3))+i*.137)%1),1.0+.9*(i%6),1.2+(lv-2.)*((i*.37)%1)*.8) for i in range(12)]
    return A
SEAB=sandblock(0.,wet=1.)
def BACK(t):
    a,b=CUT[2],CUT[3];s=1-S(t,20.3,21.5);lv=mix(-1.5,5.2,S(t,21.55,23.1));u=S(t,a,b);v=V3((mix(-2.5,0,u),mix(-15.5,-14.5,u),mix(4.4,3.9,u)),(0,5,mix(1.1,1.5,u)),1180,1100);A=[sandblock(s,wet=S(t,21.5,22.3)) if s>0 else SEAB,TH]
    CM=cam_(t,-3+.9*(t-a),5.5,1.25) if t<20.35 else None
    if t<19.7:A.append(CM)
    if lv>-1.2:A.append(waters(t,lv))
    f=v.draw(join(*A),DES,t,sb=(0,4,24),rock=2.);q_=1-S(t,19.7,20.35)
    if 19.7<=t<20.35:g_=v.draw(join(*A,CM),DES,t,sb=(0,4,24),rock=2.);f[...,:3]=(f[...,:3].astype(np.float32)*(1-q_)+g_[...,:3].astype(np.float32)*q_).clip(0,255)
    c=ctx(f);front(c,v,t,lv,lambda x:rockz(x,0))
    if 20.3<t<21.8:
        g=np.random.default_rng(6);P_=[]
        for i in range(70):q=g.random(4);w=(t*1.1+q[0])%1;P_.append((-9+20*w+2*q[1],.5+12*q[2],.6+2.4*w*q[3]+1,.6+1.5*q[3],.5*math.sin(math.pi*w)*math.sin(math.pi*clip((t-20.3)/1.5))))
        puffs(c,v,P_,(240,200,140),t)
    k=S(t,a+.2,22.9);n=int(round(16*k));L2(c,'GO BACK|IN TIME...',t,a+.05,20.55,WH)
    if t>20.6:hl(c,f'{n} CRORE',190,t,20.6,b,YE,y=240);lay(c,'YEARS AGO',92,W/2,400,t,20.7,b,0,1)
    return f,c
# ---------- under the water
DEEP=dict(DAY,sun=(-.2,-.3,.9),sunc=(.62,.92,.98),amb=(.26,.48,.58),top=(.16,.58,.74),hor=(.05,.34,.48),fog=.052)
def floorw():
    X,Y=np.meshgrid(np.linspace(-26,26,230),np.linspace(-9,60,260));Z=.22*np.sin(X*.5+Y*.2)+.10*np.sin(Y*.9)+.05*np.sin(X*3)
    def col(T):n=len(T)//2;p=T[:n].mean(1);k=(.95+.07*np.sin(p[:,1]*5+1.4*np.sin(p[:,0]*.9)))[:,None];q=np.float32((.72,.68,.50))*k;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    m=Mesh();g=np.random.default_rng(8)
    for i in range(46):x,y=g.uniform(-9,9),g.uniform(-4,24);m.ball(x,y,.05,.3+.5*g.random(),.3+.4*g.random(),.2+.3*g.random(),(118,110,90),n=8,m=5,j=.4,seed=i)
    for i in range(70):
        x,y=g.uniform(-9,9),g.uniform(-3,20);h=.5+1.1*g.random();cc=((60,140,84),(190,90,90),(214,150,70))[i%3]
        for k in range(4):a=g.random()*6.3;m.tube([(x,y,0),(x+.1*math.cos(a),y+.1*math.sin(a),h*.5),(x+.32*math.cos(a),y+.32*math.sin(a),h*(.8+.3*g.random()))],[.05,.04,.015],cc,n=5)
    for i in range(10):shell_(m,g.uniform(-4,4),g.uniform(-2,8),.15,.16+.10*g.random(),.0,(236,204,176))
    return join(sheet_(X,Y,Z,col),m.arr())
FLR=floorw()
def rays(c,t,al=.11):
    for i in range(7):
        x=W*(-.1+i*.2)+60*math.sin(t*.5+i);w=70+50*math.sin(t*.8+i*2);g=C.LinearGradient(0,0,0,H*.75);g.add_color_stop_rgba(0,.85,1,1,al);g.add_color_stop_rgba(1,.85,1,1,0);c.set_source(g);path(c,[(x,-10),(x+w,-10),(x+w*2.6-260,H*.75),(x-360,H*.75)]);c.close_path();c.fill()
def bubs(c,t,n=30,al=.5):
    g=np.random.default_rng(3)
    for i in range(n):a=g.random(4);q=(t*(.10+.12*a[0])+a[1])%1;x=W*a[2]+22*math.sin(t*2+i);y=H*(1.05-1.1*q);r=4+12*a[3];c.new_path();c.arc(x,y,r,0,7);c.set_line_width(2.5);rgb(c,(220,246,255),al);c.stroke()
def LIFE(t):
    a,b=CUT[3],CUT[4];u=S(t,a,b);v=V3((mix(-1.5,1,u),mix(-10.5,-9,u),mix(2.9,2.4,u)),(0,4,2.5),1150,1080);A=[FLR];k=R(t,25.3,26.8)
    for i in range(22):g=i*.618%1;x=mix(9+3*g,-5-4*g,R(t,25.0+.02*i,28.9));A.append(moved(fish(t,i,((244,176,60),(250,214,90),(240,120,80))[i%3],.34),x,1.5+4.5*((i*.37)%1),2.0+3.2*((i*.53)%1),180))
    if t>26.9:A.append(moved(croc(t,(120,132,80)),mix(-7.5,4.6,R(t,26.7,30.4)),.9,1.45,0,1.35))
    if t>28.5:A.append(moved(shark(t,6.),mix(8.5,-1.2,S(t,28.5,30.1)),-.6,3.1,180+12*math.sin(t*2),1.45))
    f=v.draw(join(*A),DEEP,t,sb=(0,4,24),rock=2.);c=ctx(f);rays(c,t);bubs(c,t);L2(c,'THIS WAS|A SEASHORE',t,a+.1,25.75,WH);L2(c,'FISH...',t,25.85,27.2,YE,190,260);L2(c,'CROCODILE-LIKE|ANIMALS...',t,27.3,28.95,GR);L2(c,'AND SHARKS!',t,29.05,b,RE,160,260);return f,c
LT=dict(DAY,sun=(-.4,-.6,.62),sunc=(1.0,.96,.86),amb=(.46,.52,.60),top=(.05,.20,.30),hor=(.10,.34,.44),fog=.004)
def TOOTH(t):
    a,b=CUT[4],CUT[5];m=Mesh()
    if t<33.2:
        u=S(t,a,33.2);v=V3((mix(-1.0,.6,u),-7.6,mix(2.8,2.3,u)),(0,0,.55),1180,1150);k=S(t,32.2,32.7);sharp_tooth(m,-1.25,0,.0,1.0,(236,232,220) if k<.5 else (150,148,146));flat_tooth(m,1.15,0,.1,1.05,8+10*math.sin(t*.8),(74,54,44));f=v.draw(join(slab(170,17,.03,(.34,.42,.44)),m.arr()),LT,t,sb=(0,0,14),rock=2.);c=ctx(f);p,q=v(-1.25,0,.6),v(1.15,0,.3)
        x=S(t,31.6,32.0)
        if x>0:
            for s in(-1,1):path(c,[(p[0]-110*x,p[1]-110*s*x),(p[0]+110*x,p[1]+110*s*x)]);c.set_line_width(26);rgb(c,RE,.95);c.stroke()
        L2(c,'NOT ALL TEETH|WERE SHARP',t,a+.05,32.2,WH);L2(c,'MANY WERE|FLAT!',t,32.27,33.2,YE)
        if k>0:c.new_path();c.arc(q[0],q[1],230*(1+.05*math.sin(t*8)),0,7);c.set_line_width(12);rgb(c,YE,k);c.stroke()
        return f,c
    u=S(t,33.2,b);cl=S(t,34.2,35.0);v=V3((mix(2.2,-.8,u),-8.2,1.6),(0,0,1.0),1180,1150);gap=mix(1.55,.34,cl)
    for s in(-1,1):
        for i in range(4):
            n=Mesh();flat_tooth(n,(i-1.5)*1.12,0,0,.56,90,(96,72,58));q=n.arr()
            if s<0:q=[q[0]*np.float32((1,1,-1)),q[1]*np.float32((1,1,-1)),*q[2:]]
            o=moved(q,0,0,1.0-s*gap if s>0 else 1.0+gap);m.v.append(o[0]);m.n.append(o[1]);m.c.append(o[2]);m.m.append(o[3]);m.u.append(o[4])
        m.box(0,.1,1.0-gap-.62 if s>0 else 1.0+gap+.1,5.2,1.5,.5,(168,84,84))
    br=S(t,34.75,35.3)
    if br<=0:shell_(m,0,.15,1.0,.62,0.)
    else:
        g=np.random.default_rng(5)
        for i in range(36):w=g.random(5);a_=w[0]*6.28;d=br*(1.0+1.9*w[1]);r=.06+.13*w[2];x,z=d*math.cos(a_)*1.3,1.0+d*.55*math.sin(a_)-.9*br*br*w[3];m.ball(x,-.2-.9*br*w[4],z,r*1.5,r,r*.5,(240,210,184),n=6,m=4,j=.5,seed=i)
    f=v.draw(m.arr(),LT,t,sb=(0,0,10),rock=2.);c=ctx(f);bubs(c,t,18,.35);L2(c,'TO CRUSH|HARD SHELLS!',t,33.3,b,CYN);lay(c,'Simple drawing',38,W/2,H-150,t,33.3,b,0,.85);return f,c
def BURY(t):
    a,b=CUT[5],CUT[6];add=1.9*S(t,38.9,41.0);u=S(t,a,b);v=V3((mix(.8,0,u),mix(-7.5,-9.0,u),mix(1.2,1.4,u)),(0,0,mix(.5,.25,u)),1180,1120);z=mix(5.0,.22,min(1,R(t,a,38.2)**.9));m=Mesh();r=18*math.sin(t*3)*(1-S(t,37.9,38.3));flat_tooth(m,.1+.35*math.sin(t*2.2)*(1-R(t,a,38.2)),-.05,z,.62,r,(96,72,58));A=[sandblock(0.,wet=1.,add=add) if add>0 else SEAB,TH,m.arr()];f=v.draw(join(*A),dict(DEEP,fog=.02),t,sb=(0,2,14),rock=2.);c=ctx(f);rays(c,t,.07);bubs(c,t,14,.35);g=np.random.default_rng(7)
    k=S(t,38.6,39.1)*(1-S(t,41.0,41.5))
    for i in range(160):
        q=g.random(4);w=(t*.35+q[0])%1;p=v(-6+12*q[1],-.3+3*q[2],5-5.2*w+add);c.new_path();c.arc(p[0],p[1],3+5*q[3],0,7);rgb(c,(214,196,150),.8*k);c.fill()
    L2(c,'TEETH SANK TO|THE SEA FLOOR',t,a+.05,38.55,WH);L2(c,'MUD PILED|ON TOP',t,38.66,40.55,YE);L2(c,'...AND TURNED|TO STONE',t,40.6,b,HOT)
    if add>.5:p=v(.1,0,.35);c.new_path();c.arc(p[0],p[1],90+10*math.sin(t*6),0,7);c.set_line_width(8);rgb(c,YE,S(t,39.6,40.1));c.stroke();lay(c,'TOOTH',50,p[0]+210,p[1],t,39.8,b,0,1)
    return f,c
def SAND(t):
    a,b=CUT[6],CUT[7];lv=mix(4.6,-1.6,S(t,a+.2,44.2));s=S(t,44.6,46.2);u=S(t,a,b);v=V3((mix(0,2.0,u),mix(-14.5,-15,u),mix(3.9,4.2,u)),(0,5,1.3),1180,1100);A=[sandblock(s,wet=1-S(t,43.6,44.7)),TH]
    if lv>-1.2:A.append(waters(t,lv))
    f=v.draw(join(*A),DES,t,sb=(0,4,24),rock=2.);c=ctx(f);front(c,v,t,lv,lambda x:rockz(x,0))
    if t>44.4:
        g=np.random.default_rng(6);P_=[]
        for i in range(80):q=g.random(4);w=(t*.9+q[0])%1;P_.append((-10+20*w,.4+14*q[1],.5+3*q[2],.6+1.5*q[3],.42*math.sin(math.pi*w)*math.sin(math.pi*clip((t-44.4)/2.1,0,1))))
        puffs(c,v,P_,(240,204,146),t)
    L2(c,'THE SEA|MOVED BACK',t,a+.05,44.3,CYN);L2(c,'MUCH LATER:|THIS SAND',t,44.5,b,YE);return f,c
def akal():
    m=Mesh();g=np.random.default_rng(4)
    for x,y,r,L_,w in((-.3,2.2,14,8.5,.46),(-4.5,7.5,-32,6.,.38),(4.3,7.0,40,5.5,.36),(1.0,12.5,-8,8.,.42),(-6,15,20,6,.34),(7,15,-25,6,.34)):
        a=math.radians(r);R_=[];n=16
        for i in range(25):
            u=i/24-.5;k=w*(1+.16*math.sin(i*1.7)+.10*g.normal())*(1-.25*abs(u));cx,cy=x+u*L_*math.cos(a),y+u*L_*math.sin(a);R_.append([(cx-k*math.cos(q)*math.sin(a)*(1+.10*math.sin(q*7+i*.3)),cy+k*math.cos(q)*math.cos(a),w*.72+k*math.sin(q)*(1+.10*math.sin(q*7+i*.3))) for q in np.arange(n)*2*math.pi/n])
        m.loft(R_,(150,92,62),capa=True,capb=True)
        for s in(-1,1):
            ex,ey=x+s*L_/2*math.cos(a),y+s*L_/2*math.sin(a)
            for j,cc in enumerate(((206,150,104),(170,110,76),(214,164,118))):rr=w*(.78-.24*j);m.add([[(ex+s*.02*(j+1)*math.cos(a),ey+s*.02*(j+1)*math.sin(a),w*.72)]+[(ex+s*.02*(j+1)*math.cos(a)-rr*math.cos(q)*math.sin(a),ey+s*.02*(j+1)*math.sin(a)+rr*math.cos(q)*math.cos(a),w*.72+rr*math.sin(q)) for q in(z,z+.3927)] for z in np.arange(16)*.3927],cc)
    for i in range(160):x,y=g.uniform(-14,14),g.uniform(-3,30);r=.06+.22*g.random()**2;m.ball(x,y,.03,r*1.3,r,r*.7,((176,120,84),(200,160,112),(140,96,74))[i%3],n=7,m=4,j=.4,seed=i)
    X,Y=np.meshgrid(np.linspace(-60,60,80),np.linspace(-6,120,80));A=sheet_(X,Y,.06*np.sin(X*.8)*np.sin(Y*.6)+np.maximum(0,Y-50)*.05*np.abs(np.sin(X*.06+1)),lambda T:np.tile(np.float32((.84,.64,.42)),(len(T),1)));return join(A,m.arr())
AK=akal()
def AKAL(t):
    a,b=CUT[7],CUT[8];u=S(t,a,b);v=V3((mix(-5.5,3.5,u),mix(-7.0,-6.0,u),mix(3.2,2.3,u)),(0,4,.7),1150,1120);f=v.draw(AK,DES,t,sb=(0,0,24),rock=2.);c=ctx(f);dust(c,v,t,16,.14);tgv(c,v,'AKAL',(0,8,1.2),t,a+.1,48.2,YE,64,200);L2(c,'AKAL, NEAR|JAISALMER',t,a+.05,48.1,WH);L2(c,'TREES TURNED|TO STONE!',t,48.2,50.25,YE);L2(c,'18 CRORE|YEARS OLD',t,50.33,b,HOT);return f,c
def TWO(t):
    a,b=CUT[8],CUT[9];v=V3((-.5,-10.5,3.4),(0,6,2.4),1180,mix(1030,690,S(t,54.0,54.6)));f=v.draw(join(D1,cam_(t,-3.2+.95*(t-a),5.0,1.45),cam_(t,-7.2+.95*(t-a),6.5,1.45,.7,cloth=(40,110,200))),DES,t,sb=(0,4,24),rock=2.);c0=ctx(f);dust(c0,v,t,14,.14);c0._s.flush()
    w=V3((0,-9.5,2.6),(0,4,2.6),1150,470);k=S(t,54.0,54.6);yy=int(mix(H,960,k))
    if yy<H:
        g=w.draw(join(FLR,moved(shark(t,6.),mix(7,-4.5,R(t,54.0,57.2)),0,3.0,180,1.5),*[moved(fish(t,i,((244,176,60),(240,120,80))[i%2],.32),mix(-6,6,((t*.08+i*.17)%1)),3+i%3,1.6+.5*(i%5)) for i in range(9)]),DEEP,t,sb=(0,4,24),rock=2.);f[yy:]=g[:H-yy]
    c=ctx(f);yy<H and (path(c,[(0,yy),(W,yy)]),c.set_line_width(12),rgb(c,YE,1),c.stroke());L2(c,'TODAY: CAMELS',t,a+.1,b,YE,136,220);glow(c,'THEN: SHARKS SWAM!',100,W/2,yy+130,t,54.55,b,CYN,-3);return f,c
def END(t):
    a=CUT[9];u=S(t,a,61.5);v=V3((mix(3.5,0,u),mix(-15,-10.5,u),mix(4.4,2.2,u)),(0,mix(4,1,u),mix(1.2,-.1,u)),1180,1100);f=v.draw(join(D1,TH,cam_(t,-5+.9*(t-a),5.2,1.25)),DES,t,sb=(0,4,24),rock=2.);c=ctx(f);dust(c,v,t);L2(c,'IN JAISALMER,|LOOK AT...',t,a+.1,59.1,WH);L2(c,'THE SAND...',t,59.14,60.5,YE,160,260);L2(c,'OR THE STONE?',t,60.55,99,CYN,140,260)
    k=S(t,60.4,60.9)
    for x,z,s,r in TP[:7]:p=v(x,0,z+.05);c.new_path();c.arc(p[0],p[1],s*v.f/p[2]*1.5,0,7);c.set_line_width(5);rgb(c,YE,.8*k);c.stroke()
    return f,c
CUT=[3.35,9.72,18.78,23.22,29.95,36.4,42.35,46.48,52.28,56.58]
SCN=[HOOK,MAPJ,FIND,BACK,LIFE,TOOTH,BURY,SAND,AKAL,TWO,END]
