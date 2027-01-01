import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h17.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
v=V3((0,-250,80),(0,0,80),1080,1290);f=v.draw(join(MS,cutm(172.,(0,0,0)),moved(CARS[6],-34,2,-4.9,0,2.9),moved(CARS[1],26,2,-4.9,0,3.2),moved(CARS[3],66,5.6,-4.9,180,3.0)),WIN,2.,sb=(0,60,260),rock=3.);c=ctx(f);flakes(c,3.,200,620,-240,.9,y1=1150)
glow(c,'13 KM',330,W/2,250,1.,0,9,(255,217,40),-3);glow(c,'UNDER SNOW!',166,W/2,1790,1.,0,9,(60,190,255),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s18/thumb.png',f[...,:3])
