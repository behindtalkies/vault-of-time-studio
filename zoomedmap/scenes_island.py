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

GE=json.load(open('geo13.json'));BLU=(70,170,255);GO=(255,190,40);GR=(120,235,150);WAT=(60,190,255)
LW=Layer('../v6/L_wide',(-145,-50,72,-5),1);LE=Layer('L_east',(-94,-69,48.5,23.5),260);LN=Layer('L_ny',(-80,-73,44.9,41.4),420);LC=Layer('L_chi',(-89.3,-87.0,42.15,41.0),330)
def VV(lo,la,d):x,y=px(lo,la);return x,y,d*100.
def K(*a):return track([(t,*VV(lo,la,d)) for t,lo,la,d in a])
def base(v):
    o=np.full((H,W,4),(150,110,50,255),np.uint8);o=LW.draw(o,v);o=LE.draw(o,v);o=LN.draw(o,v,clip((v.k-1.2)/1.0));o=LC.draw(o,v,clip((v.k-2.6)/2.4));o=o.copy();o[...,3]=255;return o
RT=np.array(GE['RT']);MI=np.array(GE['MI']);MI=MI/MI[-1];ER=np.array(GE['ER']);IM=np.array(GE['IM']);PA={k:MI[i] for k,i in GE['MK'].items()}
def tmv(P):q=np.c_[P,np.ones(len(P))]@TM[0].T;return q[:,:2]/q[:,2:]
def scr(P,v):P=np.asarray(P,float);return tmv(np.c_[(P[:,0]-v.cx)*v.k+W/2,(P[:,1]-v.cy)*v.k+CY])
def at(u):u=u%1;return np.array([np.interp(u,MI,RT[:,0]),np.interp(u,MI,RT[:,1])])
def seg(u0,u1):
    m=(MI>u0)&(MI<u1);return np.vstack([at(u0)[None],RT[m],at(min(u1,.99999))[None]])
def lin(c,P,w,col,al=1,glow=0,dash=None,off=0):
    if len(P)<2 or al<=0:return
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_BUTT if dash else C.LINE_CAP_ROUND)
    for ww,cc,a in ([(w+glow,col,.25*al)] if glow else [])+[(w+8,(8,18,34),.55*al),(w,col,al)]:
        c.set_dash(dash or [],off);c.set_line_width(ww);rgb(c,cc,a);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
    c.set_dash([])
LY0,LY1=px(0,30.5)[1],px(0,39.5)[1]
def scl(P,v,h):                              # route on a raised island: sea level in the south, up at the edge in the north
    P=np.asarray(P,float);q=scr(P,v);q[:,1]-=h*np.clip((LY0-P[:,1])/(LY0-LY1),0,1);return q
YS=surf(cv2.imread('yacht.png',-1));YH,YW=cv2.imread('yacht.png',-1).shape[:2]
def yacht(c,v,u,h,al=1,t=0,up=0):
    if al<=0:return
    p=scl([at(u)],v,up)[0];q=scl([at(u-.004),at(u+.004)],v,up);d=math.atan2(q[1][1]-q[0][1],q[1][0]-q[0][0]);r=h*.72;z=(t*1.2)%1
    c.set_line_width(7);rgb(c,WH,(1-z)*.7*al);c.arc(p[0],p[1],r*(1+.5*z),0,7);c.stroke();c.set_source_rgba(.03,.10,.22,.88*al);c.arc(p[0],p[1],r,0,7);c.fill_preserve();c.set_line_width(8);rgb(c,WH,al);c.stroke()
    k=h/YH;c.save();c.translate(*p);c.rotate(d+math.pi/2);c.scale(k,k);c.set_source_surface(YS,-YW/2,-YH/2);c.get_source().set_filter(C.FILTER_GOOD);c.paint_with_alpha(al);c.restore()
_n=np.random.default_rng(3).normal(size=(H//4+80,W//4+80)).astype(np.float32);NZ=cv2.GaussianBlur(_n,(0,0),7,sigmaY=2.2)*9+cv2.GaussianBlur(_n,(0,0),2.2,sigmaY=.9)*2.2
def isle(f,v,h,sea,t,rs=None):               # the land inside the loop stands up, everything outside becomes ocean
    f=f.copy();m=np.zeros((H,W),np.uint8);big_=[]
    for i,r in enumerate(rs or GE['IS']):
        P=scr(r,v);cv2.fillPoly(m,[np.int32(P*16)],255,cv2.LINE_AA,4)
        if i==0:big_=P
    land=f[...,:3].copy()
    if sea>0:
        d=cv2.distanceTransform(255-(m>127).astype(np.uint8)*255,cv2.DIST_L2,5);d=cv2.GaussianBlur(d,(0,0),3);e=np.clip(d/190,0,1)[...,None]**.55
        x=int(20+18*math.sin(t*.9));y=int(20+14*math.cos(t*.7));w_=cv2.resize(NZ[y:y+H//4,x:x+W//4],(W,H),interpolation=cv2.INTER_CUBIC)[...,None]
        g=np.float32([214,178,72])*(1-e)+np.float32([122,72,20])*e+w_*3.2;foam=np.exp(-((d-10-4*math.sin(t*2.2))/7)**2)[...,None]*.55;g=g*(1-foam)+250*foam
        rr=sea*1.7-.35;yy_,xx_=np.mgrid[0:H,0:W];q=np.clip((rr*1500-d)/260+.5,0,1)[...,None] if sea<1 else 1.
        a=q*np.ones((H,W,1),np.float32);f[...,:3]=(f[...,:3]*(1-a)+g*a).clip(0,255).astype(np.uint8)
    if h>1:
        sh=cv2.warpAffine(m,np.float32([[1,0,h*.35],[0,1,h*.30]]),(W,H));sh=cv2.GaussianBlur(cv2.resize(sh,(W//4,H//4)),(0,0),4);sh=cv2.resize(sh,(W,H)).astype(np.float32)[...,None]/255*.45;f[...,:3]=(f[...,:3]*(1-sh)).astype(np.uint8)
        n=max(2,int(h/2.5))
        for i in range(n):
            z=i/(n-1);dy=-h*z;mm=cv2.warpAffine(m,np.float32([[1,0,0],[0,1,dy]]),(W,H));col=np.float32([38,58,84])*(.55+.65*z);f[...,:3][mm>127]=col.astype(np.uint8)
    M=np.float32([[1,0,0],[0,1,-h]]);tp=cv2.warpAffine(land,M,(W,H),borderMode=cv2.BORDER_REPLICATE);mm=cv2.warpAffine(m,M,(W,H)).astype(np.float32)[...,None]/255;u=min(1,h/40+sea);tp=(tp.astype(np.float32)*(1+.10*u)+6*u).clip(0,255);f[...,:3]=(f[...,:3]*(1-mm)+tp*mm).astype(np.uint8);f=np.ascontiguousarray(f);c=ctx(f)
    if u>0:
        P=big_[::2]-[0,h];c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_line_width(5);c.set_source_rgba(1,1,1,.95*u);c.stroke()
    return f,c
P_={n:pic4(n) for n in('river','race','ever','dig','fo','ro','sw','rock','p1840','pim','evr')};PB={}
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
    p=pop(t,a,.2)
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
    for p_,q_ in((0,0),(.35,.5),(.65,.5),(1,0)):g.add_color_stop_rgba(p_,.02,.03,.06,q_)
    c.set_source(g);c.rectangle(0,1200,W,360);c.fill()
def still(n,t,a,b,c0,c1,z0,z1,lbl='ILLUSTRATION',e=.55):
    u=.5*S(t,a,b)+.5*R(t,a,b);f,c,v=view(P_[n],mix(c0[0],c1[0],u),mix(c0[1],c1[1],u),mix(z0,z1,u));topd(c,e);capd(c);lbl and lab(c,lbl,32,190,1250,t,a+.1,b+.03,WH);return f,c

CEN=(-82.6,35.9)
H0=(-82.6,43.6,29.6)
def hook(t):                                 # 0-3.72: the island first, then the real map comes back around it
    v=K((0,*H0),(1.9,-82.6,43.0,28.6),(3.8,-82.6,41.0,27.4))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,mix(.62,.46,S(t,1.5,2.6)),mix(2,-3,R(t,0,3.8)));k=1-S(t,1.80,2.45);h=92*k;f,c=isle(f,v,h,k,t) if k>.01 else (f,c)
    u=min(.10+.90*(.35*R(t,0,3.05)+.65*S(t,0,3.05)),.9995);lin(c,scl(seg(0,u),v,h),17,YE,1,34);yacht(c,v,u if u<.9995 else 0,108,1,t,h);big(c,'THIS IS AN ISLAND?',118,215,t,-.3,1.86,YE);big(c,'AROUND THE',150,205,t,1.90,3.74,WH);big(c,'EASTERN US',176,360,t,2.24,3.74,YE);return f,c
T_=[(3.7,0),(4.85,.012),(6.05,PA['sea']*.93),(6.7,PA['sea']),(7.6,PA['sea']+.20),(8.55,PA['hud']-.02),(9.15,PA['hud']+.012),(9.95,PA['lak']),(11.2,.985),(11.75,.9995)]
def ud(t):return float(np.interp(t,[q[0] for q in T_],[q[1] for q in T_]))
def us(t):return sum(ud(t+d)*w for d,w in((-.16,.2),(-.08,.2),(0,.2),(.08,.2),(.16,.2)))
def trip(t):                                 # 3.72-12.42
    v=K((3.6,-87.9,41.7,3.4),(4.7,-88.0,41.5,4.2),(6.1,-88.9,33.2,12.5),(7.1,-83.6,28.6,11.0),(8.5,-76.6,37.2,11.0),(9.4,-76.2,43.2,8.5),(10.5,-82.6,45.0,11.5),(11.6,-86.6,42.5,6.2),(12.5,-87.0,42.1,5.0))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.5,0);u=us(t);lin(c,scr(seg(0,u),v),17,YE,1,34);yacht(c,v,u if u<.9995 else 0,128,1,t)
    x,y=scr([px(-87.75,41.92)],v)[0];pill(c,'CHICAGO',50,clip(x-150,190,W-190),y-92,t,3.95,(24,34,54)) if t<5.0 or t>11.0 else 0
    big(c,'START: CHICAGO',134,205,t,3.88,4.98,WH);big(c,'DOWN THE RIVERS',122,205,t,5.02,6.70,WH);big(c,'TO THE GULF',154,345,t,5.80,6.70,YE);big(c,'FLORIDA',210,235,t,6.80,7.72,YE);big(c,'NEW YORK',200,235,t,7.92,9.12,YE);big(c,'GREAT LAKES',160,215,t,9.22,10.88,YE);big(c,'BACK IN CHICAGO',122,205,t,10.94,12.44,WH);return f,c
def miles(t):                                # 12.42-14.04: the whole lap, counting up
    v=K((12.3,-86.0,41.8,9.0),(13.3,-82.6,41.0,27.2),(14.1,-82.6,41.0,26.4))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.42,mix(4,-3,R(t,12.3,14.1)));lin(c,scr(RT[::2],v),17,YE,1,34);q=scr(seg(max(0,R(t,12.5,13.4)-.14),max(.001,R(t,12.5,13.4))),v)
    if t<13.42:lin(c,q,20,WH,.95,40)
    n=int(round(mix(4800,6000,S(t,12.42,12.95))/50)*50);put(c,'{:,}'.format(n),230,W/2,215,t,12.44,14.06,YE);big(c,'MILES',170,385,t,12.9,14.06,WH);return f,c
def year(t):                                 # 15.5-16.62
    v=K((15.4,-82.6,41.0,27.6),(16.8,-82.6,41.0,26.6))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.42,-3);u=mix(.02,.62,R(t,15.4,16.7));lin(c,scr(RT[::2],v),10,WH,.45);lin(c,scr(seg(0,u),v),17,YE,1,34);yacht(c,v,u,104,1,t);big(c,'MOST TAKE',160,205,t,15.56,16.66,WH);big(c,'1 YEAR',220,370,t,16.02,16.66,YE);return f,c
def gapmark(c,v,al,w=22,blink=1):
    lin(c,scr(ER,v),w,RD,al,30);lin(c,scr(IM,v),w,RD,al,30)
def reveal(t):                               # 22.5-27.48
    v=K((22.4,-82.6,38.9,28.0),(24.0,-82.6,39.0,26.8),(25.1,-82.5,39.2,23.0),(26.1,-82.7,40.8,27.4),(27.6,-82.7,40.4,27.2))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,mix(.42,.62,S(t,22.6,24.4)),mix(-4,2,R(t,22.4,27.5)));k=S(t,25.3,26.0);h=74*pop(t,23.72,.5)*(1-k);sea=S(t,22.9,24.3)*(1-k)
    if h>1 or sea>0:f,c=isle(f,v,max(0,h),sea,t)
    lp=1-S(t,22.7,23.2);lin(c,scr(RT[::2],v),17,YE,lp,34)
    if k>0:lin(c,scr(RT[::2],v),14,WAT,k,26);gapmark(c,v,S(t,25.9,26.2))
    big(c,'SO TECHNICALLY',134,205,t,22.7,23.76,WH);big(c,"IT'S AN ISLAND",146,215,t,23.86,25.12,YE);big(c,"NATURE DIDN'T",140,205,t,25.22,26.66,WH);big(c,'MAKE IT ONE',150,345,t,25.94,26.66,WH);big(c,'PEOPLE DID',176,220,t,26.72,27.5,YE);return f,c
def gaps(t):                                 # 27.48-28.55
    v=K((27.4,-82.7,40.4,26.8),(28.7,-82.0,42.6,21.5))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.5,0);lin(c,scr(RT[::2],v),14,WAT,1,26);gapmark(c,v,.75+.25*math.sin(t*12),26)
    for P,a in((ER,27.6),(IM,27.76)):x,y=scr([P[len(P)//2]],v)[0];ring(c,x,y,t,a,28.7,WH,92)
    big(c,'2 GAPS',230,235,t,27.60,28.57,RD);return f,c
def ny(t):                                   # 28.55-33.4 and 37.02-39.0
    A=t<34
    v=(K((28.4,-78.6,41.9,14.0),(29.6,-76.35,42.55,7.6),(33.5,-76.3,42.6,6.9)) if A else K((36.9,-76.3,42.6,7.2),(39.1,-76.3,42.6,6.4)))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.5,mix(-3,3,R(t,28.4,33.5)) if A else mix(3,-2,R(t,37,39)))
    for a_,b_ in((PA['sea'],PA['erie']),(PA['lak'],1)):P=scr(seg(a_,b_),v);lin(c,P,16,WAT,1,26)
    E_=scr(ER,v);rv=E_[::-1]
    if A:
        lin(c,E_,20,RD,S(t,28.8,29.2),30,[30,20],-t*46);n=S(t,31.85,32.9)
        if n>0:lin(c,cutline(E_,n),26,YE,1,40)
        for i_,a in((0,30.05),(-1,30.95)):dot(c,*E_[i_],pop(t,a),WH,24)
        x,y=E_[0];pill(c,'HUDSON RIVER',46,clip(x-60,230,W-240),y+215,t,30.05,(20,90,170));x,y=E_[-1];pill(c,'GREAT LAKES',46,clip(x+40,230,W-230),y+130,t,30.95,(20,90,170))
        big(c,'GAP #1',230,235,t,28.66,31.76,RD);big(c,'363 MILES',200,235,t,31.88,33.42,YE)
    else:
        n=S(t,37.1,38.5);lin(c,E_,14,RD,1-n*.4,0,[30,20]);Q=cutline(E_,n)
        if n>0:lin(c,Q,44,(250,250,250),.35);lin(c,Q,30,WAT,1,60);x,y=Q[-1];c.set_source_rgba(1,1,1,.95);c.arc(x,y,20+5*math.sin(t*20),0,7);c.fill()
        big(c,'THE ERIE CANAL',136,205,t,37.08,39.02,WH);big(c,'CUTS THROUGH',148,345,t,38.0,39.02,YE)
    return f,c
def chic(t):                                 # 40.55-45.2 and 49.4-50.9
    A=t<46
    v=(K((40.4,-85.0,41.7,9.0),(42.4,-88.15,41.60,2.7),(45.3,-88.15,41.60,2.3)) if A else K((49.3,-88.12,41.60,2.5),(51.0,-88.12,41.60,2.1)))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.5,mix(-4,3,R(t,40.4,45.3)) if A else 2)
    I_=scr(IM,v);lin(c,scr(seg(.86,1),v),16,WAT,1,26);m=PA['ill']+.0;Q0=scr(np.vstack([IM[-1:],seg(MI[np.argmin(np.hypot(*(RT-IM[-1]).T))],PA['mis'])]),v);lin(c,Q0,16,WAT,1,26)
    if A:
        lin(c,I_,22,RD,S(t,40.9,41.3),34,[30,20],-t*46);n=S(t,43.85,44.7);n>0 and lin(c,cutline(I_[::-1],n),28,YE,1,40)
        for i_,a in((0,42.7),(-1,42.9)):dot(c,*I_[i_],pop(t,a),WH,24)
        x,y=I_[0];pill(c,'LAKE MICHIGAN',44,clip(x+150,230,W-230),y+118,t,42.75,(20,90,170));x,y=I_[-1];pill(c,'ILLINOIS RIVER',44,clip(x+90,230,W-230),y+130,t,42.95,(20,90,170))
        big(c,'ONE LAST',160,205,t,40.98,42.66,WH);big(c,'STRIP OF LAND',140,345,t,41.62,42.66,RD);big(c,'NEAR CHICAGO',140,205,t,42.72,43.80,WH);big(c,'96 MILES',220,235,t,43.86,45.26,YE)
    else:
        n=S(t,49.6,50.45);lin(c,I_,14,RD,1-n,0,[30,20]);Q=cutline(I_,n)
        if n>0:lin(c,Q,50,(250,250,250),.35);lin(c,Q,34,WAT,1,60);x,y=Q[-1];c.set_source_rgba(1,1,1,.95);c.arc(x,y,24+6*math.sin(t*20),0,7);c.fill()
        big(c,'THE LAST GAP',146,205,t,49.5,50.92,WH);big(c,'OPENS',220,370,t,50.36,50.92,YE)
    return f,c
def fin_(t):                                 # 50.9-end: the boat is on its lap again, the last picture is the first one
    v=K((50.8,-84.2,38.6,15.5),(52.2,-82.6,43.2,28.6),(54.0,*H0))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.62,mix(-10,2,.4*R(t,50.8,54.0)+.6*S(t,50.8,54.0)));h=92*pop(t,52.40,.5);sea=S(t,51.1,52.5);f,c=isle(f,v,max(0,h),sea,t);w=S(t,52.45,52.75);u=mix(.62,1.10,(.5*R(t,52.4,54.1)+.5*S(t,52.4,54.1)))
    if w>0:P=scl(np.vstack([seg(.62,min(u,.9995))]+([seg(0,u-1)] if u>1.003 else [])),v,h);lin(c,P,17,YE,w,34);yacht(c,v,u%1,108,w,t,h)
    big(c,'THE EASTERN US',134,205,t,51.10,52.42,WH);big(c,'BECAME',150,205,t,52.44,60,WH);big(c,'AN ISLAND',180,360,t,52.66,60,YE);return f,c
def scene(t):
    if t<3.72:return hook(t)
    if t<12.42:return trip(t)
    if t<14.04:return miles(t)
    if t<15.50:f,c=still('river',t,14.04,15.50,(512,900),(512,960),1.04,1.24);big(c,'AND YOU NEVER',138,205,t,14.06,15.52,WH);big(c,'LEAVE THE WATER',122,340,t,14.56,15.52,BLU);return f,c
    if t<16.64:return year(t)
    if t<18.95:f,c=still('race',t,16.64,18.95,(512,760),(512,700),1.05,1.34);big(c,'THE RECORD?',158,205,t,16.72,17.40,WH);big(c,'UNDER',150,205,t,17.44,18.97,WH);big(c,'12 DAYS',230,370,t,17.76,18.97,YE);return f,c
    if t<22.50:
        f,c=photo('evr',t,18.95,22.50,'REAL PHOTO: MOUNT EVEREST',.52,.40,1.0,1.26,-1.2);big(c,'EACH YEAR',170,205,t,19.05,19.66,WH);big(c,'FEWER PEOPLE',146,205,t,19.70,21.50,WH);big(c,'FINISH IT',180,350,t,20.42,21.50,YE);big(c,'THAN CLIMB',160,205,t,21.54,22.52,WH);big(c,'EVEREST',200,365,t,21.76,22.52,YE);return f,c
    if t<27.48:return reveal(t)
    if t<28.55:return gaps(t)
    if t<33.42:return ny(t)
    if t<35.50:u=R(t,33.42,35.5);q=0 if t<34.16 else 1 if t<34.86 else 2;f,c=still(('fo','ro','sw')[q],t,33.42,35.50,((420,430),(640,1130),(420,1300))[q],((470,520),(700,1130),(500,1260))[q],(1.15,2.0,1.45)[q],(1.3,2.25,1.65)[q],e=.45);[big(c,s_,210,235,t,a_,b_,YE if s_=='SWAMP' else WH) for s_,a_,b_ in(('FOREST',33.48,34.14),('ROCK',34.18,34.84),('SWAMP',34.88,35.52))];return f,c
    if t<37.02:f,c=photo('p1840',t,35.50,37.02,'REAL PRINT: ERIE CANAL',.5,.42,1.0,1.16,1.2);big(c,'1825',250,235,t,35.74,37.04,YE);return f,c
    if t<39.0:return ny(t)
    if t<40.55:f,c=still('dig',t,39.0,40.55,(512,960),(512,900),1.02,1.22);big(c,'DUG MOSTLY',160,205,t,39.06,40.57,WH);big(c,'BY HAND',210,360,t,39.76,40.57,YE);return f,c
    if t<45.24:return chic(t)
    if t<47.05:f,c=still('rock',t,45.24,47.05,(512,960),(512,1000),1.04,1.26);big(c,'12 YEARS',220,225,t,45.5,47.07,YE);big(c,'TO DIG',180,385,t,46.32,47.07,WH);return f,c
    if t<49.42:f,c=photo('pim',t,47.05,49.42,'REAL PHOTO: THIS CANAL',.5,.55,1.0,1.16,-1.2);big(c,'SPRING',190,205,t,47.56,49.44,WH);big(c,'1848',250,390,t,48.26,49.44,YE);return f,c
    if t<50.90:return chic(t)
    return fin_(t)
##SUBS##
CUT=[3.72,12.42,14.04,15.50,16.64,18.95,22.50,28.55,33.42,34.16,34.86,35.50,37.02,39.0,40.55,45.24,47.05,49.42,50.90]
