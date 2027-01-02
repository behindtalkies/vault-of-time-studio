import size;size.tall(58.2)
from zk import *
from people import *
import people
M=KIT+'data/s25maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))}
# ---------- the plains cut open from the south (left) to the Himalaya (right). x,y in km, heights in km x ZK
ZK=27.;LO0,LA0=83.55,24.2;XS,XF=70.,376.
_h=cv2.GaussianBlur(np.load(M+'gph7.npz')['z'].astype(np.float32),(0,0),1.7);_im=cv2.imread(KIT+'data/map_india.png')
def lola(x,y):return LO0-y/99.,LA0+x/110.6
def hkm(x,y):
    lo,la=lola(x,y);q=QM['gph7'];N=256*2**7;px=(lo+180)/360*N-q['x0'];py=(1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*N-q['y0'];return cv2.remap(_h,np.float32(px),np.float32(py),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)/1000
def bcol(x,y):
    lo,la=lola(x,y);m=lambda a:np.degrees(np.arcsinh(np.tan(np.radians(a))));px=(lo-30)*40;py=(m(66)-m(la))*40;return cv2.remap(_im,np.float32(px),np.float32(py),cv2.INTER_LINEAR)
_bx=np.linspace(-200,900,2201);_bz=np.interp(_bx,[0,XS,110,200,290,340,XF,400,640],[.2,0.,-.35,-1.2,-3.0,-4.7,-6.0,-6.6,-9.]);_bz=np.convolve(np.pad(_bz,30,'edge'),np.ones(61)/61,'valid')
def base(x,fl=1.):return np.interp(x,_bx,_bz)*np.where(np.asarray(x)>XS,fl,1)
STR=[(206,172,116),(150,112,80),(186,150,100),(122,112,104),(214,184,130),(140,104,76),(176,142,98),(118,108,100),(200,166,112)]
_BC={}
def block(pit=0.,g=1.,up=1.,fl=1.,y1=190.,py=70.):
    """pit 0..1 hole in front; g share of the basin that is filled; up = height of the Himalaya; fl = how far the ground has bent"""
    key=tuple(round(q,3) for q in(pit,g,up,fl))
    if key in _BC:return _BC[key]
    xs=np.concatenate([np.linspace(-120,60,14),np.linspace(70,XF-.6,92),np.linspace(XF,520,110),np.linspace(526,760,24)]);ys=np.concatenate([np.linspace(0,py,20),np.linspace(py+.5,y1,30)]);X,Y=np.meshgrid(xs,ys);h=hkm(X,Y);b=base(X,fl);plain=(X>=XS)&(X<XF);hh=np.where(X>=XF,np.maximum(h*up*(1+.22*np.clip((X-400)/80,0,1)),.02),np.where(X<XS,.02+np.maximum(h-.05,0)*np.clip((XS-X)/80,0,1),.06));fan=np.exp(-np.maximum(XF-X,0)/38.)*min(1,g*9)*(pit==0);e=np.where(Y<=py,1-pit,1.)*(g+(1-g)*fan);Z=np.where(plain,b+(hh-b)*e,hh)
    T_=np.stack([X,Y,Z*ZK],-1).astype(np.float32);a,b_,c_,d=T_[:-1,:-1],T_[:-1,1:],T_[1:,1:],T_[1:,:-1];T=np.concatenate([np.stack([a,b_,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);C0=T.mean(1);co=bcol(C0[:,0],C0[:,1]).reshape(-1,3)[:,::-1].astype(np.float32)/255;co=co**.72;l=co.mean(1,keepdims=True);co=(l+(co-l)*1.5).clip(0,1);z=C0[:,2]/ZK;inb=(C0[:,0]>=XS)&(C0[:,0]<XF);P_=inb&(z>-.25);co[P_]=co[P_]*.55+np.float32((.42,.62,.28))*.45
    sn=np.clip((z-3.7)/1.1,0,1)[:,None]*(C0[:,0:1]>XF);co=co*(1-sn)+np.float32((.96,.97,1.))*sn;lo_=(C0[:,0]>=XF)&(z<1.4);co[lo_]=co[lo_]*.6+np.float32((.24,.42,.20))*.4
    dp=inb&(z<-.25);bz=base(C0[:,0],fl);fr=np.clip(1-z/np.minimum(bz,-.01),0,1);ix=np.clip((fr*9+.15*np.sin(C0[:,0]*.05)).astype(int),0,8);flr=dp&(fr<.04);wl=dp&~flr;S_=np.float32(STR)/255;co[wl]=S_[ix[wl]]*.92;co[flr]=np.float32((.40,.36,.38));cl=(C0[:,0]>XF-3.2)&(C0[:,0]<XF)&(z<-.1);co[cl]=np.float32((.46,.40,.36));kp=~((C0[:,1]>py)&(C0[:,1]<py+.5)&inb&(pit>0));m=Mesh();m.add(T[kp],co[kp].astype(np.float32),0);BW=int(np.searchsorted(ys,py+.4))
    Z0=Z[0];B0=base(xs,fl)
    for i in range(len(xs)-1):
        xa,xb=xs[i],xs[i+1];za,zb=Z0[i],Z0[i+1];xm=(xa+xb)/2
        Q=lambda a,b,c_,d_,col:m.quad((xa,0,c_*ZK),(xb,0,d_*ZK),(xb,0,b*ZK),(xa,0,a*ZK),col,5)
        if XS<=xm<XF:
            A,B_=B0[i],B0[i+1];wv=lambda x,k:.035*math.sin(x*.045+k*2)*(0<k<9)
            if pit>0:
                za_,zb_=Z[BW,i],Z[BW,i+1]
                for k in range(9):
                    a1,b1=A*(1-(k+1)/9)+wv(xa,k+1)*A/-6,B_*(1-(k+1)/9)+wv(xb,k+1)*B_/-6;a0,b0=A*(1-k/9)+wv(xa,k)*A/-6,B_*(1-k/9)+wv(xb,k)*B_/-6;a1,b1=(za_,zb_) if k==8 else (a1,b1);m.quad((xa,py,a0*ZK),(xb,py,b0*ZK),(xb,py,b1*ZK),(xa,py,a1*ZK),tuple(int(q*.9) for q in STR[k]),5)
            for k in range(9):
                a1,b1=A*(1-(k+1)/9)+wv(xa,k+1)*A/-6,B_*(1-(k+1)/9)+wv(xb,k+1)*B_/-6;a0,b0=A*(1-k/9)+wv(xa,k)*A/-6,B_*(1-k/9)+wv(xb,k)*B_/-6;a1,b1=(max(za,a0),max(zb,b0)) if k==8 else (min(a1,za),min(b1,zb))
                if a1>a0+1e-4 or b1>b0+1e-4:Q(a1,b1,min(a0,a1),min(b0,b1),STR[k])
            za,zb=A,B_
        if xm<XF:
            for d0,d1,cc in((0,1.2,(104,92,98)),(1.2,2.6,(92,80,88)),(2.6,30,(80,70,78))):Q(za-d0,zb-d0,za-d1,zb-d1,cc)
        else:
            f=lambda x:.55*math.sin((x-376)*.060)+.25*math.sin((x-376)*.021+1);RK=[(132,112,96),(110,96,90),(146,126,106),(98,88,88),(124,108,100)]
            for k in range(60):
                t0,t1=7.5-k*.9,7.5-(k+1)*.9;a0,b0,a1,b1=min(za,t0+f(xa)),min(zb,t0+f(xb)),min(za,t1+f(xa)),min(zb,t1+f(xb))
                if a0>a1 or b0>b1:Q(a0,b0,a1,b1,RK[k%5])
    r=m.arr();len(_BC)>6 and _BC.clear();_BC[key]=r;return r
LV=dict(DAY,sun=(-.50,-.55,.62),sunc=(1.0,.94,.82),amb=(.52,.56,.64),top=(.20,.47,.82),hor=(.84,.90,.95),fog=.00022)
def minar():
    m=Mesh();h=1.96;r=[(0,.42),(.34,.33),(.55,.27),(.74,.21),(.88,.165),(.985,.12)];C_=[(196,104,66),(206,116,74),(190,98,62),(222,196,164),(206,120,80)]
    for i in range(5):m.cyl(0,0,r[i][0]*h,r[i][1],(r[i+1][0]-r[i][0])*h-.03,C_[i],n=10,r2=r[i+1][1]*1.05);m.cyl(0,0,r[i+1][0]*h-.045,r[i+1][1]*1.55,.045,(236,206,170),n=10)
    return m.arr()
MN=minar();N_=82;MX,MY=364.,9.
def stack(n,q=1.,drop=0.):
    z0=float(base(MX))*ZK;o=[]
    for i in range(int(n)):o.append(moved(MN,MX,MY,z0+i*1.96,i*31,1.0))
    return join(*o) if o else None
def HOOK(t):
    p=S(t,.25,1.75);T1,T2,T3=A_[0],A_[1],A_[2]                       # fall starts, ends, pulled back
    zt=0.;zb=float(base(MX))*ZK;u=S(t,T1,T2);w=S(t,T2+.05,T3);far_=((170,-330,150),(262,20,-30));d=S(t,T1-1.1,T1)
    nr=((MX-3,MY-12,mix(3,zb+9,u)),(MX+2.3,MY,mix(-1.5,zb+4,u)));o=(mix(.0,1.,S(t,0,T1))*14,);fa=((225+o[0],-300,235),(300,25,-38));fb=((310,-440,60),(338,20,-46));pos=[mix(mix(a,b,d),c_,w) for a,b,c_ in zip(fa[0],nr[0],fb[0])];at=[mix(mix(a,b,d),c_,w) for a,b,c_ in zip(fa[1],nr[1],fb[1])];v=V3(pos,at,mix(1420,1150,max(d,w)),mix(mix(1090,960,d),1120,w));st=stack(N_) if t>T1-1.4 else None
    f=v.draw(join(block(pit=p),st),LV,t,sb=(0,0,1400),rock=2.);c=ctx(f);k_=S(t,1.3,1.9)*(1-S(t,2.9,3.4))
    if k_>0:
        zb_=lambda x:float(base(x))*ZK;P_=[v(x,0,zb_(x)) for x in np.linspace(78,375,40)]+[v(375,0,0),v(375,70,0)]+[v(x,70,0) for x in np.linspace(375,78,20)];P_=[q[:2] for q in P_ if q];path(c,P_);c.close_path();c.set_line_width(9);rgb(c,YE,k_*(.65+.35*math.sin(t*9)));c.stroke()
    L2(c,'UNDER UP AND|BIHAR...',t,.05,1.75,WH);L2(c,'A GIANT|HOLE!',t,1.85,T1+.05,YE)
    if T1<t<T2+.3:k=1+int(81*u);hl(c,f'{k}' if k<81 else '80+',250,t,T1+.1,T2+.3,YE,y=250);lay(c,'QUTUB MINARS',86,W*.60,410,t,T1+.15,T2+.3,0,1)
    L2(c,'80+ QUTUB|MINARS DEEP!',t,T2+.4,CUT[0],YE);note(c,t,.3,CUT[0]);return f,c
def UPB(c,cam,t,k):
    for s_,col in(('UTTAR PRADESH',YE),('BIHAR',CYN)):k>0 and area(c,cam,B[s_],col,.22*k,6,.95*k)
def FLAT(t):
    a,b=CUT[0],CUT[1];m=A_[3]
    if t<m:cam=zc(t,(a,80.5,24.2,62,10,0),(m,82.2,26.2,118,30,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,4,.5);UPB(c,cam,t,S(t,a+.1,a+.8));L2(c,'LOOKS FLAT|FROM ABOVE',t,a+.15,m-.05,WH);tgm(c,cam,'UTTAR PRADESH',(80.4,27.0),t,a+.5,m,YE,52,110);tgm(c,cam,'BIHAR',(85.6,25.8),t,a+.7,m,CYN,52,110);return f,c
    u=S(t,m,b);v=V3((mix(300,330,u),mix(-450,-420,u),mix(70,40,u)),(mix(335,345,u),20,-40),1150,1120);f=v.draw(block(pit=1.),LV,t,sb=(0,0,1400),rock=2.);c=ctx(f);meas(c,v,(350,-1,0),(350,-1,float(base(364))*ZK),S(t,m+.3,m+1.5),RE,16);L2(c,'NEAR THE|HIMALAYA:',t,m+.05,A_[4],WH);hl(c,'ABOUT 6 KM',185,t,A_[4]+.05,b,RE,y=290);note(c,t,m,b);return f,c
def grains(c,v,t,a,n=150,seed=3):                              # loose pieces falling into the hole
    g=np.random.default_rng(seed)
    for i in range(n):
        q=g.random(5);w=(t*.45+q[0])%1;x=mix(385,385-240*q[1],w**.8);z=(mix(1.2,float(base(min(x,370)))*.9,w**1.6)+.8*math.sin(w*3.1)*q[2])*ZK;p=v(x,-2+40*q[3],z)
        if p:r=(2.2+3.5*q[4])*v.f/p[2]*.55;c.new_path();c.arc(p[0],p[1],max(2,r),0,7);rgb(c,STR[i%9],a);c.fill()
def FILL(t):
    a,b=CUT[1],CUT[2];g=S(t,a+1.0,a+3.4);u=S(t,a,b);v=V3((mix(320,330,u),mix(-440,-370,u),mix(50,34,u)),(mix(340,345,u),20,-48),1150,1120);f=v.draw(block(g=max(.001,g)),LV,t,sb=(0,0,1400),rock=2.);c=ctx(f);grains(c,v,t,S(t,a+.6,a+1.2)*(1-S(t,a+3.6,a+4.1)));L2(c,'WHAT FILLS|THE HOLE?',t,a+.05,A_[5],WH);L2(c,'SAND, MUD,|STONES',t,A_[5]+.05,A_[6],YE);L2(c,'MOSTLY FROM|THE HIMALAYA!',t,A_[6]+.05,b,CYN)
    k=S(t,A_[6]+.1,A_[6]+.8)
    if k>0:p,q=v(440,0,3.2*ZK),v(330,0,-1.4*ZK);arr2(c,p[:2],(mix(p[0],q[0],k),mix(p[1],q[1],k)),24,CYN,.95)
    note(c,t,a,b);return f,c
def PUSH(t):
    a,b=CUT[2],CUT[3];up=S(t,a+1.6,A_[7]+.6);fl=S(t,A_[7]-.1,b-.5);v=V3((mix(345,335,S(t,a,b)),-470,60),(mix(365,352,S(t,a,b)),20,-35),1150,1120);f=v.draw(block(g=.001,up=mix(.06,1,up),fl=mix(.03,1,fl)),LV,t,sb=(0,0,1400),rock=2.);c=ctx(f);o=18*math.sin(t*5)
    k=S(t,a+.3,a+.8)*(1-S(t,b-.4,b));p,q=v(150,0,-8.6*ZK),v(250,0,-8.6*ZK);k>0 and (arr2(c,(p[0]+o,p[1]),(q[0]+o,q[1]),34,YE,k),lay(c,'INDIA',74,(p[0]+q[0])/2,p[1]-74,t,a+.3,b,0,1));p,q=v(545,0,-8.6*ZK),v(465,0,-8.6*ZK);k>0 and p[0]>0 and (arr2(c,(p[0]-o,p[1]),(q[0]-o,q[1]),34,CYN,k),lay(c,'ASIA',74,(p[0]+q[0])/2,p[1]-74,t,a+.3,b,0,1))
    L2(c,'CRORES OF|YEARS AGO',t,a+.05,a+1.5,WH);L2(c,'THE HIMALAYA|RISES',t,a+1.6,A_[7]-.05,CYN);L2(c,'ITS WEIGHT BENDS|THE GROUND!',t,A_[7],b,YE);note(c,t,a,b);return f,c
def rivl(c,v,t,g,al=1.):                                     # rivers off the mountains, lying on the fill
    if al<=0:return
    for j,y in enumerate((8,40,78,120)):
        P_=[]
        for x in np.linspace(470-j*6,120,90):
            yy=y+10*math.sin(x*.035+j)+max(0,(330-x))*.10;fa_=math.exp(-max(XF-x,0)/38.)*min(1,g*9);zz=float(hkm(np.float32([[x]]),np.float32([[yy]]))[0,0])*(1+.22*clip((x-400)/80)) if x>XF else float(base(x))*(1-g-(1-g)*fa_)+.06;p=v(x,yy,(zz+.10)*ZK);P_.append(p[:2])
        gline(c,P_,(40,150,255),11-j*1.6,al);dashline(c,P_,5-j*.7,(214,240,255),.9*al,30,50,-t*190)
def LAYERS(t):
    a,b=CUT[3],CUT[4];g=.02+.97*R(t,a+1.0,b-.6);gg=g;u=S(t,a,b);v=V3((mix(325,350,u),mix(-460,-390,u),mix(85,72,u)),(mix(345,348,u),20,-42),1150,1120);f=v.draw(block(g=gg),LV,t,sb=(0,0,1400),rock=2.);c=ctx(f);rivl(c,v,t,g,S(t,a+.1,a+.7));grains(c,v,t,.85*S(t,a+1,a+1.5)*(1-S(t,b-1.2,b-.5)),90,5);L2(c,'THEN CAME|THE RIVERS',t,a+.05,A_[8]-.05,CYN);L2(c,'THEY CUT|MOUNTAINS...',t,A_[8],A_[9]-.05,WH);L2(c,'...AND FILLED|THE HOLE',t,A_[9],A_[10]-.05,YE);L2(c,'LAYER ON|LAYER!',t,A_[10],b,YE,170);note(c,t,a,b);return f,c
def SOUTH(t):
    a,b=CUT[4],CUT[5];u=S(t,a,a+3.2);w=S(t,a+3.2,b);v=V3((mix(350,118,u),mix(mix(-390,-300,u),-200,w),mix(66,22,u)),(mix(348,126,u),20,mix(mix(-42,-22,u),-10,w)),1150,1120);f=v.draw(block(),LV,t,sb=(0,0,1400),rock=2.);c=ctx(f);L2(c,'GO SOUTH:|IT GETS SHALLOW',t,a+.05,A_[11]-.05,WH);L2(c,'ROCK AT A FEW|HUNDRED METRES',t,A_[11],b,HOT);x=118;meas(c,v,(x,-1,.1*ZK),(x,-1,float(base(x))*ZK),S(t,A_[11]+.1,A_[11]+.8),RE,15);p=v(150,0,-3.3*ZK);lay(c,'OLD ROCK',80,p[0],p[1],t,a+2.8,b,0,.95);arr2(c,(W*.62,1560),(W*.38,1560),22,WH,S(t,a+.3,a+.7)*(1-S(t,a+2.6,a+3.0)));t<a+3 and lay(c,'SOUTH',56,W*.5,1500,t,a+.3,a+3,0,1);note(c,t,a,b);return f,c
def city(seed,n=46,s=1.):
    m=Mesh();g=np.random.default_rng(seed);C_=[(226,214,192),(212,196,170),(196,176,150),(232,228,220),(188,164,140),(206,140,110)]
    for i in range(n):x,y=g.normal()*9*s,g.random()*22;h=(2.2+5*g.random()**2)*s;m.box(x,y,0,2.6*s,2.6*s,h,C_[i%6],mat=0)
    return m.arr()
CT=[moved(city(3),286,2,.11*ZK),moved(city(5,38),172,3,.07*ZK)]
def CITY(t):
    a,b=CUT[5],CUT[6];u=S(t,a,b);v=V3((mix(205,232,u),mix(-215,-235,u),mix(40,34,u)),(mix(222,232,u),20,-14),1150,1060);f=v.draw(join(block(),*CT),LV,t,sb=(0,0,900),rock=2.);c=ctx(f);L2(c,'ON THIS FILLED|HOLE TODAY:',t,a+.05,A_[12]-.05,WH);L2(c,'LUCKNOW, PATNA|AND MANY MORE',t,A_[12],b,YE);tgv(c,v,'LUCKNOW',(286,8,.3*ZK),t,A_[12],b,YE,60,210);tgv(c,v,'PATNA',(172,8,.3*ZK),t,A_[12]+.35,b,CYN,60,110);note(c,t,a,b);return f,c
# ---------- your field: soil close up, mountain behind
def fieldw(gold=.0):
    X,Y=np.meshgrid(np.linspace(-16,16,60),np.linspace(0,60,40));Z=.05*np.sin(X*2.1)+.03*np.sin(Y*1.7);g=np.random.default_rng(3)
    A=[sheet_(X,Y,Z,lambda T:np.tile(np.float32((.46,.34,.22)),(len(T),1)))];m=Mesh();xs=np.linspace(-16,16,80);zt=.05*np.sin(xs*2.1)
    for i in range(79):
        for d0,d1,cc in((0,.5,(120,84,54)),(.5,1.2,(146,106,70)),(1.2,2.1,(190,156,108)),(2.1,2.7,(140,128,116)),(2.7,3.9,(160,118,80)),(3.9,12,(128,94,66))):
            w=lambda x,d:d+(.10*math.sin(x*.9+d*3) if d else 0);m.quad((xs[i],0,zt[i]-w(xs[i],d1)),(xs[i+1],0,zt[i+1]-w(xs[i+1],d1)),(xs[i+1],0,zt[i+1]-w(xs[i+1],d0)),(xs[i],0,zt[i]-w(xs[i],d0)),cc,5)
    for i in range(170):r=.05+.13*g.random()**2;m.ball(g.uniform(-9,9),-.02,-2.4+.26*g.normal()*.8,r*1.3,r*.5,r,[(150,140,130),(176,160,140),(120,112,108)][i%3],n=8,m=5)
    A+=[m.arr(),rice(-15,15,.4,26,.36,.42,.72,4,.10),rice(-22,22,26,58,1.0,1.1,.9,6,.10)];n=Mesh();xs=np.linspace(-190,190,200);r1=np.random.default_rng(8).normal(size=200);hh=30+7*np.convolve(r1,np.ones(7)/2.6,'same')+6*np.abs(r1);hh=hh.clip(14,56)
    for i in range(199):
        for lo,hi,cc in((0,.45,(96,120,150)),(.45,.66,(140,156,180)),(.66,1,(240,245,252))):n.quad((xs[i],250,hh[i]*lo),(xs[i+1],250,hh[i+1]*lo),(xs[i+1],250,hh[i+1]*hi),(xs[i],250,hh[i]*hi),cc,0)
    return join(*A,n.arr())
FW=None
def FIELD(t):
    global FW
    if FW is None:FW=fieldw()
    a,b=CUT[6],CUT[7];u=S(t,a,b);v=V3((mix(1.5,.3,u),mix(-10.5,-8.2,u),mix(2.2,1.5,u)),(.4,3,mix(.3,.0,u)),1150,1060);m=Mesh();pman(m,1.9,1.2,0,(60,120,200),ph=.2,face=200,arm=.5+.2*math.sin(t*2));f=v.draw(join(FW,m.arr()),dict(LV,fog=.0016),t,sb=(0,4,22),rock=2.);c=ctx(f);L2(c,'THE SOIL OF|YOUR FIELD...',t,a+.05,A_[13]-.05,WH);L2(c,'WAS ONCE|HIMALAYAN ROCK!',t,A_[13],b,YE)
    k=S(t,A_[13],A_[13]+1.3)
    if k>0:P_=[(W*.28+ (W*.36-W*.28)*q*1.,mix(820,1390,q)-240*math.sin(math.pi*q)*.6) for q in np.linspace(0,k,24)];dashline(c,P_,12,YE,.95,30,20,-t*120);x,y=P_[-1];c.new_path();c.arc(x,y,20,0,7);rgb(c,(150,140,130),1);c.fill_preserve();c.set_line_width(5);rgb(c,YE,1);c.stroke()
    lay(c,'PART OF IT, NOT ALL',40,W/2,H-150,t,A_[13],b,0,.85);return f,c
RV=json.load(open(KIT+'data/s10rivers.json'))
def END(t):
    a=CUT[7];cam=zc(t,(a,82.6,25.6,128,26,0),(DUR,82.9,25.4,116,16,0));f=paint(cam,[BA],fog=.3);c=ctx(f);UPB(c,cam,t,1)
    for i,P0 in enumerate(RVL):
        P_=[cam(*p)[:2] for p in P0];gline(c,P_,(40,150,255),13 if i==0 else 7,.95);dashline(c,P_,5 if i==0 else 3,(220,242,255),.9,26,46,-t*150)
    L2(c,'RIVERS STILL|BRING NEW SOIL',t,a+.05,A_[14]-.05,CYN);L2(c,'WHICH IS YOUR|DISTRICT?',t,A_[14],99,YE);g=np.random.default_rng(4)
    for i,(s_,p) in enumerate((('LUCKNOW',(80.95,26.85)),('PATNA',(85.14,25.6)),('VARANASI',(83.0,25.32)),('GORAKHPUR',(83.37,26.76)))):tgm(c,cam,s_,p,t,A_[14]+.15+.13*i,99,(YE,CYN)[i%2],46,(90,170,-150,200)[i])
    return f,c
YL=YE
def _rv():
    o=[]
    for k,v in (RV.items() if isinstance(RV,dict) else enumerate(RV)):
        q=v if isinstance(v[0],(list,tuple)) and not isinstance(v[0][0],(list,tuple)) else v[0];o.append([tuple(p[:2]) for p in q if 76.5<p[0]<89])
    return sorted([q for q in o if len(q)>8],key=len,reverse=True)[:5]
RVL=_rv()
RE=(255,70,60)
# times from the recorded voice
CUT=[8.45,15.5,21.45,29.68,36.52,43.1,47.45,52.1]
A_=[4.0,6.9,7.9,10.95,13.2,17.0,19.15,25.9,30.9,32.4,34.0,39.8,45.2,50.05,55.36]
SCN=[HOOK,FLAT,FILL,PUSH,LAYERS,SOUTH,CITY,FIELD,END]
