import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h12.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
t=31.;v=V3((-40,-235,118),(24,70,40),1150,1010);f=v.draw(join(TW2,traffic(t,n=140)),WIN,t,(58,.0045,(196,176,150),.95),sb=(20,60,330));c=ctx(f);puffs(c,v,plume(t,150,8,flat=62),(70,62,58),t,1.5);plate(c,v,62,1.35,t=t)
glow(c,'DELHI',300,W/2,270,1.,0,9,(255,90,40),-3);glow(c,'HAS A LID?',178,W/2,520,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s13/thumb.png',f[...,:3])
