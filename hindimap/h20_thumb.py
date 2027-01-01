import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
Q_=runpy.run_path('/home/claude/w/kit/scenes/h20.py');globals().update({k:v for k,v in Q_.items() if not k.startswith('__')})
v=V3((13.5,-7.5,2.3),(1.2,6.5,-.35),1080,1060);m=Mesh();pman(m,7.6,1.6,FL,(230,70,50),ph=.3,face=-60,arm=1.0,q=1.25);pman(m,9.0,6.5,FL,(50,110,220),ph=.3,face=-60,arm=.6,q=1.15)
pl_=Mesh();[palmt(pl_,.3,y,.85,6.5,40+i) for i,y in enumerate((-.2+15,20,26,33,41))];A=join(WO,pl_.arr(),watert(3.,-60,-2.3,0),RCF,moved(HB,-4.4,8.5,.35,72,1.35),m.arr());f=v.draw(A,DAYK,3.,sb=(3,5,22),rock=2.);c=ctx(f);front(c,v,3.,-16,-2.1,0)
glow(c,'BELOW',300,W/2,225,1.,0,9,(90,255,90),-3);glow(c,'SEA LEVEL!',200,W/2,445,1.,0,9,(60,190,255),-3);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s21/thumb.png',f[...,:3])
