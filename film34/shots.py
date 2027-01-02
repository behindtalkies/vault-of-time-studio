from pal import *
import json
S=sys.argv[1];RX,RY=(int(v) for v in os.environ.get('RES','576x1024').split('x'));SPP=int(os.environ.get('SPP','24'));FPS=int(os.environ.get('FPS','30'));KF=FPS/12
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
PTS={}                                            # labels: name -> world point, projected for every frame
def proj(i):
    from bpy_extras.object_utils import world_to_camera_view as w2;s=bpy.context.scene;bpy.context.view_layer.update();o={}
    for k,p in PTS.items():q=w2(s,s.camera,V(p() if callable(p) else p));o[k]=(q.x,1-q.y,q.z)
    return o
def palace(M,sides=range(4),low=-4.5,pav=True,tw=True,g=True):
    for k in sides:facade(k*math.pi/2,M,low)
    if tw:[tower(a*W,b*W,M,low) for a in(-1,1) for b in(-1,1)]
    if pav:[bangla(x,y,TOP,k*math.pi/2,M) for k,(x,y) in enumerate([(0,-W+4),(W-4,0),(0,W-4),(-W+4,0)])]
    if g:garden(M)
def dust(n,a,b,r=(.015,.05),col=(.55,.85,.9),s=1.2,seed=2):
    rn=random.Random(seed);v=[];f=[]
    for i in range(n):
        p=V([mixf(a[k],b[k],rn.random()) for k in range(3)]);q=mixf(*r,rn.random()**2);k=len(v);v+=[tuple(p+V(d)*q) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))];f+=[(k+x,k+y,k+z) for x,y,z in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    return mesh('dust',v,f,emis('dustm',col,s))
def surf(z=0,s=1.6):                              # lake surface seen from below
    m=D.materials.new('surf');t=nt(m);t.nodes.clear();N=t.nodes;L=t.links;o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');g=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.name='WAVE';n.inputs['Scale'].default_value=.85;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=2.2;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.40;r.color_ramp.elements[0].color=(.02,.20,.24,1);r.color_ramp.elements[1].position=.68;r.color_ramp.elements[1].color=(.42,.98,.95,1)
    L.new(g.outputs['Position'],n.inputs['Vector']);L.new(n.outputs['Fac'],r.inputs[0]);cd=N.new('ShaderNodeCameraData');a=N.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=-.045;L.new(cd.outputs['View Distance'],a.inputs[0]);x=N.new('ShaderNodeMath');x.operation='EXPONENT';L.new(a.outputs[0],x.inputs[0]);q=N.new('ShaderNodeMix');q.data_type='RGBA';L.new(x.outputs[0],q.inputs[0]);q.inputs[6].default_value=(.0135,.137,.163,1);L.new(r.outputs[0],q.inputs[7]);L.new(q.outputs[2],e.inputs[0]);e.inputs[1].default_value=1.;L.new(e.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE';return mesh('surf',[(-300,-300,z),(300,-300,z),(300,300,z),(-300,300,z)],[(3,2,1,0)],m)
def pole(x,y,z0,z1,step=.5,r=.16):
    k=0;z=z0;a,b=emis('pw',(.95,.95,.9),.9),emis('pr',(.9,.07,.03),.9)
    while z<z1-1e-3:lathe('pole',[(r,z),(r,min(z1,z+step))],x,y,(a,b)[k%2],14);z+=step;k+=1
if S=='B':                                        # drop to the water, above the surface
    s=reset(RX,RY,SPP);M=mats();water(M,bump=.35);sky(s=1.);hills(M);palace(M,(0,1,3));light('SUN',(0,0,50),4.4,(1,.84,.62),tgt=(38,45,0));box('core',(-W+4.5,-W+4.5,-4.5),(W-4.5,W-4.5,TOP-.3),M['inner']);c=cam(30);NF=int(18*KF)
    def an(t):u=ss(t,-.5,1.5);look(c,(mixf(-26,-6,u),mixf(-84,-56,u),mixf(20,.45,u)),(mixf(0,-1,u),-20,mixf(3,2.2,u)))
elif S in('D','E'):                               # below the surface: the floors people talk about, then the real depth
    FOG.update(k=.027,col=(.007,.072,.086));s=reset(RX,RY,SPP,.45);M=mats(caust=.16,glow=9);sky((.01,.08,.09),(.01,.07,.08),.5,(.003,.015,.02));surf(0,.42);FL=[]
    for k in range(4):
        z=-4.*(k+1)-.0;g=[];n0=len(D.objects)
        for ang in(0,math.pi*1.5):
            H=[arch(x*4.3,z+.35,2.5,2.9) for x in range(-6,7)];o=place(wall('low',rect(-W,z,W,z+4.02),H,.7,M['stone']),ang,W-.35);g.append(o)
            R=mathutils.Matrix.Rotation(ang,4,'Z');o=box('led',(-W,-W-.28,z-.14),(W,-W+.02,z+.2),M['white']);o.matrix_world=R@o.matrix_world;g.append(o)
            o=box('gl',(-W+1,-W+6.2,z+.2),(W-1,-W+6.5,z+3.9),D.materials.get(f'g{k}') or emis(f'g{k}',(1.,.30,.055),0));o.matrix_world=R@o.matrix_world;g.append(o)
            o=place(wall('low2',rect(-W+1,z,W-1,z+4.0),[arch(x*3.1+1.2,z+.3,2.0,2.7) for x in range(-9,9)],.5,M['inner']),ang,W-3.4);g.append(o)
            for z0,z1 in((z-.02,z+.22),(z+3.8,z+4.0)):o=box('sl',(-W+.7,-W+.7,z0),(W-.7,-W+6.2,z1),M['inner']);o.matrix_world=R@o.matrix_world;g.append(o)
        for a in(-1,1):g.append(flat(octa(a*W,-W,z,z+4.02,3.05,M['stone'])))
        FL.append(g)
    for k in range(4):                            # glow fades towards the ceiling, like lamps on the floor
        t_=D.materials[f'g{k}'].node_tree;N_=t_.nodes;e_=N_['Emission'];tc=N_.new('ShaderNodeTexCoord');sx=N_.new('ShaderNodeSeparateXYZ');rp=N_.new('ShaderNodeValToRGB');t_.links.new(tc.outputs['Generated'],sx.inputs[0]);t_.links.new(sx.outputs[2],rp.inputs[0]);rp.color_ramp.elements[0].color=(1,.50,.14,1);rp.color_ramp.elements[1].color=(.30,.055,.008,1);rp.color_ramp.elements[1].position=.85;t_.links.new(rp.outputs[0],e_.inputs[0])
    bpy.context.view_layer.update();BM=[[o.matrix_world.copy() for o in g] for g in FL];bed=box('bed',(-300,-300,-6),(300,300,0),M['mud']);rn=random.Random(4);RK=[]
    for i in range(70):
        x,y=rn.uniform(-45,45),rn.uniform(-62,-32);q=rn.uniform(.2,.9);o=lathe('rock',[(.01,0),(q,q*.1),(q*.8,q*.5),(.01,q*.7)],0,0,M['mud'],7,.2);o.location=(x,y,0);RK.append(o)
    light('SUN',(0,0,50),3.6,(.62,.95,.90),tgt=(14,34,0),ang=.05);KL=[light('AREA',(0,-64,-2),2600,(.5,.95,1.),22,(0,-30,-9))];dust(420,(-26,-66,-16),(26,-36,-.5),(.008,.026));c=cam(30)
    def state(sq,zb,gl):                          # sq squeezes the floors, zb = lake bed height
        for k,g in enumerate(FL):
            D.materials[f'g{k}'].node_tree.nodes['Emission'].inputs[1].default_value=gl[k]
            for o,m in zip(g,BM[k]):o.matrix_world=mathutils.Matrix.Diagonal((1,1,sq,1))@m
        bed.location.z=zb
        for o in RK:o.location.z=zb
    if S=='D':
        NF=int(76*KF)
        def an(t):
            u=ss(t,-.4,1.6);w=max(0,(t-1.4)/4.9);q=w*w*(3-2*w) if w<1 else 1;look(c,(mixf(-10,-20,u)+mixf(0,18,q),mixf(-50,-66,u)+mixf(0,-4,q),mixf(-.8,-7.4,u)+mixf(0,-.6,q)),(mixf(-2,-3,u)+mixf(0,4,q),-28,mixf(-2,-7.6,u)))
            state(1,-16.3,[.35+1.55*ss(t,1.4+2.45+k*.42,1.4+2.6+k*.42)+(.45 if t<1.45 else 0) for k in range(4)])
        for k in range(4):PTS[str(k+1)]=(-19+0*k,-W-1,-4*(k+1)+2)
    else:
        NF=int(76*KF);pole(-6.2,-44,-16,0);PO=[o for o in D.objects if o.name.startswith('pole')]
        def an(t):
            q=ss(t,2.25,4.4);zb=mixf(-16.3,-4.55,q)+.18*math.sin(t*40)*(0<q<1);sq=4.5/16*q+1-q;u=ss(t,0,6.3);look(c,(mixf(-2,-5,u),mixf(-70,-58,q),mixf(-8.4,-1.9,q)),(mixf(1,-2,u),-28,mixf(-7.6,-1.6,q)));state(sq,zb,[1.9]*4)
            for o in PO:o.hide_render=max(v.co.z for v in o.data.vertices)<zb+.1
        PTS.update(top=(-6.2,-44,0),bot=lambda:(-6.2,-44,max(bed.location.z,-16)))
elif S=='F':                                      # a one-metre floor and a grown man
    s=reset(RX,RY,SPP,.2);M=mats();sky((.03,.05,.06),(.05,.06,.07),.5,(.02,.02,.02));box('fl',(-9,-3,-.3),(9,5,0),M['stone']);place(wall('bk',rect(-9,-.3,9,3.4),[arch(x*2.6,0,1.5,2.6) for x in range(-3,4)],.4,M['inner']),0,-4);box('bb',(-9,6,-1),(9,6.1,4),emis('blue',(.012,.075,.095),1.));CE=box('ce',(-9,-3.,0),(9,5,.45),M['stone']);UP=box('up',(-9,-2.9,.45),(9,5,6),M['inner']);fm=mat('fig',(.86,.84,.80),base2=(.80,.78,.74),bump=.02,rough=.55)
    mb=D.metaballs.new('man');mb.resolution=.045;mb.render_resolution=.028;mo=D.objects.new('man',mb);bpy.context.collection.objects.link(mo);mb.materials.append(fm);J0=dict(hd=(0,0,1.60),nk=(0,.0,1.42),ch=(0,.0,1.25),hp=(0,0,.93),shL=(-.20,0,1.38),shR=(.20,0,1.38),elL=(-.27,.02,1.10),elR=(.27,.02,1.10),haL=(-.27,-.06,.84),haR=(.27,-.06,.84),hiL=(-.10,0,.90),hiR=(.10,0,.90),knL=(-.11,-.02,.49),knR=(.11,-.02,.49),foL=(-.12,0,.07),foR=(.12,0,.07),toL=(-.13,-.15,.04),toR=(.13,-.15,.04))
    J1=dict(hd=(-.36,-.20,.80),nk=(-.24,-.10,.76),ch=(-.12,-.04,.72),hp=(.20,.05,.52),shL=(-.24,-.20,.74),shR=(-.22,.16,.74),elL=(-.12,-.34,.60),elR=(-.06,.34,.60),haL=(-.20,-.26,.52),haR=(-.14,.28,.50),hiL=(.18,-.08,.50),hiR=(.20,.14,.50),knL=(-.16,-.20,.46),knR=(-.10,.22,.44),foL=(.10,-.16,.07),foR=(.16,.18,.07),toL=(-.06,-.18,.04),toR=(0,.20,.04))
    BN=[('nk','ch',.095,.14),('ch','hp',.155,.135),('shL','shR',.085,.085),('shL','elL',.062,.050),('elL','haL',.050,.040),('shR','elR',.062,.050),('elR','haR',.050,.040),('hiL','knL',.092,.066),('knL','foL',.062,.046),('hiR','knR',.092,.066),('knR','foR',.062,.046),('foL','toL',.045,.040),('foR','toR',.045,.040),('hiL','hiR',.11,.11)];EL=[]
    for a,b,r0,r1 in BN:
        L=(V(J0[a])-V(J0[b])).length;n=max(3,int(L/.045))
        for i in range(n+1):e=mb.elements.new();e.radius=mixf(r0,r1,i/n)*1.42;EL.append((e,a,b,i/n))
    for d,r in(((0,0,.02),.125),((0,-.02,-.03),.11),((0,-.01,-.13),.07)):e=mb.elements.new();e.radius=r*1.38;EL.append((e,'hd','hd',d))
    mb.threshold=.25;light('AREA',(-2.6,-5.2,.95),260,(1,.82,.60),1.6,(0,0,.7));light('AREA',(3.5,2,1.0),90,(.35,.75,.95),2,(0,0,.6));light('POINT',(1.6,2.6,.8),40,(1,.55,.2),.2);dust(110,(-3,-3,.05),(3,3,2.4),(.0015,.004),(1,.8,.5),1.5);pole(.95,-.25,0,1.0,.1,.022);c=cam(42,5,4.);NF=int(84*KF)
    def an(t):
        h=mixf(2.75,1.02,ss(t,1.55,3.6)**1.25);p=ss(t,2.35,3.7);u=ss(t,0,6.8);CE.location.z=h;UP.location.z=h
        for e,a,b,i in EL:
            A_=V(J0[a]).lerp(V(J1[a]),p)
            if isinstance(i,tuple):e.co=A_+V(i)
            else:e.co=A_.lerp(V(J0[b]).lerp(V(J1[b]),p),i)
        look(c,(mixf(-1.5,-.3,u),mixf(-5.9,-3.55,ss(t,.5,4.6)),mixf(1.35,.66,ss(t,1.5,4.))),(0,0,mixf(1.2,.60,ss(t,1.5,4.))));c.data.dof.focus_distance=(V(c.location)-V((0,0,.8))).length
    PTS.update(a=(1.15,-.25,0),b=(1.15,-.25,1.0))
elif S=='G':                                      # the roof garden is dug: two metres of earth
    s=reset(RX,RY,SPP,.1);M=mats();sky(s=.95);hills(M);light('SUN',(0,0,50),4.6,(1,.84,.62),tgt=(-26,34,0),ang=.012);R_=1.35;Z=TOP
    for a,b in(((-24,-20,Z-4),(-R_,26,Z)),((R_,-20,Z-4),(24,26,Z)),((-R_,R_,Z-4),(R_,26,Z)),((-R_,-20,Z-4),(R_,-R_,Z))):box('so',a,b,M['soil'])
    for a,b in(((-24,-20,Z),(-R_-.25,26,Z+.10)),((R_+.25,-20,Z),(24,26,Z+.10)),((-R_-.25,R_+.25,Z),(R_+.25,26,Z+.10)),((-R_-.25,-20,Z),(R_+.25,-R_-.25,Z+.10))):box('gr',a,b,M['lawn'])
    rn=random.Random(3);gv=[];gf=[]
    for i in range(26000):                        # grass blades
        x,y=rn.uniform(-7,7),rn.uniform(-5,9)
        if max(abs(x),abs(y))<R_+.27:continue
        h=rn.uniform(.06,.16);a=rn.random()*6.28;k=len(gv);dx,dy=.012*math.cos(a),.012*math.sin(a);gv+=[(x-dx,y-dy,Z+.09),(x+dx,y+dy,Z+.09),(x+rn.gauss(0,.05),y+rn.gauss(0,.05),Z+.1+h)];gf.append((k,k+1,k+2))
    gm=mat('grass',(.13,.24,.035),base2=(.06,.13,.02),scale=2,bump=0);mesh('grass',gv,gf,gm)
    for i,(x,y,r) in enumerate([(-5.5,9,3.2),(6.5,11,3.4),(-9,3,2.6),(10,4,2.6)]):tree(x,y,Z,r,4.2,M,i,7000)
    bangla(0,17,Z,0,M,13,6);chhatri(-15,20,Z,M);chhatri(15,20,Z,M);PF=box('pf',(-R_,-R_,-.5),(R_,R_,0),M['soil']);HP=[]
    for i in range(260):                          # heap of dug earth and clods on the pit floor
        q=rn.uniform(.05,.24);o=lathe('clod',[(.01,-q*.6),(q*.8,-q*.3),(q,q*.15),(q*.55,q*.6),(.01,q*.75)],0,0,M['soil'],7,.25);o.rotation_euler=(rn.random()*6,rn.random()*6,0)
        if i<150:a=rn.random()*6.28;d=abs(rn.gauss(0,.55));o.location=(2.75+d*math.cos(a)*1.0,.1+d*math.sin(a)*1.5,Z+.1+max(0,.95-d*.95)*rn.uniform(.6,1.));o['k']=rn.random()
        elif i<190:o.location=(rn.uniform(-1.2,1.2),rn.uniform(-1.2,1.2),0);o['f']=1.
        else:o['fly']=rn.uniform(0,3.6);o['vx']=rn.uniform(1.9,2.9);o['vy']=rn.uniform(-.7,.7);o['x']=rn.uniform(-.7,.7);o['y']=rn.uniform(-.7,.8);o.scale=(.45,)*3
        HP.append(o)
    rt=[]
    for i in range(13):                           # roots sticking out of the cut earth
        a=rn.choice((0,1,2));z=Z-rn.uniform(.15,1.1);p=(-R_,rn.uniform(-1,1.2),z) if a==0 else (rn.uniform(-1.2,1.2),R_,z) if a==1 else (R_,rn.uniform(-1,1.2),z);d=V((1,0,0)) if a==0 else V((0,-1,0)) if a==1 else V((-1,0,0));cu=D.curves.new('rt','CURVE');cu.dimensions='3D';cu.bevel_depth=rn.uniform(.004,.010);sp=cu.splines.new('POLY');n=7;sp.points.add(n)
        for j in range(n+1):sp.points[j].co=(*(V(p)+d*(.05*j)+V((rn.gauss(0,.02)*j,rn.gauss(0,.02)*j,-.012*j*j))),1)
        o=D.objects.new('rt',cu);bpy.context.collection.objects.link(o);cu.materials.append(M['bark']);rt.append((o,z))
    sh=[lathe('hd',[(.022,0),(.022,1.15)],0,0,M['wood'],10),box('bl',(-.13,-.012,-.34),(.13,.012,.02),mat('steel',(.35,.36,.38),metal=1,rough=.35,bump=.05))];pole(-R_+.16,R_-.14,Z-2.0,Z+.0,.25,.035);PO=[o for o in D.objects if o.name.startswith('pole')];light('AREA',(-1.5,-3.4,Z+2.6),90,(1,.85,.62),1.6,(0,.4,Z-1.5));c=cam(30);NF=int(68*KF)
    dep=lambda t:2.0*ss(t,.9,4.1)
    def an(t):
        d=dep(t);PF.location.z=Z-d-.0;u=ss(t,-.3,5.0);look(c,(mixf(-7.,-.75,u),mixf(-9.5,-2.05,u),mixf(Z+5.2,Z+1.75,u)),(mixf(.5,.12,u),mixf(2.5,.55,u),mixf(Z+.6,Z-1.35,u)))
        for o in HP:
            if 'k' in o:o.hide_render=o['k']>d/2
            elif 'f' in o:o.location.z=Z-d+.03
            else:
                q=((t-o['fly']-.9)%1.1);on=.9<t<4.2 and t>o['fly']*.3+.9;o.hide_render=not on or q>.95;o.location=(o['x']+o['vx']*q,o['y']+o['vy']*q,Z-d+(3.2+d*1.15)*q-4.4*q*q)
        for o,z in rt:o.hide_render=z<Z-d+.05
        for o in PO:o.hide_render=max(v.co.z for v in o.data.vertices)<Z-d+.02
        k=.5+.5*math.sin(t*6.);M4=mathutils.Matrix.Translation((.25+.15*math.sin(t*3),.15,Z-d+.28+.38*k*(t<4.1)))@mathutils.Matrix.Rotation(.45-.5*k*(t<4.1),4,'Y')@mathutils.Matrix.Rotation(.3,4,'X')
        for o in sh:o.matrix_world=M4
    PTS.update(a=(-R_+.16,R_-.14,Z),b=lambda:(-R_+.16,R_-.14,PF.location.z))
elif S=='H':                                      # the palace is lifted open: earth in the middle
    s=reset(RX,RY,SPP,.15);M=mats();sky((.035,.10,.13),(.10,.20,.23),.8,(.01,.03,.04));AQ=mat('aq',(.02,.14,.17),base2=(.012,.10,.125),scale=.3,rough=.12,bump=.1);low=-4.5;CW=4.5
    hw=lambda side:None
    facade(math.pi,M);facade(math.pi/2,M,half=(0,W));facade(-math.pi/2,M,half=(-W,0))
    for a in(-1,1):tower(a*W,W,M)
    bangla(0,W-4,TOP,math.pi,M);garden(M,0.0);box('bed',(-90,-150,low-3),(90,60,low),mat('bedm',(.17,.12,.07),base2=(.075,.052,.03),scale=.35,bump=1.5))
    for a in(-1,1):box('wat',(min(a*W,a*60),0.02,low),(max(a*W,a*60),60,0),AQ)
    box('watb',(-W,W,low),(W,60,0),AQ)
    LY=[(-4.5,-1.2,(.13,.070,.036)),(-1.2,2.2,(.20,.105,.050)),(2.2,5.2,(.27,.150,.070)),(5.2,TOP-.25,(.15,.078,.036))]
    for z0,z1,cc in LY:box('ea',(-W+CW,0.04,z0),(W-CW,W-CW,z1),mat('e',cc,base2=tuple(v*.45 for v in cc),scale=.9,bump=1.4))
    rn=random.Random(8);M['rk']=mat('rk',(.30,.20,.12),base2=(.17,.11,.065),scale=2)
    for i in range(120):
        q=rn.uniform(.10,.42);o=lathe('st',[(.01,-q*.6),(q*.8,-q*.3),(q,q*.15),(q*.55,q*.6),(.01,q*.75)],rn.uniform(-W+CW+.6,W-CW-.6),.05,M['rk'],7,.25);o.location.z=rn.uniform(-4.2,6.6);o.scale=(1,.35,1)
    LT=[]
    for a in(-1,1):
        x0,x1=sorted((a*(W-.7),a*(W-CW)));iw=sorted((a*(W-CW),a*(W-CW-.6)));box('iw',(iw[0],0,low),(iw[1],W-CW,TOP-.2),M['stone'])
        for z in(MID,TOP-.55):box('sl',(x0,0,z-.35),(x1,W-.7,z),M['floor'])
        box('sl',(x0,0,-2.3),(x1,W-.7,-1.95),M['stone']);box('ow',(sorted((a*W,a*(W-.7)))[0],0,low),(sorted((a*W,a*(W-.7)))[1],.5,TOP+.55),M['stone'])
        for y in range(2,24,5):
            LT.append(light('POINT',(a*(W-2.6),y,MID+2.6),150,(1,.58,.24),.25));LT.append(light('POINT',(a*(W-2.6),y,1.9),90,(1,.52,.2),.25))
            o=wall('ar',rect(x0,MID,x1,TOP-.9),[arch((x0+x1)/2,MID+.01,2.5,2.9)],.35,M['inner']);o.matrix_world=mathutils.Matrix.Translation((0,y+1.5,0))@mathutils.Matrix.Rotation(math.pi/2,4,'X')
    n0=set(D.objects);facade(0,M);facade(math.pi/2,M,half=(-W,0));facade(-math.pi/2,M,half=(0,W));[tower(a*W,-W,M) for a in(-1,1)];bangla(0,-W+4,TOP,0,M);box('t2',(-W+.4,-W+.4,TOP-.25),(W-.4,-.02,TOP),M['floor'])
    for sx in(-1,1):
        box('bd',(min(sx*2.2,sx*19),-19,TOP),(max(sx*2.2,sx*19),-2.2,TOP+.22),M['lawn'])
        for k in range(4):tree(sx*(5+k*3.6),-5-3*((k*7)%5),TOP,2.9 if k%2 else 1.3,4.2 if k%2 else 1.3,M,90+k+sx,3000 if k%2 else 1200)
    wt=mat('wtop',(.02,.14,.17),base2=(.012,.10,.125),scale=.3,rough=.08,bump=.1);box('wf',(-60,-60,low+.05),(60,-.02,0),wt)
    FR=D.objects.new('FR',None);bpy.context.collection.objects.link(FR);bpy.context.view_layer.update()
    for o in set(D.objects)-n0-{FR}:
        if o.parent is None:m=o.matrix_world.copy();o.parent=FR;o.matrix_world=m
    light('SUN',(0,0,50),3.6,(1,.86,.66),tgt=(30,48,0),ang=.02);light('AREA',(-10,-70,30),30000,(1,.88,.70),26,(0,0,2));light('AREA',(30,-34,16),5200,(1,.80,.55),9,(16,0,1));light('AREA',(60,-30,10),7000,(.4,.8,1.),20,(10,0,0));c=cam(31);NF=int(80*KF)
    def an(t):
        q=max(0,min(1,(t-.15)/1.5));FR.location.z=95*q*q*(3-2*q)**1.0+0;u=ss(t,-.5,6.8);v=ss(t,1.9,6.6);look(c,(mixf(-30,-4,u)+mixf(0,14,v),mixf(-98,-64,u)+mixf(0,20,v),mixf(42,10,u)+mixf(0,-3.5,v)),(mixf(0,18.5,v),0,mixf(-1,1.9,u)))
    PTS.update(soil=(0,0,1.5),corL=(-W+2.6,0,5),corR=(W-2.6,0,4.6),gar=(16,6,TOP+2.5),soil2=(14,0,1.5))
elif S=='I':                                      # lime mix: jaggery, guggul, fenugreek falling in slow motion
    s=reset(RX,RY,SPP+8,.0);M=mats();sky((.05,.05,.05),(.10,.085,.07),.6,(.03,.03,.03));rn=random.Random(5);n=150;v=[];f=[]
    import mathutils.noise as no
    for j in range(n+1):
        for i in range(n+1):x,y=(i/n-.5)*5,(j/n-.5)*5;r=math.hypot(x,y);z=.10*no.noise((x*1.3,y*1.3,2))+.035*no.noise((x*5,y*5,7))+.05*math.sin(r*9-1.)*math.exp(-r*1.1)+.10*max(0,r-1.2);v.append((x,y,z))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    lime=mesh('lime',v,f,mat('lime',(.78,.68,.56),base2=(.70,.57,.45),scale=2.5,bump=.25,rough=.45,spec=.5),True);lathe('pan',[(2.0,-.3),(2.15,.25),(2.25,.42),(2.32,.40),(2.2,-.3)],0,0,mat('iron',(.09,.085,.08),metal=1,rough=.5,bump=.5),80)
    bm=mat('brick',(.38,.13,.065),base2=(.24,.075,.04),scale=5,bump=1.)
    for r in range(12):
        for k in range(-6,7):x=k*.95+(r%2)*.47;box('br',(x,3.2+.05*rn.random(),-.6+r*.34),(x+.88,3.8,-.6+r*.34+.28),bm)
    box('bw',(-7,3.3,-1),(7,3.9,4),M['white']);box('tb',(-7,-7,-.35),(7,3.3,-.3),M['wood'])
    gur=mat('gur',(.52,.22,.045),base2=(.34,.12,.02),scale=3.,bump=.5,rough=.3,spec=.6);gug=mat('gug',(.75,.34,.05),base2=(.50,.17,.02),scale=4,bump=.15,rough=.12,spec=.8);met=mat('met',(.62,.40,.10),base2=(.48,.28,.06),scale=9,bump=.2,rough=.5);P_=[]
    def add(kind,t0,x,y,m,prof,sc,seg):
        o=lathe(kind,prof,0,0,m,seg,.0);o['t0']=t0;o['x']=x;o['y']=y;o['r']=(rn.uniform(-3,3),rn.uniform(-3,3),rn.uniform(-3,3));o.scale=sc;P_.append(o)
    for i in range(9):q=rn.uniform(.16,.30);o=box('gur',(-q,-q*.8,-q*.7),(q,q*.8,q*.7),gur);b=o.modifiers.new('b','BEVEL');b.width=.05;b.segments=3;o['t0']=.95+.07*i+rn.random()*.15;o['x']=rn.uniform(-.95,.7);o['y']=rn.uniform(-.7,.7);o['r']=(rn.uniform(-3,3),rn.uniform(-3,3),rn.uniform(-3,3));o.scale=(1,1,1);P_.append(o)
    for i in range(26):q=rn.uniform(.06,.13);add('gug',1.8+rn.random()*.5,rn.uniform(-1.,1.),rn.uniform(-.9,.8),gug,[(.01,-1),(.6,-.8),(1,-.1),(.8,.6),(.01,1)],(q,q*.9,q*1.1),12)
    for i in range(230):q=rn.uniform(.030,.042);add('met',2.55+rn.random()*.95,rn.gauss(0,.55),rn.gauss(0,.45),met,[(.01,-1),(.8,-.7),(1,0),(.8,.7),(.01,1)],(q*1.5,q*.9,q*.8),8)
    light('AREA',(-3.2,-1.5,3.6),330,(1,.80,.55),1.3,(0,0,0));light('AREA',(3.5,1.8,2.2),150,(.55,.80,1),1.2,(0,0,.1));light('AREA',(0,-4,1.5),40,(1,.9,.8),2,(0,0,.2));c=cam(50,4,1.6);NF=int(48*KF)
    def an(t):
        u=ss(t,-.5,4.2);look(c,(mixf(-1.7,1.0,u),mixf(-4.3,-3.5,u),mixf(1.55,2.1,u)),(0,.05,mixf(.55,.15,u)));c.data.dof.focus_distance=(V(c.location)-V((0,0,.15))).length
        for o in P_:
            q=t-o['t0'];T=.62;o.hide_render=q<-.02
            if q<T:z=.13+2.9*(1-(q/T)**1.6);w=q
            else:z=.13-.05*ss(q,T,T+.5);w=T
            o.location=(o['x'],o['y'],z+(.1 if o.name.startswith('gur') else 0));o.rotation_euler=[a*w for a in o['r']]
elif S=='J':                                      # flooded corridor and a closed door
    FOG.update(k=.085,col=(.006,.060,.070));s=reset(RX,RY,SPP+8,.6);M=mats(caust=.0);sky((.01,.05,.06),(.01,.05,.06),.35,(.0,.01,.012));L_=26
    box('fl',(-2.4,-4,-.4),(2.4,L_,0),M['mud']);box('ce',(-2.4,-4,4.2),(2.4,L_,4.6),M['stone'])
    for a in(-1,1):o=wall('sw',rect(-4,0,L_,4.2),[arch(y,.5,1.5,2.8) for y in range(1,24,4)],.6,M['stone']);o.matrix_world=mathutils.Matrix.Translation((a*2.4,0,0))@mathutils.Matrix.Rotation(math.pi/2,4,'Z')@mathutils.Matrix.Rotation(math.pi/2,4,'X')
    for y in range(-1,24,4):o=wall('ar',rect(-2.4,0,2.4,4.2),[arch(0,-.01,3.5,3.9)],.5,M['stone']);o.matrix_world=mathutils.Matrix.Translation((0,y,0))@mathutils.Matrix.Rotation(math.pi/2,4,'X')
    box('dw',(-2.4,23.6,0),(2.4,24,4.2),M['stone'])
    for a in(-1,1):
        box('dr',(min(a*.03,a*1.3),23.35,0),(max(a*.03,a*1.3),23.6,3.1),M['wood'])
        for z in(.4,1.1,1.8,2.5):
            box('bd',(min(a*.05,a*1.28),23.28,z),(max(a*.05,a*1.28),23.35,z+.10),mat('br',(.45,.25,.08),metal=1,rough=.35))
            for q in(.25,.55,.85,1.1):lathe('sd',[(.055,0),(.04,.05),(.01,.07)],0,0,D.materials['br'],8).matrix_world=mathutils.Matrix.Translation((a*q,23.28,z+.05))@mathutils.Matrix.Rotation(math.pi/2,4,'X')
    lathe('ring',[(.16,-.03),(.19,0),(.16,.03),(.13,0),(.16,-.03)],0,0,D.materials['br'],24).matrix_world=mathutils.Matrix.Translation((.3,23.2,1.55))@mathutils.Matrix.Rotation(math.pi/2,4,'X')
    for y in range(1,24,4):light('SPOT',(-5.5,y-.6,5.2),2600,(.45,.95,.95),.35,(1.0,y+.4,0),spot=.55)
    light('SPOT',(0,17,3.9),1500,(1,.72,.40),.3,(0,23.6,1.4),spot=.8);dust(330,(-2.2,0,.1),(2.2,23,4),(.003,.008),(.7,1,.95),1.4);c=cam(24);NF=int(66*KF)
    def an(t):u=ss(t,-1.2,5.9);look(c,(.35*math.sin(t*.8),mixf(-1.5,16.2,u),1.75+.12*math.sin(t*1.1)),(.1*math.sin(t*.8),24,1.65),.03*math.sin(t*.9))
a=sys.argv[2] if len(sys.argv)>2 else 'all';out=os.environ.get('OUT','../r3/')+S
if '/' in a:
    i,n=map(int,a.split('/'));only=list(range(i,NF,n))
elif a!='all':only=[int(float(v)*FPS) for v in a.split(',')]   # seconds
else:only=list(range(NF))
run(S,NF,1,an,out,FPS,only)
if PTS and (a=='all' or a.startswith('0/')):json.dump([(an(i/FPS),proj(i))[1] for i in range(NF)],open(out+'.json','w'))
