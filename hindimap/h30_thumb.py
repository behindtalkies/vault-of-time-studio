import runpy,cv2,sys
sys.path.insert(0,"/home/claude/w/kit/engine")
Q_=runpy.run_path("/home/claude/w/kit/scenes/h30.py");globals().update({k:v for k,v in Q_.items() if not k.startswith("__")})
t=1.;v=V3((-2.5,-10.6,3.0),(0,2,.9),1180,1120);f=v.draw(join(GREEN,FR,FE,TR,moved(dino(1.0,hd=1.0),-4.2,11,0,-8,1.15)),CR,t,sb=(0,4,30),rock=2.);c=ctx(f)
p=v(-.4,-.3,-1.4);c.new_path();c.save();c.translate(*p[:2]);c.scale(1,.72);c.arc(0,0,v.f/p[2]*1.75,0,7);c.restore();c.set_line_width(12);rgb(c,(255,217,40),1);c.stroke()
glow(c,'256 EGGS',200,W/2,190,1.,0,9,(255,217,40),-3);glow(c,'UNDER MP!',170,W/2,385,1.,0,9,(255,255,255),-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite("/home/claude/w/s31/thumb.png",f[...,:3])
