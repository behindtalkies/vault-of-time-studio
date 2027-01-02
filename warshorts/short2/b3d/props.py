from kit3d import *
import land,bmesh
from pin import area
def sea(s,wind=9,scale=1.,seed=3,sky=.24):
    """ocean with foam from the landing scene, without boats"""
    keep=land.lcvp,land.squad,land.warship
    land.lcvp=lambda *a:None;land.squad=lambda *a:None;land.warship=lambda *a:None
    return None
def tanker(P,m,dk,rb,wh):                  # whale factory ship used as tanker: bridge forward, two funnels side by side aft, high sides
    L=163.;H=[(-81,0),(-78,7),(-66,10.6),(40,10.6),(64,7.5),(81.5,0)];pts=H+[(x,-y) for x,y in H[1:-1][::-1]];N=len(pts)
    def hull(z0,z1,f0,f1,mm,name):
        V=[(x*f0,y*f0,z0+(max(0,x-35)*.10 if z0>3 else 0)) for x,y in pts]+[(x*f1,y*f1,z1+(max(0,x-35)*.11 if z1>3 else 0)) for x,y in pts];mesh(name,V,[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]+[tuple(range(N,2*N))],mm,P)
    hull(-4,1.1,.955,.975,rb,'boot');hull(1.1,12.,.975,1.,m,'hull')
    for s in(-1,1):box('rail',(-12,s*10.4,12.6),(100,.12,1.1),m,P,0)
    box('br1',(30,0,15.5),(13,18,7),wh,P,.25);box('br2',(31,0,20.3),(10,16,3.2),wh,P,.2);box('br3',(32,0,23.2),(7,20,2.6),wh,P,.2);box('win',(35.6,0,23.4),(.1,17,.9),dk,P,0);box('win2',(36.1,0,20.5),(.1,13,.9),dk,P,0);cyl('mst',(30,0,24),(29.4,0,43),.38,dk,P,12,.2);cyl('yd',(29.8,-5,36),(29.8,5,36),.16,dk,P,8)
    box('af1',(-56,0,15.5),(30,18,7),wh,P,.25);box('af2',(-57,0,20.2),(22,15,2.8),wh,P,.2)
    for s in(-1,1):cyl('fun',(-58,s*4.7,20),(-59.5,s*4.7,35),2.5,dk,P,40,2.35,.1);cyl('bd',(-58.95,s*4.7,29.5),(-59.25,s*4.7,32.3),2.50,wh,P,40,2.46)
    for x in(52,8,-18,-34):
        for s in(-1,1):cyl('kp',(x,s*5,12),(x,s*5,25),.42,dk,P,12,.3)
        cyl('kb',(x,-5,23.6),(x,5,23.6),.32,dk,P,10)
        for s in(-1,1):cyl('dr',(x,s*4.6,14),(x+12,s*3.5,23),.16,dk,P,8)
    box('wd',(-4,0,12.9),(60,13,1.5),dk,P,.1)
    for x in(-45,-28,-10,12):box('boat',(x if x<-40 else x-14,10.0,19.0 if x<-40 else 13.9),(7,2.1,1.5),wh,P,.5)
    for i in range(30):
        x=-50+i*3.3;cyl('port',(x,10.58 if abs(x)<66 else 10,8.6),(x,10.72,8.6),.22,dk,P,10);cyl('port',(x,-10.58,8.6),(x,-10.72,8.6),.22,dk,P,10)
def tank_scene(**k):
    f=[land.lcvp,land.squad,land.warship,land.fog];land.lcvp=lambda *a:None;land.squad=lambda *a:None;land.warship=lambda *a,**q:None;land.fog=lambda *a:None
    se,boats,mp=land.scene(**k);land.lcvp,land.squad,land.warship,land.fog=f
    for o in list(bpy.data.objects):
        if o.name.startswith('wk'):bpy.data.objects.remove(o)
    m=mat('hullg',(.105,.115,.12),.75,.2,.55,.10,.05,(.065,.055,.05));dk=mat('dk2',(.035,.036,.038),.7,.2,.3,1,0);rb=mat('boot',(.17,.035,.025),.8,0,.5,.15,0);wh=mat('sup',(.30,.30,.28),.75,.0,.4,.2,0,(.20,.18,.15))
    P=empty((-205,38,0));P.rotation_euler=(0,math.radians(1.2),math.radians(-38));tanker(P,m,dk,rb,wh)
    q=empty((0,0,0));st=mat('peri',(.10,.11,.115),.3,.8,.3,6,.03);cyl('per',(0,0,-3),(0,0,1.55),.085,st,q,40,.075);cyl('head',(0,0,1.5),(0,0,1.78),.072,st,q,40,.066,.006);gl=mat('gl',(.01,.02,.03),.05,0,0,1,0);box('eye',(-.06,0,1.67),(.05,.07,.11),gl,q,.012);q.rotation_euler=(0,0,math.radians(-6))
    bpy.data.objects['sun'].data.energy=3.2;fog(2400,.0011,(.78,.82,.86),170);return dict(sea=se,P=P,peri=q)
def warhead(P,mh,mk):
    from uw import lathe
    R=.2665;lathe('h',[(0,.001),(.004,.05),(.015,.10),(.045,.155),(.10,.20),(.20,.235),(.36,.257),(.56,R),(1.50,R),(1.50,0.001)],mh,P);lathe('r',[(1.42,R),(1.42,R+.01),(1.50,R+.01),(1.50,R)],mk,P);cyl('ex',(.95,-R+.02,0),(.95,-R-.012,0),.11,mk,P,32,.10,.004)
    for i in range(20):a=2*math.pi*i/20;cyl('s',(1.38,(R-.004)*math.cos(a),(R-.004)*math.sin(a)),(1.38,(R+.006)*math.cos(a),(R+.006)*math.sin(a)),.012,mk,P,8)
def drop_scene(**k):                       # test warhead falling nose first onto a steel plate, dry-dock light
    s=reset(sun_el=34,sun_az=238,sky=.13,exp=.1,**k);random.seed(8);gr=mat('conc',(.20,.19,.17),.95,0,.35,.7,.25,(.10,.092,.082));pl=mat('plate',(.19,.17,.155),.5,.85,.5,1.1,.12,(.14,.075,.045));mh=mat('head',(.40,.27,.10),.38,.7,.3,2.4,.05,(.20,.125,.05));mk=mat('dk',(.05,.05,.052),.5,.6,.2,4,0);st=mat('craneg',(.16,.18,.17),.6,.6,.3,1,.05);wd=mat('wood',(.20,.13,.075),.8,0,.4,2,.2)
    box('g',(0,0,-.3),(300,300,.5),gr,None,0);box('pl',(0,0,.06),(3.6,3.6,.22),pl,None,.02)
    for x in(-1.5,1.5):
        for y in(-1.5,1.5):cyl('b',(x,y,.17),(x,y,.24),.09,mk,None,6)
    for i in range(7):box('sl',(-3.2+i*.0,-2.6+i*.95,.06),(.9,.22,.20),wd,None,.02)
    box('wall',(6,26,7),(60,1,14),mat('wl',(.085,.095,.10),.9,0,.4,.3,.15),None,.1)
    for x in range(-22,34,7):box('pil',(x,25.2,7),(.7,.9,14),gr,None,.05)
    box('shed',(-16,20,4),(26,12,9),mat('shed',(.25,.27,.26),.9,0,.3,.4,.1),None,.1);box('roof',(-16,20,8.8),(27,13,.6),mk,None,.1)
    for x in range(-26,-4,4):box('wn',(x,13.9,4.6),(2.2,.1,2.4),mk,None,0)
    T=empty((9,12,0))
    for sx in(-1,1):
        for sy in(-1,1):cyl('leg',(sx*1.3,sy*1.3,0),(sx*.9,sy*.9,31),.13,st,T,10)
    for j in range(13):
        z=j*2.4;q=1.3-.4*z/31
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):cyl('x',(a[0]*q,a[1]*q,z),(b[0]*q*.99,b[1]*q*.99,z+2.4),.06,st,T,8);cyl('y',(a[0]*q,a[1]*q,z),(b[0]*q,b[1]*q,z),.06,st,T,8)
    cyl('jib',(9,12,30.5),(-1.5,-2,31.5),.28,st,None,12,.18);cyl('cab',(0,0,31),(0,0,-.0),.0,st,None,6) if 0 else None
    P=empty((0,0,6));P.rotation_euler=(0,math.radians(-90),0);warhead(P,mh,mk);random.seed(2)
    for i in range(16):
        x,y=random.uniform(-9,9),random.uniform(-7,10)
        if abs(x)>2.6 or abs(y)>2.6:box('st',(x,y,.05),(random.uniform(.1,.35),)*3,gr,None,.05)
    fog(160,.0006,(.80,.84,.90),60);return dict(P=P)
def bench_scene(**k):                      # workshop bench: bent aircraft propeller, lamp light, the small new part
    s=reset(sun_el=8,sun_az=200,sky=.012,exp=.25,**k);bpy.data.objects['sun'].data.energy=.02;random.seed(5)
    wd=mat('wood',(.15,.085,.045),.6,0,.5,.9,.25,(.07,.036,.018));al=mat('alu',(.56,.57,.58),.34,1.,.30,2.2,.10,(.30,.30,.30));pt=mat('prop',(.115,.055,.035),.55,.25,.5,1.6,.12,(.30,.29,.28));dk=mat('dk',(.05,.05,.055),.5,.7,.25,4,.05);st=mat('steel',(.46,.47,.48),.25,1.,.12,8,.02);br=mat('brass',(.72,.46,.15),.22,1.,.15,6,.02);yl=mat('yel',(.62,.40,.03),.5,0,.4,2,.05)
    for i in range(9):box('pl',(0,-3.2+i*.92,-.06),(12,.90,.12),wd,None,.015)
    H=empty((.35,1.45,.72));H.rotation_euler=(math.radians(82),0,math.radians(18));cyl('hub',(0,0,-.35),(0,0,.35),.42,dk,H,48,.36,.03);cyl('sp',(0,0,.35),(0,0,.75),.34,al,H,48,.06,.02)
    for b in range(3):
        V=[];nu,nv=30,16;a0=b*2*math.pi/3+.5
        for u in range(nu+1):
            r=.3+3.3*u/nu;w=.42*math.sin(math.pi*min(1,.16+.80*u/nu))**.7*(1-.3*(u/nu)**6);tw=math.radians(58-40*u/nu);bend=.85*max(0,u/nu-.45)**2*3.2*(1 if b!=1 else .5)
            for v in range(nv+1):
                c=(v/nv*2-1)*w;th=.055*(1-(v/nv*2-1)**2)*(1-.6*u/nu)
                V.append((c*math.cos(tw),r,c*math.sin(tw)-bend+th))
        o=mesh('bl',V,[(u*(nv+1)+v,u*(nv+1)+v+1,(u+1)*(nv+1)+v+1,(u+1)*(nv+1)+v) for u in range(nu) for v in range(nv)],pt if b!=0 else al,H,(0,0,0),0,True);o.rotation_euler=(0,0,a0);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.045;so.offset=0
    Q=empty((-.55,-1.55,.17));Q.rotation_euler=(0,0,.42);box('blk',(0,0,0),(1.35,.36,.25),al,Q,.03)
    for sx in(-1,1):cyl('bu',(sx*.5,0,-.15),(sx*.5,0,.15),.115,br,Q,40,None,.008);cyl('hole',(sx*.5,0,.149),(sx*.5,0,.153),.068,dk,Q,32)
    cyl('pin',(0,0,.12),(0,0,.34),.075,dk,Q,32,None,.006);cyl('pin2',(0,0,.34),(0,0,.58),.036,st,Q,24);cyl('tip',(0,0,.58),(0,0,.66),.036,st,Q,24,.008)
    for i in range(70):
        x,y=random.gauss(.5,.55),random.gauss(-1.75,.35);a=random.random()*6;r=random.uniform(.03,.075);V=[];n=14
        for j in range(n+1):
            t=j/n*random.uniform(3.5,5);V+=[(x+r*math.cos(a+t),y+r*math.sin(a+t)+j*.004,.01+.006*j),(x+r*math.cos(a+t),y+r*math.sin(a+t)+j*.004,.03+.006*j)]
        mesh('chip',V,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(n)],al,None,(0,0,0),0,True)
    cyl('fh',(1.5,-2.2,.07),(2.7,-1.5,.07),.085,mat('handle',(.30,.13,.05),.45,0,.3,3,.05),None,24);box('file',(.95,-2.52,.06),(1.3,.16,.05),dk,None,.01,(0,0,.53))
    for i in range(14):box('bw',(-7+i*1.05,4.6,3),(1.0,.14,8),mat('wal%d'%i,(.075,.05,.033),.8,0,.5,1.2,.25,(.03,.02,.014)),None,.02)
    box('sh',(0,4.2,2.9),(9,.7,.10),wd,None,.01)
    for i in range(11):cyl('can',(-3.6+i*.72,4.15,2.95),(-3.6+i*.72,4.15,3.25+.25*(i*7%3)),.16+.03*(i%3),[dk,br,yl,al][i%4],None,28,None,.01)
    w=s.world.node_tree;[w.links.remove(x) for x in list(w.links) if x.to_node.type=='BACKGROUND'];[setattr(n.inputs[0],'default_value',(.05,.07,.1,1)) or setattr(n.inputs[1],'default_value',.12) for n in w.nodes if n.type=='BACKGROUND']
    area((-2.7,-.4,3.3),(-.3,-.9,.1),300,.5,(1,.62,.30));area((3.5,-3.5,3.),(0,0,.4),55,2.2,(.35,.56,1.));area((-1,4.5,3.5),(0,1,.5),60,1.5,(1,.75,.5));return {}
if __name__=='__main__':
    import time
    for w in sys.argv[1:]:
        q=time.time();K=dict(W=540,H=960,samples=16)
        if w=='tanker':D=tank_scene(**K);D['sea'].modifiers['o'].time=3;cam((2.9,-.75,1.95),(-60,10.5,7.2),40,40,7);D['peri'].location=(0.2,-.05,-.1)
        if w=='drop':D=drop_scene(**K);D['P'].location=(0,0,1.5);cam((-2.9,-5.6,.95),(.1,0,1.75),31,6.2,3.2)
        if w=='bench':bench_scene(**K);cam((-1.5,-5.6,2.35),(.05,-.75,.45),34,4.9,2.6)
        shot(f'/home/claude/war/b3d/p_{w}.png');print('sec',w,time.time()-q)
