import runpy,cv2,sys,math
sys.path.insert(0,'/home/claude/w/kit/engine')
G=runpy.run_path('/home/claude/w/kit/scenes/h01.py');globals().update({k:v for k,v in G.items() if not k.startswith('__')})
cam=Cam(88.9,17.4,45,0,0);s=sun(JAN,5.50);f=lit(cam,painter(cam),s,1,.8);c=ctx(f)
area(c,cam,B['INDIA'],YL,.12,7,1);area(c,cam,B['ARUNACHAL PRADESH'],RE,.5,8,1);tl_(c,cam,s,1)
x,y,_=cam(94.6,28.0);cross(c,x,y,92,1)
gx,gy,_=cam(*GN)
import cairocffi as CC
g_=CC.RadialGradient(gx,gy,0,gx,gy,270);g_.add_color_stop_rgba(0,1,.93,.55,1);g_.add_color_stop_rgba(.3,1,.80,.25,.75);g_.add_color_stop_rgba(1,1,.7,.1,0);c.set_source(g_);c.new_path();c.arc(gx,gy,270,0,7);c.fill()
dot(c,(gx,gy),1.7,col=YE)
glow(c,'FIRST',185,330,850,1.,0,9,OG,-4);glow(c,'SUNRISE',185,410,1030,1.,0,9,OG,-4)
P_=[(380,1170),(370,1330),(500,1400),(gx-120,gy+8)]
Q=bez(P_);c.set_line_cap(1);path(c,Q[:-2]);c.set_line_width(26);rgb(c,(10,16,28),.5);c.stroke();path(c,Q[:-2]);c.set_line_width(17);rgb(c,WH,1);c.stroke();head(c,Q,46,WH)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s1/thumb.png',f[...,:3])
