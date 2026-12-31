import size;size.tall(67.3)
from tehri import *
CYN,WB=(50,200,255),(60,160,255);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));TEH=(78.48,30.378)
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
_wn=cv2.GaussianBlur(np.tile(np.random.default_rng(77).normal(size=(512,512)).astype(np.float32),(3,3)),(0,0),sigmaX=5.5,sigmaY=2.6)[512:1024,512:1024];WNS=_wn/_wn.std()
def shine(f,v,t,lev,k=1.,far=(500,1900),x0=None):                  # waves, sky light and sun glitter on flat water at height lev
    Y=np.arange(H,dtype=np.float32)[:,None];X=np.arange(W,dtype=np.float32)[None]
    g=f[...,:3].astype(np.float32);m=(g[...,0]>g[...,2]*1.5)&(g[...,0]>g[...,1]*1.12)&(v.D<1e8)&(Y>v.hor+4)
    dp=(v.cz-lev*v.zs)*v.f/np.maximum(Y-v.hor,3);m&=np.abs(v.D-dp)<dp*.035+3;i=np.nonzero(m)
    if len(i[0])<50:return
    d=v.D[i];r=(i[1]-W/2)*d/v.f;x=v.cx+d*v.fx-r*v.fy;y=v.cy+d*v.fy+r*v.fx;q=np.clip(70/d,.06,1.)*k
    e=np.clip(d/130.,1,5);n=lambda sx,sy,vx,vy,o:WNS[(((y*sy/e+vy*t+o).astype(np.int32))&511),(((x*sx/e+vx*t+o*3).astype(np.int32))&511)]
    w=1.05*(n(17,17,16,9,0)+n(11,11,-9,13,97)+.8*n(29,29,-20,-14,211))
    fr=np.clip(d/520,0,1)[:,None]**1.2*.62;c_=g[i]*(1-fr)+np.float32([222,186,140])*fr;c_=c_*(1+.075*w*q)[:,None];sp=np.clip(w-2.3,0,1)*np.exp(-((i[1]-W*.60)/250.)**2)*np.clip(.35+d/300,0,1);c_=c_+np.float32([210,240,255])*(sp*.95)[:,None];f[...,:3][i]=c_.clip(0,255)
def real(t,st,*k):
    v=tv(t,st,*k);f=v.draw(hz=(500,1900))
    if st.get('lake',0):shine(f,v,t,st['lake'])
    return f,ctx(f),v
RKS=np.random.default_rng(8).random((2600,5));RKS=RKS[np.argsort(RKS[:,1])]
def stones(c,v,top=840):                                          # single rocks on the valley side of the dam
    for a in RKS:
        x=318+a[0]*80;y=YA+1.2+a[1]*30;z=float(prof(np.float32(y)))
        if z>top-3 or z<ZV[int(y),int(x)]+3:continue
        p=tp(v,x,y,2,z)
        if not p or not(-20<p[0]<W+20 and 0<p[1]<H+20):continue
        r=(.16+.34*a[2]**2)*v.f/p[2]*2
        if r<1.6:continue
        g=.52+.46*a[3];path(c,[(p[0]+r*math.cos(k*1.047+a[4]*6)*(.75+.45*((a[4]*9+k*.37)%1)),p[1]+r*.72*math.sin(k*1.047+a[4]*6)) for k in range(6)],True);rgb(c,(int(236*g),int(222*g),int(206*g)),1);c.fill_preserve();c.set_line_width(max(1,r*.13));rgb(c,(74,66,62),.6);c.stroke()
def flow3(c,v,P,t,al=1.,w=9,sp=170,a=0,b=None):
    P=[p for p in P[a:b:3] if 3<p[0]<WW-3 and 3<p[1]<HH-3]
    for q in v.line([(x*2,y*2) for x,y in P],3,slack=1.03):
        d=sum(z[2] for z in q)/len(q);ww=clip(w*300/d,1.5,16);path(c,[z[:2] for z in q]);c.set_line_cap(1);c.set_dash((ww*4,ww*11),-t*sp*300/d);c.set_line_width(ww);rgb(c,WH,.62*al);c.stroke();c.set_dash([])
iy=lambda y:int(np.abs(BHA[:,1]-y).argmin())
TUN=[]                                                           # two tunnels in each side of the valley, simplified
for s,e in((1,11),(1,20),(-1,11),(-1,20)):
    a,b=BHA[iy(358)],BHA[iy(455)];cx=351;TUN.append([(mix(a[0],b[0],u)+(cx-mix(a[0],b[0],u))*math.sin(math.pi*u)*.9+s*(e*math.sin(math.pi*u)**.6+(4.2 if e<15 else 8.2)),mix(a[1]+(e-11)*.5,b[1]-(e-11)*.5,u)) for u in np.linspace(0,1,40)])
def tunnels(c,v,t,u,fl=0.,al=1.):                                 # seen through the hill: dim the hill, then lit pipes with a round shade
    if al<=.02:return
    c.set_source_rgba(.02,.04,.07,.34*al*min(1,u*3));c.paint();c.push_group()
    for i,T in enumerate(TUN):
        k=clip(u*1.35-.09*i);P=[tp(v,x,y,0,622) for x,y in T];P=[p for p in P if p]
        if k<=0 or len(P)<3:continue
        n=max(2,int(k*len(P)));Q=P[:n];C0=((255,170,70) if fl<.5 else (30,130,225));c.set_line_cap(1);c.set_line_join(1)
        for ww,cc,a_,dx in((1.45,(20,18,24),.8,0),(1.12,(150,136,122),1,0),(.90,mulc(C0,.45),1,0),(.66,mulc(C0,.8),1,-.04),(.36,mulc(C0,1.12),1,-.12),(.12,(255,250,235),.8,-.2)):
            for p,q in zip(Q,Q[1:]):w=clip(3300/((p[2]+q[2])/2),10,60);path(c,[(p[0]+dx*w,p[1]+dx*w*.6),(q[0]+dx*w,q[1]+dx*w*.6)]);c.set_line_width(w*ww);rgb(c,cc,a_);c.stroke()
        if fl>.3:
            for j in range(26):
                z=(j/26.+t*.55)%1*(n-1);m=int(z);p,q=Q[m],Q[min(n-1,m+1)];w=clip(3300/p[2],10,60);x=mix(p[0],q[0],z-m)+w*.26*math.sin(j*2.4);y=mix(p[1],q[1],z-m);c.new_path();c.arc(x,y,w*.085,0,7);rgb(c,WH,.85);c.fill()
        elif k<1:
            p=Q[-1];w=clip(3300/p[2],10,60);G=C.RadialGradient(p[0],p[1],2,p[0],p[1],w*2.4);G.add_color_stop_rgba(0,1,1,.85,1);G.add_color_stop_rgba(.3,1,.75,.3,.8);G.add_color_stop_rgba(1,1,.5,.1,0);c.set_source(G);c.new_path();c.arc(p[0],p[1],w*2.4,0,7);c.fill()
            for j in range(9):a=j*2.4+int(t*15);c.new_path();c.arc(p[0]+w*1.5*math.cos(a)*((j*.37+t*3)%1),p[1]+w*1.5*math.sin(a)*((j*.37+t*3)%1),3.5,0,7);rgb(c,(255,240,180),1);c.fill()
        for p in(P[0],P[-1]) if k>=1 else(P[0],):                 # concrete mouth
            w=clip(3300/p[2],10,60)*.78;x,y=p[:2];path(c,[(x-w*1.25,y+w),(x+w*1.25,y+w),(x+w*1.25,y-w*1.2),(x-w*1.25,y-w*1.2)],True);rgb(c,(206,200,192),1);c.fill();c.new_path();c.arc(x,y,w*.85,math.pi,0);c.line_to(x+w*.85,y+w);c.line_to(x-w*.85,y+w);c.close_path();rgb(c,(16,18,24) if fl<.5 else (24,92,160),1);c.fill()
    c.pop_group_to_source();c.paint_with_alpha(al)
def mulc(a,k):return tuple(int(clip(v*k,0,255)) for v in a)
# ---------- model of the dam, cut open ----------
MW,MH,MY=1100,1300,900
def _mod():
    r=np.random.default_rng(12);y,x=np.mgrid[0:MH,0:MW].astype(np.float32)
    def n(s,k=1.):q=cv2.GaussianBlur(r.normal(size=(int(MH*3/s)+3,int(MW*3/s)+3)).astype(np.float32),(0,0),3);return cv2.resize(q/q.std(),(MW,MH),interpolation=cv2.INTER_CUBIC)*k
    d=np.maximum(0,y-MY-34+8*n(60));Z=d*1.5*(1+.22*n(90)+.10*n(34))+np.minimum(d,12)*.6*n(12);Z=np.maximum(0,Z);Z=np.minimum(Z,560+90*n(80));Z[:MY]=-3000
    zz=cv2.resize(np.maximum(Z,0),(MW*2,MH*2),interpolation=cv2.INTER_CUBIC);gy,gx=np.gradient(zz*.7);sl=np.hypot(gx,gy);sh=np.clip((1-gx*.9+gy*.35)/np.sqrt(1+sl*sl),.4,1.4)
    q=cv2.resize(n(5)+n(3),(MW*2,MH*2));q2=cv2.resize(n(40),(MW*2,MH*2));q3=r.normal(size=(MH*2,MW*2)).astype(np.float32);T=np.float32([70,128,116])*(1+.06*q+.06*q3)[...,None]+np.float32([4,10,16])*q2[...,None];qb=cv2.GaussianBlur(q3,(0,0),1.7);qb/=qb.std();up_=np.roll(qb,(2,2),(0,1));tr=(np.clip((qb+.35*q-.15)*2.2,0,1)*.80)[...,None];T=T*(1-tr)+np.float32([38,88,54])*(1+.35*np.clip(qb-up_,-1,1))[...,None]*tr;T=T*sh[...,None];bed=(zz<1.5)[...,None];T=np.where(bed,np.float32([138,164,178])*(1+.10*q+.06*q3)[...,None],T);return Z,T.clip(0,255).astype(np.uint8)
MZ,MT=_mod();MS=.5*1.35;MP=P3(MZ,MT,MS,haze=(232,214,194),sky=((176,120,60),(240,220,196)));MP._z0=MZ;_mx=np.arange(MW,dtype=np.float32);XC=550.
def pf(x,top=260.):d=(x-XC)*2.;return top-np.where(d<0,np.maximum(0,-d-12.5)/2.28,np.maximum(0,d-12.5)/1.98)    # x in model units, answer in metres
def safe(v,x,z):                                                  # like v(), but points beside or behind the camera are pushed out of the picture
    a,b=x-v.cx,MY-v.cy;d=max(3.,a*v.fx+b*v.fy);r=-a*v.fy+b*v.fx;return clip(W/2+r/d*v.f,-9e3,9e3),clip(v.hor-(z*v.zs-v.cz)*v.f/d,-9e3,9e3)
STO=np.random.default_rng(2).random((900,5))
def model(t,h,lake,cam,fog=(700,2400),river=None):                # cam = x, height above bed (units), distance, focal, horizon
    X,cz,d,f_,ho=cam[:5];yw=math.radians(cam[5] if len(cam)>5 else 0);Z=MZ.copy();T=MT.copy();b=slice(MY,MY+200);p=np.minimum(pf(_mx),h)[None] if h>0 else np.full((1,MW),-1.,np.float32);z=Z[b];m=p>z;Z[b]=np.where(m,p,z)
    m2=cv2.resize(m.astype(np.uint8),(MW*2,400),interpolation=cv2.INTER_NEAREST)>0;s2=slice(MY*2,MY*2+400);xx=np.arange(MW*2)/2.;pp=np.minimum(pf(xx),h);col=np.float32([176,190,200])*np.where(pf(xx)>h,1.12,np.where(xx<XC,.95,.86))[:,None]*(1-.14*((pp%14)<1.6))[:,None];g=T[s2].astype(np.float32);nz=GN_[:400,:MW*2,None];g[m2]=(np.broadcast_to(col[None],g.shape)*nz)[m2];cr=(np.abs(xx-XC+(260-h)*.05)<2.6+(260-h)*.18)&(pf(xx)>=h-.5);g[:,cr]=np.where(m2[:,cr][...,None],np.float32([52,92,150])*nz[:,cr[:]],g[:,cr]) if h>0 and h<259 else g[:,cr]
    if lake>0:
        L=(Z[b]<lake)&(_mx[None]<XC);Z[b]=np.where(L,lake,Z[b]);L2=cv2.resize(L.astype(np.uint8),(MW*2,400),interpolation=cv2.INTER_NEAREST)>0;g[L2]=np.float32([176,116,34])*(1+.05*np.sin(np.mgrid[0:400,0:MW*2][1][L2]*.21+t*4+np.sin(np.mgrid[0:400,0:MW*2][0][L2]*.5)))[:,None]
    if river is not None:
        a,bb=river;r_=slice(4,64);w=np.zeros((60,MW*2),bool);w[:,int(a*2):int(bb*2)]=1;w&=~m2[r_];q=g[r_];q[w]=np.float32([196,146,58])*(1+.06*np.sin(np.mgrid[0:60,0:MW*2][1][w]*.12-t*9+np.mgrid[0:60,0:MW*2][0][w]*.7))[:,None];g[r_]=q
    T[s2]=g.clip(0,255);MP.Z=np.ascontiguousarray(Z.astype(np.float32));MP.T=[np.ascontiguousarray(T if i==0 else cv2.resize(T,(MW*2>>i,MH*2>>i),interpolation=cv2.INTER_AREA)) for i in range(3)]
    v=MP.view(X+d*math.sin(yw),MY-d*math.cos(yw),cz,X,MY,f_,ho);f=v.draw(hz=fog);(shine(f,v,t,lake,.8) if lake>0 else None);c=ctx(f);P=lambda x,z:safe(v,x,z)
    # rock under the river, on the same cut plane
    xs=[q for q in range(int(X-1500),int(X+1501),30) if v(q,MY,0,0) and v(q,MY,0,0)[2]>18];tp_=[P(q,0) for q in xs];path(c,tp_+[(tp_[-1][0],H+3000),(tp_[0][0],H+3000)],True);y0=P(X,0)[1];G=C.LinearGradient(0,y0,0,H);G.add_color_stop_rgb(0,.50,.42,.37);G.add_color_stop_rgb(1,.19,.15,.17);c.set_source(G);c.fill()
    for j in range(9):path(c,[P(q,-14-j*(13+j*3)-4*math.sin(q/37.+j*1.7)) for q in xs]);c.set_line_width(4+2*(j%3));rgb(c,(196,176,160) if j%2 else (50,42,44),.22);c.stroke()
    for a_ in STO[:260]:
        q=xs[0]+a_[0]*(xs[-1]-xs[0]);z=-6-a_[1]*230;e=v(q,MY,0,z);r=(3+9*a_[2])*v.f/e[2]
        if -60<e[0]<W+60 and e[1]<H+60:path(c,[(e[0]+r*math.cos(k*1.047+a_[3]*6),e[1]+r*.6*math.sin(k*1.047+a_[3]*6)) for k in range(6)],True);rgb(c,(150,128,112) if a_[4]>.5 else (54,44,44),.22);c.fill()
    return f,c,v,P
GN_=(1+.13*cv2.GaussianBlur(np.random.default_rng(1).normal(size=(400,MW*2)).astype(np.float32),(0,0),1.0)*1.8)
def section(c,P,h,hc,k=1.):                                       # cut face: h = rock level, hc = clay level (metres)
    sc=abs(P(XC+1,0)[0]-P(XC,0)[0])                                    # pixels per unit
    if h>0:
        hh=min(h,260);xl=XC-(6.25+(260-0)*2.28/2);xr=XC+(6.25+260*1.98/2);tl=XC-(6.25+(260-hh)*2.28/2);tr=XC+(6.25+(260-hh)*1.98/2);path(c,[P(xl,0)]+[P(mix(xl,tl,u),mix(0,hh,u)) for u in np.linspace(0,1,24)]+[P(mix(tr,xr,u),mix(hh,0,u)) for u in np.linspace(0,1,24)],True);G=C.LinearGradient(*P(XC,260),*P(XC,0));G.add_color_stop_rgb(0,.80,.74,.66);G.add_color_stop_rgb(1,.60,.55,.50);c.set_source(G);c.fill_preserve();c.save();c.clip()
        for a in STO:
            x=xl+a[0]*(xr-xl);z=a[1]*260
            if z>pf(x)+4 or z>hh+4:continue
            X_,Y_=P(x,z);r=(2.2+4.8*a[2]**2)*sc
            if -40<X_<W+40:path(c,[(X_+r*math.cos(q*1.047+a[3])*(.8+.4*((a[4]*7+q*.37)%1)),Y_+r*.8*math.sin(q*1.047+a[3])) for q in range(6)],True);g_=.50+.34*a[4];rgb(c,(int(255*g_),int(240*g_),int(222*g_)),1);c.fill_preserve();c.set_line_width(max(1,.5*sc));rgb(c,(70,62,60),.55);c.stroke()
        for z in range(14,int(hh),14):path(c,[P(xl,z),P(xr,z)]);c.set_line_width(2);rgb(c,(60,50,48),.28);c.stroke()
        c.restore()
    if hc>0:
        wd=lambda z:(2.6+(260-z)*.18);o=lambda z:-(260-z)*.05;w_=lambda s,e:[P(XC+o(z)+s*(wd(z)+e*(.45+(260-z)*.0021)),z) for z in(0,hc)]
        a,b=w_(-1,3.5),w_(1,3.5);path(c,[a[0],a[1],b[1],b[0]],True);rgb(c,(244,214,140),1);c.fill();a,b=w_(-1,0),w_(1,0);path(c,[a[0],a[1],b[1],b[0]],True);G=C.LinearGradient(a[0][0],0,b[0][0],0);G.add_color_stop_rgb(0,.55,.29,.15);G.add_color_stop_rgb(.5,.72,.40,.20);G.add_color_stop_rgb(1,.50,.26,.13);c.set_source(G);c.fill_preserve();c.save();c.clip()
        for z in range(8,int(hc),10):path(c,[P(XC-90,z),P(XC+90,z)]);c.set_line_width(2);rgb(c,(80,40,24),.45);c.stroke()
        c.restore()
def truck(c,x,y,q,d=1,load=1,col=(255,190,30),dump=0):
    c.save();c.translate(x,y);c.scale(q*d,q)
    for wx in(-34,-12,34):c.new_path();c.arc(wx,-9,10,0,7);rgb(c,(36,36,42),1);c.fill();c.new_path();c.arc(wx,-9,4,0,7);rgb(c,(170,170,176),1);c.fill()
    c.rectangle(-52,-20,104,7);rgb(c,(60,60,66),1);c.fill();path(c,[(22,-20),(52,-20),(52,-40),(44,-58),(22,-58)],True);rgb(c,col,1);c.fill();path(c,[(30,-40),(47,-40),(41,-53),(30,-53)],True);rgb(c,(150,210,240),1);c.fill();c.save();c.translate(-50,-22);c.rotate(-.75*dump);path(c,[(0,0),(66,0),(70,-32),(-8,-32)],True);rgb(c,col,1);c.fill();c.set_line_width(3);rgb(c,(150,100,20),1);c.stroke()
    if load:c.new_path();c.move_to(-6,-32);c.curve_to(10,-54,50,-54,68,-32);c.close_path();rgb(c,load,1);c.fill()
    c.restore();c.restore()
def bx(c,v,x0,x1,y0,y1,z0,z1,col):                                # box; x,y in model units, z in metres
    q=lambda P,k:(lambda S:all(S) and (path(c,[p[:2] for p in S],True),rgb(c,mulc(col,k),1),c.fill_preserve(),c.set_line_width(1),c.stroke()))([v(x,y,0,z) for x,y,z in P])
    q([(x0,y1,z1),(x1,y1,z1),(x1,y0,z1),(x0,y0,z1)],1.18)
    xa=x1 if v.cx>x1 else x0
    if v.cx>x1 or v.cx<x0:q([(xa,y0,z0),(xa,y1,z0),(xa,y1,z1),(xa,y0,z1)],.70)
    q([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],.92)
def truck3(c,v,x,y,z,d=1,load=(176,168,158),q=1.,col=(255,186,24),wh=1):
    for a in(-5.2,-1.6,5.2) if wh else ():
        p=v(x+a*q,y-2.5*q,0,z+2.4*q)
        if p:r=1.45*q*v.f/p[2];c.new_path();c.arc(p[0],p[1],r,0,7);rgb(c,(30,30,36),1);c.fill();c.new_path();c.arc(p[0],p[1],r*.42,0,7);rgb(c,(150,150,158),1);c.fill()
    parts=[(d*-7,d*2.2,0),(d*3,d*7,1)];parts.sort(key=lambda a:abs(x+a[0]*q-v.cx),reverse=True)
    for a,b,k in parts:
        a,b=min(a,b)*q,max(a,b)*q
        if k==0:bx(c,v,x+a,x+b,y-2.6*q,y+2.6*q,z+4.4*q,z+9.5*q,col);bx(c,v,x+a+.8*q,x+b-.8*q,y-2*q,y+2*q,z+9.5*q,z+12.*q,load)
        else:bx(c,v,x+a,x+b,y-2.4*q,y+2.4*q,z+3.2*q,z+11*q,col);bx(c,v,x+a+.6*q,x+b-.6*q,y-2.5*q,y-2.4*q,z+7*q,z+10*q,(110,180,220))
def qutub(c,x,y,h,al=1.):                                         # brick tower, 73 m
    c.save();c.translate(x,y);c.scale(h/100.,h/100.);G=C.RadialGradient(0,-50,4,0,-50,62);G.add_color_stop_rgba(0,1,1,.9,.55*al);G.add_color_stop_rgba(1,1,1,.9,0);c.set_source(G);c.new_path();c.arc(0,-50,62,0,7);c.fill();z=0;w=15.5
    for i,(hh,cc) in enumerate(((39,(206,112,74)),(21,(214,122,80)),(17,(200,106,70)),(12,(236,220,200)),(9,(222,150,110)))):
        w2=w-hh*.165;path(c,[(-w,-z),(w,-z),(w2,-z-hh),(-w2,-z-hh)],True);rgb(c,cc,al);c.fill()
        for j in range(-3,4):path(c,[(w*j/3.6,-z),(w2*j/3.6,-z-hh)]);c.set_line_width(.5);rgb(c,(120,56,36),.5*al);c.stroke()
        c.rectangle(-w2-1.6,-z-hh-.6,2*w2+3.2,2.6);rgb(c,(250,226,190),al);c.fill();z+=hh;w=w2
    c.new_path();c.arc(0,-z-1,2.6,0,7);rgb(c,(250,226,190),al);c.fill();c.restore()
def KM(t,*k):                                             # camera path that never overshoots
    T=[q[0] for q in k];P=np.array([q[1:] for q in k],float);n=len(k);i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):
        if j in(0,n-1):return P[0]*0
        a=(P[j]-P[j-1])/(T[j]-T[j-1]);b=(P[j+1]-P[j])/(T[j+1]-T[j]);return np.where(a*b>0,2*a*b/np.where(np.abs(a+b)<1e-9,1,a+b),0)
    return (2*w**3-3*w*w+1)*P[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*P[i+1]+(w**3-w*w)*h*m(i+1)
import tehri as _tm;_tm.K=KM;K=KM
# ---------- A : hook ----------
FULL=dict(dam=840,lake=828)
def A(t):
    k=((0,346,398,96,150,150,1250,520),(2.2,348,400,82,92,72,1250,560),(5.3,350,402,72,66,34,1300,640),(6.8,350,398,72,84,60,1250,560),(8.6,349,392,68,96,74,1250,540))
    if t<5.45:f,c,v=real(t,FULL,*k)
    else:u=S(t,5.45,6.75);f,c,v=real(t,dict(dam=round(mix(840,626,u)/4)*4 if u<1 else 0,lake=round(mix(828,630,S(t,5.45,6.5))/4)*4 if u<1 else 0),*k)
    if t<6.6:stones(c,v,840 if t<5.45 else round(mix(840,626,S(t,5.45,6.75))/4)*4)
    flow3(c,v,BHA,t,1,a=0 if t>6.7 else iy(446));hl(c,"INDIA'S TALLEST DAM",106,t,.05,1.62,CYN,y=280);label2(c,'NOT A|CONCRETE WALL!',142,W/2,300,t,1.72,3.35,RE);label2(c,'A MOUNTAIN OF|SOIL + ROCK',134,W/2,300,t,3.5,5.4,YE);label2(c,'BUILT IN A|FLOWING RIVER?',138,W/2,300,t,5.7,8.55,CYN);return f,c
# ---------- B : where, how tall ----------
def B_(t):
    if t<11.4:
        cam=dive(t,8.75,11.4,(80.5,22.5),TEH,36,560,(0,30),(0,-3),1.02);f=paint(cam,[BA],fog=.3);c=ctx(f);a=1-S(t,10.6,11.2)*.7;area(c,cam,B['INDIA'],YE,.05*a,6,1);area(c,cam,B['UTTARAKHAND'],OG,.30*a,6,1);x,y,_=cam(*TEH);pin(c,x,y,1.5*pop(t,9.2));hl(c,'TEHRI DAM',164,t,8.85,10.3,OG,y=290);hl(c,'UTTARAKHAND',138,t,10.4,11.4,YE,y=290);return f,c
    cam=K(t,(11.4,590,230,430,1250,600,22),(14,635,190,320,1250,700,14),(17.4,640,175,300,1250,730,6));f,c,v,P=model(t,260,232,cam);section(c,P,260,260);b,a_=P(XC,0),P(XC,260);X0=700
    path(c,[P(XC+4,260),P(X0+60,260)]);c.set_dash((16,14));c.set_line_width(5);rgb(c,WH,.85*S(t,11.5,12));c.stroke();c.set_dash([]);dim(c,P(X0-60,0),P(X0-60,260),S(t,11.6,12.8),YE);hl(c,'260 METRES',170,t,11.9,14.0,YE,y=280);s=(P(0,0)[1]-P(0,73)[1])
    for i in range(3):
        q=pop(t,14.15+.42*i)
        if q>0:x,y=P(X0,73*i);qutub(c,x,y-(1-min(1,q))*300,s,min(1,q))
    label2(c,'OVER 3 TIMES|QUTUB MINAR!',138,W/2,300,t,14.5,17.2,OG);return f,c
# ---------- C : four tunnels ----------
_rt=np.random.default_rng(41);_RK=cv2.GaussianBlur(np.tile(_rt.normal(size=(256,512)).astype(np.float32),(3,3)),(0,0),5)[256:512,512:1024];_RK/=_RK.std();_RF=cv2.GaussianBlur(np.tile(_rt.normal(size=(256,512)).astype(np.float32),(3,3)),(0,0),1.3)[256:512,512:1024];_RF/=_RF.std();_BM=.62*_RK+.45*_RF;_GX=np.roll(_BM,-2,1)-np.roll(_BM,2,1);_GY=np.roll(_BM,-2,0)-np.roll(_BM,2,0)
class TV:                                                         # view inside the tunnel: x = sideways, y = along it, z = height, metres
    def __init__(s,cy,cz,f,hor):s.cy_,s.cz,s.f,s.hor=cy,cz,f,hor;s.cx=cy
    def __call__(s,x,y,up=0,h=0):                                 # trucks are built along x, so x runs along the tunnel here
        d=x-s.cy_
        return None if d<.6 else (W/2+y/d*s.f,s.hor-(h*.42-s.cz)*s.f/d,d)
def tunnel_in(t):
    R=5.5;cy=t*5.2;cz=-1.2;F_=900.;hor=980;Y,X=np.mgrid[0:H:2,0:W:2].astype(np.float32);dx=(X-W/2)/F_;dz=-(Y-hor)/F_;A_=dx*dx+dz*dz;B_2=2*cz*dz;C_=cz*cz-R*R;d=(-B_2+np.sqrt(np.maximum(B_2*B_2-4*A_*C_,0)))/np.maximum(2*A_,1e-5);fl=-3.9;df=np.where(dz<-1e-4,(fl-cz)/np.minimum(dz,-1e-4),1e9);isf=df<d;d=np.minimum(np.minimum(d,df),160)
    x=dx*d;z=cz+dz*d;yy=cy+d;an=np.arctan2(z,x);u_x=np.where(isf,(x+60)*13,an*81.49+300).astype(np.float32)%511;u_y=((yy*13)%255).astype(np.float32);sm=lambda M_:cv2.remap(M_,u_x,u_y,cv2.INTER_LINEAR);lod=np.exp(-d/16);b_=sm(_BM)*lod;gx=sm(_GX)*lod*np.where(isf,1.,.30);gy=sm(_GY)*lod*np.where(isf,1.,.30)
    lx=0.;L_=np.zeros_like(d);k0=math.floor(cy/7.)
    for k in range(k0,k0+12):                                     # lamps on both walls
        for s_ in(-1,1):
            ax,az,ay=s_*4.3,2.6,k*7.+3;q=(x-ax)**2+(z-az)**2+(yy-ay)**2;nx_=np.where(isf,0,-x/R);nz_=np.where(isf,1,-z/R);L_+=np.clip((nx_*(ax-x)+nz_*(az-z))/np.sqrt(q+.1)+.35+.22*gx*s_-.18*gy,0,2)*7.5/(q+3.)
    jn=np.abs((yy%3.)-1.5)>1.44;an_=np.where(isf,0,np.exp(-((z+3.0)/.5)**2));L_=L_*(1+np.where(isf,.16,.07)*b_)*np.where(jn&~isf&(d<60),.55,1.)+.035;col=np.where(isf[...,None],np.float32([88,106,126]),np.float32([128,146,160])*(1-.35*an_)[...,None]);m=col*np.minimum(L_,2.3)[...,None]*np.float32([.80,.97,1.18]);fg=np.exp(-d/62)[...,None];m=m*fg+np.float32([190,226,250])*(1-fg);pud=isf&(cv2.remap(_RK,(((x+60)*5)%511).astype(np.float32),((yy*5)%255).astype(np.float32),cv2.INTER_LINEAR)>1.25);m[pud]=m[pud]*.55+np.float32([120,120,110])*.4
    f=np.empty((H,W,4),np.uint8);f[...,3]=255;f[...,:3]=cv2.resize(m.clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR);c=ctx(f);v=TV(cy,cz,F_,hor)
    for k in range(k0+11,k0-1,-1):
        for s_ in(-1,1):
            p=v(k*7.+3,s_*4.3,0,2.6/.42)
            if p:r=clip(.9*F_/p[2],5,260);G=C.RadialGradient(p[0],p[1],1,p[0],p[1],r);G.add_color_stop_rgba(0,1,1,.92,1);G.add_color_stop_rgba(.13,1,.93,.7,.85);G.add_color_stop_rgba(.4,1,.75,.4,.22);G.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(G);c.new_path();c.arc(p[0],p[1],r,0,7);c.fill()
    for x0,lat,q in((34+(t-21.8)*-1.2,-1.7,.62),(17.5+(t-21.8)*-.9,1.9,.62)):          # trucks driving out towards us
        X_=cy+x0;c.save();p=v(X_-4.4,lat,0,fl/.42);g_=(lambda e:(c.save(),c.translate(e[0],e[1]),c.scale(1,.25),c.new_path(),c.arc(0,0,3.*F_/e[2],0,7),c.restore(),rgb(c,(0,0,0),.45),c.fill()))(v(X_,lat,0,fl/.42));[bx(c,v,X_+e*q,X_+(e+2.6)*q,lat+s_*2.0*q-.5*q,lat+s_*2.0*q+.5*q,fl/.42,fl/.42+5*q,(44,44,50)) for e in(4,-1,-6.4) for s_ in(-1,1)];truck3(c,v,X_,lat,fl/.42,-1,(150,140,128),q,wh=0)
        for zz,cc in((((-2.0,7),(2.0,7),(1.9,10.2),(-1.9,10.2)),(60,96,120)),(((-1.3,3.8),(1.3,3.8),(1.3,5.6),(-1.3,5.6)),(50,50,56))):path(c,[v(X_-7.02*q,lat+a_*q,0,fl/.42+b_*q)[:2] for a_,b_ in zz],True);rgb(c,cc,1);c.fill()
        c.restore()
        for s_ in(-1,1):
            p=v(X_-7.05*q,lat+s_*1.05,0,fl/.42+5*q);r=1.5*F_/p[2];G=C.RadialGradient(p[0],p[1],1,p[0],p[1],r);G.add_color_stop_rgba(0,1,1,.95,1);G.add_color_stop_rgba(.2,1,1,.8,.7);G.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(G);c.new_path();c.arc(p[0],p[1],r,0,7);c.fill()
    D_=11.5;R_=5.4*F_/D_;yc=hor+cz*F_/D_;u_=S(t,22.1,22.8);c.new_path();c.arc(W/2,yc,R_,-math.pi/2,-math.pi/2+6.2832*max(.01,u_));c.set_line_width(9);c.set_dash((26,18));rgb(c,YE,.9*u_);c.stroke();c.set_dash([]);dim(c,(W/2-R_,yc),(W/2+R_,yc),S(t,22.4,23.2),YE);return f,c
def Cc(t):
    if t<21.8:
        f,c,v=real(t,{},(17.2,350,390,62,150,110,1250,520),(19.6,352,402,72,140,104,1250,480),(21.8,352,404,80,132,112,1250,430));flow3(c,v,BHA,t);tunnels(c,v,t,S(t,20.35,21.8));hl(c,'STEP 1',190,t,17.35,18.3,OG,y=270);label2(c,'GIVE THE RIVER|A NEW PATH',132,W/2,300,t,18.4,20.3,CYN);label2(c,'THROUGH THE|MOUNTAIN!',138,W/2,300,t,20.45,21.8,YE);return f,c
    f,c=tunnel_in(t);hl(c,'4 HUGE TUNNELS',132,t,21.9,24.1,YE,y=270);hl(c,'11 METRES WIDE',116,t,22.6,24.1,CYN,y=430);return f,c
def Dd(t):
    q=S(t,24.4,25.8);f,c,v=real(t,dict(cof=round(mix(632,700,q)),dry=S(t,26.6,29.0)),(24.1,349,392,80,112,86,1250,480),(26.4,350,396,77,112,88,1250,470),(28.6,350,402,74,104,82,1250,470),(30.9,350,408,72,86,60,1250,500))
    fl=S(t,26.0,26.5);flow3(c,v,BHA,t,1,a=0,b=iy(368));flow3(c,v,BHA,t,1-S(t,26.6,27.6),a=iy(376),b=iy(452));flow3(c,v,BHA,t,1,a=iy(455));tunnels(c,v,t,1.,fl,1-.45*S(t,28.6,29.2))
    hl(c,'STEP 2',190,t,24.25,24.95,OG,y=270);hl(c,'A SMALL DAM FIRST',112,t,25.05,26.4,YE,y=270);label2(c,'RIVER GOES INTO|THE TUNNELS',126,W/2,300,t,26.5,28.45,CYN);hl(c,'DAM SITE IS DRY!',124,t,28.65,30.8,OG,y=280);return f,c
# ---------- E : clay and rock ----------
def Ee(t):
    hr=mix(8,250,clip((t-36.2)/3.7)**.92);hc=mix(8,112,S(t,31.2,34.2));hc=max(hc,min(260,hr+mix(60,10,S(t,36.2,39.9)))) if t>36.2 else hc;wl=min(78,hc-10)*S(t,34.3,35.2)*(1-S(t,36.0,36.3))
    cam=K(t,(30.8,560,190,250,1300,560,30),(33.0,552,170,220,1300,600,24),(35.9,535,150,235,1300,640,-16),(37.4,550,190,300,1300,620,-24),(40.2,555,250,560,1300,560,-14));f,c,v,P=model(t,hr if t>36.2 else 0,0,cam)
    cw=lambda z:2.6+(260-z)*.18;co=lambda z:XC-(260-z)*.05
    if t<=36.25:                                                  # clay wall as a real block going back to the hill
        yb=MY+44;q=lambda P_,col:(lambda S_:all(S_) and (path(c,[p[:2] for p in S_],True),rgb(c,col,1),c.fill()))([v(x,y,0,z) for x,y,z in P_])
        if wl>1:
            for x0,x1 in((co(0)-420,co(wl)-cw(wl)),):q([(x0,MY,wl),(x1,MY,wl),(x1,yb-6,wl),(x0,yb-6,wl)],(120,200,245));q([(x0,MY,0),(co(0)-cw(0),MY,0),(x1,MY,wl),(x0,MY,wl)],(40,140,226))
            for i in range(7):q0=co(0)-60-i*46+8*math.sin(t*3+i);p=v(q0,MY+8+9*(i%4),0,wl);p2=v(q0-14,MY+8+9*(i%4),0,wl);p and p2 and (path(c,[p[:2],p2[:2]]),c.set_line_width(5),rgb(c,WH,.75),c.stroke())
        sd=1 if v.cx>co(0) else -1;q([(co(0)+sd*cw(0),MY,0),(co(0)+sd*cw(0),yb,0),(co(hc)+sd*cw(hc),yb,hc),(co(hc)+sd*cw(hc),MY,hc)],(134,70,36))
        q([(co(hc)-cw(hc),MY,hc),(co(hc)+cw(hc),MY,hc),(co(hc)+cw(hc),yb,hc),(co(hc)-cw(hc),yb,hc)],(206,122,70))
        for i in range(3):y=MY+34-12*i;x=co(hc)+(cw(hc)-12)*math.sin(t*.9+i*2.1);truck3(c,v,x,y,hc,1 if math.cos(t*.9+i*2.1)>0 else -1,(150,84,44),1.05)
    if t>36.25 and hc>hr+2:                                       # clay standing above the rock
        yb=MY+44;q=lambda P_,col:(lambda S_:all(S_) and (path(c,[p[:2] for p in S_],True),rgb(c,col,1),c.fill()))([v(x,y,0,z) for x,y,z in P_]);sd=1 if v.cx>co(0) else -1
        q([(co(hr)+sd*cw(hr),MY,hr),(co(hr)+sd*cw(hr),yb,hr),(co(hc)+sd*cw(hc),yb,hc),(co(hc)+sd*cw(hc),MY,hc)],(134,70,36));q([(co(hc)-cw(hc),MY,hc),(co(hc)+cw(hc),MY,hc),(co(hc)+cw(hc),yb,hc),(co(hc)-cw(hc),yb,hc)],(206,122,70))
    section(c,P,hr if t>36.2 else 0,hc)
    if wl>50:
        for i in range(3):x=co(20+20*i)-cw(20+20*i);k=(t*2.2+i*.3)%1;a_,b_=P(x-46+12*k,14+20*i),P(x-14+12*k,14+20*i);arrow(c,a_,b_,WH,16,.95*(1-abs(k-.5)))
    if t>36.25:
        e0=(260-hr);L=[]
        for s_ in(-1,1):
            e=6+e0*(1.14 if s_<0 else .99);w=cw(hr)+8;n=3 if hr<150 else 2 if hr<215 else 0
            for i in range(n):
                for j,y in enumerate((MY+36,MY+14)):u=(i/n+t*.13+j*.17)%1;x=XC+s_*(w+(min(e,170)-w)*u);L.append((y,x,s_))
        L.sort(key=lambda a:-a[0]);[truck3(c,v,x,y,hr,-s_,q=1.25) for y,x,s_ in L]
        for i in range(70):                                       # rocks tumbling onto the pile
            a_=STO[i];s_=1 if i%2 else -1;u=(t*1.6+a_[0])%1;x=XC+s_*(cw(hr)+14+a_[1]*min(120,max(6,e0*.8)));p=v(x+s_*5*u,MY+6+34*a_[2],0,hr+15*(1-u)**.7*(1-u*u)+1)
            if p and hr<235:r=(1.1+1.7*a_[3])*v.f/p[2]*.6;path(c,[(p[0]+r*math.cos(k*1.26+u*6),p[1]+r*math.sin(k*1.26+u*6)) for k in range(5)],True);rgb(c,(172,162,150) if i%3 else (120,112,106),1);c.fill()
    hl(c,'STEP 3',190,t,31.05,32.3,OG,y=270);hl(c,'CLAY IN THE MIDDLE',108,t,32.75,34.5,OG,y=270);hl(c,'WATER CAN\'T PASS',118,t,34.7,36.2,CYN,y=270);label2(c,'ROCK ON|BOTH SIDES',146,W/2,300,t,36.4,38.4,YE);hl(c,'HOLDS IT ALL UP',122,t,38.5,40.05,YE,y=270);return f,c
def Ff(t):
    cam=K(t,(40.1,548,250,570,1300,560,-14),(41.6,542,290,790,1300,560,4),(43.5,542,280,770,1300,570,8),(44.5,552,196,70,1300,820,20),(46.2,552,193,60,1300,860,26));f,c,v,P=model(t,260,0,cam);section(c,P,260,260);sc=abs(P(XC+1,0)[0]-P(XC,0)[0])
    if t<43.8:
        a,b=P(XC-302,-22),P(XC+264,-22);dim(c,a,b,S(t,40.6,42.4),YE);label2(c,'MORE THAN 1 KM|WIDE AT THE BASE',122,W/2,300,t,40.9,43.5,YE)
    else:
        a,b=P(XC-6.25,264),P(XC+6.25,264);x=(a[0]+b[0])/2;k=S(t,43.9,44.5)
        yy=MY+34-9*(t-43.8);[truck3(c,v,XC+dx,y_,260,1,(200,200,204),.30,cc) for dx,y_,cc in((-2.6,MY+44-6*(t-43.8),(60,140,230)),(2.6,MY+22+0*(t),(235,70,60)),(-2.4,MY+20-6*(t-43.8),(250,250,250)))];dim(c,(a[0],a[1]-6*k),(b[0],b[1]-6*k),S(t,44.2,44.9),CYN);label2(c,'ONLY 25 METRES|AT THE TOP!',134,W/2,300,t,44.4,46.1,CYN)
    return f,c
# ---------- G : the lake fills ----------
def G(t):
    L=mix(640,828,S(t,47.6,50.4)**.8);f,c,v=real(t,dict(dam=840,lake=0 if t<47.6 else round(L/2)*2),(46.1,350,396,78,128,96,1250,470),(47.7,349,390,80,124,104,1250,480),(50.0,322,330,82,170,140,1250,470),(51.3,305,290,82,215,155,1250,440))
    if t<47.7:
        flow3(c,v,BHA,t,1-S(t,46.9,47.4),a=0,b=iy(364));tunnels(c,v,t,1.,1-S(t,46.8,47.2),1-S(t,47.3,47.7))
        for i in range(4):
            p=tp(v,*TUN[i][0],0,625);k=pop(t,46.5+.12*i)
            if p and k>.02:c.save();c.translate(p[0],p[1]);[(path(c,[(-30*k,-30*k*s),(30*k,30*k*s)]),c.set_line_width(26),rgb(c,WH,1),c.stroke_preserve(),c.set_line_width(15),rgb(c,(236,44,44),1),c.stroke()) for s in(-1,1)];c.restore()
    if 47.7<t<49.3:stones(c,v)
    hl(c,'TUNNELS CLOSED',130,t,46.25,47.9,RE,y=280);hl(c,'WATER RISES...',136,t,48.1,49.2,CYN,y=280);hl(c,'A HUGE LAKE!',154,t,49.3,51.1,CYN,y=280);return f,c
# ---------- H : electricity ----------
def pipe(c,P,w,col,edge=(60,62,74)):path(c,P);c.set_line_cap(0);c.set_line_join(1);c.set_line_width(w*1.4);rgb(c,edge,1);c.stroke_preserve();c.set_line_width(w);rgb(c,col,1);c.stroke()
def turbine(t):
    f=np.empty((H,W,4),np.uint8);k=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([66,48,38])*(1-k)+np.float32([40,30,28])*k)[:,None];f[...,3]=255;c=ctx(f);G=C.RadialGradient(W/2,760,30,W/2,900,900);G.add_color_stop_rgba(0,1,.86,.58,.55);G.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(G);c.paint()
    az=(t-54)*.55+.5;pt=math.radians(24);ca,sa,cp,sp=math.cos(az),math.sin(az),math.cos(pt),math.sin(pt);D=mix(15.5,13.2,clip((t-54.05)/1.5));Qd=[]
    def pr(p):x,y,z=p;a=x*ca+y*sa;b=-x*sa+y*ca;d=D+b*cp-z*sp;u=z*cp+b*sp;return W/2+a/d*1500,1150-u/d*1500,d
    Lx=np.float32([-.45,-.55,.70])
    def add(P,col,al=1.,amb=.42,sx=0.):
        a,b,e=[np.float32(P[i]) for i in(0,1,2)];n=np.cross(b-a,e-a);n=n/(np.linalg.norm(n)+1e-6);V=np.float32([sa*cp,-ca*cp,sp]);n=n if float(n@V)>0 else -n;g=max(0.,float(n@Lx));h=(Lx+V);h=h/np.linalg.norm(h);k=amb+.62*g;sc=max(0.,float(n@h))**26*.55+sx;Q=[pr(p) for p in P];Qd.append((sum(q[2] for q in Q)/len(Q),[q[:2] for q in Q],tuple(clip(w*k+255*sc,0,255) for w in col),al))
    def cyl(r0,r1,z0,z1,col,n=40,cap=None,al=1.):
        for i in range(n):
            a,b=i*6.2832/n,(i+1)*6.2832/n;add([(r0*math.cos(a),r0*math.sin(a),z0),(r0*math.cos(b),r0*math.sin(b),z0),(r1*math.cos(b),r1*math.sin(b),z1),(r1*math.cos(a),r1*math.sin(a),z1)],col,al)
            if cap:add([(0,0,z1),(r1*math.cos(a),r1*math.sin(a),z1),(r1*math.cos(b),r1*math.sin(b),z1)],cap,al)
    w=t*7.
    for i in range(15):                                           # curved blades
        g=[[None]*4 for _ in range(7)]
        for a in range(7):
            for b in range(4):u,h=a/6,b/3;r=mix(2.15,mix(.55,1.35,1-h),u);z=mix(.75,mix(.35,-1.55,1-h),u)*1.0 if 0 else mix(.95,-.25,1-h)-u*mix(.15,1.25,1-h);q=w+i*.4189-u*1.05+h*.10;g[a][b]=(r*math.cos(q),r*math.sin(q),z)
        for a in range(6):
            for b in range(3):add([g[a][b],g[a+1][b],g[a+1][b+1],g[a][b+1]],(236,196,110),1,.40)
    cyl(.35,1.15,.95,1.25,(190,198,212),30,(214,220,232));cyl(1.65,2.3,-1.0,-.35,(150,158,176),40);cyl(.42,.42,1.25,3.5,(206,212,224),24)
    for j in range(4):a=w+j*1.5708;add([(.43*math.cos(a),.43*math.sin(a),1.3),(.43*math.cos(a+.5),.43*math.sin(a+.5),1.3),(.43*math.cos(a+.5),.43*math.sin(a+.5),3.5),(.43*math.cos(a),.43*math.sin(a),3.5)],(240,120,50))
    cyl(2.5,2.5,3.3,5.2,(52,120,210),48,(70,146,236));cyl(2.6,2.6,3.2,3.45,(230,176,60),48);cyl(2.6,2.6,5.05,5.3,(230,176,60),48,(60,130,220));cyl(.7,.7,5.3,5.75,(230,176,60),28,(250,210,110))
    for i in range(16):a=i*.3927+.1;r=2.53;q_=.5+.5*math.sin(t*16-i*1.2);add([(r*math.cos(a),r*math.sin(a),3.75),(r*math.cos(a+.2),r*math.sin(a+.2),3.75),(r*math.cos(a+.2),r*math.sin(a+.2),4.8),(r*math.cos(a),r*math.sin(a),4.8)],(255,236,140),1,.55+.6*q_,.25*q_)
    n=52;m=14                                                     # spiral pipe full of water
    def sp_(i,j):u=i/n;rr=mix(1.28,.42,u);R0=2.45+rr;a=az*0+2.35+u*5.7;b=j*6.2832/m;return ((R0+rr*math.cos(b))*math.cos(a),(R0+rr*math.cos(b))*math.sin(a),.30+rr*math.sin(b))
    for i in range(n):
        for j in range(m):
            band=(i%13==0);st=(((i*.55-t*17)+j*2.9)%7)<2.4 and j%2;add([sp_(i,j),sp_(i+1,j),sp_(i+1,j+1),sp_(i,j+1)],(178,186,202) if band else ((104,190,248) if st else (52,150,236)),1. if band else .80,.50)
    a0=2.35;R0=2.45+1.28                                          # straight inlet
    for i in range(12):
        for j in range(m):
            b,b2=j*6.2832/m,(j+1)*6.2832/m;e=lambda s_,b:((R0+1.28*math.cos(b))*math.cos(a0)+s_*math.sin(a0),(R0+1.28*math.cos(b))*math.sin(a0)-s_*math.cos(a0),.30+1.28*math.sin(b));st=(((-i*1.1-t*17)+j*2.9)%7)<2.4 and j%2;add([e(i*.9,b),e(i*.9+.9,b),e(i*.9+.9,b2),e(i*.9,b2)],(178,186,202) if i%5==0 else ((104,190,248) if st else (52,150,236)),1. if i%5==0 else .8,.5)
    cyl(1.6,1.75,-3.6,-1.0,(52,150,236),36,al=.72)
    fl=[(-9,-9,-3.4),(9,-9,-3.4),(9,9,-3.4),(-9,9,-3.4)]
    Qd.sort(key=lambda q:-q[0])
    for d,P,col,al in Qd:path(c,P,True);rgb(c,tuple(int(q) for q in col),al);c.fill_preserve();c.set_line_width(1);rgb(c,tuple(int(q) for q in col),al*.7);c.stroke()
    for i in range(5):                                            # power leaving the generator
        a=(t*2.2+i/5)%1;x,y,d=pr((0,0,5.6));r=(60+330*a);c.save();c.translate(x,y);c.scale(1,.42);c.new_path();c.arc(0,0,r,0,7);c.restore();c.set_line_width(9*(1-a)+1);rgb(c,(255,228,100),(1-a)*.85);c.stroke()
    return f,c
VIL=np.random.default_rng(15).random((3000,3))
def Hh(t):
    if t<54.05:
        cam=K(t,(51.1,410,220,440,1250,560,-24),(52.6,500,170,360,1250,560,-10),(54.1,640,40,210,1250,640,10));f,c,v,P=model(t,260,232,cam,river=(XC+262,MW));section(c,P,260,260);xl=XC-(6.25+(260-232)*1.14);path(c,[P(0,232),P(xl,232),P(XC-302,0),P(0,0)],True);G=C.LinearGradient(*P(0,232),*P(0,0));G.add_color_stop_rgba(0,.20,.66,.94,.93);G.add_color_stop_rgba(1,.07,.34,.66,.97);c.set_source(G);c.fill()
        R=[P(XC-330,24),P(XC-300,-26),P(XC-150,-62),P(XC+62,-86)];R2=[P(XC+118,-92),P(XC+230,-60),P(XC+300,-8)];u=S(t,51.5,53.2);pipe(c,part(R,max(.03,u)),30,(46,146,232));pipe(c,part(R2,max(.03,S(t,53.0,53.8))),30,(46,146,232))
        c.set_dash((14,34),-t*420);path(c,part(R,max(.03,u)));c.set_line_width(7);rgb(c,WH,.9);c.stroke();c.set_dash([]);x,y=P(XC+90,-90);sc=abs(P(XC+1,0)[0]-P(XC,0)[0]);q=pop(t,52.5)
        if q>.02:
            w,h_=62*sc*q,54*sc*q;yb=y+20*sc*q;c.new_path();c.move_to(x-w,yb);c.line_to(x-w,yb-h_*.62);c.curve_to(x-w*.8,yb-h_*1.25,x+w*.8,yb-h_*1.25,x+w,yb-h_*.62);c.line_to(x+w,yb);c.close_path();G=C.LinearGradient(0,yb-h_*1.1,0,yb);G.add_color_stop_rgb(0,.72,.56,.36);G.add_color_stop_rgb(.55,1,.90,.68);G.add_color_stop_rgb(1,.80,.70,.56);c.set_source(G);c.fill_preserve();c.set_line_width(5*sc);rgb(c,(92,84,82),1);c.stroke()
            for k in range(4):
                X_=x+(-1.5+k)*w*.46;r=w*.17
                for yy,rr,hh,cc in((yb,1.15,h_*.10,(120,126,140)),(yb-h_*.10,1.,h_*.34,(40,120,206)),(yb-h_*.44,.62,h_*.10,(236,180,60))):
                    G=C.LinearGradient(X_-r*rr,0,X_+r*rr,0);[G.add_color_stop_rgb(o,*[min(1,q_/255*m) for q_ in cc]) for o,m in((0,.55),(.35,1.25),(1,.5))];c.set_source(G);c.rectangle(X_-r*rr,yy-hh,2*r*rr,hh);c.fill();c.save();c.translate(X_,yy-hh);c.scale(1,.26);c.new_path();c.arc(0,0,r*rr,0,7);c.restore();rgb(c,mulc(cc,1.15),1);c.fill()
                G=C.RadialGradient(X_,yb-h_*.92,1,X_,yb-h_*.92,w*.32);G.add_color_stop_rgba(0,1,.98,.85,.9);G.add_color_stop_rgba(1,1,.9,.6,0);c.set_source(G);c.new_path();c.arc(X_,yb-h_*.92,w*.32,0,7);c.fill()
        hl(c,'LAKE WATER',140,t,51.25,52.4,CYN,y=270);label2(c,'HIDDEN|POWER HOUSE!',142,W/2,300,t,52.55,54.05,YE);return f,c
    if t<55.6:f,c=turbine(t);hl(c,'SPINS THE TURBINES',108,t,54.15,55.6,CYN,y=230);return f,c
    f,c,v=real(t,FULL,(55.6,340,372,60,120,120,1250,560),(59.0,335,362,48,135,130,1250,540));c._s.flush();n=S(t,55.6,56.1);g=f[...,:3].astype(np.float32);g=g*(1-n)+(g*np.float32([.50,.30,.22])+np.float32([26,10,4]))*n;f[...,:3]=g.clip(0,255).astype(np.uint8);c=ctx(f)
    for i,a in enumerate(VIL):
        x=60+a[0]*640;y=60+a[1]*560;z=ZV[int(y),int(x)]
        if z<845 or z>1700 or (abs(math.sin(x*.05)+math.cos(y*.043))>1.0):continue
        p=tp(v,x,y,6);k=S(t,55.75+1.5*a[2],56.0+1.5*a[2])
        if not p or not(0<=p[0]<W and 0<=p[1]<H) or v.D[int(p[1]),int(p[0])]<p[2]/1.03-3:continue
        for j in range(4):
            X,Y=p[0]+(j%2*2-1)*900/p[2]*(.4+a[2]),p[1]+(j//2*2-1)*420/p[2]*(.4+a[1]);r=clip(1500/p[2],2,9);G=C.RadialGradient(X,Y,.3,X,Y,r*4);G.add_color_stop_rgba(0,1,.95,.70,k);G.add_color_stop_rgba(.2,1,.80,.40,.6*k);G.add_color_stop_rgba(1,1,.7,.3,0);c.set_source(G);c.new_path();c.arc(X,Y,r*4,0,7);c.fill()
    label2(c,'UP TO 1,000|MEGAWATTS!',156,W/2,310,t,56.85,58.95,YE);return f,c
# ---------- I : it becomes the Ganga ----------
def tag(c,cam,s,p,t,a,b=99,col=YE,q=66,h=150,dx=0):       # name tag on a stick
    k=pop(t,a)*(1-S(t,b-.2,b))
    if k<.03:return
    x,y,s_=cam(*p)
    if s_<=0 or not(-60<x<W+60 and 0<y<H+80):return
    su,w,hh=text(s,int(q),WH,XB)[:3];Y=y-h*k;path(c,[(x,y),(x+dx*k,Y)]);c.set_line_width(6);rgb(c,WH,.95);c.stroke();c.new_path();c.arc(x,y,13*k,0,7);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();X=clip(x+dx*k,w*.5+30,W-w*.5-30);c.save();c.translate(X,Y-34);c.scale(k,k);rr_(c,-w/2-20,-46,w+40,92,24);rgb(c,(14,22,38),.82);c.fill_preserve();c.set_line_width(5);rgb(c,col,1);c.stroke();c.set_source_surface(su,-w/2,-hh/2);c.paint();c.restore()
_D={}
def dev():
    if not _D:
        s=open(KIT+'scenes/h09.py').read().split('\n');s=[l for l in s if not l.startswith(('import size','G9=','from land3d','L3='))];i=next(k for k,l in enumerate(s) if l.startswith('CLD='));E=dict(globals());E['PN']=['gomukh','dev','hari','kanpur','sangam','kashi','patna','farakka','kolkata','sagar'];exec('\n'.join(s[:i]),E);E['L3']=dict(dev=E['land']('dev',.062));_D.update(E)
    return _D
def I(t):
    if t<60.75:f,c,v=real(t,FULL,(58.95,350,420,66,70,52,1250,600),(60.8,350,450,64,92,64,1250,560));stones(c,v);flow3(c,v,BHA,t,1,a=iy(446));hl(c,'THE BEST PART?',138,t,59.1,60.75,YE,y=280);return f,c
    E=dev();n='dev';v=E['v3'](n,t,(60.7,78.605,30.155,78,400,330,1300,250),(62.6,78.604,30.146,86,240,215,1350,180),(65.2,78.602,30.140,94,225,210,1350,170),(67.4,78.595,30.110,90,320,270,1300,230));f=v.draw(hz=(420,1100));c=ctx(f);D,R_=E['D'],E['R_'];ud=E['uof'](E['DEV']);i=int(np.searchsorted(D,ud));E['riv3'](c,n,v,R_[max(0,i-260):i+1],CYN,t)
    if t>62.3:E['riv3'](c,n,v,E['ALK'][:max(2,int(len(E['ALK'])*S(t,62.3,63.9)))],(255,170,60),t)
    if t>64.6:E['riv3'](c,n,v,R_[i:i+max(2,int(120*S(t,64.7,66.4)))],YE,t,w=30)
    E['tag3'](c,n,v,'Devprayag',E['DEV'],t,61.0,65.7,YE)
    for q,p,a in(('Bhagirathi',E['P_']('dev',4.4,2.7),62.4),('Alaknanda',E['P_']('dev',7.4,1.8),63.2)):
        P=v(*E['h3'](n,p),30)
        if P:lay(c,q,64,P[0]+(-90 if a<63 else -70),P[1]-60,t,a,65.7,0)
    hl(c,'AT DEVPRAYAG',134,t,61.0,62.3,CYN,y=270);hl(c,'2 RIVERS MEET',138,t,62.6,64.6,OG,y=270);hl(c,'AND IT IS CALLED',112,t,64.75,99,CYN,y=220);glow(c,'GANGA!',260,W/2,430,t,65.95,99,YE,-3);return f,c
CUT=[8.55,17.2,24.14,30.85,40.1,46.1,51.15,58.95]
SCN=[A,B_,Cc,Dd,Ee,Ff,G,Hh,I]
