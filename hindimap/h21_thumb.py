import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h21.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
f,v=shot((118,238,98,1300,1010),3.);c=ctx(f);plume(c,v,6.,1.,190,200);lavaf(c,v,3.,1.)
glow(c,'INDIA HAS A',180,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'VOLCANO!',268,W/2,410,1.,0,9,(255,90,30),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s22/thumb.png',f[...,:3])
