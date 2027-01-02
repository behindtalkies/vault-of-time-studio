"""3D shots of Short 03, Pamban bridge, December 1964"""
from s02 import *
import numpy as np
def wave(x,y,t,a):                                         # storm sea height
    return a*(.55*math.sin(.34*y+.10*x-t*1.25)+.38*math.sin(.62*y-.28*x-t*1.9+1)+.22*math.sin(1.1*x+.6*y-t*2.6)+.55*nz.noise((x*.22+t*.25,y*.22-t*.55,t*.2))+.20*nz.noise((x*.9,y*.9-t*1.2,t*.5)))
def water(col=(.012,.055,.065),foam=None,a=1.,rough=.12,sc=1.1,t=0):
    w=bpy.data.materials.new('wtr');w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['IOR'].default_value=1.33;tc=n.new('ShaderNodeTexCoord');tn=n.new('ShaderNodeTexNoise');tn.noise_dimensions='4D';tn.inputs['W'].default_value=t*.7;tn.inputs['Scale'].default_value=sc;tn.inputs['Detail'].default_value=9;tn.inputs['Roughness'].default_value=.62;l.new(tc.outputs['Object'],tn.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.22;l.new(tn.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    if foam is not None:                                   # white water where the vertex value is high
        at=n.new('ShaderNodeAttribute');at.attribute_name='foam';ma=n.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';l.new(at.outputs['Fac'],ma.inputs[0]);ma.inputs[1].default_value=1.;t2=n.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=3.2;t2.inputs['Detail'].default_value=10;t2.inputs['Roughness'].default_value=.75;l.new(tc.outputs['Object'],t2.inputs['Vector']);sb=n.new('ShaderNodeMath');sb.operation='SUBTRACT';l.new(t2.outputs[0],sb.inputs[0]);sb.inputs[1].default_value=.62;l.new(sb.outputs[0],ma.inputs[2]);rp=n.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.08;rp.color_ramp.elements[1].position=.34;l.new(ma.outputs[0],rp.inputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(rp.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=(*col,1);mx.inputs[7].default_value=(.72,.78,.80,1);l.new(mx.outputs[2],b.inputs['Base Color']);mr=n.new('ShaderNodeMix');l.new(rp.outputs[0],mr.inputs[0]);mr.inputs[2].default_value=rough;mr.inputs[3].default_value=.8;l.new(mr.outputs[0],b.inputs['Roughness'])
    return w
def seaf(f,x0,x1,y0,y1,nx,ny,m,foam):
    o=grid(f,x0,x1,y0,y1,nx,ny,m,'sea');at=o.data.attributes.new('foam','FLOAT','POINT');at.data.foreach_set('value',[foam(v.co.x,v.co.y,v.co.z) for v in o.data.vertices]);return o
def steel(seed=0):return M_('steel%d'%seed,(.155,.115,.095),.62,.35,.45,2.2,.35,(.19,.085,.045))
def pier(x,y,top,m,P=None,wet=None):                       # round-ended stone pier with a cap
    R=random.Random(int(y*10));o=mesh('pier',[((1.05 if abs(a)>0 else 1)*q*(.95*math.cos(2*math.pi*i/40))*1.55+x,y+q*.78*math.sin(2*math.pi*i/40),z) for z,q,a in((-6,1.12,0),(top-.55,1.0,0),(top-.55,1.16,1),(top-.12,1.16,1),(top-.12,1.02,0),(top,1.02,0)) for i in range(40)],[(j*40+i,j*40+(i+1)%40,(j+1)*40+(i+1)%40,(j+1)*40+i) for j in range(5) for i in range(40)]+[tuple(range(200,240))],m,P,(0,0,0),.03)
    for i in range(7):z=-.6+i*(top+.1)/7;mesh('jn',[(1.56*1.0*.955*math.cos(2*math.pi*k/40)*1.0+x,y+.786*math.sin(2*math.pi*k/40),z+d) for d in(0,.035) for k in range(40)],[(k,(k+1)%40,40+(k+1)%40,40+k) for k in range(40)],M_('joint',(.05,.05,.05),.95,0,.2,3,0),P) if 0 else None
    return o
def girder(L,m,P,ties=True,rail=True):                     # a railway span, centre at origin, running along y: two plate girders, bracing, sleepers, rails
    h=.95
    for s in(1,-1):
        box('web',(.95*s,0,0),(.05,L,h),m,P,0)
        for z in(h/2,-h/2):box('fl',(.95*s,0,z),(.34,L,.06),m,P,.008)
        n=int(L/.9)
        for i in range(n+1):y=-L/2+.05+i*(L-.1)/n;box('st',(.95*s+.07*s,y,0),(.10,.045,h-.06),m,P,0);[ball((.95*s+.030*s+.005*s,y+.08,-.38+.152*k),.020,m,P,(.6,1,1),8) for k in range(6)]
    n=max(2,int(L/1.8))
    for i in range(n):
        a=-L/2+.1+i*(L-.2)/n;b=a+(L-.2)/n
        for z in(-.40,.38):cyl('br',(-.93,a,z),(.93,b,z),.035,m,P,8);cyl('br',(.93,a,z),(-.93,b,z),.035,m,P,8)
    tm=M_('tie',(.10,.075,.055),.95,0,.45,5,.5);rl=M_('rail',(.30,.25,.22),.30,.9,.35,6,.1)
    if ties:
        for i in range(int(L/.62)):box('ti',(0,-L/2+.25+i*.62,h/2+.10),(2.5,.24,.14),tm,P,.01)
    if rail:
        for s in(1,-1):box('rl',(.535*s,0,h/2+.24),(.065,L,.13),rl,P,.01)
TOP=3.4;SP_=6.4
def night(t,t2=0):                                          # storm at night: waves over the bridge, one span goes down
    random.seed(1)
def storm_(t,fall,back=8,front=-3,sgn=1,**k):
    f_=max(0,math.sin(t*23)*math.sin(t*7.1+1))**6 if (.5<t%2.35<.78) else 0;fl=1+9*f_ if 0 else 1+7*max(0,1-abs((t%2.35)-.62)/.10)*(.6+.4*math.sin(t*90))
    s=reset(sun_el=38,sun_az=-38,sky=.24*(.55+.45*fl),exp=1.15,energy=.55*fl,suncol=(.62,.76,1.),skycol=(.20,.29,.42),**k);pm=mat('stone',(.20,.19,.175),.8,0,.45,1.6,.8,(.075,.08,.075));A=1.15;f=lambda x,y:wave(x,y,t,A)+.0
    def foam(x,y,z):
        v=max(0,(z-.55)*.55)+max(0,nz.noise((x*.35+2,y*.35-t*.6,t*.3)))*.35
        for i in range(front,back):d=math.hypot((x)/2.3,(y-i*SP_)/1.5);v+=.9*max(0,1-abs(d-1.05)/.6)
        return v
    seaf(f,-15,15,-9,42,300,460,water((.012,.040,.050),1,t=t),foam);seaf(lambda x,y:f(x,y)-.25,-260,260,40,420,150,190,water((.012,.040,.050),1,t=t),lambda x,y,z:max(0,(z-.5)*.5))
    for i in range(front,back):
        pier(0,i*SP_,TOP,pm)
        if i==back-1:continue
        P=empty((0,(i+.5)*SP_,TOP+.56))
        if i in fall:
            u=max(0,t-fall[i]);P.location=(-min(u*1.1,1.6)*sgn-.4*u*sgn,(i+.5)*SP_,TOP+.56-4.6*max(0,u-.25)**2);P.rotation_euler=(.55*min(1.6,max(0,u-.15))**1.5,-.9*min(1.4,u)**1.6*sgn,.10*u)
            if P.location.z<-5:P.location.z=-5
        girder(SP_-.1,steel(),P)
    wh=bpy.data.materials.new('spray');wh.use_nodes=True;b=wh.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.85,.9,.95,1);b.inputs['Roughness'].default_value=.3;R=random.Random(5);V=[];F=[]
    def drop(p,r):
        n=len(V);V.extend([p+Vector((r,0,0)),p+Vector((-r,0,0)),p+Vector((0,r,0)),p+Vector((0,-r,0)),p+Vector((0,0,r*1.5)),p+Vector((0,0,-r*1.5))]);F.extend([(n+a,n+b,n+c) for a,b,c in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))])
    for i in range(front,back-1):                          # water bursts on the piers, each in its own rhythm
        per=1.5+.25*math.sin(i*3);q=((t+i*.47)%per)
        for _ in range(900):
            a=R.uniform(0,6.28);v0=R.uniform(2.5,7.5);o=R.uniform(.2,2.3);z=.5+v0*q-4.9*q*q;x=1.6*sgn+math.cos(a)*o*q*1.6;y=i*SP_+math.sin(a)*o*q*1.5
            if z>-.2:drop(Vector((x,y,z)),R.uniform(.006,.024)*(1+q*.4))
    for i,t0 in fall.items():                              # big splash where the span hits the sea
        q=t-t0-1.05
        if q>0:
            for _ in range(5200):
                a=R.uniform(0,6.28);v0=R.uniform(2,9.5);z=v0*q-4.9*q*q*.8;yy=(i+.5)*SP_+R.uniform(-3.2,3.2)+math.sin(a)*q*1.2;x=-1.9*sgn+math.cos(a)*q*R.uniform(.3,2.6)
                if z>-.3:drop(Vector((x,yy,z)),R.uniform(.008,.032))
    for _ in range(5200):                                  # rain driven sideways
        x,y,z=R.uniform(-7,7),R.uniform(-6,18),(R.uniform(0,12)-t*11*(1+.3*R.random()))%12-1.2;n=len(V);V.extend([Vector((x,y,z)),Vector((x+.006,y,z)),Vector((x+.13,y+.02,z+.36)),Vector((x+.136,y+.02,z+.36))]);F.append((n,n+1,n+3,n+2))
    mesh('spray',V,F,wh);fog(160,.010,(.60,.70,.85),30);return s
def storm1(t,**k):return storm_(t,{0:1.55,2:2.1},**k)
def storm2(t,**k):return storm_(t+4.1,{1:4.55,2:5.3,0:5.9},**k)
def calm(t,sun=(13,-34),exp=.45,miss=(),hi=10,lo=-3,top=True,col=(.012,.075,.085),amp=.16,skyc=(.36,.52,.74),sunc=(1,.74,.48),ties=None,**k):   # the bridge on a quiet day; miss = spans that are gone
    s=reset(sun_el=sun[0],sun_az=sun[1],sky=.62,exp=exp,energy=6.,suncol=sunc,skycol=skyc,**k);pm=mat('stone',(.44,.40,.35),.9,0,.35,1.4,.7,(.20,.18,.15));f=lambda x,y:wave(x,y,t*.6,amp)
    def foam(x,y,z):return max([0]+[.75*max(0,1-abs(math.hypot(x/2.2,(y-i*SP_)/1.4)-1.0)/.35) for i in range(lo,hi) if abs(y-i*SP_)<3])
    seaf(f,-14,14,-8,44,230,360,water(col,1,t=t),foam);seaf(lambda x,y:f(x,y)-.02,13.9,70,-20,44,130,150,water(col,t=t),lambda x,y,z:0);seaf(lambda x,y:f(x,y)-.02,-70,-13.9,-20,44,130,150,water(col,t=t),lambda x,y,z:0);grid(lambda x,y:f(x,y)-.06,-900,900,43,1500,140,200,water(col,t=t,sc=.5))
    for i in range(lo,hi):
        pier(0,i*SP_,TOP,pm)
        if i<hi-1 and i not in miss:P=empty((0,(i+.5)*SP_,TOP+.56));girder(SP_-.1,steel(),P)
    return s
def worker(loc,i=0,face=0,lh=None,rh=None,t=0,walk=0,h=1.66,helmet=0):   # railway man of 1964: shirt, rolled sleeves, trousers
    P=empty(loc);q=h/1.72;P.scale=(q,q,q);P.rotation_euler=(0,0,face);sw=math.sin(t*5.5+i)*walk;ph=math.cos(t*5.5+i);c={5:(.20,.135,.085),10:(.66,.58,.42),12:(.46,.20,.07),14:(.60,.54,.42)}.get(i) or [(.74,.72,.66),(.30,.36,.42),(.46,.40,.28),(.52,.50,.46),(.34,.26,.19)][i%5]
    wl=mat('sht%d'%i,c,.85,0,.10,12,.3);sk=M_('wskin',(.20,.095,.050),.5,0,.15,18,.05,sss=.06) if i not in(5,10,14) else M_('kskin',(.62,.36,.24),.55,0,.12,18,.05,sss=.12);tr=mat('tr%d'%i,[(.13,.125,.12),(.22,.17,.11),(.10,.12,.16)][i%3],.9,0,.2,14,.35);sh=M_('kshoe',(.050,.028,.018),.45,0,.5,16,.3);hr=mat('whr',(.020,.016,.014) if i not in(5,10,14) else (.20,.175,.15),.4,0,.3,30,0);bt=M_('blt',(.06,.03,.018),.5,0,.3,16,.2)
    coat('sh',[(.88,.165,.118,0),(.93,.172,.124,0),(1.00,.176,.128,0),(1.12,.188,.130,-.004),(1.28,.212,.132,-.012),(1.385,.204,.118,-.012),(1.445,.150,.092,-.006),(1.485,.078,.064,0),(1.515,.064,.060,.006)],wl,P,96,sw*.4,.03,i+2,zf=1.25);o=lathe('bl',[(.166,.872),(.172,.874),(.172,.912),(.166,.914)],bt,P,80);o.scale=(1,.735,1)
    o=lathe('cl',[(.062,1.495),(.074,1.490),(.078,1.515),(.062,1.535)],wl,P,64,(0,.004,0),1);clay('yk',[((-.14,-.085,1.36),(.14,-.085,1.36),.018,.018)],wl,P,.008,6)
    Hd=empty((0,.018,1.645));Hd.parent=P;clay('nk',[((0,.006,1.47),(0,.010,1.60),.054,.052)],sk,P,.008);clay('hd',[((0,0,.0),(0,.004,.035),.086,.088),((0,.034,-.055),(0,.046,-.040),.052,.056)],sk,Hd,.008,5);clay('hr',[((0,-.014,.022),(0,.004,.050),.089,.086),((0,-.030,-.005),(0,-.034,-.045),.074,.056)],hr,Hd,.007,5);strands((0,-.004,.024),.092,Hd,hr,1300,i,.06,zmin=-.60,w=.0019)
    for s in(1,-1):ball((.090*s,.004,-.012),.025,sk,Hd,(.45,.8,1.15),20)
    if i in(10,14):hm=mat('sun',(.62,.52,.34),.95,0,.2,30,.5);lathe('fd',[(.190,.034),(.186,.040),(.112,.050),(.106,.120),(.085,.138),(.0,.130)],hm,Hd,64,(0,-.004,0),1).rotation_euler=(-.08,0,0)
    if i==10 or i==12 and False:clay('pk',[((-.10,-.225,1.08),(.10,-.225,1.08),.10,.10),((-.10,-.215,1.30),(.10,-.215,1.30),.095,.095)],mat('pak',(.16,.17,.09),.9,0,.3,20,.5),P,.012,8);[tube([(x,-.10,1.40),(x*1.25,-.02,1.465),(x*1.5,.10,1.36)],.014,mat('pks',(.09,.08,.05),.9),P) for x in(-.11,.11)]
    if i==12:tbm=mat('gtb',(.55,.10,.06),.9,0,.25,26,.5);[setattr(lathe('tb',[(.066,-.020),(.112,-.016),(.124,0),(.112,.016),(.066,.020)],tbm,Hd,48,(0,-.002,.052+.014*j),1),'rotation_euler',(.18*math.sin(j*2.1),.24*(-1)**j,0)) for j in range(6)];ball((0,-.004,.130),.072,tbm,Hd,(1,1.1,.5))
    if helmet:hm=mat('hlm',(.80,.62,.10),.35,0,.15,8,.05);lathe('hl',[(.150,.046),(.146,.052),(.112,.060),(.108,.110),(.080,.150),(.0,.166)],hm,Hd,72,(0,.0,0),1);tube([(0,-.10*math.cos(a),.060+.108*math.sin(a)) for a in [math.pi*k/12 for k in range(13)]],.007,hm,Hd)
    for s,g in((-1,lh),(1,rh)):
        a=Vector((.180*s,-.006,1.37));hn=Vector(g) if g else Vector((.245*s,.05-.10*s*sw,.80));el=a.lerp(hn,.50)+Vector((.030*s,-.045,-.015));f=(hn-el).normalized()
        clay('slv',[(a,a.lerp(el,.95),.062,.050)],wl,P,.008,6);clay('fa',[(a.lerp(el,.85),el,.040,.039),(el,hn-f*.05,.039,.026)],sk,P,.007,5);sd=Vector((0,1,0)) if abs(f.y)<.8 else Vector((0,0,1));C=[(hn-f*.045,hn,.022,.028)]
        for j in range(4):b=hn+sd*(-.022+.0148*j);C+=[(b,b+f*.042+Vector((-.006*s,0,0)),.0094,.0088),(b+f*.042+Vector((-.006*s,0,0)),b+f*.066+Vector((-.018*s,0,0)),.0086,.0074)]
        C+=[(hn+sd*.022-f*.010,hn+sd*.040+f*.028,.0102,.0086)];clay('hnd',C,sk,P,.0042,4)
        y=.20*s*sw;lf=max(0,ph*s)*.06*walk;clay('leg',[((.078*s,0,.88),(.088*s,y*.5+.02,.48+lf*.5),.092,.066),((.088*s,y*.5+.02,.48+lf*.5),(.092*s,y-.01,.10+lf),.066,.060)],tr,P,.010,6);clay('sho',[((.092*s,y-.04,.045+lf),(.094*s,y+.06,.045+lf),.044,.045),((.094*s,y+.06,.045+lf),(.100*s,y+.165,.038+lf),.044,.032)],sh,P,.008,5)
    return P
def broken(t,**k):                                         # morning after: bare piers run out to sea, one man looks at them
    s=calm(t,miss=(1,2,3,4,5,6,7,8,9,10,11,12,13),hi=15,lo=-2,**k);P=empty((0,-3.2+SP_/2+.0,0));z=TOP+1.03+.14
    worker((-.05,2.5,z-.10),0,0,t=0)
    R=random.Random(3);m=steel()
    P=empty((1.3,7.4,.2));P.rotation_euler=(.52,.35,.22);girder(SP_,m,P);P=empty((-2.1,20.,-.2));P.rotation_euler=(-.35,.6,-.3);girder(SP_,m,P)
    for i in range(4):tube([(.535*(1 if i%2 else -1),2.95,z-.10),(.55*(1 if i%2 else -1),3.9,z-.16-.02*i),(.60*(1 if i%2 else -1)+.2,4.9,z-.75-.1*i),(.5*(1 if i%2 else -1)+.5,5.6,z-1.9)],.045,M_('rail',(.30,.25,.22),.30,.9,.35,6,.1)) if i<2 else None
    fog(700,.0009,(1,.80,.60),60);return s
def broken2(t,**k):return broken(t,**k)
def under(t,**k):                                          # sunken girders on the sea floor, light from above, fish
    s=reset(sun_el=72,sun_az=-30,sky=.14,exp=1.25,energy=13.,suncol=(.55,.92,1.),skycol=(.02,.17,.24),**k);sd=mat('sand',(.34,.33,.24),.95,0,.3,1.3,.8);h=lambda x,y:.25*nz.noise((x*.25,y*.25,1))+.025*math.sin(y*7+2*nz.noise((x*.8,y*.8,2)))+.02*nz.noise((x*6,y*6,1));grid(h,-16,16,-6,34,360,420,sd);m=steel(3)
    for x,y,z,a,b,c in((.5,4.2,.55,.10,.42,.45),(-2.9,9.5,.75,-.16,1.2,-.35),(3.1,12,.6,.05,-.5,1.1),(-.6,17,1.,.30,.2,.15)):P=empty((x,y,z));P.rotation_euler=(a,b,c);girder(SP_,m,P)
    pm=mat('stone',(.30,.29,.25),.9,0,.35,1.4,.9,(.12,.14,.10))
    for y,x in((7.5,4.3),(14,-4.6)):pier(x,y,8,pm)
    wt=mat('weed',(.10,.19,.07),.8,0,.4,6,.2);R=random.Random(8)
    for i in range(420):
        x,y=R.uniform(-6,6),R.uniform(-1.5,16);L_=R.uniform(.25,1.0);tube([(x+.10*j/5*math.sin(t*1.6+y+j*.6),y+.05*j/5*math.cos(t*1.3+x),h(x,y)+L_*j/5) for j in range(6)],.0045,wt)
    fm=mat('fish',(.48,.56,.58),.25,.6,.3,20,.1)
    for i in range(46):
        a=i*.37;q=R.uniform(.05,.11);x=-3.2+((R.uniform(0,7)+t*.95)%7);y=3.0+R.uniform(0,7);z=1.9+R.gauss(0,.5)+.1*math.sin(t*2+i);B=empty((x,y,z));B.rotation_euler=(0,.1*math.sin(t*3+i),.18*math.sin(t*9+i*2));ball((0,0,0),q,fm,B,(1.8,.35,.72),16);mesh('tl',[(-q*1.6,0,0),(-q*2.5,0,q*.7),(-q*2.5,0,-q*.7)],[(0,1,2)],fm,B)
    bb=mat('bub',(.8,.95,1),.05,0,0,1,0);bb.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1.
    for i in range(60):ball((1.2+.25*R.gauss(0,1)+.05*math.sin(t*5+i),3.4+.2*R.gauss(0,1),(R.uniform(0,6)+t*.9)%6+.3),R.uniform(.008,.032),bb,None,(1,1,.8),10)
    # water surface with holes of light = soft light patches
    g=bpy.data.materials.new('caust');g.use_nodes=True;n=g.node_tree.nodes;l=g.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');tc=n.new('ShaderNodeTexCoord');v=n.new('ShaderNodeTexVoronoi');v.voronoi_dimensions='4D';v.feature='DISTANCE_TO_EDGE';v.inputs['W'].default_value=t*.55;v.inputs['Scale'].default_value=1.05;l.new(tc.outputs['Object'],v.inputs['Vector']);rp=n.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.0;rp.color_ramp.elements[0].color=(1,1,1,1);rp.color_ramp.elements[1].position=.17;rp.color_ramp.elements[1].color=(.13,.13,.13,1);l.new(v.outputs[0],rp.inputs[0]);tb_=n.new('ShaderNodeBsdfTransparent');l.new(rp.outputs[0],tb_.inputs[0]);l.new(tb_.outputs[0],o.inputs['Surface']);c_=grid(lambda x,y:8.5,-40,40,-30,60,1,1,g);c_.visible_camera=False
    fog(70,.060,(.16,.60,.72),9.5);return s
def lift(t,D=5.,**k):                                      # a girder comes up out of the sea on chains, water running off it
    s=reset(sun_el=17,sun_az=-38,sky=.62,exp=.45,energy=6.,suncol=(1,.76,.50),skycol=(.36,.52,.74),**k);u=e(min(1,t/4.6));z=-.75+3.1*u;f=lambda x,y:wave(x,y,t*.6,.17);P0=(0,8.6)
    foam=lambda x,y,zz:1.0*max(0,1-max(abs(x-P0[0])/3.9,abs(y-P0[1])/1.7)**2.)*(1-.55*u)+.0
    seaf(f,-14,14,-4,40,280,360,water((.012,.075,.085),1,t=t),foam);seaf(lambda x,y:f(x,y)-.02,13.9,60,-10,40,130,150,water((.012,.075,.085),t=t),lambda x,y,z:0);seaf(lambda x,y:f(x,y)-.02,-60,-13.9,-10,40,130,150,water((.012,.075,.085),t=t),lambda x,y,z:0);grid(lambda x,y:f(x,y)-.06,-900,900,39,1500,140,200,water((.012,.075,.085),t=t,sc=.5))
    G=empty((P0[0],P0[1],z));G.rotation_euler=(.05*math.sin(t*1.1),.05*math.sin(t*1.3)+.05*(1-u),math.pi/2+.10+.03*math.sin(t*.8));girder(SP_,steel(2),G,ties=False,rail=False);ch=mat('chn',(.16,.14,.13),.5,.9,.4,12,.2);hk=(0,8.6,z+4.0)
    for sx in(-2.2,2.2):
        for sy in(-.9,.9):
            a=Vector(hk);b=Vector((sx*.99+.0,8.6+sy+.1*sx,z+.5));n=int((b-a).length/.12)
            for i in range(n):p=a.lerp(b,(i+.5)/n);o=ball(p,.050,ch,None,(.55 if i%2 else .30,.30 if i%2 else .55,1.35),10);o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
    ball(hk,.20,ch,None,(1,.7,1.2));cyl('rope',hk,(0,8.6,16),.035,ch,None,12);cyl('rope',(.18,8.6,z+4.1),(.18,8.6,16),.035,ch,None,12);wm=mat('drp',(.80,.90,.95),.1,0,0,1,0);R=random.Random(4);V=[];F=[]
    for i in range(1500):
        q=((R.random()+t*1.1*(.8+.4*R.random()))%1);zz=(z-.5)*(1-q*q);x=R.uniform(-3.2,3.2);y=8.6+R.choice((-.95,.95))+.1*x+R.gauss(0,.03)
        if zz>0 and R.random()<.35+.65*(1-u):r=R.uniform(.006,.016);n=len(V);V+=[(x-r,y,zz),(x+r,y,zz),(x,y,zz+r*9),(x,y,zz-r*3)];F+=[(0+n,1+n,2+n),(0+n,3+n,1+n)]
    mesh('dr',V,F,wm)
    bw=mat('hull',(.09,.085,.08),.7,.3,.5,2,.5,(.16,.075,.045));wd=mat('dck',(.28,.20,.13),.9,0,.4,3,.5,stretch=(6,1,1));B=empty((0,1.4,.35+.05*math.sin(t*1.5)));B.rotation_euler=(.012*math.sin(t*1.2),.010*math.sin(t*1.6),0)
    box('hl',(0,0,.0),(9,4.2,1.0),bw,B,.08)
    for i in range(14):box('dk',(0,-1.95+i*.30,.53),(9,.28,.06),wd,B,.008)
    for x in(-1.7,1.9):cyl('bt',(x,1.75,.55),(x,1.75,.95),.10,ch,B,24);cyl('bc',(x,1.75,.95),(x,1.75,1.0),.16,ch,B,24)
    w=[worker((-1.05,2.0,.95),1,.1,t=t),worker((.95,2.15,.95),2,-.12,rh=(.55,.15,1.72),t=t),worker((1.95,1.6,.95),4,-.25,t=t)];[setattr(v,'location',v.location+Vector((0,0,.05*math.sin(t*1.5)))) for v in w]
    for y in(22,28.4,34.8,41.2,47.6,54):pier(-7.5+(y-22)*.18,y,TOP,mat('stone',(.44,.40,.35),.9,0,.35,1.4,.7,(.20,.18,.15)))
    fog(700,.0009,(1,.80,.60),60);return s
def place(t,**k):                                          # the last span comes down between two piers
    u=e(min(1,t/1.9));s=calm(t,miss=(1,),hi=13,lo=-2,sun=(20,-48),**k);P=empty((0,1.5*SP_,TOP+.56+1.55*(1-u)));P.rotation_euler=(0,0,.06*(1-u)*math.sin(t*2));girder(SP_-.1,steel(2),P);ch=mat('chn',(.16,.14,.13),.5,.9,.4,12,.2);hk=Vector((0,1.5*SP_,P.location.z+3.6))
    for sx in(-.95,.95):
        for sy in(-2.2,2.2):cyl('c',hk,(sx,1.5*SP_+sy,P.location.z+.5),.030,ch,None,10)
    ball(hk,.18,ch);cyl('r',hk,hk+Vector((0,0,14)),.035,ch,None,10);z=TOP+1.03+.14
    worker((-.62,3.9,z-.10),1,-.1,t=t);worker((.70,4.6,z-.10),2,.15,rh=(.52,.12,1.75),t=t);worker((.1,14.2,z-.10),3,math.pi+.2,t=t);worker((-.7,15.3,z-.10),4,math.pi,t=t);fog(700,.0009,(1,.80,.60),60);return s
def smoke3(P0,n,t,vx,vy,vz,m,r0,r1,seed=1,sp=1.):
    R=random.Random(seed)
    for i in range(n):
        q=((i+.5)/n+t*.55*sp)%1;d=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1)))*.45*q;v=bpy.data.materials.new('smk');v.use_nodes=True;N=v.node_tree.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');p=N.new('ShaderNodeVolumePrincipled');p.inputs['Density'].default_value=2.4*m*(1-q)**1.3*min(1,q*12);p.inputs['Color'].default_value=(.80,.77,.74,1);v.node_tree.links.new(p.outputs[0],o.inputs['Volume']);ball(Vector(P0)+Vector((vx*q,vy*q,vz*q**.7))+d,r0+(r1-r0)*q,v,None,(1,1,.9),14)
def loco(P,t,v):                                           # steam engine, runs toward -y
    bk=mat('lbk',(.018,.018,.020),.30,.5,.3,6,.1);rd=mat('lrd',(.33,.025,.02),.4,.1,.3,8,.1);br=mat('lbr',(.80,.55,.20),.22,1.,.2,20,.05);st=mat('lst',(.40,.38,.36),.25,1.,.3,10,.1);lm=mat('lla',(1,.86,.6),.4,0,0,1,0,None,30)
    cyl('bo',(0,-2.9,1.72),(0,1.6,1.72),.72,bk,P,64);cyl('sb',(0,-3.5,1.72),(0,-2.9,1.72),.76,bk,P,64,None,.02);cyl('dr',(0,-3.58,1.72),(0,-3.5,1.72),.60,bk,P,64,None,.02);lathe('rg',[(.60,0),(.63,0),(.63,.03),(.60,.03)],br,P,64,(0,-3.60,1.72)).rotation_euler=(math.pi/2,0,0);cyl('hb',(0,-3.68,1.72),(0,-3.58,1.72),.09,br,P,32,None,.01)
    lathe('ch',[(.20,0),(.19,.45),(.25,.62),(.25,.70),(.17,.70)],bk,P,48,(0,-3.2,2.40));lathe('dm',[(.30,0),(.30,.28),(.20,.42),(0,.46)],br,P,48,(0,-1.2,2.36));lathe('dm2',[(.24,0),(.24,.2),(.16,.32),(0,.35)],bk,P,48,(0,.3,2.38))
    for y in(-2.,-.4,1.0):lathe('bd',[(.725,0),(.735,0),(.735,.05),(.725,.05)],br,P,64,(0,y,1.72)).rotation_euler=(math.pi/2,0,0)
    cyl('lp',(0,-3.62,2.62),(0,-3.40,2.62),.15,bk,P,32);cyl('ll',(0,-3.66,2.62),(0,-3.62,2.62),.125,lm,P,32);d=bpy.data.lights.new('sp','SPOT');d.energy=500;d.color=(1,.86,.62);d.spot_size=.6;o=link(bpy.data.objects.new('sp',d));o.parent=P;o.location=(0,-3.75,2.62);o.rotation_euler=(math.radians(80),0,0)
    box('cab',(0,2.45,2.05),(1.9,1.7,1.75),bk,P,.03);box('crf',(0,2.45,3.0),(2.15,2.1,.10),bk,P,.04);box('tn',(0,4.95,1.5),(1.8,2.9,1.2),bk,P,.04);box('fr',(0,.2,.95),(1.5,8.2,.20),bk,P,.02);box('bb',(0,-3.85,.92),(2.1,.16,.30),rd,P,.02)
    for s in(1,-1):
        cyl('bf',(.62*s,-4.10,.95),(.62*s,-3.9,.95),.14,st,P,32);box('rb',(.86*s,-.8,1.18),(.34,5.0,.05),bk,P,.01);cyl('cy',(.86*s,-3.35,.80),(.86*s,-2.5,.80),.23,bk,P,40,None,.02);tube([(.45*s,-3.84,1.06),(.40*s,-3.60,1.5),(.32*s,-3.58,1.95)],.018,br,P)
        for j,(y,r) in enumerate(((-2.7,.30),(-1.5,.52),(-.35,.52),(.8,.52),(4.1,.34),(5.6,.34))):
            W_=empty((.60*s,y,r+.04));W_.parent=P;W_.rotation_euler=(t*v/r,0,0);o=lathe('wr',[(r*.86,-.05),(r,-.05),(r,.05),(r*.86,.05),(r*.86,-.05)],rd if r>.4 else bk,W_,48);o.rotation_euler=(0,math.pi/2,0)
            for q in range(10):a=2*math.pi*q/10;cyl('sp',(0,.05*math.cos(a),.05*math.sin(a)),(0,r*.88*math.cos(a),r*.88*math.sin(a)),.018,rd,W_,8)
            cyl('hu',(-.06,0,0),(.06,0,0),.09,rd,W_,24)
        a=t*v/.52;dy,dz=-.24*math.sin(a),.24*math.cos(a);cyl('rd',(.72*s,-1.5+dy,.56+dz),(.72*s,.8+dy,.56+dz),.035,st,P,12);cyl('pr',(.76*s,-2.5,.80),(.76*s,-.35+dy,.56+dz),.030,st,P,12)
def train(t,**k):                                          # steam train comes over the sea at us
    s=calm(t,miss=(),hi=17,lo=-2,sun=(15,-56),**k);z=TOP+1.03+.21;v=5.2;y=21-t*v;P=empty((0,y,z));loco(P,t,v);cr=mat('crr',(.30,.045,.035),.5,0,.3,6,.15);cm=mat('crm',(.62,.52,.36),.6,0,.2,6,.15);gl=mat('glw',(.04,.05,.06),.08,0,.1,1,0);bk=M_('lbk2',(.03,.03,.03),.6)
    for c in range(4):
        C=empty((0,y+11.5+c*9.6,z));box('b',(0,0,1.35),(1.95,9.1,1.15),cr,C,.05);box('b2',(0,0,2.20),(1.95,9.1,.62),cm,C,.05);box('rf',(0,0,2.62),(1.8,9.15,.30),bk,C,.12);box('u',(0,0,.62),(1.6,8.6,.25),bk,C,.02)
        for i in range(9):
            for s_ in(1,-1):box('w',(.985*s_,-3.9+i*.97,2.16),(.03,.62,.50),gl,C,.01)
        for yy in(-3.4,-2.5,2.5,3.4):
            for s_ in(1,-1):cyl('w',(.55*s_,yy,.38),(.67*s_,yy,.38),.36,bk,C,28)
    smoke3((0,y-3.2,z+3.15),17,t,.9,9.5,2.6,1,.22,1.25);fog(700,.0009,(1,.80,.60),60);return s
def metro(t,**k):                                          # years later: a metro train on a tall viaduct at blue hour, he looks on
    s=reset(sun_el=5,sun_az=-70,sky=.42,exp=.75,energy=3.2,suncol=(1,.56,.36),skycol=(.16,.25,.50),**k);R=random.Random(12);cc=mat('conc',(.42,.41,.40),.85,0,.25,1.2,.4);gr=mat('asp',(.05,.05,.055),.55,0,.3,2,.4);grid(lambda x,y:0,-200,200,-20,300,2,2,gr);wr=[mat('wn%d'%i,c,.5,0,0,1,0,None,e_) for i,(c,e_) in enumerate([((1,.72,.40),3.),((.75,.86,1),2.2),((.03,.04,.05),0)])]
    for i in range(60):
        x=R.choice((-1,1))*R.uniform(17,70);y=R.uniform(18,190);w,h,d=R.uniform(8,15),R.uniform(10,44)*(.5+y/190),R.uniform(8,14);m=mat('bd%d'%i,[(.10,.11,.14),(.15,.13,.12),(.08,.09,.12)][i%3],.6,0,.2,.5,.1);box('bd',(x,y,h/2),(w,d,h),m,None,0);V=[[],[],[]]
        for a in range(int(w/1.6)):
            for b in range(int(h/2.4)):
                q=V[0 if R.random()<.30 else 1 if R.random()<.15 else 2];X,Z=x-w/2+.8+a*1.6,1.6+b*2.4;q+=[(X-.5,y-d/2-.04,Z-.6),(X+.5,y-d/2-.04,Z-.6),(X+.5,y-d/2-.04,Z+.6),(X-.5,y-d/2-.04,Z+.6)]
        for j in range(3):
            if V[j]:mesh('w',V[j],[(n,n+1,n+2,n+3) for n in range(0,len(V[j]),4)],wr[j])
    cx=lambda y:3.9-.0035*max(0,y-10)**2*.35
    for i in range(9):y=4+i*17;cyl('pl',(cx(y),y,0),(cx(y),y,7.1),.85,cc,None,40);box('pc',(cx(y),y,7.3),(5.,1.7,.8),cc,None,.15)
    ys=[-14+i*3 for i in range(60)];pr=[(-4.4,8.9),(-4.4,7.7),(-1.9,7.55),(1.9,7.55),(4.4,7.7),(4.4,8.9),(4.15,8.9),(4.15,7.95),(-4.15,7.95),(-4.15,8.9)];n=len(pr);mesh('vd',[(cx(y)+a,y,z) for y in ys for a,z in pr],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(59) for i in range(n)],cc)
    sv=mat('sv',(.50,.52,.55),.28,.9,.12,4,.03);bl=mat('stripe',(.62,.03,.05),.35,0,.1,4,0);lt=mat('wlit',(.86,.93,1),.5,0,0,1,0,None,5.);dk=mat('dkg',(.02,.025,.03),.08,0,0,1,0);hl_=mat('hdl',(1,.95,.85),.4,0,0,1,0,None,45);y0=46-t*9.5
    for c in range(5):
        y=y0+c*11.5;a=math.atan2(cx(y+1)-cx(y-1),2);C=empty((cx(y)-1.9,y,8.05));C.rotation_euler=(0,0,-a);box('b',(0,0,1.95),(2.9,11.2,3.1),sv,C,.28);box('s',(0,0,1.15),(2.94,11.0,.22),bl,C,0)
        for i in range(8):
            for s_ in(1,-1):box('w',(1.44*s_,-4.6+i*1.31,2.35),(.06,1.0,.95),lt,C,.04)
        if c==0:box('ws',(0,-5.58,2.35),(2.3,.10,1.25),dk,C,.10);[box('hl',(.95*s_,-5.62,1.15),(.34,.06,.16),hl_,C,.03) for s_ in(1,-1)]
    worker((-1.55,-5.3,9.0),0,-.10,h=1.70,helmet=1);box('ldg',(-1.6,-5.9,4.5),(5.2,2.4,9.0),cc,None,.04);[cyl('rl',(-4.1+i*.5,-4.75,9.0),(-4.1+i*.5,-4.75,10.0),.02,sv,None,12) for i in range(11)];cyl('rt',(-4.3,-4.75,10.0),(1.1,-4.75,10.0),.03,sv,None,16);point((-4.,-7.5,11.6),70,(1,.72,.45),.5);fog(420,.0022,(.62,.66,.85),60);return s
def months(t,**k):                                         # six calendar sheets on a desk over the bridge drawing; three are swept away
    s=reset(sun_el=8,sun_az=200,sky=.05,exp=.95,energy=0,skycol=(.10,.16,.32),**k);table(False);bp=mat('blue',(.018,.060,.17),.85,0,.15,14,.15);wt=mat('wht',(.70,.80,.90),.8,0,.05,9,0);box('bp',(0,0,.0025),(.74,.92,.002),bp,None,0);Z=.0042
    ln=lambda *q,r=.0009:[tube([(*a,Z),(*b,Z)],r,wt) for a,b in zip(q,q[1:])]
    for y0 in(.30,-.36):
        for d in(0,.028):ln((-.34,y0+d),(.34,y0+d))
        for i in range(8):x=-.32+i*.0914;ln((x-.016,y0),(x-.020,y0-.10));ln((x+.016,y0),(x+.020,y0-.10));ln((x-.026,y0),(x+.026,y0),r=.0018)
        for i in range(36):x=-.33+i*.0188;ln((x,y0),(x+.0094,y0+.028),(x+.0188,y0),r=.0005)
        ln(*[(-.34+.017*i,y0-.082+.005*math.sin(i*1.2)) for i in range(41)],r=.0006)
    pp=paper_mat();ink=mat('ink',(.03,.03,.035),.8,0,.1,5,0);rd=mat('redl',(.60,.03,.03),.6,0,.1,5,0)
    for i,nme in enumerate(('1','2','3','4','5','6')):
        c,r_=i%2,i//2;x,y=-.095+.19*c+.006*math.sin(i*4),.20-.205*r_;gone=i in(1,3,5);u=max(0,min(1,(t-3.55-.14*r_)/.60)) if gone else 0;u=u*u;P=empty((x+.75*u,y-.05*u+.03*r_*u,.0060+.0005*i+.18*math.sin(min(1,u*1.2)*math.pi)*.8));P.rotation_euler=(.5*u,1.3*u,.05*math.sin(i*2.7)+.9*u)
        V=[(-.083+.166*a/12,-.094+.188*b/12,.006*(max(0,a/12-.72)/.28)**2*(1+.4*math.sin(i))+.0016) for b in range(13) for a in range(13)];mesh('pg',V,[(b*13+a,b*13+a+1,(b+1)*13+a+1,(b+1)*13+a) for b in range(12) for a in range(12)],pp,P,(0,0,0),0,True);box('hd',(0,.076,.0026),(.150,.026,.0006),rd,P,0);words('MONTH',.019,mat('wi',(.85,.82,.74),.8),(0,.0755,.0032),(0,0,0),P,.0001);words(str(1+r_+3*c),.110,ink,(0,-.016,.0026),(0,0,0),P,.0001)
    br=mat('lb',(.75,.48,.16),.25,1.,.3,20,.1);cyl('pen',(.27,-.10,.010),(.33,.14,.010),.006,mat('pn',(.55,.30,.05),.5,0,.2,9,.1),None,8);lathe('glass',[(.0,0),(.034,0),(.036,.002),(.038,.085),(.036,.085),(.033,.006),(0,.006)],mat('gls',(.9,.95,1),.03,0,0,1,0),None,64,(-.30,.30,.003)).data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.95;lathe('tea',[(0,.008),(.0345,.008),(.0360,.070),(0,.070)],mat('tea',(.42,.19,.07),.15,0,0,1,0),None,48,(-.30,.30,.003))
    point((-.34,.10,.50),13+.5*math.sin(t*9),(1,.66,.36),.04);area((.6,-.5,.8),(0,0,0),6,.5,(.45,.60,1.));return s
_v2=view
def view(w,t,D):
    u=max(0,min(1,t/D));v=e(u);z=TOP+1.17;q=lambda a:a*(.6*math.sin(t*9.1)+.4*math.sin(t*14.3+1))
    C=dict(storm1=lambda:cam((9.4-.8*v+q(.05),-8.6+1.6*v,6.7-.3*v+q(.06)),(-.2+q(.05),8.6,2.6+q(.05)),31,16,8),storm2=lambda:cam((-5.2+q(.05),-.6+.8*v,2.3+q(.06)),(.2+q(.05),9.,2.5-.3*v+q(.05)),30,9,8),
     broken=lambda:cam((-1.05+.5*v,-1.9-.3*v,z+1.52+.25*v),(.10,7.,z+.95),35,4.5,4),broken2=lambda:cam((-.95+.20*v,1.10+.15*v,z+1.50),(.42,4.6,z+1.30),42,1.6,3.0),
     months=lambda:cam((.03,-.40+.04*v,.98-.10*v),(.0,-.005,.0),40,1.02,3.2),
     under=lambda:cam((-1.3+.5*v,-2.6+1.0*v,1.35+.15*v),(.25,5.5,1.55),27,6,5),lift=lambda:cam((.35-.3*v,-4.1+.3*v,2.75),(.1,8.6,2.45+.35*v),33,6.6,4.5),
     place=lambda:cam((-3.5+.4*v,-1.9,z+2.3),(.15,9.5,z+.15),32,10,5),train=lambda:cam((-4.3+.25*v,-3.6,z+.25),(.1,8.5-1.2*v,z+1.35),31,9,5),metro=lambda:cam((-2.05+.25*v,-8.5+.35*v,11.05),(.55,14,10.0),30,4.0,5))
    if w in C:C[w]()
    else:_v2(w,t,D)
if __name__=='__main__':main(globals())
