import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h10.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
f,c,v,P=model(3.,260,232,(520,235,430,1500,700,-20));section(c,P,260,260)
xl=XC-(6.25+(260-232)*1.14);path(c,[P(0,232),P(xl,232),P(XC-302,0),P(0,0)],True);g=C.LinearGradient(*P(300,232),*P(300,0));g.add_color_stop_rgba(0,.20,.66,.94,.95);g.add_color_stop_rgba(1,.05,.28,.62,.97);c.set_source(g);c.fill()
glow(c,'SOIL + ROCK',165,W/2,250,1.,0,9,(236,44,44),-3);glow(c,'HOW?',300,W/2,500,1.,0,9,(255,217,40),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s11/thumb.png',f[...,:3])
