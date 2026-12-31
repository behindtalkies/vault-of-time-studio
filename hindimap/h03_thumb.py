import sys,cv2
sys.path.insert(0,'/home/claude/w/kit/engine')
import size;size.tall(64.4)
from searoad import *
r=Road(3.2,44);f=r.draw(.10,.85,0);a=f[...,:3].astype(np.float32);l=a.mean(2,keepdims=True);f[...,:3]=(l+(a-l)*1.22).clip(0,255);c=ctx(f);car(c,r,1.8,62)
x,y,s=r(-50,120);fboat(c,x,y,1.0,1.);glow(c,'1 ROAD',215,W/2,235,1.,0,9,(255,217,40),-3);glow(c,'2 SEAS',215,W/2,455,1.,0,9,(60,160,255),-3)
c.set_source_surface(VG);c.paint();c._s.flush();cv2.imwrite('/home/claude/w/s4/thumb.png',f[...,:3])
