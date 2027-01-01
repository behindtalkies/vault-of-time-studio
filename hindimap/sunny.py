"""The real sun for any day and Indian time: sun(day,ist), lit(cam,picture,sun), Ball = tilted Earth. From Short 01"""
from engine import *
from astral.sun import sun_declination,eq_of_time
from astral.julian import julianday,julianday_to_juliancentury as jc
from datetime import date
J0=julianday(date(2027,1,1))
def sun(day,ist):T=jc(J0+day+(ist-5.5)/24);return math.radians(sun_declination(T)),(12-(ist-5.5)-eq_of_time(T)/60)*15
JAN,JUN=0,171
def alt(lo,la,s):de,L=s;return np.degrees(np.arcsin(np.clip(np.sin(la)*math.sin(de)+np.cos(la)*math.cos(de)*np.cos(lo-math.radians(L)),-1,1)))
def shade(f,al,st=1.,soft=.55,gk=1.,ins=None):                # night is dark blue, sunrise line is golden, day is warm and bright
    d=np.clip((al+.833+soft/2)/soft,0,1);d=d*d*(3-2*d);g=np.exp(-((al+.62)/(soft*.75))**2)*.62+np.exp(-np.maximum(0,al+.7)/3.2)/(1+np.exp(np.clip(-(al+.7)/(soft*.16),-30,30)))*.20;g=g*gk
    if ins is not None:g=g*ins;d=np.where(ins>0,d,1.)
    d,g=[cv2.resize(q.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None] for q in(d,g)]
    k=np.float32([.56,.40,.33])*(1-d)+np.float32([1.0,1.04,1.10])*d;k=1+(k-1)*st;a=f[...,:3]*k+np.float32([12,5,2])*(1-d)*st+np.float32([40,150,245])*g*st;f[...,:3]=a.clip(0,255).astype(np.uint8);return f
_X,_Y=np.meshgrid(np.linspace(0,W-1,109),np.linspace(0,H-1,193))
def lit(cam,f,s,st=1.,soft=.55):
    q=np.tensordot(np.linalg.inv(cam.H),np.stack([_X,_Y,np.ones_like(_X)]),1);x=np.radians(q[0]/q[2]);y=np.arctan(np.sinh(np.radians(-q[1]/q[2])));return shade(f,alt(x,y,s),st,soft,clip(1.25-math.log(max(cam.z,70)/70)*.40,.30,1))
class Ball:                                            # planet with a tilted axis; the sun is far away on the right
    def __init__(s,ti,sp,R,cx=W/2,cy=H*.47):s.R,s.cx,s.cy=R,cx,cy;a,b=math.radians(ti),math.radians(sp);Z=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]);Y=np.array([[math.cos(b),0,-math.sin(b)],[0,1,0],[math.sin(b),0,math.cos(b)]]);s.M=Z@Y
    def __call__(s,lo,la,h=0):l,p=math.radians(lo),math.radians(la);v=s.M@np.array([math.cos(p)*math.sin(l),math.sin(p),math.cos(p)*math.cos(l)])*(1+h);return s.cx+v[0]*s.R,s.cy-v[1]*s.R,v[2]
    def draw(s,sunq=1.):
        x,y=((np.arange(W)+.5)[None]-s.cx)/s.R,(s.cy-(np.arange(H)+.5)[:,None])/s.R;x,y=[q.astype(np.float32) for q in np.broadcast_arrays(x,y)];r2=x*x+y*y;z=np.sqrt(np.maximum(0,1-r2));v=np.stack([x,y,z],-1)@s.M.astype(np.float32);la=np.degrees(np.arcsin(v[...,1].clip(-1,1)));lo=np.degrees(np.arctan2(v[...,0],v[...,2]));E=globe_maps()[1 if s.R>700 else 2];n=E.shape[1]/360
        q=cv2.remap(np.asarray(E),(np.mod(lo+180,360)*n-.5).astype(np.float32),((90-la)*n-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32);q=255*(q/255)**.8*1.15;rr=np.sqrt(r2);q*=np.clip(.55+.55*z,0,1.05)[...,None]
        d=np.clip((x+.012)/.05,0,1)[...,None];g=np.exp(-((x-.008)/.028)**2)[...,None]*.5*np.clip(z*3,0,1)[...,None];k=np.float32([.52,.36,.29])*(1-d)+np.float32([1,1.04,1.1])*d;q=q*(1+(k-1)*sunq)+np.float32([40,150,245])*g*sunq
        e=np.clip((1-rr)*s.R/1.5+.5,0,1)[...,None];at=np.exp(-np.maximum(0,rr-1)*s.R/60)*(rr>=1)*np.clip(.35+.8*x,.12,1);bg=np.float32([30,17,9])+np.float32([235,150,70])*at[...,None]*.8;sg=np.clip((x*s.R+s.cx)/W,0,1)[...,None]**3;bg=bg+np.float32([30,90,150])*sg*.55*sunq
        f=np.empty((H,W,4),np.uint8);f[...,:3]=(bg*(1-e)+q*e).clip(0,255);f[...,3]=255;return f
__all__=[n for n in list(globals()) if not n.startswith('__')]
