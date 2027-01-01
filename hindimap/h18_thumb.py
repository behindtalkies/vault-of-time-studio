import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h18.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
f,v=shot(A8,L8,(91.0,7.0,300,92.95,11.4,1150,520),-1900,2.,(1900,4200),(2200,3200),k=420);c=ctx(f)
x,y=L8(92.85,12.4);p=v(x,y,500);tag3d(c,lambda *_:p,'ANDAMAN',(0,0,0),5,0,99,YE,92,150)
glow(c,'HIDDEN',250,W/2,215,1.,0,9,(255,217,40),-3);glow(c,'UNDER THE SEA!',136,W/2,400,1.,0,9,(60,190,255),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s19/thumb.png',f[...,:3])
