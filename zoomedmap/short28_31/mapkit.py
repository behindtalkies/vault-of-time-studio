# flat maps in 3D: layered satellite pictures seen by one tilting camera, plus a real globe (used from Short 28 on)
import json
my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
class Lay:                                           # a picture in Mercator: left lon, top lat, pixels per degree
    def __init__(s,img,L0,T0,S,fe=40):
        a=cv2.imread(img) if isinstance(img,str) else img;h,w=a.shape[:2];s.S=S;s.L0=L0;s.m0=my(T0);s.P=[a]
        for _ in range(3):s.P.append(cv2.resize(s.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        m=np.zeros((h//4,w//4),np.float32);b=max(1,fe//4);m[b:-b,b:-b]=1;s.M=cv2.GaussianBlur(m,(0,0),b*.45) if fe else np.ones_like(m)
class Cam:
    def __init__(s,lo,la,z,ti=0,ro=0,D=2300,yc=.47):
        s.z=z;t,r=math.radians(ti),math.radians(ro);s.s,s.c=math.sin(t),math.cos(t);s.D=D;Y=H*yc;cr,sr=math.cos(r)*z,math.sin(r)*z;x0,y0=lo,-my(la)
        U=np.array([[cr,-sr,-cr*x0+sr*y0],[sr,cr,-sr*x0-cr*y0],[0,0,1.]]);k=s.s/D
        s.H=np.array([[1,-W/2*k,W/2],[0,s.c-Y*k,Y],[0,-k,1.]])@U
    def __call__(s,lo,la,h=0):                       # h = height above the map in screen pixels
        p=s.H@np.array([lo,-my(la),1.]);w=p[2]-h*s.c/s.D;return (p[0]+W/2*(w-p[2]))/w,(p[1]+H*.47*(w-p[2])-h*s.s)/w,1/w
def paint(cam,Ls,bg=(150,120,92),fog=.55,al=None):
    f=np.empty((H,W,4),np.uint8);f[:]=(*bg,255)
    for i,l in enumerate(Ls):
        a=1. if al is None else al[i]
        if a<=0:continue
        k=0;r=l.S/cam.z
        while r>1.6 and k<3:r/=2;k+=1
        A=np.array([[1/l.S*2**k,0,l.L0+.5*(2**k-1)/l.S],[0,1/l.S*2**k,-l.m0],[0,0,1.]]);M=cam.H@A;q=cv2.warpPerspective(l.P[k],M,(W,H),flags=cv2.INTER_CUBIC if cam.z>l.S*1.05 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=bg)
        A4=np.array([[4/l.S,0,l.L0],[0,4/l.S,-l.m0],[0,0,1.]])@np.diag([1,1,1.]);SC=np.diag([.5,.5,1.]);m=cv2.warpPerspective(l.M,SC@cam.H@A4,(W//2,H//2),flags=cv2.INTER_LINEAR);m=cv2.resize(m,(W,H))[...,None]*a
        if m.min()>.996:f[...,:3]=q
        elif m.max()>0:f[...,:3]=(f[...,:3]*(1-m)+q*m).astype(np.uint8)
    if fog and cam.s>.05:
        y=np.arange(H,dtype=np.float32);v=np.clip(((H*.47-y)/(H*.47)-.35)/.65,0,1)**1.6*fog*min(1,cam.s*1.6);f[...,:3]=(f[...,:3]*(1-v[:,None,None])+np.float32([226,206,184])*v[:,None,None]).astype(np.uint8)
    return f
def path(c,P,close=False):
    c.new_path();c.move_to(*P[0][:2]);[c.line_to(*p[:2]) for p in P[1:]]
    if close:c.close_path()
def gline(c,P,col,w=9,al=1.,close=False,core=None):   # glowing line
    if len(P)<2 or al<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,a in((w*4.2,.13),(w*2.6,.22),(w*1.55,.5)):path(c,P,close);c.set_line_width(ww);rgb(c,col,a*al);c.stroke()
    path(c,P,close);c.set_line_width(w);rgb(c,core or tuple(int(q*.35+255*.65) for q in col),al);c.stroke()
def dash(c,P,w=8,al=1.,col=(255,255,255),d=(26,20)):
    if len(P)<2 or al<=0:return
    c.set_line_cap(C.LINE_CAP_BUTT);path(c,P);c.set_dash(d);c.set_line_width(w+6);rgb(c,(10,16,28),.5*al);c.stroke();path(c,P);c.set_line_width(w);rgb(c,col,al);c.stroke();c.set_dash([])
def part(P,u):                                        # first share u of a line
    if u>=1:return P
    if u<=0:return P[:1]
    d=[0]
    for a,b in zip(P,P[1:]):d.append(d[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    L=d[-1]*u;o=[P[0]]
    for i in range(1,len(P)):
        if d[i]>=L:k=(L-d[i-1])/max(1e-12,d[i]-d[i-1]);o.append((mix(P[i-1][0],P[i][0],k),mix(P[i-1][1],P[i][1],k)));break
        o.append(P[i])
    return o
def slab(c,cam,P,h,col,al=1.,f=None,Ls=None):          # lift a piece of the map off the ground
    if h<=.5:return
    lo=[cam(*p) for p in P];hi=[cam(*p,h) for p in P]
    path(c,[(x+h*.35,y+h*.55) for x,y,_ in lo],True);rgb(c,(4,8,16),.38*al);c.fill()
    for i in range(len(P)-1):path(c,[lo[i],lo[i+1],hi[i+1],hi[i]],True);rgb(c,tuple(int(q*.55) for q in col),al);c.fill_preserve();c.set_line_width(1);c.stroke()
    if f is not None:
        c._s.flush();g=f.copy();a,b,d,e=[P[int(k*(len(P)-2)/4)] for k in range(4)];s1=np.float32([cam(*p)[:2] for p in(a,b,d,e)]);s2=np.float32([cam(*p,h)[:2] for p in(a,b,d,e)]);g=cv2.warpPerspective(f0_[0],cv2.getPerspectiveTransform(s1,s2),(W,H),flags=cv2.INTER_LINEAR)
        g[...,3]=255;g=np.ascontiguousarray(g);su=C.ImageSurface.create_for_data(memoryview(g.reshape(-1)),C.FORMAT_RGB24,W,H);path(c,hi,True);c.save();c.clip();c.set_source_surface(su);c.paint();c.restore()
f0_=[None]
_E=[np.load(f'/home/claude/v18/E{i}.npy',mmap_mode='r') for i in range(3)];_gx_,_gy_=np.meshgrid(np.arange(W)+.5-W/2,np.arange(H)+.5);_gx_=_gx_.astype(np.float32);_gy_=_gy_.astype(np.float32)
class Globe:                                         # the whole planet, seen from far away
    def __init__(s,lo,la,R,yc=.47):s.lo,s.la,s.R,s.Y=math.radians(lo),math.radians(la),R,H*yc
    def __call__(s,lo,la,h=0):
        l,p=math.radians(lo)-s.lo,math.radians(la);x=math.cos(p)*math.sin(l);y=math.cos(s.la)*math.sin(p)-math.sin(s.la)*math.cos(p)*math.cos(l);z=math.sin(s.la)*math.sin(p)+math.cos(s.la)*math.cos(p)*math.cos(l);k=s.R*(1+h);return W/2+x*k,s.Y-y*k,z
    def draw(s,bright=1.16):
        x,y=_gx_/s.R,(s.Y-_gy_)/s.R;r2=x*x+y*y;z=np.sqrt(np.maximum(0,1-r2));cp,sp=math.cos(s.la),math.sin(s.la);la=np.arcsin(np.clip(y*cp+z*sp,-1,1));lo=s.lo+np.arctan2(x,z*cp-y*sp)
        i=0 if s.R>1500 else 1 if s.R>700 else 2;E=_E[i];n=60>>i;u=np.mod(np.degrees(lo)+180,360)*n-.5;v=(90-np.degrees(la))*n-.5
        if s.R>2600:
            v0,v1=max(0,int(v[r2<1].min())-3),int(v[r2<1].max())+4;u0,u1=int(u.min())-3,int(u.max())+4
            if u1-u0<21000:q=cv2.remap(np.ascontiguousarray(E[v0:v1,max(0,u0):u1]),u-max(0,u0),v-v0,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            else:q=cv2.remap(np.asarray(E),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
        else:q=cv2.remap(np.asarray(E),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
        q=np.power(q.astype(np.float32)/255,.80)*255*bright;sh=np.clip(.42+.70*z,0,1.06)[...,None];q=q*sh;e=np.clip((1-np.sqrt(r2))*s.R/1.5+.5,0,1)[...,None];rr=np.sqrt(r2);at=np.exp(-np.maximum(0,rr-1)*s.R/70.)*(rr>=1);bg=np.float32([34,20,10])*(1-_gy_[...,None]/H*.35)
        rim=np.clip((rr-.90)/.10,0,1)**2*.55;q=q*(1-rim[...,None])+np.float32([255,190,110])*rim[...,None];bg=bg+np.float32([235,150,70])*at[...,None]*.8;f=np.empty((H,W,4),np.uint8);f[...,:3]=(bg*(1-e)+q*e).clip(0,255);f[...,3]=255;return f
def zc(t,*k):                                        # camera path; zoom changes evenly by eye
    v=K(t,*[(q[0],q[1],q[2],math.log(q[3]),*(list(q[4:])+[0]*(6-len(q)))) for q in k]);return Cam(v[0],v[1],math.exp(v[2]),v[3],v[4])
def dive(t,t0,t1,A_,T,z0,z1,ti=(0,0),ro=(0,0),sl=1.0):   # zoom that keeps the target in view all the way
    u=S(t,t0,t1);z=math.exp(mix(math.log(z0),math.log(z1),u))*sl**max(0,t-t1);k=(1/z-1/z1)/(1/z0-1/z1) if t<t1 else 0;return Cam(mix(T[0],A_[0],k),mix(T[1],A_[1],k),z,mix(*ti,u),mix(*ro,u))

def zlay(img,lo,la,z,fe=60):                          # picture made of web-map tiles, centred on a place
    a=cv2.imread(img);h,w=a.shape[:2];S=256*2**z/360;return Lay(a,lo-w/2/S,math.degrees(2*math.atan(math.exp(math.radians(my(la)+h/2/S)))-math.pi/2),S,fe)
lz=lambda c,a,b:R(math.log(c.z),math.log(a),math.log(b))
BLU=(40,150,255)
def flow(c,P,t,w=12,al=1.,sp=150,u=1.):                # running water: glowing line with light moving along it
    P=part(P,u)
    if len(P)<2 or al<=0:return
    gline(c,P,BLU,w,al,core=(96,190,255));path(c,P);c.set_dash((22,64),-(t*sp)%86);c.set_line_width(w*.5);rgb(c,(255,255,255),.85*al);c.stroke();c.set_dash([])
def box(c,cam,P,h0,h1,col,al=1.):                       # upright block on the map, P = 4 corners
    a=[cam(*p,h0) for p in P];b=[cam(*p,h1) for p in P];F=[]
    for i in range(4):j=(i+1)%4;F.append((a[i][1]+a[j][1],[a[i],a[j],b[j],b[i]],.62+.2*(i%2)))
    for _,q,s_ in sorted(F,key=lambda z:z[0]):path(c,q,True);rgb(c,tuple(int(v*s_) for v in col),al);c.fill_preserve();c.set_line_width(2);rgb(c,tuple(int(v*.35) for v in col),al);c.stroke()
    path(c,b,True);rgb(c,col,al);c.fill_preserve();c.set_line_width(2);rgb(c,tuple(int(v*.35) for v in col),al);c.stroke()
def man(c,x,y,q,t,ph=0,kit=0,coat=(196,84,40)):       # a walking surveyor
    a=math.sin(t*7.5+ph);L=26*q;c.save();c.translate(x,y);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.save();c.scale(1,.32);c.new_path();c.arc(10*q,0,46*q,0,7);c.restore();rgb(c,(0,0,0),.38);c.fill()
    hy=-92*q+abs(a)*3*q;K_=[]
    def ln(P,w,col):
        for ww,cc in((w+9*q,(255,255,255)),(w,col)):yield P,ww,cc
    J=[]
    for s_ in(1,-1):J.append(([(0,hy),(s_*a*18*q+5*q,hy+46*q),(s_*a*38*q,-3*q-max(0,-s_*math.cos(t*7.5+ph))*10*q)],17*q,(52,48,62)))
    J.append(([(0,hy),(3*q,hy-62*q)],38*q,coat));J.append(([(2*q,hy-52*q),(-a*18*q,hy-22*q),(-a*22*q+14*q,hy-4*q)],12*q,tuple(int(k*.8) for k in coat)))
    for wp in(1,0):
        for P,w,col in J:path(c,P);c.set_line_width(w+(10*q if wp else 0));rgb(c,(255,255,255) if wp else col,1);c.stroke()
        c.new_path();c.arc(6*q,hy-88*q,(17+(5 if wp else 0))*q,0,7);rgb(c,(255,255,255) if wp else (226,178,142),1);c.fill();path(c,[(-20*q,hy-97*q),(34*q,hy-97*q)]);c.set_line_width((8+(10 if wp else 0))*q);rgb(c,(255,255,255) if wp else (110,72,40),1);c.stroke();path(c,[(-7*q,hy-102*q),(20*q,hy-102*q)]);c.set_line_width((18+(10 if wp else 0))*q);c.stroke()
    if kit==1:                                       # tripod on the shoulder
        for d in(-5,0,5):path(c,[(-78*q,hy-26*q+d*3*q),(48*q,hy-78*q+d*.4*q)]);c.set_line_width(5*q);rgb(c,(150,98,48),1);c.stroke()
        c.new_path();c.arc(54*q,hy-81*q,12*q,0,7);rgb(c,(214,170,60),1);c.fill()
    if kit==2:path(c,[(24*q,0),(24*q,hy-120*q)]);c.set_line_width(7*q);rgb(c,(238,238,238),1);c.stroke();[(path(c,[(24*q,-k*44*q-10*q),(24*q,-k*44*q-32*q)]),c.set_line_width(7*q),rgb(c,(220,50,40),1),c.stroke()) for k in range(5)]
    c.restore()
