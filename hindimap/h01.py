import size;size.tall(72.7)
from engine import *
BA=Lay(KIT+'data/map_india.png',30,66,40,0)
B=json.load(open(KIT+'data/india.json'))             # India only from this file
GN,DG=(93.88,7.02),(97.04,28.17)
M=KIT+'data/s1maps/'
def tl(n,fe):
    m=[q for q in json.load(open(M+'meta.json')) if q['n']==n][0];N=256*2**m['z'];la=math.degrees(math.atan(math.sinh(math.pi*(1-2*m['y0']/N))));return Lay(M+n+'.png',m['x0']/N*360-180,la,N/360,fe)
def up_(l,a):l.P=[a];[l.P.append(cv2.resize(l.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)) for _ in range(3)]
D9=tl('dong9',260);match(D9,BA,None,1.0,60);D11=tl('dong11',300);match(D11,D9,None,.95,120)
def isl():                                             # Great Nicobar: real picture of the island, clean sea in the colours of the wide map
    l=tl('nic11',0);a=cv2.copyMakeBorder(l.P[0],250,500,700,700,cv2.BORDER_CONSTANT,value=(60,30,20));l.L0-=700/l.S;l.m0+=250/l.S;h,w=a.shape[:2];m=np.zeros((h,w),np.uint8)
    for L in B['ANDAMAN & NICOBAR']:cv2.fillPoly(m,[np.int32([[(x-l.L0)*l.S*16,(l.m0-my(y))*l.S*16] for x,y in L])],255,cv2.LINE_AA,4)
    f_=a.astype(np.float32);near=cv2.dilate(m,np.ones((25,25)));veg=((f_[...,1]>f_[...,0]*1.02)|(f_.min(2)>95))&(near>0);m=cv2.morphologyEx((veg*255).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));n_,lb_,st_,_c=cv2.connectedComponentsWithStats(m);m=np.isin(lb_,[i for i in range(1,n_) if st_[i,4]>60]).astype(np.uint8)*255;m=cv2.GaussianBlur(m,(0,0),1.1)
    d=cv2.distanceTransform((m<128).astype(np.uint8),cv2.DIST_L2,5);rg=np.random.default_rng(2);N_=lambda q,sx,sy:cv2.resize(rg.normal(0,1,(h//sy+2,w//sx+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);n=N_(0,26,18);t=np.exp(-np.maximum(0,d+n*5)/22)[...,None];t2=np.exp(-d/150)[...,None]
    r0=BA.P[0];ix=int((94.6-BA.L0)*BA.S);iy=int((BA.m0-my(7.0))*BA.S);base=np.median(r0[iy-60:iy+60,ix-25:ix+25].reshape(-1,3),0).astype(np.float32);sea=base*(1+.035*N_(0,120,90)+.02*N_(0,14,5)+.012*N_(0,5,2))[...,None];sea=sea*(1-t2*.35)+np.float32([150,96,24])*t2*.35;sea=sea*(1-t*.85)+np.float32([190,184,70])*t*.85
    g=a.astype(np.float32);v=g.max(2);cl=np.clip((v-105)/50,0,1)*(m>0);g=cv2.inpaint(a,(cv2.dilate((cl>.2).astype(np.uint8),np.ones((3,3)))*255),3,cv2.INPAINT_TELEA).astype(np.float32);g=255*(g/255)**.62*np.float32([.80,1.03,.92]);mk=(m/255.)[...,None];up_(l,(g*mk+sea*(1-mk)).clip(0,255).astype(np.uint8));mz=np.zeros((h//4,w//4),np.float32);mz[70:-70,70:-70]=1;l.M=cv2.GaussianBlur(mz,(0,0),30);return l
N11=isl()
# ---------- the real sun: day-night line for any date and Indian time ----------
from astral.sun import sun_declination,eq_of_time
from astral.julian import julianday,julianday_to_juliancentury as jc
from datetime import date
J0=julianday(date(2027,1,1))
def sun(day,ist):T=jc(J0+day+(ist-5.5)/24);return math.radians(sun_declination(T)),(12-(ist-5.5)-eq_of_time(T)/60)*15
JAN,JUN=0,171
def alt(lo,la,s):de,L=s;return np.degrees(np.arcsin(np.clip(np.sin(la)*math.sin(de)+np.cos(la)*math.cos(de)*np.cos(lo-math.radians(L)),-1,1)))
def shade(f,al,st=1.,soft=.55,gk=1.,ins=None):                # night is dark blue, sunrise line is golden, day is warm and bright
    d=np.clip((al+.833+soft/2)/soft,0,1);d=d*d*(3-2*d);g=np.exp(-((al+.62)/(soft*.75))**2)*.62+np.exp(-np.maximum(0,al+.7)/3.2)/(1+np.exp(np.clip(-(al+.7)/(soft*.16),-30,30)))*.20;g=g*gk
    if ins is not None:g=g*ins;d=np.where(ins>0,d,1.)
    d,g=[cv2.resize(q.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None] for q in(d,g)]
    k=np.float32([.56,.40,.33])*(1-d)+np.float32([1.0,1.04,1.10])*d;k=1+(k-1)*st;a=f[...,:3]*k+np.float32([12,5,2])*(1-d)*st+np.float32([40,150,245])*g*st;f[...,:3]=a.clip(0,255).astype(np.uint8);return f
_X,_Y=np.meshgrid(np.linspace(0,W-1,109),np.linspace(0,H-1,193))
def lit(cam,f,s,st=1.,soft=.55):
    q=np.tensordot(np.linalg.inv(cam.H),np.stack([_X,_Y,np.ones_like(_X)]),1);x=np.radians(q[0]/q[2]);y=np.arctan(np.sinh(np.radians(-q[1]/q[2])));return shade(f,alt(x,y,s),st,soft,clip(1.25-math.log(max(cam.z,70)/70)*.40,.30,1))
class Ball:                                            # planet with a tilted axis; the sun is far away on the right
    def __init__(s,ti,sp,R,cx=W/2,cy=H*.47):s.R,s.cx,s.cy=R,cx,cy;a,b=math.radians(ti),math.radians(sp);Z=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]);Y=np.array([[math.cos(b),0,-math.sin(b)],[0,1,0],[math.sin(b),0,math.cos(b)]]);s.M=Z@Y
    def __call__(s,lo,la,h=0):l,p=math.radians(lo),math.radians(la);v=s.M@np.array([math.cos(p)*math.sin(l),math.sin(p),math.cos(p)*math.cos(l)])*(1+h);return s.cx+v[0]*s.R,s.cy-v[1]*s.R,v[2]
    def draw(s,sunq=1.):
        x,y=((np.arange(W)+.5)[None]-s.cx)/s.R,(s.cy-(np.arange(H)+.5)[:,None])/s.R;x,y=[q.astype(np.float32) for q in np.broadcast_arrays(x,y)];r2=x*x+y*y;z=np.sqrt(np.maximum(0,1-r2));v=np.stack([x,y,z],-1)@s.M.astype(np.float32);la=np.degrees(np.arcsin(v[...,1].clip(-1,1)));lo=np.degrees(np.arctan2(v[...,0],v[...,2]));E=globe_maps()[1 if s.R>700 else 2];n=E.shape[1]/360
        q=cv2.remap(np.asarray(E),(np.mod(lo+180,360)*n-.5).astype(np.float32),((90-la)*n-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32);q=255*(q/255)**.8*1.15;rr=np.sqrt(r2);q*=np.clip(.55+.55*z,0,1.05)[...,None]
        d=np.clip((x+.012)/.05,0,1)[...,None];g=np.exp(-((x-.008)/.028)**2)[...,None]*.5*np.clip(z*3,0,1)[...,None];k=np.float32([.52,.36,.29])*(1-d)+np.float32([1,1.04,1.1])*d;q=q*(1+(k-1)*sunq)+np.float32([40,150,245])*g*sunq
        e=np.clip((1-rr)*s.R/1.5+.5,0,1)[...,None];at=np.exp(-np.maximum(0,rr-1)*s.R/60)*(rr>=1)*np.clip(.35+.8*x,.12,1);bg=np.float32([30,17,9])+np.float32([235,150,70])*at[...,None]*.8;sg=np.clip((x*s.R+s.cx)/W,0,1)[...,None]**3;bg=bg+np.float32([30,90,150])*sg*.55*sunq
        f=np.empty((H,W,4),np.uint8);f[...,:3]=(bg*(1-e)+q*e).clip(0,255);f[...,3]=255;return f
def painter(cam):return paint(cam,[BA,D9,N11,D11],al=[1,lz(cam,75,170),lz(cam,60,120),lz(cam,300,520)],fog=.15)
OUT=[max(B['INDIA'],key=len)]
def india(c,cam,a,fill_=.10,w=5):
    if a>0:area(c,cam,B['INDIA'],YL,fill_*a,w,a)
def clk(h):m=int(round(h*60));return '%d:%02d'%(m//60,m%60)
def clock(c,h,q,x,y,t,a,b,col):glow(c,clk(h)+' AM',q,x,y,t,a,b,col,-2)
def tagt(c,cam,p,s,q,t,a,b,dx,dy,col=WH):              # small time beside a place
    if a<t<b:x,y,_=cam(*p);su,w,h=text(s,q,col,XB)[:3];k=pop(t,a);c.save();c.translate(clip(x+dx,w/2-10,W-w/2+10),y+dy);c.scale(max(.01,k),max(.01,k));c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(1-R(t,b-.15,b));c.restore()
def spot(c,cam,p,t,a,col,q=1.):                        # pulsing first-light point
    if t<a:return
    x,y,_=cam(*p)
    for j in range(2):u=((t-a)*.8+j/2)%1;c.new_path();c.arc(x,y,(24+110*u)*q,0,7);c.set_line_width(9*(1-u)+1);rgb(c,col,.9*(1-u));c.stroke()
    dot(c,(x,y),pop(t,a)*q,col=col)
WI=(89.6,17.6,43)                                      # wide view that holds both places
# ---------- A: hook ----------
def pA(t):return zc(t,(1.9,88,19,30,0,0),(4.3,91,21.5,44,5,-2),(7.6,93.2,24,66,9,1))
def A(t):
    ist=mix(5.0,5.30,S(t,0,6.5));s=sun(JAN,ist)
    if t<2.15:
        k=180/math.pi/math.cos(math.radians(19));z=pA(1.9).z*k;u=S(t,0,1.9);g=Globe(mix(112,88,S(t,0,1.8)),mix(6,19,S(t,0,1.8)),math.exp(mix(math.log(430),math.log(z),u)))
        f=g.draw();x,y=np.meshgrid((np.arange(W,dtype=np.float32)+.5-W/2)/g.R,(g.Y-np.arange(H,dtype=np.float32)-.5)/g.R);zz=np.sqrt(np.maximum(0,1-x*x-y*y));cp,sp=math.cos(g.la),math.sin(g.la);la=np.arcsin(np.clip(y*cp+zz*sp,-1,1));lo=g.lo+np.arctan2(x,zz*cp-y*sp)
        if t>1.9:f=morph(painter,g,pA(t),S(t,1.9,2.15))
        f=shade(f,alt(lo,la,s),1,.9,1.,np.clip((1-np.sqrt(x*x+y*y))*g.R/1.5+.5,0,1).astype(np.float32));c=ctx(f);al=S(t,.5,1.2)*(1-R(t,1.95,2.15))
        if al>0:gfill(c,g,B['INDIA'],YL,.35*al,0);[gline(c,gp(g,L),YL,5,al,True) for L in B['INDIA'] if len(L)>60 and len(gp(g,L))>3]
        return f,c
    cam=pA(t);f=lit(cam,painter(cam),s);c=ctx(f);india(c,cam,R(t,2.0,2.2));u=S(t,2.45,3.0);area(c,cam,B['ARUNACHAL PRADESH'],RE,.42*u,7,u)
    nm(c,cam,'Arunachal',78,94.4,28.2,t,2.5,5.0,-4,0,-122);x,y,_=cam(94.6,28.0);cross(c,x,y,62,pop(t,3.1)*(1-R(t,4.8,5.0)))
    hl(c,'NOT HERE',118,t,3.2,4.95,RE,y=210);year(c,'1 JANUARY',270,t,5.25,7.35);return f,c
# ---------- B: Dong ----------
def pB(t):
    if t>13.8:return dive(t,13.8,16.7,(87.2,21.6),(97.04,28.2),40,800,(4,25),(0,-3),1.07)
    return zc(t,(7.35,93.2,24,66,9,1),(9.3,96.3,27.6,150,14,-2),(10.1,95.2,26.4,115,10,-1),(11.3,86.0,20.6,37,3,1),(13.8,87.2,21.6,40,4,0))
CT={'Delhi':(77.2,28.6),'Mumbai':(72.9,19.1),'Kolkata':(88.4,22.6),'Bengaluru':(77.6,13.0),'Guwahati':(91.7,26.15)}
def B_(t):
    cam=pB(t);ist=mix(5.30,5.45,S(t,7.3,13.8)) if t<13.9 else mix(5.45,5.92,S(t,14.2,17.7));f=lit(cam,painter(cam),sun(JAN,ist),1,.55);c=ctx(f)
    india(c,cam,1-S(t,14.6,15.6));u=1-S(t,9.6,10.4);area(c,cam,B['ARUNACHAL PRADESH'],YL,.22*u+.12*(1-S(t,14.5,15.3)),6,1-S(t,14.5,15.3))
    nm(c,cam,'Arunachal Pradesh',74,95.0,28.95,t,7.75,8.95,-5)
    x,y,_=cam(*DG)
    if t>8.95:
        pin(c,x,y,pop(t,8.95)*(1.0 if t<14 else mix(1,1.5,S(t,14,16.5))));lay(c,'Dong',76 if t<14 else 104,x+(150 if t<10.2 else 0),y+(-60 if t<10.2 else -182 if t<14 else 96),t,9.05 if t<10.2 else 10.6 if t<14.05 else 15.7,10.2 if t<10.2 else 14.0 if t<14.05 else 99,-3)
    for i,(k,p) in enumerate(CT.items()):
        a=10.9+.24*i
        if a<t<14.6:
            al=1-R(t,14.2,14.6);u=S(t,a,a+1.3);n=26;mx,m_=(p[0]+DG[0])/2,(p[1]+DG[1])/2+2.2;Q=[cam((1-v)**2*p[0]+2*v*(1-v)*mx+v*v*DG[0],(1-v)**2*p[1]+2*v*(1-v)*m_+v*v*DG[1])[:2] for v in np.linspace(0,1,n)];L=part(Q,u);dash(c,L,8,al,YE);X,Y=cam(*p)[:2];dot(c,(X,Y),pop(t,a)*al*.8,k if k!='Guwahati' and X>70 else None,0,58,50,BL)
            if .02<u<1:c.new_path();c.arc(*L[-1][:2],13,0,7);rgb(c,WH,1);c.fill()
    if t>14.4:clock(c,min(5+53.4/60,ist),150,W/2,250,t,14.5,18.86,OR)
    return f,c
# ---------- C: down to Great Nicobar ----------
def pC(t):
    if t>23.2:return dive(t,23.2,26.5,(90.2,17.6),(93.86,6.93),42,1120,(2,24),(-1,-3),1.05)
    return zc(t,(18.86,96.6,27.4,150,16,2),(20.4,93.5,23.5,58,6,1),(23.2,90.2,17.6,42,2,-1))
def C_(t):
    if t<29.64:
        cam=pC(t);ist=mix(5.36,5.30,S(t,19,20)) if t<21 else mix(5.30,5.50,S(t,22.2,24.2)) if t<24.8 else mix(5.50,5.335,S(t,24.8,26.4)) if t<26.7 else mix(5.335,5.46,S(t,26.9,28.7));f=lit(cam,painter(cam),sun(JAN,ist),1,.55);c=ctx(f);india(c,cam,1-S(t,24.9,25.7));a=1-S(t,24.4,24.9)
        P_=[cam(mix(DG[0],GN[0],v),mix(DG[1],GN[1],v))[:2] for v in np.linspace(0,1,30)];u=S(t,19.95,22.6)
        if a>0 and u>0:dash(c,part(P_,u),10,a,WH);L=part(P_,u);c.new_path();c.arc(*L[-1][:2],15,0,7);rgb(c,YE,a);c.fill()
        dot(c,cam(*DG),(1-S(t,24.4,24.9)),'Dong',-120,0,58,OR);tagt(c,cam,(95.4,17.5),'2,400 km',84,t,21.6,24.2,-235,0)
        if 22.4<t<26.2:spot(c,cam,GN,t,23.2,YE,1.1*(1-S(t,24.7,25.3))+.01);dot(c,cam(*GN),pop(t,22.5)*(1-R(t,23.2,23.3)),col=BL)
        lay(c,'Great Nicobar',118,W/2,1400,t,25.9,99,-4)
        if t>27.0:clock(c,min(ist,5+26.4/60),150,W/2,250,t,27.15,29.6,YE)
        return f,c
    return Dv(t)
# ---------- D: the puzzle ----------
def pD(t):return zc(t,(29.64,90.6,19.4,39,0,-1),(31.9,91.2,19.4,40.5,3,0),(35.0,92.8,19.4,43,4,1),(38.6,92.4,19.4,41,2,-1))
def Dv(t):
    cam=pD(t);f=lit(cam,painter(cam),sun(JAN,mix(5.47,5.56,S(t,29.6,38.5))),1,.5);c=ctx(f);india(c,cam,1);spot(c,cam,GN,t,29.7,YE);dot(c,cam(*DG),1,col=OR)
    tagt(c,cam,GN,'5:26',92,t,29.75,33.2,-170,-10,YE);tagt(c,cam,DG,'5:53',92,t,29.85,33.2,-60,-84,(255,190,110));hl(c,'27 MINUTES EARLIER',92,t,30.1,31.75,YE,y=200)
    nm(c,cam,'Dong',62,DG[0],DG[1],t,33.4,99,-3,-10,-76);nm(c,cam,'Great Nicobar',62,GN[0],GN[1],t,33.4,99,-3,-275,20)
    u=S(t,33.4,34.2)
    if u>0:
        for p,col in((GN,YE),(DG,OG)):dash(c,part([cam(p[0],la)[:2] for la in np.linspace(4 if p is GN else 29.4,29.4 if p is GN else 4,24)],u),7,.95,col)
    v=S(t,34.4,35.2)
    if v>0:a,b=cam(GN[0],15)[:2],cam(DG[0],15)[:2];arrow(c,a,(mix(a[0],b[0],v)-14,mix(a[1],b[1],v)),WH,12);lay(c,'MORE EAST',58,(a[0]+b[0])/2-20,a[1]-66,t,34.9,99,-3)
    hl(c,'THEN WHY LATER?',104,t,36.4,38.45,OG,y=200);return f,c
# ---------- E: the tilt ----------
def Ea(t):
    sp=mix(128,85.5,S(t,38.5,45.0));ti=mix(0,23.4,S(t,39.45,40.5));R_=mix(400,455,S(t,38.5,45));g=Ball(ti,sp,R_,W/2-10,H*.49);f=g.draw();c=ctx(f)
    [gline(c,gp(g,L),YL,4,.9,True) for L in B['INDIA'] if len(L)>60 and len(gp(g,L))>6]
    a=math.radians(ti);d=(-math.sin(a),-math.cos(a));P0=(g.cx,g.cy);r=S(t,38.6,39.3)
    for s_ in(1,-1):p1=(P0[0]+d[0]*R_*s_,P0[1]+d[1]*R_*s_);p2=(P0[0]+d[0]*(R_+150*r)*s_,P0[1]+d[1]*(R_+150*r)*s_);gline(c,[p1,p2],WH,9,r)
    if ti>.5:dash(c,[(P0[0],P0[1]-R_-8),(P0[0],P0[1]-R_-170)],6,.8);c.new_path();c.arc(P0[0],P0[1],R_+118,-math.pi/2-a,-math.pi/2);c.set_line_width(9);rgb(c,YE,1);c.stroke()
    lay(c,'23.4°',74,P0[0]+108,P0[1]-R_-120,t,40.1,99,0)
    for k in range(5):                                   # sunlight coming from the right
        y=P0[1]-330+k*165;q=(t*.9+k*.3)%1;x0=W+30;x1=P0[0]+math.sqrt(max(0,1-((y-P0[1])/R_)**2))*R_+26
        if x1<W-30:arrow(c,(x0,y),(x1+18,y),(255,200,70),9,S(t,38.8+k*.1,39.4+k*.1))
    if t>41:
        for p,col,n in((DG,OG,0),(GN,YE,1)):
            q=g(*p);li=q[0]>g.cx+4;dot(c,q,pop(t,40.9+.2*n)*.85,('Dong','Great Nicobar')[n],(-110,-215)[n],0,50,YE if li else BL)
        lay(c,'NORTH LEANS AWAY',70,W/2,P0[1]-R_-290,t,42.6,45.2,-2);lay(c,'SUNLIGHT',48,W-150,P0[1]-R_+18,t,39.6,45.2,0)
    return f,c
def pE(t):return zc(t,(45.2,90,19.6,38,0,2),(49.2,91.8,19.0,42,5,-1))
def Eb(t):
    cam=pE(t);ist=mix(4.95,5.62,S(t,45.2,49.4));s=sun(JAN,ist);f=lit(cam,painter(cam),s,1,.7);c=ctx(f);india(c,cam,1);tl_(c,cam,s,1);dot(c,cam(*DG),1,'Dong',-10,-72,58,OG);x=t-47.5
    dot(c,cam(*GN),1,'Great Nicobar',-215,64,58,YE if x>0 else BL);spot(c,cam,GN,t,47.5,YE) if x>0 else 0;hl(c,'SOUTH FIRST',118,t,47.55,49.2,YE,y=200);return f,c
def tl_(c,cam,s,al):                                    # the sunrise line itself
    de,L=s;Q=[]
    for la in np.linspace(-24,50,80):
        p=math.radians(la);k=(math.sin(math.radians(-.833))-math.sin(p)*math.sin(de))/(math.cos(p)*math.cos(de))
        if abs(k)<1:Q.append(cam(L-math.degrees(math.acos(k)),la)[:2])
    gline(c,[(clip(a,-4000,5000),clip(b,-4000,6000)) for a,b in Q],(255,190,60),9,al)
# ---------- F: June ----------
def pF(t):return zc(t,(49.2,90.5,19.6,39,2,-1),(53,91.8,20.4,42,5,1),(57.4,91.6,19.4,41,4,-1))
def F(t):
    cam=pF(t);ist=mix(3.5,3.85,S(t,49.3,52.4)) if t<52.4 else mix(3.85,4.12,S(t,52.4,54.4)) if t<54.9 else mix(4.12,5.04,S(t,54.9,56.5));s=sun(JUN,ist);f=lit(cam,painter(cam),s,1,.7);c=ctx(f);india(c,cam,1);tl_(c,cam,s,S(t,50,50.8))
    year(c,'21 JUNE',250,t,49.4,52.2);dot(c,cam(*DG),1,'Dong',-30,-76,62,OG if t<54.2 else YE);spot(c,cam,DG,t,54.2,YE) if t<56 else 0;dot(c,cam(*GN),1,'Great Nicobar',-215,66,58,BL if t<56.5 else YE)
    spot(c,cam,GN,t,56.6,YE);glow(c,'ABOUT 4 AM',128,W/2,200,t,53.6,55.5,OG,-2);glow(c,'ABOUT 5 AM',128,W/2,200,t,56.2,57.45,YE,-2);return f,c
# ---------- G: the calendar ----------
MO='JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
def pG(t):return zc(t,(57.4,90.6,20.4,38,2,1),(62,91.2,20.0,40,4,-1),(64.7,91,20.2,39,3,1))
def G(t):
    cam=pG(t);w=S(t,62.3,63.2);day=mix(JAN,JUN,w);s=sun(day,mix(5.50,4.20,w));f=lit(cam,painter(cam),s,1,.7);c=ctx(f);india(c,cam,1);tl_(c,cam,s,.9);n=t<62.4
    dot(c,cam(*DG),1,'Dong',-20,-76,62,BL if n else OG);dot(c,cam(*GN),1,'Great Nicobar',-215,66,58,YE if n else BL);spot(c,cam,GN if n else DG,t,57.5 if n else 62.5,YE if n else OG)
    for i,m in enumerate(MO):                             # a year in 12 blocks; half blocks for the middle of October
        x=W/2-470+(i%6)*158;y=130+(i//6)*108;q=pop(t,57.5+.045*i)
        if q<=.02:continue
        nic={9:(.45,1),10:(0,1),11:(0,1),0:(0,1),1:(0,1)}.get(i);o=(i-9)%12;a=S(t,57.9+.28*o,58.2+.28*o) if nic else 0;b=S(t,62.4+.07*((i-2)%12),62.7+.07*((i-2)%12))
        c.save();c.translate(x+75,y+48);c.scale(q,q);rr_(c,-72,-47,144,94,16);rgb(c,(16,26,44),.86);c.fill();c.save();rr_(c,-72,-47,144,94,16);c.clip()
        dm=S(t,62.3,62.8)
        if nic:c.rectangle(-72+144*nic[0],-47,144*(nic[1]-nic[0])*a,94);rgb(c,(240,176,20),.95*(1-.78*dm));c.fill()
        for r0,r1 in([(0,nic[0]),(nic[1],1)] if nic else [(0,1)]):
            if r1>r0:c.rectangle(-72+144*r0,-47,144*(r1-r0),94);rgb(c,(240,70,30),.96*b);c.fill()
        c.restore();rr_(c,-72,-47,144,94,16);c.set_line_width(4);rgb(c,WH,.75);c.stroke();su,ww,h=text(m,46,WH,XB)[:3];c.set_source_surface(su,-ww/2,-h/2);c.paint();c.restore()
    return f,c
# ---------- H: end ----------
def H_(t):
    u=S(t,70.0,72.9);cy=[(64.6,0),(66.6,0),(67.8,JUN),(69.5,JUN),(70.6,365),(74,365)];k=max(i for i in range(5) if t>=cy[i][0]);day=mix(cy[k][1],cy[k+1][1],S(t,cy[k][0],cy[k+1][0]));w=(1-math.cos(2*math.pi*day/365*(1 if day<=182 else 1)))/2;ist=mix(5.52,4.2,w)+mix(0,.25,u)
    cam=zc(t,(64.7,91,19.8,40,3,1),(69.6,90.4,19.6,39,1,-1),(73.4,83.6,20.4,27,0,-1));s=sun(day%365,ist);f=lit(cam,painter(cam),s,1,.7);c=ctx(f);india(c,cam,1);tl_(c,cam,s,1);n=w<.5
    dot(c,cam(*DG),1,'Dong',-20,-74,58,BL if n else OG);dot(c,cam(*GN),1,'Great Nicobar',-215,64,54,YE if n else BL);spot(c,cam,GN if n else DG,t,64.7,YE if n else OG)
    di=int(day%365);mm=0
    for i,q in enumerate((31,28,31,30,31,30,31,31,30,31,30,31)):
        if di<q:mm=i;break
        di-=q
    glow(c,f'{di+1} {MO[mm]}',140,W/2,190,t,64.9,99,YE if n else OG,-2);return f,c
CUT=[18.86,29.64,38.5,45.2,49.2,57.4,64.65]
SCN=[lambda t:A(t) if t<7.35 else B_(t),C_,Dv,lambda t:Ea(t),Eb,F,G,H_]
