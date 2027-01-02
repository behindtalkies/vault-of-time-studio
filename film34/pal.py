import bpy,math,random,mathutils,sys,os,time
from mathutils import Vector as V
W=30.;TOP=7.6;MID=3.3               # half width, terrace height, upper floor level; water = 0
D=bpy.data
def reset(rx=720,ry=1280,spp=40,exp=0.):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=4;c.transparent_max_bounces=10;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    s.render.resolution_x=rx;s.render.resolution_y=ry;s.render.use_persistent_data=True;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exp;s.render.use_motion_blur=False;return s
FOG=dict(k=0.,col=(.02,.16,.20),sec=0)   # k = underwater fog per metre
def nt(m):m.use_nodes=True;return m.node_tree
def mat(name,base,rough=.85,bump=.3,scale=3.,var=.25,base2=None,emit=0,stain=0,caust=0,metal=0,spec=.3):
    m=D.materials.new(name);t=nt(m);N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');b=N.new('ShaderNodeBsdfPrincipled');b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Specular IOR Level'].default_value=spec
    g=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=6;n.inputs['Roughness'].default_value=.62;L.new(g.outputs['Position'],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');b2=base2 or tuple(v*(1-var) for v in base);r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=(*b2,1);r.color_ramp.elements[1].color=(*base,1);L.new(n.outputs['Fac'],r.inputs['Fac']);col=r.outputs['Color']
    sx=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sx.inputs[0])
    def mixc(f,a,bcol,mode='MIX'):
        q=N.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type=mode
        if isinstance(f,float):q.inputs[0].default_value=f
        else:L.new(f,q.inputs[0])
        L.new(a,q.inputs[6])
        if isinstance(bcol,tuple):q.inputs[7].default_value=(*bcol,1)
        else:L.new(bcol,q.inputs[7])
        return q.outputs[2]
    def rng(src,a,b_,c_=0.,d=1.):q=N.new('ShaderNodeMapRange');q.interpolation_type='SMOOTHSTEP';L.new(src,q.inputs[0]);q.inputs[1].default_value=a;q.inputs[2].default_value=b_;q.inputs[3].default_value=c_;q.inputs[4].default_value=d;return q.outputs[0]
    def mth(op,a,b_=None):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b_)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:L.new(v,q.inputs[i])
        return q.outputs[0]
    if stain:                                    # dark wet band and green algae near and below the water
        n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=.9;n2.inputs['Detail'].default_value=5;L.new(g.outputs['Position'],n2.inputs['Vector']);zz=mth('SUBTRACT',sx.outputs[2],mth('MULTIPLY',n2.outputs['Fac'],1.8));col=mixc(rng(zz,.5,-.9),col,(.085,.075,.040));col=mixc(mth('MULTIPLY',rng(zz,-1.6,-4.),.65),col,(.03,.07,.035))
    if caust:
        v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.62;wn=N.new('ShaderNodeTexNoise');wn.inputs['Scale'].default_value=.55;wn.inputs['Detail'].default_value=3;L.new(g.outputs['Position'],wn.inputs['Vector']);ad=N.new('ShaderNodeVectorMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=(3.2,3.2,3.2);L.new(wn.outputs['Color'],ad.inputs[0]);L.new(g.outputs['Position'],ad.inputs[2]);L.new(ad.outputs[0],v.inputs['Vector']);ad.name='CAUST';ca=mth('MULTIPLY',mth('POWER',rng(v.outputs[0],.30,.0),2.6),rng(sx.outputs[2],.0,-.3));m['caust']=1
        col=mixc(mth('MULTIPLY',ca,caust),col,(1.,.95,.75),'ADD')
    L.new(col,b.inputs['Base Color'])
    if bump:bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.06;L.new(n.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    if emit:b.inputs['Emission Color'].default_value=(*base,1);b.inputs['Emission Strength'].default_value=emit
    out=b.outputs[0]
    if FOG['k']:
        cd=N.new('ShaderNodeCameraData');f=mth('SUBTRACT',1.,mth('EXPONENT',mth('MULTIPLY',cd.outputs['View Distance'],-FOG['k'])));em=N.new('ShaderNodeEmission');h=rng(sx.outputs[2],-18.,1.)
        fc=N.new('ShaderNodeMix');fc.data_type='RGBA';L.new(h,fc.inputs[0]);fc.inputs[6].default_value=(*[v*.28 for v in FOG['col']],1);fc.inputs[7].default_value=(*[v*1.9 for v in FOG['col']],1);L.new(fc.outputs[2],em.inputs[0]);mx=N.new('ShaderNodeMixShader');L.new(f,mx.inputs[0]);L.new(out,mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);out=mx.outputs[0]
    L.new(out,o.inputs[0]);return m
def emis(name,col,s):m=D.materials.new(name);t=nt(m);t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=s;t.links.new(e.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE';return m
def mesh(name,v,f,m,smooth=False):
    me=D.meshes.new(name);me.from_pydata(v,[],f);me.update();o=D.objects.new(name,me);bpy.context.collection.objects.link(o);o.data.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def box(name,a,b,m):
    (x0,y0,z0),(x1,y1,z1)=a,b;v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];return mesh(name,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
def arch(x,z,w,h,n=7):                            # Rajput cusped arch outline, base centre (x,z)
    p=[(x-w/2,z),(x-w/2,z+h*.62)];H=h*.38
    for i in range(1,n*2):
        a=math.pi*(1-i/(n*2));px=math.cos(a)*w/2;pz=math.sin(a)**.8*H;c=1-.06*abs(math.sin(i*math.pi/2*1.0));p.append((x+px*c,z+h*.62+pz*c*(1+.12*(1-abs(px)/(w/2)))))
    return p+[(x+w/2,z+h*.62),(x+w/2,z)]
def rect(x0,z0,x1,z1):return [(x0,z0),(x0,z1),(x1,z1),(x1,z0)]
def wall(name,outer,holes,th,m):                  # flat wall with real openings, drawn in x-z, thickness in y
    cu=D.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=th/2;cu.bevel_depth=.03
    for P in [outer]+holes:
        s=cu.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
        for q,(x,z) in zip(s.points,P):q.co=(x,z,0,1)
    o=D.objects.new(name,cu);bpy.context.collection.objects.link(o);cu.materials.append(m);o.rotation_euler=(math.pi/2,0,0);return o
def place(o,ang,dist,al=0,z=0):                   # put a wall on a side of the square: ang 0 = front (-y)
    R=mathutils.Matrix.Rotation(ang,4,'Z');o.matrix_world=R@mathutils.Matrix.Translation((al,-dist,z))@mathutils.Matrix.Rotation(math.pi/2,4,'X');return o
def lathe(name,prof,cx,cy,m,n=40,rib=0,sx=1,sy=1,rot=0):
    v=[];f=[]
    for r,z in prof:
        for i in range(n):a=2*math.pi*i/n+rot;q=r*(1+rib*abs(math.cos(a*8)));v.append((cx+q*math.cos(a)*sx,cy+q*math.sin(a)*sy,z))
    k=len(prof)
    for j in range(k-1):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    return mesh(name,v,f,m,True)
def dome(x,y,z,r,M,wh):
    lathe('dome',[(r*1.28,z),(r*1.30,z+.10),(r*1.02,z+.22),(r*1.04,z+.5),(r*1.06,z+.9),(r*.98,z+1.4),(r*.78,z+1.9),(r*.45,z+2.3),(r*.16,z+2.55),(r*.07,z+2.8),(r*.10,z+3.0),(.02,z+3.5)],x,y,wh,48,.035)
def octa(x,y,z0,z1,r,m,rot=math.pi/8):return lathe('oct',[(r,z0),(r,z1),(0.01,z1)],x,y,m,8,0,rot=rot)
def flat(o):
    for p in o.data.polygons:p.use_smooth=False
    return o
def chhatri(x,y,z,M):
    flat(octa(x,y,z,z+.25,2.35,M['stone']))
    for i in range(8):a=math.pi/8+i*math.pi/4;lathe('col',[(.16,z),(.2,z+.3),(.12,z+.5),(.12,z+1.7),(.22,z+2.0)],x+1.95*math.cos(a),y+1.95*math.sin(a),M['white'],10)
    flat(octa(x,y,z+2.0,z+2.3,2.2,M['white']));dome(x,y,z+2.3,2.1,M,M['white'])
def bangla(x,y,z,ang,M,L=9.,B=5.):                # pavilion with a curved Bengal roof
    R=mathutils.Matrix.Translation((x,y,z))@mathutils.Matrix.Rotation(ang,4,'Z');v=[];f=[];n,k=24,14
    for j in range(k+1):
        for i in range(n+1):
            u=i/n*2-1;w=j/k*2-1;h=2.5+2.5*(1-abs(w)**2.2)*(1-.55*abs(u)**2.5)+.0-.75*abs(u)**3*(1)-.35*abs(w)**3;v.append(tuple(R@V((u*L/2*1.16,w*B/2*1.28,h))))
    for j in range(k):
        for i in range(n):a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    o=mesh('bangla',v,f,M['white'],True);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.18
    for sgn in(-1,1):
        w_=wall('bw',rect(-L/2,0,L/2,2.7),[arch(q*L/5.2,.15,L/6.4,2.25) for q in(-2,-1,0,1,2)],.3,M['stone']);w_.matrix_world=R@mathutils.Matrix.Translation((0,sgn*B/2,0))@mathutils.Matrix.Rotation(math.pi/2,4,'X')
        w_=wall('bw',rect(-B/2,0,B/2,2.9),[arch(q*B/3.2,.15,B/4.4,2.25) for q in(-1,0,1)],.3,M['stone']);w_.matrix_world=R@mathutils.Matrix.Translation((sgn*L/2,0,0))@mathutils.Matrix.Rotation(math.pi/2,4,'Z')@mathutils.Matrix.Rotation(math.pi/2,4,'X')
def tree(x,y,z,r,h,M,seed=0,n=2600,sq=.72):
    rn=random.Random(seed);v=[];f=[];cl=[(rn.gauss(0,.48),rn.gauss(0,.48),rn.gauss(0,.34),.42+.25*rn.random()) for _ in range(11)]
    for i in range(n):
        c=rn.choice(cl);d=V((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized()*c[3]*(.80+.25*rn.random());p=V((x+(c[0]+d.x)*r,y+(c[1]+d.y)*r,z+h+(c[2]+d.z)*r*sq));a=V((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized()*.20*(r/2.4)**.5;b=a.cross(V((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1)))).normalized()*.15*(r/2.4)**.5;k=len(v);v+=[tuple(p-a),tuple(p-b),tuple(p+a),tuple(p+b)];f.append((k,k+1,k+2,k+3))
    mesh('leaf',v,f,M['leaf']);lathe('trunk',[(.28,z),(.2,z+h*.5),(.16,z+h)],x,y,M['bark'],8)
def mats(**k):
    return dict(stone=mat('stone',(.66,.42,.20),base2=(.47,.27,.12),scale=1.6,bump=.35,stain=1,caust=k.get('caust',0)),white=mat('white',(.80,.70,.50),base2=(.62,.50,.32),scale=2.2,bump=.15,rough=.7),leaf=mat('leaf',(.085,.16,.030),base2=(.028,.070,.014),scale=.9,bump=0,rough=.6),bark=mat('bark',(.10,.065,.04),scale=5),soil=mat('soil',(.20,.105,.050),base2=(.085,.042,.020),scale=1.3,bump=1.2),inner=mat('inner',(.72,.56,.36),base2=(.55,.40,.24),scale=2.,bump=.2),floor=mat('floor',(.62,.55,.45),base2=(.45,.39,.31),scale=1.2,bump=.1,rough=.5),lawn=mat('lawn',(.07,.13,.025),base2=(.035,.07,.014),scale=3.,bump=.9),jali=mat('jali',(.70,.62,.48),scale=6,bump=.1),mud=mat('mud',(.13,.095,.055),base2=(.060,.045,.028),scale=.5,bump=1.,caust=k.get('caust',0)),wood=mat('wood',(.16,.075,.030),base2=(.07,.03,.012),scale=3,bump=.5),glow=emis('glow',(1.,.55,.20),k.get('glow',6.)))
def facade(ang,M,low=-4.5,half=None,win=True):    # one side of the palace, drawn like the real one
    x0,x1=(-W,W) if half is None else half;inx=lambda x,w:x0+w*.6<x<x1-w*.6
    ar=[(0,2.0),(-2.5,2.0),(2.5,2.0)]+[(s*(7.2+i*2.9),1.9) for s in(-1,1) for i in range(3)]+[(s*(17.6),1.5) for s in(-1,1)]+[(s*(21.),1.3) for s in(-1,1)]
    H=[arch(x,-1.9,w,3.9) for x,w in ar if inx(x,w)];wi=[(s*(8.0+i*3.7),1.05) for s in(-1,1) for i in range(2)]+[(s*(19.+i*4.),.8) for s in(-1,1) for i in range(2)]
    if win:H+=[arch(x,MID+.75,w,1.75) for x,w in wi if inx(x,w)]+[rect(x-.62,MID+.6,x+.62,MID+2.35) for x in(-2.9,-1.45,0,1.45,2.9) if inx(x,1.2)]
    place(wall('fac',rect(x0,low,x1,TOP+.55),H,.7,M['stone']),ang,W-.35)
    R=mathutils.Matrix.Rotation(ang,4,'Z')
    def b(a,c,m):o=box('b',a,c,m);o.matrix_world=R@o.matrix_world;return o
    b((x0,-W-.16,MID-.25),(x1,-W+.02,MID+.0),M['stone']);b((x0,-W-.20,TOP+.35),(x1,-W+.02,TOP+.62),M['white'])
    if x0<-4 and x1>4:b((-4.3,-W-1.0,MID+2.55),(4.3,-W,MID+2.7),M['white']);b((-3.9,-W-.5,MID+.25),(3.9,-W,MID+.5),M['white'])
    for s in(-1,1):                               # slanting stair line on the wall
        if inx(s*13,8):o=b((-5.4,-W-.14,-.09),(5.4,-W,.09),M['white']);o.matrix_world=R@mathutils.Matrix.Translation((s*11.5,0,MID+2.0))@mathutils.Matrix.Rotation(s*.50,4,'Y')
def tower(x,y,M,low=-4.5):
    for k in range(8):
        a=math.pi/8+k*math.pi/4+math.pi/8;c=V((x,y,0))+V((math.cos(a),math.sin(a),0))*(3.0*math.cos(math.pi/8)-.12);s=3.0*math.sin(math.pi/8)
        o=wall('tw',rect(-s,low,s,TOP+.55),[arch(0,-1.9,1.25,3.7),arch(0,MID+.7,1.0,1.85)],.25,M['stone']);o.matrix_world=mathutils.Matrix.Translation(c)@mathutils.Matrix.Rotation(a+math.pi/2,4,'Z')@mathutils.Matrix.Rotation(math.pi/2,4,'X')
    flat(octa(x,y,TOP+.5,TOP+.75,3.25,M['white']));flat(octa(x,y,MID-.25,MID,3.15,M['stone']));flat(octa(x,y,MID-.1,MID+.05,2.7,M['inner']));chhatri(x,y,TOP+.75,M)
def water(M,size=900,hole=None,z=0,col=(.010,.055,.065),rough=.03,bump=.25,sc=.55):
    m=D.materials.new('water');t=nt(m);N=t.nodes;L=t.links;b=N['Principled BSDF'] if 'Principled BSDF' in N else N.new('ShaderNodeBsdfPrincipled');b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['IOR'].default_value=1.33;b.inputs['Specular IOR Level'].default_value=.5
    g=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.noise_dimensions='4D';n.name='WAVE';n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=5;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.45,1);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.12;L.new(n.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);o=[q for q in N if q.type=='OUTPUT_MATERIAL'][0];L.new(b.outputs[0],o.inputs[0]);M['water']=m;s=size
    return mesh('water',[(-s,-s,z),(s,-s,z),(s,s,z),(-s,s,z)],[(0,1,2,3)],m)
def sky(top=(.20,.38,.68),hor=(.95,.72,.50),s=1.,low=(.3,.3,.3)):
    w=D.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputWorld');b=N.new('ShaderNodeBackground');b.inputs[1].default_value=s;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(*low,1);e[1].position=.5;e[1].color=(*hor,1);q=e.new(.62);q.color=(*[mixf(a,b_,.55) for a,b_ in zip(hor,top)],1);q=e.new(.85);q.color=(*top,1)
    m=N.new('ShaderNodeMapRange');m.inputs[1].default_value=-1;L.new(tc.outputs['Generated'],sx.inputs[0]);L.new(sx.outputs[2],m.inputs[0]);L.new(m.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs[0]);L.new(b.outputs[0],o.inputs[0])
mixf=lambda a,b,u:a+(b-a)*u
def light(kind,loc,en,col=(1,1,1),size=1,tgt=None,ang=None,spot=1.2):
    l=D.lights.new(kind,kind);l.energy=en;l.color=col
    if kind=='SUN':l.angle=ang or .02
    elif kind=='AREA':l.size=size
    else:l.shadow_soft_size=size
    if kind=='SPOT':l.spot_size=spot;l.spot_blend=.6
    o=D.objects.new(kind,l);bpy.context.collection.objects.link(o);o.location=loc
    if tgt is not None:o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def cam(lens=28,dof=None,fst=2.8):
    c=D.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_end=3000;o=D.objects.new('c',c);bpy.context.collection.objects.link(o);bpy.context.scene.camera=o
    if dof:c.dof.use_dof=True;c.dof.focus_distance=dof;c.dof.aperture_fstop=fst
    return o
def look(o,p,t,roll=0):o.location=p;o.rotation_euler=((V(t)-V(p)).to_track_quat('-Z','Y')@mathutils.Quaternion((0,0,1),roll)).to_euler()
def hills(M,seed=3,dist=420,h=75,ang=(0,360),col=(.115,.125,.105)):
    rn=random.Random(seed);ph=[(rn.random()*6.28,rn.random()) for _ in range(9)];v=[];f=[];n,k=260,14;m=mat('hill',col,base2=tuple(c*.55 for c in col),scale=.035,bump=1.5,rough=1)
    for j in range(k+1):
        for i in range(n+1):
            a=math.radians(mixf(*ang,i/n));r=sum(math.sin(a*(2+q*2.3)+p)*(.55**q) for q,(p,_) in enumerate(ph));pr=(j/k);hh=h*max(.12,.55+.45*r)*math.sin(pr*math.pi*.5)**1.1*(1+.10*math.sin(a*60+pr*9+ph[1][0])*pr);d=dist+pr*120+9*math.sin(a*37+pr*5);v.append((d*math.cos(a),d*math.sin(a),hh-1))
    for j in range(k):
        for i in range(n):q=j*(n+1)+i;f.append((q,q+1,q+n+2,q+n+1))
    return mesh('hills',v,f,m,True)
def garden(M,half=None,seed=1,holes=()):
    y0=-W+1 if half is None else half;box('ter',(-W+.4,y0,TOP-.25),(W-.4,W-.4,TOP),M['floor']);rn=random.Random(seed)
    for sx in(-1,1):
        for sy in(-1,1):
            if half is not None and sy<0:continue
            box('bed',(min(sx*2.2,sx*19),min(sy*2.2,sy*19),TOP),(max(sx*2.2,sx*19),max(sy*2.2,sy*19),TOP+.22),M['lawn'])
            for k in range(6):
                x,y=sx*(4.5+rn.random()*13),sy*(4.5+rn.random()*13);big=k<2;tree(x,y,TOP,(3.2 if big else 1.2)*(0.85+.3*rn.random()),4.4 if big else 1.3,M,seed*50+k+int(sx*7+sy*13),3600 if big else 1200)
    if half is None:lathe('plat',[(3.4,TOP),(3.4,TOP+.7),(.01,TOP+.7)],0,0,M['white'],8)
KFPS=[30]
def setw(fr):
    for m in D.materials:
        if m.node_tree:
            for n in m.node_tree.nodes:
                if n.name.startswith('WAVE'):n.inputs['W'].default_value=fr*.02*(12/KFPS[0]*2.5)
                elif n.name.startswith('CAUST'):n.inputs[1].default_value=(3.2+.9*math.sin(fr*.9/KFPS[0]),3.2+.9*math.cos(fr*.7/KFPS[0]),3.2)
def run(shot,nf,step,anim,out,fps=15,only=None):  # anim(t) sets everything for second t of the shot
    s=bpy.context.scene;os.makedirs(out,exist_ok=True);T=time.time()
    for i in (only if only is not None else range(0,nf,step)):
        p=f'{out}/{i:04d}.jpg'
        if os.path.exists(p) and only is None:continue
        anim(i/fps);setw(i);s.render.filepath=p;bpy.ops.render.render(write_still=True)
    print('DONE',shot,round(time.time()-T,1),flush=True)
