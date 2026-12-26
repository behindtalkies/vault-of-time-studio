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
P_={n:pic4(n) for n in('ph_salt',)};PB={}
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
    f[y0:y0+ch]=cv2.add(cv2.multiply(f[y0:y0+ch],255-m,scale=1/255),cv2.multiply(g,m,scale=1/255));f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);topd(c,.6);capd(c);pill(c,s_,56,W/2,1165,t,a+.08,(24,34,54));return f,c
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
_L=ctypes.CDLL('./terr.so');_K=ctypes.CDLL('./lake.so');_f=ctypes.POINTER(ctypes.c_float);_u=ctypes.POINTER(ctypes.c_ubyte);F_=ctypes.c_float;fp_=lambda a:a.ctypes.data_as(_f);up_=lambda a:a.ctypes.data_as(_u)
LT=np.ascontiguousarray(cv2.imread('T.png'));LK=np.load('LK.npy');HB=np.load('H.npy');NZ=np.load('N.npy');LH,LW_=LK.shape;Z0=np.zeros_like(HB);TR0=np.ascontiguousarray(cv2.imread('TR.png'));RZ=np.zeros((1254,1254),np.float32);TRm=[TR0]+[np.ascontiguousarray(cv2.resize(TR0,(2508>>i,2508>>i),interpolation=cv2.INTER_AREA)) for i in(1,2)]
_g=json.load(open('geo22.json'));CAN=np.array(_g['CAN']);SH=np.array(_g['SH']);CR=(2055.,1640.);MO=(1690.,1862.);CX,CY_=1027.5,820.
RDH=(255,140,122);NV=(24,34,54);HI=(255,206,60);LO=(110,225,250);LOP=(8,92,140);RDP=(170,26,28);GRP=(18,120,62);GRH=(130,240,160);HAZE=(168,200,224);ZS=1.
SKY=np.zeros((H,W,4),np.uint8);SKY[...,3]=255
def sky_(hor):
    k=int(hor)
    if k not in _sk:
        o=np.zeros((H,W,4),np.uint8);o[...,3]=255;u=np.clip(np.arange(H)/max(1,hor+8),0,1)**1.1
        for i,(a,b) in enumerate(zip((132,72,24),HAZE[::-1])):o[...,i]=(a+(b-a)*u)[:,None]
        _sk.clear();_sk[k]=o
    return _sk[k].copy()
_sk={};hz_=lambda x,y:0.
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

BX=(1300,600,2680,2040)
def lake(v,t,lv=0.,Rc=0.,Dc=0.,r0=60.,vd=0.,sw=0.,st=0.,salt=0.,clv=0.,film=0.,spin=None,dk=1.,hz=(900,2300)):
    O=LT.copy();Ho=HB.copy();P=np.float32([lv,*CR,Rc,Dc,r0,vd,sw,t,st,*MO,salt,t*3.4 if spin is None else spin,clv,film]);_K.build(up_(LT),fp_(LK),fp_(HB),fp_(NZ),LW_,LH,*BX,fp_(P),up_(O),fp_(Ho),LW_//2)
    T1,T2=LT1.copy(),LT2.copy();x0,y0,x1,y1=BX;b=O[y0:y1,x0:x1];T1[y0//2:y1//2,x0//2:x1//2]=cv2.resize(b,((x1-x0)//2,(y1-y0)//2),interpolation=cv2.INTER_AREA);T2[y0//4:y1//4,x0//4:x1//4]=cv2.resize(b,((x1-x0)//4,(y1-y0)//4),interpolation=cv2.INTER_AREA)
    v.H=Ho;return flat3(v,Ho,(O,T1,T2),Z0,dk,hz)
LT1=np.ascontiguousarray(cv2.resize(LT,(LW_//2,LH//2),interpolation=cv2.INTER_AREA));LT2=np.ascontiguousarray(cv2.resize(LT,(LW_//4,LH//4),interpolation=cv2.INTER_AREA))
def flat3(v,Ho,TT,M,dk,hz):
    o=sky_(v.hor);dep=np.full((H,W),1e9,np.float32);hc=(F_*3)(*HAZE[::-1]);h,w=Ho.shape
    _L.render(fp_(Ho),w,h,*[up_(q) for q in TT],fp_(M),F_(-1e4),F_(v.cx),F_(v.cy),F_(v.cz),F_(v.yaw),F_(v.f),F_(v.hor),F_(1.),F_(hz[0]),F_(hz[1]),hc,o.ctypes.data_as(_u),dep.ctypes.data_as(_f),W,H,F_(0))
    if dk!=1:o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255
    o=np.ascontiguousarray(o);v.dep=dep;return o,ctx(o)
def region(v):return flat3(v,RZ,TRm,RZ,1.,(700,1700))
def top(c):topd(c,.55);capd(c)
P2=lambda v,P,h=0.:np.array([q[:2] for q in (v.pt(p[0],p[1],h) for p in P) if q is not None])
def box3(c,v,x,y,z,a,L,B,Hh,col,al=1,deck=None):  # a simple solid boat hull in the 3D view
    ca,sa=math.cos(a),math.sin(a);Q=[(L/2,B/2),(L/2,-B/2),(-L/2,-B/2),(-L/2,B/2)];Q=[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in Q];lo=[v.pt(*q,z) for q in Q];hi=[v.pt(*q,z+Hh) for q in Q]
    if any(k is None for k in lo+hi) or al<=0:return
    F=[(-sum(lo[i][2] for i in(j,(j+1)%4)),j) for j in range(4)]
    for _,j in sorted(F):
        k=(j+1)%4;s=.55+.25*(j%2);c.move_to(*lo[j][:2]);c.line_to(*lo[k][:2]);c.line_to(*hi[k][:2]);c.line_to(*hi[j][:2]);c.close_path();rgb(c,tuple(q*s for q in col),al);c.fill()
    c.move_to(*hi[0][:2]);[c.line_to(*p[:2]) for p in hi[1:]];c.close_path();rgb(c,deck or col,al);c.fill_preserve();c.set_line_width(2);c.set_source_rgba(.05,.07,.1,.6*al);c.stroke()
BC=(196,74,48);TC=(240,240,236)
def boat(c,v,x,y,z,a,k=0,al=1,s=1.):
    if k:box3(c,v,x,y,z,a,13*s,6*s,3*s,(30,60,120),al,(150,70,50));box3(c,v,x+2*s*math.cos(a),y+2*s*math.sin(a),z+3*s,a,5*s,4*s,5*s,TC,al,(230,60,50))
    else:box3(c,v,x,y,z,a,22*s,8*s,3.2*s,BC,al,(120,104,92))
def hook(t):                                     # 0-3.1
    v=cam(t,(-.2,1032,1245,320,1018,760,1330,40),(3.15,1024,1165,300,1022,790,1330,20));u=R(t,-.6,3.1);f,c=lake(v,t+2,lv=mix(-.2,-2.7,u),Rc=mix(150,205,u),Dc=mix(34,56,u),r0=mix(70,92,u),vd=mix(38,56,u),sw=1,film=mix(.9,.35,u));top(c)
    sp_(c,v,t+2,mix(38,56,u));P1(c,'LOUISIANA, 1980',46,540,480,t,-1,NV,240);big(c,'THIS WHOLE LAKE',160,205,t,-.3,2.12,WH);big(c,'DISAPPEARED',185,350,t,.3,2.12,HI);big(c,'DOWN A HOLE',185,205,t,2.16,3.12,WH);return f,c
def sp_(c,v,t,vd,n=4,s=1.):                      # boats caught in the spin
    for i in range(n):
        ph=(t*.115+i/n)%1;r=mix(128,34,ph**1.2);a=i*2.1+t*(.35+.6*ph)+4*ph*ph;x,y=CX+r*math.cos(a),CY_+r*math.sin(a);z=v.H[int(clip(y,0,LH//2-1)),int(clip(x,0,LW_//2-1))];al=clip((1-ph)/.10)*clip(ph/.06)*(z<1.5 and LK[int(clip(y*2,0,LH-1)),int(clip(x*2,0,LW_-1))]>.5);boat(c,v,x,y,z,a+math.pi/2+.3,i==1,al,s)
LAc=(-91.98,29.98)
def loc(t):                                      # 3.12-4.5
    v=GC((3.0,-92,33,2600),(3.75,-92,31.2,5200),(4.6,-91.98,30.4,8200))(t,1.,800);f,c=earth(v,1.04);states(c,v,.5,3);f,c=up(f,c,v,'Louisiana',26*S(t,3.2,3.6),HI,.45,14);x,y=v.fwd([LAc])[0];dot(c,x,y-20,pop(t,3.5),(255,70,60),26);topd(c,.75);capd(c);P1(c,'LAKE PEIGNEUR',50,x,y+60,t,3.6,RDP,250);big(c,'LOUISIANA',205,215,t,3.2,4.52,HI);return f,c
def acres(t):                                    # 4.5-6.15
    v=cam(t,(4.4,1000,1370,560,990,640,1200,150),(6.25,975,1270,500,985,650,1200,160));f,c=lake(v,t);top(c);u=S(t,4.55,5.4);Q=cutline(P2(v,np.r_[SH,SH[:1]]),max(.01,u));lin(c,Q,11,HI,1,26);big(c,'ABOUT',160,200,t,4.5,6.17,WH);big(c,'1,000 ACRES',195,345,t,4.72,6.17,HI);return f,c
def water(c,x0,x1,y,yb,t,A=(34,120,176),B=(10,52,96),al=1.):
    g=C.LinearGradient(0,y,0,yb);g.add_color_stop_rgba(0,*[q/255 for q in A],al);g.add_color_stop_rgba(1,*[q/255 for q in B],al);c.move_to(x0,yb);[c.line_to(x,y+5*math.sin(x*.021+t*2.4)+3*math.sin(x*.047-t*3)) for x in range(int(x0),int(x1)+21,20)];c.line_to(x1,yb);c.close_path();c.set_source(g);c.fill()
    c.set_line_width(6);c.set_source_rgba(1,1,1,.75);[ (c.move_to if x==int(x0) else c.line_to)(x,y+5*math.sin(x*.021+t*2.4)+3*math.sin(x*.047-t*3)) for x in range(int(x0),int(x1)+21,20)];c.stroke()
def skyb(yb,A=(.10,.32,.60),B=(.72,.86,.94)):
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,yb);g.add_color_stop_rgb(0,*A);g.add_color_stop_rgb(1,*B);c.set_source(g);c.paint();return f,c
def ten(t):                                      # 6.15-7.96: as deep as a basketball hoop is high
    f,c=skyb(620);z=mix(1.,1.06,R(t,6.1,8));c.translate(540,900);c.scale(z,z);c.translate(-540,-900);y0,yb=690,1140;c.set_source_rgb(.36,.27,.20);c.rectangle(-60,yb-6,1200,900);c.fill();c.set_source_rgb(.52,.41,.30);c.rectangle(-60,yb-6,1200,26);c.fill()
    # hoop: rim at 10 ft (45 px a foot)
    c.set_source_rgb(.80,.82,.86);c.rectangle(790,yb-560,22,560);c.fill();c.set_source_rgb(.96,.97,.98);c.rectangle(660,yb-590,130,175);c.fill();c.set_line_width(9);c.set_source_rgb(.85,.16,.12);c.rectangle(692,yb-520,66,60);c.stroke();c.set_line_width(14);c.move_to(660,y0);c.line_to(565,y0);c.stroke();c.set_line_width(4);c.set_source_rgba(1,1,1,.9)
    for i in range(5):c.move_to(570+i*21,y0+4);c.line_to(588+i*12,y0+84)
    c.stroke();man(c,330,yb-76,8.6,(255,236,120));water(c,-60,1140,y0,yb,t,al=.36);c.set_line_width(10);rgb(c,HI,1);u=S(t,6.3,6.9);c.move_to(150,yb);c.line_to(150,mix(yb,y0,u));c.stroke()
    for y in(yb,mix(yb,y0,u)):c.move_to(116,y);c.line_to(184,y);c.stroke()
    P1(c,'10 FT',52,170,915,t,6.9,(150,96,8),120);P1(c,'HOOP: 10 FT',40,700,1050,t,6.7,RDP,170);c.identity_matrix();top(c);big(c,'BUT ONLY',165,205,t,6.17,7.98,WH);big(c,'10 FEET DEEP',185,355,t,6.6,7.98,HI);return f,c
# ---------- the cutaway: lake, ground, salt and mine (not to scale) ----------
ROW=((900,80),(1090,80),(1280,80));RX=[70+i*118 for i in range(5)];SHX=640
def derrick(c,x,y,a=0.,al=1.,s=1.):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rgb(c,(70,78,92),al);c.rectangle(-120,-34,240,40);c.fill();rgb(c,(214,150,40),al);c.rectangle(-120,-44,240,12);c.fill();rgb(c,(236,238,240),al);c.rectangle(48,-92,64,50);c.fill();rgb(c,(40,60,90),al);c.rectangle(60,-80,40,18);c.fill()
    c.set_line_width(8);rgb(c,(196,40,34),al);c.move_to(-52,-44);c.line_to(-13,-300);c.line_to(13,-300);c.line_to(40,-44);c.stroke();c.set_line_width(5)
    for i in range(5):
        u,w=i/5,(i+1)/5;xl=lambda q:mix(-52,-13,q);xr=lambda q:mix(40,13,q);yy=lambda q:mix(-44,-300,q);c.move_to(xl(u),yy(u));c.line_to(xr(w),yy(w));c.move_to(xr(u),yy(u));c.line_to(xl(w),yy(w));c.move_to(xl(w),yy(w));c.line_to(xr(w),yy(w))
    c.stroke();c.restore()
def cuta(t,cx,cy,z,hole=0.,rig=0.,rigy=0.,drill=0.,mine=1.,fill=0.,lvl=0.,shake=0.,men=1.,note=True,pipe=True,cage=None):
    f,c=skyb(800);c.save();c.translate(540+shake*7*math.sin(t*61),800+shake*5*math.sin(t*53));c.scale(z,z);c.translate(-cx,-cy);x0,x1=-900,1500
    g=C.LinearGradient(0,60,0,1500);[g.add_color_stop_rgb(p,*q) for p,q in((0,(.50,.38,.26)),(.18,(.42,.31,.22)),(.4,(.34,.25,.19)),(1,(.20,.15,.13)))];hill=lambda x:-78*math.exp(-((x-660)/210.)**2) if x>380 else 0
    c.move_to(x0,3000);c.line_to(x0,-8);c.line_to(-620,-8);c.curve_to(-560,-6,-560,66,-480,70);c.line_to(330,70);c.curve_to(390,68,400,-4,440,-26);[c.line_to(x,hill(x)-8) for x in range(450,1500,20)];c.line_to(x1,3000);c.close_path();c.set_source(g);c.fill()
    for i,yy in enumerate((170,270,390,520)):
        c.set_line_width(26);c.set_source_rgba(*((.62,.47,.31,.35) if i%2 else (.25,.17,.12,.35)));c.move_to(x0,yy);c.curve_to(-300,yy+14,100,yy-6,x1,yy-60);c.stroke()
    c.set_line_width(12);c.set_source_rgb(.33,.60,.24);c.move_to(450,hill(450)-10);[c.line_to(x,hill(x)-10) for x in range(460,1500,20)];c.stroke()
    for x,s in((470,1.),(520,1.25),(770,1.2),(830,1.),(900,1.3)):yy=hill(x)-12;c.set_source_rgb(.30,.21,.14);c.rectangle(x-5,yy-44*s,10,44*s);c.fill();c.set_source_rgb(.16,.42,.18);c.arc(x,yy-66*s,34*s,0,7);c.fill()
    if mine>0:                                   # the salt
        c.push_group();c.move_to(-330,3000);c.line_to(-330,1900);c.curve_to(-300,1200,-240,760,-60,640);c.curve_to(160,500,420,440,700,430);c.curve_to(980,430,1250,600,1400,1000);c.line_to(1500,3000);c.close_path();g=C.LinearGradient(0,430,0,1700);g.add_color_stop_rgb(0,.90,.93,.96);g.add_color_stop_rgb(.5,.72,.79,.87);g.add_color_stop_rgb(1,.50,.58,.70);c.set_source(g);c.fill_preserve();c.set_line_width(8);c.set_source_rgba(1,1,1,.9);c.stroke()
        rr=np.random.default_rng(4);c.set_line_width(3);c.set_source_rgba(1,1,1,.5)
        for _ in range(46):x,y=rr.uniform(0,1250),rr.uniform(700,1700);s=rr.uniform(8,18);c.rectangle(x,y,s,s)
        c.stroke();c.set_source_rgb(.10,.10,.14);c.rectangle(SHX-19,-60,38,1424);c.fill()
        for j,(yy,hh) in enumerate(ROW):
            c.set_source_rgb(.15,.13,.15);c.rectangle(RX[0],yy+hh-24,SHX-RX[0]+470,24);c.fill()
            for x in RX+[700,818,936]:
                g=C.LinearGradient(0,yy,0,yy+hh);g.add_color_stop_rgb(0,.16,.13,.14);g.add_color_stop_rgb(1,.42,.32,.20);c.set_source(g);c.rectangle(x,yy,84,hh);c.fill();g=C.RadialGradient(x+42,yy+6,2,x+42,yy+16,60);g.add_color_stop_rgba(0,1,.86,.5,.75);g.add_color_stop_rgba(1,1,.8,.4,0);c.set_source(g);c.rectangle(x,yy,84,hh);c.fill()
            fl=clip(fill*3-(2-j))
            if fl>0:
                y_=yy+hh-fl*(hh-4);c.save();[c.rectangle(x,yy,84,hh) for x in RX+[700,818,936]];c.rectangle(RX[0],yy+hh-24,SHX-RX[0]+470,24);c.set_fill_rule(C.FILL_RULE_WINDING);c.clip();g=C.LinearGradient(0,y_,0,yy+hh);g.add_color_stop_rgb(0,.24,.62,.86);g.add_color_stop_rgb(1,.08,.36,.64);c.set_source(g);c.rectangle(0,y_,1200,hh);c.fill();c.restore()
            if men>0:
                for i,x in enumerate(RX[1:]+[700,818,936]):
                    if (i+j)%2==0 or j==2:man(c,x+26+6*math.sin(t*1.5+i),yy+hh-14,1.25,(255,226,90),men);man(c,x+56,yy+hh-14,1.25,(255,150,70),men) if j else None
        c.set_line_width(9);c.set_source_rgb(.55,.60,.68);yy=hill(SHX)-10;c.move_to(SHX-44,yy);c.line_to(SHX-15,yy-150);c.line_to(SHX+15,yy-150);c.line_to(SHX+44,yy);c.move_to(SHX-34,yy-60);c.line_to(SHX+34,yy-60);c.stroke();c.arc(SHX,yy-150,20,0,7);c.stroke()
        if cage is not None:c.set_source_rgb(.95,.78,.25);c.rectangle(SHX-34,cage-72,68,78);c.fill();c.set_line_width(5);c.set_source_rgb(.2,.15,.05);c.rectangle(SHX-34,cage-72,68,78);c.stroke();[man(c,SHX-15+i*30,cage-12,1.5,(200,60,40)) for i in(0,1)]
        c.pop_group_to_source();c.paint_with_alpha(mine)
    if lvl<1:                                    # the lake
        y=2+66*lvl;c.save();c.move_to(-620,-8);c.curve_to(-560,-6,-560,66,-480,70);c.line_to(330,70);c.curve_to(390,68,400,-4,440,-26);c.close_path();c.clip();water(c,-640,460,y,74,t);c.restore()
    if hole>0:                                   # water rushing down a growing hole
        h=hole;yt=2+66*min(lvl,.95);xl=lambda y:-h*(1+2.6*math.exp(-(y-yt)/ (70+h*.6)))*(1+.10*math.sin(y*.03+3));xr=lambda y:h*(1+2.6*math.exp(-(y-yt)/(70+h*.6)))*(1+.10*math.sin(y*.026));ys=list(range(int(yt),921,20))
        c.move_to(xl(ys[0]),ys[0]);[c.line_to(xl(y),y) for y in ys];[c.line_to(xr(y),y) for y in ys[::-1]];c.close_path();c.set_source_rgb(.06,.20,.34);c.fill_preserve();c.save();c.clip();c.set_line_cap(C.LINE_CAP_ROUND)
        for i in range(90):
            q=((i*.6180)%1)*2-1;y=(i*137.3+t*1150)%980-40;c.set_line_width(3+h*.05);c.set_source_rgba(.62+.3*(i%3==0),.86,1,.75);c.move_to(h*q*(1+2.6*math.exp(-(max(y,yt)-yt)/(70+h*.6))),y);yy=y+70;c.line_to(h*q*(1+2.6*math.exp(-(max(yy,yt)-yt)/(70+h*.6))),yy);c.stroke()
        c.restore()
        for i in range(26):a=i*2.4+t*3;r=(i*37+t*90)%70;c.set_source_rgba(.9,.97,1,.8*(1-r/70));c.arc((h+r)*math.cos(a)+30,955-abs(r*math.sin(a))*.7,8+h*.08,0,7);c.fill()
    if pipe and drill>0:
        c.set_line_width(13);c.set_source_rgb(.09,.10,.13);c.move_to(0,-20);c.line_to(0,drill);c.stroke();c.set_line_width(7);c.set_source_rgb(.78,.82,.88);c.set_dash([26,8],-t*90*(shake<=0));c.move_to(0,-20);c.line_to(0,drill);c.stroke();c.set_dash([]);c.set_source_rgb(.92,.68,.18);c.move_to(-20,drill-26);c.line_to(20,drill-26);c.line_to(9,drill+12);c.line_to(-9,drill+12);c.close_path();c.fill()
    if rigy<220:
        c.save()
        if rigy>0:c.rectangle(-700,-900,1400,902+66*lvl);c.clip()
        derrick(c,0,2+66*lvl+rigy,rig,1.,1.);c.restore()
    c.restore();return f,c
def drillt(t):                                   # 7.96-13.8
    u=S(t,9.1,11.0);cy=float(np.interp(t,[7.9,8.9,11.0,11.95,12.35],[-130,-60,690,700,-140]));z=float(np.interp(t,[7.9,8.9,11.0,11.95,12.35,13.9],[1.5,1.45,1.35,1.4,1.5,1.62]));stk=1. if 10.96<t<12.0 else 0.
    f,c=cuta(t,0,cy,z,drill=mix(60,860,u),mine=0,shake=stk,rig=.16*S(t,12.25,13.8)**1.3);top(c);P1(c,'NOVEMBER 20, 1980',44,540,1190,t,8.05,NV,260) if t<9.3 else None
    if 9.2<t<12.0:P1(c,f'{int(1228*u):,} FT DOWN',54,790,800,t,9.25,LOP,240)
    big(c,'AN OIL CREW',165,205,t,7.98,10.12,WH);big(c,'DRILLS HERE',175,350,t,9.76,10.12,HI) if t<10.12 else None
    big(c,'DRILLS HERE',175,205,t,10.16,10.92,HI);big(c,'THE DRILL',165,205,t,10.94,11.9,WH);big(c,'GOT STUCK',195,355,t,11.1,11.9,RDH);big(c,'THE WHOLE RIG',165,205,t,11.92,13.8,WH);big(c,'STARTS TO TILT',165,350,t,12.3,13.8,RDH);return f,c
def sink(t):                                     # 13.8-17.22
    z=mix(1.62,1.52,R(t,13.8,17.2));u=S(t,15.2,16.3);f,c=cuta(t,mix(0,60,S(t,13.8,14.4)),-140,z,mine=0,drill=0,pipe=False,rig=mix(.16,1.25,u),rigy=250*S(t,15.9,16.85)**1.2,shake=.5*(15.2<t<16.6),lvl=.03)
    x=mix(150,470,S(t,13.75,15.3));X=lambda q:540+(q-60*S(t,13.8,14.4))*z;Y=800+(4+140)*z;c.save();c.translate(X(x),Y+5*math.sin(t*4));c.scale(z,z);c.move_to(-62,-14);c.line_to(66,-14);c.line_to(48,14);c.line_to(-50,14);c.close_path();c.set_source_rgb(.95,.95,.93);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(.8,.2,.15);c.stroke();[man(c,-36+i*24,-26,1.35,(255,150,60)) for i in range(4)];c.restore()
    if t>15.9:
        for i in range(24):a=i*.7;r=((i*.31+t*1.3)%1);c.set_source_rgba(.9,.97,1,.9*(1-r));c.arc(X(0)+math.cos(a)*r*260,Y-60*math.sin(r*3.14)*(1+i%3),13*(1-r)+3,0,7);c.fill()
    top(c);big(c,'THEY GOT OFF',165,205,t,13.84,15.1,WH);big(c,'JUST IN TIME',170,350,t,14.4,15.1,GRH);big(c,'THE RIG',185,205,t,15.12,17.24,WH);big(c,'TIPPED OVER',180,355,t,15.5,16.32,RDH);big(c,'VANISHED',210,360,t,16.34,17.24,RDH);return f,c
def minev(t):                                    # 17.22-19.78
    u=S(t,17.2,18.5);f,c=cuta(t,mix(0,300,u),mix(-140,820,u),mix(1.52,.80,u),drill=900,mine=S(t,17.35,18.0),pipe=False,hole=9,rigy=400,lvl=.1);top(c);P1(c,'NOT TO SCALE',46,240,1215,t,18.4,NV,140);big(c,'UNDER THE LAKE',160,205,t,17.26,19.8,WH);big(c,'A GIANT SALT MINE',165,350,t,18.24,19.8,HI);return f,c
def pour(t):                                     # 21.7-26.5
    f,c=cuta(t,mix(150,215,R(t,21.7,26.5)),mix(560,640,R(t,21.7,26.5)),mix(.86,.94,R(t,21.7,26.5)),mine=1,pipe=False,rigy=400,hole=mix(10,92,.35*S(t,21.8,23.4)+.65*S(t,24.6,26.3)),fill=.05+.62*R(t,21.8,26.5),lvl=.12+.4*R(t,21.7,26.5),men=0);top(c)
    if t>25:
        q=mix(10,92,.35+.65*S(t,24.6,26.3))*.9;hx=540-mix(150,215,R(t,21.7,26.5))*mix(.86,.94,R(t,21.7,26.5));arrow(c,(hx-q-14,930),(hx-q-130,930),1,YE,28);arrow(c,(hx+q+14,930),(hx+q+130,930),1,YE,28)
    P1(c,'WATER',44,150,600,t,21.95,LOP,110);P1(c,'SALT',44,880,680,t,22.2,NV,100);big(c,'THE LAKE',185,205,t,21.72,23.5,WH);big(c,'POURS IN',200,355,t,22.3,23.5,(140,215,255));big(c,'WATER',190,205,t,23.54,25.0,(140,215,255));big(c,'DISSOLVES SALT',165,350,t,24.08,25.0,WH);big(c,'THE HOLE',185,205,t,25.03,26.55,WH);big(c,'KEPT GROWING',170,350,t,25.4,26.55,RDH);return f,c
def whirl(t):                                    # 26.5-31.8
    v=cam(t,(26.4,880,1150,250,1030,815,1400,10),(28.6,965,1190,265,1030,812,1420,-10),(30.2,1010,1150,240,1032,815,1420,0),(31.9,985,1160,255,1065,795,1420,0));cs=S(t,30.3,31.3);u=R(t,26.4,31.9);f,c=lake(v,t,lv=mix(-1.2,-2.4,u),Rc=mix(195,215,u)+42*cs,Dc=60,r0=96,vd=58,sw=1,film=mix(.7,.4,u));sp_(c,v,t*1.35,58,5,1.35);top(c)
    if 27.0<t<28.4:
        a,b=v.pt(CX+49*v.fy,CY_-49*v.fx,3),v.pt(CX-49*v.fy,CY_+49*v.fx,3);p=S(t,27.1,27.6);m=(a[0]+b[0])/2;x0,x1=mix(m,a[0],p),mix(m,b[0],p);c.set_line_width(12);rgb(c,HI,1);c.move_to(x0,a[1]);c.line_to(x1,b[1]);[ (c.move_to(x,y-26),c.line_to(x,y+26)) for x,y in((x0,a[1]),(x1,b[1]))];c.stroke();P1(c,'1/4 MILE',56,m,a[1]+85,t,27.4,(150,96,8),170)
    if t>30.6:q=v.pt(1172,800,6);P1(c,'SHORE FALLS IN',44,q[0],q[1]-60,t,30.7,RDP,220)
    big(c,'A WHIRLPOOL',175,205,t,26.62,28.36,WH);big(c,'1/4 MILE WIDE',165,350,t,27.36,28.36,HI);big(c,'IT SWALLOWED',160,205,t,28.4,30.36,WH);big(c,'BARGES',205,360,t,28.8,29.48,RDH);big(c,'A TUGBOAT',195,355,t,29.5,30.36,RDH);big(c,'EVEN PART OF',160,205,t,30.4,31.82,WH);big(c,'THE SHORE',200,355,t,31.0,31.82,RDH);return f,c
def gone(t):                                     # 31.8-34.05
    v=cam(t,(31.7,1010,1190,320,1020,730,1300,10),(34.2,1000,1290,420,1005,690,1250,40));u=S(t,31.7,33.2);f,c=lake(v,t,lv=mix(-2.4,-3.9,u),Rc=240,Dc=62,r0=mix(80,40,u),vd=58,sw=max(0,1-S(t,32.6,33.3)),film=.4*(1-u),clv=-54);top(c)
    x,y=880,560;p=pop(t,31.95)
    if p>0:c.save();c.translate(x,y);c.scale(p,p);c.set_source_rgba(.03,.05,.1,.8);c.arc(0,0,104,0,7);c.fill();rgb(c,HI,1);c.move_to(0,0);c.arc(0,0,88,-math.pi/2,-math.pi/2+math.pi*.5*S(t,32.0,33.0));c.close_path();c.fill();c.set_line_width(9);c.set_source_rgb(1,1,1);c.arc(0,0,92,0,7);c.stroke();[ (c.move_to(78*math.sin(i*math.pi/6),-78*math.cos(i*math.pi/6)),c.line_to(90*math.sin(i*math.pi/6),-90*math.cos(i*math.pi/6))) for i in range(12)];c.stroke();c.restore()
    big(c,'IN 3 HOURS',195,205,t,31.84,34.08,HI);big(c,'IT WAS GONE',180,355,t,33.0,34.08,WH);return f,c
def canal(t):                                    # 34.05-39.5
    v=cam(t,(33.9,640,1090,430,640,560,1150,180),(36.2,700,1260,470,670,640,1150,110),(39.6,680,1200,430,660,600,1150,120));f,c=region(v);top(c);bk=t>37.1;D=P2(v,CAN[::-1] if bk else CAN);
    if len(D)>2:lin(c,cutline(D,S(t,35.5,36.5)) if t<36.5 else D,24,(255,110,84) if bk else WAT,.95,30);t>36.2 and flow(c,D,(t-(37.1 if bk else 36.2))*230,44,(224,60,40) if bk else WAT,.0 if 0 else .85,112)
    a=v.pt(605,345);b=v.pt(720,985);dot(c,a[0],a[1],1,HI,24);P1(c,'THE LAKE',46,a[0]-150,a[1]-10,t,34.2,(150,96,8),150);P1(c,'TO THE GULF',46,b[0]+40,b[1],t,36.4,LOP,170) if not bk else P1(c,'SALT WATER',50,b[0]+40,b[1],t,37.2,RDP,180)
    big(c,'THEN IT GOT',165,205,t,34.12,35.44,WH);big(c,'STRANGER',205,355,t,34.6,35.44,HI);big(c,'THIS CANAL RUNS',160,205,t,35.48,37.1,WH);big(c,'TO THE GULF',180,350,t,36.3,37.1,(140,215,255));big(c,'IT FLOWED',180,205,t,37.12,38.56,WH);big(c,'BACKWARD',205,360,t,37.44,38.56,RDH);big(c,'FOR 2 DAYS',200,215,t,38.6,39.55,HI);return f,c
def stream(t):                                   # 39.5-40.9
    v=cam(t,(39.4,1130,640,180,930,880,1150,240),(41.0,1095,675,145,940,880,1150,270));f,c=lake(v,t,lv=-3.9,Rc=240,Dc=62,st=1.25,clv=-46);top(c);a=v.pt(850,930,3);P1(c,'CANAL',46,a[0],a[1]-70,t,39.6,LOP,130);big(c,'SALT WATER',185,205,t,39.54,40.92,(140,215,255));big(c,'POURED IN',195,355,t,40.0,40.92,WH);return f,c
def fall(t):                                     # 40.9-42.18
    f,c=skyb(560);z=mix(1.0,1.08,R(t,40.8,42.3));c.translate(540,850);c.scale(z,z);c.translate(-540,-850);c.set_source_rgb(.25,.18,.14);c.rectangle(-100,575,1300,1500);c.fill()
    g=C.LinearGradient(0,560,0,1240);g.add_color_stop_rgb(0,.60,.46,.32);g.add_color_stop_rgb(1,.28,.20,.15);c.move_to(-100,600);c.line_to(470,600);c.curve_to(520,640,490,760,520,880);c.curve_to(550,1000,520,1100,560,1240);c.line_to(560,2000);c.line_to(-100,2000);c.close_path();c.set_source(g);c.fill()
    for i in range(5):c.set_line_width(12);c.set_source_rgba(.2,.13,.09,.4);c.move_to(-100,700+i*110);c.line_to(500+i*8,690+i*112);c.stroke()
    g=C.LinearGradient(860,0,1100,0);g.add_color_stop_rgb(0,.34,.25,.19);g.add_color_stop_rgb(1,.46,.34,.24);c.move_to(1200,560);c.line_to(1010,580);c.curve_to(940,760,960,1000,900,1240);c.line_to(900,2000);c.line_to(1200,2000);c.close_path();c.set_source(g);c.fill();water(c,-100,470,556,604,t);water(c,500,960,1190,2000,t,(30,104,150),(8,40,78))
    c.move_to(440,552);c.curve_to(600,560,700,760,730,1210);c.line_to(520,1210);c.curve_to(530,960,520,720,470,606);c.close_path();c.set_source_rgb(.44,.72,.88);c.fill_preserve();c.save();c.clip();c.set_line_cap(C.LINE_CAP_ROUND)
    fx=lambda y,q:mix(mix(470,440,clip((612-y)/60)),mix(522,728,clip(q)),clip((y-552)/650)**.75)
    for i in range(70):
        q=(i*.618)%1;y=(i*97.3+t*980)%820+480;c.set_line_width(3+3*(i%3==0));c.set_source_rgba(1,1,1,.55);c.move_to(fx(y,q),y);[c.line_to(fx(y+k*18,q),y+k*18) for k in range(1,6)];c.stroke()
    c.restore()
    for i in range(44):r=((i*.37+t*.9)%1);a=i*2.4;c.set_source_rgba(.92,.97,1,.42*(1-r));c.arc(630+math.cos(a)*(60+190*r),1196-130*r*abs(math.sin(a)),26+46*r,0,7);c.fill()
    c.save();c.translate(210+12*math.sin(t*2),548);c.scale(1.5,1.5);c.move_to(-60,-16);c.line_to(66,-20);c.line_to(46,12);c.line_to(-52,12);c.close_path();c.set_source_rgb(.95,.95,.93);c.fill();c.set_source_rgb(.16,.40,.62);c.rectangle(-30,-44,40,28);c.fill();c.set_line_width(5);c.set_source_rgb(.4,.3,.2);c.move_to(20,-18);c.line_to(20,-92);c.line_to(62,-30);c.stroke();c.restore()
    P1(c,'FROM THE CANAL',48,262,690,t,41.0,LOP,190);P1(c,'INTO THE HOLE',48,760,1110,t,41.1,NV,190);c.identity_matrix();top(c);big(c,'A GIANT',185,205,t,40.9,42.2,WH);big(c,'WATERFALL',205,360,t,41.28,42.2,(140,215,255));return f,c
def popup(t):                                    # 42.18-45.0
    v=cam(t,(42.1,900,1090,180,1030,810,1350,140),(45.1,960,1110,200,1030,805,1350,140));f,c=lake(v,t,Rc=240,Dc=62,salt=.55);
    for i,(x,y,a) in enumerate(((985,800,.4),(1050,838,2.2),(1010,872,1.2),(1068,770,.1),(945,850,2.8))):
        s=43.35+i*.16;q=t-s
        if q<0:
            if q>-.5:p=v.pt(x,y,0);[(c.set_source_rgba(1,1,1,.7*(1-abs(q)*1.6)),c.arc(p[0]+20*math.cos(k*2.1+t*9),p[1]+8*math.sin(k*2.1+t*9),7,0,7),c.fill()) for k in range(6)]
            continue
        p=v.pt(x,y,0);r=q*150
        if q<1:c.save();c.translate(p[0],p[1]);c.scale(1,.42);c.set_line_width(9);c.set_source_rgba(1,1,1,1-q);c.arc(0,0,30+r,0,7);c.stroke();c.restore()
        boat(c,v,x,y,9*math.exp(-q*3.2)*abs(math.cos(q*7))-1.2,a,0,1,1.5)
    top(c);big(c,'SUNKEN BARGES',165,205,t,42.24,45.02,WH);big(c,'POPPED BACK UP',165,350,t,43.4,45.02,HI);return f,c
def alive(t):                                    # 45.0-48.04
    if t<46.0:u=S(t,45.0,46.0);f,c=cuta(t,mix(430,560,u),mix(700,40,u),mix(1.45,1.55,u),mine=1,pipe=False,rigy=400,hole=60,fill=.45,lvl=.5,men=0,cage=mix(1000,-50,u));yy=800+(mix(1000,-50,u)-mix(700,40,u))*mix(1.45,1.55,u);xx=540+(640-mix(430,560,u))*mix(1.45,1.55,u);arrow(c,(xx+105,yy+40),(xx+105,yy-130),1,GRH,30);P1(c,'MINE ELEVATOR',52,xx-292,yy-40,t,45.05,GRP,230);top(c);big(c,'AND EVERYONE',165,205,t,45.02,46.0,WH);return f,c
    v=cam(t,(45.9,1060,1210,260,1080,740,1250,180),(48.1,1040,1180,250,1070,740,1250,190));f,c=lake(v,t,Rc=240,Dc=62,salt=.55,dk=.40);n=51;k=int(n*clip((t-46.0)/1.1));cols=10
    for i in range(n):
        x=540+((i%cols)-(4.5 if i<50 else 0))*98;y=640+(i//cols)*116;on=i<k;man(c,x,y,2.75*(1+.3*max(0,1-abs(t-46.0-1.1*i/n)*8)),(120,238,150) if on else (120,130,146),1 if on else .55)
    top(c);P1(c,'51 PEOPLE UNDERGROUND',54,540,510,t,46.05,NV,300);big(c,'EVERYONE',200,205,t,46.0,48.06,WH);big(c,'GOT OUT ALIVE',170,355,t,46.88,48.06,GRH);return f,c
def proof(t):                                    # 48.04-50.54
    f,c=cuta(t,mix(255,275,R(t,48,50.6)),mix(520,540,R(t,48,50.6)),mix(.86,.93,R(t,48,50.6)),mine=1,drill=870,men=0,lvl=.0);top(c);P1(c,'THE DRILL?',56,300,720,t,48.75,RDP,200);P1(c,'THE MINE?',56,720,1190,t,49.15,RDP,200);big(c,'NO ONE PROVED',165,205,t,48.08,50.56,WH);big(c,'WHAT WENT WRONG',160,350,t,49.5,50.56,HI);return f,c
def salty(t):                                    # 50.54-53.05
    v=cam(t,(50.4,1000,1240,440,990,660,1200,140),(53.2,1010,1330,520,990,650,1200,150));u=S(t,51.9,52.8);f,c=lake(v,t,Rc=240*0+.0,salt=u);top(c);P1(c,'LAKE PEIGNEUR TODAY',46,540,1190,t,50.7,NV,290);big(c,'THIS FRESH LAKE',160,205,t,50.58,52.2,WH);big(c,'IS NOW',180,205,t,52.2,53.06,WH);big(c,'SALTY',220,360,t,52.4,53.06,(120,240,225));return f,c
def deep(t):                                     # 53.05-55
    f,c=skyb(560);z=mix(1.0,1.07,R(t,53,55.1));c.translate(540,850);c.scale(z,z);c.translate(-540,-850);u=S(t,53.1,54.2);y0=560;D=mix(32,640,u);c.set_source_rgb(.40,.29,.21);c.rectangle(-100,y0-12,1300,1600);c.fill();c.set_source_rgb(.33,.60,.24);c.rectangle(-100,y0-22,1300,16);c.fill()
    c.save();c.move_to(40,y0-30);c.line_to(1040,y0-30);c.line_to(1030,y0+32);c.curve_to(860,y0+40,820,y0+D*.55,720,y0+D);c.line_to(400,y0+D);c.curve_to(300,y0+D*.55,240,y0+40,60,y0+32);c.close_path();c.clip();c.set_source_rgb(.40,.62,.80);c.rectangle(0,y0-40,1100,60);c.fill();water(c,0,1100,y0,y0+700,t,(30,160,158),(6,52,84));c.restore()
    c.set_line_width(10);c.set_source_rgba(.95,.97,1,.85);c.move_to(1030,y0+32);c.curve_to(860,y0+40,820,y0+D*.55,720,y0+D);c.line_to(400,y0+D);c.curve_to(300,y0+D*.55,240,y0+40,60,y0+32);c.stroke();c.save();c.translate(690+8*math.sin(t*2),y0-6);c.move_to(-46,-12);c.line_to(50,-14);c.line_to(36,10);c.line_to(-40,10);c.close_path();c.set_source_rgb(1,1,1);c.fill();man(c,-4,-22,1.2,(255,150,60));c.restore()
    c.set_line_width(13);rgb(c,HI,1);c.move_to(540,y0);c.line_to(540,y0+D-8);c.move_to(500,y0+4);c.line_to(580,y0+4);c.move_to(500,y0+D-8);c.line_to(580,y0+D-8);c.stroke();P1(c,'ONCE 10 FT',56,235,y0+118,t,53.1,NV,170);c.identity_matrix();top(c);big(c,'UP TO',175,205,t,53.08,60,WH);big(c,f'{int(round(mix(10,200,u)/10)*10)} FT DEEP',200,355,t,53.12,60,HI);return f,c
def scene(t):
    if t<3.12:return hook(t)
    if t<4.5:return loc(t)
    if t<6.15:return acres(t)
    if t<7.96:return ten(t)
    if t<13.8:return drillt(t)
    if t<17.22:return sink(t)
    if t<19.78:return minev(t)
    if t<21.7:f,c=photo('ph_salt',t,19.78,21.7,'REAL PHOTO: SALT TUNNEL, NM',.42,.5,1.0,1.18);big(c,'ABOUT 50 PEOPLE',160,205,t,19.8,21.72,WH);big(c,'INSIDE',205,355,t,20.8,21.72,RDH);return f,c
    if t<26.52:return pour(t)
    if t<31.8:return whirl(t)
    if t<34.05:return gone(t)
    if t<39.5:return canal(t)
    if t<40.88:return stream(t)
    if t<42.18:return fall(t)
    if t<45.0:return popup(t)
    if t<48.04:return alive(t)
    if t<50.54:return proof(t)
    if t<53.05:return salty(t)
    return deep(t)
J=json.load(open('w.json'));WD=[['Atchafalaya' if q[0]=='Achafalaya' else q[0],*q[1:]] for q in J['words']]
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short22-vanished-lake-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('ten feet','10 feet').replace('fifty','50').replace('two hundred','200').split()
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
CUT=[3.12,4.5,6.15,7.96,13.8,17.22,19.78,21.7,26.52,31.8,34.05,39.5,40.88,42.18,45.0,46.0,48.04,50.54,53.05]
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
