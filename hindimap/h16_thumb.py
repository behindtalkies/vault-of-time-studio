import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h16.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
cam=Cam(82.6,24.9,34,4,0);f=paint(cam,[BA],fog=.2);c=ctx(f);area(c,cam,B['INDIA'],YL,.07,8,.95);q=[cam(*p)[:2] for p in RT];road(c,q,34,0)
for s in('Srinagar','Kanyakumari'):x,y=cam(*PL[s])[:2];c.new_path();c.arc(x,y,34,0,7);rgb(c,RE,1);c.fill_preserve();c.set_line_width(11);rgb(c,WH,1);c.stroke()
glow(c,'1 ROAD',300,W/2,230,1.,0,9,(255,217,40),-3);glow(c,'4,000 KM',180,W/2,1800,1.,0,9,(255,90,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s17/thumb.png',f[...,:3])
