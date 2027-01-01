import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h28.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
t=3.;cam=zc(t,(0,82.5,22.8,33.5,0,0),(9,82.5,22.8,33.5,0,0));f,c=imap(t,cam,NOW);p,q=cam(*AR),cam(*GJ);sunicon(c,W-170,p[1]-30,92,t,1);sunicon(c,170,q[1]-190,92,t,1,True);aclock(c,W/2,1480,215,NOW,(255,217,40),1)
glow(c,'SAME TIME...',176,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'DAY AND NIGHT?',140,W/2,370,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s29/thumb.png',f[...,:3])
