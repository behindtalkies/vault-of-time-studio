import runpy,cv2,sys
sys.path.insert(0,'/home/claude/w/kit/engine')
G_=runpy.run_path('/home/claude/w/kit/scenes/h07.py');globals().update({k:v for k,v in G_.items() if not k.startswith('__')})
cam_x[0]=640;f1,_=ground(1.2,1.,0,0,.3,('flam',));f2,_=ground(1.2,0.,0,0,.3,('camel',));f=f2.copy();e=W//2;f[:,:e]=f1[:,:e];f=np.ascontiguousarray(f);c=ctx(f);c.rectangle(e-7,0,14,H);rgb(c,WH,1);c.fill()
glow(c,'SAME PLACE!',160,W/2,210,1.,0,9,(255,217,40),-3);glow(c,'JULY',112,W*.25,470,1.,0,9,WB,-2);glow(c,'JANUARY',88,W*.75,470,1.,0,9,OG,-2);c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s8/thumb.png',f[...,:3])
