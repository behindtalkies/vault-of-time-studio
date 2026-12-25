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
LW=Layer('L_wide',(-145,-50,72,-5),1);LH=Layer('L_hi',(-111.2,-109.4,45,43.5),260);LP=Layer('L_pass',(-110.32,-110.02,44.17,43.92),170)
def _m(n):
    L=Layer('L_hi',(-111.2,-109.4,45,43.5),1);m=cv2.imread(n,0);n_,l,st,_=cv2.connectedComponentsWithStats((m>127).astype(np.uint8));i=1+int(np.argmax(st[1:,4]));q=cv2.GaussianBlur((l==i).astype(np.float32),(0,0),3);L.L=[np.dstack([q*255*.95,q*255*.80,q*255*.25,q*255*.60]).clip(0,255).astype(np.uint8)];L.L[0]=np.minimum(L.L[0],np.maximum(L.L[0][...,3:],(q*255).astype(np.uint8)[...,None]))
    for _ in range(4):L.L.append(cv2.resize(L.L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
LK_=_m('L_lake.png')
def base(v,lake=0):
    o=np.full((H,W,4),(120,60,16,255),np.uint8);o=LW.draw(o,v);o=LH.draw(o,v,clip((v.k-2.2)/3.5));o=LP.draw(o,v,clip((v.k-20)/16))
    if lake>0:o=LK_.draw(o,v,lake)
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
def big(c,s_,q,y,t,a,b,col=WH):put(c,s_,q,W/2,y,t,a,b,col)

BLU=(90,190,255);US_=(70,150,255)
G=json.load(open('geo6.json'));Q=lambda P:[px(*p) for p in P]
def _sm(P,n=2):
    P=np.array(P,float)
    for _ in range(n):P=np.vstack([P[:1],np.stack([P[:-1]*.75+P[1:]*.25,P[:-1]*.25+P[1:]*.75],1).reshape(-1,2),P[-1:]])
    return P
GW,GE,DV=_sm(Q(G['W']),1),_sm(Q(G['E']),1),_sm(Q(G['DV']))
NC=_sm(Q([(-110.186,44.082),(-110.182,44.070),(-110.180,44.058),(-110.1755,44.050),(-110.175,44.043)]));PS=px(-110.175,44.043)
AT=_sm(Q([(-89.41,28.93),(-86.5,26.6),(-83.8,24.7),(-81.5,24.1),(-80.0,24.9),(-79.4,27.0),(-78.0,29.5)]));UP=_sm(Q(G['PC'])[::-1]);DN=_sm(Q(G['AC']+G['LK'][:4]));RV=_sm(Q(G['LK'][2:]+G['RV']));ROUTE=np.vstack([UP,DN[1:]])
WY=[Q([(-111.05,45.0),(-104.05,45.0),(-104.05,41.0),(-111.05,41.0)])]
def VV(lo,la,d):x,y=px(lo,la);return x,y,d*100.
def K(*a):return track([(t,*VV(lo,la,d)) for t,lo,la,d in a])
def at(P,u):p=cutline(P,u);return p[-1]
def river(c,v,P,u,w=11,al=1,t=0,glow=True):
    if u<=0 or al<=0:return
    q=cutline(P,u);line(c,q,BLU,w,al,True,None,0,tr=v)
    if glow and u<1:
        x,y=v(*q[-1]);g=C.RadialGradient(x,y,0,x,y,60);g.add_color_stop_rgba(0,.85,.97,1,.95*al);g.add_color_stop_rgba(1,.35,.75,1,0);c.set_source(g);c.arc(x,y,60,0,7);c.fill()
def ridge(c,v,u,w=13,al=1):
    if u<=0 or al<=0:return
    q=cutline(DV,u);line(c,q,(255,255,255),w,al,True,None,0,tr=v)
_f=cv2.imread('fish.0.png').astype(np.float32);_b=np.median(_f[:40].reshape(-1,3),0);_d=np.sqrt(((_f-_b)**2).sum(2));_a=np.clip((_d-46)/50,0,1);_n,_l,_s,_=cv2.connectedComponentsWithStats((_a>.3).astype(np.uint8));_a*=cv2.dilate((_l==1+int(np.argmax(_s[1:,4]))).astype(np.uint8),np.ones((5,5)));_x=np.where(_a.max(0)>.3)[0];_y=np.where(_a.max(1)>.3)[0];_g=_f.copy()
_g[...,0]=np.minimum(_g[...,0],_g[...,1]*1.02);_g[...,2]=np.where((_a<.95)&(_g[...,2]>_g[...,1]*1.35),_g[...,1]*1.2,_g[...,2]);_q=np.dstack([_g,_a*255])[_y[0]-4:_y[-1]+5,_x[0]-4:_x[-1]+5].clip(0,255);_q=cv2.resize(_q,None,fx=700/_q.shape[1],fy=700/_q.shape[1],interpolation=cv2.INTER_AREA)
SZ['trout']=(_q.shape[1]+80,_q.shape[0]+80);SP['trout']=surf(shadowed(_q,40,.6,16,12))
def fish(c,x,y,w,t,flip=False,rot=0,al=1,wig=1):
    if al<=0 or w<4:return
    q=w*.40;c.save();c.translate(x,y)
    for k in range(5):c.set_source_rgba(0,0,0,.10);c.arc(0,8,q+3+k*3,0,7);c.fill()
    g_=C.LinearGradient(0,-q,0,q);g_.add_color_stop_rgb(0,.36,.74,.86);g_.add_color_stop_rgb(1,.03,.20,.34);c.set_source(g_);c.arc(0,0,q,0,7);c.fill();c.save();c.arc(0,0,q,0,7);c.clip()
    for k in range(3):c.move_to(-q*.5+k*q*.5,-q);c.line_to(-q*.2+k*q*.5,-q);c.line_to(-q*.1+k*q*.62,q);c.line_to(-q*.9+k*q*.62,q);c.close_path();c.set_source_rgba(1,1,1,.07);c.fill()
    spr(c,SP['trout'],*SZ['trout'],0,0,q*1.92*(1+.02*math.sin(t*13)),1,flip,.07*math.sin(t*9),'c');c.restore();c.set_line_width(max(5,q*.085));c.set_source_rgb(1,1,1);c.arc(0,0,q,0,7);c.stroke();c.restore()
MA=K((4.2,-103,42,44),(5.5,-107.4,43.3,9.5),(6.5,-108.6,43.6,6.5),(7.7,-110.18,44.053,.13),(9.7,-110.175,44.046,.105))
MB=K((9.55,-110.175,44.046,.105),(10.7,-112.6,43.8,9),(12.0,-117.2,44.6,18.5),(13.4,-116.2,44.4,20))
MC=K((13.3,-116.2,44.4,20),(14.2,-107,43,24),(15.4,-91.4,45,55),(16.6,-90.6,45.5,57))
MD=K((17.9,-106,41.5,38),(19.8,-109.4,41.6,26),(21.4,-110.2,43.4,11),(23.1,-110.2,43.6,9.4))
ME=K((28.6,-110.18,44.06,.22),(29.5,-110.29,44.29,.98),(30.4,-110.36,44.46,.82),(32.0,-110.37,44.50,.86),(33.4,-110.35,44.38,.95),(34.35,-110.36,44.41,.90),(35.1,-110.485,44.695,.16))
MF=K((40.2,-110.36,44.30,1.06),(42.3,-110.33,44.25,.92),(44.0,-110.32,44.27,.90))
MG=K((51.85,-110.19,44.08,.34),(52.9,-110.20,44.22,.52),(54.0,-110.28,44.41,.62))
MH=K((53.85,-110.2,44.1,1.6),(55.2,-108.6,42.2,26),(56.5,-107.8,41.6,31))
def map_(t):
    if t<9.59:
        v=MA(t);f=base(v);c=ctx(f);al=S(t,4.6,5.1)*(1-S(t,6.7,7.1));edge(c,v,WY,YE,9,al);fill(c,v,WY,YE,.10*al)
        ridge(c,v,1,12,.55*S(t,7.4,7.9)*(1-S(t,8.2,8.5)))
        x,y=v(*PS);pin(c,*v(*PS),t,5.2,7.15,RD,1.1);river(c,v,NC,S(t,7.15,8.35),17,1,t);u=S(t,8.42,9.5)*.16
        if t>8.4:river(c,v,_sm(Q(G['PC'][:4])),S(t,8.42,9.3),17);river(c,v,_sm(Q(G['AC'][:4])),S(t,8.42,9.3),17)
        big(c,'WYOMING',178,250,t,4.56,6.38,YE);big(c,'NORTH TWO OCEAN',98,205,t,7.14,8.36,WH);big(c,'CREEK',150,325,t,7.18,8.36,WH);big(c,'SPLITS',170,215,t,8.42,9.6,WH);big(c,'IN TWO',190,375,t,8.9,9.6,YE);return f,c
    if t<13.35:
        v=MB(t);f=base(v);c=ctx(f);u=S(t,9.8,11.9)
        ridge(c,v,1,10,.6*S(t,10.2,10.8));river(c,v,GW,max(.0012,u),13,1,t);x,y=v(*GW[-1]);pin(c,*v(*PS),t,10.3,13.4,RD,.8)
        big(c,'THIS SIDE:',118,195,t,9.76,11.42,WH);big(c,'PACIFIC',180,335,t,10.64,11.42,BLU)
        if t>11.45:big(c,'{:,}'.format(int(round(mix(1000,1353,E(R(t,11.45,11.9)))))),215,225,t,11.45,13.36,YE);big(c,'MILES',110,375,t,12.0,13.36,WH);lab(c,'PACIFIC',70,x-10,y+90,t,11.7,13.36,BLU)
        return f,c
    if t<16.49:
        v=MC(t);f=base(v);c=ctx(f);u=S(t,13.45,15.15);ridge(c,v,1,9,.6);river(c,v,GW,1,11);river(c,v,GE,max(.001,u),13,1,t);dash(c,v,AT,S(t,15.1,15.9),BLU,11,t);x,y=v(*px(-70.8,30.9));pin(c,*v(*PS),t,13.3,16.6,RD,.7)
        big(c,'THAT SIDE:',118,195,t,13.52,15.0,WH);big(c,'ATLANTIC',170,335,t,14.32,15.0,BLU)
        if t>15.03:big(c,'{:,}'.format(int(round(mix(3000,3488,E(R(t,15.03,15.5)))))),215,225,t,15.03,16.5,YE);big(c,'MILES',110,375,t,15.58,16.5,WH);lab(c,'ATLANTIC',62,x,y,t,15.5,16.5,BLU)
        return f,c
    if t<23.04:
        v=MD(t);f=base(v);c=ctx(f);u=S(t,18.2,19.9);z=S(t,20.9,21.6)
        if z>0:
            P=[v(*p) for p in DV];c.set_line_join(C.LINE_JOIN_ROUND)
            for X_,col in((-900,(40,150,255)),(W+900,(255,150,40))):
                c.save();c.move_to(X_,-3000);[c.line_to(*p) for p in [(P[0][0],-3000)]+P+[(P[-1][0],H+3000),(X_,H+3000)]];c.close_path();c.clip()
                for w_ in(620,500,390,290,190,100):c.set_line_width(w_*z);rgb(c,col,.115);c.move_to(P[0][0],-3000);[c.line_to(*p) for p in P+[(P[-1][0],H+3000)]];c.stroke()
                c.restore()
        ridge(c,v,u,mix(15,20,z));xx,yy=v(*px(-110.2,43.9))
        big(c,'CONTINENTAL',128,215,t,18.72,20.86,WH);big(c,'DIVIDE',200,365,t,19.44,20.86,YE)
        if t>20.9:
            q=S(t,21.7,22.5);arrow(c,(330,1130),(110,1130),q,(120,205,255),26);arrow(c,(790,1130),(1000,1130),q,(255,190,90),26);lab(c,'PACIFIC',80,260,980,t,21.3,23.05,WH);lab(c,'SIDE',80,260,1055,t,21.3,23.05,WH);lab(c,'ATLANTIC',80,815,980,t,21.5,23.05,WH);lab(c,'SIDE',80,815,1055,t,21.5,23.05,WH);big(c,'KEEPS THEM APART',96,230,t,21.44,23.05,YE)
        return f,c
    if t<35.04:
        v=ME(t);g=S(t,29.2,29.8)*(.62+.22*math.sin(t*4.5))*(1-.5*S(t,31.9,32.4));f=base(v,g);c=ctx(f);ridge(c,v,1,13,.75*max(1-S(t,29.9,30.3),S(t,31.95,32.5)));river(c,v,DN,1,12,1-S(t,30.0,30.5),t);pin(c,*v(*PS),t,28.4,30.25,RD,.9);lab(c,'THE CREEK',60,v(*PS)[0]-215,v(*PS)[1]-30,t,28.72,29.62,WH);river(c,v,RV,S(t,30.3,31.7),13,1,t)
        if 32.45<t<34.46:x,y=v(*px(-110.40,44.485));fish(c,x,y,400*pop(t,32.45,.3),t)
        big(c,'YELLOWSTONE',130,215,t,28.96,30.2,WH);big(c,'LAKE',190,360,t,29.68,30.2,BLU);big(c,'FLOWS TO THE',112,200,t,30.64,31.86,WH);big(c,'ATLANTIC',176,335,t,31.2,31.86,BLU);big(c,'ITS TROUT:',138,215,t,32.16,33.15,WH);big(c,'WRONG SIDE',152,240,t,33.28,34.42,RD);lab(c,'FROM THE',66,330,1140,t,33.05,34.42,WH);lab(c,'PACIFIC SIDE',74,330,1215,t,33.28,34.42,YE)
        w=S(t,33.1,33.8)
        if 0<w and t<34.44:
            a,b=v(*px(-110.62,44.02)),v(*px(-110.46,44.38));arrow(c,(a[0],min(a[1],1090)),(b[0]-10,b[1]+30),w,YE,24)
        big(c,'HOW?',300,300,t,34.46,35.1,YE);return f,c
    if t<43.95:
        v=MF(t);f=base(v,.25);c=ctx(f);dim(c,.06);ridge(c,v,1,17,S(t,40.4,40.9));u=S(t,41.5,43.35);line(c,cutline(ROUTE,max(u,.01)),YE,15,1,True,[28,20],-t*40,tr=v) if u>0 else None
        x,y=v(*at(ROUTE,u));x2,_=v(*at(ROUTE,min(1,u+.02)));
        if t>41.2:fish(c,x,y,250*pop(t,41.2,.3),t,flip=False)
        big(c,'SCIENTISTS THINK',100,220,t,40.48,41.8,WH);big(c,'A SHORTCUT',146,240,t,41.84,42.92,YE);big(c,'OVER',150,200,t,43.22,43.96,WH);big(c,'THE RIDGE',170,340,t,43.28,43.96,YE);lab(c,'THE DIVIDE',62,*(lambda p:(p[0]-210,p[1]+20))(v(*px(-110.27,44.15))),t,41.0,43.96,WH);return f,c
    if t<53.91:
        v=MG(t);f=base(v,.3);c=ctx(f);ridge(c,v,1,18);river(c,v,DN,1,13);u=S(t,51.92,53.75);x,y=v(*at(DN,u));fish(c,x,y,330,t,flip=u>.45,rot=0);big(c,'DOWN THE',140,205,t,52.2,53.92,WH);big(c,'OTHER SIDE',156,340,t,52.26,53.92,YE);return f,c
    v=MH(t);f=base(v);c=ctx(f);dim(c,.24);river(c,v,GW,1,11,S(t,54.2,54.8));river(c,v,GE,1,11,S(t,54.2,54.8));ridge(c,v,1,mix(14,20,S(t,54.7,55.2)));x,y=v(*PS)
    if t>54.7:
        k=.5+.5*math.sin(t*8);P=[v(*p) for p in DV];c.set_line_width(34);c.set_source_rgba(1,1,1,.16+.14*k);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
    dim(c,.0);fish(c,x+mix(-130,140,S(t,54.1,55.9)),y,mix(330,250,S(t,54,55.5)),t);big(c,'FISH CROSSED',130,240,t,53.93,54.86,YE);big(c,'THE SPINE',160,215,t,54.88,56.45,WH);big(c,'OF A CONTINENT',110,350,t,55.44,56.45,YE);return f,c
# ---------- pictures ----------
P_={n:pic4(n) for n in('fork','ridge','meadow','shadow','trout','falls','ice','swim','flood','end','soggy','joined')}
for n,g_ in(('ridge',.86),('meadow',.70),('fork',.80),('ice',.86),('flood',.88)):P_[n][...,:3]=cv2.LUT(P_[n][...,:3],(255*(np.arange(256)/255)**g_).astype(np.uint8))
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
KF,KE=Clip('kl/fork','fork'),Clip('kl/end','end')
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.02,.04,.08,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()

SP['leaf']=None
if os.path.exists('leaf.0.png'):
    _f=cv2.imread('leaf.0.png').astype(np.float32);_b=np.median(_f[:40].reshape(-1,3),0);_d=np.sqrt(((_f-_b)**2).sum(2));_a=np.clip((_d-70)/60,0,1);_a*=cv2.dilate((_a>.5).astype(np.uint8),np.ones((3,3)));_x=np.where(_a.max(0)>.5)[0];_y=np.where(_a.max(1)>.5)[0];_f[...,0]=np.minimum(_f[...,0],_f[...,1]*.55);_q=np.dstack([_f,_a*255])[_y[0]:_y[-1],_x[0]:_x[-1]].clip(0,255);_k=300/max(_q.shape[:2]);_q=cv2.resize(_q,None,fx=_k,fy=_k,interpolation=cv2.INTER_AREA);SZ['leaf']=(_q.shape[1]+60,_q.shape[0]+60);SP['leaf']=surf(shadowed(_q,30,.75,12,9))
LFP=_sm([(528,215),(500,330),(545,470),(505,610),(530,730),(526,812)])
_LU=(255*(np.arange(256)/255)**.80).astype(np.uint8)
def lift(im):return cv2.LUT(im,_LU) if KF.ok else im
def padb(im):
    h=im.shape[0];n=int(h*.22);b=cv2.GaussianBlur(cv2.copyMakeBorder(im,0,n,0,0,cv2.BORDER_REFLECT_101)[h-60:],(0,0),h/40);g=np.linspace(1,.45,n)[:,None,None];o=np.vstack([im,(b[60:]*g).astype(np.uint8)]);w=np.linspace(0,1,60)[:,None,None];o[h-60:h]=(im[h-60:]*(1-w)+b[:60]*w).astype(np.uint8);o[...,3]=255;return o
def scene(t):
    if t<4.28:
        u=S(t,0,4.28);z=mix(1.34,1.02,1-(1-R(t,0,1.1))**3)+.05*u;f,c,v=view(lift(KF(t*22)),528,mix(560,850,S(t,0,1.5)),z);v0=v;q_=(1176 if KF.ok else 1024)/1024;v=lambda x,y:v0(x*q_,y*q_);topd(c,.35);e=R(t,0,1.5);p=at(LFP,1-(1-e)**1.35);x,y=v(*p);j=S(t,1.55,1.85);w=(190-34*e)*z
        x+=j*13*math.sin(t*7.5);y+=j*4*math.sin(t*11)
        for i in range(2):
            q=(t*.8+i*.5)%1;c.save();c.translate(x,y);c.scale(1,.8);c.set_line_width(4);c.set_source_rgba(1,1,1,.38*(1-q));c.arc(0,0,w*(.45+.55*q),0,7);c.restore();c.stroke()
        if SP['leaf']:spr(c,SP['leaf'],*SZ['leaf'],x,y,w,1,False,.5+1.5*math.sin(t*1.5)+j*.3*math.sin(t*7.5),'c')
        big(c,'DROP A LEAF',140,235,t,-.3,1.40,YE);k=S(t,1.42,1.80);a,b=v(400,930),v(170,1190);arrow(c,a,(max(150,b[0]),b[1]-90),k,BLU,24);a,b=v(650,930),v(880,1190);arrow(c,a,(min(930,b[0]),b[1]-90),k,(255,190,90),24)
        big(c,'WHICH OCEAN?',120,235,t,1.44,4.3,WH);lab(c,'PACIFIC',80,225,v(0,800)[1],t,1.62,4.3,BLU);lab(c,'ATLANTIC',80,850,v(0,800)[1],t,1.80,4.3,(255,200,110));return f,c
    if t<16.49:return map_(t)
    if t<17.98:u=S(t,16.4,18);f,c,v=view(P_['ridge'],512,mix(1000,760,u),mix(1.42,1.06,u));topd(c,.45);big(c,'IMPOSSIBLE?',150,250,t,16.8,18.0,RD);return f,c
    if t<23.04:return map_(t)
    if t<24.7:u=S(t,23.0,24.8);f,c,v=view(P_['meadow'],mix(560,480,u),mix(760,850,u),mix(1.04,1.24,u));topd(c,.4);big(c,'THE RIDGE',138,205,t,23.88,24.72,WH);big(c,'FLATTENS',170,340,t,23.92,24.72,YE);return f,c
    if t<25.9:u=S(t,24.6,26);f,c,v=view(P_['soggy'],mix(540,500,u),mix(980,820,u),mix(1.34,1.06,u));topd(c,.4);big(c,'SOGGY MEADOW',112,240,t,24.74,25.92,WH);return f,c
    if t<27.81:u=R(t,25.9,27.85);f,c,v=view(P_['shadow'],512,mix(800,770,u),mix(1.04,1.24,u));topd(c,.45);dim(c,.12*S(t,27.1,27.5));big(c,'SOMETHING',150,215,t,26.16,27.3,WH);big(c,'GOT ACROSS',146,345,t,26.5,27.3,YE);return f,c
    if t<28.68:u=1-(1-R(t,27.81,28.7))**3;f,c,v=view(P_['trout'],mix(470,520,u),800,mix(1.5,1.08,u));topd(c,.35);big(c,'FISH',330,320,t,27.83,28.7,YE);return f,c
    if t<35.04:return map_(t)
    if t<40.29:
        u=S(t,35.04,37.6);w=S(t,38.4,39.2);f,c,v=view(P_['falls'],mix(512,535,u),mix(760,790,u)+110*w,mix(1.03,1.75,u)+.12*w);topd(c,.5);x0,y0=v(645,612);x1,y1=v(645,948);h=S(t,37.0,37.9)
        if h>0:line(c,[(x0,y0),(x0,mix(y0,y1,h))],YE,12);line(c,[(x0-34,y0),(x0+34,y0)],YE,12);h>.97 and line(c,[(x0-34,y1),(x0+34,y1)],YE,12)
        if t>39.15:
            x,y=v(515,790);k=pop(t,39.2,.22);L_=210*k;c.set_line_cap(C.LINE_CAP_ROUND)
            for w_,cl in((74,(.03,.05,.10,.75)),(48,(1,.22,.18,1))):
                c.set_line_width(w_*max(.05,k));c.set_source_rgba(*cl)
                for sg in(-1,1):c.move_to(x-L_,y-sg*L_);c.line_to(x+L_,y+sg*L_);c.stroke()
        big(c,'ITS OWN RIVER',122,235,t,35.6,36.9,WH);big(c,'300+ FEET',164,250,t,37.28,39.1,YE);big(c,'NO WAY UP',164,250,t,39.2,40.32,RD);return f,c
    if t<43.95:return map_(t)
    if t<46.5:u=S(t,43.95,46.6);f,c,v=view(P_['ice'],mix(500,520,u),mix(620,880,u),mix(1.34,1.05,u));topd(c,.5);big(c,'THOUSANDS',150,205,t,43.97,45.24,WH);big(c,'OF YEARS AGO',122,330,t,44.02,45.24,WH);big(c,'THE ICE MELTED',112,240,t,45.44,46.52,BLU);return f,c
    if t<48.9:u=S(t,46.5,49);f,c,v=view(P_['swim'],mix(480,540,u),mix(980,760,u),mix(1.30,1.04,u));topd(c,.45);big(c,'TROUT SWAM UP',112,240,t,46.65,47.8,WH);big(c,'PACIFIC SIDE',138,240,t,47.84,48.92,YE);return f,c
    if t<50.95:u=S(t,48.8,51);f,c,v=view(P_['joined'],512,mix(700,800,u),mix(1.40,1.05,u));topd(c,.4);big(c,'A WET SPRING',138,240,t,49.12,49.96,WH);big(c,'MEADOW FLOODED',98,240,t,50.0,50.97,BLU);return f,c
    if t<51.92:u=1-(1-R(t,50.95,52))**2;f,c,v=view(P_['flood'],mix(440,600,u),mix(960,1010,u),mix(1.20,1.36,u));topd(c,.4);big(c,'ACROSS',150,205,t,51.04,51.94,WH);big(c,'THE DIVIDE',162,340,t,51.44,51.94,YE);return f,c
    if t<56.43:return map_(t)
    u=1-(1-R(t,56.43,58.9))**2;f,c,v=view(padb(KE(2+(t-56.43)*27)),mix(530,512,u),mix(870,700,u),mix(1.10,.865,u));topd(c,.35);big(c,'WITHOUT EVER',128,205,t,56.5,59,WH);big(c,'LEAVING THE WATER',92,325,t,57.12,59,YE);return f,c
##SUBS##
CUT=[4.28,9.59,13.35,16.49,17.98,23.04,24.7,25.9,27.81,28.68,35.04,40.29,43.95,46.5,48.9,50.95,51.92,53.91,56.43]
