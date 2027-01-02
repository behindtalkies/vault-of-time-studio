import runpy,cv2,sys
sys.path.insert(0,"/home/claude/w/kit/engine")
Q_=runpy.run_path("/home/claude/w/kit/scenes/h32.py");globals().update({k:v for k,v in Q_.items() if not k.startswith("__")})
t=3.;v=V3((-6,28,62),(4,150,28),1180,1180);f=v.draw(join(HILL,TR),GH,t,sb=(0,110,130),rock=1.5);c=ctx(f);steplines(c,v,t,1)
glow(c,'WHO BUILT',180,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'THESE STEPS?',156,W/2,380,1.,0,9,(255,217,40),-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite("/home/claude/w/s33/thumb.png",f[...,:3])
