import cv2,numpy as np,cairocffi as C,math,re,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/v28');sys.path.insert(0,'/home/claude/v27');cv2.setNumThreads(1);DUR=54.6
_s=open('/home/claude/v26/r26.py').read()
exec(_s[:_s.index("class View:")].replace("DUR=1080,1920,30,55.0","DUR=1080,1920,30,54.6"))
VG_=_s[_s.index("VG=np.zeros"):_s.index("TOPG=")];exec(VG_)
def ctx(f):
    s=C.ImageSurface.create_for_data(memoryview(f.reshape(-1)),C.FORMAT_RGB24,W,H);c=C.Context(s);c._s=s;return c
rgb=lambda c,col,al:c.set_source_rgba(*[x/255 for x in col],al)
from eng27 import *
_nl=open('/home/claude/v8/n8.py').read();_gc={};exec(_nl[_nl.index("def _glow("):_nl.index("def _gx(")])
def glow(c,s,q,x,y,t,a,b,col,rot=-3):              # GeoGlobeTales style: white letters with a coloured glow
    if not a<t<b:return
    f=ImageFont.truetype(XB,q);q=int(min(q,q*930/f.getlength(s)));su,w,h=_glow(s,q,col);al=R(t,a,a+.12)*(1-R(t,b-.14,b) if b<DUR-.1 else 1);z=(.80+.20*(1-(1-R(t,a,a+.28))**3))*(1+.010*math.sin(t*3.2));c.save();c.translate(x,y);c.rotate(math.radians(rot));c.scale(z,z);c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(al);c.restore()
def lay(c,s,q,x,y,t,a,b=99,rot=-4,al=.95):          # a place name lying on the map
    if not a<t<b:return
    su,w,h=text(s,q,WH,XB)[:3];al*=R(t,a,a+.2)*(1-R(t,b-.15,b));c.save();c.translate(x,y);c.rotate(math.radians(rot));c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(al);c.restore()
def note(c,s,t,a,b=99):lay(c,s,40,W/2,1640,t,a,b,0,.95)
def year(c,s,y,t,a,b):
    if not a<t<b:return
    u=1-(1-R(t,a,a+.5))**3;v=R(t,b-.22,b)**2;c.save();c.translate(W/2+1300*(1-u)-1300*v,y);c.rotate(math.radians(-3-9*(1-u)+5*v+1.2*math.sin(t*1.3)))
    for ww,cc,aa in((13,(10,20,34),.45),(6,(240,244,248),1)):c.set_line_width(ww);rgb(c,cc,aa);c.move_to(-900,0);c.line_to(900,0);c.stroke()
    rgb(c,(10,20,34),.45);c.arc(0,0,20,0,7);c.fill();rgb(c,WH,1);c.arc(0,0,15,0,7);c.fill();su,w,h=text(s,112 if len(s)<9 else 84,WH,XB)[:3];c.set_source_surface(su,-w/2,-84-h/2);c.paint();c.restore()
def nosign(c,x,y,r):
    if r<=1:return
    rgb(c,(10,16,26),.4);c.arc(x,y+6,r*1.2,0,7);c.fill();rgb(c,WH,1);c.arc(x,y,r*1.16,0,7);c.fill();rgb(c,(226,36,32),1);c.arc(x,y,r,0,7);c.fill();rgb(c,WH,1);c.rectangle(x-r*.6,y-r*.16,r*1.2,r*.32);c.fill()
GR,BL,YL,RE,OG=(30,235,110),(30,130,255),(255,190,30),(255,45,40),(255,120,30)
def K(t,*k):                                        # smooth camera path: (t, values...)
    T=[q[0] for q in k];P=np.array([q[1:] for q in k],float);n=len(k);i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):return (P[1]-P[0])/(T[1]-T[0])*.7 if j==0 else (P[-1]-P[-2])/(T[-1]-T[-2])*.7 if j==n-1 else (P[j+1]-P[j-1])/(T[j+1]-T[j-1])
    return (2*w**3-3*w*w+1)*P[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*P[i+1]+(w**3-w*w)*h*m(i+1)
def cm(v,f=1500):return cam(v[:2],v[2],v[3],v[4],f,lz=v[5] if len(v)>5 else 0)
ed=lambda P,a,b,s0=1:None

exec(open('/home/claude/mapkit.py').read())
G=json.load(open('geo28.json'));CO,NM,P7=G['CO'],G['NM'],G['P697']
LOW=Lay('low.png',-121,49,90,0);HI=Lay('map.png',-110.45,42.45,355,120);R0=6378137.
def lay4(img,lo,la,res):
    a=cv2.imread(img);h,w=a.shape[:2];S=R0*math.pi/180/res;return Lay(a,lo-w/2/S,math.degrees(2*math.atan(math.exp(math.radians(my(la)+h/2/S)))-math.pi/2),S,60)
ED=lay4('edith.png',-106.874,36.9965,4);UT=lay4('utah2.png',-109.05,38.23,12);E16=lay4('e16.png',-106.874,36.9965,16);E64=lay4('e64.png',-106.874,36.9965,64);U40=lay4('u40.png',-109.05,38.23,40)
lz=lambda c,a,b:R(math.log(c.z),math.log(a),math.log(b))
NMX=lambda c:([LOW,HI,E64,E16,ED],[1,1,lz(c,500,1000),lz(c,1500,3000),lz(c,5000,9000)])
UTX=lambda c:([LOW,HI,U40,UT],[1,1,lz(c,800,1700),lz(c,2800,5500)])
RC=[(-109.05,37),(-102.05,37),(-102.05,41),(-109.05,41),(-109.05,37)]
def zc(t,*k):                                        # camera path; zoom changes evenly by eye
    v=K(t,*[(q[0],q[1],q[2],math.log(q[3]),*(list(q[4:])+[0]*(6-len(q)))) for q in k]);return Cam(v[0],v[1],math.exp(v[2]),v[3],v[4])
def dive(t,t0,t1,A_,T,z0,z1,ti=(0,0),ro=(0,0),sl=1.0):   # zoom that keeps the target in view all the way
    u=S(t,t0,t1);z=math.exp(mix(math.log(z0),math.log(z1),u))*sl**max(0,t-t1);k=(1/z-1/z1)/(1/z0-1/z1) if t<t1 else 0;return Cam(mix(T[0],A_[0],k),mix(T[1],A_[1],k),z,mix(*ti,u),mix(*ro,u))
def pin(c,x,y,q,col=(255,255,255)):                  # stone border marker
    if q<=.02:return
    w,h=15*q,58*q;c.new_path();c.save();c.translate(x,y);c.scale(1,.4);c.arc(6*q,0,w*1.5,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();path(c,[(x-w,y),(x-w*.8,y-h),(x,y-h*1.22),(x+w*.8,y-h),(x+w,y)],True);rgb(c,col,1);c.fill_preserve();c.set_line_width(3.2*q);rgb(c,(40,34,30),1);c.stroke();path(c,[(x+w*.15,y),(x+w*.15,y-h*1.1),(x+w*.8,y-h),(x+w,y)],True);rgb(c,(0,0,0),.22);c.fill()
def man(c,x,y,q,t,ph=0,kit=0,coat=(196,84,40)):       # a walking surveyor
    a=math.sin(t*7.5+ph);L=26*q;c.save();c.translate(x,y);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.save();c.scale(1,.32);c.new_path();c.arc(10*q,0,46*q,0,7);c.restore();rgb(c,(0,0,0),.38);c.fill()
    hy=-92*q+abs(a)*3*q;K_=[]
    def ln(P,w,col):
        for ww,cc in((w+9*q,(255,255,255)),(w,col)):yield P,ww,cc
    J=[]
    for s_ in(1,-1):J.append(([(0,hy),(s_*a*18*q+5*q,hy+46*q),(s_*a*38*q,-3*q-max(0,-s_*math.cos(t*7.5+ph))*10*q)],17*q,(52,48,62)))
    J.append(([(0,hy),(3*q,hy-62*q)],38*q,coat));J.append(([(2*q,hy-52*q),(-a*18*q,hy-22*q),(-a*22*q+14*q,hy-4*q)],12*q,tuple(int(k*.8) for k in coat)))
    for wp in(1,0):
        for P,w,col in J:path(c,P);c.set_line_width(w+(10*q if wp else 0));rgb(c,(255,255,255) if wp else col,1);c.stroke()
        c.new_path();c.arc(6*q,hy-88*q,(17+(5 if wp else 0))*q,0,7);rgb(c,(255,255,255) if wp else (226,178,142),1);c.fill();path(c,[(-20*q,hy-97*q),(34*q,hy-97*q)]);c.set_line_width((8+(10 if wp else 0))*q);rgb(c,(255,255,255) if wp else (110,72,40),1);c.stroke();path(c,[(-7*q,hy-102*q),(20*q,hy-102*q)]);c.set_line_width((18+(10 if wp else 0))*q);c.stroke()
    if kit==1:                                       # tripod on the shoulder
        for d in(-5,0,5):path(c,[(-78*q,hy-26*q+d*3*q),(48*q,hy-78*q+d*.4*q)]);c.set_line_width(5*q);rgb(c,(150,98,48),1);c.stroke()
        c.new_path();c.arc(54*q,hy-81*q,12*q,0,7);rgb(c,(214,170,60),1);c.fill()
    if kit==2:path(c,[(24*q,0),(24*q,hy-120*q)]);c.set_line_width(7*q);rgb(c,(238,238,238),1);c.stroke();[(path(c,[(24*q,-k*44*q-10*q),(24*q,-k*44*q-32*q)]),c.set_line_width(7*q),rgb(c,(220,50,40),1),c.stroke()) for k in range(5)]
    c.restore()
def cop(cam,P=CO,h=0):return [cam(*p,h) for p in P]
def A(t):                                            # the block, then a dive to the mistake
    cam=zc(t,(0,-105.5,38.75,124,38,-7),(2.1,-105.52,38.85,134,34,-3)) if t<2.1 else dive(t,2.1,3.75,(-105.52,38.85),(-106.8735,36.9970),134,21500,(34,0),(-3,0),1.06);e=lz(cam,5000,9000);f=paint(cam,*NMX(cam)[:1],al=NMX(cam)[1]);f0_[0]=f.copy();c=ctx(f);h=64*(1-S(t,2.1,2.6))
    if h>1:slab(c,cam,CO,h,(255,190,40),1,f)
    q=lz(cam,1500,4000);gline(c,cop(cam,CO,h),YL,11,1-q,True);gline(c,[cam(*p) for p in((-107.3,37.00032),(-106.8772,37.00032),(-106.8696,36.99248),(-106.4,36.99248))],YL,15,q);p=cam(-105.5,39.0,h);lay(c,'Colorado',150,p[0],p[1],t,-.3,2.35,-7);glow(c,'Perfect?',170,W/2,360,t,.72,2.35,YL)
    if e>0:lay(c,'Colorado',96,W/2+130,520,t,3.55,4.72,-3);lay(c,'New Mexico',96,W/2-120,1420,t,3.65,4.72,-3)
    return f,c
def Bq(t):                                           # two lines across, two lines down
    cam=zc(t,(4.6,-105.55,38.9,112,20,0),(8.8,-105.55,39.0,128,8,0));f=paint(cam,[LOW,HI]);c=ctx(f)
    for i in range(17):                              # a drawing board of thin lines sweeps in
        u=S(t,4.75+i*.05,5.45+i*.05);k=.42*(1-.6*R(t,6.3,6.8))
        if u>0:path(c,part([cam(-113.5+i,45.5),cam(-113.5+i,31.5)],u));c.set_line_width(2.6);rgb(c,WH,k);c.stroke();path(c,part([cam(-113.5,46.5-i),cam(-97.5,46.5-i)],u));c.stroke()
    for a,la in((6.36,41),(6.72,37)):gline(c,part([cam(x,la) for x in(-111.5,-99.5)],S(t,a,a+.45)),BL,10)
    for a,lo in((7.5,-109.05),(7.92,-102.05)):gline(c,part([cam(lo,y) for y in(43.6,34)],S(t,a,a+.4)),YL,10)
    if t>8.3:path(c,[cam(*p) for p in RC],True);rgb(c,YL,.26*R(t,8.3,8.5));c.fill()
    glow(c,'2 across',150,W/2,330,t,6.22,7.44,BL);glow(c,'2 down',150,W/2,330,t,7.5,8.75,YL);return f,c
def globe(t):
    v=K(t,(8.75,-105.5,39,math.log(3200)),(9.9,-105.5,44,math.log(560)),(12.7,-101.5,50,math.log(600)),(13.9,-105.55,39.2,math.log(7600)),(17.4,-105.55,39.3,math.log(7900)));g=Globe(v[0],v[1],math.exp(min(v[2],math.log(7300)+.012*max(0,t-14))));f=g.draw(mix(1.16,.90,R(v[2],7,8.8)));c=ctx(f);u=S(t,10.1,12.3);k=1-R(t,13.0,13.5)
    if k>0:
        for lo in range(-180,180,15):
            P=[g(lo,la) for la in range(-60,91,3)];P=[p for p in P if p[2]>.02]
            if len(P)>1:path(c,P);c.set_line_width(2.2);rgb(c,WH,.22*k);c.stroke()
        for lo in(-109.05,-102.05):gline(c,part([g(lo,la) for la in np.linspace(22,89.9,50)],u),YL,8,k)
        for la in(37,41):gline(c,[g(x,la) for x in np.linspace(-109.05,-102.05,12)],BL,6,k*R(t,9.4,9.8))
        glow(c,'Closer together',150,W/2,390,t,12.0,13.25,YL)
    a=R(t,13.5,13.9)
    if a>0:
        S_=[g(x,37) for x in np.linspace(-109.05,-102.05,20)];N=[g(x,41) for x in np.linspace(-109.05,-102.05,20)];path(c,S_+N[::-1],True);rgb(c,YL,.20*a);c.fill();x0,x1=S_[0][0],S_[-1][0];y0=N[0][1]
        gline(c,S_,BL,13,a);gline(c,N,YL,13,a);gline(c,[N[0],S_[0]],WH,5,a);gline(c,[N[-1],S_[-1]],WH,5,a);q=S(t,14.1,14.6)
        for x,yb,n in((x0,S_[0][1],N[0]),(x1,S_[-1][1],N[-1])):
            dash(c,part([(x,yb),(x,y0-60)],q),7)
            if t>14.7:path(c,[(x,y0-46),(x,y0+46),(n[0],y0+46),(n[0],y0-46)],True);rgb(c,RE,.88*R(t,14.7,14.9));c.fill()
        lay(c,'365 miles',104,W/2,y0-110,t,14.0,18,0);lay(c,'386 miles',104,W/2,S_[10][1]+125,t,13.75,18,0);glow(c,'20+ miles shorter',150,W/2,270,t,14.96,17.35,RE)
    return f,c
def foot(t):                                         # on foot
    u=t-17.3;cam=Cam(-106.912+.0062*u,36.9995,math.exp(mix(math.log(11500),math.log(19000),u/3.7)),52,mix(-5,5,u/3.7));f=paint(cam,NMX(cam)[0],al=NMX(cam)[1]);c=ctx(f);dash(c,[cam(-106.96+k*.004,36.9985) for k in range(24)],8,.9,YL)
    for i in range(3):
        x=[W/2+250,W/2-20,W/2-290][i];y=[1120,1190,1130][i];q=[1.75,1.95,1.75][i]*pop(t,17.42+i*.22,.3)
        for j in range(5):c.new_path();c.arc(x-70*q/1.8-j*52-(u*95)%52,y+4+(j%2)*10,7-j*.8,0,7);rgb(c,(60,44,30),.55-.1*j);c.fill()
        man(c,x,y,max(.01,q),t,i*2.1,(2,1,0)[i],((196,84,40),(52,96,150),(120,110,60))[i])
    glow(c,'On foot',200,W/2,430,t,20.1,20.95,OG);return f,c
def trek(t):                                         # the survey runs round the border
    if t<25.65:
        s=(t-20.95)/4.7;x=mix(-108.6,-105.9,s);cam=Cam(x+.35,37.55+.25*math.sin(s*3),mix(620,640,s),54,mix(-8,7,s));f=paint(cam,[LOW,HI]);c=ctx(f);P=[p for p in reversed(CO) if p[1]<37.02];P=sorted(P);w=[cam(max(p[0],-109.05),p[1]) for p in P if p[0]<=x]+[cam(x,37.0-.005)];w=[p for p in w if p[2]>0 and -900<p[0]<2000]
        gline(c,w,YL,9);dash(c,[cam(x+k*.12,37) for k in range(14)],6,.8)
        for k in range(48):
            lo=-109.0+k*.13;p=cam(lo,37)
            if lo<x and -60<p[0]<W+60:pin(c,p[0],p[1],1.15*p[2]*min(1,(x-lo)/.10))
        p=cam(x,37);man(c,p[0]+15,p[1],1.45,t,0,1);man(c,p[0]+165,p[1]-12,1.3,t,2,2,(52,96,150));year(c,'1860s–70s',470,t,21.05,23.3)
        for s_,lo,la,a,b in(('Mountains',-106.6,37.75,23.6,24.22),('Canyons',-105.2,37.85,24.3,24.95),('Deserts',-104.2,37.9,25.02,25.62)):
            glow(c,s_,165,W/2,440,t,a,b,OG)
        return f,c
    cam=zc(t,(25.6,-106.899,37.0012,9000,46,0),(27.75,-106.893,37.0006,11500,50,0));f=paint(cam,NMX(cam)[0],al=NMX(cam)[1]);c=ctx(f);L=[(-106.96,37.0003),(-106.8772,37.0003)];gline(c,[cam(*p) for p in L],YL,9)
    for k in range(-2,5):
        lo=-106.9135+k*.01806
        if lo>-106.877:break
        p=cam(lo,37.0003);pin(c,p[0],p[1],2.1*pop(t,25.75+.16*(k+2),.22))
    a,b=cam(-106.9135,37.0003),cam(-106.9135+.01806,37.0003);gline(c,part([(a[0],a[1]+70),(b[0],b[1]+70)],S(t,26.6,26.95)),WH,7);glow(c,'Every mile',165,W/2,470,t,26.64,27.72,YL);return f,c
def miss(t):
    cam=zc(t,(27.75,-105.7,38.7,116,12,0),(29.5,-105.75,38.65,124,16,-2));f=paint(cam,[LOW,HI]);c=ctx(f);path(c,cop(cam),True);rgb(c,YL,.14);c.fill();gline(c,cop(cam),YL,9,1,True)
    for lo,la,a in((-109.05,38.25,28.05),(-106.873,36.997,28.4)):
        x,y,_=cam(lo,la);q=pop(t,a,.28)
        if q>.01:
            for ww,cc,al in((26,RE,.3),(13,WH,1),(8,RE,1)):c.new_path();c.arc(x,y,82*q*(1+.05*math.sin(t*9)),0,7);c.set_line_width(ww);rgb(c,cc,al);c.stroke()
    glow(c,'They missed',190,W/2,400,t,28.62,29.5,RE);return f,c
def utah(t):
    cam=dive(t,29.5,30.7,(-109.05,38.24),(-109.051,38.235),3000,6400,(26,26),(0,0),1.05);f=paint(cam,UTX(cam)[0],al=UTX(cam)[1]);c=ctx(f);P=[p for p in CO if p[0]<-109.03 and 37.6<p[1]<39.3];P.sort(key=lambda p:p[1]);x0=-109.0425
    if t>32.0:a=S(t,32.0,32.7);Q=[q for q in P if q[1]>38.15];path(c,[cam(x0,q[1]) for q in Q]+[cam(mix(x0,q[0],a),q[1]) for q in Q[::-1]],True);rgb(c,RE,.62);c.fill()
    dash(c,[cam(x0,y) for y in np.linspace(37.9,38.8,40)],8,R(t,30.7,31.1));u=S(t,31.0,32.6);y=mix(38.0,38.6,u);W_=[cam(*q) for q in P if q[1]<=y];gline(c,W_,YL,14)
    lay(c,'Utah',150,230,1180,t,30.2,33.9,-4);lay(c,'Colorado',92,838,1330,t,30.5,33.9,-4);glow(c,'0.7 miles off',165,W/2,380,t,32.62,33.95,RE);return f,c
def edith(t):
    cam=dive(t,33.95,35.0,(-106.874,37.0),(-106.8745,36.9968),3000,14800,(22,26),(0,0),1.045);f=paint(cam,NMX(cam)[0],al=NMX(cam)[1]);c=ctx(f);N=37.00032;S_=36.99248;a_,b_=(-106.8772,N),(-106.8696,S_);u=S(t,36.45,37.25)
    if u>0:path(c,[cam(a_[0],N),cam(-106.80,N),cam(-106.80,S_),cam(*b_)],True);rgb(c,RE,.42*u);c.fill()
    dash(c,[cam(x,N) for x in np.linspace(-106.877,-106.78,20)],8,R(t,35.6,36.1));gline(c,[cam(-107.0,N)]+part([cam(*a_),cam(*b_),cam(-106.78,S_)],u),YL,15)
    lay(c,'Colorado',118,300,560,t,35.0,38.7,-3);lay(c,'New Mexico',112,390,1330,t,35.2,38.7,-3)
    if t>37.3:
        x=cam(-106.862,N)[0];y0,y1=cam(-106.862,N)[1],cam(-106.862,S_)[1];q=S(t,37.3,37.6);gline(c,[(x,y0+14),(x,mix(y0+14,y1-16,q))],WH,11)
        if q>.8:path(c,[(x-30,y1-54),(x,y1-14),(x+30,y1-54)]);c.set_line_width(12);rgb(c,WH,1);c.stroke()
    glow(c,'Half a mile',165,W/2,350,t,37.44,38.7,RE);return f,c
def sue(t):
    cam=zc(t,(38.7,-105.8,36.6,92,30,0),(41.75,-105.8,36.7,104,34,0));f=paint(cam,[LOW,HI]);f0_[0]=f.copy();c=ctx(f);h=44*pop(t,38.8,.3);j=9*math.sin(t*34)*math.exp(-3*max(0,t-39.7)) if t>39.7 else 0
    slab(c,cam,NM,h,BL,1,f);slab(c,cam,CO,h,YL,1,f)
    for P,cc in((NM,BL),(CO,YL)):path(c,cop(cam,P,h),True);rgb(c,cc,.34);c.fill();gline(c,cop(cam,P,h),cc,8,1,True)
    p=cam(-105.5,39.1,h);lay(c,'Colorado',120,p[0]+j,p[1],t,38.8,42,-4);p=cam(-106.1,34.4,h);lay(c,'New Mexico',112,p[0]+j,p[1],t,38.8,42,-4);p=cam(-105.8,37,h);glow(c,'vs',230,p[0],p[1],t,39.68,41.75,RE,-6);return f,c
GV=cv2.cvtColor(cv2.imread('/home/claude/v9/gavel.png'),cv2.COLOR_BGR2BGRA)
GQ,GX,GY=2.16,252,1092
def court(t):
    if t<43.8:
        u=(t-41.7)/2.1;q=GQ*(1.02+.10*u);M=np.float32([[q,0,W/2-GX*q],[0,q,H/2-(GY-14*u)*q]]);f=np.ascontiguousarray(cv2.warpAffine(GV,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE));f[...,3]=255;c=ctx(f);year(c,'1925',470,t,41.95,43.8);return f,c
    cam=zc(t,(43.8,-106.878,36.9990,12500,48,-8),(46.75,-106.8745,36.9978,14500,44,4));f=paint(cam,NMX(cam)[0],al=NMX(cam)[1]);c=ctx(f);N=37.00032;S_=36.99248;L=[(-107.0,N),(-106.8772,N),(-106.8696,S_),(-106.78,S_)];g=S(t,44.9,45.3);gline(c,[cam(*p) for p in L],tuple(int(mix(a,b,g)) for a,b in zip(YL,GR)),13)
    for k,p in enumerate(((-106.8955,N),(-106.8772,N),(-106.8696,S_),(-106.852,S_))):
        x,y,w=cam(*p);d=pop(t,44.3+.14*k,.24);pin(c,x,y-(1-min(1,d))*160,2.4*w*min(1.15,d+.001) if d>0 else 0)
    glow(c,'The markers stay',150,W/2,440,t,44.85,46.75,GR);return f,c
def arc7(P):
    d=[0]
    for a,b in zip(P,P[1:]):d.append(d[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    return [q/d[-1] for q in d]
_o=min(range(len(P7)),key=lambda i:abs(P7[i][0]+109.045)+abs(P7[i][1]-37));P7=P7[_o:]+P7[:_o];D7=arc7(P7);_b=min(range(len(CO)-1),key=lambda i:abs(CO[i][0]+109.045)+abs(CO[i][1]-37));CR=CO[_b:-1]+CO[:_b+1]
def end(t):
    cam=zc(t,(46.75,-105.8,38.4,142,38,-9),(49.0,-105.6,38.75,122,36,-4),(54.7,-105.5,38.85,130,30,3));f=paint(cam,[LOW,HI]);f0_[0]=f.copy();c=ctx(f);h=64*S(t,48.95,49.6);u=S(t,49.3,52.35);slab(c,cam,CO,h,(255,190,40),1,f);gline(c,cop(cam,CO,h),YL,9,1,True)
    if t<49.2:
        for lo,la,a in((-109.05,38.25,47.2),(-106.873,36.997,47.35),(-102.7,36.996,47.5),(-104.5,36.994,47.65),(-109.05,40.5,47.8)):
            q=pop(t,a,.25)*(1-R(t,48.9,49.2));x,y,_=cam(lo,la)
            if q>.02:c.new_path();c.arc(x,y,48*q,0,7);c.set_line_width(8);rgb(c,RE,1);c.stroke()
    for i,p in enumerate(P7):
        if D7[i]<=u:
            x,y,w=cam(*p,h);k=1+1.3*math.exp(-14*max(0,u-D7[i]));c.new_path();c.arc(x,y,6.2*k,0,7);rgb(c,(20,16,10),.8);c.fill();c.new_path();c.arc(x,y,4.4*k,0,7);rgb(c,WH if i%2 else RE,1);c.fill()
    p=cam(-105.5,39.0,h);lay(c,'Colorado',140,p[0],p[1],t,49.4,99,-5);n=int(round(697*u))
    if t>49.55:glow(c,f'{n}' if t<53.42 else '697 sides',250 if t<53.42 else 215,W/2,400,t,49.55 if t<53.42 else 53.42,99,YL)
    return f,c
CUT=[4.62,8.75,17.3,20.95,25.62,27.75,29.5,33.95,38.68,41.72,43.8,46.72]
SCN=[A,Bq,globe,foot,trek,trek,miss,utah,edith,sue,court,court,end]
def frame(t):
    f,c=SCN[sum(t>=k-1e-6 for k in CUT)](t);c.set_source_surface(VG);c.paint()
    for k in CUT:
        d=t-k
        if 0<=d<.2:
            z=1+.07*(1-d/.2)**2;c._s.flush();f=cv2.warpAffine(f,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;c=ctx(f)
            if d<.067:c.set_source_rgba(1,1,1,.14);c.paint()
    c._s.flush();return f
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]];n=len(ts);co=8;w,h=234,416;o=np.zeros((((n+co-1)//co)*h,co*w,3),np.uint8)
        for i,t in enumerate(ts):o[(i//co)*h:(i//co)*h+h,(i%co)*w:(i%co)*w+w]=cv2.resize(frame(t)[...,:3],(w,h),interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[2],o,[cv2.IMWRITE_JPEG_QUALITY,88])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('ok',a,b)
