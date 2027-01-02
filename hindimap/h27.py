import size;size.tall(62.6)
from zk import *
from people import *
YL=YE;RE=(255,70,60);KV=(72.637,10.566);SW=(110,240,214);M=KIT+'data/s25maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))}
# ---------- a coral island. sea level = 0. x across, y along; the cut face is at y=y0. heights stretched
A_,B_=15.,25.
DK=dict(DAY,sun=(-.45,-.55,.66),sunc=(1.08,1.0,.84),amb=(.50,.56,.62),top=(.16,.48,.86),hor=(.80,.92,.97),fog=.0022)
def rr(x,y):return np.sqrt((np.asarray(x)/A_)**2+((np.asarray(y)-3)/B_)**2)
def gz(x,y=0.):
    x=np.asarray(x,np.float32);r=rr(x,y);ins=1.75*np.clip(1-r,0,1)**.45;le=-np.interp((r-1)*15,[0,2,5,18,21,26,40],[0,.55,1.15,1.35,.55,6,13]);ri=-np.interp((r-1)*15,[0,2,5,10,18,40],[0,.9,3.2,7.5,11.5,13]);u=np.clip((x+6)/12,0,1);return np.where(r<1,ins,le*(1-u)+ri*u)
XX=np.concatenate([np.linspace(-120,-44,14),np.linspace(-43,-17,40),np.linspace(-16.6,16.6,100),np.linspace(17,42,30),np.linspace(44,120,14)])
def isl(y0=0.,n=70):
    ys=np.concatenate([np.linspace(y0,32,n),np.linspace(34,120,20)]);X,Y=np.meshgrid(XX,ys);Z=gz(X,Y)
    def col(T):
        n_=len(T)//2;p=(T[:n_].mean(1)+T[n_:].mean(1))/2;r=rr(p[:,0],p[:,1]);z=p[:,2];g=np.clip((.86-r)/.10,0,1)[:,None]*(.9+.16*np.sin(p[:,0]*3+2*np.sin(p[:,1]*2)))[:,None];sa=np.float32((.97,.92,.78));gr=np.float32((.46,.66,.32));q=sa*(1-g)+gr*g;d=np.clip(-z/8,0,1)[:,None];u=(z<-.05)[:,None];q=np.where(u,np.float32((.84,.90,.76))*(1-d)+np.float32((.30,.42,.50))*d,q);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    m=Mesh();z=gz(XX,y0)
    for i in range(len(XX)-1):
        for d0,d1,cc in((0,1.6,(240,224,184)),(1.6,3.4,(226,206,168)),(3.4,7.2,(206,184,152)),(7.2,120,(176,154,132))):
            w=lambda x,d:d+(.16*math.sin(x*.45+d*2) if 0<d<30 else 0);m.quad((XX[i],y0,z[i]-w(XX[i],d1)),(XX[i+1],y0,z[i+1]-w(XX[i+1],d1)),(XX[i+1],y0,z[i+1]-w(XX[i+1],d0)),(XX[i],y0,z[i]-w(XX[i],d0)),cc,5)
    return join(sheet_(X,Y,Z,col),m.arr())
def coral(seed=4,n=170,y0=0.):                               # bits of coral rock in the cut face
    g=np.random.default_rng(seed);m=Mesh();C_=[(250,240,224),(240,176,160),(226,206,186),(216,150,140),(246,226,200)]
    for i in range(n):
        x=g.uniform(-30,30);z0=float(gz(x,y0));d=2.2+9*g.random();r=.16+.34*g.random()**1.5;k=g.random()
        if k<.45:m.ball(x,y0+.02,z0-d,r*1.2,r*.5,r,C_[i%5],n=9,m=6,j=.3,seed=i)
        else:
            a=g.random()*6.3
            for j in range(3):b=a+j*.7;m.tube([(x,y0-.03,z0-d),(x+r*1.6*math.cos(b),y0-.03,z0-d+r*1.6*math.sin(b))],[.09,.05],C_[i%5],n=6)
    return m.arr()
def sea_(t,y0=0.):
    X,Y=np.meshgrid(np.concatenate([np.linspace(-120,-42,14),np.linspace(-41,41,120),np.linspace(42,120,14)]),np.concatenate([np.linspace(y0+.01,32,56),np.linspace(34,160,26)]));Z=.06*np.sin(X*.9+t*1.8+Y*.5)+.06*np.sin(Y*1.1-t*2.1+X*.35)
    def cc(T):
        n=len(T)//2;p=T[:n].mean(1);d=np.clip(-gz(p[:,0],p[:,1])/5,0,1)[:,None]**.7;k=(.5+.5*np.sin(p[:,0]*1.1+p[:,1]*.8+t*1.9))[:,None]*.12;q=(np.float32((.36,.84,.80))*(1-d)+np.float32((.05,.34,.62))*d)*(1+k);f=np.clip(1-np.abs(gz(p[:,0],p[:,1])+.18)/.20,0,1)[:,None]*(.6+.4*np.sin(t*2+p[:,0]))[:,None];q=q*(1-f)+f;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,cc)
def frontsea(c,v,t,y0=0.,al=.50):                            # sea seen through the cut, both sides of the island
    for x0,x1 in((-46,-A_*1.02),(A_*1.02,46)):
        xs=np.linspace(x0,x1,70);zz=.06*np.sin(xs*.9+t*1.8)+.06*np.sin(-t*2.1+xs*.35);b=gz(xs,y0);P=[v(x,y0,z) for x,z in zip(xs,zz)];Q=[v(x,y0,min(z,w)) for x,z,w in zip(xs,zz,b)];P,Q=[p[:2] for p in P if p],[p[:2] for p in Q if p];path(c,P+Q[::-1]);c.close_path();rgb(c,(14,96,184),al);c.fill();gline(c,P,(214,242,255),5,.95)
def lz(x,k=1.):return -5.2*k*np.sqrt(np.clip(1-(np.asarray(x)/14.2)**2,0,1))
def wt(x,k=1.):return .55*k*np.sqrt(np.clip(1-(np.asarray(x)/14.2)**2,0,1))
def poly(c,P,col,al):path(c,P);c.close_path();rgb(c,col,al);c.fill()
def salt(c,v,t,al=1.):                                       # salt water filling the rock below sea level
    if al<=0:return
    xs=np.linspace(-44,44,90);P=[v(x,-.03,min(0,float(gz(x,0)))) for x in xs];P=[p[:2] for p in P if p];y0_=v(0,-.03,0)[1];y1=v(0,-.03,-15)[1];gr=C.LinearGradient(0,y0_,0,y1);gr.add_color_stop_rgba(0,.06,.31,.68,.50*al);gr.add_color_stop_rgba(.6,.06,.27,.60,.44*al);gr.add_color_stop_rgba(1,.05,.20,.46,.0);path(c,P+[(P[-1][0],H+20),(P[0][0],H+20)]);c.close_path();c.set_source(gr);c.fill();g=np.random.default_rng(5)
    for i in range(70):a=g.random(3);x=-14+28*a[0];z=-.5-11*a[1];p=v(x+.3*math.sin(t+i),-.03,z+.2*math.sin(t*1.3+i*2));c.new_path();c.arc(p[0],p[1],4.5,0,7);rgb(c,(190,220,255),.45*al);c.fill()
def lens(c,v,t,k=1.,al=1.,cone=0.,cx=3.):                    # sweet water floating on top
    if k<=.01 or al<=0:return
    xs=np.linspace(-14.2,14.2,90);dn=lz(xs,k)+cone*5.9*np.exp(-((xs-cx)/2.0)**2)*1.;dn=np.minimum(dn,wt(xs,k)-.02) if cone<.98 else dn;up=wt(xs,k)-cone*.35*np.exp(-((xs-cx)/3.)**2);dn=np.minimum(dn,up);bob=.10*math.sin(t*1.6)
    P=[v(x,-.05,z)[:2] for x,z in zip(xs,up)];Q=[v(x,-.05,z+bob*(1 if k>.4 else 0))[:2] for x,z in zip(xs,dn)];poly(c,P+Q[::-1],(70,232,206),.66*al);gline(c,P,(224,255,248),6,.95*al);gline(c,Q,(150,255,232),5,.8*al)
def rainy(c,v,t,k,n=420):
    if k<=0:return
    g=np.random.default_rng(7)
    for i in range(n):
        a=g.random(4);x=-17+34*a[0];y=-.5+20*a[1];q=(t*(1.3+.5*a[2])+a[3])%1;zg=max(0.,float(gz(x,y)));z=12.5+(zg-12.5)*q;p,e=v(x,y,z),v(x+.1,y,max(zg,z-.9))
        if p and e:path(c,[p[:2],e[:2]]);c.set_line_width(3.2);rgb(c,(196,232,255),.75*k);c.stroke()
def cloud(c,v,t,k):
    if k<=.01:return
    g=np.random.default_rng(3);A=[(-15+30*a[0]+.8*math.sin(t*.6+i),1+16*a[1],13.5+3.4*a[2]*math.sin(math.pi*a[0]),1.9+2.0*a[3],.62*k) for i,a in enumerate(g.random((90,4)))];puffs(c,v,A,(116,126,146),t);puffs(c,v,[(x-.4,y-.5,z+.9,r*.74,a*.75) for x,y,z,r,a in A],(206,212,224),t)
def soak(c,v,t,k,z1=lambda x:wt(x),n=130,col=(110,226,255)):  # rain going down through the sand
    if k<=0:return
    g=np.random.default_rng(2)
    for i in range(n):
        a=g.random(3);x=-12.5+25*a[0];q=(t*.55*(.7+.6*a[1])+a[2])%1;z=mix(float(gz(x,0)),float(z1(x)),q);p,e=v(x+.1*math.sin(q*14+i),-.05,z),v(x+.1*math.sin(q*14+i),-.05,z+.26);gline(c,[e[:2],p[:2]],col,5.5,k*(.3+.7*math.sin(math.pi*q)))
def _life():
    m=Mesh();g=np.random.default_rng(12)
    for i in range(34):
        x,y=g.uniform(-11.5,11.5),g.uniform(4.5,24)
        if rr(x,y)>.80 or(abs(x-3)<2.2 and y<7):continue
        palmt(m,x,y,float(gz(x,y))-.05,4.0+2.2*g.random(),i)
    for x,y,rot,cc in((-6.5,5.5,10,(226,120,90)),(-3.2,10,-15,(90,160,200)),(7.6,8.5,20,(236,196,90)),(.5,15,0,(150,190,120))):
        z=float(gz(x,y));m.box(x,y,z-.1,2.6,2.0,1.5,(244,238,222),rot);a=math.radians(rot);
        for s in(-1,1):
            f=lambda px,py,pz:(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a),z+pz);m.quad(f(-1.6,0,2.5),f(1.6,0,2.5),f(1.6,s*1.35,1.3),f(-1.6,s*1.35,1.3),cc);m.quad(f(1.6,0,2.5),f(-1.6,0,2.5),f(-1.6,s*1.35,1.3),f(1.6,s*1.35,1.3),cc)
        m.box(x-.05,y-1.02,z-.1,.5,.06,1.1,(120,80,56),rot)
    return m.arr()
LIFE_=_life();IS0=isl(0.);CO=coral();BT=canoe()
WX,WY=3.,1.3
def well(m,dep,pump=False):                                  # ring wall on the surface + shaft drawn in the face
    z=float(gz(WX,WY));a=np.arange(18)*2*math.pi/18
    for r0,r1 in((.62,.62),):m.loft([[(WX+r0*math.cos(q),WY+r0*math.sin(q),z-.1) for q in a],[(WX+r1*math.cos(q),WY+r1*math.sin(q),z+.62) for q in a]],(206,196,184));m.loft([[(WX+.62*math.cos(q),WY+.62*math.sin(q),z+.62) for q in a],[(WX+.48*math.cos(q),WY+.48*math.sin(q),z+.62) for q in a]],(228,220,206));m.loft([[(WX+.48*math.cos(q),WY+.48*math.sin(q),z+.62) for q in a],[(WX+.48*math.cos(q),WY+.48*math.sin(q),z-.2) for q in a]],(70,80,84))
def shaft(c,v,t,d,fill=1.,bad=0.):                           # open shaft on the cut face below the ring
    if d<=0:return
    z0=float(gz(WX,0));x0,x1=WX-.48,WX+.48;a,b,e,f=v(x0,-.06,z0),v(x1,-.06,z0),v(x1,-.06,z0-d),v(x0,-.06,z0-d);poly(c,[a[:2],b[:2],e[:2],f[:2]],(52,48,46),.96);top=.36
    if z0-d<top and fill>0:
        h=mix(z0-d,top,fill);q=[v(x0,-.07,h)[:2],v(x1,-.07,h)[:2],e[:2],f[:2]];poly(c,q,tuple(int(mix(p,w,bad)) for p,w in zip((80,236,212),(40,104,190))),.95);gline(c,q[:2],(236,255,250),5,1)
    for p,q in((a,f),(b,e)):path(c,[p[:2],q[:2]]);c.set_line_width(9);rgb(c,(214,204,190),1);c.stroke()
def base(t,extra=(),y0=0.,I=None,w=True):
    A=[IS0 if I is None else I,CO if y0==0 else None,sea_(t,y0),LIFE_,moved(BT,-22+.5*math.sin(t*.5),9,.1+.05*math.sin(t*2),70)]
    if w:m=Mesh();well(m,1);A.append(m.arr())
    return join(*A,*extra)
def folk(t,arm=.6,pull=True):
    m=Mesh();z=float(gz(WX+1.0,WY));pman(m,WX+1.05,WY,z,(220,60,110),ph=.2,face=180,arm=arm+(.3*math.sin(t*3) if pull else 0),hat=False);return m.arr()
def tagl(c,v,s,x,z,t,a,b,col=WH,q=58):p=v(x,-.05,z);lay(c,s,q,clip(p[0],60+q*len(s)*.34,W-60-q*len(s)*.34),p[1],t,a,b,0,.97)
def HOOK(t):
    u=S(t,0,1.9);w=S(t,1.9,CUT[0]);v=V3((mix(mix(-6,0,u),1.5,w),mix(mix(-44,-32,u),-17,w),mix(mix(24,9,u),3.2,w)),(0,mix(mix(5,2,u),0,w),mix(mix(-1,-1.2,u),-1.3,w)),1180,mix(1100,1060,w));f=v.draw(base(t,(folk(t),)),DK,t,sb=(0,8,40),rock=2.);c=ctx(f);frontsea(c,v,t);salt(c,v,t,S(t,.3,1.2));k=S(t,1.9,2.5);lens(c,v,t,k,k);shaft(c,v,t,1.9);L2(c,'SALT WATER|ALL AROUND...',t,.05,1.95,WH);L2(c,'SWEET WATER|INSIDE!',t,2.05,CUT[0],CYN)
    tagl(c,v,'SALT',-20 if t<2 else -8,-1.4 if t<2 else -7.5,t,.3,CUT[0],(170,210,255),64);t>2.3 and tagl(c,v,'SWEET',-4.5,-2.2,t,2.35,CUT[0],WH,64);return f,c
def MAPL(t):
    a,b=CUT[0],CUT[1];m=6.7
    if t<m:cam=zc(t,(a,76,15,42,10,0),(5.4,72.9,10.9,190,18,0),(m,72.8,10.8,215,18,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,5,.6);area(c,cam,B['LAKSHADWEEP'],CYN,.5*S(t,4.6,5.1),9,S(t,4.6,5.1));L2(c,'LAKSHADWEEP',t,a+.1,5.15,CYN,150,250);hl(c,'0 RIVERS',230,t,5.2,m,YE,y=270);tgm(c,cam,'KAVARATTI',KV,t,5.0,m,YE,52,130);return f,c
    u=S(t,m,b);d=2.1*S(t,7.7,9.3);v=V3((mix(5.5,3.6,u),mix(-9.5,-7.2,u),mix(3.4,1.9,u)),(mix(2.6,2.9,u),0,mix(.8,.5,u)),1180,1090);f=v.draw(base(t,(folk(t,.5,t>9.3),)),DK,t,sb=(0,4,24),rock=2.);c=ctx(f);frontsea(c,v,t);shaft(c,v,t,d,S(t,9.3,10.2));L2(c,'BUT DIG JUST|2 TO 3 METRES...',t,m+.1,9.45,WH);L2(c,'SWEET WATER!',t,9.55,11.15,CYN,150,250);L2(c,'WHERE DOES IT|COME FROM?',t,11.25,b,YE)
    k=S(t,8.0,9.3)*(1-S(t,9.9,10.1))
    if d>.3:z0=float(gz(WX,0));p,q=v(WX+.9,-.05,z0),v(WX+.9,-.05,z0-d);gline(c,[p[:2],q[:2]],YE,9,k)
    if t>9.5:
        g=np.random.default_rng(3)
        for i in range(10):q=(t*.8+i*.1)%1;p=v(WX-.3+.6*g.random(),-.08,-.3+.6*q);c.new_path();c.arc(p[0],p[1],6+5*g.random(),0,7);c.set_line_width(3);rgb(c,WH,.8*(1-q));c.stroke()
    return f,c
_IC={}
def CUTS(t):
    a,b=CUT[1],CUT[2];y0=mix(-24,0,S(t,13.1,14.6));u=S(t,a,b);v=V3((mix(-7,0,u),mix(-50,-32,u),mix(21,7,u)),(0,mix(2,0,u),mix(-1.5,-2.2,u)),1180,1090);k=round(y0,2);I=IS0 if k==0 else isl(k,90);f=v.draw(base(t,(),y0 if k else 0.,I,w=k==0),DK,t,sb=(0,12,44),rock=2.);c=ctx(f);frontsea(c,v,t,y0)
    if 13.1<t<14.7:P=[v(x,y0,max(0,float(gz(x,y0)))+.15)[:2] for x in np.linspace(-24,24,50)];gline(c,P,YE,9,1);P=[v(x,y0,-8)[:2] for x in(-24,24)];
    L2(c,"LET'S CUT IT|OPEN",t,a+.05,b,YE);return f,c
def MADE(t):
    a,b=CUT[2],CUT[3];r=S(t,17.9,18.8);u=S(t,a,b);v=V3((mix(-3,1,u),mix(-21,-25,u),mix(3.5,5,u)),(mix(-1,0,u),0,mix(-1.8,1.5,u)),1180,1060);f=v.draw(base(t),DK,t,sb=(0,8,34),rock=2.);c=ctx(f);frontsea(c,v,t);cloud(c,v,t,r);rainy(c,v,t,S(t,18.4,19.0));soak(c,v,t,S(t,19.1,20.0),lambda x:-1.0);L2(c,'MADE OF CORAL SAND|AND CORAL ROCK',t,a+.05,18.35,WH,116);L2(c,'RAIN SOAKS|INTO THE SAND',t,18.5,b,CYN);tagl(c,v,'CORAL SAND',-4,-.3,t,16.4,18.4,(90,64,40),54);tagl(c,v,'CORAL ROCK',-4,-5.0,t,17.2,18.4,WH,54);return f,c
def SALTY(t):
    a,b=CUT[3],CUT[4];u=S(t,a,b);k=S(t,23.0,24.6);v=V3((0,mix(-24,-27,u),mix(4,3,u)),(0,0,mix(-1,-3,u)),1180,1060);f=v.draw(base(t),DK,t,sb=(0,8,36),rock=2.);c=ctx(f);frontsea(c,v,t);salt(c,v,t,k);L2(c,'BUT BELOW?',t,a+.05,23.65,WH,160,260);L2(c,'SALTY|SEA WATER!',t,23.75,b,RE)
    if k<1:
        for s in(-1,1):
            for j in range(3):p,q=v(s*17,-.05,-2.5-3*j),v(s*(17-9*k),-.05,-2.5-3*j);arr2(c,p[:2],q[:2],20,(150,200,255),.9*math.sin(math.pi*clip(k*.97+.02)))
    tagl(c,v,'SALT',0,-6.5,t,24.0,b,WH,80);return f,c
def FLOAT(t):
    a,b=CUT[4],CUT[5];k=mix(.06,1,S(t,26.6,31.2));u=S(t,a,b);v=V3((mix(2,-1,u),mix(-25,-20,u),mix(3,2.4,u)),(0,0,mix(-1.5,-2.2,u)),1180,1060);f=v.draw(base(t),DK,t,sb=(0,8,34),rock=2.);c=ctx(f);frontsea(c,v,t);salt(c,v,t);cloud(c,v,t,1-S(t,30.5,31.5));rainy(c,v,t,.8*(1-S(t,30.3,31.0)),300);soak(c,v,t,1-S(t,30.6,31.4),lambda x:wt(x,k));lens(c,v,t,k);L2(c,'HERE IS|THE MAGIC',t,a+.05,27.4,YE);L2(c,'SWEET WATER|IS LIGHTER',t,27.5,29.2,CYN);L2(c,'SO IT FLOATS ON|SALT WATER!',t,29.3,b,YE);tagl(c,v,'SWEET',0,-2.0*k,t,28.6,b,(10,60,60),66);tagl(c,v,'SALT',0,-8.3,t,a+.2,b,WH,72);return f,c
def grainm():
    m=Mesh();g=np.random.default_rng(3);C_=[(248,236,206),(236,216,178),(250,226,206),(226,196,160),(244,206,186)];P=[]
    for i in range(5000):
        x,z,r=g.uniform(-4.2,4.2),g.uniform(-6.5,6.5),g.uniform(.30,.66)
        if all((x-a)**2+(z-b)**2>(r+q)**2*.98 for a,b,q in P):P.append((x,z,r));m.ball(x,g.uniform(-.1,.3),z,r*1.06,r*.8,r*1.04,C_[i%5],n=14,m=9,j=.16,seed=i,rot=g.uniform(0,90))
    m.quad((-9,1.2,-12),(9,1.2,-12),(9,1.2,12),(-9,1.2,12),(66,206,190),0);return m.arr()
GR_=None
def NOLAKE(t):
    global GR_
    a,b=CUT[5],CUT[6];m=36.3
    if t<m and t>34.0:
        if GR_ is None:GR_=grainm()
        u=S(t,34.0,m);v=V3((0,mix(-9.2,-7.6,u),0),(0,0,.25*u),1180,960);f=v.draw(GR_,dict(DK,sun=(-.5,-.7,.5),fog=0),t,sb=(0,0,10),rock=2.);c=ctx(f);g=np.random.default_rng(4)
        for i in range(60):a_=g.random(3);q=(t*.12+a_[1])%1;p=v(-3.5+7*a_[0],.9,-6+12*q);z=v.D[int(clip(p[1],0,H-1)),int(clip(p[0],0,W-1))]>p[2]-.6;z and (c.new_path(),c.arc(p[0],p[1],8+9*a_[2],0,7),c.set_line_width(4),rgb(c,WH,.8),c.stroke())
        L2(c,'WATER SITS BETWEEN|SAND GRAINS',t,34.1,m,YE,118);return f,c
    u=S(t,a,34.0) if t<34 else S(t,m,b);v=V3((0,-19 if t<34 else mix(-27,-23,u),2.2),(0,0,-2.0),1180,1060);f=v.draw(base(t),DK,t,sb=(0,8,34),rock=2.);c=ctx(f);frontsea(c,v,t);salt(c,v,t);lens(c,v,t)
    if t<34:L2(c,'THIS IS|NOT A LAKE',t,a+.05,34.0,WH);return f,c
    L2(c,'THICK IN|THE MIDDLE',t,36.45,38.9,CYN);L2(c,'THIN AT|THE EDGES',t,39.0,b,YE);meas(c,v,(0,-.06,.5),(0,-.06,-5.2),S(t,37.3,38.0)*(1-S(t,38.9,39.1)),RE,13)
    for s in(-1,1):meas(c,v,(s*13.2,-.06,.5),(s*13.2,-.06,-2.0),S(t,39.1,39.6),RE,11,20)
    return f,c
def pumpx():
    m=Mesh();z=float(gz(WX-1.5,WY));m.box(WX-1.9,WY,z,1.1,.7,.5,(210,60,50));m.cyl(WX-1.9,WY,z+.5,.26,.35,(60,64,72),n=12);m.tube([(WX-1.4,WY,z+.35),(WX-.5,WY,z+.95),(WX-.1,WY,z+.9),(WX-.05,WY-.2,z+.2)],.09,(70,110,190),n=8);m.tube([(WX-2.4,WY,z+.35),(WX-3.4,WY,z+.5),(WX-3.7,WY,z+.35)],.10,(70,110,190),n=8);m.box(WX-4.1,WY,z,1.0,1.0,.55,(40,90,160));return m.arr()
PX=pumpx()
def DANGER(t):
    a,b=CUT[6],CUT[7];k=S(t,42.9,45.6);u=S(t,a,b);v=V3((mix(4.5,3.2,u),mix(-17,-12.5,u),mix(2.6,1.8,u)),(mix(2.2,2.8,u),0,mix(-1.5,-1.6,u)),1180,1070);bad=S(t,45.7,46.6);f=v.draw(base(t+.012*math.sin(t*60),(PX,)),DK,t,sb=(0,6,28),rock=2.);c=ctx(f);frontsea(c,v,t);salt(c,v,t);lens(c,v,t,1-.12*k,1.,k,WX);shaft(c,v,t,1.95,1.,bad)
    if t>42.2:
        z=float(gz(WX-1.5,WY));
        for i in range(16):q=(t*1.6+i/16)%1;p=v(WX-3.7-.35*q,WY,z+.42-.25*q*q);c.new_path();c.arc(p[0],p[1],8,0,7);rgb(c,(40,104,190) if bad>.5 else (110,240,214),.9*(1-q*.5));c.fill()
    for j in range(3):
        kk_=S(t,43.2,43.9)*(1-S(t,46.0,46.4));x=WX+(j-1)*1.5;q=(t*.9)%1;p,e=v(x,-.06,-7.5+1.2*q),v(x*.4+WX*.6,-.06,-4.6+1.2*q);kk_>0 and arr2(c,p[:2],e[:2],18,(170,210,255),.9*kk_)
    L2(c,'BUT THERE IS|A DANGER',t,a+.05,42.05,WH);L2(c,'PUMP TOO|MUCH...',t,42.15,43.5,YE);L2(c,'SALT WATER|RISES!',t,43.6,46.05,RE);L2(c,'THE WELL|TURNS SALTY',t,46.15,b,RE);tagl(c,v,'SWEET',-4.0,-1.9,t,a,b,(10,60,60),56);tagl(c,v,'SALT',-2.5,-7.6,t,a,b,WH,60);return f,c
def plant():
    m=Mesh();x,y=-12.5,6.5;z=float(gz(x,y));x=-10.3;z=float(gz(x,y));m.box(x,y,z-.1,3.2,2.6,2.2,(232,238,244));m.box(x,y,z+2.1,3.4,2.8,.2,(60,120,190));m.cyl(x-.6,y-.2,z+2.3,.55,1.8,(200,208,216),n=16);m.cyl(x+.8,y,z+2.3,.40,1.2,(200,208,216),n=16);m.tube([(x-1.6,y-1,z+.5),(x-4.5,y-2.4,.35),(x-8,y-4,.25),(x-9,y-4.5,-.8)],.18,(40,110,190),n=8);m.tube([(x+1.6,y-1.0,z+.4),(x+3.6,y-2.2,z+.7),(x+5.2,y-2.2,z+.7)],.15,(70,210,190),n=8);m.cyl(x+5.9,y-2.2,z-.05,.95,1.5,(70,200,180),n=18,top=(200,255,246));return m.arr()
PL=plant()
def PLANT(t):
    a,b=CUT[7],CUT[8];u=S(t,a,b);v=V3((mix(-15,-4,u),mix(-13,-12,u),mix(6.5,4.8,u)),(mix(-9,-7,u),4.5,1.0),1180,1120);f=v.draw(base(t,(PL,)),DK,t,sb=(0,8,30),rock=2.);c=ctx(f);frontsea(c,v,t);k=S(t,50.4,51.2);z=float(gz(-10.3,6.5))
    for (A1,col) in((((-9-10.3,2.0,.1),(-18.3,2.5,.45),(-14.8,4.1,.55),(-11.9,5.5,z+.7)),(70,150,255)),(((-8.7,5.3,z+.65),(-6.7,4.1,z+.95),(-5.1,4.1,z+.95)),(110,240,214))):
        P_=[v(*q)[:2] for q in A1];k>0 and dashline(c,P_,14,col,k,30,24,-t*130)
    L2(c,'SO NOW, ON|MANY ISLANDS...',t,a+.05,50.3,WH);L2(c,'MACHINES MAKE SEA WATER|DRINKABLE TOO',t,50.4,b,CYN,106);tgv(c,v,'SEA',(-20,2,.1),t,50.8,b,(120,180,255),50,110);tgv(c,v,'DRINKING WATER',(-4.4,4.3,z+1.6),t,51.6,b,SW,44,120);return f,c
def END(t):
    a=CUT[8];r=S(t,56.6,57.4)*(1-S(t,59.9,60.5));u=S(t,a,DUR);v=V3((mix(4,-4,u),mix(-22,-38,u),mix(4,15,u)),(0,mix(0,2,u),mix(-1.5,-1.4,u)),1180,1070);f=v.draw(base(t,(folk(t),)),DK,t,sb=(0,10,40),rock=2.);c=ctx(f);frontsea(c,v,t);salt(c,v,t);lens(c,v,t);shaft(c,v,t,1.9);cloud(c,v,t,r);rainy(c,v,t,r,360);soak(c,v,t,r);L2(c,'SEA ON|ALL SIDES...',t,a+.1,56.8,WH);L2(c,'YET RAIN IS|PRECIOUS!',t,56.9,60.05,CYN);L2(c,'COULD YOU|LIVE HERE?',t,60.15,99,YE);return f,c
CUT=[3.7,12.45,15.05,21.9,25.75,32.53,40.88,48.08,54.08]
SCN=[HOOK,MAPL,CUTS,MADE,SALTY,FLOAT,NOLAKE,DANGER,PLANT,END]
