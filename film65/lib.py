import bpy,math,random,json,os
from mathutils import Vector
D=os.path.dirname(os.path.abspath(__file__))+'/'
pi=math.pi
def sl(c):return tuple(((x/12.92) if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def H(h):return sl(tuple(int(h[i:i+2],16)/255 for i in(0,2,4)))
M={}
def mat(h,rough=.45,metal=0.,trans=0.,ior=1.45,emit=0.,coat=0.,sss=0.,bump=0.,scale=30.,var=.0,name=None):
    k=(h,rough,metal,trans,emit,coat,sss,bump,scale,var)
    if k in M:return M[k]
    m=bpy.data.materials.new('m%d'%len(M));m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n.get('Principled BSDF');c=(*H(h),1)
    I=b.inputs;I['Base Color'].default_value=c;I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['IOR'].default_value=ior
    I['Transmission Weight'].default_value=trans;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.12,.06,.04)
    if emit:I['Emission Color'].default_value=c;I['Emission Strength'].default_value=emit
    if bump or var:
        tc=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=6;l.new(tc.outputs['Object'],t.inputs['Vector'])
        if bump:bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],I['Normal'])
        if var:
            r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[1].position=.7;e[0].color=tuple(x*(1-var) for x in c[:3])+(1,);e[1].color=tuple(min(1,x*(1+var*.6)) for x in c[:3])+(1,);l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],I['Base Color'])
    M[k]=m;return m
def link(o,par=None):
    bpy.context.scene.collection.objects.link(o)
    if par:o.parent=par
    return o
def emp(par=None,loc=(0,0,0),rot=(0,0,0),s=1):
    o=link(bpy.data.objects.new('e',None),par);o.location=loc;o.rotation_euler=rot;o.scale=(s,)*3;return o
def mesh(V,F,m,par=None,loc=(0,0,0),rot=(0,0,0),bev=0.,smooth=False,sub=0,seg=3):
    me=bpy.data.meshes.new('x');me.from_pydata(V,[],F);me.update();me.materials.append(m)
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    o=link(bpy.data.objects.new('x',me),par);o.location=loc;o.rotation_euler=rot
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg;q.limit_method='ANGLE'
        for p in me.polygons:p.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    return o
def box(c,s,m,par=None,bev=.03,rot=(0,0,0)):
    x,y,z=[q/2 for q in s];return mesh([(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,par,c,rot,bev)
def lathe(P,m,par=None,loc=(0,0,0),rot=(0,0,0),n=56,flute=0.,nf=0,sharp=False):
    V=[];F=[]
    for r,z in P:
        for i in range(n):
            a=2*pi*i/n;q=r*(1+(flute*math.cos(nf*a) if nf else 0));V.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(len(P)-1):
        for i in range(n):k=(i+1)%n;F.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    if P[0][0]>1e-4:F.append(tuple(range(n))[::-1])
    if P[-1][0]>1e-4:F.append(tuple(range((len(P)-1)*n,len(P)*n)))
    o=mesh(V,F,m,par,loc,rot,0,True);
    if sharp:
        q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=math.radians(40)
    return o
def crv(P,n=8):                                             # smooth profile through points
    o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n):
            t=k/n;o.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3)))
    return o+[P[-1]]
def cyl(a,b,r,m,par=None,r2=None,n=32,bev=0.):
    a=Vector(a);d=Vector(b)-a;L=d.length;r2=r if r2 is None else r2;V=[]
    for z,q in((0,r),(L,r2)):V+=[(q*math.cos(2*pi*i/n),q*math.sin(2*pi*i/n),z) for i in range(n)]
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    o=mesh(V,F,m,par,a,d.to_track_quat('Z','Y').to_euler(),bev or min(r,r2,L)*.12+.0005);return o
def tube(P,r,m,par=None,cyc=False,res=6,loc=(0,0,0),rot=(0,0,0)):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res//2+1;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for q,p in zip(s.points,P):q.co=(*p,1)
    s.use_cyclic_u=cyc;s.use_smooth=True;c.materials.append(m);o=link(bpy.data.objects.new('c',c),par);o.location=loc;o.rotation_euler=rot;return o
def ring(R,r,m,par=None,loc=(0,0,0),rot=(0,0,0),n=48):return tube([(R*math.cos(2*pi*i/n),R*math.sin(2*pi*i/n),0) for i in range(n)],r,m,par,True,8,loc,rot)
def ball(r,m,par=None,loc=(0,0,0),s=(1,1,1),n=28,rot=(0,0,0)):
    o=lathe([(r*math.sin(pi*i/n) if 0<i<n else 0,-r*math.cos(pi*i/n)) for i in range(n+1)],m,par,loc,rot,n*2);o.scale=s;return o
def shape(P,h,m,par=None,loc=(0,0,0),rot=(0,0,0),bev=0.,holes=(),fill='BOTH'):   # flat outline made thick, h each way
    c=bpy.data.curves.new('c','CURVE');c.dimensions='2D';c.fill_mode=fill;c.extrude=h;c.bevel_depth=bev;c.bevel_resolution=3
    for Q in(P,*holes):
        s=c.splines.new('POLY');s.points.add(len(Q)-1)
        for q,p in zip(s.points,Q):q.co=(p[0],p[1],0,1)
        s.use_cyclic_u=True
    c.materials.append(m);o=link(bpy.data.objects.new('s',c),par);o.location=loc;o.rotation_euler=rot;return o
F_={}
def font(n='Inter-Black.otf'):
    if n not in F_:F_[n]=bpy.data.fonts.load(D+n)
    return F_[n]
def words(s,size,m,par=None,loc=(0,0,0),rot=(0,0,0),th=.03,fn='Inter-Black.otf',al='CENTER',bev=.006,track=.97):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.font=font(fn);c.align_x=al;c.align_y='BOTTOM';c.extrude=th;c.bevel_depth=bev;c.bevel_resolution=2;c.space_character=track;c.materials.append(m);o=link(bpy.data.objects.new('t',c),par);o.location=loc;o.rotation_euler=rot;return o
def joinp(e):return e
