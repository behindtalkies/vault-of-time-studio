import cv2,numpy as np,cairocffi as C,json,math,re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,DUR=1080,1920,30,61.0
IN='/usr/share/fonts/opentype/inter/Inter-';BK,XB,SB=IN+'Black.otf',IN+'ExtraBold.otf',IN+'SemiBold.otf'
WH,YE,RD,OR=(255,255,255),(255,217,40),(255,70,60),(255,150,40)
clip=lambda x,a=0.,b=1.:max(a,min(b,x));R=lambda t,a,b:clip((t-a)/(b-a));E=lambda u:u*u*u*(u*(6*u-15)+10);S=lambda t,a,b:E(R(t,a,b));mix=lambda a,b,u:a+(b-a)*u
def pop(t,a,d=.26):
    u=(t-a)/d
    return 0 if u<=0 else 1 if u>=1 else 1+2.2*(u-1)**3+1.2*(u-1)**2
# ---------- surfaces ----------
KEEP=[]
def surf(bgra):
    a=bgra.astype(np.float32);a[...,:3]*=a[...,3:]/255;b=np.ascontiguousarray(a.clip(0,255).astype(np.uint8));KEEP.append(b);s=C.ImageSurface.create_for_data(memoryview(b.reshape(-1)),C.FORMAT_ARGB32,b.shape[1],b.shape[0]);return s
def shadowed(im,p=26,al=.5,dy=10,bl=10):
    h,w=im.shape[:2];o=np.zeros((h+2*p,w+2*p,4),np.float32);o[p:p+h,p:p+w]=im;sh=cv2.GaussianBlur(np.roll(o[...,3],dy,0),(0,0),bl)*al/255;a=o[...,3]/255;t=a+sh*(1-a);o[...,:3]*=(a/np.maximum(t,1e-3))[...,None];o[...,3]=t*255;return o
rd=lambda n:cv2.imread(n+'.png',-1)
def tint(im,sat,hue,val=1.):
    h=cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32);h[...,0]=(h[...,0]+hue)%180;h[...,1]*=sat;h[...,2]=np.clip(h[...,2]*val,0,255);return np.dstack([cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR),im[...,3]])
_t={}
def text(s,px,col=WH,font=XB):                 # Short 01 look: clean letters, soft shadow, no outline
    font=XB if font==BK else font;k=(s,px,col,font)
    if k not in _t:
        f=ImageFont.truetype(font,px);l,t,r,b=f.getbbox(s);p=max(36,px//3);im=Image.new('RGBA',(r-l+2*p,b-t+2*p),(0,0,0,0));sh=Image.new('L',im.size,0);ImageDraw.Draw(sh).text((p-l,p-t+max(2,px//22)),s,font=f,fill=255)
        ImageDraw.Draw(im).text((p-l,p-t),s,font=f,fill=col+(255,));a=np.array(im).astype(np.float32);sa=np.minimum(255,cv2.GaussianBlur(np.array(sh),(0,0),max(3,px/10)).astype(np.float32)*1.25);ta=a[...,3];tot=ta+sa*(1-ta/255);o=np.dstack([a[...,2],a[...,1],a[...,0]])*(ta/np.maximum(tot,1))[...,None];_t[k]=(surf(np.dstack([o,tot])),im.size[0],im.size[1],p)
    return _t[k][:3]
QT=[]
def put(c,*a,**k):QT.append((a,k))
def put_(c,s,px,x,y,t,a,b,col=WH,font=XB,wipe=False,rot=0,sc=1,out=.06):
    if not a<t<b:return
    su,w,h=text(s,px,col,font);k=(.72+.28*pop(t,a,.17))*sc;al=(1-R(t,b-out,b))*R(t,a-.01,a+.03);c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k)
    u=R(t,a,a+.22) if wipe else 1
    if u<1:c.rectangle(-w/2,-h/2,w*u,h);c.clip()
    c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(al);c.restore()
class View:
    def __init__(s,cx,cy,sp):s.cx,s.cy,s.sp=cx,cy,sp;s.k=W/sp
    def __call__(s,x,y):return (x-s.cx)*s.k+W/2,(y-s.cy)*s.k+CY
def track(K):
    T=np.array([k[0] for k in K]);P=np.array([[k[1],k[2],math.log(k[3])] for k in K]);n=len(K);M=np.zeros_like(P)
    for i in range(1,n-1):
        a=(P[i]-P[i-1])/(T[i]-T[i-1]);b=(P[i+1]-P[i])/(T[i+1]-T[i]);M[i]=np.where(a*b>0,2*a*b/np.where(a+b==0,1,a+b),0)
    M[0]=(P[1]-P[0])/(T[1]-T[0])*.6;M[-1]=(P[-1]-P[-2])/(T[-1]-T[-2])*.6
    def f(t):
        i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];u=(t-T[i])/h;p=(2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*M[i]+(3*u*u-2*u**3)*P[i+1]+(u**3-u*u)*h*M[i+1];return View(p[0],p[1],math.exp(p[2]))
    return f
def line(c,P,col,w,al=1,case=True,dash=None,off=0,tr=None):
    P=[tr(*p) for p in P] if tr else P
    if len(P)<2:return
    c.set_line_cap(C.LINE_CAP_ROUND if not dash else C.LINE_CAP_BUTT);c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc,aa in(((w+7,(8,18,34),.62*al),) if case else ())+((w,col,al),):
        c.set_dash(dash or [],off);c.set_line_width(ww);c.set_source_rgba(*[v/255 for v in cc],aa);c.move_to(*P[0])
        for p in P[1:]:c.line_to(*p)
        c.stroke()
    c.set_dash([])
def ring(c,x,y,t,a,b,col=YE,r=46,n=None):
    if not a<t<b:return
    s=pop(t,a)*(1-R(t,b-.2,b));u=((t-a)*1.1)%1;c.set_line_width(5);c.set_source_rgba(*[q_/255 for q_ in col],(1-u)*.8*s);c.arc(x,y,r*(1+u*.9)*max(s,.01),0,7);c.stroke();c.set_line_width(13);c.set_source_rgba(.03,.07,.13,.55*s);c.arc(x,y,r*max(s,.01),0,7);c.stroke();c.set_line_width(7);c.set_source_rgba(*[q_/255 for q_ in col],s);c.arc(x,y,r*max(s,.01),0,7);c.stroke()
    if n:badge(c,n,x-r*1.55,y-r*.9,s,col)
def badge(c,n,x,y,s,col=YE,r=37):
    if s<=.02:return
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgba(0,0,0,.35);c.arc(0,5,r+4,0,7);c.fill();c.set_source_rgb(*[v/255 for v in col]);c.arc(0,0,r,0,7);c.fill();f='n'+n
    if f not in _t:
        fo=ImageFont.truetype(BK,50);im=Image.new('RGBA',(90,90));ImageDraw.Draw(im).text((45,45),n,font=fo,fill=(14,26,48,255),anchor='mm');_t[f]=surf(np.array(im)[...,[2,1,0,3]])
    c.set_source_surface(_t[f],-45,-45);c.paint();c.restore()
TM=[np.eye(3)]
def tilt(f,c,p,rot=0):
    """lean the map back and turn it, with just enough zoom that no edge shows"""
    c._s.flush();q=.40*W*p;M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32([[0,0],[W,0],[W+q,H*(1+.02*p)],[-q,H*(1+.02*p)]]));a=math.radians(abs(rot));z=math.cos(a)+math.sin(a)*1.13*max(1,H*.54/(W/2)*.9)
    R3=np.vstack([cv2.getRotationMatrix2D((W/2,CY),rot,z),[0,0,1]]);M=M@R3;TM[0]=M;f=cv2.warpPerspective(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;return f,ctx(f)
ROT=lambda t,K:float(np.interp(t,[k[0] for k in K],[k[1] for k in K])) if t<=K[0][0] or t>=K[-1][0] else next(mix(a[1],b[1],.5*R(t,a[0],b[0])+.5*E(R(t,a[0],b[0]))) for a,b in zip(K,K[1:]) if a[0]<=t<=b[0])
def tm(x,y):q=TM[0]@np.array([x,y,1.]);return q[0]/q[2],q[1]/q[2]
CY=H*.46
def pic4(n):return cv2.cvtColor(cv2.imread(n+'.png'),cv2.COLOR_BGR2BGRA)
class PV:
    def __init__(s,im,cx,cy,z,dx=0,dy=0):
        k=s.k=1.25*z;h,w=im.shape[:2];s.cx=clip(cx,W/2/k,w-W/2/k);s.cy=clip(cy,H/2/k,h-H/2/k);s.dx,s.dy=dx,dy;s.im=im
    def __call__(s,x,y):return (x-s.cx)*s.k+W/2+s.dx,(y-s.cy)*s.k+H/2+s.dy
    def base(s):
        o=cv2.warpAffine(s.im,np.float32([[s.k,0,W/2-s.cx*s.k+s.dx],[0,s.k,H/2-s.cy*s.k+s.dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o[...,3]=255;return o
def grade(c,col,al,op=None):
    c.save();c.set_source_rgba(*col,al)
    if op is not None:c.set_operator(op)
    c.paint();c.restore()
VG=np.zeros((H,W,4),np.uint8);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG[...,3]=np.clip(np.clip(.34*(((xx-W/2)/(W*.62))**2+((yy-H*.46)/(H*.60))**2)-.20,0,.34)*255,0,255);VG=surf(VG)
TOPG=C.LinearGradient(0,0,0,560);TOPG.add_color_stop_rgba(0,.01,.04,.09,.42);TOPG.add_color_stop_rgba(1,.01,.04,.09,0)
def ctx(f):
    s=C.ImageSurface.create_for_data(memoryview(f.reshape(-1)),C.FORMAT_RGB24,W,H);c=C.Context(s);c._s=s;return c
import os
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
px=lambda lo,la:((lo+119)*100.,(mer(39)-mer(la))*100)
GEO=json.load(open('states.json'));G_={k:[[px(*p) for p in r] for r in v] for k,v in GEO.items()}
class Layer:
    def __init__(s,n,b,fe):
        a=cv2.imread(n+'.png');h,w=a.shape[:2];s.x0,s.y0=px(b[0],b[2]);s.x1,s.y1=px(b[1],b[3]);fx=np.minimum(np.arange(w),np.arange(w)[::-1])/fe;fy=np.minimum(np.arange(h),np.arange(h)[::-1])/fe;m=np.clip(np.minimum(fx[None],fy[:,None]),0,1);m=(m*m*(3-2*m)*255) if fe>1 else np.full((h,w),255.)
        s.L=[np.dstack([a*(m/255)[...,None],m]).astype(np.uint8)]
        for _ in range(4):s.L.append(cv2.resize(s.L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        s.w,s.h=w,h
    def draw(s,o,v,al=1):
        X0,Y0=v(s.x0,s.y0);X1,Y1=v(s.x1,s.y1)
        if X1<0 or X0>W or Y1<0 or Y0>H or al<=0:return o
        kx=(X1-X0)/s.w;ky=(Y1-Y0)/s.h;i=int(clip(math.floor(math.log2(max(1,1/kx))),0,4));q=s.L[i];p=s.w/q.shape[1];pyy=s.h/q.shape[0];a=cv2.warpAffine(q,np.float32([[kx*p,0,X0],[0,ky*pyy,Y0]]),(W,H),flags=cv2.INTER_CUBIC if kx>1.1 else cv2.INTER_LINEAR)
        if al<1:a=cv2.convertScaleAbs(a,alpha=al)
        m=a[...,3];return a if o is None or m.min()==255 else cv2.add(cv2.multiply(o,cv2.merge([255-m]*4),scale=1/255),a)
LW=Layer('L_wide',(-179,-88,74,-22),1);LH=Layer('L_hi',(-125.5,-111.5,49.2,31.7),210)
def base(v):
    o=np.full((H,W,4),(120,60,16,255),np.uint8);o=LW.draw(o,v);o=LH.draw(o,v,clip((v.k-.22)/.18));o=o.copy() if not o.flags['C_CONTIGUOUS'] else o;o[...,3]=255;return o
def path(c,v,rs):
    for r in rs:
        c.move_to(*v(*r[0]));[c.line_to(*v(*p)) for p in r[1:]];c.close_path()
rgb=lambda c,col,al:c.set_source_rgba(*[x/255 for x in col],al)
def fill(c,v,k,col,al):
    if al>0:path(c,v,G_[k] if isinstance(k,str) else k);rgb(c,col,al);c.fill()
def edge(c,v,k,col,w,al=1,case=True):
    if al<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc,a in((((w+7),(8,18,34),.55*al),) if case else ())+((w,col,al),):path(c,v,G_[k] if isinstance(k,str) else k);c.set_line_width(ww);rgb(c,cc,a);c.stroke()
def dim(c,al):
    if al>0:c.set_source_rgba(.01,.03,.08,al);c.paint()
LA,RN,SF,PO,SE,SD=[px(*p) for p in((-118.24,34.05),(-119.81,39.53),(-122.42,37.77),(-122.68,45.52),(-122.33,47.61),(-117.16,32.72))]
CAPS=[('OLYMPIA',px(-122.90,47.04)),('SALEM',px(-123.04,44.94)),('SACRAMENTO',px(-121.49,38.58)),('JUNEAU',px(-134.42,58.30)),('HONOLULU',px(-157.86,21.31))];CC=px(-119.77,39.16)
ID_=lambda x,y:(x,y)
# ---- pins and labels: drawn upright on the tilted map
def tm0(p):return tm(*p)
def pin(c,x,y,t,a,b,col=RD,s=1.):
    if not a<t<b:return
    p=pop(t,a,.26)*(1-R(t,b-.10,b));dy=-60*(1-R(t,a,a+.13))**2
    if p<=0:return
    c.save();c.translate(x,y);c.save();c.scale(1,.42);c.set_source_rgba(0,0,0,.40);c.arc(0,0,26*s*p,0,7);c.fill();c.restore();c.translate(0,dy);c.scale(s*p,s*p)
    c.new_path();c.arc(0,-74,38,math.pi*.83,math.pi*2.17);c.curve_to(22,-38,6,-18,0,0);c.curve_to(-6,-18,-22,-38,-33,-55);c.close_path()
    g=C.LinearGradient(-38,-110,38,-30);g.add_color_stop_rgb(0,*[min(1,q/255*1.12+.05) for q in col]);g.add_color_stop_rgb(1,*[q/255*.72 for q in col]);c.set_source(g);c.fill_preserve();c.set_line_width(6);c.set_source_rgb(1,1,1);c.stroke();c.arc(0,-74,14,0,7);c.set_source_rgb(1,1,1);c.fill();c.restore()
def tag(c,s_,q,x,y,t,a,b,col=WH,side=0,d=(0,0)):      # side -1: text ends left of the point, 1: starts right, 0: centred above
    f=ImageFont.truetype(XB,q);w=f.getlength(s_);cx=x+d[0]+side*(w/2+62);cy=y+d[1]-(74 if side else 168);put(c,s_,q,clip(cx,w/2+34,W-34-w/2),cy,t,a,b,col)
def vline(c,x,y0,y1,col,w=11,al=1,glow=True):
    if al<=0:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,a in(((60,.10),(34,.18)) if glow else ()):c.set_line_width(ww);rgb(c,col,a*al);c.move_to(x,y0);c.line_to(x,y1);c.stroke()
    c.set_line_width(w+8);c.set_source_rgba(.03,.07,.13,.6*al);c.move_to(x,y0);c.line_to(x,y1);c.stroke();c.set_line_width(w);rgb(c,col,al);c.move_to(x,y0);c.line_to(x,y1);c.stroke()
def arrow(c,p0,p1,u,col,w=26,al=1):
    if u<=0 or al<=0:return
    x0,y0=p0;x1,y1=mix(p0[0],p1[0],u),mix(p0[1],p1[1],u);d=math.atan2(y1-y0,x1-x0);h=w*2.5;L=math.hypot(x1-x0,y1-y0)
    if L<h*.6:return
    ex,ey=x1-h*.8*math.cos(d),y1-h*.8*math.sin(d);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    def tri(g):c.move_to(x1+g*math.cos(d),y1+g*math.sin(d));[c.line_to(x1+h*1.35*math.cos(d+q)-g*.3*math.cos(d),y1+h*1.35*math.sin(d+q)-g*.3*math.sin(d)) for q in(2.58,-2.58)];c.close_path()
    c.set_source_rgba(.03,.06,.12,.75*al);c.set_line_width(w+14);c.move_to(x0,y0);c.line_to(ex,ey);c.stroke();tri(0);c.set_line_width(16);c.fill_preserve();c.stroke();rgb(c,col,al);c.set_line_width(w);c.move_to(x0,y0);c.line_to(ex,ey);c.stroke();tri(0);c.fill()
def span(c,x0,x1,y,u,col,al=1):       # double ended measure
    m=(x0+x1)/2;arrow(c,(m,y),(x0,y),u,col,14,al);arrow(c,(m,y),(x1,y),u,col,14,al)
# ---- the imagined California: same outline, matched corner by corner, so it can hinge into the real one
def seg(P,cor,n):
    P=np.array(P[:-1] if P[0]==P[-1] else P);I=[int(np.argmin(np.hypot(*(P-np.array(q)).T))) for q in cor];N_=len(P);out=[]
    fw=sum(((b-a)%N_) for a,b in zip(I,I[1:]+I[:1]))
    if fw>N_:P=P[::-1];I=[N_-1-i for i in I]
    assert sum(((b-a)%N_) for a,b in zip(I,I[1:]+I[:1]))==N_,I
    for a,b in zip(I,I[1:]+I[:1]):
        q=np.array([P[(a+j)%N_] for j in range((b-a)%N_+1)]);L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];d=np.linspace(0,L[-1],n,endpoint=False);out.append(np.c_[np.interp(d,L,q[:,0]),np.interp(d,L,q[:,1])])
    return np.vstack(out)
def poly(cor,n):return np.vstack([np.c_[np.linspace(a[0],b[0],n,endpoint=False),np.linspace(a[1],b[1],n,endpoint=False)] for a,b in zip(cor,cor[1:]+cor[:1])])
Cc=[px(*p) for p in((-124.21,42.0),(-120,42),(-120,39),(-114.63,35.0),(-114.72,32.72),(-117.12,32.53))];nS=90
CAr=seg(G_['California'][0],Cc,nS)
CAw=poly([px(*p) for p in((-124.21,42.0),(-120.2,42),(-120.2,38.6),(-118.2,35.2),(-118.2,32.55),(-124.21,32.55))],nS)      # what people picture: a wall
CAb=poly([px(*p) for p in((-124.4,42.0),(-119.45,42),(-119.45,38.8),(-119.45,35.6),(-119.45,33.0),(-124.4,33.0))],nS)
Nc=[px(*p) for p in((-120,42),(-114.04,42),(-114.05,36.2),(-114.63,35.0),(-120,39))]
NVr=seg(G_['Nevada'][0],Nc,nS);NVb=poly([px(*p) for p in((-118.95,42),(-114.0,42),(-114.0,36),(-114.0,33.0),(-118.95,33.0))],nS)
coast=CAr[5*nS:][::-1]               # north to south
_c5=[p for p in CAr[5*nS:]]+[tuple(CAr[0])];COA=np.array(_c5)[::-1]
WC=[]
for st,lo in(('Oregon',-123.2),('Washington',-123.2)):
    P=np.array(G_[st][0]);WC.append(P)
def cutline(P,u):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];d=clip(u)*L[-1];m=L<d
    return np.vstack([P[m],[np.interp(d,L,P[:,0]),np.interp(d,L,P[:,1])]]) if d>0 else P[:1]
hinge=lambda a,b,u:a*(1-u)+b*u
ORC,WAC,NVC,CAC=(255,150,40),(38,190,170),(240,80,70),(255,217,40)
GOLD=(255,217,40);SKY=(60,160,255)
# ---- cameras (cx, cy, span in map units: 100 = one degree)
MA=track([(9.6,LA[0]+20,LA[1]-330,1060),(10.6,(LA[0]+RN[0])/2-10,LA[1]-385,1270),(12.0,(LA[0]+RN[0])/2,LA[1]-385,1215),(12.7,(LA[0]+RN[0])/2,LA[1]-385,1190)])
MB=track([(12.6,-150,-250,1750),(14.1,-60,300,1500),(15.0,LA[0]+10,LA[1]-120,900),(16.5,LA[0],LA[1]-230,980),(18.3,-110,-420,1800),(20.4,-130,-520,1900),(22.3,-110,-510,1860)])
MC=track([(22.3,LA[0],RN[1]+330,1000),(23.4,LA[0],-140,950),(24.7,LA[0],-620,1000),(26.0,LA[0],-1040,1080),(27.0,-220,-560,1830),(28.4,-235,-500,1780),(29.4,-180,60,1300)])
_T=CAw[:,1].min();MD=track([(33.9,-120,_T+600,1500),(35.6,-60,_T+640,1660),(37.3,-40,_T+645,1700),(41.05,-30,_T+630,1640)])
ME=track([(45.5,SD[0]+20,SD[1]-250,900),(46.6,SD[0]+20,SD[1]-385,1230),(48.4,SD[0]-60,SD[1]-400,1240)])
MF=track([(48.3,-160,-60,1500),(50.2,-60,30,1250),(53.4,-20,40,1180)])
MG=track([(53.3,-100,-100,1800),(54.6,-1100,-400,4200),(56.4,-1900,-560,5700),(58.80,-1880,-560,5530),(59.45,CC[0]-60,CC[1]+10,1250),(61.0,CC[0]-60,CC[1]+10,1090)])
def base_t(t,v,p):
    f=base(v);c=ctx(f);return f,c
def lean(f,c,p):return tilt(f,c,p,0)
def map_(t):
    if t<12.6:
        v=MA(t);f=base(v);c=ctx(f)
        for n in('California','Nevada'):edge(c,v,n,WH,5,.8)
        x,_=v(*RN);xl,yl=v(*LA);_,yr=v(*RN);g=R(t,10.36,10.62)
        if g>0:                                               # everything west of Reno's line stays bright, the rest dims
            c.rectangle(x,0,W,H);c.set_source_rgba(.01,.03,.08,.26*g);c.fill();vline(c,x,-20,mix(-20,H+20,E(g)),GOLD)
        g2=R(t,11.05,11.25)
        if g2>0:vline(c,xl,yl-60,mix(yl-60,-20,E(g2)),WH,7,.9,False)
        arrow(c,(xl-8,v(0,150)[1]),(x+16,v(0,150)[1]),E(R(t,11.2,11.6)),RD,24)
        pin(c,xl,yl,t,9.6,13,(90,120,160));pin(c,x,yr,t,10.24,13,RD,1.15)
        tag(c,'LA',92,xl,yl,t,10.14,12.62,WH,1);tag(c,'RENO',92,x,yr,t,10.40,12.62,GOLD,-1)
        put(c,'80+ MILES',150,W/2,215,t,11.62,12.62,YE);put(c,'FARTHER WEST',84,W/2,337,t,11.9,12.62,WH);return f,c
    if t<22.3:
        v=MB(t);f=base(v);c=ctx(f)
        for n in('California','Nevada','Oregon','Washington'):edge(c,v,n,WH,4,.65)
        xl,yl=v(*LA);u=R(t,15.45,16.4);top=mix(yl,yl-430*v.k*1.0,E(u))
        if u>0:arrow(c,(xl,yl-20),(xl,min(top,yl-60)),1,GOLD,20)
        pin(c,xl,yl,t,14.3,22.3,RD);tag(c,'LOS ANGELES',56,xl,yl,t,14.42,17.4,WH,-1)
        put(c,'TRY THIS ONE',118,W/2,265,t,12.72,14.15,YE);put(c,'STRAIGHT NORTH',106,W/2,265,t,15.62,16.7,YE);put(c,'WHICH CITY FIRST?',94,W/2,240,t,16.75,21.5,WH)
        for (p,n,a) in((SF,'SAN FRANCISCO',18.42),(PO,'PORTLAND',19.74),(SE,'SEATTLE',20.55)):
            x,y=v(*p);d=R(t,21.56,21.66);pin(c,x,y,t,a,22.4,(120,130,145) if t>21.6 else SKY,1.0+.12*math.sin(t*9)*(t<21.5));tag(c,n,60,x,y,t,a+.05,22.32,WH if t<21.6 else (190,196,205),1)
            if t>21.56+.08*(n!='SAN FRANCISCO')+.08*(n=='SEATTLE'):
                e=R(t,21.56,21.74);c.set_line_cap(C.LINE_CAP_ROUND)
                for w,col in((30,(20,10,14)),(18,RD)):c.set_line_width(w);rgb(c,col,1);c.move_to(x-46,y-120);c.line_to(x-46+92*e,y-120+92*e);c.stroke();c.move_to(x+46,y-120);c.line_to(x+46-92*e,y-120+92*e);c.stroke()
        put(c,'NONE',210,W/2,275,t,21.58,22.3,RD);return f,c
    if t<29.4:
        v=MC(t);f=base(v);c=ctx(f);xl,yl=v(*LA);tp=.95*S(t,22.4,23.2)*(1-S(t,26.2,27.0))
        for n,col,a in(('Nevada',NVC,22.92),('Oregon',ORC,24.36),('Washington',WAC,25.64)):
            z=R(t,a,a+.14);fill(c,v,n,col,(.44+.35*max(0,1-(t-a)/.45))*z*(1-.45*S(t,26.7,27.2)));edge(c,v,n,WH,4+4*z,.7+.3*z)
        edge(c,v,'California',WH,4,.7)
        N=[(22.3,-60),(22.94,-52),(23.6,-260),(24.38,-428),(25.1,-760),(25.66,-988),(26.4,-1190),(26.8,-1330)];ty=float(np.interp(t,[a for a,_ in N],[b for _,b in N]));hy=v(0,ty)[1]
        g=S(t,26.72,27.3)
        if g>0:                                               # the whole coast the line never touched
            for P in(COA,):line(c,cutline(P,g),SKY,14,1,tr=v)
            for st in('Oregon','Washington'):
                P=np.array(G_[st][0]);m=P[:,0]<px(-123.75,40)[0]
                Q=P[m];Q=Q[np.argsort(-Q[:,1])];line(c,cutline(Q,g),SKY,14,1,tr=v)
        vline(c,xl,yl,max(hy,-40),GOLD,12)
        if t<26.7:
            G=C.RadialGradient(xl,hy,0,xl,hy,90);G.add_color_stop_rgba(0,1,.97,.7,1);G.add_color_stop_rgba(1,1,.85,.2,0);c.set_source(G);c.arc(xl,hy,90,0,7);c.fill();arrow(c,(xl,hy+60),(xl,hy-46),1,GOLD,24)
        f,c=lean(f,c,tp)
        for p,n in((SF,'SAN FRANCISCO'),(PO,'PORTLAND'),(SE,'SEATTLE')):
            x,y=tm(*v(*p));pin(c,x,y,t,22.0,29.5,(150,158,170),.72)
            if t>26.7:tag(c,n,46,x,y,t,26.95,28.5,WH,-1 if n=='SAN FRANCISCO' else 1)
        put(c,'NEVADA',170,W/2,265,t,22.94,24.2,(255,120,110));put(c,'OREGON',170,W/2,265,t,24.38,25.5,(255,170,70));put(c,'WASHINGTON',138,W/2,265,t,25.66,26.66,(90,235,212))
        put(c,'MISSED THE COAST',98,W/2,255,t,27.22,28.5,YE);put(c,'WHY?',210,W/2,275,t,28.80,29.4,WH);return f,c
    if t<41.05:
        v=MD(t);f=base(v);c=ctx(f);dim(c,.18);u=S(t,34.62,35.55);wob=.05*math.sin((t-35.55)*16)*math.exp(-(t-35.55)*5) if t>35.55 else 0;P=[hinge(CAw,CAr,clip(u+wob,0,1.06))]
        fill(c,v,P,GOLD,mix(.55,.38,u)*(1-.35*S(t,36.6,37.4)));edge(c,v,'Nevada',WH,4,.45*u);edge(c,v,P,WH,8,1)
        gh=S(t,34.9,35.4)*(1-S(t,40.6,41))*.85
        x0,yT=v(*CAw[0]);xs,ys_=v(*SD);yb=v(*px(-124,32.55))[1]
        if gh>0:c.set_dash([26,20]);c.set_line_width(9);rgb(c,WH,gh);c.move_to(x0,yT);c.line_to(x0,yb+10);c.stroke();c.set_dash([])
        cu=S(t,36.3,37.5)
        if cu>0:line(c,cutline(COA,cu),RD,17,1,tr=v)
        pin(c,x0,yT,t,36.2,41.1,SKY);pin(c,xs,ys_,t,37.2,41.1,RD);tag(c,'SAN DIEGO',56,xs,ys_,t,37.36,41.0,WH,1,(-12,0))
        w=S(t,38.7,39.9)
        if w>0:arrow(c,(x0+8,ys_+52),(mix(x0+40,xs+4,w),ys_+52),1,GOLD,22)
        put(c,'THE REAL ONE',116,W/2,250,t,34.60,35.18,WH);put(c,'IT LEANS',170,W/2,265,t,35.2,36.9,YE)
        if t>39.0:put(c,str(int(round(400*E(R(t,39.0,39.7))/10)*10)),190,W/2,195,t,38.95,41.0,YE);put(c,'MILES EAST',86,W/2,322,t,39.9,41.0,WH)
        return f,c
    if t<48.35:
        v=ME(t);f=base(v);c=ctx(f);edge(c,v,'California',WH,6,.95);edge(c,v,'Nevada',WH,6,.95);xs,ys_=v(*SD);xr,yr=v(*RN)
        q=(SD[0]+420,SD[1]-420);arrow(c,(xs,ys_-6),v(*q),E(R(t,46.02,46.5)),RD,30,1-.55*S(t,47.2,47.5));gg=E(R(t,47.16,47.6));arrow(c,(xs,ys_-6),(mix(xs,xr,.93),mix(ys_,yr,.93)),gg,GOLD,34)
        pin(c,xs,ys_,t,45.5,48.4,SKY);pin(c,xr,yr,t,47.4,48.4,RD,1.2);tag(c,'RENO',84,xr,yr,t,47.45,48.35,GOLD,-1)
        xq,yq=v(*q)
        if t>46.4:put(c,'?',170,xq+10,yq-120,t,46.45,47.3,RD)
        put(c,'NORTHEAST',150,W/2,260,t,46.38,47.14,(255,110,100));put(c,'NORTHWEST',150,W/2,260,t,47.42,48.35,YE);return f,c
    if t<53.32:
        v=MF(t);f=base(v);c=ctx(f);b=S(t,50.45,51.15);dim(c,.12+.50*b)
        for n in('Oregon','Washington'):edge(c,v,n,WH,4,.6*(1-b))
        a_=1-.0*b;q=S(t,50.15,50.5)
        for A,B,col in((CAr,CAb,(36,112,232)),(NVr,NVb,NVC)):
            P=[hinge(A,B,b)];
            if b>.02:                                      # a thick wooden block: side wall, face, light edge
                h=46*b;dk=[q*.48 for q in col]
                c.save();c.translate(10,h+26*b);fill(c,v,P,(0,0,0),.35*b);c.restore()
                for j in range(int(h),0,-3):c.save();c.translate(0,j);fill(c,v,P,dk,1);c.restore()
            fill(c,v,P,col,mix(.0,1,q))
            if b>.02:
                y0=v(*px(0,42))[1];y1=v(*px(0,33))[1];c.save();path(c,v,P);c.clip();g=C.LinearGradient(0,y0,W*.4,y1);g.add_color_stop_rgba(0,1,1,1,.30*b);g.add_color_stop_rgba(.45,1,1,1,0);g.add_color_stop_rgba(1,0,0,0,.28*b);c.set_source(g);c.paint();c.set_line_join(C.LINE_JOIN_MITER);c.set_line_width(26);c.set_source_rgba(1,1,1,.30*b);path(c,v,P);c.stroke();c.restore()
            edge(c,v,P,WH,mix(5,4,b),mix(1,.75,b),b<.5)
        if b<.9:
            for p,n,a in((SF,'?',48.62),(LA,'?',48.80),(RN,'?',48.98),(PO,'?',49.16),(SE,'?',49.30),(SD,'?',49.42)):
                x,y=v(*p);wx=14*math.sin(t*7+a*30)*S(t,48.9,49.6);pin(c,x+wx,y,t,a,50.5,SKY if n else RD,.95)
        put(c,'WHERE IS EACH CITY?',84,W/2,250,t,48.72,50.1,WH)
        xc,yc=v(*px(-121.9,40.2));xn,yn=v(*px(-116.5,40.2))
        put(c,'CALIFORNIA',62,xc,yc,t,51.0,53.4,WH);put(c,'NEVADA',74,xn,yn,t,51.15,53.4,WH);put(c,'WEST',120,xc,250,t,51.4,53.32,(120,190,255));put(c,'EAST',120,xn,250,t,51.6,53.32,(255,120,110))
        x,y=v(*px(-121.9,37.3));pin(c,x,y,t,52.25,53.4,GOLD,1.05);tag(c,'LA',84,x,y,t,52.3,53.4,WH,0,(0,232));x,y=v(*px(-116.5,37.3));pin(c,x,y,t,52.5,53.4,GOLD,1.05);tag(c,'RENO?',84,x,y,t,52.55,53.4,WH,0,(0,232));return f,c
    v=MG(t);f=base(v);c=ctx(f)
    xl,yl=v(*LA);g=E(R(t,55.75,56.5))
    if g>0:c.rectangle(xl,0,W,H);c.set_source_rgba(.01,.03,.08,.50*g);c.fill();c.rectangle(0,0,xl,H);rgb(c,GOLD,.05*g);c.fill();vline(c,xl,mix(yl,-20,g),mix(yl,H+20,g),GOLD,10)
    al=clip((v.k-.4)/.3)
    for n in('California','Nevada','Oregon'):edge(c,v,n,WH,5,.8*al)
    z=S(t,58.95,59.3);fill(c,v,'Nevada',NVC,.40*z);xx=1
    s_=mix(.66,1.0,clip((v.k-.25)/.5))
    pin(c,xl,yl,t,54.0,61.3,RD,s_);tag(c,'LA',52,xl,yl,t,56.62,57.76,WH,1,(-14,20))
    for i,(n,p) in enumerate(CAPS):
        x,y=v(*p);a=57.78+.08*i;star(c,x,y,t,a,61.3 if n=='SACRAMENTO' else 59.15,WH,30)
        if xx>0:tag(c,n,52,x,y+74,t,a+.02,58.98,WH,-1 if n!='HONOLULU' and n!='JUNEAU' else 0,(14,0) if n not in('HONOLULU','JUNEAU') else (0,20))
    x,y=v(*CC);star(c,x,y,t,58.18,61.3,GOLD,mix(30,54,S(t,58.95,59.45)));tag(c,'?',84,x,y+74,t,58.26,58.98,GOLD,1,(-26,0));tag(c,'CARSON CITY',84,x,y+74,t,59.28,61.3,GOLD,0,(0,-10))
    if t>59.2:x2,y2=v(*CAPS[2][1]);tag(c,'SACRAMENTO',44,x2,y2+74,t,59.3,61.3,WH,-1,(16,0))
    put(c,'LAST ONE',170,W/2,265,t,53.92,54.55,WH);put(c,'STATE CAPITALS',106,W/2,215,t,54.75,57.76,WH);put(c,'WEST OF LA?',134,W/2,345,t,55.86,57.76,YE)
    put(c,'6',380,270,880,t,57.76,58.98,YE);put(c,'CAPITALS',72,270,1070,t,57.82,58.98,WH);put(c,'1 IN NEVADA',134,W/2,260,t,59.18,61.3,YE);return f,c
def star(c,x,y,t,a,b,col,r):
    if not a<t<b:return
    p=pop(t,a,.24)*(1-R(t,b-.12,b));u=R(t,a,a+.5)
    if u<1:c.set_line_width(6);rgb(c,col,(1-u)*.9);c.arc(x,y,r*(1+2.2*u),0,7);c.stroke()
    c.save();c.translate(x,y);c.scale(p,p);c.move_to(0,-r)
    for i in range(1,10):q=r if i%2==0 else r*.45;an=-math.pi/2+i*math.pi/5;c.line_to(q*math.cos(an),q*math.sin(an))
    c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(12);c.set_source_rgba(.03,.06,.12,.85);c.stroke_preserve();rgb(c,col,1);c.fill();c.restore()
# ---------- pictures ----------
P_={n:pic4(n) for n in('la','reno','study','paper')}
class Clip:
    def __init__(s,d,n):s.ok=os.path.isdir(d);s.d=d;s.n=len(os.listdir(d))-1 if s.ok else 0;s.c={};s.i=n
    def __call__(s,x):
        if not s.ok:return P_[s.i]
        i=int(round(clip(x,0,s.n)))
        if i not in s.c:
            if len(s.c)>3:s.c.clear()
            s.c[i]=cv2.cvtColor(cv2.imread('%s/%03d.jpg'%(s.d,i)),cv2.COLOR_BGR2BGRA)
        return s.c[i]
KL,KR,KS_=Clip('kl/la','la'),Clip('kl/reno','reno'),Clip('kl/study','study')
def view(im,cx,cy,z,dx=0,dy=0):q=im.shape[1]/1024;v=PV(im,q*cx,q*cy,z/q,dx,dy);f=v.base();return f,ctx(f),v
def panel(im,cx,cy,z,yc):       # picture point (cx,cy) placed at height yc on screen
    q=im.shape[1]/1024;k=1.25*z/q;return cv2.warpAffine(im,np.float32([[k,0,W/2-cx*q*k],[0,k,yc-cy*q*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
HAND=cv2.imread('hand_rgba.png',-1);HS=surf(HAND);_sh=np.zeros_like(HAND);_sh[...,3]=cv2.GaussianBlur(HAND[...,3],(0,0),16)*.45;HSH=surf(_sh);TIP=(514,768)
# the drawing, in paper coordinates
_y0,_y1=CAw[:,1].min(),CAw[:,1].max();_kk=760/(_y1-_y0);_xm=(CAw[:,0].min()+CAw[:,0].max())/2;pp=lambda q:(490+(q[0]-_xm)*_kk,330+(q[1]-_y0)*_kk)
_w=[pp(p) for p in CAw];_o=[_w[i] for i in range(0,5*nS)]+[_w[5*nS]]      # everything except the coast, from the north-west corner round to the south-west
_w0=[_w[5*nS+i] for i in range(nS)]+[_w[0]];_w0=_w0[::-1]                  # the coast, top to bottom
rj=np.random.default_rng(4)
def wobble(P,a=2.2):
    P=np.asarray(P,float);n=len(P);k=np.interp(np.arange(n),np.arange(0,n+14,14),rj.normal(0,a,len(np.arange(0,n+14,14))));k2=np.interp(np.arange(n),np.arange(0,n+14,14),rj.normal(0,a,len(np.arange(0,n+14,14))));return P+np.c_[k,k2]
DO,DW_=wobble(_o),wobble(_w0,1.6)
def pencil(c,v,P,col,w,al=1):
    if len(P)<2:return
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for d,ww,a in((0,w,.62),(1.3,w*.55,.5),(-1.2,w*.4,.45)):
        c.set_line_width(ww*v.k);rgb(c,col,a*al);c.move_to(*v(P[0][0]+d,P[0][1]+d));[c.line_to(*v(p[0]+d,p[1]+d)) for p in P[1:]];c.stroke()
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.05,.03,.01,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def scene(t):
    if t<4.08:
        s=960+10*math.sin(t*2)+(110*S(t,1.92,2.2)-230*S(t,2.72,3.02)+120*S(t,3.75,4.05));e=1-(1-R(t,0,1.1))**3;A=panel(KL(8+t*24),512,850,mix(1.34,1.0,e)+.13*R(t,.8,4.1),s*.62);B=panel(KR(4+t*28),512,790,mix(1.34,1.0,e)+.13*R(t,.8,4.1),s+(H-s)*.50)
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32([[0,s+70],[W,s-70],[W,H],[0,H]])],255,cv2.LINE_AA);m3=cv2.merge([m]*4);f=cv2.add(cv2.multiply(A,cv2.bitwise_not(m3),scale=1/255),cv2.multiply(B,m3,scale=1/255));f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f)
        c.set_source_rgba(0,0,0,.35);c.set_line_width(34);c.move_to(-20,s+76);c.line_to(W+20,s-66);c.stroke();c.set_source_rgb(1,1,1);c.set_line_width(16);c.move_to(-20,s+71);c.line_to(W+20,s-71);c.stroke()
        put(c,'WHICH IS',92,W/2,190,t,-.3,4.1,WH);put(c,'FARTHER WEST?',114,W/2,310,t,-.3,4.1,YE)
        qx,qy=905,s-48;sw=.42*math.sin(t*5.2);c.save();c.translate(qx,qy);c.set_source_rgba(0,0,0,.35);c.arc(0,10,104,0,7);c.fill();c.set_source_rgb(1,1,1);c.arc(0,0,98,0,7);c.fill();c.set_source_rgb(.05,.09,.18);c.arc(0,0,84,0,7);c.fill()
        for k_ in range(12):c.save();c.rotate(k_*math.pi/6);c.set_source_rgba(1,1,1,.75);c.set_line_width(5 if k_%3 else 9);c.move_to(0,-78);c.line_to(0,-64 if k_%3 else -56);c.stroke();c.restore()
        c.rotate(-math.pi/2+sw*(1+.8*math.sin(t*2.1)));c.set_source_rgb(1,.85,.16);c.move_to(0,-66);c.line_to(17,0);c.line_to(-17,0);c.close_path();c.fill();c.set_source_rgb(.85,.88,.94);c.move_to(0,66);c.line_to(17,0);c.line_to(-17,0);c.close_path();c.fill();c.restore()
        k1=1+.35*S(t,1.95,2.15)*(1-S(t,2.7,2.95));k2=1+.35*S(t,2.76,2.96)*(1-S(t,3.75,4.0));put(c,'LA',190,W/2,s-190,t,-.3,4.1,WH,sc=k1);put(c,'RENO',190,W/2,s+165,t,-.3,4.1,WH,sc=k2);return f,c
    if t<5.80:u=S(t,4.08,5.8);f,c,v=view(KL(20+(t-4.08)*26),512,mix(900,960,u),mix(1.02,1.16,u));put(c,'LA',190,W/2,240,t,4.1,5.8,WH);put(c,'ON THE OCEAN',116,W/2,410,t,4.72,5.8,YE);return f,c
    if t<7.54:u=R(t,5.8,7.54);f,c,v=view(KR(20+(t-5.8)*34),512,768,mix(1.02,1.10,u));put(c,'RENO',190,W/2,240,t,5.86,7.54,WH);put(c,'IN THE DESERT',116,W/2,410,t,6.72,7.54,YE);return f,c
    if t<9.62:
        u=S(t,7.54,9.0);f,c,v=view(KL(66+(t-7.54)*24),512,mix(880,840,u),mix(1.04,1.24,u)+.02*R(t,9,9.62));put(c,'LOS ANGELES',136,W/2,250,t,7.72,9.62,WH);put(c,'RIGHT?',170,W/2,415,t,8.78,9.62,YE);return f,c
    if t<10.12:
        d=t-9.62;sh=26*math.exp(-d*9);f,c,v=view(KL(114),512,900,1.32,sh*math.sin(d*90),sh*math.cos(d*77));f[:]=cv2.convertScaleAbs(f,alpha=.62);f[...,3]=255;c=ctx(f);grade(c,(.55,.02,.02),.16)
        for i,(p,q) in enumerate((((150,470),(930,1250)),((930,470),(150,1250)))):
            e=1-(1-R(t,9.62+.05*i,9.76+.05*i))**2
            if e>0:
                c.set_line_cap(C.LINE_CAP_ROUND)
                for w,col in((118,(40,4,6)),(92,(235,38,34)),(30,(255,110,96))):c.set_line_width(w);rgb(c,col,1 if w>30 else .55);c.move_to(*p);c.line_to(mix(p[0],q[0],e),mix(p[1],q[1],e));c.stroke()
        put(c,'WRONG',225,W/2,265,t,9.62,10.14,WH,rot=-.05);return f,c
    if t<29.32:return map_(t)
    if t<33.98:
        u=S(t,29.32,33.9);f,c,v=view(P_['paper'],mix(500,470,u),mix(730,760,u),mix(1.0,1.10,u));f[:]=cv2.multiply(f,(.74,.80,.84,1));band(c,.40);o=R(t,29.55,30.95);w=R(t,31.35,33.35);A=cutline(DO,o);B=cutline(DW_,w)
        if o>0:
            k=S(t,30.9,31.2)
            if k>0:c.move_to(*v(*DO[0]));[c.line_to(*v(*p)) for p in DO[1:]];c.close_path();rgb(c,(255,205,70),.30*k);c.fill()
            pencil(c,v,A,(52,54,66),9)
        if w>0:pencil(c,v,B,(206,40,34),19)
        tip=A[-1] if t<31.0 else [mix(DO[-1][0],DW_[0][0],S(t,31.0,31.35)),mix(DO[-1][1],DW_[0][1],S(t,31.0,31.35))] if t<31.35 else B[-1];off=1-S(t,29.32,29.6)+S(t,33.45,33.95);lift=S(t,30.95,31.1)*(1-S(t,31.25,31.37));x,y=v(*tip);k=v.k*1.5
        for sf,dx,dy in((HSH,26+30*lift,34+40*lift),(HS,-6*lift,-18*lift)):
            c.save();c.translate(x+dx+900*off,y+dy+1000*off);c.scale(k,k);c.translate(-TIP[0],-TIP[1]);c.set_source_surface(sf,0,0);c.get_source().set_filter(C.FILTER_GOOD);c.paint();c.restore()
        put(c,'WHAT YOU PICTURE',100,W/2,240,t,29.8,31.35,WH);put(c,'A STRAIGHT WALL',98,W/2,240,t,31.44,33.98,(255,90,80));return f,c
    if t<41.05:return map_(t)
    if t<45.55:
        u=S(t,41.05,45.5);f,c,v=view(KS_(7.5-7.5*math.cos((t-41.05)/3.05*math.pi*3) if t<44.1 else 15+(t-44.1)*25),mix(512,584,u),mix(800,720,u),mix(1.0,1.10,u));put(c,'1978',230,W/2,265,t,41.12,43.4,YE);put(c,'"POINT TO RENO"',112,W/2,260,t,44.5,45.55,WH);put(c,'SAN DIEGO',140,W/2,260,t,43.55,44.48,YE);return f,c
    return map_(t)
J=json.load(open('w.json'));WD=J['words']
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short04-reno-west-of-la-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('eighty','80').replace('four hundred','400').replace('nineteen seventy-eight','1978').split()
assert len(TK)==len(WD),(len(TK),len(WD),[(a,b[0]) for a,b in zip(TK,WD) if re.sub(r'\W','',a).lower()!=re.sub(r'\W','',b[0]).lower()][:6])
ST=[(k,WD[i][1]) for i,k in enumerate(TK)]
CAP=[];cur=[]
for j,(k,s) in enumerate(ST):
    cur.append((k,s));nx=ST[j+1] if j+1<len(ST) else None
    if not nx or k[-1] in '.?!:' or (k[-1]==',' and (len(cur)>=2)) or len(' '.join(a for a,_ in cur))+1+len(nx[0])>21 or len(cur)>=4:
        e=nx[1] if nx else 60.4
        for a,b in J['gaps']:
            if nx and abs(b-nx[1])<.03:e=min(nx[1],a+.42)
        CAP.append((cur[0][1],e,cur));cur=[]
def subs(c,t):                                 # Short 01 subtitles: Inter SemiBold 58, spoken word in lemon, 97% opacity
    for a,b,L in CAP:
        if a-.03<=t<b:
            j=max([i for i,(k,s) in enumerate(L) if t>=s-.03] or [0]);px=58;F=ImageFont.truetype(SB,px);adv=[F.getlength(k) for k,_ in L];tot=sum(adv)+17*(len(L)-1);x=W/2-tot/2;b0=F.getbbox('Hg')
            for i,(k,_) in enumerate(L):
                s,w,h=text(k,px,YE if i==j else WH,SB);l,tp,r,bt=F.getbbox(k);sc=(1.06 if i==j else 1)*(.92+.08*pop(t,a-.03,.10));c.save();c.translate(x+adv[i]/2,1375+((tp+bt)/2-(b0[1]+b0[3])/2));c.scale(sc,sc);c.set_source_surface(s,-w/2,-h/2);c.paint_with_alpha(.97);c.restore();x+=adv[i]+17
            return
CUT=[4.08,5.80,7.54,9.62,10.12,12.6,22.3,29.32,33.98,41.05,45.55,48.35,53.32]
def frame(t):
    QT.clear();f,c=scene(t);c.set_source(TOPG);c.rectangle(0,0,W,560);c.fill();c.set_source_surface(VG);c.paint()
    for a_,k_ in QT:put_(c,*a_,**k_)
    for k in CUT:                                   # a short push on every cut
        d=t-k
        if 0<=d<.2:
            z=1+.07*(1-d/.2)**2;f=cv2.warpAffine(f,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;c=ctx(f)
            if d<.067:grade(c,(1,1,1),.16)
    subs(c,t);c._s.flush();return f
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]];n=len(ts);co=8;w,h=234,416;o=np.zeros((((n+co-1)//co)*h,co*w,3),np.uint8)
        for i,t in enumerate(ts):o[(i//co)*h:(i//co)*h+h,(i%co)*w:(i%co)*w+w]=cv2.resize(frame(t)[...,:3],(w,h),interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[2],o,[cv2.IMWRITE_JPEG_QUALITY,88])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('ok',a,b)
