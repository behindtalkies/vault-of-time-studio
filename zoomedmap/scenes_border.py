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
LW=Layer('L_wide',(-145,-50,72,-5),1);LH=Layer('L_hi',(-114.45,-113.95,49.25,48.75),200)
def base(v):
    o=np.full((H,W,4),(120,60,16,255),np.uint8);o=LW.draw(o,v);o=LH.draw(o,v,clip((v.k-9)/8));o=o.copy() if not o.flags['C_CONTIGUOUS'] else o;o[...,3]=255;return o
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


BLU=(90,190,255);US_=(70,150,255);CA_=(255,96,84)
def VV(lo,la,d):x,y=px(lo,la);return x,y,d*100.
def K(*a):return track([(t,*VV(lo,la,d)) for t,lo,la,d in a])
BX,BD=[np.array(q) for q in json.load(open('bend.json'))];_g=np.linspace(-122.756,-95.154,2800);_d=np.interp(_g,BX,BD);_d=cv2.GaussianBlur(_d.reshape(1,-1).astype(np.float32),(0,0),1.6)[0]
def bend(v,A,a=-122.756,b=-95.154):          # true shape of the border, sideways bends enlarged: A pixels = 784 feet
    m=(_g>=a)&(_g<=b);y0=v(*px(-110,49))[1];return [(v(*px(lo,49))[0],y0-d/784*A) for lo,d in zip(_g[m][::2],_d[m][::2])]
def st(v,a=-122.756,b=-95.154):y=v(*px(-110,49))[1];return [(v(*px(a,49))[0],y),(v(*px(b,49))[0],y)]
def sides(c,v,A,al,patch=0):
    P=bend(v,A);y=st(v)[0][1]
    if al>0:
        for col,e in((CA_,-400),(US_,H+400)):
            c.move_to(P[0][0],e);[c.line_to(*p) for p in P];c.line_to(P[-1][0],e);c.close_path();rgb(c,col,al);c.fill()
    if patch>0:
        c.save();c.rectangle(0,-10,W,y+10);c.clip();c.move_to(P[0][0],y);[c.line_to(*p) for p in P];c.line_to(P[-1][0],y);c.close_path();rgb(c,(40,150,255),.90*patch);c.fill();c.restore()
def dline(c,P,col=WH,w=8,al=1,t=0,dash=(26,20)):line(c,P,col,w,al,True,list(dash),-t*20)
def glow(c,P,col,al):
    if al<=0:return
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for w in(54,36,22):c.set_line_width(w);rgb(c,col,.16*al);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
def tagc(c,x,y,s_,q,col=(12,24,44),bg=(255,255,255),al=1):QT.append((('#',s_,q,x,y,col,bg,al),{}))
_f=cv2.imread('weight.0.png').astype(np.float32);_b=np.median(_f[:40].reshape(-1,3),0);_dd=np.sqrt(((_f-_b)**2).sum(2));_a=np.clip((_dd-50)/50,0,1);_x=np.where(_a.max(0)>.5)[0];_y=np.where(_a.max(1)>.5)[0];_f[...,2]=np.where((_a<.97)&(_f[...,2]>_f[...,1]*1.35),_f[...,1]*1.2,_f[...,2]);_f[...,0]=np.minimum(_f[...,0],_f[...,1]*1.02);_q=np.dstack([_f,_a*255])[_y[0]:_y[-1]+1,_x[0]:_x[-1]+1].clip(0,255);_q=cv2.resize(_q,None,fx=560/_q.shape[0],fy=560/_q.shape[0],interpolation=cv2.INTER_AREA);SZ['wt']=(_q.shape[1]+80,_q.shape[0]+80);SP['wt']=surf(shadowed(_q,40,.5,14,12))
MA=K((2.1,-114.8,48.4,23),(3.0,-116.4,48.6,17.5),(5.2,-116.2,48.6,16))
MB=K((7.3,-100,46.5,17),(9.0,-109,45.6,33),(10.95,-109.5,46.6,30),(12.1,-113.5,48.4,13),(13.05,-114.5,48.5,12.5),(14.2,-117.4,48.5,12.5),(18.65,-104.0,48.5,13.5))
MC=K((33.1,-114.2,48.985,.37),(35,-114.2,48.99,.33))
MD=K((41.4,-111.5,47.3,24),(44.0,-112.4,48.0,19),(48.1,-113.2,48.3,16.5))
def map_(t):
    if t<5.11:
        v=MA(t);f=base(v);c=ctx(f);A=135*S(t,2.2,2.9);p=S(t,2.75,3.3);sides(c,v,A,.17,p*(.80+.20*math.sin(t*7)));dline(c,st(v),WH,8,1,t);line(c,bend(v,A),YE,12)
        x,y=v(*px(-121.6,49));lab(c,'CANADA',84,560,y-330,t,2.4,5.12,WH);lab(c,'BENDS ENLARGED',66,740,y+235,t,2.25,5.12,YE);big(c,'PARTS OF AMERICA',104,205,t,2.24,5.13,WH);big(c,'ON THE WRONG SIDE',102,325,t,3.60,5.13,YE)
        u=S(t,3.0,3.5)
        for lo,dy in((-122.3,0),):
            xa,ya=v(*px(lo,49));arrow(c,(xa+(60 if lo<-120 else 0),ya+250),(xa+(20 if lo<-120 else 0),ya+28),u,(120,205,255),22)
        lab(c,'STILL AMERICA',72,340,y+330,t,3.3,5.12,BLU);return f,c
    if t<18.59:
        v=MB(t);f=base(v);c=ctx(f);dim(c,.08);y=st(v)[0][1];u=S(t,7.5,10.0);A=240*S(t,13.1,14.0);r=R(t,11.2,11.5)
        if t<13.1:
            sides(c,v,0,.16*S(t,8.6,9.6));sh=5*math.sin(t*70)*math.exp(-(t-11.2)*4) if t>11.2 else 0
            line(c,[(v(*px(mix(-95.154,-122.756,u),49))[0],y+sh),(st(v)[1][0],y+sh)],tuple(int(mix(a,b,r)) for a,b in zip(YE,RD)),13)
        else:
            sides(c,v,A,.16,.0);dline(c,st(v),WH,7,.95,t);P=bend(v,A);line(c,P,YE,14);x=mix(120,900,.5+.5*math.sin(t*.9));x_,y_=min(P,key=lambda p:abs(p[0]-560));g=C.RadialGradient(x_,y_,0,x_,y_,62);g.add_color_stop_rgba(0,1,1,.9,.95);g.add_color_stop_rgba(1,1,.85,.2,0);c.set_source(g);c.arc(x_,y_,62,0,7);c.fill()
        big(c,'49TH PARALLEL',128,235,t,7.46,8.94,YE);big(c,'ALL THE WAY',130,205,t,8.96,10.95,WH);big(c,'ACROSS THE WEST',106,325,t,9.60,10.95,YE)
        lab(c,'CANADA',88,540,y-170,t,8.4,13.0,WH);lab(c,'UNITED STATES',80,540,y+190,t,8.7,13.0,WH)
        big(c,'NOT THE',150,205,t,11.28,13.05,WH);big(c,'REAL BORDER',138,335,t,11.92,13.05,RD);big(c,'THE REAL ONE',138,235,t,13.2,14.5,YE);big(c,'BENDS',210,250,t,14.54,15.14,WH);big(c,'1,200+',215,225,t,15.17,16.95,YE);big(c,'MILES',110,375,t,15.6,16.95,WH);pass
        lab(c,'49TH PARALLEL',50,250,y-120 if 0 else y+ (150 if t<13.9 else 205),t,14.0,18.6,WH);lab(c,'BENDS ENLARGED',50,800,y+355,t,14.0,18.6,YE);return f,c
    if t<34.89:
        v=MC(t);f=base(v);c=ctx(f);dim(c,.05);A=330*(S(t,33.75,34.25)*(1+.10*math.sin((t-34.2)*16)*math.exp(-(t-34.2)*5) if t>34.2 else S(t,33.75,34.25)));P=bend(v,A,-114.6,-113.8);dline(c,[(-20,P[0][1] if 0 else st(v)[0][1]),(W+20,st(v)[0][1])],WH,8,1,t);glow(c,P,YE,S(t,33.8,34.2));line(c,P,YE,15);y=st(v)[0][1]
        big(c,'THAT WAS ENOUGH',112,235,t,33.2,33.82,WH);big(c,'IT BENT',130,205,t,33.84,34.9,WH);big(c,'THE BORDER',150,335,t,34.2,34.9,YE);lab(c,'CANADA',70,190,y-330,t,33.2,34.9,WH);lab(c,'MONTANA',70,860,y+250,t,33.2,34.9,WH);lab(c,'BENDS ENLARGED',50,300,y+355,t,33.8,34.9,YE);return f,c
    v=MD(t);f=base(v);c=ctx(f);dim(c,.14);A=250;P=bend(v,A);y=st(v)[0][1];a=S(t,43.1,43.4)*(1-S(t,44.8,45.0));b=S(t,44.88,45.2);z=S(t,46.9,47.4)
    sides(c,v,A,.20*z);glow(c,st(v),WH,a);glow(c,P,YE,b);dline(c,st(v),WH,mix(9,15,a),1-.85*S(t,45.0,45.3)*0-.88*z,t);line(c,P,YE,mix(10,17,b),mix(1,.35,a))
    big(c,'WHICH ONE',150,205,t,41.6,43.05,WH);big(c,'IS REAL?',180,345,t,42.08,43.05,YE);big(c,'THE PERFECT LINE?',108,235,t,43.2,44.8,WH);big(c,'OR THE CROOKED?',114,235,t,44.88,46.75,YE);big(c,'THE CROOKED ONE',112,235,t,46.86,48.02,YE)
    lab(c,'BENDS ENLARGED',46,820,y+400,t,41.5,48.02,YE);lab(c,'IN THE TREATY',66,300,y+ 330,t,44.0,46.0 if 0 else 44.85,WH);lab(c,'ON THE GROUND',66,700,y-330,t,45.8,46.8,YE);lab(c,'CANADA',80,540,y-270,t,47.0,48.02,WH);lab(c,'UNITED STATES',68,290,y+330,t,47.0,48.02,WH);return f,c
P_={n:pic4(n) for n in('vista','paper','crew','swamp','prairie','stars','bob','side','field','sign','marker','walk','climb','treaty','zigzag','hills')}
for n,g_ in(('swamp',.68),('stars',.74),('bob',.72),('paper',.80),('sign',.78),('crew',.86),('side',1.12),('prairie',1.0)):P_[n][...,:3]=cv2.LUT(P_[n][...,:3],(255*(np.arange(256)/255)**g_).astype(np.uint8))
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
KW=Clip('kl/walk','walk')
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.02,.04,.08,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()


LX,LT=505,470          # the cleared lane in the opening picture: x, and where it meets the horizon
_yy7,_xx7=np.mgrid[0:1536,0:1024].astype(np.float32);_wy=np.exp(-((_yy7-840)/190)**2)*np.clip((_yy7-LT)/90,0,1);_wx=np.exp(-((_xx7-LX-40)/210)**2)
def off(y,b):return b*math.exp(-((y-840)/190)**2)*clip((y-LT)/90)
def warp(b):
    if abs(b)<.5:return P_['vista']
    return cv2.remap(P_['vista'],_xx7-b*_wy*np.exp(-((_xx7-LX-b*_wy)/230)**2),_yy7,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def scene(t):
    if t<2.17:
        q=t-.50;b=0 if q<0 else 128*(1-math.exp(-q*9)*math.cos(q*15));u=1-(1-R(t,0,2.2))**2;f,c,v=view(warp(b),mix(530,560,u),mix(830,800,u),mix(1.04,1.22,u));topd(c,.30)
        hw=lambda y:mix(3,30,(y-LT)/(1536-LT));Y=np.linspace(LT+8,1536,90)
        for i in range(0,90,4):
            y0,y1=Y[i],Y[min(89,i+2)];x,ya=v(LX-6,y0);_,yb=v(LX-6,y1);w=hw(y0)*.5*v.k;c.set_source_rgba(1,1,1,.95*R(t,.5,.7));c.rectangle(x-w*.4,ya,w*.8,yb-ya);c.fill()
        L_=[v(LX-6+off(y,b)-hw(y)*.62,y) for y in Y]+[v(LX-6+off(y,b)+hw(y)*.62,y) for y in Y[::-1]]
        for w,al in((30,.14),(16,.22)):c.move_to(*L_[0]);[c.line_to(*p) for p in L_[1:]];c.close_path();c.set_line_width(w);rgb(c,YE,al);c.stroke()
        c.move_to(*L_[0]);[c.line_to(*p) for p in L_[1:]];c.close_path();rgb(c,YE,.93);c.fill()
        k=S(t,.95,1.25);a_=v(LX+190,840);b_=v(LX+390,760);arrow(c,a_,b_,k,RD,30)
        big(c,'GRAVITY',205,220,t,-.3,2.2,YE);big(c,'BENT THE BORDER',114,362,t,.50,2.2,WH);return f,c
    if t<5.11:return map_(t)
    if t<7.40:u=S(t,5.05,7.45);f,c,v=view(P_['paper'],mix(600,540,u),mix(700,800,u),mix(1.36,1.05,u));topd(c,.5);big(c,'ON PAPER:',160,215,t,5.28,7.4,WH);big(c,'STRAIGHT',185,360,t,6.50,7.4,YE);return f,c
    if t<16.92:return map_(t)
    if t<18.59:u=S(t,16.85,18.7);f,c,v=view(P_['hills'],mix(470,560,u),mix(900,800,u),mix(1.30,1.06,u));topd(c,.4);big(c,'OFF BY',120,205,t,16.98,18.6,WH);big(c,'100s OF FEET',136,330,t,17.42,18.6,YE);return f,c
    if t<22.3:u=S(t,18.5,22.4);f,c,v=view(P_['crew'],mix(480,540,u),mix(900,830,u),mix(1.04,1.32,u));topd(c,.35);big(c,'THE 1800s',180,240,t,18.72,20.0,YE);big(c,'FIND AN',130,205,t,20.64,22.3,WH);big(c,'INVISIBLE LINE',124,325,t,21.12,22.3,YE);return f,c
    if t<23.06:u=R(t,22.3,23.1);f,c,v=view(P_['climb'],mix(560,530,u),mix(900,820,u),mix(1.28,1.12,u));topd(c,.35);big(c,'MOUNTAINS',160,245,t,22.36,23.08,WH);return f,c
    if t<23.84:u=R(t,23.06,23.9);f,c,v=view(P_['swamp'],mix(500,530,u),mix(860,840,u),mix(1.22,1.08,u));topd(c,.35);big(c,'SWAMPS',190,245,t,23.10,23.86,WH);return f,c
    if t<24.56:u=R(t,23.84,24.6);f,c,v=view(P_['prairie'],mix(540,520,u),mix(880,840,u),mix(1.26,1.10,u));topd(c,.35);big(c,'PRAIRIE',190,245,t,23.90,24.58,WH);return f,c
    if t<25.92:u=S(t,24.5,26);f,c,v=view(P_['stars'],mix(560,530,u),mix(780,880,u),mix(1.04,1.20,u));big(c,'BY THE STARS',138,240,t,25.04,25.94,YE);return f,c
    if t<28.27:u=S(t,25.9,28.3);f,c,v=view(P_['bob'],mix(520,512,u),mix(640,740,u),mix(1.36,1.04,u));topd(c,.4);big(c,'HANGING WEIGHT',118,240,t,26.0,26.92,WH);big(c,'STRAIGHT DOWN',122,240,t,26.96,28.28,YE);return f,c
    if t<33.14:
        u=S(t,28.27,33.2);f,c,v=view(P_['side'],mix(490,530,u),mix(800,790,u),mix(1.02,1.10,u));band(c,.25);topd(c,.25);X0,Y0=300,455;L_=430;a=0
        a=.012*math.sin(t*3)*(1-S(t,30.0,30.2));q=t-30.42
        if t<30.36:a-=.05*S(t,29.1,29.7)*(1-S(t,30.0,30.3))*math.sin(t*20)*.35
        if q>0:a-=.30*(1-math.exp(-q*3.2)*math.cos(q*7))
        dline(c,[(X0,Y0),(X0,1255)],WH,8,.95);c.save();c.translate(X0,Y0);c.rotate(a);c.set_line_width(13);c.set_source_rgba(.03,.05,.1,.8);c.move_to(0,0);c.line_to(0,L_);c.stroke();c.set_line_width(7);c.set_source_rgb(.98,.95,.86);c.move_to(0,0);c.line_to(0,L_);c.stroke();spr(c,SP['wt'],*SZ['wt'],0,L_+138,SZ['wt'][0]*.62,1,False,0,'c');c.restore();c.set_source_rgb(.15,.17,.2);c.arc(X0,Y0,17,0,7);c.fill()
        k=S(t,29.0,29.5);yy=1010
        if q>0:c.set_line_width(9);rgb(c,YE,1);c.arc(X0,Y0,330,math.pi/2-max(.01,-a),math.pi/2);c.stroke()
        for i in range(3):
            w_=(t*1.1+i/3)%1;al=k*math.sin(math.pi*w_);x=mix(940,560,w_) if 0 else mix(560,860,w_)
            c.set_line_width(20);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);rgb(c,RD,al);c.move_to(x,yy-60);c.line_to(x+50,yy);c.line_to(x,yy+60);c.stroke()
        big(c,'THE MOUNTAINS',124,215,t,28.48,30.02,WH);big(c,'PULLED IT',160,350,t,29.04,30.02,RD);big(c,'GRAVITY',190,225,t,30.38,31.86,YE);big(c,'SIDEWAYS',130,372,t,31.28,31.86,WH);big(c,'LESS THAN',130,205,t,32.0,33.16,WH);big(c,'A HAIR',190,345,t,32.48,33.16,YE)
        lab(c,'ANGLE ENLARGED',46,790,1240,t,30.9,33.14,WH);return f,c
    if t<34.89:return map_(t)
    if t<41.43:
        def ffield(x,y,al):                 # one football field with end zones, 360 x 160 ft at the scale of the picture
            if al<=0:return
            k=470/575.;h_,w_=360*k,160*k;c.save();c.rectangle(x-w_/2,y-h_,w_,h_);c.clip_preserve();c.set_source_rgba(.13,.42,.18,.92*al);c.fill()
            for q in range(12):
                if q%2:c.set_source_rgba(1,1,1,.07*al);c.rectangle(x-w_/2,y-h_+q*h_/12,w_,h_/12);c.fill()
            for q in(0,11):c.set_source_rgba(.10,.24,.55,.95*al);c.rectangle(x-w_/2,y-h_+q*h_/12,w_,h_/12);c.fill()
            c.set_line_width(2.5);c.set_source_rgba(1,1,1,.85*al)
            for q in range(1,12):c.move_to(x-w_/2,y-h_+q*h_/12);c.line_to(x+w_/2,y-h_+q*h_/12);c.stroke()
            c.restore();c.set_line_width(5);c.set_source_rgba(1,1,1,al);c.rectangle(x-w_/2,y-h_,w_,h_);c.stroke()
        p=S(t,38.55,39.35);w=R(t,34.89,41.5);im=P_['field'];f,c,v=view(im,512,mix(700,960,p),1.05+.04*w);dy=mix(0,-420,p);y9=1030+dy;m=mix(1,1.0,w)
        B=[(x,y9-470*max(0,1-abs(x-560)/(600 if x<560 else 560))*S(t,35.7,36.3)) for x in range(-20,1101,20)] if p<.5 else [(x,y9+640*max(0,1-abs(x-520)/(560 if x<520 else 600))*S(t,39.35,39.95)) for x in range(-20,1101,20)]
        c.save();c.rectangle(-20,-20,W+40,y9+20);c.clip();c.move_to(-20,y9);[c.line_to(*q) for q in B];c.line_to(1100,y9);c.close_path();rgb(c,US_,.34);c.fill();c.restore();c.save();c.rectangle(-20,y9,W+40,H);c.clip();c.move_to(-20,y9);[c.line_to(*q) for q in B];c.line_to(1100,y9);c.close_path();rgb(c,CA_,.34);c.fill();c.restore()
        dline(c,[(-20,y9),(1100,y9)],WH,10,1,t);line(c,B,YE,15);lab(c,'49TH PARALLEL',50,215,y9+(62 if p<.5 else -58),t,35.0,41.45,WH)
        if p<.5:
            h=S(t,36.0,36.6);x,y=560,mix(y9,y9-470,h)
            if h>0:line(c,[(770,y9),(770,y)],WH,9);line(c,[(742,y),(798,y)],WH,9);line(c,[(742,y9),(798,y9)],WH,9)
            ffield(560,y9-6,S(t,36.9,37.2));pin(c,560,y9-470+8,t,35.68,38.9,RD,1.15);lab(c,'FOOTBALL',46,335,y9-122,t,37.0,38.6,WH);lab(c,'FIELD',46,335,y9-70,t,37.0,38.6,WH);lab(c,'575 FT',72,950,y9-235,t,36.5,38.6,WH)
            big(c,'MARKERS LANDED',116,235,t,35.12,36.04,WH);big(c,'575 FEET',185,220,t,36.08,38.56,YE);big(c,'TOO FAR NORTH',104,362,t,37.84,38.56,WH)
        else:
            h=S(t,39.7,40.3);y=mix(y9,y9+640,h)
            if h>0:line(c,[(770,y9),(770,y)],WH,9);line(c,[(742,y),(798,y)],WH,9);line(c,[(742,y9),(798,y9)],WH,9)
            ffield(520,y9+300,S(t,39.95,40.15));ffield(520,y9+300+298,S(t,40.2,40.4));pin(c,520,y9+640+8,t,39.55,41.5,RD,1.15);lab(c,'2+ FIELDS',58,250,y9+520,t,40.4,41.45,WH);lab(c,'784 FT',72,950,y9+330,t,40.2,41.45,WH)
            big(c,'NEARLY 800 FEET',114,215,t,38.90,41.45,YE);big(c,'TOO FAR SOUTH',104,340,t,40.4,41.45,WH)
        return f,c
    if t<43.12:return map_(t)
    if t<44.80:u=S(t,43.05,44.9);f,c,v=view(P_['treaty'],512,mix(800,770,u),mix(1.04,1.24,u));topd(c,.4);big(c,'THE PERFECT LINE',108,215,t,43.2,44.82,WH);big(c,'IN THE TREATY?',120,335,t,44.08,44.82,YE);return f,c
    if t<46.84:u=S(t,44.75,46.9);f,c,v=view(P_['zigzag'],mix(500,520,u),mix(880,760,u),mix(1.30,1.04,u));topd(c,.4);big(c,'OR THE CROOKED',112,215,t,44.88,46.86,WH);big(c,'ON THE GROUND?',114,335,t,45.84,46.86,YE);return f,c
    if t<48.0:return map_(t)
    if t<49.63:u=S(t,47.9,49.7);f,c,v=view(P_['sign'],mix(512,530,u),mix(760,700,u),mix(1.04,1.28,u));topd(c,.5);big(c,'BOTH COUNTRIES',120,215,t,48.24,49.65,WH);big(c,'SIGNED',190,355,t,48.66,49.65,YE);return f,c
    if t<52.47:u=S(t,49.6,52.5);f,c,v=view(P_['marker'],mix(520,512,u),mix(880,800,u),mix(1.24,1.04,u));topd(c,.35);big(c,'WHERE A MARKER',116,205,t,49.65,51.3,WH);big(c,'STANDS',180,340,t,50.72,51.3,WH);big(c,"THAT'S THE",130,205,t,51.34,52.5,WH);big(c,'BORDER',200,345,t,51.62,52.5,YE);return f,c
    return walk(t)
_bg=np.median(np.stack([cv2.imread('kl/walk/%03d.jpg'%i) for i in range(0,121,8)]),0).astype(np.uint8)
_ed=cv2.imread('walk_ed.png');_mk=np.zeros((1764,1176),np.float32);_mk[470:1000,640:1176]=1;_mk=cv2.GaussianBlur(_mk,(0,0),16)
_ed=np.clip(_ed.astype(np.float32)+cv2.GaussianBlur(_bg,(0,0),40).astype(np.float32)*0,0,255)
def walk(t):
    i=int(round(clip((t-52.47)*20.6,0,120)));im=cv2.imread('kl/walk/%03d.jpg'%i);m=_mk[...,None];im=(im*(1-m)+_ed*m).astype(np.uint8)
    d=cv2.absdiff(im,_bg).max(2);h=np.zeros(d.shape,np.uint8);h[760:1640,250:620]=(d[760:1640,250:620]>26).astype(np.uint8)*255;h=cv2.morphologyEx(h,cv2.MORPH_OPEN,np.ones((3,3)));h=cv2.morphologyEx(h,cv2.MORPH_CLOSE,np.ones((13,13)));n_,l_,s_,_=cv2.connectedComponentsWithStats(h)
    h=np.where(l_==1+int(np.argmax(s_[1:,4])),255,0).astype(np.uint8) if n_>1 else h;h=cv2.GaussianBlur(h,(0,0),1.5)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA);c0=C.Context(C.ImageSurface.create_for_data(memoryview(g.reshape(-1)),C.FORMAT_RGB24,1176,1764));e=S(t,52.7,53.6)
    for w,col,al in((26,(8,14,30),.55),(15,WH,.97)):
        c0.set_dash([58,34],0);c0.set_line_width(w);rgb(c0,col,al);c0.move_to(-20,1372);c0.line_to(-20+1220*e,1360);c0.stroke()
    a=h[...,None].astype(np.float32)/255;g=(g[...,:3]*(1-a)+im*a).astype(np.uint8);g=cv2.cvtColor(g,cv2.COLOR_BGR2BGRA)
    u=S(t,52.47,58);f,c,v=view(g,mix(512,500,u),mix(900,860,u),mix(1.02,1.14,u));topd(c,.3);x,y=v(800*1.148,1268*1.148);lab(c,'49TH PARALLEL',60,x,y,t,53.3,58.4,WH);xm,ym=v(812,790);lab(c,'BORDER MARKER',50,xm-20,ym-95,t,55.5,58.4,YE);arrow(c,(xm,ym-62),(xm,ym+2),S(t,55.6,55.9),YE,12)
    big(c,'OUT HERE',150,205,t,52.64,53.34,WH);big(c,'WALK PAST',150,205,t,53.36,56.3,WH);big(c,'THE 49TH',170,345,t,54.64,56.3,YE);big(c,'STILL',170,205,t,56.40,59,WH);big(c,'AMERICA',200,355,t,56.88,59,YE);return f,c
##SUBS##
CUT=[2.17,5.11,7.40,16.92,18.59,22.3,23.06,23.84,24.56,25.92,28.27,33.14,34.89,41.43,43.12,44.80,46.84,48.0,49.63,52.47]
