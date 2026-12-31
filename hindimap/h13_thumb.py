import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h13.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
v=V3((2,-52,1),(1,0,-8.2),1500,1120);f=under(v,2.,13);c=ctx(f)
glow(c,'TRAIN UNDER',160,W/2,220,1.,0,9,(60,210,255),-3);glow(c,'THE SEA?',240,W/2,440,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s14/thumb.png',f[...,:3])
