import sys,os,time
w,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);from kit3d import *
N=dict(tank=12,bridge=16,land=38,cross=26)[w];W,H=720,1280
if w=='tank':
    import tank as m;m.scene(W=W,H=H,samples=20)
elif w in('bridge','cross'):
    import bridge as m;mp=m.scene(W=W,H=H,samples=20)
else:
    import land as m;sea,boats,mp=m.scene(W=W,H=H,samples=18)
for i in range(a,b):
    p=f'/home/claude/war/b3d/f/{w}_{i:03d}.png'
    if os.path.exists(p):continue
    u=i/(N-1);e=u*u*(3-2*u)
    if w=='tank':cam((7.9-1.5*u,-4.9+1.1*u,1.0+.35*u),(.5,.1,1.55+.1*u),29,8.6-1.5*u,3.5)
    elif w=='cross':t=i/12.;m.run(m.RUN,t);cam((50-3.4*t,-7.2+.1*t,17.9+.1*t),(14-3.4*t,.2,16.5),31);mp.inputs['Location'].default_value=(0,t*.1,t*.03)
    elif w=='bridge':cam((104-34*u,-112+30*u,17+10*u),(-50-4*u,4,24),24);mp.inputs['Location'].default_value=(0,u*.5,u*.10)
    else:
        t=i/12.;sea.modifiers['o'].time=3+t
        for P,x,y,q in boats:P.location=(x+t*3.6,y,-.25+.16*math.sin(t*2.1+q*9));P.rotation_euler=(.045*math.sin(t*1.7+q*9),-.05+.035*math.sin(t*2.1+q*9+1.2),0)
        mp.inputs['Location'].default_value=(t*3.2,0,t*.25);cam((16.5+t*1.9,-9.0+t*.5,4.0+.25*t),(-9+t*3.0,2.4,2.9),30)
    t0=time.time();shot(p);print(w,i,'%.0f s'%(time.time()-t0),flush=True)
