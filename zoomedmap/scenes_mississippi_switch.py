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
P_={n:pic4(n) for n in('ph_gate','ph_gate2','ph_flood','ph_no','ph_fisk')};PB={}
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
def stone(c,x,y,r,a,g,tint=(1,.95,.86)):
    c.new_path();[c.line_to(x+r*(1+.18*math.sin(i*2.3+a))*math.cos(a+i*1.047),y+r*.86*(1+.18*math.sin(i*2.3+a))*math.sin(a+i*1.047)) for i in range(6)];c.close_path();c.set_source_rgb(*[g*q for q in tint]);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(*[g*q*.55 for q in tint]);c.stroke()
def warr(c,x0,y,x1,col,t,al=1,n=3,w=17):           # moving water arrows, side view
    L=x1-x0;d=1 if L>0 else -1
    for i in range(n):
        u=(t*.55+i/n)%1;x=x0+L*u;a=al*math.sin(math.pi*u)
        if a>.05:c.push_group();arrow(c,(x-d*62,y),(x+d*62,y),1,col,w);c.pop_group_to_source();c.paint_with_alpha(a)
def crystal(c,x,y,r,al=1):
    c.save();c.translate(x,y);c.rotate(.5);c.set_source_rgba(1,1,1,.95*al);c.rectangle(-r,-r,2*r,2*r);c.fill();c.set_source_rgba(.70,.76,.86,al);c.rectangle(-r*.1,-r*.1,r*1.1,r*1.1);c.fill();c.restore()

GG=json.load(open('geo20.json'));MS,AT,TE,LF=[np.array(GG[k]) for k in('MS','AT','TE','LF')];GATE,NO_,BR,MC=[tuple(GG[k]) for k in('GATE','NO','BR','MC')]
RDH=(255,140,122);NV=(24,34,54);YL=(255,196,40);SAL=(70,215,200);BLL=(8,92,140);RDP=(170,26,28);BRN=(150,96,8);CNC=(206,210,214)
class ML(Layer):
    def __init__(s,n,x0,y0,k,fe):super().__init__(n,(-100,-99,40,41),fe);s.x0,s.y0,s.x1,s.y1=x0,y0,x0+s.w*k,y0+s.h*k
LW,LA_,LC=ML('L_w',*GG['W0'],8.,1),ML('L_a',0,0,1.,260),ML('L_c',*GG['C0'],.125,330)
J_=int(np.argmin(np.hypot(*(MS-np.array(AT[0])).T)));MSu,MSd=MS[:J_+1],MS[J_:]
def bm(t,K,dk=.96,ti=.16,rot=(0,0,0,1)):
    v=track(K)(t);f=np.full((H,W,4),(150,120,60,255),np.uint8);f=LW.draw(f,v);f=LA_.draw(f,v);u=clip((v.k-1.3)/.9)
    if u>0:f=LC.draw(f,v,u)
    f=cv2.convertScaleAbs(f,alpha=dk);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);f,c=tilt(f,c,ti,mix(rot[0],rot[1],R(t,rot[2],rot[3])));return f,c,v
xy=lambda v,p:scr([p],v)[0]
def top(c):topd(c,.72);capd(c)
def riv(c,v,P,t,w,col=WAT,al=1,sp=240,u=1.,gap=112):
    if u<1:P=cutline(P,u)
    r=W/v.k;m=(np.abs(P[:,0]-v.cx)<r*1.0)&(np.abs(P[:,1]-v.cy)<r*1.5)
    e=np.flatnonzero(np.diff(np.r_[0,m.astype(int),0]))
    for a,b in zip(e[::2],e[1::2]):
        if b-a>1:flow(c,scr(P[a:b],v),t*sp,w,col,al,gap)
def gate(c,x,y,s,op=.0,sh=0.,t=0):                # concrete gates, drawn upright on the map
    if s<=0:return
    c.save();c.translate(x+sh*6*math.sin(t*47),y+sh*5*math.sin(t*61));c.scale(s,s);c.set_source_rgba(0,0,0,.45);c.rectangle(-104,-40,214,92);c.fill()
    c.set_source_rgb(*[q/255*.72 for q in CNC]);c.rectangle(-110,-46,220,92);c.fill();c.set_source_rgb(*[q/255 for q in CNC]);c.rectangle(-116,-58,232,24);c.fill()
    for i in range(5):
        X=-94+i*39;c.set_source_rgb(.12,.42,.72);c.rectangle(X,-32,31,76);c.fill();c.set_source_rgb(.80,.16,.13);c.rectangle(X,-32,31,76*(1-op));c.fill()
    c.set_line_width(5);c.set_source_rgb(.08,.12,.2);c.rectangle(-116,-58,232,104);c.stroke();c.restore()
WHO=((0,2325,1900,4300),(2.62,2250,1750,3750))
def whole(t,K,rot,push=0.,**k):
    f,c,v=bm(t,K,rot=rot,**k);riv(c,v,MS,t,46);return f,c,v
def hook(t):                                     # 0-2.61
    f,c,v=whole(t,((0,1880,1430,3500),(2.65,1960,1560,3900)),(-3,1,0,2.6));p=.10+.30*abs(math.sin(t*3.0))+.45*S(t,1.2,2.3);Q=cutline(scr(AT,v),p);lin(c,Q,30,YL,1,46);x,y=Q[-1];dot(c,x,y,1,YL,26);g=xy(v,GATE);gate(c,*g,.62,.3,.5,t)
    n=xy(v,NO_);dot(c,*n,1,(255,70,60),26);P1(c,'NEW ORLEANS',50,n[0]-30,n[1]-86,t,-1,RDP,215);top(c);big(c,'THIS RIVER WANTS',150,205,t,-.3,1.48,WH);big(c,'TO LEAVE',215,365,t,-.3,1.48,YE);big(c,'LEAVING',200,205,t,1.52,2.63,YE);big(c,'NEW ORLEANS',165,360,t,1.76,2.63,RDH);return f,c
def route(t):                                    # 5.35-10.16
    f,c,v=bm(t,((5.3,900,560,1500),(6.3,1000,700,1900),(9.2,2250,1820,4000),(10.2,2325,1900,4250)),rot=(3,-2,5.3,10.2));u=S(t,5.9,9.9);riv(c,v,MSu,t,46);riv(c,v,MSd,t,46,u=max(.02,u));g=xy(v,GATE);dot(c,*g,pop(t,5.6),YE,30);Q=cutline(scr(MSd,v),max(.02,u));x,y=Q[-1];dot(c,x,y,1,WH,24)
    if t<7.6:P1(c,'THIS SPOT',50,g[0]-10,g[1]-84,t,5.7,NV,180)
    for p,n,a in((BR,'BATON ROUGE',8.45),(NO_,'NEW ORLEANS',9.5)):q=xy(v,p);dot(c,*q,pop(t,a-.1),(255,70,60),22);P1(c,n,46,q[0]+(90 if n[0]=='B' else -10),q[1]-74,t,a,RDP,210)
    top(c);big(c,f'{int(round(300*u/5)*5)} MILES',215,240,t,6.5,10.2,YE);big(c,'FROM HERE',180,215,t,5.45,6.46,WH);return f,c
def short(t):                                    # 10.16-14.48
    f,c,v=bm(t,((10.1,2100,1750,3900),(11.6,1600,1560,3500),(14.6,1560,1500,3300)),rot=(-2,2,10.1,14.5));u=S(t,10.7,13.3);riv(c,v,MS,t,40,al=.75);Q=cutline(scr(AT,v),u);lin(c,Q,34,YL,1,46);flow(c,Q,t*420,34,YL,1,100,arr=(90,50,0));dot(c,*Q[-1],1,WH,24);g=xy(v,GATE);dot(c,*g,1,YE,26)
    q=xy(v,(620,1900));P1(c,'ATCHAFALAYA RIVER',44,q[0]+60,q[1],t,11.4,BRN,275);n=xy(v,NO_);dot(c,*n,1,(255,70,60),20);P1(c,'NEW ORLEANS',40,n[0],n[1]-66,t,10,RDP,190)
    if t>13.0:P1(c,'~150 MILES',84,700,1190,t,13.05,BRN,330)
    top(c);big(c,'BUT THERE IS',165,205,t,10.2,11.9,WH);big(c,'A SHORTCUT',185,360,t,10.6,11.9,YE);big(c,'HALF',220,225,t,13.0,14.5,YE);big(c,'THE DISTANCE',160,375,t,13.05,14.5,WH);return f,c
def slope(t):                                    # 14.48-17.89: same drop, half the length
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.08,.20,.38);g.add_color_stop_rgb(1,.24,.46,.62);c.set_source(g);c.paint();k=mix(1.05,1.0,R(t,14.4,18));c.translate(540,850);c.scale(k,k);c.translate(-540,-850)
    for y0,L,col,n,lc,sp in((480,880,WAT,'PAST NEW ORLEANS',BLL,.30),(850,440,YL,'SHORTCUT',BRN,.62)):
        h_=255;x0=60;x1=x0+L;yb=y0+h_;g=C.LinearGradient(0,y0,0,yb+70);g.add_color_stop_rgb(0,.55,.42,.27);g.add_color_stop_rgb(1,.24,.17,.11);c.set_source(g);c.move_to(-60,yb+75);c.line_to(-60,y0);c.line_to(x0,y0);c.line_to(x1,yb);c.line_to(1140,yb+26);c.line_to(1140,yb+75);c.close_path();c.fill()
        c.set_source_rgb(.10,.36,.62);c.rectangle(x1,yb-4,1200-x1,34);c.fill();P=np.array([(-60,y0-10),(x0,y0-10),(x1,yb-10),(1140,yb-4)]);u=S(t,14.45,14.9);lin(c,cutline(P,u),30,col,1,20);D=np.array([(x0,y0-10),(x1,yb-10)])
        for i in range(7):
            z=((t-14.4)*sp*(1.25 if t>15.9 else 1)+i/7)%1;x,y,_=at(D,z);c.set_source_rgba(1,1,1,.95);c.arc(x,y-4,15,0,7);c.fill()
        P1(c,n,44,x0+L*.5+(150 if L>500 else 250),y0+(30 if L>500 else 20),t,14.5,lc,200)
        P1(c,'GULF',40,min(990,x1+75) if L<500 else 985,yb+50,t,14.5,NV,75)
    c.identity_matrix();top(c);big(c,'TWICE AS STEEP',155,215,t,14.52,15.94,YE);big(c,'WATER WANTS',165,205,t,15.98,17.92,WH);big(c,'THE FASTEST WAY',148,345,t,16.70,17.92,YE);return f,c
def oldp(t):                                     # 17.89-19.6
    f,c,v=bm(t,((17.8,1700,1900,3900),(19.7,1500,1950,3500)),rot=(2,-2,17.8,19.7));riv(c,v,MS,t,40)
    for P,a,n,p in((TE,18.05,'OLD PATH',(560,2150)),(LF,18.5,'OLD PATH',(2150,2750))):
        u=S(t,a,a+.8);q=cutline(scr(P,v),u) if u>0 else None
        if u>0:lin(c,q,28,(255,240,205),1,40,[34,20],-t*80);x,y=xy(v,p);P1(c,n,44,x,y,t,a+.3,NV,150)
    top(c);big(c,'EVERY',180,205,t,17.86,19.62,WH);big(c,'1,000 YEARS',180,360,t,18.10,19.62,YE);return f,c
def back(t):                                     # 21.72-29.03
    f,c,v=bm(t,((21.6,1750,1560,3700),(24.5,1560,1500,3350),(26.7,1560,1480,3250),(29.1,1900,1650,3900)),rot=(-2,2,21.6,29));s=S(t,24.5,26.4);sw=S(t,27.6,28.7);riv(c,v,MSu,t,50);riv(c,v,MSd,t,mix(46,mix(34,8,sw),s),al=mix(1,.35,sw),sp=mix(240,60,sw));riv(c,v,AT,t,mix(14,mix(34,64,sw),max(s,.0)),col=YL if sw<.5 else WAT,sp=300)
    n=xy(v,NO_);dot(c,*n,1,(255,70,60),24);P1(c,'NEW ORLEANS',44,n[0]-10,n[1]-72,t,21,RDP,200)
    if t>24.4 and t<27.2:
        q=xy(v,(520,1700));z=mix(10,30,s);su,ww,hh=text2(f'{int(round(z))}%',150,(255,214,70));c.set_source_surface(su,clip(q[0]+20,ww/2,W)-ww/2,q[1]-hh/2);c.paint();P1(c,'1850' if s<.12 else '1950s' if s>.93 else 'RISING',46,q[0]+20,q[1]+120,t,24.4,NV,140)
    top(c);big(c,'BY THE 1950s',170,205,t,21.80,24.50,WH);big(c,'HAPPENING AGAIN',150,350,t,23.44,24.50,YE);big(c,'THE SHORTCUT',160,205,t,24.54,26.72,YE);big(c,'TAKES MORE',175,350,t,25.36,26.72,WH);big(c,'ENGINEERS',175,205,t,26.76,27.90,WH);big(c,'WARNED:',190,355,t,26.95,27.90,RDH);big(c,'IT COULD SWITCH',150,205,t,27.94,29.05,WH);big(c,'FOR GOOD',185,350,t,28.12,29.05,RDH);return f,c
def here(t):                                     # 30.72-31.5
    f,c,v=bm(t,((30.6,1000,700,1700),(31.45,GATE[0]+6,GATE[1]+14,300)),rot=(3,0,30.6,31.5));riv(c,v,MS,t,54);riv(c,v,AT,t,40,YL);p=pop(t,31.0,.22);g=xy(v,GATE);gate(c,g[0],g[1]-260*(1-R(t,30.9,31.05))**2,1.15*p,0);top(c);big(c,'RIGHT HERE',190,215,t,30.76,31.54,YE);return f,c
def split(t):                                    # 31.5-37.16
    f,c,v=bm(t,((31.4,GATE[0]+6,GATE[1]+14,300),(33.0,GATE[0]+4,GATE[1]+20,270),(37.3,GATE[0]-4,GATE[1]+22,250)),rot=(0,-3,31.4,37.2));a=S(t,34.9,35.3);riv(c,v,MSu,t,120,gap=170);riv(c,v,MSd,t,94,gap=160);riv(c,v,AT,t,44,YL,gap=120);g=xy(v,GATE);gate(c,*g,1.15,.30)
    q=(905,650);z=pop(t,32.56)
    if z>0:su,ww,hh=text2('70%',int(132*max(.1,z)),(150,220,255));c.set_source_surface(su,clip(q[0],ww/2,W-ww/2)-ww/2,q[1]-hh/2);c.paint();P1(c,'MUST STAY',42,q[0],q[1]+96,t,32.8,BLL,150)
    q=xy(v,(GATE[0]-82,GATE[1]+75));z=pop(t,35.2)
    if z>0:su,ww,hh=text2('30%',int(150*max(.1,z)),(255,214,70));c.set_source_surface(su,clip(q[0],ww/2+10,W)-ww/2,q[1]-hh/2);c.paint();P1(c,'SHORTCUT',46,q[0],q[1]+100,t,35.4,BRN,150)
    top(c);big(c,'BY LAW:',200,215,t,31.46,32.52,WH);big(c,'70% MUST STAY',160,215,t,32.56,34.90,(150,220,255));big(c,'ONLY 30%',185,205,t,34.98,37.2,YE);big(c,'CAN LEAVE',185,355,t,35.92,37.2,WH);return f,c
HX=(250,800)                                      # cutaway of the gates
def cut(t,hole,fill=0.,sh=0.,second=0.,wl=620):
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);g=C.LinearGradient(0,0,0,900);g.add_color_stop_rgb(0,.20,.24,.32);g.add_color_stop_rgb(1,.62,.66,.70);c.set_source(g);c.paint();dx,dy=sh*9*math.sin(t*53),sh*8*math.sin(t*67);wc=lambda c,a,b:None
    for x0,x1,y in((-60,560,wl),(520,1140,wl+150)):
        g=C.LinearGradient(0,y,0,960);g.add_color_stop_rgb(0,.22,.52,.66);g.add_color_stop_rgb(1,.07,.22,.34);c.set_source(g);c.move_to(x0,980);[c.line_to(x,y+9*math.sin(x*.035+t*6)) for x in range(x0,x1+1,20)];c.line_to(x1,980);c.close_path();c.fill()
    g=C.LinearGradient(0,940,0,1500);g.add_color_stop_rgb(0,.58,.45,.30);g.add_color_stop_rgb(1,.20,.14,.10);c.set_source(g);c.rectangle(-60,940,1200,H);c.fill()
    if hole>0:
        d=265*hole;w=300*hole**.6;c.new_path();c.move_to(540-w-90*hole,938);c.curve_to(540-w,938+d*1.25,540+w*.9,938+d*1.45,540+w+60*hole,938);c.close_path();c.set_source_rgb(.27,.21,.17);c.fill_preserve();c.set_line_width(8);c.set_source_rgba(1,.55,.3,.85);c.stroke()
        if fill<1:
            for i in range(9):
                a=t*5+i*.7;r=(30+i*13)*hole;c.set_line_width(7);c.set_source_rgba(.92,.80,.62,.55*(1-fill));c.arc(540+30*math.sin(t*2),938+d*.52,r,a,a+1.5);c.stroke()
        if fill>0:
            rg=np.random.default_rng(4)
            for i in range(95):
                X=rg.uniform(-1,1);yy_=rg.uniform(.02,.95);r=rg.uniform(20,32);lim=1-yy_**1.7;x=540+X*w*lim*.92;y=938+d*yy_*.98;z=clip((fill*1.35-(1-yy_)*1.0)/.3)
                if z>0:stone(c,x,mix(600,y,z*z),r,rg.uniform(0,6),rg.uniform(.45,.72))
    c.save();c.translate(540+dx,dy+940);c.rotate(math.radians(-2.2*hole*(1-fill)));c.translate(-540,-940)
    def g_(X,s=1.):
        c.save();c.translate(X,940);c.scale(s,s);c.set_source_rgb(.50,.52,.55)
        for x in(-112,-40,32,100):c.rectangle(x-9,0,18,150);c.fill()
        c.set_source_rgb(.66,.68,.71);c.rectangle(-150,-46,300,48);c.fill();c.rectangle(-34,-430,68,390);c.fill();c.set_source_rgb(.80,.82,.85);c.rectangle(-170,-452,340,40);c.fill();c.set_source_rgb(.80,.17,.13);c.rectangle(-62,-330,24,240);c.fill();c.set_line_width(5);c.set_source_rgb(.18,.2,.25);c.rectangle(-170,-452,340,40);c.stroke();c.restore()
    g_(540)
    c.restore()
    if second>0:g_(905,.72*second)
    return f,c
def flood(t):                                    # 39.44-43.92
    h_=.12+.88*S(t,39.5,41.5);sh=.25+.75*S(t,42.3,43.2);f,c=cut(t,h_,0,sh,wl=mix(640,560,S(t,39.4,41)));[warr(c,x0,930+40*h_,x0+300,(255,235,200),t*1.6,.9,2,15) for x0 in(300,)]
    p=S(t,40.4,41.2)
    if p>0:c.set_line_width(9);rgb(c,YE,p);c.move_to(905,944);c.line_to(905,938+265*h_*1.02);c.stroke();[(c.move_to(880,y),c.line_to(930,y),c.stroke()) for y in(944,938+265*h_*1.02)];P1(c,'50+ FEET',50,880,1090,t,40.56,BRN,150)
    top(c);big(c,'THE FLOOD DUG',155,205,t,39.48,42.48,WH);big(c,'A GIANT HOLE',165,350,t,40.0,42.48,YE);big(c,'ALMOST',180,205,t,42.52,43.96,WH);big(c,'COLLAPSED',185,355,t,42.70,43.96,RDH);return f,c
def brk(t):                                      # 43.92-45.44
    f,c,v=bm(t,((43.8,GATE[0]-4,GATE[1]+20,250),(45.5,GATE[0]-30,GATE[1]+60,520)),rot=(-3,2,43.8,45.5));b=S(t,44.8,45.15);riv(c,v,MSu,t,120,gap=170,sp=500);riv(c,v,MSd,t,mix(94,22,b),al=mix(1,.5,b),gap=160,sp=mix(240,60,b));riv(c,v,AT,t,mix(44,150,b),YL if b<.4 else WAT,gap=170,sp=600);g=xy(v,GATE)
    if b<=0:gate(c,*g,1.1,.5,1,t)
    else:
        rg=np.random.default_rng(3)
        for i in range(26):a=rg.uniform(0,6.3);r=b*rg.uniform(80,420);stone(c,g[0]+r*math.cos(a),g[1]+r*math.sin(a)*.8+160*b*b,rg.uniform(12,30)*(1-.4*b),a+t*5,.75,(1,1,1))
        c.set_line_width(20*(1-b)+1);rgb(c,WH,1-b);c.arc(*g,60+380*b,0,7);c.stroke()
    top(c);big(c,'IF IT EVER',175,205,t,43.90,45.44,WH);big(c,'BREAKS THROUGH',152,350,t,44.56,45.44,RDH);return f,c
def salt(t):                                     # 45.44-48.0
    f,c,v=bm(t,((45.3,2300,1900,4000),(48.1,2650,2050,3000)),rot=(2,-2,45.3,48.1));riv(c,v,MSu,t,50);riv(c,v,AT,t,62,WAT,sp=360);riv(c,v,MSd,t,12,al=.5,sp=50);u=S(t,45.9,47.8);Q=cutline(scr(MSd[::-1][:int(len(MSd)*.72)],v),max(.02,u));lin(c,Q,44,SAL,.95,34);L=lens(Q)
    for i in range(int(L[-1]//62)):x,y,_=at(Q,(i+.5)*62/L[-1]);crystal(c,x,y,9)
    n=xy(v,NO_);dot(c,*n,1,(255,70,60),26);P1(c,'NEW ORLEANS',50,n[0]-20,n[1]-82,t,45,RDP,215);top(c);big(c,'NEW ORLEANS',165,205,t,45.42,48.03,RDH);big(c,'A SALTY CHANNEL',145,350,t,46.6,48.03,(130,240,228));return f,c
def drop(c,x,y,s,col=(60,170,255)):
    if s<=0:return
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,-190);c.curve_to(40,-100,120,-20,120,60);c.curve_to(120,135,66,180,0,180);c.curve_to(-66,180,-120,135,-120,60);c.curve_to(-120,-20,-40,-100,0,-190);c.close_path();c.set_line_width(26);c.set_source_rgb(1,1,1);c.stroke_preserve();rgb(c,col,1);c.fill();c.set_source_rgba(1,1,1,.6);c.set_line_width(16);c.arc(0,60,80,2.0,3.0);c.stroke();c.restore()
def fix(t):                                      # 50.23-52.37
    f,c=cut(t,1,S(t,50.3,51.3),.15*(1-S(t,50.4,51.2)),pop(t,51.3,.3));c._s.flush();z=1+.10*R(t,50.2,52.4);f=cv2.warpAffine(f,np.float32([[z,0,600*(1-z)],[0,z,850*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);P1(c,'BACKUP GATES',46,870,1130,t,51.42,(18,120,62),190);top(c);big(c,'GATES SAVED',170,205,t,50.40,52.4,(130,240,160));big(c,'MORE BUILT',180,350,t,51.34,52.4,WH);return f,c
def end(t):                                      # 52.37-55
    f,c,v=whole(t,((52.3,1750,1330,3100),(55.1,1880,1430,3500)),(2,-3,52.3,55));p=.10+.32*abs(math.sin((t-52.4)*3.4));Q=cutline(scr(AT,v),p);lin(c,Q,32,YL,1,46);dot(c,*Q[-1],1,YL,26);g=xy(v,GATE);gate(c,*g,.72,.3,.6,t);n=xy(v,NO_);dot(c,*n,1,(255,70,60),26);P1(c,'NEW ORLEANS',50,n[0]-30,n[1]-86,t,50,RDP,215)
    top(c);big(c,'EVERY SINGLE DAY',150,205,t,52.33,53.94,WH);big(c,'STILL',200,205,t,54.0,60,WH);big(c,'PUSHING',205,365,t,54.18,60,YE);return f,c
def scene(t):
    if t<2.61:return hook(t)
    if t<5.35:f,c=photo('ph_gate',t,2.61,5.35,'REAL PHOTO: THE GATES, 1999',.45,.6,1.0,1.22);big(c,'ONLY THESE',170,205,t,2.57,4.22,WH);big(c,'GIANT GATES',180,355,t,2.75,4.22,YE);big(c,'HOLD IT BACK',165,215,t,4.26,5.38,RDH);return f,c
    if t<10.16:return route(t)
    if t<14.48:return short(t)
    if t<17.89:return slope(t)
    if t<19.6:return oldp(t)
    if t<21.72:f,c=photo('ph_fisk',t,19.6,21.72,'REAL 1944 MAP: OLD RIVER PATHS',.62,.5,1.0,1.25);big(c,'IT JUMPS TO',165,205,t,19.68,21.75,WH);big(c,'A NEW PATH',180,350,t,20.88,21.75,YE);return f,c
    if t<29.03:return back(t)
    if t<30.72:f,c=photo('ph_gate2',t,29.03,30.72,'REAL PHOTO: OLD RIVER GATES',.45,.55,1.05,1.25);big(c,'SO THEY BUILT',155,205,t,29.00,30.75,WH);big(c,'GIANT GATES',175,350,t,29.71,30.75,YE);return f,c
    if t<31.5:return here(t)
    if t<37.16:return split(t)
    if t<39.44:f,c=photo('ph_flood',t,37.16,39.44,'APRIL 1973: NEARBY MORGANZA GATES',.5,.62,1.0,1.2);big(c,'THEN CAME',170,205,t,37.2,38.2,WH);big(c,'THE FLOOD',185,355,t,37.6,38.2,(150,220,255));big(c,'1973',260,245,t,38.24,39.48,YE);return f,c
    if t<43.92:return flood(t)
    if t<45.44:return brk(t)
    if t<48.0:return salt(t)
    if t<50.23:f,c=photo('ph_no',t,48.0,50.23,'REAL PHOTO: NEW ORLEANS, 1985',.42,.5,1.0,1.18);drop(c,W/2,830,pop(t,48.4)*1.0);cross(c,W/2,850,pop(t,49.04,.2),150);big(c,'ITS MAIN SOURCE',150,205,t,48.05,50.26,WH);big(c,'OF WATER: GONE',155,350,t,49.04,50.26,RDH);return f,c
    if t<52.37:return fix(t)
    return end(t)
##SUBS##
CUT=[2.61,5.35,10.16,14.48,17.89,19.6,21.72,29.03,30.72,37.16,39.44,43.92,45.44,48.0,50.23,52.37]
