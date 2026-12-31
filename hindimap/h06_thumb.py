import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
G_=runpy.run_path('/home/claude/w/kit/scenes/h06.py');globals().update({k:v for k,v in G_.items() if not k.startswith('__')})
cam=zc(0,(0,84.2,21.2,40,8,0),(1,84.2,21.2,40,8,0));f=paint(cam,[BA],fog=.2);c=ctx(f);area(c,cam,B['INDIA'],YL,.10,8,1);rails(c,cam,1,1,14);train(c,cam,.60,2.1,8)
glow(c,'3 NIGHTS',185,W/2,190,1.,0,9,(255,217,40),-3);glow(c,'ON 1 TRAIN!',160,W/2,390,1.,0,9,OG2,-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s7/thumb.png',f[...,:3])
