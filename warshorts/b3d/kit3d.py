import bpy,math,random,sys
from mathutils import Vector
def reset(W=720,H=1280,samples=24,sun_el=18,sun_az=130,sky=.35,exp=0.):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=samples;c.use_denoising=True;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.max_bounces=5;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.resolution_x=W;s.render.resolution_y=H;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exp;s.render.use_persistent_data=True
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=n.get('Background') or n.new('ShaderNodeBackground');t=n.new('ShaderNodeTexSky')
    for ty in('MULTIPLE_SCATTERING','NISHITA'):
        try:t.sky_type=ty;break
        except Exception:pass
    t.sun_elevation=math.radians(sun_el);t.sun_rotation=math.radians(sun_az);t.sun_disc=False
    for k in('dust_density','aerosol_density'):
        if hasattr(t,k):setattr(t,k,2.5)
    l.new(t.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=sky
    d=bpy.data.lights.new('sun','SUN');d.energy=3.6;d.angle=.02;d.color=(1,.86,.68);o=bpy.data.objects.new('sun',d);s.collection.objects.link(o);a=math.radians(sun_az);e=math.radians(sun_el)
    v=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)));o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return s
def mat(name,col,rough=.7,metal=0.,noise=.25,scale=4.,bump=.15,col2=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n.get('Principled BSDF');b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=9;l.new(tc.outputs['Object'],t.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.68
    c2=col2 or tuple(x*(1-noise*1.6) for x in col);r.color_ramp.elements[0].color=(*c2,1);r.color_ramp.elements[1].color=(*col,1);l.new(t.outputs['Fac'] if 'Fac' in t.outputs else t.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
    if bump:
        t2=n.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=scale*9;t2.inputs['Detail'].default_value=6;l.new(tc.outputs['Object'],t2.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.05;l.new(t2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def mesh(name,V,F,m,parent=None,loc=(0,0,0),bev=0.,smooth=False):
    me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);o.location=loc;me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    if parent:o.parent=parent
    return o
def box(name,c,s,m,parent=None,bev=.02,rot=(0,0,0)):
    x,y,z=[q/2 for q in s];o=mesh(name,[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,parent,c,bev);o.rotation_euler=rot;return o
def cyl(name,a,b,r,m,parent=None,n=28,r2=None,bev=0.):
    a=Vector(a);b=Vector(b);d=b-a;L=d.length;r2=r if r2 is None else r2;V=[];F=[]
    for z,q in((0,r),(L,r2)):V+=[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z) for i in range(n)]
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))];o=mesh(name,V,F,m,parent,a,bev);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    for p in o.data.polygons[:n]:p.use_smooth=True
    return o
def prism(name,prof,y0,y1,m,parent=None,bev=.03):       # side profile (x,z) pushed from y0 to y1
    n=len(prof);V=[(x,y0,z) for x,z in prof]+[(x,y1,z) for x,z in prof];F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)];o=mesh(name,V,F,m,parent,(0,0,0),bev)
    import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
def empty(loc=(0,0,0)):
    o=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(o);o.location=loc;return o
def cam(loc,to,lens=35,dof=None,f=2.8):
    s=bpy.context.scene;o=s.camera
    if not o:d=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',d);s.collection.objects.link(o);s.camera=o
    o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.data.lens=lens;o.data.clip_end=20000
    if dof:o.data.dof.use_dof=True;o.data.dof.focus_distance=dof;o.data.dof.aperture_fstop=f
    return o
def fog(size,dens,col=(.8,.85,.9),z=40):
    m=bpy.data.materials.new('fog');m.use_nodes=True;n=m.node_tree.nodes;n.clear();o=n.new('ShaderNodeOutputMaterial');v=n.new('ShaderNodeVolumePrincipled');v.inputs['Density'].default_value=dens;v.inputs['Color'].default_value=(*col,1);m.node_tree.links.new(v.outputs[0],o.inputs['Volume']);return box('fog',(0,0,z/2-1),(size,size,z),m,None,0)
def shot(p):
    s=bpy.context.scene;s.render.image_settings.file_format='PNG';s.render.filepath=p;bpy.ops.render.render(write_still=True)
