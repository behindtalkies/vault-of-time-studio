import os;os.chdir('/home/claude/v20')
src=open('r20.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
CY=H*.60
f,c,v=bm(0,((0,1880,1520,3350),(1,1880,1520,3350)),dk=1.02,ti=.0001)
def stroke(P,ws):
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for w,col,al in ws:c.set_line_width(w);rgb(c,col,al);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
def smo(P,n=61):
    k=np.hanning(n+2)[1:-1];k/=k.sum();e=n//2;q=np.pad(P,((e,e),(0,0)),'reflect',reflect_type='odd');return np.c_[np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')]
Q=smo(scr(MS,v),31);stroke(Q,((230,(40,150,255),.25),(128,(10,24,44),1),(94,(48,158,255),1)))
q=cutline(smo(scr(AT,v),75),.84);stroke(q,((260,(255,200,40),.25),(170,(20,14,4),1),(126,(255,206,40),1)))
x,y=q[-1];a=q[-1]-q[-45];d=math.atan2(a[1],a[0]);c.move_to(x+230*math.cos(d),y+230*math.sin(d));[c.line_to(x+260*math.cos(d+k),y+260*math.sin(d+k)) for k in(2.0,-2.0)];c.close_path();rgb(c,(255,206,40),1);c.fill_preserve();c.set_line_width(26);rgb(c,(20,14,4),1);c.stroke()
n=xy(v,NO_);dot(c,*n,1,(255,60,50),74);c._s.flush();cv2.imwrite('/home/claude/thumb20/map.png',f[...,:3]);print(n,q[-1])
