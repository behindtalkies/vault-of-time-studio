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
P_={n:pic4(n) for n in('ph_whit','ph_bad','ph_lake')};PB={}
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
    if p<=0:return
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
    f[y0:y0+ch]=cv2.add(cv2.multiply(f[y0:y0+ch],255-m,scale=1/255),cv2.multiply(g,m,scale=1/255));f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);topd(c,.6);capd(c);pill(c,s_,44,W/2,1170,t,a+.08,(24,34,54));return f,c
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
_L=ctypes.CDLL('./terr.so');_f=ctypes.POINTER(ctypes.c_float);_u=ctypes.POINTER(ctypes.c_ubyte);F_=ctypes.c_float
TZ=np.load('Z.npy');TT_=[np.ascontiguousarray(np.load(f'T{i}.npy')) for i in range(3)];TM_=np.load('M.npy');TH,TW=TZ.shape
RDH=(255,140,122);NV=(24,34,54);HI=(255,206,60);LO=(70,215,245);HIP=(150,96,8);LOP=(8,92,140);RDP=(170,26,28);GRP=(18,120,62);HAZE=(160,196,222);PK=(550.5,475.);BD=(1620.,775.);ZS=2.2/123
hz_=lambda x,y:float(TZ[int(clip(round(y),0,TH-1)),int(clip(round(x),0,TW-1))])
SKY=np.zeros((H,W,4),np.uint8);SKY[...,3]=255
for y_ in range(H):u_=clip(y_/620.);SKY[y_,:,:3]=[mix(a,b,u_**1.1) for a,b in zip((132,72,24),HAZE[::-1])]
class TV:
    def __init__(s,cx,cy,cz,yaw,f=1500.,hor=430.):s.cx,s.cy,s.cz,s.yaw,s.f,s.hor=cx,cy,cz,yaw,f,hor;s.fx,s.fy=math.cos(yaw),math.sin(yaw)
    def pt(s,x,y,h=None,up=0):
        h=hz_(x,y) if h is None else h;a,b=x-s.cx,y-s.cy;d=a*s.fx+b*s.fy;r=-a*s.fy+b*s.fx
        if d<2:return None
        return W/2+r/d*s.f,s.hor-((h+up)*ZS-s.cz)*s.f/d,d
def terr(v,t=0,hz=(520,1750),lev=-1e4,dk=1.,storm=0.):
    o=SKY.copy();dep=np.full((H,W),1e9,np.float32);hc=(F_*3)(*[mix(a,b,storm) for a,b in zip(HAZE[::-1],(120,112,104))])
    if storm>0:o=cv2.addWeighted(o,1-storm*.75,np.full_like(o,(104,96,88,255)),storm*.75,0)
    _L.render(TZ.ctypes.data_as(_f),TW,TH,*[q.ctypes.data_as(_u) for q in TT_],TM_.ctypes.data_as(_f),F_(lev),F_(v.cx),F_(v.cy),F_(v.cz),F_(v.yaw),F_(v.f),F_(v.hor),F_(ZS),F_(hz[0]),F_(hz[1]),hc,o.ctypes.data_as(_u),dep.ctypes.data_as(_f),W,H,F_(t))
    if dk!=1:o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255
    o=np.ascontiguousarray(o);v.dep=dep;return o,ctx(o)
def cam(t,*K):                                   # K: (t, camx, camy, alt, lookx, looky, f, horizon)
    T=[k[0] for k in K];A=np.array([k[1:] for k in K],float);i=int(clip(np.searchsorted(T,t,'right')-1,0,len(K)-2));n=len(K);h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):
        if j==0:return (A[1]-A[0])/(T[1]-T[0])*.7
        if j==n-1:return (A[-1]-A[-2])/(T[-1]-T[-2])*.7
        return (A[j+1]-A[j-1])/(T[j+1]-T[j-1])
    p=(2*w**3-3*w*w+1)*A[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*A[i+1]+(w**3-w*w)*h*m(i+1);return TV(p[0],p[1],p[2],math.atan2(p[4]-p[1],p[3]-p[0]),p[5],p[6])
def top(c):topd(c,.55);capd(c)
def beam(c,v,P,col,p=1.,lab=None,lc=NV,ly=None,t=0,q=48,occ=True):
    a=v.pt(*P)
    if a is None or p<=0:return None
    x,y,d=a;tp=min(y-260,430);yt=mix(y,tp,p);w=clip(1500/d*3.2,7,24)
    for ww,al in((w*5,.14),(w*2.6,.28),(w,1)):
        g=C.LinearGradient(0,yt,0,y);g.add_color_stop_rgba(0,*[k/255 for k in col],0);g.add_color_stop_rgba(.35,*[k/255 for k in col],al);g.add_color_stop_rgba(1,*[k/255 for k in col],al);c.set_source(g);c.rectangle(x-ww/2,yt,ww,y-yt);c.fill()
    c.save();c.translate(x,y);c.scale(1,.42);rgb(c,col,1);c.set_line_width(9);c.arc(0,0,(30+14*((t*1.2)%1))*p,0,7);c.stroke();c.arc(0,0,15*p,0,7);c.fill();c.restore()
    if lab:P1(c,lab,q,x,(yt+y)/2-20 if ly is None else ly,10,9,lc,170)
    return x,y,d
VF=lambda t,a,b,o=0:cam(t,(a,330+o,400,262,1120,632,1500,440),(b,352+o,415,240,1120,640,1560,455))
def hook(t):                                     # 0-5.7
    v=cam(t,(0,262,470,214,1000,625,1350,470),(2.3,296,476,196,1000,630,1400,480),(3.9,1000,690,215,1660,800,1500,430),(5.75,1452,790,120,1640,772,1450,470));f,c=terr(v,t);top(c)
    if t<2.40:beam(c,v,PK,HI,1-S(t,2.15,2.38),'HIGHEST' if t<2.2 else None,HIP,None,t,54)
    beam(c,v,BD,LO,1 if t>2.4 else .9,'LOWEST',LOP,None,t,54 if t>2.4 else 44)
    big(c,'HIGHEST POINT',160,205,t,-.3,2.38,HI);big(c,'IN THE LOWER 48',145,340,t,-.3,2.38,WH);big(c,'LOWEST POINT',165,205,t,2.44,5.72,LO);big(c,'RIGHT NEXT DOOR' if 0 else 'ITS NEIGHBOR',165,345,t,4.2,5.72,WH);return f,c
def gauge(c,val,x,col,t,a):                      # height ruler: sea level is a line on it
    p=S(t,a,a+.3)
    if p<=0:return
    y0,y1=560,1180;ys=1105;c.push_group();c.set_source_rgba(.03,.05,.1,.62);c.rectangle(x-62,y0-34,124,y1-y0+68);c.fill();k=(ys-y0)/14505.;yv=ys-val*k if val>=0 else ys-val*k*9
    c.set_source_rgba(1,1,1,.25);c.rectangle(x-9,y0,18,y1-y0);c.fill();rgb(c,col,1);c.rectangle(x-9,min(ys,yv),18,abs(ys-yv));c.fill();c.set_line_width(6);c.set_source_rgb(1,1,1);c.move_to(x-46,ys);c.line_to(x+46,ys);c.stroke();c.move_to(x-44,yv-20);c.line_to(x-14,yv);c.line_to(x-44,yv+20);c.close_path();rgb(c,col,1);c.fill();c.pop_group_to_source();c.paint_with_alpha(p);P1(c,'SEA LEVEL',28,x-(150 if x>500 else -150),ys,t,a+.1,NV,100)
def deep(c,val,x,t,a):                           # its own ruler: only the part below the sea
    p=S(t,a,a+.3)
    if p<=0:return
    ys,yb=640,1130;yv=ys+(yb-ys)*val/282.;c.push_group();c.set_source_rgba(.03,.05,.1,.66);c.rectangle(x-80,ys-60,160,yb-ys+110);c.fill();c.set_source_rgba(1,1,1,.22);c.rectangle(x-24,ys,48,yb-ys);c.fill();c.set_source_rgb(.27,.93,1);c.rectangle(x-24,ys,48,yv-ys);c.fill();c.set_line_width(9);c.set_source_rgb(1,1,1);c.move_to(x-74,ys);c.line_to(x+74,ys);c.stroke();c.pop_group_to_source();c.paint_with_alpha(p);P1(c,'SEA LEVEL',36,x-30,ys-62,t,a+.1,NV,130)
def whit(t):                                     # 7.9-11.3
    a=mix(-.55,.30,R(t,7.8,11.4));v=TV(PK[0]+190*math.cos(a),PK[1]+190*math.sin(a),104,math.pi+a-.03,1750,560);f,c=terr(v,t,(170,900));top(c);u=S(t,8.2,10.4);beam(c,v,PK,HI,1,None,NV,None,t);P1(c,'MOUNT WHITNEY',50,540,1190,t,7.9,HIP,240);gauge(c,14505*u,990,HI,t,8.0);n=f'{int(14505*u):,} FT';big(c,n,185,225,t,8.0,11.4,HI);return f,c
def badw(t):                                     # 13.9-16.85
    v=cam(t,(13.8,1790,960,150,1600,740,1400,430),(16.95,1712,880,78,1600,752,1400,470));f,c=terr(v,t,(260,1100));top(c);u=S(t,14.3,16.0);beam(c,v,BD,LO,1,None,NV,None,t);P1(c,'BADWATER BASIN',50,470,1190,t,13.9,LOP,240);deep(c,282*u,970,t,14.0);big(c,(f'-{int(round(282*u))} FT' if u>.004 else '0 FT'),200,225,t,14.1,15.72,LO);big(c,'282 FT BELOW',160,205,t,15.76,16.9,LO);big(c,'SEA LEVEL',175,350,t,16.05,16.9,WH);return f,c
def mil(t):                                      # 16.85-19.05
    v=cam(t,(16.8,1200,1395,450,1100,640,690,350),(19.1,1096,1425,500,1088,640,690,340));f,c=terr(v,t,(900,1900));top(c);a,b=v.pt(*PK),v.pt(*BD);u=S(t,16.95,17.9)
    P=[v.pt(mix(PK[0],BD[0],i/60),mix(PK[1],BD[1],i/60),5200*math.sin(math.pi*i/60)*.8+mix(4421,-86,i/60)) for i in range(61)];Q=cutline(np.array([p[:2] for p in P]),max(.02,u));lin(c,Q,15,WH,1,26,[36,20],-t*80)
    beam(c,v,PK,HI,.75,'HIGHEST',HIP,None,t,42);beam(c,v,BD,LO,.75,'LOWEST',LOP,None,t,42);big(c,'ONLY',190,205,t,16.96,19.08,WH);big(c,'85 MILES',215,365,t,17.44,19.08,YE);return f,c
_n=700;_ex=np.linspace(-.17,1.13,_n);PRF=np.array([np.mean([hz_(PK[0]+(BD[0]-PK[0])*u+o*3*.27,PK[1]+(BD[1]-PK[1])*u-o*3) for o in range(-1,2)]) if abs(u)>.004 else 4421. for u in _ex]);PRF=np.where((_ex<-.09)&(PRF<800),PRF,PRF)
def prof(t,z=1.,warm=0.,yb=1010,sc=.098,sky=None,shift=0):
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,yb);A=sky or ((.09,.27,.52),(.66,.82,.92));g.add_color_stop_rgb(0,*A[0]);g.add_color_stop_rgb(1,*A[1]);c.set_source(g);c.paint();c.translate(540+shift,yb);c.scale(z,z);c.translate(-540,-yb)
    X=lambda u:60+(u+.10)/1.18*960;Yy=lambda h:yb-h*sc;P=[(X(u),Yy(h)) for u,h in zip(_ex,PRF)]
    g=C.LinearGradient(0,Yy(4400),0,H);[g.add_color_stop_rgb(p,*q) for p,q in((0,(.93,.92,.90)),(.10,(.60,.56,.52)),(.32,(.62,.45,.30)),(.5,(.42,.29,.20)),(1,(.16,.11,.09)))]
    c.move_to(-500,H+300);c.line_to(-500,P[0][1]+90);[c.line_to(*p) for p in P];c.line_to(W+500,P[-1][1]);c.line_to(W+500,H+300);c.close_path();c.set_source(g);c.fill_preserve();c.set_line_width(7);c.set_source_rgba(1,1,1,.85);c.stroke();return f,c,X,Yy
def why(t):                                      # 19.05-20.95
    f,c,X,Yy=prof(t,mix(1.0,1.07,R(t,19,21)));c.set_dash([22,14]);c.set_line_width(5);c.set_source_rgba(.4,.85,1,.95);c.move_to(-50,Yy(0));c.line_to(1130,Yy(0));c.stroke();c.set_dash([]);a,b=(X(0),Yy(4421)),(X(1),Yy(-86));dot(c,*a,pop(t,19.1),HI,24);dot(c,*b,pop(t,19.25),LO,24);P1(c,'MOUNT WHITNEY',40,a[0]+90,a[1]-60,t,19.15,HIP,200);P1(c,'BADWATER',40,b[0]-30,b[1]+80,t,19.3,LOP,140);P1(c,'SEA LEVEL',30,330,Yy(0)+34,t,19.3,NV,110);c.identity_matrix();top(c);big(c,'WHY ARE THEY',165,205,t,19.05,20.98,WH);big(c,'SO CLOSE?',190,355,t,19.6,20.98,YE);return f,c
LAY=((.62,.50,.33),(.72,.40,.26),(.50,.33,.24),(.60,.47,.38),(.36,.26,.22))
def blk(t,s,ri,zm=1.):                                 # crust blocks, s = stretch, ri = rise and drop
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,900);g.add_color_stop_rgb(0,.09,.27,.52);g.add_color_stop_rgb(1,.70,.84,.92);c.set_source(g);c.paint();c.translate(540,1000);c.scale(zm,zm);c.translate(-540,-1000);y0,yb=760,1250;g=C.LinearGradient(0,yb-120,0,H);g.add_color_stop_rgb(0,.86,.34,.12);g.add_color_stop_rgb(1,.30,.08,.05);c.set_source(g);c.rectangle(0,yb-130,W,H);c.fill()
    c.set_source_rgb(.17,.10,.08);c.rectangle(0,y0+125*ri*.8,W,yb-y0);c.fill();n=5;bw=184;gap=mix(0,30,s);tw=n*bw+(n-1)*gap;x=540-tw/2
    for i in range(n):
        up=i%2==0;dy=(-175 if up else 125)*ri*(1 if i in(1,2,0) else .8);x0=x+i*(bw+gap);sl=40*(1 if up else -1);xa,xb=x0-(0 if i else 400),x0+bw+(0 if i<n-1 else 400);TL,TR=(xa+(sl if i else 0)*.5,y0+dy),(xb-(sl if i<n-1 else 0)*.5,y0+dy);BL,BR=(xa-(sl if i else 0),yb+dy*.5),(xb+(sl if i<n-1 else 0),yb+dy*.5)
        for k,cl in enumerate(LAY):
            a,b=k/len(LAY),(k+1)/len(LAY);L_=lambda u:(mix(TL[0],BL[0],u),mix(TL[1],BL[1],u));R_=lambda u:(mix(TR[0],BR[0],u),mix(TR[1],BR[1],u));c.move_to(*L_(a));c.line_to(*R_(a));c.line_to(*R_(b));c.line_to(*L_(b));c.close_path();c.set_source_rgb(*cl);c.fill()
        c.move_to(*TL);c.line_to(*TR);c.line_to(*BR);c.line_to(*BL);c.close_path();c.set_line_width(5);c.set_source_rgba(.08,.05,.04,.8 if s>.02 else .0);c.stroke()
        if up:                                   # a mountain skin grows on a rising block
            c.move_to(*TL);m=7
            for j in range(1,m):c.line_to(mix(TL[0],TR[0],j/m),TL[1]-ri*(34+46*abs(math.sin(j*2.1+i)))*math.sin(math.pi*j/m)**.5)
            c.line_to(*TR);c.close_path();c.set_source_rgb(.66,.60,.54);c.fill()
        else:c.set_source_rgba(.95,.92,.86,ri);c.rectangle(TL[0]+4,TL[1],TR[0]-TL[0]-8,16);c.fill()
    return f,c
def pull(t):                                     # 20.95-29.52
    s=.55*S(t,21.9,23.2)+.45*S(t,23.3,25.4);ri=.10*S(t,24.3,25.4)+.90*(.5*S(t,26.1,27.3)+.5*S(t,27.7,28.8));f,c=blk(t,s,ri,1+.0075*(t-20.95));a=S(t,21.3,21.9);w=18*math.sin(t*5)
    if a>0 and t<26:arrow(c,(400-w,640),(400-w-300*a,640),1,YE,34);arrow(c,(680+w,640),(680+w+300*a,640),1,YE,34)
    if t>26.3:arrow(c,(540,1010),(540,1010-230*S(t,26.4,27.2)),1,(130,240,160),32);P1(c,'RISES',46,540,1070,t,26.6,GRP,110)
    if t>27.8:
        for x in(318,762):arrow(c,(x,930),(x,930+190*S(t,27.9,28.6)),1,RDH,32)
        P1(c,'DROPS',46,318,850,t,28.1,RDP,110);P1(c,'DROPS',46,762,850,t,28.2,RDP,110)
    c.identity_matrix();top(c);big(c,'THE LAND IS',170,205,t,21.0,23.05,WH);big(c,'PULLED APART',165,350,t,22.24,23.05,YE);big(c,'IT CRACKS INTO',150,205,t,23.10,26.05,WH);big(c,'GIANT BLOCKS',165,345,t,24.96,26.05,YE);big(c,'SOME RISE',185,215,t,26.12,27.7,(130,240,160));big(c,'OTHERS DROP',170,215,t,27.76,29.55,RDH);return f,c
def rain(t):                                     # 29.52-34.65
    d=S(t,32.0,32.6);f,c,X,Yy=prof(t,mix(.80,.86,R(t,29.5,34.7)),yb=1040,shift=150,sky=((.10,.24,.44),(.80,.80,.72)));g=C.LinearGradient(430,0,1080,0);g.add_color_stop_rgba(0,1,.62,.2,0);g.add_color_stop_rgba(1,1,.45,.12,.55*S(t,30.2,31.5));c.set_source(g);c.rectangle(300,-400,1200,1440);c.fill();a=(X(0),Yy(4421))
    u=S(t,31.9,33.4)
    for i,(ox,oy,s) in enumerate(((-30,0,1.),(-190,46,.8),(-120,-62,.72))):
        x=mix(-420,a[0]-70,u)+ox*.6;y=a[1]-70+oy
        for w_,g_ in((8,.55),(0,.93)):
            c.set_source_rgb(g_,g_,g_+.03)
            for dx,dy,r in((-80,10,52),(-25,-22,70),(48,-6,60),(95,18,42)):c.arc(x+dx*s,y+dy*s+w_,r*s,0,7);c.fill()
    if t>32.8:
        c.set_line_width(5);c.set_source_rgba(.45,.75,1,.9)
        for i in range(34):
            z=(t*1.9+i*.618)%1;x=a[0]-240+(i*47)%250;yt=a[1]+20;c.move_to(x-z*18,yt+z*210);c.line_to(x-z*18-7,yt+z*210+38);c.stroke()
    if t>33.2:pill(c,'NO RAIN HERE',54,X(.62),Yy(4000),t,33.3,RDP);
    if t<32.6:pill(c,'DEATH VALLEY',50,X(.80),Yy(0)+100,t,30.5,RDP)
    if t>32.2:pill(c,'PACIFIC AIR',50,-90,800,t,32.3,LOP);arrow(c,(-250,890),(-250+320*S(t,32.3,33),890),1,(140,215,255),24)
    c.identity_matrix();top(c);big(c,'THE MOUNTAINS',160,205,t,29.6,32.22,WH);big(c,'MAKE IT EXTREME',150,345,t,30.96,32.22,YE);big(c,'THEY BLOCK',175,205,t,32.28,34.68,WH);big(c,'THE RAIN',195,360,t,32.72,34.68,(140,215,255));return f,c
def hot(t):                                      # 34.65-38.0
    v=cam(t,(34.6,1700,1040,120,1600,700,1400,430),(38.1,1660,960,84,1590,700,1400,455));f,c=terr(v,t,(300,1100));c._s.flush();yy_=np.arange(H,dtype=np.float32);sh=(5*np.sin(yy_/17+t*9)*np.clip((yy_-430)/200,0,1)*np.clip((1000-yy_)/400,0,1)).astype(np.float32);mx,my=np.meshgrid(np.arange(W,dtype=np.float32),yy_);f=cv2.remap(f,mx+sh[:,None],my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f=np.ascontiguousarray(cv2.convertScaleAbs(cv2.multiply(f,np.array([.80,.95,1.10,1.],float))));f[...,3]=255;c=ctx(f);grade(c,(1,.45,.08),.10);top(c);P1(c,'DEATH VALLEY',52,540,1180,t,35.2,RDP,210);big(c,'ONE OF THE',170,205,t,34.72,36.2,WH);big(c,'HOTTEST',205,220,t,36.24,38.04,RDH);big(c,'AND DRIEST',180,370,t,36.66,38.04,WH);return f,c
_rr=np.random.default_rng(6);RN=[(_rr.uniform(-80,W+80),_rr.uniform(0,1),_rr.uniform(.7,1.4)) for _ in range(210)]
def storm(t):                                    # 38.0-40.9
    s=S(t,38.1,38.7)*(1-.75*S(t,39.9,40.7));v=cam(t,(38.0,1700,1010,118,1600,720,1400,430),(41.0,1690,1000,150,1590,720,1300,420));f,c=terr(v,t,(320,1200),lev=mix(-90,-66,S(t,39.1,40.3)),dk=1-.22*s,storm=s);c.set_line_width(4);c.set_source_rgba(.80,.90,1,.62*s)
    for x,z,q in RN:
        y=((z+t*2.3*q)%1)*(H+200)-100;c.move_to(x-y*.10,y);c.line_to(x-y*.10-8*q,y+78*q);c.stroke()
    z=t-38.75
    if 0<z<.10 or .16<z<.22:grade(c,(1,1,1),.45)
    top(c);big(c,'A RARE BIG',175,205,t,38.0,39.66,WH);big(c,'STORM',215,365,t,38.46,39.66,(150,215,255));big(c,'A LOST ICE AGE',155,205,t,39.7,40.94,WH);big(c,'LAKE',220,360,t,40.4,40.94,(150,215,255));return f,c
_g=lambda la,lo:((lo+180)/360*262144-44382,(1-math.log(math.tan(math.pi/4+math.radians(la)/2))/math.pi)/2*262144-101943)
RT=[_g(*p) for p in((36.2296,-116.767),(36.335,-116.83),(36.457,-116.866),(36.59,-116.945),(36.606,-117.147),(36.497,-117.227),(36.387,-117.288),(36.339,-117.468),(36.352,-117.55),(36.335,-117.65),(36.33,-117.76),(36.487,-117.874),(36.606,-118.063),(36.595,-118.15),(36.587,-118.24))]
def _s(P,n=220):
    P=np.array(P,float);L=lens(P);u=np.linspace(0,L[-1],n);Q=np.c_[np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1])];k=np.hanning(13)[1:-1];k/=k.sum();q=np.pad(Q,((5,5),(0,0)),'reflect',reflect_type='odd');return np.c_[np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')]
RT=_s(RT)
def run(t):                                      # 42.05-48.0
    v=cam(t,(42.0,1830,900,170,1560,660,1300,430),(43.6,1790,860,230,1300,590,1300,420),(46.2,1330,760,250,760,500,1300,420),(48.1,860,560,185,560,475,1300,430));f,c=terr(v,t,(480,1500));u=float(np.interp(t,[42.4,43.4,46.0,47.1],[.01,.17,.82,1.]));P=[v.pt(*p,up=60) for p in RT];n=int(u*(len(RT)-1))
    seg=[];
    for i,p in enumerate(P):
        if p is not None and -200<p[0]<W+200 and p[1]<H+100:seg.append((i,p[0],p[1]))
        if (p is None or not(-200<p[0]<W+200 and p[1]<H+100) or i==len(P)-1) and len(seg)>1:
            A=np.array([q[1:] for q in seg]);lin(c,A,9,WH,.55,0,[18,14]);B=np.array([q[1:] for q in seg if q[0]<=n]);len(B)>1 and lin(c,B,17,(255,96,60),1,26);seg=[]
        elif p is None or not(-200<p[0]<W+200 and p[1]<H+100):seg=[]
    p=P[n]
    if p is not None:c.set_source_rgba(0,0,0,.35);c.save();c.translate(p[0],p[1]);c.scale(1,.35);c.arc(0,0,34,0,7);c.restore();c.fill();man(c,p[0],p[1]-6,1.15,(255,240,90))
    top(c);beam(c,v,PK,HI,1,None,NV,None,t) if t>43.2 else None
    big(c,'EVERY JULY',180,205,t,42.02,44.84,WH);big(c,'PEOPLE RUN IT',160,350,t,42.9,44.84,YE);big(c,f'{int(135*u)} MILES',205,220,t,44.88,48.05,YE);big(c,'IN THAT HEAT',165,370,t,47.17,48.05,RDH);return f,c
def end(t):                                      # 48.0-55
    if t<50.9:
        s=1+.10*R(t,48,51);f,c=blk(t,s,1.0+.12*S(t,49.9,50.9),1.03+.012*(t-48));w=16*math.sin(t*5);arrow(c,(400-w,560),(110-w,560),1,YE,32);arrow(c,(680+w,560),(970+w,560),1,YE,32);c.identity_matrix();top(c);big(c,"THE LAND ISN'T",155,205,t,48.0,49.9,WH);big(c,'FINISHED',190,355,t,48.5,49.9,YE);big(c,'LITTLE BY LITTLE',145,205,t,49.96,50.95,WH);return f,c
    v=cam(t,(50.85,1980,985,300,1300,655,1500,410),(52.9,1890,900,250,1120,640,1500,425),(55.1,1800,850,215,1040,620,1550,440)) if 0 else cam(t,(50.85,318,480,186,1000,632,1420,485),(53,290,475,200,1000,629,1390,478),(55.1,262,470,214,1000,625,1350,470));f,c=terr(v,t);top(c);a=beam(c,v,PK,HI,1,None,NV,None,t);b=beam(c,v,BD,LO,1,None,NV,None,t)
    if a and t>51.5:q=(t*1.1)%1;arrow(c,(a[0]+130,a[1]+20-60*q),(a[0]+130,a[1]-190-60*q),1,(130,240,160),30);P1(c,'RISING',58,a[0]+150,a[1]+70,t,51.9,GRP,150)
    if b and t>53.0:q=(t*1.1)%1;arrow(c,(b[0]+100,b[1]-170+50*q),(b[0]+100,b[1]-20+50*q),1,RDH,24);P1(c,'SINKING',44,b[0]+100 if b[0]<800 else b[0]-90,b[1]+110,t,53.4,RDP,150)
    big(c,'STILL RISING',170,205,t,50.98,60,(130,240,160));big(c,'STILL SINKING',165,350,t,53.0,60,RDH);return f,c
def scene(t):
    if t<5.74:return hook(t)
    if t<7.86:f,c=photo('ph_whit',t,5.74,7.86,'REAL PHOTO: MOUNT WHITNEY',.52,.35,1.0,1.18);big(c,'THE TOP',190,205,t,5.80,7.9,HI);big(c,'MOUNT WHITNEY',160,350,t,6.4,7.9,WH);return f,c
    if t<11.32:return whit(t)
    if t<13.92:f,c=photo('ph_bad',t,11.32,13.92,'REAL PHOTO: BADWATER BASIN',.5,.5,1.0,1.16);big(c,'THE BOTTOM',175,205,t,11.36,13.95,LO);big(c,'DEATH VALLEY',165,350,t,13.3,13.95,WH) if 0 else big(c,'BADWATER BASIN',150,345,t,12.1,13.95,WH);return f,c
    if t<16.88:return badw(t)
    if t<19.05:return mil(t)
    if t<20.95:return why(t)
    if t<29.52:return pull(t)
    if t<34.66:return rain(t)
    if t<38.02:return hot(t)
    if t<40.92:return storm(t)
    if t<42.07:f,c=photo('ph_lake',t,40.92,42.07,'REAL PHOTO: DEATH VALLEY, 2023',.35,.6,1.05,1.2);big(c,'COMES BACK',180,205,t,40.92,42.1,WH);big(c,'TO LIFE',200,360,t,41.2,42.1,(150,215,255));return f,c
    if t<48.02:return run(t)
    return end(t)
J=json.load(open('w.json'));WD=[['Atchafalaya' if q[0]=='Achafalaya' else q[0],*q[1:]] for q in J['words']]
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short21-highest-lowest-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('lower forty-eight','lower 48').replace('Fourteen thousand, five hundred and five','14,505').replace('Two hundred and eighty-two','282').replace('eighty-five','85').replace('One hundred and thirty-five','135').replace('ice age','Ice Age').split()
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
CUT=[5.74,7.86,11.32,13.92,16.88,19.05,20.95,29.52,34.66,40.92,42.07,48.02,50.9]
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
