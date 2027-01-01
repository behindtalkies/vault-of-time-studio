"""Shared bits for the Hindi Shorts from no. 24 on: labels, camera keys, river lines. from zk import *"""
from land3d import *
from g3d import *
CYN,HOT=(60,210,255),(255,120,40);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def L2(c,s,t,a,b,col=WH,q=None,y=285):
    """label that picks its own size so it always fits"""
    n=max(len(x) for x in s.split('|'));label2(c,s,q or int(min(190,1480/max(7.2,n*.94))),W/2,y,t,a,b,col)
def kk(t,*K):
    for (a,*p),(b,*q) in zip(K,K[1:]):
        if t<=b:u=S(t,a,b);return [mix(x,y,u) for x,y in zip(p,q)]
    return list(K[-1][1:])
def tgm(c,cam,s,p,t,a,b,col=YE,q=58,h=130,dx=0):tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
def tgv(c,v,s,p,t,a,b,col=YE,q=56,h=120,dx=0):
    P_=v(*p)
    if P_:tag3d(c,lambda *_:P_,s,(0,0,0),t,a,b,col,q,h,dx)
def meas(c,v,p,q,u,col=RE,w=13,tick=26):                  # measuring line between two 3D points
    a,b=v(*p),v(*q)
    if u<=0 or not a or not b:return
    x,y=mix(a[0],b[0],u),mix(a[1],b[1],u);gline(c,[a[:2],(x,y)],col,w);d=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2
    for X,Y in(a[:2],(x,y)):path(c,[(X-tick*math.cos(d),Y-tick*math.sin(d)),(X+tick*math.cos(d),Y+tick*math.sin(d))]);c.set_line_width(w*.75);rgb(c,col,1);c.stroke()
def note(c,t,a,b,s='Simple drawing, heights exaggerated'):lay(c,s,38,W/2,H-150,t,a,b,0,.85)
def arr2(c,p,q,w,col,al=1.):                              # fat arrow in the picture plane
    an=math.atan2(q[1]-p[1],q[0]-p[0]);path(c,[p,(q[0]-w*1.2*math.cos(an),q[1]-w*1.2*math.sin(an))]);c.set_line_width(w);rgb(c,col,al);c.stroke();path(c,[(q[0]+w*1.1*math.cos(an),q[1]+w*1.1*math.sin(an)),(q[0]-w*1.5*math.cos(an)-w*1.4*math.sin(an),q[1]-w*1.5*math.sin(an)+w*1.4*math.cos(an)),(q[0]-w*1.5*math.cos(an)+w*1.4*math.sin(an),q[1]-w*1.5*math.sin(an)-w*1.4*math.cos(an))]);c.close_path();rgb(c,col,al);c.fill()
def dashline(c,P,w,col,al=1.,on=26,off=18,ph=0.):path(c,P);c.set_dash([on,off],ph);c.set_line_width(w);rgb(c,col,al);c.stroke();c.set_dash([])
__all__=[n for n in list(globals()) if not n.startswith('__')]
