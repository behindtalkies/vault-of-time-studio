import os
SP={};SZ={}
def spr(c,s,w0,h0,x,y,w,al=1,flip=False,rot=0,anchor='b'):
    k=w/w0;c.save();c.translate(x,y);c.rotate(rot);c.scale(-k if flip else k,k);c.set_source_surface(s,-w0/2,-h0 if anchor=='b' else -h0/2);c.get_source().set_filter(C.FILTER_GOOD);c.paint_with_alpha(al);c.restore()
GE=json.load(open('geo10.json'));MP=2.2
class MapL:
    def __init__(s,n,mpp):
        a=cv2.cvtColor(cv2.imread(n),cv2.COLOR_BGR2BGRA);s.L=[a];s.m=mpp;s.n=a.shape[0]
        for _ in range(3):s.L.append(cv2.resize(s.L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    def draw(s,v):
        k=v.k*s.m;i=int(clip(math.floor(math.log2(max(1,1/k))),0,3));q=s.L[i];p=s.n/q.shape[0];x,y=v(-s.n/2*s.m,-s.n/2*s.m)
        o=cv2.warpAffine(q,np.float32([[k*p,0,x],[0,k*p,y]]),(W,H),flags=cv2.INTER_CUBIC if k>1.1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);o[...,3]=255;return o
class MV:                                        # map view in miles from Point Nemo, d = miles across the screen
    def __init__(s,x,y,d):s.x,s.y,s.k=x,y,W/d
    def __call__(s,x,y):return (x-s.x)*s.k+W/2,(y-s.y)*s.k+CY
def KM(*a):
    def f(t):
        if t<=a[0][0]:return MV(*a[0][1:])
        for p,q in zip(a,a[1:]):
            if p[0]<=t<=q[0]:
                r=R(t,p[0],q[0]);u=.25*r+.75*E(r);return MV(mix(p[1],q[1],u),mix(p[2],q[2],u),math.exp(mix(math.log(p[3]),math.log(q[3]),u)))
        return MV(*a[-1][1:])
    return f
LN=MapL('L_nemo.png',MP)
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



BLU=(90,190,255)
ISS=cv2.imread('iss_cut.png',-1);ih,iw=ISS.shape[:2];ISM=cv2.resize(ISS,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);ISB=surf(ISS);ISs=surf(ISM)
def iss(c,x,y,w,al=1,rot=0):spr(c,*((ISB,iw,ih) if w>700 else (ISs,ISM.shape[1],ISM.shape[0])),x,y,w,al,rot=rot,anchor='m')
_u=cv2.imread('usa.png',-1);USA=surf(_u);uw,uh=_u.shape[1],_u.shape[0];UB=GE['usa']
def disc(c,x,y,r,p,im,cx,cy,z,col=WH):           # round picture badge with a white ring
    if p<=.02:return
    r*=p;c.save();c.set_source_rgba(0,0,0,.45);c.arc(x,y+6,r+9,0,7);c.fill();c.arc(x,y,r+6,0,7);rgb(c,col,1);c.fill();c.arc(x,y,r,0,7);c.clip();k=z*r/100;c.translate(x,y);c.scale(k,k);c.set_source_surface(im,-cx,-cy);c.paint();c.restore()
def circ(c,x,y,r,u,t,al=1,col=YE,fill_=.10):
    if u<=0:return
    c.arc(x,y,r*u,0,7);rgb(c,col,fill_*al);c.fill();c.set_dash([26,20],-t*40);c.arc(x,y,r*u,0,7);c.set_line_width(17);c.set_source_rgba(.03,.07,.13,.6*al);c.stroke_preserve();c.set_line_width(10);rgb(c,col,al);c.stroke();c.set_dash([])
RM=1670
P_={}
M1=KM((3.0,0,0,1500),(5.6,200,40,6100),(8.4,0,20,4700),(11.65,0,-40,4500))
M2=KM((13.1,150,-60,4500),(15.2,200,0,4400),(17.4,0,60,4400),(17.9,0,60,4400),(18.8,-820,20,4000),(20.9,-820,20,3850))
M3=KM((32.1,150,0,5200),(37.5,60,0,4100));M4=KM((50.8,0,-60,5200),(53.6,0,0,3300))
rng=np.random.default_rng(11);DT=[]
while len(DT)<290:
    x,y=rng.normal(-150,760),rng.normal(120,420)
    if (x/1750)**2+(y/950)**2<1:DT.append((x,y,32.2+3.0*len(DT)/290+rng.uniform(0,.25)))
def far(c,v,k,t,a,s_,side,tm_):                    # one straight line from the point to the nearest land
    x0,y0=v(0,0);x1,y1=v(*GE[k]);u=S(t,a,a+.55)
    if u>0:line(c,[(x0,y0),(mix(x0,x1,u),mix(y0,y1,u))],YE,13);p=pop(t,a+.5,.22);disc(c,x1,y1,30,p,ISD,512,700,.32)
def map_(t):
    if t<11.7:
        v=M1(t);f=LN.draw(v);c=ctx(f);x,y=v(0,0);u=S(t,6.7,8.0);circ(c,x,y,RM*v.k,u,t)
        far(c,v,'ducie',t,8.9,0,0,0);pin(c,x,y,t,3.45,99,RD,1.15)
        for s_,X_,Y_,a_ in(('SOUTH AMERICA',3300,500,4.95),('← NEW ZEALAND',-3100,520,5.05),('ANTARCTICA',60,3500,5.15)):lab(c,s_,46,*v(X_,Y_),t,a_,7.6,WH)
        big(c,'POINT NEMO',178,215,t,3.62,5.6,YE);big(c,'SOUTH PACIFIC',150,360,t,4.86,5.6,WH);big(c,'FARTHEST FROM',138,205,t,7.05,8.55,WH);big(c,'ANY LAND',190,350,t,7.86,8.55,YE)
        n=int(round(mix(1500,1670,E(R(t,8.95,9.4))))/10)*10;(big if t>9.4 else lambda c,s_,q,y,t,a,b,col:put(c,s_,150,W/2,y,t,a,b,col))(c,'{:,} MILES'.format(n),150,220,t,8.95,11.68,YE);big(c,'TO AN ISLAND',120,355,t,11.0,11.68,WH);return f,c
    if t<20.8:
        v=M2(t);f=LN.draw(v);c=ctx(f);x,y=v(0,0);g=S(t,17.5,18.1);dim(c,.45*g);circ(c,x,y,RM*v.k,1,t,1)
        for k,a in(('ducie',0),('motu',13.55),('maher',15.62)):
            x1,y1=v(*GE[k]);u=S(t,a,a+.5);w=1-g
            if u>0 and w>.02:line(c,[(x,y),(mix(x,x1,u),mix(y,y1,u))],YE,13,w);disc(c,x1,y1,30,pop(t,a+.45,.22)*w,ISD,512,700,.32)
        for k_,o_,t_ in(('motu',150,14.43),('maher',130,16.29)):a_,b_=v(GE[k_][0]*.55,GE[k_][1]*.55);lab(c,'SAME',70,a_+o_,b_,t,t_,17.45,WH)
        big(c,'NORTHEAST:',150,205,t,13.55,15.44,WH);big(c,'SAME DISTANCE',140,350,t,14.40,15.44,YE);big(c,'SOUTH:',170,205,t,15.62,17.42,WH);big(c,'SAME AGAIN',160,350,t,16.28,17.42,YE)
        if g>0:
            q=1-(1-S(t,17.55,18.2));dx=(1-q)*-2600;x0,y0=v(UB[0]+dx,UB[1]);x1,_=v(UB[2]+dx,0);k=(x1-x0)/uw;c.save();c.translate(x0,y0);c.scale(k,k);c.set_source_surface(USA,0,0);c.get_source().set_filter(C.FILTER_GOOD);c.paint();c.restore();mv=lambda a,b:v(a+dx,b);edge(c,mv,[r for r in GE['states'] if len(r)>120],WH,2.2,.55*q,False)
            xd,yd=v(*GE['denver']);u=S(t,19.1,19.95);line(c,[(x,y),(mix(x,xd,u),mix(y,yd,u))],YE,14) if u>0 else 0;stop_(c,xd,yd,pop(t,20.0,.24))
            lab(c,'NEW YORK',62,x+20,y-215,t,18.32,20.82,WH);lab(c,'DENVER',70,xd-30,yd+78,t,20.02,20.82,WH)
        pin(c,x,y,t,0,99,RD,1.15);big(c,'LIKE NEW YORK',140,205,t,18.0,20.82,WH);big(c,'TO DENVER',170,350,t,20.02,20.82,YE);return f,c
    if t<40:
        v=M3(t);f=LN.draw(v);c=ctx(f);dim(c,.30);x,y=v(0,0);n=0
        for a_,b_,s0 in DT:
            u=R(t,s0-.32,s0)
            if u<=0:continue
            X,Y=v(a_,b_)
            if u<1:
                h=(1-u*u)*430;c.set_line_width(5);g=C.LinearGradient(X+h*.35,Y-h-110,X,Y-h);g.add_color_stop_rgba(0,1,.5,.1,0);g.add_color_stop_rgba(1,1,.85,.45,1);c.set_source(g);c.move_to(X+(h+110)*.35,Y-h-110);c.line_to(X+h*.35,Y-h);c.stroke();continue
            n+=1;q=R(t,s0,s0+.5)
            if q<1:c.set_line_width(3);c.set_source_rgba(1,1,1,.8*(1-q));c.arc(X,Y,6+26*q,0,7);c.stroke()
            c.set_source_rgba(.03,.06,.12,.7);c.arc(X,Y,8.5,0,7);c.fill();c.set_source_rgb(1,mix(1,.62,q),mix(.9,.16,q));c.arc(X,Y,6,0,7);c.fill()
        pin(c,x,y,t,0,99,RD,1.0);big(c,'SINCE THE 1970s',130,215,t,32.46,33.62,WH);big(c,'ALMOST 300',180,215,t,33.66,37.5,YE);big(c,'OLD SPACECRAFT',128,360,t,34.54,37.5,WH);return f,c
    v=M4(t);f=LN.draw(v);c=ctx(f);dim(c,.30);x,y=v(0,0);u=S(t,51.2,51.9);r=700*v.k*(1+.03*math.sin(t*5))
    c.save();c.translate(x,y);c.scale(1.35,.8);circ(c,0,0,r,u,t,1,YE,.20);c.restore()
    P=[(mix(-1650,60,q),-1500+1500*q**2.3) for q in np.linspace(0,1,50)];e=E(R(t,50.8,52.7));dash(c,v,P,e,WH,11,t);X,Y=v(*cutline(P,e)[-1]);iss(c,X,Y-20,mix(560,200,e),1-R(t,52.6,52.8),mix(-.2,.5,e))
    q=R(t,52.7,53.4)
    if 0<q<1:c.set_line_width(8);c.set_source_rgba(1,1,1,1-q);c.arc(*v(60,0),20+150*q,0,7);c.stroke()
    big(c,'SOMEWHERE',160,205,t,50.88,53.62,WH);big(c,'IN HERE',190,360,t,51.42,53.62,YE);return f,c
def stop_(c,x,y,p):
    if p<=0:return
    c.set_source_rgba(.03,.07,.13,.8);c.arc(x,y,27*p,0,7);c.fill();c.set_source_rgb(1,1,1);c.arc(x,y,21*p,0,7);c.fill();c.set_source_rgb(1,.2,.17);c.arc(x,y,12*p,0,7);c.fill()
for n in('raft','sky','sky2','fire','sink','capsule','floor','burn','splash','deep','issp','isle'):P_[n]=pic4(n)
P_['floor'][...,:3]=(P_['floor'][...,:3]*np.float32([1.28,1.08,.86])).clip(0,255).astype(np.uint8)
ISD=surf(P_['isle']);RFT=surf(P_['raft'])
# side view, true scale: 260 miles up against 1,670 miles sideways
_s=np.zeros((H,W,4),np.uint8);_y=np.arange(H).astype(np.float32);SEA=1185
for q,cc in enumerate(((58,30,8),(150,92,30),(255,205,120))):
    a_=[np.clip(1-(SEA-_y)/k,0,1)**2.2 for k in(900,420,120)][q][:,None,None];_s[...,:3]=np.clip(_s[...,:3]+a_*np.float32(cc)*(.55 if q==2 else 1),0,255)
_d=np.clip((_y-SEA)/700,0,1)[:,None,None];_o=np.float32([120,72,22])*(1-_d)+np.float32([34,16,5])*_d;_s[SEA:,:,:3]=np.repeat(_o,W,1)[SEA:];_s[...,3]=255
_r=np.random.default_rng(2)
for _ in range(260):
    X,Y=int(_r.uniform(0,W)),int(_r.uniform(0,700));b_=int(_r.uniform(90,240)*(1-Y/900));cv2.circle(_s,(X,Y),int(_r.integers(1,3)),(b_,b_,b_,255),-1,cv2.LINE_AA)
_n=np.zeros((H,W,4),np.uint8);_n[...,3]=255
_yy=np.clip((np.arange(H)-1420)/500,0,1)[:,None,None];_n[...,:3]=(np.float32([14,8,4])+_yy**.8*np.float32([190,110,40])).astype(np.uint8)
for _ in range(330):
    X,Y=int(_r.uniform(0,W)),int(_r.uniform(0,1500));b_=int(_r.uniform(80,235)*(1-Y/2100));cv2.circle(_n,(X,Y),int(_r.integers(1,3)),(b_,b_,b_,255),-1,cv2.LINE_AA)
def side(t):
    f=_s.copy();c=ctx(f);z=E(R(t,25.25,25.95));s=math.exp(mix(math.log(2.62),math.log(.45),z));s*=1-.05*R(t,25.9,27.4);x0=mix(540,200,z)+14*R(t,25.9,27.4);y0=SEA
    for k in range(9):
        c.set_line_width(3);c.set_source_rgba(.7,.88,1,.22-.02*k);yy=SEA+18+k*k*7
        c.move_to(0,yy)
        for q in range(0,W+30,30):c.line_to(q,yy+4*math.sin(q*.013+t*1.6+k*1.7))
        c.stroke()
    h=260*s;u=S(t,22.0,22.75)
    if z>0:
        x1=x0+1670*s;w=S(t,25.5,26.1);line(c,[(x0,y0),(mix(x0,x1,w),y0)],WH,15);disc(c,x1,y0,58,pop(t,26.0,.22),ISD,512,700,.30);pu=((t-26.05)*1.1)%1;w>=1 and glow(c,mix(x0,x1,pu),y0,34,.8*math.sin(math.pi*pu));lab(c,'1,670 MILES',118,mix(x0,x1,.60),y0-105,t,25.95,27.32,WH);lab(c,'260 MILES',118,x0+60,y0-h-225,t,25.8,27.32,YE)
    line(c,[(x0,y0-14),(x0,y0-14-(h-14)*u)],YE,17)
    disc(c,x0,y0,mix(74,58,z),1,RFT,512,850,.62);iss(c,x0+mix(math.sin((t-23)*.6)*26,0,z),y0-h-mix(70,62,z),mix(430,230,z),R(t,21.55,21.7),.05*math.sin(t)+.10*R(t,25.6,27.4))
    lab(c,'260 MILES',120,x0+255,y0-h*.5,t,23.1,25.25,YE);big(c,'PEOPLE UP HERE',128,205,t,21.72,25.25,WH);big(c,'6X CLOSER',190,225,t,25.82,27.32,YE);return f,c
def field(t):
    u=S(t,45.7,47.8);f=np.zeros((H,W,4),np.uint8);f[...]=(30,74,34,255);c=ctx(f);L=990*mix(.985,1.0,u);k=L/360;x0=W/2-L/2;hh=160*k;yc=905;y0=yc-hh/2
    for q in range(-1,14):c.set_source_rgba(1,1,1,.045 if q%2 else 0);c.rectangle(0,q*150,W,150);c.fill()
    for q in range(12):c.set_source_rgb(*((.16,.50,.20) if q%2 else (.19,.56,.23)));c.rectangle(x0+q*30*k,y0,30*k+1,hh);c.fill()
    for q in(0,11):c.set_source_rgb(.10,.27,.55);c.rectangle(x0+q*30*k,y0,30*k,hh);c.fill()
    c.set_source_rgba(1,1,1,.92);c.set_line_width(9);c.rectangle(x0,y0,L,hh);c.stroke()
    for q in range(1,12):c.set_line_width(4 if 1<q<11 else 6);c.move_to(x0+q*30*k,y0);c.line_to(x0+q*30*k,y0+hh);c.stroke()
    for q in range(31,330):
        for e in(y0+4,y0+hh*.40,y0+hh*.60,y0+hh-14):
            if (q-30)%3==0:c.set_line_width(2);c.move_to(x0+q*k,e);c.line_to(x0+q*k,e+10);c.stroke()
    q=pop(t,45.98,.42);w=357*k;yy=mix(-700,yc,min(1,q))+ (q-1)*300*(q>1)
    if q>0:
        iss_sh(c,W/2+26,yy+44,w);iss(c,W/2,yy,w)
    a=S(t,46.5,46.95);y1=yc+330
    if a>0:
        line(c,[(W/2-w/2*a,y1),(W/2+w/2*a,y1)],YE,13)
        for e in(-1,1):line(c,[(W/2+e*w/2*a,y1-34),(W/2+e*w/2*a,y1+34)],YE,13)
    big(c,'AS LONG AS A',150,205,t,45.98,47.8,WH);big(c,'FOOTBALL FIELD',150,350,t,46.80,47.8,YE);return f,c
_z=np.zeros_like(ISM);_z[...,3]=(cv2.GaussianBlur(ISM[...,3],(0,0),7)*.55).astype(np.uint8);ISH=surf(_z)
_k=np.zeros_like(ISM);_k[...,:3]=(26,13,6);_k[...,3]=ISM[...,3];ISK=surf(_k)
def iss_sh(c,x,y,w):spr(c,ISH,ISM.shape[1],ISM.shape[0],x,y,w,anchor='m')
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
KC=Clip('kl/raft','raft')
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.02,.04,.08,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()




def glow(c,x,y,r,al):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,1,1,.95,al);g.add_color_stop_rgba(.18,1,.9,.6,.8*al);g.add_color_stop_rgba(1,1,.5,.1,0);c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def scene(t):
    if t<2.14:u=S(t,0,2.2);f,c,v=view(KC(t*30),512,mix(850,800,u),mix(1.10,1.04,u));topd(c,.45);big(c,'NEAREST PEOPLE?',124,215,t,-.3,2.16,WH);return f,c
    if t<3.24:u=1-(1-R(t,2.1,3.4))**2;f,c,v=view(P_['issp'],512,mix(1000,1050,u),mix(1.25,.86,u));topd(c,.3);big(c,'NEAREST PEOPLE?',124,215,t,2.0,3.26,WH);big(c,'MAYBE IN SPACE',134,350,t,2.24,3.26,YE);return f,c
    if t<11.68:return map_(t)
    if t<13.3:u=S(t,11.6,13.4);f,c,v=view(P_['isle'],512,mix(860,760,u),mix(1.0,1.30,u));topd(c,.45);big(c,'POPULATION:',140,205,t,11.70,13.32,WH);big(c,'ZERO',230,360,t,12.06,13.32,YE);return f,c
    if t<20.75:return map_(t)
    if t<21.6:
        u=S(t,20.6,21.8);f,c,v=view(P_['sky'],512,mix(1000,700,u),mix(1.22,1.04,u));topd(c,.2);a,b=v(mix(200,820,R(t,20.8,21.7)),mix(560,470,R(t,20.8,21.7)));glow(c,a,b,34,.9);c.set_source_rgb(1,1,1);c.arc(a,b,9,0,7);c.fill();big(c,'LOOK UP',220,250,t,20.94,21.62,YE);return f,c
    if t<27.28:return side(t)
    if t<29.28:
        u=S(t,27.2,29.4);f,c,v=view(P_['sky2'],mix(560,470,u),mix(700,860,u),mix(1.30,1.14,u));topd(c,.2);q=R(t,27.45,29.0);e=q**1.35
        if q>0:
            pt=lambda e:v(mix(880,430,e),mix(330,1040,e**1.25))
            a,b=pt(e);P=[pt(max(0,e-d)) for d in np.linspace(.42,0,16)]
            for i in range(15):c.set_line_width(2+13*i/15);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(1,.45+.45*i/15,.1+.5*i/15,.75*i/15*(1-R(q,.90,.99)));c.move_to(*P[i]);c.line_to(*P[i+1]);c.stroke()
            glow(c,a,b,mix(60,95,math.sin(math.pi*q)),1-R(q,.93,1))
        big(c,'SPACE COMES',150,205,t,27.44,29.3,WH);big(c,'DOWN HERE',170,350,t,27.95,29.3,YE);return f,c
    if t<32.12:u=S(t,29.2,32.2);f,c,v=view(P_['fire'],mix(420,560,u),mix(700,860,u),mix(1.32,1.06,u));topd(c,.35);big(c,'SPACESHIP',190,215,t,29.50,32.14,WH);big(c,'GRAVEYARD',190,370,t,30.62,32.14,YE);return f,c
    if t<37.47:return map_(t)
    if t<40.6:
        u=S(t,37.4,40.7);f,c,v=view(P_['sink'],mix(470,420,u),mix(720,900,u),mix(1.12,1.0,u));topd(c,.45);dim(c,.18*u);d=2.5*E(R(t,38.5,39.7));x,y0,y1=120,520,1240
        a=R(t,38.4,38.6)
        if a>0:
            line(c,[(x,y0),(x,y1)],WH,14,.95*a)
            for k in range(6):yy=mix(y0,y1,k/5);line(c,[(x,yy),(x+(52 if k%2==0 else 30),yy)],WH,12,.95*a);k in(2,4) and lab(c,'%d MI'%(k//2),54,x+150,yy,t,38.6,40.62,WH)
            yy=mix(y0,y1,d/2.5);c.move_to(x+14,yy);c.line_to(x+104,yy-52);c.line_to(x+104,yy+52);c.close_path();rgb(c,YE,a);c.fill()
        (big if d>=2.49 else lambda c,s_,q,y,t,a,b,col:put(c,s_,q,W/2,y,t,a,b,col))(c,'%.1f MILES'%d,170,215,t,38.60,40.62,YE);big(c,'DEEP',170,365,t,40.02,40.62,WH);return f,c
    if t<41.92:u=S(t,40.5,42);f,c,v=view(P_['splash'],512,mix(820,760,u),mix(1.04,1.22,u));topd(c,.5);big(c,'NOBODY',200,215,t,40.70,41.94,WH);big(c,'TO HIT',200,370,t,41.28,41.94,YE);return f,c
    if t<44.2:u=S(t,41.8,44.3);f=_n.copy();c=ctx(f);g=C.RadialGradient(860,560,0,860,560,900);g=C.RadialGradient(W/2,890,0,W/2,890,880);g.add_color_stop_rgba(0,.62,.82,1,.95);g.add_color_stop_rgba(.45,.25,.52,.95,.62);g.add_color_stop_rgba(1,.1,.3,.8,0);c.set_source(g);c.paint();w_=mix(820,1010,u);spr(c,ISK,ISM.shape[1],ISM.shape[0],W/2,890,w_,rot=mix(-.20,-.06,u),anchor='m');topd(c,.25);big(c,'NEXT:',170,205,t,42.0,44.22,WH);big(c,'THE BIGGEST ONE',124,345,t,42.54,44.22,YE);return f,c
    if t<45.82:u=S(t,44.1,45.9);f,c,v=view(P_['issp'],mix(540,470,u),mix(945,960,u),mix(2.1,1.9,u));topd(c,.5);big(c,'THE SPACE',170,205,t,44.42,45.84,WH);big(c,'STATION',210,360,t,44.80,45.84,YE);return f,c
    if t<47.72:return field(t)
    if t<49.46:u=S(t,47.6,49.5);f,c,v=view(P_['capsule'],512,mix(850,820,u),mix(1.04,1.12,u));topd(c,.45);big(c,'LAST CREW',180,205,t,47.80,49.48,WH);big(c,'COMES HOME',170,350,t,48.40,49.48,YE);return f,c
    if t<50.82:u=S(t,49.4,50.9);f,c,v=view(P_['burn'],mix(560,500,u),mix(640,760,u),mix(1.0,1.12,u));topd(c,.45);big(c,'THEN NASA',170,205,t,49.48,50.84,WH);big(c,'BRINGS IT DOWN',130,345,t,50.22,50.84,YE);return f,c
    if t<53.54:return map_(t)
    if t<54.88:u=S(t,53.4,55);f,c,v=view(P_['deep'],512,mix(700,820,u),mix(1.10,1.30,u));dim(c,.25*u);big(c,'INTO',170,205,t,54.14,54.9,WH);big(c,'THE DARK',200,355,t,54.38,54.9,YE);return f,c
    if t<56.72:u=S(t,54.8,56.8);f,c,v=view(P_['floor'],mix(470,540,u),mix(860,820,u),mix(1.24,1.06,u));topd(c,.35);big(c,'WITH ALMOST 300',122,205,t,54.94,56.74,WH);big(c,'OTHERS',210,350,t,55.98,56.74,YE);return f,c
    u=R(t,56.7,58.95);f,c,v=view(KC(mix(30,70,1-(1-u)**1.4)),512,800,mix(1.06,1.0,u));topd(c,.45);big(c,'THE LONELIEST',142,205,t,57.0,60,WH);big(c,'PLACE ON EARTH',134,345,t,57.66,60,YE);return f,c
##SUBS##
CUT=[2.14,3.24,11.68,13.30,20.75,21.60,27.28,29.28,32.12,37.47,40.60,41.92,44.20,45.82,47.72,49.46,50.82,53.54,54.88,56.72]
