import cv2,numpy as np,cairocffi as C,json,math,re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,DUR=1080,1920,30,60.5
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
SP={'warship':rd('warship'),'cargo':rd('cargo'),'car':rd('car')};SP['carB']=tint(SP['car'],.75,105);SP['carW']=tint(SP['car'],.08,0,1.25);SP['front']=rd('front')
SZ={k:v.shape[1::-1] for k,v in SP.items()};MS={k:surf(shadowed(v,40,.55,22,14)) for k,v in SP.items() if k in('warship','cargo')};SP={k:surf(v) for k,v in SP.items()}
def spr(c,s,w0,h0,x,y,w,al=1,flip=False,rot=0,anchor='b'):
    k=w/w0;c.save();c.translate(x,y);c.rotate(rot);c.scale(-k if flip else k,k);c.set_source_surface(s,-w0/2,-h0 if anchor=='b' else -h0/2);c.get_source().set_filter(C.FILTER_GOOD);c.paint_with_alpha(al);c.restore()
def car(c,n,x,y,w,al=1,flip=False,beam=True):
    if beam:
        d=-1 if flip else 1;x0=x+d*w*.46;y0=y-w*.17;g=C.LinearGradient(x0,y0,x0+d*w*1.1,y0);g.add_color_stop_rgba(0,1,.93,.6,.5*al);g.add_color_stop_rgba(1,1,.93,.6,0);c.set_source(g);c.move_to(x0,y0-w*.02);c.line_to(x0+d*w*1.1,y0-w*.10);c.line_to(x0+d*w*1.1,y+w*.02);c.line_to(x0,y0+w*.04);c.close_path();c.fill()
    spr(c,SP[n],*SZ[n],x,y,w,al,flip)
_t={}
def text(s,px,col=WH,font=XB):                 # Short 01 look: clean letters, soft shadow, no outline
    font=XB if font==BK else font;k=(s,px,col,font)
    if k not in _t:
        f=ImageFont.truetype(font,px);l,t,r,b=f.getbbox(s);p=max(36,px//3);im=Image.new('RGBA',(r-l+2*p,b-t+2*p),(0,0,0,0));sh=Image.new('L',im.size,0);ImageDraw.Draw(sh).text((p-l,p-t+max(2,px//22)),s,font=f,fill=255)
        ImageDraw.Draw(im).text((p-l,p-t),s,font=f,fill=col+(255,));a=np.array(im).astype(np.float32);sa=np.minimum(255,cv2.GaussianBlur(np.array(sh),(0,0),max(3,px/10)).astype(np.float32)*1.25);ta=a[...,3];tot=ta+sa*(1-ta/255);o=np.dstack([a[...,2],a[...,1],a[...,0]])*(ta/np.maximum(tot,1))[...,None];_t[k]=(surf(np.dstack([o,tot])),im.size[0],im.size[1],p)
    return _t[k][:3]
QT=[]
def put(c,*a,**k):QT.append((a,k))
def put_(c,s,px,x,y,t,a,b,col=WH,font=XB,wipe=False,rot=0,sc=1,out=.18):
    if not a<t<b:return
    su,w,h=text(s,px,col,font);k=(.72+.28*pop(t,a,.17))*sc;al=(1-R(t,b-out,b))*R(t,a-.01,a+.06);c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k)
    u=R(t,a,a+.22) if wipe else 1
    if u<1:c.rectangle(-w/2,-h/2,w*u,h);c.clip()
    c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(al);c.restore()
# ---------- map ----------
def pyr(f,n):
    L=[cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2BGRA)]
    for _ in range(n):L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
LC=pyr('C2.png',2)
def pa():
    a=cv2.imread('A2.png');h,w=a.shape[:2];fx=np.minimum(np.arange(w),np.arange(w)[::-1])/190;fy=np.minimum(np.arange(h),np.arange(h)[::-1])/190;m=(np.clip(np.minimum(fx[None],fy[:,None]),0,1)*255);m=(m/255)**2*(3-2*m/255)*255;L=[np.dstack([(a*(m/255)[...,None]),m]).astype(np.uint8)]
    for _ in range(3):L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
LA=pa();CY=H*.46
class View:
    def __init__(s,cx,cy,sp):s.cx,s.cy,s.sp=cx,cy,sp;s.k=W/sp
    def __call__(s,x,y):return (x-s.cx)*s.k+W/2,(y-s.cy)*s.k+CY
    def base(s):
        k=s.k;kx,ky=k*4.4924,k*5.5342;i=int(clip(math.floor(math.log2(max(1,1/ky))),0,2));p=2**i;x0,y0=s(-1800,-8355)
        o=cv2.warpAffine(LC[i],np.float32([[kx*p,0,x0],[0,ky*p,y0]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        i=int(clip(math.floor(math.log2(max(1,1/k))),0,3));p=2**i;x0,y0=s(0,0);x1,y1=x0+3000*k,y0+3072*k
        if x1>0 and x0<W and y1>0 and y0<H:
            a=cv2.warpAffine(LA[i],np.float32([[k*p,0,x0],[0,k*p,y0]]),(W,H),flags=cv2.INTER_CUBIC if k>1.2 else cv2.INTER_LINEAR);m=a[...,3]
            if m.min()==255:o=a.copy()
            else:o=cv2.add(cv2.multiply(o,cv2.cvtColor(255-m,cv2.COLOR_GRAY2BGRA),scale=1/255),a)
        o[...,3]=255;return o
def track(K):
    T=np.array([k[0] for k in K]);P=np.array([[k[1],k[2],math.log(k[3])] for k in K]);n=len(K);M=np.zeros_like(P)
    for i in range(1,n-1):
        a=(P[i]-P[i-1])/(T[i]-T[i-1]);b=(P[i+1]-P[i])/(T[i+1]-T[i]);M[i]=np.where(a*b>0,2*a*b/np.where(a+b==0,1,a+b),0)
    M[0]=(P[1]-P[0])/(T[1]-T[0])*.6;M[-1]=(P[-1]-P[-2])/(T[-1]-T[-2])*.6
    def f(t):
        i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];u=(t-T[i])/h;p=(2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*M[i]+(3*u*u-2*u**3)*P[i+1]+(u**3-u*u)*h*M[i+1];return View(p[0],p[1],math.exp(p[2]))
    return f
q=lambda L:[(x/1.9+1660,y/1.9+1380) for x,y in L]
RS=q([(100,1312),(130,1190),(165,1060),(190,975)]);RM=q([(228,885),(262,770),(300,640),(332,555),(355,518),(402,480)]);RN=q([(475,414),(560,335),(660,245),(780,155),(945,88)]);ALL=RS+RM+RN
G1,G2=(1770,1869.5),(1891,1615);ISL=q([(191,985),(231,868),(389,491),(487,404)])
NAVY=[(1108,1935),(1130,1862),(1182,1806),(1300,1796),(1500,1838),(1770,1869),(2000,1885),(2300,1950),(2800,2060)]
pc=lambda L:[(a/.38*4.4924-1800,b/.38*5.5342-8355) for a,b in L]
BALT=[(2700,1900),(2250,1740),(1891,1615)]+pc([(303,640),(302,590),(292,540),(285,470),(258,420),(240,378),(222,330),(218,280),(228,230),(238,192),(234,165),(215,142),(196,124)])
def smooth(P,n=24):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        for u in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*Q[i])+(-Q[i-1]+Q[i+1])*u+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*u*u+(-Q[i-1]+3*Q[i]-3*Q[i+1]+Q[i+2])*u**3))
    return np.vstack([o,P[-1]])
class Path:
    def __init__(s,P,sm=True):s.P=smooth(P) if sm else np.array(P,float);s.L=np.r_[0,np.cumsum(np.hypot(*np.diff(s.P,axis=0).T))]
    def at(s,u):d=clip(u)*s.L[-1];return np.interp(d,s.L,s.P[:,0]),np.interp(d,s.L,s.P[:,1])
    def cut(s,a,b):
        a,b=a*s.L[-1],b*s.L[-1];m=(s.L>a)&(s.L<b);return np.vstack([s.at(a/s.L[-1]),s.P[m],s.at(b/s.L[-1])])
pS,pM,pN,pNavy,pBalt,pAll=Path(RS),Path(RM),Path(RN),Path(NAVY),Path(BALT),Path(ALL,False)
def line(c,P,col,w,al=1,case=True,dash=None,off=0,tr=None):
    P=[tr(*p) for p in P] if tr else P
    if len(P)<2:return
    c.set_line_cap(C.LINE_CAP_ROUND if not dash else C.LINE_CAP_BUTT);c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc,aa in(((w+7,(8,18,34),.62*al),) if case else ())+((w,col,al),):
        c.set_dash(dash or [],off);c.set_line_width(ww);c.set_source_rgba(*[v/255 for v in cc],aa);c.move_to(*P[0])
        for p in P[1:]:c.line_to(*p)
        c.stroke()
    c.set_dash([])
def route(c,v,u=1,w=7,al=1,t=0,under=True,uc=YE):
    segs=[(pS,0,.20),([RS[-1],RM[0]],.20,.29),(pM,.29,.56),([RM[-1],RN[0]],.56,.64),(pN,.64,1)]
    for p,a,b in segs:
        k=clip((u-a)/(b-a))
        if k<=0:continue
        if isinstance(p,Path):line(c,p.cut(0,k),WH,w,al,tr=v)
        elif under:line(c,[p[0],(mix(p[0][0],p[1][0],k),mix(p[0][1],p[1][1],k))],uc,w*.9,al,dash=[13,9],off=-t*26,tr=v)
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
MT={}
def mship(c,v,n,x,y,w,al=1,flip=False,t=0,hd=None,wake=1):
    if al<=.01 or w<4:return
    X,Y=v(x,y);nm={'warship':'warT','cargo':'carT'}[n]
    if nm not in MT:MT[nm]=surf(shadowed(rd(nm),40,.6,24,12))
    w0,h0=SZ[nm];h=math.pi if (hd is None and flip) else (hd or 0);k=w/w0;c.save();c.translate(X,Y);c.rotate(h+math.sin(t*1.7)*.012)
    if wake:
        for sg in(-1,1):
            g=C.LinearGradient(w*.42,0,-w*1.5,0);g.add_color_stop_rgba(0,1,1,1,.75*al);g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.set_line_width(max(2.5,w*.018));c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(w*.44,0);c.curve_to(w*.2,sg*w*.10,-w*.4,sg*w*.17,-w*1.45,sg*w*.36);c.stroke()
        g=C.LinearGradient(-w*.45,0,-w*1.3,0);g.add_color_stop_rgba(0,1,1,1,.55*al);g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.move_to(-w*.44,-w*.05);c.line_to(-w*1.3,-w*.10);c.line_to(-w*1.3,w*.10);c.line_to(-w*.44,w*.05);c.close_path();c.fill()
    c.scale(k,k);c.set_source_surface(MT[nm],-w0/2-40,-h0/2-40);c.paint_with_alpha(al);c.restore()
def head(p,u,v):
    a=v(*p.at(max(0,u-.01)));b=v(*p.at(min(1,u+.01)));return math.atan2(b[1]-a[1],b[0]-a[0])
TM=[np.eye(3)]
def tilt(f,c,p,rot=0):
    """lean the map back and turn it, with just enough zoom that no edge shows"""
    c._s.flush();q=.40*W*p;M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32([[0,0],[W,0],[W+q,H*(1+.02*p)],[-q,H*(1+.02*p)]]));a=math.radians(abs(rot));z=math.cos(a)+math.sin(a)*1.13*max(1,H*.54/(W/2)*.9)
    R3=np.vstack([cv2.getRotationMatrix2D((W/2,CY),rot,z),[0,0,1]]);M=M@R3;TM[0]=M;f=cv2.warpPerspective(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;return f,ctx(f)
ROT=lambda t,K:float(np.interp(t,[k[0] for k in K],[k[1] for k in K])) if t<=K[0][0] or t>=K[-1][0] else next(mix(a[1],b[1],.5*R(t,a[0],b[0])+.5*E(R(t,a[0],b[0]))) for a,b in zip(K,K[1:]) if a[0]<=t<=b[0])
def tm(x,y):q=TM[0]@np.array([x,y,1.]);return q[0]/q[2],q[1]/q[2]
# ---------- painted pictures ----------
def pic4(n):return cv2.cvtColor(cv2.imread(n+'.png'),cv2.COLOR_BGR2BGRA)
PT,PI,PW,PX=pic4('tunnel'),pic4('island_clean'),pic4('wreck'),pic4('section');PO,PU,PP=pic4('old'),pic4('top'),pic4('pov');PC=pic4('chase')
import live
LW=live.Live(PW,live.water([[(0,190),(110,235),(275,235),(300,240),(150,300),(0,370)],[(870,240),(1024,170),(1024,350),(890,300)],[(345,190),(395,190),(400,240),(345,240)],[(392,215),(450,215),(455,305),(392,305)],[(428,270),(515,270),(520,405),(428,405)],[(470,345),(625,345),(628,560),(560,635),(480,580)],[(0,630),(180,630),(350,690),(620,670),(840,630),(1024,630),(1024,775),(0,775)]],215),215,-10,58,1.4,6)
LO=live.Live(PO,live.water([[(245,470),(500,640),(630,700),(640,810),(1024,1130),(1024,1536),(780,1500),(690,1240),(560,1100),(500,720),(430,690)],[(0,540),(210,540),(250,880),(200,980),(0,980)],[(130,900),(420,690),(480,690),(490,1060),(700,1100),(740,1200),(560,1250),(0,1230),(20,1100),(140,1050)]],480),480,14,20,1.7,3)
LI=live.Live(PI,live.water([[(530,190),(800,60),(840,70),(790,200),(700,215),(530,210)],[(60,1080),(200,900),(430,770),(700,770),(840,830),(830,900),(740,1080),(620,1150),(470,1150),(240,1536),(0,1536),(0,1330)]],70),70,30,14,1.6,3.5)
LCH=live.Live(PC,live.water([[(0,850),(90,720),(250,640),(420,620),(700,640),(950,740),(1024,800),(1024,870),(700,900),(1024,1080),(1024,1536),(0,1536),(0,1130),(330,900),(0,860)],[(300,460),(740,460),(740,585),(300,585)]],580),580,16,10,1.6,3)
HK=live.Hook(pic4('hook'),cv2.imread('hookm.png',0))
class PV:
    def __init__(s,im,cx,cy,z,dx=0,dy=0):
        k=s.k=1.25*z;h,w=im.shape[:2];s.cx=clip(cx,W/2/k,w-W/2/k);s.cy=clip(cy,H/2/k,h-H/2/k);s.dx,s.dy=dx,dy;s.im=im
    def __call__(s,x,y):return (x-s.cx)*s.k+W/2+s.dx,(y-s.cy)*s.k+H/2+s.dy
    def base(s):
        o=cv2.warpAffine(s.im,np.float32([[s.k,0,W/2-s.cx*s.k+s.dx],[0,s.k,H/2-s.cy*s.k+s.dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o[...,3]=255;return o
def strip(im,y0,y1,f=9):
    a=im[y0:y1].copy();h=y1-y0;m=np.clip(np.arange(h)/f,0,1)*255;a[...,3]=m[:,None].astype(np.uint8);return surf(a)
ROCK=surf(cv2.cvtColor(cv2.imread('rock.png'),cv2.COLOR_BGR2BGRA));WAVE=strip(PT,574,604);SAND=strip(PX,1262,3120,14)
def blobs(c,t,n,col,al,y0,y1,sp,r0,seed=3):
    g=np.random.default_rng(seed)
    for i in range(n):
        x=(g.uniform(0,1)*1500+t*sp*g.uniform(.5,1.4))%1500-210;y=g.uniform(y0,y1)+math.sin(t*.8+i)*14;r=r0*g.uniform(.6,1.5);G=C.RadialGradient(x,y,0,x,y,r);G.add_color_stop_rgba(0,*col,al*g.uniform(.4,1));G.add_color_stop_rgba(1,*col,0);c.set_source(G);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
def tunnel(t,c_,ships,cars,cx,cy,z):
    v=PV(PT,cx,cy,z);f=v.base();c=ctx(f);k=v.k
    for n,x,w in ships:
        X,Y=v(x,588+math.sin(t*2.2)*1.6);spr(c,SP[n],*SZ[n],X,Y,w*k)
        for i in range(7):                       # bow wave and wake
            u=(t*1.3+i/7)%1;bx,by=v(x+w*(.40-u*.92),589+math.sin(i*2.1+t*5)*1.8);c.set_source_rgba(1,1,1,.5*(1-u));c.save();c.translate(bx,by);c.scale(1,.22);c.arc(0,0,(12+20*u)*k*.8,0,7);c.restore();c.fill()
    if ships:
        x,y=v(0,574);c.save();c.translate(x+math.sin(t*1.5)*4,y+math.sin(t*2.4)*2);c.scale(k*1.02,k);c.set_source_surface(WAVE,-10,0);c.paint_with_alpha(.96);c.restore()
    shafts(c,v,40,984,604,990,t);caust(c,v,0,1024,1004,1058,t)
    for i in range(14):                          # bubbles
        g=(i*.618)%1;u=(t*(.10+.06*g)+g)%1;x,y=v(60+904*((i*.377)%1)+8*math.sin(t*2+i),975-u*360);c.set_source_rgba(.85,1,1,.30*math.sin(math.pi*u));c.arc(x,y,(1.5+3*g)*k,0,7);c.fill()
    for n,x,w,fl in sorted(cars,key=lambda q:-q[3]):
        X,Y=v(x,1262 if fl else 1287);car(c,n,X,Y,w*k,1,fl)
    return f,c,v
CARP=np.array([(100,1330,60),(247,1212,46),(393,1062,33),(519,948,21),(552,900,15)],float)
def island(t,cx,cy,z,ph=0,speed=.33,n=4,**k):
    v=PV(LI(t),cx,cy,z,**k);f=v.base();c=ctx(f)
    for i in range(n):
        u=((t*speed+i/n+ph)%1)**.8;d=u*4;j=min(3,int(d));x,y,w=CARP[j]+(CARP[j+1]-CARP[j])*(d-j);al=min(1,(1-u)*9)*min(1,u*12);X,Y=v(x,y);nm=('rW','rK')[i%2];w0,h0=SZ[nm];spr(c,SP[nm],w0,h0,X,Y,w*v.k*1.08,al)
    return f,c,v
def grade(c,col,al,op=None):
    c.save();c.set_source_rgba(*col,al)
    if op is not None:c.set_operator(op)
    c.paint();c.restore()
VG=np.zeros((H,W,4),np.uint8);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG[...,3]=np.clip(np.clip(.34*(((xx-W/2)/(W*.62))**2+((yy-H*.46)/(H*.60))**2)-.20,0,.34)*255,0,255);VG=surf(VG)
TOPG=C.LinearGradient(0,0,0,560);TOPG.add_color_stop_rgba(0,.01,.04,.09,.42);TOPG.add_color_stop_rgba(1,.01,.04,.09,0)
def ctx(f):
    s=C.ImageSurface.create_for_data(memoryview(f.reshape(-1)),C.FORMAT_RGB24,W,H);c=C.Context(s);c._s=s;return c
for nm in('rW','rK','warT','carT'):
    im=rd(nm);SZ[nm]=im.shape[1::-1];SP[nm]=surf(im)
# ---------- scenes ----------
M1=track([(6.0,1812,1745,640),(8.35,1850,1735,740),(9.75,1540,560,3700),(10.5,1590,800,3300),(12.1,1890,1745,1020),(14.3,1880,1738,900),(15.95,1120,1905,720),(19.0,1145,1895,640),(21.5,1700,1862,900),(22.7,1775,1868,470),(24.5,1772,1868,400)])
M2=track([(28.8,1772,1868,400),(32.0,1772,1868,440),(33.7,1770,1866,520)])
M3=track([(38.9,1840,1760,900),(39.7,1850,1700,1000),(41.8,1080,-3050,5600),(42.5,1060,-3120,5450),(43.5,1838,1660,800),(45.7,1832,1655,740),(49.2,1828,1650,670),(51.9,1828,1650,640)])
M4=track([(53.4,1900,1770,720),(55.6,1930,1755,1120)])
M64=track([(51.8,1930,1780,860),(53.5,1900,1770,740)])
LB=[]
def m1(t):
    LB.clear();v=M1(t);f=v.base();c=ctx(f)
    if t<8.9:
        route(c,v,S(t,5.95,6.7) if t<6.7 else 1,8,1-R(t,8.6,8.9),t);ring(c,*v(*G1),t,6.1,8.9,n='1',r=60);ring(c,*v(*G2),t,7.56,8.9,n='2',r=60)
        u=R(t,6.0,8.6);x,y=v(*pAll.at(.12+.62*E(u)));c.set_source_rgba(1,.25,.18,1);c.arc(x,y,13,0,7);c.fill();c.set_source_rgba(1,1,1,1);c.set_line_width(4);c.arc(x,y,13,0,7);c.stroke()
    if 9.0<t<15.5:
        u_=S(t,11.25,12.6) if t>11 else 0;route(c,v,u_,10,1-R(t,15.0,15.5),t)
        if 0<u_<1:
            x,y=v(*pAll.at(u_));G=C.RadialGradient(x,y,0,x,y,70);G.add_color_stop_rgba(0,1,.95,.5,.95);G.add_color_stop_rgba(1,1,.85,.2,0);c.set_source(G);c.arc(x,y,70,0,7);c.fill()
        x,y=v(*G1);ring(c,x,y,t,13.55,15.1,r=52);x,y=v(*G2);ring(c,x,y,t,13.8,15.1,r=52)
    put(c,'%.1f MILES'%(17.6*S(t,11.93,12.45)),150,W/2,320,t,11.93,13.62,WH,BK);put(c,'WHY TWICE?',128,W/2,320,t,13.62,15.05,YE,BK)
    if 9.0<t<11.6:
        x,y=v(1870,1745);ring(c,x,y,t,9.25,11.6,r=34)
        LB.append(('CHESAPEAKE BAY',56,v(1870,1745),(0,-120),9.35,11.9,WH))
    if t>19.1:
        u=S(t,19.18,21.65);line(c,pNavy.cut(0,max(u,.004)),YE,10,1-R(t,22.7,23.1),tr=v)
    if t>19.0:route(c,v,1,8,R(t,19.0,19.4),t)
    if 15.6<t<19.4:
        x,y=v(1105,1938);ring(c,x,y,t,15.75,19.3,r=56);LB.append(('NAVY BASE',84,(x,y),(0,-110),15.89,19.3,YE))
        for i,(sx,sy,ro) in enumerate(((985,1888,3.05),(970,1930,3.2),(990,1974,3.1))):mship(c,v,'warship',sx-46*S(t,17.4+i*.12,19.3),sy,(104+6*i)*pop(t,17.42+i*.13),R(t,17.42+i*.13,17.5+i*.13)*(1-R(t,19.0,19.25)),t=t+i,hd=ro,wake=0)
    if 19.15<t<22.6:
        u=S(t,19.18,21.65);x,y=pNavy.at(u);mship(c,v,'warship',x,y,135,min(R(t,19.15,19.35),1-R(t,22.3,22.6)),t=t,hd=head(pNavy,u,v))
    if t>22.0:
        fl=.5+.5*math.sin(t*16);k=S(t,23.63,24.1);p,r=RS[-1],RM[0]
        put(c,'ONE FEAR',104,W/2,300,t,22.72,24.6,YE,BK)
        if k>0:line(c,[p,(mix(p[0],r[0],k),mix(p[1],r[1],k))],(255,int(255-190*fl*R(t,24.0,24.2)),int(255-200*fl*R(t,24.0,24.2))),12,tr=v)
    f,c=tilt(f,c,.55*S(t,6,7)*(1-S(t,8.4,9.1))+1.0*S(t,8.9,10.2)*(1-S(t,14.3,15.6))+.5*S(t,15.2,16.2)*(1-S(t,18.6,19.4))+1.0*S(t,19,20.2)*(1-S(t,21.8,23))+.6*S(t,22.3,23.4),ROT(t,[(6,-5),(8.5,3),(9.2,8),(11.2,-2),(14.4,-9),(16,5),(19,9),(21.8,-3),(24.42,-9)]))
    for s_,px,(x,y),(dx,dy),a,b,col in LB:x,y=tm(x,y);put(c,s_,px,clip(x+dx,300,780),y+dy,t,a,b,col,BK)
    return f,c
def m2(t):
    v=M2(t);f=v.base();c=ctx(f);route(c,v,1,11,1,t,under=False);p,r=RS[-1],RM[0];line(c,[RM[-1],RN[0]],YE,10,.95,dash=[15,10],off=-t*26,tr=v);al=1-R(t,31.9,32.2)
    if al>0:
        pu=.6+.4*math.sin(t*9);X,Y=v(*G1);G=C.RadialGradient(X,Y,0,X,Y,150);G.add_color_stop_rgba(0,1,.2,.15,.55*pu*al);G.add_color_stop_rgba(1,1,.2,.15,0);c.set_source(G);c.arc(X,Y,150,0,7);c.fill()
        line(c,[p,r],(255,70,60),11,al,dash=[15,9],tr=v)
        s=pop(t,29.52,.22)*al;L_=46*s
        if s>.02:
            for w,cl in((34,(.05,.02,.05,.7)),(20,(1,.27,.23,1))):
                c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w*max(s,.05));c.set_source_rgba(*cl[:3],cl[3]*al)
                for sg in(-1,1):c.move_to(X-L_,Y-sg*L_);c.line_to(X+L_,Y+sg*L_);c.stroke()
    if t>32.45:
        g=R(t,32.51,32.7);X,Y=v(*G1);G=C.RadialGradient(X,Y,0,X,Y,330);G.add_color_stop_rgba(0,.4,1,1,.55*g*(.75+.25*math.sin(t*7)));G.add_color_stop_rgba(1,.4,1,1,0);c.set_source(G);c.paint()
        line(c,[p,r],YE,10,g,dash=[17,11],off=-t*30,tr=v)
        put(c,'A GAP',190,W/2,330,t,32.51,33.62,YE,BK)
        mship(c,v,'warship',mix(1690,1850,R(t,32.4,33.7)),1871,190,R(t,32.51,32.6),t=t)
    return tilt(f,c,.55,ROT(t,[(28.9,7),(33.44,-4)]))
def m3(t):
    v=M3(t);f=v.base();c=ctx(f)
    if t<43.02:
        u=S(t,39.3,42.0);al=1-R(t,42.75,43.0);line(c,pBalt.cut(0,max(u,.004)),OR,11,al*R(t,39.1,39.3),tr=v);route(c,v,1,6,al,t)
        x,y=pBalt.at(u*.95);mship(c,v,'cargo',x,y,150,min(R(t,39.2,39.4),al),t=t,hd=head(pBalt,u*.95,v))
        x,y=v(*BALT[-1]);ring(c,x,y,t,41.7,42.95,OR,40);BL=(x,y)
        P3=.9*S(t,39,40.2)*(1-S(t,42.4,43));f,c=tilt(f,c,P3,ROT(t,[(38.95,-6),(41.8,6),(43.02,9)]));x,y=tm(*BL);put(c,'BALTIMORE',92,clip(x+230,330,760),max(330,y+100),t,41.84,42.9,WH,BK)
    if t>42.7:
        o=R(t,42.75,43.0)*(1-R(t,49.2,49.5)*.0);u=1;route(c,v,1,9,o,t)
        ring(c,*v(*G1),t,43.36,46.1,n='1',r=62);ring(c,*v(*G2),t,44.96,46.1,n='2',r=62);put(c,'TWICE',180,W/2,235,t,45.28,46.12,YE,BK)
    if 46.2<t:
        for i,(x,y) in enumerate(ISL):
            a=46.48+i*.2;X,Y=v(x,y);s=pop(t,a)
            if s>0:
                G=C.RadialGradient(X,Y,0,X,Y,95);G.add_color_stop_rgba(0,1,.86,.2,.75*min(1,s));G.add_color_stop_rgba(1,1,.86,.2,0);c.set_source(G);c.arc(X,Y,95,0,7);c.fill();badge(c,str(i+1),X-78 if i<2 else X-60,Y-46,s)
        put(c,'4 MAN-MADE',100,W/2,180,t,46.5,49.05,YE,BK);put(c,'ISLANDS',100,W/2,282,t,46.72,49.05,WH,BK)
    if t>43.02:f,c=tilt(f,c,.9*S(t,43.0,43.8),ROT(t,[(43.02,9),(46.1,1),(49.2,-9)]))
    return f,c
FA=math.radians(-72)
def isl(t):
    k=S(t,49.0,51.9);v=PV(PU,600,930,mix(.90,.84,k));v.k=v.k;f=v.base();c=ctx(f)
    for i in range(4):
        a=(50.40,50.58,50.76,50.94)[i];s=pop(t,a,.26)
        if s>0:
            d=(i-1.5)*286;x,y=v(600+math.cos(FA)*d,1000+math.sin(FA)*d);q=v.k*1.0;u=1-R(t,a,a+.18);c.save();c.translate(x,y);c.rotate(FA);c.scale(q*.70*(s+.5*u),q*.70*(s+.5*u));c.push_group();field(c);c.pop_group_to_source();c.paint_with_alpha(.90*R(t,a,a+.08));c.restore()
    put(c,'EACH ISLAND',70,W/2,175,t,49.35,51.9,WH,XB);put(c,'4 FOOTBALL FIELDS',104,W/2,300,t,50.4,51.9,YE,BK)
    return f,c
def field(c):
    w,h=392,174;c.set_source_rgba(0,0,0,.35);c.rectangle(-w/2+5,-h/2+8,w,h);c.fill();e=w/12
    for i in range(12):
        c.set_source_rgb(*((.16,.50,.20) if i%2 else (.20,.58,.24)) if 0<i<11 else (.12,.27,.55));c.rectangle(-w/2+i*e,-h/2,e+.6,h);c.fill()
    c.set_source_rgba(1,1,1,.95);c.set_line_width(3);c.rectangle(-w/2,-h/2,w,h);c.stroke();c.set_line_width(2)
    for i in range(1,12):c.move_to(-w/2+i*e,-h/2);c.line_to(-w/2+i*e,h/2);c.stroke()
def m4(t):
    v=M4(t);f=v.base();c=ctx(f);grade(c,(.01,.05,.12),.20);route(c,v,1,10,1,t)
    c.set_line_cap(C.LINE_CAP_ROUND)
    for d in(0,1):                                   # traffic as streaks of head and tail lights
        for i in range(15):
            u=((i/15+.011*math.sin(i*7.3)+(t-53)*(.13 if d else -.13))%1);L=.045;pts=[]
            for j in range(7):
                q=clip(u-(L if d else -L)*j/6,0,1);x,y=v(*pAll.at(q));x2,y2=v(*pAll.at(min(1,q+.004)));x1,y1=v(*pAll.at(max(0,q-.004)));a_=math.atan2(y2-y1,x2-x1);o=9 if d else -9;pts.append((x-math.sin(a_)*o,y+math.cos(a_)*o))
            col=(1,.93,.62) if d else (1,.22,.16)
            for j in range(6):
                f_=1-j/6
                for w_,al in((13,.16),(4.5,.95)):c.set_line_width(w_*(.5+.5*f_));c.set_source_rgba(*col,al*f_);c.move_to(*pts[j]);c.line_to(*pts[j+1]);c.stroke()
            G=C.RadialGradient(*pts[0],0,*pts[0],13);G.add_color_stop_rgba(0,1,1,.95,.95);G.add_color_stop_rgba(.3,*col,.6);G.add_color_stop_rgba(1,*col,0);c.set_source(G);c.arc(*pts[0],17,0,7);c.fill()
    mship(c,v,'warship',mix(1640,1950,R(t,53.3,55.7)),1870,120,1,t=t);mship(c,v,'cargo',mix(2130,1700,R(t,53.3,55.7)),mix(1690,1545,R(t,53.3,55.7)),140,1,t=t,hd=math.pi+.33)
    f,c=tilt(f,c,1.1,ROT(t,[(53.45,-8),(55.45,6)]));put(c,'MILLIONS OF CARS',88,W/2,280,t,54.0,55.42,YE,BK);put(c,'EVERY YEAR',72,W/2,376,t,54.9,55.42)
    return f,c
# cross-section
TUBE=Path([(-80,914),(60,914),(190,918),(292,968),(440,1130),(590,1305),(720,1392),(870,1412),(1020,1392),(1150,1305),(1300,1130),(1448,968),(1550,918),(1680,914),(1820,914)])
_x=lambda X:next(u for u in np.linspace(0,1,2001) if TUBE.at(u)[0]>=X)
Q1,Q2,QM=_x(300),_x(1440),_x(870)
XS0,XS1=pic4('xs0'),pic4('xs1');XB_=cv2.imread('xsband.png',0);XI=[]
for n_ in('xsi1','xsi2'):
    a_=cv2.imread(n_+'.png',cv2.IMREAD_UNCHANGED);XI.append((surf(a_),a_.shape[1],a_.shape[0]))
RD_=Path([(-60,478),(0,478),(60,492),(105,525),(165,578),(245,626),(330,664),(430,694),(540,711),(680,717),(850,717),(960,712),(1085,694),(1195,665),(1290,627),(1370,580),(1432,526),(1476,494),(1536,479),(1600,478)])
_r=lambda X:next(u for u in np.linspace(0,1,2001) if RD_.at(u)[0]>=X)
UA,UM,UB=_r(60),_r(768),_r(1500);_yy,_xx=np.mgrid[0:XS0.shape[0],0:1536].astype(np.float32);_wm=(np.clip((_yy-380)/6,0,1)*np.clip((640-_yy)/40,0,1))
def section(t):
    lead=UA*R(t,34.6,35.2)+(UM-UA)*S(t,35.2,36.75)+(UB-UM)*S(t,36.7,38.55);xr=RD_.at(min(lead+.035,1))[0] if t>35.2 else -200
    hx,hy=RD_.at(lead);k=2.35-.35*S(t,33.44,36.2)+.12*S(t,37.6,38.95);q=S(t,34.9,36.6);cx=mix(255,hx+20,q);cy=mix(500,min(618,hy+15),q)
    B=XS0.copy()
    if xr>-100:
        x9=int(clip(xr+70,1,1536));m=(XB_[:,:x9].astype(np.float32)*np.clip((xr-_xx[:,:x9])/60+1,0,1)).astype(np.uint8);m3=cv2.merge([m]*4);B[:,:x9]=cv2.add(cv2.multiply(XS1[:,:x9],m3,scale=1/255),cv2.multiply(B[:,:x9],255-m3,scale=1/255))
    for sd,a,b in((0,34.0,34.6),(1,37.3,37.85)):      # once up, the island is the painting itself
        p=S(t,a,b)
        if p>0:
            sl=np.s_[330:470,0:380] if sd==0 else np.s_[330:470,1156:1536];w_=p*np.clip((380-_xx[330:470,0:380])/50,0,1)*np.clip((470-_yy[330:470,0:380])/8,0,1);w_=w_[:,::-1] if sd else w_;w_=w_*(1-XB_[sl]/255.)
            m3=cv2.merge([(w_*255).astype(np.uint8)]*4);B[sl]=cv2.add(cv2.multiply(XS1[sl],m3,scale=1/255),cv2.multiply(B[sl],255-m3,scale=1/255))
    # the sea breathes
    B=cv2.remap(B,(_xx+_wm*1.6*np.sin(_yy*.09+t*2.6)).astype(np.float32),(_yy+_wm*1.8*np.sin(_xx*.045+t*2.9)*np.clip((470-_yy)/80,.25,1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    v=PV(B,cx,cy,k/1.25);f=v.base();c=ctx(f);c.save();x0,y0=v(0,0);c.translate(x0,y0);c.scale(v.k,v.k)
    # islands heave up out of the sea
    for (im,w,h),x,a,b in((XI[0],0,33.55,34.55),(XI[1],1226,36.95,37.8)):
        p=S(t,a,b)
        if 0<p<1:
            c.save();c.rectangle(x,0,w,mix(452,470,p));c.clip();c.set_source_surface(im,x+(math.sin(t*55)*1.2 if p<1 else 0),(1-p)*115);c.paint();c.restore()
            if p<1:
                g=np.random.default_rng(7)
                for i in range(26):
                    u=(t*1.6+i/26)%1;xx_=(190 if x==0 else 1346)+(g.uniform(-1,1))*125;c.set_source_rgba(1,1,1,.55*(1-u)*math.sin(math.pi*p));c.arc(xx_,386-u*26*g.uniform(.4,1.2),g.uniform(2,6)*(1-.4*u),0,7);c.fill()
    # the lights come on just ahead of the car
    if 35.2<t<38.6:
        x,y=RD_.at(min(1,lead+.03));G=C.RadialGradient(x,y-22,0,x,y-22,75);G.add_color_stop_rgba(0,1,.9,.55,.75);G.add_color_stop_rgba(1,1,.85,.4,0);c.set_source(G);c.arc(x,y-22,75,0,7);c.fill()
    if t>35.5:
        w=270;x=640+95*(t-35.5);y=394+math.sin(t*2.2)*1.3;spr(c,SP['warship'],*SZ['warship'],x,y,w,R(t,35.5,35.9))
        for i in range(8):
            u=(t*1.2+i/8)%1;c.save();c.translate(x+w*(.42-u*.95),y-1+math.sin(i*2.1+t*5));c.scale(1,.2);c.set_source_rgba(1,1,1,.55*(1-u));c.arc(0,0,5+9*u,0,7);c.restore();c.fill()
    for i,n in enumerate(('car','carW','carB')):
        u=lead-.045*i
        if u>.004 and t>35.2 and RD_.at(u)[0]>42:
            x,y=RD_.at(u);x2,y2=RD_.at(u+.006);an=math.atan2(y2-y,x2-x);w=58;c.save();c.translate(x,y);c.rotate(an);g=C.LinearGradient(w*.45,0,w*1.6,0);g.add_color_stop_rgba(0,1,.95,.7,.7);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.move_to(w*.45,-10);c.line_to(w*1.6,-17);c.line_to(w*1.6,3);c.line_to(w*.45,-4);c.close_path();c.fill();z_=w/SZ[n][0];c.scale(z_,z_);c.set_source_surface(SP[n],-SZ[n][0]/2,-SZ[n][1]);c.get_source().set_filter(C.FILTER_GOOD);c.paint();c.restore()
    c.restore();shafts(c,v,mix(330,430,.5),1180,392,560,t,.09)
    put(c,'1 MILE',160,W/2,212,t,36.24,38.0,YE,BK);put(c,'UNDER THE SEABED',60,W/2,322,t,36.5,38.0)
    x,y=v(185,330);put(c,'ISLAND 1',62,clip(x,200,880),y,t,34.45,35.9);x,y=v(1350,330);put(c,'ISLAND 2',62,clip(x,200,880),y,t,38.02,38.92)
    return f,c
def pov(t,t0,t1,z0,z1):
    k=R(t,t0,t1);z=z0*(z1/z0)**(k**1.25);kk=1.25*z;sl=max(0,(1536-max(893,H/2/kk))*kk-H/2-6);v=PV(PP,512+3*math.sin(t*9),893+2*math.sin(t*23),z,dy=-min(120,sl)+1.5*math.sin(t*31)*(sl>10));f=v.base();c=ctx(f);return f,c,k
_gy,_gx=np.mgrid[0:H:8,0:W:8].astype(np.float32)
def swell(f,t):
    ax=3.5*np.sin(_gy/46+t*3.1)+2*np.sin(_gx/90-t*2.2);ay=6*np.sin(_gx/170+t*2.0+_gy/300)+3*np.sin(_gy/60-t*3.4);m=np.clip((_gy-150)/300,0,1);X=cv2.resize(_gx+ax*m,(W,H),interpolation=cv2.INTER_LINEAR);Y=cv2.resize(_gy+ay*m,(W,H),interpolation=cv2.INTER_LINEAR);o=cv2.remap(f,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    f=cv2.LUT(f,WL);fl=max(0,1-abs(t-26.9)/.09)+.7*max(0,1-abs(t-27.12)/.10);o=cv2.convertScaleAbs(o,alpha=1+.55*fl,beta=14*fl) if fl>0 else o;o[...,3]=255;return o
def shafts(c,v,x0,x1,yt,yb,t,al=.10):
    for i in range(7):
        x=mix(x0,x1,(i+.5)/7)+26*math.sin(t*.7+i*1.9);w=(x1-x0)*(.035+.02*math.sin(t*.9+i));a=v(x,yt);b=v(x+(x1-x0)*.05*(i-3),yb);g=C.LinearGradient(0,a[1],0,b[1]);q=al*(.6+.4*math.sin(t*1.6+i*2.3));g.add_color_stop_rgba(0,.85,1,.92,q);g.add_color_stop_rgba(1,.85,1,.92,0);c.set_source(g);k=v.k;c.move_to(a[0]-w*k*.5,a[1]);c.line_to(a[0]+w*k*.5,a[1]);c.line_to(b[0]+w*k*1.5,b[1]);c.line_to(b[0]-w*k*1.5,b[1]);c.close_path();c.fill()
def caust(c,v,x0,x1,y0,y1,t,al=.20):
    c.set_line_width(2.2)
    for i in range(16):
        y=v(0,mix(y0,y1,(i*.618)%1))[1];xa=v(mix(x0,x1,(i*.377+.02*math.sin(t+i))%1),0)[0];c.set_source_rgba(1,.96,.75,al*(.5+.5*math.sin(t*2.3+i*1.7)));c.move_to(xa,y);[c.line_to(xa+j*16,y+3.5*math.sin(j*.9+t*3+i)) for j in range(1,8)];c.stroke()
WL=np.clip(255*((np.arange(256)/255.)**.74)*1.10,0,255).astype(np.uint8)
KN=120;KS=1176/1024
class _K:                                          # Kling clip, blended between its own frames so it stays smooth at any speed
    def __init__(s,d='f2',n=120):s.c={};s.d=d;s.n=n
    def g(s,i):
        if i not in s.c:
            if len(s.c)>4:s.c.clear()
            s.c[i]=cv2.cvtColor(cv2.imread('kl/%s/%%03d.jpg'%s.d%i),cv2.COLOR_BGR2BGRA)
        return s.c[i]
    def __call__(s,x):
        x=clip(x,0,s.n);return s.g(int(round(x)))
KC=_K();KW=_K('f_wreck',297);KI=_K('f_island',177);KD=_K('f_chase',72)
def scene(t):
    if t<3.42:
        k=S(t,1.7,3.42);v=PV(KC(6+t/3.42*107),KS*mix(512,400,k),KS*mix(768,1120,k),mix(1.0,1.42,k)/KS);f=v.base();c=ctx(f)
        put(c,'THIS ROAD',118,W/2,905,t,-.3,2.0,WH,BK);put(c,'IS REAL',150,W/2,1022,t,-.3,2.0,YE,BK)
        return f,c
    if t<6.0:
        k=S(t,3.42,6.05);v=PV(KI((t-3.42)/2.6*177),KS*mix(500,535,k),KS*mix(860,905,k),mix(1.02,1.75,k)/KS);f=v.base();c=ctx(f);put(c,'UNDER THE SEA',104,W/2,300,t,5.0,6.0,YE,BK);return f,c
    if t<24.42:return m1(t)
    if t<28.92:
        d=t-24.42;sh=16*math.exp(-d*4.5);k=.45*R(t,24.42,28.9)+.55*S(t,24.5,27.0);v=PV(KW(d/4.5*297),KS*mix(520,512,k),KS*mix(720,560,k),(mix(1.70,1.06,k)-.03*R(t,27.7,28.9))/KS,dx=sh*math.sin(d*61),dy=sh*math.cos(d*47));f=v.base();fl=max(0,1-abs(t-26.9)/.09)+.7*max(0,1-abs(t-27.12)/.10);f=cv2.convertScaleAbs(f,alpha=1+.55*fl,beta=14*fl) if fl>0 else f;f[...,3]=255;c=ctx(f);blobs(c,t,12,(.75,.78,.80),.30*math.exp(-d*.5)+.07,v(0,KS*560)[1],v(0,KS*860)[1],60,250)
        p_=S(t,26.3,27.5)                                # the blocked channel lights up red, left to right
        if p_>0:
            pu=.75+.25*math.sin(t*13);x0,y0=v(-20*KS,712*KS);x1,_=v(KS*mix(-20,1044,p_),700);h_=95*v.k*KS;g=C.LinearGradient(0,y0-h_,0,y0+h_);g.add_color_stop_rgba(0,1,.12,.08,0);g.add_color_stop_rgba(.5,1,.12,.08,.50*pu);g.add_color_stop_rgba(1,1,.12,.08,0);c.set_source(g);c.rectangle(x0,y0-h_,x1-x0,2*h_);c.fill()
        g=np.random.default_rng(1);c.set_line_width(1.6);c.set_source_rgba(.85,.92,1,.20)
        for i in range(120):
            x=g.uniform(-80,W+80);y=(g.uniform(0,H)+t*1900*g.uniform(.8,1.2))%(H+100)-50;c.move_to(x,y);c.line_to(x-7,y+44)
        c.stroke();put(c,'TRAPPED',178,W/2,330,t,27.72,28.92,RD,BK);return f,c
    if t<33.44:return m2(t)
    if t<38.95:return section(t)
    if t<49.2:return m3(t)
    if t<51.84:return isl(t)
    if t<53.45:
        v=M64(t);f=v.base();g_=cv2.cvtColor(f,cv2.COLOR_BGRA2GRAY);q=1-S(t,52.75,53.4);old=cv2.merge([cv2.convertScaleAbs(g_,alpha=.70,beta=8),cv2.convertScaleAbs(g_,alpha=.92,beta=12),cv2.convertScaleAbs(g_,alpha=1.06,beta=16),g_]);f=cv2.addWeighted(old,q,f,1-q,0);f[...,3]=255;c=ctx(f)
        u=S(t,51.86,52.72);route(c,v,max(u,.004),10,1,t);x,y=v(*pAll.at(u))
        if u<1:G=C.RadialGradient(x,y,0,x,y,80);G.add_color_stop_rgba(0,1,.95,.6,.95);G.add_color_stop_rgba(1,1,.8,.2,0);c.set_source(G);c.arc(x,y,80,0,7);c.fill()
        for p_ in ISL:
            X,Y=v(*p_);s=pop(t,51.95+.17*ISL.index(p_) if isinstance(ISL,list) else 52.1)
            if s>0:c.set_source_rgba(1,.84,.08,1);c.arc(X,Y,max(.5,13*s),0,7);c.fill();c.set_source_rgba(0,0,0,.8);c.set_line_width(4);c.arc(X,Y,max(.5,13*s),0,7);c.stroke()
        f,c=tilt(f,c,1.0,ROT(t,[(51.84,10),(53.45,-3)]))
        put(c,'OPENED',72,W/2,250,t,52.0,53.42);put(c,'1964',240,W/2,395,t,52.4,53.42,YE,BK);return f,c
    if t<55.45:return m4(t)
    if t<56.32:
        f,c,k=pov(t,55.45,56.36,1.12,3.6);grade(c,(0,0,0),.6*R(t,56.1,56.32));put(c,'DIVE 1',170,W/2,300,t,55.27,56.4,YE,BK);return f,c
    if t<57.45:
        k=R(t,56.32,57.5);v=PV(KD(6+k*60),KS*mix(520,512,k),KS*mix(860,900,k),1.04*(1.95/1.04)**(k**1.15)/KS);f=v.base();c=ctx(f);grade(c,(0,0,0),.45*R(t,57.25,57.45));put(c,'DIVE 2',170,W/2,300,t,56.14,57.5,YE,BK);return f,c
    d=t-57.45;k=S(t,57.45,60.5);v=PV(KC(6+d/3.05*107),KS*512,KS*mix(790,768,k),mix(1.07,1.0,k)/KS);f=v.base();c=ctx(f);return f,c
# ---------- subtitles ----------
J=json.load(open('w.json'));WD=[w for w in J['words']]
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short05-chesapeake-bridge-tunnel-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\(pause.*?\)','',' '.join(re.findall(r'^\d+\. (.*)$',SC,flags=re.M))).replace('Seventeen point six','17.6').replace('nineteen sixty-four','1964').split()
ST=[];i=0
for k in TK:
    ST.append((k,WD[i][1]));i+=2 if k.startswith('Bridge-T') else 1
assert i==len(WD),(i,len(WD))
CAP=[];cur=[]
for j,(k,s) in enumerate(ST):
    cur.append((k,s));nx=ST[j+1] if j+1<len(ST) else None
    if not nx or k[-1] in '.?!:' or (k[-1]==',' and (len(cur)>=2)) or len(' '.join(a for a,_ in cur))+1+len(nx[0])>21 or len(cur)>=4:
        e=nx[1] if nx else 59.6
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
CUT=[3.42,6.0,24.42,28.92,33.44,38.95,49.2,51.84,53.45,55.45,56.32,57.45]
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
