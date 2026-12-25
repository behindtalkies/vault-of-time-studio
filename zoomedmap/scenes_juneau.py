import os
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
px=lambda lo,la:((lo+134.5)*100.,(mer(58.35)-mer(la))*100)
GEO=json.load(open('geo2.json'));RA=[[px(p[0]-360,p[1]) for p in r] for r in GEO['rA']]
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
LW=Layer('L_wide',(-179,-100,75,35),1);LH=Layer('L_hi',(-135.8,-133.2,59.6,57.9),300)
LSEA=Layer('L_hi',(-135.8,-133.2,59.6,57.9),300);_m=cv2.imread('L_sea.png',0).astype(np.float32)/255*(LSEA.L[0][...,3]/255.);LSEA.L=[np.dstack([_m*255*.95,_m*255*.62,_m*255*.05,_m*255*.62]).clip(0,255).astype(np.uint8)]
LSEA.L[0]=np.minimum(LSEA.L[0],LSEA.L[0][...,3:]) 
for _ in range(4):LSEA.L.append(cv2.resize(LSEA.L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
def base(v,sea=0):
    o=np.full((H,W,4),(120,60,16,255),np.uint8);o=LW.draw(o,v);o=LH.draw(o,v,clip((v.k-1.6)/2.2))
    if sea>0:o=LSEA.draw(o,v,sea)
    o=o.copy() if not o.flags['C_CONTIGUOUS'] else o;o[...,3]=255;return o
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


RU_,US_=(255,84,70),(70,150,255);BLU=(120,190,255);GOLD=YE
Q=lambda *a:[px(*p) for p in a]
JU=px(-134.415,58.302);HA=px(-135.445,59.235);SK=px(-135.31,59.45);KA=px(-135.305,59.213);WIL=px(-150.05,61.75);ANC=px(-149.9,61.22)
NR=Q((-134.415,58.302),(-134.432,58.315),(-134.465,58.334),(-134.500,58.352),(-134.545,58.361),(-134.585,58.366),(-134.615,58.378),(-134.645,58.387),(-134.69,58.384),(-134.735,58.386),(-134.752,58.40),(-134.757,58.43),(-134.775,58.465),(-134.785,58.497),(-134.815,58.522),(-134.845,58.556),(-134.875,58.585),(-134.905,58.612),(-134.93,58.638),(-134.925,58.665))
SR=Q((-134.415,58.302),(-134.392,58.288),(-134.355,58.268),(-134.32,58.253),(-134.297,58.240))
DR=Q((-134.415,58.302),(-134.432,58.300),(-134.470,58.327),(-134.515,58.346),(-134.56,58.340),(-134.605,58.331),(-134.655,58.318),(-134.68,58.300))
DS=Q((-134.432,58.300),(-134.41,58.284),(-134.385,58.268))
LP=Q((-134.585,58.366),(-134.573,58.385),(-134.582,58.405),(-134.612,58.405),(-134.645,58.387))
PR=Q((-134.925,58.665),(-134.928,58.70),(-134.928,58.745),(-134.93,58.785),(-134.95,58.812),(-134.985,58.812),(-135.022,58.785),(-135.035,58.755),(-135.055,58.77),(-135.085,58.80),(-135.12,58.835),(-135.132,58.865),(-135.137,58.90),(-135.150,58.945),(-135.143,58.99),(-135.180,59.035),(-135.200,59.08),(-135.222,59.125),(-135.250,59.165),(-135.278,59.197),(-135.305,59.213))
HW=Q((-135.445,59.235),(-135.50,59.262),(-135.58,59.30),(-135.70,59.345),(-135.85,59.41),(-136.2,59.44),(-136.45,59.70),(-137.0,60.2),(-137.51,60.75))
HWY=HW+Q((-139.0,61.05),(-140.6,61.9),(-141.5,62.7),(-143.0,63.33),(-144.2,62.75),(-145.5,62.11),(-147.3,61.8),(-149.1,61.6),(-149.9,61.22))
FER=Q((-134.62,58.375),(-134.75,58.34),(-134.92,58.42),(-135.02,58.6),(-135.15,58.80),(-135.23,59.0),(-135.36,59.17),(-135.43,59.23))
ICE=Q((-134.56,58.45),(-134.42,58.46),(-134.30,58.42),(-134.22,58.47),(-134.10,58.45),(-134.02,58.53),(-133.93,58.60),(-133.88,58.72),(-133.80,58.86),(-133.88,58.98),(-133.95,59.08),(-134.02,59.20),(-134.22,59.30),(-134.45,59.38),(-134.72,59.42),(-135.02,59.40),(-135.12,59.31),(-134.98,59.22),(-134.83,59.10),(-134.72,58.98),(-134.62,58.88),(-134.66,58.76),(-134.76,58.66),(-134.72,58.56))
def smooth(P,n=2):
    P=np.array(P,float)
    for _ in range(n):a=P;b=np.roll(P,-1,0);P=np.stack([a*.75+b*.25,a*.25+b*.75],1).reshape(-1,2)
    return [tuple(p) for p in P]
from shapely.geometry import Polygon as _Pg
ICE=[tuple(p) for p in _Pg(smooth(ICE)).buffer(-7.6).buffer(1.2).exterior.coords]
def ri(lo0,la0):
    o=[]
    for r in json.load(open('st.json'))['Rhode Island']:
        if len(r)<9:continue
        q=[]
        for x,y in r:la=la0+(y-41.62);dx=(x+71.52)*math.cos(math.radians(y));q.append(px(lo0+dx/math.cos(math.radians(la)),la))
        o.append(q)
    return o
def _fit():
    from shapely import affinity as af
    I=_Pg(ICE);U=[_Pg(p).buffer(0) for p in ri(-134.40,58.95)];A=U[0].union(U[1]) if len(U)==2 else _U(U);best=(0,0,0,0);cx,cy=A.centroid.x,A.centroid.y
    for an in range(-40,41,8):
        R_=af.rotate(A,an,origin=(cx,cy))
        for dx in range(-24,25,4):
            for dy in range(-40,41,5):
                z=af.translate(R_,dx,dy).intersection(I).area/A.area
                if z>best[0]+.004:best=(z,an,dx,dy)
    z,an,dx,dy=best;return z,an,dx,dy,[list(af.translate(af.rotate(u,an,origin=(cx,cy)),dx,dy).exterior.coords) for u in U],(cx+dx,cy+dy)
FIT=_fit();RI=FIT[4]
def _lev(fr):
    from shapely.geometry import box
    I=_Pg(ICE);x0,y0,x1,y1=I.bounds;a,b=y0,y1
    for _ in range(30):
        m=(a+b)/2
        if I.intersection(box(x0,m,x1,y1)).area/I.area>fr:a=m
        else:b=m
    return m
LEV=_lev(1034/1500);ICY=max(p[1] for p in ICE)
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
def star(c,x,y,col,r,p=1,glow=1):
    if p<=0:return
    G=C.RadialGradient(x,y,0,x,y,r*2.4);G.add_color_stop_rgba(0,1,.9,.4,.55*glow);G.add_color_stop_rgba(1,1,.85,.3,0);c.set_source(G);c.arc(x,y,r*2.4,0,7);c.fill()
    c.save();c.translate(x,y);c.scale(p,p);c.move_to(0,-r)
    for i in range(1,10):q=r if i%2==0 else r*.45;an=-math.pi/2+i*math.pi/5;c.line_to(q*math.cos(an),q*math.sin(an))
    c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(14);c.set_source_rgba(.03,.06,.12,.85);c.stroke_preserve();rgb(c,col,1);c.fill();c.restore()
def lab(c,s_,q,x,y,t,a,b,col=WH):w=ImageFont.truetype(XB,q).getlength(s_)/2+34;put(c,s_,q,clip(x,w,W-w),y,t,a,b,col)
def big(c,s_,q,y,t,a,b,col=WH):put(c,s_,q,W/2,y,t,a,b,col)
MA=track([(4.2,-700,-250,3600),(5.6,-8,2,60),(7.6,-14,-22,90),(10.7,-13,-27,94)])
MB=track([(10.6,-13,-27,94),(11.8,-8,2,62),(13.3,-6,3,56)])
MC=track([(13.25,-6,3,56),(14.5,4,-92,168),(19.0,6,-98,160)])
MD=track([(24.4,-60,-30,900),(26.4,-780,-190,2300),(28.4,-800,-200,2180)])
ME=track([(30.5,-800,-200,2250),(31.9,-1430,-600,1300),(33.5,-1440,-620,1180)])
MF=track([(38.5,-1100,-420,2000),(39.9,-500,-120,1500),(40.9,-60,-10,560)])
MG=track([(40.8,-20,-20,150),(42.4,-28,-30,120),(43.6,-40,-90,185),(45.0,-42,-96,180)])
MH=track([(48.1,-60,-110,170),(49.3,-80,-155,86),(51.4,-86,-160,78),(53.3,-86,-162,74)])
MI=track([(53.25,-52,-112,165),(55.6,-46,-100,184)])
MJ=track([(57.95,-46,-84,205),(58.45,-52,-90,225),(59.15,-800,-300,2150),(59.7,-800,-300,2100)])
def map_(t):
    if t<10.65:
        v=MA(t);f=base(v);c=ctx(f);x,y=v(*JU);u=S(t,8.0,9.35)
        for P in(NR,SR,DR,DS,LP):solid(c,v,P,1 if P is LP and u>.55 else u if P is not LP else 0,WH,10)
        pin(c,x,y,t,5.0,8.0,RD,1.15);big(c,'JUNEAU',190,250,t,4.50,6.42,YE);big(c,'ALASKA',96,390,t,5.10,6.42,WH);big(c,'32,000 PEOPLE',118,250,t,6.46,8.05,WH);big(c,'EVERY ROAD',128,215,t,8.24,10.7,WH);big(c,'STOPS',200,360,t,9.44,10.7,RD)
        for P,a in((NR,9.42),(DR,9.56),(SR,9.70)):stop(c,*v(*P[-1]),t,a,10.75)
        return f,c
    if t<13.32:
        v=MB(t);g=S(t,10.75,11.4)*(.8+.2*math.sin(t*5));f=base(v,g);c=ctx(f)
        for P in(NR,SR,DR,DS,LP):solid(c,v,P,1,WH,9)
        x,y=v(*JU);pin(c,x,y,t,10.6,13.4,RD,1.1);big(c,'IN FRONT:',100,195,t,10.72,13.36,WH);big(c,'DEEP OCEAN',152,325,t,11.8,13.36,BLU);return f,c
    if t<18.98:
        v=MC(t);f=base(v);c=ctx(f);u=S(t,13.9,14.8);q=S(t,16.45,17.35);x,y=v(*JU)
        c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,0,W,H);poly(c,v,ICE);c.set_source_rgba(.01,.04,.10,.42*u);c.fill();c.restore()
        poly(c,v,ICE);rgb(c,(60,170,255),.34*u);c.fill();poly(c,v,ICE);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(20);c.set_source_rgba(.03,.10,.22,.6*u);c.stroke_preserve();c.set_line_width(10);rgb(c,(130,225,255),u);c.stroke()
        w=S(t,17.55,18.35)
        if w>0:                                    # Rhode Island's land poured into the ice outline: true area, 1,034 of 1,500
            ly=v(0,mix(ICY,LEV,w))[1];c.save();poly(c,v,ICE);c.clip();c.move_to(0,H);c.line_to(0,ly)
            for i in range(0,W+30,30):c.line_to(i,ly+(16*(1-R(t,18.2,18.9))+4)*math.sin(i*.016+t*9))
            c.line_to(W,H);c.close_path();rgb(c,(255,140,40),.95);c.fill_preserve();c.set_line_width(7);c.set_source_rgba(1,1,1,.9);c.stroke();c.restore();poly(c,v,ICE);c.set_line_width(10);rgb(c,(130,225,255),1);c.stroke()
        if q>0:
            dx=(1-E(q))*150;al=q*(1-S(t,17.6,18.0))
            for P in RI:
                P=[(a+dx,b) for a,b in P];poly(c,v,P);rgb(c,(255,140,40),.94*al);c.fill_preserve();c.set_line_width(6);c.set_source_rgba(1,1,1,al);c.stroke()
            xx,yy=v(FIT[5][0]+dx-5,FIT[5][1]);put(c,'RHODE',60,xx,yy-34,t,17.0,17.9,WH);put(c,'ISLAND',60,xx,yy+34,t,17.0,17.9,WH);xi,yi=v(np.mean([p[0] for p in ICE])-4,LEV+32);put(c,'RHODE',58,xi,yi-32,t,18.05,19.0,WH);put(c,'ISLAND',58,xi,yi+32,t,18.05,19.0,WH)
        pin(c,x,y,t,13.3,19.1,RD,1.1);lab(c,'JUNEAU',56,x+30,y+66,t,14.5,19.0,WH)
        if 14.24<t<17.7:n=int(round(1500*E(R(t,14.24,15.2))/50)*50);big(c,'{:,}'.format(n),220,220,t,14.24,16.45,YE);big(c,'SQ MILES OF ICE',100,372,t,15.2,16.45,WH)
        big(c,'BEHIND IT:',120,240,t,13.34,14.24,WH);big(c,'ALL OF RHODE',0+100,200,t,-1,-1,WH);big(c,'ALL OF THIS LAND',104,230,t,16.6,17.86,WH);big(c,'FITS',210,265,t,17.92,19.0,YE);return f,c
    if t<28.37:
        v=MD(t);f=base(v);c=ctx(f);dim(c,.16);x,y=v(*JU);l=S(t,26.5,27.2);hv=12*math.sin(t*5)*l
        big(c,'FIX NO. 1',150,250,t,24.55,26.5,WH);big(c,'MOVE THE',120,205,t,26.55,28.4,WH);big(c,'CAPITAL',190,350,t,27.6,28.4,YE)
        c.save();c.translate(x,y);c.scale(1,.4);c.set_source_rgba(0,0,0,.4*l);c.arc(0,0,34,0,7);c.fill();c.restore();star(c,x-40*l,y-150*l+hv,YE,64,pop(t,24.45,.3));lab(c,'JUNEAU',64,x+20,y+92,t,24.5,28.4,WH);return f,c
    if t<33.46:
        v=ME(t);f=base(v);c=ctx(f);dim(c,.10);u=S(t,32.0,32.9)
        c.save();c.rectangle(0,0,W,H*u if u<1 else H);c.clip()
        for r in RA:line(c,r,YE,9,1,tr=v)
        c.restore();e=E(R(t,30.6,31.75));x0,y0=v(*JU);x1,y1=v(*WIL);x=mix(x0,x1,e);y=mix(y0,y1,e)-260*math.sin(math.pi*e)
        star(c,x,y,YE,mix(60,78,e)*(1+.25*max(0,1-abs(t-31.80)/.18)));lab(c,'WILLOW',92,x1,y1+118,t,31.8,33.5,WH);xa,ya=v(*ANC)
        if t>31.9:c.set_source_rgb(1,1,1);c.arc(xa,ya,13,0,7);c.fill();lab(c,'ANCHORAGE',50,xa-10,ya+190,t,60,61,WH)
        big(c,'A NEW TOWN',138,240,t,31.3,32.1,WH);big(c,'ON THE ROADS',122,240,t,32.12,33.5,YE);return f,c
    if t<40.88:
        v=MF(t);f=base(v);c=ctx(f);dim(c,.10);e=E(R(t,39.45,40.3));x0,y0=v(*WIL);x1,y1=v(*JU);x=mix(x0,x1,e);y=mix(y0,y1,e)-220*math.sin(math.pi*e);star(c,x,y,YE,72);lab(c,'JUNEAU',70,x1,y1+110,t,39.6,40.9,WH);big(c,'VOTED AGAIN',132,240,t,38.75,39.8,WH);big(c,'NO',330,320,t,39.82,40.9,RD);return f,c
    if t<45.0:
        v=MG(t);f=base(v);c=ctx(f);u=S(t,43.4,44.95)
        for P in(NR,SR,DR,DS,LP):solid(c,v,P,1,WH,9)
        dash(c,v,PR,u,YE,15,t);x,y=v(*JU);pin(c,x,y,t,40.8,45.1,RD,1.1);lab(c,'JUNEAU',56,x+30,y+66,t,40.9,45.0,WH);stop(c,*v(*NR[-1]),t,41.0,43.5)
        big(c,'FIX NO. 2',150,240,t,41.2,42.45,WH);big(c,'A ROAD OUT',146,240,t,42.6,43.66,YE)
        if t>43.68:big(c,str(int(round(mix(20,48,E(R(t,43.68,43.98)))))),240,230,t,43.68,45.1,YE);big(c,'MILES',110,390,t,44.2,45.1,WH)
        return f,c
    if t<53.31:
        v=MH(t);f=base(v);c=ctx(f);solid(c,v,PR,1,YE,14);solid(c,v,HW,S(t,49.7,50.6),WH,13);x,y=v(*KA);xh,yh=v(*HA);w=S(t,50.15,50.6)*(1-S(t,52.0,52.3));z=S(t,52.05,52.7)
        stop(c,x,y,t,49.68,53.4,1.1)
        if w>0:put(c,'?',150,(x+xh)/2+10,(y+yh)/2-90,t,50.2,51.9,RD)
        dash(c,v,[KA,px(-135.36,59.205),px(-135.415,59.222),HA],z,BLU,17,t)
        lab(c,'ROAD ENDS',62,x+80,y+98,t,49.75,53.35,WH);lab(c,'HIGHWAY',64,xh-40,yh-150 if 0 else yh+100,t,50.7,53.35,WH);put(c,'FERRY',66,(x+xh)/2+20,(y+yh)/2-86,t,52.45,53.35,BLU)
        big(c,'THE CATCH',160,250,t,48.5,49.7,YE);big(c,'NEVER REACHED',112,200,t,50.0,51.75,WH);big(c,'THE HIGHWAY',132,330,t,50.88,51.75,RD);big(c,'ANOTHER',120,200,t,52.1,53.35,WH);big(c,'FERRY',200,345,t,52.4,53.35,BLU);return f,c
    if t<55.53:
        v=MI(t);f=base(v);c=ctx(f);er=S(t,54.75,55.2)
        for P in(NR,SR,DR,DS,LP):solid(c,v,P,1,WH,9)
        if er<1:
            P=cutline(PR,1-er);line(c,P,RD if t>54.7 else YE,15,1,True,[26,20],0,tr=v)
        x,y=v(*JU);pin(c,x,y,t,53.2,55.6,RD,1.1);lab(c,'JUNEAU',56,x+30,y+66,t,53.3,55.55,WH);big(c,'2016',250,270,t,53.42,54.7,WH);big(c,'DROPPED',186,265,t,54.85,55.55,RD);return f,c
    v=MJ(t);f=base(v);c=ctx(f);dim(c,.10);x,y=v(*JU);xa,ya=v(*ANC);xh,yh=v(*HA)
    solid(c,v,HWY,S(t,58.4,59.2),YE,mix(15,11,S(t,58.5,59.1)));dash(c,v,FER,S(t,57.98,58.4),BLU,17,t)
    pin(c,x,y,t,57.9,59.8,RD,1.);pin(c,xa,ya,t,58.85,59.8,US_,1.);lab(c,'JUNEAU',60,x+10,y+66,t,57.98,58.5,WH);lab(c,'JUNEAU',60,x+10,y+66,t,58.95,59.8,WH);lab(c,'ROAD STARTS',54,xh+120,yh-70,t,58.12,58.62,YE);lab(c,'ANCHORAGE',60,max(xa,200),ya+66,t,58.9,59.8,WH);big(c,'TO ANCHORAGE?',104,250,t,58.32,59.75,YE);return f,c
# ---------- pictures ----------
P_={n:pic4(n) for n in('street','road','town','deck','vote','model','cliff','key','ferry')}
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
KS_,KF=Clip('kl/street','street'),Clip('kl/ferry','ferry')
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.02,.04,.08,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()
def scene(t):
    if t<2.82:u=R(t,0,2.82);e=1-(1-R(t,0,.8))**3;f,c,v=view(KS_(4+t*24),mix(540,560,u),mix(900,930,u),mix(1.28,1.03,e)+.07*u);g_=cv2.cvtColor(cv2.cvtColor(f[...,:3],cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f[...,:3]=cv2.convertScaleAbs(cv2.addWeighted(f[...,:3],.78,g_,.22,0),alpha=.94,beta=9);topd(c,.45);big(c,'A STATE CAPITAL',104,235,t,-.3,1.62,YE);big(c,'CAR DEALERS',138,240,t,1.64,2.30,WH);big(c,'TRAFFIC',180,250,t,2.30,2.84,WH);return f,c
    if t<4.24:u=E(R(t,2.82,4.3));d=t-3.36;sh=12*math.exp(-d*9) if d>0 else 0;f,c,v=view(P_['road'],mix(560,540,u),mix(1010,820,u),mix(1.42,1.02,u),sh*math.sin(d*80),sh*math.cos(d*70));big(c,'NO ROAD IN',168,255,t,3.34,4.26,RD);big(c,'OR OUT',150,410,t,3.80,4.26,WH);return f,c
    if t<18.98:return map_(t)
    if t<20.86:u=R(t,18.98,20.86);f,c,v=view(P_['town'],mix(400,540,u),mix(1010,860,u),mix(1.26,1.04,u));big(c,'EVERYTHING',130,215,t,19.4,20.4,WH);big(c,'BY PLANE',170,250,t,20.42,20.88,YE);return f,c
    if t<24.47:
        u=S(t,20.86,24.5);f,c,v=view(P_['deck'],512,mix(980,850,u),mix(1.02,1.20,u));topd(c,.45);big(c,'OR BY BOAT',150,245,t,21.0,21.76,YE);big(c,'PEOPLE',170,250,t,21.78,22.42,WH);big(c,'GROCERIES',160,250,t,22.44,23.28,WH);big(c,'EVEN CARS',170,250,t,23.32,24.5,YE);return f,c
    if t<28.37:return map_(t)
    if t<30.59:u=S(t,28.37,30.6);f,c,v=view(P_['vote'],mix(500,540,u),mix(860,940,u),mix(1.04,1.24,u));big(c,'1974',230,265,t,28.52,29.58,WH);big(c,'YES',300,300,t,29.84,30.6,(110,255,140));return f,c
    if t<33.46:return map_(t)
    if t<38.55:
        u=S(t,33.46,38.5);f,c,v=view(P_['model'],mix(560,600,u),mix(860,900,u),mix(1.04,1.34,u));band(c,.35);topd(c,.35);big(c,'THE BILL',180,255,t,33.9,34.54,WH);big(c,'$2.8 BILLION',146,250,t,34.56,36.6,RD);big(c,'$8 BILLION+',156,230,t,36.76,38.56,YE);big(c,"IN TODAY'S MONEY",92,370,t,37.5,38.56,WH);return f,c
    if t<45.0:return map_(t)
    if t<48.18:u=S(t,45.0,48.2);f,c,v=view(P_['cliff'],mix(470,512,u),mix(850,790,u),mix(1.42,1.05,u));band(c,.22);big(c,'$574 MILLION',142,255,t,45.66,48.2,YE);return f,c
    if t<55.53:return map_(t)
    if t<57.98:u=S(t,55.53,58);f,c,v=view(P_['key'],mix(500,512,u),mix(860,800,u),mix(1.26,1.04,u));topd(c,.4);big(c,'BUY A CAR',160,250,t,55.86,57.0,YE);big(c,'IN JUNEAU',160,250,t,57.02,58.0,WH);return f,c
    if t<59.67:return map_(t)
    u=1-(1-R(t,59.67,61.9))**2;f,c,v=view(KF(4+(t-59.67)*26),512,mix(960,800,u),mix(1.30,1.02,u));topd(c,.3);big(c,'YOUR ROAD TRIP',116,215,t,59.76,62,WH);big(c,'STARTS ON A BOAT',98,345,t,60.72,62,YE);return f,c
##SUBS##
CUT=[2.82,4.24,18.98,20.86,24.47,28.37,30.59,33.46,38.55,40.88,45.0,48.18,53.31,55.53,57.98,59.67]
