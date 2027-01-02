"""3D shots of Short 04, the lost wall of thorns"""
from s03 import *
def rockless(P):return P
def thornbranch(P0,d,L,R,V,F,TV,TF,r=.02,gen=2,t=0,sp=.055,tl=.045):     # woody zigzag branch with pairs of long thorns
    p=Vector(P0);d=Vector(d).normalized();n=max(4,int(L/.07));pts=[p.copy()]
    for i in range(n):d=(d+Vector((R.gauss(0,.20),R.gauss(0,.20),R.gauss(0,.18)))).normalized();p=p+d*(L/n);pts.append(p.copy())
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        r0=r*(1-.75*i/n);r1=r*(1-.75*(i+1)/n);x=(b-a).orthogonal().normalized();y=(b-a).cross(x).normalized();k=len(V)
        for c,q in((a,r0),(b,r1)):
            for j in range(6):w=j*math.pi/3;V.append(c+(x*math.cos(w)+y*math.sin(w))*q)
        F+=[(k+j,k+(j+1)%6,k+6+(j+1)%6,k+6+j) for j in range(6)]
        for _ in range(max(1,int((b-a).length/sp))):
            c=a.lerp(b,R.random());w=R.uniform(0,6.28);u=(x*math.cos(w)+y*math.sin(w)+d*.25).normalized();l=tl*R.uniform(.6,1.3);o=u.orthogonal().normalized()*l*.030;o2=u.cross(o).normalized()*l*.030;k2=len(TV);TV+=[c+o,c-o*.5+o2,c-o*.5-o2,c+u*l];TF+=[(k2,k2+1,k2+3),(k2+1,k2+2,k2+3),(k2+2,k2,k2+3)]
        if gen and i>0 and R.random()<.62:
            w=R.uniform(0,6.28);thornbranch(b,d*.5+(x*math.cos(w)+y*math.sin(w))*.9,L*R.uniform(.35,.6),R,V,F,TV,TF,r1*.72,gen-1,t,sp,tl)
def thorn_mats():return M_('bark4',(.20,.135,.085),.9,0,.5,18,.7,(.075,.050,.034)),M_('thn',(.46,.36,.25),.5,0,.4,9,.1),M_('lf4',(.13,.19,.055),.7,0,.5,1.2,.1,(.060,.095,.028))
def bush(c,rx,ry,h,seed,n=26,leaf=1600,gen=2,lean=0):       # a dense thorn bush, c = ground centre
    R=random.Random(seed);V=[];F=[];TV=[];TF=[];LV=[];LF=[]
    for i in range(n):
        a=R.uniform(0,6.28);q=R.random()**.5;p=Vector((c[0]+rx*.8*q*math.cos(a),c[1]+ry*.6*q*math.sin(a),c[2]-.05));thornbranch(p,(math.cos(a)*.26+lean,math.sin(a)*.24,R.uniform(.9,1.5)),h*R.uniform(.45,.85),R,V,F,TV,TF,.026,gen,0,.26,.060)
    for i in range(leaf):
        p=V[R.randrange(len(V))]+Vector((R.gauss(0,.045),R.gauss(0,.045),R.gauss(0,.045)));a=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized();b=a.orthogonal().normalized();s_=R.uniform(.018,.042);k=len(LV);LV+=[p-a*s_,p+b*s_*.45,p+a*s_,p-b*s_*.45];LF.append((k,k+1,k+2,k+3))
    bk,th,lf=thorn_mats();return mesh('br',V,F,bk,None,(0,0,0),0,True),mesh('th',TV,TF,th),mesh('lf',LV,LF,lf)
def copies(objs,places):                                   # cheap repeats: (x,y,z,turn,size)
    for x,y,z,a,q in places:
        for o in objs:n=link(bpy.data.objects.new('i',o.data));n.location=(x,y,z);n.rotation_euler=(0,0,a);n.scale=(q,q,q)
    for o in objs:o.location=(0,0,-500)
def hedge(y0,y1,x=0,h=3.4,seed=1,step=1.25,leaf=15000):        # the wall of thorns along y
    A=[bush((0,0,0),1.15,1.15,h,seed+i,22,leaf) for i in range(3)];R=random.Random(seed)
    k=0;y=y0;B=[[],[],[]]
    while y<y1:
        for dx in(-.55,.55):B[k%3].append((x+dx+R.uniform(-.25,.25),y+R.uniform(-.3,.3),0,R.uniform(0,6.28),R.uniform(.85,1.12)));k+=1
        y+=step*(1 if y<25 else 1.7)
    for a,b in zip(A,B):copies(a,b)
def book(t,**k):                                           # an old open book; thorns grow out of the footnote
    s=reset(sun_el=8,sun_az=200,sky=.05,exp=.95,energy=0,skycol=(.10,.16,.32),**k);table(False);pp=mat('page',(.78,.66,.46),.9,0,.18,5,.15,(.62,.48,.30));ink=mat('ink',(.07,.05,.04),.8,0,.1,5,0);cv=mat('cov',(.16,.045,.030),.6,0,.5,20,.5);R=random.Random(4);S_=(.0,.0)
    hz=lambda x:.006+.034*(1-math.exp(-abs(x)/.018))*(1-.55*(abs(x)/.19)**2)
    box('cv',(0,0,.003),(.405,.300,.006),cv,None,.002)
    for sg in(1,-1):
        for l in range(7):
            q=1-l*.13;V=[];N=26
            for b in(0,1):
                for a in range(N+1):x=.190*a/N+.0012*(6-l)*(a/N);V.append((sg*x,(-.143 if b==0 else .143)+.0006*math.sin(l*3),hz(x)*(1-.12*l)+.0002*l))
            mesh('pg',V,[(a,a+1,N+2+a,N+1+a) for a in range(N)],pp,None,(0,0,0),0,True)
        mesh('ed',[(sg*.1905,y,z) for y in(-.143,.143) for z in(.005,hz(.19))],[(0,1,3,2)],mat('edg',(.62,.50,.33),.95,0,.3,60,.9,stretch=(1,1,30)));mesh('eb',[(sg*.19*a/20,-.1432,hz(.19*a/20) if b else .004) for b in(0,1) for a in range(21)],[(a,a+1,22+a,21+a) for a in range(20)],mat('edg2',(.62,.50,.33),.95,0,.3,40,.9,stretch=(1,1,30)))
    V=[];F=[]
    def line(sg,y,x0,x1,hh):                               # rows of tiny printed words (shapes, not readable text)
        x=x0
        while x<x1:
            X_=lambda q:q if sg>0 else q-.19
            w=R.uniform(.004,.015);xe=min(x1,x+w);n=len(V);V.extend([(X_(q),y+d,0) for d in(0,hh) for q in(x,xe)]);V[n:]=[(a,b,hz(a)+.0007) for a,b,_ in V[n:]];F.append((n,n+1,n+3,n+2));x=xe+.0028
    for sg in(1,-1):
        for i in range(21):line(sg,.118-i*.0092,.022,.170 if i not in(8,15) else .11,.0036)
    for i in range(3):line(1,-.100-i*.0068,.022,.168 if i<2 else .12,.0024)
    mesh('txt',V,F,ink);tube([(.022,-.088,hz(.022)+.001),(.05,-.088,hz(.05)+.001),(.075,-.088,hz(.075)+.001)],.0004,ink);rd=mat('redl',(.60,.03,.03),.6,0,.1,5,0)
    u=max(0,min(1,(t-1.1)/3.0));bk,th,lf=thorn_mats();sm=random.Random(21);bk2=mat('bks',(.16,.10,.06),.9,0,.5,160,.5);V=[];F=[];TV=[];TF=[]
    if u>0:
        for i in range(22):
            g=max(0,min(1,(u*1.5-i*.022)))
            x0=sm.uniform(.03,.165);a=sm.uniform(0,6.28);r2=random.Random(100+i);L=sm.uniform(.07,.20);b0=(len(V),len(TV));thornbranch((x0,-.104+sm.uniform(-.008,.008),hz(x0)-.002),(math.cos(a)*.7,math.sin(a)*.55+.25,1.1),L*max(.02,g),r2,V,F,TV,TF,.0022*max(.15,g**.5),1,0,.008,.0075*max(.05,g))
        mesh('b',V,F,bk2,None,(0,0,0),0,True);mesh('t',TV,TF,mat('ths',(.70,.55,.38),.5,0,.2,50,0))
    point((-.26,.24,.34),9.5+.4*math.sin(t*9),(1,.64,.33),.03);area((.5,-.5,.7),(0,0,0),4,.5,(.45,.60,1.));area((.1,.5,.5),(.1,-.1,0),3,.3,(1,.72,.45));lathe('lamp',[(.0,0),(.05,0),(.05,.008),(.018,.016),(.012,.10),(.030,.115),(.034,.14),(.0,.14)],mat('lb',(.75,.48,.16),.25,1.,.3,20,.1),None,60,(-.27,.28,0));return s
def thorn(t,**k):                                          # close on the thorns, evening light behind, drops of dew
    s=reset(sun_el=9,sun_az=10,sky=.50,exp=.80,energy=10.,suncol=(1,.66,.36),skycol=(.42,.44,.50),**k);R=random.Random(6);V=[];F=[];TV=[];TF=[];g=.012*math.sin(t*1.7)
    for p,d,L,r in(((-.55,.0,1.0),(1,.05,.12),1.25,.017),((-.5,.16,.78),(1,-.02,.35),1.2,.014),((.5,.10,.72),(-1,0,.55),1.1,.013),((-.4,.5,.6),(1,.1,.6),1.2,.015),((.55,.6,1.2),(-1,.1,-.15),1.2,.014)):thornbranch((p[0],p[1],p[2]+g),d,L,R,V,F,TV,TF,r,2,0,.048,.070)
    bk,th,lf=thorn_mats();mesh('b',V,F,bk,None,(0,0,0),0,True);mesh('t',TV,TF,th);dr=mat('dew',(.9,.95,1),.02,0,0,1,0);dr.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1.
    for i in range(36):p=TV[4*R.randrange(len(TV)//4)+3];ball(p-Vector((0,0,.003)),R.uniform(.002,.0045),dr,None,(1,1,1.15),14)
    LV=[];LF=[]
    for i in range(1500):
        p=V[R.randrange(len(V))];a=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized();b=a.orthogonal().normalized();q=R.uniform(.007,.015);n=len(LV);LV+=[p,p+a*q+b*q*.4,p+a*q*2,p+a*q-b*q*.4];LF.append((n,n+1,n+2,n+3))
    area((-.5,-.9,1.7),(0,.1,1.),9,.5,(1,.86,.70));mesh('l',LV,LF,lf);hb=[bush((0,0,0),1.15,1.15,3.6,i+40,20,9000) for i in range(2)]
    for i,o in enumerate(hb):copies(o,[(R.uniform(-5,5),5.2+R.uniform(0,2),-1.5,R.uniform(0,6),1.) for _ in range(5)])
    fog(60,.0035,(1,.78,.56),20);return s
def shelf(x,y,z,w,rot,R,wd,cols):                          # one bay of a library shelf
    P=empty((x,y,z));P.rotation_euler=(0,0,rot)
    for s in(1,-1):box('sd',(s*w/2,0,1.55),(.05,.34,3.1),wd,P,.006)
    box('bk',(0,.16,1.55),(w,.02,3.1),wd,P,0);box('tp',(0,0,3.14),(w+.1,.40,.08),wd,P,.012)
    for r in range(8):
        z0=.08+r*.385;box('bd',(0,0,z0),(w,.32,.03),wd,P,.004);x0=-w/2+.05
        while x0<w/2-.08:
            th=R.uniform(.018,.055);hh=R.uniform(.21,.315);ln=0 if R.random()<.93 else .18;c=R.choice(cols);o=box('b',(x0+th/2,-.045+R.uniform(-.015,.015),z0+.016+hh/2),(th,.20,hh),c,P,.004);o.rotation_euler=(0,ln,0);x0+=th+.0015+(.05 if ln else 0)
            if th>.03 and R.random()<.5:
                for q in(.18,.30,.80):box('g',(x0-th/2-.0015,-.1465,z0+.016+hh*q),(th*.98,.004,.005),M_('gold4',(.80,.56,.22),.3,1.,.2,20,.1),P,0)
def english(loc,face=0,lh=None,rh=None,t=0,walk=0,hat=1,pack=0,h=1.80):  # grey-haired visitor, seen from behind: linen shirt, soft hat
    P=worker(loc,10 if hat else 11,face,lh,rh,t,walk,h);return P
def library(t,two=0,**k):                                        # a man at the book shelves of an old library, lamp light and dust
    s=reset(sun_el=24,sun_az=70,sky=.10,exp=1.05,energy=0,skycol=(.20,.28,.42),**k);R=random.Random(2);wd=mat('oak',(.17,.080,.036),.45,0,.45,6,.3,stretch=(5,5,1));cols=[mat('bc%d'%i,c,.65,0,.35,14,.25) for i,c in enumerate([(.19,.045,.032),(.060,.085,.050),(.045,.058,.105),(.21,.125,.060),(.10,.055,.032),(.25,.20,.135),(.13,.03,.05)])]
    fl=mat('fl',(.20,.105,.050),.28,0,.4,4,.1,stretch=(8,1,1));box('f',(0,3,-.05),(8,16,.1),fl,None,0)
    for i in range(6):
        shelf(-1.62,.9+i*1.5,0,1.46,math.pi/2,R,wd,cols);shelf(1.62,.9+i*1.5,0,1.46,-math.pi/2,R,wd,cols)
    for x in(-1.0,0,1.0):shelf(x*.98,9.9,0,.98,0,R,wd,cols)
    box('c',(0,4,4.1),(6,16,.1),mat('cl',(.30,.25,.19),.9),None,0);gw=mat('glo',(1,.74,.42),.5,0,0,1,0,None,14)
    for i in range(3):ball((0,2.2+i*3.1,2.95),.11,gw);cyl('c',(0,2.2+i*3.1,3.05),(0,2.2+i*3.1,4.1),.008,wd,None,8);point((0,2.2+i*3.1,2.75),62,(1,.70,.40),.12)
    P=worker((.10,2.05,0),5,-.35,lh=(-.06,.33,1.24) if two else None,rh=(.17,.35,1.25) if two else (.30,.30,1.10),h=1.80);bk=empty((.055,.37,1.30) if two else (.30,.36,1.16));bk.parent=P;bk.rotation_euler=(math.radians(50),0,0);box('bb',(0,0,0),(.30,.21,.012),cols[0],bk,.003);pg=mat('pgs',(.80,.70,.52),.9,0,.1,20,.1)
    ik=mat('ink2',(.10,.075,.055),.85)
    for s_ in(1,-1):
        o=box('pg',(.072*s_,0,.014),(.138,.195,.018),pg,bk,.006,(0,.14*s_,0));V=[];F=[]
        for i in range(20):
            x=-.056
            while x<.054 and not(i in(7,15) and x>.01):w=R.uniform(.004,.013);n=len(V);y=.080-i*.0078;V+=[(x,y,.0094),(min(.056,x+w),y,.0094),(min(.056,x+w),y+.0032,.0094),(x,y+.0032,.0094)];F.append((n,n+1,n+2,n+3));x+=w+.0024
        mesh('tx',V,F,ik,o)
    area((-1.1,.3,2.5),(0,2.4,1.2),16,.7,(1,.80,.58));area((1.2,3.4,2.4),(0,2.0,1.4),16,.5,(1,.72,.42));pt=mat('dust',(1,.9,.7),.5,0,0,1,0,None,1.2);V=[];F=[]
    for i in range(420):
        x,y,z=R.uniform(-1.2,1.2),R.uniform(-.6,6),(R.uniform(0,3)+.05*t*(1+R.random())+.05*math.sin(t+i))%3;r=R.uniform(.0008,.0022);n=len(V);V+=[(x-r,y,z-r),(x+r,y,z-r),(x,y,z+r)];F.append((n,n+1,n+2))
    mesh('du',V,F,pt);fog(18,.020,(1,.86,.66),4.0);return s
def library2(t,**k):return library(t+3,1,**k)
def sack(c,q,m,rot=0,open_=0):
    P=empty(c);P.rotation_euler=(0,0,rot);P.scale=(q,q,q);PR=[(0,0),(.24,.005),(.305,.05),(.325,.16),(.315,.32),(.295,.48),(.262,.60),(.200,.69)]+([(.165,.715),(.175,.735),(.150,.735),(.145,.70),(0,.69)] if open_ else [(.110,.745),(.055,.775),(.050,.800),(.085,.850),(.120,.905),(.095,.915),(.0,.860)]);N=72
    V=[(r_*(1+.05*math.sin(a*2+rot)+(.035*math.sin(a*9+z*5+rot*3)+.02*math.sin(a*17))*(.3+z)+.05*nz.noise((math.cos(a)*1.5,math.sin(a)*1.5,z*4+rot*7)))*math.cos(a)*1.08,r_*(1+.05*nz.noise((math.cos(a)*1.5,math.sin(a)*1.5,z*4+rot*7))+(.035*math.sin(a*9+z*5+rot*3)+.02*math.sin(a*17))*(.3+z))*math.sin(a)*.86,z+(.03*math.sin(a+rot) if z>.3 else 0)) for r_,z in PR for a in [2*math.pi*i/N for i in range(N)]];mesh('sk',V,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(PR)-1) for i in range(N)],m,P,(0,0,0),0,True,1)
    if not open_:tube([(.056*math.cos(a),.050*math.sin(a),.788) for a in [2*math.pi*i/20 for i in range(21)]],.010,M_('rope4',(.30,.20,.10),.9,0,.3,40,.5),P);return P
def salt(t,**k):                                           # sacks of salt stopped in front of the wall of thorns; camera climbs the wall
    s=reset(sun_el=14,sun_az=-118,sky=.50,exp=.45,energy=6.5,suncol=(1,.72,.46),skycol=(.34,.48,.74),**k);g=mat('soil',(.42,.28,.17),.95,0,.3,1.6,.9,(.28,.18,.10));grid(lambda x,y:.05*nz.noise((x*.6,y*.6,1))+.014*nz.noise((x*5,y*5,1)),-12,12,-5,12,260,220,g);R=random.Random(3)
    A=[bush((0,0,0),1.05,.95,4.3,i+1,24,15000) for i in range(3)]
    for i,a in enumerate(A):copies(a,[(x+R.uniform(-.3,.3),y,0,R.uniform(0,6.3),R.uniform(.9,1.12)) for x in [-9+i*1.1+3.3*j for j in range(6)] for y in(5.0,6.0)])
    jt=mat('jute',(.50,.37,.21),1,0,.25,60,1.,(.34,.24,.13),sheen=.3);st=mat('slt',(.88,.87,.85),.55,0,.07,60,.9,sss=.1)
    for x,y,a,o in((-1.0,1.55,.2,0),(-.42,1.95,-.3,0),(1.25,1.7,.5,0),(1.85,1.3,-.2,0),(-1.65,1.2,.9,0)):sack((x,y,0),1.0,jt,a,o)
    sack((-.05,1.75,.0),1.0,jt,.1,1)
    def heap(x,y):r=math.hypot(x-.35,(y-.95)*1.15);return max(0,.40*(1-r/.85))**1.05+.012*nz.noise((x*14,y*14,1)) if r<.85 else -.05
    grid(heap,-.6,1.3,.1,1.8,200,180,st);ball((-.05,1.75,.69),.145,st,None,(1,.95,.45));V=[];F=[]
    for i in range(700):
        q=(R.random()+t*.9)%1;x=.06+.20*q+R.gauss(0,.010);y=1.56-.30*q+R.gauss(0,.010);z=.72-.50*q*q-.05*q;r=.0035;n=len(V);V+=[(x-r,y,z),(x+r,y,z),(x,y,z+r*2),(x,y+r,z-r)];F+=[(n,n+1,n+2),(n,n+1,n+3)]
    mesh('fl',V,F,st);fog(120,.004,(1,.82,.62),20);return s
def guards(t,**k):                                         # night: watchmen with lanterns along the wall to the horizon
    s=reset(sun_el=26,sun_az=150,sky=.16,exp=1.35,energy=.55,suncol=(.60,.74,1.),skycol=(.12,.19,.36),**k);g=mat('soil',(.36,.26,.17),.95,0,.3,1.6,.9,(.24,.16,.10));grid(lambda x,y:.04*nz.noise((x*.6,y*.6,1))+.012*nz.noise((x*5,y*5,1)),-12,12,-6,30,260,320,g);grid(lambda x,y:-.04,-300,300,30,600,4,4,g);hedge(-4,120,3.7,4.3,7,1.35,12000);lm=mat('lan',(1,.62,.24),.5,0,0,1,0,None,38);ir=M_('ir4',(.05,.05,.05),.5,.8,.3,9,.1)
    for i in range(11):
        y=.6+i*3.1+(i>3)*i*.5-t*.0+ t*.55;x=.25+.10*math.sin(i*2);P=worker((x,y,0),12,0,rh=(.33,.16,1.06),t=t*1.0+i*1.1,walk=.9,h=1.70) if i<7 else None;lx,ly,lz=x+.33,y+.20,.72
        if i<7:
            cyl('sf',(x-.25,y+.10,.0),(x-.24,y+.12,1.95),.016,M_('stk4',(.14,.07,.035),.7,0,.4,9,.3),None,12);tube([(lx,ly,lz+.27),(lx+.05,ly,lz+.20),(lx+.05,ly,lz+.12)],.004,ir);cyl('lb',(lx,ly,lz-.10),(lx,ly,lz-.07),.055,ir,None,20);cyl('lt',(lx,ly,lz+.10),(lx,ly,lz+.14),.055,ir,None,20,.02)
            for a in range(4):cyl('b',(lx+.048*math.cos(a*1.57),ly+.048*math.sin(a*1.57),lz-.08),(lx+.048*math.cos(a*1.57),ly+.048*math.sin(a*1.57),lz+.11),.004,ir,None,6)
        ball((lx,ly,lz+.01),.030 if i<7 else .05,lm,None,(1,1,1.4),16);point((lx,ly-.07,lz+.02),15,(1,.60,.26),.04)
    fog(200,.010,(.62,.72,.95),14);return s
def hut(x,y,a,R,wl,th,dk):
    P=empty((x,y,0));P.rotation_euler=(0,0,a);box('w',(0,0,1.15),(4.2,3.2,2.3),wl,P,.14);box('d',(.5,-1.62,.95),(.9,.06,1.8),dk,P,.02);box('wn',(-1.1,-1.62,1.35),(.55,.06,.5),dk,P,.02)
    V=[(-2.5,-2.15,2.0),(2.5,-2.15,2.0),(2.3,0,3.55),(-2.3,0,3.55),(-2.5,2.15,2.0),(2.5,2.15,2.0)];o=mesh('r',V,[(0,1,2,3),(3,2,5,4)],th,P);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.22
    TV=[];TF=[]
    for i in range(2600):
        x_=R.uniform(-2.5,2.5);u=R.random();y_=-2.2+2.2*u;z_=2.02+1.55*u+.06;l=R.uniform(.12,.34);n=len(TV);TV+=[(x_,y_,z_),(x_+.012,y_,z_),(x_+R.gauss(0,.03),y_-l*.8,z_-l*.52+.02)];TF.append((n,n+1,n+2))
    mesh('ths',TV,TF,th,P)
def village(t,**k):                                        # he walks the lane of a village, asking
    s=reset(sun_el=24,sun_az=-62,sky=.66,exp=.35,energy=6.,suncol=(1,.80,.56),skycol=(.36,.52,.80),**k);R=random.Random(5);g=mat('soil',(.50,.35,.22),.95,0,.25,1.6,.8,(.38,.25,.15));grid(lambda x,y:.04*nz.noise((x*.6,y*.6,1))+.010*nz.noise((x*6,y*6,1)),-14,14,-5,40,260,360,g);grid(lambda x,y:-.05,-300,300,40,500,4,4,g);wl=mat('mud',(.56,.41,.27),.95,0,.22,1.3,.5,(.42,.29,.18));wl2=mat('lim',(.72,.68,.60),.95,0,.18,1.3,.4);th=mat('tht',(.36,.27,.15),1,0,.5,9,.9,(.20,.14,.075));dk=mat('dkd',(.045,.035,.028),.8)
    for i,(x,y,a) in enumerate([(-4.6,4.4,1.45),(4.8,7.2,-1.5),(-4.9,12.,1.6),(5.0,15.5,-1.6),(-4.4,21,1.5),(4.8,25,-1.5)]):hut(x,y,a,R,wl if i%2==0 else wl2,th,dk)
    bk=mat('bark',(.17,.12,.08),.95,0,.5,5,1.);lf=mat('leaf5',(.11,.20,.045),.6,0,.4,3,.1,(.05,.10,.02));tree((2.9,10.8,0),7.5,bk,lf,4,1.3,.24);tree((-3.6,17,0),8.5,bk,lf,9,1.,.24)
    yy=.4+t*.95;worker((.15,yy,0),10,0,t=t,walk=1,h=1.82)
    for i,(x,y,f_) in enumerate([(-1.9,5.3,-2.1),(-2.35,6.3,-1.9),(2.3,7.4,2.3)]):elder((x,y,0),f_+math.pi*0,i)
    fog(160,.0035,(1,.86,.66),30);return s
def elder(loc,face=0,i=0,lh=None,rh=None,t=0,walk=0,stick=0,h=1.62):    # village elder in a white kurta, dhoti and turban
    P=empty(loc);q=h/1.72;P.scale=(q,q,q);P.rotation_euler=(0,0,face);sw=math.sin(t*5+i)*walk;wl=mat('kur%d'%i,(.76,.73,.66),.9,0,.10,10,.4);dh=mat('dho%d'%i,(.80,.78,.72),.9,0,.10,12,.5);tb=mat('pag%d'%i,[(.78,.74,.66),(.62,.20,.06),(.80,.77,.70)][i%3],.9,0,.25,26,.5);sk=M_('eskin',(.19,.090,.048),.6,0,.2,18,.08,sss=.05);sh=M_('kshoe',(.050,.028,.018),.45,0,.5,16,.3)
    coat('ku',[(.56,.215,.165,0),(.58,.217,.167,0),(.80,.190,.145,0),(1.00,.182,.134,-.002),(1.18,.192,.132,-.012),(1.31,.198,.122,-.024),(1.385,.180,.104,-.026),(1.435,.120,.078,-.014),(1.47,.066,.060,0),(1.495,.060,.056,.008)],wl,P,96,sw,.05,i,zf=1.)
    for s in(1,-1):y=.16*s*sw;clay('dt',[((.07*s,0,.80),(.085*s,y*.5,.45),.105,.092),((.085*s,y*.5,.45),(.085*s,y,.22),.090,.070)],dh,P,.012,6);clay('lg',[((.085*s,y,.25),(.085*s,y-.01,.06),.038,.034)],sk,P,.007,4);clay('sh',[((.085*s,y-.03,.035),(.090*s,y+.15,.030),.040,.032)],sh,P,.008,4)
    Hd=empty((0,.030,1.60));Hd.parent=P;clay('nk',[((0,.0,1.44),(0,.022,1.56),.050,.048)],sk,P,.008);clay('hd',[((0,0,.0),(0,.004,.035),.084,.086),((0,.034,-.055),(0,.046,-.040),.052,.056)],sk,Hd,.008,5);hr=M_('ehr',(.55,.53,.50),.6,0,.2,30,0);strands((0,-.004,.014),.087,Hd,hr,500,i,.05,zmin=-.55)
    for s in(1,-1):ball((.088*s,.004,-.012),.025,sk,Hd,(.45,.8,1.15),20)
    for j in range(9):a=j/8;o=lathe('tb',[(.066,-.020),(.100+.018*math.sin(a*3),-.016),(.118+.018*math.sin(a*3),0),(.100+.018*math.sin(a*3),.016),(.066,.020)],tb,Hd,64,(0,-.002,.046+.0115*j),1);o.rotation_euler=(.20*math.sin(j*2.1),.26*(-1)**j*(1-.4*a),0);q_=1.05-.22*a;o.scale=(q_,q_*1.1,1)
    ball((0,-.004,.135),.070,tb,Hd,(1,1.1,.5))
    for s,g in((-1,lh),(1,rh)):
        a=Vector((.170*s,-.016,1.33));hn=Vector(g) if g else Vector((.235*s,.05-.08*s*sw,.78));el=a.lerp(hn,.50)+Vector((.030*s,-.045,-.015));f=(hn-el).normalized();clay('sl',[(a,el,.058,.052),(el,hn-f*.07,.052,.046)],wl,P,.008,6);sd=Vector((0,1,0)) if abs(f.y)<.8 else Vector((0,0,1));C=[(hn-f*.08,hn,.022,.027)]
        for j in range(4):
            b=hn+sd*(-.022+.0148*j);L_=1. if not(g and s>0 and j<3) else .55;C+=[(b,b+f*.042*L_,.0092,.0086),(b+f*.042*L_,b+f*.070*L_,.0084,.0072)]
        clay('hnd',C,sk,P,.0042,4)
    if stick:x,y,z=lh;cyl('st',(x,y+.02,0),(x,y-.01,z+.16),.014,M_('stk4',(.14,.07,.035),.7,0,.4,9,.3),P,12)
    return P
def bank_h(x,y):
    c=.9+1.1*math.sin(y*.035)+.25*nz.noise((y*.2,1,1));d=(x-c)/2.3;return 2.05*max(0,1-d*d)**1.25*(1+.10*nz.noise((x*.5,y*.3,4)))+.05*nz.noise((x*.7,y*.7,1))+.012*nz.noise((x*5,y*5,1)),c
def bank(t,men=1,sun=(11,-20),**k):                        # what is left: a raised earth bank with thorn trees on top, fields both sides
    s=reset(sun_el=sun[0],sun_az=sun[1],sky=.52,exp=.50,energy=7.,suncol=(1,.66,.38),skycol=(.34,.46,.72),**k);R=random.Random(9);g=mat('soil',(.47,.33,.20),.95,0,.3,1.1,.9,(.30,.20,.115));grid(lambda x,y:bank_h(x,y)[0],-13,13,-6,60,300,620,g);grid(lambda x,y:-.06,-400,400,60,800,4,4,g)
    V=[];F=[];gm=mat('grs',(.50,.42,.18),.9,0,.4,4,0,(.28,.30,.10))
    for i in range(42000):
        y=-4+30*R.random()**1.6;x=R.uniform(-7,8);h_,c=bank_h(x,y)
        if abs(x-c)<.55 and R.random()<.8:continue
        l=R.uniform(.05,.20);a=R.uniform(0,6.28);w=.05*math.sin(t*2.2+x+y*.5);n=len(V);V+=[(x,y,h_-.01),(x+.006*math.cos(a),y+.006*math.sin(a),h_-.01),(x+l*.4*math.cos(a*3)+w*l*3,y+l*.3*math.sin(a*3),h_+l)];F.append((n,n+1,n+2))
    mesh('gr',V,F,gm);A=[bush((0,0,0),.75,.75,3.0,i+60,8,6500) for i in range(3)];B=[[],[],[]]
    for i in range(30):
        y=4.6+i*1.75+R.uniform(-.6,.6);h_,c=bank_h(0,y);x=c+R.choice((-1,1))*R.uniform(.65,1.25);B[i%3].append((x,y,bank_h(x,y)[0]-.05,R.uniform(0,6.3),R.uniform(.7,1.35)))
    for a,b in zip(A,B):copies(a,b)
    if men:
        y=1.9+t*.55;h_,c=bank_h(0,y);hh=bank_h(c-.42,y)[0];worker((c+.38,y-.45,bank_h(c+.38,y-.45)[0]),10,0,t=t,walk=.7,h=1.82);elder((c-.38,y+.25,bank_h(c-.38,y+.25)[0]),0,0,lh=(-.34,.20,.92),rh=(.42,.62,1.30) if men>1 else None,t=t,walk=.7,stick=1)
    fog(260,.0032,(1,.80,.56),30);return s
def elder1(t,**k):return bank(t*.4,2,(13,-32),**k)
def bank2(t,**k):return bank(t,1,**k)
_v3=view
def view(w,t,D):
    u=max(0,min(1,t/D));v=e(u)
    C=dict(book=lambda:cam((.02+.05*v,-.43+.08*v,.40-.10*v),(.045+.035*v,-.020-.045*v,.030+.02*v),44,.52-.12*v,4.0),thorn=lambda:cam((-.30+.35*v,-.80,1.04),(.05,.2,1.02),46,.82,2.4),
     library=lambda:cam((-.55+.25*v,-.55+.45*v,1.62),(.10,3.0,1.50),30,2.5,3.2),library2=lambda:cam((.50-.12*v,1.86+.04*v,1.90-.03*v),(.235,2.45,1.27),36,.90,2.8),
     salt=lambda:cam((.30,-2.35+.1*v,.95+.75*v),(.15,2.4,.80+1.6*max(0,v-.15)),31,3.9,4),guards=lambda:cam((-1.15+.15*v,-2.7+.3*v,1.50),(.95,7.5,1.75),30,4.2,3.5),
     village=lambda:cam((-.55+.1*v,-2.8+t*.70,1.55),(.35,8,1.45),33,3.6,4),elder1=lambda:cam((-.1+.2*v,-1.15+.2*v,3.30),(1.02,4.6,2.95),38,3.2,3.5),bank=lambda:cam((-2.9+.5*v,-5.0+.7*v,1.45+1.0*v),(1.3,7.5,2.35),33,7,5),bank2=lambda:cam((-3.6+.5*v,-4.0,2.6+1.4*v),(2.0,9,2.3),30,8,6))
    if w in C:C[w]()
    else:_v3(w,t,D)
if __name__=='__main__':main(globals())
