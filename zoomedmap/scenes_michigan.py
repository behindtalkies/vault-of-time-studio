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





GE=json.load(open('geo12.json'));BLU=(70,170,255);GO=(255,190,40);GR=(120,235,150)
LW=Layer('../v6/L_wide',(-145,-50,72,-5),1);LG=Layer('L_glb',(-94,-80,49.5,39),240);LT=Layer('L_tolb',(-85.2,-82.9,42.35,41.2),260)
def VV(lo,la,d):x,y=px(lo,la);return x,y,d*100.
def K(*a):return track([(t,*VV(lo,la,d)) for t,lo,la,d in a])
def base(v):
    o=np.full((H,W,4),(120,90,60,255),np.uint8);o=LW.draw(o,v);o=LG.draw(o,v);o=LT.draw(o,v,clip((v.k-1.9)/1.6));o=o.copy();o[...,3]=255;return o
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
P_={n:pic4(n) for n in('mil','knife','snow','desk','car','tam','copd')};PB={}
OLD=cv2.cvtColor(cv2.imread('old34b.png'),cv2.COLOR_BGR2BGRA);OQ=2631/1500
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()
def view(im,cx,cy,z,dx=0,dy=0):q=im.shape[1]/1024;v=PV(im,q*cx,q*cy,z/q,dx,dy);f=v.base();return f,ctx(f),v
def photo(n,t,a,b,s_,cx=.5,cy=.5,z0=1.0,z1=1.14,rot=-1.4):
    im=P_[n];h,w=im.shape[:2]
    if n not in PB:
        q=cv2.resize(im[:,int(w/2-h*W/H/2):int(w/2+h*W/H/2)],(W//4,H//4),interpolation=cv2.INTER_AREA);q=cv2.resize(cv2.GaussianBlur(q,(0,0),14),(W,H));PB[n]=cv2.convertScaleAbs(q,alpha=.42);PB[n][...,3]=255
    f=PB[n].copy();u=R(t,a,b);e=1-(1-R(t,a,a+.45))**3;z=mix(z0,z1,u);cw,ch=1000,820;k=max(cw/w,ch/h)*z;x=clip(w*cx*k-cw/2,0,w*k-cw);y=clip(h*cy*k-ch/2,0,h*k-ch);g=cv2.warpAffine(im,np.float32([[k,0,-x],[0,k,-y]]),(cw,ch),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA);m=22;p=np.full((ch+2*m,cw+2*m,4),(232,240,244,255),np.uint8);p[m:m+ch,m:m+cw]=g;p[...,3]=255
    c=ctx(f);sf=surf(p);KEEP.pop();c.save();c.translate(W/2,mix(1010,890,e));c.rotate(math.radians(mix(rot*3,rot,e)));c.set_source_rgba(0,0,0,.5);c.rectangle(-cw/2-m+8,-ch/2-m+20,cw+2*m,ch+2*m);c.fill();c.set_source_surface(sf,-cw/2-m,-ch/2-m);c.get_source().set_filter(C.FILTER_GOOD);c.paint();c.restore();c._s.flush();topd(c,.25)
    lab(c,s_,46,W/2-0,1400 if 0 else 890+ch/2-52,t,a+.12,b,WH);return f,c

TO=(-84.02,41.70);UC=(-87.6,46.35)
def hook(t):
    v=K((0,-84.05,41.74,2.05),(1.5,-84.12,41.76,2.35),(2.35,-86.75,45.35,10.9),(3.12,-86.75,45.35,10.5),(4.0,-86.6,45.3,10.4))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,mix(.75,.55,S(t,1.5,2.4)),mix(-7,0,S(t,1.4,2.4)))
    p=.8+.2*math.sin(t*9);h=mix(78,20,S(t,1.4,2.3))*pop(t,-.1,.35);slab(c,GE['ST'],v,h,RD,1,R(t,.25,1.1));z=pop(t,1.98,.34)
    x,y=tm(*v(*px(-83.60,41.66)));put(c,'TOLEDO',74,clip(x-70,200,W-200),y+66,t,.05,1.62,YE);x,y=tm(*v(*px(-84.3,42.12)));put(c,'MICHIGAN',84,540,max(470,y),t,.02,1.6,WH);x,y=tm(*v(*px(-84.3,41.2)));put(c,'OHIO',84,540,min(1230,y),t,.02,1.6,WH)
    if z>0:edgeT(c,GE['UPW'][:1],v,GO,10,1,60);slab(c,GE['UPW'][:3],v,92*z,GO,1,R(t,2.15,3.0));x,y=tm(*v(*px(*TO)));put(c,'TOLEDO',52,clip(x,190,W-190),y-62,t,2.25,3.2,WH)
    big(c,'LOST THIS',200,235,t,-.3,1.80,RD);big(c,'WON ALL THIS',150,225,t,2.04,3.16,YE);return f,c
def two(t):                                  # 3.14-7.0
    v=K((3.0,-86.75,45.35,10.5),(4.1,-86.4,45.35,10.3),(4.65,-86.4,45.35,10.2),(5.5,-88.0,46.35,7.4),(7.1,-88.3,46.3,6.8))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.55,0);u=S(t,3.5,3.95);k=S(t,4.62,5.0)
    slab(c,GE['LP'][:3],v,mix(0,46,pop(t,3.62,.3))*(1-k),(90,170,255),.92*(1-k)*S(t,3.2,3.5));slab(c,GE['UPE'][:2]+GE['UPW'][:3],v,mix(20,50,pop(t,3.76,.3)),GO,.95)
    w=S(t,5.55,6.1);fillT(c,GE['WI'][:1],v,(70,200,140),.42*w);w>0 and edgeT(c,GE['WI'][:1],v,WH,4,w*.8)
    B=[tm(*v(*p)) for p in GE['BD']];q=S(t,5.65,6.5)
    if q>0:line(c,cutline(B,q),RD,17);
    x,y=tm(*v(*px(-84.6,43.6)));tagT(c,'MICHIGAN',60,x,y-46,t,3.4,4.75,WH);x,y=tm(*v(*px(-87.3,46.35)));tagT(c,'ALSO MICHIGAN',50 if t<4.9 else 58,x,y-54,t,3.78,6.98,(20,30,60) if 0 else WH)
    x,y=tm(*v(*px(-89.75,44.6)));tagT(c,'WISCONSIN',92,x,y,t,6.12,7.02,WH)
    big(c,'SPLIT IN TWO',150,215,t,3.70,4.66,YE);big(c,'THIS PIECE IS',140,205,t,4.76,6.98,WH);big(c,'ATTACHED TO',150,345,t,5.66,6.98,YE);return f,c
def why(t):                                  # 7.0-8.42
    v=K((6.9,-87.5,46.5,7.6),(8.5,-87.2,46.6,6.9))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.55,mix(-4,3,R(t,6.9,8.5)));edgeT(c,GE['UPW'][:1],v,GO,8,1,50);slab(c,GE['UPE'][:2]+GE['UPW'][:3],v,54+8*math.sin(t*4),GO,.96,R(t,7.1,8.2));big(c,'WHY DOES',160,205,t,7.06,8.44,WH);big(c,'MICHIGAN OWN IT?',118,345,t,7.52,8.44,YE);return f,c
def pill(c,s_,q,x,y,t,a,col):
    p=pop(t,a,.2)
    if p<=0:return
    w=ImageFont.truetype(XB,q).getlength(s_)+q*1.1;h=q*1.7;c.save();c.translate(x,y);c.scale(p,p);r=h*.3;c.new_path();c.arc(w/2-r,-h/2+r,r,-math.pi/2,0);c.arc(w/2-r,h/2-r,r,0,math.pi/2);c.arc(-w/2+r,h/2-r,r,math.pi/2,math.pi);c.arc(-w/2+r,-h/2+r,r,math.pi,1.5*math.pi);c.close_path();rgb(c,col,.95);c.fill();su,ww,hh=text2(s_,q,WH);c.set_source_surface(su,-ww/2,-hh/2);c.paint();c.restore()
def print_(t,cx,cy,sc,dimv=None,dk=0):            # the 1834 sheet lying on the darkened map
    v=dimv or K((8,-86.3,43.2,8.6),(17,-86.0,43.0,8.0))(t);f=base(v);f=cv2.convertScaleAbs(f,alpha=.42);f[...,3]=255
    M=np.float32([[sc,0,W/2-cx*OQ*sc],[0,sc,820-cy*OQ*sc]]);hh=int(728*OQ);ww=int(1484*OQ);im=OLD[:hh,:ww]
    m=cv2.warpAffine(np.full((hh,ww),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR);a=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if sc<.8 else cv2.INTER_CUBIC);b=(a[...,:3].astype(np.float32)*(1.05-.22*dk)).clip(0,255);sh=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),7);sh=np.roll(cv2.resize(sh,(W,H)),16,0).astype(np.float32)[...,None]/255
    o=f[...,:3].astype(np.float32)*(1-.6*sh);q=m.astype(np.float32)[...,None]/255;f=np.dstack([(o*(1-q)+b*q).clip(0,255).astype(np.uint8),np.full((H,W),255,np.uint8)]);f=np.ascontiguousarray(f);c=ctx(f);return f,c,lambda x,y:((x*OQ)*M[0,0]+M[0,2],(y*OQ)*M[1,1]+M[1,2])
def bad(t):                                  # 8.42-9.42
    u=S(t,8.3,9.6);f,c,v=print_(t,mix(1090,1080,u),mix(390,350,u),mix(.80,.88,u));big(c,'ONE BAD MAP',150,215,t,8.48,9.46,RD);pill(c,'1755 MAP, REPRINTED IN 1834',48,W/2,1230,t,8.56,(24,34,54));return f,c
TX,TY=GE['TIP']
def east(t):                                 # 9.42-13.22
    v=K((9.3,-86.2,42.6,6.6),(10.8,-85.45,42.35,6.3),(12.0,-85.45,42.2,5.9),(13.3,-85.42,42.1,5.5))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.42,0);u=S(t,10.72,11.75);y1=TY
    a=tm(*v(TX,TY));E1=px(-83.05,41.6279)[0];P=[tm(*v(mix(TX,E1,q/20),TY)) for q in range(21)]
    if u>0:line(c,cutline(P,u),YE,14,1)
    if u>.05:h=cutline(P,u)[-1];g=[tuple(q) for q in cutline(P,u)][-2:];c.save();c.translate(*h);c.rotate(math.atan2(g[1][1]-g[0][1],g[1][0]-g[0][0]));c.move_to(46,0);c.line_to(-16,-34);c.line_to(-16,34);c.close_path();c.set_source_rgba(.03,.07,.13,.6);c.set_line_width(10);c.stroke_preserve();rgb(c,YE,1);c.fill();c.restore()
    ring(c,*a,t,11.6,13.3,YE,44);x,y=tm(*v(*px(-83.56,41.74)));dot(c,x,y,pop(t,9.75),RD,15);tagT(c,'TOLEDO',62,x-20,y-62,t,9.8,13.3,WH)
    x,y=tm(*v(*px(-87.0,42.9)));tagT(c,'LAKE',52,x,y-34,t,9.6,13.3,WH);tagT(c,'MICHIGAN',52,x,y+26,t,9.6,13.3,WH)
    big(c,"OHIO'S BORDER",140,205,t,9.52,11.66,WH);big(c,'STRAIGHT EAST',138,340,t,10.98,11.66,YE);big(c,'FROM THE BOTTOM',118,205,t,11.68,13.26,WH);big(c,'OF THE LAKE',160,335,t,12.18,13.26,YE);return f,c
def dot(c,x,y,p,col=WH,r=26):
    if p<=0:return
    r*=p;c.set_source_rgba(.03,.06,.12,.75);c.arc(x,y,r+7,0,7);c.fill();rgb(c,col,1);c.arc(x,y,r,0,7);c.fill();c.set_source_rgb(1,1,1);c.arc(x,y,r*.4,0,7);c.fill()
def old(t):                                  # 13.22-15.98: both lakes on the same sheet
    u=S(t,13.72,14.36);f,c,v=print_(t,mix(925,530,u),mix(462,395,u),mix(1.02,.597,u),None,u)
    yo,yr=454,528;k=S(t,13.45,13.95)
    if k>0:a,b=v(765,yo),v(1012,yo);line(c,[a,(mix(a[0],b[0],k),a[1])],RD,14)
    z=S(t,14.3,14.7)
    if z>0:a,b=v(46,yr),v(1010,yr);line(c,[a,(mix(a[0],b[0],z),a[1])],(30,150,70),12,1,True,[26,16],-t*30)
    z=S(t,14.98,15.4)
    if z>0:x=v(830,0)[0];arrow(c,(x,v(0,yr)[1]),(x,v(0,yo)[1]+10),z,RD,13)
    x,y=v(105,430);pill(c,'REAL LAKE',62,v(200,0)[0],v(0,630)[1],t,14.3,(30,130,70));pill(c,'1755 MAP',62,v(845,0)[0],v(0,630)[1],t,14.3,(200,40,36))
    big(c,'THE OLD MAP',150,205,t,13.32,14.92,WH);big(c,'TOO FAR',190,205,t,14.98,16.0,WH);big(c,'NORTH',190,370,t,15.42,16.0,RD);pill(c,'1755 MAP, REPRINTED IN 1834',48,W/2,1236,t,13.4,(24,34,54));return f,c
def claim(t):                                # 15.98-18.86
    v=K((15.9,-84.6,42.1,4.6),(16.9,-84.12,41.70,2.25),(18.95,-84.10,41.70,1.95))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.6,mix(-5,5,R(t,15.9,18.9)));a=S(t,16.22,16.6);b=S(t,16.86,17.2)
    fillT(c,GE['OH'][:1],v,(80,150,255),.34*a);fillT(c,GE['LP'][:1],v,GO,.34*b);hi=S(t,17.35,17.7);p=.5+.5*math.sin((t-17.4)*9)
    slab(c,GE['ST'],v,62*pop(t,17.42,.3)+4,tuple(int(mix(m,n,p)) for m,n in zip((80,150,255),GO)) if hi<.5 else RD,.96 if t>16.3 else S(t,16.1,16.3),R(t,17.6,18.4))
    x,y=tm(*v(*px(-84.1,41.18)));tagT(c,'OHIO',120,x,min(y,1180),t,16.24,18.9,WH);x,y=tm(*v(*px(-84.15,42.18)));tagT(c,'MICHIGAN',104,x,max(y,555),t,16.88,18.9,WH)
    big(c,'SO WHOSE LAND',130,205,t,16.06,17.46,WH);big(c,'IS IT?',170,345,t,16.5,17.46,YE);big(c,'BOTH CLAIMED',140,205,t,17.50,18.9,WH);big(c,'TOLEDO',210,350,t,18.04,18.9,YE)
    for s_,y0,y1,a_ in((1,1130,930,16.4),(-1,600,740,17.0)):
        for X in(250,830):arrow(c,(X,y0),(X,y1),S(t,a_,a_+.4),(80,150,255) if s_>0 else GO,24,1-S(t,17.5,17.7))
    return f,c
def deal(t):                                 # 26.1-35.32
    v=K((26.0,-86.75,45.35,10.9),(27.2,-86.7,45.3,10.5),(28.0,-84.12,41.75,2.5),(29.2,-84.12,41.75,2.3),(30.0,-84.9,43.7,6.2),(30.8,-85.2,43.9,6.4),(31.35,-87.3,46.75,8.0),(32.2,-87.3,46.8,7.8),(35.4,-87.5,46.85,7.2))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.55,0);ow=S(t,28.36,28.6)
    edgeT(c,GE['UPW'][:1],v,WH,6,(.5+.4*math.sin(t*8))*S(t,26.4,26.8)*(1-S(t,27.5,27.8)))
    fillT(c,GE['OH'][:1],v,(80,150,255),.34*S(t,27.9,28.2)*(1-S(t,29.4,29.8)));col=tuple(int(mix(m,n,ow)) for m,n in zip(RD,(80,150,255)));slab(c,GE['ST'],v,mix(24,64,S(t,27.6,28.1))*(1-.6*S(t,29.3,29.8)),col,1,R(t,28.5,29.2))
    k=S(t,29.45,29.8)*(1-S(t,30.85,31.1));slab(c,GE['LP'][:3],v,60*pop(t,29.6,.3)*k,(90,170,255),.94*k,R(t,30.0,30.7))
    n=19*R(t,32.9,34.28);i=int(n);al=S(t,30.9,31.05)
    if t>30.9:
        fillT(c,GE['UPE'][:2],v,(90,170,255),.55*al);edgeT(c,GE['UPE'][:1],v,WH,4,al*.9);z=pop(t,31.0,.36);H_=86*z
        if t<32.3:edgeT(c,GE['UPW'][:1],v,GO,9,al,54);slab(c,GE['UPW'][:3],v,H_,GO,1,R(t,31.25,32.0))
        else:
            slab(c,GE['UPW'][:3],v,24,(190,150,70),1)
            for q in range(min(19,i+1)):
                h=mix(24,86,pop(t,32.9+q*(1.38/19),.16));slab(c,GE['PK'][q],v,h,RD if q%2 else (255,120,90),1)
        x,y=tm(*v(*px(-84.75,46.35)));tagT(c,'ALREADY',54,x-10,y+70,t,31.2,32.3,WH);tagT(c,"MICHIGAN'S",54,x-10,y+130,t,31.2,32.3,WH)
    big(c,'THE DEAL',200,225,t,26.5,27.92,YE);big(c,'OHIO GETS',150,205,t,27.98,29.36,WH);big(c,'TOLEDO',200,355,t,28.58,29.36,BLU);big(c,'MICHIGAN GETS',134,205,t,29.42,30.86,WH);big(c,'STATEHOOD',170,345,t,30.12,30.86,YE);big(c,'AND MOST',150,205,t,30.92,32.2,WH);big(c,'OF THIS',200,360,t,31.24,32.2,YE)
    big(c,'THE LAND IT LOST',116,205,t,32.34,34.30,WH);n_=max(1,min(19,i+1))
    if 32.9<t<34.30:put(c,'x%d'%n_,200,W/2,365,t,32.9,34.30,WH)
    big(c,'AT LEAST 19 TIMES',150,215,t,34.34,35.36,YE);pill(c,'1 SLICE = THE LOST STRIP',56,W/2,1262,t,32.95,(150,34,30));return f,c
def stamp(c,s_,x,y,q,t,a,col,rot):
    if t<a:return
    u=R(t,a,a+.13);k=mix(2.1,1,u*u);w=ImageFont.truetype(XB,q).getlength(s_)+90;c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);al=.92*min(1,u*1.6);c.set_line_width(17);c.set_line_join(C.LINE_JOIN_ROUND);rgb(c,col,al);c.rectangle(-w/2,-q*.66,w,q*1.32);c.stroke();su,ww,hh=text2(s_,q,col);c.set_source_surface(su,-ww/2,-hh/2);c.paint_with_alpha(al);c.restore()
def text2(s_,q,col):
    k=('st',s_,q,col)
    if k not in _t:fo=ImageFont.truetype(XB,q);l,tp,r,b=fo.getbbox(s_);im=Image.new('RGBA',(r-l+8,b-tp+8));ImageDraw.Draw(im).text((4-l,4-tp),s_,font=fo,fill=col+(255,));_t[k]=(surf(np.array(im)[...,[2,1,0,3]]),im.size[0],im.size[1])
    return _t[k]
def desk(t):                                 # 37.42-41.32
    if 39.56<=t<40.48:
        u=R(t,39.5,40.55);f,c,v=view(P_['desk'],mix(330,250,u),mix(1190,1230,u),mix(1.75,2.05,u));topd(c,.6);big(c,'NEARLY BROKE',146,215,t,39.58,40.5,RD);lab(c,'ILLUSTRATION',38,W/2,1192,t,39.6,40.5,WH);return f,c
    j=.075*math.exp(-max(0,t-38.06)*13)*(t>38.06)+.075*math.exp(-max(0,t-40.68)*13)*(t>40.68);jx=9*j/.075*math.sin(t*95);u=R(t,37.3,41.4);f,c,v=view(P_['desk'],mix(505,525,S(t,37.3,41.4))+jx,mix(775,840,u),mix(1.02,1.16,u)+j)
    if t<38.55 or t<40.5:
        x,y=v(520*1.5,720*1.5);a=1-S(t,40.42,40.58)*.72;c.push_group();stamp(c,'NO',x,y,250,t,37.98,(196,40,34),-.10);c.pop_group_to_source();c.paint_with_alpha(a)
    else:
        x,y=v(520*1.5,720*1.5);c.push_group();stamp(c,'NO',x,y,250,t,37.98,(196,40,34),-.10);c.pop_group_to_source();c.paint_with_alpha(.28)
    x,y=v(520*1.5,830*1.5);stamp(c,'YES',x,y,250,t,40.60,(24,120,60),.06);topd(c,.55)
    big(c,'MICHIGAN VOTES',128,205,t,37.5,38.52,WH);big(c,'3 MONTHS LATER',128,205,t,38.6,39.56,WH);big(c,'NEARLY BROKE',146,215,t,39.62,40.48,RD);big(c,'IT GAVE IN',180,220,t,40.52,41.36,YE);lab(c,'ILLUSTRATION',38,W/2,1192,t,37.55,41.36,WH);return f,c
CR=[px(*p) for p in((-89.55,46.68),(-89.25,46.83),(-88.95,46.98),(-88.62,47.10),(-88.42,47.25),(-88.15,47.40),(-87.92,47.46))]
def copper(t):                               # 41.32-43.05 and 44.38-46.1
    v=K((41.2,-88.1,46.3,6.6),(43.1,-88.6,46.75,4.2))(t) if t<43.6 else K((44.3,-88.6,46.9,3.6),(46.2,-88.65,47.0,2.6))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.55,mix(-6,4,R(t,41.2,46.2)));edgeT(c,GE['UPW'][:1],v,GO,8,1,40);fillT(c,GE['UPW'][:3],v,GO,.20);u=S(t,41.7,42.6);P=[tm(*v(*p)) for p in CR];pu=.8+.2*math.sin(t*7)
    if u>0:
        for w,a in((150,.10),(96,.16),(56,.30)):c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);rgb(c,(255,120,40),a*pu);Q=cutline(P,u);c.move_to(*Q[0]);[c.line_to(*q) for q in Q[1:]];c.stroke()
        line(c,cutline(P,u),(255,140,60),24)
        for i_ in range(16):
            q=i_/15;
            if q<u:z=.5+.5*math.sin(t*6+i_*2.1);x,y=cutline(P,max(q,.01))[-1];c.set_source_rgba(1,.95,.8,z);c.arc(x+14*math.sin(i_*5),y+10*math.cos(i_*3),4+4*z,0,7);c.fill()
    x,y=P[2];tagT(c,'COPPER',84,x+190,y+120,t,42.2,43.1,(255,170,90));tagT(c,'COPPER',96,x+190,y+170,t,44.4,46.2,(255,170,90))
    big(c,'THE 1840s',200,220,t,41.84,43.1,YE);big(c,'THAT FROZEN',140,205,t,44.46,46.16,WH);big(c,'WILDERNESS HELD',118,335,t,45.06,46.16,YE);return f,c
def cop(t):                                  # 46.1-48.36
    f,c=photo('copd',t,46.1,48.4,'REAL MICHIGAN COPPER',.5,.5,1.0,1.12,-1.2);big(c,'ONE OF EARTH\'S',134,205,t,46.12,48.38,WH);big(c,'RICHEST DEPOSITS',118,335,t,46.4,48.38,YE);return f,c
def last(t):                                 # 50.36-end
    v=K((50.2,-84.15,41.78,2.6),(51.4,-84.15,41.78,2.4),(52.4,-86.75,45.35,10.9),(55.0,-86.75,45.4,10.3),(56.5,-86.75,45.4,10.2))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.55,0);slab(c,GE['ST'],v,mix(64,22,S(t,51.4,52.3)),(80,150,255),1,R(t,50.6,51.4));z=pop(t,53.98,.34);w=S(t,51.9,52.3)
    if w>0:edgeT(c,GE['UPW'][:1],v,GO,9,w,30+34*max(0,z));slab(c,GE['UPW'][:3],v,mix(26,104,max(0,z)),GO if z>0 else (190,150,70),w,R(t,54.2,55.1))
    x,y=tm(*v(*px(-83.75,41.66)));put(c,'TOLEDO',52,clip(x,190,W-190),y-66,t,52.4,60,WH)
    big(c,'OHIO WON',170,205,t,50.42,51.78,WH);big(c,'TOLEDO',200,360,t,51.12,51.78,BLU);big(c,'AND MICHIGAN?',140,215,t,51.84,52.86,WH);big(c,'LOST THE WAR',146,205,t,52.96,60,WH);big(c,'TOOK THE TREASURE',118,340,t,54.06,60,YE);return f,c
def still(n,t,a,b,c0,c1,z0,z1,lbl='ILLUSTRATION',e=.55):
    u=.5*S(t,a,b)+.5*R(t,a,b);f,c,v=view(P_[n],mix(c0[0],c1[0],u),mix(c0[1],c1[1],u),mix(z0,z1,u));topd(c,e);lbl and lab(c,lbl,38,W/2,1192,t,a+.1,b+.03,WH);return f,c
def scene(t):
    if t<3.14:return hook(t)
    if t<7.0:return two(t)
    if t<8.42:return why(t)
    if t<9.42:return bad(t)
    if t<13.22:return east(t)
    if t<15.98:return old(t)
    if t<18.86:return claim(t)
    if t<22.30:f,c=still('mil',t,18.86,22.30,(512,900),(512,860),1.02,1.22);big(c,'1835',250,235,t,18.98,20.42,YE);big(c,'BOTH SIDES SENT',122,205,t,20.46,22.32,WH);big(c,'ARMED MEN',180,345,t,21.06,22.32,RD);return f,c
    if t<26.12:f,c=still('knife',t,22.30,26.12,(540,860),(500,900),1.0,1.26);big(c,'WORST INJURY?',144,215,t,22.42,23.28,WH);big(c,'1 MAN STABBED',144,205,t,23.36,25.42,WH);big(c,'WITH THIS',180,345,t,24.52,25.42,RD);big(c,'HE LIVED',220,235,t,25.48,26.14,YE);return f,c
    if t<35.32:return deal(t)
    if t<37.42:f,c=still('snow',t,35.32,37.42,(512,860),(512,660),1.02,1.36);snowf(c,t);big(c,'A FROZEN',180,215,t,36.26,37.44,WH);big(c,'WILDERNESS',164,365,t,36.82,37.44,BLU);big(c,'MICHIGAN',180,215,t,35.42,36.22,WH);big(c,'WAS NOT IMPRESSED',112,350,t,35.5,36.22,YE);return f,c
    if t<41.32:return desk(t)
    if t<43.05:return copper(t)
    if t<44.38:f,c=photo('car',t,43.05,44.38,'REAL PHOTO: ABOUT 1906',.5,.72,1.0,1.14,1.2);big(c,'THE MINING RUSH',118,205,t,43.08,44.4,WH);return f,c
    if t<46.10:return copper(t)
    if t<48.36:return cop(t)
    if t<50.36:f,c=photo('tam',t,48.36,50.36,'REAL PHOTO: 1905',.40,.5,1.0,1.14,-1.2);big(c,'11 BILLION',170,205,t,48.44,50.38,YE);big(c,'POUNDS',190,355,t,49.36,50.38,WH);return f,c
    return last(t)
def snowf(c,t):
    for i in range(70):
        z=.4+.6*((i*37)%100)/100;x=((i*173.3)%1200+(-150*t-26*math.sin(t*1.3+i))*z)%1200-60;y=((i*271.7)%2000+330*t*z)%2000-40;c.set_source_rgba(1,1,1,.35+.4*z);c.arc(x,y,2+4.5*z,0,7);c.fill()
##SUBS##
CUT=[3.14,7.0,8.42,9.42,13.22,15.98,18.86,22.30,26.12,35.32,37.42,39.56,40.48,41.32,43.05,44.38,46.10,48.36,50.36]
