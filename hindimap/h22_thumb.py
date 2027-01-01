import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h22.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
f,c,v=both(2.,(3,-56,23,3,15));glow(c,'RAIN',250,W*.33,215,1.,0,9,(60,190,255),-3);glow(c,'vs DRY',200,W*.62,430,1.,0,9,(255,120,40),-3)
glow(c,'1 WALL',250,W/2,1690,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s23/thumb.png',f[...,:3])
