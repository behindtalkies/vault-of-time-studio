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
P_={n:pic4(n) for n in('ph_br','ph_clo','ph_hou','ph_com','ph_sb','ph_fl')};PB={}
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
    p=pop(t,a,.2)*(clip((y-425)/45) if s_ in('OHIO RIVER','MISSISSIPPI RIVER','CAIRO','ST. LOUIS') else 1)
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

GE=json.load(open('geo16.json'));BLU=(70,170,255);OHC=(52,190,150);MIC=(214,140,80);OR=(255,150,50);GHO=(120,215,255)
ilat=lambda y:math.degrees(2*math.atan(math.exp(math.radians(mer(72)-y/100)))-math.pi/2)
bnd=lambda b:(b[0]/100-145,b[2]/100-145,ilat(b[1]),ilat(b[3]))
LE=Layer('../v13/L_east',(-94,-69,48.5,23.5),260);LB=Layer('L_b',bnd(GE['BB']),360);LA=Layer('L_a',bnd(GE['BA']),480)
def base(v,dk=1.):
    o=np.full((H,W,4),(120,72,34,255),np.uint8);o=LE.draw(o,v);o=LB.draw(o,v,clip((v.k-6)/4));o=LA.draw(o,v,clip((v.k-32)/20));o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255;return np.ascontiguousarray(o)
ax0,ay0,ax1,ay1=GE['BA'];ac=lambda x,y:(ax0+(ax1-ax0)*x/1254,ay0+(ay1-ay0)*y/1254)     # point on the city picture (0-1254)
def KA(*a):return track([(t,*ac(x,y),d) for t,x,y,d in a])
def KL(*a):return track([(t,*px(lo,la),d) for t,lo,la,d in a])
OH,MI,DN,LEV,TOWN,TIP,RB,B1,B2,CARS=[np.array(GE[k]) for k in('OH','MI','DN','LEV','TOWN','TIP','RB','B1','B2','CAR')]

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
DW=np.array(json.load(open('../v14/geo14.json'))['DOWN']);DW=DW[:int(np.argmin(np.hypot(*(DW-np.array(px(-89.13,36.98))).T)))+1];STL=px(-90.19,38.63);CAI=px(-89.176,37.002)
# ---- the city people imagined: glass towers standing on the real map
_r=np.random.default_rng(4);_T=np.float32(TIP);TW=[]
_a=math.radians(38);_u=np.array([math.cos(_a),math.sin(_a)]);_n=np.array([-_u[1],_u[0]]);_c0=np.array(ac(640,600))
for i in range(-14,15):
    for j in range(-9,12):
        p=_c0+_u*i*.215+_n*j*.215
        if cv2.pointPolygonTest(_T,(float(p[0]),float(p[1])),True)>.03 and _r.random()<.86:
            d=np.hypot(*(p-np.array(ac(690,655))));TW.append((p[0],p[1],_r.uniform(.060,.080),(.42+1.9*math.exp(-(d/.95)**2))*_r.uniform(.55,1.25),_r.random()))
TW.sort(key=lambda q:q[1])
def ghost(c,v,u,al=1,down=0):
    if al<=0:return
    k=v.k
    for x,y,s,h,r in TW:
        g=E(clip((u*1.55-r*.55)));g*=1-E(clip((down*1.5-r*.5)))
        if g<=.01:continue
        Q=scr([(x+(_u[0]*a+_n[0]*b)*s,y+(_u[1]*a+_n[1]*b)*s) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],v);hh=h*g*k*.62
        if Q[:,0].max()<-40 or Q[:,0].min()>W+40:continue
        T_=Q-[0,hh];o=sorted(range(4),key=lambda i:Q[i][1]+Q[(i+1)%4][1])[2:]
        for i in o:
            a,b=Q[i],Q[(i+1)%4];sd=.55 if a[0]+b[0]<2*Q[:,0].mean() else .95
            c.move_to(*a);c.line_to(*b);c.line_to(b[0],b[1]-hh);c.line_to(a[0],a[1]-hh);c.close_path();gr=C.LinearGradient(0,a[1]-hh,0,a[1]);gr.add_color_stop_rgba(0,.30*sd,.74*sd,1*sd,.80*al);gr.add_color_stop_rgba(1,.10*sd,.34*sd,.60*sd,.62*al);c.set_source(gr);c.fill_preserve();c.set_source_rgba(.78,.95,1,.75*al);c.set_line_width(2.2);c.stroke()
            n=int(hh//15);c.set_source_rgba(1,.95,.70,.62*al);c.set_line_width(3.4);c.set_dash([5,5])
            for f_ in range(1,n):q=a+(b-a)*.12;w=a+(b-a)*.88;c.move_to(q[0],q[1]-f_*15);c.line_to(w[0],w[1]-f_*15);c.stroke()
            c.set_dash([])
        shp(c,T_);c.set_source_rgba(.72,.93,1,.88*al);c.fill()
def rivers(c,v,t,u=1,al=1,w=44,g=110):
    flow(c,cutline(scr(OH,v),u),t*230,w,OHC,al,g);flow(c,cutline(scr(MI,v),u),t*230,w,MIC,al,g)
def wall(c,v,u,h=26,al=1):                       # the levee ring, standing up
    if u<=0:return
    P=cutline(scr(LEV,v),u);k=max(6,h)
    if len(P)<2:return
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for dy,w,cl in((8,26,(20,26,36)),(0,20,(150,140,122)),(-k*.5,20,(196,186,166)),(-k,20,(240,234,216))):
        c.move_to(P[0][0],P[0][1]+dy);[c.line_to(x,y+dy) for x,y in P[1:]];rgb(c,cl,al*(.5 if dy==8 else 1));c.set_line_width(w);c.stroke()
def wagon(c,x,y,a,s=1.,col=(170,52,40)):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.rectangle(-27,-13,54,26);c.set_source_rgba(0,0,0,.4);c.fill();c.rectangle(-26,-14,52,26);rgb(c,col,1);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(1,1,1);c.stroke();c.move_to(-9,-14);c.line_to(-9,12);c.move_to(9,-14);c.line_to(9,12);c.set_line_width(2);c.stroke();c.restore()
def ferry(c,x,y,a,s=1.,load=True):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.move_to(-92,-40);c.line_to(74,-40);c.curve_to(100,-34,112,-12,116,0);c.curve_to(112,12,100,34,74,40);c.line_to(-92,40);c.close_path();c.set_source_rgba(0,0,0,.35);c.save();c.translate(6,10);c.restore();c.set_source_rgb(.93,.88,.76);c.fill_preserve();c.set_line_width(8);c.set_source_rgb(.10,.14,.22);c.stroke();c.restore()
    if load:
        for k in(-52,8,):
            for q in(-17,17):X=x+s*(k*math.cos(a)-q*math.sin(a));Y=y+s*(k*math.sin(a)+q*math.cos(a));wagon(c,X,Y,a,s*.92,(170,52,40) if (k+q)%2 else (40,96,150))
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.arc(72,0,13,0,7);c.set_source_rgb(.10,.12,.18);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(1,1,1);c.stroke();c.restore()
def rail(c,P,al=1,w=26):
    if len(P)<2:return
    lin(c,P,w,(74,62,52),al);c.set_dash([6,13]);c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(w*.86);rgb(c,(214,196,166),al);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke();c.set_dash([]);c.set_line_width(4);rgb(c,(24,26,34),al);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
def hook(t,o=0,end=False):
    v=(KA((0,668,640,6.6),(2.3,672,650,5.7)) if not end else KA((o,668,640,7.6),(o+4.9,668,640,6.6)))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.62,mix(7,2,R(t,0,2.3)) if not end else mix(2,7,R(t,o,o+4.8)));return f,c,v
def two(t):                                      # 2.18-7.67
    v=KL((2.1,-89.17,37.005,8),(3.3,-89.15,37.03,26),(4.6,-89.13,37.06,44),(7.75,-89.10,37.075,47))(t);f=base(v,.82);c=ctx(f);f,c=tilt(f,c,.42,mix(4,-3,R(t,2.1,7.7)));u=S(t,4.3,6.0);P1,P2=scr(OH,v),scr(MI,v)
    if u>0:
        w=mix(30,34,u);flow(c,cutline(P1,u),t*240,w,OHC,1,84);flow(c,cutline(P2,u),t*240,w,MIC,1,84)
        q=S(t,5.9,6.7)
        if q>0:flow(c,cutline(scr(DN,v),q),t*240,42,BLU,1,92)
    x,y=scr([CAI],v)[0];ring(c,x,y,t,2.45,7.7,YE,60);dot(c,x,y,pop(t,2.4),YE,30);pill(c,'CAIRO',54,x-30,y+(104 if t<4.2 else 92),t,2.44,(150,112,8)) if t<5.2 else 0
    x,y=scr([px(-88.96,37.085)],v)[0];pill(c,'OHIO RIVER',46,clip(x,190,W-190),y,t,5.86,(14,104,78));x,y=scr([px(-89.28,36.93)],v)[0];pill(c,'MISSISSIPPI RIVER',42,clip(x,240,W-240),y,t,6.82,(150,84,34));topd(c,.7);capd(c)
    big(c,'CAIRO, ILLINOIS',150,205,t,2.40,4.44,YE);big(c,'2 GIANT RIVERS',150,205,t,4.50,7.69,WH);big(c,'MEET HERE',170,350,t,5.30,7.69,BLU);return f,c
def louis(t):                                    # 7.67-9.51: the promise
    v=KL((7.6,-89.62,37.93,365),(9.6,-89.68,37.98,345))(t);f=base(v,.74);c=ctx(f);f,c=tilt(f,c,.40,mix(-3,2,R(t,7.6,9.6)));a,b=scr([STL,CAI],v);lin(c,scr(DW,v),13,WAT,.9,22);lin(c,scr(OH,v),13,WAT,.9,22)
    for (x,y),h,cl,a0,n in((a,120,(190,200,214),7.75,'ST. LOUIS'),(b,440*E(clip((t-8.2)/.7)),YE,8.2,'CAIRO')):
        if t<a0:continue
        h=max(4,h*E(clip((t-a0)/.35)) if n!='CAIRO' else h);w=62;d=22
        c.move_to(x+w,y);c.line_to(x+w+d,y-d*.6);c.line_to(x+w+d,y-h-d*.6);c.line_to(x+w,y-h);c.close_path();rgb(c,[q*.55 for q in cl],1);c.fill();c.move_to(x-w,y-h);c.line_to(x-w+d,y-h-d*.6);c.line_to(x+w+d,y-h-d*.6);c.line_to(x+w,y-h);c.close_path();rgb(c,[min(255,q*1.1+20) for q in cl],1);c.fill();c.rectangle(x-w,y-h,2*w,h);rgb(c,cl,1);c.fill();pill(c,n,46,clip(x,190,W-190),y+58,t,a0,(24,34,54) if n!='CAIRO' else (150,112,8))
    topd(c,.7);capd(c);big(c,'PREDICTED:',150,205,t,7.74,9.53,WH);big(c,'BIGGER THAN ST. LOUIS',112,340,t,8.16,9.53,YE);return f,c
def ring_(t):                                    # 10.8-12.67: the wall
    v=KA((10.7,585,540,4.5),(12.75,585,545,5.3))(t);f=base(v,.84);c=ctx(f);f,c=tilt(f,c,.56,mix(-6,5,R(t,10.7,12.7)));wall(c,v,S(t,10.9,12.15),30)
    topd(c,.7);capd(c);big(c,'SO THEY BUILT',150,205,t,10.84,11.24,WH);big(c,'A WALL',200,215,t,11.26,12.69,YE);big(c,'AROUND THE CITY',136,365,t,11.62,12.69,WH);return f,c
def trains(t):                                   # 14.56-20.84
    v=KA((14.4,640,470,6.6),(16.4,630,455,5.3),(20.9,625,470,5.9))(t);f=base(v,.82);c=ctx(f);f,c=tilt(f,c,.44,mix(4,-3,R(t,14.4,20.9)))
    LN=[(np.array([ac(430,250),ac(505,330),ac(520,400),ac(548,440)]),np.array([ac(640,425),ac(700,415),ac(790,400),ac(900,380)]))]
    A,Bz=[scr(q,v) for q in LN[0]];rail(c,A);rail(c,Bz);p0,p1=A[-1],Bz[0];d=math.atan2(p1[1]-p0[1],p1[0]-p0[0])
    if t<16.36:                                  # the train stops at the water
        u=mix(.10,.985,1-(1-R(t,14.55,15.45))**2)
        for k in range(5):
            x,y,a=at(A,clip(u-k*.105,0,1));(u-k*.105>0) and wagon(c,x,y,a,1.18,(30,36,48) if k==0 else (170,52,40))
        s=pop(t,15.40,.2)
        if s>0:c.save();c.translate((p0[0]*.55+p1[0]*.45),(p0[1]*.55+p1[1]*.45));c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND);[(c.set_line_width(w_),rgb(c,cl,1),c.move_to(-44,-44),c.line_to(44,44),c.move_to(44,-44),c.line_to(-44,44),c.stroke()) for w_,cl in((40,WH),(25,RD))];c.restore()
    else:
        n=1 if t<17.7 else 4
        for k in range(n):
            ph_=((t-16.4)*.42+k*.5)%2;fw=ph_<1;q=E(ph_ if fw else 2-ph_);off=(k-.35)*135 if n>1 else 0;ox,oy=-math.sin(d)*off,math.cos(d)*off;x=mix(p0[0]+80,p1[0]-60,q)+ox;y=mix(p0[1],p1[1],q)+oy+4*math.sin(t*5+k);ferry(c,x,y,d+(0 if fw else math.pi),.92 if n>1 else 1.15)
        for P_,s_ in((A,1),(Bz[::-1],-1)):
            for k in range(6):
                q=((t*.20*(1 if s_>0 else -1)+k/6)%1);x,y,a=at(P_,q);wagon(c,x,y,a,1.0,(170,52,40) if k%2 else (40,96,150))
    x,y=scr([ac(585,300)],v)[0];pill(c,'OHIO RIVER',42,clip(x+40,190,W-190),y,t,14.5,(14,104,78));x,y=scr([ac(548,560)],v)[0];pill(c,'CAIRO',50,clip(x,150,W-150),y,t,14.5,(150,112,8));topd(c,.7);capd(c)
    big(c,'TRAINS STUCK',160,205,t,14.62,16.30,WH);big(c,'AT THE RIVER',150,350,t,15.24,16.30,RDH);big(c,'FERRIES',200,215,t,16.60,17.70,YE);big(c,'100,000s',210,225,t,17.76,20.86,YE);big(c,'OF RAILROAD CARS',130,375,t,18.80,19.86,WH);big(c,'EVERY YEAR',160,380,t,19.94,20.86,WH);return f,c
def cross(t):                                    # 22.88-27.60
    v=KA((22.7,650,425,7.0),(23.9,680,470,7.4),(25.2,735,660,7.8),(27.7,735,668,8.8))(t);f=base(v,.82);c=ctx(f);f,c=tilt(f,c,.46,mix(-4,3,R(t,22.7,27.7)));a=S(t,23.2,23.8);b=S(t,24.05,24.7);P=scr(RB,v);r=cutline(P,max(.02,a))
    if a>0:
        rail(c,r,1,30);
        for k in range(5):q=((t-23.7)*.42-k*.09);0<q<1 and wagon(c,*at(P,q),1.05,(30,36,48) if k==0 else (170,52,40))
    if b>0:
        Q=scr(CARS,v);lin(c,Q,13,(52,56,66),b);
        for z in(B1,B2):lin(c,cutline(scr(z,v),b),34,WH,1,30);lin(c,cutline(scr(z,v),b),20,(60,66,78),1)
        L=lens(Q)[-1];n=11
        for k in range(n):
            q=((t*.13+k/n)%1);x,y,g_=at(Q,q);car(c,x,y,g_,.62*b,[(225,40,36),(40,110,200),(240,190,40)][k%3])
            q=1-((t*.13+(k+.5)/n)%1);x,y,g_=at(Q,q)
    x,y=scr([ac(585,540)],v)[0];pill(c,'CAIRO',52,clip(x-10,150,W-150),y,t,22.6,(150,112,8))
    topd(c,.7);capd(c);big(c,'FIRST TRAINS',160,205,t,22.92,23.98,WH);big(c,'THEN CARS',180,215,t,24.02,24.96,WH);big(c,'NOBODY HAD TO',148,205,t,25.10,27.62,WH);big(c,'STOP IN CAIRO',150,350,t,26.36,27.62,RDH);return f,c
def alone(t):                                    # 27.6-33.6: said plainly, over the real city
    v=KA((27.5,590,540,7.2),(33.7,590,545,4.5))(t);dk=mix(.80,.40,S(t,28.2,30.0));f=base(v,dk);g_=cv2.cvtColor(cv2.cvtColor(f[...,:3],cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);s=S(t,28.2,30.0)*.85;f[...,:3]=cv2.addWeighted(f[...,:3],1-s,g_,s,0);f=np.ascontiguousarray(f);c=ctx(f);f,c=tilt(f,c,.54,mix(5,-6,R(t,27.5,33.7)));a=S(t,30.55,31.35);b=S(t,32.40,33.1);Tn=scr(TOWN,v);e_=S(t,29.3,30.2)
    if e_>0:shp(c,Tn);c.set_line_width(30);rgb(c,(240,234,216),.16*e_);c.stroke();shp(c,Tn);c.set_line_width(7);rgb(c,(240,234,216),.85*e_);c.stroke()
    if a>0:                                      # one town, split in two
        rg=np.random.default_rng(6);K_=[ac(549,424)];p0,p1=np.array(ac(549,424)),np.array(ac(566,624))
        for i in range(1,15):q=p0+(p1-p0)*i/15;K_.append((q[0]+rg.uniform(-.11,.11),q[1]))
        K_.append(tuple(p1));P=cutline(scr(np.array(K_),v),a);w=mix(13,30,b);c.set_line_join(C.LINE_JOIN_MITER)
        for ww,cl,al in((w+34,(255,70,50),.22),(w+9,(255,112,98),.95),(w,(8,8,12),1)):c.set_line_width(ww);rgb(c,cl,al);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
    topd(c,.6);capd(c)
    big(c,'NOT ONLY',180,215,t,27.72,29.44,WH);big(c,'THE BRIDGES',160,365,t,27.86,29.44,WH);big(c,'CAIRO WAS DEEPLY',134,205,t,29.52,31.54,WH);big(c,'SEGREGATED',160,345,t,30.62,31.54,YE);big(c,'LONG HISTORY OF',138,205,t,31.62,33.62,WH);big(c,'RACIAL VIOLENCE',146,350,t,32.44,33.62,RDH);return f,c
def pool_(t):                                    # 33.6-38.31: the public pool, then concrete
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;f[...,:3]=(74,96,84);c=ctx(f);z=mix(1.10,1.0,R(t,33.6,38.3));c.save();c.translate(W/2,840);c.scale(z,z);c.translate(-W/2,-840)
    rg=np.random.default_rng(2)
    for _ in range(420):x,y=rg.uniform(-80,W+80),rg.uniform(-80,H+80);c.set_source_rgba(.40,.52,.36,.16);c.arc(x,y,rg.uniform(10,46),0,7);c.fill()
    c.rectangle(90,470,900,740);c.set_source_rgb(.80,.78,.73);c.fill()
    for i in range(16):c.move_to(90+i*60,470);c.line_to(90+i*60,1210)
    for i in range(13):c.move_to(90,470+i*61.7);c.line_to(990,470+i*61.7)
    c.set_line_width(2);c.set_source_rgba(.45,.44,.42,.5);c.stroke()
    X,Y,PW,PH_=190,560,700,560;c.rectangle(X-16,Y-16,PW+32,PH_+32);c.set_source_rgb(.96,.96,.95);c.fill();c.rectangle(X,Y,PW,PH_);gr=C.LinearGradient(0,Y,0,Y+PH_);gr.add_color_stop_rgb(0,.34,.80,.93);gr.add_color_stop_rgb(1,.06,.46,.74);c.set_source(gr);c.fill()
    c.save();c.rectangle(X,Y,PW,PH_);c.clip()
    for i in range(1,6):c.rectangle(X+i*PW/6-5,Y+30,10,PH_-60);c.set_source_rgba(.03,.20,.42,.6);c.fill()
    c.set_line_width(5)
    for i in range(17):
        yy=Y+18+i*34;c.new_path()
        for x in range(X,X+PW+20,20):c.line_to(x,yy+7*math.sin(x/38+t*2.6+i*1.7))
        c.set_source_rgba(1,1,1,.26);c.stroke()
    u=E(R(t,35.0,37.0))
    if u>0:                                      # grey concrete covers the water
        e=Y+PH_*u*1.04;c.move_to(X,Y);c.line_to(X+PW,Y);[c.line_to(x,e+12*math.sin(x/47+1)) for x in range(X+PW,X-1,-20)];c.close_path();c.set_source_rgb(.60,.60,.59);c.fill_preserve();c.set_line_width(9);c.set_source_rgb(.45,.45,.45);c.stroke()
        for _ in range(240):x,y=rg.uniform(X,X+PW),rg.uniform(Y,Y+PH_);(y<e-20) and (c.set_source_rgba(.42,.42,.42,.30),c.arc(x,y,rg.uniform(1.5,5),0,7),c.fill())
        if u>.98:
            c.set_line_width(4);c.set_source_rgba(.36,.36,.36,.8);c.move_to(X+210,Y);c.line_to(X+240,Y+150);c.line_to(X+190,Y+300);c.line_to(X+250,Y+PH_);c.stroke()
    c.restore();c.restore();topd(c,.55);capd(c)
    big(c,'THE 1960s',180,215,t,33.70,34.42,WH);big(c,'PUBLIC POOL',160,205,t,34.52,36.12,WH);big(c,'CLOSED',200,355,t,34.92,36.12,RDH);big(c,'RATHER THAN LET',136,205,t,36.24,38.33,WH);big(c,'BLACK CHILDREN SWIM',116,340,t,36.88,38.33,YE);return f,c
SG=['SHOES','DRUGS','CAFE','HATS','FURNITURE','GROCERY','JEWELER','BANK','TOYS','RADIO','DRESSES','HARDWARE'];AW=[(196,52,44),(38,112,168),(46,128,78),(206,140,36)]
def stores(t):                                   # 38.31-44.8: a downtown, going dark shop by shop
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;g_=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([58,40,30])*(1-g_)+np.float32([30,24,24])*g_)[:,None].astype(np.uint8);c=ctx(f);q_=E(R(t,41.0,42.0));p_=R(t,38.3,41.2);z=mix(mix(2.35,2.15,p_),mix(1.04,1.0,R(t,42,44.8)),q_);cx_=mix(mix(300,800,E(p_)),W/2,q_);cy_=mix(mix(690,840,E(p_)),850,q_);c.save();c.translate(W/2,850);c.scale(z,z);c.translate(-cx_,-cy_)
    for i in range(12):
        r,k=divmod(i,3);x,y=62+k*322,470+r*188;w,h=306,172;a=43.86+((i*5)%12)*.083;on=1-S(t,a,a+.07);b=[(150,74,56),(176,140,96),(122,92,80)][(i+r)%3];q=.34+.66*on
        c.rectangle(x,y,w,h);rgb(c,[m_*q for m_ in b],1);c.fill();c.rectangle(x,y,w,40);rgb(c,[m_*q*.62 for m_ in b],1);c.fill();su,ww,hh=text2(SG[i],29,WH);c.set_source_surface(su,x+w/2-ww/2,y+20-hh/2);c.paint_with_alpha(.25+.75*on)
        for X_,w_ in((x+14,104),(x+w-118,104),(x+126,54)):
            c.rectangle(X_,y+76,w_,h-76-(0 if w_==54 else 14));c.set_source_rgb(*( (1*on+.09*(1-on)),(.86*on+.10*(1-on)),(.52*on+.12*(1-on)) ));c.fill_preserve();c.set_line_width(4);c.set_source_rgb(.13,.11,.11);c.stroke()
        for j in range(9):c.rectangle(x+6+j*32.8,y+46,32.8,28);rgb(c,[m_*q for m_ in (AW[i%4] if j%2 else (240,236,226))],1);c.fill()
        for j,(mx_,) in enumerate(((70,),(168,),(244,))):       # shoppers in front of the shop; many stop coming
            g=41.95+((i*3+j)*.6180339887%1)*1.15;al=1 if (i+j)%3==0 else 1-S(t,g,g+.25);al*=on;man(c,x+mx_+7*math.sin(t*1.3+i+j*2)+(1-al)*40,y+h-20,1.75,WH,al)
        if on<.4:
            c.save();c.translate(x+w/2,y+112);c.rotate(-.10);c.rectangle(-76,-23,152,46);c.set_source_rgb(.95,.94,.90);c.fill();su,ww,hh=text2('CLOSED',33,(190,28,30));c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
    c.restore();topd(c,mix(1.0,.55,q_));(q_<1) and topd(c,.8*(1-q_));capd(c)
    big(c,'DOWNTOWN STORES',130,205,t,38.66,39.46,WH);big(c,'REFUSED TO HIRE',138,205,t,39.54,41.14,RDH);big(c,'BLACK WORKERS',146,350,t,40.24,41.14,WH);big(c,'SO BLACK RESIDENTS',118,205,t,41.22,43.02,WH);big(c,'STOPPED SHOPPING',126,335,t,41.94,43.02,YE);big(c,'FOR YEARS',190,215,t,43.08,43.86,YE);big(c,'1 BY 1',220,225,t,43.90,44.84,WH);return f,c
_in=np.float32(TOWN);_p=np.random.default_rng(9);PPL=[]
while len(PPL)<150:
    q=_p.uniform(_in.min(0),_in.max(0))
    if cv2.pointPolygonTest(_in,(float(q[0]),float(q[1])),True)>.012 and all((q[0]-b[0])**2+(q[1]-b[1])**2>.0100 for b in PPL):PPL.append(q)
    elif _p.random()<.0004:PPL.pop(0) if PPL else None
PPL=np.array(PPL);STAY=set(_p.permutation(150)[:15].tolist());PPO=np.argsort(PPL[:,1])
def folk(t):                                     # 46.28-50.81: one figure is 100 people
    v=KA((46.1,588,512,4.7),(50.9,588,510,4.4))(t);f=base(v,.62);c=ctx(f);f,c=tilt(f,c,.40,mix(3,-3,R(t,46.1,50.9)));wall(c,v,1,14,.9);Q=scr(PPL,v)
    for i in PPO:
        x,y=Q[i];s_=pop(t,46.75+(i*.6180339887%1)*.95,.14);g=48.95+(i*.7548776662%1)*.95;al=1 if i in STAY else 1-R(t,g,g+.18);man(c,x,y-60*(1-al),1.6*s_*(1+.45*S(t,49.9,50.2)*(i in STAY)),YE if i in STAY and t>48.9 else WH,al)
    pill(c,'1 FIGURE = 100 PEOPLE',36,W/2,1190,t,46.6,(24,34,54));topd(c,.7);capd(c)
    big(c,'AT ITS PEAK',160,205,t,46.40,48.70,WH);n=int(round(15000*E(clip((t-46.8)/.85)),-2));t>=46.8 and put(c,f'{n:,}',200,W/2,400,t,46.8,48.70,YE);big(c,'TODAY',180,205,t,48.90,50.83,WH);n=int(round(mix(15000,1500,E(clip((t-48.95)/.95))),-2));put(c,f'{n:,}',205,W/2,400,t,48.95,50.83,RDH);return f,c
def scene(t):
    if t<2.18:
        f,c,v=hook(t);ghost(c,v,clip(.62+.7*t/1.5));topd(c,.75);capd(c);big(c,'THIS SHOULD BE',142,205,t,-.3,1.06,WH);big(c,'A GIANT CITY',160,350,t,-.3,1.06,YE);big(c,'ONE OF AMERICA\'S',132,205,t,1.10,2.20,WH);big(c,'BIGGEST CITIES',146,345,t,1.10,2.20,YE);return f,c
    if t<7.67:return two(t)
    if t<9.51:return louis(t)
    if t<10.80:f,c=photo('ph_fl',t,9.51,10.80,'REAL PHOTO: CAIRO, 1937 FLOOD',.30,.5,1.0,1.12);big(c,'THE LAND FLOODS',138,205,t,9.90,10.82,BLU);return f,c
    if t<12.67:return ring_(t)
    if t<14.56:f,c=photo('ph_com',t,12.67,14.56,'POSTCARD: CAIRO, 1929',.44,.5,1.0,1.16);big(c,'BOOMING',220,225,t,13.50,14.58,YE);big(c,'FOR A WHILE',160,205,t,12.82,13.46,WH);return f,c
    if t<20.84:return trains(t)
    if t<22.86:f,c=photo('ph_br',t,20.84,22.86,'REAL PHOTO: CAIRO BRIDGE, ABOUT 1890',.60,.45,1.0,1.18);big(c,'THEN: BRIDGES',150,205,t,21.30,22.88,WH);big(c,'NO MORE FERRIES',134,345,t,21.88,22.88,YE);return f,c
    if t<27.60:return cross(t)
    if t<33.60:return alone(t)
    if t<38.31:return pool_(t)
    if t<44.85:return stores(t)
    if t<46.28:f,c=photo('ph_clo',t,44.85,46.28,'REAL PHOTO: DOWNTOWN CAIRO, 2006',.55,.62,1.0,1.14);big(c,'SHUT DOWN',190,215,t,45.36,46.30,RDH);big(c,'THE STORES',160,205,t,44.90,45.32,WH);return f,c
    if t<50.81:return folk(t)
    f,c,v=hook(t,50.81,True);ghost(c,v,1,1,clip((t-53.45)/1.35));topd(c,.75);capd(c);big(c,'STILL LOOKS LIKE',134,205,t,51.56,53.32,WH);big(c,'THE PERFECT SPOT',130,340,t,52.42,53.32,YE);big(c,'ON THE MAP',160,205,t,50.95,51.52,WH);big(c,'9 OUT OF 10',180,215,t,53.54,60,WH);big(c,'PEOPLE GONE',170,365,t,54.66,60,RDH);return f,c
##SUBS##
CUT=[2.18,7.67,9.51,10.80,12.67,14.56,20.84,22.86,27.60,33.60,38.31,44.85,46.28,50.81]
