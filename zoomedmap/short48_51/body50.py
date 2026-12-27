exec(open('/home/claude/t3dw.py').read());exec(open('/home/claude/lib44.py').read());exec(take(38,'snowf','sun'))
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,DAY],al=[1,lz(cam,12,18),lz(cam,16,26)],bg=(120,84,44),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
def tx(n,g,s):f=(cv2.imread(f'/home/claude/s48/m/{n}.png').astype(np.float32)/255)**g*255;m=f.mean(2,keepdims=True);return (m+(f-m)*s).clip(0,255).astype(np.uint8)
def smtx():                                              # clouds on the ridge painted over
    p='/home/claude/v50/smtx.png'
    if not os.path.exists(p):
        a=cv2.imread('/home/claude/s48/m/smo.png');m=(cv2.GaussianBlur(a.min(2),(0,0),2)>58).astype(np.uint8);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];m[(xx<600)|(yy<900)]=0;m=cv2.dilate(m,np.ones((13,13),np.uint8));k=cv2.GaussianBlur(m.astype(np.float32),(0,0),4)[...,None];g=np.roll(a,(-420,-160),(0,1));a=(a*(1-k)+g*k).astype(np.uint8);cv2.imwrite(p,a)
    f=(cv2.imread(p).astype(np.float32)/255)**.56*255;m=f.mean(2,keepdims=True);return (m+(f-m)*1.35).clip(0,255).astype(np.uint8)
def zz(n):z=np.maximum(0,np.load(f'/home/claude/s48/m/{n}.npy'));return cv2.GaussianBlur(z,(0,0),1.0)
SKY=((196,132,72),(236,216,190));SM=P3(cv2.GaussianBlur(zz('smoh'),(0,0),1.6),smtx(),.045,None,haze=(222,196,166),sky=SKY);SM2=P3(cv2.GaussianBlur(zz('smoh'),(0,0),4),smtx(),.036,None,haze=(222,196,166),sky=SKY);SC_=P3(zz('scoh'),tx('sco',.66,1.25),.050,None,haze=(222,200,178),sky=SKY)
def v3(E,t,k):q=E.view(*K(t,*k));f=q.draw(t,hz=(420,1100));return q,f,ctx(f)
# ---- continents that can move: satellite picture cut out along the coast
_L=uu([shape(x['geometry']).buffer(0) for x in json.load(open('/home/claude/s2/ne/ne_10m_land.json'))['features']]);_C={}
for x in json.load(open('/home/claude/s2/ne/ne_10m_admin_0_countries_lakes.json'))['features']:_C[x['properties']['ADM0_A3']]=x['geometry']
co=lambda k:shape(_C[k]).buffer(0);_sc=Pg([(-9,54.9),(-5.2,54.5),(-3.4,54.9),(-1.9,55.8),(1,61.5),(-9,61.5)])
PC={}
PC['N']=_L.intersection(Pg([(-170,72),(-170,52),(-130,48),(-125,30),(-116,22),(-97,14),(-83,8),(-79,22),(-75,26),(-50,44),(-50,60),(-60,64),(-75,72),(-60,82.5),(-130,80)])).buffer(.05)
PC['G']=co('GRL').intersection(bx(-75,58,-10,82)).buffer(.05);PC['S']=_L.intersection(_sc).buffer(.05);PC['E']=_L.intersection(Pg([(-11,35.9),(-5.6,35.95),(3,37.5),(11,37.8),(15,36),(28,35),(36,45),(48,46),(58,52),(62,68),(50,71),(28,72),(4,63),(1.5,58),(-11,58)])).difference(_sc).buffer(.05);PC['A']=_L.intersection(Pg([(-19,35.9),(-5.6,35.9),(10.5,37.6),(33,31),(43,12),(52,12),(40,-35),(15,-36),(-20,0)])).buffer(.05);PC['M']=_L.intersection(bx(-82,-56,-34,12.5)).difference(Pg([(-83,7),(-77.2,8.6),(-83,13)])).buffer(.05)
SPR={}
def spr(k):                                              # colour picture + mask in Mercator, 11 px per degree
    if k not in SPR:
        g=PC[k];b=g.bounds;S_=WO.S;x0,x1=int((b[0]-WO.L0)*S_)-3,int((b[2]-WO.L0)*S_)+3;y0,y1=int((WO.m0-my(min(b[3],83)))*S_)-3,int((WO.m0-my(b[1]))*S_)+3;x0=max(0,x0);y0=max(0,y0);p=WO.P[0][y0:y1,x0:x1];h,w=p.shape[:2];q=2 if w<1200 else 1;p=cv2.resize(p,None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC);m=np.zeros(p.shape[:2],np.uint8)
        for L in rings(g,.02):cv2.fillPoly(m,[np.int32([[(((x-WO.L0)*S_-x0)*q)*16,(((WO.m0-my(clip(y,-80,83)))*S_-y0)*q)*16] for x,y in L])],255,cv2.LINE_AA,4)
        SPR[k]=(p,m,WO.L0+x0/S_,WO.m0-y0/S_,S_*q)
    return SPR[k]
class Mv:                                                # where a piece is: shift and turn about its centre, in Mercator degrees
    def __init__(s,cx,cy,dx,dy,a):s.v=(cx,my(cy),dx,dy,math.radians(a))
    def pt(s,lo,la,u=1.):cx,cy,dx,dy,a=s.v;a*=u;x,y=lo-cx,my(la)-cy;return cx+dx*u+x*math.cos(a)-y*math.sin(a),cy+dy*u+x*math.sin(a)+y*math.cos(a)
PAN={'N':Mv(-95,45,0,0,0),'G':Mv(-42,70,-16,-12,-10),'S':Mv(-4,57,-38,3,-4),'E':Mv(15,50,-46,6,14),'A':Mv(0,20,-63,6,-26),'M':Mv(-60,-15,-29,10,-30)}
class V2:                                                # simple flat view in Mercator degrees
    def __init__(s,cx,cy,z):s.cx,s.cy,s.z=cx,my(cy),z
    def __call__(s,x,m):return W/2+(x-s.cx)*s.z,H*.47-(m-s.cy)*s.z
_oc=[None]
def ocean():
    if _oc[0] is None:
        n=sum(cv2.resize(np.random.default_rng(i).normal(0,1,(H//s,W//s)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for i,(s,w) in enumerate(((300,7),(110,5),(36,3))));y=np.linspace(0,1,H)[:,None,None];o=np.float32([150,88,30])*(1-y)+np.float32([128,70,22])*y+n[...,None];_oc[0]=np.dstack([o.clip(0,255).astype(np.uint8),np.full((H,W),255,np.uint8)])
    return np.ascontiguousarray(_oc[0].copy())
def world(v,U,off={},sh_=()):                                   # U = share of the Pangaea position for every piece
    f=ocean();a=f[...,:3].copy();M=np.zeros((H,W),np.uint8);W_=[]
    for k in ('M','A','E','G','N','S'):
        if k not in U:continue
        p,m,l0,m0,S_=spr(k);mv=PAN[k];u=U[k];ox,oy=off.get(k,(0,0));T=[]
        for i,j in((0,0),(200,0),(0,200)):lo=l0+i/S_;me=m0-j/S_;cx,cy,dx,dy,an=mv.v;an*=u;x,y=lo-cx,me-cy;T.append(v(cx+dx*u+x*math.cos(an)-y*math.sin(an)+ox,cy+dy*u+x*math.sin(an)+y*math.cos(an)+oy))
        A_=cv2.getAffineTransform(np.float32([(0,0),(200,0),(0,200)]),np.float32(T));W_.append((cv2.warpAffine(p,A_,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),cv2.warpAffine(m,A_,(W,H),flags=cv2.INTER_LINEAR),k))
    for _,m,_k in W_:M=cv2.max(M,m)
    XS=[]
    for ks,al in sh_:                                    # shallow seas between joined pieces become land
        if al<=.01:continue
        s4=(W//4,H//4);u_=[(cv2.resize(p,s4,interpolation=cv2.INTER_AREA),cv2.resize(m,s4,interpolation=cv2.INTER_AREA)) for p,m,k in W_ if k in ks];m4=np.zeros((H//4,W//4),np.uint8);c4=np.zeros((H//4,W//4,3),np.uint8)
        for p,m in u_:m4=cv2.max(m4,m);c4[m>127]=p[m>127]
        r=max(3,int(v.z*5.2/4));pd=r+4;q=cv2.copyMakeBorder(m4,pd,pd,pd,pd,cv2.BORDER_REPLICATE);q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(2*r+1,2*r+1)))[pd:-pd,pd:-pd];q=cv2.GaussianBlur(q,(0,0),1.6);w_=(m4>127).astype(np.float32);w_[c4.min(2)>150]=0;b_=lambda z:cv2.GaussianBlur(z,(0,0),r*1.1);fc=b_(c4.astype(np.float32)*w_[...,None])/(b_(w_)+1e-3)[...,None];nz=cv2.resize(np.random.default_rng(4).normal(0,1,(H//24,W//24)).astype(np.float32),s4,interpolation=cv2.INTER_CUBIC)[...,None];XS.append((cv2.resize((fc*1.02+nz*7).clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC),cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC),al))
    for _,q,al in XS:M=cv2.max(M,(q*al).astype(np.uint8))
    q=cv2.resize(M,(W//6,H//6),interpolation=cv2.INTER_AREA);g1=cv2.resize(cv2.GaussianBlur(q,(0,0),5),(W,H)).astype(np.float32)[...,None]/255;a=(a*(1-.62*g1)+np.float32([206,150,64])*.62*g1).astype(np.uint8)
    for p,m,al in XS:e=(m.astype(np.float32)/255*al)[...,None];a=(a*(1-e)+p*e).astype(np.uint8)
    for p,m,_k in W_:
        e=(m.astype(np.float32)/255)[...,None];a=(a*(1-e)+p*e).astype(np.uint8);ed_=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8));a=np.maximum(a,(ed_[...,None]*np.float32([.62,.70,.72])).astype(np.uint8))
    f[...,:3]=a;return f
def at(v,k,lo,la,u,off={}):x,y=PAN[k].pt(lo,la,u);ox,oy=off.get(k,(0,0));return v(x+ox,y+oy)
RA=[(-87,33.5),(-84,35.3),(-81.3,37.3),(-78.5,39.6),(-75.2,41.4),(-72.4,43.8),(-69.2,46),(-66,48.6),(-57.5,49.6)];RS=[(-5.4,56.2),(-4.6,57.2),(-4.4,58.2)];RN=[(6.6,60.2),(8.4,62),(13.6,65.6),(18,68.4)];RM=[(-9,30),(-7,31.2),(-4.6,32.6)]
RNG=[('G',(-24.5,72.5)),('G',(-27,69)),('E',(-8.2,54.3))]+[('N',p) for p in RA]+[('S',p) for p in RS]+[('E',p) for p in RN]+[('A',p) for p in RM]
def pk(c,x,y,q,al=1.):                                   # one mountain sign
    if q<=.02:return
    path(c,[(x-34*q,y+18*q),(x,y-44*q),(x+34*q,y+18*q)],True);rgb(c,(112,98,92),al);c.fill_preserve();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(5*q+1);rgb(c,WH,al);c.stroke();path(c,[(x,y-44*q),(x+34*q,y+18*q),(x+3*q,y+18*q)],True);rgb(c,(70,62,66),al);c.fill();path(c,[(x-13*q,y-20*q),(x,y-44*q),(x+13*q,y-20*q),(x+4*q,y-26*q),(x-3*q,y-18*q)],True);rgb(c,WH,al);c.fill()
def tag(c,s_,z,x,y,t,a,b=99):
    if a<t<b:w=text(s_,z,WH,XB)[1];lay(c,s_,z,clip(x,w/2+46,W-w/2-46),max(y,470),t,a,b,-3)
def A(t):
    if t<1.7:q,f,c=v3(SM,t,((0,700,900,165,575,560,1000,620),(1.7,660,850,150,575,560,1000,620)));lay(c,'America',170,W/2,440,t,.1,99,-3);lay(c,'the Appalachians',96,W/2,585,t,.35,99,-3);return f,c
    if t<3.4:q,f,c=v3(SC_,t,((1.7,900,1330,170,640,760,1050,700),(3.4,860,1250,160,640,740,1050,700)));lay(c,'Scotland',170,W/2,440,t,1.85,99,-3);lay(c,'the Highlands',96,W/2,585,t,2.1,99,-3);return f,c
    cam=zc(t,(3.4,-40,47,14,6,-2),(8.75,-41,47,12.6,4,0));f=pm(cam,.15);c=ctx(f);k=S(t,6.2,7.2)
    for i,p in enumerate(RA):x,y,_=cam(*p);pk(c,x,y,.95*pop(t,3.4+.04*i,.3))
    for i,p in enumerate(RS):x,y,_=cam(*p);pk(c,x,y,.95*pop(t,3.7+.04*i,.3))
    a,b=cam(-60,50.3),cam(-6.5,57.4);L=[(mix(a[0],b[0],s_/40),mix(a[1],b[1],s_/40)-150*math.sin(s_/40*math.pi)) for s_ in range(41)]
    if k>0:gline(c,part(L,k),YL,14,1)
    x,y,_=cam(-80,37);tag(c,'Appalachians',92,x,y+130,t,3.6);x,y,_=cam(-4,57);tag(c,'Highlands',92,x-40,y-130,t,3.9);glow(c,'The same range',142,W/2,330,t,6.4,7.95,YL);glow(c,'How?',230,W/2,330,t,8.05,8.75,WH);return f,c
def B(t):
    v=V2(mix(-58,-50,S(t,12.0,18)),mix(48,49,S(t,8.75,18)),mix(9.6,13.4,S(t,8.75,18)));d=mix(46,7,S(t,13.4,18.0));o={'E':(d,-6*d/46)};U={'N':1,'G':1,'S':1,'E':1};f=world(v,U,o,(('NGS',1),));c=ctx(f);k=S(t,13.4,14)
    sx,sy=at(v,'S',-4.5,57.3,1);x,y=at(v,'N',-98,42,1);tag(c,'North America',96,x,y,t,11.8,13.4);u=pop(t,11.05,.3)
    if u>.02:c.new_path();c.arc(sx,sy,(52+8*math.sin(t*6))*u,0,7);c.set_line_width(12);rgb(c,YL,1);c.stroke()
    tag(c,'Scotland',100,sx+20,sy-120,t,11.1,17.9);ex,ey=at(v,'E',28,55,1,o);tag(c,'other land',96,ex,ey+500,t,16.0,18.1);mx,my_=(sx+at(v,'E',5,55,1,o)[0])/2+10,sy+250;lay(c,'old ocean',96,clip(mx,300,840),my_+100,t,13.4,16.6,-3) if d>12 else 0
    if t>14.8:
        for s_ in(0,190,380):ex,ey=at(v,'E',2,53,1,o);arrow(c,(ex+230,ey-150+s_*.9),(ex+60,ey-150+s_*.9),(255,120,60),17,S(t,14.8,15.2)*(1-S(t,17.3,17.8)))
    if 9.1<t<11.05:lay(c,'400+ million',140,W/2,300,t,9.3,11.0,-3);lay(c,'years ago',110,W/2,430,t,9.5,11.0,-3)
    glow(c,'Slowly closing',150,W/2,330,t,14.8,17.0,WH);return f,c
def Cc(t):
    if t<21.4:
        v=V2(mix(-50,-49,S(t,18.1,21.4)),49,mix(13.4,15,S(t,18.1,21.4)));o={'E':(mix(7,0,S(t,18.1,18.9)),0)};f=world(v,{'N':1,'G':1,'S':1,'E':1},o,(('NGS',1),('NGSE',S(t,18.3,19.0))));c=ctx(f)
        for i,(k,p) in enumerate([r_ for r_ in RNG if r_[0]!='A']):x,y=at(v,k,*p,1,o);pk(c,x,y,1.55*pop(t,19.0+.07*i,.35))
        glow(c,'They crash',170,W/2,330,t,18.4,19.3,RE);glow(c,'Mountains rise',150,W/2,330,t,19.7,21.4,YL);return f,c
    f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([200,128,64])*(1-y)+np.float32([238,216,190])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;c=ctx(f);0;g=S(t,21.5,23.2)
    HI=[(-40,1500),(90,1290),(180,1350),(330,1010),(420,1130),(540,820),(640,1060),(760,930),(880,1200),(980,1120),(1120,1500)]
    def rg(L,y0,h,col,sn,al=1.):
        Q=[(x,y0-(1500-y_)*h) for x,y_ in L];path(c,Q+[(1130,y0+40),(-50,y0+40)],True);rgb(c,col,al);c.fill();
        for a,b,d in zip(Q,Q[1:],Q[2:]):
            if b[1]<a[1] and b[1]<d[1] and y0-b[1]>330:
                s1,s2=(a[0]-b[0])/(a[1]-b[1]+1e-6),(d[0]-b[0])/(d[1]-b[1]+1e-6);e=90*h;path(c,[(b[0]+s1*e,b[1]+e),b,(b[0]+s2*e,b[1]+e),(b[0]+s2*e*.4,b[1]+e*.7),(b[0],b[1]+e*1.05),(b[0]+s1*e*.4,b[1]+e*.7)],True);rgb(c,sn,al);c.fill()
    rg(HI,1700,1.12,(150,160,180),(240,244,250));O_=[(-40,1500),(60,1260),(200,1080),(290,1180),(420,900),(520,1040),(650,860),(770,1080),(880,980),(1000,1240),(1120,1500)];rg([(x,1500-(1500-y_)*g) for x,y_ in O_],1700,1.0,(108,84,72),(250,250,250));c.rectangle(0,1690,W,H);rgb(c,(74,104,60),1);c.fill();lay(c,'Himalayas today',92,W/2,640,t,23.4,99,-3);lay(c,'Our mountains then',88,W/2,1600,t,22.0,99,0);glow(c,'As tall as this?',145,W/2,330,t,22.9,25.06,YL);return f,c
def D(t):
    u=1-S(t,30.4,34.5);k=S(t,25.06,27.4);v=V2(mix(-50,-45,S(t,25,27.5))+mix(0,4,1-u),mix(47,34,S(t,25.06,27.6))+mix(0,8,1-u),mix(14,9.6,S(t,25.06,27.6))*mix(1,1.04,1-u));o={'A':(mix(34,0,k),mix(-22,0,k)),'M':(mix(20,0,k),mix(-40,0,k))} if t<27.6 else {};f=world(v,{q:u for q in 'NGSEAM'},o,(('NGSE',(1-S(t,30.6,31.8))*(1-S(t,26.2,27.4))),('NGSEAM',S(t,26.2,27.4)*(1-S(t,30.6,31.8)))));c=ctx(f)
    for i,(q,p) in enumerate(RNG):x,y=at(v,q,*p,u,o);pk(c,x,y,.95*(1 if q!='A' else pop(t,27.5,.3)))
    if 29.5<t<31.6:                                     # crack
        r=np.random.default_rng(3);a=at(v,'N',-76,24,u);b=at(v,'N',-52,52,u);e=(b[0]+90,b[1]-330);L=[]
        for s_ in range(25):q_=s_/24;x,y=(mix(a[0],b[0],q_/.6),mix(a[1],b[1],q_/.6)) if q_<.6 else (mix(b[0],e[0],(q_-.6)/.4),mix(b[1],e[1],(q_-.6)/.4));L.append((x+r.uniform(-22,22),y+r.uniform(-14,14)))
        gline(c,part(L,S(t,29.7,30.4)),(255,90,40),17,1-S(t,31.0,31.6))
    glow(c,'Pangaea',220,W/2,330,t,28.35,29.6,YL);glow(c,'It broke apart',150,W/2,330,t,29.8,31.3,RE);glow(c,'A new ocean',160,W/2,330,t,31.4,33.6,BL);x,y=v(-38,my(33));lay(c,'Atlantic',150,clip(x,300,780),y,t,33.8,99,-3);return f,c
def E_(t):
    cam=zc(t,(34.84,-34,45,9.4,4,-1),(40.63,-33,46,9.9,4,0));f=pm(cam,.15);c=ctx(f);AN=((36.0-.9,'Appalachians',RA,(-81,33),(60,150)),(37.45,'Scotland',RS,(-4,57),(-290,-10)),(38.35,'Norway',RN,(10,63),(-150,-150)),(39.7,'Morocco',RM,(-7,31),(-20,260)))
    for a,s_,R_,p,d in AN:
        for i,q in enumerate(R_):x,y,_=cam(*q);pk(c,x,y,(.9+.25*math.exp(-3*max(0,t-a))*math.sin(max(0,t-a)*12))*pop(t,a+.04*i,.3))
        x,y,_=cam(*p);tag(c,s_,100,x+d[0],y+d[1],t,a+.1)
    glow(c,'One range',175,W/2,330,t,35.3,37.2,WH);0;return f,c
def F(t):
    if t<43.3:
        f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([150,120,96])*(1-y)+np.float32([214,204,190])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;c=ctx(f);k=S(t,41.1,43.2)
        X=np.arange(-20,W+21,10);A0=np.interp(X,[-20,120,240,400,520,660,790,930,1100],[1500,1080,1240,820,1080,760,1060,960,1500]);A1=np.interp(X,[-20,120,240,400,520,660,790,930,1100],[1500,1300,1330,1210,1280,1190,1290,1300,1500]);A1=cv2.GaussianBlur(A1.astype(np.float32)[None],(0,0),9)[0];Y=A0*(1-k)+A1*k;Q=list(zip(X,Y));path(c,Q+[(W+20,1760),(-20,1760)],True);r_=lambda a,b:tuple(int(mix(p,q,k)) for p,q in zip(a,b));rgb(c,r_((118,100,92),(74,120,64)),1);c.fill();path(c,Q);c.set_line_width(12);rgb(c,r_((244,248,252),(120,170,96)),1);c.stroke();c.rectangle(0,1700,W,H);rgb(c,(70,100,58),1);c.fill();[cloud(c,x+24*math.sin(t+i),yy,q,.7) for i,(x,yy,q) in enumerate(((170,560,1.7),(560,500,2.0),(950,570,1.8)))];rain(c,t,-40,W+40,.9*(1-S(t,41.45,41.8)),560,1720);snowf(c,t,S(t,41.45,41.8)*(1-S(t,42.6,43.1)))
        if t>41.4:Q2=[(x,y+0) for x,y in Q];path(c,Q2);c.set_line_width(46);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(236,246,255),.9*S(t,41.45,41.9)*(1-S(t,42.4,43.1)));c.stroke()
        glow(c,'Rain + ice',180,W/2,300,t,41.1,43.3,(120,210,255));return f,c
    q,f,c=v3(SM2,t,((43.3,540,860,125,590,560,1000,640),(46.43,700,820,108,590,560,1000,640)));glow(c,'Soft + round',165,W/2,330,t,44.4,46.43,GR);return f,c
TR=smooth([(-68.92,45.9),(-67.6,46.8),(-66.6,47.9),(-65.0,48.8)],12);TR2=smooth([(-59.2,47.9),(-57.9,49.4),(-55.7,51.5)],10);TS=smooth([(-5.0,54.7),(-4.9,55.6),(-4.8,56.4),(-5.0,57.3),(-5.0,58.6)],10)
def G(t):
    cam=zc(t,(46.43,-66,46.5,58,16,-2),(50.6,-62.5,48.5,62,16,0),(51.9,-40,53,15,8,0),(53.98,-12,56.3,30,12,0));f=pm(cam,.2);c=ctx(f);L=P(cam,TR);u=S(t,48.6,50.9);dash(c,part(L,u),13,1,YL) if u>0 else 0;l2=[cam(*p) for p in((-65.0,48.8),(-59.2,47.9))];dash(c,part(l2,S(t,50.8,51.1)),7,.8);dash(c,part([cam(*p) for p in TR2],S(t,51.1,51.8)),13,1,YL)
    for p in((-70.6,44.6),(-69.2,46),(-66,48.6),(-57.5,49.6)):x,y,_=cam(*p);pk(c,x,y,1.3*min(1,cam.z/50))
    if t>51.6:a,b=part(L,1)[-1] if L else (0,0,0),cam(-5.0,54.7);a=cam(-55.6,51.6);dash(c,part([(mix(a[0],b[0],s_/30),mix(a[1],b[1],s_/30)-70*math.sin(s_/30*math.pi)) for s_ in range(31)],S(t,51.7,52.6)),7,.8);dash(c,part(P(cam,TS),S(t,52.6,53.7)),13,1,YL)
    if t<51.9:p=part(L,max(.002,u))[-1];man(c,p[0],p[1]-6,1.9*pop(t,47.6,.3)*(1-S(t,51.0,51.3))+.01,t)
    x,y,_=cam(-69.2,45.2);tag(c,'Maine',120,x,y+120,t,49.95,51.5);x,y,_=cam(-68,51);tag(c,'Canada',120,x,y-60,t,51.1,52.0);x,y,_=cam(-4.6,57);tag(c,'Scotland',120,x,y-230,t,52.85);glow(c,'A hiking trail',155,W/2,330,t,47.5,49.8,GR);lay(c,'International Appalachian Trail',58,W/2,450,t,47.9,49.8,-3);glow(c,'It continues!',155,W/2,330,t,52.3,53.98,YL);return f,c
@SC
def sail(c,t=0):
    c.translate(0,5*math.sin(t*3));path(c,[(-76,-6),(82,-12),(60,30),(-58,30)],True);rgb(c,(104,66,40),1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke()
    for x,h_ in((-30,120),(24,140)):path(c,[(x,-8),(x,-8-h_)]);c.set_line_width(6);rgb(c,(90,60,40),1);c.stroke();c.new_path();c.move_to(x-34,-20);c.curve_to(x-6,-40,x-6,-h_+30,x-26,-h_+6);c.line_to(x+30,-h_+6);c.curve_to(x+52,-h_+30,x+52,-40,x+34,-20);c.close_path();rgb(c,(250,246,234),1);c.fill_preserve();c.set_line_width(3);rgb(c,(150,140,120),1);c.stroke()
@SC
def cabin(c,t=0):
    c.save();c.scale(1,.14);c.new_path();c.arc(0,0,190,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();c.rectangle(-140,-140,280,140);rgb(c,(140,94,56),1);c.fill()
    for k in range(6):path(c,[(-146,-12-k*24),(146,-12-k*24)]);c.set_line_width(4);rgb(c,(94,60,34),1);c.stroke()
    path(c,[(-176,-134),(0,-250),(176,-134)],True);rgb(c,(92,74,62),1);c.fill();c.rectangle(74,-262,40,80);rgb(c,(130,122,118),1);c.fill();c.rectangle(-30,-96,58,96);rgb(c,(76,48,30),1);c.fill()
    for x in(-90,84):c.rectangle(x-26,-96,52,44);rgb(c,(255,214,120),1);c.fill();c.set_line_width(5);rgb(c,(80,52,32),1);c.rectangle(x-26,-96,52,44);c.stroke()
def I(t):
    if t<58.0:
        cam=zc(t,(53.98,-12,55.5,24,8,0),(55.9,-24,52,14,6,0),(58.0,-52,45,16,8,-1));f=pm(cam,.15);c=ctx(f);L=P(cam,smooth([(-4.8,55.8),(-8,55.3),(-20,53),(-40,47),(-58,41.5),(-72,38.8),(-75.6,38.9)],14));u=.93*S(t,55.6,58.0);dash(c,part(L,u),8,.9);p=part(L,max(.002,u))[-1]
        for p_ in RS+RA:x,y,_=cam(*p_);pk(c,x,y,.8)
        for k in range(3):q=part(L,max(.001,u-.11*k))[-1];sail(c,q[0],q[1],.80*pop(t,55.5+.1*k,.3),t+k)
        year(c,'1700s',470,t,54.35,56.0);glow(c,'They left Scotland',125,W/2,330,t,56.1,58.0,WH);return f,c
    if t<60.09:
        q,f,c=v3(SM,t,((58.0,620,880,150,580,560,1000,620),(60.09,600,840,140,580,560,1000,620)));g=C.LinearGradient(0,1380,0,H);g.add_color_stop_rgba(0,.20,.34,.16,0);g.add_color_stop_rgba(.12,.24,.38,.18,1);g.add_color_stop_rgba(1,.15,.26,.12,1);c.set_source(g);c.rectangle(0,1380,W,H);c.fill();cabin(c,360,1640,1.5*pop(t,58.2,.35),t);smoke(c,440,1270,t,.8,.7) if t>58.6 else 0
        for i,(x,cc,sk) in enumerate(((660,(70,110,170),0),(790,(190,80,70),1),(900,(220,180,90),0))):person(c,x,1700,(1.35,1.3,.95)[i]*pop(t,58.4+.1*i,.3),cc,(120,66,36),0,sk)
        glow(c,'New homes',180,W/2,330,t,58.5,60.0,YL);return f,c
    if t<62.1:
        cam=zc(t,(60.09,-40,48,13.4,4,0),(62.1,-42,47.5,12.4,4,0));f=pm(cam,.15);c=ctx(f);a,b=cam(-6,57),cam(-76,39.5);L=[(mix(a[0],b[0],s_/40),mix(a[1],b[1],s_/40)-190*math.sin(s_/40*math.pi)) for s_ in range(41)];stream(c,L,t,YL,18,1,S(t,60.15,61.3),300)
        for p_ in RS+RA:x,y,_=cam(*p_);pk(c,x,y,.95)
        glow(c,'A whole ocean',150,W/2,330,t,60.3,62.0,BL);return f,c
    q,f,c=v3(SM,t,((62.1,800,960,190,580,560,1000,640),(64.9,660,860,150,580,560,1000,640)));glow(c,'The same mountains',122,W/2,330,t,62.35,99,YL);return f,c
CUT=[1.7,3.4,8.75,18.1,21.4,25.06,34.84,40.63,43.3,46.43,53.98,58.0,60.09,62.1]
SCN=[A,A,A,B,Cc,Cc,D,E_,F,F,G,I,I,I,I]
