"""3D film kit for Dimeline Shorts (Blender as a Python module). Metres, Z up."""
import bpy,math,random,os,sys
from mathutils import Vector,noise as nz
import bmesh
def reset(W=1080,H=1920,samples=96,sun_el=12,sun_az=60,sky=.25,exp=0.,energy=4.,suncol=(1,.82,.62),skycol=(.35,.5,.8)):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES'
    if os.environ.get('GPU'):
        p=bpy.context.preferences.addons['cycles'].preferences
        p.compute_device_type='OPTIX';p.get_devices();[setattr(d,'use',d.type!='CPU') for d in p.devices];s.cycles.device='GPU'
    s.cycles.samples=samples;s.cycles.use_denoising=True
    try:s.cycles.denoiser='OPTIX' if os.environ.get('GPU') else 'OPENIMAGEDENOISE'
    except Exception:pass
    s.cycles.max_bounces=6;s.cycles.caustics_reflective=s.cycles.caustics_refractive=False;s.cycles.use_adaptive_sampling=True
    s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=W,H,100
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception:pass
    s.view_settings.exposure=exp
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=n['Background'];bg.inputs['Strength'].default_value=sky
    tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],sp.inputs[0]);l.new(sp.outputs['Z'],r.inputs[0]);l.new(r.outputs[0],bg.inputs[0])
    e=r.color_ramp.elements;e[0].position=.0;e[0].color=(*[min(1,a*.55+b*.45) for a,b in zip(suncol,skycol)],1);e[1].position=.5;e[1].color=(*skycol,1)
    if energy>0:
        d=bpy.data.lights.new('sun','SUN');d.energy=energy;d.color=suncol;d.angle=.012;o=bpy.data.objects.new('sun',d);s.collection.objects.link(o)
        a,b=math.radians(sun_el),math.radians(sun_az);v=Vector((math.cos(a)*math.sin(b),math.cos(a)*math.cos(b),math.sin(a)));o.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
    return s
def mat(name,col,rough=.6,metal=0.,wear=.3,scale=3.,bump=.15,col2=None,emit=0.,sheen=0.,sss=0.,stretch=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=12;t.inputs['Roughness'].default_value=.62;src=tc.outputs['Object']
    if stretch:mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;l.new(src,mp.inputs[0]);src=mp.outputs[0]
    l.new(src,t.inputs['Vector']);r=n.new('ShaderNodeValToRGB');c2=col2 or tuple(v*(1-wear) for v in col);r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.66;r.color_ramp.elements[0].color=(*c2,1);r.color_ramp.elements[1].color=(*col,1);l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
    if bump:bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;t2=n.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=scale*6;t2.inputs['Detail'].default_value=8;l.new(src,t2.inputs['Vector']);l.new(t2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    if emit:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=emit
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.02,.008,.004)
    return m
def link(o):bpy.context.scene.collection.objects.link(o);return o
def mesh(name,V,F,m,parent=None,loc=(0,0,0),bev=0,smooth=False,sub=0):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in V],[],F);me.update();o=link(bpy.data.objects.new(name,me));o.location=loc
    if m:me.materials.append(m)
    if parent:o.parent=parent
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    return o
def box(name,c,s,m,parent=None,bev=.02,rot=None):
    x,y,z=[v/2 for v in s];V=[(a*x,b*y,d*z) for d in(-1,1) for b in(-1,1) for a in(-1,1)];o=mesh(name,V,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,parent,c,bev)
    if rot:o.rotation_euler=rot
    return o
def cyl(name,a,b,r,m,parent=None,n=32,r2=None,bev=0):
    a=Vector(a);b=Vector(b);d=b-a;L=d.length;r2=r if r2 is None else r2;V=[]
    for z,q in((0,r),(L,r2)):V+=[(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z) for i in range(n)]
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))];o=mesh(name,V,F,m,parent,a,bev);o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    for p in o.data.polygons[:n]:p.use_smooth=True
    return o
def ball(c,r,m,parent=None,sc=(1,1,1),seg=32):
    me=bpy.data.meshes.new('b');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg*2//3,radius=r);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    o=link(bpy.data.objects.new('b',me));o.location=c;o.scale=sc;me.materials.append(m)
    if parent:o.parent=parent
    return o
def lathe(name,prof,m,parent=None,n=64,loc=(0,0,0),sub=0):   # prof = [(radius,z)...]
    V=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)];F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)];return mesh(name,V,F,m,parent,loc,0,True,sub)
def tube(P,r,m,parent=None,res=8):                          # a rope, string or ink line through points
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;cu.resolution_u=res;s=cu.splines.new('NURBS' if len(P)>3 else 'POLY');s.points.add(len(P)-1)
    for q,p in zip(s.points,P):q.co=(*p,1)
    s.use_endpoint_u=True;s.order_u=min(4,len(P));o=link(bpy.data.objects.new('t',cu));cu.materials.append(m)
    if parent:o.parent=parent
    return o
def empty(loc=(0,0,0)):o=link(bpy.data.objects.new('e',None));o.location=loc;return o
def area(loc,to,e,size,col):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=size;d.color=col;o=link(bpy.data.objects.new('a',d));o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def point(loc,e,col,r=.05):
    d=bpy.data.lights.new('p','POINT');d.energy=e;d.color=col;d.shadow_soft_size=r;o=link(bpy.data.objects.new('p',d));o.location=loc;return o
def cam(loc,to,lens=35,dof=None,f=2.8,roll=0):
    s=bpy.context.scene;o=s.camera
    if not o:d=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',d));s.camera=o
    q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y')
    o.location=loc;o.rotation_euler=q.to_euler();o.data.lens=lens;o.data.sensor_fit='VERTICAL';o.data.sensor_height=36;o.data.clip_end=20000;o.data.clip_start=.01
    if dof:o.data.dof.use_dof=True;o.data.dof.focus_distance=dof;o.data.dof.aperture_fstop=f
    return o
def fog(size,dens,col=(.8,.85,.9),z=40):
    m=bpy.data.materials.new('fog');m.use_nodes=True;n=m.node_tree.nodes;n.clear();o=n.new('ShaderNodeOutputMaterial');v=n.new('ShaderNodeVolumePrincipled');v.inputs['Density'].default_value=dens;v.inputs['Color'].default_value=(*col,1);m.node_tree.links.new(v.outputs[0],o.inputs['Volume']);return box('fog',(0,0,z/2-1),(size,size,z),m,None,0)
def grid(f,x0,x1,y0,y1,nx,ny,m,name='g'):
    V=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for j in range(ny+1) for i in range(nx+1)];return mesh(name,[(x,y,f(x,y)) for x,y in V],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m,None,(0,0,0),0,True)
def fist(P,sk,r=.0105,z=0.,d=1):                           # a hand closed round an upright stick at the origin; arm comes from below left, d=-1 from the right
    c=[((-.055*d,-.020,z-.035),(-.030*d,-.008,z+.005),.034,.030),((-.030*d,-.006,z-.022),(-.026*d,-.004,z+.026),.026,.024)]
    for i,zz in enumerate((.030,.010,-.010,-.029)):
        R_=r+.0105-i*.0005;q=.0112-.0006*i;pts=[(R_*1.25*math.cos(a)*-d,R_*1.18*math.sin(a),z+zz-.002*j) for j,a in enumerate([math.radians(v) for v in(-35,-80,-125,-170,-215,-245)])]
        pts=[(-.030*d,-.016,z+zz)]+pts
        for a,b in zip(pts,pts[1:]):c.append((a,b,q,q*.96))
    c+=[((-.040*d,-.022,z+.018),(-.018*d,-.030,z+.044),.0150,.0125),((-.018*d,-.030,z+.044),(.006*d,-.026,z+.047),.0122,.0100)]
    return clay('fist',c,sk,P,.0026,5)
def shot(p,q=95):
    s=bpy.context.scene;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=q;s.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
def clay(name,parts,m,parent=None,vox=.012,smooth=6):       # melt simple balls and tapered limbs into one soft body (hands, arms, heads, animals)
    bm=bmesh.new();me=bpy.data.meshes.new(name)
    for a,b,r,r2 in parts:
        a=Vector(a);b=Vector(b);n=max(2,int((b-a).length/(min(r,r2)*.35))+1)
        for i in range(n):
            u=i/(n-1);t=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r+(r2-r)*u)
            bmesh.ops.translate(bm,verts=t['verts'],vec=a.lerp(b,u))
    bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new(name,me));me.materials.append(m)
    q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=vox;q.use_smooth_shade=True;q=o.modifiers.new('s','SMOOTH');q.iterations=smooth;q.factor=.5
    if parent:o.parent=parent
    return o
