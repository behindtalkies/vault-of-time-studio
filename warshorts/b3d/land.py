from kit3d import *
from mathutils import noise as nz
import numpy as np
def lcvp(P,m,dk,wake):
    prism('h',[(-5.4,1.5),(-5.5,.1),(-4.6,-.5),(3.6,-.5),(4.9,.5),(5.2,1.9),(4.0,1.75)],-1.6,1.6,m,P,.05)
    box('in',(-.5,0,1.15),(8.2,2.5,.5),dk,P,0)                           # dark open hold
    for s in(-1,1):box('gun',(-.4,s*1.5,1.85),(9.4,.14,.5),m,P,.03)
    o=box('ramp',(5.15,0,1.55),(.16,2.75,2.3),m,P,.03,(0,math.radians(14),0))
    for i in range(5):box('rib',(5.27,-1.1+i*.55,1.6),(.06,.06,2.1),dk,P,.01,(0,math.radians(14),0))
    box('eng',(-4.1,0,1.9),(1.7,1.6,.7),m,P,.08);cyl('mast',(-5.0,.9,1.8),(-5.0,.9,3.6),.03,m,P)
    for s in(-1,1):cyl('ring',(-5.0,s*1.05,1.9),(-5.0,s*1.05,2.05),.42,m,P)
def squad(P,hm,jk,wd):
    random.seed(int(P.location.x*7+P.location.y)+99)
    for i in range(9):
        for y in(-.95,-.32,.32,.95):
            x=-3.0+i*.86+random.uniform(-.1,.1);z=2.22+random.uniform(-.10,.10);yy=y+random.uniform(-.07,.07)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=10,radius=.185,location=(0,0,0));o=bpy.context.object;o.scale=(1.12,1,.82);o.location=(x,yy,z);o.parent=P;o.data.materials.append(hm)
            for p in o.data.polygons:p.use_smooth=True
            cyl('rim',(x,yy,z-.055),(x,yy,z-.03),.215,hm,P,18)
            box('sh',(x-.03,yy,z-.42),(.34,.52,.46),jk,P,.12);box('pk',(x-.26,yy,z-.36),(.2,.36,.42),jk,P,.07)
            if random.random()<.45:cyl('rf',(x+.1,yy+.2,z-.3),(x+.02+random.uniform(-.1,.1),yy+.2,z+.55),.022,wd,P,8)
def warship(P,m,dk,L=190):
    k=1.;P.scale=(L/190,)*3;H=[(-95,0),(-90,11),(-40,15),(30,15),(70,9),(97,0)];V=[];n=len(H)
    pts=[(x,y) for x,y in H]+[(x,-y) for x,y in H[1:-1][::-1]];N=len(pts)
    V=[(x*k*(.97),y*k*.97,-3) for x,y in pts]+[(x*k,y*k,(9.5+max(0,x-20)*.045)*k) for x,y in pts];mesh('hull',V,[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]+[tuple(range(N,2*N))],m,P)
    def tur(x,z,d):
        prism('t',[(x+d*9,z),(x+d*8,z+4),(x-d*6,z+5),(x-d*7,z)],-6,6,m,P,.4)
        for y in(-3.4,0,3.4):cyl('g',(x+d*8,y,z+2.6),(x+d*25,y,z+5.4),.75,dk,P,10,.55)
    tur(52,7,1);tur(34,11,1);tur(-52,7,-1);box('br',(34,0,9),(14,14,8),m,P,.4)
    for c,s in(((8,0,13),(34,18,12)),((16,0,22),(14,12,10)),((18,0,31),(9,9,10)),((-16,0,13),(26,16,11)),((-22,0,23),(9,9,12))):box('s',c,s,m,P,.5)
    for x in(2,-12):cyl('f',(x,0,18),(x-2,0,35),3.6,dk,P,24,3.3)
    for x,h in((17,58),(-22,48)):
        cyl('m',(x,0,30),(x,0,h),.9,m,P,10,.4);cyl('y',(x,-9,h-10),(x,9,h-10),.35,m,P,8)
    for x in range(-30,30,10):
        for s in(-1,1):box('aa',(x,s*12,10),(5,5,4),m,P,.4)
def scene(**k):
    s=reset(sun_el=15,sun_az=212,sky=.24,exp=.1,**k);random.seed(4)
    og=mat('grey',(.115,.13,.135),.55,.25,.3,.9,.08,(.06,.065,.06));nv=mat('navy',(.17,.195,.22),.95,0,.15,.05,0);dk=mat('dk',(.03,.032,.034),.8,0,.2,2,0)
    V=[];me=bpy.data.meshes.new('o');me.from_pydata([(0,0,0)],[],[]);sea=bpy.data.objects.new('sea',me);s.collection.objects.link(sea);o=sea.modifiers.new('o','OCEAN');o.geometry_mode='GENERATE';o.resolution=15;o.viewport_resolution=15;o.spatial_size=90;o.size=1.;o.repeat_x=7;o.repeat_y=7;o.wave_scale=1.15;o.choppiness=1.05;o.wind_velocity=10;o.wave_alignment=.3;o.random_seed=3;o.use_foam=True;o.foam_coverage=.06;o.foam_layer_name='foam';sea.location=(-290,-290,0)
    w=bpy.data.materials.new('water');w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(.018,.048,.052,1);b.inputs['Roughness'].default_value=.09;b.inputs['IOR'].default_value=1.33
    t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.6;t.inputs['Detail'].default_value=10;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],t.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=.12;l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    at=n.new('ShaderNodeVertexColor');at.layer_name='foam';t2=n.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=1.1;t2.inputs['Detail'].default_value=14;l.new(tc.outputs['Object'],t2.inputs['Vector']);mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';l.new(at.outputs[0],mu.inputs[0]);l.new(t2.outputs[0],mu.inputs[1]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.16;r.color_ramp.elements[1].position=.42;l.new(mu.outputs[0],r.inputs[0]);mx=n.new('ShaderNodeMixRGB');mx.inputs[1].default_value=(.018,.048,.052,1);mx.inputs[2].default_value=(.75,.8,.8,1);l.new(r.outputs[0],mx.inputs[0]);l.new(mx.outputs[0],b.inputs['Base Color']);rr=n.new('ShaderNodeMath');rr.operation='MULTIPLY_ADD';rr.inputs[1].default_value=.7;rr.inputs[2].default_value=.09;l.new(r.outputs[0],rr.inputs[0]);l.new(rr.outputs[0],b.inputs['Roughness']);me.materials.append(w)
    boats=[];hm_=mat('helm',(.075,.085,.04),.55,.1,.3,6,.1);jk_=mat('jkt',(.13,.125,.07),.95,0,.35,5,.2);wd_=mat('wood',(.10,.06,.03),.7,0,.3,4,0)
    for x,y in((0,0),(-7,17),(-17,-15),(-30,6),(-44,26),(-50,-22),(-70,2),(-92,-30),(-98,26)):
        P=empty((x,y,0));lcvp(P,og,dk,None);(squad(P,hm_,jk_,wd_) if x>-60 else None);boats.append((P,x,y,random.random()))
    fm=bpy.data.materials.new('wake');fm.use_nodes=True;n=fm.node_tree.nodes;l=fm.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(.78,.83,.84,1);b.inputs['Roughness'].default_value=.8;uv=n.new('ShaderNodeUVMap');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.4;t.inputs['Detail'].default_value=15;t.inputs['Roughness'].default_value=.72;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.name='flow';l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector']);at=n.new('ShaderNodeAttribute');at.attribute_name='a';su=n.new('ShaderNodeMath');su.operation='ADD';l.new(t.outputs[0],su.inputs[0]);l.new(at.outputs['Fac'],su.inputs[1]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.78;r.color_ramp.elements[1].position=1.;l.new(su.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Alpha'])
    for P,x,y,q in boats:
        V=[];F=[];A=[];nx,ny=110,40
        for i in range(nx+1):
            u=i/nx;px=5.6-u*38;hw=1.75+4.8*u**.85 if u>.02 else 1.3
            for j in range(ny+1):
                v=j/ny*2-1;rise=(.30*math.exp(-((px-4.4)/1.6)**2)+.10)*max(0,1-abs(abs(v)-.80)*3.6)*(1 if px<4.6 else .25);V.append((px,v*hw,.10+rise*random.uniform(.82,1.18)));A.append((1-u)**.7*(.72*max(0,1-abs(abs(v)-.84)*3.2)+(.62 if abs(v)<.34 and px<-5 else .04))-.03)
        me=bpy.data.meshes.new('wk');me.from_pydata(V,[],[(i*(ny+1)+j,i*(ny+1)+j+1,(i+1)*(ny+1)+j+1,(i+1)*(ny+1)+j) for i in range(nx) for j in range(ny)]);[setattr(p_,'use_smooth',True) for p_ in me.polygons];a=me.attributes.new('a','FLOAT','POINT');a.data.foreach_set('value',A);o=bpy.data.objects.new('wk',me);s.collection.objects.link(o);o.parent=P;me.materials.append(fm)
    for x,y,a,L in((-330,-105,96,190),(-470,70,84,175),(-620,-10,92,190),(-250,170,80,118),(-560,-230,98,170)):
        P=empty((x,y,0));P.rotation_euler=(0,0,math.radians(a));warship(P,nv,dk,L)
    fog(2600,.0008,(.78,.84,.92),160);s['n']=len(boats);return sea,boats,mp
if __name__=='__main__':
    import time;sea,boats,mp=scene(W=540,H=960,samples=16);sea.modifiers['o'].time=3.
    for P,x,y,q in boats:P.rotation_euler=(.03*math.sin(q*9),-.05,0);P.location.z=-.25
    cam((16.5,-8.5,4.2),(-9,2.6,2.9),30);t=time.time();shot('/home/claude/war/b3d/land_test.png');print('sec',time.time()-t)
