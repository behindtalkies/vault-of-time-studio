import os;os.chdir('/home/claude/v14')
src=open('r14.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
CY=H*.56
v=KC((0,640,455,2.85),(1,640,455,2.85))(0);f=base(v);f=cv2.convertScaleAbs(f,alpha=1.22,beta=4);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);f,c=tilt(f,c,.55,5)
P=riv(v,16,FORK-3);P=P[(P[:,0]>250)];L=lens(P);u=np.linspace(0,L[-1],60);P=np.c_[np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1])];k=np.hanning(31);k/=k.sum();Q=np.pad(P,((15,15),(0,0)),'reflect',reflect_type='odd');P=np.c_[np.convolve(Q[:,0],k,'valid'),np.convolve(Q[:,1],k,'valid')]
c.set_source_rgba(.10,.60,1,.62);c.set_line_width(92);c.set_line_join(C.LINE_JOIN_ROUND);PF=riv(v,16,150);c.move_to(*PF[0]);[c.line_to(*p) for p in PF[1:]];c.stroke();n=44;d=math.atan2(*(P[n]-P[n-6])[::-1]);b=P[n];w=250;h=470
def shp(g,col):
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_BUTT);c.set_source_rgba(*col);c.set_line_width(w+2*g);c.move_to(W+200,P[0][1]-20);[c.line_to(*p) for p in P[:n+1]];c.stroke()
    tip=(b[0]+h*math.cos(d),b[1]+h*math.sin(d));nx,ny=-math.sin(d),math.cos(d);c.move_to(*tip);c.line_to(b[0]+nx*330,b[1]+ny*330);c.line_to(b[0]-nx*330,b[1]-ny*330);c.close_path();c.fill_preserve();c.set_line_width(2*g+20);c.stroke()
c.save();c.translate(18,60);shp(30,(0,0,0,.45));c.restore();shp(44,(.03,.05,.12,1));shp(26,(1,1,1,1));shp(0,(.95,.12,.10,1))
c._s.flush();cv2.imwrite('/home/claude/thumb14/map.png',f[...,:3])
