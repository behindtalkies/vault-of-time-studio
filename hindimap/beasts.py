"""Animals as 3D shapes: shark, camel, fish, old crocodile, teeth, shell. Head towards +x. from beasts import * (Short 25)"""
from people import *
def _body(P,yf,col,belly,n=14):                            # P: (x, half width, half height, z); loft with a light belly
    m=Mesh();R_=[]
    for x,w,h,z in P:a=np.arange(n)*2*math.pi/n;R_.append(np.stack([np.full(n,x),yf(x)+w*np.cos(a),z+h*np.sin(a)],1))
    R_=np.float32(R_)
    for i in range(len(R_)-1):
        A_,B_=R_[i],R_[i+1];j=np.arange(n);k=(j+1)%n;T=np.concatenate([np.stack([A_[j],A_[k],B_[k]],1),np.stack([A_[j],B_[k],B_[j]],1)]);s=np.sin((j+.5)*2*math.pi/n);c0=np.where((s>-.25)[:,None],np.float32(col),np.float32(belly))/255;m.add(T,np.concatenate([c0,c0]).astype(np.float32),0)
    return m
def shark(t,sp=5.,col=(112,126,138),belly=(222,224,220)):   # about 3 m long
    yf=lambda x:.16*math.sin(x*1.7+t*sp)*clip((1.3-x)/1.8,.12,1.3);P=[(1.55,.03,.03,.0),(1.45,.14,.11,.0),(1.25,.24,.20,.01),(.95,.31,.28,.02),(.5,.35,.34,.03),(0,.32,.32,.03),(-.5,.24,.25,.03),(-1.0,.14,.16,.04),(-1.35,.07,.09,.07),(-1.5,.04,.07,.09)];m=_body(P,yf,col,belly);f=lambda *q:m.add([[(x,yf(x)+y,z) for x,y,z in q]],col) or m.add([[(x,yf(x)+y,z) for x,y,z in q[::-1]]],col)
    f((.55,0,.33),(.10,0,.78),(.02,0,.33));f((.55,0,.33),(.45,0,.62),(.10,0,.78));f((-.62,0,.24),(-.95,0,.50),(-.98,0,.16));f((-1.38,0,.08),(-1.95,0,.62),(-1.62,0,.06));f((-1.38,0,.08),(-1.78,0,-.28),(-1.62,0,.06))
    for s in(-1,1):f((.72,.26*s,-.08),(.22,.95*s,-.30),(.30,.28*s,-.10));f((-.45,.16*s,-.14),(-.78,.42*s,-.26),(-.72,.14*s,-.12));m.ball(1.22,yf(1.22)+.215*s,.07,.035,.02,.035,(16,16,20),n=8,m=5)
    for i in range(4):x=.78-.07*i;[m.quad((x,yf(x)+.325*s,-.10),(x+.02,yf(x)+.325*s,-.10),(x+.02,yf(x)+.325*s,.12),(x,yf(x)+.325*s,.12),(70,80,92)) for s in(-1,1)]
    return m.arr()
def fish(t,ph=0,col=(244,176,60),q=.28):
    yf=lambda x:.10*math.sin(x*3+t*11+ph)*(1-x)*.6;m=_body([(1,.02,.03,0),(.7,.16,.28,0),(.2,.2,.42,0),(-.4,.12,.26,0),(-.8,.04,.08,0)],yf,col,tuple(min(255,int(k*1.15)) for k in col),8)
    for z in(.38,-.38):m.add([[(-.75,yf(-.75),0),(-1.3,yf(-1.3),z),(-1.1,yf(-1.1),0)],[(-1.1,yf(-1.1),0),(-1.3,yf(-1.3),z),(-.75,yf(-.75),0)]],col)
    m.add([[(.3,0,.4),(-.3,0,.62),(-.35,0,.25)],[(-.35,0,.25),(-.3,0,.62),(.3,0,.4)]],col);return moved(m.arr(),sc=q)
def croc(t,col=(92,104,70),belly=(190,186,140)):
    yf=lambda x:.30*math.sin(x*1.1+t*3.2)*clip((.6-x)/2.2,0,1.2);P=[(2.5,.05,.04,0),(2.1,.10,.06,0),(1.6,.13,.08,.02),(1.35,.22,.15,.05),(1.0,.22,.16,.03),(.5,.34,.24,0),(-.2,.34,.24,0),(-.8,.20,.18,0),(-1.6,.11,.16,0),(-2.5,.03,.10,.02)];m=_body(P,yf,col,belly,12)
    for s in(-1,1):
        m.ball(1.42,yf(1.42)+.13*s,.22,.05,.04,.05,(230,210,90),n=7,m=5)
        for x in(.55,-.5):m.tube([(x,yf(x)+.28*s,-.05),(x-.25,yf(x)+.60*s,-.16),(x-.52,yf(x)+.66*s,-.22+.05*math.sin(t*5+x))],[.09,.07,.05],col,n=6)
    for i in range(12):x=.9-i*.27;m.add([[(x,yf(x),.38-.02*i),(x-.12,yf(x),.24-.012*i),(x+.12,yf(x),.24-.012*i)],[(x+.12,yf(x),.24-.012*i),(x-.12,yf(x),.24-.012*i),(x,yf(x),.38-.02*i)]],(70,80,54))
    return m.arr()
def camel(t,sp=3.4,cloth=(206,44,60)):                       # about 2.2 m at the hump
    C_=(198,150,92);m=Mesh();m.ball(0,0,1.45,.95,.36,.42,C_,n=14,m=9);m.ball(-.05,0,1.86,.42,.26,.40,C_,n=12,m=8);m.ball(.72,0,1.42,.36,.28,.34,C_,n=10,m=7)
    b=.03*math.sin(t*sp*2);m.tube([(.85,0,1.42),(1.20,0,1.22),(1.48,0,1.45),(1.58,0,1.95+b),(1.62,0,2.18+b)],[.20,.16,.13,.11,.10],C_,n=8);m.ball(1.78,0,2.24+b,.27,.12,.13,C_,n=10,m=7);m.ball(2.0,0,2.18+b,.12,.09,.09,(176,128,78),n=8,m=5)
    for s in(-1,1):m.add([[(1.62,.08*s,2.32+b),(1.54,.16*s,2.44+b),(1.56,.06*s,2.30+b)],[(1.56,.06*s,2.30+b),(1.54,.16*s,2.44+b),(1.62,.08*s,2.32+b)]],C_);m.ball(1.84,.105*s,2.28+b,.025,.015,.025,(20,16,14),n=6,m=4)
    for i,(x,s) in enumerate(((.62,1),(.62,-1),(-.66,1),(-.66,-1))):
        w=math.sin(t*sp+(0,math.pi,.5,math.pi+.5)[i])*.28;k=max(0,math.cos(t*sp+(0,math.pi,.5,math.pi+.5)[i]))*.12;m.tube([(x,.2*s,1.30),(x+w*.45,.2*s,.72),(x+w,.2*s,.10+k)],[.13,.075,.055],C_,n=7);m.ball(x+w+.05,.2*s,.05+k,.12,.09,.05,(150,108,66),n=7,m=4)
    m.tube([(-.92,0,1.55),(-1.08,0,1.25),(-1.05,0,.95)],[.035,.03,.05],(150,104,62),n=5)
    a=np.linspace(-1.25,1.25,9)
    for x0,x1,cc in((-.42,.34,cloth),(-.50,-.42,(250,204,70)),(.34,.42,(250,204,70))):
        m.loft([[(x,.41*math.sin(q)*1.0,1.55+.36*math.cos(q)*(1.95 if abs(q)<.9 else 1.35)) for q in a] for x in(x0,x1)],cc,close=False)
    return m.arr()
def flat_tooth(m,x,y,z,q=1.,rot=0.,col=(52,38,32)):         # long low dome with fine ridges, as in a crushing shark
    a=math.radians(rot);ca,sa=math.cos(a),math.sin(a);R_=[]
    for i in range(13):
        u=-1+2*i/12;w=.40*(1-abs(u)**3.2)**.5+.01;h=.26*(1-abs(u)**2.6)**.5+.01;r=[]
        for j in range(15):p=math.pi*j/14;k=1+.10*(math.sin(u*26+j*2.2)>.1);X=u*1.0;Y=w*math.cos(p);Z_=h*math.sin(p)*k;r.append((x+q*(X*ca-Y*sa),y+q*(X*sa+Y*ca),z+q*Z_))
        R_.append(r)
    m.loft(R_,col,close=False)
    for b,cc in((-.16,(150,124,92)),):m.box(x,y,z+b*q,1.5*q,.62*q,.17*q,cc,rot)
def sharp_tooth(m,x,y,z,q=1.,col=(236,232,220)):
    n=12;f=lambda u:np.stack([x+q*(.50*(1-u)**.8)*np.cos(np.arange(n)*2*math.pi/n),y+q*(.14*(1-u)**.8)*np.sin(np.arange(n)*2*math.pi/n),np.full(n,z+q*1.25*u)],1);m.loft([f(u) for u in np.linspace(0,.999,9)],col);m.box(x,y,z-.28*q,1.2*q,.34*q,.30*q,(190,170,140))
def shell_(m,x,y,z,q=1.,open_=0.,col=(238,206,180)):        # clam: two ribbed halves
    for s in(1,-1):
        R_=[]
        for i in range(9):
            u=i/8;r=[]
            for j in range(19):p=math.pi*(j/18);k=1+.05*math.cos(j*math.pi);rad=u*k;X=math.cos(p)*rad;Y=math.sin(p)*rad;r.append((x+q*X,y-q*(Y-.1),z+s*q*(.42*math.sqrt(max(0,1-u*u*.98))*min(1,Y*1.8+.25)+open_*Y)))
            R_.append(r)
        m.loft(R_,col if s>0 else tuple(int(k*.88) for k in col),close=False)
