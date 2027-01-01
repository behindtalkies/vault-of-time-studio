"""People, palms, crops, boats as 3D shapes (from Short 20). from people import * after g3d"""
from g3d import *
FL=0.;SKN=(176,122,88)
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
def rice(x0,x1,y0,y1,dx=.42,dy=.5,h=.62,sd=1,gold=0.,z=0.):
    g=np.random.default_rng(sd);X,Y=np.meshgrid(np.arange(x0,x1,dx),np.arange(y0,y1,dy));X=(X+.10*g.normal(size=X.shape)).ravel();Y=(Y+.10*g.normal(size=Y.shape)).ravel();n=len(X);T=[];C_=[];c0=np.float32((.36,.68,.20))*(1-gold)+np.float32((.90,.74,.24))*gold
    for k in range(4):
        a=g.random(n)*6.3;l=h*(.75+.5*g.random(n));r=.17;b1=np.stack([X-np.sin(a)*.05,Y+np.cos(a)*.05,np.full(n,z)],1);b2=np.stack([X+np.sin(a)*.05,Y-np.cos(a)*.05,np.full(n,z)],1);tp=np.stack([X+r*np.cos(a),Y+r*np.sin(a),z+l],1);T.append(np.stack([b1,b2,tp],1));C_.append(c0*(.8+.45*g.random((n,1))))
    T=np.concatenate(T).astype(np.float32);nr=np.tile(np.float32((-.2,-.4,.9)),(len(T),1));nr/=np.linalg.norm(nr[0]);m=Mesh();m.add(T,np.concatenate(C_).clip(0,1).astype(np.float32),0,nr=nr);return m.arr()
def houseb():
    m=Mesh();X=np.linspace(-6.4,6.4,21);R_=[]
    for x in X:k=max(0,1-(abs(x)/6.5)**3);w=1.75*k**.6+.05;z0=-.35+1.15*(abs(x)/6.4)**4;e=.55+.9*(abs(x)/6.4)**4;R_.append([(x,-w,e),(x,-w*.8,z0+.3),(x,0,z0),(x,w*.8,z0+.3),(x,w,e)])
    m.loft(R_,(74,48,34),close=False);m.quad((-5,-1.5,.56),(5,-1.5,.56),(5,1.5,.56),(-5,1.5,.56),(150,110,70))
    a=np.linspace(0,math.pi,13)
    for x0,x1,hh in((-3.9,1.2,1.75),(1.5,3.9,1.5)):m.loft([[(x,1.62*math.cos(q),.75+hh*math.sin(q)) for q in a] for x in np.linspace(x0,x1,7)],(206,164,98),close=False);m.add([[(x0,1.62*math.cos(p),.75+hh*math.sin(p)),(x0,1.62*math.cos(q),.75+hh*math.sin(q)),(x0,0,.75)] for p,q in zip(a,a[1:])],(150,108,64));m.add([[(x1,1.62*math.cos(p),.75+hh*math.sin(p)),(x1,1.62*math.cos(q),.75+hh*math.sin(q)),(x1,0,.75)] for p,q in zip(a,a[1:])],(150,108,64))
    for x in(-2.8,-1.3,.2,2.6):m.box(x,-1.55,.95,.75,.14,.62,(60,40,30))
    return m.arr()
def canoe():
    m=Mesh();X=np.linspace(-2.9,2.9,15);R_=[]
    for x in X:k=max(0,1-(abs(x)/2.95)**2.6);w=.48*k**.6+.03;z0=-.15+.55*(abs(x)/2.9)**3;R_.append([(x,-w,.30+.42*(abs(x)/2.9)**2),(x,-w*.7,z0+.12),(x,0,z0),(x,w*.7,z0+.12),(x,w,.30+.42*(abs(x)/2.9)**2)])
    m.loft(R_,(92,58,38),close=False);return m.arr()
def pman(m,x,y,z,col,leg=(236,232,220),ph=0.,face=0,arm=0.,hat=True,q=1.):
    s=math.sin(ph)*.26;a=math.radians(face);fx,fy=math.cos(a),math.sin(a);V=lambda px,py,pz:(x+(px*fx-py*fy)*q,y+(px*fy+py*fx)*q,z+pz*q)
    for k in(-1,1):m.tube([V(0,.09*k,.86),V(s*k*.5,.09*k,.45),V(s*k,.10*k,.03)],.075*q,SKN,n=6)
    m.cyl(x,y,z+.50*q,.20*q,.42*q,leg,n=9,r2=.18*q);m.cyl(x,y,z+.88*q,.17*q,.55*q,col,n=9,r2=.21*q)
    for k in(-1,1):m.tube([V(0,.22*k,1.36),V(.16*arm+.04,.28*k,1.10+.10*arm),V(.42*arm+.06,.24*k,.84+.36*arm)],.052*q,SKN,n=6)
    m.cyl(x,y,z+1.40*q,.065*q,.12*q,SKN,n=6);m.ball(x,y,z+1.60*q,.13*q,.13*q,.16*q,(182,128,92),n=10,m=7);m.ball(x-fx*.02,y-fy*.02,z+1.66*q,.145*q,.145*q,.13*q,(30,24,22),n=10,m=6)
    if hat:m.cyl(x,y,z+1.68*q,.36*q,.05,(226,196,120),n=14,r2=.34*q);m.cyl(x,y,z+1.72*q,.20*q,.14*q,(216,184,106),n=12,r2=.08*q)
