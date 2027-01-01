import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h25.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
t=1.0;v=V3((-1.,-9.2,3.4),(.1,6,2.6),1180,1130);b=[D1,TH,cam_(t,-1.7,4.4,1.5)];f=v.draw(join(*b),DES,t,sb=(0,4,24),rock=2.);D0=v.D;g=v.draw(join(*b,moved(shark(t),.35,2.0,5.9,180,2.35)),DES,t,sb=(0,4,24),rock=2.);f=ghost(f,g,.95,D0=D0,D1_=v.D);c=ctx(f)
glow(c,'SHARK TEETH',168,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'IN A DESERT?',160,W/2,370,1.,0,9,(255,217,40),-3)
for x,z,s,r in TP[1:12:2]:
    p=v(x,0,z+.05);0<p[0]<W and (c.new_path(),c.arc(p[0],p[1],s*v.f/p[2]*1.7,0,7),c.set_line_width(7),rgb(c,(255,217,40),.95),c.stroke())
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s26/thumb.png',f[...,:3])
