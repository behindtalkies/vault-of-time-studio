import sys,os,time
w,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);test=sys.argv[4:] # extra: folder for a test
K=dict(W=576,H=1024,samples=10)
from kit3d import *
S=lambda u:u*u*(3-2*u)
import uw,pin,props
if w in('hit','cliff','boom'):
    D=uw.scene(wall='hull' if w!='cliff' else 'rock',**K)
    if w=='cliff':uw.rock(uw.murk(mat('rk',(.13,.115,.09),.95,0,.6,.35,.6,(.045,.045,.038))))
    if w=='boom':B=uw.blast()
if w=='tanker':D=props.tank_scene(**K)
if w=='drop':D=props.drop_scene(**K)
if w=='bench':props.bench_scene(**K)
if w in('demo','jam','ok'):D=pin.scene(**K)
N=dict(hit=50,tanker=16,cliff=21,demo=12,jam=16,ok=10,drop=44,bench=16,boom=12)[w]
for i in range(a,min(b,N)):
    p=f'/home/claude/war/b3d/{test[0] if test else "f2"}/{w}_{i:03d}.png'
    if os.path.exists(p):continue
    t0=time.time();u=i/(N-1)
    if w=='hit':t=i/12;uw.hitpose(D,t);uw.camA(D,t)
    if w=='boom':t=1.9+(i-1)/12;uw.hitpose(D,1.9 if i else 1.85);uw.camA(D,1.9);cam((-3.3,-5.0,-3.75),(-.95,0,-2.85),25);uw.boom(B,(i-1)/12+.04 if i else 0)
    if w=='cliff':
        t=u*2.25;uw.hitpose(D,t,1.15);P=D['P'];x=P.location.x if t<1.15 else -.03;e=S(min(1,t/1.15));g=max(0,t-1.15);cam((x-4.6+2.2*e-.12*g,-4.6+.1*g,-4.3),(x-1.9+1.2*e,0,-3.0-.10*g),25);uw.aim(D['fill'],(x-2.2,-4.2,-5.2),(x-1.2,0,-3.1))
    if w=='tanker':
        t=u*2.1;D['sea'].modifiers['o'].time=3+t*.9;D['peri'].location=(.2+.05*t,-.05-.05*t,-.12+.05*math.sin(t*1.6));D['P'].location=(-205+1.0*t,38-.8*t,.25*math.sin(t*.8));cam((2.9-.5*u,-.75+.1*u,1.95+.05*u),(-60,10.5,7.2),40+7*u,40,7)
    if w=='demo':pin.pose(D,'idle',0);z=.62+.635*S(min(1,max(0,(u-.28)/.55)));D['B'].location=(0,0,z);[setattr(o,'scale',(1,1,max(.1,z-.18))) for o in D['SP']];D['sp'].energy=200*max(0,1-abs(u-.90)*9);cam((-1.75+.55*u,-6.0+.3*u,2.55-.3*u),(0,0,1.36),37,6.2,5)
    if w=='jam':t=u*1.9;pin.pose(D,'jam',t);cam((-1.15+.35*u,-5.6+.9*u,2.0),(.0,0,1.36+.10*u),38+3*u,5.6-.8*u,5)
    if w=='ok':t=u*1.3;pin.pose(D,'ok',t);cam((1.25-.2*u,-5.5+.5*u,2.0),(0,0,1.45),38,5.5-.4*u,5)
    if w=='drop':
        T=30;z=.20+4.7*(1-(min(i,T)/T)**1.55)
        if i>T:g=(i-T)/12;z=.20+max(0,.24*math.sin(min(math.pi,g*6.0)));D['P'].rotation_euler=(.10*min(1,g*2),math.radians(-90)+.38*(1-math.exp(-g*2.2)),0);D['P'].location=(-.18*g,0,z)
        else:D['P'].location=(0,0,z)
        sh=.05*math.exp(-(i-T)*.45)*(-1)**i if i>=T else 0;cam((-2.9+.5*u,-5.6+.7*u,.95),(.05,sh,1.95-.65*u+sh),31+3*u,6.2-.6*u,3.2)
    if w=='bench':e=S(u);cam((-1.15-.35*u,-4.3-1.1*e,1.65+.75*e),(-.45+.75*e,-1.3+1.15*e,.30+.45*e),38-4*e,3.4+1.9*e,2.6)
    shot(p);print(w,i,'%.0f s'%(time.time()-t0),flush=True)
