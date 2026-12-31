import runpy,sys,cv2
sys.path.insert(0,'/home/claude/w/kit/engine')
G_=runpy.run_path('/home/claude/w/kit/scenes/h05.py');globals().update({k:v for k,v in G_.items() if not k.startswith('__')})
v=cam3(G3,0,(0,96,285,185,1300,420),(1,96,285,185,1300,420));v2=cam3(K3,0,(0,96,285,185,1300,420),(1,96,285,185,1300,420));f=dr(v);g=dr(v2);x,y,_=v(X0,Y0,0,BZ);m=np.clip((np.arange(W)-x)/10+.5,0,1)[None,:,None];f[...,:3]=(f[...,:3]*(1-m)+g[...,:3]*m).astype(np.uint8);f=np.ascontiguousarray(f);c=ctx(f)
fire(c,770,760,74,-.80,1.2);glow(c,'MADE BY',165,W/2,200,1.,0,9,(255,217,40),-3);glow(c,'A METEOR!',185,W/2,400,1.,0,9,OG,-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s6/thumb.png',f[...,:3])
