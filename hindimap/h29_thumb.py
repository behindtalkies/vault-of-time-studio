import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h29.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
t=4.;a=-82;d=62;v=V3((d*math.cos(math.radians(a)),8+d*math.sin(math.radians(a)),36),(0,9,0),1180,1180);f=xray(v,t,join(HI,MO),tubes(1.,.72),1);c=ctx(f)
glow(c,'INSIDE THIS HILL',138,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'24 KM MAZE!',186,W/2,375,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s30/thumb.png',f[...,:3])
