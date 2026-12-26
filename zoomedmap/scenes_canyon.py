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
GE=json.load(open('geo11.json'));B_=lambda k:tuple(GE[k])
LW=Layer('../v6/L_wide',(-145,-50,72,-5),1);LF=Layer('L_far',B_('bA'),420);LR=Layer('L_reg',B_('bR'),260);LI=Layer('L_rim',B_('bM'),160);LM=Layer('L_mar',B_('bC'),160);LB=Layer('L_brg',B_('bB'),130);LO=Layer('L_old',B_('bB'),130)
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




BLU=(90,190,255);RT=[px(*p) for p in GE['route']];RVR=[px(*p) for p in GE['river']];SV,NV_=px(-112.1290,36.0560),px(-112.0530,36.2000);BG=px(-111.6315,36.8175)
def VV(lo,la,d):x,y=px(lo,la);return x,y,d*100.
def K(*a):return track([(t,*VV(lo,la,d)) for t,lo,la,d in a])
def base(v,old=0):
    o=np.full((H,W,4),(70,100,140,255),np.uint8);o=LW.draw(o,v);o=LF.draw(o,v);o=LR.draw(o,v,clip((v.k-2.2)/1.6));o=LI.draw(o,v,clip((v.k-9)/6));o=LM.draw(o,v,clip((v.k-22)/14));o=(LO if old else LB).draw(o,v,clip((v.k-110)/60));o=o.copy();o[...,3]=255;return o
_L=np.r_[0,np.cumsum([math.hypot((b[0]-a[0])*.806,b[1]-a[1]) for a,b in zip(RT,RT[1:])])]
def ra(u):d=clip(u)*_L[-1];return np.interp(d,_L,[p[0] for p in RT]),np.interp(d,_L,[p[1] for p in RT])
def road(c,v,u,w=13,al=1):
    if u<=0:return
    d=clip(u)*_L[-1];P=[v(*p) for p,l in zip(RT,_L) if l<d]+[v(*ra(u))]
    for ww,a in((w*3.2,.10),(w*2,.16)):c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(ww);rgb(c,YE,a*al);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
    line(c,P,YE,w,al)
def dot(c,x,y,p,col=WH,r=26):
    if p<=0:return
    r*=p;c.set_source_rgba(.03,.06,.12,.75);c.arc(x,y,r+8,0,7);c.fill();rgb(c,col,1);c.arc(x,y,r,0,7);c.fill();c.set_source_rgb(.06,.10,.18);c.arc(x,y,r*.42,0,7);c.fill()
def car(c,x,y,p,t):
    if p<=0:return
    u=(t*1.3)%1;c.set_line_width(6);rgb(c,WH,(1-u)*.8*p);c.arc(x,y,24+34*u,0,7);c.stroke();dot(c,x,y,p,RD,22)
# ---------- real terrain in 3D ----------
import ctypes
LIB=ctypes.CDLL('./libray3.so');_d=ctypes.c_double;_f=ctypes.c_float;_p=ctypes.c_void_p;MM=111319.49079327358;MX=lambda lo,la:(lo*MM,mer(la)*MM);EX=1.243*1.30;KP=[]
def _dem(i,n,b):z=np.ascontiguousarray(np.load(n).astype(np.float32));KP.append(z);LIB.dem(i,z.ctypes.data_as(_p),z.shape[1],z.shape[0],_d(b[0]*MM),_d(mer(b[2])*MM),_d((b[1]-b[0])*MM/z.shape[1]))
def _tex(i,n,b,fe):
    a=cv2.imread(n+'.png');s_=(b[1]-b[0])*MM/a.shape[1]
    for l in range(6):a=np.ascontiguousarray(a);KP.append(a);LIB.tex(i,l,a.ctypes.data_as(_p),a.shape[1],a.shape[0],_d(b[0]*MM),_d(mer(b[2])*MM),_d(s_),_f(fe));a=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
_dem(0,'dem.npy',GE['bZ']);_dem(1,'demf.npy',GE['bF'])
for i,(n,b,fe) in enumerate((('L_far','bA',1),('L_reg','bR',200),('L_rim','bM',150),('L_mar','bC',120),('L_brg','bB',90))):_tex(i,n,GE[b],fe)
LIB.height.restype=_f;hgt=lambda x,y:LIB.height(_d(x),_d(y))
SKY=np.float32([222,206,190,196,146,92])
class V3:
    def __init__(s,e,g,f=1000.):          # eye and target in map meters, heights already stretched
        s.e=np.float64(e);F=np.float64(g)-s.e;s.F=F/np.linalg.norm(F);s.R=np.cross(s.F,[0,0,1.]);s.R/=np.linalg.norm(s.R);s.U=np.cross(s.R,s.F);s.f=f;s.cy=H*.46
    def frame(s,sc=1.,fog=95000.):
        w,h=int(W*sc),int(H*sc);o=np.zeros((h,w,4),np.uint8);p=lambda a:a.ctypes.data_as(_p);LIB.render(p(o),None,w,h,0,h,p(s.e),p(s.R),p(s.U),p(s.F),_d(s.f*sc),_d(s.cy*sc),_f(EX),_f(fog),p(SKY));return o if sc==1 else np.ascontiguousarray(cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC))
    def __call__(s,x,y,z=None,up=0):
        q=np.float64([x,y,(hgt(x,y) if z is None else z)*EX+up])-s.e;d=max(1.,q@s.F);return W/2+s.f*(q@s.R)/d,s.cy-s.f*(q@s.U)/d
S3,N3=MX(-112.1290,36.0560),MX(-112.0530,36.2000);B3=MX(-111.6315,36.8175);MID=((S3[0]+N3[0])/2,(S3[1]+N3[1])/2)
_r=np.float64([MX(*p) for p in GE['river']]);_rl=np.r_[0,np.cumsum(np.hypot(*np.diff(_r,axis=0).T))]
_u=np.linspace(0,_rl[-1],1400);_rx=np.stack([np.interp(_u,_rl,_r[:,k]) for k in(0,1)],1)
def _sm(sg):
    k=np.exp(-.5*(np.arange(-4*sg,4*sg+1)/sg)**2);k/=k.sum();P=np.pad(_rx,((4*sg,4*sg),(0,0)),mode='reflect',reflect_type='odd');return np.stack([np.convolve(P[:,i],k,'valid') for i in(0,1)],1)
_ra,_rb=_sm(70),_sm(10)
def rv(u,w=0):i=clip(u)*1399;j=int(min(i,1398));f=i-j;return (1-w)*(_ra[j]*(1-f)+_ra[j+1]*f)+w*(_rb[j]*(1-f)+_rb[j+1]*f)
def orb(t,a,e,A,B_):                       # orbit: (center, distance, heading, pitch) from A to B
    u=E(R(t,a,e))*.75+R(t,a,e)*.25;q=[mix(np.float64(x),np.float64(y),u) for x,y in zip(A,B_)];c0,d,h_,p=q;h_,p=math.radians(h_),math.radians(p);z=c0[2]*EX
    return V3((c0[0]-d*math.sin(h_)*math.cos(p),c0[1]-d*math.cos(h_)*math.cos(p),z+d*math.sin(p)),(c0[0],c0[1],z))
def cross3(c,x,y,p):
    if p<=0:return
    r=62*p;c.set_line_cap(C.LINE_CAP_ROUND)
    for w,k in((44,(.03,.06,.12)),(26,(1,.27,.24))):
        c.set_line_width(w);c.set_source_rgb(*k)
        for q in(-1,1):c.move_to(x-r,y-q*r);c.line_to(x+r,y+q*r)
        c.stroke()
def rim3(t):                                # 4.53-10.5: the canyon between the villages
    v=orb(t,4.4,10.7,((*MID,1500.),36000.,-16.,68.),((*MID,1700.),19500.,34.,20.));f=v.frame(fog=300000.);c=ctx(f);a,b=v(*S3,up=250),v(*N3,up=250)
    u=S(t,7.0,7.7);line(c,[a,(mix(a[0],b[0],u),mix(a[1],b[1],u))],WH,11,.95,True,[24,18],-t*40) if u>0 else 0
    dot(c,*a,pop(t,4.55));dot(c,*b,pop(t,4.65));m=((a[0]+b[0])/2,(a[1]+b[1])/2);cross3(c,*m,pop(t,9.10,.22))
    big(c,'GRAND CANYON',138,215,t,4.86,6.84,YE);big(c,'YOU CAN SEE',150,205,t,6.94,8.80,WH);big(c,'THE OTHER SIDE',134,345,t,7.42,8.80,YE);big(c,'NO ROAD',190,215,t,8.92,10.46,RD);big(c,'GOES ACROSS',150,375,t,9.42,10.46,WH);return f,c
def gap3(t):                                # 18.98-22.42: ten miles wide, a mile deep
    i=int(np.argmin(np.hypot(*(_r-MID).T)));rx=_r[i];C_=(rx[0],rx[1],1500.)
    v=orb(t,17.6,21.0,((*MID,1500.),41000.,-40.,30.),((*MID,1500.),24000.,-60.,16.)) if t<21.0 else orb(t,21.0,22.0,((*MID,1500.),24000.,-60.,16.),((rx[0],rx[1],1480.),10500.,-64.,13.));f=v.frame(fog=240000.);c=ctx(f);zt=2230.;a,b=v(*S3,zt),v(*N3,zt);u=S(t,19.7,20.4)
    k_=S(t,17.95,18.6)*(1-S(t,18.92,19.12))
    if k_>0:
        A_,B_1=v(*S3,2230.),v(*N3,2230.);n_=16
        for q in range(int(n_*S(t,17.95,18.6))):
            p0=[mix(A_[j],B_1[j],q/n_) for j in(0,1)];p1=[mix(A_[j],B_1[j],(q+1)/n_) for j in(0,1)];dy=[-46*math.sin(math.pi*z/n_)-10 for z in(q,q+1)];fall=600*max(0,t-18.86)**2*(1+abs(q-8)*.3)
            for ww,cc,aa in((13,(8,18,34),.7),(7,WH,1)):
                c.set_line_width(ww);rgb(c,cc,aa*k_)
                for P0,P1 in((p0,p1),((p0[0],p0[1]+dy[0]),(p1[0],p1[1]+dy[1])),((p0[0],p0[1]+dy[0]),p1)):c.move_to(P0[0],P0[1]+fall);c.line_to(P1[0],P1[1]+fall)
                c.stroke()
    big(c,'JUST BUILD',150,205,t,17.84,19.0,WH);big(c,'A BRIDGE?',180,350,t,18.42,19.0,YE)
    wb=1-S(t,21.02,21.22)
    if u>0 and wb>0:
        line(c,[a,(mix(a[0],b[0],u),mix(a[1],b[1],u))],WH,22,wb)
        for q,z in((a,u>.02),(b,u>.98)):z and line(c,[(q[0],q[1]-44),(q[0],q[1]+44)],WH,20,wb)
    w=S(t,21.22,21.62)
    if w>0:q=v(*rx,zt);z=v(*rx);arrow(c,q,(z[0],z[1]-4),w,YE,44);line(c,[(q[0]-230,q[1]),(q[0]+230,q[1])],YE,15);line(c,[(z[0]-120,z[1]+6),(z[0]+120,z[1]+6)],YE,15,S(t,21.55,21.7))
    big(c,'THE GAP:',150,205,t,19.28,21.05,WH);big(c,'10 MILES WIDE',140,345,t,20.16,21.05,WH);big(c,'1 MILE DEEP',170,225,t,21.31,22.44,YE);return f,c
_j=int(np.argmin(np.abs(_r[:,1]-mer(36.632)*MM)));_dv=_r[_j+14]-_r[_j-14];_dv/=np.hypot(*_dv);_pv=np.float64([-_dv[1],_dv[0]])*760*1.243;W1=(_r[_j]+_pv,_r[_j]-_pv)
def fly3(t):                                # 22.42-30.5: up the river until the walls close in
    u=.35*R(t,22.2,29.75)+.65*E(R(t,22.2,29.75));near=S(t,27.6,29.9);U=mix(.03,.985,u);w=S(t,26.0,29.0);g=rv(min(1,U+.012*(1-near)),w);b_=rv(max(0,U-mix(.115,.045,near)),w*.5);d=b_-g;d/=np.hypot(*d);D_=mix(15500,1750,near);al=mix(12500,1650,near)
    if near>0:g=mix(g,np.float64(B3),near)
    v=V3((g[0]+d[0]*D_,g[1]+d[1]*D_,1500*EX+al),(g[0],g[1],1050*EX));f=v.frame(fog=170000.);c=ctx(f)
    k=S(t,27.42,27.75)*(1-S(t,28.0,28.2))
    if k>0:
        p,q=v(*W1[0],1500),v(*W1[1],1500);line(c,[p,(mix(p[0],q[0],k),mix(p[1],q[1],k))],YE,20)
        for z in(p,q)[:2 if k>.98 else 1]:line(c,[(z[0],z[1]-40),(z[0],z[1]+40)],YE,18)
    big(c,'FOLLOW',150,205,t,22.72,24.30,WH);big(c,'THE RIVER',180,350,t,23.2,24.30,BLU);big(c,'AND WAIT...',150,205,t,24.32,24.94,WH);big(c,'THE WALLS',150,205,t,24.96,26.42,WH);big(c,'CLOSE IN',180,350,t,25.6,26.42,YE)
    big(c,'10 MILES',190,225,t,26.44,27.36,WH);big(c,'1 MILE',230,235,t,27.40,28.40,YE);big(c,'AT LAST:',170,215,t,28.62,29.44,WH)
    k=S(t,29.3,29.8)
    if k>0:
        p,q=v(-111.6328*MM,mer(36.8180)*MM,1070),v(-111.6302*MM,mer(36.8170)*MM,1070);line(c,[p,(mix(p[0],q[0],k),mix(p[1],q[1],k))],YE,24)
        for z,y_ in((p,1),(q,k>.98)):y_ and line(c,[(z[0],z[1]-48),(z[0],z[1]+48)],YE,22)
    big(c,'800 FEET',200,225,t,29.46,30.50,YE);return f,c
MA=K((1.9,-112.09,36.13,.62),(2.4,-112.09,36.14,.66),(3.7,-111.92,36.42,1.85),(4.6,-111.92,36.42,1.80))
MB=K((10.4,-111.95,36.02,.95),(11.5,-111.66,36.00,.95),(12.4,-111.55,36.42,1.15),(13.3,-111.95,36.72,1.05),(14.2,-112.05,36.38,1.0),(14.9,-111.92,36.42,1.85),(16.0,-111.92,36.42,1.82),(16.7,-112.09,36.14,.46),(17.7,-112.09,36.14,.44))
MG=K((42.0,-111.6315,36.8175,.10),(43.3,-111.62,36.76,.36),(45.5,-111.60,36.40,1.05));MH=K((45.3,-111.6315,36.8180,.0085),(47.8,-111.6315,36.8180,.0074),(48.75,-111.85,36.72,.55),(49.95,-113.15,36.10,4.9),(51.3,-113.15,36.10,4.7));MN=K((30.4,-111.6315,36.8178,.026),(32.0,-111.6315,36.8180,.0095))
MJ=K((54.4,-111.6315,36.80,.16),(55.9,-111.80,36.50,1.35),(56.9,-111.92,36.42,1.85),(57.75,-112.09,36.14,.60),(58.25,-112.09,36.14,.58),(58.95,-111.92,36.42,1.80),(60,-111.92,36.42,1.72))
LP_=[px(-111.6295,36.8165)]+[px(int(a_)/1e3-116,int(b_)/1e3+34) for a_,b_ in (q_.split() for q_ in '4388 2791,4357 2722,4343 2712,4350 2661,4343 2595,4415 2509,4496 2348,4578 2256,4603 2219,4607 2195,4600 2175,4607 1994,4594 1896,4484 1649,4419 1382,4431 1352,4457 1324,4457 1275,4417 1225,4377 1197,4350 1200,4316 1188,4235 1203,4148 1249,4071 1257,4018 1248,3944 1265,3916 1258,3818 1264,3761 1225,3719 1220,3590 1213,3458 1221,3340 1240,3267 1271,3182 1290,3135 1315,3079 1323,2965 1293,2882 1287,2683 1190,2588 1195,2442 1159,2301 1160,2221 1172,2167 1194,1963 1217,1934 1201,1932 1191,1951 1189,1932 1191,1925 1163,1907 1149,1884 1110,1845 901,1855 828,1844 800,1738 734,1508 717,1473 718,1456 727,1421 769,1390 851,1378 849,1304 891,1246 879,1223 922,1176 942,1167 968,1176 1038,1170 1141,1152 1170,1076 1472,1087 1559,1083 1603,1041 1671,1039 1717,1082 1920,1100 1954,1069 1994,1015 2006,980 2039,959 2078,920 2097,911 2135,859 2169,856 2181,884 2228,928 2264,1076 2328,1162 2457,1245 2506,1344 2580,1427 2662,1479 2671,1505 2698,1577 2743,1636 2761,1738 2779,1831 2765,1893 2803,1992 2830,2022 2861,2125 2917,2145 2922,2164 2915,2175 2939,2203 2955,2249 2971,2311 2972,2371 2988,2416 3060,2421 3110,2443 3110,2548 3166,2563 3160,2597 3168,2609 3161,2666 3176,2715 3175,2724 3184,2749 3140,2844 3116,2884 3092,2913 3047,2998 3003,3101 2883,3192 2859,3274 2858,3364 2884,3474 2949,3478 2940,3617 2903,3720 2845,3746 2849,3747 2772,3731 2751,3785 2736,3783 2709,3801 2714,3812 2737,3869 2733,3881 2748,3914 2725,3939 2723,3944 2733,4153 2684,4213 2705,4249 2746,4281 2754,4320 2788'.split(','))]+[px(-111.6335,36.8185)]
LPa=[p for p in LP_ if p[1]<px(0,35.45)[1]][:14]
def map_(t):
    if t<4.53:
        v=MA(t);f=base(v);c=ctx(f);a,b=v(*SV),v(*NV_);u=S(t,2.45,3.85);road(c,v,u)
        if 0<u<1:car(c,*v(*ra(u)),1,t)
        line(c,[a,b],WH,12,1-S(t,3.0,3.4)*.4);dot(c,*a,1,WH,mix(30,20,S(t,2.4,3.7)));dot(c,*b,1,WH,mix(30,20,S(t,2.4,3.7)));big(c,'BY CAR?',210,225,t,2.13,3.30,WH);big(c,'ALMOST',150,205,t,3.36,4.54,WH);big(c,'5 HOURS',210,360,t,3.66,4.54,YE);return f,c
    if t<17.72:
        v=MB(t);f=base(v);c=ctx(f);T=[(10.5,0),(11.7,.335),(12.55,.57),(13.38,.80),(14.35,1)];u=float(np.interp(t,[q[0] for q in T],[q[1] for q in T]));road(c,v,u,mix(13,9,S(t,16.0,16.6)));z=S(t,16.0,16.6)
        a,b=v(*SV),v(*NV_);z>0 and line(c,[a,b],WH,14,z);dot(c,*a,1,WH,mix(20,30,z));dot(c,*b,pop(t,14.2),WH,mix(20,30,z));car(c,*v(*ra(u)),1-S(t,14.35,14.5),t)
        big(c,'SO YOU DRIVE',138,215,t,10.52,11.14,WH)
        for s_,a_,b_2 in(('EAST',11.18,11.86),('NORTH',11.90,12.74),('WEST',12.78,13.40),('SOUTH',13.44,14.36)):big(c,s_,230,235,t,a_,b_2,YE)
        n=int(round(212*u));put(c,'%d MILES'%n,118,W/2,430,t,11.18,14.36,WH);big(c,'212 MILES',190,225,t,14.40,16.02,YE);big(c,'TO GO',150,205,t,16.06,17.72,WH);big(c,'10 MILES',210,360,t,16.24,17.72,YE);return f,c
    if t<45.34:
        v=MG(t);f=base(v,1);c=ctx(f);P=LPa;u=S(t,44.0,45.2);line(c,[v(*q_) for q_ in cutline(P,u)],YE,18) if u>0 else 0;x,y=v(*BG);car(c,*v(*cutline(P,u)[-1]),1,t)
        big(c,'FOR MONTHS',150,205,t,42.2,43.4,WH);big(c,'ONE OPTION:',140,205,t,43.44,45.36,WH);big(c,'GO AROUND',170,350,t,44.34,45.36,YE);return f,c
    if t<51.17:
        v=MH(t);f=base(v,1);c=ctx(f);q=1-S(t,47.96,48.5);a,b=v(*px(-111.63285,36.81805)),v(*px(-111.63035,36.81695));k=S(t,46.4,46.8)
        if k>0 and q>0:
            line(c,[a,(mix(a[0],b[0],k),mix(a[1],b[1],k))],YE,17,q)
            for z,y_ in((a,1),(b,k>.98)):y_ and line(c,[(z[0]-16,z[1]-38),(z[0]+16,z[1]+38)],YE,14,q)
        u=S(t,48.3,49.95);line(c,[v(*q_) for q_ in cutline(LP_,u)],YE,20) if u>0 else 0;p=v(*BG)
        if u>0:car(c,*v(*cutline(LP_,u)[-1]),1-S(t,49.95,50.1),t);dot(c,*p,S(t,48.5,48.9),WH,20)
        big(c,'THE OTHER SIDE',128,205,t,45.5,47.94,WH);big(c,'800 FEET',210,350,t,46.60,47.94,YE);big(c,'HOW LONG',150,205,t,48.16,49.94,WH);big(c,'IS THE WAY AROUND?',104,335,t,48.72,49.94,WH);big(c,'800 MILES',230,245,t,49.98,51.18,YE);return f,c
    v=MJ(t);f=base(v);c=ctx(f);u=S(t,55.0,56.3);road(c,v,u if t>54.9 else 0);x,y=v(*BG);a,b=v(*SV),v(*NV_);pin(c,x,y,t,54.55,57.05,RD,1.0);big(c,'NEAREST PLACE',130,205,t,54.72,57.02,WH);big(c,'TO CROSS',180,350,t,55.52,57.02,YE)
    z=S(t,57.0,57.4);z>0 and line(c,[a,b],WH,12,z);dot(c,*a,pop(t,55.6),WH,20);dot(c,*b,pop(t,55.8),WH,20);big(c,'10 MILES',190,225,t,57.16,58.28,WH);big(c,'5 HOURS',240,245,t,58.30,61,YE);return f,c
P_={n:pic4(n) for n in('dusk','short','ferry','half','sunk','stopp','arch','twin')}
class Clip:
    def __init__(s,d,n):s.ok=os.path.isdir(d);s.d=d;s.n=len(os.listdir(d))-1 if s.ok else 0;s.c={};s.i=n
    def __call__(s,x):
        if not s.ok:return P_[s.i]
        i=int(round(clip(x,0,s.n)))
        if i not in s.c:
            if len(s.c)>3:s.c.clear()
            s.c[i]=cv2.cvtColor(cv2.imread('%s/%03d.jpg'%(s.d,i)),cv2.COLOR_BGR2BGRA)
        return s.c[i]
def view(im,cx,cy,z,dx=0,dy=0):q=im.shape[1]/1024;v=PV(im,q*cx,q*cy,z/q,dx,dy);f=v.base();return f,ctx(f),v
KC=Clip('kl/dusk','dusk')
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.02,.04,.08,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()




_lt=(255*(np.arange(256)/255)**.72).clip(0,255).astype(np.uint8)
def _lift(i):o=cv2.LUT(i,_lt);o[...,3]=255;return o
for n in('p28','p29','pnow','pfer'):P_[n]=cv2.cvtColor(cv2.imread(n+'.png'),cv2.COLOR_BGR2BGRA)
PB={}
def photo(n,t,a,b,s_,cx=.5,cy=.5,z0=1.0,z1=1.14,rot=-1.4):
    im=P_[n];h,w=im.shape[:2]
    if n not in PB:
        q=cv2.resize(im[:,int(w/2-h*W/H/2):int(w/2+h*W/H/2)],(W//4,H//4),interpolation=cv2.INTER_AREA);q=cv2.resize(cv2.GaussianBlur(q,(0,0),14),(W,H));PB[n]=cv2.convertScaleAbs(q,alpha=.42);PB[n][...,3]=255
    f=PB[n].copy();u=R(t,a,b);e=1-(1-R(t,a,a+.45))**3;z=mix(z0,z1,u);cw,ch=1000,820;k=max(cw/w,ch/h)*z;x=clip(w*cx*k-cw/2,0,w*k-cw);y=clip(h*cy*k-ch/2,0,h*k-ch);g=cv2.warpAffine(im,np.float32([[k,0,-x],[0,k,-y]]),(cw,ch),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA);m=22;p=np.full((ch+2*m,cw+2*m,4),(232,240,244,255),np.uint8);p[m:m+ch,m:m+cw]=g;p[...,3]=255
    c=ctx(f);sf=surf(p);KEEP.pop();c.save();c.translate(W/2,mix(1010,890,e));c.rotate(math.radians(mix(rot*3,rot,e)));c.set_source_rgba(0,0,0,.5);c.rectangle(-cw/2-m+8,-ch/2-m+20,cw+2*m,ch+2*m);c.fill();c.set_source_surface(sf,-cw/2-m,-ch/2-m);c.get_source().set_filter(C.FILTER_GOOD);c.paint();c.restore();c._s.flush();topd(c,.25)
    lab(c,s_,46,W/2-0,1400 if 0 else 890+ch/2-52,t,a+.12,b,WH);return f,c
def scene(t):
    if t<1.96:
        u=S(t,0,2.);f,c,v=view(_lift(KC(t*19)),mix(512,560,u),768,mix(1.0,1.05,u));topd(c,.35)
        for x_,y_,a_,e_ in((895,363,.42,2.),(430,1272,.18,.95)):
            x,y=v(x_*1.1484,y_*1.1484);p=pop(t,a_)*(1-R(t,e_-.1,e_));c.set_line_width(9);rgb(c,WH,min(1,max(0,p)));c.arc(x,y,72*max(p,.01),0,7);c.stroke()
        big(c,'2 VILLAGES',170,215,t,-.3,1.0,WH);big(c,'10 MILES APART',150,215,t,1.02,1.98,YE);return f,c
    if t<4.53:return map_(t)
    if t<10.48:return rim3(t)
    if t<17.72:return map_(t)
    if t<22.42:return gap3(t)
    if t<30.52:return fly3(t)
    if t<31.92:v=MN(t);f=base(v);c=ctx(f);big(c,'NAVAJO',200,215,t,30.80,31.94,WH);big(c,'BRIDGE',200,375,t,31.24,31.94,YE);return f,c
    if t<34.96:f,c=photo('pfer',t,31.92,34.96,'REAL PHOTO: LEES FERRY',.50,.62,1.0,1.18);big(c,'BEFORE THE BRIDGE',108,215,t,32.0,33.10,WH);big(c,'THE ONLY WAY:',134,215,t,33.12,34.98,WH);big(c,'A FERRY',190,360,t,34.22,34.98,YE);return f,c
    if t<38.30:f,c=photo('p28',t,34.96,38.30,'REAL PHOTO: JULY 1928',.55,.30,1.0,1.16,1.2);big(c,'1928',250,260,t,35.58,36.94,YE);big(c,'HALF FINISHED',140,250,t,37.02,38.32,WH);return f,c
    if t<39.50:u=S(t,38.2,39.6);f,c,v=view(P_['sunk'],mix(470,540,u),mix(820,880,u),mix(1.06,1.24,u));topd(c,.5);lab(c,'ILLUSTRATION',46,W/2,1248,t,38.32,39.52,WH);big(c,'THE FERRY',160,205,t,38.38,39.52,WH);big(c,'SANK',250,385,t,38.80,39.52,RD);return f,c
    if t<42.10:u=S(t,39.4,42.2);f,c,v=view(P_['stopp'],mix(480,530,u),mix(860,900,u),mix(1.04,1.24,u));topd(c,.5);lab(c,'ILLUSTRATION',46,W/2,1248,t,39.55,42.12,WH);big(c,'NO WAY',210,215,t,40.52,42.12,RD);big(c,'ACROSS',210,385,t,40.94,42.12,WH);return f,c
    if t<51.17:return map_(t)
    if t<52.66:f,c=photo('p29',t,51.17,52.66,'REAL PHOTO: 1929',.5,.42,1.0,1.10);big(c,'1929',210,205,t,51.24,52.68,YE);big(c,'BRIDGE OPENS',132,365,t,51.50,52.68,WH);return f,c
    if t<54.44:f,c=photo('pnow',t,52.66,54.44,'THE SAME BRIDGE, IN COLOR',.52,.40,1.0,1.12,1.2);big(c,'ALMOST',150,215,t,52.78,54.46,WH);big(c,'100 YEARS LATER',124,350,t,53.10,54.46,YE);return f,c
    return map_(t)
##SUBS##
CUT=[1.96,4.53,10.48,17.72,22.42,30.52,31.92,34.96,38.30,39.50,42.10,45.34,51.17,52.66,54.44]
