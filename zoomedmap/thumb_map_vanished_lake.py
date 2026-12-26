import os;os.chdir('/home/claude/v22')
src=open('r22.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
v=TV(1010,1240,300,math.atan2(760-1240,1020-1010),2650,560);f,c=lake(v,2.0,lv=-.9,Rc=185,Dc=52,r0=88,vd=56,sw=1,film=.6,dk=1.10)
for r,a,k,s in((118,-2.6,0,2.4),(74,-.75,0,2.2),(80,1.75,1,2.6),(112,2.6,0,2.4)):
    x,y=CX+r*math.cos(a),CY_+r*math.sin(a);z=v.H[int(y),int(x)];boat(c,v,x,y,z,a+math.pi/2+.3,k,1,s)
g=C.LinearGradient(0,0,0,1500);g.add_color_stop_rgba(0,.02,.05,.12,.85);g.add_color_stop_rgba(1,.02,.05,.12,0);c.set_source(g);c.rectangle(0,0,W,1500);c.fill();c._s.flush();cv2.imwrite('/home/claude/thumb22/map.png',f[...,:3])
