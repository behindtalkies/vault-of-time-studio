import size;size.tall(75.7)
from gx import *
T=lambda s,n=0,e=0:at(3,s,n,e)
def rs(L,n=420):
    L=np.asarray(L,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];u=np.linspace(0,d[-1],n);return np.stack([np.interp(u,d,L[:,k]) for k in(0,1)],1)
OL,NW=rs(G_['rh_old']),rs(G_['rh_new'])
def match_(O,N):                                         # every point of the old river finds its place on the new one, always moving on
    j=0;o=[]
    for p in O:
        k=max(j,min(len(N)-1,int(np.argmin(np.hypot((N[:,0]-p[0])*.4,N[:,1]-p[1])))));k=min(k,j+6);o.append(k);j=k
    o=np.array(o,float);o=np.interp(np.arange(len(O)),[0,len(O)-1],[0,len(N)-1])*.35+o*.65;o[-1]=len(N)-1;q=np.arange(len(N));return np.stack([np.interp(o,q,N[:,k]) for k in(0,1)],1)
TO=match_(OL,NW)
def course(u):                                           # u = one number or one per point
    u=np.asarray(u,float);u=u[...,None] if u.ndim else u;return OL*(1-u)+TO*u
def spr(t,a,d=.55):
    u=(t-a)/d
    return 0. if u<=0 else 1-math.exp(-5.2*u)*math.cos(9.5*u) if u<2.2 else 1.
SAND=(222,206,160);GRASS=(116,158,74);BLUE=(30,112,196)
# ---- 3D model of one loop
LP=smooth([(-6,95),(-6.5,40),(-5.5,20),(-3.6,9.5),(3,5.4),(12,6.6),(21,5.6),(27,-1),(25,-10),(16,-14.6),(6,-13.2),(-1.6,-14),(-5,-20),(-6.4,-34),(-6,-60),(-7,-120)],12)
CT_=smooth([(-3.6,9.8),(-3.2,4),(-3.0,-2),(-2.9,-8),(-3.4,-16.5)],10)
def ribbon(m,L,w,y,col,k=4,u=1.,u0=0.,u1=1.):
    L=np.asarray(L,float);n=len(L);a=int(u0*(n-1));b=max(a+1,int(math.ceil(u1*(n-1))));g=np.gradient(L,axis=0);g/=np.linalg.norm(g,axis=1)[:,None]+1e-9;N=np.stack([-g[:,1],g[:,0]],1);W_=np.broadcast_to(np.asarray(w,float),(n,))[:,None]*.5;A,B__=L+N*W_,L-N*W_
    for i in range(a,min(b,n-1)):m.quad((A[i][0],y,A[i][1]),(A[i+1][0],y,A[i+1][1]),(B__[i+1][0],y,B__[i+1][1]),(B__[i][0],y,B__[i][1]),col,k,u)
LD=M3();LD.quad((-160,0,70),(160,0,70),(160,0,-230),(-160,0,-230),GRASS,4,2.4);_r=np.random.default_rng(7);_LA=np.asarray(LP)
far=lambda x,z,d:np.hypot(_LA[:,0]-x,_LA[:,1]-z).min()>d and not(-9<x<1.5 and -19<z<12)
for i in range(90):
    x,z=-60+130*_r.random(),24-130*_r.random();a,b=3+4*_r.random(),2.5+3.5*_r.random()
    if far(x,z,7.5):y=.012+i*.0004;LD.quad((x-a,y,z+b),(x+a,y,z+b),(x+a,y,z-b),(x-a,y,z-b),((196,184,98),(150,176,84),(176,150,92),(96,142,66),(210,196,120))[i%5],4,.8)
for i in range(240):
    x,z=-62+134*_r.random(),20-120*_r.random()
    if far(x,z,5.2):(tr3 if i%3 else fir)(LD,x,z,2.6+2.2*_r.random(),i)
for i,(x,z) in enumerate(((10,-2.5),(13,-4.6),(16.4,-3),(13.4,-.6),(17.6,-6.4),(9.6,-6.2),(20,-3.6))):house(LD,x,z,.5*i,.52,i)
LD.box(14.2,15.4,0,3.2,-8.4,-7.2,(236,226,206),4,1.);LD.tube((14.8,3.2,-7.8),(14.8,5.6,-7.8),.9,.02,(120,66,52),0,n=4)
G3.keep('land',LD);LO=M3();ribbon(LO,LP,7.2,.10,SAND,4,.7);G3.keep('ufer',LO)
SCH=M3();SCH.quad((-160,.2,70),(160,.2,70),(160,.2,69),(-160,.2,69),GRASS,4,1)
COAT=((150,96,60),(96,110,72),(170,140,92),(120,84,64))
def digm(d,t,n=9,u0=0.,u1=1.):
    P_=np.asarray(CT_)
    for i in range(n):
        p=along(P_,mix(u0,u1,(i+.5)/n));s_=1 if i%2 else -1;x,z=p[0]+s_*1.0,p[1];d.join(man3(t*1.3,i*1.7,.35,col=COAT[i%4],hat=(196,168,110),arm=.5+.45*math.sin(t*5+i*2)),x,.1,z,ry=math.pi if s_>0 else 0,q=1.0)
        a=.5+.45*math.sin(t*5+i*2);d.tube((x-s_*.35,.5+.5*a,z),(x-s_*1.2,.35+.9*a,z),.045,.045,(140,100,60),n=5)
        if i%3==0:d.ball((x+s_*1.5,.1,z+.6),.75,(150,116,76),4,.5,n=8,sy=.6)
def loop3(t,cam,cut=0.,open_=0.,old=1.,extra=None,mood={},lvl=0.):
    # cut = trench dug, open_ = river has widened it, old = strength of the old loop
    d=M3();w=M3();L=np.asarray(LP);n=len(L);i0=int(np.argmin(np.hypot(L[:,0]+3.6,L[:,1]-9.8)));i1=int(np.argmin(np.hypot(L[:,0]+3.4,L[:,1]+16.5)+(np.arange(n)<i0+20)*99))
    wi=np.full(n,5.4+lvl);wi[i0+3:i1-3]=mix(1.5,5.4,old)+lvl*old;c_=np.array([BLUE]*n,float)
    ribbon(d,L[:i0+4],wi[:i0+4],.17,BLUE,4,1.5);ribbon(d,L[i0+2:i1-1],wi[i0+2:i1-1],.165,tuple(int(mix(a,b,old)) for a,b in zip((74,122,84),BLUE)),4,1.5);ribbon(d,L[i1-3:],wi[i1-3:],.17,BLUE,4,1.5)
    if cut>0:
        q=mix(1.25,6.4,open_);ribbon(d,CT_,q+mix(1.1,1.6,open_),.13,(166,128,84) if open_<.02 else SAND,4,.6,0,cut);ribbon(d,CT_,q,.145,(110,82,54),4,.5,0,cut)
        if open_>0:ribbon(d,CT_,q*.98-.0,.175,BLUE,4,1.5,0,min(1,open_*5))
    for k in range(40):                                  # current
        v=(t*.045+k/40)%1;p=along(L,v)
        if i0/n+.02<v<i1/n-.02 and old<.5:continue
        d.ball((p[0]+.9*math.sin(k*2.1),.2,p[1]+.9*math.cos(k*1.3)),.13,(240,250,255),2,1.05,n=5,sy=.35)
    if open_>.1:
        for k in range(16):p=along(CT_,(t*.75+k/16)%1);d.ball((p[0]+(.2+1.6*open_)*math.sin(k*2.3),.21,p[1]),.15,(244,252,255),2,1.15,n=5,sy=.35)
    if extra:extra(d,w)
    e,a,f=cam;return G3.draw(['land','ufer'],[d],e,a,fv=f,water=w,srange=55,sat=(5,0,-4),t=t,**{**dict(sun=(.5,.8,.35),fog=(90,230)),**mood})
t1=T('So sah');t2=T('Dann kommt');t3=T('Aber wie');t4=T('Tulla hat');t5=T('Viele Bauern');t6=T('Aber es');t7=T('Achtzehnhundertsechsundsiebzig');t8=T('Nur hat');t9=T('Das Hochwasser');t10=T('Deshalb');t11=T('Und die alten')
C0=(8.395,49.195)
def rl(c,cam,L,t,w=15,al=1.,col=None):
    Q=clipl(PP(cam,L))
    if len(Q)>2:flow(c,Q,t,w,al) if col is None else gline(c,Q,col,w,al)
def A(t):                                                # hook: the river is pulled straight
    k=T('gekürzt')-.35;cam=zc(t,(-.6,8.40,49.19,2150,16,-9),(1.6,8.395,49.2,1850,12,-2),(t1+.1,8.39,49.2,2150,8,2));f=pm(cam,['rhe'],.15);c=ctx(f);u=spr(t,k)
    if t>k:rl(c,cam,OL,t,7,.35,RE)
    rl(c,cam,course(u),t,19);(gline(c,part(PP(cam,NW),S(t,.0,1.1)),RE,12,.95*(1-S(t,k,k+.4))) if t<k+.4 else 0);lay(c,'Rhein',120,W*.27,960,t,.05,k,-4);glow(c,'81 km länger',170,W/2,300,t,-.3,k-.02,YL);glow(c,'gekürzt!',225,W/2,300,t,k,t1,RE);return f,c
def marsh(c,cam,t,a):
    r=np.random.default_rng(11)
    for i in range(34):
        j=int(r.integers(10,410));p=OL[j]+r.normal(0,1,2)*np.array([.016,.010]);x,y=cam(*p)[:2];q=pop(t,a+i*.025)
        if q>.02:
            for dx,h in((-16,30),(-6,44),(5,36),(15,26)):path(c,[(x+dx*.6,y),(x+dx+3*math.sin(t*2+i),y-h*q)]);c.set_line_width(6);rgb(c,(196,232,140),.95);c.stroke()
            path(c,[(x-28,y+4),(x+28,y+4)]);c.set_line_width(7);rgb(c,(90,180,220),.9*q);c.stroke()
def isles(c,cam,t,a):
    r=np.random.default_rng(5)
    for i in range(26):
        j=int(8+i*15.6);p=OL[j];x,y=cam(*p)[:2];q=pop(t,a+i*.03);g=OL[min(419,j+3)]-OL[max(0,j-3)];an=math.atan2(-g[1]*1.5,g[0])
        if q>.02:c.save();c.translate(x,y);c.rotate(an);c.scale(1,.42);c.new_path();c.arc(0,0,25*q,0,7);c.restore();rgb(c,(236,220,160),1);c.fill_preserve();c.set_line_width(4);rgb(c,(70,130,60),1);c.stroke()
@SC
def cot(c,roof=(196,84,56)):
    sh(c,70);c.rectangle(-52,-62,104,62);rgb(c,(244,232,208),1);c.fill_preserve();c.set_line_width(5);rgb(c,(90,66,48),1);c.stroke();path(c,[(-66,-58),(0,-116),(66,-58)],True);rgb(c,roof,1);c.fill_preserve();rgb(c,(90,50,36),1);c.stroke();c.rectangle(-14,-36,28,36);rgb(c,(110,72,46),1);c.fill();[(c.rectangle(q,-46,18,18),rgb(c,(110,160,190),1),c.fill()) for q in(-42,24)]
def Bq(t):                                               # how it was
    s_=T('Überall');su=T('Sümpfe');i_=T('Inseln');h=T('Nach jedem');b=T('ein neues');d_=T('Manche');cam=zc(t,(t1,8.39,49.2,1750,8,2),(s_,8.40,49.22,2300,12,4),(h,8.40,49.20,2600,14,2),(d_,8.405,49.195,3900,18,-3),(t2+.1,8.41,49.195,4400,20,-5));f=pm(cam,['rhe'],.15);c=ctx(f)
    w=S(t,b-.5,b+.5);shf=OL+w*np.stack([.010*np.sin(np.arange(420)*.13),.006*np.cos(np.arange(420)*.17)],1);wd=mix(15,26,S(t,h+.5,b-.4))*(1 if t<b-.4 else mix(1,.62,S(t,b-.4,b+.4)))
    if w>0:rl(c,cam,OL,t,9,.45,(200,190,150))
    rl(c,cam,shf,t,wd*(1+.6*S(t,h,d_)))
    marsh(c,cam,t,su) if t>su else 0;isles(c,cam,t,i_) if i_<t<b else 0
    year(c,'vor 200 Jahren',300,t,t1+.7,s_-.05);glow(c,'Schlingen',190,W/2,300,t,T('Schlingen'),su-.05,WAT);glow(c,'Sümpfe',200,W/2,300,t,su,i_-.05,GR);glow(c,'Inseln',200,W/2,300,t,i_,h,YL);glow(c,'neues Bett!',190,W/2,300,t,b,d_-.05,WAT)
    if t>d_-.1:
        u=S(t,T('umziehen')-.7,T('umziehen')+.5)
        for k,(lo,la) in enumerate(((8.418,49.222),(8.440,49.214),(8.416,49.196),(8.438,49.188),(8.424,49.176))):x,y=cam(lo+.026*u,la+.004*u)[:2];cot(c,x,y-26*abs(math.sin(u*math.pi*5+k))*(0<u<1),1.05*pop(t,d_-.05+k*.08))
        glow(c,'Dorf zieht um!',160,W/2,300,t,d_+.35,t2,YL)
    return f,c
def Cq(t):                                               # Tulla
    k=T('Karlsruhe');n=T('Johann');g=T('gerade');cam=zc(t,(t2,8.40,49.12,1300,6,0),(k,8.40,49.05,2500,14,-3),(n+.6,8.39,49.09,2300,12,-2),(g,8.395,49.19,1900,10,2),(t3+.1,8.395,49.2,2000,8,3));f=pm(cam,['rhe'],.15);c=ctx(f);rl(c,cam,OL,t,16)
    dotp(c,*cam(8.404,49.009)[:2],RE,t,k-.1,20);lay(c,'Karlsruhe',88,cam(8.404,49.009)[0]+40,cam(8.404,49.009)[1]+84,t,k,g-.1)
    q=pop(t,n-.1)*(1-S(t,g-.7,g-.35))
    if q>.02:x,y=cam(8.43,49.065)[:2];man(c,mix(W*.62,W*.58,R(t,n,t3)),1130,3.1*q,t*.55,0,1,(52,60,84))
    glow(c,'J. G. Tulla',190,W/2,300,t,n,g-.45,WH)
    if t>g-.4:Q=PP(cam,[OL[0],OL[-1]]);gline(c,part(Q,S(t,g-.4,g+.15)),RE,15);glow(c,'gerade!',225,W/2,300,t,g-.02,t3,RE)
    return f,c
def Dq(t):                                               # how?
    b=T('ganz ohne');f=loop3(t,cam3(t,(t3,(-22,52,58),(4,0,-8),46),(b,(-16,36,46),(5,0,-6),46),(t4+.1,(-15,31,40),(4,0,-5),46)));c=ctx(f);glow(c,'Wie geht das?',165,W/2,270,t,t3+.05,b-.05,YL);glow(c,'Ohne Bagger?',165,W/2,270,t,b,t4,RE);return f,c
def Eq(t):                                               # the trick
    g=T('graben');e=T('engste');r=T('Den Rest');a=T('Er nimmt');b=T('immer breiter')
    cut_=S(t,g-.4,r-.4);op=0 if t<r+.4 else mix(.0,.16,S(t,r+.4,r+1.2))+.84*S(t,a+.4,t5-.1)
    f=loop3(t,cam3(t,(t4,(-15,31,40),(4,0,-5),46),(g,(-15,14,20),(-3.5,0,-1),44),(e,(-12,13,17),(-3,0,-4),46),(r,(-10,17,25),(-1,0,-4),46),(a,(-13,27,36),(3,0,-5),46),(t5+.1,(-9,37,41),(6,0,-6),46)),cut_,op,1-.92*S(t,a+1.0,t5),lambda d,w:digm(d,t) if g-.7<t<r+.3 else None)
    c=ctx(f);glow(c,'Der Trick',200,W/2,270,t,T('einen Trick')-.05,g-.1,YL);glow(c,'schmaler Kanal',165,W/2,270,t,T('schmalen'),e-.05,WH);glow(c,'engste Stelle',170,W/2,270,t,e,r-.05,YL);glow(c,'macht der Rhein!',155,W/2,270,t,T('der Rhein',2) if 0 else r+.5,a-.05,WAT);glow(c,'Abkürzung',190,W/2,270,t,T('Abkürzung'),b-.1,WAT);glow(c,'immer breiter',170,W/2,270,t,b,t5,WAT);return f,c
def crowd(d,t):
    s_=T('Achtzehnhundertsiebzehn')+.45
    for i in range(16):
        x=-13.5-1.5*(i%4)+.4*math.sin(i*3);z=7.5-1.55*(i//4)-.5*(i%2)-1.4*(i%4)*.3;j=.18*abs(math.sin(t*6+i*1.7));d.join(man3(t,i,.12,col=COAT[i%4],hat=((196,168,110),(70,56,44))[i%2],up=.55+.45*math.sin(t*6+i)),x,j,z,ry=-.15,q=1.05)
        if i%2==0:d.tube((x+.25,j+.6,z+.2),(x+.45,j+2.9,z+.2),.04,.04,(150,110,66),n=5);[d.tube((x+.45,j+2.8,z+.2+q),(x+.48,j+3.35,z+.2+q*1.3),.03,.02,(150,154,160),n=4) for q in(-.18,0,.18)]
    if t>s_-.3:
        for i in range(8):
            u=S(t,s_-.3+i*.05,s_+.35+i*.05);x=mix(-3.,-8.2,u);z=8.6-1.35*i;d.join(man3(t,i,1-u,col=(44,70,140),hat=(28,30,40),leg=(228,226,216),arm=.35),x,0,z,ry=math.pi,q=1.12);d.tube((x-.35,.75,z+.25),(x-.75,2.7,z+.25),.045,.035,(96,66,44),n=5);d.tube((x-.72,2.55,z+.25),(x-.84,3.2,z+.25),.02,.012,(210,214,222),n=4)
def Fq(t):
    s_=T('müssen Soldaten');y=T('Achtzehnhundertsiebzehn');f=loop3(t,cam3(t,(t5,(-6,4.2,14.5),(-14.5,1.4,4),46),(y,(-7.6,4.4,16),(-12.6,1.3,3.4),54),(s_,(-9.4,5.4,18.5),(-11.4,1.1,2.6),56),(t6+.1,(-10.6,6.4,19),(-11.2,.8,2),56)),1.,0.,1.,lambda d,w:(crowd(d,t),digm(d,t,7)));c=ctx(f)
    glow(c,'wütend!',220,W/2,270,t,T('wütend')-.05,y-.1,RE);year(c,'1817',380,t,y,s_-.05);glow(c,'Soldaten!',205,W/2,270,t,T('Soldaten'),t6,(120,150,255));return f,c
def Gq(t):                                               # loops go, one by one
    k=T('Schlinge für');cam=zc(t,(t6,8.40,49.17,1950,12,-3),(t7,8.395,49.2,1800,10,2));f=pm(cam,['rhe'],.15);c=ctx(f);i=np.arange(420)/420.;p=mix(-.12,1.12,R(t,k-.2,T('fällt')+.7));u=np.clip((p-i)/.10,0,1);u=u*u*(3-2*u);rl(c,cam,OL,t,7,.4,RE);rl(c,cam,course(u),t,18);glow(c,'Es klappt!',195,W/2,300,t,T('klappt')-.05,k-.05,GR);glow(c,'Schlinge für Schlinge',135,W/2,300,t,k,t7,WAT);return f,c
_rl=G_['rhein_l'];_a=min(range(len(_rl)),key=lambda i:math.hypot(_rl[i][0]-7.59,_rl[i][1]-47.56));_b=min(range(len(_rl)),key=lambda i:math.hypot(_rl[i][0]-8.38,_rl[i][1]-49.63));OBR=_rl[_a:_b+1]
def bar(c,y,km,u,col,s_,t,a):
    if u<=0:return
    L_=(W-190)*km/354.*u;c.new_path();rr_(c,95,y,max(60,L_),86,43);rgb(c,(8,16,30),.45);c.fill();rr_(c,95,y-8,max(60,L_),86,43);rgb(c,col,1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();label(c,s_,95+max(60,L_)/2,y+34,t,a,99,68,rot=0)
def Hq(t):
    b=T('Basel');w=T('Worms');n=T('zweihundertdreiundsiebzig');v=T('Vorher');cam=zc(t,(t7,8.1,48.3,235,0,0),(b,8.05,48.08,255,0,0),(t8+.1,8.05,48.04,262,0,1));f=pm(cam,['rhe'],0);c=ctx(f)
    year(c,'1876',330,t,t7+.02,b-.25);riv(c,cam,OBR,t,18,1,max(.01,S(t,t7+.3,w+.1)));dotp(c,*cam(7.59,47.56)[:2],RE,t,b-.05,20);label(c,'Basel',cam(7.59,47.56)[0]+160,cam(7.59,47.56)[1]+16,t,b,n+.4 if 0 else v,78);dotp(c,*cam(8.38,49.63)[:2],RE,t,w-.05,20);label(c,'Worms',cam(8.38,49.63)[0]+180,cam(8.38,49.63)[1]+6,t,w,t8,78)
    if t>n-.3:
        x_=S(t,n-.3,n+.4);bar(c,1385,273,mix(.45,1,x_) if x_>.04 else 0,(40,130,240),'danach: 273 km',t,n+.05);z=T('dreihundertvierundfünfzig');bar(c,1255,354,mix(.45,1,S(t,z-.4,z+.2)) if t>z-.38 else 0,(226,74,58),'vorher: 354 km',t,z-.05);glow(c,'−81 km',175,W/2,170,t,z+.55,t8,YL)
    return f,c
def Iq(t):                                               # race
    s_=T('schneller');a=T('Ein kurzer');L=np.asarray(LP);i0,i1=int(np.argmin(np.hypot(L[:,0]+3.6,L[:,1]-9.8))),int(np.argmin(np.hypot(L[:,0]+3.4,L[:,1]+16.5)+(np.arange(len(L))<60)*0+(np.arange(len(L))<90)*99));seg=L[i0:i1]
    def ex(d,w):
        u=R(t,a-.2,s_+.3);p=along(CT_,min(1,u*1.0));q=along(seg,min(1,u*.30))
        for (x,z),cc in((p,(250,200,40)),(q,(236,70,60))):b_=.12*math.sin(t*6);d.tube((x,.2,z),(x,.75+b_,z),.5,1.05,cc,0,n=10);d.tube((x,.7,z),(x,2.9,z),.06,.06,(110,76,46),n=5);d.quad((x,1.1,z),(x,2.8,z),(x+1.35,1.25,z+.1),(x+1.3,1.15,z+.1),(250,250,246),0)
    f=loop3(t,cam3(t,(t8,(-9,37,41),(6,0,-6),46),(a,(-10,31,34),(8,0,-5),46),(t9+.1,(-12,27,27),(6,0,-6),48)),1.,1.,1.,ex);c=ctx(f);glow(c,'Der Haken',195,W/2,270,t,T('Haken')-.35,a-.05,RE);glow(c,'kürzer = schneller',145,W/2,270,t,s_-.6,t9,YL);return f,c
KO=(6.96,50.94)
def Jq(t):                                               # flood goes on downstream
    w=T('weiter unten');cam=zc(t,(t9,8.3,49.0,230,0,0),(w,7.7,50.2,170,0,-2),(t10+.1,7.4,50.5,190,2,-3));f=pm(cam,['rhe'],0);c=ctx(f);L=_rl[_a:];Q=PP(cam,L);flow(c,clipl(Q),t,13);u=S(t,t9+.2,w+.7);n=len(Q);j=int(mix(6,n*.80,u));gline(c,clipl(Q[max(0,j-26):j]),RE,28,.95)
    if t>w:Z=cam(*KO)[:2];dotp(c,*Z,RE,t,w+.1,20);lay(c,'Köln',96,Z[0]+150,Z[1]-20,t,w+.15,t10);[ (c.new_path(),c.arc(*Z,60+150*(((t*1.1+k/3)%1)),0,7),c.set_line_width(9),rgb(c,RE,1-((t*1.1+k/3)%1)),c.stroke()) for k in range(3)]
    glow(c,'Hochwasser',185,W/2,300,t,T('Hochwasser',1),T('nicht, es'),WAT);glow(c,'weiter unten!',165,W/2,300,t,w,t10,RE);return f,c
PO=[(7.565,47.78),(7.575,48.035),(7.585,48.09),(7.62,48.18),(7.735,48.32),(7.775,48.42),(7.815,48.48),(7.83,48.56),(7.945,48.67),(8.06,48.78),(8.29,48.965),(8.405,49.19),(8.445,49.255)]
def Kq(t):
    p=T('An dreizehn');e=T('darf er');cam=zc(t,(t10,8.0,48.6,300,0,0),(p,8.0,48.52,330,0,1),(t11+.1,7.98,48.5,342,0,2));f=pm(cam,['rhe'],0);c=ctx(f);riv(c,cam,OBR,t,14);n=0
    for i,(lo,la) in enumerate(PO):
        a=p-.35+i*.06;q=pop(t,a)
        if q<=.02:continue
        n+=1;x,y=cam(lo+.02,la)[:2];g=1+.28*S(t,e,T('Ufer'))*(1+.12*math.sin(t*4+i));c.save();c.translate(x+16,y);c.rotate(-1.15);c.scale(1.5,1);c.new_path();c.arc(0,0,max(.01,21*q*g),0,7);c.restore();rgb(c,(70,220,235),.85);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke()
    glow(c,'Platz zurück',180,W/2,215,t,T('Platz')-.1,p-.05,GR);glow(c,'13 Stellen',195,W/2,215,t,p+.05,e-.05,YL);glow(c,'darf überlaufen',160,W/2,215,t,e,t11,WAT)
    lay(c,'Basel',70,cam(7.59,47.56)[0]+130,cam(7.59,47.56)[1]+30,t,T('Basel',1),t11);lay(c,'Mannheim',70,cam(8.47,49.49)[0]-190,cam(8.47,49.49)[1]+10,t,T('Mannheim'),t11);return f,c
ARC=[]
for a,b in((38,66),(84,112),(118,150),(168,196),(214,250),(252,282),(284,312),(318,348),(352,396)):ARC.append(OL[a:b])
def Lq(t):                                               # today from above
    v=T('von oben');j=T('Jeder dieser');cam=zc(t,(t11,8.41,49.20,2300,10,-6),(v,8.405,49.205,5600,14,-3),(j,8.405,49.215,4300,12,0),(size.DUR,8.40,49.21,1950,6,4));f=pm(cam,['rhe'],.12);c=ctx(f)
    for i,L in enumerate(ARC):
        a=j-.25+.13*i;u=S(t,a,a+.45)
        if u>0:Q=clipl(PP(cam,L));gline(c,part(Q,u),YL,15,.95)
    if t<j+.2:
        for i,L in enumerate((G_['loop'],)):Q=clipl(PP(cam,L));gline(c,part(Q,S(t,T('siehst')-.1,v+.3)),YL,17,1-S(t,j,j+.2))
    glow(c,'bis heute!',195,W/2,300,t,T('bis heute'),j-.3,YL);glow(c,'früher der Rhein',160,W/2,300,t,T('war einmal'),99,WAT);return f,c
CUT=[t1,t2,t3,t5,t6,t7,t8,t9,t10,t11];SCN=[A,Bq,Cq,lambda t:Dq(t) if t<t4 else Eq(t),Fq,Gq,Hq,Iq,Jq,Kq,Lq]
BIG=['gekürzt!','gerade!','wütend!','Soldaten!','−81 km','Dorf zieht um!','weiter unten!'];WATER=[(t4+5.4,t5),(T('Nach jedem'),T('Manche')),(t9,t10),(T('darf er'),t11)];SWELL=[(T('Er nimmt'),T('Er nimmt')+1.6)];STOP_=t8-.45;DARK=[];HOT=[(t4+1,t5),(t8,t10)];FX_=[['rumble',T('Nach jedem'),2.8,.2],['scratch',T('graben')-.2,3.0,.05],['rumble',t9,2.6,.25]]
