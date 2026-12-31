import size;size.tall(58.8)
from island import *
M=KIT+'data/s5maps/';BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=BJ;SEA=(96,44,10)
def lit3(Z,mpp,tex,snow=None,az=215,elv=33,ex=1.):
    gy,gx=np.gradient(cv2.GaussianBlur(Z,(0,0),.8)/mpp*ex);n=1/np.sqrt(gx*gx+gy*gy+1);a,e=math.radians(az),math.radians(elv);lx,ly,lz_=math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e);s=np.clip((-gx*lx-gy*ly+lz_)*n,0,1);sl=np.sqrt(gx*gx+gy*gy);h,w=Z.shape;s2=cv2.resize(s,(w*2,h*2),interpolation=cv2.INTER_CUBIC);sl2=cv2.resize(sl,(w*2,h*2),interpolation=cv2.INTER_CUBIC);Z2=cv2.resize(Z,(w*2,h*2));t=cv2.resize(tex,(w*2,h*2)).astype(np.float32)
    if snow:
        rg=np.random.default_rng(3).normal(size=(h*2,w*2)).astype(np.float32);nn=cv2.GaussianBlur(rg,(0,0),3)*3+cv2.GaussianBlur(rg,(0,0),1)*.8;r=np.clip((sl2-(1.10+.34*nn))/.4,0,1);st=np.sin(Z2/17.+nn*1.5)*.5+.5;rock=np.float32([76,82,94])*(1-st[...,None]*.35)+np.float32([112,128,150])*st[...,None]*.35;t=np.float32([250,244,238])*(1-r[...,None])+rock*r[...,None];yb=np.clip(1-np.abs(Z2-8300)/170,0,1)[...,None]*.5;t=t*(1-yb*r[...,None])+np.float32([96,156,196])*yb*r[...,None]
    k=(.24+.92*s2)[...,None];return (t*k+np.float32([52,28,10])*np.clip(.55-s2,0,1)[...,None]).clip(0,255).astype(np.uint8)
_z=cv2.GaussianBlur(np.load(M+'eh12.npz')['z'].astype(np.float32),(0,0),1.);E3=P3(_z,lit3(_z,33.7,np.zeros((8,8,3),np.uint8),True,az=95,elv=36),1.15/33.7);EX,EY=713.4,634.1
_h=np.maximum(0,np.load(M+'hh7.npz')['z'].astype(np.float32))
def gr(a,g=.62,s=1.35):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);return (l+(f-l)*s).clip(0,255).astype(np.uint8)
_h=cv2.GaussianBlur(_h,(0,0),1.7);H3=P3(_h,lit3(_h,1070.,cv2.resize(gr(cv2.imread(M+'he8.png')),(_h.shape[1]*2,_h.shape[0]*2)),ex=4.),1.)
def eview(t,*k):a,d,dz,f,h=K(t,*k);a=math.radians(a);return E3.view(EX+d*math.cos(a),EY+d*math.sin(a),8000*E3.zs+dz,EX,EY,f,h)
# ---------- drawings of old sea life ----------
def trilo(c,x,y,q,r=0,al=1.):
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(q,q)
    def el(w,h,cc):c.save();c.scale(w,h);c.new_path();c.arc(0,0,1,0,7);c.restore();rgb(c,cc,al);c.fill()
    el(66,96,(70,48,30));el(58,88,(196,148,92))
    for k in range(-3,7):y_=k*12;w=math.sqrt(max(0,1-(y_/88)**2))*57;c.new_path();c.move_to(-w,y_+9);c.curve_to(-w*.4,y_-8,w*.4,y_-8,w,y_+9);c.set_line_width(4);rgb(c,(110,74,44),al);c.stroke()
    c.new_path();c.arc(0,-46,57,math.pi,0);c.curve_to(40,-30,-40,-30,-57,-46);c.close_path();rgb(c,(214,168,108),al);c.fill_preserve();rgb(c,(110,74,44),al);c.set_line_width(4);c.stroke()
    for k in(-1,1):c.new_path();c.arc(k*28,-62,9,0,7);rgb(c,(60,40,26),al);c.fill();path(c,[(k*19,-34),(k*15,82)]);c.set_line_width(4);rgb(c,(110,74,44),al);c.stroke()
    c.restore()
def shell(c,x,y,q,r=0,al=1.):
    if q<=.02:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(q,q);c.new_path();c.move_to(0,60);c.curve_to(-90,30,-88,-60,0,-62);c.curve_to(88,-60,90,30,0,60);c.close_path();rgb(c,(224,196,156),al);c.fill_preserve();c.set_line_width(7);rgb(c,(96,68,44),al);c.stroke()
    for k in range(-4,5):c.new_path();c.move_to(0,56);c.curve_to(k*10,20,k*17,-20,k*16,-56+abs(k)*5);c.set_line_width(4);rgb(c,(140,104,70),al);c.stroke()
    c.restore()
def lily(c,x,y,q,t=0,al=1.):                            # crinoid
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);b=14*math.sin(t*1.4+x);c.set_line_cap(1);c.new_path();c.move_to(0,120);c.curve_to(0,70,b*.4,30,b,0);c.set_line_width(10);rgb(c,(196,150,110),al);c.stroke()
    for k in range(-4,5):c.new_path();c.move_to(b,0);c.curve_to(b+k*8,-30,b+k*17+b*.4,-60,b+k*(16+3*math.sin(t*2+k))+b*.5,-94+abs(k)*7);c.set_line_width(7);rgb(c,(236,128,110) if k%2 else (246,166,120),al);c.stroke()
    c.restore()
def under(f,t,a):                                       # sea water over the whole picture up to height a (0..1)
    if a<=0:return f
    yy=np.arange(H,dtype=np.float32)[:,None];xx=np.arange(W,dtype=np.float32)[None];ys=mix(H+60,-80,a)+16*np.sin(xx/110+t*3)+9*np.sin(xx/47-t*4);k=np.clip((yy-ys)/3,0,1)[...,None];d=np.clip((yy-ys)/1900,0,1)[...,None];g=f[...,:3].astype(np.float32);wc=np.float32([196,140,30])*(1-d)+np.float32([110,52,6])*d;w=g*np.float32([.62,.46,.24])+wc*.52;ry=np.clip(np.sin((xx+yy*.45)/90+t*.6)*np.sin((xx+yy*.45)/37-t*.4),0,1)[...,None]*np.clip(1-d*1.6,0,1);w=w+46*ry;ln=np.exp(-((yy-ys)/7)**2)[...,None];g=g*(1-k)+w*k;g=g*(1-.85*ln)+255*.85*ln;f[...,:3]=g.clip(0,255);return f
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def shake(f,t,a,q=26):
    if not a<=t<a+.9:return f
    k=(1-(t-a)/.9)**2*q;M_=np.float32([[1.05,0,-W*.025+k*math.sin(t*71)],[0,1.05,-H*.025+k*math.cos(t*63)]]);g=cv2.warpAffine(f,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g[...,3]=255;return np.ascontiguousarray(g)
SW=(235,150,40)
# ---------- A: Everest ----------
def A(t):
    v=eview(t,(0,300,330,14,1900,800),(4.2,306,215,18,1900,830),(9.1,318,185,26,1800,860));f=v.draw();wl=S(t,4.1,5.3)*(1-S(t,7.3,8.5));f=under(f,t,wl);c=ctx(f);x,y,_=v(EX,EY,0)
    hl(c,'MOUNT EVEREST',122,t,.05,1.45,(60,160,255),y=290)
    if 1.3<t<4.6:
        al=1-R(t,4.2,4.6)
        for i,(fn,dx,dy,q,r) in enumerate(((trilo,-300,-300,1.35,-.3),(shell,0,-430,1.45,.2),(trilo,290,-290,1.25,.4))):
            p=pop(t,1.5+.35*i)*al
            if p>.02:X,Y=x+dx*.95,y+dy*.8+8*math.sin(t*2+i);path(c,[(x,y+10),(X,Y)]);c.set_dash((14,12));c.set_line_width(5);rgb(c,WH,.8*al);c.stroke();c.set_dash([]);c.new_path();c.arc(X,Y,148*p,0,7);rgb(c,(12,30,58),.72);c.fill_preserve();c.set_line_width(8);rgb(c,YE,1);c.stroke();fn(c,X,Y,q*p,r)
        hl(c,'SEA FOSSILS ON TOP',106,t,1.75,4.2,YE,y=250)
    if wl>.3:
        for i in range(9):X=((i*173+t*(60+17*(i%4)))%(W+300))-150;Y=330+((i*271)%620)+18*math.sin(t*2+i);q=(.8+.25*(i%3))*wl;c.save();c.translate(X,Y);c.scale(q,q);c.save();c.scale(1,.46);c.new_path();c.arc(0,0,42,0,7);c.restore();rgb(c,((255,190,70),(120,220,235),(255,130,90))[i%3],.95);c.fill();path(c,[(-34,0),(-72,-24),(-72,24)],True);c.fill();c.new_path();c.arc(22,-5,5,0,7);rgb(c,(16,22,34),1);c.fill();c.restore()
        for i,(X,Y,q) in enumerate(((130,1690,1.5),(930,1720,1.7),(760,1800,1.2),(300,1810,1.1))):lily(c,X,Y+(1-wl)*300,q,t)
        trilo(c,430+t*22,1690,.9,1.5,min(1,wl*1.5));trilo(c,650-t*14,1560,.7,-1.4,min(1,wl*1.5))
    hl(c,'ONCE UNDER THE SEA',108,t,4.9,7.2,CYN,y=250);label2(c,'HOW DID IT|GET UP HERE?',116,W/2,330,t,7.6,9.1,YE);return f,c
CYN=(50,200,255)
# ---------- moving India ----------
KEY=[(0,79,22,0),(1,78,8,5),(2,74,-10,14),(3,69,-28,24),(3.35,67.5,-34.5,27)]     # step back in time, place, turn
def isl(p):v=K(p,*KEY);return Isl(*v)
def wake(c,cam,I,t,al):                                 # speed lines behind the island
    if al<=0:return
    for k in range(13):
        lo,la=I.ll(70+k*1.7,16-6*math.sin(k*.27*math.pi/3)*0-abs(k-6)*-.6+(-7 if 3<k<9 else -2));u=(t*1.5+k*.37)%1;x,y,_=cam(lo,la);L_=150+120*((k*7)%5)/5;path(c,[(x,y+20+u*170),(x,y+20+u*170+L_*(1-u*.4))]);c.set_line_cap(1);c.set_line_width(9);rgb(c,WH,.62*al*math.sin(math.pi*u));c.stroke()
def rings(c,cam,I,al,w=5):[gline(c,[cam(*p)[:2] for p in L],YL,w,al,True) for L in I.rings()] if al>0 else None
def coast(I,cam):return max(I.edge(cam),key=len)
def old(t,cam,p,mod=0.):
    f=paint(cam,[OL],bg=SEA,fog=.12)
    if mod>0:g=paint(cam,[BA],bg=SEA,fog=.12);f[...,:3]=(f[...,:3]*(1-mod)+g[...,:3]*mod).astype(np.uint8)
    I=isl(p)
    if mod<1:I.draw(f,cam,1-mod)
    return f,I
def B_(t):
    p=3.35*S(t,11.0,14.2);cam=zc(t,(9.1,79,21.5,40,0,0),(11,79,21,36,0,0),(13.2,76,4,19,3,1),(14.6,73,-8,20,4,2),(16.2,72,-10,20.5,4,1));f,I=old(t,cam,p,1-S(t,10.7,11.2));c=ctx(f);rings(c,cam,I,1)
    hl(c,'INDIA DID IT',136,t,9.4,11.0,YE,y=290);hl(c,'GO BACK IN TIME',114,t,11.3,13.6,CYN,y=290);label2(c,'A GIANT|ISLAND',150,W/2,330,t,14.1,16.2,YE)
    return f,c
def C_(t):
    p=mix(3.35,1.55,S(t,21.9,27.6));cam=zc(t,(16.2,72,-10,20.5,4,1),(19,73,-4,18.6,2,0),(21.8,73,-5,19,2,0),(27.3,76,2,23,6,-2));f,I=old(t,cam,p);c=ctx(f);wake(c,cam,I,t,S(t,22.1,22.8));rings(c,cam,I,1);hl(c,'80 MILLION YEARS AGO',100,t,16.5,18.6,CYN,y=250);nm(c,cam,'ASIA',120,93,30.5,t,18.7,21.9,-3)
    u=S(t,18.7,19.9)*(1-S(t,21.7,22.1))
    if u>0:a=cam(*I.ll(80,31.5));b=cam(77,29);dim(c,a[:2],b[:2],u,YE);glow(c,'6,400 KM',150,W/2,(a[1]+b[1])/2,t,19.3,21.8,YE,-3)
    hl(c,'RACING NORTH',126,t,22.0,24.0,OG,y=250);hl(c,'15 CM A YEAR',140,t,24.8,27.3,YE,y=250);return f,c
def ruler(c,x,y,q,n,u,al=1.):                           # ruler with n centimetres
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);w=n*56+60;rr_(c,-w/2,-62,w,124,16);rgb(c,(250,206,84),al);c.fill_preserve();c.set_line_width(7);rgb(c,WH,al);c.stroke()
    for k in range(n*2+1):X=-n*28+k*28;path(c,[(X,-62),(X,-62+(46 if k%2==0 else 26))]);c.set_line_width(5);rgb(c,(70,48,16),al);c.stroke()
    for k in range(0,n+1,5 if n>6 else 1):su,ww,h=text(str(k),40,(70,48,16),XB)[:3];c.set_source_surface(su,-n*28+k*56-ww/2,18-h/2);c.paint_with_alpha(al)
    X=-n*28+n*56*u;path(c,[(X,-72),(X-22,-112),(X+22,-112)],True);rgb(c,RE,al);c.fill_preserve();c.set_line_width(5);rgb(c,WH,al);c.stroke();c.restore()
def D_(t):
    p=mix(1.55,.62,S(t,27.0,32.6));cam=zc(t,(27.3,76,2,23,6,-2),(30,77.5,8,27,10,-3),(32.4,78,13,30,12,-1));f,I=old(t,cam,p);c=ctx(f);wake(c,cam,I,t,1);rings(c,cam,I,1);hl(c,'SOUNDS SLOW?',134,t,27.4,28.5,WHT,y=250);ruler(c,W/2,1560,1.02*pop(t,27.5)*(1-R(t,30.4,30.6)),15,S(t,27.8,29.6));label2(c,'SUPER FAST|FOR A CONTINENT',112,W/2,310,t,30.0,32.4,OG);return f,c
WHT=(60,160,255);HIT=35.55
def E1(t):
    p=mix(.62,0,min(1,((t-32.4)/(HIT-32.4))**1.25)) if t<HIT else 0;cam=zc(t,(32.4,79,16,30,12,-1),(35.4,80,25,44,16,1),(36.45,80,26.5,46,14,1));f,I=old(t,cam,p);sk=t>=HIT
    if sk:
        g=paint(cam,[BA],bg=SEA,fog=.12);k=S(t,HIT,HIT+.7);f[...,:3]=(f[...,:3]*(1-k)+g[...,:3]*k).astype(np.uint8)
    f=shake(f,t,HIT);c=ctx(f);wake(c,cam,I,t,1-R(t,HIT-.3,HIT));rings(c,cam,I,1);hl(c,'50 MILLION YEARS AGO',100,t,32.75,35.1,CYN,y=250)
    if sk:
        L=[cam(*q)[:2] for q in((73,35.6),(76.5,33.5),(79.5,31),(83,29),(87,27.9),(91.5,27.9),(95.5,29.2))];u=t-HIT
        for i in range(90):
            a=RD[i];b=L[int(a[0]*6)];e=L[int(a[0]*6)+1];k=(a[0]*6)%1;x,y=mix(b[0],e[0],k),mix(b[1],e[1],k);an=a[1]*6.28;d=(90+330*a[2])*(1-math.exp(-u*3));c.new_path();c.arc(x+d*math.cos(an),y+d*math.sin(an)*.8+240*u*u,(6+15*a[3])*max(0,1-u*.9),0,7);rgb(c,((150,112,76),(214,184,140),(96,72,52))[i%3],1);c.fill()
        if u<.12:c.set_source_rgba(1,1,1,.75*(1-u/.12));c.paint()
        glow(c,'CRASH!',230,W/2,330,t,HIT+.02,36.45,RE,-5)
    return f,c
def hx(lo,la):N=256*2**7;q=[q for q in json.load(open(M+'meta.json')) if q['n']=='hh7'][0];return (lo+180)/360*N-q['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-q['y0']
def E2(t):
    g=mix(.12,1,S(t,35.7,39.4));ex=14./1070*g;H3.zs=ex;a=K(t,(36.45,80.0),(41.2,85.5))[0];x,y=hx(a,mix(25.3,26.0,S(t,36.5,41)));lx,ly=hx(a+.6,31);v=H3.view(x,y,mix(30,62,S(t,36.5,41)),lx,ly,1150,760);f=v.draw(hz=(420,1500));f=shake(f,t,36.45,12);c=ctx(f)
    for i in range(6):                                  # arrows push up
        p=v(*hx(a-4+i*1.7,28.6),10);k=(t*1.1+i*.3)%1
        if p and t<40:arrow(c,(p[0],p[1]+60-120*k),(p[0],p[1]-60-120*k),YE,10,math.sin(math.pi*k))
    hl(c,'ROCKS PUSHED UP',116,t,37.9,39.8,YE,y=290);hl(c,'THE HIMALAYA',140,t,40.05,41.2,CYN,y=290);return f,c
# ---------- F: still moving ----------
def F(t):
    cam=zc(t,(41.2,80,24,36,0,0),(45,80,22.5,38,4,0),(50.2,80,22.5,39.5,5,1));f=paint(cam,[BA],fog=.12);c=ctx(f);area(c,cam,B['INDIA'],YL,.10,5,1);hl(c,'STILL HAPPENING',122,t,43.3,45.0,RE,y=250);u=S(t,45.0,46.0)
    if u>0:
        for i in range(3):
            k=(t*.5+i/3)%1;x,y,_=cam(78.6+(i-1)*2.6,16+2.2*(i==1));arrow(c,(x,y+110-150*k),(x,y-110-150*k),YE,16,u*math.sin(math.pi*k)**.6)
        L=[cam(*q)[:2] for q in((73.5,35.2),(76.5,33.2),(79.5,30.7),(83,28.8),(87,27.8),(91.5,27.8),(95.3,29.0))];gline(c,L,RE,10,.55+.4*math.sin(t*5))
    ruler(c,W/2,1590,1.5*pop(t,46.1),5,S(t,46.4,48.0));hl(c,'5 CM EVERY YEAR',122,t,46.3,50.2,YE,y=250);return f,c
# ---------- G ----------
def Ga(t):
    v=eview(t,(50.2,330,240,26,1850,840),(53.85,316,205,20,1850,820));f=v.draw();c=ctx(f);x,y,_=v(EX,EY,0);hl(c,'STILL PUSHING EVEREST',98,t,50.5,53.85,YE,y=270)
    for i in(-1,1):k=(t*.8+.5*(i>0))%1;arrow(c,(x+i*330,y+560-90*k),(x+i*330,y+400-90*k),YE,14,math.sin(math.pi*k))
    return f,c
def Gb(t):                                              # you, a chair and a piece of ground that drifts
    cam=zc(t,(53.85,79,20,60,20,0),(58.8,79,23,44,24,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.08,5,1);dx=mix(-34,34,(t-53.85)/5);X,Y=W/2+dx,1240+4*math.sin(t*8)
    c.save();c.translate(X,Y);c.scale(1.35,1.35)
    P_=[(-250,0),(0,-92),(250,0),(0,92)];path(c,[(-250,30),(0,122),(250,30),(250,110),(0,205),(-250,110)],True);rgb(c,(10,20,30),.35);c.fill();path(c,[(-250,0),(0,92),(0,176),(-250,84)],True);rgb(c,(120,82,52),1);c.fill();path(c,[(250,0),(0,92),(0,176),(250,84)],True);rgb(c,(88,60,40),1);c.fill();path(c,P_,True);rgb(c,(104,176,74),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke()
    c.set_line_cap(1);c.set_line_join(1)
    def ln(P,w,cc):path(c,P);c.set_line_width(w+10);rgb(c,WH,1);c.stroke();path(c,P);c.set_line_width(w);rgb(c,cc,1);c.stroke()
    ln([(-58,-170),(-52,-66),(40,-66)],14,(150,92,48));ln([(-46,-66),(-52,8)],12,(150,92,48));ln([(36,-66),(40,14)],12,(150,92,48));ln([(-22,-82),(48,-80),(56,6),(82,8)],26,(50,70,120));ln([(-22,-84),(-16,-176)],46,(236,96,60));ln([(-14,-160),(24,-116),(58,-134)],16,(236,96,60));c.new_path();c.arc(-8,-228,38,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(-8,-228,32,0,7);rgb(c,(196,140,98),1);c.fill();c.new_path();c.arc(-10,-236,33,math.pi*.95,math.pi*2.02);c.close_path();rgb(c,(36,26,24),1);c.fill();rr_(c,50,-168,26,44,6);rgb(c,(20,26,40),1);c.fill();c.restore()
    for i in(-1,1):k=(t*.7+.5*(i>0))%1;arrow(c,(X+i*430,Y+120-140*k),(X+i*430,Y-50-140*k),YE,16,math.sin(math.pi*k)**.7)
    label2(c,'THE GROUND|UNDER YOU',124,W/2,320,t,54.1,56.2,WHT);label2(c,'IS MOVING|RIGHT NOW',140,W/2,320,t,56.35,99,(150,12,8));return f,c
CUT=[9.1,16.2,27.3,32.4,36.45,41.2,50.2,53.85]
SCN=[A,B_,C_,D_,E1,E2,F,Ga,Gb]
