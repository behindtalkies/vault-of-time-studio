# Real 3D for cutaway scenes: software OpenGL, soft shadows, point lights, holes in the cut face.
# x right, y up, z to the viewer. Ground is y=0. The cut face of the earth is z=0, earth is z<0.
import moderngl as mg,numpy as np,math
W3,H3=1080,1920
VS='''#version 330
in vec3 p;in vec3 n;in vec3 col;in vec2 m;uniform mat4 V;uniform mat4 L;out vec3 P;out vec3 N;out vec3 C;out vec2 M;out vec4 S;
void main(){P=p;N=n;C=col;M=m;S=L*vec4(p,1);gl_Position=V*vec4(p,1);}'''
FS='''#version 330
in vec3 P;in vec3 N;in vec3 C;in vec2 M;in vec4 S;out vec4 o;
uniform vec3 eye,sun,sunc,amb,ambg,fogc;uniform float fog0,fog1,T;uniform sampler2DShadow sh;uniform int nl;uniform vec4 lp[16];uniform vec3 lc[16];
uniform int nh;uniform vec4 ha[24];uniform vec2 hb[24];uniform float glow_;uniform vec4 fh;
float h1(vec3 q){q=fract(q*.3183099+.1);q*=17.;return fract(q.x*q.y*q.z*(q.x+q.y+q.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float hole(vec2 q){float d=1e9;for(int i=0;i<nh;i++){vec4 a=ha[i];if(hb[i].y<.5){vec2 u=a.zw-a.xy,w=q-a.xy;float k=clamp(dot(w,u)/max(dot(u,u),1e-6),0.,1.);d=min(d,length(w-u*k)-hb[i].x);}else{vec2 w=abs(q-a.xy)-a.zw+hb[i].x;d=min(d,length(max(w,0.))+min(max(w.x,w.y),0.)-hb[i].x);}}return d;}
void main(){int k=int(M.x+.5);if(fh.w>0.&&k==4&&P.y<.06&&P.y>-.7){vec2 q=P.xz-fh.xy;float a=atan(q.y,q.x);if(length(q)<fh.z*(.92+.11*sin(3.*a+1.)+.07*sin(7.*a)))discard;}vec3 c=C;vec3 n=normalize(N);if(!gl_FrontFacing&&k!=6)n=-n;float sp=0.,em=0.,al=1.;
 if(k==1){float d=(abs(P.z)<.02&&n.z>.5)?hole(P.xy):9.;if(d<0.)discard;
  float s=M.y;float v=ns(P*1.7/s)*.5+ns(P*5./s)*.3+ns(P*15./s)*.2;float b=ns(vec3(P.x*.08/s,P.y*1.1/s+ns(P*.35/s)*1.6,P.z*.08/s));c*=.62+.5*v+.28*(b-.5);
  vec3 w=abs(n);vec2 g=(w.z>.5?P.xy:w.x>.5?P.zy:P.xz)/(s*1.15);float yy=P.y/s+ns(vec3(P.x*.25/s,P.z*.25/s,3.))*1.1;float bd=ns(vec3(floor(yy*.42),7.,1.));c=mix(c,c*vec3(.72,.66,.62)+.05*bd,smoothstep(.45,.62,bd)*.75);c*=mix(1.,.80,smoothstep(.90,.99,fract(yy*.42)));
  for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){vec2 q=floor(g)+vec2(i,j);float h=h1(vec3(q,1.));if(h>.42)continue;vec2 o2=q+vec2(h1(vec3(q,2.)),h1(vec3(q,3.)));float rr=.05+.17*h1(vec3(q,4.))*h1(vec3(q,5.));vec2 v2=g-o2;float an=h*30.;v2=mat2(cos(an),-sin(an),sin(an),cos(an))*v2;v2.y*=1.5;float e=length(v2)-rr*(1.+.25*sin(atan(v2.y,v2.x)*3.+h*40.));if(e<0.){vec3 sc=mix(vec3(.13,.11,.10),vec3(.36,.32,.28),h1(vec3(q,6.)));c=sc*(.75+.5*clamp((v2.y-v2.x)/rr*.5+.5,0.,1.))*smoothstep(0.,-.02,e+.004);}else if(e<.05)c*=mix(.70,1.,e/.05);}
  if(d<.35*s)c*=mix(.52,1.,smoothstep(0.,.35*s,d));}
 if(k==3){c*=.86+.26*ns(P*6.)*ns(P*1.3+9.);}
 if(k==4){float v=ns(P*3./M.y)*.6+ns(P*11./M.y)*.4;c*=.80+.36*v;}
 if(k==5){float w=sin(P.x*2.1/M.y+T*2.6)+sin(P.z*2.7/M.y-T*2.1)+sin((P.x+P.z)*1.3/M.y+T*1.7);n=normalize(n+vec3(.07*w,0,.09*cos(P.z*2./M.y+T*2.)));sp=1.4;al=.80;}
 if(k==10){al=M.y;}
 if(k==8){vec3 e8=normalize(eye-P);float w=sin(P.x*1.7/M.y+T*1.6)+sin(P.z*2.3/M.y-T*1.3)+sin((P.x+P.z)*1.1/M.y+T);n=normalize(vec3(.022*w,1,.026*cos(P.z*1.9/M.y+T*1.2)));float f=pow(1.-max(dot(n,e8),0.),2.6);c=mix(c,vec3(.50,.68,.90),clamp(f*1.25,0.,1.));al=mix(.47,.985,clamp(f*1.7,0.,1.));sp=.7*(1.-f);}
 if(k==7&&abs(n.y)<.5){vec2 q=vec2(abs(n.x)>.5?P.z:P.x,P.y)/M.y;vec2 g=fract(q);if(g.x>.22&&g.x<.78&&g.y>.28&&g.y<.80){float r=h1(vec3(floor(q),floor(P.z*.05+P.x*.05)));c=mix(vec3(.20,.30,.40),vec3(.45,.62,.74),r);sp=.6;}}
 if(k==2){o=vec4(c*M.y,1);return;}
 vec3 e=normalize(eye-P);float sd=max(dot(n,sun),0.);if(sd>0.){vec3 q=S.xyz/S.w*.5+.5;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&q.z<1.){float a=0.;for(int i=0;i<9;i++)a+=texture(sh,vec3(q.xy+vec2(i%3-1,i/3-1)/1500.,q.z-.0016));sd*=a/9.;}}
 vec3 l=mix(ambg,amb,n.y*.5+.5)+sunc*sd;for(int i=0;i<nl;i++){vec3 d=lp[i].xyz-P;float r=length(d);float a=clamp(1.-r/lp[i].w,0.,1.);l+=lc[i]*a*a*(.35+.65*max(dot(n,d/r),0.));sp>0.?l+=lc[i]*a*a*pow(max(dot(n,normalize(d/r+e)),0.),40.)*sp:l;}
 c=c*l;c+=sunc*sp*pow(max(dot(n,normalize(sun+e)),0.),60.)*(sd>0.?1.:0.);float f=smoothstep(fog0,fog1,length(eye-P));c=mix(c,fogc,f);c=c/(1.+max(c.r,max(c.g,c.b))*.16)*1.12;o=vec4(pow(clamp(c,0.,1.),vec3(.4545)),al);}'''
SV='''#version 330
in vec3 p;uniform mat4 L;void main(){gl_Position=L*vec4(p,1);}'''
class M3:                                            # list of triangles
    def __init__(s):s.v=[]
    def add(s,P,N,C,k=0,u=1.):
        P=np.asarray(P,np.float32).reshape(-1,3);N=np.broadcast_to(np.asarray(N,np.float32),P.shape);C=np.broadcast_to(np.asarray(C,np.float32),P.shape);a=np.empty((len(P),11),np.float32);a[:,:3]=P;a[:,3:6]=N;a[:,6:9]=(C/255.)**2.2;a[:,9]=k;a[:,10]=u;s.v.append(a);return s
    def quad(s,a,b,c,d,col,k=0,u=1.):
        a,b,c,d=[np.asarray(q,float) for q in(a,b,c,d)];n=np.cross(b-a,d-a);n=n/max(1e-9,np.linalg.norm(n));return s.add([a,b,c,a,c,d],n,col,k,u)
    def box(s,x0,x1,y0,y1,z0,z1,col,k=0,u=1.,skip=''):
        F=dict(f=((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)),b=((x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0)),l=((x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)),r=((x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1)),t=((x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)),d=((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)))
        for q in 'fblrtd':
            if q not in skip:s.quad(*F[q],col,k,u)
        return s
    def tube(s,a,b,r0,r1,col,k=0,u=1.,n=14,cap=1,inside=0,a0=0.,a1=2*math.pi):   # cylinder or cone from a to b
        a,b=np.asarray(a,float),np.asarray(b,float);d=b-a;d/=max(1e-9,np.linalg.norm(d));x=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0));x/=np.linalg.norm(x);y=np.cross(d,x);t=np.linspace(a0,a1,n+1);R=np.outer(np.cos(t),x)+np.outer(np.sin(t),y);A,B=a+R*r0,b+R*r1;P=np.stack([A[:-1],B[:-1],B[1:],A[:-1],B[1:],A[1:]],1).reshape(-1,3);N=np.stack([R[:-1],R[:-1],R[1:],R[:-1],R[1:],R[1:]],1).reshape(-1,3);s.add(P,-N if inside else N,col,k,u)
        if cap:
            for q,Q,v in((a,A,-d),(b,B,d)):s.add(np.stack([np.broadcast_to(q,(n,3)),Q[:-1],Q[1:]],1).reshape(-1,3),v,col,k,u)
        return s
    def ball(s,c,r,col,k=0,u=1.,n=10,sy=1.):
        t=np.linspace(0,math.pi,n//2+2);q=np.linspace(0,2*math.pi,n+1);G=np.stack([np.outer(np.sin(t),np.cos(q)),np.outer(np.cos(t),np.ones_like(q)),np.outer(np.sin(t),np.sin(q))],-1);a,b,d,e=G[:-1,:-1],G[1:,:-1],G[1:,1:],G[:-1,1:];N=np.stack([a,b,d,a,d,e],2).reshape(-1,3);r=np.asarray([r,r*sy,r],float);return s.add(np.asarray(c)+N*r,N,col,k,u)
    def join(s,o,x=0,y=0,z=0,ry=0.,q=1.,rx=0.,rz=0.):  # place another mesh
        a=o.arr().copy();c_,s_=math.cos(ry),math.sin(ry);M=np.float32([[c_,0,s_],[0,1,0],[-s_,0,c_]])
        if rx:M=M@np.float32([[1,0,0],[0,math.cos(rx),-math.sin(rx)],[0,math.sin(rx),math.cos(rx)]])
        if rz:M=M@np.float32([[math.cos(rz),-math.sin(rz),0],[math.sin(rz),math.cos(rz),0],[0,0,1]])
        a[:,:3]=a[:,:3]@M.T*q+np.float32([x,y,z]);a[:,3:6]=a[:,3:6]@M.T;s.v.append(a);return s
    def arr(s):
        if len(s.v)!=1:s.v=[np.concatenate(s.v) if s.v else np.zeros((0,11),np.float32)]
        return s.v[0]
def look(eye,at,up=(0,1,0)):
    e,a=np.asarray(eye,float),np.asarray(at,float);f=a-e;f/=np.linalg.norm(f);r=np.cross(f,up);r/=np.linalg.norm(r);u=np.cross(r,f);M=np.eye(4);M[0,:3],M[1,:3],M[2,:3]=r,u,-f;M[:3,3]=-M[:3,:3]@e;return M
def persp(fv,asp,n,f):t=1/math.tan(math.radians(fv)/2);return np.array([[t/asp,0,0,0],[0,t,0,0],[0,0,(f+n)/(n-f),2*f*n/(n-f)],[0,0,-1,0]])
def orth(r,n,f):return np.array([[1/r,0,0,0],[0,1/r,0,0],[0,0,-2/(f-n),-(f+n)/(f-n)],[0,0,0,1]])
class R3:
    def __init__(s,w=W3,h=H3,ms=4):
        s.w,s.h=w,h;s.c=mg.create_context(standalone=True,backend='egl');s.p=s.c.program(vertex_shader=VS,fragment_shader=FS);s.q=s.c.program(vertex_shader=SV);s.f=s.c.simple_framebuffer((w,h),samples=ms) if ms else s.c.simple_framebuffer((w,h));s.o=s.c.simple_framebuffer((w,h));s.d=s.c.depth_texture((3000,3000));s.d.compare_func='<=';s.d.repeat_x=s.d.repeat_y=False;s.sf=s.c.framebuffer(depth_attachment=s.d);s.st={}
    def _va(s,a):
        b=s.c.buffer(a.tobytes());return b,s.c.vertex_array(s.p,[(b,'3f 3f 3f 2f','p','n','col','m')]),s.c.vertex_array(s.q,[(b,'3f 32x','p')])
    def keep(s,name,mesh):s.st[name]=s._va(mesh.arr())
    def draw(s,names,mesh,eye,at,fv=38.,sun=(.45,.8,.55),sunc=(1.45,1.32,1.12),amb=(.40,.46,.56),ambg=(.17,.15,.14),bg=((120,170,225),(214,232,246)),fog=(1e4,2e4),lights=(),holes=(),t=0.,srange=60.,sat=None,glass=None,water=None,near=.3,far=3000.,roll=0.,fh=(0,0,0,0)):
        c,p=s.c,s.p;S_=np.asarray(sun,float);S_/=np.linalg.norm(S_);a=np.asarray(sat if sat is not None else at,float);L=orth(srange,1,srange*6)@look(a+S_*srange*3,a);cr,sr=math.cos(math.radians(roll)),math.sin(math.radians(roll));e=np.asarray(eye,float);Vw=look(eye,at,(sr,cr,0));V=persp(fv,s.w/s.h,near,far)@Vw;s.V=V;s.eye=e
        tmp=[s._va(m.arr()) for m in(mesh or [])if m is not None and len(m.arr())];allv=[s.st[n] for n in names]+tmp;gl=s._va(glass.arr()) if glass is not None and len(glass.arr()) else None;wt=s._va(water.arr()) if water is not None and len(water.arr()) else None
        c.enable(mg.DEPTH_TEST);c.disable(mg.CULL_FACE);c.disable(mg.BLEND);s.sf.use();s.sf.clear(depth=1.);s.q['L'].write(L.T.astype('f4').tobytes());[v[2].render() for v in allv]
        s.f.use();fc=(np.asarray(bg[1],float)/255)**2.2;s.f.clear(0,0,0,0,depth=1.);s.d.use(0)
        def u(k,v):
            if k in p:p[k].value=v
        p['V'].write(V.T.astype('f4').tobytes());p['L'].write(L.T.astype('f4').tobytes());u('sh',0);u('eye',tuple(e));u('sun',tuple(S_));u('sunc',tuple(sunc));u('amb',tuple(amb));u('ambg',tuple(ambg));u('fogc',tuple(fc));u('fog0',fog[0]);u('fog1',fog[1]);u('T',t);u('fh',tuple(map(float,fh)))
        A=np.zeros((16,4),'f4');B=np.zeros((16,3),'f4')
        for i,(q,col,r) in enumerate(list(lights)[:16]):A[i]=(*q,r);B[i]=col
        p['lp'].write(A.tobytes());p['lc'].write(B.tobytes());u('nl',min(16,len(lights)));A=np.zeros((24,4),'f4');B=np.zeros((24,2),'f4')
        for i,(q,r,k) in enumerate(list(holes)[:24]):A[i]=q;B[i]=(r,k)       # ((x0,y0,x1,y1),r,0) capsule; ((cx,cy,hx,hy),r,1) rounded box
        p['ha'].write(A.tobytes());p['hb'].write(B.tobytes());u('nh',min(24,len(holes)));[v[1].render() for v in allv]
        if wt or gl:
            c.enable(mg.BLEND);c.blend_func=mg.SRC_ALPHA,mg.ONE_MINUS_SRC_ALPHA,mg.ONE,mg.ONE
            [v[1].render() for v in(wt,gl) if v];c.disable(mg.BLEND)
        c.copy_framebuffer(s.o,s.f);f=np.frombuffer(s.o.read(components=4),np.uint8).reshape(s.h,s.w,4)[::-1][...,[2,1,0,3]].copy()
        for v in tmp+[x for x in(gl,wt) if x]:[z.release() for z in v[::-1]]
        y=np.linspace(0,1,s.h)[:,None,None];sky=np.float32(bg[0][::-1])*(1-y)+np.float32(bg[1][::-1])*y;k=f[...,3:]/255.;f[...,:3]=(f[...,:3]+sky*(1-k)).clip(0,255) if k.min()<1 else f[...,:3];f[...,3]=255;return np.ascontiguousarray(f)
    def pt(s,x,y,z):                                 # world point to screen
        q=s.V@np.array([x,y,z,1.]);return ((q[0]/q[3]*.5+.5)*s.w,(.5-q[1]/q[3]*.5)*s.h,q[3])
def man3(t=0,ph=0,walk=1,col=(196,84,40),hat=(240,190,40),kneel=0,arm=0.,leg=(52,56,74),lamp=0,brim=1,up=0.):   # simple figure 1.75 high, faces +x
    m=M3();a=math.sin(t*7+ph)*walk;sk=(226,178,142);h=.86-.38*kneel
    for s_ in(1,-1):
        f=a*s_*.38;m.tube((0,h,s_*.10),(f*.55+.05*walk+.36*kneel,h*.5+.12*kneel,s_*.10),.085,.075,leg,n=8);m.tube((f*.55+.05*walk+.36*kneel,h*.5+.12*kneel,s_*.10),(f+.24*kneel,.05,s_*.10),.075,.06,leg,n=8);m.box(f-.08+.24*kneel,f+.16+.24*kneel,0,.09,s_*.10-.06,s_*.10+.06,(40,34,32))
    m.tube((0,h-.02,0),(.03,h+.56,0),.17,.19,col,n=12);m.ball((.03,h+.56,0),.19,col,sy=.5)
    for s_ in(1,-1):
        f=-a*s_*.34;e=(.05+f*.6+.16*arm,h+.28+.10*arm,s_*.25);q=(.12+f+.42*arm,h+.10+.34*arm,s_*.20);e=tuple(e[k]*(1-up)+(.10,h+.86,s_*.24)[k]*up for k in range(3));q=tuple(q[k]*(1-up)+(.16,h+1.16,s_*.17)[k]*up for k in range(3));m.tube((.03,h+.52,s_*.21),e,.06,.055,col,n=8);m.tube(e,q,.05,.045,col,n=8);m.ball(q,.06,sk,n=8)
    m.tube((.03,h+.56,0),(.03,h+.68,0),.06,.06,sk,n=8);m.ball((.04,h+.80,0),.13,sk,n=12)
    if hat:m.ball((.04,h+.86,0),.15,hat,n=12,sy=.8);brim and m.tube((.04,h+.84,0),(.04,h+.86,0),.19,.19,hat,n=14)
    if lamp:m.ball((.19,h+.90,0),.04,(255,244,200),2,1.6,n=8)
    return m
