import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h11.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
v=cam(0,(0,8,MID-4,66,33,14,1500,1330),(1,8,MID-4,66,33,14,1500,1330));f,c=scene(26.5,v,300,130,jam=1.)
glow(c,'GENERAL COACH',138,W/2,240,1.,0,9,(236,44,44),-3);glow(c,'WHY AT|THE ENDS?'.split('|')[0],190,W/2,410,1.,0,9,(255,217,40),-3);glow(c,'THE ENDS?',190,W/2,600,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s12/thumb.png',f[...,:3])
