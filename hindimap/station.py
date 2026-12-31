# Railway platform in simple 3D: coaches that can be moved, crowds, a gate and stairs in the middle
from engine import *
RED_,SLP,ACC=(226,44,48),(52,110,200),(255,196,40)
L_,WX,ZF,ZR=12.0,2.6,.9,5.1;GAP=12.7;N_=22;MID=GAP*N_/2         # stylised: short wide coaches
KIND='GG'+'S'*6+'A'*8+'S'*4+'GG'                                # front to back (front = far end)
class V3:
    def __init__(s,cx,cy,cz,yaw,f,hor):s.cx,s.cy,s.cz,s.f,s.hor=cx,cy,cz,f,hor;y=math.radians(yaw);s.s,s.c=math.sin(y),math.cos(y)
    def __call__(s,x,y,z=0.):
        a,b=x-s.cx,y-s.cy;d=a*s.s+b*s.c;r=a*s.c-b*s.s
        return None if d<2 else (W/2+r/d*s.f,s.hor-(z-s.cz)*s.f/d,d)
    def dep(s,x,y):return (x-s.cx)*s.s+(y-s.cy)*s.c
def quad(c,v,q,col,al=1.,fog=1.):
    P=[v(*p) for p in q]
    if any(p is None for p in P):return
    if max(p[0] for p in P)<-60 or min(p[0] for p in P)>W+60 or max(p[1] for p in P)<-60 or min(p[1] for p in P)>H+60:return
    path(c,[p[:2] for p in P],True);rgb(c,col,al);c.fill_preserve();c.set_line_width(1);rgb(c,col,al*.8);c.stroke()
def strip(c,v,x0,x1,y0,y1,z,col,al=1.):                           # ground strip, cut cleanly where it passes under the camera
    Q=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];o=[];N=max(2.6,v.cz*v.f/14000)
    for p,q in zip(Q,Q[1:]+Q[:1]):
        a,b=v.dep(*p)-N,v.dep(*q)-N
        if a>=0:o.append(p)
        if (a>=0)!=(b>=0):u=a/(a-b);o.append((mix(p[0],q[0],u),mix(p[1],q[1],u)))
    P=[v(x,y,z) for x,y in o]
    if len(P)>2 and all(P):path(c,[(clip(p[0],-3e4,3e4),p[1]) for p in P],True);rgb(c,col,al);c.fill()
R9=np.random.default_rng(21)
TRE=[(R9.choice([-1,1])*1.,R9.random(),R9.random(),R9.random()) for _ in range(90)]
def mulc(a,k):return tuple(int(clip(v*k,0,255)) for v in a)
def ground(c,v,t):
    g=C.LinearGradient(0,max(-200,v.hor),0,H);g.add_color_stop_rgb(0,.70,.80,.62);g.add_color_stop_rgb(1,.46,.62,.36);c.set_source(g);c.rectangle(0,max(0,v.hor),W,H);c.fill()
    if v.hor>0:g=C.LinearGradient(0,0,0,v.hor);g.add_color_stop_rgb(0,.09,.30,.60);g.add_color_stop_rgb(1,.60,.80,.93);c.set_source(g);c.rectangle(0,0,W,v.hor+2);c.fill()
    strip(c,v,-16,4.2,-80,420,0,(150,138,126));
    for x in(-11.5,0.):
        for y in range(-60,420,3):
            if v.dep(x,y)>3 and v.dep(x,y)<1200:quad(c,v,[(x-2.1,y,.05),(x+2.1,y,.05),(x+2.1,y+.9,.05),(x-2.1,y+.9,.05)],(104,90,82))
        for s in(-1.25,1.25):strip(c,v,x+s-.14,x+s+.14,-80,420,.25,(206,208,216))
    strip(c,v,3.9,27,-14,300,1.1,(206,198,188));quad(c,v,[(3.9,-14,0),(27,-14,0),(27,-14,1.1),(3.9,-14,1.1)],(150,142,134));strip(c,v,3.9,4.5,-14,300,1.12,(246,246,246));strip(c,v,5.2,5.9,-14,300,1.12,(250,206,50))
    for y in range(-14,300,9):quad(c,v,[(6.2,y,1.12),(27,y,1.12),(27,y+.22,1.12),(6.2,y+.22,1.12)],(180,172,162))
def coach(c,v,y,k,lift=0.,lab=0.,glow_=0.,x=0.,num=None):          # y = rear end of the coach
    col={'G':RED_,'S':SLP,'A':ACC,'E':(230,232,238)}[k];z=lift;a,b=y,y+L_
    if v.dep(x,b)<3:return
    if lift<.4:quad(c,v,[(x-WX-.4,a,.1),(x+WX+1.2,a,.1),(x+WX+1.2,b,.1),(x-WX-.4,b,.1)],(60,54,52),.35)
    s=1 if v.cx>x else -1;X=x+s*WX;q=lambda y0,y1,z0,z1,cc,e=.0:quad(c,v,[(X+s*e,y0,z0+z),(X+s*e,y1,z0+z),(X+s*e,y1,z1+z),(X+s*e,y0,z1+z)],cc)
    for yy in(a+2.2,a+4.,b-4.,b-2.2):
        p=v(X,yy,.55+z)
        if p:c.new_path();c.arc(p[0],p[1],.55*v.f/p[2],0,7);rgb(c,(40,40,46),1);c.fill()
    e=a if v.cy<a else None
    q(a,b,ZF,ZR,mulc(col,.94));q(a,b,ZF,ZF+.5,mulc(col,.55));q(a,b,4.55,ZR,mulc(col,1.12))
    if k=='A':q(a+1.9,b-1.9,2.5,4.1,(30,44,66));[q(a+2.1+i*2.05,a+3.9+i*2.05,2.6,4.0,(120,176,214)) for i in range(4)]
    elif k!='E':[q(a+2.1+i*1.38,a+3.1+i*1.38,2.6,3.95,(34,44,62)) for i in range(6)];
    for yy in(a+.35,b-1.6):q(yy,yy+1.25,ZF+.2,4.3,(250,244,232) if k=='G' else (228,232,240));q(yy+.18,yy+1.07,2.7,3.9,(50,66,92))
    if e is not None:quad(c,v,[(x-WX,a,ZF+z),(x+WX,a,ZF+z),(x+WX,a,ZR+z),(x-WX,a,ZR+z)],mulc(col,.72));quad(c,v,[(x-.8,a,ZF+z),(x+.8,a,ZF+z),(x+.8,a,4.4+z),(x-.8,a,4.4+z)],(56,56,64));quad(c,v,[(x-WX,a,ZR+z),(x+WX,a,ZR+z),(x+1.5,a,5.9+z),(x-1.5,a,5.9+z)],mulc(col,.66))
    for x0,z0,x1,z1,sh in((-WX,ZR,-1.5,5.9,.86),(WX,ZR,1.5,5.9,1.04),(-1.5,5.9,1.5,5.9,1.18)):quad(c,v,[(x+x0,a,z0+z),(x+x0,b,z0+z),(x+x1,b,z1+z),(x+x1,a,z1+z)],mulc(tuple(int(w*.55+232*.45) for w in col) if k!='G' else mulc(col,1.05),sh))
    for i in range(3):quad(c,v,[(x-.8,a+2+i*3.4,5.95+z),(x+.8,a+2+i*3.4,5.95+z),(x+.8,a+3.4+i*3.4,5.95+z),(x-.8,a+3.4+i*3.4,5.95+z)],mulc(col,.62))
    if num:
        p=v(x,a+6,8+z)
        if p:lay(c,str(num),clip(4.4*v.f/p[2],20,120),p[0],p[1],9,0,99,0)
def engine_(c,v,y):
    x=0.;a,b=y,y+13;s=1 if v.cx>0 else -1;X=s*2.6;col=(240,240,244);o=(238,110,36)
    q=lambda y0,y1,z0,z1,cc:quad(c,v,[(X,y0,z0),(X,y1,z0),(X,y1,z1),(X,y0,z1)],cc);q(a,b,.7,5,col);q(a,b,1.6,2.5,o);q(b-2.4,b-.6,3.2,4.4,(40,60,86))
    if v.cy<a:quad(c,v,[(-2.6,a,.7),(2.6,a,.7),(2.6,a,5),(-2.6,a,5)],mulc(col,.75))
    if v.cy>b:quad(c,v,[(-2.6,b,.7),(2.6,b,.7),(2.6,b,5),(-2.6,b,5)],o);quad(c,v,[(-2.1,b,3.1),(2.1,b,3.1),(2.1,b,4.5),(-2.1,b,4.5)],(40,60,86));[(lambda p:p and (c.new_path(),c.arc(p[0],p[1],.38*v.f/p[2],0,7),rgb(c,(255,250,214),1),c.fill()))(v(k*1.7,b+.05,2.)) for k in(-1,1)]
    quad(c,v,[(-2.6,a,5),(2.6,a,5),(2.6,b,5),(-2.6,b,5)],(206,208,214));quad(c,v,[(-1,a+3,5.1),(1,a+3,5.1),(1,b-4,5.1),(-1,b-4,5.1)],(120,124,134))
SK=[(150,100,70),(176,122,84),(120,78,54)]
def man(c,v,x,y,col,t,ph,mv=1.,bag=0,q=1.,z=1.1):
    p=v(x,y,z)
    if not p or p[2]<4 or not(-60<p[0]<W+60 and -20<p[1]<H+160):return
    k=v.f/p[2]*q;b=abs(math.sin(t*9+ph))*.18*mv
    c.save();c.translate(p[0],p[1]);c.scale(k,k)
    c.save();c.scale(1,.42);c.new_path();c.arc(.1,.1,.75,0,7);c.restore();rgb(c,(0,0,0),.26);c.fill()
    if k>9:
        a=.38*math.sin(t*9+ph)*mv;c.set_line_cap(1)
        for s in(-1,1):path(c,[(s*.2,-1.1),(s*.24,-.08+.14*max(0,s*a))]);c.set_line_width(.34);rgb(c,(46,50,70),1);c.stroke()
        for s in(-1,1):path(c,[(s*.46,-2.0-b),(s*.62,-1.25-b+s*a*.4)]);c.set_line_width(.24);rgb(c,mulc(col,.8),1);c.stroke()
    rr_(c,-.5,-2.3-b,1.0,1.4 if k>9 else 2.2,.36);rgb(c,col,1);c.fill();c.new_path();c.arc(0,-2.78-b,.46,0,7);rgb(c,SK[int(ph*7)%3],1);c.fill();c.new_path();c.arc(0,-2.9-b,.46,math.pi,0);rgb(c,(34,26,26),1);c.fill()
    if bag==1:rr_(c,-.62,-3.85-b,1.24,.62,.16);rgb(c,(150,70,50),1);c.fill()
    elif bag==2:rr_(c,.42,-1.45,.72,.86,.12);rgb(c,(70,90,160),1);c.fill()
    c.restore()
def gate(c,v,y0=MID-15,y1=MID+15):                                 # station building beside the middle of the platform
    x0,x1,h=27.5,46,11
    quad(c,v,[(x0,y0,0),(x1,y0,0),(x1,y0,h),(x0,y0,h)],(206,120,92));quad(c,v,[(x0,y0,0),(x0,y1,0),(x0,y1,h),(x0,y0,h)],(240,216,184));quad(c,v,[(x0,y0,h),(x1,y0,h),(x1,y1,h),(x0,y1,h)],(196,86,66))
    quad(c,v,[(x0-.05,MID-5,1.1),(x0-.05,MID+5,1.1),(x0-.05,MID+5,7.4),(x0-.05,MID-5,7.4)],(66,50,48));quad(c,v,[(x0-3.4,MID-6.5,8.3),(x0,MID-6.5,8.8),(x0,MID+6.5,8.8),(x0-3.4,MID+6.5,8.3)],(40,120,190))
    for k in(-11.5,8.5):quad(c,v,[(x0-.05,MID+k,3),(x0-.05,MID+k+3,3),(x0-.05,MID+k+3,6.4),(x0-.05,MID+k,6.4)],(90,150,190))
def bridge(c,v,y=MID+21,al=1.):                                    # stairs and foot bridge
    for x in(-17,19):
        for yy in(y-1.6,y+1.6):
            a,b=v(x,yy,0),v(x,yy,10)
            if a and b:path(c,[a[:2],b[:2]]);c.set_line_width(max(2,.5*v.f/a[2]));rgb(c,(96,104,120),1);c.stroke()
    n=12
    for i in range(n):
        ya=y-2-i*1.25;z=10-(i+1)*(8.9/n);quad(c,v,[(15.5,ya,z),(22,ya,z),(22,ya-1.25,z),(15.5,ya-1.25,z)],(214,218,226));quad(c,v,[(15.5,ya-1.25,z),(22,ya-1.25,z),(22,ya-1.25,z-.75),(15.5,ya-1.25,z-.75)],(150,156,170))
    quad(c,v,[(-20,y-2,10),(22,y-2,10),(22,y+2,10),(-20,y+2,10)],(206,210,220));quad(c,v,[(-20,y-2,10),(22,y-2,10),(22,y-2,11.6),(-20,y-2,11.6)],(60,130,200))
def smooth(u):u=clip(u);return u*u*(3-2*u)
