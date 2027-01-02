"""3D shots of Short 05, Rani ki Vav: one stepwell model (levels, pillars, sculptures) that can be whole, flooded, buried or dug out"""
from s04 import *
LV_=7;ST=2.6;LL=7.2                                         # seven storeys of 2.6 m, a landing every 7.2 m
def stone5(n='vs',c=(.56,.36,.20),w=.35):return M_(n,c,.9,0,w,1.1,.7,(.34,.20,.11))
def figure(seed,m):                                        # a standing carved dancer, 1.45 m high: bent hip, raised or resting arms, crown, belt, jewels
    R=random.Random(seed);b=.10*(1 if seed%2 else -1);P=[((b*.9,0,.72),(b*.9,0,.80),.135,.13),((b*.7,0,.86),(0,0,1.02),.095,.115),((0,0,1.02),(-b*.3,0,1.12),.125,.105),((-.05-b*.3,-.085,1.07),(-.05-b*.3,-.082,1.07),.036,.036),((.05-b*.3,-.085,1.07),(.05-b*.3,-.082,1.07),.036,.036),((-b*.3,0,1.16),(-b*.25,0,1.24),.042,.042),((-b*.2,-.01,1.31),(-b*.2,-.01,1.34),.078,.074),((-b*.2,0,1.395),(-b*.2,0,1.400),.072,.072),((-b*.2,0,1.445),(-b*.2,0,1.450),.056,.056),((-b*.2,0,1.485),(-b*.2,0,1.505),.036,.026),((-b*.2,-.078,1.325),(-b*.2,-.088,1.305),.010,.014),((-b*.2,-.068,1.272),(-b*.2,-.070,1.272),.020,.018)]
    for s in(1,-1):k=(.07*s+b*.6+(.05*s if seed%3==0 else 0),-.05 if s*b<0 else 0,.40);P+=[((.07*s+b*.9,0,.72),k,.086,.058),(k,(.075*s+b*.1,0,.06),.055,.036),((.075*s+b*.1,0,.05),(.095*s+b*.1,-.10,.03),.038,.026)]
    for s in(1,-1):
        a=(.145*s-b*.3,0,1.13);up=(seed+(s>0))%3
        el,hn=[((.25*s-b*.2,-.02,.95),(.20*s+b*.5,-.05,.76)),((.27*s-b*.2,-.02,1.02),(.24*s-b*.2,-.07,1.27)),((.29*s-b*.2,0,1.22),(.16*s-b*.2,-.02,1.52))][up];P+=[(a,el,.044,.034),(el,hn,.033,.026),(hn,(hn[0],hn[1]-.01,hn[2]+.05),.030,.022)]
    for i in range(9):a=-math.pi*i/8;P.append(((b*.9+.135*math.cos(a),.13*math.sin(a),.76),(b*.9+.14*math.cos(a),.135*math.sin(a),.72),.022,.020))
    for i in range(7):a=-math.pi*i/6;P.append(((-b*.3+.075*math.cos(a),.085*math.sin(a)-.02,1.14),(-b*.3+.075*math.cos(a),.085*math.sin(a)-.02,1.135),.014,.014))
    for s in(1,-1):P.append(((-b*.2+.085*s,-.01,1.30),(-b*.2+.088*s,-.01,1.27),.022,.018))
    return clay('fig',P,m,None,.0115,3)
def niche(m,seed,w=.92,h=1.95):                            # frame: pilasters, base, stepped canopy with a small spire, the figure inside
    o=[cyl('halo',(0,.075,1.36),(0,.12,1.36),.21,m,None,40,None,.012),box('bk',(0,.16,h/2),(w,.10,h),M_('vsd',(.26,.155,.085),.95,0,.3,1.4,.6),None,.005)];f=figure(seed,m);f.location=(0,-.02,.20);f.scale=(.90,.90,.86);o.append(f)
    for s in(1,-1):
        x=s*(w/2-.065);o+=[lathe('pl',[(.0,0),(.075,0),(.075,.10),(.052,.13),(.050,.55),(.066,.58),(.066,.64),(.048,.68),(.046,1.18),(.070,1.24),(.082,1.32),(.060,1.36),(.090,1.42),(0,1.42)],m,None,10,(x,-.05,.14))]
    for z,a,b,c in((.07,w,.34,.14),(.165,w*.94,.28,.05),(1.60,w*1.02,.36,.08),(1.69,w*.86,.28,.08),(1.77,w*.66,.22,.08),(1.85,w*.46,.18,.08),(1.93,w*.24,.14,.08)):o.append(box('fr',(0,-.03,z),(a,b,c),m,None,.012))
    o.append(ball((0,-.03,2.0),.045,m,None,(1,1,1.3),12));return o
def pillar(m,h=ST):
    k=h/2.6;return lathe('pil',[(a,z*k) for a,z in((0,0),(.27,0),(.27,.20),(.20,.24),(.20,.62),(.24,.66),(.24,.74),(.18,.78),(.175,1.30),(.215,1.34),(.215,1.46),(.17,1.50),(.165,1.85),(.20,1.90),(.24,2.0),(.18,2.06),(.30,2.20),(.34,2.32),(0,2.32))],m,None,8)
def halfw(i):return 2.75+.62*(LV_-i)                       # half width of the trench at storey i (0 = top)
def vav(t,mud=None,near=0,figs=1,flood=None,far=1,lawn=(.50,.38,.24),y0=-2,**k):   # trench runs along +y, going down; mud = height of the fill
    st1=stone5('st1',(.40,.255,.145),.35);st2=stone5('st2',(.46,.30,.175),.35);dk5=M_('dk5',(.17,.10,.055),.95,0,.3,2,.3);R=random.Random(11);m=stone5();m2=stone5('vs2',(.62,.41,.24),.3);gd=mat('gnd',lawn,.95,0,.3,1.2,.8,tuple(v*.66 for v in lawn));yE=LV_*LL+3.5;W0=halfw(0)+.9
    if near==0:
        for s in(1,-1):grid(lambda x,y:.03+.05*nz.noise((x*.4,y*.4,1)),s*W0 if s>0 else -70,70 if s>0 else -W0,-30,110,60,120,gd)
        grid(lambda x,y:.02+.05*nz.noise((x*.4,y*.4,1)),-W0,W0,-30,-.02,30,30,gd);grid(lambda x,y:.02+.05*nz.noise((x*.4,y*.4,1)),-W0,W0,yE+4.6,110,30,60,gd);grid(lambda x,y:-.05,-600,600,109,900,2,2,gd)
    for i in range(LV_):                                   # steps down and landings
        z=-i*ST;n=20
        for j in range(n):box('s',(0,i*LL+(j+.5)*.30,z-(j+1)*ST/n+.0),(2*halfw(i)+.2,.34,ST/n+.35),(st1,st2,m)[(i*2+j)%3],None,.012);box('ns',(0,i*LL+(j+.5)*.30-.165,z-(j+1)*ST/n+ST/n/2+.178),(2*halfw(i)+.2,.075,.014),dk5,None,0)
        box('ld',(0,i*LL+n*.30+(LL-n*.30)/2,z-ST-.13),(2*halfw(i)+.2,LL-n*.30+.05,.30),st2,None,.012)
        for s in(1,-1):                                    # side walls: one storey lower, one ledge narrower
            x=s*halfw(i);L=yE-i*LL+.6;yc=i*LL+L/2-.6;box('w',(x+s*.60,yc,z-ST/2-.1),(1.2,L,ST+.2),m,None,0);box('lg',(x+s*.46,yc,z+.0),(1.15,L,.16),m2,None,.03);box('ba',(x+s*.02,yc,z-ST+.12),(.20,L,.16),m2,None,.03);box('ba2',(x+s*.03,yc,z-.24),(.16,L,.10),m2,None,.02)
    bot=-LV_*ST;cy=yE+.2                                    # the well: a round shaft at the deep end
    r=3.0;N=48;a0=[math.pi*(.0+1.0*i/N) for i in range(N+1)];mesh('sh',[(halfw(LV_)*1.0*math.cos(a)*(1+.24*(1-j/14)),cy+2.6*math.sin(a)*(1+.2*(1-j/14)),bot-2+(2-bot)*(1-j/14) if 0 else -((-bot)*j/14)) for j in range(15) for a in a0],[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(14) for i in range(N)],m)
    for j in range(1,14):tube([(halfw(LV_)*math.cos(a)*(1+.24*(1-j/14))*.995,cy+2.6*math.sin(a)*(1+.2*(1-j/14))*.995,bot*j/14) for a in a0[::3]],.055,m2)
    for s in(1,-1):box('wf',(s*(halfw(LV_)*1.24+2.6),yE+.3,bot/2),(5.2,.5,-bot),m,None,0)
    wt_=water((.020,.050,.035),t=t,rough=.06,sc=.7);box('wt',(0,cy+.5,bot+.25),(7,5.5,.02),wt_,None,0)
    pl=pillar(m);PP=[]                                     # pillared halls across the trench, one storey more each time
    for i in range(1,LV_):
        y=i*LL+LL-1.15
        for q in range(0,(0,0,0,2,3,4,6)[i]):
            z=-(i+1)*ST+q*ST;w=halfw(i-q)
            for dy in(-.85,.85):
                n=4 if q<2 else 5
                for c in range(n):PP.append((-w*.80+c*(1.6*w)/(n-1),y+dy,z,0,1))
            box('bm',(0,y-.85,z+ST-.17),(2*w+.3,.42,.24),m2,None,.02);box('bm',(0,y+.85,z+ST-.17),(2*w+.3,.42,.24),m2,None,.02);box('sl',(0,y,z+ST+.0),(2*w+.3,2.6,.16),m2,None,.02);box('ev',(0,y-1.33,z+ST-.06),(2*w+.3,.22,.08),m,None,.02)
    copies([pl],PP)
    if figs:
        K=[niche(m2,sd) for sd in range(1,6)];bpy.context.view_layer.update();[bake(o) for a in K for o in a];PL=[[] for _ in K];n=0
        for i in range(LV_):
            for s in(1,-1):
                x=s*(halfw(i)-.16);y=i*LL+.9+(.0 if i else .8)
                while y<yE-.3:PL[(n*7+n//3)%5].append((x,y,-i*ST-ST+.20,-s*math.pi/2,1.02));n+=1;y+=1.22
        for a,b in zip(K,PL):
            for x,y,z,a_,q in b:
                for o in a:
                    c=link(bpy.data.objects.new('i',o.data));l=Vector(o.location);ca,sa=math.cos(a_),math.sin(a_);c.location=(x+(l.x*ca-l.y*sa)*q,y+(l.x*sa+l.y*ca)*q,z+l.z*q);c.rotation_euler=(0,0,a_);c.scale=tuple(v*q for v in o.scale)
            for o in a:o.location=(0,0,-900)
    if mud is not None:
        mm=mat('mudm',(.40,.27,.165),.95,0,.3,1.3,.9,(.25,.16,.095));grid(lambda x,y:mud+.16*nz.noise((x*.35,y*.35,3))+.05*nz.noise((x*1.4,y*1.4,1))+.012*nz.noise((x*7,y*7,2)),-9,9,y0-3,yE+4.5,220,560,mm)
    if flood is not None:
        w=water((.20,.125,.065),1,t=t,rough=.16,sc=1.3);seaf(lambda x,y:flood+.5*wave(x,y*1.2,t*1.5,.22),-9,9,y0-3,yE+4.5,200,520,w,lambda x,y,z:max(0,nz.noise((x*.5,y*.5-t*1.3,t*.4)))*.8+max(0,(abs(x)-halfw(0)*.86)/1.6)*.6)
def bake(o):                                               # freeze the soft modifiers once, so hundreds of copies can share one mesh
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me;me.transform(o.rotation_euler.to_matrix().to_4x4());o.rotation_euler=(0,0,0);return o
def day(el=32,az=-40,**k):return reset(sun_el=el,sun_az=az,sky=.62,exp=.28,energy=6.2,suncol=(1,.80,.56),skycol=(.36,.54,.84),**k)
def vav1(t,**k):s=day(38,-28,**k);vav(t);return s
def descend(t,**k):s=day(52,-22,**k);vav(t);return s
def sculpt(t,**k):s=day(56,-48,**k);vav(t);return s
def queen(t,**k):                                          # the queen stands on the edge and looks at the work, masons below
    s=day(20,-52,**k);vav(t,mud=None);P=empty((-4.6,-3.0,.05));c=(.50,.045,.085);sl=mat('sari',c,.6,0,.25,7,.2,(.34,.02,.05),sheen=.5);go=mat('gold',(.85,.56,.18),.3,1.,.2,20,.1);sk=M_('eskin',(.28,.14,.075),.6,0,.2,18,.08,sss=.05);hr=mat('qh',(.02,.014,.012),.4,0,.3,30,0);P.rotation_euler=(0,0,-.35)
    coat('sk',[(.02,.262,.235,0),(.05,.262,.235,0),(.30,.225,.200,0),(.62,.192,.165,0),(.86,.188,.150,0),(.98,.150,.122,0),(1.04,.142,.112,0)],sl,P,160,.15*math.sin(t*1.3),.075,2,zf=1.05);coat('bl',[(1.02,.140,.108,0),(1.12,.150,.110,-.004),(1.26,.172,.112,-.010),(1.355,.160,.098,-.010),(1.41,.100,.072,0),(1.435,.056,.052,.004)],sl,P,96,0,.02,4);o=lathe('hm',[(.262,.03),(.268,.035),(.263,.085),(.257,.085)],go,P,160);o.scale=(1,.885,1)
    Hd=empty((0,.02,1.545));Hd.parent=P;clay('hd',[((0,0,0),(0,.004,.03),.080,.082),((0,.03,-.05),(0,.04,-.04),.048,.052)],sk,Hd,.008,5);clay('hr',[((0,-.016,.018),(0,.0,.045),.086,.084),((0,-.05,-.055),(0,-.052,-.060),.056,.056)],hr,Hd,.007,5);clay('nk',[((0,.004,1.40),(0,.012,1.50),.042,.040)],sk,P,.007)
    V=[];w=.022*math.sin(t*2.1);N=22;M=26                  # veil from the crown of the head down the back
    for j in range(M+1):
        v=j/M;z=1.648-.70*v
        for i in range(N+1):
            a=math.radians(-160+140*i/N)*1.0;rr=(.098+.052*min(1,v*2.2)+.018*v) ;q=1+.05*math.sin(i*1.9+v*5+t)*v;V.append((rr*q*math.cos(a)*(1+.22*min(1,v*2.5)),rr*q*math.sin(a)*1.02+.02-.035*min(1,v*2)+w*v*v*3,z-.045*abs(math.cos(a))*max(0,1-v*5)))
    vm=mat('veil',(.72,.16,.10),.7,0,.2,9,.2,sheen=.5);mesh('veil',V,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(M) for i in range(N)],vm,P,(0,0,0),0,True,1);tube([V[M*(N+1)+i] for i in range(N+1)],.006,go,P);ball((0,0,.100),.022,go,Hd,(1,1,.6),16)
    for s_ in(1,-1):clay('ar',[((.155*s_,0,1.345),(.205*s_,.02,1.12),.040,.034),((.205*s_,.02,1.12),(.10*s_,.16,1.02),.032,.026)],sk,P,.007,5);[tube([(.118*s_+.030*math.cos(a)*.6,.142+.030*math.sin(a)*.4+.006*b,1.03+.030*math.sin(a)+.004*b) for a in [2*math.pi*q/12 for q in range(13)]],.0035,go,P) for b in range(3)]
    for i,(x,y,z) in enumerate([(-1.5,3.2,-2.1),(1.2,5.6,-2.6),(.2,9.3,-4.1),(4.9,2.2,.05),(5.8,5.1,.05)]):elder((x,y,z),.4*i,0,t=t+i,walk=.25)
    bl=stone5('blk5',(.60,.40,.24))
    for i,(x,y,a) in enumerate(((-2.3,-.95,.2),(-1.2,-1.0,-.1),(-1.75,-.95,.1))):box('b',(x,y,.33+(.62 if i==2 else 0)),(1.0,.8,.60),bl,None,.03,(0,0,a))
    Nn=niche(stone5('vs2',(.62,.41,.24),.3),2)
    for o in Nn:l=Vector(o.location);o.location=(-3.35+l.x*.95,-.75+l.y*.95,.05+l.z*.95);o.scale=tuple(.95*q for q in o.scale)
    elder((-3.05,-1.62,.03),.25,1,rh=(.16,.52,1.22),lh=(-.12,.50,1.12),t=t,h=1.6)
    for i in range(9):box('b',(4.9+(i%3)*1.15,7.+(i//3)*1.5,.33),(.95,1.2,.62),bl,None,.03,(0,0,.1*math.sin(i*3)))
    tk=mat('ptr',(.26,.20,.14),.95,0,.4,6,.7);lf=mat('plf',(.085,.20,.045),.6,0,.35,3,.1,(.05,.11,.03))
    for i,(x,y) in enumerate([(-14,22),(-19,34),(15,40),(20,26),(-12,60),(13,66)]):palm3((x,y,0),9+i%3,tk,lf,i,t)
    fog(260,.0022,(1,.82,.62),25);return s
def spire(c,h,m,m2,seed=0):                                # tall Solanki style temple tower
    x,y,z=c;box('pl',(x,y,z+.5),(9,9,1.),m2,None,.1);box('wl',(x,y,z+3.),(6.6,6.6,4.2),m,None,.06)
    for i in range(4):box('bd',(x,y,z+1.5+i*1.15),(7.0,7.0,.22),m2,None,.04)
    def sh(x,y,z,w,h):
        N=32;K=26;V=[]
        for j in range(K+1):
            u=j/K;q=w*(1-.80*u**1.9)*(1+.022*(j%2))
            for i in range(N):a=2*math.pi*i/N;r_=(1/max(abs(math.cos(a)),abs(math.sin(a))))**.75*(1-.10*(i%4==2)+.06*(i%8==0));V.append((x+q*r_*math.cos(a),y+q*r_*math.sin(a),z+h*u))
        mesh('sp',V,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(K) for i in range(N)]+[tuple(range(K*N,K*N+N))],m);lathe('am',[(w*.25,0),(w*.42,.1*w),(w*.44,.22*w),(w*.25,.34*w),(0,.36*w)],m2,None,40,(x,y,z+h));lathe('ka',[(0,0),(.08*w,0),(.20*w,.14*w),(.16*w,.3*w),(.05*w,.36*w),(.07*w,.45*w),(0,.62*w)],M_('gold5',(.85,.56,.18),.3,1.,.2,20,.1),None,32,(x,y,z+h+.34*w))
    sh(x,y,z+5.1,3.1,h)
    for a in range(4):sh(x+2.5*math.cos(a*math.pi/2),y+2.5*math.sin(a*math.pi/2),z+5.1,1.7,h*.58)
    for a in range(4):sh(x+3.0*math.cos(a*math.pi/2+.785)*1.1,y+3.*math.sin(a*math.pi/2+.785)*1.1,z+5.1,.95,h*.30)
def temple5(t,**k):
    s=reset(sun_el=9,sun_az=24,sky=.60,exp=.45,energy=7.,suncol=(1,.60,.32),skycol=(.30,.42,.72),**k);m=stone5();m2=stone5('vs2',(.62,.41,.24),.3);g=mat('gnd',(.44,.32,.20),.95,0,.3,1.2,.8);grid(lambda x,y:0,-300,300,-30,500,4,4,g);spire((0,19,0),12.5,m,m2);spire((-15,46,0),10,m,m2);R=random.Random(4);bd=mat('bird',(.03,.03,.035),.8)
    for i in range(16):
        x,y,z=-7+((i*1.37+t*1.6)%15),15+R.uniform(-4,6),13+R.uniform(-3,6)+.3*math.sin(t+i);f_=.20*math.sin(t*11+i*2);B=empty((x,y,z));mesh('bd',[(0,-.05,0),(.16,0,0),(0,.05,0),(-.03,-.42,.10+f_*1.6),(-.03,.42,.10+f_*1.6),(-.12,0,0)],[(0,1,3),(0,3,5),(2,4,1),(2,5,4),(0,1,2,5)],bd,B)
    fog(300,.0035,(1,.72,.48),40);return s
def flood(t,**k):                                          # the river breaks in: brown water and mud climb storey by storey
    s=reset(sun_el=30,sun_az=-40,sky=.42,exp=.70,energy=1.6,suncol=(.80,.84,.92),skycol=(.34,.39,.46),**k);z=-12.5+11.6*e(min(1,t/5.0));vav(t,flood=z);V=[];F=[];R=random.Random(5);wm=mat('rn',(.75,.80,.85),.2,0,0,1,0)
    for _ in range(4200):x,y,zz=R.uniform(-7,7),R.uniform(-6,16),(R.uniform(0,13)-t*12*(1+.3*R.random()))%13-6;n=len(V);V+=[(x,y,zz),(x+.006,y,zz),(x+.04,y+.02,zz+.40),(x+.046,y+.02,zz+.40)];F.append((n,n+1,n+3,n+2))
    mesh('rain',V,F,wm);fog(160,.010,(.68,.72,.78),30);return s
def tops(P_,m,m2):                                         # what stood out of the ground: a few pillar heads and the mouth of the shaft
    for x,y,h,r_ in P_:o=pillar(m);o.location=(x,y,h-2.6);o.rotation_euler=(.06*math.sin(x*5),.07*math.sin(y*3),r_)
def buried(t,men=1,**k):
    s=reset(sun_el=17,sun_az=-46,sky=.62,exp=.45,energy=6.5,suncol=(1,.74,.48),skycol=(.36,.52,.80),**k);R=random.Random(8);m=stone5();m2=stone5('vs2',(.62,.41,.24),.3);g=mat('gnd',(.50,.36,.22),.95,0,.3,1.1,.9,(.33,.23,.13));dp=lambda x,y:.10*nz.noise((x*.35,y*.35,1))+.03*nz.noise((x*1.5,y*1.5,2))+.010*nz.noise((x*7,y*7,1))-.55*math.exp(-(x/3.6)**2)*(1 if y<20 else 1)
    def h(x,y):
        d=math.hypot(x-.3,(y-15.5));return dp(x,y)+(.55*math.exp(-((d-3.3)/.9)**2) if d>2.5 else 0)
    cx_,cy_=.3,15.5;V=[];F=[];nx,ny=240,420;X0,X1,Y0,Y1=-15,15,-6,46
    for j in range(ny+1):
        for i in range(nx+1):x,y=X0+(X1-X0)*i/nx,Y0+(Y1-Y0)*j/ny;V.append((x,y,h(x,y)))
    for j in range(ny):
        for i in range(nx):
            x,y=X0+(X1-X0)*(i+.5)/nx,Y0+(Y1-Y0)*(j+.5)/ny
            if math.hypot(x-cx_,y-cy_)>2.55:F.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i))
    mesh('g',V,F,g,None,(0,0,0),0,True);grid(lambda x,y:-.15,-400,400,45,800,4,4,g);lathe('shaft',[(2.62,-9),(2.60,-.1),(2.58,.16),(2.95,.18),(3.0,.02),(3.05,-.5)],m2,None,72,(cx_,cy_,0))
    for j in range(8):lathe('rg',[(2.60,-.6-j*.7),(2.52,-.6-j*.7),(2.52,-.72-j*.7),(2.60,-.72-j*.7)],m,None,72,(cx_,cy_,0))
    tops([(-1.9,6.2,.95,.2),(.1,6.0,.40,.1),(1.9,6.5,1.25,-.1),(-2.0,9.6,.35,.3),(2.2,9.8,.75,.0),(.2,10.2,.25,.2)],m,m2);box('bm',(.95,6.3,.62),(3.2,.40,.24),m2,None,.03,(.05,-.22,.05));gm=mat('grs',(.52,.44,.20),.9,0,.4,4,0,(.28,.32,.11));V=[];F=[]
    for i in range(34000):
        y=-4+36*R.random()**1.5;x=R.uniform(-9,9)
        if math.hypot(x-cx_,y-cy_)<3.0 or nz.noise((x*.5,y*.5,7))<-.05:continue
        l=R.uniform(.05,.24);a=R.uniform(0,6.28);w=.05*math.sin(t*2.2+x+y*.5);n=len(V);V+=[(x,y,h(x,y)-.01),(x+.007*math.cos(a),y+.007*math.sin(a),h(x,y)-.01),(x+l*.4*math.cos(a*3)+w*l*3,y+l*.3*math.sin(a*3),h(x,y)+l)];F.append((n,n+1,n+2))
    mesh('gr',V,F,gm);bk=mat('bark',(.17,.12,.08),.95,0,.5,5,1.);lf=mat('leaf5',(.11,.20,.045),.6,0,.4,3,.1,(.05,.10,.02));tree((-7.5,24,0),8,bk,lf,4,1.2,.24);tree((9,31,0),9,bk,lf,9,1.,.26)
    if men:y=.9+t*.30;worker((-.75,y,h(-.75,y)),14,-.05,t=t,walk=.6,h=1.80);worker((.55,y+.5,h(.55,y+.5)),12,.05,rh=(.50,.25,1.22),t=t+1,walk=.6)
    fog(260,.0026,(1,.82,.60),30);return s
def buried1(t,**k):return buried(t+2,0,**k)
def face5(t,**k):                                          # a carved figure comes out of the soil, evening light slides over it
    s=reset(sun_el=22+3.*t,sun_az=-78+5*t,sky=.30,exp=.55,energy=8.,suncol=(1,.70,.42),skycol=(.30,.42,.66),**k);m2=stone5('vs2',(.62,.41,.24),.3);K=[niche(m2,sd) for sd in(2,5,3)]
    for i,a in enumerate(K):
        for o in a:o.location=Vector(o.location)+Vector(((i-1)*1.02,0,0))
    box('wl',(0,.55,1.3),(8,.7,4),stone5(),None,0);u=e(min(1,t/4.2));mm=mat('mudm',(.36,.24,.145),.95,0,.3,4,1.,(.22,.14,.08));L=1.28-.95*u;grid(lambda x,y:L-.55*(y+.1)*-.0+.10*nz.noise((x*2,y*2,1))+.030*nz.noise((x*8,y*8,2))+.25*max(0,-.3-y)*-.6,-3,3,-2.4,.3,360,200,mm);R=random.Random(3);V=[];F=[]
    for i in range(1800):
        q=(R.random()+t*.9)%1;x=R.uniform(-1.5,1.5);y=-.16-R.uniform(0,.3)*q;z=L+.9*(1-q*q)*R.random();r=R.uniform(.002,.010);n=len(V);V+=[(x-r,y,z),(x+r,y,z),(x,y,z+r*1.6),(x,y-r,z-r)];F+=[(n,n+1,n+2),(n,n+1,n+3),(n+1,n+2,n+3)]
    mesh('cr',V,F,mm);area((-1.6,-2.6,2.6),(0,0,1.1),95,1.0,(1,.78,.55));fog(30,.004,(1,.82,.62),8);return s
def dig(t,**k):                                            # the earth goes down and the storeys come out
    s=day(36,-30,**k);z=-.9-15.5*e(min(1,t/5.4));vav(t,mud=z);fog(200,.0035,(1,.84,.64),25);return s
def vav2(t,**k):s=reset(sun_el=24,sun_az=-20,sky=.62,exp=.30,energy=7.0,suncol=(1,.66,.38),skycol=(.32,.46,.76),**k);vav(t);fog(260,.0016,(1,.78,.54),25);return s
def sheet5(P,flip=0):                                      # a plain lavender sheet with "100" and a drawn stepwell: stands for the note, not a copy of it
    pm=mat('lav',(.50,.40,.62),.85,0,.10,26,.10,(.43,.34,.56));ik=mat('lik',(.16,.09,.26),.8,0,.1,9,0);w,h=.166,.078;V=[];N=40
    for j in range(13):
        for i in range(N+1):x=-w/2+w*i/N;V.append((x,-h/2+h*j/12,.0022*math.sin(i/N*6.3)+.0010*math.sin(j*.6)))
    o=mesh('sh',V,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(12) for i in range(N)],pm,P,(0,0,0),0,True);o.modifiers.new('s','SOLIDIFY').thickness=.00035
    zf=lambda x:.0022*math.sin((x+w/2)/w*6.3)
    def ln(q,z,r=.00028):tube([(x,y,zf(x)*1+z) for x,y in q],r,ik,P,4)
    words('100',.030,ik,(.055,.018,-.0013),(0,0,0),P,.0001);words('100',.044,ik,(0,0,-.0040),(math.pi,0,0),P,.0001)
    z=.0011;
    for a,b in(((-w/2+.004,-h/2+.004),(w/2-.004,-h/2+.004)),((w/2-.004,-h/2+.004),(w/2-.004,h/2-.004)),((w/2-.004,h/2-.004),(-w/2+.004,h/2-.004)),((-w/2+.004,h/2-.004),(-w/2+.004,-h/2+.004))):ln([(a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12) for i in range(13)],z)
    c=-.024
    for i in range(8):q=.046-.0046*i;y=.026-.0068*i;ln([(c-q,y),(c-q*.5,y),(c+q*.5,y),(c+q,y)],z);ln([(c-q,y),(c-q,y-.0068)],z);ln([(c+q,y),(c+q,y-.0068)],z)
    for i in range(1,7):
        q=.046-.0046*i;y=.026-.0068*i
        for k_ in range(2+(7-i)):x=c-q*.86+k_*(1.72*q)/max(1,(1+7-i));ln([(x,y),(x,y+.0060)],z,.0004)
    for i in range(14):q=.010+.0006*i;ln([(c-q,-.022-.0010*i),(c+q,-.022-.0010*i)],z,.00018)
def note(t,**k):                                           # the sheet is lifted, turned over and laid down
    s=reset(sun_el=8,sun_az=200,sky=.05,exp=.95,energy=0,skycol=(.10,.16,.32),**k);table(False);u=e(max(0,min(1,(t-.25)/1.05)));P=empty((0,-.02+.01*u,.006+.075*math.sin(math.pi*u)));P.rotation_euler=(math.pi*(1-u),.05*math.sin(math.pi*u),.06-.10*u);sheet5(P);go=mat('coin',(.62,.60,.56),.24,1.,.2,40,.1);R=random.Random(6)
    for x,y in((-.13,.09),(-.105,.098),(.12,-.11),(.14,.10)):
        for j in range(R.randint(1,4)):cyl('c',(x+R.gauss(0,.001),y,.0005+.0022*j),(x,y,.0024+.0022*j),.0125,go,None,48,None,.0004)
    bt=mat('wal',(.085,.038,.022),.55,0,.5,24,.35);box('wl',(-.10,-.15,.010),(.115,.095,.018),bt,None,.006,(0,0,.3));tube([(-.155+.11*i/20*1.0,-.118-.0+.034*i/20-.0,.0195) for i in range(21)],.0006,mat('stc',(.55,.38,.20),.9),None)
    point((-.22,.26,.34),6.5+.3*math.sin(t*9),(1,.70,.42),.05);area((.4,-.4,.5),(0,0,0),3.2,.35,(.55,.70,1.));return s
def note2(t,**k):return note(3+t,**k)
_v4=view
def view(w,t,D):
    u=max(0,min(1,t/D));v=e(u)
    C=dict(note=lambda:cam((.01,-.22+.03*v,.40-.10*v),(-.002,-.010,.012),42,.44-.09*v,5),note2=lambda:cam((-.03+.03*v,-.14-.10*v,.17+.24*v),(-.020+.016*v,-.004,.008),44,.22+.25*v,4),
     vav1=lambda:cam((1.2-.8*v,-2.2+2.2*v,4.2-1.1*v),(0,20,-7.6),25,20,8),vav2=lambda:cam((-.9+.6*v,1.0-2.6*v,2.3+1.7*v),(0,22,-8.0),25,20,8),
     descend=lambda:cam((.35*math.sin(u*2.4),1.5+12.5*u,1.55-4.7*u),(0,11.5+12.5*u,-3.5-5.0*u),25,7,6),sculpt=lambda:cam((-2.9,13.6+1.9*u,-3.75),(-6.5,16.9+1.9*u,-4.02+.06*v),33,4.4,3.2),
     queen=lambda:cam((-5.35+.35*v,-5.7+.4*v,2.15),(-2.9+.3*v,2.0,.55),31,2.9,4.5),temple5=lambda:cam((1.5,-2.5,1.2),(-.4,19,7.6+1.6*v),24,20,8),
     flood=lambda:cam((.6-.3*v,-2.0+.5*v,3.0+.1*v),(0,13,-5.2+2.3*v),27,14,8),buried=lambda:cam((.4-.2*v,-4.3+.6*v,2.35),(.25,9.,.35),31,6.3,5),buried1=lambda:cam((-2.3+.5*v,-1.6+1.2*v,1.25+.9*v),(.4,11,.05),29,8,5),
     face5=lambda:cam((-.75+.55*v,-2.15+.25*v,1.72),(0,.05,1.30),44,2.15,3.2),dig=lambda:cam((.9-.6*v,-2.6+1.4*v,4.4-.5*v),(0,18,-4.6-3.2*v),25,16,8))
    if w in C:C[w]()
    else:_v4(w,t,D)
if __name__=='__main__':main(globals())
