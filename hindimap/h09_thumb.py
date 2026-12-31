import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
g_=runpy.run_path('/home/claude/w/kit/scenes/h09.py');globals().update({k:v for k,v in g_.items() if not k.startswith('__')})
v=v3('gomukh',0,(0,79.075,30.93,226,300,115,1300,560),(1,79.075,30.93,226,300,115,1300,560));f=v.draw(hz=(420,1100));c=ctx(f);riv3(c,'gomukh',v,T_['gomukh'],CYN,0,1.6,34)
glow(c,'NOT CALLED',165,W/2,215,1.,0,9,(255,217,40),-3);glow(c,'GANGA!',250,W/2,430,1.,0,9,CYN,-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s10/thumb.png',f[...,:3])
