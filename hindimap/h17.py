import size;size.tall(66.1)
from land3d import *
from g3d import *
M=KIT+'data/s9maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT,ICE=(60,210,255),(255,120,40),(190,232,255);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
def smo(P,n=8):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for a,b,c_,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n):w=i/n;o.append(tuple(.5*((2*b)+(c_-a)*w+(2*a-5*b+4*c_-d)*w*w+(-a+3*b-3*c_+d)*w**3)))
    return o+[tuple(P[-1])]
_e=[q for q in json.load(open(KIT+'data/s5maps/meta.json')) if q['n']=='he8'][0];_i=cv2.imread(KIT+'data/s5maps/he8.png');_N=256*256;_cx=int((73.2+180)/360*_N-_e['x0']);_c2=int((78.9+180)/360*_N-_e['x0']);_Y=lambda a:int((1-math.asinh(math.tan(math.radians(a)))/math.pi)/2*_N-_e['y0']);_y1,_y2=_Y(36.2),_Y(32.4);_i=_i[_y1:_y2,_cx:_c2].astype(np.float32);_i=255*(_i/255)**.72;_l=_i.mean(2,keepdims=True);HE=Lay((_l+(_i-_l)*1.2).clip(0,255).astype(np.uint8),(_e['x0']+_cx)/_N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*(_e['y0']+_y1)/_N)))),_N/360,60);match(HE,BA,None,1.0,70)
RT=smo([(74.80,34.08),(74.78,34.22),(74.90,34.26),(75.10,34.28),(75.29,34.30),(75.41,34.255),(75.475,34.28),(75.58,34.31),(75.76,34.43),(76.13,34.56),(76.36,34.38),(76.77,34.28),(77.05,34.31),(77.33,34.19),(77.58,34.16)]);ZJ=(75.475,34.28)
tg=lambda c,cam,s,p,t,a,b,col=YE,q=62,h=130,dx=0:tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
def S_(x,a,b):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
ASP,LINE_=(58,60,66),(236,238,240);WIN=dict(DAY,sun=(-.5,-.52,.55),sunc=(.98,.92,.84),amb=(.50,.56,.66),top=(.26,.46,.74),hor=(.80,.87,.94),fog=.0009);STORM=dict(WIN,sunc=(.55,.57,.62),amb=(.50,.55,.64),top=(.34,.42,.54),hor=(.70,.76,.84),fog=.0045)
def flakes(c,t,n=260,sp=620,wind=-260,al=.9,seed=1,y1=None):
    g=np.random.default_rng(seed);y1=y1 or H;A=g.random((n,4))
    for a in A:
        r=2+6*a[2]**2;q=sp*(.5+a[2]);x=(a[0]*(W+500)+wind*(.5+a[2])*t+30*math.sin(t*2+a[3]*9))%(W+100)-50;y=(a[1]*(y1+60)+q*t)%(y1+60)-30
        c.new_path();c.arc(x,y,r,0,7);rgb(c,WH,al*(.35+.6*a[3]));c.fill()
def strip(m,x0,x1,y,w=9,z=0,n=40):
    xs=np.linspace(x0,x1,n+1)
    for a,b in zip(xs,xs[1:]):
        m.quad((a,y-w/2,z),(b,y-w/2,z),(b,y+w/2,z),(a,y+w/2,z),ASP)
        for e in(-w/2+.4,w/2-.4):m.quad((a,y+e-.09,z+.03),(b,y+e-.09,z+.03),(b,y+e+.09,z+.03),(a,y+e+.09,z+.03),LINE_)
        m.quad((a,y-.08,z+.03),(a+(b-a)*.5,y-.08,z+.03),(a+(b-a)*.5,y+.08,z+.03),(a,y+.08,z+.03),LINE_)
def hill(n=300,seed=2,snow=0.):                              # steep slope behind a mountain road; road runs along x at y=0
    g=np.random.default_rng(seed);X,Y=np.meshgrid(np.linspace(-170,230,401),np.linspace(-90,210,n));r=np.clip((Y-6.5)/120,0,1);Z=np.where(Y>6.5,r**.86*98*(1+.16*np.sin(X*.05+1)+.10*np.sin(X*.13+Y*.05))+2.6*np.sin(X*.31+Y*.23)*np.clip((Y-9)/18,0,1),np.where(Y<-6.5,-(np.clip(-Y-6.5,0,90)**.95)*.62+1.5*np.sin(X*.2)*np.clip((-Y-8)/20,0,1),-.1));return X,Y,Z
def surf3(X,Y,Z,col,mat=5):
    P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m=Mesh();m.add(T,col(T) if callable(col) else col,mat);return m.arr()
HX,HY,HZ=hill();_NZ=lambda T:np.abs(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])[:,2])/(np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)+1e-9)
SNO=np.float32((.84,.88,.95));ROC=np.float32((.44,.41,.38))
def mixc(T,lim,sf=.10):
    n=len(T)//2;c_=(T[:n].mean(1)+T[n:].mean(1))/2;x,y,z=c_.T;nz_=(_NZ(T[:n])+_NZ(T[n:]))/2
    k=.5+.30*np.sin(x*.21+1.3*np.sin(z*.05+y*.06))+.22*np.sin(x*.47+.9*np.sin(z*.11)+y*.09)+.16*np.sin(z*.23+x*.05)+(nz_-lim)*.9+np.clip(z/130,-.5,.8)*.55
    q=S_(k,.5-sf*1.6,.5+sf*1.6)[:,None];q=np.concatenate([q,q]);return ROC*(1-q)+SNO*q
HILL=surf3(HX,HY,HZ,lambda T:mixc(T,.69))
def road_():
    m=Mesh();strip(m,-170,230,0,10,.02,70)
    for x in range(-168,230,6):m.box(x,-5.9,0,2.6,.5,.8,(226,206,120) if (x//6)%2 else (40,40,44))
    for x in(-34,26,86):m.cyl(x,6.2,0,.10,5.2,(220,60,40),n=8);m.box(x,6.2,4.4,.2,1.8,1.4,(246,206,60))
    return m.arr()
RD_=road_()
def HOOK(t):
    lv_=3.0*S(t,.6,4.2)-.15;v=V3((-36+t*3.0,-25+t*1.2,10.5-t*.4),(6+t*2,7,3.2),1120,1010)
    A=[HILL,RD_,moved(CARS[1],1.5,-2.4,.05,180)]
    if lv_>0:X,Y=np.meshgrid(np.linspace(-170,230,90),np.linspace(-8.5,13,12));A.append(surf3(X,Y,lv_*(1+.16*np.sin(X*.23+Y*.3)+.10*np.sin(X*.61))+np.clip(Y-4,0,9)*.55*clip(lv_/2)-np.clip(-Y-5,0,4)*.4,SNO,7))
    f=v.draw(join(*A),mixL(WIN,STORM,S(t,0,1.5)),t,sb=(10,0,60));c=ctx(f);flakes(c,t,320);label2(c,'EVERY|WINTER...',170,W/2,280,t,.05,1.15,ICE);label2(c,'THE ROAD TO|LADAKH',150,W/2,270,t,1.25,2.85,WH);hl(c,'DISAPPEARS!',160,t,3.0,4.6,RE,y=270);return f,c
# ---------- the mountain cut open. 340 units = 13 km, not to scale
SH_=((-82,474),(-6,367),(74,213));UH=.17
def prof(x):
    x=np.asarray(x,np.float32);P=[(-400,-2),(-176,-2),(-168,9),(-140,40),(-112,62),(-82,80.6),(-58,104),(-38,118),(-20,88),(-6,62.4),(12,74),(34,92),(52,66),(74,36.2),(100,52),(124,44),(150,24),(168,9),(176,-2),(400,-2)];a=np.array(P);q=np.interp(x,a[:,0],a[:,1]);return np.where(q>0,q*1.8,q)
def msurf():
    X,Y=np.meshgrid(np.linspace(-400,400,301),np.linspace(0,330,130));b=prof(X)+2.2*np.sin(X*.33+Y*.2)*np.clip(Y/12,0,1)*np.clip(prof(X)/20,0,1);Z=b*(1+.45*np.clip(Y/170,0,1)*np.sin(Y*.02+X*.016+1.2))+np.clip(Y/200,0,1)*(40+46*np.sin(X*.022+2)+22*np.sin(X*.06+Y*.03));return surf3(X,Y,Z,lambda T:mixc(T,.60,.10))
MS=msurf();LAYR=[(1.02,(150,132,118)),(.74,(132,114,104)),(.48,(118,100,94)),(.24,(104,90,88)),(.0,(92,80,82))]
def cutm(L=170.,sh=(1,1,1),t=0,lit=True):
    m=Mesh();xs=np.r_[np.arange(-400,-176,16.),np.arange(-176,176.1,2.),np.arange(192,401,16.)];T0,T1=-5.0,6.4;op=lambda x:abs(x)<=172 and (x<-172+L or x>172-L);Q={k:[] for k in range(6)}
    for a,b in zip(xs,xs[1:]):
        x=(a+b)/2;za,zb=float(prof(a)),float(prof(b));o=op(x);top=lambda z,u:z*(1 if u>1 else u);skip=False
        for (sx,_),k in zip(SH_,sh):
            if abs(x-sx)<1.6 and k>0:
                zt=float(prof(sx));zbt=mix(zt,T1,k);skip=zbt
        W2=lambda x_,u:0 if u>1 or u==0 else 1.3*math.sin(x_*.09+u*9)*clip(float(prof(x_))/40)
        E_=[u for u,_ in LAYR]
        for j in range(4):
            u1,u0=E_[j],E_[j+1];f=lambda z,u,x_:T1+(z-T1)*min(1,u)+W2(x_,u) if z>T1 else min(z,T1)
            z1a,z1b,z0a,z0b=f(za,u1,a),f(zb,u1,b),f(za,u0,a),f(zb,u0,b)
            if skip is not False:
                z1a,z1b=min(z1a,skip),min(z1b,skip);z0a,z0b=min(z0a,skip),min(z0b,skip)
                if z1a-z0a<.01 and z1b-z0b<.01:continue
            m.quad((a,0,z0a),(b,0,z0b),(b,0,z1b),(a,0,z1a),LAYR[j][1],5)
        if not o:m.quad((a,0,T0),(b,0,T0),(b,0,min(zb,T1)),(a,0,min(za,T1)),(98,84,84),5)
        m.quad((a,0,-300),(b,0,-300),(b,0,min(T0,zb)),(a,0,min(T0,za)),(84,74,80),5)
    for lo,hi in((-172,-172+L),(172-L,172)) if L<171 else ((-172,172),):
        if hi-lo>1:
            m.quad((lo,8,T0),(hi,8,T0),(hi,8,T1),(lo,8,T1),(214,196,160),3 if lit else 0);m.quad((lo,0,T0),(hi,0,T0),(hi,8,T0),(lo,8,T0),(70,72,78));m.quad((lo,8,T1),(hi,8,T1),(hi,0,T1),(lo,0,T1),(150,140,124))
            for x in np.arange(lo+4,hi-2,8):m.box(x,4,T1-.5,3.4,1.2,.4,(255,244,210),mat=3)
    for (sx,_),k in zip(SH_,sh):
        if k>0:zt=float(prof(sx));zb=mix(zt,T1,k);m.quad((sx-2,3.2,zb),(sx+2,3.2,zb),(sx+2,3.2,zt+.6),(sx-2,3.2,zt+.6),(120,214,255),3);[m.quad((sx+s*2,0,zb),(sx+s*2,3.2,zb),(sx+s*2,3.2,zt),(sx+s*2,0,zt),(90,150,180)) for s in(-1,1)]
    for s in(-1,1):m.box(s*178,4,T0-.4,14,10,.5,(70,72,78));m.box(s*174,4,T0,2.0,10,9.5,(206,200,190))
    m.quad((-400,0,-300),(400,0,-300),(400,-1,-300),(-400,-1,-300),(60,54,60));return m.arr()
CUT0,CUT1=cutm(0,(0,0,0)),cutm(172.)
def cars(t,n=16,sp=26,sc=2.35,lim=170):
    o=[]
    for i in range(n):d=1 if i%2 else -1;x=((i/2)*(2*lim)/(n/2)+d*sp*(1+.07*(i%5))*t)%(2*lim)-lim;k=(0,1,3,2,5,6,7,0,4,1)[i%10];o.append(moved(CARS[k],x,1.9 if d>0 else 5.6,-4.9,0 if d>0 else 180,sc if k<5 else sc*.78))
    return join(*o)
def UNDER(t):
    u=S(t,4.6,8.4);v=V3((mix(-30,0,u),mix(-250,-372,u),mix(176,70,u)),(mix(-30,0,u),0,mix(172,70,u)),1080,mix(1000,1290,u));f=v.draw(join(MS,CUT0 if t<6.9 else cutm(172*S(t,6.9,8.8),(0,0,0))),WIN,t,sb=(0,60,260),rock=3.);c=ctx(f);flakes(c,t,120,420,-140,.7,y1=900);label2(c,'BUT UNDER THIS|MOUNTAIN...',124,W/2,260,t,4.75,6.95,WH);label2(c,'SOMETHING|HUGE',190,W/2,290,t,7.1,9.1,YE);lay(c,'Not to scale',38,W-160,H-150,t,4.7,9.1,0,.8);return f,c
# ---------- real land around the pass
zj=np.load(M+'kh11.npz')['z'].astype(np.float32);_m=QM['kh11'];_X0,_Y1=900,760;zj=zj[:_Y1,_X0:];zj=cv2.GaussianBlur(cv2.medianBlur(zj,3),(0,0),1.3)
def pz(lo,la):N=256*2**11;return (lo+180)/360*N-_m['x0']-_X0,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-_m['y0']
def texz():
    k=2;q=[a for a in json.load(open(M+'meta.json')) if a['n']=='k11'][0];i=cv2.imread(M+'k11.png')[:_Y1,_X0:].astype(np.float32);i=255*(i/255)**.62;l=i.mean(2,keepdims=True);f=cv2.resize((l+(i-l)*1.25).clip(0,255),(zj.shape[1]*k,zj.shape[0]*k),interpolation=cv2.INTER_CUBIC);Z=cv2.resize(zj,(f.shape[1],f.shape[0]));gy,gx=np.gradient(Z*.021/k);st=np.sqrt(gx**2+gy**2);w=(S_(Z,2700,3500)*(1-.75*S_(st,.55,1.1)))[...,None];f=f*(1-w)+np.float32((246,238,230))*w;sh=np.clip((1-gx*1.1-gy*1.2)/np.sqrt(1+(gx*1.5)**2+(gy*1.5)**2),.46,1.35)[...,None];return (f*(.42+.60*sh)).clip(0,255).astype(np.uint8)
LZ=P3(zj,texz(),.021,haze=(224,206,188),sky=((176,118,62),(240,226,210)));RZ=[pz(*p) for p in RT if 75.0<p[0]<75.69]
def PASS(t):
    x,y=pz(*ZJ);a=mix(-148,-118,S(t,9.2,13.2));d=mix(190,150,S(t,9.2,13.2));cx,cy=x+d*math.cos(math.radians(a)),max(3,y+d*math.sin(math.radians(a)));v=LZ.view(cx,cy,LZ.H(x,y)*LZ.zs+mix(110,84,S(t,9.2,13.2)),x+10,y+14,1150,860);f=v.draw(hz=(900,2600));c=ctx(f)
    for q in v.line(RZ,30,slack=1.25):gline(c,[p[:2] for p in q],(255,214,60),13,1.)
    p=v(x,y,30);tag3d(c,lambda *_:p,'ZOJILA PASS',(0,0,0),t,9.4,13.15,YE,80,230) if p else None;k=int(round(mix(9000,11578,S(t,11.0,12.4))));k=11578 if t>12.35 else k;hl(c,'ZOJILA',230,t,9.5,10.9,YE,y=280);hl(c,f'{k:,} FT',190,t,11.0,13.15,CYN,y=280);return f,c
def MAPK(t):
    cam=zc(t,(13.2,75.5,34.25,520,26,0),(14.4,76.1,34.2,300,22,0),(16.6,76.2,34.2,285,24,0));f=paint(cam,[BA,HE],al=[1,1],fog=.35);c=ctx(f);q=[cam(*p)[:2] for p in RT];i=next(i for i,p in enumerate(RT) if p[0]>75.47);u=S(t,13.6,15.4);gline(c,part(q,u),(255,214,60),15,1.);x,y=part(q,u)[-1];c.new_path();c.arc(x,y,20,0,7);rgb(c,WH,1);c.fill()
    tg(c,cam,'Srinagar',RT[0],t,13.35,16.7,YE,64,150,20);tg(c,cam,'Leh',RT[-1],t,15.0,16.7,CYN,64,150,-40);tg(c,cam,'ZOJILA',ZJ,t,13.3,16.7,RE,70,300,40);label2(c,'THE WAY FROM KASHMIR|TO LADAKH',96,W/2,250,t,13.5,16.6,WH);return f,c
# ---------- clearing the road
def walls():
    X=np.linspace(-170,230,120);o=[]
    for s in(-1,1):
        Y=np.linspace(0,1,14);XX,YY=np.meshgrid(X,Y);yy=s*(5.6+np.where(YY<.25,YY*2.4,.6+(YY-.25)*48));Z=np.where(YY<.25,YY/.25*6.4,6.4+1.1*np.sin(XX*.2+YY*6)+ (YY-.25)*(5 if s>0 else -14))+.25*np.sin(XX*.9);o.append(surf3(XX,yy,Z,SNO,7))
    m=Mesh();strip(m,-170,230,0,11,.0,70);return join(m.arr(),*o)
WA=walls()
def plough():
    m=Mesh();Y_=(250,186,30);m.box(-1,0,1.0,5.4,2.6,.5,(50,50,56));m.box(-2.4,0,1.5,2.8,2.5,1.3,Y_);m.box(.5,0,1.5,2.0,2.4,2.3,Y_);m.box(1.1,0,2.5,.95,2.2,1.0,(26,34,44));m.box(.5,0,3.85,.4,.4,.35,(255,120,30),mat=3)
    for x in(-2.5,1.2):
        for y in(-1.35,1.35):a=np.arange(14)*.4488;m.loft([np.stack([x+.85*np.cos(a),np.full(14,y-.25),.85+.85*np.sin(a)],1),np.stack([x+.85*np.cos(a),np.full(14,y+.25),.85+.85*np.sin(a)],1)],(26,26,30),capa=True,capb=True)
    a=np.linspace(-1.1,1.1,10);m.loft([[(3.1+.75*(1-math.cos(q))+ (0 if y<0 else .9),y,1.15+1.2*math.sin(q)) for q in a] for y in(-2.3,2.3)],(230,80,36),close=False);return m.arr()
PLO=plough()
def CLEAR(t):
    u=t-16.65;x=-16+u*6.5;v=V3((x+19-u*1.2,-3.6+u*.3,8.6),(x-4,.9,1.2),1150,1120);X,Y=np.meshgrid(np.linspace(x+3.3,90,44),np.linspace(-5.7,5.7,12));S0=surf3(X,Y,1.5+.3*np.sin(X*.8+Y)+.2*np.sin(Y*2+X*.3)-.4*np.exp(-((X-x-3.3)/2)**2),SNO,7);f=v.draw(join(HILL,WA,S0,moved(PLO,x,0,0)),WIN,t,sb=(x,0,45));c=ctx(f);g=np.random.default_rng(3);P=[]
    for i in range(70):a=g.random(3);q=(t*1.7+a[0])%1;P.append((x+4.2+q*(1+a[1]*3),1.4+q*(5+4*a[1]),1.3+q*6.5*(1-q*.75)+a[2],.5+1.0*q,.75*(1-q)))
    puffs(c,v,P,(246,249,255),t);flakes(c,t,70,300,-90,.7);label2(c,'WHY NOT JUST|CLEAR THE SNOW?',116,W/2,255,t,16.85,18.55,WH);hl(c,'THEY DO!',220,t,18.7,19.65,GR,y=290);return f,c
# ---------- avalanche
def AVAL(t):
    go=max(0,t-22.7);v=V3((-62+(t-19.7)*3.2,-58,24+(t-19.7)*1.2),(8,26,mix(13,26,S(t,19.8,22.0))),1080,1040);A=[HILL,RD_];P=[]
    for i,(x,k) in enumerate(((-26,0),(-8,1),(12,3))):A.append(moved(CARS[k],x+t*1.1-22,-2.4 if i%2 else 2.4,.05,0 if i%2==0 else 180)) if go<1.9 else None
    fr=120-118*min(1,(go/2.25)**1.5)                          # front of the sliding snow, y from the top
    X,Y=np.meshgrid(np.linspace(-46,60,60),np.linspace(0,1,26))
    if go<=0:
        yy=62+Y*80;xx=X;zz=np.interp(yy.ravel(),[0,6.5,210],[0,0,1]).reshape(yy.shape)
    from scipy.ndimage import map_coordinates as mc
    hz=lambda x,y:mc(HZ,[(y+90)/300*(HZ.shape[0]-1),(x+170)/400*(HZ.shape[1]-1)],order=1,mode='nearest')
    yf=70 if go<=0 else max(-16,70-(go/2.1)**1.7*78);yb=142 if go<=0 else max(8,142-(go/2.4)**1.7*110);yy=yf+Y*(yb-yf);w=np.sin(np.clip(Y,0,1)*math.pi)**.5*np.sin(np.clip((X+46)/106,0,1)*math.pi)**.4;zz=hz(X,yy)+(2.6+1.2*np.sin(X*.5+t*3)*np.sin(yy*.4))*w*(1+.7*clip(go))+.05;A.append(surf3(X,yy,zz,SNO,7))
    f=v.draw(join(*[a for a in A if a is not None]),WIN,t,sb=(8,20,110));c=ctx(f)
    if go>0:
        g=np.random.default_rng(5)
        for i in range(120):a=g.random(4);x=-46+106*a[0];y=yf+(yb-yf)*a[1]*.8-6*a[2];P.append((x,y,float(hz(np.array([x]),np.array([y]))[0])+2+7*a[2]*clip(go)+2*math.sin(t*5+i),(4+9*a[3])*clip(go*1.6),.55))
        if go>1.7:[P.append((-46+106*g.random(),-20+34*g.random(),2+15*g.random(),8+12*g.random(),.6*S(go,1.7,2.4))) for _ in range(60)]
        puffs(c,v,P,(244,248,255),t)
    if 21.0<t<22.7:k=.6+.4*math.sin(t*12);P_=[v(x,70,float(hz(np.array([float(x)]),np.array([70.]))[0])+3.2) for x in range(-44,59,4)];gline(c,[p[:2] for p in P_ if p],RE,12,k)
    flakes(c,t,70,300,-90,.7);label2(c,'THE DANGER IS|NOT ON THE ROAD',112,W/2,250,t,19.85,21.35,WH);label2(c,"IT'S ABOVE!",190,W/2,280,t,21.5,22.65,RE);hl(c,'AVALANCHE!',176,t,23.1,26.1,RE,y=280);return f,c
def IDEA(t):
    u=S(t,26.1,31.8);L=172*S(t,30.0,31.3);v=V3((0,-380+u*14,70),(0,0,70),1080,1290);f=v.draw(join(MS,cutm(L,(0,0,0)) if L>1 else CUT0),WIN,t,sb=(0,60,260),rock=3.);c=ctx(f);flakes(c,t,160,520,-240,.8,y1=900);q=S(t,26.5,27.9)
    if t<30:                                               # the old road over the top
        P_=[v(x,-2,float(prof(x))+2.5) for x in np.linspace(-174,174,90)];P_=[p[:2] for p in P_ if p];gline(c,part(P_,q),RE,12,1-S(t,29.6,30.0))
    label2(c,'ENGINEERS|ASKED...',140,W/2,265,t,26.35,27.85,WH);label2(c,'WHY FIGHT|THE SNOW?',150,W/2,270,t,28.05,29.7,ICE);label2(c,'GO THROUGH|THE MOUNTAIN!',140,W/2,265,t,29.95,31.8,YE);lay(c,'Not to scale',38,W-160,H-150,t,26.2,31.8,0,.8);return f,c
def DIG(t):
    a=S(t,34.0,36.2)*.72+.28*S(t,36.6,37.9);L=172*a if t>33.9 else 172;z=S(t,36.2,37.8);v=V3((0,mix(-372,-190,z),mix(70,26,z)),(0,0,mix(70,24,z)),1080,mix(1290,1330,z));f=v.draw(join(MS,cutm(min(L,172),(0,0,0))),WIN,t,sb=(0,60,260),rock=3.);c=ctx(f);flakes(c,t,110,420,-160,.7,y1=860)
    if t<33.9:
        p,q=v(-168,0,-9),v(168,0,-9);k=S(t,32.0,32.9);m_=((p[0]+q[0])/2,(p[1]+q[1])/2);A=(mix(m_[0],p[0],k),p[1]+40);B_=(mix(m_[0],q[0],k),q[1]+40);gline(c,[A,B_],YE,11);[path(c,[(x,A[1]-30),(x,A[1]+30)]) or (c.set_line_width(10),rgb(c,YE,1),c.stroke()) for x in(A[0],B_[0])]
    elif a<.995:
        for s in(-1,1):
            p=v(s*(172-L),0,.4);r=40+8*math.sin(t*14);g=C.RadialGradient(p[0],p[1],2,p[0],p[1],r*2);g.add_color_stop_rgba(0,1,.9,.5,1);g.add_color_stop_rgba(1,1,.5,.1,0);c.set_source(g);c.new_path();c.arc(p[0],p[1],r*2,0,7);c.fill()
    k=S(t,37.75,37.95)*(1-S(t,38.0,38.7))
    if k>0:p=v(0,0,.4);g=C.RadialGradient(p[0],p[1],2,p[0],p[1],760);g.add_color_stop_rgba(0,1,1,.9,k);g.add_color_stop_rgba(1,1,.8,.3,0);c.set_source(g);c.paint()
    hl(c,'13 KM LONG',180,t,32.0,33.75,YE,y=270);label2(c,'DUG FROM|BOTH SIDES',150,W/2,265,t,34.0,35.55,CYN);hl(c,'JUNE 2026',170,t,35.75,37.3,WH,y=270);label2(c,'THEY MET IN|THE MIDDLE!',140,W/2,265,t,37.45,38.75,GR);lay(c,'Not to scale',38,W-160,H-150,t,32,38.7,0,.8);return f,c
# ---------- inside
def inside():
    m=Mesh();a=np.linspace(-.30,math.pi+.30,24);R0=5.4;xs=np.linspace(-20,420,56);m.loft([[(x,R0*math.cos(q),R0*math.sin(q)+1.0) for q in a] for x in xs],(156,152,146),8,close=False,us=2,vs=5);strip(m,-20,420,0,8.4,0,90)
    for s in(-1,1):m.box(200,s*4.75,0,440,.9,.35,(190,186,176));m.box(200,s*5.15,2.0,440,.1,.4,(250,200,60))
    for x in range(-14,420,10):[m.box(x,s*2.2,5.55,3.4,.4,.15,(255,242,206),mat=3) for s in(-1,1)]
    for x in range(20,420,60):m.cyl(x,0,0,0,0,(0,0,0),n=3) if 0 else None;m.tube([(x-2,0,5.2),(x+2,0,5.2)],.55,(90,96,104),n=12)
    return m.arr()
INS=inside();TUNL=dict(DAY,sun=(0,-.2,.98),sunc=(.50,.44,.34),amb=(.52,.48,.42),top=(.10,.09,.08),hor=(.36,.31,.24),fog=.010)
def lane2(t,x0=0,x1=300,n=9,sp=13):
    o=[];L=x1-x0
    for i in range(n*2):d=1 if i%2 else -1;k=(0,1,3,5,2,7,4,6,0)[i//2%9];o.append(moved(CARS[k],((i//2)*L/n+(13 if d<0 else 0)+d*sp*t)%L+x0,2.0*(1 if d>0 else -1),.02,0 if d>0 else 180))
    return join(*o)
def AIR(t):
    u=t-38.75;v=V3((20+u*9,0,2.5),(70+u*9,0,2.6),950,1050);f=v.draw(join(INS,lane2(t,sp=11)),mixL(TUNL,dict(TUNL,fog=.030,hor=(.42,.38,.32)),S(t,39.5,41.5)),t,sb=(60+u*9,0,70));c=ctx(f)
    g=np.random.default_rng(4);P=[(30+u*9+g.random()*90,(g.random()-.5)*7,.5+3.5*g.random(),1.5+2.4*g.random(),.34*S(t,39.2,41.2)) for _ in range(46)];puffs(c,v,P,(132,126,118),t)
    label2(c,'SUCH A LONG|TUNNEL...',140,W/2,265,t,38.95,40.45,WH);label2(c,'WHERE IS THE|FRESH AIR?',140,W/2,265,t,40.55,42.15,CYN);return f,c
def SHAFT(t):
    k=[S(t,43.0+.55*i,43.9+.55*i) for i in range(3)];v=V3((0,-368,70),(0,0,70),1080,1290);f=v.draw(join(MS,cutm(172.,k),cars(t)),WIN,t,sb=(0,60,260),rock=3.);c=ctx(f);flakes(c,t,90,380,-130,.7,y1=800)
    for (sx,_),q in zip(SH_,k):
        if q>.97:
            z1=float(prof(sx))
            for j in range(5):a=((t*.55+j/5)%1);p=v(sx,1,mix(z1,2,a));s_=math.sin(a*math.pi);c.save();c.translate(p[0],p[1]);path(c,[(-13,-10),(0,10),(13,-10)]);c.set_line_width(8);rgb(c,WH,s_);c.stroke();c.restore()
    label2(c,'3 DEEP|AIR SHAFTS',150,W/2,265,t,42.95,45.4,CYN);lay(c,'Not to scale',38,W-160,H-150,t,42.3,45.4,0,.8);return f,c
def qutub():
    m=Mesh();SEC=[(0,29,7.2,5.6,(196,98,66)),(29,44,5.4,4.5,(206,112,76)),(44,56.5,4.3,3.5,(194,96,64)),(56.5,64.8,3.3,2.7,(238,226,208)),(64.8,72.0,2.5,1.5,(206,124,88))]
    for z0,z1,r0,r1,col in SEC:
        n=36;a=np.arange(n)*2*math.pi/n;fl=1+.07*np.abs(np.sin(a*9));m.loft([np.stack([r*fl*np.cos(a),r*fl*np.sin(a),np.full(n,z)],1) for r,z in((r0,z0),(r1,z1))],col)
        for h in(.33,.66):q=mix(r0,r1,h);m.cyl(0,0,z0+(z1-z0)*h,q*1.06,.9,tuple(int(k*.82) for k in col),n=24)
        m.cyl(0,0,z1-1.0,r1*1.25,1.4,tuple(int(k*.9) for k in col),n=24)
    m.cyl(0,0,72,1.3,.6,(206,124,88),n=12);return m.arr()
QU=qutub();QU[0]=QU[0]*np.float32((1.8,1.8,1))
def rockw():
    m=Mesh();xs=np.linspace(-420,420,43);zs=[0,-60,-130,-205,-290,-380,-474,-560,-700];CO=[(168,148,130),(148,128,114),(134,114,104),(120,102,96),(110,94,92),(100,88,88),(92,82,84),(84,76,80)];w=lambda x,z:z+(0 if z==0 else 5*math.sin(x*.02+z)+2*math.sin(x*.07+z*2))
    for a,b in zip(xs,xs[1:]):
        for j in range(8):m.quad((a,20,w(a,zs[j+1])),(b,20,w(b,zs[j+1])),(b,20,w(b,zs[j])),(a,20,w(a,zs[j])),CO[j],5)
    X,Y=np.meshgrid(np.linspace(-900,900,60),np.linspace(20,700,30));Z=np.clip((Y-60)/300,0,1)*(120+70*np.sin(X*.012)+30*np.sin(X*.031+Y*.02))+1.5*np.sin(X*.1);S3=surf3(X,Y,Z,lambda T:mixc(T,.70,.10))
    r=15.;a=np.linspace(0,math.pi,20);m.loft([[(-95+r*math.cos(q),19.6-0*math.sin(q)+ .0,z) for q in(0,math.pi)] for z in(0,-474)],(36,52,70),close=False)
    m.quad((-95-r,19.2,-474),(-95+r,19.2,-474),(-95+r,19.2,1),(-95-r,19.2,1),(150,222,255),3)
    for s in(-1,1):m.box(-95+s*(r+2.2),17,-474,4.4,5,476,(206,210,216),mat=8)
    m.box(0,17,-500,840,6,30,(56,58,64));m.quad((-420,13.8,-498),(420,13.8,-498),(420,13.8,-474),(-420,13.8,-474),(250,214,150),3);return join(m.arr(),S3)
RW=rockw()
def DEEP(t):
    u=S(t,46.6,48.5);n=6.54*S(t,48.6,50.5);v=V3((6,-900,mix(-60,-235,u)),(6,20,mix(-60,-235,u)),mix(2300,1830,u),mix(1000,1130,u));A=[RW]
    for i in range(7):
        k=clip((n-i)*1.0) if i<6 else clip((n-6)/.54)
        if k>0:
            q=moved(QU,70,2,-474+72.5*i,0,1.)
            if i==6:ve=q[0].copy();ve[:,:,2]=np.minimum(ve[:,:,2],0.5);q=[ve,*q[1:]]
            A.append(q if k>=1 or i==6 else moved(QU,70,2,-474+72.5*i+60*(1-k),0,1.))
    f=v.draw(join(*A),dict(WIN,fog=.00022),t,sb=(0,0,420),rock=2.);c=ctx(f);a=v(-95,17,0);b=v(-95,17,mix(0,-474,u));X=a[0]-70
    if u>.02:gline(c,[(X,a[1]),(X,b[1])],YE,11);[path(c,[(X-28,y),(X+28,y)]) or (c.set_line_width(10),rgb(c,YE,1),c.stroke()) for y in(a[1],b[1])]
    for j in range(7):q=(t*.35+j/7)%1;p=v(-95,18,-474*q);s_=math.sin(q*math.pi);c.save();c.translate(p[0],p[1]);path(c,[(-14,-11),(0,11),(14,-11)]);c.set_line_width(8);rgb(c,(20,60,90),s_);c.stroke();c.restore()
    hl(c,'THE DEEPEST ONE',112,t,45.65,46.65,WH,y=240);hl(c,f'{int(round(474*u))} M',230,t,46.75,48.6,YE,y=270);label2(c,'= 6+ QUTUB|MINARS!',150,W/2,260,t,48.85,51.45,HOT)
    lay(c,'Widths not to scale',38,W-230,H-150,t,48.8,51.45,0,.8)
    for i in range(6):
        if n>i+.8:p=v(70,0,-474+72.5*i+30);su,w_,h_=text(str(i+1),58,WH,XB)[:3];c.set_source_surface(su,p[0]+66,p[1]-h_/2);c.paint()
    return f,c
def worksite():
    m=Mesh()
    for s in(-1,1):
        for x in range(10,200,16):m.cyl(x,s*3.4,0,.05,3.2,(230,180,40),n=6);m.box(x,s*3.2,3.1,.3,.7,.5,(255,250,226),mat=3)
    for i in range(9):x,y=24+i*9,(-2.2,1.9,-1.0)[i%3];m.cyl(x,y,0,.17,.85,(40,60,110),n=8);m.cyl(x,y,.85,.24,.62,(255,140,30),n=8);m.ball(x,y,1.68,.15,.15,.18,(206,150,116),n=8,m=6);m.ball(x,y,1.80,.19,.19,.12,(250,214,40),n=8,m=5)
    for x in range(20,120,20):m.box(x,3.0,.0,.2,2.2,.9,(240,90,40) if x%40 else (246,246,246))
    return m.arr()
WS_=worksite()
def WORK(t):
    u=t-51.45;v=V3((6+u*3.4,.8,2.4),(50+u*3.4,-.3,2.0),1000,1080);f=v.draw(join(INS,WS_,moved(CARS[7],44,2.3,0,180,1.1)),dict(TUNL,fog=.006,amb=(.72,.66,.56),sunc=(.62,.54,.42)),t,sb=(50,0,70));c=ctx(f);label2(c,'NOT OPEN YET:|WORK GOES ON',124,W/2,255,t,51.6,53.2,HOT);return f,c
def TIME(t):
    v=V3((0,-372,70),(0,0,70),1080,1290);f=v.draw(join(MS,CUT1,cars(t,2,0,1.)),WIN,t,sb=(0,60,260),rock=3.);c=ctx(f);flakes(c,t,90,380,-130,.7,y1=800);P_=[v(x,-2,float(prof(x))+2.5) for x in np.linspace(-174,174,120)];P_=[p[:2] for p in P_ if p];Q=[v(x,-.5,0)[:2] for x in np.linspace(-172,172,60)]
    gline(c,P_,RE,11,.95);a=S(t,54.0,62.0)*.55;k=S(t,55.9,57.3);gline(c,part(Q,k),GR,15,1.) if k>.01 else None
    for pts,u,col in((P_,max(.012,a),RE),(Q,max(.012,k),GR)):x,y=part(pts,u)[-1];c.new_path();c.arc(x,y,30,0,7);rgb(c,col,1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke()
    label2(c,'WHEN IT|OPENS...',150,W/2,265,t,53.35,54.6,WH);label2(c,'OVER THE PASS:|HOURS',130,W/2,260,t,54.75,56.0,RE);label2(c,'THROUGH IT:|ABOUT 15 MIN',140,W/2,260,t,56.15,58.1,GR);lay(c,'Not to scale',38,W-160,H-150,t,53.3,58.1,0,.8);return f,c
def END(t):
    u=S(t,58.1,62.2);v=V3((mix(-46,16,S(t,58,66)),mix(-230,-165,u),mix(150,22,u)),(mix(-46,16,S(t,58,66)),0,mix(150,22,u)),1000,mix(1050,1330,u));f=v.draw(join(MS,CUT1,cars(t,20,17)),mixL(STORM,dict(WIN,fog=.0012),u),t,sb=(0,30,170),rock=3.);c=ctx(f);flakes(c,t,int(mix(380,160,u)),760,-520,.9,y1=mix(H,760,u));label2(c,'ABOVE:|SNOWSTORM',150,W/2,265,t,58.35,59.75,ICE);label2(c,'BELOW: AN|EASY DRIVE',150,W/2,265,t,59.95,61.95,YE);label2(c,'WOULD YOU|TAKE IT?',170,W/2,275,t,62.2,99,YE);return f,c
CUT=[4.6,9.2,13.2,16.65,19.7,26.1,31.8,38.75,42.2,45.5,51.45,53.25,58.1]
SCN=[HOOK,UNDER,PASS,MAPK,CLEAR,AVAL,IDEA,DIG,AIR,SHAFT,DEEP,WORK,TIME,END]
