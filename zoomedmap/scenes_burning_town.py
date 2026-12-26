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
P_={n:pic4(n) for n in('ph_smoke','ph_crack','ph_empty','ph_trench','ph_fire')};PB={}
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
def pyr(t):T=cv2.imread(t);h,w=T.shape[:2];return [np.ascontiguousarray(T),np.ascontiguousarray(cv2.resize(T,(w//2,h//2),interpolation=cv2.INTER_AREA)),np.ascontiguousarray(cv2.resize(T,(w//4,h//4),interpolation=cv2.INTER_AREA))]
TN,TW=pyr('TN.png'),pyr('TW.png');HZ=np.load('H.npy');MK=np.load('MK.npy').astype(np.float32)
RDH=(255,140,122);NV=(24,34,54);HI=(255,206,60);LOP=(8,92,140);RDP=(170,26,28);GRP=(18,120,62);GRH=(130,240,160);BLH=(140,215,255);HAZE=(196,204,206);ZS=1.;BRP=(150,96,8);FIR=(255,150,50)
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
def cg(t,*K):                                    # K: (t, look x, look y, distance, side step, height, lens, screen y of the look point)
    T=[k[0] for k in K];A=np.array([k[1:] for k in K],float);A[:,2]=np.log(A[:,2]);i=int(clip(np.searchsorted(T,t,'right')-1,0,len(K)-2));n=len(K);h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):
        if j==0:return (A[1]-A[0])/(T[1]-T[0])*.7
        if j==n-1:return (A[-1]-A[-2])/(T[-1]-T[-2])*.7
        return (A[j+1]-A[j-1])/(T[j+1]-T[j-1])
    p=(2*w**3-3*w*w+1)*A[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*A[i+1]+(w**3-w*w)*h*m(i+1);return cv_(*p[:2],math.exp(p[2]),*p[3:])
def cv_(lx,ly,d,dx,alt,f,Y):D=math.hypot(d,dx);return TV(lx+dx,ly+d,alt*d,math.atan2(-d,-dx),f,Y-alt*d*f/D)
def mixT(A,B,u):
    if u<=.01:return A
    if u>=.99:return B
    return [np.ascontiguousarray(cv2.addWeighted(a,1-u,b,u,0)) for a,b in zip(A,B)]
def box3(c,v,x,y,z,a,L,B,Hh,col,al=1,deck=None):  # a simple solid boat hull in the 3D view
    ca,sa=math.cos(a),math.sin(a);Q=[(L/2,B/2),(L/2,-B/2),(-L/2,-B/2),(-L/2,B/2)];Q=[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in Q];lo=[v.pt(*q,z) for q in Q];hi=[v.pt(*q,z+Hh) for q in Q]
    if any(k is None for k in lo+hi) or al<=0:return
    F=[(-sum(lo[i][2] for i in(j,(j+1)%4)),j) for j in range(4)]
    for _,j in sorted(F):
        k=(j+1)%4;s=.55+.25*(j%2);c.move_to(*lo[j][:2]);c.line_to(*lo[k][:2]);c.line_to(*hi[k][:2]);c.line_to(*hi[j][:2]);c.close_path();rgb(c,tuple(q*s for q in col),al);c.fill()
    c.move_to(*hi[0][:2]);[c.line_to(*p[:2]) for p in hi[1:]];c.close_path();rgb(c,deck or col,al);c.fill_preserve();c.set_line_width(2);c.set_source_rgba(.05,.07,.1,.6*al);c.stroke()
def house(c,v,x,y,p,col=(246,246,250),al=.95):
    if p<=0:return
    z=gh(v,x,y);box3(c,v,x,y,z,0,5*p,4*p,3.2*p,col,al,(200,70,60));a=[v.pt(x+dx*p,y+dy*p,z+3.2*p) for dx,dy in((-2.8,-2.3),(2.8,-2.3),(2.8,2.3),(-2.8,2.3))];r=[v.pt(x-2.8*p,y,z+5.6*p),v.pt(x+2.8*p,y,z+5.6*p)]
    if None in a or None in r:return
    for q,s in(((a[3],a[2],r[1],r[0]),.8),((a[0],a[1],r[1],r[0]),1.),((a[1],a[2],r[1]),.7),((a[0],a[3],r[0]),.7)):c.move_to(*q[0][:2]);[c.line_to(*k[:2]) for k in q[1:]];c.close_path();rgb(c,(214*s,66*s,56*s),al);c.fill()
def land(v,T=None,lev=-1e4,dk=1.,t=0,hz=(900,2300)):
    o=sky_(v.hor);dep=np.full((H,W),1e9,np.float32);hc=(F_*3)(*HAZE[::-1]);h,w=HZ.shape
    _L.render(fp_(HZ),w,h,*[up_(q) for q in(T or TD)],fp_(MK),F_(lev),F_(v.cx),F_(v.cy),F_(v.cz),F_(v.yaw),F_(v.f),F_(v.hor),F_(1.),F_(hz[0]),F_(hz[1]),hc,o.ctypes.data_as(_u),dep.ctypes.data_as(_f),W,H,F_(t))
    if dk!=1:o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255
    o=np.ascontiguousarray(o);v.lev=lev;return o,ctx(o)
def top(c):topd(c,.62);capd(c)
def gh(v,x,y):return max(float(HZ[int(clip(y,0,1880)),int(clip(x,0,1880))]),v.lev if MK[int(clip(y,0,1880)),int(clip(x,0,1880))]>.5 else -1e4)
def vp(v,x,y,up=0):return v.pt(x,y,gh(v,x,y)+up)
def pjl(v,P,up=.6):
    s=[];o=[]
    for p in P:
        q=vp(v,p[0],p[1],up)
        if q is None or not(-300<q[0]<W+300 and -300<q[1]<H+300):
            if len(s)>1:o.append(np.array(s))
            s=[]
        else:s.append(q[:2])
    if len(s)>1:o.append(np.array(s))
    return o
def pl(c,v,P,col,w=14,u=1.,glow=26,dash=None,up=.6,al=1.):
    P=P if u>=1 else P[:max(2,int(len(P)*u))]
    for q in pjl(v,P,up):lin(c,q,w,col,al,glow,dash)
def fl(c,v,P,t,w,sp=260,col=WAT,al=1.):
    for q in pjl(v,P,.8):
        if len(q)>3:flow(c,q,t*sp,w,col,al,110)
def lb(c,v,s_,q,x,y,t,a,col,dy=0,m=150,up=0.):
    p=vp(v,x,y,up)
    if p and -80<p[0]<W+80:P1(c,s_,q,p[0],p[1]+dy,t,a,col,m)
def skyb(yb,A=(.12,.38,.68),B=(.86,.90,.90)):
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);k=C.LinearGradient(0,0,0,yb);k.add_color_stop_rgb(0,*A);k.add_color_stop_rgb(1,*B);c.set_source(k);c.paint();return f,c

XR=(968,923);DMP=(1168,1232)
G2=lambda x,y:((x/1.1-300)*1.5,y/1.1*1.5)       # picture used for tracing -> model
_r=np.random.default_rng(5)
FZ=[G2(*p) for p in((1190,905),(1140,890),(1085,900),(1040,890),(980,885),(930,900),(880,890),(1070,950),(1100,1010),(1085,1070),(1040,1130),(1150,850),(1060,850),(1000,840),(940,850),(1010,930),(1120,960),(1230,890),(1290,880),(1350,880),(1060,790),(960,800))]
FZ=[(x+_r.uniform(-9,9),y+_r.uniform(-9,9),_r.uniform(.6,1.25)) for x,y in FZ]
def glow(c,x,y,r,a,sq=.45,A=(1,.62,.18),B=(1,.16,.02)):
    c.save();c.translate(x,y);c.scale(1,sq);k=C.RadialGradient(0,0,r*.04,0,0,r);k.add_color_stop_rgba(0,*A,a);k.add_color_stop_rgba(.35,*B,a*.55);k.add_color_stop_rgba(1,*B,0);c.set_operator(C.OPERATOR_SCREEN);c.set_source(k);c.arc(0,0,r,0,7);c.fill();c.restore()
def burn(c,v,t,n=1.,s=1.,cr=1):                  # the fire below, seen as glowing ground and cracks
    for i,(x,y,k) in enumerate(FZ):
        u=clip(n*len(FZ)-i)
        if u<=0:continue
        p=vp(v,x,y,.5)
        if p is None or not(-300<p[0]<W+300 and -100<p[1]<H+200):continue
        z=v.f/p[2];f=.78+.22*math.sin(t*3.1+i*1.7);glow(c,p[0],p[1],74*z*k*u*s,.95*f,.5)
        if cr:
            CR(c,v,_ck[i],u,f,k)
    if cr:CR(c,v,RCK,clip(n*1.4-.2),.9+.1*math.sin(t*4),1.7)
def _mk(P,seed,jit,br=.45,L=5):
    rr=np.random.default_rng(seed);P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.arange(0,d[-1],4.);Q=np.c_[np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])]+rr.uniform(-jit,jit,(len(u),2));o=[(Q,1.)]
    for q in range(2,len(Q)-2):
        if rr.random()<br:
            a=math.atan2(*(Q[q+1]-Q[q])[::-1])+rr.choice([-1,1])*rr.uniform(.6,1.2);p=[Q[q]]
            for _ in range(rr.integers(2,L)):a+=rr.uniform(-.5,.5);p.append(p[-1]+3.6*np.array([math.cos(a),math.sin(a)]))
            o.append((np.array(p),.5))
    return o
_ck=[]
for i,(x,y,k) in enumerate(FZ):a=.12+.35*math.sin(i*2.1);l=30*k;_ck.append(_mk([(x-l*math.cos(a),y-l*math.sin(a)),(x,y+4),(x+l*math.cos(a),y+l*math.sin(a))],i,1.5))
RCK=_mk([G2(*p) for p in((1052,815),(1058,885),(1082,952),(1110,1000),(1106,1040),(1060,1128),(990,1172))],77,1.4,.5,6)
def CR(c,v,K,u,f,k):
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for w,cc,al in((4.6,(40,8,4),.55),(3.0,(255,84,16),.9),(1.3,(255,232,140),1.)):
        for P,b in K:
            n_=max(2,int(len(P)*u))
            for q in range(n_-1):
                p0,p1=vp(v,*P[q],.4),vp(v,*P[q+1],.4)
                if p0 is None or p1 is None or not(-200<p0[0]<W+200 and 0<p0[1]<H+200):continue
                e=q/len(P);tp=(math.sin(math.pi*min(1,.12+e*.88))**.6 if b==1. else 1-e*.8);c.set_line_width(max(1.2,w*b*tp*k*.62*v.f/p0[2]));rgb(c,cc,al*(f if w<4 else 1));c.move_to(*p0[:2]);c.line_to(*p1[:2]);c.stroke()
def puff(c,x,y,r,a,col=(.93,.93,.92)):k=C.RadialGradient(x,y,r*.08,x,y,r);k.add_color_stop_rgba(0,*col,a);k.add_color_stop_rgba(1,*col,0);c.set_source(k);c.arc(x,y,r,0,7);c.fill()
def smoke(c,v,t,n=1.,idx=None,hh=1.):
    for i,(x,y,k) in enumerate(FZ):
        if (idx is not None and i not in idx) or i>=n*len(FZ):continue
        p=vp(v,x,y,.5)
        if p is None or not(-100<p[0]<W+100 and 0<p[1]<H):continue
        z=v.f/p[2]
        for j in range(9):r=((j/9+t*.24+i*.31)%1);puff(c,p[0]+(26*r*r+8*math.sin(t*1.3+i+r*5)*r)*z,p[1]-95*r*z*k*hh,(5+24*r)*z*k,.34*math.sin(math.pi*min(1,r*1.02))**.8)
def hook(t):                                     # 0-3.06
    v=cg(t,(-.3,985,985,640,170,.60,1500,850),(3.2,985,1010,430,30,.56,1500,850));f,c=land(v,TN,-1e4,.64);burn(c,v,t+3,mix(.55,1.05,S(t,-.3,1.6)),1.15);smoke(c,v,t+3,1.);top(c);big(c,'THIS TOWN HAS',170,205,t,-.3,1.54,WH);big(c,'BEEN ON FIRE',195,350,t,-.3,1.54,FIR);big(c,'FOR MORE THAN',165,205,t,1.56,3.1,WH);big(c,'60 YEARS',240,365,t,1.96,3.1,HI);return f,c
SL=(-76.34,40.804)
def loc(t):                                      # 3.06-5.19
    v=GC((2.95,-95,40,1250),(4.0,-79,40.5,3000),(5.3,-76.8,40.8,6400))(t,1.,800);f,c=earth(v,1.04);states(c,v,.45,3);f,c=up(f,c,v,'Pennsylvania',26*S(t,3.2,3.7),HI,.42,14);x,y=v.fwd([SL])[0];dot(c,x,y-20,pop(t,3.7),(255,110,30),28);topd(c,.75);capd(c);big(c,'CENTRALIA',205,205,t,3.0,5.22,HI);big(c,'PENNSYLVANIA',175,355,t,4.05,5.22,WH);return f,c
# ---- the cut-open ground
def flame(c,x,y,s,t,i=0):
    for k,(cl,w) in enumerate((((1,.30,.05),1.),((1,.62,.10),.68),((1,.93,.50),.36))):
        h=s*w*(1.5+.25*math.sin(t*9+i*2+k));b=s*w*.55;q=s*.16*math.sin(t*7+i+k);c.move_to(x-b,y);c.curve_to(x-b*1.2,y-h*.5,x-b*.2+q,y-h*.55,x+q,y-h);c.curve_to(x+b*.3+q,y-h*.6,x+b*1.2,y-h*.45,x+b,y);c.close_path();c.set_source_rgba(*cl,.95);c.fill()
def hs(c,x,y,s,cl=(.90,.88,.82),rf=(.42,.24,.20),lit=1):
    w,h=150*s,120*s;c.set_source_rgb(*cl);c.rectangle(x-w/2,y-h,w,h);c.fill();c.move_to(x-w/2-16*s,y-h);c.line_to(x,y-h-74*s);c.line_to(x+w/2+16*s,y-h);c.close_path();c.set_source_rgb(*rf);c.fill();c.set_source_rgb(.30,.20,.16);c.rectangle(x-16*s,y-58*s,32*s,58*s);c.fill()
    for xx in(x-56*s,x+26*s):c.set_source_rgb(*((1,.88,.55) if lit else (.25,.28,.32)));c.rectangle(xx,y-94*s,32*s,34*s);c.fill()
SEAM=[(-100,1010),(200,960),(480,1040),(760,1000),(1180,1080)];SEAM2=[(-100,1330),(240,1260),(520,1350),(800,1310),(1180,1400)]
def band(c,P,h,col):
    f=lambda x,P=P:float(np.interp(x,[p[0] for p in P],[p[1] for p in P]))
    X=range(-100,1190,30);sm=lambda x:sum(f(x+d) for d in(-60,-30,0,30,60))/5;c.move_to(-100,sm(-100));[c.line_to(x,sm(x)+5*math.sin(x*.05)) for x in X];[c.line_to(x,sm(x)+h+6*math.sin(x*.043+1)) for x in reversed(X)];c.close_path();c.set_source_rgb(*col);c.fill();return sm
def under(c,t,fire=0.,front=(540,540),sky=((.10,.20,.36),(.66,.62,.60)),tun=1,town=1):   # houses, soil, coal, old tunnels
    GY=700;k=C.LinearGradient(0,-600,0,GY);k.add_color_stop_rgb(0,*sky[0]);k.add_color_stop_rgb(1,*sky[1]);c.set_source(k);c.rectangle(-200,-900,1500,1700);c.fill()
    for x,s,cl in((60,1.0,(.86,.84,.78)),(270,1.1,(.72,.80,.84)),(480,.95,(.92,.80,.62)),(690,1.1,(.84,.70,.62)),(890,1.,(.80,.86,.76)),(1080,1.05,(.88,.86,.82))):
        if town or x==890:hs(c,x,GY+4,s,cl)
    if not town:
        for x in(120,330,590,1040):
            for k in(0,1,2):shp(c,((x-46+9*k,GY-34*k),(x,GY-70-44*k),(x+46-9*k,GY-34*k)));c.set_source_rgb(.16,.32,.22);c.fill()
    for ya,cl in((GY,(.36,.44,.22)),(GY+26,(.46,.34,.24)),(GY+150,(.40,.30,.23)),(GY+420,(.34,.26,.21)),(GY+760,(.28,.22,.19))):
        c.move_to(-120,ya);[c.line_to(x,ya+(0 if ya==GY else 12*math.sin(x*.009+ya))) for x in range(-120,1220,20)];c.line_to(1220,2400);c.line_to(-120,2400);c.close_path();c.set_source_rgb(*cl);c.fill()
    rr=np.random.default_rng(3)
    for i in range(80):x,y,r=rr.uniform(-60,1140),rr.uniform(GY+60,1750),rr.uniform(4,13);c.set_source_rgba(0,0,0,.14);c.save();c.translate(x,y);c.scale(1.6,1);c.arc(0,0,r,0,7);c.restore();c.fill()
    T_=[]
    for P,h in((SEAM,92),(SEAM2,100)):
        sm=band(c,P,h,(.085,.085,.10))
        for i in range(60):x=rr.uniform(-60,1140);y=sm(x)+rr.uniform(10,h-10);c.set_source_rgba(.62,.68,.80,.28);c.move_to(x,y);c.line_to(x+10,y-5);c.line_to(x+15,y+4);c.close_path();c.fill()
        if tun:
            for i,x in enumerate((-20,170,350,560,740,930,1090)):
                if (i+(h==100))%2:continue
                y=sm(x);c.set_source_rgb(.015,.015,.025);c.rectangle(x-74,y+14,148,h-22);c.fill();c.set_line_width(9);c.set_source_rgb(.44,.31,.20);[(c.move_to(x+d,y+h-8),c.line_to(x+d,y+16)) for d in(-62,0,62)];c.move_to(x-74,y+17);c.line_to(x+74,y+17);c.stroke();T_.append((x,y+h-8))
        if fire>0:
            a,b=front
            for i,x in enumerate(range(-40,1160,46)):
                q=clip((x-a)/50+1)*clip((b-x)/50+1)*fire
                if q>.02:y=sm(x)+h*.86;glow(c,x,y-20,150*q,.75*q*(.8+.2*math.sin(t*4+i)),.8);flame(c,x+6*math.sin(i*2.3),y,(40+13*math.sin(i*1.9))*q,t,i)
    return T_
def under_(t):                                   # 7.2-8.63
    f,c=skyb(900);z=mix(1.02,1.12,R(t,7.1,8.8));c.translate(540,950);c.scale(z,z);c.translate(-540,-950);under(c,t,S(t,7.1,7.7),(-100,1200))
    for x in(170,590,790,990):
        for j in range(6):r=(j/6+t*.5+x*.01)%1;puff(c,x+20*math.sin(r*4+x),700-190*r,16+36*r,.42*(1-r))
    c.identity_matrix();top(c);big(c,"IT'S UNDER",195,205,t,7.02,8.65,WH);big(c,'THE GROUND',200,355,t,7.3,8.65,FIR);return f,c
def mines(t):                                    # 8.63-10.9
    f,c=skyb(900);u=S(t,8.9,10.8);z=mix(1.1,1.22,u);c.translate(540,950);c.scale(z,z);c.translate(-540,-mix(760,1080,u));T_=under(c,t,sky=((.20,.46,.72),(.88,.86,.78)))
    for i,(x,y) in enumerate(T_):
        if i%2==0:xx=x-30+30*math.sin(t*1.2+i);k=C.RadialGradient(xx,y-52,2,xx,y-52,70);k.add_color_stop_rgba(0,1,.9,.5,.75);k.add_color_stop_rgba(1,1,.8,.3,0);c.set_source(k);c.arc(xx,y-52,70,0,7);c.fill();man(c,xx,y-14,1.7,(255,206,60))
    c.identity_matrix();top(c);big(c,'BUILT ON TOP',180,205,t,8.42,10.95,WH);big(c,'OF COAL MINES',180,350,t,9.2,10.95,HI);return f,c
def tunnel(t):                                   # 10.9-12.9: moving through the dark
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);c.set_source_rgb(.02,.02,.03);c.paint();vx,vy=540+18*math.sin(t*2),850+8*math.sin(t*4.4);d0=(t-10.8)*1.5
    def fr(d):s=1/d;return vx-560*s,vy-520*s,vx+560*s,vy+470*s
    for i in range(13,-1,-1):
        d=i-(d0%1)+.32
        if d<-.6:continue
        a=fr(max(d+1,.31));b=fr(max(d,.3));l=clip(1.15/(max(d,0)+.35))
        for P,cl in((((b[0],b[1]),(a[0],a[1]),(a[0],a[3]),(b[0],b[3])),(.25,.235,.24)),(((b[2],b[1]),(a[2],a[1]),(a[2],a[3]),(b[2],b[3])),(.29,.27,.27)),(((b[0],b[1]),(b[2],b[1]),(a[2],a[1]),(a[0],a[1])),(.17,.16,.17)),(((b[0],b[3]),(b[2],b[3]),(a[2],a[3]),(a[0],a[3])),(.34,.28,.23))):shp(c,P);c.set_source_rgb(*[q*l for q in cl]);c.fill()
        rr=np.random.default_rng(int(i+d0//1))
        for j in range(16):
            u,w_,sd=rr.random(),rr.random(),rr.integers(0,2);x=mix((b[0],b[2])[sd],(a[0],a[2])[sd],u);y=mix(mix(b[1],a[1],u),mix(b[3],a[3],u),w_);r=30/max(d+u,.3);c.set_source_rgba(.75,.80,.95,.20*l);c.move_to(x,y);c.line_to(x+r*.5,y-r);c.line_to(x+r*.7,y+r*.4);c.close_path();c.fill()
        w=max(3,74/max(d,.3));c.set_source_rgb(*[q*l*1.3 for q in(.50,.34,.20)]);c.rectangle(b[0],b[1],w,b[3]-b[1]);c.rectangle(b[2]-w,b[1],w,b[3]-b[1]);c.fill();c.set_source_rgb(*[q*l*1.45 for q in(.50,.34,.20)]);c.rectangle(b[0],b[1],b[2]-b[0],w);c.fill()
        for s_ in(-1,1):
            c.set_source_rgb(*[q*l*1.3 for q in(.62,.62,.66)]);x0,x1=vx+s_*170/max(d,.3),vx+s_*170/(d+1);shp(c,((x0-14/max(d,.3),b[3]),(x0+14/max(d,.3),b[3]),(x1+14/(d+1),a[3]),(x1-14/(d+1),a[3])));c.fill()
    k=C.RadialGradient(vx,vy,20,vx,vy,900);k.add_color_stop_rgba(0,0,0,0,.93);k.add_color_stop_rgba(.10,0,0,0,.75);k.add_color_stop_rgba(.35,0,0,0,0);k.add_color_stop_rgba(1,0,0,0,.5);c.set_source(k);c.paint();top(c);big(c,'MILES OF',190,205,t,10.72,12.93,WH);big(c,'EMPTY TUNNELS',180,350,t,11.15,12.93,HI);return f,c
HS=[]
_h=np.random.default_rng(11);_mx=lambda y:float(np.interp(y,[494,603,677,815,885,952],[1019,1030,1040,1052,1058,1082]))
for y0,x0,x1 in((603,900,1200),(677,850,1230),(745,880,1240),(815,900,1240),(885,930,1220)):
    for sd in(-1,1):
        for x in np.arange(x0,x1,21.):
            if abs(x-_mx(y0))<13 or _h.random()<.12:continue
            HS.append((*G2(x+_h.uniform(-2,2),y0-.095*(x-_mx(y0))+sd*10+_h.uniform(-1.5,1.5)),_h.uniform(.8,1.1),_h.random(),int(_h.integers(0,5))))
for y in np.arange(520,930,20.):
    for sd in(-1,1):
        if min(abs(y-q) for q in(603,677,745,815,885))>13:HS.append((*G2(_mx(y)+sd*13,y),1.05,_h.random(),int(_h.integers(0,5))))
def town_(c,v,gone=0.):
    q=[]
    for x,y,k,o,cl in HS:
        p=vp(v,x,y)
        if p is not None and -80<p[0]<W+80 and 0<p[1]<H+80:q.append((-p[2],x,y,k,o,cl))
    for _,x,y,k,o,cl in sorted(q):
        u=1-clip((gone*1.15-o)/.15)
        if u>.03:house(c,v,x,y,3.0*k*u,((246,240,226),(214,226,236),(240,214,176),(226,196,180),(222,232,210))[cl],1.)
def dump(t):                                     # 12.9-15.85
    v=cg(t,(12.7,1000,980,640,-120,.8,1500,840),(14.2,1090,1120,480,-40,.72,1500,850),(16.0,1150,1190,430,40,.66,1500,880));f,c=land(v,TN);town_(c,v);u=S(t,14.0,14.8);p=vp(v,*DMP,1);z=v.f/p[2]
    if u>0:
        glow(c,p[0],p[1],150*z*u,1.);[flame(c,p[0]+dx*z,p[1]+dy*z,s*z*u,t,i) for i,(dx,dy,s) in enumerate(((-24,-3,19),(23,-2,20),(-10,2,24),(10,2,23),(0,5,30)))]
        for j in range(10):r=(j/10+t*.35)%1;puff(c,p[0]+60*r*r*z,p[1]-(34+110*r)*z,(12+32*r)*z,.55*(1-r)*u,(.32,.30,.30))
    top(c);P1(c,'TOWN DUMP',54,p[0],p[1]+92,t,14.6,RDP,210) if t>14.5 else None;pill(c,'HOUSES: DRAWING',44,W/2,1500,t,12.95,NV) if t<14.3 else None;big(c,'1962',300,240,t,12.72,14.06,HI);big(c,'A TRASH FIRE',185,205,t,14.08,15.88,FIR);big(c,'AT THE DUMP',185,350,t,14.4,15.88,WH);return f,c
def slip(t):                                     # 15.85-18.64
    f,c=skyb(700,(.30,.36,.44),(.86,.76,.60));u=S(t,16.5,17.9);z=mix(1.0,1.16,S(t,16.3,18.4));cy=mix(860,960,u);c.translate(540,900);c.scale(z,z);c.translate(-540,-cy)
    hs(c,60,604,1.0);hs(c,1030,604,1.,(.84,.72,.62));P=[(-120,600),(230,600),(330,800),(420,850),(700,850),(790,790),(880,600),(1220,600)];c.move_to(-120,2300);[c.line_to(*p) for p in P];c.line_to(1220,2300);c.close_path();k=C.LinearGradient(0,600,0,1700);k.add_color_stop_rgb(0,.52,.40,.29);k.add_color_stop_rgb(1,.28,.21,.18);c.set_source(k);c.fill_preserve();c.set_line_width(12);c.set_source_rgb(.40,.46,.24);c.stroke()
    sm=band(c,[(-100,1130),(300,1090),(640,1130),(1190,1180)],150,(.075,.075,.09));rr=np.random.default_rng(3)
    for i in range(70):x=rr.uniform(-80,1160);y=sm(x)+rr.uniform(14,136);c.set_source_rgba(.62,.68,.80,.3);c.move_to(x,y);c.line_to(x+12,y-6);c.line_to(x+17,y+5);c.close_path();c.fill()
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(82);c.set_source_rgb(.05,.04,.05);c.move_to(690,840);c.curve_to(745,930,700,1000,730,1145);c.stroke()
    for i in range(38):x=rr.uniform(400,700);y=842-rr.uniform(0,58)*(1-abs(x-550)/220);r=rr.uniform(14,30);c.save();c.translate(x,y);c.rotate(rr.uniform(0,3));c.set_source_rgb(*((.50,.42,.34),(.62,.60,.58),(.36,.40,.46),(.58,.34,.26))[i%4]);c.rectangle(-r,-r*.6,2*r,1.2*r);c.fill();c.restore()
    glow(c,550,800,300,.7,.7);[flame(c,430+i*42,812-10*(i%2),52+16*((i*7)%3),t,i) for i in range(7)]
    for j in range(10):r=(j/10+t*.4)%1;puff(c,550+90*r*r+40*math.sin(j),720-330*r,40+90*r,.5*(1-r),(.25,.23,.23))
    w=S(t,17.2,18.3)
    for i in range(26):
        q=(t*1.5+i/26*1.7)%1.7
        if t-q*.7<16.0 or q>1.:continue
        a=q;x=(1-a)**3*690+3*(1-a)**2*a*745+3*(1-a)*a*a*700+a**3*730+18*math.sin(i*3);y=(1-a)**3*840+3*(1-a)**2*a*930+3*(1-a)*a*a*1000+a**3*1165;glow(c,x,y,46,.9,1.);c.set_source_rgb(1,.85,.4);c.arc(x,y,6+3*(i%2),0,7);c.fill()
    if w>0:
        for i in range(17):
            x=730+(i-8)*52;q=clip(w*9-abs(i-8))
            if q>0:y=sm(x)+132;glow(c,x,y-40,170*q,.8*q,.8);flame(c,x,y,(52+12*math.sin(i*2))*q,t,i)
    P1(c,'COAL',58,210,sm(210)+76,t,17.0,NV,130);c.identity_matrix();top(c);big(c,'IT SLIPPED',185,205,t,15.7,17.3,WH);big(c,'THROUGH A HOLE',175,350,t,16.35,17.3,HI);big(c,'AND LIT',190,205,t,17.32,18.66,WH);big(c,'THE COAL',215,355,t,17.62,18.66,FIR);return f,c
def yard(c,t,warm=0.,sc=1.):                     # winter garden
    k=C.LinearGradient(0,0,0,980);k.add_color_stop_rgb(0,.30,.42,.58);k.add_color_stop_rgb(1,.84,.89,.94);c.set_source(k);c.rectangle(-200,-200,1500,1300);c.fill();c.set_source_rgb(.62,.70,.78);c.move_to(-120,900);[c.line_to(x,800-90*abs(math.sin(x*.005+.7))) for x in range(-120,1220,20)];c.line_to(1220,1000);c.line_to(-120,1000);c.close_path();c.fill();c.set_source_rgb(.94,.97,1.);c.rectangle(-200,930,1500,1300);c.fill()
def flakes(c,t,n=90):
    for i in range(n):x=(i*137.5+40*math.sin(t+i)+t*30)%1180-50;y=(i*97.3+t*(150+(i%5)*40))%1500;c.set_source_rgba(1,1,1,.92);c.arc(x,y,3+i%4*1.3,0,7);c.fill()
def tom(t):                                      # 24.24-25.84
    f,c=skyb(900);z=mix(1.,1.1,R(t,24.1,26));c.translate(540,950);c.scale(z,z);c.translate(-540,-950);yard(c,t);hs(c,880,960,2.0,(.86,.80,.70),(.93,.96,1.));c.save();c.translate(440,1120);c.scale(1,.36);c.arc(0,0,440,0,7);c.restore();c.set_source_rgb(.36,.25,.17);c.fill();rr=np.random.default_rng(4)
    for i in range(6):
        x=110+i*132;y=1120+34*(i%2);h=290+30*math.sin(i*2);c.set_line_width(9);c.set_source_rgb(.62,.46,.28);c.move_to(x,y);c.line_to(x,y-h);c.stroke()
        for j in range(16):a=rr.uniform(0,6.3);yy=y-40-rr.uniform(0,h-60);c.save();c.translate(x+44*math.cos(a),yy);c.rotate(a+.1*math.sin(t*2+j));c.scale(1.9,1);c.new_path();c.arc(0,0,21,0,7);c.restore();c.set_source_rgb(.12+.1*(j%3),.46+.08*(j%3),.16);c.fill()
        for j in range(6):xx,yy=x+rr.uniform(-48,48),y-50-rr.uniform(0,h-90);q=pop(t,24.2+.05*(i+j),.25)+.01;c.set_source_rgb(.90,.13,.08);c.arc(xx,yy,22*q,0,7);c.fill();c.set_source_rgba(1,.8,.7,.8);c.arc(xx-7*q,yy-7*q,5*q,0,7);c.fill()
    for j in range(16):r=(j/16+t*.5)%1;puff(c,60+j*52,1130-260*r,26+40*r,.36*(1-r))
    flakes(c,t);c.identity_matrix();top(c);big(c,'TOMATOES',215,205,t,24.05,25.87,RDH);big(c,'IN WINTER',200,355,t,24.5,25.87,WH);return f,c
def snow(t):                                     # 25.84-27.57
    f,c=skyb(900);z=mix(1.,1.09,R(t,25.7,27.7));c.translate(540,950);c.scale(z,z);c.translate(-540,-950);yard(c,t);hs(c,540,960,2.9,(.78,.84,.88),(.95,.97,1.))
    for x in(110,985):
        for j in range(4):y=960-70*j;q=1-j*.2;shp(c,((x-90*q,y),(x,y-120),(x+90*q,y)));c.set_source_rgb(.12,.34,.26);c.fill();shp(c,((x-38*q,y-66),(x,y-120),(x+38*q,y-66)));c.set_source_rgb(.96,.98,1);c.fill()
    for sx in(-1,1):c.move_to(540+sx*70,960);c.line_to(540+sx*620,960);c.line_to(540+sx*820,1400);c.line_to(540+sx*230,1400);c.close_path();c.set_source_rgb(.90,.94,.99);c.fill()
    shp(c,((486,960),(594,960),(760,1400),(320,1400)));c.set_source_rgb(.44,.44,.46);c.fill();c.set_line_width(5);c.set_source_rgb(.32,.32,.35)
    for y in(1000,1060,1140,1250):q=(y-960)/440;c.move_to(mix(486,320,q),y);c.line_to(mix(594,760,q),y);c.stroke()
    for j in range(14):r=(j/14+t*.5)%1;puff(c,440+(j*61)%210,1250-270*r,26+44*r,.40*(1-r))
    sx=250;c.save();c.translate(sx,1130);c.rotate(-.35);c.set_line_width(13);c.set_source_rgb(.55,.38,.22);c.move_to(0,0);c.line_to(0,-210);c.stroke();c.set_source_rgb(.30,.42,.60);c.rectangle(-46,-6,92,96);c.fill();c.restore();cross(c,sx+10,1080,pop(t,26.75),84);man(c,540,1120,5.4,(255,170,60));flakes(c,t);c.identity_matrix();top(c);big(c,'NEVER HAD TO',180,205,t,25.68,27.6,WH);big(c,'SHOVEL SNOW',185,350,t,26.05,27.6,BLH);return f,c
def boy(t):                                      # 27.57-34.07
    f,c=skyb(900,(.36,.44,.54),(.84,.82,.76));o=S(t,29.45,30.2);res=S(t,32.95,33.9);z=mix(1.,1.05,R(t,27.4,29.4))*mix(1.,1.13,S(t,29.4,31.6));c.translate(540,940);c.scale(z,z);c.translate(-540,-mix(940,925,o));GY=900
    hs(c,150,GY+4,1.9,(.80,.74,.64));c.set_source_rgb(.55,.42,.30);[(c.rectangle(x,GY-90,14,94),c.fill()) for x in range(330,1200,64)];c.rectangle(330,GY-72,900,12);c.fill();c.set_line_width(34);c.set_source_rgb(.33,.22,.16);c.move_to(960,GY);c.line_to(960,GY-330);c.stroke()
    for a in(-2.6,-2.0,-1.3,-.6):c.set_line_width(14);c.move_to(960,GY-250);c.line_to(960+190*math.cos(a),GY-250+170*math.sin(a));c.stroke()
    k=C.LinearGradient(0,GY,0,1700);k.add_color_stop_rgb(0,.50,.36,.24);k.add_color_stop_rgb(1,.24,.17,.14);c.set_source(k);c.rectangle(-200,GY,1500,1500);c.fill();c.set_source_rgb(.44,.48,.24);c.rectangle(-200,GY-8,1500,30);c.fill();hw=128*o;hx=560
    if o>0:
        c.move_to(hx-hw,GY-14);c.curve_to(hx-hw*.8,GY+200,hx-hw*1.1,GY+420,hx-hw*.8,1900);c.line_to(hx+hw*.8,1900);c.curve_to(hx+hw*1.1,GY+420,hx+hw*.8,GY+200,hx+hw,GY-14);c.close_path();c.set_source_rgb(.07,.05,.06);c.fill();glow(c,hx,1330,330*o,.8,.9)
        for j in range(16):r=(j/16+t*.45)%1;puff(c,hx+60*math.sin(j*2.3+t),1420-660*r,40+60*r,.30*(1-r)*o,(.80,.78,.76))
        for i in range(14):q=clip((t-29.45-i*.03)/.9);0<q<1 and (c.set_source_rgb(.42,.30,.20),c.arc(hx+(i-7)*17,GY+(i%4)*20+620*q*q,9+i%4*4,0,7),c.fill())
        [(c.set_line_width(ww),c.set_source_rgb(*cc),c.move_to(960,GY+16),c.curve_to(860,GY+60,760,GY+40,hx+hw*.9,GY+96),c.curve_to(hx+90,GY+118,hx+50,GY+86,hx+26*o,GY+120),c.curve_to(hx+4,GY+134,hx-14,GY+128,hx-34*o,GY+142),c.stroke()) for ww,cc in((34,(.20,.11,.06)),(22,(.86,.60,.34)))]
    fall=S(t,29.6,30.25);by=mix(GY-40,GY+176,fall);by=mix(by,GY-44,res);w_=R(t,27.4,29.3);bx=mix(mix(hx-250,hx,w_),hx+6,fall);by-=7*abs(math.sin((t-27.4)*9))*(w_<1);bx=mix(bx,hx+232,S(t,33.3,33.95));sw=.10*math.sin(t*4)*o*(1-res);S_=3.4
    hand=(hx+26,GY+122)
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(17)
    if fall>.8 and res<.3:rgb(c,(255,196,60),1);c.move_to(bx-16,by-6);c.line_to(*hand);c.move_to(bx+16,by-6);c.line_to(hand[0]+12,hand[1]+3);c.stroke()
    a=S(t,32.4,32.9)
    if a>0:
        cx=mix(1150,hx+hw+92,a);cx=mix(cx,cx+90,S(t,33.3,33.95));rgb(c,(70,140,240),1);c.move_to(cx-22,GY-62);c.line_to(mix(cx-60,bx+22,S(t,32.8,33.05)),mix(GY-50,by-18,S(t,32.8,33.05)));c.stroke();man(c,cx,GY-46,4.0,(90,160,255))
    man(c,bx+14*sw*10,by,S_,(255,196,60));c.identity_matrix();top(c)
    big(c,'1981',300,240,t,27.4,29.1,HI);big(c,'THE GROUND',185,205,t,29.12,31.36,WH);big(c,'OPENED UP',205,355,t,29.36,31.36,RDH);P1(c,'A 12-YEAR-OLD BOY',52,540,1170,t,30.4,BRP,290) if t<31.5 else None;big(c,'HE GRABBED',185,205,t,31.38,32.72,WH);big(c,'A TREE ROOT',185,350,t,31.5,32.72,HI);big(c,'HIS COUSIN',185,205,t,32.74,34.1,BLH);big(c,'PULLED HIM OUT',175,350,t,32.95,34.1,WH);return f,c
def depth(t):                                    # 34.07-36.35: 15 floors = 150 ft
    f,c=skyb(620,(.20,.30,.44),(.80,.78,.74));z=mix(1.,1.05,R(t,34,36.5));c.translate(540,900);c.scale(z,z);c.translate(-540,-900);GY,HH=490,690;k=C.LinearGradient(0,GY,0,1500);k.add_color_stop_rgb(0,.50,.36,.24);k.add_color_stop_rgb(1,.22,.16,.14);c.set_source(k);c.rectangle(-60,GY,1200,1600);c.fill();c.set_source_rgb(.44,.48,.24);c.rectangle(-60,GY-6,1200,20);c.fill();u=S(t,34.0,35.2)
    c.set_source_rgb(.06,.05,.06);c.rectangle(210,GY-8,120,HH*u+8);c.fill();glow(c,270,GY+HH*u,190,.8,.7);c.set_line_width(12);rgb(c,HI,1);c.move_to(400,GY);c.line_to(400,GY+HH*u);c.stroke();[(c.move_to(372,y),c.line_to(428,y),c.stroke()) for y in(GY,GY+HH*u)]
    n=int(15*S(t,34.3,35.7));fh=HH/15
    for i in range(n):
        y=GY+HH-(i+1)*fh;c.set_source_rgb(.74,.80,.88);c.rectangle(620,y,300,fh-2);c.fill();c.set_source_rgb(.16,.30,.50);[(c.rectangle(636+j*48,y+9,30,fh-20),c.fill()) for j in range(6)]
    man(c,170,GY-34,2.2,(255,196,60));P1(c,'150 FT',62,515,860,t,35.0,BRP,150);P1(c,'15 FLOORS',52,770,1215,t,35.4,NV,170);c.identity_matrix();top(c);big(c,'THE HOLE WAS',150,175,t,33.9,36.38,WH);big(c,'150 FT DEEP',180,315,t,34.35,36.38,HI);return f,c
def truck(c,x,y,s,cl):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(*cl);c.rectangle(-120,-130,190,110);c.fill();c.set_source_rgb(.92,.92,.94);c.move_to(74,-20);c.line_to(74,-104);c.line_to(118,-104);c.line_to(146,-62);c.line_to(146,-20);c.close_path();c.fill();c.set_source_rgb(.30,.46,.62);c.move_to(88,-62);c.line_to(88,-94);c.line_to(114,-94);c.line_to(132,-62);c.close_path();c.fill();c.set_source_rgba(1,1,1,.9);c.rectangle(-104,-96,156,18);c.fill()
    for k in(-78,100):c.set_source_rgb(.08,.08,.10);c.arc(k,-14,24,0,7);c.fill();c.set_source_rgb(.75,.75,.78);c.arc(k,-14,10,0,7);c.fill()
    c.restore()
def paid(t):                                     # 36.35-38.74
    f,c=skyb(900,(.34,.50,.66),(.92,.86,.76));z=mix(1.,1.06,R(t,36.2,38.9));c.translate(540,950);c.scale(z,z);c.translate(-540,-950);c.set_source_rgb(.44,.50,.38);c.move_to(-120,900);[c.line_to(x,770-80*abs(math.sin(x*.005+.7))) for x in range(-120,1220,20)];c.line_to(1220,1000);c.line_to(-120,1000);c.close_path();c.fill();c.set_source_rgb(.50,.52,.34);c.rectangle(-200,960,1500,1300);c.fill();c.set_source_rgb(.28,.28,.31);c.rectangle(-200,1040,1500,210);c.fill();c.set_source_rgb(.95,.85,.4)
    for x in range(-200,1300,120):c.rectangle(x-(t*0)%120,1140,64,9);c.fill()
    for i,(x,cl) in enumerate(((110,(.86,.84,.78)),(400,(.72,.80,.84)),(690,(.92,.80,.62)),(980,(.84,.70,.62)))):
        off=t>36.9+i*.38;hs(c,x,972,1.55,cl,lit=not off);q=pop(t,36.45+i*.38,.2)
        if q>.02:c.save();c.translate(x,650-14*math.sin(t*3+i));c.scale(q,q);c.set_source_rgb(.10,.42,.22);c.rectangle(-78,-40,156,80);c.fill();c.set_source_rgb(.72,.92,.74);c.set_line_width(6);c.rectangle(-68,-30,136,60);c.stroke();su,ww,hh=text2('$',54,(220,255,220));c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
    for i in range(4):x=mix(-300-i*330,1500-i*330+300,R(t,36.3,39.2));truck(c,x+120,1142+70*(i%2),1.15,((.86,.34,.22),(.20,.46,.72),(.90,.66,.20),(.36,.56,.36))[i])
    c.identity_matrix();top(c);big(c,'THE GOVERNMENT',170,205,t,36.18,38.77,WH);big(c,'PAID THEM TO GO',170,350,t,36.65,38.77,GRH);return f,c
def gone(t):                                     # 38.74-42.34: 1971 fades to today
    v=cg(t,(38.6,960,900,560,130,.72,1500,830),(40.6,960,920,470,20,.70,1500,830),(42.5,960,930,430,-70,.70,1500,830));u=S(t,39.7,41.6);f,c=land(v,TN);town_(c,v,S(t,39.4,41.5));top(c);n=int(round(1000*(1-S(t,39.3,41.4))/10)*10);pill(c,'HOUSES: DRAWING' if t<41.3 else 'TODAY',50,W/2,1500,t,38.8 if t<41.3 else 41.3,NV if t<41.3 else GRP)
    big(c,'1,000 PEOPLE',185,205,t,38.56,40.5,HI);big(c,'MOVED OUT',195,350,t,39.5,40.5,WH);big(c,'THEIR HOMES',180,205,t,40.52,42.37,WH);big(c,'TORN DOWN',205,355,t,40.8,42.37,RDH);return f,c
def zipc(t):                                     # 42.34-44.43
    f,c=skyb(1920,(.10,.16,.28),(.26,.34,.46));z=mix(1.,1.08,R(t,42.2,44.5));c.translate(540,900);c.scale(z,z);c.rotate(-.05);c.translate(-540,-900);c.set_source_rgba(0,0,0,.35);c.rectangle(94,604,920,600);c.fill();c.set_source_rgb(.96,.93,.85);c.rectangle(80,584,920,600);c.fill();c.set_line_width(5);c.set_source_rgba(.6,.52,.42,.6);c.rectangle(80,584,920,600);c.stroke();c.set_source_rgb(.76,.24,.18);c.rectangle(820,614,146,176);c.fill();c.set_source_rgb(1,1,1);c.set_line_width(6);c.rectangle(832,626,122,152);c.stroke();flame(c,893,762,72,t)
    c.set_line_width(5);c.set_source_rgba(.25,.28,.36,.7)
    for i in range(5):y=640+i*30;c.move_to(560,y);[c.line_to(x,y+8*math.sin(x*.04)) for x in range(560,800,10)];c.stroke()
    for s_,q,y in(('CENTRALIA, PA',84,860),('17927',190,1030)):su,ww,hh=text2(s_,q,(30,36,52));c.set_source_surface(su,540-ww/2,y-hh/2);c.paint()
    u=S(t,43.0,43.35);c.set_line_cap(C.LINE_CAP_ROUND)
    if u>0:c.set_line_width(34);c.set_source_rgb(.88,.12,.10);c.move_to(230,1086);c.line_to(mix(230,850,u),mix(1086,974,u));c.stroke()
    c.identity_matrix();top(c);big(c,'EVEN THE ZIP CODE',165,205,t,42.17,44.46,WH);big(c,'WAS TAKEN AWAY',170,350,t,42.75,44.46,RDH);return f,c
HM=[(*G2(858,732),0.),(*G2(1092,722),0.),(*G2(1220,802),0.),(*G2(1130,640),0.),(*G2(960,735),0.)]
def stay(t):                                     # 44.43-49.26
    v=cg(t,(44.2,985,985,640,-90,.62,1500,870),(46.6,980,985,560,0,.60,1500,870),(49.4,975,985,500,90,.60,1500,870));f,c=land(v,TN,-1e4,.92);burn(c,v,t,1.,.55,0);smoke(c,v,t,1.,(3,6,9,13),.7)
    for i,(x,y,_) in sorted(enumerate(HM),key=lambda q:q[1][1]):house(c,v,x,y,9.*(pop(t,44.5+i*.18,.25)+.01))
    top(c)
    if t>47.35:
        for i in range(5):q=pop(t,47.4+i*.13,.2);q>.02 and man(c,260+i*140,1120,5.2*q,((255,206,60),(120,200,255),(255,150,110),(150,235,170),(205,150,255))[i])
    big(c,'BUT A FEW PEOPLE',165,205,t,44.27,46.05,WH);big(c,'REFUSED TO GO',180,350,t,44.75,46.05,HI);big(c,'2020',290,240,t,46.07,47.4,HI);big(c,'5 PEOPLE',215,210,t,47.9,49.3,WH);big(c,'STILL THERE',190,360,t,47.75,49.3,GRH);return f,c
def seam(t):                                     # 50.86-53.2
    f,c=skyb(900);u=R(t,50.7,53.3);z=mix(1.25,1.5,u);c.translate(540,880);c.scale(z,z);c.translate(-mix(430,650,u),-mix(1000,1190,S(t,50.8,53.0)));under(c,t,1.,(-200,mix(250,980,S(t,50.8,53.0))),tun=0,town=0);c.identity_matrix();top(c);big(c,'MAYBE ENOUGH COAL',160,205,t,50.7,53.22,WH);big(c,'TO KEEP BURNING',170,350,t,51.1,53.22,FIR);return f,c
def end(t):                                      # 53.2-55
    v=cg(t,(53.0,985,1000,430,-60,.56,1500,850),(55.2,985,985,660,-170,.62,1500,850));f,c=land(v,TN,-1e4,.46);burn(c,v,t,1.,1.35);smoke(c,v,t,1.);top(c);big(c,'ANOTHER',170,195,t,53.02,60,WH);big(c,'250 YEARS',235,350,t,53.4,60,HI);P1(c,'AN ESTIMATE',46,540,1190,t,54.0,NV,190);return f,c
def scene(t):
    if t<3.06:return hook(t)
    if t<5.19:return loc(t)
    if t<7.2:f,c=photo('ph_smoke',t,5.19,7.2,'REAL PHOTO: CENTRALIA, 2006',.42,.5,1.0,1.13);big(c,'THE FIRE IS NOT',170,205,t,5.0,7.22,WH);big(c,'IN THE HOUSES',180,350,t,6.1,7.22,HI);return f,c
    if t<8.63:return under_(t)
    if t<10.9:return mines(t)
    if t<12.9:return tunnel(t)
    if t<15.85:return dump(t)
    if t<18.64:return slip(t)
    if t<20.86:f,c=photo('ph_trench',t,18.64,20.86,'REAL PHOTO: A FAILED TRENCH',.45,.5,1.0,1.13);big(c,'CREWS TRIED',185,205,t,18.45,20.88,WH);big(c,'AGAIN AND AGAIN',175,350,t,18.95,20.88,HI);return f,c
    if t<22.83:f,c=photo('ph_fire',t,20.86,22.83,'REAL PHOTO: THE FIRE, 1969',.42,.42,1.05,1.24);big(c,'BUT IT KEPT',180,205,t,20.7,22.85,WH);big(c,'FINDING COAL',185,350,t,21.15,22.85,FIR);return f,c
    if t<24.24:f,c=photo('ph_crack',t,22.83,24.24,'REAL PHOTO: ROAD SPLIT BY HEAT',.5,.6,1.0,1.12);big(c,'THE GROUND',185,205,t,22.65,24.26,WH);big(c,'GOT SO WARM',185,350,t,23.2,24.26,RDH);return f,c
    if t<25.84:return tom(t)
    if t<27.57:return snow(t)
    if t<34.07:return boy(t)
    if t<36.35:return depth(t)
    if t<38.74:return paid(t)
    if t<42.34:return gone(t)
    if t<44.43:return zipc(t)
    if t<49.26:return stay(t)
    if t<50.86:f,c=photo('ph_empty',t,49.26,50.86,'REAL PHOTO: CENTRALIA',.5,.5,1.0,1.12);big(c,'BENEATH THESE',175,205,t,49.05,50.88,WH);big(c,'EMPTY STREETS',180,350,t,49.4,50.88,HI);return f,c
    if t<53.2:return seam(t)
    return end(t)
##SUBS##
CUT=[3.06,5.19,7.2,8.63,10.9,12.9,15.85,18.64,20.86,22.83,24.24,25.84,27.57,34.07,36.35,38.74,42.34,44.43,49.26,50.86,53.2]
