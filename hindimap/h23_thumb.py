import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h23.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
f,c,v,d=scene(2.,(-1.2,-9.6,1.3,-1.2,4,-.55,1230,1130),deers=((-1.0,1.5,0,0,0.,True,1.35),(2.6,4.5,200,0,1.,False,1.1)))
glow(c,'NO LAND',250,W/2,215,1.,0,9,(255,217,40),-3);glow(c,'BELOW!',270,W/2,1700,1.,0,9,(60,190,255),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s24/thumb.png',f[...,:3])
