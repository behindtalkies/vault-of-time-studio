"""3D shots of Short 02, the Good Maharaja"""
from s01 import *
from figures import *
FONT=os.path.dirname(os.path.abspath(__file__))+'/Inter-ExtraBold.otf'
def words(s,size,m,loc,rot,parent=None,depth=.004,align='CENTER'):
    cu=bpy.data.curves.new('tx','FONT');cu.body=s;cu.size=size;cu.extrude=depth;cu.align_x=align;cu.align_y='CENTER'
    if os.path.exists(FONT):cu.font=bpy.data.fonts.load(FONT,check_existing=True)
    o=link(bpy.data.objects.new('tx',cu));cu.materials.append(m);o.location=loc;o.rotation_euler=rot
    if parent:o.parent=parent
    return o
def tree(c,h,mt,ml,seed=0,leaf=1.,r0=.16):
    R=random.Random(seed);x,y,z=c;P=[]
    def br(a,d,l,r,n):
        b=a+d*l;cyl('br',a,b,r,mt,None,10,r*.62)
        if n==0:P.append(b);return
        for i in range(R.randint(2,3)):q=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(.15,1))).normalized();br(b,(d*.62+q*.62).normalized(),l*R.uniform(.62,.80),r*.60,n-1)
    br(Vector(c),Vector((R.uniform(-.06,.06),R.uniform(-.06,.06),1)).normalized(),h*.36,r0,4)
    if leaf:
        V=[];F=[]
        for p in P:
            for i in range(int(46*leaf)):
                q=p+Vector((R.gauss(0,.42),R.gauss(0,.42),R.gauss(0,.34)))*(h/7);a=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))).normalized();b=a.orthogonal().normalized();s_=R.uniform(.05,.10)*(h/7)**.5;k=len(V);V+=[q-a*s_,q+b*s_*.6,q+a*s_,q-b*s_*.6];F.append((k,k+1,k+2,k+3))
        mesh('leaf',V,F,ml)
def palm3(c,h,mt,ml,seed=0,t=0):
    R=random.Random(seed);x,y,z=c;k=R.uniform(-.10,.10);P=[(x+k*h*(i/9)**2,y+.3*k*h*(i/9)**2,z+h*i/9) for i in range(10)]
    for i,(a,b) in enumerate(zip(P,P[1:])):cyl('pt',a,b,.17-.008*i,mt,None,14,.155-.008*i)
    V=[];F=[]
    for i in range(17):
        a=2*math.pi*i/17+R.uniform(-.1,.1);L=R.uniform(2.0,2.7);up=R.uniform(.3,1.1);pr=[]
        for j in range(13):u=j/12;r=L*u*(1-.10*u);zz=up*u*1.5-2.4*u*u*(1.1-.3*up)+.05*math.sin(t*2+i+u*3)*u;pr.append(Vector((P[-1][0]+r*math.cos(a),P[-1][1]+r*math.sin(a),P[-1][2]+zz)))
        sd=Vector((-math.sin(a),math.cos(a),0))
        for j in range(1,12):
            for s_ in(1,-1):w=.50*math.sin(math.pi*min(1,(j+1)/12))**.6;p=pr[j];q=p+sd*s_*w+(pr[j+1]-pr[j])*.9+Vector((0,0,-.22*w));e_=(pr[j+1]-pr[j])*.30;n=len(V);V+=[p-e_,p+e_,q];F.append((n,n+1,n+2))
    mesh('fr',V,F,ml)
def facade(x,y,w,h,col,fl,P=None,seed=0,lit=.25):       # old European town house
    R=random.Random(seed);m=mat('fc%d'%seed,col,.9,0,.22,.6,.25);tr=mat('trim',(.60,.56,.50),.85,0,.2,2,.2) if 'trim' not in bpy.data.materials else bpy.data.materials['trim'];gl=mat('glass',(.03,.04,.05),.10,0,.2,1,0) if 'glass' not in bpy.data.materials else bpy.data.materials['glass'];wr=mat('warm',(1,.62,.28),.5,0,0,1,0,None,2.2) if 'warm' not in bpy.data.materials else bpy.data.materials['warm'];rf=mat('roofr',(.22,.08,.05),.9,0,.35,2,.4) if 'roofr' not in bpy.data.materials else bpy.data.materials['roofr']
    box('h',(x,y+4,h/2),(w,8,h),m,P,.03);box('cn',(x,y-.12,h),(w+.3,.5,.35),tr,P,.04);n=max(2,int(w/2.1));fh=h/fl
    V=[(x-w/2-.1,y-.2,h+.15),(x+w/2+.1,y-.2,h+.15),(x+w/2+.1,y+4,h+3.1),(x-w/2-.1,y+4,h+3.1)];mesh('rf',V,[(0,1,2,3)],rf,P)
    for f in range(fl):
        for i in range(n):
            X=x+(i-(n-1)/2)*w/n;Z=f*fh+fh*.52;box('tr',(X,y-.05,Z),(1.15,.16,fh*.62),tr,P,.02);box('gl',(X,y-.10,Z),(.88,.12,fh*.52),wr if R.random()<lit else gl,P,.005);box('mu',(X,y-.17,Z),(.05,.04,fh*.52),tr,P,0);box('mh',(X,y-.17,Z+.2),(.88,.04,.05),tr,P,0);box('si',(X,y-.16,Z-fh*.32),(1.25,.30,.09),tr,P,.01)
def square(t,**k):                                         # Warsaw today: the blue street sign, soft old houses behind, light snow on the ground
    s=reset(sun_el=14,sun_az=-62,sky=.75,exp=.35,energy=4.5,suncol=(1,.80,.60),skycol=(.46,.58,.78),**k)
    gr=mat('snowg',(.78,.82,.90),.8,0,.08,1.4,.4);grid(lambda x,y:.05*nz.noise((x*.5,y*.5,1)),-40,40,-4,22,160,120,gr);box('rd',(0,26,-.02),(90,7,.06),mat('cob',(.20,.19,.19),.7,0,.4,5,.8),None,0)
    X=-20
    for i,(w,h,c,fl) in enumerate([(9,13,(.62,.42,.24),4),(8,15,(.52,.24,.17),5),(10,12.5,(.66,.56,.38),4),(8,14.5,(.38,.46,.42),4),(9,13,(.60,.36,.28),4)]):facade(X+w/2,30,w,h,c,fl,None,i);X+=w+.05
    bk=mat('bark',(.10,.075,.055),.95,0,.5,5,1.)
    for i,(x,y,h) in enumerate([(-4.2,9,8.5),(4.6,11,9),(-8,17,9),(9,18,8.5)]):tree((x,y,0),h,bk,None,i+2,0,.20)
    mt=mat('pole',(.20,.22,.23),.35,1.,.3,14,.1);bl=mat('blue',(.010,.055,.30),.28,0,.10,7,.04);wt=mat('white',(.86,.87,.88),.35,0,.05,7,.02);rd=mat('red',(.62,.025,.03),.3,0,.1,7,.02)
    cyl('pole',(0,0,0),(0,0,2.72),.032,mt,None,40);ball((0,0,2.74),.045,mt);P=empty((0,-.055,2.36));box('pl',(0,0,0),(1.46,.022,.40),wt,P,.012);box('pi',(0,-.004,-.0),(1.42,.022,.36),bl,P,.010);box('rs',(0,-.0075,.145),(1.42,.022,.072),rd,P,.006)
    words('OCHOTA',.050,wt,(0,-.020,.145),(math.radians(90),0,0),P,.001);words('Skwer',.082,wt,(0,-.0165,.060),(math.radians(90),0,0),P,.001);words('Dobrego Maharadży',.128,wt,(0,-.0165,-.075),(math.radians(90),0,0),P,.001)
    for z in(.12,-.12):box('cl',(0,.03,z),(.09,.07,.03),mt,P,.004)
    clay('snowcap',[((-.72,0,.212),(.72,0,.212),.020,.024)],gr,P,.008,4);return s
def kids_row(P0,n,sc=.64,seed=0,face=0,**kw):
    C=[(.20,.16,.13),(.13,.15,.11),(.11,.12,.17),(.24,.19,.13),(.16,.10,.09),(.20,.20,.20)];R=random.Random(seed);o=[]
    for i,(x,y,z) in enumerate(P0[:n]):
        P=empty((x,y,z));q=sc*R.uniform(.82,1.12);P.scale=(q,q,q);P.rotation_euler=(0,0,face+R.uniform(-.25,.25));man(P,kw.get('t',0)+i*.7,coat=kw.get('cols',C)[i%6],hood=C[(i+2)%6],walk=kw.get('walk',0),stick=0,pack=0,seed=20+i+seed*10,hem=kw.get('hem',.34),head=['cap','hair','bun','hair','cap','bun'][i%6],fur=0,legs=kw.get('legs',(.10,.09,.085)),belt=0,fat=.8);o.append(P)
    return o
def orphans(t,**k):                                        # children hand in hand on a snowy platform, backs to us, low sun and steam
    s=reset(sun_el=8,sun_az=14,sky=.34,exp=.75,energy=8.,suncol=(1,.66,.38),skycol=(.30,.40,.60),**k);R=random.Random(3)
    sn=mat('sn',(.72,.76,.86),.75,0,.10,1.1,.5,(.55,.58,.68));F=[(R.uniform(-1.6,1.6),R.uniform(-1.6,.7)) for _ in range(34)]
    def g(x,y):
        z=.03*nz.noise((x*.9,y*.9,1))+.012*nz.noise((x*5,y*5,2))+.004*nz.noise((x*22,y*22,4))
        for a,b in F:
            d=((x-a)/.045)**2+((y-b)/.10)**2
            if d<1:z-=.028*(1-d)**.6
        return z
    grid(g,-3.2,3.2,-3.4,4.4,420,500,sn);grid(lambda x,y:.03*nz.noise((x*.9,y*.9,1))-.02,-60,60,4.2,60,120,90,sn)
    st=dict(t=t,walk=0);H_=.60
    kid((-.02,1.0,.0),1.38,1,girl=1,lh=(-.262,.04,.60),rh=(.262,.04,.60),**st);kid((.475,1.02,0),1.06,0,hatk='cap',lh=(-.215,.025,.755),case=1,tilt=.10,**st);kid((-.495,1.02,0),.98,2,girl=1,hatk='beret',rh=(.222,.025,.815),tilt=-.16,**st)
    kid((-1.10,1.30,0),1.30,3,hatk='cap',case=1,**st);kid((1.16,1.36,0),1.34,4,girl=1,hatk='beret',lh=(-.18,.05,.60),**st);kid((.86,2.05,0),1.22,5,**st);kid((-.72,2.15,0),1.36,6,hatk='cap',**st);kid((.14,2.5,0),1.26,7,girl=1,**st);kid((-1.75,2.2,0),1.2,8,girl=1,case=1,**st);kid((1.85,2.4,0),1.28,9,hatk='cap',case=1,**st)
    ir=mat('iron',(.045,.042,.045),.5,.7,.4,5,.4);wd=mat('wag',(.20,.075,.045),.8,0,.5,2.5,.6,stretch=(1,1,6))
    for c in range(3):                                     # goods wagons at an angle, going away to the left
        x0=-3.4-c*4.9;y0=7.6+c*7.1;W_=empty((x0,y0,0));W_.rotation_euler=(0,0,math.radians(124.6))
        box('wg',(0,0,2.05),(7.6,2.6,2.4),wd,W_,.04);box('wr',(0,0,3.34),(7.8,2.9,.16),ir,W_,.07);lathe('rf',[(1.50,0),(1.42,.16),(1.05,.34),(0,.42)],ir,W_,64,(0,0,3.38)).scale=(2.6,.97,1);box('dr',(0,-1.34,1.95),(1.9,.07,2.05),wd,W_,.02);box('sn',(0,0,3.46),(7.7,2.7,.06),sn,W_,.03)
        for i in range(27):box('pl',(-3.7+i*.285,-1.325,2.05),(.020,.03,2.35),ir,W_,0)
        for i in(-3.72,-1.02,1.02,3.72):box('fr',(i,-1.37,2.05),(.10,.07,2.42),ir,W_,.01)
        box('bar',(0,-1.40,1.9),(2.2,.04,.07),ir,W_,.01);box('und',(0,0,.80),(7.7,2.2,.16),ir,W_,.02)
        for i in(-2.9,-2.0,2.0,2.9):cyl('wh',(i,-1.02,.46),(i,-.90,.46),.46,ir,W_,40);cyl('hb',(i,-1.10,.46),(i,-1.0,.46),.10,ir,W_,20)
    bk=mat('bark',(.05,.04,.035),.95,0,.5,5,1.)
    for i in range(9):tree((3.5+i*1.9+R.uniform(-.5,.5),16+R.uniform(0,14),0),R.uniform(7,11),bk,None,i,0,.16)
    for i in range(5):cyl('tp',(4.6+i*.5,6.5+i*8,0),(4.6+i*.5,6.5+i*8,6.4),.09,bk,None,12);box('tc',(4.6+i*.5,6.5+i*8,6.0),(1.5,.09,.11),bk,None,.01)
    for a in(-.6,.6):tube([(4.6+a+i*.05,6.5+i*.8,6.08-.45*(1-((i%10)/5-1)**2)) for i in range(41)],.012,bk)
    fog(90,.017,(.95,.86,.80),12);return s
def truck(P,t,seed=0):                                     # 1940s army lorry with a canvas back
    od=mat('od%d'%seed,(.095,.105,.055),.6,.1,.4,3,.25,(.055,.055,.032));cv=mat('cv%d'%seed,(.27,.245,.155),.95,0,.3,4,.7,(.17,.15,.095));bk=mat('blk%d'%seed,(.018,.018,.018),.85,0,.3,8,.4);gl=mat('gls%d'%seed,(.05,.06,.07),.06,0,.1,1,0);lm=mat('lmp%d'%seed,(1,.82,.5),.4,0,0,1,0,None,26)
    prism_=lambda prof,y0,y1,m,b=.04:mesh('p',[(x,y0,z) for x,z in prof]+[(x,y1,z) for x,z in prof],[tuple(range(len(prof))),tuple(range(len(prof),2*len(prof)))[::-1]]+[(i,len(prof)+i,len(prof)+(i+1)%len(prof),(i+1)%len(prof)) for i in range(len(prof))],m,P,(0,0,0),b)
    prism_([(2.9,.85),(2.95,1.45),(1.75,1.62),(1.60,1.62),(1.60,.85)],-.52,.52,od);prism_([(1.62,.80),(1.62,1.62),(1.45,2.28),(.35,2.34),(.35,.80)],-.92,.92,od,.06);box('ws',(1.57,0,1.93),(.05,1.5,.46),gl,P,.01,(0,-.25,0));box('ch',(-.3,0,.72),(5.9,.85,.16),bk,P,.02);box('bed',(-1.55,0,1.18),(3.6,2.05,.72),od,P,.03)
    N=16;V=[]
    for x in(-3.35,-2.6,-1.55,-.5,.25):
        for i in range(N+1):a=math.pi*i/N;V.append((x,1.02*math.cos(a)*(1 if abs(math.cos(a))<.9 else 1.0),1.5+1.15*max(0,math.sin(a))**.55+.03*math.sin(x*9+i)))
    mesh('canvas',V,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(4) for i in range(N)]+[tuple(range(N+1)),tuple(range(4*(N+1),5*(N+1)))[::-1]],cv,P,(0,0,0),0,True)
    for x in(2.25,-1.25,-2.45):
        for y in(-.92,.92):o=cyl('wh',(x,y-.13,.50),(x,y+.13,.50),.50,bk,P,48,None,.05);cyl('hb',(x,y-.145,.50),(x,y+.145,.50),.20,od,P,24)
    for y in(-.60,.60):clay('fd',[((2.95,y*1.45,.98),(2.0,y*1.45,1.12),.14,.16),((2.0,y*1.45,1.12),(1.45,y*1.45,.80),.15,.12)],od,P,.03,4);ball((3.0,y*1.12,1.28),.105,lm,P);d=bpy.data.lights.new('sp','SPOT');d.energy=420;d.color=(1,.84,.58);d.spot_size=.75;d.spot_blend=.8;d.shadow_soft_size=.08;o=link(bpy.data.objects.new('sp',d));o.parent=P;o.location=(3.12,y*1.12,1.28);o.rotation_euler=(0,math.radians(-80),0)
    box('bm',(3.1,0,.72),(.10,1.9,.17),od,P,.02)
def convoy(t,**k):                                         # lorries cross a mountain desert at dusk
    s=reset(sun_el=7,sun_az=-82,sky=.42,exp=.75,energy=5.,suncol=(1,.60,.34),skycol=(.26,.34,.60),**k);random.seed(4);R=random.Random(4)
    g=mat('des',(.46,.30,.18),.95,0,.35,.5,.9,(.30,.18,.11));rx=lambda y:3.2*math.sin(y*.035)+.9*math.sin(y*.09);h=lambda x,y:(.9*nz.noise((x*.06,y*.06,2))+.25*nz.noise((x*.3,y*.3,5)))*min(1,max(0,(abs(x-rx(y))-2.2)/5))+max(0,abs(x-rx(y))-24)*.34*(1+.9*nz.noise((x*.02,y*.02,9)))+.02*nz.noise((x*3,y*3,1))-.05*math.exp(-((abs(x-rx(y))-.92)/.22)**2)
    grid(h,-16,16,-8,60,260,420,g);grid(lambda x,y:h(x,y)-.12+max(0,y-130)*.34*max(0,.35+1.5*nz.noise((x*.008,y*.008,3))),-230,230,56,520,260,240,g)
    for i in range(3):
        y=13+i*13-t*2.6;dx=rx(y-1)-rx(y+1);P=empty((rx(y),y,h(rx(y),y)+.02+.02*math.sin(t*13+i)));P.rotation_euler=(.008*math.sin(t*9+i),.010*math.sin(t*11+i*2),math.atan2(-2,dx));truck(P,t,i)
        for j in range(9):
            q=(j/9+t*.5)%1;m=bpy.data.materials.new('du');m.use_nodes=True;n=m.node_tree.nodes;n.clear();o_=n.new('ShaderNodeOutputMaterial');v=n.new('ShaderNodeVolumePrincipled');v.inputs['Density'].default_value=.38*(1-q)*min(1,q*6);v.inputs['Color'].default_value=(.85,.62,.42,1);m.node_tree.links.new(v.outputs[0],o_.inputs['Volume']);ball((rx(y+3.4+q*7)+R.uniform(-.7,.7),y+3.4+q*7,.45+q*.9),.55+1.5*q,m,None,(1.2,1.2,.8),16)
    st=[mat('rk%d'%i,c,.95,0,.4,3,.8) for i,c in enumerate([(.33,.21,.14),(.24,.16,.12)])]
    for i in range(90):
        y=R.uniform(-4,50);x=rx(y)+R.choice((-1,1))*R.uniform(2.6,11);q=R.uniform(.05,.42)**1.4;o=ball((x,y,h(x,y)+q*.2),q,st[i%2],None,(1,R.uniform(.7,1.4),R.uniform(.5,.9)),14);o.rotation_euler=(R.random(),R.random(),R.random()*6)
    fog(420,.0016,(1,.72,.52),60);return s
def sea(y0,y1,x0,x1,z,t,lon=1.):
    w=bpy.data.materials.new('water');w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.085,.10,1);b.inputs['Roughness'].default_value=.10;b.inputs['IOR'].default_value=1.33;tn=n.new('ShaderNodeTexNoise');tn.noise_dimensions='4D';tn.inputs['W'].default_value=t*.5;tn.inputs['Scale'].default_value=.9;tn.inputs['Detail'].default_value=8;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],tn.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.45;bp.inputs['Distance'].default_value=.25;l.new(tn.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return grid(lambda x,y:z+.22*math.sin(y*.55+t*1.5+.8*nz.noise((x*.1,y*.1,1)))*lon+.10*math.sin(x*.5+y*.9-t*1.9),x0,x1,y0,y1,280,280,w,'sea')
def camp(t,**k):                                           # white single-storey houses on a cliff above the sea, a flag pole, palms
    s=reset(sun_el=27,sun_az=-64,sky=.85,exp=.25,energy=5.5,suncol=(1,.84,.62),skycol=(.30,.52,.86),**k);R=random.Random(7)
    g=mat('land',(.50,.37,.22),.95,0,.3,.35,.6,(.34,.27,.14));h=lambda x,y:12*(1/(1+math.exp((y-58-6*nz.noise((x*.03,1,1)))*.9)))+.5*nz.noise((x*.05,y*.05,1))-1.2;grid(h,-90,90,-20,72,300,300,g);sea(62,600,-300,300,-.6,t)
    wl=mat('wl',(.74,.70,.62),.9,0,.18,.8,.3);rf=mat('tile',(.44,.15,.075),.9,0,.35,1.2,.7,stretch=(1,8,1));dk=mat('dkw',(.05,.045,.04),.7,0,.2,1,0)
    for r in range(4):
        for c in range(4):
            x=-27+c*18+(r%2)*3;y=8+r*12.5;z=h(x,y)-.1;L_=13;box('hs',(x,y,z+1.5),(L_,5,3),wl,None,.04);V=[(x-L_/2-.5,y-3.1,z+2.9),(x+L_/2+.5,y-3.1,z+2.9),(x+L_/2+.5,y,z+4.7),(x-L_/2-.5,y,z+4.7),(x-L_/2-.5,y+3.1,z+2.9),(x+L_/2+.5,y+3.1,z+2.9)];mesh('rf',V,[(0,1,2,3),(3,2,5,4),(0,3,4),(1,5,2)],rf)
            for i in range(6):box('w',(x-5+i*2,y-2.52,z+1.6),(.9,.06,1.3) if i!=3 else (1.1,.06,2.2),dk,None,0);cyl('vp',(x-6.2+i*2.48,y-3.0,z),(x-6.2+i*2.48,y-3.0,z+2.9),.07,wl,None,8)
    tk=mat('ptr',(.26,.20,.14),.95,0,.4,6,.7);lf=mat('plf',(.085,.20,.045),.6,0,.35,3,.1,(.05,.11,.03))
    for i in range(20):x,y=R.uniform(-42,42),R.uniform(-4,54);palm3((x,y,h(x,y)),R.uniform(6,10),tk,lf,i,t)
    x,y=0,1.5;cyl('fp',(x,y,10.5),(x,y,20.5),.06,wl,None,12);V=[(x+.05+3.0*i/16,y+.18*math.sin(i*.7-t*6)*i/16,20.3-2*j) for j in(0,.5,1) for i in range(17)]
    for j,m in((0,mat('fw',(.85,.85,.85),.8,0,.05,3,0)),(1,mat('fr',(.62,.02,.05),.8,0,.1,3,0))):mesh('fl',V,[(j*17+i,j*17+i+1,(j+1)*17+i+1,(j+1)*17+i) for i in range(16)],m,None,(0,0,0),0,True)
    P=[(-5,1.,0),(-4.2,1.9,0),(3.,.4,0),(4.1,1.2,0),(5.2,.2,0),(-1.8,2.4,0),(1.6,2.8,0),(-7,2.6,0)];P=[(a,b,h(a,b)) for a,b,_ in P];[kid(p,1.15+.2*R.random(),i,t*1.2,1,girl=i%2,summer=1,face=1.0+.5*math.sin(i)) for i,p in enumerate(P)];return s
def welcome(t,**k):                                        # the Maharaja from behind, children in front of him, evening sun by the sea
    s=reset(sun_el=12,sun_az=14,sky=.60,exp=.45,energy=6.,suncol=(1,.70,.42),skycol=(.34,.48,.76),**k);g=mat('sand',(.58,.43,.27),.95,0,.25,1.2,.6);grid(lambda x,y:.06*nz.noise((x*.5,y*.5,1))+.012*nz.noise((x*6,y*6,1)),-20,20,-5,16,240,220,g);sea(15.5,600,-260,260,-.05,t,.5)
    raja((.06,0,0),.03,lh=(-.368,.03,.775),rh=(.36,.03,.70));S_=dict(summer=1)
    kid((-.548,.06,0),1.18,2,girl=1,rh=(.248,-.005,.805),tilt=-.05,**S_);kid((.655,.05,0),1.00,0,lh=(-.235,.01,.835),tilt=.20,**S_)
    for i,(x,y,h_,g_) in enumerate([(-1.08,.35,1.30,0),(1.14,.42,1.34,1),(-1.58,.10,1.10,1),(1.66,.20,1.16,0),(-.84,1.15,1.28,1),(.98,1.25,1.22,0),(-1.9,1.1,1.3,0),(2.05,1.2,1.3,1)]):kid((x,y,0),h_,i+3,girl=g_,hatk='cap' if i==3 else None,face=.12*math.sin(i*2),t=t*.2,**S_)
    tk=mat('ptr',(.26,.20,.14),.95,0,.4,6,.7);lf=mat('plf',(.085,.20,.045),.6,0,.35,3,.1,(.05,.11,.03));palm3((-3.9,7.5,0),7.5,tk,lf,3,t);palm3((4.3,9,0),8.4,tk,lf,5,t);palm3((6.2,8,0),7,tk,lf,8,t);fog(200,.0016,(1,.80,.62),30);return s
def football(t,**k):                                       # a leather ball rolls past; children run behind it
    s=reset(sun_el=19,sun_az=-50,sky=.62,exp=.35,energy=6.,suncol=(1,.78,.52),skycol=(.32,.50,.82),**k);random.seed(2);g=mat('dust',(.55,.40,.25),.95,0,.3,2.2,.9,(.40,.28,.17));grid(lambda x,y:.03*nz.noise((x*1.1,y*1.1,1))+.010*nz.noise((x*8,y*8,1)),-9,9,-2.2,10,300,300,g);grid(lambda x,y:-.05,-60,60,9.8,22,4,4,g);sea(22,500,-260,260,-.2,t,.6)
    lt=mat('lth',(.36,.17,.07),.55,0,.4,10,.3,(.22,.10,.045));sm=mat('sm',(.07,.04,.025),.9,0,.2,9,0);x=-.95+t*.75;B=empty((x,.15,.125));b=ball((0,0,0),.115,lt,B,(1,1,1),48)
    for a in range(3):
        for o in(-.055,0,.055):q=math.sqrt(.1155**2-o*o);E=empty();E.parent=B;tube([(q*math.cos(w),q*math.sin(w),o) for w in [2*math.pi*i/24 for i in range(25)]],.0016,sm,E,3);E.rotation_euler=((math.pi/2,0,0),(0,math.pi/2,0),(0,0,0))[a]
    B.rotation_euler=(.2,t*.75/.115,.3);[kid(p,h_,i,t*1.9+i,1.7,girl=g_,summer=1,face=f_,hatk='cap' if i==3 else None) for i,(p,h_,g_,f_) in enumerate([((-1.25+t*.62,1.25+t*.25,0),1.16,0,-.95),((-.35+t*.42,2.05+t*.5,0),1.24,1,-.60),((.55+t*.35,1.75+t*.7,0),1.10,0,-.35),((1.45+t*.20,2.9+t*.4,0),1.30,0,-.2),((-1.0+t*.5,3.3+t*.3,0),1.28,1,-.8)])]
    wl=mat('wl',(.74,.70,.62),.9,0,.18,.8,.3);rf=mat('tile',(.44,.15,.075),.9,0,.35,1.2,.7)
    for x0 in(-9,7):box('hs',(x0,13,1.5),(11,5,3),wl,None,.04);mesh('rf',[(x0-6,9.9,2.9),(x0+6,9.9,2.9),(x0+6,13,4.7),(x0-6,13,4.7)],[(0,1,2,3)],rf)
    return s
def welcome2(t,**k):return welcome(t,**k)
def letter2(t,**k):return letter(t+4.13,**k)
def letter(t,**k):                                         # desk by lamp light: a pouch of coins is pushed back, a city plan stays
    s=reset(sun_el=8,sun_az=200,sky=.05,exp=.95,energy=0,skycol=(.10,.16,.32),**k);table(False);pp=paper_mat();ink=mat('ink',(.05,.03,.02),.8,0,.1,5,0);rd=mat('redl',(.55,.03,.03),.6,0,.1,5,0)
    P=grid(lambda x,y:.004+.0003*nz.noise((x*8,y*8,1)),-.26,.26,-.30,.30,60,60,pp,'plan');R=random.Random(9);X=[-.235+i*.047+R.uniform(-.006,.006) for i in range(11)];Y=[-.27+i*.044+R.uniform(-.005,.005) for i in range(12)];bl=mat('blk',(.50,.27,.14),.95,0,.15,30,.1);gr=mat('prk',(.22,.32,.13),.95,0,.15,30,.1)
    pt=lambda i,j:Vector((X[i]+.016*math.sin(j*.55+.4),Y[j]+.014*math.sin(i*.5)+.006*i*.3,.0046));rv=lambda x:.10-.10*x+.045*math.sin(x*14)        # printed town plan: blocks, streets, a park, a river
    for i in range(10):
        for j in range(11):
            q=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)];c=sum(q,Vector())/4
            if abs(c.y-rv(c.x))<.030 or max(abs(v.x) for v in q)>.25 or max(abs(v.y) for v in q)>.255:continue
            park=(i,j) in((2,3),(3,3),(7,6));V=[c+(v-c)*.80 for v in q]
            if park or R.random()<.35:mesh('b',V,[(0,1,2,3)],gr if park else bl)
            else:
                m1=(V[0]+V[1])/2;m2=(V[3]+V[2])/2;e_=(V[1]-V[0])*.045;mesh('b',[V[0],m1-e_,m2-e_,V[3]],[(0,1,2,3)],bl);mesh('b',[m1+e_,V[1],V[2],m2+e_],[(0,1,2,3)],bl)
    for a,b in(((-.248,-.288),(.248,-.288)),((.248,-.288),(.248,.288)),((.248,.288),(-.248,.288)),((-.248,.288),(-.248,-.288))):tube([(*a,.0048),(*b,.0048)],.0006,ink)
    words('WARSZAWA',.030,ink,(0,.268,.0045),(0,0,0),None,.0001)
    rv_=[(x,rv(x),.0047) for x in [-.246+.0123*k for k in range(41)]];mesh('riv',[(x,y+d,z) for d in(-.019,.019) for x,y,z in rv_],[(k,k+1,42+k,41+k) for k in range(40)],mat('riv',(.10,.22,.31),.6,0,.1,5,0))
    u=max(0,min(1,(t-1.5)/1.5));u=u*u*(3-2*u);lt=mat('pouch',(.20,.075,.035),.75,0,.4,18,.5);go=mat('coin',(.90,.60,.20),.24,1.,.2,40,.1);C=empty((.115+.27*u,-.10-.12*u,0));clay('pch',[((0,0,.032),(0,0,.045),.050,.046),((0,0,.06),(0,0,.095),.034,.018),((0,0,.098),(0,0,.118),.018,.030)],lt,C,.006,5);tube([(.021*math.cos(a),.021*math.sin(a),.094) for a in [2*math.pi*i/20 for i in range(21)]],.0028,mat('crd',(.5,.36,.16),.9,0,.2,20,.2),C)
    for i in range(9):a=R.uniform(0,6);q=R.uniform(.055,.085);cyl('cn',(q*math.cos(a),q*math.sin(a),.008+.0035*(i%2)),(q*math.cos(a)+.0003,q*math.sin(a),.0112+.0035*(i%2)),.0125,go,C,40,None,.0006)
    v=max(0,min(1,(t-5.35)/1.6));
    if v>0:tube([(-.06+.035*math.cos(a),-.03+.030*math.sin(a),.0085) for a in [-1.2+2*math.pi*v*i/40 for i in range(41)]],.0022,rd)
    br=mat('lb',(.75,.48,.16),.25,1.,.3,20,.1);lathe('lamp',[(.0,0),(.05,0),(.05,.008),(.018,.016),(.012,.10),(.030,.115),(.034,.14),(.0,.14)],br,None,60,(-.24,.34,0));lathe('glsl',[(.020,.14),(.032,.17),(.026,.21),(.018,.26)],mat('gl',(1,.80,.5),.1,0,0,1,0,None,2.5),None,48,(-.24,.34,0));point((-.24,.30,.24),8+.4*math.sin(t*9),(1,.62,.30),.03);area((.5,-.5,.7),(0,0,0),5,.5,(.45,.60,1.));area((0,.4,.9),(0,0,0),5,.4,(1,.74,.48));return s
def chair(t,**k):                                          # an empty palace chair at a window over the sea, curtain moves
    s=reset(sun_el=15,sun_az=12,sky=.75,exp=.55,energy=9.,suncol=(1,.72,.45),skycol=(.40,.54,.80),**k);wl=mat('pw',(.50,.42,.32),.9,0,.2,1.2,.3);fl=mat('mar',(.42,.36,.30),.16,0,.3,1.4,.03,(.22,.18,.15));box('f',(0,1,-.05),(8,8,.1),fl,None,0)
    for x in(-2.35,2.35):box('w',(x,4,1.8),(2.9,.3,3.8),wl,None,0)
    box('w',(0,4,3.35),(8,.3,.9),wl,None,0);box('l',(-3.2,1,1.8),(.3,8,3.8),wl,None,0);box('rr',(3.2,1,1.8),(.3,8,3.8),wl,None,0);box('c',(0,1,3.75),(8,8,.1),wl,None,0);sea(30,800,-300,300,-9,t,1.)
    for i in range(9):x=-.88+i*.22;lathe('bal',[(.03,0),(.035,.05),(.055,.18),(.03,.34),(.022,.5),(.04,.62),(.04,.66)],wl,None,20,(x,4.2,.0),1)
    box('rail',(0,4.2,.70),(1.95,.22,.08),wl,None,.02);wd=mat('cw',(.13,.05,.024),.35,0,.4,9,.15,stretch=(1,1,6));rd=mat('vel',(.36,.02,.03),.95,0,.3,30,.3,sheen=1.);go=mat('gd',(.85,.56,.18),.3,1.,.2,20,.1);C=empty((.18,1.95,0));C.rotation_euler=(0,0,.42)
    box('st',(0,0,.47),(.62,.58,.13),rd,C,.045);box('sf',(0,0,.39),(.66,.62,.06),wd,C,.015);box('bk',(0,-.30,.95),(.56,.09,.78),rd,C,.04);box('bf',(0,-.32,.95),(.66,.06,.90),wd,C,.02);ball((0,-.32,1.46),.065,go,C)
    for x in(-.30,.30):
        cyl('lg',(x,.25,0),(x,.25,.40),.026,wd,C,20,.036);cyl('lg',(x,-.28,0),(x,-.30,.5),.030,wd,C,20);tube([(x,-.28,.74),(x,0,.76),(x,.24,.72),(x,.27,.5)],.026,wd,C);ball((x,-.33,1.42),.035,go,C)
    tb=mat('tb',(.68,.10,.08),.9,0,.3,30,.5,sheen=.4)
    for i in range(6):o=lathe('tbn',[(.096,-.024),(.124,-.016),(.132,0),(.124,.018),(.096,.026)],tb,C,48,(0,.02,.56+i*.022),1);o.rotation_euler=(.10*math.sin(i*1.7),.20*(-1)**i,0);o.scale=(1.05-.05*i,1.1-.05*i,1)
    cu=mat('cur',(.66,.60,.50),.9,0,.1,3,.1);cu.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.25
    for sx in(-1,1):grid(lambda x,y:0,0,1,0,1,1,1,None) if 0 else mesh('cur',[(sx*(.95-.50*i/40-.10*math.sin(t*1.3+j*.2)*(j/30)),3.72-.05*math.sin(i*1.1)-.30*(j/30)**2*(.5+.5*math.sin(t*1.6+i*.05)),3.0-2.75*j/30) for j in range(31) for i in range(41)],[(j*41+i,j*41+i+1,(j+1)*41+i+1,(j+1)*41+i) for j in range(30) for i in range(40)],cu,None,(0,0,0),0,True)
    fog(7.5,.010,(1,.86,.68),3.6);return s
_v1=view
def view(w,t,D):
    u=max(0,min(1,t/D));v=e(u)
    C=dict(square=lambda:cam((-.95+.55*v,-2.75+.45*v,1.66+.12*v),(.0,.1,2.22),50,2.75,2.2),square2=lambda:cam((.75-.25*v,-1.95-1.0*v,1.95-.25*v),(0,.1,2.28+.10*v),46,2.1+.9*v,2.4),
     orphans=lambda:cam((-.22+.25*v,-2.05+.35*v,.80),(.02,1.6,.90),38,3.0,2.2),convoy=lambda:cam((2.3-.4*v,-6.4,1.55+.1*v),(-.2,16,2.0),40,16,6),
     camp=lambda:cam((-6+4*v,-17+2*v,21.5+1.2*v),(1,26,9.5),30,26,8),welcome=lambda:cam((-.85+.35*v,-3.75+.55*v,1.30),(.08,2.0,1.16),36,3.7,3.5),welcome2=lambda:cam((1.45-.35*v,-1.75,.72+.05*v),(.10,1.2,1.10),33,1.9,2.6),letter2=lambda:cam((-.10+.03*v,-.34+.04*v,.36-.04*v),(-.055,-.02,.01),42,.46,2.6),
     football=lambda:cam((-.55+t*.45,-1.85,.30),(-.45+t*.62,1.2,.52),34,2.05,3.2),letter=lambda:cam((.02,-.52+.08*v,.62-.03*v),(.02,-.01,.01),40,.80,3.6),
     chair=lambda:cam((-1.15+.35*v,-1.35+.35*v,1.36),(.10,2.6,.98),32,3.5,4.0))
    if w in C:C[w]()
    else:_v1(w,t,D)
def square2(t,**k):return square(t,**k)
def main(G):
    import time
    w,a,b,N,D,O=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6];K=dict(W=int(sys.argv[7]),H=int(sys.argv[8]),samples=int(sys.argv[9])) if len(sys.argv)>7 else {};os.makedirs(O,exist_ok=True)
    for i in range(a,b):
        p=f'{O}/{w}_{i:03d}.jpg'
        if os.path.exists(p):continue
        t=D*i/max(1,N-1);G[w](t,**K);G['view'](w,t,D);shot(p)
if __name__=='__main__':main(globals())
