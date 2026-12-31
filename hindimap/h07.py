import size;size.tall(58.2)
from land3d import *
CYN,WB=(50,200,255),(60,160,255);M=KIT+'data/s7maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def m2l(n):m=QM[n];N=256*2**m['z'];return m['x0']/N*360-180,m['y0']/N,N
def lat(n,y):m=QM[n];N=256*2**m['z'];return math.degrees(math.atan(math.sinh(math.pi*(1-2*(m['y0']+y)/N))))
def px(n,lo,la):m=QM[n];N=256*2**m['z'];return (lo+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-m['y0']
Z0=np.load(M+'kh10.npz')['z'].astype(np.float32);ZH,ZW=Z0.shape;K9=cv2.imread(M+'k9.png').astype(np.float32)
# wide photo cut to the height area, its brightness evened out so tile edges vanish
x0,y0=px('k9',68.0,25.0);s_=2.;A_=np.float32([[1/s_,0,x0],[0,1/s_,y0]]);TX=cv2.warpAffine(K9,A_,(ZW,ZH),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
bl=BA.P[0];_l0=68.0;yy,xx=np.mgrid[0:ZH,0:ZW].astype(np.float32);N10=256*1024;lon=(xx+QM['kh10']['x0'])/N10*360-180;mla=np.pi*(1-2*(yy+QM['kh10']['y0'])/N10);bx_=((lon-BA.L0)*BA.S).astype(np.float32);by_=((BA.m0-np.degrees(mla))*BA.S).astype(np.float32);REF=cv2.remap(bl,bx_,by_,cv2.INTER_CUBIC).astype(np.float32)
g1,g2=cv2.GaussianBlur(TX,(0,0),34)+8,cv2.GaussianBlur(REF,(0,0),34)+8;TX=(TX*np.clip(g2/g1,.45,1.9)).clip(0,255);TX=TX*1.12+8
ZS=cv2.GaussianBlur(Z0,(0,0),2.6);LA=np.degrees(np.arctan(np.sinh(mla)))
ind=np.zeros((ZH//4,ZW//4),np.uint8)
for R_ in B['INDIA']:
    p=np.array([px('kh10',*q[:2]) for q in R_])/4
    if p[:,0].max()>0 and p[:,0].min()<ZW/4 and p[:,1].max()>0 and p[:,1].min()<ZH/4:cv2.fillPoly(ind,[p.astype(np.int32)],255)
IND=cv2.GaussianBlur(cv2.resize(ind,(ZW,ZH)),(0,0),2).astype(np.float32)/255
low=(ZS<7.0)&(LA>22.75)&(LA<24.75)&(lon>68.75)&(IND>.5);low=cv2.morphologyEx(low.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));n_,lb,st_,_c=cv2.connectedComponentsWithStats(cv2.resize(low,(ZW//3,ZH//3),interpolation=cv2.INTER_NEAREST));_i=1+int(st_[1:,4].argmax());RN=cv2.resize((lb==_i).astype(np.uint8),(ZW,ZH),interpolation=cv2.INTER_NEAREST).astype(np.float32);RN=cv2.GaussianBlur(RN,(0,0),3)
rg=np.random.default_rng(3);ns=cv2.GaussianBlur(rg.normal(size=(ZH,ZW)).astype(np.float32),(0,0),5);ns/=ns.std();n2=cv2.GaussianBlur(rg.normal(size=(ZH//4,ZW//4)).astype(np.float32),(0,0),7);n2=cv2.resize(n2/n2.std(),(ZW,ZH))
SALT=np.float32([244,238,232])*(1+.035*ns[...,None])*(1-.10*np.clip(n2+.2,0,1)[...,None]);core=np.exp(-(((lon-69.95)/1.05)**2+((LA-23.86)/.42)**2)**1.6);wh=(RN*(.30+.70*np.clip(core*1.25,0,1)))[...,None]
DRY=TX*(1-wh*.94)+SALT*wh*.94;sea=np.clip((-ZS-2)/6,0,1)[...,None];DRY=DRY*(1-sea*.8)+np.float32([150,92,24])*sea*.8
WATER=np.float32([176,124,36])*(1+.02*ns[...,None])*(1-.16*np.clip(n2,0,1)[...,None]);ORD=np.clip((ZS+1.5)/8.5+.10*n2,0.02,.98)
def water(l):k=np.clip((l*1.12-ORD)/.07,0,1)*RN;return k
def tex(l,soft=1.):k=water(l)[...,None]*.93*soft;return (DRY*(1-k)+WATER*k).clip(0,255).astype(np.uint8)
Zp=cv2.resize(cv2.GaussianBlur(np.maximum(Z0,0),(0,0),2.2),(ZW//2,ZH//2),interpolation=cv2.INTER_AREA);ex=10/280.
gy,gx=np.gradient(cv2.resize(cv2.GaussianBlur(np.maximum(Z0,0),(0,0),2.),(ZW,ZH))*ex*1.6);SHD=np.clip((1-gx*.6-gy*.5)/np.sqrt(1+gx*gx+gy*gy),.45,1.35)[...,None];DRY=DRY*SHD
T3=P3(Zp,tex(0)[:ZH//2*2,:ZW//2*2],ex)
def lp2(lo,la):x,y=px('kh10',lo,la);return x/2,y/2
_mc={}
def mips(l):
    k=round(l,2)
    if k not in _mc:
        if len(_mc)>3:_mc.clear()
        a=tex(k)[:T3.h*2,:T3.w*2];_mc[k]=[np.ascontiguousarray(a if i==0 else cv2.resize(a,(T3.w*2>>i,T3.h*2>>i),interpolation=cv2.INTER_AREA)) for i in range(3)]
    return _mc[k]
def v3(t,l,*k):                                          # k = (t, lon, lat, angle, distance, height, focal, horizon)
    lo,la,a,d,h,f,ho=K(t,*k);x,y=lp2(lo,la);T3.T=mips(l);a=math.radians(a);return T3.view(x+d*math.cos(a),y+d*math.sin(a),h,x,y,f,ho)
# ---------- standing on the salt ----------
def _salt(n=1024,k=17):
    r=np.random.default_rng(6);P=np.array([((i+.5+.62*(r.random()-.5))/k,(j+.5+.62*(r.random()-.5))/k) for i in range(k) for j in range(k)]);Y,X=np.mgrid[0:n,0:n].astype(np.float32)/n;d1=np.full((n,n),9.,np.float32);d2=d1.copy()
    for p in P:
        dx=np.abs(X-p[0]);dx=np.minimum(dx,1-dx);dy=np.abs(Y-p[1]);dy=np.minimum(dy,1-dy);d=np.sqrt(dx*dx+dy*dy);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));d1=np.where(m,d,d1)
    e=(d2-d1)*k;ridge=np.exp(-(e/.10)**2);return ridge.astype(np.float32),cv2.GaussianBlur(np.pad(r.normal(size=(n,n)).astype(np.float32),16,mode='wrap'),(0,0),1.6)[16:-16,16:-16]*3
RI,GN=_salt();HZ_=860;_Y,_X=np.mgrid[0:H,0:W].astype(np.float32);_d=np.maximum(1.5,_Y-HZ_);_ZZ=620./_d;_XX=(_X-W/2)*_ZZ/900.
SKD=(np.float32([206,128,44]),np.float32([246,222,190]));SKM=(np.float32([112,92,78]),np.float32([176,164,152]));SKS=(np.float32([150,96,110]),np.float32([110,180,255]))
def camel(c,q=1.,ph=0.,col=(196,142,88)):
    dk=tuple(int(v*.72) for v in col);c.set_line_cap(1);c.set_line_join(1)
    for i,(x,s) in enumerate(((-62,0),(-40,1),(44,1),(64,0))):
        a=.20*math.sin(ph+(0,math.pi,.6,math.pi+.6)[i]);k=(x+70*math.sin(a),-70);path(c,[(x,-130),k,(k[0]+46*math.sin(a*.5-.05),0)]);c.set_line_width(17);rgb(c,dk if s else col,1);c.stroke()
    c.new_path();c.move_to(-86,-140);c.curve_to(-92,-190,-40,-196,-28,-206);c.curve_to(-10,-262,22,-262,34,-206);c.curve_to(60,-196,84,-186,86,-156);c.curve_to(120,-146,122,-200,128,-236);c.curve_to(130,-262,158,-266,182,-250);c.curve_to(196,-240,190,-226,170,-228);c.curve_to(150,-226,152,-206,148,-176);c.curve_to(142,-120,100,-112,70,-118);c.curve_to(20,-104,-40,-106,-70,-118);c.close_path();rgb(c,col,1);c.fill()
    path(c,[(-86,-150),(-100,-104)]);c.set_line_width(6);rgb(c,dk,1);c.stroke();path(c,[(-34,-206),(38,-206),(46,-150),(-42,-150)],True);rgb(c,(214,46,90),1);c.fill();path(c,[(-38,-172),(42,-172)]);c.set_line_width(7);rgb(c,(255,204,60),1);c.stroke()
    c.new_path();c.arc(4,-300,17,0,7);rgb(c,(124,80,54),1);c.fill();path(c,[(-16,-286),(24,-286),(26,-226),(-18,-226)],True);rgb(c,WH,1);c.fill();c.new_path();c.arc(4,-310,19,math.pi,0);rgb(c,(240,110,40),1);c.fill();c.new_path();c.arc(172,-246,3.5,0,7);rgb(c,(30,20,16),1);c.fill()
def flam(c,t,i):
    c.set_line_cap(1);dn=math.sin(t*1.3+i*2.1)>.25;[(path(c,[(x,-60),(x+(4 if x>0 else 0),0)]),c.set_line_width(4),rgb(c,(226,96,120),1),c.stroke()) for x in(-5,7)];c.save();c.translate(0,-80);c.scale(1,.62);c.new_path();c.arc(0,0,36,0,7);c.restore();rgb(c,(255,176,190),1);c.fill();path(c,[(-30,-84),(-54,-70),(-24,-66)],True);rgb(c,(236,84,110),1);c.fill();c.new_path();c.move_to(26,-88)
    if dn:c.curve_to(60,-120,64,-60,52,-22);hx,hy=52,-22
    else:c.curve_to(64,-110,18,-140,40,-172);hx,hy=40,-172
    c.set_line_width(9);rgb(c,(255,176,190),1);c.stroke();c.new_path();c.arc(hx,hy,8,0,7);c.fill();path(c,[(hx+6,hy-3),(hx+22,hy+8),(hx+4,hy+6)],True);rgb(c,(40,30,34),1);c.fill()
def ground(t,w=0.,storm_=0.,hot=0.,mv=1.,things=('camel',),al=1.,night_=0.):   # w = how much water covers the salt
    k=np.clip(np.linspace(0,H/HZ_,H),0,1)[:,None]**1.2;top=SKD[0]*(1-storm_)+SKM[0]*storm_;bot=SKD[1]*(1-storm_)+SKM[1]*storm_;top=top*(1-hot)+SKS[0]*hot;bot=bot*(1-hot)+SKS[1]*hot;sky=(top*(1-k)+bot*k)
    U=(_XX*1.05+.13);V=(_ZZ*1.05+t*.10*mv);u=np.mod(U*1024*.42,1023);v=np.mod(V*1024*.42,1023);r=cv2.remap(RI,u,v,cv2.INTER_LINEAR);g=cv2.remap(GN,u,v,cv2.INTER_LINEAR);fa=np.clip((_Y-HZ_)/230,0,1);r=r*fa;g=g*fa
    base=np.float32([250,240,232])*(1-hot)+np.float32([206,226,255])*hot;base=base*(1-.42*storm_);gd=base*(.86+.10*fa+.045*g)[...,None];gd=gd*(1-.02)+0;hi=np.clip(r*1.0,0,1)[...,None];sh=np.roll(r,(7,5),(0,1))[...,None];gd=gd*(1-.30*sh)*(1-hi)+np.minimum(255,base*1.06)*hi
    if w>0:
        refl=np.clip(2*HZ_-np.arange(H),0,H-1).astype(int);rs=np.broadcast_to(sky[refl][:,None,:],(H,W,3)).astype(np.float32);rp=np.sin(_ZZ*160+_XX*34+t*3.1)*np.sin(_XX*120-t*2+_ZZ*40);rs=rs*np.float32([.92,.84,.70])*(1+.05*rp*fa)[...,None]+np.float32([20,8,0]);dp=np.clip((w*1.25-(.10+.5*(1-r)*0+.35*(.5+.5*np.sin(U*7+3)*np.sin(V*5)))-r*.28)/.18,0,1)[...,None]*min(1,w*3);gd=gd*(1-dp*.88)+rs*dp*.88
    f=np.empty((H,W,4),np.uint8);im=np.where((_Y<HZ_)[...,None],np.broadcast_to(sky[:,None],(H,W,3)),gd);hz=np.exp(-((_Y-HZ_)/26)**2)[...,None]*.5;im=im*(1-hz)+bot*hz;f[...,:3]=im.clip(0,255);f[...,3]=255;c=ctx(f)
    if storm_<.6:
        a=1-storm_;sx,sy=W*.78,mix(560,690,hot);g_=C.RadialGradient(sx,sy,10,sx,sy,330+140*hot);g_.add_color_stop_rgba(0,1,1,.92,a);g_.add_color_stop_rgba(.16,1,.95,.7,.85*a);g_.add_color_stop_rgba(.3,1,.86,.5,.30*a);g_.add_color_stop_rgba(1,1,.8,.4,0);c.set_source(g_);c.paint()
    path(c,[(-5,HZ_+2)]+[(x,HZ_-14-13*math.sin(x/97.)-7*math.sin(x/41.+1)) for x in range(-5,W+30,12)]+[(W+5,HZ_+2)],True);rgb(c,(150,128,112) if storm_<.5 else (92,92,98),.65);c.fill()
    if storm_>.05:
        for i in range(5):cloud(c,(i*280-90+t*22)%(W+360)-180,540+70*(i%2),1.5*storm_,1)
    def both(fn,x,y,q):
        if w>.25:c.save();c.translate(x,y+4);c.scale(q,-q*.9);c.push_group();fn();c.pop_group_to_source();c.paint_with_alpha(.42*min(1,w));c.restore()
        else:c.save();c.translate(x,y);c.scale(q,q*.16);c.new_path();c.arc(0,0,110,0,7);rgb(c,(90,80,86),.28);c.fill();c.restore()
        c.save();c.translate(x,y);c.scale(q,q);fn();c.restore()
    if 'camel' in things:
        for i,(x,y,q) in enumerate(((230,1190,1.15),(-60,1165,1.02),(-330,1145,.95))):both(lambda:camel(c,1,t*4.6+i,(196-14*i,142-10*i,88-6*i)),x+110*t%2600*0+x*0+((t*62)%1500)*mv*0+(t%30)*0+0+cam_x[0]*.8,y,q)
    if 'flam' in things:
        for i,(x,y,q) in enumerate(((180,1120,.9),(330,1240,1.25),(560,1100,.8),(720,1300,1.5),(900,1150,1.0),(90,1390,1.7),(470,1440,1.8))):both(lambda:flam(c,t,i),x+6*math.sin(t+i),y,q)
    return f,c
cam_x=[0.]
def flash(f,t,a,d=.16):
    if a<=t<a+d:k=1-(t-a)/d;f[...,:3]=(f[...,:3]*(1-k*.8)+255*k*.8).astype(np.uint8)
    return np.ascontiguousarray(f)
# ---------- scenes ----------
def A(t):
    cam_x[0]=60+t*70
    if 2.7<=t<3.95:v=v3(t,0.,(2.7,70.05,23.85,118,330,120,1250,600),(3.95,70.1,23.86,96,250,85,1250,640));f=v.draw(hz=(900,2600));c=ctx(f);hl(c,'WHITE DESERT',138,t,2.75,3.95,YE,y=300);return f,c
    if t<3.95:f,c=ground(t);hl(c,'NOT SNOW...',150,t,.05,1.08,CYN,y=290);hl(c,"IT'S SALT!",185,t,1.14,2.6,YE,y=300);hl(c,'WHITE DESERT',138,t,2.75,3.95,YE,y=300);return f,c
    if t<7.6:
        w=S(t,4.0,5.2);f,c=ground(t,w,0,0,.3,('flam',) if t>4.7 else ());hl(c,'A FEW MONTHS EARLIER',90,t,4.05,5.5,CYN,y=290);hl(c,'ALL WATER!',175,t,5.75,7.6,WB,y=300);return f,c
    n=int((t-7.6)/.45);w=(n+1)%2;f,c=ground(t,float(w),0,0,.3,('flam',) if w else ('camel',));f=flash(f,t,7.6+n*.45);c=ctx(f);hl(c,'EVERY YEAR!',170,t,7.75,9.4,YE,y=300);return f,c
def B_(t):
    if t<11.95:
        cam=dive(t,9.4,11.5,(79,21),(70.0,23.6),40,250,(0,24),(0,-3),1.02);f=paint(cam,[BA,L9],al=[1,lz(cam,60,130)],fog=.3);c=ctx(f);a=1-S(t,11.0,11.6)*.6;area(c,cam,B['INDIA'],YL,.05*a,6,1);area(c,cam,B['GUJARAT'],OG,.16*a,5,a);hl(c,'GUJARAT',170,t,9.6,10.95,OG,y=280);hl(c,'RANN OF KUTCH',134,t,11.05,11.95,YE,y=280);return f,c
    v=v3(t,0.,(11.95,69.95,23.85,100,420,150,1250,560),(14.85,70.1,23.85,70,330,120,1250,590));f=v.draw(hz=(900,2600));c=ctx(f);label2(c,"ONE OF THE WORLD'S|LARGEST SALT DESERTS",88,W/2,300,t,12.1,14.8,YE);return f,c
def lay3(c,v,s,q,lo,la,t,a,b=99,h=0):x,y=lp2(lo,la);X,Y,_=v(x,y,h);lay(c,s,q,X,Y,t,a,b,-2)
def bt(c,v,lo,la,q,t,d=1):x,y=lp2(lo,la);X,Y,s=v(x,y,0,0);boat(c,X,Y,q*v.f/s*.0045*100/ max(1,1),t,d) if False else boat(c,X,Y,q,t,d)
def Cc(t):
    l=S(t,15.2,17.4)*(1-S(t,21.9,26.0));v=v3(t,l,(14.85,69.7,23.55,112,640,330,1250,420),(19.6,69.9,23.65,96,560,290,1250,440),(24.2,70.0,23.75,84,470,220,1250,480),(27.75,70.0,23.85,76,350,140,1250,560));f=v.draw(hz=(1100,3000));c=ctx(f)
    if 17.0<t<22.3:
        a=S(t,17.0,17.5)*(1-S(t,21.3,21.9))
        for i,(lo,la,q) in enumerate(((69.75,23.98,.42),(70.62,23.72,.5),(69.25,23.90,.5))):bt(c,v,lo+.03*(t-17),la,q*a,t)
    label2(c,'THOUSANDS OF|YEARS AGO',126,W/2,290,t,14.95,16.3,CYN);hl(c,'THIS WAS THE SEA!',118,t,16.5,18.2,WB,y=270);hl(c,'ARABIAN SEA',140,t,18.3,19.7,CYN,y=270)
    u=S(t,19.8,20.6)*(1-S(t,23.6,24.2))
    if u>0:
        for i,(lo,la) in enumerate(((69.3,23.75),(69.95,23.62),(70.6,23.85))):x,y=lp2(lo,la);X,Y,_=v(x,y,0);b=26*math.sin(t*5+i);arrow(c,(X,Y+30+b),(X,Y-190*u+b),YE,30,u)
    hl(c,'THE LAND ROSE UP',118,t,19.85,21.8,YE,y=270);hl(c,'SEA CUT OFF',150,t,21.95,24.3,OG,y=270);hl(c,'WATER DRIED...',134,t,24.5,25.7,CYN,y=270);label2(c,'BUT THE SALT|STAYED!',148,W/2,290,t,25.85,27.75,YE);return f,c
def Dd(t):
    if t<31.3:w=S(t,29.0,31.0);f,c=ground(t,w,min(1,S(t,27.7,28.3)),0,.25,());rain(c,t,-60,W+60,.95,n=430,sl=.16);hl(c,'EVERY MONSOON',132,t,28.0,29.5,CYN,y=290);hl(c,'WATER COMES BACK',116,t,29.65,31.3,WB,y=290);return f,c
    l=S(t,31.3,33.2);v=v3(t,l,(31.3,69.95,23.85,64,420,190,1250,500),(34.15,70.0,23.85,48,360,150,1250,540));f=v.draw(hz=(900,2600));c=ctx(f);label2(c,'DESERT BECOMES|A GIANT LAKE!',116,W/2,290,t,31.95,34.15,WB);return f,c
def Ee(t):
    hot=S(t,34.15,34.8);w=1-S(t,34.7,36.9);f,c=ground(t,w,0,hot*(1-S(t,36.8,37.8)*.75),.25,())
    if 34.8<t<37.4:
        a=S(t,34.8,35.3)*(1-S(t,36.8,37.4))
        for i in range(16):
            x=(i*71+30)%W;y=1000+((i*131)%800);u=((t*.7+i*.37)%1.);X=x+16*math.sin(t*4+i+u*6);path(c,[(X+14*math.sin(j*.9+t*5+i),y-u*300-j*16) for j in range(9)]);c.set_line_width(9);rgb(c,WH,.42*a*math.sin(math.pi*u));c.stroke()
    if t>37.2:
        for i in range(46):
            a=RD[i];x=a[0]*W;y=940+a[1]*900;p=max(0,math.sin(t*4.5+i*2.4))**5;q=(8+26*a[1])*p
            if q>1:path(c,[(x-q,y),(x-q*.16,y-q*.16),(x,y-q),(x+q*.16,y-q*.16),(x+q,y),(x+q*.16,y+q*.16),(x,y+q),(x-q*.16,y+q*.16)],True);rgb(c,WH,.95);c.fill()
    hl(c,'SUN DRIES IT UP',122,t,34.45,36.45,OG,y=290);hl(c,'SHINING SALT!',146,t,36.85,39.65,YE,y=290);return f,c
# ---------- old city, built as real 3D blocks ----------
def _city():
    r=np.random.default_rng(11);h_,w_=900,1100;Z=np.zeros((h_,w_),np.float32);T_=np.empty((h_,w_,3),np.float32);T_[:]=(118,164,206);nz_=cv2.GaussianBlur(r.normal(size=(h_,w_)).astype(np.float32),(0,0),14);nz_/=nz_.std();n1=r.normal(size=(h_,w_)).astype(np.float32);T_*=(1+.05*nz_+.03*n1)[...,None];Z+=nz_*1.0
    def wall(x0,y0,x1,y1,h=16,w=12,b=0):
        for a in((x0,y0,x1,y0+w),(x0,y1-w,x1,y1),(x0,y0,x0+w,y1),(x1-w,y0,x1,y1)):Z[a[1]:a[3],a[0]:a[2]]=b+h+r.normal(size=(a[3]-a[1],a[2]-a[0]))*.6;T_[a[1]:a[3],a[0]:a[2]]=(126,176,220)
        for k in range(x0,x1-30,74):Z[y0-6:y0+w+6,k:k+22]=b+h+6;Z[y1-w-6:y1+6,k:k+22]=b+h+6
    def houses(x0,y0,x1,y1,b,sx,sy):
        for y in range(y0,y1-sy+1,sy+9):
            for x in range(x0,x1-sx+1,sx+8):
                h=b+9+r.random()*9;Z[y:y+sy,x:x+sx]=h;c_=np.float32((112,158,200))*(.86+.3*r.random());T_[y:y+sy,x:x+sx]=c_
                if r.random()<.6:Z[y+7:y+sy-7,x+7:x+sx-7]=b+2;T_[y+7:y+sy-7,x+7:x+sx-7]=c_*.72
    wall(170,120,930,760,17,14);houses(560,150,905,735,0,44,34);Z[330:745,190:545]+=0;houses(200,150,530,330,4,40,30)
    Z[400:640,230:480]=26;T_[400:640,230:480]=(120,170,214);wall(230,400,480,640,24,14,26);houses(256,430,455,615,26,38,30)
    for a in((60,180,140,430),(60,470,140,700),(230,790,520,860),(560,790,860,860),(960,200,1040,560)):Z[a[1]-9:a[3]+9,a[0]-9:a[2]+9]=9;T_[a[1]-9:a[3]+9,a[0]-9:a[2]+9]=(130,180,222);Z[a[1]:a[3],a[0]:a[2]]=-14;T_[a[1]:a[3],a[0]:a[2]]=(190,140,40)
    Zb=cv2.GaussianBlur(Z,(0,0),.7);gy_,gx_=np.gradient(Zb);s=np.clip((1-gx_*.55-gy_*.5)/np.sqrt(1+gx_**2+gy_**2)*1.05,.38,1.5);wat=Z<-12;s[wat]=1.;return Zb,cv2.resize((T_*s[...,None]).clip(0,255).astype(np.uint8),(w_*2,h_*2),interpolation=cv2.INTER_CUBIC)
CZ,CT=_city();CY=P3(CZ,CT,1.7)
KH=(70.24,23.88)
def Ff(t):
    if t<43.45:
        cam=dive(t,39.65,42.9,(70.0,23.7),KH,230,1500,(24,10),(0,0),1.01);f=paint(cam,[BA,L9,L12,L14],al=[1,1,lz(cam,300,560),lz(cam,1300,2600)],fog=.2);c=ctx(f);x,y,_=cam(*KH);p=pop(t,40.1);k=1+.08*math.sin(t*6);r_=mix(110,330,S(t,40.2,42.9))*k*p
        if p>.05:
            c.save();c.new_path();c.arc(x,y,r_,0,7);c.set_line_width(14);rgb(c,YE,1-S(t,42.4,43.2));c.stroke();c.restore()
        hl(c,'AN ISLAND HERE...',120,t,41.1,42.15,CYN,y=280);hl(c,'HIDES A SECRET',130,t,42.25,43.45,YE,y=280);return f,c
    a,d,h,ff,ho=K(t,(43.45,128,900,520,1250,420),(46.65,96,700,330,1250,480));a=math.radians(a);v=CY.view(520+d*math.cos(a),470+d*math.sin(a),h,520,470,ff,ho);f=v.draw(hz=(1100,2600));c=ctx(f);label2(c,'5,000 YEAR|OLD CITY',150,W/2,300,t,43.6,45.45,YE);hl(c,'DHOLAVIRA',180,t,45.6,46.65,OG,y=300);return f,c
def Fb(t):
    v=v3(t,1.,(46.65,70.28,23.86,118,300,110,1250,560),(50.8,70.30,23.87,92,215,70,1250,610));f=v.draw(hz=(700,2200));c=ctx(f)
    for i,(lo,la,q,s) in enumerate(((69.92,23.84,.75,.030),(70.12,23.70,1.15,.036),(70.62,23.80,.8,-.03),(70.45,23.66,1.3,.03))):bt(c,v,lo+s*(t-46.6),la,q*pop(t,46.8+.2*i),t,1 if s>0 else -1)
    lay3(c,v,'Dholavira',70,70.22,23.90,t,46.8,99,260);label2(c,'IN THOSE DAYS...',104,W/2,290,t,46.8,48.9,CYN);label2(c,'BOATS SAILED|HERE?',146,W/2,300,t,49.2,50.8,YE);return f,c
def G(t):
    cam_x[0]=(-420+(t-53.9)*330) if t<55.6 else 300+(t-55.6)*60
    if t<55.6:
        w=1-S(t,52.6,54.6);f,c=ground(t,w,0,.35*S(t,52.4,53.2)*(1-S(t,54.2,55.2)),.4,('flam',) if t<52.62 else ('camel',) if t>53.9 else ());hl(c,'IMAGINE...',160,t,50.95,51.75,CYN,y=290);hl(c,'A LAKE',190,t,52.0,53.3,WB,y=300);label2(c,'THAT BECOMES|A DESERT!',140,W/2,310,t,53.5,55.6,YE);return f,c
    f1,_=ground(t,1.,0,0,.3,('flam',));f2,_=ground(t,0.,0,0,.3,('camel',));e=int(mix(0,W/2,S(t,55.6,56.1)));f=f2.copy();f[:,:e]=f1[:,:e];f=np.ascontiguousarray(f);c=ctx(f);c.rectangle(e-6,0,12,H);rgb(c,WH,1);c.fill();label2(c,'WHEN WOULD|YOU GO?',150,W/2,310,t,55.75,99,YE);glow(c,'WATER',86,W*.25,1560,t,56.2,99,WB,-2);glow(c,'SALT',86,W*.75,1560,t,56.2,99,YE,-2);return f,c
def gr(a,g=.80,s=1.15):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);return (l+(f-l)*s).clip(0,255).astype(np.uint8)
L9=Lay(tex(0),68.0,25.0,N10/360,200);_e=lambda n,fe:Lay(gr(cv2.imread(M+n+'.png'),1.30,1.0).__mul__(.86).astype(np.uint8),m2l(n)[0],lat(n,0),m2l(n)[2]/360,fe);L12,L14=_e('k12',300),_e('kd14',300)
CUT=[9.4,14.85,27.75,34.15,39.65,46.65,50.8]
SCN=[A,B_,Cc,Dd,Ee,Ff,Fb,G]
