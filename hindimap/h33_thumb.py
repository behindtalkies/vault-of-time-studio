import runpy,cv2,sys
sys.path.insert(0,"/home/claude/w/kit/engine")
Q_=runpy.run_path("/home/claude/w/kit/scenes/h33.py");globals().update({k:v for k,v in Q_.items() if not k.startswith("__")})
f=vid('b',0.1,0);L=f[...,:3].astype(np.float32);g_=L.mean(2,keepdims=True);f[...,:3]=((g_+(L-g_)*1.25)*1.04).clip(0,255).astype(np.uint8);shade(f,120,560,.50)
c=ctx(f);glow(c,'ONE NIGHT',196,W/2,230,1.,0,9,WH,-3);glow(c,'TOWN GONE!',176,W/2,440,1.,0,9,RE,-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite("/home/claude/w/s34/thumb.png",f[...,:3])
