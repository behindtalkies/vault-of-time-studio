import os;os.chdir('/home/claude/v17')
src=open('r17.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
CY=H*.63
v=KC((0,560,730,5.7),(1,560,730,5.7))(0);f=base(v,.98);c=ctx(f);f,c=tilt(f,c,.42,-4);tint(c,NEP,v,(225,35,30),.42);tint(c,IAP,v,IA,.36)
P=scr(seen(NOW,v),v)
for w,col in((236,(12,18,30)),(212,(255,255,255)),(180,(30,140,250))):
    c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(w);rgb(c,col,1);c.stroke()
f,c=lift(f,c,v,130,IA,.52,60);Q=scr(BEND,v)-[0,130];c.set_line_join(C.LINE_JOIN_ROUND)
for w,col in((58,(255,255,255)),(34,(255,217,40))):shp(c,Q);c.set_line_width(w);rgb(c,col,1);c.stroke()
c._s.flush();cv2.imwrite('/home/claude/thumb17/map.png',f[...,:3])
v0=Q.mean(0);print(v0,scr([cc(1130,1080)],v))
