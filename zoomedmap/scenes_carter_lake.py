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
P_={n:pic4(n) for n in('ph_lake','ph_ice')};PB={}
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
    c._s.flush();Q=scr(BEND,v);p=np.int32(np.round(Q*8));m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[p],255,cv2.LINE_AA,3);h=int(round(h))
    o=f.copy();sh=cv2.GaussianBlur(cv2.warpAffine(m,np.float32([[1,0,h*.5],[0,1,h*.30]]),(W,H)),(0,0),6+h*.12);o[...,:3]=cv2.multiply(o[...,:3],cv2.merge([255-cv2.convertScaleAbs(sh,alpha=.62)]*3),scale=1/255)
    if h>1:
        side=cv2.dilate(m,np.ones((h+1,1),np.uint8),anchor=(0,0));Y=np.arange(H,dtype=np.float32)[:,None];sc=np.zeros((H,W,3),np.uint8);sc[:]=(28,66,104);n=((np.sin(np.arange(W)/5.)+np.sin(np.arange(W)/2.3))*9).astype(np.int16);sc=np.clip(sc.astype(np.int16)+n[None,:,None],0,255).astype(np.uint8);a=cv2.merge([side]*3);o[...,:3]=cv2.add(cv2.multiply(o[...,:3],255-a,scale=1/255),cv2.multiply(sc,a,scale=1/255))
    M=np.float32([[1,0,0],[0,1,-h]]);top=cv2.warpAffine(f,M,(W,H));mt=cv2.warpAffine(m,M,(W,H));k=np.full((H,W,3),col[::-1],np.uint8);tt=cv2.addWeighted(cv2.convertScaleAbs(top[...,:3],alpha=1.12),1-tn,k,tn,0);a=cv2.merge([mt]*3);o[...,:3]=cv2.add(cv2.multiply(o[...,:3],255-a,scale=1/255),cv2.multiply(tt,a,scale=1/255));o[...,3]=255
    c=ctx(o);T_=Q-[0,h];c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,al in((26+glow,.28),(9,1)):shp(c,T_);c.set_line_width(ww);rgb(c,col,al);c.stroke()
    return o,c

GE=json.load(open('geo17.json'));IA=(255,206,40);NE=(235,60,50);BLU=(70,170,255);OR=(255,150,50);ICE=(226,242,250)
ilat=lambda y:math.degrees(2*math.atan(math.exp(math.radians(mer(72)-y/100)))-math.pi/2)
bnd=lambda b:(b[0]/100-145,b[2]/100-145,ilat(b[1]),ilat(b[3]))
LB=Layer('L_b',bnd(GE['BB']),1);LA=Layer('L_a',bnd(GE['BA']),420);LO=Layer('L_o',bnd(GE['BA']),420);TAN=np.full((H,W,4),(112,150,166,255),np.uint8)
def base(v,dk=1.,old=0):
    o=np.full((H,W,4),(60,80,50,255),np.uint8);o=LB.draw(o,v);o=LA.draw(o,v,clip((v.k-38)/16));o=LO.draw(cv2.addWeighted(o,1-old,TAN,old,0),v,old) if old>0 else o;o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255;return np.ascontiguousarray(o)
_R=180/20037508.342789;PXm=lambda x,y:((x*_R+145)*100,(mer(72)-y*_R)*100)
cc=lambda x,y:PXm(GE['XC']-6270+(500+1.25*x)*5,GE['YC']+6270-(500+1.25*y)*5)       # point on the close-up picture (0-1280)
def KC(*a):return track([(t,*cc(x,y),d) for t,x,y,d in a])
OLD,NOW,LOOP,CUTR,TOWN,ROAD=[np.array(GE[k]) for k in('OLD','NOW','LOOP','CUT','TOWN','ROAD')];BEND=TOWN
IAP=np.vstack([OLD,[(OLD[-1][0]+80,OLD[-1][1]+30),(OLD[0][0]+80,OLD[0][1]-30)]]);NEP=np.vstack([OLD,[(OLD[-1][0]-80,OLD[-1][1]+30),(OLD[0][0]-80,OLD[0][1]-30)]])
near=lambda P,q:int(np.argmin(np.hypot(*(P-np.array(q)).T)));TC=cc(480,640)
def seen(P,v,m=1.1):q=(np.abs(P[:,0]-v.cx)<W*m/v.k)&(np.abs(P[:,1]-v.cy)<H*m/v.k);i=np.flatnonzero(q);return P[i[0]:i[-1]+1] if len(i) else P[:2]
def rnow(c,v,t,w=70,al=1):flow(c,scr(seen(NOW,v),v),t*230,w,WAT,al,130)
def P1(c,s_,q,x,y,t,a,col,m=170):pill(c,s_,q,clip(x,m,W-m),y,t,a,col)
CI,CN=(150,112,8),(160,26,28)
def hook(t,o=0,end=False):
    v=(KC((0,600,690,8.0),(2.95,590,690,6.9)) if not end else KC((o,560,680,6.6),(o+3.0,600,690,7.6)))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.52,mix(6,-3,R(t,o,o+2.9)) if not end else mix(-3,5,R(t,o,o+3)));tint(c,NEP,v,NE,.25);tint(c,IAP,v,IA,.27);rnow(c,v,t,84);f,c=lift(f,c,v,40+6*math.sin(t*3),IA,.36,16);topd(c,.75);capd(c);return f,c,v
def around(t):                                   # 4.65-10.46
    v=KC((4.6,620,690,7.2),(6.4,820,700,10.6),(7.6,560,680,8.2),(10.6,500,650,7.4))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.46,mix(-4,4,R(t,4.6,10.5)));n=S(t,7.5,8.0);tint(c,IAP,v,IA,mix(.44,.22,n));tint(c,NEP,v,NE,.12+.34*n);rnow(c,v,t,66);f,c=lift(f,c,v,30,IA,.36,12)
    x,y=scr([cc(480,650)],v)[0];P1(c,'CARTER LAKE',46,x,y-30,t,4.7,(24,34,54),200)
    if t<7.44:x,y=scr([cc(1130,960)],v)[0];P1(c,'REST OF IOWA',54,x,y,t,5.6,CI,250);x,y=scr([cc(1010,850)],v)[0];P1(c,'MISSOURI RIVER',36,x+30,y-60,t,6.86,(20,90,170),220)
    else:
        for k,(q,a) in enumerate((((120,560),7.95),((800,440),8.25),((250,1010),8.55))):x,y=scr([cc(*q)],v)[0];P1(c,'OMAHA',50,x,y,t,a+.35,CN,150);dot(c,clip(x,150,W-150),y-78,pop(t,a),NE,26)
    topd(c,.7);capd(c);big(c,'THE REST OF IOWA',130,205,t,4.72,7.42,WH);big(c,'ACROSS THE RIVER',130,335,t,6.44,7.42,BLU);big(c,'OTHER 3 SIDES:',150,205,t,7.60,10.48,WH);big(c,'NEBRASKA',180,355,t,9.58,10.48,RDH);return f,c
def loop_(t):                                    # 10.46-13.97: before 1877
    v=KC((10.4,520,690,7.4),(12.0,510,690,6.5),(14.0,560,700,7.6))(t);k=S(t,10.46,10.9);f=base(v,.86,k);c=ctx(f);f,c=tilt(f,c,.44,mix(4,-3,R(t,10.4,14)));u=S(t,10.7,12.2);P=scr(seen(OLD,v),v);j=S(t,12.3,12.9);tint(c,IAP,v,IA,.42*j);tint(c,NEP,v,NE,.26*j);Pa=seen(OLD,v);i_=near(Pa,cc(1205,675));flow(c,scr(Pa[:i_+2],v),t*250,78,WAT,1,130);flow(c,cutline(scr(Pa[i_:],v),max(.03,u)),t*250,78,WAT,1,130)
    x,y=scr([cc(480,650)],v)[0];P1(c,'IOWA',64,x,y,t,12.95,CI);x,y=scr([cc(1010,1090)],v)[0];P1(c,'IOWA',64,x,y,t,13.05,CI);x,y=scr([cc(110,560)],v)[0];P1(c,'NEBRASKA',46,x,y,t,13.2,CN,190);topd(c,.7);capd(c)
    big(c,'THE RIVER',180,215,t,10.58,12.0,WH);big(c,'LOOPED AROUND IT',132,360,t,11.18,12.0,BLU);big(c,'SAME SIDE',170,205,t,12.16,13.99,WH);big(c,'AS IOWA',180,355,t,12.96,13.99,YE);return f,c
_ri=np.random.default_rng(12);ICS=[(_ri.random(),_ri.uniform(-.42,.42),_ri.uniform(.6,1.25),_ri.uniform(0,6.3),_ri.integers(5,8)) for _ in range(170)]
def ice(c,P,t,a,b,fade=0):                       # broken ice drifting in and piling up at the bend
    L=lens(P);jam=.47*L[-1]
    for i,(p,q,s,r,n) in enumerate(ICS):
        g=a-.6+p*(b-a);z=clip((t-g)/1.5)
        if z<=0:continue
        stop=jam*(1-.62*(((i*.6180339887)%1)**1.0));d=mix(-60,stop,1-(1-z)**2)+(fade*L[-1]*.9)
        if d<0:continue
        x,y,h=at(P,d/L[-1]);w=80;x-=math.sin(h)*q*w;y+=math.cos(h)*q*w;k=19*s*(1-fade)
        if k<1.5:continue
        c.new_path()
        for m_ in range(n):an=r+m_*6.283/n;rr=k*(1+.22*math.sin(m_*2.4+r));c.line_to(x+rr*math.cos(an),y+rr*.8*math.sin(an))
        c.close_path();sh=.90+.10*math.sin(r*3);rgb(c,[q_*sh for q_ in ICE],1);c.fill_preserve();c.set_line_width(3);c.set_source_rgba(.25,.45,.62,.9);c.stroke()
def jam(t):                                      # 16.1-21.97
    v=KC((16.0,760,840,5.2),(17.8,690,840,4.7),(18.6,640,850,5.0),(20.3,560,730,6.9),(22.0,560,720,7.2))(t);f=base(v,.84,1);c=ctx(f);f,c=tilt(f,c,.42,mix(-3,4,R(t,16,22)));P=scr(LOOP,v);O=scr(seen(OLD,v),v);cu=S(t,18.0,19.0);w=108 if t<18.6 else mix(108,80,S(t,18.6,20))
    old=1-S(t,19.4,20.6);flow(c,O,t*(120 if t<17.9 else 60),w,mixc((96,150,168),WAT,old),1,140,arr=WH if old>.5 else (150,190,205))
    Q=scr(CUTR,v)
    if t<18.3:
        g=S(t,17.0,18.0);lin(c,Q,16,YE,g*(.6+.4*math.sin(t*16)),20,[22,18],-t*60)
    ice(c,P,t,16.0,17.6,S(t,19.0,20.3)) if t<20.3 else None
    if cu>0:
        q=cutline(Q,cu);lin(c,q,w*1.06,WAT,.95,54);i=near(NOW,CUTR[0])
        if cu>=1:flow(c,scr(seen(NOW,v),v),t*420,w,WAT,1,130)
        else:
            x,y=q[-1];rg=np.random.default_rng(int(t*30))
            for _ in range(26):a=rg.uniform(0,6.3);r=rg.uniform(10,96);c.set_source_rgba(.85,.95,1,.8);c.arc(x+r*math.cos(a),y+r*math.sin(a),rg.uniform(3,11),0,7);c.fill()
    m=S(t,20.5,21.2)
    if m>0:
        a_,b_=scr([cc(560,320),cc(560,1010)],v);e=a_+(b_-a_)*m;arrow(c,tuple(a_),tuple(e),1,YE,20);x,y=(a_+b_)/2;P1(c,'1+ MILE',62,x,y,t,21.0,CI,210)
    topd(c,.7);capd(c);big(c,'HUGE ICE CHUNKS',140,205,t,16.12,16.92,WH);big(c,'THE RIVER JAMS',146,205,t,16.96,17.90,WH);big(c,'SO THE WATER',150,205,t,17.94,18.48,WH);big(c,'SHORTCUT!',190,220,t,18.52,19.56,YE);big(c,'BRAND NEW PATH',142,205,t,19.62,21.99,WH);return f,c
def tug(t):                                      # 21.97-25.74
    v=KC((21.9,520,690,7.0),(25.8,500,690,6.2))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.48,mix(4,-4,R(t,21.9,25.8)));A=t<23.86;tint(c,NEP,v,NE,.42 if A else .24);tint(c,IAP,v,IA,.24 if A else .42);rnow(c,v,t,76);u=S(t,23.82,24.0);col=mixc(NE,IA,u);f,c=lift(f,c,v,40+16*abs(math.sin((t-(22.95 if A else 24.65))*9))*math.exp(-max(0,t-(22.95 if A else 24.65))*3),col,.46,14)
    x,y=scr([cc(480,650)],v)[0];P1(c,'NEBRASKA?' if A else 'IOWA?',56,x,y-40,t,22.0 if A else 23.9,CN if A else CI,230);topd(c,.7);capd(c)
    big(c,'NEBRASKA:',170,205,t,22.02,23.84,RDH);big(c,"IT'S OURS",180,355,t,22.98,23.84,WH);big(c,'IOWA:',190,205,t,23.92,25.76,YE);big(c,"NO, IT'S NOT",160,355,t,24.68,25.76,WH);return f,c
def court(t):                                    # 25.74-28.97: a drawn gavel over the town
    v=KC((25.7,480,690,5.8),(29.0,480,690,6.6))(t);won=t>=27.83;f=base(v,mix(.42,.80,S(t,27.7,27.95)));c=ctx(f);f,c=tilt(f,c,.46,mix(-3,3,R(t,25.7,29)));u=S(t,27.7,27.95);tint(c,IAP,v,IA,.40*u);tint(c,NEP,v,NE,.18*u);rnow(c,v,t,76,.35+.65*u);f,c=lift(f,c,v,34+34*u,mixc((150,150,150),IA,u),.40,8+20*u)
    if won:x,y=scr([cc(480,650)],v)[0];P1(c,'IOWA',84,x,y-70,t,27.95,CI)
    topd(c,.75);capd(c);z=1-S(t,28.0,28.3)
    if z>0:
        hits=(26.92,27.36);an=-46*math.sin(clip((t-25.9)/.55)*math.pi/2)
        for h_ in hits:
            if t>h_-.16:an=mix(-46,0,clip((t-h_+.16)/.16)) if t<h_ else -34*math.sin(clip((t-h_)/.34)*math.pi) if h_==hits[0] else 0
        c.push_group();c.save();c.translate(650,1010);c.set_source_rgba(0,0,0,.5);c.save();c.scale(1,.3);c.arc(-250,330,190,0,7);c.restore();c.fill();gr=C.LinearGradient(-420,0,-80,0);[gr.add_color_stop_rgb(p,*q) for p,q in((0,(.36,.19,.09)),(.4,(.62,.36,.18)),(1,(.28,.14,.07)))];c.rectangle(-410,40,320,52);c.set_source(gr);c.fill();c.rectangle(-440,88,380,26);c.set_source(gr);c.fill()
        c.translate(190,20);c.rotate(math.radians(-an));gr=C.LinearGradient(0,-26,0,26);[gr.add_color_stop_rgb(p,*q) for p,q in((0,(.70,.43,.22)),(1,(.34,.17,.08)))];c.rectangle(-440,-22,540,40);c.set_source(gr);c.fill()
        c.translate(-440,0);gr=C.LinearGradient(-78,0,78,0);[gr.add_color_stop_rgb(p,*q) for p,q in((0,(.38,.20,.10)),(.35,(.76,.48,.25)),(1,(.32,.16,.08)))];c.rectangle(-72,-118,144,138);c.set_source(gr);c.fill()
        for y_ in(-138,-4):c.rectangle(-84,y_,168,24);c.set_source_rgb(.86,.66,.26);c.fill()
        c.restore();c.pop_group_to_source();c.paint_with_alpha(z)
        for h_ in hits:
            q=clip((t-h_)/.35)
            if 0<q<1:c.set_line_width(12*(1-q)+2);c.set_source_rgba(1,.9,.5,1-q);c.arc(400,1050,70+190*q,math.pi,2*math.pi);c.stroke()
    big(c,'ALL THE WAY TO',150,205,t,25.80,26.56,WH);big(c,'SUPREME COURT',150,205,t,26.60,27.80,WH);big(c,'1892',200,365,t,26.92,27.80,YE);big(c,'IOWA WON',200,220,t,27.88,28.99,YE);return f,c
_GR=None
def rule(t):                                     # 28.97-33.96: the rule, drawn simply
    global _GR
    if _GR is None:
        rg=np.random.default_rng(8);n_=sum(cv2.resize(rg.normal(size=(H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for s,a in((120,7),(40,5),(6,3)));_GR=n_
    A=t<31.50;t0=29.44 if A else 32.14;yy=np.arange(-40,H+41,16.);wob=70*np.sin(yy/250.+.6)
    s=S(t,29.40,31.3);lp=430*np.exp(-((yy-820)/170.)**4)
    X0=W/2+130+wob;X1=W/2-170+70*np.sin(yy/250.+1.5);Xs=X0+(X1-X0)*s
    XL=W/2+150+wob*.35-lp;XN=W/2+150+wob*.35
    j=S(t,32.14,32.46);B_=Xs if A else XL
    f=np.zeros((H,W,4),np.uint8);xx=np.arange(W)[None];bb=np.interp(np.arange(H),yy,B_)[:,None];m=np.clip((xx-bb)/6+.5,0,1).astype(np.float32)[...,None];f[...,:3]=((np.float32([78,92,176])*(1-m)+np.float32([62,176,212])*m)*.62+_GR[...,None]).clip(0,255).astype(np.uint8);f[...,3]=255;c=ctx(f)
    pts=lambda X:np.c_[X,yy]
    if A:flow(c,pts(Xs),t*230,120,WAT,1,150)
    else:
        flow(c,pts(XL),t*(230 if j<=0 else 40),mix(120,96,j),mixc(WAT,(110,150,160),j),1-.35*j,150,arr=WH if j<.5 else (170,200,205))
        if j>0:
            i0,i1=np.searchsorted(yy,560),np.searchsorted(yy,1090);Q=pts(XN)[i0:i1];lin(c,cutline(Q,j),124,WAT,1,40)
            if j>=1:Z=np.vstack([pts(XL)[:i0-4],pts(XN)[i0:i1],pts(XL)[i1+4:]]);flow(c,Z,t*330,120,WAT,1,150)
    lin(c,pts(B_),13,WH,1,0,[34,24],0);P1(c,'NEBRASKA',50,(200 if not A or s<.5 else 190),1130 if not A else 640,t,28.9 if A else 31.5,CN,190);P1(c,'IOWA',56,W-150,1130 if not A else 640,t,28.9 if A else 31.5,CI,150)
    x=float(np.interp(1010 if A else 820,yy,B_));P1(c,'BORDER',40,x+(0 if A else 0),1010 if A else 820,t,30.4 if A else 32.78,(24,34,54),150);topd(c,.8);capd(c)
    big(c,'THE RULE:',180,215,t,28.99,29.38,WH);big(c,'MOVES SLOWLY:',150,205,t,29.42,31.48,BLU);big(c,'BORDER MOVES',156,350,t,30.42,31.48,WH);big(c,'JUMPS:',200,205,t,31.84,33.98,BLU);big(c,'BORDER STAYS',156,360,t,32.80,33.98,YE);return f,c
def coin(c,x,y,r=26):
    c.set_source_rgba(0,0,0,.4);c.arc(x+5,y+7,r,0,7);c.fill();c.set_source_rgb(1,.80,.16);c.arc(x,y,r,0,7);c.fill_preserve();c.set_line_width(5);c.set_source_rgb(.62,.40,.02);c.stroke();su,ww,hh=text2('$',int(r*1.25),(130,84,4));c.set_source_surface(su,x-ww/2,y-hh/2);c.paint()
CB=(1010,1080)
def tax(t):                                      # 33.96-39.7
    v=KC((33.9,640,790,7.0),(36.0,740,850,7.6),(39.8,730,850,7.0))(t);f=base(v,.76);c=ctx(f);f,c=tilt(f,c,.44,mix(4,-3,R(t,33.9,39.8)));tint(c,IAP,v,IA,.32);tint(c,NEP,v,NE,.16);rnow(c,v,t,76);f,c=lift(f,c,v,22,IA,.40,10);a,b=scr([cc(520,760),cc(*CB)],v);b=np.array([clip(b[0],0,W-190),b[1]])
    if t>36.2:
        for i in range(9):
            z=(t-36.3-i*.14)/.8
            if 0<z<1:x=mix(a[0],b[0],z);y=mix(a[1],b[1],z)-150*math.sin(math.pi*z);coin(c,x,y,28)
        z=(t-38.3)/1.2
        if 0<z<1:coin(c,mix(b[0],a[0],z),mix(b[1],a[1],z)+110*math.sin(math.pi*z),30)
    P1(c,'COUNCIL BLUFFS',58,b[0],b[1]+16,t,34.4,CI,300);x,y=scr([cc(420,560)],v)[0];P1(c,'CARTER LAKE',46,x,y,t,33.9,(24,34,54),200);topd(c,.7);capd(c)
    big(c,'ITS OWN CITY',160,205,t,34.12,36.22,WH);big(c,'TOOK ITS TAXES',146,205,t,36.30,37.72,YE);big(c,'SENT BACK',170,205,t,37.80,39.72,WH);big(c,'ALMOST NOTHING',140,350,t,38.12,39.72,RDH);return f,c
def leave(t):                                    # 39.7-45.17
    v=KC((39.6,640,790,7.4),(42.0,470,730,7.2),(45.2,440,720,6.6))(t);f=base(v,.76);c=ctx(f);f,c=tilt(f,c,.46,mix(-3,4,R(t,39.6,45.2)));no=S(t,43.8,44.1);tint(c,IAP,v,IA,.22);tint(c,NEP,v,NE,mix(.26,.44,no));rnow(c,v,t,76);f,c=lift(f,c,v,24+34*S(t,41.36,41.6),IA,.42,12);a,b=scr([cc(560,860),cc(*CB)],v);k=S(t,41.36,41.62)
    if k<1:
        m=(a+b)/2;d=b-a;gap=.40*k;[lin(c,np.array([p,p+(m-p)*(1-gap)]),20,WH,1-k*.6,20) for p in(a,b)]
        if 0<k<1:c.set_line_width(10);c.set_source_rgba(1,.85,.3,1-k);c.arc(*m,40+120*k,0,7);c.stroke()
    q=S(t,42.14,42.9);p0,p1=scr([cc(360,640),cc(60,640)],v);sh=0
    if q>0 and t<43.95:arrow(c,tuple(p0),(p0[0]+(max(130,p1[0])-p0[0])*q,p0[1]),1,YE,34)
    x,y=scr([cc(90,480)],v)[0];P1(c,'OMAHA',58,x,y,t,42.0,CN,180);x,y=scr([cc(500,520)],v)[0];P1(c,'CARTER LAKE',46,x,y,t,39.7,(24,34,54),200);topd(c,.7);capd(c)
    s=pop(t,44.32,.2)
    if s>0:c.save();c.translate(W/2,870);c.rotate(-.12);c.scale(s*(1+.25*(1-clip((t-44.32)/.25))),s);c.rectangle(-230,-125,460,250);c.set_source_rgba(.05,.05,.08,.55);c.fill_preserve();c.set_line_width(18);rgb(c,(255,80,66),1);c.stroke();su,ww,hh=text2('NO',210,(255,96,82));c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
    big(c,'THE 1920s',180,205,t,39.86,41.10,WH);big(c,'BROKE AWAY',180,205,t,41.16,42.06,YE);big(c,'JOIN OMAHA?',170,205,t,42.14,43.74,WH);big(c,'OMAHA SAID',170,205,t,43.80,45.19,RDH);return f,c
U1=near(ROAD,cc(453,972))/(len(ROAD)-1);U2=near(ROAD,cc(596,790))/(len(ROAD)-1)
_L=lens(ROAD);U1=_L[near(ROAD,cc(453,971))]/_L[-1];U2=_L[near(ROAD,cc(596,790))]/_L[-1]
def drive(t):                                    # 45.17-53.16
    v=KC((45.0,560,740,7.4),(46.6,500,820,7.4),(48.3,570,740,8.4),(49.2,560,770,7.8),(50.4,540,850,5.4),(51.6,640,680,5.4),(53.3,660,600,6.0))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.42,mix(4,-4,R(t,45,53.3)));tint(c,NEP,v,NE,.26);tint(c,IAP,v,IA,.30);rnow(c,v,t,96);P=scr(ROAD,v);u=float(np.interp(t,[46.2,49.4,50.5,51.3,53.0],[.02,U1-.03,U1+.10,U2-.01,.985]))
    for a_,b_,cl in((0,U1,NE),(U1,U2,IA),(U2,1,NE)):
        n=len(P);L=lens(P)/lens(P)[-1];q=P[(L>=a_)&(L<=b_)];lin(c,P[(L>=a_)&(L<=b_)],16,WH,.45)
        z=P[(L>=a_)&(L<=min(b_,u))];len(z)>1 and lin(c,z,24,cl,1,30)
    x,y,a=at(P,u)
    x_,y_=scr([cc(195,1128)],v)[0];P1(c,'DOWNTOWN OMAHA',42,x_+40,y_+70,t,46.6,(24,34,54),278) if t<51.3 else 0;x_,y_=scr([cc(905,480)],v)[0];P1(c,'AIRPORT',50,x_+60,y_,t,48.0,(24,34,54),150)
    q0=scr([ROAD[near(ROAD,cc(453,971))],ROAD[near(ROAD,cc(596,790))]],v)
    for (x_,y_),a0,s_,cl in((q0[0],50.30,'ENTER IOWA',CI),(q0[1],51.62,'ENTER NEBRASKA',CN)):dot(c,x_,y_,pop(t,a0-.1),WH,20);P1(c,s_,46,x_+(-250 if cl==CI else 250),y_-(50 if cl==CI else -20),t,a0,cl,235)
    car(c,x,y,a,1.35);topd(c,.7);capd(c)
    big(c,'SO TODAY',180,215,t,45.24,46.06,WH);big(c,'DRIVING TO THE',144,205,t,46.10,48.02,WH);big(c,'OMAHA AIRPORT',150,345,t,47.30,48.02,YE) if 0 else 0;big(c,'OMAHA AIRPORT',150,205,t,48.06,49.24,YE);big(c,'NEBRASKA',180,215,t,49.30,50.24,RDH);big(c,'IOWA',230,225,t,50.30,51.40,YE);big(c,'NEBRASKA AGAIN',142,205,t,51.62,53.18,RDH);return f,c
def scene(t):
    if t<2.91:
        f,c,v=hook(t);x,y=scr([cc(480,650)],v)[0];P1(c,'IOWA',60,x,y-50,t,-1,CI);x,y=scr([cc(1130,960)],v)[0];P1(c,'IOWA',60,x,y,t,-1,CI,150);x,y=scr([cc(110,985)],v)[0];P1(c,'NEBRASKA',44,x,y,t,-1,CN,180)
        big(c,'THIS TOWN',180,205,t,-.3,1.22,WH);big(c,'IS IN IOWA',180,355,t,-.3,1.22,YE);big(c,'WRONG SIDE',180,205,t,1.30,2.93,RDH);big(c,'OF THE RIVER',160,350,t,2.12,2.93,WH);return f,c
    if t<4.65:f,c=photo('ph_lake',t,2.91,4.65,'REAL PHOTO: CARTER LAKE',.62,.55,1.0,1.14);big(c,'CARTER LAKE',170,210,t,3.62,4.67,YE);big(c,"IT'S CALLED",160,205,t,2.96,3.58,WH);return f,c
    if t<10.46:return around(t)
    if t<13.97:return loop_(t)
    if t<16.10:f,c=photo('ph_ice',t,13.97,16.10,'EXAMPLE: ST. LOUIS ICE JAM, 1887',.60,.6,1.0,1.18);big(c,'1877',250,235,t,14.60,16.12,YE);big(c,'THEN',220,225,t,14.02,14.56,WH);return f,c
    if t<21.97:return jam(t)
    if t<25.74:return tug(t)
    if t<28.97:return court(t)
    if t<33.96:return rule(t)
    if t<39.70:return tax(t)
    if t<45.17:return leave(t)
    if t<53.16:return drive(t)
    f,c,v=hook(t,53.16,True);x,y=scr([cc(480,650)],v)[0];P1(c,'IOWA',60,x,y-50,t,50,CI);x,y=scr([cc(1130,960)],v)[0];P1(c,'IOWA',60,x,y,t,50,CI,150);x,y=scr([cc(110,985)],v)[0];P1(c,'NEBRASKA',44,x,y,t,50,CN,180);big(c,'AND YOU NEVER',150,205,t,53.20,60,WH);big(c,'CROSS THE RIVER',140,345,t,53.76,60,BLU);return f,c
##SUBS##
CUT=[2.91,4.65,10.46,13.97,16.10,21.97,25.74,28.97,33.96,39.70,45.17,53.16]
