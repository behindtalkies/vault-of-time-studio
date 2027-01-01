import size;size.tall(62.2)
from land3d import *
from g3d import *
M=KIT+'data/s9maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};RM={q['n']:q for q in json.load(open(KIT+'data/s4maps/meta.json'))};CYN,HOT,ROAD=(60,210,255),(255,120,40),(255,214,60);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
ST=[('Srinagar',74.80,34.08),('',75.13,33.73),('',75.15,33.59),('',75.20,33.43),('',75.24,33.25),('',75.28,33.04),('',75.14,32.92),('Jammu',74.87,32.73),('',75.52,32.37),('',75.65,32.27),('',75.58,31.33),('Ludhiana',75.86,30.90),('Ambala',76.78,30.38),('',76.99,29.69),('',76.97,29.39),('Delhi',77.21,28.65),('',77.67,27.49),('Agra',78.01,27.18),('',77.89,26.70),('',78.0,26.5),('Gwalior',78.18,26.22),('Jhansi',78.58,25.45),('',78.42,24.69),('',78.75,23.84),('',79.19,22.95),('',79.60,22.60),('',79.54,22.09),('Pench',79.37,21.60),('Nagpur',79.09,21.15),('',78.84,20.55),('',78.53,19.67),('',78.34,19.10),('',78.34,18.32),('Hyderabad',78.47,17.39),('',78.14,16.77),('Kurnool',78.04,15.83),('',77.60,14.68),('',77.73,13.43),('Bengaluru',77.59,12.97),('',77.83,12.74),('',78.21,12.53),('',78.16,12.13),('Salem',78.15,11.66),('',78.17,11.22),('',78.08,10.96),('',77.98,10.36),('Madurai',78.12,9.93),('',77.96,9.57),('',77.87,9.17),('',77.75,8.73),('',77.66,8.49),('',77.53,8.25),('',77.43,8.18),('Kanyakumari',77.545,8.085)]
_e=json.load(open(KIT+'data/s2maps/meta.json'));_e=[q for q in _e if q['n']=='e9'][0];_i=cv2.imread(KIT+'data/s2maps/e9.png').astype(np.float32);_i=255*(_i/255)**.66;_l=_i.mean(2,keepdims=True);E9=Lay((_l+(_i-_l)*1.3).clip(0,255).astype(np.uint8),_e['x0']/(512*256)*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*_e['y0']/(512*256))))),512*256/360,120);match(E9,BA,None,1.0,90)
def smo(P,n=8):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for a,b,c_,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n):w=i/n;o.append(tuple(.5*((2*b)+(c_-a)*w+(2*a-5*b+4*c_-d)*w*w+(-a+3*b-3*c_+d)*w**3)))
    return o+[tuple(P[-1])]
RT=smo([q[1:] for q in ST]);PL={n:(a,b) for n,a,b in ST if n}
def road(c,q,w=14,t=0,al=1.,hd=False):
    if len(q)<2 or al<=0:return
    gline(c,q,ROAD,w,al);path(c,q);c.set_dash((26,44),-t*190);c.set_line_cap(1);c.set_line_width(w*.34);rgb(c,(120,60,0),.8*al);c.stroke();c.set_dash([])
    if hd:x,y=q[-1];g=C.RadialGradient(x,y,2,x,y,w*4);g.add_color_stop_rgba(0,1,1,1,.95*al);g.add_color_stop_rgba(1,1,.8,.2,0);c.set_source(g);c.new_path();c.arc(x,y,w*4,0,7);c.fill()
tg=lambda c,cam,s,p,t,a,b,col=YE,q=62,h=130,dx=0:tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
def HOOK(t):
    cam=zc(t,(0,82.2,24.6,35,6,0),(3.9,81.9,24.4,37,8,0),(4.9,79.5,27.0,60,14,-2),(6.2,75.4,33.9,230,24,0),(7.3,74.9,34.25,420,30,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.06,6,.85);q=[cam(*p)[:2] for p in RT if t<5.95 or p[1]>30.5];u=S(t,.15,1.9);road(c,part(q,u),16,t,1,t<2.2);tg(c,cam,'Kashmir',PL['Srinagar'],t,.1,4.9,CYN,66,90,-150);tg(c,cam,'Kanyakumari',PL['Kanyakumari'],t,1.0,4.9,CYN,66,110,-190)
    tg(c,cam,'Srinagar',PL['Srinagar'],t,5.6,99,YE,70,170)
    hl(c,'JUST 1 ROAD!',170,t,1.45,2.75,YE,y=230);hl(c,'NH 44: ~4,000 KM',116,t,2.85,4.6,HOT,y=215);label2(c,'THE WHOLE TRIP|IN 1 MINUTE',124,W/2,250,t,4.8,7.1,WH);return f,c
# ---------- real mountains between Srinagar and Jammu
def pxy(n):m=QM[n];N=256*2**m['z'];return lambda lo,la:((lo+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-m['y0'])
def grd(a,g=.58,s=1.45):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);f=l+(f-l)*s;return f*np.float32((.9,1.05,1.0))
def hmap(n,sg=1.6):z=np.load(M+n+'.npz')['z'].astype(np.float32);return cv2.GaussianBlur(cv2.medianBlur(z,3),(0,0),sg)
def tex(img,z,zs,k=2,g=.58,snow=None,water=None):
    f=cv2.resize(grd(cv2.imread(M+img+'.png'),g).clip(0,255),(z.shape[1]*k,z.shape[0]*k),interpolation=cv2.INTER_CUBIC);Z=cv2.resize(z,(f.shape[1],f.shape[0]))
    if snow:w=S_(Z,*snow)[...,None];f=f*(1-w)+np.float32((252,246,240))*w
    gy,gx=np.gradient(Z*zs/k);sh=np.clip((1-gx*1.1-gy*1.2)/np.sqrt(1+(gx*1.5)**2+(gy*1.5)**2),.42,1.4)[...,None];f=f*(.42+.60*sh)
    if water is not None:w=cv2.GaussianBlur((Z<water).astype(np.float32),(0,0),1.5)[...,None];f=f*(1-w)+np.float32((168,104,24))*w
    return f.clip(0,255).astype(np.uint8)
def S_(x,a,b):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def lv(L,t,*k):
    x,y,a,d,h,f,ho=K(t,*k);a=math.radians(a);return L.view(x+d*math.cos(a),y+d*math.sin(a),L.H(x,y)*L.zs+h,x,y,f,ho)
zj=np.load(M+'kh11.npz')['z'].astype(np.float32);zj=cv2.GaussianBlur(cv2.medianBlur(cv2.resize(zj,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),3),(0,0),1.5);JK=P3(zj,tex('k11',zj,.022,2,.55,(2700,3600)),.022,haze=(232,218,204),sky=((176,114,54),(238,224,206)));PJ_=pxy('kh11');PJ=lambda lo,la:tuple(k*.5 for k in PJ_(lo,la));RJ=[PJ(*p) for p in RT if p[1]>32.8]
def rl(c,v,P,t,w=16,up=40):
    for q in v.line([tuple(p) for p in P],up,slack=1.2):
        d=sum(a[2] for a in q)/len(q);road(c,[a[:2] for a in q],clip(w*300/d,6,26),t)
def HIMA(t):
    x0,y0=PJ(74.83,34.05);x1,y1=PJ(75.16,33.56);v=lv(JK,t,(7.3,x0,y0,-72,300,150,1150,760),(8.9,x0+20,y0+50,-76,290,120,1150,800),(10.9,x1,y1,-80,260,105,1150,820));f=v.draw(hz=(600,1700));c=ctx(f);rl(c,v,RJ,t)
    p=v(x0,y0,30);tag3d(c,lambda *_:p,'SRINAGAR',(0,0,0),t,7.35,9.3,YE,76,190) if p else None;label2(c,'START:|SRINAGAR',140,W/2,265,t,7.4,8.85,YE);label2(c,'A WALL OF|MOUNTAINS',150,W/2,265,t,9.1,10.8,CYN);return f,c
# ---------- mountain with a tunnel mouth, then inside
ASP,LINE_=(64,66,72),(236,238,240)
def strip(m,x0,x1,y,w=11,z=0,n=40,zf=None,side=None):       # road along x, with lane marks
    xs=np.linspace(x0,x1,n+1);zf=zf or (lambda x:z)
    for a,b in zip(xs,xs[1:]):
        za,zb=zf(a),zf(b);m.quad((a,y-w/2,za),(b,y-w/2,zb),(b,y+w/2,zb),(a,y+w/2,za),ASP)
        for e in(-w/2+.5,w/2-.5,0):m.quad((a,y+e-.1,za+.03),(b,y+e-.1,zb+.03),(b,y+e+.1,zb+.03),(a,y+e+.1,za+.03),LINE_ if e else (250,200,60))
        for e in(-w/4,w/4):q=(a+b)/2;zq=(za+zb)/2;m.quad((a,y+e-.07,za+.03),(a+(b-a)*.5,y+e-.07,zq+.03),(a+(b-a)*.5,y+e+.07,zq+.03),(a,y+e+.07,za+.03),LINE_)
def mount():
    m=Mesh();g=np.random.default_rng(5)
    def f(X,Y):
        r=np.clip((X-2)/46,0,1)**.8;h=r*(44+22*np.sin(Y*.045+1)+12*np.sin(Y*.11+X*.05))+np.clip((X-40)/60,0,1)*50*(1+.3*np.sin(Y*.03+2));h=np.where(np.abs(Y)<20,np.maximum(h,(10.6-np.clip((np.abs(Y)-9)*.35,0,4))*np.clip((X-1.0)/3.0,0,1)),h);return np.where((np.abs(Y)<8.5)&(X<2.6),0,h)-.15
    xs=np.linspace(-70,200,109);ys=np.linspace(-130,130,105);X,Y=np.meshgrid(xs,ys);Z=f(X,Y);P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);ce=T.mean(1);T=T[~((np.abs(ce[:,1])<8.5)&(ce[:,0]>-1)&(ce[:,0]<5.0))];zz=T.mean(1)[:,2]+5*np.sin(T.mean(1)[:,1]*.13);col=np.where((zz>62)[:,None],np.float32((.95,.97,1)),np.where((zz>18)[:,None],np.float32((.50,.45,.38)),np.float32((.40,.50,.30))));m.add(T,col,5)
    strip(m,-70,120,0,11.5,0,76);m.box(121,0,0,1,20,12,(26,24,22));m.box(3.2,0,12.2,1.8,40,.7,(214,208,196))
    an=np.linspace(0,math.pi,17);R0,R1=6.6,8.6
    for q,w in zip(an,an[1:]):
        m.quad((3,R1*math.cos(q),R1*math.sin(q)+1.2),(3,R1*math.cos(w),R1*math.sin(w)+1.2),(3,R0*math.cos(w),R0*math.sin(w)+1.2),(3,R0*math.cos(q),R0*math.sin(q)+1.2),(214,208,196))
        m.quad((3,R0*math.cos(q),R0*math.sin(q)+1.2),(3,R0*math.cos(w),R0*math.sin(w)+1.2),(120,R0*math.cos(w),R0*math.sin(w)+1.2),(120,R0*math.cos(q),R0*math.sin(q)+1.2),(120,110,96))
        m.quad((3,R1*math.cos(q),R1*math.sin(q)+1.2),(3,R1*math.cos(w),R1*math.sin(w)+1.2),(13,R1*math.cos(w),R1*math.sin(w)+1.2),(13,R1*math.cos(q),R1*math.sin(q)+1.2),(196,190,178))
    for q,w in zip(an,an[1:]):m.quad((3.05,R1*math.cos(q),12.2),(3.05,R1*math.cos(w),12.2),(3.05,R1*math.cos(w),R1*math.sin(w)+1.2),(3.05,R1*math.cos(q),R1*math.sin(q)+1.2),(198,190,176),8)
    for s in(-1,1):m.box(4,s*9,-.6,14,7,.72,(150,160,110))
    for s in(-1,1):m.box(8,s*7.6,0,10,2,1.3,(206,200,188));m.box(3.4,s*14,0,1.4,11,12.2,(198,190,176),mat=8)
    for i in range(18):m.box(8+i*6,0,7.1,1.6,.8,.15,(255,236,180),mat=3)
    for i in range(70):
        x,y=-66+g.random()*64,(12+g.random()*90)*(1 if g.random()<.5 else -1);m.cyl(x,y,-.2,.25,1.2,(84,62,44),n=5);[m.cyl(x,y,1+k*1.9,2.1-k*.5,2.8,(int(40+16*g.random()),84,54),n=8,r2=.15,mat=7) for k in range(3)]
    return m.arr()
MT=mount()
def lane(t,x0,x1,z=0,n=8,sp=15,seed=1,w=11.5,zf=None):       # cars on a road along x, left-hand driving
    g=np.random.default_rng(seed);o=[];L=x1-x0
    for i in range(n*2):
        d=1 if i%2 else -1;k=int(g.choice(len(CARS),p=[.24,.13,.13,.12,.10,.08,.08,.12]));ln=(.25 if g.random()<.5 else .75)*w/2;x=(i/2*L/n+g.random()*6+d*sp*(.9+.25*(ln>w*.3))*t)%L+x0;o.append(moved(CARS[k],x,-d*(-ln) if d<0 else -(-ln),(zf(x) if zf else z),0 if d>0 else 180))
    return join(*o)
def inside():
    m=Mesh();a=np.linspace(-.35,math.pi+.35,22);R0=6.4;xs=np.linspace(-20,420,56)
    m.loft([[(x,R0*math.cos(q),R0*math.sin(q)+1.0) for q in a] for x in xs],(150,146,140),8,close=False,us=2,vs=5);strip(m,-20,420,0,10.4,0,90)
    for s in(-1,1):m.box(200,s*5.6,0,440,.9,.35,(190,186,176));m.box(200,s*5.9,2.2,440,.1,.5,(250,200,60))
    for x in range(-14,420,9):[m.box(x,s*2.6,6.5,3.4,.5,.15,(255,242,206),mat=3) for s in(-1,1)]
    return m.arr()
INS=inside();TUNL=dict(DAY,sun=(0,-.2,.98),sunc=(.50,.44,.34),amb=(.52,.48,.42),top=(.10,.09,.08),hor=(.30,.26,.20),fog=.006)
def TUN(t):
    if t<13.3:u=t-10.9;v=V3((-46+u*9,-9+u*2.2,9-u*1.6),(10,1,9),1150,1120);f=v.draw(join(MT,lane(t,-70,40,0,5,13,3)),DAY,t,sb=(-10,0,90),rock=2.);c=ctx(f);label2(c,'NOT OVER|THE TOP...',150,W/2,265,t,11.0,12.25,WH);label2(c,'BUT INSIDE|THE MOUNTAIN!',132,W/2,265,t,12.4,14.95,YE);return f,c
    u=t-13.3;v=V3((10+u*22,2.6,2.3),(70+u*22,1.2,2.2),1000,1000);f=v.draw(join(INS,lane(t,0,300,0,9,17,8,10.4)),TUNL,t,sb=(60+u*22,0,70));c=ctx(f);label2(c,'BUT INSIDE|THE MOUNTAIN!',132,W/2,265,t,12.4,14.95,YE);return f,c
# ---------- Punjab and Haryana: flat fields
def fields():
    m=Mesh();g=np.random.default_rng(9);CO=[(232,204,40),(116,168,66),(238,210,50),(98,146,58),(150,182,84),(226,196,44),(128,172,70)]
    for i in range(-18,40):
        for j in range(-24,24):
            if j in(-1,0):continue
            x,y=i*46,j*34+(14 if j>0 else -14)*0;m.quad((x,y,0),(x+44,y,0),(x+44,y+32,0),(x,y+32,0),CO[g.integers(7)],7)
    grid(m,-2600,3600,-2600,2600,12,(138,164,82),0,-.25);m.box(300,0,-.2,2600,24,.25,(150,150,96));strip(m,-700,1700,0,15,.1,240)
    for x in range(-690,1700,24):[tree(m,x+g.random()*5,s*(13+g.random()*3),1.0+.4*g.random(),int(g.integers(1e6)),(66,126,52)) for s in(-1,1) if g.random()<.55]
    for i in range(30):x,y=g.random()*1300-300,(60+g.random()*380)*(1 if g.random()<.5 else -1);m.box(x,y,0,9,8,4.5,(232,214,188),top=(186,96,72));tree(m,x+9,y+4,1.3,i)
    return m.arr()
FI=fields();CLR=dict(DAY,sun=(-.4,-.5,.66),top=(.20,.46,.84),hor=(.80,.88,.94),fog=.0006)
def FLAT(t):
    u=t-15.1;v=V3((-120+u*26,-26+u*3.5,mix(34,17,S(t,15.1,17.5))),(10+u*26,8,2),1150,1010);f=v.draw(join(FI,lane(t,-300,420,.1,22,17,4,15)),CLR,t,sb=(-20+u*26,0,150));c=ctx(f);label2(c,'AND SUDDENLY...|ALL FLAT!',132,W/2,260,t,15.3,17.85,YE);label2(c,'PUNJAB &|HARYANA',160,W/2,270,t,18.05,19.65,GR);return f,c
def DELHI(t):
    cam=zc(t,(19.6,76.9,30.0,300,20,0),(21.0,77.5,28.5,340,18,2));f=paint(cam,[BA,E9],al=[1,1],fog=.35);c=ctx(f);q=[cam(*p)[:2] for p in RT];i=int(len(q)*.27);road(c,part(q,mix(.24,.33,S(t,19.6,20.9))),20,t,1,True);tg(c,cam,'DELHI',PL['Delhi'],t,19.8,99,YE,90,190);tg(c,cam,'AGRA',PL['Agra'],t,20.45,99,CYN,70,120);return f,c
def taj():
    m=Mesh();WH_,SH,DK=(246,242,234),(222,216,206),(120,112,110);m.box(0,0,0,150,150,5,(236,230,220),top=(244,240,232));m.box(0,0,5,57,57,22,WH_)
    for s in(-1,1):
        for ax in(0,1):
            for off in(-20,0,20):
                w,h=(13,18) if off==0 else (6,7.5)
                for lv_ in((0,) if off==0 else (0,1)):
                    z=5.3+lv_*10;n=12;a=np.linspace(0,math.pi,n);R_=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(q),h*.62+h*.38*math.sin(q)**.8) for q in a];p=[((off+y,s*28.7,z+k) if ax==0 else (s*28.7,off+y,z+k)) for y,k in R_];m.add([[p[0],p[j],p[j+1]] for j in range(1,len(p)-1)],(150,142,140) if off==0 else (172,164,160))
            if 1:m.box(*((0,s*28.2) if ax==0 else (s*28.2,0)),5,*((18,2) if ax==0 else (2,18)),25,WH_)
    for s in(-1,1):
        for ax in(0,1):
            n=12;a=np.linspace(0,math.pi,n);w,h=13,20;R_=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(q),h*.6+h*.4*math.sin(q)**.8) for q in a];p=[((y,s*29.35,5.3+k) if ax==0 else (s*29.35,y,5.3+k)) for y,k in R_];m.add([[p[0],p[j],p[j+1]] for j in range(1,len(p)-1)],(140,132,132))
    m.cyl(0,0,27,9.8,8,WH_,n=32)
    def dome(x,y,z,r,h):
        P=[(.94,0),(1.03,.14),(1.08,.28),(1.04,.44),(.90,.60),(.66,.76),(.36,.90),(.10,1.0),(.05,1.08),(.02,1.22)];a=np.arange(32)*2*math.pi/32;m.loft([[(x+r*k*math.cos(q),y+r*k*math.sin(q),z+h*u) for q in a] for k,u in P[:8]],WH_);m.cyl(x,y,z+h,.08*r,h*.22,(214,170,70),n=6,r2=.01)
    dome(0,0,35,10.2,24)
    for a in(-1,1):
        for b in(-1,1):
            x,y=a*18.5,b*18.5;[m.cyl(x+4*math.cos(k*.785),y+4*math.sin(k*.785),27,.5,5,WH_,n=6) for k in range(8)];m.cyl(x,y,32,5.0,.8,WH_,n=16);dome(x,y,32.8,4.4,8)
            X,Y=a*68,b*68;m.cyl(X,Y,5,2.9,36,WH_,n=16,r2=2.1);[m.cyl(X,Y,5+h,3.5,.8,SH,n=16) for h in(12,24,35.5)];[m.cyl(X+1.8*math.cos(k*1.05),Y+1.8*math.sin(k*1.05),41,.3,3.4,WH_,n=5) for k in range(6)];dome(X,Y,44.4,2.2,4)
    grid(m,-900,900,-900,900,12,(104,150,74),0,-.1);m.box(0,-210,0,13,250,.25,(70,150,190),mat=6,top=(70,150,190),tmat=6);[m.box(s*11,-210,0,7,250,.2,(226,206,180)) for s in(-1,1)];[m.box(s*40,-210,0,46,250,.12,(96,156,70)) for s in(-1,1)]
    g=np.random.default_rng(2)
    for i in range(18):
        for s in(-1,1):y=-96-i*13;m.cyl(s*17,y,0,.3,1,(84,62,44),n=5);m.ball(s*17,y,5.0,1.5,1.5,4.2,(44,104,54),n=9,m=7,mat=7,j=.15,seed=i)
    for i in range(70):
        a=g.random()*6.28;r=150+g.random()*160;x,y=r*math.cos(a),r*math.sin(a)*.9+30
        if abs(x)>70 or y>90:tree(m,x,y,1.8+g.random(),i,(58,112,50))
    return m.arr()
TAJ=taj();GOLD=dict(sun=(-.62,-.58,.42),sunc=(1.10,.86,.62),amb=(.46,.48,.58),top=(.28,.50,.82),hor=(.96,.84,.72),fog=.0007)
def AGRA(t):
    u=t-20.95;v=V3((34-u*9,-252+u*26,15+u*4),(0,0,27),1200,1120);f=v.draw(TAJ,GOLD,t,sb=(0,-40,150));c=ctx(f);label2(c,'CITY OF THE|TAJ MAHAL',140,W/2,265,t,21.05,22.3,YE);hl(c,'AGRA',240,t,22.35,23.1,YE,y=280);return f,c
# ---------- Chambal ravines
def nz(n,f,seed,o=4):
    g=np.random.default_rng(seed);Z=np.zeros((n,n),np.float32);A=1.
    for i in range(o):k=int(f*2**i)+3;Z+=A*cv2.resize(g.random((k,k)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC);A*=.5
    return Z
def ravine(n=760):
    Y,X=np.mgrid[0:n,0:n].astype(np.float32);rx=380+70*np.sin(Y*.011)+28*np.sin(Y*.027+1);d=np.abs(X-rx);wx,wy=(nz(n,9,1)-1)*40,(nz(n,9,2)-1)*40;a=cv2.remap(nz(n,26,3,3),X+wx,Y+wy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);b=cv2.remap(nz(n,15,4,3),X+wy,Y+wx,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    v1=np.clip(np.abs(a-.875)/.11,0,1);v2=np.clip(np.abs(b-.875)/.10,0,1);fl=S_(d,20,70)*(1-.0*d);far=1-S_(d,230,330);plat=34*fl+3*nz(n,20,5,2);cutd=(1-np.minimum(v1,v2)**.8)*30*far*S_(d,24,80);Z=np.maximum(plat-cutd,0);Z[d<21]=-2;return cv2.GaussianBlur(Z,(0,0),.9).astype(np.float32),d
zc_,_dr=ravine();_k=2;_n=zc_.shape[0]*_k;_Z=cv2.resize(zc_,(_n,_n));_h=np.clip(_Z/36,0,1)[...,None];_f=np.float32((92,138,186))*(1-_h)+np.float32((120,172,208))*_h;_g=(S_(_Z,31,36)*np.clip(cv2.resize(nz(760,30,8,3),(_n,_n))-.55,0,1))[...,None];_f=_f*(1-_g)+np.float32((70,132,104))*_g;gy,gx=np.gradient(_Z/_k*1.15);_s=np.clip((1-gx*1.1-gy*1.2)/np.sqrt(1+(gx*1.5)**2+(gy*1.5)**2),.34,1.4)[...,None];_f=_f*(.38+.64*_s);_w=cv2.GaussianBlur((_Z<-.6).astype(np.float32),(0,0),2)[...,None];_f=_f*(1-_w)+np.float32((150,120,52))*_w
CB=P3(zc_,_f.clip(0,255).astype(np.uint8),1.15,haze=(206,212,226),sky=((176,120,66),(216,218,228)))
def CHAM(t):
    v=lv(CB,t,(23.1,400,330,78,270,190,1100,800),(25.2,350,320,96,240,120,1100,800),(28.45,270,300,122,200,84,1100,800));f=v.draw(hz=(420,1100));c=ctx(f);hl(c,'CHAMBAL',190,t,23.3,24.5,HOT,y=270);label2(c,'WATER CUT|THIS LAND',150,W/2,265,t,24.7,26.5,CYN);label2(c,'LIKE A|MAZE',190,W/2,290,t,26.7,28.35,YE);return f,c
# ---------- Pench: the road on a bridge, tigers below
def forest(n=1000,seed=3):
    m=Mesh();g=np.random.default_rng(seed);T_=[]
    for k in range(7):q=Mesh();tree(q,0,0,2.0+.25*k,k,((58,104,44),(78,118,46),(66,110,40))[k%3]);T_.append(q.arr())
    o=[]
    for i in range(n):
        x,y=(g.random()-.5)*640,(g.random()-.38)*520
        if abs(y)<17 or (abs(x)<30 and -95<y<70) or (-80<x<30 and -84<y<0):continue
        o.append(moved(T_[g.integers(7)],x,y,0,g.random()*360,.9+.5*g.random()))
    grid(m,-1500,1500,-900,1500,14,(112,122,58),0,-.1);m.quad((-26,-120,.02),(26,-120,.02),(22,90,.02),(-22,90,.02),(150,136,82))
    for i in range(1100):
        x,y=(g.random()-.5)*90,-70+g.random()*130;h=.5+.7*g.random();a=g.random()*3;m.add([[(x-.05*math.cos(a),y-.05*math.sin(a),0),(x+.05*math.cos(a),y+.05*math.sin(a),0),(x+.15*math.cos(a*5),y,h*.8)]],(int(140+50*g.random()),int(150+30*g.random()),64),7)
    return join(m.arr(),*o)
ZB=8.2
def bridge():
    m=Mesh();zf=lambda x:ZB*float(S(abs(x),240,90));xs=np.linspace(-420,420,85);w=17
    strip(m,-420,420,0,15,0,168,lambda x:zf(x)+.03)
    for a,b in zip(xs,xs[1:]):
        za,zb=zf(a),zf(b)
        for s in(-1,1):m.quad((a,s*w/2,za-1.1 if za>3 else -.1),(b,s*w/2,zb-1.1 if zb>3 else -.1),(b,s*w/2,zb+1.2),(a,s*w/2,za+1.2),(204,206,208),8);m.quad((a,s*w/2,za+1.2),(b,s*w/2,zb+1.2),(b,s*(w/2-.4),zb+1.2),(a,s*(w/2-.4),za+1.2),(226,228,230))
        if za>3:m.quad((a,-w/2,za-1.1),(a,w/2,za-1.1),(b,w/2,zb-1.1),(b,-w/2,zb-1.1),(150,150,152))
    for x in range(-90,91,30):
        for s in(-1,1):m.cyl(x+15,s*5,0,1.0,ZB-1.6,(196,196,196),n=14)
        m.box(x+15,0,ZB-2.0,2.2,15,.95,(190,190,192))
    return m.arr(),zf
BR,ZF=bridge();FO=join(forest(),BR)
def tiger(ph):
    m=Mesh();OR,DK,WT=(236,132,36),(34,24,20),(250,238,220);X=np.linspace(-.95,.85,31);a=np.arange(14)*2*math.pi/14;rz=np.interp(X,[-.95,-.7,-.2,.35,.7,.85],[.16,.27,.25,.28,.25,.17]);ry=rz*.72;zc0=np.interp(X,[-.95,-.5,.3,.85],[.80,.78,.80,.88]);R_=[[(x,b*math.cos(q),z+r*math.sin(q)) for q in a] for x,r,b,z in zip(X,rz,ry,zc0)]
    for i in range(30):
        dk=i%4==2
        for j in range(14):
            k=(j+1)%14;low=math.sin(a[j]+.22)<-.55;m.quad(R_[i][j],R_[i][k],R_[i+1][k],R_[i+1][j],WT if low else (DK if dk and not low else OR))
    for sx,sy,p in((.58,.14,0),(.58,-.14,math.pi),(-.68,.14,math.pi*1.5),(-.68,-.14,math.pi*.5)):
        s=math.sin(ph+p);l=max(0,math.cos(ph+p))*.10;kx=sx+.10*s+(.05 if sx>0 else -.06);fx=sx+.24*s;m.tube([(sx,sy,.78),(kx,sy,.42+l*.5),(fx,sy,.08+l),(fx+.10,sy,.05+l)],[.13,.085,.06,.065],OR,n=8);m.tube([(kx-.005,sy,.44+l*.5),(kx,sy,.40+l*.5)],.095,DK,n=8)
    b=.015*math.sin(ph*2);m.tube([(.78,0,.90),(1.0,0,.98+b)],[.19,.17],OR,n=10);hx,hz=1.12,1.0+b;m.ball(hx,0,hz,.19,.17,.17,OR,n=14,m=10);m.ball(hx+.15,0,hz-.06,.11,.10,.08,WT,n=10,m=7);m.ball(hx+.255,0,hz-.03,.025,.035,.022,(190,90,90),n=6,m=5)
    for s in(-1,1):m.ball(hx-.06,s*.12,hz+.16,.05,.055,.07,DK,n=8,m=6);m.ball(hx+.135,s*.085,hz+.05,.028,.03,.028,(250,210,70),n=7,m=5);m.ball(hx+.155,s*.09,hz+.05,.014,.016,.018,(10,10,10),n=5,m=4);[m.box(hx-.02+.05*k,s*.145,hz+.02-.05*k,.018,.05,.11,DK) for k in(-1,0,1)]
    P=[(-.93,0,.84),(-1.15,0,.66),(-1.30,.06*math.sin(ph*.5),.45),(-1.50,.12*math.sin(ph*.5),.40),(-1.68,.16*math.sin(ph*.5),.52)];P=smo(P,4)
    for i in range(len(P)-1):m.tube(P[i:i+2],.045,DK if i%4>=2 else OR,n=7)
    return m.arr()
JUN=dict(DAY,sun=(-.45,-.60,.60),sunc=(1.06,.92,.70),top=(.24,.50,.82),hor=(.84,.88,.86),fog=.0011)
def PEN(t):
    cars=lane(t,-420,420,0,20,19,6,15,ZF);tx=lambda a,y0,sp=1.7,sc=1.75:moved(tiger((t-a)*4.6),0+.4*math.sin(t*.5),y0-(t-a)*sp,0,-90,sc)
    if t<31.85:u=t-28.5;v=V3((-210+u*24,-120+u*8,64-u*5),(-40+u*14,0,6),1150,980);f=v.draw(join(FO,cars),JUN,t,sb=(-60+u*14,0,210));c=ctx(f);label2(c,'NOW THE BEST|PART...',140,W/2,265,t,29.2,30.65,YE);label2(c,'PENCH|FOREST',170,W/2,280,t,30.8,31.8,GR);return f,c
    if t<34.5:u=t-31.85;v=V3((-64+u*12,-58+u*3,15+u*1.5),(4,0,5.5),1100,1020);f=v.draw(join(FO,cars),JUN,t,sb=(-5,0,100));c=ctx(f);label2(c,'THE ROAD CLIMBS|ONTO BRIDGES',122,W/2,255,t,32.0,33.85,CYN);hl(c,'WHY?',280,t,33.98,34.5,YE,y=300);return f,c
    if t<36.4:u=t-34.5;v=V3((-5.5+u*.9,-24+u*.3,2.0),(.3,0,1.9),1900,1250);f=v.draw(join(FO,cars,tx(34.5,-7,3.0)),JUN,t,sb=(0,0,45));c=ctx(f);label2(c,'SO TIGERS CAN|WALK BELOW!',136,W/2,265,t,34.7,36.35,HOT);return f,c
    u=t-36.4;n=int(round(89*S(t,37.7,39.3)));A=[FO,cars]+[tx(a,y,1.5) for a,y in((36.4,-2),)]+[moved(tiger(t*4.4+2),6.5-.2*u,4+5-1.5*u*.9,0,-96,1.55)];v=V3((-4.5,-17,3.0),(1.0,0,1.6),1750,1300);f=v.draw(join(*A),dict(JUN,sun=(-.3,-.5,.8),sunc=(.62,.68,.72),amb=(.40,.46,.52),top=(.12,.18,.24),hor=(.30,.38,.42)),t,sb=(0,0,45))
    g=f[...,:3].astype(np.float32);l=g.mean(2,keepdims=True);f[...,:3]=(l*.72+g*.28).clip(0,255)*np.float32((.92,1.0,.95));c=ctx(f)          # camera-trap look
    al=.85;[(path(c,[(x,y+sy*110),(x,y),(x+sx*110,y)]),c.set_line_width(8),rgb(c,WH,al),c.stroke()) for x,y,sx,sy in((70,200,1,1),(W-70,200,-1,1),(70,H-260,1,-1),(W-70,H-260,-1,-1))]
    if int(t*2)%2==0:c.new_path();c.arc(W-150,290,20,0,7);rgb(c,(240,40,40),1);c.fill()
    su,w,h=text('CAMERA TRAP · PENCH',44,WH,XB)[:3];c.set_source_surface(su,110,265);c.paint();hl(c,'IN 10 MONTHS',110,t,36.55,40.75,WH,y=430)
    if t>37.7:k=pop(t,37.7);c.save();c.translate(W/2,610);c.scale(k,k);su,w,h=text(str(n),250,YE,BK)[:3];c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore();hl(c,'TIGER CROSSINGS',104,t,38.3,40.75,HOT,y=790)
    return f,c
def SOUTH(t):
    cam=zc(t,(40.8,79.1,20.9,150,20,0),(42.0,78.5,17.6,140,22,0),(43.6,77.8,13.4,190,24,2));f=paint(cam,[BA],fog=.35);c=ctx(f);q=[cam(*p)[:2] for p in RT];n=len(RT);ix=lambda s:min(range(n),key=lambda i:math.hypot(RT[i][0]-PL[s][0],RT[i][1]-PL[s][1]));k=K(t,(40.8,ix('Nagpur')),(41.9,ix('Hyderabad')),(43.3,ix('Bengaluru')));k=k if np.isscalar(k) else k[0];road(c,q[:int(k)+2],20,t,1,True)
    for s,a in(('NAGPUR',41.0),('HYDERABAD',41.95),('BENGALURU',42.75)):tg(c,cam,s,PL[s.capitalize()],t,a,99,YE if s!='BENGALURU' else CYN,74,150)
    return f,c
TW=town(5,300,.9)
def plat():
    m=Mesh();Z0=-118.;LAY=[(0,(120,150,74)),(-8,(170,112,72)),(-34,(146,94,66)),(-64,(120,82,66)),(-92,(98,74,66)),(Z0-16,(84,68,64))];xs=np.linspace(-330,330,67);e=lambda x,z:-84-6*math.sin(x*.05)-4*math.sin(x*.13+1)+(z*.34)
    for j in range(5):
        z1,z0=LAY[j][0],LAY[j+1][0]
        for a,b in zip(xs,xs[1:]):
            w=lambda x,z:z+(1.6*math.sin(x*.06+z) if z not in(0,Z0-16) else 0);m.quad((a,e(a,z0),w(a,z0)),(b,e(b,z0),w(b,z0)),(b,e(b,z1),w(b,z1)),(a,e(a,z1),w(a,z1)),LAY[j][1],5)
    grid(m,-900,900,-900,10,18,(30,110,150),6,Z0);return m.arr()
PT=plat()
def skipf(A):v=A[0];k=v[:,:,1].min(1)>-80;return [a[k] for a in A]
TWF=skipf(TW)
def HIGH(t):
    u=t-43.5;v=V3((-120+u*16,-330+u*10,16+u*6),(6,-40,-34),1150,1080);f=v.draw(join(PT,TWF),dict(CLR,fog=.0005),t,sb=(0,-60,250),rock=2.2);c=ctx(f);k=S(t,44.0,45.3);a,b=v(18,-136,-118),v(18,-136,-118+118*k)
    if k>.02:gline(c,[a[:2],b[:2]],YE,13);[path(c,[(p[0]-34,p[1]),(p[0]+34,p[1])]) or (c.set_line_width(11),rgb(c,YE,1),c.stroke()) for p in(a,b)]
    label2(c,'BENGALURU IS|UP HERE',132,W/2,260,t,43.6,45.05,CYN);hl(c,f'{int(round(900*S(t,44.3,45.9)/10)*10)} M',230,t,45.1,47.1,YE,y=260);hl(c,'ABOVE THE SEA',96,t,45.5,47.1,WH,y=430);lay(c,'Not to scale',38,W-160,H-150,t,43.6,47.1,0,.8);return f,c
# ---------- wind turbines, then the last point of land
def winds():
    m=Mesh();g=np.random.default_rng(8);grid(m,-2400,2400,-1200,2600,14,(150,156,82),0,-.2);strip(m,-700,900,0,14,.1,160)
    xs=np.linspace(-1500,1500,61);h=lambda x:90+70*math.sin(x*.004+1)+46*math.sin(x*.011)+20*math.sin(x*.03)
    for a,b in zip(xs,xs[1:]):m.quad((a,620,-1),(b,620,-1),(b,820,h(b)),(a,820,h(a)),(96,120,84),5);m.quad((a,820,h(a)),(b,820,h(b)),(b,1000,-1),(a,1000,-1),(96,120,84),5)
    for i in range(150):
        x,y=(g.random()-.45)*900,(14+g.random()*260)*(1 if g.random()<.72 else -1);y=abs(y) if x<20 else y;H_=7+5*g.random();q=.8*g.random();P=[(x+q*(k/5)**2,y,H_*k/5) for k in range(6)];m.tube(P,.22,(140,116,88),n=6)
        for k in range(9):a=k*6.28/9+g.random()*.4;tp=P[-1];L=3.3;m.add([[(tp[0],tp[1],tp[2]),(tp[0]+L*.55*math.cos(a-.16),tp[1]+L*.55*math.sin(a-.16),tp[2]+.7),(tp[0]+L*math.cos(a),tp[1]+L*math.sin(a),tp[2]-1.1)],[(tp[0],tp[1],tp[2]),(tp[0]+L*math.cos(a),tp[1]+L*math.sin(a),tp[2]-1.1),(tp[0]+L*.55*math.cos(a+.16),tp[1]+L*.55*math.sin(a+.16),tp[2]+.7)]],(70,136,58),7)
    return m.arr()
WI=winds();WP=[(-60,46,1.),(40,70,1.05),(130,42,.95),(215,90,1.1),(-130,110,1.),(300,50,1.),(90,150,1.1),(380,120,1.05),(-20,210,1.1),(190,230,1.1),(470,70,1.),(260,-52,1.)]
def mills(t):
    m=Mesh();N_=(246,248,250)
    for i,(x,y,s) in enumerate(WP):
        h=58*s;m.cyl(x,y,0,2.0*s,h,N_,n=12,r2=1.1*s);m.box(x+.5,y,h-.9,7*s,2.6*s,2.8*s,N_);hx,hz=x-3.6*s,h+.4;m.ball(hx,y,hz,1.5*s,1.3*s,1.3*s,N_,n=10,m=6);a0=t*2.1+i*1.1
        for k in range(3):
            a=a0+k*2.0944;u=(math.cos(a),math.sin(a));p=(-u[1],u[0]);L=27*s;P=[(0,1.0),(.2,1.5),(.55,.95),(1,.22)];pt=lambda r,w,d:(hx-.3-d,y+u[0]*r*L+p[0]*w*s,hz+u[1]*r*L+p[1]*w*s)
            for (r1,w1),(r2,w2) in zip(P,P[1:]):m.quad(pt(r1,-w1*.35,0),pt(r2,-w2*.35,0),pt(r2,w2,.25),pt(r1,w1,.35),N_);m.quad(pt(r1,w1,.35),pt(r2,w2,.25),pt(r2,-w2*.35,0),pt(r1,-w1*.35,0),N_)
    return m.arr()
def WIND(t):
    u=t-47.15;v=V3((-165+u*18,-34+u*4,10+u*4),(70+u*16,38,30),1100,1160);f=v.draw(join(WI,mills(t),lane(t,-300,500,.1,20,18,9,14)),dict(CLR,sun=(-.72,-.35,.60)),t,sb=(-20+u*18,30,190));c=ctx(f);hl(c,'TAMIL NADU',170,t,47.35,48.7,YE,y=240);label2(c,'WINDMILLS?|ALMOST THERE!',132,W/2,255,t,48.9,51.75,CYN);return f,c
def L_(n):m=RM[n];N=256*2**m['z'];i=cv2.imread(KIT+'data/s4maps/'+n+'.png').astype(np.float32);i=255*(i/255)**.66;l=i.mean(2,keepdims=True);return Lay((l+(i-l)*1.3).clip(0,255).astype(np.uint8),m['x0']/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*m['y0']/N)))),256*2**m['z']/360,120)
R9=L_('r9');match(R9,BA,None,1.0,90)
def capeland():
    m=Mesh();g=np.random.default_rng(4);n=90;X=np.linspace(-90,90,n);Y=np.linspace(-120,60,n);XX,YY=np.meshgrid(X,Y);ed=34-.012*XX**2+3*np.sin(XX*.16)+1.5*np.sin(XX*.41);Z=np.clip((ed-YY)*.16,-3,2.2)+.10*np.sin(XX*.7)*np.sin(YY*.6);P_=np.stack([XX,YY,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);zz=T.mean(1)[:,2];m.add(T,np.where((zz>2.0)[:,None],np.float32((.50,.58,.32)),np.float32((.90,.80,.60))),7)
    m.quad((-5.5,-120,2.5),(5.5,-120,2.5),(5.5,14,2.5),(-5.5,14,2.5),ASP);m.box(0,15,1.6,16,3,1.6,(226,222,214));[m.box(x,15,3.1,.6,.6,1.1,(226,222,214)) for x in range(-7,8,2)];m.box(0,15,4.1,15,.5,.3,(226,222,214))
    for y in range(-118,12,6):m.quad((-.12,y,2.53),(.12,y,2.53),(.12,y+3,2.53),(-.12,y+3,2.53),LINE_)
    for s_ in(-5,5):m.quad((s_-.1,-120,2.53),(s_+.1,-120,2.53),(s_+.1,13,2.53),(s_-.1,13,2.53),LINE_)
    for i in range(34):
        x=(8+g.random()*40)*(1 if i%2 else -1);y=-90+g.random()*92
        H_=7+4*g.random();P=[(x+1.6*(k/5)**2*np.sign(x),y,2+H_*k/5) for k in range(6)];m.tube(P,.20,(140,116,88),n=6);tp=P[-1]
        for k in range(10):a=k*.628+g.random()*.3;L=3.1;m.add([[tp,(tp[0]+L*.55*math.cos(a-.17),tp[1]+L*.55*math.sin(a-.17),tp[2]+.7),(tp[0]+L*math.cos(a),tp[1]+L*math.sin(a),tp[2]-1.1)],[tp,(tp[0]+L*math.cos(a),tp[1]+L*math.sin(a),tp[2]-1.1),(tp[0]+L*.55*math.cos(a+.17),tp[1]+L*.55*math.sin(a+.17),tp[2]+.7)]],(66,134,58),7)
    for i in range(26):x=(g.random()-.5)*60;y=34-.012*x*x+1+g.random()*5;m.ball(x,y,.2,1.2+1.6*g.random(),1.2+1.2*g.random(),.8+.9*g.random(),(120,104,92),n=8,m=6,mat=5,j=.4,seed=i)
    grid(m,-3000,3000,-300,6000,30,(26,120,160),6,.35);return m.arr()
CP=capeland()
def CAPE(t):
    if t<53.45:
        cam=zc(t,(51.7,77.75,8.75,230,18,0),(53.45,77.56,8.02,560,30,0));f=paint(cam,[BA,R9],al=[1,1],fog=.4);c=ctx(f);q=[cam(*p)[:2] for p in RT];road(c,part(q,mix(.90,1.,S(t,51.8,52.6))),20,t,1,True);tg(c,cam,'KANYAKUMARI',PL['Kanyakumari'],t,52.1,99,YE,74,200);label2(c,'THE ROAD|ENDS!',180,W/2,280,t,52.55,53.5,RE);return f,c
    u=t-53.45;v=V3((-1.5+u*.5,-34+u*9,mix(5.5,11,S(t,53.5,55.2))),(0,60+u*10,4.5-u*.5),1100,980);f=v.draw(join(CP,moved(CARS[1],-2.8,2,2.55,90)),dict(GOLD,sun=(.35,.72,.50),hor=(.98,.88,.74),fog=.0004),t,sb=(0,-5,50));c=ctx(f);label2(c,'ONLY SEA|AHEAD',170,W/2,280,t,53.65,55.15,CYN);return f,c
def END(t):
    cam=zc(t,(55.2,78.0,14,80,16,0),(56.8,82.2,24.6,36,6,0),(62.3,82.0,24.4,37.5,8,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.06,6,.85);q=[cam(*p)[:2] for p in RT];road(c,q,17,t)
    u=((t-56.7)/2.4)%1
    if t>56.7:x,y=part(q,max(.01,u))[-1];g=C.RadialGradient(x,y,2,x,y,70);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(1,1,.8,.2,0);c.set_source(g);c.new_path();c.arc(x,y,70,0,7);c.fill()
    label2(c,'FROM SNOW|TO SEA',160,W/2,255,t,55.35,56.65,CYN);label2(c,'1 ROAD:|NH 44',170,W/2,235,t,56.75,57.75,YE);label2(c,'IS YOUR CITY|ON THIS ROAD?',132,W/2,245,t,57.9,99,YE)
    for i,(s,h,dx) in enumerate((('Srinagar',70,150),('Jammu',40,-190),('Ludhiana',40,190),('Delhi',50,-200),('Agra',30,200),('Gwalior',20,-200),('Nagpur',50,200),('Hyderabad',40,-210),('Bengaluru',40,-190),('Madurai',50,190),('Kanyakumari',-60,-210))):tg(c,cam,s,PL[s],t,57.95+.15*i,99,CYN,40,h,dx)
    return f,c
CUT=[7.3,10.9,15.1,19.6,20.95,23.1,28.45,40.8,43.5,47.15,51.75,55.2]
SCN=[HOOK,HIMA,TUN,FLAT,DELHI,AGRA,CHAM,PEN,SOUTH,HIGH,WIND,CAPE,END]
