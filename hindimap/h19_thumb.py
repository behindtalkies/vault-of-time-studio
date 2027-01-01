import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h19.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
f,v=shot((86.945,21.338,330,87.055,21.462,1150,560),-300,2.);c=ctx(f);A=LC(87.022,21.440);d=(.62,.785);P=[v(A[0]+d[0]*q,A[1]+d[1]*q,6) for q in np.linspace(0,278,24)];gline(c,[p[:2] for p in P],RE,24);[(c.new_path(),c.arc(p[0],p[1],34,0,7),rgb(c,RE,1),c.fill_preserve(),c.set_line_width(9),rgb(c,WH,1),c.stroke()) for p in(P[0],P[-1])]
glow(c,'5 KM',420,W/2,265,1.,0,9,(255,217,40),-3);glow(c,'SEA GONE!',200,W/2,1740,1.,0,9,(60,190,255),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s20/thumb.png',f[...,:3])
