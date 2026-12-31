"""3D helpers of the German Shorts (gl3 engine)."""
from gm import *
from gl3 import *
import gl3 as _g
G3=R3()
def tr3(m,x,z,h=4,seed=0,col=(70,112,56),y=0):
    r=np.random.default_rng(seed);m.tube((x,y,z),(x,y+h*.45,z),.16*h/4,.10*h/4,(96,72,48),n=7)
    for i in range(5):a=r.random()*6.28;m.ball((x+.14*h*math.cos(a)*(i>0),y+h*(.55+.09*i),z+.13*h*math.sin(a)*(i>0)),h*(.24-.02*i),tuple(int(v*(.85+.3*r.random())) for v in col),0,n=8)
def fir(m,x,z,h=6,seed=0,y=0):
    r=np.random.default_rng(seed);k=.85+.3*r.random();m.tube((x,y,z),(x,y+h*.3,z),.12,.1,(92,70,48),n=6)
    for i in range(3):m.tube((x,y+h*(.18+.25*i),z),(x,y+h*(.55+.225*i),z),h*(.20-.045*i),.01,tuple(int(v*k) for v in (44,88,52)),0,n=9,cap=0)
def car3(col=(200,40,40),lit=0):
    m=M3();m.box(-2.1,2.1,.35,.95,-.85,.85,col,0);m.box(-1.2,1.0,.95,1.5,-.75,.75,(60,80,100),0);m.box(-1.1,.9,1.5,1.56,-.74,.74,col,0)
    for x in(-1.35,1.35):[m.tube((x,.36,z-.1),(x,.36,z+.1),.36,.36,(28,28,30),n=10) for z in(-.8,.8)]
    m.box(2.1,2.13,.6,.8,-.7,-.35,(255,250,220),2,1.4);m.box(2.1,2.13,.6,.8,.35,.7,(255,250,220),2,1.4);m.box(-2.13,-2.1,.6,.8,-.7,.7,(230,40,30),2,1.);return m
def truck3(col=(60,110,190)):
    m=M3();m.box(-6,2.6,1.1,3.9,-1.2,1.2,(236,236,232),0);m.box(-6.02,2.62,1.9,2.6,-1.22,1.22,col,0);m.box(2.9,5.0,.7,3.2,-1.15,1.15,col,0);m.box(4.2,5.03,1.9,2.9,-1.0,1.0,(70,90,110),0);m.box(-6,5,.6,1.1,-1.,1.,(50,50,54),0)
    for x in(-5,-3.8,1.4,4.1):[m.tube((x,.5,z-.14),(x,.5,z+.14),.5,.5,(28,28,30),n=10) for z in(-1.05,1.05)]
    m.box(5.0,5.04,.8,1.05,-1.,-.6,(255,250,220),2,1.4);m.box(5.0,5.04,.8,1.05,.6,1.,(255,250,220),2,1.4);return m
WC=((236,222,196),(224,206,180),(240,232,216),(214,200,186));RC=((176,82,54),(150,74,52),(164,70,48),(190,100,66))
def house(m,x,z,ry=0,s=1.,i=0,y=0,roof=None,a=3.8,b=3.1,h=2.9,rh=1.9):
    q=M3();w=WC[i%4];r=roof or RC[(i*3)%4];q.box(-a,a,0,h,-b,b,w,4,1.4);A,B_=a+.4,b+.45;c1,c2=(-A,h+rh,0),(A,h+rh,0);P_=[(-A,h-.05,-B_),(A,h-.05,-B_),(A,h-.05,B_),(-A,h-.05,B_)]
    q.quad(P_[3],P_[2],c2,c1,r,4,.8);q.quad(P_[1],P_[0],c1,c2,r,4,.8);q.add([(-a,h,-b),(-a,h,b),(-a,h+rh*.92,0)],(-1,0,0),w,4,1.);q.add([(a,h,b),(a,h,-b),(a,h+rh*.92,0)],(1,0,0),w,4,1.)
    for px in np.linspace(-a*.62,a*.62,3):[q.box(px-.5,px+.5,.9+2.6*k,2.1+2.6*k,b-.02,b+.03,(80,110,140),0) for k in range(max(1,int(h//2.7)))]
    m.join(q,x,y,z,ry=ry,q=s)
def cam3(t,*k):v=K(t,*[(q[0],*q[1],*q[2],q[3]) for q in k]);return tuple(v[:3]),tuple(v[3:6]),v[6]
def poly3(m,L,r,col,k=0,u=1.,n=8,z=None):               # tube through points
    for a,b in zip(L,L[1:]):m.tube(a,b,r,r,col,k,u,n=n)
def along(L,u):                                         # point at share u of a polyline (any dimension)
    L=np.asarray(L,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];s=u*d[-1];i=min(len(L)-2,int(np.searchsorted(d,s,'right')-1));return L[i]+(L[i+1]-L[i])*(s-d[i])/max(1e-9,d[i+1]-d[i])
