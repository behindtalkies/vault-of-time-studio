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
P_={n:pic4(n) for n in('ph_rail','ph_club','ph_fish','ph_geo')};PB={}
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
TD,TN=pyr('TD.png'),pyr('TN.png');HZ=np.load('H.npy');MK=np.load('MK.npy').astype(np.float32);_g=json.load(open('geo25.json'));RIV,CAN,NEW_,CT,CS=[np.array(_g[k]) for k in('RIV','CAN','NEW','CT','CS')]
RDH=(255,140,122);NV=(24,34,54);HI=(255,206,60);LOP=(8,92,140);RDP=(170,26,28);GRP=(18,120,62);GRH=(130,240,160);BLH=(140,215,255);HAZE=(196,208,214);ZS=1.;BRP=(150,96,8)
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

lvm=lambda m:m/128*15.                           # metres below the sea to model height
BOT,OLD,NOW=lvm(-85),lvm(-61),lvm(-70.6)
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
R_=np.array(RIV);BR=CAN[0];JR=int(np.argmin(np.hypot(*(R_-BR).T)));UPR=R_[:JR+1];DNR=R_[JR:]
def hook(t):                                     # 0-2.33: the bowl fills
    v=cg(t,(-.3,660,610,560,150,.62,1450,830),(2.5,660,610,470,40,.56,1450,830));u=S(t,-.3,1.7);f,c=land(v,TD,mix(lvm(-82),OLD,u),t=t);fl(c,v,CAN[-150:],t,46);fl(c,v,NEW_[-110:],t,34);top(c);big(c,"CALIFORNIA'S",185,205,t,-.3,1.34,WH);big(c,'BIGGEST LAKE',185,350,t,-.3,1.34,HI);big(c,'WAS AN',180,205,t,1.36,2.36,WH);big(c,'ACCIDENT',215,360,t,1.46,2.4,RDH);return f,c
SL=(-115.83,33.30)
def loc(t):                                      # 2.33-3.9
    v=GC((2.2,-104,38,1250),(3.1,-114,35.5,3000),(4.0,-116,33.8,6200))(t,1.,800);f,c=earth(v,1.04);states(c,v,.45,3);f,c=up(f,c,v,'California',26*S(t,2.4,2.8),HI,.42,14);x,y=v.fwd([SL])[0];dot(c,x,y-20,pop(t,2.75),(60,170,255),28);topd(c,.75);capd(c);P1(c,'CALIFORNIA',50,x-120,y-190,t,2.5,BRP,190);big(c,'THE SALTON SEA',165,215,t,2.4,3.92,HI);return f,c
def dry(t):                                      # 3.9-7.19: the lake goes back down to dry desert
    v=cg(t,(3.8,660,600,620,-160,.60,1450,830),(7.3,660,610,430,60,.50,1450,830));u=S(t,4.2,5.9);f,c=land(v,mixT(TN,TD,S(t,4.1,5.6)),mix(NOW,lvm(-86),u) if u<1 else -1e4,t=t);top(c);y=int(round(mix(2026,1904,S(t,4.0,5.1))));big(c,str(y),290,235,t,3.7,5.66,HI);big(c,'IT WAS ALL',175,205,t,5.7,7.2,WH);big(c,'DRY DESERT',195,350,t,6.1,7.2,(255,200,120));return f,c
def skyb(yb,A=(.12,.38,.68),B=(.86,.90,.90)):
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);k=C.LinearGradient(0,0,0,yb);k.add_color_stop_rgb(0,*A);k.add_color_stop_rgb(1,*B);c.set_source(k);c.paint();return f,c
def wat_(c,x0,x1,y,yb,t,A=(40,150,214),B=(10,62,118),al=1.,amp=5):
    if yb-y<2:return
    k=C.LinearGradient(0,y,0,yb);k.add_color_stop_rgba(0,*[q/255 for q in A],al);k.add_color_stop_rgba(1,*[q/255 for q in B],al);fy=lambda x:y+amp*math.sin(x*.021+t*2.4)+amp*.6*math.sin(x*.047-t*3);c.move_to(x0,yb);[c.line_to(x,fy(x)) for x in range(int(x0),int(x1)+21,20)];c.line_to(x1,yb);c.close_path();c.set_source(k);c.fill();c.set_line_width(6);c.set_source_rgba(1,1,1,.8);[(c.move_to if x==int(x0) else c.line_to)(x,fy(x)) for x in range(int(x0),int(x1)+21,20)];c.stroke()
GP=[(-80,770),(60,770),(150,690),(230,560),(300,500),(370,600),(430,740),(500,900),(580,985),(690,1000),(800,985),(870,900),(930,760),(990,690),(1060,640),(1180,600)]
def ground(c,P=GP,yb=1980):
    c.move_to(P[0][0],yb);c.line_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.line_to(P[-1][0],yb);c.close_path();k=C.LinearGradient(0,480,0,1500);[k.add_color_stop_rgb(a,*q) for a,q in((0,(.72,.55,.40)),(.4,(.80,.62,.42)),(1,(.40,.27,.19)))];c.set_source(k);c.fill_preserve();c.set_line_width(9);c.set_source_rgb(.97,.87,.66);c.stroke()
def below(t):                                    # 7.19-10.16
    f,c=skyb(900);z=mix(1.,1.07,R(t,7.1,10.3));c.translate(600,900);c.scale(z,z);c.translate(-600,-900);sy=745;ground(c);c.save();c.rectangle(-80,0,150,H);c.clip();wat_(c,-80,100,sy,1980,t);c.restore();u=S(t,7.6,8.5)
    c.set_dash([30,18]);c.set_line_width(9);c.set_source_rgb(.45,.88,1);c.move_to(40,sy);c.line_to(mix(40,1130,u),sy);c.stroke();c.set_dash([]);q=S(t,8.2,9.2);c.set_line_width(13);rgb(c,HI,1);c.move_to(690,sy);c.line_to(690,mix(sy,985,q));c.stroke()
    for y in(sy,mix(sy,985,q)):c.move_to(652,y);c.line_to(728,y);c.stroke()
    man(c,790,952,3.2,(255,120,80));P1(c,'OCEAN',44,120,850,t,7.3,LOP,120);P1(c,'SEA LEVEL',46,520,sy-62,t,8.0,LOP,170);P1(c,f'{int(230*q)} FT DOWN',54,470,1070,t,8.4,BRP,230) if q>.05 else None;c.identity_matrix();top(c);big(c,'MORE THAN 200 FT',160,205,t,7.24,10.18,WH);big(c,'BELOW SEA LEVEL',165,350,t,8.9,10.18,BLH);return f,c
def bowl(t):                                     # 10.16-12.06
    v=cg(t,(10.0,660,605,470,-190,.42,1450,850),(12.2,660,605,420,190,.42,1450,850));f,c=land(v,TD);pl(c,v,np.r_[CT,CT[:1]],HI,13,S(t,10.2,11.2));top(c);big(c,'LIKE A GIANT',175,205,t,10.0,12.08,WH);big(c,'EMPTY BOWL',195,350,t,11.0,12.08,HI);return f,c
def canal(t):                                    # 12.06-16.56
    v=cg(t,(11.9,760,820,900,-150,.95,1450,820),(14.0,1080,950,900,0,.95,1450,820),(16.7,1240,1000,820,120,.95,1450,820));f,c=land(v,mixT(TD,TN,S(t,12.4,13.3)));fl(c,v,R_,t,52);pl(c,v,CAN,HI,17,S(t,13.9,15.6));top(c);lb(c,v,'FARMS',56,940,980,t,12.7,GRP,-20,130) if t<15.4 else None;lb(c,v,'CANAL',56,1130,1165,t,14.6,BRP,90,140);lb(c,v,'COLORADO RIVER',52,1560,720,t,15.0,LOP,0,265);big(c,'NEW FARMS',185,205,t,12.1,13.74,GRH);big(c,'NEEDED WATER',170,350,t,12.56,13.74,WH);big(c,'SO THEY CUT',170,205,t,13.78,16.58,WH);big(c,'A CANAL',210,355,t,14.5,16.58,HI);return f,c
def flood(t):                                    # 16.56-19.1
    v=cg(t,(16.4,1500,960,680,210,.85,1450,820),(17.9,1490,1050,480,110,.77,1450,820),(19.2,1475,1090,390,40,.72,1450,820));f,c=land(v,TN);k=S(t,16.7,18.6);fl(c,v,R_,t,mix(46,130,k),mix(260,620,k));pl(c,v,CAN,HI,15);p=vp(v,*BR,1);z=(t*1.6)%1;c.set_line_width(12*(1-z)+2);c.set_source_rgba(1,.25,.2,(1-z)*k);c.arc(p[0],p[1],30+130*z,0,7);c.stroke();top(c);big(c,'1905',300,240,t,16.6,18.1,HI);big(c,'THE RIVER',185,205,t,18.12,19.12,WH);big(c,'FLOODED',215,355,t,18.4,19.12,RDH);return f,c
def brk_(t):                                     # 19.1-20.64: the bank gives way
    f,c=skyb(640,(.30,.36,.44),(.72,.74,.72));z=mix(1.0,1.10,R(t,19,20.7));c.translate(560,850);c.scale(z,z);c.translate(-560,-850);u=S(t,19.2,20.0);k=C.LinearGradient(0,620,0,1900);k.add_color_stop_rgb(0,.80,.64,.44);k.add_color_stop_rgb(1,.55,.40,.27);c.set_source(k);c.rectangle(-60,620,1240,1400);c.fill()
    c.move_to(-60,600);c.line_to(520,600);c.line_to(430,1980);c.line_to(-60,1980);c.close_path();k=C.LinearGradient(0,600,0,1700);k.add_color_stop_rgb(0,.42,.52,.52);k.add_color_stop_rgb(1,.36,.40,.36);c.set_source(k);c.fill();c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(46):q=(i*.618)%1;y=(i*61.7+t*520)%1400+600;d=(y-600)/1300;x=mix(-40,mix(500,430,d),q);c.set_line_width(3+5*d);c.set_source_rgba(.86,.93,.92,.5);c.move_to(x,y);c.line_to(x-3,y+30+60*d);c.stroke()
    bk=lambda y:mix(520,440,(y-600)/1380);ya,yb=mix(880,790,u),mix(900,1090,u)
    if u>0:
        c.move_to(bk(ya)-20,ya);c.curve_to(760,ya+10,960,ya-40,1180,ya-100);c.line_to(1180,yb+260);c.curve_to(900,yb+130,700,yb+40,bk(yb)-20,yb);c.close_path();c.set_source_rgba(.44,.58,.58,1);c.fill_preserve();c.save();c.clip()
        for i in range(90):q=(i*.618)%1;x=(i*83.1+t*1250)%860+400;d=clip((x-450)/700);y=mix(mix(ya,yb,q),mix(ya-90,yb+240,q),d);c.set_line_width(5+5*(i%3==0));c.set_source_rgba(1,1,1,.72);c.move_to(x,y);c.line_to(x+70,y+(q-.45)*28);c.stroke()
        c.restore()
        for i in range(34):r=((i*.37+t*1.5)%1);a=i*2.4;c.set_source_rgba(1,1,1,.7*(1-r));c.arc(560+260*r+30*math.cos(a),mix(ya,yb,(i*.31)%1)-120*r*(1-r)*abs(math.sin(a))*3,12+24*r,0,7);c.fill()
    for y0,y1 in((600,ya),(yb,1980)):
        if y1-y0<6:continue
        c.move_to(bk(y0)-26,y0);c.line_to(bk(y1)-40,y1);c.line_to(bk(y1)+130+(y1-600)*.05,y1);c.line_to(bk(y0)+60+(y0-600)*.05,y0);c.close_path();c.set_source_rgb(.60,.43,.28);c.fill();c.move_to(bk(y0)-10,y0);c.line_to(bk(y1)-10,y1);c.line_to(bk(y1)+54,y1);c.line_to(bk(y0)+26,y0);c.close_path();c.set_source_rgb(.78,.60,.40);c.fill()
    c.identity_matrix();top(c);big(c,'IT BROKE',190,205,t,18.95,20.66,WH);big(c,'THROUGH',210,355,t,19.5,20.66,RDH);return f,c
def pour(t):                                     # 20.64-23.21
    v=cg(t,(20.5,1250,1080,620,0,.8,1450,820),(21.9,960,900,720,80,.8,1450,820),(23.3,720,680,600,100,.68,1450,830));u=clip((t-20.4)/1.9);f,c=land(v,TN,mix(lvm(-84),lvm(-71),S(t,21.8,23.3)) if t>21.8 else -1e4,t=t);fl(c,v,UPR,t,96,560);n=int(len(CAN)*u);n>3 and fl(c,v,CAN[:n],t,84,620);m=int(len(NEW_)*clip((u-.35)/.65));m>3 and fl(c,v,NEW_[:m],t,58,560);top(c);big(c,'MOST OF THE RIVER',160,205,t,20.5,22.3,WH);big(c,'POURED IN',200,355,t,21.6,22.3,BLH);big(c,'INTO THE DESERT',165,205,t,22.32,23.24,HI);return f,c
def town(t):                                     # 25.28-27.2
    f,c=skyb(900,(.30,.40,.52),(.88,.80,.66));z=mix(1.,1.07,R(t,25.2,27.3));c.translate(540,900);c.scale(z,z);c.translate(-540,-900)
    c.set_source_rgb(.62,.50,.42);c.move_to(-60,900);[c.line_to(x,800-70*abs(math.sin(x*.007+1))-26*math.sin(x*.02)) for x in range(-60,1160,20)];c.line_to(1160,1300);c.line_to(-60,1300);c.close_path();c.fill();c.set_source_rgb(.82,.66,.46);c.rectangle(-60,1090,1240,900);c.fill()
    for x,w,h,cl,k in((60,210,190,(.76,.44,.30),0),(300,250,240,(.90,.82,.66),1),(590,200,180,(.55,.60,.50),0),(820,230,220,(.80,.70,.52),1)):
        c.set_source_rgb(*cl);c.rectangle(x,1120-h,w,h);c.fill()
        if k:c.rectangle(x-8,1120-h-60,w+16,66);c.fill()
        else:c.move_to(x-20,1120-h);c.line_to(x+w/2,1120-h-90);c.line_to(x+w+20,1120-h);c.close_path();c.set_source_rgb(.36,.24,.18);c.fill()
        c.set_source_rgb(.18,.16,.18);c.rectangle(x+w/2-24,1040,48,80);c.fill()
        for xx in(x+22,x+w-62):c.set_source_rgb(.98,.88,.56);c.rectangle(xx,1120-h+34,40,46);c.fill()
    su,ww,hh=text2('SALTON',58,(60,30,20));c.set_source_surface(su,425-ww/2,848-hh/2);c.paint();u=S(t,25.4,26.9);wat_(c,-60,1140,mix(1130,905,u),1980,t,al=.86,amp=8)
    for i,x in enumerate((180,690,960)):c.save();c.translate(x+14*math.sin(t*1.4+i),mix(1130,905,u)-4);c.rotate(.2*math.sin(t*2+i));c.set_source_rgb(.50,.34,.22);c.rectangle(-36,-16,72,30);c.fill();c.restore()
    c.identity_matrix();top(c);big(c,'A WHOLE TOWN',170,205,t,25.1,27.22,WH);big(c,'UNDERWATER',195,350,t,26.2,27.22,BLH);return f,c
def newl(t):                                     # 27.2-29.18
    v=cg(t,(27.0,660,600,430,180,.50,1450,840),(29.3,680,640,640,-60,.62,1450,840));f,c=land(v,TN,OLD,t=t);pl(c,v,np.r_[CT,CT[:1]],HI,12,S(t,27.3,28.3));top(c);lb(c,v,'SALTON SEA',62,660,600,t,28.0,LOP,0,240);big(c,'CALIFORNIA HAD',165,205,t,27.05,29.2,WH);big(c,'A NEW LAKE',195,350,t,28.2,29.2,HI);return f,c
def palm(c,x,y,s,t):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(18*s);c.set_source_rgb(.45,.30,.18);c.move_to(x,y);c.curve_to(x+10*s,y-120*s,x+34*s,y-200*s,x+30*s,y-300*s);c.stroke();c.set_line_width(20*s);c.set_source_rgb(.10,.48,.26)
    for a in(-2.9,-2.3,-1.7,-1.1,-.5,.05):b=a+.05*math.sin(t*2+a);c.move_to(x+30*s,y-300*s);c.curve_to(x+30*s+70*s*math.cos(b),y-300*s+90*s*math.sin(b),x+30*s+120*s*math.cos(b),y-290*s+80*s*math.sin(b),x+30*s+160*s*math.cos(b),y-250*s+60*s*math.sin(b));c.stroke()
def umb(c,x,y,s,A):
    c.set_line_width(8*s);c.set_source_rgb(.95,.95,.95);c.move_to(x,y);c.line_to(x,y-150*s);c.stroke()
    for i in range(6):a0=math.pi+i*math.pi/6;c.move_to(x,y-120*s);c.arc(x,y-120*s,96*s,a0,a0+math.pi/6);c.close_path();c.set_source_rgb(*(A if i%2 else (1,1,1)));c.fill()
def beach(t):                                    # 29.18-31.52
    f,c=skyb(820,(.05,.50,.82),(.99,.90,.70));z=mix(1.06,1.,R(t,29.1,31.6));c.translate(540,850);c.scale(z,z);c.translate(-540,-850);c.set_source_rgb(1,.86,.36);c.arc(830,610,72,0,7);c.fill();c.set_source_rgb(.66,.50,.46);c.move_to(-60,830);[c.line_to(x,790-60*abs(math.sin(x*.006+.6))) for x in range(-60,1160,20)];c.line_to(1160,840);c.line_to(-60,840);c.close_path();c.fill();wat_(c,-60,1140,822,1060,t,(30,170,206),(20,130,176))
    x=mix(-200,1300,R(t,29.0,31.7));c.save();c.translate(x,890+5*math.sin(t*9));c.rotate(-.05);c.move_to(-110,-6);c.line_to(120,-34);c.line_to(76,22);c.line_to(-100,22);c.close_path();c.set_source_rgb(.90,.16,.14);c.fill();c.set_source_rgb(1,1,1);c.rectangle(-40,-46,46,26);c.fill();man(c,-14,-50,1.9,(255,214,150));c.restore()
    for i in range(16):r=(i*.31+t*2)%1;c.set_source_rgba(1,1,1,.8*(1-r));c.arc(x-120-150*r,908-30*math.sin(r*3.1)*(i%3),9+10*r,0,7);c.fill()
    k=C.LinearGradient(0,1040,0,1500);k.add_color_stop_rgb(0,.98,.87,.62);k.add_color_stop_rgb(1,.90,.72,.44);c.move_to(-60,1064);c.curve_to(300,1030,700,1090,1160,1040);c.line_to(1160,1980);c.line_to(-60,1980);c.close_path();c.set_source(k);c.fill();palm(c,90,1130,1.3,t);palm(c,1000,1120,1.1,t+1)
    for i,(x,s,A) in enumerate(((300,1.05,(.90,.25,.22)),(560,.95,(.10,.50,.82)),(790,1.0,(.98,.66,.12)))):umb(c,x,1150,s,A);man(c,x-70,1140,2.7,(255,170,130));man(c,x+66,1144+4*math.sin(t*5+i),2.5,((90,190,255),(255,210,80),(240,110,170))[i])
    c.identity_matrix();top(c);big(c,'BY THE 1960s',180,205,t,29.0,30.2,HI);big(c,'A BEACH RESORT',165,205,t,30.22,31.55,WH);return f,c
def yos(t):                                      # 31.52-33.79
    f,c=skyb(1180,(.07,.20,.40),(.38,.62,.80));z=mix(1.,1.09,R(t,31.4,33.9));c.translate(540,900);c.scale(z,z);c.translate(-540,-900);c.set_source_rgb(.12,.18,.28);c.rectangle(-100,1180,W+200,1000);c.fill();a,b=S(t,31.45,32.3),S(t,32.5,33.1)
    for x,h,cl,s_,ty in((300,560*a,(30,150,214),'SALTON SEA',0),(780,400*b,(60,130,84),'YOSEMITE',1)):
        if h<4:continue
        k=C.LinearGradient(0,1180-h,0,1180);k.add_color_stop_rgb(0,*[q/255*1.15 for q in cl]);k.add_color_stop_rgb(1,*[q/255*.7 for q in cl]);c.rectangle(x-150,1180-h,300,h);c.set_source(k);c.fill_preserve();c.set_line_width(7);c.set_source_rgba(1,1,1,.9);c.stroke();n=int(h//72)
        for r in range(n):
            for i in range(4):man(c,x-102+i*68,1180-26-r*72,2.0,((255,226,120),(255,170,120),(200,235,255))[(i+r)%3])
        P1(c,s_,48,x,1180-h-54,t,31.4 if ty==0 else 32.5,LOP if ty==0 else GRP,170)
    c.identity_matrix();top(c);big(c,'MORE VISITORS',170,205,t,31.35,33.82,WH);big(c,'THAN YOSEMITE',170,350,t,32.6,33.82,HI);return f,c
def noout(t):                                    # 33.79-35.98
    v=cg(t,(33.6,660,600,560,-120,.75,1450,840),(36.1,660,600,520,120,.75,1450,840));f,c=land(v,TN,NOW,t=t);fl(c,v,CAN[-130:],t,34,200);fl(c,v,NEW_[-100:],t,28,200);top(c);o_=vp(v,650,590)
    for i,(x,y) in enumerate(((505,640),(700,410),(800,560))):
        q=vp(v,x,y);p=S(t,34.1+i*.22,34.6+i*.22);p>0 and arrow(c,(mix(o_[0],q[0],.45),mix(o_[1],q[1],.45)),(mix(o_[0],q[0],.45+.45*p),mix(o_[1],q[1],.45+.45*p)),1,BLH,24);cross(c,q[0],q[1],pop(t,34.65+i*.22),56)
    big(c,'NO RIVER',190,205,t,33.6,36.0,WH);big(c,'FLOWS OUT',200,355,t,34.5,36.0,RDH);return f,c
def cry(c,x,y,r,a=1.):c.set_source_rgba(1,1,1,a);c.save();c.translate(x,y);c.rotate(.4);c.rectangle(-r,-r,2*r,2*r);c.fill_preserve();c.set_line_width(2.5);c.set_source_rgba(.6,.72,.82,a);c.stroke();c.restore()
BP=[(-80,700),(90,720),(180,800),(270,960),(380,1080),(540,1110),(700,1080),(810,960),(900,800),(990,720),(1180,700)]
def evap(t):                                     # 35.98-39.17
    f,c=skyb(900,(.16,.46,.76),(.98,.88,.66));z=mix(1.,1.06,R(t,35.9,39.3));c.translate(540,950);c.scale(z,z);c.translate(-540,-950);sx,sy=850,560;k=C.RadialGradient(sx,sy,20,sx,sy,230);k.add_color_stop_rgba(0,1,.95,.6,.9);k.add_color_stop_rgba(1,1,.8,.3,0);c.set_source(k);c.arc(sx,sy,230,0,7);c.fill();c.set_source_rgb(1,.88,.36);c.arc(sx,sy,66+3*math.sin(t*5),0,7);c.fill();y=mix(815,905,S(t,36.4,38.9));wat_(c,60,1020,y,1130,t);ground(c,BP);rr=np.random.default_rng(8)
    c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(14):
        r=((i*.37+t*.55)%1);x=270+i*42;yy=y-20-r*250;c.set_line_width(13);c.set_source_rgba(1,1,1,.75*math.sin(math.pi*r));c.move_to(x+14*math.sin(yy*.03),yy);[c.line_to(x+14*math.sin((yy-k*14)*.03),yy-k*14) for k in range(1,6)];c.stroke()
    n=int(18+120*S(t,37.4,38.9))
    for i in range(n):x=rr.uniform(290,790);yb=1096-abs(x-540)**2/640.;yy=min(yb-rr.uniform(0,26),yb);d=clip((t-36.2-i*.012)/.7);cry(c,x,mix(y+30,yy,d*d) if i>18 else yy,rr.uniform(8,15))
    P1(c,'SALT',60,540,1010,t,37.6,NV,120);c.identity_matrix();top(c);big(c,'WATER',190,205,t,35.8,37.4,BLH);big(c,'EVAPORATES',195,350,t,36.5,37.4,WH);big(c,'THE SALT',190,205,t,37.42,39.2,WH);big(c,'STAYS BEHIND',180,350,t,38.0,39.2,HI);return f,c
def jars(t):                                     # 39.17-41.82
    f,c=skyb(1250,(.05,.14,.28),(.16,.36,.52));c.set_source_rgb(.32,.24,.18);c.rectangle(0,1150,W,800);c.fill();c.set_source_rgb(.45,.34,.25);c.rectangle(0,1150,W,16);c.fill();rr=np.random.default_rng(2)
    for x,n,cl,s_,a,m in((285,34,((70,170,220),(24,96,150)),'OCEAN',39.3,1),(795,68,((90,176,150),(40,104,96)),'SALTON SEA',39.6,2)):
        p=pop(t,a,.25)
        if p<.05:continue
        c.save();c.translate(x,1150);c.scale(p,p);wat_(c,-168,168,-440,-8,t+x,*cl,amp=4)
        for i in range(n):
            u=clip((t-a-.3-i*.014)/.6);px_,ly=rr.uniform(-140,140),rr.uniform(0,1);yy=-22-ly*(n*2.6)*(1-abs(px_)/230);u>0 and cry(c,px_,mix(-430,yy,u*u),13)
        c.set_line_width(12);c.set_source_rgba(.92,.97,1,.95);c.move_to(-176,-520);c.line_to(-176,-6);c.line_to(176,-6);c.line_to(176,-520);c.stroke();c.set_line_width(18);c.set_source_rgba(1,1,1,.28);c.move_to(-140,-470);c.line_to(-140,-60);c.stroke();c.restore();P1(c,s_,52,x,560,t,a+.15,LOP if m==1 else GRP,200)
    top(c);big(c,'TWICE AS SALTY',170,205,t,39.0,41.85,WH);big(c,'AS THE OCEAN',175,350,t,40.5,41.85,BLH);return f,c
def shrink(t):                                   # 45.07-46.1
    v=cg(t,(44.9,660,600,520,60,.72,1450,840),(46.3,660,600,470,-40,.70,1450,840));f,c=land(v,TN,mix(OLD,lvm(-76),S(t,45.1,46.0)),t=t);pl(c,v,np.r_[CT,CT[:1]],(255,90,74),13,1,24,[24,16]);top(c);big(c,'THE LAKE IS',175,205,t,44.9,46.13,WH);big(c,'SHRINKING',210,355,t,45.4,46.13,RDH);return f,c
def dust(t):                                     # 46.1-48.97
    f,c=skyb(1100,(.52,.40,.26),(.92,.74,.46));z=mix(1.,1.07,R(t,46,49));c.translate(540,950);c.scale(z,z);c.translate(-540,-950);c.set_source_rgb(.62,.46,.30);c.move_to(-60,960);[c.line_to(x,900-60*abs(math.sin(x*.006))) for x in range(-60,1160,20)];c.line_to(1160,1200);c.line_to(-60,1200);c.close_path();c.fill();c.set_source_rgb(.74,.56,.36);c.rectangle(-60,1090,1240,900);c.fill()
    def puff(i,s0,al,y0,y1):
        s=.6+(i*.37)%1;x=(i*131.7+t*(420+260*s))%1700-300;y=y0+(i*.618%1)*(y1-y0)+20*math.sin(t*2+i);r=s0*(.7+.8*((i*.29)%1));k=C.RadialGradient(x,y,r*.1,x,y,r);k.add_color_stop_rgba(0,.86,.68,.42,al);k.add_color_stop_rgba(1,.80,.60,.34,0);c.set_source(k);c.arc(x,y,r,0,7);c.fill()
    for i in range(26):puff(i,210,.55,560,1040)
    for x,w,h,cl in((90,190,150,(.86,.82,.76)),(330,220,170,(.60,.72,.78)),(610,190,150,(.88,.74,.58)),(840,200,165,(.70,.78,.66))):
        c.set_source_rgb(*cl);c.rectangle(x,1130-h,w,h);c.fill();c.move_to(x-22,1130-h);c.line_to(x+w/2,1130-h-84);c.line_to(x+w+22,1130-h);c.close_path();c.set_source_rgb(.42,.26,.22);c.fill();c.set_source_rgb(.25,.2,.2);c.rectangle(x+w/2-20,1060,40,70);c.fill()
        for xx in(x+20,x+w-56):c.set_source_rgb(1,.90,.6);c.rectangle(xx,1130-h+36,36,40);c.fill()
    for i,x in enumerate((300,570,800)):man(c,x+8*math.sin(t*4+i),1132,2.7,((255,120,80),(60,130,230),(240,110,170))[i])
    for i in range(30):puff(i+40,170,.50,800,1180)
    c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(24):y=520+(i*61.7)%640;x=(i*173.3+t*1300)%1500-250;c.set_line_width(5);c.set_source_rgba(1,.90,.70,.55);c.move_to(x,y);c.line_to(x+130,y-6);c.stroke()
    c.identity_matrix();top(c);big(c,'WIND BLOWS',180,205,t,45.95,47.48,WH);big(c,'TOXIC DUST',200,355,t,46.5,47.48,HI);big(c,'INTO NEARBY',175,205,t,47.5,49.0,WH);big(c,'TOWNS',220,360,t,47.85,49.0,RDH);return f,c
def deep(t):                                     # 48.97-51.54: down below the lake
    u=S(t,49.05,50.4);cy=mix(700,1960,u);f,c=skyb(900,(.12,.40,.70),(.86,.90,.90));z=mix(1.05,1.0,u);c.translate(540,860);c.scale(z,z);c.translate(-540,-cy);X0,X1=-80,1180
    c.set_source_rgb(.70,.54,.38);c.move_to(X0,650);c.curve_to(200,640,240,760,400,770);c.line_to(700,770);c.curve_to(840,760,880,640,X1,650);c.line_to(X1,3200);c.line_to(X0,3200);c.close_path();c.fill()
    for i,(ya,cl) in enumerate(((880,(.60,.45,.32)),(1110,(.52,.38,.28)),(1340,(.45,.32,.25)),(1580,(.40,.27,.22)),(1800,(.36,.22,.19)),(2140,(.30,.17,.16)),(2380,(.42,.14,.10)))):
        c.set_source_rgb(*cl);c.move_to(X0,ya);[c.line_to(x,ya+22*math.sin(x*.006+i*2)) for x in range(X0,X1+20,20)];c.line_to(X1,3200);c.line_to(X0,3200);c.close_path();c.fill()
    c.save();c.move_to(X0,650);c.curve_to(200,640,240,760,400,770);c.line_to(700,770);c.curve_to(840,760,880,640,X1,650);c.close_path();c.clip();wat_(c,X0,X1,690,800,t);c.restore();gl=.6+.4*math.sin(t*3)
    k=C.RadialGradient(540,1960,40,540,1960,560);k.add_color_stop_rgba(0,.45,1,.80,.55*gl+.25);k.add_color_stop_rgba(1,.1,.7,.5,0);c.set_source(k);c.arc(540,1960,560,0,7);c.fill();c.move_to(60,1960);c.curve_to(140,1800,380,1830,540,1810);c.curve_to(760,1790,980,1830,1030,1960);c.curve_to(980,2110,700,2090,540,2110);c.curve_to(330,2120,120,2100,60,1960);c.close_path();k=C.LinearGradient(0,1810,0,2110);k.add_color_stop_rgb(0,.40,.95,.78);k.add_color_stop_rgb(1,.06,.48,.44);c.set_source(k);c.fill_preserve();c.set_line_width(8);c.set_source_rgba(1,1,1,.85);c.stroke();rr=np.random.default_rng(6)
    for i in range(44):x,y=rr.uniform(150,930),rr.uniform(1850,2070);y+=9*math.sin(t*2+i);c.set_source_rgba(1,1,1,.55+.4*math.sin(t*5+i));c.arc(x,y,rr.uniform(4,10),0,7);c.fill()
    c.identity_matrix();top(c);P1(c,'LITHIUM WATER',58,540,1060,t,50.4,GRP,270);big(c,'DEEP BELOW',185,205,t,48.8,50.55,WH);big(c,'THE LAKE',185,350,t,49.7,50.55,BLH);big(c,'THERE IS',175,205,t,50.57,51.56,WH);big(c,'A TREASURE',190,350,t,50.8,51.56,HI);return f,c
def ecar(c,x,y,s,cl):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-46,8);c.curve_to(-50,-8,-34,-10,-28,-12);c.curve_to(-14,-32,16,-32,28,-12);c.curve_to(48,-10,50,0,46,8);c.close_path();rgb(c,cl,1);c.fill();c.move_to(-20,-12);c.curve_to(-10,-26,12,-26,20,-12);c.close_path();c.set_source_rgb(.75,.92,1);c.fill()
    for k in(-26,26):c.set_source_rgb(.07,.07,.1);c.arc(k,9,10,0,7);c.fill();c.set_source_rgb(.8,.8,.85);c.arc(k,9,4,0,7);c.fill()
    c.move_to(4,-7);c.line_to(-7,4);c.line_to(-1,4);c.line_to(-5,13);c.line_to(8,0);c.line_to(1,0);c.close_path();c.set_source_rgb(1,.95,.3);c.fill();c.restore()
def cars(t):                                     # 52.6-55
    f,c=skyb(1920,(.03,.20,.20),(.06,.46,.40));n=int(7*11*S(t,52.5,53.9))
    for i in range(77):
        if i<n:r,q=divmod(i,7);x=105+q*145+(24*math.sin(t*1.2+r)) ;ecar(c,x,520+r*62,1.30*pop(t,52.5+1.4*i/77*.6,.2) or .01,((90,220,190),(255,206,70),(130,200,255),(255,140,120))[(q+r*3)%4])
    top(c);u=S(t,52.5,53.7);big(c,f'{int(round(375*u/5)*5)} MILLION',200,215,t,52.42,60,HI);big(c,'ELECTRIC CARS',175,360,t,53.8,60,WH);return f,c
def scene(t):
    if t<2.33:return hook(t)
    if t<3.9:return loc(t)
    if t<7.19:return dry(t)
    if t<10.16:return below(t)
    if t<12.06:return bowl(t)
    if t<16.56:return canal(t)
    if t<19.1:return flood(t)
    if t<20.64:return brk_(t)
    if t<23.21:return pour(t)
    if t<25.28:f,c=photo('ph_rail',t,23.21,25.28,'REAL PHOTO: THE 1905 FLOOD',.5,.5,1.0,1.14);big(c,'IT TOOK NEARLY',165,205,t,23.0,25.3,WH);big(c,'2 YEARS TO STOP',165,350,t,24.0,25.3,HI);return f,c
    if t<27.2:return town(t)
    if t<29.18:return newl(t)
    if t<31.52:return beach(t)
    if t<33.79:return yos(t)
    if t<35.98:return noout(t)
    if t<39.17:return evap(t)
    if t<41.82:return jars(t)
    if t<43.18:f,c=photo('ph_fish',t,41.82,43.18,'REAL PHOTO: 2009',.5,.5,1.0,1.12);big(c,'MOST OF THE FISH',160,205,t,41.65,43.2,WH);big(c,'ARE DEAD',205,355,t,42.12,43.2,RDH);return f,c
    if t<45.07:f,c=photo('ph_club',t,43.18,45.07,'REAL PHOTO: YACHT CLUB, 2007',.5,.5,1.0,1.12);big(c,'OLD RESORTS',175,205,t,43.0,45.1,WH);big(c,'ABANDONED',200,355,t,44.2,45.1,RDH);return f,c
    if t<46.1:return shrink(t)
    if t<48.97:return dust(t)
    if t<51.54:return deep(t)
    if t<52.6:f,c=photo('ph_geo',t,51.54,52.6,'REAL PHOTO: PLANT AT THE LAKE',.36,.5,1.0,1.12);big(c,'ENOUGH',190,205,t,51.4,52.62,WH);big(c,'LITHIUM FOR',185,350,t,51.7,52.62,HI);return f,c
    return cars(t)
##SUBS##
CUT=[2.33,3.9,7.19,10.16,12.06,16.56,19.1,20.64,23.21,25.28,27.2,29.18,31.52,33.79,35.98,39.17,41.82,43.18,45.07,46.1,48.97,51.54,52.6]
