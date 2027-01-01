import size;size.tall(61.1)
from land3d import *
from g3d import *
M=KIT+'data/b3maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT,NAR,SONC=(60,210,255),(255,120,40),(255,150,40),(90,255,150);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));RV={k:[tuple(p) for p in v] for k,v in json.load(open(M+'rivers.json')).items()}
AMK=(81.76,22.67);RV['narmada'][0]=AMK;RV['son']=[(81.80,22.69),(81.92,22.70)]+RV['son'];GA=[(84.88,25.71)]+[tuple(p[:2]) for p in json.load(open(KIT+'data/s10rivers.json'))[0]]
_G=[tuple(p[:2]) for l in json.load(open(KIT+'data/s10rivers.json')) for p in [l]] if False else None
S10=[[tuple(p[:2]) for p in l] for l in json.load(open(KIT+'data/s10rivers.json'))]
def cut_(L,a,b):A=np.array(L);i=int(np.hypot(*(A-np.array(a)).T).argmin());j=int(np.hypot(*(A-np.array(b)).T).argmin());return L[i:j+1] if i<=j else L[j:i+1][::-1]
GAN=cut_(S10[0],(84.88,25.71),(87.95,24.7));H1=S10[1];H1=H1 if math.hypot(H1[0][0]-GAN[-1][0],H1[0][1]-GAN[-1][1])<math.hypot(H1[-1][0]-GAN[-1][0],H1[-1][1]-GAN[-1][1]) else H1[::-1];GAN=GAN+H1+(S10[2] if math.hypot(S10[2][0][0]-H1[-1][0],S10[2][0][1]-H1[-1][1])<1 else S10[2][::-1])+[(88.05,21.6)]
SONB=RV['son']+GAN
def grw(c,cam,P,u,col,w=12,al=1.,t=0,hd=True):
    q=[cam(*p)[:2] for p in part(P,clip(u))]
    if len(q)<2 or al<=0:return
    gline(c,q,col,w,al);path(c,q);c.set_dash((22,60),-t*210);c.set_line_cap(1);c.set_line_width(w*.5);rgb(c,WH,.85*al);c.stroke();c.set_dash([])
    if hd:x,y=q[-1];g=C.RadialGradient(x,y,2,x,y,w*4);g.add_color_stop_rgba(0,1,1,1,.95*al);g.add_color_stop_rgba(1,*[k/255 for k in col],0);c.set_source(g);c.new_path();c.arc(x,y,w*4,0,7);c.fill()
EA=['mahanadi','godavari','krishna','kaveri'];tg=lambda c,cam,s,p,t,a,b,col=YE,q=62,h=130,dx=0:tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
def MAPA(t):
    cam=zc(t,(0,79.5,19.5,54,16,0),(3.3,79.8,19.0,62,18,0),(4.4,77.8,20.5,68,18,-2),(6.1,79.8,17.6,62,16,0),(11.2,80.6,16.8,68,18,2));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,6,.8);N_=S(t,5.9,6.4)
    for i,k in enumerate(EA):
        a=(.35+.12*i);u=S(t,a,a+1.5);hot=6.2<t;s0=(6.2,6.5,6.98,7.6)[i];al=1 if not hot else mix(.55,1,S(t,s0,s0+.2));grw(c,cam,RV[k],u,CYN,11 if not(hot and t<s0) else 8,al*(1-.45*S(t,3.3,3.7)*(1-N_)),t)
        if hot:tg(c,cam,k.capitalize(),RV[k][int(len(RV[k])*.45)],t,s0,11.1,CYN,54,(95,90,85,90)[i],(150,-120,-150,120)[i])
    if t>3.35:grw(c,cam,RV['narmada'],S(t,3.5,5.0),NAR,16,1-.75*N_,t)
    if t<3.3:
        k=S(t,.9,1.6)*(1-S(t,2.95,3.25))
        if k>.05:a,b=(400,1560),(mix(400,800,k),1560);arrow(c,a,b,CYN,46,k)
    label2(c,'MOST BIG RIVERS|FLOW EAST',134,W/2,260,t,.3,3.2,CYN);label2(c,'ONE GOES THE|OTHER WAY!',150,W/2,270,t,3.45,4.95,NAR);hl(c,'NARMADA',210,t,5.02,6.1,NAR,y=280)
    if 5.0<t<6.1:pass
    if t>8.4:x,y=cam(85.0,12.6)[:2];lay(c,'Bay of',76,x-10,y-40,t,8.5,11.2,-8);lay(c,'Bengal',76,x-4,y+40,t,8.55,11.2,-8)
    hl(c,'ALL FALL IN THE EAST',104,t,8.6,11.1,CYN,y=250);return f,c
# ---------- India as a plate that leans to the east
ISL=[q for q in B['INDIA'] if len(q)<len(max(B['INDIA'],key=len))];IN=max(B['INDIA'],key=len);IN=[p for p in IN][::max(1,len(IN)//420)]
def plate_(t,an):
    f=np.empty((H,W,4),np.uint8);g=np.linspace(0,1,H,dtype=np.float32)[:,None,None];f[...,:3]=np.broadcast_to(np.float32((120,66,24))*(1-g)+np.float32((52,24,10))*g,(H,W,3));f[...,3]=255;c=ctx(f);Z=37.;lo0,la0=82.2,21.5;a=math.radians(an);ti=math.radians(50);D=2600
    def pj(lo,la,z=0):
        x=(lo-lo0)*Z*.93;y=(la-la0)*Z;x,z=x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a);Y=y*math.sin(ti)+z*math.cos(ti);dp=y*math.cos(ti)-z*math.sin(ti);k=D/(D+dp);return W/2+x*k,1040-Y*k,k
    top=[pj(*p) for p in IN];bot=[pj(*p,-70) for p in IN]
    path(c,[(x+30,y+90) for x,y,_ in bot],True);rgb(c,(0,0,0),.35);c.fill();n=len(IN)
    for i in sorted(range(n),key=lambda i:-IN[i][1]):
        j=(i+1)%n;path(c,[top[i],top[j],bot[j],bot[i]],True);s=.5+.4*abs(math.sin(math.atan2(IN[j][1]-IN[i][1],IN[j][0]-IN[i][0])));rgb(c,(int(168*s),int(118*s),int(74*s)),1);c.fill_preserve();c.set_line_width(1.5);c.stroke()
    c._s.flush();L=[(66,38),(98,38),(98,7),(66,7)];src=np.float32([((lo-BA.L0)*BA.S,(BA.m0-my(la))*BA.S) for lo,la in L]);dst=np.float32([pj(*p)[:2] for p in L]);q=cv2.warpPerspective(BA.P[0],cv2.getPerspectiveTransform(src,dst),(W,H),flags=cv2.INTER_AREA);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32([(x*8,y*8) for x,y,_ in top])],255,cv2.LINE_AA,3);[cv2.fillPoly(m,[np.int32([[pj(*p)[0]*8,pj(*p)[1]*8] for p in q_])],255,cv2.LINE_AA,3) for q_ in ISL];m=m[...,None]/255.;f[...,:3]=(f[...,:3]*(1-m)+np.clip(q*1.12,0,255)*m).astype(np.uint8);c=ctx(f);gline(c,[p[:2] for p in top],YL,5,.9,True);[gline(c,[pj(*p)[:2] for p in q_],YL,3.2,.9,True) for q_ in ISL if len(q_)>2];return f,c,pj
def TILT(t):
    an=17*S(t,12.0,13.0)+.8*math.sin(t*2);f,c,pj=plate_(t,an)
    for i,k in enumerate(EA):
        q=[pj(*p)[:2] for p in RV[k]];gline(c,q,CYN,9,1.);path(c,q);c.set_dash((24,50),-t*mix(60,420,S(t,12,13)));c.set_line_width(5);rgb(c,WH,.95);c.stroke();c.set_dash([])
    for i in range(9):                                      # balls roll down to the east
        a=RD[i+9];u=max(0,t-12.6-.09*i);lo=74.6+a[0]*2+4.6*u*u*1.6;la=13.5+a[1]*8.5
        if lo<86:x,y,_=pj(lo,la);y-=16+abs(math.sin(u*9))*4;g=C.RadialGradient(x-7,y-7,2,x,y,24);g.add_color_stop_rgba(0,1,.95,.8,1);g.add_color_stop_rgba(1,.95,.42,.10,1);c.set_source(g);c.new_path();c.arc(x,y,22,0,7);c.fill()
    label2(c,'THE PLATEAU LEANS|TO THE EAST',122,W/2,260,t,11.6,14.4,YE)
    if t>12.9:k=S(t,12.9,13.4);arrow(c,(330,1640),(mix(330,790,k),mix(1640,1700,k)),YE,44,k) if k>.08 else None
    return f,c
# ---------- real land in 3D: 1 pixel = about 270 m
z0=np.load(M+'nrh9.npz')['z'].astype(np.float32);z0=cv2.GaussianBlur(cv2.medianBlur(np.clip(z0,-40,1400),3),(0,0),2.2);ZS=.052
def grd(a,g=.58,s=1.45):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);f=l+(f-l)*s;return f*np.float32((.86,1.06,1.0))
def tex(img,z,zs,k=2,g=.58):
    f=cv2.resize(grd(cv2.imread(img),g).clip(0,255),(z.shape[1]*k,z.shape[0]*k),interpolation=cv2.INTER_CUBIC);Z=cv2.resize(z,(f.shape[1],f.shape[0]));h=np.clip(Z/900,0,1)[...,None];f=f*(1-.30*(1-h))+np.float32((70,150,92))*.30*(1-h);gy,gx=np.gradient(Z*zs/k);sh=np.clip((1-gx*1.1-gy*1.2)/np.sqrt(1+(gx*1.5)**2+(gy*1.5)**2),.42,1.4)[...,None];return (f*(.42+.60*sh)).clip(0,255).astype(np.uint8)
LD=P3(z0,tex(M+'nr9.png',z0,ZS),ZS,haze=(228,212,194),sky=((176,114,54),(234,218,198)))
za=np.load(M+'amh12.npz')['z'].astype(np.float32);za=cv2.GaussianBlur(cv2.medianBlur(za,3),(0,0),1.4);AM=P3(za,tex(M+'am12.png',za,.11,2,.62),.11,haze=(228,212,194),sky=((176,114,54),(234,218,198)))
def pxy(n):m=QM[n];N=256*2**m['z'];return lambda lo,la:((lo+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-m['y0'])
PX,PA=pxy('nrh9'),pxy('amh12');NP=np.array([PX(*p) for p in RV['narmada']]);NP=NP[(NP[:,0]>4)&(NP[:,0]<z0.shape[1]-4)]
_k=np.ones(5)/5
for _ in range(1):                                          # keep the line in the valley bottom: slide each point to the lowest spot close by
    Q=[]
    for x,y in NP:
        r=7;X,Y=int(clip(x,r,z0.shape[1]-r-1)),int(clip(y,r,z0.shape[0]-r-1));w=z0[Y-r:Y+r+1,X-r:X+r+1]+.6*np.hypot(*np.mgrid[-r:r+1,-r:r+1]);j,i=np.unravel_index(w.argmin(),w.shape);Q.append((X+i-r,Y+j-r))
    NP=np.array(Q,float)
NP=np.stack([np.convolve(np.pad(NP[:,i],2,'edge'),_k,'valid') for i in(0,1)],1);_d=np.r_[0,np.cumsum(np.hypot(*np.diff(NP,axis=0).T))];_d/=_d[-1];at=lambda u:(float(np.interp(u,_d,NP[:,0])),float(np.interp(u,_d,NP[:,1])))
def lv(L,t,*k):
    x,y,a,d,h,f,ho=K(t,*k);a=math.radians(a);return L.view(x+d*math.cos(a),y+d*math.sin(a),L.H(x,y)*L.zs+h,x,y,f,ho)
def riv(c,v,P,col,t,w=16,al=1.,up=30):
    for q in v.line([tuple(p) for p in P],up,slack=1.16):
        d=sum(a[2] for a in q)/len(q);ww=clip(w*300/d,5,30);q=[a[:2] for a in q];gline(c,q,col,ww,al);path(c,q);c.set_dash((30,90),-t*260);c.set_line_cap(1);c.set_line_width(ww*.45);rgb(c,WH,.85*al);c.stroke();c.set_dash([])
def tagp3(c,v,s,x,y,t,a,b,col=YE,q=74,h=170,dx=0):
    p=v(x,y,20)
    if p:tag3d(c,lambda *_:p,s,(0,0,0),t,a,b,col,q,h,dx)
def CLIMB(t):
    v=lv(LD,t,(14.3,*at(.50),18,300,90,1150,900),(18.4,*at(.47),28,250,70,1150,900));f=v.draw(hz=(520,1300));c=ctx(f);u=.62;riv(c,v,NP[(_d>.25)&(_d<.75)],NAR,t);label2(c,'IS THE NARMADA|CLIMBING UPHILL?',122,W/2,260,t,14.6,18.35,YE);return f,c
# ---------- block of the Earth's crust with two cracks
def crust(drop,op,t):
    m=Mesh();LAY=[(0,(112,150,78)),(-3,(150,112,74)),(-11,(176,132,88)),(-19,(136,96,76)),(-28,(112,84,78)),(-38,(92,72,74)),(-52,(74,60,66))];g=np.random.default_rng(3);YS=(-60,-17,17,60)
    for b in range(3):
        ya,yb=YS[b]+(op if b==1 else 0)-(op*.0),YS[b+1]-(op if b==1 else 0);dz=-drop if b==1 else 0;s=7.                         # faults lean inwards
        def Y(e,z):return e+((-z*.22) if (b==0 and e==yb) or (b==1 and e==ya) else ( z*.22) if (b==2 and e==ya) or (b==1 and e==yb) else 0)*(1)
        for j in range(len(LAY)-1):
            z1,z0_=LAY[j][0],LAY[j+1][0]
            for x0,x1 in((-70,70),):
                q=lambda e,z:Y(e,z)
                for xx,flip in((-70 if b!=1 else -69.6,0),(70 if b!=1 else 69.6,1)):m.quad((xx,q(ya,z0_),z0_+dz),(xx,q(yb,z0_),z0_+dz),(xx,q(yb,z1),z1+dz),(xx,q(ya,z1),z1+dz),LAY[j][1],5)
                for e in(ya,yb):m.quad((-70,q(e,z0_),z0_+dz),(70,q(e,z0_),z0_+dz),(70,q(e,z1),z1+dz),(-70,q(e,z1),z1+dz),tuple(int(k*.86) for k in LAY[j][1]),5)
        hh=(lambda x,y:0*x) if b==1 else (lambda x,y,s=(-1 if b==0 else 1),e=(yb if b==0 else ya):(5+7*np.abs(np.sin(x*.075+b*2))+4*np.sin(x*.21+y*.15))*np.exp(-((np.abs(y-e)-15)/9.)**2)*np.clip(np.abs(y-e)/7,0,1)*np.clip((70-np.abs(x))/16,0,1)*np.clip((60-np.abs(y))/8,0,1)*clip(drop/9))
        xs=np.linspace(-70,70,57);ys=np.linspace(ya,yb,22);X,Y_=np.meshgrid(xs,ys);Z=hh(X,Y_)+dz;P_=np.stack([X,Y_,Z],-1).astype(np.float32);a,b_,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b_,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);zz=T.mean(1)[:,2]-dz;m.add(T,np.where((zz>6)[:,None],np.float32((.60,.52,.40)),np.float32((.42,.58,.30))),5)
    return m
def FAULT(t):
    dr=13*S(t,27.0,29.3)+.25*math.sin(t*40)*(27.0<t<29.3);op=0;v=V3(tuple(K(t,(18.3,96,-132,84),(21.4,122,-98,70),(24,128,-66,62),(30.2,128,-40,52))),(0,0,-10),1150,1030);m=crust(dr,op,t);rv=S(t,29.0,29.9)
    if dr>9:m.quad((-70,-4.2,-dr+.3),(70,-4.2,-dr+.3),(70,4.2,-dr+.3),(-70,4.2,-dr+.3),(40,140,220),6)
    f=v.draw(m.arr(),dict(DAY,sun=(.55,-.45,.62),top=(.10,.16,.30),hor=(.34,.42,.56),fog=.0),t,sb=(0,0,105),rock=1.5);c=ctx(f);cr=S(t,24.2,26.2)*(1-S(t,27.6,28.4))
    if cr>0:
        for e in(-17,17):
            P_=[v(70-140*cr*j/40,e+.9*math.sin(j*1.7+e)+.5*math.sin(j*3.1),.6) for j in range(41)];gline(c,[p[:2] for p in P_ if p],HOT,13,1.)
            P_=[v(70.3,e+(-z*.22 if e<0 else z*.22)+.6*math.sin(z),z) for z in np.linspace(0,-52*cr,24)];gline(c,[p[:2] for p in P_ if p],HOT,13,1.)
    if 27.1<t<29.2:
        p=v(20,0,8);k=S(t,27.1,27.5)*(1-S(t,28.9,29.2));arrow(c,(p[0],p[1]-330),(p[0],p[1]-330+240*k),RE,48,k) if k>.1 else None
    hl(c,"IT DOESN'T!",200,t,18.6,19.95,RE,y=280);label2(c,'IT HAS ITS|OWN PATH',150,W/2,270,t,20.1,22.0,CYN);label2(c,'CRORES OF|YEARS AGO...',140,W/2,265,t,22.2,24.0,WH);label2(c,'THE GROUND|CRACKED',160,W/2,280,t,24.4,26.8,HOT);label2(c,'AND THE MIDDLE|SANK!',150,W/2,275,t,27.15,29.15,RE);return f,c
def RIFT(t):
    v=lv(LD,t,(29.1,*at(.42),-4,520,300,1150,820),(33.9,*at(.50),10,470,250,1150,820));f=v.draw(hz=(800,1900));c=ctx(f);riv(c,v,NP[(_d<.9)],NAR,t,20,S(t,31.4,31.9));x,y=at(.52);x1,y1=PX(77.95,23.05);x2,y2=PX(77.95,22.32)
    tagp3(c,v,'VINDHYA (NORTH)',x1,y1,t,29.45,33.8,GR,72,230,60);tagp3(c,v,'SATPURA (SOUTH)',x2,y2,t,30.2,33.8,PNK,72,120,-60);label2(c,'A LONG TRENCH|IN BETWEEN',126,W/2,260,t,30.75,32.25,CYN);label2(c,'A RIFT|VALLEY',190,W/2,300,t,32.4,33.85,YE);return f,c
PNK=(255,120,170)
def FLY(t):
    u=mix(.05,.965,S(t,34.2,40.0));x,y=at(u);x2,y2=at(min(1,u+.05));a=math.degrees(math.atan2(y-y2,x-x2));a0=8+10*math.sin(u*7);v=LD.view(clip(x+235*math.cos(math.radians(a0)),6,z0.shape[1]-6),y+215*math.sin(math.radians(a0)),LD.H(x,y)*ZS+112,x-60,y,1100,860);f=v.draw(hz=(420,1250));c=ctx(f);n=int(np.searchsorted(_d,u));riv(c,v,list(NP[max(0,n-130):n+1])+[(x,y)],NAR,t,20);p=v(x,y,8)
    if p:g=C.RadialGradient(p[0],p[1],2,p[0],p[1],64);g.add_color_stop_rgba(0,1,.97,.8,1);g.add_color_stop_rgba(1,1,.55,.1,0);c.set_source(g);c.new_path();c.arc(p[0],p[1],64,0,7);c.fill()
    tagp3(c,v,'Amarkantak',*NP[0],t,34.1,35.6,YE,64,170);label2(c,'IT CARRIES THE|RIVER WEST',130,W/2,260,t,34.15,36.35,CYN)
    k=int(round(mix(1000,1300,S(t,36.7,38.7))/10)*10);hl(c,f'{k:,} KM',200,t,36.65,39.2,YE,y=280);label2(c,'TO THE|ARABIAN SEA',150,W/2,270,t,39.3,40.75,CYN);return f,c
AZ=AM.H(*PA(*AMK));N2=[PA(*p) for p in ((81.757,22.672),(81.735,22.69),(81.70,22.705),(81.665,22.735),(81.62,22.752),(81.57,22.75))];S2=[PA(*p) for p in ((81.80,22.69),(81.845,22.715),(81.885,22.745),(81.92,22.79),(81.95,22.84),(81.965,22.89))]
def smo(P,n=12):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for a,b,c_,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n):w=i/n;o.append(tuple(.5*((2*b)+(c_-a)*w+(2*a-5*b+4*c_-d)*w*w+(-a+3*b-3*c_+d)*w**3)))
    return o+[tuple(P[-1])]
N2,S2=smo(N2),smo(S2)
def AMAR(t):
    x,y=PA(81.775,22.69);v=lv(AM,t,(40.7,x,y,100,560,260,1150,850),(47.6,x,y,84,500,215,1150,850));f=v.draw(hz=(800,1700));c=ctx(f);tagp3(c,v,'AMARKANTAK',*PA(*AMK),t,42.7,44.35,YE,78,260);riv(c,v,part(N2,S(t,43.0,44.4)),NAR,t,22) if t>43 else None;riv(c,v,part(S2,S(t,44.4,46.3)),SONC,t,22) if t>44.4 else None
    label2(c,'NOW THE REAL|SURPRISE',140,W/2,265,t,41.05,42.55,YE);tagp3(c,v,'Narmada',*N2[-14],t,44.0,47.5,NAR,66,140,-60);tagp3(c,v,'Son',*S2[-22],t,45.4,47.5,SONC,74,190,-20);label2(c,'ANOTHER RIVER|STARTS HERE',134,W/2,265,t,43.1,45.3,WH);hl(c,'THE SON',210,t,45.45,47.45,SONC,y=290);return f,c
def MAPB(t):
    cam=zc(t,(46.2,81.9,23.2,300,20,0),(47.5,82.6,24.0,190,18,0),(51.2,85.0,23.6,112,16,2),(52.8,80.2,21.6,50,12,0),(55.0,80.0,21.6,52,12,0),(56.4,76.6,21.6,150,18,-2),(61.1,75.8,21.5,165,20,-3));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,6,.8);fd=1-S(t,55.2,55.8)
    n=len(RV['son'])/len(SONB);u=S(t,46.3,50.4);grw(c,cam,SONB,u,SONC,13,mix(.35,1,fd),t);grw(c,cam,RV['narmada'],1 if t<51.3 else S(t,51.35,52.6),NAR,13,mix(.35,1,fd)*(.35 if t<51.3 else 1),t,t>51.3)
    tg(c,cam,'Son',RV['son'][130],t,47.55,51.1,SONC,64,120,-90);tg(c,cam,'Ganga',GAN[len(GAN)//4],t,48.0,51.1,CYN,64,150,30);label2(c,'GOES NORTH,|MEETS THE GANGA',124,W/2,260,t,47.6,49.4,SONC);label2(c,'BAY OF|BENGAL!',160,W/2,280,t,49.55,51.15,CYN)
    label2(c,'1 HILL.|2 RIVERS.',160,W/2,280,t,51.35,53.15,YE);label2(c,'2 DIFFERENT|SEAS!',160,W/2,280,t,53.25,54.75,CYN);tg(c,cam,'Same hill',AMK,t,51.4,54.7,YE,60,150)
    for s,p,a in(('Arabian Sea',(69.6,16.6),52.3),('Bay of Bengal',(87.2,16.6),52.9)):x,y=cam(*p)[:2];lay(c,s,62,clip(x,230,W-240),y,t,a,54.8,-5)
    if t>55.2:
        al=.6+.4*math.sin(t*7);grw(c,cam,RV['tapti'],S(t,55.4,56.8),RE,16,al,t);x,y=cam(75.6,21.25)[:2];k=pop(t,56.7)
        if k>.02:c.save();c.translate(x,y+150);c.scale(k,k);su,w,h=text('?',260,YE,BK)[:3];c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
        label2(c,'ONE MORE RIVER|DOES THIS',130,W/2,260,t,55.4,57.85,WH);label2(c,'CAN YOU|NAME IT?',180,W/2,300,t,58.0,99,YE);tg(c,cam,'Narmada',RV['narmada'][330],t,55.6,99,NAR,56,120)
    return f,c
CUT=[11.2,14.35,18.4,29.25,33.95,40.85,47.5]
SCN=[MAPA,TILT,CLIMB,FAULT,RIFT,FLY,AMAR,MAPB]
