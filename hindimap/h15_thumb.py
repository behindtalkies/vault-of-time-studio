import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h15.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
cam=Cam(79.0,20.4,70,14,0);f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.05,6,.8);[grw(c,cam,RV[k],1,CYN,14,1,1.) for k in EA];grw(c,cam,RV['narmada'],1,NAR,26,1,1.)
glow(c,'WRONG WAY',180,W/2,220,1.,0,9,(255,90,40),-3);glow(c,'RIVER?',290,W/2,450,1.,0,9,(255,217,40),-3);x,y=cam(73.0,21.7)[:2];head(c,[(x+90,y-16),(x+60,y-11),(x+30,y-5),(x+6,y)],96,NAR);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s16/thumb.png',f[...,:3])
