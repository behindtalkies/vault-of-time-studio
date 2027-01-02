"""Better people for the 3D shots, always seen from behind or far away. Metres, Z up, facing +y."""
from kit3d import *
def M_(n,*a,**k):return bpy.data.materials.get(n) or mat(n,*a,**k)
def strands(C,r,P,m,n=900,seed=0,down=.10,part=0,wild=.012,zmin=-.55,w=.0016):   # hair: fine strands lying on the head and falling down the back
    R=random.Random(seed);cu=bpy.data.curves.new('hair','CURVE');cu.dimensions='3D';cu.bevel_depth=w;cu.bevel_resolution=1;cu.resolution_u=2
    top=Vector((.02,-.25,1)).normalized()
    for i in range(n):
        a=R.uniform(0,2*math.pi);d0=R.uniform(0,.9);s=cu.splines.new('POLY');K=7;s.points.add(K-1);L=R.uniform(.5,1.)*1.15
        for j in range(K):
            th=d0+L*j/(K-1);v=Vector((math.sin(th)*math.sin(a),math.sin(th)*math.cos(a),math.cos(th)));v=Vector((v.x,v.y-.25*math.cos(th),v.z)).normalized();z=v.z
            q=Vector(v)*(r*(1.03+.05*R.random()))+Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)))*wild*.25*(j/K)
            if v.y>.35 and z<.45:q=Vector((0,0,0))+Vector((v.x,.35,max(.45,z))).normalized()*r*1.04
            if z<zmin:q=Vector((q.x,q.y-.006,r*zmin-(zmin-z)*down))
            s.points[j].co=(q.x+C[0],q.y+C[1],q.z*1.08+C[2],1);s.points[j].radius=1-.5*j/K
    o=link(bpy.data.objects.new('hair',cu));cu.materials.append(m);o.parent=P;return o
def coat(name,prof,m,P,N=96,sw=0,fold=.06,seed=0,top=.0,zf=.62):      # wool coat: soft folds that start at the waist
    V=[]
    for z,rx,ry,dy in prof:
        k0=max(0,1-z/zf)**.8
        for i in range(N):
            a=2*math.pi*i/N;g=math.sin(a*6+seed+.6*math.sin(a*2))*.8+math.sin(a*13+seed*2)*.35;k=1+fold*g*k0+.010*math.sin(z*38+3*math.sin(a*2+seed));V.append((rx*k*math.cos(a)+.02*sw*k0,ry*k*math.sin(a)+dy+.06*k0*sw*math.cos(a),z))
    return mesh(name,V,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(prof)-1) for i in range(N)],m,P,(0,0,0),0,True,2)
COATS=[(.24,.17,.11),(.13,.15,.10),(.085,.11,.19),(.20,.145,.085),(.115,.050,.045),(.12,.12,.125)]
HAIRS=[(.10,.055,.026),(.30,.19,.085),(.045,.026,.016),(.20,.11,.045)]
def kid(loc,h=1.25,i=0,t=0,walk=0,girl=0,hatk=None,face=0,lh=None,rh=None,case=0,summer=0,tilt=0.,col=None,scarf=1):
    """lh, rh = where the left and right hand are, in the child's own space at h=1.25 (None = hanging)"""
    P=empty(loc);q=h/1.25;P.scale=(q,q,q);P.rotation_euler=(0,0,face);sw=math.sin(t*6+i*1.9)*walk;ph=math.cos(t*6+i*1.9)
    c=col or COATS[i%6];wl=mat('wool%d'%i,c,1.,0,.30,34,.40,tuple(v*.62 for v in c),sheen=.8) if not summer else mat('cot%d'%i,c,.9,0,.12,10,.25);sk=M_('kskin',(.62,.36,.24),.55,0,.12,18,.05,sss=.12);hr=mat('khair%d'%i,HAIRS[i%4],.42,0,.35,30,0);sh=M_('kshoe',(.050,.028,.018),.45,0,.5,16,.3);so=mat('ksock%d'%i,(.33,.30,.26) if i%2 else (.12,.10,.09),1,0,.3,60,.8) if not summer else M_('ksock',(.55,.50,.43),1,0,.2,60,.5)
    hem=.40 if not summer else (.50 if girl else .58)
    if not summer:coat('coat',[(hem,.190,.155,.0),(hem+.02,.192,.157,0),(.50,.174,.143,0),(.62,.155,.125,0),(.68,.148,.118,0),(.78,.158,.118,-.004),(.86,.160,.112,-.008),(.915,.140,.095,-.006),(.945,.095,.072,.0),(.965,.055,.052,.006)],wl,P,96,sw,.055,i)
    else:
        coat('shirt',[(.56,.128,.100,0),(.60,.126,.098,0),(.70,.130,.098,0),(.80,.140,.100,-.004),(.87,.142,.096,-.006),(.915,.125,.082,-.006),(.945,.080,.060,0),(.962,.048,.046,.006)],wl,P,96,sw,.02,i)
        bt=mat('bot%d'%i,[(.10,.09,.07),(.06,.08,.13),(.20,.15,.09),(.26,.07,.06)][i%4],.95,0,.25,20,.4)
        if girl:coat('skirt',[(.42,.190,.160,0),(.44,.190,.160,0),(.52,.160,.130,0),(.61,.128,.100,0),(.625,.126,.098,0)],bt,P,96,sw,.10,i,zf=.62)
        else:
            clay('shorts',[((-.022,.0,.555),(.022,0,.555),.096,.096)]+[((.060*s,0,.55),(.070*s,.10*s*sw*.5,.46),.072,.076) for s in(1,-1)],bt,P,.009,6)
    # back of the coat: seam, half belt, buttons, collar
    if not summer:
        tube([(0,-.1195-.004,.80),(0,-.121,.72),(0,-.1215,.66),(0,-.135,.56),(0,-.158,.45)],.0022,wl,P);tube([(x,-(.123**2-(x*.83)**2)**.5-.004,.685) for x in [-.075+.0125*j for j in range(13)]],.011,wl,P)
        for x in(-.07,.07):ball((x,-.117,.685),.009,sh,P,(1,.5,1))
        o=lathe('collar',[(.060,.930),(.096,.915),(.104,.922),(.078,.968),(.060,.985)],wl,P,64,(0,-.002,0),1);o.scale=(1,.85,1)
    if scarf and not summer:
        sc=mat('scf%d'%i,[(.34,.055,.045),(.30,.28,.24),(.10,.14,.22),(.35,.22,.06)][i%4],1,0,.3,70,1.,sheen=.6)
        for j in range(3):o=lathe('sc',[(.050,-.016),(.070,-.014),(.078,0),(.070,.014),(.050,.016)],sc,P,48,(0,.004,.962+j*.020),1);o.rotation_euler=(.10*math.sin(j*2+i),.12*(-1)**j,0)
        clay('sct',[((.045,-.065,.97),(.060,-.125,.88),.018,.021),((.060,-.125,.88),(.064,-.135,.74),.020,.024)],sc,P,.006,3)
    # head
    Hd=empty((0,.012,1.085));Hd.parent=P;Hd.rotation_euler=(tilt,0,.12*math.sin(i*2.3));clay('hd',[((0,.0,.012),(0,.004,.030),.084,.086),((0,.030,-.045),(0,.040,-.030),.050,.055)],sk,Hd,.007,5);clay('nk',[((0,0,.93),(0,.006,1.03),.038,.038)],sk,P,.006)
    for s in(1,-1):ball((.084*s,.008,-.006),.021,sk,Hd,(.45,.8,1.1),20)
    ball((0,-.003,.024),.089,hr,Hd,(1,1.02,1.03));strands((0,0,.022),.090,Hd,hr,1100 if not hatk else 700,i,.10 if not girl else .16,zmin=-.62 if not girl else -.75)
    if girl:
        for s in(1,-1):
            B=[(.055*s,-.060,-.045),(.070*s,-.085,-.085),(.074*s,-.098,-.130),(.074*s,-.104,-.175),(.072*s,-.106,-.215)]
            for j in range(13):
                u=j/12*(len(B)-1);k=min(int(u),len(B)-2);p=Vector(B[k]).lerp(Vector(B[k+1]),u-k);ball(p+Vector((.0055*(-1)**j,0,0)),.0150-.0004*j,hr,Hd,(1,.85,.8),14)
            rb_=M_('ribbon',(.45,.05,.05),.7,0,.2,20,.2);ball(Vector(B[-1])+Vector((-.013,0,-.002)),.013,rb_,Hd,(1.3,.5,.8),12);ball(Vector(B[-1])+Vector((.013,0,-.002)),.013,rb_,Hd,(1.3,.5,.8),12)
    if hatk=='cap':
        cm=mat('cap%d'%i,(.10,.085,.07),1,0,.35,40,.8,sheen=.5);o=lathe('cp',[(.096,.040),(.101,.044),(.120,.082),(.112,.108),(.070,.122),(.0,.124)],cm,Hd,64,(0,-.006,0),1);o.rotation_euler=(-.06,.05,0);ball((0,.105,.050),.062,cm,Hd,(1,.8,.14));ball((0,-.006,.126),.008,cm,Hd)
    if hatk=='beret':cm=mat('ber%d'%i,(.16,.045,.05) if i%2 else (.05,.06,.10),1,0,.3,50,.8,sheen=.6);o=lathe('be',[(.088,.040),(.094,.046),(.125,.078),(.118,.100),(.070,.112),(.0,.112)],cm,Hd,64,(.012,-.008,0),2);o.rotation_euler=(-.10,.16,0);cyl('bs',(.012,-.012,.110),(.012,-.014,.124),.004,cm,Hd,10)
    # arms, hands, legs
    for s,g in((-1,lh),(1,rh)):
        a=Vector((.128*s,-.002,.885));hn=Vector(g) if g else Vector((.178*s,.035-.09*s*sw,.575));el=a.lerp(hn,.50)+Vector((.022*s,-.030,-.012)) ;f=(hn-el).normalized();w0=hn-f*.045
        if summer:clay('slv',[(a,a.lerp(el,.75),.046,.042)],wl,P,.007,5);clay('arm',[(a.lerp(el,.6),el,.029,.026),(el,hn-f*.02,.026,.019)],sk,P,.006,5)
        else:clay('slv',[(a,el,.050,.042),(el,w0,.042,.036)],wl,P,.007,6);o=cyl('cuf',w0-f*.022,w0+f*.004,.0405,wl,P,32,None,.005)
        sd=Vector((0,1,0));C=[(hn-f*.03,hn,.017,.021)]
        for j in range(4):b=hn+sd*(-.016+.0108*j);C+=[(b,b+f*.030+Vector((-.004*s,0,0)),.0070,.0066),(b+f*.030+Vector((-.004*s,0,0)),b+f*.048+Vector((-.012*s,0,0)),.0064,.0054)]
        C+=[(hn+sd*.016-f*.006,hn+sd*.030+f*.020,.0075,.0062)];clay('hnd',C,sk,P,.0030,4)
        y=.14*s*sw;lf=max(0,ph*s)*.05*walk;kn=(.066*s,y*.45+.02*walk*max(0,ph*s),.33+lf*.6);ft=(.068*s,y-.02,.085+lf)
        clay('leg',[((.060*s,0,.56),kn,.056,.043),(kn,(.067*s,y*.75-.018,.20+lf),.041,.041),((.067*s,y*.75-.018,.20+lf),ft,.040,.029)],so if not summer else sk,P,.007,5)
        if summer:clay('sok',[((.067*s,y-.019,.135+lf),ft,.034,.032)],so,P,.006,4)
        clay('sho',[((.068*s,y-.030,.040+lf),(.070*s,y+.03,.040+lf),.033,.034),((.070*s,y+.03,.040+lf),(.074*s,y+.095,.032+lf),.033,.027),((.068*s,y-.022,.06+lf),(.068*s,y-.020,.095+lf),.034,.033)],sh,P,.006,5);box('sol',(.071*s,y+.032,.010+lf),(.064,.185,.016),M_('ksol',(.02,.014,.01),.8),P,.007)
    if case:
        cs=mat('case%d'%i,[(.17,.080,.038),(.10,.060,.038),(.23,.145,.075)][i%3],.55,0,.5,12,.35);hn=Vector(rh) if rh else Vector((.178,.035-.09*sw,.575));cx,cy,cz=hn.x+.008,hn.y,hn.z-.195;box('cs',(cx,cy,cz),(.105,.34,.23),cs,P,.014);ir=M_('csm',(.30,.24,.16),.35,1.,.4,20,.1);tube([(cx,cy-.06,cz+.113),(cx,cy-.05,cz+.155),(cx,cy+.05,cz+.155),(cx,cy+.06,cz+.113)],.0075,cs,P)
        for y in(-.10,.10):box('st',(cx,cy+y,cz),(.110,.020,.236),sh,P,.004);box('lk',(cx+.054,cy+y,cz+.085),(.006,.016,.022),ir,P,.002)
        for a in(-1,1):
            for b in(-1,1):ball((cx,cy+a*.160,cz+b*.105),.024,sh,P,(2.1,.55,.55),12)
    return P
def raja(loc,face=0,lh=None,rh=None,t=0):                  # tall man in a long cream achkan and a wound turban, from behind
    P=empty(loc);P.rotation_euler=(0,0,face);c=(.74,.66,.50);wl=mat('ach',c,.75,0,.08,14,.16,sheen=.35);sk=M_('rskin',(.34,.17,.095),.5,0,.15,18,.05,sss=.08);go=mat('gold',(.85,.56,.18),.3,1.,.2,20,.1);tb=mat('tur',(.55,.055,.05),.8,0,.35,26,.35,(.30,.02,.03),sheen=.6);wp=mat('paj',(.80,.77,.70),.9,0,.1,14,.3);sh=M_('kshoe',(.050,.028,.018),.45,0,.5,16,.3);hr=mat('rhair',(.03,.022,.018),.5,0,.3,30,0)
    coat('ach',[(.52,.235,.195,0),(.54,.237,.197,0),(.70,.215,.180,0),(.88,.196,.162,0),(1.00,.182,.146,0),(1.12,.196,.146,-.004),(1.28,.218,.146,-.012),(1.39,.212,.130,-.012),(1.455,.160,.102,-.006),(1.495,.085,.070,.0),(1.535,.066,.062,.006)],wl,P,120,0,.035,3,zf=1.0)
    for s in(1,-1):tube([(.078*s,-.150,1.38),(.050*s,-.158,1.15),(.046*s,-.150,1.0),(.075*s,-.178,.78),(.085*s,-.197,.54)],.0022,wl,P)
    tube([(0,-.150,.98),(0,-.170,.80),(0,-.196,.54)],.0026,wl,P);o=lathe('cl',[(.060,1.500),(.071,1.502),(.069,1.548),(.060,1.550)],wl,P,64,(0,.006,0),1);lathe('hm',[(.236,.515),(.241,.520),(.241,.545),(.236,.550)],go,P,120).scale=(1,.83,1)
    Hd=empty((0,.020,1.675));Hd.parent=P;clay('nk',[((0,.006,1.50),(0,.012,1.62),.056,.054)],sk,P,.008);clay('hd',[((0,0,.0),(0,.004,.035),.090,.092),((0,.034,-.055),(0,.046,-.040),.055,.060)],sk,Hd,.008,5);clay('hr',[((0,-.018,.010),(0,-.024,-.040),.086,.066)],hr,Hd,.007,5);strands((0,-.006,.0),.090,Hd,hr,500,3,.10,zmin=-.66)
    for s in(1,-1):ball((.092*s,.004,-.012),.026,sk,Hd,(.45,.8,1.15),20)
    for j in range(11):                                    # turban: crossing rolls of cloth
        a=j/10;o=lathe('tb',[(.070,-.020),(.100+.014*math.sin(a*3),-.016),(.114+.012*math.sin(a*3),0),(.100+.014*math.sin(a*3),.016),(.070,.020)],tb,Hd,72,(0,-.002,.052+.0105*j),1);o.rotation_euler=(.18*math.sin(j*2.4),.30*(-1)**j*(1-.5*a),0);q=1.04-.20*a;o.scale=(q,q*1.10,1)
    ball((0,-.004,.150),.072,tb,Hd,(1,1.1,.55));clay('tail',[((.015,-.110,.050),(.020,-.150,-.10),.024,.026),((.020,-.150,-.10),(.016,-.172,-.33),.026,.032),((.016,-.172,-.33),(.022,-.170,-.50),.032,.038)],tb,Hd,.007,4).scale=(1,1,1)
    for s,g in((-1,lh),(1,rh)):
        a=Vector((.185*s,-.008,1.375));hn=Vector(g) if g else Vector((.255*s,.05,.80));el=a.lerp(hn,.50)+Vector((.035*s,-.040,-.015));f=(hn-el).normalized();w0=hn-f*.060
        clay('slv',[(a,el,.064,.052),(el,w0,.052,.038)],wl,P,.008,6);cyl('cf',w0-f*.030,w0+f*.004,.041,go,P,32,None,.004);sd=Vector((0,1,0));C=[(hn-f*.045,hn,.024,.030)]
        for j in range(4):b=hn+sd*(-.024+.0158*j);C+=[(b,b+f*.045+Vector((-.006*s,0,0)),.0098,.0092),(b+f*.045+Vector((-.006*s,0,0)),b+f*.072+Vector((-.018*s,0,0)),.0090,.0076)]
        C+=[(hn+sd*.024-f*.010,hn+sd*.044+f*.030,.0105,.0088)];clay('hnd',C,sk,P,.0042,4)
        clay('leg',[((.075*s,0,.62),(.080*s,0,.10),.075,.046)],wp,P,.009,4);clay('sho',[((.082*s,-.04,.045),(.084*s,.06,.045),.045,.045),((.084*s,.06,.045),(.092*s,.17,.040),.044,.030)],sh,P,.008,5)
    return P
