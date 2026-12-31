import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
G_=runpy.run_path('/home/claude/w/kit/scenes/h08.py');globals().update({k:v for k,v in G_.items() if not k.startswith('__')})
f,c,_=shot(2.3,560,(338,584,7.5),(350,553),1750,840,6,420,2.0);glow(c,'-20\u00b0C!',250,W/2,230,1.,0,9,WB,-3);glow(c,'STILL RUNS?',150,W/2,470,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s9/thumb.png',f[...,:3])
