from kit3d import *
from mathutils import noise as nz
RUN=[]
# Ludendorff bridge, Remagen: steel arch truss, main span 156 m, two side spans 85 m, two pairs of dark stone towers at each end
def runner(m,h,wd):                                  # simple drawn figure: helmet, coat, legs, rifle
    P=empty((0,0,0));box('bd',(0,0,1.18),(.30,.46,.66),m,P,.11,(0,math.radians(-14),0));box('pk',(.24,0,1.25),(.18,.34,.40),h,P,.06)
    cyl('nk',(-.07,0,1.45),(-.09,0,1.62),.085,m,P,12);bpy.ops.mesh.primitive_uv_sphere_add(segments=18,ring_count=9,radius=.17);o=bpy.context.object;o.scale=(1.1,1,.9);o.location=(-.11,0,1.72);o.parent=P;o.data.materials.append(h);cyl('rim',(-.11,0,1.66),(-.11,0,1.69),.20,h,P,16)
    L=[]
    for y in(-.12,.12):
        e=empty((0,y,.92));e.parent=P;cyl('th',(0,0,0),(-.03,0,-.45),.095,m,e,12,.08);k=empty((-.03,0,-.45));k.parent=e;cyl('sh',(0,0,0),(.03,0,-.42),.075,m,k,12,.06);box('bt',(-.03,0,-.44),(.28,.11,.1),h,k,.03);L.append((e,k))
    cyl('rf',(-.45,-.16,1.02),(.32,.10,1.32),.028,wd,P,8)
    for y in(-.26,.26):cyl('arm',(-.02,y,1.38),(-.24,y*.55,1.12),.06,m,P,10)
    return P,L
def run(R,t):
    for i,((P,L),x0,y0,v,ph) in enumerate(R):
        x=x0-v*t;P.location=(x,y0,15.32+.05*abs(math.sin(t*8.6+ph)))
        for j,(e,k) in enumerate(L):a=math.sin(t*8.6+ph+j*math.pi);e.rotation_euler=(0,.72*a+.1,0);k.rotation_euler=(0,-.55-.5*math.cos(t*8.6+ph+j*math.pi),0)
def scene(**k):
    s=reset(sun_el=24,sun_az=75,sky=.16,exp=.55,**k);random.seed(2)
    st=mat('st',(.085,.088,.085),.7,.4,.35,.25,.0,(.07,.05,.038));stone=mat('stone',(.10,.092,.085),.95,0,.35,.35,.5);dk=mat('dk',(.05,.045,.04),.9,0,.3,1,0)
    def bar(a,b,r=.45):cyl('b',a,b,r,st,None,6)
    Z=15.;S=78.
    top=lambda x:Z+9+20*(1-(x/S)**2) if abs(x)<=S else Z+9
    low=lambda x:Z-8.5+21.5*(1-(x/S)**2)                          # arch passes the roadway
    for y in(-5,5):
        X=[-S+i*9.75 for i in range(17)]
        for a,b in zip(X,X[1:]):
            bar((a,y,top(a)),(b,y,top(b)),.6);bar((a,y,low(a)),(b,y,low(b)),.75);bar((a,y,low(a)),(b,y,top(b)) if b<=0 else (b,y,low(b)),.35)
            if b>0:bar((a,y,top(a)),(b,y,low(b)),.35)
        for a in X:bar((a,y,low(a)),(a,y,top(a)),.4);(bar((a,y,min(low(a),Z)),(a,y,max(low(a),Z)),.25))
        for sg in(-1,1):                                       # side spans: deck truss
            XS=[sg*(S+4+i*9.4) for i in range(10)]
            for a,b in zip(XS,XS[1:]):bar((a,y,Z+.3),(b,y,Z+.3),.5);bar((a,y,Z-7.5),(b,y,Z-7.5),.5);bar((a,y,Z-7.5),(b,y,Z+.3),.3);bar((b,y,Z-7.5),(b,y,Z+.3),.3)
    for x in[-S+i*9.75 for i in range(17)]:
        bar((x,-5,top(x)),(x,5,top(x)),.35);bar((x,-5,Z-.4),(x,5,Z-.4),.45)
    box('deck',(0,0,Z),(2*(S+88),9.6,.6),dk,None,0);box('rail',(0,-5.2,Z+1.3),(2*(S+88),.1,.14),st,None,0);box('rail',(0,5.2,Z+1.3),(2*(S+88),.1,.14),st,None,0)
    for x in(-S-2,S+2):prism('pier',[(x-4.2,-2),(x-3.4,Z-8),(x+3.4,Z-8),(x+4.2,-2)],-9,9,stone,None,.2)
    for e in(-1,1):
        x=e*(S+92);box('ab',(x,0,Z/2-1),(14,26,Z+2),stone,None,.3)
        for y in(-9.4,9.4):
            cyl('tw',(x,y,-1),(x,y,Z+17),5.0,stone,None,28,4.7,.1);cyl('cr',(x,y,Z+16),(x,y,Z+19),5.4,stone,None,28,5.4,.1)
            for i in range(12):
                a=i*math.pi/6;box('bt',(x+5*math.cos(a),y+5*math.sin(a),Z+19.7),(1.3,1.3,1.5),stone,None,.05,(0,0,a))
            for z in(Z+4,Z+10):
                for a in range(0,360,45):box('win',(x+4.75*math.cos(math.radians(a)),y+4.75*math.sin(math.radians(a)),z),(.5,.9,2.1),dk,None,0,(0,0,math.radians(a)))
    w=mat('riv',(.055,.07,.06),.08,0,.1,.02,0);n=w.node_tree.nodes;l=w.node_tree.links;b=n['Principled BSDF'];tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.name='flow';mp.inputs['Scale'].default_value=(.16,.06,.16);t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.6;t.inputs['Detail'].default_value=12;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.6;l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector']);l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    box('water',(0,0,-1),(330,3000,.1),w,None,0)
    gr=mat('hill',(.085,.095,.045),.95,0,.4,.03,.0,(.10,.075,.05));N=150
    def H(x,y):
        d=abs(x)-158
        if d<0:return -3
        r=min(1,d/14)*5.5
        if x<0:r+=125*(1/(1+math.exp(-(d-70)/20))-.03)*(.72+.5*nz.noise((y*.006,3,0)))+8*nz.noise((x*.02,y*.02,0))      # steep east bank hill (Erpeler Ley)
        else:r+=4*nz.noise((x*.01,y*.01,0))+max(0,d-250)*.08
        return r
    for x0,x1 in((-700,-150),(150,700)):
        V=[(x0+(x1-x0)*i/N,-900+1800*j/N) for j in range(N+1) for i in range(N+1)];mesh('g',[(x,y,H(x,y)) for x,y in V],[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)],gr,None,(0,0,0),0,True)
    lf=[mat('l%d'%i,c,.95,0,.4,1,0) for i,c in enumerate([(.075,.06,.04),(.095,.085,.05),(.06,.065,.035)])];cr=[]
    for k in range(4):
        V=[];F=[]
        for i in range(700):
            v=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*random.uniform(.6,1);p=Vector((v.x*3,v.y*3,5+v.z*4));u=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();q=u.cross(v).normalized();z=random.uniform(.25,.5);j=len(V);V+=[p-u*z,p+q*z,p+u*z,p-q*z];F.append((j,j+1,j+2,j+3))
        me=bpy.data.meshes.new('c');me.from_pydata(V,[],F);me.materials.append(lf[k%3]);cr.append(me)
    for i in range(7000):
        x=-random.uniform(182,420);y=random.uniform(-500,500);o=bpy.data.objects.new('t',random.choice(cr));s.collection.objects.link(o);q=random.uniform(.8,1.5);o.location=(x,y,H(x,y)-1);o.scale=(q,q,q);o.rotation_euler=(0,0,random.uniform(0,6))
    wl=[mat('wl%d'%i,c,.9,0,.15,.3,0) for i,c in enumerate([(.45,.41,.35),(.38,.33,.27),(.5,.48,.44)])];rf=mat('rf',(.16,.07,.045),.9,0,.3,1,0)
    for i in range(64):                                        # small town on both banks
        sg=random.choice((-1,1));x=sg*random.uniform(178,214 if sg<0 else 300);y=random.choice((-1,1))*random.uniform(24,330);a=random.uniform(-.2,.2);z=H(x,y);P=empty((x,y,z));P.rotation_euler=(0,0,a);w_,d_,h_=random.uniform(8,12),random.uniform(9,14),random.uniform(6,9);box('h',(0,0,h_/2),(w_,d_,h_),random.choice(wl),P,0);prism('r',[(-w_/2-.5,h_),(0,h_+w_*.55),(w_/2+.5,h_)],-d_/2-.4,d_/2+.4,rf,P,0)
    m=mat('coat',(.15,.145,.085),.95,0,.3,5,.2);hh=mat('hel',(.07,.08,.04),.55,.1,.3,6,.1);wd=mat('wd',(.1,.06,.03),.7,0,.2,4,0)
    s['x']=1;RUN.clear();[RUN.append((runner(m,hh,wd),40-i*3.6+random.uniform(-.9,.9),random.choice((-3.1,-1.7,-.3,1.2,2.6)),random.uniform(4.2,4.9),random.uniform(0,6.28))) for i in range(19)];run(RUN,0)
    fog(3000,.00016,(.80,.84,.90),330);return mp
if __name__=='__main__':
    import time;scene(W=540,H=960,samples=16);cam((96,-104,21),(-58,6,24),24);t=time.time();shot('/home/claude/war/b3d/bridge_test.png');print('sec',time.time()-t)
