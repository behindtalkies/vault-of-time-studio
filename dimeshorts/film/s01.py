"""3D shots of Short 01, Nain Singh. python3 s01.py SHOT FIRST LAST N OUTDIR [W H SAMPLES]"""
from kit3d import *
def paper_mat():return mat('paper',(.60,.45,.27),.92,0,.25,1.6,.25,(.42,.29,.15))
def wood():return mat('wood',(.16,.075,.036),.5,0,.5,2.2,.25,(.06,.026,.013),stretch=(1,9,1))
SK=lambda:mat('skin',(.32,.165,.098),.58,0,.16,26,.055,(.265,.130,.075),sss=.08)
def beadset(cols=((.22,.07,.024),(.27,.095,.034),(.16,.05,.02))):
    return [mat('bd%d'%i,c,.26,0,.5,26,.10,tuple(v*.42 for v in c),stretch=(1,1,4)) for i,c in enumerate(cols)],mat('brass',(.78,.50,.15),.24,1.,.25,20,.06),mat('cord',(.34,.03,.03),.9,0,.3,60,.3)
def loop(P,rs,ms,brass,st,big=10,parent=None):           # beads along a closed or open list of points, spaced by their own size
    random.seed(4);i=0;d=0;out=[];L=[0]
    for a,b in zip(P,P[1:]):L.append(L[-1]+(Vector(b)-Vector(a)).length)
    def at(s):
        for k in range(1,len(L)):
            if L[k]>=s:u=(s-L[k-1])/max(1e-9,L[k]-L[k-1]);return Vector(P[k-1]).lerp(Vector(P[k]),u),(Vector(P[k])-Vector(P[k-1])).normalized()
        return Vector(P[-1]),Vector((1,0,0))
    while True:
        g=i%big==0;r=rs*1.32 if g else rs*random.uniform(.95,1.04);d+=r*1.02
        if d>L[-1]-r*.6:break
        p,t=at(d);o=ball(p,r,brass if g else random.choice(ms),parent,(1,1,.90),40);o.rotation_euler=t.to_track_quat('Z','Y').to_euler();out.append(o);d+=r*1.02;i+=1
    tube(P,rs*.16,st,parent,3);return out
def fingers_hand(P,sk,u=0.):
    """right hand seen from the thumb side, holding a string of beads between thumb and first finger. Palm at origin, fingers to +X"""
    c=lambda a,b,r,q:(a,b,r,q)
    th=.006*math.sin(u*math.pi)
    parts=[c((-.105,0,-.012),(-.03,0,0),.030,.036),c((-.03,-.012,.004),(.035,-.022,.012),.032,.024),c((-.03,.014,.0),(.035,.022,.004),.030,.022),
     c((-.035,-.022,.0),(.006,-.052,-.004),.021,.0155),c((.006,-.052,-.004),(.046+th,-.050,-.020),.0150,.0125),c((.046+th,-.050,-.020),(.072+th*1.5,-.040,-.034),.0125,.0100),
     c((.038,-.024,.014),(.080,-.030,.010),.0145,.0125),c((.080,-.030,.010),(.100,-.033,-.016),.0125,.0110),c((.100,-.033,-.016),(.092,-.036,-.040),.0110,.0092),
     c((.040,-.004,.014),(.086,-.006,.006),.0145,.0125),c((.086,-.006,.006),(.100,-.008,-.026),.0125,.0110),c((.100,-.008,-.026),(.082,-.010,-.044),.0108,.0092),
     c((.038,.014,.010),(.080,.016,.0),.0138,.0120),c((.080,.016,.0),(.092,.016,-.030),.0118,.0105),c((.092,.016,-.030),(.072,.014,-.046),.0104,.0090),
     c((.034,.030,.002),(.068,.034,-.008),.0120,.0105),c((.068,.034,-.008),(.076,.034,-.032),.0102,.0092),c((.076,.034,-.032),(.058,.032,-.044),.0092,.0080)]
    o=clay('hand',parts,sk,P,.0028,5)
    nail=mat('nail',(.52,.30,.20),.28,0,.05,5,0)
    for p,r in(((.078+th*1.5,-.049,-.033),(.2,.5,.3)),((.099,-.041,-.036),(.1,1.3,-.1))):n=ball(p,.0078,nail,P,(1,.38,.8));n.rotation_euler=r
    return o
def table(ppr=True):
    wd=wood();box('table',(0,0,-.03),(3,3,.06),wd,None,.004)
    for i in range(-6,7):box('gap',(i*.21,0,.0005),(.003,3,.002),mat('gap%d'%i,(.01,.006,.004),1,0,.1,1,0),None,0)
    if ppr:
        pp=paper_mat();P=grid(lambda x,y:.006+.0022*nz.noise((x*7,y*7,1))+.03*max(0,(abs(x)/.33)-.82)**1.5*3*(1 if x>0 else .5),-.33,.33,-.24,.24,90,70,pp,'paper');P.rotation_euler=(0,0,.16);return P
def beads_table(t,**k):                                    # HOOK: the string lies on a hand-drawn sheet, a lamp flame moves
    s=reset(sun_el=8,sun_az=200,sky=.05,exp=1.0,energy=0,skycol=(.10,.16,.32),**k);table();ms,br,st=beadset()
    P=[]
    for i in range(181):
        a=2*math.pi*i/180;r=.158+.018*math.sin(a*2+.6)+.008*math.sin(a*5);P.append((r*math.cos(a)*1.0,-.02+r*1.12*math.sin(a),.0165))
    loop(P,.0105,ms,br,st)
    ink=mat('ink',(.035,.015,.01),.7,0,.1,5,0);q=[(-.10+.017*i,-.05+.030*math.sin(i*.9)+.006*i,.0098) for i in range(13)]
    for a,b in zip(q,q[1:]):A,B=Vector(a),Vector(b);tube([A.lerp(B,.1),A.lerp(B,.72)],.0012,ink)
    for i in range(5):
        x,y=-.085+i*.042,.045+.008*math.sin(i*2)
        for a,b in(((x-.018,y),(x,y+.028)),((x,y+.028),(x+.018,y)),((x+.003,y+.022),(x+.008,y+.004))):tube([(*a,.0098),(*b,.0098)],.0011,ink)
    for p in(q[0],q[-1]):ball(p,.0055,mat('red',(.5,.03,.02),.5,0,.1,5,0),None,(1,1,.35))
    f=1+.10*math.sin(t*11)+.07*math.sin(t*17.3+1);cup=mat('clay',(.34,.13,.06),.8,0,.3,20,.4);L=empty((-.245,.235,.006));lathe('diya',[(.0,.004),(.030,.004),(.052,.020),(.058,.032),(.054,.032),(.046,.020),(.0,.012)],cup,L)
    lathe('flame',[(.0,.030),(.0045,.034),(.0068,.041),(.0055,.050),(.0025,.060*f),(.0,.068*f)],mat('fl',(1,.42,.08),.5,0,.0,1,0,None,14),L,24,(.004*math.sin(t*9),0,0),1);point((-.245,.235,.095),4.6*f,(1,.60,.28),.012);area((.5,-.5,.7),(0,0,0),5,.5,(.45,.60,1.));area((-.1,.5,.9),(0,0,0),5,.4,(1,.74,.48))
    return s
def hand_beads(t,**k):                                     # a hand moves one bead: one bead = 100 steps
    s=reset(sun_el=22,sun_az=-70,sky=.20,exp=.35,energy=3.6,skycol=(.30,.45,.75),**k);ms,br,st=beadset();P=empty((0,0,0));u=(t*1.0)%1.;u=u*u*(3-2*u)
    fingers_hand(P,SK(),u)
    sl=mat('sleeve',(.24,.032,.028),.95,0,.35,30,.5,(.13,.016,.015),sheen=.3);lathe('cuff',[(.040,-.30),(.050,-.20),(.056,-.11),(.060,-.085),(.055,-.082),(.050,-.11)],sl,P,48,(0,0,0),1).rotation_euler=(0,math.radians(90),0)
    top=Vector((.084,-.038,-.040));Q=[]
    for i in range(121):
        a=i/120;x=-.012+.0*a
        ang=math.pi*(a*2-1);Q.append((top.x-.006+.062*math.sin(ang)*(1-.18*math.cos(ang)),top.y+.012*math.sin(ang*1),top.z-.145-.145*math.cos(ang+math.pi)*1.0))
    sh=u*.0214;Z=Q
    L=[0]
    for a,b in zip(Q,Q[1:]):L.append(L[-1]+(Vector(b)-Vector(a)).length)
    def at(d):
        d%=L[-1]
        for k_ in range(1,len(L)):
            if L[k_]>=d:v=(d-L[k_-1])/max(1e-9,L[k_]-L[k_-1]);return Vector(Q[k_-1]).lerp(Vector(Q[k_]),v)
    n=int(L[-1]/.0214);g=L[-1]/n;w=int(t)
    for i in range(n):m=(i-w)%10==0;ball(at(i*g+sh),.0104*(1.28 if m else 1),br if m else ms[(i-w)*7%3],P,(1,1,.92),36)
    tube(Q+[Q[0]],.0017,st,P,3)
    bg=mat('snowbg',(.62,.70,.82),.9,0,.2,.6,0);grid(lambda x,y:-.9+.25*nz.noise((x*.6,y*.6,2))+max(0,y-1.5)*.28,-9,9,.6,16,80,80,bg);area((-.5,-.8,.5),(0.03,0,-.05),5,.5,(1,.86,.70));return s
def hand_close(t,**k):return hand_beads(t,**k)
def wheel_open(t,**k):                                     # prayer wheel: lid lifts, rolled notes inside
    s=reset(sun_el=8,sun_az=200,sky=.03,exp=.6,energy=0,skycol=(.10,.16,.32),**k);table(False)
    br=mat('brassw',(.72,.45,.14),.30,1.,.45,18,.18,(.28,.15,.05));cp=mat('copper',(.62,.24,.12),.34,1.,.4,18,.15);wd=mat('hand',(.15,.06,.028),.45,0,.5,9,.2,(.06,.022,.011),stretch=(6,6,1));pp=paper_mat();ink=mat('ink',(.035,.015,.01),.8,0,.1,5,0)
    W=empty((0,0,.0));u=max(0,min(1,(t-.5)/1.5));u=u*u*(3-2*u);sp=(1-min(1,t/.6))*2.2
    R=empty((0,0,.155));R.parent=W;R.rotation_euler=(0,0,sp)
    lathe('drum',[(.0,0),(.050,0),(.054,.004),(.054,.012),(.050,.016),(.050,.082),(.054,.086),(.054,.094),(.050,.096),(.046,.096),(.046,.010),(.0,.010)],br,R,96)
    for i in range(14):
        a=2*math.pi*i/14;o=box('orn',(.0515*math.cos(a),.0515*math.sin(a),.049),(.003,.011,.044),cp,R,.001,(0,0,a));ball((.0535*math.cos(a+.22),.0535*math.sin(a+.22),.049),.0042,cp,R)
    for z in(.022,.076):
        for i in range(40):a=2*math.pi*i/40;ball((.0505*math.cos(a),.0505*math.sin(a),z),.0024,br,R,(1,1,1),12)
    lid=empty((0,0,.096));lid.parent=R;lid.location=(.085*u,-.0*u,.096+.075*math.sin(u*math.pi*.62));lid.rotation_euler=(0,1.15*u,0)
    lathe('lid',[(.0,.034),(.006,.033),(.008,.026),(.014,.020),(.034,.012),(.052,.005),(.056,.0),(.056,-.004),(.050,-.004),(.046,.0),(.0,.010)],br,lid,96);ball((0,0,.039),.0075,mat('stone',(.02,.20,.24),.12,0,.3,40,0),lid)
    W.location=(0,0,.16);cyl('stick',(0,0,-.10),(0,0,.155),.0095,wd,W,40,.0085);fist(W,SK(),.0095,.058);sl=mat('sleeve',(.24,.032,.028),.95,0,.35,30,.5,(.13,.016,.015),sheen=.3);A_=empty((-.060,-.022,.018));A_.parent=W;A_.rotation_euler=(.25,math.radians(-148),0);lathe('cuff',[(.040,-.0),(.050,.004),(.052,.02),(.050,.06),(.056,.16),(.064,.32)],sl,A_,48,(0,0,0),1);cyl('ring',(0,0,.143),(0,0,.155),.016,br,W,40)
    w=max(0,min(1,(t-1.5)/1.1));w=w*w*(3-2*w);T=empty((0,0,.030+.060*w));T.parent=R
    V=[];n=150
    for j in(0,1):
        for i in range(n):a=i/n*math.pi*2*4.5;r=.014+.022*i/n;V.append((r*math.cos(a),r*math.sin(a),.074*j))
    o=mesh('roll',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],pp,T,(0,0,0),0,True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.0006
    for j in range(7):
        pts=[((.0369)*math.cos(a),(.0369)*math.sin(a),.012+j*.0085) for a in [(-2.4+i*.11) for i in range(16+j%3*3)]];
        for m_ in range(0,len(pts)-2,3):tube(pts[m_:m_+2],.0006,ink,T)
    area((-.42,-.34,.70),(0,0,.36),7.5,.22,(1,.66,.36));area((.5,.4,.62),(0,0,.36),6,.4,(.35,.52,1.));area((.1,-.6,.22),(0,0,.34),1.6,.4,(1,.7,.45));area((0,.1,1.2),(0,.3,0),9,.5,(1,.62,.34));box('back',(0,.9,.5),(4,.05,2),mat('wallb',(.10,.05,.03),.9,0,.4,1.2,.3),None,0);return s
def height(x,y):
    r=0;a=1.;f=.0034
    for o in range(8):r+=a*(1-abs(nz.noise((x*f,y*f,o*3.1+2)))*1.9);a*=.5;f*=2.05
    d=abs(x-7*math.sin(y*.012));v=min(1,max(0,(d-7)/95))**1.15;fl=.35*nz.noise((x*.10,y*.10,4))+.06*nz.noise((x*.9,y*.9,7))
    return fl*(1-v)+v*max(0,(r-.50))*132+max(0,min(1,(y-330)/260))*max(0,r-.15)*125*(1-v)
def snowmat():
    sn=mat('snow',(.82,.87,.94),.62,0,.05,.6,.35,(.70,.77,.88),sss=.05);n=sn.node_tree.nodes;l=sn.node_tree.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');sp=n.new('ShaderNodeSeparateXYZ');nt=n.new('ShaderNodeTexNoise');nt.inputs['Scale'].default_value=.12;nt.inputs['Detail'].default_value=12;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],nt.inputs['Vector'])
    ad=n.new('ShaderNodeMath');ad.operation='ADD';mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.42;rp=n.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.80;rp.color_ramp.elements[1].position=.96;mx=n.new('ShaderNodeMix');mx.data_type='RGBA'
    l.new(g.outputs['Normal'],sp.inputs[0]);l.new(nt.outputs[0],mu.inputs[0]);l.new(sp.outputs['Z'],ad.inputs[0]);l.new(mu.outputs[0],ad.inputs[1]);l.new(ad.outputs[0],rp.inputs[0]);old=b.inputs['Base Color'].links[0].from_socket;cs=[q for q in mx.inputs if q.type=='RGBA'];cs[0].default_value=(.05,.05,.062,1);l.new(old,cs[1]);l.new(rp.outputs[0],mx.inputs[0]);l.new([q for q in mx.outputs if q.type=='RGBA'][0],b.inputs['Base Color']);return sn
def man(P,t,coat=(.22,.030,.027),hood=(.42,.21,.06),walk=1,stick=1,pack=1,seed=0,hem=0.,amp=1.,head='hat',fur=1,legs=None,belt=1,fat=1.):   # traveller from behind: thick long coat, fur hat, pack roll
    sw=math.sin(t*5.0+seed)*walk;rb=mat('robe%d'%seed,coat,.95,0,.4,7,.5,tuple(v*.45 for v in coat),sheen=.35);hd=mat('hood%d'%seed,hood,.95,0,.4,30,.8,tuple(v*.45 for v in hood),sheen=.4);le=mat('lea%d'%seed,(.085,.045,.025),.6,0,.5,14,.35);sk=SK();fu=mat('fur%d'%seed,(.20,.14,.09),1,0,.6,70,1.,(.05,.035,.022),sheen=.5);lg=mat('leg%d'%seed,legs,.9,0,.3,20,.3) if legs else le
    N=72;V=[];up=lambda z:z if z>.92 else .92-(.92-z)*(.92-.10-hem)/.82;prof=[(.10,.37,.33),(.13,.375,.335),(.35,.335,.30),(.65,.295,.262),(.92,.262,.222),(1.0,.245,.205),(1.03,.245,.203),(1.12,.275,.215),(1.30,.292,.200),(1.40,.268,.180),(1.47,.205,.142),(1.53,.105,.100)]
    for z,rx,ry in prof:
        k0=max(0,1-z/1.02)
        for i in range(N):
            a=2*math.pi*i/N;k=1+(.060*math.sin(a*11+z*2+seed)+.045*math.sin(a*5+1)+.03*math.sin(a*17+z*5))*k0+.012*math.sin(z*26+a*2)*(1-k0);V.append((rx*k*math.cos(a)+.028*sw*k0,ry*k*math.sin(a)+.13*k0*sw*math.cos(a),up(z)))
    mesh('robe',V,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(prof)-1) for i in range(N)],rb,P,(0,0,0),0,True,2)
    if belt:lathe('belt',[(.258,1.0),(.268,1.01),(.268,1.045),(.258,1.055)],hd,P,48).scale=(1,.84,1)
    if fur:lathe('hem',[(.372,.09+hem),(.385,.10+hem),(.385,.15+hem),(.372,.16+hem)],fu,P,48).scale=(1,.90,1)
    ball((0,.03,1.655),.108,sk,P,(.92,1,1.15));clay('neck',[((0,.02,1.48),(0,.03,1.60),.062,.058)],sk,P,.01)
    if head=='hat':
        lathe('hat',[(.118,1.665),(.135,1.68),(.138,1.735),(.122,1.752),(.112,1.755),(.100,1.80),(.055,1.845),(.0,1.853)],hd,P,48,(0,.03,0),1);lathe('brim',[(.118,1.66),(.143,1.668),(.150,1.70),(.143,1.732),(.118,1.738)],fu,P,48,(0,.03,0),1)
        lathe('scarf',[(.085,1.47),(.125,1.475),(.135,1.505),(.120,1.54),(.085,1.545)],hd,P,48,(0,.02,0),1)
    if head=='turban':
        for i in range(6):
            o=lathe('tb',[(.096,-.024),(.124,-.016),(.132,0),(.124,.018),(.096,.026)],hd,P,48,(0,.03,1.70+i*.020),1);o.rotation_euler=(.10*math.sin(i*1.7),.20*(-1)**i,0);o.scale=(1.04-.05*i,1.12-.05*i,1)
        ball((0,.03,1.79),.085,hd,P,(1,1.1,.7));clay('tail',[((0,-.10,1.72),(.01,-.16,1.50),.030,.026),((.01,-.16,1.50),(.0,-.19,1.22),.028,.036)],hd,P,.010)
    if head in('hair','cap','bun','helmet','fedora'):
        hr=mat('hair%d'%seed,(.030,.022,.018) if head!='grey' else (.5,.5,.5),.7,0,.4,60,.6);clay('hr',[((0,.000,1.690),(0,.030,1.715),.112,.104),((0,-.022,1.645),(0,-.030,1.600),.092,.066)],hr,P,.009,6)
        if head=='bun':ball((0,-.115,1.66),.052,hr,P)
        if head=='cap':lathe('cp',[(.112,1.700),(.122,1.706),(.140,1.765),(.120,1.800),(.0,1.806)],hd,P,48,(0,.02,0),1);ball((0,.135,1.712),.075,hd,P,(1,.9,.16))
        if head=='helmet':lathe('hl',[(.170,1.700),(.166,1.706),(.128,1.722),(.126,1.775),(.095,1.825),(.0,1.845)],hd,P,48,(0,.02,0),1)
        if head=='fedora':lathe('fd',[(.195,1.716),(.192,1.722),(.122,1.724),(.118,1.800),(.085,1.822),(.0,1.806)],hd,P,48,(0,.02,0),1)
    for s_ in(1,-1):
        e=(s_*.355,.06-.07*s_*sw,1.13);h=(s_*.335,.27+.07*s_*sw,.99 if s_>0 else .93);clay('arm',[((s_*.235,.0,1.40),e,.088,.074),(e,h,.074,.068)],rb,P,.016,8);clay('hnd',[(h,(h[0],h[1]+.05,h[2]-.01),.040,.034)],sk,P,.008)
        y=.17*amp*s_*sw;lift=max(0,math.cos(t*5.0+seed)*s_)*.06*amp*walk;clay('leg',[((.105*s_,y-.03,.085+lift),(.100*s_,y*.6-.02,.30+hem*.95+lift),.066*fat,.080*fat)],lg,P,.012);clay('boot',[((.105*s_,y-.05,.055+lift),(.105*s_,y+.17,.045+lift),.056,.046)],le if not legs else le,P,.012)
    if pack:
        clay('sack',[((-.10,-.27,1.10),(.10,-.27,1.10),.135,.135),((-.09,-.26,1.30),(.09,-.26,1.30),.120,.120)],le,P,.016,10);cyl('roll',(-.27,-.25,1.46),(.27,-.25,1.46),.072,hd,P,32,None,.02)
        for x in(-.15,.15):tube([(x,-.16,1.46),(x,-.33,1.52),(x,-.41,1.3),(x,-.40,1.1),(x,-.3,.97)],.010,mat('strap%d%d'%(seed,x>0),(.05,.03,.02),.7,0,.2,9,.2),P)
    if stick:cyl('staff',(.385,.40+.07*sw,0),(.345,.31+.05*sw,1.66),.017,mat('stf',(.16,.085,.04),.7,0,.4,9,.3,stretch=(3,3,1)),P,14,.014)
def snowpass(t,**k):                                       # he walks up the pass, footprints behind him
    s=reset(sun_el=21,sun_az=-128,sky=.62,exp=.95,energy=7.5,suncol=(1,.76,.52),skycol=(.26,.42,.74),**k);sn=snowmat();yy=t*.95
    grid(lambda x,y:height(x,y)-.30,-480,480,26,920,460,430,sn);grid(lambda x,y:height(x,y)-.03,-80,80,-14,46,300,120,sn)
    F=[(.11*(1 if i%2 else -1)+.02*math.sin(i*3),-7.6+i*.37) for i in range(60)];F=[(x,y) for x,y in F if y<yy-.35]
    def near(x,y):
        z=height(x,y)
        for a,b in F:
            dx,dy=(x-a)/.075,(y-b)/.16;d=dx*dx+dy*dy
            if d<2.4:z+=-.070*max(0,1-d)**.8 if d<1 else .008*(1-(d-1)/1.4)
        return z
    grid(near,-2.6,2.6,-8,7,300,760,sn);P=empty((0,yy,height(0,yy)-.05));man(P,t);fog(1900,.00042,(.74,.80,.94),240);return s
def temple(c,w,d,h,P,white,red,win,gold,lv=3):
    x,y,z=c
    def tp(x0,y0,z0,w0,d0,h0,m,k=.90):
        V=[(a*w0/2*q,b*d0/2*q,zz) for zz,q in((0,1),(h0,k)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];return mesh('wall',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m,P,(x0,y0,z0),.15)
    tp(x,y,z,w,d,h,white);tp(x,y,z+h-h*.10,w*.915,d*.915,h*.10,red,.985)
    for r in range(lv):
        n=max(2,int(w/3.2));zz=h*(.34+.20*r);ww=w*(1-.10*zz/h)
        for i in range(n):
            X=x+(i-(n-1)/2)*ww/n*.94;Y=y-d/2*(1-.10*zz/h);box('fr',(X,Y-.02,z+zz),(1.35,.25,1.9),mat('blk',(.02,.015,.015),.8,0,.1,1,0) if 'blk' not in bpy.data.materials else bpy.data.materials['blk'],P,.02);box('w',(X,Y-.12,z+zz-.05),(.85,.2,1.35),win if (i*7+r*3+int(x))%5<2 else bpy.data.materials['blk'],P,.01);box('aw',(X,Y-.35,z+zz+1.0),(1.6,.7,.16),red,P,.02)
def lhasa(t,**k):                                          # night: a great white palace on the hill, he watches the stars from a roof
    s=reset(sun_el=38,sun_az=-146,sky=.22,exp=.80,energy=.95,suncol=(.56,.72,1.),skycol=(.030,.070,.22),**k);P=empty();random.seed(3)
    wh=mat('white',(.62,.58,.52),.9,0,.22,.35,.3);rd=mat('maroon',(.20,.032,.026),.9,0,.3,.8,.3);wi=mat('win',(1,.46,.12),.5,0,0,1,0,None,3.2);go=mat('gold',(.85,.55,.16),.28,1.,.2,3,.05);rk=mat('rock',(.16,.135,.12),.95,0,.4,.10,1.,(.07,.06,.055))
    hill=lambda x,y:62*math.exp(-((x/95)**2+((y-250)/46)**2)*1.25)*(1+.10*nz.noise((x*.04,y*.04,1)))+1.6*nz.noise((x*.12,y*.12,3));grid(hill,-320,320,60,420,300,170,rk)
    grid(lambda x,y:-4+max(0,y-420)*.42*max(0,.55+1.1*nz.noise((x*.0035,y*.0035,5)))+18*nz.noise((x*.02,y*.02,8))*min(1,max(0,(y-420)/200)),-1100,1100,410,1500,240,130,mat('mtn',(.10,.12,.18),1,0,.3,.02,.5))
    for x,w,h in((-62,34,22),(-34,30,30),(34,30,30),(62,34,22),(0,44,36)):temple((x,212-abs(x)*.05,40-abs(x)*.16),w,26,h,P,wh,rd,wi,go,4)
    temple((0,224,62),40,26,34,P,rd,rd,wi,go,5)
    for x in(-12,0,12):
        V=[(-5,-5,0),(5,-5,0),(5,5,0),(-5,5,0),(-2.2,-.3,3.4),(2.2,-.3,3.4),(2.2,.3,3.4),(-2.2,.3,3.4)];mesh('roof',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],go,P,(x,216,96),.1)
    for i in range(70):
        x=random.uniform(-120,120);y=random.uniform(62,175);w=random.uniform(6,12);h=random.uniform(4,7.5)
        if abs(x)<9 and y<90:continue
        temple((x,y,hill(x,y)-.5),w,random.uniform(6,10),h,P,wh,rd,wi,go,1)
    Y=-.2;rf=mat('roofm',(.24,.18,.13),.95,0,.3,1.2,.5);box('rf',(0,6,8.9),(30,20,.5),rf,None,.05);box('pw',(0,15.6,9.45),(30,.5,.7),wh,None,.06);box('pw2',(0,15.6,9.86),(30,.66,.14),rd,None,.03)
    M=empty((.62,8.6,9.15));man(M,0.,walk=0,stick=0,pack=0);br=mat('br2',(.8,.52,.17),.25,1.,.2,20,.05)
    bw=lathe('bowl',[(.0,.0),(.07,.0),(.13,.05),(.155,.10),(.145,.10),(.12,.055),(.0,.02)],mat('bowlw',(.20,.085,.04),.4,0,.4,12,.2),None,64,(-.35,8.9,9.62));box('cr',(-.35,8.9,9.38),(.7,.6,.47),mat('crate',(.20,.11,.055),.8,0,.5,5,.3,stretch=(1,8,1)),None,.02);lathe('merc',[(.0,.062),(.128,.062)],mat('merc',(.8,.85,.95),.03,1.,0,1,0),None,64,(-.35,8.9,9.62))
    lan=point((-.72,8.45,9.98),13,(1,.55,.22),.04);r=random.Random(5)
    st=mat('star',(.85,.92,1),.5,0,0,1,0,None,26.)
    me=bpy.data.meshes.new('st');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1);bm.to_mesh(me);bm.free();me.materials.append(st)
    for i in range(900):
        a=r.uniform(-.75,.75);e=r.uniform(.14,1.1);R_=3000;o=link(bpy.data.objects.new('s',me));o.location=(R_*math.sin(a)*math.cos(e),R_*math.cos(a)*math.cos(e),R_*math.sin(e));c=r.uniform(.6,1.7)*(1.9 if r.random()<.05 else 1)*(1+.18*math.sin(t*4+i));o.scale=(c,c,c)
    return s
def medal(t,**k):                                          # gold medal turns on dark cloth
    s=reset(sun_el=8,sun_az=200,sky=.05,exp=.5,energy=0,skycol=(.10,.15,.30),**k);go=mat('goldm',(.95,.62,.20),.20,1.,.18,30,.05);go2=mat('gold2',(.80,.48,.13),.34,1.,.2,40,.08)
    cl=mat('velvet',(.030,.045,.13),1,0,.3,14,.3,(.012,.018,.06),sheen=1.);grid(lambda x,y:.010*nz.noise((x*5,y*5,1))+.018*abs(nz.noise((x*2.2+y,y*2.2,4))),-.8,.8,-.6,.8,160,160,cl)
    M=empty((0,0,.078));M.rotation_euler=(math.radians(78),0,math.radians(-34+26*min(1,t/2.6)))
    lathe('disc',[(.0,-.0035),(.061,-.0035),(.064,-.0045),(.068,-.004),(.070,0),(.068,.004),(.064,.0045),(.061,.0035),(.0,.0035)],go,M,160)
    for i in range(72):a=2*math.pi*i/72;ball((.0585*math.cos(a),.0585*math.sin(a),.0036),.0014,go2,M,(1,1,.7),12)
    def line(P,r=.0011):return tube([(x,y,.0040) for x,y in P],r,go2,M)
    # raised globe with a walking line: our own design, not the real medal's face
    lathe('glb',[(.0,.0075),(.014,.0072),(.026,.0058),(.0335,.0036)],go2,M,96)
    for q in(-.6,-.3,0,.3,.6):tube([(.0335*math.sin(a)*q*1.3,.0335*math.cos(a),.0042+.0038*max(0,1-(abs(math.cos(a)))**2)) for a in [math.pi*j/16 for j in range(17)]],.0005,go,M)
    for z_ in(-.016,0,.016):w=math.sqrt(.0335**2-z_*z_);tube([(w*math.cos(a),z_,.0042+.0036*math.sin(a)) for a in [math.pi*j/16 for j in range(17)]],.0005,go,M)
    for s_ in(-1,1):
        for i in range(11):
            a=math.radians(-78+i*15)*s_+(-math.pi/2+math.pi/2 if s_>0 else math.pi);a=math.radians(-90)+s_*math.radians(14+i*13);x,y=.0470*math.cos(a),.0470*math.sin(a);o=ball((x,y,.0042),.0052,go2,M,(1,.42,.35),16);o.rotation_euler=(0,0,a+s_*1.0)
    cyl('bar',(0,.070,0),(0,.079,0),.004,go,M);lathe('ring',[(.0,0)],go,M) if 0 else None
    area((-.45,-.30,.55),(0,0,.08),8,.20,(1,.80,.55));area((.55,.2,.40),(0,0,.08),7,.25,(.45,.62,1.));area((0,-.6,.25),(0,0,.08),2.2,.5,(1,.85,.65));return s
def school(t,**k):                                         # a hill-village schoolroom, 1860s: window light, slates, the teacher from behind at a wall map
    s=reset(sun_el=27,sun_az=72,sky=1.0,exp=.95,energy=22,suncol=(1,.80,.55),skycol=(.52,.64,.84),**k);random.seed(5)
    wl=mat('mud',(.52,.38,.25),.95,0,.35,1.6,.5,(.36,.25,.16));wd=wood();st=mat('slate',(.045,.05,.055),.55,0,.3,9,.15);ch=mat('chalk',(.78,.77,.72),.95,0,.2,30,.3);fl=mat('floor',(.30,.20,.125),.95,0,.35,1.3,.6)
    box('floor',(0,1,-.05),(7,8,.1),fl,None,0);box('back',(0,3.6,1.6),(7,.3,3.4),wl,None,0);box('left',(-2.5,1,1.6),(.3,8,3.4),wl,None,0)
    for a in((0,1.,.35),(0,1.,2.75)):box('r',(2.3,a[1],a[2]),(.3,8,.9 if a[2]<1 else 1.3),wl,None,0)     # right wall with a long window
    for y in(-2.4,.35,2.9):box('r2',(2.3,y,1.45),(.3,1.5,1.5),wl,None,0)
    for y in(-.95,1.63):[box('bar',(2.3,y+d,1.45),(.05,.05,1.5),wd,None,.005) for d in(-.3,0,.3)]
    for i in range(7):cyl('beam',(-2.6,-2+i*1.0,3.05),(2.4,-2+i*1.0,3.05),.075,wd,None,16)
    box('ceil',(0,1,3.2),(7,8,.1),wd,None,0)
    pp=paper_mat();mp=grid(lambda x,y:.006*math.sin(x*6)+.004*nz.noise((x*4,y*4,2)),-.82,.82,-.62,.62,60,50,pp,'map');mp.rotation_euler=(math.radians(90),0,0);mp.location=(-.35,3.42,1.72)
    for z in(1.08,2.36):cyl('rod',(-1.23,3.40,z),(.53,3.40,z),.022,wd,None,16)
    ink=mat('ink',(.05,.025,.015),.8,0,.1,5,0);L=[[(-.70,-.10),(-.5,.05),(-.28,.02),(-.05,.12),(.2,.08),(.45,.2),(.70,.17)],[(-.62,.38),(-.42,.33),(-.3,.42)],[(-.55,-.42),(-.32,-.28),(-.2,-.45),(0,-.30),(.18,-.48),(.45,-.34)],[(-.28,.02),(-.2,-.2),(-.32,-.28)]]
    for q in L:tube([(x-.35,3.40,y+1.72) for x,y in q],.0055,ink)
    for r in range(2):
        for c in range(3):
            x,y=-1.35+c*1.05,.2+r*1.05;box('desk',(x,y,.36),(.78,.36,.04),wd,None,.006);[box('leg',(x+a,y,.17),(.05,.30,.34),wd,None,.005) for a in(-.33,.33)]
            o=box('sl',(x-.12,y,.392),(.30,.21,.012),st,None,.003);o.rotation_euler=(0,0,random.uniform(-.25,.25));f=box('fr',(x-.12,y,.390),(.34,.25,.010),wd,None,.003);f.rotation_euler=o.rotation_euler
            for j in range(3):tube([(x-.23,y+.05-j*.045,.400),(x-.12,y+.055-j*.045,.400),(x-.03+.02*j,y+.05-j*.045,.400)],.0022,ch)
            cyl('ch',(x+.17,y-.02,.388),(x+.23,y+.02,.388),.007,ch,None,12)
    for i in range(5):box('bk',(1.62,2.2,.10+i*.055),(.34,.25,.05),mat('bk%d'%i,[(.25,.05,.04),(.07,.12,.16),(.28,.18,.07),(.10,.14,.07),(.20,.09,.05)][i],.7,0,.4,9,.2),None,.006,(0,0,i*.3-.5))
    M=empty((.42,2.35,0));M.rotation_euler=(0,0,.22);man(M,0.,coat=(.050,.060,.105),hood=(.055,.045,.045),walk=0,stick=0,pack=0,seed=2);fog(7,.006,(1,.90,.75),3.3);area((-1.2,-2.2,2.7),(0,2.5,1.2),90,1.6,(1,.86,.68));area((1.9,1.2,2.2),(-.3,3.4,1.6),45,.8,(1,.88,.70));return s
def steps(t,**k):                                          # only boots and the hem of the coat: equal steps along a dusty trail
    s=reset(sun_el=17,sun_az=-118,sky=.42,exp=.55,energy=7.,suncol=(1,.74,.48),skycol=(.32,.46,.74),**k);random.seed(8);yy=t*.84
    g=mat('trail',(.42,.31,.21),.95,0,.35,2.2,.9,(.27,.19,.125));h=lambda x,y:.035*nz.noise((x*1.7,y*1.7,3))+.012*nz.noise((x*9,y*9,1))+.35*max(0,abs(x)-1.1)**1.3*(1+.5*nz.noise((x,y,7)))
    FP=[(.105*(1 if i%2 else -1),-1.6+i*.50) for i in range(20)];FP=[(x,y) for x,y in FP if y<yy-.28]
    def hh(x,y):
        z=h(x,y)
        for a,b in FP:
            d=((x-a)/.062)**2+((y-b)/.15)**2
            if d<2:z+=-.022*max(0,1-d)**.5 if d<1 else .007*(1-(d-1))
        return z
    grid(h,-30,30,4.2,70,160,160,g);grid(hh,-2.4,2.4,-2.6,4.3,300,440,g)
    st=[mat('st%d'%i,c,.9,0,.4,7,.6) for i,c in enumerate([(.30,.27,.25),(.22,.19,.17),(.38,.33,.28)])]
    for i in range(170):
        x,y=random.uniform(-2.3,2.3),random.uniform(-2.3,9);r=random.uniform(.008,.03)*(2.6 if abs(x)>1. and random.random()<.25 else 1)
        if abs(x)<.25:continue
        o=ball((x,y,h(x,y)+r*.3),r,random.choice(st),None,(1,random.uniform(.7,1.3),random.uniform(.55,.8)),12);o.rotation_euler=(random.random(),random.random(),random.random()*6)
    mt=mat('mts',(.40,.42,.50),1,0,.3,.01,.3,(.24,.27,.35));grid(lambda x,y:-2+70*max(0,.2+nz.noise((x*.006,y*.006,4))+.5*nz.noise((x*.015,y*.015,2)))*min(1,(y-70)/160),-420,420,70,520,200,120,mt)
    P=empty((0,yy,h(0,yy)-.02));man(P,t*.62,stick=1,pack=0,hem=.27,amp=1.75);fog(900,.0009,(.95,.82,.68),120);return s
def hand_night(t,**k):                                     # Lhasa: the same hand by lantern light; a stranger's shadow slides over it
    s=reset(sun_el=8,sun_az=200,sky=.10,exp=1.15,energy=0,skycol=(.06,.12,.30),**k);ms,br,st=beadset();P=empty((0,0,0));tr=.0009*math.sin(t*31)
    P.location=(tr,0,tr);fingers_hand(P,SK(),0)
    sl=mat('sleeve',(.24,.032,.028),.95,0,.35,30,.5,(.13,.016,.015),sheen=.3);lathe('cuff',[(.040,-.30),(.050,-.20),(.056,-.11),(.060,-.085),(.055,-.082),(.050,-.11)],sl,P,48,(0,0,0),1).rotation_euler=(0,math.radians(90),0)
    Q=[];tx,ty,tz=.084,-.038,-.040
    for i in range(121):ang=math.pi*(i/60-1);Q.append((tx-.006+.062*math.sin(ang)*(1-.18*math.cos(ang)),ty+.012*math.sin(ang),tz-.145+.145*math.cos(ang)))
    loop(Q,.0104,ms,br,st,10,P)
    wl=mat('wallw',(.50,.42,.33),.95,0,.35,1.5,.6,(.34,.27,.20));box('wall',(0,1.15,0),(5,.1,4),wl,None,0);lp=point((-.50,-.55,.40),15,(1,.58,.27),.03);point((-1.1,.55,.5),26,(1,.55,.25),.05);area((.6,-.3,.5),(0,0,-.1),.9,.4,(.35,.52,1.))
    dk=mat('dkman',(.02,.016,.015),1,0,.1,2,0);x=1.7-1.15*max(0,min(1,t/2.2));H_=empty((x-1.02,.62,-1.02));man(H_,0.,coat=(.055,.045,.06),hood=(.09,.05,.03),walk=0,stick=1,pack=0,seed=4);return s
def stars(t,**k):return lhasa(t,**k)
def last(t,**k):                                           # dawn, wide: a small man and a long line of footprints
    return snowpass(t+3.,**k)
e=lambda u:u*u*(3-2*u)
def view(w,t,D):
    u=max(0,min(1,t/D));v=e(u)
    if w=='beads_table':cam((.02,-.40-.18*v,.22+.50*v),(0,-.085+.095*v,.01),44-2*v,.38+.42*v,3.6)
    if w=='hand_close':cam((.120-.01*v,-.36+.03*v,-.045),(.082,0,-.058),54,.33-.03*v,3.0)
    if w=='hand_beads':cam((.075-.02*v,-.50+.05*v,.02-.01*v),(.055,0,-.085),50,.44-.05*v,3.2)
    if w=='wheel_open':cam((-.05+.07*v,-.58+.07*v,.52+.03*v),(.004,0,.342+.02*v),46,.60,3.2)
    if w=='snowpass':cam((1.25-.3*v,-5.8+.95*t,1.55+.15*v),(.25,6+.3*t,2.45),32,6.0,4.5)
    if w=='lhasa':cam((-.25+.35*v,3.6+.5*v,10.75+.05*v),(.1,40,19.5+1.5*v),33,5.2,7)
    if w=='medal':cam((.03-.05*v,-.44+.03*v,.19),(0,0,.074),58,.45,4)
    if w=='school':cam((-.95+.35*v,-2.15+.35*v,1.50),(.10,2.6,1.28),30,4.6,5)
    if w=='steps':cam((.95-.12*v,-1.85+.84*t,.26),(-.02,.25+.84*t,.40),40,2.25,3.2)
    if w=='hand_night':cam((.085-.02*v,-.50+.07*v,-.01),(.055,0,-.085),46,.44-.07*v,2.8)
    if w=='stars':cam((-.55+.25*v,6.05+.15*v,10.72+.05*v),(.30-.05*v,11.5,11.15+.35*v),32,2.7,3.2)
    if w=='last':cam((3.5-1.0*v,-12.5+.95*t*.2,6.5+2.5*v),(.3,26,7.5+3*v),30,14,8)
if __name__=='__main__':
    import time
    w,a,b,N,D,O=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6];K=dict(W=int(sys.argv[7]),H=int(sys.argv[8]),samples=int(sys.argv[9])) if len(sys.argv)>7 else {};os.makedirs(O,exist_ok=True)
    for i in range(a,b):
        p=f'{O}/{w}_{i:03d}.jpg'
        if os.path.exists(p):continue
        q=time.time();t=D*i/max(1,N-1);globals()[w](t,**K);view(w,t,D);shot(p);print(w,i,'%.1f s'%(time.time()-q),flush=True)
