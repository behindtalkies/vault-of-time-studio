from kit3d import *
import bmesh
# Firing block of the exploder, shown simply: a block rides UP two rails and drives its pin into a cap. Torpedo travels to +x.
def area(loc,to,e,size,col):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=size;d.color=col;o=bpy.data.objects.new('a',d);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def spring(x,y,z0,m,P,turns=7,R=.16,r=.022,h=1.):
    n=turns*28;k=10;V=[]
    for i in range(n+1):
        a=2*math.pi*i/28;c=Vector((x+R*math.cos(a),y+R*math.sin(a),z0+h*i/n));e1=Vector((math.cos(a),math.sin(a),0))
        for j in range(k):b=2*math.pi*j/k;V.append(c+e1*r*math.cos(b)+Vector((0,0,r*math.sin(b))))
    return mesh('spring',V,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)],m,P,(0,0,0),0,True)
def scene(**k):
    s=reset(sun_el=40,sun_az=200,sky=.03,exp=.25,**k);bpy.data.objects['sun'].data.energy=.0
    w=s.world.node_tree;[w.links.remove(x) for x in list(w.links) if x.to_node.type=='BACKGROUND'];bg=[n for n in w.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.02,.035,.05,1);bg.inputs[1].default_value=.35
    st=mat('steel',(.42,.43,.44),.24,1.,.12,7,.02);ds=mat('dark',(.10,.105,.11),.42,.9,.25,3,.05);br=mat('brass',(.72,.46,.15),.22,1.,.15,6,.02);cu=mat('cap',(.62,.24,.10),.28,1.,.15,6,.02);hs=mat('house',(.17,.20,.20),.5,.8,.3,1.6,.08,(.08,.095,.10));rd=mat('red',(.55,.03,.02),.35,.2,.1,4,0)
    R=empty()
    box('base',(0,0,-.16),(2.7,1.7,.32),hs,R,.05);box('back',(0,.98,1.25),(2.7,.16,3.2),hs,R,.04);box('top',(0,.10,2.78),(2.7,1.60,.34),hs,R,.05)
    for sx in(-1,1):
        cyl('rail',(sx*.78,0,0),(sx*.78,0,2.62),.095,st,R,48);cyl('col',(sx*.78,0,0),(sx*.78,0,.10),.19,ds,R,40,None,.01);cyl('col2',(sx*.78,0,2.52),(sx*.78,0,2.62),.19,ds,R,40,None,.01)
        for y in(-.55,.72):cyl('bolt',(sx*1.12,y,0),(sx*1.12,y,.07),.10,st,R,6,None,.008)
        cyl('bolt',(sx*1.1,-.55,2.95),(sx*1.1,-.55,3.02),.10,st,R,6,None,.008)
    cyl('hold',(0,0,2.34),(0,0,2.62),.30,ds,R,48,None,.015);cyl('cap',(0,0,2.22),(0,0,2.36),.185,cu,R,48,None,.012);cyl('capd',(0,0,2.205),(0,0,2.225),.10,br,R,40)
    B=empty();B.parent=R
    box('blk',(0,0,.0),(2.1,.52,.36),st,B,.045);box('stripe',(0,-.262,0),(1.0,.012,.07),rd,B,.002)
    for sx in(-1,1):cyl('bush',(sx*.78,0,-.24),(sx*.78,0,.24),.17,br,B,48,None,.012)
    cyl('pinb',(0,0,.16),(0,0,.44),.12,ds,B,40,None,.01);cyl('pin',(0,0,.42),(0,0,.82),.055,st,B,36,None,.004);cyl('tip',(0,0,.82),(0,0,.95),.055,st,B,36,.012)
    SP=[spring(sx*.36,0,0,ds,R,7,.15,.02,1.) for sx in(-1,1)]
    area((-2.6,-3.6,4.2),(0,0,1.2),330,1.3,(1,.86,.66));area((3.4,-1.5,1.8),(0,0,1.3),120,1.,(.35,.62,1.));area((0,-4.5,.2),(0,0,1.2),30,2.5,(.8,.9,1.));area((.6,1.2,3.9),(0,0,2.2),0,.8,(1,.8,.6))
    sp=bpy.data.lights.new('spark','POINT');sp.energy=0;sp.color=(1,.55,.18);sp.shadow_soft_size=.05;so=bpy.data.objects.new('spark',sp);s.collection.objects.link(so);so.location=(0,-.30,2.16);so.parent=R
    return dict(R=R,B=B,SP=SP,sp=sp)
def pose(D,mode,t):        # mode idle / jam / ok. t in seconds of slow film time, impact at .55
    z0,zc=.62,1.255;T=.55;sh=0
    if mode=='idle':z=z0;rx=0
    elif t<T:z=z0;rx=0
    elif mode=='ok':
        u=(t-T)/.42;z=z0+(zc-z0)*min(1,max(0,u))**1.6;rx=.01*math.sin(t*40)*math.exp(-(t-T)*6)
    else:
        u=(t-T)/.9;z=z0+(.33)*(1-math.exp(-max(0,u)*3.2));rx=-.055*(1-math.exp(-max(0,u)*6))
    D['B'].location=(0 if mode!='jam' else .018*(t>T),0,z);D['B'].rotation_euler=(0,rx*-1,0)
    if mode!='idle' and t>=T:a=(.07 if mode=='jam' else .025)*math.exp(-(t-T)*5);sh=a*math.sin((t-T)*38)
    D['R'].location=(sh,0,0)
    for o in D['SP']:o.scale=(1,1,max(.1,z-.18))
    D['sp'].energy=(260*math.exp(-(t-T-.42)*5) if mode=='ok' and t>T+.42 else 0)
if __name__=='__main__':
    import time;D=scene(W=540,H=960,samples=18)
    for i,(m,t) in enumerate((('idle',0),('jam',1.6),('ok',1.0))):
        q=time.time();pose(D,m,t);cam((-1.5,-6.2,2.3),(0,0,1.33),38,6.3,5);shot(f'/home/claude/war/b3d/pin_t{i}.png');print('sec',time.time()-q)
