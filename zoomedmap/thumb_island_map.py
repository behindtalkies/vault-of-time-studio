import os;os.chdir('/home/claude/v13')
src=open('r13.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
CY=H*.665
v=K((0,-82.5,37.0,27.6),(1,-82.5,37.0,27.6))(0);f=base(v);f=cv2.convertScaleAbs(f,alpha=1.10,beta=4);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);f,c=tilt(f,c,.62,2)
f,c=isle(f,v,200,1,1.0,GE['IS'][:1]);
for l in json.load(open('states.json')):
    q=scr(l,v)-[0,200];c.set_line_width(7);c.set_source_rgba(1,1,1,.62);c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.stroke()
c._s.flush();cv2.imwrite('../thumb13/map.png',f[...,:3])
