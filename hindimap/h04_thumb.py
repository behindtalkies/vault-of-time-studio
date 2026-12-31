import sys,cv2
sys.path.insert(0,'/home/claude/w/kit/engine')
import size;size.tall(58.8)
from island import *
cam=Cam(75,3,25.5,4,0);f=paint(cam,[OL],bg=(96,44,10),fog=.1);I=Isl(75.5,-13,16);I.draw(f,cam);c=ctx(f);[gline(c,[cam(*p)[:2] for p in L],YL,9,1,True) for L in I.rings()]
x,y,_=cam(*I.ll(81,29.5));P_=[(x-10,y-60),(x-20,y-180),(x+10,y-290),(x+34,y-400)];Q=bez(P_);c.set_line_cap(1);path(c,Q[:-2]);c.set_line_width(46);rgb(c,(10,16,28),.45);c.stroke();path(c,Q[:-2]);c.set_line_width(32);rgb(c,RE,1);c.stroke();head(c,Q,74,RE)
glow(c,'INDIA WAS',178,W/2,215,1.,0,9,(255,217,40),-3);glow(c,'AN ISLAND',178,W/2,410,1.,0,9,(255,217,40),-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s5/thumb.png',f[...,:3])
