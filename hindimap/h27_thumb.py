import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h27.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
t=3.;v=V3((1.0,-21,5.0),(0,0,-1.2),1180,1120);f=v.draw(base(t,(folk(t),)),DK,t,sb=(0,8,40),rock=2.);c=ctx(f);frontsea(c,v,t);salt(c,v,t);lens(c,v,t);shaft(c,v,t,1.9)
for s_,z,col in(('SWEET',-2.3,(255,255,255)),('SALT',-7.6,(190,220,255))):p=v(-3.5,-.05,z);lay(c,s_,120,p[0],p[1],5,0,9,0,1)
glow(c,'SWEET WATER UNDER',118,W/2,180,1.,0,9,(255,255,255),-3);glow(c,'THE ISLAND?',176,W/2,350,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s28/thumb.png',f[...,:3])
