import size;size.tall(70.2)
from gx import *
T=lambda s,n=0,e=0:at(5,s,n,e)
# ---- the real crater: heights from terrain tiles, colours from the satellite picture. 1 unit = 1 km, heights 13 times
CX,CY=10.535,48.885;KX,KY=73.2,111.2;VE=.013
_z=np.load(KIT+'data/tt_rie.npz')['z'].astype(np.float32)/4;_S=256*2**10/360;_m0=my(49.2);_z=cv2.GaussianBlur(_z,(0,0),1.1)
def hgt(x,z):
    lo=CX+np.asarray(x,np.float32)/KX;la=CY-np.asarray(z,np.float32)/KY;u=(lo-10.0)*_S;v=(_m0-np.degrees(np.log(np.tan(np.pi/4+np.radians(la)/2))))*_S;return cv2.remap(_z,np.atleast_2d(np.float32(u)),np.atleast_2d(np.float32(v)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(np.shape(u))
def colr(x,z):
    lo=CX+x/KX;la=CY-z/KY;o=None
    for n in('rie10','rie12'):
        l=one(n,60);u=(lo-l.L0)*l.S;v=(l.m0-np.degrees(np.log(np.tan(np.pi/4+np.radians(la)/2))))*l.S;p=1 if n=='rie12' else 0;im=l.P[p];q=cv2.remap(im,np.float32(u/2**p),np.float32(v/2**p),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        if o is None:o=q
        else:h_,w_=l.P[0].shape[:2];e=np.minimum(np.minimum(u,w_-u),np.minimum(v,h_-v));a=np.clip(e/160,0,1)[...,None];o=o*(1-a)+q*a
    return o[...,::-1]
from laylist import one
def grid(NG):
    gx,gz=np.linspace(-36,36,NG),np.linspace(-34,34,NG);X,Z=np.meshgrid(gx,gz);H_=(hgt(X,Z)-425)*VE;C_=(np.clip(colr(np.float32(X),np.float32(Z))*1.06,0,255)/255.)**2.2;r=np.hypot(X,Z);return dict(gx=gx,gz=gz,X=X,Z=Z,H=H_,C=C_,P=np.mean(H_[(r>13)&(r<16)])+.25*np.sin(X*.5)*np.cos(Z*.4))
GS=grid(230)
def terr_(amp=1.,tint=None,tk=0.,g=None):
    g=g or GS;Y=g['H']*amp+(1-amp)*g['P'];C_=g['C'] if tk<=0 else g['C']*(1-tk)+tk*(np.float32(tint)/255)**2.2;P_=np.stack([g['X'],Y,g['Z']],-1).astype(np.float32);nx=-np.gradient(Y,axis=1)/(g['gx'][1]-g['gx'][0]);nz=-np.gradient(Y,axis=0)/(g['gz'][1]-g['gz'][0]);N_=np.stack([nx,np.ones_like(Y),nz],-1);N_=(N_/np.linalg.norm(N_,axis=-1,keepdims=True)).astype(np.float32);o=np.ones(Y.shape+(1,),np.float32)
    V=np.concatenate([P_,N_,C_.astype(np.float32),o*0,o],-1);a,b,c_,d=V[:-1,:-1],V[:-1,1:],V[1:,1:],V[1:,:-1];return np.stack([a,d,c_,a,c_,b],2).reshape(-1,11)
def skirt(m):
    for A_,B_ in (((-36,34),(36,34)),((36,34),(36,-34)),((36,-34),(-36,-34)),((-36,-34),(-36,34))):
        n=60;X=np.linspace(A_[0],B_[0],n);Z=np.linspace(A_[1],B_[1],n);H_=(hgt(X,Z)-425)*VE
        for i in range(n-1):m.quad((X[i],-6,Z[i]),(X[i+1],-6,Z[i+1]),(X[i+1],H_[i+1],Z[i+1]),(X[i],H_[i],Z[i]),(150,122,88),4,1.)
_m=M3();_m.v.append(terr_(g=grid(640)));skirt(_m);G3.keep('ries',_m)
NX,NZ=(10.4885-CX)*KX,-(48.851-CY)*KY;NYH=float((hgt(np.array([NX]),np.array([NZ]))[0]-425)*VE)
RIM=[(12.3*math.cos(a),(float(hgt(np.array([12.3*math.cos(a)]),np.array([12.3*math.sin(a)]))[0])-425)*VE+.25,12.3*math.sin(a)) for a in np.linspace(0,2*math.pi,121)]
TS=dict(sun=(-.62,.42,.42),sunc=(1.75,1.55,1.3),amb=(.34,.40,.52),fog=(75,190))
def ries(t,cam,mesh=(),names=('ries',),**k):e,a,f=cam;return G3.draw(list(names),list(mesh),e,a,fv=f,srange=48,sat=(0,0,0),t=t,**{**TS,**k})
def rim(c,u,al=1.,w=13,col=YL):
    Q=[G3.pt(*p)[:2] for p in RIM];gline(c,part(Q,u),col,w,al)
def pin(c,t,a,b=99,q=78):
    x,y=G3.pt(NX,NYH+.2,NZ)[:2];k=pop(t,a)
    if k>0 and t<b:path(c,[(x,y),(x,y-120*k)]);c.set_line_width(8);rgb(c,WH,1);c.stroke();dotp(c,x,y,RE,t,a,17);label(c,'Nördlingen',x,y-165,t,a+.05,b,q)
# ---- the town: round wall, red roofs, church tower
R_=34.;TW=M3();_r=np.random.default_rng(5);TW.quad((-700,0,700),(700,0,700),(700,0,-700),(-700,0,-700),(116,150,76),4,4.)
for i in range(150):
    a=_r.random()*6.283;d=52+230*_r.random()**.8;x,z=d*math.cos(a),d*math.sin(a);u_,v_=8+16*_r.random(),7+12*_r.random();TW.box(x-u_,x+u_,.0,.03+.0006*i,z-v_,z+v_,((196,184,98),(150,176,84),(176,150,92),(96,142,66),(210,196,120))[i%5],4,1.6)
for i in range(130):a=_r.random()*6.283;d=39+3.6*_r.random();tr3(TW,d*math.cos(a),d*math.sin(a),2.6+1.2*_r.random(),i)
def gab(m,x,z,ry,a,b,h,rh,i,y=0):
    q=M3();w=((236,222,196),(224,206,180),(240,232,216),(226,196,160),(216,204,190))[i%5];r=((176,82,54),(158,74,50),(188,92,60),(166,86,62))[i%4];q.box(-a,a,0,h,-b,b,w,7,.9);A,B_=a+.12,b+.14;c1,c2=(-A,h+rh,0),(A,h+rh,0);P_=[(-A,h-.05,-B_),(A,h-.05,-B_),(A,h-.05,B_),(-A,h-.05,B_)]
    q.quad(P_[3],P_[2],c2,c1,r,4,.5);q.quad(P_[1],P_[0],c1,c2,r,4,.5);q.add([(-a,h,-b),(-a,h,b),(-a,h+rh*.95,0)],(-1,0,0),w,4,1.);q.add([(a,h,b),(a,h,-b),(a,h+rh*.95,0)],(1,0,0),w,4,1.);m.join(q,x,y,z,ry=ry)
for k,d in enumerate(np.arange(9.5,32.5,3.5)):
    n=int(2*math.pi*d/3.5)
    for j in range(n):
        a=j*2*math.pi/n+k*.31
        if min(abs((a-g+math.pi)%(2*math.pi)-math.pi) for g in(.3,1.55,2.8,4.1,5.3))*d<1.5:continue
        x,z=d*math.cos(a),d*math.sin(a);gab(TW,x,z,-a+math.pi/2+.12*(_r.random()-.5),1.25+.25*_r.random(),.95,1.3+.9*_r.random(),1.0+.4*_r.random(),int(_r.integers(20)))
for i in range(60):a=_r.random()*6.283;d=50+44*_r.random();gab(TW,d*math.cos(a),d*math.sin(a),_r.random()*3,1.4,1.,1.4,.9,i)
WL=M3();A__=np.linspace(0,2*math.pi,97)
for a,b in zip(A__,A__[1:]):
    p,q=(R_*math.cos(a),R_*math.sin(a)),(R_*math.cos(b),R_*math.sin(b));p2,q2=(p[0]*1.03,p[1]*1.03),(q[0]*1.03,q[1]*1.03);WL.quad((*p2[:1],0,p2[1]),(q2[0],0,q2[1]),(q2[0],2.1,q2[1]),(p2[0],2.1,p2[1]),(196,176,144),4,.6);WL.quad((q[0],0,q[1]),(p[0],0,p[1]),(p[0],2.1,p[1]),(q[0],2.1,q[1]),(180,160,130),4,.6);WL.quad((p2[0],2.1,p2[1]),(q2[0],2.1,q2[1]),(q[0]*.99,2.75,q[1]*.99),(p[0]*.99,2.75,p[1]*.99),(166,84,58),4,.5)
for i in range(17):
    a=i*2*math.pi/17+.3;x,z=1.015*R_*math.cos(a),1.015*R_*math.sin(a);g=i%3==0;h=4.6 if g else 3.3;WL.tube((x,0,z),(x,h,z),1.1,1.05,(206,186,152),4,.6,n=10);WL.tube((x,h,z),(x,h+(2.2 if g else 1.5),z),1.35,.02,(160,76,52),4,.5,n=10)
G3.keep('stadt',TW);G3.keep('mauer',WL)
STN=(186,174,150)
def church(m,u=1.,x=0,z=0):                               # u = built so far
    h=5.4*min(1,u*1.7)
    if h<=.03:return
    m.box(x-1.9,x+7.2,0,h,z-2.3,z+2.3,STN,4,.7)
    if u>.55:q=S(u,.55,.75);t_=h+3.0*q;m.quad((x-2,h,z+2.5),(x+7.4,h,z+2.5),(x+7.4,t_,z),(x-2,t_,z),(152,74,52),4,.6);m.quad((x+7.4,h,z-2.5),(x-2,h,z-2.5),(x-2,t_,z),(x+7.4,t_,z),(152,74,52),4,.6);m.add([(x+7.2,h,z+2.3),(x+7.2,h,z-2.3),(x+7.2,t_,z)],(1,0,0),STN,4,.7)
    H_=14.5*S(u,.1,.92);m.box(x-4.7,x-1.8,0,H_*.72,z-1.45,z+1.45,STN,4,.6)
    if u>.6:m.tube((x-3.25,H_*.72,z),(x-3.25,H_,z),1.35,1.25,(196,184,160),4,.6,n=8,cap=1);m.tube((x-3.25,H_*.86,z),(x-3.25,H_*.875,z),2.15,2.15,(176,164,140),4,.6,n=16,cap=1);[m.tube((x-3.25+2.1*math.cos(q*.3927),H_*.875,z+2.1*math.sin(q*.3927)),(x-3.25+2.1*math.cos(q*.3927),H_*.915,z+2.1*math.sin(q*.3927)),.05,.05,(90,84,76),n=5) for q in range(16)]
    if u>.9:q=S(u,.9,1.);m.ball((x-3.25,H_,z),1.4*max(.01,q),(96,140,116),0,n=12,sy=.8);m.tube((x-3.25,H_+1.,z),(x-3.25,H_+1+1.6*q,z),.3,.04,(96,140,116),0,n=8)
    for i in range(5):
        if h>4:m.box(x-.9+i*1.7,x-.2+i*1.7,1.4,4.2,z+2.3,z+2.34,(70,90,120),0);m.box(x-.9+i*1.7,x-.2+i*1.7,1.4,4.2,z-2.34,z-2.3,(70,90,120),0)
_c=M3();church(_c);G3.keep('kirche',_c)
def hills(m):                                            # the rim on the horizon
    A_=np.linspace(0,2*math.pi,73);h=lambda a:20+7*math.sin(a*5+1)+5*math.sin(a*11)
    for a,b in zip(A_,A_[1:]):
        for r0,r1,k0,k1,c_ in((330,390,0,1,(92,128,72)),(390,520,1,.96,(84,118,72))):m.quad((r0*math.cos(b),h(b)*k0-1,r0*math.sin(b)),(r0*math.cos(a),h(a)*k0-1,r0*math.sin(a)),(r1*math.cos(a),h(a)*k1,r1*math.sin(a)),(r1*math.cos(b),h(b)*k1,r1*math.sin(b)),c_,4,5.)
_h=M3();hills(_h);G3.keep('rand',_h)
def town(t,cam,mesh=(),names=('stadt','mauer','kirche','rand'),**k):e,a,f=cam;return G3.draw(list(names),list(mesh),e,a,fv=f,srange=k.pop('sr',62),sat=(0,0,0),t=t,**{**dict(sun=(-.5,.7,.5),fog=(260,900)),**k})
def rock(m,x,y,z,r,seed=0,col=(74,66,62),sp=0.):           # lumpy asteroid
    g=np.random.default_rng(seed);t_=np.linspace(0,math.pi,17);q=np.linspace(0,2*math.pi,29);D_=[(g.normal(size=3),.10+.12*g.random()) for _ in range(16)]
    def pt(a,b):
        v=np.array([math.sin(a)*math.cos(b),math.cos(a),math.sin(a)*math.sin(b)]);s_=1.+.05*math.sin(5*a+3*b)
        for n,d in D_:
            n_=n/np.linalg.norm(n);dd=float(v@n_)
            if dd>.80:s_-=d*(dd-.80)/.20
        w=np.array([v[0]*math.cos(sp)+v[2]*math.sin(sp),v[1],-v[0]*math.sin(sp)+v[2]*math.cos(sp)]);return np.array([x,y,z])+w*r*s_
    P_=[[pt(a,b) for b in q] for a in t_]
    for i in range(16):
        for j in range(28):m.quad(P_[i+1][j],P_[i+1][j+1],P_[i][j+1],P_[i][j],col,4,max(.3,r*.16))
t1=T('Das ist Nörd');t2=T('Wir müssen');t3=T('Lange war');t4=T('Dann schauen');t5=T('So einen');t6=T('Das schafft nur');t7=T('Er ist');t8=T('Und nach ein');t9=T('Jetzt kommt');t10=T('In den Steinen');t11=T('Neunzehnhundertsiebzig');t12=T('Und wenn du')
C0=(10.4885,48.8512);CC_=(CX,CY)
def circ(lo,la,km,n=90):return [(lo+km*math.cos(a)/KX,la+km*math.sin(a)/KY) for a in np.linspace(0,2*math.pi,n+1)]
def A(t):
    if t<.92:                                            # the town first, then the pull out
        u=max(0,t+.15);f=town(t,((-9+4*u,11+22*u*u,34+30*u*u),(-1,3.5-2*u,0),46));c=ctx(f);glow(c,'Stadt im Krater?',165,W/2,262,t,-.3,9,YL);return f,c
    f=ries(t,cam3(t,(.9,(-6,6.5,12),(NX,.4,NZ-1),50),(1.6,(-6,16,27),(0,.2,-.5),50),(t1+.1,(8,19,27),(0,-.2,-1),50)));c=ctx(f);rim(c,S(t,1.0,1.6),1.,14) if t>1.0 else 0;pin(c,t,.6)
    glow(c,'Stadt im Krater?',165,W/2,262,t,-.3,T('über tausend')-.05,YL);glow(c,'Keiner wusste es!',150,W/2,262,t,T('über tausend')+.05,t1,RE);return f,c
def Bq(t):
    if t<T('Siehst'):
        i=T('in Bayern');cam=dive(t,t1+.1,i+.35,(11.2,49.3),C0,110,20000,(0,10),(0,0),1.05);f=pm(cam,['rie']);c=ctx(f);area(c,cam,B['BAYERN'],BL,.42*(1-lz(cam,300,1200)),7,1-lz(cam,300,1200));dotp(c,*cam(*C0)[:2],RE,t,t1+.05,18) if cam.z<9000 else 0
        if cam.z>9000:gline(c,PP(cam,circ(C0[0],C0[1],.47)),YL,10,lz(cam,9000,18000))
        glow(c,'Nördlingen',180,W/2,300,t,T('Nördlingen')-.05,T('Siehst'),WH);return f,c
    m_=T('runde');k=T('noch nicht');f=town(t,cam3(t,(T('Siehst'),(-34,52,62),(0,-3,2),46),(m_,(-10,58,66),(0,-3,2),46),(t2+.1,(26,60,62),(0,-3,1),46)));c=ctx(f)
    Q=[G3.pt(1.02*R_*math.cos(a),2.9,1.02*R_*math.sin(a))[:2] for a in np.linspace(0,2*math.pi,97)];col=YL if t<k else RE;gline(c,part(Q,S(t,m_-.25,m_+.6)),col,13) if t>m_-.25 else 0
    glow(c,'runde Stadtmauer',150,W/2,262,t,m_,k-.1,YL);glow(c,'nicht der Krater!',155,W/2,262,t,k-.05,t2,RE);return f,c
def Cq(t):
    n=T('Noch weiter');d=T('Da!');r=T('fünfundzwanzig');cam=zc(t,(t2,C0[0],C0[1],20000,6,0),(T('raus'),C0[0]+.004,C0[1]+.002,9000,6,0),(n+.4,10.50,48.862,4300,5,0),(d+.1,CX,CY,1880,4,0),(t3+.1,CX,CY,1760,2,3));f=pm(cam,['rie']);c=ctx(f);gline(c,PP(cam,circ(C0[0],C0[1],.47)),RE,9);
    glow(c,'weiter raus!',175,W/2,300,t,T('raus')-.3,n-.05,WH);glow(c,'noch weiter!',185,W/2,300,t,n,d-.1,WH)
    if t>d-.05:
        u=S(t,d-.05,d+.6);Q=PP(cam,circ(CX,CY,12.4));path(c,Q,True);rgb(c,YL,.16*u);c.fill();gline(c,part(Q,u),YL,17);label(c,'Nördlingen',cam(*C0)[0]+10,cam(*C0)[1]+66,t,d+.1,t3,56);
        if t>r-.3:a,b=cam(CX-12.4/KX,CY)[:2],cam(CX+12.4/KX,CY)[:2];dim(c,a,b,S(t,r-.3,r+.3),WH)
    glow(c,'25 km breit!',185,W/2,300,t,r-.05,t3,YL);return f,c
def volc(m,t,x=0,z=0,h=7.,r=8.5,y=.4,hot=1.):
    n=40;L=[(0.,r),(.25,r*.66),(.55,r*.36),(.86,r*.17),(1.,r*.13)]
    for (a,ra),(b,rb) in zip(L,L[1:]):
        for i in range(n):
            p,q=i*2*math.pi/n,(i+1)*2*math.pi/n;w=lambda k,a_:1+.07*math.sin(k*7)*(1-a_);A_,B_=(x+ra*w(p,a)*math.cos(p),y+a*h,z+ra*w(p,a)*math.sin(p)),(x+ra*w(q,a)*math.cos(q),y+a*h,z+ra*w(q,a)*math.sin(q));C_,D_=(x+rb*w(q,b)*math.cos(q),y+b*h,z+rb*w(q,b)*math.sin(q)),(x+rb*w(p,b)*math.cos(p),y+b*h,z+rb*w(p,b)*math.sin(p))
            la=hot and (i%9 in(1,2)) and a>.2;m.quad(A_,B_,C_,D_,(255,120,30) if la else tuple(int(mix(u_,v_,b)) for u_,v_ in zip((110,120,76),(92,78,72))),2 if la else 4,1.3 if la else .8)
    if hot:
        m.ball((x,y+h-.1,z),r*.12,(255,150,40),2,1.7,n=12,sy=.4)
        for i in range(26):u=(t*.45+i/26)%1;a=i*2.4;m.ball((x+(.3+2.6*u)*math.cos(a)*.6+1.6*u,y+h+u*6.5,z+(.3+2.2*u)*math.sin(a)*.5),.5+1.5*u,tuple(int(v*(1-.25*(i%3)/2)) for v in (150,146,146)),4,.6,n=8)
        for i in range(16):u=(t*.9+i/16)%1;a=i*2.1;m.ball((x+3.4*u*math.cos(a),y+h+5.5*u-6.5*u*u,z+3.4*u*math.sin(a)),.16,(255,180,60),2,1.7,n=5)
def Dq(t):
    v=T('alter Vulkan');d=M3();u=pop(t,v-.55) if t<v else 1.
    if u>.03:volc(d,t,h=7*u)
    f=ries(t,cam3(t,(t3,(9,17,29),(0,.4,0),50),(v,(5,13,31),(0,2.6,0),50),(t4+.1,(-3,12,32),(0,3.4,0),50)),[d],lights=[((0,8,0),(1.6,.7,.25),14*u+.01)]);c=ctx(f);rim(c,1.,.6*(1-u),10);pin(c,t,t3-1,v-.6);glow(c,'Die Forscher:',165,W/2,262,t,T('Forscher')-.05,T('Das muss')+.1,WH);glow(c,'Ein Vulkan!',200,W/2,262,t,v-.05,t4,OR);return f,c
# ---- rocks, people
def quarry(hw):
    global QU
    QU=M3();_q=np.random.default_rng(9);QU.quad((-80,0,60),(80,0,60),(80,0,-20),(-80,0,-20),(170,160,132),4,1.6);QU.box(-80,80,0,hw,-34,-12,(150,140,118),4,2.2);QU.box(-80,80,hw,hw+.6,-60,-11.6,(110,150,78),4,1.6)
    for i in range(90):x=-34+68*_q.random();z=-12+16*_q.random()**1.6;QU.ball((x,.1,z),.3+1.1*_q.random()**2,(lambda k:tuple(int(v*k) for v in (166,156,130)))(.8+.35*_q.random()),4,.6,n=7,sy=.8)
    for i in range(24):x=-40+80*_q.random();y=1.5*_q.random();QU.ball((x,y,-12.2),.6+1.3*_q.random(),(lambda k:tuple(int(v*k) for v in (160,150,126)))(.8+.3*_q.random()),4,.7,n=7)
    for i in range(14):fir(QU,-40+i*6,-20-4*(i%3),5+2*(i%3),i,y=hw+.5)
    return QU
G3.keep('mondplatz',quarry(3.2));G3.keep('bruch',quarry(12))
def geol(d,x,z,t,ph,col,hat,ry=0,arm=.6):
    s_=.5+.5*math.sin(t*6+ph);d.join(man3(t,ph,0,col=col,hat=hat,arm=arm+.5*s_),x,0,z,ry=ry,q=1.75);r=1 if ry==0 else -1;a=(x+r*.95,2.05+.8*s_,z+.3);b=(x+r*1.7,1.75+1.4*s_,z+.3);d.tube(a,b,.05,.05,(130,90,56),n=5);d.box(b[0]-.12,b[0]+.12,b[1]-.12,b[1]+.32,b[2]-.12,b[2]+.12,(90,94,102),0)
def gem(d,x,y,z,r,sp=0.,col=(120,220,240)):
    for i in range(6):
        a,b=i*math.pi/3+sp,(i+1)*math.pi/3+sp;p,q=(x+r*.62*math.cos(a),y,z+r*.62*math.sin(a)),(x+r*.62*math.cos(b),y,z+r*.62*math.sin(b));k=.70+.30*((i*2)%3)/2;cc=tuple(int(v*k) for v in col)
        for o,h in(((x,y+r,z),1),((x,y-r,z),0)):d.add([p,q,o] if h else [q,p,o],np.cross(np.subtract(q,p),np.subtract(o,p))*(1 if h else -1)*-1,cc,2,.75+.35*k)
def Eq(t):
    y=T('neunzehnhundertsechzig');f_=T('Und sie finden');u_=T('nur unter')
    if t<f_:
        d=M3();geol(d,-3.2,1.2,t,0,(196,176,128),(200,180,140));geol(d,3.4,1.0,t,2,(90,120,150),(120,96,70),math.pi);rock(d,0,.8,.8,1.5,3,(186,176,150))
        f=G3.draw(['bruch'],[d],*(lambda k:(k[0],k[1]))(cam3(t,(t4,(-7,6,19),(0,2.6,-1),48),(f_+.1,(3,4.4,18),(0,2.3,0),48))),fv=48,srange=30,sat=(0,0,0),t=t,sun=(-.4,.7,.6));c=ctx(f);year(c,'1960',380,t,y,T('die Steine')-.05);glow(c,'2 Geologen',185,W/2,262,t,T('Geologen'),99,WH) if t>T('die Steine')-.05 else 0;return f,c
    d=M3();k=S(t,u_-.1,t5-.2);rock(d,0,0,0,3.5*(1-.12*k),3,(170,158,134),sp=(t-f_)*.35);op=S(t,f_+.1,f_+.9)
    for i in range(9):a=i*.7;gem(d,(3.2+.5*op)*math.cos(a)*(1-.1*k),2.4*math.sin(a*1.9)*(1-.1*k),2.0*abs(math.sin(a))+1.6,.42+.16*(i%3),t+i,(205,120,255))
    if t>u_-.2:
        for s_ in(-1,1):q=mix(8.4,4.6,k);d.box(-3.4,3.4,*sorted((s_*q,s_*(q+1.3))),-3.2,3.2,(200,60,50),0);[d.tube((x,s_*(q+3.6),0),(x,s_*(q+1.4),0),.5,.5,(236,190,60),0,n=8) for x in(-1.8,1.8)]
    f=G3.draw([],[d],(5*math.sin(t*.3),2.4,20),(0,0,0),fv=46,srange=12,sat=(0,0,0),t=t,bg=((22,30,52),(56,72,104)),sun=(-.5,.7,.8),lights=[((3,2,6),(.9,.5,1.1),12)]);c=ctx(f);glow(c,'Coesit',240,W/2,262,t,T('Mineral')-.05,u_-.1,(190,90,255));glow(c,'riesiger Druck!',165,W/2,262,t,T('gewaltigem'),t5,RE);return f,c
def Fq(t):
    k=T('kein Vulkan');d=M3();volc(d,t);f=ries(t,cam3(t,(t5,(-3,12,32),(0,3.4,0),50),(t6+.1,(-10,11,29),(0,3.2,0),48)),[d],lights=[((0,8,0),(1.6,.7,.25),14)]);c=ctx(f);x,y=G3.pt(0,4,0)[:2];cross(c,x,y,300,pop(t,k-.05));glow(c,'Kein Vulkan!',185,W/2,262,t,k,t6,RE);return f,c
def boom(d,t,a,big=1.):
    u=t-a
    if u<0:return
    g=np.random.default_rng(3);R0=min(12.,3+15*u**.5)
    for i in range(150):
        an=g.random()*6.283;e=.35+.65*g.random();v=9+15*g.random();r=v*math.cos(e)*u;y=.6+v*math.sin(e)*1.25*u-7.5*u*u
        if y>-.3:hot=max(0,1-u*1.1-.2*g.random());c_=tuple(int(mix(p,q,hot)) for p,q in zip((112,94,80),(255,170,60)));d.ball((r*math.cos(an),y,r*math.sin(an)),(.25+.55*g.random())*big,c_,2 if hot>.35 else 4,1.5 if hot>.35 else .5,n=6)
    for i in range(210):an=i*2.4;q=(i/210)**.5;r=R0*q;h=(2.2+7.5*min(1,u))*(1-q*q)*(.5+.5*g.random());hot=max(0,1.15-u*.5);d.ball((r*math.cos(an),h,r*math.sin(an)),(.55+.95*(1-q))*min(1.35,.5+u),tuple(int(mix(p,q_,hot*(1-q*.6))) for p,q_ in zip((134,116,100),(255,196,90))),2 if hot*(1-q*.6)>.45 else 4,1.35 if hot*(1-q*.6)>.45 else .7,n=8)
IMP=T('in die Erde',0,1)-.12
def Gq(t):                                               # the impact
    r=T('rast hier');s_=T('siebzigtausend')
    if t<T('Vor fünfzehn'):                                # question answered
        d=M3();rock(d,0,0,0,4.2,1,sp=t*.5);f=G3.draw([],[d],(6-(t-t6)*2,2.5,19),(0,0,0),fv=46,srange=12,sat=(0,0,0),t=t,bg=((6,10,24),(20,30,60)),sun=(-.7,.5,.6),sunc=(2.1,1.8,1.5));c=ctx(f);g=np.random.default_rng(2)
        for i in range(0):0
        glow(c,'Nur ein Einschlag!',150,W/2,262,t,T('nur ein',0),99,OR);return f,c
    d=M3();u=clip((t-r+.9)/(IMP-r+.9));p=np.array([26,40,-40])*(1-u)+np.array([0,.4,0])*u
    if t<IMP:
        rock(d,*p,1.55,1,(120,70,46),sp=t*3);
        dr=np.array([26,40,-40])/62.
        for i in range(26):q=p+dr*(i*.95+.8);d.ball(tuple(q+np.array([math.sin(i*3+t*30),math.cos(i*5+t*26),0])*.10*i**.6),1.5*(1-i/27)+.12,(255,int(mix(220,90,i/26)),int(mix(140,20,i/26))),2,1.6-.03*i,n=8)
    boom(d,t,IMP);T_=M3();T_.v.append(terr_(0.,(92,132,64),.35) if t<IMP else terr_(S(t,IMP+.1,IMP+1.6),(120,84,60),.55*S(t,IMP,IMP+.3)));f=ries(t,cam3(t,(T('Vor fünfzehn'),(-8,9,34),(1,7,0),56),(IMP,(-4,10,32),(0,4,0),54),(IMP+.5,(-3,13,36),(0,4,0),54),(t7+.1,(3,18,38),(0,2,0),52)),[T_,d],names=(),lights=[((float(p[0]),float(p[1])+1,float(p[2])+2),(2.,1.1,.5),20)] if t<IMP else [((0,4,0),(2.6,1.4,.6),max(.01,34*(1-(t-IMP)/2.4)))])
    if IMP<t<IMP+.5:f=_shk(f,t)
    c=ctx(f)
    if IMP-.02<t<IMP+.45:c.set_source_rgba(1,.96,.85,.95*(1-(t-IMP)/.45));c.paint()
    year(c,'vor 15 Mio. Jahren',300,t,T('Vor fünfzehn')+.05,r+.55);glow(c,'70.000 km/h',185,W/2,262,t,s_-.05,t7,RE);return f,c
def _shk(f,t):M=np.float32([[1,0,16*math.sin(t*95)],[0,1,20*math.cos(t*83)]]);return np.ascontiguousarray(cv2.warpAffine(f,M,(W,H),borderMode=cv2.BORDER_REPLICATE))
def Hq(t):                                               # size against the town
    k=T('über einen');p=T('Da passt');y=mix(96,45,S(t,t7-.1,k+.5));y=mix(y,33,S(t,p-.1,p+1.1));d=M3();rock(d,0,y,0,40.,1,(96,84,78),sp=t*.12)
    if t<p-.05:f=town(t,cam3(t,(t7,(-20,30,150),(0,36,0),52),(k,(0,34,155),(0,36,0),52),(p+.1,(14,38,160),(0,34,0),52)),[d],sr=100)
    else:
        f=town(t,cam3(t,(p-.1,(14,38,160),(0,34,0),52),(t8+.1,(30,56,150),(0,26,0),52)),sr=100);g=f.copy();e,a_,fv=cam3(t,(p-.1,(14,38,160),(0,34,0),52),(t8+.1,(30,56,150),(0,26,0),52));h_=G3.draw(['stadt','mauer','kirche','rand'],[d],e,a_,fv=fv,srange=100,sat=(0,0,0),t=t,sun=(-.5,.7,.5),fog=(260,900));f=np.ascontiguousarray(cv2.addWeighted(h_,.62,f,.38,0));f[...,3]=255
    c=ctx(f);glow(c,'über 1 km groß',165,W/2,220,t,k,p-.05,YL);glow(c,'größer als die Stadt!',135,W/2,220,t,p+.2,t8,RE)
    if k<t<p:a=G3.pt(-40,y,0)[:2];b=G3.pt(40,y,0)[:2];dim(c,a,b,S(t,k,k+.4),WH)
    return f,c
def Iq(t):                                               # minutes later
    m_=T('Minuten');e=T('alles vorbei');u=S(t,t8-.3,e+.6);d=M3();T_=M3();T_.v.append(terr_(mix(.35,1,u),(124,92,70),.75*(1-.85*S(t,m_,t9))));g=np.random.default_rng(8)
    for i in range(300):
        a=g.random()*6.283;q=g.random()**.6;r=(4+16*q)*(1+.5*u);y=(5+7*g.random())*(1-.6*u)+3*u;s_=(.35+.75*g.random())*(1-S(t,t8+.6+1.3*g.random(),t8+1.7+1.4*g.random()))
        if s_>.05:d.ball((r*math.cos(a+t*.12),y,r*math.sin(a+t*.12)),s_,(lambda k:tuple(int(v*k) for v in (196,176,152)))(.75+.35*g.random()),4,.6,n=7)
    f=ries(t,cam3(t,(t8,(3,18,38),(0,2,0),52),(t9+.1,(12,19,28),(0,.2,0),50)),[T_,d],names=());c=ctx(f);rim(c,S(t,e-.2,e+.6),1.) if t>e-.2 else 0;glow(c,'nur Minuten!',185,W/2,262,t,m_-.1,e-.05,WH);glow(c,'alles vorbei',185,W/2,262,t,e,t9,RE);return f,c
def Jq(t):                                               # the church
    k=T('Trümmern');b=T('ihre Kirche');u=S(t,T('Nördlinger'),t10-.7);d=M3();church(d,u)
    for i in range(30):
        v=((t*.55+i/30)%1);a=i*2.4
        if u<.96:x,z=mix(24*math.cos(a),1.,v),mix(24*math.sin(a),0,v);d.box(x-.5,x+.5,2.2+13*math.sin(v*math.pi)*.8,3.0+13*math.sin(v*math.pi)*.8,z-.5,z+.5,tuple(int(q*(.85+.2*(i%3)/2)) for q in STN),4,.5)
    f=town(t,cam3(t,(t9,(16,15,34),(-.5,3,0),46),(k,(4,14,33),(-.5,5.,0),46),(t10+.1,(-13,12,28),(-1.5,6.6,0),46)),[d],names=('stadt','mauer','rand'));c=ctx(f);glow(c,'Das Beste:',185,W/2,262,t,T('das Beste')-.1,T('aus genau')-.05,YL);glow(c,'aus Trümmern!',170,W/2,262,t,k-.1,T('ohne es')-.05,OR);glow(c,'ohne es zu wissen',145,W/2,262,t,T('ohne es'),t10,WH);return f,c
WS=M3();_w=np.random.default_rng(13);WS.box(-30,30,-30,30,-3,-1.2,(120,110,94),4,1.)
for r_ in range(-7,8):
    x=-22+(r_%2)*2.2
    while x<22:w_=3.4+1.6*_w.random();WS.box(x+.09,x+w_-.09,r_*2.6+.09,r_*2.6+2.5,-1.4,.12*_w.random(),(lambda k:tuple(int(v*k) for v in (196,184,160)))(.80+.26*_w.random()),4,.55);x+=w_
SPK=[(-20+40*_w.random(),-17+34*_w.random(),_w.random()) for _ in range(150)];G3.keep('wand',WS)
def Kq(t):                                               # diamonds in the stone
    k=T('Diamanten');w=T('so winzig');n=T('mit bloßem');d=M3();z_=mix(1,.42,S(t,w-.2,w+.6))
    for i,(x,y,q) in enumerate(SPK):
        a=k-.1+.35*q;s_=(.30+.42*q)*pop(t,a)*z_
        if s_>.02:gem(d,x,y,.35,s_,t*1.4+i,(150,230,255))
    f=G3.draw(['wand'],[d],*(lambda v:(v[0],v[1]))(cam3(t,(t10,(-9,-5,24),(-1,0,0),46),(k,(-3,2,17),(0,1,0),46),(w,(3,3,16),(0,1,0),46),(t11+.1,(7,4,34),(0,1.5,0),46))),fv=46,srange=24,sat=(0,0,0),t=t,sun=(-.6,.6,.7));c=ctx(f)
    for i,(x,y,q) in enumerate(SPK):
        tw=max(0,math.sin(t*5+i*1.9))**6*(t>k+.3)
        if tw>.05:px,py=G3.pt(x,y,.6)[:2];r_=60*tw*(.4+q)*z_;[(path(c,[(px-r_*a,py-r_*b),(px+r_*a,py+r_*b)]),c.set_line_width(5),rgb(c,WH,tw),c.stroke()) for a,b in((1,0),(0,1))]
    glow(c,'Diamanten!',205,W/2,262,t,k-.05,w-.1,(120,220,255));glow(c,'winzig klein',185,W/2,262,t,w,n-.05,WH);glow(c,'unsichtbar!',190,W/2,262,t,n+.1,t11,YL);return f,c
def astro(d,x,z,t,ph,ry=0.,q=1.7,col=(58,92,150)):       # field clothes, cap, rucksack, hammer
    m=man3(t*.8,ph,.55,col=col,hat=(236,236,240),arm=.45,leg=(150,130,96));m.box(-.40,-.13,1.0,1.55,-.22,.22,(206,120,50),0);d.join(m,x,0,z,ry=ry,q=q);a=(x+.95*q*.55,1.15*q,z+.3);b=(a[0]+.5,a[1]+.75+.35*math.sin(t*5+ph),a[2]);d.tube(a,b,.05,.05,(130,90,56),n=5);d.box(b[0]-.12,b[0]+.12,b[1]-.10,b[1]+.24,b[2]-.1,b[2]+.1,(90,94,102),0)
def Lq(t):                                               # Apollo
    a=T('Astronauten');m_=T('für den Mond');d=M3();astro(d,-3.+(t-t11)*.5,2,t,0);astro(d,2.6+(t-t11)*.35,.2,t,2.);astro(d,-6+(t-t11)*.4,-3.4,t,4.);d.ball((6,17,-40),5.4,(214,226,240),2,.90,n=26)
    for i in range(7):an=i*1.7;d.ball((6+3.2*math.cos(an)*(.4+.08*i),17+3.2*math.sin(an)*(.4+.08*i),-35.6),.5+.12*(i%3),(186,204,226),2,.80,n=12,sy=1.)
    f=G3.draw(['mondplatz'],[d],*(lambda v:(v[0],v[1]))(cam3(t,(t11,(-6,3.6,17),(-.5,3.4,0),54),(m_,(1,3.8,17),(1.5,5.2,-2),54),(t12+.1,(4,4.2,18),(3,7,-6),54))),fv=54,srange=30,sat=(0,0,0),t=t,sun=(-.4,.7,.6));c=ctx(f)
    year(c,'1970',330,t,t11+.05,a-.1);glow(c,'Apollo-Astronauten',140,W/2,262,t,a-.05,m_-.1,WH);glow(c,'Üben für den Mond',145,W/2,262,t,m_-.05,t12,YL);return f,c
def Mq(t):                                               # from the tower to the rim
    k=T('Kirchturm');tr=T('auf den Trümmern');r=T('Und rundherum')
    if t<r-.02:
        d=M3();d.join(man3(t,0,0,col=(210,60,60),hat=0,arm=.5),-3.25+1.2,12.7,1.2,ry=.6,q=.62);f=town(t,cam3(t,(t12,(-24,9,28),(-3,7.5,0),46),(k,(-9,17,20),(-3.2,13.0,0),42),(tr,(1,16,11),(-3.2,13.4,0),42),(r+.1,(2.5,15,8),(-3.2,13.4,-1),46)),[d]);c=ctx(f);glow(c,'auf den Trümmern',150,W/2,262,t,tr,r,OR);return f,c
    if t<T('siehst du den')+.02:a=mix(-.6,1.5,R(t,r-.1,T('siehst du den')+.1));f=town(t,((-3.25,19,0),(-3.25+90*math.sin(a),9.,-90*math.cos(a)),60),fog=(420,1200));c=ctx(f);glow(c,'rundherum',185,W/2,262,t,r,99,WH);return f,c
    s_=T('siehst du den');f=ries(t,cam3(t,(s_,(NX+1.2,2.6,NZ+5.),(NX,.9,NZ-2),50),(s_+.9,(2,12,25),(0,.6,0),50),(size.DUR,(7,17,28),(0,.2,-.5),50)));c=ctx(f);rim(c,S(t,s_+.2,s_+1.0),1.,15) if t>s_+.2 else 0;pin(c,t,s_-.5);glow(c,'der Kraterrand',165,W/2,262,t,T('den Kraterrand')+.05,99,YL);return f,c
CUT=[t1,T('Siehst'),t2,t3,t4,T('Und sie finden'),t5,t6,T('Vor fünfzehn'),t7,t8,t9,t10,t11,t12,T('Und rundherum'),T('siehst du den')];SCN=[A,Bq,Bq,Cq,Dq,Eq,Eq,Fq,Gq,Gq,Hq,Iq,Jq,Kq,Lq,Mq,Mq,Mq]
BIG=['Keiner wusste es!','nicht der Krater!','25 km breit!','Ein Vulkan!','Kein Vulkan!','70.000 km/h','größer als die Stadt!','Diamanten!','der Kraterrand'];WATER=[];SWELL=[(T('rast hier')-.6,IMP)];STOP_=t6-.45;DARK=[(t6,T('Er ist'))];HOT=[(t3,t5),(t9,t11)]
FX_=[['rumble',T('alter')-.4,1.9,.35],['rumble',T('rast hier'),2.0,.4],['impact',IMP,1.3],['impact',IMP+.12,.9],['rumble',IMP,2.8,.6],['crack',IMP+.05,.4],['rumble',t8,2.4,.25],['tick',T('Dann schauen')+.5,.16],['tick',T('Dann schauen')+1.55,.16],['tick',T('Dann schauen')+2.6,.16],['chime',T('Diamanten')-.05,.16]]
