from kit3d import *
import bmesh
FOG=(.012,.085,.125)
def murk(m,d0=20.,col=FOG,caust=True,z0=-14):        # water colour by distance + light ripples on top faces
    n=m.node_tree.nodes;l=m.node_tree.links;out=n.get('Material Output');b=out.inputs[0].links[0].from_socket
    cd=n.new('ShaderNodeCameraData');ml=n.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=-1/d0;l.new(cd.outputs['View Distance'],ml.inputs[0]);ex=n.new('ShaderNodeMath');ex.operation='EXPONENT';l.new(ml.outputs[0],ex.inputs[0]);iv=n.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;l.new(ex.outputs[0],iv.inputs[1])
    g=n.new('ShaderNodeNewGeometry');sp=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Position'],sp.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=z0;mr.inputs[2].default_value=1;l.new(sp.outputs['Z'],mr.inputs[0])
    rp=n.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(.002,.016,.03,1);rp.color_ramp.elements[1].color=(.05,.30,.36,1);e=rp.color_ramp.elements.new(.55);e.color=(*col,1);l.new(mr.outputs[0],rp.inputs[0])
    em=n.new('ShaderNodeEmission');l.new(rp.outputs[0],em.inputs[0]);mx=n.new('ShaderNodeMixShader');l.new(iv.outputs[0],mx.inputs[0]);l.new(b,mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2])
    if caust:
        bs=n.get('Principled BSDF');vo=n.new('ShaderNodeTexVoronoi');vo.feature='SMOOTH_F1';vo.inputs['Scale'].default_value=1.1;mp=n.new('ShaderNodeMapping');mp.name='ca';l.new(g.outputs['Position'],mp.inputs[0]);ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=.9;l.new(mp.outputs[0],ns.inputs['Vector']);ad=n.new('ShaderNodeVectorMath');ad.operation='ADD';l.new(mp.outputs[0],ad.inputs[0]);l.new(ns.outputs[1] if len(ns.outputs)>1 else ns.outputs[0],ad.inputs[1]);l.new(ad.outputs[0],vo.inputs['Vector'])
        pw=n.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=5;l.new(vo.outputs['Distance'],pw.inputs[0]);k=n.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=1.3;l.new(pw.outputs[0],k.inputs[0]);cb=n.new('ShaderNodeEmission');cb.inputs[0].default_value=(.35,.75,.75,1);nz_=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Normal'],nz_.inputs[0]);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.5;a.inputs[2].default_value=.22;a.use_clamp=True;l.new(nz_.outputs['Z'],a.inputs[0]);mm=n.new('ShaderNodeMath');mm.operation='MULTIPLY';l.new(k.outputs[0],mm.inputs[0]);l.new(a.outputs[0],mm.inputs[1]);l.new(mm.outputs[0],cb.inputs[1]);ash=n.new('ShaderNodeAddShader');l.new(b,ash.inputs[0]);l.new(cb.outputs[0],ash.inputs[1]);l.new(ash.outputs[0],mx.inputs[1])
    l.new(mx.outputs[0],out.inputs[0]);return m
def lathe(name,prof,m,P,n=64):                 # prof: (x,r) along the torpedo
    V=[(x,r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for x,r in prof for i in range(n)];F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)];return mesh(name,V,F,m,P,(0,0,0),0,True)
def torpedo(mb,mh,mk,br):                      # Mark 14: 6.25 m long, 53 cm wide, nose at x=0, body behind it
    P=empty();R=.2665
    nose=[(0,.001),(-.004,.05),(-.015,.10),(-.045,.155),(-.10,.20),(-.20,.235),(-.36,.257),(-.56,R),(-1.55,R)]
    lathe('head',nose,mh,P);lathe('ring',[(-1.55,R),(-1.55,R+.006),(-1.60,R+.006),(-1.60,R)],mk,P);lathe('body',[(-1.60,R),(-4.75,R),(-5.05,.245),(-5.35,.195),(-5.62,.13),(-5.78,.095)],mb,P)
    for x in(-2.35,-3.55,-4.40):lathe('r',[(x,R),(x,R+.004),(x-.03,R+.004),(x-.03,R)],mk,P)
    random.seed(1)
    for x in(-1.50,-1.66,-2.30,-3.50,-4.35):
        for i in range(20):a=2*math.pi*i/20;cyl('scr',(x,(R-.004)*math.cos(a),(R-.004)*math.sin(a)),(x,(R+.005)*math.cos(a),(R+.005)*math.sin(a)),.011,mk,P,8)
    cyl('exp',(-.95,0,-R+.02),(-.95,0,-R-.012),.11,mk,P,32,.10,.004);cyl('plug',(-2.0,0,R-.01),(-2.0,0,R+.012),.05,mk,P,20)
    for a in range(4):
        q=empty((0,0,0));q.parent=P;q.rotation_euler=(a*math.pi/2,0,0);prism('fin',[(-4.95,.20),(-5.55,.10),(-5.72,.10),(-5.72,.285),(-5.45,.285)],-.008,.008,mb,q,.003)
    pr=[]
    for k,x in enumerate((-5.84,-5.99)):
        H=empty((x,0,0));H.parent=P;cyl('hub',(.07,0,0),(-.08,0,0),.085-.018*k,br,H,28,.07-.03*k)
        for i in range(4):
            V=[];nu,nv=8,10
            for u in range(nu+1):
                r=.06+.19*u/nu;w=.085*math.sin(math.pi*(.18+.72*u/nu));tw=math.radians(62-34*u/nu)*(1 if k==0 else -1)
                for v in range(nv+1):c=(v/nv*2-1)*w;V.append((c*math.cos(tw),c*math.sin(tw),r+.02*(1-(v/nv*2-1)**2)))
            o=mesh('bl',V,[(u*(nv+1)+v,u*(nv+1)+v+1,(u+1)*(nv+1)+v+1,(u+1)*(nv+1)+v) for u in range(nu) for v in range(nv)],br,H,(0,0,0),0,True);o.rotation_euler=(i*math.pi/2+k*.5,0,0);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.008
        pr.append(H)
    return P,pr
def foam(mname='foamy',seed=1):
    m=bpy.data.materials.new(mname);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(.75,.93,.95,1);b.inputs['Emission Color'].default_value=(.35,.72,.76,1);b.inputs['Emission Strength'].default_value=.25
    t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=5.5;t.inputs['Detail'].default_value=12;t.inputs['Roughness'].default_value=.75;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.name='flow';mp.inputs['Scale'].default_value=(.55,1,1);l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector'])
    at=n.new('ShaderNodeAttribute');at.attribute_name='a';su=n.new('ShaderNodeMath');su.operation='ADD';l.new(t.outputs[0],su.inputs[0]);l.new(at.outputs['Fac'],su.inputs[1]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.86;r.color_ramp.elements[1].position=1.15 if False else 1.;l.new(su.outputs[0],r.inputs[0]);mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.55;l.new(r.outputs[0],mu.inputs[0]);l.new(mu.outputs[0],b.inputs['Alpha']);return m
def trail(P,m,L=16):                           # exhaust bubbles behind the propellers, three shells
    for s in range(3):
        nx,ny=90,28;V=[];A=[]
        for i in range(nx+1):
            u=i/nx;x=-6.0-u*L;r=(.07+.42*u**.7)*(.5+.25*s)
            for j in range(ny):a=2*math.pi*j/ny+s;V.append((x,r*math.cos(a),r*math.sin(a)+.55*u**1.4));A.append(.52*(1-u)**.6*min(1,u*14)+.05)
        o=mesh('tr',V,[(i*ny+j,i*ny+(j+1)%ny,(i+1)*ny+(j+1)%ny,(i+1)*ny+j) for i in range(nx) for j in range(ny)],m,P,(0,0,0),0,True);a=o.data.attributes.new('a','FLOAT','POINT');a.data.foreach_set('value',A);o.visible_shadow=False
def surface():
    me=bpy.data.meshes.new('o');me.from_pydata([(0,0,0)],[],[]);o=bpy.data.objects.new('surf',me);bpy.context.scene.collection.objects.link(o);q=o.modifiers.new('o','OCEAN');q.geometry_mode='GENERATE';q.resolution=12;q.viewport_resolution=12;q.spatial_size=50;q.repeat_x=4;q.repeat_y=4;q.wave_scale=.55;q.choppiness=.9;q.wind_velocity=7;q.random_seed=5;o.location=(-100,-100,0)
    m=bpy.data.materials.new('srf');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();out=n.new('ShaderNodeOutputMaterial');out.name='Material Output';e=n.new('ShaderNodeEmission');g=n.new('ShaderNodeNewGeometry');lw=n.new('ShaderNodeVectorMath');lw.operation='DOT_PRODUCT';l.new(g.outputs['Normal'],lw.inputs[0]);l.new(g.outputs['Incoming'],lw.inputs[1]);ab=n.new('ShaderNodeMath');ab.operation='ABSOLUTE';l.new(lw.outputs['Value'],ab.inputs[0]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.12;r.color_ramp.elements[0].color=(.02,.14,.19,1);r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=(.30,.72,.74,1);l.new(ab.outputs[0],r.inputs[0]);l.new(r.outputs[0],e.inputs[0]);e.inputs[1].default_value=.85;l.new(e.outputs[0],out.inputs[0]);me.materials.append(murk(m,26,caust=False));o.visible_shadow=False;o.visible_diffuse=False;return q
def hull(m,rv,rust=None):                         # ship side at x=0, seen from outside, bilge turning under
    prof=[(0,4.5),(0,-5.6)]+[(2.4-2.4*math.cos(a),-5.6-2.4*math.sin(a)) for a in [math.pi/2*i/10 for i in range(1,11)]]+[(22,-8.15)];ys=[-45+i*1. for i in range(91)];n=len(prof)
    V=[(x,y,z) for y in ys for x,z in prof];mesh('hull',V,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(len(ys)-1) for j in range(n-1)],m,None,(0,0,0),0,False)
    for k,z in enumerate((1.5,-.35,-2.2,-4.05,-5.6)):box('lap',(-.012,0,z),(.03,90,.16),m,None,.006)
    for k in range(-9,10):
        for zi in range(4):y=k*3.2+(1.6 if zi%2 else 0);box('but',(-.01,y,-.35-1.85*zi+.92),(.025,.14,1.75),m,None,.005)
    me=bpy.data.meshes.new('rv');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=10,v_segments=6,radius=.026);bm.to_mesh(me);bm.free();me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    C=bpy.context.scene.collection
    for z in(1.5,-.35,-2.2,-4.05,-5.6):
        for dz in(-.045,.045):
            for i in range(-75,76):o=bpy.data.objects.new('r',me);C.objects.link(o);o.location=(-.027,i*.13,z+dz)
    for k in range(-3,4):
        for zi in range(4):
            y=k*3.2+(1.6 if zi%2 else 0)
            for j in range(-6,7):
                for dy in(-.04,.04):o=bpy.data.objects.new('r',me);C.objects.link(o);o.location=(-.022,y+dy,-.35-1.85*zi+.92+j*.13)
def scene(wall='hull',**k):
    s=reset(sun_el=62,sun_az=250,sky=.02,exp=.12,**k);random.seed(3);su=bpy.data.objects['sun'];su.data.energy=3.4;su.data.color=(.55,.95,1.);su.data.angle=.25
    w=s.world.node_tree;[w.links.remove(x) for x in list(w.links) if x.to_node.type=='BACKGROUND'];bg=[n for n in w.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.02,.16,.21,1);bg.inputs[1].default_value=.9
    mb=murk(mat('steel',(.20,.215,.21),.34,.85,.3,2.2,.05,(.085,.095,.09)));mh=murk(mat('head',(.36,.235,.085),.36,.7,.3,2.6,.05,(.17,.105,.04)));mk=murk(mat('dk',(.04,.042,.042),.5,.6,.2,4,0));br=murk(mat('brs',(.45,.30,.11),.28,.9,.2,4,0))
    P,pr=torpedo(mb,mh,mk,br);fm=foam();trail(P,fm);q=surface()
    if wall=='hull':hull(murk(mat('hl',(.21,.048,.030),.82,.1,.45,.55,.30,(.055,.032,.028))),None)
    me=bpy.data.meshes.new('dome');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=32,radius=70);bm.to_mesh(me);bm.free();o=bpy.data.objects.new('dome',me);s.collection.objects.link(o);me.materials.append(murk(mat('dm',(0,0,0),1,0,0,1,0),12,caust=False,z0=-52));o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
    f=bpy.data.lights.new('fill','AREA');f.energy=260;f.size=5;f.color=(.6,.95,1.);o=bpy.data.objects.new('fill',f);s.collection.objects.link(o);return dict(P=P,pr=pr,foam=fm,sea=q,fill=o,mats=[mb,mh,mk,br])
def aim(o,loc,to):o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def hitpose(D,t,T0=1.9,v=6.2,z=-3.1):                 # t seconds of slowed film time; nose meets the plate at T0
    P=D['P']
    if t<T0:x=-(T0-t)*v-.03;P.location=(x,0,z);P.rotation_euler=(.06*math.sin(t*1.3),0,0)
    else:
        u=t-T0;back=.62*(1-math.exp(-u*3.2));P.location=(-.03-back,.10*u,z-.16*u*u);P.rotation_euler=(.06*math.sin(t*1.3)+.25*u,math.radians(3.2*u+2.6*u*u),math.radians(2.5*(1-math.exp(-u*3))+1.5*u))
    for i,h in enumerate(D['pr']):h.rotation_euler=((1 if i else -1)*(t*9 if t<T0 else T0*9+(t-T0)*3),0,0)
    D['foam'].node_tree.nodes['flow'].inputs['Location'].default_value=(t*3.6,0,0);D['sea'].time=1+t*.8
    for m in bpy.data.materials:
        if m.use_nodes and 'ca' in m.node_tree.nodes:m.node_tree.nodes['ca'].inputs['Location'].default_value=(t*.16,t*.1,t*.12)
    return P
def camA(D,t,T0=1.9):
    x=D['P'].location.x if t<T0 else -.03;u=min(1,t/T0);e=u*u*(3-2*u);w=max(0,t-T0)
    L=Vector((x-5.6+2.9*e-.10*w,-4.3-.5*e+.22*w,-3.55-.25*e));to=Vector((x-2.3+1.45*e-.10*w,0,-2.95+.0*e));cam(L,to,25+2*e);aim(D['fill'],(x-2.6,-4.2,-5.4),(x-1.6,0,-3.1))
def rock(m):                                      # underwater lava cliff at x=0
    from mathutils import noise as nz
    V=[];ny,nn=170,110
    for i in range(ny+1):
        for j in range(nn+1):
            y=-20+40*i/ny;z=4-20*j/nn;q=Vector((y*.22,z*.22,1.7));h=0;a=1.;f=1.
            for o in range(6):h+=a*(1-abs(nz.noise(q*f))*2);a*=.52;f*=2.05
            V.append((.55-1.15*(h-.9)*(min(1,(abs(y)+abs(z+3.1))/2.2)**1.)-.10*(h-.9)+.10*(-z)*.35-.10*3.1*.35,y,z))
    mesh('rock',V,[(i*(nn+1)+j,i*(nn+1)+j+1,(i+1)*(nn+1)+j+1,(i+1)*(nn+1)+j) for i in range(ny) for j in range(nn)],m,None,(0,0,0),0,True)
def blast():                                     # fire ball and bubbles at the nose
    out=[]
    for k,(c0,c1,st) in enumerate((((.9,.10,.01),(1,.42,.08),26.),((.35,.75,.8),(.9,1,1),1.1))):
        m=bpy.data.materials.new('bl%d'%k);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(.05,.02,.01,1) if k==0 else (.42,.62,.66,1)
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2;t.inputs['Detail'].default_value=10;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],t.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.38;r.color_ramp.elements[0].color=(*[q*.25 for q in c0],1);r.color_ramp.elements[1].position=.66;r.color_ramp.elements[1].color=(*c1,1);l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=st*(.35 if k==0 else .12)
        a=n.new('ShaderNodeValToRGB');a.color_ramp.elements[0].position=.46 if k else .30;a.color_ramp.elements[1].position=.72 if k else .42;l.new(t.outputs[0],a.inputs[0]);l.new(a.outputs[0],b.inputs['Alpha'])
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1);o=bpy.context.object;o.data.materials.append(m);tx=bpy.data.textures.new('t%d'%k,'CLOUDS');tx.noise_scale=.55;tx.noise_depth=4;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=.75;[setattr(p,'use_smooth',True) for p in o.data.polygons];o.visible_shadow=False;o.scale=(.001,)*3;out.append(o)
    L=bpy.data.lights.new('bl','POINT');L.color=(1,.5,.2);L.shadow_soft_size=.6;q=bpy.data.objects.new('bl',L);bpy.context.scene.collection.objects.link(q);q.location=(-.5,-.6,-3.1);out.append(q);return out
def boom(B,u):                                   # u seconds after the hit
    if u<=0:return
    a=2.6*(1-math.exp(-u*3.6));B[0].location=(-.25-a*.3,-.1,-3.1+.5*u);B[0].scale=(a*.72,a*.85,a*.85);b=3.7*(1-math.exp(-u*3.0));B[1].location=(-.3-b*.3,0,-3.0+.8*u);B[1].scale=(b*.75,b,b);B[1].rotation_euler=(u*.4,u*.2,0);B[2].data.energy=9000*math.exp(-u*3.2);B[0].rotation_euler=(u*.5,0,u*.3)
    bpy.data.materials['bl0'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3.6*math.exp(-u*1.5)+.3
if __name__=='__main__':
    import time
    D=scene(W=540,H=960,samples=16)
    for i,t in enumerate([float(x) for x in sys.argv[1:]]):
        q=time.time();hitpose(D,t);camA(D,t);shot(f'/home/claude/war/b3d/uw_t{i}.png');print('sec',time.time()-q)
