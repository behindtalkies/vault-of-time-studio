import os;os.chdir('/home/claude/v21')
src=open('r21.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
for y_ in range(H):u_=clip(y_/1900.);SKY[y_,:,:3]=[mix(a,b,u_**1.1) for a,b in zip((120,60,16),HAZE[::-1])]
v=TV(262,476,232,math.atan2(622-476,1000-262),2750,1820);f,c=terr(v,0,(700,2100),dk=1.06)
a,b=v.pt(*PK),v.pt(*BD);print(a,b)
def bm_(x,y,yt,w,col):
    for ww,al in((w*4,.18),(w*2.2,.35),(w,1)):rgb(c,col,al);c.rectangle(x-ww/2,yt,ww,y-yt);c.fill()
bm_(a[0],a[1],1330,46,HI);bm_(b[0],b[1],1330,40,LO)
P=np.array([v.pt(mix(PK[0],BD[0],i/60),mix(PK[1],BD[1],i/60),mix(4421,-86,i/60)+4200*math.sin(math.pi*i/60))[:2] for i in range(61)])
for w,col in((60,(10,18,34)),(38,WH)):c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(w);rgb(c,col,1);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
dot(c,*a[:2],1,HI,64);dot(c,*b[:2],1,LO,60);c._s.flush();cv2.imwrite('/home/claude/thumb21/map.png',f[...,:3])
