exec(open('/home/claude/lib56.py').read().split("base=M3();earth(base)")[0])
YM=-24.;TA,TB,TR_=(-15.5,YM-1.6),(12.2,YM+1.9),1.55                  # mine passage: low end, high end, half height
OA,OB,OR=(-52.,YM-1.5),(-19.2,YM-1.5),1.9                         # old flooded mine
XS,XL=9.4,6.3                                                     # small hole, big hole
def tr3(m,x,z,h=4,seed=0,col=(70,112,56)):
    r=np.random.default_rng(seed);m.tube((x,0,z),(x,h*.45,z),.16,.10,(96,72,48),n=7)
    for i in range(5):a=r.random()*6.28;m.ball((x+.55*math.cos(a)*(i>0),h*(.55+.09*i),z+.5*math.sin(a)*(i>0)),h*(.24-.02*i),tuple(int(v*(.85+.3*r.random())) for v in col),0,n=8)
def farmland(m,seed=4):
    m.box(-120,120,-.12,0,-9,0,(112,150,70),4,1.6);r=np.random.default_rng(seed);C_=((126,158,72),(178,164,92),(96,142,62),(150,170,84),(196,176,110))
    for i in range(14):
        for j in range(9):x0=-120+i*17.;z0=-9-j*14.;m.box(x0,x0+16.6,-.12,0,z0-13.6,z0,C_[int(r.integers(5))],4,1.4)
    m.box(-120,120,-.14,-.02,-140,-9,(90,120,60),4,2.)
    for i in range(46):
        x,z=r.random()*180-90,-14-r.random()*70;tr3(m,x,z,3.5+3*r.random(),i)
    for i in range(80):m.ball((r.random()*260-130,0,-110-25*r.random()),6+6*r.random(),(70,104,60),0,n=8,sy=.7)
    # barn, silo, house, fence
    m.box(-17,-8,0,4.2,-24,-17,(170,52,44),4,1.);m.quad((-17.4,4.1,-16.8),(-7.6,4.1,-16.8),(-7.6,7.4,-20.5),(-17.4,7.4,-20.5),(210,206,198),4,1.);m.quad((-7.6,4.1,-24.2),(-17.4,4.1,-24.2),(-17.4,7.4,-20.5),(-7.6,7.4,-20.5),(210,206,198),4,1.);m.add([(-8,4.1,-17),(-8,4.1,-24),(-8,7.3,-20.5)],(1,0,0),(160,46,40),4,1.)
    m.box(-13.9,-11.1,0,3.,-17,-16.95,(240,236,228),0);m.tube((-20,0,-20),(-20,8,-20),1.5,1.5,(206,206,200),4,1.,n=18);m.ball((-20,8,-20),1.5,(150,160,170),0,sy=.8,n=14)
    for x in range(-60,62,3):m.box(x-.06,x+.06,0,1.1,-7.06,-6.94,(214,204,184),0)
    for y in(.5,.95):m.box(-60,60,y-.04,y+.04,-7.02,-6.98,(214,204,184),0)
    for i,(x,z) in enumerate(((-26,-12),(-30,-10.5),(27,-11),(31,-13),(-34,-13))):
        m.box(x-.8,x+.8,.7,1.5,z-.35,z+.35,(240,238,232) if i%2 else (60,44,36),0);m.box(x+.8,x+1.25,1.1,1.6,z-.2,z+.2,(60,44,36),0);[m.box(x+a-.08,x+a+.08,0,.7,z+b-.08,z+b+.08,(50,40,36),0) for a in(-.65,.65) for b in(-.25,.25)]
def slope(m,a,b,r,col=(66,62,64),z=-3.2,n=1):                 # passage with a flat back, seen in the cut
    dx=(b[1]-a[1])/(b[0]-a[0]);N=26;X=np.linspace(a[0]-r*.995,b[0]+r*.995,N)
    lo=[bot(x,a,b,r) for x in X];hi=[top(x,a,b,r) for x in X]
    for i in range(N-1):
        p,q=X[i],X[i+1];m.quad((p,lo[i],0),(q,lo[i+1],0),(q,lo[i+1],z),(p,lo[i],z),tuple(int(v*1.15) for v in col),1,.7);m.quad((p,hi[i],0),(q,hi[i+1],0),(q,hi[i+1],z),(p,hi[i],z),col,1,.7);m.quad((p,lo[i]-.05,z),(q,lo[i+1]-.05,z),(q,hi[i+1]+.05,z),(p,hi[i]+.05,z),col,1,.8)
def _o(x,a,b,r):
    x0=clip(x,a[0],b[0]);k=abs(x-x0);return a[1]+(b[1]-a[1])*(x0-a[0])/(b[0]-a[0]),math.sqrt(max(0,r*r-k*k))
def bot(x,a=TA,b=TB,r=TR_):y,h=_o(x,a,b,r);return y-h
def top(x,a=TA,b=TB,r=TR_):y,h=_o(x,a,b,r);return y+h
def fillw(w,wl,a=TA,b=TB,r=TR_,x0=None,x1=None,z=-3.1,t=0,al=(40,120,190)):   # water up to level wl
    X=np.linspace(max(a[0]-r,x0 if x0 is not None else -1e9),min(b[0]+r,x1 if x1 is not None else 1e9),90)
    for p,q in zip(X,X[1:]):
        lp_,lq=bot(p,a,b,r),bot(q,a,b,r);f=lambda x,l:max(l,min(wl+.05*math.sin(x*1.7+t*3)+.03*math.sin(x*3.1-t*4),top(x,a,b,r)));hp,hq=f(p,lp_),f(q,lq)
        if hp-lp_<.01 and hq-lq<.01:continue
        w.quad((p,lp_,-.03),(q,lq,-.03),(q,hq,-.03),(p,hp,-.03),al,5,1.);w.quad((p,hp,-.03),(q,hq,-.03),(q,hq,z),(p,hp,z),tuple(min(255,int(v*1.35)) for v in al),5,1.)
def rig(m,x,z=-1.,big=0,rot=0,q=1.):                           # drilling truck
    m.box(x+1.2,x+8.,.8,1.3,z-1.2,z+1.2,(220,150,40) if not big else (60,110,180),0);m.box(x+6.2,x+8.4,1.3,3.1,z-1.15,z+1.15,(230,230,226),0);m.box(x+8.35,x+8.45,1.9,2.9,z-1.,z+1.,(70,100,130),0)
    for a in(2.,3.2,7.):[m.tube((x+a,.55,z+s_*1.25-.15),(x+a,.55,z+s_*1.25+.15),.55,.55,(26,26,28),n=14) for s_ in(-1,1)]
    H_t=10. if not big else 12.
    for a in(-.45,.45):
        for b in(-.45,.45):m.tube((x+a,0,z+b),(x+a*.8,H_t,z+b*.8),.07,.06,(210,60,44),n=6)
    for k in range(int(H_t/1.2)):
        y=k*1.2;m.tube((x-.45,y,z+.45),(x+.45,y+1.2,z+.45),.035,.035,(210,60,44),n=5);m.tube((x+.45,y,z+.45),(x+.45,y+1.2,z-.45),.035,.035,(210,60,44),n=5)
    m.box(x-.6,x+.6,H_t,H_t+.3,z-.6,z+.6,(60,60,66),0)
def pipe(m,x,y0,y1,r=.13,rot=0,z=-.45,bit=1,col=(176,180,188)):
    m.tube((x,y0,z),(x,y1,z),r,r,col,0,n=12)
    for y in np.arange(math.ceil(y0/2.4)*2.4,y1,2.4):m.tube((x,y-.12,z),(x,y+.12,z),r*1.35,r*1.35,(120,124,132),0,n=12)
    if bit:
        m.tube((x,y0-.35,z),(x,y0,z),r*1.1,r*2.,(220,170,60),0,n=12)
        for k in range(4):a=rot+k*1.57;m.ball((x+r*1.7*math.cos(a),y0-.15,z+r*1.7*math.sin(a)),r*.5,(240,200,90),0,n=6)
def bore(m,x,y0,r,y1=0.):                                      # drilled hole seen in the cut
    t=np.linspace(0,math.pi,9);X=x+r*np.cos(t);Z=-1.6*r*np.sin(t)-.02
    for i in range(8):m.quad((X[i],y0,Z[i]),(X[i+1],y0,Z[i+1]),(X[i+1],y1,Z[i+1]),(X[i],y1,Z[i]),(84,66,54),1,.6)
    return ((x,(y0+y1)/2,r,(y1-y0)/2),.03,1)
def miner(m,x,t,i=0,face=-1,kneel=1,arm=.2,z=None,q=1.0,walk=0,y=None,col=None):
    z=-1.1-.55*(i%3) if z is None else z;m.join(man3(t,i,walk,col=col or ((40,74,130),(60,90,70),(120,70,50))[i%3],hat=(246,206,50),kneel=kneel,arm=arm,lamp=1,leg=(40,44,58)),x,(bot(x)+.02) if y is None else y,z,ry=0 if face>0 else math.pi,q=q)
XM=[3.6,4.5,5.4,7.3,8.2,10.2,11.,11.7,12.4]
def nine(m,t,up=0,**k):
    for i,x in enumerate(XM):miner(m,x+.03*math.sin(t*1.3+i*2),t,i,face=-1 if i%4 else 1,arm=.15+.12*math.sin(t*1.1+i),**k)
def cage(m,x,y,man=0,t=0,z=-.75):
    c=(240,196,50)
    for yy in(0,.8,1.6,2.35):m.tube((x,y+yy,z),(x,y+yy+.07,z),.46,.46,c,0,n=16,cap=yy in(0,2.35))
    for k in range(10):a=k*.628;m.tube((x+.45*math.cos(a),y,z+.45*math.sin(a)),(x+.45*math.cos(a),y+2.4,z+.45*math.sin(a)),.025,.025,c,0,n=5)
    m.tube((x,y+2.4,z),(x,y+2.8,z),.40,.05,c,0,n=12)
    if man:miner(m,x-.02,t,man,1,0,0.,z=z,y=y+.08,q=1.12)
def cable(m,x,y0,y1,z=-.75):m.tube((x,y0,z),(x,y1,z),.035,.035,(30,30,34),0,n=6)
COAL=dict(sun=(.3,.8,.6))
FLD=M3();FLD.quad((-120,-60,0),(120,-60,0),(120,-.12,0),(-120,-.12,0),(132,104,78),1,2.2);farmland(FLD)
FLD.quad((-60,-34,-3.6),(60,-34,-3.6),(60,-.5,-3.6),(-60,-.5,-3.6),(60,50,44),1,1.);G3.keep('farm',FLD)
MN=M3();slope(MN,TA,TB,TR_);G3.keep('mine',MN);OM=M3();slope(OM,OA,OB,OR,(60,58,62));G3.keep('old',OM)
HM=((*TA,*TB),TR_,0);HO=((*OA,*OB),OR,0)
ML=[((XM[1],YM+1.9,.3),(1.9,1.6,1.1),7.5),((XM[4],YM+2.3,.3),(1.9,1.6,1.1),7.5),((XM[7],YM+2.8,.3),(1.9,1.6,1.1),7)]
NT=dict(sun=(-.3,.8,.5),sunc=(.20,.24,.36),amb=(.16,.19,.28),ambg=(.10,.10,.12),bg=((10,16,34),(36,48,84)))
