# LA bank set: bank with an open front, vault, tunnel and storm drain
exec(open('/home/claude/lib52.py').read());sys.path.insert(0,'/home/claude')
from gl3 import *
G3=R3();YT=-6.2;XD=-19.;XV=13.5;RD=2.0;RT=.95                     # tunnel depth, drain x, vault hole x, sizes
SUN=dict(sun=(.35,.75,.65));SOIL=(150,106,68)
def earth(m,x0=-90,x1=90,y0=-46,z0=-70,col=SOIL,u=1.,top=1):
    m.quad((x0,y0,0),(x1,y0,0),(x1,-.12,0),(x0,-.12,0),col,1,u)
def street(m,seed=3,skip=(4,25)):                          # road along x behind the cut, pavement, buildings and palms
    m.box(-90,90,-.12,0,-3.2,0,(168,166,160),4,1.2);m.box(-90,90,-.14,-.02,-15.,-3.2,(74,76,82),3) if 0 else None
def bankm(col=(226,206,170),trim=(150,62,44),cut=1):       # building x 6..22, z -13..-.6, front removed when cut
    m=M3();x0,x1,z0,z1,h=6,22,-13,-.35,7.2;w=.35
    m.box(x0,x1,-.5,0,z0,z1,(150,148,142),4,1.);m.box(x0,x1,h,h+.5,z0-.3,z1+.3,trim,4,2.);m.box(x0-.2,x1+.2,h+.5,h+.9,z0-.4,z1+.4,tuple(int(v*.8) for v in trim),4,2.)
    m.box(x0,x1,0,h,z0,z0+w,col,4,2.);m.box(x0,x0+w,0,h,z0,z1,col,4,2.);m.box(x1-w,x1,0,h,z0,z1,col,4,2.);m.box(x0+w,x1-w,3.7,3.95,z0+w,z1-.1,(206,200,188),4,2.)
    m.box(10.,10.4,0,3.7,z0+w,z1-.1,(116,122,132),4,1.);m.box(17.6,18.,0,3.7,z0+w,z1-.1,(116,122,132),4,1.)            # vault walls
    m.box(x0+w,10.,0,.04,z0+w,z1-.1,(150,96,64),4,1.);m.box(18.,x1-w,0,.04,z0+w,z1-.1,(150,96,64),4,1.);m.box(10.4,17.6,0,.03,z0+w,z1-.1,(112,114,120),4,1.)
    for k in range(3):m.box(6.8+k*1.05,7.5+k*1.05,0,1.15,-5.2,-4.4,(120,76,46),4,1.)
    m.box(6.6,9.6,1.15,1.25,-5.4,-4.2,(90,56,36),4,1.);[m.box(19.+i*1.3,19.9+i*1.3,0,.8,-7.,-6.,(110,72,44),4,1.) for i in range(2)]
    for i in range(7):m.box(6.6+i*2.2,7.9+i*2.2,4.6,6.4,z0+w,z0+w+.05,(150,190,214),2,.8)
    return m
def boxesm(op=0,seed=5):                                    # wall of safe deposit boxes at the back of the vault; op = how many are open
    m=M3();r=np.random.default_rng(seed);o=r.permutation(16*9);z=-7.
    m.box(10.4,17.6,0,3.7,z-.3,z,(96,100,108),4,1.);P={int(q) for q in o[:op]}
    for i in range(16):
        for j in range(9):
            x,y=10.62+i*.435,.32+j*.36
            if i*9+j in P:m.box(x,x+.38,y,y+.30,z+.005,z+.01,(16,16,20),2,.6);m.box(x-.02,x,y,y+.30,z,z+.36,(196,170,104),4,1.)
            else:m.box(x,x+.38,y,y+.30,z,z+.05,(206,184,126),4,1.);m.box(x+.29,x+.33,y+.12,y+.18,z+.05,z+.08,(70,60,40),0)
    return m
HOLE=(XV,-1.5,.68,1)
hr=lambda a:.68*(.92+.11*math.sin(3*a+1)+.07*math.sin(7*a))
def floorh(m,x=XV,z=-1.5,broken=1):                        # a real hole: broken concrete edge and the shaft below (draw with fh=HOLE)
    A_=np.linspace(0,2*math.pi,49);f=lambda a,k,y:(x+hr(a)*k*math.cos(a),y,z+hr(a)*k*math.sin(a))
    for i,(a,b) in enumerate(zip(A_,A_[1:])):
        c=172+18*math.sin(i*2.7);m.quad(f(a,1,.031),f(b,1,.031),f(b,.95+.04*math.sin(i*5),-.46),f(a,.95+.04*math.sin(i*5),-.46),(c,c*.97,c*.92),0);m.quad(f(a,.94,-.46),f(b,.94,-.46),f(b,.90,-3.2),f(a,.90,-3.2),(112,76,48),1,.5);m.quad(f(a,1.0,.034),f(b,1.0,.034),f(b,1.05+.05*math.sin(i*3.1),.034),f(a,1.05+.05*math.sin(i*3.1),.034),(200,196,188),0)
    m.quad((x-.7,-3.2,z-.7),(x+.7,-3.2,z-.7),(x+.7,-3.2,z+.7),(x-.7,-3.2,z+.7),(22,15,10),0)
    for q in(-.17,.17):m.box(x+q-.022,x+q+.022,-3.1,.35,z-.50,z-.46,(190,140,82),0)
    for y in np.arange(-3.,.35,.3):m.box(x-.17,x+.17,y-.02,y+.02,z-.495,z-.465,(206,158,98),0)
    if broken:
        k=np.random.default_rng(9)
        for i in range(46):
            a=k.random()*6.28;d=.68*(1.12+1.0*k.random()**2);s_=.02+.085*k.random()**1.7;q=M3();n=5+int(k.integers(3));R_=[s_*(.7+.6*k.random()) for _ in range(n)];T_=[(R_[j]*math.cos(j*6.283/n),s_*.8*k.random()+s_*.35,R_[j]*math.sin(j*6.283/n)) for j in range(n)];g=130+50*k.random()
            for j in range(n):
                p0,p1=T_[j],T_[(j+1)%n];q.add([(0,s_*1.3,0),p0,p1],np.cross(np.subtract(p1,(0,s_*1.3,0)),np.subtract(p0,(0,s_*1.3,0)))*-1/ (s_*s_+1e-6)*.5,(g,g*.97,g*.92),0);w0,w1=(p0[0]*1.15,-.01,p0[2]*1.15),(p1[0]*1.15,-.01,p1[2]*1.15);q.quad(w0,w1,p1,p0,(g*.8,g*.78,g*.74),0)
            m.join(q,x+d*math.cos(a),.03,z+d*math.sin(a),ry=a*3)
def city3(seed=2,skip=((3,25),),n=17,bright=1.):            # street furniture behind and beside the bank
    m=M3();r=np.random.default_rng(seed);m.box(-95,95,-.12,0,-13.5,0,(172,170,164),4,1.5);m.box(-95,95,-.14,.02,-24,-13.5,(66,68,74),3);[m.box(x,x+2.4,.02,.035,-18.9,-18.65,(236,214,120),0) for x in range(-90,90,5)]
    m.box(-95,95,-.12,0,-90,-24,(150,148,140),4,1.5);C_=((214,196,168),(190,150,120),(170,178,190),(206,186,150),(150,120,104),(196,204,210))
    x=-88
    while x<88:
        w=7+7*r.random();h=5+13*r.random()**2;c=C_[int(r.integers(6))]
        m.box(x,x+w-.8,0,h,-38-6*r.random(),-26,c,7,2.4);m.box(x-.1,x+w-.7,h,h+.4,-44,-25.9,tuple(int(v*.7) for v in c),0);x+=w
    x=-90
    while x<90:
        w=6+6*r.random();h=4+7*r.random();c=C_[int(r.integers(6))]
        if not any(a-w<x<b for a,b in skip):m.box(x,x+w-.6,0,h,-12.5,-2.2,c,7,2.2);m.box(x-.1,x+w-.5,h,h+.35,-12.6,-2.1,tuple(int(v*.7) for v in c),0)
        x+=w
    for x in range(-84,90,14):
        if any(a-1<x<b+1 for a,b in skip):continue
        h=8+3*r.random();m.tube((x,0,-1.2),(x+.4,h,-1.2),.20,.13,(140,112,84),n=8)
        for a in np.linspace(0,6.28,10)[:-1]:e=(x+.4+2.1*math.cos(a),h-.7,-1.2+2.1*math.sin(a));p=(x+.4+1.1*math.cos(a),h+.45,-1.2+1.1*math.sin(a));o=(-.30*math.sin(a),0,.30*math.cos(a));b=(x+.4,h,-1.2);m.quad(b,np.add(p,o),e,np.subtract(p,o),(70,128,60),0)
    return m
def car3(col=(200,40,40),lit=0):
    m=M3();m.box(-2.1,2.1,.35,.95,-.85,.85,col,0);m.box(-1.2,1.0,.95,1.5,-.75,.75,(60,80,100),0);m.box(-1.1,.9,1.5,1.56,-.74,.74,col,0)
    for x in(-1.35,1.35):[m.tube((x,.36,z-.1),(x,.36,z+.1),.36,.36,(28,28,30),n=12) for z in(-.8,.8)]
    m.box(2.1,2.13,.6,.8,-.7,-.35,(255,250,220),2,1.4);m.box(2.1,2.13,.6,.8,.35,.7,(255,250,220),2,1.4);m.box(-2.13,-2.1,.6,.8,-.7,.7,(230,40,30),2,1.);return m
def atv(t=0,rider=1,col=(206,44,36)):                       # quad bike facing +x
    m=M3();m.box(-.62,.62,.52,.74,-.24,.24,col,0);m.box(.30,.80,.70,.86,-.42,.42,col,0);m.box(-.86,-.32,.72,.86,-.46,.46,col,0);m.box(-.40,.12,.74,.94,-.17,.17,(34,34,38),0);m.tube((.42,.74,0),(.26,1.14,0),.035,.035,(50,50,54),n=6);m.tube((.26,1.14,-.38),(.26,1.14,.38),.03,.03,(30,30,32),n=6)
    for x in(-.58,.58):
        for z in(-.46,.46):
            m.tube((x,.33,z-.15),(x,.33,z+.15),.33,.33,(26,26,28),n=14);m.tube((x,.33,z-.16),(x,.33,z+.16),.15,.15,(170,170,174),n=8)
            for a in np.linspace(0,6.28,9)[:-1]:q=a-t*12;m.box(x+.33*math.cos(q)-.035,x+.33*math.cos(q)+.035,.33+.33*math.sin(q)-.035,.33+.33*math.sin(q)+.035,z-.15,z+.15,(44,44,46),0)
    m.ball((.82,.80,-.22),.08,(255,246,210),2,1.6,n=8);m.ball((.82,.80,.22),.08,(255,246,210),2,1.6,n=8)
    if rider:
        c=(40,44,58);m.tube((-.16,.94,0),(-.02,1.52,0),.17,.20,c,n=10);m.ball((-.02,1.52,0),.20,c,sy=.5)
        for z in(-.2,.2):m.tube((-.02,1.46,z),(.26,1.16,z*1.6),.06,.05,c,n=6);m.tube((-.12,.92,z*.8),(.24,.98,z*1.5),.09,.08,(60,58,70),n=6);m.tube((.24,.98,z*1.5),(.14,.58,z*1.6),.08,.07,(60,58,70),n=6)
        m.ball((.02,1.78,0),.17,(24,24,28),n=12);m.ball((.10,1.79,0),.14,(60,80,110),n=10)
    return m
def bcart(load=1.):                                         # wheelbarrow facing +x
    m=M3();c=(60,110,70);m.quad((-.35,.72,-.30),(.55,.72,-.30),(.40,.36,-.20),(-.20,.36,-.20),c);m.quad((-.35,.72,.30),(.55,.72,.30),(.40,.36,.20),(-.20,.36,.20),c);m.quad((-.20,.36,-.2),(.40,.36,-.2),(.40,.36,.2),(-.20,.36,.2),c);m.quad((-.35,.72,-.3),(-.20,.36,-.2),(-.20,.36,.2),(-.35,.72,.3),c);m.quad((.55,.72,-.3),(.40,.36,-.2),(.40,.36,.2),(.55,.72,.3),c)
    m.tube((.55,.18,-.05),(.55,.18,.05),.18,.18,(30,30,32),n=12);[m.tube((.5,.22,z),(-.95,.62,z),.025,.025,(120,84,50),n=6) for z in(-.22,.22)]
    if load>0:m.ball((.10,.66,0),.36,(128,88,56),1,.3,n=10,sy=.75*load)
    return m
def tunm(m,x0,x1,y=YT,r=RT,z=0,col=(134,94,60),props=1):   # tunnel seen in the cut: back half of a round passage, wooden props
    if x1-x0<.05:return
    m.tube((x0,y,z),(x1,y,z),r,r,col,1,.8,n=18,cap=0,inside=1,a0=0,a1=2*math.pi) if 0 else None
    t=np.linspace(math.pi/2,3*math.pi/2,13);Y=y+r*np.sin(t);Z=1.3*r*np.cos(t)
    for i in range(12):m.quad((x0,Y[i],Z[i]),(x1,Y[i],Z[i]),(x1,Y[i+1],Z[i+1]),(x0,Y[i+1],Z[i+1]),col,1,.8)
    m.box(x0,x1,y-r,y-r+.10,-1.0,-.02,(108,76,50),1,.6)
    if props:
        for x in np.arange(math.ceil(x0/2.4)*2.4,x1-.3,2.4):m.box(x-.07,x+.07,y-r,y+r*.86,-.62,-.50,(170,122,72),4,.4);m.box(x-.09,x+.09,y+r*.74,y+r*.90,-1.05,-.05,(150,104,60),4,.4)
def shaftm(m,x=XV,y0=YT,y1=-.5,r=.62):                      # shaft up to the vault floor
    t=np.linspace(0,math.pi,11);X=x+r*np.cos(t);Z=-1.7*r*np.sin(t)
    for i in range(10):m.quad((X[i],y0,Z[i]),(X[i+1],y0,Z[i+1]),(X[i+1],y1,Z[i+1]),(X[i],y1,Z[i]),(126,88,56),1,.8)
def drainm(m,x=XD,y=YT-.35,r=RD,zb=-60,water=1):            # round concrete storm drain going away from us
    m.tube((x,y,0),(x,y,zb),r,r,(150,150,146),4,1.,n=30,cap=0,inside=1);m.tube((x,y,.01),(x,y,-.02),r+.28,r+.28,(176,176,170),4,1.,n=30,cap=0)
    t=np.linspace(0,2*math.pi,31)
    for a,b in zip(t,t[1:]):m.quad((x+r*math.cos(a),y+r*math.sin(a),.012),(x+(r+.26)*math.cos(a),y+(r+.26)*math.sin(a),.012),(x+(r+.26)*math.cos(b),y+(r+.26)*math.sin(b),.012),(x+r*math.cos(b),y+r*math.sin(b),.012),(188,188,182),4,1.)
    for z in range(-4,-56,-4):m.tube((x,y,z),(x,y,z-.12),r-.03,r-.03,(104,104,102),0,n=30,cap=0,inside=1)
def H_(x1=XV,x0=XD,shaft=1.,vy=0.,y=YT,vault=1):            # openings in the cut face
    h=[((XD,YT-.35,XD,YT-.35),RD,0)] if x0 is not None else []
    if x0 is not None and x1>x0:h.append(((x0,y,max(x0,x1-RT*.5),y),RT,0))
    if shaft>0:h.append(((XV,YT+(-.0-YT)*shaft*.5,.62,abs(YT)*shaft*.5),.12,1))
    return h
base=M3();earth(base);base.quad((XD+RD,-14,-1.9),(90,-14,-1.9),(90,-.5,-1.9),(XD+RD,-.5,-1.9),(74,50,32),1,.8);base.join(city3());G3.keep('city',base);G3.keep('bank',bankm());G3.keep('bank2',bankm((196,206,216),(44,84,140)));G3.keep('bank3',bankm((214,190,180),(80,110,80)))
# ---------- one picture of the set
NIGHT=dict(sun=(-.3,.8,.5),sunc=(.16,.20,.34),amb=(.10,.13,.22),ambg=(.05,.05,.07),bg=((10,16,34),(30,40,70)))
DARK=dict(sun=(0,1,.1),sunc=(0,0,0),amb=(.13,.14,.17),ambg=(.10,.10,.115),bg=((4,5,8),(4,5,8)))
def vdoor(m,u):                                             # big round vault door, u = how far open
    a=-2.05*u;q=M3();q.tube((0,0,.22),(0,0,-.22),1.98,1.98,(150,156,166),4,1.,n=40);q.tube((0,0,.22),(0,0,.30),1.35,1.35,(182,188,198),4,1.,n=36);q.tube((0,0,.30),(0,0,.42),.34,.34,(120,124,132),0,n=20)
    for k in range(5):
        b=k*2*math.pi/5+2.6*min(1,u*3+0);q.tube((0,0,.40),(.86*math.cos(b),.86*math.sin(b),.40),.055,.055,(214,180,90),0,n=8);q.ball((.86*math.cos(b),.86*math.sin(b),.40),.10,(230,196,104),0,n=8)
    for k in range(16):b=k*math.pi/8;q.tube((1.68*math.cos(b),1.68*math.sin(b),.2),(1.68*math.cos(b),1.68*math.sin(b),.27),.09,.09,(110,114,122),0,n=8)
    hx=XV-1.98;c_,s_=math.cos(a),math.sin(a);m.join(q,hx+1.98*c_,1.95,-.36-s_*1.98,ry=a)
    m.box(10.4,XV-1.9,0,3.7,-1.05,-.62,(126,132,142),4,1.);m.box(XV+1.9,17.6,0,3.7,-1.05,-.62,(126,132,142),4,1.);n=20
    for i in range(n):
        for up in(1,-1):
            x0,x1=XV-1.9+3.8*i/n,XV-1.9+3.8*(i+1)/n;f=lambda x:math.sqrt(max(0,1.82**2-(x-XV)**2));ya,yb=1.95+up*f(x0),1.95+up*f(x1);Y=3.7 if up>0 else 0;m.quad((x0,ya,-.62),(x1,yb,-.62),(x1,Y,-.62),(x0,Y,-.62),(126,132,142),4,1.)
    return m
def cash(m,x,z,n=6,y=.04,seed=0):
    r=np.random.default_rng(seed)
    for i in range(n):dx,dz,k=(i%3)*.30,(i//3%2)*.20,i//6;a=r.normal(0,.04);m.box(x+dx+a,x+dx+.25+a,y+k*.09,y+.085+k*.09,z+dz,z+dz+.13,(108,158,104),0);m.box(x+dx+.10+a,x+dx+.15+a,y+k*.09,y+.09+k*.09,z+dz-.002,z+dz+.132,(236,226,196),0)
def lampm(m,x,y,z):m.ball((x,y,z),.09,(255,240,200),2,1.7,n=8);m.tube((x,y,z),(x,y+.3,z),.012,.012,(30,30,30),n=5)
GA=(46,50,62);PO=(38,58,120)
def gang(m,x,t,ph=0,walk=1,face=1,arm=0,y=None,z=-.55,cart=0,col=GA,hat=0,load=1,lamp=0,q=.95,kneel=0,up=0,lean=0):
    y=YT-RT+.10 if y is None else y;m.join(man3(t,ph,walk,col=col,hat=hat or (22,22,26),arm=arm,lamp=lamp,kneel=kneel,brim=0,up=up),x,y,z,ry=0 if face>0 else math.pi,q=q,rz=-lean)
    if cart:m.join(bcart(load),x+face*1.05,y,z,ry=0 if face>0 else math.pi)
def tset(m,xa,xb,shaft=1,drain=1):                          # tunnel from xa to xb plus the shaft; returns openings
    h=[]
    if drain:drainm(m);h.append(((XD,YT-.35,XD,YT-.35),RD,0))
    if xb-xa>.3:tunm(m,xa,xb);h.append(((xa,YT,max(xa,xb-RT*.6),YT),RT,0))
    if shaft>0:y1=YT+(-.42-YT)*shaft;shaftm(m,y1=min(y1+.1,-.05));ladder(m,YT-RT+.1,y1-.1);h.append(((XV,(YT+y1)/2,.62,(y1-YT)/2),.10,1))
    return h
def tl(xs,p=1.):return [((x,YT+.55,-.25),(2.5*p,1.6*p,.75*p),7.5) for x in xs]
def ride(t,n=2,away=0,sp=9.,z0=-34,gap=5.5,x=0,stop=None,riders=1):   # inside the storm drain
    m=M3();drainm(m);L=[];yb=YT-.35-RD+.10
    for i in range(n):
        z=(z0-i*gap+sp*t) if not away else (z0-i*gap-sp*t)
        if stop is not None:z=stop-i*gap*.55
        if z>8 or z<-58:continue
        dx=.42*math.sin(t*1.3+i*2)*(1 if stop is None else .8);m.join(atv(t*sp*.22 if stop is None else 0,riders),XD+dx,yb+abs(.03*math.sin(t*17+i)),z,ry=math.pi/2 if away else -math.pi/2)
        L+=[((XD+dx,yb+1.0,z+(1.8 if not away else -1.8)),(1.7,1.55,1.2),17)]+([((XD+dx,yb+.9,z+1.3),(1.3,.12,.08),4)] if away else [])
        if away:m.box(XD+dx-.38,XD+dx-.18,yb+.74,yb+.86,z+.87,z+.90,(255,40,30),2,1.6);m.box(XD+dx+.18,XD+dx+.38,yb+.74,yb+.86,z+.87,z+.90,(255,40,30),2,1.6)
    return m,L

def ladder(m,y0,y1,x=XV+.30,z=-.75):
    if y1-y0<.3:return
    for q in(-.19,.19):m.box(x+q-.025,x+q+.025,y0,y1,z-.03,z+.03,(176,130,78),4,.4)
    for y in np.arange(y0+.25,y1,.32):m.box(x-.19,x+.19,y-.02,y+.02,z-.02,z+.02,(196,150,92),4,.4)
