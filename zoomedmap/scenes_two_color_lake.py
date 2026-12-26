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
P_={n:pic4(n) for n in('ph_train','ph_shrimp','nasa')};PB={}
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

GG=json.load(open('geo19.json'));PKC=(236,120,196);TEC=(20,130,175);NV=(24,34,54);BRN=(120,84,40);SALT=(250,250,246);PNL=(150,40,110);BLL=(8,92,140)
class ML(Layer):
    def __init__(s,n):super().__init__(n,(-100,-99,40,41),1);s.x0,s.y0,s.x1,s.y1=GG['X0'],GG['Y0'],GG['X0']+GG['w']/GG['Z'],GG['Y0']+GG['h']/GG['Z']
MP,MB,MO=ML('L_pink'),ML('L_blue'),ML('L_old')
def mp(v,dk=.96,blue=0,old=0):
    o=MP.draw(np.full((H,W,4),(120,140,150,255),np.uint8),v)
    if blue>0:o=MB.draw(o,v,blue)
    if old>0:o=MO.draw(o,v,old)
    o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255;return np.ascontiguousarray(o)
RAIL=np.array([(940,1498),(1230,1524),(1300,1524),(1350,1524),(1455,1527),(1518,1527),(1533,1521),(1640,1522),(1740,1525),(1825,1529),(1845,1536),(1885,1538),(1930,1534),(2010,1520),(2090,1500),(2180,1480),(2260,1450)],float)
WALL=RAIL[4:11];GAPP=(1562,1521.5)
def sm(P,n=160):
    P=np.array(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,L[-1],n);Q=np.c_[np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1])];k=np.hanning(15)[1:-1];k/=k.sum();q=np.pad(Q,((6,6),(0,0)),'reflect',reflect_type='odd');return np.c_[np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')]
BEAR=sm([(2400,440),(2350,620),(2420,800),(2424,919),(2330,1000),(2201,1066),(2130,1220),(2085,1380),(2060,1500),(2030,1590)]);WEB=sm([(2850,1690),(2688,1678),(2620,1600),(2590,1500),(2452,1430),(2340,1560),(2270,1700),(2170,1760)]);JOR=sm([(2700,2960),(2690,2700),(2700,2450),(2618,2194),(2540,2130),(2440,2090),(2400,1950),(2330,1830),(2230,1800),(2130,1830)])
def base_(t,K,dk=.96,ti=.22,rot=(0,0,0,1),**k):
    v=track(K)(t);f=mp(v,dk,**k);c=ctx(f);f,c=tilt(f,c,ti,mix(rot[0],rot[1],R(t,rot[2],rot[3])));return f,c,v
def xy(v,p):return scr([p],v)[0]
def top(c):topd(c,.72);capd(c)
def train(c,x,y,s,n=4,t=0,flip=False):            # side view
    c.save();c.translate(x,y);c.scale(-s if flip else s,s)
    for i in range(n):
        X=-i*172;lo=i==0;c.set_source_rgb(*((.16,.18,.22) if lo else (.80,.32,.20) if i%2 else (.88,.70,.30)));c.rectangle(X-78,-74 if lo else -84,156,58 if lo else 68);c.fill()
        if lo:c.rectangle(X-78,-112,58,44);c.fill();c.rectangle(X+40,-108,20,36);c.fill();c.set_source_rgb(1,.86,.4);c.arc(X+78,-50,9,0,7);c.fill()
        c.set_source_rgb(.08,.09,.11)
        for q in(-50,0,50):c.arc(X+q,-10,14,0,7);c.fill()
        c.rectangle(X-94,-24,20,7);c.fill()
    c.restore()
    if t:
        for j in range(6):
            u=(t*1.3+j/6)%1;c.set_source_rgba(.92,.94,.97,.6*(1-u));c.arc(x+(50-u*190)*s*(-1 if flip else 1),y-(120+u*80)*s,(14+30*u)*s,0,7);c.fill()
WY,BY=760,1190                                    # water line, lake bed
def sect(t,l=PKC,r=TEC,z=1.,zx=540):              # side view of the lake, north left, south right
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,WY);[g.add_color_stop_rgb(p,*q) for p,q in((0,(.10,.24,.44)),(.6,(.36,.62,.82)),(1,(.86,.90,.90)))];c.set_source(g);c.paint()
    if z!=1:c.translate(zx,900);c.scale(z,z);c.translate(-zx,-900)
    c.set_source_rgb(.40,.42,.52);c.move_to(-200,WY);[c.line_to(x,WY-60-46*abs(math.sin(x*.0061+1))-22*math.sin(x*.019)) for x in range(-200,1300,24)];c.line_to(1300,WY);c.close_path();c.fill()
    for x0,x1,col in((-300,540,l),(540,1400,r)):
        g=C.LinearGradient(0,WY,0,BY);g.add_color_stop_rgb(0,*[min(1,q/255*1.10) for q in col]);g.add_color_stop_rgb(1,*[q/255*.52 for q in col]);c.set_source(g);c.move_to(x0,BY+40);c.line_to(x0,WY)
        for x in range(x0,x1+1,20):c.line_to(x,WY+5*math.sin(x*.03+t*3)*(min(1,abs(x-540)/60)))
        c.line_to(x1,BY+40);c.close_path();c.fill()
    c.set_source_rgba(1,1,1,.55);c.set_line_width(5);[c.line_to(x,WY+5*math.sin(x*.03+t*3)) for x in range(-200,1300,20)];c.stroke()
    g=C.LinearGradient(0,BY,0,H);g.add_color_stop_rgb(0,.62,.52,.40);g.add_color_stop_rgb(1,.20,.15,.11);c.set_source(g);c.move_to(-300,H+300);c.line_to(-300,BY);[c.line_to(x,BY+10*math.sin(x*.012)) for x in range(-300,1400,30)];c.line_to(1400,H+300);c.close_path();c.fill();return f,c
def rail_(c,y=640):
    c.set_source_rgb(.25,.17,.10);c.rectangle(-300,y,1800,26);c.fill();c.set_source_rgb(.62,.64,.68);c.rectangle(-300,y-7,1800,8);c.fill()
def trestle(c,al=1):
    c.push_group();c.set_source_rgb(.36,.23,.13)
    for x in range(-60,1200,105):c.rectangle(x-11,640,22,BY-630);c.fill();c.set_line_width(9);c.move_to(x,680);c.line_to(x+105,820);c.stroke();c.move_to(x+105,680);c.line_to(x,820);c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(al)
_rk=np.random.default_rng(9);RK_=[]
for iy in range(13):
    hw=112+iy*13.5
    for ix in np.arange(-hw,hw+1,44):RK_.append((540+ix+_rk.uniform(-9,9),BY-8-(12-iy)*41+_rk.uniform(-7,7) if 0 else 690+iy*41+_rk.uniform(-7,7),_rk.uniform(24,36),_rk.uniform(0,6.3),_rk.uniform(.42,.70)))
RK_.sort(key=lambda r:-r[1])
def stone(c,x,y,r,a,g,tint=(1,.95,.86)):
    c.new_path();[c.line_to(x+r*(1+.18*math.sin(i*2.3+a))*math.cos(a+i*1.047),y+r*.86*(1+.18*math.sin(i*2.3+a))*math.sin(a+i*1.047)) for i in range(6)];c.close_path();c.set_source_rgb(*[g*q for q in tint]);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(*[g*q*.55 for q in tint]);c.stroke()
def rocks(c,t,a,b):
    n=len(RK_)
    for i,(x,y,r,an,g) in enumerate(RK_):
        z=clip((t-(a+(b-a)*i/n))/.32);
        if z>0:stone(c,x,mix(560,y,z*z),r,an,g)
def warr(c,x0,y,x1,col,t,al=1,n=3,w=17):           # moving water arrows, side view
    L=x1-x0;d=1 if L>0 else -1
    for i in range(n):
        u=(t*.55+i/n)%1;x=x0+L*u;a=al*math.sin(math.pi*u)
        if a>.05:c.push_group();arrow(c,(x-d*62,y),(x+d*62,y),1,col,w);c.pop_group_to_source();c.paint_with_alpha(a)
def crystal(c,x,y,r,al=1):
    c.save();c.translate(x,y);c.rotate(.5);c.set_source_rgba(1,1,1,.95*al);c.rectangle(-r,-r,2*r,2*r);c.fill();c.set_source_rgba(.70,.76,.86,al);c.rectangle(-r*.1,-r*.1,r*1.1,r*1.1);c.fill();c.restore()
NAX,NAY=1900,1199
def nasa(t,K,rot):                               # the real NASA photo; K = (t, cx, cy, width shown)
    ks=[k[0] for k in K];u=S(t,K[0][0],K[-1][0])*.4+R(t,K[0][0],K[-1][0])*.6;cx,cy,wd=[mix(K[0][i],K[1][i],u) for i in(1,2,3)];a=mix(rot[0],rot[1],u);k=W/wd;M=cv2.getRotationMatrix2D((cx,cy),a,k);M[0,2]+=W/2-cx;M[1,2]+=CYN-cy
    f=cv2.warpAffine(P_['nasa'],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;f=np.ascontiguousarray(f);return f,ctx(f),lambda x,y:tuple(M@np.array([x,y,1.]))
CYN=800
NL=[(1180,1222),(1520,1222),(1560,1206),(2480,1208),(2540,1226),(2690,1226)]
def hook(t):
    f,c,q=nasa(t,((0,1930,1215,880),(2.62,1900,1195,1060)),(-5,1.5));P=[q(*p) for p in NL];z=S(t,.05,.9);lin(c,cutline(P,z),11,WH,1,30)
    top(c);y=q(1900,900)[1];P1(c,'PINK',64,300,q(1700,1060)[1]-20,t,2.0,PNL,150);P1(c,'BLUE',64,780,q(1900,1400)[1]+30,t,1.55,BLL,150)
    big(c,'THIS IS',170,205,t,-.3,1.0,WH);big(c,'ONE LAKE',190,355,t,-.3,1.0,YE);big(c,'WHY IS HALF',160,205,t,1.04,2.64,WH);big(c,'OF IT PINK?',170,350,t,1.6,2.64,(255,150,215));return f,c
def globe(t):                                    # 2.62-4.66
    v=GC((2.6,-100,38,900),(3.5,-111.5,40.0,2300),(4.7,-112.3,41.0,7600))(t);f,c=earth(v);states(c,v,.45,3);area(c,v,SG['Utah'],MA,.42*(1-S(t,3.9,4.5)),6,.95);x,y=v.fwd([(-111.7,39.0)])[0];P1(c,'UTAH',64,x,y,t,3.0,CY_,150) if t<4.0 else None
    top(c);big(c,'GREAT SALT LAKE',142,205,t,2.86,4.68,YE);big(c,'UTAH',190,350,t,3.94,4.68,WH);return f,c
def mtrain(c,v,u,s=1.):
    P=scr(RAIL,v);L=lens(P)
    for i in range(5):
        d=u*L[-1]-i*44*s
        if d<0:continue
        x,y,a=at(P,d/L[-1]);c.save();c.translate(x,y);c.rotate(a);c.set_source_rgba(0,0,0,.5);c.rectangle(-21*s+3,-11*s+5,42*s,24*s);c.fill();c.set_source_rgb(*((.95,.80,.16) if i==0 else (.86,.20,.16)));c.rectangle(-20*s,-12*s,39*s,24*s);c.fill();c.set_source_rgba(1,1,1,.8);c.rectangle(-14*s,-4*s,26*s,7*s);c.fill();c.restore()
def railm(t):                                    # 4.66-6.5
    f,c,v=base_(t,((4.6,1720,1560,1500),(6.6,1660,1500,1000)),rot=(-3,2,4.6,6.6));lin(c,cutline(scr(RAIL,v),S(t,4.72,5.5)),12,WH,1,24);mtrain(c,v,mix(.30,.72,R(t,5.3,6.6)),1.5) if t>5.3 else None;top(c)
    big(c,'THAT STRAIGHT LINE',140,205,t,4.68,5.60,WH);big(c,"IT'S A RAILROAD",150,205,t,5.62,6.54,YE);return f,c
def mix_(t):                                     # 10.0-13.0
    k=mix(1.0,1.10,R(t,9.98,13.05));f,c=sect(t,TEC,TEC,k);warr(c,120,880,960,WH,t,S(t,10.2,10.5));warr(c,960,1040,120,(150,225,255),t+.3,S(t,10.7,11.0));trestle(c);rail_(c);train(c,mix(380,1240,R(t,9.98,13.05)),634,.86,5,t);c.identity_matrix();top(c)
    big(c,'WATER FLOWED',160,205,t,10.0,11.64,WH);big(c,'UNDERNEATH',170,350,t,11.12,11.64,(140,215,255));big(c,'THE WHOLE LAKE',150,205,t,11.72,13.06,WH);big(c,'COULD MIX',185,350,t,12.32,13.10,(140,215,255));return f,c
def wall_(t):                                    # 13.0-16.78
    k=mix(1.0,1.12,R(t,13.0,16.8));f,c=sect(t,TEC,TEC,k);d=1-S(t,13.9,14.7);trestle(c,.15+.85*d);rocks(c,t,14.0,16.15);rail_(c)
    if t>15.9:train(c,mix(-200,900,R(t,15.9,17.4)),634,.86,5,t)
    c.identity_matrix();top(c);big(c,'BUT IN',180,205,t,12.98,13.42,WH);big(c,'1959',260,245,t,13.44,14.86,YE);big(c,'REPLACED BY',160,205,t,14.90,16.8,WH);big(c,'A WALL OF ROCK',150,345,t,15.98,16.8,YE);return f,c
def long_(t):                                    # 16.78-18.4
    f,c,v=base_(t,((16.7,1640,1500,760),(18.5,1640,1500,1000)),blue=1,rot=(2,-2,16.7,18.5));u=S(t,16.85,17.8);P=scr(WALL,v);lin(c,cutline(P,u),20,(225,205,170),1,34);a,b=P[0],P[-1]
    for q_ in(a,b):dot(c,*q_,pop(t,16.85 if q_ is a else 17.7),YE,26)
    top(c);big(c,'ALMOST',170,205,t,16.82,18.45,WH);big(c,'20 MILES',210,365,t,17.14,18.45,YE);return f,c
def pmap(c,v,n=1,s=1,t=0,a=0):
    x,y=xy(v,(1560,1250));P1(c,'NORTH',56,x,y,t,a,PNL,170) if n else 0;x,y=xy(v,(2000,1960));P1(c,'SOUTH',56,x,y,t,a,BLL,170) if s else 0
def rivers(t):                                   # 18.4-23.1
    f,c,v=base_(t,((18.3,1960,1590,1440),(20.6,2030,1600,1500),(23.2,1700,1330,1180)),blue=1,rot=(-2,3,18.3,23.2));P=scr(RAIL,v);lin(c,scr(WALL,v),15,(235,215,180),1,20)
    for i,(Q,n,p,a) in enumerate(((BEAR,'BEAR',(2235,1230),18.56),(WEB,'WEBER',(2560,1610),18.85),(JOR,'JORDAN',(2590,2330),19.12))):
        u=S(t,a,a+1.0);q=scr(Q,v)
        if u>0:flow(c,cutline(q,u),t*260,34,(60,190,255),1,90,s=1.15);x,y=xy(v,p);P1(c,n,44,x,y,t,a+.15,BLL,130) if t<21.6 else None
    x,y=xy(v,(1950,1900));P1(c,'SOUTH',58,x,y,t,20.08,BLL,170);x,y=xy(v,(1560,1270));P1(c,'NORTH',62,x,y,t,20.95,(24,34,54),170)
    top(c);big(c,'3 BIG RIVERS',165,205,t,18.56,20.04,WH);big(c,'ALL GO SOUTH',155,205,t,20.08,20.9,(140,215,255));big(c,'THE NORTH GETS',150,205,t,21.0,23.12,WH);big(c,'NO FRESH WATER',150,345,t,22.06,23.12,RDH) if 0 else big(c,'ALMOST NONE',170,350,t,21.76,23.12,RDH);return f,c
_rc=np.random.default_rng(21);CRY=[(_rc.uniform(-40,470),_rc.uniform(0,1),_rc.uniform(9,17)) for _ in range(120)]
def evap(t):                                     # 23.1-26.1
    dr=S(t,23.3,26.0);l=mixc(TEC,PKC,.55*S(t,24.4,26));k=mix(1.05,1.16,R(t,23.1,26.1));f,c=sect(t,l,TEC,k,360)
    c.set_source_rgba(0,0,0,0);rocks(c,99,0,1);rail_(c)
    for i in range(16):
        u=(t*.42+i*.137)%1;x=30+(i*83)%420;a=math.sin(math.pi*u)*S(t,23.2,23.6);c.set_line_width(11);c.set_source_rgba(1,1,1,.75*a);c.set_line_cap(C.LINE_CAP_ROUND)
        for j in range(9):
            yy_=WY-20-u*330-j*13;c.line_to(x+15*math.sin(j*.8+t*4+i),yy_)
        c.stroke()
    n=int(len(CRY)*S(t,24.5,25.9))
    for i,(x,h_,r) in enumerate(CRY[:n]):crystal(c,x-20,BY-4-h_*44-(1-clip((t-24.5-i/len(CRY)*1.3)/.4))*260,r)
    c.identity_matrix();P1(c,'NORTH',54,250,930,t,23.2,PNL,150);P1(c,'SOUTH',54,850,930,t,23.2,BLL,150);top(c);big(c,'WATER',190,205,t,23.14,24.54,WH);big(c,'EVAPORATES',170,360,t,23.68,24.54,(140,215,255));big(c,'SALT',210,215,t,24.58,26.15,WH);big(c,'STAYS BEHIND',155,365,t,25.2,26.15,YE);return f,c
def ten(t):                                      # 26.1-28.8: one crystal against ten
    f,c,v=base_(t,((26.0,1560,1250,900),(28.9,1580,1260,700)),dk=.62,rot=(1,-2,26,28.9));top(c)
    def pile(x,n,a,lb,col):
        for i in range(n):
            p=pop(t,a+i*.075,.18)
            if p>0:q=i%2 if n>1 else .5;crystal(c,x+(q-.5)*(118 if n>1 else 0),1055-(i//2)*112,46*p)
        P1(c,lb,48,x,1160,t,a-.05,col,190)
    pile(270,1,26.35,'OCEAN',BLL);pile(750,10,26.95,'NORTH SIDE',PNL);big(c,'THE NORTH',170,205,t,26.18,26.84,(255,150,215));big(c,'10X SALTIER',175,205,t,26.88,28.9,YE);big(c,'THAN THE OCEAN',150,345,t,28.0,28.9,WH);return f,c
_rm=np.random.default_rng(31);MIC=[(_rm.uniform(-60,W+60),_rm.uniform(300,1330),_rm.uniform(.55,1.25),_rm.uniform(0,6.3),_rm.uniform(0,1)) for _ in range(150)]
def microbes(t):                                 # 31.95-33.46
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);u=R(t,31.95,33.5);g=C.RadialGradient(540,800,100,540,800,1150);A,B=mixc((20,110,150),(170,70,130),S(t,32.2,33.3)),mixc((6,44,72),(70,20,60),S(t,32.2,33.3));g.add_color_stop_rgb(0,*[q/255 for q in A]);g.add_color_stop_rgb(1,*[q/255 for q in B]);c.set_source(g);c.paint();c.translate(540,800);z=1.25-.25*u;c.scale(z,z);c.translate(-540,-800)
    for i,(x,y,s,a,b) in enumerate(MIC):
        p=pop(t,31.75+b*1.15,.3)
        if p<=0:continue
        c.save();c.translate(x+26*math.sin(t*1.7+i),y+22*math.cos(t*1.4+i*2));c.rotate(a+.5*math.sin(t+i));c.scale(s*p,s*p);c.set_line_cap(C.LINE_CAP_ROUND)
        c.set_line_width(5);c.set_source_rgba(1,.8,.93,.7)
        for q in(-10,10):c.move_to(-60,q*.5);c.curve_to(-85,q*2+8*math.sin(t*9+i),-105,q-8*math.sin(t*9+i),-130,q*2);c.stroke()
        for w_,cl in((58,(.62,.12,.38)),(46,(.96,.42,.70)),(18,(1,.72,.88))):c.set_line_width(w_);c.set_source_rgb(*cl);c.move_to(-44,0 if w_>20 else -9);c.line_to(44,0 if w_>20 else -9);c.stroke()
        c.restore()
    c.identity_matrix();top(c);P1(c,'ILLUSTRATION: SALT-LOVING MICROBES',36,W/2,1190,t,31.9,NV,400);big(c,'BUT SOME MICROBES',140,205,t,32.02,33.5,WH);big(c,'LOVE IT',210,360,t,32.88,33.5,(255,150,215));return f,c
def turn(t):                                     # 33.46-35.45: the north turns pink
    f,c,v=base_(t,((33.4,1600,1300,900),(35.5,1700,1500,1400)),blue=.62*(1-S(t,33.8,34.8)),rot=(-2,2,33.4,35.5));lin(c,scr(WALL,v),14,(235,215,180),1,20);top(c);big(c,'PACKED WITH',165,205,t,33.50,35.48,WH);big(c,'PINK PIGMENT',165,350,t,34.48,35.48,(255,150,215));return f,c
def twist(t):                                    # 35.45-38.5
    f,c,v=base_(t,((35.4,1650,1540,1400),(36.5,1640,1522,900),(38.6,1640,1518,700)),dk=mix(.96,.80,S(t,36.4,36.8)),rot=(3,-3,35.4,38.6));g=S(t,36.5,36.9);w_=mix(14,22,g);lin(c,scr(WALL,v),w_,mixc((235,215,180),YE,g),1,20+46*g*(1+.3*math.sin(t*7)));top(c);big(c,'THE TWIST:',185,215,t,35.56,36.5,YE);big(c,'THAT WALL',170,205,t,36.54,38.56,WH);big(c,'HELPS THE LAKE',152,345,t,37.3,38.56,(130,240,160));return f,c
OLDC=[np.array(q,float) for q in json.load(open('old19.json'))]
def shrink(t):                                   # 38.5-39.85
    f,c,v=base_(t,((38.4,1800,1610,1520),(40.0,1800,1610,1430)),old=1-S(t,39.05,39.65),rot=(-1,1,38.4,40));[lin(c,scr(q,v),7,WH,.9,0,[20,14]) for q in OLDC];lin(c,scr(WALL,v),10,(235,215,180),1,14);top(c);big(c,'THE LAKE IS',165,205,t,38.6,39.9,WH);big(c,'SHRINKING',185,355,t,39.12,39.9,RDH);return f,c
def leak(t):                                     # 39.85-41.8: salt leaks to the blue side
    f,c,v=base_(t,((39.8,1640,1580,900),(41.95,1640,1600,780)),rot=(2,-1,39.8,42));lin(c,scr(WALL,v),16,(235,215,180),1,20);G_=xy(v,GAPP);kk=v.k;c.set_source_rgb(*[q/255 for q in PKC]);c.arc(*G_,15,0,7);c.fill()
    for i in range(90):
        u=((t-39.6)*.55+i*.6180339)%1.
        if (t-39.6)*.55<i/90*.9-0 and u>(t-39.6)*.55:continue
        a=(((i*.7548)%1)-.38)*2.0;p=(GAPP[0]+math.sin(a)*u*210-(1-u)*math.sin(a*3+i)*10,GAPP[1]+(math.cos(a)*u*205 if u>.14 else (u-.14)*500));x,y=xy(v,p);crystal(c,x,y,10+5*((i*37)%7)/7,math.sin(math.pi*min(1,u*1.02)))
    top(c);P1(c,'SALT GETS IN',50,G_[0]+20,G_[1]-86,t,40.0,NV,200);big(c,'THE BLUE SIDE',155,205,t,40.02,42.3,(140,215,255));big(c,'TOO SALTY',185,355,t,41.12,42.3,RDH);return f,c
_rb=np.random.default_rng(17);BD=[(_rb.uniform(-.2,1.2),_rb.uniform(520,1220),_rb.uniform(.5,1.35),_rb.uniform(0,6.3),_rb.uniform(.8,1.25)) for _ in range(95)]
def birds(t):                                    # 42.3-44.7
    f,c,v=base_(t,((42.2,1990,2000,1100),(44.8,1900,1840,1300)),rot=(-3,3,42.2,44.8))
    for x,y,s,p,sp in sorted(BD,key=lambda b:b[2]):
        X=(((x+.2+(t-42.2)*.17*sp)%1.4)-.2)*W;Y=y+20*math.sin(t*1.3+p)-40*(t-42.2);w_=math.sin(t*11*sp+p);
        for dx,dy,cl in((14,46,(0,0,0,.28)),(0,0,(1,1,1,1))):
            c.save();c.translate(X+dx*s,Y+dy*s);c.scale(s,s);c.set_source_rgba(*cl);c.new_path();c.move_to(-6,0);c.curve_to(-26,-20-16*w_,-54,-18-26*w_,-80,-4-34*w_);c.curve_to(-52,-4-20*w_,-28,2-8*w_,0,13);c.curve_to(28,2-8*w_,52,-4-20*w_,80,-4-34*w_);c.curve_to(54,-18-26*w_,26,-20-16*w_,6,0);c.close_path();c.fill();c.save();c.scale(.42,1);c.arc(0,4,19,0,7);c.restore();c.fill();c.restore()
    top(c);big(c,'MILLIONS',195,210,t,42.64,44.72,YE);big(c,'OF BIRDS',190,365,t,43.12,44.72,WH);return f,c
def gap(t):                                      # 44.7-50.76
    if t<46.12:
        f,c,v=base_(t,((44.6,1600,1530,520),(46.2,1562,1523,190)),dk=.92,rot=(-3,0,44.6,46.2));lin(c,scr(WALL,v),20,(235,215,180),1,20);x,y=xy(v,GAPP);p=pop(t,44.9);c.set_line_width(14);rgb(c,YE,1);c.arc(x,y,70*p+4*math.sin(t*8),0,7);c.stroke();P1(c,'A GAP IN THE WALL',52,x+30,y+134,t,45.0,NV,280);top(c);big(c,'SO IN',180,205,t,44.74,45.02,WH);big(c,'2022',260,245,t,45.06,46.2,YE);return f,c
    k=mix(1.0,1.10,R(t,46.1,50.8));f,c=sect(t,PKC,TEC,k);u=S(t,46.6,47.9);ho=S(t,48.7,49.0)
    top_=BY-20-u*230                              # barrier of stones on the bed of the gap
    warr(c,900,WY+62,180,(160,230,255),t,.95,3,15)                                      # fresher water still slides north on top
    for i in range(46):                           # salty water creeps south along the bottom, then is held
        z=(i*.6180339)%1;y=BY-30-z*165;u0=((t-45.0)*.34+i*.271)%1;x=60+u0*900;lim=430-(BY-y)*.12
        if u>.1 and x>lim:
            if y>top_-10:x=lim-((i*53)%300)*.9
        crystal(c,x,y+6*math.sin(t*3+i),11+4*z)
    for i,(x,y,r,a,g_) in enumerate(RK_):
        yy_=y-(690-0);h_=BY-10-(1182-y)*1.0
        if y>1182-250*u:stone(c,540+(x-540)*.62,y,r,a,g_+.05,(1.12,.96,.62))
    c.set_source_rgb(.50,.51,.55);[ (c.rectangle(x,640,44,BY-640),c.fill()) for x in(-20,1056)];rail_(c);c.identity_matrix()
    P1(c,'PINK SIDE',50,215,560,t,46.2,PNL,170);P1(c,'BLUE SIDE',50,865,560,t,46.2,BLL,170);x=540;P1(c,'BARRIER',50,x,int(900-60*u)+130,t,47.05,CY_,160) if t<48.6 else None
    top(c);big(c,'UTAH RAISED',165,205,t,46.14,48.86,WH);big(c,'A BARRIER',185,355,t,47.04,48.86,YE);big(c,'SALT TRAPPED',160,205,t,48.86,50.8,WH);big(c,'ON THE PINK SIDE',145,345,t,49.92,50.8,(255,150,215));return f,c
def end(t):                                      # 50.76-54.9
    f,c,q=nasa(t,((50.7,1900,1190,1100),(54.95,1930,1215,890)),(2,-4.5));P=[q(*p) for p in NL];g=S(t,53.0,53.5);lin(c,P,mix(11,16,g),mixc(WH,YE,g),1,30+30*g)
    if t>53.2:P1(c,'STILL ALIVE',92,470,q(1900,1400)[1]+30,t,53.95,(18,120,62),340)
    top(c);big(c,'THE WALL THAT',155,205,t,50.78,52.98,WH);big(c,'SPLIT THIS LAKE',150,340,t,51.44,52.98,RDH);big(c,'KEEPS HALF',175,205,t,53.04,60,WH);big(c,'OF IT ALIVE',175,355,t,53.84,60,(130,240,160));return f,c
def scene(t):
    if t<2.62:return hook(t)
    if t<4.66:return globe(t)
    if t<6.5:return railm(t)
    if t<9.98:
        f,c=photo('ph_train',t,6.5,9.98,'REAL PHOTO, PRINTED IN 1923',.12,.55,1.0,1.22);big(c,'100 YEARS AGO',155,205,t,6.62,7.8,YE);big(c,'TRAINS CROSSED',150,205,t,7.84,8.92,WH);big(c,'ON A WOODEN',160,205,t,8.96,10.0,WH);big(c,'BRIDGE',200,360,t,9.4,10.0,YE);return f,c
    if t<13.04:return mix_(t)
    if t<16.78:return wall_(t)
    if t<18.42:return long_(t)
    if t<23.12:return rivers(t)
    if t<26.12:return evap(t)
    if t<28.86:return ten(t)
    if t<31.95:
        f,c=photo('ph_shrimp',t,28.86,31.95,'REAL PHOTO: BRINE SHRIMP',.5,.5,1.0,1.18);cross(c,W/2,860,pop(t,29.4,.22)*(1-S(t,30.0,30.2)),170);big(c,'TOO SALTY',185,210,t,28.90,31.0,RDH);big(c,'EVEN FOR',170,360,t,29.92,31.0,WH);big(c,'BRINE SHRIMP',165,205,t,31.04,31.98,YE);return f,c
    if t<33.46:return microbes(t)
    if t<35.46:return turn(t)
    if t<38.52:return twist(t)
    if t<39.85:return shrink(t)
    if t<42.25:return leak(t)
    if t<44.68:return birds(t)
    if t<50.76:return gap(t)
    return end(t)
##SUBS##
CUT=[2.62,4.66,6.5,9.98,13.04,16.78,18.42,23.12,26.12,28.86,31.95,33.46,35.46,38.52,39.85,42.25,44.68,46.12,50.76]
