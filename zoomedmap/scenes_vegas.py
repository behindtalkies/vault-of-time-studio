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
LW=Layer('L_wide',(-145,-50,72,-5),1);LH=Layer('L_ck',(-116,-113.9,36.95,34.9),110);LP=Layer('L_lv',(-115.5,-114.8,36.4,35.85),120);LN=Layer('L_night',(-116,-113.9,36.95,34.9),110)
GE=json.load(open('geo9.json'));FY=(40,217,255)
class Fed(Layer):
    def __init__(s,m,b,cr=1.):
        h,w=m.shape;s.x0,s.y0=px(b[0],b[2]);s.x1,s.y1=px(b[1],b[3]);s.w,s.h=w,h;s.L=[m]
        for _ in range(4):s.L.append(cv2.resize(s.L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    def draw(s,o,v,al=1,rad=None):               # rad: (x,y,r,inside) a circle on the screen that opens or closes
        X0,Y0=v(s.x0,s.y0);X1,Y1=v(s.x1,s.y1);kx=(X1-X0)/s.w;ky=(Y1-Y0)/s.h;i=int(clip(math.floor(math.log2(max(1,1/kx))),0,4));q=s.L[i];m=cv2.warpAffine(q,np.float32([[kx*s.w/q.shape[1],0,X0],[0,ky*s.h/q.shape[0],Y0]]),(W,H),flags=cv2.INTER_LINEAR)
        if rad:
            x,y,r,ins=rad;g=np.full((H//4,W//4),0 if ins else 255,np.uint8);r>0 and cv2.circle(g,(int(x/4),int(y/4)),int(r/4),255 if ins else 0,-1);g=cv2.resize(cv2.GaussianBlur(g,(0,0),7),(W,H));m=cv2.multiply(m,g,scale=1/255)
        m=cv2.convertScaleAbs(m,alpha=al);a=cv2.merge([cv2.convertScaleAbs(m,alpha=c_/255) for c_ in FY]+[m]);return cv2.add(cv2.multiply(o,cv2.merge([255-m]*4),scale=1/255),a)
_c=cv2.imread('F_ckin.png',0);_v=cv2.imread('F_lv.png',0);_b=GE['bc'];_l=GE['bl'];_c=cv2.resize(_c,None,fx=2.6,fy=2.6,interpolation=cv2.INTER_NEAREST);_k=_c.shape[1]/(_b[1]-_b[0]);_x=int((_l[0]-_b[0])*_k);_y=int((mer(_b[2])-mer(_l[2]))*_k);_v=cv2.resize(_v,(int((_l[1]-_l[0])*_k),int((mer(_l[2])-mer(_l[3]))*_k)),interpolation=cv2.INTER_AREA)
_in=cv2.resize(cv2.imread('F_ckin.png',0),(_c.shape[1],_c.shape[0]));_c[_y:_y+_v.shape[0],_x:_x+_v.shape[1]]=_v
FC=Fed(_c,_b);FN=Fed(cv2.imread('F_nv.png',0),GE['bn'])
Q=lambda P:[px(*p[:2]) for p in P]
CKP=[Q(r) for r in GE['CK']];NVP=[Q(r) for r in GE['NV']];UTP=[Q(r) for r in GE['UT']]
def base(v,night=0):
    o=np.full((H,W,4),(120,60,16,255),np.uint8);o=LW.draw(o,v);w=clip((v.k-1.6)/2.);o=LH.draw(o,v,w);o=LP.draw(o,v,clip((v.k-7)/5))
    if night>0:o=LN.draw(cv2.convertScaleAbs(o,alpha=1-.86*night) if night<1 else cv2.convertScaleAbs(o,alpha=.14),v,night*w)
    o=o.copy();o[...,3]=255;return o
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



BLU=(90,190,255);LV=px(-115.17,36.13)
def VV(lo,la,d):x,y=px(lo,la);return x,y,d*100.
def K(*a):return track([(t,*VV(lo,la,d)) for t,lo,la,d in a])
FEN=[px(*p) for p in((-115.405,36.335),(-115.30,36.345),(-115.13,36.315),(-114.955,36.30),(-115.0,36.20),(-114.985,36.10),(-114.93,36.04),(-114.905,35.965),(-115.02,35.955),(-115.08,35.915),(-115.21,35.915),(-115.26,35.985),(-115.37,36.0),(-115.41,36.12),(-115.44,36.19),(-115.37,36.24))]
def fence(c,v,u,t,a):
    if u<=0:return
    P=[v(*p) for p in FEN+FEN[:1]];q=cutline(P,u)
    for w,al in((44,.12),(26,.18)):c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);rgb(c,RD,al*a);c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.stroke()
    line(c,q,RD,13,a);n=26
    for i in range(int(n*u)+1):
        x,y=cutline(P,min(1,i/n))[-1];c.set_line_width(16);c.set_source_rgba(.03,.05,.1,.8*a);c.move_to(x,y-19);c.line_to(x,y+19);c.stroke();c.set_line_width(9);c.set_source_rgba(1,1,1,a);c.move_to(x,y-16);c.line_to(x,y+16);c.stroke()
MB=K((2.3,-115.13,36.03,1.42),(4.6,-115.17,36.02,1.02))
MC=K((4.5,-115.17,36.02,1.02),(6.6,-115.02,35.86,2.45),(10.9,-115.02,35.87,2.34),(12.1,-115.17,36.06,.72),(12.9,-115.17,36.06,.70),(14.8,-116.9,38.5,9.2),(18.8,-116.95,38.65,8.6),(19.9,-114.6,38.2,13.4),(20.8,-114.6,38.2,13.0))
MO=K((51.2,-115.17,36.02,.90),(55.4,-115.17,35.99,.94),(57.0,-115.02,35.86,2.4),(58.8,-115.02,35.86,2.34))
ML=K((39.6,-116.9,38.9,9.4),(41.5,-116.9,38.95,8.8))
def lock(c,x,y,p,o):
    if p<=0:return
    c.save();c.translate(x,y);c.scale(p*1.25,p*1.25);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for w,k in((46,(.03,.06,.12)),(26,(1,1,1))):
        c.set_line_width(w);c.set_source_rgba(*k,1);c.move_to(-52,-10);c.line_to(-52,-80-34*o);c.arc(0,-80-34*o,52,math.pi,2*math.pi);c.line_to(52,-10-(34+30)*o);c.stroke()
    c.rectangle(-92,-22,184,140);c.set_source_rgba(1,1,1,1);c.fill_preserve();c.set_line_width(12);c.set_source_rgba(.03,.06,.12,1);c.stroke();c.arc(0,36,18,0,7);c.fill();c.rectangle(-8,40,16,42);c.fill();c.restore()
SQ=.187;SQX,SQY=-115.17,35.815
def sq(c,v,p,al=1):
    a=px(SQX-SQ/2,SQY);x0,y0=v(*a);x1,_=v(*px(SQX+SQ/2,SQY));w=(x1-x0);cx,cy=(x0+x1)/2,y0;w*=p
    if w<=2:return
    c.save();c.rectangle(cx-w/2,cy-w/2,w,w);c.set_source_rgba(1,1,1,.93*al);c.fill_preserve();c.set_line_width(9);c.set_source_rgba(.03,.06,.12,al);c.stroke();c.restore();return cx,cy,w
def map_(t):
    if t<4.53:
        v=MB(t);f=base(v,1);c=ctx(f);fence(c,v,S(t,3.05,3.75),t,1);big(c,'RUNNING OUT',138,215,t,2.56,4.54,WH);big(c,'OF LAND?',190,365,t,3.30,4.54,YE);return f,c
    if t<20.69:
        v=MC(t);f=base(v,1-S(t,4.53,5.0));x,y=v(*LV)
        if t<13.6:
            r=mix(1150,0,R(t,6.35,8.7));f=FC.draw(f,v,.62,(x,y,r,0)) if t>6.35 else f
        else:
            w=S(t,13.6,14.4);f=FC.draw(f,v,.62*(1-w)) if w<1 else f;f=FN.draw(f,v,.62,(x,y,mix(60,1500,S(t,14.2,16.5)),1))
        c=ctx(f);edge(c,v,CKP,WH,6,S(t,5.9,6.5)*(1-S(t,13.2,14.)));edge(c,v,NVP,WH,8,S(t,14.6,15.3))
        if t<5.3:fence(c,v,1,t,1-S(t,4.8,5.3))
        big(c,'HOW?',230,250,t,4.56,5.2,YE);big(c,'COLOR IN',150,205,t,6.48,8.95,WH);big(c,'FEDERAL LAND',138,335,t,8.0,8.95,YE);lab(c,'LAS VEGAS',58,x,y,t,6.7,9.3,WH)
        big(c,'88%',330,265,t,9.40,11.0,YE);big(c,'OF THE COUNTY',96,440,t,10.26,11.0,WH)
        if 11.0<t<13.2:
            fence(c,v,S(t,11.3,11.8),t,1-S(t,12.8,13.2));u=S(t,11.75,12.1)
            for dx,dy in((-1,0),(1,0),(0,-1),(0,1)):
                k=(250 if dx else 215);arrow(c,(x+dx*80,y+dy*80+20),(x+dx*(80+k*.8),y+dy*(80+k*.75)+20),u*(1-S(t,12.75,12.95)),WH,24)
        big(c,'BOXED IN',210,250,t,11.70,12.85,RD);big(c,"NOT JUST VEGAS",120,235,t,13.0,14.95,WH);big(c,'THE WHOLE STATE',118,235,t,15.0,16.38,WH)
        big(c,'80%',330,265,t,16.40,18.75,YE);big(c,'OF NEVADA',130,440,t,17.2,18.75,WH)
        if t>18.8:
            q=S(t,19.0,19.6);fill(c,v,UTP,BLU,.55*q);edge(c,v,UTP,WH,8,q);xn,yn=v(*px(-116.7,39.3));xu,yu=v(*px(-111.6,39.2));lab(c,'56M',124,xn,yn-50,t,19.15,20.7,WH);lab(c,'ACRES',64,xn,yn+48,t,19.15,20.7,WH);lab(c,'54M',124,xu,yu-50,t,19.65,20.7,WH);lab(c,'ACRES',64,xu,yu+48,t,19.65,20.7,WH)
        big(c,'BIGGER THAN',138,205,t,19.0,20.7,WH);big(c,'ALL OF UTAH',150,340,t,19.6,20.7,BLU);return f,c
    v=MO(t);f=base(v);x,y=v(*LV);f=FC.draw(f,v,.62);c=ctx(f);edge(c,v,CKP,WH,6,S(t,55.8,56.6));fence(c,v,1,t,1-S(t,55.4,56.0));p=pop(t,53.0,.3);z=sq(c,v,p)
    if z:
        cx,cy,w=z
        if t<55.6:lab(c,"ALL THAT'S",52,cx-w/2-190,cy-36,t,53.12,55.6,WH);lab(c,'LEFT',52,cx-w/2-190,cy+34,t,53.12,55.6,WH);lab(c,'SHOWN',50,cx+w/2+165,cy-34,t,54.0,55.6,WH);lab(c,'TO SCALE',50,cx+w/2+165,cy+32,t,54.0,55.6,WH)
        else:arrow(c,(cx-250,cy+150),(cx-w/2-22,cy+w/2-6),S(t,56.5,56.9),WH,18);lab(c,'70,000',84,cx-255,cy+215,t,56.6,60,WH)
    lab(c,'LAS VEGAS',56,x,y,t,51.6,55.2,WH);big(c,'ONLY',160,205,t,52.56,55.6,WH);big(c,'70,000 ACRES',146,340,t,53.10,55.6,YE)
    big(c,'WHOLE COUNTY',138,235,t,55.88,57.08,WH);big(c,'5 MILLION+',180,215,t,57.10,60,YE);big(c,'ACRES',150,355,t,57.74,60,WH);return f,c
P_={n:pic4(n) for n in('city','sign','horses','seal','wagons','farm','dry','cabin','capitol','wall','gavel','lot','sand')}
for n,g_ in(('sign',.80),('seal',.84),('gavel',.92)):P_[n][...,:3]=cv2.LUT(P_[n][...,:3],(255*(np.arange(256)/255)**g_).astype(np.uint8))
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
KC=Clip('kl/city','city')
def band(c,al=.42):
    g=C.LinearGradient(0,1060,0,1690)
    for p,a in((0,0),(.35,1),(.65,1),(1,0)):g.add_color_stop_rgba(p,.02,.04,.08,al*a)
    c.set_source(g);c.rectangle(0,1060,W,630);c.fill()
def topd(c,al=.4):
    g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,.02,.05,.10,al);g.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(g);c.rectangle(0,0,W,620);c.fill()



HL=[[438.79998779296875, 891.2999877929688], [750.7000122070312, 949.9000244140625], [716.5999755859375, 1003.9000244140625], [389.8999938964844, 942.2999877929688]]
def hl(c,v,u):
    if u<=0:return
    a,b,d,e=[v(p[0]*1.625,p[1]*1.625) for p in HL];m=lambda p,q:(mix(p[0],q[0],u),mix(p[1],q[1],u));c.save();c.set_operator(C.OPERATOR_MULTIPLY);c.set_source_rgba(1,.86,.12,.9);c.move_to(*a);[c.line_to(*p) for p in(m(a,b),m(e,d),e)];c.close_path();c.fill();c.restore()
def scene(t):
    if t<2.30:
        u=S(t,0,2.4);f,c,v=view(KC(t*30),mix(520,480,u),mix(850,800,u),mix(1.10,1.04,u));topd(c,.3);big(c,'LAS VEGAS',180,225,t,-.3,2.32,YE);big(c,'EMPTY DESERT',138,375,t,1.42,2.32,WH)
        return f,c
    if t<20.69:return map_(t)
    if t<23.68:u=S(t,20.6,23.8);f,c,v=view(P_['sign'],mix(500,530,u),mix(850,905,u),mix(1.10,1.30,u));topd(c,.35);hl(c,v,S(t,22.95,23.4));big(c,'1864',300,265,t,21.04,22.45,YE);big(c,'NEVADA GIVES UP',112,215,t,22.5,23.7,WH);big(c,'ITS CLAIM',170,350,t,23.46,23.7,YE);return f,c
    if t<26.14:u=S(t,23.6,26.2);f,c,v=view(P_['horses'],mix(430,600,u),mix(860,820,u),mix(1.24,1.14,u));topd(c,.35);big(c,'ITS PUBLIC LAND',122,230,t,24.32,26.15,YE);return f,c
    if t<28.12:u=1-(1-R(t,26.14,28.2))**2;f,c,v=view(P_['seal'],512,mix(860,800,u),mix(1.36,1.08,u));topd(c,.35);big(c,'TO BECOME A STATE',108,235,t,26.24,27.40,WH);big(c,'FOREVER',210,260,t,27.45,28.14,RD);return f,c
    if t<30.68:u=S(t,28.1,30.8);f,c,v=view(P_['wagons'],mix(640,520,u),mix(860,900,u),mix(1.05,1.36,u));topd(c,.4);big(c,'THE PLAN:',150,205,t,28.32,30.7,WH);big(c,'GIVE IT TO SETTLERS',100,335,t,28.80,30.7,YE);return f,c
    if t<33.40:u=S(t,30.6,33.5);f,c,v=view(P_['farm'],mix(440,520,u),mix(860,880,u),mix(1.20,1.08,u));topd(c,.4);big(c,'FARM IT 5 YEARS',120,215,t,30.82,33.42,WH);big(c,"IT'S YOURS",176,355,t,32.48,33.42,YE);return f,c
    if t<35.80:u=1-(1-R(t,33.4,35.9))**2;f,c,v=view(P_['dry'],512,mix(980,820,u),mix(1.46,1.05,u));topd(c,.5);big(c,'THE DRIEST',150,205,t,34.0,35.82,WH);big(c,'STATE',210,350,t,34.72,35.82,YE);return f,c
    if t<37.94:u=S(t,35.7,38);f,c,v=view(P_['cabin'],mix(560,500,u),mix(900,860,u),mix(1.04,1.22,u));topd(c,.4);big(c,'MOST OF IT',150,205,t,36.16,37.96,WH);big(c,'NEVER HANDED OUT',108,335,t,36.96,37.96,YE);return f,c
    if t<39.72:u=S(t,37.9,39.8);f,c,v=view(P_['capitol'],512,mix(1000,800,u),mix(1.06,1.34,u));topd(c,.45);big(c,'1976',260,250,t,38.30,39.40,YE);return f,c
    if t<41.44:
        v=ML(t);f=base(v);f=FN.draw(f,v,.62);c=ctx(f);edge(c,v,NVP,WH,8,1);k=S(t,40.30,40.46);edge(c,v,NVP,RD,20,k);x,y=v(*px(-116.9,39.35));lock(c,x,y,pop(t,39.88,.22),1-k);big(c,'CONGRESS',160,205,t,39.74,41.46,WH);big(c,'KEEPS THE REST',128,335,t,40.30,41.46,YE);return f,c
    if t<43.84:
        u=S(t,41.4,43.9);f,c,v=view(P_['wall'],mix(500,540,u),mix(960,880,u),mix(1.06,1.22,u));topd(c,.45);k=S(t,42.9,43.3)
        for y in(640,840):a=v(430,y);b=v(700,y);arrow(c,a,b,k,YE,28)
        big(c,'LAS VEGAS WANTS',112,215,t,42.24,43.86,WH);big(c,'TO GROW',190,355,t,43.12,43.86,YE);return f,c
    if t<45.50:u=S(t,43.8,45.6);b_=-6*math.exp(-(t-44.88)*9)*math.cos((t-44.88)*40) if t>44.88 else 0;f,c,v=view(P_['gavel'],mix(480,430,u),mix(780,900,u)+b_,mix(1.04,1.30,u));topd(c,.4);big(c,'WASHINGTON',140,205,t,43.9,45.52,WH);big(c,'HOLDS AN AUCTION',108,330,t,44.48,45.52,YE);return f,c
    if t<48.42:u=S(t,45.4,48.5);f,c,v=view(P_['lot'],512,mix(860,960,u),mix(1.05,1.30,u));topd(c,.4);big(c,'ONE SALE',150,205,t,45.76,47.70,WH);big(c,'2025',220,355,t,46.56,47.70,YE);big(c,'BARE DESERT',150,250,t,47.74,48.44,WH);return f,c
    if t<51.30:
        u=S(t,48.4,51.4);f,c,v=view(P_['sand'],mix(560,520,u),mix(820,900,u),mix(1.06,1.26,u));topd(c,.5);n=int(round(mix(350,394,E(R(t,49.1,49.9)))))*1000;big(c,'${:,}'.format(n),200,225,t,49.10,51.32,YE) if t>49.9 else put(c,'${:,}'.format(n),200,W/2,225,t,49.10,51.32,YE);big(c,'AN ACRE',150,370,t,49.25,51.32,WH);return f,c
    return map_(t)
##SUBS##
CUT=[2.30,4.53,20.69,23.68,26.14,28.12,30.68,33.40,35.80,37.94,39.72,41.44,43.84,45.50,48.42,51.30]
