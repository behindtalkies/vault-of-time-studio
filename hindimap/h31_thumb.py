import runpy,cv2,sys
sys.path.insert(0,"/home/claude/w/kit/engine")
Q_=runpy.run_path("/home/claude/w/kit/scenes/h31.py");globals().update({k:v for k,v in Q_.items() if not k.startswith("__")})
t=1.;v=V3((3.2,.5,3.4),(-1.6,34,4.9),1180,1120);f=v.draw(join(LA,RO,BX,tiltcar(1,-1.9,11.5,G0)),LD,t,sb=(0,20,50),rock=1.);c=ctx(f);p=v(-1.9,12.5,G0*12.5+1.9);q,r=v(.9,15,G0*15+.3),v(.3,40,G0*40+.3);arr2(c,q[:2],r[:2],46,(255,217,40))
glow(c,'ENGINE OFF...',150,W/2,190,1.,0,9,(255,255,255),-3);glow(c,'GOES UP?!',200,W/2,385,1.,0,9,(255,217,40),-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite("/home/claude/w/s32/thumb.png",f[...,:3])
