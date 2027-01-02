from kit3d import *
def star(m,parent,c,r,nrm,up=(0,0,1)):
    V=[(0,0,0)]+[((r if i%2==0 else r*.382)*math.sin(i*math.pi/5),(r if i%2==0 else r*.382)*math.cos(i*math.pi/5),0) for i in range(10)];o=mesh('star',V,[(0,i+1,(i+1)%10+1) for i in range(10)],m,parent,c);o.rotation_euler=Vector(nrm).to_track_quat('Z','Y').to_euler();return o
def sherman(parent):
    od=mat('od',(.105,.105,.045),.62,.15,.35,1.8,.12,(.055,.05,.028));mud=mat('mud',(.16,.115,.07),.95,0,.4,3,.4);st=mat('steel',(.07,.065,.06),.45,.8,.4,6,.2);rub=mat('rub',(.018,.018,.018),.9,0,.2,5,.1);wh=mat('wh',(.62,.62,.56),.8,0,.25,9,.05);P=parent
    prism('hull',[(2.75,1.0),(2.72,1.18),(1.62,1.98),(.4,2.05),(-2.3,1.93),(-2.85,1.25),(-2.75,1.0)],-1.28,1.28,od,P,.05);prism('belly',[(2.55,.62),(2.95,.82),(2.9,1.15),(2.55,1.2),(-2.7,1.2),(-2.6,.6)],-.84,.84,od,P,.06)
    cyl('trans',(2.62,-.84,.9),(2.62,.84,.9),.36,od,P)
    tur=empty((.15,0,2.02));tur.parent=P;tur.rotation_euler=(0,0,math.radians(9))
    V=[];N=36
    for z,k in((0,1.),(.28,1.02),(.55,.95),(.72,.78),(.79,.5)):
        for i in range(N):
            a=2*math.pi*i/N;rx=1.02+(.42 if math.cos(a)<0 else .0)*(-math.cos(a))**2;V.append((rx*k*math.cos(a),.93*k*math.sin(a),z))
    F=[(r*N+i,r*N+(i+1)%N,(r+1)*N+(i+1)%N,(r+1)*N+i) for r in range(4) for i in range(N)]+[tuple(range(4*N,5*N))];t=mesh('tur',V,F,od,tur,(0,0,0),0,True)
    box('mant',(1.02,0,.36),(.34,1.05,.56),od,tur,.12);cyl('gunb',(1.1,0,.36),(1.75,0,.36),.14,od,tur,24,.11);cyl('gun',(1.7,0,.36),(3.35,0,.36),.068,od,tur,20,.06);cyl('bore',(3.34,0,.36),(3.352,0,.36),.04,rub,tur)
    cyl('cup',(-.25,-.42,.74),(-.25,-.42,1.0),.34,od,tur,28,.33,.02);cyl('hat',(-.25,-.42,1.0),(-.25,-.42,1.05),.31,od,tur);cyl('mgp',(-.25,-.1,.8),(-.25,-.1,1.25),.03,st,tur);box('mg',(-.1,-.1,1.3),(.75,.09,.13),st,tur,.01);cyl('mgb',(.25,-.1,1.31),(1.0,-.1,1.33),.02,st,tur);box('bus',(-1.28,0,.4),(.5,1.1,.42),od,tur,.08);cyl('ant',(-1.1,.4,.7),(-1.25,.45,2.9),.012,st,tur)
    for y in(-.58,.58):cyl('dh',(1.45,y,1.93),(1.45,y,2.06),.27,od,P,24,.25,.02)
    cyl('bow',(2.15,-.62,1.5),(2.55,-.62,1.53),.05,st,P);
    for y in(-1,1):cyl('lamp',(2.35,y*1.02,1.58),(2.5,y*1.02,1.58),.09,st,P)
    for s in(-1,1):
        y=s*1.06;pts=[];R=.34
        for a in range(-90,91,15):pts.append((2.55+.36*math.cos(math.radians(a)),.92+.36*math.sin(math.radians(a))))
        pts+=[(x,1.28-.03*math.sin((x+2.5)*2.2)**2) for x in[2.2-i*.3 for i in range(16)]]
        for a in range(90,271,15):pts.append((-2.55+.34*math.cos(math.radians(a)),.88+.34*math.sin(math.radians(a))))
        pts+=[(-2.0,.05),(-1.9,.04)]+[(x,.04) for x in[-1.6+i*.3 for i in range(12)]]+[(2.0,.08)]
        L=[0];
        for a,b in zip(pts,pts[1:]+pts[:1]):L.append(L[-1]+math.dist(a,b))
        n=78
        for i in range(n):
            d=L[-1]*i/n;j=max(k for k in range(len(pts)) if L[k]<=d);a=pts[j];b=pts[(j+1)%len(pts)];u=(d-L[j])/max(1e-6,L[j+1]-L[j]);x=a[0]+(b[0]-a[0])*u;z=a[1]+(b[1]-a[1])*u;an=math.atan2(b[1]-a[1],b[0]-a[0]);box('lk',(x,y,z),(L[-1]/n*.84,.42,.05),st,P,.008,(0,-an,0));box('gr',(x,y,z),(.035,.42,.1),mud if i%3 else st,P,.004,(0,-an,0))
        for k in(-1.72,0,1.72):
            for q in(-.37,.37):
                cyl('wh',(k+q,y-.13,.3),(k+q,y+.13,.3),.255,rub,P,28,None,.02);cyl('whi',(k+q,y+s*.13-.01,.3),(k+q,y+s*.15+.01,.3),.17,od,P,24)
            box('bog',(k,y+s*.02,.66),(.42,.3,.5),od,P,.05);box('arm',(k,y+s*.12,.5),(.85,.08,.13),od,P,.03)
        cyl('spr',(2.55,y-.17,.92),(2.55,y+.17,.92),.3,od,P,24);cyl('idl',(-2.55,y-.13,.88),(-2.55,y+.13,.88),.27,od,P,24);box('fend',(0,s*1.2,1.33),(5.3,.2,.03),od,P,.01)
        star(wh,P,(-.6,s*1.292,1.62),.27,(0,s,0))
    star(wh,P,(2.17,0,1.592),.24,(.59,0,.81));random.seed(3)
    for i in range(7):box('pk',(-2.0+random.uniform(-.25,.25),random.uniform(-.95,.95),2.05+random.uniform(0,.12)),(.5,.55,.3),mat('cv%d'%i,random.choice([(.2,.17,.09),(.14,.13,.07),(.24,.2,.12)]),.95,0,.3,6,.3),P,.09,(random.uniform(-.1,.1),random.uniform(-.1,.1),random.uniform(-.6,.6)))
    return tur
def scene(**k):
    s=reset(sun_el=13,sun_az=62,sky=.28,exp=.1,**k);P=empty((0,0,0));sherman(P);random.seed(1)
    gr=mat('grass',(.13,.15,.045),.95,0,.35,.35,.9,(.10,.075,.035));pk=mat('pebm',(.30,.27,.22),.9,0,.3,9,.2);rd=mat('road',(.30,.235,.16),.95,0,.3,.7,.8,(.20,.15,.10))
    def grid(name,x0,x1,y0,y1,n,f,m):
        V=[(x0+(x1-x0)*i/n,y0+(y1-y0)*j/n,0) for j in range(n+1) for i in range(n+1)];V=[(x,y,f(x,y)) for x,y,_ in V];return mesh(name,V,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],m,None,(0,0,0),0,True)
    from mathutils import noise as nz
    H=lambda x,y:(0 if abs(y)<2.6 else min(1,(abs(y)-2.6)/3))*(.35+.35*nz.noise((x*.12,y*.12,0)))+max(0,(abs(y)-40))*.05+.02*nz.noise((x*1.4,y*1.4,3))-.10*math.exp(-((abs(y)-1.06)/.24)**2)
    me=grid('land',-90,26,-58,58,420,H,gr);at=me.data.attributes.new('rd','FLOAT','POINT')
    at.data.foreach_set('value',[max(0,min(1,(3.0+.5*nz.noise((v.co.x*.5,v.co.y*.2,7))-abs(v.co.y))*1.6)) for v in me.data.vertices])
    m=gr;n=m.node_tree.nodes;l=m.node_tree.links;bs=n['Principled BSDF'];old=bs.inputs['Base Color'].links[0].from_socket;A=n.new('ShaderNodeAttribute');A.attribute_name='rd';t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2;t.inputs['Detail'].default_value=12;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.13,.095,.06,1);r.color_ramp.elements[1].color=(.36,.28,.19,1);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],t.inputs['Vector']);l.new(t.outputs[0],r.inputs[0]);mx=n.new('ShaderNodeMixRGB');l.new(A.outputs['Fac'],mx.inputs[0]);l.new(old,mx.inputs[1]);l.new(r.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],bs.inputs['Base Color'])
    far=grid('far',-900,300,-500,500,60,lambda x,y:-.6+(2.2*nz.noise((x*.01,y*.01,1)) if abs(y)>70 or x<-100 else -.3),mat('farg',(.13,.14,.06),.95,0,.35,.02,0))
    gm=[mat('gb%d'%i,c,.85,0,.3,2,0) for i,c in enumerate([(.16,.19,.05),(.22,.21,.08),(.12,.16,.04)])];tufts=[]
    for k in range(6):
        V=[];F=[]
        for b_ in range(26):
            x=random.gauss(0,.10);y=random.gauss(0,.10);h=random.uniform(.10,.30);a_=random.uniform(0,6.28);w=.006;lx,ly=random.gauss(0,.09),random.gauss(0,.09);i=len(V);V+=[(x-w*math.cos(a_),y-w*math.sin(a_),-.02),(x+w*math.cos(a_),y+w*math.sin(a_),-.02),(x+lx*.4+w*.7*math.cos(a_),y+ly*.4+w*.7*math.sin(a_),h*.6),(x+lx*.4-w*.7*math.cos(a_),y+ly*.4-w*.7*math.sin(a_),h*.6),(x+lx,y+ly,h)];F+=[(i,i+1,i+2,i+3),(i+3,i+2,i+4)]
        me_=bpy.data.meshes.new('tf');me_.from_pydata(V,[],F);me_.materials.append(gm[k%3]);tufts.append(me_)
    def tuft(x,y,q):
        o=bpy.data.objects.new('t',random.choice(tufts));bpy.context.scene.collection.objects.link(o);o.location=(x,y,H(x,y));o.scale=(q,q,q*random.uniform(.8,1.5));o.rotation_euler=(0,0,random.uniform(0,6.28))
    for i in range(9000):
        x=random.uniform(-16,11);y=random.choice((-1,1))*(2.75+abs(random.gauss(0,3.2)));tuft(x,y,random.uniform(.7,1.5))
    for i in range(500):tuft(random.uniform(-16,8),random.gauss(0,.22),random.uniform(.4,.8))
    for i in range(260):
        x=random.uniform(-4,8);y=random.uniform(-2.8,2.8);box('peb',(x,y,H(x,y)),[random.uniform(.02,.07)]*3,pk,None,.01,(random.random(),random.random(),random.random()))
    lf=[mat('lf%d'%i,c,.9,0,.5,3,.6) for i,c in enumerate([(.05,.085,.02),(.07,.10,.025),(.10,.10,.03)])];tk=mat('trunk',(.10,.075,.05),.95,0,.3,4,.5)
    import bmesh
    crowns=[]
    for k in range(5):
        V=[];F=[];cl=[(random.gauss(0,1.0),random.gauss(0,1.0),random.uniform(0,4.6),random.uniform(.7,1.35)) for _ in range(13)]
        for i in range(5200):
            cx,cy,cz,cr=random.choice(cl);v=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*cr*random.uniform(.72,1.05);p=Vector((cx,cy,cz))+v;u=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();q=u.cross(v).normalized();z=random.uniform(.09,.17);j=len(V);V+=[p-u*z,p+q*z*.6,p+u*z,p-q*z*.6];F.append((j,j+1,j+2,j+3))
        me_=bpy.data.meshes.new('cr');me_.from_pydata(V,[],F);me_.materials.append(lf[k%3]);crowns.append(me_)
    def blob(c,r,m):
        o=bpy.data.objects.new('cr',random.choice(crowns));bpy.context.scene.collection.objects.link(o);o.location=c;o.scale=(r,r,r);o.rotation_euler=(0,0,random.uniform(0,6.28))
    for i in range(34):                                            # rows of trees along the French road
        for sd in(-1,1):
            x=-14-i*6.8+random.uniform(-1,1);y=sd*(6.2+random.uniform(-.4,.5));h=random.uniform(7,9.5);cyl('tr',(x,y,0),(x+.2,y,h*.6),.2,tk,None,10,.11)
            blob((x+.2,y,h*.42),random.uniform(1.0,1.3),None)
    for i in range(2):                                             # two more tanks standing behind
        pass
    jc=mat('can',(.10,.11,.05),.6,.3,.3,6,.1)
    for c,ro in(((3.6,-1.75,.24),.3),((3.95,-1.55,.24),-.5),((3.5,-2.15,.09),1.2)):
        box('jc',c,(.35,.16,.46) if c[2]>.2 else (.46,.35,.16),jc,None,.03,(0,0,ro))
    fog(420,.0045,(.95,.86,.72),30);return P
if __name__=='__main__':
    import time;scene(W=540,H=960,samples=16);cam((7.6,-4.4,1.15),(0.3,.1,1.75),30,8.6,3.5);t=time.time();shot('/home/claude/war/b3d/tank_test.png');print('sec',time.time()-t)
