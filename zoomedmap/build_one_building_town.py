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
P_={n:pic4(n) for n in('ph_tower','ph_snow','ph_crew','ph_in','ph_train','ph_gate')};PB={}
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
def mod_(h,t):H_=np.load(h);T=cv2.imread(t);n=T.shape[0];return H_,[np.ascontiguousarray(cv2.resize(T,(n>>i,n>>i),interpolation=cv2.INTER_AREA)) for i in(0,1,2)],np.zeros_like(H_)
MW=mod_('H.npy','T.png');MT=mod_('HM.npy','TM.png')
RDH=(255,140,122);NV=(24,34,54);HI=(255,206,60);LOP=(8,92,140);RDP=(170,26,28);GRP=(18,120,62);GRH=(130,240,160);BLH=(140,215,255);HAZE=(168,200,224);ZS=1.;OR_=(255,150,60)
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
def land(v,m,dk=1.,hz=(520,1400)):f,c=flat3(v,m[0],m[1],m[2],dk,hz);v.m=m[0];return f,c
def gh(v,x,y):m=v.m;return float(m[int(clip(y,0,m.shape[0]-1)),int(clip(x,0,m.shape[1]-1))])
def vp(v,x,y,up=0):return v.pt(x,y,gh(v,x,y)+up)
CRM,PNK,TEA=(244,236,206),(240,140,136),(52,150,170)
def face(c,v,a,b,z0,h,n,s,end):                  # one wall of the tower: colour bands and 14 rows of windows
    P=lambda u,w:v.pt(mix(a[0],b[0],u),mix(a[1],b[1],u),z0+h*w)
    def q(u0,u1,w0,w1,col):
        k=[P(u0,w0),P(u1,w0),P(u1,w1),P(u0,w1)]
        if any(p is None for p in k):return
        c.move_to(*k[0][:2]);[c.line_to(*p[:2]) for p in k[1:]];c.close_path();rgb(c,tuple(z*s for z in col),1);c.fill()
    q(0,1,0,.80,PNK if end else CRM);q(0,1,.80,.865,PNK);q(0,1,.865,1,TEA)
    for r in range(14):
        for i in range(n):u=(i+.5)/n;q(u-.30/n,u+.30/n,(r+.30)/14,(r+.74)/14,(38,48,62) if (i*7+r*5)%6 else (255,214,120))
def tower(c,v,gr=1.,h0=13.):
    if gr<=0:return
    B=[(714.5,723,620.5,633),(723,733,624,630.5),(733,741.5,620.5,633)];h=h0*gr
    for x0,x1,y0,y1 in sorted(B,key=lambda b:-math.hypot((b[0]+b[1])/2-v.cx,(b[2]+b[3])/2-v.cy)):
        z=8.3;W4=[((x0,y0),(x1,y0),(0,-1),5,0),((x1,y0),(x1,y1),(1,0),5,1),((x1,y1),(x0,y1),(0,1),5,0),((x0,y1),(x0,y0),(-1,0),5,1)]
        for a,b,nr,n,e in W4:
            if (v.cx-a[0])*nr[0]+(v.cy-a[1])*nr[1]>0:face(c,v,a,b,z,h,n,1. if nr[0] else .86,e)
        k=[v.pt(x,y,z+h) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
        if all(k):c.move_to(*k[0][:2]);[c.line_to(*p[:2]) for p in k[1:]];c.close_path();rgb(c,(92,176,190),1);c.fill_preserve();c.set_line_width(2.5);c.set_source_rgba(1,1,1,.8);c.stroke()
def house(c,v,x,y,p,col=(246,246,250),al=.95):
    if p<=0:return
    z=gh(v,x,y);box3(c,v,x,y,z,0,5*p,4*p,3.2*p,col,al,(200,70,60));a=[v.pt(x+dx*p,y+dy*p,z+3.2*p) for dx,dy in((-2.8,-2.3),(2.8,-2.3),(2.8,2.3),(-2.8,2.3))];r=[v.pt(x-2.8*p,y,z+5.6*p),v.pt(x+2.8*p,y,z+5.6*p)]
    if None in a or None in r:return
    for q,s in(((a[3],a[2],r[1],r[0]),.8),((a[0],a[1],r[1],r[0]),1.),((a[1],a[2],r[1]),.7),((a[0],a[3],r[0]),.7)):c.move_to(*q[0][:2]);[c.line_to(*k[:2]) for k in q[1:]];c.close_path();rgb(c,(214*s,66*s,56*s),al);c.fill()
def hook(t):                                     # 0-3.07
    f,c=photo('ph_tower',t+.9,0,4.0,'WHITTIER, ALASKA',.51,.5,1.0,1.13)
    for i in range(46):
        a=(i*.618)%1;s=((i*i*.1731+i*.09+t*.42)%1);sd=-1 if i%2 else 1;x0=540+sd*(330+330*a);y0=1130-60*((i*.29)%1);u=s*s*(3-2*s);x=mix(x0,540+sd*70*a-40,u);y=mix(y0,985,u);man(c,x,y,mix(2.0,1.05,u),((255,226,90),(255,150,70),(130,220,255),(255,255,255))[i%4],clip(s/.12)*clip((1-s)/.14))
    big(c,'ALMOST EVERYONE',155,205,t,-.3,1.5,WH);big(c,'IN THIS TOWN',165,345,t,-.3,1.5,HI);big(c,'LIVES IN THIS',165,205,t,1.52,3.1,WH);big(c,'ONE BUILDING',180,350,t,1.9,3.1,HI);return f,c
AK=[np.array(r) for r in GE['ST']['Alaska'] if max(p[0] for p in r)<0];AK=sorted(AK,key=lambda r:-len(r));WT=(-148.68,60.77)
def loc(t):                                      # 3.07-5.0
    v=GC((2.9,-128,50,900),(3.9,-150,60,1700),(5.1,-149,60.9,3300))(t,1.,800);f,c=earth(v,1.02);states(c,v,.35,2);area(c,v,AK[1:],HI,.45);f,c=lift(f,c,v.fwd(AK[0]),30*S(t,3.2,3.7),HI,.45,14);x,y=v.fwd([WT])[0];dot(c,x,y-22,pop(t,3.9),(255,70,60),28);topd(c,.75);capd(c);P1(c,'WHITTIER',54,x,y+70,t,4.0,RDP,180);big(c,'WHITTIER',205,210,t,3.27,5.03,HI);big(c,'ALASKA',180,355,t,4.0,5.03,WH);return f,c
def fly(t):                                      # 5.0-7.2
    v=cam(t,(4.9,1190,350,150,870,590,1450,420),(7.3,1000,475,74,868,594,1500,560));f,c=land(v,MW);top(c);a=vp(v,872,596,1);dot(c,a[0],a[1],1,HI,26);P1(c,'WHITTIER',62,a[0],a[1]-90,t,5.0,(150,96,8),190);big(c,'JUST ABOUT',160,205,t,5.03,7.22,WH);big(c,'270 PEOPLE',205,350,t,5.36,7.22,HI);return f,c
def town(t):                                     # 7.2-10.2
    v=cam(t,(7.1,850,470,96,729,630,1500,330),(8.7,776,545,43,730,627,1560,345),(10.3,760,550,39,730,627,1560,360));f,c=land(v,MT);u=S(t,7.25,8.0);tower(c,v,u);top(c);a,b=v.pt(744.5,620,8.3),v.pt(744.5,620,8.3+13)
    if t>8.6:
        k=int(clip(math.ceil(14*S(t,8.6,9.4)),1,14));q=S(t,8.6,9.4);c.set_line_width(11);rgb(c,HI,1);c.move_to(a[0]+34,a[1]);c.line_to(a[0]+34,mix(a[1],b[1],q));c.stroke()
        for w in range(k+1):y=mix(a[1],b[1],w/14);c.set_line_width(5);c.move_to(a[0]+18,y);c.line_to(a[0]+50,y);c.stroke()
        big(c,f'{k} FLOORS',215,350,t,8.62,10.23,HI)
    big(c,'ONE GIANT',175,205,t,7.24,8.6,WH);big(c,'TOWER',220,360,t,7.92,8.6,HI);big(c,'ONE GIANT TOWER',160,205,t,8.62,10.23,WH);return f,c
# ---------- the tower opened like a doll house ----------
FW,FH,NC=74,50,10;TX,TY=-NC*FW/2,0
def ico(c,k,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_width(4);c.set_source_rgb(1,1,1)
    if k==0:c.rectangle(-22,-15,44,30);c.fill();c.set_source_rgb(.15,.35,.7);c.move_to(-22,-15);c.line_to(0,4);c.line_to(22,-15);c.stroke();c.rectangle(-22,-15,44,30);c.stroke()
    if k==1:c.move_to(-26,-16);c.line_to(-16,-16);c.line_to(-10,8);c.line_to(16,8);c.line_to(22,-10);c.line_to(-14,-10);c.stroke();[ (c.arc(q,16,4.5,0,7),c.fill()) for q in(-6,12)]
    if k==2:c.rectangle(-4,-24,8,46);c.fill();c.rectangle(-15,-12,30,8);c.fill()
    if k==3:c.move_to(-28,-4);c.line_to(0,-22);c.line_to(28,-4);c.close_path();c.fill();c.rectangle(-22,-4,44,24);c.fill();c.set_source_rgb(.7,.2,.15);c.rectangle(-5,4,10,16);c.fill()
    c.restore()
ROOM={(1,0):0,(5,0):1,(8,1):2}
def doll(t,cx,cy,z,snow=1.,sch=1.,hl=(0,0,0),night=0.):
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);k=C.LinearGradient(0,0,0,1300);k.add_color_stop_rgb(0,.10,.20,.38);k.add_color_stop_rgb(1,.62,.74,.86);c.set_source(k);c.paint();c.save();c.translate(540,800);c.scale(z,z);c.translate(-cx,-cy)
    for amp,by,cl in((330,-120,(.52,.63,.76)),(240,-60,(.38,.49,.62))):
        c.move_to(-1800,400);[c.line_to(x,by-amp*(.55+.45*math.sin(x*.0046+amp)+.25*abs(math.sin(x*.013+amp*2)))) for x in range(-1800,2400,24)];c.line_to(2400,400);c.close_path();c.set_source_rgb(*cl);c.fill()
    c.set_source_rgb(.29,.23,.20);c.rectangle(-2000,0,4600,1400);c.fill()
    for i,y in enumerate((150,260,380,520)):c.set_line_width(20);c.set_source_rgba(.45,.36,.28,.35);c.move_to(-2000,y);c.curve_to(-600,y+20,600,y-20,2600,y+10);c.stroke()
    tp=-14*FH;c.set_source_rgb(*[q/255 for q in TEA]);c.rectangle(TX-14,tp-20,NC*FW+28,20);c.fill();c.rectangle(TX+90,tp-62,130,44);c.fill();c.rectangle(TX+520,tp-62,130,44);c.fill()
    for r in range(14):
        w=PNK if r==11 else TEA if r>11 else CRM;c.set_source_rgb(*[q/255 for q in w]);c.rectangle(TX-14,-(r+1)*FH,NC*FW+28,FH);c.fill()
        for i in range(NC):
            x,y=TX+i*FW,-(r+1)*FH;kk=ROOM.get((i,r));lit=(i*31+r*17)%7;hh=hl[kk] if kk is not None else 0
            c.set_source_rgb(*((1,.84,.52) if lit<5 else (.30,.34,.44)));c.rectangle(x+4,y+5,FW-8,FH-10);c.fill();c.set_source_rgba(.55,.36,.2,.5);c.rectangle(x+4,y+FH-11,FW-8,6);c.fill()
            if kk is not None:
                c.set_source_rgb(*((.12,.36,.72),(.10,.52,.28),(.55,.25,.62))[kk]);c.rectangle(x+4,y+5,FW-8,FH-10);c.fill();ico(c,kk,x+FW/2,y+FH/2,.80)
                if hh>0:c.set_line_width(7);c.set_source_rgba(1,.82,.2,hh);c.rectangle(x-1,y,FW+2,FH);c.stroke()
            elif lit<5 and (i*5+r*3)%4<2:man(c,x+18+(18+10*math.sin(t*(.6+lit*.1)+i))*1,y+FH-18,.92,((255,120,80),(60,120,200),(70,160,90),(200,80,140))[(i+r)%4])
            elif lit<3:c.set_source_rgb(.62,.30,.24);c.rectangle(x+14,y+FH-22,34,11);c.fill()
    if sch>0:                                    # the school and the tunnel under the street
        c.set_source_rgb(.10,.10,.13);c.rectangle(TX+NC*FW-60,0,44,96);c.fill();c.rectangle(TX+NC*FW-60,58,470,60);c.fill();c.rectangle(760,0,44,96);c.fill();c.set_source_rgb(1,.80,.42);c.rectangle(TX+NC*FW-54,64,458,48);c.fill();c.rectangle(TX+NC*FW-54,0,32,70);c.fill();c.rectangle(766,0,32,70);c.fill();c.rectangle(740,64,58,48);c.fill();c.rectangle(TX+NC*FW+380,64,390-20,48);c.fill()
        c.set_source_rgb(.78,.24,.20);c.rectangle(700,-120,330,120);c.fill();c.set_source_rgb(.93,.93,.95);c.rectangle(690,-138,350,20);c.fill()
        for i in range(5):c.set_source_rgb(1,.88,.55);c.rectangle(716+i*62,-96,44,44);c.fill()
        ico(c,3,865,-172,1.15)
        for i in range(6):
            q=((t*.20+i/6)%1);x=mix(TX+NC*FW-30,776,q);man(c,x,92+2*math.sin(t*9+i),.95,((255,120,80),(60,120,200),(70,160,90),(235,90,150),(120,80,200),(30,150,170))[i]);c.set_source_rgb(.9,.2,.2);c.rectangle(x-13,82,7,14);c.fill()
    if snow>0:
        c.set_source_rgb(.95,.97,1);c.move_to(-2000,6);[c.line_to(x,-16-12*math.sin(x*.012)-8*math.sin(x*.031)) for x in range(-2000,2600,20) if not TX-14<x<TX+NC*FW+14];c.line_to(2600,10);c.close_path();c.fill()
    c.restore()
    if snow>0:
        for i in range(120):
            s=.5+((i*.37)%1);x=(i*97.3-t*(120+90*s))%1180-50;y=(i*61.7+t*(210+150*s))%1300-20;c.set_source_rgba(1,1,1,.75);c.arc(x,y,3.2*s+1,0,7);c.fill()
    return f,c
def inside(t):                                   # 10.2-14.0
    hl=[S(t,a,a+.2) for a in(11.1,12.0,13.2)];z=float(np.interp(t,[10.2,11.0,14.1],[1.25,2.05,2.2]));f,c=doll(t,float(np.interp(t,[10.2,11.2,12.1,13.1,14.1],[0,-205,15,190,205])),float(np.interp(t,[10.2,11.0,14.1],[-250,-122,-116])),z,sch=0,hl=hl);topd(c,.55);top(c);big(c,'INSIDE THERE IS',160,205,t,10.23,11.1,WH);big(c,'A POST OFFICE',170,215,t,11.12,11.98,HI);big(c,'GROCERY STORE',170,215,t,12.0,12.92,HI);big(c,'EVEN',170,200,t,12.94,14.02,WH);big(c,'A CHURCH',195,345,t,13.2,14.02,HI);return f,c
def school(t):                                   # 14.0-18.72
    f,c=doll(t,float(np.interp(t,[14,15.0,18.8],[180,440,500])),float(np.interp(t,[14,15.0,17.0,18.8],[-160,-110,-70,-60])),float(np.interp(t,[14,15.0,17.0,18.8],[1.25,1.05,1.2,1.32])));top(c);big(c,'KIDS GET',185,205,t,14.06,15.66,WH);big(c,'TO SCHOOL',195,350,t,14.72,15.66,HI);big(c,'WITHOUT GOING',160,205,t,15.7,17.04,WH);big(c,'OUTSIDE',210,355,t,16.2,17.04,BLH);big(c,'THROUGH',185,205,t,17.08,18.74,WH);big(c,'A TUNNEL',205,350,t,17.84,18.74,HI);return f,c
HS=((676,575),(688,590),(700,572),(676,603),(692,611),(705,596))
def why(t):                                      # 18.72-21.02
    v=cam(t,(18.6,745,482,48,712,612,1450,350),(21.1,718,486,45,710,612,1480,360));f,c=land(v,MT);
    for i,(x,y) in enumerate(HS):house(c,v,x,y,2.0*pop(t,19.3+i*.16,.25))
    tower(c,v);top(c)
    for i,(x,y) in enumerate(HS[::2]):
        a=vp(v,x,y,17+1.5*math.sin(t*4+i));p=pop(t,20.35+i*.1)
        if p>0:put(c,'?',int(150),a[0],a[1],t,20.35+i*.1,60,RDH)
    big(c,"SO WHY DOESN'T",160,205,t,18.75,20.06,WH);big(c,'ANYBODY',195,350,t,19.6,20.06,WH);big(c,'BUILD',190,205,t,20.08,21.04,HI);big(c,'A HOUSE?',205,350,t,20.3,21.04,HI);return f,c
PF=19.;GY=1130
def snowy(t):                                    # 23.1-28.75: 1 foot = 19 px
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,GY);g.add_color_stop_rgb(0,.09,.17,.32);g.add_color_stop_rgb(1,.50,.63,.78);c.set_source(g);c.paint();z=mix(1,1.05,R(t,23,28.8));c.translate(540,GY);c.scale(z,z);c.translate(-540,-GY);w=S(t,25.7,26.3);d=22.35*S(t,23.15,24.5)
    c.set_source_rgb(.33,.43,.56);c.move_to(-60,GY);[c.line_to(x,600-150*abs(math.sin(x*.006+1))-60*math.sin(x*.017)) for x in range(-60,1160,20)];c.line_to(1160,GY);c.close_path();c.fill();c.set_source_rgb(.27,.23,.22);c.rectangle(-60,GY,1300,900);c.fill()
    x0=430;c.set_source_rgb(.80,.30,.24);c.rectangle(x0,GY-19*PF,400,19*PF);c.fill();c.move_to(x0-34,GY-19*PF);c.line_to(x0+200,GY-27*PF);c.line_to(x0+434,GY-19*PF);c.close_path();c.set_source_rgb(.24,.20,.24);c.fill()
    for r in(0,1):
        for i in range(3):c.set_source_rgb(1,.86,.5);c.rectangle(x0+44+i*122,GY-(7.6+9.2*r)*PF,68,4.6*PF);c.fill();c.set_line_width(6);c.set_source_rgb(.95,.95,.95);c.rectangle(x0+44+i*122,GY-(7.6+9.2*r)*PF,68,4.6*PF);c.stroke()
    c.set_source_rgb(.35,.2,.15);c.rectangle(x0+166,GY-7*PF,72,7*PF);c.fill();man(c,300,GY-60,6.2,(255,226,90))
    for x in(960,1030):
        b=w*(30+8*math.sin(t*9+x));c.set_line_width(12);c.set_source_rgb(.25,.17,.12);c.move_to(x,GY);c.curve_to(x,GY-200,x-b,GY-300,x-2*b,GY-26*PF);c.stroke()
        for j in range(4):y=GY-(12+j*4.6)*PF;q=1-j*.2;bx=x-2*b*((12+j*4.6)/26)**2;c.move_to(bx-86*q-b*.6,y+40);c.line_to(bx-b*.5,y-86);c.line_to(bx+86*q-b*.6,y+40);c.close_path();c.set_source_rgb(.10,.30,.22);c.fill()
    if d>0:
        y=GY-d*PF;c.move_to(-80,GY+4);[c.line_to(x,y+10*math.sin(x*.012)+7*math.sin(x*.03+1)) for x in range(-80,1180,20)];c.line_to(1180,GY+4);c.close_path();g=C.LinearGradient(0,y,0,GY);g.add_color_stop_rgba(0,1,1,1,.93);g.add_color_stop_rgba(1,.80,.88,.97,.80);c.set_source(g);c.fill()
    c.set_line_width(11);rgb(c,HI,1);c.move_to(120,GY);c.line_to(120,GY-max(d,.2)*PF);c.stroke()
    for k in range(0,int(d)+1,5):c.set_line_width(6);c.move_to(98,GY-k*PF);c.line_to(142,GY-k*PF);c.stroke()
    c.identity_matrix()
    for i in range(170):
        s=.5+((i*.37)%1);vx=mix(130,1900,w)*s;vy=mix(300,240,w)*s;x=1130-((i*97.3+t*vx)%1200);y=(i*61.7+t*vy)%1250;c.set_source_rgba(1,1,1,.8)
        if w<.3:c.arc(x,y,3.6*s+1,0,7);c.fill()
        else:c.set_line_width(2+2.2*s);c.move_to(x,y);c.line_to(x+90*s*w,y-12*s);c.stroke()
    top(c);
    if t<25.75:big(c,f'{int(d)}+ FEET' if d>=20 else f'{max(2,int(d))} FEET',215,210,t,23.12,25.75,HI);big(c,'OF SNOW A YEAR',165,350,t,24.0,25.75,WH)
    else:
        m=int(60*S(t,26.2,27.2));big(c,'WINTER WINDS',170,205,t,25.77,28.78,WH);big(c,f'{m} MPH',215,350,t,26.2,28.78,BLH)
    return f,c
_m=lambda P:[(594+x/4.,474+y/4.) for x,y in P]
YD=_m([(40,150),(200,185),(480,228),(620,262),(830,252),(1000,212),(1180,135),(1252,70),(1252,120),(1020,292),(850,365),(700,352),(500,312),(280,292),(170,235)])
def plate(c,v,P,col,al,u=1.):
    Q=[vp(v,x,y,.4) for x,y in P];Q=[q for q in Q if q]
    if len(Q)<3 or al<=0:return
    c.save();c.rectangle(0,0,W*u,H);c.clip();c.move_to(*Q[0][:2]);[c.line_to(*q[:2]) for q in Q[1:]];c.close_path();rgb(c,col,al);c.fill_preserve();c.set_line_width(7);rgb(c,col,.95);c.stroke();c.restore()
def bigger(t):                                   # 28.75-30.62
    v=cam(t,(28.6,760,376,74,738,600,1720,300),(30.7,728,372,78,735,600,1700,300));f,c=land(v,MT);tower(c,v);plate(c,v,YD,(255,140,40),.42,S(t,29.5,30.4));top(c);big(c,'BUT THE REAL',165,205,t,28.78,30.64,WH);big(c,'REASON: LAND',180,350,t,29.36,30.64,HI);return f,c
def nob(t):                                      # 33.05-35.13
    v=cam(t,(32.9,790,350,84,738,600,1600,320),(35.2,745,346,88,736,600,1600,320));f,c=land(v,MT);tower(c,v);plate(c,v,YD,(255,140,40),.45);top(c);a=vp(v,740,540);b=vp(v,800,430);d=vp(v,655,690);e=vp(v,810,690);P1(c,'RAILROAD',80,a[0],a[1],t,33.1,(170,80,10),170);P1(c,'WATER',80,b[0],b[1]-20,t,33.4,LOP,140);P1(c,'MOUNTAINS',72,d[0],d[1]-40,t,33.7,GRP,265);None;big(c,'ALMOST NOWHERE',160,205,t,33.12,35.15,WH);big(c,'TO BUILD',205,350,t,34.32,35.15,RDH) if t>34.3 else None;return f,c
def ship(c,v,x,y,a,al=1.):box3(c,v,x,y,0,a,24,5,2.4,(96,104,112),al,(128,136,144));box3(c,v,x-4*math.cos(a),y-4*math.sin(a),2.4,a,7,3.6,3.4,(150,158,166),al)
def army(t):                                     # 35.13-38.0
    v=cam(t,(35.0,836,402,46,738,618,1850,330),(38.1,806,408,44,736,618,1950,330));f,c=land(v,MT);c._s.flush();f=np.ascontiguousarray(cv2.addWeighted(f,.45,cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGRA2GRAY),cv2.COLOR_GRAY2BGRA),.55,0));c=ctx(f);grade(c,(.55,.48,.25),.12);ship(c,v,mix(850,772,S(t,35.1,37.6)),mix(480,522,S(t,35.1,37.6)),2.6);ship(c,v,mix(900,826,S(t,35.3,37.9)),mix(470,508,S(t,35.3,37.9)),2.7);tower(c,v,S(t,35.5,36.6));top(c)
    a=vp(v,729,618,24);P1(c,'1950s',50,a[0],a[1]-20,t,36.4,(84,92,40),130);big(c,'THE ARMY',190,205,t,35.08,38.02,WH);big(c,'BUILT THIS TOWER',165,350,t,35.7,36.6,HI);big(c,'FOR ITS PORT',180,350,t,36.64,38.02,HI);return f,c
def movein(t):                                   # 38.0-40.5
    f,c=doll(t,0,-388,mix(.84,.88,R(t,38,40.5)),snow=0,sch=0);z=mix(.84,.88,R(t,38,40.5));gy=800+(388-22)*z
    for i in range(12):q=t-38.0-i*.10;x=mix(540-60,-160,clip(q/1.7));q>0 and x>-150 and man(c,x,gy+4*math.sin(t*9+i),2.6,(96,120,62))
    for i in range(14):q=t-39.15-i*.09;x=mix(1240,560,clip(q/1.1));q>0 and x>566 and man(c,x,gy+4*math.sin(t*9+i),2.6,((255,120,80),(90,170,255),(255,210,80),(235,110,170))[i%4])
    top(c);big(c,'SOLDIERS LEFT',170,205,t,38.04,39.24,WH);big(c,'PEOPLE',195,205,t,39.26,40.53,WH);big(c,'MOVED IN',210,350,t,39.6,40.53,HI);return f,c
TNL=[(mix(527,734,i/40),mix(497,566,i/40)) for i in range(41)];RDW=[(420,516),(472,508),(480,486),(505,489),(527,497)];RDE=[(734,566),(757,575),(790,580),(830,567),(855,585),(872,594)]
def rl(c,v,P,u,col,w=15,dash=None,h=None):
    Q=[vp(v,x,y,.4) if h is None else v.pt(x,y,h) for x,y in P];Q=np.array([q[:2] for q in Q if q])
    if len(Q)>1 and u>0:lin(c,cutline(Q,u) if u<1 else Q,w,col,1,26,dash)
def road(t):                                     # 40.5-42.6
    v=cam(t,(40.4,690,990,250,660,560,1300,470),(42.7,640,960,215,640,550,1300,480));f,c=land(v,MW);top(c);rl(c,v,RDW,S(t,40.8,41.2),HI);rl(c,v,TNL,S(t,41.1,41.9),(255,110,84),16,[24,14],h=4.5);rl(c,v,RDE,S(t,41.8,42.2),HI);a=vp(v,872,594);dot(c,a[0],a[1],1,HI,22);P1(c,'WHITTIER',46,a[0]-20,a[1]-70,t,40.5,(150,96,8),180);b=v.pt(630,531,4.5);P1(c,'TUNNEL',48,b[0],b[1]-70,t,41.6,RDP,160);big(c,'ONLY ONE ROAD',170,205,t,40.72,42.62,WH);big(c,'INTO TOWN',195,350,t,41.76,42.62,HI);return f,c
PRZ=np.array([MW[0][int(y),int(x)] for x,y in [(mix(515,746,i/80),mix(493,570,i/80)) for i in range(81)]]);PRZ=cv2.GaussianBlur(PRZ[:,None].astype(np.float32),(1,9),0)[:,0]
def bore(t):                                     # 45.05-47.15: side view of the tunnel
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,1050);g.add_color_stop_rgb(0,.10,.32,.60);g.add_color_stop_rgb(1,.74,.86,.94);c.set_source(g);c.paint();z=mix(1.,1.06,R(t,45,47.2));c.translate(540,1000);c.scale(z,z);c.translate(-540,-1000);b0=min(PRZ[0],PRZ[-1]);P=[(-30+i*14.25,1000-(h-b0)*6.6) for i,h in enumerate(PRZ)]
    c.move_to(-200,1900);c.line_to(-200,P[0][1]);[c.line_to(*p) for p in P];c.line_to(1300,P[-1][1]);c.line_to(1300,1900);c.close_path();g=C.LinearGradient(0,min(p[1] for p in P),0,1250);[g.add_color_stop_rgb(a,*q) for a,q in((0,(.95,.96,.98)),(.20,(.70,.72,.74)),(.45,(.42,.44,.42)),(1,(.24,.21,.20)))];c.set_source(g);c.fill_preserve();c.set_line_width(7);c.set_source_rgba(1,1,1,.9);c.stroke()
    y0,y1=930,1040;c.set_source_rgb(.07,.07,.09);c.rectangle(-60,y0-12,1200,y1-y0+24);c.fill();c.set_source_rgb(.36,.27,.17);c.rectangle(-60,y0,1200,y1-y0);c.fill()
    for i in range(9):g=C.RadialGradient(60+i*125,y0+6,2,60+i*125,y0+20,70);g.add_color_stop_rgba(0,1,.85,.5,.85);g.add_color_stop_rgba(1,1,.8,.4,0);c.set_source(g);c.rectangle(-60,y0,1200,y1-y0);c.fill()
    c.set_source_rgb(.55,.55,.58);c.rectangle(-60,y1-10,1200,10);c.fill();x=mix(-110,900,clip((t-46.0)/1.15))
    for i in range(4):
        X=x-i*158
        if i==0:c.set_source_rgb(.98,.80,.12);c.rectangle(X-74,y1-88,150,72);c.fill();c.set_source_rgb(.08,.16,.38);c.rectangle(X-74,y1-46,150,30);c.fill();c.set_source_rgb(.15,.2,.3);c.rectangle(X+38,y1-80,30,24);c.fill()
        else:c.set_source_rgb(.10,.30,.24);c.rectangle(X-74,y1-80,150,64);c.fill();c.set_source_rgb(1,.88,.55);[ (c.rectangle(X-62+k*34,y1-70,22,22),c.fill()) for k in range(4)]
        for k in(-46,-20,20,46):c.set_source_rgb(.08,.08,.1);c.arc(X+k,y1-14,10,0,7);c.fill()
    for i in range(3):
        X=mix(430,1900,(t-45.05)/1.0)-150*i;c.set_source_rgb(*((.86,.18,.15),(.95,.95,.97),(.20,.45,.80))[i]);c.rectangle(X-58,y1-44,116,28);c.fill();c.rectangle(X-34,y1-68,66,28);c.fill();c.set_source_rgb(.6,.8,.95);c.rectangle(X-26,y1-62,50,18);c.fill();[ (c.set_source_rgb(.07,.07,.09),c.arc(X+k,y1-16,13,0,7),c.fill()) for k in(-34,34)]
    c.identity_matrix();top(c);big(c,'CARS + TRAINS',170,205,t,45.08,47.17,WH);big(c,'TAKE TURNS',195,350,t,45.8,47.17,HI);return f,c
def long_(t):                                    # 47.15-49.03
    v=cam(t,(47.0,600,820,190,632,540,1250,430),(49.1,650,840,205,632,540,1250,420));f,c=land(v,MW,.82);u=S(t,47.2,47.95);rl(c,v,TNL,1,(120,60,50),16,h=4.5);rl(c,v,TNL,u,(255,120,84),22,h=4.5);a,b=vp(v,*TNL[0]),vp(v,*TNL[-1]);dot(c,a[0],a[1],1,HI,22);dot(c,b[0],b[1],1,HI,22);top(c);big(c,f'{2.5*u:.1f} MILES',220,210,t,47.18,49.05,HI);big(c,'LONG',200,355,t,48.3,49.05,WH);return f,c
def shut(t):                                     # 49.03-51.0
    f,c=photo('ph_gate',t,49.03,51.0,'REAL PHOTO: THE TUNNEL',.50,.62,1.15,1.42);c._s.flush();n=S(t,49.4,50.3);f=np.ascontiguousarray(cv2.convertScaleAbs(cv2.multiply(f,np.array([1-.52*n,1-.70*n,1-.78*n,1.],float))));f[...,3]=255;c=ctx(f);pill(c,'REAL PHOTO: THE TUNNEL',50,W/2,1165,t,49.0,(24,34,54));P1(c,'CLOSED',92,540,820,t,49.95,RDP,280);big(c,'BUT EVERY NIGHT',165,205,t,48.95,51.03,WH);big(c,'IT CLOSES',200,350,t,49.91,51.03,RDH);return f,c
def night(t):                                    # 51.0-55
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,1100);g.add_color_stop_rgb(0,.02,.04,.12);g.add_color_stop_rgb(1,.12,.20,.38);c.set_source(g);c.paint();z=mix(1.0,1.12,R(t,51,55.1));c.translate(560,1000);c.scale(z,z);c.translate(-560,-1000);rr=np.random.default_rng(5)
    for i in range(110):x,y=rr.uniform(-60,1140),rr.uniform(-60,760);c.set_source_rgba(1,1,1,.35+.4*abs(math.sin(t*1.5+i)));c.arc(x,y,rr.uniform(1,2.8),0,7);c.fill()
    u=R(t,51,55);mx,my=mix(150,420,u),560-60*math.sin(math.pi*u);g=C.RadialGradient(mx,my,10,mx,my,170);g.add_color_stop_rgba(0,.9,.93,1,.5);g.add_color_stop_rgba(1,.9,.93,1,0);c.set_source(g);c.arc(mx,my,170,0,7);c.fill();c.set_source_rgb(.96,.96,.90);c.arc(mx,my,46,0,7);c.fill()
    for k,(a,b,cl) in enumerate(((380,760,(.16,.23,.38)),(420,900,(.09,.14,.25)))):
        c.move_to(-100,1300);[c.line_to(x,b-a*(.25+.75*clip((x+100)/1200)**.8)*(.72+.28*math.sin(x*.009+k*2)+.10*math.sin(x*.031))) for x in range(-100,1200,16)];c.line_to(1200,1300);c.close_path();c.set_source_rgb(*cl);c.fill()
    c.set_source_rgb(.74,.80,.92);c.rectangle(-100,1080,1300,900);c.fill();c.set_source_rgb(.16,.17,.22);c.move_to(-100,1120);c.line_to(900,1088);c.line_to(900,1112);c.line_to(-100,1220);c.close_path();c.fill()
    c.move_to(640,1096);c.line_to(850,760);c.line_to(1060,1096);c.close_path();c.set_source_rgb(.11,.25,.22);c.fill();c.move_to(676,1096);c.line_to(850,815);c.line_to(1024,1096);c.close_path();c.set_source_rgb(.36,.38,.42);c.fill();c.set_source_rgb(.18,.19,.23);c.rectangle(780,926,140,170);c.fill();c.set_line_width(5);c.set_source_rgb(.45,.47,.52);[ (c.move_to(780,950+i*28),c.line_to(920,950+i*28),c.stroke()) for i in range(6)]
    b=.55+.45*math.sin(t*6);g=C.RadialGradient(850,884,4,850,884,120);g.add_color_stop_rgba(0,1,.15,.1,.8*b);g.add_color_stop_rgba(1,1,.1,.1,0);c.set_source(g);c.arc(850,884,120,0,7);c.fill();c.set_source_rgb(1,.2+.2*b,.15);c.arc(850,884,17,0,7);c.fill()
    c.set_line_width(14);c.set_source_rgb(.92,.92,.95);c.move_to(560,1100);c.line_to(560,1010);c.stroke();a=0 if t>51.6 else (1-S(t,51.05,51.6))*-1.2;c.save();c.translate(560,1016);c.rotate(a);[ (c.set_source_rgb(*((.9,.15,.12) if i%2 else (1,1,1))),c.rectangle(i*34,-9,34,18),c.fill()) for i in range(7)];c.restore()
    X=mix(-160,330,1-(1-clip((t-51.2)/1.3))**3);g=C.LinearGradient(X+100,0,X+420,0);g.add_color_stop_rgba(0,1,.95,.7,.55);g.add_color_stop_rgba(1,1,.95,.7,0);c.move_to(X+104,1082);c.line_to(X+430,1020);c.line_to(X+430,1140);c.line_to(X+104,1100);c.close_path();c.set_source(g);c.fill()
    c.set_source_rgb(.86,.18,.15);c.rectangle(X-110,1058,220,54);c.fill();c.move_to(X-74,1060);c.line_to(X-46,1008);c.line_to(X+42,1008);c.line_to(X+72,1060);c.close_path();c.fill();c.set_source_rgb(1,.85,.5);c.move_to(X-58,1056);c.line_to(X-38,1018);c.line_to(X+36,1018);c.line_to(X+56,1056);c.close_path();c.fill();man(c,X+12,1044,1.5,(40,50,70));c.set_source_rgb(1,.97,.8);c.arc(X+106,1080,9,0,7);c.fill()
    for k in(-66,66):c.set_source_rgb(.06,.06,.08);c.arc(X+k,1114,26,0,7);c.fill();c.set_source_rgb(.6,.62,.66);c.arc(X+k,1114,11,0,7);c.fill()
    d=26*R(t,52,55);c.set_source_rgb(.95,.97,1);c.move_to(X-44,1008);c.curve_to(X-40,1008-d,X+38,1008-d,X+40,1008);c.close_path();c.fill();c.identity_matrix()
    for i in range(150):s=.5+((i*.37)%1);x=(i*97.3-t*70*s)%1180-50;y=(i*61.7+t*(150+130*s))%1300-20;c.set_source_rgba(1,1,1,.8);c.arc(x,y,3.6*s+1,0,7);c.fill()
    top(c);big(c,'MISS THE LAST',165,205,t,51.04,52.84,WH);big(c,'OPENING?',205,350,t,51.84,52.84,HI);big(c,"YOU'RE STUCK",180,205,t,52.88,60,WH);big(c,'UNTIL MORNING',170,350,t,53.6,60,RDH);return f,c
def scene(t):
    if t<3.07:return hook(t)
    if t<5.0:return loc(t)
    if t<7.2:return fly(t)
    if t<10.2:return town(t)
    if t<14.02:return inside(t)
    if t<18.72:return school(t)
    if t<21.02:return why(t)
    if t<23.07:f,c=photo('ph_snow',t,21.02,23.07,'REAL PHOTO: THE TOWER',.5,.4,1.0,1.18);big(c,'FIRST',170,205,t,21.04,23.1,WH);big(c,'BRUTAL WEATHER',165,350,t,21.7,23.1,BLH);return f,c
    if t<28.75:return snowy(t)
    if t<30.62:return bigger(t)
    if t<33.05:f,c=photo('ph_train',t,30.62,33.05,'REAL PHOTO: ALASKA RAILROAD',.24,.45,1.0,1.16);big(c,'MOST BELONGS TO',160,205,t,30.66,33.08,WH);big(c,'THE RAILROAD',185,350,t,31.6,33.08,HI);return f,c
    if t<35.13:return nob(t)
    if t<38.0:return army(t)
    if t<40.5:return movein(t)
    if t<42.6:return road(t)
    if t<43.6:f,c=photo('ph_in',t,42.6,43.6,'REAL PHOTO: INSIDE THE TUNNEL',.44,.6,1.0,1.25);big(c,'A SINGLE',185,205,t,42.62,43.62,WH);big(c,'LANE',220,355,t,42.9,43.62,HI);return f,c
    if t<45.05:f,c=photo('ph_crew',t,43.6,45.05,'REAL PHOTO: DIGGING THE TUNNEL',.56,.5,1.0,1.14);big(c,'STRAIGHT THROUGH',160,205,t,43.62,45.08,WH);big(c,'A MOUNTAIN',190,350,t,44.4,45.08,HI);return f,c
    if t<47.15:return bore(t)
    if t<49.03:return long_(t)
    if t<51.0:return shut(t)
    return night(t)
J=json.load(open('w.json'));WD=[['Atchafalaya' if q[0]=='Achafalaya' else q[0],*q[1:]] for q in J['words']]
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short23-one-building-town-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('two hundred and seventy','270').replace('fourteen','14').replace('twenty','20').replace('sixty','60').split()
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
CUT=[3.07,5.0,7.2,10.2,14.02,18.72,21.02,23.07,28.75,30.62,33.05,35.13,38.0,40.5,42.6,43.6,45.05,47.15,49.03,51.0]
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
