import size;size.tall(54.0)
from zk import *
from people import *
RE=(255,70,60);YL=YE
GH=dict(DAY,sun=(-.62,-.42,.50),sunc=(1.10,.98,.80),amb=(.44,.50,.56),top=(.20,.46,.80),hor=(.84,.90,.94),fog=.0016)
FI=dict(GH,top=(.14,.09,.13),hor=(.62,.30,.18),sunc=(.95,.66,.50),amb=(.40,.34,.38),fog=.003)
def _nz(n,s,seed):g=np.random.default_rng(seed).normal(size=(n,n)).astype(np.float32);a=cv2.GaussianBlur(np.tile(g,(3,3)),(0,0),s)[n:2*n,n:2*n];return a/np.abs(a).max()
N1,N2=_nz(256,11,7),_nz(256,3.,5)
def smp(N,x,y,s):
    x,y=np.asarray(x,np.float32)*s+128,np.asarray(y,np.float32)*s+60;i,j=np.floor(x),np.floor(y);u,v=x-i,y-j;i,j=i.astype(int)%256,j.astype(int)%256;k,l=(i+1)%256,(j+1)%256;return (N[j,i]*(1-u)+N[j,k]*u)*(1-v)+(N[l,i]*(1-u)+N[l,k]*u)*v
S_=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
LH=9.6;TOPZ=6*LH
def stp(h):q=h/LH;n=np.floor(q);f=q-n;return LH*(n+np.where(f<.80,f/.80*.20,.20+(f-.80)/.20*.80))      # bench, then cliff
def h0(x,y):
    """smooth shape of the hills before the steps: a ridge on each side, a valley in the middle"""
    x,y=np.asarray(x,np.float32),np.asarray(y,np.float32);w=34+.10*np.clip(y,0,400)*0+12*smp(N1,x*0,y,.55)+9*np.sin(y*.035+1);d=np.abs(x-10*np.sin(y*.018))-w+10*smp(N1,x,y,1.1)+4*smp(N2,x,y,.7);return TOPZ*1.02*S_(d/78)
def peak(x,y,X,Y,R0,hh):return hh*np.clip(1-np.hypot((x-X)*(1+.25*smp(N1,x,y,1.)),y-Y)/R0,0,1)**.85
gx=np.linspace(-150,150,420);gy=np.concatenate([np.linspace(-20,170,300),np.linspace(173,420,80)]);XX,YY=np.meshgrid(gx,gy)
def shape(er=1.,pk=1.):
    h=h0(XX,YY)
    if pk:h=np.maximum(h,peak(XX,YY,4,150,95,TOPZ*1.12)*pk)
    return np.minimum(stp(h+(1-er)*TOPZ*1.1),TOPZ+.6*smp(N1,XX,YY,1.5))
def rockc(green=1.,wet=0.):
    def col(T):
        n=len(T)//2;A=T[:n];p=(A.mean(1)+T[n:].mean(1))/2;nr=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]);nz=np.abs(nr[:,2])/(np.linalg.norm(nr,axis=1)+1e-6);k=S_((nz-.66)/.18)[:,None];g=np.float32((.38,.56,.24))*(.9+.18*smp(N2,p[:,0],p[:,1],2.)[:,None]);b=np.float32((.58,.50,.38));gg=g*green+b*(1-green);l=(np.floor(p[:,2]/LH)%2)[:,None];r=(np.float32((.34,.29,.28))*l+np.float32((.42,.35,.32))*(1-l))*(.92+.16*smp(N2,p[:,0]*3,p[:,2]*3,1.)[:,None]);q=gg*k+r*(1-k);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return col
HILL=sheet_(XX,YY,shape(),rockc())
def trees():
    m=Mesh();g=np.random.default_rng(3);h=shape()
    for i in range(260):
        x,y=g.uniform(-60,60),g.uniform(-10,190);a,b=int(np.searchsorted(gx,x)),int(np.searchsorted(gy,y));z=float(h[b,a])
        if abs(h[b,min(a+3,419)]-h[b,a-3])>1.6:continue
        q=.42+.35*g.random();m.ball(x,y,z+1.6*q,1.9*q,1.9*q,1.5*q,((66,112,46),(84,130,54),(58,100,48))[i%3],n=7,m=5,j=.35,seed=i)
    return m.arr()
TR=trees()
def birds(c,t):
    for i in range(6):x=(W*(.1+.13*i)+46*t)%(W+200)-100;y=640+34*math.sin(i*2.1)+12*math.sin(t+i);w=15+8*math.sin(t*7+i);path(c,[(x-24,y-w*.6),(x,y),(x+24,y-w*.6)]);c.set_line_width(5);rgb(c,(30,34,44),.8);c.stroke()
def steplines(c,v,t,k,al=.95):                              # glowing lines along the steps of the middle hill
    for n in range(1,6):
        u=clip(k*6-n);R0=95*(1-(n*LH/(TOPZ*1.12))**(1/.85))+1.5;P=[]
        if u<=0:continue
        for a in np.linspace(-2.6,-.55,46):
            x,y=4+R0*math.cos(a),150+R0*math.sin(a);p=v(x,y,n*LH+1.)
            if p and v.D[int(clip(p[1],0,H-1)),int(clip(p[0],0,W-1))]>p[2]-9:P.append(p[:2])
        len(P)>3 and gline(c,part(P,u),YE,8,al)
def HOOK(t):
    u=S(t,0,CUT[0]);v=V3((mix(-26,-8,u),mix(-10,22,u),mix(74,60,u)),(4,150,mix(25,28,u)),1180,1180);f=v.draw(join(HILL,TR),GH,t,sb=(0,110,130),rock=1.5);c=ctx(f);birds(c,t);steplines(c,v,t,S(t,.9,2.6));L2(c,'GIANT STEPS IN|MAHARASHTRA...',t,.05,1.85,WH);L2(c,'WHO MADE|THEM?',t,1.95,CUT[0],YE);return f,c
def hotc(t,hot=1.,sc=3.):
    def col(T):n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;k=(np.clip(.52+1.15*smp(N2,p[:,0]/sc+t*.25,p[:,1]/sc-t*.45,1.),0,1)*hot)[:,None];q=np.float32((1.15,.40,.06))*k+np.float32((.19,.16,.17))*(1-k);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    return col
def ANS(t):
    a,b=CUT[0],CUT[1];u=S(t,a,b);k=S(t,5.1,5.7);v=V3((mix(-8,-2,u),mix(22,30,u),mix(60,55,u)),(4,150,28),1180,1180)
    f=v.draw(join(HILL,TR),GH,t,sb=(0,110,130),rock=1.5)
    if k>0:g=v.draw(sheet_(XX,YY,shape(),hotc(t,1.,9.)),FI,t,sb=(0,110,130),rock=1.5);f[...,:3]=(f[...,:3]*(1-k)+g[...,:3]*k).astype(np.uint8)
    c=ctx(f);m=S(t,a+.1,a+.5)*(1-S(t,5.1,5.35))
    if m>0:                                                 # not a person
        x,y=W/2,960;c.save();c.translate(x,y);c.scale(1.25*m,1.25*m);c.new_path();c.arc(0,-150,62,0,7);rgb(c,WH,.95);c.fill();rr_(c,-88,-70,176,220,70);rgb(c,WH,.95);c.fill();c.new_path();c.arc(0,-30,250,0,7);c.set_line_width(28);rgb(c,RE,1);c.stroke();path(c,[(-176,146),(176,-206)]);c.stroke();c.restore()
    L2(c,'NOT HUMANS...',t,a+.05,5.3,WH,140,250);L2(c,'LAVA!',t,5.4,b,HOT,260,260);return f,c
# ---------- cracks in the ground
CX=lambda y,i:(-20+21*i)+4*np.sin(y*.10+i*2)+2*np.sin(y*.27+i)
def FISS(t):
    a,b=CUT[1],CUT[2];u=S(t,a,b);op=S(t,8.6,9.6);fl=S(t,10.9,12.8);X,Y=np.meshgrid(np.linspace(-120,120,260),np.concatenate([np.linspace(-20,110,170),np.linspace(113,360,50)]));Z=.7*smp(N1,X,Y,1.4)+np.clip((Y-170)/120,0,1)*14*(1+smp(N1,X,Y,.8));D=np.min([np.abs(X-CX(Y,i))+np.clip(Y-120,0,99)*.3 for i in range(3)],0)
    Z=Z-4.*op*np.exp(-(D/1.5)**2)+1.3*fl*np.clip(1-D/(16*fl+.1),0,1)
    def col(T):
        n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;d=np.min([np.abs(p[:,0]-CX(p[:,1],i)) for i in range(3)],0);k=S_((1.6*op+15*fl-d+2.5*smp(N2,p[:,0],p[:,1],2.))/1.6)[:,None]*min(1,op*2);g=(np.float32((.46,.50,.28))+.05*smp(N2,p[:,0],p[:,1],3.)[:,None]);w=np.clip(.62+1.0*smp(N2,p[:,0]/2+t*.3,p[:,1]/2-t*.3,1.),0,1)[:,None];r=np.float32((1.15,.42,.06))*w+np.float32((.24,.17,.16))*(1-w);q=g*(1-k)+r*k;return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    L=mixL(GH,FI,S(t,8.3,9.8));v=V3((mix(-14,4,u),mix(-34,-26,u),mix(20,30,u)),(0,40,mix(2,0,u)),1180,1180);f=v.draw(sheet_(X,Y,Z,col),L,t,sb=(0,30,80),rock=1.5);c=ctx(f);P_,Q_=[],[];g=np.random.default_rng(4)
    if op>.3:
        for i in range(190):                                # fountains along the cracks
            w=g.random(6);j=i%3;y0=4+100*w[1]**1.3;q=(t*(.9+.3*w[2])+w[0])%1;h=9*q*(1-q)*4*(.35+.65*w[3])*op;p=v(float(CX(y0,j))+(w[4]-.5)*9*q,y0,h)
            if p:r=v.f/p[2]*(.16+.28*w[5]);c.new_path();c.arc(p[0],p[1],max(2,r),0,7);rgb(c,((255,210,90),(255,140,40),(255,90,30))[i%3],.95);c.fill()
        for i in range(26):w=g.random(4);q=(t*.16+w[0])%1;P_.append((float(CX(10+80*w[1],i%3))+6*q,10+80*w[1],3+24*q,3+7*q,.34*math.sin(math.pi*q)*op))
        puffs(c,v,P_,(104,84,84),t)
    L2(c,'6.5 CRORE|YEARS AGO',t,a+.05,8.5,YE);L2(c,'LONG CRACKS|OPENED...',t,8.55,10.85,WH);L2(c,'AND LAVA|POURED OUT!',t,10.9,b,HOT);return f,c
# ---------- a block of ground, layer on layer
BXs=np.linspace(-15,15,60);BYs=np.linspace(0,22,46);BX_,BY_=np.meshgrid(BXs,BYs)
LC_=((74,66,68),(96,84,82),(64,58,62),(88,76,74),(70,62,66),(102,90,86),(60,54,58),(84,72,72))
def block(t,hs,hot,top=None):
    """hs = thickness of each layer from below; hot = glow of the newest one"""
    m=Mesh();z=0.;wv=lambda x,z_:.10*math.sin(x*.5+z_*2)
    for i,h in enumerate([2.2]+list(hs)):
        if h<=.01:continue
        cc=(150,118,84) if i==0 else LC_[(i-1)%8];hh=hot if i==len(hs) else 0;cc=tuple(mix(p,q,hh) for p,q in zip(cc,(255,110,20)));z0,z1=z,z+h
        for p,q in zip(BXs,BXs[1:]):m.quad((p,0,z0+(wv(p,z0) if i else 0)),(q,0,z0+(wv(q,z0) if i else 0)),(q,0,z1+wv(q,z1)),(p,0,z1+wv(p,z1)),cc,5)
        for p,q in zip(BYs,BYs[1:]):
            for X,s in((-15,1),(15,-1)):m.quad((X,p,z0),(X,q,z0),(X,q,z1+wv(X,z1)),(X,p,z1+wv(X,z1)),tuple(int(k*.88) for k in cc),5)
        z=z1
    n=len([h for h in hs if h>.01]);Z=z+.10*np.sin(BX_*.5+z*2)+(.16*smp(N2,BX_,BY_,4.) if n else .2*smp(N2,BX_,BY_,4.));return join(sheet_(BX_,BY_,Z,hotc(t,hot,1.2) if n else (lambda T:np.tile(np.float32((.46,.52,.28)),(len(T),1)))),m.arr()),z
FLD=(lambda X,Y:sheet_(X,Y,0*X-.05,lambda T:np.tile(np.float32((.30,.34,.40)),(len(T),1))))(*np.meshgrid(np.linspace(-200,200,10),np.linspace(-60,400,10)))
ST=dict(GH,top=(.08,.13,.22),hor=(.20,.28,.38),fog=.003,sunc=(1.1,1.0,.88))
def LAY(t):
    a,b=CUT[2],CUT[3];T0=[(12.8,1.5,1.0),(16.45,.8,1.0),(17.75,.55,1.0)]+[(18.65+.17*i,.16,.9) for i in range(9)];hs=[];hot=0
    for t0,d,h in T0:
        if t>t0:hs.append(h*S(t,t0,t0+d));hot=1-S(t,t0+d*.9,t0+d+1.1)
    A,z=block(t,hs,hot);zz=2.2+sum(h*S(t,t0,t0+d) for t0,d,h in T0);u=S(t,a,b);v=V3((mix(-15,13,u),mix(-27,-32,u),mix(9.5,17,u)),(0,7,mix(2.2,5.2,S(t,16,20))),1180,1130);f=v.draw(join(FLD,A),ST,t,sb=(0,8,30),rock=2.);c=ctx(f)
    if hot>.05 and hs:g=np.random.default_rng(6);puffs(c,v,[(-13+26*w[1],2+18*w[2],z+5*((t*.35+w[0])%1),.8+1.6*((t*.35+w[0])%1),.30*hot*math.sin(math.pi*((t*.35+w[0])%1))) for w in g.random((22,4))],(190,180,178),t)
    L2(c,'LAVA SPREADS,|COOLS...',t,a+.05,14.9,HOT);L2(c,'...ONE LAYER|OF STONE',t,15.0,16.35,WH);hl(c,'2ND LAYER',190,t,16.45,17.68,YE,y=270);hl(c,'3RD LAYER',190,t,17.75,18.6,YE,y=270);L2(c,'HUNDREDS|OF LAYERS!',t,18.7,b,CYN);note(c,t,a+.1,b,'Simple drawing');return f,c
def tower(m,x,y,h):                                         # plain slim tower that gets thinner in steps
    z=0
    for i in range(9):r=(1.25-.125*i);dh=h*(.125 if i<8 else 0);m.cyl(x,y,z,r,dh,(176,196,214) if i%2 else (206,220,232),n=12,r2=r*.97);z+=dh if dh else 0
    m.tube([(x,y,z-.05),(x,y,h)],[.16,.03],(230,236,242),n=6)
def THICK(t):
    a,b=CUT[3],CUT[4];n=34;hh=20./n;G=block(t,[hh]*n,0)[0];k1,k2=pop(t,24.35,.45),pop(t,24.95,.45);u=S(t,a,b);m=Mesh();TW=8.28
    if k1>.03:tower(m,19.5,2,TW*min(1,k1))
    if k2>.03:o=Mesh();tower(o,0,0,TW*min(1,k2));q=moved(o.arr(),19.5,2,TW);m.v.append(q[0]);m.n.append(q[1]);m.c.append(q[2]);m.m.append(q[3]);m.u.append(q[4])
    q=S(t,24.0,24.6);v=V3((mix(-8,3,u)+3*q,mix(-36,-52,S(t,a,24.6)),mix(11,13,u)),(1.5*(1-q)+4.5*q,4,11.5),1180,mix(1130,1160,q));f=v.draw(join(FLD,G,m.arr()) if m.v else join(FLD,G),ST,t,sb=(0,8,40),rock=2.);c=ctx(f);meas(c,v,(-16.5,0,2.2),(-16.5,0,22.2),S(t,22.3,23.2),RE,13,26);p=v(-16.5,0,13);lay(c,'2 KM',100,p[0]+150,p[1],t,22.9,b,0,1)
    if k2>.5:p=v(19.5,2,TW*2+1.4);lay(c,'2 x BURJ KHALIFA',46,min(W-215,p[0]),p[1]-30,t,25.2,b,0,1)
    L2(c,'IN THE|WESTERN GHATS',t,a+.05,22.15,WH);L2(c,'THIS PILE IS|2 KM THICK!',t,22.25,24.2,YE);L2(c,'TALLER THAN TWO|BURJ KHALIFAS!',t,24.3,b,CYN);note(c,t,a+.1,b,'Simple drawing, heights to scale');return f,c
DT=[[(73.35,17.0),(73.0,18.2),(72.85,19.2),(72.85,20.6),(73.2,21.7),(73.6,22.4),(74.3,23.2),(74.6,24.3),(75.8,24.8),(77.3,24.5),(78.3,23.9),(79.6,23.5),(80.8,23.0),(81.1,22.4),(79.9,22.0),(78.9,21.4),(78.7,20.6),(78.3,19.7),(77.8,18.6),(77.2,17.6),(76.6,17.0),(75.6,16.2),(74.5,15.9),(73.8,16.2),(73.35,17.0)],[(69.5,22.0),(70.2,22.5),(71.3,22.5),(71.9,22.0),(71.9,21.4),(71.0,21.0),(70.4,21.1),(69.8,21.6),(69.5,22.0)]]
def AREA(t):
    a,b=CUT[4],CUT[5];cam=zc(t,(a,80,21.5,34,0,0),(29.0,76.6,20.6,62,5,0),(b,76.4,20.3,72,6,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.03,5,.8);k=S(t,27.5,28.6);area(c,cam,[smooth(q) if len(q)>12 else q for q in DT],(255,96,36),(.46+.05*math.sin(t*5))*k,7,k);u=S(t,31.35,31.9);area(c,cam,B['MAHARASHTRA'],WH,.05*u,9,u);u>0 and lay(c,'MAHARASHTRA',54,*[q+d for q,d in zip(cam(75.9,19.3)[:2],(0,0))],t,31.5,b,-4,1);L2(c,'LAVA ROCK|STILL COVERS...',t,a+.05,28.35,WH);L2(c,'5 LAKH|SQ KM!',t,28.5,31.1,HOT);L2(c,'BIGGER THAN|MAHARASHTRA!',t,31.25,b,YE);lay(c,'Lava area drawn approximately',38,W/2,H-150,t,27.8,b,0,.85);return f,c
EX=np.linspace(-90,90,170);EY=np.linspace(0,120,120);E1,E2=np.meshgrid(EX,EY)
def cutstep(er,soft):
    """hill seen from the side with its layers; er = how far the rain has cut"""
    d=np.abs(E1+4*np.sin(E2*.05))*1.0+5*smp(N1,E1,E2,1.3)*er;n=5;Z=np.full_like(E1,n*LH+4)
    for i in range(n):w=mix(0,74-13*i,1)*er;w2=w+7*soft*er;Z=np.where(d<w+.0,np.minimum(Z,(n-1-i)*0+LH*i+4),Z)
    Z=np.full_like(E1,4+n*LH)
    for i in range(n,0,-1):w=er*(12+13*(i-1));z1=4+LH*(i-1);f_=S_((d-w)/2.0);sl=S_((d-(w-7*soft*er))/(7*soft*er+.01));Z=np.minimum(Z,(z1+LH*.45*sl+(LH*.55+(n-i)*LH+.01)*f_) if er>.01 else Z)
    return Z
def ero(er,soft,t,wet):
    Z=cutstep(er,soft);m=Mesh();top=Z[0]
    for i in range(len(EX)-1):
        x,q=EX[i],EX[i+1];z,w=float(top[i]),float(top[i+1]);m.quad((x,0,-150),(q,0,-150),(q,0,min(4,w)),(x,0,min(4,z)),(118,92,76),5)
        for k in range(5):
            b0=4+k*LH
            for h0_,h1_,cc in((0,.45,(140,108,90)),(.45,1,(70,62,66))):
                A_,B_=b0+h0_*LH,b0+h1_*LH;p0,p1=min(z,B_),min(w,B_)
                if p0>A_+.01 or p1>A_+.01:m.quad((x,0,min(A_,p0)),(q,0,min(A_,p1)),(q,0,p1),(x,0,p0),cc,5)
    return join(sheet_(E1,E2,Z,rockc(.9)),m.arr())
def ERO(t):
    a,b=CUT[5],CUT[6];er=S(t,34.9,38.2);so=S(t,37.6,39.6);u=S(t,a,b);v=V3((mix(-34,14,u),mix(-125,-118,u),mix(72,62,u)),(0,20,mix(23,20,u)),1180,1130);f=v.draw(ero(er,so,t,1),mixL(GH,dict(GH,top=(.34,.42,.52),hor=(.66,.72,.78),sunc=(.86,.86,.84)),S(t,34.7,35.3)*(1-S(t,38.6,39.4))),t,sb=(0,30,110),rock=1.5);c=ctx(f);r=S(t,34.8,35.3)*(1-S(t,38.9,39.6));r>0 and rain(c,t,0,W,.75*r,60,H)
    if er>.1:P=[v(x,-.3,float(np.interp(x,EX,cutstep(er,so)[0]))+.4) for x in np.linspace(-9*er-2,9*er+2,20)];gline(c,[p[:2] for p in P if p],CYN,14,.9*r)
    for s_,z,t0,cc in(('HARD LAYER',4+LH*1.75,36.8,WH),('SOFT LAYER',4+LH*1.2,38.5,YE)):
        x=-33 if s_[0]=='H' else 33;p=v(x,0,z);k=S(t,t0,t0+.3);k>0 and p and (lay(c,s_,52,p[0]+(-10 if s_[0]=='H' else -20),p[1],t,t0,b,0,1))
    L2(c,'SO HOW DID THE|STEPS FORM?',t,a+.05,34.9,WH);L2(c,'RAIN CUT|THE HILL',t,35.0,36.65,CYN);L2(c,'HARD LAYERS STAY,|SOFT ONES WEAR OFF',t,36.75,b,YE);note(c,t,a+.1,b,'Simple drawing');return f,c
def TRAP(t):
    a,b=CUT[6],CUT[7];u=S(t,a,b);v=V3((mix(18,2,u),mix(12,34,u),mix(70,58,u)),(4,150,28),1180,1180);f=v.draw(join(HILL,TR),GH,t,sb=(0,110,130),rock=1.5);c=ctx(f);birds(c,t);k=S(t,43.8,44.9);steplines(c,v,t,k)
    L2(c,'THE|DECCAN TRAPS',t,a+.05,42.35,YE);L2(c,'IN SWEDISH...',t,42.45,43.75,WH,150,250)
    if t>43.8:
        hl(c,'TRAPPA',190,t,43.85,b,CYN,y=215);glow(c,'= STAIRS',150,W/2,400,t,44.25,b,WH,-3);P=[(150,1700)];n=6
        for i in range(n):P+=[(P[-1][0],P[-1][1]-62),(P[-1][0]+130,P[-1][1]-62)]
        q=S(t,44.0,44.9);path(c,part(P,q) if q<1 else P);c.set_line_width(30);rgb(c,(16,20,30),.55);c.stroke();gline(c,part(P,q) if q<1 else P,YE,18,1)
    return f,c
# ---------- a curved cliff with cave openings
def cliff():
    LH=8.
    a=np.linspace(-1.35,1.35,150);z=np.linspace(0,46,84);A_,Z_=np.meshgrid(a,z);f=(Z_/LH)%1;ins=np.where(f<.62,f/.62*2.2,2.2);R0=62+np.floor(Z_/LH)*2.2+ins+1.4*smp(N1,A_*40,Z_,1.2);cv=(Z_>11.0)&(Z_<15.6)&((np.abs(((A_+1.35)*62)%9.2-4.6))<1.75);X=R0*np.sin(A_);Y=40+R0*np.cos(A_)
    def col(T):n=len(T)//2;p=(T[:n].mean(1)+T[n:].mean(1))/2;l=(np.floor(p[:,2]/LH)%2)[:,None];q=(np.float32((.46,.37,.32))*l+np.float32((.56,.46,.38))*(1-l))*(.92+.18*smp(N2,p[:,0]*2,p[:,2]*3,1.)[:,None]);return np.concatenate([q,q]).clip(0,1).astype(np.float32)
    S0=sheet_(X,Y,Z_,col);m=Mesh()
    for i in range(18):
        w=-1.35+(4.6+9.2*i)/62
        if w>1.3:continue
        r=63.2;ux,uy=math.cos(w),-math.sin(w);nx,ny=-math.sin(w),-math.cos(w);P=lambda s,z_,d=0:(r*math.sin(w)+ux*s+nx*d,40+r*math.cos(w)+uy*s+ny*d,z_)
        m.quad(P(-2.6,10.6,1.6),P(2.6,10.6,1.6),P(2.6,16.4,1.6),P(-2.6,16.4,1.6),(178,148,116))
        m.quad(P(-2.1,11.0,1.72),P(2.1,11.0,1.72),P(2.1,15.4,1.72),P(-2.1,15.4,1.72),(26,20,20))
        for k in range(4):s=-1.9+k*1.27;m.quad(P(s-.20,11.0,1.9),P(s+.20,11.0,1.9),P(s+.20,15.4,1.9),P(s-.20,15.4,1.9),(206,174,138))
        m.quad(P(-4.6,9.7,3.4),P(4.6,9.7,3.4),P(4.6,10.5,3.4),P(-4.6,10.5,3.4),(150,124,100));m.quad(P(-4.6,10.5,3.4),P(4.6,10.5,3.4),P(4.6,10.5,.2),P(-4.6,10.5,.2),(196,166,130))
    gX,gY=np.meshgrid(np.linspace(-150,150,120),np.linspace(-40,200,110));d=np.hypot(gX,gY-40);gZ=np.where((d>68)&(gY>42),46+3*smp(N1,gX,gY,1.),np.where(d<61,1.*smp(N1,gX,gY,2.)+6*S_((d-44)/18),6));ok=~((d>=61)&(d<=75)&(gY>40));A=sheet_(gX,gY,gZ,rockc(1.));g=np.random.default_rng(3)
    T=A[0].reshape(-1,3,3);keep=(T[...,2].max(1)-T[...,2].min(1))<14;A=[q[keep] for q in A]
    for i in range(70):w=g.uniform(-1.3,1.3);r=g.uniform(36,57);x,y=r*math.sin(w),40+r*math.cos(w);q=.5+.5*g.random();m.ball(x,y,3+1.5*q,2.2*q,2.2*q,1.9*q,((66,112,46),(84,130,54),(58,100,48))[i%3],n=7,m=5,j=.35,seed=i)
    return join(S0,m.arr(),A)
AJ=cliff()
def AJAN(t):
    a,b=CUT[7],CUT[8];u=S(t,a,b);v=V3((mix(-26,16,u),mix(20,28,u),mix(23,20,u)),(mix(8,-4,u),102,mix(17,15.5,u)),1180,1130);f=v.draw(AJ,GH,t,sb=(0,60,80),rock=2.);c=ctx(f);L2(c,'AJANTA CAVES?',t,a+.05,47.55,WH,150,250);L2(c,'CUT INTO THE|SAME LAVA ROCK!',t,47.65,b,YE);note(c,t,a+.1,b,'Simple drawing, not the exact place');return f,c
def END(t):
    a=CUT[8];u=S(t,a,54);v=V3((mix(6,-10,u),mix(34,14,u),mix(58,65,u)),(4,150,28),1180,1180);f=v.draw(join(HILL,TR),GH,t,sb=(0,110,130),rock=1.5);c=ctx(f);birds(c,t);steplines(c,v,t,S(t,a+.2,a+1.6));L2(c,'WHERE HAVE YOU|SEEN THESE STEPS?',t,a+.1,99,YE);return f,c
CUT=[3.84,6.4,12.67,20.3,26.8,33.3,40.0,45.35,49.95]
SCN=[HOOK,ANS,FISS,LAY,THICK,AREA,ERO,TRAP,AJAN,END]
