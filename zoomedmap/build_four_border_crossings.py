import cv2,numpy as np,cairocffi as C,json,math,re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,DUR=1080,1920,30,55.0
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
SP={};SZ={}
def spr(c,s,w0,h0,x,y,w,al=1,flip=False,rot=0,anchor='b'):
    k=w/w0;c.save();c.translate(x,y);c.rotate(rot);c.scale(-k if flip else k,k);c.set_source_surface(s,-w0/2,-h0 if anchor=='b' else -h0/2);c.get_source().set_filter(C.FILTER_GOOD);c.paint_with_alpha(al);c.restore()
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
px=lambda lo,la:((lo+145)*100.,(mer(72)-mer(la))*100)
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
def path(c,v,rs):
    for r in rs:
        c.move_to(*v(*r[0]));[c.line_to(*v(*p)) for p in r[1:]];c.close_path()
rgb=lambda c,col,al:c.set_source_rgba(*[x/255 for x in col],al)
def fill(c,v,k,col,al):
    if al>0:path(c,v,k);rgb(c,col,al);c.fill()
def edge(c,v,k,col,w,al=1,case=True):
    if al<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc,a in((((w+7),(8,18,34),.55*al),) if case else ())+((w,col,al),):path(c,v,k);c.set_line_width(ww);rgb(c,cc,a);c.stroke()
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


def poly(c,v,P,d=None):c.move_to(*v(*P[0]));[c.line_to(*v(*p)) for p in P[1:]];c.close_path()
def dash(c,v,P,u,col,w=13,t=0,al=1):
    if u>0 and al>0:line(c,cutline(P,u),col,w,al,True,[26,20],-t*40,tr=v)
def solid(c,v,P,u,col=YE,w=11,al=1):
    if u>0 and al>0:line(c,cutline(P,u),col,w,al,True,None,0,tr=v)
def stop(c,x,y,t,a,b,r=1.):
    if not a<t<b:return
    p=pop(t,a,.24)*(1-R(t,b-.1,b))*r;u=R(t,a,a+.5)
    if u<1:c.set_line_width(6);rgb(c,RD,(1-u)*.9);c.arc(x,y,30*(1+2*u),0,7);c.stroke()
    c.save();c.translate(x,y);c.scale(p,p);c.set_source_rgba(.03,.07,.13,.8);c.arc(0,0,37,0,7);c.fill();c.set_source_rgb(1,.2,.17);c.arc(0,0,31,0,7);c.fill();c.set_line_width(13);c.set_source_rgb(1,1,1);c.move_to(-15,0);c.line_to(15,0);c.stroke();c.restore()
def lab(c,s_,q,x,y,t,a,b,col=WH):w=ImageFont.truetype(XB,q).getlength(s_)/2+34;put(c,s_,q,clip(x,w,W-w),y,t,a,b,col)
_fit7={}
def big(c,s_,q,y,t,a,b,col=WH):
    if (s_,q) not in _fit7:_fit7[(s_,q)]=int(min(q,q*985/ImageFont.truetype(XB,q).getlength(s_)))
    put(c,s_,_fit7[(s_,q)],W/2,y,t,a,b,col)





def ringT(rs,v):return [[tm(*v(*p)) for p in r] for r in rs]
def fillT(c,rs,v,col,al):
    if al<=0:return
    for r in ringT(rs,v):c.move_to(*r[0]);[c.line_to(*p) for p in r[1:]];c.close_path()
    rgb(c,col,al);c.fill()
def edgeT(c,rs,v,col,w,al=1,glow=0):
    if al<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc,a in ([(w+glow,col,.22*al)] if glow else [])+[(w+6,(8,18,34),.5*al),(w,col,al)]:
        for r in ringT(rs,v):c.move_to(*r[0]);[c.line_to(*p) for p in r[1:]];c.close_path()
        c.set_line_width(ww);rgb(c,cc,a);c.stroke()
def slab(c,rs,v,h,col,al=1,shine=None,t=0):          # land standing up out of the tilted map
    if al<=0:return
    r_,g_,b_=[q/255 for q in col]
    for r in ringT(rs,v):
        P=r[:-1];n=len(P)
        if n<3:continue
        if h>2:
            c.set_source_rgba(0,0,0,.34*al);c.move_to(P[0][0]+h*.35,P[0][1]+h*.22);[c.line_to(x+h*.35,y+h*.22) for x,y in P[1:]];c.close_path();c.fill()
            for i in sorted(range(n),key=lambda i:P[i][1]+P[(i+1)%n][1]):
                a,b=P[i],P[(i+1)%n];k=.34+.34*abs(math.cos(math.atan2(b[1]-a[1],b[0]-a[0])));c.set_source_rgba(r_*k,g_*k*.92,b_*k*.8,al);c.move_to(*a);c.line_to(*b);c.line_to(b[0],b[1]-h);c.line_to(a[0],a[1]-h);c.close_path();c.fill_preserve();c.set_line_width(1.2);c.stroke()
        T_=[(x,y-h) for x,y in P];c.move_to(*T_[0]);[c.line_to(*p) for p in T_[1:]];c.close_path();x0=min(p[0] for p in T_);x1=max(p[0] for p in T_);y0=min(p[1] for p in T_);y1=max(p[1] for p in T_)
        g=C.LinearGradient(x0,y0,x0*.3+x1*.7,y1);g.add_color_stop_rgba(0,min(1,r_*1.12+.10),min(1,g_*1.12+.10),min(1,b_*1.1+.12),al*.93);g.add_color_stop_rgba(1,r_*.94,g_*.90,b_*.8,al*.93);c.set_source(g);c.fill_preserve()
        if shine is not None and 0<shine<1 and x1-x0>90:
            c.save();c.clip_preserve();z=mix(x0-200,x1+200,shine);g=C.LinearGradient(z-90,0,z+90,60);[g.add_color_stop_rgba(p,1,1,1,q) for p,q in((0,0),(.5,.55*al),(1,0))];c.set_source(g);c.paint();c.restore()
        c.set_line_width(4);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(1,1,1,.95*al);c.stroke()
def tagT(c,s_,q,x,y,t,a,b,col=WH,dy=0):X,Y=x,y+dy;w=ImageFont.truetype(XB,q).getlength(s_)/2+34;put(c,s_,q,clip(X,w,W-w),Y,t,a,b,col)

def tmv(P):q=np.c_[P,np.ones(len(P))]@TM[0].T;return q[:,:2]/q[:,2:]
def scr(P,v):P=np.asarray(P,float);return tmv(np.c_[(P[:,0]-v.cx)*v.k+W/2,(P[:,1]-v.cy)*v.k+CY])
def lin(c,P,w,col,al=1,glow=0,dash=None,off=0):
    if len(P)<2 or al<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_BUTT if dash else C.LINE_CAP_ROUND)
    for ww,cc,a in ([(w+glow,col,.25*al)] if glow else [])+[(w+8,(8,18,34),.55*al),(w,col,al)]:
        c.set_dash(dash or [],off);c.set_line_width(ww);rgb(c,cc,a);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
    c.set_dash([])
P_={n:pic4(n) for n in('ph_can','ph_sign','ph_mark')};PB={}
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()
def view(im,cx,cy,z,dx=0,dy=0):q=im.shape[1]/1024;v=PV(im,q*cx,q*cy,z/q,dx,dy);f=v.base();return f,ctx(f),v
def photo(n,t,a,b,s_,cx=.5,cy=.5,z0=1.0,z1=1.14,rot=-1.4):
    im=P_[n];h,w=im.shape[:2]
    if n not in PB:
        q=cv2.resize(im[:,int(w/2-h*W/H/2):int(w/2+h*W/H/2)],(W//4,H//4),interpolation=cv2.INTER_AREA);q=cv2.resize(cv2.GaussianBlur(q,(0,0),14),(W,H));PB[n]=cv2.convertScaleAbs(q,alpha=.42);PB[n][...,3]=255
    f=PB[n].copy();u=R(t,a,b);e=1-(1-R(t,a,a+.45))**3;z=mix(z0,z1,u);cw,ch=1000,820;k=max(cw/w,ch/h)*z;x=clip(w*cx*k-cw/2,0,w*k-cw);y=clip(h*cy*k-ch/2,0,h*k-ch);g=cv2.warpAffine(im,np.float32([[k,0,-x],[0,k,-y]]),(cw,ch),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA);m=22;p=np.full((ch+2*m,cw+2*m,4),(232,240,244,255),np.uint8);p[m:m+ch,m:m+cw]=g;p[...,3]=255
    c=ctx(f);sf=surf(p);KEEP.pop();c.save();c.translate(W/2,mix(1010,890,e));c.rotate(math.radians(mix(rot*3,rot,e)));c.set_source_rgba(0,0,0,.5);c.rectangle(-cw/2-m+8,-ch/2-m+20,cw+2*m,ch+2*m);c.fill();c.set_source_surface(sf,-cw/2-m,-ch/2-m);c.get_source().set_filter(C.FILTER_GOOD);c.paint();c.restore();c._s.flush();topd(c,.25)
    pill(c,s_,36,W/2-0,890-ch/2+64,t,a+.12,(24,34,54));return f,c

def pill(c,s_,q,x,y,t,a,col):
    p=pop(t,a,.2)*(clip((y-425)/45) if s_[:1]!='_' else 1)
    if p<=.01:return
    w=ImageFont.truetype(XB,q).getlength(s_)+q*1.1;h=q*1.7;c.save();c.translate(x,y);c.scale(p,p);r=h*.3;c.new_path();c.arc(w/2-r,-h/2+r,r,-math.pi/2,0);c.arc(w/2-r,h/2-r,r,0,math.pi/2);c.arc(-w/2+r,h/2-r,r,math.pi/2,math.pi);c.arc(-w/2+r,-h/2+r,r,math.pi,1.5*math.pi);c.close_path();rgb(c,col,.95);c.fill();su,ww,hh=text2(s_,q,WH);c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
def text2(s_,q,col):
    k=('st',s_,q,col)
    if k not in _t:fo=ImageFont.truetype(XB,q);l,tp,r,b=fo.getbbox(s_);im=Image.new('RGBA',(r-l+8,b-tp+8));ImageDraw.Draw(im).text((4-l,4-tp),s_,font=fo,fill=col+(255,));_t[k]=(surf(np.array(im)[...,[2,1,0,3]]),im.size[0],im.size[1])
    return _t[k]
def dot(c,x,y,p,col=WH,r=26):
    if p<=0:return
    r*=p;c.set_source_rgba(.03,.06,.12,.75);c.arc(x,y,r+7,0,7);c.fill();rgb(c,col,1);c.arc(x,y,r,0,7);c.fill();c.set_source_rgb(1,1,1);c.arc(x,y,r*.4,0,7);c.fill()
def capd(c):                                  # a soft dark band behind the captions, only on pictures
    g=C.LinearGradient(0,1200,0,1560)
    for p_,q_ in((0,0),(.35,.55),(.65,.55),(1,0)):g.add_color_stop_rgba(p_,.02,.03,.06,q_)
    c.set_source(g);c.rectangle(0,1200,W,360);c.fill()
def still(n,t,a,b,c0,c1,z0,z1,lbl='ILLUSTRATION',e=.55):
    u=.5*S(t,a,b)+.5*R(t,a,b);f,c,v=view(P_[n],mix(c0[0],c1[0],u),mix(c0[1],c1[1],u),mix(z0,z1,u));topd(c,e);capd(c);lbl and lab(c,lbl,32,190,1250,t,a+.1,b+.03,WH);return f,c


WAT=(40,150,255)
TNH=(255,112,98)
mixc=lambda a,b,u:tuple(mix(p,q,u) for p,q in zip(a,b))
def lens(P):return np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
def flow(c,P,off,w=58,col=WAT,al=1,gap=112,arr=WH,s=1.,rev=False,band=True):   # a moving belt of arrows on the water; off grows = moves along P
    if al<=0 or len(P)<2:return
    if band:lin(c,P,w,col,.80*al,34)
    L=lens(P)
    if rev:P=P[::-1];L=lens(P)
    n=int(L[-1]//gap)+1;q=w*.30*s
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(-1,n+1):
        d=i*gap+(off%gap)
        if d<gap*.25 or d>L[-1]-gap*.25:continue
        e=min(1,(d-gap*.25)/40,(L[-1]-gap*.25-d)/40)
        if e<=0:continue
        x,y=np.interp(d,L,P[:,0]),np.interp(d,L,P[:,1]);x1,y1=np.interp(d+14,L,P[:,0]),np.interp(d+14,L,P[:,1]);x0,y0=np.interp(d-14,L,P[:,0]),np.interp(d-14,L,P[:,1]);a=math.atan2(y1-y0,x1-x0)
        if not(-80<x<W+80 and -80<y<H+80):continue
        c.save();c.translate(x,y);c.rotate(a);c.move_to(-q*.55,-q);c.line_to(q*.55,0);c.line_to(-q*.55,q);rgb(c,arr,al*e);c.set_line_width(w*.20);c.stroke();c.restore()

def photo(n,t,a,b,s_,cx=.5,cy=.5,z0=1.0,z1=1.14,rot=0):   # full width real photo, soft top and bottom
    im=P_[n];h,w=im.shape[:2];ch=1120;y0=290
    if n not in PB:
        q=cv2.resize(im[:,int(w/2-h*W/H/2):int(w/2+h*W/H/2)],(W//4,H//4),interpolation=cv2.INTER_AREA);PB[n]=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(q,(0,0),14),(W,H)),alpha=.55);PB[n][...,3]=255
        e=np.minimum(np.arange(ch),np.arange(ch)[::-1])/190.;e=np.clip(e,0,1);PB[n+'m']=np.repeat((e*e*(3-2*e)*255).astype(np.uint8)[:,None],W,1)
    f=PB[n].copy();u=.35*S(t,a,b)+.65*R(t,a,b);z=mix(z0,z1,u);k=max(W/w,ch/h)*z;x=clip(w*cx*k-W/2,0,w*k-W);y=clip(h*cy*k-ch/2,0,h*k-ch);g=cv2.warpAffine(im,np.float32([[k,0,-x],[0,k,-y]]),(W,ch),flags=cv2.INTER_CUBIC);bl=cv2.GaussianBlur(g,(0,0),2);g=cv2.addWeighted(g,1.45,bl,-.45,0);m=cv2.merge([PB[n+'m']]*4)
    f[y0:y0+ch]=cv2.add(cv2.multiply(f[y0:y0+ch],255-m,scale=1/255),cv2.multiply(g,m,scale=1/255));f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);topd(c,.6);capd(c);pill(c,s_,50,W/2,1165,t,a+.08,(24,34,54));return f,c
RDH=(255,112,98)


def at(P,u):
    L=lens(P);d=clip(u)*L[-1];x,y=np.interp(d,L,P[:,0]),np.interp(d,L,P[:,1]);e=min(d+16,L[-1]);b=max(e-32,0);return x,y,math.atan2(np.interp(e,L,P[:,1])-np.interp(b,L,P[:,1]),np.interp(e,L,P[:,0])-np.interp(b,L,P[:,0]))
def car(c,x,y,a,s=1.,col=(225,40,36)):
    if s<=0:return
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    def rr(x0,y0,w,h,r):c.new_path();c.arc(x0+w-r,y0+r,r,-math.pi/2,0);c.arc(x0+w-r,y0+h-r,r,0,math.pi/2);c.arc(x0+r,y0+h-r,r,math.pi/2,math.pi);c.arc(x0+r,y0+r,r,math.pi,1.5*math.pi);c.close_path()
    rr(-44,-20,92,52,16);c.set_source_rgba(0,0,0,.45);c.fill()
    for wx in(-28,22):
        for wy in(-29,19):rr(wx-9,wy,20,10,4);c.set_source_rgb(.06,.06,.08);c.fill()
    rr(-46,-25,92,50,17);c.set_source_rgb(1,1,1);c.set_line_width(9);c.stroke_preserve();rgb(c,col,1);c.fill();rr(-26,-19,50,38,10);c.set_source_rgb(.10,.15,.22);c.fill();rr(-15,-17,26,34,7);rgb(c,[min(255,q+25) for q in col],1);c.fill()
    for y_ in(-15,15):c.arc(41,y_,4.5,0,7);c.set_source_rgb(1,.95,.7);c.fill()
    c.restore()
def man(c,x,y,s,col=WH,al=1):
    if s<=0 or al<=0:return
    for g,cc in((3.2,(12,20,34)),(0,col)):
        rgb(c,cc,al);c.new_path();c.arc(x,y-17*s,6*s+g,0,7);c.fill();c.new_path();c.arc(x,y-3*s,8.5*s+g,math.pi,0);c.line_to(x+8.5*s+g,y+9*s+g);c.line_to(x-8.5*s-g,y+9*s+g);c.close_path();c.fill()


def shp(c,P):c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path()
KYC=(255,206,40)
def boxclip(P,x0,y0,x1,y1):
    P=[tuple(p) for p in P]
    for ax,lim,sg in((0,x0,1),(0,x1,-1),(1,y0,1),(1,y1,-1)):
        o=[];ins=lambda p:(p[ax]-lim)*sg>=0
        for a,b in zip(P,P[1:]+P[:1]):
            if ins(a):o.append(a)
            if ins(a)!=ins(b):q=(lim-a[ax])/(b[ax]-a[ax]);o.append((a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q))
        P=o
        if not P:return np.zeros((0,2))
    return np.array(P)
def tint(c,P,v,col,al,w=0,ea=1):
    if al<=0 and w<=0:return
    P=boxclip(P,v.cx-W*.85/v.k,v.cy-H*.75/v.k,v.cx+W*.85/v.k,v.cy+H*.95/v.k)
    if len(P)<3:return
    Q=scr(P,v);shp(c,Q);rgb(c,col,al);c.fill()
    if w:c.set_line_join(C.LINE_JOIN_ROUND);shp(c,Q);c.set_line_width(w+7);rgb(c,(8,18,34),.5*ea);c.stroke();shp(c,Q);c.set_line_width(w);rgb(c,col,ea);c.stroke()
def lift(f,c,v,h,col=KYC,tn=.30,glow=0):       # the Bend stands up out of the map with its own real picture on top
    c._s.flush();Q=v;p=np.int32(np.round(Q*8));m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[p],255,cv2.LINE_AA,3);h=int(round(h))
    o=f.copy();sh=cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,h*.5],[0,1,h*.30]]),(W,H)),(0,0),6+h*.12);o[...,:3]=cv2.multiply(o[...,:3],cv2.merge([255-cv2.convertScaleAbs(sh,alpha=.62)]*3),scale=1/255)
    if h>1:
        side=cv2.dilate(m,np.ones((h+1,1),np.uint8),anchor=(0,0));Y=np.arange(H,dtype=np.float32)[:,None];sc=np.zeros((H,W,3),np.uint8);sc[:]=(28,66,104);n=((np.sin(np.arange(W)/5.)+np.sin(np.arange(W)/2.3))*9).astype(np.int16);sc=np.clip(sc.astype(np.int16)+n[None,:,None],0,255).astype(np.uint8);a=cv2.merge([side]*3);o[...,:3]=cv2.add(cv2.multiply(o[...,:3],255-a,scale=1/255),cv2.multiply(sc,a,scale=1/255))
    M=np.float32([[1,0,0],[0,1,-h]]);top=cv2.warpAffine(f,M,(W,H));mt=cv2.warpAffine(m,M,(W,H));k=np.full((H,W,3),col[::-1],np.uint8);tt=cv2.addWeighted(cv2.convertScaleAbs(top[...,:3],alpha=1.12),1-tn,k,tn,0);a=cv2.merge([mt]*3);o[...,:3]=cv2.add(cv2.multiply(o[...,:3],255-a,scale=1/255),cv2.multiply(tt,a,scale=1/255));o[...,3]=255
    c=ctx(o);T_=Q-[0,h];c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,al in((26+glow,.28),(9,1)):shp(c,T_);c.set_line_width(ww);rgb(c,col,al);c.stroke()
    return o,c

def P1(c,s_,q,x,y,t,a,col,m=170):pill(c,s_,q,clip(x,m,W-m),y,t,a,col)

GE=json.load(open('geo18.json'));GRN=(70,215,120);MA=(255,206,40);FLC=(240,62,52);AFC=(70,205,120);NV=(24,34,54);CR=(170,26,28);CY_=(150,112,8);GR_=(18,120,62)
EA=[np.load(f'E{i}.npy',mmap_mode='r') for i in range(5)];D2=math.pi/180
YY,XX=np.mgrid[0:H//2+1,0:W//2+1].astype(np.float32)*2
_rs=np.random.default_rng(5);SPC=np.zeros((H,W,4),np.uint8);SPC[:]=(34,18,8,255)
for x_,y_,s_,b_ in zip(_rs.uniform(0,W,260),_rs.uniform(0,H,260),_rs.uniform(.6,2.0,260),_rs.uniform(60,220,260)):cv2.circle(SPC,(int(x_*8),int(y_*8)),int(s_*8),(b_,b_*.95,b_*.85,255),-1,cv2.LINE_AA,3)
class GV:
    """one map that can be flat (u=0) or a globe (u=1); lo,la = middle, R = globe radius in pixels"""
    def __init__(s,lo,la,R,u=1.,cy=800,cx=W/2):s.lo,s.la,s.R,s.u,s.cy,s.cx=lo,la,R,u,cy,cx;s.sf,s.cf=math.sin(la*D2),math.cos(la*D2);s.Rf=R*s.cf;s.m0=math.log(math.tan(math.pi/4+la*D2/2))
    def inv(s,x,y):
        X=np.asarray(x-s.cx,np.float32);Y=np.asarray(s.cy-y,np.float32);A=B=0.
        if s.u<1:A=X/s.Rf/D2;B=(2*np.arctan(np.exp(np.clip(Y/s.Rf+s.m0,-3.1,3.1)))-math.pi/2)/D2
        if s.u>0:
            r=np.sqrt(X*X+Y*Y)/s.R;k=np.where(r>.9995,.9995/np.maximum(r,1e-6),1)/s.R;a=X*k;b=Y*k;z=np.sqrt(np.maximum(0,1-a*a-b*b));lat=np.arcsin(np.clip(z*s.sf+b*s.cf,-1,1))/D2;dl=np.arctan2(a,z*s.cf-b*s.sf)/D2
            A,B=(dl,lat) if s.u>=1 else (A*(1-s.u)+dl*s.u,B*(1-s.u)+lat*s.u)
        return A+s.lo,B
    def fwd(s,P):
        P=np.asarray(P,float).reshape(-1,2);dl=((P[:,0]-s.lo+180)%360-180)*D2;f=P[:,1]*D2;cf=np.cos(f);x=cf*np.sin(dl);y=s.cf*np.sin(f)-s.sf*cf*np.cos(dl);z=s.sf*np.sin(f)+s.cf*cf*np.cos(dl)
        n=np.hypot(x,y);b=z<0;x=np.where(b,x/np.maximum(n,1e-6),x);y=np.where(b,y/np.maximum(n,1e-6),y);g=np.c_[s.cx+s.R*x,s.cy-s.R*y]
        if s.u>=1:return g
        q=np.c_[s.cx+s.Rf*dl,s.cy-s.Rf*(np.log(np.tan(math.pi/4+np.clip(P[:,1],-85,85)*D2/2))-s.m0)]
        if s.u<=0:return q
        p=q*(1-s.u)+g*s.u
        for _ in range(7):
            e=2.;a0,b0=s.inv(p[:,0],p[:,1]);a1,b1=s.inv(p[:,0]+e,p[:,1]);a2,b2=s.inv(p[:,0],p[:,1]+e);j11,j21,j12,j22=(a1-a0)/e,(b1-b0)/e,(a2-a0)/e,(b2-b0)/e;d=j11*j22-j12*j21;d=np.where(np.abs(d)<1e-7,1e-7,d);ra,rb=P[:,0]-a0,P[:,1]-b0;st=np.c_[(j22*ra-j12*rb)/d,(j11*rb-j21*ra)/d];p=p+np.clip(st,-160,160)
        return p
def GC(*K):
    T=np.array([k[0] for k in K],float);P=np.array([[k[1],k[2],math.log(k[3])] for k in K]);n=len(K);M=np.zeros_like(P)
    for i in range(1,n-1):a=(P[i]-P[i-1])/(T[i]-T[i-1]);b=(P[i+1]-P[i])/(T[i+1]-T[i]);M[i]=np.where(a*b>0,2*a*b/np.where(a+b==0,1,a+b),0)
    M[0]=(P[1]-P[0])/(T[1]-T[0])*.6;M[-1]=(P[-1]-P[-2])/(T[-1]-T[-2])*.6
    def f(t,u=1.,cy=800):
        i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];w=(t-T[i])/h;p=(2*w**3-3*w*w+1)*P[i]+(w**3-2*w*w+w)*h*M[i]+(3*w*w-2*w**3)*P[i+1]+(w**3-w*w)*h*M[i+1];return GV(p[0],p[1],math.exp(p[2]),u,cy)
    return f
def earth(v,dk=.94):
    lo,la=v.inv(XX,YY);pd=v.R*D2*(1 if v.u>.5 else 1);l=int(clip(round(math.log2(max(1,60/pd))-.15),0,4));k=60/2**l
    lo=cv2.resize(lo.astype(np.float32),(W+2,H+2),interpolation=cv2.INTER_LINEAR);la=cv2.resize(la.astype(np.float32),(W+2,H+2),interpolation=cv2.INTER_LINEAR);mx_=((lo[:H,:W]+180)*k-.5);my_=((90-la[:H,:W])*k-.5)
    o=np.dstack([cv2.remap(EA[l],mx_,my_,cv2.INTER_CUBIC if l==0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP),np.full((H,W),255,np.uint8)]);o=cv2.convertScaleAbs(o,alpha=dk) if dk!=1 else o
    if v.u>0:
        al=clip(1-1.7*v.u);far=v.R>1500
        if not far or True:
            m=np.full((H,W),int(255*al),np.uint8);cv2.circle(m,(int(v.cx*8),int(v.cy*8)),int(v.R*8),255,-1,cv2.LINE_AA,3)
            if m.min()<255:M4=cv2.merge([m]*4);o=cv2.add(cv2.multiply(o,M4,scale=1/255),cv2.multiply(SPC,255-M4,scale=1/255))
    o[...,3]=255;o=np.ascontiguousarray(o);c=ctx(o)
    if v.u>0:
        g=C.RadialGradient(v.cx,v.cy,v.R*.55,v.cx,v.cy,v.R);[g.add_color_stop_rgba(p,.01,.03,.09,a*v.u) for p,a in((0,0),(.6,.03),(.88,.18),(1,.5))];c.set_source(g);c.arc(v.cx,v.cy,v.R,0,7);c.fill()
        g=C.RadialGradient(v.cx,v.cy,v.R*.985,v.cx,v.cy,v.R*1.10);[g.add_color_stop_rgba(p,.35,.68,1,a*v.u) for p,a in((0,0),(.11,.75),(.20,.42),(.5,.12),(1,0))];c.set_source(g);c.arc(v.cx,v.cy,v.R*1.12,0,7);c.fill()
    return o,c
SG={k:[np.array(r) for r in v] for k,v in GE['ST'].items() if k not in('Alaska','Hawaii') and not any(abs(p[0])>130 or p[0]>0 for r in v for p in r)};AFP=np.array(GE['AF']);CAP_=[np.array(r) for r in GE['CA']]
MEg,FLg,OHg,MEr,FLr=[np.array(GE[k]) for k in('MEg','FLg','OHg','MEr','FLr')]
def ok(v,r):
    q=v.fwd(r)
    if 0<v.u<1:a,b=v.inv(q[:,0],q[:,1]);r=np.asarray(r);e=(np.abs(a-r[:,0])<.8)&(np.abs(b-r[:,1])<.8);q=q[e]
    return q
def area(c,v,rs,col,al,w=0,ea=1):
    if al<=0 and w<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND);Q=[ok(v,r) for r in rs];Q=[q for q in Q if len(q)>2];Q=[q for q in Q if q[:,0].max()>-50 and q[:,0].min()<W+50 and q[:,1].max()>-50 and q[:,1].min()<H+50]
    for q in Q:shp(c,q)
    if Q:
        rgb(c,col,al);c.fill_preserve()
        if w:c.set_line_width(w);rgb(c,WH if ea<1 else col,ea);c.stroke()
        c.new_path()
def states(c,v,al=.34,w=2.4):
    for k,rs in SG.items():
        for r in rs[:4]:
            q=v.fwd(r)
            if q[:,0].max()<0 or q[:,0].min()>W or q[:,1].max()<0 or q[:,1].min()>H:continue
            shp(c,q)
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);c.set_source_rgba(1,1,1,al);c.stroke()
def africa(c,v,al=.34):area(c,v,[AFP],AFC,al,5,.9 if al>0 else 0)
def up(f,c,v,n,h,col,tn=.45,glow=10):
    area(c,v,SG[n][1:],col,.75);return lift(f,c,v.fwd(SG[n][0]),h,col,tn,glow)
def ln(c,v,P,u,col,w=15,t=0,al=1):                # a glowing line across the ocean with a bright head
    if u<=0:return
    Q=cutline(v.fwd(P),u);lin(c,Q,w,col,al,34);L=lens(Q)
    if L[-1]>60:
        for i in range(int(L[-1]//150)+1):
            d=(i*150+t*260)%max(1,L[-1]);x,y,a=at(Q,d/L[-1]);c.set_source_rgba(1,1,1,.85*al);c.arc(x,y,w*.34,0,7);c.fill()
    x,y=Q[-1];dot(c,x,y,1,col,w*1.25)
def cross(c,x,y,p,s=120):
    if p<=0:return
    s*=p;c.set_line_cap(C.LINE_CAP_ROUND)
    for w,cc in((62,(255,255,255)),(42,(228,36,30))):
        c.set_line_width(w);rgb(c,cc,1);c.move_to(x-s,y-s);c.line_to(x+s,y+s);c.move_to(x+s,y-s);c.line_to(x-s,y+s);c.stroke()
def ctr(r):r=np.array(r);return [(r[:,0].min()+r[:,0].max())/2,(r[:,1].min()+r[:,1].max())/2]
MEc,FLc,VAc,NYc,VTc,OHc=[-69.1,45.3],[-81.5,28.2],[-78.6,37.5],[-76.3,42.8],[-72.7,44.1],[-82.8,40.3]
xy=lambda v,p:v.fwd([p])[0]

import ctypes
_L=ctypes.CDLL('./terr.so');_f=ctypes.POINTER(ctypes.c_float);_u=ctypes.POINTER(ctypes.c_ubyte);F_=ctypes.c_float;fp_=lambda a:a.ctypes.data_as(_f);up_=lambda a:a.ctypes.data_as(_u)
def pyr(t):T=cv2.imread(t) if isinstance(t,str) else t;h,w=T.shape[:2];return [np.ascontiguousarray(T),np.ascontiguousarray(cv2.resize(T,(w//2,h//2),interpolation=cv2.INTER_AREA)),np.ascontiguousarray(cv2.resize(T,(w//4,h//4),interpolation=cv2.INTER_AREA))]
TA,TC,TG=pyr('T.png'),pyr('TC.png'),pyr('TG.png');PRM=np.load('PRM.npy').astype(np.float32);Z0=np.zeros_like(PRM);_g=json.load(open('geo24.json'));B49=_g['Y49'];CT=np.array(_g['CT']);RT=np.array(_g['RT']);RL=np.r_[0,np.cumsum(np.hypot(*np.diff(RT,axis=0).T))]
RDH=(255,140,122);NV=(24,34,54);HI=(255,206,60);LOP=(8,92,140);RDP=(170,26,28);GRP=(18,120,62);GRH=(130,240,160);BLH=(140,215,255);HAZE=(176,206,228);ZS=1.;CAP2=(190,30,36);USP=(20,70,150);BUS=(255,190,20)
_sk={}
def sky_(hor):
    k=int(hor)
    if k not in _sk:
        o=np.zeros((H,W,4),np.uint8);o[...,3]=255;u=np.clip(np.arange(H)/max(1,hor+8),0,1)**1.1
        for i,(a,b) in enumerate(zip((132,72,24),HAZE[::-1])):o[...,i]=(a+(b-a)*u)[:,None]
        _sk.clear();_sk[k]=o
    return _sk[k].copy()
hz_=lambda x,y:0.
class TV:
    def __init__(s,cx,cy,cz,yaw,f=1500.,hor=430.):s.cx,s.cy,s.cz,s.yaw,s.f,s.hor=cx,cy,cz,yaw,f,hor;s.fx,s.fy=math.cos(yaw),math.sin(yaw)
    def pt(s,x,y,h=None,up=0):
        h=hz_(x,y) if h is None else h;a,b=x-s.cx,y-s.cy;d=a*s.fx+b*s.fy;r=-a*s.fy+b*s.fx
        if d<2:return None
        return W/2+r/d*s.f,s.hor-((h+up)*ZS-s.cz)*s.f/d,d
def cam(t,*K):                                   # K: (t, camx, camy, alt, lookx, looky, f, horizon)
    T=[k[0] for k in K];A=np.array([k[1:] for k in K],float);i=int(clip(np.searchsorted(T,t,'right')-1,0,len(K)-2));n=len(K);h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):
        if j==0:return (A[1]-A[0])/(T[1]-T[0])*.7
        if j==n-1:return (A[-1]-A[-2])/(T[-1]-T[-2])*.7
        return (A[j+1]-A[j-1])/(T[j+1]-T[j-1])
    p=(2*w**3-3*w*w+1)*A[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*A[i+1]+(w**3-w*w)*h*m(i+1);return TV(p[0],p[1],p[2],math.atan2(p[4]-p[1],p[3]-p[0]),p[5],p[6])
def flat3(v,Ho,TT,M,dk,hz):
    o=sky_(v.hor);dep=np.full((H,W),1e9,np.float32);hc=(F_*3)(*HAZE[::-1]);h,w=Ho.shape
    _L.render(fp_(Ho),w,h,*[up_(q) for q in TT],fp_(M),F_(-1e4),F_(v.cx),F_(v.cy),F_(v.cz),F_(v.yaw),F_(v.f),F_(v.hor),F_(1.),F_(hz[0]),F_(hz[1]),hc,o.ctypes.data_as(_u),dep.ctypes.data_as(_f),W,H,F_(0))
    if dk!=1:o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255
    o=np.ascontiguousarray(o);v.dep=dep;return o,ctx(o)
def box3(c,v,x,y,z,a,L,B,Hh,col,al=1,deck=None):  # a simple solid boat hull in the 3D view
    ca,sa=math.cos(a),math.sin(a);Q=[(L/2,B/2),(L/2,-B/2),(-L/2,-B/2),(-L/2,B/2)];Q=[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in Q];lo=[v.pt(*q,z) for q in Q];hi=[v.pt(*q,z+Hh) for q in Q]
    if any(k is None for k in lo+hi) or al<=0:return
    F=[(-sum(lo[i][2] for i in(j,(j+1)%4)),j) for j in range(4)]
    for _,j in sorted(F):
        k=(j+1)%4;s=.55+.25*(j%2);c.move_to(*lo[j][:2]);c.line_to(*lo[k][:2]);c.line_to(*hi[k][:2]);c.line_to(*hi[j][:2]);c.close_path();rgb(c,tuple(q*s for q in col),al);c.fill()
    c.move_to(*hi[0][:2]);[c.line_to(*p[:2]) for p in hi[1:]];c.close_path();rgb(c,deck or col,al);c.fill_preserve();c.set_line_width(2);c.set_source_rgba(.05,.07,.1,.6*al);c.stroke()

def top(c):topd(c,.62);capd(c)
def cg(t,*K):                                    # K: (t, look x, look y, distance, side step, height, lens, screen y of the look point)
    T=[k[0] for k in K];A=np.array([k[1:] for k in K],float);A[:,2]=np.log(A[:,2]);i=int(clip(np.searchsorted(T,t,'right')-1,0,len(K)-2));n=len(K);h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):
        if j==0:return (A[1]-A[0])/(T[1]-T[0])*.7
        if j==n-1:return (A[-1]-A[-2])/(T[-1]-T[-2])*.7
        return (A[j+1]-A[j-1])/(T[j+1]-T[j-1])
    p=(2*w**3-3*w*w+1)*A[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*A[i+1]+(w**3-w*w)*h*m(i+1);return cv_(*p[:2],math.exp(p[2]),*p[3:])
def cv_(lx,ly,d,dx,alt,f,Y):D=math.hypot(d,dx);return TV(lx+dx,ly+d,alt*d,math.atan2(-d,-dx),f,Y-alt*d*f/D)
def mp(v,T=None,up_h=0.,dk=1.,hz=(2600,5200)):f,c=flat3(v,PRM*up_h if up_h>0 else Z0,T or TA,Z0,dk,hz);return f,c
def mixT(A,B,u):
    if u<=.01:return A
    if u>=.99:return B
    return [np.ascontiguousarray(cv2.addWeighted(a,1-u,b,u,0)) for a,b in zip(A,B)]
def rat(u):d=clip(u)*RL[-1];return np.array([np.interp(d,RL,RT[:,0]),np.interp(d,RL,RT[:,1])])
U1=float(RL[np.argmax(RT[:,1]<B49)]/RL[-1]);U2=float(RL[len(RT)-1-np.argmax(RT[::-1,1]<B49)]/RL[-1])
def pj(v,P,h=0.):return [v.pt(x,y,h) for x,y in P]
def rl(c,v,P,col,w=15,dash=None,h=.6,al=1.):
    Q=[p for p in pj(v,P,h)];s=[];
    for p in Q+[None]:
        if p is None:
            if len(s)>1:lin(c,np.array(s),w,col,al,26,dash)
            s=[]
        else:s.append(p[:2])
def road(c,v,u0=0.,u1=1.,col=HI,w=14,al=1.):
    n=max(2,int((u1-u0)*260));u1>u0 and rl(c,v,[rat(mix(u0,u1,i/n)) for i in range(n+1)],col,w,al=al)
def wall(c,v,x0,x1,h,col=(255,70,60),al=.55,t=0,n=90):
    if h<=0:return
    X=np.linspace(x0,x1,n);lo=pj(v,[(x,B49) for x in X]);hi=pj(v,[(x,B49) for x in X],h);s=[]
    for a,b in list(zip(lo,hi))+[(None,None)]:
        if a is None or b is None:
            if len(s)>1:
                y0=min(q[1][1] for q in s);y1=max(q[0][1] for q in s);k=C.LinearGradient(0,y0,0,y1);k.add_color_stop_rgba(0,*[z/255 for z in col],al*.55);k.add_color_stop_rgba(1,*[z/255 for z in col],al);c.move_to(*s[0][0][:2]);[c.line_to(*q[0][:2]) for q in s[1:]];[c.line_to(*q[1][:2]) for q in s[::-1]];c.close_path();c.set_source(k);c.fill()
                lin(c,np.array([q[1][:2] for q in s]),7,WH,.95,14);lin(c,np.array([q[0][:2] for q in s]),9,col,1,16)
            s=[]
        else:s.append((a,b))
def quad(c,v,P,col,al=1.):
    Q=[v.pt(*p) for p in P]
    if None in Q:return
    c.move_to(*Q[0][:2]);[c.line_to(*q[:2]) for q in Q[1:]];c.close_path();rgb(c,col,al);c.fill()
def bus(c,v,x,y,a,s=1.,z=0.):
    ca,sa=math.cos(a),math.sin(a);W2=lambda p,q,h:(x+(p*ca-q*sa)*s,y+(p*sa+q*ca)*s,z+h*s);g=v.pt(x,y,0)
    if g is None:return
    box3(c,v,x,y,z+.0,a,27*s,9*s,1.4*s,(30,32,38),1);parts=[(-2,23,9,9.4,1.4),(11.4,5,8,5.2,1.4)]
    cx=lambda p:math.hypot(x+p*ca*s-v.cx,y+p*sa*s-v.cy)
    for p,L,B,Hh,zz in sorted(parts,key=lambda q:-cx(q[0])):box3(c,v,x+p*ca*s,y+p*sa*s,z+zz*s,a,L*s,B*s,Hh*s,BUS,1,(255,226,120))
    sd=1 if (-(v.cx-x)*sa+(v.cy-y)*ca)>0 else -1;q=4.56*sd
    for i in range(6):p0=-12.6+i*3.6;quad(c,v,[W2(p0,q,6.2),W2(p0+2.7,q,6.2),W2(p0+2.7,q,9.2),W2(p0,q,9.2)],(28,44,72));quad(c,v,[W2(p0+.7,q,6.2),W2(p0+2.0,q,6.2),W2(p0+2.0,q,8.2),W2(p0+.7,q,8.2)],((255,190,140),(200,140,100),(250,210,170))[i%3])
    for zz in(3.2,5.0):quad(c,v,[W2(-13.5,q,zz),W2(9.4,q,zz),W2(9.4,q,zz+.55),W2(-13.5,q,zz+.55)],(20,20,22))
    fr=1 if ((v.cx-x)*ca+(v.cy-y)*sa)>0 else -1;e=9.56 if fr>0 else -13.56
    quad(c,v,[W2(e,-3.6,6.8),W2(e,3.6,6.8),W2(e,3.6,9.6),W2(e,-3.6,9.6)],(40,60,92) if fr>0 else (30,44,66))
    en=abs((v.cx-x)*ca+(v.cy-y)*sa)/max(1,math.hypot(v.cx-x,v.cy-y))
    for qq in((-3.,3.) if en>.30 else ()):
        k=v.pt(*W2(13.95 if fr>0 else -13.6,qq,3.4 if fr>0 else 3.0));r=1500/k[2]*.9*s if k else 0
        if k:rgb(c,(255,250,210) if fr>0 else (255,40,30),1);c.arc(k[0],k[1],max(2,r*v.f/1500),0,7);c.fill()
    for p in(-8.5,9.5):
        k=v.pt(*W2(p,4.7*sd,1.7));r=v.f/k[2]*1.9*s if k else 0
        if k:c.set_source_rgb(.06,.06,.07);c.arc(k[0],k[1],r,0,7);c.fill();c.set_source_rgb(.6,.6,.64);c.arc(k[0],k[1],r*.45,0,7);c.fill()
def busat(c,v,u,s,rev=False):a,b=rat(max(0,u-.006)),rat(min(1,u+.006));p=rat(u);d=(b-a)*(-1 if rev else 1);bus(c,v,p[0],p[1],math.atan2(d[1],d[0]),s);return v.pt(p[0],p[1],14*s)
def lb(c,v,s_,q,x,y,t,a,col,dy=0,m=150,h=0.):
    p=v.pt(x,y,h)
    if p and -80<p[0]<W+80:P1(c,s_,q,p[0],p[1]+dy,t,a,col,m)
def badge(c,x,y,n,p,r=60,col=(214,34,40)):
    if p<=.01:return
    c.save();c.translate(x,y);c.scale(p,p);c.set_source_rgba(.03,.05,.1,.85);c.arc(0,0,r+10,0,7);c.fill();rgb(c,col,1);c.arc(0,0,r,0,7);c.fill();c.set_line_width(6);c.set_source_rgb(1,1,1);c.arc(0,0,r,0,7);c.stroke();su,ww,hh=text2(str(n),int(r*1.25),WH);c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
TR=.41                                           # share of the trip spent driving each way; the rest is a stop at school
def trip(t,a,b):q=(t-a)/(b-a);return (min(1.,q/TR),False) if q<.5 else (min(1.,(1-q)/TR),q>1-TR)
CTI=lambda a,b:[a+(b-a)*k for k in(U1*TR,U2*TR,1-U2*TR,1-U1*TR)]
LOOK=(1440,540)
def shuttle(t,a,b,v,c,s,up=22):                  # bus drives there and back; numbered borders
    u,rv=trip(clip(t,a,b-.001),a,b);road(c,v,0,1,(255,255,255),13,.85);wall(c,v,520,2580,up,t=t);k=busat(c,v,u,s,rv);T=CTI(a,b);n=sum(t>=q for q in T);P=[(rat(U1),-1),(rat(U2),1)]
    for i,q in enumerate(T):
        z=t-q
        if 0<=z<.5:p=rat(U1 if i in(0,3) else U2);d=v.pt(p[0],p[1],up*.5);d and (c.set_line_width(14*(1-z*2)+1),c.set_source_rgba(1,1,1,1-z*2),c.arc(d[0],d[1],40+260*z,0,7),c.stroke())
    return n,T
def hook(t):                                     # 0-4.45
    v=cg(t,(-.2,1430,620,1600,60,1.2,1400,800),(4.6,1430,620,1500,-40,1.2,1400,800));f,c=mp(v,TC,8);n,T=shuttle(t,-.25,4.15,v,c,6.0,34);top(c)
    if n:badge(c,620,960,n,1+.5*math.exp(-(t-T[n-1])*9),74)
    big(c,'THESE KIDS CROSS',160,205,t,-.3,2.12,WH);big(c,'A BORDER',190,350,t,-.3,2.12,RDH);big(c,'4 TIMES A DAY',175,205,t,2.16,4.5,HI);big(c,'TO GO TO SCHOOL',160,350,t,3.3,4.5,WH);return f,c
WS=[np.array(r) for r in GE['ST']['Washington']]
def loc(t):                                      # 4.45-6.0
    v=GC((4.3,-112,44,1500),(5.2,-121,47.6,3600),(6.1,-122.9,48.9,9000))(t,1.,800);f,c=earth(v,1.04);states(c,v,.5,3);f,c=up(f,c,v,'Washington',26*S(t,4.6,5.0)*(1-S(t,5.5,6.0)),HI,.4,14);x,y=v.fwd([(-123.07,48.985)])[0];dot(c,x,y,pop(t,4.9),(255,70,60),26);topd(c,.75);capd(c);big(c,'THEY LIVE HERE',165,205,t,4.5,6.02,WH);big(c,'WASHINGTON STATE',160,350,t,5.0,6.02,HI);return f,c
def pr(t):                                       # 6.0-10.72
    k=S(t,7.1,8.2);v=cg(t,(5.9,985,800,430,-60,.95,1450,800),(7.3,985,800,500,20,.95,1450,790),(10.8,1000,740,800,60,1.05,1450,800));f,c=mp(v,mixT(TG,TC,k),26*S(t,6.05,6.7));wall(c,v,520,2580,20*S(t,7.2,8.0),t=t);top(c)
    lb(c,v,'POINT ROBERTS',56,985,800,t,6.2,(150,96,8),-10,250,26)
    lb(c,v,'USA',84,985,868,t,7.3,USP,0,150);lb(c,v,'CANADA',92,985,600,t,8.0,CAP2,0,220)
    big(c,'POINT ROBERTS',165,205,t,6.02,7.1,HI);big(c,'PART OF THE US',165,205,t,7.14,8.6,WH);big(c,'HANGING OFF',175,205,t,8.64,10.74,WH);big(c,'CANADA',215,355,t,9.6,10.74,RDH);return f,c
def sky2(c,y,A=(.16,.46,.80),B=(.78,.90,.97)):k=C.LinearGradient(0,0,0,y);k.add_color_stop_rgb(0,*A);k.add_color_stop_rgb(1,*B);c.set_source(k);c.paint()
def school(t):                                   # 10.72-14.72
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);sky2(c,1100);z=mix(1.,1.06,R(t,10.7,14.8));c.translate(540,1050);c.scale(z,z);c.translate(-540,-1050)
    for x,s in((60,1.2),(180,.9),(900,1.),(1030,1.3)):
        for j in range(3):c.move_to(x-95*s*(1-j*.2),1120-150*s*j);c.line_to(x,1120-150*s*(j+1.7));c.line_to(x+95*s*(1-j*.2),1120-150*s*j);c.close_path();c.set_source_rgb(.12,.36,.26);c.fill()
    c.set_source_rgb(.36,.62,.30);c.rectangle(-60,1100,1220,900);c.fill()
    k=S(t,12.6,13.1);yo=-110*k;c.save();c.translate(0,yo*.0)
    c.set_source_rgb(.80,.24,.20);c.rectangle(310,820,460,290);c.fill();c.move_to(280,820);c.line_to(540,650);c.line_to(800,820);c.close_path();c.set_source_rgb(.96,.96,.98);c.fill();c.set_source_rgb(.80,.24,.20);c.rectangle(505,590,70,90);c.fill();c.move_to(492,592);c.line_to(540,540);c.line_to(588,592);c.close_path();c.set_source_rgb(.96,.96,.98);c.fill();c.set_source_rgb(.95,.75,.2);c.arc(540,636,18,0,7);c.fill()
    c.set_source_rgb(.28,.16,.12);c.rectangle(492,960,96,150);c.fill()
    for x in(350,650):c.set_source_rgb(1,.92,.62);c.rectangle(x,900,90,96);c.fill();c.set_line_width(7);c.set_source_rgb(.96,.96,.98);c.rectangle(x,900,90,96);c.move_to(x+45,900);c.line_to(x+45,996);c.stroke()
    su,ww,hh=text2('SCHOOL',46,(30,40,60));c.set_source_surface(su,540-ww/2,845-hh/2);c.paint();c.restore()
    for i in range(5):man(c,300+i*46+(80 if i>1 else 0)*0+260*(i>2),1142+5*abs(math.sin(t*5+i)),2.4,((255,120,80),(60,130,230),(255,200,60),(235,90,150),(90,200,120))[i],pop(t,10.9+i*.09))
    c.identity_matrix();top(c);G=('K','1','2','3')
    if t>12.7:
        for i in range(4):
            a=12.75+i*.22;p=pop(t,a) if i<3 else pop(t,13.72);x=186+i*236;ok_=i<3
            if p>.01:
                c.save();c.translate(x,560);c.scale(p,p);c.set_source_rgba(.03,.05,.1,.9);c.rectangle(-98,-98,196,196);c.fill();rgb(c,(24,140,72) if ok_ else (196,34,36),1);c.rectangle(-88,-88,176,176);c.fill();su,ww,hh=text2(G[i],110,WH);c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
                if not ok_:cross(c,x,560,p,88)
    big(c,'ONE TINY',185,205,t,10.76,12.7,WH);big(c,'SCHOOL',215,360,t,11.4,12.7,HI);big(c,'STOPS AFTER',175,205,t,12.78,14.75,WH);big(c,'2ND GRADE',195,350,t,13.6,14.75,RDH);return f,c
def drive(t):                                    # 14.72-20.9
    u=float(np.interp(t,[14.8,16.0,17.2,18.3,19.2,20.5],[.0,U1*.55,U1*1.05+.05,.45,.80,1.]));p=rat(u);fu=np.mean([rat(clip(u+q)) for q in np.linspace(-.05,.07,13)],0);d_=float(np.interp(t,[14.7,16.6,17.8,19.0,20.8],[330,400,640,640,430]));v=cv_(fu[0],fu[1],d_,mix(-90,90,R(t,14.7,20.9)),.95,1450,800);f,c=mp(v,mixT(TA,TC,S(t,16.9,17.4)),8);road(c,v,0,1,(255,255,255),12,.5);road(c,v,0,u,HI,17);wall(c,v,520,2580,20,t=t);busat(c,v,u,2.5);top(c)
    lb(c,v,'BLAINE',60,1890,780,t,19.6,(150,96,8),90,190);lb(c,v,'CANADA',84,1250,250,t,17.4,CAP2,0,265);lb(c,v,'BOUNDARY BAY',56,1290,560,t,18.1,LOP,0,240) if t<19.5 else None
    big(c,'THEN THE BUS',165,205,t,14.76,17.24,WH);big(c,'GOES TO BLAINE',165,350,t,16.1,17.24,HI);big(c,'INTO CANADA',175,205,t,17.28,18.2,RDH);big(c,'AROUND THE BAY',165,205,t,18.24,19.1,BLH);big(c,'AND BACK INTO',170,205,t,19.14,20.9,WH);big(c,'THE US',215,355,t,19.8,20.9,HI);return f,c
def four(t):                                     # 20.9-22.4
    v=cg(t,(20.7,1430,620,1540,-50,1.2,1400,800),(22.6,1430,620,1480,50,1.2,1400,800));f,c=mp(v,TC,8);road(c,v,0,1,HI,17);wall(c,v,520,2580,30,t=t);top(c);a,b=rat(U1),rat(U2);A_,B_=v.pt(*a,34),v.pt(*b,34)
    for i,(q,dx,dy) in enumerate(((A_,-78,-95),(B_,-150,-95),(B_,22,-95),(A_,94,-95))):badge(c,clip(q[0]+dx,80,W-80),q[1]+dy,i+1,pop(t,20.92+i*.19),62,(24,110,200) if i<2 else (214,90,20))
    P1(c,'MORNING',56,610,890,t,21.0,(24,110,200),160);P1(c,'AFTERNOON',56,610,1005,t,21.28,(214,90,20),190);big(c,'4 CROSSINGS',185,205,t,20.92,24.0,HI);return f,c
LN=[(-95.15+(-123.3+95.15)*i/90,49.) for i in range(91)]
def line_(t):                                    # 24.0-29.3
    v=GC((23.8,-104,46,1150),(25.6,-108,47.5,1500),(27.8,-114,48.6,2300),(29.5,-120,48.9,4200))(t,1.,800);f,c=earth(v,1.0);states(c,v,.30,2);c._s.flush();k=.55*S(t,24.0,25.4);f=np.ascontiguousarray(cv2.addWeighted(f,1-k,cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGRA2GRAY),cv2.COLOR_GRAY2BGRA),k,0));c=ctx(f);grade(c,(.62,.44,.18),.20*S(t,24.0,25.4))
    if t>25.6:ln(c,v,LN[:61],1,(255,235,200),8,0,.7)
    if t>26.6:ln(c,v,LN[60:],S(t,26.9,28.9),(255,80,64),18,t)
    topd(c,.75);capd(c);a=v.fwd([(-112,53)])[0];b=v.fwd([(-112,44)])[0];P1(c,'BRITISH LAND',54,a[0],a[1],t,27.1,CAP2,240) if t<29 else None;P1(c,'UNITED STATES',54,b[0],b[1],t,26.7,USP,250) if t<29 else None
    big(c,'HOW DID THIS',170,205,t,24.02,25.5,WH);big(c,'HAPPEN?',205,350,t,25.0,25.5,HI) if t<25.52 else None;big(c,'1846',300,240,t,25.6,27.6,HI);big(c,'ONE STRAIGHT',170,205,t,27.64,29.32,WH);big(c,'BORDER LINE',180,350,t,28.6,29.32,RDH);return f,c
def dip(t):                                      # 30.72-35.1
    v=cg(t,(30.6,985,775,560,-330,.75,1450,800),(32.6,985,785,470,-230,.8,1450,810),(35.2,985,790,440,-120,.85,1450,810));k=S(t,32.0,32.7);f,c=mp(v,mixT(TA,TG,k),24*k);wall(c,v,520,mix(520,2580,S(t,30.6,31.6)),26,t=t);top(c)
    Q=[q[:2] for q in pj(v,np.r_[CT,CT[:1]],24*k) if q];k>.5 and lin(c,np.array(Q),11,HI,1,24)
    lb(c,v,'49TH PARALLEL',54,985,B49,t,31.2,RDP,-90,240,26);lb(c,v,'4.9 SQUARE MILES',60,985,830,t,33.9,(150,96,8),0,290,24)
    big(c,'THIS LITTLE PIECE',160,205,t,30.76,32.0,WH);big(c,'DIPPED JUST BELOW',160,205,t,32.04,33.36,WH);big(c,'THE LINE',210,355,t,32.7,33.36,RDH);big(c,'LESS THAN',180,205,t,33.4,35.14,WH);big(c,'5 SQUARE MILES',165,350,t,33.8,35.14,HI);return f,c
def people(t):                                   # 36.84-39.0
    v=cg(t,(36.7,985,808,480,-150,.9,1450,860),(39.1,985,808,420,60,.9,1450,860));f,c=mp(v,TG,22);top(c);rr=np.random.default_rng(3);n=0;P=[]
    while len(P)<60:
        x,y=rr.uniform(895,1085),rr.uniform(760,865)
        if PRM[int(y),int(x)]>.95:P.append((x,y))
    for i,(x,y) in enumerate(sorted(P,key=lambda p:p[1])):q=v.pt(x,y,22);p=pop(t,37.0+.02*((i*37)%60));p>.05 and man(c,q[0],q[1]-8,1.7*p,((255,120,80),(90,170,255),(255,210,80),(235,110,170))[i%4])
    big(c,'TODAY',185,205,t,36.64,37.5,WH);big(c,f'{int(round(1200*S(t,37.5,38.3)/10)*10):,}',250,215,t,37.54,39.05,HI);big(c,'PEOPLE LIVE HERE',160,365,t,38.0,39.05,WH);return f,c
def shop(c,x,y,k,p,ok_,q):
    if p<=.01:return
    c.save();c.translate(x,y);c.scale(p*1.0,p*1.0);cl=((36,140,84),(226,232,240),(120,190,230),(120,200,150))[k];c.set_source_rgba(0,0,0,.35);c.rectangle(-196,-150,404,322);c.fill();rgb(c,cl,1);c.rectangle(-200,-160,400,320);c.fill();c.set_source_rgb(.10,.14,.22);c.rectangle(-200,-160,400,74);c.fill();su,ww,hh=text2(('GROCERY','HOSPITAL','DENTIST','PHARMACY')[k],48,WH);c.set_source_surface(su,-ww/2,-123-hh/2);c.paint()
    c.set_source_rgb(.16,.24,.34);c.rectangle(-44,40,88,120);c.fill()
    for xx in(-164,84):c.set_source_rgb(1,.93,.66);c.rectangle(xx,-40,80,80);c.fill()
    if k in(1,3):cc=(.85,.12,.12) if k==1 else (.05,.5,.25);c.set_source_rgb(*cc);c.rectangle(-14,-66,28,90);c.fill();c.rectangle(-45,-35,90,28);c.fill()
    if k==2:c.set_source_rgb(1,1,1);c.move_to(-34,-64);c.curve_to(-10,-50,10,-50,34,-64);c.curve_to(54,-30,30,0,22,30);c.curve_to(14,34,10,0,0,-6);c.curve_to(-10,0,-14,34,-22,30);c.curve_to(-30,0,-54,-30,-34,-64);c.fill()
    if k==0:c.set_line_width(9);c.set_source_rgb(1,1,1);c.move_to(-46,-60);c.line_to(-28,-60);c.line_to(-18,-4);c.line_to(32,-4);c.line_to(44,-46);c.line_to(-24,-46);c.stroke();[ (c.arc(z,14,9,0,7),c.fill()) for z in(-10,26)]
    c.restore();w=pop(t_[0],q)
    if w>.01:
        if ok_:
            c.set_line_cap(C.LINE_CAP_ROUND)
            for ww,cc in((58,WH),(38,(30,170,80))):c.set_line_width(ww);rgb(c,cc,1);c.move_to(x-80*w,y+20);c.line_to(x-16,y+20+62*w);c.line_to(x+92*w,y+20-70*w);c.stroke()
        else:cross(c,x,y+12,w,96)
t_=[0]
def shops(t):                                    # 39.0-43.3
    t_[0]=t;v=cg(t,(38.9,985,808,420,60,.9,1450,860),(43.4,985,808,470,200,.9,1450,860));f,c=mp(v,TG,22,.45);top(c);A=(39.3,40.7,41.5,42.3)
    for k in range(4):shop(c,300 if k%2==0 else 780,(620,985)[k//2],k,pop(t,39.05+k*.10,.25),k==0,A[k])
    big(c,'1 GROCERY STORE',165,205,t,39.06,40.42,GRH);big(c,'NO HOSPITAL',185,215,t,40.40,41.34,RDH);big(c,'NO DENTIST',190,215,t,41.38,42.18,RDH);big(c,'NO PHARMACY',185,215,t,42.22,43.32,RDH);return f,c
def closed(t):                                   # 43.3-46.96
    k=S(t,44.5,45.1);v=cg(t,(43.2,985,775,420,-60,.9,1450,850),(45.2,985,770,470,20,.9,1450,850),(47.1,985,775,560,120,.95,1450,840));f,c=mp(v,TC,8,mix(1,.72,k));road(c,v,0,.4,(255,255,255),12,.5);u=U1*mix(.25,.86,S(t,43.3,44.6));wall(c,v,520,2580,mix(20,46,k),(255,40,34),mix(.5,.86,k),t);busat(c,v,u,2.5);top(c);d=v.pt(985,B49,46)
    P1(c,'CLOSED',96,540,d[1]-70,t,44.7,RDP,290);big(c,'2020',290,235,t,43.22,44.5,HI);big(c,'THE BORDER',180,205,t,44.54,45.5,WH);big(c,'CLOSED',220,355,t,44.96,45.5,RDH);big(c,'THE WHOLE TOWN',165,205,t,45.54,46.98,WH);big(c,'WAS STRANDED',175,350,t,46.2,46.98,RDH);return f,c
FY=np.array([(972,872),(985,905),(1100,960),(1350,940),(1600,860),(1740,800),(1786,792)],float);FL=lens(FY)
def fat(u):d=clip(u)*FL[-1];return np.array([np.interp(d,FL,FY[:,0]),np.interp(d,FL,FY[:,1])])
def ferry(t):                                    # 46.96-50.0
    v=cg(t,(46.8,1040,870,520,-120,.9,1450,850),(48.6,1330,880,700,0,.95,1450,850),(50.1,1650,810,640,120,.95,1450,830));f,c=mp(v,TC,8);wall(c,v,520,2580,34,(255,40,34),.7,t);u=.04+.90*R(t,46.9,50.0);n=60;rl(c,v,[fat(i/n) for i in range(n+1)],WH,9,[20,18],al=.7);rl(c,v,[fat(u*i/n) for i in range(n+1)],BLH,15);p=fat(u);q=fat(u+.02)-fat(u-.02);a=math.atan2(q[1],q[0]);ca,sa=math.cos(a),math.sin(a)
    box3(c,v,p[0],p[1],0,a,64,22,8,(28,70,130),1,(230,234,240));box3(c,v,p[0]-6*ca,p[1]-6*sa,8,a,40,17,9,(244,246,250),1,(214,60,50));box3(c,v,p[0]+6*ca,p[1]+6*sa,17,a,12,10,6,(60,90,130),1,(244,246,250));top(c);k=v.pt(p[0],p[1],26);P1(c,'FERRY',54,k[0],k[1]-60,t,47.2,LOP,150);lb(c,v,'POINT ROBERTS',50,985,810,t,47.0,(150,96,8),-30,240);lb(c,v,'USA',84,1880,880,t,48.8,USP,0,150)
    big(c,'AN EMERGENCY',170,205,t,47.0,49.0,WH);big(c,'FERRY',220,355,t,47.7,49.0,BLH);big(c,'TO THEIR OWN',170,205,t,48.95,50.02,WH);big(c,'COUNTRY',210,355,t,49.2,50.02,HI);return f,c
def one(t):                                      # 50.0-52.08
    v=cg(t,(49.9,1240,740,1500,-160,1.1,1400,860),(52.2,1250,735,1250,120,1.1,1400,840));f,c=mp(v,TC,14);wall(c,v,500,mix(640,2580,S(t,49.95,51.0)),40,(255,60,50),.75,t);top(c);lb(c,v,'CANADA',96,1240,430,t,50.1,CAP2,0,220);lb(c,v,'USA',96,985,905,t,50.1,USP,60,160);big(c,'ALL BECAUSE OF',165,205,t,49.82,52.1,WH);big(c,'1 STRAIGHT LINE',165,350,t,50.6,52.1,RDH);return f,c
def end(t):                                      # 52.08-55
    v=cg(t,(52.0,1430,620,1480,-50,1.2,1400,800),(55.1,1430,620,1600,60,1.2,1400,800));f,c=mp(v,TC,8);n,T=shuttle(t,52.0,55.6,v,c,6.0,34);n=1+int(clip((t-53.55)/.24,0,3)) if t>53.55 else 0;top(c)
    if n:badge(c,620,960,n,1+.5*math.exp(-((t-53.55)%.24 if n<4 else t-54.27)*9),74)
    big(c,'KIDS ARE STILL',170,205,t,52.12,53.55,WH);big(c,'CROSSING IT',180,350,t,52.9,53.55,RDH) if t<53.57 else None;big(c,'4 TIMES',215,215,t,53.6,60,HI);big(c,'A DAY',215,398,t,54.2,60,WH);return f,c
def scene(t):
    if t<4.45:return hook(t)
    if t<6.0:return loc(t)
    if t<10.72:return pr(t)
    if t<14.72:return school(t)
    if t<20.9:return drive(t)
    if t<22.4:return four(t)
    if t<24.0:f,c=photo('ph_can',t,22.4,24.0,'REAL PHOTO: BORDER AT BLAINE',.42,.6,1.0,1.18);big(c,'EVERY SINGLE',175,205,t,22.2,24.02,WH);big(c,'SCHOOL DAY',185,350,t,23.0,24.02,HI);return f,c
    if t<29.35:return line_(t)
    if t<30.72:f,c=photo('ph_mark',t,29.35,30.72,'REAL PHOTO: MARKER, 1861',.5,.3,1.0,1.16);big(c,'THE 49TH',190,205,t,29.15,30.75,WH);big(c,'PARALLEL',205,355,t,29.15,30.75,HI);return f,c
    if t<35.1:return dip(t)
    if t<36.84:f,c=photo('ph_sign',t,35.1,36.84,'REAL PHOTO: BORDER WARNING SIGN',.47,.45,1.0,1.35);big(c,'CUT OFF FROM',170,205,t,34.9,36.86,WH);big(c,'THE REST',205,355,t,35.6,36.86,RDH);return f,c
    if t<39.0:return people(t)
    if t<43.3:return shops(t)
    if t<46.96:return closed(t)
    if t<50.0:return ferry(t)
    if t<52.08:return one(t)
    return end(t)
J=json.load(open('w.json'));WD=[['Atchafalaya' if q[0]=='Achafalaya' else q[0],*q[1:]] for q in J['words']]
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short24-four-border-crossings-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('forty-ninth','49th').replace('twelve hundred','1,200').replace('the US and','the U.S. and').split()
assert len(TK)==len(WD),(len(TK),len(WD),[(a,b[0]) for a,b in zip(TK,WD) if re.sub(r'\W','',a).lower()!=re.sub(r'\W','',b[0]).lower()][:6])
ST=[(k,WD[i][1]) for i,k in enumerate(TK)]
CAP=[];cur=[]
for j,(k,s) in enumerate(ST):
    cur.append((k,s));nx=ST[j+1] if j+1<len(ST) else None
    if not nx or k[-1] in '.?!:' or (k[-1]==',' and (len(cur)>=2)) or len(' '.join(a for a,_ in cur))+1+len(nx[0])>21 or len(cur)>=4:
        e=nx[1] if nx else 55.0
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
CUT=[4.45,6.0,10.72,14.72,20.9,22.4,24.0,29.35,30.72,35.1,36.84,39.0,43.3,46.96,50.0,52.08]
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
