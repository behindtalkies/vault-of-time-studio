import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h14.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
LG.haze=(120,110,104);v=lv(LG,1,(0,640,545,188,250,54,1150,1130),(3,640,545,188,250,54,1150,1130));f=v.draw(hz=(420,1200));c=ctx(f);cloud3(c,v,tower(1,C0[0]+20,C0[1],ZG+82,ZG+260,96,1.,190,3)+tower(1,C0[0]+120,C0[1]-160,ZG+90,ZG+200,70,1.,60,8)+tower(1,C0[0]+110,C0[1]+180,ZG+90,ZG+210,70,1.,60,9));rainc(c,v,C0[0]+6,C0[1],ZG+94,ZG-22,66,1.3,1.,2600)
glow(c,'CLOUDBURST',190,W/2,230,1.,0,9,(60,210,255),-3);glow(c,'HOW?',330,W/2,500,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s15/thumb.png',f[...,:3])
