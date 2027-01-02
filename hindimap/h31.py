import size;size.tall(54.0)
from zk import *
from people import *
RE=(255,70,60);YL=YE;MH=(77.352,34.171)
LD=dict(DAY,sun=(-.55,-.45,.55),sunc=(1.10,.98,.80),amb=(.46,.50,.60),top=(.12,.36,.78),hor=(.80,.88,.96),fog=.0011)
def _nz(n,s,seed):g=np.random.default_rng(seed).normal(size=(n,n)).astype(np.float32);a=cv2.GaussianBlur(np.tile(g,(3,3)),(0,0),s)[n:2*n,n:2*n];return a/np.abs(a).max()
N1,N2=_nz(256,9,3),_nz(256,3.2,5)
def smp(N,x,y,s):
    x,y=np.asarray(x,np.float32)*s+128,np.asarray(y,np.float32)*s+60;i,j=np.floor(x),np.floor(y);u,v=x-i,y-j;i,j=i.astype(int)%256,j.astype(int)%256;k,l=(i+1)%256,(j+1)%256;return (N[j,i]*(1-u)+N[j,k]*u)*(1-v)+(N[l,i]*(1-u)+N[l,k]*u)*v
def mt(x,y,far=1.):
    """bare hills on both sides of the road and behind it"""
    x,y=np.asarray(x,np.float32),np.asarray(y,np.float32);d=np.clip((np.abs(x+5*np.sin(y*.012))-22)/120,0,1);r=1-np.abs(smp(N1,x,y,.55));q=1-np.abs(smp(N2,x,y,.9));h=d**1.25*(78*r**2+20*q)
    b=np.clip((y-330)/240,0,1);return h+far*b**1.1*(120*(1-np.abs(smp(N1,x+90,y,.5)))**1.6+26*q)
GXs=np.concatenate([np.linspace(-420,-130,30),np.linspace(-126,126,120),np.linspace(130,420,30)]);GYs=np.concatenate([np.linspace(-30,330,120),np.linspace(335,700,80)]);X0,Y0=np.meshgrid(GXs,GYs);M0=mt(X0,Y0)
def landc(z0):
    def col(T):
        n=len(T)//2;p=T[:n].mean(1);h=mt(p[:,0],p[:,1]);b=(.5+.5*np.sin(h*.23+p[:,0]*.03+2*smp(N2,p[:,0],p[:,1],.4)))[:,None];k=(.92+.12*smp(N2,p[:,0],p[:,1],2.1))[:,None];a=np.float32((.74,.60,.44))*(1-b)+np.float32((.60,.45,.36))*b;v=np.clip((h-18)/60,0,1)[:,None]*.45;a=a*(1-v)+np.float32((.56,.44,.46))*v;s=np.clip((h-104)/16,0,1)[:,None];a=(a*(1-s)+np.float32((.94,.96,1.))*s)*k;return np.concatenate([a,a]).clip(0,1).astype(np.float32)
    return col
def land(g=.05):return sheet_(X0,Y0,M0+g*Y0-.05,landc(g))
def road(g=.05,y0=-30,y1=420):
    m=Mesh();ys=np.arange(y0,y1,6.)
    for a,b in zip(ys,ys[1:]):
        q=lambda x,y,h=0:(x,y,g*y+.03+h);m.quad(q(-4.2,a),q(4.2,a),q(4.2,b),q(-4.2,b),(70,72,78))
        for x in(-3.9,3.9):m.quad(q(x-.09,a,.03),q(x+.09,a,.03),q(x+.09,b,.03),q(x-.09,b,.03),(240,240,236))
        m.quad(q(-.1,a,.03),q(.1,a,.03),q(.1,a+3,.03),q(-.1,a+3,.03),(250,204,60))
    return m.arr()
def sbox(m,g,y=10.,w=1.55):                                # the painted box where cars stop
    q=lambda x,yy:(x,yy,g*yy+.08)
    for a,b,c_,d in(((-3.5),(-3.3),y,y+5.4),((-.5),(-.3),y,y+5.4),((-3.5),(-.3),y,y+.22),((-3.5),(-.3),y+5.2,y+5.42)):m.quad(q(a,c_),q(b,c_),q(b,d),q(a,d),(255,255,255))
G0=.055;LA,RO=land(G0),road(G0);_s=Mesh();_g=np.random.default_rng(8)
for i in range(420):
    x=_g.choice((-1,1))*(5.5+34*_g.random()**1.6);y=-8+150*_g.random()**1.4;q_=.10+.42*_g.random()**3;_s.ball(x,y,G0*y+.02,q_*1.3,q_,q_*.8,((168,132,98),(140,108,84),(190,156,118))[i%3],n=6,m=4,j=.4,seed=i)
LA=join(LA,_s.arr());_m=Mesh();sbox(_m,G0);BX=_m.arr()
def sign():
    m=Mesh();m.cyl(-7.2,20,G0*20,.10,2.6,(120,124,130),n=7);m.cyl(-10.6,20,G0*20,.10,2.6,(120,124,130),n=7);m.box(-8.9,20,G0*20+1.5,4.4,.14,1.9,(250,206,50));return m.arr()
SG=sign()
def tiltcar(k,x,y,g,rot=90,sc=1.):                          # car on a slope g along y
    v,n,c,m,u=moved(CARS[k],0,0,0,rot,sc);v=v.copy();v[...,2]+=v[...,1]*g;return [v+np.float32((x,y,g*y+.05)),n,c,m,u]
def offbadge(c,x,y,t,a,b,q=1.):
    k=pop(t,a)*(1-S(t,b-.2,b))
    if k<.03:return
    c.save();c.translate(x,y);c.scale(k*q,k*q);rr_(c,-205,-62,410,124,40);rgb(c,(16,20,30),.88);c.fill_preserve();c.set_line_width(7);rgb(c,RE,1);c.stroke();c.new_path();c.arc(-138,4,30,-1.1,4.25);c.set_line_width(10);rgb(c,RE,1);c.stroke();path(c,[(-138,-38),(-138,-4)]);c.stroke();c.restore();lay(c,'ENGINE OFF',46,x+38*q,y,t,a+.1,b,0,1)
def HOOK(t,a=0.,b=None,end=False):
    b=b or CUT[0];u=S(t,a,b);y=13+20*clip((t-a-.5)/4.3)**1.5;v=V3((mix(7.5,5.8,u),mix(-9,-3,u),mix(3.4,3.8,u)),(-1.2,mix(30,44,u),mix(4.2,5.4,u)),1180,1080);f=v.draw(join(LA,RO,BX,SG,tiltcar(1,-1.9,y,G0)),LD,t,sb=(0,30,80),rock=1.);c=ctx(f);p=v(-1.9,y,G0*y+1.9)
    if not end:
        offbadge(c,clip(p[0],250,W-250),p[1]-150,t,.15,CUT[0]);q,r=v(1.6,y+1,G0*y+.3),v(1.6,y+15,G0*(y+15)+.3);k=S(t,2.6,3.2);k>0 and arr2(c,q[:2],(mix(q[0],r[0],k),mix(q[1],r[1],k)),26,YE)
        L2(c,'ENGINE OFF,|BUT...',t,.05,1.75,WH);L2(c,'THE CAR CLIMBS|ON ITS OWN?!',t,1.85,b,YE)
    return f,c,v,p
def H0(t):return HOOK(t)[:2]
def MAPL(t):
    a,b=CUT[0],CUT[1];cam=zc(t,(a,80,22.5,33,8,0),(6.4,77.6,35.2,128,10,0),(b,77.6,35.3,150,10,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,5,.6);u=S(t,a+.4,a+1.1);area(c,cam,B['LADAKH'],CYN,.16*u,7,u);p,q=cam(*MH)[:2],cam(77.577,34.152)[:2];k=S(t,7.1,7.9);k>0 and dash(c,[q,(mix(q[0],p[0],k),mix(q[1],p[1],k))],10,1,WH)
    tgm(c,cam,'MAGNETIC HILL',MH,t,5.9,b,YE,60,250,-80);tgm(c,cam,'LEH',(77.577,34.152),t,7.05,b,CYN,56,120,110);L2(c,'LADAKH',t,a+.1,6.9,CYN,170,250);L2(c,'ONLY 30 KM|FROM LEH',t,7.0,b,WH);return f,c
def magnet(m,x,y,z,q=1.,t=0.):                              # horseshoe magnet, open side towards -y
    a=np.linspace(-math.pi/2,math.pi/2,17);P=[(x-q*3.2,y,z+q*1.9)]+[(x+q*3.2*math.sin(k),y,z+q*(3.4+3.2*math.cos(k))) for k in a]+[(x+q*3.2,y,z+q*1.9)]
    m.tube(P,1.15*q,(220,40,40),n=14)
    for s in(-1,1):m.tube([(x+q*3.2*s,y,z+q*1.95),(x+q*3.2*s,y,z)],1.17*q,(236,238,242),n=14)
def MAG(t):
    a,b=CUT[1],CUT[2];u=S(t,a,b);y=14+16*clip((t-11.9)/2.1)**1.6;k=pop(t,10.5,.45);m=Mesh();k>.05 and magnet(m,-1.5,70,G0*70-1.,2.3*k);v=V3((mix(9,7,u),mix(-6,-2,u),mix(6.0,5.4,u)),(-1.5,46,7.0),1180,1080);f=v.draw(join(LA,RO,BX,tiltcar(1,-1.9,y,G0),m.arr()),LD,t,sb=(0,30,80),rock=1.);c=ctx(f)
    if t>11.7:
        for i in range(4):
            q=((t*.9+i/4)%1);yy=mix(50,y+3,q);p,r=v(-4.6,yy,G0*yy+2.5),v(1.6,yy,G0*yy+2.5)
            if p and r:c.new_path();c.save();c.translate((p[0]+r[0])/2,p[1]);c.scale(1,.34);c.arc(0,0,abs(r[0]-p[0])*.75,0,7);c.restore();c.set_line_width(7);rgb(c,CYN,.85*math.sin(math.pi*q));c.stroke()
    L2(c,'PEOPLE SAY:',t,a+.1,10.5,WH);L2(c,'A MAGNET IN|THIS HILL!',t,10.55,12.2,RE);L2(c,'...PULLS THE CAR',t,12.3,b,YE);return f,c
def gauge(c,x,y,r,val,t):
    c.new_path();c.arc(x,y,r+22,0,7);rgb(c,(18,24,36),.95);c.fill_preserve();c.set_line_width(10);rgb(c,WH,1);c.stroke()
    for a0,a1,cc in((.80,1.42,(80,220,120)),(1.42,1.80,YE),(1.80,2.20,RE)):c.new_path();c.arc(x,y,r*.84,a0*math.pi,a1*math.pi);c.set_line_width(r*.17);rgb(c,cc,1);c.stroke()
    a=(.80+1.40*val)*math.pi;path(c,[(x-.16*r*math.cos(a),y-.16*r*math.sin(a)),(x+.74*r*math.cos(a),y+.74*r*math.sin(a))]);c.set_line_width(13);rgb(c,WH,1);c.stroke();c.new_path();c.arc(x,y,r*.10,0,7);rgb(c,WH,1);c.fill()
def tripod(m,x,y,z,top='box',q=1.):
    for k in range(3):a=k*2.094+.5;m.tube([(x,y,z+1.35*q),(x+.55*q*math.cos(a),y+.55*q*math.sin(a),z)],.035*q,(214,170,70),n=5)
    m.box(x,y,z+1.33*q,.34*q,.30*q,.30*q,(250,196,40));m.cyl(x,y,z+1.62*q,.06*q,.10*q,(40,44,52),n=8);m.tube([(x,y-.2*q,z+1.49*q),(x,y+.26*q,z+1.49*q)],.075*q,(40,44,52),n=8)
def MEAS(t):
    a,b=CUT[2],CUT[3];u=S(t,a,b);m=Mesh();z=lambda y:G0*y;tripod(m,.9,11,z(11),q=1.15);pman(m,2.1,11.2,z(11.2),(60,120,200),ph=0,face=180,arm=1.);pman(m,-2.6,15.5,z(15.5),(226,110,50),ph=.3*math.sin(t*2),face=-60,arm=.4);v=V3((mix(5.0,2.4,u),mix(2.2,3.6,u),mix(3.2,3.0,u)),(0,20,3.1),1180,1180);f=v.draw(join(LA,RO,SG,m.arr()),LD,t,sb=(0,14,36),rock=1.);c=ctx(f)
    n=S(t,14.9,16.2);val=.30*n+.035*math.sin(t*5)*n;k=pop(t,14.5,.4);k>.05 and (c.save(),c.translate(W/2,800),c.scale(k,k),gauge(c,0,0,205,val,t),c.restore());lay(c,'MAGNETIC FIELD',46,W/2,1060,t,14.8,b,0,1)
    L2(c,'SCIENTISTS|MEASURED IT',t,a+.1,17.45,WH);L2(c,'RESULT:|NORMAL!',t,17.55,b,GR);return f,c
def SURV(t):
    a,b,m_=CUT[3],CUT[4],TM
    if t<m_:
        u=S(t,a,m_);v=V3((mix(4.6,2.6,u),mix(-7,0,u),mix(4.4,4.0,u)),(-.4,40,4.9),1180,1080);f=v.draw(join(LA,RO,BX,tiltcar(1,-1.9,14,G0)),LD,t,sb=(0,30,80),rock=1.);c=ctx(f);k=S(t,a+.5,a+1.1)
        for x in(-4.1,4.1):P=[v(x,y,G0*y+.1) for y in np.linspace(3,230,40)];gline(c,[p[:2] for p in P if p],YE,13,k*(.75+.25*math.sin(t*9)))
        L2(c,'THE REAL SECRET:|THE ROAD!',t,a+.1,m_,YE);return f,c
    u=S(t,m_,b);x=mix(-20,6,clip((t-m_)/2.4)**1.5);v=V3((x*.5,-44,9),(x*.5,5,1.5-.0575*x),1180,1080);f=v.draw(join(DN,scar(1,x,-.115)),SV,t,sb=(0,8,60),rock=1.);c=ctx(f);p,q=v(x+6,0,-.115*(x+6)+1.),v(x+15,0,-.115*(x+15)+1.);arr2(c,p[:2],q[:2],30,RE,.95);L2(c,'IT GOES|SLIGHTLY DOWN!',t,m_+.03,b,RE);note(c,t,m_,b,'Simple drawing, slope exaggerated');return f,c
# ---------- side view: the cut-open road. x along the road (0..70 stands for 350 m)
SV=dict(LD,fog=.0012)
def hillb(x,y):return 26*np.exp(-((y-95)/30)**2)*(1.05+.55*np.sin(x*.055+1)+.25*np.sin(x*.14))+4*np.exp(-((y-40)/16)**2)*(1+np.sin(x*.11))
def side(slope,lslope,mount=1.):
    """road with its own slope over land with a stronger slope, cut along y=0"""
    xs=np.concatenate([np.linspace(-90,-44,10),np.linspace(-42,42,50),np.linspace(44,90,10)]);ys=np.concatenate([np.linspace(0,14,12),np.linspace(16,140,46)]);X,Y=np.meshgrid(xs,ys);rz=slope*X;lz=lslope*X-1.2;w=S_np((Y-7)/9);Z=rz*(1-w)+lz*w+hillb(X,Y)*mount
    def col(T):n=len(T)//2;p=T[:n].mean(1);k=(.93+.10*smp(N2,p[:,0],p[:,1],3.))[:,None];b=np.clip((p[:,1]-40)/60,0,1)[:,None];q=(np.float32((.80,.65,.47))*(1-b)+np.float32((.62,.47,.42))*b)*k;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    A=sheet_(X,Y,Z,col);m=Mesh()
    for p,q in zip(xs,xs[1:]):
        for d0,d1,cc in((0,1.6,(178,136,92)),(1.6,4.6,(150,112,80)),(4.6,120,(122,92,72))):m.quad((p,0,slope*p-d1),(q,0,slope*q-d1),(q,0,slope*q-d0),(p,0,slope*p-d0),cc,5)
        if p>-60 and q<60:m.quad((p,.5,slope*p+.10),(q,.5,slope*q+.10),(q,5.6,slope*q+.10),(p,5.6,slope*p+.10),(70,72,78));m.quad((p,3.0,slope*p+.14),(p+1.,3.0,slope*(p+1.)+.14),(p+1.,3.2,slope*(p+1.)+.14),(p,3.2,slope*p+.14),(250,204,60))
    return join(A,m.arr())
def S_np(x):x=np.clip(x,0,1);return x*x*(3-2*x)
DN=side(-.115,-.20)
def scar(k,x,s,y=3.,sc=2.1,d=1):
    v,n,c,m,u=moved(CARS[k],0,0,0,0 if d>0 else 180,sc);v=v.copy();v[...,2]+=v[...,0]*s;return [v+np.float32((x,y,s*x+.12)),n,c,m,u]
def PROF(t):
    a,b=CUT[4],CUT[5];u=S(t,a,b);x=mix(-24,16,clip((t-27.2)/5.2)**1.5) if t>27.2 else -24;v=V3((mix(-2,1,u),-62,mix(13,11,u)),(0,6,1.5),1180,1080);f=v.draw(join(DN,scar(1,x,-.115)),SV,t,sb=(0,10,80),rock=1.);c=ctx(f);P=lambda X,z=0.:v(X,0,z)[:2]
    k=S(t,26.95,27.8);zt=-.115*-24;meas(c,v,(-24,0,zt+6.5),(24,0,zt+6.5),k,WH,11,24);lay(c,'350 M',92,W/2,P(0,zt+6.5)[1]-64,t,27.5,b,0,1)
    k=S(t,27.9,28.5);k>0 and (dashline(c,[P(-24,zt),(mix(P(-24,zt)[0],P(24,zt)[0],k),mix(P(-24,zt)[1],P(24,zt)[1],k))],8,CYN));k=S(t,28.4,28.95);meas(c,v,(24,0,zt),(24,0,-.115*24),k,RE,13,24);lay(c,'10 M',96,P(20,0)[0]-20,P(20,-5.6)[1]+40,t,28.75,b,0,1)
    L2(c,'A SIMILAR ROAD IN|OMAN, MEASURED:',t,a+.05,TO,WH);L2(c,'IN 350 METRES,|10 M DOWN!',t,TO+.05,29.85,YE);L2(c,'LOOKS LIKE UP.|IT IS DOWN!',t,29.95,b,RE);note(c,t,a+.1,b,'Hashir Hill, Oman. Simple drawing, slope exaggerated');return f,c
# ---------- the brain and the horizon
def plain():
    X,Y=np.meshgrid(np.linspace(-900,900,60),np.concatenate([np.linspace(-20,200,60),np.linspace(220,4000,50)]));Z=0*X-.08
    def col(T):n=len(T)//2;p=T[:n].mean(1);k=(.95+.10*smp(N2,p[:,0],p[:,1],.8))[:,None];q=np.float32((.78,.66,.46))*k;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return sheet_(X,Y,Z,col)
PL=plain();RF=road(0.,-30,900)
def wallm(h):
    X,Y=np.meshgrid(np.linspace(-420,420,130),np.linspace(150,560,70));Z=(mt(X*.8,Y+190)+20*S_np((Y-150)/60))*h-1.;return sheet_(X,Y,Z,lambda T:landc(0)(T+np.float32((0,190,0))))
WL=wallm(1.)
def BRAIN(t):
    a,b=CUT[5],CUT[6];u=S(t,a,b);v=V3((0,-10,4.2),(0,60,mix(4.6,6.,S(t,38.6,39.6))),1180,1130);h=S(t,39.0,40.3);w=None
    if h>0:w=[q.copy() for q in WL];w[0][...,2]=w[0][...,2]*h-3*(1-h)
    f=v.draw(join(PL,RF,w) if w is not None else join(PL,RF),dict(LD,fog=.00035),t,sb=(0,30,80),rock=1.);c=ctx(f);yy=v(0,4000,0)[1]
    e=(1-S(t,34.9,35.2));k=pop(t,a+.3,.35)*e
    if k>.03:                                              # big eye
        c.save();c.translate(W/2,820);c.scale(k,k);c.new_path();c.move_to(-280,0);c.curve_to(-130,-190,130,-190,280,0);c.curve_to(130,190,-130,190,-280,0);c.close_path();rgb(c,(252,252,255),1);c.fill_preserve();c.set_line_width(16);rgb(c,(30,26,34),1);c.stroke();x=34*math.sin(t*3.2);c.new_path();c.arc(x,0,98,0,7);rgb(c,(112,70,38),1);c.fill();c.new_path();c.arc(x,0,48,0,7);rgb(c,(12,10,14),1);c.fill();c.new_path();c.arc(x+28,-30,18,0,7);rgb(c,WH,.95);c.fill();c.restore()
    k=S(t,36.4,37.2);al=1-S(t,39.1,39.7);k>0 and gline(c,[(W/2-W*.5*k,yy),(W/2+W*.5*k,yy)],CYN,11,al);lay(c,'HORIZON',84,W/2,yy-64,t,36.8,39.5,0,1)
    L2(c,'WHY ARE OUR|EYES FOOLED?',t,a+.05,35.05,WH);L2(c,'THE BRAIN USES|THE HORIZON',t,35.2,38.65,CYN);L2(c,'HERE, MOUNTAINS|HIDE IT!',t,38.78,b,YE);return f,c
def TILT(t):
    a,b=CUT[6],CUT[7];k=S(t,45.2,46.6);ang=math.degrees(math.atan(.20))*(1-k);x=mix(-20,8,S(t,a+.2,45.0))+9*k;v=V3((0,-64,10),(0,6,1.5),1180,1080,roll=-ang);f=v.draw(join(DN,scar(1,x,-.115)),SV,t,sb=(0,10,80),rock=1.);c=ctx(f)
    p,q=v(-26,0,-.115*-26+3),v(26,0,-.115*26+3);al=S(t,43.9,44.3)*(1-S(t,45.1,45.4))
    if al>0:arr2(c,(p[0]+40,p[1]-90),(q[0]-40,q[1]-90),22,YE,al)
    if t>46.3:z=S(t,46.3,46.7);arr2(c,(p[0]+40,p[1]-90),(mix(p[0]+60,q[0]-40,z),mix(p[1]-88,q[1]-90,z)),22,RE,1)
    bx,by=W/2,1560;c.save();c.translate(bx,by);c.rotate(0);rr_(c,-230,-52,460,104,52);rgb(c,(196,232,70),.96);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke()
    for s in(-1,1):path(c,[(s*62,-48),(s*62,48)]);c.set_line_width(6);rgb(c,(30,50,20),.9);c.stroke()
    off=150*(1-k);c.save();c.translate(-off,0);c.scale(1.35,1);c.new_path();c.arc(0,0,36,0,7);c.restore();rgb(c,(244,255,214),1);c.fill_preserve();c.set_line_width(5);rgb(c,(40,70,20),.8);c.stroke();c.restore()
    L2(c,'THE LAND AROUND|TILTS TOO',t,a+.05,43.8,WH);L2(c,'SO DOWN|LOOKS LIKE UP!',t,43.95,45.5,YE);L2(c,'NOW LEVEL|THE PICTURE...',t,45.55,b,CYN);note(c,t,a+.1,b,'Simple drawing, slope exaggerated');return f,c
def ROLL(t):
    a,b=CUT[7],CUT[8];u=S(t,a,b);x=mix(-18,22,clip((t-a)/3.1)**1.4);v=V3((x*.6-2,mix(-34,-30,u),mix(8,7,u)),(x*.6,4,1.5-.115*x*.6),1180,1080);f=v.draw(join(DN,scar(1,x,-.115)),SV,t,sb=(0,8,60),rock=1.);c=ctx(f);p,q=v(x+6,0,-.115*(x+6)+1.),v(x+15,0,-.115*(x+15)+1.);p and q and arr2(c,p[:2],q[:2],30,RE,.95);L2(c,'NOT CLIMBING...',t,a+.05,49.15,WH,140,250);L2(c,'IT IS JUST|ROLLING DOWN!',t,49.28,b,YE);note(c,t,a+.1,b,'Simple drawing, slope exaggerated');return f,c
def END(t):f,c,v,p=HOOK(t,CUT[8]-1.2,54.,True);L2(c,'HAVE YOU SEEN|THIS PLACE?',t,CUT[8]+.1,99,YE);return f,c
TM,TO=22.58,26.86
CUT=[4.8,9.35,14.1,21.03,24.78,32.95,41.38,47.3,50.6]
SCN=[H0,MAPL,MAG,MEAS,SURV,PROF,BRAIN,TILT,ROLL,END]
