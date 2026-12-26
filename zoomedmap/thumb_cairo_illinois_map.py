import os;os.chdir('/home/claude/v16')
src=open('r16.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
CY=H*.60
v=KA((0,690,592,8.8),(1,690,592,8.8))(0);f=base(v,.98);c=ctx(f);f,c=tilt(f,c,.40,-3)
def band(P,w,col,al):
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(w);rgb(c,col,al);c.stroke()
o=scr(OH,v);m=scr(np.vstack([MI,DN[1:]]),v)
for P_,col in((o,(20,190,170)),(m,(230,126,48))):
    ly=np.zeros((H,W,4),np.uint8);k=ctx(ly);k.set_line_join(C.LINE_JOIN_ROUND);k.set_line_cap(C.LINE_CAP_ROUND);k.move_to(*P_[0]);[k.line_to(*p) for p in P_[1:]];k.set_line_width(214);rgb(k,(255,255,255),1);k.stroke();k._s.flush();a=cv2.GaussianBlur(ly[...,3],(0,0),13).astype(np.float32)[...,None]/255*.66;c._s.flush();lum=f[...,:3].astype(np.float32).mean(2,keepdims=True)/118.;f[...,:3]=(f[...,:3]*(1-a)+np.float32(col[::-1])*lum.clip(.72,1.28)*a).clip(0,255).astype(np.uint8)
c=ctx(f)
T_=scr(TOWN,v);shp(c,T_)
for w,col in((74,(12,18,30)),(56,(255,255,255)),(34,(255,217,40))):c.set_line_width(w);rgb(c,col,1);c.stroke_preserve()
c.new_path();c._s.flush();cv2.imwrite('/home/claude/thumb16/map.png',f[...,:3])
