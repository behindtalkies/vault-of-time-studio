import size;size.tall(51.8)
from sea3d import *
from g3d import *
M=KIT+'data/s22maps/';M9=KIT+'data/s19maps/';QM={q['n']:q for d in(M9,M) for q in json.load(open(d+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));BI,PB=(93.858,12.278),(92.74,11.66)
HZ_=(236,218,200);SK=((186,116,46),HZ_)
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def kk(t,*K):
    for (a,*p),(b,*q) in zip(K,K[1:]):
        if t<=b:u=S(t,a,b);return [mix(x,y,u) for x,y in zip(p,q)]
    return list(K[-1][1:])
def zl_(d,n,fe=60,g=.60,sa=1.45):
    q=QM[n];N=256*2**q['z'];i=cv2.imread(d+n+'.png').astype(np.float32);i=255*(i/255)**g;l=i.mean(2,keepdims=True);return Lay((l+(i-l)*sa).clip(0,255).astype(np.uint8),q['x0']/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*q['y0']/N)))),N/360,fe)
def tgm(c,cam,s,p,t,a,b,col=YE,q=62,h=130,dx=0):tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
# ---------- the island, real heights with the young cone added in the middle
PAD=420;CX,CY=252+PAD,157+PAD
def isle():
    z=np.load(M+'bh13.npz')['z'].astype(np.float32);i=cv2.imread(M+'be14.png');h,w=z.shape;i=cv2.resize(i,(w*2,h*2)).astype(np.float32);ld=(z>7).astype(np.uint8);ld=cv2.morphologyEx(ld,cv2.MORPH_OPEN,np.ones((25,25)));ld=cv2.morphologyEx(cv2.copyMakeBorder(ld,60,60,60,60,cv2.BORDER_CONSTANT,value=0),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))[60:-60,60:-60];_,l=cv2.connectedComponents(1-ld);ld=(l!=l[5,5]).astype(np.uint8);_,l=cv2.connectedComponents(ld);ld=(l==l[185,252]).astype(np.uint8);ld=(cv2.GaussianBlur(ld.astype(np.float32),(0,0),2.5)>.5).astype(np.uint8)
    y,x=np.mgrid[:h,:w].astype(np.float32);r=np.hypot(x-252,y-157);bad=((z<12)&(ld>0)).astype(np.uint8);bad=cv2.dilate(bad,np.ones((5,5)))*ld;zz=np.where(ld>0,z,0);u8=(np.clip(zz,0,350)/350*255).astype(np.uint8);f=cv2.inpaint(u8,bad,7,cv2.INPAINT_TELEA).astype(np.float32)/255*350;zz=np.where(bad>0,f,zz);zz=cv2.GaussianBlur(zz,(0,0),1.3);zz=np.where(ld>0,np.maximum(zz,6),zz)
    fl=np.clip(1-np.abs(r-44)/22,0,1)*(r<64);zz=zz*(1-.45*fl);cone=np.clip(1-r/45,0,1)**1.12*330;cone=np.where(r<6.5,cone-(6.5-r)*13,cone);zz=np.maximum(zz,cone);d=cv2.distanceTransform(1-ld,cv2.DIST_L2,5);zz=np.where(ld>0,zz,-d*9)
    H_,W_=h+2*PAD,w+2*PAD;Z=np.zeros((H_,W_),np.float32);Y,X=np.mgrid[:H_,:W_].astype(np.float32);Z[:]=-np.hypot(X-CX,Y-CY)*9+650;Z=np.minimum(Z,-60);Z[PAD:PAD+h,PAD:PAD+w]=zz;Z=np.maximum(Z,-2250)
    i=255*(i/255)**.60;L=i.mean(2,keepdims=True);i=(L+(i-L)*1.5).clip(0,255);T=np.zeros((H_*2,W_*2,3),np.float32);T[:]=(96,112,120);T[PAD*2:PAD*2+h*2,PAD*2:PAD*2+w*2]=i;r2=cv2.resize(np.hypot(X-CX,Y-CY),(W_*2,H_*2));k=np.clip((47-r2)/10,0,1)[...,None]*.82;g=np.random.default_rng(3).normal(size=r2.shape).astype(np.float32);g=(cv2.GaussianBlur(g,(0,0),1.2)*16+cv2.GaussianBlur(g,(0,0),5)*40)[...,None];T=T*(1-k)+(np.float32((74,76,84))+g)*k
    gy,gx=np.gradient(cv2.resize(cv2.GaussianBlur(Z,(0,0),.8),(W_*2,H_*2),interpolation=cv2.INTER_CUBIC)*.05);sh=np.clip((1+gx*1.5+gy*1.1)/np.sqrt(1+(gx*1.3)**2+(gy*1.3)**2),.34,1.5)[...,None];return Z,(T*(.34+.68*sh)).clip(0,255).astype(np.uint8)
ZI,TI=isle();AI=P3(ZI,TI,.085,haze=HZ_,sky=SK)
class PV:
    def __init__(s,v):s.v,s.f,s.D=v,v.f,v.D
    def __call__(s,x,y,z):return s.v(x,y,z/s.v.zs,0)
def plume(c,v,t,k=1.,n=150,top=190,hot=True,seed=2,dr=.9):       # smoke column standing over the crater; units = map pixels
    if k<=.01:return
    p=PV(v);g=np.random.default_rng(seed);A=[];B_=[];z0=268*v.zs
    for i in range(n):
        a=g.random(5);q=(t*.17*(.8+.5*a[4])+a[0])%1;h=q**.72*top*k;sp=3+24*q+8*q*math.sin(i);an=a[1]*6.28+t*.5;x=CX+math.cos(an)*sp*a[2]+dr*h*.42*q;y=CY+math.sin(an)*sp*a[2]-h*.10;r=(3.2+17*q)*(.7+.6*a[3]);al=.80*min(1,q*12)*(1-q)**.55*min(1,k*1.5)
        A.append((x,y,z0+h,r,al))
    puffs(c,p,A,(112,106,108),t)
    for i in range(n//2):
        a=g.random(5);q=(t*.17*(.8+.5*a[4])+a[0])%1;h=q**.72*top*k;sp=3+24*q;an=a[1]*6.28+t*.5;B_.append((CX+math.cos(an)*sp*a[2]-5-6*q+dr*h*.42*q,CY+math.sin(an)*sp*a[2]-h*.10,z0+h+4*q+2,(2.4+11*q)*(.6+.6*a[3]),.42*min(1,q*12)*(1-q)**.6*min(1,k*1.5)))
    puffs(c,p,B_,(206,198,194),t)
    if hot:
        q=p(CX,CY,z0+2);R_=34*v.f/q[2]*(1+.10*math.sin(t*17))*min(1,k);gr=C.RadialGradient(q[0],q[1],2,q[0],q[1],R_);gr.add_color_stop_rgba(0,1,.92,.55,.95);gr.add_color_stop_rgba(.25,1,.55,.12,.75);gr.add_color_stop_rgba(1,1,.25,.05,0);c.set_source(gr);c.new_path();c.arc(q[0],q[1],R_,0,7);c.fill()
        for i in range(46):
            a=g.random(4);w=(t*.9+a[0])%1;an=a[1]*6.28;d=w*(6+17*a[2]);zz=z0+ (40*(.5+.7*a[3]))*w*4*(1-w)*.62-6*w;s=p(CX+math.cos(an)*d,CY+math.sin(an)*d,zz);s and (c.new_path(),c.arc(s[0],s[1],max(1.5,.55*v.f/s[2]*(1.2-w)),0,7),rgb(c,(255,int(210-120*w),60),(1-w)*min(1,k)),c.fill())
def lavaf(c,v,t,u,al=1.):                                        # lava running down the west side to the sea
    if u<=0:return
    P_=[(CX-1-i*3.1,CY+1.5+5*math.sin(i*.35)-i*.25) for i in range(34)];n=max(2,int(len(P_)*u));L=[q for q in v.line(P_[:n],6,slack=1.3)]
    for q in L:w=max(5,4.2*v.f/q[0][2]);gline(c,[p[:2] for p in q],(255,96,20),w*(1+.08*math.sin(t*9)),al);gline(c,[p[:2] for p in q],(255,214,90),w*.42,al)
def shot(cam,t,lev=0,k=60.,tint=None):                            # cam: angle, distance, height, aim dz, focal, horizon
    a=math.radians(cam[0]);v=AI.view(CX+cam[1]*math.cos(a),CY+cam[1]*math.sin(a),cam[2],CX,CY,cam[3],cam[4]);f=v.draw(0,hz=(900,2400));sea(f,v,lev,t,deep=(132,70,14),shal=(206,176,74),k=k,rs=1.3,ripple=.15);far(f,v,800,1300);return f,v
def HOOK(t):
    f,v=shot(kk(t,(0,140,330,120,1250,760),(5.1,122,255,92,1250,800)),t);c=ctx(f);k=S(t,.0,1.3)*.55+.45*S(t,.9,2.4);plume(c,v,t+2,k,170,200);lavaf(c,v,t,S(t,1.6,4.2));label2(c,"INDIA'S OWN|VOLCANO!",150,W/2,290,t,.05,2.95,YE);label2(c,'AND IT IS|ALIVE!',180,W/2,310,t,3.15,5.1,HOT);return f,c
def smap():
    q=QM['bh8'];z=cv2.GaussianBlur(np.load(M9+'bh8.npz')['z'].astype(np.float32),(0,0),1.0);i=cv2.imread(M9+'be8.png').astype(np.float32);i=255*(i/255)**.58;l=i.mean(2,keepdims=True);i=(l+(i-l)*1.5).clip(0,255);h,w=z.shape;z=cv2.resize(z,(w*2,h*2),interpolation=cv2.INTER_CUBIC);i=cv2.resize(i,(w*2,h*2),interpolation=cv2.INTER_CUBIC);sx=[-4200,-3000,-1800,-700,-150,0];c_=np.stack([np.interp(z,sx,v) for v in((92,112,140,172,196,212),(40,54,78,122,164,196),(10,14,22,50,92,140))],-1);gy,gx=np.gradient(z*.022);sh=np.clip((1+gx+gy*.8)/np.sqrt(1+gx*gx*1.6+gy*gy*1.6),.5,1.4)[...,None];m=np.clip((z+6)/10,0,1)[...,None];f=c_*(.4+.62*sh)*(1-m)+i*m;N=256*2**9
    return Lay(f.clip(0,255).astype(np.uint8),q['x0']*2/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*q['y0']*2/N)))),N/360,90)
B8=smap()
def MAPB(t):
    cam=zc(t,(5.05,85,15.5,42,10,0),(6.7,93.1,12.1,230,16,0),(8.6,93.3,11.98,420,20,0),(10.85,93.32,11.98,470,20,0));f=paint(cam,[BA,B8],al=[1,1],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,4,.45);u=S(t,8.4,10.0);p,q=cam(*PB)[:2],cam(*BI)[:2]
    if u>0:dash(c,[p,(mix(p[0],q[0],u),mix(p[1],q[1],u))],11,1,YE)
    tgm(c,cam,'Port Blair',PB,t,7.0,10.9,WH,54,130,60);tgm(c,cam,'BARREN ISLAND',BI,t,5.9,10.9,HOT,62,200,-60);label2(c,'BARREN ISLAND',140,W/2,280,t,5.3,8.35,HOT);hl(c,'ABOUT 140 KM',170,t,8.5,10.85,YE,y=290);return f,c
def TOP(t):
    f,v=shot(kk(t,(10.8,100,290,340,1250,-330),(13.0,92,275,290,1250,-180),(16.95,78,285,135,1250,620)),t);c=ctx(f);plume(c,v,t,.35,90,110,hot=False);u=S(t,13.1,14.0);A=[v(CX-83+166*i/20*u,CY+34,0,10) for i in range(21)]
    if u>.02:gline(c,[p[:2] for p in A if p],YE,13,1-S(t,14.7,14.9));[(c.new_path(),c.arc(p[0],p[1],18,0,7),rgb(c,YE,1-S(t,14.7,14.9)),c.fill()) for p in(A[0],A[-1])]
    k=S(t,14.95,15.8);b,e=v(CX+84,CY+30,0,0),v(CX+84,CY+30,354,0)
    if k>0:x=b[0];gline(c,[(x,b[1]),(x,mix(b[1],e[1],k))],CYN,14);[path(c,[(x-28,y),(x+28,y)]) or (c.set_line_width(10),rgb(c,CYN,1),c.stroke()) for y in(b[1],mix(b[1],e[1],k))]
    label2(c,'LOOKS LIKE A|TINY ISLAND',140,W/2,290,t,11.05,12.95,WH);hl(c,'3 KM WIDE',190,t,13.1,14.8,YE,y=290);hl(c,'354 M HIGH',186,t,14.95,16.95,CYN,y=290);return f,c
# ---------- cut open. x in km, heights x ZK
ZK=.0078;FLO=-2250.
def prof(x):
    r=np.abs(np.asarray(x,np.float32));z=np.interp(r,[0,.35,1.3,1.6,2.0,2.5,3.4,5.2,8,11.5,16,90],[300,350,90,300,170,0,-420,-1120,-1750,-2090,FLO,FLO]);return z
def blockv():
    X,Y=np.meshgrid(np.concatenate([np.linspace(-60,-15,12),np.linspace(-14,14,160),np.linspace(15,60,12)]),np.linspace(0,26,60));R_=np.hypot(X,Y);Z=prof(R_);Z=Z+np.where(R_>1.6,90*np.sin(np.arctan2(Y,X)*13+R_)*np.exp(-((R_-4)/3.)**2),0)+40*np.sin(X*3+Y*2)*(Z<-50);xs=X[0];zs=Z[0]
    def col(T):n=len(T)//2;z=(T[:n].mean(1)[:,2]+T[n:].mean(1)[:,2])/2/ZK;r=np.hypot(T[:n].mean(1)[:,0],T[:n].mean(1)[:,1]);q=np.stack([np.interp(z,[-2250,-1200,-200,0],[a,b,c_,d]) for a,b,c_,d in((.36,.42,.56,.66),(.36,.42,.52,.60),(.42,.44,.50,.52))],-1);g=((z>5)&(r>1.5))[:,None];q=np.where(g,np.float32((.28,.50,.26)),q);q=np.where(((z>5)&(r<=1.5))[:,None],np.float32((.34,.31,.30)),q);return np.concatenate([q,q]).astype(np.float32)
    P_=np.stack([X,Y,Z*ZK],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m=Mesh();m.add(T,col(T),0)
    for i in range(len(xs)-1):
        za,zb=zs[i],zs[i+1];LYR=[(0,160,(116,92,82)),(160,420,(96,74,70)),(420,760,(112,86,76)),(760,1150,(88,68,66)),(1150,1600,(104,80,74)),(1600,9000,(72,58,62))]
        for d0,d1,cc in LYR:m.quad((xs[i],0,(za-d1)*ZK),(xs[i+1],0,(zb-d1)*ZK),(xs[i+1],0,(zb-d0)*ZK),(xs[i],0,(za-d0)*ZK),cc,5)
    return m.arr()
BV=blockv();LV=dict(DAY,sun=(-.5,-.5,.6),sunc=(1.0,.93,.82),amb=(.50,.55,.64),top=(.18,.46,.80),hor=(.82,.89,.95),fog=.0016)
def frontw(c,v,t):
    xs=np.linspace(-50,50,300);z=prof(xs);zl=.10*np.sin(xs*2.1+t*2.4);
    for s in(-1,1):
        I=[i for i in range(300) if z[i]<0 and xs[i]*s>0];P=[v(xs[i],0,zl[i])[:2] for i in I];Q=[v(xs[i],0,min(z[i]*ZK,zl[i]))[:2] for i in I];path(c,P+Q[::-1]);c.close_path();rgb(c,(20,104,204),.52);c.fill();gline(c,P,(212,240,255),6,.95)
def magma(c,v,t,u):                                               # u 0..1 how far the melt has climbed
    if u<=0:return
    zt=mix(-3900,330,u);zb=-3900;a=v(0,-.02,zb*ZK);R0=1.0*v.f/a[2]
    c.save();c.translate(a[0],a[1]);c.scale(5.2*R0,1.25*R0*(1+.02*math.sin(t*3)));g=C.RadialGradient(0,0,.05,0,0,1);g.add_color_stop_rgb(0,1,.90,.42);g.add_color_stop_rgb(.55,1,.46,.10);g.add_color_stop_rgba(.9,.80,.14,.04,1);g.add_color_stop_rgba(1,.6,.08,.03,0);c.set_source(g);c.new_path();c.arc(0,0,1,0,7);c.fill();c.restore()
    zs=np.linspace(zb,zt,46);wd=lambda z:np.interp(z,[-3900,-3000,-1200,0,330],[1.5,.52,.36,.30,.24])*(1+.10*math.sin(z*.01+t*5));L=[v(-wd(z)+.10*math.sin(z*.0022),-.02,z*ZK)[:2] for z in zs];Rr=[v(wd(z)+.10*math.sin(z*.0022),-.02,z*ZK)[:2] for z in zs];path(c,L+Rr[::-1]);c.close_path();rgb(c,(255,92,20),1);c.fill_preserve();c.set_line_width(12);rgb(c,(255,150,40),.45);c.stroke();path(c,[((p[0]+q[0])/2,p[1]) for p,q in zip(L,Rr)]);c.set_line_width(max(4,(Rr[20][0]-L[20][0])*.34));rgb(c,(255,226,120),.95);c.stroke()
    gg=np.random.default_rng(4)
    for i in range(26):q=(t*.5+gg.random())%1;z=mix(zb,zt,q);p=v((gg.random()-.5)*wd(z),-.03,z*ZK);c.new_path();c.arc(p[0],p[1],3+6*gg.random(),0,7);rgb(c,(255,240,170),.8);c.fill()
def boom(c,v,t,k,n=130):
    if k<=0:return
    g=np.random.default_rng(5);A=[]
    for i in range(n):a=g.random(5);q=(t*.30*(.8+.5*a[4])+a[0])%1;h=q**.7*8.5*k;an=a[1]*6.28;A.append((math.cos(an)*a[2]*(.25+2.6*q)+h*.12,.3+math.sin(an)*a[2]*(.2+1.5*q),330*ZK+h,(.28+1.35*q)*(.7+.6*a[3]),.80*min(1,q*10)*(1-q)**.5*min(1,k*2)))
    puffs(c,v,A,(104,98,100),t);p=v(0,0,340*ZK);R_=1.7*v.f/p[2]*k;gr=C.RadialGradient(p[0],p[1],2,p[0],p[1],R_);gr.add_color_stop_rgba(0,1,.94,.6,1);gr.add_color_stop_rgba(.3,1,.5,.1,.8);gr.add_color_stop_rgba(1,1,.2,.05,0);c.set_source(gr);c.new_path();c.arc(p[0],p[1],R_,0,7);c.fill()
    for i in range(70):a=g.random(4);w=(t*1.1+a[0])%1;s=v((a[1]-.5)*5.5*w*k,-.05,330*ZK+(2.6+2.6*a[2])*k*w*3.4*(1-w)*.7-1.2*w);c.new_path();c.arc(s[0],s[1],3+6*a[3]*(1-w),0,7);rgb(c,(255,int(214-110*w),60),1-w*.8);c.fill()
def UNDER(t):
    u=S(t,17.1,20.2);v=V3((mix(3,0,u),mix(-15,-43,u),mix(5,-2,u)),(0,0,mix(1.5,-7.5,u)),1180,mix(1020,1110,u));f=v.draw(BV,LV,t,sb=(0,6,24),rock=2.);c=ctx(f);frontw(c,v,t);label2(c,'THE REAL|MOUNTAIN...',150,W/2,290,t,17.15,18.9,WH);label2(c,'...IS UNDER|WATER!',160,W/2,290,t,18.95,20.5,CYN);k=S(t,20.5,21.6)
    if k>0:
        a,b=v(-14.6,0,0),v(-14.6,0,FLO*ZK);gline(c,[(a[0],a[1]),(a[0],mix(a[1],b[1],k))],RE,16);[path(c,[(a[0]-28,y),(a[0]+28,y)]) or (c.set_line_width(11),rgb(c,RE,1),c.stroke()) for y in(a[1],mix(a[1],b[1],k))]
    hl(c,'2 KM DEEP',200,t,20.55,23.35,RE,y=290);lay(c,'Simple drawing, heights exaggerated',38,W/2,H-150,t,17.2,23.3,0,.85);return f,c
def INSIDE(t):
    u=S(t,23.35,25.0);z_=S(t,27.6,29.2);v=V3((0,mix(-43,-34,z_),mix(-2,1,z_)),(0,0,mix(-7.5,-11,u)+mix(0,10.5,z_)),1180,mix(1110,1120,u));f=v.draw(BV,LV,t,sb=(0,6,24),rock=2.);c=ctx(f);frontw(c,v,t);magma(c,v,t,S(t,23.9,27.9)*.999+.001);boom(c,v,t,S(t,28.1,28.9));label2(c,'INSIDE...',190,W/2,290,t,23.5,24.5,WH);label2(c,'MELTED ROCK|RISES',150,W/2,290,t,24.6,26.6,HOT);label2(c,'PRESSURE|BUILDS...',150,W/2,290,t,26.75,28.1,YE);label2(c,'ASH, SMOKE,|LAVA!',160,W/2,290,t,28.25,30.8,RE);lay(c,'Simple drawing, heights exaggerated',38,W/2,H-150,t,23.4,30.8,0,.85);return f,c
def old(f,k):
    if k<=0:return
    g=f[...,:3].astype(np.float32);l=g.mean(2,keepdims=True);s=l*np.float32((.70,.88,1.02))+np.float32((6,14,22));f[...,:3]=(g*(1-k)+s*k).clip(0,255)
def PAST(t):
    f,v=shot(kk(t,(30.8,60,270,110,1250,760),(39.85,20,240,86,1250,780)),t);k=1-S(t,36.7,37.0);old(f,.85*k);c=ctx(f);e1=S(t,31.9,32.8)*(1-S(t,34.0,35.0));plume(c,v,t+3,e1,150,190);e2=S(t,37.05,37.9);plume(c,v,t+5,e2,180,230);lavaf(c,v,t,S(t,37.5,39.4))
    label2(c,'FIRST RECORDED',116,W/2,215,t,31.1,33.3,WH);hl(c,'1787',330,t,32.0,33.3,YE,y=420);label2(c,'A FEW MORE|UNTIL 1832',146,W/2,290,t,33.35,34.45,YE);label2(c,'ASLEEP FOR|100+ YEARS',150,W/2,300,t,34.5,36.75,CYN)
    if 34.5<t<36.8:
        p=v(CX,CY,0);[glow(c,'Z',60+26*i,p[0]+60+70*i+8*math.sin(t*2+i),p[1]-60-105*i,t,34.8+.35*i,36.7,WH,-8) for i in range(3)]
    hl(c,'1991',330,t,37.0,38.35,HOT,y=330);label2(c,'IT WOKE UP!',170,W/2,300,t,38.5,39.85,RE)
    if 37.05<t<37.5:c.set_source_rgba(1,.8,.5,.5*(1-(t-37.05)/.45));c.paint()
    return f,c
def AGAIN(t):
    f,v=shot(kk(t,(39.85,-20,250,84,1250,800),(43.35,-44,225,78,1250,820)),t);c=ctx(f);plume(c,v,t+5,1.,180,230);lavaf(c,v,t,1.);label2(c,'AGAIN AND|AGAIN!',160,W/2,290,t,40.05,41.55,YE);hl(c,'EVEN IN 2025',170,t,41.7,43.35,RE,y=290);return f,c
def END(t):
    f,v=shot(kk(t,(43.35,160,380,84,1250,820),(51.8,172,400,105,1250,780)),t);g=f[...,:3].astype(np.float32);yy=np.linspace(0,1,H)[:,None,None];k=S(t,43.4,45);w=g*np.float32((.62,.66,.80))+np.float32((34,30,70))*(1-yy)*.9+np.float32((10,40,90))*np.exp(-((yy-.38)/.10)**2)*.9;f[...,:3]=(g*(1-k)+w*k).clip(0,255);c=ctx(f);plume(c,v,t+2,.62,140,150)
    label2(c,'NO ONE|LIVES HERE',160,W/2,290,t,43.6,45.25,WH);label2(c,'ONLY THE SEA...|AND A MOUNTAIN',122,W/2,290,t,45.4,48.0,CYN);label2(c,'WOULD YOU|WATCH IT?',160,W/2,300,t,48.25,99,YE);return f,c
CUT=[5.05,10.82,16.95,23.33,30.8,39.85,43.37]
SCN=[HOOK,MAPB,TOP,UNDER,INSIDE,PAST,AGAIN,END]
