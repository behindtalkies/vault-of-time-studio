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
P_={n:pic4(n) for n in('ph_light',)};PB={}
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
def hook(t,o=0,end=False):
    v=(GC((0,-46,27,735),(3.4,-49,28,800)) if not end else GC((o,-60,33,980),(o+3.4,-46,27,735)))(t,1.,850);f,c=earth(v);states(c,v,.30,2);africa(c,v,.36)
    if not end:
        P=FLg;u=clip(.55+t*.9);Q=cutline(v.fwd(P),u);lin(c,Q,14,(255,235,235),.95,26,[30,22],-t*120);f,c=up(f,c,v,'Florida',34+5*math.sin(t*4),FLC,.62);x,y=xy(v,FLc);z=t-2.48;cross(c,x+6,y-40,pop(t,.45,.22)*(1+.45*math.exp(-z*7)*(z>0)),78)
    else:
        g=S(t,o+1.2,o+2.3);area(c,v,SG['Florida'],FLC,.55,3,.8);x,y=xy(v,FLc);cross(c,x+6,y,1,60) if t>o+.9 else None;ln(c,v,MEg,S(t,53.75,54.45),MA,17,t);f,c=up(f,c,v,'Maine',26+34*S(t,53.8,54.15),MA,.6,18)
    x,y=xy(v,(10,16));P1(c,'AFRICA',64,x-20,y,t,-1 if not end else o-1,GR_,190);topd(c,.75);capd(c);return f,c,v
def maine(t):                                    # 3.35-6.6
    v=GC((3.35,-60,38,1250),(4.3,-68.2,45.0,4400),(6.7,-68.0,45.6,5300))(t);f,c=earth(v);states(c,v,.45,3);area(c,v,CAP_,(235,70,70),.20+.22*S(t,5.6,5.95),4,.7);f,c=up(f,c,v,'Maine',20+34*pop(t,3.76,.3),MA,.55,16);x,y=xy(v,MEc);P1(c,'MAINE',66,x,y-50,t,3.8,CY_,180)
    for p,a in(((-71.3,47.7),5.84),((-65.2,46.9),5.95)):x,y=xy(v,p);P1(c,'CANADA',46,x,y,t,a,CR,165)
    topd(c,.75);capd(c);big(c,"IT'S MAINE",190,210,t,3.52,5.44,YE);big(c,'NEXT TO',170,205,t,5.51,6.62,WH);big(c,'CANADA',190,360,t,5.84,6.62,RDH);return f,c
def miles(t):                                    # 8.62-13.45
    v=GC((8.6,-50,37,900),(10.9,-45,31,780),(13.6,-45,30,800))(t);f,c=earth(v);states(c,v,.26,2);africa(c,v,.36);area(c,v,SG['Florida'],FLC,.78,3,.9);area(c,v,SG['Maine'],MA,.85,3,.9);k=S(t,11.2,12.6);ln(c,v,FLg,k,(255,110,95),15,t);ln(c,v,MEg,S(t,8.7,10.3),MA,17,t)
    x,y=xy(v,MEg[46]);P1(c,'ABOUT 3,200 MILES',50,x+10,y-66,t,9.2,CY_,300);x,y=xy(v,FLg[36]);P1(c,'ALMOST 4,000 MILES',50,x+10,y+70,t,12.1,CR,310);x,y=xy(v,(9,8));P1(c,'AFRICA',56,x,y,t,8,GR_,170)
    topd(c,.75);capd(c);big(c,'FROM MAINE',165,205,t,8.68,11.0,YE);big(c,'3,200 MILES',165,345,t,9.04,11.0,WH);big(c,'FROM FLORIDA',160,205,t,11.08,13.47,RDH);big(c,'ALMOST 4,000',160,345,t,12.08,13.47,WH);return f,c
def lean(t):                                     # 13.45-21.2
    v=GC((13.5,-70,33,1150),(15.6,-75,36,1650),(18.0,-74.5,37,1780),(21.3,-73.5,38,1900))(t,1.,850);f,c=earth(v);states(c,v,.38,2.6);h=26*S(t,17.4,18);area(c,v,SG['Florida'],FLC,.75,3,.9);area(c,v,SG['Maine'],MA,.85,3,.9)
    u=S(t,15.7,17.2);CO=np.array([[-80.03,26.8],[-81.2,31.2],[-78.5,33.8],[-75.4,35.4],[-75.2,38.2],[-73.6,40.6],[-69.95,41.8],[-70.5,43.2],[-68.5,44.3],[-66.95,44.815]]);ln(c,v,CO,u,WH,14,t) if u>0 else None
    m=S(t,17.7,18.4)
    if m>0:
        Q=v.fwd(np.c_[np.full(40,-80.03),np.linspace(26.8,44.815,40)]);lin(c,cutline(Q,m),10,(255,150,135),1,20,[26,20],-t*60)
    k=S(t,18.4,19.2)
    if k>0:a,b=xy(v,(-80.03,44.815)),xy(v,(-67.6,44.815));arrow(c,tuple(a),tuple(a+(b-a)*k),1,YE,22);P1(c,'600+ MILES',58,(a[0]+b[0])/2-10,(a[1]+b[1])/2+84,t,18.9,CY_,230)
    x,y=xy(v,FLc);P1(c,'FLORIDA',50,x-10,y+20,t,14.2,CR,170);x,y=xy(v,MEc);P1(c,'MAINE',50,x+10,y-54,t,14.4,CY_,160)
    topd(c,.75);capd(c);big(c,'WHY DOES THAT',145,205,t,13.92,15.5,WH);big(c,'SOUND WRONG?',150,340,t,14.56,15.5,YE);big(c,'1. THE COAST',160,205,t,15.6,17.56,WH);big(c,'TILTS',200,355,t,16.88,17.56,YE);big(c,'MAINE IS',170,205,t,17.64,21.3,WH);big(c,'FARTHER EAST',155,345,t,19.52,21.3,YE);return f,c
def north(t):                                    # 21.2-26.35
    u=1-S(t,21.3,22.3);v=GC((21.2,-40,28,740),(22.6,-36,26,690),(26.4,-34,30,730))(t,u,850);f,c=earth(v);states(c,v,.24,2);africa(c,v,.40);area(c,v,SG['Virginia'],MA,.9*S(t,24.9,25.2),4,.9);k=S(t,24.4,25.2)
    if k>0:
        Q=v.fwd(np.c_[np.linspace(9.75,-77.5,60),np.full(60,37.34)]);lin(c,cutline(Q,k),13,YE,1,34,[34,20],-t*90)
        x,y=Q[0];dot(c,x,y,pop(t,24.5),YE,24);q=xy(v,(-77.6,37.34));dot(c,*q,pop(t,25.15),YE,24);P1(c,'TOP OF AFRICA',46,x,y-66,t,24.7,GR_,235);P1(c,'VIRGINIA',50,q[0],q[1]-66,t,25.15,CY_,175)
    z=S(t,23.1,24.1);x,y=xy(v,(5,8))
    if 0<z and t<24.7:arrow(c,(x,y+170),(x,y+170-330*z),1,GRN,34,1-S(t,24.45,24.7))
    if t>24.6:P1(c,'AFRICA',60,x-30,y,t,24.7,GR_,180)
    topd(c,.75);capd(c);big(c,'2. AFRICA IS',165,205,t,21.4,24.52,WH);big(c,'FARTHER NORTH',150,345,t,23.2,24.52,GRN);big(c,'ITS TOP',190,205,t,24.6,25.06,GRN);big(c,'LINES UP WITH',150,205,t,25.10,26.42,WH);big(c,'VIRGINIA',185,350,t,25.16,26.42,YE);return f,c
def bars(c,t,u,a):
    p=S(t,a,a+.4)
    if p<=0:return
    c.push_group();c.new_path();c.set_source_rgba(.02,.04,.09,.72);c.rectangle(0,905,W,300);c.fill();L0=760;fl=L0*S(t,a,a+.6);r=mix(.944,3161/3953,u)
    for y,s_,l,col in((985,'MAINE',fl*r,MA),(1125,'FLORIDA',fl,(255,100,86))):
        su,ww,hh=text2(s_,48,WH);c.set_source_surface(su,132-ww/2,y-hh/2);c.paint();rgb(c,col,1);c.rectangle(252,y-50,l,100);c.fill()
    if u>.98 or t>33.4:
        q=pop(t,33.46,.2);x0,x1=252+L0*3161/3953,252+L0;c.set_line_width(6);rgb(c,YE,q);c.rectangle(x0+6,938,x1-x0-10,94);c.set_dash([14,10]);c.stroke();c.set_dash([]);su,ww,hh=text2('-800',int(48*max(q,.1)),YE);c.set_source_surface(su,(x0+x1)/2-ww/2,985-hh/2);c.paint()
    c.pop_group_to_source();c.paint_with_alpha(p)
def lie(t):                                      # 26.35-35.4
    u=S(t,31.6,32.75);v=GC((26.3,-34,30,730),(28.2,-40,30,770),(31.4,-40,31,790),(32.8,-44,33,790),(35.5,-45,34,815))(t,u,650);f,c=earth(v);states(c,v,.24,2);africa(c,v,.36);area(c,v,SG['Florida'],FLC,.78,3,.9);area(c,v,SG['Maine'],MA,.85,3,.9)
    if t<28.4:
        w=.5*S(t,26.7,27.1)*(1-S(t,28.1,28.4));[lin(c,v.fwd(np.c_[np.full(50,lo),np.linspace(-60,75,50)]),3,WH,w) for lo in range(-120,50,15)];[lin(c,v.fwd(np.c_[np.linspace(-130,50,40),np.full(40,la)]),3,WH,w) for la in range(-45,76,15)]
    k=S(t,29.62,30.5);M=MEr*(1-u)+MEg*u;F=FLr*(1-u)+FLg*u;ln(c,v,F,k,(255,110,95),15,t);ln(c,v,M,k,MA,17,t);bars(c,t,u,29.9)
    x,y=xy(v,(8,12));P1(c,'AFRICA',54,x-10,y,t,28.6,GR_,170);topd(c,.75);capd(c)
    big(c,'3. YOUR MAP',165,205,t,26.72,28.4,WH);big(c,'IS LYING',190,355,t,27.76,28.4,RDH);big(c,'ON A FLAT MAP',150,205,t,28.64,31.46,WH);big(c,'ALMOST EQUAL',152,340,t,30.32,31.46,YE);big(c,'ON A GLOBE',165,205,t,31.6,33.36,BLU2);big(c,'800 MILES',185,210,t,33.44,35.4,YE);big(c,'CLOSER',185,365,t,34.56,35.4,WH);return f,c
BLU2=(110,195,255)
def fly(t):                                      # 35.4-40.55
    v=GC((35.4,-60,42,1500),(36.5,-65.3,45.0,4200),(38.4,-61.6,45.2,3900),(40.0,-34,38,980),(40.7,-32,37,950))(t);f,c=earth(v);states(c,v,.4,3);area(c,v,CAP_,(235,70,70),.36,4,.7);africa(c,v,.36);area(c,v,SG['Maine'],MA,.85,3,.9)
    k=float(np.interp(t,[35.6,36.5,38.4,40.0],[.005,.02,.145,1]));ln(c,v,MEg,k,MA,20,t);x,y=xy(v,(-62.9,45.35));P1(c,'CANADA',60,x,y-120,t,37.0,CR,180) if t<38.9 else None;x,y=xy(v,(-68.3,45.2));P1(c,'MAINE',54,x,y-60,t,36.0,CY_,160) if t<38.7 else None
    if t>39.4:x,y=xy(v,MEg[-1]);P1(c,'MOROCCO',56,x-20,y+84,t,39.76,GR_,200)
    topd(c,.75);capd(c);big(c,'SHORTEST PATH',150,205,t,35.6,36.8,WH);big(c,'CUTS ACROSS',160,205,t,36.88,38.56,WH);big(c,'CANADA',200,355,t,37.92,38.56,RDH);big(c,'THEN CURVES',160,205,t,38.64,39.38,WH);big(c,'DOWN TO',180,205,t,39.44,40.6,WH);big(c,'MOROCCO',185,355,t,39.76,40.6,GRN);return f,c
RK=['Maine','Massachusetts','New Hampshire','Rhode Island','Vermont','Connecticut','New York','New Jersey','Pennsylvania','Delaware','Maryland','Virginia','North Carolina','West Virginia','South Carolina']
def rank(t):                                     # 40.55-44.0
    v=GC((40.5,-74,35,1500),(41.6,-76.5,35.5,1780),(44.2,-75.8,36.3,1860))(t,1.,850);f,c=earth(v);states(c,v,.4,2.8);n=0
    for i,k in enumerate(RK):
        p=S(t,41.75+i*.088,41.95+i*.088);n+=p>.5;area(c,v,SG[k],GRN,.72*p,3,.9*p)
    f,c=up(f,c,v,'Florida',30+10*pop(t,42.96,.2),FLC,.6);x,y=xy(v,FLc);P1(c,'FLORIDA',54,x-30,y+10,t,40.9,CR,175)
    if n:x,y=xy(v,(-70.2,36.6));su,ww,hh=text2(str(n),230,(120,240,160));c.set_source_surface(su,x-ww/2,y-hh/2);c.paint();su,ww,hh=text2('STATES CLOSER',44,WH);c.set_source_surface(su,min(W-ww-14,x-ww/2),y+118-hh/2);c.paint()
    topd(c,.75);capd(c);big(c,'AND FLORIDA?',160,205,t,40.72,41.9,RDH);big(c,'NOT EVEN IN',165,205,t,41.98,44.0,WH);big(c,'THE TOP 15',180,350,t,42.8,44.0,RDH);return f,c
def three(t):                                    # 44.0-51.35
    if t<48.55:
        v=GC((43.9,-76,39.5,2300),(44.8,-74.6,42.6,3900),(46.0,-73.2,43.4,4800),(48.7,-72.6,43.7,5200))(t);f,c=earth(v);states(c,v,.5,3.4);a=S(t,44.4,44.7);area(c,v,SG['New York'],GRN,.70*a,5,.95*a)
        if t>45.5:f,c=up(f,c,v,'Vermont',50*pop(t,45.75,.3),MA,.5,14)
        x,y=xy(v,NYc);P1(c,'NEW YORK',56,x,y,t,44.5,GR_,200);x,y=xy(v,VTc);P1(c,'VERMONT',50,x+10,y-190,t,45.8,CY_,170)
        if t>46.8:
            q=xy(v,(-70.75,42.75));p=xy(v,(-72.6,42.75));k=S(t,46.95,47.4);arrow(c,(p[0],p[1]),(p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k),1,BLU2,16);cross(c,(p[0]+q[0])/2,p[1],pop(t,47.6,.2),44);P1(c,'NO COAST',48,(p[0]+q[0])/2,p[1]+100,t,47.65,(20,90,170),170)
        topd(c,.75);capd(c);big(c,'NEW YORK',185,205,t,44.2,45.5,WH);big(c,'CLOSER',190,360,t,44.88,45.5,GRN);big(c,'VERMONT',190,205,t,45.62,48.57,WH);big(c,'CLOSER',180,355,t,46.24,46.96,GRN);big(c,'NO OCEAN!',175,350,t,47.0,48.57,BLU2);return f,c
    v=GC((48.5,-80,38.5,2700),(49.15,-79,38.5,2500),(50.1,-49,32,830),(51.5,-46,31,800))(t);f,c=earth(v);states(c,v,.28,2);africa(c,v,.36);area(c,v,SG['Florida'],FLC,.78,3,.9);k=S(t,49.8,50.7);ln(c,v,FLg,k,(255,110,95),14,t);ln(c,v,OHg,k,GRN,17,t);f,c=up(f,c,v,'Ohio',30+20*pop(t,48.88,.25),GRN,.6,16);x,y=xy(v,OHc);P1(c,'OHIO',60,x,y-mix(165,92,S(t,49.15,50.1)),t,48.9,GR_,130)
    x,y=xy(v,OHg[46]);P1(c,'3,840 MILES',50,x+10,y-64,t,50.4,GR_,220);x,y=xy(v,FLg[36]);P1(c,'3,950 MILES',50,x+10,y+68,t,50.6,CR,220);x,y=xy(v,(9,8));P1(c,'AFRICA',56,x-20,y,t,49.6,GR_,170)
    topd(c,.75);capd(c);big(c,'EVEN OHIO',180,205,t,48.52,51.45,GRN);big(c,'BEATS FLORIDA',155,350,t,49.6,51.45,WH);return f,c
def scene(t):
    if t<3.35:
        f,c,v=hook(t);big(c,'CLOSEST STATE',150,205,t,-.3,2.2,WH);big(c,'TO AFRICA?',185,350,t,-.3,2.2,YE);big(c,'NOT',210,205,t,2.40,3.4,WH);big(c,'FLORIDA',210,370,t,2.42,3.4,RDH);return f,c
    if t<6.56:return maine(t)
    if t<8.62:f,c=photo('ph_light',t,6.56,8.62,'REAL PHOTO: WEST QUODDY HEAD, MAINE',.66,.42,1.0,1.16);big(c,'EASTERN TIP',170,210,t,7.5,8.64,YE);big(c,'THE LIGHTHOUSE',150,205,t,6.72,7.44,WH);return f,c
    if t<13.45:return miles(t)
    if t<21.2:return lean(t)
    if t<26.35:return north(t)
    if t<35.42:return lie(t)
    if t<40.55:return fly(t)
    if t<44.02:return rank(t)
    if t<51.36:return three(t)
    f,c,v=hook(t,51.36,True);big(c,'THEY SAY FLORIDA',150,205,t,51.8,53.6,RDH);big(c,'POINT TO',170,205,t,53.72,60,WH);big(c,'MAINE',220,365,t,54.12,60,YE);return f,c
##SUBS##
CUT=[3.35,6.56,8.62,13.45,21.2,26.35,35.42,40.55,44.02,48.55,51.36]
