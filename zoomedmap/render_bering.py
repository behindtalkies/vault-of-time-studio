import cv2,numpy as np,cairocffi as C,json,math,re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,DUR=1080,1920,30,64.4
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
px=lambda lo,la:(((lo+360 if lo<0 else lo)-191)*100.,(mer(65.7)-mer(la))*100)
GEO=json.load(open('geo2.json'));G_={k:[[px(*p) for p in r] for r in GEO[k]] for k in('Alaska','Chukotka')}
RA=[[px(*p) for p in r] for r in GEO['rA']];RR=[[px(*p) for p in r] for r in GEO['rR']]
def hav(a,b):
    la,lb=math.radians(a[1]),math.radians(b[1]);d=math.sin((lb-la)/2)**2+math.cos(la)*math.cos(lb)*math.sin(math.radians(b[0]-a[0])/2)**2;return 3958.8*2*math.asin(math.sqrt(d))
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
LW=Layer('L_wide',(110,250,80,14),1);LS=Layer('L_str',(-175,-161,68.8,62.3),260);LD=Layer('L_dio',(-169.2,-168.8,65.86,65.70),420)
def base(v):
    o=np.full((H,W,4),(120,60,16,255),np.uint8);o=LW.draw(o,v);o=LS.draw(o,v,clip((v.k-.45)/.5));o=LD.draw(o,v,clip((v.k-11)/7));o=o.copy() if not o.flags['C_CONTIGUOUS'] else o;o[...,3]=255;return o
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
def arrow(c,p0,p1,u,col,w=26,al=1):
    if u<=0 or al<=0:return
    x0,y0=p0;x1,y1=mix(p0[0],p1[0],u),mix(p0[1],p1[1],u);d=math.atan2(y1-y0,x1-x0);h=w*2.5;L=math.hypot(x1-x0,y1-y0)
    if L<h*.6:return
    ex,ey=x1-h*.8*math.cos(d),y1-h*.8*math.sin(d);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    def tri(g):c.move_to(x1+g*math.cos(d),y1+g*math.sin(d));[c.line_to(x1+h*1.35*math.cos(d+q)-g*.3*math.cos(d),y1+h*1.35*math.sin(d+q)-g*.3*math.sin(d)) for q in(2.58,-2.58)];c.close_path()
    c.set_source_rgba(.03,.06,.12,.75*al);c.set_line_width(w+14);c.move_to(x0,y0);c.line_to(ex,ey);c.stroke();tri(0);c.set_line_width(16);c.fill_preserve();c.stroke();rgb(c,col,al);c.set_line_width(w);c.move_to(x0,y0);c.line_to(ex,ey);c.stroke();tri(0);c.fill()
def cutline(P,u):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];d=clip(u)*L[-1];m=L<d
    return np.vstack([P[m],[np.interp(d,L,P[:,0]),np.interp(d,L,P[:,1])]]) if d>0 else P[:1]

RU_,US_=(255,84,70),(70,150,255);BLU=(120,190,255)
AKW,CHE=px(-168.09,65.63),px(-169.65,66.08);TAN=px(-152.08,65.17);NOM=px(-165.41,64.50);REND=px(*GEO['RE'])
DP=[[px(*p) for p in q] for q in json.load(open('dio.json'))];GA,GB=px(-169.01380,65.7816),px(-168.95469,65.75856);BC,SC_=px(-169.062,65.785),px(-168.924,65.757)
def geod(a,b,n=60):       # great circle in map units
    f=lambda p:np.array([math.cos(math.radians(p[1]))*math.cos(math.radians(p[0])),math.cos(math.radians(p[1]))*math.sin(math.radians(p[0])),math.sin(math.radians(p[1]))]);A,B=f(a),f(b);w=math.acos(clip(float(A@B),-1,1));o=[]
    for i in range(n+1):u=i/n;q=(math.sin((1-u)*w)*A+math.sin(u*w)*B)/math.sin(w);o.append(px(math.degrees(math.atan2(q[1],q[0]))%360,math.degrees(math.asin(q[2]))))
    return o
GAK=geod((207.92,65.17),(191.91,65.63));GRU=geod(tuple(GEO['RE']),(190.35,66.08));GNO=geod((207.92,65.17),(194.59,64.50));GNS=geod((194.59,64.50),(191.91,65.63),20)
TXp=max(GEO['Texas'],key=len)
def texas(lo0,la0):
    o=[]
    for x,y in TXp:dy=y-31.4;dx=(x+99.3)*math.cos(math.radians(y));la=la0+dy;o.append(px(lo0+dx/math.cos(math.radians(la)),la))
    return o
TX=texas(174.0,66.4);TXo=texas(174.0,56.5)
def roads(c,v,R_,x0,x1,u,col=YE,w=9):     # existing roads appear, sweeping from the far side
    if u<=0:return
    c.save();a,_=v(x0,0);b,_=v(x1,0);e=mix(a,b,u);c.rectangle(min(a,e),0,abs(e-a),H);c.clip()
    for r in R_:line(c,r,col,w,1,tr=v)
    c.restore()
def gap(c,v,P,u,col=RD,w=13,t=0,al=1):
    if u>0 and al>0:line(c,cutline(P,u),col,w,al,True,[26,20],-t*40,tr=v)
def stop(c,x,y,t,a,b):                    # road end
    if not a<t<b:return
    p=pop(t,a,.24)*(1-R(t,b-.1,b));c.save();c.translate(x,y);c.scale(p,p);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(.03,.07,.13,.8);c.arc(0,0,33,0,7);c.fill();c.set_source_rgb(1,.2,.17);c.arc(0,0,27,0,7);c.fill();c.set_source_rgb(1,1,1);c.move_to(-13,0);c.line_to(13,0);c.stroke();c.restore()
MA=track([(0,-1.0,-14,62),(.42,-1.1,-17.6,25.5),(1.2,-1.1,-17.9,24),(2.4,-1.1,-18.0,22.8)])
MB=track([(5.7,-1.1,-18.0,23.2),(7.3,-1.1,-17.8,24.5),(8.95,-1.1,-17.8,25.5),(9.75,15,-52,215),(11.9,15,-52,212)])
MK=track([(32.2,900,-60,1500),(33.9,1250,20,3000),(36.4,1080,40,2850)])
MR=track([(36.3,800,60,3200),(37.6,-1500,60,5000),(39.95,-1750,60,4750)])
MN=track([(39.8,1100,120,3300),(41.9,820,130,2350),(43.4,560,120,1900),(47.6,820,130,2450)])
MC=track([(47.5,-1300,-60,5200),(48.9,-1640,-130,3700),(52.1,-1660,-130,3500)])
MW=track([(52.0,60,-20,900),(53.6,20,-20,1000),(55.4,-1000,60,6500),(57.3,-1000,60,6350)])
def big(c,s_,q,y,t,a,b,col=WH):put(c,s_,q,W/2,y,t,a,b,col)
def map_(t):
    if t<2.34 or 5.7<t<11.82:
        v=MA(t) if t<2.34 else MB(t);f=base(v);c=ctx(f);op=t<2.34;k=v.k
        z=1 if t<9.0 else 1-S(t,9.0,9.45)
        if t>7.6 and z>0:
            fill(c,v,[DP[1]],US_,.55*R(t,7.66,7.85)*z);edge(c,v,[DP[1]],WH,7,R(t,7.66,7.85)*z);fill(c,v,[DP[0]],RU_,.50*R(t,8.34,8.52)*z);edge(c,v,[DP[0]],WH,7,R(t,8.34,8.52)*z)
        if z>0:gap(c,v,[GA,GB],R(t,.34,.70) if op else 1,YE,15,t,z)
        bx,by=v(*BC);sx,sy=v(*SC_)
        if op:
            put(c,'RUSSIA',84,bx,by+10,t,-.3,2.4,(255,110,100));put(c,'USA',84,sx,sy+10,t,-.3,2.4,BLU);big(c,'2.4 MILES',185,265,t,.42,2.4,YE)
            if t<.42:big(c,'RUSSIA TO USA',112,265,t,-.3,.42,WH)
        elif t<9.05:
            big(c,'THE CLOSEST POINT',92,240,t,6.40,7.55,WH);put(c,'BIG',72,bx,by-46,t,5.9,7.6,WH);put(c,'DIOMEDE',72,bx,by+38,t,5.9,7.6,WH);put(c,'LITTLE',56,sx,sy-150,t,6.02,7.6,WH);put(c,'DIOMEDE',56,sx,sy-88,t,6.02,7.6,WH)
            put(c,'USA',110,sx,sy-10,t,7.7,9.05,WH);put(c,'RUSSIA',110,bx,by,t,8.38,9.05,WH)
        u=S(t,9.6,10.6)
        big(c,'COAST TO COAST',112,250,t,9.2,10.3,WH)
        if u>0:
            P=[AKW,SC_,BC,CHE];line(c,cutline(P,u),YE,17,1,tr=v);x,y=v(*AKW);pin(c,x,y,t,9.5,11.9,US_,1.1);x2,y2=v(*CHE);pin(c,x2,y2,t,10.6,11.9,RD,1.1);put(c,'ALASKA',78,min(x+20,W-200),y+70,t,9.55,11.9,WH);put(c,'RUSSIA',78,max(x2-10,200),y2-190,t,10.55,11.9,WH)
            big(c,'JUST OVER',84,195,t,10.32,11.9,WH);big(c,'50 MILES',170,325,t,10.78,11.9,YE)
        return f,c
    if t<36.33:
        v=MK(t);f=base(v);c=ctx(f);fill(c,v,'Alaska',US_,.22*S(t,32.5,33.1));edge(c,v,'Alaska',WH,5,.85)
        roads(c,v,RA,3400,1600,S(t,32.9,34.05));x,y=v(*TAN);xs,ys_=v(*AKW);u=S(t,34.3,35.5);gap(c,v,GAK,u,RD,14,t);stop(c,x,y,t,33.95,36.4);pin(c,xs,ys_,t,34.9,36.4,YE,.9)
        put(c,'ROADS STOP',60,x+30,y+95,t,34.0,36.4,WH);put(c,'BRIDGE',60,max(xs+70,180),ys_+70,t,35.0,36.4,YE);big(c,'ALASKA',150,250,t,32.42,34.4,WH)
        if t>34.42:big(c,str(int(round(460*E(R(t,34.42,35.35))/10)*10)),230,250,t,34.42,36.36,YE);big(c,'MILES SHORT',104,415,t,35.5,36.36,WH)
        return f,c
    if t<39.89:
        v=MR(t);f=base(v);c=ctx(f);fill(c,v,'Chukotka',RU_,.0);roads(c,v,RR,-6500,-3850,S(t,37.2,38.1));x,y=v(*REND);xs,ys_=v(*CHE);u=S(t,38.2,39.35);gap(c,v,GRU,u,RD,14,t);stop(c,x,y,t,38.0,40);pin(c,xs,ys_,t,37.4,40,YE,.9)
        put(c,'NEAREST',54,max(x,230),y+90,t,38.0,40,WH);put(c,'HIGHWAY',54,max(x,230),y+148,t,38.0,40,WH);put(c,'BRIDGE',60,min(xs+10,W-170),ys_+70,t,37.5,40,YE);big(c,'RUSSIA',160,250,t,36.5,38.3,WH)
        if t>38.34:big(c,'{:,}'.format(int(round(1200*E(R(t,38.34,39.2))/10)*10)),230,250,t,38.34,39.93,YE);big(c,'MILES AWAY',104,415,t,39.1,39.93,WH)
        return f,c
    if t<47.55:
        v=MN(t);f=base(v);c=ctx(f);edge(c,v,'Alaska',WH,5,.8);roads(c,v,RA,3400,1600,1);x,y=v(*TAN);xn,yn=v(*NOM);xs,ys_=v(*AKW);er=S(t,46.5,46.95);u=S(t,41.2,42.1)
        if u>0 and er<1:P=cutline(GNO,u);P=P[int(er*(len(P)-1)):];line(c,P,YE if t<46.5 else RD,15,1,True,[26,18],0,tr=v)
        stop(c,x,y,t,39.7,47.6);pin(c,xn,yn,t,41.85,47.6,US_);pin(c,xs,ys_,t,42.9,47.6,YE,.9);gap(c,v,GNS,S(t,42.9,43.4),RD,11,t)
        put(c,'NOME',74,xn+40,yn+62,t,41.92,47.6,WH);put(c,'100 MILES',66,xs+60,ys_-175,t,43.0,44.4,YE)
        big(c,'2010',230,260,t,40.0,41.2,YE);big(c,'A ROAD TO NOME',112,255,t,41.3,44.4,WH);big(c,'UP TO',90,190,t,44.42,46.45,WH);big(c,'$2.7 BILLION',148,325,t,44.6,46.45,YE);big(c,'NEVER BUILT',150,265,t,46.52,47.55,RD);return f,c
    if t<52.01:
        v=MC(t);f=base(v);c=ctx(f);z=S(t,48.5,48.95);dim(c,.22*z);fill(c,v,'Chukotka',RU_,.62*z);edge(c,v,'Chukotka',WH,7,mix(.3,1,z));u=S(t,49.1,49.75);q=S(t,50.4,50.75)
        if u>0:
            P=[[(a[0]*u+b[0]*(1-u),a[1]*u+b[1]*(1-u)+0) for a,b in zip(TX,TXo)]];al=1-q;c.save();c.translate(10,16);fill(c,v,P,(0,0,0),.35*al*u);c.restore();fill(c,v,P,US_,.80*al*u);edge(c,v,P,WH,8,al*u);xx=np.mean([p[0] for p in P[0]]);yy=np.mean([p[1] for p in P[0]]);x,y=v(xx,yy);put(c,'TEXAS',74,x,y-6,t,49.3,50.5,WH)
        big(c,'BIGGER THAN',100,195,t,49.25,50.5,WH);big(c,'TEXAS',190,330,t,49.62,50.5,YE)
        if q>0:
            rg=np.random.default_rng(12);pts=[px(*p) for p in((177.5,64.73),(170.3,69.70),(166.5,68.05),(173.3,64.4),(182.9,66.0-.3),(180.7,66.3),(187.7,64.42),(188.1,65.6))]
            for i,p in enumerate(pts):
                a=50.45+.05*i;s_=pop(t,a,.2)
                if s_>0:x,y=v(*p);G=C.RadialGradient(x,y,0,x,y,46*s_);G.add_color_stop_rgba(0,1,.95,.6,1);G.add_color_stop_rgba(.25,1,.85,.3,.8);G.add_color_stop_rgba(1,1,.8,.2,0);c.set_source(G);c.arc(x,y,46*s_,0,7);c.fill()
            big(c,'UNDER 50,000',126,205,t,50.66,52.05,YE);big(c,'PEOPLE',120,340,t,51.42,52.05,WH)
        return f,c
    v=MW(t);f=base(v);c=ctx(f);dim(c,.16);P=[AKW,SC_,BC,CHE];u=S(t,53.0,53.5);w=S(t,54.6,55.7);gap(c,v,GAK[::-1],w,RD,16,t);gap(c,v,GRU[::-1],w,RD,16,t);roads(c,v,RA,3400,1600,S(t,55,55.4),YE,7);roads(c,v,RR,-6500,-3850,S(t,55,55.4),YE,7)
    line(c,cutline(P,u),YE,mix(20,17,w),1,tr=v)
    big(c,'BRIDGE: DONE',130,250,t,53.0,54.32,YE);big(c,'STILL NEEDED',92,185,t,54.35,57.2,WH)
    if t>55.0:big(c,'1,600+',225,350,t,55.0,57.2,RD);big(c,'MILES OF ROAD',104,520,t,56.05,57.2,WH)
    if t>55.6:x,y=v((AKW[0]+CHE[0])/2,(AKW[1]+CHE[1])/2);put(c,'BRIDGE',54,x,y+66,t,55.7,57.2,YE)
    return f,c
# ---------- pictures ----------
P_={n:pic4(n) for n in('bridge','ice','tower','cone','wild','car','deadend','swamp','deck','wide')}
class Clip:
    def __init__(s,d,n):s.ok=os.path.isdir(d);s.d=d;s.n=len(os.listdir(d))-1 if s.ok else 0;s.c={};s.i=n
    def __call__(s,x):
        if not s.ok:return P_[s.i]
        i=int(round(clip(x,0,s.n)))
        if i not in s.c:
            if len(s.c)>3:s.c.clear()
            s.c[i]=cv2.cvtColor(cv2.imread('%s/%03d.jpg'%(s.d,i)),cv2.COLOR_BGR2BGRA)
        return s.c[i]
def view(im,cx,cy,z,dx=0,dy=0):q=im.shape[1]/1024;v=PV(im,q*cx,q*cy,z/q,dx,dy);f=v.base();return f,ctx(f),v
KI,KC=Clip('kl/ice','ice'),Clip('kl/car','car')
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.02,.04,.08,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def snow(c,t,n,seed=3,al=.8,sp=1.):
    g=np.random.default_rng(seed)
    for i in range(n):
        s_=g.uniform(1.4,5);x=(g.uniform(0,W)-t*g.uniform(60,160)*sp+30*math.sin(t+i))%W;y=(g.uniform(0,H)+t*g.uniform(60,190)*sp)%H;c.set_source_rgba(1,1,1,al*g.uniform(.3,1));c.arc(x,y,s_,0,7);c.fill()
def blueprint(t):
    u=R(t,23.47,27.33);f=np.zeros((H,W,4),np.uint8);f[...,:3]=(104,54,18);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);z=1+.07*u;c.translate(W/2,900);c.scale(z,z);c.rotate(-.02+.015*u);c.translate(-W/2,-900)
    for i in range(-3,34):
        for hv in(0,1):c.set_line_width(3 if i%4==0 else 1.2);c.set_source_rgba(.65,.85,1,.20 if i%4==0 else .11);k=i*60;c.move_to(*((k,-100) if hv else (-100,k)));c.line_to(*((k,H+100) if hv else (W+100,k)));c.stroke()
    def pen(P,a,b,w=7,al=1):
        e=R(t,a,b)
        if e>0:line(c,cutline(P,e),WH,w,al,False)
    x=W/2;pen([(40,560),(1040,560)],23.55,24.1,8);pen([(40,640),(1040,640)],23.62,24.2,8)
    for i in range(17):pen([(40+i*62,640),(71+i*62,560),(102+i*62,640)],23.7+i*.03,24.0+i*.03,3,.8)
    pen([(x-78,640),(x-78,1010),(x-300,1260),(x+300,1260),(x+78,1010),(x+78,640)],24.0,25.3,9);pen([(x-78,1010),(x+78,1010)],25.0,25.3,5);pen([(x-300,1260),(x-300,1310),(x+300,1310),(x+300,1260)],25.0,25.6,7)
    for i in range(7):q=i/6;pen([(x-78+156*q,1010),(x-300+600*q,1260)],25.2+.04*i,25.7+.04*i,2.5,.6)
    pen([(30,1130),(x-200,1130)],25.4,25.9,6);pen([(x+200,1130),(1050,1130)],25.4,25.9,6)
    e=E(R(t,26.0,26.8));arrow(c,(70,1190),(x-205,1190),e,BLU,20);arrow(c,(x-190,1070),(x-120,860),E(R(t,26.6,27.1)),BLU,20);arrow(c,(W-70,1190),(x+205,1190),e,BLU,20);arrow(c,(x+190,1070),(x+120,860),E(R(t,26.6,27.1)),BLU,20)
    c.identity_matrix();big(c,'THE 1980s',185,275,t,23.95,26.1,YE);big(c,'MADE FOR ICE',142,270,t,26.3,27.4,WH);return f,c
def scene(t):
    if t<2.33:return map_(t)
    if t<4.08:
        u=S(t,2.33,4.2);f,c,v=view(P_['bridge'],mix(620,560,u),mix(640,700,u),mix(1.42,1.16,u));snow(c,t,40,5,.5);big(c,'A BRIDGE WAS',100,200,t,2.42,4.08,WH);big(c,'DESIGNED',175,330,t,2.98,4.08,YE)
        p=R(t,3.30,3.40)
        if p>0:
            k=(1+.9*(1-p)**2);c.save();c.translate(W/2,960);c.rotate(-.13);c.scale(k,k);su,w_,h_=text('NEVER BUILT',132,WH);c.set_source_rgba(.86,.07,.06,.94*p);c.rectangle(-w_/2+4,-h_/2+4,w_-8,h_-8);c.fill();c.set_source_rgba(1,1,1,.95*p);c.set_line_width(9);c.rectangle(-w_/2+20,-h_/2+20,w_-40,h_-40);c.stroke();c.set_source_surface(su,-w_/2,-h_/2);c.paint_with_alpha(p);c.restore()
        return f,c
    if t<5.78:u=S(t,4.08,5.8);f,c,v=view(KC((t-4.08)*22),512,mix(840,900,u),mix(1.0,1.13,u));big(c,'WHY CAN\'T YOU',108,200,t,4.32,5.78,WH);big(c,'DRIVE THERE?',138,325,t,4.90,5.78,YE);return f,c
    if t<11.8:return map_(t)
    if t<15.38:
        u=S(t,11.8,14.6);f,c,v=view(P_['tower'],512,mix(1010,600,u),mix(1.30,1.02,u)+.03*R(t,14.4,15.4));g=np.random.default_rng(8)
        for i in range(46):
            x,y=v(g.uniform(0,1024),1420-(g.uniform(0,1000)+t*g.uniform(40,120))%1000);r_=g.uniform(2,8)
            if v(0,400)[1]<y:c.set_source_rgba(.8,1,1,.35);c.set_line_width(2);c.arc(x,y,r_,0,7);c.stroke()
        if t<13.9:big(c,'180 FT AT MOST',112,240,t,12.0,12.75,WH);big(c,'20 STORIES',150,250,t,12.82,14.0,YE)
        else:big(c,'STICKS OUT',140,215,t,14.02,15.38,YE)
        return f,c
    if t<16.78:u=S(t,15.38,16.8);f,c,v=view(P_['deck'],512,mix(850,880,u),mix(1.0,1.22,u));snow(c,t,30,5,.4);big(c,'EASY?',220,285,t,16.2,16.8,YE);big(c,'SO JUST BUILD IT',104,260,t,15.45,16.2,WH);return f,c
    if t<23.47:
        d=t-21.36;sh=(5+16*math.exp(-max(0,d)*3))*(d>0)+3*(t>17.7);u=R(t,16.78,23.47);z=1.02+.10*u+.10*S(t,21.2,21.6);f,c,v=view(KI(6+(t-16.78)*16.6),mix(512,400,S(t,18,21.6)),mix(780,860,u),z,sh*math.sin(t*61),sh*math.cos(t*53));snow(c,t,90,4,.7,2.2)
        big(c,'PROBLEM 1',150,250,t,16.8,17.72,WH);big(c,'ICE',330,315,t,17.72,18.9,BLU);big(c,'6 FEET THICK',138,265,t,19.05,20.5,YE);big(c,'5,000 TONS',152,265,t,21.36,23.47,RD);return f,c
    if t<27.33:return blueprint(t)
    if t<29.57:u=S(t,27.33,29.6);f,c,v=view(P_['cone'],512,mix(620,800,u),mix(1.30,1.02,u));e=E(R(t,28.42,29.1));arrow(c,v(330,560),v(110,1010),e,YE,30);arrow(c,v(700,560),v(930,1010),e,YE,30);snow(c,t,40,4,.6);big(c,'SPLITS THE ICE',116,230,t,28.42,29.6,YE);return f,c
    if t<32.29:
        u=E(R(t,30.70,31.35));e=R(t,29.57,32.3);f,c,v=view(P_['deadend'],512,mix(mix(560,600,R(t,29.57,30.7)),1040,u),mix(1.45,1.16,u)+.06*e);snow(c,t,60,5,.6);big(c,'PROBLEM 2',165,265,t,29.6,30.95,WH);band(c,.30);big(c,'NO ROADS',172,270,t,31.22,32.29,RD)
        return f,c
    if t<57.18:return map_(t)
    if t<60.17:
        if t<57.80:u=R(t,57.18,57.80);f,c,v=view(P_['wild'],mix(400,600,u),540,mix(1.62,1.54,u))
        elif t<58.62:u=R(t,57.80,58.62);f,c,v=view(P_['swamp'],mix(470,520,u),mix(880,900,u),mix(1.10,1.18,u))
        else:u=R(t,58.62,60.17);f,c,v=view(P_['wild'],mix(560,480,u),1160,mix(1.62,1.34,u));band(c,.35)
        big(c,'MOUNTAINS',150,250,t,57.30,57.80,WH);big(c,'SWAMP',210,265,t,57.80,58.62,YE);big(c,'FROZEN GROUND',106,250,t,58.64,60.17,BLU);return f,c
    u=.10*R(t,60.17,61.6)+.90*(1-(1-R(t,61.55,64.4))**2.2);f,c,v=view(P_['wide'],mix(WX,512,u),mix(WY_,768,u),mix(2.2,1.0,u));band(c,.42);snow(c,t,60,5,.6)
    big(c,'NOT THE PROBLEM',98,250,t,60.62,61.62,WH);big(c,'NO WAY TO GET TO IT',88,235,t,62.62,64.6,YE)
    return f,c
WX,WY_=850,960
J=json.load(open('w.json'));WD=J['words']
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short02-us-russia-bridge-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('two point four','2.4').replace('fifty miles','50 miles').replace('twenty-story','20-story').replace('five thousand','5,000').replace('nineteen eighties','1980s').replace('four hundred and sixty','460').replace('twelve hundred','1,200').replace('twenty ten','2010').replace('a hundred miles','100 miles').replace('two point seven billion dollars','$2.7 billion').replace('fifty thousand','50,000').replace('sixteen hundred','1,600').split()
assert len(TK)==len(WD),(len(TK),len(WD),[(a,b[0]) for a,b in zip(TK,WD) if re.sub(r'\W','',a).lower()!=re.sub(r'\W','',b[0]).lower()][:6])
ST=[(k,WD[i][1]) for i,k in enumerate(TK)]
CAP=[];cur=[]
for j,(k,s) in enumerate(ST):
    cur.append((k,s));nx=ST[j+1] if j+1<len(ST) else None
    if not nx or k[-1] in '.?!:' or (k[-1]==',' and (len(cur)>=2)) or len(' '.join(a for a,_ in cur))+1+len(nx[0])>21 or len(cur)>=4:
        e=nx[1] if nx else 63.9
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
CUT=[2.33,4.08,5.78,11.80,15.38,16.78,23.47,27.33,29.57,32.29,39.89,47.55,52.01,57.18,57.80,58.62,60.17]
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
