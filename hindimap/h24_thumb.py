import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h24.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
v=V3((318,-400,95),(338,20,-6),1150,1180);f=v.draw(block(pit=1.),LV,1.,sb=(0,0,1400),rock=2.);c=ctx(f);meas(c,v,(350,-1,0),(350,-1,float(base(364))*ZK),1,(255,60,50),24,40)
p=v(300,0,-2.0*ZK);glow(c,'6 KM',150,p[0]-40,p[1]-190,1.,0,9,(255,90,70),-3)
glow(c,'UNDER UP, BIHAR',124,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'GIANT HOLE!',180,W/2,370,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s25/thumb.png',f[...,:3])
