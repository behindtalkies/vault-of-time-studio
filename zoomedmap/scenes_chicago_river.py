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
P_={n:pic4(n) for n in('night','dam','storm','ph_elev','ph_can','ph_dig','ph_lock','ph_bub','ph_gate')};PB={}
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
    p=pop(t,a,.2)*(clip((y-425)/45) if s_=='CHICAGO' else 1)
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


GE=json.load(open('geo14.json'));BLU=(70,170,255);WAT=(40,150,255);BR=(176,120,52);OR=(255,150,50)
ilat=lambda y:math.degrees(2*math.atan(math.exp(math.radians(mer(72)-y/100)))-math.pi/2)
bnd=lambda b:(b[0]/100-145,b[2]/100-145,ilat(b[1]),ilat(b[3]))
LE=Layer('../v13/L_east',(-94,-69,48.5,23.5),260);LH=Layer('../v13/L_chi',(-89.3,-87.0,42.15,41.0),330);LM=Layer('L_m',bnd(GE['BM']),260);LC=Layer('L_c',bnd(GE['BC']),420)
def base(v):
    o=np.full((H,W,4),(120,72,34,255),np.uint8);o=LE.draw(o,v);o=LH.draw(o,v,clip((v.k-2.6)/2.4));o=LM.draw(o,v,clip((v.k-14)/14));o=LC.draw(o,v,clip((v.k-190)/90));o=o.copy();o[...,3]=255;return o
cx0,cy0,cx1,cy1=GE['BC'];mx0,my0,mx1,my1=GE['BM']
cc=lambda x,y:(cx0+(cx1-cx0)*x/1400,cy0+(cy1-cy0)*y/1400)          # point on the city picture (0-1400)
mc=lambda x,y:(mx0+(mx1-mx0)*x/1536,my0+(my1-my0)*y/1152)          # point on the region picture
def KC(*a):return track([(t,*cc(x,y),d) for t,x,y,d in a])
def KM(*a):return track([(t,*mc(x,y),d) for t,x,y,d in a])
RV=np.array(GE['R']);MK=GE['MK'];DN=np.array(GE['DOWN']);LOCK,FORK,DAM,LPT=(MK[k] for k in('lock','fork','damen','lockport'))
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
def arr2(c,x,y,d,L,al,col=RD,w=54):       # one big fat arrow, direction d (radians)
    if al<=0:return
    dx,dy=math.cos(d),math.sin(d);arrow(c,(x-dx*L/2,y-dy*L/2),(x+dx*L/2,y+dy*L/2),1,col,w,al)
# --- dirty water spreading in the lake, worked out in map space
_i=cv2.resize(cv2.imread('L_c.png'),(768,768),interpolation=cv2.INTER_AREA).astype(int);_w=((_i[...,0]>_i[...,2]+38)&(_i[...,0]>62)).astype(np.uint8);_w[:,:270]=0;_w=cv2.morphologyEx(_w,cv2.MORPH_CLOSE,np.ones((5,5)));_n,_lb,_st,_=cv2.connectedComponentsWithStats(_w);_b=int(np.argmax(_st[1:,4]))+1;WM=cv2.GaussianBlur((_lb==_b).astype(np.float32),(0,0),1.2)
_y,_x=np.mgrid[0:768,0:768].astype(np.float32);MX,MY=[q*768/1400 for q in(765,503)];_r=np.random.default_rng(5);NN=sum(cv2.GaussianBlur(_r.normal(size=(768,768)).astype(np.float32),(0,0),s)*s*k for s,k in((38,1.),(16,.7),(6,.35)));NN/=NN.std();DS=np.hypot((_x-MX)*.92,(_y-MY)*1.02)+NN*15
def plume(f,v,r,al=1):
    if r<=0 or al<=0:return f
    a=np.clip((r-DS)/34,0,1)*WM*(.86-.34*np.clip(DS/max(r,1),0,1));m=np.zeros((768,768,4),np.uint8);A=a*al;m[...,:3]=(np.float32([38,78,116])*A[...,None]).astype(np.uint8);m[...,3]=(A*255).astype(np.uint8)
    k=v.k*(cx1-cx0)/768;X0,Y0=v(cx0,cy0);o=cv2.warpAffine(m,np.float32([[k,0,X0],[0,k,Y0]]),(W,H),flags=cv2.INTER_LINEAR);q=o[...,3];g=cv2.add(cv2.multiply(f,cv2.merge([255-q]*4),scale=1/255),o);g[...,3]=255;return g
HV=(585,560,3.75)                          # home view of the river mouth: x, y, width
def riv(v,a,b):return scr(RV[a:b],v)
def hook(t):                               # 0-4.78 and the end: arrows on the real river
    v=KC((0,600,470,3.75),(1.9,575,462,3.25),(3.2,615,455,3.55),(4.9,650,450,3.7))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.50,mix(5,-3,R(t,0,4.9)));P=riv(v,24,140)
    A=1-S(t,1.98,2.22);B=S(t,2.22,2.46)
    flow(c,P,t*290,104,RD,A,165);flow(c,P,t*290,104,WAT,B,165,rev=True);topd(c,.75);capd(c)
    x,y=scr([cc(690,503)],v)[0];q=S(t,0,.12) if t>.0 else 1
    pill(c,'LAKE MICHIGAN',46,W-235,scr([cc(1000,610)],v)[0][1],t,-.3 if t<1.9 else 1.9,(20,90,170))
    big(c,'THIS RIVER FLOWS',122,205,t,-.3,1.90,WH);big(c,'THE WRONG WAY',142,340,t,-.3,1.90,RD);big(c,'THE CHICAGO RIVER',122,205,t,1.94,2.92,WH);big(c,'USED TO RUN',160,205,t,2.96,4.80,WH);big(c,'INTO THE LAKE',146,345,t,3.42,4.80,BLU);return f,c
def drank(t):                              # 6.9-10.23
    v=KC((6.8,650,440,3.7),(8.4,820,420,5.0),(10.3,930,410,5.2))(t);f=base(v);r=mix(0,300,.55*R(t,7.35,10.2)+.45*S(t,7.3,9.6));f=plume(f,v,r);c=ctx(f);f,c=tilt(f,c,.46,mix(-3,2,R(t,6.8,10.3)));flow(c,riv(v,30,140),t*250,76,BR,1,130,rev=True);topd(c,.7);capd(c)
    x,y=scr([cc(1190,395)],v)[0];p=pop(t,8.55,.3)
    if p>0:
        z=(t*1.1)%1;c.set_line_width(7);rgb(c,WH,(1-z)*.8*p);c.arc(x,y,44+70*z,0,7);c.stroke();dot(c,x,y,p,WAT,38);pill(c,'WATER INTAKE',44,clip(x,230,W-230),y+92,t,8.62,(20,90,170))
    big(c,'RIVER',190,205,t,6.98,7.62,WH);big(c,'INTO THE LAKE',146,205,t,7.66,8.50,WH);big(c,'CHICAGO DRANK',134,205,t,8.60,10.25,WH);big(c,'THIS WATER',170,350,t,9.14,10.25,RD);return f,c
def fix(t):                                # 10.23-12.95
    v=KC((10.1,640,470,4.6),(11.4,560,530,4.2),(13.0,500,620,4.6))(t);f=base(v);f=plume(f,v,300*(1-S(t,11.1,12.4)),1-.6*S(t,11.1,12.4));c=ctx(f);f,c=tilt(f,c,.5,mix(2,-4,R(t,10.1,13)));P=riv(v,24,176);A=1-S(t,11.35,11.6);B=S(t,11.6,11.9);flow(c,P,t*250,84,BR,A,140,rev=True);flow(c,P,t*320,84,WAT,B,140);topd(c,.7);capd(c)
    big(c,'THE FIX?',200,225,t,10.33,10.96,YE);big(c,'MAKE IT RUN',150,205,t,11.02,12.97,WH);big(c,'BACKWARDS',176,350,t,12.0,12.97,YE);return f,c
DV=np.array([mc(x,y) for x,y in[(960,-60),(950,60),(955,150),(972,280),(990,400),(985,520),(965,640),(960,760),(1000,880),(1080,1010),(1190,1130),(1260,1230)]])
def ridge(t):                              # 12.95-18.63: which way the rain runs
    v=KM((12.8,1130,360,30),(14.2,1020,440,46),(16.6,1010,450,47),(18.8,985,470,44))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.46,mix(-3,3,R(t,12.8,18.7)))
    from scipy.interpolate import splprep,splev
    k,_=splprep(DV.T,s=0);D=scr(np.array(splev(np.linspace(0,1,90),k)).T,v);a=S(t,15.26,15.7);b=S(t,16.9,17.3);u=S(t,13.9,14.9)
    for al,far,col in((a,W+900,BLU),(b,-900,OR)):
        if al>0:c.move_to(*D[0]);[c.line_to(*p) for p in D[1:]];c.line_to(far,D[-1][1]+400);c.line_to(far,D[0][1]-400);c.close_path();rgb(c,col,.30*al);c.fill()
    if u>0:
        Q=cutline(D,u);lin(c,Q,46,(255,240,200),.35);lin(c,Q,20,YE,1,30)
    for i,g in enumerate((.16,.34,.52)):
        x,y=D[int(g*89)]
        if a>0:o=26*math.sin(t*5-i);arr2(c,x+205+o,y+20,.08,190*a,a,BLU,38)
        if b>0:o=26*math.sin(t*5-i);arr2(c,x-215-o,y+30,math.pi-.18,190*b,b,OR,38)
    x,y=D[40];pill(c,'LOW RIDGE',46,clip(x,190,W-190),scr([mc(960,690)],v)[0][1],t,14.2,(120,84,10)) if t<15.2 else 0
    pill(c,'LAKE MICHIGAN',42,W-215,scr([mc(1300,560)],v)[0][1],t,15.9,(20,90,170));pill(c,'TO THE MISSISSIPPI',42,265,scr([mc(700,765)],v)[0][1],t,17.45,(176,84,10))
    big(c,'WEST OF THE CITY',122,205,t,13.0,13.86,WH);big(c,'THE LAND RISES',138,205,t,13.92,15.22,YE);big(c,'THIS SIDE',160,205,t,15.32,16.86,WH);big(c,'TO THE LAKE',150,345,t,16.16,16.86,BLU);big(c,'THAT SIDE',160,205,t,16.94,18.65,WH);big(c,'MISSISSIPPI',160,350,t,17.66,18.65,OR);return f,c
def canal(t):                              # 18.63-21.36
    v=KM((18.5,1010,420,40),(19.4,900,470,44),(21.5,830,560,50))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.46,mix(3,-3,R(t,18.5,21.5)));lin(c,riv(v,24,DAM+1),18,WAT,1,30);u=S(t,18.95,20.9);Q=cutline(riv(v,DAM,LPT),u)
    if u>0:
        lin(c,Q,44,(255,255,255),.30);lin(c,Q,26,YE,1,44);x,y=Q[-1];rgb(c,WH,1);c.arc(x,y,20+5*math.sin(t*20),0,7);c.fill()
    for i_,a in((DAM,18.95),(LPT,20.75)):dot(c,*scr([RV[i_]],v)[0],pop(t,a),WH,22)
    x,y=scr([RV[60]],v)[0];pill(c,'CHICAGO',46,clip(x-120,190,W-190),y-84,t,18.6,(24,34,54))
    big(c,'THEY CUT A CANAL',122,205,t,18.74,20.22,WH);big(c,'28 MILES',220,235,t,20.28,21.38,YE);return f,c
# --- cut through the ground: why the water runs away from the lake
gx=np.arange(-20,W+21,10.);GY=lambda x:820-120*np.exp(-((x-430)/230.)**2)+.03*(x-430)*(x<430)-6*np.sin(x/47.)-4*np.sin(x/19.)
BANK=790
def cutaway(t):                            # 21.36-25.8
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;g=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([150,96,40])*(1-g)+np.float32([214,170,110])*g)[:,None].clip(0,255).astype(np.uint8);z=mix(1.0,1.07,R(t,21.3,25.9));c=ctx(f);c.save();c.translate(W/2,900);c.scale(z,z);c.translate(-W/2,-900)
    def gnd(Y,cols):
        c.move_to(-60,H+80);[c.line_to(x,y) for x,y in zip(gx,Y)];c.line_to(W+60,H+80);c.close_path();gr=C.LinearGradient(0,700,0,1500);[gr.add_color_stop_rgb(p,*[q/255 for q in k]) for p,k in cols];c.set_source(gr);c.fill()
    Y=np.where(gx<BANK,GY(gx),GY(BANK)+(gx-BANK)*1.05);Y=np.minimum(Y,1090)
    dig=E(R(t,21.55,22.85));fl=np.interp(gx,[-20,BANK+60,BANK+190],[1150,1010,1000]);front=mix(BANK+190,-60,dig);T=np.where((gx>front)&(gx<BANK+190),np.maximum(Y,fl),Y)
    # back wall of the trench, then water, then the ground in front
    for i,(bx,bw,bh) in enumerate(((596,34,70),(634,30,120),(668,40,92),(712,28,170),(744,38,130))):
        by=np.interp(bx+bw/2,gx,Y);c.rectangle(bx,by-bh,bw,bh+40);c.set_source_rgb(*[q+.05*(i%2) for q in(.20,.25,.33)]);c.fill()
        for wy in range(int(bh//20)-1):
            for wx in range(int(bw//11)-1):c.rectangle(bx+7+wx*11,by-bh+10+wy*20,5,9);c.set_source_rgba(1,.88,.55,.85);c.fill()
    gnd(Y,((0,(150,112,70)),(1,(88,62,42))))
    if dig>0:c.save();c.rectangle(front,0,W,H);c.clip();gnd(Y,((0,(104,78,52)),(1,(66,48,34))));c.restore()
    LV=880;c.move_to(BANK-10,LV);wv=lambda x:LV+5*math.sin(x/34+t*5)
    wat=E(R(t,23.0,24.3))
    def water(pts):
        c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();gr=C.LinearGradient(0,860,0,1160);gr.add_color_stop_rgba(0,.25,.66,.98,.96);gr.add_color_stop_rgba(1,.06,.30,.62,.98);c.set_source(gr);c.fill()
    XX=np.arange(BANK+20,W+61,10.);water([(x,wv(x)) for x in XX]+[(W+60,1500),(BANK+20,1500)])
    if wat>0:
        w0=mix(BANK+190,-60,wat);X=np.arange(w0,BANK+191,10.);top=np.interp(X,[-60,BANK+60,BANK+190],[1046,900,LV]);tp=[(x,y+4*math.sin(x/30-t*7)) for x,y in zip(X,top)];tp[0]=(w0,1150);water(tp+[(BANK+190,1300),(w0,1300)])
    gnd(T if dig>0 else Y,((0,(168,126,78)),(1,(92,64,44))))
    c.set_line_width(12);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(.36,.62,.28);p=[(x,y) for x,y in zip(gx,Y) if x<BANK and x<=(front if dig>0 else 1e9)]
    if len(p)>1:c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
    if dig>0:
        c.set_dash([18,16]);c.set_line_width(5);c.set_source_rgba(1,1,1,.65);p=[(x,y) for x,y in zip(gx,Y) if front<=x<BANK]
        if len(p)>1:c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
        c.set_dash([])
    if wat>0:
        P=np.array([(BANK+120,955),(BANK+40,965),(400,1030),(40,1090)],float);Q=cutline(P,wat);flow(c,Q,t*330,74,WAT,1,130,band=False,s=1.25)
    if dig>0 and dig<1:c.set_source_rgb(1,.86,.2);c.arc(front,980,24+6*math.sin(t*22),0,7);c.fill()
    c.restore();c.set_line_cap(C.LINE_CAP_BUTT)
    pill(c,'LAKE + RIVER',44,W-205,800,t,21.4,(20,90,170));pill(c,'TO THE MISSISSIPPI',42,262,640,t,21.4,(176,84,10));lab(c,'NOT TO SCALE',30,170,1190,t,21.4,26,WH)
    big(c,'DEEPER',200,215,t,21.50,22.66,YE);big(c,'THAN THE RIVER',130,360,t,21.92,22.66,WH);big(c,'WATER RUNS',150,205,t,23.04,24.56,WH);big(c,'DOWNHILL',190,355,t,23.80,24.56,YE);big(c,'AWAY FROM',160,205,t,24.62,25.82,WH);big(c,'THE LAKE',190,355,t,25.04,25.82,BLU);return f,c
def towers(t):                             # 28.2-30.31: the tower, filled twenty times
    im=P_['ph_can'];h,w=im.shape[:2]
    if 'tw' not in PB:q=cv2.resize(im[:,300:300+int(h*W/H)],(W//4,H//4),interpolation=cv2.INTER_AREA);PB['tw']=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(q,(0,0),9),(W,H)),alpha=.34);PB['tw'][...,3]=255
    f=PB['tw'].copy();c=ctx(f);n=0
    BL=[(0,.36,50),(1,.36,66),(2,.36,66),(0,.36,0)]
    for i in range(20):
        a=28.30+i*.062;p=pop(t,a,.18)
        if p<=0:continue
        n=i+1;col_=i%10;row=i//10;x=W/2+(col_-4.5)*99;y=(790,1165)[row];hh=330;u=E(R(t,a+.04,a+.42));c.save();c.translate(x,y);c.scale(1,p)
        seg_=[(-39,-hh*.45,26),(-13,-hh,26),(13,-hh*.62,26)]
        def shape_():
            for x_,y_,w_ in((-39,-hh*.50,27),(-13,-hh*.90,27),(12,-hh*.66,27)):c.rectangle(x_,y_,w_,-y_)
        shape_();c.set_source_rgb(.10,.13,.19);c.fill();c.save();shape_();c.clip();c.rectangle(-60,-hh*.9*u,120,hh);gr=C.LinearGradient(0,-hh,0,0);gr.add_color_stop_rgb(0,.86,.62,.34);gr.add_color_stop_rgb(1,.55,.36,.18);c.set_source(gr);c.fill();c.restore()
        c.set_source_rgba(1,1,1,.9);c.set_line_width(4)
        for x_ in(-5,6):c.move_to(x_,-hh*.9);c.line_to(x_,-hh*1.0);c.stroke()
        c.move_to(-39,0);[c.line_to(*q) for q in((-39,-hh*.5),(-13,-hh*.5),(-13,-hh*.9),(12.5,-hh*.9),(12.5,-hh*.66),(39,-hh*.66),(39,0))];c.close_path();c.set_line_width(5);c.stroke();c.restore()
    big(c,'WILLIS TOWER',150,205,t,28.24,30.33,WH);put(c,'× %d'%max(1,n),170,W/2,365,t,28.34,30.33,YE);return f,c
STL=(-90.18,38.63)
def stl(t):                                # 30.31-34.81
    s=np.array(px(*STL));al_=np.vstack([RV,DN]);j=int(np.argmin(np.hypot(*(al_-s).T)));P0=al_[24:j+1]
    v=track([(30.2,*mc(1180,420),40),(31.3,*px(-88.4,41.2),190),(32.3,*px(-89.5,40.0),480),(33.4,*px(-89.95,38.95),230),(34.9,*px(-90.1,38.85),165)])(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.42,mix(3,-2,R(t,30.2,34.9)));u=S(t,30.6,32.3);u=.12+.88*u;P=scr(P0,v)
    Q=cutline(P,u);lin(c,Q,30,BR,1,44);flow(c,Q,t*380,34,BR,1,95,band=False,s=1.25)
    x,y=scr([px(-87.63,41.88)],v)[0];(t<32.6) and pill(c,'CHICAGO',46,clip(x-30,190,W-190),y-86,t,30.4,(24,34,54))
    x,y=scr([s],v)[0]
    if t>31.7:ring(c,x,y,t,32.0,34.9,RD,64);dot(c,x,y,pop(t,31.75),RD,34);pill(c,'ST. LOUIS',56,clip(x-60,230,W-230),y+104,t,31.8,(170,24,30))
    big(c,'THE SEWAGE',150,205,t,30.62,32.66,WH);big(c,'GOES TO ST. LOUIS',124,345,t,31.56,32.66,BR if 0 else OR);big(c,'ST. LOUIS',180,215,t,32.72,34.83,WH);big(c,'READY TO SUE',150,365,t,33.70,34.83,RD);return f,c
def site(t):                               # 34.81-37.36: night, the last dam between the river and the new canal
    v=KM((34.7,1180,300,24),(36.0,1172,312,15.5),(37.5,1168,314,14.0))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.5,mix(-4,3,R(t,34.7,37.4)));c.set_source_rgba(.01,.03,.12,.52);c.paint();P=riv(v,24,DAM+1);flow(c,P,t*170,56,WAT,1,112,rev=True);Q=riv(v,DAM,LPT);lin(c,Q,56,(30,34,44),.9);lin(c,Q,40,(92,72,50),1)
    p=scr(RV[[DAM-6,DAM+6]],v);d=math.atan2(*(p[1]-p[0])[::-1])+math.pi/2;x,y=scr([RV[DAM]],v)[0];q=pop(t,35.0,.3)*(1+.05*math.sin(t*9));L_=78*q
    if q>0:
        A_=[(x-L_*math.cos(d),y-L_*math.sin(d)),(x+L_*math.cos(d),y+L_*math.sin(d))];ring(c,x,y,t,35.0,37.4,RD,96);lin(c,A_,34,RD,1,40)
    pill(c,'THE DAM',50,clip(x+40,230,W-230),y+150,t,35.12,(170,24,30));pill(c,'NEW CANAL',42,clip(x-330,170,W-170),y+10,t,35.6,(92,66,40));topd(c,.5);capd(c)
    big(c,'EARLY',200,215,t,34.86,35.34,WH);big(c,'JANUARY 2',190,215,t,35.38,37.38,WH);big(c,'1900',230,385,t,36.46,37.38,YE);return f,c
def back(t):                               # 45.0-47.75
    v=KM((44.9,1180,330,26),(46.2,980,470,44),(47.9,880,560,52))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.46,mix(-4,3,R(t,44.9,47.9)));P=scr(np.vstack([RV,DN[:40]])[24:],v);flow(c,P,t*340,56,WAT,1,112);big(c,'AND THE RIVER',140,205,t,45.03,45.62,WH);big(c,'HAS RUN',180,215,t,45.66,47.77,WH);big(c,'BACKWARDS',180,365,t,46.06,47.77,YE);x,y=scr([RV[60]],v)[0];pill(c,'CHICAGO',46,clip(x-150,190,W-190),y-96,t,45.05,(24,34,54));return f,c
def fin_(t):                               # 51.2-end: the right way again, on the first picture
    v=KC((51.1,690,440,4.4),(52.6,640,460,3.95),(54.35,600,470,3.75))(t);f=base(v);c=ctx(f);f,c=tilt(f,c,.50,mix(-3,5,R(t,51.1,54.3)));flow(c,riv(v,24,140),t*290,104,WAT,1,165,rev=True);topd(c,.75);capd(c);pill(c,'LAKE MICHIGAN',46,W-235,scr([cc(1000,610)],v)[0][1],t,51.2,(20,90,170));big(c,'FOR A FEW HOURS',126,205,t,51.30,52.56,WH);big(c,'IT FLOWS',160,205,t,52.56,60,WH);big(c,'THE RIGHT WAY',142,345,t,52.98,60,BLU);return f,c
def scene(t):
    if t<4.78:return hook(t)
    if t<6.90:f,c=photo('ph_bub',t,4.78,6.90,'REAL PHOTO: CHICAGO, 1911',.60,.55,1.0,1.22,-1.4);big(c,'SEWAGE',210,220,t,5.36,6.92,RD);big(c,'INTO THE RIVER',136,375,t,5.98,6.92,WH);big(c,"THE CITY'S",150,205,t,4.86,5.32,WH);return f,c
    if t<10.23:return drank(t)
    if t<12.95:return fix(t)
    if t<18.63:return ridge(t)
    if t<21.36:return canal(t)
    if t<25.80:return cutaway(t)
    if t<28.20:f,c=photo('ph_dig',t,25.80,28.20,'REAL PHOTO: DIGGING THE CANAL',.5,.62,1.0,1.18,1.3);big(c,'7+ YEARS',220,225,t,25.96,27.36,YE);big(c,'ROCK + DIRT',156,215,t,27.42,28.22,WH);return f,c
    if t<30.31:return towers(t)
    if t<34.81:return stl(t)
    if t<37.36:return site(t)
    if t<39.70:f,c=still('night',t,37.36,39.70,(512,640),(575,650),1.16,1.62);big(c,'CITY OFFICIALS',134,205,t,37.46,38.86,WH);big(c,'IN SECRET',190,225,t,38.92,39.72,YE);return f,c
    if t<42.16:f,c=still('dam',t,39.70,42.16,(512,640),(512,690),1.14,1.34);big(c,'THEY BROKE',150,205,t,39.78,42.18,WH);big(c,'THE DAM',210,365,t,40.24,42.18,YE);return f,c
    if t<45.0:f,c=photo('ph_gate',t,42.16,45.0,'REAL PHOTO: LOCKPORT GATES',.42,.36,1.0,1.22,-1.2);big(c,'2 WEEKS LATER',146,205,t,42.26,43.14,WH);big(c,'THE FAR END',150,205,t,43.2,45.02,WH);big(c,'OPENS TOO',170,355,t,44.1,45.02,YE);return f,c
    if t<47.75:return back(t)
    if t<49.46:f,c=still('storm',t,47.75,49.46,(512,560),(512,600),1.30,1.45);big(c,'EXCEPT IN',160,205,t,47.84,49.48,WH);big(c,'BIG STORMS',170,355,t,48.46,49.48,YE);return f,c
    if t<51.20:f,c=photo('ph_lock',t,49.46,51.20,'REAL PHOTO: THE LAKE GATES',.36,.5,1.0,1.18,1.2);big(c,'THE LAKE GATES',138,205,t,49.40,51.22,WH);big(c,'OPEN',220,370,t,50.04,51.22,YE);return f,c
    return fin_(t)
##SUBS##
CUT=[4.78,6.90,10.23,12.95,18.63,21.36,25.80,28.20,30.31,34.81,37.36,39.70,42.16,45.0,47.75,49.46,51.20]
