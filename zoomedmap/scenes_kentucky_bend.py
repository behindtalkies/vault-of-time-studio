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
P_={n:pic4(n) for n in('survey','ph_lane','ph_riv','ph_cot')};PB={}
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
    p=pop(t,a,.2)*(clip((y-425)/45) if s_ in('KENTUCKY','TENNESSEE','MISSOURI') else 1)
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
GE=json.load(open('geo15.json'));KYC=(255,206,40);TNC=(235,52,46);MOC=(70,140,220);BLU=(70,170,255);WAT=(40,150,255);OR=(255,150,50)
ilat=lambda y:math.degrees(2*math.atan(math.exp(math.radians(mer(72)-y/100)))-math.pi/2)
bnd=lambda b:(b[0]/100-145,b[2]/100-145,ilat(b[1]),ilat(b[3]))
LE=Layer('../v13/L_east',(-94,-69,48.5,23.5),260);LB=Layer('L_b',bnd(GE['BB']),360);LA=Layer('L_a',bnd(GE['BA']),420)
def base(v,dk=1.):
    o=np.full((H,W,4),(120,72,34,255),np.uint8);o=LE.draw(o,v);o=LB.draw(o,v,clip((v.k-6)/4));o=LA.draw(o,v,clip((v.k-26)/14));o=cv2.convertScaleAbs(o,alpha=dk);o[...,3]=255;return np.ascontiguousarray(o)
def KL(*a):return track([(t,*px(lo,la),d) for t,lo,la,d in a])
BEND,KY,TN,RIV,LINE,ROAD,TRIP=[np.array(GE[k]) for k in('BEND','KY','TN','RIV','LINE','ROAD','TRIP')]
near=lambda P,q:int(np.argmin(np.hypot(*(P-np.array(q)).T)))
R0=near(RIV,px(-89.10,36.80));R1=near(RIV,px(-89.70,36.10))
KBO=RIV[near(RIV,px(-89.36,36.60)):near(RIV,px(-89.52,36.42))+1]
def shp(c,P):c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path()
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
def mail(c,x,y,s):
    if s<=0:return
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-52,-30,108,72);c.set_source_rgba(0,0,0,.4);c.fill();c.rectangle(-56,-38,112,76);c.set_source_rgb(.98,.97,.93);c.fill_preserve();c.set_line_width(6);c.set_source_rgb(.10,.16,.28);c.stroke();c.move_to(-56,-38);c.line_to(0,8);c.line_to(56,-38);c.stroke();c.rectangle(30,14,16,16);c.set_source_rgb(.86,.16,.14);c.fill();c.restore()
def man(c,x,y,s,col=WH,al=1):
    if s<=0 or al<=0:return
    for g,cc in((3.2,(12,20,34)),(0,col)):
        rgb(c,cc,al);c.new_path();c.arc(x,y-17*s,6*s+g,0,7);c.fill();c.new_path();c.arc(x,y-3*s,8.5*s+g,math.pi,0);c.line_to(x+8.5*s+g,y+9*s+g);c.line_to(x-8.5*s-g,y+9*s+g);c.close_path();c.fill()
def boom(c,x,y,t,a,col=RD):                    # the line hits the water
    if t<a:return
    u=clip((t-a)/.55)
    if u<1:
        for k in(0,.22):
            q=clip((u-k)/(1-k))
            if 0<q<1:c.set_line_width(16*(1-q)+3);rgb(c,col,(1-q));c.arc(x,y,40+130*q,0,7);c.stroke()
    p=pop(t,a,.18);dot(c,x,y,p,col,34)
_r=np.random.default_rng(11);_pg=np.float32(BEND);PPL=[]
_c=BEND.mean(0);_in=np.float32(_c+(BEND-_c)*.80)
while len(PPL)<306:
    q=_r.uniform(BEND.min(0),BEND.max(0))
    if cv2.pointPolygonTest(_in,(float(q[0]),float(q[1])),False)>0 and all((q[0]-b[0])**2+(q[1]-b[1])**2>.13 for b in PPL):PPL.append(q)
PPL=np.array(PPL);PPL=PPL[np.argsort(PPL[:,1])];_n9=np.array([(-.34,-.30),(0,-.36),(.33,-.26),(-.42,.02),(-.03,-.02),(.38,.06),(-.26,.30),(.06,.32),(.30,.36)])+[0,.14]
NINE=_c+_n9*(BEND.max(0)-BEND.min(0))*.66
SE=px(-89.4855,36.4975);SW=px(-89.5392,36.4979);E1=px(-89.4173,36.499)
HK=px(-89.187,36.570)
def wide(t,a,b,z0=1.,z1=1.,rot=(4,-2)):        # both pieces of Kentucky in one picture
    v=KL((a,-89.372,36.522,50*z0),(b,-89.392,36.520,50*z1))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.40,mix(rot[0],rot[1],R(t,a,b)));tint(c,TN,v,TNC,.24);tint(c,KY,v,KYC,.34,8);return f,c,v
def hook(t,o=0,end=False):                     # the car can only get there through Tennessee
    f,c,v=wide(t,o,o+3.1,1.02,.94);f,c=lift(f,c,v,26+6*math.sin(t*3),KYC,.42,14)
    P=scr(TRIP if end else TRIP[::-1],v);u=S(t,o+.05,o+2.9);u=(.03+.90*(.55*u+.45*R(t,o,o+3.0))) if not end else .03+.94*(.55*u+.45*R(t,o,o+3.0));Q=cutline(P,u);lin(c,P,9,WH,.35);lin(c,Q,15,WH,1,20)
    x,y,a=at(P,u);topd(c,.75);capd(c);car(c,x,y,a,1.18)
    kx,ky=scr([px(-89.262,36.532)],v)[0];pill(c,'KENTUCKY',44,W-190,ky-6,t,-1,(150,112,8));tx,ty=scr([px(-89.36,36.425)],v)[0];pill(c,'TENNESSEE',44,clip(tx+60,200,W-200),ty,t,-1,(170,24,30))
    bx,by=scr([px(-89.513,36.543)],v)[0];pill(c,'KENTUCKY',36,clip(bx,150,W-150),by-30,t,-1,(150,112,8))
    if end:return f,c,v
    big(c,"YOU CAN'T DRIVE HERE",122,205,t,-.3,1.70,WH);big(c,'WITHOUT LEAVING',134,205,t,1.74,3.08,WH);big(c,'KENTUCKY',176,350,t,2.22,3.08,YE);return f,c,v
def three(t):                                  # 4.87-9.33: river on three sides, Tennessee on the fourth
    v=KL((4.8,-89.512,36.538,21.5),(6.4,-89.512,36.540,19.2),(9.4,-89.512,36.534,20.0))(t);f=base(v,.84);c=ctx(f);f,c=tilt(f,c,.46,mix(-4,4,R(t,4.8,9.4)));T4=S(t,7.5,7.95);tint(c,TN,v,TNC,.12+.30*T4)
    A=near(BEND,SE);arc=BEND if np.hypot(*(BEND[0]-SE))<np.hypot(*(BEND[-1]-SE)) else BEND[::-1];P=scr(arc,v);u=S(t,5.0,6.7);h=22
    f,c=lift(f,c,v,h,KYC,.30);flow(c,cutline(P,max(.02,u)),t*240,54,WAT,1,112)
    if T4>0:lin(c,cutline(scr([SW,SE],v),T4),26,TNC,1,36)
    for n,(q,a) in enumerate(((.17,5.5),(.50,5.95),(.83,6.42))):
        x,y,_=at(P,q);p=pop(t,a,.2)
        if p>0:c.save();c.translate(x,y);c.scale(p,p);c.arc(0,0,48,0,7);rgb(c,(10,60,130),1);c.fill_preserve();c.set_line_width(7);c.set_source_rgb(1,1,1);c.stroke();su,ww,hh=text2(str(n+1),58,WH);c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
    x,y=scr([(np.array(SW)+SE)/2],v)[0];p=pop(t,7.6,.2)
    if p>0:c.save();c.translate(x,y);c.scale(p,p);c.arc(0,0,50,0,7);rgb(c,(180,24,28),1);c.fill_preserve();c.set_line_width(7);c.set_source_rgb(1,1,1);c.stroke();su,ww,hh=text2('4',58,WH);c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
    pill(c,'TENNESSEE',50,clip(x+30,230,W-230),y+128,t,8.3,(170,24,30));topd(c,.7);capd(c)
    big(c,'THE MISSISSIPPI',140,205,t,4.90,7.44,WH);big(c,'ON 3 SIDES',170,350,t,6.38,7.44,BLU);big(c,'4TH SIDE',180,215,t,7.56,9.35,WH);big(c,'TENNESSEE',180,365,t,8.38,9.35,TNH);return f,c
def border(t):                                 # 12.48-18.75: the two states, then the line going west
    v=KL((12.3,-85.9,36.72,900),(13.4,-86.2,36.70,780),(14.7,-88.0,36.52,170),(15.6,-88.35,36.50,104),(17.6,-89.12,36.51,72),(18.85,-89.36,36.515,50))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.40,mix(3,-3,R(t,12.4,18.8)))
    w=clip(mix(5,8,R(t,13,15)));a=S(t,13.55,13.8);b=S(t,14.2,14.45);tint(c,TN,v,mixc((235,150,140),TNC,b),.14+.22*b,6*(t<15),1);tint(c,KY,v,mixc((250,232,170),KYC,a),.16+.24*a,6,1)
    if t<15:
        kx,ky=scr([px(-85.2,37.45)],v)[0];pill(c,'KENTUCKY',60,clip(kx,260,W-260),clip(ky,520,800),t,13.6,(150,112,8));kx,ky=scr([px(-86.3,35.75)],v)[0];pill(c,'TENNESSEE',60,clip(kx,260,W-260),clip(ky,700,1100),t,14.24,(170,24,30))
    u=S(t,15.05,18.6)
    if t>14.95:
        j=near(LINE,E1);P=scr(LINE[:j+1],v);u=clip(.55*R(t,15.0,18.62)+.45*S(t,15.0,18.62));Q=cutline(P,u);lin(c,Q,22,WH,1,34);x,y=Q[-1];rgb(c,YE,1);c.arc(x,y,24+5*math.sin(t*18),0,7);c.fill();c.set_line_width(6);c.set_source_rgb(1,1,1);c.stroke()
        r_=S(t,17.3,18.4);lin(c,scr(RIV[R0:R1],v),16,WAT,.9*r_,30)
        x_,y_=scr([px(-89.30,36.60)],v)[0]
        if t>17.7:pill(c,'MISSISSIPPI RIVER',42,clip(x_-120,250,W-250),clip(y_-170,470,1100),t,17.8,(20,90,170))
    topd(c,.7);capd(c)
    big(c,'THE BORDER',160,205,t,12.55,13.32,WH);big(c,'KENTUCKY',170,205,t,13.62,14.98,YE);big(c,'TENNESSEE',170,360,t,14.24,14.98,TNH);big(c,'1 STRAIGHT LINE',142,205,t,15.05,17.04,WH);big(c,'TO THE RIVER',160,205,t,17.10,18.77,BLU);return f,c
def hits(t):                                   # 18.75-23.46
    v=KL((18.6,-89.42,36.515,42),(19.9,-89.47,36.515,24),(23.5,-89.478,36.510,21.5))(t);f=base(v,.84);c=ctx(f);f,c=tilt(f,c,.44,mix(-3,4,R(t,18.6,23.5)))
    P=scr(RIV[near(RIV,px(-89.36,36.62)):near(RIV,px(-89.56,36.36))+1],v);u=S(t,18.8,20.4);lp=max(.04,u);flow(c,cutline(P,lp),t*260,50,WAT,1,108)
    j=near(LINE,E1);Lx=np.vstack([LINE[max(0,j-14):j+1],[SE],[SW]]);Z=scr(Lx,v);L=lens(Z);n=len(Z);g1=L[n-3]/L[-1];g2=L[n-2]/L[-1]
    q=mix(0,g1,S(t,20.85,21.74)) if t<21.76 else mix(g1,g2,S(t,21.9,22.50)) if t<22.52 else mix(g2,1,S(t,22.56,22.92))
    if t>20.82:Q=cutline(Z,max(.01,q));lin(c,Q,22,WH,1,34);x,y=Q[-1];rgb(c,YE,1);c.arc(x,y,20,0,7);c.fill()
    for i,a in((n-3,21.76),(n-2,22.50),(n-1,22.92)):boom(c,*Z[i],t,a)
    topd(c,.7);capd(c);big(c,'BUT THE RIVER',150,205,t,18.80,19.72,WH);big(c,'MAKES A LOOP',156,205,t,19.76,20.82,BLU);big(c,'THE LINE HITS IT',138,205,t,20.98,23.48,WH);big(c,'AND AGAIN',180,355,t,22.44,23.48,RD);return f,c
def split(t):                                  # 23.46-29.68
    v=KL((23.4,-89.478,36.512,21.5),(25.4,-89.49,36.518,23),(27.3,-89.495,36.530,22),(28.5,-89.372,36.522,50),(29.8,-89.372,36.522,47))(t);f=base(v,.82);c=ctx(f);f,c=tilt(f,c,.42,mix(4,-3,R(t,23.4,29.7)));a=S(t,23.55,24.4);b=S(t,25.55,26.1);tint(c,TN,v,TNC,.38*a);k=S(t,27.6,28.3);tint(c,KY,v,KYC,.36*k,8,k)
    j=near(LINE,E1);lin(c,scr(np.vstack([LINE[:j+1],[SE],[SW]]),v),14,WH,.9)
    if b>0:f,c=lift(f,c,v,mix(0,mix(52,26,S(t,27.6,28.5)),1-(1-b)**3)*(1+.10*math.sin(max(0,t-26)*4)*(t<27.4)),KYC,.34+.06*b,12)
    if t<27.4:x,y=scr([px(-89.512,36.462)],v)[0];pill(c,'TENNESSEE',54,clip(x,240,W-240),y,t,24.7,(170,24,30));x,y=scr([px(-89.512,36.541)],v)[0];pill(c,'KENTUCKY',50,x,y-40,t,27.05,(150,112,8))
    g=pop(t,28.42,.2)
    if t>28:
        p0=scr([px(-89.468,36.535)],v)[0];p1=scr([px(-89.385,36.535)],v)[0];m=(p0+p1)/2
        if g>0:
            for s_,p_ in((-1,p0),(1,p1)):lin(c,np.array([m,m+(p_-m)*g]),12,RD,1)
            c.save();c.translate(*m);c.scale(g,g);c.set_line_cap(C.LINE_CAP_ROUND)
            for w_,cl in((34,(255,255,255)),(20,RD)):c.set_line_width(w_);rgb(c,cl,1);c.move_to(-36,-36);c.line_to(36,36);c.move_to(36,-36);c.line_to(-36,36);c.stroke()
            c.restore()
        x,y=scr([px(-89.262,36.528)],v)[0];pill(c,'KENTUCKY',46,W-190,y,t,28.2,(150,112,8));x,y=scr([px(-89.513,36.543)],v)[0];pill(c,'KENTUCKY',36,clip(x,150,W-150),y-30,t,28.2,(150,112,8))
    topd(c,.7);capd(c);big(c,'BELOW THE LINE',138,205,t,23.50,25.44,WH);big(c,'TENNESSEE',180,355,t,24.72,25.44,TNH);big(c,'THIS PIECE',170,205,t,25.62,27.82,WH);big(c,'KENTUCKY',180,360,t,27.12,27.82,YE);big(c,'CUT OFF',220,235,t,27.88,29.70,RD);return f,c
def tug(t):                                    # 29.68-32.52: whose is it?
    v=KL((29.6,-89.512,36.536,22.5),(32.6,-89.512,36.538,19.5))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.46,mix(-4,3,R(t,29.6,32.6)));tint(c,TN,v,TNC,.38);ph=.5+.5*math.sin((t-29.7)*7.6);w=1-S(t,31.55,31.85);r=ph*w;col=tuple(int(mix(a,b,r)) for a,b in zip(KYC,TNC));sh=9*w*math.sin(t*41);_o=v.cx
    f,c=lift(f,c,v,30+(18*S(t,31.75,32.0))+5*w*math.sin(t*23),col,.46,10)
    x,y=scr([px(-89.512,36.462)],v)[0];pill(c,'TENNESSEE',52,clip(x,240,W-240),min(y+30,1150),t,29.6,(170,24,30));x,y=scr([px(-89.512,36.541)],v)[0];pill(c,'KENTUCKY',56,x,y-50,t,31.8,(150,112,8));topd(c,.7);capd(c)
    big(c,'TENNESSEE FOUGHT',122,205,t,29.72,31.42,TNH);big(c,'FOR DECADES',160,350,t,30.76,31.42,WH);big(c,'THEN GAVE UP',150,205,t,31.62,32.54,WH);return f,c
def people(t):                                 # 34.61-36.76 and 46.36-48.45
    A=t<40;v=(KL((34.5,-89.512,36.546,19.4),(36.9,-89.512,36.548,18.0)) if A else KL((46.2,-89.512,36.546,18.6),(48.6,-89.512,36.546,16.8)))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.42,mix(3,-2,R(t,34.5,36.9)) if A else mix(-2,2,R(t,46.2,48.6)));f,c=lift(f,c,v,26,KYC,.16,8);Q=scr(PPL,v)-[0,26]
    if A:
        for i,(x,y) in enumerate(Q):s_=pop(t,34.72+(i*.6180339887%1)*1.05,.14);man(c,x,y,1.12*s_)
        n=int(306*clip((t-34.72)/1.1));big(c,'1870',150,205,t,34.65,35.10,WH);put(c,'300+' if n>300 else str(n),230,W/2,235,t,35.12,36.78,YE);big(c,'PEOPLE',150,410,t,35.66,36.78,WH)
    else:
        for i,(x,y) in enumerate(Q):
            g=46.45+(i*.6180339887%1)*.85;al=1-R(t,g,g+.16);man(c,x,y-60*(1-al),1.12,WH,al)
        for i,(x,y) in enumerate(scr(NINE,v)-[0,20]):s_=pop(t,47.55+i*.03,.16);man(c,x,y,3.7*s_,YE)
        big(c,'LAST CENSUS',150,205,t,46.42,47.42,WH);big(c,'JUST 9',250,245,t,47.55,48.47,YE)
    topd(c,.01);capd(c);return f,c
def oneroad(t):                                # 36.76-40.76
    v=KL((36.6,-89.50,36.478,31),(38.6,-89.49,36.474,34),(40.9,-89.495,36.476,32.5))(t);f=base(v,.82);c=ctx(f);f,c=tilt(f,c,.44,mix(-3,4,R(t,36.6,40.8)));tint(c,TN,v,TNC,.30);f,c=lift(f,c,v,12,KYC,.32,8);P=scr(ROAD[::-1],v);u=S(t,36.95,38.7);lin(c,cutline(P,max(.02,u)),22,WH,1,30);dot(c,*P[0],pop(t,37.0),TNC,30)
    if t<39.3:
        x,y,a=at(P,u*.98);car(c,x,y,a,1.25)
    m=S(t,39.36,40.7)
    if t>39.26:x,y,a=at(P,.04+.90*m);mail(c,x,y-14*abs(math.sin(t*9)),1.25*pop(t,39.28,.16))
    x,y=P[0];pill(c,'TIPTONVILLE, TENNESSEE',40,clip(x+90,330,W-330),min(y+78,1185),t,37.1,(170,24,30));topd(c,.7);capd(c)
    big(c,'ONLY 1 ROAD IN',142,205,t,37.10,39.22,WH);big(c,'FROM TENNESSEE',138,350,t,38.20,39.22,TNH);big(c,'EVEN THE MAIL',150,205,t,39.32,40.78,YE);return f,c
def vote(t):                                   # 40.76-44.63
    v=KL((40.6,-89.45,36.500,34),(42.2,-89.375,36.490,49),(44.7,-89.352,36.490,51))(t);f=base(v,.80);c=ctx(f);f,c=tilt(f,c,.40,mix(4,-3,R(t,40.6,44.7)));tint(c,TN,v,TNC,.28);tint(c,KY,v,KYC,.32,7);f,c=lift(f,c,v,14,KYC,.40,8);P=scr(TRIP,v);u=clip(.5*R(t,41.0,44.35)+.5*S(t,41.0,44.35));lin(c,P,9,WH,.30);lin(c,cutline(P,max(.01,u)),18,WH,1,26);x,y,a=at(P,u);car(c,x,y,a,1.3)
    x,y=scr([HK],v)[0];p=pop(t,41.66,.2)
    if p>0:                                    # ballot box
        c.save();c.translate(clip(x+10,120,W-120),y-70);c.scale(p,p);c.rectangle(-52,-34,104,76);c.set_source_rgb(.10,.20,.42);c.fill_preserve();c.set_line_width(7);c.set_source_rgb(1,1,1);c.stroke();c.rectangle(-28,-86,56,62);c.set_source_rgb(1,1,1);c.fill();c.set_line_width(9);rgb(c,(30,150,70),1);c.move_to(-15,-58);c.line_to(-4,-44);c.line_to(17,-74);c.stroke();c.rectangle(-36,-34,72,10);c.set_source_rgb(.03,.06,.12);c.fill();c.restore()
        pill(c,'HICKMAN',42,clip(x,170,W-170),y+34,t,41.7,(150,112,8))
    x,y=scr([px(-89.40,36.405)],v)[0];pill(c,'TENNESSEE',46,clip(x+130,220,W-220),y,t,42.9,(170,24,30));topd(c,.75);capd(c)
    big(c,'TO VOTE',200,215,t,40.96,42.10,WH);big(c,'IN PERSON',160,365,t,41.60,42.10,WH);n=int(round(40*clip((t-42.10)/.38)));put(c,'%d MILES'%n,190,W/2,215,t,42.10,44.65,YE);big(c,'THROUGH TENNESSEE',116,365,t,43.52,44.65,TNH);return f,c
def scene(t):
    if t<3.06:f,c,_=hook(t);return f,c
    if t<4.87:f,c=photo('ph_riv',t,3.06,4.87,'REAL PHOTO: SEEN FROM MISSOURI',.42,.5,1.0,1.16,-1.2);big(c,'THE KENTUCKY',150,205,t,3.12,4.89,WH);big(c,'BEND',230,370,t,4.10,4.89,YE);return f,c
    if t<9.33:return three(t)
    if t<12.48:f,c=still('survey',t,9.33,12.48,(455,840),(420,880),1.0,1.16);big(c,'1819',250,235,t,9.92,11.50,YE);big(c,'SURVEYORS',180,215,t,11.56,12.50,WH);big(c,'IT STARTED IN',150,205,t,9.38,9.90,WH);return f,c
    if t<18.75:return border(t)
    if t<23.46:return hits(t)
    if t<29.68:return split(t)
    if t<32.52:return tug(t)
    if t<34.61:f,c=photo('ph_cot',t,32.52,34.61,'REAL PHOTO: THE SOUTH, ABOUT 1900',.70,.55,1.0,1.18,1.3);big(c,'RICH SOIL',180,215,t,32.94,33.92,WH);big(c,'COTTON',210,225,t,33.98,34.63,YE);big(c,'LATER',190,215,t,32.56,32.90,WH);return f,c
    if t<36.76:return people(t)
    if t<40.76:return oneroad(t)
    if t<44.63:return vote(t)
    if t<46.36:f,c=photo('ph_lane',t,44.63,46.36,'REAL PHOTO: KENTUCKY BEND',.60,.5,1.0,1.18,-1.3);big(c,'HOW MANY',180,205,t,44.80,46.38,WH);big(c,'STILL LIVE HERE?',136,355,t,45.44,46.38,YE);return f,c
    if t<48.45:return people(t)
    f,c,v=hook(t,48.45,True);big(c,'ALL OF THEM',160,205,t,48.50,49.18,WH);big(c,'LEAVE KENTUCKY',138,205,t,49.24,60,WH);big(c,'TO GET TO KENTUCKY',116,350,t,50.24,60,YE);return f,c
##SUBS##
CUT=[3.06,4.87,9.33,12.48,18.75,23.46,29.68,32.52,34.61,36.76,40.76,44.63,46.36,48.45]
