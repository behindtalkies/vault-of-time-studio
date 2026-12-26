import os;os.chdir('/home/claude/v15')
src=open('r15.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
CY=H*.60
v=KL((0,-89.511,36.533,20.5),(1,-89.511,36.533,20.5))(0);f=base(v,.92);c=ctx(f);f,c=tilt(f,c,.50,-4);tint(c,TN,v,(225,35,30),.42)
P=scr(RIV[near(RIV,px(-89.36,36.60)):near(RIV,px(-89.60,36.36))+1],v);lin(c,P,120,(40,150,255),.55)
f,c=lift(f,c,v,150,KYC,.42,60)
Q=scr(BEND,v)-[0,150];c.set_line_join(C.LINE_JOIN_ROUND)
for w,col in((58,(255,255,255)),(34,KYC)):shp(c,Q);c.set_line_width(w);rgb(c,col,1);c.stroke()
c._s.flush();cv2.imwrite('/home/claude/thumb15/map.png',f[...,:3])
