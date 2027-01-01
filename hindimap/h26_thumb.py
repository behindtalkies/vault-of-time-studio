import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h26.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
t=1.4;xe=5;v=V3((1.5,-11.5,5.4),(4.2,3.4,-.9),1180,1190);f=v.draw(join(DRY,stream(t,-22,xe,2.1,1.9,fadeto=xe)),DK,t,sb=(0,3,26),rock=2.);c=ctx(f);drops(c,v,t,0,7,lambda x:gz(x)+.1,lambda x:gz(x)-4.2,150,1);wetband(c,v,-22,30,lambda x:gz(x)-3.9,lambda x:gz(x)-6.3,1);flow(c,v,t,0,30,lambda x:gz(x)-4.2)
glow(c,'THE RIVER THAT',140,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'VANISHES!',230,W/2,395,1.,0,9,(255,217,40),-3);p=v(xe+.5,float(bedy(xe)),float(gz(xe)));c.new_path();c.arc(p[0],p[1],130,0,7);c.set_line_width(14);rgb(c,(255,70,60),1);c.stroke()
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s27/thumb.png',f[...,:3])
