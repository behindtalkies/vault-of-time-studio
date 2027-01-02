"""python3 world.py a b step out   frames a..b-1 of the Short (30 a second). Two scenes: pharmacy, then the map."""
import sys,time
from objs import *
import env
FPS=30;KX=.777;Z0=.17;OS=1.45
XY=lambda la,lo:((lo+97)*KX,la-38)
T=[('Pepsi','New Bern, North Carolina','37',35.11,-77.04,.08),('Gatorade','Gainesville, Florida','12',29.65,-82.32,4.0),('KFC','Corbin, Kentucky','21',36.95,-84.10,6.32),('Crayola','Easton, Pennsylvania','42',40.69,-75.22,8.40),('Jell-O','Le Roy, New York','36',42.98,-77.98,10.96),
("Kellogg's",'Battle Creek, Michigan','26',42.32,-85.18,13.12),('Harley-Davidson','Milwaukee, Wisconsin','55',43.04,-87.91,15.68),('Spam','Austin, Minnesota','27',43.67,-92.97,18.08),('Kool-Aid','Hastings, Nebraska','31',40.59,-98.39,21.44),('Pizza Hut','Wichita, Kansas','20',37.69,-97.34,23.84),
('Walmart','Rogers, Arkansas','05',36.33,-94.12,27.52),('Dr Pepper','Waco, Texas','48',31.55,-97.15,29.76),('Microsoft','Albuquerque, New Mexico','35',35.08,-106.65,32.64),('Doritos','Disneyland, California','06',33.81,-117.92,35.84),('Blue jeans','Reno, Nevada','32',39.53,-119.81,38.32),('Nike sole','Eugene, Oregon','41',44.05,-123.09,41.12)]
N=len(T);TH=2.30;WIDE=44.15;END=47.0
ss=lambda u:(lambda v:v*v*(3-2*v))(max(0.,min(1.,u)));s5=lambda u:(lambda v:v**3*(v*(6*v-15)+10))(max(0.,min(1.,u)))
def spring(u):return 1-math.exp(-6*u)*math.cos(11*u) if u>0 else 0.
# camera stops: (arrive, leave, x, y)
ST=[]
for i,(b,tw,st,la,lo,t) in enumerate(T):
    x,y=XY(la,lo)
    if i==7:ax,ay=XY(30.27,-97.74);ST+=[(t+.12,19.50,ax,ay),(20.50,0,x,y)]
    elif i==12:ax,ay=XY(47.61,-122.33);ST+=[(t+.22,33.95,ax,ay),(34.62,0,x,y)]
    else:ST.append((t+.10 if i else 0.,0,x,y))
for k in range(len(ST)-1):
    a,l,x,y=ST[k];l=l or ST[k+1][0]-(.62+min(.25,.012*math.hypot(ST[k+1][2]-x,ST[k+1][3]-y)));ST[k]=(a,max(l,a+.3),x,y)
ST[-1]=(ST[-1][0],WIDE,ST[-1][2],ST[-1][3])
def view(t):                                                   # target, distance, yaw, pitch
    k=max(0,max(i for i,s in enumerate(ST) if s[0]<=t or i==0));a,l,x,y=ST[k]
    D=6.5-.5*ss((t-a)/2.2);yaw=math.radians((-7 if k%2 else 7)*(.3+.7*ss((t-a)/2.5)));pit=math.radians(47)
    if k==0:D=5.1+1.4*s5((t-TH)/1.0)
    if t>l and k<len(ST)-1:
        n=ST[k+1];u=s5((t-l)/(n[0]-l));d=math.hypot(n[2]-x,n[3]-y);x+=(n[2]-x)*u;y+=(n[3]-y)*u;D=D+(6.5-D)*u+min(11,.62*d)*math.sin(math.pi*u)**1.0;yaw=yaw*(1-u)+math.radians((-7 if (k+1)%2 else 7)*.3)*u;pit+=math.radians(6)*math.sin(math.pi*u)
    if t>l and k==len(ST)-1:
        u=s5((t-l)/1.5);v=ss((t-l)/3.2);yaw=yaw*(1-u)+math.radians(64)*u;x=x*(1-u)+3.3*u;y=y*(1-u)+.9*u;D=D*(1-u)+(50-5*v)*u;pit=math.radians(47)*(1-u)+math.radians(52)*u
    return x,y,D,yaw,pit
def scene0(S,W,Hh):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();F_.clear();s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=S;c.use_denoising=True;c.max_bounces=7;c.transmission_bounces=6;c.diffuse_bounces=3;c.caustics_reflective=c.caustics_refractive=False;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;s.render.resolution_x=W;s.render.resolution_y=Hh;s.view_settings.view_transform='Khronos PBR Neutral';s.render.fps=FPS;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.45
    d=bpy.data.cameras.new('c');o=link(bpy.data.objects.new('c',d));s.camera=o;return s
def look(o,l,t):o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
def pharmacy(S,W,Hh):
    s=scene0(S,W,Hh);s.view_settings.exposure=.35;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.035,.025,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
    wd=mat('5b2f17',.28,coat=.5,bump=.15,scale=6.,var=.4);dk=mat('3a1e10',.5,bump=.2,scale=8.,var=.3)
    box((0,-1.,-.1),(9,5.6,.2),wd,None,.04);box((0,3.6,2.2),(10,.1,6),mat('4a3a2a',.8,var=.2),None,0)
    R=random.Random(7);C=['8a4b12','2f6d4a','2a4f8c','b9c9c4','7a2a1c','c79a3a']
    for z in(.35,1.5,2.65,3.8):
        box((0,3.1,z),(9,.75,.09),dk,None,.01);x=-3.4
        while x<3.4:
            r=R.uniform(.13,.24);h=R.uniform(.45,.8);m=mat(R.choice(C),.12,trans=.55,coat=.6);o=emp(None,(x+r,3.0+R.uniform(-.08,.08),z+.045));lathe(crv([(r,0),(r,.04),(r,h*.68),(r*.55,h*.82),(r*.5,h*.92)],5),m,o,n=28);lathe([(r*.56,h*.9),(r*.56,h*.97),(r*.2,h*.99),(r*.22,h*1.1),(0,h*1.13)],mat('caa24a',.25,1.) if R.random()<.5 else m,o,n=24)
            if R.random()<.8:lathe([(r*1.01,h*.2),(r*1.01,h*.52)],mat('efe3c4',.7),o,n=28)
            x+=2*r+R.uniform(.05,.14)
    for x in(-3.9,-1.3,1.3,3.9):box((x,3.1,2.1),(.1,.78,4.6),dk,None,.01)
    g=emp(None,(0,0,0));cola(g)
    mo=emp(None,(.80,.42,0),(0,0,.3),.85);br=mat('b98a3a',.22,1.);lathe(crv([(.20,0),(.24,.04),(.12,.12),(.20,.25),(.30,.50),(.33,.56),(.29,.55),(.18,.28),(.05,.20)],6)+[(0,.20)],br,mo);cyl((.02,0,.25),(.30,.1,.88),.035,br,mo,.055)
    bo=emp(None,(-.72,.55,0),(0,0,0),.9);m=mat('7a3c0c',.08,trans=.6,coat=.6);lathe(crv([(.22,0),(.23,.04),(.23,.55),(.10,.70),(.09,.84)],6),m,bo);lathe([(.232,.15),(.232,.45)],mat('efe3c4',.7),bo);lathe([(.10,.80),(.07,.95),(0,.96)],mat('b98a5a',.8),bo)
    for i in range(3):lathe([(.05,0),(.05,.03),(0,.032)],br,None,(-.33+.12*i,-.42+.05*i,0),n=24)
    def L(l,t,e,sz,c):d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=sz;d.color=c;o=link(bpy.data.objects.new('a',d));look(o,l,t)
    L((-3.0,-1.6,3.4),(0,0,.8),330,1.2,(1,.80,.55));L((2.4,1.7,2.4),(0,0,1.),260,.7,(1,.66,.36));L((0,1.0,4.8),(0,3.2,1.4),330,2.2,(1,.72,.42));L((1.6,-3.5,1.6),(0,0,.9),70,1.6,(.65,.78,1.))
    for x in(-1.5,1.9):ball(.11,mat('ffd48a',.3,emit=16.),None,(x,2.3,2.55))
    return s
def mapmat(tint=0.):
    k='map%.2f'%tint
    if k in M:return M[k]
    m=bpy.data.materials.new(k);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping')
    sx,sy=1/(124*KX),1/72.;mp.inputs['Scale'].default_value=(sx,sy,1);mp.inputs['Location'].default_value=((172-97)/124.,(38-2)/72.,0)
    im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(D+'usmap.jpg',check_existing=True);im.interpolation='Cubic';im.extension='EXTEND';l.new(g.outputs['Position'],mp.inputs[0]);l.new(mp.outputs[0],im.inputs[0])
    t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=16;t.inputs['Detail'].default_value=10;t.inputs['Roughness'].default_value=.68;l.new(g.outputs['Position'],t.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[1].position=.72;e[0].color=(.70,.72,.70,1);e[1].color=(1.25,1.24,1.18,1);l.new(t.outputs[0],r.inputs[0])
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1.;A=[q for q in mx.inputs if q.type=='RGBA'];l.new(im.outputs[0],A[0]);l.new(r.outputs[0],A[1]);o=[q for q in mx.outputs if q.type=='RGBA'][0]
    if tint:
        m2=n.new('ShaderNodeMix');m2.data_type='RGBA';m2.inputs[0].default_value=tint;A=[q for q in m2.inputs if q.type=='RGBA'];l.new(o,A[0]);A[1].default_value=(1,.86,.48,1);o=[q for q in m2.outputs if q.type=='RGBA'][0]
    l.new(o,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.78
    bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.05;l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);M[k]=m;return m
def simp(P,e=.012):
    o=[P[0]]
    for p in P[1:]:
        if math.hypot(p[0]-o[-1][0],p[1]-o[-1][1])>e:o.append(p)
    return o
def world(S,W,Hh):
    s=scene0(S,W,Hh);s.view_settings.exposure=.12;env.light(s,.5,4.6,41,222)
    x0,x1=(-172+97)*KX,(-48+97)*KX;mesh([(x0,-36,0),(x1,-36,0),(x1,36,0),(x0,36,0)],[(0,1,2,3)],mapmat())
    mesh([(-400,-400,-.06),(400,-400,-.06),(400,400,-.06),(-400,400,-.06)],[(0,1,2,3)],mat('2460b4',.8))
    J=json.load(open(D+'states.json'));ln=mat('ffffff',.6,emit=.35);gl=mat('ffc933',.5,emit=2.2);act={q[2]:i for i,q in enumerate(T)};G=[]
    for k,L in J.items():
        if k in('02','15','72'):continue
        R=[simp([((a+97)*KX,b-38) for a,b in r]) for r in L];R=[r[:-1] if math.hypot(r[0][0]-r[-1][0],r[0][1]-r[-1][1])<.02 else r for r in R if len(r)>5]
        for r in R:tube([(a,b,.004) for a,b in r],.011,ln,None,True,2)
    for i,(b,tw,st,la,lo,t) in enumerate(T):
        R=[simp([((a+97)*KX,c-38) for a,c in r]) for r in J[st]];R=[r[:-1] for r in R if len(r)>5];x,y=XY(la,lo)
        e=emp(None,(0,0,0))
        for r in R:
            shape(r,Z0/2,mapmat(.10),e,(0,0,-Z0/2+.0));tube([(a,c,.004) for a,c in r],.020,gl,e,True,3)
        g=emp(None,(x,y+.50,Z0),s=OS);B[i](g,*((1.,1.) if i==15 else ()))
        lb=emp(None,(x,y-.80,Z0+.27),(math.radians(38),0,0));nm=words(b,.60,mat('ffffff',.45,emit=.9),lb,(0,0,0),(0,0,0),.035);nm.location=(0,0,0);tn=words(tw,.235,mat('ffd02e',.45,emit=.9),lb,(0,-.34,0),(0,0,0),.016,'Inter-ExtraBold.otf',bev=.003,track=1.0)
        bpy.context.view_layer.update()
        for o,wm in((nm,2.95),(tn,2.95)):
            if o.dimensions.x>wm:f=wm/o.dimensions.x;o.scale=(f,)*3
        dt=ball(.065,mat('ff3528',.3,emit=3.),None,(x,y,Z0+.05));rg=ring(.13,.010,mat('ffffff',.4,emit=1.5),None,(x,y,Z0+.02))
        G.append(dict(st=e,g=g,lb=lb,dt=dt,rg=rg,x=x,y=y,t=t,nm=nm,tn=tn,all=[]))
    def alt(txt,i,la,lo):
        x,y=XY(la,lo);lb=emp(None,(x,y-.80,.27),(math.radians(38),0,0));words(T[i][0],.60,mat('ffffff',.45,emit=.9),lb,th=.035);words(txt,.30,mat('ff4a3a',.45,emit=1.2),lb,(0,-.40,0),th=.016,fn='Inter-ExtraBold.otf');return lb,x,y
    return s,G,{7:alt('Austin, Texas?',7,30.27,-97.74),12:alt('Seattle?',12,47.61,-122.33)}
def kids(o):
    r=[o]
    for c in o.children:r+=kids(c)
    return r
def pose(s,G,ALT,t,f):
    def K(o,v,loc=None,rot=None,sc=None):
        if loc is not None:o.location=loc;o.keyframe_insert('location',frame=f)
        if rot is not None:o.rotation_euler=rot;o.keyframe_insert('rotation_euler',frame=f)
        if sc is not None:sc=max(.001,sc) if not isinstance(sc,tuple) else sc;o.scale=(sc,)*3 if not isinstance(sc,tuple) else sc;o.keyframe_insert('scale',frame=f)
        if v is not None:
            for q in kids(o) if o.children else [o]:q.hide_render=not v
    big=s5((t-WIDE-.05)/1.2);yw=math.radians(64)*big
    for i,g in enumerate(G):
        ta=g['t'];x,y=g['x'],g['y'];land=ta+.02;real=ta
        if i==0:land=-1;real=-1
        if i==7:real=20.40
        if i==12:real=34.50
        up=spring((t-real+.22)/.9) if i else s5((t-TH)/.7);z=Z0*min(1.12,up)
        K(g['st'],None,(0,0,z-.001 if up>0 else -.3))
        u=t-land;gx,gy,gz=x,y+.50,z;rz=0.;S=OS;sq=1.
        vis=u>-.30
        if i in ALT:
            lb,ax,ay=ALT[i];jt=(19.50,20.42) if i==7 else(33.95,34.55);w=s5((t-jt[0])/(jt[1]-jt[0]));d=math.hypot(x-ax,y-ay);gx=ax+(x-ax)*w;gy=ay+.50+(y-ay)*w;gz=z*w+min(4.5,.35*d)*math.sin(math.pi*w);rz=(2*math.pi if i==7 else -2*math.pi)*w
            K(lb,False)
            if t>jt[1]:u=min(u,t-jt[1]) 
        if i in(6,10) :                                     # motorcycle and cart roll in
            w=1-(1-max(0,min(1,(u+.35)/.75)))**3;gx=x-(1-w)*(4.5 if i==6 else -4.0);vis=u>-.35
        elif u<0:gz+=3.6*(u/.30)**2
        elif i and u<1.2:
            q=math.exp(-7*u)*math.sin(22*u);sq=1-.20*q*(1.6 if i==4 else 1)
            if i==4:sq=1-.26*math.exp(-3.2*u)*math.sin(19*u)
        S=OS*(1+.75*big);K(g['g'],vis or i==0,(gx,gy-.50*big*.6,gz),(0,0,rz+yw),(S/math.sqrt(sq),S/math.sqrt(sq),S*sq))
        lt=(real if i in ALT else ta)+(.10 if i else 0);a0=TH if i==0 else lt
        nxt=[q[1] for q in ST if q[0]>=real][:1] or [WIDE];lv=nxt[0]
        k1=spring((t-a0)/.6) if t>a0 else 0;off=1-ss((t-lv-.10)/.28);v=t>a0 and off>.01;K(g['lb'],False)
        if 'w0' not in g:g['w0']=1
        K(g['dt'],v,sc=max(.001,k1*off));rp=(t-a0)%1.1/1.1;K(g['rg'],v,sc=max(.001,(.6+1.5*rp)*(1-rp**4)*off))
        if i==15:
            op=s5((t-42.45)/.45);li=s5((t-42.85)/.6)+.06*math.sin(6*(t-43.4))*math.exp(-3*max(0,t-43.4))*(t>43.4);e=bpy.data.objects[g['g']['lid']];K(e,None,rot=(math.radians(-106*op),0,0));e=bpy.data.objects[g['g']['sole']];K(e,vis and op>.25,(0,-.10+.0*li,.28+.62*li),(math.radians(66*li),0,.5*math.sin(2.2*(t-42.85))*li),.5+.5*li)
    x,y,D_,yaw,pit=view(t);c=s.camera;tg=Vector((x,y+.18*(1-big),.62*(1-big)));p=tg+Vector((math.sin(yaw)*math.cos(pit),-math.cos(yaw)*math.cos(pit),math.sin(pit)))*D_;look(c,p,tg);c.rotation_mode='QUATERNION';c.rotation_quaternion=(tg-p).to_track_quat('-Z','Y')
    c.keyframe_insert('location',frame=f);c.keyframe_insert('rotation_quaternion',frame=f);c.data.lens=40;c.data.sensor_fit='HORIZONTAL';c.data.sensor_width=24;c.data.dof.use_dof=True;c.data.dof.focus_distance=D_;c.data.dof.aperture_fstop=.55 if big<.3 else 4.;c.data.dof.keyframe_insert('focus_distance',frame=f)
def linear():
    for a in bpy.data.actions:
        try:cs=a.fcurves
        except Exception:cs=[fc for l in a.layers for st in l.strips for b in st.channelbags for fc in b.fcurves]
        for fc in cs:
            for k in fc.keyframe_points:k.interpolation='LINEAR'
def main(Fr,out,S,W,Hh):
    os.makedirs(out,exist_ok=True);A=[f for f in Fr if f/FPS<TH];Bf=[f for f in Fr if f/FPS>=TH]
    def sh(s,f):
        p=f'{out}/{f:05d}.jpg'
        if os.path.exists(p):return
        s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97;s.render.filepath=p;t0=time.time();bpy.ops.render.render(write_still=True);print('F',f,'%.0fs'%(time.time()-t0),flush=True)
    if A:
        s=pharmacy(S,W,Hh);c=s.camera;c.data.sensor_fit='HORIZONTAL';c.data.sensor_width=24;c.data.lens=40;c.data.dof.use_dof=True;c.data.dof.aperture_fstop=.9;s.render.use_motion_blur=False
        for f in A:
            u=f/FPS/TH;look(c,(-.62+.52*u,-3.75+.55*u,1.62+.35*u),(0,0,.80));c.data.dof.focus_distance=3.8-.5*u;sh(s,f)
    if Bf:
        s,G,AL=world(S,W,Hh)
        for f in Bf:
            for o in bpy.data.objects:
                if o.animation_data:o.animation_data_clear()
            if s.camera.data.animation_data:s.camera.data.animation_data_clear()
            for d in(1,-1,0):pose(s,G,AL,(f+d)/FPS,f+d)
            linear();s.frame_set(f);sh(s,f)
if __name__=='__main__':
    E=os.environ.get;a=sys.argv;Fr=[int(float(x)*FPS) for x in a[2].split(',')] if a[1]=='at' else list(range(int(a[1]),int(a[2]),int(a[3])));main(Fr,a[-1],int(E('SPP',24)),int(E('RW',864)),int(E('RH',1536)))
