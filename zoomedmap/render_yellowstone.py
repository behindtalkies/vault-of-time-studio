import cv2,numpy as np,cairocffi as C,json,math,re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,DUR=1080,1920,30,61.2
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
import live,os
# ---------- map: x = (lon+111.07)*713, y = (44.32-lat)*1000 ----------
px=lambda lo,la:((lo+111.07)*713.,(44.32-la)*1000.)
GEO=json.load(open('geo.json'));G_={k:[[px(*p) for p in r] for r in v] for k,v in GEO.items()}
from shapely.geometry import Polygon as _P
from shapely.ops import unary_union as _U
_g=_U([_P(r).buffer(0) for k in('Wyoming','park') for r in G_[k]]).buffer(1).buffer(-1);G_['DW']=[[tuple(p) for p in q.exterior.coords] for q in (_g.geoms if hasattr(_g,'geoms') else [_g]) if q.area>1e4]
class Layer:
    def __init__(s,n,b,fe):
        a=cv2.imread(n+'.png');h,w=a.shape[:2];s.x0,s.y0=px(b[0],b[2]);s.x1,s.y1=px(b[1],b[3]);fx=np.minimum(np.arange(w),np.arange(w)[::-1])/fe;fy=np.minimum(np.arange(h),np.arange(h)[::-1])/fe;m=np.clip(np.minimum(fx[None],fy[:,None]),0,1);m=(m*m*(3-2*m)*255) if fe>1 else np.full((h,w),255.)
        s.L=[np.dstack([a*(m/255)[...,None],m]).astype(np.uint8)]
        for _ in range(3):s.L.append(cv2.resize(s.L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        s.w,s.h=w,h
    def draw(s,o,v):
        X0,Y0=v(s.x0,s.y0);X1,Y1=v(s.x1,s.y1)
        if X1<0 or X0>W or Y1<0 or Y0>H:return o
        kx=(X1-X0)/s.w;ky=(Y1-Y0)/s.h
        if kx<.12:return o
        i=int(clip(math.floor(math.log2(max(1,1/kx))),0,3));p=2**i;a=cv2.warpAffine(s.L[i],np.float32([[kx*p,0,X0],[0,ky*p,Y0]]),(W,H),flags=cv2.INTER_CUBIC if kx>1.1 else cv2.INTER_LINEAR);m=a[...,3]
        return a if o is None or m.min()==255 else cv2.add(cv2.multiply(o,cv2.merge([255-m]*4),scale=1/255),a)
LY=[Layer('L_wide2',(-118.5,-102.5,50,39),1),Layer('L_mid',(-113,-108,46.9,42.2),160),Layer('L_main',(-111.7,-109.5,45.3,43.9),190),Layer('L_det',(-111.45,-110.75,44.62,44.0),200)]
def base(v):
    o=np.full((H,W,4),(120,174,182,255),np.uint8)
    for l in LY:o=l.draw(o,v)
    o=o.copy() if not o.flags['C_CONTIGUOUS'] else o;o[...,3]=255;return o
def path(c,v,rs):
    for r in rs:
        c.move_to(*v(*r[0]));[c.line_to(*v(*p)) for p in r[1:]];c.close_path()
def fill(c,v,k,col,al):
    if al<=0:return
    path(c,v,G_[k]);c.set_source_rgba(*[x/255 for x in col],al);c.fill()
def edge(c,v,k,col,w,al=1,case=True):
    if al<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc,a in((((w+7),(8,18,34),.55*al),) if case else ())+((w,col,al),):path(c,v,G_[k]);c.set_line_width(ww);c.set_source_rgba(*[x/255 for x in cc],a);c.stroke()
class Ring_:
    def __init__(s,k):
        P=np.array(G_[k][0]);s.P=P;s.L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    def cut(s,u):
        d=u*s.L[-1];m=s.L<d;return np.vstack([s.P[m],[np.interp(d,s.L,s.P[:,0]),np.interp(d,s.L,s.P[:,1])]])
RP=Ring_('park')
ID,MT_,WY=(255,176,32),(38,190,170),(70,130,255);SX,SY=px(-111.0745,44.32);SY-=38
def strip(c,v,t,al=1,col=(255,48,40),glow=1):
    if al<=0:return
    pu=.75+.25*math.sin(t*6);x0,y0=v(px(-111.098,44)[0],px(0,44.5075)[1]);x1,y1=v(px(-111.051,44)[0],px(0,44.133)[1])
    for w,a in((70,.10),(44,.16),(22,.24)):path(c,v,G_['p_Idaho']);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w*glow);c.set_source_rgba(*[q/255 for q in col],a*pu*al);c.stroke()
    fill(c,v,'p_Idaho',col,(.62+.16*pu)*al);edge(c,v,'p_Idaho',WH,5,al)
def dim(c,v,k,al):          # darken everything outside k
    if al<=0:return
    c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,0,W,H);path(c,v,G_[k]);c.set_source_rgba(.01,.03,.08,al);c.fill();c.restore()
LB=[]
def lab(s_,px_,p,a,b,col=WH,d=(0,0)):LB.append((s_,px_,p,d,a,b,col))
def block(f,c,v,t,k,h,col=(255,48,40)):            # the strip stands up out of the tilted map
    P=[tm(*v(*p)) for p in G_[k][0]][::3];P=[(x,y) for x,y in P];T_=[(x,y-h) for x,y in P];pu=.85+.15*math.sin(t*6)
    c.set_source_rgba(1,.15,.10,.30*pu);c.set_line_width(46);c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.stroke()
    n=len(P);O=sorted(range(n),key=lambda i:P[i][1]+P[(i+1)%n][1])
    for i in O:
        a,b=P[i],P[(i+1)%n];sh=.42+.30*abs(math.cos(math.atan2(b[1]-a[1],b[0]-a[0])));g=C.LinearGradient(0,max(a[1],b[1]),0,min(a[1],b[1])-h);g.add_color_stop_rgba(0,sh*.55,.03,.03,1);g.add_color_stop_rgba(1,sh*1.25,.14,.11,1);c.set_source(g);c.move_to(*a);c.line_to(*b);c.line_to(b[0],b[1]-h);c.line_to(a[0],a[1]-h);c.close_path();c.fill()
    c.move_to(*T_[0]);[c.line_to(*p) for p in T_[1:]];c.close_path();c.set_source_rgb(1,.27*pu,.20*pu);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(5);c.stroke()
def fin(f,c,v,t,p,rot,pts=()):
    P=[(a,v(*b),e) for a,b,e in [(l[:2],l[2],l[3:]) for l in LB]];f,c=tilt(f,c,p,rot)
    for (s_,q),xy,(d,a,b,col) in P:
        x,y=tm(*xy);put(c,s_,q,clip(x+d[0],210,W-210),clip(y+d[1],330,1240),t,a,b,col,BK)
    LB.clear();return f,c
MA=track([(4.4,250,60,1650),(5.4,40,-10,700),(7.1,SX,SY,480)])
MB=track([(9.8,-300,300,5200),(11.0,300,-120,2300),(12.9,300,-150,1650),(14.5,100,-120,3500),(16.1,60,-60,3300),(17.8,SX+8,SY,520)])
MC=track([(17.7,SX+8,SY,520),(18.9,300,-150,1750),(20.2,420,60,2100),(22.7,420,20,1900)])
ME=track([(28.1,-500,420,5200),(29.8,-420,380,4700),(31.3,300,520,4300),(32.9,SX,SY,540),(33.8,SX,SY,480)])
MG=track([(42.4,SX,SY,640),(44.1,SX+300,SY-60,1500),(45.0,SX,SY,640),(46.7,SX+6,SY,465)])
MH=track([(49.9,250,-560,1500),(50.7,260,-640,1050),(51.4,265,-650,980)])
MI=track([(54.9,300,-60,1300),(56.4,SX,SY,540),(57.6,SX,SY,475)])
def aim(sp,p,rot,C_=(W/2,840)):                    # camera that keeps the strip at C_ after the tilt
    q=.40*W*p;M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32([[0,0],[W,0],[W+q,H*(1+.02*p)],[-q,H*(1+.02*p)]]));a=math.radians(abs(rot));z=math.cos(a)+math.sin(a)*1.13*max(1,H*.54/(W/2)*.9)
    M=M@np.vstack([cv2.getRotationMatrix2D((W/2,CY),rot,z),[0,0,1]]);w=np.linalg.inv(M)@np.array([*C_,1.]);x,y=w[0]/w[2],w[1]/w[2];k=W/sp;return View(SX-(x-W/2)/k,SY+20-(y-CY)/k,sp)
R1=lambda t:mix(-40,-14,E(R(t,44.1,46.9)));R2=lambda t:mix(12,44,R(t,54.9,57.6))
def map_(t):
    if t<9.8:v=MA(t)
    elif t<17.7:v=MB(t)
    elif t<22.6:v=MC(t)
    elif t<34:v=ME(t)
    elif t<46.7:v=aim(mix(2600,1250,S(t,44.1,45.6))-60*R(t,45.4,46.7),1.5,R1(t))
    elif t<51.4:v=MH(t)
    else:v=aim(mix(2300,1180,S(t,54.9,56.6)),1.5,R2(t))
    f=base(v);c=ctx(f);LB.clear();k=v.k
    if t<9.8:
        dim(c,v,'park',.42*S(t,4.5,5.2)*(1-S(t,5.6,6.6)));edge(c,v,'park',WH,6,1);strip(c,v,t,1)
        lab('YELLOWSTONE',84,(330,-150),4.5,5.7,WH);put(c,'NO ONE',150,W/2,255,t,5.68,7.12,YE,BK);put(c,'TO CALL',104,W/2,385,t,5.95,7.12,WH,BK)
        return fin(f,c,v,t,.55*S(t,4.4,5.6),ROT(t,[(4.4,-10),(7.1,5)]))
    if t<17.7:
        u=S(t,10.7,12.2);st=lambda a:pop(t,a,.3)
        for n,col,a in(('Idaho',ID,13.14),('Montana',MT_,13.5),('Wyoming',WY,13.84)):
            z=R(t,a,a+.18);al=(.46+.25*max(0,1-(t-a)/.4))*z*(1-.55*S(t,16.4,17.3));fill(c,v,n,col,al);edge(c,v,n,WH,5 if t<14.6 else 7,z)
        if u>0:
            P=RP.cut(u);line(c,P,YE if t<13 else WH,9 if t<13 else 7,1,tr=v)
            if u<1:x,y=v(*P[-1]);G=C.RadialGradient(x,y,0,x,y,80);G.add_color_stop_rgba(0,1,.95,.6,.95);G.add_color_stop_rgba(1,1,.8,.2,0);c.set_source(G);c.arc(x,y,80,0,7);c.fill()
            fill(c,v,'park',YE,.20*S(t,12.0,12.4)*(1-S(t,12.9,13.4)))
        strip(c,v,t,S(t,16.25,16.6),glow=clip((t-16.3)/1.2,.25,1))
        put(c,'1872',240,W/2,320,t,11.84,13.0,YE,BK);put(c,'3 TERRITORIES',112,W/2,250,t,13.52,14.72,WH,BK);put(c,'3 STATES',150,W/2,250,t,15.28,16.3,YE,BK)
        lab('IDAHO',74,(-1080,560),13.16,16.3,WH);lab('MONTANA',74,(420,-1010),13.52,16.3,WH);lab('WYOMING',74,(1050,850),13.86,16.3,WH)
        put(c,'IDAHO',190,W/2,300,t,16.96,17.72,YE,BK)
        return fin(f,c,v,t,.9*S(t,9.9,11)*(1-S(t,12.8,13.4))+.5*S(t,13.2,14),ROT(t,[(9.8,-9),(12.8,4),(14.5,-3),(17.7,6)]))
    if t<22.6:
        edge(c,v,'park',WH,7,1);strip(c,v,t,1-S(t,19.9,20.6));q=S(t,19.76,20.9)
        for n in('Idaho','Montana','Wyoming'):edge(c,v,n,WH,4,.55,False)
        if q>0:
            fill(c,v,'Wyoming',WY,.50*R(t,19.1,19.6));c.save();path(c,v,G_['park']);c.clip();x,y=v(700,250);r=q*1500*k;G=C.RadialGradient(x,y,max(0,r-160*k),x,y,max(r,1));a_=.66;G.add_color_stop_rgba(0,WY[0]/255,WY[1]/255,WY[2]/255,a_);G.add_color_stop_rgba(.75,.55,.78,1,.85);G.add_color_stop_rgba(1,WY[0]/255,WY[1]/255,WY[2]/255,0);c.set_source(G);c.paint();c.restore();edge(c,v,'park',WH,8,1)
        put(c,'WHOLE PARK',128,W/2,235,t,19.84,21.6,WH,BK);put(c,'1 COURT',150,W/2,365,t,20.64,21.6,YE,BK);put(c,"WYOMING'S",150,W/2,285,t,21.71,22.62,(150,195,255),BK)
        return fin(f,c,v,t,.8*S(t,17.7,19),ROT(t,[(17.7,6),(21.6,-6)]))
    if t<34:
        z1,z2=S(t,28.55,29.3),S(t,30.15,31.1);ov=S(t,31.75,32.35);g_=1-.80*ov;fill(c,v,'Idaho',ID,.66*z1*g_);edge(c,v,'Idaho',WH,7,z1*(1-.5*ov))
        for n in('Montana','Wyoming'):edge(c,v,n,WH,4,.55,False)
        if z2>0:c.save();x,y=v(1500,900);c.arc(x,y,max(1,z2*3600*k),0,7);c.clip();fill(c,v,'DW',(40,105,255),.60*g_);edge(c,v,'DW',WH,7,1-.5*ov);c.restore()
        if z2>0:fill(c,v,'p_Idaho',(60,230,90),.85*S(t,30.9,31.3)*(1-ov))
        if ov>0:c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,0,W,H);path(c,v,G_['p_Idaho']);c.set_source_rgba(.02,.04,.09,.50*ov);c.fill();c.restore();strip(c,v,t,ov,col=(40,235,90),glow=1.3)
        put(c,'STATE: IDAHO',118,W/2,225,t,28.6,31.9,ID,BK);put(c,'DISTRICT: WYOMING',94,W/2,350,t,30.2,31.9,WH,BK);put(c,'BOTH: ONLY HERE',112,W/2,270,t,32.28,33.66,(90,255,130),BK)
        return fin(f,c,v,t,.6*S(t,28.2,29.4),ROT(t,[(28.1,6),(31.2,-3),(33.8,4)]))
    if t<46.7:
        for n in('Idaho','Montana','Wyoming'):edge(c,v,n,WH,4,.6,False)
        edge(c,v,'park',WH,7,1);dim(c,v,'p_Idaho',.34)
        put(c,'SO...',120,W/2,240,t,42.5,44.15,WH,BK);put(c,'WALK FREE?',160,W/2,375,t,43.36,44.15,YE,BK);put(c,'MAYBE',220,W/2,300,t,44.22,45.0,YE,BK);put(c,'NO KNOWN CASES',106,W/2,280,t,45.05,46.62,WH,BK)
        f,c=fin(f,c,v,t,1.5,R1(t));block(f,c,v,t,'p_Idaho',mix(34,62,S(t,44.1,45.6))*pop(t,44.2,.45)+4);return f,c
    if t<51.4:
        for n in('Idaho','Montana','Wyoming'):edge(c,v,n,WH,4,.6,False)
        edge(c,v,'park',WH,7,1);strip(c,v,t,.55);z=S(t,49.98,50.3);fill(c,v,'p_Montana',(255,140,30),.80*z);edge(c,v,'p_Montana',WH,7,z)
        put(c,'MONTANA SIDE',112,W/2,250,t,50.0,51.3,YE,BK)
        return fin(f,c,v,t,.7,ROT(t,[(48.8,5),(51.4,-5)]))
    for n in('Idaho','Montana','Wyoming'):edge(c,v,n,WH,4,.6,False)
    edge(c,v,'park',WH,7,1);dim(c,v,'p_Idaho',.30);put(c,'NEVER RULED ON',108,W/2,270,t,55.75,57.5,YE,BK)
    f,c=fin(f,c,v,t,1.5,R2(t));block(f,c,v,t,'p_Idaho',mix(34,74,S(t,55,57.2)));return f,c
# ---------- painted scenes ----------
P_={n:pic4(n) for n in('empty','forest','desk','capitol','gavel','parch','doors','elk','file')}
class Clip:
    def __init__(s,d):s.d=d;s.n=len(os.listdir(d))-1;s.c={}
    def __call__(s,x):
        i=int(round(clip(x,0,s.n)))
        if i not in s.c:
            if len(s.c)>3:s.c.clear()
            s.c[i]=cv2.cvtColor(cv2.imread('%s/%03d.jpg'%(s.d,i)),cv2.COLOR_BGR2BGRA)
        return s.c[i]
KO=Clip('kl/full');KS=1176/1024
KE=Clip('kl/tail') if os.path.isdir('kl/tail') else None;KG=Clip('kl/gavel') if os.path.isdir('kl/gavel') else None;KF=Clip('kl/forest') if os.path.isdir('kl/forest') else None
def pic(n,cx,cy,z,dx=0,dy=0):v=PV(P_[n],cx,cy,z,dx,dy);f=v.base();return f,ctx(f),v
def clipv(im,cx,cy,z,dx=0,dy=0,ext=330):
    if z<1:                                        # more meadow below, upright and feathered in, so no seam shows
        h=im.shape[0];fz=150;blk=cv2.resize(im[h-330:],None,fx=1.18,fy=(ext+fz)/330,interpolation=cv2.INTER_CUBIC)[:,::-1];o_=(blk.shape[1]-im.shape[1])//2;blk=blk[:,o_:o_+im.shape[1]];a_=(np.linspace(0,1,fz)**1.0)[:,None,None];mid=(im[h-fz:]*(1-a_)+blk[:fz]*a_).astype(np.uint8);im=np.vstack([im[:h-fz],mid,blk[fz:]])
    v=PV(im,KS*cx,KS*cy,z/KS,dx,dy);f=v.base();return f,ctx(f),v
def tailf(x):           # quiet empty chairs, geyser still running: back and forth over the clip's last second
    if KE is None:return KO(118)
    n=KE.n;u=x%(2*n);return KE(u if u<=n else 2*n-u)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def band(c,al=.42):     # pale pictures only: the picture gets darker behind the caption, the caption stays as in Short 01
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.05,.03,.01,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def dust(c,t,n,col=(1,.85,.55),al=.5,seed=5):
    g=np.random.default_rng(seed)
    for i in range(n):
        x=(g.uniform(0,W)+t*g.uniform(-22,22)+30*math.sin(t*.6+i))%W;y=(g.uniform(0,H)-t*g.uniform(8,40))%H;c.set_source_rgba(*col,al*g.uniform(.2,1)*(.5+.5*math.sin(t*1.3+i*2)));c.arc(x,y,g.uniform(1.2,4.2),0,7);c.fill()
SER='/usr/share/fonts/truetype/google-fonts/ofl/playfairdisplay/PlayfairDisplay[wght].ttf'
if not os.path.exists(SER):
    import glob as _g;SER=(_g.glob('/usr/share/fonts/**/*Playfair*',recursive=True)+_g.glob('/usr/share/fonts/**/*Libre*Baskerville*Bold*',recursive=True)+_g.glob('/usr/share/fonts/**/*Serif*Bold*',recursive=True))[0]
_ink={}
def ink(c,s_,q,x,y,u,col=(34,22,14),bold=True,al=1,k=1,rot=0):     # words set in ink on paper, revealed left to right
    if u<=0:return
    K_=(s_,q,col,bold)
    if K_ not in _ink:
        fo=ImageFont.truetype(SER,q)
        try:fo.set_variation_by_axes([800 if bold else 500])
        except Exception:pass
        l,tt,r,b=fo.getbbox(s_);im=Image.new('RGBA',(r-l+20,b-tt+20),(0,0,0,0));ImageDraw.Draw(im).text((10-l,10-tt),s_,font=fo,fill=col+(255,));_ink[K_]=(surf(np.array(im)[...,[2,1,0,3]]),im.width,im.height)
    su,w,h=_ink[K_];c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);c.rectangle(-w/2,-h/2,w*clip(u),h);c.clip();c.set_source_surface(su,-w/2,-h/2);c.get_source().set_filter(C.FILTER_GOOD);c.paint_with_alpha(al);c.restore()
def stamp(c,s_,q,x,y,t,a,rot=-.12,col=(200,26,24)):
    p=R(t,a,a+.14)
    if p<=0:return
    k=1+1.1*(1-p)**2;fo=ImageFont.truetype(BK,q);l,tt,r,b=fo.getbbox(s_);w,h=r-l,b-tt;c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);K_=('st',s_,q)
    if K_ not in _ink:
        im=Image.new('RGBA',(w+120,h+100),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,w+112,h+92),22,outline=col+(255,),width=12);d.text((60-l,50-tt),s_,font=fo,fill=col+(255,));a_=np.array(im);n=cv2.resize(np.random.default_rng(2).integers(0,255,((h+100)//3,(w+120)//3),dtype=np.uint8),(w+120,h+100));a_[...,3]=(a_[...,3]*np.where(n>232,.35,.93)).astype(np.uint8);_ink[K_]=(surf(a_[...,[2,1,0,3]]),w+120,h+100)
    su,sw,sh=_ink[K_];c.set_source_surface(su,-sw/2,-sh/2);c.paint_with_alpha(p);c.restore()
def gavel(t,hit,z0=1.0):
    d=t-hit;sh=18*math.exp(-max(d,0)*9) if d>0 else 0;z=z0+.05*R(t,hit-1,hit)+(.05*math.exp(-d*5) if d>0 else 0)
    if KG is not None:im=KG(GH+d*24);return clipv(im,512,800,z,sh*math.sin(d*70),sh*math.cos(d*61))
    return pic('gavel',512,800,z,sh*math.sin(d*70),sh*math.cos(d*61))
GH=21
def scene(t):
    if t<9.86:
        x=np.interp(t,[0,3.7,4.9,8.75,9.86],[0,104,122,224,262]);k=1-(1-R(t,0,2.3))**3;q=S(t,4.4,8.7);z0=mix(1.72,.850,k)+.10*S(t,1.7,4.6);f,c,v=clipv(KO(x),512+(1-k)*30,mix(mix(690,890,k),812,q),mix(z0,.985,q));shk_=max(0,1-(t-8.72)/.3) if t>8.72 else 0
        if shk_:f=cv2.warpAffine(f,np.float32([[1,0,14*shk_*math.sin(t*80)],[0,1,14*shk_*math.cos(t*71)]]),(W,H),borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;c=ctx(f)
        put(c,'50 SQUARE MILES',104,W/2,205,t,-.3,2.5,WH,BK);put(c,'OF YELLOWSTONE',88,W/2,315,t,1.70,2.5,YE,BK);put(c,'NO TRIAL?',178,W/2,265,t,2.72,4.5,YE,BK)
        T0,T1=5.0,8.72;n=max(1,12-int((t-T0)/(T1-T0)*12)) if t<T1 else 0;put(c,'JURORS',104,W/2,215,t,4.62,9.8,WH,BK)
        if t>4.62:n=min(n,12);z=1+.10*max(0,1-((max(t,T0)-T0)/((T1-T0)/12)%1)*2) if t<T1 else 1+.35*max(0,1-(t-T1)/.28);put(c,str(n),320 if n else 400,W/2,425,t,4.5,9.8,YE if n else RD,BK,sc=z)
        return f,c
    if t<17.72:return map_(t)
    if t<22.66:return map_(t)
    if t<28.18:
        if t<25.5:
            k=R(t,22.66,25.5);f,c,v=pic('parch',512,mix(700,640,k),mix(1.02,1.16,k),6*math.sin(t*.8),0);grade(c,(.12,.05,0),.18);dust(c,t,22,al=.35);band(c);k_=v.k/1.25;ink(c,'The',110,*v(512,470),R(t,22.8,22.95),k=k_);ink(c,'Constitution',158,*v(512,620),R(t,22.96,23.6),k=k_);put(c,'YOUR JURY',150,W/2,300,t,24.08,25.45,YE,BK);return f,c
        v=View(300,-40+30*(t-25.5),1900-60*(t-25.5));f=base(v);f=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),4),(W,H));f[...,3]=255;c=ctx(f);grade(c,(.01,.03,.08),.55)
        for s1,s2,col,y,a in(('SAME','STATE',ID,560,25.6),('SAME','DISTRICT',(84,146,255),960,26.4)):
            p=pop(t,a,.28)
            if p>0:
                c.save();c.translate(W/2,y);c.scale(p,p);c.set_source_rgba(0,0,0,.45);rr(c,-452,-158,904,332,44);c.fill();c.set_source_rgb(*[q/255 for q in col]);rr(c,-460,-170,920,332,44);c.fill();c.restore();put(c,s1,84,W/2,y-92,t,a,28.3,WH,BK);put(c,s2,170 if s2=='STATE' else 158,W/2,y+42,t,a,28.3,WH,BK)
        return f,c
    if t<33.66:return map_(t)
    if t<34.8:
        k=R(t,33.66,34.8);f,c,v=clipv(KF((t-33.66)*24),512,768,1.02+.05*k) if KF else pic('forest',512,mix(760,800,k),mix(1.02,1.22,k));put(c,'POPULATION',108,W/2,235,t,33.84,34.75,WH,BK);put(c,'0',330,W/2,440,t,34.13,34.75,RD,BK);return f,c
    if t<39.15:
        k=S(t,34.8,37.3);z=S(t,37.35,38.15);f,c,v=pic('desk',512,mix(mix(740,720,k),700,z),mix(mix(1.16,1.26,k),1.36,z));band(c,.40);dust(c,t,18,al=.4);k_=v.k/1.25;X=lambda y:v(512,y);a1=1-R(t,37.4,37.75)
        ink(c,'Georgetown Law Journal',54,*X(448),1,k=k_)
        if a1>0:                                       # the park drawn in ink on the page, then the red pen finds the gap
            r=G_['park'][0];s_=.215;mx=lambda p:v(512+(p[0]-430)*s_*1.0,680+(p[1]+290)*s_*1.0);u=RP.cut(clip(.15+R(t,34.8,35.9)));c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.13,.09,.05,.9*a1);c.set_line_width(6*k_);c.move_to(*mx(u[0]));[c.line_to(*mx(p)) for p in u[1:]];c.stroke();h=R(t,35.7,36.1)
            c.move_to(*mx(G_['p_Idaho'][0][0]));[c.line_to(*mx(p)) for p in G_['p_Idaho'][0][1:]];c.close_path();c.set_source_rgba(.78,.10,.08,.85*h*a1);c.fill()
            e=S(t,36.55,37.1)
            if e>0:x,y=mx((SX,-10));c.save();c.translate(x,y);c.rotate(-.05);c.scale(62*k_,122*k_);c.arc(0,0,1,-1.9,-1.9+6.5*e);c.restore();c.set_source_rgba(.85,.07,.05,a1);c.set_line_width(13*k_);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        b1=R(t,37.6,37.9);hl=S(t,38.45,39.0)
        if hl>0:
            for y,x0,x1,q0 in((655,222,802,0),(805,300,724,.5)):
                w_=clip(hl*2-q0*2);a=v(x0,y+6)
                if w_>0:c.set_source_rgba(1,.82,.10,.62);c.rectangle(a[0],a[1]-66*k_,(x1-x0)*v.k*w_,132*k_);c.fill()
        ink(c,'THE',88,*X(530),1,k=k_,al=b1);ink(c,'PERFECT',156,*X(655),1,col=(150,20,18),k=k_,al=b1);ink(c,'CRIME',156,*X(805),1,col=(150,20,18),k=k_,al=b1)
        put(c,'2005',200,W/2,270,t,35.0,36.4,YE,BK);put(c,'HE SPOTTED IT',112,W/2,250,t,36.78,37.5,WH,BK);return f,c
    if t<42.42:
        k=S(t,39.15,42.4);f,c,v=pic('capitol',512,mix(840,700,k),mix(1.02,1.24,k));rain(c,t);put(c,'"CLOSE THE GAP"',100,W/2,250,t,40.1,41.55,WH,BK);put(c,'NEVER DID',170,W/2,275,t,41.7,42.4,RD,BK);return f,c
    if t<44.16:
        k=S(t,42.42,44.2);f,c,v=pic('doors',512,mix(760,690,k),mix(1.02,1.42,k));dust(c,t,46,al=.7);f[:]=cv2.multiply(f,(.50,.76,.93,1));band(c,.36);put(c,'WALK FREE?',160,W/2,265,t,43.3,44.12,YE,BK);return f,c
    if t<46.62:return map_(t)
    if t<48.62:f,c,v=gavel(t,47.47);dust(c,t,26);put(c,'THROWN OUT',132,W/2,255,t,47.5,48.8,RD,BK);return f,c
    if t<49.98:
        k=S(t,48.62,50.0);f,c,v=pic('elk',512,mix(800,760,k),mix(1.04,1.26,k));dust(c,t,70,col=(1,1,1),al=.8,seed=9);put(c,'POACHING CASE',112,W/2,250,t,49.2,49.95,WH,BK);return f,c
    if t<51.3:return map_(t)
    if t<54.98:
        k=S(t,51.3,54.9);d=t-53.92;sh=16*math.exp(-d*9) if d>0 else 0;f,c,v=pic('file',512,mix(740,700,k),mix(1.02,1.20,k),sh*math.sin(d*80),sh*math.cos(d*67));band(c);put(c,'OTHER CHARGES',118,W/2,255,t,52.72,54.9,WH,BK);stamp(c,'CONSPIRACY',118,*v(512,700),t,53.90,rot=-.14);return f,c
    if t<57.5:return map_(t)
    k=S(t,57.5,61.0);f,c,v=clipv(tailf((t-57.5)*26+20),512,mix(850,905,k),mix(.995,.846,k));put(c,'STILL EMPTY',150,W/2,250,t,59.82,61.3,YE,BK);return f,c
def rain(c,t):
    g=np.random.default_rng(1);c.set_line_width(1.8);c.set_source_rgba(.8,.88,1,.22)
    for i in range(140):x=g.uniform(-80,W+80);y=(g.uniform(0,H)+t*1800*g.uniform(.8,1.2))%(H+100)-50;c.move_to(x,y);c.line_to(x-5,y+46)
    c.stroke()
# ---------- subtitles ----------
J=json.load(open('w.json'));WD=J['words']
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short08-yellowstone-no-jury-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('fifty-square-mile','50 square mile').replace('eighteen seventy-two','1872').replace('two thousand five','2005').split()
assert len(TK)==len(WD),(len(TK),len(WD),[ (a,b[0]) for a,b in zip(TK,WD) if re.sub(r'\W','',a).lower()!=re.sub(r'\W','',b[0]).lower()][:5])
ST=[(k,WD[i][1]) for i,k in enumerate(TK)]
CAP=[];cur=[]
for j,(k,s) in enumerate(ST):
    cur.append((k,s));nx=ST[j+1] if j+1<len(ST) else None
    if not nx or k[-1] in '.?!:' or (k[-1]==',' and (len(cur)>=2)) or len(' '.join(a for a,_ in cur))+1+len(nx[0])>21 or len(cur)>=4:
        e=nx[1] if nx else 60.62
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
CUT=[9.86,17.72,22.66,25.5,28.18,33.66,34.8,39.15,42.42,44.16,46.62,48.62,49.98,51.3,54.98,57.5]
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
